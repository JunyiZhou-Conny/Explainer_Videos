"""S14 · The atlas III: compute, operations, and the shelf we never used (AtlasComputeOps).

The V-S ServiceAtlas grid comes back with people, data and models filled (S12, S13). A detail panel over the left
three columns carries each beat; cards land in the compute and operations columns.
0. Compute: a SageMaker training job rents a GPU by the second (stopwatch runs, stops; graded run 319 billable s,
   about $0.07, docs/milestone3/training-run.md:13-19); Pipelines `ac215-reranker-pipeline` is a free definition.
1. The M3 deployment: ECS Express `ac215-retrieve` + Fargate 4 vCPU / 8 GB + load balancer + public IPv4, a taxi
   meter ticking to about $5.6-6.1/day (deploy/retrieve/README.md:57-73), then the RED "deleted 11-26" stamp
   (docs/milestone4/design.md:245-249). VPC + security groups and Auto Scaling pinned 1-1: free.
2. Operations: logs, 3 alarms (INFERRED still there), dashboard, SNS, the secret ($0.40/month,
   deploy/retrieve/README.md:414), budgets $30 / $40 (TEAM_SETUP.md:29, :653-655). The budget = a smoke alarm: spend
   crosses the line, an e-mail flies to Nadir, spend keeps rising.
3. The grey shelf fills: nine never-used services; MEASURED 0 files for kubernetes / kubectl / create-schedule.
4. Whole atlas, every meter pulses softly; P5 ponder.
5. Answer: only shelf rent keeps pulsing (+ the alarms with a PURPLE "?"); coin, stopwatch and taxi go still.
   "about $1-2/month, INFERRED, E10 does the bill".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, DOORS, ERR_C, GUESS_C, MONEY_C, NADIR_C, NARRATION, OK_C, QUESTION_C, ROUTE_C,
                    STORE_C, chip, envelope, evidence_tag, inferred, meter, mono, pause_and_ponder, sans, serif,
                    stamp)

SAY = NARRATION["S14"]

XS = [-5.2, -2.6, 0.0, 2.6, 5.2]
COL_W = 2.52
COL_TOP, COL_BOT = 2.95, -1.55
SLOTS = [2.45 - 0.88 * i for i in range(5)]
PANEL_C = (-2.6, 0.7)
PANEL_W, PANEL_H = 7.7, 4.5
EVAL_C = S.PURPLE


def strip_text(m):
    for sub in list(m.submobjects):
        if isinstance(sub, Text):
            m.remove(sub)
        else:
            strip_text(sub)
    return m


def icon(kind: str, size: float = 0.32) -> VGroup:
    m = strip_text(meter(kind, size))
    if kind == "taxi":
        sign = Polygon([-size * 0.25, 0, 0], [size * 0.25, 0, 0], [size * 0.15, size * 0.18, 0],
                       [-size * 0.15, size * 0.18, 0], stroke_color=MONEY_C, stroke_width=2).set_fill(MONEY_C, 0.5)
        sign.next_to(m, UP, buff=0.0)
        m.add(sign)
    return m


def grid_card(name: str, second: str | None, status: str = "billing", meter_kind: str | None = None,
              col: int = 0, slot: int = 0, second_color: str = S.GREY) -> VGroup:
    """Compact atlas card (S12 look). status: billing · free · unused (dotted) · eval · deleted (dashed, RED line)."""
    w, h = COL_W - 0.1, 0.76
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=AWS_C, stroke_width=2.5)
    frame.set_fill(AWS_C, 0.22 if status == "billing" else 0.03)
    if status == "deleted":
        second_color = ERR_C
    rows = [sans(name, 20, S.WHITE)]
    if second:
        rows.append(sans(second, 20, second_color))
    inner = VGroup(*rows).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
    if inner.width > w - 0.25:
        inner.scale_to_fit_width(w - 0.25)
    inner.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.1)
    g = VGroup(frame, inner)
    if status in ("unused", "deleted"):
        frame.set_stroke(opacity=0)
        g.add(DashedVMobject(frame.copy().set_fill(opacity=0).set_stroke(ERR_C if status == "deleted" else AWS_C,
                                                                         2.5, opacity=1), num_dashes=30))
    if status == "eval":
        frame.set_stroke(EVAL_C)
    g.meter = None
    g.kind = meter_kind
    if meter_kind:
        m = icon(meter_kind, 0.26).move_to(frame.get_corner(DR) + LEFT * 0.3 + UP * 0.2)
        g.add(m)
        g.meter = m
    g.frame = frame
    g.move_to([XS[col], SLOTS[slot], 0])
    return g


def panel_bg() -> RoundedRectangle:
    return RoundedRectangle(width=PANEL_W, height=PANEL_H, corner_radius=0.16, stroke_color=AWS_C,
                            stroke_width=2).set_fill(S.BG, 1.0).move_to([*PANEL_C, 0])


def place_in_panel(content, bg):
    content.next_to(bg.get_corner(UL), DR, buff=0.3)
    return content


def item(name: str, note: str | None = None, color: str = AWS_C, note_color: str = S.GREY) -> VGroup:
    """One panel row: mono name, then a serif note."""
    rows = [mono(name, 20, color)]
    if note:
        rows.append(serif(note, 22, note_color))
    return VGroup(*rows).arrange(RIGHT, buff=0.25)


class AtlasComputeOps(VoiceScene):
    def construct(self):
        # the atlas as S12 and S13 left it
        heads = VGroup(*[chip(d, S.GREY_DARK, size=20, fill=0.06).move_to([x, 3.3, 0]) for d, x in zip(DOORS, XS)])
        cols = VGroup(*[RoundedRectangle(width=COL_W, height=COL_TOP - COL_BOT, corner_radius=0.14,
                                         stroke_color=S.GREY_DARK, stroke_width=2)
                        .move_to([x, (COL_TOP + COL_BOT) / 2, 0]) for x in XS])
        shelf = RoundedRectangle(width=12.85, height=0.5, corner_radius=0.12, stroke_color=S.GREY,
                                 stroke_width=2).set_fill(S.GREY, 0.08).move_to([0, -1.97, 0])
        shelf_l = sans("never used", 20, S.GREY).move_to(shelf).align_to(shelf, LEFT).shift(RIGHT * 0.25)
        legend_items = [VGroup(icon(k, 0.38), serif(t, 20, MONEY_C)).arrange(RIGHT, buff=0.15)
                        for k, t in [("coin", "coin slot: per call"), ("stopwatch", "stopwatch: per second running"),
                                     ("taxi", "taxi meter: per hour it exists"),
                                     ("shelf", "shelf rent: per GB-month")]]
        legend = VGroup(VGroup(*legend_items[:2]).arrange(RIGHT, buff=0.6),
                        VGroup(*legend_items[2:]).arrange(RIGHT, buff=0.6)).arrange(DOWN, buff=0.14)
        legend.move_to([0, -2.95, 0])
        old = VGroup(
            grid_card("Identity Center", "M1", "free", None, 0, 0), grid_card("IAM", "M1", "free", None, 0, 1),
            grid_card("STS", "M1", "free", None, 0, 2), grid_card("Access Analyzer", "M3", "free", None, 0, 3),
            grid_card("S3 · KB bucket", "M2", "billing", "shelf", 1, 0),
            grid_card("S3 · ML bucket", "M3", "billing", "shelf", 1, 1),
            grid_card("S3 Vectors", "M2", "billing", "shelf", 1, 2),
            grid_card("Knowledge Base", "M2", "billing", "coin", 1, 3),
            grid_card("ECR", "M3", "billing", "shelf", 1, 4),
            grid_card("Nova 2.5 Sonic", "M2 · 10-20", "billing", "coin", 2, 0),
            grid_card("Titan Embed V2", "M2 · 10-03", "billing", "coin", 2, 1),
            grid_card("4 models", "eval only", "eval", "coin", 2, 2, second_color=EVAL_C),
            grid_card("6 models", "allowed only", "unused", None, 2, 3))
        cards = list(old)          # every card, for the meter beats
        bg = panel_bg()

        def light(i):
            return heads[i].bg.animate.set_stroke(ROUTE_C).set_fill(ROUTE_C, 0.35)

        def unlight(i):
            return heads[i].bg.animate.set_stroke(S.GREY_DARK).set_fill(S.GREY_DARK, 0.06)

        # 0 ---------------------------------------------------------------- compute: the stopwatch
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(heads), FadeIn(cols), FadeIn(shelf), FadeIn(shelf_l), FadeIn(legend),
                      LaggedStart(*[FadeIn(c) for c in old], lag_ratio=0.04), run_time=1.2)
            self.play(light(3), FadeIn(bg), run_time=0.5)
            ttl = sans("COMPUTE · where money moves fastest", 22, AWS_C)
            place_in_panel(ttl, bg)
            self.play(FadeIn(ttl), run_time=0.4)
            vo.wait_until("A SageMaker training job")
            job = VGroup(mono("SageMaker training job", 20, AWS_C))
            gpu = VGroup(RoundedRectangle(width=1.2, height=0.75, corner_radius=0.08, stroke_color=S.WHITE,
                                          stroke_width=2.5).set_fill(S.WHITE, 0.08), sans("GPU", 28, S.WHITE))
            gpu[1].move_to(gpu[0])
            aws_pool = VGroup(RoundedRectangle(width=1.6, height=1.1, corner_radius=0.1, stroke_color=AWS_C,
                                               stroke_width=2), sans("AWS", 20, AWS_C))
            aws_pool[1].next_to(aws_pool[0].get_top(), DOWN, buff=0.08)
            ours = VGroup(RoundedRectangle(width=1.6, height=1.1, corner_radius=0.1, stroke_color=S.BLUE,
                                           stroke_width=2), sans("our job", 20, S.BLUE))
            ours[1].next_to(ours[0].get_top(), DOWN, buff=0.08)
            sw = icon("stopwatch", 1.1)
            row = VGroup(aws_pool, ours, sw).arrange(RIGHT, buff=0.7)
            blk = VGroup(job, row).arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(ttl, DOWN, buff=0.3)
            blk.align_to(ttl, LEFT)
            gpu.scale(0.8).move_to(aws_pool[0].get_center() + DOWN * 0.12)
            self.play(FadeIn(job), FadeIn(aws_pool), FadeIn(ours), FadeIn(sw), FadeIn(gpu), run_time=0.6)
            vo.wait_until("rents a GPU by the second")
            secs = sans("0 s", 22, MONEY_C).next_to(sw, RIGHT, buff=0.25)
            self.play(gpu.animate.move_to(ours[0].get_center() + DOWN * 0.12), FadeIn(secs), run_time=0.6)
            hand = sw[0].hand
            ctr = sw[0][0].get_center()
            for t in ("120 s", "240 s", "319 s"):
                new = sans(t, 22, MONEY_C).move_to(secs).align_to(secs, LEFT)
                self.play(Rotate(hand, -TAU * 0.8, about_point=ctr), Transform(secs, new), run_time=0.5,
                          rate_func=linear)
            vo.wait_until("and hands it back")
            self.play(gpu.animate.move_to(aws_pool[0].get_center() + DOWN * 0.12), run_time=0.6)
            vo.wait_until("and the graded run cost")
            cost = VGroup(serif("graded run: 319 billable seconds  ≈  $0.07", 22, MONEY_C),
                          evidence_tag("notes", "training-run.md:13-19")).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            cost.next_to(blk, DOWN, buff=0.25).align_to(ttl, LEFT)
            c0 = grid_card("Training jobs", "M3 · 11-04", "billing", "stopwatch", 3, 0)
            self.play(FadeIn(cost, shift=UP * 0.1), FadeIn(c0, shift=RIGHT * 0.3), run_time=0.6)
            vo.wait_until("The pipeline that strings")
            steps = VGroup(*[chip(s, AWS_C, size=20, mono_font=False, fill=0.03) for s in ("step", "step", "step")])
            steps.arrange(RIGHT, buff=0.45)
            sarr = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.05, color=S.GREY, stroke_width=3)
                            for a, b in zip(steps, steps[1:])])
            pname = mono("ac215-reranker-pipeline", 20, AWS_C)
            free = serif("only a definition: free", 22, OK_C)
            pipe = VGroup(pname, VGroup(steps, sarr), free).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            target = cost.copy().next_to(ttl, DOWN, buff=0.3).align_to(ttl, LEFT)
            pipe.next_to(target, DOWN, buff=0.45).align_to(ttl, LEFT)
            c1 = grid_card("Pipelines", "M3 · 11-11", "free", None, 3, 1)
            self.play(FadeOut(VGroup(job, aws_pool, ours, sw, gpu, secs)), Transform(cost, target), run_time=0.5)
            self.play(FadeIn(pname), LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.3), Create(sarr),
                      run_time=0.8)
            vo.wait_until("and that is free")
            self.play(FadeIn(free), FadeIn(c1, shift=RIGHT * 0.3), run_time=0.5)
            cards += [c0, c1]
            self.wait(max(0.1, vo.remaining() - 0.5))
            stage = VGroup(ttl, job, aws_pool, ours, sw, gpu, secs, cost, pipe)
            self.play(FadeOut(stage), run_time=0.4)

        # 1 ---------------------------------------------------------------- the M3 deployment: a taxi meter
        with self.voiceover(SAY[1]) as vo:
            ttl = sans("THE MILESTONE 3 DEPLOYMENT · by the hour", 22, AWS_C)
            place_in_panel(ttl, bg)
            self.play(FadeIn(ttl), run_time=0.4)
            def cell(n, note):
                return VGroup(mono(n, 20, AWS_C), serif(note, 20, S.GREY)).arrange(DOWN, buff=0.08,
                                                                                   aligned_edge=LEFT)
            parts = VGroup(
                cell("ac215-retrieve", "ECS Express service\non cluster default"),
                cell("Fargate task", "4 vCPU / 8 GB: a rented\ncomputer, one container (E8)"),
                cell("load balancer", "the receptionist (E9)"),
                cell("public IPv4", "a public address"),
            ).arrange_in_grid(rows=2, cols=2, buff=(0.5, 0.25), cell_alignment=UL)
            parts.next_to(ttl, DOWN, buff=0.3).align_to(ttl, LEFT)
            vo.wait_until("It rented a computer")
            self.play(FadeIn(parts[0]), FadeIn(parts[1]), run_time=0.5)
            vo.wait_until("a receptionist called")
            self.play(FadeIn(parts[2]), run_time=0.4)
            vo.wait_until("and a public address")
            self.play(FadeIn(parts[3]), run_time=0.4)
            vo.wait_until("all by the hour")
            taxi = icon("taxi", 1.0)
            fare = sans("$0.00 / day", 24, MONEY_C)
            meter_row = VGroup(taxi, fare).arrange(RIGHT, buff=0.3).next_to(parts, DOWN, buff=0.35)
            meter_row.align_to(ttl, LEFT)
            self.play(FadeIn(meter_row), run_time=0.4)
            for t in ("$1.50 / day", "$3.00 / day", "$4.50 / day", "≈ $5.6–6.1 / day"):
                new = sans(t, 24, MONEY_C).move_to(fare).align_to(fare, LEFT)
                self.play(Transform(fare, new), Indicate(taxi, color=MONEY_C, scale_factor=1.1), run_time=0.45)
            c2 = grid_card("ECS + Fargate", "M3 · taxi", "billing", "taxi", 3, 2)
            c3 = grid_card("LB + IPv4", "M3 · taxi", "billing", "taxi", 3, 3)
            self.play(FadeIn(c2, shift=RIGHT * 0.3), FadeIn(c3, shift=RIGHT * 0.3), run_time=0.5)
            vo.wait_until("So it was switched off")
            st = stamp("deleted 11-26", ERR_C, size=30, angle=0.12).move_to(parts.get_center())
            d2 = grid_card("ECS + Fargate", "deleted 11-26", "deleted", "taxi", 3, 2)
            d3 = grid_card("LB + IPv4", "deleted 11-26", "deleted", "taxi", 3, 3)
            self.play(FadeIn(st, scale=1.5), parts.animate.set_opacity(0.35), taxi.animate.set_opacity(0.35),
                      FadeOut(c2), FadeOut(c3), FadeIn(d2), FadeIn(d3), run_time=0.7)
            c2, c3 = d2, d3
            stopped = sans("meter stopped", 22, ERR_C).move_to(fare).align_to(fare, LEFT)
            self.play(Transform(fare, stopped), run_time=0.4)
            src = evidence_tag("notes", "deploy/retrieve/README.md:57-73")
            src.next_to(meter_row, DOWN, buff=0.2).align_to(ttl, LEFT)
            self.play(FadeIn(src), run_time=0.3)
            vo.wait_until("The private street")
            self.play(FadeOut(VGroup(parts, st, meter_row, src)), run_time=0.4)
            frees = VGroup(item("default VPC + security groups"),
                           serif("the building's private street and its door lists (E9)", 22, S.GREY),
                           item("Application Auto Scaling", "pinned at 1–1"),
                           serif("used, and free", 24, OK_C)).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            frees.next_to(ttl, DOWN, buff=0.35).align_to(ttl, LEFT)
            c4 = grid_card("VPC · scaling", "M3 · free", "free", None, 3, 4)
            self.play(FadeIn(frees), FadeIn(c4, shift=RIGHT * 0.3), run_time=0.6)
            cards += [c2, c3, c4]
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(ttl, frees)), unlight(3), run_time=0.4)

        # 2 ---------------------------------------------------------------- operations; the budget smoke alarm
        with self.voiceover(SAY[2]) as vo:
            self.play(light(4), run_time=0.3)
            ttl = sans("OPERATIONS · diary, alarms and locks", 22, AWS_C)
            place_in_panel(ttl, bg)
            self.play(FadeIn(ttl), run_time=0.4)
            alarms_note = VGroup(item("3 alarms · ac215-retrieve-*"), inferred())
            alarms_note.arrange(RIGHT, buff=0.25)
            rows = VGroup(
                item("CloudWatch Logs", "a folder of printed lines (E10)"),
                alarms_note,
                item("dashboard AC215-CareOneX", "first 3 free"),
                item("SNS ac215-alerts", "the alert topic"),
                item("ac215/retrieve-api-key", "≈ $0.40 / month", note_color=MONEY_C),
                item("budgets", "Bedrock $30 · SageMaker $40", note_color=MONEY_C),
            ).arrange(DOWN, buff=0.17, aligned_edge=LEFT).next_to(ttl, DOWN, buff=0.3).align_to(ttl, LEFT)
            for r in rows:
                if r.width > PANEL_W - 0.6:
                    r.scale_to_fit_width(PANEL_W - 0.6)
            ops = [grid_card("Logs", "M3", "billing", "shelf", 4, 0),
                   grid_card("3 alarms", "M3 · ?", "billing", "shelf", 4, 1, second_color=GUESS_C),
                   grid_card("Dashboard · SNS", "M3 · free", "free", None, 4, 2),
                   grid_card("Secret", "$0.40 / month", "billing", "shelf", 4, 3),
                   grid_card("Budgets", "$30 · $40", "free", None, 4, 4)]
            anchors = ["logs", "three alarms", "a dashboard", "an alert topic", "the secret that holds",
                       "and two budgets"]
            card_for = {0: 0, 1: 1, 2: 2, 4: 3, 5: 4}
            for k, an in enumerate(anchors):
                vo.wait_until(an)
                anims = [FadeIn(rows[k], shift=RIGHT * 0.1)]
                if k in card_for:
                    anims.append(FadeIn(ops[card_for[k]], shift=RIGHT * 0.3))
                self.play(*anims, run_time=0.4)
            cards += ops
            vo.wait_until("A budget is a smoke alarm")
            self.play(FadeOut(rows), run_time=0.4)
            # spend bar rising past the $30 line; the alarm mails Nadir; the bar keeps rising
            base_y = -1.1
            axis = Line([-5.9, base_y, 0], [-3.9, base_y, 0], color=S.GREY, stroke_width=2)
            bar = Rectangle(width=0.8, height=0.05, stroke_width=0).set_fill(MONEY_C, 0.85)
            bar.move_to([-4.9, base_y + 0.025, 0])
            lim_y = base_y + 2.2
            lim = DashedLine([-5.9, lim_y, 0], [-3.9, lim_y, 0], color=ERR_C, stroke_width=2.5)
            lim_l = sans("$30", 22, ERR_C).next_to(lim, LEFT, buff=0.1)
            spend = sans("Bedrock spend", 20, S.GREY).next_to(axis, DOWN, buff=0.1)
            alarm = VGroup(Circle(radius=0.4, stroke_color=S.WHITE, stroke_width=2.5).set_fill(S.WHITE, 0.06),
                           Dot(radius=0.08, color=ERR_C))
            alarm.move_to([-2.4, lim_y - 0.3, 0])
            alarm_l = sans("smoke alarm", 20, S.WHITE).next_to(alarm, DOWN, buff=0.12)
            nadir = chip("Nadir · the owner", NADIR_C, size=20, mono_font=False, fill=0.15).move_to([-0.1, lim_y - 0.3,
                                                                                                    0])
            self.play(Create(axis), FadeIn(bar), Create(lim), FadeIn(lim_l), FadeIn(spend), FadeIn(alarm),
                      FadeIn(alarm_l), FadeIn(nadir), run_time=0.6)
            self.play(bar.animate.stretch_to_fit_height(2.4, about_edge=DOWN), run_time=1.2, rate_func=linear)
            mail = envelope(0.45).move_to(alarm)
            self.play(Flash(alarm, color=ERR_C), FadeIn(mail), run_time=0.4)
            vo.wait_until("It e-mails Nadir")
            self.play(mail.animate.next_to(nadir, LEFT, buff=0.1), run_time=0.6)
            vo.wait_until("and it stops nothing")
            self.play(bar.animate.stretch_to_fit_height(3.3, about_edge=DOWN), run_time=1.0, rate_func=linear)
            nothing = serif("it alerts; it stops nothing", 24, ERR_C).move_to([-1.2, base_y + 0.5, 0])
            bsrc = evidence_tag("notes", "TEAM_SETUP.md:653-655").next_to(nothing, DOWN, buff=0.15)
            self.play(FadeIn(nothing), FadeIn(bsrc), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(ttl, axis, bar, lim, lim_l, spend, alarm, alarm_l, nadir, mail, nothing, bsrc)),
                      unlight(4), run_time=0.5)

        # 3 ---------------------------------------------------------------- the grey shelf
        with self.voiceover(SAY[3]) as vo:
            big = RoundedRectangle(width=12.85, height=1.75, corner_radius=0.12, stroke_color=S.GREY,
                                   stroke_width=2).set_fill(S.GREY, 0.08).move_to([0, -2.58, 0])
            big_l = sans("never used", 20, S.GREY).next_to(big.get_corner(UL), DR, buff=(0.12))
            self.play(FadeOut(legend), Transform(shelf, big), Transform(shelf_l, big_l), run_time=0.6)
            ttl = sans("THE GREY SHELF · expected, never used", 22, S.GREY)
            place_in_panel(ttl, bg)
            self.play(FadeIn(ttl), run_time=0.3)
            names = ["EKS / Kubernetes", "Lambda", "App Runner", "CloudFormation", "Step Functions",
                     "Model Registry", "SageMaker endpoints / Studio / MLflow", "X-Ray", "Cost Explorer"]
            gchips = [chip(n, S.GREY, size=20, mono_font=False, fill=0.06) for n in names]
            r1 = VGroup(*gchips[:5]).arrange(RIGHT, buff=0.18)
            r2 = VGroup(*gchips[5:]).arrange(RIGHT, buff=0.18)
            VGroup(r1, r2).arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([0.45, -2.72, 0])
            notes = {0: "Kubernetes: ECS played this part, M3 only (E8)",
                     2: "App Runner: closed to new customers",
                     3: "CloudFormation: production's tool, not ours",
                     5: "Model Registry: an S3 approved/ folder instead",
                     8: "Cost Explorer: the itemised bill, owner only"}
            note_rows = VGroup()
            plan = [("There is no Kubernetes", [0]), ("No Lambda", [1]), ("no App Runner", [2]),
                    ("no Step Functions", [4]), ("CloudFormation is how", [3]), ("There is no model registry", [5]),
                    ("no SageMaker endpoint", [6, 7]), ("And Cost Explorer", [8])]
            for an, idx in plan:
                vo.wait_until(an)
                anims = [FadeIn(gchips[i], shift=DOWN * 0.15) for i in idx]
                for i in idx:
                    if i in notes:
                        t = serif(notes[i], 22, S.WHITE)
                        if note_rows:
                            t.next_to(note_rows, DOWN, buff=0.16).align_to(ttl, LEFT)
                        else:
                            t.next_to(ttl, DOWN, buff=0.3).align_to(ttl, LEFT)
                        note_rows.add(t)
                        anims.append(FadeIn(t, shift=RIGHT * 0.1))
                self.play(*anims, run_time=0.4)
                if an == "There is no Kubernetes":
                    meas = VGroup(evidence_tag("measured"),
                                  serif("kubernetes · kubectl · create-schedule: 0 files", 20, S.GREY))
                    meas.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
                    meas.next_to(bg.get_corner(DL), UR, buff=0.25)
                    self.play(FadeIn(meas), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(ttl, note_rows, meas)), run_time=0.4)

        # 4 ---------------------------------------------------------------- the whole atlas; P5
        metered = [c for c in cards if c.meter is not None]
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(bg), run_time=0.8)
            vo.wait_until("Which meters are still running")
            self.play(LaggedStart(*[Indicate(c.meter, color=MONEY_C, scale_factor=1.25) for c in metered],
                                  lag_ratio=0.08), run_time=2.0)
            self.wait(max(0.1, vo.remaining() - 0.2))
        pc = pause_and_ponder(self, "Which meters are still running,\nwith nobody using anything?", seconds=8)
        self.play(FadeOut(pc), run_time=0.5)

        # 5 ---------------------------------------------------------------- answer: only shelf rent
        with self.voiceover(SAY[5]) as vo:
            rent = [c for c in metered if c.kind == "shelf"]
            still = [c for c in metered if c.kind != "shelf"]
            alarm_card = ops[1]
            q = sans("?", 28, GUESS_C).move_to(alarm_card.frame.get_corner(UR) + LEFT * 0.2 + DOWN * 0.22)
            self.play(LaggedStart(*[Indicate(c.meter, color=MONEY_C, scale_factor=1.35) for c in rent],
                                  lag_ratio=0.1), FadeIn(q), run_time=1.6)
            vo.wait_until("No coin drops")
            self.play(*[c.meter.animate.set_stroke(S.GREY_DARK).set_fill(S.GREY_DARK) for c in still],
                      *[c.frame.animate.set_fill(opacity=0.03) for c in still], run_time=0.8)
            vo.wait_until("and the taxi meter stopped")
            self.play(Indicate(VGroup(c2, c3), color=ERR_C, scale_factor=1.05), run_time=0.7)
            self.play(LaggedStart(*[Indicate(c.meter, color=MONEY_C, scale_factor=1.35) for c in rent],
                                  lag_ratio=0.1), run_time=1.2)
            vo.wait_until("Our estimate is one or two")
            est = VGroup(serif("≈ $1–2 / month", 32, MONEY_C), inferred(), sans("E10 does the bill", 22, S.GREY))
            est.arrange(RIGHT, buff=0.35)
            ebg = RoundedRectangle(width=12.85, height=1.75, corner_radius=0.12,
                                   stroke_color=MONEY_C, stroke_width=2.5).set_fill(S.BG, 1.0)
            ebg.move_to([0, -2.58, 0])
            est.move_to(ebg)
            self.play(FadeIn(ebg), FadeIn(est, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
