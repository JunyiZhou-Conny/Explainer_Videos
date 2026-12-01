"""S07 · The TF drill I: how the app runs (cards 1-5).

Layout of every drill card (shared with S08 through `drill_card` / `LiveRing` / `push_header` below):
the card fills the top half (question YELLOW top-left, a live 30-s ring timer top-right running at 2x,
answer lines left, a thumbnail mechanism right, chips and the file to point at bottom-left); the lower half
holds the "if they push further" strip.

0. Title, three rules, the ring runs one lap.  1-2. Card 1 + flight simulator / the mock switch.
3. Card 2 + the switchboard bridge.  4-5. Card 3 + phone line vs letter.  6-7. Card 4 + two searches, rules.
8-9. Card 5 + two doors, the Origin envelope.  10. The five cards in a row, file names glow.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, MONEY_C, NARRATION, OK_C, QUERY_C, ROUTE_C, chip, clear, container, ep_chip,
                    faked, laptop, mark_bad, mark_ok, mono, ring_timer, sans, serif, source_tag, token)

SAY = NARRATION["S07"]

CARD_W, CARD_H, CARD_TOP = 12.8, 3.62, 3.58
THUMB = np.array([4.1, 1.45, 0])          # centre of the thumbnail area (about 3.8 x 2.1)
STRIP_Y = -0.32                           # the push-strip header line


# ------------------------------------------------------------------ drill kit (S08 imports these)
class LiveRing(VGroup):
    """A ring timer that counts down by itself (an updater), `speed` times faster than real time."""

    def __init__(self, total=30, speed=2.0, radius=0.4, color=S.GREY, **kw):
        super().__init__(**kw)
        self.total, self.speed, self.radius, self.color_ = total, speed, radius, color
        self.t, self.running = 0.0, False
        self.base = Circle(radius=radius, stroke_color=S.GREY_DARK, stroke_width=5)
        self.arc = Arc(radius=radius, start_angle=PI / 2, angle=-TAU, stroke_color=color, stroke_width=5)
        self.lab = sans(f"{total} s", 20, color)
        self.add(self.base, self.arc, self.lab)
        self._last = None

    def start(self):
        self.running = True
        self.add_updater(LiveRing._tick)
        return self

    def stop(self):
        self.running = False
        self.clear_updaters()
        return self

    @staticmethod
    def _tick(m, dt):
        if not m.running or dt == 0:
            return
        m.t = min(m.total, m.t + dt * m.speed)
        frac = 1 - m.t / m.total
        c = m.base.get_center()
        col = S.YELLOW if frac < 0.2 else m.color_
        new = Arc(radius=m.radius, start_angle=PI / 2, angle=-TAU * max(frac, 0.002), arc_center=c,
                  stroke_color=col, stroke_width=5)
        m.arc.become(new)
        left = int(np.ceil(m.total - m.t))
        if left != m._last:
            m._last = left
            m.lab.become(sans(f"{left} s", 20, col).move_to(c))
        if m.t >= m.total:
            m.running = False


def drill_card(n, question, lines, chips, file, star=False, line_size=24, width=CARD_W, height=CARD_H):
    """The big drill card. Returns VGroup(frame, q, ring, answer, foot) with those attributes; .thumb is the
    centre point for the thumbnail. Nothing of the answer is visible until the scene writes it."""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.18, stroke_color=S.WHITE,
                             stroke_width=2).set_fill(S.BG, 0.96)
    frame.move_to([0, CARD_TOP - height / 2, 0])
    q = serif(f"{n}. {question}", 32, S.YELLOW)
    if star:
        q = VGroup(q, sans("★ push further", 20, S.YELLOW).set_opacity(0.8)).arrange(RIGHT, buff=0.3,
                                                                                   aligned_edge=DOWN)
    if q.width > 9.6:
        q.scale_to_fit_width(9.6)
    q.move_to(frame.get_corner(UL) + RIGHT * 0.3 + DOWN * 0.3, aligned_edge=UL)
    ring = LiveRing().move_to(frame.get_corner(UR) + LEFT * 0.65 + DOWN * 0.6)
    ans = VGroup(*[serif(t, line_size) for t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    if ans.width > 7.6:
        ans.scale_to_fit_width(7.6)
    ans.next_to(q, DOWN, buff=0.32, aligned_edge=LEFT)
    chs = VGroup(*[ep_chip(c) for c in chips.split()]).arrange(RIGHT, buff=0.12)
    f = VGroup(sans("FILE", 20, S.GREY), mono(file, 22, S.WHITE)).arrange(RIGHT, buff=0.15)
    foot = VGroup(chs, f).arrange(RIGHT, buff=0.35)
    foot.move_to(frame.get_corner(DL) + RIGHT * 0.3 + UP * 0.28, aligned_edge=DL)
    g = VGroup(frame, q, ring, ans, foot)
    g.frame, g.q, g.ring, g.answer, g.foot, g.file = frame, q, ring, ans, foot, f
    g.thumb = THUMB.copy()
    return g


def push_header(text="IF THEY PUSH FURTHER") -> VGroup:
    lab = sans(text, 20, S.GREY)
    lab.move_to([-6.25, STRIP_Y, 0], aligned_edge=LEFT)
    ln = Line([lab.get_right()[0] + 0.2, STRIP_Y, 0], [6.25, STRIP_Y, 0], stroke_color=S.GREY_DARK, stroke_width=2)
    return VGroup(lab, ln)


def labelled(glyph, text, size=22, color=S.WHITE, direction=DOWN, buff=0.15):
    t = serif(text, size, color)
    return VGroup(glyph, t.next_to(glyph, direction, buff=buff))


def box(label, color=CODE_C, w=1.4, h=0.6, size=20, fill=0.12, font=None):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=2.5)
    r.set_fill(color, fill)
    t = (font or mono)(label, size, S.WHITE)
    if t.width > w - 0.15:
        t.scale_to_fit_width(w - 0.15)
    g = VGroup(r, t.move_to(r))
    g.frame, g.label = r, t
    return g


class DrillScene(VoiceScene):
    """Shared beats: show a card, write its answer lines at anchors, clear between cards."""

    def show_card(self, card, rt=0.8):
        self.play(FadeIn(card.frame), FadeIn(card.q, shift=DOWN * 0.1), FadeIn(card.ring), run_time=rt)
        card.ring.start()

    def write_line(self, card, i, rt=0.8):
        self.play(Write(card.answer[i]), run_time=rt)

    def foot(self, card, rt=0.5):
        self.play(FadeIn(card.foot, shift=UP * 0.1), run_time=rt)

    def hold(self, vo, keep=0.2):
        self.wait(max(0.05, vo.remaining() - keep))


# ------------------------------------------------------------------ the scene
class TFDrillOne(DrillScene):
    def construct(self):
        files = []

        # 0 ---------------------------------------------------------------- title and rules
        with self.voiceover(SAY[0]) as vo:
            ttl = serif("The TF drill", 60).move_to(UP * 2.2)
            sub = serif("TF = teaching fellow · ten questions · thirty seconds each", 30, S.GREY).next_to(ttl, DOWN, buff=0.3)
            self.play(Write(ttl), run_time=0.9)
            self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.5)
            ring = LiveRing(speed=6.0, radius=0.7).move_to(DOWN * 2.2 + RIGHT * 4.6)
            ring.lab.scale(1.3)
            vo.wait_until("one breath")
            # three rule icons: a breath (a wave), a picture (a framed square), a file (a page)
            wave = FunctionGraph(lambda x: 0.18 * np.sin(3 * x), x_range=[-0.7, 0.7], color=S.WHITE, stroke_width=4)
            pic = VGroup(Square(1.0, stroke_color=S.WHITE, stroke_width=3),
                         Triangle(stroke_width=0).set_fill(S.BLUE, 0.8).scale(0.3).shift(DOWN * 0.15 + LEFT * 0.15),
                         Dot(radius=0.1, color=S.YELLOW).shift(UP * 0.22 + RIGHT * 0.25))
            page = VGroup(Rectangle(width=0.8, height=1.0, stroke_color=S.WHITE, stroke_width=3),
                          *[Line(LEFT * 0.25, RIGHT * 0.25, stroke_width=2, color=S.GREY).shift(UP * (0.25 - 0.17 * i))
                            for i in range(4)])
            rules = VGroup(labelled(wave, "one breath", 30), labelled(pic, "one picture", 30),
                           labelled(page, "one file to point at", 30))
            rules.arrange(RIGHT, buff=1.2).move_to(DOWN * 0.3 + LEFT * 1.0)
            for r in rules:
                r[0].move_to([r[1].get_center()[0], 0.15, 0])
                r[1].move_to([r[1].get_center()[0], -0.6, 0], aligned_edge=UP)
            self.play(FadeIn(rules[0], shift=UP * 0.2), run_time=0.5)
            vo.wait_until("one picture")
            self.play(FadeIn(rules[1], shift=UP * 0.2), run_time=0.5)
            vo.wait_until("and one file")
            self.play(FadeIn(rules[2], shift=UP * 0.2), run_time=0.5)
            vo.wait_until("Try to say")
            self.play(FadeIn(ring, scale=0.8), run_time=0.4)
            ring.start()
            self.hold(vo)
        self.wait(0.6)
        ring.stop()
        clear(self)

        # 1 ---------------------------------------------------------------- card 1
        c1 = drill_card(1, "What runs on just demo?",
                        ["2 containers: retrieve + web · mock mode, no AWS",
                         "a scripted fake caller",
                         "1 real HTTP lookup → 14 bundled passages"], "E6", "docker-compose.mock.yml")
        files.append(c1.file)
        with self.voiceover(SAY[1]) as vo:
            self.show_card(c1)
            # thumbnail: a small laptop, nine boxes, two lit, seven curtained
            lap = RoundedRectangle(width=3.9, height=2.2, corner_radius=0.12, stroke_color=S.GREY, stroke_width=2)
            lap.move_to(c1.thumb)
            lit = VGroup(box("retrieve", CODE_C, w=1.5, h=0.5, size=20), box("web", CODE_C, w=1.5, h=0.5, size=20))
            lit.arrange(RIGHT, buff=0.3).move_to(lap.get_top() + DOWN * 0.5)
            hid = VGroup(*[RoundedRectangle(width=0.36, height=0.3, corner_radius=0.05, stroke_color=CODE_C,
                                            stroke_width=1.5).set_opacity(0.3) for _ in range(7)]).arrange(RIGHT, buff=0.1)
            hid.move_to(lap.get_center() + DOWN * 0.2)
            curtain = Rectangle(width=hid.width + 0.2, height=0.5, stroke_width=0).set_fill(S.GREY_DARK, 0.6).move_to(hid)
            cur_t = sans("7 more · behind profiles", 20, S.GREY).next_to(curtain, DOWN, buff=0.1)
            minis = VGroup(*lit, *hid)
            vo.wait_until("Two containers")
            self.play(Create(lap), LaggedStart(*[FadeIn(m) for m in minis], lag_ratio=0.05), run_time=0.8)
            self.write_line(c1, 0)
            self.play(FadeIn(curtain), FadeIn(cur_t), minis[0].frame.animate.set_fill(CODE_C, 0.35),
                      minis[1].frame.animate.set_fill(CODE_C, 0.35), run_time=0.5)
            vo.wait_until("A scripted fake")
            self.write_line(c1, 1, 0.6)
            vo.wait_until("one real HTTP")
            self.write_line(c1, 2, 0.8)
            stack = VGroup(*[Rectangle(width=0.32, height=0.42, stroke_color=S.GREEN, stroke_width=1.5)
                             .set_fill(S.BG, 1).shift(RIGHT * 0.04 * i + UP * 0.03 * i) for i in range(4)])
            stack.next_to(lit, RIGHT, buff=0.15)
            n14 = mono("14", 20, S.GREEN).next_to(stack, DOWN, buff=0.05)
            self.play(FadeIn(stack), FadeIn(n14), run_time=0.3)
            tk = token()
            # web → retrieve (left), then retrieve looks at the stack and replies to web
            p_web, p_ret = minis[1].get_center(), minis[0].get_center()
            for a, b in ((p_web, p_ret), (p_ret, p_web)):
                tk.move_to(a)
                self.add(tk)
                self.play(tk.animate.move_to(b), run_time=0.6)
            self.play(Indicate(stack, color=S.GREEN), FadeOut(tk), run_time=0.6)
            self.foot(c1)
            self.hold(vo)

        # 2 ---------------------------------------------------------------- push: flight simulator
        with self.voiceover(SAY[2]) as vo:
            hdr = push_header()
            self.play(FadeIn(hdr), run_time=0.4)
            vo.wait_until("flight simulator")
            sim = serif("mock mode = a flight simulator", 28, S.WHITE).move_to([-6.2, -0.85, 0], aligned_edge=LEFT)
            self.play(Write(sim), run_time=0.7)
            vo.wait_until("The cockpit")
            cockpit = VGroup(RoundedRectangle(width=2.2, height=1.0, corner_radius=0.3, stroke_color=CODE_C,
                                              stroke_width=3).set_fill(CODE_C, 0.12),
                             *[Circle(radius=0.14, stroke_color=CODE_C, stroke_width=2).shift(RIGHT * (0.55 * i - 0.55))
                               for i in range(3)])
            cockpit.move_to([-4.75, -2.0, 0])
            ck_t = serif("real cockpit:\nour page + 2 programs", 22, CODE_C).next_to(cockpit, DOWN, buff=0.15)
            self.play(FadeIn(cockpit, scale=0.9), FadeIn(ck_t), run_time=0.6)
            vo.wait_until("but the weather")
            cl = VGroup(*[Circle(radius=r, stroke_color=AWS_C, stroke_width=3).shift(RIGHT * x + UP * y)
                          for x, y, r in ((-0.45, 0, 0.35), (0.05, 0.15, 0.45), (0.5, -0.02, 0.33))])
            cl = DashedVMobject(Union(*cl).set_stroke(AWS_C, 3), num_dashes=40)
            cl.move_to([-1.0, -2.0, 0])
            cl_t = serif("scripted weather:\nNova, Knowledge Base", 22, AWS_C).next_to(cl, DOWN, buff=0.15)
            rain = VGroup(*[Line(UP * 0.12, DOWN * 0.12, stroke_color=AWS_C, stroke_width=2)
                            .move_to(cl.get_bottom() + RIGHT * (0.25 * i - 0.4) + DOWN * 0.2) for i in range(4)])
            self.play(Create(cl), FadeIn(cl_t), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.2) for r in rain], lag_ratio=0.2), run_time=0.6)
            self.play(FadeOut(rain, shift=DOWN * 0.2), run_time=0.3)
            vo.wait_until("The switch")
            sw_bg = RoundedRectangle(width=1.0, height=0.5, corner_radius=0.25, stroke_color=S.GREY, stroke_width=2)
            knob = Dot(radius=0.18, color=S.GREY).move_to(sw_bg.get_left() + RIGHT * 0.25)
            sw = VGroup(sw_bg, knob).move_to([0.9, -1.3, 0])
            env = mono("CAREONEX_MOCK=1", 24, S.YELLOW).next_to(sw, RIGHT, buff=0.3)
            only = serif("set only in docker-compose.mock.yml", 24, S.GREY)
            only.next_to(VGroup(sw, env), DOWN, buff=0.3).align_to(sw, LEFT)
            if only.get_right()[0] > 6.3:
                only.scale_to_fit_width(6.3 - only.get_left()[0])
            self.play(FadeIn(sw), FadeIn(env, shift=LEFT * 0.1), run_time=0.5)
            self.play(knob.animate.move_to(sw_bg.get_right() + LEFT * 0.25).set_color(S.GREEN),
                      sw_bg.animate.set_fill(S.GREEN, 0.3), run_time=0.5)
            self.play(FadeIn(only, shift=UP * 0.1), run_time=0.5)
            src = source_tag("code", "mock.yml:7, 13").next_to(only, DOWN, buff=0.3).align_to(only, LEFT)
            self.play(FadeIn(src), run_time=0.3)
            self.hold(vo)
        c1.ring.stop()
        clear(self)

        # 3 ---------------------------------------------------------------- card 2
        c2 = drill_card(2, "Where is the voice agent?",
                        ["a Python library inside web",
                         "server.py imports the voice package",
                         "never its own service · never on AWS"], "E3", "design.md:257")
        files.append(c2.file)
        with self.voiceover(SAY[3]) as vo:
            self.show_card(c2)
            web = container("web", width=4.0, height=2.1)
            web.move_to(c2.thumb)
            VGroup(web.tag, web.name).arrange(RIGHT, buff=0.2).move_to(
                web.frame.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.2, aligned_edge=UL)
            lib = RoundedRectangle(width=1.4, height=0.9, corner_radius=0.1, stroke_color=S.TEAL,
                                             stroke_width=2.5).set_fill(S.TEAL, 0.12)
            lib_t = VGroup(sans("LIBRARY", 20, S.TEAL), mono("voice", 22)).arrange(DOWN, buff=0.06).move_to(lib)
            libg = VGroup(lib, lib_t).move_to(web.frame.get_center() + RIGHT * 1.1 + DOWN * 0.3)
            srv = box("server.py", S.BLUE, w=1.7, h=0.5, size=20).move_to(web.frame.get_center() + LEFT * 0.95 + DOWN * 0.3)
            vo.wait_until("It is a Python")
            self.play(FadeIn(web), run_time=0.5)
            self.play(GrowFromCenter(libg), run_time=0.6)
            self.write_line(c2, 0, 0.7)
            vo.wait_until("the server imports")
            self.play(FadeIn(srv), run_time=0.3)
            imp = Arrow(srv.get_right(), lib.get_left(), buff=0.05, color=S.WHITE, stroke_width=3, tip_length=0.15)
            self.play(GrowArrow(imp), run_time=0.4)
            self.write_line(c2, 1, 0.7)
            vo.wait_until("It was never")
            ghost = faked(box("voice", AWS_C, w=1.3, h=0.5, size=20, fill=0.0))
            ghost.move_to([1.2, 0.55, 0])
            x = mark_bad(0.35).move_to(ghost)
            self.play(FadeIn(ghost), run_time=0.3)
            self.play(Create(x), run_time=0.3)
            self.write_line(c2, 2, 0.7)
            self.foot(c2)
            vo.wait_until("The bridge")
            hdr = push_header()
            pg = box("page", S.WHITE, w=1.6, h=0.8, size=22, fill=0.05).move_to([-4.6, -1.8, 0])
            br = box("bridge", CODE_C, w=2.2, h=0.8, size=22).move_to([0.0, -1.8, 0])
            ag = box("voice agent", S.TEAL, w=2.4, h=0.8, size=22).move_to([4.6, -1.8, 0])
            l1 = DoubleArrow(pg.get_right(), br.get_left(), buff=0.1, color=ROUTE_C, stroke_width=3, tip_length=0.15)
            l2 = DoubleArrow(br.get_right(), ag.get_left(), buff=0.1, color=S.GREY, stroke_width=3, tip_length=0.15)
            op = serif("bridge = a switchboard operator", 26, S.WHITE).next_to(br, DOWN, buff=0.35)
            self.play(FadeIn(hdr), FadeIn(pg), FadeIn(br), FadeIn(ag), run_time=0.5)
            self.play(GrowFromCenter(l1), GrowFromCenter(l2), Write(op), run_time=0.6)
            for a, b in ((pg, ag), (ag, pg)):
                tk = token(ROUTE_C if a is pg else S.TEAL)
                path = [a.get_center(), br.get_center(), b.get_center()]
                tk.move_to(path[0])
                self.add(tk)
                self.play(tk.animate.move_to(path[1]), run_time=0.35)
                self.play(Indicate(br.frame, color=S.YELLOW, scale_factor=1.05), tk.animate.move_to(path[2]),
                          run_time=0.45)
                self.remove(tk)
            self.hold(vo)
        c2.ring.stop()
        clear(self)

        # 4 ---------------------------------------------------------------- card 3
        c3 = drill_card(3, "How does the page talk to it?",
                        ["one WebSocket /ws/voice",
                         "up: 1,024-byte audio frames",
                         "down: audio + JSON notes (status, transcript, tool …)",
                         "typed question: POST /api/ask"], "E3", "design.md §7.3", line_size=22)
        files.append(c3.file)
        with self.voiceover(SAY[4]) as vo:
            self.show_card(c3)
            pg = box("page", S.WHITE, w=1.2, h=0.6, size=20, fill=0.05).move_to(c3.thumb + LEFT * 1.4 + DOWN * 0.15)
            wb = box("web", CODE_C, w=1.2, h=0.6, size=20).move_to(c3.thumb + RIGHT * 1.4 + DOWN * 0.15)
            la = Line(pg.get_right() + UP * 0.1, wb.get_left() + UP * 0.1, stroke_color=ROUTE_C, stroke_width=3)
            lb = Line(pg.get_right() + DOWN * 0.1, wb.get_left() + DOWN * 0.1, stroke_color=ROUTE_C, stroke_width=3)
            wsl = mono("/ws/voice", 20, ROUTE_C).next_to(VGroup(la, lb), UP, buff=0.35)
            vo.wait_until("Over one WebSocket")
            self.play(FadeIn(pg), FadeIn(wb), run_time=0.3)
            self.play(Create(la), Create(lb), FadeIn(wsl), run_time=0.5)
            self.write_line(c3, 0, 0.6)
            vo.wait_until("Audio frames")
            self.write_line(c3, 1, 0.6)
            ups = VGroup(*[Square(0.14, stroke_width=0).set_fill(S.WHITE, 0.9) for _ in range(4)])
            for i, sq in enumerate(ups):
                sq.move_to(la.get_start())
            self.play(LaggedStart(*[sq.animate(rate_func=linear).move_to(la.get_end()) for sq in ups],
                                  lag_ratio=0.25), run_time=1.2)
            self.remove(ups)
            vo.wait_until("Audio, plus")
            self.write_line(c3, 2, 0.8)
            downs = VGroup(*[(Square(0.14, stroke_width=0).set_fill(S.WHITE, 0.9) if i % 2 == 0
                              else Circle(0.08, stroke_width=0).set_fill(S.YELLOW, 1)) for i in range(4)])
            for sq in downs:
                sq.move_to(lb.get_end())
            self.play(LaggedStart(*[sq.animate(rate_func=linear).move_to(lb.get_start()) for sq in downs],
                                  lag_ratio=0.25), run_time=1.2)
            self.remove(downs)
            vo.wait_until("A typed question")
            self.write_line(c3, 3, 0.7)
            env = Rectangle(width=0.36, height=0.24, stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 1)
            env.add(VMobject(stroke_color=S.WHITE, stroke_width=1.5).set_points_as_corners(
                [env.get_corner(UL), env.get_center() + DOWN * 0.03, env.get_corner(UR)]))
            post = mono("POST /api/ask", 20, S.WHITE).next_to(VGroup(la, lb), DOWN, buff=0.35)
            env.move_to(lb.get_start() + DOWN * 0.3)
            self.play(FadeIn(post), FadeIn(env), run_time=0.3)
            self.play(env.animate.move_to(lb.get_end() + DOWN * 0.3), run_time=0.7)
            self.play(FadeOut(env), run_time=0.2)
            self.foot(c3)
            self.hold(vo)

        # 5 ---------------------------------------------------------------- push: phone line vs letter
        with self.voiceover(SAY[5]) as vo:
            hdr = push_header()
            self.play(FadeIn(hdr), run_time=0.3)
            # left: a held phone line, both sides talk
            ph_a = phone_glyph().move_to([-5.6, -1.6, 0])
            ph_b = phone_glyph().move_to([-1.6, -1.6, 0])
            held = VGroup(Line(ph_a.get_right() + UP * 0.07, ph_b.get_left() + UP * 0.07, stroke_color=ROUTE_C, stroke_width=3),
                          Line(ph_a.get_right() + DOWN * 0.07, ph_b.get_left() + DOWN * 0.07, stroke_color=ROUTE_C, stroke_width=3))
            t_ws = serif("WebSocket: both talk any time", 24).next_to(held, DOWN, buff=0.75)
            self.play(FadeIn(ph_a), FadeIn(ph_b), Create(held), run_time=0.6)
            self.play(Write(t_ws), run_time=0.6)
            for k in range(3):
                d1 = Dot(radius=0.07, color=S.WHITE).move_to(held[0].get_start())
                d2 = Dot(radius=0.07, color=S.YELLOW).move_to(held[1].get_end())
                self.add(d1, d2)
                self.play(d1.animate.move_to(held[0].get_end()), d2.animate.move_to(held[1].get_start()),
                          run_time=0.5, rate_func=linear)
                self.remove(d1, d2)
            vo.wait_until("An ordinary request")
            me = box("page", S.WHITE, w=1.1, h=0.55, size=20, fill=0.05).move_to([1.7, -1.6, 0])
            srv = box("server", CODE_C, w=1.3, h=0.55, size=20).move_to([5.4, -1.6, 0])
            t_ht = serif("HTTP: a letter, one reply", 24).move_to([3.55, -1.6, 0]).align_to(t_ws, DOWN)
            self.play(FadeIn(me), FadeIn(srv), Write(t_ht), run_time=0.6)
            letter = envelope().move_to(me.get_right() + RIGHT * 0.3)
            self.play(FadeIn(letter), run_time=0.2)
            self.play(letter.animate.move_to(srv.get_left() + LEFT * 0.3), run_time=0.8)
            reply = envelope(S.GREEN).move_to(srv.get_left() + LEFT * 0.3 + DOWN * 0.0)
            self.play(FadeOut(letter), FadeIn(reply), run_time=0.2)
            self.play(reply.animate.move_to(me.get_right() + RIGHT * 0.3), run_time=0.8)
            done = sans("closed", 20, S.GREY).next_to(reply, UP, buff=0.12)
            self.play(FadeIn(done), run_time=0.3)
            vo.wait_until("Speech needs")
            self.play(Indicate(held, color=S.YELLOW), run_time=0.8)
            self.play(Indicate(reply, color=S.YELLOW), run_time=0.6)
            self.hold(vo)
        c3.ring.stop()
        clear(self)

        # 6 ---------------------------------------------------------------- card 4
        c4 = drill_card(4, "How does it get facts?",
                        ["Nova calls the lookup_program_info tool",
                         "POST /retrieve → retrieve:8080",
                         "Bedrock: 10 candidates (+ curated search if named)",
                         "our rules → 5"], "E4", "retriever.py", star=True, line_size=22)
        files.append(c4.file)
        with self.voiceover(SAY[6]) as vo:
            self.show_card(c4)
            vo.wait_until("Nova asks")
            self.write_line(c4, 0, 0.7)
            vo.wait_until("Our code posts")
            self.write_line(c4, 1, 0.7)
            vo.wait_until("Retrieve asks Bedrock")
            self.write_line(c4, 2, 0.8)
            ten = VGroup(*[Rectangle(width=0.28, height=0.38, stroke_color=AWS_C, stroke_width=2)
                           .set_fill(AWS_C, 0.15) for _ in range(10)]).arrange(RIGHT, buff=0.08)
            ten.move_to(c4.thumb + UP * 0.55)
            lab10 = mono("10", 20, AWS_C).next_to(ten, LEFT, buff=0.15)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in ten], lag_ratio=0.08), FadeIn(lab10),
                      run_time=0.8)
            vo.wait_until("applies our rules")
            funnel = Polygon(ten.get_corner(DL) + DOWN * 0.12, ten.get_corner(DR) + DOWN * 0.12,
                             c4.thumb + RIGHT * 0.75 + DOWN * 0.35, c4.thumb + LEFT * 0.75 + DOWN * 0.35,
                             stroke_color=S.GREY, stroke_width=2)
            self.play(Create(funnel), run_time=0.4)
            keep = [0, 2, 3, 6, 8]
            five = VGroup(*[ten[i].copy() for i in keep])
            target = VGroup(*[Rectangle(width=0.28, height=0.38, stroke_color=OK_C, stroke_width=2)
                              .set_fill(OK_C, 0.2) for _ in keep]).arrange(RIGHT, buff=0.08)
            target.move_to(c4.thumb + DOWN * 0.7)
            self.play(*[Transform(five[k], target[k]) for k in range(5)],
                      *[ten[i].animate.set_opacity(0.2) for i in range(10) if i not in keep], run_time=1.0)
            vo.wait_until("and returns five")
            lab5 = mono("5", 20, OK_C).next_to(target, LEFT, buff=0.15)
            self.write_line(c4, 3, 0.5)
            self.play(FadeIn(lab5), Indicate(five, color=OK_C), run_time=0.6)
            self.foot(c4)
            self.hold(vo)

        # 7 ---------------------------------------------------------------- push: two searches, our rules
        with self.voiceover(SAY[7]) as vo:
            hdr = push_header()
            self.play(FadeIn(hdr), run_time=0.3)
            vo.wait_until("the curated search")
            q = box("question", S.YELLOW, w=1.6, h=0.55, size=20, fill=0.1).move_to([-5.3, -1.6, 0])
            kb1 = box("main search", AWS_C, w=2.6, h=0.5, size=20).move_to([-1.9, -1.05, 0])
            kb2 = box("curated search", AWS_C, w=2.6, h=0.5, size=20).move_to([-1.9, -2.15, 0])
            sub2 = serif("hand-picked program pages", 20, S.GREY).next_to(kb2, DOWN, buff=0.1)
            a1 = Arrow(q.get_right(), kb1.get_left(), buff=0.08, color=S.GREY, stroke_width=3, tip_length=0.15)
            a2 = Arrow(q.get_right(), kb2.get_left(), buff=0.08, color=S.GREY, stroke_width=3, tip_length=0.15)
            par = sans("in parallel", 20, S.GREY).move_to([-3.75, -1.6, 0]).shift(LEFT * 0.05)
            self.play(FadeIn(q), FadeIn(kb1), run_time=0.4)
            self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(kb2), FadeIn(sub2), run_time=0.7)
            t1, t2 = token(), token()
            t1.move_to(a1.get_start()); t2.move_to(a2.get_start())
            self.add(t1, t2)
            self.play(t1.animate.move_to(a1.get_end()), t2.animate.move_to(a2.get_end()), run_time=0.7)
            self.remove(t1, t2)
            vo.wait_until("So a named program")
            c_a = coin().next_to(kb1, RIGHT, buff=0.15)
            c_b = coin().next_to(kb2, RIGHT, buff=0.15)
            cents = serif("a fraction of a cent each", 22, MONEY_C).next_to(VGroup(c_a, c_b), RIGHT, buff=0.15)
            cents.move_to([cents.get_center()[0], -1.6, 0])
            self.play(FadeIn(c_a, scale=1.5), FadeIn(c_b, scale=1.5), run_time=0.5)
            self.play(FadeIn(cents), run_time=0.4)
            vo.wait_until("Our rules")
            rules = ["drop table rows", "withhold outdated figures", "pin a curated passage", "cut to 5"]
            rl = VGroup(*[VGroup(mark_ok(0.22), serif(r, 22)).arrange(RIGHT, buff=0.15) for r in rules])
            rl.arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([4.6, -1.75, 0])
            rl.shift(RIGHT * (6.3 - rl.get_right()[0]))
            self.play(FadeOut(cents), run_time=0.3)
            for r, phrase in zip(rl, ["drop table rows", "hold back", "pin a curated", "and cut to five"]):
                vo.wait_until(phrase)
                self.play(FadeIn(r[1], shift=LEFT * 0.1), Create(r[0]), run_time=0.4)
            self.hold(vo)
        c4.ring.stop()
        clear(self)

        # 8 ---------------------------------------------------------------- card 5
        c5 = drill_card(5, "Why can't strangers use it?",
                        ["both ports on 127.0.0.1 only",
                         "web since M2 (no sign-in) · retrieve since M4 (no API key)",
                         "foreign Origin → 403",
                         "M3 cloud retrieve: x-api-key from Secrets Manager"], "E1 E9",
                        "docker-compose.yml:101-104", star=True, line_size=22)
        files.append(c5.file)
        with self.voiceover(SAY[8]) as vo:
            self.show_card(c5)
            lap = RoundedRectangle(width=1.9, height=1.1, corner_radius=0.1, stroke_color=S.GREY, stroke_width=2)
            lap.move_to(c5.thumb + DOWN * 0.1)
            lap_t = sans("LAPTOP", 20, S.GREY).move_to(lap)
            fence = VGroup(*[Line(DOWN * 0.22, UP * 0.22, stroke_color=S.WHITE, stroke_width=2)
                             .move_to(lap.get_center() + np.array([np.cos(a) * 1.3, np.sin(a) * 0.8, 0]))
                             for a in np.linspace(0, TAU, 22, endpoint=False)])
            cafe = sans("CAFÉ WI-FI", 20, S.GREY).move_to(lap.get_center() + UP * 1.25 + LEFT * 1.0)
            vo.wait_until("Both ports")
            self.play(FadeIn(lap), FadeIn(lap_t), FadeIn(cafe), run_time=0.4)
            self.play(LaggedStart(*[GrowFromCenter(f) for f in fence], lag_ratio=0.04), run_time=0.8)
            self.write_line(c5, 0, 0.6)
            vo.wait_until("Web's since")
            self.write_line(c5, 1, 0.9)
            vo.wait_until("anyone on café")
            stranger = Dot(radius=0.1, color=S.RED).move_to(c5.thumb + RIGHT * 1.85 + UP * 0.8)
            self.play(FadeIn(stranger), run_time=0.2)
            self.play(stranger.animate.move_to(lap.get_center() + RIGHT * 1.2 + UP * 0.3), run_time=0.5)
            self.play(stranger.animate.move_to(c5.thumb + RIGHT * 1.85 + UP * 0.8), Flash(
                lap.get_center() + RIGHT * 1.3 + UP * 0.3, color=S.RED, flash_radius=0.2), run_time=0.5)
            self.play(FadeOut(stranger), run_time=0.2)
            vo.wait_until("The bridge also")
            self.write_line(c5, 2, 0.6)
            r403 = mono("403", 22, S.RED).move_to(lap.get_center() + RIGHT * 1.7 + DOWN * 0.6)
            self.play(FadeIn(r403, scale=1.4), run_time=0.4)
            vo.wait_until("And the cloud")
            self.write_line(c5, 3, 0.8)
            self.foot(c5)
            self.hold(vo)

        # 9 ---------------------------------------------------------------- push: two doors, Origin
        with self.voiceover(SAY[9]) as vo:
            hdr = push_header()
            self.play(FadeIn(hdr), run_time=0.3)
            house = VGroup(Polygon([-1.6, 0, 0], [1.6, 0, 0], [1.6, -1.6, 0], [-1.6, -1.6, 0],
                                   stroke_color=S.WHITE, stroke_width=2.5),
                           Polygon([-1.8, 0, 0], [0, 0.8, 0], [1.8, 0, 0], stroke_color=S.WHITE, stroke_width=2.5))
            house.scale(0.8).move_to([-1.6, -1.75, 0])
            d_in = Rectangle(width=0.45, height=0.75, stroke_color=S.GREEN, stroke_width=3).set_fill(S.GREEN, 0.2)
            d_in.move_to(house[0].get_bottom() + UP * 0.375 + LEFT * 0.6)
            d_out = Rectangle(width=0.45, height=0.75, stroke_color=S.RED, stroke_width=3).set_fill(S.RED, 0.2)
            d_out.move_to(house[0].get_bottom() + UP * 0.375 + RIGHT * 0.6)
            l_in = VGroup(mono("127.0.0.1", 22, S.GREEN), serif("opens only from inside", 22)).arrange(DOWN, buff=0.06,
                                                                                                    aligned_edge=RIGHT)
            l_in.next_to(house, LEFT, buff=0.2).shift(DOWN * 0.3)
            l_out = VGroup(mono("0.0.0.0", 22, S.RED), serif("a door onto the street", 22)).arrange(DOWN, buff=0.06,
                                                                                                  aligned_edge=LEFT)
            l_out.next_to(house, RIGHT, buff=0.2).shift(DOWN * 0.3)
            vo.wait_until("one twenty-seven")
            self.play(Create(house), run_time=0.6)
            self.play(FadeIn(d_in), FadeIn(l_in), run_time=0.5)
            vo.wait_until("Zero dot")
            self.play(FadeIn(d_out), FadeIn(l_out), run_time=0.5)
            walker = Dot(radius=0.09, color=S.WHITE).move_to(d_out.get_bottom() + DOWN * 0.2 + RIGHT * 1.6)
            self.play(FadeIn(walker), run_time=0.2)
            self.play(walker.animate.move_to(d_out.get_center()), run_time=0.6)
            self.play(FadeOut(walker), run_time=0.2)
            vo.wait_until("The origin")
            env = envelope(S.WHITE, w=1.6, h=1.0).move_to([4.3, -1.55, 0])
            ret = VGroup(sans("ORIGIN", 20, ROUTE_C), mono("localhost:8765", 20, ROUTE_C)).arrange(DOWN, buff=0.04)
            ret.next_to(env, DOWN, buff=0.15)
            self.play(FadeIn(env, shift=LEFT * 0.3), run_time=0.4)
            self.play(Write(ret), run_time=0.6)
            vo.wait_until("and a page cannot")
            lock = serif("written by the browser", 22, S.GREY).next_to(ret, DOWN, buff=0.12)
            self.play(FadeIn(lock), run_time=0.4)
            self.hold(vo)
        c5.ring.stop()
        clear(self)

        # 10 --------------------------------------------------------------- five cards in a row, files glow
        with self.voiceover(SAY[10]) as vo:
            qs = ["What runs on\njust demo?", "Where is the\nvoice agent?", "How does the\npage talk to it?",
                  "How does it\nget facts?", "Why can't\nstrangers use it?"]
            fs = ["docker-compose\n.mock.yml", "design.md:257", "design.md §7.3", "retriever.py",
                  "docker-compose\n.yml:101-104"]
            minis = VGroup()
            for i, (qq, ff) in enumerate(zip(qs, fs)):
                fr = RoundedRectangle(width=2.52, height=2.6, corner_radius=0.12, stroke_color=S.WHITE,
                                      stroke_width=2).set_fill(S.BG, 1)
                qt = serif(f"{i + 1}. {qq}", 21, S.YELLOW)
                ft = mono(ff, 20, S.GREY)
                for t in (qt, ft):
                    if t.width > 2.4:
                        t.scale_to_fit_width(2.4)
                qt.move_to(fr.get_top() + DOWN * 0.25, aligned_edge=UP)
                ft.move_to(fr.get_bottom() + UP * 0.25, aligned_edge=DOWN)
                g = VGroup(fr, qt, ft)
                g.f = ft
                minis.add(g)
            minis.arrange(RIGHT, buff=0.1).move_to(DOWN * 0.1)
            starts = [m.copy().move_to(ORIGIN).rotate((i - 2) * 0.06) for i, m in enumerate(minis)]
            for s in starts:
                self.add(s)
            self.play(*[Transform(s, m) for s, m in zip(starts, minis)], run_time=1.0)
            self.remove(*starts)
            self.add(minis)
            self.play(LaggedStart(*[m.f.animate.set_color(S.YELLOW) for m in minis], lag_ratio=0.15),
                      run_time=1.2)
            self.hold(vo)
        self.wait(0.8)
        clear(self)


# ------------------------------------------------------------------ small glyphs
def phone_glyph(color=S.WHITE) -> VGroup:
    body = RoundedRectangle(width=0.5, height=0.85, corner_radius=0.08, stroke_color=color, stroke_width=2.5)
    scr = Rectangle(width=0.36, height=0.5, stroke_width=0).set_fill(color, 0.25).move_to(body).shift(UP * 0.06)
    return VGroup(body, scr)


def envelope(color=S.WHITE, w=0.5, h=0.32) -> VGroup:
    r = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2).set_fill(S.BG, 1)
    flap = VMobject(stroke_color=color, stroke_width=2).set_points_as_corners(
        [r.get_corner(UL), r.get_center() + DOWN * h * 0.12, r.get_corner(UR)])
    return VGroup(r, flap)


def coin(size=0.42) -> VGroup:
    c = Circle(radius=size / 2, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.85)
    return VGroup(c, mono("$", 20, S.BG).move_to(c))
