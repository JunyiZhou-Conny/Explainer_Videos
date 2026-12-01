"""S11 · November, the cloud month (brief S10).

1. V-P2 swimlane: six person lanes over the season ribbon; the cursor walks 10-20 -> 11-12. Team-total bars (WHITE,
   height ∝ commits that day, ET). 11-04 one GOLD dot (the permission staircase climbs a rung: SageMaker for M3);
   11-05/06 Helen's hollow dashed dots ("not merged", S13); 11-06 "Claude" dashed dot (reranker trainer, evaluation
   toolkit). Presence only: no per-person numbers.
2. 11-11, the tall bar: 38 commits, all six names. Each lane's dot sends a token down to a chip with its episode
   (E7, E8, E9, E10 with a what_is(EMF) card, E7, E5). 11-12: the milestone3 flag.
3. V-O3 first two steps: thin GREY early steps (10-04, 10-10, 10-19), the M2 tip stacked by job, then the M3 tip:
   the M2 stack slides over and the growth stacks on top (evaluation, reranker GREY-BLUE; retrieve, voice BLUE);
   tests WHITE hatched beside each tip.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BUILD_C, DAY_TOTALS, LANES, LIVE_C, MEASURE_C, NARRATION, OTHER_C, PERSON_C, QUERY_C, STALE_C,
                    branch_flag, chip, commit_dot, date_x, evidence_tag, fmt, mono, ribbon, sans, see_chips, serif,
                    test_strip, token, what_is)

SAY = NARRATION["S11"]

LX0, LX1 = -5.0, 6.0            # lane date span (same as the ribbon below)
LANE_Y = {n: 1.4 - 0.44 * i for i, n in enumerate(LANES)}
BAR_BASE, BAR_MAX = 1.8, 0.95  # team-total bars above the lanes; 54 commits = BAR_MAX


def lx(mmdd):
    return date_x(mmdd, LX0, LX1)


def lane_name(n):
    return "Junyi" if n == "Conny" else n


def swimlanes():
    """Lane lines + names; returns VGroup with .lines[name]."""
    g = VGroup()
    g.lines = {}
    for n in LANES:
        y = LANE_Y[n]
        ln = Line([LX0, y, 0], [LX1, y, 0], color=S.GREY_DARK, stroke_width=1.5)
        if n == "Claude":
            ln = DashedLine([LX0, y, 0], [LX1, y, 0], color=S.GREY_DARK, stroke_width=1.5)
        lab = sans('"Claude"' if n == "Claude" else n, 20, PERSON_C[n])
        lab.move_to([LX0 - 0.15 - lab.width / 2, y, 0])
        g.lines[n] = ln
        g.add(ln, lab)
    return g


def total_bar(mmdd, color=S.WHITE, op=0.7):
    n = DAY_TOTALS[mmdd]
    h = BAR_MAX * n / 54
    return Rectangle(width=0.13, height=h, stroke_width=0).set_fill(color, op).move_to(
        [lx(mmdd), BAR_BASE + h / 2, 0])


def lane_dot(name, mmdd, hollow=False):
    c = PERSON_C[name]
    d = commit_dot(c, radius=0.1, dashed=(name == "Claude"), hollow=hollow)
    return d.move_to([lx(mmdd), LANE_Y[name], 0])


def stair(rungs=3, w=0.5, h=0.28):
    pts = [[0, 0, 0]]
    for i in range(rungs):
        pts += [[i * w, (i + 1) * h, 0], [(i + 1) * w, (i + 1) * h, 0]]
    return VMobject(stroke_color=S.GOLD, stroke_width=3).set_points_as_corners(pts)


class November(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the swimlane walks into November
        with self.voiceover(SAY[0]) as vo:
            rb = ribbon(y=-3.15, x0=LX0, x1=LX1, size=22, cursor="10-20")
            lanes = swimlanes()
            heading = serif("November: the cloud month", 30, S.WHITE)
            heading.move_to([-6.3 + heading.width / 2, 3.3, 0])
            oct_days = [d for d in DAY_TOTALS if d.startswith("10-")]
            oct_bars = VGroup(*[total_bar(d, S.GREY, 0.5) for d in oct_days])
            tot_lab = sans("team commits per day (ET)", 20, S.GREY)
            tot_lab.move_to([LX0 + tot_lab.width / 2 + 0.1, BAR_BASE + 1.15, 0])
            gtag = evidence_tag("git")
            gtag.move_to([6.4 - gtag.width / 2, 3.3, 0])
            self.play(FadeIn(rb), FadeIn(lanes), FadeIn(heading), FadeIn(gtag), run_time=0.9)
            self.play(FadeIn(oct_bars), FadeIn(tot_lab), run_time=0.6)
            vo.wait_until("On November fourth")
            self.play(rb.cursor.animate.move_to(rb.cursor_at("11-04")), run_time=0.8)
            d4 = lane_dot("Nadir", "11-04")
            b4 = total_bar("11-04")
            st = stair().move_to([-4.6, -1.95, 0])
            st_lab = VGroup(sans("permission staircase", 20, S.GOLD),
                            sans("+ SageMaker for Milestone 3", 22, S.WHITE)).arrange(DOWN, aligned_edge=LEFT,
                                                                                       buff=0.08)
            st_lab.next_to(st, RIGHT, buff=0.3)
            climber = Dot(radius=0.08, color=S.GOLD).move_to(st.get_corner(DL) + RIGHT * 0.25 + UP * 0.6)
            self.play(FadeIn(d4, scale=0.4), GrowFromEdge(b4, DOWN), FadeIn(st), FadeIn(st_lab[0]), run_time=0.7)
            self.add(climber)
            self.play(climber.animate.move_to(st.get_corner(UR) + LEFT * 0.25 + UP * 0.08), FadeIn(st_lab[1]),
                      run_time=0.9)
            vo.wait_until("On the fifth and sixth")
            self.play(rb.cursor.animate.move_to(rb.cursor_at("11-06")), run_time=0.6)
            h5, h6 = lane_dot("Helen", "11-05", hollow=True), lane_dot("Helen", "11-06", hollow=True)
            b5, b6 = total_bar("11-05"), total_bar("11-06")
            nm = VGroup(sans("two branches, not merged", 22, STALE_C), sans("(back to them in a moment)", 20, S.GREY)
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            nm.move_to([1.3, -1.85, 0], aligned_edge=LEFT)
            arr_h = Arrow(nm.get_corner(UL) + RIGHT * 0.2, h5.get_bottom() + DOWN * 0.05, buff=0.08, color=STALE_C,
                          stroke_width=2, max_tip_length_to_length_ratio=0.12)
            self.play(FadeIn(VGroup(h5, h6), scale=0.4), GrowFromEdge(b5, DOWN), GrowFromEdge(b6, DOWN),
                      run_time=0.7)
            self.play(FadeIn(nm), GrowArrow(arr_h), run_time=0.6)
            vo.wait_until("And on the sixth")
            c6 = lane_dot("Claude", "11-06")
            made = VGroup(chip("reranker trainer", MEASURE_C, size=20), chip("evaluation toolkit", MEASURE_C, size=20)
                          ).arrange(RIGHT, buff=0.2)
            made.move_to([lx("11-06") + 0.4 + made.width / 2, LANE_Y["Claude"] - 0.55, 0])
            if made.get_right()[0] > 6.4:
                made.shift(LEFT * (made.get_right()[0] - 6.4))
            self.play(FadeOut(VGroup(nm, arr_h)), FadeIn(c6, scale=0.4), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.15) for m in made], lag_ratio=0.3),
                      run_time=vo.remaining(minimum=0.6))
        nov_bars = VGroup(b4, b5, b6)
        nov_dots = VGroup(d4, h5, h6, c6)

        # 2 ---------------------------------------------------------------- 11-11, the busiest day of M3
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(made, st, st_lab, climber)), rb.cursor.animate.move_to(rb.cursor_at("11-11")),
                      run_time=0.6)
            b11 = total_bar("11-11", QUERY_C, 0.9)
            d11 = {n: lane_dot(n, "11-11") for n in LANES}
            big = VGroup(mono("11-11", 22, QUERY_C), sans("38 commits (ET), all six names", 22, S.WHITE)
                         ).arrange(RIGHT, buff=0.2)
            big.move_to([lx("11-11") + 0.3 + big.width / 2, BAR_BASE + 1.1, 0])
            if big.get_right()[0] > 6.4:
                big.shift(LEFT * (big.get_right()[0] - 6.4))
            self.play(FadeOut(gtag), run_time=0.3)
            self.play(GrowFromEdge(b11, DOWN), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(d11[n], scale=0.4) for n in LANES], lag_ratio=0.12), FadeIn(big),
                      run_time=1.0)
            vo.wait_until("Each one opens")
            specs = [("Conny", ["M3 plan,", "cross-encoder in retrieve"], "E7", "The Milestone three plan"),
                     ("Claude", ["deploy image,", "cloud service request"], "E8", "A deployable image"),
                     ("Helen", ["API key, /rerank,", "clean errors"], "E9", "An API key"),
                     ("Caroline", ["EMF metrics,", "dashboard, alarms"], "E10", "Metrics written as log lines"),
                     ("Marco", ["SageMaker", "training pipeline"], "E7", "SageMaker training pipeline"),
                     ("Nadir", ["wider", "permissions"], "E5", "And wider permissions")]
            slots = [(-4.1, -1.45), (0.0, -1.45), (4.1, -1.45), (-4.1, -2.2), (0.0, -2.2), (4.1, -2.2)]
            chips = VGroup()
            emf = None
            for (who, text, ep, anc), (cx, cy) in zip(specs, slots):
                vo.wait_until(anc)
                body = VGroup(*[sans(t, 20, S.WHITE) for t in text]).arrange(DOWN, aligned_edge=LEFT, buff=0.03)
                epc = mono(ep, 20, QUERY_C)
                inner = VGroup(body, epc).arrange(RIGHT, buff=0.18)
                bg = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.14, corner_radius=0.1,
                                      stroke_color=PERSON_C[who], stroke_width=2).set_fill(PERSON_C[who], 0.12)
                inner.move_to(bg)
                c = VGroup(bg, inner)
                if c.width > 4.1:
                    c.scale_to_fit_width(4.1)
                c.move_to([cx, cy, 0])
                tk = token(PERSON_C[who] if who != "Claude" else S.WHITE, radius=0.08).move_to(d11[who])
                self.add(tk)
                self.play(Indicate(d11[who], color=QUERY_C, scale_factor=1.6),
                          tk.animate.move_to(c.get_top()), run_time=0.6)
                self.remove(tk)
                self.play(FadeIn(c, scale=0.85), run_time=0.35)
                chips.add(c)
                if ep == "E10":
                    emf = what_is_card("EMF metrics", ["metrics written as structured log lines",
                                                       "that CloudWatch turns into graphs"])
                    emf.move_to([-2.45, 2.3, 0])
                    self.play(FadeIn(emf, shift=DOWN * 0.15), run_time=0.5)
                if ep == "E7" and who == "Marco" and emf is not None:
                    self.play(FadeOut(emf), run_time=0.4)
            vo.wait_until("The next day")
            fl = branch_flag("milestone3", "M3", size=22)
            fl.shift([lx("11-12") - fl[0].get_x(), BAR_BASE + 1.0 - fl.get_bottom()[1], 0])
            fl.shift(UP * 0.0)
            self.play(FadeOut(big), run_time=0.3)
            b12 = total_bar("11-12")
            self.play(rb.cursor.animate.move_to(rb.cursor_at("11-12")), GrowFromEdge(b12, DOWN),
                      FadeIn(fl, shift=UP * 0.2), rb.band["M3"].animate.set_fill(S.WHITE, 0.3),
                      run_time=vo.remaining(minimum=0.8))

        # 3 ---------------------------------------------------------------- V-O3: the shape of the growth
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            ttl = serif("Lines of code at each tip", 30, S.WHITE)
            ttl.move_to([-6.3 + ttl.width / 2, 3.3, 0])
            mtag = evidence_tag("measured")
            mtag.move_to([6.4 - mtag.width / 2, 3.3, 0])
            Y0, K = -2.3, 4.3 / 21154
            base = Line([-6.3, Y0, 0], [6.3, Y0, 0], color=S.GREY, stroke_width=2)
            early = [("10-04", 3222), ("10-10", 3386), ("10-19", 10559)]
            ebars, elabs = VGroup(), VGroup()
            for (d, v), x in zip(early, (-5.6, -4.5, -3.4)):
                r = Rectangle(width=0.5, height=v * K, stroke_width=0).set_fill(S.GREY, 0.5)
                r.move_to([x, Y0 + v * K / 2, 0])
                ebars.add(r)
                elabs.add(VGroup(mono(d, 20, S.GREY).move_to([x, Y0 - 0.3, 0]),
                                 mono(fmt(v), 20, S.GREY).next_to(r, UP, buff=0.08)))
            self.play(FadeIn(ttl), FadeIn(mtag), Create(base), run_time=0.6)
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in ebars], lag_ratio=0.25), FadeIn(elabs),
                      run_time=1.2)

            def job_stack(x, parts, w=0.95):
                """parts: [(lines, color)] bottom to top."""
                g, y = VGroup(), Y0
                for v, col in parts:
                    h = v * K
                    g.add(Rectangle(width=w, height=h, stroke_color=S.BG, stroke_width=1).set_fill(col, 0.85)
                          .move_to([x, y + h / 2, 0]))
                    y += h
                return g

            M2X, M3X = -1.3, 2.3
            m2_parts = [(3650, BUILD_C), (6235, LIVE_C), (1288, MEASURE_C), (982, OTHER_C)]
            m2 = job_stack(M2X, m2_parts)
            m2t = test_strip(M2X + 0.55, Y0, M2X + 1.0, Y0 + 5801 * K)
            m2_lab = VGroup(mono("M2", 22, S.WHITE), mono("10-20", 20, S.GREY)).arrange(RIGHT, buff=0.15)
            m2_lab.move_to([M2X + 0.2, Y0 - 0.3, 0])
            m2_val = mono("12,155", 22, S.WHITE).next_to(m2, UP, buff=0.1)
            m2.shift(LEFT * 0.2)
            m2_val.shift(LEFT * 0.2)
            legend = VGroup(*[VGroup(Square(0.22, stroke_width=0).set_fill(c, 0.85), sans(t, 20, S.GREY)
                                     ).arrange(RIGHT, buff=0.1)
                              for c, t in ((LIVE_C, "answer a caller"), (BUILD_C, "build the library"),
                                           (MEASURE_C, "measure and improve"), (OTHER_C, "other"))],
                            VGroup(test_strip(0, 0, 0.22, 0.22), sans("tests", 20, S.GREY)).arrange(RIGHT, buff=0.1)
                            ).arrange(RIGHT, buff=0.3)
            legend.move_to([0, 2.7, 0])
            if legend.width > 12.6:
                legend.scale_to_fit_width(12.6)
            vo.wait_until("the code grew from about twelve thousand")
            self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in m2], lag_ratio=0.2), FadeIn(m2t),
                      FadeIn(m2_lab), FadeIn(m2_val), FadeIn(legend), run_time=1.2)
            # the M3 tip: the M2 stack slides over, the growth lands on top
            m3_base = m2.copy()
            self.play(m3_base.animate.move_to([M3X - 0.2, m2.get_y(), 0]), run_time=0.8)
            top = Y0 + 12155 * K
            grow = [(4593, MEASURE_C, "evaluation +4,593"), (3159, MEASURE_C, "reranker +3,159"),
                    (687, LIVE_C, "retrieve +687"), (29, LIVE_C, "voice +29")]
            pieces, y = [], top
            for v, col, _ in grow:
                h = max(v * K, 0.02)
                pieces.append(Rectangle(width=0.95, height=h, stroke_color=S.BG, stroke_width=1).set_fill(col, 0.9)
                              .move_to([M3X - 0.2, y + h / 2, 0]))
                y += h
            m3t = test_strip(M3X + 0.35, Y0, M3X + 0.8, Y0 + 10742 * K)
            m3_lab = VGroup(mono("M3", 22, S.WHITE), mono("11-12", 20, S.GREY)).arrange(RIGHT, buff=0.15)
            m3_lab.move_to([M3X, Y0 - 0.3, 0])
            m3_val = mono("20,623", 22, S.WHITE).move_to([M3X - 0.2, Y0 + 20623 * K + 0.22, 0])
            vo.wait_until("by two thirds")
            self.play(LaggedStart(*[GrowFromEdge(p, DOWN) for p in pieces], lag_ratio=0.15), FadeIn(m3_lab),
                      run_time=1.0)
            self.play(FadeIn(m3_val), FadeIn(m3t), run_time=0.5)
            call = pill_text("+8,468 code, nearly all offline", QUERY_C)
            call.move_to([-3.0, 1.7, 0])
            self.play(FadeIn(call, shift=DOWN * 0.15), run_time=0.5)
            vo.wait_until("And almost none of it")
            self.play(Indicate(VGroup(pieces[2], pieces[3]), color=QUERY_C, scale_factor=1.15), run_time=1.0)
            # labels to the right of the M3 bar, from the top down, with leaders
            ys, prev = [], None
            for p in reversed(pieces):
                yy = p.get_y()
                if prev is not None and prev - yy < 0.4:
                    yy = prev - 0.4
                ys.append(yy)
                prev = yy
            ys = list(reversed(ys))
            labs = VGroup()
            for (v, col, t), p, yy in zip(grow, pieces, ys):
                lab = sans(t, 22, MEASURE_C if col == MEASURE_C else LIVE_C)
                lab.move_to([M3X + 1.15 + lab.width / 2, yy, 0])
                lead = Line(p.get_right(), [M3X + 1.08, yy, 0], color=S.GREY, stroke_width=1.2)
                labs.add(VGroup(lab, lead))
            for anc, i in (("Evaluation grew", 0), ("and the reranker arrived", 1), ("Retrieve grew", 2),
                           ("Voice grew", 3)):
                vo.wait_until(anc)
                self.play(FadeIn(labs[i], shift=LEFT * 0.15), Indicate(pieces[i], color=QUERY_C, scale_factor=1.08),
                          run_time=0.6)
            tests_note = sans("tests 5,801 → 10,742", 20, S.WHITE).move_to([-1.0, -2.95, 0])
            self.play(FadeIn(tests_note), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)


def pill_text(label, color, size=24):
    t = sans(label, size, color)
    bg = RoundedRectangle(width=t.width + 0.35, height=t.height + 0.22, corner_radius=0.12, stroke_color=color,
                          stroke_width=1.8).set_fill(color, 0.12)
    bg.move_to(t)
    return VGroup(bg, t)


def what_is_card(term, lines):
    """what_is() with every text at >= 20 pt (the kit's heading is 18 pt)."""
    head = VGroup(sans("WHAT IS", 20, QUERY_C), mono(term, 22, QUERY_C)).arrange(RIGHT, buff=0.15)
    body = VGroup(*[serif(t, 24) for t in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    inner = VGroup(head, body).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.36, corner_radius=0.12,
                          stroke_color=QUERY_C, stroke_width=2).set_fill(S.BG, 0.96)
    inner.move_to(bg)
    return VGroup(bg, inner)
