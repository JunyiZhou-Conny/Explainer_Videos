"""S13 · Approved is not registered (ApprovedFolder).

0. The GREEN folder reranker/models/approved/goepo9l2z0d6/: the Approve step copies model.tar.gz (83.6 MB) in and
   prints approval.json, whose six keys light as the narration names them (pipeline_steps.py:170-188).
1. Beside it the GREY dashed "SageMaker Model Registry" shelf: a token tries to reach it and bounces off a padlock
   (sagemaker:CreateModelPackage* not granted to the execution role); "not used" stamp. MEASURED: grep finds no
   RegisterModel or ModelStep in pipeline.py.
2. The twist: two GREEN folders; only the launcher job's folder (went live 11-12) feeds the conveyor; the approved
   copy was never deployed. "same validation scores, different folders"; open item (pipeline.md:332-336, :356-358).
3. Quick check q9: GET /health → reranker.run_name (API.md:60-90; cross_encoder_reranker.py:81-84); image tag.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (APPROVED_PREFIX, ARROW_C, ERR_C, JOB, NARRATION, OUR_C, PASS_C, QUESTION_C, STORE_C,
                    answer_card, chip, evidence_tag, milestone_stamp, mono, padlock, quick_check, sans, serif,
                    stamp, text_panel)
from s10_pipeline import hop_strip

SAY = NARRATION["S13"]


def file_glyph(label: str, sub: str | None = None, color: str = STORE_C, h: float = 0.9) -> VGroup:
    w = h * 0.78
    page = Polygon([-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2 - 0.2, 0], [w / 2 - 0.2, h / 2, 0],
                   [-w / 2, h / 2, 0], stroke_color=color, stroke_width=2.5).set_fill(color, 0.3)
    lines = VGroup(*[Line([-w / 2 + 0.12, h / 2 - 0.35 - i * 0.15, 0], [w / 2 - 0.12, h / 2 - 0.35 - i * 0.15, 0],
                          color=color, stroke_width=1.5, stroke_opacity=0.7) for i in range(3)])
    g = VGroup(page, lines)
    lab = mono(label, 20, S.WHITE).next_to(page, DOWN, buff=0.12)
    g.add(lab)
    if sub:
        g.add(sans(sub, 20, S.GREY).next_to(lab, DOWN, buff=0.06))
    g.page = page
    return g


def folder(width: float, height: float, color: str = STORE_C) -> VGroup:
    body = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.06)
    tab = Polygon([0, 0, 0], [1.2, 0, 0], [1.0, 0.22, 0], [0.15, 0.22, 0], stroke_color=color,
                  stroke_width=2.5).set_fill(color, 0.25)
    tab.next_to(body, UP, buff=0).align_to(body, LEFT).shift(RIGHT * 0.25)
    g = VGroup(body, tab)
    g.body = body
    return g


def belt(width: float = 2.4) -> VGroup:
    top = Line([-width / 2, 0.12, 0], [width / 2, 0.12, 0], color=S.GREY, stroke_width=3)
    bot = Line([-width / 2, -0.12, 0], [width / 2, -0.12, 0], color=S.GREY, stroke_width=3)
    rollers = VGroup(*[Circle(radius=0.1, stroke_color=S.GREY, stroke_width=2).move_to([x, 0, 0])
                       for x in np.linspace(-width / 2 + 0.15, width / 2 - 0.15, 5)])
    return VGroup(top, bot, rollers)


class ApprovedFolder(VoiceScene):
    def construct(self):
        trk = hop_strip(5)

        # 0 ---------------------------------------------------------------- the approved folder and its receipt
        q = serif("What does “approved” actually mean here?", 32, S.WHITE).move_to([0, 2.6, 0])
        fold = folder(12.4, 4.5).move_to([0, -0.75, 0])
        f_lab = mono(APPROVED_PREFIX, 22, STORE_C).move_to(fold.body.get_top() + DOWN * 0.38)
        f_lab.align_to(fold.body, LEFT).shift(RIGHT * 0.35)
        model = file_glyph("model.tar.gz", "83.6 MB", h=1.2).move_to([-4.45, -0.85, 0])
        copied = sans("a copy of Train's output", 20, S.GREY).next_to(model, UP, buff=0.25)
        json_lines = ['{',
                      '  "approved_at": "…",',
                      '  "pipeline_execution_id": "goepo9l2z0d6",',
                      '  "source_model_uri": "s3://…/model.tar.gz",',
                      '  "model_sha256": "…",',
                      '  "rule": "beat both baselines …",',
                      '  "evaluation": { … }',
                      '}']
        card = text_panel(json_lines, size=20, border=STORE_C)
        card_h = mono("approval.json", 20, STORE_C)
        card.move_to([2.05, -1.4, 0])
        card_h.next_to(card, UP, buff=0.08).align_to(card, LEFT)
        word = {1: "when", 2: "which execution", 3: "which model", 4: "which model", 5: "which rule",
                6: "which scores"}
        hl = {}
        for i in word:
            r = card.rows[i]
            hl[i] = SurroundingRectangle(r, color=QUESTION_C, buff=0.04, stroke_width=2)
        code_tag = evidence_tag("code", "pipeline_steps.py · approve()").move_to([0, -3.4, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), FadeIn(q), run_time=0.7)
            vo.wait_until("Ours is simpler")
            self.play(FadeIn(fold), FadeIn(f_lab), run_time=0.6)
            vo.wait_until("a copy of the model")
            model.shift(UP * 3.2 + LEFT * 1.0).set_opacity(0)
            self.play(model.animate.shift(DOWN * 3.2 + RIGHT * 1.0).set_opacity(1), run_time=0.8)
            self.play(FadeIn(copied), run_time=0.3)
            vo.wait_until("and a receipt")
            self.play(FadeIn(card.bg), FadeIn(card_h), FadeIn(code_tag), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in card.rows], lag_ratio=0.12), run_time=1.0)
            prev = None
            for i, phrase in ((1, "saying when"), (2, "which execution"), (3, "which model"),
                              (5, "which rule"), (6, "which scores")):
                vo.wait_until(phrase)
                anims = [Create(hl[i])]
                if i == 3:
                    anims.append(Create(hl[4]))
                if prev:
                    anims.append(FadeOut(VGroup(*prev)))
                self.play(*anims, run_time=0.35)
                prev = [hl[i], hl[4]] if i == 3 else [hl[i]]
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(q, fold, f_lab, model, copied, card, card_h, code_tag, *prev)), run_time=0.5)

        # 1 ---------------------------------------------------------------- the registry we do not use
        small = folder(5.4, 3.3).move_to([-3.45, -0.3, 0])
        s_lab = mono("approved/goepo9l2z0d6/", 22, STORE_C).move_to(small.body.get_top() + DOWN * 0.4)
        files = VGroup(chip("model.tar.gz · 83.6 MB", STORE_C, size=20, fill=0.2),
                       chip("approval.json", STORE_C, size=20, fill=0.2)).arrange(DOWN, buff=0.3)
        files.move_to(small.body.get_center() + DOWN * 0.35)
        reg = RoundedRectangle(width=6.2, height=3.6, corner_radius=0.14, stroke_color=S.GREY, stroke_width=2)
        reg = DashedVMobject(reg, num_dashes=64).move_to([3.25, -0.15, 0])
        reg_t = sans("SageMaker Model Registry", 26, S.GREY).move_to([3.3, 1.25, 0])
        slots = VGroup(*[VGroup(Rectangle(width=0.5, height=0.32, stroke_color=S.GREY_DARK, stroke_width=1.5),
                                serif(t, 22, S.GREY)).arrange(RIGHT, buff=0.2)
                         for t in ("versions", "approval status", "lineage")]).arrange(DOWN, buff=0.18,
                                                                                         aligned_edge=LEFT)
        slots.move_to([2.4, 0.15, 0])
        lock = padlock(None, scale=1.3).move_to([5.1, 0.25, 0])
        need = VGroup(VGroup(sans("needs", 22, S.WHITE), mono("sagemaker:CreateModelPackage*", 20, S.WHITE))
                      .arrange(RIGHT, buff=0.15),
                      serif("the execution role doesn't have it", 22, S.GREY)).arrange(DOWN, buff=0.08)
        need.move_to([3.3, -1.25, 0])
        not_used = stamp("not used", S.GREY, size=26).move_to([3.25, -2.45, 0]).set_z_index(5)
        grep = evidence_tag("measured", "grep: no RegisterModel, no ModelStep").move_to([0, -3.25, 0])
        tok = Dot(radius=0.13, color=STORE_C).set_z_index(6)
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(small), FadeIn(s_lab), FadeIn(files), run_time=0.5)
            self.play(Create(reg), FadeIn(reg_t), FadeIn(slots), run_time=0.7)
            vo.wait_until("but we do not use it")
            self.play(FadeIn(not_used, scale=1.4), FadeIn(grep), run_time=0.4)
            vo.wait_until("our execution role")
            self.play(FadeIn(lock), FadeIn(need), run_time=0.4)
            tok.move_to(small.body.get_right() + LEFT * 0.2)
            self.play(FadeIn(tok), run_time=0.15)
            self.play(tok.animate.move_to(reg.get_left() + RIGHT * 0.05), run_time=0.45)
            self.play(tok.animate.move_to(small.body.get_right() + LEFT * 0.2).set_color(ERR_C),
                      Indicate(lock, color=ERR_C), run_time=0.5)
            self.play(FadeOut(tok), run_time=0.15)
            self.wait(max(0.1, vo.remaining() - 0.3))
        self.play(FadeOut(VGroup(small, s_lab, files, reg, reg_t, slots, lock, need, not_used, grep)), run_time=0.5)

        # 2 ---------------------------------------------------------------- the twist: two folders
        fa = folder(9.4, 1.75).move_to([-1.6, 1.45, 0])
        fa_l = VGroup(mono("reranker/models/", 20, STORE_C), mono(f"{JOB}/model/", 20, STORE_C))
        fa_l.arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(fa.body).align_to(fa.body, LEFT).shift(
            RIGHT * 0.3 + UP * 0.3)
        fa_s = serif("the launcher job's model · went live 11-12", 22, S.WHITE).next_to(fa_l, DOWN, buff=0.12)
        fa_s.align_to(fa_l, LEFT)
        fb = folder(9.4, 1.75).move_to([-1.6, -0.95, 0])
        fb_l = mono(APPROVED_PREFIX, 20, STORE_C).move_to(fb.body).align_to(fb.body, LEFT).shift(
            RIGHT * 0.3 + UP * 0.3)
        fb_s = serif("the pipeline's approved copy", 22, S.WHITE).next_to(fb_l, DOWN, buff=0.15).align_to(fb_l, LEFT)
        score_a = chip("val NDCG@5 0.9372", OUR_C, size=20, fill=0.15)
        score_a.move_to(fa.body.get_corner(UR) + LEFT * (score_a.width / 2 + 0.2) + DOWN * 0.35)
        score_b = chip("val NDCG@5 0.9372", OUR_C, size=20, fill=0.15)
        score_b.move_to(fb.body.get_corner(DR) + LEFT * (score_b.width / 2 + 0.2) + UP * 0.35)
        conv = belt(1.9).move_to([5.3, 1.45, 0])
        conv_l = sans("to retrieve's image", 20, S.GREY).next_to(conv, DOWN, buff=0.15)
        conv_n = sans("(next scene)", 20, S.GREY).next_to(conv_l, DOWN, buff=0.04)
        arr = Arrow(fa.body.get_right(), conv.get_left(), buff=0.1, color=ARROW_C, stroke_width=4)
        obj1 = chip("objective 1 · graded job", PASS_C, size=20, fill=0.1)
        obj1.next_to(fa, UP, buff=0.08).align_to(fa.body, RIGHT)
        never = stamp("never deployed", S.GREY, size=22, angle=0.08).move_to([4.85, -0.95, 0])
        note = serif("same validation scores, different folders", 28, S.WHITE).move_to([0, -2.3, 0])
        m3 = milestone_stamp("enough for M3", size=20).move_to([-4.6, -3.15, 0])
        nxt = VGroup(chip("open item", QUESTION_C, size=20, fill=0.15),
                     sans("next: deploy only from the latest approval.json", 22, QUESTION_C)).arrange(RIGHT, buff=0.2)
        nxt.move_to([1.6, -3.15, 0])
        tok = Dot(radius=0.12, color=STORE_C).set_z_index(6)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(fa), FadeIn(fa_l), FadeIn(fb), FadeIn(fb_l), run_time=0.7)
            vo.wait_until("The model that went live")
            self.play(FadeIn(conv), FadeIn(conv_l), FadeIn(conv_n), run_time=0.4)
            vo.wait_until("It came from")
            self.play(FadeIn(fa_s), FadeIn(obj1), GrowArrow(arr), run_time=0.7)
            tok.move_to(fa.body.get_right())
            self.play(FadeIn(tok), run_time=0.15)
            self.play(tok.animate.move_to(conv.get_center()), run_time=0.6)
            self.play(tok.animate.move_to(conv.get_right()), FadeOut(tok), run_time=0.5)
            vo.wait_until("The pipeline's approved copy")
            self.play(FadeIn(fb_s), run_time=0.3)
            self.play(FadeIn(score_a), FadeIn(score_b), run_time=0.5)
            self.play(FadeIn(note, shift=UP * 0.15), run_time=0.5)
            vo.wait_until("and nobody deployed it")
            self.play(FadeIn(never, scale=1.4), fb.animate.set_stroke(opacity=0.4).set_fill(opacity=0.02), VGroup(fb_l, fb_s).animate.set_opacity(0.45), run_time=0.5)
            vo.wait_until("That is honest")
            self.play(FadeIn(m3), run_time=0.4)
            vo.wait_until("The next step")
            self.play(FadeIn(nxt, shift=RIGHT * 0.2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(fa, fa_l, fa_s, fb, fb_l, fb_s, score_a, score_b, conv, conv_l, conv_n, arr, obj1,
                                 never, note, m3, nxt)), run_time=0.5)

        # 3 ---------------------------------------------------------------- quick check q9
        qc = quick_check("How would you prove which model\na running retrieve serves?", width=7.2, size=26)
        qc.move_to([0, 1.9, 0])
        box = RoundedRectangle(width=2.6, height=1.3, corner_radius=0.14, stroke_color=OUR_C,
                               stroke_width=2.5).set_fill(OUR_C, 0.1).move_to([-4.9, -0.7, 0])
        box_l = VGroup(sans("CONTAINER", 20, OUR_C), mono("retrieve", 24, S.WHITE)).arrange(DOWN, buff=0.1)
        box_l.move_to(box)
        call = mono("GET /health", 22, ARROW_C).move_to([-4.9, 0.4, 0])
        reply = text_panel(['{"ok": true,',
                            ' "rerank_mode": "cross_encoder",',
                            ' "reranker": {"loaded": true,',
                            f'   "run_name": "{JOB}", …}}}}'], size=20)
        reply.move_to([1.75, -0.7, 0])
        run_hl = SurroundingRectangle(reply.rows[3], color=QUESTION_C, buff=0.05, stroke_width=2)
        r_arr = Arrow(box.get_right(), reply.get_left(), buff=0.1, color=ARROW_C, stroke_width=3)
        illus = evidence_tag("illustration", "shape from API.md").move_to([1.75, 0.55, 0])
        tagline = mono(f"image tag: {JOB}-<commit>", 20, S.WHITE).move_to([1.2, -2.0, 0])
        ans = answer_card("/health reports the reranker's run_name, read from careonex_reranker.json;\n"
                          "the image tag names it too.", width=11.5, size=24)
        ans.move_to([0, -2.95, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(qc, shift=UP * 0.2), run_time=0.5)
            vo.wait_until("Ask its health endpoint")
            self.play(FadeIn(box), FadeIn(box_l), FadeIn(call), run_time=0.4)
            self.play(GrowArrow(r_arr), FadeIn(reply, shift=RIGHT * 0.2), FadeIn(illus), run_time=0.7)
            vo.wait_until("It reports")
            self.play(Create(run_hl), run_time=0.4)
            vo.wait_until("and the image tag")
            self.play(FadeIn(tagline, shift=UP * 0.1), FadeIn(ans), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
