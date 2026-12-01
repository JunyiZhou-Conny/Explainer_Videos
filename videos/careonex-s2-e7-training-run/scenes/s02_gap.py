"""S02 · Why train anything? Ranking is the gap.

0  E4's /retrieve funnel in miniature: a YELLOW question -> ORANGE Bedrock -> 10 candidates -> filters + the curated
   summary pinned on top -> 5 passages -> BLUE voice agent -> Nova. READ IN CODE max(top_k*2, 10). Chip "see E4".
1  TEST30 scoreboard: three 30-cell strips fill cell by cell (27/30 in the five; 5/30 at rank 1, a WHITE note
   slides over it; 15/30 first among source passages). Caption: retrieval finds, ranking is the gap.
2  Order matters: ten candidate cards, a BLUE reranker sweeps them and the answer card climbs from #4 to #1.
   Side captions: Marco's 304 questions (26 at #2-#5), the S1 ordering dial 0 of 788 -> thousands of labelled pairs,
   the three options with the fine-tuned cross-encoder ticked, the M3 objective chip.
3  Quick check: can a reranker rescue an answer Bedrock never returned? Ten cards with no answer shuffle; still none.

No journey tracker here: S02-S03 are the "why" before hop 1 (decision recorded in the scene report).
"""

import random

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CAROLINE_C, CODE_C, DATA_C, ERR_C, MARCO_C, NARRATION, OK_C, PASS_C, QUESTION_C,
                    TEST30, answer_card, aws, chip, container, evidence_tag, label_mark, milestone_stamp, mono,
                    quick_check, sans, see_chips, serif)

SAY = NARRATION["S02"]


def pcard(color=S.WHITE, w=0.5, h=0.32, fill=0.12, label=None, size=20):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.05, stroke_color=color, stroke_width=2).set_fill(color, fill)
    if label:
        t = mono(label, size, color).move_to(r)
        return VGroup(r, t)
    return VGroup(r)


def strip(n_cells=30, cell=0.15, gap=0.035, color=OK_C):
    cells = VGroup(*[Rectangle(width=cell, height=0.32, stroke_color=S.GREY_DARK, stroke_width=1.5)
                     .set_fill(S.GREY_DARKER, 1) for _ in range(n_cells)]).arrange(RIGHT, buff=gap)
    return cells


class RankingGap(VoiceScene):
    def construct(self):
        # 0 ------------------------------------------------------------- the funnel, in miniature
        with self.voiceover(SAY[0]) as vo:
            head = sans("WHY TRAIN ANYTHING?", 26, QUESTION_C).to_edge(UP, buff=0.4)
            self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.6)
            q = VGroup(sans("CALLER", 20, QUESTION_C), serif("question", 24, QUESTION_C)).arrange(DOWN, buff=0.06)
            q.move_to([-5.85, 0.6, 0])
            bed = aws("AWS", "Bedrock", "Knowledge Base", width=2.5).move_to([-3.5, 0.6, 0])
            ten = VGroup(*[pcard() for _ in range(10)]).arrange(DOWN, buff=0.06).move_to([-1.4, 0.6, 0])
            ten_lab = mono("10", 30, S.WHITE).next_to(ten, UP, buff=0.12)
            pin = pcard(DATA_C, w=1.3, label="summary", size=20)
            fives = VGroup(pin, *[pcard(w=1.3) for _ in range(4)]).arrange(DOWN, buff=0.06).move_to([1.3, 0.6, 0])
            five_lab = mono("5", 30, S.WHITE).next_to(fives, UP, buff=0.12)
            pin_note = serif("reviewed summary\npinned on top", 20, DATA_C).next_to(fives, DOWN, buff=0.2)
            voice = container("voice agent", width=2.65).move_to([3.75, 0.6, 0])
            nova = aws("AWS", "Nova", "speaks", width=1.4).move_to([5.8, 0.6, 0])
            funnel = Polygon([-0.95, 1.7, 0], [-0.95, -0.5, 0], [0.55, 0.15, 0], [0.55, 1.05, 0],
                             stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY, 0.08)
            filt = sans("filters", 20, S.GREY).move_to(funnel).shift(DOWN * 0.95 + RIGHT * 0.1)
            self.play(FadeIn(q), run_time=0.5)
            vo.wait_until("retrieve asks Bedrock")
            a1 = Arrow(q.get_right(), bed.get_left(), buff=0.1, color=QUESTION_C, stroke_width=3)
            self.play(FadeIn(bed), GrowArrow(a1), run_time=0.7)
            vo.wait_until("for ten candidate passages")
            src = [c.copy().move_to(bed) for c in ten]
            self.play(LaggedStart(*[Transform(s_, t) for s_, t in zip(src, ten)], lag_ratio=0.08),
                      FadeIn(ten_lab), run_time=1.4)
            code_tag = VGroup(evidence_tag("code"), mono("max(top_k*2, 10)", 22, S.GREY)).arrange(RIGHT, buff=0.2)
            code_tag.move_to([-2.6, -1.6, 0])
            self.play(FadeIn(code_tag), run_time=0.5)
            vo.wait_until("and hands the voice model")
            self.play(FadeIn(funnel), FadeIn(filt), run_time=0.5)
            movers = VGroup(*src)
            self.play(LaggedStart(*[Transform(movers[i], fives[i + 1]) for i in range(4)], lag_ratio=0.12),
                      LaggedStart(*[FadeOut(movers[i], target_position=funnel.get_right()) for i in range(4, 10)],
                                  lag_ratio=0.05),
                      FadeIn(pin, shift=DOWN * 0.3), FadeIn(five_lab), run_time=1.5)
            self.play(FadeIn(pin_note), run_time=0.4)
            a2 = Arrow(fives.get_right(), voice.get_left(), buff=0.1, color=CODE_C, stroke_width=3)
            a3 = Arrow(voice.get_right(), nova.get_left(), buff=0.08, color=CODE_C, stroke_width=3)
            self.play(GrowArrow(a2), FadeIn(voice), run_time=0.6)
            self.play(GrowArrow(a3), FadeIn(nova), run_time=0.5)
            vo.wait_until("Episode four showed")
            see = see_chips("E4").move_to([4.8, -1.6, 0])
            self.play(FadeIn(see), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ------------------------------------------------------------- TEST30
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(q, bed, ten, ten_lab, fives, five_lab, pin_note, voice, nova, funnel, filt,
                                     a1, a2, a3, see, code_tag, *movers[:4])), run_time=0.7)
            t_head = VGroup(chip("TEST30", CAROLINE_C, size=24, fill=0.2),
                            serif("30 human-written caller questions · Caroline", 26, S.WHITE)).arrange(RIGHT, buff=0.3)
            t_head.move_to([0, 2.5, 0])
            tag = evidence_tag("notes", "TEST30_BASELINE.md").move_to([0, -2.9, 0])
            self.play(FadeTransform(head, t_head), FadeIn(tag), run_time=0.8)
            rows_spec = [("answer in the 5 Nova receives", TEST30["top5"], OK_C),
                         ("answer at rank 1", TEST30["rank1"], S.GREY),
                         ("answer first among source passages", TEST30["first_source"], QUESTION_C)]
            rows = []
            for i, (lab, n, col) in enumerate(rows_spec):
                y = 1.4 - i * 1.25
                lt = serif(lab, 24, S.WHITE)
                if lt.width > 5.5:
                    lt.scale_to_fit_width(5.5)
                lt.move_to([-6.3, y, 0], aligned_edge=LEFT)
                st = strip().move_to([2.4, y, 0])
                cnt = mono(f"{n}/30", 30, col).move_to([5.95, y, 0])
                rows.append((lt, st, cnt, n, col))
            for lt, st, cnt, n, col in rows:
                lt.set_opacity(0)
            vo.wait_until("In twenty-seven of thirty")

            def fill(row, rt):
                lt, st, cnt, n, col = row
                self.play(lt.animate.set_opacity(1), FadeIn(st), run_time=0.4)
                self.play(LaggedStart(*[c.animate.set_fill(col, 0.85) for c in st[:n]], lag_ratio=0.15),
                          FadeIn(cnt), run_time=rt)

            fill(rows[0], 1.6)
            vo.wait_until("Rank one looks bad")
            fill(rows[1], 0.9)
            vo.wait_until("but rank one is held")
            note = VGroup(serif("the curated summary holds rank 1 in 26/30, by design", 22, S.BG))
            note_bg = RoundedRectangle(width=note.width + 0.4, height=note.height + 0.25, corner_radius=0.1,
                                       stroke_width=0).set_fill(PASS_C, 0.95)
            note_bg.move_to(note)
            note_g = VGroup(note_bg, note).move_to(rows[1][1].get_center() + DOWN * 0.45)
            self.play(FadeIn(note_g, shift=LEFT * 0.6), VGroup(rows[1][0], rows[1][1], rows[1][2]).animate.set_opacity(0.35),
                      run_time=0.7)
            vo.wait_until("The fair question")
            fill(rows[2], 0.5)
            vo.wait_until("That happened in only")
            hi = SurroundingRectangle(VGroup(rows[2][0], rows[2][2]), color=QUESTION_C, buff=0.15, corner_radius=0.1)
            self.play(Create(hi), run_time=0.7)
            vo.wait_until("Retrieval mostly finds")
            cap = serif("Retrieval mostly finds the answer; ranking is the gap.", 30, QUESTION_C).move_to([0, -2.15, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ------------------------------------------------------------- a second reader re-orders
        with self.voiceover(SAY[2]) as vo:
            board = VGroup(*[m for r in rows for m in r[:3]], note_g, hi, cap, t_head, tag)
            self.play(FadeOut(board), run_time=0.7)
            # ten candidates in Bedrock's order; the answer sits at #4
            order_lab = sans("BEDROCK'S ORDER", 20, AWS_C).move_to([-4.6, 3.1, 0])
            cards = VGroup()
            for i in range(10):
                ans = i == 3
                c = pcard(OK_C if ans else S.WHITE, w=2.4, h=0.4, fill=0.25 if ans else 0.08,
                          label="answer" if ans else "passage", size=20)
                cards.add(c)
            cards.arrange(DOWN, buff=0.1).move_to([-4.6, 0.25, 0])
            ranks = VGroup(*[mono(f"#{i + 1}", 20, S.GREY).next_to(cards[i], LEFT, buff=0.15) for i in range(10)])
            self.play(FadeIn(order_lab), LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in cards], lag_ratio=0.05),
                      FadeIn(ranks), run_time=1.0)
            eye = VGroup(Triangle(color=CODE_C, fill_opacity=0.8).scale(0.13).rotate(-PI / 2),
                         sans("Nova reads #1 first", 20, CODE_C)).arrange(LEFT, buff=0.12)
            eye.next_to(cards[0], RIGHT, buff=0.15)
            self.play(FadeIn(eye, shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("A reranker is a second reader")
            scan = Rectangle(width=2.7, height=0.5, stroke_color=CODE_C, stroke_width=3).set_fill(CODE_C, 0.15)
            scan.move_to(cards[0])
            scan_lab = sans("RERANKER", 22, CODE_C).next_to(scan, RIGHT, buff=0.2)
            self.play(FadeOut(eye), FadeIn(scan), FadeIn(scan_lab), run_time=0.4)
            self.play(scan.animate.move_to(cards[9]), scan_lab.animate.next_to(cards[9], RIGHT, buff=0.35),
                      run_time=1.6, rate_func=linear)
            self.play(FadeOut(scan), FadeOut(scan_lab), run_time=0.3)
            new_order = [3, 0, 1, 2, 4, 5, 6, 7, 8, 9]
            targets = [cards[j].get_center() for j in range(10)]
            self.play(*[cards[idx].animate.move_to(targets[pos]) for pos, idx in enumerate(new_order)],
                      order_lab.animate.become(sans("NEW ORDER", 20, CODE_C).move_to(order_lab)), run_time=1.2)
            tick = label_mark(True, 0.3).next_to(cards[3], RIGHT, buff=0.2)
            self.play(Create(tick), run_time=0.4)
            # right side: why now, and why this option
            vo.wait_until("In season one")
            dial = VGroup(serif("season 1 E6's ordering dial:", 24, S.GREY),
                          serif("0 of 788 passages graded", 26, ERR_C)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            dial.move_to([-0.9, 2.3, 0], aligned_edge=LEFT)
            self.play(FadeIn(dial, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("Now Marco had labelled")
            now = serif("→ now thousands of labelled pairs", 26, OK_C).next_to(dial, DOWN, buff=0.12, aligned_edge=LEFT)
            marco = VGroup(VGroup(chip("Marco", MARCO_C, size=20, mono_font=False, fill=0.15),
                                  serif("304 LLM-written questions:", 24, S.WHITE)).arrange(RIGHT, buff=0.2),
                           serif("26 at #2–#5, the ones a reranker can fix", 24, OK_C),
                           serif("written from the passage, so easy to find;\nreal callers are not", 22, S.GREY)
                           ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            marco.next_to(now, DOWN, buff=0.4, aligned_edge=LEFT)
            self.play(FadeIn(now, shift=LEFT * 0.2), run_time=0.5)
            self.play(FadeIn(marco, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("So we chose")
            opts_head = sans("OPTIONS", 20, S.GREY)
            o1 = serif("Cohere Rerank on Bedrock", 24, S.GREY)
            o2 = serif("an LLM as reranker", 24, S.GREY)
            o3 = serif("a small cross-encoder we fine-tune", 26, CODE_C)
            opts = VGroup(opts_head, o1, o2, o3).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            opts.move_to([-0.9, 1.0, 0], aligned_edge=LEFT)
            self.play(FadeOut(VGroup(dial, now, marco), shift=UP * 0.2), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(o, shift=LEFT * 0.15) for o in opts], lag_ratio=0.2), run_time=1.0)
            ok3 = label_mark(True, 0.32).next_to(o3, RIGHT, buff=0.2)
            sub = serif("trained on our own labels,\nrun inside our own service", 22, S.GREY).next_to(
                opts, DOWN, buff=0.2, aligned_edge=LEFT)
            self.play(Create(ok3), FadeIn(sub), run_time=0.6)
            vo.wait_until("It was also the course's ask")
            obj = VGroup(milestone_stamp("M3 · objective 1", size=22),
                         serif("one serverless training run,\ntracked and reproducible", 24, S.WHITE)
                         ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            obj.next_to(sub, DOWN, buff=0.4, aligned_edge=LEFT)
            otag = evidence_tag("notes", "team-tasks/README.md").next_to(obj, DOWN, buff=0.2, aligned_edge=LEFT)
            self.play(FadeIn(obj, scale=1.1), FadeIn(otag), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ------------------------------------------------------------- quick check
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(cards, ranks, order_lab, tick, opts, ok3, sub, obj, otag)), run_time=0.6)
            qc = quick_check("Can a reranker rescue an answer\nBedrock never returned?", width=8.0, size=30)
            qc.move_to([0, 2.0, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.1), run_time=0.6)
            miss = VGroup(*[pcard(S.WHITE, w=1.0, h=0.4, label=f"#{i + 1}", size=20) for i in range(10)])
            miss.arrange(RIGHT, buff=0.12).move_to([0, 0.0, 0])
            miss_lab = serif("Bedrock's ten: the answer is not among them", 22, S.GREY).next_to(miss, DOWN, buff=0.2)
            self.play(LaggedStart(*[FadeIn(m) for m in miss], lag_ratio=0.05), FadeIn(miss_lab), run_time=0.8)
            vo.wait_until("No.")
            ans = answer_card("No. It only re-orders the ten candidates.\nTEST30's two true misses stay misses.",
                              width=8.0, size=28)
            ans.move_to(qc)
            self.play(FadeOut(qc), FadeIn(ans), run_time=0.6)
            vo.wait_until("It only re-orders")
            rng = random.Random(7)
            for _ in range(2):
                perm = list(range(10))
                rng.shuffle(perm)
                pos = [m.get_center() for m in miss]
                self.play(*[miss[i].animate.move_to(pos[perm[i]]) for i in range(10)], run_time=0.7)
            vo.wait_until("so a true miss stays a miss")
            stay = serif("still no answer in the five", 26, ERR_C).next_to(miss_lab, DOWN, buff=0.35)
            self.play(FadeIn(stay, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.8)
