"""S08 · Speakable, sorted, with a sticky note (V-E4c SpeakableSorter).

Five GREEN cards on a workbench inside `web` (the careonex_voice LIBRARY), a ghost row above keeps retrieve's
order. Move 1 clean (retrieval.py:110-122: bin, cap 6). Move 2 speakable (passages.py:57-82): the real unit-test
Markdown and table through a press (MEASURED); a '|' title loses its publisher (retrieval.py:189-198). Move 3
sort (retrieval.py:57-67): County Offices (08-11) jumps over the MLTSS guidance (04-10); the pinned curated
cards are lifted to the front -> the voice order (MEASURED), P3 answered. Stamps + the delivery_order toy
(MEASURED). Contrast card (prefer_latest vs delivery_order) + INFERRED gap. The guidance sticky note
(2,376 characters, MEASURED), three phrases highlighted, the code-appended caller-facts line. Quick check q6b.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CARD_C, ERR_C, GUIDANCE_CHARS, GUIDANCE_PHRASES, GUIDANCE_TAIL, LIB_C, LINE_C, NARRATION,
                    NOTE_C, PASSAGES, QUESTION_C, RETRIEVE_ORDER, SCRATCH, TABLE_SENTENCE, TRACKER_STOPS, TRAY_C,
                    VOICE_ORDER, WEB_C, answer_card, chip, corner_label, inferred, measured, mono, pushpin,
                    quick_check, sans, serif, source_tag, stamp, token)

SAY = NARRATION["S08"]

TITLES = {"cur_mltss": "curated\nMLTSS", "cur_jacc": "curated\nJACC", "guidance": "MLTSS\nGuidance",
          "county": "County Offices\non Aging", "brochure": "JACC\nbrochure"}
XS = [-5.2, -2.6, 0.0, 2.6, 5.2]
BENCH_Y = 0.05
GHOST_Y = 1.95


def tracker(active=None):
    chips = []
    for i, name in enumerate(TRACKER_STOPS):
        on = i == active
        t = serif(name, 20)
        bg = RoundedRectangle(width=t.width + 0.2, height=t.height + 0.2, corner_radius=0.1,
                              stroke_color=LINE_C if on else S.GREY_DARK, stroke_width=2)
        bg.set_fill(LINE_C if on else S.GREY_DARK, 0.35 if on else 0.08)
        t.move_to(bg)
        chips.append(VGroup(bg, t))
    row = VGroup(*chips).arrange(RIGHT, buff=0.08)
    row.move_to([0, 3.6 - 0.05 - row.height / 2, 0])
    return row


def vcard(key, width=2.5, height=1.2, color=CARD_C):
    """A GREEN folded-corner card for one scratch passage: two-line title (22 pt), date (20 pt), pushpin if curated."""
    _, date, cur = PASSAGES[key]
    w, h, f = width, height, 0.2
    page = Polygon([-w / 2, h / 2, 0], [w / 2 - f, h / 2, 0], [w / 2, h / 2 - f, 0], [w / 2, -h / 2, 0],
                   [-w / 2, -h / 2, 0], stroke_color=color, stroke_width=2).set_fill(color, 0.15)
    under = page.copy().set_stroke(width=0).set_fill(S.BG, 1)
    t = serif(TITLES[key], 21, line_spacing=0.8)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    rows = [t]
    d = None
    if date:
        d = mono(date, 20, S.GREY)
        rows.append(d)
    inner = VGroup(*rows).arrange(DOWN, buff=0.08).move_to(page)
    g = VGroup(under, page, inner)
    g.page, g.title, g.date, g.pin = page, t, d, None
    if cur:
        p = pushpin(radius=0.09).move_to(page.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.02)
        g.add(p)
        g.pin = p
    g.key = key
    return g


def panel(lines, size=20, border=S.GREY_DARK, t2c=None, color=S.WHITE, buff=0.08):
    rows = VGroup(*[Text(ln, font="DejaVu Sans Mono", font_size=size, color=color,
                         t2c={k: v for k, v in (t2c or {}).items() if k in ln}) for ln in lines])
    rows.arrange(DOWN, buff=buff, aligned_edge=LEFT)
    bg = RoundedRectangle(width=rows.width + 0.45, height=rows.height + 0.36, corner_radius=0.12,
                          stroke_color=border, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def letter_chip(name, sub=None, color=CARD_C, pinned=False):
    t = mono(name, 26)
    inner = VGroup(t)
    if sub:
        inner.add(mono(sub, 20, S.GREY))
    inner.arrange(DOWN, buff=0.04)
    bg = RoundedRectangle(width=1.75, height=inner.height + 0.25, corner_radius=0.1, stroke_color=color,
                          stroke_width=2).set_fill(color, 0.15)
    bg.move_to(inner)
    g = VGroup(bg, inner)
    if pinned:
        g.add(pushpin(radius=0.07).move_to(bg.get_corner(UL) + RIGHT * 0.18))
    return g


class SpeakableSorter(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.trk = tracker(6)
        keep = [self.trk]

        # 0 ------------------------------------------------------------ cards arrive at the workbench
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.5)
            bench = RoundedRectangle(width=13.0, height=1.75, corner_radius=0.15, stroke_color=LIB_C,
                                     stroke_width=2.5).set_fill(LIB_C, 0.05).move_to([0, BENCH_Y - 0.12, 0])
            blab = VGroup(sans("LIBRARY", 20, LIB_C), mono("careonex_voice", 22),
                          serif("workbench inside web", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            blab.next_to(bench, DOWN, buff=0.1).align_to(bench, LEFT).shift(RIGHT * 0.1)
            self.play(FadeIn(bench), FadeIn(blab), run_time=0.6)
            ghosts = VGroup(*[vcard(k) for k in RETRIEVE_ORDER])
            for g, x in zip(ghosts, XS):
                g.move_to([x, GHOST_Y, 0])
            ghosts.set_opacity(0.3)
            glab = serif("retrieve's order (ghost row)", 20, S.GREY).move_to([0, GHOST_Y + 0.82, 0])
            cards = {k: vcard(k) for k in RETRIEVE_ORDER}
            for k, x in zip(RETRIEVE_ORDER, XS):
                cards[k].move_to([x, BENCH_Y, 0])
            # the five cards fly down from the ghost slots onto the bench
            self.play(LaggedStart(*[FadeIn(cards[k], shift=DOWN * 1.2) for k in RETRIEVE_ORDER], lag_ratio=0.15),
                      run_time=1.4)
            self.play(FadeIn(ghosts), FadeIn(glab), run_time=0.6)
            vo.wait_until("Nova reads aloud")
            nova = chip("Nova reads aloud whatever it is given", LINE_C, size=22, mono_font=False)
            nova.move_to([0, -2.0, 0])
            self.play(FadeIn(nova, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("So the voice side")
            moves = VGroup(*[chip(s, LIB_C, size=22, mono_font=False)
                             for s in ("1 · clean", "2 · speakable", "3 · sort")]).arrange(RIGHT, buff=0.4)
            moves.move_to([0, -2.85, 0])
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in moves], lag_ratio=0.3), run_time=1.0)
            self.wait(0.3)
            self.play(FadeOut(nova), FadeOut(moves), run_time=0.4)

        # 1 ------------------------------------------------------------ move 1: clean (bin, cap 6)
        with self.voiceover(SAY[1]) as vo:
            head = VGroup(serif("Move 1 · clean", 26, LIB_C), mono("retrieval.py:110-122", 20, S.GREY))
            head.arrange(RIGHT, buff=0.3).move_to([-3.2, -1.75, 0])
            self.play(FadeIn(head), run_time=0.4)
            # a scanner sweeps the bench
            scan = Line([0, BENCH_Y + 0.75, 0], [0, BENCH_Y - 0.75, 0], color=QUESTION_C, stroke_width=4)
            scan.move_to([-6.5, BENCH_Y, 0])
            self.play(FadeIn(scan), run_time=0.2)
            self.play(scan.animate.move_to([6.5, BENCH_Y, 0]), run_time=1.6, rate_func=linear)
            self.play(FadeOut(scan), run_time=0.2)
            bin_ = Polygon([-0.45, 0.35, 0], [0.45, 0.35, 0], [0.33, -0.35, 0], [-0.33, -0.35, 0],
                           stroke_color=ERR_C, stroke_width=2.5).set_fill(ERR_C, 0.08)
            lid = Line([-0.55, 0.42, 0], [0.55, 0.42, 0], color=ERR_C, stroke_width=3)
            binl = serif("blanks · duplicates: none here", 22, S.GREY)
            bing = VGroup(VGroup(bin_, lid), binl).arrange(RIGHT, buff=0.25).move_to([-3.2, -2.75, 0])
            vo.wait_until("Blank cards")
            self.play(FadeIn(bing), run_time=0.5)
            self.play(Wiggle(VGroup(bin_, lid)), run_time=0.7)
            vo.wait_until("at most six")
            slots = VGroup(*[RoundedRectangle(width=0.42, height=0.6, corner_radius=0.05, stroke_color=CARD_C,
                                              stroke_width=2) for _ in range(6)]).arrange(RIGHT, buff=0.1)
            slots.move_to([3.6, -2.3, 0])
            gl = mono("≤ 6  ·  [:6]", 22, CARD_C).next_to(slots, UP, buff=0.12)
            self.play(FadeIn(slots), FadeIn(gl), run_time=0.4)
            self.play(LaggedStart(*[s.animate.set_fill(CARD_C, 0.6) for s in slots[:5]], lag_ratio=0.15),
                      run_time=0.9)
            vo.wait_until("one more than")
            extra = serif("asked top_k 5 · one spare slot", 22, S.GREY).next_to(slots, DOWN, buff=0.15)
            self.play(Indicate(slots[5], color=QUESTION_C, scale_factor=1.3), FadeIn(extra), run_time=0.8)
            self.wait(vo.remaining(0.2) * 0.6)
            self.play(FadeOut(head), FadeOut(bing), FadeOut(slots), FadeOut(gl), FadeOut(extra), run_time=0.4)

        # 2 ------------------------------------------------------------ move 2: speakable (the press)
        with self.voiceover(SAY[2]) as vo:
            card = cards["brochure"]
            others = [cards[k] for k in RETRIEVE_ORDER if k != "brochure"]
            stage = VGroup(ghosts, glab, bench, blab, *others)
            self.play(FadeOut(stage), card.animate.move_to([0, 1.2, 0]), run_time=0.7)
            md_lines = ["## **How to Apply**",
                        "- Who: age **21 or older**, needs …",
                        "- Income limit 2026: $2,982 …<br>Income …",
                        "1. Call [member services](https://…) on …",
                        "|Program|Age|Income limit 2026|",
                        "|---|---|---|",
                        "|JACC|60+|$4,855/mo|"]
            md = panel(md_lines, size=20, border=CARD_C,
                       t2c={"##": ERR_C, "**": ERR_C, "<br>": ERR_C, "(https://…)": ERR_C, "[": ERR_C, "]": ERR_C,
                            "|": ERR_C, "- ": ERR_C, "1. ": ERR_C, "---": ERR_C})
            md.move_to([-6.4 + md.width / 2, 1.05, 0])
            mdl = VGroup(sans("MARKDOWN", 20, CARD_C), serif("the unit test's own inputs", 20, S.GREY))
            mdl.arrange(RIGHT, buff=0.2).next_to(md, UP, buff=0.1).align_to(md, LEFT)
            # flip the card: squash it, the Markdown panel opens in its place
            self.play(card.animate.stretch(0.02, 0), run_time=0.35)
            self.play(ReplacementTransform(card, md.bg), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in md.rows], lag_ratio=0.1), FadeIn(mdl),
                      run_time=1.0)
            self.add(md)
            ref = VGroup(mono("passages.py:57-82", 20, S.GREY), source_tag("measured")).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT)
            ref.move_to([4.6, 1.9, 0])
            st = stamp("10-08", "Caroline", "speakable passages").move_to([3.95, 0.95, 0])
            self.play(FadeIn(ref), FadeIn(st), run_time=0.5)
            # the press
            press = RoundedRectangle(width=3.6, height=0.5, corner_radius=0.08, stroke_color=LIB_C,
                                     stroke_width=2.5).set_fill(LIB_C, 0.2)
            pl = mono("speakable_passage()", 20).move_to(press)
            pg = VGroup(press, pl).move_to([4.4, -0.15, 0])
            out_lines = ["How to Apply", "Who: age 21 or older, needs …",
                         "Income limit 2026: $2,982 … Income …", "1) Call member services on …"]
            out = panel(out_lines, size=20, border=LIB_C)
            out.move_to([-6.4 + out.width / 2, -1.85, 0])
            tbl = mono(TABLE_SENTENCE, 22, QUESTION_C).move_to([0, -3.25, 0])
            vo.wait_until("Markdown is stripped")
            self.play(FadeIn(pg), run_time=0.4)
            tok = token(LIB_C).move_to(md.bg.get_right())
            self.play(FadeIn(tok), run_time=0.2)
            self.play(MoveAlongPath(tok, Line(md.bg.get_right(), press.get_top())), run_time=0.5)
            self.play(MoveAlongPath(tok, Line(press.get_bottom(), out.bg.get_right() + UP * 0.2)), run_time=0.5)
            self.play(FadeOut(tok), FadeIn(out.bg), run_time=0.2)
            for i in range(4):
                self.play(TransformFromCopy(md.rows[i], out.rows[i]), run_time=0.45)
            self.add(out)
            vo.wait_until("A table becomes")
            trows = VGroup(*md.rows[4:7])
            self.play(Circumscribe(trows, color=QUESTION_C), run_time=0.8)
            self.play(TransformFromCopy(trows, tbl), run_time=1.0)
            vo.wait_until("And publisher names")
            self.play(FadeOut(md), FadeOut(mdl), FadeOut(out), FadeOut(pg), FadeOut(st), run_time=0.5)
            tline = mono('title: "MLTSS | Division of Medical Assistance and Health Services"', 20)
            tline.move_to([0, 0.9, 0])
            short = mono('document: "MLTSS"', 22, CARD_C).move_to([0, -0.4, 0])
            tref = mono("retrieval.py:189-198 · _spoken_title", 20, S.GREY).next_to(short, DOWN, buff=0.25)
            self.play(FadeIn(tline, shift=UP * 0.1), run_time=0.6)
            strike_ = Line(tline.get_left() + RIGHT * 2.35, tline.get_right() + LEFT * 0.15, color=ERR_C,
                           stroke_width=4)
            self.play(Create(strike_), run_time=0.6)
            self.play(TransformFromCopy(tline, short), FadeIn(tref), run_time=0.8)
            vo.wait_until("because Nova once announced")
            q = serif('"was spoken as the office that decides"', 24, ERR_C).move_to([0, -2.1, 0])
            self.play(FadeIn(q, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining(0.2) * 0.7)
            self.play(FadeOut(VGroup(tline, strike_, short, tref, q, tbl, ref)), run_time=0.5)

        # 3 ------------------------------------------------------------ move 3: sort by date, newest first
        with self.voiceover(SAY[3]) as vo:
            cards["brochure"] = vcard("brochure").move_to([XS[4], BENCH_Y, 0])
            others = [cards[k] for k in RETRIEVE_ORDER if k != "brochure"]
            self.play(FadeIn(ghosts), FadeIn(glab), FadeIn(bench), FadeIn(blab), *[FadeIn(c) for c in others],
                      FadeIn(cards["brochure"]), run_time=0.7)
            head = VGroup(serif("Move 3 · sort", 26, LIB_C), mono("retrieval.py:57-67 · delivery_order", 20, S.GREY))
            head.arrange(RIGHT, buff=0.3).move_to([0, -1.75, 0])
            vo.wait_until("With the reranker off")
            off = chip("rerank: off", LIB_C, size=20, mono_font=False).move_to([0, -2.4, 0])
            self.play(FadeIn(head), FadeIn(off), run_time=0.5)
            vo.wait_until("re-sorts the cards")
            # the pinned cards step aside; the dated cards slide left onto a date ruler
            hold = [cards["cur_mltss"], cards["cur_jacc"]]
            self.play(hold[0].animate.move_to([XS[3], -2.75, 0]),
                      hold[1].animate.move_to([XS[4], -2.75, 0]),
                      FadeOut(off), FadeOut(head), run_time=0.8)
            hl = serif("pinned · wait", 20, S.GREY).next_to(VGroup(*hold), LEFT, buff=0.25)
            self.play(cards["guidance"].animate.move_to([XS[0], BENCH_Y, 0]),
                      cards["county"].animate.move_to([XS[1], BENCH_Y, 0]),
                      cards["brochure"].animate.move_to([XS[2], BENCH_Y, 0]), FadeIn(hl), run_time=0.8)
            ruler = Arrow([XS[0] - 1.1, -1.6, 0], [XS[2] + 1.6, -1.6, 0], buff=0, color=S.GREY, stroke_width=2,
                          max_tip_length_to_length_ratio=0.04)
            rl = VGroup(serif("newest", 22, QUESTION_C), serif("effective_date", 20, S.GREY),
                        serif("older", 22, S.GREY)).arrange(RIGHT, buff=1.2)
            rl.next_to(ruler, DOWN, buff=0.1)
            self.play(Create(ruler), FadeIn(rl), run_time=0.6)
            vo.wait_until("Bedrock's relevance order")
            self.play(Indicate(ghosts, color=S.GREY, scale_factor=1.02), run_time=0.8)
            vo.wait_until("the County Offices on Aging page")
            g, c = cards["guidance"], cards["county"]
            self.play(c.animate(path_arc=-PI * 0.7).move_to([XS[0], BENCH_Y, 0]),
                      g.animate(path_arc=-PI * 0.7).move_to([XS[1], BENCH_Y, 0]), run_time=1.4)
            vo.wait_until("dated August")
            self.play(Indicate(c.date, color=QUESTION_C, scale_factor=1.3), run_time=0.7)
            vo.wait_until("from April")
            self.play(Indicate(g.date, color=QUESTION_C, scale_factor=1.3), run_time=0.7)
            vo.wait_until("the passage that holds")
            fig = chip("$2,982", QUESTION_C, size=22).set_z_index(6)
            fig.move_to(g.get_top() + UP * 0.32)
            self.play(FadeIn(fig, scale=1.3), run_time=0.5)
            self.fig, self.hl, self.ruler, self.rl = fig, hl, ruler, rl

        # 4 ------------------------------------------------------------ pins to the front; P3 answered
        with self.voiceover(SAY[4]) as vo:
            dated = [cards["county"], cards["guidance"], cards["brochure"]]
            self.play(FadeOut(self.hl), FadeOut(self.ruler), FadeOut(self.rl), FadeOut(self.fig), run_time=0.4)
            self.play(*[d.animate.move_to([x, BENCH_Y, 0]) for d, x in zip(dated, XS[2:])], run_time=0.8)
            self.play(hold[0].animate(path_arc=PI * 0.4).move_to([XS[0], BENCH_Y, 0]),
                      hold[1].animate(path_arc=PI * 0.4).move_to([XS[1], BENCH_Y, 0]), run_time=1.2)
            self.play(*[Indicate(h.pin, color=NOTE_C, scale_factor=1.8) for h in hold], run_time=0.6)
            fin = VGroup(serif("what Nova hears", 22, QUESTION_C), measured(), corner_label(SCRATCH))
            fin.arrange(RIGHT, buff=0.25).move_to([0, -1.75, 0])
            self.play(FadeIn(fin), run_time=0.5)
            vo.wait_until("the answer to the puzzle")
            p3 = answer_card("Something else: newest date first, the reviewed summary in front.", width=11.0)
            p3.move_to([0, -2.85, 0])
            self.play(FadeIn(p3, shift=UP * 0.1), run_time=0.7)

        # 5 ------------------------------------------------------------ stamps + the delivery_order toy
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage(keep=keep)
            s1 = stamp("10-04", "Nadir", "newest first (d88d328)")
            s2 = stamp("11-11", "Helen", "keep the reranker's order when it ran (c2268a0)")
            toyh = VGroup(serif("toy · delivery_order", 24), measured()).arrange(RIGHT, buff=0.25)
            toyh.move_to([0, 2.45, 0])
            names = [("a", "2024", False), ("b", "2025", False), ("c", "2026-03", False), ("d", "preferred", True)]
            inp = VGroup(*[letter_chip(n, s, pinned=p) for n, s, p in names]).arrange(RIGHT, buff=0.25)
            il = serif("Bedrock's order", 22, S.GREY)
            row0 = VGroup(il, inp).arrange(RIGHT, buff=0.4).move_to([0, 1.45, 0])
            self.play(FadeIn(toyh), FadeIn(row0), run_time=0.7)

            def reorder(order, y, label):
                lab = serif(label, 22, S.GREY)
                lab.move_to([il.get_right()[0] - lab.width / 2, y, 0])
                idx = {n: i for i, (n, _, _) in enumerate(names)}
                copies = []
                for slot, n in enumerate(order):
                    cpy = inp[idx[n]].copy()
                    copies.append((cpy, np.array([inp[slot][0].get_center()[0], y, 0])))
                return lab, copies

            vo.wait_until("October 4")
            s1.move_to([0, -2.3, 0])
            lab1, cp1 = reorder(["d", "c", "b", "a"], 0.35, "not reranked")
            self.play(FadeIn(s1, shift=UP * 0.1), FadeIn(lab1), run_time=0.5)
            self.play(*[cp.animate.move_to(p) for cp, p in cp1], run_time=1.2)
            vo.wait_until("Since November 11")
            s2.move_to([0, -3.0, 0])
            lab2, cp2 = reorder(["d", "a", "b", "c"], -0.75, "reranked")
            self.play(FadeIn(s2, shift=UP * 0.1), FadeIn(lab2), run_time=0.5)
            self.play(*[cp.animate.move_to(p) for cp, p in cp2], run_time=1.2)
            kept = serif("the reranker's order kept · d still first", 20, LIB_C)
            kept.next_to(VGroup(*[c for c, _ in cp2]), RIGHT, buff=0.3)
            if kept.get_right()[0] > 6.5:
                kept.next_to(VGroup(*[c for c, _ in cp2]), DOWN, buff=0.12)
            self.play(FadeIn(kept), run_time=0.4)
            self.wait(vo.remaining(0.2) * 0.5)

        # 6 ------------------------------------------------------------ two "prefer the latest" rules
        with self.voiceover(SAY[6]) as vo:
            self.clear_stage(keep=keep)
            q = serif("Why two “prefer the latest” rules, in two services?", 30, QUESTION_C).move_to([0, 2.5, 0])
            self.play(FadeIn(q), run_time=0.6)

            def col(head, name, body, color, x):
                h = VGroup(sans(head, 20, color), mono(name, 24)).arrange(DOWN, buff=0.08)
                b = serif(body, 22)
                inner = VGroup(h, b).arrange(DOWN, buff=0.2)
                bg = RoundedRectangle(width=5.8, height=inner.height + 0.5, corner_radius=0.14, stroke_color=color,
                                      stroke_width=2.5).set_fill(color, 0.06)
                inner.move_to(bg)
                return VGroup(bg, inner).move_to([x, 0.85, 0])

            left = col("RETRIEVE", "prefer_latest", "which figures are allowed\nolder ones withheld", WEB_C, -3.2)
            right = col("VOICE", "delivery_order", "in what order the survivors are read\nnewest first", LIB_C, 3.2)
            vo.wait_until("Retrieve's rule decides")
            self.play(FadeIn(left, shift=UP * 0.1), run_time=0.6)
            # a tray: the older figure slides out of the left column
            tray = RoundedRectangle(width=2.6, height=0.55, corner_radius=0.08, stroke_color=TRAY_C,
                                    stroke_width=2).set_fill(TRAY_C, 0.15).move_to([-3.2, -1.0, 0])
            trl = mono("superseded", 20, TRAY_C).move_to(tray)
            old = chip("2025 figure", TRAY_C, size=20, mono_font=False).move_to([-3.2, 0.3, 0])
            self.play(FadeIn(tray), FadeIn(trl), run_time=0.3)
            self.play(FadeIn(old, scale=0.8), run_time=0.3)
            self.play(old.animate.move_to(tray.get_center() + RIGHT * 2.2), run_time=0.7)
            vo.wait_until("The voice rule decides")
            self.play(FadeIn(right, shift=UP * 0.1), run_time=0.6)
            three = VGroup(*[RoundedRectangle(width=0.5, height=0.55, corner_radius=0.05, stroke_color=CARD_C,
                                              stroke_width=2).set_fill(CARD_C, 0.3) for _ in range(3)])
            three.arrange(RIGHT, buff=0.12).move_to([3.2, -1.0, 0])
            self.play(FadeIn(three), run_time=0.3)
            self.play(three[2].animate(path_arc=-PI * 0.8).move_to(three[0].get_center()),
                      three[0].animate(path_arc=-PI * 0.8).move_to(three[2].get_center()), run_time=0.8)
            vo.wait_until("Both were written before")
            both = chip("both from day one, 10-04 · the reranker came later", S.GREY, size=22, mono_font=False)
            both.move_to([0, -1.85, 0])
            self.play(FadeIn(both, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Nobody has measured it")
            inf = inferred("rerank off: the $2,982 passage can fall below a county page · unmeasured")
            if inf.width > 12.8:
                inf.scale_to_fit_width(12.8)
            inf.move_to([0, -2.6, 0])
            self.play(FadeIn(inf, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("That's a job")
            ev = chip("try it in evaluation/", QUESTION_C, size=22).move_to([0, -3.25, 0])
            self.play(FadeIn(ev, scale=1.1), run_time=0.5)

        # 7 ------------------------------------------------------------ the guidance sticky note
        with self.voiceover(SAY[7]) as vo:
            self.clear_stage(keep=keep)
            stack = VGroup(*[vcard(k, width=2.4) for k in reversed(VOICE_ORDER)])   # first card on top
            for i, c in enumerate(stack):
                c.move_to([-5.3 + i * 0.12, 0.25 - i * 0.12, 0])
                if i < len(stack) - 1:          # only the top card's face shows
                    c[2].set_opacity(0)
                    if c.pin is not None:
                        c.pin.set_opacity(0)
            stack_l = serif("the five shaped cards", 20, S.GREY).next_to(stack, DOWN, buff=0.15)
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in stack], lag_ratio=0.12), FadeIn(stack_l),
                      run_time=0.9)
            p1, p2, p3 = GUIDANCE_PHRASES
            note_rows = ["…", p1, "…", "use the passage marked preferred … otherwise …",
                         "… the latest year, and say the year", "…", "Never say 'not eligible' … say who decides …",
                         "… offer the callback", "…"]
            rows = VGroup(*[serif(t, 22, S.BG) for t in note_rows]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            cut = GUIDANCE_TAIL.index(" person")
            tail = VGroup(serif(GUIDANCE_TAIL[:cut], 22, S.BG), serif(GUIDANCE_TAIL[cut + 1:], 22, S.BG))
            tail.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            tail.next_to(rows, DOWN, buff=0.1).align_to(rows, LEFT)
            allr = VGroup(rows, tail)
            nbg = Rectangle(width=allr.width + 0.5, height=allr.height + 0.4, stroke_width=0)
            nbg.set_fill(NOTE_C, 0.95)
            nbg.move_to([6.4 - nbg.width / 2, -0.3, 0])
            allr.move_to(nbg).align_to(nbg, LEFT).shift(RIGHT * 0.2)
            tail.set_opacity(0)
            clip = VGroup(RoundedRectangle(width=0.3, height=0.75, corner_radius=0.12, stroke_color=S.GREY,
                                           stroke_width=3)).rotate(PI / 2).move_to(nbg.get_corner(UL) + DOWN * 0.7)
            nl = VGroup(chip(f"guidance · {GUIDANCE_CHARS:,} characters", NOTE_C, size=20, mono_font=False),
                        measured()).arrange(RIGHT, buff=0.2)
            nl.next_to(nbg, UP, buff=0.15).align_to(nbg, LEFT)
            nref = mono("retrieval.py:149-176", 20, S.GREY).move_to([-4.6, -3.25, 0])
            nl.add(nref)
            vo.wait_until("a sticky note is clipped")
            nbg.save_state()
            nbg.stretch(0.02, 1, about_edge=UP)
            self.play(Restore(nbg), run_time=0.9)
            self.play(FadeIn(rows), FadeIn(clip), FadeIn(nl), run_time=0.6)
            link = DashedLine(stack.get_right() + UP * 0.3, nbg.get_left() + UP * 0.3, color=S.GREY)
            self.play(Create(link), run_time=0.4)

            def hilite(group):
                r = Rectangle(width=group.width + 0.12, height=group.height + 0.08, stroke_width=0)
                r.set_fill(QUESTION_C, 0.55).move_to(group)
                r.set_z_index(-1)
                nbg.set_z_index(-2)
                return r

            vo.wait_until("Keep it to one or two")
            h1 = hilite(rows[1])
            self.play(FadeIn(h1), run_time=0.5)
            vo.wait_until("Use the passage marked")
            h2 = hilite(VGroup(rows[3], rows[4]))
            self.play(FadeIn(h2), run_time=0.5)
            vo.wait_until("Never say not eligible")
            h3 = hilite(VGroup(rows[6], rows[7]))
            self.play(FadeIn(h3), run_time=0.5)
            self.note = VGroup(nbg, rows, tail, clip, nl, h1, h2, h3)

        # 8 ------------------------------------------------------------ the note rides with the evidence
        with self.voiceover(SAY[8]) as vo:
            sp = chip("system prompt · call start", S.GREY, size=20, mono_font=False)
            sp.move_to([-4.7, 2.55, 0])
            self.play(FadeIn(sp, shift=DOWN * 0.1), FadeOut(stack_l), run_time=0.5)
            far = serif("far away", 20, S.GREY).next_to(sp, RIGHT, buff=0.3)
            self.play(FadeIn(far), sp.animate.set_opacity(0.6), run_time=0.4)
            vo.wait_until("and this note arrives")
            self.play(Indicate(nbg, color=QUESTION_C, scale_factor=1.02), run_time=0.8)
            vo.wait_until("Its last line is added by code")
            pen = token(WEB_C).move_to(tail[0].get_left())
            tagc = chip("appended by code", WEB_C, size=20, mono_font=False)
            tagc.next_to(nbg, DOWN, buff=0.15).align_to(nbg, RIGHT)
            self.play(FadeIn(pen), FadeIn(tagc), run_time=0.3)
            self.play(tail[0].animate.set_opacity(1), pen.animate.move_to(tail[0].get_right()), run_time=0.7)
            self.play(pen.animate.move_to(tail[1].get_left()), run_time=0.15)
            self.play(tail[1].animate.set_opacity(1), pen.animate.move_to(tail[1].get_right()), run_time=0.6)
            self.play(FadeOut(pen), run_time=0.2)
            trace = chip("source_url · chunk_id: never spoken; for traceability", S.GREY, size=20, mono_font=False)
            trace.next_to(tagc, LEFT, buff=0.25)
            if trace.get_left()[0] < -6.5:
                trace.next_to(tagc, DOWN, buff=0.1).align_to(tagc, RIGHT)
            self.play(FadeIn(trace), run_time=0.5)

        # 9 ------------------------------------------------------------ quick check q6b
        with self.voiceover(SAY[9]) as vo:
            self.clear_stage(keep=keep)
            qc = quick_check("If the reranker were on, would the County Offices card still jump ahead?",
                             width=12.8).move_to([0, 2.3, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            order = ["cur_mltss", "cur_jacc", "guidance", "county", "brochure"]
            row = VGroup(*[vcard(k) for k in order])
            for c, x in zip(row, XS):
                c.move_to([x, 0.35, 0])
            rs = chip("rerank_status: used", LIB_C, size=22).move_to([0, -0.85, 0])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in row], lag_ratio=0.1), run_time=0.9)
            vo.wait_until("No.")
            self.play(FadeIn(rs), run_time=0.4)
            self.play(Wiggle(row[3]), run_time=0.6)
            ans = answer_card("No: with rerank_status used, the voice side keeps the reranker's order.",
                              width=11.5).move_to([0, -2.1, 0])
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("and only lifts")
            pins = VGroup(row[0], row[1])
            self.play(pins.animate.shift(UP * 0.25), run_time=0.4)
            self.play(pins.animate.shift(DOWN * 0.25), run_time=0.4)
            self.wait(vo.remaining(0.2) * 0.5)
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=max(0.5, min(1.0, vo.remaining(0.5))))
