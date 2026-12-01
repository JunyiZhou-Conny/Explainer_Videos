"""S03 · One folder per job (V-D3 · ServiceDrawer).

1. A cabinet of nine src/ drawers; chunk slides open; card 1: the Dockerfile (trimmed to nine lines), course tag L2.
2. Card 2: pyproject.toml (boto3 only, the careonex-chunk command); card 3: uv.lock unrolls (841 lines, ≈ 30
   packages), course tag L1.
3. Cards 4–6: README.md, tests/, the package careonex_chunk/ (3 files shaded GREY-BLUE, 555 lines); the design-doc
   rule (design.md:660-662).
4. All nine drawers open: a 9 × 6 grid of anatomy slots lights; four rows get sticky notes (reranker, web, data,
   voice) with the code that explains each.
5. Lock sizes as bars (kb-sync 16 … reranker 98, PyTorch). PONDER (why not one uv.lock?).
6. Shared environment vs nine locks vs a uv workspace; the 87b87f0 subject; INFERRED "ask Nadir"; see E6.
7. what_is cards: image, container, Compose service, profile; the funnel 9 → 8 → 9 → 2.
8. what_is microservice; two BLUE long-lived services, six GREEN one-shot jobs, one GREY smoke test.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ANATOMY, AWS_C, BUILD_C, CONNY_C, FUNNEL, GUESS_C, LIVE_C, LOCKS, MEASURE_C, NARRATION,
                    OTHER_C, QUERY_C, SRC_FOLDERS, bar_chart, chip, course_tag, doc_glyph, evidence_tag, mono,
                    pause_and_ponder, sans, see_chips, serif, tag_box, text_panel, what_is)

SAY = NARRATION["S03"]
CAB_X0, CAB_X1 = -6.45, -3.95          # cabinet
DRAWER_H, PITCH, TOP = 0.58, 0.66, 2.85
NOTE_C = QUERY_C


def drawer(name: str, y: float) -> VGroup:
    box = RoundedRectangle(width=CAB_X1 - CAB_X0, height=DRAWER_H, corner_radius=0.06, stroke_color=S.GREY,
                           stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to([(CAB_X0 + CAB_X1) / 2, y, 0])
    handle = Line(LEFT * 0.18, RIGHT * 0.18, color=S.GREY, stroke_width=4).move_to(box.get_right() + LEFT * 0.35)
    lab = mono(name, 22, S.WHITE).move_to(box).align_to(box, LEFT).shift(RIGHT * 0.18)
    g = VGroup(box, handle, lab)
    g.box, g.lab = box, lab
    return g


def cabinet() -> VGroup:
    head = sans("src/", 24, S.GREY).move_to([(CAB_X0 + CAB_X1) / 2, TOP + 0.55, 0])
    ds = VGroup(*[drawer(n, TOP - i * PITCH) for i, n in enumerate(SRC_FOLDERS)])
    frame = RoundedRectangle(width=CAB_X1 - CAB_X0 + 0.2, height=ds.height + 0.2, corner_radius=0.1,
                             stroke_color=S.GREY_DARK, stroke_width=2).move_to(ds)
    g = VGroup(frame, head, ds)
    g.drawers = {n: d for n, d in zip(SRC_FOLDERS, ds)}
    g.ds = ds
    return g


def note(text: str, width: float | None = None, size: float = 20) -> VGroup:
    """A YELLOW sticky note with dark text."""
    t = sans(text, size, S.BG)
    if width and t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    bg = Rectangle(width=t.width + 0.3, height=t.height + 0.22, stroke_width=0).set_fill(NOTE_C, 0.95)
    bg.move_to(t)
    fold = Polygon(bg.get_corner(DR) + LEFT * 0.14, bg.get_corner(DR), bg.get_corner(DR) + UP * 0.14,
                   stroke_width=0).set_fill(S.GREY_DARK, 1)
    return VGroup(bg, fold, t)


def ctag(lecture: str, span: str, topic: str) -> VGroup:
    """Course-version tag on two lines (the kit's one-line tag shrinks below 20 pt here)."""
    t = VGroup(sans(f"Course version: AC215 {lecture}, {span}", 20, S.GREY), sans(f"({topic})", 20, S.GREY)
               ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2).move_to(t)
    return VGroup(bg, t)


def lock_glyph(color: str = BUILD_C, s: float = 0.28) -> VGroup:
    body = RoundedRectangle(width=s, height=s * 0.8, corner_radius=0.04, stroke_width=0).set_fill(color, 1)
    shackle = Arc(radius=s * 0.3, start_angle=0, angle=PI, color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=0)
    return VGroup(body, shackle)


def weight(s: float = 0.32) -> VGroup:
    """A small ORANGE weight labelled PT (PyTorch)."""
    r = Polygon([-s / 2, -s / 2, 0], [s / 2, -s / 2, 0], [s / 3, s / 2, 0], [-s / 3, s / 2, 0],
                stroke_width=0).set_fill(AWS_C, 0.9)
    return VGroup(r, mono("PT", 20, S.BG).scale_to_fit_height(s * 0.45).move_to(r))


class ServiceDrawer(VoiceScene):
    def construct(self):
        cab = cabinet()
        # 1 ---------------------------------------------------------------- the chunk drawer, the Dockerfile
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(cab, shift=RIGHT * 0.3), run_time=1.0)
            vo.wait_until("Take chunk")
            ch = cab.drawers["chunk"]
            self.play(ch.animate.shift(RIGHT * 0.45), ch.box.animate.set_stroke(BUILD_C, 3), run_time=0.6)
            # the six anatomy slots, two rows of three, light as each card comes out
            slots = VGroup(*[chip(a, S.GREY_DARK, size=20, fill=0.0) for a in ANATOMY])
            row1 = VGroup(*slots[:3]).arrange(RIGHT, buff=0.2)
            row2 = VGroup(*slots[3:]).arrange(RIGHT, buff=0.2)
            VGroup(row1, row2).arrange(DOWN, buff=0.12).move_to([1.35, 2.95, 0])
            for sl in slots:
                sl.label.set_opacity(0.4)
            self.play(FadeIn(slots), run_time=0.6)
            vo.wait_until("six things")
            self.play(Indicate(slots, color=S.WHITE, scale_factor=1.04), run_time=0.8)
            vo.wait_until("First, a Dockerfile")
            dock = text_panel(["# src/chunk/Dockerfile:1-14 (trimmed)",
                               "FROM python:3.12-slim AS runtime",
                               "COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv",
                               "COPY pyproject.toml uv.lock README.md ./",
                               "RUN … uv sync --frozen --no-dev --no-install-project",
                               "COPY careonex_chunk ./careonex_chunk",
                               "RUN … uv sync --frozen --no-dev",
                               "USER app",
                               'ENTRYPOINT ["careonex-chunk"]',
                               'CMD ["run"]'], size=20, colors={0: S.GREY}).move_to([1.3, -0.1, 0])
            self.play(slots[0].bg.animate.set_stroke(BUILD_C).set_fill(BUILD_C, 0.25),
                      slots[0].label.animate.set_opacity(1),
                      FadeIn(dock, shift=UP * 0.4), run_time=0.9)
            cap1 = serif("a recipe for a sealed box; E6 opens it", 26, S.GREY).next_to(dock, DOWN, buff=0.2)
            ct = ctag("L2", "05:09–14:34", "Dockerfile, step by step").move_to([3.6, -3.1, 0])
            vo.wait_until("a recipe")
            self.play(FadeIn(cap1), FadeIn(ct), run_time=0.7)
            self.wait(vo.remaining(minimum=0.2))

        # 2 ---------------------------------------------------------------- pyproject.toml and uv.lock
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(dock), FadeOut(cap1), FadeOut(ct), run_time=0.5)
            py = text_panel(["# src/chunk/pyproject.toml:1-11",
                             "[project]",
                             'name = "careonex-chunk"',
                             'dependencies = ["boto3>=1.35"]',
                             "",
                             "[project.scripts]",
                             'careonex-chunk = "careonex_chunk.cli:main"'], size=20, colors={0: S.GREY},
                            t2c={'"boto3>=1.35"': QUERY_C}).move_to([-0.4, 0.75, 0]).align_to([-3.6, 0, 0], LEFT)
            cap2 = serif("what it needs, and the command it installs", 24, S.GREY).next_to(py, DOWN, buff=0.2)
            cap2.align_to(py, LEFT)
            self.play(slots[1].bg.animate.set_stroke(BUILD_C).set_fill(BUILD_C, 0.25),
                      slots[1].label.animate.set_opacity(1), FadeIn(py, shift=UP * 0.4), run_time=0.9)
            self.play(FadeIn(cap2), run_time=0.5)
            vo.wait_until("Third, a lock file")
            # uv.lock: a long GREEN scroll that unrolls downward
            scroll = Rectangle(width=1.4, height=4.6, stroke_color=BUILD_C, stroke_width=2).set_fill(BUILD_C, 0.1)
            scroll.move_to([5.2, -0.4, 0])
            ticks = VGroup(*[Line(LEFT * 0.5, RIGHT * (0.5 - 0.35 * ((i * 7) % 5) / 5), color=BUILD_C,
                                  stroke_width=1.5).set_opacity(0.7) for i in range(30)])
            ticks.arrange(DOWN, buff=0.12).move_to(scroll)
            sc_lab = mono("uv.lock", 22, S.WHITE).next_to(scroll, UP, buff=0.12)
            sc_sub = VGroup(mono("uv.lock: 841 lines", 22, BUILD_C),
                            serif("the exact version of each of ≈ 30 packages", 22, S.GREY)
                            ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([0, -1.75, 0]).align_to([-3.6, 0, 0], LEFT)
            ct1 = ctag("L1", "20:37–23:23", "uv sync: resolve, lock, install").move_to([0, -3.0, 0]).align_to([-3.6, 0, 0], LEFT)
            self.play(slots[2].bg.animate.set_stroke(BUILD_C).set_fill(BUILD_C, 0.25),
                      slots[2].label.animate.set_opacity(1), FadeIn(sc_lab),
                      GrowFromEdge(scroll, UP), run_time=1.0)
            self.play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.05), FadeIn(sc_sub), FadeIn(ct1),
                      run_time=1.8)
            vo.wait_until("so every machine")
            self.play(Indicate(sc_sub[0], color=BUILD_C), run_time=vo.remaining(minimum=0.6))

        # 3 ---------------------------------------------------------------- README, tests/, the package; the rule
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(py, cap2, scroll, ticks, sc_lab, sc_sub, ct1)), run_time=0.5)
            readme = VGroup(doc_glyph(S.WHITE, width=0.9, height=1.2, lines=5), mono("README.md", 22, S.WHITE)
                            ).arrange(DOWN, buff=0.15).move_to([-2.6, 0.9, 0])
            tests = text_panel(["tests/", "  test_chunker.py", "  test_writer.py", "  test_years.py",
                                "  test_experiment.py", "  …", "  fixtures/", "521 lines"], size=20,
                               colors={0: S.WHITE, 7: S.GREY}).move_to([0.25, 0.8, 0])
            pkg = text_panel(["careonex_chunk/", "  cli.py", "  + 7 more files", "  experiment.py",
                              "  hierarchical.py", "  legacy_chunker.py", "11 files · 1,414 lines"], size=20,
                             colors={0: S.WHITE, 3: MEASURE_C, 4: MEASURE_C, 5: MEASURE_C, 6: S.GREY})
            pkg.move_to([4.1, 0.8, 0])
            shade = VGroup(*[SurroundingRectangle(pkg.rows[i], buff=0.03, stroke_width=0).set_fill(MEASURE_C, 0.3)
                             for i in (3, 4, 5)])
            shade_lab = mono("555 lines: chunk's own experiment", 20, MEASURE_C).next_to(pkg, DOWN, buff=0.15)
            shade_lab.align_to(pkg, RIGHT)
            self.play(slots[3].bg.animate.set_stroke(BUILD_C).set_fill(BUILD_C, 0.25),
                      slots[3].label.animate.set_opacity(1), FadeIn(readme, shift=UP * 0.3), run_time=0.7)
            vo.wait_until("a tests folder")
            self.play(slots[4].bg.animate.set_stroke(BUILD_C).set_fill(BUILD_C, 0.25),
                      slots[4].label.animate.set_opacity(1), FadeIn(tests, shift=UP * 0.3), run_time=0.7)
            vo.wait_until("and the package")
            self.play(slots[5].bg.animate.set_stroke(BUILD_C).set_fill(BUILD_C, 0.25),
                      slots[5].label.animate.set_opacity(1), FadeIn(pkg, shift=UP * 0.3), run_time=0.7)
            vo.wait_until("three of them shaded")
            self.play(FadeIn(shade), FadeIn(shade_lab), run_time=0.8)
            vo.wait_until("The design document")
            rule = text_panel(["# docs/milestone4/design.md:660-662",
                               "Every service is a folder under src/ with",
                               "its own Dockerfile, pyproject.toml and",
                               "uv.lock, README.md, package careonex_<name>/",
                               "and offline tests/."], size=20, colors={0: S.GREY})
            rule.move_to([0, -2.3, 0]).align_to([-3.85, 0, 0], LEFT)
            tg = VGroup(evidence_tag("notes"), evidence_tag("code")).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            tg.next_to(rule, RIGHT, buff=0.3)
            self.play(FadeOut(shade_lab), FadeIn(rule, shift=UP * 0.2), FadeIn(tg), run_time=0.9)
            vo.wait_until("Each step is its own")
            self.play(Indicate(slots, color=BUILD_C, scale_factor=1.04), run_time=vo.remaining(minimum=0.8))

        # 4 ---------------------------------------------------------------- all nine drawers; four exceptions
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(readme, tests, pkg, shade, rule, tg)), FadeOut(slots),
                      ch.animate.shift(LEFT * 0.45), ch.box.animate.set_stroke(S.GREY, 2), run_time=0.6)
            # grid: one row per drawer, six slots per row
            col_x = [-3.45 + i * 0.48 for i in range(6)]
            heads = sans("1 Dockerfile · 2 pyproject · 3 uv.lock · 4 README · 5 tests/ · 6 package", 20, S.GREY)
            heads.move_to([0, TOP + 0.5, 0]).align_to([col_x[0] - 0.2, 0, 0], LEFT)
            missing = {("reranker", 0), ("web", 5)}
            odd = {("data", 0), ("voice", 0)}
            cells, cell_of, num_of = VGroup(), {}, {}
            for i, n in enumerate(SRC_FOLDERS):
                y = TOP - i * PITCH
                for j, x in enumerate(col_x):
                    sq = Square(side_length=0.36, stroke_color=S.GREY_DARK, stroke_width=2).move_to([x, y, 0])
                    num = mono(str(j + 1), 20, S.GREY).move_to(sq)
                    num_of[(n, j)] = num
                    cells.add(sq, num)
                    cell_of[(n, j)] = sq
            self.play(*[d.animate.shift(RIGHT * 0.12) for d in cab.ds], FadeIn(cells), FadeIn(heads),
                      run_time=0.8)
            lit = [AnimationGroup(cell_of[k].animate.set_fill(BUILD_C, 0.8).set_stroke(BUILD_C),
                                  num_of[k].animate.set_color(S.BG)) for k in cell_of if k not in missing]
            self.play(LaggedStart(*lit, lag_ratio=0.03), run_time=1.6)
            vo.wait_until("four of them bend")
            gaps = VGroup(*[Cross(cell_of[k], stroke_color=S.RED, stroke_width=3, scale_factor=0.7) for k in missing])
            rings = VGroup(*[Circle(radius=0.27, color=NOTE_C, stroke_width=3).move_to(cell_of[k]) for k in odd])
            self.play(Create(gaps), Create(rings), run_time=0.8)
            nx = -0.1

            def row_y(n):
                return TOP - SRC_FOLDERS.index(n) * PITCH

            # reranker
            vo.wait_until("The reranker has no")
            n_rr = note("no Dockerfile: trains in AWS's PyTorch image").move_to([0, row_y("reranker"), 0])
            n_rr.align_to([nx, 0, 0], LEFT)
            q_rr = text_panel(["# README.md:11",
                               "…except src/reranker: its training",
                               "runs in AWS's PyTorch image on",
                               "SageMaker (or on a laptop), and the",
                               "model it trains ships inside the",
                               "retrieve image."], size=20, colors={0: S.GREY})
            q_rr.move_to([3.2, 0.85, 0])
            self.play(FadeIn(n_rr, shift=LEFT * 0.2), FadeIn(q_rr), run_time=0.8)
            # web
            vo.wait_until("Web has no")
            n_web = note("no package folder: server.py + static/").move_to([0, row_y("web"), 0])
            n_web.align_to([nx, 0, 0], LEFT)
            q_web = text_panel(["# src/web/pyproject.toml:16",
                                'careonex-voice = { path = "../voice",',
                                "                   editable = true }",
                                "# docker-compose.yml:138",
                                "context: ./src",
                                "# the bridge depends on the",
                                "# sibling voice package"], size=20,
                               colors={0: S.GREY, 3: S.GREY}).move_to([3.2, 0.85, 0])
            self.play(FadeOut(q_rr), FadeIn(n_web, shift=LEFT * 0.2), FadeIn(q_web), run_time=0.8)
            # data
            vo.wait_until("Data has one image")
            n_data = note("one image, two Compose services: data, ingest").move_to([0, row_y("data"), 0])
            n_data.align_to([nx, 0, 0], LEFT)
            self.play(FadeOut(q_web), FadeIn(n_data, shift=LEFT * 0.2), run_time=0.7)
            # voice
            vo.wait_until("And voice's own image")
            n_v = note("its image runs only the smoke test").move_to([0, row_y("voice"), 0])
            n_v.align_to([nx, 0, 0], LEFT)
            n_v2 = sans("(the live agent is imported by web)", 20, NOTE_C).move_to([0, row_y("retrieve"), 0])
            n_v2.align_to([nx, 0, 0], LEFT)
            self.play(FadeIn(n_v, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("the live agent")
            tag = evidence_tag("code").move_to([5.4, row_y("chunk"), 0])
            self.play(FadeIn(n_v2, shift=DOWN * 0.1), FadeIn(tag), run_time=vo.remaining(minimum=0.6))

        # 5 ---------------------------------------------------------------- lock sizes
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(cab, cells, heads, gaps, rings, n_rr, n_web, n_data, n_v, n_v2, tag)),
                      run_time=0.6)
            ttl = VGroup(sans("packages pinned in each uv.lock", 26, S.WHITE), mono("(≈)", 22, S.GREY)
                         ).arrange(RIGHT, buff=0.2).move_to([0, 3.1, 0])
            bars = bar_chart([v for _, v in LOCKS], [n for n, _ in LOCKS], width=7.5, bar_h=0.4, size=22,
                             color=BUILD_C, gap=0.18)
            bars.move_to([-0.3, -0.25, 0])
            for name, row in zip([n for n, _ in LOCKS], bars):
                if name == "reranker":
                    row[1].set_fill(MEASURE_C, 0.9)
                elif name in ("retrieve", "web", "voice"):
                    row[1].set_fill(LIVE_C, 0.9)
            pt = VGroup(weight(0.36), sans("PyTorch", 22, AWS_C)).arrange(RIGHT, buff=0.1)
            pt.next_to(bars[-1], RIGHT, buff=0.25)
            meas = evidence_tag("measured").move_to([4.8, -3.2, 0])
            self.play(FadeIn(ttl), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 1.5) for r in bars], lag_ratio=0.12), FadeIn(meas),
                      run_time=2.0)
            idx = {n: i for i, (n, _) in enumerate(LOCKS)}
            for anc, n in [("K B sync pins", "kb-sync"), ("chunk about thirty", "chunk"),
                           ("retrieve sixty-eight", "retrieve"), ("and the reranker", "reranker")]:
                vo.wait_until(anc)
                self.play(Indicate(bars[idx[n]], color=QUERY_C, scale_factor=1.05), run_time=0.6)
            self.play(FadeIn(pt, shift=LEFT * 0.2), run_time=vo.remaining(minimum=0.5))
        card = pause_and_ponder(self, "Why not one uv.lock\nfor the whole repo?", seconds=8)

        # 6 ---------------------------------------------------------------- shared env vs nine locks
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(card), FadeOut(VGroup(ttl, bars, pt, meas)), run_time=0.6)

            def mini(n, w=1.55):
                b = RoundedRectangle(width=w, height=0.42, corner_radius=0.06, stroke_color=S.GREY,
                                     stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
                return VGroup(b, mono(n, 22, S.WHITE).move_to(b).align_to(b, LEFT)
                              .shift(RIGHT * 0.08))

            left_t = sans("one shared environment", 24, S.WHITE)
            rows_l = VGroup()
            for n in SRC_FOLDERS:
                rows_l.add(VGroup(mini(n), weight(0.3)).arrange(RIGHT, buff=0.12))
            rows_l.arrange_in_grid(rows=5, cols=2, buff=(0.35, 0.14))
            one_lock = VGroup(lock_glyph(S.GREY, 0.36), mono("one uv.lock", 22, S.GREY)).arrange(RIGHT, buff=0.12)
            L = VGroup(left_t, rows_l, one_lock).arrange(DOWN, buff=0.25).move_to([-3.4, 0.6, 0])
            right_t = sans("nine separate locks", 24, S.WHITE)
            rows_r = VGroup()
            for n in SRC_FOLDERS:
                items = [mini(n), lock_glyph(BUILD_C, 0.26)]
                if n == "reranker":
                    items.append(weight(0.3))
                rows_r.add(VGroup(*items).arrange(RIGHT, buff=0.12))
            rows_r.arrange_in_grid(rows=5, cols=2, buff=(0.35, 0.14), cell_alignment=LEFT)
            R = VGroup(right_t, rows_r).arrange(DOWN, buff=0.25).move_to([3.4, 0.85, 0])
            vs = mono("vs", 26, S.GREY).move_to([0, 0.6, 0])
            self.play(FadeIn(left_t), FadeIn(rows_l), FadeIn(one_lock), run_time=0.9)
            vo.wait_until("and every change")
            self.play(LaggedStart(*[Indicate(r[1], color=AWS_C, scale_factor=1.4) for r in rows_l], lag_ratio=0.1),
                      run_time=1.4)
            vo.wait_until("A uv workspace")
            ws = VGroup(sans("third option · uv workspace:", 22, S.GREY),
                        mono("one lock, uv sync --package <name>", 22, S.WHITE)).arrange(RIGHT, buff=0.2)
            ws.move_to([0, -2.05, 0])
            self.play(FadeIn(ws, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("but the team chose")
            commit = VGroup(mono("87b87f0", 20, S.GREY),
                            serif('"one container per step, Dockerfile + uv pyproject + README + tests each"', 22,
                                  S.WHITE)).arrange(RIGHT, buff=0.2).move_to([0, -2.7, 0])
            self.play(FadeIn(vs), FadeIn(right_t), FadeIn(rows_r), FadeIn(commit), run_time=1.0)
            vo.wait_until("Why not a workspace")
            inf = evidence_tag("inferred", "why not a workspace: ask Nadir").move_to([-1.2, -3.3, 0])
            see = see_chips("E6").move_to([5.3, -3.3, 0])
            self.play(FadeIn(inf), FadeIn(see), run_time=vo.remaining(minimum=0.6))

        # 7 ---------------------------------------------------------------- four words, then the funnel
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(left_t, rows_l, one_lock, right_t, rows_r, vs, ws, commit, inf, see)),
                      run_time=0.6)
            defs = [("image", "the frozen box a Dockerfile builds", "An image is"),
                    ("container", "a running copy of an image", "A container is"),
                    ("Compose service", "a named slot in docker-compose.yml that says how to run one",
                     "A Compose service is"),
                    ("profile", "a label that keeps a service out of plain docker compose up", "And a profile")]
            cards = VGroup()
            for i, (term, line, anc) in enumerate(defs):
                c = what_is(term, line, width=11.0, size=24)
                c.move_to([0, 2.6 - i * 1.25, 0])
                cards.add(c)
                vo.wait_until(anc)
                self.play(FadeIn(c, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("So nine folders")
            self.play(FadeOut(cards), run_time=0.5)
            steps = VGroup()
            colors = [S.GREY, BUILD_C, S.WHITE, LIVE_C]
            for (num, lab), col in zip(FUNNEL, colors):
                box = RoundedRectangle(width=2.5, height=1.6, corner_radius=0.12, stroke_color=col,
                                       stroke_width=2.5).set_fill(col, 0.1)
                labl = VGroup(*[sans(t, 22, S.WHITE) for t in {"Compose services": ["Compose", "services"],
                                                                "running by default": ["running", "by default"]
                                                                }.get(lab, [lab])]).arrange(DOWN, buff=0.04)
                inner = VGroup(mono(num, 50, col), labl).arrange(DOWN, buff=0.1).move_to(box)
                steps.add(VGroup(box, inner))
            steps.arrange(RIGHT, buff=0.6).move_to([0, 0.6, 0])
            arrows = VGroup(*[Arrow(steps[i].get_right(), steps[i + 1].get_left(), buff=0.06, color=S.GREY,
                                    stroke_width=3, tip_length=0.16) for i in range(3)])
            self.play(FadeIn(steps[0], shift=RIGHT * 0.2), run_time=0.5)
            for i, anc in enumerate(["make eight images", "which fill nine", "two of them run"]):
                vo.wait_until(anc)
                self.play(GrowArrow(arrows[i]), FadeIn(steps[i + 1], shift=RIGHT * 0.2), run_time=0.6)
            capf = serif("images built by Compose and CI", 26, S.GREY).next_to(steps, DOWN, buff=0.4)
            grey = sans("+ the M3 cloud image from deploy/retrieve (E8)", 22, S.GREY).next_to(capf, DOWN, buff=0.15)
            tagm = VGroup(evidence_tag("measured"), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            tagm.next_to(grey, DOWN, buff=0.3)
            self.play(FadeIn(capf), FadeIn(grey), FadeIn(tagm), run_time=vo.remaining(minimum=0.6))

        # 8 ---------------------------------------------------------------- a folder is not a microservice
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(VGroup(steps, arrows, capf, grey, tagm)), run_time=0.5)
            vo.wait_until("A microservice is")
            ms = what_is("microservice", "a separately running program with its own API", width=9.0,
                         size=26).move_to([0, 2.5, 0])
            self.play(FadeIn(ms, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("By that test")
            r1 = tag_box("long-lived", "retrieve", "answers HTTP", LIVE_C, width=3.4)
            r2 = tag_box("long-lived", "web (+ voice library)", "answers the browser", LIVE_C, width=5.0)
            two = VGroup(r1, r2).arrange(RIGHT, buff=0.6).move_to([0, 0.55, 0])
            self.play(FadeIn(two, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("The rest are")
            jobs = VGroup(*[tag_box("one-shot", n, None, BUILD_C, width=1.75, name_size=22)
                            for n in ["data", "ingest", "extract", "chunk", "validate", "kb-sync"]])
            jobs.arrange(RIGHT, buff=0.2)
            smoke = tag_box("one-shot", "smoke test", None, OTHER_C, width=2.2, name_size=22)
            bottom = VGroup(jobs, smoke).arrange(DOWN, buff=0.3).move_to([0, -1.85, 0])
            self.play(LaggedStart(*[FadeIn(j, shift=UP * 0.15) for j in jobs], lag_ratio=0.1), run_time=1.2)
            self.play(FadeIn(smoke, shift=UP * 0.15), run_time=0.5)
            see = see_chips("E6").move_to([5.4, -3.3, 0])
            self.play(FadeIn(see), run_time=vo.remaining(minimum=0.4))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
