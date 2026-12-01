"""S01 · One in four (cold open).

1. Title card over the ribbon (cursor 11-30), stamp "M1 → M4"; the title shrinks away, the empty rectangle draws.
2. V-O2 step 1: tiles drop in largest first (evaluation first, YELLOW "!"), total, footnote, MEASURED.
3. The YELLOW question leaves a browser icon, enters src/web: the tile lights BLUE; what_is("bridge").
4. src/voice: the top ≈ 65 % lights; the dark 1,174 lines listed in a callout; what_is("smoke test"); Nova round trip.
5. src/retrieve: the production slice lights, three dim strips inside it; Knowledge Base round trip → "$2,982".
6. Counters: 28 % on the call path (MEASURED), ≈ 20 % actually runs (INFERRED), chip "settled by exercise 6".
7. Hop overlay: web container (web + voice, voice = LIBRARY), retrieve container, AWS boxes, three numbered hops.
8. The question for the rest of the episode; chips "Part 1 · what for", "Part 2 · when, why, who".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ANSWER, AWS_C, CODE_TOTAL, DATA_C, FOLDERS, GUESS_C, LIVE_C, LIVE_PATH, NARRATION, QUERY_C,
                    QUESTION, RETRIEVE, RETRIEVE_DIM, RUNS_SUM_LABEL, VOICE_DIM, VOICE_LIT, aws, chip, evidence_tag,
                    fmt, mono, rect_from, ribbon, sans, see_chips, serif, stamp, sub_rect, token, treemap, what_is)

SAY = NARRATION["S01"]
PROC_C = S.WHITE        # web container outline
RPROC_C = S.TEAL        # retrieve container outline


def browser_icon(width: float = 1.0) -> VGroup:
    """A tiny browser window: frame, title bar with three dots."""
    h = width * 0.72
    frame = RoundedRectangle(width=width, height=h, corner_radius=0.06, stroke_color=S.WHITE, stroke_width=2)
    bar = Rectangle(width=width, height=h * 0.22, stroke_width=0).set_fill(S.GREY_DARK, 1)
    bar.align_to(frame, UP)
    dots = VGroup(*[Dot(radius=0.03, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.05)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.08)
    return VGroup(frame, bar, dots)


def hop_badge(n: int, color: str) -> VGroup:
    c = Circle(radius=0.17, stroke_color=color, stroke_width=2.5).set_fill(S.BG, 1)
    return VGroup(c, mono(str(n), 20, color).move_to(c)).set_z_index(8)


def passage_card() -> VGroup:
    t = VGroup(sans("PASSAGE", 20, DATA_C),
               VGroup(mono("$2,982", 24, QUERY_C), serif("per month", 22, S.WHITE)).arrange(RIGHT, buff=0.12)
               ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.24, corner_radius=0.1, stroke_color=DATA_C,
                          stroke_width=2).set_fill(S.BG, 0.95)
    bg.move_to(t)
    return VGroup(bg, t).set_z_index(7)


def callout(title_txt: str, rows: list[str], color: str, width: float = 3.9) -> VGroup:
    head = sans(title_txt, 20, color)
    body = VGroup(*[mono(r, 20, S.GREY) for r in rows]).arrange(DOWN, buff=0.09, aligned_edge=LEFT)
    inner = VGroup(head, body).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if inner.width > width - 0.3:
        inner.scale_to_fit_width(width - 0.3)
    bg = RoundedRectangle(width=width, height=inner.height + 0.3, corner_radius=0.12, stroke_color=color,
                          stroke_width=2).set_fill(S.BG, 0.96)
    inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.15)
    g = VGroup(bg, inner)
    g.rows = body
    return g


class OneInFour(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- title card, empty rectangle
        with self.voiceover(SAY[0]) as vo:
            rb = ribbon(y=-3.0, size=22)
            ttl = VGroup(serif("21,154 lines", 60, S.WHITE),
                         serif("what every folder is for, and how it grew", 36, S.GREY)
                         ).arrange(DOWN, buff=0.3).move_to(UP * 0.9)
            st = stamp("M1 → M4", S.WHITE, size=26).next_to(ttl, DOWN, buff=0.6)
            self.play(FadeIn(rb), Write(ttl[0]), run_time=1.2)
            self.play(FadeIn(ttl[1], shift=UP * 0.1), FadeIn(st, scale=1.3), run_time=0.9)
            vo.wait_until("Let's actually")
            tm = treemap(size=22)
            outline = Rectangle(width=8.6, height=5.5, stroke_color=S.WHITE, stroke_width=3).move_to(
                [(-6.3 + 2.3) / 2, (-2.6 + 2.9) / 2, 0])
            self.play(ttl.animate.scale(0.2).move_to(UP * 3.4 + LEFT * 5.5).set_opacity(0), FadeOut(st),
                      FadeOut(rb), run_time=0.9)
            self.remove(ttl)
            self.play(Create(outline), run_time=vo.remaining(minimum=0.8))

        # 2 ---------------------------------------------------------------- tiles drop in, largest first
        with self.voiceover(SAY[1]) as vo:
            order = sorted(FOLDERS, key=lambda n: -FOLDERS[n][0])
            first = tm.tile[order[0]]
            self.play(FadeIn(first, shift=DOWN * 0.6), run_time=0.7)
            bang = mono("!", 44, QUERY_C).next_to(first.label, RIGHT, buff=0.2)
            self.play(FadeIn(bang, scale=1.6), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(tm.tile[n], shift=DOWN * 0.6) for n in order[1:]], lag_ratio=0.35),
                      run_time=4.0)
            total = VGroup(mono(fmt(CODE_TOTAL), 40, S.WHITE), serif("lines of code", 28, S.GREY)
                           ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([4.5, 2.2, 0])
            meas = evidence_tag("measured").next_to(total, DOWN, buff=0.25, aligned_edge=LEFT)
            foot = VGroup(sans("Counted: .py .js .mjs .html .css tracked by git at b75a300.", 20, S.GREY),
                          sans("Tests are counted separately.", 20, S.GREY)).arrange(DOWN, buff=0.08,
                                                                                    aligned_edge=LEFT)
            foot.move_to([0, -3.15, 0]).align_to([-6.3, 0, 0], LEFT)
            self.play(FadeIn(total, shift=LEFT * 0.2), FadeIn(meas), FadeIn(foot), run_time=1.0)
            vo.wait_until("It is evaluation")
            ring = SurroundingRectangle(first.box, color=QUERY_C, buff=0.0, stroke_width=5)
            self.play(Create(ring), Indicate(bang, color=QUERY_C, scale_factor=1.5), run_time=1.0)
            self.play(FadeOut(ring), run_time=vo.remaining(minimum=0.5))

        # 3 ---------------------------------------------------------------- the question enters web
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(total), FadeOut(meas), FadeOut(foot), FadeOut(bang), run_time=0.6)
            q = serif(f'"{QUESTION}"', 28, QUERY_C).move_to([0, 3.35, 0])
            vo.wait_until("What is the income")
            self.play(Write(q), run_time=1.6)
            vo.wait_until("The caller speaks")
            br = browser_icon(0.9).move_to([-5.2, -3.1, 0])
            br_lab = sans("browser", 20, S.GREY).next_to(br, LEFT, buff=0.15)
            self.play(FadeIn(br), FadeIn(br_lab), run_time=0.6)
            tok = token(radius=0.12)
            web = tm.tile["src/web"]
            vo.wait_until("The page hands")
            tok.move_to(br.get_right())
            self.play(FadeIn(tok, scale=0.5), run_time=0.2)
            path = VMobject().set_points_as_corners([br.get_right(), [-1.1, -3.1, 0], web.box.get_center()])
            self.play(MoveAlongPath(tok, path), run_time=1.2)
            self.play(web.box.animate.set_fill(LIVE_C, 0.75), web.label.animate.set_color(S.WHITE), Flash(tok, color=QUERY_C),
                      run_time=0.8)
            card = what_is("bridge", ["src/web/server.py: turns the browser's", "WebSocket into calls to the voice library"],
                           width=6.8).move_to([-2.9, 1.6, 0]).set_z_index(9)
            self.play(FadeIn(card, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("The whole tile")
            self.play(Indicate(web.box, color=LIVE_C, scale_factor=1.05), run_time=0.8)
            self.play(FadeOut(card), run_time=vo.remaining(minimum=0.4))

        # 4 ---------------------------------------------------------------- voice: two thirds light, Nova
        with self.voiceover(SAY[3]) as vo:
            voice = tm.tile["src/voice"]
            vcell = tm.cells["src/voice"]
            lit_r, dark_r = sub_rect(vcell, VOICE_LIT / FOLDERS["src/voice"][0], "top")
            v_lit = rect_from(lit_r, LIVE_C, 0.75)
            v_dark = rect_from(dark_r, LIVE_C, 0.2)
            self.play(tok.animate.move_to(voice.box.get_center()), run_time=0.9)
            self.play(FadeIn(v_lit), FadeIn(v_dark), voice.label.animate.move_to(v_lit).set_color(S.WHITE), run_time=0.9)
            self.bring_to_front(voice.label, tok)
            frac = VGroup(mono("≈ 65 % lit", 20, S.WHITE)).next_to(v_lit.get_corner(DR), UL, buff=0.08)
            self.play(FadeIn(frac), run_time=0.4)
            vo.wait_until("The rest stays dark")
            dark = callout("dark on a call · 1,174 lines", [f"{n} {fmt(k)}" for n, k in VOICE_DIM], LIVE_C,
                           width=5.8).move_to([3.55, 0.6, 0])
            hook = Line(v_dark.get_right(), dark.get_left(), color=LIVE_C, stroke_width=2).set_opacity(0.7)
            self.play(Create(hook), FadeIn(dark, shift=LEFT * 0.2), run_time=0.9)
            vo.wait_until("and a smoke test")
            smoke = dark.rows[2]
            hl = SurroundingRectangle(smoke, color=QUERY_C, buff=0.05, stroke_width=2)
            card = what_is("smoke test", ["a one-call check that the real Nova", "answers at all"],
                           width=6.8).move_to([-2.9, -1.5, 0]).set_z_index(9)
            self.play(Create(hl), FadeIn(card, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("The audio goes out")
            nova = aws("AWS", "Nova 2.5 Sonic", width=3.4).move_to([4.6, 2.3, 0])
            self.play(FadeOut(card), FadeOut(hl), FadeOut(dark), FadeOut(hook), FadeIn(nova), run_time=0.7)
            out_pt = [nova.get_left()[0] - 0.05, nova.get_center()[1], 0]
            p_out = VMobject().set_points_as_corners([tok.get_center(), [0.4, 2.3, 0], out_pt])
            self.play(MoveAlongPath(tok, p_out), run_time=1.0)
            self.play(Indicate(nova.frame, color=AWS_C, scale_factor=1.04), run_time=0.5)
            p_back = VMobject().set_points_as_corners([out_pt, [0.4, 2.3, 0], v_lit.get_center()])
            self.play(MoveAlongPath(tok, p_back), run_time=vo.remaining(minimum=0.8))

        # 5 ---------------------------------------------------------------- retrieve: production slice, KB
        with self.voiceover(SAY[4]) as vo:
            ret = tm.tile["src/retrieve"]
            rcell = tm.cells["src/retrieve"]
            prod_r, rest_r = sub_rect(rcell, RETRIEVE["production"] / FOLDERS["src/retrieve"][0], "top")
            r_lit = rect_from(prod_r, LIVE_C, 0.75)
            # three thin dim strips at the right of the production slice, width ∝ lines
            x1 = prod_r[2]
            strips, s_labels = VGroup(), []
            for name, n in RETRIEVE_DIM:
                w = (prod_r[2] - prod_r[0]) * n / RETRIEVE["production"]
                strips.add(rect_from((x1 - w, prod_r[1], x1, prod_r[3]), LIVE_C, 0.18, stroke=S.BG, sw=1.5))
                s_labels.append(name)
                x1 -= w
            self.play(tok.animate.move_to(r_lit.get_center()), FadeOut(frac), run_time=0.8)
            self.play(FadeIn(r_lit), ret.label.animate.move_to(r_lit).shift(LEFT * 0.4).set_color(S.WHITE), run_time=0.8)
            self.bring_to_front(ret.label, tok)
            vo.wait_until("and even inside it")
            dimc = callout("switched off inside the slice", s_labels, LIVE_C, width=5.8).move_to([3.55, -0.9, 0])
            hook = Line(strips.get_right(), dimc.get_left(), color=LIVE_C, stroke_width=2).set_opacity(0.7)
            self.play(FadeIn(strips), Create(hook), FadeIn(dimc, shift=LEFT * 0.2), run_time=1.0)
            self.bring_to_front(tok)
            vo.wait_until("Out to the Knowledge Base")
            kb = aws("AWS", "Knowledge Base", width=3.4).move_to([4.6, 0.4, 0])
            self.play(FadeOut(dimc), FadeOut(hook), FadeIn(kb), run_time=0.6)
            kb_in = [kb.get_left()[0] - 0.05, kb.get_center()[1], 0]
            p_out = VMobject().set_points_as_corners([tok.get_center(), [0.4, 0.3, 0], kb_in])
            self.play(MoveAlongPath(tok, p_out), run_time=0.9)
            pc = passage_card().next_to(kb, DOWN, buff=0.25)
            self.play(FadeIn(pc, shift=DOWN * 0.1), FadeOut(tok), run_time=0.6)
            vo.wait_until("and back comes")
            self.play(pc.animate.move_to([-1.1, -0.85, 0]), run_time=1.2)
            self.play(Indicate(pc[1][1][0], color=QUERY_C), run_time=vo.remaining(minimum=0.5))

        # 6 ---------------------------------------------------------------- the two counters
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(pc), FadeOut(nova), FadeOut(kb), FadeOut(q), run_time=0.6)
            lit = VGroup(web.box, v_lit, r_lit)
            self.play(*[Indicate(m, color=LIVE_C, scale_factor=1.03) for m in lit], run_time=1.0)
            c1 = VGroup(sans("on the call path", 22, S.GREY),
                        mono(f"{fmt(LIVE_PATH)} / {fmt(CODE_TOTAL)}", 26, LIVE_C),
                        mono("≈ 28 %", 40, LIVE_C),
                        evidence_tag("measured", size=20)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            c1.move_to([4.5, 1.7, 0]).align_to([2.7, 0, 0], LEFT)
            vo.wait_until("The files on the call path")
            self.play(FadeIn(c1, shift=LEFT * 0.2), run_time=0.8)
            vo.wait_until("But the lines")
            c2 = VGroup(sans("actually runs in one call", 22, GUESS_C),
                        mono("≈ 4,300 ≈ 20 %", 28, GUESS_C),
                        mono(RUNS_SUM_LABEL, 20, S.GREY),
                        evidence_tag("inferred", size=20)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            c2.next_to(c1, DOWN, buff=0.45, aligned_edge=LEFT)
            self.play(FadeIn(c2, shift=LEFT * 0.2), run_time=0.8)
            vo.wait_until("and exercise six")
            ex = chip("settled by exercise 6", GUESS_C, size=22, mono_font=False).next_to(c2, DOWN, buff=0.3, aligned_edge=LEFT)
            self.play(FadeIn(ex, scale=1.2), run_time=0.5)
            self.wait(vo.remaining(minimum=0.2))

        # 7 ---------------------------------------------------------------- hop overlay
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(c1), FadeOut(c2), FadeOut(ex), run_time=0.6)
            cap = serif("the treemap is a map of code, not of processes", 30, S.WHITE).move_to([0, 3.35, 0])
            self.play(Write(cap), run_time=1.2)
            vo.wait_until("Draw the running")
            veil = VGroup(*[rect_from(tm.cells[n], S.BG, 0.75, stroke=S.BG, sw=0) for n in FOLDERS
                            if n not in ("src/web", "src/voice", "src/retrieve")])
            self.play(FadeIn(veil), run_time=0.6)
            # web container: a C-shape around web + voice that skips the retrieve tile between them
            L, Li, R, T, B = -2.61 - 0.3, -2.61 - 0.05, 0.4 + 0.08, 2.9 + 0.08, -2.6 - 0.08
            ym1, ym2 = 0.37 - 0.03, -1.98 + 0.03
            webc = Polygon([L, T, 0], [R, T, 0], [R, ym1, 0], [Li, ym1, 0], [Li, ym2, 0], [R, ym2, 0], [R, B, 0],
                           [L, B, 0], stroke_color=PROC_C, stroke_width=3.5).set_fill(PROC_C, 0.05)
            webc_lab = VGroup(sans("web container", 20, PROC_C)).next_to([(L + R) / 2, T, 0], UP, buff=0.06)
            webc_lab.align_to(webc, LEFT)
            libtag = chip("LIBRARY", "#9ADCEB", size=20).next_to(v_lit.get_corner(UR), DL, buff=0.1)
            rr = (rcell[0] + 0.1, rcell[1] + 0.1, rcell[2] - 0.1, rcell[3] - 0.1)
            retc = rect_from(rr, RPROC_C, 0.05, stroke=RPROC_C, sw=3.5)
            retc_lab = sans("retrieve container", 20, RPROC_C).next_to(retc.get_corner(DL), UR, buff=0.08)
            br2 = br
            self.play(Create(webc), FadeIn(webc_lab), FadeOut(cap), run_time=1.0)
            self.play(FadeIn(libtag), run_time=0.4)
            vo.wait_until("Inside that container")
            self.play(Indicate(libtag, scale_factor=1.3), run_time=0.8)
            self.play(Create(retc), FadeIn(retc_lab), run_time=0.8)
            nova = aws("AWS", "Nova 2.5 Sonic", width=3.4).move_to([4.6, 2.3, 0])
            kb = aws("AWS", "Knowledge Base", width=3.4).move_to([4.6, -0.6, 0])
            # hop ①: browser ⇄ web
            h1 = DoubleArrow(br2.get_right() + RIGHT * 0.05, [-2.61 - 0.35, -2.6, 0], color=QUERY_C, buff=0.05,
                             stroke_width=4, tip_length=0.16)
            b1 = hop_badge(1, QUERY_C).next_to(h1, UP, buff=0.05)
            # hop ②: voice ⇄ Nova
            h2 = DoubleArrow([0.5, 2.3, 0], nova.get_left() + LEFT * 0.05, color=AWS_C, buff=0.05,
                             stroke_width=4, tip_length=0.16)
            b2 = hop_badge(2, AWS_C).next_to(h2, UP, buff=0.05)
            # hop ③: voice → retrieve (HTTP), then retrieve → KB
            h3 = Arrow([-0.4, 0.95, 0], [-0.4, -0.25, 0], color=S.PINK, buff=0.0, stroke_width=5, tip_length=0.2)
            b3 = hop_badge(3, S.PINK).next_to(h3, LEFT, buff=0.08)
            h3b = Arrow([0.5, -0.6, 0], kb.get_left() + LEFT * 0.05, color=S.PINK, buff=0.05, stroke_width=4,
                        tip_length=0.16)
            legend = VGroup(
                VGroup(hop_badge(1, QUERY_C), mono("WebSocket /ws/voice", 20, QUERY_C)).arrange(RIGHT, buff=0.15),
                VGroup(hop_badge(2, AWS_C), sans("two-way stream to Nova", 20, AWS_C)).arrange(RIGHT, buff=0.15),
                VGroup(hop_badge(3, S.PINK), mono("HTTP POST /retrieve", 20, S.PINK)).arrange(RIGHT, buff=0.15),
            ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([4.5, -2.15, 0])
            self.play(GrowFromCenter(h1), FadeIn(b1), FadeIn(legend[0]), run_time=0.8)
            vo.wait_until("It streams audio")
            self.play(FadeIn(nova), GrowFromCenter(h2), FadeIn(b2), FadeIn(legend[1]), run_time=0.9)
            vo.wait_until("and when it needs")
            self.play(GrowArrow(h3), FadeIn(b3), FadeIn(legend[2]), run_time=0.8)
            self.play(FadeIn(kb), GrowArrow(h3b), run_time=0.7)
            vo.wait_until("Three conversations")
            tags = VGroup(evidence_tag("code", size=20), see_chips("E3", "E4", size=20)).arrange(RIGHT, buff=0.3)
            tags.move_to([0, 3.3, 0])
            self.play(Indicate(legend, scale_factor=1.05), FadeIn(tags), run_time=vo.remaining(minimum=0.8))

        # 8 ---------------------------------------------------------------- the question for the episode
        with self.voiceover(SAY[7]) as vo:
            overlay = VGroup(webc, webc_lab, libtag, retc, retc_lab, nova, kb, h1, b1, h2, b2, h3, b3, h3b, legend,
                             tags, br, br_lab)
            self.play(FadeOut(overlay), FadeOut(veil), run_time=0.8)
            qq = serif("So what are the other three quarters for, and why did we write them?", 28, QUERY_C)
            qq.move_to([-0.3, -3.1, 0])
            self.play(Write(qq), run_time=2.0)
            vo.wait_until("Part one")
            p1 = chip("Part 1 · what for", S.WHITE, size=24, mono_font=False).move_to([4.5, 1.0, 0])
            p2 = chip("Part 2 · when, why, who", S.WHITE, size=24, mono_font=False).move_to([4.5, -0.2, 0])
            self.play(FadeIn(p1, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("Part two")
            self.play(FadeIn(p2, shift=LEFT * 0.2), run_time=0.6)
            self.wait(vo.remaining(minimum=0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
