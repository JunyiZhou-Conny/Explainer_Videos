"""S02 · Three jobs of the code (V-J3 · ThreeRooms).

1. Sepia flash of season 1's "two halves" (20 sources, 232 passages, Nova 2), RED "then" stamp; the two halves
   become two room frames and a third slides in under them.
2. GREEN room: data (+ ingest) → extract → chunk → validate → kb-sync joined by arrows through S3 prefixes; clock
   "when someone types just run" (+ PURPLE INFERRED "last snapshot committed 10-19"); justfile:37-46; door 15 %.
3. BLUE room: web → voice → retrieve (production), the YELLOW token loops; clock (1 s target, ~1.2 s lookup);
   docker-compose.yml:1-3; door 28 %.
4. GREY-BLUE room: evaluation, reranker, then a piece breaks off retrieve (1,422) and off chunk (555) and flies
   down; clock "before a change goes live"; dashed decision arrows rise into the other rooms; door 52 %.
5. GREY shelf (docs 982, root 26 · 5 %); the doors glow; tags. PONDER (reranker: which room?).
6. Answer: a model glyph leaves the reranker tile and sits dashed inside retrieve; the switch card; see E7.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BUILD_C, CHUNK_EXPERIMENT, FOLDERS, GUESS_C, JOB_PCT, JOB_TOTALS, LIVE_C, MEASURE_C,
                    MEASURE_LIGHT_C, NARRATION, OTHER_C, QUERY_C, RETRIEVE, SEPIA_C, STALE_C, chip, evidence_tag, fmt,
                    mono, pause_and_ponder, sans, see_chips, serif, stamp, text_panel, token)

SAY = NARRATION["S02"]

# room bands (y0, y1) and the tile row inside each
BANDS = {"build": (1.55, 3.45), "live": (-0.55, 1.35), "measure": (-2.95, -0.7)}
TILE_Y = {"build": (1.65, 3.05), "live": (-0.45, 1.05), "measure": (-2.85, -1.3)}
X0, X1 = -6.55, 6.55          # band frame
TX0 = -3.95                    # tiles start (left column holds the room name and clock)
DOOR_X = 5.85                  # door column centre


def band_frame(key: str, color: str, op: float = 0.06) -> RoundedRectangle:
    y0, y1 = BANDS[key]
    return RoundedRectangle(width=X1 - X0, height=y1 - y0, corner_radius=0.14, stroke_color=color,
                            stroke_width=2.5).set_fill(color, op).move_to([(X0 + X1) / 2, (y0 + y1) / 2, 0])


def tile(name: str, number: str, what: list[str], color: str, x0: float, x1: float, key: str,
         fill: float = 0.35) -> VGroup:
    y0, y1 = TILE_Y[key]
    box = RoundedRectangle(width=x1 - x0, height=y1 - y0, corner_radius=0.08, stroke_color=color,
                           stroke_width=2).set_fill(color, fill).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    head = VGroup(mono(name, 22, S.WHITE), mono(number, 20, S.GREY)).arrange(RIGHT, buff=0.15,
                                                                            aligned_edge=DOWN)
    if head.width > x1 - x0 - 0.12:
        head.arrange(DOWN, buff=0.05)
    body = VGroup(*[serif(t, 20, S.WHITE) for t in what]).arrange(DOWN, buff=0.04)
    inner = VGroup(head, body).arrange(DOWN, buff=0.1)
    if inner.width > box.width - 0.12:
        inner.scale_to_fit_width(box.width - 0.12)
    if inner.height > box.height - 0.1:
        inner.scale_to_fit_height(box.height - 0.1)
    inner.move_to(box)
    g = VGroup(box, inner)
    g.box, g.inner = box, inner
    return g


def room_head(name_lines: list[str], clock_lines: list[str], color: str, key: str) -> VGroup:
    nm = VGroup(*[sans(t, 22, color, weight="BOLD") for t in name_lines]).arrange(DOWN, buff=0.04,
                                                                                    aligned_edge=LEFT)
    clk = VGroup(*[serif(t, 20, S.GREY) for t in clock_lines]).arrange(DOWN, buff=0.03, aligned_edge=LEFT)
    g = VGroup(nm, clk).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    y0, y1 = BANDS[key]
    g.move_to([0, y1 - 0.12 - g.height / 2, 0]).align_to([X0 + 0.15, 0, 0], LEFT)
    g.name, g.clock = nm, clk
    return g


def door(total: int, pct: int, color: str, key: str) -> VGroup:
    """The room's total, as a pill at the bottom of the left column."""
    p = mono(f"{pct} %", 26, color)
    n = mono(fmt(total), 20, S.GREY)
    inner = VGroup(p, n).arrange(RIGHT, buff=0.15, aligned_edge=DOWN)
    bg = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.22, corner_radius=0.1, stroke_color=color,
                          stroke_width=2.5).set_fill(S.BG, 0.9)
    y0, y1 = BANDS[key]
    bg.move_to([0, y0 + 0.1 + bg.height / 2, 0]).align_to([X0 + 0.15, 0, 0], LEFT)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.bg = bg
    return g


def model_glyph(color: str = MEASURE_C) -> VGroup:
    """A tiny network: three dots, two dots, one dot, joined."""
    cols = [[-0.25 + 0.0, y] for y in (-0.18, 0.0, 0.18)], [[0.0, y] for y in (-0.09, 0.09)], [[0.25, 0.0]]
    dots = [[Dot([x, y, 0], radius=0.045, color=color) for x, y in c] for c in cols]
    lines = VGroup(*[Line(a.get_center(), b.get_center(), stroke_width=1.5, color=color)
                     for i in range(2) for a in dots[i] for b in dots[i + 1]])
    frame = RoundedRectangle(width=0.8, height=0.6, corner_radius=0.08, stroke_color=color, stroke_width=2)
    return VGroup(frame, lines, *[d for c in dots for d in c])


def dashed_arrow(points, color: str, stroke: float = 3) -> VGroup:
    pts = [np.array(p, dtype=float) for p in points]
    path = VGroup()
    for a, b in zip(pts[:-2], pts[1:-1]):
        path.add(DashedLine(a, b, color=color, stroke_width=stroke, dash_length=0.1))
    last = Arrow(pts[-2], pts[-1], buff=0, color=color, stroke_width=stroke, tip_length=0.16,
                 max_tip_length_to_length_ratio=0.5)
    path.add(DashedLine(pts[-2], pts[-1] - (pts[-1] - pts[-2]) / np.linalg.norm(pts[-1] - pts[-2]) * 0.14,
                        color=color, stroke_width=stroke, dash_length=0.1), last.tip)
    return path


class ThreeRooms(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- season 1 "two halves", then a third
        with self.voiceover(SAY[0]) as vo:
            halves = VGroup()
            for t, sub in [("build the library", "20 sources · 232 passages"), ("answer a caller", "Nova 2")]:
                inner = VGroup(serif(t, 32, SEPIA_C), mono(sub, 22, SEPIA_C)).arrange(DOWN, buff=0.15)
                fr = RoundedRectangle(width=5.0, height=1.9, corner_radius=0.15, stroke_color=SEPIA_C,
                                      stroke_width=3).set_fill(SEPIA_C, 0.08)
                inner.move_to(fr)
                halves.add(VGroup(fr, inner))
            halves.arrange(RIGHT, buff=0.6).move_to(UP * 0.3)
            s1 = sans("SEASON 1 · TWO HALVES", 22, SEPIA_C).next_to(halves, UP, buff=0.3)
            then = stamp("then", STALE_C, size=26).next_to(halves, DOWN, buff=0.35).shift(RIGHT * 3.6)
            self.play(FadeIn(halves), FadeIn(s1), run_time=1.0)
            self.play(FadeIn(then, scale=1.4), run_time=0.5)
            vo.wait_until("That was true")
            f_build = band_frame("build", SEPIA_C, 0.04)
            f_live = band_frame("live", SEPIA_C, 0.04)
            self.play(FadeOut(s1), FadeOut(then), Transform(halves[0][0], f_build), Transform(halves[1][0], f_live),
                      halves[0][1].animate.move_to(f_build), halves[1][1].animate.move_to(f_live), run_time=1.2)
            vo.wait_until("Today the code")
            f_meas = band_frame("measure", MEASURE_C, 0.06)
            q3 = serif("a third room", 30, MEASURE_C).move_to(f_meas)
            VGroup(f_meas, q3).shift(DOWN * 3)
            self.play(VGroup(f_meas, q3).animate.shift(UP * 3), run_time=1.0)
            self.wait(vo.remaining(minimum=0.2))

        # 2 ---------------------------------------------------------------- build the library (GREEN)
        with self.voiceover(SAY[1]) as vo:
            fb = band_frame("build", BUILD_C)
            fl = band_frame("live", S.GREY_DARK, 0.0)
            fm = band_frame("measure", S.GREY_DARK, 0.0)
            self.play(FadeOut(halves[0][1]), FadeOut(halves[1][1]), FadeOut(q3),
                      ReplacementTransform(halves[0][0], fb), ReplacementTransform(halves[1][0], fl),
                      ReplacementTransform(f_meas, fm), run_time=0.8)
            hb = room_head(["BUILD THE", "LIBRARY"], ["clock: someone", "types just run"], BUILD_C, "build")
            self.play(FadeIn(hb.name), run_time=0.5)
            specs = [("data", 776, ["+ ingest:", "find the 25", "sources"]), ("extract", 681, ["PDF/HTML →", "Markdown"]),
                     ("chunk", 1414, ["Markdown →", "passages"]), ("validate", 472, ["check, warn,", "edit nothing"]),
                     ("kb-sync", 330, ["build the", "search index"])]
            gap = 0.42
            w = (6.45 - TX0 - 4 * gap) / 5
            btiles = []
            for i, (n, k, what) in enumerate(specs):
                x0 = TX0 + i * (w + gap)
                btiles.append(tile(n, fmt(k), what, BUILD_C, x0, x0 + w, "build"))
            ay = TILE_Y["build"][1] - 0.38
            prefixes = ["raw/", "text/", "chunks/", "chunks/"]
            arrows, plabs = VGroup(), VGroup()
            for i in range(4):
                a = Arrow([btiles[i].box.get_right()[0], ay, 0], [btiles[i + 1].box.get_left()[0], ay, 0], buff=0.03,
                          color=BUILD_C, stroke_width=3, tip_length=0.14, max_tip_length_to_length_ratio=0.4)
                arrows.add(a)
                lab = mono(prefixes[i], 20, BUILD_C).move_to([a.get_center()[0], 3.27, 0])
                plabs.add(lab)
            anchors = ["Data, with", "Extract turns", "Chunk cuts", "Validate checks", "And K B sync"]
            for i, anc in enumerate(anchors):
                vo.wait_until(anc)
                anims = [FadeIn(btiles[i], shift=DOWN * 0.2)]
                if i > 0:
                    anims += [GrowArrow(arrows[i - 1]), FadeIn(plabs[i - 1])]
                self.play(*anims, run_time=0.7)
            vo.wait_until("This room has")
            self.play(FadeIn(hb.clock, shift=UP * 0.1), run_time=0.6)
            just = text_panel(["# justfile:37-46",
                               "run:",
                               "  # One step at a time, stopping at the first failure",
                               "  docker compose --profile pipeline run --rm --no-deps data",
                               "  docker compose --profile pipeline run --rm --no-deps ingest",
                               "  docker compose --profile pipeline run --rm --no-deps extract",
                               "  docker compose --profile pipeline run --rm --no-deps chunk",
                               "  docker compose --profile pipeline run --rm --no-deps validate",
                               "  docker compose --profile pipeline run --rm --no-deps kb-sync"],
                              size=20, colors={0: S.GREY, 2: QUERY_C}, width=10.6).move_to([0.6, -0.9, 0])
            snap = VGroup(evidence_tag("inferred", size=20), serif("last snapshot committed 10-19", 22, GUESS_C)
                          ).arrange(RIGHT, buff=0.15).next_to(just, DOWN, buff=0.2).align_to(just, LEFT)
            self.play(FadeIn(just, shift=UP * 0.2), run_time=0.8)
            self.play(LaggedStart(*[Indicate(r, color=BUILD_C, scale_factor=1.02) for r in just.rows[3:]],
                                  lag_ratio=0.3), FadeIn(snap), run_time=2.4)
            vo.wait_until("About three thousand")
            dbuild = door(JOB_TOTALS["build"], JOB_PCT["build"], BUILD_C, "build")
            self.play(FadeOut(just), FadeOut(snap), run_time=0.5)
            # the tiles slide left a little so the door column is free
            self.play(FadeIn(dbuild, scale=1.2), run_time=vo.remaining(minimum=0.6))

        # 3 ---------------------------------------------------------------- answer a caller (BLUE)
        with self.voiceover(SAY[2]) as vo:
            self.play(fl.animate.set_stroke(LIVE_C).set_fill(LIVE_C, 0.06), run_time=0.5)
            hl = room_head(["ANSWER A", "CALLER"], ["clock: while", "someone waits"], LIVE_C, "live")
            self.play(FadeIn(hl.name), run_time=0.4)
            gap = 0.5
            w = (6.45 - TX0 - 2 * gap) / 3
            lspecs = [("web", fmt(835), ["the page and", "the bridge"]),
                      ("voice", fmt(3403), ["the agent: prompt,", "tools, intake,", "providers"]),
                      ("retrieve", f"{fmt(RETRIEVE['production'])} of {fmt(3155)}", ["the librarian's",
                                                                                      "front desk"])]
            ltiles = [tile(n, k, what, LIVE_C, TX0 + i * (w + gap), TX0 + i * (w + gap) + w, "live")
                      for i, (n, k, what) in enumerate(lspecs)]
            ay = (TILE_Y["live"][0] + TILE_Y["live"][1]) / 2
            larrows = VGroup(*[Arrow(ltiles[i].box.get_right(), ltiles[i + 1].box.get_left(), buff=0.04, color=LIVE_C,
                                     stroke_width=3, tip_length=0.14, max_tip_length_to_length_ratio=0.4)
                               for i in range(2)])
            vo.wait_until("the web page")
            self.play(FadeIn(ltiles[0], shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("the voice agent")
            self.play(GrowArrow(larrows[0]), FadeIn(ltiles[1], shift=DOWN * 0.2), run_time=0.7)
            vo.wait_until("and retrieve's")
            self.play(GrowArrow(larrows[1]), FadeIn(ltiles[2], shift=DOWN * 0.2), run_time=0.7)
            # the YELLOW token loops web → voice → retrieve → back
            tok = token(radius=0.11)
            loop = VMobject().set_points_as_corners([ltiles[0].box.get_bottom() + UP * 0.12,
                                                     ltiles[2].box.get_bottom() + UP * 0.12,
                                                     ltiles[2].box.get_bottom() + UP * 0.12 + LEFT * 0.01])
            tok.move_to(loop.get_start())
            self.play(FadeIn(tok), run_time=0.2)
            self.play(MoveAlongPath(tok, loop), run_time=1.6, rate_func=linear)
            vo.wait_until("Its clock")
            self.play(FadeIn(hl.clock), FadeOut(tok), run_time=0.6)
            vo.wait_until("The code's own")
            budget = text_panel(["# retrieval.py:78-79",
                                 "target: 1 s per turn",
                                 "one lookup already ~1.2 s"], size=22, colors={0: S.GREY, 2: QUERY_C})
            budget.move_to([0, -1.75, 0]).align_to([-6.3, 0, 0], LEFT)
            self.play(FadeIn(budget, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("This is the room")
            comp = text_panel(["# docker-compose.yml:1-3",
                               "# The app is the default:",
                               "# docker compose up (or just up)",
                               "# starts retrieve + web,",
                               "# and nothing else."], size=20, colors={0: S.GREY})
            comp.move_to([0, -1.75, 0]).align_to([6.3, 0, 0], RIGHT)
            self.play(FadeIn(comp, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("About six thousand")
            dlive = door(JOB_TOTALS["live"], JOB_PCT["live"], LIVE_C, "live")
            self.play(FadeOut(budget), FadeOut(comp), FadeIn(dlive, scale=1.2), run_time=vo.remaining(minimum=0.6))

        # 4 ---------------------------------------------------------------- measure and improve (GREY-BLUE)
        with self.voiceover(SAY[3]) as vo:
            self.play(fm.animate.set_stroke(MEASURE_C).set_fill(MEASURE_C, 0.06), run_time=0.5)
            hm = room_head(["MEASURE AND", "IMPROVE"], ["clock: before a", "change goes live"], MEASURE_C, "measure")
            self.play(FadeIn(hm.name), run_time=0.4)
            xs = [(-3.95, -0.8), (-0.6, 2.1), (2.3, 4.4), (4.6, 6.45)]
            mt = [tile("evaluation/", fmt(5912), ["50 caller-style", "questions, benchmarks,", "reranker data"],
                       MEASURE_C, *xs[0], "measure"),
                  tile("reranker", fmt(3168), ["trains a model", "that re-orders", "passages"], MEASURE_C,
                       *xs[1], "measure"),
                  tile("retrieve", f"{fmt(RETRIEVE['experiments'])} + {RETRIEVE['evaluation']}",
                       ["experiments,", "evaluation"], MEASURE_LIGHT_C, *xs[2], "measure"),
                  tile("chunk", str(CHUNK_EXPERIMENT), ["experiment"], MEASURE_LIGHT_C, *xs[3], "measure")]
            vo.wait_until("Evaluation holds")
            big = sans("biggest file: retrieval_eval.py, 1,841 lines", 20, S.GREY).move_to([0, -1.02, 0])
            big.align_to([TX0 + 0.1, 0, 0], LEFT)
            self.play(FadeIn(mt[0], shift=DOWN * 0.2), FadeIn(big), run_time=0.7)
            vo.wait_until("The reranker folder")
            self.play(FadeIn(mt[1], shift=DOWN * 0.2), run_time=0.7)
            vo.wait_until("And retrieve and chunk")
            # a piece breaks off the retrieve tile in the live room and the chunk tile in the build room
            for src, dst in ((ltiles[2], mt[2]), (btiles[2], mt[3])):
                piece = dst.copy().scale_to_fit_height(src.box.height * 0.6).move_to(src.box.get_bottom() + UP * 0.35)
                self.play(FadeIn(piece, scale=0.6), src.box.animate.set_fill(opacity=0.2), run_time=0.4)
                self.play(ReplacementTransform(piece, dst), run_time=0.9)
                self.play(src.box.animate.set_fill(opacity=0.35), run_time=0.2)
            vo.wait_until("None of this")
            self.play(FadeIn(hm.clock), run_time=0.6)
            vo.wait_until("Look at the arrows")
            lab_y = -1.02
            # labels packed left to right in the strip above the measure tiles; dashed arrows rise from them
            dec = [("chunker 6", "chunk"), ("Nova 2.5", "voice"), ("baseline, not feedback", "retrieve"),
                   ("trained reranker (M3)", "retrieve2")]
            dlabels, darrows = VGroup(), VGroup()
            x = TX0 + 0.05
            ylive = TILE_Y["live"][0]
            web_r, voice_l = ltiles[0].box.get_right()[0], ltiles[1].box.get_left()[0]
            ret = ltiles[2].box
            for text_, target in dec:
                lab = chip(text_, MEASURE_C, size=20, mono_font=False, fill=0.9)
                lab.move_to([x + lab.width / 2, lab_y, 0])
                lab.bg.set_fill(S.BG, 0.95)
                x += lab.width + 0.25
                top = lab.get_top() + UP * 0.02
                if target == "chunk":
                    gx = (web_r + voice_l) / 2
                    cx = btiles[2].box.get_center()[0]
                    pts = [top, [top[0], -0.62, 0], [gx, -0.62, 0], [gx, 1.45, 0], [cx, 1.45, 0],
                           [cx, TILE_Y["build"][0], 0]]
                elif target == "voice":
                    pts = [top, [voice_l + 0.9, ylive, 0]]
                elif target == "retrieve":
                    pts = [top, [ret.get_left()[0] + 0.6, ylive, 0]]
                else:
                    pts = [top, [max(top[0], ret.get_center()[0]), ylive, 0]]
                darrows.add(dashed_arrow(pts, QUERY_C))
                dlabels.add(lab)
            self.play(FadeOut(big), LaggedStart(*[FadeIn(lb) for lb in dlabels], lag_ratio=0.2), run_time=0.8)
            for i, anc in [(0, "chunker six"), (2, "baseline search"), (1, "Nova two point five"),
                           (3, "a trained reranker")]:
                vo.wait_until(anc)
                self.play(Create(darrows[i]), Indicate(dlabels[i], color=QUERY_C, scale_factor=1.1), run_time=0.7)
            vo.wait_until("About eleven thousand")
            dmeas = door(JOB_TOTALS["measure"], JOB_PCT["measure"], MEASURE_C, "measure")
            self.play(FadeIn(dmeas, scale=1.2), run_time=vo.remaining(minimum=0.6))

        # 5 ---------------------------------------------------------------- the shelf; doors glow; ponder
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(darrows), FadeOut(dlabels), run_time=0.5)
            shelf = VGroup(Rectangle(width=4.8, height=0.42, stroke_color=OTHER_C, stroke_width=2).set_fill(OTHER_C, 0.15),
                           )
            shelf_t = sans("docs page 982 · root config 26 · 5 %", 20, S.WHITE).move_to(shelf)
            shelf_g = VGroup(shelf, shelf_t).move_to([-2.4, -3.28, 0])
            self.play(FadeIn(shelf_g, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("Half the code")
            tags = VGroup(evidence_tag("measured", "sums", size=20), evidence_tag("inferred", "which room", size=20)
                          ).arrange(RIGHT, buff=0.3).move_to([3.4, -3.28, 0])
            self.play(*[Indicate(d, scale_factor=1.15) for d in (dbuild, dlive)],
                      Indicate(dmeas, color=QUERY_C, scale_factor=1.25), FadeIn(tags), run_time=1.4)
            vo.wait_until("That is normal")
            self.play(Indicate(VGroup(*ltiles), color=LIVE_C, scale_factor=1.03), run_time=1.0)
            self.play(Indicate(VGroup(*btiles), color=BUILD_C, scale_factor=1.03),
                      Indicate(VGroup(*mt), color=MEASURE_C, scale_factor=1.03), run_time=vo.remaining(minimum=1.0))
        card = pause_and_ponder(self, "src/reranker trains a model.\nWhich room does it go in,\n"
                                      "and which room does its model go in?", seconds=8)

        # 6 ---------------------------------------------------------------- the code and its model
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(card), run_time=0.5)
            self.play(Indicate(mt[1], color=MEASURE_C, scale_factor=1.06), run_time=0.8)
            vo.wait_until("But the model")
            mg = model_glyph(MEASURE_C).move_to(mt[1].box.get_top() + DOWN * 0.3 + RIGHT * 0.7)
            self.play(FadeIn(mg, scale=0.5), run_time=0.4)
            dest = ltiles[2].box.get_corner(UR) + DOWN * 0.26 + LEFT * 0.34
            self.play(mg.animate.scale(0.7).move_to(dest), run_time=1.4, rate_func=smooth)
            mg_d = VGroup(DashedVMobject(mg[0].copy().set_stroke(LIVE_C), num_dashes=16), mg[1:].copy().set_color(LIVE_C))
            self.play(ReplacementTransform(mg, mg_d), run_time=0.5)
            vo.wait_until("when the rerank switch")
            sw = text_panel(["only when CAREONEX_RETRIEVE_RERANK=cross_encoder",
                             "(M3 cloud, just serve-cross-encoder)"], size=20, colors={1: S.GREY},
                            border=LIVE_C).move_to([0.3, 2.5, 0])
            cover = Rectangle(width=6.45 - TX0 + 0.1, height=TILE_Y["build"][1] - TILE_Y["build"][0] + 0.1,
                              stroke_width=0).set_fill(S.BG, 0.85).move_to([(TX0 + 6.45) / 2, sum(TILE_Y["build"]) / 2, 0])
            sw.move_to(cover)
            self.play(FadeIn(cover), FadeIn(sw, shift=DOWN * 0.1), run_time=0.7)
            vo.wait_until("The code and its model")
            see = see_chips("E7", size=20).move_to([5.4, -3.28, 0])
            self.play(FadeOut(tags), FadeIn(see), Indicate(mg_d, color=QUERY_C, scale_factor=1.3), run_time=1.0)
            self.wait(vo.remaining(minimum=0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
