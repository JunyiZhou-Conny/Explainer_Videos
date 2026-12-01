"""S11 · The gate said no (GateScoreboard).

0. Executions of 11-11; row wiring-check: bars on an NDCG@5 axis 0.85 → 0.95 (fine-tuned BLUE 0.8832, Bedrock's
   order ORANGE 0.8601, untrained MiniLM GREY 0.8848); the zoom on the 0.0016 gap with the one-question ruler
   (0.37 / 38 ≈ 0.0097, MEASURED arithmetic); the rules light ✓ ✗ ✓ (TEAM NOTES pipeline.md:255-276).
1. Ponder P4 (8 s).
2. The gate drops RED; the FailStep message (rounded to 4 decimals); the reveal: a deliberately starved 50-row,
   1-epoch CPU wiring test, so the refusal proves the gate works.
3. Row full-gpu: the bars grow to 0.9372 / 0.8601 / 0.9062, Hit@1 1.0000 / 0.8947; ✓ ✓ ✓; the gate opens WHITE;
   approval.json slides into reranker/models/approved/goepo9l2z0d6/; two roads (launcher's graded job, pipeline), one
   model quality (pipeline.md:278-293).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (APPROVED_PREFIX, ARROW_C, BASE_BEDROCK_C, BASE_UNTRAINED_C, ERR_C, EXECUTIONS, FINETUNED_C,
                    MONEY_C, NARRATION, OUR_C, PASS_C, QUESTION_C, STORE_C, TRACK, chip, evidence_tag, label_mark,
                    mono, pause_and_ponder, sans, serif, stamp, text_panel)

SAY = NARRATION["S11"]

AX0, AX1, V0, V1 = -2.4, 3.4, 0.85, 0.95
BAR_Y = [1.65, 1.15, 0.65]
BAR_H = 0.34


def hop_strip(active: int) -> VGroup:
    dots = VGroup(*[Circle(radius=0.1 if i == active else 0.075, stroke_width=2,
                           stroke_color=ARROW_C if i == active else S.GREY).set_fill(
        ARROW_C if i == active else S.GREY, 1 if i <= active else 0) for i in range(len(TRACK))])
    dots.arrange(RIGHT, buff=0.3)
    links = VGroup(*[Line(a.get_right(), b.get_left(), color=S.GREY_DARK, stroke_width=2)
                     for a, b in zip(dots, dots[1:])])
    lab = sans(f"hop {active + 1} of {len(TRACK)} · {TRACK[active]}", 22, ARROW_C)
    return VGroup(VGroup(links, dots), lab).arrange(RIGHT, buff=0.35).move_to([0, 3.3, 0])


def vx(v: float) -> float:
    return AX0 + (AX1 - AX0) * (v - V0) / (V1 - V0)


def bar(v: float, y: float, color: str) -> Rectangle:
    w = max(0.02, vx(v) - AX0)
    return Rectangle(width=w, height=BAR_H, stroke_width=0).set_fill(color, 0.85).move_to([AX0 + w / 2, y, 0])


def gate(color: str = ERR_C) -> VGroup:
    """Two posts and a bar (.bar); open it by rotating .bar about .hinge."""
    p1 = Rectangle(width=0.16, height=1.1, stroke_width=0).set_fill(S.GREY, 1).move_to([-0.8, 0, 0])
    p2 = Rectangle(width=0.16, height=1.1, stroke_width=0).set_fill(S.GREY, 1).move_to([0.8, 0, 0])
    b = Rectangle(width=1.5, height=0.16, stroke_width=0).set_fill(color, 1).move_to([0, 0.25, 0])
    g = VGroup(p1, p2, b)
    g.bar, g.p1 = b, p1
    return g


def rule_rows(marks: list[bool | None]) -> VGroup:
    txt = ["best NDCG@5 > Bedrock's order", "best NDCG@5 > untrained MiniLM", "best Hit@1 ≥ Bedrock's order"]
    rows = VGroup()
    for t, m in zip(txt, marks):
        r = VGroup(label_mark(bool(m), 0.28) if m is not None else Dot(radius=0.01), serif(t, 24, S.WHITE))
        r.arrange(RIGHT, buff=0.25)
        rows.add(r)
    rows.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
    return rows


class GateScoreboard(VoiceScene):
    def construct(self):
        trk = hop_strip(5)
        names = [e[0] for e in EXECUTIONS] + ["full-gpu-rerun"]
        ex = VGroup(*[chip(n, S.GREY, size=22, fill=0.06) for n in names]).arrange(RIGHT, buff=0.3)
        ex_head = sans("PIPELINE EXECUTIONS · 11-11", 20, S.GREY)
        exg = VGroup(ex_head, ex).arrange(RIGHT, buff=0.35).move_to([0, 2.5, 0])
        lit = lambda i: ex[i].bg.animate.set_stroke(OUR_C).set_fill(OUR_C, 0.25)  # noqa: E731

        w = EXECUTIONS[0]
        labels = VGroup(*[serif(t, 22, c) for t, c in (("fine-tuned", FINETUNED_C), ("Bedrock's order", BASE_BEDROCK_C),
                                                         ("untrained MiniLM", S.GREY))])
        for lab, y in zip(labels, BAR_Y):
            lab.move_to([AX0 - 0.2 - lab.width / 2, y, 0])
        bars = [bar(v, y, c) for v, y, c in zip(w[1:4], BAR_Y, (FINETUNED_C, BASE_BEDROCK_C, BASE_UNTRAINED_C))]
        vals = [mono(f"{v:.4f}", 22, S.WHITE).next_to(b, RIGHT, buff=0.12) for v, b in zip(w[1:4], bars)]
        axis = Line([AX0, 0.3, 0], [AX1 + 0.2, 0.3, 0], color=S.GREY_DARK, stroke_width=2)
        ticks = VGroup(*[VGroup(Line([vx(t), 0.25, 0], [vx(t), 0.35, 0], color=S.GREY, stroke_width=2),
                                mono(f"{t:.2f}", 20, S.GREY).move_to([vx(t), 0.05, 0])) for t in (0.85, 0.90, 0.95)])
        ax_l = sans("val NDCG@5 · axis starts at 0.85", 20, S.GREY).move_to([vx(0.9), -0.3, 0])
        hit_h = sans("val Hit@1", 20, S.GREY).move_to([5.55, 2.05, 0])
        hit_v = [mono(f"{v:.4f}", 22, c).move_to([5.55, y, 0]) for v, c, y in
                 ((w[4], FINETUNED_C, BAR_Y[0]), (w[5], BASE_BEDROCK_C, BAR_Y[1]))]
        hit_na = mono("–", 22, S.GREY).move_to([5.55, BAR_Y[2], 0])

        # zoom inset (left lower half)
        mag = Rectangle(width=0.5, height=BAR_Y[0] - BAR_Y[2] + 0.6, stroke_color=QUESTION_C, stroke_width=2)
        mag.move_to([(vx(w[1]) + vx(w[3])) / 2, BAR_Y[1], 0])
        ux = 600.0                                        # inset scale: units per 1.0 of NDCG@5
        ix0 = -6.3
        zb = Rectangle(width=2.0, height=0.3, stroke_width=0).set_fill(FINETUNED_C, 0.85)
        zb.move_to([ix0 + 1.0, -1.05, 0])
        zg_w = 2.0 + (w[3] - w[1]) * ux
        zg = Rectangle(width=zg_w, height=0.3, stroke_width=0).set_fill(BASE_UNTRAINED_C, 0.85)
        zg.move_to([ix0 + zg_w / 2, -1.45, 0])
        gap_l = VGroup(Line([zb.get_right()[0], -0.82, 0], [zb.get_right()[0], -1.68, 0], color=QUESTION_C,
                            stroke_width=2),
                       Line([zg.get_right()[0], -0.82, 0], [zg.get_right()[0], -1.68, 0], color=QUESTION_C,
                            stroke_width=2))
        gap_t = mono("gap 0.0016", 22, QUESTION_C).next_to(gap_l, RIGHT, buff=0.15)
        ruler_len = 0.37 / 38 * ux
        ruler = VGroup(Line([ix0, -2.2, 0], [ix0 + ruler_len, -2.2, 0], color=ARROW_C, stroke_width=4),
                       Line([ix0, -2.08, 0], [ix0, -2.32, 0], color=ARROW_C, stroke_width=3),
                       Line([ix0 + ruler_len, -2.08, 0], [ix0 + ruler_len, -2.32, 0], color=ARROW_C, stroke_width=3))
        gap_r = Rectangle(width=zg.get_right()[0] - zb.get_right()[0], height=0.24, stroke_width=0).set_fill(
            QUESTION_C, 0.8).move_to([ix0 + (zg.get_right()[0] - zb.get_right()[0]) / 2, -2.2, 0])
        ruler_t = serif("one question slipping from #1 to #2 ≈ 0.0097 (0.37 / 38)", 22, ARROW_C)
        ruler_t.move_to([ix0 + ruler_t.width / 2, -2.65, 0])
        sixth = serif("the gap is about a sixth of that", 22, QUESTION_C).move_to([ix0, -3.1, 0])
        sixth.shift(RIGHT * sixth.width / 2)
        zoom_l = sans("ZOOMED IN", 20, QUESTION_C).move_to([ix0, -0.6, 0])
        zoom_l.shift(RIGHT * zoom_l.width / 2)
        inset = VGroup(zoom_l, zb, zg, gap_l, gap_t, ruler, ruler_t, sixth, gap_r)
        rules = rule_rows([True, False, True])
        rules.move_to([6.45 - rules.width / 2, -1.85, 0])
        rules_head = sans("THE GATE'S RULE", 20, QUESTION_C).next_to(rules, UP, buff=0.2).align_to(rules, LEFT)
        rmarks = [r[0] for r in rules]
        for m in rmarks:
            m.set_opacity(0)
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.5)
            vo.wait_until("the pipeline ran three times")
            self.play(FadeIn(ex_head), LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in ex], lag_ratio=0.3),
                      run_time=1.0)
            vo.wait_until("The first execution")
            self.play(lit(0), run_time=0.4)
            self.play(Create(axis), FadeIn(ticks), FadeIn(ax_l), FadeIn(labels[:2]), run_time=0.6)
            for i in (0, 1):
                self.play(GrowFromEdge(bars[i], LEFT), run_time=0.7)
                self.play(FadeIn(vals[i]), run_time=0.25)
            self.play(FadeIn(hit_h), FadeIn(hit_v[0]), FadeIn(hit_v[1]), FadeIn(rules_head), FadeIn(rules),
                      run_time=0.5)
            self.play(rmarks[0].animate.set_opacity(1), run_time=0.4)
            vo.wait_until("But against the untrained model")
            self.play(FadeIn(labels[2]), FadeIn(hit_na), run_time=0.3)
            self.play(GrowFromEdge(bars[2], LEFT), run_time=1.0)
            self.play(FadeIn(vals[2]), run_time=0.25)
            self.play(rmarks[1].animate.set_opacity(1), rmarks[2].animate.set_opacity(1), run_time=0.5)
            vo.wait_until("It lost by about")
            self.play(Create(mag), FadeIn(zoom_l), run_time=0.5)
            self.play(TransformFromCopy(bars[0], zb), TransformFromCopy(bars[2], zg), run_time=0.9)
            self.play(Create(gap_l), FadeIn(gap_t), run_time=0.5)
            vo.wait_until("One validation question")
            self.play(Create(ruler), FadeIn(ruler_t), run_time=0.9)
            self.play(TransformFromCopy(VGroup(gap_l), gap_r), run_time=0.7)
            self.play(FadeIn(sixth), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- ponder
        with self.voiceover(SAY[1]) as vo:
            self.play(Indicate(rules[1], color=ERR_C), run_time=0.8)
        card = pause_and_ponder(self, "Fine-tuned lost to the untrained model by 0.0016,\na fraction of one question."
                                      " Should the gate have let it through?", seconds=8)

        # 2 ---------------------------------------------------------------- No: the gate drops; the reveal
        g = gate(ERR_C).move_to([-4.9, -1.5, 0])
        g_lab = sans("the gate", 22, S.GREY).next_to(g, DOWN, buff=0.15)
        g.bar.rotate(PI / 2.3, about_point=g.bar.get_left())
        msg = text_panel(["Not approved: the fine-tuned model must beat both baselines",
                          "on val NDCG@5 and keep val Hit@1 at least at Bedrock's.",
                          "NDCG@5: fine-tuned 0.8832 | Bedrock's order 0.8601",
                          "        | untrained MiniLM 0.8848",
                          "Hit@1: fine-tuned 0.9474 | Bedrock's order 0.8947"], size=20,
                         colors={0: ERR_C, 1: ERR_C})
        msg_h = sans("FailStep message · rounded to 4 decimals", 20, S.GREY)
        msg_g = VGroup(msg_h, msg).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        msg_g.move_to([6.45 - msg_g.width / 2, -1.95, 0])
        settings = VGroup(serif("CPU ml.m5.xlarge · 1 epoch · 256 tokens · 14 min", 24, S.GREY),
                          serif("50 training rows", 30, QUESTION_C)).arrange(DOWN, buff=0.2)
        settings.move_to([1.4, -1.35, 0])
        starved = stamp("deliberately starved", ERR_C, size=22, angle=0.06).next_to(settings, DOWN, buff=0.2)
        proof = VGroup(label_mark(True, 0.3), sans("the refusal proves the gate works", 24, PASS_C))
        proof.arrange(RIGHT, buff=0.2).move_to([1.4, -3.35, 0])
        rule_note = serif("A written rule refuses anything not better.", 24, S.WHITE).move_to([1.4, -1.0, 0])
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(card), FadeOut(inset), FadeOut(mag), FadeOut(VGroup(rules, rules_head)), run_time=0.5)
            g_open = g.bar.copy()
            self.add(g.p1, g[1])
            self.add(g.bar)
            self.play(FadeIn(g_lab), run_time=0.2)
            self.play(Rotate(g.bar, -PI / 2.3, about_point=g.bar.get_corner(DL) + UP * 0.08),
                      run_time=0.6, rate_func=rush_into)
            self.play(Flash(g.bar.get_right(), color=ERR_C), run_time=0.4)
            self.play(FadeIn(msg_g, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("A written rule")
            self.play(Indicate(msg.rows[0], color=ERR_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("And here is the reveal")
            self.play(FadeOut(msg_g), run_time=0.4)
            vo.wait_until("Wiring check was")
            self.play(Indicate(ex[0], color=QUESTION_C), FadeIn(settings[0]), run_time=0.6)
            vo.wait_until("fifty training rows")
            self.play(FadeIn(settings[1], scale=1.3), run_time=0.5)
            self.play(FadeIn(starved, scale=1.4), run_time=0.4)
            vo.wait_until("So the refusal")
            self.play(FadeIn(proof, shift=UP * 0.15), Indicate(g.bar, color=ERR_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(settings, starved, proof)), run_time=0.5)
            del g_open

        # 3 ---------------------------------------------------------------- full-gpu: the gate opens
        f = EXECUTIONS[1]
        nb = [bar(v, y, c) for v, y, c in zip(f[1:4], BAR_Y, (FINETUNED_C, BASE_BEDROCK_C, BASE_UNTRAINED_C))]
        nv = [mono(f"{v:.4f}", 22, S.WHITE).next_to(b, RIGHT, buff=0.12) for v, b in zip(f[1:4], nb)]
        nh = mono(f"{f[4]:.4f}", 22, FINETUNED_C).move_to(hit_v[0])
        refused = label_mark(False, 0.22).next_to(ex[0], DOWN, buff=0.08)
        gpu_set = serif("ml.g4dn.xlarge · 3 epochs · all 2,611 rows · 512 tokens", 24, S.GREY).move_to([1.4, -0.8, 0])
        bill = serif("11.5 min · Train billed 321 s (trainer 84 s) · ≈ $0.07", 22, MONEY_C).move_to([1.4, -1.25, 0])
        rules2 = rule_rows([True, True, True]).move_to([1.6, -2.4, 0])
        folder = VGroup(RoundedRectangle(width=6.4, height=1.3, corner_radius=0.12, stroke_color=STORE_C,
                                         stroke_width=2.5).set_fill(STORE_C, 0.08))
        folder_l = mono(APPROVED_PREFIX, 20, STORE_C).next_to(folder, UP, buff=0.08).align_to(folder, LEFT)
        folder.add(folder_l)
        folder.move_to([3.2, -2.45, 0])
        appr = chip("approval.json", STORE_C, size=22, fill=0.3)
        mtar = chip("model.tar.gz", STORE_C, size=22, fill=0.3)
        roads = VGroup(chip("launcher · graded job · 0.937", OUR_C, size=22, fill=0.12),
                       chip("pipeline · full-gpu · 0.9372", OUR_C, size=22, fill=0.12)).arrange(DOWN, buff=0.35)
        roads.move_to([-0.6, -2.35, 0])
        one = chip("one model quality", PASS_C, size=24, fill=0.15, mono_font=False).move_to([4.6, -2.35, 0])
        r_arrows = VGroup(*[Arrow(r.get_right(), one.get_left(), buff=0.1, color=ARROW_C, stroke_width=3)
                            for r in roads])
        tag = evidence_tag("notes")
        tag.move_to([6.45 - tag.width / 2, -3.3, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(refused), lit(1), ex[0].animate.set_opacity(0.5), run_time=0.6)
            self.play(FadeIn(gpu_set), run_time=0.5)
            vo.wait_until("It scored")
            self.play(*[Transform(a, b) for a, b in zip(bars, nb)], *[Transform(a, b) for a, b in zip(vals, nv)],
                      run_time=1.4)
            vo.wait_until("and put a useful passage first")
            self.play(Transform(hit_v[0], nh), run_time=0.5)
            self.play(Indicate(hit_v[0], color=QUESTION_C), run_time=0.6)
            vo.wait_until("All three rules held")
            self.play(FadeIn(rules2, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("and the gate opened")
            self.play(g.bar.animate.set_fill(PASS_C), run_time=0.3)
            self.play(Rotate(g.bar, PI / 2.3, about_point=g.bar.get_left()), run_time=0.7)
            self.play(FadeOut(rules2), FadeIn(folder), FadeIn(bill), run_time=0.5)
            for c, x in ((mtar, 1.6), (appr, 4.6)):
                c.move_to(g.get_center())
                self.play(FadeIn(c, scale=0.6), run_time=0.2)
                self.play(c.animate.move_to([x, -2.6 + 0.1, 0]), run_time=0.7)
            vo.wait_until("Those are the same scores")
            self.play(FadeOut(VGroup(folder, mtar, appr)), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in roads], lag_ratio=0.3), run_time=0.7)
            self.play(*[GrowArrow(a) for a in r_arrows], FadeIn(one, scale=1.2), FadeIn(tag), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
