"""S05 · Three places code runs (ThreePlaces, the season's V-A layout in its simplest form).

Fixed layout: the laptop (left) holds the browser, `web` (with the voice agent LIBRARY inside) and `retrieve`,
each container behind a PINK door 127.0.0.1:<port>; the AWS account (right, dashed ORANGE, glass wall) holds the
four AWS things we call. Beats: inner arrows -> microservices card + pipeline drawer -> outward arrows -> ponder
-> the four boxes pulse -> toggle 1 `just demo` (fakes, AWS dark) -> toggle 2 M3 flashback (Fargate task, deleted)
-> toggle 3 a push (the stage shrinks up, a GitHub runner runs six jobs, is thrown away) -> three captions.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, CI_JOBS, CODE_C, DATA_C, LIB_C, MONEY_C, NARRATION, OK_C, QUERY_C, RUNNER_C,
                    STALE_C, URL_C, account_building, evidence_tag, mark_ok, mono, sans, see_chips, serif, stamp,
                    text_panel)

SAY = NARRATION["S05"]

LAP_C, LAP_W, LAP_H = np.array([-3.4, 0.45, 0]), 6.0, 4.5


def wrap(s: str, maxw: float, size: float = 20, font=serif) -> str:
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if cur and font(t, size).width > maxw:
            out.append(cur)
            cur = w
        else:
            cur = t
    out.append(cur)
    return "\n".join(out)


def card(name: str, sub: str | None = None, color: str = AWS_C, width: float = 3.0) -> VGroup:
    nm = mono(name, 20, color)
    if nm.width > width - 0.3:
        nm = sans(name, 20, color)
    rows = [nm]
    if sub:
        rows.append(serif(wrap(sub, width - 0.35), 20, S.GREY))
    inner = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    frame = RoundedRectangle(width=width, height=inner.height + 0.22, corner_radius=0.12, stroke_color=color,
                             stroke_width=2.2).set_fill(color, 0.08)
    inner.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.15)
    g = VGroup(frame, inner)
    g.frame, g.inner = frame, inner
    return g


def ctag(lines: list[str]) -> VGroup:
    """GREY course-version tag, unscaled (≥ 20 pt), on one or two lines."""
    t = VGroup(*[sans(s, 20, S.GREY) for s in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2).move_to(t)
    return VGroup(bg, t)


def cbox(name: str, width: float, height: float) -> VGroup:
    """A BLUE container: tag CONTAINER over its name, top-left."""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=CODE_C,
                             stroke_width=2.5).set_fill(CODE_C, 0.10)
    head = VGroup(sans("CONTAINER", 20, CODE_C), mono(name, 24, S.WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    head.move_to(frame.get_corner(UL) + np.array([0.15 + head.width / 2, -0.3 - head.height / 2, 0]))
    g = VGroup(frame, head)
    g.frame, g.head = frame, head
    return g


def door(label: str) -> VGroup:
    t = mono(label, 20, URL_C)
    bg = RoundedRectangle(width=t.width + 0.25, height=t.height + 0.16, corner_radius=0.06, stroke_color=URL_C,
                          stroke_width=2).set_fill(S.BG, 1)
    t.move_to(bg)
    return VGroup(bg, t)


def fake_slot(text: str, width: float) -> VGroup:
    r = RoundedRectangle(width=width, height=0.66, corner_radius=0.1, stroke_color=CODE_C, stroke_width=2.2)
    d = DashedVMobject(r, num_dashes=36)
    t = VGroup(sans("FAKE", 20, CODE_C), serif(text, 20, S.WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.04)
    t.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.12)
    return VGroup(d, t)


def double_line(a, b, color=URL_C, gap=0.07, stroke=3.0) -> VGroup:
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    d = b - a
    n = np.array([-d[1], d[0], 0]) / (np.linalg.norm(d) or 1)
    return VGroup(Line(a + n * gap, b + n * gap, color=color, stroke_width=stroke),
                  Line(a - n * gap, b - n * gap, color=color, stroke_width=stroke))


def padlock(color=URL_C) -> VGroup:
    body = RoundedRectangle(width=0.26, height=0.2, corner_radius=0.03, stroke_color=color, stroke_width=2
                            ).set_fill(color, 0.6)
    arc = Arc(radius=0.09, start_angle=0, angle=PI, color=color, stroke_width=2.5).next_to(body, UP, buff=-0.01)
    return VGroup(body, arc)


class ThreePlaces(VoiceScene):
    def construct(self):
        # ============================================================== the fixed layout
        screen = RoundedRectangle(width=LAP_W, height=LAP_H, corner_radius=0.15, stroke_color=S.GREY,
                                  stroke_width=2.5).move_to(LAP_C)
        bl, br = screen.get_corner(DL), screen.get_corner(DR)
        base = Polygon(bl + DOWN * 0.06, br + DOWN * 0.06, br + DOWN * 0.26 + RIGHT * 0.15,
                       bl + DOWN * 0.26 + LEFT * 0.15, stroke_color=S.GREY, stroke_width=2.5)
        lap_lab = sans("THE LAPTOP", 20, S.GREY).move_to(screen.get_corner(UR) + np.array([-1.0, -0.25, 0]))
        lap = VGroup(screen, base, lap_lab)

        browser = RoundedRectangle(width=2.5, height=1.0, corner_radius=0.1, stroke_color=S.WHITE, stroke_width=2)
        browser.move_to([-4.95, 2.05, 0])
        bbar = Line(browser.get_corner(UL) + DOWN * 0.26, browser.get_corner(UR) + DOWN * 0.26, color=S.GREY,
                    stroke_width=1.5)
        bdots = VGroup(*[Dot(radius=0.04, color=S.GREY) for _ in range(3)]).arrange(RIGHT, buff=0.07)
        bdots.move_to(browser.get_corner(UL) + np.array([0.25, -0.13, 0]))
        btitle = sans("browser", 20, S.GREY).move_to(browser.get_top() + DOWN * 0.13).shift(RIGHT * 0.2)
        bpage = serif("the page", 22, S.WHITE).move_to(browser.get_center() + DOWN * 0.13)
        brw = VGroup(browser, bbar, bdots, btitle, bpage)

        web = cbox("web", 2.75, 2.55).move_to([-4.95, -0.45, 0])
        lib_r = RoundedRectangle(width=2.45, height=0.72, corner_radius=0.1, stroke_color=LIB_C, stroke_width=2.2
                                 ).set_fill(LIB_C, 0.15)
        lib_t = VGroup(sans("LIBRARY", 20, LIB_C), mono("voice agent", 20, S.WHITE)).arrange(DOWN, aligned_edge=LEFT,
                                                                                         buff=0.05)
        lib_r.next_to(web.head, DOWN, buff=0.12).align_to(web.frame, LEFT).shift(RIGHT * 0.15)
        lib_t.move_to(lib_r).align_to(lib_r, LEFT).shift(RIGHT * 0.12)
        lib = VGroup(lib_r, lib_t)
        web_fake_pos = lib_r.get_center() + DOWN * (0.72 / 2 + 0.1 + 0.33)
        web_door = door("127.0.0.1:8765").move_to(web.frame.get_top())

        ret = cbox("retrieve", 2.15, 1.7).move_to([-1.6, -0.3, 0])
        ret_fake_pos = ret.frame.get_bottom() + UP * (0.12 + 0.33)
        ret_door = door("127.0.0.1:8080").move_to(ret.frame.get_top())

        bld = account_building(width=5.4, height=4.8, size=20).move_to([3.6, 0.62, 0])
        ax = bld.body.get_left()[0] + 5.4 * 0.62 / 2
        nova = card("Nova 2.5 Sonic", "the voice that listens and speaks")
        kb = card("Knowledge Base", "search desk over the library")
        s3 = card("S3", "folders for our documents")
        sts = card("STS", "the who-am-I desk")
        aws_boxes = VGroup(nova, kb, s3, sts).arrange(DOWN, buff=0.08)
        top_y = bld.body.get_top()[1] - 0.5
        bot_y = bld.body.get_bottom()[1] + 0.08
        aws_boxes.move_to([ax, (top_y + bot_y) / 2, 0])

        # ============================================================== 0: the laptop, two containers, two doors
        with self.voiceover(SAY[0]) as vo:
            self.play(Create(screen), Create(base), FadeIn(lap_lab), run_time=1.0)
            self.play(Create(bld.body), Create(bld[1]), FadeIn(bld[2]), FadeIn(bld.shade), Create(bld.wall),
                      FadeIn(bld.ours), FadeIn(bld.prod), run_time=1.0)
            vo.wait_until("First, the laptop")
            self.play(Indicate(screen, color=S.WHITE, scale_factor=1.01), FadeIn(brw), run_time=0.8)
            vo.wait_until("two containers")
            self.play(FadeIn(web, shift=UP * 0.2), FadeIn(ret, shift=UP * 0.2), run_time=0.9)
            vo.wait_until("behind a door")
            self.play(FadeIn(web_door, scale=1.3), FadeIn(ret_door, scale=1.3), run_time=0.8)
            lock = VGroup(padlock(S.GREY), serif("only this laptop can knock", 20, S.GREY)).arrange(RIGHT, buff=0.12)
            lock.next_to(screen, DOWN, buff=0.36).align_to(screen, LEFT).shift(RIGHT * 0.1)
            src = VGroup(evidence_tag("code", "docker-compose.yml: \"127.0.0.1:8080:8080\""),
                         ).next_to(lock, DOWN, buff=0.15).align_to(lock, LEFT)
            self.play(FadeIn(lock), FadeIn(src), run_time=0.7)
            vo.wait_until("The voice agent is not")
            self.play(GrowFromCenter(lib_r), FadeIn(lib_t), run_time=0.9)
            self.play(Indicate(lib, color=LIB_C, scale_factor=1.05), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 1: the two inner arrows
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(lock, src)), run_time=0.4)
            ws_x = -4.95
            ws = double_line([ws_x, browser.get_bottom()[1] - 0.02, 0], [ws_x, web_door.get_top()[1] + 0.02, 0],
                             gap=0.08)
            ws_lab = mono("/ws/voice", 20, URL_C).next_to(ws, RIGHT, buff=0.2).shift(UP * 0.05)
            vo.wait_until("The browser keeps")
            self.play(Create(ws), FadeIn(ws_lab), run_time=0.9)
            vo.wait_until("audio goes up")
            ws_note = serif("held open", 20, URL_C).next_to(ws_lab, RIGHT, buff=0.2)
            ups = VGroup(*[Dot(radius=0.06, color=URL_C) for _ in range(3)])
            self.play(FadeIn(ws_note), run_time=0.4)
            for k in range(2):     # audio up the left rail, audio + notes down the right rail
                up = Dot(radius=0.07, color=URL_C).move_to(ws[1].get_end())
                dn = Dot(radius=0.07, color=S.WHITE).move_to(ws[0].get_start())
                self.add(up, dn)
                self.play(up.animate.move_to(ws[1].get_start()), dn.animate.move_to(ws[0].get_end()), run_time=0.8,
                          rate_func=linear)
                self.remove(up, dn)
            vo.wait_until("When the caller asks")
            y_out, y_back = -0.05, -0.45
            xa, xb = web.frame.get_right()[0], ret.frame.get_left()[0]
            out_a = Arrow([xa, y_out, 0], [xb, y_out, 0], buff=0.04, color=URL_C, stroke_width=3, tip_length=0.16)
            back_a = Arrow([xb, y_back, 0], [xa, y_back, 0], buff=0.04, color=URL_C, stroke_width=3, tip_length=0.16)
            post = mono("POST /retrieve", 20, URL_C).next_to(ret.frame, DOWN, buff=0.12)
            self.play(GrowArrow(out_a), FadeIn(post), run_time=0.7)
            q = Dot(radius=0.1, color=QUERY_C).move_to(lib_r.get_right())
            self.play(FadeIn(q, scale=0.4), run_time=0.2)
            self.play(q.animate.move_to(ret.frame.get_center()), run_time=0.9)
            ans = Dot(radius=0.1, color=DATA_C).move_to(ret.frame.get_center())
            self.play(FadeOut(q), FadeIn(ans), GrowArrow(back_a), run_time=0.5)
            self.play(ans.animate.move_to(lib_r.get_right() + LEFT * 0.2), run_time=0.9)
            self.play(FadeOut(ans), run_time=0.2)
            inner_arrows = VGroup(ws, ws_lab, ws_note, out_a, back_a, post)
            vo.wait_until("The page in your browser")
            fe = SurroundingRectangle(brw, color=QUERY_C, buff=0.08, corner_radius=0.1)
            fe_l = sans("FRONTEND", 20, QUERY_C).next_to(fe, RIGHT, buff=0.15).align_to(fe, UP)
            cap1 = serif("frontend = the page in your browser (index.html, app.js)", 22, S.WHITE)
            cap2 = serif("backend = web's server.py plus the voice library, and retrieve (http://retrieve:8080)", 22,
                         S.WHITE)
            caps = VGroup(cap1, cap2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([0, -3.0, 0])
            self.play(Create(fe), FadeIn(fe_l), FadeIn(cap1), run_time=0.8)
            vo.wait_until("Web, with the voice library")
            be = SurroundingRectangle(VGroup(web, ret, web_door, ret_door), color=CODE_C, buff=0.1,
                                      corner_radius=0.12)
            be_l = sans("BACKEND", 20, CODE_C).next_to(be, UP, buff=0.06).align_to(be, RIGHT)
            self.play(Create(be), FadeIn(be_l), FadeIn(cap2), run_time=0.9)
            chips = see_chips("E1", "E3", "E4").move_to([3.6, -2.35, 0])
            self.play(FadeIn(chips), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 2: microservices, the pipeline drawer
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(fe, fe_l, be, be_l, caps, chips)), run_time=0.5)
            ms1 = serif("Our “microservices”: 2 long-running (retrieve, web) · 6 one-shot pipeline jobs"
                        " · 1 smoke test", 20, S.WHITE)
            ms2 = serif("= 9 Compose services from 8 images · just up starts 2 · 1 ever ran on AWS", 20, S.WHITE)
            ms = VGroup(ms1, ms2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            ms_bg = RoundedRectangle(width=ms.width + 0.4, height=ms.height + 0.3, corner_radius=0.12,
                                     stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 0.95).move_to(ms)
            msc = VGroup(ms_bg, ms).move_to([0, -3.12, 0])
            self.play(FadeIn(msc, shift=UP * 0.15), Indicate(web.frame, color=CODE_C), Indicate(ret.frame, color=CODE_C),
                      run_time=1.0)
            vo.wait_until("Six more containers")
            drawer_w = max(LAP_W - 0.6, sans("pipeline profile: 6 one-shot jobs, run by hand", 20, S.GREY).width + 0.4)
            drawer_r = Rectangle(width=drawer_w, height=0.46, stroke_color=S.GREY, stroke_width=2
                                 ).set_fill(S.GREY_DARKER, 1).move_to([LAP_C[0], screen.get_bottom()[1] - 0.26, 0])
            drawer_t = sans("pipeline profile: 6 one-shot jobs, run by hand", 20, S.GREY).move_to(drawer_r)
            drawer = VGroup(drawer_r, drawer_t).shift(DOWN * 0.36)
            self.play(FadeIn(drawer, shift=DOWN * 0.36), run_time=0.9)
            jobs = VGroup(*[RoundedRectangle(width=0.5, height=0.26, corner_radius=0.05, stroke_color=CODE_C,
                                             stroke_width=1.8).set_fill(CODE_C, 0.25) for _ in range(6)]
                          ).arrange(RIGHT, buff=0.08).next_to(drawer_r, UP, buff=0.04)
            g1 = Arrow(drawer_r.get_right(), s3.frame.get_left() + DOWN * 0.15, buff=0.08, color=DATA_C,
                       stroke_width=2.5, tip_length=0.15)
            g2 = Arrow(s3.frame.get_left() + UP * 0.2, kb.frame.get_left() + DOWN * 0.2, buff=0.05, color=DATA_C,
                       stroke_width=2.5, tip_length=0.15)
            self.play(FadeIn(s3), FadeIn(kb), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(j, shift=UP * 0.1) for j in jobs], lag_ratio=0.15), run_time=0.8)
            self.play(LaggedStart(*[FadeOut(j, shift=UP * 0.2) for j in jobs], lag_ratio=0.1), GrowArrow(g1),
                      run_time=0.9)
            self.play(GrowArrow(g2), run_time=0.5)
            self.play(drawer.animate.set_opacity(0.45), g1.animate.set_opacity(0.3), g2.animate.set_opacity(0.3),
                      run_time=0.4)
            vo.wait_until("A container is a sealed")
            ct = ctag(["Course version: AC215 L2, 01:22–03:16", "(Image, layer, container, registry)"])
            ct.to_corner(UL, buff=0.45).shift(RIGHT * 0.1)
            box = VGroup(sans("a sealed lunch box of a program", 20, QUERY_C), mono("→ E6", 20, S.GREY)
                         ).arrange(RIGHT, buff=0.2).next_to(ct, RIGHT, buff=0.3)
            box.move_to([0, -3.12, 0])
            self.play(FadeOut(msc), run_time=0.4)
            self.play(FadeIn(ct), FadeIn(box), Indicate(ret.frame, color=QUERY_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 3: AWS, the arrows out
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(ct, box, g1, g2)), run_time=0.5)
            vo.wait_until("Second place: AWS")
            self.play(Indicate(bld[2], color=AWS_C), run_time=0.6)
            amz = serif("Amazon's code · we pay per call", 22, AWS_C).next_to(bld.body, DOWN, buff=0.12)
            self.play(FadeIn(amz), run_time=0.5)
            vo.wait_until("Web holds a phone line")
            a_nova = double_line(web.frame.get_corner(UR) + np.array([-0.15, 0.0, 0]),
                                 nova.frame.get_left() + LEFT * 0.03, gap=0.06, stroke=4)
            phone = serif("a phone line", 20, URL_C).move_to(a_nova.get_center() + np.array([0.15, 0.32, 0]))
            self.play(FadeIn(nova), Create(a_nova), FadeIn(phone), run_time=1.0)
            vo.wait_until("Retrieve asks")
            a_kb = Arrow(ret.frame.get_right() + UP * 0.45, kb.frame.get_left(), buff=0.05, color=URL_C,
                         stroke_width=3, tip_length=0.16)
            self.play(GrowArrow(a_kb), Indicate(kb, color=AWS_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("reads from S3")
            a_s3 = Arrow(ret.frame.get_right() + UP * 0.05, s3.frame.get_left(), buff=0.05, color=URL_C,
                         stroke_width=1.8, tip_length=0.13)
            self.play(GrowArrow(a_s3), Indicate(s3, color=AWS_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("And STS")
            a_sts1 = Arrow(ret.frame.get_right() + DOWN * 0.4, sts.frame.get_left() + UP * 0.08, buff=0.05,
                           color=URL_C, stroke_width=1.8, tip_length=0.13)
            a_sts2 = Arrow(screen.get_right() + DOWN * 1.95, sts.frame.get_left() + DOWN * 0.1, buff=0.05,
                           color=URL_C, stroke_width=1.8, tip_length=0.13)
            self.play(FadeIn(sts), GrowArrow(a_sts1), GrowArrow(a_sts2), run_time=0.9)
            files = VGroup(mono("web → Nova: providers/nova_sonic/session.py:63 · retrieve → KB: app.py:61", 20,
                                S.GREY),
                           mono("retrieve → S3, STS: config.py · just up → STS: justfile:14", 20, S.GREY)
                           ).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([0, -3.1, 0])
            self.play(FadeIn(files), run_time=0.6)
            outs = VGroup(a_nova, phone, a_kb, a_s3, a_sts1, a_sts2)
            self.wait(max(0.1, vo.remaining() - 0.1))

        card_p = pause_and_ponder(self, "The cloud service is gone.\nIn the normal start, just up,\nwhich AWS services are still called?",
                                  seconds=8)
        self.play(FadeOut(card_p), run_time=0.5)

        # ============================================================== 4: the four boxes pulse in turn
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(files), run_time=0.4)
            vo.wait_until("Bedrock")
            bed = DashedVMobject(SurroundingRectangle(VGroup(nova, kb), buff=0.06, corner_radius=0.12,
                                                      color=AWS_C), num_dashes=50)
            bed_l = sans("BEDROCK", 20, AWS_C).move_to(bld.ours)
            self.play(FadeOut(bld.ours), FadeIn(bed_l), Create(bed), run_time=0.7)
            self.play(Indicate(nova, color=AWS_C, scale_factor=1.04), run_time=0.6)
            vo.wait_until("which embeds")
            titan = VGroup(sans("embeds the question with", 20, S.GREY), mono("Titan", 20, AWS_C)
                           ).arrange(RIGHT, buff=0.12)
            titan.move_to([0, -3.1, 0])
            self.play(Indicate(kb, color=AWS_C, scale_factor=1.04), FadeIn(titan), run_time=0.8)
            vo.wait_until("S3, for the name")
            self.play(Indicate(s3, color=AWS_C, scale_factor=1.04), run_time=0.7)
            vo.wait_until("And STS")
            self.play(Indicate(sts, color=AWS_C, scale_factor=1.04), run_time=0.7)
            vo.wait_until("Just demo calls")
            none = VGroup(mono("just demo", 22, QUERY_C), serif("calls none of them.", 22, S.WHITE)
                          ).arrange(RIGHT, buff=0.15).move_to([0, -3.1, 0])
            self.play(FadeOut(titan), FadeIn(none), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 5: toggle 1, just demo
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(none), FadeOut(bed), FadeOut(bed_l), FadeIn(bld.ours), run_time=0.4)
            sw = VGroup(mono("$ just demo", 22, QUERY_C)).move_to([0, -3.1, 0])
            self.play(FadeIn(sw), run_time=0.4)
            self.play(outs.animate.set_opacity(0.0), run_time=1.2)
            self.remove(outs)
            dark = Rectangle(width=bld.body.width, height=bld.body.height + 0.5, stroke_width=0).set_fill(S.BG, 0.75)
            dark.move_to(bld.body).shift(UP * 0.2)
            self.play(FadeIn(dark), FadeOut(amz), run_time=0.8)
            vo.wait_until("Fakes take the place")
            f_web = fake_slot("scripted caller", 2.45).move_to(web_fake_pos)
            f_ret = fake_slot("14 passages", 1.85).move_to(ret_fake_pos)
            self.play(FadeIn(f_web, scale=0.9), FadeIn(f_ret, scale=0.9), run_time=0.9)
            vo.wait_until("behind the same doors")
            self.play(Indicate(web_door, color=URL_C), Indicate(ret_door, color=URL_C), run_time=0.8)
            badge_t = sans("Mock mode · no AWS", 20, S.BG)
            badge = VGroup(RoundedRectangle(width=badge_t.width + 0.3, height=badge_t.height + 0.18, corner_radius=0.1,
                                            stroke_width=0).set_fill(QUERY_C, 1), badge_t)
            badge_t.move_to(badge[0])
            badge.next_to(sw, RIGHT, buff=0.4)
            self.play(FadeIn(badge, scale=1.2), run_time=0.5)
            q = Dot(radius=0.1, color=QUERY_C).move_to(lib_r.get_right())
            self.add(q)
            self.play(q.animate.move_to(f_ret.get_center()), run_time=0.9)
            self.play(q.animate.move_to(lib_r.get_right()), run_time=0.9)
            self.remove(q)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 6: toggle 2, the M3 flashback
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(sw, badge, f_web, f_ret)), FadeOut(dark), FadeOut(drawer), run_time=0.6)
            tint = RoundedRectangle(width=13.2, height=7.2, corner_radius=0.3, stroke_color=S.GOLD, stroke_width=2,
                                    stroke_opacity=0.5).set_fill("#7A5A2E", 0.16).set_z_index(-1)
            when = VGroup(sans("FLASHBACK", 20, S.GOLD), mono("2026-11-15", 22, S.GOLD)).arrange(RIGHT, buff=0.2)
            when.move_to([-0.2, 3.3, 0])
            self.play(FadeIn(tint), FadeIn(when), FadeOut(aws_boxes), FadeOut(ws_lab), FadeOut(ws_note), run_time=0.8)
            lb = VGroup(card("HTTPS load balancer", None, AWS_C, width=3.2), padlock())
            lb[1].next_to(lb[0], DOWN, buff=0.08)
            lb.frame = lb[0].frame
            lb.move_to([ax, 1.65, 0])
            url = mono("https://<SERVICE_URL>", 20, URL_C).move_to([-1.35, 1.7, 0])
            task_box = cbox("retrieve", 2.3, 0.95)
            task_out = DashedVMobject(RoundedRectangle(width=2.7, height=1.35, corner_radius=0.14, stroke_color=AWS_C,
                                                       stroke_width=2.5), num_dashes=50)
            task_lab = sans("FARGATE TASK", 20, AWS_C)
            task = VGroup(task_out, task_box)
            task_box.move_to(task_out)
            task.move_to([ax, 0.05, 0])
            task_lab.next_to(task_out, DOWN, buff=0.06)
            vo.wait_until("retrieve also ran")
            self.play(FadeIn(lb), FadeIn(url), FadeIn(task, shift=DOWN * 0.2), FadeIn(task_lab), run_time=1.0)
            vo.wait_until("one copy")
            spec = text_panel(['"healthCheckPath": "/health",   "containerPort": 8080,',
                               '"image": "<TEAM_ACCOUNT_ID>.dkr.ecr…/ac215-retrieve:<IMAGE_TAG>",',
                               '"cpu": "4096", "memory": "8192", "minTaskCount": 1, "maxTaskCount": 1'],
                              size=20)
            spec.move_to([0, -2.82, 0])
            self.play(FadeIn(spec, shift=UP * 0.15), run_time=0.7)
            # web's arrow re-routes to the cloud; the laptop's retrieve dims
            route = VMobject(stroke_color=URL_C, stroke_width=3).set_points_as_corners(
                [web.frame.get_corner(UR) + LEFT * 0.3, [-3.0, 1.45, 0], [0.3, 1.45, 0]])
            r_tip = Arrow([0.3, 1.45, 0], lb.frame.get_left() + DOWN * 0.1, buff=0.02, color=URL_C, stroke_width=3,
                          tip_length=0.16)
            r_down = Arrow(lb.get_bottom(), task_out.get_top(), buff=0.03, color=URL_C,
                           stroke_width=3, tip_length=0.14)
            ret_dim = Rectangle(width=ret.width + 0.3, height=ret.height + 0.5, stroke_width=0).set_fill(S.BG, 0.72)
            ret_dim.move_to(VGroup(ret, ret_door)).set_z_index(2)
            self.play(FadeIn(ret_dim), Create(route), run_time=0.8)
            self.play(GrowArrow(r_tip), run_time=0.4)
            self.play(GrowArrow(r_down), run_time=0.4)
            vo.wait_until("That is the only service")
            q = Dot(radius=0.1, color=QUERY_C).move_to(lib_r.get_right())
            self.add(q)
            self.play(MoveAlongPath(q, VMobject().set_points_as_corners(
                [lib_r.get_right(), web.frame.get_corner(UR) + LEFT * 0.3, [-3.0, 1.45, 0], [0.3, 1.45, 0],
                 lb.frame.get_left(), task_box.get_center()])), run_time=1.6)
            self.remove(q)
            vo.wait_until("Our training code")
            gpu = VGroup(RoundedRectangle(width=0.55, height=0.38, corner_radius=0.05, stroke_color=AWS_C,
                                          stroke_width=2).set_fill(AWS_C, 0.3), sans("GPU", 20, S.WHITE))
            gpu[1].move_to(gpu[0])
            gpu_t = serif("training: 319 s, ≈ $0.07", 20, MONEY_C)
            gpu_g = VGroup(gpu, gpu_t).arrange(RIGHT, buff=0.12).move_to([ax, -1.3, 0])
            self.play(FadeIn(gpu_g), run_time=0.4)
            self.play(Indicate(gpu, color=QUERY_C, scale_factor=1.3), run_time=0.5)
            self.play(FadeOut(gpu), run_time=0.3)
            self.play(FadeIn(gpu), run_time=0.3)
            vo.wait_until("Then, on November")
            st = stamp("deleted 11-26", size=24).move_to(task)
            self.play(FadeIn(st, scale=1.6), FadeOut(when), run_time=0.5)
            self.play(FadeOut(task_box), FadeOut(VGroup(route, r_tip, r_down)), FadeOut(lb), FadeOut(url),
                      task_out.animate.set_stroke(STALE_C, opacity=0.6), run_time=0.9)
            self.play(FadeOut(VGroup(tint, spec, gpu_g, st, task_out, task_lab)),
                      FadeOut(ret_dim), FadeIn(aws_boxes), FadeIn(ws_lab), FadeIn(ws_note), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 7: toggle 3, a push to GitHub
        stage = VGroup(lap, brw, web, lib, web_door, ret, ret_door, bld, aws_boxes, inner_arrows)
        with self.voiceover(SAY[7]) as vo:
            mini = VGroup(RoundedRectangle(width=1.6, height=1.05, corner_radius=0.08, stroke_color=S.GREY,
                                           stroke_width=2.5),
                          Polygon([-0.9, -0.58, 0], [0.9, -0.58, 0], [1.0, -0.68, 0], [-1.0, -0.68, 0],
                                  stroke_color=S.GREY, stroke_width=2.5)).move_to([-5.4, 2.6, 0])
            mini_acc = DashedVMobject(Rectangle(width=1.6, height=1.05, stroke_color=AWS_C, stroke_width=2.5),
                                      num_dashes=24).move_to([5.4, 2.6, 0])
            self.play(FadeOut(stage), FadeIn(mini), FadeIn(mini_acc), run_time=1.0)
            screen = mini[0]
            run_frame = RoundedRectangle(width=12.6, height=3.6, corner_radius=0.14, stroke_color=RUNNER_C,
                                         stroke_width=2.5).move_to([0, -0.9, 0])
            bar = Rectangle(width=12.6 - 0.3, height=0.38, stroke_width=0).set_fill(BAD_C, 0.85)
            bar.move_to(run_frame.get_top() + DOWN * 0.3)
            bar_t = VGroup(sans("GITHUB RUNNER", 20, S.WHITE), sans("·", 20, S.WHITE),
                           sans("No job has AWS credentials", 20, S.WHITE), mono("(ci.yml)", 20, S.WHITE)
                           ).arrange(RIGHT, buff=0.2).move_to(bar)
            commit = Dot(radius=0.12, color=S.WHITE).move_to(screen.get_center())
            vo.wait_until("Every push")
            self.play(FadeIn(commit, scale=0.3), run_time=0.3)
            self.play(commit.animate.move_to(run_frame.get_center()), Create(run_frame), run_time=1.0)
            self.play(FadeOut(commit, scale=2), FadeIn(bar), FadeIn(bar_t), run_time=0.6)
            cells = VGroup()
            for job, cap in CI_JOBS:
                head = mono(job, 20, S.WHITE)
                body = serif(wrap(cap, 3.4), 20, S.GREY)
                cell = VGroup(head, body).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
                cells.add(cell)
            for i, c in enumerate(cells):
                col, row = i % 3, i // 3
                c.move_to([-6.0 + col * 4.15, 0, 0], aligned_edge=LEFT)
                c.align_to([0, bar.get_bottom()[1] - 0.15 - row * 0.95, 0], UP)
            ticks = VGroup(*[mark_ok(0.26, S.WHITE).next_to(c[0], RIGHT, buff=0.2) for c in cells])
            anchors = ["checks the style", "runs the unit tests", "measures coverage", "tests retrieve",
                       "builds all eight", "clicks through"]
            for i, a in enumerate(anchors):
                vo.wait_until(a)
                self.play(FadeIn(cells[i], shift=RIGHT * 0.1), run_time=0.4)
                self.play(Create(ticks[i]), run_time=0.3)
            note = serif("14 checks · 3 min 20 s · first run 11-26", 20, S.GREY)
            ct2 = ctag(["Course version: AC215 L21, 03:24–05:21", "(The CI loop and the workflow file)"])
            foot = VGroup(note, ct2)
            note.move_to(run_frame.get_corner(DL) + np.array([0.3 + note.width / 2, 0.42, 0]))
            ct2.move_to(run_frame.get_corner(DR) + np.array([-0.2 - ct2.width / 2, 0.42, 0]))
            self.play(FadeIn(foot), run_time=0.5)
            vo.wait_until("No job has AWS")
            self.play(Indicate(bar_t, color=S.WHITE, scale_factor=1.05), run_time=0.8)
            vo.wait_until("When it finishes")
            runner = VGroup(run_frame, bar, bar_t, cells, ticks, foot)
            self.play(runner.animate.rotate(-0.12).shift(DOWN * 4.5).set_opacity(0), run_time=1.2,
                      rate_func=rush_into)
            self.remove(runner)
            no_arrow = serif("no arrow from the runner ever reaches the account", 22, S.GREY).move_to([0, 0.3, 0])
            self.play(FadeIn(no_arrow), Indicate(mini_acc, color=AWS_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # ============================================================== 8: three places, three captions
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(VGroup(mini, mini_acc, no_arrow)), FadeIn(stage), run_time=1.0)
            for d in (web_door, ret_door):
                d[0].set_fill(S.BG, 1)
                d.set_z_index(3)
            c_lap = serif("our code, for real", 24, CODE_C).next_to(base, DOWN, buff=0.2)
            c_aws = serif("Amazon's code, per call", 24, AWS_C).next_to(bld.body, DOWN, buff=0.15)
            ghost = DashedVMobject(RoundedRectangle(width=5.0, height=0.62, corner_radius=0.12, stroke_color=RUNNER_C,
                                                    stroke_width=2), num_dashes=50).move_to([0, -3.2, 0])
            c_gh = serif("GitHub: our code, only to check it", 22, S.WHITE).move_to(ghost)
            self.play(FadeIn(c_lap, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Amazon's code")
            self.play(FadeIn(c_aws, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("and our code runs again")
            self.play(Create(ghost), FadeIn(c_gh), run_time=0.7)
            vo.wait_until("So the containers")
            ep1 = VGroup(serif("your cloud-episode containers", 22, QUERY_C), mono("≈ partly M4", 22, QUERY_C)
                         ).arrange(RIGHT, buff=0.2).move_to([-2.9, 3.25, 0])
            self.play(FadeIn(ep1, shift=DOWN * 0.1), Indicate(VGroup(web, ret), color=QUERY_C, scale_factor=1.02),
                      run_time=0.9)
            sc = see_chips("E6", "E8", "E9", "E11").move_to([4.75, -3.2, 0])
            self.play(FadeIn(sc), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
        self.wait(0.3)
