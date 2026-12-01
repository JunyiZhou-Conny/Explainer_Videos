"""S10 · Recap and test yourself.

Beat 0: the cake (four layers on the calendar ribbon) appears full size, then shrinks into the title-card strip it
will be in every later episode (top). Below it: a list of six recap lines on the left, and on the right the three
places map in miniature and the treemap as a thumbnail. Each recap line ticks in on its anchor and the matching
picture reacts (layers pulse, a token runs laptop -> AWS, the live-call tiles light up, ...).
Beat 1: "Test yourself": the five recap questions one at a time (~4.5 s each) with a YELLOW timer bar filling under
each, five progress dots, then the end card (b75a300 small, "next: E1 · three addresses").
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, DATA_C, JOB_C, MEASURE_C, NARRATION, OK_C, QUERY_C, RETRIEVE_SPLIT, RUNNER_C,
                    TREEMAP, milestone_chip, mono, ribbon, sans, serif)

SAY = NARRATION["S10"]

QUESTIONS = [
    "Name the four layers of CareOneX, the milestone of each, and one thing in each.",
    "In M4, which code runs on the laptop, which on AWS, and which on GitHub's machines? "
    "Whose code is it in each case?",
    "The same request body got three different answers. What changed between October, 11-11 and today, "
    "and what stayed the same?",
    "About what fraction of the 21,154 lines runs while a caller waits, and what is the biggest folder "
    "that never does?",
    "Your hypothesis: give one thing it got right and two of the four corrections. "
    "Then name the five things Milestone 4 hands in.",
]

LAYERS = [  # (start, label, stroke, fill, fill opacity)
    ("09-29", "1 · The account", AWS_C, AWS_C, 0.12),
    ("10-03", "2 · The library and the app", DATA_C, CODE_C, 0.22),
    ("11-04", "3 · Cloud training and compute", AWS_C, AWS_C, 0.3),
    ("11-19", "4 · Packaging and proof", S.WHITE, CODE_C, 0.25),
]


def wrap(s: str, maxw: float, size: float = 30) -> str:
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if cur and serif(t, size).width > maxw:
            out.append(cur)
            cur = w
        else:
            cur = t
    out.append(cur)
    return "\n".join(out)


def cake(x0: float, x1: float, y: float, layer_h: float, gap: float, labels: bool, size: float = 20) -> VGroup:
    """Ribbon + four layer bars. .bars[i] are the bars, .rb the ribbon."""
    rb = ribbon(y=y, x0=x0, x1=x1, flags=False, bands=True, size=size)
    rb.remove(rb.cursor)
    bars = VGroup()
    for i, (start, label, stroke, fill, op) in enumerate(LAYERS):
        xa = rb.x(start)
        r = Rectangle(width=x1 - xa, height=layer_h, stroke_color=stroke, stroke_width=2).set_fill(fill, op)
        r.move_to([(xa + x1) / 2, y + 0.55 + i * (layer_h + gap) + layer_h / 2, 0])
        g = VGroup(r)
        if labels:
            t = sans(label, size, S.WHITE)
            if t.width < r.width - 0.3:
                t.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.12)
            else:
                t.next_to(r, LEFT, buff=0.12)
            g.add(t)
        bars.add(g)
    g = VGroup(rb, bars)
    g.rb, g.bars = rb, bars
    return g


def mini_places() -> VGroup:
    """Laptop (web, retrieve) · AWS (Bedrock, KB) · GitHub runner (CI), as three small framed boxes."""
    def place(title, lines, color, w=1.7, h=1.15, dashed=False):
        fr = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=2)
        if dashed:
            fr = DashedVMobject(fr, num_dashes=30)
        t = sans(title, 20, color)
        body = VGroup(*[mono(s, 20, S.WHITE) for s in lines]).arrange(DOWN, buff=0.05)
        inner = VGroup(t, body).arrange(DOWN, buff=0.08).move_to(fr)
        return VGroup(fr, inner)

    lap = place("LAPTOP", ["web", "retrieve"], S.GREY)
    aws = place("AWS", ["Bedrock", "KB"], AWS_C)
    gh = place("GITHUB", ["CI"], RUNNER_C, dashed=True)
    row = VGroup(lap, aws, gh).arrange(RIGHT, buff=0.35)
    a1 = Arrow(lap.get_right(), aws.get_left(), buff=0.05, color=S.PINK, stroke_width=3,
               max_tip_length_to_length_ratio=0.35)
    g = VGroup(row, a1)
    g.lap, g.aws, g.gh, g.arrow = lap, aws, gh, a1
    return g


def mini_treemap(w: float = 6.0, h: float = 2.2) -> VGroup:
    """Three columns (measure | live | build + other), tile area ∝ code lines. .tiles[name], .live (VGroup).

    src/retrieve is cut like S06: only its production slice (RETRIEVE_SPLIT[0], ≈1,733 lines) joins .live, so the
    lit area is web + voice + retrieve production = 5,971 of 21,154 lines (≈28 %), the number the recap shows.
    Its experiments + evaluation slices (the rest) stay with the dimmed tiles.
    """
    cols = [["evaluation", "src/reranker"], ["src/voice", "src/retrieve", "src/web"],
            ["src/chunk", "docs", "src/data", "src/extract", "src/validate", "src/kb-sync", "root"]]
    lines = {n: c for n, c, _ in TREEMAP}
    job = {n: j for n, _, j in TREEMAP}
    total = sum(lines.values())
    g, tiles, live = VGroup(), {}, VGroup()
    x = -w / 2
    for col in cols:
        cs = sum(lines[n] for n in col)
        cw = w * cs / total
        y = h / 2
        for n in col:
            th = h * lines[n] / cs
            if n == "src/retrieve":
                pw = cw * RETRIEVE_SPLIT[0]
                prod = Rectangle(width=pw, height=th, stroke_color=S.BG, stroke_width=1.5).set_fill(
                    JOB_C["live"], 0.55).move_to([x + pw / 2, y - th / 2, 0])
                rest = Rectangle(width=cw - pw, height=th, stroke_color=S.BG, stroke_width=1.5).set_fill(
                    JOB_C["live"], 0.2).move_to([x + pw + (cw - pw) / 2, y - th / 2, 0])
                g.add(prod, rest)
                tiles[n] = prod
                tiles[n + " (experiments + evaluation)"] = rest
                live.add(prod)
                y -= th
                continue
            r = Rectangle(width=cw, height=max(th, 0.01), stroke_color=S.BG, stroke_width=1.5).set_fill(
                JOB_C[job[n]], 0.55).move_to([x + cw / 2, y - th / 2, 0])
            g.add(r)
            tiles[n] = r
            if job[n] == "live":
                live.add(r)
            y -= th
        x += cw
    g.tiles, g.live = tiles, live
    return g


def tick_mark(color=OK_C) -> VMobject:
    m = VMobject().set_points_as_corners([[-0.12, 0.0, 0], [-0.03, -0.1, 0], [0.14, 0.12, 0]])
    return m.set_stroke(color, 4)


class Recap(VoiceScene):
    def construct(self):
        # ============================================================ beat 0: six recap lines
        with self.voiceover(SAY[0]) as vo:
            big = cake(-4.6, 5.6, -1.6, 0.5, 0.12, labels=True, size=22)
            self.play(Create(big.rb[0]), FadeIn(VGroup(*big.rb[1:])), run_time=0.6)
            self.play(LaggedStart(*[GrowFromEdge(b, RIGHT) for b in big.bars], lag_ratio=0.25), run_time=1.2)

            # the title-card strip it becomes in every later episode
            strip = cake(-1.5, 6.0, 2.05, 0.15, 0.03, labels=False, size=22)
            card_t = VGroup(mono("E0", 22, QUERY_C), sans("The map of CareOneX", 22, S.WHITE)).arrange(
                RIGHT, buff=0.2).move_to([-4.6, 2.95, 0])
            card_sub = sans("every later episode opens on this", 20, S.GREY).next_to(card_t, DOWN, buff=0.1
                                                                                  ).align_to(card_t, LEFT)
            frame = RoundedRectangle(width=13.1, height=2.1, corner_radius=0.12, stroke_color=S.GREY_DARK,
                                     stroke_width=1.5).move_to([0, 2.5, 0])
            card_t.align_to(np.array([-6.3, 0, 0]), LEFT)
            card_sub.align_to(card_t, LEFT)
            self.wait(1.5)
            texts = VGroup(*[m for m in big.get_family() if isinstance(m, Text)])
            self.play(FadeOut(texts), run_time=0.4)
            rest = VGroup(*[m for m in big.rb[1:] if not isinstance(m, Text)])
            self.play(Transform(big.rb[0], strip.rb[0]),
                      *[Transform(big.bars[i][0], strip.bars[i][0]) for i in range(4)],
                      FadeOut(rest), FadeIn(frame), run_time=1.0)
            self.remove(big.rb[0], *[b[0] for b in big.bars])
            self.add(strip.rb[0], strip.bars)
            self.play(FadeIn(VGroup(*strip.rb[1:])), run_time=0.4)
            self.play(FadeIn(card_t), FadeIn(card_sub), run_time=0.5)

            # right column: places in miniature, treemap thumbnail
            places = mini_places().move_to([3.45, 0.3, 0])
            pl_lab = sans("three places", 20, S.GREY).next_to(places, UP, buff=0.1)
            tm = mini_treemap(5.9, 1.9).move_to([3.45, -2.3, 0])
            tm_lab = sans("21,154 lines of code", 20, S.GREY).next_to(tm, UP, buff=0.1)
            self.play(FadeIn(places), FadeIn(pl_lab), FadeIn(tm), FadeIn(tm_lab), run_time=0.8)

            def row(num: str, text: str, y: float) -> VGroup:
                n = sans(num, 30, QUERY_C, weight="BOLD")
                t = serif(text, 26, S.WHITE)
                g = VGroup(n, t).arrange(RIGHT, buff=0.25)
                g.move_to([-6.3 + g.width / 2, y, 0])
                n.move_to([-6.05, y, 0])
                t.next_to(n, RIGHT, buff=0.25)
                return g

            rows = [row("4", "layers", 1.05), row("3", "places code runs", 0.33),
                    row("≤28%", "runs on a call", -0.39), row("4", "corrections to your guess", -1.11),
                    row("5", "things to hand in", -1.83), row("3", "arcs to choose from", -2.55)]
            for r in rows[2:]:
                r[1].next_to(r[0], RIGHT, buff=0.25)
            # align all texts to one column
            for r in rows:
                r[0].align_to(np.array([-6.35, 0, 0]), LEFT)
            tx = max(r[0].get_right()[0] for r in rows) + 0.3
            for r in rows:
                r[1].align_to(np.array([tx, 0, 0]), LEFT)

            vo.wait_until("Four layers")
            self.play(FadeIn(rows[0], shift=RIGHT * 0.2), run_time=0.4)
            for b in strip.bars:
                self.play(Indicate(b, color=QUERY_C, scale_factor=1.05), run_time=0.45)

            vo.wait_until("Three places")
            self.play(FadeIn(rows[1], shift=RIGHT * 0.2), run_time=0.4)
            for p in (places.lap, places.aws, places.gh):
                self.play(Indicate(p, color=QUERY_C, scale_factor=1.08), run_time=0.4)
            tok = Dot(radius=0.09, color=QUERY_C).move_to(places.lap.get_right())
            self.add(tok)
            self.play(tok.animate.move_to(places.aws.get_left()), run_time=0.6)
            self.play(FadeOut(tok), run_time=0.2)

            vo.wait_until("At most about")
            others = VGroup(*[t for n, t in tm.tiles.items() if t not in tm.live])
            self.play(FadeIn(rows[2], shift=RIGHT * 0.2), others.animate.set_fill(opacity=0.12),
                      tm.live.animate.set_fill(CODE_C, 0.95), run_time=0.8)
            live_lab = sans("live call", 20, S.WHITE).move_to(tm.tiles["src/voice"])
            self.play(FadeIn(live_lab), run_time=0.3)

            vo.wait_until("Your guess")
            ticks = VGroup(*[tick_mark() for _ in range(4)]).arrange(RIGHT, buff=0.12)
            ticks.next_to(rows[3], RIGHT, buff=0.25)
            self.play(FadeIn(rows[3], shift=RIGHT * 0.2), run_time=0.4)
            self.play(LaggedStart(*[Create(t) for t in ticks], lag_ratio=0.3), run_time=0.8)

            vo.wait_until("Five things")
            ms = milestone_chip("M4", filled=True, size=20).next_to(rows[4], RIGHT, buff=0.25)
            self.play(FadeIn(rows[4], shift=RIGHT * 0.2), FadeIn(ms, scale=1.3),
                      Indicate(strip.bars[3], color=QUERY_C), run_time=0.6)

            vo.wait_until("and three arcs")
            arcs = VGroup(*[Line(LEFT * 0.35, RIGHT * 0.35, color=c, stroke_width=6)
                            for c in (CODE_C, AWS_C, S.WHITE)]).arrange(DOWN, buff=0.1)
            arcs.next_to(rows[5], RIGHT, buff=0.25)
            self.play(FadeIn(rows[5], shift=RIGHT * 0.2), LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3),
                      run_time=vo.remaining(0.6))

        self.wait(0.8)
        recap_all = Group(*self.mobjects)
        self.play(FadeOut(recap_all), run_time=0.7)

        # ============================================================ beat 1: test yourself
        head = sans("TEST YOURSELF", 34, QUERY_C, weight="BOLD").move_to([0, 3.0, 0])
        hint = sans("pause, answer out loud · answers in exercises.md", 20, S.GREY).next_to(head, DOWN, buff=0.15)
        dots = VGroup(*[Circle(radius=0.1, stroke_color=S.GREY, stroke_width=2) for _ in QUESTIONS]).arrange(
            RIGHT, buff=0.3).move_to([0, -1.85, 0])
        bar_bg = Line([-4.5, -2.3, 0], [4.5, -2.3, 0], color=S.GREY_DARK, stroke_width=6)
        route = VGroup(sans("stuck?", 20, S.GREY), sans("the route map (S09) names the episode that answers it", 20,
                                                       S.GREY)).arrange(RIGHT, buff=0.15).move_to([0, -2.75, 0])

        def question(i: int) -> VGroup:
            num = mono(f"{i + 1} / 5", 24, QUERY_C)
            txt = serif(wrap(QUESTIONS[i], 10.4, 32), 32, S.WHITE)
            g = VGroup(num, txt).arrange(DOWN, buff=0.3)
            g.move_to([0, 0.35, 0])
            return g

        state = {"q": None, "bar": None}

        def show(i: int, hold: float):
            q = question(i)
            bar = Line([-4.5, -2.3, 0], [-4.5 + 1e-3, -2.3, 0], color=QUERY_C, stroke_width=6)
            anims = [FadeIn(q, shift=LEFT * 0.4), dots[i].animate.set_fill(QUERY_C, 1).set_stroke(QUERY_C)]
            if state["q"] is not None:
                anims += [FadeOut(state["q"], shift=LEFT * 0.4), FadeOut(state["bar"])]
            self.play(*anims, run_time=0.5)
            self.add(bar)
            state["q"], state["bar"] = q, bar
            self.play(bar.animate.put_start_and_end_on([-4.5, -2.3, 0], [4.5, -2.3, 0]), run_time=hold,
                      rate_func=linear)

        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.2), FadeIn(hint), FadeIn(dots), FadeIn(bar_bg), run_time=0.7)
            vo.wait_until("Pause on each")
            show(0, max(3.0, vo.until("If one of them") - 0.5))
            show(1, max(3.0, vo.remaining() - 0.5))
            self.play(FadeIn(route), run_time=0.4)
        for i in (2, 3, 4):
            show(i, 4.5)
        self.wait(0.4)
        self.play(FadeOut(VGroup(head, hint, dots, bar_bg, route, state["q"], state["bar"])), run_time=0.7)

        # ============================================================ end card
        nxt = VGroup(sans("next", 26, S.GREY), mono("E1", 40, QUERY_C), sans("three addresses", 40, S.WHITE)
                     ).arrange(RIGHT, buff=0.35).move_to(UP * 0.3)
        line = Line(LEFT * 3.5, RIGHT * 3.5, color=S.GREY_DARK, stroke_width=2).next_to(nxt, DOWN, buff=0.35)
        commit = mono("b75a300", 20, S.GREY_DARK).move_to([5.6, -3.2, 0])
        self.play(FadeIn(nxt, shift=UP * 0.2), Create(line), FadeIn(commit), run_time=0.9)
        self.wait(2.6)
        self.play(FadeOut(VGroup(nxt, line, commit)), run_time=0.8)
        self.wait(0.3)
