"""S06 · Where tests, docs and deploy live (brief S05).

1. V-O2 step 3: the treemap in job colours; a WHITE hatched strip grows inside each tile, its length = the tile's
   width × tests ÷ code (so kb-sync's strip overshoots its own tile); a free-standing "tests/ 578"; 12,331 in all.
2. The test folders as a file tree; tests/integration's own project installs five services by path and a packet
   goes voice → retrieve over HTTP; tests/system drives a browser against just demo; evaluation/tests runs in
   retrieve's environment; unit / integration / system (L9).
3. what_is(coverage); kb-sync: 330 code vs 618 tests; coverage meter 41 % → 100 % (11-26). Ponder P5.
4. A kb-sync run as a meter: each real AWS step drops a GOLD coin; under Stubber the same steps are free.
5. The root: justfile, four Compose files, lint rules, snapshots.dvc, ci.yml.
6. deploy/ (M3, service deleted 11-26) and docs/.
7. design.md section 8 (layer → folders) and the README's course-template table.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, BUILD_C, FOLDERS, LIVE_C, MEASURE_C, NARRATION, OTHER_C, QUERY_C, TEST_C,
                    TEST_TOTAL, TESTS_DIR, CODE_TOTAL, chip, evidence_tag, fmt, milestone_chip, mono,
                    pause_and_ponder, pill, sans, see_chips, serif, stamp, test_strip, text_panel, treemap, what_is)

SAY = NARRATION["S06"]
COIN_C = S.GOLD


def box(label, color, w=2.0, h=0.7, size=22, op=0.2, font=mono):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=2.5).set_fill(color, op)
    t = font(label, size, S.WHITE)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    t.move_to(r)
    g = VGroup(r, t)
    g.r = r
    return g


def tree_rows(entries, size=20, gap=0.4, x=-6.3, y=2.6, role_x=None, role_size=22):
    """entries: (depth, name, role, color). Returns VGroup of rows; row = VGroup(name, role?)."""
    rows = VGroup()
    for i, (depth, name, role, col) in enumerate(entries):
        n = mono(name, size, col)
        n.move_to([x + 0.45 * depth + n.width / 2, y - gap * i, 0])
        row = VGroup(n)
        if role:
            r = serif(role, role_size, S.GREY)
            rx = role_x if role_x is not None else n.get_right()[0] + 0.3
            r.move_to([rx + r.width / 2, n.get_y(), 0])
            row.add(r)
        rows.add(row)
    return rows


def ctag2(lecture, span, topic):
    """The course-version tag on two lines (the kit's one-line tag shrinks below 20 pt)."""
    t = VGroup(sans(f"Course version: AC215 {lecture}, {span}", 20, S.GREY), sans(f"({topic})", 20, S.GREY)
               ).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2).move_to(t)
    return VGroup(bg, t)


def coin():
    c = Circle(radius=0.17, stroke_color=COIN_C, stroke_width=2.5).set_fill(COIN_C, 0.85)
    return VGroup(c, sans("$", 20, S.BG).move_to(c))


class RestOfTree(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- test strips grow
        with self.voiceover(SAY[0]) as vo:
            tm = treemap(color_by_job=True, size=22)
            kb_lab = tm.tile["src/kb-sync"].label
            if len(kb_lab):
                kb_lab.set_opacity(0)
            self.play(FadeIn(tm), run_time=1.0)
            code_ct = VGroup(mono(fmt(CODE_TOTAL), 30, S.WHITE), sans("lines of code", 24, S.GREY)
                             ).arrange(RIGHT, buff=0.2).move_to([4.5, 2.6, 0])
            self.play(FadeIn(code_ct), run_time=0.5)
            vo.wait_until("Beside each tile")
            strips, H = VGroup(), 0.14
            for name, (x0, y0, x1, y1) in tm.cells.items():
                code, tests, _ = FOLDERS[name]
                if tests == 0:
                    continue
                L = (x1 - x0) * tests / code
                s = test_strip(x0 + 0.05, y0 + 0.05, x0 + 0.05 + L, y0 + 0.05 + H)
                strips.add(s)
            kb_strip = strips[-1]
            free = test_strip(2.9, 0.9, 2.9 + 2.2, 0.9 + 0.22)
            free_lab = VGroup(mono("tests/", 22, S.WHITE), mono(fmt(TESTS_DIR), 22, S.GREY)).arrange(RIGHT, buff=0.15)
            free_lab.next_to(free, UP, buff=0.12).align_to(free, LEFT)
            legend = serif("strip: tests ÷ code", 22, S.GREY).move_to([4.6, 0.0, 0])
            legend.set_x(2.9 + legend.width / 2)
            tv = ValueTracker(0)
            test_ct = always_redraw(lambda: VGroup(mono(fmt(int(tv.get_value())), 30, TEST_C),
                                                   sans("lines of tests", 24, S.GREY)).arrange(RIGHT, buff=0.2)
                                    .move_to([4.5, 1.95, 0]))
            self.add(test_ct)
            self.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in strips], lag_ratio=0.12),
                      tv.animate.set_value(TEST_TOTAL - TESTS_DIR), run_time=3.0)
            self.play(GrowFromEdge(free, LEFT), FadeIn(free_lab), FadeIn(legend),
                      tv.animate.set_value(TEST_TOTAL), run_time=1.0)
            vo.wait_until("Most of them live inside")
            self.play(LaggedStart(*[Indicate(s, color=QUERY_C, scale_factor=1.0) for s in strips], lag_ratio=0.05),
                      run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- tests that cross folders
        with self.voiceover(SAY[1]) as vo:
            self.remove(test_ct)
            final_ct = VGroup(mono(fmt(TEST_TOTAL), 30, TEST_C), sans("lines of tests", 24, S.GREY)
                              ).arrange(RIGHT, buff=0.2).move_to([4.5, 1.95, 0])
            self.add(final_ct)
            self.play(FadeOut(VGroup(tm, strips, free, free_lab, legend, code_ct, final_ct)), run_time=0.7)
            tree = tree_rows([(0, "src/<service>/tests/", "unit: inside each folder", S.WHITE),
                              (0, "tests/integration/", "installs five services by path", S.WHITE),
                              (0, "tests/system/", "Playwright: a real browser against just demo", S.WHITE),
                              (0, "evaluation/tests/", "runs in retrieve's environment", S.WHITE)],
                             size=22, gap=0.45, y=2.85, role_x=-1.6)
            for r in tree:
                r.set_opacity(0.35)
            self.play(FadeIn(tree), run_time=0.6)
            self.play(tree[0].animate.set_opacity(1), run_time=0.4)
            vo.wait_until("Tests integration has")
            self.play(tree[0].animate.set_opacity(0.5), tree[1].animate.set_opacity(1), run_time=0.4)
            panel = text_panel(['# tests/integration/pyproject.toml',
                                'dependencies = [',
                                '  "careonex-chunk",',
                                '  "careonex-extract",',
                                '  "careonex-retrieve",',
                                '  "careonex-validate",',
                                '  "careonex-voice", …]',
                                '[tool.uv.sources]',
                                '# all five installed by path'], size=20, colors={0: S.GREY, 8: S.GREY})
            panel.move_to([-6.4 + panel.width / 2, -0.85, 0])
            self.play(FadeIn(panel, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("five services side by side")
            px = panel.get_right()[0] + 0.4
            voice = box("voice", LIVE_C, w=1.7).move_to([px + 0.9, 0.15, 0])
            retr = box("retrieve", LIVE_C, w=1.7).move_to([6.35 - 0.85, 0.15, 0])
            small = VGroup(*[box(n, BUILD_C, w=1.7, h=0.6, size=20) for n in ("chunk", "extract", "validate")])
            small.arrange(RIGHT, buff=0.15).move_to([(px + 6.35) / 2, -1.05, 0])
            env = DashedVMobject(SurroundingRectangle(VGroup(voice, retr, small), buff=0.2, corner_radius=0.12,
                                                      stroke_color=S.GREY, stroke_width=2), num_dashes=60)
            env_lab = sans("one test environment", 20, S.GREY).next_to(env, DOWN, buff=0.08)
            self.play(LaggedStart(*[FadeIn(b, scale=0.9) for b in [voice, retr, *small]], lag_ratio=0.15),
                      Create(env), FadeIn(env_lab), run_time=1.4)
            vo.wait_until("checks that voice really reaches")
            http = Arrow(voice.get_right(), retr.get_left(), buff=0.08, color=LIVE_C, stroke_width=3, tip_length=0.18)
            http_lab = mono("HTTP", 20, LIVE_C).next_to(http, UP, buff=0.06)
            self.play(GrowArrow(http), FadeIn(http_lab), run_time=0.6)
            pkt = Dot(radius=0.08, color=QUERY_C).move_to(http.get_start())
            self.play(MoveAlongPath(pkt, Line(http.get_start(), http.get_end())), run_time=0.8)
            self.play(FadeOut(pkt), Indicate(retr, color=QUERY_C), run_time=0.5)

            vo.wait_until("Tests system drives")
            stage1 = VGroup(panel, voice, retr, small, env, env_lab, http, http_lab)
            self.play(FadeOut(stage1), tree[1].animate.set_opacity(0.5), tree[2].animate.set_opacity(1), run_time=0.5)
            browser = VGroup(RoundedRectangle(width=2.6, height=1.6, corner_radius=0.1, stroke_color=S.WHITE,
                                              stroke_width=2.5))
            bar = Rectangle(width=2.6, height=0.28, stroke_width=0).set_fill(S.GREY_DARK, 1)
            bar.align_to(browser[0], UP)
            browser.add(bar, sans("Playwright", 20, S.WHITE).move_to(browser[0]).shift(DOWN * 0.1))
            browser.move_to([-4.0, -0.7, 0])
            demo = box("just demo", LIVE_C, w=2.6, h=1.0, size=24).move_to([1.5, -0.7, 0])
            demo_sub = sans("web + retrieve, no AWS", 20, S.GREY).next_to(demo, DOWN, buff=0.1)
            arr = Arrow(browser.get_right(), demo.get_left(), buff=0.1, color=S.GREY, stroke_width=3)
            self.play(FadeIn(browser), FadeIn(demo), FadeIn(demo_sub), GrowArrow(arr), run_time=0.8)
            clicks = VGroup(*[Dot(radius=0.07, color=QUERY_C) for _ in range(3)])
            for i, c in enumerate(clicks):
                c.move_to(arr.get_start())
                self.add(c)
                self.play(c.animate.move_to(arr.get_end()), run_time=0.35)
                self.remove(c)

            vo.wait_until("And evaluation's own tests")
            stage2 = VGroup(browser, demo, demo_sub, arr)
            self.play(FadeOut(stage2), tree[2].animate.set_opacity(0.5), tree[3].animate.set_opacity(1), run_time=0.5)
            renv = DashedVMobject(RoundedRectangle(width=7.2, height=1.6, corner_radius=0.15, stroke_color=LIVE_C,
                                                   stroke_width=2.5), num_dashes=60).move_to([-1.6, -0.7, 0])
            renv_lab = sans("retrieve's environment", 22, LIVE_C).next_to(renv, UP, buff=0.08).align_to(renv, LEFT)
            inside = VGroup(box("careonex_retrieve", LIVE_C, w=3.3), box("evaluation/tests/", MEASURE_C, w=3.3)
                            ).arrange(RIGHT, buff=0.3).move_to(renv)
            jtag = evidence_tag("code", "justfile:159-161").next_to(renv, DOWN, buff=0.25).align_to(renv, LEFT)
            self.play(Create(renv), FadeIn(renv_lab), FadeIn(inside[0]), run_time=0.6)
            self.play(FadeIn(inside[1], shift=RIGHT * 0.3), FadeIn(jtag), run_time=0.6)

            vo.wait_until("Unit, integration and system")
            stage3 = VGroup(renv, renv_lab, inside, jtag)
            self.play(FadeOut(stage3), tree[3].animate.set_opacity(0.5), run_time=0.5)
            sizes = VGroup()
            for lab, w, col in [("unit", 1.2, S.WHITE), ("integration", 2.2, S.WHITE), ("system", 3.2, S.WHITE)]:
                r = RoundedRectangle(width=w, height=w * 0.55, corner_radius=0.08, stroke_color=col, stroke_width=2.5)
                sizes.add(VGroup(r, sans(lab, 22, col).next_to(r, DOWN, buff=0.1)))
            sizes.arrange(RIGHT, buff=0.6, aligned_edge=DOWN).move_to([-2.4, -1.2, 0])
            ctag = ctag2("L9", "02:55–04:51", "Three kinds of test, and a gate")
            ctag.move_to([6.45 - ctag.width / 2, 0.75, 0])
            self.play(LaggedStart(*[GrowFromCenter(s) for s in sizes], lag_ratio=0.3), FadeIn(ctag), run_time=1.2)
            vo.wait_until("Episode eleven counts them")
            e11 = pill("counts and pyramid → E11", S.GREY, size=22).move_to([4.4, -1.2, 0])
            self.play(FadeIn(e11, shift=LEFT * 0.2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- kb-sync overshoots
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(tree, sizes, ctag, e11)), run_time=0.6)
            unit = 3.6 / 330 * 1.0   # x units per line, so 330 code lines = 3.6
            x0 = -4.2
            code_bar = Rectangle(width=330 * unit, height=0.6, stroke_width=0).set_fill(BUILD_C, 0.5)
            code_bar.move_to([x0 + code_bar.width / 2, 1.6, 0])
            code_lab = VGroup(mono("src/kb-sync", 24, S.WHITE), mono("330 code", 22, BUILD_C)
                              ).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(code_bar, LEFT, buff=0.2)
            tests_bar = test_strip(x0, 0.6, x0 + 618 * unit, 1.1)
            tests_lab = mono("618 tests", 22, TEST_C).next_to(tests_bar, LEFT, buff=0.2)
            tests_lab.align_to(code_lab, LEFT)
            edge = DashedLine([x0 + 330 * unit, 2.1, 0], [x0 + 330 * unit, 0.4, 0], color=QUERY_C, stroke_width=2)
            self.play(FadeIn(code_bar), FadeIn(code_lab), run_time=0.7)
            vo.wait_until("K B sync has six hundred")
            self.play(GrowFromEdge(tests_bar, LEFT), FadeIn(tests_lab), run_time=1.4)
            over = sans("overshoots its own tile", 22, QUERY_C).next_to(edge, UP, buff=0.05)
            self.play(Create(edge), FadeIn(over), run_time=0.6)
            vo.wait_until("Its coverage, the share")
            card = what_is("coverage", ["the share of lines a test run executed; E11"], width=7.0)
            card.move_to([6.45 - card.width / 2, 2.75, 0])
            self.play(FadeIn(card, shift=DOWN * 0.1), FadeOut(over), run_time=0.6)
            vo.wait_until("went from forty-one")
            M0, M1, MY = -4.2, 3.0, -0.8
            frame = Rectangle(width=M1 - M0, height=0.5, stroke_color=S.WHITE, stroke_width=2).move_to(
                [(M0 + M1) / 2, MY, 0])
            cv = ValueTracker(41)
            fill = always_redraw(lambda: Rectangle(width=(M1 - M0) * cv.get_value() / 100, height=0.5, stroke_width=0)
                                 .set_fill(BUILD_C, 0.7).move_to([M0 + (M1 - M0) * cv.get_value() / 200, MY, 0]))
            pct = always_redraw(lambda: mono(f"{int(round(cv.get_value()))} %", 28, S.WHITE)
                                .next_to(frame, RIGHT, buff=0.3))
            cov_lab = sans("kb-sync coverage", 22, S.GREY).next_to(frame, UP, buff=0.12).align_to(frame, LEFT)
            self.play(FadeIn(frame), FadeIn(fill), FadeIn(pct), FadeIn(cov_lab), run_time=0.6)
            self.play(cv.animate.set_value(100), run_time=1.6)
            vo.wait_until("with new tests written")
            day = pill("11-26: Stubber tests", BUILD_C, size=22).next_to(frame, DOWN, buff=0.3).align_to(frame, LEFT)
            ntag = evidence_tag("notes", "docs/testing.md:200").next_to(day, RIGHT, buff=0.5)
            self.play(FadeIn(day, shift=UP * 0.1), FadeIn(ntag), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage = VGroup(code_bar, code_lab, tests_bar, tests_lab, edge, card, frame, fill, pct, cov_lab, day, ntag)
        self.play(FadeOut(stage), run_time=0.5)
        ponder = pause_and_ponder(self, "kb-sync has more lines of tests\nthan lines of code. Why would\n"
                                        "a small folder need so many?", seconds=8)
        self.play(FadeOut(ponder), run_time=0.6)

        # 4 ---------------------------------------------------------------- a real run costs, a stubbed run is free
        with self.voiceover(SAY[3]) as vo:
            steps = ["create data source", "start ingestion job"]
            real_lab = sans("a real kb-sync run", 24, S.WHITE).move_to([-4.5, 2.7, 0])
            real = VGroup(*[box(s, AWS_C, w=3.2, h=0.75, size=22, font=sans) for s in steps]).arrange(RIGHT, buff=0.7)
            real.move_to([-2.0, 1.75, 0])
            real_arrows = VGroup(Arrow(real[0].get_right(), real[1].get_left(), buff=0.08, color=S.GREY,
                                       stroke_width=3))
            meter = Rectangle(width=0.9, height=2.0, stroke_color=AWS_C, stroke_width=2.5).move_to([4.6, 1.45, 0])
            meter_lab = sans("AWS bill", 22, AWS_C).next_to(meter, UP, buff=0.1)
            self.play(FadeIn(real_lab), FadeIn(real[0]), FadeIn(meter), FadeIn(meter_lab), run_time=0.6)
            coins = VGroup()
            for i, st in enumerate(real):
                if i == 1:
                    self.play(GrowArrow(real_arrows[0]), FadeIn(st), run_time=0.5)
                c = coin().move_to(st.get_top() + UP * 0.2)
                target = meter.get_bottom() + UP * (0.25 + 0.4 * i)
                self.add(c)
                self.play(Indicate(st, color=COIN_C, scale_factor=1.05), run_time=0.4)
                self.play(c.animate.move_to(target), run_time=0.7, rate_func=rush_into)
                coins.add(c)
            vo.wait_until("You cannot try it for free")
            more = VGroup(*[coin().move_to(meter.get_bottom() + UP * (1.05 + 0.4 * k)) for k in range(2)])
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.3) for m in more], lag_ratio=0.3), run_time=0.7)

            vo.wait_until("Stubbed tests, which fake")
            stub_lab = sans("the same steps under a stubbed test", 24, S.WHITE).move_to([-3.4, -0.25, 0])
            stub_lab.set_x(-6.3 + stub_lab.width / 2)
            fake = VGroup(*[box(s, S.GREY, w=3.2, h=0.75, size=22, font=sans) for s in steps]).arrange(RIGHT, buff=0.7)
            fake.move_to([-2.0, -1.15, 0])
            fake_arrow = Arrow(fake[0].get_right(), fake[1].get_left(), buff=0.08, color=S.GREY, stroke_width=3)
            stubber = box("Stubber: canned AWS replies", BUILD_C, w=4.2, h=0.6, size=22, font=sans)
            stubber.move_to([-2.0, -2.25, 0])
            self.play(FadeIn(stub_lab), FadeIn(fake), GrowArrow(fake_arrow), FadeIn(stubber), run_time=0.8)
            for st in fake:
                a = Arrow(st.get_bottom(), [st.get_x(), stubber.get_top()[1], 0], buff=0.05, color=BUILD_C,
                          stroke_width=2.5, tip_length=0.14)
                self.play(GrowArrow(a), Indicate(st, color=BUILD_C, scale_factor=1.04), run_time=0.5)
                self.add(a)
            free = VGroup(mono("$0", 32, BUILD_C), sans("free", 24, BUILD_C)).arrange(RIGHT, buff=0.15)
            free.move_to([4.6, -1.15, 0])
            chips = see_chips("E11")
            chips.move_to([6.4 - chips.width / 2, -2.25, 0])
            self.play(FadeIn(free, scale=1.2), FadeIn(chips), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the root
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            head = sans("the repository root: the switches that start things", 26, S.WHITE).move_to([-1.0, 3.1, 0])
            head.set_x(-6.3 + head.width / 2)
            entries = [(0, "justfile", "186 lines, 39 recipes"),
                       (0, "docker-compose.yml", "163"), (0, "docker-compose.mock.yml", "28"),
                       (0, "docker-compose.cross-encoder.yml", "22"), (0, "docker-compose.cloud.yml", "14"),
                       (0, "ruff.toml", "13"), (0, "eslint.config.mjs", "26: the only root code"),
                       (0, ".git-blame-ignore-revs", ""),
                       (0, "snapshots.dvc", "6 lines → 5,114 files, 152.8 MB in S3"),
                       (0, ".github/workflows/ci.yml", "261 lines; replaced tests.yml (36) of 10-19")]
            rows = tree_rows([(d, n, r, S.WHITE) for d, n, r in entries], size=22, gap=0.5, y=2.45, role_x=0.1,
                             role_size=22)
            for r in rows:
                r.set_opacity(0.3)
            self.play(FadeIn(head), FadeIn(rows), run_time=0.8)
            mtag = evidence_tag("measured", "wc -l").move_to([4.8, -2.85, 0])
            groups = [("one just file", [0], None), ("four Compose files", [1, 2, 3, 4], None),
                      ("the lint rules", [5, 6, 7], None),
                      ("a six-line pointer", [8], ("L11", "24:15–26:16", "data versioning")),
                      ("and the CI workflow", [9], ("L21", "03:24–05:21", "CI/CD"))]
            ctag = None
            for anchor, idx, ct in groups:
                vo.wait_until(anchor)
                anims = [rows[i].animate.set_opacity(1) for i in idx]
                if ct:
                    new = ctag2(*ct)
                    new.move_to([-6.3 + new.width / 2, -2.85, 0])
                    if ctag:
                        anims.append(FadeOut(ctag))
                    anims.append(FadeIn(new))
                    ctag = new
                if anchor == "one just file":
                    anims.append(FadeIn(mtag))
                self.play(*anims, run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- deploy and docs
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(head, rows, mtag, ctag)), run_time=0.6)
            dep = tree_rows([(0, "deploy/", None, S.WHITE), (1, "retrieve/", None, S.WHITE),
                             (2, "Dockerfile", None, S.GREY), (2, "Dockerfile.swap-model", None, S.GREY),
                             (2, "express-service.json", None, S.GREY), (2, "README.md", "runbook, 442 lines", S.GREY),
                             (1, "monitoring/", None, S.WHITE), (2, "dashboard.json", None, S.GREY),
                             (2, "alarms.sh", None, S.GREY)], size=20, gap=0.42, x=-6.3, y=2.6, role_size=20)
            m3 = milestone_chip("M3", filled=True).next_to(dep[0], RIGHT, buff=0.25)
            self.play(FadeIn(dep[0]), FadeIn(m3), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in dep[1:]], lag_ratio=0.12), run_time=1.6)
            vo.wait_until("The service itself was deleted")
            st = stamp("service deleted 11-26", BAD_C, size=22).move_to([-3.7, -1.55, 0])
            gold = serif("to stop its hourly cost; see E8, E10", 22, S.GOLD).next_to(st, DOWN, buff=0.3)
            self.play(FadeIn(st, scale=1.4), run_time=0.5)
            self.play(FadeIn(gold), run_time=0.5)

            vo.wait_until("Docs keeps one folder")
            DX = 0.6
            docs = tree_rows([(0, "docs/", None, S.WHITE),
                              (1, "milestone2/", None, S.WHITE), (1, "milestone3/", None, S.WHITE),
                              (1, "milestone4/", None, S.WHITE), (2, "design.md", None, S.GREY),
                              (1, "decisions/", "2 records", S.WHITE),
                              (1, "validation/", "one 873-line report, 10-19", S.WHITE),
                              (1, "testing.md · notes/", None, S.GREY),
                              (1, "architecture.png / .svg", None, S.GREY),
                              (1, "+ 9 more notes", None, S.GREY),
                              (1, "saved JACC page", "982 lines of HTML", OTHER_C)],
                             size=20, gap=0.42, x=DX, y=2.6, role_size=20)
            for r in docs:
                r.set_opacity(0.3)
            self.play(FadeIn(docs), run_time=0.6)
            ms = VGroup(docs[0], docs[1], docs[2], docs[3], docs[4])
            self.play(ms.animate.set_opacity(1), run_time=0.5)
            ev = Brace(VGroup(docs[1], docs[3]), RIGHT, color=S.GREY, buff=0.15)
            ev_lab = VGroup(serif("one folder of evidence", 22, S.GREY), serif("per milestone", 22, S.GREY)
                            ).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to(ev, RIGHT, buff=0.1)
            self.play(GrowFromCenter(ev), FadeIn(ev_lab), run_time=0.5)
            vo.wait_until("two decision records")
            self.play(docs[5].animate.set_opacity(1), run_time=0.4)
            vo.wait_until("one long validation report")
            self.play(docs[6].animate.set_opacity(1), *[docs[i].animate.set_opacity(0.8) for i in (7, 8, 9)],
                      run_time=0.5)
            vo.wait_until("and a saved copy")
            self.play(docs[10].animate.set_opacity(1), Indicate(docs[10][0], color=QUERY_C, scale_factor=1.1),
                      run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- the map the TF will read
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            vo.wait_until("the teaching fellow will read")
            tf = sans("what the teaching fellow will read", 26, QUERY_C).move_to([0, 3.15, 0])
            self.play(FadeIn(tf, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("Section eight of the design")
            layers = [("Frontend", "src/web/index.html, src/web/static/"),
                      ("Backend and APIs", "src/web/server.py, src/voice/, src/retrieve/"),
                      ("Data science", "src/data … src/kb-sync, src/reranker, evaluation/"),
                      ("Infrastructure", "docker-compose*.yml, justfile, deploy/, .github/ …"),
                      ("Tests", "src/*/tests/, tests/integration/, tests/system/"),
                      ("Docs", "docs/, src/retrieve/API.md")]
            hdr = mono("# docs/milestone4/design.md:664-671 · section 8", 20, S.GREY)
            trows = VGroup()
            for lay, fol in layers:
                a = sans(lay, 22, S.WHITE)
                b = mono(fol, 20, S.WHITE)
                trows.add(VGroup(a, b))
            LX, FX, Y0 = -6.2, -3.25, 2.15
            hdr.move_to([LX + hdr.width / 2, 2.6, 0])
            for i, r in enumerate(trows):
                r[0].move_to([LX + r[0].width / 2, Y0 - 0.42 * i, 0])
                r[1].move_to([FX + r[1].width / 2, Y0 - 0.42 * i, 0])
            self.play(FadeIn(hdr), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in trows], lag_ratio=0.15),
                      run_time=1.6)

            vo.wait_until("And the README maps")
            rhdr = mono("# README.md:41-52 · the course template → ours", 20, S.GREY).move_to([0, -0.5, 0])
            rhdr.set_x(LX + rhdr.width / 2)
            maps = [("src/api-service", "src/retrieve", "the API service is retrieve"),
                    ("src/frontend-app", "src/web + src/voice", "the frontend app is web and voice"),
                    ("src/model-training", "src/reranker", "model training is the reranker"),
                    ("src/model-deploy", "deploy/retrieve", "and model deploy is deploy retrieve")]
            self.play(FadeIn(rhdr), run_time=0.4)
            mrows = VGroup()
            for i, (tpl, ours, anchor) in enumerate(maps):
                y = -0.95 - 0.42 * i
                a = mono(tpl, 20, S.GREY).move_to([LX, y, 0])
                a.set_x(LX + a.width / 2)
                b = mono(ours, 20, LIVE_C if "deploy" not in ours else S.WHITE).move_to([0.6, y, 0])
                b.set_x(0.6 + b.width / 2)
                arr = Arrow([-2.0, y, 0], [0.4, y, 0], buff=0.0, color=S.GREY, stroke_width=2.5, tip_length=0.15)
                mrows.add(VGroup(a, arr, b))
                vo.wait_until(anchor)
                self.play(FadeIn(a), GrowArrow(arr), FadeIn(b, shift=RIGHT * 0.2), run_time=0.6)
            tags = VGroup(evidence_tag("notes"), evidence_tag("code")).arrange(RIGHT, buff=0.3)
            chips = see_chips("E8", "E11", "E12")
            foot = VGroup(tags, chips).arrange(RIGHT, buff=0.6).move_to([0, -2.95, 0])
            self.play(FadeIn(foot), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
