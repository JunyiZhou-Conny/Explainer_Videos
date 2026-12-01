"""S11 · A taxi, not a car: Fargate.

1. A car you own (a GREY "EC2 instance" machine with a name plate, an oil can, a calendar of patches: pick it, patch
   it, park it) vs a dashed ORANGE taxi: say how big · ride · pay while it exists · never see the engine.
2. `SizeStopwatch`: two Fargate outlines (2 vCPU / 4 GB, 4 vCPU / 8 GB), a 1,000 ms stopwatch above each; 20 YELLOW
   tokens (the MLTSS question) run through each; the runbook's table builds row by row (deploy/retrieve/README.md
   :241-244), the fallbacks row hidden. TEAM NOTES.
3. Card over the 2 vCPU side: "no lookup failed: all 20 returned passages" (INFERRED). PONDER P4 (8 s).
4. Answer: the 1,000 ms deadline mark; the 2 vCPU hand hovers at it; 4 of 20 tokens turn GREY "fallback: Bedrock's
   order"; the fallbacks row appears (4 of 20 | 0 of 20). READ IN CODE cross_encoder_reranker.py:33.
5. Hyperthread close-up: one BLUE scoring worker holding two lighter-BLUE torch threads; at 2 vCPU they sit at one
   desk (one physical core, two chairs, "likely" in PURPLE); at 4 vCPU each has its own desk. README.md:162, :250-253.
6. Two untried fixes as GREY dashed cards; GOLD price tags $3.3–3.8 / day and $5.6–6.1 / day.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, DEADLINE_MS, ERR_C, GUESS_C, LIB_C, MONEY_C, NARRATION, OK_C, QUESTION_C,
                    SIZING_ROWS, TRACK_P2, chip, evidence_tag, inferred, mark_ok, mono, pause_and_ponder, sans,
                    serif, tracker)

SAY = NARRATION["S11"]

XA, XB = -0.9, 3.9          # the two size columns
Y_OUT = 0.55                # the Fargate outlines
Y_WATCH = 1.95              # the stopwatches


# ------------------------------------------------------------------ glyphs (this scene only)
def taxi(color: str = AWS_C, dashed: bool = True, width: float = 2.6) -> VGroup:
    """A side-view cab: body, cabin, two wheels, a roof sign."""
    w = width
    body = RoundedRectangle(width=w, height=0.55, corner_radius=0.12, stroke_color=color, stroke_width=3)
    cabin = Polygon([-w * 0.28, 0, 0], [-w * 0.18, 0.45, 0], [w * 0.2, 0.45, 0], [w * 0.3, 0, 0],
                    stroke_color=color, stroke_width=3).next_to(body, UP, buff=0)
    wheels = VGroup(*[Circle(radius=0.2, stroke_color=color, stroke_width=3).set_fill(S.BG, 1)
                      .move_to(body.get_bottom() + RIGHT * dx * w) for dx in (-0.28, 0.28)])
    roof = RoundedRectangle(width=0.95, height=0.34, corner_radius=0.05, stroke_color=color, stroke_width=2
                            ).set_fill(color, 0.25).next_to(cabin, UP, buff=0.02)
    rt = sans("TAXI", 20, color).move_to(roof)
    shell = VGroup(body, cabin)
    if dashed:
        shell = VGroup(*[DashedVMobject(m, num_dashes=30) for m in shell])
    g = VGroup(shell, wheels, roof, rt)
    g.body = body
    return g


def server(color: str = S.GREY) -> VGroup:
    box = RoundedRectangle(width=1.8, height=1.2, corner_radius=0.08, stroke_color=color, stroke_width=3
                           ).set_fill(color, 0.08)
    rows = VGroup(*[VGroup(Line(LEFT * 0.55, RIGHT * 0.35, color=color, stroke_width=2),
                           Dot(radius=0.05, color=OK_C).shift(RIGHT * 0.6)).move_to(box.get_center() + UP * dy)
                    for dy in (0.3, 0.0, -0.3)])
    return VGroup(box, rows)


def calendar(color: str = S.GREY) -> VGroup:
    page = Rectangle(width=0.6, height=0.55, stroke_color=color, stroke_width=2)
    top = Rectangle(width=0.6, height=0.12, stroke_width=0).set_fill(color, 0.8).align_to(page, UP)
    grid = VGroup(*[Dot(radius=0.025, color=color) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.1
                                                                                       ).move_to(page).shift(DOWN * 0.05)
    return VGroup(page, top, grid)


def oil_can(color: str = S.GREY) -> VGroup:
    body = Polygon([0, 0, 0], [0.45, 0, 0], [0.45, 0.3, 0], [0.1, 0.38, 0], [0, 0.3, 0], stroke_color=color,
                   stroke_width=2).set_fill(color, 0.15)
    spout = Line([0.45, 0.25, 0], [0.75, 0.45, 0], color=color, stroke_width=3)
    return VGroup(body, spout)


def stopwatch(r: float = 0.5) -> VGroup:
    face = Circle(radius=r, stroke_color=S.WHITE, stroke_width=3)
    knob = RoundedRectangle(width=0.18, height=0.12, corner_radius=0.03, stroke_width=0).set_fill(S.WHITE, 1
                                                                                                  ).next_to(face, UP, buff=0.02)
    ticks = VGroup(*[Line(face.get_center() + r * 0.82 * np.array([np.sin(a), np.cos(a), 0]),
                          face.get_center() + r * np.array([np.sin(a), np.cos(a), 0]), color=S.GREY,
                          stroke_width=2) for a in np.linspace(0, TAU, 10, endpoint=False)])
    g = VGroup(face, knob, ticks)
    g.face = face
    return g


def hand_for(watch: VGroup, vt: ValueTracker, color: str = S.WHITE):
    c = watch.face.get_center()
    r = watch.face.width / 2 * 0.85

    def make():
        a = TAU * vt.get_value() / 1000.0
        return Line(c, c + r * np.array([np.sin(a), np.cos(a), 0]), color=color, stroke_width=4)
    return always_redraw(make)


def outline(label: str, width: float = 3.0, height: float = 0.9) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=AWS_C, stroke_width=2.5)
    t = mono(label, 24, AWS_C).move_to(r)
    g = VGroup(DashedVMobject(r, num_dashes=40), t)
    g.rect = r
    return g


def thread_fig(label: str) -> VGroup:
    head = Circle(radius=0.12, stroke_color=LIB_C, stroke_width=2.5).set_fill(LIB_C, 0.4)
    body = RoundedRectangle(width=0.32, height=0.34, corner_radius=0.08, stroke_color=LIB_C, stroke_width=2.5
                            ).set_fill(LIB_C, 0.4).next_to(head, DOWN, buff=0.03)
    lab = mono(label, 20, LIB_C).next_to(body, DOWN, buff=0.05)
    return VGroup(head, body, lab)


def desk_glyph(width: float, chairs: int) -> VGroup:
    top = Rectangle(width=width, height=0.16, stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY_DARK, 1)
    legs = VGroup(*[Line(top.get_corner(DL) + RIGHT * 0.1, top.get_corner(DL) + RIGHT * 0.1 + DOWN * 0.45,
                         color=S.WHITE, stroke_width=2),
                    Line(top.get_corner(DR) + LEFT * 0.1, top.get_corner(DR) + LEFT * 0.1 + DOWN * 0.45,
                         color=S.WHITE, stroke_width=2)])
    xs = [0.0] if chairs == 1 else [-width * 0.25, width * 0.25]
    ch = VGroup(*[RoundedRectangle(width=0.3, height=0.3, corner_radius=0.05, stroke_color=S.GREY, stroke_width=2)
                  .move_to(top.get_center() + RIGHT * x + DOWN * 0.42) for x in xs])
    g = VGroup(top, legs, ch)
    g.chairs = ch
    g.top = top
    return g


def dimmed(g: VGroup, k: float = 0.35) -> VGroup:
    """A copy of g with every stroke and fill scaled by k (unlike set_opacity, empty fills stay empty)."""
    t = g.copy()
    for m in t.get_family():
        if isinstance(m, VMobject):
            m.set_stroke(opacity=m.get_stroke_opacity() * k, family=False)
            m.set_fill(opacity=m.get_fill_opacity() * k, family=False)
    return t


def dashed_card(title: str, sub: str, width: float = 5.6) -> VGroup:
    t = mono(title, 22, S.WHITE) if "=" in title else serif(title, 26, S.WHITE)
    s = serif(sub, 22, S.GREY)
    inner = VGroup(t, s).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    if inner.width > width - 0.4:
        inner.scale_to_fit_width(width - 0.4)
    r = RoundedRectangle(width=width, height=inner.height + 0.4, corner_radius=0.12, stroke_color=S.GREY,
                         stroke_width=2)
    inner.move_to(r)
    return VGroup(DashedVMobject(r, num_dashes=50), inner)


class SizeStopwatch(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P2, "steady")

        # 1 ---------------------------------------------------------------- a car you own vs a taxi
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            fg = sans("FARGATE", 30, AWS_C, weight="BOLD").move_to([0, 2.5, 0])
            sub = serif("serverless: the server isn't yours", 28, S.WHITE).next_to(fg, DOWN, buff=0.12)
            self.play(FadeIn(fg), run_time=0.5)
            vo.wait_until("Not because there is no server")
            self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Owning a machine")
            hl = sans("A CAR YOU OWN", 22, S.GREY).move_to([-3.4, 0.95, 0])
            srv = server().move_to([-4.7, -0.3, 0])
            plate = VGroup(chip("ours-01", S.GREY, size=20), sans("EC2 instance", 22, S.GREY)
                           ).arrange(DOWN, buff=0.1).next_to(srv, DOWN, buff=0.12)
            self.play(FadeIn(hl), FadeIn(srv), FadeIn(plate), run_time=0.8)
            vo.wait_until("you pick it")
            pick = VGroup(chip("pick it", S.GREY, size=20, mono_font=False), mono("c5? m5? t3?", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.15).move_to([-1.3, 0.25, 0])
            self.play(FadeIn(pick, shift=LEFT * 0.1), run_time=0.4)
            vo.wait_until("patch it")
            patch = VGroup(chip("patch it", S.GREY, size=20, mono_font=False), calendar(), oil_can()
                           ).arrange(RIGHT, buff=0.15).move_to([-1.6, -0.45, 0])
            self.play(FadeIn(patch, shift=LEFT * 0.1), run_time=0.4)
            vo.wait_until("and park it")
            park = VGroup(chip("park it", S.GREY, size=20, mono_font=False), mono("24/7", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.15).move_to([-1.6, -1.15, 0])
            for m in (pick, patch, park):
                m.align_to(pick, LEFT)
            self.play(FadeIn(park, shift=LEFT * 0.1), run_time=0.4)
            vo.wait_until("Fargate is a taxi")
            car_side = VGroup(hl, srv, plate, pick, patch, park)
            tx = taxi().move_to([8.5, 0.0, 0])
            th = sans("A TAXI", 22, AWS_C).move_to([2.5, 0.95, 0])
            self.play(Transform(car_side, dimmed(car_side)), FadeIn(th), run_time=0.5)
            self.play(tx.animate.move_to([3.6, -0.05, 0]), run_time=1.2, rate_func=rate_functions.ease_out_cubic)
            steps = ["say how big", "ride", "pay while it exists", "never see the engine"]
            rows = VGroup(*[VGroup(mark_ok(0.22), serif(s, 24)).arrange(RIGHT, buff=0.15) for s in steps]
                          ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(tx, DOWN, buff=0.3)
            size_chip = chip("4 vCPU · 8 GB", AWS_C, size=20).move_to([5.0, 0.95, 0])
            vo.wait_until("You say how big")
            self.play(FadeIn(rows[0]), FadeIn(size_chip, scale=0.6), run_time=0.5)
            vo.wait_until("you ride")
            self.play(FadeIn(rows[1]), tx.animate.shift(RIGHT * 0.25),
                      run_time=0.6)
            vo.wait_until("and you pay while the task exists")
            self.play(FadeIn(rows[2]), run_time=0.5)
            vo.wait_until("You never see the engine")
            self.play(FadeIn(rows[3]), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage1 = VGroup(fg, sub, car_side, tx, th, rows, size_chip)

        # 2 ---------------------------------------------------------------- SizeStopwatch, the table builds
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(stage1), run_time=0.6)
            oa, ob = outline("2 vCPU / 4 GB").move_to([XA, Y_OUT, 0]), outline("4 vCPU / 8 GB").move_to([XB, Y_OUT, 0])
            wa, wb = stopwatch().move_to([XA - 0.6, Y_WATCH, 0]), stopwatch().move_to([XB - 0.6, Y_WATCH, 0])
            va, vb = ValueTracker(0), ValueTracker(0)
            ha, hb = hand_for(wa, va), hand_for(wb, vb)
            ra = always_redraw(lambda: mono(f"{int(va.get_value())} ms", 26, S.WHITE).move_to([XA + 0.75, Y_WATCH, 0]))
            rb = always_redraw(lambda: mono(f"{int(vb.get_value())} ms", 26, S.WHITE).move_to([XB + 0.75, Y_WATCH, 0]))
            notes = evidence_tag("notes", "the runbook").to_edge(LEFT, buff=0.6).set_y(2.55)
            self.play(FadeIn(oa), FadeIn(ob), FadeIn(wa), FadeIn(wb), FadeIn(ha), FadeIn(hb), FadeIn(ra), FadeIn(rb),
                      FadeIn(notes), run_time=0.9)

            # the table, label column + two value columns; row 3 (fallbacks) stays hidden for now
            ys = [-0.95 - 0.42 * i for i in range(len(SIZING_ROWS))]
            labels, cells = VGroup(), []
            for (lab, a, b), y in zip(SIZING_ROWS, ys):
                labels.add(sans(lab, 22, S.GREY).move_to([0, y, 0]).to_edge(LEFT, buff=0.6))
                cells.append((mono(a, 22, S.WHITE).move_to([XA, y, 0]), mono(b, 22, S.WHITE).move_to([XB, y, 0])))
            rules = VGroup(*[Line([-6.4, y - 0.21, 0], [5.9, y - 0.21, 0], color=S.GREY_DARK, stroke_width=1)
                             for y in ys])

            def grid_pos(x0: float, k: int):
                return np.array([x0 - 0.9 + 0.2 * (k % 10), -0.17 - 0.22 * (k // 10), 0])

            toks_a = [Dot(radius=0.07, color=QUESTION_C).move_to([XA - 1.75, Y_OUT, 0]) for _ in range(20)]
            toks_b = [Dot(radius=0.07, color=QUESTION_C).move_to([XB - 1.75, Y_OUT, 0]) for _ in range(20)]

            def run(toks, x0, k):
                p = VMobject().set_points_as_corners([[x0 - 1.75, Y_OUT, 0], [x0 + 1.2, Y_OUT, 0], grid_pos(x0, k)])
                return MoveAlongPath(toks[k], p)

            qchip = chip("the MLTSS question × 20", QUESTION_C, size=20, mono_font=False, fill=0.1
                         ).move_to([-4.4, Y_OUT, 0])
            vo.wait_until("The team sent the same lookup")
            self.play(FadeIn(qchip), run_time=0.4)
            self.add(*toks_a, *toks_b)
            self.play(LaggedStart(*[run(toks_a, XA, k) for k in range(20)], lag_ratio=0.25, run_time=4.0),
                      LaggedStart(*[run(toks_b, XB, k) for k in range(20)], lag_ratio=0.25, run_time=3.0),
                      va.animate(rate_func=linear).set_value(976), vb.animate(rate_func=linear).set_value(559))
            vo.wait_until("At two vee CPUs")
            self.play(FadeIn(labels[0]), FadeIn(cells[0][0]), FadeIn(cells[0][1]), FadeIn(rules[0]), run_time=0.5)
            self.play(FadeIn(labels[1]), FadeIn(cells[1][0]), FadeIn(rules[1]), Indicate(ra, color=QUESTION_C),
                      run_time=0.8)
            vo.wait_until("At four, 559")
            self.play(FadeIn(cells[1][1]), Indicate(rb, color=OK_C), run_time=0.8)
            for i in (2, 4, 5):
                self.play(FadeIn(labels[i]), FadeIn(cells[i][0]), FadeIn(cells[i][1]), FadeIn(rules[i]),
                          run_time=0.35)
            self.play(FadeIn(rules[3]), run_time=0.2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- no lookup failed... ponder
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(qchip), run_time=0.3)
            card_t = VGroup(serif("no lookup failed:", 24, S.WHITE), serif("all 20 returned passages", 24, OK_C)
                            ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            cbg = RoundedRectangle(width=card_t.width + 0.4, height=card_t.height + 0.3, corner_radius=0.12,
                                   stroke_color=OK_C, stroke_width=2).set_fill(S.BG, 0.95)
            cbg.move_to(card_t)
            card = VGroup(cbg, card_t).to_edge(LEFT, buff=0.6).set_y(1.4)
            card_inf = inferred().next_to(card, DOWN, buff=0.1).align_to(card, LEFT)
            link = Line(card.get_right(), oa.get_left(), color=OK_C, stroke_width=2)
            self.play(FadeIn(card), FadeIn(card_inf), Create(link), run_time=0.8)
            self.play(LaggedStart(*[Indicate(t, color=OK_C, scale_factor=1.5) for t in toks_a], lag_ratio=0.05),
                      run_time=1.2)
            vo.wait_until("So why double the size")
            self.wait(max(0.1, vo.remaining() - 0.2))
        pcard = pause_and_ponder(self, "At 2 vCPU no lookup failed.\nWhy did the team double the size?", seconds=8)

        # 4 ---------------------------------------------------------------- the deadline; 4 quiet fallbacks
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(pcard), FadeOut(card), FadeOut(card_inf), FadeOut(link), run_time=0.6)
            c = wa.face.get_center()
            dl = Line(c + UP * 0.32, c + UP * 0.62, color=ERR_C, stroke_width=6)
            dll = VGroup(mono(f"{DEADLINE_MS:,} ms", 22, ERR_C), serif("deadline", 22, ERR_C)
                         ).arrange(DOWN, buff=0.04).next_to(wa, LEFT, buff=0.25)
            code = VGroup(evidence_tag("code"), mono("DEFAULT_TIMEOUT_MS", 20, S.WHITE),
                          mono("    = 1000", 20, S.WHITE)).arrange(DOWN, buff=0.1, aligned_edge=LEFT).to_edge(LEFT, buff=0.6).set_y(1.35)
            vo.wait_until("Because the reranker has a one-second deadline")
            self.play(Create(dl), FadeIn(dll), FadeIn(code), run_time=0.8)
            vo.wait_until("and at two vee CPUs it sat right on it")
            for v in (1000, 955, 1000, 976):
                self.play(va.animate.set_value(v), run_time=0.35)
            vo.wait_until("Four lookups in twenty")
            fb = [toks_a[k] for k in (2, 7, 11, 16)]
            fchip = chip("fallback: Bedrock's order", S.GREY, size=20, mono_font=False, fill=0.1
                         ).to_edge(LEFT, buff=0.6).set_y(0.4)
            self.play(*[t.animate.set_color(S.GREY) for t in fb], FadeIn(fchip), run_time=0.8)
            fa = mono("4 of 20", 22, ERR_C).move_to(cells[3][0])
            self.play(FadeIn(labels[3]), FadeIn(fa), run_time=0.6)
            vo.wait_until("Nothing failed")
            self.play(Indicate(VGroup(*fb), color=S.GREY, scale_factor=1.6), run_time=0.9)
            vo.wait_until("At four vee CPUs")
            fbx = mono("0 of 20", 22, OK_C).move_to(cells[3][1])
            self.play(FadeIn(fbx), Indicate(VGroup(*toks_b), color=OK_C, scale_factor=1.3), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage2 = VGroup(oa, ob, wa, wb, ha, hb, ra, rb, notes, labels, rules, *[m for pair in cells for m in pair],
                        *toks_a, *toks_b, dl, dll, code, fchip, fa, fbx)

        # 5 ---------------------------------------------------------------- hyperthreads: one desk or two
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(stage2), run_time=0.6)
            for m in (ha, hb, ra, rb):
                m.clear_updaters()
            self.remove(ha, hb, ra, rb)
            heads = VGroup(mono("2 vCPU", 28, AWS_C).move_to([-3.3, 2.55, 0]),
                           mono("4 vCPU", 28, AWS_C).move_to([3.3, 2.55, 0]))
            workers, threads = [], []
            for x in (-3.3, 3.3):
                wk = RoundedRectangle(width=2.6, height=1.35, corner_radius=0.12, stroke_color=CONT_C,
                                      stroke_width=2.5).set_fill(CONT_C, 0.06).move_to([x, 1.35, 0])
                wl = sans("scoring worker", 20, CONT_C).next_to(wk, UP, buff=-0.32)
                th = VGroup(thread_fig("t1"), thread_fig("t2")).arrange(RIGHT, buff=0.5).move_to(wk).shift(DOWN * 0.12)
                workers.append(VGroup(wk, wl))
                threads.append(th)
            self.play(FadeIn(heads), *[FadeIn(w) for w in workers], run_time=0.8)
            vo.wait_until("Our one scoring worker")
            self.play(*[LaggedStart(FadeIn(t[0], shift=DOWN * 0.1), FadeIn(t[1], shift=DOWN * 0.1), lag_ratio=0.4)
                        for t in threads], run_time=0.9)
            torch_chip = VGroup(chip("4 threads at the rehearsal (S07)", S.GREY, size=20, mono_font=False),
                                chip("2 on Fargate, at both sizes", CONT_C, size=20, mono_font=False)
                                ).arrange(RIGHT, buff=0.2).move_to([0, -2.4, 0])
            vo.wait_until("four at the rehearsal")
            self.play(FadeIn(torch_chip[0]), run_time=0.5)
            vo.wait_until("but two on Fargate")
            self.play(FadeIn(torch_chip[1]), *[Indicate(t, color=LIB_C) for t in threads], run_time=0.8)
            vo.wait_until("A vee CPU on Fargate is a hyperthread")
            d_left = desk_glyph(2.2, 2).move_to([-3.3, -0.9, 0])
            d_right = VGroup(desk_glyph(1.1, 1), desk_glyph(1.1, 1)).arrange(RIGHT, buff=0.5).move_to([3.3, -0.9, 0])
            dl_l = serif("one physical core", 22, S.GREY).next_to(d_left, DOWN, buff=0.1)
            dl_r = serif("two physical cores", 22, S.GREY).next_to(d_right, DOWN, buff=0.1)
            hyp = VGroup(chip("a vCPU is a hyperthread, about half a physical core", AWS_C, size=20,
                              mono_font=False, fill=0.08), evidence_tag("notes")).arrange(RIGHT, buff=0.2
                                                                                         ).move_to([0, -3.05, 0])
            self.play(FadeIn(d_left), FadeIn(d_right), FadeIn(dl_l), FadeIn(dl_r), FadeIn(hyp), run_time=0.9)
            vo.wait_until("So at two vee CPUs")
            # left: both threads go to the ONE desk (two chairs); right: one desk each
            tl, tr = threads
            self.play(tl[0].animate.next_to(d_left.top, UP, buff=0.06).set_x(d_left.chairs[0].get_x()),
                      tl[1].animate.next_to(d_left.top, UP, buff=0.06).set_x(d_left.chairs[1].get_x()), run_time=0.9)
            likely = chip("likely", GUESS_C, size=20, mono_font=False, fill=0.15).next_to(d_left, LEFT, buff=0.15)
            self.play(FadeIn(likely), run_time=0.4)
            # they take turns on the shared core
            for _ in range(2):
                self.play(tl[0].animate.set_opacity(1), tl[1].animate.set_opacity(0.25), run_time=0.35)
                self.play(tl[0].animate.set_opacity(0.25), tl[1].animate.set_opacity(1), run_time=0.35)
            self.play(tl[0].animate.set_opacity(1), run_time=0.2)
            vo.wait_until("At four, each had its own")
            self.play(tr[0].animate.next_to(d_right[0].top, UP, buff=0.06).set_x(d_right[0].get_x()),
                      tr[1].animate.next_to(d_right[1].top, UP, buff=0.06).set_x(d_right[1].get_x()), run_time=0.9)
            self.play(Indicate(tr[0], color=OK_C), Indicate(tr[1], color=OK_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage3 = VGroup(heads, *workers, *threads, torch_chip, d_left, d_right, dl_l, dl_r, hyp, likely)

        # 6 ---------------------------------------------------------------- two untried fixes; the price tags
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(stage3), run_time=0.6)
            ttl = sans("LEFT UNTRIED", 22, S.GREY).move_to([0, 2.55, 0])
            c1 = dashed_card("CAREONEX_RERANKER_THREADS=4", "ask torch for four threads (untested)")
            c2 = dashed_card("raise the deadline", "every lookup would still wait ≈ 1 s")
            cards = VGroup(c1, c2).arrange(RIGHT, buff=0.4).move_to([0, 1.5, 0])
            if cards.width > 12.6:
                cards.scale_to_fit_width(12.6)
            self.play(FadeIn(ttl), run_time=0.4)
            vo.wait_until("ask torch for four threads")
            self.play(Create(c1[0]), FadeIn(c1[1]), run_time=0.8)
            vo.wait_until("or raise the deadline")
            self.play(Create(c2[0]), FadeIn(c2[1]), run_time=0.8)
            o2 = outline("2 vCPU / 4 GB").move_to([-3.2, -0.6, 0])
            o4 = outline("4 vCPU / 8 GB").move_to([3.2, -0.6, 0])
            p2 = chip("$3.3–3.8 / day", MONEY_C, size=24, fill=0.15).next_to(o2, DOWN, buff=0.25)
            p4 = chip("$5.6–6.1 / day", MONEY_C, size=24, fill=0.15).next_to(o4, DOWN, buff=0.25)
            meas = evidence_tag("measured", "per-day arithmetic").move_to([0, -2.85, 0])
            self.play(FadeIn(o2), FadeIn(o4), FadeIn(p2, shift=UP * 0.1), FadeIn(p4, shift=UP * 0.1), FadeIn(meas),
                      run_time=0.9)
            vo.wait_until("The second would stop the fallbacks")
            self.play(Indicate(c2, color=S.WHITE, scale_factor=1.04), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
