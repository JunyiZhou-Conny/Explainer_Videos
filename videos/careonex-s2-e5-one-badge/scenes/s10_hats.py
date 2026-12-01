"""S10 · Hats for machines (HatRack).

0. Part 2 title card; the doors strip appears. The WHITE badge flips over and is a hat: a role, worn for a while;
   brim tag "may be worn by: people who passed SSO + MFA".
1. The rack of six AC215-* hats (TEAM_SETUP.md:483-514). STS prints the same three-slot card for you and a machine.
   Every hat has two tags: brim = trust policy, crown = permission policy. The KB hat: brim bedrock.amazonaws.com,
   only from this account; crown list/read the KB bucket, s3vectors:* on ac215-*, invoke Titan v2.
2. Hats drop onto machines: KB role -> Bedrock ingestion robot (M2, 10-03); SageMaker role -> training bench
   (M3, 11-04); SchedulerRole -> a dotted alarm clock (may only start ac215-* pipelines; no schedule ever set).
3. The three ECS hats grouped: "three hats for one container in the cloud - opened in E9"; GREY side card on
   service-linked roles (as-built/README.md:44-47); all six made by Nadir.
4. Quick check q4.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BADGE_C, CONT_C, ERR_C, HATS, NADIR_C, NARRATION, OK_C, QUESTION_C, answer_card, badge,
                    chip, clock_face, course_tag, doors_tracker, evidence_tag, hat, mono, quick_check, sans, serif)

SAY = NARRATION["S10"]

RACK_X = -6.25
ROW_YS = [2.2 - 0.78 * i for i in range(6)]
RIGHT_X = 3.9          # centre of the right-hand stage


def tag_card(head: str, body: str, width: float = 5.6, color: str = BADGE_C, size: float = 22) -> VGroup:
    """A hat tag: a small GREY header over a serif body, on a dark rounded card. .body, .bg, .head."""
    h = sans(head, 20, S.GREY)
    b = serif(body, size, color)
    inner = VGroup(h, b).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    bg = RoundedRectangle(width=width, height=inner.height + 0.36, corner_radius=0.12, stroke_color=color,
                          stroke_width=2).set_fill(S.BG, 0.95)
    inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.2)
    g = VGroup(bg, h, b)
    g.bg, g.head, g.body = bg, h, b
    return g


def robot(color: str = AWS_C) -> VGroup:
    head = RoundedRectangle(width=0.7, height=0.52, corner_radius=0.1, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.2)
    eyes = VGroup(Dot(radius=0.06, color=color), Dot(radius=0.06, color=color)).arrange(RIGHT, buff=0.2).move_to(head)
    body = RoundedRectangle(width=0.95, height=0.62, corner_radius=0.1, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.12).next_to(head, DOWN, buff=0.06)
    arm_l = Line(body.get_left() + UP * 0.1, body.get_left() + LEFT * 0.3 + DOWN * 0.15, color=color, stroke_width=3)
    arm_r = Line(body.get_right() + UP * 0.1, body.get_right() + RIGHT * 0.3 + DOWN * 0.15, color=color,
                 stroke_width=3)
    g = VGroup(head, eyes, body, arm_l, arm_r)
    g.head = head
    return g


def bench(color: str = AWS_C) -> VGroup:
    top = Rectangle(width=1.4, height=0.1, stroke_color=color, stroke_width=2).set_fill(color, 0.5)
    legs = VGroup(Line(top.get_corner(DL) + RIGHT * 0.12, top.get_corner(DL) + RIGHT * 0.12 + DOWN * 0.55,
                       color=color, stroke_width=3),
                  Line(top.get_corner(DR) + LEFT * 0.12, top.get_corner(DR) + LEFT * 0.12 + DOWN * 0.55,
                       color=color, stroke_width=3))
    gpu = RoundedRectangle(width=0.9, height=0.5, corner_radius=0.06, stroke_color=color,
                           stroke_width=2.5).set_fill(color, 0.2).next_to(top, UP, buff=0)
    lab = sans("GPU", 20, color).move_to(gpu)
    g = VGroup(top, legs, gpu, lab)
    g.head = gpu
    return g


def alarm_clock(color: str = AWS_C) -> VGroup:
    face = clock_face(radius=0.38, color=color, hand_angle=2.2)
    face[0].set_stroke(opacity=0)
    ring = DashedVMobject(Circle(radius=0.38, stroke_color=color, stroke_width=2.5), num_dashes=18)
    ring.move_to(face[0])
    bells = VGroup(*[Circle(radius=0.12, stroke_color=color, stroke_width=2.5)
                     .move_to(face[0].get_center() + 0.42 * np.array([np.cos(a), np.sin(a), 0]))
                     for a in (PI * 0.72, PI * 0.28)])
    feet = VGroup(*[Line(face[0].get_center() + 0.36 * np.array([np.cos(a), np.sin(a), 0]),
                         face[0].get_center() + 0.52 * np.array([np.cos(a), np.sin(a), 0]),
                         color=color, stroke_width=2.5) for a in (-PI * 0.72, -PI * 0.28)])
    g = VGroup(face, ring, bells, feet)
    g.head = VGroup(bells)
    return g


def ev(kind: str, note: str) -> VGroup:
    """Evidence tag with its note on a second line (keeps it narrow)."""
    t = evidence_tag(kind)
    n = serif(note, 20, S.GREY)
    return VGroup(t, n).arrange(DOWN, buff=0.08, aligned_edge=LEFT)


def at_right(m, y: float, x_right: float = 6.45):
    """Put m with its right edge at x_right and its centre at height y."""
    m.move_to([0, y, 0])
    m.shift(RIGHT * (x_right - m.get_right()[0]))
    return m


class HatRack(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- Part 2 title; the badge is a hat
        with self.voiceover(SAY[0]) as vo:
            t1 = serif("Part 2 · The doors", 52)
            t2 = serif("a machine needs a badge too", 28, S.GREY).next_to(t1, DOWN, buff=0.3)
            self.play(FadeIn(t1, shift=UP * 0.2), FadeIn(t2), run_time=0.8)
            vo.wait_until("Start with a confession")
            strip = doors_tracker()
            strip.shift(DOWN * (strip.get_top()[1] - 3.5))
            self.play(FadeOut(VGroup(t1, t2)), FadeIn(strip, shift=DOWN * 0.15), run_time=0.7)
            b = badge(scale=1.3).move_to([0, 0.6, 0])
            b_lab = sans("your AC215 badge", 22, BADGE_C).next_to(b, DOWN, buff=0.2)
            self.play(FadeIn(b, scale=0.9), FadeIn(b_lab), run_time=0.6)
            vo.wait_until("It is a hat too")
            self.play(b.animate.stretch(0.02, 0), FadeOut(b_lab), run_time=0.45, rate_func=rate_functions.ease_in_sine)
            h0 = hat(width=2.4).move_to([0, 0.8, 0])
            w0 = h0.width
            h0.stretch(0.02, 0)
            self.remove(b)
            self.add(h0)
            self.play(h0.animate.stretch_to_fit_width(w0), run_time=0.45, rate_func=rate_functions.ease_out_sine)
            h0_lab = mono("AWSReservedSSO_AC215_<…>", 22, BADGE_C).next_to(h0, DOWN, buff=0.2)
            self.play(FadeIn(h0_lab, shift=UP * 0.1), run_time=0.4)
            vo.wait_until("a role, worn for a while")
            role = chip("a role · worn for a while (8 h)", BADGE_C, size=22, mono_font=False, fill=0.06)
            role.next_to(h0, UP, buff=0.4)
            self.play(FadeIn(role, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("and its tag says who may wear it")
            brim = tag_card("INSIDE THE BRIM · who may wear it", "people who passed SSO + MFA", width=5.4)
            brim.next_to(h0_lab, DOWN, buff=0.35)
            self.play(Indicate(h0.brim, color=QUESTION_C), FadeIn(brim, shift=UP * 0.15), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(h0, h0_lab, role, brim)), run_time=0.5)

        # 1 ---------------------------------------------------------------- the rack; two tags; the KB hat
        pole = Line([RACK_X, 2.75, 0], [RACK_X, -2.25, 0], color=S.GREY, stroke_width=5)
        base = Line([RACK_X - 0.35, -2.25, 0], [RACK_X + 0.35, -2.25, 0], color=S.GREY, stroke_width=5)
        rows, hats, labels = VGroup(), VGroup(), VGroup()
        for (name, _, _), y in zip(HATS, ROW_YS):
            peg = Line([RACK_X, y + 0.05, 0], [RACK_X + 0.35, y + 0.05, 0], color=S.GREY, stroke_width=3)
            hh = hat(width=0.62).move_to([RACK_X + 0.6, y, 0])
            lab = mono(name, 20, BADGE_C).next_to(hh, RIGHT, buff=0.22)
            rows.add(VGroup(peg, hh, lab))
            hats.add(hh)
            labels.add(lab)
        rack = VGroup(pole, base, rows)
        src = at_right(evidence_tag("notes", "TEAM_SETUP.md:483-498"), -3.2)
        ctag = at_right(course_tag("AC215 L14, 15:13"), -2.6)
        with self.voiceover(SAY[1]) as vo:
            self.play(Create(pole), Create(base), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.15), run_time=1.4)
            vo.wait_until("Nobody owns it")
            hand = hats[3].copy()
            self.play(hand.animate.shift(RIGHT * 0.5 + UP * 0.25), run_time=0.4)
            self.play(hand.animate.move_to(hats[3]), run_time=0.4)
            self.remove(hand)
            vo.wait_until("and STS prints")
            you = badge(hours=False, scale=0.92).move_to([RIGHT_X - 1.4, 1.2, 0])
            mach = badge(hours=False, scale=0.92).move_to([RIGHT_X + 1.4, 1.2, 0])
            you_l = sans("you", 22, BADGE_C).next_to(you, DOWN, buff=0.15)
            mach_l = sans("a machine", 22, AWS_C).next_to(mach, DOWN, buff=0.15)
            same = serif("STS prints the same three-slot card", 22).move_to([RIGHT_X, -0.4, 0])
            self.play(FadeIn(you, shift=DOWN * 0.2), FadeIn(you_l), run_time=0.5)
            self.play(TransformFromCopy(you, mach), FadeIn(mach_l), run_time=0.7)
            self.play(Indicate(you.slots, color=QUESTION_C), Indicate(mach.slots, color=QUESTION_C),
                      FadeIn(same), run_time=0.8)
            vo.wait_until("Every hat carries two tags")
            big = hat(width=2.0).move_to([RIGHT_X, 0.55, 0])
            crown = tag_card("ON THE CROWN · permission policy", "what it lets the wearer do", width=5.2)
            crown.next_to(big, UP, buff=0.3)
            brim = tag_card("INSIDE THE BRIM · trust policy", "who may wear it", width=5.2)
            self.play(FadeOut(VGroup(you, mach, you_l, mach_l, same)), FadeIn(big, scale=0.8), run_time=0.6)
            vo.wait_until("Inside the brim")
            brim.next_to(big, DOWN, buff=0.6)
            self.play(Indicate(big.brim, color=QUESTION_C), FadeIn(brim, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("On the crown")
            self.play(Indicate(big.crown, color=QUESTION_C), FadeIn(crown, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("Take the knowledge base hat")
            big_lab = mono("AC215-KnowledgeBaseRole", 20, QUESTION_C).next_to(big, DOWN, buff=0.15)
            self.play(labels[0].animate.set_color(QUESTION_C), Indicate(hats[0], color=QUESTION_C),
                      TransformFromCopy(labels[0], big_lab), run_time=0.9)
            self.play(FadeIn(src), FadeIn(ctag), run_time=0.4)
            vo.wait_until("Its brim says")
            # flip the hat: the brim tag fills in
            self.play(big.animate.stretch(0.02, 0), run_time=0.3)
            self.play(big.animate.stretch(50, 0), run_time=0.3)
            brim2 = tag_card("INSIDE THE BRIM · trust policy", "bedrock.amazonaws.com,\nonly from this account",
                             width=5.2).move_to(brim, aligned_edge=UP)
            self.play(Transform(brim, brim2), run_time=0.7)
            vo.wait_until("Its crown says")
            crown2 = tag_card("ON THE CROWN · permission policy",
                              "list / read the knowledge bucket\ns3vectors:* on ac215-*\ninvoke Titan v2",
                              width=5.2)
            crown2.next_to(big, UP, buff=0.3)
            self.play(Transform(crown, crown2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(big, big_lab, brim, crown, src, ctag)), labels[0].animate.set_color(BADGE_C),
                  run_time=0.5)

        # 2 ---------------------------------------------------------------- hats drop onto machines
        with self.voiceover(SAY[2]) as vo:
            p_chip = chip("a person: password + phone", BADGE_C, size=20, mono_font=False, fill=0.05)
            m_chip = chip("a machine: no face", AWS_C, size=20, mono_font=False, fill=0.05)
            heads = VGroup(p_chip, m_chip).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([RIGHT_X, 2.2, 0])
            self.play(FadeIn(p_chip, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("A training job has no face")
            self.play(FadeIn(m_chip, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("so its hat names the AWS service")
            names = tag_card("SO ITS HAT NAMES A SERVICE", "sagemaker.amazonaws.com", width=4.6, color=AWS_C)
            names.next_to(heads, DOWN, buff=0.25).align_to(heads, LEFT)
            self.play(FadeIn(names, shift=DOWN * 0.1), run_time=0.5)

            machines = [(robot(), 0, "Bedrock ingestion", "M2 · 10-03", AWS_C),
                        (bench(), 1, "SageMaker training bench", "M3 · 11-04", AWS_C),
                        (alarm_clock(), 5, "only ac215-* pipelines", "no schedule ever set", S.GREY)]
            ys = [1.35, -0.45, -2.25]
            anchors = ["The knowledge base hat went to", "The SageMaker hat went to", "The scheduler hat may only"]
            placed = VGroup()
            for (mob, hi, l1, l2, col), y, an in zip(machines, ys, anchors):
                vo.wait_until(an)
                if hi == 0:
                    self.play(FadeOut(VGroup(heads, names)), run_time=0.4)
                mob.move_to([1.85, y - 0.15, 0])
                t1 = serif(l1, 22, col if col != S.GREY else BADGE_C)
                t2 = sans(l2, 20, S.GREY if hi != 5 else ERR_C)
                txt = VGroup(t1, t2).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(mob, RIGHT, buff=0.55)
                txt.align_to([2.75, 0, 0], LEFT)
                self.play(FadeIn(mob, shift=UP * 0.15), run_time=0.45)
                flying = hats[hi].copy()
                target = mob.head.get_top() + UP * flying.height / 2
                self.play(labels[hi].animate.set_color(QUESTION_C), run_time=0.2)
                self.play(flying.animate(path_arc=-0.6).move_to(target), run_time=0.8)
                self.play(FadeIn(txt, shift=LEFT * 0.1), labels[hi].animate.set_color(BADGE_C), run_time=0.45)
                placed.add(mob, flying, txt)
            self.play(Wiggle(machines[2][0]), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(placed), run_time=0.5)

        # 3 ---------------------------------------------------------------- three ECS hats; service-linked roles
        with self.voiceover(SAY[3]) as vo:
            ecs = VGroup(rows[2], rows[3], rows[4])
            box = SurroundingRectangle(ecs, color=CONT_C, buff=0.12, corner_radius=0.12, stroke_width=3)
            self.play(Create(box), *[labels[i].animate.set_color(CONT_C) for i in (2, 3, 4)], run_time=0.7)
            group_card = tag_card("ONE GROUPED CARD", "three hats for one container\nin the cloud: opened in E9",
                                  width=5.0, color=CONT_C)
            slr = tag_card("SERVICE-LINKED ROLES", "hats AWS makes for itself\n(auto scaling, ECS, load balancer)",
                           width=5.0, color=S.GREY)
            slr_src = ev("notes", "as-built/README.md:44-47")
            nadir = tag_card("WHO MADE THEM", "all six: Nadir,\neach for one kind of machine", width=5.0,
                             color=NADIR_C)
            col = VGroup(group_card, slr, slr_src, nadir).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            col.move_to([3.95, 0.3, 0])
            link = Line(box.get_right(), group_card.get_left(), color=CONT_C, stroke_width=2.5)
            self.play(Create(link), FadeIn(group_card, shift=LEFT * 0.15), run_time=0.7)
            vo.wait_until("AWS also makes hats for itself")
            self.play(FadeIn(slr, shift=UP * 0.1), FadeIn(slr_src), run_time=0.6)
            vo.wait_until("But all six of ours were made by Nadir")
            self.play(FadeIn(nadir, shift=UP * 0.1),
                      LaggedStart(*[Indicate(h, color=NADIR_C) for h in hats], lag_ratio=0.12), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(box, link, group_card, slr, slr_src, nadir)),
                  *[labels[i].animate.set_color(BADGE_C) for i in (2, 3, 4)], run_time=0.5)

        # 4 ---------------------------------------------------------------- quick check q4
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Who may wear\nAC215-KnowledgeBaseRole,\nand who may not?", width=5.6)
            qc.move_to([RIGHT_X, 0.6, 0])
            self.play(FadeIn(qc, scale=0.95), labels[0].animate.set_color(QUESTION_C), run_time=0.5)
            vo.wait_until("Only Bedrock")
            ans = answer_card("Only Bedrock,\nonly for our account.\nNot you, not a container.", width=5.6)
            ans.move_to(qc)
            self.play(FadeOut(qc), FadeIn(ans), labels[0].animate.set_color(OK_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
