"""S04 · A Dockerfile, line by line (DockerfileReader).

src/data/Dockerfile (READ IN CODE, milestone4 @ b75a300) as a code panel on the left, 12 lines at a time; an empty
GREEN crate on the right. Each instruction lights in turn; a line that changes files drops a GREEN slab into the
crate, a settings line (ENV, WORKDIR) drops a thin WHITE strip. Beats: line 1 (BuildKit dialect, cache mounts),
line 2 (base image from Docker Hub, "a tag, not a digest"), line 5 (borrow one file), lines 7-12 (settings),
lines 14-17 (wish list + receipt, libraries only), lines 19-22 (our code, the catalog, the second uv sync), then the
chunk Dockerfile (14 lines, abridged on screen) and the eight images: six of the other seven follow the pattern.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CHUNK_LINES, CONT_C, DATA_LINES, ERR_C, LAYER_C, MONO, NARRATION, QUESTION_C, STRIP_C,
                    TRACK_P1, IMAGES, chip, course_tag, doc_glyph, evidence_tag, born_on, mark_ok, mono, sans,
                    serif)

SAY = NARRATION["S04"]

# ------------------------------------------------------------------ local helpers (this scene only)
KEYWORDS = ("FROM", "COPY", "RUN", "ENV", "WORKDIR", "USER", "ENTRYPOINT", "CMD")
KW_C = CONT_C
PITCH = 0.32
CODE_SIZE = 20


def track(active: str, size: float = 20) -> VGroup:
    """The Part 1 journey strip at 20 pt (tight spacing so it fits without shrinking)."""
    chips = []
    for name in TRACK_P1:
        on = name == active
        chips.append(chip(name, S.PINK if on else S.GREY_DARK, size=size, fill=0.35 if on else 0.06))
    row = VGroup(*chips).arrange(RIGHT, buff=0.2)
    arrows = [Line(a.get_right() + RIGHT * 0.02, b.get_left() + LEFT * 0.02, color=S.GREY_DARK, stroke_width=2)
              for a, b in zip(chips, chips[1:])]
    g = VGroup(row, *arrows)
    g.move_to([0, 3.55 - g.height / 2, 0])
    return g


def code_line(text: str, size: float = CODE_SIZE) -> Text:
    """One monospace code line. A hidden '|' strut in front keeps every line the same height and keeps the
    indentation; the strut is made invisible."""
    color = S.GREY if text.lstrip().startswith("#") else S.WHITE
    t2c = {}
    if not text.lstrip().startswith("#"):
        for k in KEYWORDS:
            if text.startswith(k + " "):
                t2c[k] = KW_C
    t = Text("|" + text, font=MONO, font_size=size, color=color, t2c=t2c)
    t[0].set_opacity(0)
    return t


def code_window(lines: list[str], first_no: int, width: float, top_left, title: str | None = None) -> VGroup:
    """A dark panel with numbered lines at a fixed pitch. .rows[i], .nums[i] (line first_no + i), .bg, .no(n)."""
    x0, y0 = top_left[0], top_left[1]
    pad = 0.2
    rows, nums = VGroup(), VGroup()
    for i, ln in enumerate(lines):
        y = y0 - pad - PITCH * (i + 0.5)
        n = Text("|" + f"{first_no + i:>2}", font=MONO, font_size=CODE_SIZE, color=S.GREY_DARK)
        n[0].set_opacity(0)
        n.move_to([x0 + 0.1, y, 0], aligned_edge=LEFT)
        t = code_line(ln)
        t.move_to([x0 + 0.62, y, 0], aligned_edge=LEFT)
        rows.add(t)
        nums.add(n)
    h = PITCH * len(lines) + 2 * pad
    bg = RoundedRectangle(width=width, height=h, corner_radius=0.12, stroke_color=S.GREY_DARK,
                          stroke_width=2).set_fill(S.GREY_DARKER, 1)
    bg.move_to([x0 + width / 2, y0 - h / 2, 0])
    g = VGroup(bg, nums, rows)
    g.bg, g.rows, g.nums, g.first = bg, rows, nums, first_no
    g.no = lambda n: (rows[n - first_no], nums[n - first_no])
    return g


def light(panel: VGroup, first: int, last: int | None = None) -> VGroup:
    """A YELLOW highlight behind lines first..last of a code window (YELLOW underline + soft band)."""
    last = last or first
    r0, _ = panel.no(first)
    r1, _ = panel.no(last)
    top = r0.get_center()[1] + PITCH / 2
    bot = r1.get_center()[1] - PITCH / 2
    w = panel.bg.width - 0.16
    band = Rectangle(width=w, height=top - bot, stroke_width=0).set_fill(QUESTION_C, 0.13)
    band.move_to([panel.bg.get_center()[0], (top + bot) / 2, 0])
    ul = Line([band.get_left()[0] + 0.55, bot + 0.02, 0], [band.get_right()[0] - 0.1, bot + 0.02, 0],
              color=QUESTION_C, stroke_width=2.5)
    return VGroup(band, ul)


def layer(label: str, kind: str = "slab", width: float = 3.2, thick: bool = False) -> VGroup:
    """GREEN slab (files) or thin WHITE strip (settings), label at 20 pt."""
    if kind == "slab":
        h = 0.62 if thick else 0.38
        r = RoundedRectangle(width=width, height=h, corner_radius=0.05, stroke_color=LAYER_C,
                             stroke_width=2).set_fill(LAYER_C, 0.45)
    else:
        h = 0.3
        r = Rectangle(width=width, height=h, stroke_color=STRIP_C, stroke_width=1.5).set_fill(STRIP_C, 0.12)
    t = mono(label, 20, S.WHITE).move_to(r) if label else VGroup()
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def note(text: str, color: str = QUESTION_C, size: float = 22) -> Text:
    return serif(text, size, color)


def sticky_line(text: str, size: float = 20) -> VGroup:
    t = mono(text, size, S.BG)
    bg = Rectangle(width=t.width + 0.2, height=t.height + 0.16, stroke_width=0).set_fill(QUESTION_C, 0.92)
    bg.move_to(t)
    return VGroup(bg, t)


def small_crate(name: str, width: float | None = None, height: float = 0.55) -> VGroup:
    t = mono(name, 20, S.WHITE)
    w = width or t.width + 0.4
    r = RoundedRectangle(width=w, height=height, corner_radius=0.06, stroke_color=LAYER_C,
                         stroke_width=2.5).set_fill(LAYER_C, 0.15)
    t.move_to(r)
    return VGroup(r, t)


# ------------------------------------------------------------------ layout constants
PANEL_X, PANEL_TOP, PANEL_W = -6.55, 2.55, 9.15
CRATE_X0, CRATE_X1 = 3.0, 6.5
CRATE_BOT, CRATE_TOP = -3.3, 0.72
CRATE_CX = (CRATE_X0 + CRATE_X1) / 2
FREE_Y = 2.05                     # centre of the free area above the crate
NOTE_POS = [-6.4, -2.1, 0]        # margin notes under the code panel (left aligned)


def abridge(line: str, n: int = 50) -> str:
    return line if len(line) <= n else line[: n - 1].rstrip() + "…"


class DockerfileReader(VoiceScene):
    def construct(self):
        self.stack_top = CRATE_BOT + 0.06
        trk = track("layer")

        # 1 ---------------------------------------------------------------- the recipe; line 1
        with self.voiceover(SAY[0]) as vo:
            head = VGroup(mono("src/data/Dockerfile", 22, S.WHITE), sans("36 lines", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.25)
            head.move_to([PANEL_X + 0.1, PANEL_TOP + 0.25, 0], aligned_edge=LEFT)
            panel = code_window([abridge(x) for x in DATA_LINES[0:12]], 1, PANEL_W, [PANEL_X, PANEL_TOP])
            self.panel = panel
            walls = VGroup(Line([CRATE_X0, CRATE_TOP, 0], [CRATE_X0, CRATE_BOT, 0]),
                           Line([CRATE_X0, CRATE_BOT, 0], [CRATE_X1, CRATE_BOT, 0]),
                           Line([CRATE_X1, CRATE_BOT, 0], [CRATE_X1, CRATE_TOP, 0])).set_stroke(LAYER_C, 3.5)
            floor = Rectangle(width=CRATE_X1 - CRATE_X0, height=CRATE_TOP - CRATE_BOT, stroke_width=0
                              ).set_fill(LAYER_C, 0.06).move_to([CRATE_CX, (CRATE_TOP + CRATE_BOT) / 2, 0])
            cname = mono("careonex/data:local", 20, S.WHITE).move_to([CRATE_CX, CRATE_TOP + 0.3, 0])
            crate = VGroup(floor, walls, cname)
            tag = evidence_tag("code").move_to([-6.55, -3.3, 0], aligned_edge=LEFT)
            born = born_on("10-04 · 10-19", "Nadir", "first Dockerfiles · src/ layout").next_to(tag, RIGHT, buff=0.18)
            course = course_tag("AC215 L2 05:09–12:30").move_to(NOTE_POS, aligned_edge=LEFT)
            self.play(FadeIn(trk), run_time=0.6)
            self.play(FadeIn(head), FadeIn(panel.bg), LaggedStart(*[FadeIn(VGroup(n, r)) for n, r in
                                                                     zip(panel.nums, panel.rows)], lag_ratio=0.05),
                      FadeIn(crate), run_time=1.6)
            self.play(FadeIn(tag), FadeIn(born), FadeIn(course), run_time=0.6)

            vo.wait_until("each line that changes files")
            legend = VGroup(VGroup(layer("", width=0.8), serif("files: a layer", 20, S.GREY)
                                   ).arrange(RIGHT, buff=0.15),
                            VGroup(layer("", "strip", width=0.8), serif("settings: a strip", 20, S.GREY)
                                   ).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            legend.move_to([CRATE_CX, -1.3, 0])
            self.play(FadeIn(legend, shift=DOWN * 0.2), run_time=0.8)

            vo.wait_until("Here is the one for our data service")
            self.play(Indicate(head[0], color=QUESTION_C), run_time=0.9)

            vo.wait_until("Line one asks BuildKit")
            self.play(FadeOut(legend), FadeOut(course), run_time=0.4)
            hl = light(panel, 1)
            n1 = note("asks BuildKit for the dialect with cache mounts").move_to(NOTE_POS, aligned_edge=LEFT)
            self.play(FadeIn(hl), panel.nums[0].animate.set_color(QUESTION_C), FadeIn(n1, shift=UP * 0.1),
                      run_time=0.8)
            vo.wait_until("a cache folder")
            folder = VGroup(doc_glyph(S.GREY, width=0.42, height=0.55, lines=3),
                            VGroup(mono("uv cache", 20, S.WHITE),
                                   serif("survives between builds", 20, S.GREY)).arrange(DOWN, buff=0.06,
                                                                                         aligned_edge=LEFT)
                            ).arrange(RIGHT, buff=0.2).move_to([CRATE_CX - 0.25, FREE_Y + 0.15, 0])
            self.play(FadeIn(folder, shift=DOWN * 0.15), run_time=0.8)
            vo.wait_until("never ends up")
            never = VGroup(Arrow(folder.get_bottom(), [CRATE_CX, CRATE_TOP + 0.55, 0], buff=0.05,
                                 color=ERR_C, stroke_width=3, max_tip_length_to_length_ratio=0.3),
                           serif("never inside", 20, ERR_C))
            never[1].next_to(never[0], RIGHT, buff=0.12)
            cross = Cross(never[0], stroke_color=ERR_C, stroke_width=3).scale(0.5)
            self.play(GrowArrow(never[0]), run_time=0.5)
            self.play(Create(cross), FadeIn(never[1]), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.3))
            self.play(FadeOut(VGroup(hl, n1, folder, never, cross)), panel.nums[0].animate.set_color(S.GREY_DARK),
                      run_time=0.4)

        # 2 ---------------------------------------------------------------- line 2 base image, line 5 uv
        with self.voiceover(SAY[1]) as vo:
            hl = light(panel, 2)
            shelf = Line([CRATE_X0, FREE_Y - 0.35, 0], [CRATE_X1, FREE_Y - 0.35, 0], color=S.GREY, stroke_width=3)
            hub = sans("DOCKER HUB", 20, S.GREY).next_to(shelf, UP, buff=0.5).align_to(shelf, LEFT)
            base = small_crate("python:3.12-slim").next_to(shelf, UP, buff=0.02).align_to(shelf, RIGHT)
            hub.next_to(base, UP, buff=0.1).align_to(shelf, LEFT)
            self.play(FadeIn(hl), FadeIn(shelf), FadeIn(hub), FadeIn(base, shift=DOWN * 0.1), run_time=0.9)
            slab0 = self.drop_target(layer("python:3.12-slim"))
            self.play(base.animate.move_to(slab0).set_opacity(0.0), FadeIn(slab0, run_time=0.9), run_time=1.3)
            self.remove(base)

            vo.wait_until("Its name is a tag")
            stk = sticky_line("3.12-slim:\na tag, not a digest").move_to([CRATE_CX, FREE_Y + 0.15, 0])
            self.play(FadeOut(hub), FadeOut(shelf), FadeIn(stk, shift=DOWN * 0.15), run_time=0.7)
            moving = VGroup(mono("3.12-slim", 20, LAYER_C), Arrow(LEFT * 0.4, RIGHT * 0.4, color=S.GREY, buff=0),
                            mono("3.12.x", 20, LAYER_C), sans("(moves with patches)", 20, S.GREY)
                            ).arrange(RIGHT, buff=0.12).move_to(NOTE_POS, aligned_edge=LEFT)
            self.play(FadeIn(moving), run_time=0.6)

            vo.wait_until("Our README calls it pinned")
            readme = VGroup(sans("README:", 20, S.GREY), serif("“pinned”", 22, S.WHITE)
                            ).arrange(RIGHT, buff=0.15)
            readme.move_to(NOTE_POS, aligned_edge=LEFT).shift(DOWN * 0.55)
            self.play(FadeIn(readme), run_time=0.5)
            vo.wait_until("pinned to Python 3.12 is")
            st = Line(readme[1].get_left(), readme[1].get_right(), color=ERR_C, stroke_width=3)
            better = serif("pinned to Python 3.12", 22, LAYER_C).next_to(readme, RIGHT, buff=0.3)
            self.play(Create(st), FadeIn(better, shift=LEFT * 0.1), run_time=0.8)

            vo.wait_until("Line five")
            hl5 = light(panel, 5)
            other = small_crate("astral-sh/uv:0.12").move_to([CRATE_CX, FREE_Y + 0.05, 0])
            gh = sans("GHCR.IO", 20, S.GREY).next_to(other, UP, buff=0.1).align_to(other, LEFT)
            self.play(FadeOut(VGroup(stk, moving, readme, st, better)), ReplacementTransform(hl, hl5), run_time=0.5)
            self.play(FadeIn(other), FadeIn(gh), run_time=0.5)
            n5 = note("borrow one file from another image").move_to(NOTE_POS, aligned_edge=LEFT)
            vo.wait_until("borrows a single file")
            uvfile = VGroup(doc_glyph(LAYER_C, width=0.3, height=0.4, lines=2), mono("/uv", 20, S.WHITE)
                            ).arrange(RIGHT, buff=0.08).move_to(other)
            self.play(FadeIn(n5), uvfile.animate.next_to(other, DOWN, buff=0.12), run_time=0.8)
            slab1 = self.drop_target(layer("uv tool: /bin/uv"))
            self.play(uvfile.animate.move_to(slab1).set_opacity(0), FadeIn(slab1), run_time=1.0)
            self.remove(uvfile)
            self.wait(max(0.1, vo.remaining() - 0.4))
            self.play(FadeOut(VGroup(other, gh, n5, hl5)), run_time=0.4)

        # 3 ---------------------------------------------------------------- ENV: sticky notes, a strip
        with self.voiceover(SAY[2]) as vo:
            hl = light(panel, 7, 10)
            envs = ["UV_COMPILE_BYTECODE", "UV_LINK_MODE", "UV_PROJECT_ENVIRONMENT", "PYTHONUNBUFFERED"]
            notes = VGroup(*[sticky_line(e) for e in envs])
            for nt, ln in zip(notes, range(7, 11)):
                nt.move_to(panel.no(ln)[0].get_center())
                nt.set_opacity(0)
            self.play(FadeIn(hl), run_time=0.4)
            targets = VGroup(*[sticky_line(e) for e in envs]).arrange(DOWN, buff=0.06)
            targets.move_to([4.6, -0.75, 0])
            self.play(LaggedStart(*[Transform(n, t) for n, t in zip(notes, targets)], lag_ratio=0.2), run_time=1.4)
            vo.wait_until("so they add a thin strip")
            st_env = self.drop_target(layer("ENV ×4", "strip"))
            self.play(ReplacementTransform(notes, st_env), run_time=0.9)
            hl12 = light(panel, 12)
            self.play(ReplacementTransform(hl, hl12), run_time=0.4)
            st_wd = self.drop_target(layer("WORKDIR /app", "strip"))
            self.play(FadeIn(st_wd, shift=DOWN * 0.4), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.4))
            self.play(FadeOut(hl12), run_time=0.3)

        # 4 ---------------------------------------------------------------- lines 14-17: wish list + receipt
        with self.voiceover(SAY[3]) as vo:
            new = code_window([abridge(x) for x in DATA_LINES[10:22]], 11, PANEL_W, [PANEL_X, PANEL_TOP])
            self.play(FadeOut(VGroup(panel.nums, panel.rows), shift=UP * 0.6),
                      FadeIn(VGroup(new.nums, new.rows), shift=UP * 0.6), run_time=0.8)
            self.remove(panel)
            self.add(new)
            panel = self.panel = new
            hl = light(panel, 14, 17)
            self.play(FadeIn(hl), run_time=0.4)
            vo.wait_until("Copy in the wish list")
            docs = VGroup()
            for name, what in [("pyproject.toml", "wish list"), ("uv.lock", "receipt")]:
                docs.add(VGroup(doc_glyph(LAYER_C, width=0.34, height=0.45, lines=3),
                                VGroup(mono(name, 20, S.WHITE), serif(what, 20, S.GREY)
                                       ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)).arrange(RIGHT, buff=0.15))
            docs.arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([CRATE_CX, FREE_Y + 0.15, 0])
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.1) for d in docs], lag_ratio=0.3), run_time=1.0)
            vo.wait_until("and install exactly")
            sl_copy = self.drop_target(layer("COPY toml + lock"))
            self.play(ReplacementTransform(docs, sl_copy), run_time=0.9)
            n14 = note("wish list in, receipt in, install the libraries only").move_to(NOTE_POS, aligned_edge=LEFT)
            sl_libs = self.drop_target(layer("uv sync: libraries", thick=True))
            pk = VGroup(*[Dot(radius=0.05, color=LAYER_C) for _ in range(18)])
            for i, d in enumerate(pk):
                d.move_to([CRATE_X0 + 0.3 + (i % 9) * 0.38, FREE_Y + 0.4 - 0.4 * (i // 9), 0])
            self.play(FadeIn(n14), LaggedStart(*[FadeIn(d) for d in pk], lag_ratio=0.03), run_time=0.8)
            self.play(LaggedStart(*[d.animate.move_to(sl_libs.get_center()).set_opacity(0) for d in pk],
                                  lag_ratio=0.03), FadeIn(sl_libs), run_time=1.3)
            self.remove(pk)
            vo.wait_until("Libraries only")
            nocode = serif("none of our code yet", 22, S.GREY).next_to(sl_libs, UP, buff=0.12)
            if nocode.get_top()[1] > CRATE_TOP + 0.05:
                nocode.move_to([CRATE_CX, FREE_Y, 0])
            self.play(FadeIn(nocode), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.4))
            self.play(FadeOut(VGroup(hl, n14, nocode)), run_time=0.4)

        # 5 ---------------------------------------------------------------- lines 19-22: our code, catalog, sync
        with self.voiceover(SAY[4]) as vo:
            hl = light(panel, 19)
            sl_code = self.drop_target(layer("COPY careonex_data"))
            n19 = note("now the code").move_to(NOTE_POS, aligned_edge=LEFT)
            self.play(FadeIn(hl), FadeIn(n19), run_time=0.5)
            self.play(FadeIn(sl_code, shift=DOWN * 0.8), run_time=0.8)
            vo.wait_until("and the list of twenty-five sources")
            hl20 = light(panel, 20)
            n20 = VGroup(note("the 25-source list is baked in: editing it needs a rebuild"),
                         mono("justfile:34-35", 20, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            n20.move_to(NOTE_POS, aligned_edge=LEFT).shift(DOWN * 0.2)
            sl_cat = self.drop_target(layer("COPY catalog"))
            self.play(ReplacementTransform(hl, hl20), FadeOut(n19), run_time=0.4)
            self.play(FadeIn(sl_cat, shift=DOWN * 0.8), FadeIn(n20), run_time=0.8)
            vo.wait_until("A second uv sync")
            hl21 = light(panel, 21, 22)
            sl_sync = self.drop_target(layer("uv sync: our code"))
            self.play(ReplacementTransform(hl20, hl21), FadeOut(n20), run_time=0.4)
            self.play(FadeIn(sl_sync, shift=DOWN * 0.8), run_time=0.8)
            vo.wait_until("so the command")
            cmd = VGroup(mono("$ careonex-data", 22, S.WHITE), mark_ok(0.26)).arrange(RIGHT, buff=0.2)
            cmd.move_to([CRATE_CX, FREE_Y + 0.15, 0])
            self.play(FadeIn(cmd, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Why two installs")
            why = VGroup(RoundedRectangle(width=3.4, height=0.6, corner_radius=0.1, stroke_color=QUESTION_C,
                                          stroke_width=2.5).set_fill(S.BG, 0.95),
                         serif("Why two installs?", 24, QUESTION_C))
            why[1].move_to(why[0])
            why.move_to(cmd)
            two = VGroup(SurroundingRectangle(self.layers[5], color=QUESTION_C, buff=0.03),
                         SurroundingRectangle(self.layers[8], color=QUESTION_C, buff=0.03))
            self.play(FadeOut(cmd), FadeIn(why, scale=0.9), Create(two), run_time=0.8)
            vo.wait_until("Hold that thought")
            hold = serif("hold that thought: two scenes", 22, S.GREY).move_to(NOTE_POS, aligned_edge=LEFT)
            self.play(FadeIn(hold), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.3))

        # 6 ---------------------------------------------------------------- the chunk Dockerfile; 6 of 7
        with self.voiceover(SAY[5]) as vo:
            keep = VGroup(why)
            self.play(FadeOut(VGroup(panel, hl21, crate, *self.layers, two, hold, head)),
                      why.animate.move_to([CRATE_CX, -3.25, 0]), run_time=0.8)
            chunk_show = [
                CHUNK_LINES[0], CHUNK_LINES[1], CHUNK_LINES[2], "ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy …",
                CHUNK_LINES[4], CHUNK_LINES[5], "RUN --mount=… uv sync … --no-install-project",
                CHUNK_LINES[7], "RUN --mount=… uv sync --frozen --no-dev",
                "RUN useradd --create-home --uid 1000 app && …", CHUNK_LINES[10],
                'ENV PATH="/opt/venv/bin:$PATH" …', CHUNK_LINES[12], CHUNK_LINES[13]]
            ch_head = VGroup(mono("src/chunk/Dockerfile", 22, S.WHITE), sans("14 lines (long ones shortened)", 20,
                                                                             S.GREY)).arrange(RIGHT, buff=0.25)
            ch_head.move_to([PANEL_X + 0.1, PANEL_TOP + 0.25, 0], aligned_edge=LEFT)
            cp = code_window(chunk_show, 1, PANEL_W, [PANEL_X, PANEL_TOP])
            self.play(FadeIn(ch_head), FadeIn(cp, shift=RIGHT * 0.4), run_time=1.0)
            # the same shape: a GREEN mark for every file-changing line, WHITE for settings
            kinds = ["", "s", "s", "w", "w", "s", "s", "s", "s", "s", "w", "w", "w", "w"]
            marks = VGroup()
            for i, k in enumerate(kinds):
                if not k:
                    continue
                row = cp.rows[i]
                if k == "s":
                    m = RoundedRectangle(width=0.36, height=0.2, corner_radius=0.03, stroke_width=0
                                         ).set_fill(LAYER_C, 0.9)
                else:
                    m = Rectangle(width=0.36, height=0.08, stroke_width=0).set_fill(STRIP_C, 0.9)
                m.move_to([PANEL_X + PANEL_W + 0.25, row.get_center()[1], 0])
                marks.add(m)
            self.play(LaggedStart(*[FadeIn(m, shift=LEFT * 0.2) for m in marks], lag_ratio=0.08), run_time=1.4)

            vo.wait_until("Six of the other seven")
            imgs = VGroup()
            for name in IMAGES:
                c = small_crate(name, width=2.5, height=0.48)
                imgs.add(c)
            imgs.arrange(DOWN, buff=0.08).move_to([CRATE_CX - 0.2, -0.05, 0])
            hdr = sans("OUR 8 IMAGES", 20, LAYER_C).next_to(imgs, UP, buff=0.15)
            self.play(FadeIn(hdr), LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in imgs], lag_ratio=0.08),
                      run_time=1.2)
            ticks = VGroup()
            for c, name in zip(imgs, IMAGES):
                if name != "web":
                    ticks.add(mark_ok(0.22).next_to(c, RIGHT, buff=0.15))
            self.play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.15), run_time=1.2)
            vo.wait_until("One does not")
            web = imgs[IMAGES.index("web")]
            q = serif("?", 30, QUESTION_C).next_to(web, RIGHT, buff=0.18)
            self.play(web[0].animate.set_stroke(QUESTION_C, 3.5), FadeIn(q, scale=1.4), run_time=0.7)
            cap = serif("six of the other seven follow this pattern; web is the exception", 20, S.GREY)
            cap.next_to(cp, DOWN, buff=0.2).align_to(cp, LEFT)
            self.play(FadeIn(cap), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.9))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)

    # ---------------------------------------------------------------- the crate's stack
    def drop_target(self, m: VGroup) -> VGroup:
        """Place a new layer on top of the crate's stack (returns it, not yet added)."""
        if not hasattr(self, "layers"):
            self.layers = []
        m.move_to([CRATE_CX, self.stack_top + m.height / 2, 0])
        self.stack_top += m.height + 0.05
        self.layers.append(m)
        return m
