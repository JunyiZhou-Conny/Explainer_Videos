"""S07 · Brain vs phone line (V-E3c BrainAndPhoneLines).

1. Through door 8765 (counter 3) a frame reaches the bridge, which hands it to one Python object: the brain,
   VoiceSession, and what it owns.
2. Four phone lines (providers) slide in; five plugs = the five abstract methods; a line with a missing socket
   is refused (abstract base class).
3. The registry: a phone book PROVIDERS, looked up by CAREONEX_VOICE_PROVIDER (default nova); lazy import.
4. Nova vs fake table; the two comparison lines; Conny's fake provider stamp.
5. Ponder P3 (8 s).
6. Answer: the fake line plugs into the sockets, everything above stays real; the mock guard.
7. Preflight: laptop CLI checks credentials, the bridge skips it (SSO users have no credentials file).
8. 10-18: two commits; session.py 635 -> 263, voice_session.py 0 -> 476.
9. Quick check q6: the bridge resamples for OpenAI.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, LIB_C, LINE_C, NARRATION, NOVA_C, QUESTION_C, WEB_C, WHO_C, answer_card, chip,
                    crate, door, mono, quick_check, sans, serif, source_tag, stamp, sticky, tag_box)
from common import tracker as _tracker

SAY = NARRATION["S07"]
FAKE_C = S.GREY


def tracker(active=None):
    """The episode tracker, nudged down into the safe area (top edge y <= 3.6)."""
    return _tracker(active).shift(DOWN * 0.24)


def arrow(a, b, color=S.GREY, stroke=3):
    return Arrow(a, b, buff=0.05, color=color, stroke_width=stroke, tip_length=0.15,
                 max_tip_length_to_length_ratio=0.3)


def tick(color=CRATE_C, size=0.26):
    return VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(
        [[-0.5, 0, 0], [-0.15, -0.38, 0], [0.5, 0.42, 0]]).scale_to_fit_width(size)


def cross(color=ERR_C, size=0.22):
    h = size / 2
    return VGroup(Line([-h, -h, 0], [h, h, 0], color=color, stroke_width=5),
                  Line([-h, h, 0], [h, -h, 0], color=color, stroke_width=5))


def ref(s):
    return mono(s, 20, S.GREY)


def phone_line(name, wire, color=LIB_C, width=5.6, dashed=False, sockets=5):
    """A phone line (provider) box: tag + class name + its wire, five sockets on its left edge."""
    nm = mono(name, 22)
    head = VGroup(sans("FAKE", 20, FAKE_C), nm).arrange(RIGHT, buff=0.2) if dashed else VGroup(nm)
    w = serif(wire, 20, S.GREY)
    inner = VGroup(head, w).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    r = RoundedRectangle(width=width, height=inner.height + 0.24, corner_radius=0.1, stroke_color=color,
                         stroke_width=2).set_fill(color, 0.06)
    if dashed:
        r = DashedVMobject(r, num_dashes=40).set_stroke(FAKE_C, 2)
    inner.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.45)
    socks = VGroup(*[Dot(radius=0.045, color=S.GREY) for _ in range(sockets)]).arrange(DOWN, buff=0.06)
    socks.move_to(r.get_left() + RIGHT * 0.2)
    g = VGroup(r, inner, socks)
    g.box, g.socks = r, socks
    return g


class BrainAndPhoneLines(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.trk = tracker("bridge")

        # 1 ---------------------------------------------------------------- door, bridge, one object
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.5)
            d = door("8765", height=0.9).move_to([-5.4, 0.3, 0])
            ctr = VGroup(sans("COUNTER 3", 20, LINE_C), mono("/ws/voice", 20, LINE_C)).arrange(DOWN, buff=0.06)
            ctr.next_to(d, UP, buff=0.2)
            br = tag_box("process", "server.py", "the bridge", S.BLUE, width=2.8).move_to([-1.8, 0.3, 0])
            obj = tag_box("one python object", "?", None, LIB_C, width=3.9).move_to([3.4, 0.3, 0])
            self.play(FadeIn(d), FadeIn(ctr), run_time=0.5)
            self.play(FadeIn(br), run_time=0.5)
            ys = d[0].get_center()[1]
            for _ in range(2):
                c = crate(side=0.3).move_to([-6.4, ys, 0])
                self.play(FadeIn(c, run_time=0.1))
                self.play(c.animate(rate_func=linear).move_to(br.frame.get_left() + RIGHT * 0.2), run_time=0.7)
                self.remove(c)
            vo.wait_until("The bridge hands every frame")
            a = arrow(br.frame.get_right(), obj.frame.get_left(), LIB_C)
            self.play(FadeIn(obj), GrowArrow(a), run_time=0.6)
            for _ in range(3):
                c = crate(side=0.3).move_to(br.frame.get_right())
                self.play(c.animate(rate_func=linear).move_to(obj.frame.get_left() + LEFT * 0.25), run_time=0.5)
                self.remove(c)
            vo.wait_until("one brain, many phone lines")
            motto = serif("one brain, many phone lines", 40, QUESTION_C).move_to([0, -2.0, 0])
            self.play(FadeIn(motto, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("The brain is Voice Session")
            self.play(*[FadeOut(m) for m in [d, ctr, br, obj, a, motto]], run_time=0.5)
            bf = RoundedRectangle(width=3.7, height=5.4, corner_radius=0.16, stroke_color=LIB_C,
                                  stroke_width=3).set_fill(LIB_C, 0.08).move_to([-4.65, -0.05, 0])
            bt = VGroup(sans("THE BRAIN", 20, LIB_C), mono("VoiceSession", 24)).arrange(DOWN, buff=0.06,
                                                                                        aligned_edge=LEFT)
            bt.next_to(bf.get_corner(UL), DR, buff=0.2)
            self.play(FadeIn(bf), FadeIn(bt), run_time=0.6)
            vo.wait_until("It owns everything")
            owned = [("transcripts", True), ("tool_calls", True), ("audio_queue", True), ("barge_in", True),
                     ("intake rules", False), ("language", False), ("close()", True)]
            items = VGroup(*[chip(t, LIB_C, size=20, mono_font=m, fill=0.1) for t, m in owned])
            items.arrange(DOWN, buff=0.13, aligned_edge=LEFT).next_to(bt, DOWN, buff=0.25, aligned_edge=LEFT)
            src = ref("voice_session.py").next_to(bf, DOWN, buff=0.1)
            anchors = ["the transcript", "the list of tool calls", "the audio queue", "the barge-in flag",
                       "the intake rules", "the language", "and how to close"]
            self.play(FadeIn(src), run_time=0.3)
            for it, an in zip(items, anchors):
                vo.wait_until(an)
                self.play(FadeIn(it, shift=RIGHT * 0.1), run_time=0.35)
        brain = VGroup(bf, bt, items)

        # 2 ---------------------------------------------------------------- phone lines and five sockets
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(src), run_time=0.3)
            hdr = VGroup(sans("PROVIDERS", 20, LIB_C), serif("(the docs say “backend”)", 20, S.GREY)
                         ).arrange(RIGHT, buff=0.15).move_to([3.7, 2.6, 0])
            specs = [("NovaSonicSession", "Bedrock bidirectional stream", LIB_C, False),
                     ("OpenAIRealtimeSession", "a WebSocket to OpenAI", LIB_C, False),
                     ("ElevenLabsSession", "a WebSocket to ElevenLabs", LIB_C, False),
                     ("FakeSession", "no model: scripted in-process", FAKE_C, True)]
            lines = VGroup(*[phone_line(n, w, c, dashed=dsh) for n, w, c, dsh in specs])
            lines.arrange(DOWN, buff=0.17).move_to([3.7, 0.4, 0])
            self.play(FadeIn(hdr), LaggedStart(*[FadeIn(l, shift=LEFT * 0.4) for l in lines], lag_ratio=0.2),
                      run_time=1.4)
            vo.wait_until("It must provide five things")
            plugs = ["start", "start_audio", "send_audio", "_send_tool_result", "_close_transport"]
            pch = VGroup(*[chip(p, LINE_C, size=20, fill=0.12) for p in plugs]).arrange(DOWN, buff=0.22)
            pch.move_to([-1.15, 0.4, 0])
            wires = VGroup(*[Line(bf.get_right() + UP * (pc.get_center()[1] - bf.get_center()[1]),
                                  pc.get_left(), color=LINE_C, stroke_width=2) for pc in pch])
            anchors = ["start,", "open the audio", "send audio", "send a tool result", "and hang up"]
            for k, (pc, w, an) in enumerate(zip(pch, wires, anchors)):
                vo.wait_until(an)
                self.play(Create(w), FadeIn(pc, shift=RIGHT * 0.1),
                          *[l.socks[k].animate.set_color(CRATE_C).scale(1.4) for l in lines], run_time=0.4)
            fan = VGroup(*[Line(pch.get_right() + RIGHT * 0.05, l.box.get_left(), color=LINE_C, stroke_width=1.5,
                                stroke_opacity=0.6) for l in lines])
            self.play(Create(fan), run_time=0.5)
            vo.wait_until("Python's abstract base class")
            ghost = phone_line("MissingSession", "four sockets only", ERR_C, sockets=4).move_to([3.7, -2.55, 0])
            self.play(FadeIn(ghost, shift=UP * 0.15), run_time=0.5)
            x = cross(size=0.5).move_to(ghost.box.get_right() + LEFT * 0.5)
            err = mono("TypeError: can't instantiate", 20, ERR_C).next_to(ghost, DOWN, buff=0.1)
            abc = ref("voice_session.py:76-94 · @abstractmethod × 5").move_to([-2.75, -3.25, 0])
            self.play(Create(x), FadeIn(err), FadeIn(abc), ghost.box.animate.set_stroke(opacity=0.4), run_time=0.7)

        # 3 ---------------------------------------------------------------- the registry, lazy import
        with self.voiceover(SAY[2]) as vo:
            self.clear_stage([self.trk])
            book_rows = [('"nova"', "→ …nova_sonic : NovaSonicSession"),
                         ('"fake"', "→ …fake : FakeSession"),
                         ("…", "→ OpenAIRealtimeSession"),
                         ("…", "→ ElevenLabsSession")]
            rows = VGroup(*[VGroup(mono(k, 22, QUESTION_C if i < 2 else S.GREY), mono(v, 20))
                            .arrange(RIGHT, buff=0.2) for i, (k, v) in enumerate(book_rows)])
            for r in rows:
                r[1].move_to(r[0].get_right() + RIGHT * 0.2, aligned_edge=LEFT)
            rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            for r in rows:
                r[1].align_to(rows[0][1], LEFT)
            rows[2][1].align_to(rows[0][1], LEFT)
            bh = VGroup(sans("PHONE BOOK", 20, LIB_C), mono("PROVIDERS", 26)).arrange(RIGHT, buff=0.25)
            binner = VGroup(bh, rows).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            bbg = SurroundingRectangle(binner, buff=0.25, corner_radius=0.12, color=LIB_C, stroke_width=2)
            book = VGroup(bbg, binner).move_to([-2.4, 0.2, 0])
            self.play(FadeIn(book), run_time=0.8)
            vo.wait_until("looked up by name")
            st = sticky("CAREONEX_VOICE_PROVIDER", "nova (default)", size=20).move_to([-2.4, 2.25, 0])
            self.play(FadeIn(st, shift=DOWN * 0.15), run_time=0.5)
            vo.wait_until("and the default is Nova")
            hl = SurroundingRectangle(rows[0], color=QUESTION_C, buff=0.08, stroke_width=2.5)
            self.play(Create(hl), run_time=0.5)
            shelf_names = ["NovaSonicSession", "FakeSession", "OpenAIRealtimeSession", "ElevenLabsSession"]
            mods = VGroup(*[chip(n, S.GREY, size=20, fill=0.05) for n in shelf_names]).arrange(DOWN, buff=0.18,
                                                                                               aligned_edge=LEFT)
            mods.move_to([4.15, 0.75, 0])
            sl = Line(mods.get_corner(DL) + DOWN * 0.15 + LEFT * 0.1, mods.get_corner(DR) + DOWN * 0.15 + RIGHT * 0.1,
                      color=S.GREY, stroke_width=4)
            shl = sans("MODULES ON THE SHELF", 20, S.GREY).next_to(mods, UP, buff=0.2)
            self.play(FadeIn(mods), Create(sl), FadeIn(shl), run_time=0.6)
            vo.wait_until("A module is imported only")
            tray = DashedVMobject(RoundedRectangle(width=4.2, height=0.85, corner_radius=0.1), num_dashes=36
                                  ).set_stroke(CRATE_C, 2).move_to([4.15, -2.1, 0])
            trl = mono("importlib.import_module", 20, CRATE_C).next_to(tray, DOWN, buff=0.1)
            self.play(FadeIn(tray), FadeIn(trl), run_time=0.4)
            self.play(mods[0].animate.move_to(tray).set_color(CRATE_C), run_time=0.9)
            self.play(mods[0].bg.animate.set_fill(CRATE_C, 0.3), run_time=0.3)
            vo.wait_until("so the OpenAI library")
            nl = serif("never loaded for a Nova call", 22, S.GREY).next_to(sl, DOWN, buff=0.15)
            self.play(mods[2].animate.set_opacity(0.4), FadeIn(nl), run_time=0.6)
            lz = ref("providers/__init__.py:19-28").move_to([-2.4, -2.9, 0])
            self.play(FadeIn(lz), run_time=0.4)

        # 4 ---------------------------------------------------------------- Nova vs fake table
        with self.voiceover(SAY[3]) as vo:
            self.clear_stage([self.trk])
            data = [("line to the model", "Bedrock bidirectional\nstream", "none: scripted\nin-process"),
                    ("in / out rate", "16 / 24 kHz", "16 / 16 kHz"),
                    ("“please run a tool”", "toolUse", "scripted, but the lookup\nis a REAL HTTP call"),
                    ("barge-in signal", '{ "interrupted" : true }', "—")]
            cw = [3.3, 4.4, 4.2]
            xs = [-6.4, -6.4 + cw[0], -6.4 + cw[0] + cw[1]]
            hdrs = [sans("", 20), sans("NOVA (DEFAULT)", 20, NOVA_C), sans("FAKE (MOCK MODE, CI)", 20, S.WHITE)]
            y0 = 2.35
            tbl = VGroup()
            for x, h in zip(xs, hdrs):
                h.move_to([x + 0.15, y0, 0], aligned_edge=LEFT)
                tbl.add(h)
            cells = []
            y = y0 - 0.55
            for lab, nv, fk in data:
                c0 = serif(lab, 22, S.GREY)
                c1 = mono(nv, 20) if nv.startswith("{") or nv == "toolUse" else serif(nv, 22)
                c2 = serif(fk, 22)
                rh = max(c.height for c in (c0, c1, c2)) + 0.3
                row = VGroup()
                for x, c in zip(xs, (c0, c1, c2)):
                    c.move_to([x + 0.15, y - rh / 2, 0], aligned_edge=LEFT)
                    row.add(c)
                sep = Line([-6.4, y, 0], [5.5, y, 0], color=S.GREY_DARK, stroke_width=1.5)
                cells.append(VGroup(sep, row))
                y -= rh
            bottom = Line([-6.4, y, 0], [5.5, y, 0], color=S.GREY_DARK, stroke_width=1.5)
            self.play(FadeIn(tbl), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.25), Create(bottom), run_time=1.6)
            vo.wait_until("OpenAI and Eleven Labs")
            more = serif("two more lines for comparisons: OpenAI Realtime, ElevenLabs", 22, S.GREY)
            more.move_to([-6.4, y - 0.35, 0], aligned_edge=LEFT)
            same = chip("same prompt · same tools · only the model changes", S.GREY, size=20, mono_font=False, fill=0.05)
            same.next_to(more, DOWN, buff=0.15).align_to(more, LEFT)
            self.play(FadeIn(more), run_time=0.5)
            self.play(FadeIn(same), run_time=0.4)
            vo.wait_until("But the line that matters")
            fcol = SurroundingRectangle(VGroup(hdrs[2], *[c[1][2] for c in cells]), color=QUESTION_C, buff=0.12,
                                        stroke_width=2.5)
            st = stamp("11-23", "Conny", "fake provider (eacd413)").move_to([2.2, -3.2, 0])
            self.play(Create(fcol), FadeIn(st), run_time=0.7)
            vo.wait_until("It has no model at all")
            self.play(Indicate(cells[0][1][2], color=QUESTION_C), run_time=0.8)
            vo.wait_until("Yet its lookup")
            real = cells[2][1][2]
            self.play(real.animate.set_color(CRATE_C), Flash(real.get_right() + RIGHT * 0.1, color=CRATE_C),
                      run_time=0.8)

        # 5 ---------------------------------------------------------------- ponder P3
        with self.voiceover(SAY[4]) as vo:
            self.clear_stage([self.trk])
        card = pause_and_ponder(self, "CI has no AWS credentials.\nHow can a robot still click through a whole voice call?",
                                seconds=8)

        # 6 ---------------------------------------------------------------- answer: swap the phone line
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(card), run_time=0.5)
            layers = [("bridge", "server.py"), ("brain", "VoiceSession"), ("tools", "lookup · intake · language"),
                      ("lookup", "real HTTP call to retrieve")]
            stack = VGroup()
            for tg, nm in layers:
                t = sans(tg.upper(), 20, LIB_C)
                n = mono(nm, 20) if " " not in nm else serif(nm, 22)
                inner = VGroup(t, n).arrange(RIGHT, buff=0.25)
                r = RoundedRectangle(width=6.0, height=0.62, corner_radius=0.1, stroke_color=LIB_C,
                                     stroke_width=2).set_fill(LIB_C, 0.06)
                inner.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.2)
                g = VGroup(r, inner)
                g.box = r
                stack.add(g)
            stack.arrange(DOWN, buff=0.12).move_to([-3.1, 1.25, 0])
            sockets = VGroup(*[Dot(radius=0.06, color=CRATE_C) for _ in range(5)]).arrange(RIGHT, buff=0.9)
            sockets.next_to(stack, DOWN, buff=0.35)
            nova = phone_line("NovaSonicSession", "Bedrock stream", LIB_C, width=6.0).next_to(sockets, DOWN, buff=0.2)
            fake = phone_line("FakeSession", "scripted in-process", FAKE_C, width=6.0, dashed=True)
            fake.move_to(nova).shift(DOWN * 1.6)
            self.play(FadeIn(stack), FadeIn(sockets), FadeIn(nova), run_time=0.7)
            vo.wait_until("The registry swaps")
            self.add(fake)
            fake.set_opacity(0)
            self.play(nova.animate.shift(RIGHT * 7.0).set_opacity(0), run_time=0.8)
            self.remove(nova)
            fake.set_opacity(1)
            fake.shift(DOWN * 0.0)
            self.play(fake.animate.move_to(sockets.get_center() + DOWN * (0.2 + fake.height / 2 + 0.06)), run_time=0.8)
            self.play(*[s.animate.scale(1.5) for s in sockets], rate_func=there_and_back, run_time=0.5)
            vo.wait_until("Everything above it")
            reals = VGroup()
            for g in stack:
                r = sans("REAL", 20, CRATE_C).next_to(g.box, RIGHT, buff=0.15)
                reals.add(r)
            self.play(LaggedStart(*[AnimationGroup(g.box.animate.set_stroke(CRATE_C, 3), FadeIn(r))
                                    for g, r in zip(stack, reals)], lag_ratio=0.35), run_time=2.0)
            vo.wait_until("And a guard")
            gt = VGroup(sans("MOCK GUARD", 20, ERR_C), ref("server.py:210-211")).arrange(DOWN, buff=0.08,
                                                                                         aligned_edge=LEFT)
            gs = sticky("CAREONEX_MOCK", "1", size=20)
            g1 = VGroup(mono("provider = nova", 20), cross(size=0.24)).arrange(RIGHT, buff=0.2)
            g2 = serif("refuses to start", 22, ERR_C)
            g3 = VGroup(mono("provider = fake", 20), tick()).arrange(RIGHT, buff=0.2)
            gi = VGroup(gt, gs, g1, g2, g3).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            gb = SurroundingRectangle(gi, buff=0.25, corner_radius=0.12, color=ERR_C, stroke_width=2)
            guard = VGroup(gb, gi).move_to([4.4, 0.3, 0])
            self.play(FadeIn(guard, shift=LEFT * 0.2), run_time=0.8)

        # 7 ---------------------------------------------------------------- preflight on two hosts
        with self.voiceover(SAY[6]) as vo:
            self.clear_stage([self.trk])

            def host(title, steps):
                t = sans(title, 20, S.WHITE)
                rows = VGroup(*[chip(s, c, size=20, mono_font=False, fill=0.08) for s, c in steps])
                rows.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
                inner = VGroup(t, rows).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
                r = RoundedRectangle(width=5.9, height=4.4, corner_radius=0.14, stroke_color=S.GREY,
                                     stroke_width=2)
                inner.move_to(r).align_to(r, UP + LEFT).shift(DOWN * 0.25 + RIGHT * 0.3)
                g = VGroup(r, inner)
                g.rows = rows
                return g
            cli = host("LAPTOP COMMAND LINE", [("1 · check credentials", S.WHITE), ("2 · dial Nova", NOVA_C)])
            brg = host("THE BRIDGE (BROWSER CALLS)", [("1 · skip preflight", S.GREY), ("2 · dial Nova", NOVA_C)])
            VGroup(cli, brg).arrange(RIGHT, buff=0.5).move_to([0, 0.25, 0])
            self.play(FadeIn(cli), FadeIn(brg), run_time=0.7)
            vo.wait_until("The laptop command line")
            tok = Dot(radius=0.12, color=QUESTION_C).next_to(cli.rows[0], LEFT, buff=0.12)
            self.play(FadeIn(tok), run_time=0.2)
            ck = tick().next_to(cli.rows[0], RIGHT, buff=0.2)
            self.play(Create(ck), run_time=0.4)
            self.play(tok.animate.next_to(cli.rows[1], LEFT, buff=0.12), run_time=0.5)
            vo.wait_until("The bridge skips")
            tok2 = Dot(radius=0.12, color=QUESTION_C).next_to(brg.rows[0], LEFT, buff=0.12)
            self.play(FadeIn(tok2), run_time=0.2)
            sk = arrow(brg.rows[0].get_right() + RIGHT * 0.15, brg.rows[1].get_right() + RIGHT * 0.15, S.GREY)
            self.play(GrowArrow(sk), tok2.animate.next_to(brg.rows[1], LEFT, buff=0.12), run_time=0.6)
            vo.wait_until("because SSO users")
            why = VGroup(VGroup(mono("~/.aws/config", 20), tick(size=0.22)).arrange(RIGHT, buff=0.15),
                         VGroup(mono("~/.aws/credentials", 20), cross(size=0.2)).arrange(RIGHT, buff=0.15)
                         ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            why.next_to(brg.rows[1], DOWN, buff=0.35).align_to(brg.rows[1], LEFT)
            wl = serif("SSO users:", 20, S.GREY).next_to(why, UP, buff=0.06).align_to(why, LEFT)
            why2 = VGroup(wl, why)
            why2.next_to(brg.rows[1], DOWN, buff=0.25).align_to(brg.rows[1], LEFT)
            self.play(FadeIn(why2), run_time=0.6)
            vo.wait_until("The real check")
            rc = chip("the real check happens when Nova starts (S08)", NOVA_C, size=20, mono_font=False, fill=0.1)
            rc.move_to([0, -2.6, 0])
            rf = ref("server.py:198-213").next_to(rc, DOWN, buff=0.1)
            self.play(FadeIn(rc, shift=UP * 0.1), FadeIn(rf), run_time=0.6)

        # 8 ---------------------------------------------------------------- 10-18: two commits, the brain moved out
        with self.voiceover(SAY[7]) as vo:
            self.clear_stage([self.trk])
            day = mono("10-18", 30, WHO_C["Conny"]).move_to([-5.6, 2.25, 0])
            lane = Line([-4.8, 2.25, 0], [5.8, 2.25, 0], color=WHO_C["Conny"], stroke_width=3)
            self.play(FadeIn(day), Create(lane), run_time=0.6)
            vo.wait_until("The first made the registry")
            m1 = stamp("10-18", "Conny", "registry (f830a56)").move_to([-2.7, 1.55, 0])
            self.play(FadeIn(m1, scale=0.9), run_time=0.5)
            vo.wait_until("The second pulled")
            m2 = stamp("10-18", "Conny", "VoiceSession (191fb7e)").move_to([3.2, 1.55, 0])
            self.play(FadeIn(m2, scale=0.9), run_time=0.5)
            unit = 6.0 / 635
            x0 = -1.7
            l1 = mono("nova_sonic/session.py", 22).move_to([x0 - 0.2, 0.55, 0], aligned_edge=RIGHT)
            l2 = mono("voice_session.py", 22).move_to([x0 - 0.2, -0.75, 0], aligned_edge=RIGHT)
            v1 = ValueTracker(635)
            v2 = ValueTracker(0.01)
            b1 = always_redraw(lambda: Rectangle(width=max(0.01, v1.get_value() * unit), height=0.5, stroke_width=0)
                               .set_fill(NOVA_C, 0.8).move_to([x0, 0.55, 0], aligned_edge=LEFT))
            b2 = always_redraw(lambda: Rectangle(width=max(0.01, v2.get_value() * unit), height=0.5, stroke_width=0)
                               .set_fill(LIB_C, 0.8).move_to([x0, -0.75, 0], aligned_edge=LEFT))
            n1 = always_redraw(lambda: mono(f"{int(round(v1.get_value()))} lines", 22)
                               .next_to(b1, RIGHT, buff=0.15))
            n2 = always_redraw(lambda: mono(f"{int(round(v2.get_value()))} lines", 22)
                               .next_to(b2, RIGHT, buff=0.15))
            self.play(FadeIn(l1), FadeIn(l2), FadeIn(b1), FadeIn(n1), FadeIn(b2), FadeIn(n2), run_time=0.5)
            vo.wait_until("the Nova file shrank")
            ghost = Rectangle(width=635 * unit, height=0.5, stroke_color=NOVA_C, stroke_width=1.5).set_fill(opacity=0)
            ghost.move_to([x0, 0.55, 0], aligned_edge=LEFT)
            self.add(ghost)
            self.play(v1.animate.set_value(263), run_time=1.4)
            vo.wait_until("and the new Voice Session")
            self.play(v2.animate.set_value(476), run_time=1.4)
            for m in (b1, b2, n1, n2):
                m.clear_updaters()
            cap = serif("the brain moved out of the phone line", 28, QUESTION_C).move_to([0, -2.1, 0])
            tg = source_tag("measured", "git show --numstat").move_to([0, -2.9, 0])
            self.play(FadeIn(cap), FadeIn(tg), run_time=0.6)

        # 9 ---------------------------------------------------------------- quick check q6
        with self.voiceover(SAY[8]) as vo:
            self.clear_stage([self.trk])
            q = quick_check("The browser always sends 16 kHz.\nWhat happens for OpenAI (24 kHz)?", width=8.0)
            q.move_to([0, 1.8, 0])
            self.play(FadeIn(q, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("It resamples")
            a = answer_card("The bridge resamples each frame first.", width=8.0)
            a.next_to(q, DOWN, buff=0.3)
            rf = ref("server.py:305-307").next_to(a, DOWN, buff=0.1)
            self.play(FadeIn(a, shift=UP * 0.1), FadeIn(rf), run_time=0.5)
            yA = -1.55
            c16 = VGroup(crate(side=0.36), mono("16 kHz", 20, CRATE_C)).arrange(DOWN, buff=0.1).move_to([-5.2, yA, 0])
            rs = chip("resample", QUESTION_C, size=22, mono_font=False, fill=0.15).move_to([-1.6, yA, 0])
            oa = chip("OpenAI · 24 kHz", LIB_C, size=20, mono_font=False).move_to([3.6, yA, 0])
            ar1 = arrow(c16.get_right(), rs.get_left())
            ar2 = arrow(rs.get_right(), oa.get_left())
            self.play(FadeIn(c16), FadeIn(rs), FadeIn(oa), GrowArrow(ar1), GrowArrow(ar2), run_time=0.6)
            mv = crate(side=0.36).move_to(c16[0])
            self.play(mv.animate.move_to(rs), run_time=0.5)
            self.play(mv.animate.stretch(1.5, 0).move_to(oa.get_left() + LEFT * 0.5), run_time=0.6)
            vo.wait_until("For Nova and the fake")
            nf = chip("Nova · fake: 16 kHz in, no resampling", S.GREY, size=20, mono_font=False, fill=0.05)
            nf.move_to([0, -2.7, 0])
            self.play(FadeIn(nf), run_time=0.5)
        self.wait(1.0)
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=0.9)
        self.wait(0.2)
