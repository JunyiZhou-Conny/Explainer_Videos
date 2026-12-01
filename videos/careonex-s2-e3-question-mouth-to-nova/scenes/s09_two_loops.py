"""S09 · Two loops and a poll (V-E3d TwoLoopsAndAPoll).

1. The receive loop: each frame passes three checks, goes to session.send_audio; a stop note ends the loop.
2. asyncio (one cook, several pots); stream_speech carries crates from audio_queue to the WebSocket.
3. stream_updates: a lighthouse sweeping every 0.12 s over three lists, sending notes for anything new.
4. The Nova reader (voice package): audio -> queue, text -> lists, toolUse -> a tool task. Four cooks.
5. The arrow that is not there: the voice package never calls the bridge; three hosts poll it.
6. asyncio.Lock as a turnstile.
7. Ponder P4: a lookup between two sweeps.
8. Only `finished`; the page and the fake's 0.4 s pause.
9. The real mock call on the timeline (MEASURED), audio overtakes the note.
10. Quick check q9 (INFERRED).
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, GUESS, LIB_C, LINE_C, NARRATION, NOVA_C, QUESTION_C, WEB_C, answer_card, chip,
                    crate, mono, quick_check, sans, serif, source_tag, stamp, tag_box)
from common import tracker as _tracker

SAY = NARRATION["S09"]
NOTE = S.WHITE

Y_SPEECH, Y_RECV, Y_UPD, Y_READ = 1.85, 0.65, -0.55, -1.95
X_SOCK = -3.45


def tracker(active=None):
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


def note(w=0.36, h=0.26):
    return Rectangle(width=w, height=h, stroke_color=NOTE, stroke_width=1.5).set_fill(NOTE, 0.85)


def lane_label(name, sub, y, color):
    n = mono(name, 22, color)
    s_ = serif(sub, 20, S.GREY)
    g = VGroup(n, s_).arrange(DOWN, buff=0.05, aligned_edge=LEFT).move_to([-6.4, y, 0], aligned_edge=LEFT)
    return g


def lane_line(y, x0=X_SOCK + 0.15, x1=6.4):
    return Line([x0, y, 0], [x1, y, 0], color=S.GREY_DARK, stroke_width=1.5)


def lighthouse(color=QUESTION_C):
    body = Polygon([-0.16, -0.3, 0], [0.16, -0.3, 0], [0.09, 0.2, 0], [-0.09, 0.2, 0], stroke_color=color,
                   stroke_width=2).set_fill(color, 0.3)
    lamp = Dot(radius=0.08, color=color).move_to([0, 0.28, 0])
    return VGroup(body, lamp)


class TwoLoopsAndAPoll(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.trk = tracker("bridge")

        # 1 ---------------------------------------------------------------- receive loop
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.5)
            ttl = VGroup(sans("INSIDE WEB", 20, WEB_C), mono("server.py · the bridge", 20, S.GREY)
                         ).arrange(RIGHT, buff=0.2).move_to([-6.4, 2.62, 0], aligned_edge=LEFT)
            sock = VGroup(Line([X_SOCK - 0.06, 2.3, 0], [X_SOCK - 0.06, -1.05, 0], color=LINE_C, stroke_width=4),
                          Line([X_SOCK + 0.06, 2.3, 0], [X_SOCK + 0.06, -1.05, 0], color=LINE_C, stroke_width=4))
            sl = mono("/ws/voice", 20, LINE_C).rotate(PI / 2).next_to(sock, LEFT, buff=0.08)
            self.play(FadeIn(ttl), Create(sock), FadeIn(sl), run_time=0.6)
            vo.wait_until("The main one receives")
            lr = lane_label("receive loop", "the main job", Y_RECV, WEB_C)
            ll = lane_line(Y_RECV)
            gates = VGroup(*[chip(t, S.WHITE, size=20, mono_font=False, fill=0.05)
                             for t in ("not empty", "≤ 65,536 bytes", "even # bytes")])
            for g, x in zip(gates, (-2.15, 0.0, 2.2)):
                g.move_to([x, Y_RECV, 0])
            sa = chip("session.send_audio", LIB_C, size=20, fill=0.12).move_to([4.95, Y_RECV, 0])
            self.play(FadeIn(lr), Create(ll), FadeIn(sa), run_time=0.6)
            vo.wait_until("Each frame is checked")
            for g, an in zip(gates, ["not empty", "not too big", "and an even number"]):
                vo.wait_until(an)
                self.play(FadeIn(g, scale=0.9), run_time=0.35)
            two = serif("2 bytes per sample", 20, S.GREY).next_to(gates[2], DOWN, buff=0.15)
            self.play(FadeIn(two), run_time=0.3)
            vo.wait_until("Then it goes to")
            cs = [crate(side=0.26).move_to([X_SOCK + 0.3, Y_RECV + 0.3, 0]) for _ in range(4)]
            path_x = [-2.15, 0.0, 2.2, 3.4]
            anims = []
            for c in cs:
                steps = [FadeIn(c, run_time=0.1)] + [c.animate(rate_func=linear, run_time=0.35).move_to([x, Y_RECV + 0.4, 0])
                                                     for x in path_x] + [FadeOut(c, run_time=0.1)]
                anims.append(Succession(*steps))
            self.play(LaggedStart(*anims, lag_ratio=0.25), run_time=2.6)
            vo.wait_until("A stop note")
            st = VGroup(note(0.7, 0.36), mono("stop", 20, S.BG)).move_to([X_SOCK + 0.5, Y_RECV + 0.4, 0])
            st[1].move_to(st[0])
            self.play(FadeIn(st), run_time=0.2)
            self.play(st.animate(rate_func=linear).move_to([3.4, Y_RECV + 0.4, 0]), run_time=1.0)
            endb = Line([3.75, Y_RECV + 0.3, 0], [3.75, Y_RECV - 0.3, 0], color=S.WHITE, stroke_width=5)
            rf = ref("server.py:295-311").move_to([0, -3.3, 0])
            self.play(Create(endb), FadeOut(st), FadeIn(rf), run_time=0.4)
            self.play(FadeOut(endb), run_time=0.3)

        # 2 ---------------------------------------------------------------- one cook; stream_speech
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(rf), FadeOut(two), run_time=0.3)
            lsp = lane_label("stream_speech", "reply audio out", Y_SPEECH, CRATE_C)
            lsl = lane_line(Y_SPEECH)
            hatch = VGroup(Rectangle(width=1.1, height=0.62, stroke_color=CRATE_C, stroke_width=2.5).set_fill(CRATE_C, 0.05),
                           mono("audio_queue", 20, CRATE_C))
            hatch.move_to([5.1, Y_SPEECH, 0])
            hatch[1].next_to(hatch[0], DOWN, buff=0.06)
            vo.wait_until("All of these jobs share")
            cook = Dot(radius=0.13, color=QUESTION_C).move_to([-1.0, Y_RECV + 0.42, 0])
            self.play(FadeIn(cook, scale=0.5), run_time=0.3)
            vo.wait_until("That is async")
            gl = VGroup(sans("ASYNCIO", 20, QUESTION_C), serif("one worker juggles everything · one cook, several pots", 22)
                        ).arrange(RIGHT, buff=0.25)
            glb = VGroup(SurroundingRectangle(gl, buff=0.15, corner_radius=0.1, color=QUESTION_C, stroke_width=2), gl)
            glb.move_to([0.7, -2.2, 0])
            self.play(FadeIn(glb), run_time=0.5)
            vo.wait_until("The second job")
            self.play(FadeIn(lsp), Create(lsl), FadeIn(hatch), run_time=0.6)
            self.play(cook.animate.move_to([4.3, Y_SPEECH + 0.42, 0]), run_time=0.6)
            vo.wait_until("It waits at the audio queue")
            dial = chip("waits ≤ 0.07 s", S.WHITE, size=20, mono_font=False, fill=0.05).move_to([1.6, Y_SPEECH + 0.05, 0])
            self.play(FadeIn(dial), run_time=0.4)
            vo.wait_until("and the moment a crate")
            for k in range(3):
                c = crate(side=0.26).move_to([5.1, Y_SPEECH + 0.9, 0])
                self.play(FadeIn(c, run_time=0.1))
                self.play(c.animate.move_to(hatch[0]), run_time=0.3)
                self.play(c.animate(rate_func=linear).move_to([X_SOCK + 0.25, Y_SPEECH, 0]),
                          cook.animate(rate_func=linear).move_to([X_SOCK + 0.25, Y_SPEECH + 0.35, 0]), run_time=0.8)
                self.remove(c)
                self.play(cook.animate.move_to([4.3, Y_SPEECH + 0.42, 0]), run_time=0.3)
            rf = ref("server.py:248-259").move_to([0.7, -3.15, 0])
            self.play(FadeIn(rf), run_time=0.3)

        # 3 ---------------------------------------------------------------- stream_updates: the lighthouse
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(glb), FadeOut(rf), run_time=0.4)
            lup = lane_label("stream_updates", "the lighthouse", Y_UPD, QUESTION_C)
            lul = lane_line(Y_UPD)
            lh = lighthouse().move_to([-2.6, Y_UPD, 0])
            lists = VGroup(*[chip(t, S.WHITE, size=20, fill=0.04) for t in ("transcripts", "tool_calls", "_intake_details")]
                           ).arrange(RIGHT, buff=0.15).move_to([2.75, Y_UPD, 0])
            wb = SurroundingRectangle(lists, buff=0.1, corner_radius=0.08, color=S.GREY, stroke_width=1.5)
            self.play(FadeIn(lup), Create(lul), FadeIn(lh), FadeIn(wb), FadeIn(lists), run_time=0.7)
            self.play(cook.animate.move_to(lh.get_center() + UP * 0.55), run_time=0.4)
            every = chip("every 0.12 s", QUESTION_C, size=20, mono_font=False, fill=0.08).move_to([-0.6, Y_UPD - 0.55, 0])
            self.play(FadeIn(every), run_time=0.3)
            vo.wait_until("Each sweep reads")
            lamp = lh[1].get_center()

            def sweep(send=False, item=None):
                beam = Line(lamp, lamp + RIGHT * 2.0 + UP * 0.35, color=QUESTION_C, stroke_width=3, stroke_opacity=0.7)
                self.add(beam)
                self.play(Rotate(beam, -0.35, about_point=lamp),
                          beam.animate.put_start_and_end_on(lamp, lists.get_right() + UP * 0.05), run_time=0.45)
                self.remove(beam)
                if item is not None:
                    self.play(Indicate(item, color=QUESTION_C), run_time=0.4)
                if send:
                    n = note().move_to(lh.get_center() + LEFT * 0.4)
                    self.play(FadeIn(n, run_time=0.1))
                    self.play(n.animate(rate_func=linear).move_to([X_SOCK + 0.25, Y_UPD, 0]), run_time=0.5)
                    self.remove(n)
            sweep()
            sweep(item=lists[0])
            vo.wait_until("and sends a note")
            sweep(send=True, item=lists[0])
            sweep(send=True, item=lists[1])
            rf = ref("server.py:261-293 · await asyncio.sleep(0.12)").move_to([0.4, -3.15, 0])
            self.play(FadeIn(rf), run_time=0.3)

        # 4 ---------------------------------------------------------------- the Nova reader
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(rf), FadeOut(every), run_time=0.3)
            div = DashedLine([-6.4, -1.3, 0], [6.4, -1.3, 0], color=LIB_C, dash_length=0.12, stroke_width=1.5)
            lrd = lane_label("Nova reader", "voice package · start()", Y_READ, LIB_C)
            ol = Line([6.4, Y_READ, 0], [0.6, Y_READ, 0], color=NOVA_C, stroke_width=4)
            unwrap = chip("base64 → bytes", LIB_C, size=20, mono_font=False, fill=0.1).move_to([3.0, Y_READ - 0.5, 0])
            vo.wait_until("The fourth job")
            self.play(Create(div), FadeIn(lrd), Create(ol), run_time=0.7)
            cook2 = Dot(radius=0.13, color=LIB_C).move_to([1.2, Y_READ + 0.35, 0])
            self.play(FadeIn(cook2, scale=0.5), run_time=0.3)
            vo.wait_until("It reads every event")
            self.play(FadeIn(unwrap), run_time=0.3)
            vo.wait_until("Audio is decoded")
            for _ in range(2):
                e = VGroup(note(0.42, 0.3), Square(0.13, stroke_width=0).set_fill(CRATE_C, 1)).move_to([6.2, Y_READ + 0.25, 0])
                e[1].move_to(e[0])
                self.play(FadeIn(e, run_time=0.1))
                self.play(e.animate(rate_func=linear).move_to([3.0, Y_READ + 0.25, 0]), run_time=0.5)
                c = crate(side=0.26).move_to(e)
                self.play(FadeOut(e[0]), FadeIn(c), run_time=0.2)
                self.remove(e)
                self.play(c.animate.move_to([5.1, Y_SPEECH, 0]), run_time=0.7)
                self.play(c.animate(rate_func=linear).move_to([X_SOCK + 0.25, Y_SPEECH, 0]),
                          cook.animate.move_to([X_SOCK + 0.25, Y_SPEECH + 0.35, 0]), run_time=0.6)
                self.remove(c)
            vo.wait_until("Text is appended")
            e = note(0.42, 0.3).move_to([6.2, Y_READ + 0.25, 0])
            self.play(FadeIn(e, run_time=0.1))
            self.play(e.animate(rate_func=linear).move_to([3.0, Y_READ + 0.25, 0]), run_time=0.5)
            self.play(e.animate.move_to(lists[0]).scale(0.5), run_time=0.6)
            self.play(FadeOut(e), Indicate(lists[0], color=QUESTION_C), run_time=0.4)
            vo.wait_until("A tool request")
            tu = chip("toolUse", NOVA_C, size=20, fill=0.25).move_to([5.6, Y_READ + 0.3, 0])
            tt = DashedVMobject(RoundedRectangle(width=2.5, height=0.5, corner_radius=0.08), num_dashes=30
                                ).set_stroke(NOVA_C, 2).move_to([-1.5, Y_READ, 0])
            ttl2 = serif("tool task · E4", 20, NOVA_C).move_to(tt)
            self.play(FadeIn(tu), run_time=0.2)
            self.play(tu.animate.move_to([-1.5, Y_READ, 0]).set_opacity(0), FadeIn(tt), FadeIn(ttl2), run_time=0.9)
            vo.wait_until("Four cooks")
            cooks = VGroup(*[Dot(radius=0.11, color=c) for c in (WEB_C, CRATE_C, QUESTION_C, LIB_C)])
            for d_, y in zip(cooks, (Y_RECV, Y_SPEECH, Y_UPD, Y_READ)):
                d_.move_to([-3.85, y + 0.28, 0])
            cap = serif("four cooks, one kitchen: three are the bridge's,\none belongs to the voice package", 22)
            cap.move_to([0.4, -3.05, 0])
            self.play(FadeOut(cook), FadeOut(cook2), LaggedStart(*[FadeIn(d_, scale=0.5) for d_ in cooks], lag_ratio=0.2),
                      FadeIn(cap), run_time=1.0)

        # 5 ---------------------------------------------------------------- the arrow that is not there
        with self.voiceover(SAY[4]) as vo:
            self.clear_stage([self.trk])
            vp = RoundedRectangle(width=4.4, height=3.6, corner_radius=0.14, stroke_color=LIB_C, stroke_width=2.5)
            vp.set_fill(LIB_C, 0.06).move_to([-4.0, 0.0, 0])
            vpt = VGroup(sans("VOICE PACKAGE", 20, LIB_C), mono("careonex_voice", 22)).arrange(DOWN, buff=0.05,
                                                                                             aligned_edge=LEFT)
            vpt.next_to(vp.get_corner(UL), DR, buff=0.2)
            its = VGroup(chip("transcripts", S.WHITE, size=20, fill=0.04), chip("tool_calls", S.WHITE, size=20, fill=0.04),
                         chip("audio_queue", CRATE_C, size=20, fill=0.08)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            its.next_to(vpt, DOWN, buff=0.3, aligned_edge=LEFT)
            ws = chip("WebSocket", LINE_C, size=22, fill=0.15).move_to([3.6, 2.3, 0])
            self.play(FadeIn(vp), FadeIn(vpt), FadeIn(its), FadeIn(ws), run_time=0.7)
            vo.wait_until("The voice package never calls")
            no = DashedLine(vp.get_corner(UR) + LEFT * 0.3, ws.get_left(), color=ERR_C, dash_length=0.12)
            x = cross(size=0.4).move_to(no.get_center())
            self.play(Create(no), run_time=0.6)
            self.play(Create(x), run_time=0.4)
            vo.wait_until("It only appends")
            self.play(LaggedStart(*[Indicate(i, color=QUESTION_C) for i in its], lag_ratio=0.3), run_time=1.2)
            hosts = VGroup(*[chip(t, c, size=22, mono_font=False, fill=0.08) for t, c in
                             (("bridge → browser", WEB_C), ("laptop command line", S.WHITE), ("smoke test", S.WHITE))])
            hosts.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([3.4, -0.4, 0])
            vo.wait_until("and the bridge polls")
            self.play(FadeIn(hosts[0]), run_time=0.3)
            pa = arrow(hosts[0].get_left(), vp.get_right() + UP * 0.1, WEB_C)
            pl = serif("polls", 20, WEB_C).next_to(pa, UP, buff=0.05)
            self.play(GrowArrow(pa), FadeIn(pl), run_time=0.5)
            vo.wait_until("That is why the same")
            more = VGroup(*[arrow(h.get_left(), vp.get_right() + DOWN * (0.4 + 0.4 * k), S.GREY)
                            for k, h in enumerate(hosts[1:])])
            self.play(FadeIn(hosts[1:]), LaggedStart(*[GrowArrow(a) for a in more], lag_ratio=0.3), run_time=0.9)
            stp = stamp("10-19", "Marco", "two loops and the 0.12 s poll in the first bridge").move_to([0, -2.9, 0])
            self.play(FadeIn(stp), run_time=0.5)

        # 6 ---------------------------------------------------------------- the lock: a turnstile
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage([self.trk])
            l1 = mono("stream_speech", 22, CRATE_C).move_to([-6.2, 1.2, 0], aligned_edge=LEFT)
            l2 = mono("stream_updates", 22, QUESTION_C).move_to([-6.2, -1.2, 0], aligned_edge=LEFT)
            ts = VGroup(Line([1.0, 0.55, 0], [1.0, -0.55, 0], color=S.WHITE, stroke_width=5),
                        Line([0.45, 0, 0], [1.55, 0, 0], color=S.WHITE, stroke_width=5))
            tl = mono("asyncio.Lock", 22).next_to(ts, UP, buff=0.3)
            sk = chip("WebSocket", LINE_C, size=22, fill=0.15).move_to([4.8, 0, 0])
            r1 = Line([-2.4, 1.2, 0], [0.2, 0.1, 0], color=S.GREY_DARK)
            r2 = Line([-2.4, -1.2, 0], [0.2, -0.1, 0], color=S.GREY_DARK)
            r3 = Line([1.8, 0, 0], sk.get_left(), color=S.GREY_DARK)
            vo.wait_until("Two jobs write")
            self.play(FadeIn(l1), FadeIn(l2), FadeIn(sk), Create(r1), Create(r2), Create(r3), run_time=0.6)
            vo.wait_until("so a lock")
            self.play(FadeIn(ts), FadeIn(tl), run_time=0.5)
            rf = ref("server.py:225-235").move_to([0, -2.9, 0])
            self.play(FadeIn(rf), run_time=0.3)
            vo.wait_until("A JSON note and an audio frame")
            for k in range(4):
                m = crate(side=0.28) if k % 2 == 0 else note()
                m.move_to([-2.4, 1.2 if k % 2 == 0 else -1.2, 0])
                self.play(FadeIn(m, run_time=0.1))
                self.play(m.animate.move_to([0.2, 0, 0]), run_time=0.4)
                self.play(m.animate.move_to([1.8, 0, 0]), Rotate(ts, PI / 2, about_point=[1.0, 0, 0]), run_time=0.35)
                self.play(m.animate(rate_func=linear).move_to(sk.get_left() + LEFT * 0.3), run_time=0.4)
                self.remove(m)
            one = serif("one frame through at a time", 24, QUESTION_C).move_to([1.0, -1.5, 0])
            self.play(FadeIn(one), run_time=0.4)

        # 7 ---------------------------------------------------------------- polling window
        x0, x1, tmax = -5.6, 5.6, 0.48

        def X(t):
            return x0 + (x1 - x0) * t / tmax
        with self.voiceover(SAY[6]) as vo:
            self.clear_stage([self.trk])
            ax = Line([x0, -0.8, 0], [x1 + 0.3, -0.8, 0], color=S.GREY, stroke_width=2)
            tks = VGroup()
            for k in range(5):
                t = 0.12 * k
                tk = VGroup(Line([X(t), -0.95, 0], [X(t), -0.65, 0], color=QUESTION_C if k else S.GREY, stroke_width=3),
                            mono(f"{t:.2f}", 20, S.GREY).move_to([X(t), -1.25, 0]))
                tks.add(tk)
            sw = sans("SWEEPS", 20, QUESTION_C).move_to([x0, -1.75, 0], aligned_edge=LEFT)
            self.play(Create(ax), FadeIn(tks), FadeIn(sw), run_time=0.6)
            ph = Line([X(0), -0.6, 0], [X(0), -0.15, 0], color=S.WHITE, stroke_width=3)
            self.add(ph)
            vo.wait_until("A lookup starts")
            self.play(ph.animate(rate_func=linear).move_to([X(0.31), -0.375, 0]), run_time=1.2)
            run = chip("tool · running", QUESTION_C, size=20, mono_font=False, fill=0.15).move_to([X(0.31) - 1.2, 1.1, 0])
            m1 = mono("0.31 s", 20, QUESTION_C).next_to(run, UP, buff=0.1)
            self.play(FadeIn(run), FadeIn(m1), run_time=0.4)
            self.play(ph.animate(rate_func=linear).move_to([X(0.33), -0.375, 0]), run_time=0.4)
            fin = chip("tool · finished", CRATE_C, size=20, mono_font=False, fill=0.15).move_to([X(0.33) + 1.3, 0.2, 0])
            m2 = mono("0.33 s", 20, CRATE_C).next_to(fin, DOWN, buff=0.1)
            self.play(FadeIn(fin), FadeIn(m2), run_time=0.4)
        tl_grp = VGroup(ax, tks, sw, ph, run, m1, fin, m2)
        self.play(FadeOut(tl_grp), run_time=0.4)
        card = pause_and_ponder(self, "A lookup starts and finishes between two polls.\nWhat does the page see?", seconds=8)

        # 8 ---------------------------------------------------------------- only finished
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(card), run_time=0.4)
            self.play(FadeIn(tl_grp), run_time=0.4)
            self.play(ph.animate(rate_func=linear).move_to([X(0.36), -0.375, 0]), run_time=0.5)
            self.play(Flash(tks[3][0].get_top(), color=QUESTION_C), run_time=0.5)
            page = VGroup(sans("THE PAGE SEES", 20, S.GREY),
                          chip("tool · finished", CRATE_C, size=22, mono_font=False, fill=0.2)).arrange(RIGHT, buff=0.25)
            page.move_to([0.6, 2.25, 0])
            self.play(FadeIn(page, shift=DOWN * 0.1), run.animate.set_opacity(0.3), m1.animate.set_opacity(0.3),
                      run_time=0.6)
            vo.wait_until("A poll can miss")
            miss = serif("the middle of the story was missed", 22, S.GREY).next_to(run, LEFT, buff=0.3)
            if miss.get_left()[0] < -6.4:
                miss.next_to(run, DOWN, buff=0.1)
            self.play(FadeIn(miss), run_time=0.5)
            vo.wait_until("That is why the page")
            self.play(FadeOut(VGroup(ax, tks, sw, ph, run, m1, fin, m2, miss)), page.animate.move_to([0, 2.25, 0]),
                      run_time=0.6)
            r1 = VGroup(ref("app.js:58-74"), serif("create the tool line from the first update that arrives", 22)
                        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            r1.move_to([-6.0, 0.9, 0], aligned_edge=LEFT)
            self.play(FadeIn(r1), run_time=0.5)
            vo.wait_until("and why the fake pauses")
            r2 = VGroup(ref("fake.py:22"), mono("LOOKUP_PAUSE_S = 0.4", 24, CRATE_C)).arrange(DOWN, buff=0.08,
                                                                                            aligned_edge=LEFT)
            r2.move_to([-6.0, -0.5, 0], aligned_edge=LEFT)
            bar = VGroup(Rectangle(width=0.4 / 0.12 * 0.8, height=0.3, stroke_width=0).set_fill(CRATE_C, 0.7))
            bar.next_to(r2, RIGHT, buff=0.5)
            bl = serif("longer than three sweeps", 20, S.GREY).next_to(bar, DOWN, buff=0.1)
            stp = stamp("11-23", "Marco", "tool line on first update (523571f)").move_to([0, -2.4, 0])
            self.play(FadeIn(r2), GrowFromEdge(bar, LEFT), FadeIn(bl), run_time=0.6)
            self.play(FadeIn(stp), run_time=0.4)

        # 9 ---------------------------------------------------------------- the real mock call
        a0, a1, tm = -5.8, 5.8, 1.2

        def T(t):
            return a0 + (a1 - a0) * t / tm
        with self.voiceover(SAY[8]) as vo:
            self.clear_stage([self.trk])
            ay = -0.15
            ax = Line([a0, ay, 0], [a1 + 0.2, ay, 0], color=S.GREY, stroke_width=2)
            lbl = VGroup(*[VGroup(Line([T(t), ay - 0.12, 0], [T(t), ay + 0.12, 0], color=S.GREY, stroke_width=2),
                                  mono(f"{t:.1f} s", 20, S.GREY).move_to([T(t), ay - 0.4, 0]))
                           for t in (0.0, 0.3, 0.6, 0.9, 1.2)])
            slow = chip("shown 10× slower", S.GREY, size=20, mono_font=False, fill=0.05).move_to([3.9, -3.2, 0])
            ms = source_tag("measured", "two runs, same order").move_to([-3.2, -3.2, 0])
            rowl = VGroup(sans("NOTES", 20, NOTE).move_to([a0, 2.3, 0], aligned_edge=LEFT),
                          sans("AUDIO OUT", 20, CRATE_C).move_to([a0, -1.15, 0], aligned_edge=LEFT),
                          sans("YOUR FRAMES IN", 20, WEB_C).move_to([a0, -2.05, 0], aligned_edge=LEFT))
            self.play(Create(ax), FadeIn(lbl), FadeIn(slow), FadeIn(ms), FadeIn(rowl), run_time=0.7)
            ready = chip("ready", NOTE, size=20, fill=0.1).move_to([T(0.02) + 0.45, 1.25, 0])
            ph = Line([T(0), ay - 0.0, 0], [T(0), 0.75, 0], color=S.WHITE, stroke_width=2)
            frames = VGroup(*[Square(0.12, stroke_width=0).set_fill(WEB_C, 0.8).move_to([T(t), -1.7, 0])
                              for t in [0.05 + 0.05 * k for k in range(23)]])
            for f in frames:
                f.set_opacity(0)

            def reveal(m):
                px = ph.get_center()[0]
                for f in m:
                    f.set_fill(opacity=0.8 if f.get_center()[0] <= px else 0)
            frames.add_updater(reveal)
            self.add(ph, frames)
            self.play(FadeIn(ready), run_time=0.4)
            vo.wait_until("At 0.63 seconds")
            self.play(ph.animate(rate_func=linear).move_to([T(0.63), ph.get_center()[1], 0]), run_time=1.2)
            n1 = VGroup(serif("your transcript", 22), serif("tool · running", 22, QUESTION_C)).arrange(DOWN, buff=0.06)
            n1b = VGroup(SurroundingRectangle(n1, buff=0.12, corner_radius=0.08, color=NOTE, stroke_width=1.5), n1)
            n1b.move_to([T(0.63), 1.25, 0])
            t1 = mono("0.63", 20, QUESTION_C).next_to(n1b, UP, buff=0.08)
            self.play(FadeIn(n1b, shift=DOWN * 0.1), FadeIn(t1), run_time=0.5)
            vo.wait_until("At 0.92")
            self.play(ph.animate(rate_func=linear).move_to([T(0.92), ph.get_center()[1], 0]), run_time=0.8)
            beeps = VGroup(*[crate(side=0.2) for _ in range(6)]).arrange(RIGHT, buff=0.05).move_to([T(0.92) + 0.2, -0.85, 0])
            bt = mono("6 × 3,200 bytes", 20, CRATE_C).next_to(beeps, DOWN, buff=0.12)
            self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.1) for b in beeps], lag_ratio=0.15), FadeIn(bt), run_time=0.8)
            vo.wait_until("Only at 0.99")
            self.play(ph.animate(rate_func=linear).move_to([T(0.99), ph.get_center()[1], 0]), run_time=0.6)
            n2 = VGroup(serif("answer text", 22), serif("tool · finished", 22, CRATE_C)).arrange(DOWN, buff=0.06)
            n2b = VGroup(SurroundingRectangle(n2, buff=0.12, corner_radius=0.08, color=NOTE, stroke_width=1.5), n2)
            n2b.move_to([T(0.99) + 0.75, 1.25, 0])
            t2 = mono("0.99", 20, CRATE_C).next_to(n2b, UP, buff=0.08)
            self.play(FadeIn(n2b, shift=DOWN * 0.1), FadeIn(t2), run_time=0.5)
            vo.wait_until("The audio overtook")
            cap = serif("audio didn't wait for the lighthouse", 26, QUESTION_C).move_to([-1.6, 2.35, 0])
            self.play(FadeIn(cap), Indicate(beeps, color=CRATE_C), run_time=0.8)
            frames.clear_updaters()

        # 10 --------------------------------------------------------------- quick check q9
        with self.voiceover(SAY[9]) as vo:
            self.clear_stage([self.trk])
            q = quick_check("In a real Nova call, do source cards beat the voice?", width=9.0)
            q.move_to([0, 1.8, 0])
            self.play(FadeIn(q, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("Probably yes.")
            a = answer_card("Usually: Nova must receive the tool result,\nthen generate speech.", width=9.0)
            a.next_to(q, DOWN, buff=0.35)
            self.play(FadeIn(a, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Nova must first")
            seq = VGroup(chip("tool result → Nova", NOVA_C, size=20, mono_font=False, fill=0.1),
                         chip("sweep: sources", NOTE, size=20, mono_font=False, fill=0.1),
                         chip("speech", CRATE_C, size=20, mono_font=False, fill=0.1)).arrange(RIGHT, buff=0.5)
            seq.move_to([0, -1.5, 0])
            arr = VGroup(arrow(seq[0].get_right(), seq[1].get_left()), arrow(seq[1].get_right(), seq[2].get_left()))
            self.play(LaggedStart(FadeIn(seq[0]), GrowArrow(arr[0]), FadeIn(seq[1]), GrowArrow(arr[1]), FadeIn(seq[2]),
                                  lag_ratio=0.4), run_time=1.6)
            vo.wait_until("That is our inference")
            tg = source_tag("inferred", "until capture A9 · E4 opens here").move_to([0, -2.75, 0])
            self.play(FadeIn(tg), run_time=0.5)
        self.wait(1.0)
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=0.9)
        self.wait(0.2)
