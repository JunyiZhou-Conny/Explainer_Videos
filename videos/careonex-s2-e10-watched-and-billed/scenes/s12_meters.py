"""S12 · The stopwatch and the taxi (CostMeters, meters 2-3).

Left: the CostMeters panel; (2) then (3) lit.
1. Stopwatch (E7's, called back): the hand runs 319 s and stops; the display counts up to $0.065
   (ml.g4dn.xlarge · $0.736/h, training-run.md:16-17). A RED ghost hand runs on to 1,335 s ≈ $0.52 (11-04 job,
   PURPLE "at the g5 rate").
2. Taxi meter (E8's, callback): passengers 0; 24 hour cells fill one by one with nobody calling while the display rolls
   to $5.64–6.12 / day. GREY course tag: Cloud Run can scale to zero (AC215 L14, 28:53); ECS Express can't.
3. Quick check q4. 4. Answer: the $0.065 coin beside a tall GOLD column "≈ $40 · one idle week", "≈ 600×".
"""

from manim import *

from explainer.scene import VoiceScene
from common import (ERR_C, IDLE_WEEK, MONEY_C, NARRATION, S, TRAINING, answer_card, coin, coin_slot, course_tag,
                    evidence_tag, inferred, mono, p2_tracker, piggy_bank, quick_check, sans, see_chips, serif,
                    stopwatch, taxi_meter, meter_reading)

SAY = NARRATION["S12"]
SZ = 20


def tracker_at(active):
    trk = p2_tracker(active, size=SZ)
    trk.shift(DOWN * (trk.get_top()[1] - 3.55))
    return trk


def cost_panel(lit=1):
    """The CostMeters column (left edge), as in S11: four small GOLD instruments; all but `lit` veiled."""
    names = ["coin slot", "stopwatch", "taxi meter", "piggy bank"]
    icons = [coin_slot(0.62), stopwatch(0.3),
             VGroup(RoundedRectangle(width=1.0, height=0.36, corner_radius=0.05, stroke_color=MONEY_C,
                                     stroke_width=2.5).set_fill(S.GREY_DARKER, 1), mono("$ · ·", SZ, MONEY_C)),
             piggy_bank(0.8)]
    cells = VGroup()
    for n, ic in zip(names, icons):
        fr = RoundedRectangle(width=1.75, height=1.42, corner_radius=0.12, stroke_color=MONEY_C,
                              stroke_width=2.2).set_fill(S.GREY_DARKER, 1)
        t = sans(n, SZ, MONEY_C).next_to(fr.get_top(), DOWN, buff=0.1)
        ic.move_to(fr.get_center() + DOWN * 0.2)
        cells.add(VGroup(fr, t, ic))
    cells.arrange(DOWN, buff=0.1).move_to([-5.65, -0.35, 0])
    veils = [Rectangle(width=c[0].width + 0.06, height=c[0].height + 0.06, stroke_width=0)
             .set_fill(S.BG, 0.72).move_to(c[0]) for c in cells]
    g = VGroup(cells, *[v for i, v in enumerate(veils) if i != lit])
    g.cells, g.veils = cells, veils
    g.lit = lit
    return g


class StopwatchAndTaxi(VoiceScene):
    def construct(self):
        trk = tracker_at("stopwatch")
        panel = cost_panel(1)
        self.add(trk, panel)

        # ------------------------------------------------------------ 1 · the stopwatch
        C = np.array([-1.75, -0.45, 0])
        R = 1.85
        FULL = 1500.0

        def ang(v):
            return PI / 2 - TAU * v / FULL

        def at(v, r):
            return C + r * np.array([np.cos(ang(v)), np.sin(ang(v)), 0])

        face = Circle(radius=R, stroke_color=MONEY_C, stroke_width=3).set_fill(S.GREY_DARKER, 1).move_to(C)
        crown = Rectangle(width=0.3, height=0.2, stroke_color=MONEY_C, stroke_width=2.5).next_to(face, UP, buff=0)
        minor = VGroup(*[Line(at(v, R * 0.9), at(v, R), color=S.GREY, stroke_width=2) for v in range(0, 1500, 100)])
        nums = VGroup(*[mono(f"{v}", SZ, S.GREY).move_to(at(v, R * 0.72)) for v in (0, 500, 1000)])
        unit = sans("seconds", SZ, S.GREY).move_to(C + DOWN * 0.75)
        hand = Line(C, at(0, R * 0.84), color=S.WHITE, stroke_width=5)
        ghost = Line(C, at(0, R * 0.84), color=ERR_C, stroke_width=4).set_opacity(0.0)
        pin = Dot(C, radius=0.07, color=S.WHITE)
        watch = VGroup(face, crown, minor, nums, unit, ghost, hand, pin)

        X1 = 1.0
        head = VGroup(sans("SageMaker training job", SZ + 4, S.WHITE),
                      VGroup(mono("ml.g4dn.xlarge", SZ + 2, S.WHITE), mono("· $0.736/h", SZ + 2, MONEY_C))
                      .arrange(RIGHT, buff=0.15),
                      serif("per second while running", SZ + 4, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        head.move_to([0, 2.2, 0]).align_to([X1, 0, 0], LEFT)

        sec = ValueTracker(0.0)
        RATE = 0.736 / 3600

        def display():
            v = sec.get_value()
            t = VGroup(mono(f"{v:,.0f} s", SZ + 10, S.WHITE), mono(f"${v * RATE:.3f}", SZ + 14, MONEY_C))
            return t.arrange(RIGHT, buff=0.5).move_to([0, 0.55, 0]).align_to([X1, 0, 0], LEFT)

        disp = always_redraw(display)
        src = VGroup(mono("training-run.md:16-17", SZ, S.GREY)).next_to(disp, DOWN, buff=0.12)
        src.align_to([X1, 0, 0], LEFT)

        with self.voiceover(SAY[0]) as vo:
            self.play(Indicate(panel.cells[1], color=MONEY_C, scale_factor=1.05), FadeIn(watch, scale=0.9),
                      run_time=0.9)
            vo.wait_until("SageMaker rents")
            self.play(FadeIn(head, shift=LEFT * 0.2), run_time=0.6)
            self.add(disp)
            vo.wait_until("Our graded training")
            self.play(sec.animate.set_value(TRAINING["seconds"]),
                      Rotate(hand, angle=-TAU * TRAINING["seconds"] / FULL, about_point=C),
                      run_time=2.4, rate_func=linear)
            stop = Line(at(319, R * 0.8), at(319, R * 1.08), color=MONEY_C, stroke_width=6)
            self.play(Create(stop), Flash(at(319, R * 1.05), color=MONEY_C, flash_radius=0.3), FadeIn(src),
                      run_time=0.6)
            final = disp.copy()
            self.remove(disp)
            self.add(final)
            self.play(Circumscribe(final[1], color=MONEY_C), run_time=0.8)

            vo.wait_until("A failed run")
            ghost.set_opacity(0.8)
            ghost.rotate(-TAU * TRAINING["seconds"] / FULL, about_point=C)
            self.add(ghost)
            self.play(Rotate(ghost, angle=-TAU * (TRAINING["ghost_s"] - TRAINING["seconds"]) / FULL, about_point=C),
                      run_time=2.2, rate_func=linear)
            gtk = Line(at(1335, R * 0.8), at(1335, R * 1.08), color=ERR_C, stroke_width=6)
            card = VGroup(VGroup(mono("11-04 job · 1,335 s ≈", SZ + 2, ERR_C), mono("$0.52", SZ + 6, ERR_C))
                          .arrange(RIGHT, buff=0.12),
                          serif("trained fine, crashed writing results", SZ + 2, S.WHITE),
                          inferred("at the g5 rate, ≈ $1.41/h", SZ)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            card.move_to([0, -1.45, 0]).align_to([X1, 0, 0], LEFT)
            self.play(Create(gtk), FadeIn(card, shift=UP * 0.1), run_time=0.7)

        # keep the training coin for the answer
        tcoin = VGroup(coin(0.22), mono("$0.065", SZ + 4, MONEY_C), sans("training run", SZ, S.GREY))
        tcoin[1].next_to(tcoin[0], RIGHT, buff=0.12)
        tcoin[2].next_to(tcoin[1], RIGHT, buff=0.15)

        # ------------------------------------------------------------ 2 · the taxi meter
        with self.voiceover(SAY[1]) as vo:
            new_trk = tracker_at("taxi meter")
            self.play(FadeOut(VGroup(watch, stop, gtk, card, head, src)), FadeOut(final),
                      Transform(trk, new_trk), FadeIn(panel.veils[1]), run_time=0.7)
            self.play(FadeOut(panel.veils[2]), Indicate(panel.cells[2], color=MONEY_C, scale_factor=1.05),
                      run_time=0.7)
            taxi = taxi_meter("$0.00", "per day", width=3.6, size=36, passengers=0).scale(1.12).move_to([1.0, 1.55, 0])
            e8 = see_chips("E8", size=SZ).next_to(taxi, RIGHT, buff=0.4)
            self.play(FadeIn(taxi, shift=DOWN * 0.15), FadeIn(e8), run_time=0.7)

            vo.wait_until("It charges by the hour")
            cells = VGroup(*[RoundedRectangle(width=0.36, height=0.5, corner_radius=0.05, stroke_color=MONEY_C,
                                              stroke_width=1.8) for _ in range(24)]).arrange(RIGHT, buff=0.07)
            cells.move_to([1.0, -0.4, 0])
            clab = VGroup(sans("24 hours", SZ, S.GREY), sans("·  passengers: 0  ·  billed every hour it exists",
                                                              SZ, S.WHITE)).arrange(RIGHT, buff=0.1)
            clab.next_to(cells, DOWN, buff=0.15)
            rec = sans("per hour: Fargate 4 vCPU $0.197 + ALB $0.023 + public IPv4 $0.015–0.035", SZ, S.GREY)
            rec.next_to(clab, DOWN, buff=0.15)
            self.play(Create(cells), FadeIn(clab), FadeIn(rec), run_time=0.8)

            vo.wait_until("With nobody calling")
            dollars = ValueTracker(0.0)

            def reading():
                return meter_reading(taxi, f"${dollars.get_value():.2f}", 36)
            live = always_redraw(reading)
            self.remove(taxi.reading)
            self.add(live)
            fills = [c.animate.set_fill(MONEY_C, 0.55) for c in cells]
            self.play(dollars.animate.set_value(5.64), LaggedStart(*fills, lag_ratio=0.6), run_time=2.6,
                      rate_func=linear)
            self.remove(live)
            end = meter_reading(taxi, "$5.64–6.12", 36)
            self.add(end)
            self.play(Flash(taxi.display.get_right(), color=MONEY_C, flash_radius=0.35), run_time=0.5)
            tag = evidence_tag("notes", "deploy/retrieve/README.md:59-72", SZ).move_to([1.0, -2.35, 0])
            self.play(FadeIn(tag), run_time=0.4)

            vo.wait_until("The Cloud Run service")
            ctt = sans("Course version: AC215 L14, 28:53 · Cloud Run can scale to zero", SZ, S.GREY)
            ct = VGroup(RoundedRectangle(width=ctt.width + 0.3, height=ctt.height + 0.2, corner_radius=0.08,
                                         stroke_color=S.GREY, stroke_width=1.2).move_to(ctt), ctt)
            ct.move_to([1.0, -3.05, 0])
            self.play(FadeOut(tag), FadeIn(ct, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("This one can't")
            cant = VGroup(mono("ECS Express", SZ + 4, S.WHITE), sans("can't: the meter never stops at 0", SZ + 4, ERR_C)
                          ).arrange(RIGHT, buff=0.15).move_to([1.0, 0.3, 0])
            self.play(FadeIn(cant), Indicate(end, color=ERR_C), run_time=0.8)

        # ------------------------------------------------------------ 3 · quick check q4
        stage = VGroup(taxi, end, e8, cells, clab, rec, ct, cant)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(stage), run_time=0.5)
            qc = quick_check("The training job has ended, the service is still up,\n"
                             "nobody calls for a week. Which meters are still running?", width=10.0)
            qc.move_to([0.75, 0.6, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.6)
        self.wait(3.0)

        # ------------------------------------------------------------ 4 · the answer: 600×
        with self.voiceover(SAY[3]) as vo:
            ans = answer_card("Only the taxi (plus rent): ≈ $40 for the week.", width=9.0)
            ans.move_to([0.75, 2.45, 0])
            self.play(FadeOut(qc), FadeIn(ans), run_time=0.6)
            BASE = -2.7
            tcoin.move_to([-1.6, BASE + 0.25, 0])
            col = Rectangle(width=1.3, height=4.0, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.55)
            col.move_to([3.6, BASE + 2.0, 0])
            cl = VGroup(mono(IDLE_WEEK, SZ + 8, MONEY_C), sans("one idle week", SZ, S.WHITE)).arrange(DOWN, buff=0.05)
            cl.next_to(col, RIGHT, buff=0.25)
            floor = Line([-3.6, BASE, 0], [5.6, BASE, 0], color=S.GREY_DARK, stroke_width=2)
            self.play(Create(floor), FadeIn(tcoin), run_time=0.5)
            vo.wait_until("That's about forty")
            self.play(GrowFromEdge(col, DOWN), run_time=1.4)
            self.play(FadeIn(cl), run_time=0.4)
            vo.wait_until("roughly six hundred")
            x600 = mono("≈ 600×", SZ + 16, MONEY_C).move_to([0.9, -0.2, 0])
            arr = Arrow(tcoin[0].get_top() + UP * 0.1, col.get_left() + UP * 0.6, buff=0.1, color=MONEY_C,
                        stroke_width=3)
            m = evidence_tag("measured", "arithmetic: $39.48–42.84, 605–657×", SZ).move_to([0.75, -3.2, 0])
            self.play(GrowArrow(arr), FadeIn(x600, scale=1.3), FadeIn(m), run_time=0.8)
        self.wait(1.2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
