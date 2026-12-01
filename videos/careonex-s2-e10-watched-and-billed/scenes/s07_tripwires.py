"""S07 · Three tripwires.

1. Three ORANGE smoke detectors, one per row, each with its rule card (MEASURED, alarms.sh in DRY_RUN). The
   AlarmChain buckets demonstrate each in turn: one RED token → 5xx ALARM; three tokens in one bucket → fallbacks
   ALARM; three RED p95 buckets in a row (one reset under 800) → latency ALARM.
2. notBreaching: every bucket becomes an empty dashed box; all three lights back to WHITE OK.
3. FallbackStopwatch: hand sweeps 165 → 559; the 1000 cliff and the 800 edge light; at 2 vCPU 976 (runbook row).
4. The hand passes 1000: the gear greys, passages leave in Bedrock's order, one RED token drops. Missing model: the
   hand never starts, token drops anyway. Then the 2×2 "which alarm catches which failure".
5. Quick check q3. 6. Answer + traffic gauge.
"""

from manim import *

from explainer.scene import VoiceScene
from common import (ALARMS, AWS_C, ERR_C, LIB_C, NARRATION, OK_C, QUESTION_C, S, WHICH_ALARM, answer_card,
                    evidence_tag, mono, p1_tracker, passage_card, quick_check, sans, serif, set_state, smoke_detector,
                    tag_box)

SAY = NARRATION["S07"]
SZ = 20
ROW_Y = [1.95, 0.05, -1.85]
DET_X = -5.75


def token(r=0.1):
    return Dot(radius=r, color=ERR_C)


def gear(radius=0.38, color=LIB_C):
    body = Circle(radius=radius, stroke_color=color, stroke_width=3).set_fill(color, 0.25)
    hub = Circle(radius=radius * 0.3, stroke_color=color, stroke_width=2)
    teeth = VGroup()
    for i in range(8):
        a = i * TAU / 8
        t = Rectangle(width=radius * 0.32, height=radius * 0.32, stroke_width=0).set_fill(color, 1)
        t.move_to([np.cos(a) * radius * 1.08, np.sin(a) * radius * 1.08, 0]).rotate(a)
        teeth.add(t)
    return VGroup(teeth, body, hub)


def bucket_box(w=0.62, h=1.1, dashed=False, color=S.GREY):
    r = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2.5)
    return DashedVMobject(r, num_dashes=18) if dashed else r


class Tripwires(VoiceScene):
    def construct(self):
        trk = p1_tracker("dashboard / alarm", size=SZ).shift(DOWN * 0.26)
        self.add(trk)

        # ------------------------------------------------------------ three detectors with their rule cards
        dets, cards = VGroup(), VGroup()
        for (name, metric, rule, per), y in zip(ALARMS, ROW_Y):
            d = smoke_detector(None, "OK", radius=0.45).move_to([DET_X, y, 0])
            wire = Line([DET_X, y + 0.45, 0], [DET_X, y + 0.75, 0], color=AWS_C, stroke_width=2)
            d.add(wire)
            c = VGroup(mono(name, SZ, AWS_C), mono(metric, SZ, S.WHITE), mono(f"{rule} · {per}", SZ, QUESTION_C)
                       ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            c.next_to(d, RIGHT, buff=0.35).set_y(y)
            dets.add(d)
            cards.add(c)
        ok_words = VGroup(*[mono("OK", 22, S.WHITE).next_to(d[0], DOWN, buff=0.12) for d in dets])

        def light(i, state):
            d = dets[i]
            new_word = mono(state, 22, {"OK": S.WHITE, "ALARM": ERR_C}[state]).next_to(d[0], DOWN, buff=0.12)
            return [Transform(d.lights, set_state(d, state)), Transform(ok_words[i], new_word),
                    d[0].animate.set_fill(ERR_C if state == "ALARM" else AWS_C, 0.35 if state == "ALARM" else 0.12)]

        DX = 2.3   # demo area starts here
        with self.voiceover(SAY[0]) as vo:
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.3) for d in dets], lag_ratio=0.25),
                      FadeIn(ok_words), run_time=1.2)
            tag = evidence_tag("measured", "alarms.sh, DRY_RUN", SZ).move_to([-3.6, -3.2, 0])
            self.play(FadeIn(tag), run_time=0.4)

            # 1: 5xx, one bucket, threshold 1
            vo.wait_until("The first")
            self.play(FadeIn(cards[0], shift=RIGHT * 0.2), run_time=0.6)
            b1 = bucket_box().move_to([DX + 1.2, ROW_Y[0], 0])
            b1l = sans("5 min", SZ, S.GREY).next_to(b1, DOWN, buff=0.06)
            self.play(Create(b1), FadeIn(b1l), run_time=0.5)
            t1 = token().move_to(b1.get_top() + UP * 0.6)
            self.play(FadeIn(t1), run_time=0.2)
            self.play(t1.animate.move_to(b1.get_bottom() + UP * 0.15), run_time=0.5, rate_func=rush_into)
            self.play(b1.animate.set_stroke(ERR_C), *light(0, "ALARM"), run_time=0.5)

            # 2: fallbacks, one bucket, three tokens
            vo.wait_until("The second")
            self.play(FadeIn(cards[1], shift=RIGHT * 0.2), run_time=0.6)
            b2 = bucket_box().move_to([DX + 1.2, ROW_Y[1], 0])
            b2l = sans("5 min", SZ, S.GREY).next_to(b2, DOWN, buff=0.06)
            th = DashedLine(b2.get_left() + LEFT * 0.25 + UP * (-0.55 + 0.15 + 2 * 0.24 + 0.12),
                            b2.get_right() + RIGHT * 0.25 + UP * (-0.55 + 0.15 + 2 * 0.24 + 0.12),
                            color=AWS_C, dash_length=0.06)
            thl = mono("3", SZ, AWS_C).next_to(th, RIGHT, buff=0.1)
            self.play(Create(b2), FadeIn(b2l), Create(th), FadeIn(thl), run_time=0.5)
            toks2 = VGroup()
            for k in range(3):
                t = token().move_to(b2.get_top() + UP * 0.6)
                self.add(t)
                self.play(t.animate.move_to(b2.get_bottom() + UP * (0.15 + 0.24 * k)), run_time=0.35,
                          rate_func=rush_into)
                toks2.add(t)
            self.play(b2.animate.set_stroke(ERR_C), *light(1, "ALARM"), run_time=0.5)

            # 3: latency, p95 bars per bucket, three in a row
            vo.wait_until("The third is")
            self.play(FadeIn(cards[2], shift=RIGHT * 0.2), run_time=0.6)
            vals = [880, 930, 700, 860, 910, 950]
            H, VMAX = 1.1, 1200
            bx = [DX + 0.1 + i * 0.72 for i in range(len(vals))]
            bks = VGroup(*[bucket_box(w=0.56, h=H).move_to([x, ROW_Y[2], 0]) for x in bx])
            base = ROW_Y[2] - H / 2
            th3 = DashedLine([bx[0] - 0.4, base + H * 800 / VMAX, 0], [bx[-1] + 0.4, base + H * 800 / VMAX, 0],
                             color=AWS_C, dash_length=0.06)
            th3l = mono("800", SZ, AWS_C).next_to(th3, LEFT, buff=0.08)
            self.play(Create(bks), Create(th3), FadeIn(th3l), run_time=0.6)
            fuse = mono("in a row: 0 / 3", SZ, S.WHITE).move_to([bx[2] + 0.36, base - 0.3, 0])
            self.play(FadeIn(fuse), run_time=0.2)
            bars, run = VGroup(), 0
            for i, v in enumerate(vals):
                hot = v > 800
                run = run + 1 if hot else 0
                bar = Rectangle(width=0.4, height=H * v / VMAX, stroke_width=0).set_fill(ERR_C if hot else S.GREY, 0.85)
                bar.move_to([bx[i], base + bar.height / 2, 0])
                bars.add(bar)
                nf = mono(f"in a row: {run} / 3" + ("" if hot else "  reset"), SZ,
                          ERR_C if run == 3 else (S.WHITE if hot else S.GREY)).move_to(fuse)
                self.play(GrowFromEdge(bar, DOWN), Transform(fuse, nf),
                          bks[i].animate.set_stroke(ERR_C if hot else S.GREY), run_time=0.45)
            self.play(*light(2, "ALARM"), run_time=0.5)

            vo.wait_until("Fifteen minutes")
            fifteen = serif("15 minutes of smoke, not one burnt toast", 22, QUESTION_C)
            fifteen.move_to([3.45, -3.2, 0])
            self.play(FadeIn(fifteen, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ------------------------------------------------------------ notBreaching: empty buckets read as fine
        with self.voiceover(SAY[1]) as vo:
            demo = VGroup(b1, b1l, t1, b2, b2l, th, thl, toks2, bks, bars, th3, th3l, fuse, fifteen)
            self.play(FadeOut(demo), *light(0, "OK"), *light(1, "OK"), *light(2, "OK"), run_time=0.8)
            empties = VGroup()
            for y in ROW_Y:
                row = VGroup(*[bucket_box(w=0.56, dashed=True) for _ in range(4)]).arrange(RIGHT, buff=0.18)
                row.move_to([DX + 1.6, y, 0])
                empties.add(row)
            self.play(LaggedStart(*[Create(r) for r in empties], lag_ratio=0.2), run_time=1.0)
            nb = VGroup(mono("notBreaching", 24, S.WHITE), serif(": no data counts as fine", 26, S.WHITE)
                        ).arrange(RIGHT, buff=0.1)
            nbg = RoundedRectangle(width=nb.width + 0.4, height=nb.height + 0.3, corner_radius=0.1,
                                   stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 0.95)
            nbc = VGroup(nbg, nb.move_to(nbg)).move_to([2.6, -3.1, 0])
            vo.wait_until("A quiet night")
            self.play(FadeIn(nbc, shift=UP * 0.15), run_time=0.5)
            self.play(*[Indicate(d.lights[0], color=S.WHITE, scale_factor=1.8) for d in dets], run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(dets, cards, ok_words, empties, nbc, tag)), run_time=0.6)

        # ------------------------------------------------------------ the stopwatch
        C = np.array([-3.5, -0.55, 0])
        R = 2.05
        FULL = 1200

        def ang(v):
            return PI / 2 - TAU * v / FULL

        def at(v, r):
            return C + r * np.array([np.cos(ang(v)), np.sin(ang(v)), 0])

        face = Circle(radius=R, stroke_color=S.WHITE, stroke_width=3).set_fill(S.GREY_DARKER, 1).move_to(C)
        crown = Rectangle(width=0.3, height=0.2, stroke_color=S.WHITE, stroke_width=2.5).next_to(face, UP, buff=0)
        edge = Arc(radius=R * 0.93, start_angle=ang(1000), angle=ang(800) - ang(1000), arc_center=C,
                   stroke_color=AWS_C, stroke_width=10)
        cliff = Arc(radius=R * 0.93, start_angle=ang(FULL), angle=ang(1000) - ang(FULL), arc_center=C,
                    stroke_color=ERR_C, stroke_width=10)
        minor = VGroup(*[Line(at(v, R * 0.9), at(v, R), color=S.GREY, stroke_width=2) for v in range(0, FULL, 100)])
        zero = mono("0 ms", SZ, S.GREY).move_to(at(0, R) + LEFT * 0.65 + UP * 0.12)
        hand = Line(C, at(0, R * 0.82), color=S.WHITE, stroke_width=5)
        pin = Dot(C, radius=0.07, color=S.WHITE)
        g = gear(0.34).move_to(C + DOWN * 0.72 + LEFT * 0.5)
        gl = sans("reranker", SZ, LIB_C).next_to(g, DOWN, buff=0.08)
        watch = VGroup(face, crown, minor, zero, g, gl, hand, pin)

        TICKS = [(165, S.WHITE), (559, S.WHITE), (800, AWS_C), (976, "#F59A8F"), (1000, ERR_C)]
        tick_m = {}
        for v, c in TICKS:
            tk = Line(at(v, R * 0.78), at(v, R * 1.08), color=c, stroke_width=5)
            lab = mono(f"{v:,}", SZ, c)
            off = {976: 0.42, 1000: 0.42}.get(v, 0.38)
            lab.move_to(at(v, R + off))
            if v == 976:
                lab.shift(DOWN * 0.12 + LEFT * 0.05)
            if v == 1000:
                lab.shift(UP * 0.14)
            tick_m[v] = VGroup(tk, lab)

        LX = 0.35
        legend_rows = {165: ("165 ms", "MacBook median, 31 lookups", S.WHITE),
                       559: ("559 ms", "4 vCPU median, Fargate", S.WHITE),
                       1000: ("1,000 ms", "the deadline: the cliff", ERR_C),
                       800: ("800 ms", "the p95 alarm: the edge", AWS_C),
                       976: ("976 ms", "2 vCPU median", "#F59A8F")}
        legend = {}
        for i, v in enumerate([165, 559, 1000, 800, 976]):
            a, b, c = legend_rows[v]
            row = VGroup(mono(a, 24, c), serif(b, 24, S.WHITE)).arrange(RIGHT, buff=0.25)
            row.move_to([LX, 1.95 - i * 0.62, 0]).align_to([LX, 0, 0], LEFT)
            legend[v] = row

        state = {"v": 0.0}

        def sweep(to, rt, spin=True):
            d = to - state["v"]
            state["v"] = to
            anims = [Rotate(hand, angle=-TAU * d / FULL, about_point=C)]
            if spin:
                anims.append(Rotate(g, angle=-TAU * max(0.6, abs(d) / 300), about_point=g.get_center()))
            return AnimationGroup(*anims, run_time=rt, rate_func=linear)

        with self.voiceover(SAY[2]) as vo:
            why = serif("Why 800?", 32, AWS_C).move_to([3.2, 2.65, 0])
            self.play(FadeIn(why), run_time=0.4)
            vo.wait_until("Watch the reranker")
            self.play(FadeIn(watch, scale=0.9), run_time=0.8)
            vo.wait_until("On a MacBook")
            self.play(sweep(165, 1.0), run_time=1.0)
            self.play(FadeIn(tick_m[165]), FadeIn(legend[165], shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("On Fargate")
            self.play(sweep(559, 1.4), run_time=1.4)
            self.play(FadeIn(tick_m[559]), FadeIn(legend[559], shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("At one thousand")
            self.play(Create(cliff), FadeIn(tick_m[1000]), FadeIn(legend[1000], shift=LEFT * 0.2), run_time=0.7)
            self.play(Flash(at(1000, R * 1.05), color=ERR_C, flash_radius=0.35), run_time=0.5)
            vo.wait_until("Eight hundred means")
            self.play(Create(edge), FadeIn(tick_m[800]), FadeIn(legend[800], shift=LEFT * 0.2), run_time=0.7)
            vo.wait_until("At two v C P U")
            self.play(sweep(976, 1.4), run_time=1.4)
            self.play(FadeIn(tick_m[976]), FadeIn(legend[976], shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("and four lookups")
            rb = serif("2 vCPU: median 976 ms, 4 of 20 fell back", 22, S.WHITE)
            rbg = RoundedRectangle(width=rb.width + 0.35, height=rb.height + 0.28, corner_radius=0.1,
                                   stroke_color="#F59A8F", stroke_width=2).set_fill(S.BG, 0.95)
            rbc = VGroup(rbg, rb.move_to(rbg)).move_to([0, -1.25, 0]).align_to([-0.9, 0, 0], LEFT)
            self.play(FadeIn(rbc, shift=UP * 0.1), Indicate(tick_m[976], color="#F59A8F"), run_time=0.7)
            vo.wait_until("That's why")
            four = VGroup(sans("so the service moved to", 24, S.WHITE), mono("4 vCPU", 26, OK_C)).arrange(RIGHT, buff=0.15)
            four.next_to(rbc, DOWN, buff=0.3).align_to(rbc, LEFT)
            self.play(FadeIn(four, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        side = VGroup(why, rbc, four, *legend.values())
        self.play(FadeOut(side), run_time=0.5)

        # ------------------------------------------------------------ past the cliff; the missing model
        bk = bucket_box(w=0.9, h=1.3).move_to([4.6, -1.6, 0])
        bkl = VGroup(mono("RerankFallback", SZ, AWS_C), sans("per 5 minutes", SZ, S.GREY)).arrange(DOWN, buff=0.05)
        bkl.next_to(bk, DOWN, buff=0.1)
        with self.voiceover(SAY[3]) as vo:
            self.play(Create(bk), FadeIn(bkl), run_time=0.5)
            self.play(sweep(1030, 0.8), run_time=0.8)
            self.play(g.animate.set_color(S.GREY), gl.animate.set_color(S.GREY), Flash(at(1000, R), color=ERR_C),
                      run_time=0.6)
            dropped = serif("the model is dropped mid-thought", 24, S.GREY).move_to([2.6, 0.3, 0])
            self.play(FadeIn(dropped), run_time=0.3)
            vo.wait_until("the passages leave")
            pcs = VGroup(*[passage_card(f"passage {i} · Bedrock order", width=4.2, size=SZ) for i in (1, 2, 3)])
            pcs.arrange(DOWN, buff=0.12).move_to([3.7, 1.6, 0])
            for p in pcs:
                p.save_state()
                p.move_to(C).scale(0.3).set_opacity(0)
            self.play(LaggedStart(*[Restore(p) for p in pcs], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("and one fallback token")
            tk1 = VGroup(token(0.13), mono("RerankFallback=1", SZ, ERR_C))
            tk1[1].next_to(tk1[0], LEFT, buff=0.12)
            tk1.move_to([4.6 - tk1[1].width / 2 - 0.1, -0.4, 0])
            self.play(FadeIn(tk1), run_time=0.3)
            self.play(tk1[0].animate.move_to(bk.get_bottom() + UP * 0.2), FadeOut(tk1[1]), run_time=0.6,
                      rate_func=rush_into)
            vo.wait_until("If the model is missing")
            self.play(FadeOut(pcs), FadeOut(dropped), run_time=0.4)
            missing = DashedVMobject(RoundedRectangle(width=1.5, height=0.7, corner_radius=0.1, stroke_color=LIB_C,
                                                      stroke_width=2.5), num_dashes=24).move_to(g)
            ml = sans("no model", SZ, LIB_C).move_to(missing)
            back = -TAU * state["v"] / FULL
            state["v"] = 0
            self.play(FadeOut(g), FadeOut(gl), FadeIn(missing), FadeIn(ml),
                      Rotate(hand, angle=-back, about_point=C), run_time=0.8)
            zl = serif("0 ms: the hand never starts", 24, S.WHITE).move_to([2.6, 1.6, 0])
            self.play(FadeIn(zl), run_time=0.4)
            vo.wait_until("and the token drops")
            tk2 = token(0.13).move_to(bk.get_top() + UP * 0.8)
            self.play(FadeIn(tk2), run_time=0.2)
            self.play(tk2.animate.move_to(bk.get_bottom() + UP * 0.5), run_time=0.5, rate_func=rush_into)
            cap = serif("p95 can't see this one; the fallback alarm can", 24, QUESTION_C).move_to([2.6, 0.9, 0])
            self.play(FadeIn(cap), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # the 2×2 card (silent hold)
        stage = VGroup(face, crown, minor, zero, hand, pin, edge, cliff, *tick_m.values(), missing, ml, bk, bkl,
                       tk1[0], tk2, zl, cap)
        self.play(FadeOut(stage), run_time=0.6)
        hdr = serif("which alarm catches which failure", 30, S.WHITE).move_to([0, 2.45, 0])
        cells = VGroup()
        for fail, alarm in WHICH_ALARM:
            fr = RoundedRectangle(width=5.6, height=1.9, corner_radius=0.12, stroke_color=S.GREY, stroke_width=2)
            t1_ = serif(fail, 28, ERR_C)
            t2_ = sans(alarm if alarm else "(blank: see next scene)", 24, S.WHITE if alarm else S.GREY)
            VGroup(t1_, t2_).arrange(DOWN, buff=0.2).move_to(fr)
            cells.add(VGroup(fr, t1_, t2_))
        cells.arrange_in_grid(rows=2, cols=2, buff=0.3).move_to([0, -0.4, 0])
        self.play(FadeIn(hdr), LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cells], lag_ratio=0.3),
                  run_time=1.6)
        self.wait(3.0)
        self.play(FadeOut(VGroup(hdr, cells)), run_time=0.5)

        # ------------------------------------------------------------ quick check q3
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("The model folder is missing from the image.\nWhich alarm fires?", width=8.5)
            qc.move_to([0, 0.6, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.wait(2.0)

        with self.voiceover(SAY[5]) as vo:
            ans = answer_card("The fallback alarm, only if 3 callers hit it within 5 minutes.\n"
                              "Rerank latency ≈ 0, so p95 stays quiet.", width=10.5)
            ans.move_to([0, 1.3, 0])
            self.play(FadeOut(qc), FadeIn(ans), run_time=0.6)
            vo.wait_until("And on our real traffic")
            gauge_bx = VGroup()
            for n in (2, 3, 2):
                b = bucket_box(w=0.7, h=1.2)
                dots = VGroup(*[Dot(radius=0.1, color=QUESTION_C) for _ in range(n)]).arrange(UP, buff=0.12)
                dots.move_to(b.get_bottom() + UP * (0.15 + dots.height / 2))
                gauge_bx.add(VGroup(b, dots))
            gauge_bx.arrange(RIGHT, buff=0.3).move_to([-4.0, -1.5, 0])
            thr = DashedLine(gauge_bx.get_left() + LEFT * 0.2, gauge_bx.get_right() + RIGHT * 0.2, color=AWS_C,
                             dash_length=0.06).set_y(gauge_bx.get_bottom()[1] + 1.04)
            glab = VGroup(serif("11-12: 2–3 lookups per bucket", 26, S.WHITE),
                          serif("needs 3 failed lookups in one bucket", 24, S.GREY),
                          mono("monitoring.md:236-238", SZ, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            glab.next_to(gauge_bx, RIGHT, buff=0.6)
            self.play(FadeIn(gauge_bx), Create(thr), FadeIn(glab), run_time=0.8)
            self.wait(max(0.1, vo.remaining() + 0.6))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
