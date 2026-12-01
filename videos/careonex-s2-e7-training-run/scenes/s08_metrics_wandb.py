"""S08 · A print becomes a graph; a key that never travels (PrintToGraph + WandbDetour).

0. PrintToGraph: log lines meet the lit one of 14 funnels (METRIC val_ndcg5=([-+0-9.eE]+)); the capture drops onto an
   ORANGE CloudWatch chart, three epochs draw 0.923 → 0.935 → 0.937; other lines fall away (metrics.py:103-118).
1. The W&B key tries to enter the job through the Environment board: refused (SAGEMAKER_SETUP.md:93-94;
   launch.py:349-360). PONDER P2.
2. Offline run → output/data → output.tar.gz → S3 → laptop (key lives here) → wandb sync → W&B (jobs.py:166-183).
3. The leak: Job 1's run config held the bucket name (account id); commit aa55e98 switched it off; Job 2 is graded
   (training-run.md:56-65, :96-101; wandb_setup.py:87-104).
4. Quick check q5. 5. Part 1 ends: model in S3, one clean run, the parked question.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (ACCOUNT, ARROW_C, ERR_C, GUESS_C, KITCHEN_C, NARRATION, OK_C, OUR_C, PASS_C, QUESTION_C,
                    STORE_C, TRACK, answer_card, chip, cloud, course_tag, evidence_tag, inferred, label_mark,
                    laptop, machine, mono, padlock, quick_check, sans, serif, stamp, sticky, text_panel)

SAY = NARRATION["S08"]
WANDB_C = S.WHITE


def hop_strip(active: int) -> VGroup:
    dots = VGroup(*[Circle(radius=0.1 if i == active else 0.075, stroke_width=2,
                           stroke_color=ARROW_C if i == active else S.GREY).set_fill(
        ARROW_C if i == active else S.GREY, 1 if i <= active else 0) for i in range(len(TRACK))])
    dots.arrange(RIGHT, buff=0.3)
    links = VGroup(*[Line(a.get_right(), b.get_left(), color=S.GREY_DARK, stroke_width=2)
                     for a, b in zip(dots, dots[1:])])
    lab = sans(f"hop {active + 1} of {len(TRACK)} · {TRACK[active]}", 22, ARROW_C)
    return VGroup(VGroup(links, dots), lab).arrange(RIGHT, buff=0.35).move_to([0, 3.35, 0])


def funnel(top_w: float = 2.2, bot_w: float = 0.36, h: float = 1.2, color: str = ARROW_C,
           stroke: float = 3) -> VGroup:
    cone = Polygon([-top_w / 2, h / 2, 0], [top_w / 2, h / 2, 0], [bot_w / 2, -h / 2, 0], [-bot_w / 2, -h / 2, 0],
                   stroke_color=color, stroke_width=stroke).set_fill(color, 0.12)
    spout = Rectangle(width=bot_w, height=h * 0.3, stroke_color=color, stroke_width=stroke).set_fill(color, 0.12)
    spout.next_to(cone, DOWN, buff=0)
    g = VGroup(cone, spout)
    g.cone, g.spout = cone, spout
    return g


def notebook(label: str | None = None, color: str = S.GREY, size: float = 20) -> VGroup:
    page = RoundedRectangle(width=0.5, height=0.62, corner_radius=0.05, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.2)
    rings = VGroup(*[Dot(radius=0.035, color=color) for _ in range(3)]).arrange(DOWN, buff=0.12)
    rings.move_to(page.get_left() + RIGHT * 0.08)
    g = VGroup(page, rings)
    if label:
        g.add(mono(label, size, color).next_to(page, DOWN, buff=0.08))
    return g


class PrintToGraph(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- a print becomes a graph
        log_lines = ["versions {…} cuda=True", "truncation 512 tokens", "METRIC val_ndcg5=0.923000",
                     "epoch 2 · 164 steps", "METRIC val_ndcg5=0.935000", "METRIC val_ndcg5=0.937200"]
        values = [0.923, 0.935, 0.9372]
        log = text_panel(log_lines, size=20, color=S.GREY).move_to([0, -0.35, 0]).align_to(np.array([-6.45, 0, 0]), LEFT)
        log_h = sans("the job's log", 22, S.GREY).next_to(log, UP, buff=0.15)
        fx = -0.4
        big = funnel().move_to([fx, 0.25, 0])
        rgx = mono("METRIC val_ndcg5=([-+0-9.eE]+)", 20, ARROW_C).next_to(big, UP, buff=0.15)
        wall = VGroup(*[funnel(0.26, 0.06, 0.24, S.GREY, 1.5) for _ in range(14)]).arrange(RIGHT, buff=0.08)
        wall.move_to([fx, 2.55, 0])
        wall_l = sans("14 patterns in the order", 20, S.GREY).next_to(wall, UP, buff=0.1)
        lit = wall[5]
        # chart
        cx0, cx1, cy0, cy1 = 3.0, 6.45, -1.35, 1.55
        ax = VGroup(Line([cx0, cy0, 0], [cx1, cy0, 0], color=KITCHEN_C, stroke_width=2.5),
                    Line([cx0, cy0, 0], [cx0, cy1, 0], color=KITCHEN_C, stroke_width=2.5))
        chart_t = sans("CloudWatch · val_ndcg5", 22, KITCHEN_C).next_to(ax, UP, buff=0.2).align_to(ax, LEFT)

        def pt(i: int, v: float):
            return np.array([cx0 + 0.5 + i * 1.15, cy0 + 0.25 + (v - 0.92) / 0.02 * (cy1 - cy0 - 0.5), 0])

        ylabs = VGroup(*[mono(f"{v:.2f}", 20, S.GREY).next_to([cx0, pt(0, v)[1], 0], LEFT, buff=0.1)
                         for v in (0.92, 0.93, 0.94)])
        xlabs = VGroup(*[mono(f"ep {i + 1}", 20, S.GREY).move_to([pt(i, 0.92)[0], cy0 - 0.3, 0]) for i in range(3)])
        cap1 = mono("namespace /aws/sagemaker/TrainingJobs · dimension TrainingJobName", 20, S.GREY)
        cap1.move_to([0, -2.85, 0])
        cap2 = sans("in E10, retrieve prints JSON and CloudWatch does the same trick (EMF)", 20, S.GREY)
        cap2.move_to([0, -3.3, 0])
        no_sdk = serif("no SDK call · no permission · just a printed line", 24, PASS_C).move_to([0.4, -2.25, 0])
        src = evidence_tag("code", "metrics.py:103-118").move_to([5.0, 3.3, 0])
        src.align_to(np.array([6.4, 0, 0]), RIGHT)
        dots, segs = [], []
        with self.voiceover(SAY[0]) as vo:
            vo.wait_until("Our script simply prints")
            self.play(FadeIn(log.bg), FadeIn(log_h), LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in log.rows],
                                                                  lag_ratio=0.15), run_time=1.2)
            self.play(Indicate(log.rows[2], color=S.WHITE, scale_factor=1.05), run_time=0.6)
            vo.wait_until("Remember the fourteen patterns")
            self.play(FadeIn(wall_l), LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in wall], lag_ratio=0.06),
                      run_time=1.0)
            self.play(lit.animate.set_color(ARROW_C), run_time=0.3)
            vo.wait_until("SageMaker runs each pattern")
            self.play(TransformFromCopy(lit, big), FadeIn(rgx), FadeIn(src), run_time=0.8)
            # noise line falls away
            for k, row in enumerate(log.rows):
                c = row.copy().set_color(S.WHITE)
                if k == 2:
                    vo.wait_until("catches the number")
                if k == 4:
                    pass
                match = "METRIC" in log_lines[k]
                if k == 1 or k == 3:
                    continue
                self.play(c.animate.move_to(big.cone.get_top() + DOWN * 0.15), run_time=0.5)
                if not match:
                    self.play(c.animate.shift(DOWN * 1.8 + LEFT * 0.4).set_opacity(0), run_time=0.5)
                    self.remove(c)
                    continue
                i = len(dots)
                val = mono(log_lines[k].split("=")[1], 20, S.WHITE)
                val.move_to(big.spout.get_bottom() + DOWN * 0.25)
                self.play(FadeOut(c, scale=0.3, target_position=big.spout.get_center()), FadeIn(val, shift=DOWN * 0.2),
                          run_time=0.4)
                if i == 0:
                    vo.wait_until("and plots it in CloudWatch")
                    self.play(Create(ax), FadeIn(chart_t), FadeIn(ylabs), FadeIn(xlabs), run_time=0.6)
                d = Dot(pt(i, values[i]), radius=0.08, color=KITCHEN_C)
                self.play(val.animate.move_to(d), run_time=0.6)
                anims = [FadeOut(val), FadeIn(d, scale=1.5)]
                if dots:
                    seg = Line(dots[-1].get_center(), d.get_center(), color=KITCHEN_C, stroke_width=3)
                    segs.append(seg)
                    anims.append(Create(seg))
                self.play(*anims, run_time=0.4)
                dots.append(d)
            vlabs = VGroup(*[mono(f"{v:.3f}", 20, S.WHITE).next_to(d, UP, buff=0.12) for d, v in
                             zip(dots, values)])
            self.play(FadeIn(vlabs), FadeIn(cap1), run_time=0.5)
            vo.wait_until("No SDK call")
            self.play(FadeIn(no_sdk, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Episode ten")
            self.play(FadeIn(cap2), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 1 ---------------------------------------------------------------- the key must not go in
        job = machine("training job", width=4.0, height=3.5, gpu=False).move_to([-3.4, -0.2, 0])
        board_h = mono("Environment", 22, QUESTION_C)
        st1 = sticky("WANDB_MODE", "offline")
        st2 = sticky("WANDB_PROJECT", "careonex-reranker")
        slot = DashedVMobject(RoundedRectangle(width=1.5, height=0.62, corner_radius=0.06, stroke_color=S.GREY,
                                               stroke_width=2), num_dashes=24)
        board = VGroup(board_h, st1, st2, slot).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(job.frame)
        wb = cloud("Weights & Biases", width=3.2, color=WANDB_C).move_to([4.4, 1.5, 0])
        not_aws = chip("not AWS", S.GREY, size=20, mono_font=False, fill=0.1).next_to(wb, DOWN, buff=0.15)
        key = padlock("W&B key").move_to([1.6, -0.5, 0])
        desc = serif("DescribeTrainingJob prints this board", 24, ERR_C).next_to(job.frame, DOWN, buff=0.25)
        src1 = evidence_tag("code", "SAGEMAKER_SETUP.md:93-94 · launch.py:349-360").move_to([0, -3.15, 0])
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(job), FadeIn(board), run_time=0.7)
            vo.wait_until("We also wanted")
            self.play(FadeIn(wb), FadeIn(not_aws), run_time=0.7)
            vo.wait_until("and that needs a key")
            self.play(FadeIn(key, scale=1.2), run_time=0.5)
            vo.wait_until("But we never put the key")
            self.play(key.animate.move_to(slot.get_center() + RIGHT * 0.1 + DOWN * 0.05), run_time=0.9)
            x = label_mark(False, 0.5).move_to(slot)
            self.play(FadeIn(x, scale=1.4), slot.animate.set_color(ERR_C), run_time=0.4)
            self.play(key.animate.move_to([1.6, -0.5, 0]), run_time=0.6)
            vo.wait_until("because anyone who can describe")
            self.play(FadeIn(desc, shift=UP * 0.1), FadeIn(src1), run_time=0.6)
            vo.wait_until("So the job must not hold the key")
            arrow = DashedLine(job.frame.get_right(), wb.get_left() + DOWN * 0.2, color=S.GREY, dash_length=0.12)
            qm = sans("?", 40, QUESTION_C).move_to(arrow.get_center() + UP * 0.4)
            self.play(Create(arrow), run_time=0.8)
            vo.wait_until("How?")
            self.play(FadeIn(qm, scale=1.5), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
        card_p = pause_and_ponder(self, "The job must not hold the W&B key,\nyet the run appears on W&B. How?",
                                  seconds=8)

        # 2 ---------------------------------------------------------------- the detour
        ny = 0.7
        n_job = machine("training job", width=2.5, height=1.7, gpu=False).move_to([-5.0, ny, 0])
        drawer_t = mono("output/data/", 20, S.WHITE).move_to(n_job.frame).shift(UP * 0.45)
        nb = notebook().move_to(n_job.frame).shift(DOWN * 0.25)
        n_s3 = VGroup(RoundedRectangle(width=1.9, height=1.5, corner_radius=0.15, stroke_color=STORE_C,
                                       stroke_width=3).set_fill(STORE_C, 0.08), sans("S3", 26, STORE_C))
        n_s3[1].move_to(n_s3[0]).shift(UP * 0.4)
        n_s3.move_to([-1.75, ny, 0])
        n_lap = laptop(width=2.4, height=1.5, label="a laptop").move_to([1.45, ny + 0.1, 0])
        n_lap.label.scale(20 / 18)
        lap_key = padlock(None, scale=0.9).move_to(n_lap.screen).shift(UP * 0.3 + LEFT * 0.6)
        lap_cmd = mono("wandb login", 20, WANDB_C).move_to(n_lap.screen).shift(DOWN * 0.3)
        n_wb = cloud("W&B", width=2.2, color=WANDB_C).move_to([5.3, ny, 0])
        a1 = Arrow(n_job.frame.get_right(), n_s3[0].get_left(), buff=0.08, color=ARROW_C, stroke_width=3)
        a2 = Arrow(n_s3[0].get_right(), n_lap.screen.get_left(), buff=0.08, color=ARROW_C, stroke_width=3)
        a3 = Arrow(n_lap.screen.get_right(), n_wb.get_left(), buff=0.08, color=ARROW_C, stroke_width=3)
        l1 = mono("in output.tar.gz", 20, STORE_C).next_to(n_s3, DOWN, buff=0.12)
        l2 = mono("fetch", 20, S.WHITE).next_to(a2, UP, buff=0.12)
        l3 = mono("wandb sync", 20, WANDB_C).next_to(a3, UP, buff=0.12)
        head = VGroup(sans("W&B in offline mode:", 24, S.WHITE), mono("WANDB_MODE=offline", 22, QUESTION_C))
        head.arrange(RIGHT, buff=0.25).move_to([-3.0, 2.7, 0]).align_to(np.array([-6.3, 0, 0]), LEFT)
        key_stays = serif("the key never leaves the laptop", 24, PASS_C).next_to(n_lap, DOWN, buff=0.2)
        badge = chip("W&B run id = job name · group marco1 · project careonex-reranker", S.GREY, size=20,
                     fill=0.08).move_to([0, -3.15, 0])
        optb_box = RoundedRectangle(width=6.0, height=0.95, corner_radius=0.12, stroke_color=GUESS_C,
                                    stroke_width=2).move_to([-2.9, -1.75, 0])
        optb = VGroup(sans("option B: Secrets Manager, read at runtime", 20, GUESS_C),
                      sans("not used for the graded run", 20, GUESS_C)).arrange(DOWN, buff=0.06).move_to(optb_box)
        optb_path = DashedLine(n_job.frame.get_bottom(), [optb_box.get_left()[0] + 0.6, optb_box.get_top()[1], 0],
                               color=GUESS_C, dash_length=0.08)
        optb_tag = inferred().next_to(optb_box, RIGHT, buff=0.2)
        c1 = VGroup(course_tag("AC215 L13 23:37"), serif("“What the job prints, what W&B can show”", 20, S.GREY))
        c1.arrange(DOWN, buff=0.06, aligned_edge=RIGHT).move_to([3.0, 2.95, 0]).align_to(np.array([6.4, 0, 0]), RIGHT)
        c2 = VGroup(course_tag("AC215 L13 18:41"), serif("“One command, and a key inside it”", 20, ERR_C))
        c2.arrange(DOWN, buff=0.06, aligned_edge=RIGHT).move_to([3.0, 2.95, 0]).align_to(np.array([6.4, 0, 0]), RIGHT)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(card_p), run_time=0.4)
            self.play(FadeIn(head), FadeIn(n_job), FadeIn(c1), run_time=0.6)
            vo.wait_until("It writes the run as files")
            self.play(FadeIn(drawer_t), FadeIn(nb, scale=0.6), run_time=0.6)
            vo.wait_until("which travels to S3")
            self.play(FadeIn(n_s3), GrowArrow(a1), FadeIn(l1), run_time=0.6)
            self.play(nb.animate.move_to(n_s3[0].get_center() + DOWN * 0.25), run_time=0.9)
            vo.wait_until("Later, a laptop")
            self.play(FadeIn(n_lap), FadeIn(lap_key), FadeIn(lap_cmd), run_time=0.6)
            vo.wait_until("fetches those files")
            self.play(GrowArrow(a2), FadeIn(l2), run_time=0.4)
            self.play(nb.animate.move_to(n_lap.screen.get_center() + RIGHT * 0.65 + UP * 0.25), run_time=0.8)
            vo.wait_until("and runs W and B sync")
            self.play(FadeIn(n_wb), GrowArrow(a3), FadeIn(l3), run_time=0.5)
            self.play(nb.animate.move_to(n_wb.get_center() + UP * 0.25), run_time=0.9)
            vo.wait_until("The key never leaves")
            self.play(FadeIn(key_stays), Indicate(lap_key, color=PASS_C, scale_factor=1.3), FadeIn(badge), run_time=0.7)
            self.play(Create(optb_path), FadeIn(optb_box), FadeIn(optb), FadeIn(optb_tag), run_time=0.7)
            vo.wait_until("The course passed its key")
            self.play(FadeOut(c1), FadeIn(c2), run_time=0.5)
            vo.wait_until("and we deliberately did not")
            self.play(Indicate(key_stays, color=PASS_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 3 ---------------------------------------------------------------- the leak
        ty = 2.55
        line = Line([-6.0, ty, 0], [6.0, ty, 0], color=S.GREY, stroke_width=2)
        marks = [(-4.8, "11-11 23:32", "Job 1", ERR_C), (-1.6, "23:47 · aa55e98", "the fix", OK_C),
                 (1.6, "11-12 00:09", "Job 2", OUR_C), (4.8, "11-12", "wandb sync", WANDB_C)]
        tmarks = VGroup()
        for x, a, b, col in marks:
            d = Dot([x, ty, 0], radius=0.09, color=col)
            t = VGroup(mono(a, 20, col), sans(b, 20, S.WHITE)).arrange(DOWN, buff=0.05).next_to(d, DOWN, buff=0.12)
            tmarks.add(VGroup(d, t))
        nb_panel = text_panel(["Job 1 · wandb/offline-run-… · config", "  epochs: 3",
                               "  learning_rate: 2e-05", "  sagemaker_submit_directory:",
                               f"    s3://ac215-program-kb-{ACCOUNT}/…"], size=20, colors={0: S.GREY})
        nb_panel.move_to([-2.2, 0.15, 0])
        tail = nb_panel.rows[4][-19:-2]
        acct = sans("account id", 22, ERR_C).next_to(tail, DOWN, buff=0.18)
        never = stamp("never uploaded", ERR_C, size=24, angle=0.12).move_to([3.7, 0.4, 0])
        fix = text_panel(['os.environ["WANDB_SAGEMAKER_DISABLE"] = "true"',
                          'settings=wandb.Settings(sagemaker_disable=True)'], size=20, color=OK_C)
        fix.move_to([-2.2, -2.05, 0])
        job2 = VGroup(notebook(color=OUR_C), VGroup(sans("Job 2 · same data hashes", 22, OUR_C),
                                                    VGroup(label_mark(True), sans("clean config", 22, PASS_C))
                                                    .arrange(RIGHT, buff=0.12)).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT))
        job2.arrange(RIGHT, buff=0.25).move_to([3.9, -2.05, 0])
        src3 = evidence_tag("code", "wandb_setup.py:87-104").move_to([0, -3.3, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(Create(line), FadeIn(tmarks[0]), run_time=0.6)
            vo.wait_until("Job one finished fine")
            self.play(FadeIn(nb_panel.bg), FadeIn(nb_panel.rows[0]), run_time=0.4)
            vo.wait_until("copied every hyperparameter")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in nb_panel.rows[1:]], lag_ratio=0.25),
                      run_time=1.2)
            vo.wait_until("One of them was the S3 path")
            self.play(nb_panel.rows[3].animate.set_color(ERR_C), nb_panel.rows[4].animate.set_color(ERR_C),
                      run_time=0.5)
            vo.wait_until("and the bucket's name")
            self.play(Circumscribe(tail, color=ERR_C), FadeIn(acct), run_time=1.0)
            vo.wait_until("That run was never uploaded")
            self.play(FadeIn(never, scale=1.4), run_time=0.5)
            vo.wait_until("The same night")
            self.play(FadeIn(tmarks[1]), FadeIn(fix), FadeIn(src3), run_time=0.7)
            self.play(Indicate(fix.rows, color=OK_C, scale_factor=1.03), run_time=0.6)
            vo.wait_until("and Job two")
            self.play(FadeIn(tmarks[2]), FadeIn(job2, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("is the graded run")
            self.play(FadeIn(tmarks[3]), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 4 ---------------------------------------------------------------- quick check q5
        q = quick_check("Job 1 had no key in it.\nHow did the account id still reach W&B?", width=8.5, size=30)
        q.move_to([0, 1.5, 0])
        a = answer_card("Through the bucket name inside a hyperparameter,\nwhich W&B's SageMaker integration copied.",
                        width=9.5, size=28).move_to([0, -0.8, 0])
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("Through the bucket name")
            self.play(FadeIn(a, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(q, a)), run_time=0.5)

        # 5 ---------------------------------------------------------------- Part 1 ends
        trk = hop_strip(4)
        shelf = RoundedRectangle(width=4.4, height=2.2, corner_radius=0.15, stroke_color=STORE_C,
                                 stroke_width=3).set_fill(STORE_C, 0.06).move_to([-3.2, 1.0, 0])
        shelf_l = sans("S3", 24, STORE_C).next_to(shelf, UP, buff=0.1).align_to(shelf, LEFT)
        tars = VGroup(chip("model.tar.gz", STORE_C, size=22, fill=0.25), chip("output.tar.gz", STORE_C, size=22,
                                                                              fill=0.25)).arrange(DOWN, buff=0.25)
        tars.move_to(shelf)
        wb2 = cloud("W&B", width=3.4, color=WANDB_C).move_to([3.2, 1.0, 0])
        run1 = VGroup(label_mark(True), sans("one clean run", 22, PASS_C)).arrange(RIGHT, buff=0.12)
        run1.next_to(wb2, DOWN, buff=0.15)
        pq_head = sans("PARKED QUESTIONS", 20, QUESTION_C)
        pq1 = serif("A model in S3 answers nobody.", 26, S.WHITE)
        pq2 = serif("Who stopped this job from renting a much bigger machine,", 26, S.WHITE)
        pq3 = serif("for much longer, by mistake?", 26, S.WHITE)
        pq_in = VGroup(pq_head, pq1, pq2, pq3).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        pq_bg = RoundedRectangle(width=pq_in.width + 0.5, height=pq_in.height + 0.4, corner_radius=0.12,
                                 stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
        pq_in.move_to(pq_bg)
        pq = VGroup(pq_bg, pq_in).move_to([0, -1.85, 0])
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeIn(trk), FadeIn(shelf), FadeIn(shelf_l), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in tars], lag_ratio=0.3), run_time=0.7)
            vo.wait_until("and one clean run")
            self.play(FadeIn(wb2), FadeIn(run1), run_time=0.7)
            vo.wait_until("But a model in S3")
            self.play(FadeIn(pq_bg), FadeIn(pq_head), FadeIn(pq1), run_time=0.6)
            self.play(Indicate(tars[0], color=QUESTION_C), run_time=0.7)
            vo.wait_until("And who stopped")
            self.play(FadeIn(pq2), FadeIn(pq3), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
