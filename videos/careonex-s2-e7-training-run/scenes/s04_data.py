"""S04 · The data, and keeping the exam clean (TenRows + SplitWall + the scoring toy).

0. TenRows: Marco's born-on chip, the judge chip, the Sussex question, ten candidates drop in Bedrock's order;
   #1 (Senior Services) RED x with Nova Pro's reason, #2 (Social Services) WHITE tick "source, verified", #3-#10 x.
1. The cards flatten into (question, passage, 0|1) rows; one row expands into the 12-field RowCard; 9 keys dim,
   query / passage / label stay lit and flow into "the loss".
2. Counts board (TEAM NOTES training-run.md:21) and a balance scale: 1,722 x vs 889 tick, pos_weight 1.94 levels it.
3. SplitWall: 339 chunks fall into train / val / test (270 / 39 / 30), the wall drops, questions grow inside each
   bin, a question that tries to cross bounces.
4. The exam: Marco's test bin greys; the 232-question exam's label column is cut off before the rest goes to AWS.
5. Quick check q2.  6. The scoring toy: NDCG@5 0.63 -> 1.0, Hit@1.
"""

import math
import random

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ARROW_C, CODE_C, CONNY_C, COUNTS, ERR_C, KITCHEN_C, MARCO_C, NARRATION, OK_C, PASS_C,
                    QUESTION_C, STORE_C, SUSSEX_Q, TRACK, answer_card, born_on, chip, evidence_tag, label_mark, mono,
                    padlock, quick_check, sans, serif, text_panel)

SAY = NARRATION["S04"]

CARD_W = 8.7
CARD_X = -2.05
CARD_Y0 = 1.62
PITCH = 0.47


def hop_strip(active: int) -> VGroup:
    """A compact journey tracker: eight hop dots (passed GREY, current PINK) and the current hop's name."""
    dots = VGroup(*[Circle(radius=0.1 if i == active else 0.075, stroke_width=2,
                           stroke_color=ARROW_C if i == active else S.GREY).set_fill(
        ARROW_C if i == active else S.GREY, 1 if i <= active else 0) for i in range(len(TRACK))])
    dots.arrange(RIGHT, buff=0.3)
    links = VGroup(*[Line(a.get_right(), b.get_left(), color=S.GREY_DARK, stroke_width=2)
                     for a, b in zip(dots, dots[1:])])
    lab = sans(f"hop {active + 1} of {len(TRACK)} · {TRACK[active]}", 22, ARROW_C)
    g = VGroup(VGroup(links, dots), lab).arrange(RIGHT, buff=0.35).move_to([0, 3.3, 0])
    return g


def cand_card(i: int, text: str | None, width: float = CARD_W, t2c: dict | None = None) -> VGroup:
    """A WHITE candidate card: rank number, then the passage text (or grey placeholder strokes)."""
    bg = RoundedRectangle(width=width, height=0.4, corner_radius=0.06, stroke_color=S.WHITE,
                          stroke_width=1.6).set_fill(S.GREY_DARKER, 1)
    num = mono(f"#{i}", 20, S.GREY).move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.12)
    if text:
        body = serif(text, 20, S.WHITE, t2c=t2c or {})
        body.next_to(num, RIGHT, buff=0.2)
    else:
        lens = [2.4, 1.3, 1.9, 0.9]
        random.seed(i)
        bars = VGroup(*[Line(ORIGIN, RIGHT * (lens[k] * random.uniform(0.7, 1.0)), color=S.GREY_DARK,
                             stroke_width=5) for k in range(3)]).arrange(RIGHT, buff=0.15)
        bars.next_to(num, RIGHT, buff=0.25)
        body = bars
    g = VGroup(bg, num, body)
    g.bg, g.num, g.body = bg, num, body
    return g


def question_strip(text: str = SUSSEX_Q, size: float = 24, width: float | None = None) -> VGroup:
    t = serif(text, size, QUESTION_C)
    bg = RoundedRectangle(width=(width or t.width + 0.4), height=t.height + 0.28, corner_radius=0.1,
                          stroke_color=QUESTION_C, stroke_width=2).set_fill(QUESTION_C, 0.08)
    t.move_to(bg)
    return VGroup(bg, t)


def bubble(lines: list[str], color: str = ERR_C, size: float = 20) -> VGroup:
    txt = VGroup(*[serif(ln, size, S.WHITE) for ln in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    bg = RoundedRectangle(width=txt.width + 0.36, height=txt.height + 0.3, corner_radius=0.15,
                          stroke_color=color, stroke_width=2).set_fill(S.BG, 0.95)
    txt.move_to(bg)
    g = VGroup(bg, txt)
    g.bg, g.txt = bg, txt
    return g


def scale_parts(angle: float, pivot: np.ndarray, half: float = 2.1, hang: float = 1.0):
    """Beam end points for a balance tilted by `angle` (positive = left side down)."""
    d = np.array([math.cos(angle), -math.sin(angle), 0.0]) * half
    return pivot - d, pivot + d


def scissors(color: str = S.WHITE) -> VGroup:
    b1 = Line(LEFT * 0.35 + UP * 0.12, RIGHT * 0.35 + DOWN * 0.12, color=color, stroke_width=4)
    b2 = Line(LEFT * 0.35 + DOWN * 0.12, RIGHT * 0.35 + UP * 0.12, color=color, stroke_width=4)
    r1 = Circle(radius=0.11, color=color, stroke_width=3).move_to(LEFT * 0.47 + UP * 0.15)
    r2 = Circle(radius=0.11, color=color, stroke_width=3).move_to(LEFT * 0.47 + DOWN * 0.15)
    return VGroup(b1, b2, r1, r2)


class TenRows(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- ten candidates, one judge
        trk = hop_strip(0)
        marco = born_on("11-11", "Marco", "dataset builder · e4b7fa1")
        judge = chip("generator and judge: amazon.nova-pro-v1:0", KITCHEN_C, size=20, fill=0.1)
        head = VGroup(marco, judge).arrange(RIGHT, buff=0.3)
        head.move_to([0, 3.3, 0]).align_to(np.array([-6.45, 0, 0]), LEFT)
        fine = serif("same model writes and judges — open item", 20, ERR_C)
        fine.next_to(head, DOWN, buff=0.08).align_to(head, RIGHT)
        q = question_strip().move_to([0, 2.32, 0])
        texts = {1: "Sussex County Division of Senior Services … Phone …",
                 2: "Sussex County Division of Social Services … 973-383-3600"}
        cards = VGroup(*[cand_card(i, texts.get(i))
                         for i in range(1, 11)])
        for i, c in enumerate(cards):
            c.move_to([CARD_X, CARD_Y0 - i * PITCH, 0])
        mark_x = CARD_X + CARD_W / 2 + 0.3
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("and Marco built the dataset")
            self.play(FadeOut(trk), run_time=0.3)
            self.play(FadeIn(marco, shift=DOWN * 0.15), run_time=0.5)
            vo.wait_until("Nova Pro wrote questions")
            self.play(FadeIn(judge, shift=DOWN * 0.15), run_time=0.5)
            self.play(FadeIn(fine), run_time=0.4)
            vo.wait_until("and for each question Bedrock returned")
            src = mono("Bedrock's order", 20, KITCHEN_C).next_to(cards[0], LEFT, buff=0.1)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.5) for c in cards], lag_ratio=0.12), run_time=1.8)
            vo.wait_until("Take this one")
            self.play(FadeIn(q, shift=DOWN * 0.2), run_time=0.7)
            vo.wait_until("The first candidate looks perfect")
            self.play(cards[0].bg.animate.set_stroke(QUESTION_C, 3), run_time=0.4)
            self.play(Indicate(cards[0].body, color=QUESTION_C, scale_factor=1.04), run_time=0.8)
            vo.wait_until("But it is the Division of Senior Services")
            senior = cards[0].body[len("SussexCountyDivisionof"):len("SussexCountyDivisionofSenior")]
            ul = Line(senior.get_corner(DL) + DOWN * 0.04, senior.get_corner(DR) + DOWN * 0.04, color=ERR_C,
                      stroke_width=3)
            self.play(Create(ul), senior.animate.set_color(ERR_C), run_time=0.5)
            vo.wait_until("and Nova Pro, acting as judge")
            x1 = label_mark(False).move_to([mark_x, cards[0].get_y(), 0])
            bub = bubble(["Nova Pro, as judge:", "“… Division of Senior", "Services, not Division",
                          "of Social Services”"])
            bub.move_to([4.75, -0.9, 0])
            tail = Line(bub.bg.get_corner(UL) + RIGHT * 0.3, [mark_x + 0.25, cards[0].get_y(), 0], color=ERR_C,
                        stroke_width=2)
            self.play(FadeIn(x1, scale=1.4), cards[0].bg.animate.set_stroke(ERR_C, 2), run_time=0.4)
            self.play(FadeIn(bub, shift=LEFT * 0.2), Create(tail), run_time=0.7)
            vo.wait_until("The second candidate")
            social = cards[1].body[len("SussexCountyDivisionof"):len("SussexCountyDivisionofSocial")]
            ok2 = label_mark(True).move_to([mark_x, cards[1].get_y(), 0])
            ok_lab = sans("source, verified", 20, PASS_C).next_to(ok2, RIGHT, buff=0.15)
            self.play(cards[1].bg.animate.set_stroke(PASS_C, 3), social.animate.set_color(QUESTION_C),
                      FadeIn(ok2, scale=1.4), FadeIn(ok_lab), run_time=0.6)
            rest = VGroup(*[label_mark(False).move_to([mark_x, c.get_y(), 0]) for c in cards[2:]])
            self.play(LaggedStart(*[FadeIn(m, scale=1.3) for m in rest], lag_ratio=0.12), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- rows, then the 12-field RowCard
        marks = VGroup(x1, ok2, *rest)
        hdr = VGroup(mono("question", 20, QUESTION_C), mono("passage", 20, S.WHITE), mono("label", 20, S.WHITE))
        hx = [-5.15, -0.95, 2.6]
        for h, x in zip(hdr, hx):
            h.move_to([x, CARD_Y0 + 0.42, 0])
        rows = VGroup()
        for i in range(10):
            y = CARD_Y0 - i * PITCH
            qc = mono("Sussex question", 20, QUESTION_C).move_to([hx[0], y, 0])
            if i < 2:
                pc = mono(["Division of Senior Services", "Division of Social Services"][i], 20,
                          S.WHITE).move_to([hx[1], y, 0])
            else:
                pc = Line(ORIGIN, RIGHT * 2.6, color=S.GREY_DARK, stroke_width=5).move_to([hx[1], y, 0])
            lab = mono("1" if i == 1 else "0", 22, PASS_C if i == 1 else ERR_C).move_to([hx[2], y, 0])
            rows.add(VGroup(qc, pc, lab))
        grid = VGroup(*[Line([-6.45, CARD_Y0 - i * PITCH - PITCH / 2, 0], [3.1, CARD_Y0 - i * PITCH - PITCH / 2, 0],
                             color=S.GREY_DARK, stroke_width=1) for i in range(10)])
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(bub, tail, ul, ok_lab, head, fine, q)), run_time=0.5)
            self.play(LaggedStart(*[ReplacementTransform(VGroup(c, m), rw) for c, m, rw in zip(cards, marks, rows)],
                                  lag_ratio=0.08), FadeIn(hdr), FadeIn(grid), run_time=1.6)
            vo.wait_until("The near miss is the most valuable")
            nm = SurroundingRectangle(rows[0], color=QUESTION_C, buff=0.08, corner_radius=0.06)
            nm_l = VGroup(serif("the near miss:", 22, QUESTION_C), serif("right county,", 22, QUESTION_C),
                          serif("wrong office", 22, QUESTION_C),
                          serif("teaches the difference", 22, S.WHITE), serif("that matters", 22, S.WHITE))
            nm_l.arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([4.8, 1.0, 0])
            self.play(Create(nm), FadeIn(nm_l, shift=LEFT * 0.2), run_time=0.7)
            vo.wait_until("A row has twelve fields")
            json = ["{",
                    '  "qid": "train-40dddef6b305349c-001",',
                    '  "query": "What is the phone number…",',
                    '  "passage": "Sussex County Division…",',
                    '  "label": 1,',
                    '  "chunk_id": "…",',
                    '  "pool_rank": 2,',
                    '  "label_source": "marco:source_verified",',
                    '  "split": "train",',
                    '  "source_chunk_id": "…",',
                    '  "program": "…",',
                    '  "doc_id": "…",',
                    '  "fact_group": "…"',
                    "}"]
            panel = text_panel(json, size=20).move_to([-2.4, -0.05, 0])
            tag = evidence_tag("notes", "slide 7 · one row of Marco's dataset").next_to(panel, UP, buff=0.12)
            tag.align_to(panel, LEFT)
            self.play(FadeOut(VGroup(rows[0:1], nm, nm_l)),
                      FadeOut(VGroup(rows[2:], grid, hdr)), ReplacementTransform(rows[1], panel), run_time=1.0)
            self.play(FadeIn(tag), run_time=0.4)
            vo.wait_until("but only three reach the training")
            lit = [2, 3, 4]
            dimmed = [panel.rows[k] for k in range(1, 13) if k not in lit]
            self.play(*[m.animate.set_opacity(0.3) for m in dimmed],
                      *[panel.rows[k].animate.set_color(QUESTION_C if k == 2 else S.WHITE) for k in lit], run_time=0.8)
            boxes = VGroup(*[SurroundingRectangle(panel.rows[k], color=CODE_C, buff=0.05, corner_radius=0.04)
                             for k in lit])
            loss = RoundedRectangle(width=2.4, height=1.2, corner_radius=0.15, stroke_color=CODE_C,
                                    stroke_width=3).set_fill(CODE_C, 0.12).move_to([4.6, 1.0, 0])
            loss_t = VGroup(sans("TRAINING", 20, CODE_C), mono("the loss", 24, S.WHITE)).arrange(
                DOWN, buff=0.1).move_to(loss)
            arrows = VGroup(*[Arrow(panel.rows[k].get_right() + RIGHT * 0.1, loss.get_left(), buff=0.1,
                                    color=CODE_C, stroke_width=3, tip_length=0.16) for k in lit])
            cap = VGroup(serif("only these three", 24, CODE_C), serif("reach the loss", 24, CODE_C)).arrange(
                DOWN, buff=0.08).next_to(loss, DOWN, buff=0.3)
            self.play(Create(boxes), FadeIn(VGroup(loss, loss_t)), run_time=0.6)
            dots = VGroup(*[Dot(panel.rows[k].get_right() + RIGHT * 0.1, radius=0.07, color=CODE_C) for k in lit])
            self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.2), run_time=0.7)
            self.play(*[MoveAlongPath(d, Line(d.get_center(), loss.get_left())) for d in dots], run_time=0.8)
            self.play(FadeOut(dots), Flash(loss, color=CODE_C), FadeIn(cap), run_time=0.5)
            vo.wait_until("The rest are for checks")
            rest_l = VGroup(serif("the other nine:", 22, S.GREY), serif("checks and tracing", 22, S.GREY)).arrange(
                DOWN, buff=0.08).next_to(cap, DOWN, buff=0.4)
            self.play(FadeIn(rest_l), *[Indicate(m, color=S.GREY, scale_factor=1.03) for m in dimmed[:3]],
                      run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(panel, tag, boxes, loss, loss_t, arrows, cap, rest_l)), run_time=0.5)

        # 2 ---------------------------------------------------------------- counts board and the balance
        def tile(big: str, small: list[str], color: str) -> VGroup:
            b = mono(big, 36, color)
            s = VGroup(*[sans(t, 20, S.GREY) for t in small]).arrange(DOWN, buff=0.06)
            inner = VGroup(b, s).arrange(DOWN, buff=0.12)
            bg = RoundedRectangle(width=3.0, height=1.55, corner_radius=0.12, stroke_color=color,
                                  stroke_width=2).set_fill(color, 0.06)
            inner.move_to(bg)
            return VGroup(bg, inner)

        tiles = [tile("304", ["questions", "266 train · 38 val"], QUESTION_C),
                 tile("2,611", ["training pairs", "889 ✓ · 1,722 ✗"], STORE_C),
                 tile("371", ["validation pairs", "from 38 questions"], STORE_C),
                 tile("2,471", ["test pairs, no labels", "from 232 questions"], S.GREY)]
        board = VGroup(*tiles).arrange(RIGHT, buff=0.25).move_to([0, 2.35, 0])
        src2 = evidence_tag("notes", "training-run.md:21").next_to(board, DOWN, buff=0.12).align_to(board, RIGHT)
        pivot = np.array([-2.4, -0.55, 0])
        ang = ValueTracker(0.0)
        post = Line(pivot + DOWN * 2.45, pivot, color=S.GREY, stroke_width=4)
        base = Line(pivot + DOWN * 2.45 + LEFT * 0.7, pivot + DOWN * 2.45 + RIGHT * 0.7, color=S.GREY,
                    stroke_width=4)

        def make_side(left: bool, label: str, color: str):
            def f():
                a, b = scale_parts(ang.get_value(), pivot)
                end = a if left else b
                pan_c = end + DOWN * 1.15
                strings = VGroup(Line(end, pan_c + LEFT * 0.75 + UP * 0.05, color=S.GREY, stroke_width=1.5),
                                 Line(end, pan_c + RIGHT * 0.75 + UP * 0.05, color=S.GREY, stroke_width=1.5))
                pan = ArcBetweenPoints(pan_c + LEFT * 0.8, pan_c + RIGHT * 0.8, angle=PI * 0.6, color=color,
                                       stroke_width=3)
                txt = mono(label, 24, color).next_to(pan_c, DOWN, buff=0.42)
                return VGroup(strings, pan, txt)
            return f

        beam = always_redraw(lambda: Line(*scale_parts(ang.get_value(), pivot), color=S.WHITE, stroke_width=5))
        left_side = always_redraw(make_side(True, "1,722 ✗", ERR_C))
        right_side = always_redraw(make_side(False, "889 ✓", PASS_C))
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(tiles[0], shift=DOWN * 0.15), run_time=0.5)
            vo.wait_until("became two thousand six hundred")
            self.play(FadeIn(tiles[1], shift=DOWN * 0.15), FadeIn(src2), run_time=0.5)
            vo.wait_until("and only eight hundred and eighty-nine")
            self.play(Create(post), Create(base), Create(beam), FadeIn(left_side), FadeIn(right_side), run_time=0.8)
            self.play(ang.animate.set_value(0.32), run_time=1.0, rate_func=rate_functions.ease_out_bounce)
            vo.wait_until("So each right example counts about twice")
            w = VGroup(RoundedRectangle(width=0.9, height=0.55, corner_radius=0.08, stroke_color=CODE_C,
                                        stroke_width=2.5).set_fill(CODE_C, 0.25), mono("×1.94", 22, S.WHITE))
            w[1].move_to(w[0])
            w.move_to([1.2, 1.0, 0])
            formula = VGroup(mono("pos_weight = 1,722 / 889", 24, CODE_C), mono("           = 1.94", 24, CODE_C),
                             serif("each right example counts about twice", 22, S.WHITE))
            formula.arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([3.7, -0.35, 0])
            fsrc = evidence_tag("code", "train.py:552-556").next_to(formula, DOWN, buff=0.15).align_to(formula, LEFT)
            self.play(FadeIn(formula[:2]), FadeIn(w), run_time=0.6)
            land = scale_parts(0.32, pivot)[1] + DOWN * 1.05
            self.play(w.animate.move_to(land + UP * 0.32), run_time=0.7)
            self.play(ang.animate.set_value(0.0), w.animate.shift(UP * (scale_parts(0.0, pivot)[1] -
                                                                         scale_parts(0.32, pivot)[1])[1]),
                      run_time=1.0)
            self.play(FadeIn(formula[2]), FadeIn(fsrc), run_time=0.5)
            vo.wait_until("Otherwise the model could score")
            lazy = serif("always say “no”: 1,722 of 2,611 right, and useless", 22, ERR_C)
            lazy.move_to([2.6, -3.15, 0])
            self.play(FadeIn(lazy, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Three hundred and seventy-one more pairs")
            self.play(FadeIn(tiles[2], shift=DOWN * 0.15), run_time=0.5)
            self.play(FadeIn(tiles[3], shift=DOWN * 0.15), run_time=0.4)
            vo.wait_until("Your converter turned")
            conv = born_on("11-11", "Conny", "4235052 · Marco's rows → the trainer's 12 fields")
            conv.move_to([3.2, -3.1, 0])
            if conv.get_right()[0] > 6.5:
                conv.shift(LEFT * (conv.get_right()[0] - 6.5))
            self.play(FadeOut(lazy), FadeIn(conv, shift=UP * 0.15), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        left_side.clear_updaters()
        right_side.clear_updaters()
        beam.clear_updaters()
        self.play(FadeOut(VGroup(board, src2, post, base, beam, left_side, right_side, w, formula, fsrc, conv)),
                  run_time=0.6)

        # 3 ---------------------------------------------------------------- SplitWall
        bins_x = [-4.2, 0.0, 4.2]
        names = [("train", 270), ("val", 39), ("test", 30)]
        cols = [22, 7, 6]
        bin_y = -0.95
        bins = VGroup()
        for x, (nm_, n) in zip(bins_x, names):
            r = Rectangle(width=3.4, height=2.5, stroke_color=STORE_C, stroke_width=2.5).set_fill(STORE_C, 0.05)
            r.move_to([x, bin_y, 0])
            lab = mono(f"{nm_} · {n} chunks", 22, STORE_C).next_to(r, UP, buff=0.1)
            bins.add(VGroup(r, lab))
        random.seed(215)
        pool = VGroup(*[Dot(radius=0.045, color=STORE_C) for _ in range(339)])
        pool.arrange_in_grid(rows=10, cols=34, buff=0.07).move_to([0, 2.45, 0])
        pool_l = sans("339 source passages (chunks) · seed 215", 20, STORE_C).next_to(pool, UP, buff=0.1)
        order = list(range(339))
        random.shuffle(order)
        groups = [order[:270], order[270:309], order[309:]]
        targets = []
        for gidx, idxs in enumerate(groups):
            spots = VGroup(*[Dot(radius=0.045) for _ in idxs]).arrange_in_grid(cols=cols[gidx], buff=0.05)
            spots.move_to([bins_x[gidx], bin_y - 0.1, 0])
            targets.append(spots)
        walls = VGroup(*[Line([x, 1.4, 0], [x, -2.2, 0], color=S.WHITE, stroke_width=6) for x in (-2.1, 2.1)])
        for wl in walls:
            wl.shift(UP * 6)
        counters = VGroup(mono("2,611 pairs (889 ✓)", 22, S.WHITE), mono("371 pairs · 38 questions", 22, S.WHITE),
                          mono("test", 22, S.WHITE))
        for c, x in zip(counters, bins_x):
            c.move_to([x, -2.55, 0])
        ssrc = evidence_tag("code", "RERANKER_DATASET.md · data.py:217 check_leakage").move_to([0, -3.25, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(bins), run_time=0.6)
            title_r = serif("never let the model see the exam before the exam", 26, QUESTION_C).move_to([0, 2.9, 0])
            self.play(FadeIn(title_r, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("Marco split the three hundred")
            self.play(FadeOut(title_r), FadeIn(pool, lag_ratio=0.002), FadeIn(pool_l), run_time=0.8)
            anims = []
            for gidx, idxs in enumerate(groups):
                for k, di in enumerate(idxs):
                    anims.append(pool[di].animate.move_to(targets[gidx][k].get_center()))
            self.play(LaggedStart(*anims, lag_ratio=0.004), FadeOut(pool_l), run_time=2.2)
            self.play(*[wl.animate.shift(DOWN * 6) for wl in walls], run_time=0.6,
                      rate_func=rate_functions.ease_out_bounce)
            wall_l = sans("the wall: before any question exists", 22, S.WHITE).move_to([0, 2.7, 0])
            self.play(FadeIn(wall_l), run_time=0.4)
            vo.wait_until("The questions were then written")
            rings = VGroup()
            for gidx, idxs in enumerate(groups):
                for k, di in enumerate(idxs):
                    if (k * 7) % 10 < 9:
                        rings.add(Circle(radius=0.065, color=QUESTION_C, stroke_width=1.5).move_to(pool[di]))
            q_l = sans("questions written inside each bin", 22, QUESTION_C).move_to([0, 2.25, 0])
            self.play(LaggedStart(*[Create(r) for r in rings], lag_ratio=0.003), FadeIn(q_l), run_time=1.6)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in counters], lag_ratio=0.3), FadeIn(ssrc),
                      run_time=0.9)
            vo.wait_until("so a question about a training passage")
            qd = Dot(radius=0.11, color=QUESTION_C).move_to([-3.0, 0.9, 0])
            self.play(FadeIn(qd, scale=0.5), run_time=0.3)
            self.play(qd.animate.move_to([-2.25, 0.9, 0]), run_time=0.5, rate_func=rate_functions.rush_into)
            bad = label_mark(False).move_to([-2.1, 1.7, 0])
            self.play(qd.animate.move_to([-3.2, 0.9, 0]), FadeIn(bad, scale=1.4), Flash(walls[0], color=ERR_C),
                      run_time=0.5)
            self.play(FadeOut(qd), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the exam: labels cut off
        test_pts = VGroup(*[pool[di] for di in groups[2]])
        test_rings = VGroup(*[r for r in rings if abs(r.get_x() - bins_x[2]) < 1.8])
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(bad, wall_l, q_l, ssrc)), run_time=0.4)
            vo.wait_until("Marco's own test split is still empty")
            grey_l = VGroup(sans("Marco's test split", 22, S.GREY), sans("not collected yet", 22, S.GREY))
            grey_l.arrange(DOWN, buff=0.08).move_to([bins_x[2], bin_y, 0])
            self.play(bins[2].animate.set_color(S.GREY), FadeOut(test_pts), FadeOut(test_rings), FadeOut(counters[2]),
                      run_time=0.6)
            self.play(FadeIn(grey_l), run_time=0.4)
            self.wait(0.3)
            keep = VGroup(bins, walls, *[pool[di] for di in groups[0] + groups[1]],
                          *[r for r in rings if abs(r.get_x() - bins_x[2]) >= 1.8], counters[:2], grey_l)
            self.play(FadeOut(keep), run_time=0.6)
            # the exam table on the laptop
            lap = RoundedRectangle(width=8.0, height=4.6, corner_radius=0.2, stroke_color=S.GREY, stroke_width=2.5)
            lap.move_to([-2.4, -0.45, 0])
            lap_l = sans("your laptop", 22, S.GREY).next_to(lap, UP, buff=0.08).align_to(lap, LEFT)
            colw = [0.8, 1.35, 1.2, 1.6, 0.9]
            heads = ["qid", "chunk_id", "query", "passage", "label"]
            x = -5.95
            cols_g = VGroup()
            for k, (wd, hd) in enumerate(zip(colw, heads)):
                cx = x + wd / 2
                col = VGroup(mono(hd, 20, QUESTION_C if hd == "query" else (STORE_C if hd != "label" else PASS_C)))
                for r_ in range(5):
                    if hd == "label":
                        col.add(mono(["1", "0", "0", "1", "0"][r_], 20, PASS_C))
                    else:
                        col.add(Line(ORIGIN, RIGHT * (wd - 0.25), color=S.GREY_DARK, stroke_width=5))
                col.arrange(DOWN, buff=0.08 if hd == "label" else 0.27)
                col.move_to([cx, 0, 0]).align_to(np.array([0, 0.1, 0]), UP)
                cols_g.add(col)
                x += wd + 0.12
            bg4 = SurroundingRectangle(cols_g[:4], buff=0.15, color=STORE_C, stroke_width=2.5, corner_radius=0.08)
            bg1 = SurroundingRectangle(cols_g[4], buff=0.15, color=STORE_C, stroke_width=2.5, corner_radius=0.08)
            bg1.stretch_to_fit_height(bg4.height).align_to(bg4, UP)
            ex_t = VGroup(sans("THE EXAM", 22, STORE_C), serif("232 human-written questions · 2,471 pairs", 22,
                                                                S.WHITE)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            ex_t.next_to(bg4, UP, buff=0.2).align_to(bg4, LEFT)
            exam = VGroup(bg4, bg1, cols_g, ex_t)
            vo.wait_until("so the exam is two hundred")
            self.play(Create(lap), FadeIn(lap_l), run_time=0.5)
            self.play(FadeIn(exam, shift=RIGHT * 0.6), run_time=0.8)
            vo.wait_until("Before they go to AWS")
            cut_x = (bg4.get_right()[0] + bg1.get_left()[0]) / 2
            sc = scissors().rotate(-PI / 2).move_to([cut_x, bg4.get_top()[1] + 0.35, 0])
            self.play(FadeIn(sc), run_time=0.3)
            self.play(sc.animate.move_to([cut_x, bg4.get_bottom()[1], 0]), run_time=0.9)
            label_part = VGroup(bg1, cols_g[4])
            self.play(FadeOut(sc), label_part.animate.shift(RIGHT * 0.45), run_time=0.4)
            cut = VGroup()
            awsb = RoundedRectangle(width=2.9, height=2.0, corner_radius=0.15, stroke_color=KITCHEN_C,
                                    stroke_width=2.5).set_fill(KITCHEN_C, 0.08).move_to([4.95, 0.8, 0])
            aws_l = VGroup(sans("AWS", 22, KITCHEN_C), mono("test channel", 20, S.WHITE)).arrange(DOWN, buff=0.1)
            aws_l.next_to(awsb.get_top(), DOWN, buff=0.15)
            self.play(FadeIn(awsb), FadeIn(aws_l), run_time=0.5)
            target4 = VGroup(mono("qid, chunk_id,", 20, STORE_C), mono("query, passage", 20, STORE_C)).arrange(
                DOWN, buff=0.1).move_to(awsb).shift(DOWN * 0.35)
            arr = Arrow([lap.get_right()[0], 0.6, 0], awsb.get_left() + DOWN * 0.2, buff=0.1, color=ARROW_C,
                        stroke_width=4)
            fields = mono("TEST_FIELDS: qid, chunk_id, query, passage", 20, ARROW_C).move_to([2.6, 2.55, 0])
            fields.shift(LEFT * max(0, fields.get_right()[0] - 6.45))
            self.play(GrowArrow(arr), FadeIn(fields), run_time=0.5)
            pkt = Dot(arr.get_start(), radius=0.1, color=ARROW_C)
            self.play(FadeIn(pkt), run_time=0.2)
            self.play(MoveAlongPath(pkt, Line(arr.get_start(), arr.get_end())), run_time=0.7)
            self.play(FadeOut(pkt), FadeIn(target4, shift=DOWN * 0.1), run_time=0.4)
            peek = VGroup(serif("nothing inside", 22, KITCHEN_C), serif("the job can peek", 22, KITCHEN_C)).arrange(
                DOWN, buff=0.06).next_to(awsb, DOWN, buff=0.15)
            self.play(FadeIn(peek), run_time=0.4)
            vo.wait_until("The answers stay on the laptop")
            never = serif("labels never leave", 22, PASS_C).next_to(lap, DOWN, buff=0.12).align_to(lap, RIGHT)
            lock = padlock(label=None, scale=0.9).next_to(never, LEFT, buff=0.2)
            self.play(FadeIn(lock, scale=1.3), FadeIn(never), run_time=0.5)
            esrc = evidence_tag("code", "data.py:25 · :203 strip_labels · launch.py:158-162")
            esrc.move_to([0, -3.35, 0]).align_to(lap, LEFT)
            back = Arrow([4.4, -1.35, 0], [lap.get_right()[0] + 0.05, -1.75, 0], buff=0.1, color=STORE_C,
                         stroke_width=3)
            back_l = VGroup(sans("scores come back", 20, STORE_C), sans("graded here", 20, STORE_C)).arrange(
                DOWN, buff=0.05).next_to(back, DOWN, buff=0.08)
            self.play(GrowArrow(back), FadeIn(back_l), FadeIn(esrc), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(lap, lap_l, exam, cut, lock, never, awsb, aws_l, target4, arr, fields, peek, esrc,
                                 back, back_l)), run_time=0.6)

        # 5 ---------------------------------------------------------------- quick check q2
        with self.voiceover(SAY[5]) as vo:
            qc = quick_check("Why split the 339 chunks before writing any question?", width=11.0).move_to([0, 1.3, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("So no question")
            ans = answer_card("So no question about a training passage reaches validation:\n"
                              "no grading on what the model has already seen (leakage).", width=11.0, size=24)
            ans.next_to(qc, DOWN, buff=0.4)
            self.play(FadeIn(ans, shift=UP * 0.15), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(qc, ans)), run_time=0.5)

        # 6 ---------------------------------------------------------------- the scoring toy
        ys = [1.6 - 0.62 * i for i in range(5)]
        names6 = ["Division of Senior Services …", "Division of Social Services …", None, None, None]
        rank_cards = []
        for i, nm6 in enumerate(names6):
            c = cand_card(i + 1, nm6, width=5.2) if nm6 else cand_card(i + 1, None, width=5.2)
            rank_cards.append(c)
        # the rank number belongs to the slot, not the card: keep slot numbers separately
        for c in rank_cards:
            c.remove(c.num)
        slot_nums = VGroup(*[mono(f"#{i + 1}", 22, S.GREY).move_to([-6.4, ys[i], 0]) for i in range(5)])
        for i, c in enumerate(rank_cards):
            c.shift(np.array([-3.3, ys[i], 0]) - c.bg.get_center())
            c.add(label_mark(i == 1).move_to([-0.4, ys[i], 0]))
        credit = VGroup()
        for i in range(5):
            v = 1 / math.log2(i + 2)
            bar = Rectangle(width=2.2 * v, height=0.3, stroke_width=0).set_fill(S.GREY, 0.5)
            bar.move_to([0.05 + 1.1 * v, ys[i], 0])
            val = mono(f"{v:.2f}", 20, S.GREY).next_to(bar, RIGHT, buff=0.1)
            credit.add(VGroup(bar, val))
        credit_h = sans("credit at rank i:  1 / log2(i + 1)", 20, S.GREY).move_to([1.3, 2.3, 0])
        rank_h = serif("Sussex · the ranking", 22, QUESTION_C).move_to([-3.4, 2.3, 0])
        more = sans("#6 – #10 …", 20, S.GREY).move_to([-3.3, ys[4] - 0.55, 0])
        score_box = RoundedRectangle(width=3.4, height=1.7, corner_radius=0.15, stroke_color=CODE_C,
                                     stroke_width=2.5).set_fill(CODE_C, 0.08).move_to([4.85, 1.0, 0])
        nd1 = VGroup(mono("NDCG@5", 24, CODE_C), mono("= 1 / log2(3)", 24, S.WHITE), mono("≈ 0.63", 30, S.WHITE))
        nd1.arrange(DOWN, buff=0.12).move_to(score_box)
        nd2 = VGroup(mono("NDCG@5", 24, CODE_C), mono("= 1 / log2(2)", 24, S.WHITE), mono("= 1.0", 30, PASS_C))
        nd2.arrange(DOWN, buff=0.12).move_to(score_box)
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeIn(rank_h), FadeIn(slot_nums), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2)
                                                                       for c in rank_cards], lag_ratio=0.12),
                      FadeIn(more), run_time=1.2)
            vo.wait_until("N D C G at five rewards")
            self.play(FadeIn(credit_h), LaggedStart(*[GrowFromEdge(c, LEFT) for c in credit], lag_ratio=0.15),
                      run_time=1.2)
            vo.wait_until("With the right passage at rank two")
            self.play(credit[1][0].animate.set_fill(CODE_C, 0.9), credit[1][1].animate.set_color(CODE_C),
                      FadeIn(score_box), FadeIn(nd1), run_time=0.8)
            third = VGroup(sans("one step down: a third", 20, S.GREY), sans("of the credit gone", 20, S.GREY)).arrange(
                DOWN, buff=0.06).next_to(score_box, DOWN, buff=0.2)
            self.play(FadeIn(third), run_time=0.4)
            vo.wait_until("Move it to rank one")
            self.play(rank_cards[1].animate(path_arc=0.5).shift(UP * (ys[0] - ys[1])),
                      rank_cards[0].animate(path_arc=0.5).shift(DOWN * (ys[0] - ys[1])),
                      credit[1][0].animate.set_fill(S.GREY, 0.5), credit[1][1].animate.set_color(S.GREY),
                      credit[0][0].animate.set_fill(CODE_C, 0.9), credit[0][1].animate.set_color(CODE_C),
                      run_time=1.0)
            self.play(ReplacementTransform(nd1, nd2), FadeOut(third), run_time=0.6)
            vo.wait_until("Hit at one only asks")
            top = SurroundingRectangle(rank_cards[1], color=PASS_C, buff=0.06, corner_radius=0.06)
            hit = VGroup(mono("Hit@1", 24, CODE_C), serif("was the first passage", 22, S.WHITE),
                         serif("useful?  yes = 1", 22, PASS_C)).arrange(DOWN, buff=0.1)
            hit.move_to([4.85, -1.3, 0])
            self.play(Create(top), FadeIn(hit, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("Every score you will see")
            cap = serif("the scores you will see are these, averaged over the 38 validation questions", 22,
                        QUESTION_C).move_to([0, -2.85, 0])
            msrc = evidence_tag("code", "metrics.py:21-41").move_to([4.9, -3.4, 0])
            msrc.shift(LEFT * max(0, msrc.get_right()[0] - 6.45))
            self.play(FadeIn(cap, shift=UP * 0.1), FadeIn(msrc), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
