"""S12 · The meter that runs with nobody in the cab.

1. V-J `CostMeters`, taxi meter only: an empty cab with a request counter at 0, the GOLD meter, and the runbook's three
   per-hour inputs (deploy/retrieve/README.md:64-67) feeding coins into it. The coin slot (Bedrock) and the piggy bank
   (ECR, the secret) drawn dim with a "see E10" chip. SageMaker's job stops by itself; this stops only when deleted.
2. A clock runs through a whole night; the counter stays at 0; the meter rolls to $5.64–6.12 / day at 4 vCPU
   (MEASURED arithmetic, checks/e8_facts.sh); a ghost second cab at 2 vCPU shows $3.29–3.77 / day. The plan: deploy
   shortly before grading, delete right after. GREY "see E10" chip.
3. Quick check q5 → answer: Fargate, the ALB and its IPv4 by the hour · ECR by the month (cents) · Bedrock per lookup.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, ERR_C, MONEY_C, NARRATION, OK_C, PER_DAY, PER_HOUR, QUESTION_C, TRACK_P2, answer_card,
                    chip, coin, evidence_tag, meter_reading, mono, quick_check, sans, serif, taxi_meter, tracker)

SAY = NARRATION["S12"]


# ------------------------------------------------------------------ glyphs (this scene only)
def cab(color: str = AWS_C, dashed: bool = True, width: float = 2.6) -> VGroup:
    """A side-view taxi: body, cabin, two wheels, a roof sign (same drawing as S11)."""
    w = width
    body = RoundedRectangle(width=w, height=0.55, corner_radius=0.12, stroke_color=color, stroke_width=3)
    cabin = Polygon([-w * 0.28, 0, 0], [-w * 0.18, 0.45, 0], [w * 0.2, 0.45, 0], [w * 0.3, 0, 0],
                    stroke_color=color, stroke_width=3).next_to(body, UP, buff=0)
    wheels = VGroup(*[Circle(radius=0.2, stroke_color=color, stroke_width=3).set_fill(S.BG, 1)
                      .move_to(body.get_bottom() + RIGHT * dx * w) for dx in (-0.28, 0.28)])
    roof = RoundedRectangle(width=0.95, height=0.34, corner_radius=0.05, stroke_color=color, stroke_width=2
                            ).set_fill(color, 0.25).next_to(cabin, UP, buff=0.02)
    rt = sans("TAXI", 20, color).move_to(roof)
    shell = VGroup(body, cabin)
    if dashed:
        shell = VGroup(*[DashedVMobject(m, num_dashes=30) for m in shell])
    return VGroup(shell, wheels, roof, rt)


def coin_slot(color: str = MONEY_C) -> VGroup:
    box = RoundedRectangle(width=0.8, height=0.9, corner_radius=0.08, stroke_color=color, stroke_width=2.5)
    slot = Line(LEFT * 0.2, RIGHT * 0.2, color=color, stroke_width=5).move_to(box.get_center() + UP * 0.2)
    return VGroup(box, slot)


def piggy(color: str = MONEY_C) -> VGroup:
    body = Ellipse(width=1.0, height=0.7, stroke_color=color, stroke_width=2.5)
    legs = VGroup(*[Line(body.get_bottom() + RIGHT * dx + UP * 0.05, body.get_bottom() + RIGHT * dx + DOWN * 0.12,
                         color=color, stroke_width=3) for dx in (-0.25, 0.25)])
    snout = Circle(radius=0.1, stroke_color=color, stroke_width=2.5).next_to(body, RIGHT, buff=-0.06)
    slot = Line(LEFT * 0.15, RIGHT * 0.15, color=color, stroke_width=4).move_to(body.get_top() + DOWN * 0.12)
    return VGroup(body, legs, snout, slot)


def dim_in_place(g: VGroup, k: float = 0.3) -> VGroup:
    """Scale every stroke and fill opacity by k (unlike set_opacity, empty fills stay empty)."""
    for m in g.get_family():
        if isinstance(m, VMobject):
            m.set_stroke(opacity=m.get_stroke_opacity() * k, family=False)
            m.set_fill(opacity=m.get_fill_opacity() * k, family=False)
    return g


def clock(r: float = 0.55) -> VGroup:
    face = Circle(radius=r, stroke_color=S.WHITE, stroke_width=3)
    ticks = VGroup(*[Line(r * 0.8 * np.array([np.sin(a), np.cos(a), 0]), r * np.array([np.sin(a), np.cos(a), 0]),
                          color=S.GREY, stroke_width=2) for a in np.linspace(0, TAU, 12, endpoint=False)])
    g = VGroup(face, ticks)
    g.face = face
    return g


class CostMeter(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P2, "steady")

        # 1 ---------------------------------------------------------------- the dashboard: taxi meter only
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            tx = cab().move_to([-4.6, 1.45, 0])
            empty = serif("nobody in the cab", 22, S.GREY).next_to(tx, DOWN, buff=0.15)
            reqs = VGroup(sans("requests", 22, S.GREY), mono("0", 30, S.WHITE)).arrange(RIGHT, buff=0.2
                                                                                      ).next_to(empty, DOWN, buff=0.2)
            meter = taxi_meter("$0.00", sub="per hour", width=3.4).move_to([0.4, 1.6, 0])
            meter[2].become(sans("METER", 20, MONEY_C).next_to(meter.display, UP, buff=0.08).align_to(meter.display, LEFT))
            self.play(FadeIn(tx, shift=RIGHT * 0.3), FadeIn(empty), FadeIn(reqs), FadeIn(meter), run_time=0.9)
            # the dim right column: E10's two meters
            slot = VGroup(coin_slot(), VGroup(sans("Bedrock", 22, MONEY_C), serif("per lookup", 22, S.GREY)
                                              ).arrange(DOWN, buff=0.1)).arrange(RIGHT, buff=0.2)
            pig = VGroup(piggy(), VGroup(sans("ECR · secret", 22, MONEY_C), serif("per month", 22, S.GREY)
                                         ).arrange(DOWN, buff=0.1)).arrange(RIGHT, buff=0.2)
            right = VGroup(slot, pig).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([4.9, 1.2, 0])
            see10 = chip("see E10", S.GREY, size=20).next_to(right, DOWN, buff=0.25)
            dim_in_place(right, 0.35)
            self.play(FadeIn(right), FadeIn(see10), run_time=0.6)

            vo.wait_until("The service bills while it exists")
            exists = chip("bills while it exists, not while it's used", MONEY_C, size=22, mono_font=False, fill=0.1
                          ).move_to([0, -2.55, 0])
            self.play(FadeIn(exists, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("The task, the load balancer")
            ins = VGroup()
            for lab, val in PER_HOUR:
                ins.add(VGroup(sans(lab, 22, S.WHITE), mono(f"{val}/h", 22, MONEY_C)))
            for row in ins:
                row[1].next_to(row[0], RIGHT, buff=0.3)
            ins.arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([0.4, -0.55, 0])
            tag = evidence_tag("notes", "the runbook").next_to(ins, UP, buff=0.15).align_to(ins, LEFT)
            tag.set_y(0.55)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in ins], lag_ratio=0.35), FadeIn(tag),
                      run_time=1.4)
            # coins rise from each input into the meter
            for _ in range(2):
                cs = [coin(0.12).move_to(r[1].get_right() + RIGHT * 0.25) for r in ins]
                self.play(*[FadeIn(c, scale=0.5) for c in cs], run_time=0.25)
                self.play(*[c.animate.move_to(meter.display.get_bottom() + UP * 0.1) for c in cs], run_time=0.7)
                self.play(*[FadeOut(c, scale=0.3) for c in cs], Indicate(meter.display, color=MONEY_C, scale_factor=1.04),
                          run_time=0.3)
            hourly = meter_reading(meter, "$0.24–0.26")
            self.play(Transform(meter.reading, hourly), run_time=0.6)
            vo.wait_until("That's like the SageMaker training job")
            self.play(FadeOut(exists), run_time=0.3)
            sm = VGroup(chip("SageMaker training job (E7)", S.GREY, size=20, mono_font=False),
                        serif("stops by itself", 24, OK_C)).arrange(RIGHT, buff=0.2)
            us = VGroup(chip("this service", AWS_C, size=20, mono_font=False),
                        serif("stops only when you delete it", 24, ERR_C)).arrange(RIGHT, buff=0.2)
            cmp_ = VGroup(sm, us).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0.2, -2.65, 0])
            self.play(FadeIn(sm[0]), run_time=0.5)
            vo.wait_until("a training job stops by itself")
            self.play(FadeIn(sm[1]), run_time=0.5)
            vo.wait_until("This stops only when you delete it")
            self.play(FadeIn(us), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- a whole night, nobody calls, the meter runs
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(cmp_), FadeOut(ins), FadeOut(tag), run_time=0.6)
            ck = clock().move_to([-4.6, -1.7, 0])
            hours = ValueTracker(0.0)          # 0 = midnight UTC, runs to 24
            c0 = ck.face.get_center()
            hand = always_redraw(lambda: Line(c0, c0 + 0.45 * np.array([np.sin(TAU * hours.get_value() / 12),
                                                                          np.cos(TAU * hours.get_value() / 12), 0]),
                                              color=S.WHITE, stroke_width=4))
            hl = always_redraw(lambda: mono(f"{int(hours.get_value()) % 24:02d}:00", 24, S.WHITE
                                            ).next_to(ck, RIGHT, buff=0.25))
            vo.wait_until("Midnight")
            self.play(FadeIn(ck), FadeIn(hand), FadeIn(hl), run_time=0.6)
            self.play(Transform(meter[3], serif("so far today", 20, S.GREY).move_to(meter[3])), run_time=0.4)
            dollars = ValueTracker(0.0)
            live = always_redraw(lambda: meter_reading(meter, f"${dollars.get_value():.2f}"))
            self.remove(meter.reading)
            self.add(live)
            vo.wait_until("The request counter sits at zero")
            self.play(Indicate(reqs, color=S.WHITE, scale_factor=1.15), run_time=0.8)
            vo.wait_until("and the meter keeps running")
            self.play(hours.animate.set_value(24), dollars.animate.set_value(5.64), run_time=4.0, rate_func=linear)
            live.clear_updaters()
            final = meter_reading(meter, f"{PER_DAY['4vcpu']}")
            self.play(Transform(live, final), Transform(meter[3], serif("per day · 4 vCPU", 20, S.GREY).move_to(meter[3])),
                      run_time=0.6)
            meas = evidence_tag("measured", "per-day arithmetic").next_to(meter, RIGHT, buff=0.3)
            meas.set_x(0.4).next_to(meter, DOWN, buff=0.15)
            self.play(FadeIn(meas), run_time=0.4)
            vo.wait_until("about three and a half at two")
            ghost = dim_in_place(cab(S.GREY, dashed=True, width=2.0), 0.7).move_to([-0.6, -1.4, 0])
            gl = VGroup(chip("2 vCPU", S.GREY, size=20), mono(f"{PER_DAY['2vcpu']} / day", 24, MONEY_C)
                        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(ghost, RIGHT, buff=0.3)
            self.play(FadeIn(ghost, shift=RIGHT * 0.3), FadeIn(gl), run_time=0.8)
            vo.wait_until("That's why the plan was always")
            plan = chip("the plan: deploy shortly before grading, delete right after", OK_C, size=22, mono_font=False,
                        fill=0.1).move_to([0.6, -2.75, 0])
            if plan.width > 10.0:
                plan.scale_to_fit_width(10.0)
            self.play(FadeIn(plan, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Episode ten adds up")
            e10 = chip("see E10: the 11-11 → 11-26 total and the $50/month plan figure", S.GREY, size=20,
                       mono_font=False, fill=0.05).move_to([0.6, -3.35, 0])
            self.play(FadeIn(e10), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        hand.clear_updaters()
        hl.clear_updaters()
        stage = VGroup(tx, empty, reqs, meter, live, right, see10, ck, hand, hl, meas, ghost, gl, plan, e10)

        # 3 ---------------------------------------------------------------- quick check q5
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(stage), run_time=0.6)
            q = quick_check("Fargate, the load balancer, Bedrock, ECR:\nwhich bill with nobody calling?", width=8.0
                            ).move_to([0, 2.2, 0])
            self.play(FadeIn(q, scale=0.95), run_time=0.6)
            names = ["Fargate", "load balancer + IPv4", "ECR", "Bedrock"]
            cards = VGroup(*[chip(n, S.GREY, size=24, mono_font=False, fill=0.05) for n in names]
                           ).arrange(DOWN, buff=0.2, aligned_edge=RIGHT)
            cards.move_to([-1.2, -0.05, 0]).align_to(np.array([-0.4, 0, 0]), RIGHT)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cards], lag_ratio=0.2), run_time=1.0)
            vo.wait_until("the load balancer and its addresses, by the hour")
            ans = answer_card("Fargate, the ALB and its IPv4 by the hour · ECR by the month (cents)\n"
                              "Bedrock only per lookup", width=11.0, size=24).move_to([0, -2.6, 0])
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.5)
            notes = []
            for i in (0, 1):
                n = VGroup(coin(0.14), serif("by the hour", 22, MONEY_C)).arrange(RIGHT, buff=0.1
                                                                                ).next_to(cards[i], RIGHT, buff=0.3)
                notes.append(n)
            self.play(cards[0].bg.animate.set_stroke(MONEY_C), cards[1].bg.animate.set_stroke(MONEY_C),
                      FadeIn(notes[0]), FadeIn(notes[1]), run_time=0.7)
            vo.wait_until("ECR by the month")
            n2 = serif("by the month · cents", 22, S.GREY).next_to(cards[2], RIGHT, buff=0.3)
            self.play(FadeIn(n2), run_time=0.5)
            vo.wait_until("Bedrock only per lookup")
            n3 = serif("only per lookup", 22, S.GREY).next_to(cards[3], RIGHT, buff=0.3)
            self.play(FadeIn(n3), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.wait(1.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
