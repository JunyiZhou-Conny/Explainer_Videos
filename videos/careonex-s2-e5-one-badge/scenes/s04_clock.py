"""S04 · The 8-hour clock, and the gate on just up.

1. One day: the WHITE badge signs envelopes to Bedrock at 9:00, 11:00, 14:00; at 17:30 the next bounces RED
   ExpiredToken (station 5).
2. Two clocks: role keys on the badge (8 h) vs the sign-in session on the token file; the CLI re-mints role keys
   through STS while the sign-in lives (INFERRED).
3. aws sso login re-runs stations 3-5; a new badge; the clock is a feature (TEAM_SETUP.md:549).
4. Station 7, the gate in the justfile (justfile:13-15, READ IN CODE; born-on 11-23 · Conny · 3fa3d40).
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, BADGE_C, BORN, ERR_C, NADIR_C, OK_C, ROUTE_C, STATIONS, STORE_C, aws_box, badge,
                    born_on, card, chip, clock_face, envelope, evidence_tag, gate, inferred, mark_bad, mark_ok, mono,
                    NARRATION, sans, serif, store_box, svc, terminal, text_panel)

SAY = NARRATION["S04"]
LABELS = {5: "STS prints the badge (8 h)", 7: "just up's gate", 8: "~/.aws mount", 9: "the SDK signs",
          10: "ECS: a hat"}


def stations(active: int) -> VGroup:
    """Compact journey strip: ten numbered dots, the active one PINK, with its name."""
    row = VGroup()
    for i in range(1, 11):
        on, passed = i == active, i < active
        col = ROUTE_C if on else (S.GREY if passed else S.GREY_DARK)
        c = Circle(radius=0.21, stroke_color=col, stroke_width=2).set_fill(col, 0.45 if on else (0.15 if passed else 0))
        n = sans(str(i), 20, S.WHITE if (on or passed) else S.GREY).move_to(c)
        row.add(VGroup(c, n))
    row.arrange(RIGHT, buff=0.1)
    head = sans("THE BADGE'S JOURNEY", 20, S.GREY)
    lab = sans(LABELS.get(active, STATIONS[active - 1]), 22, ROUTE_C)
    g = VGroup(head, row, lab).arrange(RIGHT, buff=0.25)
    g.move_to([0, 0, 0]).to_edge(LEFT, buff=0.6).set_y(3.3)
    g.row = row
    return g


def spin(clock, angle: float, run_time: float = 1.0):
    """Clockwise rotation of a clock_face's hand by `angle` radians."""
    return Rotate(clock.hand, angle=-angle, about_point=clock[0].get_center(), run_time=run_time, rate_func=linear)


class EightHours(VoiceScene):
    def construct(self):
        trk = stations(5)
        # 1 ---------------------------------------------------------------- one day
        with self.voiceover(SAY[0]) as vo:
            b = badge(scale=1.15).move_to([-4.4, 0.7, 0])
            b_lab = serif("your badge", 22, S.GREY).next_to(b, DOWN, buff=0.15)
            bed = aws_box("Bedrock", "a model call", width=2.6, name_size=24, sub_size=20).move_to([4.4, 0.7, 0])
            x0, x1, y = -5.5, 5.5, -2.1

            def hx(h):
                return x0 + (x1 - x0) * (h - 9) / 8.5

            strip = Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=3)
            ticks = VGroup()
            for h, lab in ((9, "9:00"), (11, "11:00"), (14, "14:00"), (17.5, "17:30")):
                ticks.add(Line([hx(h), y - 0.1, 0], [hx(h), y + 0.1, 0], color=S.GREY, stroke_width=3))
                ticks.add(mono(lab, 20, S.GREY).move_to([hx(h), y - 0.42, 0]))
            day = sans("ONE DAY", 20, S.GREY).next_to(strip, UP, buff=0.15).align_to(strip, LEFT)
            cur = Triangle(color=QUESTION_YELLOW).set_fill(QUESTION_YELLOW, 1).scale(0.12).rotate(PI)
            cur.move_to([hx(9), y + 0.25, 0])
            route = DashedLine(b.get_right() + RIGHT * 0.1, bed.get_left() + LEFT * 0.1, color=ROUTE_C,
                               stroke_width=2, dash_length=0.12)
            self.play(FadeIn(trk), FadeIn(b), FadeIn(b_lab), FadeIn(bed), run_time=1.0)
            self.play(Create(strip), FadeIn(ticks), FadeIn(day), FadeIn(cur), Create(route), run_time=1.0)

            clock_h = [9.0]

            def send(h, ok=True):
                ang = (h - clock_h[0]) / 8 * TAU
                clock_h[0] = h
                self.play(cur.animate.move_to([hx(h), y + 0.25, 0]), spin(b.clock, ang, 0.8), run_time=0.8)
                env = envelope(0.55).move_to(b.get_right() + RIGHT * 0.35)
                self.play(FadeIn(env, scale=0.5), run_time=0.2)
                self.play(env.animate.move_to(bed.get_left() + LEFT * 0.4), run_time=0.9, rate_func=linear)
                if ok:
                    m = mark_ok(0.3).next_to(bed, UP, buff=0.12).shift(LEFT * 0.6 + RIGHT * 0.4 * len(sent))
                    self.play(FadeOut(env, scale=0.5), FadeIn(m), run_time=0.3)
                    sent.append(m)
                return env

            sent = []
            vo.wait_until("the badge signs every call")
            send(9.0)
            vo.wait_until("eleven")
            send(11.0)
            vo.wait_until("two o'clock")
            send(14.0)
            vo.wait_until("At half past five")
            grey = badge(scale=1.15, grey=True).move_to(b)
            ang = (17.5 - clock_h[0]) / 8 * TAU
            self.play(cur.animate.move_to([hx(17.5), y + 0.25, 0]), spin(b.clock, ang, 1.0), run_time=1.0)
            self.play(FadeOut(b), FadeIn(grey), run_time=0.4)
            env = envelope(0.55).move_to(grey.get_right() + RIGHT * 0.35)
            self.play(FadeIn(env, scale=0.5), run_time=0.2)
            self.play(env.animate.move_to(bed.get_left() + LEFT * 0.4), run_time=0.7, rate_func=linear)
            self.play(env.animate.set_color(ERR_C).move_to(grey.get_right() + RIGHT * 0.7 + DOWN * 0.9),
                      run_time=0.6, rate_func=rate_functions.ease_out_cubic)
            err = chip("ExpiredToken", ERR_C, size=26).move_to([0, -0.6, 0])
            self.play(FadeIn(err, scale=1.2), Indicate(env, color=ERR_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(grey, b_lab, bed, strip, ticks, day, cur, route, env, err, *sent)), run_time=0.6)

        # 2 ---------------------------------------------------------------- two clocks
        with self.voiceover(SAY[1]) as vo:
            tok = store_box("token", "your sign-in session", tag="~/.aws/sso/cache", width=3.2, name_size=24,
                            sub_size=20, tag_size=20).move_to([-4.6, 0.9, 0])
            small = clock_face(radius=0.3, color=STORE_C).next_to(tok, UP, buff=0.12).align_to(tok, RIGHT)
            sts = aws_box("STS", "prints role keys", width=2.5, name_size=24, sub_size=20).move_to([0, 0.9, 0])
            bb = badge(scale=1.15).move_to([4.5, 0.9, 0])
            a1 = Arrow(tok.get_right(), sts.get_left(), buff=0.12, color=ROUTE_C, stroke_width=4)
            a2 = Arrow(sts.get_right(), bb.get_left(), buff=0.12, color=ROUTE_C, stroke_width=4)
            l1 = VGroup(sans("CLOCK 1", 20, BADGE_C), serif("role keys on the badge · 8 h", 22)
                        ).arrange(DOWN, buff=0.08).next_to(bb, DOWN, buff=0.3)
            l2 = VGroup(sans("CLOCK 2", 20, STORE_C), serif("the sign-in itself", 22)
                        ).arrange(DOWN, buff=0.08).next_to(tok, DOWN, buff=0.3)
            self.play(FadeIn(bb), FadeIn(l1), run_time=0.8)
            vo.wait_until("but the command line quietly")
            self.play(FadeIn(tok), FadeIn(small), FadeIn(sts), GrowArrow(a1), GrowArrow(a2), run_time=1.0)
            # two refresh cycles: the badge's hand nears 8 h, STS prints a fresh badge; the small clock keeps going
            for _ in range(2):
                self.play(spin(bb.clock, TAU * 0.85, 1.0), spin(small, TAU * 0.12, 1.0))
                dot = Dot(radius=0.11, color=ROUTE_C).move_to(tok.get_right())
                self.play(FadeIn(dot, scale=0.5), run_time=0.15)
                self.play(dot.animate.move_to(sts.get_center()), run_time=0.5, rate_func=linear)
                self.play(dot.animate.move_to(bb.get_left()), Indicate(sts.frame, color=AWS_C), run_time=0.5,
                          rate_func=linear)
                self.play(FadeOut(dot), spin(bb.clock, -TAU * 0.85, 0.4), Flash(bb.frame.get_top(), color=BADGE_C),
                          run_time=0.5)
            vo.wait_until("The second clock is the sign-in")
            self.play(FadeIn(l2), Indicate(small, color=STORE_C, scale_factor=1.4), run_time=1.0)
            vo.wait_until("and when that one runs out")
            self.play(spin(small, TAU * 0.76, 1.2), spin(bb.clock, TAU * 0.85, 1.2))
            self.play(small[0].animate.set_stroke(ERR_C), small.hand.animate.set_color(ERR_C), run_time=0.4)
            x = mark_bad(0.4).move_to(a1)
            gb = badge(scale=1.15, grey=True).move_to(bb)
            self.play(FadeIn(x, scale=1.4), a1.animate.set_opacity(0.3), a2.animate.set_opacity(0.3), run_time=0.5)
            self.play(FadeOut(bb), FadeIn(gb), run_time=0.5)
            vo.wait_until("That is our reading")
            tag = inferred("two clocks · AWS SSO behaviour; the sign-in length is an Identity Center setting")
            tag.move_to([0, -2.2, 0])
            nadir = chip("how long clock 2 runs: only Nadir can see that setting", NADIR_C, size=22, mono_font=False,
                         fill=0.1).next_to(tag, DOWN, buff=0.3)
            self.play(FadeIn(tag, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("how long the second clock runs")
            self.play(FadeIn(nadir, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(tok, small, sts, gb, a1, a2, x, l1, l2, tag, nadir)), run_time=0.6)

        # 3 ---------------------------------------------------------------- aws sso login: stations 3-5 again
        with self.voiceover(SAY[2]) as vo:
            term = terminal(["$ aws sso login --profile careonex-team"], size=24).move_to([0, 1.8, 0])
            cmd = term.rows[0]
            self.play(FadeIn(VGroup(term.bar, term[1], term.body.bg)), run_time=0.4)
            self.play(AddTextLetterByLetter(cmd), run_time=1.2)
            vo.wait_until("runs stations three to five")
            steps = VGroup(*[chip(s, S.GREY_DARK, size=22, fill=0.05) for s in
                             ("3 sso login + MFA", "4 token cache", "5 STS")])
            steps.arrange(RIGHT, buff=0.55).move_to([-1.4, 0.2, 0])
            arrs = VGroup(*[Arrow(a.get_right(), c.get_left(), buff=0.06, color=S.GREY, stroke_width=3,
                                  max_tip_length_to_length_ratio=0.4) for a, c in zip(steps, steps[1:])])
            nb = badge(scale=1.15).move_to([4.9, 0.2, 0])
            self.play(FadeIn(steps), FadeIn(arrs), run_time=0.5)
            for i, s in enumerate(steps):
                self.play(s.bg.animate.set_stroke(ROUTE_C).set_fill(ROUTE_C, 0.35),
                          Indicate(trk.row[2 + i], color=ROUTE_C), run_time=0.45)
            self.play(FadeIn(nb, shift=LEFT * 0.4, scale=0.8), run_time=0.6)
            vo.wait_until("And the clock is a feature")
            feat = card("Nadir cuts off a lost laptop or a leaver  →  their old keys die within 8 h", color=OK_C,
                        width=11, size=26).move_to([0, -1.7, 0])
            src = evidence_tag("notes", "TEAM_SETUP.md:549").next_to(feat, DOWN, buff=0.25)
            self.play(FadeIn(feat, shift=UP * 0.1), FadeIn(src), run_time=0.7)
            vo.wait_until("stops working by itself")
            gnb = badge(scale=1.15, grey=True).move_to(nb)
            self.play(spin(nb.clock, TAU, 1.4))
            self.play(FadeOut(nb), FadeIn(gnb), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(term, steps, arrs, gnb, feat, src)), run_time=0.6)

        # 4 ---------------------------------------------------------------- station 7: the gate in the justfile
        with self.voiceover(SAY[3]) as vo:
            trk7 = stations(7)
            self.play(FadeOut(trk), FadeIn(trk7), run_time=0.6)
            trk = trk7
            lines = ['@aws sts get-caller-identity \\',
                     '    --profile "${AWS_PROFILE:-careonex-team}" > /dev/null \\',
                     '  || { echo "Sign in first: aws sso login --profile careonex-team";',
                     '       exit 1; }',
                     'docker compose up --build --wait retrieve web']
            panel = text_panel(lines, size=20).move_to([0, 1.3, 0])
            fname = sans("justfile · up:", 20, S.GREY).next_to(panel, UP, buff=0.08).align_to(panel, LEFT)
            self.play(FadeIn(panel), FadeIn(fname), run_time=0.8)
            # the walk: grey badge -> gate -> (docker never starts)
            gb = badge(scale=1.15, grey=True).move_to([-5.0, -1.75, 0])
            g = gate("just up", "STS: whose badge?", color=S.WHITE, height=1.1, size=22).move_to([-1.3, -1.65, 0])
            r = svc("retrieve", width=2.2, sub_size=20).move_to([1.9, -1.15, 0])
            w = svc("web", width=2.2, sub_size=20).move_to([1.9, -2.4, 0])
            dock = VGroup(r, w)
            dock_lab = sans("docker compose up", 20, S.GREY).next_to(dock, RIGHT, buff=0.25)
            dock_g = VGroup(dock, dock_lab).set_opacity(0.35)
            self.play(FadeIn(gb), FadeIn(g), FadeIn(dock_g), run_time=0.8)
            vo.wait_until("it asks STS")
            self.play(Indicate(VGroup(panel.rows[0], panel.rows[1]), color=ROUTE_C, scale_factor=1.03),
                      gb.animate.move_to([-4.05, -1.75, 0]), run_time=1.2)
            q = serif("?", 44, ROUTE_C).next_to(g.label, RIGHT, buff=0.15)
            self.play(FadeIn(q, shift=UP * 0.2), run_time=0.4)
            vo.wait_until("If there is no answer")
            self.play(q.animate.set_color(ERR_C), g.bar.animate.set_color(ERR_C), run_time=0.4)
            out = mono("Sign in first: aws sso login --profile careonex-team", 22, QUESTION_YELLOW)
            out_lab = sans("prints", 20, S.GREY)
            out_g = VGroup(out_lab, out).arrange(RIGHT, buff=0.2).next_to(panel, DOWN, buff=0.25)
            self.play(Indicate(panel.rows[2], color=QUESTION_YELLOW, scale_factor=1.03), run_time=0.6)
            self.play(FadeIn(out_g, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("and stops before Docker")
            stop = Line(panel.rows[4].get_left() + LEFT * 0.15 + UP * 0.2,
                        panel.rows[4].get_right() + RIGHT * 0.15 + UP * 0.2, color=ERR_C, stroke_width=8)
            self.play(Create(stop), gb.animate.move_to([-4.9, -1.75, 0]), run_time=0.8)
            never = chip("Docker never starts", ERR_C, size=22, mono_font=False, fill=0.15).move_to(dock)
            self.play(FadeIn(never, scale=1.2), run_time=0.5)
            vo.wait_until("Why check so early")
            self.play(FadeOut(VGroup(gb, g, q, never, dock_g)), run_time=0.5)
            # without the gate: start ... fail deep inside a voice call
            hdr = sans("WITHOUT THE GATE", 20, S.GREY)
            chain = VGroup(chip("containers start", S.GREY, size=22, mono_font=False, fill=0.05),
                           chip("the page loads", S.GREY, size=22, mono_font=False, fill=0.05),
                           chip("a voice call…", S.GREY, size=22, mono_font=False, fill=0.05),
                           chip("fails, far less helpful", ERR_C, size=22, mono_font=False, fill=0.15)
                           ).arrange(RIGHT, buff=0.5)
            carr = VGroup(*[Arrow(a.get_right(), c.get_left(), buff=0.05, color=S.GREY, stroke_width=3,
                                  max_tip_length_to_length_ratio=0.4) for a, c in zip(chain, chain[1:])])
            wg = VGroup(hdr, VGroup(chain, carr)).arrange(DOWN, buff=0.2).move_to([0, -1.25, 0])
            self.play(FadeIn(hdr), FadeIn(chain[0]), run_time=0.5)
            for a, c in zip(carr, chain[1:]):
                self.play(GrowArrow(a), FadeIn(c, shift=RIGHT * 0.1), run_time=0.5)
            vo.wait_until("That gate is one line")
            born = born_on(*BORN["gate"], size=22)
            src = evidence_tag("code", "justfile:13-15")
            foot = VGroup(born, src).arrange(RIGHT, buff=0.4).move_to([0, -2.7, 0])
            self.play(FadeIn(foot, shift=UP * 0.1), Indicate(panel.rows[2], color=QUESTION_YELLOW), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)


QUESTION_YELLOW = S.YELLOW
