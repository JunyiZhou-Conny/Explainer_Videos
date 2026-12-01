"""S14 · A robot hand on the mouse I (RobotHand, first half). READ IN CODE .github/workflows/ci.yml:198-219 (the
system job: COMPOSE_FILE with the mock sheet, docker compose up --build --wait --wait-timeout 180, the mock-mode
guard on /api/status, playwright install, pytest with --screenshot=only-on-failure --tracing=retain-on-failure);
docker-compose.yml:105-109, 156-163 (the two health checks); tests/system/test_user_flows.py:27-53
(test_a_voice_call_end_to_end); tests/system/conftest.py:1-4 (imports nothing from src/). TEAM NOTES: five CI
screenshots in docs/milestone4/ci/system-screenshots/ (drawn here as schematic frames).

1. The system job = just demo + a robot: both containers up with the mock sheet; --wait watches two oven lights.
2. The guard: curl /api/status -> {"mock": true} passes; a false would fail the job on purpose.
3. RobotHand: Chromium, question.wav plugged into the mic, the hand walks the voice-call test; a testid log.
4. data-testid vs a style class; the WebSocket as a phone line to the bridge.
5. Only the URL; a screenshot and a trace kept on failure.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, LIB_C, NARRATION, NET_C, PASS_CHIP_C, QUERY_C, STORE_C, check_chip, course_tag,
                    evidence_tag, journey, mark_ok, mono, runner_box, sans, serif, stamp, text_panel)

SAY = NARRATION["S14"]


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


def mic_icon(color=S.WHITE, h=0.5):
    cap = RoundedRectangle(width=h * 0.45, height=h * 0.7, corner_radius=h * 0.22, stroke_color=color,
                           stroke_width=2.5)
    arc = Arc(radius=h * 0.38, start_angle=PI, angle=PI, stroke_color=color, stroke_width=2.5)
    arc.move_to(cap.get_center() + DOWN * h * 0.18)
    stem = Line(arc.get_bottom(), arc.get_bottom() + DOWN * h * 0.2, color=color, stroke_width=2.5)
    return VGroup(cap, arc, stem)


def cassette(label="question.wav", w=1.5, h=0.9):
    body = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=S.WHITE, stroke_width=2.5)
    win = RoundedRectangle(width=w * 0.6, height=h * 0.32, corner_radius=0.06, stroke_color=S.GREY,
                           stroke_width=1.5).move_to(body).shift(DOWN * h * 0.08)
    reels = VGroup(*[Circle(radius=h * 0.11, stroke_color=S.WHITE, stroke_width=2).move_to(win.get_center() + RIGHT * dx)
                     for dx in (-w * 0.17, w * 0.17)])
    lab = mono(label, 20, S.WHITE).next_to(body, DOWN, buff=0.08)
    return VGroup(body, win, reels, lab)


def cursor(color=S.WHITE) -> VGroup:
    """The robot hand: a filled pointer arrow with a small antenna dot (a robot, not a person)."""
    tip = Polygon([0, 0, 0], [0, -0.5, 0], [0.12, -0.38, 0], [0.22, -0.6, 0], [0.31, -0.56, 0], [0.21, -0.35, 0],
                  [0.37, -0.35, 0], stroke_color=S.BG, stroke_width=2).set_fill(color, 1)
    ant = VGroup(Line([0.3, -0.62, 0], [0.42, -0.78, 0], color=color, stroke_width=2),
                 Dot([0.44, -0.8, 0], radius=0.05, color=QUERY_C))
    g = VGroup(tip, ant).set_z_index(10)
    g.tip_point = lambda: tip.get_vertices()[0]
    return g


def point_at(hand: VGroup, target) -> Animation:
    p = target.get_center() if hasattr(target, "get_center") else target
    return hand.animate.shift(np.array(p) - hand[0].get_vertices()[0] + np.array([0.05, -0.05, 0]))


def chromium_page(w=7.4, h=5.4, center=(0, 0, 0)):
    """A schematic Chromium window with the CareOneX page. Returns the group with named parts."""
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.14, stroke_color=S.GREY, stroke_width=2.5)
    frame.move_to(np.array(center, dtype=float))
    bar = RoundedRectangle(width=w, height=0.42, corner_radius=0.12, stroke_width=0).set_fill(S.GREY_DARK, 1)
    bar.move_to(frame).align_to(frame, UP)
    dots = VGroup(*[Dot(radius=0.05, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.09)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    name = sans("Chromium · 1280 × 800", 20, S.WHITE).move_to(bar)
    g = VGroup(frame, bar, dots, name)
    L, T = frame.get_left()[0], bar.get_bottom()[1]
    # pill (top right)
    g.pill_text = sans("Idle", 20, S.GREY)
    pill_bg = RoundedRectangle(width=2.85, height=0.42, corner_radius=0.21, stroke_color=S.GREY, stroke_width=2)
    pill_bg.move_to([frame.get_right()[0] - 1.6, T - 0.42, 0])
    g.pill_text.move_to(pill_bg)
    g.pill = VGroup(pill_bg, g.pill_text)
    title = sans("CareOneX · voice", 22, CODE_C).move_to([L + 1.35, T - 0.42, 0])
    # buttons (left column)
    def button(label, color):
        t = sans(label, 20, S.WHITE)
        b = RoundedRectangle(width=1.8, height=0.5, corner_radius=0.1, stroke_color=color, stroke_width=2
                             ).set_fill(color, 0.25)
        t.move_to(b)
        return VGroup(b, t)
    g.start = button("Start call", PASS_CHIP_C).move_to([L + 1.25, T - 1.25, 0])
    g.end = button("End call", BAD_C).move_to([L + 1.25, T - 2.55, 0])
    # transcript (middle)
    tx = RoundedRectangle(width=3.3, height=3.4, corner_radius=0.1, stroke_color=S.GREY_DARK, stroke_width=2)
    tx.move_to([L + 3.95, T - 2.6, 0])
    g.tx_frame = tx
    g.tool = VGroup(RoundedRectangle(width=3.22, height=0.45, corner_radius=0.08, stroke_color=LIB_C,
                                     stroke_width=2), mono("lookup_program_info", 20, LIB_C))
    g.tool[1].move_to(g.tool[0])
    g.tool.move_to([tx.get_center()[0], tx.get_top()[1] - 0.45, 0])
    g.msgs = VGroup(*[VGroup(RoundedRectangle(width=2.5, height=0.62, corner_radius=0.12, stroke_color=c,
                                              stroke_width=2).set_fill(c, 0.1)) for c in (S.WHITE, CODE_C)])
    for m, (who, al) in zip(g.msgs, (("you", LEFT), ("assistant", RIGHT))):
        m.add(sans(who, 20, S.GREY).move_to(m[0]))
    g.msgs.arrange(DOWN, buff=0.25).next_to(g.tool, DOWN, buff=0.45)
    g.msgs[0].shift(LEFT * 0.12)
    g.msgs[1].shift(RIGHT * 0.12)
    # sources (right column)
    sx = frame.get_right()[0] - 0.95
    g.tab = VGroup(RoundedRectangle(width=1.4, height=0.42, corner_radius=0.08, stroke_color=S.GREY,
                                    stroke_width=2), sans("Sources", 20, S.WHITE))
    g.tab[1].move_to(g.tab[0])
    g.tab.move_to([sx, T - 1.2, 0])
    g.sources = VGroup(*[RoundedRectangle(width=1.4, height=0.3, corner_radius=0.06, stroke_color=STORE_C,
                                          stroke_width=1.6).set_fill(STORE_C, 0.2) for _ in range(5)])
    g.sources.arrange(DOWN, buff=0.12).next_to(g.tab, DOWN, buff=0.2)
    g.add(title, g.pill, g.start, g.end, tx, g.tab)
    g.frame = frame
    return g


def mini_shot(i: int, label: str) -> VGroup:
    """A small schematic screenshot frame."""
    f = RoundedRectangle(width=2.2, height=1.4, corner_radius=0.08, stroke_color=S.GREY, stroke_width=2)
    bar = Rectangle(width=2.2, height=0.18, stroke_width=0).set_fill(S.GREY_DARK, 1).align_to(f, UP)
    body = VGroup(*[Rectangle(width=w, height=0.1, stroke_width=0).set_fill(c, 0.6)
                    for w, c in ((1.5, CODE_C), (1.1, S.GREY), (1.3, STORE_C))]).arrange(DOWN, buff=0.15,
                                                                                         aligned_edge=LEFT)
    body.move_to(f).shift(DOWN * 0.1)
    lab = mono(label, 20, S.GREY).next_to(f, DOWN, buff=0.08)
    return VGroup(f, bar, body, lab)


class RobotHand(VoiceScene):
    def construct(self):
        jr = journey("system", y=3.3, size=20)

        # 1 ---------------------------------------------------------------- the system job: just demo + a robot
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(jr), run_time=0.4)
            steps = code_box(["system:",
                              "  needs: build",
                              "  env:",
                              "    COMPOSE_FILE:",
                              "      docker-compose.yml:",
                              "      docker-compose.mock.yml",
                              "  steps:",
                              "    - docker compose up --build",
                              "        --wait --wait-timeout 180",
                              "    - guard: /api/status, mock?",
                              "    - playwright install chromium",
                              "    - pytest tests/system"], size=20)
            steps.move_to([-3.55, 0.05, 0])
            src = VGroup(mono("ci.yml:198-219", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            src.next_to(steps, DOWN, buff=0.12).align_to(steps, LEFT)
            self.play(FadeIn(steps), FadeIn(src), run_time=0.6)
            demo = VGroup(mono("just demo", 26, S.WHITE), mono("+", 26, S.GREY), sans("a robot", 26, QUERY_C)
                          ).arrange(RIGHT, buff=0.2).move_to([3.3, 2.45, 0])
            self.play(FadeIn(demo, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("It starts both")
            hl = SurroundingRectangle(VGroup(steps.rows[3], steps.rows[5]), color=QUERY_C, buff=0.05,
                                      stroke_width=2)
            run = runner_box(width=5.4, height=3.6, sub="system", size=20).move_to([3.3, -0.35, 0])
            ctrs = VGroup()
            for name in ("web", "retrieve"):
                b = RoundedRectangle(width=2.1, height=1.5, corner_radius=0.12, stroke_color=CODE_C, stroke_width=2.5
                                     ).set_fill(CODE_C, 0.08)
                t = VGroup(sans("CONTAINER", 20, CODE_C), mono(name, 22, S.WHITE)).arrange(DOWN, buff=0.08)
                t.move_to(b).shift(UP * 0.25)
                light = Circle(radius=0.14, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARK, 1)
                light.move_to(b).shift(DOWN * 0.42 + LEFT * 0.6)
                state = sans("starting", 22, S.GREY).next_to(light, RIGHT, buff=0.15)
                c = VGroup(b, t, light, state)
                c.light, c.state = light, state
                ctrs.add(c)
            ctrs.arrange(RIGHT, buff=0.4).move_to(run.frame).shift(DOWN * 0.15)
            sheet = VGroup(RoundedRectangle(width=4.7, height=0.4, corner_radius=0.06, stroke_color=QUERY_C,
                                            stroke_width=2).set_fill(QUERY_C, 0.12),
                           mono("docker-compose.mock.yml on top", 20, QUERY_C))
            sheet[1].move_to(sheet[0])
            sheet.next_to(ctrs, UP, buff=0.15)
            self.play(Create(hl), FadeIn(run), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in ctrs], lag_ratio=0.3), run_time=0.8)
            self.play(FadeIn(sheet, shift=DOWN * 0.4), run_time=0.6)
            vo.wait_until("and waits until")
            hl2 = SurroundingRectangle(VGroup(steps.rows[7], steps.rows[8]), color=QUERY_C, buff=0.05,
                                       stroke_width=2)
            wait_l = mono("--wait  watches both lights", 20, QUERY_C).next_to(run.frame, DOWN, buff=0.12)
            self.play(ReplacementTransform(hl, hl2), FadeIn(wait_l), run_time=0.5)
            for c, dt in zip(ctrs, (0.9, 0.5)):
                new = sans("healthy", 22, PASS_CHIP_C).move_to(c.state, aligned_edge=LEFT)
                self.play(c.light.animate.set_fill(PASS_CHIP_C, 1).set_stroke(PASS_CHIP_C),
                          Transform(c.state, new), run_time=dt)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the guard
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(steps, src, hl2, demo, wait_l, sheet)), run_time=0.5)
            self.play(FadeOut(run), ctrs.animate.move_to([4.2, 1.6, 0]), run_time=0.6)
            guard = code_box(["curl -fsS localhost:8765/api/status \\",
                              "  | python3 -c '…",
                              "    assert s.get(\"mock\") is True …'"], size=20)
            guard.bg.set_stroke(BAD_C, 3)
            guard.move_to([-2.9, 1.6, 0])
            cap = serif("refuse to test anything but mock mode", 24, BAD_C).next_to(guard, DOWN, buff=0.2)
            cap.align_to(guard, LEFT)
            self.play(FadeIn(guard), FadeIn(cap), run_time=0.6)
            tok = Dot(radius=0.1, color=QUERY_C).move_to(guard.get_right() + RIGHT * 0.15).set_z_index(5)
            web = ctrs[0]
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(web[0].get_left() + RIGHT * 0.15), run_time=0.7)
            reply = VGroup(RoundedRectangle(width=2.2, height=0.42, corner_radius=0.08, stroke_color=S.WHITE,
                                            stroke_width=2).set_fill(S.BG, 1), mono('{"mock": true}', 20, S.WHITE))
            reply[1].move_to(reply[0])
            reply.move_to(tok)
            self.play(FadeOut(tok), FadeIn(reply), run_time=0.3)
            self.play(reply.animate.move_to([-3.3, -0.55, 0]), run_time=0.8)
            ok = check_chip("guard passed", "passed").next_to(reply, RIGHT, buff=0.3)
            self.play(FadeIn(ok, scale=0.9), run_time=0.4)
            vo.wait_until("If not")
            bad = VGroup(RoundedRectangle(width=2.3, height=0.42, corner_radius=0.08, stroke_color=BAD_C,
                                          stroke_width=2).set_fill(S.BG, 1), mono('{"mock": false}', 20, BAD_C))
            bad[1].move_to(bad[0])
            bad.move_to([-3.3, -1.45, 0])
            if_l = serif("if it said", 24, S.GREY).next_to(bad, LEFT, buff=0.2)
            fail = check_chip("system", "failed").next_to(bad, RIGHT, buff=0.3)
            self.play(FadeIn(if_l), FadeIn(bad), run_time=0.4)
            self.play(FadeIn(fail, scale=0.9), run_time=0.4)
            st = stamp("fails on purpose", BAD_C, size=24).next_to(fail, RIGHT, buff=0.3)
            self.play(FadeIn(st, scale=1.4), run_time=0.4)
            vo.wait_until("A system test that")
            note = VGroup(serif("it reads web's flag; retrieve is held to mock by the", 22, S.GREY),
                          serif("same override file and its own tripwire", 22, S.GREY)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([0, -2.75, 0])
            self.play(FadeIn(note), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the robot hand walks the call
        with self.voiceover(SAY[2]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not jr], run_time=0.5)
            win = chromium_page(center=(-2.55, -0.35, 0))
            pw = VGroup(sans("PLAYWRIGHT", 20, QUERY_C), serif("drives a real browser from code", 22, S.GREY)
                        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([4.15, 2.5, 0])
            self.play(FadeIn(pw), run_time=0.4)
            vo.wait_until("opens Chromium")
            self.play(FadeIn(win, scale=0.97), run_time=0.7)
            mic = mic_icon(h=0.55).move_to([2.25, 1.4, 0])
            cas = cassette().move_to([4.6, 1.3, 0])
            self.play(FadeIn(mic), FadeIn(cas), run_time=0.4)
            vo.wait_until("plugs our recording")
            wire = Line(cas[0].get_left(), mic.get_right() + RIGHT * 0.05, color=S.WHITE, stroke_width=3)
            mic_l = Line(mic.get_left(), win.frame.get_right() + [0, 1.75, 0], color=S.WHITE, stroke_width=3)
            self.play(Create(wire), Create(mic_l), cas.animate.shift(LEFT * 0.2), run_time=0.6)
            # the testid log (right column)
            log_t = sans("data-testid it touches", 20, S.GREY).move_to([4.3, 0.2, 0])
            log_rows = VGroup()
            log_y = -0.2
            hand = cursor().move_to([0.6, -2.0, 0])
            self.play(FadeIn(log_t), FadeIn(hand), run_time=0.4)

            def log(text, color=S.WHITE):
                nonlocal log_y
                r = mono(text, 20, color).move_to([2.55, log_y, 0], aligned_edge=LEFT)
                log_y -= 0.38
                log_rows.add(r)
                return FadeIn(r, shift=LEFT * 0.1)

            vo.wait_until("start the call")
            self.play(point_at(hand, win.start), run_time=0.6)
            self.play(Indicate(win.start, color=PASS_CHIP_C, scale_factor=1.08), log("start-call"), run_time=0.5)
            vo.wait_until("see connected")
            conn = sans("Connected", 20, PASS_CHIP_C).move_to(win.pill_text)
            self.play(point_at(hand, win.pill), Transform(win.pill_text, conn),
                      win.pill[0].animate.set_stroke(PASS_CHIP_C), run_time=0.6)
            self.play(log("connection-pill"), run_time=0.3)
            vo.wait_until("watch the lookup")
            self.play(point_at(hand, win.tool), FadeIn(win.tool), run_time=0.6)
            fin = mono("status=finished", 20, PASS_CHIP_C).next_to(win.tool, DOWN, buff=0.06)
            self.play(win.tool[0].animate.set_fill(LIB_C, 0.2), FadeIn(fin), log("tool-call"), run_time=0.5)
            vo.wait_until("read the transcript")
            self.play(point_at(hand, win.msgs[0]), LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in win.msgs],
                                                                lag_ratio=0.4), run_time=0.8)
            self.play(log("transcript-message ×2"), run_time=0.3)
            vo.wait_until("open the sources")
            self.play(point_at(hand, win.tab), run_time=0.5)
            self.play(win.tab[0].animate.set_fill(S.GREY, 0.3),
                      LaggedStart(*[FadeIn(s_, shift=DOWN * 0.05) for s_ in win.sources], lag_ratio=0.15),
                      log("sources-tab"), run_time=0.8)
            self.play(log("source-item ×5"), run_time=0.3)
            vo.wait_until("and end the call")
            self.play(point_at(hand, win.end), run_time=0.5)
            ended = sans("Conversation ended", 20, S.GREY).move_to(win.pill_text)
            self.play(Indicate(win.end, color=BAD_C, scale_factor=1.08), Transform(win.pill_text, ended),
                      win.pill[0].animate.set_stroke(S.GREY), log("end-call"), run_time=0.6)
            done = mono("test_a_voice_call_end_to_end", 20, PASS_CHIP_C).move_to([4.05, -2.95, 0])
            self.play(FadeIn(done), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- name tags, and the phone line
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(log_t, log_rows, done, pw, cas, wire, mic, mic_l)), run_time=0.4)
            g1 = VGroup(mono("data-testid", 22, QUERY_C),
                        serif("a name tag on a page element,", 22, S.GREY),
                        serif("agreed with the frontend for tests", 22, S.GREY)
                        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([4.0, 2.35, 0])
            tagl = mono("start-call", 20, QUERY_C).next_to(win.start, DOWN, buff=0.1)
            tagl.align_to(win.start, LEFT)
            self.play(FadeIn(g1), FadeIn(tagl), point_at(hand, win.end.get_center() + DOWN * 0.9 + LEFT * 0.4), run_time=0.6)
            good = mono('get_by_test_id("start-call")', 20, S.WHITE).move_to([4.2, 1.2, 0])
            ok = mark_ok(0.3, PASS_CHIP_C).next_to(good, LEFT, buff=0.15)
            vo.wait_until("and never by a style class")
            badc = mono('locator(".btn-primary")', 20, S.GREY).move_to([4.0, 0.55, 0]).align_to(good, LEFT)
            cross = Line(badc.get_left() + LEFT * 0.05, badc.get_right() + RIGHT * 0.05, color=BAD_C, stroke_width=4)
            self.play(FadeIn(good), FadeIn(ok), FadeIn(badc), run_time=0.5)
            self.play(Create(cross), run_time=0.4)
            vo.wait_until("so a redesign")
            # a redesign: the button changes look, the name tag stays
            self.play(win.start[0].animate.set_fill(CODE_C, 0.4).set_stroke(CODE_C).stretch(1.1, 0),
                      run_time=0.6)
            self.play(Indicate(tagl, color=QUERY_C), run_time=0.6)
            vo.wait_until("The voice line")
            self.play(FadeOut(VGroup(g1, good, ok, badc, cross)), run_time=0.4)
            bridge = VGroup(RoundedRectangle(width=2.2, height=1.1, corner_radius=0.12, stroke_color=CODE_C,
                                             stroke_width=2.5).set_fill(CODE_C, 0.08),
                            sans("BRIDGE", 20, CODE_C), mono("web", 22, S.WHITE))
            VGroup(bridge[1], bridge[2]).arrange(DOWN, buff=0.08).move_to(bridge[0])
            bridge.move_to([4.9, -1.3, 0])
            y = -1.3
            x0 = win.frame.get_right()[0]
            l1 = Line([x0, y + 0.07, 0], [bridge.get_left()[0], y + 0.07, 0], color=NET_C, stroke_width=3)
            l2 = Line([x0, y - 0.07, 0], [bridge.get_left()[0], y - 0.07, 0], color=NET_C, stroke_width=3)
            ws = mono("/ws/voice", 20, NET_C).next_to(VGroup(l1, l2), UP, buff=0.12)
            self.play(FadeIn(bridge), Create(l1), Create(l2), FadeIn(ws), run_time=0.7)
            g2 = VGroup(sans("WEBSOCKET", 20, NET_C),
                        serif("the phone line the page holds open", 22, S.GREY),
                        serif("to the bridge for the whole call", 22, S.GREY)
                        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([3.95, 1.2, 0])
            self.play(FadeIn(g2), run_time=0.4)
            for _ in range(2):
                t1 = Dot(radius=0.07, color=NET_C).move_to([x0, y + 0.07, 0])
                t2 = Dot(radius=0.07, color=NET_C).move_to([bridge.get_left()[0], y - 0.07, 0])
                self.play(t1.animate.move_to([bridge.get_left()[0], y + 0.07, 0]),
                          t2.animate.move_to([x0, y - 0.07, 0]), run_time=0.8, rate_func=linear)
                self.remove(t1, t2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- only the address; screenshot + trace
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not jr], run_time=0.5)
            tests = VGroup(RoundedRectangle(width=3.0, height=1.1, corner_radius=0.12, stroke_color=S.WHITE,
                                            stroke_width=2.5),
                           mono("tests/system", 22, S.WHITE), serif("pytest + Playwright", 22, S.GREY))
            VGroup(tests[1], tests[2]).arrange(DOWN, buff=0.08).move_to(tests[0])
            tests.move_to([-4.3, 1.6, 0])
            app = VGroup(RoundedRectangle(width=3.0, height=1.1, corner_radius=0.12, stroke_color=CODE_C,
                                          stroke_width=2.5).set_fill(CODE_C, 0.08),
                         mono("the mock app", 22, S.WHITE), serif("two containers", 22, S.GREY))
            VGroup(app[1], app[2]).arrange(DOWN, buff=0.08).move_to(app[0])
            app.move_to([3.9, 1.6, 0])
            srcb = VGroup(RoundedRectangle(width=3.0, height=0.7, corner_radius=0.12, stroke_color=CODE_C,
                                           stroke_width=2).set_fill(CODE_C, 0.05), mono("src/  (our Python)", 20,
                                                                                        S.WHITE))
            srcb[1].move_to(srcb[0])
            srcb.move_to([-4.3, -0.1, 0])
            imp = DashedLine(tests.get_bottom(), srcb.get_top(), color=S.GREY, stroke_width=2.5)
            x = VGroup(Line([-0.15, -0.15, 0], [0.15, 0.15, 0], color=BAD_C, stroke_width=5),
                       Line([-0.15, 0.15, 0], [0.15, -0.15, 0], color=BAD_C, stroke_width=5)).move_to(imp)
            noimp = sans("import: nothing", 20, BAD_C).next_to(x, RIGHT, buff=0.2)
            self.play(FadeIn(tests), FadeIn(srcb), Create(imp), run_time=0.6)
            self.play(FadeIn(x, scale=1.4), FadeIn(noimp), run_time=0.4)
            vo.wait_until("They only know")
            url = Arrow(tests.get_right(), app.get_left(), buff=0.1, color=NET_C, stroke_width=3)
            url_l = mono("http://localhost:8765", 22, NET_C).next_to(url, UP, buff=0.1)
            cf = mono("tests/system/conftest.py:1-4", 20, S.GREY).next_to(url, DOWN, buff=0.15)
            self.play(FadeIn(app), GrowArrow(url), FadeIn(url_l), FadeIn(cf), run_time=0.7)
            tk = Dot(radius=0.09, color=QUERY_C).move_to(url.get_start())
            self.play(tk.animate.move_to(url.get_end()), run_time=0.7, rate_func=linear)
            self.remove(tk)
            vo.wait_until("And when one fails")
            flags = mono("--screenshot=only-on-failure  --tracing=retain-on-failure", 20, QUERY_C)
            flags.move_to([0, -0.8, 0])
            shots = VGroup(*[mini_shot(i, f"shot {i + 1}") for i in range(5)]).arrange(RIGHT, buff=0.3)
            shots.move_to([0, -2.45, 0])
            tn = VGroup(mono("docs/milestone4/ci/system-screenshots/", 20, S.GREY), evidence_tag("notes")
                        ).arrange(RIGHT, buff=0.2).next_to(shots, UP, buff=0.12)
            self.play(FadeIn(flags), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(s_, shift=UP * 0.1) for s_ in shots], lag_ratio=0.15), FadeIn(tn),
                      run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
