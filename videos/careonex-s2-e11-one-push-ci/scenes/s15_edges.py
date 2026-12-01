"""S15 · A robot hand on the mouse II (RobotHand, second half: tricks at the page's edge). READ IN CODE
tests/system/test_user_flows.py:77-87 (hold: page.route + held[0].continue_()), :90-102 (forge: route.fulfill
status=502), :105-110 (origin https://evil.example -> 403 forbidden_origin; src/web/server.py:34, 104-105),
:152-163 (page.clock.install, route_web_socket(..., lambda ws: None), fast_forward("00:21"), "Unavailable",
"Could not connect to the voice provider"); tests/system/conftest.py:26-42 (CI -> pytest.fail, else pytest.skip).
MEASURED (no app on :8765): 11 skipped, exit 0 vs CI=true 11 errors, exit 1; voice -m integration: 168 deselected,
exit 5. Course versions: AC215 L9, 13:18; L21, 14:49.

1. Three states the mock stack cannot produce on demand; the hand moves to the page's network edge.
2. hold / forge / gag, each with its code panel, each filling a state slot.
3. The fake clock: fast_forward 21 s in one frame vs a real stopwatch; the pill turns Unavailable.
4. The bouncer: a POST from another site gets 403 forbidden_origin.
5. The second guard: skip locally, fail in CI (two MEASURED terminals).
6. Exit code 5 (MEASURED). PONDER P4.
7. A skip counts as green.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, NARRATION, NET_C, PASS_CHIP_C, QUERY_C, check_chip, course_tag, evidence_tag,
                    journey, mono, pause_and_ponder, sans, serif, status_badge, terminal, text_panel)

SAY = NARRATION["S15"]
EDGE_X = -0.45


# ------------------------------------------------------------------ local helpers
def code_box(lines: list[str], size: float = 20, **kw) -> VGroup:
    """text_panel that keeps indentation (Text drops leading spaces, so shift each row by its indent)."""
    pnl = text_panel([ln.lstrip(" ") for ln in lines], size=size, **kw)
    cw = mono("M" * 20, size).width / 20
    for row, ln in zip(pnl.rows, lines):
        row.shift(RIGHT * cw * (len(ln) - len(ln.lstrip(" "))))
    need = pnl.rows.get_right()[0] + 0.25 - pnl.bg.get_left()[0]
    if need > pnl.bg.width:
        left = pnl.bg.get_left()
        pnl.bg.stretch_to_fit_width(need).move_to(left, aligned_edge=LEFT)
    return pnl


def retitle(term: VGroup, text: str) -> None:
    """The kit's terminal title is 18 pt; swap in a 20 pt one."""
    term[2].become(sans(text, 20, S.GREY).move_to(term.bar).align_to(term.bar, RIGHT).shift(LEFT * 0.2))


def cursor(color=S.WHITE) -> VGroup:
    """The robot hand: a filled pointer arrow with a small antenna dot."""
    tip = Polygon([0, 0, 0], [0, -0.5, 0], [0.12, -0.38, 0], [0.22, -0.6, 0], [0.31, -0.56, 0], [0.21, -0.35, 0],
                  [0.37, -0.35, 0], stroke_color=S.BG, stroke_width=2).set_fill(color, 1)
    ant = VGroup(Line([0.3, -0.62, 0], [0.42, -0.78, 0], color=color, stroke_width=2),
                 Dot([0.44, -0.8, 0], radius=0.05, color=QUERY_C))
    return VGroup(tip, ant).set_z_index(10)


def point_at(hand: VGroup, p) -> Animation:
    p = p.get_center() if hasattr(p, "get_center") else np.array(p)
    return hand.animate.shift(p - hand[0].get_vertices()[0] + np.array([0.05, -0.05, 0]))


def envelope(color=S.WHITE, label: str | None = None, w=0.62, h=0.42) -> VGroup:
    body = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2.2).set_fill(S.BG, 1)
    flap = VMobject(stroke_color=color, stroke_width=2.2).set_points_as_corners(
        [body.get_corner(UL), body.get_center() + DOWN * 0.02, body.get_corner(UR)])
    g = VGroup(body, flap)
    if label:
        g.add(mono(label, 20, color).next_to(body, UP, buff=0.06))
    return g.set_z_index(6)


def page_window(w=5.6, h=4.4) -> VGroup:
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.14, stroke_color=S.GREY, stroke_width=2.5)
    bar = RoundedRectangle(width=w, height=0.42, corner_radius=0.12, stroke_width=0).set_fill(S.GREY_DARK, 1)
    bar.align_to(frame, UP)
    dots = VGroup(*[Dot(radius=0.05, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.09)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    name = sans("Chromium · the page", 20, S.WHITE).move_to(bar)
    L, T, R = frame.get_left()[0], bar.get_bottom()[1], frame.get_right()[0]
    pill_bg = RoundedRectangle(width=2.0, height=0.42, corner_radius=0.21, stroke_color=PASS_CHIP_C, stroke_width=2)
    pill_bg.move_to([R - 1.25, T - 0.4, 0])
    pill_t = sans("Connected", 20, PASS_CHIP_C).move_to(pill_bg)
    inp = RoundedRectangle(width=3.3, height=0.5, corner_radius=0.08, stroke_color=S.GREY, stroke_width=2)
    inp.move_to([L + 0.25 + 1.65, T - 1.2, 0])
    inp_t = serif("MLTSS income limit?", 22, S.GREY).move_to(inp)
    ask = RoundedRectangle(width=1.0, height=0.5, corner_radius=0.08, stroke_color=CODE_C, stroke_width=2
                           ).set_fill(CODE_C, 0.25).next_to(inp, RIGHT, buff=0.2)
    ask_t = sans("Ask", 20, S.WHITE).move_to(ask)
    ans = RoundedRectangle(width=w - 0.5, height=1.6, corner_radius=0.1, stroke_color=S.GREY_DARK, stroke_width=2)
    ans.move_to([frame.get_center()[0], T - 2.55, 0])
    g = VGroup(frame, bar, dots, name, pill_bg, pill_t, inp, inp_t, ask, ask_t, ans)
    g.frame, g.pill_bg, g.pill_t, g.ask, g.ans = frame, pill_bg, pill_t, VGroup(ask, ask_t), ans
    return g


def spinner(r=0.28) -> VGroup:
    return Arc(radius=r, start_angle=0, angle=1.5 * PI, stroke_color=S.WHITE, stroke_width=4)


def state_slot(label: str) -> VGroup:
    t = sans(label, 20, S.GREY)
    r = RoundedRectangle(width=t.width + 0.7, height=0.48, corner_radius=0.1, stroke_color=S.GREY, stroke_width=1.8)
    d = DashedVMobject(r, num_dashes=30)
    t.move_to(r).shift(RIGHT * 0.15)
    box = Square(0.2, stroke_color=S.GREY, stroke_width=2).move_to(r.get_left() + RIGHT * 0.25)
    g = VGroup(d, t, box)
    g.text, g.box, g.rect = t, box, r
    return g


def tick(slot: VGroup) -> list:
    m = VMobject(stroke_color=PASS_CHIP_C, stroke_width=4).set_points_as_corners(
        [[-0.1, 0, 0], [-0.03, -0.08, 0], [0.11, 0.1, 0]]).move_to(slot.box)
    return [Create(m), slot.text.animate.set_color(S.WHITE)], m


def clock_face(r=0.55, color=S.WHITE) -> VGroup:
    c = Circle(radius=r, stroke_color=color, stroke_width=3).set_fill(S.BG, 1)
    marks = VGroup(*[Line(ORIGIN, UP * 0.1, color=color, stroke_width=2).move_to(
        c.get_center() + (r - 0.1) * np.array([np.cos(a), np.sin(a), 0])).rotate(a - PI / 2)
        for a in np.linspace(0, 2 * PI, 12, endpoint=False)])
    hand = Line(c.get_center(), c.get_center() + UP * (r - 0.15), color=QUERY_C, stroke_width=4)
    g = VGroup(c, marks, hand)
    g.hand = hand
    return g


class PageEdges(VoiceScene):
    def construct(self):
        jr = journey("system", y=3.3, size=20)

        # 1 ---------------------------------------------------------------- three states, the page's edge
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(jr), run_time=0.4)
            win = page_window().move_to([-3.6, 0.35, 0])
            self.play(FadeIn(win), run_time=0.6)
            slots = VGroup(state_slot("slow search"), state_slot("broken search"),
                           state_slot("voice never answers")).arrange(RIGHT, buff=0.5).move_to([0, -2.6, 0])
            self.play(LaggedStart(*[FadeIn(s_, shift=UP * 0.1) for s_ in slots], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("So the robot")
            edge = DashedLine([EDGE_X, 2.5, 0], [EDGE_X, -2.0, 0], color=S.WHITE, stroke_width=3, dash_length=0.1)
            edge_l = sans("the page's edge", 20, S.WHITE).next_to(edge, UP, buff=0.05).shift(RIGHT * 0.2)
            bridge = VGroup(RoundedRectangle(width=2.0, height=0.9, corner_radius=0.12, stroke_color=CODE_C,
                                             stroke_width=2.5).set_fill(CODE_C, 0.08),
                            sans("BRIDGE", 20, CODE_C), mono("web", 22, S.WHITE))
            VGroup(bridge[1], bridge[2]).arrange(DOWN, buff=0.06).move_to(bridge[0])
            bridge.move_to([5.3, 1.75, 0])
            hand = cursor().move_to([2.0, -1.4, 0])
            self.play(Create(edge), FadeIn(edge_l), FadeIn(bridge), FadeIn(hand), run_time=0.7)
            self.play(point_at(hand, [EDGE_X, 1.3, 0]), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- hold, forge, gag
        ask_y = win.ask.get_center()[1]
        with self.voiceover(SAY[1]) as vo:
            # hold
            code = code_box(["held = []",
                             'page.route("**/api/ask",',
                             "    lambda route: held.append(route))",
                             "…",
                             "held[0].continue_()"], size=20).move_to([3.2, -0.55, 0])
            ref = mono("test_user_flows.py:77-87", 20, S.GREY).next_to(code, DOWN, buff=0.08).align_to(code, LEFT)
            self.play(FadeIn(code), FadeIn(ref), run_time=0.5)
            env = envelope(S.WHITE, "/api/ask").move_to(win.ask)
            self.play(FadeIn(env), run_time=0.2)
            self.play(env.animate.move_to([EDGE_X - 0.45, ask_y, 0]), point_at(hand, [EDGE_X - 0.2, ask_y, 0]),
                      run_time=0.6)
            sp = spinner().move_to(win.ans)
            self.play(Create(sp), win.ask.animate.set_opacity(0.35), run_time=0.3)
            self.play(Rotate(sp, -4 * PI, about_point=sp.get_arc_center()), run_time=1.6, rate_func=linear)
            vo.wait_until("and the spinner")
            self.play(Rotate(sp, -2 * PI, about_point=sp.get_arc_center()), Indicate(code.rows[4], color=QUERY_C),
                      run_time=0.8, rate_func=linear)
            self.play(env.animate.move_to(bridge.get_left() + LEFT * 0.4), FadeOut(sp),
                      win.ask.animate.set_opacity(1), run_time=0.6)
            a1, m1 = tick(slots[0])
            self.play(FadeOut(env), *a1, run_time=0.4)

            # forge
            vo.wait_until("It can forge")
            code2 = code_box(['page.route("**/api/ask",',
                              "    lambda route: route.fulfill(",
                              "        status=502, …))"], size=20).move_to([3.2, -0.55, 0])
            ref2 = mono("test_user_flows.py:90-102", 20, S.GREY).next_to(code2, DOWN, buff=0.08).align_to(code2,
                                                                                                         LEFT)
            env = envelope(S.WHITE, "/api/ask").move_to(win.ask)
            self.play(FadeOut(code), FadeOut(ref), FadeIn(code2), FadeIn(ref2), FadeIn(env), run_time=0.5)
            self.play(env.animate.move_to([EDGE_X - 0.45, ask_y, 0]), run_time=0.5)
            red = envelope(BAD_C, "502").move_to([EDGE_X - 0.45, ask_y, 0])
            self.play(FadeOut(env), FadeIn(red), run_time=0.3)
            self.play(red.animate.move_to(win.ans.get_center() + UP * 0.3), run_time=0.6)
            err = VGroup(RoundedRectangle(width=3.4, height=0.6, corner_radius=0.08, stroke_color=BAD_C,
                                          stroke_width=2.5).set_fill(BAD_C, 0.15),
                         sans("error message shown", 20, BAD_C)).move_to(win.ans)
            err[1].move_to(err[0])
            self.play(FadeOut(red), FadeIn(err, scale=0.9), run_time=0.4)
            a2, m2 = tick(slots[1])
            self.play(*a2, run_time=0.4)

            # gag
            vo.wait_until("Or it can accept")
            code3 = code_box(['page.route_web_socket("**/ws/voice",',
                              "    lambda ws: None)"], size=20).move_to([3.2, -0.55, 0])
            ref3 = mono("test_user_flows.py:152-163", 20, S.GREY).next_to(code3, DOWN, buff=0.08).align_to(code3,
                                                                                                          LEFT)
            self.play(FadeOut(code2), FadeOut(ref2), FadeOut(err), FadeIn(code3), FadeIn(ref3), run_time=0.5)
            wy = 1.75
            x0 = win.frame.get_right()[0]
            inside = VGroup(Line([x0, wy + 0.07, 0], [EDGE_X, wy + 0.07, 0], color=NET_C, stroke_width=3),
                            Line([x0, wy - 0.07, 0], [EDGE_X, wy - 0.07, 0], color=NET_C, stroke_width=3))
            outside = VGroup(Line([EDGE_X, wy + 0.07, 0], [bridge.get_left()[0], wy + 0.07, 0], color=S.GREY_DARK,
                                  stroke_width=3),
                             Line([EDGE_X, wy - 0.07, 0], [bridge.get_left()[0], wy - 0.07, 0], color=S.GREY_DARK,
                                  stroke_width=3))
            ws_l = mono("/ws/voice", 20, NET_C).next_to(outside, UP, buff=0.1)
            self.play(Create(inside), Create(outside), FadeIn(ws_l), point_at(hand, [EDGE_X + 0.05, wy, 0]),
                      run_time=0.6)
            vo.wait_until("and then say nothing")
            for _ in range(2):
                t = Dot(radius=0.07, color=NET_C).move_to([x0, wy + 0.07, 0])
                self.play(t.animate.move_to([EDGE_X, wy + 0.07, 0]), run_time=0.6, rate_func=linear)
                self.play(FadeOut(t, scale=0.3), run_time=0.2)
            silent = sans("…silence", 20, S.GREY).next_to(outside, DOWN, buff=0.1)
            a3, m3 = tick(slots[2])
            self.play(FadeIn(silent), *a3, run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the fake clock
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(code3, ref3, slots, m1, m2, m3)), run_time=0.4)
            pt = sans("Connecting…", 20, S.GREY).move_to(win.pill_t)
            self.play(Transform(win.pill_t, pt), win.pill_bg.animate.set_stroke(S.GREY), run_time=0.4)
            wall = clock_face().move_to(win.ans.get_center() + RIGHT * 1.6 + UP * 0.12)
            wl = sans("page clock", 20, S.WHITE).next_to(wall, DOWN, buff=0.08)
            watch = clock_face(color=S.GREY).move_to([0.9, -2.3, 0])
            watch_l = sans("real stopwatch", 20, S.GREY).next_to(watch, DOWN, buff=0.08)
            self.play(FadeIn(wall), FadeIn(wl), FadeIn(watch), FadeIn(watch_l), run_time=0.5)
            vo.wait_until("it installs a fake clock")
            code4 = code_box(["page.clock.install()",
                              "page.route_web_socket(…,",
                              "    lambda ws: None)",
                              'page.clock.fast_forward("00:21")'], size=20).move_to([3.2, -0.05, 0])
            self.play(FadeIn(code4), point_at(hand, wall), run_time=0.5)
            vo.wait_until("and jumps it forward")
            ff = mono("+21 s", 26, QUERY_C).next_to(wall, LEFT, buff=0.2)
            self.play(Rotate(wall.hand, -21 / 60 * 2 * PI * 8, about_point=wall[0].get_center()),
                      Rotate(watch.hand, -0.05, about_point=watch[0].get_center()), FadeIn(ff), run_time=0.4)
            sw_t = mono("0.4 s", 22, S.GREY).next_to(watch, RIGHT, buff=0.2)
            self.play(FadeIn(sw_t), run_time=0.3)
            vo.wait_until("Time itself")
            td = serif("time itself becomes a test double", 26, QUERY_C).move_to([3.7, -1.45, 0])
            self.play(FadeIn(td), run_time=0.4)
            vo.wait_until("and the pill")
            un = sans("Unavailable", 20, BAD_C).move_to(win.pill_t)
            msg = serif("Could not connect to the voice provider", 22, BAD_C).move_to(win.ans.get_center() +
                                                                                    LEFT * 0.8 + DOWN * 0.45)
            if msg.width > 3.2:
                msg = VGroup(serif("Could not connect to", 22, BAD_C), serif("the voice provider", 22, BAD_C)
                             ).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
                msg.move_to(win.ans.get_center() + LEFT * 0.9)
            self.play(Transform(win.pill_t, un), win.pill_bg.animate.set_stroke(BAD_C), FadeOut(ff), FadeIn(msg),
                      run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the bouncer at the bridge
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not jr], run_time=0.5)
            head = VGroup(sans("typed path (/api/ask), HTTP POST", 22, S.WHITE), mono("→ 403", 22, BAD_C)
                          ).arrange(RIGHT, buff=0.2).move_to([0, 2.6, 0])
            evil = VGroup(RoundedRectangle(width=3.0, height=1.2, corner_radius=0.12, stroke_color=S.GREY,
                                           stroke_width=2.5),
                          sans("ANOTHER WEBSITE", 20, S.GREY), mono("evil.example", 22, S.WHITE))
            VGroup(evil[1], evil[2]).arrange(DOWN, buff=0.08).move_to(evil[0])
            evil.move_to([-4.6, 0.9, 0])
            br = VGroup(RoundedRectangle(width=3.0, height=1.2, corner_radius=0.12, stroke_color=CODE_C,
                                         stroke_width=2.5).set_fill(CODE_C, 0.08),
                        sans("BRIDGE", 20, CODE_C), mono("web", 22, S.WHITE))
            VGroup(br[1], br[2]).arrange(DOWN, buff=0.08).move_to(br[0])
            br.move_to([4.4, 0.9, 0])
            door = Line(br.get_left() + UP * 0.6, br.get_left() + DOWN * 0.6, color=BAD_C, stroke_width=6)
            self.play(FadeIn(head), FadeIn(evil), FadeIn(br), run_time=0.6)
            vo.wait_until("A typed question")
            env = envelope(S.WHITE).move_to(evil.get_right() + RIGHT * 0.5)
            hdr = mono('origin: https://evil.example', 20, QUERY_C).move_to([0, 0.1, 0])
            path = Arrow(evil.get_right(), br.get_left(), buff=0.1, color=S.GREY, stroke_width=2.5)
            self.play(GrowArrow(path), FadeIn(env), FadeIn(hdr), run_time=0.4)
            self.play(env.animate.move_to(br.get_left() + LEFT * 0.5), run_time=1.1)
            grp = env
            vo.wait_until("is refused")
            self.play(Create(door), run_time=0.3)
            badge = status_badge("403", size=22)
            fo = mono("forbidden_origin", 20, BAD_C)
            reply = VGroup(badge, fo).arrange(RIGHT, buff=0.15).move_to(grp)
            self.play(FadeOut(grp), FadeIn(reply), run_time=0.3)
            self.play(reply.animate.move_to([0, -0.45, 0]), run_time=0.8)
            code5 = code_box(['page.request.post(f"{BASE}/api/ask", …,',
                              '    headers={"origin": "https://evil.example"})'], size=20).move_to([0, -1.35, 0])
            ref5 = mono("test_user_flows.py:105-110 · server.py:34, 104-105", 20, S.GREY).next_to(code5, DOWN,
                                                                                                buff=0.08)
            self.play(FadeIn(code5), FadeIn(ref5), run_time=0.5)
            vo.wait_until("because the bridge")
            own = serif("the bridge serves only its own page", 24, S.WHITE).move_to([0, 1.95, 0])
            gl = serif("the spoken path's WebSocket handshake from a foreign site is not tested here", 22, S.GREY)
            gl.move_to([0, -3.05, 0])
            self.play(FadeIn(own), FadeIn(gl), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- skip locally, fail in CI
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not jr], run_time=0.5)
            guard = code_box(["if os.environ.get(\"CI\"):",
                              "    pytest.fail(…)",
                              "else:",
                              "    pytest.skip(\"… just demo …\")"], size=20).move_to([-2.2, 1.85, 0])
            gref = mono("tests/system/conftest.py:26-42", 20, S.GREY).next_to(guard, DOWN, buff=0.08).align_to(
                guard, LEFT)
            ct = course_tag("L9", "13:18")
            ct.move_to([6.45 - ct.width / 2, 2.6, 0])
            self.play(FadeIn(guard), FadeIn(gref), FadeIn(ct), run_time=0.5)
            vo.wait_until("Locally")
            t1 = terminal(["$ pytest tests/system", "11 skipped", "exit=0"], title="laptop, no app on :8765",
                          size=20, width=4.6, colors={1: S.GREY, 2: S.GREY})
            t1.move_to([-3.3, -1.2, 0])
            retitle(t1, "laptop, no app on :8765")
            self.play(FadeIn(t1), run_time=0.5)
            dashes = VGroup(*[Line(LEFT * 0.09, RIGHT * 0.09, color=S.GREY, stroke_width=4) for _ in range(11)]
                            ).arrange(RIGHT, buff=0.08).next_to(t1, DOWN, buff=0.2)
            self.play(LaggedStart(*[FadeIn(d) for d in dashes], lag_ratio=0.08), run_time=0.8)
            vo.wait_until("In CI")
            t2 = terminal(["$ CI=true pytest tests/system", "11 errors", "exit=1"], title="CI=true, no app on :8765",
                          size=20, width=5.3, colors={1: BAD_C, 2: BAD_C})
            t2.move_to([3.6, -1.2, 0])
            retitle(t2, "CI=true, no app on :8765")
            xs = VGroup(*[VGroup(Line([-0.07, -0.07, 0], [0.07, 0.07, 0], color=BAD_C, stroke_width=3),
                                 Line([-0.07, 0.07, 0], [0.07, -0.07, 0], color=BAD_C, stroke_width=3))
                          for _ in range(11)]).arrange(RIGHT, buff=0.1).next_to(t2, DOWN, buff=0.2)
            meas = evidence_tag("measured").move_to([0, -3.15, 0])
            self.play(FadeIn(t2), FadeIn(meas), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(x) for x in xs], lag_ratio=0.08), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- exit code 5, then ponder
        with self.voiceover(SAY[5]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not jr], run_time=0.5)
            ct2 = course_tag("L21", "14:49")
            ct2.move_to([6.45 - ct2.width / 2, 2.6, 0])
            t3 = terminal(["$ uv run --directory src/voice pytest -m integration", "168 deselected", "exit=5"],
                          title="MEASURED", size=20, colors={1: S.GREY, 2: BAD_C})
            t3.move_to([0, 1.1, 0])
            retitle(t3, "MEASURED")
            self.play(FadeIn(ct2), FadeIn(t3), run_time=0.5)
            vo.wait_until("Ask it for")
            cards = VGroup(*[Rectangle(width=0.14, height=0.2, stroke_width=0).set_fill(S.GREY, 0.8)
                             for _ in range(168)]).arrange_in_grid(rows=6, buff=0.05).move_to([0, -1.2, 0])
            self.play(FadeIn(cards), run_time=0.4)
            vo.wait_until("and it exits")
            self.play(LaggedStart(*[c.animate.shift(DOWN * 0.5).set_opacity(0) for c in cards], lag_ratio=0.005),
                      run_time=1.0)
            self.remove(cards)
            empty = serif("nothing ran", 24, S.GREY).move_to([-1.6, -1.2, 0])
            red = check_chip("exit 5 = red", "failed", size=22).move_to([1.6, -1.2, 0])
            self.play(FadeIn(empty), FadeIn(red, scale=0.9), run_time=0.5)
            vo.wait_until("Your turn")
            self.play(FadeOut(VGroup(t3, empty, red, ct2)), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        ponder = pause_and_ponder(self, "Locally the system tests skip;\nin CI they fail. Why?", seconds=8)

        # 7 ---------------------------------------------------------------- a skip counts as green
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(ponder), run_time=0.5)
            sk = check_chip("11 skipped", "skipped", size=24).move_to([-3.0, 1.2, 0])
            self.play(FadeIn(sk), run_time=0.4)
            green = check_chip("system", "passed", size=24).move_to(sk)
            cap = serif("a skip is green", 28, S.WHITE).next_to(sk, DOWN, buff=0.35)
            self.play(ReplacementTransform(sk, green), FadeIn(cap), run_time=0.8)
            vo.wait_until("In CI")
            ci = check_chip("system", "failed", size=24).move_to([3.0, 1.2, 0])
            ci_cap = VGroup(serif("in CI: an empty run", 24, S.GREY), serif("must not look like success", 24, S.GREY)
                            ).arrange(DOWN, buff=0.06).next_to(ci, DOWN, buff=0.35)
            self.play(FadeIn(ci, scale=0.9), FadeIn(ci_cap), run_time=0.6)
            vo.wait_until("On your laptop")
            lap = VGroup(check_chip("skipped", "skipped", size=22),
                         serif("reason: start just demo", 24, S.GREY)).arrange(RIGHT, buff=0.25).move_to([0, -1.6, 0])
            lap_cap = serif("on your laptop: a skip with a reason helps", 24, S.WHITE).next_to(lap, DOWN, buff=0.25)
            self.play(FadeIn(lap), FadeIn(lap_cap), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
