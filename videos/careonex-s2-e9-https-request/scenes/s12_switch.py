"""S12 · The laptop end (OneSwitch).

1. The milestone ribbon jumps 11-12 → 11-26. E8's two panels appear already built (laptop: web → retrieve:8080;
   M3: web → https://<SERVICE_URL>) with the YELLOW diff strip of docker-compose.cloud.yml:13-14 (URL masked);
   the second line is lit, chip "E8's diff strip had two lines: here is why the second had to exist"; the key flies
   to the key reader. MEASURED terminal: without the key, Compose refuses (Compose v5.7.1). Born-on 49e96d7.
2. The three-arrow frame: browser ⇄ web WebSocket double line (on the laptop); a thick PINK sealed phone line from the
   voice agent to Bedrock runtime (Nova Sonic, since M2); a thin REST arrow out through the load balancer, a new
   sealed envelope per lookup. Caption "M3 moved one arrow out of three". (illustration of E1/E3's measured links)
3. The far end fades to dashed with the RED "deleted 11-26" stamp; the thin arrow hangs; RED "fail to connect"
   (TEAM NOTES, README.md:186-189); just ui-cloud / just smoke-cloud (justfile:65-71).
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CLIENT_KEY_VAR, COMPOSE_REFUSES, CONT_C, ERR_C, KEY_C, NARRATION, OK_C, PORT_C,
                    QUESTION_C, SERVICE_URL, aws_box, born_on, chip, dashed_outline, deleted_stamp, envelope,
                    evidence_tag, illustration_label, key_glyph, mono, padlock, sans, serif, svc, terminal,
                    text_panel)

SAY = NARRATION["S12"]


def figure(color: str = KEY_C) -> VGroup:
    """The key reader: head, shoulders and a key glyph (as in S10)."""
    head = Circle(radius=0.17, stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    body = RoundedRectangle(width=0.56, height=0.5, corner_radius=0.18, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.12).next_to(head, DOWN, buff=0.04)
    held = key_glyph(0.5, color=color, dots=False).next_to(body, RIGHT, buff=0.05)
    return VGroup(head, body, held)


def panel_frame(w: float, h: float, label: str, color=S.GREY) -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=color, stroke_width=2.5)
    lab = sans(label, 20, S.GREY).next_to(r.get_corner(UL), DR, buff=0.1)
    g = VGroup(r, lab)
    g.frame, g.label = r, lab
    return g


class OneSwitch(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- one address, and the key
        with self.voiceover(SAY[0]) as vo:
            # the milestone ribbon
            rib = Line([-6.0, 3.1, 0], [6.0, 3.1, 0], color=S.GREY, stroke_width=2.5)
            marks = {"11-11": -4.6, "11-12": -3.4, "11-26": 4.2}
            mk = VGroup()
            for lab, x in marks.items():
                mk.add(Line([x, 3.0, 0], [x, 3.2, 0], color=S.GREY, stroke_width=2.5),
                       mono(lab, 20, S.GREY).move_to([x, 3.4, 0]))
            m3 = sans("M3", 20, QUESTION_C).next_to([marks["11-12"], 3.4, 0], RIGHT, buff=0.8)
            cur = Triangle(color=PORT_C, fill_opacity=1).scale(0.12).rotate(PI).move_to([marks["11-12"], 2.85, 0])
            self.play(Create(rib), FadeIn(mk), FadeIn(m3), FadeIn(cur), run_time=0.6)
            # E8's two panels, already built
            left = panel_frame(3.8, 1.5, "laptop · M2").move_to([-4.5, 1.9, 0])
            w1 = chip("web", CONT_C, size=20).move_to([-5.65, 1.85, 0])
            r1 = chip("retrieve", CONT_C, size=20).move_to([-3.45, 1.85, 0])
            a1 = Arrow(w1.get_right(), r1.get_left(), buff=0.08, color=PORT_C, stroke_width=3)
            l1 = mono("http://retrieve:8080", 20, PORT_C).move_to([-4.5, 1.4, 0])
            right = panel_frame(8.5, 1.5, "M3 · 11-12 → 11-26").move_to([2.1, 1.9, 0])
            w2 = chip("web", CONT_C, size=20).move_to([-1.3, 1.85, 0])
            acct = DashedVMobject(RoundedRectangle(width=2.4, height=0.9, corner_radius=0.1, stroke_color=AWS_BOX_C,
                                                   stroke_width=2.5), num_dashes=40).move_to([4.95, 1.85, 0])
            acl = sans("AWS", 20, AWS_BOX_C).move_to(acct)
            a2 = Arrow(w2.get_right(), acct.get_left(), buff=0.08, color=PORT_C, stroke_width=3)
            l2 = mono(f"https://{SERVICE_URL}", 20, PORT_C).move_to([1.55, 1.4, 0])
            e8 = VGroup(left, w1, r1, a1, l1, right, w2, acct, acl, a2, l2)
            self.play(FadeIn(e8), run_time=0.8)
            vo.wait_until("Episode eight showed")
            diff_lines = ["CAREONEX_RETRIEVE_URL: ${…_CLOUD_URL:-https://<SERVICE_URL>}",
                          "CAREONEX_RETRIEVE_API_KEY: ${CAREONEX_RETRIEVE_API_KEY:?export … first}"]
            diff = text_panel(diff_lines, size=20, border=QUESTION_C).move_to([0, -0.2, 0])
            dl = VGroup(mono("docker-compose.cloud.yml:13-14", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2).next_to(diff, UP, buff=0.1).align_to(diff, LEFT)
            self.play(FadeIn(diff), FadeIn(dl), run_time=0.6)
            vo.wait_until("one address")
            h1 = SurroundingRectangle(diff.rows[0], color=PORT_C, buff=0.05, stroke_width=2)
            self.play(Create(h1), Indicate(a2, color=PORT_C), run_time=0.6)
            vo.wait_until("and the key")
            h2 = SurroundingRectangle(diff.rows[1], color=QUESTION_C, buff=0.05, stroke_width=3)
            self.play(ReplacementTransform(h1, h2), run_time=0.5)
            vo.wait_until("Now you know why")
            e8c = chip("E8's diff strip had two lines: here is why the second had to exist", S.GREY, size=20,
                       mono_font=False, fill=0.05).move_to([-1.2, -1.05, 0])
            self.play(FadeIn(e8c, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("our key reader wants it")
            kr = figure().move_to([5.4, -1.1, 0])
            krl = sans("key reader", 20, S.WHITE).next_to(kr, DOWN, buff=0.06)
            key = key_glyph(0.4, dots=False).move_to(diff.rows[1].get_right() + LEFT * 1.0)
            self.play(FadeIn(kr), FadeIn(krl), FadeIn(key, scale=0.5), run_time=0.5)
            self.play(key.animate.move_to(kr.get_left() + LEFT * 0.35), run_time=0.8)
            vo.wait_until("and without it")
            term = terminal(["$ docker compose … config        # key not exported",
                             COMPOSE_REFUSES], title=" ", size=20,
                            colors={0: S.GREY, 1: ERR_C})
            term.move_to([-0.9, -2.75, 0])
            meas = VGroup(sans("re-enacted locally, 2026-11-30", 20, S.GREY), evidence_tag("measured"),
                          serif("Compose v5.7.1", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            meas.next_to(term, UP, buff=0.1).align_to(term, LEFT)
            self.play(FadeIn(term, shift=UP * 0.1), FadeIn(meas), FadeOut(key), run_time=0.6)
            bo = chip("49e96d7 · 11-12 03:48 UTC", S.WHITE, size=20, mono_font=False, fill=0.12)
            bo.next_to(dl, RIGHT, buff=0.3)
            self.play(FadeIn(bo), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
            # the ribbon jumps to the teardown (it holds for the rest of the scene)
            self.play(FadeOut(VGroup(e8, diff, dl, h2, e8c, kr, krl, term, meas, bo)),
                      cur.animate.move_to([marks["11-26"], 2.85, 0]), run_time=0.7)

        # 2 ---------------------------------------------------------------- three conversations, one moved
        with self.voiceover(SAY[1]) as vo:
            lap = RoundedRectangle(width=5.6, height=4.6, corner_radius=0.15, stroke_color=S.WHITE,
                                   stroke_width=2.5).move_to([-3.5, 0.15, 0])
            lapl = sans("YOUR LAPTOP · just ui-cloud", 20, S.GREY).next_to(lap, UP, buff=0.08).align_to(lap, LEFT)
            aws = DashedVMobject(RoundedRectangle(width=5.4, height=4.6, corner_radius=0.15, stroke_color=AWS_BOX_C,
                                                  stroke_width=2.5), num_dashes=70).move_to([3.6, 0.15, 0])
            awsl = sans("AWS · us-east-1", 20, AWS_BOX_C).next_to(aws, UP, buff=0.08).align_to(aws, LEFT)
            browser = chip("browser", S.WHITE, size=22, mono_font=False, fill=0.05).move_to([-5.2, 1.4, 0])
            web = svc("web", "voice agent inside", width=2.9, sub_size=20).move_to([-2.45, 0.15, 0])
            nova = aws_box("Bedrock runtime", "Nova Sonic", width=2.9, sub_size=20).move_to([3.6, 1.45, 0])
            desk = aws_box("load balancer", None, width=2.4).move_to([2.3, -1.3, 0])
            task = svc("retrieve", "task", width=2.0, sub_size=20).move_to([5.15, -1.3, 0])
            self.play(Create(lap), FadeIn(lapl), Create(aws), FadeIn(awsl), FadeIn(browser), FadeIn(web), FadeIn(nova),
                      FadeIn(desk), FadeIn(task), run_time=0.9)
            vo.wait_until("The browser talks to web")
            p, q = browser.get_bottom() + DOWN * 0.05, web.get_left() + LEFT * 0.05 + UP * 0.25
            d = q - p
            n = np.array([-d[1], d[0], 0]) / np.linalg.norm(d) * 0.06
            ws = VGroup(Line(p + n, q + n, color=S.WHITE, stroke_width=2.5), Line(p - n, q - n, color=S.WHITE,
                                                                                 stroke_width=2.5))
            wsl = mono("WebSocket /ws/voice", 20, S.WHITE).move_to([-4.3, -0.75, 0])
            self.play(Create(ws), FadeIn(wsl), run_time=0.7)
            for _ in range(2):
                dt = Dot(p, radius=0.06, color=QUESTION_C)
                self.add(dt)
                self.play(dt.animate.move_to(q), run_time=0.35, rate_func=linear)
                self.play(dt.animate.move_to(p), run_time=0.35, rate_func=linear)
                self.remove(dt)
            vo.wait_until("The voice agent talks")
            ph = Line(web.get_right() + UP * 0.3, nova.get_left(), color=PORT_C, stroke_width=9)
            lk = padlock(0.3).move_to(ph.get_center())
            phl = sans("sealed · since M2", 20, PORT_C).move_to([2.4, 0.55, 0])
            self.play(Create(ph), FadeIn(lk), FadeIn(phl), run_time=0.8)
            pulses = VGroup(*[Dot(radius=0.07, color=S.WHITE) for _ in range(3)])
            self.play(LaggedStart(*[MoveAlongPath(dd, ph.copy()) for dd in pulses], lag_ratio=0.3), run_time=1.2)
            self.remove(*pulses)
            vo.wait_until("And each lookup")
            r1 = Arrow(web.get_right() + DOWN * 0.3, desk.get_left() + UP * 0.1, buff=0.05, color=PORT_C,
                       stroke_width=2.5, tip_length=0.16)
            r2 = Arrow(desk.get_right(), task.get_left(), buff=0.05, color=PORT_C, stroke_width=2.5, tip_length=0.16)
            rl = sans("REST · one sealed request per lookup", 20, PORT_C).move_to([2.2, -2.5, 0])
            self.play(GrowArrow(r1), GrowArrow(r2), FadeIn(rl), run_time=0.7)
            for _ in range(3):
                env = VGroup(envelope(0.5, 0.32), padlock(0.18)).move_to(r1.get_start())
                env[1].move_to(env[0].get_center())
                self.add(env)
                self.play(env.animate.move_to(desk.get_left()), run_time=0.45, rate_func=linear)
                self.play(env.animate.move_to(task.get_left() + LEFT * 0.2), env[1].animate.set_opacity(0),
                          run_time=0.35, rate_func=linear)
                self.play(FadeOut(env), run_time=0.15)
                if vo.time_until("Milestone 3 moved") < 1.3:
                    break
            vo.wait_until("Milestone 3 moved")
            cap = serif("M3 moved one arrow out of three", 28, S.WHITE).move_to([0, -3.15, 0])
            ill = chip("illustration of E1 / E3's measured connections", S.GREY, size=20, mono_font=False, fill=0.06).move_to([0, -2.5, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), VGroup(ws, wsl, ph, lk, phl).animate.set_opacity(0.3),
                      Indicate(VGroup(r1, r2), color=PORT_C), FadeOut(rl), run_time=0.8)
            self.play(FadeIn(ill), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the far end is gone
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(ill), FadeOut(cap), VGroup(ws, wsl, ph, lk, phl).animate.set_opacity(1), run_time=0.4)
            ghost = VGroup(dashed_outline(desk.frame, ERR_C, buff=0.0, num_dashes=30),
                           dashed_outline(task.frame, ERR_C, buff=0.0, num_dashes=30))
            st = deleted_stamp(size=24).move_to([3.8, -1.25, 0])
            self.play(FadeOut(desk, scale=0.9), FadeOut(task, scale=0.9), FadeOut(r2), Create(ghost), run_time=0.9)
            self.play(FadeIn(st, scale=1.4), run_time=0.4)
            vo.wait_until("So just U I cloud")
            jc = VGroup(chip("just ui-cloud", S.GREY, size=20), chip("just smoke-cloud", S.GREY, size=20),
                        mono("justfile:65-71", 20, S.GREY)).arrange(RIGHT, buff=0.25).move_to([-2.2, -2.65, 0])
            self.play(FadeIn(jc, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("now call a name")
            env = VGroup(envelope(0.5, 0.32), padlock(0.18)).move_to(r1.get_start())
            env[1].move_to(env[0].get_center())
            self.add(env)
            self.play(env.animate.move_to(r1.get_end() + LEFT * 0.1), run_time=0.8, rate_func=linear)
            q = mono("?", 30, ERR_C).next_to(env, UP, buff=0.1)
            self.play(FadeIn(q), env.animate.shift(LEFT * 0.15), run_time=0.4)
            vo.wait_until("and they fail to connect")
            fail = VGroup(sans("fail to connect", 26, ERR_C), evidence_tag("notes"), mono("README.md:186-189", 20,
                                                                                      S.GREY)
                          ).arrange(RIGHT, buff=0.25).move_to([1.6, -3.25, 0])
            self.play(FadeIn(fail, shift=UP * 0.1), r1.animate.set_color(ERR_C), FadeOut(env), FadeOut(q),
                      run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
