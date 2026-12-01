"""S06 · Layers and the cache (V-G LayerStack).

The chunk image from its 14 lines (src/chunk/Dockerfile, READ IN CODE for the order), bottom-up: seven GREEN slabs
(files) and two WHITE strips (settings). A YELLOW scan line walks up the stack: unchanged layers turn WHITE
"CACHED"; the first layer whose input changed gets a RED outline; it and every layer above it rebuild (ORANGE, a
clock each). Run 1: chunker.py:19 CHUNKER_VERSION "6" -> "7" (break at COPY careonex_chunk: 4 slabs + the lower
strip CACHED, 3 slabs rebuilt). Run 2: uv.lock (break at COPY pyproject…, the thick install reruns). Quick check q4:
touch (contents, not timestamps; INFERRED until exercise 4). PONDER P2 on src/web/Dockerfile:7-10, then run 3 as
the answer: web's one uv sync sits above COPY web and reruns every time.
The rebuild predictions are INFERRED (settled by exercise 4 / capture L4-d).
"""

from manim import *

from explainer import style as S
from explainer.components import ponder_card
from explainer.scene import VoiceScene

from common import (CACHED_C, CHUNK_BREAK_CODE, CHUNK_BREAK_LOCK, CHUNK_STACK, CHUNK_THICK, CONT_C, ERR_C, GUESS_C,
                    LAYER_C, MONO, NARRATION, QUESTION_C, REBUILD_C, STRIP_C, TRACK_P1, WEB_BREAK_JS, WEB_STACK,
                    answer_card, chip, course_tag, evidence_tag, inferred, mono, quick_check, sans, serif)

SAY = NARRATION["S06"]

PITCH = 0.32
KEYWORDS = ("FROM", "COPY", "RUN", "ENV", "WORKDIR", "USER", "ENTRYPOINT", "CMD")


# ------------------------------------------------------------------ local helpers (this scene only)
def track(active: str, size: float = 20) -> VGroup:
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


def code_window(lines: list[str], numbers: list, top_center) -> VGroup:
    pad = 0.2
    rows, nums = VGroup(), VGroup()
    texts = []
    for ln in lines:
        t2c = {k: CONT_C for k in KEYWORDS if ln.startswith(k + " ")}
        t = Text("|" + ln, font=MONO, font_size=20, color=S.WHITE, t2c=t2c)
        t[0].set_opacity(0)
        texts.append(t)
    width = max(t.width for t in texts) + 0.62 + 2 * pad
    x0 = top_center[0] - width / 2
    y0 = top_center[1]
    for i, t in enumerate(texts):
        y = y0 - pad - PITCH * (i + 0.5)
        lab = "" if numbers[i] is None else f"{numbers[i]:>2}"
        n = Text("|" + lab, font=MONO, font_size=20, color=S.GREY_DARK)
        n[0].set_opacity(0)
        n.move_to([x0 + 0.1, y, 0], aligned_edge=LEFT)
        t.move_to([x0 + 0.62, y, 0], aligned_edge=LEFT)
        rows.add(t)
        nums.add(n)
    h = PITCH * len(lines) + 2 * pad
    bg = RoundedRectangle(width=width, height=h, corner_radius=0.12, stroke_color=S.GREY_DARK,
                          stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to([top_center[0], y0 - h / 2, 0])
    g = VGroup(bg, nums, rows)
    g.bg, g.rows = bg, rows
    return g


def make_layer(label: str, kind: str, width: float, h: float, sub: str | None = None) -> VGroup:
    if kind == "slab":
        r = RoundedRectangle(width=width, height=h, corner_radius=0.05, stroke_color=LAYER_C,
                             stroke_width=2).set_fill(LAYER_C, 0.45)
    else:
        r = Rectangle(width=width, height=h, stroke_color=STRIP_C, stroke_width=1.5).set_fill(STRIP_C, 0.12)
    t = mono(label, 20, S.WHITE)
    if sub:
        t = VGroup(t, serif(sub, 20, S.WHITE)).arrange(DOWN, buff=0.04)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame, g.label, g.kind = r, t, kind
    return g


def make_stack(spec, width: float, x: float, bottom: float, slab_h: float = 0.42, strip_h: float = 0.3,
               thick: int | None = None, thick_h: float = 0.8, buff: float = 0.06, subs: dict | None = None) -> VGroup:
    subs = subs or {}
    layers = []
    y = bottom
    for i, (lab, kind) in enumerate(spec):
        h = thick_h if i == thick else (slab_h if kind == "slab" else strip_h)
        m = make_layer(lab, kind, width, h, subs.get(i))
        m.move_to([x, y + h / 2, 0])
        y += h + buff
        layers.append(m)
    g = VGroup(*layers)
    g.layers = layers
    return g


def look(layer: VGroup, state: str):
    """Target style for a layer: 'fresh', 'cached', 'rebuilt'. Returns an animation."""
    f = layer.frame
    if state == "cached":
        return f.animate.set_fill(CACHED_C, 0.1).set_stroke(CACHED_C, 1.5)
    if state == "rebuilt":
        return f.animate.set_fill(REBUILD_C, 0.45).set_stroke(REBUILD_C, 2.5)
    if layer.kind == "slab":
        return f.animate.set_fill(LAYER_C, 0.45).set_stroke(LAYER_C, 2)
    return f.animate.set_fill(STRIP_C, 0.12).set_stroke(STRIP_C, 1.5)


def clock(r: float = 0.12, color: str = REBUILD_C) -> VGroup:
    c = Circle(radius=r, stroke_color=color, stroke_width=2.5)
    return VGroup(c, Line(c.get_center(), c.get_center() + UP * r * 0.7, color=color, stroke_width=2.5),
                  Line(c.get_center(), c.get_center() + RIGHT * r * 0.5, color=color, stroke_width=2.5))


def status(layer: VGroup, kind: str, big: bool = False) -> VGroup:
    if kind == "cached":
        g = sans("CACHED", 20, CACHED_C)
    elif kind == "reapplied":
        g = sans("re-applied", 20, S.GREY)
    else:
        g = VGroup(clock(0.2 if big else 0.12), sans("rebuilt", 20, REBUILD_C)).arrange(RIGHT, buff=0.1)
    return g.next_to(layer.frame, RIGHT, buff=0.15)


def pencil(color: str = QUESTION_C) -> VGroup:
    body = Rectangle(width=0.7, height=0.14, stroke_width=0).set_fill(color, 1)
    tip = Polygon(body.get_corner(UR), body.get_corner(DR), body.get_right() + RIGHT * 0.18, stroke_width=0
                  ).set_fill(S.WHITE, 1)
    return VGroup(body, tip).rotate(-PI / 5)


def edit_card(path: str, line: str | None, width: float = 4.4) -> VGroup:
    p = mono(path, 20, S.GREY)
    rows = [p]
    if line:
        rows.append(mono(line, 22, S.WHITE))
    inner = VGroup(*rows).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    bg = RoundedRectangle(width=max(width, inner.width + 0.4), height=inner.height + 0.34, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.2)
    g = VGroup(bg, inner)
    g.bg, g.path, g.line = bg, p, rows[1] if line else None
    return g


# ------------------------------------------------------------------ layout
STACK_X, STACK_W, STACK_BOT = -3.35, 5.6, -3.35
RIGHT_X = 4.15                  # centre of the right column [1.85, 6.45]


class LayerStack(VoiceScene):
    def construct(self):
        trk = track("layer")

        # 1 ---------------------------------------------------------------- the chunk image as a stack
        with self.voiceover(SAY[0]) as vo:
            spec = list(CHUNK_STACK)
            spec[3] = ("COPY pyproject.toml uv.lock …", "slab")
            st = make_stack(spec, STACK_W, STACK_X, STACK_BOT, thick=CHUNK_THICK, subs={CHUNK_THICK: "≈ 30 packages"})
            self.st = st
            L = st.layers
            head = VGroup(sans("IMAGE", 20, LAYER_C), mono("careonex/chunk:local", 22, S.WHITE)
                          ).arrange(RIGHT, buff=0.15).next_to(L[-1], UP, buff=0.22)
            src = mono("from src/chunk/Dockerfile, 14 lines", 20, S.GREY).next_to(head, UP, buff=0.12)
            course = course_tag("AC215 L2 18:47").move_to([RIGHT_X, 2.7, 0])
            tags = VGroup(evidence_tag("code"), inferred("rebuilds")).arrange(RIGHT, buff=0.3)
            tags.move_to([RIGHT_X - 0.35, -3.25, 0])
            self.play(FadeIn(trk), FadeIn(src), FadeIn(head), FadeIn(course), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.5) for m in L], lag_ratio=0.18), run_time=2.4)
            vo.wait_until("seven slabs of files")
            n_sl = VGroup(*[m for m in L if m.kind == "slab"])
            n_st = VGroup(*[m for m in L if m.kind == "strip"])
            count = VGroup(VGroup(sans("7", 34, LAYER_C, weight="BOLD"), serif("slabs of files", 24, S.WHITE)
                                  ).arrange(RIGHT, buff=0.15),
                           VGroup(sans("2", 34, STRIP_C, weight="BOLD"), serif("strips of settings", 24, S.WHITE)
                                  ).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            count.move_to([RIGHT_X, 1.2, 0])
            self.play(FadeIn(count[0]), LaggedStart(*[Indicate(m.frame, color=LAYER_C, scale_factor=1.03)
                                                      for m in n_sl], lag_ratio=0.1), run_time=1.2)
            self.play(FadeIn(count[1]), *[Indicate(m.frame, color=S.WHITE, scale_factor=1.03) for m in n_st],
                      run_time=0.8)
            vo.wait_until("Docker keeps every layer")
            rule = VGroup(serif("reused while the instruction", 22, S.WHITE),
                          serif("and its inputs are unchanged", 22, S.WHITE)).arrange(DOWN, buff=0.08,
                                                                                    aligned_edge=LEFT)
            rule.move_to([RIGHT_X, -0.4, 0])
            shelf = VGroup(*[RoundedRectangle(width=0.5, height=0.14, corner_radius=0.03, stroke_width=0
                                              ).set_fill(LAYER_C, 0.6) for _ in range(12)]).arrange_in_grid(3, 4,
                                                                                                         buff=0.08)
            shelf_lab = serif("every layer ever built, kept", 20, S.GREY)
            shelf_g = VGroup(shelf, shelf_lab).arrange(DOWN, buff=0.15).move_to([RIGHT_X, -1.9, 0])
            self.play(FadeIn(shelf_g), run_time=0.8)
            vo.wait_until("and reuses it")
            self.play(FadeIn(rule, shift=UP * 0.1), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(count, rule, shelf_g, course)), run_time=0.5)

        # 2 ---------------------------------------------------------------- run 1: edit the chunker
        with self.voiceover(SAY[1]) as vo:
            card = edit_card("chunker.py:19", 'CHUNKER_VERSION = "6"').move_to(
                [RIGHT_X, 2.35, 0])
            pen = pencil().move_to(card.bg.get_right() + LEFT * 0.45 + UP * 0.15)
            self.play(FadeIn(card), FadeIn(tags), run_time=0.6)
            new_line = mono('CHUNKER_VERSION = "7"', 22, S.WHITE).move_to(card.line)
            new_line[-2].set_color(QUESTION_C)
            self.play(pen.animate.move_to(card.line[-2].get_center() + UR * 0.25), run_time=0.6)
            self.play(Transform(card.line, new_line), Wiggle(pen), run_time=0.8)

            vo.wait_until("Docker walks up the stack")
            scan = Line([STACK_X - STACK_W / 2 - 0.2, 0, 0], [STACK_X + STACK_W / 2 + 0.2, 0, 0], color=QUESTION_C,
                        stroke_width=4).set_y(STACK_BOT - 0.08)
            self.play(Create(scan), FadeOut(pen), run_time=0.5)
            labels = self.walk(vo, scan, L, CHUNK_BREAK_CODE, "The first layer whose", "That layer, and every")
            vo.wait_until("three slabs, a few seconds")
            tally = VGroup(serif("4 slabs + lower strip: CACHED", 22, CACHED_C),
                           serif("3 slabs: rebuilt, seconds", 22, REBUILD_C)).arrange(DOWN, buff=0.1,
                                                                                     aligned_edge=LEFT)
            tally.move_to([RIGHT_X, 1.0, 0])
            self.play(FadeIn(tally), run_time=0.6)

            vo.wait_until("One of those three is the user line")
            usr = L[7]
            why = VGroup(serif("nobody touched it:", 22, S.WHITE), serif("it sits above the break", 22, S.WHITE)
                         ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([RIGHT_X, -0.3, 0])
            self.play(Indicate(usr.frame, color=REBUILD_C), FadeIn(why), run_time=1.0)
            vo.wait_until("It comes after the code on purpose")
            purp = VGroup(*[serif(t, 20, GUESS_C) for t in (
                "after the code on purpose:", "the same line hands /app", "to the app user; moving it up",
                "needs COPY --chown on each", "copy (a small M5 tidy-up)")]).arrange(DOWN, buff=0.05,
                                                                                         aligned_edge=LEFT)
            purp.move_to([RIGHT_X, -1.95, 0])
            box = SurroundingRectangle(purp, color=GUESS_C, buff=0.12, corner_radius=0.08).set_fill(GUESS_C, 0.08)
            self.play(FadeIn(box), FadeIn(purp), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(labels, scan, tally, why, purp, box, card)),
                      *[look(m, "fresh") for m in L], run_time=0.6)

        # 3 ---------------------------------------------------------------- run 2: edit the receipt
        with self.voiceover(SAY[2]) as vo:
            card = edit_card("src/chunk/uv.lock", "a version bumped").move_to([RIGHT_X, 2.35, 0])
            pen = pencil().move_to(card.bg.get_right() + LEFT * 0.45 + UP * 0.15)
            self.play(FadeIn(card), FadeIn(pen), run_time=0.6)
            self.play(pen.animate.move_to(card.line.get_right() + UR * 0.2), card.line.animate.set_color(QUESTION_C),
                      run_time=0.7)
            vo.wait_until("The break moves down")
            scan = Line([STACK_X - STACK_W / 2 - 0.2, 0, 0], [STACK_X + STACK_W / 2 + 0.2, 0, 0], color=QUESTION_C,
                        stroke_width=4).set_y(STACK_BOT - 0.08)
            self.play(Create(scan), FadeOut(pen), run_time=0.4)
            labels = self.walk(vo, scan, L, CHUNK_BREAK_LOCK, None, None, big={CHUNK_THICK}, step=0.45)
            vo.wait_until("so the slow library install")
            mount = VGroup(serif("uv cache mount: re-runs, but", 20, S.WHITE),
                           serif("doesn't re-download what's", 20, S.WHITE),
                           serif("already cached", 20, S.WHITE)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            mount.move_to([RIGHT_X, 0.9, 0])
            arr = Arrow(mount.get_left() + LEFT * 0.05, L[CHUNK_THICK].frame.get_right() + RIGHT * 1.45, buff=0.1,
                        color=S.GREY, stroke_width=2.5)
            self.play(Indicate(L[CHUNK_THICK].frame, color=REBUILD_C), FadeIn(mount), GrowArrow(arr), run_time=1.0)
            vo.wait_until("That is the answer")
            q = VGroup(RoundedRectangle(width=3.4, height=0.6, corner_radius=0.1, stroke_color=QUESTION_C,
                                        stroke_width=2.5).set_fill(S.BG, 0.95), serif("Why two installs?", 24,
                                                                                      QUESTION_C))
            q[1].move_to(q[0])
            q.move_to([RIGHT_X, -0.8, 0])
            self.play(FadeIn(q), run_time=0.5)
            vo.wait_until("libraries first")
            ans = VGroup(serif("libraries first, code second:", 22, LAYER_C),
                         serif("the common edit skips", 22, LAYER_C),
                         serif("the slow part", 22, LAYER_C)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            ans.next_to(q, DOWN, buff=0.25)
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(labels, scan, mount, arr, q, ans, card)), *[look(m, "fresh") for m in L],
                      run_time=0.6)

        # 4 ---------------------------------------------------------------- quick check q4: touch
        with self.voiceover(SAY[3]) as vo:
            qc = quick_check("You touch chunker.py\nwithout changing it.\nWhat rebuilds?", width=4.6, size=24)
            qc.move_to([RIGHT_X, 1.9, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("Probably nothing")
            card = VGroup(mono("chunker.py", 22, S.WHITE),
                          serif("contents: same", 20, LAYER_C), serif("timestamp: new", 20, S.GREY)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([RIGHT_X, 0.0, 0])
            pen = pencil().next_to(card, RIGHT, buff=0.1)
            scan = Line([STACK_X - STACK_W / 2 - 0.2, 0, 0], [STACK_X + STACK_W / 2 + 0.2, 0, 0], color=QUESTION_C,
                        stroke_width=4).set_y(STACK_BOT - 0.08)
            self.play(FadeIn(card), FadeIn(pen), run_time=0.5)
            self.play(Wiggle(pen), Create(scan), run_time=0.6)
            labels = self.walk(vo, scan, L, None, None, None, step=0.22)
            vo.wait_until("BuildKit compares contents")
            ans = answer_card("Probably nothing:\ncontents, not timestamps", width=4.6, size=24, color=GUESS_C)
            ans.move_to(qc)
            tg = VGroup(inferred(), serif("until exercise 4", 20, GUESS_C)).arrange(RIGHT, buff=0.15)
            tg.move_to([RIGHT_X, -1.3, 0])
            self.play(ReplacementTransform(qc, ans), FadeOut(pen), run_time=0.7)
            vo.wait_until("Exercise four")
            self.play(FadeIn(tg), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)

        # 5 ---------------------------------------------------------------- the exception: web's middle lines
        with self.voiceover(SAY[4]) as vo:
            whead = mono("src/web/Dockerfile:7-10", 22, S.WHITE).move_to([0, 3.3, 0])
            wp = code_window(["COPY voice ./voice", "COPY web ./web", "WORKDIR /app/web",
                              "RUN --mount=type=cache,target=/root/.cache/uv \\", "    uv sync --frozen --no-dev"],
                             [7, 8, 9, 10, None], [0, 3.0])
            self.play(FadeIn(whead), FadeIn(wp, shift=DOWN * 0.2), run_time=1.0)
            vo.wait_until("Here are the four middle lines")
            self.play(Indicate(wp.rows[1], color=QUESTION_C), run_time=0.8)
            self.play(Indicate(VGroup(wp.rows[3], wp.rows[4]), color=QUESTION_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        # PONDER P2 (8 s): the kit's card, placed below the code so both stay readable
        ponder = ponder_card("You add a comment to app.js.\nWhich slab breaks, and does uv sync re-run?")
        ponder.move_to(DOWN * 1.0)
        self.play(FadeIn(ponder, scale=0.95), run_time=0.6)
        bar = ponder[3]
        self.play(bar.animate(rate_func=linear).become(bar.copy().scale(0.001, about_point=bar.get_start())),
                  run_time=8)

        # 6 ---------------------------------------------------------------- run 3: web, side by side with chunk
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(ponder), FadeOut(whead), FadeOut(wp), run_time=0.6)
            ghost_spec = [("python:3.12-slim", "slab"), ("COPY uv", "slab"), ("ENV / WORKDIR", "strip"),
                          ("COPY toml+lock", "slab"), ("uv sync: libs", "slab"), ("COPY careonex_chunk", "slab"),
                          ("uv sync", "slab"), ("useradd … chown", "slab"), ("USER / ENV / CMD", "strip")]
            gst = make_stack(ghost_spec, 3.6, -4.7, -2.0, slab_h=0.32, strip_h=0.26, thick=CHUNK_THICK, thick_h=0.5,
                             buff=0.05)
            for m in gst.layers:
                m.set_opacity(0.45)
            ghd = mono("chunk", 22, S.GREY).next_to(gst, UP, buff=0.15)
            wst = make_stack(WEB_STACK, 4.6, -0.35, -2.0)
            W = wst.layers
            whd = VGroup(sans("IMAGE", 20, LAYER_C), mono("careonex/web:local", 22, S.WHITE)).arrange(RIGHT, buff=0.15)
            whd.next_to(wst, UP, buff=0.15)
            self.play(FadeIn(trk), FadeIn(gst), FadeIn(ghd), run_time=0.6)
            self.play(FadeIn(whd), LaggedStart(*[FadeIn(m, shift=DOWN * 0.4) for m in W], lag_ratio=0.12),
                      run_time=1.4)
            card = edit_card("src/web/static/app.js", "// a new comment", width=3.9).move_to([4.45, 2.3, 0])
            card.line.set_color(QUESTION_C)
            self.play(FadeIn(card, shift=LEFT * 0.2), run_time=0.6)

            vo.wait_until("The copy of web breaks")
            scan = Line([-0.35 - 2.5, 0, 0], [-0.35 + 2.5, 0, 0], color=QUESTION_C, stroke_width=4).set_y(-2.08)
            self.play(Create(scan), run_time=0.4)
            labels = self.walk(vo, scan, W, WEB_BREAK_JS, None, None, big={5}, step=0.4)
            vo.wait_until("and yes, uv sync runs again")
            every = serif("every time", 22, REBUILD_C).next_to(labels[-3], RIGHT, buff=0.15)
            self.play(Indicate(W[5].frame, color=REBUILD_C), FadeIn(every), run_time=0.9)

            vo.wait_until("Web's Dockerfile has no libraries-only layer")
            gl = SurroundingRectangle(gst.layers[CHUNK_THICK], color=LAYER_C, buff=0.04)
            gnote = VGroup(serif("chunk: libraries", 20, LAYER_C), serif("below the code", 20, LAYER_C)
                           ).arrange(DOWN, buff=0.04).next_to(gst, DOWN, buff=0.15)
            wl = SurroundingRectangle(W[5], color=REBUILD_C, buff=0.04)
            wnote = serif("web: its one install sits above the code", 20, REBUILD_C).next_to(wst, DOWN, buff=0.2)
            th = gst.layers[CHUNK_THICK]
            self.play(th.frame.animate.set_fill(LAYER_C, 0.45).set_stroke(LAYER_C, 2, opacity=1),
                      th.label.animate.set_opacity(1), Create(gl), FadeIn(gnote), run_time=0.8)
            self.play(Create(wl), FadeIn(wnote), run_time=0.8)
            vo.wait_until("The uv download cache")
            cache = VGroup(serif("uv cache mount:", 20, S.WHITE), serif("no full re-download,", 20, S.WHITE),
                           serif("but the step still runs", 20, S.WHITE)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            cache.move_to([5.0, -0.3, 0])
            tg = inferred("until exercise 4").move_to([4.6, -3.25, 0])
            self.play(FadeIn(cache), FadeIn(tg), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.8))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)

    # ---------------------------------------------------------------- the scan line walks up a stack
    def walk(self, vo, scan, L, brk, at_break: str | None, at_rebuild: str | None, big=frozenset(),
             step: float = 0.5) -> VGroup:
        """Move `scan` up through layers L. Below index `brk`: CACHED. At brk: RED outline. From brk up: rebuilt
        (strips re-applied). brk=None: everything stays cached. Anchors (if given) time the break and the
        rebuild. Returns the labels (statuses and the RED outline)."""
        labels = VGroup()
        n_below = len(L) if brk is None else brk
        for i in range(n_below):
            m = L[i]
            lab = status(m, "cached")
            self.play(scan.animate.set_y(m.get_top()[1] + 0.03), look(m, "cached"), FadeIn(lab), run_time=step)
            labels.add(lab)
        if brk is None:
            return labels
        if at_break:
            vo.wait_until(at_break)
        m = L[brk]
        red = RoundedRectangle(width=m.frame.width + 0.12, height=m.frame.height + 0.12, corner_radius=0.07,
                               stroke_color=ERR_C, stroke_width=4).move_to(m.frame)
        chg = sans("changed", 20, ERR_C).next_to(red, LEFT, buff=0.1) if m.frame.get_left()[0] > -4.5 else \
            sans("changed", 20, ERR_C).move_to(red.get_left() + RIGHT * 0.6).shift(UP * 0)
        self.play(scan.animate.set_y(m.get_center()[1]), Create(red), run_time=0.6)
        labels.add(red)
        if at_rebuild:
            vo.wait_until(at_rebuild)
        anims, labs = [], []
        for j in range(brk, len(L)):
            m = L[j]
            if m.kind == "strip":
                lab = status(m, "reapplied")
            else:
                lab = status(m, "rebuilt", big=j in big)
                anims.append(look(m, "rebuilt"))
            labs.append(lab)
        self.play(scan.animate.set_y(L[-1].get_top()[1] + 0.05), *anims,
                  LaggedStart(*[FadeIn(x) for x in labs], lag_ratio=0.25), run_time=1.4)
        labels.add(*labs)
        return labels
