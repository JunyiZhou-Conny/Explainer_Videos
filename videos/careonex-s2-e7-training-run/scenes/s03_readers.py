"""S03 · A second reader (TwoReaders).

0  Left panel "the index (bi-encoder)": the question and a passage each go through their own ORANGE Titan v2 box and
   come out as vectors in a small 2-D plane; an arc measures the angle (cosine). "fingerprinted in advance";
   RED "never meet".
1  Right panel "the reranker (cross-encoder)": the two glue into one strip [CLS] q [SEP] p [SEP], a pulse climbs six
   BLUE slabs, lines cross between question and passage tokens in every slab, one logit pops out at the top.
2  Cost: ten pairs queue through the model one pass each. WHITE model card (READ IN CODE train.py:34-36), the
   "+ our labelled pairs" arrow, the course's three dials with "weights" turning.
3  "Titan again": Bedrock's order vs Titan's re-score, bars identical; stamp "same reader, same order · +2.2 s".
   PONDER (8 s).
4  Answer card; three order columns: index = Titan again, cross-encoder different; the TEST30 titan row.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, DATA_C, ERR_C, NARRATION, OK_C, QUESTION_C, RERANK_TOY, answer_card, aws, chip,
                    course_tag, evidence_tag, mark_bad, mono, sans, serif, stamp)

SAY = NARRATION["S03"]
LEFT_X, RIGHT_X = -3.4, 3.4


def qchip(label="question", size=22):
    return chip(label, QUESTION_C, size=size, fill=0.2)


def pchip(label="passage", size=22):
    return chip(label, S.WHITE, size=size, fill=0.08)


def dial(name: str, color=S.GREY, r=0.32):
    c = Circle(radius=r, stroke_color=color, stroke_width=3)
    needle = Line(c.get_center(), c.get_center() + UP * r * 0.85, color=color, stroke_width=4)
    lab = sans(name, 20, color).next_to(c, DOWN, buff=0.1)
    g = VGroup(c, needle, lab)
    g.circle, g.needle, g.label = c, needle, lab
    return g


class TwoReaders(VoiceScene):
    def construct(self):
        # 0 ------------------------------------------------------------- the index: two separate fingerprints
        with self.voiceover(SAY[0]) as vo:
            divider = DashedLine([0, 3.2, 0], [0, -3.3, 0], color=S.GREY_DARK, dash_length=0.12)
            lt = VGroup(sans("THE INDEX", 22, AWS_C), serif("bi-encoder", 24, S.GREY)).arrange(RIGHT, buff=0.2)
            lt.move_to([LEFT_X, 3.0, 0])
            self.play(FadeIn(lt), Create(divider), run_time=0.7)
            vo.wait_until("Bedrock's index already reads")
            q = qchip().move_to([-5.6, 1.95, 0])
            p = pchip().move_to([-5.6, 0.75, 0])
            t1 = aws("AWS", "Titan v2", width=2.0).move_to([-2.5, 1.95, 0])
            t2 = aws("AWS", "Titan v2", width=2.0).move_to([-2.5, 0.75, 0])
            self.play(FadeIn(q), FadeIn(p), FadeIn(t1), FadeIn(t2), run_time=0.8)
            o = np.array([-4.6, -2.35, 0])
            ax = VGroup(Line(o + LEFT * 0.2, o + RIGHT * 3.2, color=S.GREY_DARK, stroke_width=2),
                        Line(o + DOWN * 0.2, o + UP * 1.9, color=S.GREY_DARK, stroke_width=2))
            qv_end = o + np.array([2.8, 1.0, 0])
            pv_end = o + np.array([1.7, 1.7, 0])
            vo.wait_until("Titan turns the question")
            self.play(Create(ax), run_time=0.5)
            for src, box, end, col in ((q, t1, qv_end, QUESTION_C), (p, t2, pv_end, S.WHITE)):
                ghost = src.copy()
                self.play(ghost.animate.move_to(box).scale(0.4).set_opacity(0), run_time=0.6)
                self.remove(ghost)
                self.play(Indicate(box.frame, color=AWS_C, scale_factor=1.06), run_time=0.4)
                small = Arrow(box.get_right(), box.get_right() + RIGHT * 0.9, buff=0, color=col, stroke_width=4)
                vec = Arrow(o, end, buff=0, color=col, stroke_width=5, max_tip_length_to_length_ratio=0.12)
                self.play(GrowArrow(small), run_time=0.3)
                self.play(Transform(small, vec), run_time=0.7)
                if col == QUESTION_C:
                    qv = small
                else:
                    pv = small
            fp = sans("a vector = a fingerprint", 20, S.GREY).move_to([-1.45, -2.05, 0])
            self.play(FadeIn(fp), run_time=0.4)
            vo.wait_until("and then compares them by angle")
            a_q, a_p = np.arctan2(1.0, 2.8), np.arctan2(1.7, 1.7)
            arc = Arc(radius=0.8, start_angle=a_q, angle=a_p - a_q, arc_center=o, color=S.GOLD, stroke_width=4)
            cos = sans("angle → cosine", 22, S.GOLD).move_to(o + np.array([1.7, -0.45, 0]))
            self.play(Create(arc), FadeIn(cos), run_time=0.8)
            vo.wait_until("That is fast")
            adv = VGroup(*[pchip("p", 20) for _ in range(4)]).arrange(RIGHT, buff=0.06)
            adv_lab = serif("every passage,\nin advance", 20, S.GREY)
            adv_g = VGroup(adv, adv_lab).arrange(DOWN, buff=0.08).move_to([-5.6, -0.15, 0])
            self.play(FadeOut(fp), FadeIn(adv_g, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("But the question and the passage never meet")
            gap = DashedLine(q.get_bottom(), p.get_top(), color=ERR_C, dash_length=0.06)
            x = mark_bad(0.22, ERR_C).move_to(gap)
            nm = serif("never meet", 22, ERR_C).next_to(x, RIGHT, buff=0.15)
            self.play(Create(gap), Create(x), FadeIn(nm), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ------------------------------------------------------------- the reranker reads them together
        with self.voiceover(SAY[1]) as vo:
            rt = VGroup(sans("THE RERANKER", 22, CODE_C), serif("cross-encoder", 24, S.GREY)).arrange(RIGHT, buff=0.2)
            rt.move_to([RIGHT_X, 3.0, 0])
            self.play(FadeIn(rt), run_time=0.5)
            q2 = qchip().move_to([1.6, -2.45, 0])
            p2 = pchip().move_to([5.2, -2.45, 0])
            self.play(FadeIn(q2), FadeIn(p2), run_time=0.5)
            vo.wait_until("The question and one passage are glued")
            toks = ["[CLS]", "income", "limit", "[SEP]", "$2,982", "[SEP]"]
            cols = [S.GREY, QUESTION_C, QUESTION_C, S.GREY, S.WHITE, S.GREY]
            strip = VGroup(*[mono(t, 20, c) for t, c in zip(toks, cols)]).arrange(RIGHT, buff=0.16)
            strip.move_to([RIGHT_X, -2.45, 0])
            strip_bg = RoundedRectangle(width=strip.width + 0.3, height=strip.height + 0.25, corner_radius=0.08,
                                        stroke_color=S.GREY, stroke_width=2).move_to(strip)
            self.play(ReplacementTransform(q2, VGroup(*strip[:3])), ReplacementTransform(p2, VGroup(*strip[3:])),
                      FadeIn(strip_bg), run_time=1.0)
            vo.wait_until("and pass through six layers")
            slabs = VGroup()
            for i in range(6):
                r = RoundedRectangle(width=5.7, height=0.3, corner_radius=0.06, stroke_color=CODE_C,
                                     stroke_width=2).set_fill(CODE_C, 0.12)
                r.move_to([RIGHT_X, -1.58 + i * 0.55, 0])
                slabs.add(r)
            nums = VGroup(*[mono(str(i + 1), 20, CODE_C).move_to(slabs[i].get_left() + RIGHT * 0.22)
                            for i in range(6)])
            self.play(LaggedStart(*[GrowFromCenter(s_) for s_ in slabs], lag_ratio=0.12), FadeIn(nums),
                      run_time=1.2)
            vo.wait_until("and in every layer")
            qx = [strip[1].get_x(), strip[2].get_x()]
            px = [strip[4].get_x()]
            webs = VGroup()
            for s_ in slabs:
                lines = VGroup()
                yb, yt = s_.get_bottom()[1] + 0.03, s_.get_top()[1] - 0.03
                for a in qx:
                    for b in px:
                        lines.add(Line([a, yb, 0], [b, yt, 0], color=QUESTION_C, stroke_width=1.6, stroke_opacity=0.8))
                        lines.add(Line([b, yb, 0], [a, yt, 0], color=S.WHITE, stroke_width=1.6, stroke_opacity=0.8))
                webs.add(lines)
            pulse = Rectangle(width=5.7, height=0.3, stroke_width=0).set_fill(CODE_C, 0.45).move_to(slabs[0])
            self.add(pulse)
            for i, (s_, w) in enumerate(zip(slabs, webs)):
                anims = [Create(w)]
                if i:
                    anims.append(pulse.animate.move_to(s_))
                self.play(*anims, run_time=0.45)
            tog = sans("question words look at passage words", 20, S.WHITE).move_to([RIGHT_X, -2.05 + 0.0, 0])
            tog.next_to(strip_bg, UP, buff=0.05)
            self.play(FadeOut(pulse), FadeIn(tog), run_time=0.4)
            vo.wait_until("Out comes one number")
            logit = VGroup(sans("one number, a logit:", 22, S.GREY), mono(f"{RERANK_TOY[1][1]:.2f}", 32, OK_C)
                           ).arrange(RIGHT, buff=0.2).move_to([RIGHT_X, 1.95, 0])
            up = Arrow(slabs[-1].get_top(), logit.get_bottom(), buff=0.05, color=OK_C, stroke_width=3)
            self.play(GrowArrow(up), FadeIn(logit, scale=1.3), run_time=0.7)
            vo.wait_until("It is like interviewing")
            room = serif("same room, not two CVs compared", 22, S.GREY).move_to([RIGHT_X, 2.45, 0])
            self.play(FadeIn(room, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ------------------------------------------------------------- slower, so only the shortlist; not from scratch
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
            model = RoundedRectangle(width=1.9, height=0.8, corner_radius=0.12, stroke_color=CODE_C,
                                     stroke_width=3).set_fill(CODE_C, 0.15).move_to([0.9, 2.5, 0])
            model_l = mono("MiniLM", 24, S.WHITE).move_to(model)
            pairs = VGroup()
            for i in range(10):
                pr = VGroup(Square(0.22, stroke_width=0).set_fill(QUESTION_C, 0.9),
                            Square(0.22, stroke_width=0).set_fill(S.WHITE, 0.9)).arrange(RIGHT, buff=0.03)
                pairs.add(pr)
            pairs.arrange(RIGHT, buff=0.15).move_to([-3.4, 2.5, 0])
            q_lab = sans("10 (question, passage) pairs", 20, S.GREY).next_to(pairs, UP, buff=0.12)
            counter_v = ValueTracker(0)
            counter = mono("passes: 0", 24, CODE_C).move_to([3.6, 2.5, 0], aligned_edge=LEFT)
            counter.add_updater(lambda m: m.become(
                mono(f"passes: {int(counter_v.get_value())}", 24, CODE_C).move_to([3.0, 2.5, 0], aligned_edge=LEFT)))
            self.play(FadeIn(pairs), FadeIn(q_lab), FadeIn(model), FadeIn(model_l), FadeIn(counter), run_time=0.7)
            vo.wait_until("one full pass through the model")
            for i in range(9, -1, -1):
                pr = pairs[i]
                self.play(pr.animate.move_to(model).scale(0.3).set_opacity(0), counter_v.animate.set_value(10 - i),
                          run_time=0.22, rate_func=linear)
            vo.wait_until("so it only reads the shortlist")
            note = serif("one forward pass per pair → only for a short list (10)", 24, S.WHITE).move_to([0, 1.6, 0])
            self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("And we did not start from scratch")
            card = VGroup(mono("cross-encoder/ms-marco-MiniLM-L6-v2", 24, S.WHITE),
                          mono("revision 233902d2…", 22, S.GREY),
                          mono("22,714,113 parameters · Apache-2.0", 22, S.WHITE),
                          serif("pre-trained on MS MARCO (Bing search questions)", 24, S.WHITE)
                          ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            card_bg = RoundedRectangle(width=card.width + 0.5, height=card.height + 0.4, corner_radius=0.12,
                                       stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            card_bg.move_to(card)
            mcard = VGroup(card_bg, card).move_to([-2.2, 0.0, 0])
            ctag = evidence_tag("code", "train.py").next_to(mcard, DOWN, buff=0.15, aligned_edge=LEFT)
            vo.wait_until("We took a small public model")
            self.play(FadeIn(mcard, shift=UP * 0.1), FadeIn(ctag), run_time=0.8)
            vo.wait_until("and taught it our documents")
            ours = chip("+ our labelled pairs", DATA_C, size=22, fill=0.2).move_to([4.6, 0.0, 0])
            arr = Arrow(ours.get_left(), mcard.get_right(), buff=0.1, color=DATA_C, stroke_width=4)
            ft = sans("fine-tune", 20, DATA_C).next_to(arr, UP, buff=0.06)
            self.play(FadeIn(ours, shift=LEFT * 0.2), GrowArrow(arr), FadeIn(ft), run_time=0.8)
            self.play(card_bg.animate.set_stroke(CODE_C, 3), run_time=0.4)
            vo.wait_until("That is the course's weights dial")
            dials = VGroup(dial("prompt"), dial("context"), dial("weights")).arrange(RIGHT, buff=0.6)
            dials.move_to([-3.4, -2.35, 0])
            ct = course_tag("AC215 L8 01:43 · three dials").move_to([2.6, -2.35, 0])
            self.play(FadeIn(dials), FadeIn(ct), run_time=0.6)
            w = dials[2]
            self.play(w.circle.animate.set_stroke(CODE_C), w.label.animate.set_color(CODE_C),
                      Rotate(w.needle, -PI / 3, about_point=w.circle.get_center()), run_time=1.0)
            small = serif("turned on a very small model", 22, CODE_C).next_to(w, RIGHT, buff=0.3).shift(UP * 0.15)
            ct.generate_target()
            ct.target.next_to(small, RIGHT, buff=0.4)
            if ct.target.get_right()[0] > 6.5:
                ct.target.shift(LEFT * (ct.target.get_right()[0] - 6.5))
            self.play(FadeIn(small), MoveToTarget(ct), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ------------------------------------------------------------- Titan again: nothing moves
        with self.voiceover(SAY[3]) as vo:
            counter.clear_updaters()
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
            head = VGroup(sans("THE CHEAP IDEA", 22, QUESTION_C),
                          serif("re-score the ten candidates with Titan embeddings", 26, S.WHITE)
                          ).arrange(RIGHT, buff=0.3).move_to([0, 3.0, 0])
            self.play(FadeIn(head), run_time=0.6)
            vals = [0.92, 0.86, 0.8, 0.74, 0.69, 0.63, 0.57, 0.5, 0.44, 0.38]

            def column(x, color, title_s):
                bars = VGroup()
                for i, v in enumerate(vals):
                    b = Rectangle(width=3.6 * v, height=0.26, stroke_width=0).set_fill(color, 0.8)
                    b.move_to([x - 1.8 + b.width / 2, 1.9 - i * 0.4, 0])
                    bars.add(b)
                labs = VGroup(*[mono(f"#{i + 1}", 20, S.GREY).next_to(bars[i], LEFT, buff=0.15)
                                .align_to([x - 2.25, 0, 0], RIGHT) for i in range(10)])
                ids = VGroup(*[mono(f"p{k}", 20, S.BG).move_to(bars[i].get_left() + RIGHT * 0.3)
                               for i, k in enumerate([3, 7, 1, 9, 4, 2, 8, 5, 10, 6])])
                tt = sans(title_s, 20, color).move_to([x, 2.35, 0])
                return VGroup(tt, bars, labs, ids)

            colA = column(-3.3, AWS_C, "BEDROCK'S ORDER")
            vo.wait_until("Before training anything")
            self.play(FadeIn(colA), run_time=0.8)
            vo.wait_until("re-score the ten candidates")
            colB = column(3.4, AWS_C, "TITAN RE-SCORE")
            sweep = Arrow([-0.6, 2.35, 0], [1.8, 2.35, 0], buff=0, color=AWS_C, stroke_width=4)
            sweep_l = sans("Titan v2", 20, AWS_C).next_to(sweep, UP, buff=0.08)
            self.play(GrowArrow(sweep), FadeIn(sweep_l), run_time=0.5)
            self.play(TransformFromCopy(colA[1], colB[1]), TransformFromCopy(colA[3], colB[3]),
                      FadeIn(colB[0]), FadeIn(colB[2]), run_time=1.4)
            vo.wait_until("nothing moved")
            links = VGroup(*[DashedLine(colA[1][i].get_right() + RIGHT * 0.05, colB[1][i].get_left() + LEFT * 0.55,
                                        color=S.GREY, dash_length=0.06, stroke_width=1.5) for i in range(10)])
            self.play(Create(links), run_time=0.8)
            vo.wait_until("The same answers in the top five")
            rows = VGroup(serif("same answers in the top 5", 22, S.WHITE),
                          serif("same 5 at rank 1", 22, S.WHITE)).arrange(RIGHT, buff=0.6).move_to([0, -2.35, 0])
            self.play(FadeIn(rows), run_time=0.6)
            vo.wait_until("and two seconds slower")
            st = stamp("same reader, same order · +2.2 s", ERR_C, size=20, angle=0.08).move_to([3.3, -0.2, 0])
            st_bg = st[0].copy().set_stroke(width=0).set_fill(S.BG, 0.95)
            st = VGroup(st_bg, st)
            self.play(FadeIn(st, scale=1.4), run_time=0.6)
            ntag = evidence_tag("notes", "TEST30_BASELINE.md").move_to([0, -3.0, 0])
            self.play(FadeIn(ntag), run_time=0.4)
            vo.wait_until("Why?")
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
        card_p = pause_and_ponder(self, "Why does re-scoring with Titan embeddings\nchange nothing?", seconds=8)

        # 4 ------------------------------------------------------------- the answer
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(card_p), run_time=0.5)
            ans = answer_card("The index already reads with Titan.\nA reranker must read differently.", width=8.0,
                              size=30).move_to([0, 2.45, 0])
            self.play(FadeIn(ans, shift=DOWN * 0.1), run_time=0.6)
            base = ["p3", "p7", "p1", "p9", "p4"]
            ce = ["p7", "p3", "p9", "p1", "p4"]

            def ocol(ids, color, title_s, x, hi=None):
                cells = VGroup(*[chip(t, OK_C if t == hi else color, size=20, fill=0.15) for t in ids]
                               ).arrange(DOWN, buff=0.1)
                tt = sans(title_s, 20, color)
                g = VGroup(tt, cells).arrange(DOWN, buff=0.2).move_to([x, -0.35, 0])
                g.cells = cells
                return g

            A = ocol(base, AWS_C, "INDEX (TITAN)", -4.3, hi="p7")
            vo.wait_until("Asking the same reader again")
            B = ocol(base, AWS_C, "TITAN AGAIN", -1.2, hi="p7")
            eq = mono("=", 40, S.WHITE).move_to([-2.75, -0.5, 0])
            self.play(FadeIn(A), run_time=0.5)
            self.play(TransformFromCopy(A, B), FadeIn(eq), run_time=0.9)
            vo.wait_until("A reranker has to read differently")
            C = ocol(base, CODE_C, "CROSS-ENCODER", 3.6, hi="p7")
            neq = mono("≠", 40, CODE_C).move_to([1.2, -0.5, 0])
            self.play(TransformFromCopy(B, C), FadeIn(neq), run_time=0.8)
            tgt = [C.cells[base.index(t)].get_center() for t in base]
            self.play(*[C.cells[base.index(t)].animate.move_to(tgt[k]) for k, t in enumerate(ce)], run_time=0.9)
            row = mono("titan: 27/30 in the top 5 · 5/30 at rank 1 · identical to no reranker · +2.2 s", 20,
                       S.GREY).move_to([0, -2.75, 0])
            self.play(FadeIn(row), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
