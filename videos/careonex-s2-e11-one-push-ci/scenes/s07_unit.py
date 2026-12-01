"""S07 · Unit tests, the bottom of the pyramid (UnitLayer). READ IN CODE ci.yml:79-82 (the -m filter),
src/retrieve/pyproject.toml:50-56 (--strict-markers, markers), src/retrieve/tests/api/test_auth.py:11-34
(require_api_key called directly). MEASURED the per-service counts (653 collected; 654 rows in junit.xml because
reranker's test_train_slow.py is a module-level skip that gets one row). Test names on the junit sheet are real
reranker test names from the m4/ci branch.

1. Pyramid outline; the bottom layer fills with nine service blocks sized by count (+ evaluation 116 aside).
2. The -m filter as a gate that lets only unmarked tests through; --strict-markers turns a typo RED.
3. The bouncer: require_api_key(...) called directly; three cases travel in and come out.
4. "proves the rule, not that anyone sends the key" (-> part 2).
5. The junit.xml sheet scrolls: 654 rows, one GREY module row; 653 stays.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, FAKE_C, NARRATION, QUERY_C, UNIT_COUNTS, UNIT_TOTAL, EVAL_TESTS, chip,
                    course_tag, dashed_outline, evidence_tag, journey, mono, pyramid, sans, serif, status_badge,
                    sticky, text_panel)

SAY = NARRATION["S07"]
ORDER = ["retrieve", "voice", "reranker", "kb-sync", "chunk", "web", "extract", "data", "validate"]
SHADES = [CODE_C, "#3E9BB3"]

JUNIT_ROWS = [
    "test_schema_error_names_line",
    "test_row_checks",
    "test_leakage_checks",
    "test_class_balance_policies",
    "test_resolve_input_and_sha",
    "test_metric_lines",
    "test_summarize",
    "test_gpu_request",
    "test_train_slow.py",
    "test_refusals",
    "test_sagemaker_defaults",
    "test_local_defaults",
    "test_hyperparameter_round_trip",
    "test_resolve_report_to",
]
SKIP_ROW = 8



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

def light(j: VGroup, names) -> list:
    anims = []
    for n in names:
        bg, t = j.hop[n]
        anims += [bg.animate.set_fill(S.WHITE, 0.95).set_stroke(S.WHITE), t.animate.set_color(S.BG)]
    return anims


def test_card(name: str, marker: str | None) -> VGroup:
    t = mono(name, 20, S.WHITE)
    rows = [t]
    if marker:
        rows.insert(0, mono("@" + marker, 20, QUERY_C))
    inner = VGroup(*rows).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    fr = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.24, corner_radius=0.08,
                          stroke_color=S.GREY, stroke_width=1.8).set_fill(S.GREY_DARKER, 1)
    inner.move_to(fr)
    g = VGroup(fr, inner)
    g.frame = fr
    return g


class UnitLayer(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the pyramid's bottom layer
        with self.voiceover(SAY[0]) as vo:
            jr = journey("unit", y=3.3, size=20)
            ct = course_tag("L9", "09:12")
            ct.move_to([6.4 - ct.width / 2, -3.35, 0])
            self.play(FadeIn(jr), FadeIn(ct), run_time=0.6)
            py = pyramid(width=5.8, height=3.9, labels=False).move_to([-3.2, -0.55, 0])
            lab_i = mono("integration · 10", 20, S.GREY).next_to(py.layer["integration"], RIGHT, buff=-0.35)
            lab_s = mono("system · 11", 20, S.GREY).next_to(py.layer["system"], RIGHT, buff=-0.1)
            self.play(Create(py), run_time=1.2)
            self.play(FadeIn(lab_i), FadeIn(lab_s), run_time=0.4)
            bottom = py.layer["unit"]
            self.play(bottom.animate.set_stroke(S.WHITE, 3), run_time=0.4)

            vo.wait_until("A unit test checks")
            real = chip("real: one function", S.WHITE, size=20, fill=0.06)
            fake_t = mono("faked: everything it calls", 20, S.WHITE)
            fake = VGroup(dashed_outline(fake_t, FAKE_C, buff=0.13, num_dashes=40), fake_t)
            strip = VGroup(real, fake).arrange(RIGHT, buff=0.3)
            strip.move_to([-6.3 + strip.width / 2, 2.55, 0])
            self.play(FadeIn(real, shift=RIGHT * 0.1), run_time=0.5)
            self.play(FadeIn(fake, shift=RIGHT * 0.1), run_time=0.5)

            vo.wait_until("Each service has")
            # the list of nine services on the right
            rows = VGroup()
            for name in ORDER:
                r = VGroup(mono(name, 20, S.WHITE), mono(str(UNIT_COUNTS[name]), 20, S.GREY))
                r[0].move_to([1.6, 0, 0], aligned_edge=LEFT)
                r[1].move_to([4.2, 0, 0], aligned_edge=RIGHT)
                rows.add(r)
            for i, r in enumerate(rows):
                r.set_y(1.45 - i * 0.36)
            head = VGroup(sans("one folder + one environment each", 20, S.GREY)).next_to(rows, UP, buff=0.25)
            head.align_to(rows, LEFT)
            self.play(FadeIn(head), LaggedStart(*[FadeIn(r, shift=LEFT * 0.1) for r in rows], lag_ratio=0.08),
                      run_time=1.2)
            # slices inside the bottom layer, width = count
            zone_w, zone_h = 3.7, 0.72
            zone_c = bottom.get_center() + UP * 0.05
            x = zone_c[0] - zone_w / 2
            slices = VGroup()
            for i, name in enumerate(ORDER):
                w = max(0.035, zone_w * UNIT_COUNTS[name] / UNIT_TOTAL)
                s = Rectangle(width=w, height=zone_h, stroke_color=S.BG, stroke_width=1
                              ).set_fill(SHADES[i % 2], 0.85).move_to([x + w / 2, zone_c[1], 0])
                x += zone_w * UNIT_COUNTS[name] / UNIT_TOTAL
                slices.add(s)
            flights = []
            for r, s in zip(rows, slices):
                src = Rectangle(width=r.width, height=r.height + 0.1, stroke_width=0).set_fill(CODE_C, 0.6).move_to(r)
                flights.append(Transform(src, s))
            self.play(LaggedStart(*flights, lag_ratio=0.18), run_time=2.6)
            self.remove(*[f.mobject for f in flights])
            self.add(slices)
            total = mono(f"{UNIT_TOTAL} unit tests", 24, S.WHITE).next_to(py, DOWN, buff=0.2)
            ev = VGroup(mono(f"evaluation · {EVAL_TESTS}", 20, S.WHITE), serif("in retrieve's job", 22, S.GREY)
                        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            ev_fr = DashedVMobject(RoundedRectangle(width=ev.width + 0.4, height=ev.height + 0.4, corner_radius=0.1,
                                                    stroke_color=CODE_C, stroke_width=2).move_to(ev), num_dashes=40)
            evb = VGroup(ev_fr, ev).next_to(rows, DOWN, buff=0.35).align_to(rows, LEFT)
            meas = evidence_tag("measured").next_to(total, RIGHT, buff=0.3)
            self.play(FadeIn(total, shift=UP * 0.1), FadeIn(evb), FadeIn(meas), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the -m filter and strict markers
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(py, lab_i, lab_s, slices, total, rows, head, evb, meas, strip, ct)),
                      run_time=0.6)
            cmd = tpanel(['uv run --frozen pytest -m "not integration and not system"',
                              '  --cov=… --cov-fail-under=50 --junitxml=junit.xml'], size=22,
                             t2c={'"not integration and not system"': QUERY_C})
            cmd.move_to([0, 2.15, 0])
            src = VGroup(mono("ci.yml:79-82", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            src.next_to(cmd, DOWN, buff=0.12).align_to(cmd, RIGHT)
            self.play(FadeIn(cmd), FadeIn(src), run_time=0.7)
            # the gate
            gate = Rectangle(width=0.18, height=2.2, stroke_width=0).set_fill(QUERY_C, 0.8).move_to([0.2, -0.75, 0])
            gate_lab = mono('-m "not …"', 20, QUERY_C).next_to(gate, UP, buff=0.12)
            run_bin = RoundedRectangle(width=2.6, height=2.4, corner_radius=0.14, stroke_color=CODE_C,
                                       stroke_width=2.5).move_to([4.9, -0.75, 0])
            run_lab = sans("unit run", 20, CODE_C).next_to(run_bin, UP, buff=0.1)
            self.play(FadeIn(gate), FadeIn(gate_lab), Create(run_bin), FadeIn(run_lab), run_time=0.7)
            cards = [test_card("test_auth", None), test_card("test_bridge", "integration"),
                     test_card("test_chunker", None), test_card("test_user_flows", "system")]
            landed = VGroup()
            bounced = VGroup()
            for i, c in enumerate(cards):
                c.move_to([-5.2, -0.75, 0])
                self.play(FadeIn(c, shift=RIGHT * 0.3), run_time=0.25)
                marked = len(c[1]) > 1
                if marked:
                    self.play(c.animate.next_to(gate, LEFT, buff=0.1), run_time=0.45)
                    self.play(c.animate.move_to([-4.6 + 2.6 * len(bounced), -2.55, 0])
                              .set_opacity(0.4), run_time=0.45)
                    bounced.add(c)
                else:
                    self.play(c.animate.move_to(run_bin.get_center() + UP * (0.5 - 0.75 * len(landed))),
                              run_time=0.8)
                    landed.add(c)

            vo.wait_until("Markers are labels")
            self.play(FadeOut(VGroup(gate, gate_lab, run_bin, run_lab, landed, bounced)), run_time=0.5)
            pp = tpanel(["[tool.pytest.ini_options]",
                             'addopts = "--strict-markers"',
                             "markers = [",
                             '  "integration: several real components …",',
                             '  "system: drives the running app …",',
                             "]"], size=20, t2c={'"--strict-markers"': QUERY_C})
            pp.move_to([-2.6, -0.85, 0])
            pp_src = VGroup(mono("retrieve/pyproject.toml:50-56", 20, S.GREY), evidence_tag("code")
                            ).arrange(RIGHT, buff=0.2).next_to(pp, DOWN, buff=0.12).align_to(pp, LEFT)
            self.play(FadeIn(pp), FadeIn(pp_src), run_time=0.6)

            vo.wait_until("strict markers turns")
            typo = test_card("test_bridge", "pytest.mark.integraton").move_to([3.9, -0.35, 0])
            self.play(FadeIn(typo, shift=LEFT * 0.2), run_time=0.5)
            err = VGroup(mono("error", 24, BAD_C, weight="BOLD"),
                         serif("'integraton' not found in markers", 22, BAD_C)).arrange(DOWN, buff=0.08)
            err.next_to(typo, DOWN, buff=0.3)
            self.play(typo.frame.animate.set_stroke(BAD_C, 3), typo[1][0].animate.set_color(BAD_C),
                      FadeIn(err, shift=UP * 0.1), run_time=0.6)
            self.play(Indicate(typo, color=BAD_C, scale_factor=1.06), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the bouncer, called directly
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(cmd, src, pp, pp_src, typo, err)), run_time=0.5)
            tests = tpanel(["def test_no_key_configured_lets_every_request_through",
                                "def test_right_key_passes",
                                '@parametrize("supplied", [None, "wrong-key"])',
                                "def test_missing_or_wrong_key_raises_401",
                                "def test_startup_log_warns_when_no_key_is_configured"],
                               size=20)
            tests.move_to([0, 1.85, 0]); tests.shift(RIGHT * (-6.2 - tests.get_left()[0]))
            t_src = VGroup(mono("test_auth.py:11-34", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            t_src.next_to(tests, DOWN, buff=0.12).align_to(tests, LEFT)
            self.play(FadeIn(tests), FadeIn(t_src), run_time=0.6)

            vo.wait_until("retrieve's key check")
            bouncer = VGroup(sans("OUR CODE", 20, CODE_C), mono("require_api_key(…)", 22, S.WHITE)
                             ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            b_fr = RoundedRectangle(width=bouncer.width + 0.5, height=bouncer.height + 0.4, corner_radius=0.14,
                                    stroke_color=CODE_C, stroke_width=2.8).set_fill(CODE_C, 0.1).move_to(bouncer)
            bx = VGroup(b_fr, bouncer).move_to([3.8, -0.75, 0])
            self.play(FadeIn(bx, scale=0.9), run_time=0.6)

            vo.wait_until("No app")
            no = VGroup(chip("app", S.GREY, size=20), chip("HTTP", S.GREY, size=20)).arrange(RIGHT, buff=0.3)
            no.next_to(bx, UP, buff=0.3)
            strikes = VGroup(*[Line(c.get_corner(DL), c.get_corner(UR), color=BAD_C, stroke_width=4) for c in no])
            self.play(FadeIn(no), run_time=0.3)
            self.play(Create(strikes), run_time=0.4)
            arrow_in = Arrow([0.9, -0.75, 0], bx.get_left(), buff=0.05, color=S.GREY, stroke_width=3)
            self.add(arrow_in)

            results = VGroup()
            cases = [("With no key configured", 0, "unset", "None / anything", "open", S.WHITE),
                     ("the right key passes", 1, "right-key", "right-key", "passes", S.WHITE),
                     ("a missing or wrong", 3, "right-key", "None / wrong-key", "401 unauthorized", BAD_C)]
            env = None
            for anchor, row, envv, sent, outcome, col in cases:
                vo.wait_until(anchor)
                hl = SurroundingRectangle(tests.rows[row], color=QUERY_C, buff=0.06, stroke_width=2.5)
                new_env = sticky("CAREONEX_API_KEY", envv, size=20).move_to([3.8, -2.05, 0])
                anims = [Create(hl)]
                anims.append(Transform(env, new_env) if env else FadeIn(new_env))
                if env is None:
                    env = new_env
                self.play(*anims, run_time=0.4)
                tok = chip(sent, QUERY_C, size=20).move_to([0.9, -0.25, 0])
                self.play(FadeIn(tok), run_time=0.2)
                self.play(tok.animate.move_to(bx.get_center()), run_time=0.6)
                self.play(FadeOut(tok), Indicate(b_fr, color=col if col == BAD_C else QUERY_C, scale_factor=1.05),
                          run_time=0.4)
                if col == BAD_C:
                    out = VGroup(serif("missing / wrong key  →", 24, S.GREY), status_badge("401"),
                                 mono('"unauthorized"', 20, BAD_C)).arrange(RIGHT, buff=0.18)
                else:
                    out = VGroup(serif(("no key set" if envv == "unset" else "right key") + "  →", 24, S.GREY),
                                 mono(outcome, 22, S.WHITE)).arrange(RIGHT, buff=0.18)
                out.move_to([-6.2, -0.4 - 0.65 * len(results), 0], aligned_edge=LEFT)
                self.play(FadeIn(out, shift=RIGHT * 0.15), FadeOut(hl), run_time=0.5)
                results.add(out)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- what it does not prove
        with self.voiceover(SAY[3]) as vo:
            cap = serif("proves the rule  ·  not that anyone sends the key", 28, S.WHITE)
            p2 = chip("→ part 2", S.PINK, size=20)
            capg = VGroup(cap, p2).arrange(RIGHT, buff=0.35).move_to([0, -3.0, 0])
            self.play(Write(cap), run_time=1.2)
            vo.wait_until("It does not prove")
            self.play(cap[14:].animate.set_color(QUERY_C), run_time=0.5)
            vo.wait_until("Remember that")
            self.play(FadeIn(p2, shift=LEFT * 0.2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- 653 vs 654 rows
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(tests, t_src, bx, no, strikes, arrow_in, env, results, capg)), run_time=0.6)
            big = mono(f"{UNIT_TOTAL} unit tests", 40, S.WHITE).move_to([0, 1.2, 0])
            self.play(FadeIn(big, scale=0.9), run_time=0.7)

            vo.wait_until("CI's results file")
            self.play(big.animate.scale(0.6).move_to([3.9, 1.9, 0]), run_time=0.6)
            # the sheet: a window with rows scrolling through it
            win = RoundedRectangle(width=7.6, height=4.3, corner_radius=0.12, stroke_color=S.GREY, stroke_width=2
                                   ).set_fill(S.GREY_DARKER, 1).move_to([-2.5, -0.55, 0])
            win_t = VGroup(mono("junit.xml", 22, S.WHITE), serif("CI's results file · one row per item", 22, S.GREY)
                           ).arrange(RIGHT, buff=0.25).next_to(win, UP, buff=0.12).align_to(win, LEFT)
            self.play(FadeIn(win), FadeIn(win_t), run_time=0.5)
            pitch = 0.42
            names = (JUNIT_ROWS * 3)[:30]
            sheet = VGroup()
            for i, n in enumerate(names):
                skip = (i % len(JUNIT_ROWS)) == SKIP_ROW
                t = mono(n, 20, S.GREY if skip else S.WHITE)
                if t.width > 6.0:
                    t.scale_to_fit_width(6.0)
                st = mono("module skipped" if skip else "passed", 20, S.GREY if skip else S.GREEN)
                t.move_to([win.get_left()[0] + 0.25, 0, 0], aligned_edge=LEFT)
                st.move_to([win.get_right()[0] - 0.2, 0, 0], aligned_edge=RIGHT)
                if t.get_right()[0] > st.get_left()[0] - 0.15:
                    t.scale_to_fit_width(st.get_left()[0] - 0.15 - t.get_left()[0]).align_to(win.get_left() + RIGHT * 0.25, LEFT)
                row = VGroup(t, st).set_y(-i * pitch)
                sheet.add(row)
            top_y = win.get_top()[1] - 0.35
            bot_y = win.get_bottom()[1] + 0.3
            sheet.shift(UP * (top_y - sheet[0].get_y() - 4 * pitch - 0.0))

            def clip(m):
                for r in m:
                    y = r.get_y()
                    r.set_opacity(1.0 if bot_y - 0.01 <= y <= top_y + 0.01 else 0.0)
            sheet.add_updater(clip)
            clip(sheet)
            self.add(sheet)
            counter = ValueTracker(0)
            ctr = always_redraw(lambda: mono(f"rows: {int(counter.get_value())}", 26, S.WHITE
                                             ).move_to([3.9, 0.9, 0]))
            self.add(ctr)
            # scroll so the second skip row (index 22) lands mid-window
            target = 8 + len(JUNIT_ROWS)
            dy = (win.get_center()[1]) - (sheet[target].get_y())
            self.play(sheet.animate.shift(UP * dy), counter.animate.set_value(654), run_time=3.0,
                      rate_func=rate_functions.ease_out_cubic)
            sheet.clear_updaters()
            hl = SurroundingRectangle(sheet[target], color=S.GREY, buff=0.07, stroke_width=2.5)
            self.play(Create(hl), run_time=0.4)

            vo.wait_until("because one skipped")
            why = serif("a skipped module is one row but not a test", 26, S.WHITE)
            why.next_to(win, DOWN, buff=0.25).align_to(win, LEFT)
            self.play(FadeIn(why, shift=UP * 0.1), Indicate(sheet[target][0], color=S.WHITE), run_time=0.8)
            eq = VGroup(mono("654 rows", 24, S.WHITE), mono("− 1 module row", 24, S.GREY),
                        mono(f"= {UNIT_TOTAL} tests", 26, QUERY_C)).arrange(DOWN, buff=0.15, aligned_edge=RIGHT)
            eq.move_to([4.6, -0.6, 0])
            self.play(FadeIn(eq, shift=LEFT * 0.1), run_time=0.7)
            foot = serif(f"(654 in CI's results file)", 22, S.GREY).next_to(big, DOWN, buff=0.12)
            meas = evidence_tag("measured").next_to(eq, DOWN, buff=0.35).align_to(eq, RIGHT)
            self.play(FadeIn(foot), FadeIn(meas), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 1.0))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
