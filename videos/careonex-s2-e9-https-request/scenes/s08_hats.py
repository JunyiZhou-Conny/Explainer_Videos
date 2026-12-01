"""S08 · Three hats, one start-up (ThreeHats).

1. Part-2 title card; express-service.json's three role lines (READ IN CODE); the names lift off into three WHITE
   hats on pegs; a robot (not a person) wears them; the UTC timeline 11-11 23:04 | 11-12 03:46 → 03:56.
2. Infrastructure hat (ecs.amazonaws.com) drops on the ORANGE "ECS" robot at 23:04:41, which builds the desk, the
   clipboard, the door lists, the scaling rule 1/1 and the rollback alarm.
3. Execution hat (ecs-tasks.amazonaws.com) on the "ECS agent" at 03:47:01; its four Sids light as it works: login
   slip, GREEN slabs into the box, the key from the locker onto the box wall, stdout pipe into the log book.
4. The box lights up: "cross-encoder reranker loaded … load_ms=4452" (11-11 figure, TEAM NOTES); clipboard GREEN.
5. Task hat settles on the box; first lookup: three PINK envelopes wearing the hat (STS, S3, Bedrock); later only
   Bedrock (the first two remembered, lru_cache).
6. config.py:21-24 (no profile, no key); boto3's fixed search order: on the laptop it stops at ~/.aws (SSO badge),
   in the task at the container credentials address (PURPLE INFERRED).
7. The brims: trust padlocks and the account condition; another account's ECS can't take our hat; PassRole (E5).
8. Footnote (task hat may read ac215/* secrets, never used — MEASURED grep); L14: the key = who may call, the task
   hat = what the service may do. PONDER P4.
9. Answer: the agent is refused at the locker, the new box never lights, the old row stays (E8); with no old task
   the desk's HTML 503 (PURPLE). The failure belongs to the execution hat.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ACCOUNT, AWS_BOX_C, CONT_C, ERR_C, EXEC_SIDS, GUESS_C, HAT_C, HATS, KEY_C, LAPTOP_C, LAYER_C,
                    NARRATION, OK_C, PORT_C, PRIVATE_IP, QUESTION_C, SECRET_NAME, SERVER_KEY_VAR, TRUST_CONDITION,
                    aws_box, chip, dashed_outline, evidence_tag, inferred, mark_bad, mark_ok, mono, padlock,
                    pause_and_ponder, sans, serif, status_badge, text_panel)

SAY = NARRATION["S08"]
TL_Y = -3.05


# ------------------------------------------------------------------ local helpers
def boxed(mob, color: str, buff: float = 0.18, fill: float = 0.95, sw: float = 2) -> VGroup:
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=0.1,
                         stroke_color=color, stroke_width=sw).set_fill(S.BG, fill).move_to(mob)
    return VGroup(r, mob)


def big_hat(size: float = 0.9, color: str = HAT_C) -> VGroup:
    brim = Line([-size * 0.62, 0, 0], [size * 0.62, 0, 0], color=color, stroke_width=5)
    crown = RoundedRectangle(width=size * 0.72, height=size * 0.5, corner_radius=size * 0.12, stroke_color=color,
                             stroke_width=4).set_fill(color, 0.15)
    crown.next_to(brim, UP, buff=0)
    band = Line(crown.get_corner(DL) + UP * size * 0.1, crown.get_corner(DR) + UP * size * 0.1, color=color,
                stroke_width=2)
    g = VGroup(brim, crown, band)
    g.brim, g.crown = brim, crown
    return g


def hat_row(lit: int | None) -> VGroup:
    """Part 2's tracker row: three small hats with 20 pt names; `lit` PINK-backed."""
    items = []
    for i, (short, _, _) in enumerate(HATS):
        g = VGroup(big_hat(0.32), sans(short, 20, HAT_C if lit == i else S.GREY)).arrange(RIGHT, buff=0.12)
        bg = RoundedRectangle(width=g.width + 0.25, height=g.height + 0.16, corner_radius=0.08,
                              stroke_color=PORT_C if lit == i else S.GREY_DARK, stroke_width=1.5)
        bg.set_fill(PORT_C, 0.25 if lit == i else 0.0).move_to(g)
        items.append(VGroup(bg, g))
    row = VGroup(*items).arrange(RIGHT, buff=0.35)
    lab = sans("who is it?", 20, S.GREY)
    return VGroup(lab, row).arrange(RIGHT, buff=0.3).move_to([0, 3.25, 0])


def robot(label: str, color: str = AWS_BOX_C, s: float = 1.0) -> VGroup:
    head = RoundedRectangle(width=0.95 * s, height=0.65 * s, corner_radius=0.1, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.15)
    eyes = VGroup(Dot(radius=0.07 * s, color=color), Dot(radius=0.07 * s, color=color)).arrange(RIGHT, buff=0.25 * s)
    eyes.move_to(head)
    body = RoundedRectangle(width=1.2 * s, height=0.85 * s, corner_radius=0.1, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.08)
    body.next_to(head, DOWN, buff=0.08)
    arms = VGroup(Line(body.get_left() + UP * 0.15, body.get_left() + LEFT * 0.3 * s + DOWN * 0.2,
                       color=color, stroke_width=3),
                  Line(body.get_right() + UP * 0.15, body.get_right() + RIGHT * 0.3 * s + DOWN * 0.2,
                       color=color, stroke_width=3))
    lab = sans(label, 20, color).next_to(body, DOWN, buff=0.1)
    g = VGroup(head, eyes, body, arms, lab)
    g.head, g.body, g.lab = head, body, lab
    return g


def timeline() -> VGroup:
    """UTC timeline: 11-11 23:04 | 11-12 03:46 → 03:56. .x[label] gives tick x; .marker."""
    seg1 = Line([-6.2, TL_Y, 0], [-2.2, TL_Y, 0], color=S.GREY, stroke_width=3)
    gap = DashedLine([-2.1, TL_Y, 0], [-1.1, TL_Y, 0], color=S.GREY_DARK, stroke_width=2)
    seg2 = Line([-1.0, TL_Y, 0], [6.2, TL_Y, 0], color=S.GREY, stroke_width=3)
    l1 = sans("UTC 11-11 · 23:04", 20, S.GREY).move_to([-4.2, TL_Y - 0.3, 0])
    l2 = sans("UTC 11-12 · 03:46 → 03:56 · then the lookups", 20, S.GREY).move_to([2.6, TL_Y - 0.3, 0])
    g = VGroup(seg1, gap, seg2, l1, l2)
    g.x = {"23:04:41": -4.2, "03:47:01": 0.2, "lookup": 4.6}
    marker = Triangle(color=QUESTION_C).set_fill(QUESTION_C, 1).scale(0.1).rotate(PI).move_to([-6.0, TL_Y + 0.2, 0])
    g.marker = marker
    return g


def tick_at(tl: VGroup, key: str, text: str) -> VGroup:
    x = tl.x[key]
    return VGroup(Line([x, TL_Y - 0.08, 0], [x, TL_Y + 0.08, 0], color=QUESTION_C, stroke_width=3),
                  mono(text, 20, QUESTION_C).move_to([x, TL_Y + 0.42, 0]))


def hat_info(name: str, trust: str, pos) -> VGroup:
    n = mono(name, 20, HAT_C)
    t = VGroup(padlock(0.24), mono(trust, 20, S.GREY)).arrange(RIGHT, buff=0.12)
    g = VGroup(n, t).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    g.move_to(pos, aligned_edge=LEFT)
    return g


def mini_env(color: str = PORT_C, with_hat: bool = True) -> VGroup:
    body = Rectangle(width=0.5, height=0.32, stroke_color=color, stroke_width=2.5).set_fill(color, 0.2)
    flap = Polygon(body.get_corner(UL), body.get_center() + DOWN * 0.04, body.get_corner(UR), stroke_color=color,
                   stroke_width=2)
    g = VGroup(body, flap)
    if with_hat:
        g.add(big_hat(0.3).next_to(body, UP, buff=0.0))
    return g.set_z_index(6)


def key_icon(s: float = 0.45) -> VGroup:
    ring = Circle(radius=s * 0.22, stroke_color=KEY_C, stroke_width=3)
    shaft = Line(ring.get_right(), ring.get_right() + RIGHT * s * 0.7, color=KEY_C, stroke_width=3)
    t1 = Line(shaft.get_end(), shaft.get_end() + DOWN * s * 0.18, color=KEY_C, stroke_width=3)
    t2 = Line(shaft.get_end() + LEFT * s * 0.2, shaft.get_end() + LEFT * s * 0.2 + DOWN * s * 0.14, color=KEY_C,
              stroke_width=3)
    return VGroup(ring, shaft, t1, t2)


def locker_box(w: float = 2.4, h: float = 1.2) -> VGroup:
    box = RoundedRectangle(width=w, height=h, corner_radius=0.08, stroke_color=AWS_BOX_C,
                           stroke_width=3).set_fill(AWS_BOX_C, 0.08)
    lock = padlock(0.34).move_to(box.get_center() + UP * 0.2)
    lab = mono(SECRET_NAME, 20, S.WHITE).next_to(lock, DOWN, buff=0.12)
    if lab.width > w - 0.15:
        box.stretch_to_fit_width(lab.width + 0.3)
    tag = sans("Secrets Manager locker", 20, AWS_BOX_C).next_to(box, UP, buff=0.06)
    g = VGroup(box, lock, lab, tag)
    g.box, g.lock = box, lock
    return g


def task_box(dim: bool = True, w: float = 2.6, h: float = 1.5, label: str = "retrieve") -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=CONT_C if not dim else S.GREY,
                         stroke_width=2.5).set_fill(CONT_C, 0.05 if dim else 0.3)
    lab = mono(label, 22, S.GREY if dim else S.WHITE).move_to(r.get_top() + DOWN * 0.28)
    out = dashed_outline(r, AWS_BOX_C, buff=0.15)
    g = VGroup(out, r, lab)
    g.frame, g.label, g.outline = r, lab, out
    return g


def light_up(tb: VGroup):
    return AnimationGroup(tb.frame.animate.set_stroke(CONT_C).set_fill(CONT_C, 0.3), tb.label.animate.set_color(S.WHITE))


class ThreeHats(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- part 2 title; three roles → three hats
        with self.voiceover(SAY[0]) as vo:
            pt = sans("PART 2", 26, S.GREY)
            tt = serif("Who is allowed, and as whom", 44, S.WHITE)
            title = VGroup(pt, tt).arrange(DOWN, buff=0.25)
            self.play(FadeIn(title, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("Our express service JSON")
            self.play(FadeOut(title), run_time=0.4)
            lines = ['"infrastructureRoleArn": "…/AC215-EcsInfrastructureRoleForExpress",',
                     '"executionRoleArn": "…/AC215-EcsTaskExecutionRole",',
                     '"taskRoleArn": "…/AC215-EcsTaskRole",']
            panel = text_panel(lines, size=20).move_to([0, 2.0, 0])
            ptag = VGroup(evidence_tag("code"), serif("express-service.json, lines 3–5 · … = arn:aws:iam::"
                                                      f"{ACCOUNT}:role", 20, S.GREY)).arrange(RIGHT, buff=0.15)
            ptag.next_to(panel, DOWN, buff=0.15)
            self.play(FadeIn(panel), FadeIn(ptag), run_time=0.7)
            vo.wait_until("and now we can see why")
            rail = Line([-5.6, 0.1, 0], [5.6, 0.1, 0], color=S.GREY, stroke_width=4)
            xs = [-4.0, 0.0, 4.0]
            pegs = VGroup(*[Dot([x, 0.1, 0], radius=0.07, color=S.GREY) for x in xs])
            hats = VGroup(*[big_hat(0.9).move_to([x, -0.35, 0]) for x in xs])
            hl = VGroup(*[sans(HATS[i][0], 24, HAT_C).next_to(hats[i], DOWN, buff=0.15) for i in range(3)])
            self.play(Create(rail), FadeIn(pegs), run_time=0.5)
            names = [r.copy() for r in panel.rows]
            self.play(*[ReplacementTransform(names[i], hats[i]) for i in range(3)], run_time=1.3)
            self.play(LaggedStart(*[FadeIn(h, shift=UP * 0.1) for h in hl], lag_ratio=0.2), run_time=0.7)
            vo.wait_until("Each role is a hat")
            self.play(LaggedStart(*[Indicate(h, color=HAT_C, scale_factor=1.15) for h in hats], lag_ratio=0.2),
                      run_time=1.0)
            vo.wait_until("a machine, not a person")
            pers = VGroup(Circle(radius=0.15, stroke_color=S.GREY, stroke_width=3),
                          Arc(radius=0.28, start_angle=0, angle=PI, stroke_color=S.GREY, stroke_width=3))
            pers[1].next_to(pers[0], DOWN, buff=0.03)
            pers.move_to([-1.6, -1.9, 0])
            px = mark_bad(0.5).move_to(pers)
            rb = robot("a machine", AWS_BOX_C, 0.6).move_to([1.4, -1.9, 0])
            self.play(FadeIn(pers), FadeIn(rb), run_time=0.4)
            self.play(Create(px), Indicate(rb, color=AWS_BOX_C), run_time=0.6)
            vo.wait_until("And each is worn")
            tl = timeline()
            self.play(FadeOut(VGroup(pers, px, rb)), Create(VGroup(tl[0], tl[2])), Create(tl[1]),
                      FadeIn(tl[3]), FadeIn(tl[4]), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- infrastructure hat builds the desk
        with self.voiceover(SAY[1]) as vo:
            row = hat_row(0)
            self.play(FadeOut(panel), FadeOut(ptag), FadeOut(rail), FadeOut(pegs), FadeOut(hl[1:]),
                      FadeOut(hats[1:]), FadeIn(row), FadeIn(tl.marker), run_time=0.7)
            ecs = robot("ECS", AWS_BOX_C).move_to([-4.6, -1.1, 0])
            info = hat_info(HATS[0][1], HATS[0][2], [-6.2, 2.15, 0])
            crown = serif("crown: AWS managed policy for Express", 20, S.GREY).next_to(info, DOWN, buff=0.12)
            crown.align_to(info, LEFT)
            self.play(FadeIn(ecs), FadeOut(hl[0]), hats[0].animate.move_to(ecs.head.get_top() + UP * 1.3),
                      run_time=0.7)
            vo.wait_until("ECS itself wears it")
            self.play(hats[0].animate.move_to(ecs.head.get_top() + UP * 0.22), rate_func=rate_functions.ease_in_quad,
                      run_time=0.6)
            self.play(FadeIn(info), FadeIn(crown), Wiggle(ecs, scale_value=1.05, n_wiggles=3), run_time=0.8)
            whole1 = VGroup(ecs, hats[0])
            vo.wait_until("On November eleventh")
            t1 = tick_at(tl, "23:04:41", "23:04:41")
            self.play(tl.marker.animate.set_x(tl.x["23:04:41"]), FadeIn(t1), run_time=0.8)
            vo.wait_until("it built the load balancer")
            desk = VGroup(RoundedRectangle(width=2.3, height=0.8, corner_radius=0.08, stroke_color=AWS_BOX_C,
                                           stroke_width=2.5).set_fill(AWS_BOX_C, 0.1), sans("load balancer", 20))
            cb = VGroup(RoundedRectangle(width=2.3, height=0.8, corner_radius=0.08, stroke_color=AWS_BOX_C,
                                         stroke_width=2.5).set_fill(AWS_BOX_C, 0.05), sans("target group", 20))
            dl = VGroup(RoundedRectangle(width=2.3, height=0.8, corner_radius=0.08, stroke_color=S.WHITE,
                                         stroke_width=2).set_fill(S.BG, 1), sans("door lists A + B", 20))
            dial_c = Circle(radius=0.32, stroke_color=AWS_BOX_C, stroke_width=3)
            dial = VGroup(dial_c, Line(dial_c.get_center(), dial_c.get_center() + UP * 0.25, color=AWS_BOX_C,
                                       stroke_width=3),
                          mono("1/1", 20, S.WHITE).next_to(dial_c, RIGHT, buff=0.12),
                          sans("scaling rule", 20, AWS_BOX_C))
            dial[3].next_to(VGroup(dial[0], dial[2]), DOWN, buff=0.08)
            alarm_d = Circle(radius=0.3, stroke_color=AWS_BOX_C, stroke_width=3).set_fill(AWS_BOX_C, 0.15)
            alarm = VGroup(alarm_d, Circle(radius=0.16, stroke_color=AWS_BOX_C, stroke_width=1.5),
                           Dot(radius=0.05, color=S.GREY), sans("rollback alarm", 20, AWS_BOX_C))
            alarm[3].next_to(alarm_d, DOWN, buff=0.08)
            for g in (desk, cb, dl):
                g[1].move_to(g[0])
            built = [desk, cb, dl, dial, alarm]
            pos = [[-0.4, 1.0, 0], [2.2, 1.0, 0], [4.8, 1.0, 0], [0.9, -1.0, 0], [3.9, -1.0, 0]]
            dl[0].stretch_to_fit_width(2.5)
            src = ecs.body.get_right()
            anims = []
            for g, p in zip(built, pos):
                g.move_to(p)
                beam = Line(src, g.get_left(), color=AWS_BOX_C, stroke_width=2, stroke_opacity=0.6)
                anims.append(Succession(Create(beam, run_time=0.3), AnimationGroup(FadeIn(g, scale=0.6),
                                                                                    FadeOut(beam), run_time=0.4)))
            self.play(LaggedStart(*anims, lag_ratio=0.45), run_time=4.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- execution hat: four jobs before our code
        with self.voiceover(SAY[2]) as vo:
            row2 = hat_row(1)
            self.play(FadeOut(VGroup(*built, info, crown, whole1)), ReplacementTransform(row, row2), run_time=0.6)
            row = row2
            agent = robot("ECS agent", AWS_BOX_C).move_to([-5.4, -1.0, 0])
            h2 = big_hat(0.9).move_to(agent.head.get_top() + UP * 1.3)
            info = hat_info(HATS[1][1], HATS[1][2], [-6.2, 2.15, 0])
            self.play(FadeIn(agent), FadeIn(h2), run_time=0.5)
            vo.wait_until("The ECS agent that starts our box")
            self.play(h2.animate.move_to(agent.head.get_top() + UP * 0.22), FadeIn(info), run_time=0.7)
            sids = VGroup(*[chip(s, S.GREY_DARK, size=20, fill=0.05) for s in EXEC_SIDS]).arrange(RIGHT, buff=0.2)
            sids.move_to([0.6, 1.5, 0])
            sids_t = VGroup(evidence_tag("code"), serif("its four permissions", 20, S.GREY)
                            ).arrange(RIGHT, buff=0.15).next_to(sids, DOWN, buff=0.1).align_to(sids, LEFT)
            self.play(FadeIn(sids), FadeIn(sids_t), run_time=0.6)
            shelf = VGroup(Line([-1.1, 0, 0], [1.1, 0, 0], color=S.GREY, stroke_width=4),
                           mono("ac215-retrieve", 20, LAYER_C))
            slabs = VGroup(*[Rectangle(width=1.3, height=0.16, stroke_color=LAYER_C, stroke_width=1.5)
                             .set_fill(LAYER_C, 0.5) for _ in range(3)]).arrange(UP, buff=0.04)
            slabs.next_to(shelf[0], UP, buff=0.02)
            shelf[1].next_to(shelf[0], DOWN, buff=0.08)
            ecr = VGroup(shelf, slabs, sans("ECR image shelf", 20, AWS_BOX_C).next_to(slabs, UP, buff=0.08))
            ecr.move_to([-2.6, -0.35, 0])
            lk = locker_box().move_to([0.3, -1.55, 0])
            tb = task_box().move_to([3.6, -0.3, 0])
            logb = VGroup(RoundedRectangle(width=1.5, height=1.0, corner_radius=0.06, stroke_color=AWS_BOX_C,
                                           stroke_width=2.5).set_fill(AWS_BOX_C, 0.08),
                          sans("log book", 20, AWS_BOX_C))
            logb[1].move_to(logb[0])
            logb.move_to([5.55, -2.0, 0])
            self.play(FadeIn(ecr), FadeIn(lk), FadeIn(tb), FadeIn(logb), run_time=0.6)
            vo.wait_until("At three forty-seven")
            t2 = tick_at(tl, "03:47:01", "03:47:01")
            self.play(tl.marker.animate.set_x(tl.x["03:47:01"]), FadeIn(t2), run_time=0.8)

            def light(i):
                return sids[i].bg.animate.set_stroke(QUESTION_C).set_fill(QUESTION_C, 0.25)

            vo.wait_until("it logged in to the image shelf")
            slip = VGroup(Rectangle(width=0.75, height=0.42, stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 1),
                          sans("login", 20, S.WHITE))
            slip[1].move_to(slip[0])
            slip.next_to(agent.body, RIGHT, buff=0.1)
            self.play(light(0), FadeIn(slip), run_time=0.4)
            self.play(slip.animate.next_to(ecr, LEFT, buff=0.1), run_time=0.6)
            self.play(FadeOut(slip), run_time=0.2)
            vo.wait_until("pulled our image")
            self.play(light(1), run_time=0.3)
            copies = slabs.copy()
            self.play(copies.animate.scale(0.8).move_to(tb.frame.get_center() + DOWN * 0.25 + LEFT * 0.5), run_time=1.0)
            vo.wait_until("fetched the secret")
            whole2 = VGroup(agent, h2)
            home = whole2.get_center()
            self.play(light(2), whole2.animate.move_to(lk.get_left() + LEFT * 1.0 + UP * 0.25), run_time=0.8)
            ky = key_icon().move_to(lk.box.get_center()).set_z_index(6)
            self.play(FadeIn(ky, scale=0.5), Indicate(lk.lock, color=HAT_C), run_time=0.5)
            self.play(ky.animate.move_to(tb.frame.get_right() + LEFT * 0.6 + DOWN * 0.3), run_time=1.0)
            envn = mono(SERVER_KEY_VAR, 20, KEY_C).next_to(tb.outline, UP, buff=0.1).align_to(tb.outline, RIGHT)
            self.play(FadeIn(envn), whole2.animate.move_to(home), run_time=0.6)
            vo.wait_until("and connected our printed output")
            self.play(light(3), run_time=0.3)
            pipe = VMobject().set_points_as_corners([tb.outline.get_bottom(), [tb.outline.get_bottom()[0], -1.9, 0],
                                                     logb[0].get_left()]).set_stroke(S.GREY, 4)
            self.play(Create(pipe), run_time=0.7)
            vo.wait_until("All of that happens")
            bef = boxed(serif("all before our code runs", 22, QUESTION_C), QUESTION_C, buff=0.12)
            bef.next_to(tb.outline, UP, buff=0.55).shift(LEFT * 0.4)
            self.play(FadeIn(bef, shift=DOWN * 0.1), Indicate(tb.label, color=S.GREY), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the box lights up
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(whole2, ecr, lk, sids, sids_t, info, bef, pipe, logb)), run_time=0.5)
            stage = VGroup(tb, copies, ky, envn)
            self.play(stage.animate.move_to([-2.0, 0.3, 0]), run_time=0.6)
            self.play(light_up(tb), Flash(tb.frame, color=CONT_C, flash_radius=1.6), run_time=0.8)
            py = sans("our Python starts", 22, CONT_C).next_to(tb.outline, DOWN, buff=0.15)
            self.play(FadeIn(py), run_time=0.3)
            vo.wait_until("On the first night")
            logl = text_panel(["cross-encoder reranker loaded … load_ms=4452"], size=20).move_to([-1.2, -1.55, 0])
            line_txt = logl.rows[0]
            self.play(FadeIn(logl.bg), AddTextLetterByLetter(line_txt), run_time=1.6)
            figc = VGroup(chip("11-11 figure", S.GREY, size=20, mono_font=False), evidence_tag("notes")
                          ).arrange(RIGHT, buff=0.15).next_to(logl, DOWN, buff=0.12).align_to(logl, LEFT)
            self.play(FadeIn(figc), run_time=0.3)
            vo.wait_until("and then the knocks")
            cbd = VGroup(RoundedRectangle(width=3.6, height=1.1, corner_radius=0.08, stroke_color=AWS_BOX_C,
                                          stroke_width=2.5).set_fill(AWS_BOX_C, 0.06))
            lt = Dot(radius=0.1, color=S.GREY)
            rt = mono(f"task {PRIVATE_IP}:8080", 20, S.WHITE)
            rowc = VGroup(lt, rt).arrange(RIGHT, buff=0.15)
            ct = sans("target group", 20, AWS_BOX_C)
            VGroup(ct, rowc).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to(cbd[0])
            cbd.add(ct, rowc)
            cbd.move_to([4.2, 0.6, 0])
            self.play(FadeIn(cbd), run_time=0.4)
            self.play(lt.animate.set_color(OK_C), Flash(lt, color=OK_C, flash_radius=0.25), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the task hat: three calls, then one
        with self.voiceover(SAY[4]) as vo:
            row2 = hat_row(2)
            self.play(FadeOut(VGroup(logl, figc, cbd, py, copies, envn)), ReplacementTransform(row, row2), run_time=0.5)
            row = row2
            stage = VGroup(tb, ky)
            self.play(stage.animate.move_to([-3.6, -0.4, 0]), run_time=0.6)
            h3 = big_hat(0.9).move_to(tb.outline.get_top() + UP * 1.4)
            info = hat_info(HATS[2][1], HATS[2][2], [-6.2, 2.15, 0])
            self.play(FadeIn(h3), run_time=0.3)
            self.play(h3.animate.move_to(tb.outline.get_top() + UP * 0.25), FadeIn(info), run_time=0.7)
            vo.wait_until("Whenever retrieve calls AWS")
            sts = aws_box("STS", "whose account?", width=3.4, sub_size=20).move_to([4.6, 1.6, 0])
            s3 = aws_box("S3", "knowledge-base.json", width=3.4, sub_size=20).move_to([4.6, 0.1, 0])
            bed = aws_box("Bedrock", "Retrieve: search", width=3.4, sub_size=20).move_to([4.6, -1.4, 0])
            boxes = [sts, s3, bed]
            src = tb.outline.get_right()
            paths = [Line(src, b.frame.get_left() + LEFT * 0.05) for b in boxes]
            lines_ = VGroup(*[DashedLine(p.get_start(), p.get_end(), color=PORT_C, stroke_width=2) for p in paths])
            self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.15), Create(lines_), run_time=0.8)
            signed = boxed(serif("signed with the hat's temporary keys", 20, HAT_C), HAT_C, buff=0.1)
            signed.next_to(tb.outline, DOWN, buff=0.2)
            self.play(FadeIn(signed), run_time=0.4)
            vo.wait_until("On the first lookup")
            t3 = tick_at(tl, "lookup", "first lookup")
            fl = chip("first lookup", QUESTION_C, size=20, mono_font=False).move_to([0.6, 2.2, 0])
            self.play(tl.marker.animate.set_x(tl.x["lookup"]), FadeIn(t3), FadeIn(fl), run_time=0.6)
            for i, anchor in enumerate(["S T S", "S3, to read", "And Bedrock, to search"]):
                vo.wait_until(anchor)
                e = mini_env().move_to(src)
                self.play(FadeIn(e, scale=0.5), run_time=0.15)
                self.play(MoveAlongPath(e, paths[i]), run_time=0.8)
                self.play(FadeOut(e), Indicate(boxes[i].frame, color=AWS_BOX_C, scale_factor=1.04), run_time=0.4)
            vo.wait_until("After that, only Bedrock")
            mem = VGroup(*[chip("remembered", OK_C, size=20, mono_font=False).move_to(paths[i].point_from_proportion(0.55))
                           for i in (0, 1)])
            fl2 = chip("every later lookup", QUESTION_C, size=20, mono_font=False).move_to(fl)
            self.play(FadeIn(mem, scale=0.7), lines_[0].animate.set_stroke(opacity=0.25),
                      lines_[1].animate.set_stroke(opacity=0.25), ReplacementTransform(fl, fl2), run_time=0.6)
            for _ in range(2):
                e = mini_env().move_to(src)
                self.play(FadeIn(e, scale=0.5), run_time=0.1)
                self.play(MoveAlongPath(e, paths[2]), run_time=0.6)
                self.play(FadeOut(e), run_time=0.15)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- same code, different keys
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(sts, s3, bed, lines_, mem, fl2, signed, stage, h3, info)), run_time=0.5)
            code = text_panel(["def session() -> boto3.Session:",
                               "    if mock_mode(): raise RuntimeError(…)",
                               "    return boto3.Session(region_name=REGION)"], size=20).move_to([-1.6, 2.05, 0])
            ctag = VGroup(evidence_tag("code"), serif("config.py · no profile, no key", 20, S.GREY)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(code, RIGHT, buff=0.25)
            hl = SurroundingRectangle(code.rows[2], buff=0.05, color=QUESTION_C, corner_radius=0.04)
            self.play(FadeIn(code), FadeIn(ctag), Create(hl), run_time=0.7)
            order = VGroup(chip("1 · environment", S.GREY_DARK, size=20, mono_font=False),
                           chip("2 · ~/.aws (profile)", S.GREY_DARK, size=20, mono_font=False),
                           chip("3 · container credentials address", S.GREY_DARK, size=20, mono_font=False)
                           ).arrange(RIGHT, buff=0.35).move_to([0, 0.55, 0])
            arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.04, color=S.GREY, stroke_width=2,
                                    max_tip_length_to_length_ratio=0.4) for a, b in zip(order, order[1:])])
            olab = sans("boto3 looks for keys in a fixed order", 20, S.GREY).next_to(order, UP, buff=0.12)
            olab.align_to(order, LEFT)
            # left: laptop with the SSO badge
            lap = RoundedRectangle(width=5.4, height=1.7, corner_radius=0.12, stroke_color=LAPTOP_C,
                                   stroke_width=2.5).move_to([-3.4, -1.3, 0])
            badge = VGroup(RoundedRectangle(width=0.55, height=0.75, corner_radius=0.06, stroke_color=HAT_C,
                                            stroke_width=2.5).set_fill(HAT_C, 0.1),
                           Circle(radius=0.12, stroke_color=HAT_C, stroke_width=2))
            badge[1].move_to(badge[0].get_center() + UP * 0.12)
            clock = VGroup(Circle(radius=0.2, stroke_color=HAT_C, stroke_width=2), sans("8 h", 20, HAT_C))
            clock[1].next_to(clock[0], RIGHT, buff=0.06)
            ltxt = VGroup(sans("laptop", 22, S.GREY), serif("your SSO badge, via the mounted ~/.aws", 20, S.WHITE)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            lgrp = VGroup(badge, clock, ltxt).arrange(RIGHT, buff=0.2).move_to(lap)
            if lgrp.width > 5.2:
                ltxt[1] = serif("your SSO badge\nvia the mounted ~/.aws", 20, S.WHITE)
                ltxt.arrange(DOWN, buff=0.08, aligned_edge=LEFT)
                lgrp.arrange(RIGHT, buff=0.2).move_to(lap)
            self.play(FadeIn(olab), LaggedStart(*[FadeIn(o) for o in order], lag_ratio=0.2), Create(arrows),
                      run_time=0.8)
            vo.wait_until("On the laptop")
            self.play(Create(lap), FadeIn(lgrp), run_time=0.6)
            probe = Dot(radius=0.1, color=QUESTION_C).move_to(order[0].get_top() + UP * 0.1).set_z_index(7)
            self.play(FadeIn(probe), run_time=0.2)
            self.play(probe.animate.move_to(order[1].get_top() + UP * 0.1), run_time=0.6)
            self.play(order[1].bg.animate.set_stroke(HAT_C).set_fill(HAT_C, 0.15),
                      Indicate(badge, color=HAT_C), run_time=0.6)
            link1 = Line(order[1].get_bottom(), lap.get_top(), color=HAT_C, stroke_width=2.5)
            self.play(Create(link1), FadeOut(probe), run_time=0.4)
            vo.wait_until("In AWS there is no laptop")
            tsk = RoundedRectangle(width=5.4, height=1.7, corner_radius=0.12, stroke_color=CONT_C,
                                   stroke_width=2.5).move_to([3.4, -1.3, 0])
            tout = DashedVMobject(tsk.copy().scale(1.04).set_stroke(AWS_BOX_C, 2), num_dashes=50)
            th = big_hat(0.6)
            ttxt = VGroup(sans("task", 22, CONT_C), serif("the hat's keys", 20, S.WHITE),
                          inferred(size=20)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            tgrp = VGroup(th, ttxt).arrange(RIGHT, buff=0.3).move_to(tsk)
            self.play(Create(tsk), Create(tout), FadeIn(tgrp), run_time=0.6)
            same = chip("same code", QUESTION_C, size=20, mono_font=False).next_to(ctag, DOWN, buff=0.1).align_to(ctag, LEFT)
            self.play(FadeIn(same), run_time=0.3)
            vo.wait_until("Boto3 looks for keys")
            probe = Dot(radius=0.1, color=QUESTION_C).move_to(order[0].get_top() + UP * 0.1).set_z_index(7)
            self.play(FadeIn(probe), run_time=0.2)
            self.play(probe.animate.move_to(order[1].get_top() + UP * 0.1), run_time=0.5)
            nop = mark_bad(0.25).next_to(order[1], DOWN, buff=0.05).shift(RIGHT * 0.9)
            self.play(FadeIn(nop), run_time=0.3)
            vo.wait_until("and inside the task")
            self.play(probe.animate.move_to(order[2].get_top() + UP * 0.1), run_time=0.6)
            self.play(order[2].bg.animate.set_stroke(HAT_C).set_fill(HAT_C, 0.15), Indicate(th, color=HAT_C),
                      run_time=0.6)
            link2 = Line(order[2].get_bottom(), tsk.get_top() + RIGHT * 0.6, color=HAT_C, stroke_width=2.5)
            self.play(Create(link2), FadeOut(probe), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- the brims
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(code, ctag, hl, order, arrows, olab, lap, lgrp, link1, tsk, tout, tgrp, same,
                                     nop, link2)), run_time=0.5)
            xs = [-4.3, 0.0, 4.3]
            hats3 = VGroup(*[big_hat(1.0).move_to([x, 1.5, 0]) for x in xs])
            names3 = VGroup(*[sans(HATS[i][0], 22, HAT_C).next_to(hats3[i], UP, buff=0.12) for i in range(3)])
            locks = VGroup(*[padlock(0.3).next_to(hats3[i], DOWN, buff=0.15) for i in range(3)])
            trusts = VGroup(*[mono(HATS[i][2], 20, S.GREY).next_to(locks[i], DOWN, buff=0.1) for i in range(3)])
            self.play(FadeIn(hats3), FadeIn(names3), run_time=0.6)
            vo.wait_until("Look at the brims")
            self.play(LaggedStart(*[FadeIn(l, scale=0.5) for l in locks], lag_ratio=0.2), run_time=0.6)
            vo.wait_until("The builder hat trusts")
            self.play(FadeIn(trusts[0]), Indicate(locks[0], color=AWS_BOX_C), run_time=0.6)
            vo.wait_until("The other two trust")
            self.play(FadeIn(trusts[1]), FadeIn(trusts[2]), Indicate(locks[1], color=AWS_BOX_C),
                      Indicate(locks[2], color=AWS_BOX_C), run_time=0.7)
            vo.wait_until("And every trust names our account")
            cond = chip(TRUST_CONDITION, HAT_C, size=20, fill=0.08).move_to([0, -0.75, 0])
            ties = VGroup(*[Line(cond.get_top(), t.get_bottom() + DOWN * 0.05, color=HAT_C, stroke_width=1.5,
                                 stroke_opacity=0.6) for t in trusts])
            self.play(FadeIn(cond), Create(ties), run_time=0.7)
            other = robot("another account's ECS", S.GREY, 0.6).move_to([4.7, -1.75, 0])
            self.play(FadeIn(other), run_time=0.3)
            reach = Arrow(other.get_top(), cond.get_bottom() + RIGHT * 3.0, buff=0.05, color=ERR_C, stroke_width=3)
            self.play(GrowArrow(reach), run_time=0.5)
            nox = mark_bad(0.35).move_to(reach.get_center())
            self.play(FadeIn(nox, scale=0.5), run_time=0.3)
            vo.wait_until("Who may hand these hats")
            pr = boxed(serif("who may hand these hats to ECS? You — PassRole, see E5", 22, S.WHITE), S.GREY,
                       buff=0.12).move_to([-1.8, -2.05, 0])
            self.play(FadeIn(pr, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 8 ---------------------------------------------------------------- footnote; call vs do
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(VGroup(hats3[:2], names3[:2], locks, trusts, cond, ties, other, reach, nox, pr)),
                      run_time=0.5)
            th = VGroup(hats3[2], names3[2])
            self.play(th.animate.move_to([-5.0, 1.75, 0]), run_time=0.6)
            fn = VGroup(sans("footnote · the task hat may also", 20, S.GREY),
                        serif("read our ac215/* secrets · use the Nova Sonic stream", 22, S.WHITE),
                        VGroup(evidence_tag("measured"), serif("retrieve's code never calls Secrets Manager", 20,
                                                               S.GREY)).arrange(RIGHT, buff=0.15)
                        ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            fn = boxed(fn, S.GREY, buff=0.15).next_to(th, RIGHT, buff=0.4)
            vo.wait_until("One footnote")
            self.play(FadeIn(fn, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("because the execution hat already delivered")
            unused = chip("never used", S.GREY, size=20, mono_font=False).next_to(fn, DOWN, buff=0.1).align_to(fn, RIGHT)
            self.play(FadeIn(unused), run_time=0.3)
            vo.wait_until("This is lecture fourteen's")
            svc = RoundedRectangle(width=2.2, height=1.1, corner_radius=0.1, stroke_color=CONT_C,
                                   stroke_width=2.5).set_fill(CONT_C, 0.25).move_to([0, -0.5, 0])
            svl = mono("retrieve", 22, S.WHITE).move_to(svc)
            ct = VGroup(RoundedRectangle(width=1, height=1, corner_radius=0.08, stroke_color=S.GREY,
                                         stroke_width=1.2),
                        sans("Course version: AC215 L14 · 15:13 · who may call it, and who it runs as", 20, S.GREY))
            ct[0].stretch_to_fit_width(ct[1].width + 0.3).stretch_to_fit_height(ct[1].height + 0.2).move_to(ct[1])
            ct.move_to([0, -1.9, 0])
            self.play(FadeIn(svc), FadeIn(svl), FadeIn(ct), FadeOut(unused), run_time=0.6)
            vo.wait_until("The key decides")
            caller = VGroup(Circle(radius=0.15, stroke_color=S.GREY, stroke_width=3),
                            Arc(radius=0.28, start_angle=0, angle=PI, stroke_color=S.GREY, stroke_width=3))
            caller[1].next_to(caller[0], DOWN, buff=0.03)
            caller.move_to([-5.3, -0.5, 0])
            kk = key_icon(0.5).next_to(caller, RIGHT, buff=0.15)
            inn = Arrow(kk.get_right(), svc.get_left(), buff=0.1, color=PORT_C, stroke_width=3)
            kl = VGroup(sans("the key", 22, KEY_C), serif("who may call", 22, S.WHITE)).arrange(DOWN, buff=0.04)
            kl.next_to(inn, UP, buff=0.1)
            self.play(FadeIn(caller), FadeIn(kk), GrowArrow(inn), FadeIn(kl), run_time=0.7)
            vo.wait_until("The task hat decides")
            bed = aws_box("Bedrock", None, width=1.9).move_to([5.3, -0.5, 0])
            outa = Arrow(svc.get_right(), bed.frame.get_left(), buff=0.1, color=PORT_C, stroke_width=3)
            mh = big_hat(0.45).next_to(svc, UP, buff=0.0)
            tl2 = VGroup(sans("the task hat", 22, HAT_C), serif("what the service may do", 22, S.WHITE)
                         ).arrange(DOWN, buff=0.04).next_to(outa, DOWN, buff=0.1)
            self.play(FadeIn(bed), FadeIn(mh), GrowArrow(outa), FadeIn(tl2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.5)
        pcard = pause_and_ponder(self, "Remove InjectCourseSecrets from the execution role\nand redeploy. When does "
                                       "it fail, and\nwhat does a caller see?", seconds=8)

        # 9 ---------------------------------------------------------------- answer: refused at the locker
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(pcard), run_time=0.4)
            row = hat_row(1)
            ans = boxed(serif("At task start, before our code runs.", 26, OK_C), OK_C, buff=0.15).move_to([0, 2.3, 0])
            self.play(FadeIn(row), FadeIn(ans), run_time=0.6)
            agent = robot("ECS agent", AWS_BOX_C).move_to([-5.3, -0.5, 0])
            h2 = big_hat(0.9).move_to(agent.head.get_top() + UP * 0.22)
            lk = locker_box().move_to([-0.8, 0.6, 0])
            nb = task_box(label="new task").move_to([3.4, 0.5, 0])
            miss = chip("InjectCourseSecrets", ERR_C, size=20, fill=0.05).move_to([-4.3, 1.65, 0])
            mst = Line(miss.get_left(), miss.get_right(), color=ERR_C, stroke_width=4)
            self.play(FadeIn(agent), FadeIn(h2), FadeIn(lk), FadeIn(nb), FadeIn(miss), Create(mst), run_time=0.7)
            vo.wait_until("The agent can't redeem")
            whole = VGroup(agent, h2)
            home = whole.get_center()
            self.play(whole.animate.move_to(lk.get_left() + LEFT * 1.0 + DOWN * 0.3), run_time=0.7)
            self.play(Wiggle(lk.lock, scale_value=1.3), run_time=0.6)
            refused = VGroup(mark_bad(0.4), sans("refused", 22, ERR_C)).arrange(RIGHT, buff=0.1)
            refused.next_to(lk, DOWN, buff=0.15)
            self.play(FadeIn(refused, scale=0.6), lk.box.animate.set_stroke(ERR_C), run_time=0.5)
            self.play(whole.animate.move_to(home), run_time=0.5)
            never = sans("never starts", 22, ERR_C).next_to(nb.outline, DOWN, buff=0.1)
            self.play(FadeIn(never), Indicate(nb.frame, color=ERR_C, scale_factor=1.03), run_time=0.6)
            vo.wait_until("With no new healthy worker")
            cbd = VGroup(RoundedRectangle(width=3.9, height=0.95, corner_radius=0.08, stroke_color=AWS_BOX_C,
                                          stroke_width=2.5).set_fill(AWS_BOX_C, 0.06))
            rowc = VGroup(Dot(radius=0.1, color=OK_C), mono("old task · serving", 20, S.WHITE)).arrange(RIGHT, buff=0.15)
            cgt = sans("target group", 20, AWS_BOX_C)
            VGroup(cgt, rowc).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(cbd[0])
            cbd.add(cgt, rowc)
            cbd.move_to([4.4, -1.35, 0])
            e8 = chip("E8: the deploy gives up", S.GREY, size=20, mono_font=False).next_to(cbd, DOWN, buff=0.12)
            self.play(FadeIn(cbd), FadeIn(e8), run_time=0.6)
            self.play(Flash(rowc[0], color=OK_C, flash_radius=0.25), run_time=0.5)
            vo.wait_until("With no old task")
            var = VGroup(sans("no old task?", 22, S.GREY), status_badge(503, "HTML, from the desk", size=24),
                         inferred(size=20)).arrange(RIGHT, buff=0.2)
            var = VGroup(DashedVMobject(RoundedRectangle(width=var.width + 0.4, height=var.height + 0.3,
                                                         corner_radius=0.1, stroke_color=S.GREY, stroke_width=2),
                                        num_dashes=40).move_to(var), var).move_to([-1.6, -2.45, 0])
            self.play(FadeIn(var, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Our Python never sees it")
            cap = boxed(serif("our Python never sees it · the failure belongs to the execution hat", 22, S.WHITE),
                        QUESTION_C, buff=0.14).move_to([0, -3.25, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), Indicate(h2, color=HAT_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.8)
