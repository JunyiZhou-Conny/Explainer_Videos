"""S09 · In the light and in the dark.

1. The system map (design.md, simplified): GREY laptop (browser, BLUE web with the voice-agent LIBRARY; a thick PINK
   double line to ORANGE Nova 2.5 Sonic); ORANGE account boundary with the load balancer, the Fargate task retrieve,
   Bedrock KB, SageMaker; CloudWatch on top. Spotlight beams from CloudWatch light the ALB, the task, our EMF metrics
   and the training job; a half-light on the KB (SearchLatency only).
2. The GREY scrim on the laptop; the terminal-style panel (illustration) of what the voice side does log; the Nova
   line in the dark: quality is checked offline.
3. More dark: the 4xx door, the load balancer's own 503 (INFERRED), "2 lookups, can't reach 3", a GOLD coin "cost".
4. Deleted 11-26: the lit side gets a scrim and the RED stamp; the dashboard and alarms "may still exist" (A11).
5. The M4 badge: nothing ships to CloudWatch; /health → 200; a fallback stays green there too.
6. Everything fades but the GOLD coin spinning in the dark corner, "cost: not watched".
"""

from manim import *

from explainer.scene import VoiceScene
from common import (AWS_C, CONT_C, ERR_C, GUESS_C, LIB_C, MONEY_C, NARRATION, OK_C, S, SCRIM_OPACITY, aws_box, coin,
                    dashed_outline, deleted_stamp, evidence_tag, fargate_task, illustration_label, inferred,
                    label_strip, library_box, mono, sans, serif, smoke_detector)

SAY = NARRATION["S09"]
SZ = 20
LIGHT = "#FFF3B0"


def dark(mob, buff=0.1, opacity=SCRIM_OPACITY):
    return Rectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, stroke_width=0) \
        .set_fill(S.GREY_DARK, opacity).move_to(mob)


def beam(apex, target, opacity=0.13, half=False):
    l, r = target.get_corner(UL), target.get_corner(UR)
    p = Polygon(apex + LEFT * 0.12, apex + RIGHT * 0.12, r + RIGHT * 0.1, l + LEFT * 0.1, stroke_width=0)
    p.set_fill(LIGHT, opacity * (0.4 if half else 1.0))
    p.set_z_index(-2)
    return p


def caption_lines(lines, color=S.WHITE, size=SZ, font=serif):
    return VGroup(*[font(t, size, color) for t in lines]).arrange(DOWN, buff=0.05)


class LightAndDark(VoiceScene):
    def construct(self):
        strip = label_strip("in the light / in the dark", size=SZ).shift(DOWN * 0.26)
        self.add(strip)

        # ------------------------------------------------------------ the map
        lap_frame = RoundedRectangle(width=4.2, height=4.0, corner_radius=0.15, stroke_color=S.GREY, stroke_width=2.5)
        lap_frame.move_to([-4.3, -0.4, 0])
        lap_lab = sans("YOUR LAPTOP", SZ, S.GREY).next_to(lap_frame, DOWN, buff=0.1)
        browser = RoundedRectangle(width=3.6, height=0.6, corner_radius=0.1, stroke_color=S.GREY, stroke_width=2)
        browser.move_to([-4.3, 1.0, 0])
        brl = sans("browser", SZ, S.GREY).move_to(browser)
        web_fr = RoundedRectangle(width=3.6, height=2.1, corner_radius=0.14, stroke_color=CONT_C,
                                  stroke_width=2.5).set_fill(CONT_C, 0.08).move_to([-4.3, -0.75, 0])
        web_t = VGroup(sans("CONTAINER", 18 + 2, CONT_C), mono("web", 24, S.WHITE)).arrange(RIGHT, buff=0.2)
        web_t.next_to(web_fr.get_corner(UL), DR, buff=0.15)
        va = library_box("voice agent", width=2.6).move_to(web_fr.get_center() + DOWN * 0.3)
        b2w = Line(browser.get_bottom(), web_fr.get_top(), color=S.GREY, stroke_width=2)
        laptop = VGroup(lap_frame, lap_lab, browser, brl, b2w, web_fr, web_t, va)

        acct = DashedVMobject(RoundedRectangle(width=8.1, height=4.75, corner_radius=0.2, stroke_color=AWS_C,
                                               stroke_width=2.5), num_dashes=80).move_to([2.35, -0.925, 0])
        acct_l = sans("AWS ACCOUNT", SZ, AWS_C).move_to([5.2, 1.15, 0])
        alb = aws_box("load balancer", None, width=2.5).move_to([-0.4, 0.3, 0])
        task = fargate_task("retrieve", width=2.0, height=0.95, label=False).move_to([2.55, 0.2, 0])
        kb = aws_box("Bedrock KB", None, width=1.9).move_to([5.3, 0.3, 0])
        sm = aws_box("SageMaker", "training job", width=1.9, sub_size=20).move_to([5.3, -1.7, 0])
        nova = aws_box("Nova 2.5 Sonic", None, width=2.6).move_to([-0.35, -1.85, 0])
        a1 = Arrow(alb.get_right(), task.get_left(), buff=0.08, color=S.PINK, stroke_width=3)
        a2 = Arrow(task.get_right(), kb.get_left(), buff=0.08, color=S.GREY, stroke_width=3)
        p0, p1 = web_fr.get_right() + DOWN * 0.4, nova.get_left()
        dv = (p1 - p0) / np.linalg.norm(p1 - p0)
        nrm = np.array([-dv[1], dv[0], 0]) * 0.07
        nova_line = VGroup(Line(p0 + nrm, p1 + nrm, color=S.PINK, stroke_width=5),
                           Line(p0 - nrm, p1 - nrm, color=S.PINK, stroke_width=5))
        aws_side = VGroup(acct, acct_l, alb, task, kb, sm, nova, a1, a2)
        cw = aws_box("CloudWatch", None, width=2.4).move_to([2.0, 2.35, 0])
        for m in (alb, task, kb, sm, nova, cw):
            m.set_z_index(1)

        apex = cw.get_bottom()
        bm_alb, bm_task, bm_sm = beam(apex, alb), beam(apex, task.outline), beam(apex, sm)
        bm_kb = beam(apex, kb, half=True)
        lit_alb = caption_lines(["5xx", "response time"]).next_to(alb, DOWN, buff=0.12)
        lit_task = caption_lines(["CPU · memory", "our EMF: 4 metrics"]).next_to(task, DOWN, buff=0.12)
        lit_sm = caption_lines(["training metrics"]).next_to(sm, DOWN, buff=0.1)
        lit_kb = VGroup(serif("half-light: only", SZ, S.GREY), mono("SearchLatency", SZ, S.GREY)
                        ).arrange(DOWN, buff=0.05).next_to(kb, DOWN, buff=0.12)

        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(laptop), run_time=0.7)
            self.play(Create(acct), FadeIn(acct_l), FadeIn(alb), FadeIn(task), FadeIn(kb), FadeIn(sm), FadeIn(nova),
                      GrowArrow(a1), GrowArrow(a2), Create(nova_line), run_time=1.2)
            self.play(FadeIn(cw, shift=DOWN * 0.2), run_time=0.5)
            vo.wait_until("the load balancer")
            self.play(FadeIn(bm_alb), FadeIn(lit_alb), run_time=0.6)
            vo.wait_until("the container's")
            self.play(FadeIn(bm_task), FadeIn(lit_task[0]), run_time=0.6)
            vo.wait_until("our own lookup numbers")
            self.play(FadeIn(lit_task[1]), Indicate(task.box, color=LIGHT, scale_factor=1.04), run_time=0.6)
            vo.wait_until("and the training job")
            self.play(FadeIn(bm_sm), FadeIn(lit_sm), run_time=0.6)
            vo.wait_until("Bedrock's search")
            self.play(FadeIn(bm_kb), FadeIn(lit_kb), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ------------------------------------------------------------ the voice side in the dark
        with self.voiceover(SAY[1]) as vo:
            sc_lap = dark(VGroup(lap_frame, lap_lab), buff=0.08).set_z_index(3)
            self.play(FadeIn(sc_lap), run_time=0.7)
            vo.wait_until("The voice agent and the web bridge")
            rows = ["voice rag mode=baseline expansion=not_requested",
                    "  searches=1 retrieval_ms=442 hits=3",
                    "CareOneX voice bridge failed: …"]
            term_rows = VGroup(*[mono(r.replace("  ", "  "), SZ, S.WHITE) for r in rows])
            term_rows.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            comment = serif("code comment: “Avoid logging caller question or personal details”", 22, OK_C)
            hdr = VGroup(illustration_label(size=SZ), serif("docker compose logs, on a laptop: no CloudWatch", 22, S.WHITE)
                         ).arrange(RIGHT, buff=0.2)
            src = mono("retrieval.py:102-106 · server.py:318", SZ, S.GREY)
            body = VGroup(hdr, term_rows, comment, src).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            tbg = RoundedRectangle(width=body.width + 0.6, height=body.height + 0.5, corner_radius=0.14,
                                   stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARKER, 0.98)
            term = VGroup(tbg, body.move_to(tbg)).move_to([0, -0.5, 0]).set_z_index(5)
            self.play(FadeIn(term, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("and the voice side carefully")
            self.play(Indicate(comment, color=OK_C, scale_factor=1.05), run_time=0.8)
            vo.wait_until("How good the speech")
            sc_nova = VGroup(dark(nova_line, buff=0.12), dark(nova, buff=0.08)).set_z_index(3)
            off = caption_lines(["speech quality, answer correctness:", "offline evaluation"], S.WHITE, SZ)
            off.move_to([1.3, -2.8, 0])
            term_tag = sans("terminal logs only", SZ, S.WHITE).next_to(lap_lab, DOWN, buff=0.1).set_z_index(4)
            self.play(FadeOut(term), FadeIn(term_tag), FadeIn(sc_nova), FadeIn(off), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ------------------------------------------------------------ more dark
        with self.voiceover(SAY[2]) as vo:
            door4 = VGroup(RoundedRectangle(width=0.62, height=0.55, corner_radius=0.06, stroke_color=S.WHITE,
                                            stroke_width=2).set_fill(S.BG, 1), mono("4xx", SZ, S.WHITE))
            door4[1].move_to(door4[0])
            door4.move_to([-1.15, 1.02, 0]).set_z_index(4)
            sc_door = dark(door4, buff=0.05).set_z_index(5)
            self.play(FadeIn(door4), run_time=0.4)
            self.play(FadeIn(sc_door), run_time=0.5)
            vo.wait_until("The load balancer's own")
            bal_t = caption_lines(["503 from the", "load balancer itself"], GUESS_C, SZ)
            bal_bg = RoundedRectangle(width=bal_t.width + 0.35, height=bal_t.height + 0.25, corner_radius=0.2,
                                      stroke_color=GUESS_C, stroke_width=2).set_fill(GUESS_C, 0.12)
            bal = VGroup(bal_bg, bal_t.move_to(bal_bg)).move_to([-0.75, 1.95, 0])
            tail = Line(bal_bg.get_bottom() + RIGHT * 0.2, alb.get_top() + RIGHT * 0.2, color=GUESS_C, stroke_width=2)
            self.play(FadeIn(bal), Create(tail), run_time=0.5)
            vo.wait_until("Very low traffic")
            bk = Rectangle(width=0.5, height=0.85, stroke_color=S.GREY, stroke_width=2)
            dts = VGroup(*[Dot(radius=0.08, color=S.YELLOW) for _ in range(2)]).arrange(UP, buff=0.08)
            dts.move_to(bk.get_bottom() + UP * (0.1 + dts.height / 2))
            thr = DashedLine(bk.get_left() + LEFT * 0.12, bk.get_right() + RIGHT * 0.12, color=AWS_C,
                             dash_length=0.05).set_y(bk.get_bottom()[1] + 0.62)
            gtxt = caption_lines(["2 lookups:", "can't reach 3"], S.WHITE, SZ)
            gauge = VGroup(VGroup(bk, dts, thr), gtxt).arrange(RIGHT, buff=0.2).move_to([2.55, -1.75, 0])
            self.play(FadeIn(gauge), run_time=0.5)
            sc_gauge = dark(gauge, buff=0.08).set_z_index(3)
            self.play(FadeIn(sc_gauge), run_time=0.4)
            vo.wait_until("And money")
            cn = coin(0.22).move_to([4.75, -2.95, 0]).set_z_index(6)
            cnl = sans("cost", SZ, MONEY_C).next_to(cn, RIGHT, buff=0.12).set_z_index(6)
            self.play(FadeIn(cn, scale=0.5), FadeIn(cnl), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ------------------------------------------------------------ deleted 11-26
        with self.voiceover(SAY[3]) as vo:
            beams = VGroup(bm_alb, bm_task, bm_sm, bm_kb)
            sc_acct = Rectangle(width=8.1, height=4.75, stroke_width=0).set_fill(S.GREY_DARK, SCRIM_OPACITY)
            sc_acct.move_to(acct).set_z_index(4)
            red = DashedVMobject(RoundedRectangle(width=8.25, height=4.9, corner_radius=0.2, stroke_color=ERR_C,
                                                  stroke_width=3), num_dashes=80).move_to(acct).set_z_index(5)
            stp = deleted_stamp(30).move_to([2.35, -0.3, 0]).set_z_index(6)
            self.play(FadeOut(VGroup(lit_alb, lit_task, lit_sm, lit_kb, off, gauge, sc_gauge, door4, sc_door, tail)), run_time=0.5)
            self.play(FadeIn(sc_acct), Create(red), beams.animate.set_fill(opacity=0.02), run_time=0.9)
            self.play(FadeIn(stp, scale=1.4), run_time=0.4)
            vo.wait_until("The service was deleted")
            quote = VGroup(serif("“torn down on 2026-11-26 after M3 grading,", 24, S.WHITE),
                           serif("because it bills by the hour”", 24, S.WHITE),
                           mono("design.md:247-248", SZ, S.GREY)).arrange(DOWN, buff=0.06)
            qbg = RoundedRectangle(width=quote.width + 0.4, height=quote.height + 0.3, corner_radius=0.1,
                                   stroke_color=S.GREY, stroke_width=1.5).set_fill(S.BG, 0.95)
            qc = VGroup(qbg, quote.move_to(qbg)).move_to([2.35, -1.75, 0]).set_z_index(6)
            self.play(FadeIn(qc, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("The dashboard and the alarms")
            maybe = VGroup(inferred("A11", SZ), sans("may still exist,", SZ, GUESS_C),
                           sans("watching nothing", SZ, GUESS_C)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            maybe.next_to(cw, RIGHT, buff=0.3).set_y(2.3)
            self.play(FadeIn(maybe), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ------------------------------------------------------------ M4 badge
        rest = Group(*[m for m in self.mobjects if m not in (cn, cnl, strip)])
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(rest), run_time=0.7)
            head = VGroup(mono("M4", 30, S.WHITE), serif("nothing ships to CloudWatch", 32, S.WHITE)
                          ).arrange(RIGHT, buff=0.25)
            hc = VGroup(lamp := Dot(radius=0.12, color=OK_C), serif("the watchers: compose health checks", 26, S.WHITE),
                        mono("/health → 200", 24, OK_C)).arrange(RIGHT, buff=0.2)
            fb = serif("a fallback stays green there too", 26, S.YELLOW)
            src = mono("docker-compose.yml:105-106", SZ, S.GREY)
            note = serif("the M4 design doc still lists CloudWatch in the present tense (design.md:267)", 22, S.GREY)
            body = VGroup(head, hc, fb, src, note).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            bbg = RoundedRectangle(width=body.width + 0.6, height=body.height + 0.5, corner_radius=0.14,
                                   stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 0.96)
            badge = VGroup(bbg, body.move_to(bbg)).move_to([-0.2, 0.55, 0])
            self.play(FadeIn(bbg), FadeIn(head), run_time=0.6)
            vo.wait_until("The only watchers")
            self.play(FadeIn(hc, shift=RIGHT * 0.1), FadeIn(src), run_time=0.6)
            self.play(Flash(lamp, color=OK_C, flash_radius=0.3), run_time=0.5)
            vo.wait_until("A fallback is green")
            self.play(FadeIn(fb, shift=RIGHT * 0.1), FadeIn(note), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ------------------------------------------------------------ the coin in the dark
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(badge), run_time=0.6)
            watchers = VGroup(*[smoke_detector(None, "OK", radius=0.38) for _ in range(3)],
                              VGroup(Dot(radius=0.14, color=OK_C), mono("/health", 22, S.GREY)).arrange(RIGHT, buff=0.1))
            watchers.arrange(RIGHT, buff=0.7).move_to([-1.5, 1.2, 0])
            wl = serif("built to notice a bad answer", 28, S.WHITE).next_to(watchers, DOWN, buff=0.35)
            self.play(LaggedStart(*[FadeIn(w, shift=DOWN * 0.2) for w in watchers], lag_ratio=0.2), FadeIn(wl),
                      run_time=1.0)
            vo.wait_until("None of them")
            corner = Rectangle(width=6.8, height=2.2, stroke_width=0).set_fill(S.GREY_DARK, SCRIM_OPACITY)
            corner.move_to([3.15, -2.35, 0]).set_z_index(-1)
            self.play(FadeIn(corner), cn.animate.scale(2.2).move_to([4.9, -2.3, 0]),
                      cnl.animate.set_opacity(0), run_time=0.8)
            nw = serif("cost: not watched", 30, MONEY_C).next_to(cn, LEFT, buff=0.35)
            self.play(FadeIn(nw), Rotate(cn, angle=TAU, axis=UP), run_time=1.2)
            self.play(Rotate(cn, angle=TAU, axis=UP), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(Rotate(cn, angle=TAU, axis=UP), run_time=1.2)
        self.wait(0.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
