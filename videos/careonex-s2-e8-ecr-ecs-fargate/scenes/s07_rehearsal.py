"""S07 · Run it the way ECS will: the dress rehearsal.

1. A GREY laptop runs the deploy crate with the runbook's `docker run` line (README.md:137-138). A PINK tunnel
   ~/.aws → /home/app/.aws (E5's mount tunnel) and, beside it, a WHITE dashed hat-shaped hole: "on ECS: the task role
   instead".
2. `curl … /health | python3 -m json.tool`: a request token travels to the container and the JSON body comes back
   (`"ok": true` GREY, the reranker block bright WHITE). Side card: ready ≈ 7 s · load_ms=4732 · 4 threads. One real
   lookup: the YELLOW MLTSS question, a timing bar (891 ms Bedrock search, then 418 ms rerank). Tag RECORDED.
3. The twist: the model folder breaks, the server still starts, /health still says 200 and ok true, only
   `loaded: false` (RED) and the NOT loaded log line. Stamp "200 ≠ working. Read the body." READ IN CODE app.py:91-99.
4. Quick check q3 → answer card; lookups keep flowing in Bedrock's order past the greyed reranker.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, ERR_C, HAT_C, HEALTH_BROKEN, HEALTH_CMD, HEALTH_OK, LAPTOP_C, LAPTOP_RUN, LAYER_C,
                    NARRATION, NOT_LOADED_LOG, OK_C, PORT_C, QUESTION, QUESTION_C, REHEARSAL, RUN_CMD, TRACK_P1,
                    answer_card, chip, crate, evidence_tag, hat, mark_ok, mono, quick_check,
                    library_box, sans, svc, serif, stamp, terminal, text_panel, token, tracker)

SAY = NARRATION["S07"]


def retitle(term: VGroup, s: str) -> VGroup:
    """Swap the kit terminal's 18 pt title for a 20 pt one."""
    t = sans(s, 20, S.GREY)
    if t.width > term.bar.width - 1.2:
        t.scale_to_fit_width(term.bar.width - 1.2)
    t.move_to(term.bar)
    term.submobjects[2] = t
    return term


def folder(label: str, color: str = PORT_C, size: float = 20) -> VGroup:
    """A small folder glyph with a mono label below."""
    body = RoundedRectangle(width=0.9, height=0.6, corner_radius=0.06, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.15)
    tab = RoundedRectangle(width=0.38, height=0.16, corner_radius=0.04, stroke_color=color, stroke_width=2.5
                           ).set_fill(color, 0.15).next_to(body, UP, buff=-0.04).align_to(body, LEFT)
    lab = mono(label, size, color).next_to(body, DOWN, buff=0.08)
    g = VGroup(tab, body, lab)
    g.body = body
    return g


def rr_box(width: float = 2.8) -> VGroup:
    """BLUE retrieve CONTAINER with the lighter-BLUE LIBRARY reranker nested under its name. .box, .lib"""
    lib = library_box("reranker", width=width - 0.5)
    box = svc("retrieve", None, width=width, height=lib.height + 1.05)
    VGroup(box.tag, box.name).align_to(box.frame, UP).shift(DOWN * 0.12)
    lib.align_to(box.frame, DOWN).shift(UP * 0.15).set_x(box.frame.get_x())
    g = VGroup(box, lib)
    g.box, g.lib = box, lib
    return g


def dashed_hat(size: float = 0.9) -> VGroup:
    """A WHITE dashed hat outline: the hole where the task role would go."""
    brim = DashedLine([-size * 0.6, 0, 0], [size * 0.6, 0, 0], dash_length=0.08, color=HAT_C, stroke_width=4)
    crown = DashedVMobject(Arc(radius=size * 0.38, start_angle=0, angle=PI), num_dashes=10).set_stroke(HAT_C, 3)
    return VGroup(brim, crown)


def health_panel(lines: list[str], bad: bool = False) -> VGroup:
    """The /health JSON body: "ok" GREY, the reranker block bright WHITE (or RED when it failed)."""
    colors = {1: S.GREY}
    for i in range(2, len(lines) - 1):
        colors[i] = S.WHITE
    if bad:
        colors[3] = ERR_C
        colors[4] = ERR_C
    return text_panel(lines, size=20, colors=colors, border=S.GREY_DARK)


class DressRehearsal(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P1, "dress rehearsal")

        # 1 ---------------------------------------------------------------- the run line, the tunnel, the hat hole
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            term = retitle(terminal(RUN_CMD, title="", size=20), "deploy/retrieve/README.md:137-138 · docker run")
            if term.width > 12.4:
                term.scale_to_fit_width(12.4)
            term.next_to(trk, DOWN, buff=0.3)
            lap = RoundedRectangle(width=6.0, height=3.2, corner_radius=0.15, stroke_color=LAPTOP_C, stroke_width=2.5)
            lap.move_to([-3.0, -1.35, 0])
            lapl = sans("LAPTOP", 20, S.GREY).next_to(lap, DOWN, buff=0.08).align_to(lap, LEFT)
            box = crate("ac215-retrieve:local-marco1", width=4.9, height=0.8, size=20).move_to(lap).shift(UP * 0.6)
            ctr = RoundedRectangle(width=5.4, height=2.3, corner_radius=0.12, stroke_color=S.BLUE,
                                   stroke_width=2.5).set_fill(S.BLUE, 0.06).move_to(lap).shift(DOWN * 0.1)
            ctl = sans("CONTAINER · running", 20, S.BLUE).next_to(ctr, UP, buff=-0.38).align_to(ctr, LEFT).shift(RIGHT * 0.15)
            self.play(FadeIn(term, shift=DOWN * 0.1), Create(lap), FadeIn(lapl), run_time=0.9)
            self.play(FadeIn(box, shift=DOWN * 0.2), run_time=0.5)
            vo.wait_until("same image, same port")
            # the crate opens into a running container with the PINK door 8080
            self.play(FadeIn(ctr), FadeIn(ctl), box.animate.move_to(ctr).shift(UP * 0.3), run_time=0.8)
            dr = RoundedRectangle(width=0.32, height=0.55, corner_radius=0.05, stroke_color=PORT_C,
                                  stroke_width=3).set_fill(PORT_C, 0.25).move_to(ctr.get_right() + UP * 0.35)
            drl = mono("8080", 20, PORT_C).next_to(dr, RIGHT, buff=0.1)
            self.play(FadeIn(dr), FadeIn(drl), Indicate(term.rows[0], color=PORT_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("same settings")
            self.play(Indicate(term.rows[1], color=QUESTION_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("One thing is missing")
            # the hole where the task role would go
            hole_d = dashed_hat(1.0)
            hole_d.move_to([3.6, -0.3, 0])
            hl = VGroup(serif("on ECS:", 24, HAT_C), serif("the task role instead", 24, HAT_C)
                        ).arrange(DOWN, buff=0.06).next_to(hole_d, DOWN, buff=0.2)
            q = sans("?", 30, HAT_C).next_to(hole_d, UP, buff=0.05)
            self.play(Create(hole_d), FadeIn(q), run_time=0.8)
            vo.wait_until("On ECS, the container gets")
            self.play(FadeIn(hl), run_time=0.6)
            vo.wait_until("Here, you lend it")
            self.play(FadeOut(q), run_time=0.3)
            src = folder("~/.aws").move_to([3.6, -2.55, 0])
            dst = folder("/home/app/.aws")
            dst[2].next_to(dst.body, LEFT, buff=0.15)
            dst.move_to([ctr.get_x() + 0.3, ctr.get_bottom()[1] + 0.5, 0])
            tunnel = Line(src.body.get_left() + LEFT * 0.05, dst.body.get_right() + RIGHT * 0.1, color=PORT_C,
                          stroke_width=10, stroke_opacity=0.5)
            self.play(FadeIn(src, shift=UP * 0.2), Indicate(term.rows[2], color=PORT_C, scale_factor=1.03),
                      run_time=0.8)
            self.play(Create(tunnel), FadeIn(dst), run_time=0.9)
            for _ in range(2):
                tk = token(PORT_C, 0.1)
                self.play(MoveAlongPath(tk, tunnel.copy()), run_time=0.7, rate_func=linear)
                self.remove(tk)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage1 = VGroup(term, lap, lapl, ctr, ctl, box, dr, drl, hole_d, hl, src, dst, tunnel)

        # 2 ---------------------------------------------------------------- /health, read the body; one real lookup
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(stage1), run_time=0.6)
            ht = retitle(terminal([HEALTH_CMD], title="", size=20), "terminal")
            ht.move_to([-3.2, 2.45, 0])
            if ht.get_left()[0] < -6.5:
                ht.shift(RIGHT * (-6.5 - ht.get_left()[0]))
            rr = rr_box(width=2.8).move_to([4.6, 2.0, 0])
            self.play(FadeIn(ht), FadeIn(rr), run_time=0.7)
            vo.wait_until("read the answer")
            tk = token(QUESTION_C, 0.1)
            path = Line(ht.get_right() + LEFT * 0.1, rr.get_left() + RIGHT * 0.05)
            tk.move_to(path.get_start())
            self.play(FadeIn(tk), run_time=0.2)
            self.play(MoveAlongPath(tk, path), run_time=0.7, rate_func=linear)
            self.play(FadeOut(tk), run_time=0.2)
            body = health_panel(HEALTH_OK)
            body.next_to(ht, DOWN, buff=0.25).align_to(ht, LEFT)
            code200 = chip("HTTP 200", OK_C, size=20, fill=0.15).move_to([2.0, 0.85, 0], aligned_edge=LEFT)
            self.play(TransformFromCopy(rr.box.frame, body.bg), run_time=0.7)
            self.play(FadeIn(body.rows), FadeIn(code200), run_time=0.6)
            vo.wait_until("The ok field says true")
            hl = SurroundingRectangle(body.rows[1], color=S.GREY, buff=0.06)
            self.play(Create(hl), run_time=0.5)
            vo.wait_until("Inside, the reranker block")
            hl2 = SurroundingRectangle(body.rows[2:7], color=S.WHITE, buff=0.06)
            self.play(ReplacementTransform(hl, hl2), run_time=0.6)
            self.play(Indicate(body.rows[3], color=OK_C, scale_factor=1.06), run_time=0.7)
            vo.wait_until("with the laptop model's run name")
            self.play(Indicate(body.rows[4], color=S.TEAL, scale_factor=1.04), run_time=0.8)
            vo.wait_until("and four threads")
            self.play(Indicate(body.rows[5], color=S.WHITE, scale_factor=1.08), run_time=0.6)
            side = VGroup(sans("THE REHEARSAL", 20, S.GREY),
                          serif(f"ready ≈ {REHEARSAL['ready_s']} s", 24),
                          serif("model load 4.7 s", 24),
                          mono(f"(load_ms={REHEARSAL['load_ms']})", 20, S.GREY),
                          serif(f"{REHEARSAL['threads']} threads", 24)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            sbg = RoundedRectangle(width=side.width + 0.4, height=side.height + 0.32, corner_radius=0.12,
                                   stroke_color=S.GREY, stroke_width=1.5).move_to(side)
            sidec = VGroup(sbg, side).next_to(code200, DOWN, buff=0.25).align_to(code200, LEFT)
            foot = serif("recorded on a 4-core x86\ncloud machine, run the\nway a laptop would", 20, S.GREY)
            foot.next_to(sidec, DOWN, buff=0.15).align_to(sidec, LEFT)
            self.play(FadeIn(sidec, shift=LEFT * 0.2), FadeIn(foot), run_time=0.6)
            vo.wait_until("One real lookup")
            self.play(FadeOut(VGroup(hl2, ht, body, code200)), run_time=0.5)
            qchip = chip(QUESTION, QUESTION_C, size=20, mono_font=False, fill=0.12)
            qchip.move_to([-6.2, 1.6, 0], aligned_edge=LEFT)
            self.play(FadeIn(qchip, shift=UP * 0.15), run_time=0.5)
            tk = token(QUESTION_C, 0.1).move_to(qchip.get_right())
            self.play(FadeIn(tk), run_time=0.15)
            self.play(tk.animate.move_to(rr.get_left()), run_time=0.6, rate_func=linear)
            self.play(FadeOut(tk), Indicate(rr.lib, color=S.BLUE, scale_factor=1.05), run_time=0.5)
            # timing bar: 891 ms Bedrock search, then 418 ms rerank
            x0, y = -6.2, 0.2
            k = 7.6 / (REHEARSAL["search_ms"] + REHEARSAL["rerank_ms"])
            sb = Rectangle(width=REHEARSAL["search_ms"] * k, height=0.36, stroke_width=0).set_fill(AWS_C, 0.8)
            sb.move_to([x0 + sb.width / 2, y, 0])
            rb = Rectangle(width=REHEARSAL["rerank_ms"] * k, height=0.36, stroke_width=0).set_fill(S.BLUE, 0.8)
            rb.next_to(sb, RIGHT, buff=0.04)
            sl = sans("Bedrock search 891 ms", 20, AWS_C).next_to(sb, DOWN, buff=0.1)
            rl = sans("rerank 418 ms", 20, S.BLUE).next_to(rb, DOWN, buff=0.1)
            vo.wait_until("reranked in 418 milliseconds")
            used = mono("used 418 ms rerank, 891 ms search", 20, S.WHITE).next_to(qchip, DOWN, buff=0.1)
            used.move_to([-6.2, -1.2, 0], aligned_edge=LEFT)
            rec = evidence_tag("recorded").next_to(used, RIGHT, buff=0.3)
            self.play(GrowFromEdge(sb, LEFT), run_time=1.0, rate_func=linear)
            self.play(FadeIn(sl), GrowFromEdge(rb, LEFT), run_time=0.6, rate_func=linear)
            self.play(FadeIn(rl), run_time=0.3)
            vo.wait_until("after 891 milliseconds")
            self.play(FadeIn(used), FadeIn(rec), Indicate(sb, color=AWS_C, scale_factor=1.04), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage2 = VGroup(rr, sidec, foot, qchip, sb, rb, sl, rl, used, rec)

        # 3 ---------------------------------------------------------------- the twist: 200 ≠ working
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(stage2), run_time=0.6)
            run2 = chip("run 2 · model folder broken", ERR_C, size=20, mono_font=False, fill=0.08)
            run2.move_to([-4.6, 2.8, 0])
            self.play(FadeIn(run2, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("Break the model folder")
            mf = folder("/models/reranker", LAYER_C, 20).move_to([-4.6, 1.6, 0])
            crack = VMobject(stroke_color=ERR_C, stroke_width=5).set_points_as_corners(
                [mf.body.get_top() + LEFT * 0.1, mf.body.get_center() + RIGHT * 0.12, mf.body.get_center() + LEFT * 0.1,
                 mf.body.get_bottom() + RIGHT * 0.05])
            self.play(FadeIn(mf), run_time=0.5)
            self.play(Create(crack), mf.body.animate.set_stroke(ERR_C), run_time=0.6)
            vo.wait_until("The server still starts")
            rr = rr_box(width=2.8).move_to([-4.6, -0.6, 0])
            arr = Arrow(mf.get_bottom(), rr.get_top(), buff=0.1, color=S.GREY, stroke_width=3)
            self.play(GrowArrow(arr), FadeIn(rr), run_time=0.7)
            up = VGroup(Dot(radius=0.1, color=OK_C), sans("server up", 20, OK_C)).arrange(RIGHT, buff=0.1)
            up.next_to(rr, DOWN, buff=0.15)
            self.play(FadeIn(up), rr.lib.animate.set_opacity(0.3), run_time=0.6)
            vo.wait_until("Health still answers 200")
            ht = retitle(terminal([HEALTH_CMD], title="", size=20), "terminal")
            ht.move_to([6.45 - ht.width / 2, 2.45, 0])
            body = health_panel(HEALTH_BROKEN, bad=True).next_to(ht, DOWN, buff=0.2).align_to(ht, LEFT)
            code200 = chip("HTTP 200", OK_C, size=24, fill=0.15).next_to(body, RIGHT, buff=0.3).align_to(body, UP)
            self.play(FadeIn(ht), run_time=0.4)
            self.play(FadeIn(body), FadeIn(code200, scale=1.3), run_time=0.7)
            vo.wait_until("and ok is still true")
            hl = SurroundingRectangle(body.rows[1], color=S.GREY, buff=0.06)
            self.play(Create(hl), run_time=0.5)
            vo.wait_until("Only the reranker block")
            hl2 = SurroundingRectangle(body.rows[3:5], color=ERR_C, buff=0.06)
            self.play(ReplacementTransform(hl, hl2), run_time=0.5)
            self.play(Indicate(body.rows[3], color=ERR_C, scale_factor=1.08), run_time=0.7)
            vo.wait_until("and the log says")
            log = VGroup(sans("LOG", 20, S.GREY), mono(NOT_LOADED_LOG, 20, ERR_C)).arrange(RIGHT, buff=0.2)
            if log.width > 12.4:
                log.scale_to_fit_width(12.4)
            log.move_to([0, -2.55, 0])
            self.play(FadeIn(log, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("A 200 is not the same")
            st = stamp("200 ≠ working.\nRead the body.", ERR_C, size=26, angle=0.08)
            st.next_to(code200, DOWN, buff=0.45).align_to(code200, LEFT)
            self.play(FadeIn(st, scale=1.4), run_time=0.5)
            vo.wait_until("Read the body")
            src = evidence_tag("code", "app.py:91-99 · cross_encoder_reranker.py:195").move_to([0, -3.3, 0])
            self.play(FadeIn(src), Indicate(body.rows[3:5], color=ERR_C, scale_factor=1.05), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage3 = VGroup(run2, mf, crack, rr, arr, up, ht, body, code200, hl2, log, st, src)

        # 4 ---------------------------------------------------------------- quick check q3
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(stage3), run_time=0.6)
            qc = quick_check("Why doesn't a failed model load stop the server?", width=9.0).move_to([0, 2.3, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            # lookups flow in, past the greyed reranker, out in Bedrock's order
            rr = rr_box(width=2.8).move_to([0, -1.2, 0])
            rr.lib.set_opacity(0.3)
            bed = chip("Bedrock's order", AWS_C, size=20, mono_font=False, fill=0.1).move_to([4.4, -1.2, 0])
            inl = sans("lookups", 20, QUESTION_C).move_to([-4.4, -0.75, 0])
            self.play(FadeIn(rr), FadeIn(bed), FadeIn(inl), run_time=0.6)
            vo.wait_until("So that lookups keep answering")
            ans = answer_card("So lookups keep answering, in Bedrock's order,\ninstead of the whole service going dark.",
                              width=9.0).move_to(qc)
            self.play(FadeOut(qc), FadeIn(ans), run_time=0.5)
            path = Line([-5.6, -1.2, 0], [3.0, -1.2, 0])
            for _ in range(3):
                tk = token(QUESTION_C, 0.1).move_to(path.get_start())
                self.add(tk)
                self.play(MoveAlongPath(tk, path), run_time=0.8, rate_func=linear)
                self.remove(tk)
            ok = mark_ok(0.4).next_to(bed, DOWN, buff=0.2)
            self.play(Create(ok), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
