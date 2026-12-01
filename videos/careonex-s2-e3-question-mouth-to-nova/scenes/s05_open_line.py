"""S05 · Opening the line: what Start does, step by step.

1. Sequence diagram, lanes page | bridge | Nova (ghosted): (1) GET /api/status "is anyone home?" with the RED branch,
   (2) getMic() permission bubble (illustration).
2. (3) pill Connecting, new WebSocket(...), binaryType, a 20 s stopwatch starts.
3. (4) the handshake: Origin, the bouncer, 101 Switching Protocols; the PINK line opens; E1 chip.
4. (5) status, start provider (Nova lane lights, "S08 opens this box"), ready; (6) stopwatch stops, I'm listening.
5. The measured exchange (23 ms, mock) and Nova's version (24000 highlighted).
6. "ready is a contract": nova 24 kHz · fake 16 kHz · openai 24 kHz; app.js:210.
7. The stopwatch: READY_TIMEOUT_MS = 20000; a stuck "Connecting..." page struck RED; Marco 11-27.
8. The lower belt: AudioBuffers laid back to back on the AudioContext clock, first 55 ms ahead; orb pulses.
9. Ponder P2; 10. answer: 0.6 s at 440 Hz -> 0.4 s at 660 Hz; 11. quick check q4.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, LINE_C, NARRATION, NOVA_C, QUESTION_C, WEB_C, answer_card, chip, crate,
                    double_line, inferred, mono, quick_check, sans, serif, source_tag, stamp, strike, terminal,
                    text_panel)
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


SAY = NARRATION["S05"]
NB = " "
AMBER = S.GOLD
PAGE_C = S.WHITE
XP, XB, XN = -5.5, -2.5, 0.5     # lanes
PX = 3.85                        # centre of the right-hand detail panel


def nb(lines):
    return [NB * (len(s) - len(s.lstrip(" "))) + s.lstrip(" ") for s in lines]


def stopwatch(radius=0.32, label="20 s"):
    face = Circle(radius=radius, stroke_color=S.WHITE, stroke_width=3).set_fill(S.BG, 1)
    knobm = Rectangle(width=0.12, height=0.1, stroke_width=0).set_fill(S.WHITE, 1).next_to(face, UP, buff=0)
    ang = ValueTracker(0)
    hand = always_redraw(lambda: Line(face.get_center(),
                                      face.get_center() + rotate_vector(UP * radius * 0.8, -ang.get_value()),
                                      color=QUESTION_C, stroke_width=4))
    lab = mono(label, 20, S.WHITE).next_to(face, DOWN, buff=0.08)
    g = VGroup(face, knobm, hand, lab)
    g.ang, g.hand, g.face = ang, hand, face
    return g


def pill(text, color):
    return chip(text, color, size=22, mono_font=False, fill=0.3)


def mic_small(color=S.WHITE):
    cap = RoundedRectangle(width=0.26, height=0.44, corner_radius=0.13, stroke_color=color, stroke_width=3)
    cup = Arc(radius=0.22, start_angle=PI, angle=PI, stroke_color=color, stroke_width=3).move_to(cap.get_bottom() + DOWN * 0.04)
    stem = Line(cup.get_bottom(), cup.get_bottom() + DOWN * 0.15, color=color, stroke_width=3)
    return VGroup(cap, cup, stem)


def step_arrow(x0, x1, y, label, color=S.WHITE, dashed=False, size=20, above=True, maxw=None):
    a = Arrow([x0, y, 0], [x1, y, 0], buff=0.05, color=color, stroke_width=3, tip_length=0.16,
              max_tip_length_to_length_ratio=0.2)
    if dashed:
        a = DashedLine([x0, y, 0], [x1, y, 0], color=color, dash_length=0.1).add_tip(tip_length=0.16)
    lab = mono(label, size, color)
    maxw = maxw or abs(x1 - x0) - 0.1
    if lab.width > maxw:
        lab.scale_to_fit_width(maxw)
    lab.next_to(a, UP if above else DOWN, buff=0.06)
    return VGroup(a, lab)


def wave_bar(width, cycles, color, height=0.5):
    return FunctionGraph(lambda x: height / 2 * np.sin(2 * PI * cycles * (x / width)), x_range=[0, width],
                         color=color, stroke_width=3)


class OpeningTheLine(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def swap_panel(self, new, run_time=0.6):
        old = getattr(self, "panel", None)
        anims = [FadeIn(new, shift=LEFT * 0.15)]
        if old is not None:
            anims.insert(0, FadeOut(old))
        self.play(*anims, run_time=run_time)
        self.panel = new

    def construct(self):
        self.trk = tracker("/ws/voice")
        self.panel = None

        # 1 ---------------------------------------------------------------- (1) is anyone home? (2) the mic
        with self.voiceover(SAY[0]) as vo:
            heads = VGroup(chip("page", PAGE_C, size=22, fill=0.1).move_to([XP, 2.7, 0]),
                           chip("bridge", WEB_C, size=22, fill=0.15).move_to([XB, 2.7, 0]),
                           chip("Nova", NOVA_C, size=22, fill=0.05).move_to([XN, 2.7, 0]))
            heads[2].bg.set_stroke(opacity=0.4)
            heads[2].label.set_opacity(0.4)
            lanes = VGroup(*[DashedLine([x, 2.35, 0], [x, -3.35, 0], color=S.GREY_DARK, dash_length=0.12)
                             for x in (XP, XB, XN)])
            lanes[2].set_opacity(0.4)
            self.play(FadeIn(self.trk), FadeIn(heads), Create(lanes), run_time=1.0)
            src = mono("app.js:191-193", 20, S.GREY).move_to([PX, 2.7, 0])
            self.play(FadeIn(src), run_time=0.3)
            vo.wait_until("First, the page asks")
            s1 = step_arrow(XP, XB, 2.0, "① GET /api/status")
            s1b = step_arrow(XB, XP, 1.7, "200 · ready", S.GREY, dashed=True, above=False)
            home = serif("“is anyone home?”", 30, QUESTION_C)
            self.play(GrowArrow(s1[0]), FadeIn(s1[1]), run_time=0.7)
            p1 = VGroup(home).move_to([PX, 1.6, 0])
            self.swap_panel(p1)
            vo.wait_until("If not")
            nope = VGroup(sans("IF NOT", 20, ERR_C), serif("The local server is not running…", 24, ERR_C)
                          ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            mic = mic_small(S.GREY)
            cross = VGroup(Line(UL * 0.3, DR * 0.3, color=ERR_C, stroke_width=5),
                           Line(UR * 0.3, DL * 0.3, color=ERR_C, stroke_width=5)).move_to(mic)
            nomic = VGroup(VGroup(mic, cross), serif("no microphone prompt", 24, S.GREY)).arrange(RIGHT, buff=0.25)
            red = VGroup(nope, nomic).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            rbg = SurroundingRectangle(red, buff=0.22, corner_radius=0.1, color=ERR_C, stroke_width=2)
            redc = VGroup(rbg, red).move_to([PX, -0.1, 0])
            self.play(FadeIn(redc, shift=DOWN * 0.15), run_time=0.7)
            self.wait(1.0)
            self.play(Create(s1b[0]), FadeIn(s1b[1]), run_time=0.6)
            vo.wait_until("Only then")
            loop = CurvedArrow([XP + 0.05, 1.0, 0], [XP + 0.05, 0.7, 0], angle=-PI * 1.2, color=S.WHITE,
                               stroke_width=3, tip_length=0.14)
            l2 = mono("② getMic()", 20).next_to(loop, RIGHT, buff=0.12)
            bub_t = VGroup(serif("localhost:8765 wants to", 22), serif("use your microphone", 22))
            bub_t.arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            b1 = chip("Block", S.GREY, size=20, mono_font=False, fill=0.1)
            b2 = chip("Allow", WEB_C, size=20, mono_font=False, fill=0.35)
            btns = VGroup(b1, b2).arrange(RIGHT, buff=0.2)
            bub_in = VGroup(VGroup(mic_small(S.WHITE).scale(0.8), bub_t).arrange(RIGHT, buff=0.25), btns
                            ).arrange(DOWN, buff=0.25, aligned_edge=RIGHT)
            bub = VGroup(SurroundingRectangle(bub_in, buff=0.22, corner_radius=0.12, color=S.WHITE, stroke_width=2)
                         .set_fill(S.GREY_DARKER, 1), bub_in)
            ill = chip("illustration", S.GREY, size=20, mono_font=False, fill=0.05)
            p2 = VGroup(bub, ill).arrange(DOWN, buff=0.2).move_to([PX, 0.6, 0])
            self.play(Create(loop), FadeIn(l2), FadeOut(redc), run_time=0.7)
            self.swap_panel(p2)

        # 2 ---------------------------------------------------------------- (3) Connecting + stopwatch
        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("Next, the pill")
            pl = pill("Connecting", AMBER)
            p3 = VGroup(pl).move_to([PX, 1.9, 0])
            self.swap_panel(p3, run_time=0.5)
            vo.wait_until("and the page opens")
            s3 = step_arrow(XP, XB, 0.0, "③ new WebSocket")
            code = code_lines(["new WebSocket(", NB * 2 + "'ws://localhost:8765/ws/voice')",
                               "binaryType = 'arraybuffer'"], header="app.js:197-203", size=20)
            code.next_to(pl, DOWN, buff=0.3).set_x(PX - 0.3)
            self.play(GrowArrow(s3[0]), FadeIn(s3[1]), FadeIn(code), run_time=0.8)
            self.panel = VGroup(pl, code)
            vo.wait_until("At the same moment")
            sw = stopwatch().move_to([-6.15, 0.25, 0])
            self.add(sw)
            self.play(FadeIn(sw), run_time=0.4)
            self.play(sw.ang.animate(rate_func=linear).increment_value(1.2 * vo.remaining()), run_time=vo.remaining())

        # 3 ---------------------------------------------------------------- (4) the handshake
        with self.voiceover(SAY[2]) as vo:
            req = text_panel(["GET /ws/voice HTTP/1.1", "Upgrade: websocket", "Origin: http://localhost:8765"],
                             size=20, colors={2: QUESTION_C})
            req.move_to([PX, 1.2, 0])
            s4 = step_arrow(XP, XB, -0.75, "④ HTTP + Upgrade")
            self.play(GrowArrow(s4[0]), FadeIn(s4[1]), sw.ang.animate.increment_value(1.0), run_time=0.8)
            self.swap_panel(req)
            vo.wait_until("The bouncer checks")
            bouncer = VGroup(sans("BOUNCER", 20, S.WHITE), serif("Origin allowed?", 24)).arrange(RIGHT, buff=0.25)
            ok = VMobject(stroke_color=CRATE_C, stroke_width=6).set_points_as_corners(
                [[-0.5, 0, 0], [-0.15, -0.38, 0], [0.5, 0.42, 0]]).scale_to_fit_width(0.3)
            brow = VGroup(bouncer, ok).arrange(RIGHT, buff=0.25).next_to(req, DOWN, buff=0.3)
            e1 = chip("foreign page: 403 at handshake · E1", S.GREY, size=20, mono_font=False, fill=0.05)
            e1.next_to(brow, DOWN, buff=0.3).set_x(PX)
            if e1.width > 5.4:
                e1.scale_to_fit_width(5.4)
            self.play(FadeIn(bouncer), sw.ang.animate.increment_value(0.6), run_time=0.6)
            self.play(Create(ok), FadeIn(e1), sw.ang.animate.increment_value(0.6), run_time=0.6)
            self.panel = VGroup(req, brow, e1)
            vo.wait_until("and the answer is 101")
            s4b = step_arrow(XB, XP, -1.05, "101 Switching Protocols", LINE_C, dashed=True, above=False,
                              maxw=4.0)
            self.play(Create(s4b[0]), FadeIn(s4b[1]), sw.ang.animate.increment_value(0.6), run_time=0.7)
            line = double_line([XP, -1.65, 0], [XB, -1.65, 0], LINE_C, width=4)
            self.play(Create(line), sw.ang.animate.increment_value(0.6), run_time=0.6)
            self.play(sw.ang.animate(rate_func=linear).increment_value(1.2 * vo.remaining()), run_time=vo.remaining())

        # 4 ---------------------------------------------------------------- (5) status, provider, ready (6)
        with self.voiceover(SAY[3]) as vo:
            vo.wait_until("Then the bridge builds")
            vs = chip("VoiceSession", WEB_C, size=20, fill=0.3).move_to([XB + 1.75, -1.75, 0])
            self.play(FadeIn(vs, scale=0.8), FadeOut(self.panel), sw.ang.animate.increment_value(0.6), run_time=0.6)
            self.panel = None
            vo.wait_until("sends a status note")
            s5 = step_arrow(XB, XP, -2.3, "⑤ status", S.GREY, above=True)
            self.play(GrowArrow(s5[0]), FadeIn(s5[1]), sw.ang.animate.increment_value(0.6), run_time=0.6)
            stat = note = text_panel(['{"type": "status",', ' "message": "Connecting to', '  the voice agent…"}'],
                                     size=20)
            note.move_to([PX, 1.6, 0])
            self.swap_panel(note, run_time=0.5)
            vo.wait_until("and starts the provider")
            sp = step_arrow(XB, XN, -2.55, "start", NOVA_C, above=False)
            self.play(heads[2].bg.animate.set_stroke(opacity=1).set_fill(opacity=0.15), heads[2].label.animate.set_opacity(1),
                      lanes[2].animate.set_opacity(1), GrowArrow(sp[0]),
                      FadeIn(sp[1]), sw.ang.animate.increment_value(0.6), run_time=0.7)
            s08 = chip("S08 opens this box", NOVA_C, size=20, mono_font=False, fill=0.08).next_to(heads[2], DOWN, buff=0.15)
            s08.set_x(XN + 0.6)
            self.play(FadeIn(s08), run_time=0.4)
            vo.wait_until("When the provider is up")
            rdy = step_arrow(XB, XP, -3.0, "⑤ ready", CRATE_C)
            self.play(GrowArrow(rdy[0]), FadeIn(rdy[1]), sw.ang.animate.increment_value(0.6), run_time=0.7)
            vo.wait_until("The page stops")
            sw.hand.clear_updaters()
            self.play(sw.face.animate.set_stroke(CRATE_C), run_time=0.3)
            lamps = VGroup()
            for t, lit in [("call alive", True), ("ready received", False), ("socket open", True),
                           ("bufferedAmount < 500,000", True)]:
                c = Circle(radius=0.13, stroke_color=CRATE_C if lit else S.GREY, stroke_width=2)
                c.set_fill(CRATE_C if lit else S.GREY_DARK, 1)
                lamps.add(VGroup(c, (mono if "<" in t else sans)(t, 20)).arrange(RIGHT, buff=0.2))
            lamps.arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            green = VGroup(pill("Connected", CRATE_C), serif("“I'm listening”", 28)).arrange(RIGHT, buff=0.3)
            p6 = VGroup(green, lamps).arrange(DOWN, buff=0.35).move_to([PX, 0.2, 0])
            six = mono("⑥", 24, CRATE_C).next_to(sw, DOWN, buff=0.15)
            self.swap_panel(p6, run_time=0.5)
            self.play(lamps[1][0].animate.set_fill(CRATE_C, 1).set_stroke(CRATE_C), FadeIn(six),
                      Flash(lamps[1][0], color=CRATE_C), run_time=0.7)

        # 5 ---------------------------------------------------------------- the measured exchange
        with self.voiceover(SAY[4]) as vo:
            self.clear_stage([self.trk])
            term = code_lines(["0.023s <- handshake ok (101)", '0.023s <- {"type": "status", …}',
                             '0.023s <- {"type": "ready",', '   "provider": "fake",', '   "knowledge_mode": "rag",',
                             '   "input_sample_rate": 16000,', '   "output_sample_rate": 16000}'],
                              size=20)
            term.rows = term.body
            term.move_to([-2.4, 0.9, 0])
            mt = VGroup(source_tag("measured"), sans("mock scratch run · checks/ws_mock_call.py", 20, S.GREY)
                        ).arrange(RIGHT, buff=0.25).next_to(term, UP, buff=0.12).align_to(term, LEFT)
            vo.wait_until("In mock mode")
            self.play(FadeIn(term), FadeIn(mt), run_time=0.8)
            big = VGroup(mono("23 ms", 56, CRATE_C), sans("MOCK MODE", 20, S.GREY)).arrange(DOWN, buff=0.12)
            big.move_to([4.5, 1.8, 0])
            self.play(FadeIn(big, scale=1.2), run_time=0.6)
            vo.wait_until("With Nova")
            nv = VGroup(mono("1–3 s", 44, NOVA_C), sans("NOVA · app.js:13 comment", 20, S.GREY)).arrange(DOWN, buff=0.12)
            nv.move_to([4.5, 0.1, 0])
            self.play(FadeIn(nv, scale=1.2), run_time=0.6)
            vo.wait_until("Now look at ready")
            hl = SurroundingRectangle(VGroup(*term.rows[2:7]), color=QUESTION_C, buff=0.1, stroke_width=2)
            self.play(Create(hl), run_time=0.6)
            vo.wait_until("It carries")
            self.play(term.rows[3].animate.set_color(QUESTION_C), term.rows[5].animate.set_color(QUESTION_C),
                      term.rows[6].animate.set_color(QUESTION_C), run_time=0.6)
            vo.wait_until("The fake says")
            self.play(Indicate(term.rows[6], color=CRATE_C, scale_factor=1.08), run_time=0.8)
            vo.wait_until("Nova would say")
            novap = text_panel(['"provider": "nova",', '"output_sample_rate": 24000'], size=22, colors={1: NOVA_C},
                               border=NOVA_C)
            novap.move_to([-2.4, -2.45, 0])
            nl = VGroup(sans("NOVA'S READY", 20, NOVA_C), source_tag("code", "config.py:13-14")
                        ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).next_to(novap, RIGHT, buff=0.35)
            self.play(FadeIn(novap, shift=UP * 0.15), FadeIn(nl), run_time=0.7)
            self.play(Indicate(novap.rows[1], color=NOVA_C, scale_factor=1.08), run_time=0.8)

        # 6 ---------------------------------------------------------------- ready is a contract
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage([self.trk])
            ttl = serif("ready is a contract", 40).move_to([0, 2.45, 0])
            ttl[0:5].set_color(CRATE_C)
            self.play(FadeIn(ttl), run_time=0.6)
            rows = [("nova", "24,000", NOVA_C), ("fake", "16,000", S.GREY), ("openai", "24,000", WEB_C)]
            envs = VGroup()
            for name, rate, c in rows:
                t = mono(f'"provider": "{name}" · output {rate}', 22)
                bg = SurroundingRectangle(t, buff=0.16, corner_radius=0.08, color=c, stroke_width=2)
                envs.add(VGroup(bg, t))
            envs.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            if envs.width > 6.3:
                envs.scale_to_fit_width(6.3)
            envs.move_to([-2.9, 0.5, 0])
            page = RoundedRectangle(width=2.6, height=2.0, corner_radius=0.14, stroke_color=PAGE_C, stroke_width=3)
            page.move_to([3.9, 0.5, 0])
            pg_l = sans("THE PAGE", 20, S.GREY).next_to(page, UP, buff=0.1)
            rate_t = mono("? Hz", 30, QUESTION_C).move_to(page)
            self.play(FadeIn(page), FadeIn(pg_l), FadeIn(rate_t), run_time=0.6)
            vo.wait_until("It tells the page")
            code = code_lines(["state.playbackRate =", NB * 2 + "Number(msg.output_sample_rate) || 24000"],
                              header="app.js:210", size=22)
            code.move_to([0, -2.4, 0])
            self.play(FadeIn(code), run_time=0.6)
            vo.wait_until("The same page")
            for (name, rate, c), e in zip(rows, envs):
                ghost = e.copy()
                self.play(FadeIn(e, shift=RIGHT * 0.2), run_time=0.4)
                self.play(ghost.animate.scale(0.4).move_to(page).set_opacity(0), run_time=0.5)
                self.remove(ghost)
                self.play(Transform(rate_t, mono(f"{rate} Hz", 30, c).move_to(page)), run_time=0.4)

        # 7 ---------------------------------------------------------------- the 20-second stopwatch
        with self.voiceover(SAY[6]) as vo:
            self.clear_stage([self.trk])
            code = code_lines(["READY_TIMEOUT_MS=20000"], header="app.js:13-15", size=26)
            code.move_to([0, 2.2, 0])
            self.play(FadeIn(code), run_time=0.6)
            vo.wait_until("A stuck provider")
            ghost = RoundedRectangle(width=4.2, height=2.3, corner_radius=0.14, stroke_color=S.GREY, stroke_width=2)
            ghost.move_to([-3.4, -0.6, 0])
            gp = pill("Connecting…", AMBER).move_to(ghost).shift(UP * 0.5)
            spin = Arc(radius=0.25, angle=TAU * 0.7, stroke_color=AMBER, stroke_width=4).move_to(ghost).shift(DOWN * 0.4)
            before = sans("BEFORE", 20, S.GREY).next_to(ghost, UP, buff=0.12).align_to(ghost, LEFT)
            fore = serif("forever", 26, S.GREY).next_to(ghost, DOWN, buff=0.15)
            self.play(FadeIn(ghost), FadeIn(gp), FadeIn(spin), FadeIn(before), run_time=0.6)
            self.play(Rotate(spin, -TAU * 1.5), FadeIn(fore), run_time=1.4, rate_func=linear)
            x = strike(ghost, ERR_C)
            x2 = Line(ghost.get_corner(UL), ghost.get_corner(DR), color=ERR_C, stroke_width=5)
            self.play(Create(x2), Rotate(spin, -TAU * 0.5), run_time=0.6)
            vo.wait_until("Marco's 20-second")
            sw = stopwatch(0.5, "20 s").move_to([1.2, -0.35, 0])
            self.add(sw)
            self.play(FadeIn(sw), run_time=0.4)
            self.play(sw.ang.animate.set_value(TAU), run_time=1.4)
            sw.hand.clear_updaters()
            errb = VGroup(pill("Unavailable", ERR_C), serif("Could not connect to the voice provider…", 22, ERR_C)
                          ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            errb.move_to([2.9, -1.6, 0])
            if errb.get_right()[0] > 6.4:
                errb.shift(LEFT * (errb.get_right()[0] - 6.4))
            st = stamp("11-27", "Marco", "fa6dae7", size=22).move_to([2.9, -2.75, 0])
            self.play(FadeIn(errb, shift=LEFT * 0.15), FadeIn(st), run_time=0.7)

        # 8 ---------------------------------------------------------------- the lower belt: playing a reply
        with self.voiceover(SAY[7]) as vo:
            self.clear_stage([self.trk])
            yr = -0.6
            u = 0.85                                     # scene units per 100 ms
            x_now = -5.0
            ruler = Line([-5.6, yr, 0], [6.1, yr, 0], color=S.GREY, stroke_width=3)
            rl = sans("AUDIOCONTEXT CLOCK", 20, S.GREY).next_to(ruler, DOWN, buff=0.4).align_to(ruler, LEFT)
            ticks = VGroup(*[Line([x_now + u * k, yr - 0.1, 0], [x_now + u * k, yr + 0.1, 0], color=S.GREY,
                                  stroke_width=2) for k in range(0, 13)])
            tl = VGroup(*[mono(f"+{k / 10:.1f} s", 20, S.GREY).next_to(ticks[k], DOWN, buff=0.1) for k in (5, 10)])
            nowm = Line([x_now, yr - 0.3, 0], [x_now, yr + 1.25, 0], color=QUESTION_C, stroke_width=4)
            nowl = mono("now", 20, QUESTION_C).next_to(nowm, UP, buff=0.08)
            self.play(Create(ruler), FadeIn(ticks), FadeIn(tl), FadeIn(rl), Create(nowm), FadeIn(nowl), run_time=0.9)
            orb = Circle(radius=0.38, stroke_color=CRATE_C, stroke_width=3).set_fill(CRATE_C, 0.15).move_to([5.3, 2.15, 0])
            orbl = sans("ORB", 20, S.GREY).next_to(orb, LEFT, buff=0.15)
            self.play(FadeIn(orb), FadeIn(orbl), run_time=0.4)
            vo.wait_until("Each binary frame")
            blocks = VGroup()
            start = x_now + 0.55 * u
            for i in range(6):
                fr = crate(side=0.3).move_to([6.2, 1.35, 0])
                blk = Rectangle(width=u, height=0.6, stroke_color=CRATE_C, stroke_width=2).set_fill(CRATE_C, 0.35)
                blk.move_to([start + u * (i + 0.5), yr + 0.32, 0])
                blocks.add(blk)
                if i == 0:
                    lab = VGroup(mono("binary frame", 20, CRATE_C)).next_to(fr, LEFT, buff=0.2)
                    self.play(FadeIn(fr, shift=LEFT * 0.3), FadeIn(lab), run_time=0.5)
                    ab = VGroup(mono("AudioBuffer", 22), mono("16 kHz (mock) / 24 kHz (Nova)", 20, S.GREY)
                                ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([0.4, 1.95, 0])
                    self.play(FadeIn(ab), fr.animate.move_to([3.0, 1.35, 0]), run_time=0.7)
                    vo.wait_until("It is scheduled")
                    self.play(ReplacementTransform(fr, blk), FadeOut(lab), run_time=0.7)
                    gap = VGroup(Line([x_now, yr + 0.72, 0], [start, yr + 0.72, 0], color=QUESTION_C, stroke_width=3),
                                 mono("55 ms", 20, QUESTION_C).next_to([start, yr + 0.95, 0], RIGHT, buff=0.1))
                else:
                    self.play(FadeIn(fr, shift=LEFT * 0.3), run_time=0.2)
                    self.play(ReplacementTransform(fr, blk), run_time=0.45)
            btb = serif("back to back: no gaps, no clicks", 26).move_to([-3.3, 1.3, 0])
            self.play(FadeIn(btb), run_time=0.5)
            code = code_lines(["state.playbackAt=Math.max(state.playbackAt,", "    state.context.currentTime+.055);",
                               "src.start(state.playbackAt);", "state.playbackAt+=count/state.playbackRate;"],
                              header="app.js:141-142", size=20, reformatted=True)
            code.move_to([1.0, -2.55, 0])
            self.play(FadeIn(code), run_time=0.5)
            vo.wait_until("The first one goes")
            self.play(FadeIn(gap), run_time=0.5)
            vo.wait_until("and that reason is")
            tg = inferred("why 55 ms: never schedule in the past").move_to([-2.6, 2.75, 0])
            if tg.get_left()[0] < -6.4:
                tg.shift(RIGHT * (-6.4 - tg.get_left()[0]))
            self.play(FadeIn(tg), run_time=0.5)
            vo.wait_until("While buffers sit")
            spk = sans("SPEAKING", 22, CRATE_C).next_to(orb, DOWN, buff=0.15)
            self.play(FadeIn(spk), run_time=0.3)
            end_x = start + 6 * u
            dur = max(1.5, vo.remaining() - 0.2)
            pulses = Succession(*[orb.animate(rate_func=there_and_back, run_time=0.5).scale(1.25)
                                  for _ in range(int(dur / 0.5))])
            self.play(VGroup(nowm, nowl).animate(rate_func=linear).shift(RIGHT * (end_x - x_now)), pulses,
                      run_time=dur)

        # 9 ---------------------------------------------------------------- ponder P2
        with self.voiceover(SAY[8]) as vo:
            self.wait(0.1)
        card = pause_and_ponder(self, "The page hard-codes 24,000 and you run just demo.\nWhat does the beep sound like?",
                                seconds=8)

        # 10 --------------------------------------------------------------- answer: faster and higher
        with self.voiceover(SAY[9]) as vo:
            self.clear_stage([self.trk], run_time=0.5)
            head = serif("Faster and higher", 40, QUESTION_C).move_to([0, 2.45, 0])
            self.play(FadeIn(head), run_time=0.5)
            vo.wait_until("The fake sends")
            w1 = wave_bar(6.0, 9, CRATE_C).move_to([-0.6, 1.1, 0])
            b1 = Rectangle(width=6.0, height=0.7, stroke_color=CRATE_C, stroke_width=2).move_to(w1)
            l1 = VGroup(mono("0.6 s · 440 Hz", 24, CRATE_C), sans("RIGHT: 16 kHz AT 16 kHz", 20, S.GREY)
                        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(b1, RIGHT, buff=0.3)
            self.play(Create(b1), Create(w1), FadeIn(l1), run_time=1.0)
            vo.wait_until("Played at 24,000")
            w2 = w1.copy()
            b2 = b1.copy()
            grp = VGroup(b2, w2)
            self.add(grp)
            self.play(grp.animate.stretch(4.0 / 6.0, 0).move_to([-1.6, -0.55, 0]).set_color(ERR_C), run_time=1.0)
            b2.set_stroke(ERR_C)
            l2 = VGroup(mono("0.4 s · 660 Hz", 24, ERR_C), sans("WRONG: 16 kHz AT 24 kHz", 20, S.GREY)
                        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(b2, RIGHT, buff=0.3)
            semi = chip("≈ 7 semitones up", ERR_C, size=24, mono_font=False, fill=0.1).move_to([3.2, -1.65, 0])
            self.play(FadeIn(l2), run_time=0.5)
            self.play(FadeIn(semi), run_time=0.5)
            tags = VGroup(source_tag("code", "fake.py:18, 25-28"), source_tag("measured", "12 × log2(24/16) ≈ 7.0")
                          ).arrange(RIGHT, buff=0.5).move_to([0, -2.6, 0])
            self.play(FadeIn(tags), run_time=0.5)
            vo.wait_until("That is why")
            why = serif("That is why ready carries the rate.", 28, CRATE_C).move_to([0, -3.25, 0])
            self.play(FadeIn(why), run_time=0.5)

        # 11 --------------------------------------------------------------- quick check q4
        with self.voiceover(SAY[10]) as vo:
            self.clear_stage([self.trk], run_time=0.5)
            q = quick_check("What does the page do with\nknowledge_mode from ready?", width=9.0)
            q.move_to([0, 1.0, 0])
            self.play(FadeIn(q, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("Nothing.")
            a = answer_card("Nothing. The ready handler reads only\nprovider and output_sample_rate (app.js:210).",
                            width=9.0, size=28)
            a.next_to(q, DOWN, buff=0.4)
            self.play(FadeIn(a, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("The rag mode on")
            fromst = serif("the “rag mode” on the provider line came from /api/status (S03)", 22, S.GREY)
            fromst.next_to(a, DOWN, buff=0.3)
            if fromst.width > 11.5:
                fromst.scale_to_fit_width(11.5)
            self.play(FadeIn(fromst), run_time=0.5)
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=0.8)
        self.wait(0.2)
