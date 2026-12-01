"""S17 · What green cannot prove (GreenLimits). TEAM NOTES docs/testing.md:219-227 (what the levels prove);
docs/milestone4/design.md:763-765; READ IN CODE src/voice/careonex_voice/smoke.py:9, 152 and justfile:58-59
(just smoke --expect-tool lookup_program_info: by hand, with AWS, never in CI); ci.yml:187 (eight targets, no deploy
image); deploy/retrieve/README.md:95-96 (the hand-built deploy image); TEAM NOTES 4-ci-github-actions.md:619-625 (why
no AWS keys in CI); READ IN CODE AGENTS.md:44 (rule 4: no IAM changes). Course versions: AC215 L9, 22:30; L23, 21:53.

1. 14 green chips; the ledger "Green proves" fills row by row, a pulse travelling up from the chips to each row.
2. "Green cannot prove", row by row (RED crosses).
3. Each "cannot" row gets an arrow to what covers it instead (people's runs, by hand).
4. Why no AWS keys in CI: a triptych (secret on a runner; 8-hour SSO vs a robot's empty hat peg; a cost meter
   and a red-when-slow chip).
5. The hook's WHITE bubble returns: its arrow goes to people's runs, none to a check. PONDER P5.
6. Answer: the 14 chips stay green; the empty knowledge base is caught only by the live test / just reval.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, FAKE_C, MONEY_C, NARRATION, PASS_CHIP_C, PERSON_WORDS_C, QUERY_C, RUNNER_C,
                    WAV_QUESTION, VMobject_tick, aws, course_tag, evidence_tag, fake_box, mono,
                    pause_and_ponder, runner_box, sans, serif, speech_bubble)

SAY = NARRATION["S17"]
ROW = 22  # ledger text size


# ------------------------------------------------------------------ local helpers
def green_strip(n: int = 14, s: float = 0.42) -> VGroup:
    """n small passed squares, each with a WHITE tick."""
    sq = VGroup()
    for _ in range(n):
        b = RoundedRectangle(width=s, height=s, corner_radius=0.07, stroke_color=PASS_CHIP_C,
                             stroke_width=1.8).set_fill(PASS_CHIP_C, 0.55)
        sq.add(VGroup(b, VMobject_tick(0.1, S.WHITE).move_to(b)))
    return sq.arrange(RIGHT, buff=0.1)


def cross(size: float = 0.11, color=BAD_C) -> VGroup:
    return VGroup(Line([-size, -size, 0], [size, size, 0], color=color, stroke_width=4),
                  Line([-size, size, 0], [size, -size, 0], color=color, stroke_width=4))


def ledger_row(text: str, ok: bool, color=S.WHITE) -> VGroup:
    mark = VMobject_tick(0.11, PASS_CHIP_C) if ok else cross()
    t = serif(text, ROW, color)
    g = VGroup(mark, t).arrange(RIGHT, buff=0.18)
    g.mark, g.text = mark, t
    return g


def key_glyph(color=QUERY_C, s: float = 1.0) -> VGroup:
    bow = Circle(radius=0.16 * s, stroke_color=color, stroke_width=4)
    shaft = Line(bow.get_right(), bow.get_right() + RIGHT * 0.55 * s, color=color, stroke_width=4)
    t1 = Line(shaft.get_end(), shaft.get_end() + DOWN * 0.14 * s, color=color, stroke_width=4)
    t2 = Line(shaft.get_end() + LEFT * 0.16 * s, shaft.get_end() + LEFT * 0.16 * s + DOWN * 0.1 * s, color=color,
              stroke_width=4)
    return VGroup(bow, shaft, t1, t2)


def person_glyph(color=S.WHITE) -> VGroup:
    head = Circle(radius=0.2, stroke_color=color, stroke_width=3)
    body = Arc(radius=0.36, start_angle=0, angle=PI, stroke_color=color, stroke_width=3)
    body.next_to(head, DOWN, buff=0.06)
    return VGroup(head, body)


def robot_glyph(color=RUNNER_C) -> VGroup:
    head = RoundedRectangle(width=0.5, height=0.42, corner_radius=0.06, stroke_color=color, stroke_width=3)
    eyes = VGroup(Dot(radius=0.04, color=color), Dot(radius=0.04, color=color)).arrange(RIGHT, buff=0.14
                                                                                       ).move_to(head)
    ant = VGroup(Line(head.get_top(), head.get_top() + UP * 0.14, color=color, stroke_width=2),
                 Dot(head.get_top() + UP * 0.16, radius=0.04, color=color))
    body = RoundedRectangle(width=0.7, height=0.4, corner_radius=0.06, stroke_color=color, stroke_width=3)
    body.next_to(head, DOWN, buff=0.06)
    return VGroup(head, eyes, ant, body)


def hat_peg(color=S.GREY) -> VGroup:
    """An empty hat peg on a wall strip: the identity a robot would need and does not have."""
    wall = Line(LEFT * 0.45, RIGHT * 0.45, color=color, stroke_width=3)
    peg = Line(ORIGIN, DOWN * 0.22 + RIGHT * 0.12, color=color, stroke_width=4)
    knob = Dot(peg.get_end(), radius=0.05, color=color)
    return VGroup(wall, peg, knob)


def soft_box(lines, color=S.WHITE, size=ROW, width=None) -> VGroup:
    t = VGroup(*[serif(ln, size, color) for ln in lines]).arrange(DOWN, buff=0.08)
    r = RoundedRectangle(width=width or t.width + 0.5, height=t.height + 0.4, corner_radius=0.12,
                         stroke_color=color, stroke_width=2.2).move_to(t)
    g = VGroup(r, t)
    g.frame = r
    return g


class GreenLimits(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- what green proves
        with self.voiceover(SAY[0]) as vo:
            strip = green_strip().move_to([1.0, -2.85, 0])
            strip_l = sans("14 green checks", 22, PASS_CHIP_C).next_to(strip, LEFT, buff=0.35)
            notes = evidence_tag("notes", "docs/testing.md:219-227").to_corner(UL, buff=0.55)
            ctag = course_tag("L9", "22:30").to_corner(UR, buff=0.55)
            self.play(LaggedStart(*[FadeIn(c, scale=0.6) for c in strip], lag_ratio=0.06), FadeIn(strip_l),
                      run_time=1.2)
            self.play(FadeIn(notes), FadeIn(ctag), run_time=0.4)
            head_p = serif("Green proves", 28, PASS_CHIP_C).move_to([-3.6, 2.45, 0]).align_to([-6.2, 0, 0], LEFT)
            self.play(FadeIn(head_p), run_time=0.4)
            proves = ["the page", "the bridge", "the WebSocket", "the tool call", "the API's contract",
                      "the API key check", "all 8 images in the compose file build"]
            anchors = ["the page", "the bridge", "the WebSocket", "the tool call", "the API's contract",
                       "and its key", "and every image"]
            prow = VGroup()
            for i, (txt, anc) in enumerate(zip(proves, anchors)):
                vo.wait_until(anc)
                r = ledger_row(txt, True).move_to([0, 1.85 - i * 0.53, 0]).align_to([-6.2, 0, 0], LEFT)
                src = strip[2 * i].get_top()
                pulse = Dot(src, radius=0.07, color=PASS_CHIP_C)
                self.add(pulse)
                self.play(pulse.animate.move_to(r.mark.get_center()), run_time=0.35, rate_func=smooth)
                self.remove(pulse)
                self.play(FadeIn(r, shift=RIGHT * 0.15), run_time=0.25)
                prow.add(r)

        # 2 ---------------------------------------------------------------- what green cannot prove
        with self.voiceover(SAY[1]) as vo:
            head_c = serif("Green cannot prove", 28, BAD_C).move_to([3.0, 2.45, 0]).align_to([0.5, 0, 0], LEFT)
            self.play(FadeIn(head_c), run_time=0.4)
            cannots = ["Nova hears, speaks, calls the tool", "Bedrock ranks well on the real index",
                       "the real key and real permissions", "the deploy image, model inside",
                       "other browsers, real microphones"]
            anchors = ["That Nova", "That Bedrock", "That the real key", "And CI never builds", None]
            crow = VGroup()
            for i, (txt, anc) in enumerate(zip(cannots, anchors)):
                if anc:
                    vo.wait_until(anc)
                r = ledger_row(txt, False).move_to([0, 1.85 - i * 0.53, 0]).align_to([0.5, 0, 0], LEFT)
                self.play(FadeIn(r, shift=LEFT * 0.15), run_time=0.4)
                crow.add(r)
            vo.wait_until("And CI never builds")
            dep = mono("deploy image: never built in CI", 20, S.GREY).next_to(crow, DOWN, buff=0.45
                                                                                    ).align_to(crow, LEFT)
            self.play(FadeIn(dep), Indicate(crow[3], color=BAD_C), run_time=0.8)

        # 3 ---------------------------------------------------------------- covered by people's runs
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(prow, head_p, dep, notes, ctag, strip, strip_l)), run_time=0.5)
            ys = [1.8, 0.2, -0.55, -1.3, -2.05]
            self.play(head_c.animate.move_to([0, 3.1, 0]).align_to([-6.2, 0, 0], LEFT),
                      *[r.animate.move_to([0, y, 0]).align_to([-6.2, 0, 0], LEFT) for r, y in zip(crow, ys)],
                      run_time=0.8)
            head_b = serif("checked by people, by hand", 28, PERSON_WORDS_C).move_to([0, 3.1, 0]).align_to(
                [0.25, 0, 0], LEFT)
            self.play(FadeIn(head_b), run_time=0.4)
            X0 = 0.25

            def cover(mobs, row, y=None):
                g = VGroup(*mobs).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
                g.move_to([0, row.get_center()[1] if y is None else y, 0]).align_to([X0, 0, 0], LEFT)
                return g

            def arrow_to(row, target_y):
                return Arrow(row.get_right() + RIGHT * 0.05, [X0 - 0.05, target_y, 0], buff=0.1, color=S.GREY,
                             stroke_width=3, max_tip_length_to_length_ratio=0.15)

            vo.wait_until("the fifty-case")
            c_val = cover([serif("50-case validation run", ROW)], crow[0], y=2.4)
            a0 = arrow_to(crow[0], 2.4)
            self.play(GrowArrow(a0), FadeIn(c_val, shift=RIGHT * 0.15), run_time=0.6)
            vo.wait_until("the retrieval evaluation")
            c_rev = cover([VGroup(mono("just reval", 22), serif("(retrieval evaluation)", 20, S.GREY)
                                  ).arrange(RIGHT, buff=0.2)], crow[1])
            a1 = arrow_to(crow[1], crow[1].get_center()[1])
            self.play(GrowArrow(a1), FadeIn(c_rev, shift=RIGHT * 0.15), run_time=0.6)
            vo.wait_until("the live test")
            c_live = cover([VGroup(serif("live test:", ROW), mono("test_live_api.py · 5", 20)).arrange(
                RIGHT, buff=0.18)], crow[2])
            a2 = arrow_to(crow[2], crow[2].get_center()[1])
            self.play(GrowArrow(a2), FadeIn(c_live, shift=RIGHT * 0.15), run_time=0.6)
            vo.wait_until("a smoke run")
            c_smoke = cover([mono("just smoke --expect-tool", 20, QUERY_C),
                             mono("     lookup_program_info", 20, QUERY_C)], crow[0], y=1.65)
            a0b = arrow_to(crow[0], 1.65)
            self.play(GrowArrow(a0b), FadeIn(c_smoke, shift=RIGHT * 0.15), run_time=0.6)
            vo.wait_until("and screenshots")
            c_shot = cover([serif("4 screenshots of a real call (11-26)", ROW)], crow[0], y=0.95)
            a0c = arrow_to(crow[0], 0.95)
            self.play(GrowArrow(a0c), FadeIn(c_shot, shift=RIGHT * 0.15), run_time=0.6)
            c_dep = cover([serif("M3 runbook: built by hand", ROW)], crow[3])
            c_br = cover([serif("manual check in Chrome and Edge", ROW)], crow[4])
            a3, a4 = arrow_to(crow[3], crow[3].get_center()[1]), arrow_to(crow[4], crow[4].get_center()[1])
            self.play(GrowArrow(a3), GrowArrow(a4), FadeIn(c_dep), FadeIn(c_br), run_time=0.6)
            foot = sans("by hand · with AWS · never in CI", 22, S.GREY).move_to([1.0, -2.85, 0]).align_to(
                [X0, 0, 0], LEFT)
            self.play(FadeIn(foot), run_time=0.4)

        # 4 ---------------------------------------------------------------- why CI has no AWS keys
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
            ttl = serif("Why CI has no AWS keys", 30, S.WHITE).to_corner(UL, buff=0.55)
            ctag2 = course_tag("L23", "21:53").to_corner(UR, buff=0.55)
            src = evidence_tag("notes", "4-ci-github-actions.md:619-625").to_corner(DL, buff=0.55)
            self.play(FadeIn(ttl), FadeIn(ctag2), FadeIn(src), run_time=0.5)
            dividers = VGroup(*[DashedLine([x, 2.3, 0], [x, -2.4, 0], color=S.GREY_DARK, stroke_width=2)
                                for x in (-2.2, 2.2)])
            self.play(Create(dividers), run_time=0.4)
            # panel 1: a secret on a runner
            vo.wait_until("A secret in CI")
            rb = runner_box(width=3.6, height=1.7, sub=None, size=20).move_to([-4.4, 1.2, 0])
            key = key_glyph().move_to(rb.frame.get_center() + DOWN * 0.05)
            klab = mono("AWS_SECRET", 20, QUERY_C).next_to(key, DOWN, buff=0.12)
            self.play(FadeIn(rb), FadeIn(key), FadeIn(klab), run_time=0.5)
            readers = VGroup(sans("every branch's PR code", 20, S.WHITE), sans("every action", 20, S.WHITE),
                             sans("every test", 20, S.WHITE)).arrange(DOWN, buff=0.25).move_to([-4.4, -0.8, 0])
            hooks = VGroup(*[Arrow(r.get_top(), klab.get_bottom(), buff=0.1, color=BAD_C, stroke_width=2.5,
                                   max_tip_length_to_length_ratio=0.12) for r in readers[:1]])
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in readers], lag_ratio=0.3), run_time=0.8)
            self.play(GrowArrow(hooks[0]), key.animate.set_color(BAD_C), run_time=0.5)
            cap1 = serif("readable by all of them", 22, BAD_C).move_to([-4.4, -2.1, 0])
            self.play(FadeIn(cap1), run_time=0.3)
            # panel 2: 8-hour badge vs empty hat peg
            vo.wait_until("Our logins")
            per = person_glyph().move_to([-1.0, 1.0, 0])
            badge = VGroup(RoundedRectangle(width=1.3, height=0.42, corner_radius=0.08, stroke_color=QUERY_C,
                                            stroke_width=2), mono("SSO 8 h", 20, QUERY_C))
            badge[1].move_to(badge[0])
            badge.next_to(per, DOWN, buff=0.18)
            plab = sans("a person", 20, S.GREY).next_to(badge, DOWN, buff=0.12)
            self.play(FadeIn(per), FadeIn(badge, scale=0.8), FadeIn(plab), run_time=0.5)
            # the badge's clock runs out
            bar = Line(badge.get_corner(DL) + DOWN * 0.08, badge.get_corner(DR) + DOWN * 0.08, color=QUERY_C,
                       stroke_width=4)
            self.add(bar)
            self.play(bar.animate.put_start_and_end_on(bar.get_start(), bar.get_start() + RIGHT * 0.01),
                      run_time=1.0, rate_func=linear)
            self.remove(bar)
            vo.wait_until("and a robot identity")
            rob = robot_glyph().move_to([1.1, 0.95, 0])
            peg = hat_peg().next_to(rob, UP, buff=0.3)
            rlab = sans("CI robot", 20, S.GREY).next_to(rob, DOWN, buff=0.12).align_to(plab, DOWN)
            q = mono("?", 24, BAD_C).next_to(peg, RIGHT, buff=0.1)
            self.play(FadeIn(rob), FadeIn(peg), FadeIn(rlab), FadeIn(q), run_time=0.5)
            iam = VGroup(sans("IAM user or OIDC role", 20, BAD_C), sans("= an IAM change: not ours", 20, BAD_C),
                         mono("AGENTS.md:44, rule 4", 20, S.GREY)).arrange(DOWN, buff=0.08)
            iam_bg = RoundedRectangle(width=iam.width + 0.3, height=iam.height + 0.25, corner_radius=0.1,
                                      stroke_color=BAD_C, stroke_width=2).move_to(iam)
            iam_g = VGroup(iam_bg, iam).move_to([0, -1.3, 0])
            self.play(FadeIn(iam_g, shift=UP * 0.1), run_time=0.5)
            # panel 3: a meter on every push, red when Bedrock is slow
            vo.wait_until("And a test that costs")
            pushes = VGroup(*[mono("push", 20, S.WHITE) for _ in range(3)]).arrange(DOWN, buff=0.3
                                                                                   ).move_to([3.3, 1.0, 0])
            meter_bg = RoundedRectangle(width=1.6, height=0.7, corner_radius=0.1, stroke_color=MONEY_C,
                                        stroke_width=2.5).move_to([5.3, 1.0, 0])
            meter_l = sans("Bedrock $", 20, MONEY_C).next_to(meter_bg, UP, buff=0.12)
            val = ValueTracker(0)
            num = always_redraw(lambda: mono(f"{val.get_value():.2f}", 24, MONEY_C).move_to(meter_bg))
            self.play(FadeIn(meter_bg), FadeIn(meter_l), FadeIn(num), run_time=0.4)
            for i, p in enumerate(pushes):
                self.play(FadeIn(p, shift=RIGHT * 0.2), val.animate.set_value(0.37 * (i + 1)), run_time=0.45)
            vo.wait_until("and fails whenever")
            slow = check_red("Bedrock slow → red").move_to([4.4, -1.1, 0])
            self.play(FadeIn(slow, scale=0.9), run_time=0.5)
            cap3 = serif("a bad gate", 24, BAD_C).move_to([4.4, -2.1, 0])
            self.play(FadeIn(cap3), run_time=0.3)

        # 5 ---------------------------------------------------------------- the hook's bubble returns
        with self.voiceover(SAY[4]) as vo:
            num.clear_updaters()
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
            bub = speech_bubble(WAV_QUESTION, width=4.6, size=22).move_to([-3.4, 0.6, 0])
            heard = sans("is a real voice question heard?", 22, S.GREY).next_to(bub, DOWN, buff=0.45)
            checks = VGroup(green_strip(14, 0.3)).move_to([3.6, 1.9, 0])
            checks_l = sans("14 green checks", 20, PASS_CHIP_C).next_to(checks, DOWN, buff=0.12)
            people = soft_box(["validation run", "real-call screenshots"], PERSON_WORDS_C).move_to([3.6, -0.8, 0])
            self.play(FadeIn(bub, shift=UP * 0.1), FadeIn(heard), run_time=0.6)
            self.play(FadeIn(checks), FadeIn(checks_l), FadeIn(people), run_time=0.5)
            dash = DashedLine(bub.get_right() + UP * 0.2, checks_l.get_left() + LEFT * 0.15, color=S.GREY,
                              stroke_width=3)
            x = cross(0.18).move_to(dash.get_center())
            solid = Arrow(bub.get_right() + DOWN * 0.2, people.get_left(), buff=0.15, color=PERSON_WORDS_C,
                          stroke_width=4)
            self.play(GrowArrow(solid), run_time=0.6)
            vo.wait_until("never by a green check")
            self.play(Create(dash), run_time=0.4)
            self.play(FadeIn(x, scale=1.5), run_time=0.3)
            vo.wait_until("Your turn")
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
        ponder = pause_and_ponder(self, "Tonight someone empties the real\nBedrock knowledge base. Which of\n"
                                        "the 14 checks turn red?", seconds=8)

        # 6 ---------------------------------------------------------------- answer: none of them
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(ponder), run_time=0.5)
            strip = green_strip().move_to([0, 2.3, 0])
            none = serif("still 14 green", 26, PASS_CHIP_C).next_to(strip, DOWN, buff=0.2)
            self.play(FadeIn(strip), run_time=0.5)
            self.play(Indicate(strip, color=PASS_CHIP_C, scale_factor=1.05), FadeIn(none), run_time=0.8)
            kb = aws("BEDROCK", "knowledge base", "emptied tonight", width=3.4).move_to([3.6, -0.6, 0])
            fk = fake_box("mock retrieve", "and FakeBedrock", width=3.4).move_to([-3.6, -0.6, 0])
            fk[1].become(sans("FAKE", 20, FAKE_C).move_to(fk[1]).align_to(fk[1], LEFT))
            vo.wait_until("CI never touches")
            self.play(FadeIn(kb), run_time=0.4)
            self.play(kb.name.animate.set_opacity(0.35), run_time=0.4)
            d = DashedLine(none.get_bottom() + RIGHT * 0.6 + DOWN * 0.1, kb.get_top() + UP * 0.1, color=S.GREY,
                           stroke_width=3)
            xx = cross(0.16).move_to(d.get_center())
            self.play(Create(d), FadeIn(xx), run_time=0.5)
            vo.wait_until("every search in CI")
            s1 = Arrow(none.get_bottom() + LEFT * 0.6 + DOWN * 0.05, fk.get_top(), buff=0.1, color=FAKE_C,
                       stroke_width=3)
            self.play(FadeIn(fk), GrowArrow(s1), run_time=0.6)
            for _ in range(2):
                tok = Dot(s1.get_start(), radius=0.08, color=QUERY_C)
                self.add(tok)
                self.play(tok.animate.move_to(s1.get_end()), run_time=0.45)
                self.remove(tok)
            vo.wait_until("The live test")
            hand = soft_box(["live test · just reval", "run by hand"], PERSON_WORDS_C).move_to([3.6, -2.55, 0])
            up = Arrow(hand.get_top(), kb.get_bottom(), buff=0.1, color=PERSON_WORDS_C, stroke_width=4)
            self.play(FadeIn(hand, shift=UP * 0.1), run_time=0.4)
            self.play(GrowArrow(up), Indicate(kb.frame, color=BAD_C), run_time=0.7)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)


def check_red(label: str) -> VGroup:
    """A RED failed chip with a free-form label."""
    from common import check_chip
    return check_chip(label, "failed", size=20)
