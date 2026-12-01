"""S02 · From tests.yml to ci.yml (BornOn).

1. The season ribbon 09-29 -> 12-01 with person lanes. tests.yml (57575f1, 36 lines) drops onto 10-19 in Nadir's
   lane, stamped M2; its trimmed panel with on: push / pull_request and AWS_ACCESS_KEY_ID: testing highlighted.
2. Matrix cards grow: 7 -> 8 (web, 10-19) -> 9 (reranker, 11-06); counter "2 jobs, 10 checks by M3".
3. 11-23 chips (ruff: Marco, mock mode: Junyi, test seeds: Helen); 11-26 ci.yml (261 lines, M4) in Junyi's lane
   replaces tests.yml; six jobs fan out; "6 jobs, 14 checks"; RED note on the old file: "ran twice per PR push".
"""

from manim import *

from explainer import style as S

from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, NARRATION, PEOPLE, QUERY_C, chip, date_x, doc_glyph, evidence_tag, mono, sans,
                    serif, stamp, text_panel)

SAY = NARRATION["S02"]

X0, X1 = -4.4, 6.2                       # ribbon span
LANES = ["Nadir", "Caroline", "Junyi", "Marco", "Helen"]
LANE_Y = {n: 3.1 - 0.4 * i for i, n in enumerate(LANES)}
AXIS_Y = 1.0
SERVICES7 = ["data", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice"]
JOBS6 = ["lint", "unit", "coverage", "integration", "build", "system"]


def dx(mmdd):
    return date_x(mmdd, X0, X1)


def indent_panel(lines, size=20, **kw):
    """text_panel that keeps leading-space indentation (Text drops leading spaces)."""
    g = text_panel(lines, size=size, **kw)
    cw = mono("M" * 20, size).width / 20
    for ln, row in zip(lines, g.rows):
        n = len(ln) - len(ln.lstrip(" "))
        if n and ln.strip():
            row.shift(RIGHT * n * cw)
    left = g.bg.get_left()[0]
    g.bg.stretch_to_fit_width(g.rows.get_right()[0] - left + 0.25)
    g.bg.align_to([left, 0, 0], LEFT)
    return g


def file_icon(name, color):
    d = doc_glyph(color, width=0.34, height=0.42, lines=3)
    lab = mono(name, 20, S.WHITE)
    return VGroup(d, lab)


class BornOn(VoiceScene):
    def construct(self):
        # ---------------------------------------------------------------- the ribbon
        axis = Line([X0, AXIS_Y, 0], [X1, AXIS_Y, 0], color=S.GREY, stroke_width=2.5)
        lanes, names = VGroup(), VGroup()
        for n in LANES:
            c = PEOPLE[n]
            lanes.add(Line([X0, LANE_Y[n], 0], [X1, LANE_Y[n], 0], color=c, stroke_width=2, stroke_opacity=0.45))
            names.add(sans(n, 20, c).move_to([X0 - 0.2, LANE_Y[n], 0], aligned_edge=RIGHT))
        ticks, tlabs = VGroup(), VGroup()
        for d in ["09-29", "10-19", "11-06", "11-26"]:
            x = dx(d)
            ticks.add(Line([x, AXIS_Y - 0.08, 0], [x, AXIS_Y + 0.08, 0], color=S.GREY, stroke_width=2))
            tlabs.add(mono(d, 20, S.GREY).move_to([x, AXIS_Y - 0.28, 0]))
        ribbon = VGroup(lanes, names, axis, ticks, tlabs)
        git_tag = evidence_tag("code", "git")

        # 1 ---------------------------------------------------------------- tests.yml lands on 10-19
        with self.voiceover(SAY[0]) as vo:
            self.play(Create(axis), LaggedStart(*[Create(ln) for ln in lanes], lag_ratio=0.1),
                      FadeIn(names), FadeIn(ticks), FadeIn(tlabs), run_time=1.6)
            vo.wait_until("On October nineteenth")
            tx = dx("10-19")
            t_icon = file_icon("tests.yml", PEOPLE["Nadir"])
            t_icon[1].next_to(t_icon[0], RIGHT, buff=0.1)
            t_icon.move_to([tx, LANE_Y["Nadir"], 0], aligned_edge=LEFT).shift(LEFT * 0.17)
            self.play(FadeIn(t_icon, shift=DOWN * 1.5), run_time=0.7, rate_func=rush_into)
            m2 = stamp("M2", S.GOLD, size=20).next_to(t_icon, RIGHT, buff=0.2)
            git_tag.next_to(m2, RIGHT, buff=0.3)
            self.play(FadeIn(m2, scale=1.4), FadeIn(git_tag), run_time=0.5)
            panel = indent_panel(["# tests.yml · 57575f1 · 36 lines (trimmed)",
                                  "on:",
                                  "  push:",
                                  "  pull_request:",
                                  "    service: [data, extract, chunk,",
                                  "      validate, kb-sync, retrieve, voice]",
                                  "      AWS_ACCESS_KEY_ID: testing",
                                  "      run: uv run … pytest -q"],
                                 size=20, colors={0: S.GREY})
            panel.move_to([0, -1.45, 0]).set_x(-6.45 + panel.width / 2)
            self.play(TransformFromCopy(t_icon[0], panel.bg), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in panel.rows], lag_ratio=0.1), run_time=1.2)
            vo.wait_until("thirty-six lines")
            hl_on = SurroundingRectangle(VGroup(*panel.rows[1:4]), color=QUERY_C, buff=0.06, corner_radius=0.06)
            self.play(Create(hl_on), run_time=0.6)
            # seven matrix cards (one check each), on the right
            cards = VGroup(*[chip(s, PEOPLE["Nadir"], size=20) for s in SERVICES7])
            grid_pos = [[2.05 + 1.6 * (i % 3), -0.4 - 0.62 * (i // 3), 0] for i in range(9)]
            for c, p in zip(cards, grid_pos):
                c.move_to(p)
            mlab = sans("matrix: one check per service", 20, S.GREY).move_to([3.65, 0.15, 0])
            vo.wait_until("ran seven")
            self.play(FadeIn(mlab), LaggedStart(*[FadeIn(c, scale=0.8) for c in cards], lag_ratio=0.12),
                      run_time=1.5)
            vo.wait_until("It already set")
            hl_key = SurroundingRectangle(panel.rows[6], color=QUERY_C, buff=0.06, corner_radius=0.06)
            note = serif("the fake keys were there from day one", 26, QUERY_C)
            note.next_to(panel, DOWN, buff=0.15).align_to(panel, LEFT)
            self.play(ReplacementTransform(hl_on, hl_key), run_time=0.6)
            self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining(0.1))

        # 2 ---------------------------------------------------------------- 7 -> 8 -> 9
        with self.voiceover(SAY[1]) as vo:
            web = chip("web", PEOPLE["Nadir"], size=20).move_to(grid_pos[7])
            web_d = mono("10-19", 20, S.GREY).next_to(web, DOWN, buff=0.08)
            count = mono("7", 30, S.WHITE)
            count_l = VGroup(count, sans("services", 22, S.GREY)).arrange(RIGHT, buff=0.15)
            count_l.move_to([3.65, -2.5, 0])
            self.play(FadeIn(count_l), run_time=0.4)
            self.play(FadeIn(web, scale=1.3), FadeIn(web_d), Flash(dx("10-19") * RIGHT + LANE_Y["Nadir"] * UP,
                                                                     color=S.GOLD, line_length=0.15),
                      Transform(count, mono("8", 30, S.WHITE).move_to(count)), run_time=0.8)
            vo.wait_until("and the reranker")
            rx = dx("11-06")
            m3 = VGroup(Dot([rx, AXIS_Y, 0], radius=0.07, color=S.WHITE),
                        stamp("M3", S.GREY, size=20, angle=0.0).move_to([rx, AXIS_Y + 0.36, 0]))
            rer = chip("reranker", S.WHITE, size=20).move_to(grid_pos[8])
            rer_d = mono("11-06", 20, S.GREY).next_to(rer, DOWN, buff=0.08)
            self.play(FadeIn(m3), run_time=0.4)
            self.play(TransformFromCopy(m3[0], rer), FadeIn(rer_d),
                      Transform(count, mono("9", 30, S.WHITE).move_to(count)), run_time=0.9)
            tally = VGroup(mono("tests.yml: 2 jobs, 10 checks by M3", 20, S.WHITE),
                           sans("(9 services + compose)", 20, S.GREY)).arrange(DOWN, buff=0.08)
            tally.next_to(count_l, DOWN, buff=0.25)
            if tally.get_right()[0] > 6.5:
                tally.shift(LEFT * (tally.get_right()[0] - 6.5))
            self.play(FadeIn(tally), run_time=0.5)
            self.wait(vo.remaining(0.1))

        # 3 ---------------------------------------------------------------- one week in November
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(panel, hl_key, note, cards, mlab, web, web_d, rer, rer_d, count_l, tally)),
                      run_time=0.6)
            x23 = dx("11-23")
            wk = Rectangle(width=dx("11-26") - x23 + 0.3, height=LANE_Y["Nadir"] - LANE_Y["Helen"] + 0.5,
                           stroke_width=0).set_fill(S.WHITE, 0.06)
            wk.move_to([(x23 + dx("11-26")) / 2, (LANE_Y["Nadir"] + LANE_Y["Helen"]) / 2, 0])
            wlab = sans("11-23 → 11-26: one week", 20, S.GREY)
            wlab.move_to([6.4 - wlab.width / 2, 0.38, 0])
            self.play(FadeIn(wk), FadeIn(wlab), FadeOut(git_tag), run_time=0.6)
            vo.wait_until("Lint rules")
            dots, chips23 = VGroup(), VGroup()
            for who, label in [("Marco", "ruff"), ("Junyi", "mock mode"), ("Helen", "test seeds")]:
                y = LANE_Y[who]
                d = Dot([x23, y, 0], radius=0.06, color=PEOPLE[who])
                c = chip(label, PEOPLE[who], size=20, fill=0.25)
                c.next_to(d, LEFT, buff=0.08)
                dots.add(d)
                chips23.add(c)
            self.play(FadeIn(dots[0]), FadeIn(chips23[0], shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("mock mode the same")
            self.play(FadeIn(dots[1]), FadeIn(chips23[1], shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("and the first integration")
            self.play(FadeIn(dots[2]), FadeIn(chips23[2], shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("On November twenty-sixth")
            cx = dx("11-26")
            c_icon = doc_glyph("#9FB4FF", width=0.34, height=0.42, lines=3).move_to([cx, LANE_Y["Junyi"], 0])
            # old file summary card (bottom left), new file (bottom right)
            old = VGroup(mono("tests.yml", 26, S.WHITE), sans("M2 – M3", 20, S.GOLD),
                         mono("2 jobs · 10 checks", 22, S.GREY)).arrange(DOWN, buff=0.12)
            old_bg = RoundedRectangle(width=old.width + 0.6, height=old.height + 0.45, corner_radius=0.14,
                                      stroke_color=S.GOLD, stroke_width=2).move_to(old)
            old_g = VGroup(old_bg, old).move_to([-4.3, -0.95, 0])
            self.play(FadeIn(old_g), run_time=0.5)
            self.play(FadeIn(c_icon, shift=DOWN * 1.2), run_time=0.6, rate_func=rush_into)
            c_name = mono("ci.yml", 20, S.WHITE).next_to(c_icon, UP, buff=0.06)
            m4 = stamp("M4", "#9FB4FF", size=20, angle=0.0).next_to(c_name, LEFT, buff=0.12)
            self.play(FadeIn(c_name), FadeIn(m4, scale=1.4),
                      t_icon.animate.set_opacity(0.25), m2.animate.set_opacity(0.25), run_time=0.6)
            new_head = VGroup(mono("ci.yml", 30, S.WHITE), sans("261 lines · M4", 20, "#9FB4FF")
                              ).arrange(RIGHT, buff=0.25).move_to([2.6, -0.3, 0])
            jobs = VGroup(*[chip(j, CODE_C, size=20) for j in JOBS6])
            jobs.arrange_in_grid(rows=2, cols=3, buff=(0.25, 0.25)).move_to([2.6, -1.25, 0])
            arr = Arrow(old_g.get_right(), [jobs.get_left()[0] - 0.25, -0.95, 0], color=S.GREY, buff=0.15,
                        stroke_width=3)
            src = c_icon.get_center()
            self.play(FadeIn(new_head, shift=DOWN * 0.1), GrowArrow(arr), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(j, target_position=src, scale=0.3) for j in jobs], lag_ratio=0.12),
                      run_time=1.4)
            vo.wait_until("committed under your account")
            self.play(Indicate(names[2], color="#9FB4FF", scale_factor=1.3),
                      lanes[2].animate.set_stroke(opacity=1, width=4), run_time=0.8)
            vo.wait_until("six jobs")
            tally2 = mono("6 jobs · 14 checks", 24, S.WHITE).next_to(jobs, DOWN, buff=0.3)
            self.play(FadeIn(tally2, scale=1.1), run_time=0.5)
            vo.wait_until("and a browser")
            self.play(Indicate(jobs[5], color=QUERY_C, scale_factor=1.2), run_time=0.8)
            vo.wait_until("The old file")
            twice = VGroup(serif("ran twice per PR push", 26, BAD_C))
            tw_bg = RoundedRectangle(width=twice.width + 0.4, height=twice.height + 0.3, corner_radius=0.1,
                                     stroke_color=BAD_C, stroke_width=2).move_to(twice)
            tw = VGroup(tw_bg, twice).next_to(old_g, DOWN, buff=0.3)
            self.play(FadeIn(tw, shift=UP * 0.1), run_time=0.6)
            pushes = VGroup(chip("push", S.GREY, size=20), chip("pull_request", S.GREY, size=20)
                            ).arrange(RIGHT, buff=0.15).next_to(tw, DOWN, buff=0.2)
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.1) for p in pushes], lag_ratio=0.4), run_time=0.8)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
