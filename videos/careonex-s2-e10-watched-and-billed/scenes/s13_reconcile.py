"""S13 · Five prices, one service (PriceReconciler + the bill schematic).

1. The five GOLD tags from S10 stand in a row, then are pulled down onto a ruler: size (1 / 2 / 4 vCPU) across,
   what's on the receipt (task + ALB / + public IPv4) down. $1.70 snaps to 1 vCPU; × 30 = $51 ≈ "$50/month" (INFERRED).
2. $2.50–3 → 2 vCPU task + ALB = $2.93/day; $3–4 → 2 vCPU + IPv4 with a GREY runbook line $3.3–3.8/day.
3. $5.6–6.1 → 4 vCPU + IPv4, the one that ran. The runbook's hourly receipt prints; 24 hourly coins drop, passengers 0.
4. The calendar ribbon: a zoom inset of 11-11 23:04 → 23:23 → 23:32 (both billed for a sliver), the GOLD run bar to
   11-26 (hour unknown), the taxi display rolls to ≈ $79–92 (INFERRED) and freezes under a RED stamp.
5. The M4 task file card; the errata card on "$50/month"; bars to scale: $50 vs $170–185 per 30 days.
6. What the bill looks like (ILLUSTRATION): rows by AWS service, three GOLD rows for our one service, the rest frosted
   (production); a tag filter catches the training job, not the service (no tag). M5 fix: tag the service.
7. The padlocked Cost Explorer door; only the owner's key. Card: two questions for any cost table.
"""

from manim import *

from explainer.scene import VoiceScene
from common import (ERR_C, GUESS_C, MONEY_C, NARRATION, OK_C, RECEIPT, S, coin, deleted_stamp, evidence_tag,
                    illustration_label, inferred, key_glyph, mono, p2_tracker, padlock, person, price_tag, sans,
                    serif, taxi_meter)

SAY = NARRATION["S13"]
SZ = 20

SHORT = ["≈ $50/month", "$1.70/day", "$2.50–3/day", "$3–4/day", "$5.6–6.1/day"]
COLS = [-2.3, 0.9, 4.1]           # 1 / 2 / 4 vCPU
ROWS = [0.25, -1.65]              # task + ALB / task + ALB + public IPv4
CW, X0, X1 = 3.2, -3.9, 5.7


def tracker_at(active):
    trk = p2_tracker(active, size=SZ)
    trk.shift(DOWN * (trk.get_top()[1] - 3.55))
    return trk


def gold_card(lines, width, color=MONEY_C, header=None):
    body = VGroup(*lines).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if header is not None:
        body = VGroup(header, body).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    if body.width > width - 0.5:
        body.scale_to_fit_width(width - 0.5)
    bg = RoundedRectangle(width=width, height=body.height + 0.45, corner_radius=0.12, stroke_color=color,
                          stroke_width=2.5).set_fill(S.BG, 0.96)
    body.move_to(bg)
    g = VGroup(bg, body)
    g.bg, g.body = bg, body
    return g


class Reconcile(VoiceScene):
    def construct(self):
        trk = tracker_at("taxi meter")
        self.add(trk)

        # ------------------------------------------------------------ 1 · tags onto the ruler
        tags = VGroup(*[price_tag(p, size=22) for p in SHORT])
        for t, x in zip(tags, [-5.0, -2.5, 0.0, 2.5, 5.0]):
            t.move_to([x, 2.5, 0])
        heads = VGroup(*[sans(f"{n} vCPU", SZ + 2, S.WHITE).move_to([x, 1.45, 0]) for n, x in zip((1, 2, 4), COLS)])
        size_lab = sans("size →", SZ, S.GREY).move_to([-5.2, 1.45, 0])
        rlabs = VGroup(VGroup(sans("task", SZ, S.WHITE), sans("+ ALB", SZ, S.WHITE)).arrange(DOWN, buff=0.06),
                       VGroup(sans("task", SZ, S.WHITE), sans("+ ALB", SZ, S.WHITE),
                              sans("+ public IPv4", SZ, MONEY_C)).arrange(DOWN, buff=0.06))
        for r, y in zip(rlabs, ROWS):
            r.move_to([-5.25, y, 0])
        receipt_lab = sans("on the receipt ↓", SZ, S.GREY).move_to([-5.25, 0.98, 0])
        hl = VGroup(*[Line([-6.4, y, 0], [X1, y, 0], color=S.GREY_DARK, stroke_width=2) for y in (1.15, -0.7, -2.6)])
        vl = VGroup(*[Line([x, 1.75, 0], [x, -2.6, 0], color=S.GREY_DARK, stroke_width=2)
                      for x in (X0, X0 + CW, X0 + 2 * CW, X1)])
        grid = VGroup(hl, vl)

        def cell(c, r, dy=0.0):
            return np.array([COLS[c], ROWS[r] + dy, 0])

        with self.voiceover(SAY[0]) as vo:
            self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.2) for t in tags], lag_ratio=0.15), run_time=1.0)
            vo.wait_until("They aren't five")
            self.play(LaggedStart(*[Wiggle(t, scale_value=1.05) for t in tags], lag_ratio=0.1), run_time=1.0)
            vo.wait_until("three sizes")
            self.play(Create(vl), LaggedStart(*[FadeIn(h, shift=DOWN * 0.1) for h in heads], lag_ratio=0.25),
                      FadeIn(size_lab), run_time=0.9)
            vo.wait_until("two shopping lists")
            self.play(Create(hl), FadeIn(rlabs, shift=RIGHT * 0.1), FadeIn(receipt_lab), run_time=0.9)
            vo.wait_until("The fifty dollars")
            self.play(Indicate(tags[0], color=MONEY_C, scale_factor=1.1), run_time=0.6)
            vo.wait_until("one v C P U")
            self.play(tags[1].animate.move_to(cell(0, 0, 0.55)), path_arc=-0.6, run_time=0.8)
            times = mono("× 30 = $51", SZ + 4, MONEY_C).move_to(cell(0, 0, 0.0))
            vo.wait_until("times thirty")
            self.play(Write(times), run_time=0.7)
            vo.wait_until("is fifty-one")
            approx = mono("≈", SZ + 4, S.GREY)
            self.play(tags[0].animate.scale(0.9).move_to(cell(0, 0, -0.55) + RIGHT * 0.2), path_arc=0.5,
                      run_time=0.8)
            approx.next_to(tags[0], LEFT, buff=0.12)
            self.play(FadeIn(approx), run_time=0.3)
            vo.wait_until("That's our best")
            reading = VGroup(evidence_tag("inferred", None, SZ), serif("our reading", SZ + 2, GUESS_C)).arrange(DOWN, buff=0.1).move_to(cell(0, 1))
            self.play(FadeIn(reading, shift=UP * 0.1), run_time=0.5)

        # ------------------------------------------------------------ 2 · 2 vCPU, two shopping lists
        with self.voiceover(SAY[1]) as vo:
            self.play(tags[2].animate.move_to(cell(1, 0, 0.55)), path_arc=-0.5, run_time=0.8)
            vo.wait_until("counting the task")
            eq = mono("= $2.93/day", SZ + 4, MONEY_C).move_to(cell(1, 0, -0.05))
            self.play(Write(eq), Indicate(rlabs[0], color=MONEY_C), run_time=0.8)
            vo.wait_until("but not the public")
            self.play(Indicate(rlabs[1][2], color=MONEY_C, scale_factor=1.15), run_time=0.7)
            vo.wait_until("Three to four")
            self.play(tags[3].animate.move_to(cell(1, 1, 0.55)), path_arc=0.5, run_time=0.8)
            vo.wait_until("the runbook's own row")
            rb = VGroup(sans("runbook's 2 vCPU row:", SZ, S.GREY), mono("$3.3–3.8/day", SZ + 2, S.GREY)) \
                .arrange(DOWN, buff=0.06).move_to(cell(1, 1, -0.3))
            self.play(FadeIn(rb, shift=DOWN * 0.1), run_time=0.6)

        # ------------------------------------------------------------ 3 · the one that ran + the receipt
        with self.voiceover(SAY[2]) as vo:
            self.play(tags[4].animate.move_to(cell(2, 1, 0.55)), path_arc=0.5, run_time=0.8)
            vo.wait_until("four v C P U")
            ran = sans("the one that ran", SZ + 4, MONEY_C).move_to(cell(2, 1, -0.05))
            self.play(FadeIn(ran), Circumscribe(tags[4], color=MONEY_C), run_time=0.8)
            vo.wait_until("chosen after")
            why = VGroup(mono("976 ms", SZ, ERR_C), sans("test at 2 vCPU → 4", SZ, S.GREY)) \
                .arrange(RIGHT, buff=0.12).move_to(cell(2, 1, -0.55))
            self.play(FadeIn(why, shift=UP * 0.1), run_time=0.5)

            vo.wait_until("The receipt per hour")
            ruler = VGroup(grid, heads, size_lab, rlabs, receipt_lab, times, approx, reading, eq, rb, ran, why, tags)
            self.play(FadeOut(ruler), run_time=0.6)
            rows = []
            for name, val in RECEIPT:
                total = name.startswith("per")
                l = (sans if not total else sans)(name, SZ + 4, MONEY_C if total else S.WHITE)
                v = mono(val, SZ + 4, MONEY_C)
                rows.append((l, v))
            paper = RoundedRectangle(width=6.6, height=4.2, corner_radius=0.1, stroke_color=MONEY_C,
                                     stroke_width=2.5).set_fill(S.GREY_DARKER, 1).move_to([-2.4, 0.15, 0])
            ttl = sans("RECEIPT · retrieve, 4 vCPU", SZ, MONEY_C).next_to(paper.get_top(), DOWN, buff=0.18)
            ys = [1.25, 0.7, 0.15, -0.75, -1.3]
            for (l, v), y in zip(rows, ys):
                l.move_to([0, y, 0]).align_to(paper, LEFT).shift(RIGHT * 0.35)
                v.move_to([0, y, 0]).align_to(paper, RIGHT).shift(LEFT * 0.35)
            rule = DashedLine([-5.35, -0.3, 0], [0.55, -0.3, 0], color=MONEY_C, stroke_width=2)
            src = mono("deploy/retrieve/README.md:57-75", SZ, S.GREY).next_to(paper, DOWN, buff=0.12)
            self.play(FadeIn(paper), FadeIn(ttl), FadeIn(src), run_time=0.5)
            for (l, v), a in zip(rows[:3], ["about twenty cents", "two cents", "a few cents"]):
                vo.wait_until(a)
                self.play(FadeIn(l, shift=RIGHT * 0.1), Write(v), run_time=0.6)
            vo.wait_until("About a quarter")
            self.play(Create(rule), FadeIn(rows[3][0]), Write(rows[3][1]), run_time=0.7)
            self.play(FadeIn(rows[4][0]), Write(rows[4][1]), run_time=0.6)
            vo.wait_until("every hour")
            # the hourly drip: 24 coins, one per hour, nobody calling
            slots = VGroup(*[Circle(radius=0.19, stroke_color=S.GREY_DARK, stroke_width=1.5) for _ in range(24)])
            slots.arrange_in_grid(rows=4, cols=6, buff=0.12).move_to([4.1, 0.35, 0])
            hl24 = sans("24 hours", SZ, S.GREY).next_to(slots, UP, buff=0.15)
            pas = mono("passengers: 0", SZ, S.WHITE).next_to(slots, DOWN, buff=0.18)
            self.play(FadeIn(slots), FadeIn(hl24), FadeIn(pas), run_time=0.4)
            coins = VGroup(*[coin(0.19).move_to(s) for s in slots])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.3) for c in coins], lag_ratio=0.25),
                      run_time=max(1.5, vo.remaining() - 0.3))
        receipt = VGroup(paper, ttl, src, rule, *[m for r in rows for m in r])

        # ------------------------------------------------------------ 4 · the calendar ribbon
        days = [f"11-{d}" for d in range(11, 27)]
        RX0, RX1, RY = -5.8, 5.8, -1.25
        step = (RX1 - RX0) / (len(days) - 1)
        dx = {d: RX0 + i * step for i, d in enumerate(days)}
        ribbon = VGroup(Line([RX0 - 0.3, RY, 0], [RX1 + 0.3, RY, 0], color=S.GREY, stroke_width=2.5))
        for d, x in dx.items():
            ribbon.add(Line([x, RY - 0.08, 0], [x, RY + 0.08, 0], color=S.GREY, stroke_width=2))
            if d in ("11-11", "11-14", "11-17", "11-20", "11-23", "11-26"):
                ribbon.add(mono(d, SZ, S.GREY).move_to([x, RY - 0.32, 0]))
        utc = sans("UTC", SZ, S.GREY).next_to(ribbon[0], RIGHT, buff=0.1).shift(UP * 0.0)
        utc.move_to([RX0 + 0.1, RY - 0.75, 0])

        # zoom inset: 23:00 → 23:40 on 11-11
        box = RoundedRectangle(width=6.0, height=2.55, corner_radius=0.1, stroke_color=S.GREY,
                               stroke_width=1.8).set_fill(S.BG, 1).move_to([-3.25, 1.6, 0])
        zt = sans("11-11, 23:00 → 23:40", SZ, S.GREY).next_to(box.get_corner(UL), DR, buff=0.12)
        ZX0, ZX1 = -5.9, -0.6

        def zx(minute):
            return ZX0 + (ZX1 - ZX0) * minute / 40

        zoom_lines = VGroup(DashedLine(box.get_corner(DL), [dx["11-11"] - 0.05, RY + 0.1, 0], color=S.GREY_DARK),
                            DashedLine(box.get_corner(DR), [dx["11-11"] + 0.15, RY + 0.1, 0], color=S.GREY_DARK))
        b2 = Rectangle(width=zx(32) - zx(4), height=0.3, stroke_width=0).set_fill(MONEY_C, 0.45)
        b2.move_to([(zx(4) + zx(32)) / 2, 1.5, 0])
        b2l = mono("2 vCPU", SZ, S.WHITE).move_to(b2).shift(LEFT * 0.6)
        b4 = Rectangle(width=zx(40) - zx(23), height=0.3, stroke_width=0).set_fill(MONEY_C, 0.9)
        b4.move_to([(zx(23) + zx(40)) / 2, 0.95, 0])
        b4l = mono("4 vCPU", SZ, S.BG).move_to([(zx(32) + zx(40)) / 2, 0.95, 0])
        m04 = mono("23:04", SZ, S.WHITE).move_to([zx(4), 2.05, 0]).shift(RIGHT * 0.15)
        m23 = mono("23:23", SZ, S.WHITE).move_to([zx(23), 0.5, 0])
        m32 = mono("23:32", SZ, S.WHITE).move_to([zx(32), 2.05, 0])
        sliver = Rectangle(width=zx(32) - zx(23), height=0.88, stroke_color=ERR_C, stroke_width=2).set_fill(ERR_C, 0.15)
        sliver.move_to([(zx(23) + zx(32)) / 2, 1.22, 0])
        both = sans("both billed", SZ, ERR_C).move_to([zx(32) + 0.45, 0.5, 0])

        taxi = taxi_meter("$0", "≈ $5.64–6.12 per day", width=3.6, size=34, passengers=0).move_to([3.6, 1.55, 0])
        taxi[2].become(sans("METER", SZ, MONEY_C).next_to(taxi.display, UP, buff=0.08).align_to(taxi.display, LEFT))
        taxi[4].become(mono("passengers: 0", SZ, S.WHITE).next_to(taxi.display, UP, buff=0.08)
                       .align_to(taxi.display, RIGHT))
        run = ValueTracker(0.0)

        def reading():
            f = run.get_value()
            txt = "$0" if f < 0.02 else f"${79 * f:,.0f}–{92 * f:,.0f}"
            t = mono(txt, 34, MONEY_C).move_to(taxi.display)
            return t

        bar_y = RY + 0.25

        def runbar():
            f = run.get_value()
            x = dx["11-11"] + 0.04 + (dx["11-26"] - dx["11-11"] - 0.04) * f
            return Rectangle(width=max(0.02, x - dx["11-11"] - 0.04), height=0.22, stroke_width=0) \
                .set_fill(MONEY_C, 0.85).move_to([(dx["11-11"] + 0.04 + x) / 2, bar_y, 0])

        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(receipt), FadeOut(slots), FadeOut(coins), FadeOut(hl24), FadeOut(pas), run_time=0.5)
            self.play(Create(ribbon), FadeIn(utc), FadeIn(taxi.display), FadeIn(taxi[2:]), run_time=0.8)
            taxi.reading.become(mono("$0", 34, MONEY_C).move_to(taxi.display))
            self.add(taxi.reading)
            self.play(FadeIn(box), FadeIn(zt), Create(zoom_lines), run_time=0.5)
            vo.wait_until("at two v C P U")
            self.play(GrowFromEdge(b2, LEFT), FadeIn(m04), FadeIn(b2l), run_time=0.8)
            vo.wait_until("and was resized")
            self.play(GrowFromEdge(b4, LEFT), FadeIn(m23), FadeIn(b4l), run_time=0.8)
            self.play(FadeIn(m32), FadeIn(sliver), FadeIn(both), run_time=0.6)
            vo.wait_until("It ran until")
            self.remove(taxi.reading)
            rd = always_redraw(reading)
            bar = always_redraw(runbar)
            self.add(rd, bar)
            self.play(run.animate.set_value(1.0), run_time=max(2.0, vo.until("Fourteen or") - 0.2), rate_func=linear)
            final_rd = mono("≈ $79–92", 34, MONEY_C).move_to(taxi.display)
            final_bar = runbar()
            self.remove(rd, bar)
            self.add(final_bar, final_rd)
            unk = inferred("hour unknown", SZ).move_to([dx["11-26"] - 1.5, RY + 0.75, 0])
            st = deleted_stamp(SZ).move_to([dx["11-26"] - 0.8, RY - 0.95, 0])
            self.play(FadeIn(unk), FadeIn(st, scale=1.4), Flash(final_rd, color=MONEY_C), run_time=0.7)
            vo.wait_until("That's a guess")
            guess = inferred("dates × list prices · A14 settles", SZ).move_to([-1.6, -2.35, 0])
            self.play(FadeIn(guess, shift=UP * 0.1), run_time=0.5)
        cal = VGroup(ribbon, utc, box, zt, zoom_lines, b2, b2l, b4, b4l, m04, m23, m32, sliver, both, taxi, final_rd,
                     final_bar, unk, st, guess)

        # ------------------------------------------------------------ 5 · the M4 task file + errata
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(cal), run_time=0.5)
            hdr = sans("THE M4 TASK FILE ALREADY SAID SO", SZ, MONEY_C)
            q = [serif("“the team plan's ‘about $50/month’ is lower than your own", 26),
                 serif("runbook, so check which size you left running”", 26),
                 mono("3-one-command-mock-mode.md:966-968", SZ, S.GREY)]
            card = gold_card(q, 11.0, header=hdr).move_to([0, 1.85, 0])
            self.play(FadeIn(card, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("Three documents")
            t50 = price_tag("≈ $50/month", size=24).move_to([-4.6, 0.05, 0])
            files = sans("in 3 files", SZ, S.GREY).next_to(t50, DOWN, buff=0.1)
            err = gold_card([VGroup(sans("ERRATA", SZ, S.WHITE), serif("fix: ≈ $5.6–6.1 a day at 4 vCPU / 8 GB", 24))
                             .arrange(RIGHT, buff=0.25),
                             sans("(the runbook)", SZ, S.GREY)], 7.6, color=S.WHITE).move_to([1.95, 0.05, 0])
            self.play(FadeIn(t50), FadeIn(files), run_time=0.5)
            self.play(FadeIn(err, shift=LEFT * 0.4), run_time=0.6)
            vo.wait_until("about a third")
            BX, scale = -3.2, 9.0 / 185
            bl1 = sans("planned", SZ, S.GREY).move_to([-5.3, -1.55, 0])
            bl2 = sans("ran (30 days)", SZ, S.GREY).move_to([-5.3, -2.2, 0])
            r1 = Rectangle(width=50 * scale, height=0.32, stroke_width=0).set_fill(MONEY_C, 0.5)
            r1.move_to([BX + 50 * scale / 2, -1.55, 0])
            r2 = Rectangle(width=177 * scale, height=0.32, stroke_width=0).set_fill(MONEY_C, 0.9)
            r2.move_to([BX + 177 * scale / 2, -2.2, 0])
            v1 = mono("$50", SZ, MONEY_C).next_to(r1, RIGHT, buff=0.12)
            v2 = mono("$170–185", SZ, S.BG).move_to(r2).align_to(r2, RIGHT).shift(LEFT * 0.15)
            third = sans("≈ a third", SZ + 2, S.WHITE).move_to([1.5, -1.55, 0])
            self.play(FadeIn(bl1), FadeIn(bl2), GrowFromEdge(r1, LEFT), GrowFromEdge(r2, LEFT), run_time=0.9)
            self.play(FadeIn(v1), FadeIn(v2), FadeIn(third), run_time=0.4)
        m4 = VGroup(card, t50, files, err, bl1, bl2, r1, r2, v1, v2, third)

        # ------------------------------------------------------------ 6 · what the bill looks like
        SERV = ["Amazon Bedrock", "Amazon ECS", "EC2-Other / ELB", "Amazon VPC", "Amazon SageMaker", "Amazon S3",
                "Amazon RDS", "Amazon CloudFront"]
        OURS = {1: "Fargate task", 2: "load balancer", 3: "public IPv4"}
        TX0, TX1 = -6.3, -0.9
        tb_top = 2.45
        RH = 0.46
        hdr_l = sans("by AWS service", SZ, S.GREY).move_to([0, tb_top - RH / 2, 0]).align_to([TX0 + 0.15, 0, 0], LEFT)
        hdr_r = sans("cost", SZ, S.GREY).move_to([TX1 - 0.55, tb_top - RH / 2, 0])
        frame = Rectangle(width=TX1 - TX0, height=RH * (len(SERV) + 2), stroke_color=S.GREY, stroke_width=2)
        frame.move_to([(TX0 + TX1) / 2, tb_top - RH * (len(SERV) + 2) / 2, 0])
        sep = Line([TX0, tb_top - RH, 0], [TX1, tb_top - RH, 0], color=S.GREY, stroke_width=1.5)
        rows, blurs, frost = [], [], []
        for i, nm in enumerate(SERV):
            y = tb_top - RH * (i + 1.5)
            n = sans(nm, SZ, S.WHITE).move_to([0, y, 0]).align_to([TX0 + 0.15, 0, 0], LEFT)
            b = RoundedRectangle(width=1.0, height=0.2, corner_radius=0.08, stroke_width=0) \
                .set_fill(S.GREY, 0.5).move_to([TX1 - 0.65, y, 0])
            rows.append(n)
            blurs.append(b)
        credit_y = tb_top - RH * (len(SERV) + 1.5)
        credits = sans("credits applied", SZ, S.GREY).move_to([0, credit_y, 0]).align_to([TX0 + 0.15, 0, 0], LEFT)
        cline = DashedLine([TX0, credit_y + RH / 2, 0], [TX1, credit_y + RH / 2, 0], color=S.GREY_DARK)
        for i, nm in enumerate(SERV):
            if i not in OURS:
                y = tb_top - RH * (i + 1.5)
                frost.append(Rectangle(width=TX1 - TX0 - 0.06, height=RH - 0.06, stroke_width=0)
                             .set_fill(S.GREY_DARK, 0.75).move_to([(TX0 + TX1) / 2, y, 0]))
        frost = VGroup(*frost)
        prod = sans("frosted: production", SZ, S.GREY).next_to(frame, DOWN, buff=0.1).align_to(frame, RIGHT)
        illus = illustration_label("schematic · no real numbers", SZ).next_to(frame, UP, buff=0.08).align_to(frame, LEFT)
        table = VGroup(frame, sep, hdr_l, hdr_r, *rows, *blurs, credits, cline)
        gold_rows = VGroup(*[Rectangle(width=TX1 - TX0 - 0.06, height=RH - 0.06, stroke_color=MONEY_C,
                                       stroke_width=2.5).set_fill(MONEY_C, 0.15)
                             .move_to([(TX0 + TX1) / 2, tb_top - RH * (i + 1.5), 0]) for i in OURS])
        ours_l = VGroup(*[sans(f"← {lab}", SZ, MONEY_C).move_to([0, tb_top - RH * (i + 1.5), 0])
                          .align_to([TX1 + 0.12, 0, 0], LEFT) for i, lab in OURS.items()])
        one = sans("one service, three lines", SZ + 2, MONEY_C).next_to(ours_l, DOWN, buff=0.2).align_to(ours_l, LEFT)
        which = inferred("which lines: A14", SZ).next_to(one, DOWN, buff=0.15).align_to(one, LEFT)

        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(m4), run_time=0.5)
            q1 = serif("Why only a guess?", 32, S.WHITE).move_to([2.9, 2.3, 0])
            self.play(FadeIn(q1), run_time=0.4)
            vo.wait_until("It's itemised")
            self.play(FadeIn(illus), Create(frame), FadeIn(sep), FadeIn(hdr_l), FadeIn(hdr_r),
                      LaggedStart(*[FadeIn(VGroup(r, b)) for r, b in zip(rows, blurs)], lag_ratio=0.1),
                      FadeIn(credits), FadeIn(cline), run_time=1.4)
            np_ = sans("not by project", SZ + 2, ERR_C).next_to(q1, DOWN, buff=0.2)
            self.play(FadeIn(np_), Circumscribe(hdr_l, color=S.WHITE), run_time=0.7)
            vo.wait_until("Our one service")
            self.play(FadeOut(np_), FadeOut(q1), run_time=0.3)
            for g, l in zip(gold_rows, ours_l):
                self.play(FadeIn(g), FadeIn(l, shift=LEFT * 0.1), run_time=0.45)
            self.play(FadeIn(one), run_time=0.4)
            vo.wait_until("mixed in with")
            self.play(FadeIn(frost), FadeIn(prod), FadeIn(which), run_time=0.7)

            vo.wait_until("The training job")
            # the tag filter sweeps the table
            filt = chip_like("filter: tag project = ac215", GUESS_C)
            filt.move_to([0, -1.2, 0]).align_to([-0.3, 0, 0], LEFT)
            self.play(FadeOut(VGroup(ours_l, one, which)), FadeIn(filt), run_time=0.5)
            sweep = Line([TX0, tb_top - RH, 0], [TX1, tb_top - RH, 0], color=GUESS_C, stroke_width=5)
            self.play(sweep.animate.move_to([(TX0 + TX1) / 2, credit_y + RH / 2, 0]), run_time=1.2, rate_func=linear)
            sm_y = tb_top - RH * (4 + 1.5)
            caught = Rectangle(width=TX1 - TX0 - 0.06, height=RH - 0.06, stroke_color=OK_C, stroke_width=3) \
                .move_to([(TX0 + TX1) / 2, sm_y, 0])
            tj = VGroup(sans("training job:", SZ, S.WHITE), mono("project=ac215", SZ, OK_C)).arrange(RIGHT, buff=0.12)
            tjs = mono("launch.py:316", SZ, S.GREY)
            tjg = VGroup(tj, tjs).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([0, 1.9, 0]).align_to([-0.3, 0, 0], LEFT)
            self.play(FadeOut(sweep), Create(caught), FadeIn(tjg), run_time=0.6)
            vo.wait_until("but the service")
            sv = VGroup(sans("the service:", SZ, S.WHITE), mono("no tag", SZ, ERR_C)).arrange(RIGHT, buff=0.12)
            svs = mono("express-service.json", SZ, S.GREY)
            svg = VGroup(sv, svs).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(tjg, DOWN, buff=0.35) \
                .align_to(tjg, LEFT)
            self.play(FadeIn(svg), *[Wiggle(g, scale_value=1.02) for g in gold_rows], run_time=0.8)
            vo.wait_until("picked out by date")
            dates = inferred("→ separable only by dates (A14)", SZ).next_to(svg, DOWN, buff=0.3).align_to(svg, LEFT)
            self.play(FadeIn(dates), run_time=0.5)
            vo.wait_until("A fix for")
            fix = VGroup(sans("M5 fix:", SZ + 2, OK_C), sans("tag the service", SZ + 2, S.WHITE)).arrange(RIGHT, buff=0.15)
            fixbg = SurroundingRectangle(fix, color=OK_C, buff=0.15, corner_radius=0.1)
            fx = VGroup(fixbg, fix).move_to([0, -2.05, 0]).align_to([-0.3, 0, 0], LEFT)
            self.play(FadeIn(fx, shift=UP * 0.1), run_time=0.5)
        bill = VGroup(table, frost, prod, illus, gold_rows, caught, tjg, svg, dates, fx, filt)

        # ------------------------------------------------------------ 7 · the locked door, the two questions
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(bill), run_time=0.5)
            dr = RoundedRectangle(width=1.6, height=2.0, corner_radius=0.08, stroke_color=S.ORANGE,
                                  stroke_width=3).set_fill(S.GREY_DARKER, 1).move_to([-1.2, 1.0, 0])
            knob = Dot(dr.get_right() + LEFT * 0.25, radius=0.06, color=S.ORANGE)
            lock = padlock(0.42, S.WHITE).move_to(dr.get_center() + DOWN * 0.1)
            dlab = sans("Billing → Cost Explorer", SZ, S.ORANGE).next_to(dr, LEFT, buff=0.3)
            owner = person("the owner", 0.75, SZ).move_to([2.6, 1.0, 0])
            k = key_glyph(0.5).next_to(owner, LEFT, buff=0.2)
            self.play(FadeIn(dr), FadeIn(knob), FadeIn(lock), FadeIn(dlab), run_time=0.6)
            vo.wait_until("Only the account owner")
            self.play(FadeIn(owner), FadeIn(k, shift=LEFT * 0.2), run_time=0.5)
            self.play(k.animate.next_to(lock, RIGHT, buff=0.12), run_time=0.7)
            self.play(lock.animate.shift(UP * 0.15).set_color(OK_C), run_time=0.4)
            vo.wait_until("For any cost table")
            qs = gold_card([sans("TWO QUESTIONS FOR ANY COST TABLE", SZ, MONEY_C),
                            serif("1 · Which size?", 30), serif("2 · What's on the receipt?", 30)], 7.0)
            qs.move_to([0, -1.35, 0])
            self.play(FadeIn(qs, shift=UP * 0.15), run_time=0.6)
            self.play(Indicate(qs.body[1], color=MONEY_C, scale_factor=1.05), run_time=0.6)
            self.play(Indicate(qs.body[2], color=MONEY_C, scale_factor=1.05), run_time=0.6)
        self.wait(1.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)


def chip_like(text, color):
    t = mono(text, SZ, S.WHITE)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.24, corner_radius=0.1, stroke_color=color,
                          stroke_width=2).set_fill(color, 0.15).move_to(t)
    return VGroup(bg, t)
