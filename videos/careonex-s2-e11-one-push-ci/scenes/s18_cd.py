"""S18 · Where CD would go (MissingHalf). READ IN CODE ci.yml:175-192 (build: no login, no push);
deploy/retrieve/README.md:95-96, 169, 172, 282, 283 (the M3 runbook lines, typed by hand; registry drawn
<TEAM_ACCOUNT_ID>.dkr.ecr…); docs/milestone4/design.md:767-772 (the M5 list); TEAM NOTES 4-ci-github-actions.md:622,
776-788 (OIDC role; required checks: only Nadir can set them; build must be on the list; never merge a red PR).
INFERRED (PURPLE): CD needs an OIDC role = an IAM change (AGENTS.md rule 4); whether required checks are set is
unknown (settle: gh api …/branches/milestone4/protection). Course versions: AC215 L23, 18:17; L21, 25:40.

1. The conveyor: CI half lit (a token runs push -> runner -> 14 checks -> merge); CD half dashed, a ghost token
   visits each station while its runbook line lights in the M3 panel.
2. The first CD station has an empty hat peg (OIDC role, INFERRED); the ghost stops there; an M5 stamp and the
   M5 sticky note.
3. The merge door with a lock "required checks?"; a red PR walks up to it; a skipped build counts as passing.
4. Quick check q7: which half do we have? The CI half glows.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, GUESS_C, NARRATION, PASS_CHIP_C, QUERY_C, RUNNER_C, check_chip, course_tag,
                    evidence_tag, mono, quick_check, sans, serif, stamp, terminal)

SAY = NARRATION["S18"]
CI_Y, CD_Y = 2.25, 0.75


# ------------------------------------------------------------------ local helpers
def station(label: str, lit: bool, width: float = 1.9, color=RUNNER_C) -> VGroup:
    t = sans(label, 22 if lit else 20, S.WHITE if lit else S.GREY)
    r = RoundedRectangle(width=max(width, t.width + 0.3), height=0.62, corner_radius=0.1, stroke_color=color,
                         stroke_width=2.5)
    if lit:
        r.set_fill(color, 0.12)
        frame = r
    else:
        r.set_stroke(S.GREY)
        frame = DashedVMobject(r, num_dashes=30)
    t.move_to(r)
    g = VGroup(frame, t)
    g.rect, g.label = r, t
    return g


def term(lines, title, **kw) -> VGroup:
    t = terminal(lines, title=title, **kw)
    t[2].become(sans(title, 20, S.GREY).move_to(t.bar))
    return t


def hat_peg(color=S.GREY) -> VGroup:
    wall = Line(LEFT * 0.45, RIGHT * 0.45, color=color, stroke_width=3)
    peg = Line(ORIGIN, DOWN * 0.22 + RIGHT * 0.12, color=color, stroke_width=4)
    return VGroup(wall, peg, Dot(peg.get_end(), radius=0.05, color=color))


def top(st) -> np.ndarray:
    """Where the ghost token sits on a CD station: just above its top edge (never over the label)."""
    return st[0].get_top() + UP * 0.2


def lock_glyph(color=QUERY_C) -> VGroup:
    body = RoundedRectangle(width=0.55, height=0.45, corner_radius=0.06, stroke_color=color, stroke_width=3
                            ).set_fill(color, 0.15)
    shackle = Arc(radius=0.18, start_angle=0, angle=PI, stroke_color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=0)
    q = mono("?", 22, color).move_to(body)
    return VGroup(body, shackle, q)


def sticky_note(lines, width=4.6) -> VGroup:
    t = VGroup(*[serif(ln, 22, S.BG) if i else sans(ln, 20, S.BG, weight="BOLD") for i, ln in enumerate(lines)]
               ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    bg = Rectangle(width=max(width, t.width + 0.4), height=t.height + 0.4, stroke_width=0).set_fill(QUERY_C, 0.92)
    t.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.2)
    return VGroup(bg, t).rotate(-0.03)


class MissingHalf(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the conveyor, CI lit and CD dashed
        with self.voiceover(SAY[0]) as vo:
            ci_h = sans("CI · the robot that checks", 22, PASS_CHIP_C).move_to([0, 3.15, 0]).align_to(
                [-6.3, 0, 0], LEFT)
            ctag = course_tag("L23", "18:17").to_corner(UR, buff=0.55)
            names = ["push", "runner", "14 checks", "merge"]
            xs = [-5.2, -2.5, 0.2, 2.9]
            ci = VGroup(*[station(n, True, color=PASS_CHIP_C if n == "14 checks" else RUNNER_C).move_to([x, CI_Y, 0])
                          for n, x in zip(names, xs)])
            ci_ar = VGroup(*[Arrow(ci[i].get_right(), ci[i + 1].get_left(), buff=0.08, color=S.WHITE,
                                   stroke_width=3, max_tip_length_to_length_ratio=0.2) for i in range(3)])
            self.play(FadeIn(ci_h), FadeIn(ctag), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(s_) for s_ in ci], lag_ratio=0.25), Create(ci_ar), run_time=1.0)
            tok = Dot(ci[0].get_center(), radius=0.1, color=QUERY_C).set_z_index(5)
            self.add(tok)
            for s_ in ci[1:]:
                self.play(tok.animate.move_to(s_.get_center()), run_time=0.45)
            vo.wait_until("CD is the robot")
            cd_h = sans("CD · the robot that ships (not built)", 22, S.GREY).move_to([0, 1.55, 0]).align_to(
                [-6.3, 0, 0], LEFT)
            cd_names = ["identity", "build", "log in", "push", "roll out", "wait"]
            cxs = [-5.4, -3.25, -1.1, 1.05, 3.2, 5.35]
            cd = VGroup(*[station(n, False).move_to([x, CD_Y, 0]) for n, x in zip(cd_names, cxs)])
            cd_ar = VGroup(*[DashedLine(cd[i].get_right(), cd[i + 1].get_left(), buff=0.06, color=S.GREY,
                                        stroke_width=2.5) for i in range(5)])
            drop = DashedLine(ci[3].get_bottom(), [ci[3].get_x(), 1.25, 0], color=S.GREY, stroke_width=2.5)
            self.play(FadeIn(cd_h), LaggedStart(*[FadeIn(s_) for s_ in cd], lag_ratio=0.15), Create(cd_ar),
                      run_time=1.0)
            rb = term(['docker build -f deploy/retrieve/Dockerfile … "$MODEL"',
                       "aws ecr get-login-password | docker login …",
                       'docker push "$REGISTRY/ac215-retrieve:$TAG"',
                       "aws ecs update-express-gateway-service --cli-input-json …",
                       "aws ecs wait services-stable …",
                       "# REGISTRY = <TEAM_ACCOUNT_ID>.dkr.ecr…"],
                      title="M3 runbook", size=20,
                      colors={i: S.GREY for i in range(6)}).move_to([0.2, -1.5, 0])
            rb_ref = mono("deploy/retrieve/README.md:95-96, 169, 172, 282-283", 20, S.GREY).next_to(
                rb, DOWN, buff=0.1).align_to(rb, LEFT)
            self.play(FadeIn(rb), FadeIn(rb_ref), run_time=0.5)
            vo.wait_until("After a green merge")
            ghost = Circle(radius=0.11, stroke_color=QUERY_C, stroke_width=3).move_to(tok).set_z_index(5)
            self.play(FadeOut(tok), FadeIn(ghost), run_time=0.2)
            self.play(Create(drop), run_time=0.3)
            self.play(ghost.animate.move_to(top(cd[0])), run_time=0.7)
            steps = [("build the deploy image", 1, [0]), ("log in to the registry", 2, [1]),
                     ("push the image", 3, [2]), ("and tell ECS", 4, [3, 4])]
            for anc, si, rows in steps:
                vo.wait_until(anc)
                sts = [cd[si]] + ([cd[5]] if si == 4 else [])
                self.play(ghost.animate.move_to(top(cd[si])),
                          *[s_.label.animate.set_color(S.WHITE) for s_ in sts],
                          *[rb.rows[r].animate.set_color(S.WHITE) for r in rows], run_time=0.5)
                if si == 4:
                    self.play(ghost.animate.move_to(top(cd[5])), run_time=0.4)
            vo.wait_until("Those are exactly")
            by_hand = sans("typed by hand in Milestone 3", 22, QUERY_C).next_to(rb, UP, buff=0.12).align_to(
                rb, RIGHT)
            self.play(FadeIn(by_hand), Indicate(rb.rows[:5], color=QUERY_C, scale_factor=1.02), run_time=0.9)

        # 2 ---------------------------------------------------------------- no AWS identity: the empty hat peg
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(rb), FadeOut(rb_ref), FadeOut(by_hand), ghost.animate.move_to(top(cd[0])),
                      *[s_.label.animate.set_color(S.GREY) for s_ in cd[1:]], run_time=0.6)
            peg = hat_peg().move_to([-5.4, -0.45, 0])
            peg_q = mono("?", 24, BAD_C).next_to(peg, RIGHT, buff=0.12)
            link = Line(cd[0].get_bottom(), peg.get_top() + UP * 0.05, color=S.GREY, stroke_width=2)
            self.play(Create(link), FadeIn(peg), FadeIn(peg_q), run_time=0.5)
            self.play(Wiggle(ghost), run_time=0.6)
            stop = VGroup(Line([-0.1, -0.1, 0], [0.1, 0.1, 0], color=BAD_C, stroke_width=4),
                          Line([-0.1, 0.1, 0], [0.1, -0.1, 0], color=BAD_C, stroke_width=4)).move_to(ghost)
            self.play(FadeIn(stop, scale=1.4), run_time=0.3)
            vo.wait_until("Giving it one")
            oidc = VGroup(sans("OIDC role for GitHub", 22, S.WHITE),
                          serif("worn for a few minutes per run", 22, S.GREY),
                          sans("= an IAM change (AGENTS.md rule 4)", 20, BAD_C)).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT)
            oidc.next_to(peg, DOWN, buff=0.35).align_to([-6.2, 0, 0], LEFT)
            inf = evidence_tag("inferred").next_to(oidc, DOWN, buff=0.2).align_to(oidc, LEFT)
            self.play(FadeIn(oidc, shift=UP * 0.1), run_time=0.6)
            self.play(FadeIn(inf), run_time=0.3)
            vo.wait_until("That is why")
            st = stamp("M5", BAD_C, size=30).move_to([-0.4, -1.1, 0])
            self.play(FadeIn(st, scale=1.6), run_time=0.4)
            note = sticky_note(["M5 list · design.md:767-772", "Deploy the whole app to the cloud",
                                "Deploy on merge, from CI", "Enforce ruff format"]).move_to([3.6, -1.6, 0])
            self.play(FadeIn(note, shift=DOWN * 0.15), run_time=0.5)

        # 3 ---------------------------------------------------------------- the merge door: required checks?
        with self.voiceover(SAY[2]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
            ctag2 = course_tag("L21", "25:40").to_corner(UR, buff=0.55)
            src = evidence_tag("notes", "4-ci-github-actions.md:776-788").to_corner(UL, buff=0.55)
            door = RoundedRectangle(width=1.7, height=2.6, corner_radius=0.08, stroke_color=S.WHITE,
                                    stroke_width=3).move_to([-2.3, 0.3, 0])
            knob = Dot(door.get_right() + LEFT * 0.25, radius=0.06, color=S.WHITE)
            dlab = VGroup(sans("merge into", 20, S.GREY), mono("milestone4", 22, S.WHITE)).arrange(
                DOWN, buff=0.06).next_to(door, UP, buff=0.15)
            lock = lock_glyph().move_to(door.get_center() + DOWN * 0.1)
            llab = sans("required checks?", 20, QUERY_C).next_to(door, DOWN, buff=0.15)
            self.play(FadeIn(src), FadeIn(ctag2), Create(door), FadeIn(knob), FadeIn(dlab), run_time=0.7)
            self.play(FadeIn(lock, scale=0.8), FadeIn(llab), run_time=0.4)
            vo.wait_until("whether GitHub actually blocks")
            pr = check_chip("PR: integration", "failed", size=20).move_to([-4.9, 0.3, 0])
            self.play(FadeIn(pr, shift=RIGHT * 0.2), run_time=0.4)
            self.play(pr.animate.next_to(door, LEFT, buff=0.15), run_time=0.7)
            self.play(Indicate(lock[2], color=QUERY_C, scale_factor=1.6), run_time=0.6)
            self.play(Indicate(lock[2], color=QUERY_C, scale_factor=1.6), run_time=0.6)
            X = 0.6
            vo.wait_until("The team asked Nadir")
            n1 = serif("asked: only Nadir can set them", 22, S.WHITE).move_to([0, 2.0, 0]).align_to([X, 0, 0], LEFT)
            self.play(FadeIn(n1, shift=LEFT * 0.1), run_time=0.4)
            vo.wait_until("and build must be")
            n2 = serif("build must be on the list:", 22, S.WHITE).move_to([0, 1.2, 0]).align_to([X, 0, 0], LEFT)
            sk = check_chip("build", "skipped", size=20).next_to(n2, DOWN, buff=0.25).align_to([X, 0, 0], LEFT)
            self.play(FadeIn(n2), FadeIn(sk), run_time=0.4)
            vo.wait_until("because a skipped")
            eq = sans("counts as", 20, S.GREY).next_to(sk, RIGHT, buff=0.25)
            ps = check_chip("passing", "passed", size=20).next_to(eq, RIGHT, buff=0.25)
            self.play(FadeIn(eq), TransformFromCopy(sk, ps), run_time=0.7)
            n3 = VGroup(sans("fallback rule:", 20, S.GREY), serif("never merge a red PR", 22, S.WHITE)
                        ).arrange(RIGHT, buff=0.15).move_to([0, -0.5, 0]).align_to([X, 0, 0], LEFT)
            self.play(FadeIn(n3), run_time=0.4)
            vo.wait_until("Nothing in the repository")
            unk = VGroup(evidence_tag("inferred", "set or not? unknown"),
                         mono("gh api …/branches/milestone4/protection", 20, GUESS_C)).arrange(
                DOWN, buff=0.15, aligned_edge=LEFT).move_to([0, -2.3, 0]).align_to([-3.9, 0, 0], LEFT)
            arr = Arrow([llab.get_x(), unk.get_top()[1], 0], llab.get_bottom(), buff=0.08, color=GUESS_C,
                        stroke_width=3)
            self.play(FadeIn(unk, shift=UP * 0.1), GrowArrow(arr), run_time=0.6)
            vo.wait_until("one read-only call")
            self.play(Indicate(unk[1], color=GUESS_C, scale_factor=1.05), run_time=0.8)

        # 4 ---------------------------------------------------------------- quick check q7
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
            ci2 = VGroup(*[station(n, True, width=1.6, color=PASS_CHIP_C if n == "14 checks" else RUNNER_C)
                           for n in ["push", "runner", "14 checks", "merge"]]).arrange(RIGHT, buff=0.35)
            cd2 = VGroup(*[station(n, False, width=1.3) for n in ["build", "push", "deploy"]]).arrange(RIGHT,
                                                                                                    buff=0.3)
            belt = VGroup(ci2, cd2).arrange(RIGHT, buff=0.55).move_to([0, -0.4, 0])
            if belt.width > 12.6:
                belt.scale_to_fit_width(12.6)
            lab_ci = sans("CI", 26, PASS_CHIP_C).next_to(ci2, DOWN, buff=0.25)
            lab_cd = sans("CD", 26, S.GREY).next_to(cd2, DOWN, buff=0.25)
            self.play(FadeIn(belt), FadeIn(lab_ci), FadeIn(lab_cd), run_time=0.6)
            vo.wait_until("Your list said")
            qc = quick_check("Your list said 'CI/CD'.\nWhich half do we have?").move_to([0, 2.2, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.5)
            vo.wait_until("Which half")
            self.wait(2)
            vo.wait_until("CI. The build")
            glow = SurroundingRectangle(VGroup(ci2, lab_ci), color=PASS_CHIP_C, buff=0.2, corner_radius=0.12,
                                        stroke_width=4)
            self.play(Create(glow), *[s_.rect.animate.set_fill(PASS_CHIP_C, 0.3) for s_ in ci2], run_time=0.6)
            ans = VGroup(serif("build builds, never pushes", 24, S.WHITE),
                         serif("nothing deploys on merge", 24, S.WHITE)).arrange(DOWN, buff=0.1).move_to(
                [0, -2.4, 0])
            vo.wait_until("The build job")
            self.play(FadeIn(ans[0]), Indicate(cd2[0].label, color=S.WHITE), run_time=0.5)
            vo.wait_until("and nothing deploys")
            self.play(FadeIn(ans[1]), run_time=0.4)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
