"""S05 · The job graph (V-L JobDAG). READ IN CODE ci.yml:21-23, 44-61, 116-120, 136-139, 175-178, 194-197;
TEAM NOTES times (docs/milestone4/ci/README.md:9-24, first run of PR #23); MEASURED arithmetic
(21 + 87 + 84 = 192 s; 16 billed minutes; 150 / 5,040 minute ceilings); INFERRED the ~8 s of runner start-ups.

1. lint 0-21 s on a time axis.  2. needs: lint fans out; the unit matrix (nine cards, width = time); fail-fast beat.
3. coverage (needs: unit) / integration / build -> system (needs: build).  4. critical path lint -> build -> system.
5. timeout ghosts and the minutes budget.  6. 14 checks = 14 machines.  7. quick check q2.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, JOBS, MONEY_C, NARRATION, QUERY_C, UNIT_SERVICES, UNIT_TIMES, check_chip,
                    container, course_tag, evidence_tag, journey, money_tag, mono, quick_check, runner_box,
                    runner_glyph, sans, serif, text_panel)

SAY = NARRATION["S05"]

T0, K = -6.0, 11.9 / 200        # x of 0 s, units per second
Y_INT, Y_UNIT0, PITCH, Y_COV, Y_CHAIN, Y_AXIS = 2.3, 1.75, 0.32, -1.12, -1.75, -2.4


def X(t: float) -> float:
    return T0 + K * t


def bar(t0: float, t1: float, y: float, h: float, color=CODE_C, fill: float = 0.28) -> Rectangle:
    r = Rectangle(width=K * (t1 - t0), height=h, stroke_color=color, stroke_width=2).set_fill(color, fill)
    return r.move_to([(X(t0) + X(t1)) / 2, y, 0])


def collapsed(r: Rectangle) -> Rectangle:
    """A zero-width copy at the bar's left edge, to grow from."""
    return r.copy().stretch_to_fit_width(0.01).move_to(r.get_left() + RIGHT * 0.005)


def gold_tag(label: str, size: float = 24) -> VGroup:
    """GOLD coin + label (Actions minutes)."""
    coin = Circle(radius=0.15, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.5)
    return VGroup(coin, mono(label, size, MONEY_C)).arrange(RIGHT, buff=0.15)


def light(j: VGroup, names) -> list:
    anims = []
    for n in names:
        bg, t = j.hop[n]
        anims += [bg.animate.set_fill(S.WHITE, 0.95).set_stroke(S.WHITE), t.animate.set_color(S.BG)]
    return anims


class JobDAG(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- lint first
        with self.voiceover(SAY[0]) as vo:
            jr = journey(None, y=3.3, size=20)
            self.play(FadeIn(jr), run_time=0.5)
            self.play(*light(jr, ["lint", "unit", "integration", "build", "system"]), run_time=0.6)
            ct = course_tag("L21", "06:57")
            ct.move_to([6.4 - ct.width / 2, 2.75, 0])
            axis = Line([X(0), Y_AXIS, 0], [X(200), Y_AXIS, 0], color=S.GREY, stroke_width=2)
            ticks = VGroup()
            for t in (0, 50, 100, 150, 200):
                tk = Line([X(t), Y_AXIS - 0.07, 0], [X(t), Y_AXIS + 0.07, 0], color=S.GREY, stroke_width=2)
                lab = mono(f"{t} s" if t in (0, 200) else str(t), 20, S.GREY).next_to(tk, DOWN, buff=0.08)
                ticks.add(tk, lab)
            self.play(Create(axis), FadeIn(ticks), FadeIn(ct), run_time=0.8)
            vo.wait_until("Six jobs")
            count_hint = VGroup(sans("6 jobs", 24, S.WHITE), sans("·", 24, S.GREY), sans("14 checks", 24, S.WHITE)
                                ).arrange(RIGHT, buff=0.15).move_to([3.6, 1.9, 0])
            self.play(FadeIn(count_hint, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Lint goes first")
            lint = bar(0, 21, Y_CHAIN, 0.5)
            lint_t = mono("lint", 22).move_to(lint)
            lint0 = collapsed(lint)
            self.add(lint0)
            self.play(Transform(lint0, lint), run_time=1.2, rate_func=linear)
            self.remove(lint0)
            self.add(lint)
            self.play(FadeIn(lint_t), run_time=0.3)
            vo.wait_until("twenty-one seconds")
            lchip = VGroup(mono("21 s", 22, QUERY_C), mono("ci.yml:21-23", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            lchip.move_to([X(0) + lchip.width / 2, Y_CHAIN + 0.6, 0])
            self.play(FadeIn(lchip, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("If the code fails")
            no_rent = VGroup(runner_glyph(0.4), runner_glyph(0.4), runner_glyph(0.4)).arrange(RIGHT, buff=0.2)
            no_rent.move_to([1.5, 0.3, 0])
            no_lab = serif("no point renting more machines", 24, S.GREY).next_to(no_rent, DOWN, buff=0.2)
            self.play(FadeIn(no_rent), FadeIn(no_lab), run_time=0.6)
            xs = VGroup(*[Line(g.get_corner(DL), g.get_corner(UR), color=BAD_C, stroke_width=4) for g in no_rent])
            self.play(Create(xs), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(VGroup(no_rent, no_lab, xs, lchip, count_hint)), run_time=0.5)

        # 2 ---------------------------------------------------------------- needs: lint, the matrix, fail-fast
        with self.voiceover(SAY[1]) as vo:
            xf = X(21) - 0.2
            fork = Line([X(21) - 0.02, Y_CHAIN + 0.25, 0], [xf, Y_CHAIN + 0.4, 0], color=S.GREY, stroke_width=2.5)
            vline = Line([xf, Y_CHAIN + 0.4, 0], [xf, Y_INT, 0], color=S.GREY, stroke_width=2.5)
            y_mid = Y_UNIT0 - 4 * PITCH
            stub_int = Arrow([xf, Y_INT, 0], [X(21) + 0.01, Y_INT, 0], buff=0, color=S.GREY, stroke_width=2.5,
                             tip_length=0.12, max_tip_length_to_length_ratio=0.8)
            stub_unit = Arrow([xf, y_mid, 0], [X(21) + 0.01, y_mid, 0], buff=0, color=S.GREY, stroke_width=2.5,
                              tip_length=0.12, max_tip_length_to_length_ratio=0.8)
            needs = VGroup(mono("needs:", 20, S.GREY), mono("lint", 20, S.GREY)).arrange(DOWN, buff=0.05,
                                                                                        aligned_edge=RIGHT)
            needs.next_to(vline, LEFT, buff=0.12).set_y(0.3)
            int_slot = DashedVMobject(Rectangle(width=K * 18, height=0.34, stroke_color=S.GREY, stroke_width=1.5),
                                      num_dashes=14).move_to(bar(21, 39, Y_INT, 0.34))
            build_slot = DashedVMobject(Rectangle(width=K * 87, height=0.5, stroke_color=S.GREY, stroke_width=1.5),
                                        num_dashes=40).move_to(bar(21, 108, Y_CHAIN, 0.5))
            vo.wait_until("three lanes")
            self.play(Create(fork), Create(vline), run_time=0.6)
            self.play(GrowArrow(stub_int), GrowArrow(stub_unit), FadeIn(needs), FadeIn(int_slot), FadeIn(build_slot),
                      run_time=0.7)

            # the matrix definition on the right
            rows = ["matrix.include  :52-61"] + [
                f"{s:<9} careonex_{'kb' if s == 'kb-sync' else s}" if s != "web" else "web       ."
                for s in UNIT_SERVICES]
            panel = text_panel(rows, size=20, colors={0: S.GREY})
            panel.move_to([6.35 - panel.width / 2, 0.55, 0])
            ff = VGroup(mono("strategy.fail-fast: false", 20, S.WHITE), mono(":50", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            ff.next_to(panel, DOWN, buff=0.15).align_to(panel, RIGHT)
            vo.wait_until("The unit job is one definition")
            self.play(FadeOut(ct), FadeIn(panel, shift=LEFT * 0.2), run_time=0.7)
            kb_i = UNIT_SERVICES.index("kb-sync") + 1
            circ = SurroundingRectangle(panel.rows[kb_i], color=QUERY_C, buff=0.06, corner_radius=0.06)
            self.play(Create(circ), run_time=0.5)

            cards = [bar(21, 21 + UNIT_TIMES[s], Y_UNIT0 - i * PITCH, 0.2) for i, s in enumerate(UNIT_SERVICES)]
            labels = [mono(s, 20, S.GREY).move_to([X(45) + 0.15, c.get_y(), 0], aligned_edge=LEFT)
                      for s, c in zip(UNIT_SERVICES, cards)]
            seeds = [collapsed(c) for c in cards]
            vo.wait_until("copied nine times")
            proto = seeds[0].copy()
            self.play(FadeIn(proto), run_time=0.2)
            self.play(*[TransformFromCopy(proto, s) for s in seeds], run_time=1.0)
            self.remove(proto)
            vo.wait_until("Each copy has its own check name")
            self.play(LaggedStart(*[FadeIn(lb, shift=LEFT * 0.1) for lb in labels], lag_ratio=0.1), run_time=1.0)
            # grow to half, voice fails
            half = [c.copy().stretch_to_fit_width(c.width * 0.55).align_to(c, LEFT) for c in cards]
            vo.wait_until("so a red check")
            vi = UNIT_SERVICES.index("voice")
            self.play(*[Transform(s, h) for s, h in zip(seeds, half)], run_time=0.8, rate_func=linear)
            self.play(seeds[vi].animate.set_stroke(BAD_C).set_fill(BAD_C, 0.6), labels[vi].animate.set_color(BAD_C),
                      run_time=0.4)
            fail = check_chip("unit (voice)", "failed", size=20).next_to(labels[vi], RIGHT, buff=0.2)
            ill = evidence_tag("illustration").next_to(fail, DOWN, buff=0.08).align_to(fail, RIGHT)
            self.play(FadeIn(fail, shift=LEFT * 0.1), FadeIn(ill), run_time=0.5)
            vo.wait_until("And fail fast is off")
            self.play(FadeIn(ff), Indicate(ff[0], color=QUERY_C, scale_factor=1.05), run_time=0.8)
            ghost = VGroup(*[Line(cards[i].get_corner(DL) + LEFT * 0.03, cards[i].get_corner(UR) + RIGHT * 0.03,
                                  color=S.GREY, stroke_width=3)
                             for i in range(9) if i != vi]).set_opacity(0.0)
            glab = mono("if true:", 20, S.GREY).next_to(labels[0], RIGHT, buff=0.3).set_opacity(0.0)
            self.play(ghost.animate.set_opacity(0.8), glab.animate.set_opacity(1), run_time=0.5)
            self.play(ghost.animate.set_opacity(0.0), glab.animate.set_opacity(0), run_time=0.5)
            self.remove(ghost, glab)
            self.play(*[Transform(seeds[i], cards[i]) for i in range(9) if i != vi],
                      run_time=max(0.6, vo.remaining() - 0.3), rate_func=linear)

        # 3 ---------------------------------------------------------------- coverage, integration, build -> system
        with self.voiceover(SAY[2]) as vo:
            vcard = cards[vi]
            self.play(FadeOut(VGroup(panel, circ, ff, fail, ill)), Transform(seeds[vi], vcard),
                      labels[vi].animate.set_color(S.GREY), run_time=0.6)
            for i in range(9):
                self.remove(seeds[i])
                self.add(cards[i])
            stack = VGroup(*cards)
            cov = bar(45, 51, Y_COV, 0.24, color=CODE_C)
            cov_l = VGroup(mono("coverage", 20, S.WHITE), mono("· 6 s · needs: unit", 20, S.GREY)
                           ).arrange(RIGHT, buff=0.12).next_to(cov, RIGHT, buff=0.12)
            fan = VGroup(Arrow([X(42), cards[-1].get_bottom()[1] - 0.02, 0], [X(45) + 0.02, Y_COV, 0], buff=0,
                               color=S.GREY, stroke_width=2.5, tip_length=0.12))
            vo.wait_until("Coverage waits")
            self.play(GrowArrow(fan[0]), Indicate(stack, color=S.WHITE, scale_factor=1.02), run_time=1.0)
            cov0 = collapsed(cov)
            self.add(cov0)
            self.play(Transform(cov0, cov), FadeIn(cov_l), run_time=0.6)
            self.remove(cov0)
            self.add(cov)

            integ = bar(21, 39, Y_INT, 0.34)
            int_l = VGroup(mono("integration", 20, S.WHITE), mono("· 18 s", 20, S.GREY)
                           ).arrange(RIGHT, buff=0.12).next_to(integ, RIGHT, buff=0.12)
            vo.wait_until("Integration runs alongside")
            i0 = collapsed(integ)
            self.add(i0)
            self.play(Transform(i0, integ), FadeOut(int_slot), run_time=0.9, rate_func=linear)
            self.remove(i0)
            self.add(integ)
            self.play(FadeIn(int_l), run_time=0.3)

            build = bar(21, 108, Y_CHAIN, 0.5)
            build_t = VGroup(mono("build", 22), mono("· 87 s", 20, S.GREY)).arrange(RIGHT, buff=0.12
                                                                                              ).move_to(build)
            vo.wait_until("Build makes")
            b0 = collapsed(build)
            self.add(b0)
            self.play(Transform(b0, build), FadeOut(build_slot), run_time=1.8, rate_func=linear)
            self.remove(b0)
            self.add(build)
            self.play(FadeIn(build_t), run_time=0.3)
            system = bar(108, 192, Y_CHAIN, 0.5)
            sys_t = VGroup(mono("system", 22), mono("· 84 s", 20, S.GREY)).arrange(RIGHT, buff=0.12).move_to(system)
            nb = VGroup(mono("needs: build", 20, S.GREY), mono("(:195)", 20, S.GREY)).arrange(RIGHT, buff=0.15)
            nb.next_to(system, UP, buff=0.12).align_to(system, RIGHT)
            joint = Arrow([X(108) - 0.25, Y_CHAIN, 0], [X(108) + 0.25, Y_CHAIN, 0], buff=0,
                          color=S.WHITE, stroke_width=3, tip_length=0.12).set_z_index(3)
            vo.wait_until("and only if")
            self.play(FadeIn(nb), GrowArrow(joint), run_time=0.5)
            vo.wait_until("does the system job")
            s0 = collapsed(system)
            self.add(s0)
            self.play(Transform(s0, system), run_time=max(0.8, vo.remaining() - 0.5), rate_func=linear)
            self.remove(s0)
            self.add(system)
            self.play(FadeIn(sys_t), run_time=0.3)

        dag = VGroup(axis, ticks, lint, lint_t, fork, vline, stub_int, stub_unit, needs, stack, *labels, fan, cov,
                     cov_l, integ, int_l, build, build_t, system, sys_t, nb, joint)

        # 4 ---------------------------------------------------------------- the critical path
        with self.voiceover(SAY[3]) as vo:
            end = DashedLine([X(200), Y_AXIS, 0], [X(200), 0.9, 0], color=S.WHITE, stroke_width=2, dash_length=0.08)
            end_l = mono("3 min 20 s", 22, S.WHITE).next_to(end, UP, buff=0.1).align_to(end, RIGHT).shift(RIGHT * 0.3)
            vo.wait_until("The first run took")
            self.play(Create(end), FadeIn(end_l), run_time=0.8)
            vo.wait_until("one chain")
            hl = VGroup(*[SurroundingRectangle(m, color=QUERY_C, buff=0.04, stroke_width=5)
                          for m in (lint, build, system)])
            for h in hl:
                self.play(Create(h), run_time=0.45)
            vo.wait_until("That is one hundred")
            sum_t = mono("21 + 87 + 84 = 192 s = 3 min 12 s", 22, QUERY_C).move_to([2.9, -0.45, 0])
            brace = BraceBetweenPoints([X(0), Y_CHAIN + 0.3, 0], [X(192), Y_CHAIN + 0.3, 0], direction=UP,
                                       color=QUERY_C)
            self.play(FadeOut(nb), run_time=0.3)
            brace.stretch_to_fit_height(0.2)
            brace.move_to([(X(0) + X(192)) / 2, Y_CHAIN + 0.42, 0])
            self.play(FadeIn(brace), Write(sum_t), run_time=0.9)
            vo.wait_until("the other eight")
            plus = VGroup(mono("+ ~8 s runner start-ups = 3 min 20 s", 20, S.WHITE))
            plus.next_to(sum_t, UP, buff=0.18).align_to(sum_t, RIGHT)
            plus.add(evidence_tag("inferred").next_to(plus, LEFT, buff=0.15))
            self.play(FadeIn(plus, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("The unit tests")
            side = serif("side street", 28, S.GREY).move_to([-0.6, Y_UNIT0 - 2 * PITCH, 0])
            self.play(stack.animate.set_opacity(0.3), *[lb.animate.set_opacity(0.3) for lb in labels],
                      fan.animate.set_opacity(0.3), FadeIn(side), run_time=0.8)
            tags = VGroup(evidence_tag("notes", "times: docs/milestone4/ci/README.md"), evidence_tag("measured", "sums")
                          ).arrange(RIGHT, buff=0.4).move_to([0, -3.25, 0])
            self.play(FadeIn(tags), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
            extra = VGroup(end, end_l, hl, brace, sum_t, plus, side, tags)

        # 5 ---------------------------------------------------------------- timeouts and the minutes budget
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(extra), FadeOut(dag), run_time=0.6)
            head = VGroup(mono("timeout-minutes", 24, S.WHITE), evidence_tag("code", "ci.yml")
                          ).arrange(RIGHT, buff=0.3)
            head.move_to([-6.2 + head.width / 2, 2.75, 0])
            KM, X0 = 0.42, -3.6
            jobs = [("lint", 21, 5), ("unit ×9", 24, 10), ("coverage", 6, 5), ("integration", 18, 10),
                    ("build", 87, 20), ("system", 84, 20)]
            rowsg, reals, ghosts, glabs = VGroup(), VGroup(), VGroup(), VGroup()
            for i, (name, sec, tmo) in enumerate(jobs):
                y = 2.1 - i * 0.48
                lab = mono(name, 20, S.WHITE).move_to([X0 - 0.25, y, 0], aligned_edge=RIGHT)
                r = Rectangle(width=max(0.05, KM * sec / 60), height=0.3, stroke_width=0).set_fill(CODE_C, 0.9)
                r.move_to([X0 + r.width / 2, y, 0])
                g = DashedVMobject(Rectangle(width=KM * tmo, height=0.3, stroke_color=S.GREY, stroke_width=1.5),
                                   num_dashes=int(8 + tmo * 1.5)).move_to([X0 + KM * tmo / 2, y, 0])
                gl = mono(f"{tmo} min", 20, S.GREY).next_to(g, RIGHT, buff=0.12)
                rowsg.add(lab)
                reals.add(r)
                ghosts.add(g)
                glabs.add(gl)
            ax = Line([X0, -0.75, 0], [X0 + KM * 20, -0.75, 0], color=S.GREY, stroke_width=2)
            axt = VGroup(*[mono(f"{m}" if m else "0 min", 20, S.GREY).move_to([X0 + KM * m, -1.0, 0])
                           for m in (0, 5, 10, 15, 20)])
            vo.wait_until("Each job also has a timeout")
            self.play(FadeIn(head), FadeIn(rowsg), Create(ax), FadeIn(axt), run_time=0.8)
            self.play(LaggedStart(*[GrowFromEdge(r, LEFT) for r in reals], lag_ratio=0.1), run_time=0.8)
            vo.wait_until("GitHub would let")
            dflt = VGroup(serif("GitHub's default: 6 hours = 360 min,", 24, S.GREY),
                          serif("18 times this whole axis →", 24, S.GREY)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            dflt.move_to([6.4 - dflt.width / 2, 2.65, 0])
            darr = VGroup()
            vo.wait_until("ours stop at")
            self.play(LaggedStart(*[AnimationGroup(Create(g), FadeIn(gl)) for g, gl in zip(ghosts, glabs)],
                                  lag_ratio=0.15), run_time=1.6)
            self.play(FadeIn(dflt), run_time=0.7)
            vo.wait_until("because one hung job")
            self.play(Indicate(ghosts[5], color=MONEY_C, scale_factor=1.02), Indicate(ghosts[4], color=MONEY_C,
                                                                                    scale_factor=1.02), run_time=1.0)
            vo.wait_until("A normal run costs")
            mt = gold_tag("≈ 16 billed min / run").move_to([-3.2, -1.55, 0])
            self.play(FadeIn(mt, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("so the free plan")
            runs = serif("→ about 125 runs a month on Free (2,000 min)", 26, MONEY_C).next_to(mt, DOWN, buff=0.2).align_to(mt, LEFT)
            ceil = mono("ceiling with our timeouts 150 min · with the default 5,040 min", 20, MONEY_C)
            ceil.next_to(runs, DOWN, buff=0.2).align_to(mt, LEFT)
            mtags = VGroup(evidence_tag("measured", "arithmetic on TEAM NOTES"),
                           evidence_tag("inferred", "G1-e settles the 16")).arrange(RIGHT, buff=0.4)
            mtags.next_to(ceil, DOWN, buff=0.2).align_to(ceil, LEFT)
            self.play(FadeIn(runs, shift=LEFT * 0.1), run_time=0.6)
            self.play(FadeIn(ceil), FadeIn(mtags), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
            tmo_g = VGroup(head, rowsg, reals, ghosts, glabs, ax, axt, dflt, darr, mt, runs, ceil, mtags)

        # 6 ---------------------------------------------------------------- 14 checks = 14 machines
        with self.voiceover(SAY[5]) as vo:
            stack.set_opacity(1)
            for c in cards:
                c.set_fill(CODE_C, 0.28).set_stroke(CODE_C, 1)
            for lb in labels:
                lb.set_opacity(1)
            fan.set_stroke(opacity=1)
            self.play(FadeOut(tmo_g), run_time=0.5)
            self.play(FadeIn(dag), run_time=0.7)
            terms = ["1", "+ 9", "+ 1", "+ 1", "+ 1", "+ 1", "= 14"]
            tm = VGroup(*[mono(t, 30, QUERY_C) for t in terms]).arrange(RIGHT, buff=0.18).move_to([3.4, 2.05, 0])
            anchors = ["one lint", "nine unit", "one coverage", "one integration", "one build", "one system"]

            def glyph_at(m, side=RIGHT, buff=0.15):
                return runner_glyph(0.26).next_to(m, side, buff=buff)

            targets = [[runner_glyph(0.26).next_to(lint, UP, buff=0.1).align_to(lint, LEFT).shift(RIGHT * 0.1)],
                       [glyph_at(lb, RIGHT, 0.12) for lb in labels],
                       [glyph_at(cov_l)],
                       [glyph_at(int_l)],
                       [runner_glyph(0.3).move_to(build.get_right() + LEFT * 0.75)],
                       [runner_glyph(0.3).move_to(system.get_right() + LEFT * 0.35)]]
            glyphs = VGroup()
            for i, (a, gs) in enumerate(zip(anchors, targets)):
                vo.wait_until(a)
                g = VGroup(*gs)
                glyphs.add(g)
                self.play(FadeIn(tm[i], shift=DOWN * 0.1), LaggedStart(*[FadeIn(x, scale=0.5) for x in g],
                                                                        lag_ratio=0.08), run_time=0.5)
            self.play(FadeIn(tm[6], shift=DOWN * 0.1), run_time=0.4)
            vo.wait_until("Fourteen checks are")
            l2 = VGroup(serif("= 14 rented machines,", 26, S.WHITE),
                        serif("none of which can see another's disk", 26, S.WHITE)).arrange(DOWN, buff=0.08,
                                                                                            aligned_edge=LEFT)
            l2.next_to(tm, DOWN, buff=0.3).align_to(tm, LEFT)
            if l2.get_right()[0] > 6.4:
                l2.shift(LEFT * (l2.get_right()[0] - 6.4))
            self.play(FadeIn(l2, shift=UP * 0.1), run_time=0.7)
            self.play(*[Indicate(g, color=S.WHITE, scale_factor=1.2) for g in glyphs], run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- quick check q2
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(dag, glyphs, tm, l2)), run_time=0.6)
            qc = quick_check("Why does system wait for build,\nbut integration doesn't?", size=28).move_to([0, 2.05, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Integration runs Python")
            self.wait(0.3)
            r1 = runner_box(width=5.8, height=3.0, sub="integration", size=20).move_to([-3.3, -1.3, 0])
            proc = RoundedRectangle(width=4.4, height=1.6, corner_radius=0.12, stroke_color=CODE_C, stroke_width=2.5
                                    ).set_fill(CODE_C, 0.08).move_to(r1.frame.get_center() + DOWN * 0.3)
            pl = VGroup(sans("ONE PYTHON PROCESS", 20, CODE_C), mono("pytest", 22), mono("+ the retrieve app", 22)
                        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to(proc)
            self.play(FadeIn(r1), run_time=0.5)
            self.play(Create(proc), FadeIn(pl), run_time=0.7)
            vo.wait_until("The system job starts")
            r2 = runner_box(width=5.8, height=3.0, sub="system", size=20).move_to([3.3, -1.3, 0])
            boxes = VGroup(*[container(n, width=1.9, name_size=22, tag_size=20) for n in ("web", "retrieve")]).arrange(RIGHT,
                                                                                                        buff=0.25)
            boxes.move_to(r2.frame.get_center() + DOWN * 0.15 + LEFT * 0.75)
            chrome = VGroup(sans("browser", 20, S.WHITE)).next_to(boxes, RIGHT, buff=0.3)
            crect = RoundedRectangle(width=chrome.width + 0.3, height=0.6, corner_radius=0.1, stroke_color=S.WHITE,
                                     stroke_width=2).move_to(chrome)
            self.play(FadeIn(r2), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in boxes], lag_ratio=0.3), FadeIn(crect),
                      FadeIn(chrome), run_time=0.9)
            vo.wait_until("which is pointless")
            bad = VGroup(Line(boxes[1].get_corner(DL), boxes[1].get_corner(UR), color=BAD_C, stroke_width=5),
                         Line(boxes[1].get_corner(UL), boxes[1].get_corner(DR), color=BAD_C, stroke_width=5))
            nb2 = serif("no image, nothing to start", 24, BAD_C).next_to(r2.frame, DOWN, buff=0.12)
            self.play(Create(bad), boxes[1].animate.set_opacity(0.4), FadeIn(nb2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
