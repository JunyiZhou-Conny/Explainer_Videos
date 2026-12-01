"""S05 · Who built what, and who can explain it.

1. A small replay of S01's picture (page, web, retrieve) and a thin #9FB4FF thread from six labels to "Conny".
2. The anonymised plan-vs-git table: four columns fill one by one (role labels only, an illustration).
3. Differing cells get soft amber outlines (never RED), matching rows a WHITE tick; the last column fills with "?".
4. The rehearsal panel (presenters rotate round a ring, owners only correct); "?" → ticks; GREEN closing card.
No names, no hashes, no counts, no dates on screen (BRIEF: the named matrix stays private).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AMBER_C, CODE_C, JUNYI_C, LAPTOP_URL, NARRATION, OK_C, browser, chip, clear, container,
                    mark_ok, mono, sans, serif, source_tag, token)

SAY = NARRATION["S05"]

ITEMS = [("just demo", "The just demo"), ("docker-compose.mock.yml", "the mock override"),
         ("web health check", "the web health check"), ("retrieve on 127.0.0.1:8080", "retrieve's local-only"),
         ("fake slot in the provider registry", "the fake slot"), ("mock badge", "and the mock badge")]

ROWS = ["design doc", "frontend", "one command", "CI", "tests", "test docs"]
COLS = ["plan owner", "README owner", "git author\nof key files", "can explain it?"]
# An illustration of the pattern only (not our real assignments, which stay private).
CELLS = [["owner A", "owner A", "owner A"],
         ["owner B", "owner B", "another teammate"],
         ["owner C", "owner C", "owner C"],
         ["owner D", "buddy", "another teammate"],
         ["owner E", "owner E", "owner E"],
         ["owner F", "owner F", "buddy"]]


class WhoCanExplain(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- Conny's thread
        with self.voiceover(SAY[0]) as vo:
            lap = RoundedRectangle(width=6.0, height=4.6, corner_radius=0.15, stroke_color=S.GREY, stroke_width=2)
            lap.move_to(LEFT * 3.5 + DOWN * 0.1)
            lap_l = sans("LAPTOP", 20, S.GREY).next_to(lap, DOWN, buff=0.1).align_to(lap, LEFT)
            br = browser(width=2.95, height=1.9, url="localhost:8765", size=20).move_to(lap.get_corner(UL) + [1.65, -1.3, 0])
            badge = chip("Mock mode", S.PINK, size=20, mono_font=False)
            badge.move_to(br.body).shift(DOWN * 0.25)
            web = container("web", width=2.2, height=1.0, name_size=24).move_to(lap.get_corner(UR) + [-1.35, -1.1, 0])
            ret = container("retrieve", width=2.2, height=1.0, name_size=24).move_to(lap.get_corner(DR) + [-1.35, 1.0, 0])
            term = VGroup(mono("$ just demo", 20, S.WHITE)).move_to(lap.get_corner(DL) + [1.2, 0.6, 0])
            a1 = Arrow(br.get_right(), web.get_left(), buff=0.1, color=S.PINK, stroke_width=3, tip_length=0.15)
            a2 = Arrow(web.get_bottom(), ret.get_top(), buff=0.1, color=CODE_C, stroke_width=3, tip_length=0.15)
            pic = VGroup(lap, lap_l, br, badge, web, ret, term, a1, a2)
            self.play(FadeIn(pic), run_time=0.9)
            tk = token()
            self.add(tk.move_to(br.get_right()))
            self.play(MoveAlongPath(tk, Line(br.get_right(), web.get_left())), run_time=0.5)
            self.play(MoveAlongPath(tk, Line(web.get_bottom(), ret.get_top())), run_time=0.5)
            self.remove(tk)
            name = chip("Conny", JUNYI_C, size=24, mono_font=False).move_to([4.6, 3.15, 0])
            self.play(FadeIn(name, shift=DOWN * 0.1), run_time=0.5)
            targets = [term, None, web, ret, web, badge]
            labs = VGroup(*[mono(t, 20, JUNYI_C) for t, _ in ITEMS]).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
            labs.move_to([3.3, -0.1, 0]).align_to([0.9, 0, 0], LEFT)
            spine = Line([0.7, labs[0].get_center()[1], 0], [0.7, labs[-1].get_center()[1], 0],
                         stroke_color=JUNYI_C, stroke_width=1.5)
            to_name = Line(spine.get_top(), name.get_left(), stroke_color=JUNYI_C, stroke_width=1.5)
            to_name.put_start_and_end_on([0.7, labs[0].get_center()[1], 0], name.get_left() + LEFT * 0.05)
            for (txt, anchor), lab, tgt in zip(ITEMS, labs, targets):
                vo.wait_until(anchor)
                stub = Line([0.7, lab.get_center()[1], 0], lab.get_left() + LEFT * 0.08, stroke_color=JUNYI_C,
                            stroke_width=1.5)
                anims = [FadeIn(lab, shift=RIGHT * 0.15), Create(stub)]
                if tgt is not None:
                    anims.append(Indicate(tgt, color=JUNYI_C, scale_factor=1.06))
                self.play(*anims, run_time=0.6)
                self.add(stub)
            self.play(Create(spine), Create(to_name), run_time=0.6)
            vo.wait_until("Those first minutes")
            cap = serif("the grader's first minutes: your commits", 26, S.WHITE).move_to([0, -3.15, 0])
            tag = source_tag("code", "git", size=20).next_to(cap, RIGHT, buff=0.3)
            VGroup(cap, tag).move_to([0, -3.15, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), FadeIn(tag), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        clear(self)

        # 2 ---------------------------------------------------------------- the anonymised table
        x_row, xs = -5.1, [-2.15, 0.45, 3.05, 5.45]
        ys = [1.55 - i * 0.62 for i in range(len(ROWS))]
        heads = VGroup(*[sans(c, 20, S.GREY).move_to([x, 2.4, 0]) for c, x in zip(COLS, xs)])
        rlabs = VGroup(*[serif(r, 22, S.WHITE).move_to([x_row, y, 0]) for r, y in zip(ROWS, ys)])
        for r in rlabs:
            r.shift(RIGHT * (-6.3 - r.get_left()[0]))
        rules = VGroup(*[Line([-6.4, y - 0.31, 0], [6.5, y - 0.31, 0], stroke_color=S.GREY_DARK, stroke_width=1.2)
                         for y in [ys[0] + 0.62] + ys])
        cells = [[serif(CELLS[i][j], 20, S.GREY).move_to([xs[j], ys[i], 0]) for j in range(3)] for i in range(len(ROWS))]
        cols = [VGroup(*[cells[i][j] for i in range(len(ROWS))]) for j in range(3)]
        illus = sans("AN ILLUSTRATION · role labels only · not the real assignments", 20, S.GREY).move_to([0, 3.3, 0])
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(illus), FadeIn(heads), FadeIn(rlabs), Create(rules), run_time=1.0)
            for col, anchor in zip(cols, ["Who did the plan", "Who does the README", "Whose account"]):
                vo.wait_until(anchor)
                self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.08) for c in col], lag_ratio=0.1), run_time=0.8)
            vo.wait_until("People pair")
            why = VGroup(*[chip(t, S.GREY, size=20, mono_font=False) for t in
                           ["pair", "take over", "merge for others", "use tools"]]).arrange(RIGHT, buff=0.25)
            why.move_to([0, -2.6, 0])
            self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.1) for w in why], lag_ratio=0.25), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- amber, never red; the "?" column
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(why), run_time=0.3)
            outlines, ticks = VGroup(), VGroup()
            for i in range(len(ROWS)):
                vals = CELLS[i]
                if len(set(vals)) == 1:
                    ticks.add(mark_ok(0.26, S.WHITE).next_to(cells[i][2], RIGHT, buff=0.15))
                else:
                    for j in range(3):
                        if vals[j] != vals[0] or j == 0:
                            outlines.add(SurroundingRectangle(cells[i][j], color=AMBER_C, buff=0.08,
                                                              corner_radius=0.08, stroke_width=2.5))
            self.play(Create(outlines), run_time=1.0)
            self.play(Create(ticks), run_time=0.6)
            vo.wait_until("But a teaching fellow")
            qs = VGroup(*[mono("?", 26, S.YELLOW).move_to([xs[3], y, 0]) for y in ys])
            self.play(LaggedStart(*[FadeIn(q, scale=1.5) for q in qs], lag_ratio=0.12), run_time=1.0)
            vo.wait_until("and the course rule")
            cap = serif("anyone can be asked about any part of the repo", 26, S.WHITE)
            tag = source_tag("notes", size=20)
            ref = mono("team-tasks/README.md:3-4", 20, S.GREY)
            capg = VGroup(cap, VGroup(tag, ref).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.12).move_to([0, -2.85, 0])
            self.play(FadeIn(capg, shift=UP * 0.1), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the rehearsal, the cure
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(capg), FadeOut(illus), run_time=0.3)
            # keep a narrow left panel: the rows and the "can explain it?" column
            self.play(FadeOut(VGroup(*cols, outlines, ticks, heads[0], heads[1], heads[2], rules)), run_time=0.5)
            self.play(qs.animate.shift(LEFT * (xs[3] + 2.6)), heads[3].animate.shift(LEFT * (xs[3] + 2.6)),
                      run_time=0.8)
            # the rehearsal ring: presenters rotate one step, owners only correct
            ring_c = np.array([3.7, 0.55, 0])
            R = 1.25
            seats = []
            for k in range(4):
                ang = PI / 2 - k * PI / 2
                p = ring_c + R * np.array([np.cos(ang), np.sin(ang), 0])
                seats.append(p)
            ws = VGroup(*[RoundedRectangle(width=1.3, height=0.55, corner_radius=0.1, stroke_color=CODE_C,
                                           stroke_width=2).set_fill(CODE_C, 0.12).move_to(p) for p in seats])
            wl = VGroup(*[sans(f"part {k + 1}", 20, S.WHITE).move_to(w) for k, w in enumerate(ws)])
            heading = sans("THE REHEARSAL", 20, S.YELLOW).move_to([3.7, 2.85, 0])
            pres = VGroup(*[Dot(radius=0.11, color=S.YELLOW).move_to(seats[k] + RIGHT * 0.0) for k in range(4)])
            for d, w in zip(pres, ws):
                d.next_to(w, UP, buff=0.06)
            rtxt = VGroup(serif("everyone presents a workstream", 22, S.WHITE),
                          serif("they did not build;", 22, S.WHITE),
                          serif("its owner only corrects", 22, S.WHITE)).arrange(DOWN, buff=0.08)
            rtxt.move_to([3.7, -1.55, 0])
            rref = mono("team-tasks/README.md:479-490", 20, S.GREY).next_to(rtxt, DOWN, buff=0.12)
            self.play(FadeIn(heading), FadeIn(ws), FadeIn(wl), FadeIn(pres), run_time=0.8)
            arcs = VGroup(*[ArcBetweenPoints(seats[k] + (seats[(k + 1) % 4] - seats[k]) * 0.3,
                                             seats[k] + (seats[(k + 1) % 4] - seats[k]) * 0.7, angle=-PI / 4,
                                             color=S.YELLOW, stroke_width=2) for k in range(4)])
            self.play(Create(arcs), run_time=0.5)
            self.play(*[d.animate.next_to(ws[(k + 1) % 4], UP, buff=0.06) for k, d in enumerate(pres)],
                      run_time=1.2, rate_func=smooth)
            self.play(FadeIn(rtxt, shift=UP * 0.1), FadeIn(rref), run_time=0.7)
            vo.wait_until("So the goal")
            new_ticks = VGroup(*[mark_ok(0.32, S.WHITE).move_to(q) for q in qs])
            self.play(*[ReplacementTransform(q, t) for q, t in zip(qs, new_ticks)], run_time=0.8)
            vo.wait_until("The named owner")
            fin_t = VGroup(serif("The named owner can explain it,", 26, S.WHITE),
                           serif("and the person who wrote it can too.", 26, S.WHITE)).arrange(DOWN, buff=0.12)
            fin_fr = RoundedRectangle(width=fin_t.width + 0.8, height=fin_t.height + 0.55, corner_radius=0.16,
                                      stroke_color=OK_C, stroke_width=3).set_fill(S.BG, 0.97)
            fin = VGroup(fin_fr, fin_t.move_to(fin_fr)).move_to([2.95, 0.2, 0]).set_z_index(10)
            self.play(FadeOut(VGroup(heading, ws, wl, pres, arcs, rtxt, rref)), run_time=0.5)
            self.play(FadeIn(fin, scale=0.95), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        clear(self)
