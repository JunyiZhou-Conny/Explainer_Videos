"""S06 · 21,154 lines at a glance (V-O: CodeTreemap).

A fixed rectangle cut into folder cells. Each cell's area is the folder's code + test lines; inside it the code tile
(top, area ∝ code lines) and the hatched test strip (bottom, area ∝ test lines) sit side by side, so both areas
stay true. Columns are the three jobs: measure and improve | live call | build the library (+ the small GREY
tiles and the tests/ folder, which holds only tests). Numbers MEASURED at b75a300 with the BRIEF's rule.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, CODE_TOTAL, DATA_C, GUESS_C, JOB_C, KB_SYNC_TESTS, LIVE_PATH, MEASURE_C,
                    NARRATION, QUERY_C, RETRIEVE_SPLIT, TEST_TOTAL, TESTS_DIR, evidence_tag, mono, ribbon, sans,
                    see_chips, serif)

SAY = NARRATION["S06"]

# folder -> (code, tests, job); tests MEASURED at b75a300 (sum 12,331; the BRIEF's rule)
DATA = {
    "evaluation": (5912, 2229, "measure"), "reranker": (3168, 1795, "measure"),
    "voice": (3403, 2582, "live"), "retrieve": (3155, 2875, "live"), "web": (835, 366, "live"),
    "chunk": (1414, 521, "build"), "extract": (681, 479, "build"), "kb-sync": (330, 618, "build"),
    "data": (776, 171, "build"), "validate": (472, 117, "build"),
    "docs": (982, 0, "other"), "tests/": (0, 578, "tests"), "root": (26, 0, "other"),
}
assert sum(c for c, _, _ in DATA.values()) == CODE_TOTAL
assert sum(t for _, t, _ in DATA.values()) == TEST_TOTAL
COLUMNS = [["evaluation", "reranker"], ["voice", "retrieve", "web"],
           ["chunk", "extract", "kb-sync", "data", "validate", "docs", "tests/", "root"]]
TX0, TX1, TY0, TY1 = -6.4, 2.4, -2.85, 2.7      # the treemap rectangle
PX = 2.75                                       # right panel starts here


def fmt(n: int) -> str:
    return f"{n:,}"


def hatch(x0, y0, x1, y1, color, spacing=0.11, stroke=1.6) -> VGroup:
    """Diagonal hatching lines (slope 1) clipped to the box [x0,x1]x[y0,y1]."""
    g = VGroup()
    c = (x0 - y1)
    while c < x1 - y0:
        pts = []
        for x in (x0, x1):                      # y = x - c
            y = x - c
            if y0 - 1e-9 <= y <= y1 + 1e-9:
                pts.append((x, y))
        for y in (y0, y1):                      # x = y + c
            x = y + c
            if x0 - 1e-9 <= x <= x1 + 1e-9:
                pts.append((x, y))
        pts = sorted(set((round(px, 6), round(py, 6)) for px, py in pts))
        if len(pts) >= 2:
            (ax, ay), (bx, by) = pts[0], pts[-1]
            if abs(ax - bx) + abs(ay - by) > 1e-3:
                g.add(Line([ax, ay, 0], [bx, by, 0], color=color, stroke_width=stroke))
        c += spacing
    return g


def layout():
    """cells[name] = dict(code=Rectangle | None, strip=(x0,y0,x1,y1) | None, cell=(x0,y0,x1,y1))."""
    total = sum(c + t for c, t, _ in DATA.values())
    W, H = TX1 - TX0, TY1 - TY0
    cells = {}
    x = TX0
    for col in COLUMNS:
        cw = W * sum(DATA[n][0] + DATA[n][1] for n in col) / total
        colw = sum(DATA[n][0] + DATA[n][1] for n in col)
        y = TY1
        for n in col:
            code, test, _ = DATA[n]
            h = H * (code + test) / colw
            ch = h * code / (code + test)
            cells[n] = {"cell": (x, y - h, x + cw, y),
                        "code": (x, y - ch, x + cw, y) if code else None,
                        "strip": (x, y - h, x + cw, y - ch) if test else None}
            y -= h
        x += cw
    return cells


def box(r, color, op=0.0, stroke=S.GREY_DARK, sw=1.5) -> Rectangle:
    x0, y0, x1, y1 = r
    return Rectangle(width=x1 - x0, height=max(y1 - y0, 0.01), stroke_color=stroke, stroke_width=sw
                     ).set_fill(color, op).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])


class CodeTreemap(VoiceScene):
    def construct(self):
        cells = layout()
        tiles, labels, strips = {}, {}, {}
        for n, c in cells.items():
            if c["code"]:
                tiles[n] = box(c["code"], S.GREY_DARK, 0.35, S.BG, 2.5)
                x0, y0, x1, y1 = c["code"]
                if y1 - y0 >= 0.25 and n != "root":
                    name = sans(n, 20, S.WHITE)
                    num = mono(fmt(DATA[n][0]), 20, S.WHITE)
                    if y1 - y0 >= 0.62:
                        lab = VGroup(name, num).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
                    else:
                        lab = VGroup(name, num).arrange(RIGHT, buff=0.15)
                    lab.move_to([x0 + 0.1 + lab.width / 2, y1 - 0.08 - lab.height / 2, 0])
                    labels[n] = lab
            if c["strip"]:
                x0, y0, x1, y1 = c["strip"]
                frame = box(c["strip"], S.GREY_DARKER, 0.6, S.BG, 2.5)
                strips[n] = VGroup(frame, hatch(x0 + 0.02, y0 + 0.02, x1 - 0.02, y1 - 0.02, S.GREY, stroke=1.2))
        # root (26 lines) is a sliver: label it outside with a leader line
        rx0, ry0, rx1, ry1 = cells["root"]["code"]
        root_lab = VGroup(sans("root", 20, S.WHITE), mono("26", 20, S.WHITE)).arrange(RIGHT, buff=0.12)
        root_lab.move_to([PX + 0.2 + root_lab.width / 2, TY0 - 0.05, 0])
        root_lead = Line([rx1, (ry0 + ry1) / 2, 0], root_lab.get_left() + LEFT * 0.08, color=S.GREY, stroke_width=1.5)
        labels["root"] = VGroup(root_lead, root_lab)
        frame = Rectangle(width=TX1 - TX0, height=TY1 - TY0, stroke_color=S.GREY, stroke_width=2.5).move_to(
            [(TX0 + TX1) / 2, (TY0 + TY1) / 2, 0])

        # ============================================================== 0: tiles fall into place, 21,154
        with self.voiceover(SAY[0]) as vo:
            ttl = serif("All our code, one rectangle", 30, S.WHITE).move_to([(TX0 + TX1) / 2, 3.2, 0])
            self.play(Create(frame), FadeIn(ttl), run_time=0.9)
            vo.wait_until("Count every")
            rule = serif("code = .py .js .mjs .html .css in git ls-files;   tests = test/, tests/, test_*.py, conftest.py"
                         " (set aside)", 20, S.GREY).move_to([0, -3.3, 0])
            meas = evidence_tag("measured").move_to([PX + 0.2, 3.2, 0], aligned_edge=LEFT)
            self.play(FadeIn(rule), FadeIn(meas), run_time=0.7)
            order = sorted(tiles, key=lambda n: -DATA[n][0])
            tracker = ValueTracker(0)
            count = always_redraw(lambda: mono(fmt(int(round(tracker.get_value()))), 44, S.WHITE).move_to(
                [PX + 0.2, 2.35, 0], aligned_edge=LEFT))
            count_l = serif("lines of code", 24, S.GREY).move_to([PX + 0.2, 1.8, 0], aligned_edge=LEFT)
            self.add(count)
            self.play(FadeIn(count_l), run_time=0.3)
            vo.wait_until("twenty-one thousand")
            anims = []
            for n in order:
                t = tiles[n]
                anims.append(AnimationGroup(FadeIn(t, shift=DOWN * 0.6), *([FadeIn(labels[n])] if n in labels else [])))
            self.play(LaggedStart(*anims, lag_ratio=0.18), tracker.animate.set_value(CODE_TOTAL),
                      run_time=max(2.5, vo.until("Each tile") - 0.1))
            self.play(FadeIn(labels["root"]), run_time=0.4)
            vo.wait_until("Each tile")
            self.play(Indicate(tiles["evaluation"], color=S.WHITE, scale_factor=1.0), Indicate(labels["evaluation"]),
                      run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 1: colour by job
        with self.voiceover(SAY[1]) as vo:
            legend = VGroup()
            for key, txt in [("live", "live call"), ("build", "build the library"), ("measure", "measure and improve"),
                             ("other", "a saved page, config")]:
                sq = Square(0.28, stroke_width=0).set_fill(JOB_C[key], 0.85)
                legend.add(VGroup(sq, sans(txt, 20, S.WHITE)).arrange(RIGHT, buff=0.18))
            legend.arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to([PX + 0.2, 0.75, 0], aligned_edge=LEFT)

            def paint(names, key, op=0.55):
                return [tiles[n].animate.set_fill(JOB_C[key], op) for n in names]
            vo.wait_until("Blue tiles")
            # retrieve: production / experiments / evaluation slices (the last two dimmed)
            x0, y0, x1, y1 = cells["retrieve"]["code"]
            w = x1 - x0
            cuts = [x0, x0 + w * RETRIEVE_SPLIT[0], x0 + w * (RETRIEVE_SPLIT[0] + RETRIEVE_SPLIT[1]), x1]
            slices = VGroup(*[box((cuts[i], y0, cuts[i + 1], y1), CODE_C, op, S.BG, 2) for i, op in
                              enumerate([0.55, 0.2, 0.2])])
            self.play(*paint(["web", "voice"], "live"), FadeIn(legend[0]), run_time=0.8)
            self.play(FadeIn(slices), FadeOut(tiles["retrieve"]), run_time=0.6)
            tiles["retrieve"] = slices
            split = serif("retrieve: 55 % production · 27 % experiments · 18 % evaluation", 20, S.GREY)
            split.move_to([0, -3.3, 0])
            self.play(FadeOut(rule), FadeIn(split), run_time=0.5)
            vo.wait_until("Green tiles")
            self.play(*paint(["chunk", "extract", "kb-sync", "data", "validate"], "build"), FadeIn(legend[1]),
                      run_time=0.8)
            vo.wait_until("Grey blue tiles")
            self.play(*paint(["evaluation", "reranker"], "measure"), FadeIn(legend[2]), run_time=0.8)
            vo.wait_until("evaluation, the biggest")
            self.play(Indicate(labels["evaluation"], color=MEASURE_C), run_time=0.8)
            vo.wait_until("Two small grey")
            page = serif("docs: one saved web page", 20, S.GREY).move_to([PX + 0.2, -1.95, 0], aligned_edge=LEFT)
            self.play(*paint(["docs", "root"], "other", 0.4), FadeIn(legend[3]), FadeIn(page),
                      Indicate(labels["docs"], color=S.WHITE), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 2: one question through the code
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(page), FadeOut(split), run_time=0.4)
            dimmable = [tiles[n] for n in tiles if DATA[n][2] != "live"]
            self.play(*[t.animate.set_opacity(0.25) for t in dimmable],
                      *[labels[n].animate.set_opacity(0.35) for n in labels if DATA.get(n, (0, 0, "other"))[2] != "live"],
                      run_time=0.7)
            wc = tiles["web"].get_center()
            vc = tiles["voice"].get_center()
            prod = slices[0].get_center()
            nova = VGroup(RoundedRectangle(width=1.5, height=0.55, corner_radius=0.1, stroke_color=AWS_C,
                                           stroke_width=2.2).set_fill(AWS_C, 0.15), mono("Nova", 20, AWS_C))
            nova[1].move_to(nova[0])
            nova.move_to([1.6, 3.2, 0])
            q = Dot(radius=0.12, color=QUERY_C).set_z_index(5).move_to(wc + LEFT * 1.0)
            step = mono("src/web/static/app.js", 20, QUERY_C).move_to([0, -3.3, 0])
            vo.wait_until("from the page")
            self.play(FadeIn(q, scale=0.4), FadeIn(step), run_time=0.4)
            path = [("over the WebSocket", wc + RIGHT * 0.8, "/ws/voice in src/web/server.py"),
                    ("through the voice agent", vc, "src/voice"),
                    ("out to Nova", nova.get_bottom() + DOWN * 0.1, "out to Nova (Amazon's code) …"),
                    ("then into retrieve", vc + DOWN * 0.6, "src/voice/careonex_voice/knowledge/retrieval.py"),
                    (None, prod, "src/retrieve: the production part")]
            trail = VGroup()
            for anchor, pt, label in path:
                if anchor:
                    vo.wait_until(anchor)
                if label.startswith("out to Nova"):
                    self.play(FadeIn(nova), run_time=0.3)
                seg = Line(q.get_center(), pt, color=QUERY_C, stroke_width=3, stroke_opacity=0.6)
                trail.add(seg)
                new_step = mono(label, 20, QUERY_C).move_to([0, -3.3, 0])
                self.play(q.animate.move_to(pt), Create(seg), FadeOut(step), FadeIn(new_step), run_time=0.8)
                step = new_step
                if label.startswith("out to Nova"):
                    back = Line(pt, vc + DOWN * 0.3, color=QUERY_C, stroke_width=3, stroke_opacity=0.6)
                    trail.add(back)
                    self.play(q.animate.move_to(vc + DOWN * 0.3), Create(back), run_time=0.6)
            for n in ("web", "voice"):
                tiles[n].set_z_index(1)
            self.play(Indicate(VGroup(tiles["web"], tiles["voice"], slices[0]), color=QUERY_C, scale_factor=1.0),
                      run_time=0.8)
            vo.wait_until("Add up those tiles")
            live = VGroup(mono("≈ 6,000 / 21,154", 26, QUERY_C), mono("≈ 28 %", 32, QUERY_C)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            live_sum = mono("835 + 3,403 + 1,733\n= 5,971 lines", 20, S.GREY)
            live_g = VGroup(live, live_sum).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            live_g.move_to([PX + 0.2, -1.15, 0], aligned_edge=LEFT)
            self.play(FadeOut(legend), FadeOut(nova), run_time=0.4)
            live_g.move_to([PX + 0.2, 0.55, 0], aligned_edge=LEFT)
            self.play(FadeIn(live_g, shift=UP * 0.15), run_time=0.8)
            vo.wait_until("That is an upper bound")
            inf = VGroup(evidence_tag("inferred"),
                         serif("an upper bound: not every\nvoice line runs on a call", 20, GUESS_C)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            inf.next_to(live_g, DOWN, buff=0.3).align_to(live_g, LEFT)
            self.play(FadeIn(inf), run_time=0.6)
            chips = see_chips("E3", "E4").next_to(inf, DOWN, buff=0.3).align_to(inf, LEFT)
            self.play(FadeIn(chips), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 3: the hatched test strips
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(live_g, inf, chips, step, trail, q)),
                      *[t.animate.set_opacity(1) for t in dimmable],
                      *[labels[n].animate.set_opacity(1) for n in labels], run_time=0.7)
            for n in ("evaluation", "reranker", "chunk", "extract", "kb-sync", "data", "validate"):
                tiles[n].set_fill(opacity=0.55)
            tiles["docs"].set_fill(opacity=0.4)
            tiles["root"].set_fill(opacity=0.4)
            slices[0].set_fill(opacity=0.55)
            slices[1].set_fill(opacity=0.2)
            slices[2].set_fill(opacity=0.2)
            vo.wait_until("the hatched strip")
            self.play(LaggedStart(*[FadeIn(s) for s in strips.values()], lag_ratio=0.05), run_time=1.2)
            tracker2 = ValueTracker(0)
            tcount = always_redraw(lambda: mono(fmt(int(round(tracker2.get_value()))), 44, S.WHITE).move_to(
                [PX + 0.2, 0.75, 0], aligned_edge=LEFT))
            tcount_l = serif("lines of tests", 24, S.GREY).move_to([PX + 0.2, 0.2, 0], aligned_edge=LEFT)
            vo.wait_until("There are twelve")
            self.add(tcount)
            self.play(tracker2.animate.set_value(TEST_TOTAL), FadeIn(tcount_l),
                      *[s[1].animate.set_color(S.WHITE) for s in strips.values()], run_time=1.6)
            vo.wait_until("more than half")
            half = serif("more than half as\nmuch as the code", 22, S.WHITE).move_to([PX + 0.2, -0.3, 0],
                                                                                   aligned_edge=LEFT)
            hl = SurroundingRectangle(strips["tests/"], color=QUERY_C, buff=0.03)
            tnote = VGroup(mono("tests/  578", 20, QUERY_C), serif("integration + system,\npart of the 12,331", 20,
                                                                    S.GREY)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            tnote.move_to([PX + 0.2, -1.2, 0], aligned_edge=LEFT)
            self.play(FadeIn(half), Create(hl), FadeIn(tnote), run_time=0.8)
            vo.wait_until("The small sync step")
            kb = VGroup(tiles["kb-sync"], strips["kb-sync"])
            khl = SurroundingRectangle(kb, color=DATA_C, buff=0.03)
            knote = VGroup(mono("kb-sync", 20, DATA_C), mono("618 test lines", 20, S.WHITE),
                           mono("330 code lines", 20, S.WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
            knote.move_to([PX + 0.2, -2.2, 0], aligned_edge=LEFT)
            self.play(FadeOut(hl), Create(khl), FadeIn(knote), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 4: most code never talks to a caller
        with self.voiceover(SAY[4]) as vo:
            tcount.clear_updaters()
            self.play(FadeOut(VGroup(tcount, tcount_l, half, tnote, khl, knote)), run_time=0.5)
            vo.wait_until("So most of our code")
            non_live = [tiles[n] for n in tiles if DATA[n][2] != "live"]
            self.play(*[Indicate(t, color=S.WHITE, scale_factor=1.0) for t in non_live], run_time=1.0)
            vo.wait_until("It builds the library")
            msg = VGroup(serif("most of the code never", 24, S.WHITE), serif("talks to a caller", 24, S.WHITE)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([PX + 0.2, 0.9, 0], aligned_edge=LEFT)
            self.play(FadeIn(msg), run_time=0.6)
            vo.wait_until("Whenever a later episode")
            pin = Dot(radius=0.1, color=QUERY_C).move_to(tiles["chunk"].get_center()).set_z_index(5)
            self.play(FadeIn(pin, scale=2), run_time=0.4)
            self.play(pin.animate.move_to(tiles["reranker"].get_center()), run_time=0.7)
            self.play(pin.animate.move_to(slices[0].get_center()), run_time=0.7)
            vo.wait_until("episode two walks")
            rb = ribbon(y=-1.75, x0=PX + 0.3, x1=6.4, flags=True, bands=False, size=22)
            rb.remove(rb.cursor)
            for m in list(rb.submobjects):
                if isinstance(m, Text):
                    rb.remove(m)
            teaser = VGroup(serif("When, why, by whom?", 24, S.WHITE), mono("→ E2", 24, QUERY_C)
                            ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([PX + 0.2, -0.2, 0], aligned_edge=LEFT)
            burst = mono("10-19", 20, QUERY_C).next_to(rb.flag["10-19"], UP, buff=0.08)
            self.play(FadeIn(teaser), Create(rb), FadeIn(burst), Indicate(rb.flag["10-19"], color=QUERY_C), run_time=1.0)
            chips = see_chips("E2", "E7", "E11").move_to([PX + 0.2, -2.4, 0], aligned_edge=LEFT)
            self.play(FadeIn(chips), FadeOut(pin), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        count.clear_updaters()
        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
        self.wait(0.3)
