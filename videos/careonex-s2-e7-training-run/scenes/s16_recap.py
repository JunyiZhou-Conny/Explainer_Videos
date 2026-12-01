"""S16 · Honest caveats, recap, and what M4 shows.

0. Three RED-outlined honesty cards, one at a time (validation optimistic; TEST30 15 -> 18 with a counter and
   5 up / 1 down arrows; no recorded exam score), with the GREY legend of the three test sets
   (TEST30_BASELINE.md:70, :77-79; training-run.md:53-54).
1. The journey: a PINK token walks the eight hops top to bottom, each hop lights with its one-line takeaway; M3 stamp.
2. The hook card returns: 319 s billed vs 44 s learning, with the laptop bar (1,102 s of epochs) beside it; the
   answer card and three chips (one commit, two fences, key kept out); a one-line reprise of "two meanings of
   serverless".
3. "In M4" card: design.md rows (:268, :287-288, :300), 131 tests in CI (MEASURED, E11), just up vs
   just serve-cross-encoder (:197, :699), the TF question /health -> run_name; chip "the whole M4 submission: E12".
4. Test yourself (7 questions, BRIEF "Recap") and the next-episode chip.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ARROW_C, BILLED_S, EPOCHS_S, ERR_C, KITCHEN_C, LAPTOP_EPOCHS_S, MONEY_C, NARRATION, OK_C,
                    OUR_C, PASS_C, QUESTION_C, STORE_C, TESTS_COLLECTED, TRACK, chip, evidence_tag, mono, padlock,
                    sans, serif, stamp)

SAY = NARRATION["S16"]


def red_card(num: str, lines: str, width: float = 12.6, size: float = 24) -> VGroup:
    n = sans(num, 30, ERR_C, weight="BOLD")
    body = serif(lines, size)
    if body.width > width - 1.6:
        body.scale_to_fit_width(width - 1.6)
    bg = RoundedRectangle(width=width, height=body.height + 0.4, corner_radius=0.12, stroke_color=ERR_C,
                          stroke_width=2.5).set_fill(ERR_C, 0.06)
    n.move_to(bg.get_left() + RIGHT * 0.45)
    body.next_to(n, RIGHT, buff=0.35)
    g = VGroup(bg, n, body)
    g.bg, g.body = bg, body
    return g


def mini_term(cmd: str, width: float = 0, size: float = 22) -> VGroup:
    t = mono("$ " + cmd, size, S.WHITE)
    width = max(width, t.width + 0.4)
    bg = RoundedRectangle(width=width, height=t.height + 0.3, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
    t.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.2)
    g = VGroup(bg, t)
    g.bg = bg
    return g


class Recap(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- three honest caveats
        head = sans("three honest caveats", 30, ERR_C).move_to([0, 3.2, 0])
        c1 = red_card("1", "Validation questions were written and judged by the same LLM (Nova Pro),\n"
                           "and they share passages with training: optimistic.")
        c2 = red_card("2", "On 30 human questions, answer first among source passages:\n"
                           "a direction, not a significant result. Scored with the laptop-trained twin.")
        c3 = red_card("3", "No recorded test-set result for the graded SageMaker model:\n"
                           "the job only scores unlabelled exam pairs; the laptop report was never kept.")
        cards = VGroup(c1, c2, c3).arrange(DOWN, buff=0.62).move_to([0, 0.75, 0])
        # card 1: a loop, the same model writes and judges
        loop_l = sans("writes", 20, S.GREY)
        loop_r = sans("judges", 20, S.GREY)
        nova = chip("Nova Pro", KITCHEN_C, size=20, mono_font=False, fill=0.15)
        loop = VGroup(loop_l, nova, loop_r).arrange(RIGHT, buff=0.45)
        loop.next_to(c1, DOWN, buff=0.1).align_to(c1.body, LEFT)
        arc = VGroup(Arrow(nova.get_left(), loop_l.get_right(), buff=0.04, color=ERR_C, stroke_width=2.5,
                           max_tip_length_to_length_ratio=0.35),
                     Arrow(nova.get_right(), loop_r.get_left(), buff=0.04, color=ERR_C, stroke_width=2.5,
                           max_tip_length_to_length_ratio=0.35))
        same = sans("the same model on both sides", 20, ERR_C).next_to(loop, RIGHT, buff=0.4)
        arc.add(same)
        # card 2: a counter 15 -> 18, with 5 up / 1 down
        cnt = ValueTracker(15)
        num = always_redraw(lambda: mono(f"{int(round(cnt.get_value()))} / 30", 24, QUESTION_C).move_to(
            c2.bg.get_right() + LEFT * 0.9 + DOWN * (c2.bg.height / 2 + 0.25)))
        ups = VGroup(*[Triangle(stroke_width=0).set_fill(OK_C, 1).scale(0.09) for _ in range(5)])
        down = Triangle(stroke_width=0).set_fill(ERR_C, 1).scale(0.09).rotate(PI)
        arrows = VGroup(*ups, down).arrange(RIGHT, buff=0.08)
        ud = VGroup(arrows, sans("5 up, 1 down", 20, S.GREY)).arrange(RIGHT, buff=0.15)
        ud.next_to(num, LEFT, buff=0.4)
        legend = VGroup(
            chip("the exam = 232 human questions, labels on the laptop", STORE_C, size=20, mono_font=False, fill=0.1),
            chip("TEST30 = Caroline's 30 caller questions", QUESTION_C, size=20, mono_font=False, fill=0.1),
            chip("Marco's test split = empty", S.GREY, size=20, mono_font=False, fill=0.0),
        )
        VGroup(legend[1], legend[2]).arrange(RIGHT, buff=0.25)
        legend[0].move_to([0, -2.75, 0])
        VGroup(legend[1], legend[2]).move_to([0, -3.3, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.2), run_time=0.5)
            vo.wait_until("The validation questions")
            self.play(FadeIn(c1, shift=RIGHT * 0.3), run_time=0.6)
            self.play(FadeIn(loop), GrowArrow(arc[0]), GrowArrow(arc[1]), FadeIn(arc[2]), run_time=0.8)
            vo.wait_until("On Caroline's thirty")
            self.play(FadeIn(c2, shift=RIGHT * 0.3), FadeIn(num), run_time=0.6)
            vo.wait_until("eighteen times")
            self.play(cnt.animate.set_value(18), LaggedStart(*[FadeIn(a, shift=UP * 0.1) for a in arrows],
                                                             lag_ratio=0.15), FadeIn(ud[1]), run_time=1.2)
            vo.wait_until("a direction")
            self.play(Indicate(c2.body, color=ERR_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("And the graded model's")
            self.play(FadeIn(c3, shift=RIGHT * 0.3), FadeIn(legend, shift=UP * 0.2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.3))
        num.clear_updaters()
        self.play(FadeOut(VGroup(head, c1, c2, c3, loop, arc, num, ud, legend)), run_time=0.6)

        # 1 ---------------------------------------------------------------- the journey, hop by hop
        takeaways = ["the exam kept clean", "a complete order", "AWS's kitchen, our 20 KB recipe",
                     "filled and emptied for us", "one folder, model.tar.gz", "a written rule; it once said no",
                     "one tag: code + model", "1 s deadline, safe fallback"]
        jhead = sans("the journey", 30, ARROW_C).move_to([-4.4, 3.25, 0])
        rows, dots = [], []
        y0, dy = 2.45, 0.74
        for i, (hop, tk) in enumerate(zip(TRACK, takeaways)):
            y = y0 - i * dy
            d = Circle(radius=0.11, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY, 0).move_to([-6.1, y, 0])
            c = chip(hop, S.GREY_DARK, size=22, fill=0.06)
            c.move_to([-5.7 + c.width / 2, y, 0])
            t = serif(tk, 26, S.WHITE).move_to([-0.6, y, 0]).align_to([-0.9, 0, 0], LEFT)
            rows.append((c, t))
            dots.append(d)
        spine = Line([-6.1, y0, 0], [-6.1, y0 - 7 * dy, 0], color=S.GREY_DARK, stroke_width=2)
        tok = Dot(radius=0.13, color=ARROW_C).move_to(dots[0])
        m3 = stamp("M3", S.WHITE, size=30, angle=-0.15).move_to([5.6, 2.6, 0])
        anchors = ["Labelled pairs", "One request", "A rented GPU", "Drawers that", "A model in S3",
                   "A gate that", "A Docker layer", "And a lookup"]
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(jhead), Create(spine), *[FadeIn(d) for d in dots],
                      *[FadeIn(c) for c, _ in rows], run_time=0.9)
            self.play(FadeIn(tok, scale=1.5), run_time=0.3)
            for i, (c, t) in enumerate(rows):
                vo.wait_until(anchors[i])
                self.play(tok.animate.move_to(dots[i]), dots[i].animate.set_fill(ARROW_C, 1).set_stroke(ARROW_C),
                          c.bg.animate.set_stroke(ARROW_C).set_fill(ARROW_C, 0.3),
                          FadeIn(t, shift=LEFT * 0.2), run_time=0.5)
            self.play(FadeIn(m3, scale=1.4), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.3))
        self.play(FadeOut(VGroup(jhead, spine, *dots, tok, m3, *[VGroup(c, t) for c, t in rows])), run_time=0.6)

        # 2 ---------------------------------------------------------------- the hook, answered
        q = serif("We paid for 319 seconds of a GPU. What were we paying for?", 30, QUESTION_C).move_to([0, 3.15, 0])
        per_s = 9.0 / LAPTOP_EPOCHS_S
        x0 = -4.2
        lab_job = sans("SageMaker job", 22, S.WHITE).move_to([-5.4, 2.1, 0])
        lab_lap = sans("laptop CPU", 22, S.WHITE).move_to([-5.4, 1.25, 0])
        bar_job = Rectangle(width=BILLED_S * per_s, height=0.45, stroke_color=MONEY_C, stroke_width=2)
        bar_job.set_fill(MONEY_C, 0.35).move_to([x0 + BILLED_S * per_s / 2, 2.1, 0])
        sl = Rectangle(width=EPOCHS_S * per_s, height=0.45, stroke_width=0).set_fill(S.WHITE, 0.95)
        sl.move_to(bar_job.get_right() + LEFT * (0.25 + EPOCHS_S * per_s / 2))
        job_t = sans("319 s billed · 44 s learning", 22, MONEY_C).next_to(bar_job, RIGHT, buff=0.2)
        bar_lap = Rectangle(width=LAPTOP_EPOCHS_S * per_s, height=0.45, stroke_color=S.GREY, stroke_width=2)
        bar_lap.set_fill(S.GREY, 0.3).move_to([x0 + LAPTOP_EPOCHS_S * per_s / 2, 1.25, 0])
        lap_t = sans("1,102 s of epochs", 22, S.GREY).next_to(bar_lap, DOWN, buff=0.1).align_to(bar_lap, RIGHT)
        ans = serif("The 319 seconds bought a run anyone can repeat\nfrom one commit, inside two fences, "
                    "with the key kept out.", 30, S.WHITE)
        ans_bg = RoundedRectangle(width=ans.width + 0.6, height=ans.height + 0.45, corner_radius=0.15,
                                  stroke_color=OK_C, stroke_width=2.5).set_fill(S.BG, 0.96)
        ans_g = VGroup(ans_bg, ans).move_to([0, -0.35, 0])
        ans.move_to(ans_bg)
        commit = chip("one commit", OUR_C, size=24, fill=0.15)
        rings = VGroup(DashedVMobject(Circle(radius=0.32, stroke_color=KITCHEN_C, stroke_width=3), num_dashes=14),
                       Circle(radius=0.2, stroke_color=OUR_C, stroke_width=3))
        fences = VGroup(rings, sans("two fences", 24, S.WHITE)).arrange(RIGHT, buff=0.15)
        lock = padlock(None, scale=1.0)
        keyout = VGroup(lock, sans("key kept out", 24, S.WHITE)).arrange(RIGHT, buff=0.15)
        trio = VGroup(commit, fences, keyout).arrange(RIGHT, buff=1.0).move_to([0, -1.95, 0])
        srv = VGroup(sans("serverless training = job-shaped, the meter stops (here)", 20, OUR_C),
                     sans("serverless service = runs until deleted (E8)", 20, KITCHEN_C)).arrange(DOWN, buff=0.12)
        srv.move_to([0, -3.05, 0])
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(q, shift=DOWN * 0.2), run_time=0.6)
            self.play(FadeIn(lab_job), GrowFromEdge(bar_job, LEFT), run_time=0.8)
            self.play(FadeIn(job_t), run_time=0.3)
            vo.wait_until("Forty-four seconds")
            self.play(FadeIn(sl), Indicate(job_t, color=S.WHITE, scale_factor=1.05), run_time=0.6)
            self.play(FadeIn(lab_lap), GrowFromEdge(bar_lap, LEFT), run_time=1.0)
            self.play(FadeIn(lap_t), run_time=0.3)
            vo.wait_until("But mostly")
            self.play(FadeIn(ans_g, scale=0.95), run_time=0.7)
            vo.wait_until("repeat from one commit")
            self.play(FadeIn(commit, shift=UP * 0.2), run_time=0.4)
            vo.wait_until("inside two fences")
            self.play(FadeIn(fences, shift=UP * 0.2), run_time=0.4)
            vo.wait_until("with the key kept out")
            self.play(FadeIn(keyout, shift=UP * 0.2), run_time=0.4)
            self.play(FadeIn(srv), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.3))
        self.play(FadeOut(VGroup(q, lab_job, bar_job, sl, job_t, lab_lap, bar_lap, lap_t, ans_g, trio, srv)),
                  run_time=0.6)

        # 3 ---------------------------------------------------------------- In M4
        m4 = stamp("M4", S.WHITE, size=28, angle=0.0)
        m4h = sans("what a reviewer sees of this work", 28, S.WHITE)
        top = VGroup(m4, m4h).arrange(RIGHT, buff=0.35).move_to([-1.2, 3.15, 0])
        dd = sans("design.md cites it in three rows", 22, S.GREY).move_to([0, 2.35, 0]).align_to([-6.3, 0, 0], LEFT)
        drows = [serif("SageMaker training jobs + the pipeline", 24),
                 serif("fine-tuned MiniLM: NDCG@5 0.937 vs Bedrock 0.860 · SageMaker + W&B", 24),
                 serif("the graceful fallback", 24)]
        for i, r in enumerate(drows):
            r.move_to([0, 1.8 - i * 0.5, 0]).align_to([-5.8, 0, 0], LEFT)
        ticks = [Dot(radius=0.06, color=OUR_C).next_to(r, LEFT, buff=0.2) for r in drows]
        tests = chip(f"{TESTS_COLLECTED} reranker tests run in CI", OUR_C, size=22, mono_font=False, fill=0.12)
        tests_g = VGroup(tests, evidence_tag("measured"), sans("E11", 20, S.GREY)).arrange(RIGHT, buff=0.25)
        tests_g.move_to([0, 0.05, 0]).align_to([-6.3, 0, 0], LEFT)
        t2 = mini_term("just serve-cross-encoder <folder>")
        t1 = mini_term("just up", width=t2.width)
        terms = VGroup(t1, t2).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        terms.move_to([0, -1.2, 0]).align_to([-6.3, 0, 0], LEFT)
        s1 = chip("rerank_status: not_requested", S.GREY, size=20, fill=0.1).next_to(t1, RIGHT, buff=0.5)
        s2 = chip("rerank_status: used", OK_C, size=20, fill=0.2).next_to(t2, RIGHT, buff=0.5)
        a1 = Arrow(t1.get_right(), s1.get_left(), buff=0.1, color=S.GREY, stroke_width=3, max_tip_length_to_length_ratio=0.2)
        a2 = Arrow(t2.get_right(), s2.get_left(), buff=0.1, color=OK_C, stroke_width=3, max_tip_length_to_length_ratio=0.2)
        bydesign = sans("off by design", 20, S.GREY).next_to(s1, UP, buff=0.08)
        tfq = VGroup(sans("TF asks:", 22, QUESTION_C), serif("Which model is live, and how do you know?", 24),
                     sans("→", 24, S.GREY), mono("/health → run_name", 22, OK_C)).arrange(RIGHT, buff=0.2)
        if tfq.width > 12.6:
            tfq.scale_to_fit_width(12.6)
        tfq.move_to([0, -2.55, 0])
        e12 = chip("the whole M4 submission: E12", S.GREY, size=20, mono_font=False, fill=0.1)
        e12.move_to([6.4 - e12.width / 2, -3.3, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(top, shift=DOWN * 0.2), run_time=0.6)
            self.play(FadeIn(dd), run_time=0.4)
            for anchor, r, tk in zip(["the training jobs", "the fine-tuned model", "and the graceful fallback"],
                                     drows, ticks):
                vo.wait_until(anchor)
                self.play(FadeIn(tk, scale=1.5), FadeIn(r, shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("The reranker's tests")
            self.play(FadeIn(tests_g, shift=UP * 0.15), run_time=0.5)
            vo.wait_until("And if a teaching fellow")
            self.play(FadeIn(t1), run_time=0.4)
            p = Dot(radius=0.09, color=S.GREY).move_to(t1.get_right())
            self.play(FadeIn(p), run_time=0.15)
            self.play(p.animate.move_to(s1.get_left()), GrowArrow(a1), run_time=0.5)
            self.play(FadeOut(p), FadeIn(s1, scale=1.2), FadeIn(bydesign), run_time=0.4)
            vo.wait_until("show them just serve")
            self.play(FadeIn(t2), run_time=0.4)
            p2 = Dot(radius=0.09, color=OK_C).move_to(t2.get_right())
            self.play(FadeIn(p2), run_time=0.15)
            self.play(p2.animate.move_to(s2.get_left()), GrowArrow(a2), run_time=0.5)
            self.play(FadeOut(p2), FadeIn(s2, scale=1.2), run_time=0.4)
            self.play(FadeIn(tfq, shift=UP * 0.15), FadeIn(e12), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.3))
        self.wait(1.5)
        self.play(FadeOut(VGroup(top, dd, *drows, *ticks, tests_g, terms, s1, s2, a1, a2, bydesign, tfq, e12)),
                  run_time=0.6)

        # 4 ---------------------------------------------------------------- test yourself + next episode
        qs = ["Of the 319 billed seconds, how many were learning? What was most of the rest?",
              "What does a cross-encoder do that Titan search cannot?",
              "Name four fields of the CreateTrainingJob body. Which must never hold a key?",
              "Which /opt/ml drawers does SageMaker fill, and which ship to S3?",
              "Two fences: instance types, time cap, owner, worst case for one g4dn job?",
              "Why did wiring-check fail, and why was the rerun almost free?",
              "Is the live model the pipeline-approved one? What does just up do?"]
        th = sans("TEST YOURSELF", 26, QUESTION_C)
        lines = VGroup(*[VGroup(mono(f"{i + 1}.", 22, QUESTION_C), serif(t, 24)).arrange(RIGHT, buff=0.2)
                         for i, t in enumerate(qs)]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        if lines.width > 11.8:
            lines.scale_to_fit_width(11.8)
        inner = VGroup(th, lines).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        bg = RoundedRectangle(width=inner.width + 0.6, height=inner.height + 0.5, corner_radius=0.15,
                              stroke_color=QUESTION_C, stroke_width=2.5).set_fill(S.BG, 0.96)
        card = VGroup(bg, inner)
        inner.move_to(bg)
        card.move_to([0, 0.45, 0])
        ex = sans("answers: exercises.md", 20, S.GREY).next_to(bg, DOWN, buff=0.15).align_to(bg, LEFT)
        nxt = chip("E8 · the image goes to a shelf and a taxi", KITCHEN_C, size=24, mono_font=False, fill=0.15)
        nxt.move_to([0, -3.15, 0])
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeIn(bg), FadeIn(th), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.2) for l in lines], lag_ratio=0.25), FadeIn(ex),
                      run_time=2.0)
            vo.wait_until("Next time")
            self.play(FadeIn(nxt, shift=UP * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.3))
        self.wait(4.0)
        self.play(FadeOut(VGroup(card, ex, nxt)), run_time=0.8)
