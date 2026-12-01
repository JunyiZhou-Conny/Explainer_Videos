"""S09 · Coverage, and what it cannot say (NineToOne). READ IN CODE ci.yml:81 (--cov … --cov-fail-under=50),
ci.yml:116-134 (the coverage job: download-artifact, no checkout, lines-valid + line-rate -> one Markdown table).
TEAM NOTES the per-service table (docs/milestone4/ci/README.md:28-38) and 41 % on milestone3; MEASURED 42 % with only
the pre-M4 test files, 100 % now. Retrieve 86 % = 1,594 of 1,861 lines (TEAM NOTES / MEASURED).

Decision: the brief's per-file heat map of retrieve is drawn as a 10 x 10 waffle (one square ~ 1 % of retrieve's
lines), because per-file statement counts are not in the evidence; the totals are real.

1. The --cov-fail-under=50 flag; nine bars against a RED dashed 50 % line.
2. kb-sync: 42 % -> 100 % with Stubber.
3. NineToOne: nine runners leave coverage.xml in GitHub storage; a tenth runner with no checkout reads them all.
4. The honest reading: lines ran, not checked; line, not branch.
5. Quick check q4.
6. End of part 1: the job graph with the first three jobs lit.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, COVERAGE, COV_FLOOR, DATA_C, KB_SYNC_BEFORE, NARRATION, QUERY_C, RETRIEVE_LINES,
                    RUNNER_C, STORE_C, UNIT_SERVICES, UNIT_TOTAL, check_chip, chip, doc_glyph, evidence_tag, journey,
                    mono, quick_check, runner_box, sans, serif, storage_strip, text_panel)

SAY = NARRATION["S09"]
BASE_Y, SCALE = -2.45, 3.3 / 100      # bar baseline and units per percent
X0, DX = -5.9, 1.38


def bar_x(i: int) -> float:
    return X0 + i * DX


def cov_bar(i: int, value: float, color=CODE_C) -> Rectangle:
    h = max(0.01, value * SCALE)
    return Rectangle(width=0.72, height=h, stroke_color=color, stroke_width=2).set_fill(color, 0.45).move_to(
        [bar_x(i), BASE_Y + h / 2, 0])


def fix_indent(panel: VGroup, lines: list[str], size: float) -> VGroup:
    """text_panel loses leading spaces on screen: shift each indented row right by its space count."""
    cw = mono("x" * 20, size).width / 20
    left = panel.bg.get_left()[0]
    for row, ln in zip(panel.rows, lines):
        n = len(ln) - len(ln.lstrip(" "))
        if n:
            row.shift(RIGHT * n * cw)
    need = max(r.get_right()[0] for r in panel.rows) - left + 0.25
    if need > panel.bg.width:
        panel.bg.stretch_to_fit_width(need, about_edge=LEFT)
    return panel


def tpanel(lines: list[str], size: float = 22, **kw) -> VGroup:
    return fix_indent(text_panel(lines, size=size, **kw), lines, size)


def mini_runner(name: str, width: float = 1.4, height: float = 1.0) -> VGroup:
    fr = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=RUNNER_C, stroke_width=2)
    t = mono(name, 20, S.WHITE).next_to(fr.get_top(), DOWN, buff=0.1)
    if t.width > width - 0.12:
        t.scale_to_fit_width(width - 0.12)
    g = VGroup(fr, t)
    g.frame, g.label = fr, t
    return g


class NineToOne(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the gate and nine bars
        with self.voiceover(SAY[0]) as vo:
            jr = journey("unit", y=3.3, size=20)
            self.play(FadeIn(jr), run_time=0.5)
            cmd = tpanel(["--cov=${{ matrix.package }} --cov-report=xml --cov-fail-under=50"], size=20,
                             t2c={"--cov-fail-under=50": QUERY_C, "--cov=${{ matrix.package }}": QUERY_C})
            cmd.move_to([-0.4, 2.45, 0])
            csrc = VGroup(mono("ci.yml:81", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            csrc.next_to(cmd, DOWN, buff=0.1).align_to(cmd, RIGHT)
            self.play(FadeIn(cmd), FadeIn(csrc), run_time=0.6)
            names = UNIT_SERVICES
            base = Line([X0 - 0.55, BASE_Y, 0], [bar_x(8) + 0.55, BASE_Y, 0], color=S.GREY, stroke_width=2)
            labs = VGroup(*[mono(n, 20, S.GREY).move_to([bar_x(i), BASE_Y - 0.28, 0]) for i, n in enumerate(names)])
            for lb in labs:
                if lb.width > 1.3:
                    lb.scale_to_fit_width(1.3)
            self.play(Create(base), FadeIn(labs), run_time=0.6)
            vo.wait_until("share of our lines")
            trackers = [ValueTracker(0) for _ in names]
            bars = VGroup()
            vals = VGroup()
            for i, n in enumerate(names):
                b = always_redraw(lambda i=i: cov_bar(i, trackers[i].get_value()))
                v = always_redraw(lambda i=i: mono(f"{int(round(trackers[i].get_value()))}", 20, S.WHITE).move_to(
                    [bar_x(i), BASE_Y + trackers[i].get_value() * SCALE + 0.2, 0]))
                bars.add(b)
                vals.add(v)
            self.add(bars, vals)
            self.play(*[t.animate.set_value(COVERAGE[n]) for t, n in zip(trackers, names)], run_time=2.0)
            unit_t = sans("% of lines run", 20, S.GREY).move_to([-5.6, 1.4, 0])
            tn = evidence_tag("notes", "docs/milestone4/ci/README.md").move_to([0, -3.3, 0])
            self.play(FadeIn(unit_t), FadeIn(tn), run_time=0.4)

            vo.wait_until("Each service must stay")
            fy = BASE_Y + COV_FLOOR * SCALE
            floor = DashedLine([X0 - 0.55, fy, 0], [bar_x(8) + 0.5, fy, 0], color=BAD_C, stroke_width=3,
                               dash_length=0.12)
            flab = mono("50 %", 22, BAD_C).next_to(floor, RIGHT, buff=0.12)
            self.play(Create(floor), FadeIn(flab), run_time=0.8)
            vo.wait_until("or its unit check")
            red = check_chip("unit", "failed").move_to([5.6, 1.1, 0])
            below = sans("below 50 % →", 20, BAD_C).next_to(red, LEFT, buff=0.15)
            self.play(FadeIn(red, shift=DOWN * 0.1), FadeIn(below), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- kb-sync 42 -> 100
        with self.voiceover(SAY[1]) as vo:
            k = names.index("kb-sync")
            self.play(FadeOut(VGroup(cmd, csrc, red, below)), run_time=0.4)
            note = VGroup(mono("kb-sync", 22, S.WHITE),
                          serif("41 % on milestone3 (team) · 42 % re-measured with only the old test files", 22,
                                S.GREY)).arrange(RIGHT, buff=0.25)
            note.move_to([0, 2.45, 0])
            meas = evidence_tag("measured").next_to(note, DOWN, buff=0.12).align_to(note, RIGHT)
            hl = SurroundingRectangle(labs[k], color=QUERY_C, buff=0.06)
            self.play(FadeIn(note), FadeIn(meas), Create(hl), run_time=0.6)
            self.play(trackers[k].animate.set_value(KB_SYNC_BEFORE), run_time=1.0)
            bars[k].clear_updaters()
            bars[k].add_updater(lambda m: m.become(cov_bar(k, trackers[k].get_value(),
                                                           BAD_C if trackers[k].get_value() < COV_FLOOR else CODE_C)))
            self.wait(0.1)
            vo.wait_until("Queuing every AWS call")
            stub = chip("Stubber", "#7FA7C0", size=20).move_to([bar_x(k), 1.45, 0])
            dates = VGroup(chip("11-26", S.GREY, size=20), chip("11-26", S.GREY, size=20)).arrange(RIGHT, buff=0.15)
            dates.next_to(stub, RIGHT, buff=0.3)
            self.play(FadeIn(stub, shift=DOWN * 0.15), FadeIn(dates), run_time=0.5)
            self.play(trackers[k].animate.set_value(100), run_time=2.0)
            self.play(Flash(bars[k].get_top(), color=QUERY_C, flash_radius=0.4), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- NineToOne
        with self.voiceover(SAY[2]) as vo:
            for b in bars:
                b.clear_updaters()
            for v in vals:
                v.clear_updaters()
            self.play(FadeOut(VGroup(bars, vals, base, labs, floor, flab, unit_t, tn, note, meas, hl, stub, dates)),
                      run_time=0.5)
            strip = storage_strip(width=12.6, height=1.25, size=20).move_to([0, 2.25, 0])
            strip.frame.move_to(strip[0])      # the kit leaves .frame (used by .slot) unmoved
            runners = VGroup(*[mini_runner(n) for n in names]).arrange(RIGHT, buff=0.02).move_to([0, 0.35, 0])
            files = VGroup()
            for r in runners:
                g = doc_glyph(STORE_C, width=0.34, height=0.44).next_to(r.label, DOWN, buff=0.12)
                files.add(g)
            xml = mono("coverage.xml", 20, STORE_C).next_to(runners, DOWN, buff=0.15)
            self.play(FadeIn(strip), FadeIn(runners), FadeIn(files), FadeIn(xml), run_time=0.7)
            # dissolve each runner, its coverage.xml rises into storage
            slots = VGroup()
            moves = []
            for i, (r, f) in enumerate(zip(runners, files)):
                p = strip.slot(i, 9)
                lab = mono(names[i], 20, S.GREY).move_to([p[0], p[1] - 0.3, 0])
                if lab.width > 1.3:
                    lab.scale_to_fit_width(1.3)
                slots.add(lab)
                moves.append(AnimationGroup(f.animate.move_to([p[0], p[1] + 0.2, 0]), FadeOut(r), FadeIn(lab)))
            self.play(LaggedStart(*moves, lag_ratio=0.12), FadeOut(xml), run_time=2.0)

            vo.wait_until("It is the only job")
            cov = runner_box(width=4.6, height=2.3, sub="coverage", size=20).move_to([-3.85, -1.2, 0])
            slot = DashedVMobject(RoundedRectangle(width=2.0, height=0.8, corner_radius=0.08, stroke_color=S.GREY,
                                                   stroke_width=2), num_dashes=30)
            slot.move_to(cov.frame.get_center() + DOWN * 0.15 + LEFT * 0.9)
            slot_t = serif("our code", 22, S.GREY).move_to(slot)
            x_ = VGroup(Line(slot.get_corner(DL), slot.get_corner(UR), color=BAD_C, stroke_width=4),
                        Line(slot.get_corner(UL), slot.get_corner(DR), color=BAD_C, stroke_width=4))
            self.play(FadeIn(cov), FadeIn(slot), FadeIn(slot_t), run_time=0.5)
            self.play(Create(x_), run_time=0.4)
            code = tpanel(["coverage:",
                               "  needs: unit",
                               "  steps:",
                               "    - uses: actions/download-artifact@v4",
                               "      with: {pattern: unit-*}"], size=20)
            code.move_to([3.15, -1.0, 0]); code.shift(RIGHT * (6.4 - code.get_right()[0]))
            ring = SurroundingRectangle(code.rows[3], color=QUERY_C, buff=0.06, stroke_width=2.5)
            nock = mono("no actions/checkout", 22, BAD_C).next_to(code, DOWN, buff=0.2).align_to(code, LEFT)
            src = VGroup(mono("ci.yml:116-134", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            src.next_to(nock, DOWN, buff=0.12).align_to(nock, LEFT)
            self.play(FadeIn(code), FadeIn(src), run_time=0.5)
            self.play(Create(ring), FadeIn(nock, shift=UP * 0.1), run_time=0.6)

            vo.wait_until("It just collects")
            dst = cov.frame.get_center() + RIGHT * 1.1 + DOWN * 0.15
            copies = VGroup(*[f.copy() for f in files])
            self.play(LaggedStart(*[c.animate.move_to(dst + RIGHT * 0.06 * (i - 4) + UP * 0.03 * (i - 4))
                                    for i, c in enumerate(copies)], lag_ratio=0.1), run_time=1.6)
            reads = VGroup(mono("lines-valid", 20, QUERY_C), mono("line-rate", 20, QUERY_C)
                           ).arrange(DOWN, buff=0.05, aligned_edge=LEFT).next_to(cov, DOWN, buff=0.15).align_to(cov, LEFT)
            self.play(FadeIn(reads), run_time=0.4)

            vo.wait_until("prints one table")
            rows = ["| Service  | Coverage | Minimum |", "|----------|----------|---------|"]
            for n in sorted(names):
                rows.append(f"| {n:<8} | {COVERAGE[n]:>7}% | 50%     |")
            tab = tpanel(rows, size=20)
            tab.move_to([3.4, -0.9, 0])
            if tab.get_top()[1] > 1.35:
                tab.shift(DOWN * (tab.get_top()[1] - 1.35))
            self.play(FadeOut(VGroup(code, ring, nock, src)), run_time=0.4)
            self.play(FadeIn(tab, shift=LEFT * 0.2), run_time=0.8)
            vo.wait_until("because jobs share nothing")
            share = serif("jobs share only what they upload", 24, S.WHITE)
            share.next_to(reads, DOWN, buff=0.12).align_to(cov, LEFT)
            self.play(Indicate(strip[0], color=STORE_C, scale_factor=1.02), FadeIn(share), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the honest reading
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(strip, files, slots, cov, slot, slot_t, x_, copies, reads, tab, share)),
                      run_time=0.5)
            ran, total = RETRIEVE_LINES
            cap = serif(f"86 % = {ran:,} of {total:,} lines ran.", 30, S.WHITE).move_to([-3.1, 2.62, 0])
            sq = VGroup(*[Square(0.3, stroke_color=S.GREY_DARK, stroke_width=1).set_fill(S.GREY_DARK, 0.6)
                          for _ in range(100)]).arrange_in_grid(10, 10, buff=0.06).move_to([-3.4, -0.45, 0])
            legend = VGroup(sans("retrieve · 1 square ≈ 1 % of its lines", 20, S.GREY),
                            evidence_tag("notes")).arrange(DOWN, buff=0.1).next_to(sq, DOWN, buff=0.15)
            self.play(FadeIn(sq), FadeIn(legend), run_time=0.5)
            vo.wait_until("Eighty-six percent for retrieve")
            self.play(LaggedStart(*[s.animate.set_fill(CODE_C, 0.8).set_stroke(CODE_C) for s in sq[:86]],
                                  lag_ratio=0.02), run_time=2.0)
            self.play(FadeIn(cap), run_time=0.5)

            vo.wait_until("Not that they were checked")
            notc = serif("Not 'were checked'.", 30, QUERY_C).next_to(cap, RIGHT, buff=0.25)
            self.play(FadeIn(notc), run_time=0.4)
            demo1 = tpanel(["def double(x):",
                                "    return x * 3",
                                "def test_double():",
                                "    double(2)"], size=22)
            demo1.move_to([3.4, 0.95, 0]); demo1.shift(RIGHT * (0.6 - demo1.get_left()[0]))
            gut1 = VGroup(*[Dot(radius=0.055, color=S.GREY_DARK).move_to([demo1.bg.get_left()[0] + 0.1,
                                                                        demo1.rows[i].get_y(), 0])
                            for i in (0, 1)])
            self.play(FadeIn(demo1), FadeIn(gut1), run_time=0.5)
            vo.wait_until("a test can run a line")
            tok = Dot(radius=0.09, color=QUERY_C).move_to(demo1.rows[3].get_right())
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(demo1.rows[0].get_right() + RIGHT * 0.15), run_time=0.6)
            self.play(gut1.animate.set_color(S.GREEN), FadeOut(tok), run_time=0.4)
            vo.wait_until("assert nothing")
            noa = VGroup(VGroup(mono("ran ✓", 22, S.GREEN), mono("checked ✗", 22, BAD_C)).arrange(RIGHT, buff=0.3),
                         serif("no assert: even the wrong x * 3 passes", 22, S.GREY)
                         ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(demo1, DOWN, buff=0.15).align_to(demo1, LEFT)
            self.play(FadeIn(noa), run_time=0.5)

            vo.wait_until("And it is line coverage")
            demo2 = tpanel(["if x > 0: x = x * 2", "return x"], size=22)
            demo2.move_to([3.4, -1.85, 0]).align_to(demo1, LEFT)
            gut2 = VGroup(*[Dot(radius=0.055, color=S.GREY_DARK).move_to([demo2.bg.get_left()[0] + 0.1,
                                                                        demo2.rows[i].get_y(), 0])
                            for i in (0, 1)])
            ill = evidence_tag("illustration").next_to(demo2, RIGHT, buff=0.2)
            self.play(FadeIn(demo2), FadeIn(gut2), FadeIn(ill), run_time=0.5)
            vo.wait_until("so an if that was always true")
            self.play(gut2.animate.set_color(S.GREEN), run_time=0.4)
            never = serif("x ≤ 0 never tested · line still green", 22, BAD_C).next_to(demo2, DOWN, buff=0.12)
            never.align_to(demo2, LEFT)
            self.play(FadeIn(never), Indicate(demo2.rows[0], color=QUERY_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- quick check q4
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(cap, notc, sq, legend, demo1, gut1, noa, demo2, gut2, ill, never)), run_time=0.5)
            qc = quick_check("Coverage job red, every unit job green. Possible?", size=28).move_to([0, 2.2, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Is that possible")
            units = VGroup(*[check_chip(n, "passed") for n in names]).arrange_in_grid(2, 5, buff=(0.2, 0.2))
            units.move_to([-1.6, 0.55, 0])
            covc = check_chip("coverage", "failed").next_to(units, RIGHT, buff=0.9)
            self.play(LaggedStart(*[FadeIn(u) for u in units], lag_ratio=0.05), FadeIn(covc), run_time=0.9)

            vo.wait_until("Only if a report went missing")
            slots = VGroup()
            for i in range(9):
                if i == 4:
                    s = DashedVMobject(RoundedRectangle(width=0.4, height=0.5, corner_radius=0.05,
                                                        stroke_color=BAD_C, stroke_width=2), num_dashes=16)
                else:
                    s = doc_glyph(STORE_C, width=0.34, height=0.44)
                slots.add(s)
            slots.arrange(RIGHT, buff=0.45).move_to([0, -1.05, 0])
            slab = mono("coverage.xml × 9 ?", 20, S.GREY).next_to(slots, UP, buff=0.2)
            self.play(FadeIn(slots), FadeIn(slab), run_time=0.5)
            self.play(Indicate(slots[4], color=BAD_C, scale_factor=1.4), run_time=0.6)
            self.play(Indicate(slots[4], color=BAD_C, scale_factor=1.4), run_time=0.6)
            vo.wait_until("it does not run tests")
            rd = serif("it reads files · it runs no tests", 24, S.GREY).next_to(slots, DOWN, buff=0.3)
            self.play(FadeIn(rd), run_time=0.4)
            vo.wait_until("The fifty percent gate")
            gate = serif("the 50 % gate lives in each unit job", 28, QUERY_C).move_to([0, -2.85, 0])
            self.play(FadeIn(gate, shift=UP * 0.1), Indicate(units, color=QUERY_C, scale_factor=1.03), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- end of part 1
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(qc, units, covc, slots, slab, rd, gate)), run_time=0.5)
            end = sans("END OF PART 1", 22, S.GREY).move_to([0, 2.6, 0])
            lint = check_chip("lint", "passed").move_to([-5.6, 0.75, 0])
            grid = VGroup(*[check_chip(n, "passed") for n in names]).arrange_in_grid(3, 3, buff=(0.15, 0.15))
            grid.move_to([-1.25, 1.1, 0])
            ulab = sans("unit × 9", 20, S.GREY).next_to(grid, UP, buff=0.1)
            covn = check_chip("coverage", "passed").move_to([3.6, 1.1, 0])
            integ = check_chip("integration", "pending").move_to([-1.25, -0.75, 0])
            build = check_chip("build", "pending").move_to([-1.25, -1.6, 0])
            system = check_chip("system", "pending").move_to([3.6, -1.6, 0])

            def edge(a, b, lit=True):
                return Arrow(a.get_right(), b.get_left(), buff=0.1, stroke_width=2.5,
                             color=S.WHITE if lit else S.GREY_DARK, max_tip_length_to_length_ratio=0.12)
            edges = VGroup(edge(lint, grid), edge(grid, covn), edge(lint, integ, False), edge(lint, build, False),
                           edge(build, system, False))
            self.play(FadeIn(end), FadeIn(lint), run_time=0.4)
            self.play(GrowArrow(edges[0]), FadeIn(grid), FadeIn(ulab), run_time=0.7)
            self.play(GrowArrow(edges[1]), FadeIn(covn), run_time=0.5)
            self.play(*[GrowArrow(e) for e in edges[2:]], FadeIn(integ), FadeIn(build), FadeIn(system), run_time=0.6)
            vo.wait_until("Six hundred fifty-three")
            c1 = serif(f"{UNIT_TOTAL} unit tests, each checking one piece.", 28, S.WHITE).move_to([0, -2.55, 0])
            self.play(FadeIn(c1), run_time=0.5)
            vo.wait_until("None of them")
            c2 = serif("None of them has ever seen two pieces talk.", 28, QUERY_C).next_to(c1, DOWN, buff=0.15)
            self.play(FadeIn(c2), Indicate(VGroup(integ, build, system), color=S.WHITE, scale_factor=1.05),
                      run_time=0.8)
            self.wait(max(0.1, vo.remaining()))
        self.wait(2.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
