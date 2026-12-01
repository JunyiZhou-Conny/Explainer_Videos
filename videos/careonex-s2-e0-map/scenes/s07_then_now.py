"""S07 · Then vs now (ThenVsNow).

Left half: a GREY "sepia" redraw of season 1 E0's two-terminal picture (10-10). Right half: today's laptop in
miniature (browser, `web` with the voice agent LIBRARY, `retrieve` behind its door). Three RED pills slide in, one per
commit that changed how the app runs; each sends a RED arrow from the stale element on the left to its replacement
on the right. Then the placeholder note, ponder P4, and the answer: the right-hand laptop grows, the voice agent glows
inside `web`, a PINK double line carries the browser's microphone to `web`.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, LIB_C, NARRATION, QUERY_C, STALE_C, URL_C, evidence_tag, mono, sans,
                    see_chips, serif)

SAY = NARRATION["S07"]

SEPIA = "#A89A86"      # season 1 redraw: a warm grey
SEPIA_DIM = "#6E655A"


def box(label: str, color: str, w: float, h: float, size: float = 20, tag: str | None = None,
        font=mono) -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=2.2
                         ).set_fill(color, 0.08)
    t = font(label, size, S.WHITE if color not in (SEPIA, SEPIA_DIM) else SEPIA)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    g = VGroup(r, t)
    if tag:
        tg = sans(tag, 20, color)
        VGroup(tg, t).arrange(DOWN, buff=0.06).move_to(r)
        g.add(tg)
    else:
        t.move_to(r)
    g.frame, g.label = r, t
    return g


def mic_icon(color: str, h: float = 0.42) -> VGroup:
    head = RoundedRectangle(width=h * 0.42, height=h * 0.62, corner_radius=h * 0.2, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.5)
    cup = Arc(radius=h * 0.3, start_angle=PI, angle=PI, stroke_color=color, stroke_width=2.5)
    cup.next_to(head, DOWN, buff=-h * 0.32)
    stem = Line(cup.get_bottom(), cup.get_bottom() + DOWN * h * 0.15, color=color, stroke_width=2.5)
    return VGroup(head, cup, stem)


def mini_terminal(lines: list[str], w: float, color: str = SEPIA, size: float = 20) -> VGroup:
    rows = VGroup(*[mono(s, size, color) for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    if rows.width > w - 0.3:
        rows.scale_to_fit_width(w - 0.3)
    bar = Rectangle(width=w, height=0.22, stroke_width=0).set_fill(SEPIA_DIM, 0.8)
    body = Rectangle(width=w, height=rows.height + 0.35, stroke_color=color, stroke_width=2).set_fill(
        "#1A1712", 1)
    bar.next_to(body, UP, buff=0)
    dots = VGroup(*[Dot(radius=0.04, color=SEPIA) for _ in range(3)]).arrange(RIGHT, buff=0.08)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.12)
    rows.move_to(body).align_to(body, LEFT).shift(RIGHT * 0.15)
    g = VGroup(body, bar, dots, rows)
    g.rows = rows
    return g


def pill(date: str, then: str, now: str, width: float = 12.6) -> VGroup:
    d = mono(date, 20, S.BG)
    dbg = RoundedRectangle(width=d.width + 0.3, height=0.42, corner_radius=0.12, stroke_width=0).set_fill(
        STALE_C, 1)
    d.move_to(dbg)
    a = serif(then, 22, S.GREY)
    arr = Arrow(LEFT * 0.35, RIGHT * 0.35, buff=0, color=STALE_C, stroke_width=4, tip_length=0.16)
    b = serif(now, 22, S.WHITE)
    row = VGroup(VGroup(dbg, d), a, arr, b).arrange(RIGHT, buff=0.22)
    if row.width > width - 0.4:
        row.scale_to_fit_width(width - 0.4)
    bg = RoundedRectangle(width=width, height=0.62, corner_radius=0.3, stroke_color=STALE_C,
                          stroke_width=2).set_fill(STALE_C, 0.08)
    row.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.2)
    g = VGroup(bg, row)
    g.then, g.now = a, b
    return g


class ThenVsNow(VoiceScene):
    def construct(self):
        # ------------------------------------------------------------------ the two halves
        lh = sans("SEASON 1 · E0", 20, SEPIA)
        ld = mono("10-10", 22, SEPIA)
        lhead = VGroup(lh, ld).arrange(RIGHT, buff=0.25).move_to([-3.4, 3.35, 0])
        lframe = RoundedRectangle(width=6.0, height=3.1, corner_radius=0.15, stroke_color=SEPIA,
                                  stroke_width=2).set_fill("#1A1712", 0.9).move_to([-3.4, 1.55, 0])
        t1 = mini_terminal(["$ uv run … --extra mic", "Nova 2 Sonic"], 3.95)
        t2 = mini_terminal(["$ docker run retrieve", "\u00a0\u00a0-p 8080:8080"], 3.95)
        t1.move_to([-4.25, 2.25, 0])
        t2.move_to([-4.25, 0.75, 0])
        lmic = mic_icon(SEPIA, 0.55).move_to([-1.35, 2.3, 0])
        lmic_l = sans("laptop mic", 20, SEPIA).next_to(lmic, DOWN, buff=0.1)
        lhost = serif("2 terminals\non the host", 20, SEPIA).move_to([-1.2, 0.75, 0])
        left = VGroup(lframe, t1, t2, lmic, lmic_l, lhost)

        rh = sans("TODAY", 20, S.WHITE)
        rd = mono("11-30", 22, QUERY_C)
        rhead = VGroup(rh, rd).arrange(RIGHT, buff=0.25).move_to([3.4, 3.35, 0])
        rframe = RoundedRectangle(width=6.0, height=3.1, corner_radius=0.15, stroke_color=S.GREY,
                                  stroke_width=2.5).move_to([3.4, 1.55, 0])
        rlab = sans("LAPTOP", 20, S.GREY).next_to(rframe.get_corner(UL), DR, buff=0.1)
        browser = box("browser", S.WHITE, 1.55, 1.05, size=20).move_to([1.35, 1.95, 0])
        bmic = mic_icon(URL_C, 0.38).next_to(browser.label, DOWN, buff=0.08)
        browser.label.shift(UP * 0.18)
        bmic.next_to(browser.label, DOWN, buff=0.06)
        web = RoundedRectangle(width=3.75, height=1.45, corner_radius=0.12, stroke_color=CODE_C,
                               stroke_width=2.5).set_fill(CODE_C, 0.08).move_to([4.25, 2.15, 0])
        web_t = sans("CONTAINER", 20, CODE_C).next_to(web.get_corner(UL), DR, buff=0.08)
        web_n = mono("web", 22).next_to(web_t, RIGHT, buff=0.15)
        lib = box("voice agent", LIB_C, 2.1, 0.62, size=20).move_to(web.get_center() + DOWN * 0.22 + LEFT * 0.7)
        lib_tag = sans("LIBRARY", 20, LIB_C).next_to(lib, RIGHT, buff=0.16)
        nova = mono("Nova 2.5 Sonic", 20, AWS_C).next_to(web, DOWN, buff=0.1).align_to(web, RIGHT)
        ret = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.1, stroke_color=CODE_C,
                               stroke_width=2.5).set_fill(CODE_C, 0.08).move_to([1.95, 0.5, 0])
        ret_n = mono("retrieve", 20).move_to(ret)
        door = mono("127.0.0.1:8080", 20, URL_C).next_to(ret, RIGHT, buff=0.15)
        right = VGroup(rframe, rlab, browser, bmic, web, web_t, web_n, lib, lib_tag, nova, ret, ret_n, door)

        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(lhead), FadeIn(left, shift=RIGHT * 0.2), run_time=1.2)
            vo.wait_until("Since then")
            self.play(FadeIn(rhead), Create(rframe), FadeIn(rlab), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in
                                    (browser, bmic, VGroup(web, web_t, web_n), VGroup(lib, lib_tag), nova,
                                     VGroup(ret, ret_n), door)], lag_ratio=0.2), run_time=vo.until("and each"))
            slots = VGroup(*[RoundedRectangle(width=12.6, height=0.62, corner_radius=0.3, stroke_color=S.GREY_DARK,
                                              stroke_width=2).move_to([0, y, 0]) for y in (-0.95, -1.75, -2.55)])
            self.play(LaggedStart(*[Create(s) for s in slots], lag_ratio=0.3), run_time=vo.remaining(0.6))

        def red_arrow(a, b):
            ar = CurvedArrow(a.get_right() + RIGHT * 0.08, b.get_left() + LEFT * 0.08, angle=-0.35,
                             color=STALE_C, stroke_width=4, tip_length=0.16)
            return ar

        # ------------------------------------------------------------------ pill 1: the microphone
        p1 = pill("10-19", "laptop mic, uv run … --extra mic", "browser mic over web").move_to(
            slots[0])
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(p1, shift=RIGHT * 0.6), FadeOut(slots[0]), run_time=0.8)
            tag = evidence_tag("code").next_to(slots, UP, buff=0.12).align_to(slots, RIGHT)
            self.add(tag)
            self.play(Indicate(VGroup(lmic, t1.rows[0]), color=STALE_C, scale_factor=1.05), run_time=0.8)
            vo.wait_until("gave way")
            a1 = red_arrow(lmic, browser)
            self.play(Create(a1), run_time=0.8)
            ghost = lmic.copy()
            self.play(ghost.animate.move_to(bmic).scale(0.7).set_opacity(0), Indicate(bmic, color=URL_C,
                                                                                         scale_factor=1.4),
                      run_time=1.0)
            self.remove(ghost)
            vo.wait_until("with everything")
            self.play(VGroup(t1, t2, lhost).animate.set_opacity(0.35),
                      Indicate(VGroup(web, web_t, web_n), color=CODE_C, scale_factor=1.03),
                      run_time=vo.remaining(0.8))
            self.play(FadeOut(a1), run_time=0.3)

        # ------------------------------------------------------------------ pill 2: the voice model
        p2 = pill("10-20", "Nova 2 Sonic", "Nova 2.5 Sonic").move_to(slots[1])
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(p2, shift=RIGHT * 0.6), FadeOut(slots[1]), run_time=0.8)
            vo.wait_until("the default")
            old = t1.rows[1].copy().set_opacity(1)
            self.play(old.animate.move_to(nova).set_color(STALE_C), run_time=1.0)
            self.play(FadeOut(old, scale=0.6), Indicate(nova, color=AWS_C, scale_factor=1.25),
                      run_time=vo.remaining(0.8))

        # ------------------------------------------------------------------ pill 3: 127.0.0.1, then the placeholder
        p3 = pill("11-23", '"8080:8080"   every network', '"127.0.0.1:8080:8080"   the laptop only').move_to(
            slots[2])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(p3, shift=RIGHT * 0.6), FadeOut(slots[2]), run_time=0.8)
            vo.wait_until("stopped listening")
            a3 = red_arrow(t2, ret)
            self.play(Create(a3), Indicate(t2.rows[1], color=STALE_C), run_time=0.9)
            # many little packets used to reach the old door from outside; now they bounce
            outs = VGroup(*[Dot(radius=0.07, color=URL_C).move_to([6.35, 0.5 + dy, 0]) for dy in (-0.25, 0, 0.25)])
            self.play(FadeIn(outs), run_time=0.3)
            self.play(*[d.animate.move_to(door.get_right() + RIGHT * 0.15 + UP * dy) for d, dy in
                        zip(outs, (-0.25, 0, 0.25))], run_time=0.7)
            self.play(*[d.animate.move_to([6.35, 0.5 + dy, 0]).set_opacity(0) for d, dy in
                        zip(outs, (-0.25, 0, 0.25))], Indicate(door, color=URL_C, scale_factor=1.15),
                      run_time=0.7)
            self.remove(outs)
            vo.wait_until("When you see")
            self.play(FadeOut(a3), FadeOut(VGroup(p1, p2, p3, tag)), run_time=0.5)
            arn = mono("arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-EcsTaskRole", 22, S.WHITE)
            arn.move_to([0, -1.2, 0])
            mask = arn[13:30] if len(arn) > 30 else arn
            note = VGroup(sans("PLACEHOLDER", 20, QUERY_C), serif("the repository is public: account ids are masked",
                                                                  24, S.GREY)).arrange(RIGHT, buff=0.25)
            note.next_to(arn, DOWN, buff=0.4)
            src = serif("deploy/retrieve/express-service.json · 5", 20, S.GREY_DARK).next_to(note, DOWN, buff=0.25)
            src.set_color(S.GREY)
            self.play(FadeIn(arn), run_time=0.6)
            hl = SurroundingRectangle(mask, color=QUERY_C, buff=0.06, corner_radius=0.05)
            self.play(Create(hl), FadeIn(note, shift=UP * 0.1), FadeIn(src), run_time=0.8)
            chips = see_chips("E3", "E1").move_to([5.4, -3.15, 0])
            self.play(FadeIn(chips), run_time=vo.remaining(0.4))

        self.play(FadeOut(VGroup(arn, hl, note, src)), run_time=0.4)
        card = pause_and_ponder(self, "Season 1 ran the voice agent with\nuv run … --extra mic on the laptop.\n"
                                      "Where does it run now?", seconds=8)
        self.play(FadeOut(card), run_time=0.5)

        # ------------------------------------------------------------------ the answer: inside web, as a library
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(lhead, left)), FadeOut(rhead), run_time=0.5)
            self.play(right.animate.scale(1.25).move_to([-0.6, 0.7, 0]), run_time=1.0)
            glow = SurroundingRectangle(lib, color=LIB_C, buff=0.06, corner_radius=0.1, stroke_width=6)
            self.play(Create(glow), lib.frame.animate.set_fill(LIB_C, 0.35), run_time=0.8)
            vo.wait_until("The microphone")
            start = bmic.get_right() + RIGHT * 0.05
            end = lib.get_left() + LEFT * 0.05
            l1 = Line(start + UP * 0.05, end + UP * 0.05, color=URL_C, stroke_width=3)
            l2 = Line(start + DOWN * 0.05, end + DOWN * 0.05, color=URL_C, stroke_width=3)
            ws = sans("WebSocket", 20, URL_C).next_to(browser, DOWN, buff=0.1).align_to(browser, LEFT)
            self.play(Create(l1), Create(l2), run_time=0.7)
            self.play(FadeIn(ws), run_time=0.3)
            vo.wait_until("and the sound")
            for _ in range(2):
                pk = VGroup(*[Dot(radius=0.06, color=URL_C).move_to(start) for _ in range(1)])
                self.play(pk.animate.move_to(end), run_time=0.6, rate_func=linear)
                self.play(pk.animate.move_to(start), run_time=0.6, rate_func=linear)
                self.remove(pk)
            vo.wait_until("It is still")
            aws_ghost = DashedVMobject(RoundedRectangle(width=2.6, height=2.4, corner_radius=0.15,
                                                        stroke_color=AWS_C, stroke_width=2), num_dashes=40)
            aws_ghost.set_stroke(opacity=0.5).move_to([5.1, 0.9, 0])
            aws_l = sans("AWS", 22, AWS_C).next_to(aws_ghost, UP, buff=0.1).set_opacity(0.7)
            cross = VGroup(Line(aws_ghost.get_corner(UL), aws_ghost.get_corner(DR)),
                           Line(aws_ghost.get_corner(DL), aws_ghost.get_corner(UR))).set_stroke(STALE_C, 3, 0.7)
            cap = serif("Still on the laptop · never on AWS", 32, S.WHITE).move_to([0, -2.85, 0])
            self.play(FadeIn(aws_ghost), FadeIn(aws_l), run_time=0.5)
            self.play(Create(cross), FadeIn(cap, shift=UP * 0.1), run_time=1.0)

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
        self.wait(0.2)
