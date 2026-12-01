"""S09 · The staircase, the declined shortcut, and the proof (PermissionStaircase).

0. Five dated steps (TEAM_SETUP.md:5, :44-54; commits 29cd412 · e8863d1 · 8f742a8; the first two predate git: TEAM
   NOTES), each adding rooms to our side of a small V-E; 11-11 adds the 2 Deny guard rails. Milestone stamps.
1. Ghost staircase "Option A: four FullAccess policies" (as-built/README.md:4-8). P3 ponder (8 s).
2. Answer: each FullAccess block dissolves the glass wall; five RED consequence cards fly to production's rooms
   (as-built/README.md:17-31). "The managed policies erase it; the inline policy keeps it."
3. Proof: 51 simulated → 24 allowed ✓ · 27 refused ✓ · 0 surprises; 27 = 25 implicit + 2 explicit (MEASURED);
   live AccessDenied on 5 production resources (TEAM NOTES). create-experiment ac215-smoke ✓ / careonex-smoke ✗
   (sagemaker-smoke-2026-11-04.md:12-17). Errata chip: two SageMaker fences (launch.py:59-60) · see E7.
4. Hat pegs: 1 on 10-03, 1 on 11-04, 4 on 11-11 → end card "By 11-11 there are six hats. Who wears a hat, if not you?"
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (ACCOUNT_C, BADGE_C, DENY_C, ERR_C, FULLACCESS_HARMS, MONEY_C, NARRATION, OK_C, PROD_C,
                    QUESTION_C, ROUTE_C, SIM, building, card, chip, evidence_tag, hat, mark_bad, mark_ok,
                    milestone_stamp, mono, sans, serif, text_panel)

SAY = NARRATION["S09"]

STEPS = [("09-29", "M1", None), ("10-03", "M2", None), ("10-20", "M2", "29cd412"), ("11-04", "M3", "e8863d1"),
         ("11-11", "M3", "8f742a8")]
ROOMS = ["Nova Sonic · the voice", "S3 · Vectors · KB · Titan", "more models · Polly",
         "SageMaker · ECR · quotas", "ECS · logs · alarms …"]
PROD_NAMES = ["stacks", "API service", "logs", "network", "images"]
FULL = ["SageMaker FullAccess", "ECS FullAccess", "ECR FullAccess", "CloudWatch FullAccess"]
STEP_W, BASE_Y, X0 = 1.18, -2.3, -6.45
B_W, B_H, B_SPLIT, B_C = 6.6, 5.2, 0.38, (3.2, 0.3)


def small_building() -> VGroup:
    """V-E at stage size, with readable labels: ORANGE dashed account, the glass wall, production's five rooms on the
    left (dimmed ORANGE). .outline, .glass, .prod, .right_x, .our_w."""
    r = RoundedRectangle(width=B_W, height=B_H, corner_radius=0.2, stroke_color=ACCOUNT_C, stroke_width=3)
    r.move_to([B_C[0], B_C[1], 0])
    outline = DashedVMobject(r, num_dashes=80)
    left_w = B_W * B_SPLIT
    xg = r.get_left()[0] + left_w
    glass = Rectangle(width=0.16, height=B_H - 0.3, stroke_color=S.WHITE, stroke_width=1.5,
                      stroke_opacity=0.6).set_fill(S.WHITE, 0.18).move_to([xg, r.get_y(), 0])
    lx = r.get_left()[0] + left_w / 2
    plaque = sans("production\n(careonex-*)", 20, ACCOUNT_C).move_to([lx, r.get_top()[1] - 0.55, 0])
    prod = VGroup(*[chip(n, PROD_C, size=20, mono_font=False, fill=0.1) for n in PROD_NAMES])
    for c in prod:
        c.bg.stretch_to_fit_width(left_w - 0.5)
        c.label.move_to(c.bg)
    prod.arrange(DOWN, buff=0.18).next_to(plaque, DOWN, buff=0.3)
    prod.set_opacity(0.5)
    g = VGroup(outline, glass, plaque, prod)
    g.outline, g.glass, g.prod = outline, glass, prod
    g.right_x = xg + (B_W - left_w) / 2
    g.our_w = B_W - left_w - 0.5
    return g


def stairs() -> VGroup:
    g = VGroup()
    for i, (date, m, commit) in enumerate(STEPS):
        h = 1.0 + 0.55 * i
        r = Rectangle(width=STEP_W, height=h, stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY_DARKER, 1)
        r.move_to([X0 + STEP_W * (i + 0.5), BASE_Y + h / 2, 0])
        d = mono(date, 20, S.WHITE).move_to(r.get_top() + DOWN * 0.27)
        ms = milestone_stamp(m, size=20).next_to(d, DOWN, buff=0.1)
        parts = VGroup(r, d, ms)
        if commit:
            c = mono(commit, 20, S.GREY).next_to(ms, DOWN, buff=0.12)
            if c.width > STEP_W - 0.02:
                c.scale_to_fit_width(STEP_W - 0.02)
            parts.add(c)
        parts.block = r
        g.add(parts)
    return g


class PermissionStaircase(VoiceScene):
    def construct(self):
        st = stairs()
        bld = small_building()
        right_x = bld.right_x
        our_w = bld.our_w
        ours = chip("our side (ac215-*)", BADGE_C, size=20, mono_font=False, fill=0.06)
        ours.move_to([right_x, bld.outline.get_top()[1] - 0.4, 0])
        rooms = VGroup()
        for t in ROOMS:
            c = chip(t, BADGE_C, size=20, mono_font=False, fill=0.12)
            if c.width > our_w:
                c.scale_to_fit_width(our_w)
            rooms.add(c)
        rooms.arrange(DOWN, buff=0.16).next_to(ours, DOWN, buff=0.25)
        rails = VGroup(*[Line([right_x - our_w / 2, 0, 0], [right_x + our_w / 2, 0, 0], color=DENY_C,
                              stroke_width=5) for _ in range(2)]).arrange(DOWN, buff=0.12)
        rails.next_to(rooms, DOWN, buff=0.2)
        rails_lab = sans("2 Deny: the money guards", 20, DENY_C).next_to(rails, DOWN, buff=0.1)
        pegs_steps = []

        # 0 ---------------------------------------------------------------- the staircase
        with self.voiceover(SAY[0]) as vo:
            head = sans("THE RULEBOOK GREW LIKE A STAIRCASE", 20, S.GREY).move_to([0, 3.35, 0]).align_to(
                [X0, 0, 0], LEFT)
            self.play(FadeIn(head), FadeIn(bld), FadeIn(ours), run_time=0.8)
            anchors = ["September twenty-ninth", "October third", "October twentieth", "November fourth",
                       "November eleventh"]
            for i, an in enumerate(anchors):
                vo.wait_until(an)
                self.play(GrowFromEdge(st[i].block, DOWN), run_time=0.5)
                self.play(FadeIn(VGroup(*st[i][1:])), run_time=0.3)
                src_pt = st[i].block.get_top()
                self.play(FadeIn(rooms[i], shift=RIGHT * 0.2), ReplacementTransform(
                    Dot(src_pt, radius=0.06, color=BADGE_C), Dot(rooms[i].get_left(), radius=0.01,
                                                                 color=BADGE_C)), run_time=0.7)
                if i == 1:
                    note = sans("first two steps predate git: TEAM NOTES", 20, S.GREY)
                    note.move_to([0, -3.15, 0]).align_to([X0, 0, 0], LEFT)
                    self.play(FadeIn(note), run_time=0.4)
            vo.wait_until("plus the two money guards")
            self.play(Create(rails), FadeIn(rails_lab), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- the ghost staircase (option A)
        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("four of AWS's ready-made")
            blocks = VGroup()
            for t in FULL:
                r = RoundedRectangle(width=3.05, height=0.5, corner_radius=0.08, stroke_color=S.GREY,
                                     stroke_width=2)
                blocks.add(VGroup(DashedVMobject(r, num_dashes=30), sans(t, 20, S.GREY).move_to(r)))
            blocks.arrange_in_grid(2, 2, buff=(0.12, 0.12))
            gtitle = sans("Option A: four FullAccess policies", 22, S.GREY)
            ghost = VGroup(gtitle, blocks).arrange(DOWN, buff=0.2)
            ghost.move_to([0, 1.95, 0]).align_to([X0 + 0.1, 0, 0], LEFT)
            self.play(FadeIn(gtitle), LaggedStart(*[FadeIn(b, shift=DOWN * 0.15) for b in blocks], lag_ratio=0.2),
                      run_time=1.2)
            src = evidence_tag("notes", "as-built/README.md:4-8").next_to(note, UP, buff=0.12).align_to(note, LEFT)
            vo.wait_until("Nadir said no")
            no = chip("declined", ERR_C, size=22, mono_font=False, fill=0.15).rotate(0.12)
            no.move_to(blocks.get_center())
            self.play(FadeIn(no, scale=1.4), FadeIn(src), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        pc = pause_and_ponder(self, "FullAccess would have been easier.\nWhat could a teammate have broken?", seconds=8)
        self.play(FadeOut(pc), run_time=0.5)

        # 2 ---------------------------------------------------------------- full access erases the fence
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(no), FadeOut(st), FadeOut(note), FadeOut(head), run_time=0.5)
            vo.wait_until("everywhere in the account")
            for k, b in enumerate(blocks):
                tgt = bld.glass.get_center() + UP * (1.2 - 0.8 * k)
                self.play(b.animate.move_to(tgt).set_opacity(0.0),
                          bld.glass.animate.set_fill(opacity=0.18 * (3 - k) / 4).set_stroke(opacity=0.6 * (3 - k) / 4),
                          run_time=0.45)
            gone = sans("no glass wall", 20, ERR_C).next_to(bld.outline, UP, buff=0.08).set_x(bld.glass.get_x())
            self.play(FadeOut(gtitle), FadeIn(gone), run_time=0.4)
            harms = VGroup()
            for t in FULLACCESS_HARMS:
                t = t.replace("run your own container", "run your container")
                c = chip(t, ERR_C, size=20, mono_font=False, fill=0.15)
                harms.add(c)
            harms.arrange(DOWN, buff=0.25, aligned_edge=RIGHT)
            harms.move_to([0, bld.prod.get_y(), 0]).align_to([bld.outline.get_left()[0] - 0.1, 0, 0], RIGHT)
            arrows = VGroup()
            anchors = ["A teammate could have deleted", "run their own container", "read every production log",
                       "changed its network", "or replaced its images"]
            for i, (h, an) in enumerate(zip(harms, anchors)):
                vo.wait_until(an)
                room = bld.prod[i]
                a = Arrow(h.get_right(), room.get_left(), buff=0.08, color=ERR_C, stroke_width=3,
                          max_tip_length_to_length_ratio=0.25)
                self.play(FadeIn(h, shift=LEFT * 0.3), GrowArrow(a), room.animate.set_opacity(0.95),
                          run_time=0.5)
                self.play(Flash(room, color=ERR_C, flash_radius=0.6), run_time=0.35)
                arrows.add(a)
            vo.wait_until("The naming rule is the fence")
            quote = serif("“The managed policies erase it; the inline policy keeps it.”", 24, S.WHITE)
            qsrc = evidence_tag("notes", "as-built/README.md:17-31")
            qg = VGroup(qsrc, quote).arrange(DOWN, buff=0.12)
            qg.move_to([0, -3.0, 0])
            self.play(FadeOut(src), FadeIn(qg, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)

        # 3 ---------------------------------------------------------------- the proof
        with self.voiceover(SAY[3]) as vo:
            head = sans("THE PROOF · policy simulator, 11-11", 20, S.GREY).move_to([0, 3.35, 0])
            self.play(FadeIn(head), run_time=0.4)
            vo.wait_until("Nadir asked the policy simulator")
            qs = VGroup(*[Circle(radius=0.14, stroke_color=QUESTION_C, stroke_width=2).set_fill(QUESTION_C, 0.2)
                          for _ in range(SIM["cases"])])
            qs.arrange_in_grid(3, 17, buff=0.14).move_to([0, 2.3, 0])
            lab51 = serif("51 test questions", 26, QUESTION_C).next_to(qs, DOWN, buff=0.2)
            self.play(LaggedStart(*[FadeIn(q, scale=0.5) for q in qs], lag_ratio=0.02), FadeIn(lab51), run_time=1.2)
            vo.wait_until("twenty-four should be allowed")
            bin_a = RoundedRectangle(width=4.6, height=1.4, corner_radius=0.14, stroke_color=OK_C,
                                     stroke_width=2.5).move_to([-3.4, -0.1, 0])
            bin_r = RoundedRectangle(width=6.2, height=1.4, corner_radius=0.14, stroke_color=S.WHITE,
                                     stroke_width=2.5).move_to([2.6, -0.1, 0])
            la = serif("24 allowed ✓", 24, OK_C).next_to(bin_a, DOWN, buff=0.12)
            lr = serif("27 refused ✓", 24, S.WHITE).next_to(bin_r, DOWN, buff=0.12)
            self.play(FadeOut(lab51), Create(bin_a), Create(bin_r), run_time=0.6)
            allowed, refused = qs[:SIM["allowed"]], qs[SIM["allowed"]:]
            ta = VGroup(*[q.copy() for q in allowed]).arrange_in_grid(2, 12, buff=0.1).move_to(bin_a)
            tr = VGroup(*[q.copy() for q in refused]).arrange_in_grid(2, 14, buff=0.1).move_to(bin_r)
            self.play(*[q.animate.move_to(t).set_color(OK_C).set_fill(OK_C, 0.5) for q, t in zip(allowed, ta)],
                      run_time=0.9)
            self.play(FadeIn(la), run_time=0.3)
            vo.wait_until("and twenty-seven refused")
            self.play(*[q.animate.move_to(t).set_color(S.GREY).set_fill(S.GREY, 0.4) for q, t in zip(refused, tr)],
                      run_time=0.9)
            self.play(FadeIn(lr), run_time=0.3)
            vo.wait_until("and every answer came back as expected")
            zero = serif("0 surprises", 30, QUESTION_C).move_to([0, 1.65, 0])
            self.play(FadeIn(zero, scale=1.2), run_time=0.5)
            vo.wait_until("Of the twenty-seven refusals")
            guards = refused[-SIM["explicit"]:]
            self.play(*[g_.animate.set_color(DENY_C).set_fill(DENY_C, 0.7).scale(1.25) for g_ in guards],
                      run_time=0.6)
            split = VGroup(sans("25 silence: no rule (implicit)", 20, S.GREY),
                           sans("2 money guards (explicit)", 20, DENY_C)).arrange(RIGHT, buff=0.5)
            split.next_to(lr, DOWN, buff=0.15).set_x(bin_r.get_x())
            meas = evidence_tag("measured")
            self.play(FadeIn(split), run_time=0.5)
            vo.wait_until("Live checks on five")
            live = chip("live AccessDenied on 5 production resources · TEAM NOTES", S.GREY, size=20,
                        mono_font=False, fill=0.06).move_to([0, -2.35, 0])
            self.play(FadeIn(live, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("The shortest proof")
            summary = VGroup(sans("51 simulated · 24 allowed ✓ · 27 refused ✓ · 0 surprises", 22, S.WHITE),
                             VGroup(sans("25 implicit (no rule) · 2 explicit (the guards)", 22, S.GREY),
                                    meas).arrange(RIGHT, buff=0.25)).arrange(DOWN, buff=0.15)
            summary.move_to([0, 2.45, 0])
            self.play(FadeOut(VGroup(qs, bin_a, bin_r, la, lr, zero, split)), live.animate.move_to([0, 1.25, 0]),
                      FadeIn(summary), run_time=0.8)
            term = text_panel(["$ aws sagemaker create-experiment --experiment-name ac215-smoke",
                               "$ aws sagemaker create-experiment --experiment-name careonex-smoke"],
                              size=20).move_to([-0.4, -0.15, 0])
            self.play(FadeIn(term.bg), FadeIn(term.rows[0]), run_time=0.5)
            ok1 = mark_ok(0.32).next_to(term.bg, RIGHT, buff=0.2).set_y(term.rows[0].get_y())
            sub = serif("an Experiment = an empty named folder in SageMaker; the cheapest possible write", 22, S.GREY)
            sub.move_to([0, -1.6, 0])
            err = chip("errata: two SageMaker fences · the account allows 7 types and 4 h;\n"
                       "our launcher stops at 2 types and 2 h (launch.py:59-60) · see E7", S.GREY, size=20,
                       mono_font=False, fill=0.05)
            ssrc = evidence_tag("notes", "sagemaker-smoke-2026-11-04.md:12-17")
            ssrc.move_to([0, -2.15, 0])
            err.move_to([0, -3.0, 0])
            vo.wait_until("create an empty SageMaker experiment")
            self.play(FadeIn(sub), FadeIn(ssrc), run_time=0.5)
            vo.wait_until("and it works")
            self.play(FadeIn(ok1, scale=1.3), run_time=0.4)
            self.play(FadeIn(err), run_time=0.5)
            vo.wait_until("call it CareOneX smoke")
            self.play(FadeIn(term.rows[1]), run_time=0.4)
            vo.wait_until("and access is denied")
            x2 = mark_bad(0.26).next_to(term.bg, RIGHT, buff=0.22).set_y(term.rows[1].get_y())
            ad = mono("AccessDeniedException", 22, ERR_C).next_to(term.bg, DOWN, buff=0.15).align_to(term.bg, RIGHT)
            self.play(FadeIn(x2, scale=1.3), FadeIn(ad), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.wait(1.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)

        # 4 ---------------------------------------------------------------- hats on the steps
        with self.voiceover(SAY[4]) as vo:
            st2 = stairs()
            self.play(FadeIn(st2), run_time=0.6)
            vo.wait_until("hats")
            pegs = {1: 1, 3: 1, 4: 4}
            hats = VGroup()
            anchors = {1: "One on October third", 3: "one on November fourth", 4: "and four on November eleventh"}
            for i in (1, 3, 4):
                vo.wait_until(anchors[i])
                top = st2[i].block.get_top()
                hs = VGroup(*[hat(None, width=0.5) for _ in range(pegs[i])])
                if pegs[i] == 4:
                    hs.arrange_in_grid(2, 2, buff=(0.08, 0.1))
                hs.next_to(top, UP, buff=0.12)
                self.play(st2[i].block.animate.set_stroke(BADGE_C, 3.5),
                          LaggedStart(*[FadeIn(h_, shift=DOWN * 0.4) for h_ in hs], lag_ratio=0.2), run_time=0.7)
                hats.add(hs)
            vo.wait_until("By November eleventh there are six hats")
            count = serif("6 hats", 30, BADGE_C).next_to(hats[-1], UP, buff=0.2)
            self.play(FadeIn(count, scale=1.2), run_time=0.5)
            vo.wait_until("Who wears a hat")
            end = card("By 11-11 there are six hats.\nWho wears a hat, if not you?", color=QUESTION_C, width=5.6,
                       size=30).move_to([3.4, 0.4, 0])
            self.play(FadeIn(end, scale=0.95), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.wait(1.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
