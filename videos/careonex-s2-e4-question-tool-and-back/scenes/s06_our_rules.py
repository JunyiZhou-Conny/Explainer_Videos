"""S06 · Our rules, not Bedrock's (V-D TenInFiveOut, stops 5-9 of the swimlane).

1. Ten GREEN toy cards fall into the funnel (ranks); the curated chute fills; "Bedrock decided … team's policy".
2. Stop 5: the side-by-side table illustration (INFERRED), columns shift, Nova quotes the wrong limit; the [toy]
   unverified row is struck and drops out (an agent session, 11-06).
3. Stop 6 prefer_latest: the 2025 MLTSS figure slides into the GREY `superseded` tray (Nadir, 10-04).
4. Inset: the JACC toy (MEASURED): $2,901 · 2025 -> tray; $4,855 · 2026 kept; no-$ line kept.
5. Quick check q5. 6. Stop 7: the reranker gate, dashed, off in just up; cards pass untouched; errata.
7. Stop 8: the curated pin (2 kept of 7), the duplicate fades; why JACC: "county" is a curated alias.
8. Stop 9: the cut to 5, with the arithmetic. 9. Part 1's last frame and ponder P3 (8 s).
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CARD_C, COST_C, ERR_C, GLUED_QUERY, GUESS, LIB_C, LINE_C, NARRATION, NOTE_C, QUESTION_C,
                    TRACKER_STOPS, TRAY_C, WEB_C, answer_card, chip, corner_label, inferred, measured, mono,
                    pushpin, quick_check, sans, serif, source_tag, stamp, strike, tag_box)

SAY = NARRATION["S06"]

PLATE_LABELS = [("key", ""), ("validate", ""), ("filter", ""), ("ask 10", "+ curated"), ("drop", "unverified"),
                ("prefer", "latest"), ("rerank", "(off)"), ("curated", "pin"), ("cut to 5", "")]
FUNNEL_X = -0.8
FINAL = [("curated", "MLTSS", True), ("curated", "JACC", True), ("MLTSS Guidance", "2026-04-10", False),
         ("County Offices", "2026-08-11", False), ("JACC brochure", "2026-03-12", False)]


def tracker(active=None):
    """The episode tracker (common.TRACKER_STOPS) in tight serif chips (labels >= 20 pt), inside the safe area."""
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


def lane_plate(n, l1, l2, width):
    num = mono(str(n), 24, WEB_C)
    rows = [num, serif(l1, 20)]
    if l2:
        rows.append(serif(l2, 20))
    inner = VGroup(*rows).arrange(DOWN, buff=0.06)
    frame = RoundedRectangle(width=width, height=1.15, corner_radius=0.1, stroke_color=WEB_C,
                             stroke_width=2).set_fill(WEB_C, 0.08)
    inner.move_to(frame)
    if n == 7:
        frame = DashedVMobject(frame, num_dashes=30)
    g = VGroup(frame, inner)
    g.frame, g.num = frame, num
    return g


def lane():
    w = (12.6 - 8 * 0.08) / 9
    plates = [lane_plate(n, a, b, w) for n, (a, b) in zip(range(1, 10), PLATE_LABELS)]
    row = VGroup(*plates).arrange(RIGHT, buff=0.08).move_to(UP * 2.42)
    row.plates = plates
    return row


def code_block(lines, size=20, t2c=None, color=S.WHITE, border=S.GREY_DARK):
    """Monospace panel that keeps indentation (Text drops leading spaces, so indent by hand). .rows[i]."""
    rows = VGroup()
    cw = mono("0" * 20, size).width / 20
    for ln in lines:
        ind = len(ln) - len(ln.lstrip(" "))
        body = ln.lstrip(" ") or "|"
        t = Text(body, font="DejaVu Sans Mono", font_size=size, color=color,
                 t2c={k: v for k, v in (t2c or {}).items() if k in body})
        t.indent = ind
        rows.add(t)
    rows.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    for t in rows:
        t.shift(RIGHT * cw * t.indent)
    bg = RoundedRectangle(width=rows.width + 0.5, height=rows.height + 0.4, corner_radius=0.12,
                          stroke_color=border, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def toy_card(rank, color=CARD_C, w=1.0, h=0.55):
    r = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2).set_fill(color, 0.2)
    t = mono(str(rank), 20, NOTE_C).move_to(r)
    g = VGroup(r, t)
    g.rect = r
    return g


def final_card(l1, l2, pinned, rank, w=2.35):
    page = Rectangle(width=w, height=0.95, stroke_color=CARD_C, stroke_width=2).set_fill(CARD_C, 0.18)
    a = serif(l1, 20)
    b = mono(l2, 20, S.GREY) if l2[:2] == "20" else serif(l2, 20)
    inner = VGroup(a, b).arrange(DOWN, buff=0.06).move_to(page)
    num = mono(str(rank), 22, QUESTION_C).next_to(page, DOWN, buff=0.08)
    g = VGroup(page, inner, num)
    if pinned:
        g.add(pushpin().move_to(page.get_top() + RIGHT * (w / 2 - 0.2) + DOWN * 0.02))
    return g


def funnel_outline():
    x = FUNNEL_X
    pts = [[x - 3.6, 1.05, 0], [x - 3.6, -0.5, 0], [x - 0.5, -2.0, 0], [x + 0.5, -2.0, 0],
           [x + 3.6, -0.5, 0], [x + 3.6, 1.05, 0]]
    return VMobject(stroke_color=CARD_C, stroke_width=3).set_points_as_corners([np.array(p) for p in pts])


def overlay():
    """An opaque backdrop below the lane, for illustrations and cards that sit over the funnel."""
    return Rectangle(width=13.1, height=5.3, stroke_width=0).set_fill(S.BG, 1).move_to([0, -0.9, 0])


class OurRules(VoiceScene):
    def light(self, i, on=True):
        fr = self.ln.plates[i - 1].frame
        if on:
            return [fr.animate.set_stroke(QUESTION_C, width=3).set_fill(WEB_C, 0.3)]
        return [fr.animate.set_stroke(WEB_C, width=2).set_fill(WEB_C, 0.08)]

    def step(self, i):
        anims = self.light(i)
        if i > 5:
            anims += self.light(i - 1, False)
        self.play(*anims, run_time=0.4)

    def construct(self):
        self.trk = tracker(3)
        self.ln = lane()

        # 1 ------------------------------------------------------------ ten in, five out: the funnel
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), FadeIn(self.ln), run_time=0.6)
            fun = funnel_outline()
            fl = mono("main search · Bedrock's order", 20, CARD_C).next_to(fun, DOWN, buff=0.1).shift(RIGHT * 2.3 + UP * 0.6)
            self.play(Create(fun), run_time=0.8)
            pool = VGroup(*[toy_card(i + 1) for i in range(10)]).arrange_in_grid(rows=2, cols=5, buff=(0.2, 0.2))
            pool.move_to([FUNNEL_X, 0.33, 0])
            pool[0].add(pushpin(radius=0.06).move_to(pool[0].rect.get_corner(UL) + RIGHT * 0.15))
            self.pool = pool
            starts = [c.copy().shift(UP * 1.5).set_opacity(0) for c in pool]
            self.play(LaggedStart(*[Transform(s, c) for s, c in zip(starts, pool)], lag_ratio=0.12), run_time=1.6)
            self.remove(*starts)
            self.add(pool)
            # the curated chute
            chute = Rectangle(width=1.6, height=2.45, stroke_color=CARD_C, stroke_width=2).move_to([5.0, -0.17, 0])
            cl = VGroup(serif("curated", 20, CARD_C), serif("7 returned", 20, CARD_C)).arrange(DOWN, buff=0.04)
            cl.move_to(chute.get_bottom() + UP * 0.4)
            stack = VGroup(*[toy_card("", w=1.0, h=0.5) for _ in range(7)])
            for k, c in enumerate(stack):
                c.move_to(chute.get_top() + DOWN * (0.35 + 0.12 * k))
            self.play(Create(chute), FadeIn(cl), LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in stack],
                                                              lag_ratio=0.1), run_time=1.2)
            self.chute, self.stack, self.cl = chute, stack, cl
            vo.wait_until("Everything after that")
            pol = VGroup(serif("Bedrock decided: which chunks are near.", 24, NOVA_LIKE),
                         serif("Everything after: the team's written policy", 24, QUESTION_C),
                         mono("docs/decisions/source-precedence.md", 20, S.GREY)).arrange(DOWN, buff=0.08)
            pbg = RoundedRectangle(width=pol.width + 0.5, height=pol.height + 0.3, corner_radius=0.12,
                                   stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            pbg.move_to(pol)
            pg = VGroup(pbg, pol).move_to([0, -2.75, 0])
            self.play(FadeIn(pg, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("These cards are toys")
            stick = chip("toy cards: in a real lookup, some rules may not fire", QUESTION_C, size=20,
                         mono_font=False, fill=0.1)
            corner = corner_label()
            top = VGroup(stick, corner).arrange(RIGHT, buff=0.25).move_to([0, 1.45, 0])
            self.play(FadeIn(top), *[Indicate(c, color=QUESTION_C, scale_factor=1.05) for c in pool[2:5:2]],
                      run_time=0.8)
            self.top = top
            vo.wait_until("In a real lookup")
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(pg), run_time=0.5)

        # 2 ------------------------------------------------------------ stop 5: unverified table rows
        with self.voiceover(SAY[1]) as vo:
            self.step(5)
            ov = overlay()
            hd = VGroup(serif("illustration", 22, GUESS), inferred("from the comment retriever.py:239-240")
                        ).arrange(RIGHT, buff=0.3).move_to([0, 1.0, 0])
            progs = VGroup(*[mono(p, 24) for p in ("MLTSS", "JACC", "PACE")])
            figs = VGroup(*[mono(f, 24, QUESTION_C) for f in ("$2,982", "$4,855", "…")])
            colx = [-2.4, 0.0, 2.4]
            for m, x in zip(progs, colx):
                m.move_to([x, 0.1, 0])
            for m, x in zip(figs, colx):
                m.move_to([x, -1.0, 0])
            grid = VGroup(*[Line([x - 1.2, 0.5, 0], [x - 1.2, -1.4, 0], color=S.GREY_DARK) for x in colx + [3.6]],
                          Line([-3.6, -0.45, 0], [3.6, -0.45, 0], color=S.GREY_DARK))
            cap = serif("the state's side-by-side table: three programs in one row, far from their figures", 22,
                        S.GREY).move_to([0, -1.9, 0])
            self.play(FadeIn(ov), FadeIn(hd), run_time=0.5)
            vo.wait_until("The state publishes")
            self.play(FadeIn(grid), FadeIn(progs), FadeIn(figs), FadeIn(cap), run_time=0.8)
            vo.wait_until("If the columns shift")
            self.play(figs.animate.shift(RIGHT * 2.4), run_time=1.0)
            self.play(Indicate(progs[1], color=ERR_C), Indicate(figs[0], color=ERR_C), run_time=0.8)
            vo.wait_until("and Nova would quote")
            bub_t = serif('"JACC: $2,982 a month"', 24)
            bub = RoundedRectangle(width=bub_t.width + 0.5, height=bub_t.height + 0.35, corner_radius=0.2,
                                   stroke_color=NOTE_C, stroke_width=2).set_fill(S.BG, 1)
            bub_t.move_to(bub)
            bx = VGroup(bub, bub_t).move_to([-2.0, -2.75, 0])
            xm = Cross(bub, stroke_color=ERR_C, stroke_width=4).scale(0.25).next_to(bx, RIGHT, buff=0.25)
            self.play(FadeIn(bx), run_time=0.5)
            self.play(Create(xm), run_time=0.4)
            vo.wait_until("So a table row")
            ill = VGroup(ov, hd, progs, figs, grid, cap, bx, xm)
            self.play(FadeOut(ill), run_time=0.6)
            toy = self.pool[2]
            tl = chip("[toy] table row · no table_verified", ERR_C, size=20, mono_font=False)
            tl.move_to([-3.0, -2.7, 0])
            self.play(FadeIn(tl), Indicate(toy, color=ERR_C), run_time=0.7)
            vo.wait_until("Our toy row is struck out")
            st = Line(toy.get_corner(DL), toy.get_corner(UR), color=ERR_C, stroke_width=5)
            self.play(Create(st), run_time=0.4)
            drop = VGroup(toy, st)
            self.play(drop.animate.shift(DOWN * 1.2 + LEFT * 0.3).set_opacity(0), run_time=0.8)
            self.remove(drop)
            du = mono("dropped_unverified", 20, ERR_C).move_to([2.8, -2.7, 0])
            sp = stamp("11-06", "agent", "table rule (33ce79e)").move_to([0, -3.25, 0])
            self.play(FadeIn(du), FadeIn(sp), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(tl), FadeOut(du), FadeOut(sp), run_time=0.4)

        # 3 ------------------------------------------------------------ stop 6: prefer the latest
        with self.voiceover(SAY[2]) as vo:
            self.step(6)
            tray = Rectangle(width=1.9, height=1.0, stroke_color=TRAY_C, stroke_width=2).set_fill(TRAY_C, 0.15)
            tray.move_to([-5.45, -0.75, 0])
            trl = sans("SUPERSEDED", 20, TRAY_C).next_to(tray, UP, buff=0.08)
            ref = mono("retriever.py:119-138", 20, S.GREY).move_to([3.0, -2.75, 0])
            self.play(FadeIn(tray), FadeIn(trl), FadeIn(ref), run_time=0.5)
            vo.wait_until("Cards that state a dollar figure")
            new, old = self.pool[1], self.pool[4]
            tag_new = mono("$ 2026", 20, QUESTION_C).next_to(new, UP, buff=0.05)
            tag_old = mono("$ 2025", 20, QUESTION_C).next_to(old, DOWN, buff=0.05)
            grp = chip("MLTSS", QUESTION_C, size=20).move_to([-3.0, -2.75, 0])
            self.play(FadeIn(tag_new), FadeIn(tag_old), FadeIn(grp), run_time=0.6)
            vo.wait_until("the 2026 figure sets the bar")
            bar = Line(new.get_corner(DL) + LEFT * 0.1, new.get_corner(DR) + RIGHT * 0.1, color=S.GREEN, stroke_width=5)
            self.play(Create(bar), Indicate(new, color=S.GREEN), run_time=0.6)
            vo.wait_until("and the 2025 figure slides")
            path = VMobject().set_points_as_corners([old.get_center(), [old.get_x(), -0.75, 0], [-5.45, -0.75, 0]])
            self.play(MoveAlongPath(old, path), tag_old.animate.next_to(tray, DOWN, buff=0.08), run_time=1.2)
            sb = chip("superseded by 2026", TRAY_C, size=20, mono_font=False).move_to([-5.0, -1.65, 0])
            sb.align_to(LEFT * 6.4, LEFT)
            self.play(FadeOut(tag_old), FadeIn(sb), run_time=0.5)
            self.play(FadeOut(bar), FadeOut(tag_new), FadeOut(grp), FadeOut(ref), run_time=0.3)
            vo.wait_until("Withheld, not deleted")
            js = code_block(['superseded: [{"program": "NJ FamilyCare / Medicaid MLTSS",',
                             '  "year": 2025, "superseded_by_year": 2026, …}]'], size=20, color=S.GREY)
            js.move_to([0.8, -2.85, 0])
            wl = serif("withheld, not deleted: still in the index", 22, TRAY_C).next_to(js, UP, buff=0.12)
            self.play(FadeIn(wl), run_time=0.5)
            vo.wait_until("and the answer lists it")
            wl.align_to(js, LEFT)
            nd = stamp("10-04", "Nadir", "d735834").next_to(js, UP, buff=0.12).align_to(js, RIGHT)
            self.play(FadeIn(js, shift=UP * 0.1), FadeIn(nd), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(js), FadeOut(wl), FadeOut(nd), run_time=0.4)
            self.tray, self.trl, self.sb, self.old = tray, trl, sb, old

        # 4 ------------------------------------------------------------ inset: only cards with figures compete
        with self.voiceover(SAY[3]) as vo:
            ov = overlay()
            hd = VGroup(serif("the JACC toy", 26), measured("checks/policies.py")).arrange(RIGHT, buff=0.3)
            hd.move_to([0, 0.9, 0])
            rows = [("$2,901 · 2025", "→ superseded tray", TRAY_C),
                    ("$4,855 · 2026", "kept", S.GREEN),
                    ("Apply at your county office on aging.", "kept: no $", S.GREEN)]
            lines = VGroup()
            for a, b, c in rows:
                lines.add(VGroup(mono(a, 22), serif(b, 24, c)).arrange(RIGHT, buff=0.4))
            lines.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -0.7, 0])
            self.play(FadeIn(ov), FadeIn(hd), run_time=0.5)
            for k in range(3):
                self.play(FadeIn(lines[k][0], shift=RIGHT * 0.1), run_time=0.4)
            self.play(FadeIn(lines[0][1]), lines[0][0].animate.set_opacity(0.45), FadeIn(lines[1][1]), run_time=0.6)
            vo.wait_until("A line like")
            self.play(Indicate(lines[2][0], color=QUESTION_C, scale_factor=1.03), run_time=0.7)
            self.play(FadeIn(lines[2][1]), run_time=0.4)
            vo.wait_until("whatever its date")
            nev = serif("never withheld, whatever its date", 24, S.GREEN).move_to([0, -2.6, 0])
            self.play(FadeIn(nev), run_time=0.5)
            self.inset = VGroup(ov, hd, lines, nev)

        # 5 ------------------------------------------------------------ quick check q5
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(hd, lines, nev)), run_time=0.4)
            qc = quick_check("The only published figure is from 2025. Withheld?", width=9.0).move_to([0, 0.4, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("No.")
            ans = answer_card("No: only an older figure next to a newer one for the same program.", width=10.5)
            ans.move_to([0, -1.4, 0])
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(ov, qc, ans)), run_time=0.5)

        # 6 ------------------------------------------------------------ stop 7: the reranker gate, off
        with self.voiceover(SAY[5]) as vo:
            self.step(7)
            x = FUNNEL_X
            gate = DashedLine([x - 2.15, -1.2, 0], [x + 2.15, -1.2, 0], color=LIB_C, stroke_width=4, dash_length=0.15)
            rr = tag_box("library", "reranker", "off in just up", LIB_C, width=2.1, fill=0.0, name_size=24)
            rr = VGroup(DashedVMobject(rr.frame, num_dashes=36), *rr[1:]).move_to([3.1, -1.4, 0])
            self.play(Create(gate), FadeIn(rr), run_time=0.8)
            vo.wait_until("would re-order")
            alive = [c for c in self.pool if c is not self.pool[2] and c is not self.pool[4]]
            self.play(LaggedStart(*[c.animate.shift(DOWN * 0.12) for c in alive], lag_ratio=0.05), run_time=0.6)
            self.play(LaggedStart(*[c.animate.shift(UP * 0.12) for c in alive], lag_ratio=0.05), run_time=0.6)
            vo.wait_until("On your laptop it is off")
            un = serif("cards pass untouched", 22, LIB_C).move_to([3.3, -2.2, 0])
            ref = mono("rerank.py:25-29 · docker-compose.mock.yml:14", 20, S.GREY).move_to([-1.6, -2.5, 0])
            self.play(FadeIn(un), FadeIn(ref), run_time=0.5)
            vo.wait_until("although the design doc")
            err = chip('errata · design.md:396-398 "with the reranker on" → off in just up', ERR_C, size=20,
                       mono_font=False).move_to([0, -2.95, 0])
            self.play(FadeIn(err, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("It ran in the Milestone 3")
            sign = chip("on in the M3 deployment and just serve-cross-encoder · see E7, E9", LIB_C, size=20,
                        mono_font=False).move_to([0, -3.35, 0])
            self.play(FadeIn(sign, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(un), FadeOut(ref), FadeOut(err), FadeOut(sign), run_time=0.4)
            self.gate, self.rr = gate, rr

        # 7 ------------------------------------------------------------ stop 8: the curated pin; why JACC
        with self.voiceover(SAY[6]) as vo:
            self.step(8)
            ref = mono("retriever.py:333-336, 553-562", 20, S.GREY).move_to([3.4, -2.3, 0])
            self.play(FadeIn(ref), run_time=0.3)
            vo.wait_until("The reviewed sections")
            kept = self.stack[:2]
            self.play(*[c.animate.set_opacity(0.15) for c in self.stack[2:]], run_time=0.5)
            self.play(FadeOut(self.stack[2:]), run_time=0.3)
            slots = VGroup(*[final_card(a, b, p, i + 1) for i, (a, b, p) in enumerate(FINAL)]).arrange(RIGHT, buff=0.12)
            slots.move_to([0, -2.8, 0])
            self.slots = slots
            self.play(FadeOut(ref), run_time=0.2)
            self.play(ReplacementTransform(kept[0], slots[0]), ReplacementTransform(kept[1], slots[1]), run_time=1.0)
            vo.wait_until("and the duplicate copy")
            dup = self.pool[0]
            self.play(Indicate(dup, color=QUESTION_C), run_time=0.5)
            self.play(dup.animate.set_opacity(0), run_time=0.6)
            vo.wait_until("And here is the answer")
            ov = overlay()
            hq = VGroup(mono("?", 36, ERR_C), serif("Why JACC, for an MLTSS question?", 28)).arrange(RIGHT, buff=0.3)
            hq.move_to([0, 1.35, 0])
            self.play(FadeIn(ov), FadeIn(hq), run_time=0.6)
            vo.wait_until("Because the voice tool glued")
            cut = GLUED_QUERY.index(" (")
            q1 = mono(GLUED_QUERY[:cut], 20, QUESTION_C)
            q2 = mono(GLUED_QUERY[cut + 1:], 22, QUESTION_C)
            qq = VGroup(q1, q2).arrange(DOWN, buff=0.1).move_to([0, 0.5, 0])
            self.play(FadeIn(qq), run_time=0.6)
            word = q2[-7:-1]   # "County" (Text glyphs skip spaces)
            circ = Ellipse(width=word.width + 0.35, height=0.5, color=ERR_C, stroke_width=3).move_to(word)
            vo.wait_until("and the word county")
            self.play(Create(circ), run_time=0.5)
            code = code_block(['# retriever.py:248', '"county": ("Older Americans Act", "JACC"),'], size=20,
                              t2c={'"JACC"': CARD_C, "# retriever.py:248": S.GREY})
            code.move_to([0, -0.5, 0])
            self.play(FadeIn(code, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("So the JACC section is pinned")
            meas = code_block(['curated_section_groups("MLTSS", query)',
                               '  = (("MLTSS",), ("Older Americans Act", "JACC"))',
                               'bare question → (("MLTSS",),)'], size=20, t2c={"bare question": S.GREY})
            meas.move_to([0, -1.85, 0])
            self.play(FadeIn(meas), run_time=0.5)
            vo.wait_until("Whether that is intended")
            op = VGroup(source_tag("inferred"), serif("intended? an open question for the team", 24, GUESS)
                        ).arrange(RIGHT, buff=0.2).move_to([0, -3.05, 0])
            self.play(FadeIn(op), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(ov, hq, qq, circ, code, meas, op)), run_time=0.5)

        # 8 ------------------------------------------------------------ stop 9: the cut to five
        with self.voiceover(SAY[7]) as vo:
            self.step(9)
            through = [self.pool[1], self.pool[3], self.pool[5]]
            rest = [self.pool[k] for k in range(6, 10)]
            mouth = np.array([FUNNEL_X, -2.0, 0])
            self.play(*[c.animate.move_to(mouth) for c in through], run_time=0.6)
            self.play(*[ReplacementTransform(c, self.slots[k + 2]) for k, c in enumerate(through)], run_time=0.8)
            self.play(*[c.animate.set_opacity(0.15) for c in rest], run_time=0.4)
            math = VGroup(serif("main: 10 − 1 − 1 = 8", 20),
                          serif("(unverified, superseded)", 20, S.GREY),
                          serif("curated: 7 → 2 kept", 20),
                          serif("2 + (8 − 1 duplicate)", 20),
                          serif("→ cut to 5", 20, QUESTION_C)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            mbg = RoundedRectangle(width=math.width + 0.4, height=math.height + 0.3, corner_radius=0.1,
                                   stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.BG, 1)
            mbg.move_to(math)
            mg = VGroup(mbg, math).move_to([4.8, 0.25, 0])
            self.play(FadeOut(self.chute), FadeOut(self.cl), FadeIn(mg), run_time=0.6)
            self.play(FadeOut(VGroup(*rest)), run_time=0.4)

        # 9 ------------------------------------------------------------ end of part 1; ponder P3
        with self.voiceover(SAY[8]) as vo:
            self.play(*self.light(9, False), run_time=0.3)
            vo.wait_until("Five cards leave retrieve")
            self.play(*[Indicate(s[2], color=QUESTION_C, scale_factor=1.4) for s in self.slots],
                      run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.3))
        keep = set(id(m) for m in self.slots)
        self.play(*[m.animate.fade(0.88) for m in self.mobjects if id(m) not in keep], run_time=0.4)
        card = pause_and_ponder(self, "Five cards in retrieve's order.\nPredict the order Nova hears:\n"
                                      "same, reversed, or something else?", seconds=8.0, width=9.5)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
        del card


NOVA_LIKE = S.ORANGE
