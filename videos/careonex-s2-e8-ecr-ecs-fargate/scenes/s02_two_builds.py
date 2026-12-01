"""S02 · Two builds (V-H ImageConveyor, station 1).

1. Journey tracker (Part 1, `folder` lit); E7's hand-off (model folder -> layer); "two builds, stacked" ghost.
2. Bench A: src/retrieve/Dockerfile (ARG EXTRAS, two uv sync lines). `cross-encoder` drops in, the uv sync slab
   swells, torch / sentence-transformers / transformers pop out; CPU-only note; the tall crate rolls out.
3. Bench B: deploy/retrieve/Dockerfile. FROM hooks the crate; COPY's `.` is a spotlight that narrows from the
   whole repo onto the model folder; ENV switches the reranker on.
4. One thin slab (the laptop model, TEAL outline) lands on top; re-tag; 88 MB; born-on chip; SageMaker chip.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BUILD_CMDS, CLAUDE_C, CONNY_C, LAPTOP_MODEL_C, LAYER_C, NARRATION, PORT_C, QUESTION_C,
                    TRACK_P1, chip, evidence_tag, mono, sans, serif)

SAY = NARRATION["S02"]


# ------------------------------------------------------------------ helpers (this scene only)
def trk(active: int) -> VGroup:
    """Part 1 journey strip with serif labels at 20 pt (fits the width without shrinking)."""
    chips = []
    for i, name in enumerate(TRACK_P1):
        on, passed = i == active, i < active
        chips.append(chip(name, PORT_C if on else (S.GREY if passed else S.GREY_DARK), size=20, mono_font=False,
                          fill=0.35 if on else (0.18 if passed else 0.06)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.24)
    arrows = [Line(a.get_right() + RIGHT * 0.03, b.get_left() + LEFT * 0.03, color=S.GREY_DARK, stroke_width=2)
              for a, b in zip(chips, chips[1:])]
    g = VGroup(row, *arrows)
    g.to_edge(UP, buff=0.42)
    return g


def code_rows(lines: list[str], size: float = 20, colors: dict[int, str] | None = None,
              header: str | None = None) -> VGroup:
    """A dark panel of mono lines (indent kept). .rows[i], .bg, .header"""
    colors = colors or {}
    rows = VGroup(*[mono(ln.lstrip(" "), size, colors.get(i, S.WHITE)) for i, ln in enumerate(lines)])
    rows.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    indent(rows, lines, size)
    bg = RoundedRectangle(width=rows.width + 0.5, height=rows.height + 0.4, corner_radius=0.12,
                          stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    rows.move_to(bg)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    if header:
        h = sans(header, 20, S.GREY).next_to(bg, UP, buff=0.08).align_to(bg, LEFT)
        g.add(h)
        g.header = h
    return g


def indent(rows, lines, size):
    """Text drops leading spaces: shift each row right by its indent."""
    cw = mono("x" * 20, size).width / 20
    for r, ln in zip(rows, lines):
        r.shift(RIGHT * cw * (len(ln) - len(ln.lstrip(" "))))


def big_crate(l1: str, l2: str, width: float = 3.8, height: float = 1.9) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.06, stroke_color=LAYER_C,
                         stroke_width=3).set_fill(LAYER_C, 0.15)
    slats = VGroup(*[Line(r.get_left() + RIGHT * 0.12 + UP * dy, r.get_right() + LEFT * 0.12 + UP * dy,
                          color=LAYER_C, stroke_width=1, stroke_opacity=0.45) for dy in (-0.55, 0.55)])
    lab = VGroup(mono(l1, 22), mono(l2, 22, LAYER_C)).arrange(DOWN, buff=0.08).move_to(r)
    g = VGroup(r, slats, lab)
    g.frame, g.lab = r, lab
    return g


def folder_icon(label: str, color=LAYER_C, size: float = 20, width: float | None = None) -> VGroup:
    t = mono(label, size, S.WHITE)
    w = width or t.width + 0.4
    body = RoundedRectangle(width=w, height=t.height + 0.36, corner_radius=0.06, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.15)
    tab = RoundedRectangle(width=0.5, height=0.16, corner_radius=0.04, stroke_color=color,
                           stroke_width=2.5).set_fill(color, 0.3)
    tab.next_to(body, UP, buff=-0.02).align_to(body, LEFT).shift(RIGHT * 0.1)
    t.move_to(body)
    g = VGroup(tab, body, t)
    g.body = body
    return g


class TwoBuilds(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- tracker, hand-off, two builds stacked
        with self.voiceover(SAY[0]) as vo:
            tr = trk(0)
            self.play(FadeIn(tr, shift=DOWN * 0.3), run_time=0.8)
            fold = folder_icon("model/  (from E7)").move_to([-2.4, 0.4, 0])
            arr = Arrow(fold.get_right(), fold.get_right() + RIGHT * 1.6, color=LAYER_C, buff=0.15)
            lay = VGroup(RoundedRectangle(width=2.4, height=0.45, corner_radius=0.05, stroke_color=LAYER_C,
                                          stroke_width=2.5).set_fill(LAYER_C, 0.45))
            lay.add(mono("a layer", 20).move_to(lay[0])).next_to(arr, RIGHT, buff=0.15)
            self.play(FadeIn(fold), run_time=0.5)
            self.play(GrowArrow(arr), FadeIn(lay, shift=RIGHT * 0.2), run_time=0.7)
            vo.wait_until("The deploy image")
            self.play(FadeOut(VGroup(fold, arr, lay)), run_time=0.5)
            g1 = DashedVMobject(RoundedRectangle(width=3.4, height=1.9, corner_radius=0.06, stroke_color=LAYER_C,
                                                 stroke_width=2.5), num_dashes=40).move_to([-2.0, -0.6, 0])
            g1t = serif("build one: the heavy base", 24, LAYER_C).next_to(g1, RIGHT, buff=0.3)
            g2 = DashedVMobject(RoundedRectangle(width=3.4, height=0.4, corner_radius=0.05, stroke_color=LAYER_C,
                                                 stroke_width=2.5), num_dashes=24).next_to(g1, UP, buff=0.06)
            g2t = serif("build two: one thin slab on top", 24, LAYER_C).next_to(g2, RIGHT, buff=0.3)
            ctag = chip("Course version: AC215 L2 · 18:47 The layer cache", S.GREY, size=20, mono_font=False,
                        fill=0.04).move_to([0, -3.2, 0])
            self.play(Create(g1), FadeIn(g1t), run_time=0.7)
            self.play(Create(g2), FadeIn(g2t), FadeIn(ctag), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- build one: EXTRAS = cross-encoder
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(g1, g1t, g2, g2t, ctag)), run_time=0.5)
            pa = code_rows(['ARG EXTRAS=""',
                            "COPY pyproject.toml uv.lock README.md ./",
                            "RUN … uv sync --frozen --no-dev --no-install-project $(… --extra $e …)",
                            "COPY careonex_retrieve ./careonex_retrieve",
                            "RUN … uv sync --frozen --no-dev $(… --extra $e …)"], size=20)
            pa.move_to([0, 1.75, 0])
            hdr = VGroup(sans("bench A · src/retrieve/Dockerfile · lines 8, 11-15 (condensed)", 20, S.GREY),
                         evidence_tag("code")).arrange(RIGHT, buff=0.3).next_to(pa, DOWN, buff=0.12)
            self.play(FadeIn(pa), FadeIn(hdr), run_time=0.7)
            vo.wait_until("A build argument")
            hl0 = SurroundingRectangle(pa.rows[0], color=QUESTION_C, buff=0.06, stroke_width=2)
            self.play(Create(hl0), run_time=0.5)
            vo.wait_until("Set it to")
            word = mono("cross-encoder", 22, QUESTION_C).move_to(pa.rows[0].get_right() + RIGHT * 3.0)
            self.play(FadeIn(word, shift=DOWN * 0.2), run_time=0.4)
            new0 = mono('ARG EXTRAS="cross-encoder"', 20, S.WHITE, t2c={"cross-encoder": QUESTION_C})
            new0.move_to(pa.rows[0], aligned_edge=LEFT)
            self.play(word.animate.move_to(new0[11:24]).scale(20 / 22), run_time=0.6)
            self.remove(word)
            self.play(Transform(pa.rows[0], new0), FadeOut(hl0), run_time=0.3)

            vo.wait_until("both uv sync")
            hl2 = SurroundingRectangle(pa.rows[2], color=LAYER_C, buff=0.05, stroke_width=2)
            hl4 = SurroundingRectangle(pa.rows[4], color=LAYER_C, buff=0.05, stroke_width=2)
            sl = RoundedRectangle(width=4.2, height=0.45, corner_radius=0.05, stroke_color=LAYER_C,
                                  stroke_width=2.5).set_fill(LAYER_C, 0.45).move_to([-4.0, -0.65, 0])
            sl_t = mono("uv sync", 22).move_to(sl)
            self.play(Create(hl2), Create(hl4), FadeIn(sl), FadeIn(sl_t), run_time=0.6)
            self.play(sl.animate.stretch_to_fit_height(1.15), run_time=0.8)
            vo.wait_until("install torch")
            libs = VGroup(*[chip(n, LAYER_C, size=22, fill=0.2) for n in
                            ("torch", "sentence-transformers", "transformers")]).arrange(DOWN, buff=0.12)
            libs.next_to(sl, RIGHT, buff=0.5)
            libs_src = sans("pyproject.toml:17-21", 20, S.GREY).move_to([1.7, -1.95, 0])
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.4) for c in libs], lag_ratio=0.3),
                      FadeIn(libs_src), run_time=1.1)

            vo.wait_until("That's the heavy part")
            cr = big_crate("careonex/retrieve", ":cross-encoder").move_to([4.6, -0.9, 0])
            self.play(FadeOut(hl2), FadeOut(hl4),
                      ReplacementTransform(VGroup(sl.copy(), libs.copy()), cr), run_time=1.0)
            cmd = VGroup(mono("docker build --build-arg EXTRAS=cross-encoder \\", 20, S.GREY),
                         mono("-t careonex/retrieve:cross-encoder src/retrieve", 20, S.GREY)) \
                .arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            cmd[1].shift(RIGHT * 0.67)
            cmd.move_to([0, -2.75, 0])
            tr1 = trk(1)
            self.play(FadeIn(cmd), Transform(tr, tr1), run_time=0.6)
            vo.wait_until("On Linux")
            note = chip("CPU-only torch on Linux: no GPU libraries", S.GREY, size=22, mono_font=False,
                        fill=0.06).move_to([-3.3, -1.95, 0])
            self.play(FadeIn(note, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- build two: three instructions
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(pa, hdr, sl, sl_t, libs, libs_src, cmd, note)),
                      cr.animate.move_to([-4.55, 1.6, 0]), run_time=0.8)
            pb = code_rows(["# Deployable retrieve image: the cross-encoder",
                            "#   build plus one fine-tuned model folder.",
                            "# Build context = the model folder",
                            "#   (the one that holds careonex_reranker.json).",
                            "FROM careonex/retrieve:cross-encoder",
                            "COPY --chown=app:app . /models/reranker",
                            "ENV CAREONEX_RETRIEVE_RERANK=cross_encoder \\",
                            "    CAREONEX_RERANKER_MODEL_DIR=/models/reranker"], size=20,
                           colors={0: S.GREY, 1: S.GREY, 2: S.GREY, 3: S.GREY},
                           header="bench B · deploy/retrieve/Dockerfile (comments wrapped)")
            pb.move_to([2.2, 0.85, 0])
            self.play(FadeIn(pb), run_time=0.7)
            vo.wait_until("It starts from")
            hf = SurroundingRectangle(pb.rows[4], color=LAYER_C, buff=0.05, stroke_width=2)
            hook = CurvedArrow(pb.rows[4].get_left() + LEFT * 0.1, cr.frame.get_right() + RIGHT * 0.05,
                               color=LAYER_C, angle=0.6)
            self.play(Create(hf), Create(hook), run_time=0.7)
            vo.wait_until("It copies one folder")
            hc = SurroundingRectangle(pb.rows[5], color=QUESTION_C, buff=0.05, stroke_width=2)
            self.play(ReplacementTransform(hf, hc), FadeOut(hook), run_time=0.5)
            vo.wait_until("And it sets two settings")
            he = SurroundingRectangle(VGroup(pb.rows[6], pb.rows[7]), color=S.WHITE, buff=0.05, stroke_width=2)
            stk_t = serif("reranker: switched on", 22, S.BG)
            stk = VGroup(Rectangle(width=stk_t.width + 0.3, height=0.55, stroke_width=0).set_fill(S.WHITE, 0.92))
            stk.add(stk_t.move_to(stk[0]))
            stk.next_to(cr, DOWN, buff=0.25)
            self.play(ReplacementTransform(hc, he), FadeIn(stk, shift=DOWN * 0.2), run_time=0.6)

            vo.wait_until("The trick")
            self.play(FadeOut(he), run_time=0.3)
            items = VGroup(folder_icon("src/", S.GREY), folder_icon("docs/", S.GREY), folder_icon("deploy/", S.GREY),
                           folder_icon("justfile", S.GREY),
                           folder_icon("model/ · careonex_reranker.json", LAYER_C)).arrange(RIGHT, buff=0.3)
            items.move_to([0.2, -2.25, 0])
            repo_box = DashedVMobject(RoundedRectangle(width=items.width + 0.5, height=1.15, corner_radius=0.12,
                                                       stroke_color=S.GREY, stroke_width=2),
                                      num_dashes=70).move_to(items).shift(UP * 0.05)
            repo_t = sans("the whole repo", 20, S.GREY).next_to(repo_box, LEFT, buff=0.12)
            if repo_t.get_left()[0] < -6.5:
                repo_t.next_to(repo_box, UP, buff=0.05).align_to(repo_box, LEFT)
            self.play(Create(repo_box), FadeIn(items), FadeIn(repo_t), run_time=0.8)
            dot_ix = pb.rows[5].text.replace(" ", "").replace("\u00a0", "").index(".")
            apex = pb.rows[5][dot_ix].get_center()
            top_y = repo_box.get_top()[1]
            cone = Polygon(apex, [repo_box.get_left()[0], top_y, 0], [repo_box.get_right()[0], top_y, 0],
                           stroke_width=0).set_fill(QUESTION_C, 0.12)
            self.play(FadeIn(cone), Indicate(pb.rows[5][dot_ix], color=QUESTION_C, scale_factor=2), run_time=0.7)
            vo.wait_until("This build points")
            mb = items[4].body
            narrow = Polygon(apex, [mb.get_left()[0], top_y, 0], [mb.get_right()[0], top_y, 0],
                             stroke_width=0).set_fill(QUESTION_C, 0.22)
            self.play(Transform(cone, narrow), items[:4].animate.set_opacity(0.3), run_time=1.0)
            vo.wait_until("So copy dot")
            cap = serif("build context = the model folder, so  .  means that folder", 22, QUESTION_C) \
                .move_to([0.2, -3.2, 0])
            self.play(FadeIn(cap), Indicate(items[4], color=LAYER_C), run_time=0.7)
            vo.wait_until("Nothing else")
            xs = VGroup(*[Cross(m.body, stroke_color=S.RED, stroke_width=3).scale(0.6) for m in items[:4]])
            self.play(LaggedStart(*[Create(x) for x in xs], lag_ratio=0.15), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- one thin slab lands
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(pb, items, repo_box, repo_t, cone, cap, xs, stk)),
                      cr.animate.move_to([0, -0.4, 0]), run_time=0.8)
            mslab = RoundedRectangle(width=3.4, height=0.42, corner_radius=0.05, stroke_color=LAPTOP_MODEL_C,
                                     stroke_width=3.5).set_fill(LAYER_C, 0.55)
            ms_t = mono("/models/reranker", 20).move_to(mslab)
            ms = VGroup(mslab, ms_t).move_to([0, 2.3, 0])
            self.play(FadeIn(ms), run_time=0.3)
            self.play(ms.animate.next_to(cr.frame, UP, buff=0.04), run_time=0.7, rate_func=rate_functions.ease_in_quad)
            self.play(Flash(ms.get_bottom(), color=LAYER_C, line_length=0.2, num_lines=10), run_time=0.4)
            size = VGroup(chip("88 MB model folder", LAYER_C, size=22, mono_font=False, fill=0.12),
                          evidence_tag("notes")).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            size.next_to(ms, RIGHT, buff=0.5)
            self.play(FadeIn(size), run_time=0.5)
            newlab = VGroup(mono("ac215-retrieve", 22), mono(":local-marco1", 22, LAYER_C)) \
                .arrange(DOWN, buff=0.08).move_to(cr.lab)
            tr2 = trk(2)
            self.play(Transform(cr.lab, newlab), Transform(tr, tr2), run_time=0.7)
            cmd2 = VGroup(mono("docker build -f deploy/retrieve/Dockerfile \\", 20, S.GREY),
                          mono('-t ac215-retrieve:local-marco1 "$MODEL"', 20, S.GREY)) \
                .arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            cmd2[1].shift(RIGHT * 0.67)
            cmd2.move_to([0, -1.95, 0])
            self.play(FadeIn(cmd2), run_time=0.5)

            vo.wait_until("The first boxes")
            mar = chip("laptop model · Marco", LAPTOP_MODEL_C, size=22, mono_font=False, fill=0.12)
            mar.next_to(ms, LEFT, buff=0.5)
            self.play(FadeIn(mar, shift=RIGHT * 0.2), Indicate(mslab, color=LAPTOP_MODEL_C), run_time=0.7)
            born = chip("11-11 19:37 UTC · Claude · dd459dd · under objective 2 (owner: Conny)", CLAUDE_C, size=20,
                        mono_font=False, fill=0.08).move_to([0, 2.55, 0])
            self.play(FadeIn(born), run_time=0.5)
            vo.wait_until("The SageMaker")
            sm = chip("E7's SageMaker model arrives at 01:26 UTC  (S06)", CONNY_C, size=22, mono_font=False,
                      fill=0.06).move_to([0, -2.85, 0])
            self.play(FadeIn(sm, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.8))
            self.play(FadeOut(VGroup(tr, cr, ms, size, cmd2, mar, born, sm)), run_time=0.6)
