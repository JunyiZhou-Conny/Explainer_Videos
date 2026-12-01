"""S14 · Smoke alarms, not sprinklers (GOLD-rimmed budget detectors + WhoSeesTheBill).

1. Three GOLD-rimmed detectors: AC215-Bedrock-Monthly $30 (09-29 · M1), AC215-SageMaker-Monthly $40 (11-04 · M3,
   GREY "planned: $20"), and an unnamed $200 all-services one with dashed PURPLE "?" ticks. The two AC215-* wire to the
   owner's inbox; the $200 wire is dashed PURPLE (recipient not recorded).
2. The Bedrock budget fills: at 50 / 80 / 100 % an envelope flies to the owner only. Past 100 % the calls keep
   flowing, the bar keeps growing, the ceiling sprinkler stays dry. RED card: a Budget alerts; it does not stop calls.
3. The gap: the taxi meter slides under each coverage cone; only the $200 catch-all covers it (TEAM_SETUP.md:731).
4. Who would have noticed? Ribbon 11-12 → 11-26, the runbook sticky, ECS spend climbs a $200 column with PURPLE dashed
   "if 50 / 80 / 100 %" marks and stops under $100. Four alarms and two course budgets shake their heads. PONDER P3.
5. Answer card (INFERRED, A3 / A14). WhoSeesTheBill: Conny's key opens two AC215-* glass boxes; the $200 box frosted;
   the owner's padlocked Cost Explorer ledger and credits jar behind the glass wall.
"""

from manim import *

from explainer.scene import VoiceScene
from common import (AWS_C, ERR_C, GUESS_C, MONEY_C, NARRATION, OK_C, S, chip, envelope, evidence_tag, inferred,
                    key_glyph, mono, p2_tracker, padlock, pause_and_ponder, person, sans, serif, smoke_detector,
                    stamp, taxi_meter)

SAY = NARRATION["S14"]
SZ = 20


def tracker_at(active):
    trk = p2_tracker(active, size=SZ)
    trk.shift(DOWN * (trk.get_top()[1] - 3.55))
    return trk


def detector(name, limit, r=0.42, unknown=False, name_size=SZ):
    """A GOLD-rimmed ORANGE detector disc with its name and limit under it. .disc .name .limit"""
    disc = Circle(radius=r, stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.12)
    ring = Circle(radius=r * 0.55, stroke_color=AWS_C, stroke_width=1.5)
    rim = Circle(radius=r + 0.07, stroke_color=GUESS_C if unknown else MONEY_C, stroke_width=3)
    if unknown:
        rim = DashedVMobject(rim, num_dashes=18)
    nm = mono(name, name_size, S.WHITE if not unknown else S.GREY).next_to(disc, DOWN, buff=0.15)
    g = VGroup(rim, disc, ring, nm)
    lim = None
    if limit:
        lim = mono(limit, SZ + 8, MONEY_C).next_to(nm, DOWN, buff=0.08)
        g.add(lim)
    g.disc, g.name, g.limit = disc, nm, lim
    return g


def tick_row(unknown=False):
    if unknown:
        row = VGroup(*[chip("?", GUESS_C, size=SZ, fill=0.08) for _ in range(3)]).arrange(RIGHT, buff=0.1)
        for c in row:
            c.bg.become(DashedVMobject(c.bg.copy(), num_dashes=14))
        lab = sans("alerts at ? · e-mails ?", SZ, GUESS_C)
    else:
        row = VGroup(*[chip(t, MONEY_C, size=SZ, fill=0.08) for t in ("50 %", "80 %", "100 %")]).arrange(RIGHT, buff=0.1)
        lab = sans("+ forecast > 100 %", SZ, MONEY_C)
    return VGroup(row, lab).arrange(DOWN, buff=0.1)


def red_card(text, width=None):
    t = serif(text, 26, S.WHITE)
    bg = RoundedRectangle(width=(width or t.width + 0.6), height=t.height + 0.45, corner_radius=0.12,
                          stroke_color=ERR_C, stroke_width=3).set_fill(ERR_C, 0.12)
    t.move_to(bg)
    return VGroup(bg, t)


def sprinkler():
    """A ceiling sprinkler head: a short pipe, a deflector, no water."""
    pipe = Line(UP * 0.35, ORIGIN, color=S.GREY, stroke_width=5)
    head = Polygon([-0.22, 0, 0], [0.22, 0, 0], [0.1, -0.2, 0], [-0.1, -0.2, 0], stroke_color=S.GREY,
                   stroke_width=2.5).set_fill(S.GREY_DARK, 1)
    defl = Line([-0.3, -0.3, 0], [0.3, -0.3, 0], color=S.GREY, stroke_width=4)
    return VGroup(pipe, head, defl)


def glass_box(content, width, height, color=MONEY_C, frosted=False):
    bg = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=color, stroke_width=2.5)
    bg.set_fill(S.GREY_DARK if frosted else S.BLUE, 0.6 if frosted else 0.06)
    content.move_to(bg)
    g = VGroup(bg, content)
    if frosted:
        fog = RoundedRectangle(width=width - 0.08, height=height - 0.08, corner_radius=0.08, stroke_width=0) \
            .set_fill(S.GREY_DARK, 0.65).move_to(bg)
        g.add(fog)
    g.bg = bg
    return g


class SmokeNotSprinklers(VoiceScene):
    def construct(self):
        trk = tracker_at("budget")
        self.add(trk)

        # ------------------------------------------------------------ 1 · three detectors
        XS = [-4.35, 0.0, 4.35]
        DY = 1.95
        d_bed = detector("AC215-Bedrock-Monthly", "$30")
        d_sm = detector("AC215-SageMaker-Monthly", "$40")
        d_all = detector("all services · name ?", "$200", unknown=True)
        dets = [d_bed, d_sm, d_all]
        for d, x in zip(dets, XS):
            d.shift(np.array([x, DY, 0]) - d.disc.get_center())
        ceiling = Line([-6.5, 2.62, 0], [6.5, 2.62, 0], color=S.GREY_DARK, stroke_width=3)
        born = [stamp("09-29 · M1", MONEY_C, size=SZ, angle=0.12).next_to(d_bed.disc, RIGHT, buff=0.35),
                stamp("11-04 · M3", MONEY_C, size=SZ, angle=0.12).next_to(d_sm.disc, RIGHT, buff=0.35)]
        planned = VGroup(sans("planned: $20", SZ, S.GREY)).next_to(d_sm.limit, RIGHT, buff=0.3)
        per_m = sans("per month", SZ, S.GREY).next_to(d_bed.limit, LEFT, buff=0.3)
        ticks = [tick_row().next_to(d_bed.limit, DOWN, buff=0.2), tick_row().next_to(d_sm.limit, DOWN, buff=0.2),
                 tick_row(True).next_to(d_all.limit, DOWN, buff=0.2)]
        src = mono("TEAM_SETUP.md:29", SZ, S.GREY).move_to([-4.35, -1.35, 0])
        owner = person("the owner", 0.6, SZ).move_to([0, -2.55, 0])
        obox = Rectangle(width=0.5, height=0.32, stroke_color=S.WHITE, stroke_width=2).next_to(owner, RIGHT, buff=0.15)
        wires = VGroup(Line(ticks[0].get_bottom() + DOWN * 0.05, owner.get_left() + LEFT * 0.1 + UP * 0.2,
                            color=MONEY_C, stroke_width=2),
                       Line(ticks[1].get_bottom() + DOWN * 0.05, owner.get_top() + UP * 0.1,
                            color=MONEY_C, stroke_width=2))
        wire3 = DashedLine(ticks[2].get_bottom() + DOWN * 0.05, obox.get_right() + RIGHT * 0.1, color=GUESS_C,
                           stroke_width=2)
        unk = inferred("not recorded · A3 / ask the owner", SZ).move_to([3.3, -3.25, 0])

        with self.voiceover(SAY[0]) as vo:
            q = serif("So what watches money?", 34, S.WHITE).move_to([0, 0.6, 0])
            self.play(FadeIn(q), run_time=0.5)
            vo.wait_until("AWS Budgets")
            ab = sans("AWS Budgets = an alarm for money", SZ + 6, MONEY_C).next_to(q, DOWN, buff=0.35)
            self.play(FadeIn(ab, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Two carry")
            self.play(FadeOut(q), FadeOut(ab), Create(ceiling), run_time=0.5)
            self.play(FadeIn(d_bed.disc), FadeIn(d_bed[0]), FadeIn(d_bed[2]), FadeIn(d_bed.name),
                      FadeIn(d_sm.disc), FadeIn(d_sm[0]), FadeIn(d_sm[2]), FadeIn(d_sm.name), run_time=0.7)
            self.play(Indicate(d_bed.name[:5], color=MONEY_C), Indicate(d_sm.name[:5], color=MONEY_C), run_time=0.7)
            vo.wait_until("One is thirty")
            self.play(Write(d_bed.limit), FadeIn(per_m), FadeIn(born[0], scale=1.4), run_time=0.7)
            vo.wait_until("The other is forty")
            self.play(Write(d_sm.limit), FadeIn(born[1], scale=1.4), run_time=0.7)
            vo.wait_until("an earlier plan")
            self.play(FadeIn(planned, shift=LEFT * 0.1), run_time=0.4)
            vo.wait_until("Each e-mails")
            self.play(FadeIn(owner), FadeIn(obox), run_time=0.4)
            vo.wait_until("at fifty")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in ticks[0][0]], lag_ratio=0.4),
                      LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in ticks[1][0]], lag_ratio=0.4), run_time=1.2)
            vo.wait_until("when the month's forecast")
            self.play(FadeIn(ticks[0][1]), FadeIn(ticks[1][1]), Create(wires), FadeIn(src), run_time=0.8)
            vo.wait_until("There's also")
            self.play(FadeIn(d_all, shift=DOWN * 0.1), run_time=0.7)
            vo.wait_until("The team notes")
            self.play(FadeIn(ticks[2]), Create(wire3), run_time=0.7)
            self.play(FadeIn(unk, shift=UP * 0.1), run_time=0.5)
        scene1 = VGroup(*dets, *born, planned, per_m, *ticks, src, owner, obox, wires, wire3, unk)

        # ------------------------------------------------------------ 2 · the Bedrock budget fills
        BX0, BX100, BY = -3.6, 2.4, 0.55
        BMAX = 3.6
        per = (BX100 - BX0) / 100.0
        frame = Rectangle(width=BMAX - BX0, height=0.42, stroke_color=MONEY_C, stroke_width=2) \
            .move_to([(BX0 + BMAX) / 2, BY, 0])
        lim_line = DashedLine([BX100, BY - 0.45, 0], [BX100, BY + 0.45, 0], color=S.WHITE, stroke_width=2.5)
        marks = VGroup()
        for pct, lab in ((50, "$15"), (80, "$24"), (100, "$30")):
            x = BX0 + pct * per
            marks.add(VGroup(Line([x, BY - 0.21, 0], [x, BY + 0.21, 0], color=S.WHITE, stroke_width=2),
                             mono(f"{pct} %", SZ, S.WHITE).move_to([x, BY + 0.5, 0]),
                             mono(lab, SZ, MONEY_C).move_to([x, BY - 0.5, 0])))
        spent = ValueTracker(0.0)

        def fill():
            v = spent.get_value()
            w = max(0.01, v * per)
            col = MONEY_C if v <= 100 else ERR_C
            return Rectangle(width=w, height=0.38, stroke_width=0).set_fill(col, 0.75) \
                .move_to([BX0 + w / 2, BY, 0])

        bar_lab = sans("Bedrock spend this month", SZ, S.GREY).next_to(frame, UP, buff=0.55).align_to(frame, LEFT)
        own2 = VGroup(person("the owner", 0.6, SZ), Rectangle(width=0.5, height=0.32, stroke_color=S.WHITE,
                                                               stroke_width=2))
        own2[1].next_to(own2[0], RIGHT, buff=0.15)
        own2.move_to([5.3, -1.0, 0])
        count = ValueTracker(0)
        cnt = always_redraw(lambda: mono(str(int(count.get_value())), SZ + 4, S.WHITE).next_to(own2[1], UP, buff=0.1))
        spr = sprinkler().move_to([0.9, 2.3, 0])
        spr_lab = sans("sprinkler: dry", SZ, S.GREY).next_to(spr, RIGHT, buff=0.2)
        # Bedrock calls keep flowing
        app = VGroup(RoundedRectangle(width=1.6, height=0.6, corner_radius=0.1, stroke_color=S.BLUE, stroke_width=2.5),
                     sans("our calls", SZ, S.BLUE))
        app[1].move_to(app[0])
        app.move_to([-4.6, -1.6, 0])
        brk = VGroup(RoundedRectangle(width=1.6, height=0.6, corner_radius=0.1, stroke_color=AWS_C, stroke_width=2.5),
                     sans("Bedrock", SZ, AWS_C))
        brk[1].move_to(brk[0])
        brk.move_to([0.6, -1.6, 0])
        pipe = Line(app.get_right(), brk.get_left(), color=S.GREY_DARK, stroke_width=2)
        still = sans("still answered ✓", SZ, OK_C).next_to(brk, RIGHT, buff=0.25)

        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(scene1), run_time=0.6)
            bed = detector("AC215-Bedrock-Monthly", "$30", r=0.38)
            bed.shift(np.array([-5.0, 2.0, 0]) - bed.disc.get_center())
            bed.limit.next_to(bed.disc, RIGHT, buff=0.25)
            bed.name.next_to(bed.disc, RIGHT, buff=0.25).shift(UP * 0.0)
            bed.limit.next_to(bed.name, RIGHT, buff=0.25)
            self.play(FadeIn(bed), FadeIn(frame), FadeIn(bar_lab), FadeIn(marks), FadeIn(lim_line),
                      FadeIn(own2), FadeIn(spr), FadeIn(spr_lab), FadeIn(app), FadeIn(brk), Create(pipe), run_time=0.8)
            self.add(always_redraw(fill), cnt)
            flow = [0]

            def call_dot():
                d = Dot(app.get_right(), radius=0.08, color=S.BLUE)
                return d

            def send(pct):
                self.play(spent.animate.set_value(pct), run_time=1.0, rate_func=linear)
                env = envelope(0.55, 0.36).move_to(bed.disc)
                self.play(Flash(bed.disc, color=MONEY_C, line_length=0.15), FadeIn(env), run_time=0.3)
                self.play(env.animate.move_to(own2[1]), count.animate.set_value(count.get_value() + 1),
                          path_arc=-0.5, run_time=0.8)
                self.remove(env)

            vo.wait_until("At each mark")
            send(50)
            send(80)
            vo.wait_until("At a hundred percent")
            send(100)
            vo.wait_until("nothing else happens")
            self.play(Wiggle(spr, scale_value=1.15), Indicate(spr_lab, color=S.WHITE), run_time=0.8)
            vo.wait_until("Calls keep working")
            dots = VGroup(*[call_dot() for _ in range(4)])
            self.play(LaggedStart(*[MoveAlongPath(d, Line(app.get_right(), brk.get_left())) for d in dots],
                                  lag_ratio=0.3), run_time=1.2)
            self.remove(*dots)
            self.play(FadeIn(still), run_time=0.3)
            vo.wait_until("and the bill keeps")
            dots2 = VGroup(*[call_dot() for _ in range(4)])
            self.play(spent.animate.set_value(118), LaggedStart(*[MoveAlongPath(d, Line(app.get_right(), brk.get_left()))
                                                                    for d in dots2], lag_ratio=0.3),
                      run_time=1.6, rate_func=linear)
            self.remove(*dots2)
            over = mono("$35 …", SZ, ERR_C).move_to([BMAX + 0.55, BY, 0])
            self.play(FadeIn(over), run_time=0.3)
            vo.wait_until("A budget is a smoke alarm")
            card = red_card("a Budget alerts; it does not stop calls by itself").move_to([-0.4, -2.85, 0])
            self.play(FadeIn(card, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("nothing turns off")
            self.play(Circumscribe(spr, color=ERR_C), run_time=0.8)
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not trk])), run_time=0.6)

        # ------------------------------------------------------------ 3 · the gap
        gx = [-4.3, -0.4, 4.0]
        g_dets = [detector("AC215-Bedrock-Monthly", "$30", r=0.34), detector("AC215-SageMaker-Monthly", "$40", r=0.34),
                  detector("all services", "$200", r=0.34, unknown=True)]
        for d, x in zip(g_dets, gx):
            d.shift(np.array([x, 2.0, 0]) - d.disc.get_center())
        covers = ["Bedrock only", "SageMaker only", "everything"]
        cones, clabs = [], []
        for d, c, unknown in zip(g_dets, covers, (False, False, True)):
            top = d.limit.get_bottom() + DOWN * 0.1
            cone = Polygon(top + LEFT * 0.25, top + RIGHT * 0.25, top + DOWN * 1.25 + RIGHT * 1.3,
                           top + DOWN * 1.25 + LEFT * 1.3, stroke_width=0).set_fill(GUESS_C if unknown else MONEY_C, 0.12)
            cones.append(cone)
            clabs.append(sans(c, SZ, GUESS_C if unknown else MONEY_C).move_to(cone.get_bottom() + UP * 0.25))
        taxi = taxi_meter("$5.64–6.12", "Fargate + load balancer", width=2.6, size=24, passengers=None)
        taxi[2].become(sans("METER", SZ, MONEY_C).next_to(taxi.display, UP, buff=0.08).align_to(taxi.display, LEFT))
        taxi.move_to([-7.8, -1.75, 0])
        xs = [no_x() for _ in range(2)]

        with self.voiceover(SAY[2]) as vo:
            self.play(*[FadeIn(d) for d in g_dets], *[FadeIn(c) for c in cones], *[FadeIn(l) for l in clabs],
                      run_time=0.8)
            vo.wait_until("The taxi meter")
            self.play(taxi.animate.move_to([gx[0], -1.75, 0]), run_time=1.0)
            xs[0].move_to(cones[0].get_bottom() + DOWN * 0.15 + RIGHT * 1.6)
            self.play(FadeIn(xs[0], scale=1.4), run_time=0.4)
            self.play(taxi.animate.move_to([gx[1], -1.75, 0]), run_time=0.8)
            xs[1].move_to(cones[1].get_bottom() + DOWN * 0.15 + RIGHT * 1.6)
            self.play(FadeIn(xs[1], scale=1.4), run_time=0.4)
            vo.wait_until("because neither")
            nocov = sans("neither covers Fargate or load balancers", SZ + 2, ERR_C).move_to([-2.35, -3.05, 0])
            self.play(FadeIn(nocov), run_time=0.5)
            vo.wait_until("Only the two hundred")
            self.play(taxi.animate.move_to([gx[2], -1.75, 0]), run_time=0.9)
            self.play(cones[2].animate.set_fill(GUESS_C, 0.3), Indicate(clabs[2], color=S.WHITE), run_time=0.6)
            only = VGroup(sans("the only alert", SZ + 2, S.WHITE), mono("TEAM_SETUP.md:731", SZ, S.GREY)) \
                .arrange(DOWN, buff=0.06).move_to([4.0, -3.05, 0])
            self.play(FadeIn(only), run_time=0.5)
            self.wait(max(0.1, vo.remaining()))
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not trk])), run_time=0.6)

        # ------------------------------------------------------------ 4 · who would have noticed?
        days = [f"11-{d}" for d in range(12, 27)]
        RX0, RX1, RY = -6.0, 1.6, -2.85
        stepx = (RX1 - RX0) / (len(days) - 1)
        dx = {d: RX0 + i * stepx for i, d in enumerate(days)}
        ribbon = VGroup(Line([RX0 - 0.2, RY, 0], [RX1 + 0.2, RY, 0], color=S.GREY, stroke_width=2.5))
        for d, x in dx.items():
            ribbon.add(Line([x, RY - 0.08, 0], [x, RY + 0.08, 0], color=S.GREY, stroke_width=2))
            if d in ("11-12", "11-16", "11-20", "11-24", "11-26"):
                ribbon.add(mono(d, SZ, S.GREY).move_to([x, RY - 0.32, 0]))
        note_t = VGroup(serif("“deploy shortly before grading", 24, S.BG),
                        serif("and delete it right after”", 24, S.BG)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        note_bg = Rectangle(width=note_t.width + 0.4, height=note_t.height + 0.35, stroke_width=0) \
            .set_fill(S.YELLOW, 0.92).move_to(note_t)
        note_src = mono("deploy/retrieve/README.md:72-73", SZ, S.GREY)
        note = VGroup(note_bg, note_t)
        note.move_to([-3.4, 2.25, 0]).rotate(0.03)
        note_src.next_to(note, DOWN, buff=0.12).align_to(note, LEFT)

        # the $200 column
        CX, CY0, CY1 = 4.6, -2.65, 2.0
        cper = (CY1 - CY0) / 200.0
        col = Rectangle(width=0.8, height=CY1 - CY0, stroke_color=GUESS_C, stroke_width=2) \
            .move_to([CX, (CY0 + CY1) / 2, 0])
        col_head = sans("$200 catch-all", SZ + 2, S.WHITE).next_to(col, UP, buff=0.12)
        cmarks = VGroup()
        for v, pct in ((100, "50 %"), (160, "80 %"), (200, "100 %")):
            y = CY0 + v * cper
            cmarks.add(VGroup(DashedLine([CX - 0.55, y, 0], [CX + 0.55, y, 0], color=GUESS_C, stroke_width=2.5),
                              mono(f"${v}", SZ, GUESS_C).move_to([CX + 1.05, y, 0]),
                              mono(pct, SZ, GUESS_C).move_to([CX - 1.05, y, 0])))
        ifours = inferred("if marks like ours", SZ).move_to([4.3, -3.3, 0])
        ecs_lab = sans("ECS", SZ, MONEY_C).next_to(col, LEFT, buff=0.15).align_to(col, DOWN)
        run = ValueTracker(0.0)
        TOTAL = 85.0

        def colfill():
            v = run.get_value() * TOTAL
            h = max(0.01, v * cper)
            return Rectangle(width=0.72, height=h, stroke_width=0).set_fill(MONEY_C, 0.8) \
                .move_to([CX, CY0 + h / 2, 0])

        def ribbar():
            f = run.get_value()
            x = dx["11-12"] + (dx["11-26"] - dx["11-12"]) * f
            w = max(0.01, x - dx["11-12"])
            return Rectangle(width=w, height=0.2, stroke_width=0).set_fill(MONEY_C, 0.85) \
                .move_to([dx["11-12"] + w / 2, RY + 0.25, 0])

        # four alarms and two course budgets
        alarms = VGroup(*[smoke_detector(None, "OK", radius=0.3) for _ in range(4)]).arrange(RIGHT, buff=0.3)
        alarms.move_to([-4.6, -0.2, 0])
        al_lab = sans("our 4 alarms", SZ, AWS_C).next_to(alarms, UP, buff=0.15)
        al_no = sans("answers, not money", SZ, S.GREY).next_to(alarms, DOWN, buff=0.2)
        cb = VGroup(*[detector(n, None, r=0.3, name_size=SZ) for n in ("Bedrock", "SageMaker")])
        cb.arrange(RIGHT, buff=1.0).move_to([-0.4, -0.15, 0])
        cb_lab = sans("2 course budgets", SZ, MONEY_C).next_to(cb, UP, buff=0.15)
        cb_no = sans("don't cover the taxi", SZ, S.GREY).next_to(cb, DOWN, buff=0.15)

        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(note, shift=DOWN * 0.15), FadeIn(note_src), Create(ribbon), run_time=0.8)
            vo.wait_until("Instead")
            self.play(FadeIn(col), FadeIn(col_head), FadeIn(ecs_lab), run_time=0.5)
            cf, rb = always_redraw(colfill), always_redraw(ribbar)
            self.add(cf, rb)
            self.play(run.animate.set_value(1.0), run_time=max(2.0, vo.until("Would anything") - 0.3), rate_func=linear)
            self.remove(cf, rb)
            cf, rb = colfill(), ribbar()
            self.add(cf, rb)
            tot = VGroup(mono("≈ $79–92", SZ + 2, MONEY_C)).next_to(cf, LEFT, buff=0.2).align_to(cf, UP)
            self.play(FadeIn(tot), run_time=0.3)
            vo.wait_until("Not our four")
            self.play(FadeIn(alarms), FadeIn(al_lab), run_time=0.5)
            self.play(*[Rotate(a, angle=0.25, rate_func=there_and_back) for a in alarms], FadeIn(al_no), run_time=0.7)
            vo.wait_until("Not the two course")
            self.play(FadeIn(cb), FadeIn(cb_lab), run_time=0.5)
            self.play(*[Rotate(c, angle=0.25, rate_func=there_and_back) for c in cb], FadeIn(cb_no), run_time=0.7)
            vo.wait_until("Only the catch-all")
            self.play(Indicate(col_head, color=GUESS_C), run_time=0.6)
            vo.wait_until("And even if")
            self.play(LaggedStart(*[Create(m[0]) for m in cmarks], lag_ratio=0.3),
                      LaggedStart(*[FadeIn(VGroup(m[1], m[2])) for m in cmarks], lag_ratio=0.3),
                      FadeIn(ifours), run_time=1.0)
            vo.wait_until("never reached half")
            gap = DoubleArrow([CX + 0.55, CY0 + 85 * cper, 0], [CX + 0.55, CY0 + 100 * cper, 0], buff=0,
                              color=ERR_C, stroke_width=3, tip_length=0.12)
            self.play(GrowFromCenter(gap), Indicate(cmarks[0], color=ERR_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining()))
        stage4 = Group(*[m for m in self.mobjects if m is not trk])
        card = pause_and_ponder(self, "The taxi ran 11-12 → 11-26. On 11-20, which of our\n"
                                      "4 alarms or 3 budgets could have e-mailed anyone about it?", seconds=8)

        # ------------------------------------------------------------ 5 · the answer + who sees the bill
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(card), FadeOut(stage4), run_time=0.6)
            lines = VGroup(serif("Only the $200 catch-all, and only if the whole account's", 26, S.WHITE),
                           serif("spend or forecast crossed its first mark.", 26, S.WHITE),
                           serif("The taxi alone stayed under $100. No alarm watches money.", 26, S.WHITE)) \
                .arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            abg = RoundedRectangle(width=lines.width + 0.7, height=lines.height + 0.6, corner_radius=0.12,
                                   stroke_color=GUESS_C, stroke_width=2.5).set_fill(S.BG, 0.96)
            ans = VGroup(abg, lines.move_to(abg)).move_to([0, 1.4, 0])
            atag = inferred("A3 / A14", SZ).next_to(abg, DOWN, buff=0.15).align_to(abg, RIGHT)
            self.play(FadeIn(ans, shift=DOWN * 0.1), FadeIn(atag), run_time=0.7)
            vo.wait_until("That total includes")
            prod = VGroup(sans("account total =", SZ + 2, S.GREY),
                          chip("our services", MONEY_C, size=SZ, mono_font=False),
                          sans("+", SZ + 2, S.GREY),
                          chip("production (can't see)", S.GREY, size=SZ, mono_font=False)).arrange(RIGHT, buff=0.15)
            prod.move_to([0, -0.9, 0])
            self.play(FadeIn(prod, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("So probably nobody's")
            guess = inferred("probably nobody's alarm saw the taxi · only the owner can check", SZ).move_to([0, -1.9, 0])
            self.play(FadeIn(guess), run_time=0.5)

            vo.wait_until("And your own view")
            self.play(FadeOut(VGroup(ans, atag, prod, guess)), run_time=0.5)
            # WhoSeesTheBill
            WX = 1.75
            wall = DashedLine([WX, 2.85, 0], [WX, -2.9, 0], color=S.BLUE, stroke_width=4, dash_length=0.18)
            wall_l = sans("glass wall", SZ, S.BLUE).move_to([WX, -3.2, 0])
            team = sans("team side", SZ, S.GREY).move_to([-4.0, 2.55, 0])
            own_side = sans("owner side", SZ, S.GREY).move_to([4.3, 2.55, 0])
            conny = person("Conny", 0.75, SZ).move_to([-5.6, 0.3, 0])
            ck = key_glyph(0.45).next_to(conny, RIGHT, buff=0.1).shift(DOWN * 0.1)
            boxes = VGroup()
            for nm in ("AC215-Bedrock-Monthly", "AC215-SageMaker-Monthly"):
                content = VGroup(mono(nm, SZ, S.WHITE), sans("limit · actual · forecast", SZ, MONEY_C)) \
                    .arrange(DOWN, buff=0.08)
                boxes.add(glass_box(content, 4.2, 1.15))
            boxes.arrange(DOWN, buff=0.35).move_to([-1.35, 0.6, 0])
            locks = VGroup(*[padlock(0.32, S.WHITE).next_to(b.bg, LEFT, buff=0.12) for b in boxes])
            vb = mono("budgets:ViewBudget on budget/AC215-*", SZ, S.GREY).move_to([-2.35, -1.25, 0])
            frosted = glass_box(VGroup(mono("$200 · all services", SZ, S.WHITE)), 3.7, 0.9, color=GUESS_C, frosted=True)
            frosted.move_to([4.3, 1.55, 0])
            ledger = VGroup(RoundedRectangle(width=2.2, height=1.3, corner_radius=0.08, stroke_color=AWS_C,
                                             stroke_width=2.5).set_fill(S.GREY_DARKER, 1))
            ledger.add(VGroup(sans("Cost Explorer", SZ, AWS_C),
                              VGroup(*[Line(LEFT * 0.8, RIGHT * 0.8, color=S.GREY_DARK, stroke_width=3)
                                       for _ in range(3)]).arrange(DOWN, buff=0.15)).arrange(DOWN, buff=0.15)
                       .move_to(ledger[0]))
            ledger.move_to([3.4, -0.6, 0])
            llock = padlock(0.38, S.WHITE).next_to(ledger, UP, buff=-0.2).shift(RIGHT * 0.85)
            jar = VGroup(RoundedRectangle(width=0.8, height=1.0, corner_radius=0.15, stroke_color=MONEY_C,
                                          stroke_width=2.5).set_fill(MONEY_C, 0.15))
            jar.add(sans("credits", SZ, MONEY_C).next_to(jar[0], DOWN, buff=0.08))
            jar.move_to([5.75, -0.55, 0])
            boss = person("the owner", 0.65, SZ).move_to([4.5, -2.3, 0])

            self.play(Create(wall), FadeIn(wall_l), FadeIn(team), FadeIn(own_side), run_time=0.6)
            self.play(FadeIn(conny), FadeIn(ck), FadeIn(boxes), FadeIn(locks), FadeIn(frosted),
                      FadeIn(ledger), FadeIn(llock), FadeIn(jar), FadeIn(boss), run_time=0.8)
            vo.wait_until("Your key opens")
            for b, lk in zip(boxes, locks):
                self.play(ck.animate.next_to(lk, LEFT, buff=0.05), run_time=0.5)
                self.play(lk.animate.shift(UP * 0.12).set_color(OK_C), b.bg.animate.set_stroke(OK_C),
                          run_time=0.35)
            self.play(FadeIn(vb), run_time=0.4)
            vo.wait_until("and none of the bill")
            self.play(ck.animate.next_to(wall, LEFT, buff=0.1).shift(DOWN * 0.6), run_time=0.5)
            bump = no_x(0.45).move_to([WX, -0.6, 0])
            self.play(FadeIn(bump, scale=1.4), Wiggle(ck), run_time=0.6)
            self.wait(max(0.1, vo.remaining()))
        self.wait(1.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)


def no_x(size=0.4, color=ERR_C):
    return VGroup(Line([-size / 2, -size / 2, 0], [size / 2, size / 2, 0], color=color, stroke_width=7),
                  Line([-size / 2, size / 2, 0], [size / 2, -size / 2, 0], color=color, stroke_width=7))
