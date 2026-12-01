"""S13 · Canary, and the rollback nobody pressed.

1. `CanaryTimeline` on the 11-12 model swap (deploy/retrieve/README.md:329-335, 383-385): update sent 01:26:08 → new
   task registered 01:27:56 → a thin YELLOW 5 % stream beside the fat one for 3 min → all traffic to the new task
   (AWS's documented Express update: 100 % after the canary bake) while the old one stands by for 3 more minutes of
   watching → old task drained 01:35:40 → steady 01:36:42 (10.6 min, MEASURED). The `RollbackAlarm` hangs over it.
2. The redeploy recipe (README.md:276-288) and five duration bars (MEASURED; 4e01387 "duration not recorded").
3. 11-12 00:25 UTC: the 4e01387 deploy, the detector turns RED, the 5 % stream is cut, traffic snaps back. PONDER P5.
4. The rule (README.md:386-387), the 00:33 retry, PURPLE "not recorded", GREY runbook warning (253bd9d, 01:40).
5. Errata: "A bad image never takes traffic" (README.md:289) → 5 % for 3 min, then 100 % for 3 min; rolled back
   only if requests fail while the alarm watches (Codex review 2026-12-01: "at most 5 %" overpromised).
6. The CD box: tag → push → update → wait, run 6 times by hand (M3); ci.yml builds 8 images, pushes none (MEASURED).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CANARY, ERR_C, GUESS_C, NARRATION, OK_C, QUESTION_C, REDEPLOY_MIN, TRACK_P2, chip,
                    evidence_tag, inferred, mono, pause_and_ponder, sans, serif, smoke_detector, strike, tracker)

SAY = NARRATION["S13"]


# ------------------------------------------------------------------ helpers (this scene only)
def mini_task(label: str, sub: str, color: str = AWS_C, width: float = 3.0) -> VGroup:
    """A small Fargate task: dashed ORANGE outline, BLUE name, grey sub line. .frame"""
    r = RoundedRectangle(width=width, height=0.95, corner_radius=0.1, stroke_color=color, stroke_width=2.5)
    frame = DashedVMobject(r, num_dashes=40)
    t = VGroup(mono(label, 22, S.BLUE), mono(sub, 20, S.GREY)).arrange(DOWN, buff=0.06)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    t.move_to(r)
    g = VGroup(frame, t)
    g.frame, g.box = frame, frame
    return g


def alb_box() -> VGroup:
    r = RoundedRectangle(width=1.7, height=1.0, corner_radius=0.12, stroke_color=AWS_C, stroke_width=2.5
                         ).set_fill(AWS_C, 0.1)
    t = VGroup(sans("ALB", 22, AWS_C), serif("receptionist", 20, S.GREY)).arrange(DOWN, buff=0.06).move_to(r)
    g = VGroup(r, t)
    g.box = r
    return g


def stream(a, b, width: float, color: str) -> Line:
    return Line(a.get_right() + RIGHT * 0.05, b.get_left() + LEFT * 0.05, color=color, stroke_width=width)


def flow(scene, src, dsts_colors, rounds: int = 2, run_time: float = 0.8):
    """Dots travel from src to each destination (list of (dst, color, n))."""
    for _ in range(rounds):
        dots, anims = [], []
        for dst, color, n in dsts_colors:
            for k in range(n):
                d = Dot(radius=0.07, color=color).move_to(src.get_right())
                dots.append(d)
                anims.append(Succession(Wait(0.12 * k),
                                        d.animate(run_time=run_time - 0.12 * k).move_to(dst.get_left())))
        scene.add(*dots)
        scene.play(*anims, run_time=run_time)
        scene.remove(*dots)


def pie(frac: float, r: float = 0.75) -> VGroup:
    big = Sector(radius=r, angle=TAU * (1 - frac), start_angle=TAU * frac + PI / 2).set_fill(S.GREY, 0.6
                                                                                            ).set_stroke(S.BG, 2)
    small = Sector(radius=r, angle=TAU * frac, start_angle=PI / 2).set_fill(QUESTION_C, 0.95).set_stroke(S.BG, 2)
    return VGroup(big, small)


class CanaryRollback(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P2, "canary")

        # 1 ---------------------------------------------------------------- the canary timeline
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            card = chip("S08 simplified; this is what Express really does", S.GREY, size=22, mono_font=False,
                        fill=0.06).move_to([-2.6, 2.75, 0])
            self.play(FadeIn(card, shift=DOWN * 0.1), run_time=0.6)
            # the track: 01:26 → 01:37
            x0, x1, y = -5.8, 5.8, 1.25

            def tx(hms: str) -> float:
                h, m, s = (int(v) for v in hms.split(":"))
                mins = (h * 60 + m + s / 60) - (1 * 60 + 26)
                return x0 + (x1 - x0) * mins / 11.0

            track = Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=3)
            date = mono("11-12 UTC · model swap", 20, S.GREY).move_to([0, y - 0.75, 0]).align_to(track, LEFT)
            self.play(Create(track), FadeIn(date), run_time=0.8)

            def tick(hms: str, label: str, up: bool = True, color: str = S.WHITE, dy: float = 0.0):
                x = tx(hms)
                d = Dot([x, y, 0], radius=0.08, color=color)
                tm = mono(hms[:5], 20, color)
                lb = serif(label, 20, S.GREY)
                grp = VGroup(tm, lb).arrange(UP if up else DOWN, buff=0.05)
                if up:
                    grp.move_to([x, y + 0.2 + grp.height / 2 + dy, 0])
                else:
                    grp.move_to([x, y - 0.2 - grp.height / 2 - dy, 0])
                return VGroup(d, grp)

            vo.wait_until("Express is more careful")
            t_sent = tick(CANARY[0][0], "update sent", up=True)
            self.play(FadeIn(t_sent), run_time=0.5)
            alb = alb_box().move_to([-5.0, -1.6, 0])
            old = mini_task("old task", "model A").move_to([-0.6, -0.75, 0])
            self.play(FadeIn(alb), FadeIn(old), run_time=0.6)
            s_old = stream(alb.box, old.box, 16, S.GREY)
            self.play(Create(s_old), run_time=0.5)
            flow(self, alb.box, [(old.box, S.WHITE, 4)], rounds=1)

            vo.wait_until("It starts the new task next to the old one")
            cursor = Triangle(color=S.PINK).set_fill(S.PINK, 1).scale(0.1).rotate(PI).move_to([tx(CANARY[0][0]), y + 0.18, 0])
            self.add(cursor)
            t_new = tick(CANARY[1][0], "new task in", up=True)
            new = mini_task("new task", "model B").move_to([-0.6, -2.45, 0])
            self.play(cursor.animate.set_x(tx(CANARY[1][0])), FadeIn(t_new), FadeIn(new, shift=UP * 0.2), run_time=0.9)

            vo.wait_until("and sends it a small taste of traffic")
            s_new = stream(alb.box, new.box, 3, QUESTION_C)
            pc = pie(0.05).move_to([4.6, -1.6, 0])
            pl = VGroup(mono("95 %", 22, S.WHITE).next_to(pc, LEFT, buff=0.2).shift(DOWN * 0.35),
                        mono("5 %", 22, QUESTION_C).next_to(pc, UP, buff=0.1).shift(RIGHT * 0.3))
            self.play(Create(s_new), FadeIn(pc), FadeIn(pl), run_time=0.7)
            t3 = tx("01:30:56")
            band = Rectangle(width=t3 - tx(CANARY[1][0]), height=0.18, stroke_width=0).set_fill(QUESTION_C, 0.7)
            band.move_to([(t3 + tx(CANARY[1][0])) / 2, y, 0])
            bl = mono("5 % · 3 min", 20, QUESTION_C).next_to(band, DOWN, buff=0.12)
            self.play(GrowFromEdge(band, LEFT), cursor.animate.set_x(t3), FadeIn(bl), run_time=1.6)
            flow(self, alb.box, [(old.box, S.WHITE, 4), (new.box, QUESTION_C, 1)], rounds=1)

            vo.wait_until("while it watches a smoke detector")
            det = smoke_detector("RollbackAlarm", size=20).move_to([3.0, 2.35, 0])
            det[3].next_to(det.disc, RIGHT, buff=0.15)
            self.play(FadeIn(det, shift=DOWN * 0.2), run_time=0.6)
            self.play(Indicate(det.disc, color=OK_C, scale_factor=1.2), det.led.animate.set_color(OK_C), run_time=0.7)

            vo.wait_until("Then it moves all the traffic")
            s_new_fat = stream(alb.box, new.box, 16, S.GREY)
            pl100 = mono("100 % new", 22, QUESTION_C).next_to(pc, UP, buff=0.1)
            self.play(FadeOut(s_old), Transform(s_new, s_new_fat), old.animate.set_opacity(0.45),
                      Transform(pc, pie(0.999).move_to(pc)), FadeOut(pl), FadeIn(pl100), run_time=1.0)
            flow(self, alb.box, [(new.box, S.WHITE, 4)], rounds=1)
            vo.wait_until("and keeps watching for three more minutes")
            t6 = tx("01:33:56")
            band2 = Rectangle(width=t6 - t3, height=0.18, stroke_width=0).set_fill(AWS_C, 0.6)
            band2.move_to([(t3 + t6) / 2, y, 0])
            bl2 = mono("100 % · 3 min", 20, AWS_C).next_to(band2, DOWN, buff=0.12)
            stand = serif("standing by", 20, S.GREY).next_to(old, RIGHT, buff=0.2)
            self.play(GrowFromEdge(band2, LEFT), cursor.animate.set_x(t6), FadeIn(bl2), FadeIn(stand), run_time=1.4)
            self.play(Indicate(det.disc, color=OK_C, scale_factor=1.15), run_time=0.6)
            vo.wait_until("Only then does it retire the old task")
            t_drain = tick(CANARY[2][0], "old drained", up=False)
            t_steady = tick(CANARY[3][0], "steady", up=True)
            self.play(cursor.animate.set_x(tx(CANARY[2][0])), FadeIn(t_drain), old.animate.set_opacity(0.15),
                      FadeOut(stand), run_time=1.0)
            self.play(cursor.animate.set_x(tx(CANARY[3][0])), FadeIn(t_steady), run_time=0.7)
            meas = VGroup(mono("10.6 min", 24, S.WHITE), evidence_tag("measured")).arrange(RIGHT, buff=0.2)
            meas.move_to([4.4, -0.3, 0])
            self.play(FadeIn(meas), FadeOut(pl100), run_time=0.5)

            vo.wait_until("That first small taste is called a canary deploy")
            canary = chip("canary deploy = the 5 % taste", QUESTION_C, size=22, mono_font=False, fill=0.12
                          ).move_to([3.7, -3.0, 0])
            src = evidence_tag("notes", "README.md:329-335, 383-385").move_to([0, -3.25, 0]).to_edge(LEFT, buff=0.55)
            self.play(FadeIn(canary, scale=0.9), FadeIn(src), Indicate(band, color=QUESTION_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage1 = VGroup(card, track, date, t_sent, t_new, t_drain, t_steady, cursor, band, bl, band2, bl2, alb, old,
                        new, s_new, pc, det, meas, canary, src)

        # 2 ---------------------------------------------------------------- the redeploy recipe + durations
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(stage1), run_time=0.6)
            keys = VGroup(mono('"serviceName"', 22, S.WHITE), mono('"infrastructureRoleArn"', 22, S.WHITE),
                          mono('"executionRoleArn" … "scalingTarget"', 22, S.GREY)
                          ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            fbg = RoundedRectangle(width=keys.width + 0.6, height=keys.height + 0.9, corner_radius=0.12,
                                   stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            fl = mono("express-service.json", 20, S.GREY).next_to(fbg, UP, buff=0.08).align_to(fbg, LEFT)
            keys.move_to(fbg).shift(DOWN * 0.15)
            fpanel = VGroup(fbg, keys, fl).move_to([0, 1.95, 0]).to_edge(LEFT, buff=0.55)
            self.play(FadeIn(fpanel), run_time=0.6)
            vo.wait_until("Drop the two fields")
            s1, s2 = strike(keys[0]), strike(keys[1])
            self.play(Create(s1), Create(s2), keys[0].animate.set_opacity(0.4), keys[1].animate.set_opacity(0.4),
                      run_time=0.7)
            vo.wait_until("add the service's ID")
            plus = mono('+ "serviceArn"', 22, OK_C).next_to(fbg, DOWN, buff=0.15).align_to(fbg, LEFT)
            self.play(FadeIn(plus, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("and send an update")
            cmd = mono("aws ecs update-express-gateway-service", 20, S.WHITE)
            cmdbg = RoundedRectangle(width=cmd.width + 0.4, height=cmd.height + 0.3, corner_radius=0.1,
                                     stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            cmd.move_to(cmdbg)
            cmdg = VGroup(cmdbg, cmd).move_to([0, 0.45, 0]).to_edge(RIGHT, buff=0.55)
            arr = Arrow(fbg.get_right(), cmdbg.get_top(), buff=0.12, color=S.GREY, stroke_width=3)
            # the request travels
            self.play(GrowArrow(arr), FadeIn(cmdg), run_time=0.7)
            doc = Square(0.25, color=QUESTION_C).set_fill(QUESTION_C, 0.6).move_to(fbg.get_right())
            self.play(doc.animate.move_to(cmdbg.get_top()), run_time=0.6)
            self.play(FadeOut(doc), Indicate(cmd, color=QUESTION_C, scale_factor=1.03), run_time=0.4)
            src2 = evidence_tag("notes", "README.md:276-288").next_to(cmdg, DOWN, buff=0.15).align_to(cmdg, RIGHT)
            self.play(FadeIn(src2), run_time=0.3)

            vo.wait_until("Each of the four recorded updates")
            names = [n for n, _ in REDEPLOY_MIN]
            vals = [v for _, v in REDEPLOY_MIN]
            unit = 0.45
            rows = VGroup()
            for n, v in zip(names, vals):
                lab = sans(n, 22, S.WHITE)
                bar = Rectangle(width=v * unit, height=0.3, stroke_width=0).set_fill(AWS_C, 0.85)
                val = mono(f"{v:.1f} min", 22, S.WHITE)
                rows.add(VGroup(lab, bar, val))
            lab = sans("4e01387 deploy", 22, S.GREY)
            gbar = DashedVMobject(Rectangle(width=10 * unit, height=0.3), num_dashes=40).set_stroke(S.GREY, 1.5)
            val = serif("duration not recorded", 22, S.GREY)
            rows.add(VGroup(lab, gbar, val))
            lw = max(r[0].width for r in rows)
            for i, r in enumerate(rows):
                yy = -0.6 - i * 0.5
                r[0].move_to([-6.0 + lw - r[0].width / 2, yy, 0])
                r[1].move_to([-6.0 + lw + 0.25 + r[1].width / 2, yy, 0])
                r[2].next_to(r[1], RIGHT, buff=0.18)
            meas2 = evidence_tag("measured")
            for r in rows[:4]:
                self.play(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]), run_time=0.45)
            self.play(FadeIn(rows[4]), run_time=0.5)
            span = chip("9 – 11 minutes each", AWS_C, size=24, mono_font=False, fill=0.12)
            VGroup(span, meas2).arrange(RIGHT, buff=0.3).move_to([0, -3.3, 0])
            self.play(FadeIn(span, shift=UP * 0.1), FadeIn(meas2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage2 = VGroup(fpanel, s1, s2, plus, cmdg, arr, src2, rows, meas2, span)

        # 3 ---------------------------------------------------------------- 00:25: the rollback nobody pressed
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(stage2), run_time=0.6)
            when = chip("11-12 · 00:25 UTC", S.PINK, size=24, fill=0.15).move_to([-4.6, 2.75, 0])
            what = VGroup(mono("deploy of local-marco1-4e01387", 20, S.WHITE),
                          serif('commit: "retrieve: answer GET / with what this service is"', 20, S.GREY)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(when, RIGHT, buff=0.3)
            mtag = evidence_tag("measured").next_to(what, DOWN, buff=0.08).align_to(what, LEFT)
            alb = alb_box().move_to([-5.0, 0.35, 0])
            old = mini_task("old task", "dd459dd").move_to([-1.5, 1.15, 0])
            new = mini_task("new task", "4e01387").move_to([-1.5, -0.45, 0])
            s_old = stream(alb.box, old.box, 16, S.GREY)
            s_new = stream(alb.box, new.box, 3, QUESTION_C)
            det = smoke_detector("RollbackAlarm", size=20).move_to([1.1, 0.55, 0])
            self.play(FadeIn(when), FadeIn(what), run_time=0.6)
            self.play(FadeIn(alb), FadeIn(old), FadeIn(new), Create(s_old), Create(s_new), FadeIn(det),
                      FadeIn(mtag), run_time=0.9)
            flow(self, alb.box, [(old.box, S.WHITE, 4), (new.box, QUESTION_C, 1)], rounds=1)
            vo.wait_until("A deploy was undone")
            red = smoke_detector("RollbackAlarm", on=True, size=20).move_to(det)
            self.play(Transform(det, red), run_time=0.3)
            self.play(Wiggle(det, scale_value=1.15), run_time=0.6)
            cut = VGroup(Line(UL * 0.18, DR * 0.18, color=ERR_C, stroke_width=6),
                                  Line(UR * 0.18, DL * 0.18, color=ERR_C, stroke_width=6)).move_to(s_new.get_center())
            self.play(s_new.animate.set_color(ERR_C), FadeIn(cut, scale=1.5), run_time=0.4)
            self.play(FadeOut(s_new), FadeOut(cut), new.animate.set_opacity(0.25), run_time=0.5)
            back = chip("rolled back automatically", ERR_C, size=24, mono_font=False, fill=0.12
                        ).next_to(new, DOWN, buff=0.3)
            self.play(FadeIn(back, shift=UP * 0.1), run_time=0.5)
            flow(self, alb.box, [(old.box, S.WHITE, 5)], rounds=1)
            vo.wait_until("Nobody pressed a button")
            hand = VGroup(serif("buttons pressed:", 22, S.GREY), mono("0", 28, S.WHITE)).arrange(RIGHT, buff=0.2)
            hand.move_to([2.9, -1.7, 0])
            self.play(FadeIn(hand), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        pcard = pause_and_ponder(self, "Nobody pressed anything.\nWho undid the 00:25 deploy?", seconds=8)

        # 4 ---------------------------------------------------------------- the alarm rule, the retry, the warning
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(pcard), FadeOut(hand), run_time=0.5)
            rule = VGroup(mono("> 1 % failing", 22, ERR_C), serif("in 2 of 3\none-minute windows", 22, S.WHITE),
                          serif("every 5xx counts ·\n4xx only from 5 a minute", 22, S.WHITE)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(det, RIGHT, buff=0.35)
            rule.shift(UP * 0.15)
            self.play(Indicate(det, color=ERR_C), run_time=0.6)
            vo.wait_until("and it goes off when")
            self.play(FadeIn(rule[0]), run_time=0.5)
            # three one-minute windows, two failing
            wins = VGroup(*[RoundedRectangle(width=0.9, height=0.4, corner_radius=0.06, stroke_color=S.GREY,
                                             stroke_width=2) for _ in range(3)]).arrange(RIGHT, buff=0.12)
            wins.next_to(rule, DOWN, buff=0.2).align_to(rule, LEFT)
            self.play(FadeIn(rule[1]), FadeIn(wins), run_time=0.5)
            self.play(wins[0].animate.set_fill(ERR_C, 0.6), run_time=0.3)
            self.play(wins[2].animate.set_fill(ERR_C, 0.6), run_time=0.3)
            vo.wait_until("Server errors always count")
            self.play(FadeIn(rule[2]), run_time=0.5)
            vo.wait_until("Eight minutes later")
            retry = chip("00:33 · retry completed", OK_C, size=24, fill=0.12).move_to([-4.0, -2.2, 0])
            self.play(FadeIn(retry, shift=UP * 0.1), new.animate.set_opacity(1), back.animate.set_opacity(0.3),
                      run_time=0.7)
            vo.wait_until("Why it fired that night")
            why = VGroup(inferred(size=20), serif("what tripped it, and when, is not recorded", 22,
                                                  GUESS_C)).arrange(RIGHT, buff=0.15)
            if why.width > 7.6:
                why.scale_to_fit_width(7.6)
            why.next_to(retry, RIGHT, buff=0.3)
            self.play(FadeIn(why), run_time=0.6)
            vo.wait_until("But the same night")
            warn = VGroup(serif("runbook, same night (253bd9d, 01:40): malformed (422) or", 22, S.WHITE),
                          serif("unknown-path (404) test calls during a deploy can trip the alarm", 22, S.WHITE)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            wbg = RoundedRectangle(width=warn.width + 0.4, height=warn.height + 0.3, corner_radius=0.1,
                                   stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 0.95)
            warn.move_to(wbg)
            wcard = VGroup(wbg, warn).move_to([0, -3.05, 0])
            self.play(FadeIn(wcard, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("test calls with a broken body")
            for code in ("422", "404"):
                d = VGroup(Dot(radius=0.12, color=ERR_C), mono(code, 20, ERR_C)).arrange(RIGHT, buff=0.06)
                d.move_to(alb.box.get_right())
                self.play(d.animate.move_to(new.box.get_left() + LEFT * 0.3), run_time=0.6)
                self.play(FadeOut(d), Indicate(det, color=ERR_C, scale_factor=1.1), run_time=0.35)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage3 = VGroup(when, what, mtag, alb, old, new, s_old, det, back, rule, wins, retry, why, wcard)

        # 5 ---------------------------------------------------------------- errata
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(stage3), run_time=0.6)
            head = sans("ERRATA", 22, ERR_C)
            old_line = serif("“A bad image never takes traffic.”", 30, S.WHITE)
            ref = mono("deploy/retrieve/README.md:289", 20, S.GREY)
            eg = VGroup(head, old_line, ref).arrange(DOWN, buff=0.18).move_to([0, 1.7, 0])
            self.play(FadeIn(eg), run_time=0.7)
            vo.wait_until("is not quite right")
            st = strike(old_line)
            self.play(Create(st), old_line.animate.set_opacity(0.5), run_time=0.6)
            vo.wait_until("A bad image that passes its health check")
            fix = serif("A bad image that passes /health takes 5 % for 3 min, then 100 % for 3 min.",
                        24, OK_C).move_to([0, 0.45, 0])
            if fix.width > 12.6:
                fix.scale_to_fit_width(12.6)
            yb = -1.55
            seg = [(-5.6, -2.4), (-2.4, 0.8), (0.8, 4.0)]
            b1 = Rectangle(width=seg[0][1] - seg[0][0], height=0.3, stroke_width=0).set_fill(QUESTION_C, 0.8)
            b1.move_to([sum(seg[0]) / 2, yb, 0])
            l1 = mono("5 % · 3 min", 22, QUESTION_C).next_to(b1, DOWN, buff=0.12)
            self.play(FadeIn(fix), GrowFromEdge(b1, LEFT), FadeIn(l1), run_time=0.9)
            vo.wait_until("and then all of it for three more")
            b2 = Rectangle(width=seg[1][1] - seg[1][0], height=0.3, stroke_width=0).set_fill(AWS_C, 0.8)
            b2.move_to([sum(seg[1]) / 2, yb, 0])
            l2 = mono("100 % · 3 min", 22, AWS_C).next_to(b2, DOWN, buff=0.12)
            self.play(GrowFromEdge(b2, LEFT), FadeIn(l2), run_time=0.9)
            vo.wait_until("The alarm rolls it back only if")
            br = Brace(VGroup(b1, b2), UP, buff=0.08, color=S.GREY)
            det2 = smoke_detector("RollbackAlarm", size=20)
            det2[3].next_to(det2.disc, RIGHT, buff=0.15)
            det2.next_to(br, UP, buff=0.05)
            note1 = serif("rolled back only if requests fail (> 1 % in 2 of 3 minutes)", 22, S.WHITE)
            note1.move_to([0, -2.6, 0])
            self.play(GrowFromCenter(br), FadeIn(det2), FadeIn(note1), run_time=0.8)
            vo.wait_until("Wrong answers sent with a success code")
            ok = Dot(radius=0.13, color=OK_C).set_stroke(S.BG, 2).move_to([-5.4, yb, 0])
            self.add(ok)
            self.play(ok.animate.move_to([0.6, yb, 0]), run_time=1.0, rate_func=linear)
            self.play(FadeOut(ok), run_time=0.3)
            note2 = serif("a wrong answer with a 200 never trips it", 22, ERR_C).next_to(note1, DOWN, buff=0.12)
            self.play(FadeIn(note2), run_time=0.5)
            vo.wait_until("and after those six minutes")
            b3 = DashedVMobject(Rectangle(width=seg[2][1] - seg[2][0], height=0.3), num_dashes=30
                                ).set_stroke(S.GREY, 1.5).move_to([sum(seg[2]) / 2, yb, 0])
            l3 = serif("after: roll back by hand", 22, S.GREY).next_to(b3, DOWN, buff=0.12)
            self.play(Create(b3), FadeIn(l3), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage4 = VGroup(eg, st, fix, b1, l1, b2, l2, br, det2, note1, note2, b3, l3)

        # 6 ---------------------------------------------------------------- the CD box
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(stage4), run_time=0.6)
            steps = VGroup(*[chip(s, c, size=26, fill=0.15) for s, c in
                             (("tag", QUESTION_C), ("push", S.GREEN), ("update", AWS_C), ("wait", S.GREY))]
                           ).arrange(RIGHT, buff=0.9).move_to([0, 1.6, 0])
            arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.1, color=S.GREY, stroke_width=3)
                              for a, b in zip(steps, steps[1:])])
            loop = CurvedArrow(steps[-1].get_bottom() + DOWN * 0.1, steps[0].get_bottom() + DOWN * 0.1,
                               angle=-PI / 3, color=S.GREY, stroke_width=3)
            for i, s in enumerate(steps):
                self.play(FadeIn(s, shift=RIGHT * 0.1), *([GrowArrow(arrows[i - 1])] if i else []), run_time=0.45)
            vo.wait_until("That loop is what people call")
            box = DashedVMobject(RoundedRectangle(width=VGroup(steps, loop).width + 0.8,
                                                  height=VGroup(steps, loop).height + 0.7, corner_radius=0.15),
                                 num_dashes=70).set_stroke(S.GREY, 2)
            box.move_to(VGroup(steps, loop))
            cdl = serif("this box is what 'CD' means", 26, S.WHITE).next_to(box, UP, buff=0.12)
            self.play(Create(loop), Create(box), FadeIn(cdl), run_time=0.9)
            vo.wait_until("In Milestone 3 it ran six times")
            cnt = ValueTracker(0)
            counter = always_redraw(lambda: VGroup(serif("M3, by hand from the runbook:", 24, S.WHITE),
                                                   mono(f"{int(cnt.get_value())} ×", 28, QUESTION_C)
                                                   ).arrange(RIGHT, buff=0.25).move_to([0, -0.55, 0]))
            self.add(counter)
            tok = Dot(radius=0.1, color=QUESTION_C).move_to(steps[0].get_center())
            self.add(tok)
            path = VMobject().set_points_as_corners([s.get_center() for s in steps])
            for k in range(6):
                self.play(MoveAlongPath(tok, path), run_time=0.45, rate_func=linear)
                tok.move_to(steps[0].get_center())
                cnt.set_value(k + 1)
            self.remove(tok)
            counter.update()
            counter.clear_updaters()
            vo.wait_until("Our C I builds images")
            ci = chip("ci.yml: builds 8 images, pushes none", S.GREY, size=24, fill=0.08).move_to([-1.6, -1.65, 0])
            m3 = evidence_tag("measured").next_to(ci, RIGHT, buff=0.25)
            nop = VGroup(Line(UL * 0.16, DR * 0.16, color=ERR_C, stroke_width=6),
                         Line(UR * 0.16, DL * 0.16, color=ERR_C, stroke_width=6)).next_to(steps[1], DOWN, buff=0.18)
            self.play(FadeIn(ci), FadeIn(m3), run_time=0.6)
            self.play(FadeIn(nop, scale=1.4), Indicate(steps[1], color=ERR_C), run_time=0.6)
            vo.wait_until("Episode eleven picks that up")
            m5 = serif("M5: a GitHub job on merge, once CI has AWS credentials", 24, S.GREY).move_to([0, -2.6, 0])
            see = VGroup(chip("see E11", S.GREY, size=20), chip("E12", S.GREY, size=20)).arrange(RIGHT, buff=0.15)
            see.next_to(m5, DOWN, buff=0.15)
            self.play(FadeIn(m5), FadeIn(see), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.wait(1.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
