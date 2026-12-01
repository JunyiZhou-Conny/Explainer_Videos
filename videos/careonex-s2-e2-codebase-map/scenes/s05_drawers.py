"""S05 · Two more drawers: voice and evaluation (brief S04b).

1. The src/voice tile (3,403) splits into five bands sized by lines (MEASURED), grouped by job (INFERRED):
   session and phone lines 1,307 (E3) · what it asks the caller 526 (E4) · how it looks things up 637 (E4) ·
   what it says 276 (E3) · laptop and checks 657 (dim). A call token runs through the four live bands only.
2. The evaluation/ tile (5,912) splits into six bands, each with a dashed arrow to the default it informed.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (EVAL_GROUPS, LIVE_C, MEASURE_C, NARRATION, QUERY_C, SLEEP_OP, VOICE_BANDS, chip, evidence_tag,
                    fmt, mono, pill, sans, see_chips, serif, token)

SAY = NARRATION["S05"]

VOICE_DETAIL = [
    "voice_session.py 309 · providers/: nova_sonic/ 446\nopenai_realtime.py 208 · elevenlabs.py 182\ntable 79 · fake.py 83",
    "intake/: questions, confirmation, evidence, store",
    "knowledge/ + tools.py (lookup_program_info)",
    "prompt.py · language.py · counties.py",
    "audio.py · smoke.py · text_eval.py · cli.py",
]
EVAL_TARGET_C = LIVE_C   # the defaults live in the code that answers a caller


def split_tile(x0, x1, y_top, y_bot, values, color, op, gap=0.07):
    """Horizontal bands of a tile, height ∝ value, with a small gap between them."""
    total = sum(values)
    H = y_top - y_bot - gap * (len(values) - 1)
    bands, y = VGroup(), y_top
    for v in values:
        h = H * v / total
        bands.add(Rectangle(width=x1 - x0, height=max(h, 0.03), stroke_width=0).set_fill(color, op)
                  .move_to([(x0 + x1) / 2, y - h / 2, 0]))
        y -= h + gap
    return bands


class TwoDrawers(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- voice: five kinds of code
        with self.voiceover(SAY[0]) as vo:
            X0, X1, YT, YB = -5.7, -3.6, 2.55, -2.35
            head = sans("src/voice · 3,403 lines · five kinds of code", 28, S.WHITE).move_to([0, 3.15, 0])
            tile = Rectangle(width=X1 - X0, height=YT - YB, stroke_width=0).set_fill(LIVE_C, 0.4)
            tile.move_to([(X0 + X1) / 2, (YT + YB) / 2, 0])
            tlab = VGroup(mono("src/voice", 24), mono(fmt(3403), 22, S.GREY)).arrange(DOWN, buff=0.08).move_to(tile)
            self.play(FadeIn(tile), FadeIn(tlab), run_time=0.8)
            vo.wait_until("Voice, the biggest folder")
            self.play(FadeIn(head, shift=DOWN * 0.1), run_time=0.6)
            bands = split_tile(X0, X1, YT, YB, [n for _, n, _, _ in VOICE_BANDS], LIVE_C, 0.55)
            self.play(FadeOut(tlab), ReplacementTransform(tile, bands), run_time=0.8)

            ys = np.linspace(1.8, -2.0, 5)
            rows = VGroup()
            leaders = VGroup()
            for i, ((name, n, ep, live), det) in enumerate(zip(VOICE_BANDS, VOICE_DETAIL)):
                top = VGroup(sans(name, 26, S.WHITE if live else S.GREY), mono(fmt(n), 24, LIVE_C if live else S.GREY))
                if ep:
                    top.add(chip(ep, S.GREY, size=20))
                top.arrange(RIGHT, buff=0.25)
                d = mono(det, 20, S.GREY) if "\n" not in det else VGroup(
                    *[mono(t, 20, S.GREY) for t in det.split("\n")]).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
                r = VGroup(top, d).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
                r.move_to([-2.9 + r.width / 2, ys[i], 0])
                rows.add(r)
                b = bands[i]
                leaders.add(Line(b.get_right() + RIGHT * 0.05, [-3.0, ys[i] + (r.height / 2 - top.height / 2), 0],
                                 color=S.GREY, stroke_width=1.5))
            # the first row has two detail lines: give it room
            rows[0].shift(UP * 0.12)
            for i, anchor in enumerate(["About thirteen hundred", "About five hundred", "About six hundred look",
                                        "About three hundred", "And about six hundred fifty"]):
                vo.wait_until(anchor)
                anims = [Create(leaders[i]), FadeIn(rows[i], shift=LEFT * 0.2), Indicate(bands[i], color=QUERY_C,
                                                                                          scale_factor=1.04)]
                if i == 4:
                    anims.append(bands[4].animate.set_fill(LIVE_C, SLEEP_OP * 0.6))
                    anims.append(rows[4].animate.set_opacity(0.55))
                self.play(*anims, run_time=0.7)
            vo.wait_until("Only the first four")
            brace = Brace(VGroup(*bands[:4]), LEFT, color=QUERY_C, buff=0.08)
            live = sans("live", 22, QUERY_C).rotate(PI / 2).next_to(brace, LEFT, buff=0.08)
            tok = token(radius=0.11).move_to(bands[0].get_top() + DOWN * 0.1)
            self.play(GrowFromCenter(brace), FadeIn(live), FadeIn(tok), run_time=0.5)
            self.play(tok.animate(rate_func=linear).move_to(bands[3].get_bottom() + UP * 0.05),
                      LaggedStart(*[b.animate.set_fill(LIVE_C, 0.85) for b in bands[:4]], lag_ratio=0.3),
                      run_time=1.5)
            tags = VGroup(evidence_tag("measured", "wc -l"), evidence_tag("inferred", "grouping")
                          ).arrange(RIGHT, buff=0.4).move_to([2.0, -2.95, 0])
            self.play(FadeOut(tok), FadeIn(tags), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- evaluation: six kinds of measuring
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(bands, rows, leaders, brace, live, head)), run_time=0.7)
            X0, X1, YT, YB = -6.4, -4.7, 2.55, -2.35
            head = sans("evaluation/ · 5,912 lines · six kinds of measuring", 28, S.WHITE).move_to([0, 3.15, 0])
            tile = Rectangle(width=X1 - X0, height=YT - YB, stroke_width=0).set_fill(MEASURE_C, 0.4)
            tile.move_to([(X0 + X1) / 2, (YT + YB) / 2, 0])
            tlab = VGroup(mono("evaluation", 22), mono(fmt(5912), 22, S.GREY)).arrange(DOWN, buff=0.08).move_to(tile)
            self.play(FadeIn(tile), FadeIn(tlab), FadeIn(head, shift=DOWN * 0.1), run_time=0.8)
            bands = split_tile(X0, X1, YT, YB, [n for _, n, _ in EVAL_GROUPS], MEASURE_C, 0.6, gap=0.06)
            self.play(FadeOut(tlab), ReplacementTransform(tile, bands), run_time=0.8)

            ys = np.linspace(2.1, -1.9, 6)
            rows, leaders, arrows, targets = VGroup(), VGroup(), VGroup(), VGroup()
            for i, (name, n, target) in enumerate(EVAL_GROUPS):
                nm = mono(name, 20, S.WHITE) if name.endswith(".py") else sans(name, 26, S.WHITE)
                num = mono(fmt(n), 22, MEASURE_C)
                num.move_to([-3.35 - num.width / 2, ys[i], 0])
                nm.move_to([-3.15 + nm.width / 2, ys[i], 0])
                r = VGroup(num, nm)
                rows.add(r)
                leaders.add(Line(bands[i].get_right() + RIGHT * 0.04, r.get_left() + LEFT * 0.06,
                                 color=S.GREY, stroke_width=1.5))
                t = pill(target, EVAL_TARGET_C, size=22)
                t.move_to([6.4 - t.width / 2, ys[i], 0])
                targets.add(t)
                a = DashedLine(r.get_right() + RIGHT * 0.15, t.get_left() + LEFT * 0.1, color=S.GREY,
                               stroke_width=2.5, dash_length=0.1).add_tip(tip_length=0.16)
                arrows.add(a)
            col = VGroup(sans("informed the default", 20, EVAL_TARGET_C)).move_to([4.9, 2.75, 0])
            self.play(LaggedStart(*[AnimationGroup(Create(leaders[i]), FadeIn(rows[i], shift=LEFT * 0.15))
                                    for i in range(6)], lag_ratio=0.15), run_time=1.6)
            anchors = ["The retrieval benchmarks", "The reranker dataset", "Feedback grading", "A parent context",
                       "A chunking benchmark", "And the pipeline validation"]
            for i, anchor in enumerate(anchors):
                vo.wait_until(anchor)
                pkt = Dot(radius=0.07, color=MEASURE_C).move_to(arrows[i].get_start())
                anims = [Create(arrows[i]), FadeIn(targets[i], shift=LEFT * 0.15),
                         Indicate(bands[i], color=QUERY_C, scale_factor=1.03)]
                if i == 0:
                    anims.append(FadeIn(col))
                self.play(*anims, run_time=0.6)
                self.play(MoveAlongPath(pkt, Line(arrows[i].get_start(), arrows[i].get_end())), run_time=0.4)
                self.remove(pkt)
            vo.wait_until("That is what half")
            half = pill("half the code measures", MEASURE_C, size=24, fill=0.25).move_to([-1.0, -2.55, 0])
            tags2 = VGroup(evidence_tag("measured", "sizes"), evidence_tag("inferred", "links")).arrange(RIGHT, buff=0.3)
            tags2.move_to([2.2, -3.2, 0])
            chips = see_chips("E3", "E4", "E7")
            chips.move_to([6.4 - chips.width / 2, -3.2, 0])
            tags2.next_to(chips, LEFT, buff=0.4)
            self.play(FadeOut(tags), FadeIn(half, scale=1.1), FadeIn(tags2), FadeIn(chips), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
