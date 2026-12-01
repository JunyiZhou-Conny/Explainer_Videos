"""S02 · Three counters behind one door (V-E3a).

1. Through door 8765 into web: uvicorn + a 343-line FastAPI app; a decorated function becomes a URL (a route).
2. Counter 1 "files": GET / -> index.html with the no-store sticker; /static -> app.js, mic-worklet.js, style.css.
3. Counter 2 "letters": GET /api/status, POST /api/ask (Origin check). Envelope in, envelope out, window shuts.
4. Counter 3 "the phone line": /ws/voice. A PINK double line plugs in and stays; a timer runs; text frames
   (JSON notes) and binary frames (sound crates) ride it.
5. Why a phone line: sound both ways at once, for minutes; surprises mid-call.
6. The page only talks to door 8765; page -> retrieve / page -> Nova struck. Marco 10-19: 206 -> 343 lines.
7. Quick check q2.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, LIB_C, LINE_C, NARRATION, NOTE_C, NOVA_C, QUESTION_C, WEB_C,
                    answer_card, chip, container, crate, door, double_line, mono, note_card, quick_check,
                    sans, serif, source_tag, stamp, tag_box, tracker)

SAY = NARRATION["S02"]

BLD_L, BLD_R, BLD_T, BLD_B = -5.7, 6.4, 2.75, -2.35     # the web building
COL_X = [-3.375, 0.525, 4.425]                           # counter columns
COL_W = 3.65
COUNTER_TOP = 2.12
COUNTER_BOT = BLD_B + 0.4
DOOR_Y = -0.6
Y_LINE = BLD_B + 0.2


def envelope(color: str = NOTE_C, w: float = 0.55, h: float = 0.36) -> VGroup:
    r = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2).set_fill(S.BG, 1)
    v = VMobject(stroke_color=color, stroke_width=2).set_points_as_corners(
        [r.get_corner(UL), r.get_center() + DOWN * h * 0.1, r.get_corner(UR)])
    return VGroup(r, v)


def counter_frame(i: int, title: str, color: str) -> VGroup:
    """An empty counter: a frame in column i with its title."""
    x = COL_X[i]
    fr = RoundedRectangle(width=COL_W, height=COUNTER_TOP - COUNTER_BOT, corner_radius=0.12,
                          stroke_color=color, stroke_width=2).set_fill(color, 0.04)
    fr.move_to([x, (COUNTER_TOP + COUNTER_BOT) / 2, 0])
    head = VGroup(sans(f"COUNTER {i + 1}", 20, color), serif(title, 28)).arrange(DOWN, buff=0.06)
    head.next_to(fr.get_top(), DOWN, buff=0.12)
    g = VGroup(fr, head)
    g.frame, g.head = fr, head
    return g


class ThreeCounters(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- through the door into web
        with self.voiceover(SAY[0]) as vo:
            tr = tracker("/ws/voice").shift(DOWN * 0.3)
            bld = RoundedRectangle(width=BLD_R - BLD_L, height=BLD_T - BLD_B, corner_radius=0.18,
                                   stroke_color=WEB_C, stroke_width=3).set_fill(WEB_C, 0.04)
            bld.move_to([(BLD_L + BLD_R) / 2, (BLD_T + BLD_B) / 2, 0])
            d = door("8765", height=0.9)
            d.move_to([BLD_L, DOOR_Y, 0])
            d_lab = sans("PORT", 20, LINE_C).next_to(d, DOWN, buff=0.05)
            self.play(FadeIn(tr), Create(bld), FadeIn(d), FadeIn(d_lab), run_time=1.0)
            visitor = Dot(radius=0.12, color=QUESTION_C).move_to([BLD_L - 0.6, DOOR_Y, 0])
            self.add(visitor)
            self.play(visitor.animate.move_to([BLD_L + 0.6, DOOR_Y, 0]), run_time=0.8)
            self.play(FadeOut(visitor), run_time=0.3)
            vo.wait_until("Behind it is the bridge")
            strip = VGroup(sans("CONTAINER", 20, WEB_C), mono("web", 26),
                           serif("· uvicorn runs a FastAPI app:", 24, S.GREY), mono("server.py · 343 lines", 24, LIB_C)
                           ).arrange(RIGHT, buff=0.2)
            strip.move_to([(BLD_L + BLD_R) / 2, BLD_T - 0.35, 0])
            self.play(FadeIn(strip, shift=DOWN * 0.1), run_time=0.7)
            vo.wait_until("Fast API turns")
            fn = VGroup(mono('@app.get("/api/status")', 26, LINE_C),
                        mono("def status():", 26),
                        mono("    return {...}", 26, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            fn.move_to([-1.7, 1.15, 0])
            url = mono("localhost:8765/api/status", 26, QUESTION_C).move_to([2.6, -0.45, 0])
            self.play(FadeIn(fn, shift=RIGHT * 0.1), run_time=0.7)
            arr = Arrow(fn.get_bottom() + RIGHT * 0.6, url.get_top() + LEFT * 1.0, color=S.WHITE, buff=0.15)
            route = sans("a route", 22, S.WHITE).next_to(arr.get_center(), UR, buff=0.12)
            self.play(GrowArrow(arr), FadeIn(url), FadeIn(route), run_time=0.9)
            l18 = chip("L18 · 05:42 A Python function becomes a URL", S.GREY, size=20, mono_font=False, fill=0.05)
            l18.next_to(bld.get_corner(DR), UL, buff=0.2)
            code_ref = mono('server.py:30  app = FastAPI(title="CareOneX — Voice Care Request")', 20, S.GREY)
            code_ref.next_to(bld.get_corner(DL), UR, buff=0.2).shift(RIGHT * 0.4)
            l18.next_to(code_ref, UP, buff=0.15).align_to(code_ref, LEFT)
            self.play(FadeIn(code_ref), FadeIn(l18), run_time=0.6)
            vo.wait_until("Think of each route")
            self.play(FadeOut(VGroup(fn, arr, url, route, code_ref, l18)), run_time=0.5)
            c1 = counter_frame(0, "files", WEB_C)
            c2 = counter_frame(1, "letters", WEB_C)
            c3 = counter_frame(2, "the phone line", LINE_C)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in (c1, c2, c3)], lag_ratio=0.25), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- counter 1: files
        with self.voiceover(SAY[1]) as vo:
            code1 = VGroup(mono('GET /', 22, LINE_C), mono('GET /static/…', 22, LINE_C)
                           ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(c1.head, DOWN, buff=0.2)
            self.play(Indicate(c1.frame, color=WEB_C, scale_factor=1.02), FadeIn(code1[0]), run_time=0.7)
            vo.wait_until("A get request")
            sheet = VGroup(Rectangle(width=0.6, height=0.8, stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY_DARKER, 1))
            sheet.add(*[Line(LEFT * 0.2, RIGHT * 0.2, stroke_width=1.5, color=S.GREY).shift(UP * (0.2 - 0.13 * k))
                        for k in range(4)])
            sheet.move_to([COL_X[0] - 0.9, 0.2, 0])
            idx = mono("index.html", 20).next_to(sheet, RIGHT, buff=0.15)
            self.play(FadeIn(sheet, shift=UP * 0.1), FadeIn(idx), run_time=0.6)
            vo.wait_until("with a note on it")
            stk = chip("Cache-Control: no-store", S.GOLD, size=20, mono_font=False, fill=0.25)
            stk.next_to(VGroup(sheet, idx), DOWN, buff=0.12).set_x(COL_X[0])
            self.play(FadeIn(stk, scale=1.3), run_time=0.5)
            # the sheet goes out through the door
            ghost = VGroup(sheet.copy(), stk.copy().scale(0.6))
            self.play(ghost.animate.scale(0.6).move_to([BLD_L - 0.5, DOOR_Y, 0]).set_opacity(0), run_time=1.0)
            self.remove(ghost)
            vo.wait_until("Everything else")
            self.play(FadeIn(code1[1]), run_time=0.5)
            files = VGroup(*[mono(n, 20, S.WHITE) for n in ("app.js", "mic-worklet.js", "style.css")]
                           ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            files.next_to(stk, DOWN, buff=0.12).set_x(COL_X[0])
            self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.2) for f in files], lag_ratio=0.3), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- counter 2: letters
        with self.voiceover(SAY[2]) as vo:
            code2 = VGroup(mono('GET /api/status', 22, LINE_C), mono('POST /api/ask', 22, LINE_C)
                           ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(c2.head, DOWN, buff=0.2)
            self.play(Indicate(c2.frame, color=WEB_C, scale_factor=1.02), FadeIn(code2[0]), run_time=0.7)
            win_y = -0.1
            window = Rectangle(width=1.4, height=0.8, stroke_color=S.WHITE, stroke_width=2).move_to([COL_X[1], win_y, 0])
            self.play(Create(window), run_time=0.4)
            vo.wait_until("API ask")
            self.play(FadeIn(code2[1]), run_time=0.4)
            bouncer = chip("Origin check · E1", S.WHITE, size=20, mono_font=False, fill=0.05)
            bouncer.next_to(window, DOWN, buff=0.2)
            self.play(FadeIn(bouncer), run_time=0.5)
            vo.wait_until("One letter in")
            env = envelope(QUESTION_C).move_to([BLD_L - 0.4, DOOR_Y, 0])
            self.add(env)
            self.play(env.animate.move_to(window.get_center()), run_time=0.9)
            reply = envelope(S.GREEN).move_to(window.get_center())
            self.play(FadeOut(env), FadeIn(reply), run_time=0.3)
            vo.wait_until("one reply out")
            self.play(reply.animate.move_to([BLD_L - 0.4, DOOR_Y, 0]).set_opacity(0), run_time=0.9)
            self.remove(reply)
            vo.wait_until("and the window shuts")
            shutter = Rectangle(width=1.4, height=0.8, stroke_width=0).set_fill(S.GREY_DARK, 1)
            shutter.move_to(window.get_top(), aligned_edge=UP).stretch_to_fit_height(0.01, about_edge=UP)
            self.add(shutter)
            self.play(shutter.animate.stretch_to_fit_height(0.8, about_edge=UP), run_time=0.5)
            shut_t = sans("closed", 20, S.GREY).move_to(window)
            self.play(FadeIn(shut_t), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- counter 3: the phone line
        with self.voiceover(SAY[3]) as vo:
            code3 = VGroup(mono("WebSocket", 22, LINE_C), mono("/ws/voice", 22, LINE_C)
                           ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(c3.head, DOWN, buff=0.2)
            if code3.width > COL_W - 0.2:
                code3.scale_to_fit_width(COL_W - 0.2)
            self.play(Indicate(c3.frame, color=LINE_C, scale_factor=1.02), FadeIn(code3), run_time=0.7)
            vo.wait_until("is a phone line")
            phone = Circle(radius=0.32, stroke_color=LINE_C, stroke_width=3).set_fill(LINE_C, 0.15)
            phone.move_to([COL_X[2] - 0.7, -0.1, 0])
            ph_t = sans("WS", 20, LINE_C).move_to(phone)
            self.play(FadeIn(VGroup(phone, ph_t)), run_time=0.4)
            vo.wait_until("It plugs in")
            y_line = Y_LINE
            px = phone.get_center()[0]
            pts = [[BLD_L, DOOR_Y, 0], [BLD_L + 0.25, DOOR_Y, 0], [BLD_L + 0.25, y_line, 0], [px, y_line, 0],
                   [px, phone.get_bottom()[1], 0]]
            segs = VGroup(*[double_line(pts[k], pts[k + 1], width=3) for k in range(len(pts) - 1)])
            self.play(Create(segs), run_time=1.4, rate_func=linear)
            clock = ValueTracker(0)
            timer = always_redraw(lambda: mono(f"{int(clock.get_value()) // 60}:{int(clock.get_value()) % 60:02d}", 24, NOTE_C)
                                  .next_to(phone, RIGHT, buff=0.3))
            timer_l = sans("whole call", 20, S.GREY)
            self.add(timer)
            timer_l.next_to(phone, RIGHT, buff=0.3).shift(DOWN * 0.45)
            self.play(FadeIn(timer_l), clock.animate(rate_func=linear).set_value(3), run_time=1.0)
            vo.wait_until("Either side may talk")
            # riders both ways along the bottom stretch
            path_in = VMobject().set_points_as_corners([np.array(p) for p in pts])
            path_out = VMobject().set_points_as_corners([np.array(p) for p in pts[::-1]])
            note = note_card("text frame · JSON", size=20)
            cr = crate()
            note.move_to(pts[0])
            cr.move_to(pts[-1])
            self.add(note, cr)
            self.play(MoveAlongPath(note, path_in), MoveAlongPath(cr, path_out),
                      clock.animate.set_value(9), run_time=2.2, rate_func=linear)
            self.remove(note, cr)
            vo.wait_until("Two kinds of thing")
            nf = note_card("text frame · JSON", size=20)
            bf = VGroup(crate(), sans("binary frame · sound", 20, CRATE_C)).arrange(RIGHT, buff=0.15)
            legend = VGroup(nf, bf).arrange(RIGHT, buff=0.6).move_to([0.4, BLD_B - 0.5, 0])
            self.play(FadeIn(nf, shift=UP * 0.1), clock.animate.set_value(13), run_time=0.8, rate_func=linear)
            vo.wait_until("and binary frames")
            self.play(FadeIn(bf, shift=UP * 0.1), clock.animate.set_value(17), run_time=0.8, rate_func=linear)
            self.play(clock.animate.set_value(17 + max(0.1, vo.remaining() - 0.2)), run_time=max(0.1, vo.remaining() - 0.2),
                      rate_func=linear)

        # 5 ---------------------------------------------------------------- why a phone line
        with self.voiceover(SAY[4]) as vo:
            gone = VGroup(code1, code2, sheet, idx, stk, files, window, shutter, shut_t, bouncer, legend)
            self.play(FadeOut(gone), VGroup(c1, c2).animate.set_opacity(0.3), run_time=0.6)
            vs = VGroup(VGroup(envelope(QUESTION_C), sans("letters: one in, one out", 22, S.GREY)).arrange(RIGHT, buff=0.2),
                        VGroup(Line(LEFT * 0.3, RIGHT * 0.3, color=LINE_C, stroke_width=6),
                               sans("a phone call: held open, both ways", 22, LINE_C)).arrange(RIGHT, buff=0.2)
                        ).arrange(RIGHT, buff=0.8).move_to([0.4, BLD_B - 0.5, 0])
            self.play(FadeIn(vs), run_time=0.6)
            vo.wait_until("Because sound flows")
            path_in = VMobject().set_points_as_corners([np.array(p) for p in pts])
            path_out = VMobject().set_points_as_corners([np.array(p) for p in pts[::-1]])
            anims = []
            for k in range(5):
                a = crate().move_to(pts[0])
                b = crate(color=NOVA_C).move_to(pts[-1])
                anims.append(Succession(Wait(k * 0.45), MoveAlongPath(a, path_in, rate_func=linear, run_time=2.0),
                                        FadeOut(a, run_time=0.1)))
                anims.append(Succession(Wait(k * 0.45 + 0.2), MoveAlongPath(b, path_out, rate_func=linear, run_time=2.0),
                                        FadeOut(b, run_time=0.1)))
            self.play(*anims, clock.animate.set_value(95), run_time=4.1, rate_func=linear)
            vo.wait_until("and surprises arrive")
            s1 = note_card('"a tool started"', size=22).move_to([COL_X[0], -0.9, 0])
            s2 = note_card('"the caller interrupted"', size=22).move_to([COL_X[1], -0.2, 0])
            self.play(FadeIn(s1, shift=UP * 0.4, scale=0.6), run_time=0.5)
            vo.wait_until("or the caller")
            self.play(FadeIn(s2, shift=UP * 0.4, scale=0.6), clock.animate.set_value(140), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- the page talks to one door only
        with self.voiceover(SAY[5]) as vo:
            self.remove(timer)
            self.play(FadeOut(*self.mobjects), run_time=0.6)
            tr2 = tracker("/ws/voice").shift(DOWN * 0.3)
            self.add(tr2)
            page = VGroup(RoundedRectangle(width=2.4, height=1.6, corner_radius=0.12, stroke_color=S.GREY,
                                           stroke_width=2.5).set_fill(S.GREY_DARKER, 0.9),
                          sans("BROWSER", 20, S.GREY), mono("the page", 24))
            page[1].next_to(page[0].get_top(), DOWN, buff=0.15)
            page[2].move_to(page[0])
            page.move_to([-5.0, 0.0, 0])
            webb = tag_box("container", "web", None, WEB_C, width=3.6, height=2.6, fill=0.05).move_to([-0.6, 0.0, 0])
            webb.tag.next_to(webb.frame.get_corner(UL), DR, buff=0.15)
            webb.name.next_to(webb.tag, RIGHT, buff=0.2)
            cs = VGroup(*[chip(t, c, size=20, mono_font=False, fill=0.1) for t, c in
                          (("1 · files", WEB_C), ("2 · letters", WEB_C), ("3 · phone line", LINE_C))]
                        ).arrange(DOWN, buff=0.12).move_to(webb.frame).shift(DOWN * 0.25)
            dd = door("8765", height=0.7).move_to(webb.frame.get_left() + DOWN * 0.0)
            retr = container("retrieve", "see E4", width=2.6).move_to([4.3, -1.5, 0])
            nova = tag_box("bedrock", "Nova 2.5 Sonic", None, NOVA_C, width=3.6).move_to([4.3, 2.0, 0])
            self.play(FadeIn(page), FadeIn(webb), FadeIn(cs), FadeIn(dd), FadeIn(retr), FadeIn(nova), run_time=0.9)
            a2 = ArcBetweenPoints(page.get_top() + RIGHT * 0.3, nova.get_left(), angle=-PI / 3, color=S.GREY,
                                  stroke_width=2)
            a1 = ArcBetweenPoints(page.get_bottom() + RIGHT * 0.3, retr.get_left(), angle=PI / 4,
                                  color=S.GREY, stroke_width=2)
            g1, g2 = DashedVMobject(a1, num_dashes=30), DashedVMobject(a2, num_dashes=30)
            self.play(Create(g1), Create(g2), run_time=0.8)
            x1 = Cross(scale_factor=0.22, stroke_color=ERR_C, stroke_width=6).move_to(a1.point_from_proportion(0.5))
            x2 = Cross(scale_factor=0.22, stroke_color=ERR_C, stroke_width=6).move_to(a2.point_from_proportion(0.5))
            self.play(FadeIn(x1, scale=1.5), FadeIn(x2, scale=1.5), run_time=0.6)
            vo.wait_until("It only visits")
            only = double_line(page[0].get_right(), dd.get_left() + RIGHT * 0.05)
            self.play(Create(only), Indicate(cs, color=LINE_C, scale_factor=1.05), run_time=0.9)
            vo.wait_until("Marco built")
            st = stamp("10-19", "Marco", "page + bridge", size=24)
            nad = serif("moved into src/web the same day (Nadir)", 22, S.GREY)
            bar_then = Rectangle(width=206 / 343 * 4.0, height=0.3, stroke_width=0).set_fill(S.TEAL, 0.8)
            bar_now = Rectangle(width=4.0, height=0.3, stroke_width=0).set_fill(WEB_C, 0.8)
            l_then = mono("206 lines then", 20, S.TEAL)
            l_now = mono("343 now", 20, WEB_C)
            bars = VGroup(VGroup(bar_then, l_then).arrange(RIGHT, buff=0.2),
                          VGroup(bar_now, l_now).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            block = VGroup(VGroup(st, nad).arrange(DOWN, buff=0.12, aligned_edge=LEFT), bars).arrange(RIGHT, buff=0.6)
            block.move_to([0, -2.75, 0])
            if block.width > 12.8:
                block.scale_to_fit_width(12.8)
            self.play(FadeIn(st, shift=UP * 0.1), FadeIn(nad), run_time=0.6)
            vo.wait_until("206 lines then")
            self.play(GrowFromEdge(bar_then, LEFT), FadeIn(l_then), run_time=0.6)
            vo.wait_until("343 now")
            self.play(GrowFromEdge(bar_now, LEFT), FadeIn(l_now), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- quick check q2
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(g1, g2, x1, x2, only, block, retr, nova)), run_time=0.5)
            qc = quick_check("Which counter does the page visit first?", width=7.2)
            qc.move_to([2.6, -2.45, 0])
            self.play(FadeIn(qc, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Counter one.")
            ans = answer_card("Counter 1, GET /: first, the page itself.", width=7.2).move_to(qc)
            arrow = Arrow(dd.get_left() + LEFT * 0.05, page[0].get_right(), buff=0.05, color=S.WHITE)
            self.play(ReplacementTransform(qc, ans), Indicate(cs[0], color=QUESTION_C, scale_factor=1.15), run_time=0.8)
            doc = Rectangle(width=0.35, height=0.45, stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            doc.move_to(cs[0])
            self.add(doc)
            self.play(doc.animate.move_to(page[0].get_center() + DOWN * 0.45), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.8)
