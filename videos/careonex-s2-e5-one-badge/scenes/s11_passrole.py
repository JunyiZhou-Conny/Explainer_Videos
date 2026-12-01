"""S11 · Handing a hat: PassRole and the confused deputy (PassRole).

0. Your badge cannot wear or edit a machine's hat, but can hand one to a service (iam:PassRole). Handing a strong hat
   to a machine you control borrows its powers. PassTeamRoles (ac215-permission-set.json:133-149, READ IN CODE):
   which hats (role/AC215-*) and to which services (iam:PassedToService, a list of five).
1. Three runs (policy-simulation-2026-11-11.md:16-18, :48-49, :79, TEAM NOTES): EcsTaskRole -> ecs-tasks allowed
   (live: ac215-permcheck:1); same hat -> Lambda implicitDeny; a production task hat -> ECS implicitDeny.
2. Confused deputy: another account's ECS robot reaches for our hat; the trust Condition
   (as-built/roles/AC215-EcsTaskRole.trust.json) snaps shut. The SageMaker hat names the account inside
   aws:SourceArn (INFERRED, applied as in the proposal doc, capture E5-d).
3. Ponder P4 (8 s). 4. Answer.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ACCOUNT_C, AWS_C, BADGE_C, CONT_C, ERR_C, GUESS_C, MONEY_C, NARRATION, OK_C, PASS_ROLE,
                    PATTERN_C, PREFIX_C, QUESTION_C, ROUTE_C, TRUST_CONDITION, answer_card, badge, blurred_stub,
                    chip, evidence_tag, hat, inferred, mark_bad, mark_ok, mono, padlock, pause_and_ponder, sans,
                    serif, svc, tag_box, text_panel)

SAY = NARRATION["S11"]


def robot(color: str = AWS_C) -> VGroup:
    head = RoundedRectangle(width=0.7, height=0.52, corner_radius=0.1, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.2)
    eyes = VGroup(Dot(radius=0.06, color=color), Dot(radius=0.06, color=color)).arrange(RIGHT, buff=0.2).move_to(head)
    body = RoundedRectangle(width=0.95, height=0.62, corner_radius=0.1, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.12).next_to(head, DOWN, buff=0.06)
    g = VGroup(head, eyes, body)
    g.head, g.body = head, body
    return g


def labelled_robot(name: str, color: str = AWS_C) -> VGroup:
    r = robot(color)
    lab = sans(name, 22, color).next_to(r, DOWN, buff=0.12)
    g = VGroup(r, lab)
    g.robot = r
    return g


def target(name: str) -> VGroup:
    return tag_box("aws", name, None, AWS_C, width=2.0, name_size=22, tag_size=20, fill=0.15)


def dashed_room(x0: float, x1: float, y0: float, y1: float, label: str, opacity: float = 1.0) -> VGroup:
    r = RoundedRectangle(width=x1 - x0, height=y1 - y0, corner_radius=0.2).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    d = DashedVMobject(r, num_dashes=60).set_stroke(ACCOUNT_C, 2.5, opacity=opacity)
    lab = sans(label, 22, ACCOUNT_C).set_opacity(opacity)
    lab.move_to(r.get_corner(UL) + RIGHT * (lab.width / 2 + 0.25) + DOWN * 0.3)
    g = VGroup(d, lab)
    g.label = lab
    return g


def deputy_stage(y0: float, y1: float) -> dict:
    """Our account (left) with our ECS hat; someone else's account (right) with its ECS robot."""
    ours = dashed_room(-6.4, -1.0, y0, y1, "our account")
    theirs = dashed_room(1.4, 6.4, y0, y1, "someone else's account", opacity=0.6)
    mid = (y0 + y1) / 2 - 0.15
    h = hat(width=1.1).move_to([-3.7, mid + 0.1, 0])
    h_lab = mono("AC215-EcsTaskRole", 20, BADGE_C).next_to(h, DOWN, buff=0.15)
    rb = labelled_robot("their ECS job").move_to([4.2, mid, 0])
    return {"ours": ours, "theirs": theirs, "hat": h, "hat_lab": h_lab, "robot": rb}


class PassRole(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- wear no, edit no, hand yes; the rule
        b = badge(hours=False, scale=0.92).move_to([-5.2, 1.7, 0])
        b_lab = sans("you", 22, BADGE_C).next_to(b, DOWN, buff=0.12)
        h = hat(width=0.9).move_to([-2.6, 1.75, 0])
        h_lab = mono("AC215-EcsTaskRole", 20, BADGE_C).next_to(h, DOWN, buff=0.12)
        ecs = labelled_robot("ECS").move_to([4.6, 1.6, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(b, shift=RIGHT * 0.2), FadeIn(b_lab), FadeIn(h), FadeIn(h_lab), run_time=0.7)
            self.play(FadeIn(ecs, shift=LEFT * 0.2), run_time=0.5)
            # wear: the hat drops on the badge and bounces
            home = h.get_center()
            self.play(h.animate.move_to(b.get_top() + UP * 0.25), run_time=0.6)
            x1 = mark_bad(0.24).next_to(b, UP, buff=0.05).shift(RIGHT * 0.9)
            self.play(FadeIn(x1, scale=1.4), h.animate.set_color(ERR_C), run_time=0.3)
            self.play(h.animate(path_arc=-0.8).move_to(home).set_color(BADGE_C), run_time=0.6)
            wear = VGroup(mark_bad(0.2), sans("wear", 22, ERR_C)).arrange(RIGHT, buff=0.12)
            vo.wait_until("and you cannot edit one")
            edit = VGroup(mark_bad(0.2), sans("edit", 22, ERR_C)).arrange(RIGHT, buff=0.12)
            pencil = VGroup(Polygon([0, 0, 0], [0.12, 0.12, 0], [0.62, -0.38, 0], [0.5, -0.5, 0],
                                    stroke_color=S.GREY, stroke_width=2.5).set_fill(S.GREY, 0.3))
            pencil.next_to(h_lab, RIGHT, buff=0.15)
            self.play(FadeIn(pencil, shift=LEFT * 0.2), run_time=0.4)
            self.play(Wiggle(pencil), pencil.animate.set_color(ERR_C), run_time=0.6)
            vo.wait_until("But you can hand one")
            arrow = Arrow(b.get_right() + RIGHT * 0.05 + DOWN * 0.45, ecs.robot.get_left() + DOWN * 0.3, buff=0.1,
                          color=ROUTE_C, stroke_width=5)
            pr = mono("iam:PassRole", 22, ROUTE_C).next_to(arrow, DOWN, buff=0.12)
            hand = VGroup(mark_ok(0.24), sans("hand", 22, OK_C)).arrange(RIGHT, buff=0.12)
            marks = VGroup(wear, edit, hand).arrange(RIGHT, buff=0.45).move_to([-3.6, -0.2, 0])
            self.play(FadeOut(VGroup(x1, pencil)), GrowArrow(arrow), FadeIn(VGroup(wear, edit)), run_time=0.6)
            self.play(h.animate.move_to(ecs.robot.head.get_top() + UP * 0.32), FadeOut(h_lab), run_time=1.0)
            self.play(FadeIn(pr, shift=UP * 0.1), FadeIn(hand, scale=1.2), Flash(ecs.robot, color=OK_C),
                      run_time=0.6)
            vo.wait_until("It is powerful")
            strong = hat(width=0.9, color=MONEY_C).move_to([-4.6, -1.7, 0])
            strong_l = sans("a strong hat", 22, MONEY_C).next_to(strong, DOWN, buff=0.12)
            mine = svc("your machine", width=3.0).move_to([2.2, -1.9, 0])
            self.play(FadeIn(strong), FadeIn(strong_l), FadeIn(mine), run_time=0.6)
            self.play(strong.animate(path_arc=-0.5).move_to(mine.frame.get_top() + UP * 0.3), run_time=1.0)
            vo.wait_until("and you have borrowed its powers")
            borrow = serif("= its powers, borrowed", 24, MONEY_C).next_to(mine, DOWN, buff=0.2)
            self.play(mine.frame.animate.set_fill(MONEY_C, 0.35).set_stroke(MONEY_C), FadeIn(borrow), run_time=0.7)
            vo.wait_until("So our rule names both sides")
            self.play(FadeOut(VGroup(b, b_lab, h, ecs, arrow, pr, marks, strong, strong_l, mine, borrow)),
                      run_time=0.5)
            panel = text_panel(PASS_ROLE.split("\n"), size=20, border=S.GREY_DARK,
                               t2c={'"Allow"': BADGE_C, "AC215-*": PATTERN_C, "iam:PassedToService": QUESTION_C,
                                    "iam:PassRole": ROUTE_C})
            panel.move_to([0, 1.35, 0])
            src = evidence_tag("code", "ac215-permission-set.json:133-149").next_to(panel, DOWN, buff=0.15)
            src.align_to(panel, LEFT)
            self.play(FadeIn(panel, shift=UP * 0.15), FadeIn(src), run_time=0.7)
            vo.wait_until("which hats")
            box1 = SurroundingRectangle(panel.rows[4], color=PATTERN_C, buff=0.06, corner_radius=0.06)
            c1 = chip("which hats: AC215-* only", PATTERN_C, size=22, mono_font=False, fill=0.1)
            c1.move_to([-3.2, -1.9, 0])
            self.play(Create(box1), FadeIn(c1, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("and to which services")
            box2 = SurroundingRectangle(VGroup(panel.rows[5], panel.rows[6]), color=QUESTION_C, buff=0.06,
                                        corner_radius=0.06)
            c2 = chip("to which services: a list of five", QUESTION_C, size=22, mono_font=False, fill=0.1)
            c2.move_to([3.0, -1.9, 0])
            self.play(Create(box2), FadeIn(c2, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(panel, src, box1, box2, c1, c2)), run_time=0.5)

        # 1 ---------------------------------------------------------------- three runs
        ys = [2.0, 0.2, -1.6]
        me = badge(hours=False, scale=0.92).move_to([-5.3, 0.2, 0])
        me_l = sans("you", 22, BADGE_C).next_to(me, DOWN, buff=0.12)
        runs = [(mono("AC215-EcsTaskRole", 20, BADGE_C), "ecs-tasks", True, "allowed",
                 "live test: ac215-permcheck:1"),
                (mono("AC215-EcsTaskRole", 20, BADGE_C), "Lambda", False, "implicitDeny",
                 "Lambda is not on the list"),
                (blurred_stub("careonex…", 20, width=2.8), "ecs-tasks", False, "implicitDeny",
                 "its name is not AC215-*")]
        anchors = [None, "Hand the same hat to Lambda", "Hand a production task hat"]
        src1 = evidence_tag("notes", "policy-simulation-2026-11-11.md:16-18 · :48-49 · :79")
        src1.move_to([0, -3.1, 0])
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(me), FadeIn(me_l), FadeIn(src1), run_time=0.5)
            shown = VGroup()
            for (lab, tname, ok, verdict, why), y, an in zip(runs, ys, anchors):
                if an:
                    vo.wait_until(an)
                hh = hat(width=0.62, color=BADGE_C if ok or tname == "Lambda" else S.GREY).move_to([-3.6, y, 0])
                lab.next_to(hh, RIGHT, buff=0.2)
                tg = target(tname).move_to([1.5, y, 0])
                ln = Arrow(me.get_right(), hh.get_left(), buff=0.1, color=S.GREY_DARK, stroke_width=3,
                           max_tip_length_to_length_ratio=0.15)
                self.play(GrowArrow(ln), FadeIn(hh), FadeIn(lab), FadeIn(tg, shift=LEFT * 0.15), run_time=0.6)
                moving = hh.copy()
                self.play(moving.animate(path_arc=-0.5).move_to(tg.frame.get_top() + UP * 0.2), run_time=0.8)
                col = OK_C if ok else ERR_C
                mk = mark_ok(0.26) if ok else mark_bad(0.22)
                v = VGroup(mk, mono(verdict, 22, col)).arrange(RIGHT, buff=0.15)
                w = serif(why, 20, S.GREY)
                res = VGroup(v, w).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(tg, RIGHT, buff=0.3)
                if ok:
                    self.play(Flash(tg.frame, color=OK_C), FadeIn(res, shift=LEFT * 0.1),
                              moving.animate.set_color(OK_C), run_time=0.6)
                    shown.add(moving)
                else:
                    self.play(moving.animate.set_color(ERR_C), tg.frame.animate.set_stroke(ERR_C), run_time=0.3)
                    self.play(moving.animate(path_arc=0.6).move_to(hh), FadeIn(res, shift=LEFT * 0.1), run_time=0.7)
                    self.play(FadeOut(moving), run_time=0.2)
                shown.add(hh, lab, tg, ln, res)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(shown, me, me_l, src1)), run_time=0.5)

        # 2 ---------------------------------------------------------------- the confused deputy
        st = deputy_stage(0.0, 3.2)
        rb = st["robot"]
        with self.voiceover(SAY[2]) as vo:
            self.play(Create(st["ours"][0]), FadeIn(st["ours"].label), FadeIn(st["hat"]), FadeIn(st["hat_lab"]),
                      run_time=0.8)
            vo.wait_until("AWS services are shared")
            self.play(Create(st["theirs"][0]), FadeIn(st["theirs"].label), FadeIn(rb, shift=LEFT * 0.2), run_time=0.8)
            shared = chip("ECS serves every AWS customer", AWS_C, size=22, mono_font=False, fill=0.1)
            shared.move_to([0.2, -0.6, 0])
            self.play(FadeIn(shared, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("could let another customer's")
            reach_end = st["hat"].get_right() + RIGHT * 0.15
            arm = Line(rb.robot.body.get_left(), rb.robot.body.get_left(), color=AWS_C, stroke_width=5)
            self.add(arm)
            self.play(arm.animate.put_start_and_end_on(rb.robot.body.get_left(), reach_end), run_time=1.1)
            self.play(st["hat"].animate.set_color(ERR_C), run_time=0.3)
            vo.wait_until("That trick has a name")
            deputy = chip("the confused deputy", ERR_C, size=24, mono_font=False, fill=0.12)
            deputy.next_to(shared, DOWN, buff=0.2)
            self.play(FadeIn(deputy, scale=1.15), run_time=0.5)
            vo.wait_until("So our hats also name our account")
            panel = text_panel(TRUST_CONDITION.split("\n"), size=20,
                               t2c={"<TEAM_ACCOUNT_ID>": PREFIX_C, "aws:SourceAccount": PATTERN_C,
                                    "aws:SourceArn": PATTERN_C})
            panel.move_to([-1.3, -2.0, 0])
            src2 = evidence_tag("code", "as-built/roles/AC215-EcsTaskRole.trust.json").move_to([0, -0.42, 0])
            lock = padlock(size=0.45, open_=True).next_to(st["hat"], LEFT, buff=0.25)
            self.play(FadeOut(VGroup(shared, deputy)), FadeIn(panel, shift=UP * 0.15), FadeIn(src2),
                      FadeIn(lock), run_time=0.7)
            closed = padlock(size=0.45, open_=False).move_to(lock, aligned_edge=DOWN)
            self.play(Indicate(panel.rows[1], color=QUESTION_C, scale_factor=1.03), run_time=0.6)
            self.play(Transform(lock, closed), run_time=0.3)
            # the robot's hand bounces
            self.play(arm.animate.put_start_and_end_on(rb.robot.body.get_left(),
                                                       rb.robot.body.get_left() + LEFT * 0.05),
                      st["hat"].animate.set_color(BADGE_C), Flash(st["hat"], color=ERR_C), run_time=0.7)
            self.remove(arm)
            vo.wait_until("or inside the address")
            self.play(Indicate(VGroup(panel.rows[2], panel.rows[3]), color=QUESTION_C, scale_factor=1.03),
                      run_time=0.9)
            vo.wait_until("The SageMaker hat does it")
            sm_lines = ['"ArnLike": {"aws:SourceArn":', '  "arn:aws:sagemaker:us-east-1:',
                        '   <TEAM_ACCOUNT_ID>', '   :training-job/*"}']
            sm = text_panel(sm_lines, size=20, t2c={"aws:SourceArn": PATTERN_C, "<TEAM_ACCOUNT_ID>": PREFIX_C})
            sm_head = mono("AC215-SageMakerExecutionRole · brim", 20, BADGE_C)
            smg = VGroup(sm_head, sm).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([-1.6, -1.75, 0])
            ul = Line(sm.rows[2].get_corner(DL) + DOWN * 0.06, sm.rows[2].get_corner(DR) + DOWN * 0.06,
                      color=PREFIX_C, stroke_width=3)
            inf = VGroup(inferred(), serif("applied as in the", 20, GUESS_C), serif("proposal doc (capture E5-d)", 20,
                                                                                   GUESS_C))
            inf.arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(sm, RIGHT, buff=0.3)
            self.play(FadeOut(VGroup(panel, src2)), FadeIn(smg, shift=UP * 0.15), run_time=0.6)
            self.play(Create(ul), FadeIn(inf), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(smg, ul, inf, st["ours"], st["theirs"], st["hat"], st["hat_lab"], rb, lock)),
                  run_time=0.6)

        # 3 ---------------------------------------------------------------- ponder P4
        with self.voiceover(SAY[3]) as vo:
            big = hat(width=2.0).move_to([0, 1.3, 0])
            t1 = chip("may be worn by: ECS", BADGE_C, size=24, mono_font=False, fill=0.06)
            t2 = chip("and only for our account", PREFIX_C, size=24, mono_font=False, fill=0.06)
            tags = VGroup(t1, t2).arrange(DOWN, buff=0.2).next_to(big, DOWN, buff=0.4)
            self.play(FadeIn(big, scale=0.9), FadeIn(t1, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("and also only for our account")
            self.play(FadeIn(t2, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Why is ECS alone not enough")
            self.play(Indicate(t1, color=QUESTION_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(big, tags)), run_time=0.4)
        pc = pause_and_ponder(self, "Our hats say 'ECS' and 'only for our account'.\nWhy isn't 'ECS' enough?",
                              seconds=8)

        # 4 ---------------------------------------------------------------- answer
        st = deputy_stage(-1.9, 1.3)
        rb = st["robot"]
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(pc), run_time=0.4)
            ans = answer_card("ECS serves every AWS customer. The account condition stops another\n"
                              "customer's job from borrowing our hat: the confused deputy.", width=12.4, size=24)
            ans.move_to([0, 2.55, 0])
            self.play(FadeIn(ans), run_time=0.5)
            lock = padlock(size=0.45).next_to(st["hat"], LEFT, buff=0.25)
            self.play(FadeIn(VGroup(st["ours"], st["theirs"], st["hat"], st["hat_lab"], rb, lock)), run_time=0.7)
            vo.wait_until("The account condition stops")
            arm = Line(rb.robot.body.get_left(), rb.robot.body.get_left(), color=AWS_C, stroke_width=5)
            self.add(arm)
            self.play(arm.animate.put_start_and_end_on(rb.robot.body.get_left(),
                                                       st["hat"].get_right() + RIGHT * 0.15), run_time=0.9)
            self.play(Indicate(lock, color=PREFIX_C), Flash(st["hat"], color=ERR_C), run_time=0.5)
            self.play(arm.animate.put_start_and_end_on(rb.robot.body.get_left(),
                                                       rb.robot.body.get_left() + LEFT * 0.05), run_time=0.5)
            self.remove(arm)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
