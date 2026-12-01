"""S08 · The e-mail, and the fourth alarm.

1. AlarmChain test beat: a hand presses TEST on the 5xx detector at 03:00:22 UTC; light → ALARM; one envelope
   travels to the SNS tray "ac215-alerts" and on to a generic inbox (count 1); the clock runs to 03:01:33 and the light
   returns to OK by itself. Counter "published 1 · delivered 1 · failed 0"; subscription confirmed. (TEAM NOTES)
2. A fourth, square detector drops: RollbackAlarm (Express built it); its wire runs to an UNDO lever on the canary
   track, not to the inbox: the 00:25 rollback, the 00:33 retry. Runbook warning. No e-mail.
3. Ponder P2 setup: the task dies, the load balancer answers 503 itself, all three detectors stay OK.
4. Answer (INFERRED, settle A15), ECS replaces the task; the 503 gap is unrecorded by our alarms.
"""

from manim import *

from explainer.scene import VoiceScene
from explainer.components import pause_and_ponder
from common import (ALARMS, AWS_C, CONT_C, ERR_C, GUESS_C, NARRATION, OK_C, ROLLBACK_ALARM, S, SNS_TOPIC,
                    TEST_ALARM, aws_box, envelope, evidence_tag, fargate_task, inferred, mail_tray, mark_ok, mono,
                    no_mark, p1_tracker, person, sans, serif, set_state, smoke_detector, svc)

SAY = NARRATION["S08"]
SZ = 20


def inbox_glyph(count=None):
    p = person(None, 0.6)
    box = Rectangle(width=0.55, height=0.4, stroke_color=S.WHITE, stroke_width=2.5).next_to(p, RIGHT, buff=0.12)
    box.align_to(p, DOWN)
    g = VGroup(p, box)
    g.box = box
    g.count = mono(str(count), 22, S.WHITE).move_to(box) if count is not None else VGroup()
    g.add(g.count)
    return g


def hand_glyph():
    """A WHITE pointing hand: palm block and one finger, pointing right."""
    palm = RoundedRectangle(width=0.5, height=0.42, corner_radius=0.1, stroke_color=S.WHITE, stroke_width=2.5)
    finger = RoundedRectangle(width=0.42, height=0.13, corner_radius=0.06, stroke_color=S.WHITE, stroke_width=2.5)
    finger.next_to(palm, RIGHT, buff=-0.04).align_to(palm, UP).shift(DOWN * 0.04)
    cuff = Rectangle(width=0.14, height=0.46, stroke_color=S.WHITE, stroke_width=2.5).next_to(palm, LEFT, buff=0)
    return VGroup(cuff, palm, finger)


def blue_box(name, sub=None, width=1.9, height=0.62):
    fr = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=CONT_C,
                          stroke_width=2.5).set_fill(CONT_C, 0.12)
    t = VGroup(mono(name, 22, S.WHITE))
    if sub:
        t.add(sans(sub, SZ, S.GREY))
    t.arrange(DOWN, buff=0.04).move_to(fr)
    return VGroup(fr, t)


def big_label(task):
    task.remove(task.label)
    task.label = sans("FARGATE TASK", SZ, AWS_C).next_to(task.outline, UP, buff=0.06).align_to(task.outline, LEFT)
    task.add(task.label)
    return task


def square_detector(state="OK"):
    body = RoundedRectangle(width=0.95, height=0.95, corner_radius=0.08, stroke_color=AWS_C,
                            stroke_width=3).set_fill(AWS_C, 0.12)
    inner = Square(0.5, stroke_color=AWS_C, stroke_width=1.5).move_to(body)
    lights = VGroup()
    for i, st in enumerate(("OK", "ALARM", "INSUFFICIENT_DATA")):
        c = {"OK": S.WHITE, "ALARM": ERR_C, "INSUFFICIENT_DATA": S.GREY}[st]
        lights.add(Dot(radius=0.06, color=c).set_opacity(1 if st == state else 0.2)
                   .move_to(body.get_center() + RIGHT * (i - 1) * 0.2 + DOWN * 0.3))
    g = VGroup(body, inner, lights)
    g.body = body
    return g


class TheEmail(VoiceScene):
    def construct(self):
        trk = p1_tracker("inbox", size=SZ).shift(DOWN * 0.26)
        self.add(trk)

        # ------------------------------------------------------------ 1: the test, end to end
        det = smoke_detector(None, "OK", radius=0.6).move_to([-4.6, 1.5, 0])
        dname = mono(ALARMS[0][0], SZ, AWS_C).next_to(det, UP, buff=0.12)
        st_word = mono("OK", 22, S.WHITE).next_to(det, DOWN, buff=0.12)
        tray = mail_tray(SNS_TOPIC, width=1.9, size=22).move_to([0.2, 1.4, 0])
        ibx = inbox_glyph(0).move_to([4.6, 1.5, 0])
        ibl = sans("a teammate's inbox", SZ, S.GREY).next_to(ibx, DOWN, buff=0.12)
        a1 = Arrow(det.get_right(), tray.tray.get_left(), buff=0.25, color=S.GREY, stroke_width=3)
        a2 = Arrow(tray.tray.get_right(), ibx.get_left(), buff=0.25, color=S.GREY, stroke_width=3)

        def set_det(state):
            w = mono(state, 22, S.WHITE if state == "OK" else ERR_C).move_to(st_word)
            return [Transform(det.lights, set_state(det, state)), Transform(st_word, w),
                    det.disc.animate.set_fill(ERR_C if state == "ALARM" else AWS_C, 0.4 if state == "ALARM" else 0.12)]

        secs = ValueTracker(22)

        def clock_text():
            s = int(round(secs.get_value()))
            return mono(f"03:{s // 60:02d}:{s % 60:02d}", 30, S.WHITE).move_to([-4.6, -2.15, 0])

        clock_frame = RoundedRectangle(width=2.6, height=0.75, corner_radius=0.1, stroke_color=S.GREY,
                                       stroke_width=2).move_to([-4.6, -2.15, 0])
        utc = sans("UTC", SZ, S.GREY).next_to(clock_frame, RIGHT, buff=0.12)
        clock = always_redraw(clock_text)

        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(det), FadeIn(dname), FadeIn(st_word), run_time=0.6)
            self.play(GrowArrow(a1), FadeIn(tray), GrowArrow(a2), FadeIn(ibx), FadeIn(ibl), run_time=1.0)
            vo.wait_until("Caroline tested it")
            btn = RoundedRectangle(width=1.0, height=0.45, corner_radius=0.08, stroke_color=S.WHITE, stroke_width=2.5)
            btn.move_to([-4.0, -0.25, 0])
            btl = sans("TEST", SZ, S.WHITE).move_to(btn)
            hand = hand_glyph().next_to(btn, LEFT, buff=0.45)
            cmd = VGroup(mono("set-alarm-state", SZ, S.WHITE), mono("reason 'test'", SZ, S.GREY)
                         ).arrange(DOWN, buff=0.06).move_to([-4.6, -1.15, 0])
            self.play(FadeIn(btn), FadeIn(btl), FadeIn(hand), FadeIn(cmd), run_time=0.6)
            vo.wait_until("At three in the morning")
            self.play(FadeIn(clock_frame), FadeIn(clock), FadeIn(utc), run_time=0.4)
            self.play(hand.animate.next_to(btn, LEFT, buff=0.02), run_time=0.4)
            self.play(btn.animate.set_fill(S.WHITE, 0.3), *set_det("ALARM"), run_time=0.5)
            self.play(Flash(det.disc, color=ERR_C, flash_radius=0.8), run_time=0.5)
            vo.wait_until("One e-mail")
            env = envelope(0.6, 0.4).move_to(det.get_right() + RIGHT * 0.3)
            self.play(FadeIn(env), run_time=0.2)
            self.play(env.animate.move_to(tray.tray.get_center()), run_time=0.8)
            cnt = mono("published 1 · delivered 1 · failed 0", SZ, S.WHITE).move_to([0.6, 0.05, 0])
            self.play(FadeIn(cnt), env.animate.move_to(ibx.box.get_center()), run_time=0.9)
            self.play(FadeOut(env), Transform(ibx.count, mono("1", 22, S.WHITE).move_to(ibx.box)),
                      Indicate(ibx.box, color=S.WHITE), run_time=0.5)
            vo.wait_until("About a minute later")
            self.play(secs.animate.set_value(93), run_time=2.0, rate_func=linear)
            self.play(*set_det("OK"), btn.animate.set_fill(S.WHITE, 0), FadeOut(hand), run_time=0.5)
            itself = serif("back to OK by itself: the next real check", 24, S.WHITE).next_to(clock_frame, UP, buff=0.12)
            itself.align_to(clock_frame, LEFT)
            self.play(FadeOut(cmd), FadeIn(itself), run_time=0.5)
            vo.wait_until("One detail mattered")
            conf = VGroup(mark_ok(0.3), VGroup(serif("subscription confirmed", 26, S.WHITE),
                                               mono("not PendingConfirmation", SZ, S.GREY)
                                               ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)).arrange(RIGHT, buff=0.2)
            conf.move_to([2.7, -1.15, 0])
            self.play(Create(conf[0]), FadeIn(conf[1]), run_time=0.6)
            vo.wait_until("Unconfirmed")
            inset = VGroup(serif("confirm the e-mail AWS sends,", 24, S.YELLOW),
                           serif("or nothing is delivered", 24, S.YELLOW)).arrange(DOWN, buff=0.06)
            ibg = RoundedRectangle(width=inset.width + 0.4, height=inset.height + 0.3, corner_radius=0.1,
                                   stroke_color=S.YELLOW, stroke_width=2).set_fill(S.BG, 0.95)
            insc = VGroup(ibg, inset.move_to(ibg)).move_to([2.7, -2.5, 0])
            tag = evidence_tag("notes", "monitoring.md", SZ).move_to([2.7, -3.35, 0])
            self.play(FadeIn(insc, shift=UP * 0.1), FadeIn(tag), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.remove(clock)
        clock_static = clock_text()
        self.add(clock_static)
        self.play(FadeOut(VGroup(det, dname, st_word, tray, ibx, ibl, a1, a2, btn, btl, cnt, clock_frame,
                                 clock_static, utc, itself, conf, insc, tag)), run_time=0.6)

        # ------------------------------------------------------------ 2: the fourth alarm
        beam = Line([-6.4, 2.8, 0], [6.4, 2.8, 0], color=S.GREY_DARK, stroke_width=6)
        ours = VGroup()
        for x in (-5.4, -4.4, -3.4):
            d = smoke_detector(None, "OK", radius=0.32).move_to([x, 2.15, 0])
            ours.add(VGroup(Line([x, 2.47, 0], [x, 2.8, 0], color=AWS_C, stroke_width=2), d))
        ours_l = sans("ours: 3", SZ, AWS_C).next_to(ours, RIGHT, buff=0.25)
        ibx2 = inbox_glyph(None).move_to([-4.4, 0.25, 0])
        ours_wires = VGroup(*[Line(o[1].get_bottom(), ibx2.get_top() + UP * 0.05, color=S.WHITE, stroke_width=1.5,
                                   stroke_opacity=0.6) for o in ours])
        ours_wires.set_z_index(-1)
        with self.voiceover(SAY[1]) as vo:
            self.play(Create(beam), FadeIn(ours), FadeIn(ours_l), FadeIn(ibx2), Create(ours_wires), run_time=0.8)
            vo.wait_until("Express Mode built")
            sq = square_detector().move_to([2.2, 4.6, 0])
            sq_wire = Line([2.2, 2.8, 0], [2.2, 2.6, 0], color=AWS_C, stroke_width=2)
            self.play(sq.animate.move_to([2.2, 2.1, 0]), run_time=0.7, rate_func=rush_into)
            self.play(Create(sq_wire), run_time=0.2)
            nm = mono(ROLLBACK_ALARM, SZ, AWS_C).move_to([2.2, 1.35, 0])
            built = sans("Express built this one", SZ, S.WHITE).next_to(sq, RIGHT, buff=0.25).shift(UP * 0.32)
            rule = VGroup(serif("> 1 % of requests fail", 24, S.WHITE),
                          serif("in 2 of 3 one-minute windows", 24, S.WHITE)).arrange(DOWN, buff=0.06)
            rule.move_to([2.2, 0.5, 0])
            self.play(FadeIn(nm), FadeIn(built), FadeIn(rule), run_time=0.6)
            # the canary track with the UNDO lever
            track = Line([-1.6, -1.3, 0], [5.2, -1.3, 0], color=S.GREY, stroke_width=4)
            tl = sans("canary track (E8)", SZ, S.GREY).next_to(track, DOWN, buff=0.1).align_to(track, LEFT)
            pivot = Dot([6.0, -1.3, 0], radius=0.09, color=S.WHITE)
            stick = Line([6.0, -1.3, 0], [6.35, -0.6, 0], color=S.WHITE, stroke_width=6)
            knob = Dot(stick.get_end(), radius=0.12, color=ERR_C)
            lever = VGroup(stick, knob)
            undo = mono("UNDO", 22, ERR_C).next_to(pivot, DOWN, buff=0.12)
            wire = VMobject(stroke_color=AWS_C, stroke_width=2.5).set_points_as_corners(
                [sq.get_right(), [6.05, 2.1, 0], [6.05, -0.25, 0]])
            self.play(Create(track), FadeIn(tl), FadeIn(pivot), FadeIn(lever), FadeIn(undo), Create(wire), run_time=0.8)
            vo.wait_until("It rolled back")
            dep = blue_box("new deploy").move_to([-0.6, -0.8, 0])
            self.play(FadeIn(dep), run_time=0.3)
            self.play(dep.animate.move_to([2.8, -0.8, 0]), run_time=0.9)
            self.play(sq.body.animate.set_fill(ERR_C, 0.4), Transform(sq[2][0], sq[2][0].copy().set_opacity(0.2)),
                      Transform(sq[2][1], sq[2][1].copy().set_opacity(1)), run_time=0.4)
            spark = Dot(sq.get_right(), radius=0.08, color=ERR_C)
            self.play(MoveAlongPath(spark, wire), run_time=0.8, rate_func=linear)
            self.play(FadeOut(spark), Rotate(lever, angle=1.0, about_point=pivot.get_center()), run_time=0.4)
            self.play(dep.animate.move_to([-0.6, -0.8, 0]).set_opacity(0.35), run_time=0.8)
            ev = VGroup(mono("11-12 00:25 UTC: rolled back a deploy", SZ, ERR_C)).move_to([2.2, -2.25, 0])
            self.play(FadeIn(ev), run_time=0.4)
            vo.wait_until("and a retry")
            self.play(Rotate(lever, angle=-1.0, about_point=pivot.get_center()), sq.body.animate.set_fill(AWS_C, 0.12),
                      Transform(sq[2][0], sq[2][0].copy().set_opacity(1)),
                      Transform(sq[2][1], sq[2][1].copy().set_opacity(0.2)), FadeOut(dep), run_time=0.4)
            dep2 = blue_box("retry").move_to([-0.6, -0.8, 0])
            self.play(FadeIn(dep2), run_time=0.2)
            self.play(dep2.animate.move_to([3.6, -0.8, 0]), run_time=0.9)
            ok2 = mark_ok(0.28).next_to(dep2, RIGHT, buff=0.15)
            ev2 = mono("00:33: retry went through", SZ, OK_C).next_to(ev, DOWN, buff=0.12)
            self.play(Create(ok2), FadeIn(ev2), run_time=0.5)
            vo.wait_until("The runbook warns")
            warn = VGroup(serif("malformed test calls", 24, S.GREY), serif("can trip it and undo", 24, S.GREY),
                          serif("a good deploy", 24, S.GREY), mono("README.md:390", SZ, S.GREY)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([-4.5, -2.1, 0])
            self.play(FadeIn(warn, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Either way")
            no_path = DashedVMobject(VMobject().set_points_as_corners(
                [sq.get_left(), [-1.6, 2.1, 0], [-3.5, 0.55, 0]]), num_dashes=30).set_stroke(S.GREY, 2.5)
            x = no_mark(0.4).move_to([-2.4, 1.45, 0])
            noe = sans("no e-mail", SZ, ERR_C).next_to(x, DOWN, buff=0.12).shift(RIGHT * 0.35)
            self.play(Create(no_path), run_time=0.6)
            self.play(Create(x), FadeIn(noe), run_time=0.4)
            vo.wait_until("Ours are the ones")
            envs = VGroup(*[envelope(0.4, 0.27).move_to(o[1].get_bottom()) for o in ours])
            self.play(LaggedStart(*[e.animate.move_to(ibx2.box.get_center()) for e in envs], lag_ratio=0.2),
                      run_time=1.0)
            self.play(FadeOut(envs), Indicate(ibx2, color=S.WHITE), Indicate(ours, color=S.WHITE), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(beam, ours, ours_l, ibx2, ours_wires, sq, sq_wire, nm, built, rule, track, tl,
                                 pivot, lever, undo, wire, ev, ev2, dep2, ok2, warn, no_path, x, noe)), run_time=0.6)

        # ------------------------------------------------------------ 3: ponder setup — the task dies
        alb = aws_box("load balancer", None, width=2.4).move_to([-4.3, -0.9, 0])
        task = big_label(fargate_task("retrieve", width=2.2, height=0.95)).move_to([0.0, -1.0, 0])
        hop = Arrow(alb.get_right(), task.get_left(), buff=0.12, color=S.PINK, stroke_width=3)
        caller = Arrow([-6.5, -0.9, 0], alb.get_left(), buff=0.05, color=S.YELLOW, stroke_width=3)
        dets = VGroup()
        for i, x in enumerate((2.6, 4.0, 5.4)):
            d = smoke_detector(None, "OK", radius=0.4).move_to([x, 1.6, 0])
            w = mono("OK", 22, S.WHITE).next_to(d, DOWN, buff=0.1)
            lab = mono(["5xx", "fallbacks", "p95"][i], SZ, AWS_C).next_to(d, UP, buff=0.1)
            dets.add(VGroup(d, w, lab))
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(alb), FadeIn(task), GrowArrow(hop), GrowArrow(caller), FadeIn(dets), run_time=0.7)
            dead = DashedVMobject(RoundedRectangle(width=task.box.width, height=task.box.height, corner_radius=0.14,
                                                   stroke_color=ERR_C, stroke_width=3), num_dashes=40).move_to(task.box)
            deadl = sans("task dead", SZ, ERR_C).move_to(task.box)
            self.play(FadeOut(task.box), FadeIn(dead), FadeIn(deadl), hop.animate.set_opacity(0.25), run_time=0.6)
            balloon = VGroup(RoundedRectangle(width=1.2, height=0.6, corner_radius=0.25, stroke_color=ERR_C,
                                              stroke_width=3).set_fill(ERR_C, 0.15), mono("503", 26, ERR_C))
            balloon[1].move_to(balloon[0])
            balloon.next_to(alb, UP, buff=0.3).shift(RIGHT * 0.6)
            self.play(FadeIn(balloon, shift=UP * 0.15), run_time=0.4)
            for d in dets:
                self.play(Indicate(d, color=S.WHITE, scale_factor=1.1), run_time=0.35)
            self.wait(max(0.1, vo.remaining() - 0.1))
        card = pause_and_ponder(self, "The task dies. The load balancer answers 503 itself.\n"
                                      "Which of our three alarms fires?", seconds=8)

        # ------------------------------------------------------------ 4: the answer
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(card), FadeOut(dets), run_time=0.5)
            lines = [VGroup(serif("Probably none of ours.", 28, S.WHITE)),
                     VGroup(mono("5xx", 22, AWS_C), serif("counts errors the container returned: it is silent", 24)
                            ).arrange(RIGHT, buff=0.15),
                     VGroup(mono("fallbacks, p95", 22, AWS_C), serif("no data, and no data reads as fine", 24)
                            ).arrange(RIGHT, buff=0.15),
                     VGroup(serif("the load balancer's own 503s:", 24), mono("HTTPCode_ELB_5XX_Count", 22, ERR_C),
                            serif("nobody watched", 24)).arrange(RIGHT, buff=0.15)]
            body = VGroup(*lines).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            if body.width > 11.6:
                body.scale_to_fit_width(11.6)
            bg = RoundedRectangle(width=12.4, height=body.height + 0.45, corner_radius=0.12, stroke_color=GUESS_C,
                                  stroke_width=2).set_fill(S.BG, 0.96)
            bg.move_to([0, 1.65, 0])
            body.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.3)
            itag = inferred("settle: A15", SZ).next_to(bg.get_corner(UR), DL, buff=0.15)
            self.play(FadeIn(bg), FadeIn(lines[0]), FadeIn(itag), run_time=0.5)
            for ln, anc in zip(lines[1:], ["The error alarm counts", "The fallback and latency", "The load balancer's own"]):
                vo.wait_until(anc)
                self.play(FadeIn(ln, shift=RIGHT * 0.15), run_time=0.5)
            vo.wait_until("Something does notice")
            ecs = VGroup(person(None, 0.6), sans("ECS", 22, S.WHITE)).arrange(DOWN, buff=0.08).move_to([4.2, -0.9, 0])
            self.play(FadeIn(ecs), run_time=0.4)
            look = Arrow(ecs.get_left(), task.get_right(), buff=0.15, color=S.WHITE, stroke_width=3)
            self.play(GrowArrow(look), run_time=0.4)
            newt = blue_box("retrieve", "new task", width=task.box.width, height=task.box.height).move_to(task.box)
            dc = mono("desired count 1", SZ, S.WHITE).next_to(ecs, DOWN, buff=0.15)
            self.play(FadeOut(dead), FadeOut(deadl), FadeIn(newt), FadeIn(dc), hop.animate.set_opacity(1), run_time=0.7)
            vo.wait_until("In between")
            band = Line([-5.0, -2.7, 0], [5.0, -2.7, 0], color=S.GREY, stroke_width=3)
            gap = Line([-1.4, -2.7, 0], [1.4, -2.7, 0], color=ERR_C, stroke_width=14)
            marks = VGroup(mono("503", SZ, ERR_C).move_to([-0.8, -2.35, 0]), mono("503", SZ, ERR_C).move_to([0, -2.35, 0]),
                           mono("503", SZ, ERR_C).move_to([0.8, -2.35, 0]))
            gl = VGroup(sans("task dies", SZ, S.GREY).move_to([-2.4, -2.38, 0]),
                        sans("new task", SZ, S.GREY).move_to([2.4, -2.38, 0]))
            unrec = serif("a few minutes of 503s: unrecorded by our alarms", 24, ERR_C).move_to([0, -3.2, 0])
            self.play(Create(band), FadeIn(gl), run_time=0.4)
            self.play(Create(gap), LaggedStart(*[FadeIn(m, shift=DOWN * 0.1) for m in marks], lag_ratio=0.3),
                      run_time=0.9)
            self.play(FadeIn(unrec), FadeOut(balloon), run_time=0.5)
            self.wait(max(0.1, vo.remaining() + 0.6))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
