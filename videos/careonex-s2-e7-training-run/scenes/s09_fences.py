"""S09 · Two fences around a GPU (TwoFences).

0. Outer ring (ORANGE dashed): the account policy, Nadir 11-11: two Deny statements, 7 types, > 14,400 s denied
   (ac215-permission-set.json:190-228). CreateProcessingJob GREY ("see next scene").
1. Inner ring (BLUE): our launcher, 11-06: 2 types, ≤ 7,200 s, the time estimate > 80 % of the timer refuses
   --confirm unless --ignore-time-estimate (launch.py:57-68, :574-576).
2. Two request tokens: g4dn · 7,200 s passes; p4d · 14,400 s stopped by the launcher's real refusal (MEASURED,
   offline); a token that skipped the launcher meets explicitDeny at the outer ring.
3. PONDER P3. 4. The GOLD arithmetic board (estimate_cost: compute + 30 GB volume): $1.48 / $2.97 (MEASURED).
5. Born-on: the 11-06 proposal → the launcher; 11-11 Nadir's Deny guard rails; errata card.
6. The budget alarm ring ($40/month, e-mails only). 7. Quick check q6.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (ERR_C, INNER_FENCE_C, KITCHEN_C, MONEY_C, NADIR_C, NARRATION, OK_C, OUTER_FENCE_C, PASS_C,
                    REFUSAL, answer_card, chip, evidence_tag, fence_ring, label_mark, machine, mono, quick_check,
                    sans, serif, stamp, text_panel)

SAY = NARRATION["S09"]


def gold_button(radius: float = 0.55, label: str = "rent a\nmachine", size: float = 20) -> VGroup:
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=3).set_fill(MONEY_C, 0.3)
    t = sans(label, size, S.WHITE).move_to(c)
    return VGroup(c, t)


def req_token(n: str, color: str) -> VGroup:
    d = Circle(radius=0.2, stroke_color=color, stroke_width=3).set_fill(color, 0.9)
    return VGroup(d, sans(n, 20, S.BG, weight="BOLD").move_to(d)).set_z_index(6)


def coin20(radius: float = 0.2) -> VGroup:
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    return VGroup(c, sans("$", 20, S.BG).move_to(c))


class TwoFences(VoiceScene):
    def construct(self):
        C = np.array([-3.7, -0.35, 0])
        RI, RO = 1.35, 2.45
        btn = gold_button(0.72).move_to(C)
        outer = fence_ring(RO, OUTER_FENCE_C, dashed=True).move_to(C)
        inner = fence_ring(RI, INNER_FENCE_C, dashed=False).move_to(C)
        outer_l = sans("the account policy · Nadir · 11-11", 22, OUTER_FENCE_C).move_to(C + UP * (RO + 0.35))
        inner_l = sans("our launcher · 11-06", 20, INNER_FENCE_C).move_to(C + DOWN * (RI + 0.32))

        # 0 ---------------------------------------------------------------- the outer fence
        pol = text_panel(['{"Sid": "SageMakerInstanceGuard",',
                          ' "Effect": "Deny",',
                          ' "sagemaker:InstanceTypes": 7 small types}',
                          '{"Sid": "SageMakerRuntimeGuard",',
                          ' "Effect": "Deny",',
                          ' "Action": ["sagemaker:CreateTrainingJob",',
                          '            "sagemaker:CreateProcessingJob"],',
                          ' "NumericGreaterThan":',
                          '   {"sagemaker:MaxRuntimeInSeconds": "14400"}}'],
                         size=20, colors={6: S.GREY}, t2c={'"Deny"': ERR_C, '"14400"': MONEY_C})
        pol.move_to([3.3, 0.35, 0])
        if pol.get_right()[0] > 6.45:
            pol.shift(LEFT * (pol.get_right()[0] - 6.45))
        pol_src = evidence_tag("code", "ac215-permission-set.json:190-228").next_to(pol, UP, buff=0.15)
        pol_src.align_to(pol, RIGHT)
        grey_note = sans("GREY: processing jobs, see next scene", 20, S.GREY).next_to(pol, DOWN, buff=0.12)
        grey_note.align_to(pol, LEFT)
        summ0 = VGroup(sans("7 types · ≤ 14,400 s · names ac215-*", 22, OUTER_FENCE_C),
                       sans("a Deny beats every Allow", 22, OUTER_FENCE_C)).arrange(DOWN, buff=0.1,
                                                                                   aligned_edge=LEFT)
        summ0.next_to(grey_note, DOWN, buff=0.15).align_to(pol, LEFT)
        e5 = VGroup(sans("see", 20, S.GREY), chip("E5", S.GREY, size=20)).arrange(RIGHT, buff=0.12)
        e5.next_to(summ0, RIGHT, buff=0.4).align_to(summ0, DOWN)
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(btn, scale=0.8), run_time=0.5)
            vo.wait_until("The outer fence")
            self.play(Create(outer), FadeIn(outer_l), run_time=1.0)
            vo.wait_until("Whatever our code does")
            self.play(FadeIn(pol.bg), FadeIn(pol_src), LaggedStart(*[FadeIn(r) for r in pol.rows[:3]],
                                                                   lag_ratio=0.2), run_time=0.8)
            self.play(Indicate(pol.rows[2], color=OUTER_FENCE_C, scale_factor=1.03), run_time=0.6)
            vo.wait_until("and any timer above four hours")
            self.play(LaggedStart(*[FadeIn(r) for r in pol.rows[3:]], lag_ratio=0.12), FadeIn(grey_note),
                      run_time=1.0)
            self.play(Indicate(pol.rows[8], color=MONEY_C, scale_factor=1.03), run_time=0.6)
            vo.wait_until("It is a deny")
            self.play(FadeIn(summ0), Indicate(pol.rows[1], color=ERR_C), Indicate(pol.rows[4], color=ERR_C),
                      run_time=0.7)
            vo.wait_until("as episode five showed")
            self.play(FadeIn(e5), Flash(outer.get_right(), color=OUTER_FENCE_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- the inner fence
        py = text_panel(['POLICY_INSTANCE_TYPES = (',
                         '    "ml.m5.xlarge", "ml.g4dn.xlarge")',
                         'POLICY_MAX_RUNTIME_S = 7200',
                         'TIME_FRACTION = 0.8'], size=22, t2c={'7200': MONEY_C, '0.8': MONEY_C})
        py.move_to([2.9, 1.55, 0])
        py_src = evidence_tag("code", "launch.py:57-68 · :574-576").next_to(py, UP, buff=0.15).align_to(py, RIGHT)
        summ1 = sans("2 types · ≤ 7,200 s · dry run unless --confirm", 22, INNER_FENCE_C)
        summ1.next_to(py, DOWN, buff=0.2).align_to(py, LEFT)
        # the estimate meter
        bx0, bw, by = 0.0, 5.8, -1.3
        timer_bar = Rectangle(width=bw, height=0.36, stroke_color=S.GREY, stroke_width=2).move_to(
            [bx0 + bw / 2, by, 0])
        timer_l = sans("the timer", 20, S.GREY).next_to(timer_bar, UP, buff=0.08).align_to(timer_bar, LEFT)
        mark80 = DashedLine([bx0 + 0.8 * bw, by - 0.35, 0], [bx0 + 0.8 * bw, by + 0.35, 0], color=MONEY_C,
                            dash_length=0.06)
        mark80_l = mono("80 %", 20, MONEY_C).next_to(mark80, UP, buff=0.06)
        est = Rectangle(width=0.01, height=0.26, stroke_width=0).set_fill(INNER_FENCE_C, 0.85)
        est.move_to([bx0, by, 0], aligned_edge=LEFT)
        est_l = sans("a pessimistic time estimate", 20, INNER_FENCE_C).next_to(timer_bar, DOWN, buff=0.12)
        est_l.align_to(timer_bar, LEFT)
        refuse = VGroup(mono("--confirm", 22, ERR_C), sans("refuses unless", 22, S.WHITE),
                        mono("--ignore-time-estimate", 22, S.WHITE))
        refuse[:2].arrange(RIGHT, buff=0.15)
        refuse[2].next_to(refuse[0], DOWN, buff=0.12, aligned_edge=LEFT)
        refuse.next_to(est_l, DOWN, buff=0.2).align_to(timer_bar, LEFT)
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(pol, pol_src, grey_note, summ0, e5)), run_time=0.5)
            self.play(Create(inner), FadeIn(inner_l), run_time=0.9)
            vo.wait_until("It allows only two machine types")
            self.play(FadeIn(py.bg), FadeIn(py_src), FadeIn(py.rows[0]), FadeIn(py.rows[1]), run_time=0.6)
            vo.wait_until("and at most two hours")
            self.play(FadeIn(py.rows[2]), FadeIn(summ1), run_time=0.6)
            vo.wait_until("It also guesses")
            self.play(FadeIn(py.rows[3]), FadeIn(timer_bar), FadeIn(timer_l), Create(mark80), FadeIn(mark80_l),
                      FadeIn(est_l), run_time=0.7)
            vo.wait_until("pessimistically on purpose")
            self.add(est)
            self.play(est.animate.stretch_to_fit_width(0.6 * bw).align_to(timer_bar, LEFT), run_time=1.0)
            vo.wait_until("and refuses to send")
            self.play(est.animate.stretch_to_fit_width(0.88 * bw).align_to(timer_bar, LEFT).set_fill(ERR_C),
                      run_time=1.0)
            self.play(FadeIn(refuse, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("unless you say you know better")
            self.play(Indicate(refuse[2], color=S.WHITE), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- two requests
        gpu = machine("rented GPU", width=1.7, height=1.2, gpu=False).move_to([0.55, C[1], 0])
        gpu.add(mono("T4", 22, S.WHITE).move_to(gpu.frame).shift(RIGHT * 0.45))
        refusal = text_panel(["- ml.p4d.24xlarge: the AC215 policy allows",
                              "  only ml.m5.xlarge, ml.g4dn.xlarge",
                              "  (--outside-policy if the owner changed it)",
                              "- MaxRuntimeInSeconds 14400: the AC215",
                              "  policy caps it at 7200"], size=20, color=ERR_C, border=ERR_C)
        refusal.move_to([3.3, 1.95, 0])
        if refusal.get_right()[0] > 6.45:
            refusal.shift(LEFT * (refusal.get_right()[0] - 6.45))
        ref_tag = evidence_tag("measured", "the launcher, offline").next_to(refusal, DOWN, buff=0.12)
        ref_tag.align_to(refusal, RIGHT)
        t1 = req_token("1", OK_C)
        t2 = req_token("2", ERR_C)
        r1 = VGroup(t1.copy(), mono("ml.g4dn.xlarge · 7,200 s", 22, S.WHITE)).arrange(RIGHT, buff=0.2)
        r2 = VGroup(t2.copy(), mono("ml.p4d.24xlarge · 14,400 s", 22, S.WHITE)).arrange(RIGHT, buff=0.2)
        reqs = VGroup(r1, r2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.2, -2.1, 0])
        if reqs.get_right()[0] > 5.8:
            reqs.shift(LEFT * (reqs.get_right()[0] - 5.8))
        deny = chip("explicitDeny", ERR_C, size=22, fill=0.25).move_to(C + np.array([1.2, -RO - 0.35, 0]))
        skipped = sans("skipped the launcher", 20, S.GREY).move_to(C + np.array([0, RI + 0.45, 0]))
        price = chip("$0.736/h", MONEY_C, size=22, fill=0.2)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(py, py_src, summ1, timer_bar, timer_l, mark80, mark80_l, est, est_l, refuse)),
                      run_time=0.5)
            self.play(FadeIn(gpu), FadeIn(reqs), run_time=0.6)
            vo.wait_until("A G four D N for two hours")
            t1.move_to(C)
            self.play(FadeIn(t1, scale=0.5), Indicate(r1, color=OK_C, scale_factor=1.04), run_time=0.4)
            self.play(t1.animate.move_to(gpu.frame.get_center() + LEFT * 0.3), run_time=1.6, rate_func=linear)
            ok = label_mark(True, 0.4).next_to(r1, RIGHT, buff=0.2)
            self.play(Flash(t1, color=OK_C), FadeIn(ok), run_time=0.5)
            vo.wait_until("A huge eight-GPU machine")
            t2.move_to(C)
            self.play(FadeIn(t2, scale=0.5), Indicate(r2, color=ERR_C, scale_factor=1.04), run_time=0.4)
            self.play(t2.animate.move_to(C + RIGHT * (RI - 0.22)), run_time=0.8, rate_func=rush_into)
            self.play(inner.animate.set_stroke(ERR_C, width=7), t2.animate.shift(LEFT * 0.25), run_time=0.3)
            vo.wait_until("with a message naming both problems")
            self.play(FadeIn(refusal, shift=DOWN * 0.1), FadeIn(ref_tag), inner.animate.set_stroke(INNER_FENCE_C,
                                                                                                    width=4),
                      run_time=0.7)
            self.play(Indicate(refusal.rows[0], color=ERR_C, scale_factor=1.03),
                      Indicate(refusal.rows[3], color=ERR_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("And if someone skipped the launcher")
            ghost = req_token("2", ERR_C).set_opacity(0.45).move_to(C + RIGHT * (RI + 0.25))
            self.play(FadeIn(ghost), FadeIn(skipped), run_time=0.4)
            self.play(ghost.animate.move_to(C + RIGHT * (RO - 0.22)), run_time=0.7, rate_func=rush_into)
            vo.wait_until("the account would still say deny")
            self.play(outer.animate.set_stroke(ERR_C, width=7), FadeIn(deny, scale=1.2),
                      ghost.animate.shift(LEFT * 0.25), run_time=0.5)
            self.play(outer.animate.set_stroke(OUTER_FENCE_C, width=4), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the ponder set-up
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(refusal, ref_tag, t2, ghost, skipped, deny)), run_time=0.5)
            vo.wait_until("A G four D N costs")
            price.next_to(gpu, RIGHT, buff=0.25)
            self.play(FadeIn(price, scale=1.2), Indicate(t1, color=MONEY_C), run_time=0.6)
            vo.wait_until("and a job runs until")
            self.play(Indicate(inner, color=MONEY_C, scale_factor=1.03), run_time=0.6)
            self.play(Indicate(outer, color=MONEY_C, scale_factor=1.03), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
        card_p = pause_and_ponder(self, "A g4dn job at $0.736/h runs until each fence's timer\nstops it. "
                                        "What is the most it can cost?", seconds=8)

        # 4 ---------------------------------------------------------------- the arithmetic board
        def row(who: str, color: str, hours: str, comp: str, vol: str, tot: str) -> list:
            return [sans(who, 24, color), mono(f"{hours} × $0.736 = {comp}", 24, S.WHITE),
                    mono(f"+ {vol} disk", 24, S.GREY), mono(f"= {tot}", 28, MONEY_C, weight="BOLD")]

        cells = row("inside our fence", INNER_FENCE_C, "2 h", "$1.472", "$0.012", "$1.48") + \
            row("inside the account's", OUTER_FENCE_C, "4 h", "$2.944", "$0.023", "$2.97")
        board = VGroup(*cells).arrange_in_grid(rows=2, cols=4, buff=(0.35, 0.35),
                                               col_alignments="llll").move_to([0, 2.3, 0])
        if board.width > 12.8:
            board.scale_to_fit_width(12.8)
        board_t = evidence_tag("measured", "launch.py estimate_cost: compute + 30 GB volume").move_to([0, 1.2, 0])
        dry = sans("$1.48 = the dry run's worst case", 22, MONEY_C)
        C2 = np.array([-2.6, -1.35, 0])
        ri2, ro2 = 0.75, 1.3
        btn2 = gold_button(0.35, "GPU", 20).move_to(C2)
        in2 = fence_ring(ri2, INNER_FENCE_C, dashed=False).move_to(C2)
        out2 = fence_ring(ro2, OUTER_FENCE_C, dashed=True).move_to(C2)
        tag_in = chip("$1.48", MONEY_C, size=24, fill=0.2).move_to([-0.35, -0.75, 0])
        tag_out = chip("$2.97", MONEY_C, size=24, fill=0.2).move_to([-0.35, -1.95, 0])
        lead_in = Line(C2 + np.array([ri2 * 0.8, ri2 * 0.6, 0]), tag_in.get_left(), color=MONEY_C, stroke_width=2)
        lead_out = Line(C2 + np.array([ro2 * 0.94, -ro2 * 0.34, 0]), tag_out.get_left(), color=MONEY_C,
                        stroke_width=2)
        others = sans("for comparison: g5 at 4 h $5.66 · m5 at 2 h $0.47", 22, S.GREY).move_to([3.6, -2.85, 0])
        if others.get_right()[0] > 6.45:
            others.shift(LEFT * (others.get_right()[0] - 6.45))
        foot = sans("some team docs say $1.47: compute only", 20, S.GREY).next_to(others, DOWN, buff=0.12)
        foot.align_to(others, LEFT)
        pocket = serif("a typo becomes pocket change,\nnot a surprise bill", 26, S.WHITE)
        pocket.move_to([3.4, -1.75, 0]).align_to(np.array([0.6, 0, 0]), LEFT)
        dry.move_to([3.4, -0.75, 0]).align_to(np.array([0.6, 0, 0]), LEFT)
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(card_p), run_time=0.4)
            self.play(FadeIn(btn2), Create(in2), Create(out2), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.1) for c in cells[:4]], lag_ratio=0.35),
                      FadeIn(board_t), run_time=1.4)
            self.play(Create(lead_in), FadeIn(tag_in), run_time=0.4)
            vo.wait_until("exactly what the dry run printed")
            self.play(FadeIn(dry), Indicate(cells[3], color=MONEY_C), run_time=0.6)
            vo.wait_until("Inside the account's fence")
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.1) for c in cells[4:]], lag_ratio=0.35), run_time=1.4)
            self.play(Create(lead_out), FadeIn(tag_out), run_time=0.4)
            vo.wait_until("Small numbers")
            self.play(FadeIn(others), FadeIn(foot), run_time=0.5)
            vo.wait_until("the fences turn a typo")
            self.play(FadeIn(pocket, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 5 ---------------------------------------------------------------- why two sets of numbers
        def card(head: str, body: str, color: str, x: float, y: float, w: float = 6.1) -> VGroup:
            h = sans(head, 22, color, weight="BOLD")
            b = serif(body, 24, S.WHITE)
            inner_ = VGroup(h, b).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            bg = RoundedRectangle(width=w, height=inner_.height + 0.4, corner_radius=0.12, stroke_color=color,
                                  stroke_width=2).set_fill(color, 0.06)
            inner_.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.25)
            return VGroup(bg, inner_).move_to([x, y, 0])

        prop = card("11-06 · the team's proposal", "an Allow: 2 types, ≤ 7,200 s", S.GREY, -3.25, 2.3)
        nadir = card("11-11 · Nadir · 8f742a8", "Deny guard rails: 7 types, > 14,400 s", NADIR_C, 3.25, 2.3)
        launch_b = card("our launcher (inner fence)", "2 types · 7,200 s", INNER_FENCE_C, -3.25, 0.15)
        acct_b = card("the account (outer fence)", "7 types · 14,400 s", OUTER_FENCE_C, 3.25, 0.15)
        a_l = Arrow(prop.get_bottom(), launch_b.get_top(), buff=0.08, color=S.GREY, stroke_width=3)
        a_l_t = sans("copied", 20, S.GREY).next_to(a_l, RIGHT, buff=0.12)
        a_r = Arrow(nadir.get_bottom(), acct_b.get_top(), buff=0.08, color=NADIR_C, stroke_width=3)
        a_r_t = sans("applied instead", 20, NADIR_C).next_to(a_r, RIGHT, buff=0.12)
        err_bg = RoundedRectangle(width=12.4, height=1.95, corner_radius=0.15, stroke_color=ERR_C,
                                  stroke_width=2).set_fill(ERR_C, 0.05).move_to([0, -2.35, 0])
        err_h = sans("ERRATA", 20, ERR_C)
        err_1 = VGroup(err_h, mono("README.md:217", 20, S.WHITE), mono("SAGEMAKER_SETUP.md:55-58", 20, S.WHITE),
                       mono(".env.example:83", 20, S.WHITE))
        err_1.arrange(RIGHT, buff=0.3)
        err_1b = serif("call 7,200 s the IAM cap.", 24, S.WHITE)
        err_2 = serif("The IAM cap is 14,400 s; 7,200 s is our own, stricter rule.", 24, PASS_C)
        err = VGroup(err_1, err_1b, err_2).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        err.move_to(err_bg)
        err_1 = VGroup(err_1, err_1b)
        with self.voiceover(SAY[5]) as vo:
            vo.wait_until("On November sixth")
            self.play(FadeIn(prop, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("and the launcher copied")
            ghost = prop.copy().set_opacity(0.35)
            self.add(ghost)
            self.play(ghost.animate.move_to(launch_b), GrowArrow(a_l), FadeIn(a_l_t), run_time=0.9)
            self.play(FadeOut(ghost), FadeIn(launch_b), run_time=0.5)
            vo.wait_until("On November eleventh")
            self.play(FadeIn(nadir, shift=DOWN * 0.1), run_time=0.6)
            self.play(GrowArrow(a_r), FadeIn(a_r_t), FadeIn(acct_b), run_time=0.7)
            vo.wait_until("So three of our docs")
            self.play(FadeIn(err_bg), FadeIn(err_1), run_time=0.7)
            vo.wait_until("It is not")
            self.play(FadeIn(err_2, shift=UP * 0.1), Indicate(launch_b, color=INNER_FENCE_C, scale_factor=1.03),
                      run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 6 ---------------------------------------------------------------- the budget alarm
        C3 = np.array([-3.4, -0.2, 0])
        btn3 = gold_button(0.4, "GPU", 20).move_to(C3)
        in3 = fence_ring(0.95, INNER_FENCE_C, dashed=False).move_to(C3)
        out3 = fence_ring(1.65, OUTER_FENCE_C, dashed=True).move_to(C3)
        bud = Circle(radius=2.5, stroke_color=MONEY_C, stroke_width=2).move_to(C3)
        pile_x = 0.4
        info = VGroup(mono("AC215-SageMaker-Monthly", 24, MONEY_C), sans("a budget alarm: $40 per month", 24,
                                                                         S.WHITE),
                      sans("e-mails the owner at 50 / 80 / 100 %", 24, S.WHITE))
        info.arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([3.9, 1.4, 0])
        if info.get_right()[0] > 6.45:
            info.shift(LEFT * (info.get_right()[0] - 6.45))
        nothing = stamp("stops nothing", ERR_C, size=26, angle=0.08).move_to([3.9, -0.6, 0])
        e10 = VGroup(sans("see", 20, S.GREY), chip("E10", S.GREY, size=20)).arrange(RIGHT, buff=0.12)
        e10.move_to([3.9, -1.7, 0])
        b_src = evidence_tag("notes", "TEAM_SETUP.md:29 · :655").move_to([3.9, -3.2, 0])
        b_src.align_to(np.array([6.4, 0, 0]), RIGHT)
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeIn(btn3), Create(in3), Create(out3), run_time=0.7)
            coins = []
            for k in range(5):
                tk = Dot(C3, radius=0.14, color=OK_C).set_z_index(6)
                self.add(tk)
                self.play(tk.animate.move_to([pile_x, -2.6 + 0.42 * k, 0]), run_time=0.45, rate_func=linear)
                cn = coin20().move_to([pile_x, -2.6 + 0.42 * k, 0])
                self.remove(tk)
                self.add(cn)
                coins.append(cn)
            vo.wait_until("That is the job of a monthly budget alarm")
            self.play(Create(bud), FadeIn(info[0]), run_time=1.0)
            vo.wait_until("set at forty dollars")
            self.play(FadeIn(info[1]), run_time=0.4)
            vo.wait_until("and it only sends e-mails")
            self.play(FadeIn(info[2]), FadeIn(b_src), Flash(bud.get_top(), color=MONEY_C), run_time=0.6)
            vo.wait_until("It stops nothing")
            self.play(FadeIn(nothing, scale=1.3), FadeIn(e10), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 7 ---------------------------------------------------------------- quick check q6
        q = quick_check("--outside-policy skips the inner fence.\nCan it rent a ml.p4d.24xlarge?", width=8.5,
                        size=30).move_to([0, 1.5, 0])
        a = answer_card("No. The outer fence still says Deny.", width=8.0, size=30).move_to([0, -0.6, 0])
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("No.")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(q, a)), run_time=0.6)
