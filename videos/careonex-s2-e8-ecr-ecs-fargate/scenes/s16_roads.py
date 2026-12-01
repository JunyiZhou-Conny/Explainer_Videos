"""S16 · Roads not taken: App Runner, Cloud Run, IaC.

1. Season 1 E1 S06's card for ~2 s: "SOW: GCP (Cloud Run, Vertex AI) · built: AWS". Then L14's 2×2 (what you hand
   over: code / a container × who runs the machine: you / the platform). Cloud Run (GREY dashed, the road not taken)
   and ECS Express (ORANGE) drop into the same cell (container × platform).
2. App Runner lands there too and gets the RED stamp "closed to new customers" (TEAM NOTES
   docs/milestone3/iam/m3-request/README.md:18-20); an arrow points to ECS Express. Mechanism: a crate goes in, an
   HTTPS sign comes out. Difference: with no traffic, Cloud Run's task count falls to 0, ECS Express stays at 1.
3. The calendar 11-11 → 11-26: the idle days shaded; the ECS meter fills along the bar to ≈ $79–92 while Cloud Run's
   idle line stays ≈ $0 (PURPLE INFERRED; E10 owns the total). Strip: our badge `ecs:*` on default / ac215-*, no eks:.
4. A GREY dashed card: L20's Pulumi, infrastructure as code, the road not taken; we have one JSON file + the AWS CLI.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, ERR_C, GUESS_C, LAYER_C, MONEY_C, NARRATION, OK_C, PORT_C, chip, coin,
                    course_tag, crate, evidence_tag, inferred, mark_bad, mark_ok, mono, road_label, sans, serif,
                    stamp, street_sign)

SAY = NARRATION["S16"]


def dashed_card(lines, color=S.GREY, size=24, width=None, pad=0.3):
    """Text lines (serif) inside a dashed rounded rectangle."""
    rows = VGroup(*[serif(t, size, c) for t, c in lines]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    w = width or rows.width + 2 * pad
    r = RoundedRectangle(width=w, height=rows.height + 2 * pad, corner_radius=0.14)
    box = DashedVMobject(r, num_dashes=70).set_stroke(color, 2.5)
    rows.move_to(r)
    g = VGroup(box, rows)
    g.box, g.rows = box, rows
    return g


def svc_chip(name, color, dashed=False, size=22):
    t = mono(name, size, S.WHITE)
    r = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.1, stroke_color=color,
                         stroke_width=2.5).set_fill(color, 0.15)
    r.move_to(t)
    frame = DashedVMobject(r, num_dashes=40).set_stroke(color, 2.5) if dashed else r
    return VGroup(frame, t)


class RoadsNotTaken(VoiceScene):
    def construct(self):
        top = road_label("the road not taken").to_edge(UP, buff=0.4)

        # 1 ---------------------------------------------------------------- the SOW, then L14's 2×2
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(top), run_time=0.5)
            sow = VGroup(serif("SOW:", 30, S.GREY), mono("GCP (Cloud Run, Vertex AI)", 28, S.WHITE))
            sow.arrange(RIGHT, buff=0.2)
            built = VGroup(serif("built:", 30, S.GREY), mono("AWS", 30, AWS_C)).arrange(RIGHT, buff=0.2)
            card_rows = VGroup(sow, built).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            card = VGroup(RoundedRectangle(width=card_rows.width + 0.8, height=card_rows.height + 0.7,
                                           corner_radius=0.15, stroke_color=S.GREY, stroke_width=2
                                           ).set_fill(S.BG, 0.9), card_rows)
            card_rows.move_to(card[0])
            card.move_to([0, 0.4, 0])
            s1 = chip("Season 1 · E1", S.GREY, size=20, mono_font=False, fill=0.05).next_to(card, UP, buff=0.2)
            s1.align_to(card, LEFT)
            built.set_opacity(0)
            self.play(FadeIn(card, shift=UP * 0.2), FadeIn(s1), run_time=0.7)
            vo.wait_until("What we built is on AWS")
            self.play(built.animate.set_opacity(1), run_time=0.5)
            self.play(Indicate(built[1], color=AWS_C, scale_factor=1.3), run_time=0.6)

            vo.wait_until("Lecture fourteen sorted")
            self.play(FadeOut(card), FadeOut(s1), run_time=0.5)
            # the 2×2: columns = what you hand over, rows = who runs the machine
            widths, ch = {"code": 3.2, "container": 4.0}, 1.5
            centres, oy = {"code": -2.0, "container": 1.6}, 0.45     # grid spans x -3.6 … 3.6
            cells = {}
            for col in ("code", "container"):
                for j, row in enumerate(("you", "platform")):
                    r = Rectangle(width=widths[col], height=ch, stroke_color=S.GREY, stroke_width=2)
                    r.move_to([centres[col], oy - (j - 0.5) * ch, 0])
                    cells[(col, row)] = r
            grid = VGroup(*cells.values())
            examples = {("code", "you"): "you run a VM,\ncopy the code",
                        ("container", "you"): "you run a VM,\nrun the container",
                        ("code", "platform"): "the platform\nruns your code",
                        ("container", "platform"): ""}
            ex = VGroup(*[serif(t, 20, S.GREY).move_to(cells[k]) for k, t in examples.items() if t])
            colh = VGroup(serif("a file of code", 22, S.WHITE).next_to(cells[("code", "you")], UP, buff=0.12),
                          serif("a container", 22, S.WHITE).next_to(cells[("container", "you")], UP, buff=0.12))
            colt = sans("WHAT YOU HAND OVER", 20, S.GREY).next_to(colh, UP, buff=0.12)
            rowh = VGroup(serif("you", 22, S.WHITE).next_to(cells[("code", "you")], LEFT, buff=0.2),
                          serif("the platform", 22, S.WHITE).next_to(cells[("code", "platform")], LEFT, buff=0.2))
            rowt = sans("WHO RUNS THE MACHINE", 20, S.GREY).rotate(PI / 2).next_to(rowh, LEFT, buff=0.2)
            tbl = VGroup(grid, ex, colh, colt, rowh, rowt)
            ctag = course_tag("AC215 L14 · 01:17", size=20)
            ctag.to_corner(UR, buff=0.52)
            self.play(Create(grid), run_time=0.8)
            self.play(FadeIn(colh), FadeIn(colt), FadeIn(rowh), FadeIn(rowt), FadeIn(ctag), run_time=0.7)
            vo.wait_until("what you hand over")
            self.play(Indicate(colt, color=S.WHITE), run_time=0.6)
            vo.wait_until("who runs the machine")
            self.play(Indicate(rowt, color=S.WHITE), FadeIn(ex), run_time=0.8)
            target = cells[("container", "platform")]
            vo.wait_until("Cloud Run sits in the cell")
            glow = target.copy().set_stroke(PORT_C, 4)
            cr = svc_chip("Cloud Run", S.GREY, dashed=True).move_to([4.9, 2.6, 0])
            self.play(Create(glow), FadeIn(cr), run_time=0.5)
            self.play(cr.animate.move_to(target.get_center() + UP * 0.38), run_time=0.9, rate_func=smooth)
            vo.wait_until("ECS Express lands in the same cell")
            ecs = svc_chip("ECS Express", AWS_C).move_to([4.9, 2.6, 0])
            self.play(FadeIn(ecs), run_time=0.3)
            self.play(ecs.animate.move_to(target.get_center() + DOWN * 0.3), run_time=0.9)

        # 2 ---------------------------------------------------------------- App Runner closed; same / different
        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("App Runner")
            ar = svc_chip("App Runner", AWS_C, size=20).move_to([4.9, 2.6, 0])
            self.play(FadeIn(ar), run_time=0.3)
            self.play(ar.animate.move_to(target.get_center() + UP * 0.38 + RIGHT * 0.95),
                      cr.animate.shift(LEFT * 0.95), run_time=0.8)
            vo.wait_until("It no longer takes new customers")
            self.play(ar.animate.move_to([5.05, 1.45, 0]), run_time=0.6)
            st = stamp("closed to new\ncustomers", ERR_C, size=20, angle=0.1).next_to(ar, DOWN, buff=0.08)
            src = evidence_tag("notes", "docs/milestone3/iam/m3-request/README.md:18-20", size=20)
            src.to_corner(DL, buff=0.52)
            self.play(FadeIn(st, scale=1.6), FadeIn(src), run_time=0.5)
            parked = VGroup(ar, st)
            self.play(ar.animate.set_opacity(0.4), run_time=0.3)
            vo.wait_until("AWS points people to ECS Express")
            arr = Arrow(parked.get_bottom() + LEFT * 0.3, ecs.get_right(), buff=0.1, color=AWS_C, stroke_width=3,
                        max_tip_length_to_length_ratio=0.12)
            self.play(GrowArrow(arr), Indicate(ecs, color=AWS_C), run_time=0.9)

            # same: hand over an image, get an HTTPS address (a crate goes in, a sign comes out)
            vo.wait_until("hand over an image")
            box = crate("image", width=1.2, height=0.6, size=20).move_to([-5.0, -2.05, 0])
            self.play(FadeIn(box, shift=RIGHT * 0.3), run_time=0.4)
            self.play(box.animate.move_to(ecs), run_time=0.9, rate_func=smooth)
            self.play(FadeOut(box), run_time=0.3)
            vo.wait_until("get an HTTPS address")
            sign = street_sign("https://…", size=20)
            sign.move_to(np.array([5.05, -0.75, 0]) + (sign.get_center() - sign.plate.get_center()))
            self.play(GrowFromPoint(sign, ecs.get_right()), run_time=0.7)

            # different: scale to zero
            vo.wait_until("And it differs where it cost us")
            diff_h = serif("with nobody calling:", 22, S.GREY)
            l1 = VGroup(svc_chip("Cloud Run", S.GREY, dashed=True, size=20), mono("tasks: 1", 22, S.WHITE))
            l2 = VGroup(svc_chip("ECS Express", AWS_C, size=20), mono("tasks: 1", 22, S.WHITE))
            for l in (l1, l2):
                l.arrange(RIGHT, buff=0.3)
            lines = VGroup(diff_h, l1, l2).arrange(RIGHT, buff=0.7).move_to([0.2, -2.45, 0])
            if lines.width > 12.4:
                lines.scale_to_fit_width(12.4)
            self.play(FadeOut(src), FadeIn(lines), run_time=0.6)
            vo.wait_until("Cloud Run can scale to zero")
            z = mono("tasks: 0", 22, OK_C).move_to(l1[1])
            ok = mark_ok(0.3).next_to(z, RIGHT, buff=0.15)
            self.play(Transform(l1[1], z), FadeIn(ok), run_time=0.7)
            vo.wait_until("ECS Express can't")
            bad = mark_bad(0.24).next_to(l2[1], RIGHT, buff=0.15)
            idle = serif("≈ $6/day idle", 22, MONEY_C).next_to(l2, DOWN, buff=0.12).align_to(l2, RIGHT)
            self.play(FadeIn(bad), Indicate(l2[1], color=ERR_C), FadeIn(idle), run_time=0.8)
        part2 = VGroup(tbl, glow, cr, ecs, ar, st, arr, sign, lines, ok, bad, idle, ctag)

        # 3 ---------------------------------------------------------------- the calendar: the idle days
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(part2), run_time=0.6)
            x0, x1 = -3.9, 5.2

            def dx(day: float) -> float:
                return x0 + (x1 - x0) * (day - 11) / 15

            yc = 1.4
            base = Line([x0, yc, 0], [x1, yc, 0], color=S.GREY, stroke_width=3)
            ticks = VGroup(*[Line([dx(d), yc - 0.08, 0], [dx(d), yc + 0.08, 0], color=S.GREY, stroke_width=2)
                             for d in range(11, 27)])
            labs = VGroup(*[mono(f"11-{d}", 20, S.GREY).move_to([dx(d), yc + 0.35, 0]) for d in (11, 16, 21, 26)])
            live = Rectangle(width=dx(26) - dx(11), height=0.22, stroke_width=0).set_fill(AWS_C, 0.55)
            live.move_to([(dx(11) + dx(26)) / 2, yc, 0])
            idle_band = Rectangle(width=dx(26) - dx(12), height=0.22, stroke_width=0).set_fill(S.BG, 0.6)
            idle_band.move_to([(dx(12) + dx(26)) / 2, yc, 0])
            idl = serif("after grading: mostly idle", 22, S.GREY).move_to([(dx(12) + dx(26)) / 2, yc - 0.42, 0])
            self.play(Create(base), FadeIn(ticks), FadeIn(labs), run_time=0.7)
            self.play(GrowFromEdge(live, LEFT), run_time=1.2)
            vo.wait_until("mostly idle after grading")
            self.play(GrowFromEdge(idle_band, LEFT), FadeIn(idl), run_time=0.9)

            # two meters run along the same days
            yr1, yr2 = -0.5, -1.5
            lab1 = svc_chip("Cloud Run", S.GREY, dashed=True, size=20)
            lab1.move_to([x0 - 0.15 - lab1.width / 2, yr1, 0])
            lab2 = svc_chip("ECS Express", AWS_C, size=20)
            lab2.move_to([x0 - 0.15 - lab2.width / 2, yr2, 0])
            track1 = Line([x0, yr1, 0], [x1, yr1, 0], color=S.GREY_DARK, stroke_width=2)
            track2 = Line([x0, yr2, 0], [x1, yr2, 0], color=S.GREY_DARK, stroke_width=2)
            vo.wait_until("On Cloud Run")
            fill1 = Rectangle(width=dx(26) - dx(11), height=0.3, stroke_width=0).set_fill(S.GREY, 0.25)
            fill1.move_to([(dx(11) + dx(26)) / 2, yr1, 0])
            v1 = serif("≈ $0 for the idle days", 24, OK_C).next_to(track1, UP, buff=0.12).align_to(track1, RIGHT)
            self.play(FadeIn(lab1), Create(track1), run_time=0.5)
            self.play(GrowFromEdge(fill1, LEFT), run_time=1.0)
            self.play(FadeIn(v1), run_time=0.4)
            vo.wait_until("On ECS Express")
            self.play(FadeIn(lab2), Create(track2), run_time=0.5)
            # the ECS meter: coins drop day by day, the bar fills GOLD
            fill2 = Rectangle(width=dx(26) - dx(11), height=0.3, stroke_width=0).set_fill(MONEY_C, 0.6)
            fill2.move_to([(dx(11) + dx(26)) / 2, yr2, 0])
            counter = ValueTracker(0)
            num = always_redraw(lambda: mono(f"${counter.get_value():.0f}", 24, MONEY_C).next_to(
                track2, RIGHT, buff=0.15))
            self.add(num)
            coins = VGroup(*[coin(0.1).move_to([dx(d + 0.5), yr2 + 0.42, 0]) for d in range(11, 26)])
            self.play(GrowFromEdge(fill2, LEFT), counter.animate.set_value(85),
                      LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in coins], lag_ratio=0.2),
                      run_time=2.4, rate_func=linear)
            self.remove(num)
            total = serif("for the whole run, 11-11 → 11-26", 24, MONEY_C).next_to(track2, DOWN, buff=0.15)
            total.align_to(track2, RIGHT)
            fixed = mono("$79–92", 24, MONEY_C).next_to(track2, RIGHT, buff=0.15)
            if fixed.get_right()[0] > 6.5:
                fixed.shift(LEFT * (fixed.get_right()[0] - 6.5))
            self.add(fixed)
            self.play(FadeIn(total), run_time=0.5)
            vo.wait_until("by our arithmetic")
            inf = inferred("teardown hour, grading-day traffic unknown", size=20)
            inf.next_to(total, DOWN, buff=0.2).align_to(track2, LEFT)
            self.play(FadeIn(inf), run_time=0.5)
            vo.wait_until("Episode ten checks it")
            e10 = chip("E10: the bill", S.GREY, size=20, mono_font=False, fill=0.06).next_to(inf, RIGHT, buff=0.3)
            badge = VGroup(sans("OUR BADGE", 20, S.GREY), mono("ecs:* on default and ac215-* · no eks:", 20, S.WHITE),
                           evidence_tag("measured", size=20)).arrange(RIGHT, buff=0.25)
            badge.move_to([0, -3.25, 0])
            if badge.width > 12.6:
                badge.scale_to_fit_width(12.6)
            self.play(FadeIn(e10), FadeIn(badge), run_time=0.6)
        part3 = VGroup(base, ticks, labs, live, idle_band, idl, lab1, lab2, track1, track2, fill1, fill2, v1, coins,
                       fixed, total, inf, e10, badge)

        # 4 ---------------------------------------------------------------- IaC: one more road not taken
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(part3), run_time=0.6)
            pul = dashed_card([("Pulumi (lecture 20)", S.WHITE),
                               ("infrastructure as code:", S.GREY),
                               ("the road not taken", S.GREY)], S.GREY, size=26)
            pul.move_to([-3.2, 0.3, 0])
            ctag2 = course_tag("AC215 L20 · 13:30", size=20).to_corner(UR, buff=0.52)
            self.play(Create(pul.box), FadeIn(pul.rows), FadeIn(ctag2), run_time=0.9)
            vo.wait_until("We have one JSON file")
            jf = VGroup(sans("ONE JSON FILE", 20, LAYER_C), mono("express-service.json", 22, S.WHITE))
            jf.arrange(DOWN, buff=0.1)
            jfb = RoundedRectangle(width=jf.width + 0.4, height=jf.height + 0.3, corner_radius=0.1,
                                   stroke_color=LAYER_C, stroke_width=2.5).set_fill(LAYER_C, 0.1).move_to(jf)
            jfile = VGroup(jfb, jf)
            cli = VGroup(sans("THE AWS CLI", 20, AWS_C), mono("$ aws ecs …", 22, S.WHITE)).arrange(DOWN, buff=0.1)
            clib = RoundedRectangle(width=cli.width + 0.4, height=cli.height + 0.3, corner_radius=0.1,
                                    stroke_color=AWS_C, stroke_width=2.5).set_fill(S.GREY_DARKER, 1).move_to(cli)
            clibox = VGroup(clib, cli)
            ours = VGroup(jfile, clibox).arrange(DOWN, buff=0.6).move_to([3.4, 0.3, 0])
            plus = serif("+", 30, S.WHITE).move_to(ours)
            self.play(FadeIn(jfile, shift=LEFT * 0.3), run_time=0.5)
            self.play(FadeIn(clibox, shift=LEFT * 0.3), FadeIn(plus), run_time=0.5)
            self.play(pul.animate.set_opacity(0.4), run_time=0.5)
            ok2 = chip("what we used", OK_C, size=20, mono_font=False, fill=0.08).next_to(ours, UP, buff=0.3)
            self.play(FadeIn(ok2), run_time=0.4)
        self.play(FadeOut(VGroup(top, pul, ctag2, ours, plus, ok2)), run_time=0.8)
