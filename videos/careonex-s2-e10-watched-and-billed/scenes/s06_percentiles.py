"""S06 · The average that lies.

1. A hundred YELLOW dots (lookups) fall into two piles on a ms ruler: 95 at 300 ms, 5 at 3,000 ms (RED).
   The average needle stops at 435 ms: "looks fine". But one caller in twenty waited 3 s.
2. p95 asks: are more than 1 in 20 slow? Reset to 90 / 10: average 570, the WHITE p95 line at 3,000.
3. Slow dots walk back one by one: the needle slides 543, 516, 489, 462; p95 holds at 3,000; at 96 / 4 (408) it
   flips to 300. (MEASURED arithmetic, nearest rank.)
4. Coda, the 11-12 03:15 bin: three dots ≈ 571, 590, 612. Quick check.
5. p95 = 612 (the slowest of three), p50 = 590; callback to the rerank-latency panel's two lines.
"""

from manim import *

from explainer.scene import VoiceScene
from common import (BIN_0315, CONT_C, DOT_STEPS, ERR_C, FAST_MS, NARRATION, OK_C, QUESTION_C, S, SLOW_MS,
                    TEAM_SPLIT, answer_card, average_ms, evidence_tag, mono, p1_tracker, p95_nearest_rank,
                    quick_check, sans, serif)

SAY = NARRATION["S06"]
SZ = 20
RX0, RX1, RY = -4.6, 6.0, -2.0          # ruler: 0 ms at RX0
K = 10.0 / 3000                         # scene units per ms
PILE_Y, STEP = RY + 0.32, 0.2           # dot pile base and spacing
DOT_R = 0.075


def rx(ms):
    return RX0 + ms * K


def pile_pos(i, ms):
    """Position of the i-th dot in the pile standing at `ms`: columns of 10, growing outward from the value."""
    col, row = divmod(i, 10)
    if ms == FAST_MS:
        x = rx(ms) + (col - 4.5) * STEP
    else:
        x = rx(ms) - col * STEP
    return np.array([x, PILE_Y + row * STEP, 0])


def clamp_x(m, lo=-6.4, hi=6.4):
    if m.get_left()[0] < lo:
        m.shift(RIGHT * (lo - m.get_left()[0]))
    if m.get_right()[0] > hi:
        m.shift(LEFT * (m.get_right()[0] - hi))
    return m


class HundredDots(VoiceScene):
    def construct(self):
        trk = p1_tracker("dashboard / alarm", size=SZ).shift(DOWN * 0.26)
        self.add(trk)

        ruler = VGroup(Line([RX0, RY, 0], [RX1, RY, 0], color=S.GREY, stroke_width=3))
        for ms in (0, 1000, 2000, 3000):
            ruler.add(Line([rx(ms), RY - 0.08, 0], [rx(ms), RY + 0.08, 0], color=S.GREY, stroke_width=3))
            ruler.add(mono(f"{ms:,}", SZ, S.GREY).move_to([rx(ms), RY - 0.3, 0]))
        ruler.add(mono("ms", SZ, S.GREY).next_to(ruler[0], RIGHT, buff=0.1))
        for ms in (FAST_MS,):
            ruler.add(Line([rx(ms), RY - 0.06, 0], [rx(ms), RY + 0.06, 0], color=S.GREY, stroke_width=2))
            ruler.add(mono("300", SZ, S.GREY).move_to([rx(ms), RY - 0.3, 0]))

        def needle_at(ms):
            tri = Triangle(color=QUESTION_C, fill_opacity=1, stroke_width=0).scale(0.13)
            tri.move_to([rx(ms), RY - 0.65, 0])
            lab = VGroup(sans("average", SZ, QUESTION_C), mono(f"{ms:.0f} ms", 24, QUESTION_C)).arrange(RIGHT, buff=0.15)
            lab.next_to(tri, DOWN, buff=0.1)
            clamp_x(lab)
            return VGroup(tri, lab)

        def p95_at(ms):
            ln = Line([rx(ms), RY, 0], [rx(ms), 0.75, 0], color=S.WHITE, stroke_width=4)
            lab = VGroup(mono(f"p95 = {ms:,} ms", 24, S.WHITE),
                         serif("95 of 100 are at or below this", 22, S.GREY)).arrange(DOWN, buff=0.06)
            lab.next_to(ln, UP, buff=0.1)
            clamp_x(lab)
            return VGroup(ln, lab)

        def counter(slow):
            return VGroup(mono(f"slow: {slow} / 100", 24, ERR_C)).move_to([-4.9, 1.78, 0])

        # 1 ---------------------------------------------------------------- 95 / 5: the average looks fine
        with self.voiceover(SAY[0]) as vo:
            vo.wait_until("Take a hundred lookups")
            dots = VGroup(*[Dot(radius=DOT_R, color=QUESTION_C) for _ in range(100)])
            dots.arrange_in_grid(rows=10, cols=10, buff=0.12).move_to([0.4, 1.4, 0])
            hl = sans("100 lookups", SZ, QUESTION_C).next_to(dots, LEFT, buff=0.35)
            self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.01), FadeIn(hl), run_time=1.2)
            self.play(Create(ruler), run_time=0.8)
            vo.wait_until("Ninety-five take")
            fast, slow = list(dots[:95]), list(dots[95:])
            self.play(FadeOut(hl), LaggedStart(*[d.animate.move_to(pile_pos(i, FAST_MS)) for i, d in enumerate(fast)],
                                               lag_ratio=0.01), run_time=1.6)
            vo.wait_until("and five take")
            self.play(LaggedStart(*[d.animate.move_to(pile_pos(i, SLOW_MS)).set_color(ERR_C)
                                    for i, d in enumerate(slow)], lag_ratio=0.15), run_time=1.2)
            vo.wait_until("The average is")
            avg = TEAM_SPLIT[2]
            nd = needle_at(rx(0) and 0)
            self.play(FadeIn(nd), run_time=0.3)
            self.play(Transform(nd, needle_at(avg)), run_time=1.4, rate_func=smooth)
            vo.wait_until("Sounds fine")
            fine = serif("looks fine", 28, OK_C).next_to(nd[1], RIGHT, buff=0.35)
            self.play(FadeIn(fine), run_time=0.4)
            vo.wait_until("But one caller")
            but = serif("but 1 caller in 20 waited 3 s", 30, ERR_C).move_to([2.4, 0.9, 0])
            arr = Arrow(but.get_bottom() + RIGHT * 1.8, pile_pos(4, SLOW_MS) + UP * 0.15 + LEFT * 0.1, color=ERR_C,
                        buff=0.1, stroke_width=4)
            self.play(FadeIn(but), GrowArrow(arr), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(fine, but, arr)), run_time=0.4)

        # 2 ---------------------------------------------------------------- p95 as a yes/no question; 90 / 10
        with self.voiceover(SAY[1]) as vo:
            q = VGroup(sans("p95 asks:", 26, S.WHITE), serif("are more than 1 in 20 slow?", 32, QUESTION_C)
                       ).arrange(RIGHT, buff=0.25)
            qbg = RoundedRectangle(width=q.width + 0.5, height=q.height + 0.35, corner_radius=0.12,
                                   stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            qcard = VGroup(qbg, q.move_to(qbg)).move_to([0, 2.45, 0])
            self.play(FadeIn(qcard, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("Start with ten")
            # move 5 fast dots (the top of the fast pile) over to the slow pile
            movers = fast[90:95]
            fast = fast[:90]
            for i, d in enumerate(movers):
                slow.append(d)
            cnt = counter(10)
            self.play(LaggedStart(*[d.animate.move_to(pile_pos(5 + i, SLOW_MS)).set_color(ERR_C)
                                    for i, d in enumerate(movers)], lag_ratio=0.15), FadeIn(cnt), run_time=1.3)
            vo.wait_until("The average is")
            self.play(Transform(nd, needle_at(average_ms(10))), run_time=1.0)
            vo.wait_until("and p ninety-five")
            p95 = p95_at(p95_nearest_rank(10))
            self.play(Create(p95[0]), FadeIn(p95[1]), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 3 ---------------------------------------------------------------- walk the slow dots back
        with self.voiceover(SAY[2]) as vo:
            anchors = {9: "five forty-three", 8: "five sixteen", 7: "four eighty-nine", 6: "four sixty-two"}
            for n_slow, avg_ms, p in DOT_STEPS[1:5]:
                vo.wait_until(anchors[n_slow])
                d = slow.pop()
                fast.append(d)
                self.play(d.animate.move_to(pile_pos(len(fast) - 1, FAST_MS)).set_color(QUESTION_C),
                          Transform(nd, needle_at(average_ms(n_slow))), Transform(cnt, counter(n_slow)),
                          run_time=0.9)
                assert p == p95_nearest_rank(n_slow) == 3000 and avg_ms == average_ms(n_slow)
            vo.wait_until("doesn't budge")
            still = serif("still 3,000", 26, S.WHITE).next_to(p95[0], LEFT, buff=0.2).shift(DOWN * 0.6)
            self.play(Indicate(p95[0], color=S.WHITE, scale_factor=1.0), FadeIn(still), run_time=0.8)
            vo.wait_until("Then one more step")
            n_slow, avg_ms, p = DOT_STEPS[5]
            two = [slow.pop(), slow.pop()]
            anims = []
            for d in two:
                fast.append(d)
                anims.append(d.animate.move_to(pile_pos(len(fast) - 1, FAST_MS)).set_color(QUESTION_C))
            self.play(*anims, Transform(nd, needle_at(average_ms(n_slow))), Transform(cnt, counter(n_slow)),
                      FadeOut(still), run_time=1.0)
            vo.wait_until("it flips")
            assert p == p95_nearest_rank(n_slow) == 300
            self.play(Transform(p95, p95_at(p)), run_time=0.5, rate_func=rush_into)
            self.play(Flash(p95[0].get_top(), color=S.WHITE, flash_radius=0.4), run_time=0.5)
            vo.wait_until("The average slides")
            self.play(FadeOut(qcard), run_time=0.3)
            lesson = VGroup(serif("the average slides; p95 flips when the slow share crosses 1 in 20", 24, S.WHITE),
                            evidence_tag("measured", "arithmetic, nearest rank", SZ)).arrange(DOWN, buff=0.15)
            lesson.move_to([0.6, 2.35, 0])
            self.play(FadeIn(lesson, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("That's the line")
            self.play(Indicate(p95[0], color=QUESTION_C, scale_factor=1.0), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(*fast, *slow, nd, p95, cnt, lesson, ruler)), run_time=0.7)

        # 4 ---------------------------------------------------------------- coda: three lookups in a bucket
        ZX0, ZX1, ZY = -6.0, 1.2, -1.3
        zk = (ZX1 - ZX0) / 65.0

        def zx(ms):
            return ZX0 + (ms - 560) * zk

        with self.voiceover(SAY[3]) as vo:
            zr = VGroup(Line([ZX0, ZY, 0], [ZX1, ZY, 0], color=S.GREY, stroke_width=3))
            for ms in (560, 580, 600, 620):
                zr.add(Line([zx(ms), ZY - 0.08, 0], [zx(ms), ZY + 0.08, 0], color=S.GREY, stroke_width=3))
                zr.add(mono(str(ms), SZ, S.GREY).move_to([zx(ms), ZY - 0.3, 0]))
            zr.add(mono("ms", SZ, S.GREY).next_to(zr[0], RIGHT, buff=0.1))
            bin_l = VGroup(sans("11-12 · the 03:15 five-minute bucket", SZ, S.GREY)).move_to([zx(590), 0.75, 0])
            self.play(Create(zr), FadeIn(bin_l), run_time=0.8)
            vo.wait_until("Quick check")
            qc = quick_check("Three lookups in a bucket: 571, 590, 612 ms.\nWhat is p95?", width=8.0)
            qc.move_to([0, 2.1, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("Three lookups in a five-minute")
            three = VGroup()
            for ms, c, lab, src in [(571, S.GREY, "≈ 571", None), (590, QUESTION_C, "590", None),
                                    (612, QUESTION_C, "612", None)]:
                d = Dot(radius=0.13, color=c).move_to([zx(ms), ZY + 0.35, 0])
                t = mono(lab, 24, c).next_to(d, UP, buff=0.15)
                three.add(VGroup(d, t))
            for anc, g in zip(["five seventy-one", "five ninety", "six twelve"], three):
                vo.wait_until(anc)
                self.play(FadeIn(g, shift=DOWN * 0.3), run_time=0.4)
            src = mono("≈ 571: deploy/retrieve/README.md:356", SZ, S.GREY).move_to([zx(590), -2.6, 0])
            self.play(FadeIn(src), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 5 ---------------------------------------------------------------- answer: p95 is the slowest of three
        with self.voiceover(SAY[4]) as vo:
            ans = answer_card("612: with three lookups, p95 is the slowest one.", width=8.0).move_to(qc)
            self.play(FadeOut(qc), FadeIn(ans), run_time=0.6)
            l95 = DashedLine([zx(612), ZY + 0.85, 0], [zx(612), 0.45, 0], color=S.WHITE, stroke_width=4, dash_length=0.1)
            t95 = mono("p95", 24, S.WHITE).next_to(l95, UP, buff=0.08)
            self.play(FadeOut(bin_l), Create(l95), FadeIn(t95), run_time=0.7)
            vo.wait_until("and p fifty")
            l50 = DashedLine([zx(590), ZY + 0.85, 0], [zx(590), 0.45, 0], color=S.GREY, stroke_width=4, dash_length=0.1)
            t50 = mono("p50", 24, S.GREY).next_to(l50, UP, buff=0.08)
            self.play(Create(l50), FadeIn(t50), run_time=0.6)
            # callback: the rerank-latency panel's two lines
            fr = Rectangle(width=4.4, height=2.6, stroke_color=CONT_C, stroke_width=3).set_fill(S.GREY_DARKER, 0.6)
            fr.move_to([4.25, -0.75, 0])
            ttl = sans("Rerank latency (ms)", SZ, S.WHITE).next_to(fr.get_corner(UL), DR, buff=0.12)
            x0, x1 = fr.get_left()[0] + 0.2, fr.get_right()[0] - 0.2
            y95, y50 = fr.get_center()[1] + 0.05, fr.get_bottom()[1] + 0.55
            w95 = VMobject(stroke_color=S.WHITE, stroke_width=3).set_points_as_corners(
                [[x0 + (x1 - x0) * u, y95 + 0.12 * np.sin(9 * u), 0] for u in np.linspace(0, 1, 12)])
            w50 = VMobject(stroke_color=S.GREY, stroke_width=3).set_points_as_corners(
                [[x0 + (x1 - x0) * u, y50 + 0.08 * np.sin(7 * u + 1), 0] for u in np.linspace(0, 1, 12)])
            lab95 = sans("p95 = the slow one in twenty", SZ, S.WHITE).next_to(w95, UP, buff=0.08)
            lab50 = sans("p50 = the middle lookup", SZ, S.GREY).next_to(w50, UP, buff=0.08)
            jsrc = mono("dashboard.json:23-24", SZ, S.GREY).next_to(fr, DOWN, buff=0.1).align_to(fr, RIGHT)
            self.play(FadeIn(fr), FadeIn(ttl), FadeIn(jsrc), run_time=0.5)
            self.play(Create(w95), Create(w50), FadeIn(lab95), FadeIn(lab50), run_time=1.0)
            self.wait(max(0.1, vo.remaining() + 0.8))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
