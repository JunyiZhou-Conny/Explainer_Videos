"""S17 · Recap: watched and billed.

1. Part 1 strip (lookup → two lines → log group → funnel → four metrics → dashboard / alarm → inbox): a YELLOW packet
   travels hop by hop and lights each object. Then a GOLD coin rolls along underneath: nothing lights ("not watched").
2. Part 2 strip (coin slot → stopwatch → taxi meter → piggy bank → budget → who sees it): per call (a coin drops),
   per second (the hand sweeps, $0.065), per hour (the taxi meter ticks, ≈ $79–92 PURPLE), rent (≈ $1–2/month).
   The budget (smoke alarm, not a sprinkler) and who sees it light last.
3. "Test yourself" card: the 13 recap questions condensed, two columns; "answers: exercises.md". Next: CI.
"""

from manim import *

from explainer.scene import VoiceScene
from common import (AWS_C, ERR_C, GUESS_C, MONEY_C, NARRATION, OK_C, QUESTION_C, S, coin, coin_slot, envelope,
                    key_glyph, label_strip, mono, person, piggy_bank, sans, serif, smoke_detector, stopwatch)

SAY = NARRATION["S17"]
SZ = 20
ICON_H = 0.85
Y1, Y2 = 1.55, -1.25          # icon centres of the two strips


def fit(m, h=ICON_H, w=1.5):
    m.scale_to_fit_height(h)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def ic_lookup():
    q = sans("?", 48, QUESTION_C, weight="BOLD")
    c = Circle(radius=0.42, stroke_color=QUESTION_C, stroke_width=3).set_fill(QUESTION_C, 0.1)
    return VGroup(c, q.move_to(c))


def ic_two_lines():
    a = RoundedRectangle(width=1.3, height=0.3, corner_radius=0.05, stroke_color=S.GREY, stroke_width=2.5)
    b = RoundedRectangle(width=1.3, height=0.3, corner_radius=0.05, stroke_color=S.WHITE, stroke_width=2.5)
    for r, c in ((a, S.GREY), (b, S.WHITE)):
        r.add(Line(r.get_corner(UL), r.get_corner(DL), color=c, stroke_width=7))
    return VGroup(a, b).arrange(DOWN, buff=0.18)


def ic_cylinder():
    w, h = 1.1, 0.8
    top = Ellipse(width=w, height=0.28, stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.15)
    bot = Arc(radius=1, start_angle=PI, angle=PI, color=AWS_C, stroke_width=3).stretch_to_fit_width(w)
    bot.stretch_to_fit_height(0.14).move_to(top.get_center() + DOWN * (h + 0.07))
    sides = VGroup(Line(top.get_left(), top.get_left() + DOWN * h, color=AWS_C, stroke_width=3),
                   Line(top.get_right(), top.get_right() + DOWN * h, color=AWS_C, stroke_width=3))
    return VGroup(top, sides, bot)


def ic_funnel():
    p = Polygon([-0.6, 0.45, 0], [0.6, 0.45, 0], [0.12, -0.1, 0], [0.12, -0.45, 0], [-0.12, -0.45, 0],
                [-0.12, -0.1, 0], stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.12)
    return p


def ic_gauges():
    gs = VGroup()
    for k in range(4):
        d = Arc(radius=0.3, start_angle=0, angle=PI, color=AWS_C, stroke_width=3)
        n = Line(ORIGIN, 0.24 * np.array([np.cos(PI * (0.8 - 0.18 * k)), np.sin(PI * (0.8 - 0.18 * k)), 0]),
                 color=S.WHITE, stroke_width=3)
        n.shift(d.get_center() + DOWN * 0.15 - n.get_start())
        gs.add(VGroup(d, n))
    return gs.arrange_in_grid(2, 2, buff=(0.12, 0.12))


def ic_dash_alarm():
    grid = VGroup(*[Rectangle(width=0.34, height=0.24, stroke_color=AWS_C, stroke_width=2) for _ in range(6)]
                  ).arrange_in_grid(3, 2, buff=0.05)
    det = smoke_detector(None, "OK", radius=0.22)
    return VGroup(grid, det).arrange(RIGHT, buff=0.12)


def ic_inbox():
    return VGroup(person(None, 0.6), envelope(0.55, 0.36)).arrange(RIGHT, buff=0.1)


def ic_taxi(reading="$0.00"):
    disp = RoundedRectangle(width=1.5, height=0.62, corner_radius=0.08, stroke_color=MONEY_C,
                            stroke_width=3).set_fill(S.GREY_DARKER, 1)
    rd = mono(reading, 24, MONEY_C).move_to(disp)
    g = VGroup(disp, rd)
    g.disp, g.rd = disp, rd
    return g


def ic_budget():
    det = smoke_detector(None, None, lights=False, radius=0.34)
    rim = Circle(radius=0.4, stroke_color=MONEY_C, stroke_width=3).move_to(det)
    return VGroup(rim, det)


def ic_who():
    p = person(None, 0.6)
    k = key_glyph(0.35)
    return VGroup(p, k).arrange(RIGHT, buff=0.08)


def label(name, sub, color, x, y_top, sub_color=S.GREY):
    n = sans(name, SZ + 2, color, weight="BOLD")
    parts = [n]
    for s in ([sub] if isinstance(sub, str) else sub or []):
        parts.append(serif(s, SZ, sub_color))
    g = VGroup(*parts).arrange(DOWN, buff=0.05)
    g.move_to([x, 0, 0]).align_to([0, y_top, 0], UP)
    return g


class Recap(VoiceScene):
    def construct(self):
        top = label_strip("recap", size=SZ)
        self.add(top)

        # ------------------------------------------------------------ 1: one lookup, watched
        xs1 = np.linspace(-5.65, 5.65, 7)
        icons1 = [ic_lookup(), ic_two_lines(), ic_cylinder(), ic_funnel(), ic_gauges(), ic_dash_alarm(), ic_inbox()]
        for m, x in zip(icons1, xs1):
            fit(m).move_to([x, Y1, 0])
        names1 = ["lookup", "two lines", "log group", "funnel", "4 metrics", "dashboard", "inbox"]
        subs1 = ["the question", ["stderr", "stdout"], "30 days", "EMF", "RerankMode", "+ 3 alarms", "ac215-alerts"]
        labs1 = [label(n, s, S.WHITE, x, Y1 - 0.6) for n, s, x in zip(names1, subs1, xs1)]
        for lb in labs1:
            if lb.width > 1.7:
                lb.scale_to_fit_width(1.7)
        arrows1 = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=S.GREY_DARK, stroke_width=2.5,
                                 max_tip_length_to_length_ratio=0.35)
                           for a, b in zip(icons1, icons1[1:])])
        strip1 = VGroup(*icons1, *labs1, arrows1)
        dim1 = {id(m): m.copy().fade(0.75) for m in [*icons1, *labs1, *arrows1]}
        head1 = sans("Part 1 · one lookup, watched", SZ + 2, S.GREY).move_to([-4.3, 2.95, 0])

        pkt = Dot(icons1[0].get_center(), radius=0.1, color=QUESTION_C)

        def light(i, rt=0.35):
            ms = [icons1[i], labs1[i]] + ([arrows1[i - 1]] if i > 0 else [])
            return AnimationGroup(*[ReplacementTransform(dim1[id(m)], m) for m in ms], run_time=rt)

        coin1 = coin(0.2).move_to([-6.2, 0.0, 0])
        coin_lab = serif("money: not watched", SZ + 2, MONEY_C)

        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(head1), FadeIn(VGroup(*dim1.values())), run_time=0.6)
            vo.wait_until("One lookup prints")
            self.play(light(0), FadeIn(pkt), run_time=0.4)
            self.play(pkt.animate.move_to(icons1[1].get_center()), run_time=0.4)
            self.play(light(1), run_time=0.3)
            vo.wait_until("One is for people")
            self.play(Indicate(icons1[1][0], color=S.GREY), Indicate(labs1[1][1], color=S.WHITE), run_time=0.7)
            vo.wait_until("The other becomes")
            self.play(Indicate(labs1[1][2], color=S.WHITE), run_time=0.4)
            for i in (2, 3, 4):
                self.play(pkt.animate.move_to(icons1[i].get_center()), run_time=0.3)
                self.play(light(i, 0.25), Flash(icons1[i], color=QUESTION_C, flash_radius=0.55, line_length=0.12),
                          run_time=0.3)
            vo.wait_until("a graph")
            self.play(pkt.animate.move_to(icons1[5][0].get_center()), run_time=0.3)
            self.play(light(5, 0.3), run_time=0.3)
            vo.wait_until("a tripwire")
            self.play(Indicate(icons1[5][1], color=ERR_C), run_time=0.5)
            vo.wait_until("and an e-mail")
            self.play(pkt.animate.move_to(icons1[6].get_center()), run_time=0.35)
            self.play(light(6, 0.3), FadeOut(pkt), run_time=0.3)
            vo.wait_until("And none of it")
            self.play(FadeIn(coin1), run_time=0.2)
            self.play(coin1.animate.move_to([6.2, 0.0, 0]).rotate(-4 * PI), run_time=1.6, rate_func=linear)
            coin_lab.next_to(coin1, LEFT, buff=0.25)
            self.play(FadeIn(coin_lab), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # ------------------------------------------------------------ 2: one dollar, followed
        xs2 = np.linspace(-5.4, 5.4, 6)
        slot = coin_slot(1.1)
        sw = stopwatch(radius=0.5)
        taxi = ic_taxi("$0.00")
        pig = piggy_bank(1.3)
        bud = ic_budget()
        who = ic_who()
        icons2 = [slot, sw, taxi, pig, bud, who]
        for m, x in zip(icons2, xs2):
            fit(m, w=1.7).move_to([x, Y2, 0])
        names2 = ["coin slot", "stopwatch", "taxi meter", "piggy bank", "budget", "who sees it"]
        subs2 = [["per call", "Nova, Bedrock"], ["per second", "training"], ["per hour", "the service"],
                 ["rent", "stored things"], ["smoke alarm,", "not a sprinkler"], ["you: 2 budgets", "owner: the bill"]]
        labs2 = [label(n, s, MONEY_C, x, Y2 - 0.6) for n, s, x in zip(names2, subs2, xs2)]
        for lb in labs2:
            if lb.width > 1.95:
                lb.scale_to_fit_width(1.95)
        arrows2 = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.1, color=S.GREY_DARK, stroke_width=2.5,
                                 max_tip_length_to_length_ratio=0.3)
                           for a, b in zip(icons2, icons2[1:])])
        strip2 = VGroup(*icons2, *labs2, arrows2)
        dim2 = {id(m): m.copy().fade(0.75) for m in [*icons2, *labs2, *arrows2]}
        head2 = sans("Part 2 · one dollar, followed", SZ + 2, S.GREY).move_to([-4.3, -0.05, 0])

        def light2(i, rt=0.35):
            ms = [icons2[i], labs2[i]] + ([arrows2[i - 1]] if i > 0 else [])
            return AnimationGroup(*[ReplacementTransform(dim2[id(m)], m) for m in ms], run_time=rt)

        sw_cost = mono("$0.065", SZ + 4, MONEY_C).next_to(sw, UP, buff=0.12)
        taxi_cost = mono("≈ $79–92", SZ + 4, GUESS_C).next_to(taxi, UP, buff=0.12)
        pig_cost = mono("≈ $1–2/mo", SZ + 2, GUESS_C).next_to(pig, UP, buff=0.12)
        moral = serif("the cheapest-looking thing was the expensive one", 26, S.WHITE)

        with self.voiceover(SAY[1]) as vo:
            # Part 1 steps back into one line; the strip shrinks up
            p1 = VGroup(*icons1, arrows1)
            self.play(FadeOut(coin1), FadeOut(coin_lab), FadeOut(VGroup(*labs1, head1)), run_time=0.4)
            self.play(p1.animate.scale(0.62).move_to([0, 2.45, 0]).fade(0.5), run_time=0.6)
            head2.move_to([-4.3, 0.15, 0])
            self.play(FadeIn(head2), FadeIn(VGroup(*dim2.values())), run_time=0.5)
            vo.wait_until("per call")
            self.play(light2(0), run_time=0.3)
            c = coin(0.16).move_to(slot.get_top() + UP * 0.45)
            self.play(FadeIn(c), run_time=0.15)
            self.play(c.animate.move_to(slot.slit.get_center()).scale(0.6), run_time=0.4)
            self.play(FadeOut(c), Indicate(slot, color=MONEY_C, scale_factor=1.1), run_time=0.4)
            vo.wait_until("per second")
            self.play(light2(1), run_time=0.3)
            self.play(Rotate(sw.hand, angle=-2 * PI, about_point=sw.center), run_time=1.0)
            vo.wait_until("and per hour")
            self.play(light2(2), run_time=0.3)
            for r in ("$0.25", "$0.50", "$0.75", "$1.00"):
                self.play(Transform(taxi.rd, mono(r, 24, MONEY_C).move_to(taxi.disp)), run_time=0.22)
            vo.wait_until("Plus rent")
            self.play(light2(3), run_time=0.3)
            c2 = coin(0.14).move_to(pig.slit.get_center() + UP * 0.5)
            self.play(FadeIn(c2), run_time=0.15)
            self.play(c2.animate.move_to(pig.slit.get_center()).scale(0.5), run_time=0.35)
            self.play(FadeOut(c2), FadeIn(pig_cost, shift=UP * 0.1), run_time=0.3)
            vo.wait_until("The clever part")
            self.play(FadeIn(sw_cost, shift=UP * 0.1), run_time=0.4)
            self.play(Circumscribe(VGroup(sw, sw_cost), color=MONEY_C, buff=0.1), run_time=0.9)
            vo.wait_until("The cheapest-looking thing")
            self.play(Transform(taxi.rd, mono("≈ $6/day", 24, MONEY_C).move_to(taxi.disp)), run_time=0.4)
            if taxi.rd.width > taxi.disp.width - 0.15:
                taxi.rd.scale_to_fit_width(taxi.disp.width - 0.15)
            self.play(FadeIn(taxi_cost, shift=UP * 0.1), run_time=0.4)
            self.play(Circumscribe(VGroup(taxi, taxi_cost), color=GUESS_C, buff=0.1), run_time=0.9)
            vo.wait_until("was the expensive one")
            self.play(light2(4, 0.3), light2(5, 0.3), run_time=0.4)
            moral.move_to([0, -3.3, 0])
            self.play(FadeIn(moral, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        self.play(FadeOut(VGroup(p1, head2, strip2, sw_cost, taxi_cost, pig_cost, moral)), run_time=0.6)

        # ------------------------------------------------------------ 3: test yourself
        qs = ["1  Five words, and our object for each",
              "2  Two lines: which door, which one counts?",
              "3  Four metrics, namespace, one dimension",
              "4  Three requests that never emit EMF",
              "5  Why is the question never a dimension?",
              "6  Dashboard: three rows, three questions",
              "7  95 at 300 ms, 5 at 3 s: average? p95?",
              "8  Three alarm rules · notBreaching",
              "9  Four things not monitored",
              "10  Put six things on a meter",
              "11  $50/month and $6/day: both honest?",
              "12  A budget hits 100 %: who hears it?",
              "13  Two checks you run · one you never do"]
        col_a = VGroup(*[serif(q, SZ + 2, S.WHITE) for q in qs[:7]]).arrange(DOWN, buff=0.17, aligned_edge=LEFT)
        col_b = VGroup(*[serif(q, SZ + 2, S.WHITE) for q in qs[7:]]).arrange(DOWN, buff=0.17, aligned_edge=LEFT)
        cols = VGroup(col_a, col_b).arrange(RIGHT, buff=0.6, aligned_edge=UP)
        if cols.width > 12.2:
            cols.scale_to_fit_width(12.2)
        title = sans("Test yourself", 34, QUESTION_C, weight="BOLD")
        foot = VGroup(sans("answers:", SZ + 2, S.GREY), mono("exercises.md", SZ + 2, S.WHITE)).arrange(RIGHT, buff=0.15)
        body = VGroup(title, cols, foot).arrange(DOWN, buff=0.3)
        bg = RoundedRectangle(width=12.9, height=body.height + 0.45, corner_radius=0.16, stroke_color=QUESTION_C,
                              stroke_width=2.5).set_fill(S.BG, 0.97)
        card = VGroup(bg, body.move_to(bg)).move_to([0, -0.25, 0])
        nxt = VGroup(sans("NEXT", SZ, S.GREY, weight="BOLD"),
                     serif("continuous integration: a watcher that looks at the code before it ships", 26, S.WHITE)
                     ).arrange(RIGHT, buff=0.25).move_to([0, -3.3, 0])

        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(bg), FadeIn(title, shift=DOWN * 0.1), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(q, shift=RIGHT * 0.1) for q in [*col_a, *col_b]], lag_ratio=0.12),
                      FadeIn(foot), run_time=2.0)
            vo.wait_until("Next time")
            self.play(FadeIn(nxt, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining()))

        self.wait(4.0)   # a moment to pause on the questions
        self.play(FadeOut(VGroup(card, nxt, top)), run_time=0.6)
