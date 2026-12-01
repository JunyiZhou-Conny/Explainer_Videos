"""S15 · What still bills tonight (CostMeters: only the piggy bank lit).

1. The CostMeters column dims except (4) the piggy bank; a big piggy bank "rent per GB-month"; calendar cursor 11-30.
2. GOLD rent tags drop coins in: the secret ac215/retrieve-api-key $0.40/month flat (PURPLE "if it still exists, A16");
   three alarms ≈ $0.10 each (PURPLE "if they survived, A11").
3. SageMaker log pages stack and only grow ("never expire") vs the retrieve group's pages shredding after 30 days;
   the versioned S3 bucket: a box with ghost copies behind it (buckets.py:75).
4. Everything else in one GREY "cents or free" bundle; S3 Vectors vs a search cluster's ≈ $175/month minimum
   (season 1, E2); total PURPLE "≈ $1–2 a month".
5. The "not idle" list, all at $0 tonight: service deleted, training jobs ended, endpoints never created, custom
   metrics only bill while something publishes (PURPLE).
"""

from manim import *

from explainer.scene import VoiceScene
from common import (AWS_C, ERR_C, GUESS_C, IDLE_TOTAL, MONEY_C, NARRATION, OK_C, S, chip, coin, coin_slot,
                    inferred, mono, p2_tracker, piggy_bank, price_tag, sans, serif, stopwatch)

SAY = NARRATION["S15"]
SZ = 20


def tracker_at(active):
    trk = p2_tracker(active, size=SZ)
    trk.shift(DOWN * (trk.get_top()[1] - 3.55))
    return trk


def cost_panel(lit=3):
    """The CostMeters column (left edge), as in S11/S12; all but `lit` veiled."""
    names = ["coin slot", "stopwatch", "taxi meter", "piggy bank"]
    icons = [coin_slot(0.62), stopwatch(0.3),
             VGroup(RoundedRectangle(width=1.0, height=0.36, corner_radius=0.05, stroke_color=MONEY_C,
                                     stroke_width=2.5).set_fill(S.GREY_DARKER, 1), mono("$ · ·", SZ, MONEY_C)),
             piggy_bank(0.8)]
    cells = VGroup()
    for n, ic in zip(names, icons):
        fr = RoundedRectangle(width=1.75, height=1.42, corner_radius=0.12, stroke_color=MONEY_C,
                              stroke_width=2.2).set_fill(S.GREY_DARKER, 1)
        t = sans(n, SZ, MONEY_C).next_to(fr.get_top(), DOWN, buff=0.1)
        ic.move_to(fr.get_center() + DOWN * 0.2)
        cells.add(VGroup(fr, t, ic))
    cells.arrange(DOWN, buff=0.1).move_to([-5.65, -0.35, 0])
    veils = [Rectangle(width=c[0].width + 0.06, height=c[0].height + 0.06, stroke_width=0)
             .set_fill(S.BG, 0.72).move_to(c[0]) for c in cells]
    g = VGroup(cells, *[v for i, v in enumerate(veils) if i != lit])
    g.cells, g.veils = cells, veils
    return g


def page(w=0.5, h=0.62, color=S.GREY):
    r = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    lines = VGroup(*[Line(LEFT * w * 0.32, RIGHT * w * 0.32, color=color, stroke_width=1.5) for _ in range(3)]) \
        .arrange(DOWN, buff=h * 0.16).move_to(r)
    return VGroup(r, lines)


def s3_box(w=0.9, h=0.7, color=S.GREEN, opacity=1.0):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.06, stroke_color=color, stroke_width=2.5) \
        .set_fill(S.BG, 1)
    t = sans("S3", SZ, color).move_to(r)
    g = VGroup(r, t)
    g.set_opacity(opacity)
    r.set_fill(S.BG, 1)
    return g


class StillBilling(VoiceScene):
    def construct(self):
        trk = tracker_at("piggy bank")
        panel = cost_panel(3)
        self.add(trk)

        PIG = np.array([-2.55, 0.15, 0])
        pig = piggy_bank(2.5).move_to(PIG)
        pig_lab = VGroup(sans("PIGGY BANK", SZ + 2, MONEY_C), serif("rent per GB-month", 24, S.GREY)) \
            .arrange(DOWN, buff=0.06).next_to(pig, DOWN, buff=0.4)
        slot = pig.slit.get_center()
        tonight = chip("11-30 · tonight", S.WHITE, size=SZ, mono_font=False, fill=0.1).move_to([-2.55, 2.45, 0])

        def drop(tag_mob, n=1, run_time=0.9):
            coins = VGroup(*[coin(0.19).move_to(tag_mob.get_left() + LEFT * 0.2 + DOWN * 0.1 * i) for i in range(n)])
            anims = []
            for i, c in enumerate(coins):
                path = ArcBetweenPoints(c.get_center(), slot + UP * 0.05, angle=0.9)
                anims.append(MoveAlongPath(c, path))
            self.play(FadeIn(coins), run_time=0.2)
            self.play(LaggedStart(*anims, lag_ratio=0.3), run_time=run_time)
            self.play(FadeOut(coins, scale=0.5), Indicate(pig.body, color=MONEY_C, scale_factor=1.05), run_time=0.35)

        # ------------------------------------------------------------ 1 · the fourth instrument
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(panel.cells), run_time=0.6)
            vo.wait_until("the fourth instrument")
            self.play(*[FadeIn(v) for i, v in enumerate(panel.veils) if i != 3],
                      Indicate(panel.cells[3], color=MONEY_C, scale_factor=1.05), run_time=0.8)
            vo.wait_until("the piggy bank")
            self.play(TransformFromCopy(panel.cells[3][2], pig), FadeIn(tonight), run_time=0.9)
            vo.wait_until("That's rent")
            self.play(FadeIn(pig_lab, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("whether anyone")
            nobody = sans("used or not", SZ + 2, S.GREY).next_to(pig, RIGHT, buff=0.35).shift(UP * 0.4)
            self.play(FadeIn(nobody), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(nobody), run_time=0.4)

        # ------------------------------------------------------------ 2 · secret + alarms
        RX = -0.9         # left edge of the right-hand rows
        r1n = VGroup(sans("secret", SZ, S.GREY), mono("ac215/retrieve-api-key", SZ, S.WHITE),
                     sans("· created 11-12", SZ, S.GREY)).arrange(RIGHT, buff=0.15)
        r1n.move_to([0, 2.45, 0]).align_to([RX, 0, 0], LEFT)
        r1 = VGroup(r1n, price_tag("$0.40 / month, flat", size=SZ))
        r1[1].move_to([0, 1.9, 0]).align_to([RX, 0, 0], LEFT)
        r1e = inferred("if it still exists · A16", SZ).next_to(r1[1], DOWN, buff=0.12).align_to(r1[1], LEFT)
        r2 = VGroup(sans("3 CloudWatch alarms", SZ, S.WHITE), price_tag("≈ $0.10 each / month", size=SZ)) \
            .arrange(RIGHT, buff=0.25).move_to([0, 0.85, 0]).align_to([RX, 0, 0], LEFT)
        r2e = inferred("if they survived the teardown · A11", SZ).next_to(r2, DOWN, buff=0.12).align_to(r2, LEFT)

        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(r1, shift=LEFT * 0.3), run_time=0.6)
            vo.wait_until("forty cents")
            drop(r1[1], 1)
            vo.wait_until("whether anyone reads")
            self.play(FadeIn(r1e), run_time=0.5)
            vo.wait_until("The three alarms")
            self.play(FadeIn(r2, shift=LEFT * 0.3), run_time=0.6)
            drop(r2[1], 3)
            vo.wait_until("if they survived")
            self.play(FadeIn(r2e), run_time=0.5)

        # ------------------------------------------------------------ 3 · logs that grow, a bucket that keeps
        LY = -0.85
        sm_lab = VGroup(sans("training job logs", SZ, S.WHITE), sans("no expiry: only grow", SZ, ERR_C)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([0, LY + 0.25, 0]).align_to([RX, 0, 0], LEFT)
        rt_lab = VGroup(sans("retrieve diary", SZ, S.WHITE), sans("shreds after 30 days", SZ, OK_C)) \
            .arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([0, LY + 0.25, 0]).align_to([3.4, 0, 0], LEFT)
        SX = 2.1
        stack_base = -1.3

        b_lab = VGroup(sans("data bucket · versioning on", SZ, S.WHITE), sans("old copies kept", SZ, MONEY_C),
                       mono("buckets.py:75", SZ, S.GREY)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        b_lab.move_to([0, -2.55, 0]).align_to([RX, 0, 0], LEFT)

        with self.voiceover(SAY[2]) as vo:
            self.play(r1.animate.set_opacity(0.55), r1e.animate.set_opacity(0.55), r2.animate.set_opacity(0.55),
                      r2e.animate.set_opacity(0.55), run_time=0.3)
            self.play(FadeIn(sm_lab), run_time=0.4)
            pages = VGroup()
            for i in range(6):
                p = page().move_to([SX + 0.05 * i, stack_base + 0.08 * i, 0])
                pages.add(p)
                self.play(FadeIn(p, shift=DOWN * 0.3), run_time=0.3)
            vo.wait_until("while the retrieve")
            self.play(FadeIn(rt_lab), run_time=0.4)
            RXp = 6.0
            for i in range(3):
                p = page(color=AWS_C).move_to([RXp, -1.55, 0])
                self.play(FadeIn(p, shift=DOWN * 0.3),
                          FadeIn(page().move_to([SX + 0.05 * (6 + i), stack_base + 0.08 * (6 + i), 0]),
                                 shift=DOWN * 0.3), run_time=0.35)
                strips = VGroup(*[Rectangle(width=0.08, height=0.62, stroke_width=0).set_fill(AWS_C, 0.8)
                                  .move_to(p.get_center() + RIGHT * (k - 2) * 0.11) for k in range(5)])
                self.remove(p)
                self.add(strips)
                self.play(*[s.animate.shift(DOWN * (0.5 + 0.1 * k)).set_opacity(0) for k, s in enumerate(strips)],
                          run_time=0.45)
                self.remove(strips)
            vo.wait_until("And the data bucket")
            ghosts = VGroup(*[s3_box(opacity=0.35 - 0.08 * k).move_to([3.6 + 0.22 * (k + 1), -2.55 + 0.16 * (k + 1), 0])
                              for k in range(3)])
            cur = s3_box().move_to([3.6, -2.55, 0])
            self.play(FadeIn(b_lab), FadeIn(cur), run_time=0.5)
            for g in ghosts:
                self.play(FadeIn(g, shift=UR * 0.15), run_time=0.35)
            self.wait(max(0.1, vo.remaining()))
        keep = [trk, panel.cells, pig, pig_lab, tonight, *panel.veils]
        rows = Group(*[m for m in self.mobjects if not any(m is k for k in keep)])

        # ------------------------------------------------------------ 4 · cents or free + the total
        items = ["container images", "vector index", "data snapshots", "dashboard", "IAM roles", "budgets",
                 "cluster", "task defs", "SNS topic"]
        chips = VGroup(*[chip(t, S.GREY, size=SZ, mono_font=False, fill=0.1) for t in items])
        chips.arrange_in_grid(rows=3, cols=3, buff=(0.15, 0.15))
        bundle_bg = RoundedRectangle(width=chips.width + 0.4, height=chips.height + 0.85, corner_radius=0.15,
                                     stroke_color=S.GREY, stroke_width=2)
        bundle_t = sans("CENTS OR FREE", SZ + 2, S.GREY)
        bundle = VGroup(bundle_bg, bundle_t, chips)
        bundle_bg.move_to([2.8, 1.45, 0])
        bundle_t.next_to(bundle_bg.get_top(), DOWN, buff=0.12)
        chips.next_to(bundle_t, DOWN, buff=0.15)
        ecr = mono("ECR ≈ $0.05/month per 547 MB image", SZ, S.GREY).next_to(bundle_bg, DOWN, buff=0.1)

        BY0 = 1.15
        vbar = Rectangle(width=0.06, height=0.32, stroke_width=0).set_fill(MONEY_C, 0.9)
        cbar = Rectangle(width=4.6, height=0.32, stroke_width=0).set_fill(ERR_C, 0.6)
        v_lab = sans("S3 Vectors", SZ, S.WHITE)
        c_lab = sans("search cluster", SZ, S.WHITE)
        for lab, y in ((v_lab, -0.85), (c_lab, -1.45)):
            lab.move_to([0, y, 0]).align_to([BY0 - 0.1, 0, 0], RIGHT)
        vbar.move_to([BY0 + 0.13, -0.85, 0])
        cbar.move_to([BY0 + 0.1 + 2.3, -1.45, 0])
        v_val = mono("cents", SZ, MONEY_C).next_to(vbar, RIGHT, buff=0.15)
        c_val = mono("≈ $175/month min", SZ, S.WHITE).move_to(cbar)
        s1 = chip("season 1, E2", S.GREY, size=SZ, mono_font=False, fill=0.1).next_to(v_val, RIGHT, buff=0.4)
        tot = VGroup(price_tag(IDLE_TOTAL, size=SZ + 10), inferred("a guess · check it", SZ)).arrange(DOWN, buff=0.15)
        tot.move_to([2.6, -2.7, 0])

        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(rows), run_time=0.6)
            self.play(Create(bundle_bg), FadeIn(bundle_t), run_time=0.5)
            anchors = ["the container images", "the vector index", "the data snapshots", "the dashboard", "the roles",
                       "the budgets themselves"]
            order = [0, 1, 2, 3, 4, 5]
            for i, a in zip(order, anchors):
                vo.wait_until(a)
                self.play(FadeIn(chips[i], scale=0.9), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(c, scale=0.9) for c in chips[6:]], lag_ratio=0.2), FadeIn(ecr),
                      run_time=0.7)
            vo.wait_until("The vector index is cheap")
            self.play(Indicate(chips[1], color=MONEY_C), run_time=0.5)
            vo.wait_until("S3 Vectors")
            self.play(FadeIn(v_lab), GrowFromEdge(vbar, LEFT), FadeIn(v_val), FadeIn(s1), run_time=0.6)
            vo.wait_until("not a search cluster")
            self.play(FadeIn(c_lab), GrowFromEdge(cbar, LEFT), run_time=0.9)
            self.play(FadeIn(c_val), run_time=0.3)
            vo.wait_until("All together")
            self.play(FadeIn(tot[0], shift=DOWN * 0.2), run_time=0.5)
            drop(tot[0], 2, run_time=0.8)
            vo.wait_until("That's a guess")
            self.play(FadeIn(tot[1]), run_time=0.4)
        stage4 = VGroup(bundle, ecr, vbar, cbar, v_lab, c_lab, v_val, c_val, s1, tot)

        # ------------------------------------------------------------ 5 · the meters by the hour: all at zero
        hdr = sans("BY THE HOUR · TONIGHT", SZ + 2, MONEY_C).move_to([0, 2.4, 0]).align_to([-0.2, 0, 0], LEFT)

        def zero_row(what, status, color, y):
            disp = RoundedRectangle(width=1.35, height=0.55, corner_radius=0.08, stroke_color=MONEY_C,
                                    stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
            val = mono("$0.00", SZ + 2, MONEY_C).move_to(disp)
            w = sans(what, SZ + 2, S.WHITE)
            st = sans(status, SZ, color)
            row = VGroup(VGroup(disp, val), VGroup(w, st).arrange(DOWN, buff=0.06, aligned_edge=LEFT)) \
                .arrange(RIGHT, buff=0.3)
            row.move_to([0, y, 0]).align_to([-0.2, 0, 0], LEFT)
            row.val = val
            return row

        rows5 = [zero_row("ECS service", "deleted 11-26", ERR_C, 1.6),
                 zero_row("SageMaker training jobs", "ended", S.GREY, 0.75),
                 zero_row("model endpoints", "never created", S.GREY, -0.1)]
        cm = zero_row("custom metrics", "only while something publishes", S.GREY, -0.95)
        cm_note = inferred("nothing publishes now", SZ).next_to(cm, DOWN, buff=0.2).align_to(cm[1], LEFT)

        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(stage4), run_time=0.6)
            self.play(FadeOut(panel.veils[1]), FadeOut(panel.veils[2]), FadeIn(hdr), run_time=0.6)
            for r, a in zip(rows5, ["The service is deleted", "The training jobs", "No model endpoint"]):
                vo.wait_until(a)
                self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.5)
                self.play(Indicate(r.val, color=S.WHITE), run_time=0.4)
            vo.wait_until("And custom metrics")
            self.play(FadeIn(cm, shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("which nothing does")
            self.play(FadeIn(cm_note), Indicate(cm.val, color=S.WHITE), run_time=0.6)
            self.play(Indicate(pig, color=MONEY_C, scale_factor=1.05), run_time=0.7)
            self.wait(max(0.1, vo.remaining()))
        self.wait(1.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
