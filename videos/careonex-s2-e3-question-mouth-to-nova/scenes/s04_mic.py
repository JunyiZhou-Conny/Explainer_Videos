"""S04 · Your microphone becomes numbers (V-B upper belt, stations 1-4).

1. Sound wave -> mic; a sampling comb drops GREEN dots (48 kHz, Float32 -1..+1). INFERRED: 48 kHz on your Mac.
2. getUserMedia (app.js:117) vs "Nova wants: 16 kHz · PCM16 · mono · little-endian".
3. The worklet workshop (audio thread), thread gloss, trays of 128.
4. The stepping foot: 48 kHz step 3 (frac = 1, no line); 44.1 kHz step 2.756 (a line between neighbours).
5. Stamping into Int16 (ruler), packing 512 into a crate (12 trays -> 1 crate), hand-off by transfer.
6. The send gate: four lamps; the backlog passes 500,000; the next crate falls into a RED bin. Errata card.
7. The audio graph as a pedal-board: mic -> worklet -> gain 0 -> speakers (INFERRED why); echoCancellation.
8. The meter: 31.25 crates/s, 32,000 B/s on the PINK line to /ws/voice.
9. Ponder P1: silence still streams (flat crates); 10. answer card, the GOLD slot keeps ticking.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (COST_C, CRATE_C, ERR_C, GUESS, LINE_C, NARRATION, NOVA_C, QUESTION_C, WEB_C, answer_card,
                    chip, crate, dim, double_line, inferred, mono, sans, serif, source_tag, stamp,
                    tag_box, text_panel)
from common import tracker as _tracker

def tracker(active=None):
    """The episode tracker, nudged down into the safe area (top edge y <= 3.6)."""
    return _tracker(active).shift(DOWN * 0.24)


def code_lines(lines, header=None, size=20, reformatted=False, colors=None):
    """Monospace code panel with a `path:lines` header (all text >= 20 pt) and an optional GREY tag."""
    body = VGroup()
    for s in lines:
        t = mono(s.lstrip(" \u00a0"), size, (colors or {}).get(len(body), S.WHITE))
        t.indent = len(s) - len(s.lstrip(" \u00a0"))
        body.add(t)
    body.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    cw = mono("0" * 20, size).width / 20          # Text drops leading spaces: indent by hand
    for t in body:
        t.shift(RIGHT * cw * t.indent)
    rows = [body]
    if header:
        h = VGroup(mono(header, 20, S.GREY))
        if reformatted:
            h.add(sans("REFORMATTED", 20, S.GREY))
            h.arrange(RIGHT, buff=0.25)
        rows.insert(0, h)
    inner = VGroup(*rows).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if inner.width > 12.4:
        inner.scale_to_fit_width(12.4)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.bg, g.body = bg, body
    return g


SAY = NARRATION["S04"]
NB = " "


def nb(lines):
    """Keep code indentation (Text drops leading spaces)."""
    return [NB * (len(s) - len(s.lstrip(" "))) + s.lstrip(" ") for s in lines]


def mic_glyph(color=S.WHITE, scale=1.0) -> VGroup:
    cap = RoundedRectangle(width=0.36, height=0.62, corner_radius=0.18, stroke_color=color, stroke_width=3)
    cap.set_fill(color, 0.15)
    cup = Arc(radius=0.3, start_angle=PI, angle=PI, stroke_color=color, stroke_width=3).move_to(cap.get_bottom() + UP * 0.02)
    cup.shift(DOWN * 0.08)
    stem = Line(cup.get_bottom(), cup.get_bottom() + DOWN * 0.22, color=color, stroke_width=3)
    base = Line(stem.get_end() + LEFT * 0.2, stem.get_end() + RIGHT * 0.2, color=color, stroke_width=3)
    return VGroup(cap, cup, stem, base).scale(scale)


def speaker_glyph(color=S.WHITE) -> VGroup:
    body = Polygon([-0.3, 0.14, 0], [-0.12, 0.14, 0], [0.12, 0.36, 0], [0.12, -0.36, 0], [-0.12, -0.14, 0],
                   [-0.3, -0.14, 0], stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    waves = VGroup(*[Arc(radius=r, start_angle=-PI / 4, angle=PI / 2, stroke_color=color, stroke_width=3)
                     .move_arc_center_to([0.12, 0, 0]) for r in (0.25, 0.42)])
    return VGroup(body, waves)


def knob(color=S.GOLD) -> VGroup:
    c = Circle(radius=0.42, stroke_color=color, stroke_width=3).set_fill(color, 0.12)
    ptr = Line(c.get_center(), c.get_center() + rotate_vector(UP * 0.36, -PI / 3), color=S.WHITE, stroke_width=5)
    g = VGroup(c, ptr)
    g.ptr = ptr
    return g


def nova_ghost() -> VGroup:
    t = VGroup(sans("AWS · BEDROCK", 20, NOVA_C), mono("Nova", 24), serif("2.5 Sonic", 20, S.GREY)
               ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    fr = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.3, corner_radius=0.12, stroke_color=NOVA_C,
                          stroke_width=2.5).set_fill(NOVA_C, 0.04)
    t.move_to(fr)
    box = VGroup(fr, t)
    box.frame = fr
    fr.set_stroke(opacity=0.6)
    t.set_opacity(0.6)
    slot = RoundedRectangle(width=0.12, height=0.5, corner_radius=0.04, stroke_color=COST_C, stroke_width=3)
    slot.set_fill(COST_C, 0.5).next_to(box.frame, LEFT, buff=0.06)
    g = VGroup(box, slot)
    g.box, g.slot = box, slot
    return g


class MicToNumbers(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def set_tracker(self, label):
        self.play(Transform(self.trk, tracker(label)), run_time=0.5)

    def stream(self, start, end, n, run_time, flat=False, billed=None, add_bill=0):
        """n crates ride from start to end (with lag), fading in and out."""
        cs = [crate(flat=flat, side=0.3).move_to(start) for _ in range(n)]
        anims = [Succession(FadeIn(c, run_time=0.15), c.animate(rate_func=linear, run_time=1.2).move_to(end),
                            FadeOut(c, run_time=0.15)) for c in cs]
        extra = [billed.animate(rate_func=linear).increment_value(add_bill)] if billed is not None else []
        self.play(LaggedStart(*anims, lag_ratio=0.35, run_time=run_time), *extra)
        self.remove(*cs)

    def construct(self):
        self.trk = tracker("mic")

        # 1 ---------------------------------------------------------------- station 1: the comb
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.6)
            mic = mic_glyph(scale=1.3).move_to([-5.2, 0.25, 0])
            mic_lab = sans("MIC", 20, S.GREY).next_to(mic, DOWN, buff=0.12)
            self.play(FadeIn(mic), FadeIn(mic_lab), run_time=0.6)
            vo.wait_until("Sound is moving")
            phase = ValueTracker(0)
            wave = always_redraw(lambda: FunctionGraph(
                lambda x: 0.25 + 0.45 * np.sin(9 * x - phase.get_value()),
                x_range=[-6.6, -5.95], color=S.WHITE, stroke_width=3))
            air = sans("air pressure", 20, S.GREY).move_to([-5.6, 1.25, 0])
            self.add(wave)
            self.play(FadeIn(air), phase.animate(rate_func=linear).increment_value(6), run_time=1.6)
            vo.wait_until("A microphone measures")
            y0 = 0.25
            axis = Line([-3.9, y0, 0], [6.1, y0, 0], color=S.GREY_DARK, stroke_width=2)
            f = lambda x: 1.15 * (0.7 * np.sin(1.3 * x) + 0.3 * np.sin(2.9 * x + 1))
            curve = FunctionGraph(lambda x: y0 + f(x), x_range=[-3.8, 6.0], color=S.WHITE, stroke_width=2)
            curve.set_stroke(opacity=0.45)
            xs = [-3.6 + 0.32 * i for i in range(31)]
            comb = VGroup(*[Line([x, y0 - 1.3, 0], [x, y0 + 1.3, 0], color=S.GREY_DARK, stroke_width=1) for x in xs])
            dots = VGroup(*[Dot([x, y0 + f(x), 0], radius=0.06, color=CRATE_C) for x in xs])
            stems = VGroup(*[Line([x, y0, 0], [x, y0 + f(x), 0], color=CRATE_C, stroke_width=2).set_opacity(0.6)
                             for x in xs])
            self.play(Create(axis), Create(curve), phase.animate(rate_func=linear).increment_value(4), run_time=1.4)
            self.play(FadeIn(comb), phase.animate(rate_func=linear).increment_value(3), run_time=0.8)
            self.play(LaggedStart(*[AnimationGroup(FadeIn(d, shift=DOWN * 0.25), Create(s)) for d, s in zip(dots, stems)],
                                  lag_ratio=0.08, run_time=2.4), phase.animate(rate_func=linear).increment_value(8))
            rate = VGroup(mono("48 kHz", 28, CRATE_C), serif("= 48,000 measurements a second", 24)
                          ).arrange(RIGHT, buff=0.3).move_to([1.2, 2.3, 0])
            self.play(FadeIn(rate, shift=DOWN * 0.1), phase.animate(rate_func=linear).increment_value(3), run_time=0.8)
            vo.wait_until("The browser hands")
            p1 = mono("+1.0", 20, S.GREY).next_to([-3.9, y0 + 1.15, 0], LEFT, buff=0.1)
            m1 = mono("-1.0", 20, S.GREY).next_to([-3.9, y0 - 1.15, 0], LEFT, buff=0.1)
            fmt = VGroup(sans("FLOAT32", 22, CRATE_C), serif("decimals between -1.0 and +1.0", 24)
                         ).arrange(RIGHT, buff=0.3).move_to([1.2, -1.55, 0])
            self.play(FadeIn(p1), FadeIn(m1), FadeIn(fmt, shift=UP * 0.1),
                      phase.animate(rate_func=linear).increment_value(3), run_time=1.0)
            tag = inferred("48 kHz on your Mac  (settle: AudioContext.sampleRate, capture L2)")
            tag.scale_to_fit_width(min(tag.width, 12.0)).move_to([0, -2.7, 0])
            self.play(FadeIn(tag), phase.animate(rate_func=linear).increment_value(3), run_time=0.8)
            self.play(phase.animate(rate_func=linear).increment_value(2 * vo.remaining()), run_time=vo.remaining())
        wave.clear_updaters()

        # 2 ---------------------------------------------------------------- what Nova wants
        with self.voiceover(SAY[1]) as vo:
            self.clear_stage([self.trk])
            code = code_lines(nb(["getUserMedia({", "  audio: {", "    echoCancellation: true,",
                                  "    noiseSuppression: true,", "    autoGainControl: true", "  },",
                                  "  video: false", "})"]), header="app.js:117", reformatted=True, size=22)
            code.move_to([-3.6, 0.3, 0])
            self.play(FadeIn(code, shift=RIGHT * 0.2), run_time=0.8)
            gives = VGroup(sans("THE BROWSER GIVES", 20, S.GREY), mono("48 kHz · Float32 · -1.0 … +1.0", 22))
            gives.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            gbg = SurroundingRectangle(gives, buff=0.22, corner_radius=0.1, color=S.GREY, stroke_width=2)
            gcard = VGroup(gbg, gives).move_to([3.2, 1.6, 0])
            wants = VGroup(sans("NOVA WANTS", 20, NOVA_C), mono("16 kHz · PCM16 · mono", 24),
                           mono("little-endian", 24)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            wbg = SurroundingRectangle(wants, buff=0.22, corner_radius=0.1, color=NOVA_C, stroke_width=2.5)
            wcard = VGroup(wbg, wants).move_to([3.2, -1.0, 0])
            self.play(FadeIn(gcard, shift=LEFT * 0.2), run_time=0.7)
            self.play(FadeIn(wcard, shift=UP * 0.2), run_time=0.8)
            gloss = VGroup(serif("16,000 a second · whole numbers", 22, S.GREY),
                           serif("in 16 bits · one channel", 22, S.GREY)).arrange(DOWN, buff=0.08)
            gloss.next_to(wcard, DOWN, buff=0.25).set_x(3.2)
            self.play(FadeIn(gloss), run_time=0.6)
            vo.wait_until("Someone has to")
            arr = Arrow(gcard.get_bottom(), wcard.get_top(), buff=0.1, color=QUESTION_C, stroke_width=4)
            who = serif("convert: who?", 26, QUESTION_C).next_to(arr, RIGHT, buff=0.2)
            self.play(GrowArrow(arr), FadeIn(who), run_time=0.8)

        # 3 ---------------------------------------------------------------- the worklet workshop
        with self.voiceover(SAY[2]) as vo:
            self.clear_stage([self.trk])
            self.set_tracker("worklet")
            shop = RoundedRectangle(width=6.4, height=3.0, corner_radius=0.18, stroke_color=S.WHITE, stroke_width=3)
            shop.move_to([-2.4, -0.5, 0])
            shop_t = VGroup(mono("mic-worklet.js · 37 lines", 22), sans("AUDIO THREAD", 20, S.GREY)
                            ).arrange(RIGHT, buff=0.35).next_to(shop, UP, buff=0.15)
            self.play(Create(shop), FadeIn(shop_t), run_time=1.0)
            vo.wait_until("A thread is")
            gl = VGroup(sans("WHAT IS", 20, QUESTION_C), mono("a thread", 24, QUESTION_C)).arrange(RIGHT, buff=0.15)
            gb = VGroup(*[serif(t, 24) for t in ["one worker inside a program;", "the browser gives sound its",
                                                  "own worker, so the page", "can't make it stutter"]]
                        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            gi = VGroup(gl, gb).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            gbg = RoundedRectangle(width=gi.width + 0.4, height=gi.height + 0.36, corner_radius=0.12,
                                   stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            gi.move_to(gbg)
            gloss = VGroup(gbg, gi).move_to([4.1, 0.9, 0])
            self.play(FadeIn(gloss, shift=LEFT * 0.2), run_time=0.8)
            vo.wait_until("The worklet receives")

            def tray():
                r = RoundedRectangle(width=1.5, height=0.45, corner_radius=0.08, stroke_color=CRATE_C, stroke_width=2)
                ds = VGroup(*[Dot(radius=0.045, color=CRATE_C) for _ in range(10)]).arrange(RIGHT, buff=0.07).move_to(r)
                return VGroup(r, ds)
            trays = [tray() for _ in range(3)]
            for i, t in enumerate(trays):
                t.move_to([-7.6, -0.5, 0])
            n128 = mono("128", 22, CRATE_C)
            for i, t in enumerate(trays):
                self.play(t.animate.move_to([-4.0 + 1.75 * i, -0.75, 0]), run_time=0.6)
            n128.next_to(trays[0], UP, buff=0.12)
            lab = VGroup(serif("trays of 128 samples", 26), serif("(a “render quantum”)", 22, S.GREY)
                         ).arrange(DOWN, buff=0.08).next_to(shop, DOWN, buff=0.3)
            self.play(FadeIn(n128), FadeIn(lab), run_time=0.6)

        # 4 ---------------------------------------------------------------- the stepping foot
        with self.voiceover(SAY[3]) as vo:
            self.clear_stage([self.trk])
            u = 0.58
            xs = [-5.2 + u * i for i in range(19)]
            f = lambda i: 0.42 * np.sin(0.55 * i) + 0.22 * np.sin(1.4 * i + 1.0)

            def row(y0):
                axis = Line([xs[0] - 0.3, y0, 0], [xs[-1] + 0.3, y0, 0], color=S.GREY_DARK, stroke_width=2)
                ds = VGroup(*[Dot([x, y0 + f(i), 0], radius=0.07, color=CRATE_C) for i, x in enumerate(xs)])
                return axis, ds
            y1, y2 = 1.0, -1.75
            ax1, d1 = row(y1)
            l1 = VGroup(mono("48 kHz", 24, CRATE_C), mono("step = 48,000 / 16,000 = 3", 22)).arrange(RIGHT, buff=0.35)
            l1.move_to([-1.0, 2.35, 0]).align_to(ax1, LEFT)
            self.play(FadeIn(l1), Create(ax1), LaggedStart(*[FadeIn(d) for d in d1], lag_ratio=0.05), run_time=1.2)
            foot = Triangle(color=QUESTION_C, fill_opacity=1, stroke_width=0).scale(0.13).rotate(PI)
            foot.move_to(d1[0].get_center() + UP * 0.32)
            self.play(FadeIn(foot), d1[0].animate.set_color(QUESTION_C).scale(1.5), run_time=0.4)
            for k in range(3, 19, 3):
                tgt = d1[k].get_center() + UP * 0.32
                self.play(foot.animate(path_arc=-PI / 2).move_to(tgt), run_time=0.32)
                self.play(d1[k].animate.set_color(QUESTION_C).scale(1.5),
                          *[d1[j].animate.set_opacity(0.3) for j in (k - 2, k - 1)], run_time=0.2)
            frac = VGroup(mono("frac = 1", 22, QUESTION_C), serif("lands on a dot: no line", 22, S.GREY)
                          ).arrange(RIGHT, buff=0.25).next_to(l1, RIGHT, buff=0.6)
            self.play(FadeIn(frac), run_time=0.5)
            vo.wait_until("On a 44.1")
            ax2, d2 = row(y2)
            l2 = VGroup(mono("44.1 kHz", 24, CRATE_C), mono("step = 44,100 / 16,000 = 2.756", 22)
                        ).arrange(RIGHT, buff=0.35).move_to([-1.0, -0.45, 0]).align_to(ax2, LEFT)
            self.play(FadeIn(l2), Create(ax2), LaggedStart(*[FadeIn(d) for d in d2], lag_ratio=0.05), run_time=1.2)
            foot2 = foot.copy()
            ts = [k * 2.756 for k in range(7)]

            def pos(t):
                i = int(np.floor(t))
                fr = t - i
                if i >= 18:
                    return d2[18].get_center()
                return (1 - fr) * d2[i].get_center() + fr * d2[i + 1].get_center()
            foot2.move_to(pos(0) + UP * 0.32)
            self.play(FadeIn(foot2), d2[0].animate.set_color(QUESTION_C), run_time=0.4)
            vo.wait_until("So it draws")
            segs, pts = VGroup(), VGroup()
            for t in ts[1:]:
                i = int(np.floor(t))
                p = pos(t)
                self.play(foot2.animate(path_arc=-PI / 2).move_to([p[0], max(p[1], y2) + 0.55, 0]), run_time=0.3)
                seg = Line(d2[i].get_center(), d2[i + 1].get_center(), color=QUESTION_C, stroke_width=3)
                pt = Dot(p, radius=0.075, color=QUESTION_C)
                segs.add(seg)
                pts.add(pt)
                self.play(Create(seg), FadeIn(pt, scale=1.6), run_time=0.35)
            fr2 = VGroup(mono("0 < frac < 1", 22, QUESTION_C), serif("read off the line", 22, S.GREY)
                         ).arrange(RIGHT, buff=0.25).move_to([1.5, -2.75, 0])
            self.play(FadeIn(fr2), run_time=0.5)
            vo.wait_until("That is resampling")
            res = chip("resampling", QUESTION_C, size=24, mono_font=False, fill=0.15)
            res.move_to([4.6, -0.45, 0])
            aside = inferred("no low-pass filter first: above 8 kHz can alias; minor for speech")
            aside.scale_to_fit_width(min(aside.width, 12.0)).move_to([0, -3.15, 0])
            self.play(FadeIn(res, scale=1.2), FadeOut(fr2), run_time=0.5)
            self.play(FadeIn(aside), run_time=0.6)

        # 5 ---------------------------------------------------------------- stamp, pack, hand over
        with self.voiceover(SAY[4]) as vo:
            self.clear_stage([self.trk])
            yr = 1.7
            ruler = Line([-5.0, yr, 0], [5.0, yr, 0], color=S.GREY, stroke_width=3)
            ticks = VGroup(*[Line([x, yr - 0.12, 0], [x, yr + 0.12, 0], color=S.GREY, stroke_width=3) for x in (-5, 0, 5)])
            top = VGroup(*[mono(t, 20, S.GREY).move_to([x, yr + 0.38, 0]) for t, x in
                           [("-1.0", -5), ("0", 0), ("+1.0", 5)]])
            bot = VGroup(*[mono(t, 22, CRATE_C).move_to([x, yr - 0.4, 0]) for t, x in
                           [("-32,768", -5), ("0", 0), ("32,767", 5)]])
            clampc = chip("clamp to [-1, 1]", S.GREY, size=20).move_to([-4.9, 2.65, 0])
            self.play(Create(ruler), FadeIn(ticks), FadeIn(top), run_time=0.8)
            self.play(FadeIn(clampc), run_time=0.4)
            self.play(FadeIn(bot, shift=UP * 0.1), run_time=0.6)
            mark = Dot([-2.5, yr, 0], radius=0.09, color=QUESTION_C)
            ex1 = mono("-0.5 × 32,768 = -16,384", 22, QUESTION_C).move_to([-2.0, 0.75, 0])
            mark2 = Dot([5.0, yr, 0], radius=0.09, color=QUESTION_C)
            ex2 = mono("+1.0 × 32,767 = 32,767", 22, QUESTION_C).move_to([3.4, 0.75, 0])
            self.play(FadeIn(mark, scale=1.5), FadeIn(ex1), run_time=0.6)
            self.play(FadeIn(mark2, scale=1.5), FadeIn(ex2), run_time=0.6)
            src = mono("mic-worklet.js:8-10, 22, 28", 20, S.GREY).move_to([3.9, 2.65, 0])
            self.play(FadeIn(src), run_time=0.3)
            vo.wait_until("Then 512")
            cols, rows_, cell = 32, 16, 0.11
            gx, gy = -3.2, -1.55
            gw, gh = cols * cell, rows_ * cell
            frame = Rectangle(width=gw, height=gh, stroke_color=CRATE_C, stroke_width=3).move_to([gx, gy, 0])
            grid = VGroup(*[Line([gx - gw / 2 + c * cell, gy - gh / 2, 0], [gx - gw / 2 + c * cell, gy + gh / 2, 0],
                                 stroke_width=0.6, color=CRATE_C) for c in range(1, cols)],
                          *[Line([gx - gw / 2, gy - gh / 2 + r * cell, 0], [gx + gw / 2, gy - gh / 2 + r * cell, 0],
                                 stroke_width=0.6, color=CRATE_C) for r in range(1, rows_)]).set_opacity(0.45)
            fill = ValueTracker(0.0)
            bar = always_redraw(lambda: Rectangle(width=max(0.001, gw * fill.get_value()), height=gh, stroke_width=0)
                                .set_fill(CRATE_C, 0.55).align_to(frame, LEFT).set_y(gy))
            slots = sans("512 SLOTS", 20, CRATE_C).next_to(frame, UP, buff=0.12).align_to(frame, LEFT)
            self.add(bar)
            self.play(Create(frame), FadeIn(grid), FadeIn(slots), run_time=0.6)
            cnt = always_redraw(lambda: VGroup(
                mono(f"trays in: {int(round(12 * fill.get_value()))} × 128", 22),
                mono(f"kept: {int(round(512 * fill.get_value()))} / 512", 22, CRATE_C)
            ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([0.9, -1.4, 0]))
            self.add(cnt)
            self.play(fill.animate.set_value(1.0), run_time=2.2, rate_func=linear)
            cnt.clear_updaters()
            bar.clear_updaters()
            eq = mono("12 × 128 = 1,536 in → 512 out", 20, S.GREY).next_to(cnt, DOWN, buff=0.2).align_to(cnt, LEFT)
            clab = mono("512 samples · 1,024 bytes · 32 ms", 22, S.WHITE).next_to(frame, DOWN, buff=0.22)
            self.play(FadeIn(eq), FadeIn(clab, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("The worklet hands")
            box = VGroup(frame, grid, bar, slots)
            div = DashedLine([3.0, -0.4, 0], [3.0, -3.3, 0], color=S.GREY, dash_length=0.12)
            dl = VGroup(sans("AUDIO THREAD", 20, S.GREY).next_to(div, LEFT, buff=0.15).set_y(-0.2),
                        sans("PAGE", 20, S.GREY).next_to(div, RIGHT, buff=0.15).set_y(-0.2))
            self.play(Create(div), FadeIn(dl), FadeOut(eq), FadeOut(cnt), run_time=0.6)
            small = crate(side=0.55).move_to([4.6, -1.5, 0])
            clab2 = VGroup(mono("512 samples", 20), mono("1,024 B · 32 ms", 20)).arrange(DOWN, buff=0.08)
            clab2.move_to([4.6, -2.3, 0])
            self.play(ReplacementTransform(box, small), ReplacementTransform(clab, clab2), run_time=1.0)
            pm = mono("port.postMessage(out.buffer, [out.buffer])", 20).move_to([0, -3.0, 0])
            hand = chip("transferable: handed, not copied", CRATE_C, size=22, mono_font=False, fill=0.1)
            hand.move_to([-2.6, -1.3, 0])
            self.play(FadeIn(pm), FadeIn(hand), run_time=0.7)

        # 6 ---------------------------------------------------------------- the send gate
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage([self.trk])
            self.set_tracker("app.js")
            yb = -0.7
            belt = Line([-6.3, yb, 0], [-1.2, yb, 0], color=S.GREY, stroke_width=4)
            post = RoundedRectangle(width=0.3, height=1.1, corner_radius=0.06, stroke_color=S.WHITE, stroke_width=3)
            post.move_to([-1.0, yb + 0.25, 0])
            gate_l = sans("SEND GATE", 20, S.GREY).next_to(post, DOWN, buff=0.15)
            wsl = double_line([-0.8, yb, 0], [5.2, yb, 0], LINE_C)
            wsn = mono("/ws/voice", 22, LINE_C).move_to([2.2, yb + 0.4, 0])
            self.play(Create(belt), FadeIn(post), FadeIn(gate_l), Create(wsl), FadeIn(wsn), run_time=0.9)
            labels = ["call alive", "ready received", "socket open", "bufferedAmount < 500,000"]
            lamps = VGroup()
            for i, t in enumerate(labels):
                c = Circle(radius=0.14, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARK, 1)
                lab = (mono if "<" in t else sans)(t, 22, S.WHITE)
                lamps.add(VGroup(c, lab).arrange(RIGHT, buff=0.22))
            lamps.arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-4.1, 1.85, 0])
            self.play(FadeIn(lamps), run_time=0.5)
            code = code_lines(nb(["if (state.alive && state.ready", "    && ws?.readyState === WebSocket.OPEN",
                                  "    && ws.bufferedAmount < 500000)", "  { ws.send(e.data); }"]),
                              header="app.js:129", reformatted=True, size=20)
            code.move_to([2.95, 1.85, 0])
            self.play(FadeIn(code), run_time=0.6)
            for anchor, i in [("The call is alive", 0), ("ready has arrived", 1), ("the socket is open", 2),
                              ("and less than", 3)]:
                vo.wait_until(anchor)
                self.play(lamps[i][0].animate.set_fill(CRATE_C, 1).set_stroke(CRATE_C), run_time=0.3)
            # crates pass, the waiting pile grows
            gauge = Rectangle(width=0.55, height=2.0, stroke_color=S.GREY, stroke_width=2).move_to([5.9, -2.35, 0])
            mark_y = gauge.get_bottom()[1] + 1.4
            markl = DashedLine([5.62, mark_y, 0], [6.3, mark_y, 0], color=ERR_C)
            gl = VGroup(mono("waiting", 20, S.GREY), mono("500,000 B", 20, ERR_C), sans("≈ 15 s", 20, ERR_C)
                        ).arrange(DOWN, buff=0.06, aligned_edge=RIGHT).next_to(gauge, LEFT, buff=0.25).set_y(mark_y - 0.1)
            lvl = ValueTracker(0.2)
            pile = always_redraw(lambda: Rectangle(width=0.55, height=lvl.get_value(), stroke_width=0)
                                 .set_fill(ERR_C if lvl.get_value() > 1.4 else CRATE_C, 0.75)
                                 .align_to(gauge, DOWN).set_x(5.9))
            self.add(pile)
            self.play(Create(gauge), Create(markl), FadeIn(gl), run_time=0.6)
            self.stream([-6.0, yb + 0.22, 0], [5.0, yb, 0], 4, 2.6)
            self.play(lvl.animate.set_value(1.65), run_time=1.0)
            self.play(lamps[3][0].animate.set_fill(ERR_C, 1).set_stroke(ERR_C), run_time=0.3)
            vo.wait_until("Otherwise the crate")
            binr = Polygon([-1.55, -2.0, 0], [-0.45, -2.0, 0], [-0.6, -3.0, 0], [-1.4, -3.0, 0], stroke_color=ERR_C,
                           stroke_width=3).set_fill(ERR_C, 0.15)
            binl = serif("dropped, not held", 24, ERR_C).next_to(binr, LEFT, buff=0.25)
            self.play(FadeIn(binr), FadeIn(binl), run_time=0.5)
            c = crate(side=0.3).move_to([-6.0, yb + 0.22, 0])
            self.play(FadeIn(c), run_time=0.2)
            self.play(c.animate(rate_func=linear).move_to([-1.45, yb + 0.22, 0]), run_time=0.9)
            self.play(c.animate.move_to([-1.0, -2.6, 0]).rotate(PI / 3).set_color(ERR_C), run_time=0.6)
            vo.wait_until("Our design doc")
            err = VGroup(sans("ERRATUM", 20, ERR_C), mono("design.md:626", 22),
                         serif("says “holds frames back”", 24), serif("the code drops them", 24, ERR_C)
                         ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            ebg = SurroundingRectangle(err, buff=0.22, corner_radius=0.1, color=ERR_C, stroke_width=2.5)
            ebg.set_fill(S.BG, 0.96)
            errc = VGroup(ebg, err).move_to(code)
            self.play(FadeOut(code), FadeIn(errc, shift=LEFT * 0.2), run_time=0.7)
        pile.clear_updaters()

        # 7 ---------------------------------------------------------------- the pedal-board
        with self.voiceover(SAY[6]) as vo:
            self.clear_stage([self.trk])
            yp = 1.2
            m = mic_glyph(scale=1.1).move_to([-5.4, yp, 0])
            wk = tag_box("audio thread", "worklet", None, S.WHITE, width=2.6, fill=0.04).move_to([-2.5, yp, 0])
            kn = knob().move_to([0.6, yp, 0])
            kl = mono("gain 0", 22, COST_C).next_to(kn, UP, buff=0.18)
            sp = speaker_glyph().scale(1.3).move_to([3.4, yp, 0])
            spl = sans("SPEAKERS", 20, S.GREY).next_to(sp, DOWN, buff=0.15)
            ml = sans("MIC", 20, S.GREY).next_to(m, DOWN, buff=0.15)
            a1 = Arrow(m.get_right(), wk.get_left(), buff=0.15, color=S.GREY, stroke_width=3)
            a2 = Arrow(wk.get_right(), kn.get_left(), buff=0.15, color=S.GREY, stroke_width=3)
            a3 = Arrow(kn.get_right(), sp.get_left(), buff=0.2, color=S.GREY, stroke_width=3)
            self.play(LaggedStart(FadeIn(VGroup(m, ml)), GrowArrow(a1), FadeIn(wk), GrowArrow(a2), FadeIn(kn),
                                  GrowArrow(a3), FadeIn(VGroup(sp, spl)), lag_ratio=0.25), run_time=2.0)
            self.play(Rotate(kn.ptr, angle=2 * PI / 3, about_point=kn[0].get_center()), FadeIn(kl), run_time=0.8)
            vo.wait_until("The worklet only runs")
            dot = Dot(m.get_right(), radius=0.08, color=CRATE_C)
            path = [m.get_right(), wk.get_center(), kn.get_center()]
            self.play(MoveAlongPath(dot, VMobject().set_points_as_corners(path)), run_time=1.2, rate_func=linear)
            self.play(dot.animate.move_to(sp.get_left()).set_opacity(0.15), run_time=0.8, rate_func=linear)
            self.remove(dot)
            mute = mark_x = VGroup(Line(UL * 0.18, DR * 0.18, color=ERR_C, stroke_width=5),
                                   Line(UR * 0.18, DL * 0.18, color=ERR_C, stroke_width=5)).next_to(sp, RIGHT, buff=0.15)
            why = serif("keeps the worklet running · you don't hear yourself", 24).move_to([-0.3, -0.25, 0])
            self.play(FadeIn(mute), FadeIn(why), run_time=0.6)
            vo.wait_until("That reason is")
            tg = inferred("why gain 0  (settle: Web Audio spec)").move_to([-0.3, -0.95, 0])
            self.play(FadeIn(tg), run_time=0.5)
            vo.wait_until("Also note")
            ec = VGroup(mono("echoCancellation: true", 24, QUESTION_C), serif("remember it for barge-in (S10)", 24, S.GREY)
                        ).arrange(RIGHT, buff=0.35).move_to([0, -1.95, 0])
            self.play(FadeIn(ec, shift=UP * 0.1), run_time=0.5)
            self.play(Indicate(ec[0], color=QUESTION_C), run_time=0.8)
            vo.wait_until("And the worklet")
            st = stamp("10-19", "Marco", "worklet unchanged since (git diff empty)", size=22).move_to([0, -2.95, 0])
            self.play(FadeIn(st, shift=UP * 0.1), run_time=0.6)

        # 8 ---------------------------------------------------------------- the meter
        with self.voiceover(SAY[7]) as vo:
            self.clear_stage([self.trk])
            self.set_tracker("/ws/voice")
            yl = -2.4
            m = mic_glyph(scale=0.9).move_to([-5.9, yl + 0.1, 0])
            wave = FunctionGraph(lambda x: yl + 0.5 * np.sin(9 * x) * np.exp(-2 * (x + 6.6) ** 2 / 0.6),
                                 x_range=[-6.6, -6.25], color=S.WHITE, stroke_width=3)
            line = double_line([-5.3, yl, 0], [3.7, yl, 0], LINE_C)
            lname = mono("/ws/voice", 22, LINE_C).move_to([-0.7, yl + 0.5, 0])
            nova = nova_ghost().move_to([5.15, yl, 0])
            self.play(FadeIn(m), Create(line), FadeIn(lname), FadeIn(nova), run_time=0.9)
            card = text_panel(["48,000 floats in  →  16,000 integers out", "16,000 / 512   = 31.25 crates/s",
                               "31.25 × 1,024  = 32,000 B/s", "500,000 / 32,000 ≈ 15.6 s waiting max"],
                              size=22, colors={1: CRATE_C, 2: CRATE_C})
            card.move_to([-1.9, 1.05, 0])
            mt = source_tag("measured", "arithmetic").next_to(card, UP, buff=0.15).align_to(card, LEFT)
            meter = VGroup(mono("31.25", 48, CRATE_C), sans("CRATES / S", 20, S.GREY), mono("32,000", 48, CRATE_C),
                           sans("BYTES / S", 20, S.GREY)).arrange(DOWN, buff=0.1).move_to([4.6, 1.05, 0])
            mbg = SurroundingRectangle(meter, buff=0.25, corner_radius=0.12, color=CRATE_C, stroke_width=2)
            self.play(FadeIn(card.bg), FadeIn(card.rows[0]), FadeIn(mt), run_time=0.7)
            vo.wait_until("Sixteen thousand")
            self.play(FadeIn(card.rows[1]), run_time=0.5)
            self.play(FadeIn(meter[:2]), Create(mbg), run_time=0.5)
            self.stream([-5.1, yl, 0], [3.5, yl, 0], 5, 3.0)
            vo.wait_until("That is 32,000")
            self.play(FadeIn(card.rows[2]), FadeIn(meter[2:]), run_time=0.6)
            self.play(FadeIn(card.rows[3]), run_time=0.5)
            self.stream([-5.1, yl, 0], [3.5, yl, 0], 4, max(1.6, vo.remaining()))

        # 9 ---------------------------------------------------------------- ponder: you stop talking
        billed = ValueTracker(0)
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(card), FadeOut(mt), FadeOut(meter), FadeOut(mbg), run_time=0.5)
            flat = Line([-6.6, yl, 0], [-6.35, yl, 0], color=S.WHITE, stroke_width=3)
            hush = serif("you stop talking", 24, S.GREY).move_to([-4.6, yl - 0.75, 0])
            bill = always_redraw(lambda: mono(f"input billed: {int(billed.get_value())} crates", 20, COST_C)
                                 .next_to(nova, UP, buff=0.2).align_to([6.4, 0, 0], RIGHT))
            self.add(bill)
            self.play(FadeIn(flat), FadeIn(hush), run_time=0.5)
            self.stream([-5.1, yl, 0], [3.5, yl, 0], 6, max(2.0, vo.remaining()), flat=True, billed=billed, add_bill=6)
        card = pause_and_ponder(self, "You stop talking.\nHow many bytes a second leave your laptop?", seconds=8)

        # 10 --------------------------------------------------------------- answer: silence is streamed
        with self.voiceover(SAY[9]) as vo:
            self.play(FadeOut(card), run_time=0.4)
            ans = answer_card("Still ≈ 32 KB/s. Silence is streamed.\nNova bills input for the whole session.",
                              width=8.4, size=30)
            ans.move_to([0, 0.9, 0])
            tn = source_tag("notes", "TEAM_SETUP.md:659").next_to(ans, DOWN, buff=0.2)
            self.play(FadeIn(ans, scale=0.96), FadeIn(tn), run_time=0.7)
            self.stream([-5.1, yl, 0], [3.5, yl, 0], 10, max(2.0, vo.remaining() - 0.3), flat=True,
                        billed=billed, add_bill=10)
        bill.clear_updaters()
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=0.8)
        self.wait(0.2)
