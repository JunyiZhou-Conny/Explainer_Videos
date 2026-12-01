"""S04 · Five asks, five answers II: one command, a robot, three sizes of tests.

1. The card row (1 and 2a ticked). Card 2b grows: gap struck, ours, proof, Conny's flag, tick.
2. Card 3 (CI). 3. The arithmetic: 1 + 9 + 1 + 1 + 1 + 1 = 14; 9 unit suites vs 8 images; GREY child card.
4. Card 4 (tests): a small pyramid of counts and a coverage gauge with the 50 % floor.
5. Two honest details. 6. Card 5 and the GREY talk card; the final row "M4 = closing these gaps".
7. RealityBands: eight hops, four levels; Nova and Bedrock/S3 dashed in every band. 8. The caption.
9. The "would it catch…?" grid, rows one by one. 10. Ponder P2. 11. The answer: rows 2 and 3 pulse.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import ponder_drain, ponder_show  # noqa: E402
from common import (AWS_C, CODE_C, JUNYI_C, NARRATION, OK_C, QUERY_C, chip, clear, ep_chip, mark_bad, mark_ok,
                    mono, sans, serif, source_tag, token)

SAY = NARRATION["S04"]

ROW = [("1", "design doc"), ("2a", "the page"), ("2b", "1 command"), ("3", "CI"), ("4", "tests"),
       ("5", "test docs"), ("talk", "15 min")]
CARD_W = 7.4
CARD_CENTER = LEFT * 2.55 + DOWN * 0.55


# ------------------------------------------------------------------ local helpers
def mini(num: str, label: str, color=S.WHITE) -> VGroup:
    frame = RoundedRectangle(width=1.74, height=0.86, corner_radius=0.1, stroke_color=color, stroke_width=2)
    n = mono(num, 20, S.YELLOW if color == S.WHITE else S.GREY)
    t = serif(label, 20, color)
    inner = VGroup(n, t).arrange(DOWN, buff=0.06)
    inner.move_to(frame)
    g = VGroup(frame, inner)
    g.frame = frame
    return g


def tick_for(m) -> VMobject:
    return mark_ok(0.3).move_to(m.frame.get_corner(UR) + LEFT * 0.12 + DOWN * 0.1).set_z_index(3)


def slot(label: str, text: str, color=S.WHITE, mono_text=False, size=22) -> VGroup:
    lab = sans(label, 20, S.GREY)
    body = (mono if mono_text else serif)(text, size if not mono_text else 20, color)
    if body.width > CARD_W - 0.6:
        body.scale_to_fit_width(CARD_W - 0.6)
    g = VGroup(lab, body).arrange(DOWN, aligned_edge=LEFT, buff=0.07)
    g.label, g.body = lab, body
    return g


def big_card(num, name, ask, gap, ours, proof, ep, color=S.WHITE) -> VGroup:
    head = VGroup(mono(num, 26, S.YELLOW), serif(name, 28, color)).arrange(RIGHT, buff=0.22)
    s_ask = slot("ASK", ask)
    s_gap = slot("GAP ON 11-19", gap, S.GREY)
    s_ours = slot("OURS", ours, OK_C)
    s_proof = slot("PROOF", proof, S.GREY, mono_text=True)
    s_ep = ep_chip(ep, size=20)
    col = VGroup(head, s_ask, s_gap, s_ours, s_proof, s_ep).arrange(DOWN, aligned_edge=LEFT, buff=0.17)
    frame = RoundedRectangle(width=CARD_W, height=col.height + 0.45, corner_radius=0.16, stroke_color=color,
                             stroke_width=2.5).set_fill(S.BG, 0.97)
    col.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.3)
    g = VGroup(frame, head, s_ask, s_gap, s_ours, s_proof, s_ep)
    g.frame, g.head, g.ask, g.gap, g.ours, g.proof, g.ep = frame, head, s_ask, s_gap, s_ours, s_proof, s_ep
    def add_strike():
        st = strike_lines(s_gap.body)
        g.add(st)
        return st
    g.add_strike = add_strike
    g.move_to(CARD_CENTER)
    if g.get_bottom()[1] < -3.5:
        g.shift(UP * (-3.5 - g.get_bottom()[1]))
    return g


def child_card(text: str) -> VGroup:
    """A GREY child card with a "?" glyph (an open item under its parent)."""
    inner = VGroup(sans("?", 30, S.GREY), serif(text, 20, S.GREY)).arrange(RIGHT, buff=0.2)
    fr = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.1,
                          stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 1)
    return VGroup(fr, inner.move_to(fr)).set_z_index(5)


def strike_lines(body) -> VGroup:
    """One strike line per text line of a (possibly multi-line) Text."""
    n = body.text.count("\n") + 1 if hasattr(body, "text") else 1
    h = body.height / n
    top = body.get_top()[1]
    return VGroup(*[Line([body.get_left()[0] - 0.05, top - h * (i + 0.5), 0],
                         [body.get_right()[0] + 0.05, top - h * (i + 0.5), 0], color=S.GREY, stroke_width=3)
                    for i in range(n)])


def card_tick(card) -> VMobject:
    return mark_ok(0.5).move_to(card.frame.get_corner(UR) + LEFT * 0.45 + DOWN * 0.42).set_z_index(4)


class CardsCiTests(VoiceScene):
    def grow(self, m, card, rt=0.9):
        """The mini card grows into the big card (frame morphs, then the head appears)."""
        ghost = m.frame.copy()
        self.play(Transform(ghost, card.frame), run_time=rt)
        self.add(card.frame)
        self.remove(ghost)
        self.play(FadeIn(card.head, shift=RIGHT * 0.1), FadeIn(card.ask, shift=RIGHT * 0.1), run_time=0.6)

    def shrink(self, card, m, extra=()):
        """The big card folds back into its mini card, which gets a GREEN tick."""
        t = tick_for(m)
        self.play(*[FadeOut(x) for x in card[1:]], *[FadeOut(x) for x in extra], run_time=0.4)
        self.play(ReplacementTransform(card.frame, m.frame.copy().set_stroke(S.WHITE, 2)), run_time=0.6)
        self.play(Create(t), run_time=0.3)
        self.ticks.add(t)

    def fill(self, card, vo, gap_at, ours_at, proof_at=None):
        vo.wait_until(gap_at)
        self.play(FadeIn(card.gap, shift=DOWN * 0.1), run_time=0.6)
        vo.wait_until(ours_at)
        self.play(Create(card.add_strike()), run_time=0.6)
        self.play(FadeIn(card.ours, shift=DOWN * 0.1), run_time=0.7)
        if proof_at:
            vo.wait_until(proof_at)
        self.play(FadeIn(card.proof, shift=DOWN * 0.1), FadeIn(card.ep, scale=0.8), run_time=0.6)

    def construct(self):
        self.ticks = VGroup()
        minis = VGroup(*[mini(n, t, S.GREY if n == "talk" else S.WHITE) for n, t in ROW]).arrange(RIGHT, buff=0.12)
        minis.move_to(UP * 3.1)
        M = {n: m for (n, _), m in zip(ROW, minis)}

        # 1 ---------------------------------------------------------------- card 2b
        with self.voiceover(SAY[0]) as vo:
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.1) for m in minis], lag_ratio=0.08), run_time=0.9)
            pre = VGroup(tick_for(M["1"]), tick_for(M["2a"]))
            self.play(Create(pre), run_time=0.4)
            self.ticks.add(*pre)
            c2b = big_card("2b", "Containerized, one command", "containerized, run with one command",
                           "plain docker compose up also starts 7 more\nnothing runs without AWS, CI included",
                           "profiles · health checks · retrieve on 127.0.0.1\njust up (real)  ·  just demo (no AWS)",
                           "docker-compose.yml · justfile\ndocker-compose.mock.yml", "E6")
            self.play(M["2b"].frame.animate.set_stroke(S.YELLOW, 3), run_time=0.3)
            self.grow(M["2b"], c2b)
            self.fill(c2b, vo, "On the nineteenth", "Now there are profiles", "Just up runs")
            vo.wait_until("This is your workstream")
            flag = chip("Conny · workstream 3", JUNYI_C, size=20, mono_font=False)
            flag.next_to(c2b.frame, RIGHT, buff=0.3).align_to(c2b.frame, UP)
            thread = Line(flag.get_left(), c2b.frame.get_right() + UP * (flag.get_center()[1] - c2b.frame.get_center()[1]),
                          stroke_color=JUNYI_C, stroke_width=2)
            t2b = card_tick(c2b)
            self.play(FadeIn(flag, shift=LEFT * 0.2), Create(thread), run_time=0.7)
            self.play(Create(t2b), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- card 3: CI
        with self.voiceover(SAY[1]) as vo:
            self.shrink(c2b, M["2b"], extra=(flag, thread, t2b))
            c3 = big_card("3", "Continuous integration", "continuous integration (CI)",
                          "no lint · no image builds · no coverage\nno integration or system job",
                          "ci.yml: 14 checks on every pull request\nno AWS credentials · 3 min 20 s on the first run",
                          ".github/workflows/ci.yml\ndocs/milestone4/ci/", "E11")
            self.grow(M["3"], c3)
            self.fill(c3, vo, "On the nineteenth", "Now one workflow", "The first recorded run")
            t3 = card_tick(c3)
            self.play(Create(t3), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the arithmetic
        with self.voiceover(SAY[2]) as vo:
            parts = [("lint", 1, S.WHITE, "One lint"), ("unit", 9, CODE_C, "nine unit"),
                     ("coverage", 1, OK_C, "one coverage"), ("integration", 1, S.TEAL, "one integration"),
                     ("build", 1, S.ORANGE, "one build"), ("system", 1, S.PURPLE, "one system")]
            rows = VGroup()
            for name, n, col, _ in parts:
                lab = VGroup(mono(str(n), 22, col), sans(name, 20, S.GREY)).arrange(RIGHT, buff=0.12)
                sq = VGroup(*[Square(0.26, stroke_color=col, stroke_width=2).set_fill(col, 0.5) for _ in range(n)]
                            ).arrange(RIGHT, buff=0.06)
                rows.add(VGroup(lab, sq))
            for r in rows:
                r[1].next_to(r[0], RIGHT, buff=0.25)
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(RIGHT * 3.95 + UP * 0.9)
            total = VGroup(mono("=", 26, S.GREY), mono("14", 36, S.YELLOW), sans("checks", 22, S.GREY)
                           ).arrange(RIGHT, buff=0.15).next_to(rows, DOWN, buff=0.25).align_to(rows, LEFT)
            hdr = sans("THE 14 CHECKS", 20, S.GREY).next_to(rows, UP, buff=0.2).align_to(rows, LEFT)
            self.play(FadeIn(hdr), run_time=0.3)
            for r, (_, _, _, anchor) in zip(rows, parts):
                vo.wait_until(anchor)
                self.play(FadeIn(r[0]), LaggedStart(*[GrowFromCenter(s) for s in r[1]], lag_ratio=0.08),
                          run_time=0.5)
            self.play(FadeIn(total, scale=1.2), run_time=0.4)
            vo.wait_until("Nine unit suites")
            # 9 suites vs 8 images
            self.play(FadeOut(VGroup(*rows[2:], hdr)), FadeOut(rows[0]), FadeOut(total), run_time=0.4)
            unit = rows[1]
            self.play(unit.animate.move_to(RIGHT * 3.9 + UP * 2.2), run_time=0.5)
            imgs_names = ["data", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice-smoke", "web"]
            imgs = VGroup(*[chip(n, S.ORANGE, size=20) for n in imgs_names]).arrange_in_grid(4, 2, buff=(0.15, 0.12))
            img_lab = VGroup(mono("8", 22, S.ORANGE), sans("images", 20, S.GREY)).arrange(RIGHT, buff=0.12)
            imgs_g = VGroup(img_lab, imgs).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            imgs_g.next_to(unit, DOWN, buff=0.35).align_to(unit, LEFT)
            self.play(FadeIn(img_lab), LaggedStart(*[FadeIn(i, shift=UP * 0.1) for i in imgs], lag_ratio=0.08),
                      run_time=1.0)
            vo.wait_until("reranker is")
            rr = VGroup(chip("reranker", S.GREY, size=20), serif("tests, no image", 20, S.GREY)
                        ).arrange(RIGHT, buff=0.15).next_to(imgs_g, DOWN, buff=0.25).align_to(unit, LEFT)
            self.play(FadeIn(rr, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("ingest reuses")
            ing = VGroup(chip("ingest", S.GREY, size=20), serif("reuses data's image", 20, S.GREY)
                         ).arrange(RIGHT, buff=0.15).next_to(rr, DOWN, buff=0.15).align_to(unit, LEFT)
            self.play(FadeIn(ing, shift=UP * 0.1), run_time=0.5)
            data_chip = imgs[0]
            arr = CurvedArrow(ing[0].get_left() + LEFT * 0.05, data_chip.get_left() + LEFT * 0.05, angle=-1.2,
                              color=S.GREY, stroke_width=2, tip_length=0.15)
            self.play(Create(arr), Indicate(data_chip, color=S.ORANGE), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 1.0))
            child = child_card("green on the final hash?\nrequired checks set?")
            child.move_to([3.9, -2.45, 0])
            self.play(FadeIn(child, shift=DOWN * 0.3), run_time=0.5)
            self.child3 = child

        # 4 ---------------------------------------------------------------- card 4: tests
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(unit, imgs_g, rr, ing, arr, self.child3)), run_time=0.4)
            self.shrink(c3, M["3"], extra=(t3,))
            c4 = big_card("4", "Tests, coverage ≥ 50 %", "tests, at least 50 % coverage per service",
                          "~560 unit · 0 integration · 0 system\ncoverage never measured",
                          "653 collected / 654 reported unit\n10 integration · 11 system (a real browser)\n"
                          "coverage 66–100 % per service · 86 % on retrieve",
                          "src/*/tests/ · tests/integration/\ntests/system/", "E11")
            self.grow(M["4"], c4)
            vo.wait_until("On the nineteenth")
            self.play(FadeIn(c4.gap, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("Now there are")
            self.play(Create(c4.add_strike()), run_time=0.5)
            self.play(FadeIn(c4.ours, shift=DOWN * 0.1), FadeIn(c4.proof), FadeIn(c4.ep), run_time=0.7)
            # a small pyramid of test counts
            x0 = 2.3
            levels = [("system", 11, S.PURPLE), ("integration", 10, S.TEAL), ("unit", 653, CODE_C)]
            pyr = VGroup()
            for i, (nm, n, col) in enumerate(levels):
                w = [1.3, 2.3, 3.6][i]
                r = Rectangle(width=w, height=0.42, stroke_color=col, stroke_width=2).set_fill(col, 0.3)
                t = VGroup(mono(str(n), 20, S.WHITE), sans(nm, 20, S.WHITE)).arrange(RIGHT, buff=0.1)
                if t.width > w - 0.1:
                    t = VGroup(mono(str(n), 20, S.WHITE))
                    lab = sans(nm, 20, col)
                else:
                    lab = None
                g = VGroup(r, t.move_to(r))
                if lab is not None:
                    lab.next_to(r, LEFT, buff=0.12)
                    g.add(lab)
                pyr.add(g)
            for i, g in enumerate(pyr):
                g[0].move_to([x0 + 2.0, 2.05 - i * 0.5, 0])
                g[1].move_to(g[0])
                if len(g) > 2:
                    g[2].next_to(g[0], LEFT, buff=0.12)
            tag653 = source_tag("measured", size=20).next_to(pyr, DOWN, buff=0.15).align_to(pyr[2][0], RIGHT)
            self.play(LaggedStart(*[GrowFromEdge(g, DOWN) for g in reversed(pyr)], lag_ratio=0.3), run_time=1.2)
            self.play(FadeIn(tag653), run_time=0.3)
            vo.wait_until("Coverage is")
            # coverage gauge 0..100 with the 50 % floor
            gx0, gx1, gy = 2.4, 6.3, -1.0
            axis = Line([gx0, gy, 0], [gx1, gy, 0], stroke_color=S.GREY, stroke_width=3)
            def X(p):
                return gx0 + (gx1 - gx0) * p / 100
            ticks = VGroup(*[VGroup(Line([X(p), gy - 0.08, 0], [X(p), gy + 0.08, 0], stroke_color=S.GREY),
                                    mono(f"{p}", 20, S.GREY).move_to([X(p), gy - 0.32, 0])) for p in (0, 50, 100)])
            floor = DashedLine([X(50), gy - 0.05, 0], [X(50), gy + 0.85, 0], color=S.YELLOW, dash_length=0.08)
            floor_l = sans("floor ≥ 50 %", 20, S.YELLOW).next_to(floor, UP, buff=0.08)
            band = Rectangle(width=X(100) - X(66), height=0.3, stroke_width=0).set_fill(OK_C, 0.6)
            band.move_to([(X(66) + X(100)) / 2, gy + 0.3, 0])
            band_l = sans("66–100 % per service", 20, OK_C).move_to([0, gy - 0.75, 0]).align_to([X(100), 0, 0], RIGHT)
            dot = Dot([X(86), gy + 0.3, 0], radius=0.09, color=QUERY_C).set_z_index(3)
            dot_l = mono("retrieve 86 %", 20, QUERY_C).move_to([0, gy - 1.15, 0]).align_to([X(100), 0, 0], RIGHT)
            tagc = source_tag("notes", size=20).next_to(dot_l, DOWN, buff=0.15).align_to(dot_l, RIGHT)
            self.play(Create(axis), FadeIn(ticks), run_time=0.5)
            self.play(Create(floor), FadeIn(floor_l), run_time=0.5)
            self.play(GrowFromEdge(band, LEFT), FadeIn(band_l), run_time=0.7)
            vo.wait_until("and eighty-six")
            self.play(FadeIn(dot, scale=1.6), FadeIn(dot_l), FadeIn(tagc), run_time=0.6)
            t4 = card_tick(c4)
            self.play(Create(t4), run_time=0.4)
            right4 = VGroup(pyr, tag653, axis, ticks, floor, floor_l, band, band_l, dot, dot_l, tagc)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- two honest details
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(right4), run_time=0.4)

            def note(head, body):
                h = sans(head, 20, S.YELLOW)
                b = serif(body, 22, S.WHITE)
                inner = VGroup(h, b).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
                fr = RoundedRectangle(width=4.4, height=inner.height + 0.4, corner_radius=0.12,
                                      stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 1)
                inner.move_to(fr).align_to(fr, LEFT).shift(RIGHT * 0.2)
                return VGroup(fr, inner)
            n1 = note("653 VS 654", "one skipped module\nthat the CI report counts")
            n2 = note("CI EVIDENCE ON FILE", "the first run: 7 system tests\ntoday: 11 · no newer run\nrecorded")
            VGroup(n1, n2).arrange(DOWN, buff=0.35).move_to(RIGHT * 4.25 + DOWN * 0.4)
            vo.wait_until("Six fifty-three")
            self.play(FadeIn(n1, shift=LEFT * 0.4), run_time=0.6)
            self.play(Indicate(c4.ours.body, color=QUERY_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("And the CI evidence")
            self.play(FadeIn(n2, shift=LEFT * 0.4), run_time=0.6)
            vo.wait_until("Today there are")
            self.play(Indicate(n2[1][1], color=QUERY_C, scale_factor=1.04), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- card 5, the talk, the row
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(n1, n2)), run_time=0.3)
            self.shrink(c4, M["4"], extra=(t4,))
            c5 = big_card("5", "Test documentation", "test documentation", "no testing document",
                          "the pyramid with counts · the fakes\nhow to run each level · what is not covered",
                          "docs/testing.md  (240 lines)", "E11")
            self.grow(M["5"], c5, rt=0.7)
            vo.wait_until("There was none")
            self.play(FadeIn(c5.gap), run_time=0.4)
            vo.wait_until("Now testing")
            self.play(Create(c5.add_strike()), run_time=0.4)
            self.play(FadeIn(c5.ours), FadeIn(c5.proof), FadeIn(c5.ep), run_time=0.7)
            t5 = card_tick(c5)
            self.play(Create(t5), run_time=0.4)
            vo.wait_until("The talk card")
            self.shrink(c5, M["5"], extra=(t5,))
            talk = VGroup(mono("talk", 26, S.GREY), serif("15 minutes", 28, S.GREY)).arrange(RIGHT, buff=0.2)
            tl = VGroup(*[serif(s, 22, S.GREY) for s in
                          ["anyone may be asked anything", "slides not in the repo", "more in the scene on the talk"]]
                        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            tcol = VGroup(talk, tl).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
            tfr = RoundedRectangle(width=6.0, height=tcol.height + 0.5, corner_radius=0.16, stroke_color=S.GREY,
                                   stroke_width=2.5).set_fill(S.BG, 1)
            tcol.move_to(tfr).align_to(tfr, LEFT).shift(RIGHT * 0.3)
            tcard = VGroup(tfr, tcol).move_to(DOWN * 0.3)
            ghost = M["talk"].frame.copy()
            self.play(Transform(ghost, tfr), run_time=0.6)
            self.add(tfr)
            self.remove(ghost)
            self.play(FadeIn(tcol), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 2.6))
            self.play(FadeOut(tcard), run_time=0.4)
            # final row: six ticks, three grey cards (the talk, two children)
            child2a = child_card("planned extra: 60–90 s\nrecording (open)")
            child2a.next_to(M["2a"], DOWN, buff=0.15).align_to(M["2a"], LEFT)
            self.child3.next_to(M["3"], DOWN, buff=0.15).align_to(M["3"], LEFT).shift(RIGHT * 0.5)
            if child2a.get_right()[0] > self.child3.get_left()[0] - 0.1:
                self.child3.next_to(M["3"], DOWN, buff=0.15)
                self.child3.shift(RIGHT * (child2a.get_right()[0] + 0.15 - self.child3.get_left()[0]))
            cap = serif("M4 = closing these gaps", 34, S.WHITE).move_to(DOWN * 0.6)
            self.play(FadeIn(child2a, shift=DOWN * 0.2), FadeIn(self.child3, shift=DOWN * 0.2), run_time=0.6)
            self.play(Write(cap), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        clear(self)

        # 7 ---------------------------------------------------------------- RealityBands
        hops = ["mic", "page", "bridge", "Nova", "tool call", "retrieve", "Bedrock\n/S3", "back"]
        bands = ["unit", "integration", "system", "just demo"]
        real = {  # which hops are real (solid) per band; Nova (3) and Bedrock/S3 (6) never are
            "unit": {5},
            "integration": {4, 5},
            "system": {1, 2, 4, 5, 7},
            "just demo": {0, 1, 2, 4, 5, 7},
        }
        cw, ch, x_start = 1.38, 0.62, -4.85
        xs = [x_start + i * (cw + 0.05) + cw / 2 for i in range(8)]
        ys = [1.55 - i * 0.82 for i in range(4)]
        head = VGroup(*[serif(h, 20, AWS_C if h in ("Nova", "Bedrock\n/S3") else S.WHITE).move_to([x, 2.45, 0])
                        for h, x in zip(hops, xs)])
        for h in head:
            if h.width > cw:
                h.scale_to_fit_width(cw)
        cells, labels = VGroup(), VGroup()
        for b, y in zip(bands, ys):
            lab = (mono if b == "just demo" else sans)(b, 22, S.WHITE).move_to([-5.75, y, 0])
            if lab.width > 1.6:
                lab.scale_to_fit_width(1.6)
            labels.add(lab)
            row = VGroup()
            for i, x in enumerate(xs):
                is_real = i in real[b]
                col = AWS_C if i in (3, 6) else (CODE_C if is_real else S.GREY)
                r = RoundedRectangle(width=cw, height=ch, corner_radius=0.08, stroke_color=col, stroke_width=2)
                r.move_to([x, y, 0])
                if is_real:
                    r.set_fill(col, 0.35)
                    cell = VGroup(r, sans("real", 20, S.WHITE).move_to(r))
                else:
                    d = DashedVMobject(r, num_dashes=22)
                    cell = VGroup(d, sans("fake", 20, col).move_to(r))
                row.add(cell)
            cells.add(row)
        with self.voiceover(SAY[6]) as vo:
            vo.wait_until("Follow one question")
            self.play(LaggedStart(*[FadeIn(h, shift=DOWN * 0.1) for h in head], lag_ratio=0.12), run_time=1.6)
            vo.wait_until("At every test level")
            for lab, row, y in zip(labels, cells, ys):
                self.play(FadeIn(lab), LaggedStart(*[FadeIn(c) for c in row], lag_ratio=0.05), run_time=0.6)
                tk = token(QUERY_C, 0.1).move_to([xs[0] - 0.6, y + 0.38, 0])
                self.add(tk)
                self.play(tk.animate.move_to([xs[-1] + 0.5, y + 0.38, 0]), run_time=0.7, rate_func=linear)
                self.remove(tk)
            vo.wait_until("They are always faked")
            hl = VGroup(*[SurroundingRectangle(VGroup(head[i], cells[0][i], cells[-1][i]), color=AWS_C, buff=0.08,
                                               corner_radius=0.1, stroke_width=4) for i in (3, 6)])
            self.play(Create(hl), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 8 ---------------------------------------------------------------- what mock mode proves
        with self.voiceover(SAY[7]) as vo:
            cap1 = serif("Mock mode proves the page, bridge, tool call and API work together.", 24, S.WHITE)
            cap2 = serif("It does not prove the AI answers well.", 24, S.WHITE)
            capg = VGroup(cap1, cap2).arrange(DOWN, buff=0.12).move_to(DOWN * 2.35)
            ctag = source_tag("notes", size=20).next_to(capg, DOWN, buff=0.15)
            ctag_ref = mono("design.md:763-765", 20, S.GREY).next_to(ctag, RIGHT, buff=0.2)
            VGroup(ctag, ctag_ref).next_to(capg, DOWN, buff=0.15)
            real_cols = [1, 2, 4, 5]
            glow = VGroup(*[SurroundingRectangle(cells[-1][i], color=CODE_C, buff=0.05, stroke_width=3)
                            for i in real_cols])
            self.play(FadeIn(cap1, shift=UP * 0.1), Create(glow), run_time=0.8)
            vo.wait_until("It does not prove")
            self.play(FadeIn(cap2, shift=UP * 0.1), FadeOut(glow), run_time=0.6)
            self.play(FadeIn(ctag), FadeIn(ctag_ref), run_time=0.4)
            vo.wait_until("checked elsewhere")
            else_g = VGroup(chip("50-case validation runs", AWS_C, size=20, mono_font=False),
                            chip("real-call screenshots", AWS_C, size=20, mono_font=False)).arrange(RIGHT, buff=0.3)
            else_g.move_to(UP * 3.3)
            self.play(FadeIn(else_g, shift=DOWN * 0.1), Indicate(hl, color=AWS_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        clear(self)

        # 9 ---------------------------------------------------------------- the "would it catch…?" grid
        cols = ["unit", "integration", "system /\njust demo", "just up\n(real)", "50-case\nvalidation"]
        rows_t = ["typo in the /retrieve\nJSON shape", "wrong Nova model id /\nexpired SSO login",
                  "KB ranks the wrong\npassage first"]
        vals = [["ok", "ok", "ok", "ok", "-"], ["bad", "bad", "bad", "ok", "-"], ["bad", "bad", "bad", "maybe", "ok"]]
        cx = [-1.85 + i * 1.85 for i in range(5)]
        ry = [0.75 - i * 1.15 for i in range(3)]
        gtitle = serif("Would it catch…?", 34, S.WHITE).move_to([-0.2, 3.05, 0])
        gtag = source_tag("inferred", "from what each level fakes", size=20).next_to(gtitle, DOWN, buff=0.15)
        heads = VGroup(*[sans(c, 20, S.GREY).move_to([x, 1.75, 0]) for c, x in zip(cols, cx)])
        rlabs = VGroup(*[serif(t, 22, S.WHITE).move_to([-4.6, y, 0]) for t, y in zip(rows_t, ry)])
        for r in rlabs:
            r.align_to([-6.4, 0, 0], LEFT)
        rules = VGroup(*[Line([-6.4, y - 0.57, 0], [6.4, y - 0.57, 0], stroke_color=S.GREY_DARK, stroke_width=1.5)
                         for y in [1.32] + ry])
        rules[0].shift(UP * 0.57 + DOWN * 0.57)
        marks = VGroup()
        for vrow, y in zip(vals, ry):
            mr = VGroup()
            for v, x in zip(vrow, cx):
                if v == "ok":
                    m = mark_ok(0.42)
                elif v == "bad":
                    m = mark_bad(0.32)
                elif v == "maybe":
                    m = serif("maybe", 22, S.GREY)
                else:
                    m = mono("—", 22, S.GREY)
                mr.add(m.move_to([x, y, 0]))
            marks.add(mr)
        grid = VGroup(heads, rlabs, rules, marks)
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeIn(gtitle), FadeIn(gtag), FadeIn(heads), Create(rules), run_time=0.9)
            for i, anchor in enumerate(["A typo", "A wrong Nova", "A Knowledge Base"]):
                vo.wait_until(anchor)
                self.play(FadeIn(rlabs[i], shift=RIGHT * 0.15), run_time=0.4)
                self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in marks[i]], lag_ratio=0.2), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 10 --------------------------------------------------------------- ponder P2
        with self.voiceover(SAY[9]) as vo:
            full = VGroup(grid, gtitle, gtag)
            self.play(FadeOut(full), run_time=0.6)
            card = ponder_show(self, "Name one bug just demo\ncould never catch.")
            self.wait(max(0.1, vo.remaining() - 0.2))
        ponder_drain(self, card, 8)
        self.play(FadeOut(card), run_time=0.5)

        # 11 --------------------------------------------------------------- the answer
        with self.voiceover(SAY[10]) as vo:
            self.play(FadeIn(full), run_time=0.6)
            band2 = SurroundingRectangle(VGroup(rlabs[1], rlabs[2], marks[1], marks[2]), color=AWS_C, buff=0.12,
                                         corner_radius=0.12, stroke_width=3)
            self.play(Create(band2), run_time=0.5)
            self.play(Indicate(VGroup(rlabs[1], marks[1]), color=AWS_C, scale_factor=1.03),
                      Indicate(VGroup(rlabs[2], marks[2]), color=AWS_C, scale_factor=1.03), run_time=1.0)
            vo.wait_until("Mock mode never")
            cap = serif("mock never calls AWS → it cannot see AWS being wrong", 28, S.WHITE).move_to(DOWN * 3.15)
            self.play(Write(cap), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))
        clear(self)
