"""S06 · Three switches and a signed envelope.

0. Switch 1, mock mode (M4): docker-compose.mock.yml `volumes: !reset []` bricks the tunnel up, a FAKE Bedrock answers
   (MEASURED: 0 mounts for the app; born-on 11-23 · Conny · e1c28af). Grader's laptop and CI runner: no AWS account.
1. Switch 2, Windows: blank HOME -> source /.aws (MEASURED); fix `$env:HOME = $HOME` (still true, season 1 E0 S07).
2. Switch 3, the cloud: on ECS no laptop, no profile; a hat drops on the box (deploy/retrieve/README.md:38). Station 10.
3. Station 9: the season's question through retrieve: STS -> bucket name -> S3 GetObject config -> KB id -> Retrieve;
   second question: only Bedrock (lru_cache). READ IN CODE config.py:27-45.
4. One envelope opened (SigV4 header shape: INFERRED, AWS documentation); the secret stays, the signature travels.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BADGE_C, BORN, CONT_C, ERR_C, KB_BUCKET, KB_ID, NARRATION, OK_C, QUESTION, ROUTE_C,
                    STATIONS, STORE_C, badge, born_on, brick_wall, chip, cloud, envelope, evidence_tag, hat, inferred,
                    mark_bad, mark_ok, mono, sans, serif, still_true, svc, text_panel, tunnel)

SAY = NARRATION["S06"]
LABELS = {8: "~/.aws mount", 9: "the SDK signs", 10: "ECS: a hat"}
YEL = S.YELLOW


# ------------------------------------------------------------------ local helpers
def stations(active: int) -> VGroup:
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
    g.move_to(ORIGIN).to_edge(LEFT, buff=0.6).set_y(3.3)
    return g


def my_laptop(width=2.6, height=1.8, label="your laptop") -> VGroup:
    screen = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=S.GREY, stroke_width=2.5)
    base = Polygon(screen.get_corner(DL) + DOWN * 0.06 + LEFT * 0.15, screen.get_corner(DR) + DOWN * 0.06 + RIGHT * 0.15,
                   screen.get_corner(DR) + DOWN * 0.22 + RIGHT * 0.28, screen.get_corner(DL) + DOWN * 0.22 + LEFT * 0.28,
                   stroke_color=S.GREY, stroke_width=2.5)
    lab = sans(label.upper(), 20, S.GREY).next_to(screen, UP, buff=0.1)
    g = VGroup(screen, base, lab)
    g.screen, g.label = screen, lab
    return g


def box_frame(name: str, width: float, height: float) -> VGroup:
    fr = RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=CONT_C,
                          stroke_width=3).set_fill(CONT_C, 0.06)
    hd = VGroup(sans("CONTAINER", 20, CONT_C), mono(name, 22)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    hd.move_to(fr.get_corner(UL), aligned_edge=UL).shift(RIGHT * 0.2 + DOWN * 0.15)
    g = VGroup(fr, hd)
    g.frame, g.head = fr, hd
    return g


def inner_folder(width=2.6, height=0.75, label="/home/app/.aws", color=S.GREY) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=color, stroke_width=2)
    d = DashedVMobject(r, num_dashes=40)
    t = mono(label, 20, color).move_to(r)
    g = VGroup(d, t)
    g.frame, g.label = d, t
    return g


def switch(label: str, extra=None) -> VGroup:
    """A toggle: a pill with a knob (.knob) that slides right when flipped, and its label."""
    pill = RoundedRectangle(width=0.9, height=0.44, corner_radius=0.22, stroke_color=S.GREY, stroke_width=2.5)
    knob = Dot(radius=0.15, color=S.GREY).move_to(pill.get_left() + RIGHT * 0.24)
    lab = sans(label, 24, S.WHITE).next_to(pill, RIGHT, buff=0.2)
    g = VGroup(pill, knob, lab)
    if extra is not None:
        extra.next_to(lab, RIGHT, buff=0.15)
        g.add(extra)
    g.pill, g.knob, g.lab = pill, knob, lab
    return g


def flip(sw, on=True, color=ROUTE_C):
    x = sw.pill.get_right()[0] - 0.24 if on else sw.pill.get_left()[0] + 0.24
    c = color if on else S.GREY
    return AnimationGroup(sw.knob.animate.set_x(x).set_color(c),
                          sw.pill.animate.set_stroke(c).set_fill(c, 0.25 if on else 0))


def windows_glyph(size=0.36, color=S.WHITE) -> VGroup:
    sq = VGroup(*[Square(size / 2 - 0.02, stroke_color=color, stroke_width=2).set_fill(color, 0.3) for _ in range(4)])
    return sq.arrange_in_grid(2, 2, buff=0.04)


def dashed_box(name: str, sub: str | None, color, width=2.6, height=0.9) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=color, stroke_width=2.5)
    d = DashedVMobject(r, num_dashes=40)
    rows = [sans(name, 20, color)]
    if sub:
        rows.append(mono(sub, 20, S.WHITE))
    t = VGroup(*rows).arrange(DOWN, buff=0.06).move_to(r)
    g = VGroup(d, t)
    g.frame = r
    return g


def runner_glyph(label="CI runner") -> VGroup:
    r = RoundedRectangle(width=2.0, height=1.1, corner_radius=0.12, stroke_color=S.WHITE, stroke_width=2.5)
    gear = VGroup(Circle(radius=0.16, stroke_color=S.WHITE, stroke_width=2.5),
                  *[Line(UP * 0.16, UP * 0.26, color=S.WHITE, stroke_width=3).rotate(k * TAU / 6, about_point=ORIGIN)
                    for k in range(6)])
    gear.move_to(r.get_center() + UP * 0.18)
    t = sans(label, 20, S.WHITE).next_to(gear, DOWN, buff=0.1)
    return VGroup(r, gear, t)


class ThreeSwitches(VoiceScene):
    def construct(self):
        trk = stations(8)
        # the small MountTunnel picture
        lap = my_laptop().move_to([-1.2, 1.0, 0])
        lfold = chip("~/.aws", S.GREY, size=22, fill=0.1).move_to(lap.screen)
        box = box_frame("retrieve + web", 3.7, 2.2).move_to([4.6, 1.0, 0])
        inf = inner_folder().move_to([4.6, 0.4, 0])
        tun = tunnel(lfold, inf.frame, width=0.26)
        pic = VGroup(lap, lfold, box, inf, tun)
        m4 = chip("M4", S.WHITE, size=20, fill=0.05)
        sws = VGroup(switch("mock mode", m4), switch("Windows", windows_glyph()), switch("the cloud"))
        sws.arrange(DOWN, buff=0.45, aligned_edge=LEFT).to_edge(LEFT, buff=0.65).set_y(1.0)
        sw_head = sans("THREE SWITCHES", 20, S.GREY).next_to(sws, UP, buff=0.3).align_to(sws, LEFT)

        # 0 ---------------------------------------------------------------- switch 1: mock mode
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), FadeIn(pic), run_time=0.8)
            dot = Dot(radius=0.09, color=STORE_C)
            self.play(MoveAlongPath(dot, Line(tun.start, tun.end)), run_time=0.8, rate_func=linear)
            self.remove(dot)
            vo.wait_until("Three switches change")
            self.play(FadeIn(sw_head), LaggedStart(*[FadeIn(s, shift=RIGHT * 0.2) for s in sws], lag_ratio=0.2),
                      run_time=1.0)
            vo.wait_until("The first is mock mode")
            self.play(flip(sws[0]), run_time=0.5)
            panel = text_panel(["# docker-compose.mock.yml", "  volumes: !reset []"], size=22).move_to([0.6, -1.0, 0])
            self.play(FadeIn(panel), run_time=0.5)
            vo.wait_until("with an empty list of folders")
            self.play(Indicate(panel.rows[1], color=ROUTE_C, scale_factor=1.06), run_time=0.8)
            vo.wait_until("so the tunnel is bricked up")
            bricks = brick_wall(height=0.6, width=0.45).move_to(tun.get_center())
            fake = dashed_box("FAKE", "Bedrock", AWS_C, width=2.6, height=0.75).move_to(inf)
            self.play(FadeIn(bricks, scale=1.3), tun.animate.set_opacity(0.3), run_time=0.6)
            self.play(FadeOut(inf), FadeIn(fake), run_time=0.6)
            meas = evidence_tag("measured", "0 mounts for the app (just demo: retrieve + web)").move_to([0.6, -2.15, 0])
            self.play(FadeIn(meas, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("No badge, and no bill")
            vo.wait_until("You wrote that empty list")
            born = born_on(*BORN["mock"], size=22).move_to([0.6, -2.95, 0])
            self.play(FadeIn(born, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("And that is where Milestone four")
            self.play(FadeOut(VGroup(panel, meas, born)), run_time=0.4)
            gl = my_laptop(width=1.8, height=1.1, label="a grader's laptop").move_to([-1.2, -1.4, 0])
            rn = runner_glyph().move_to([3.6, -1.35, 0])
            x1 = chip("no AWS account", ERR_C, size=20, mono_font=False, fill=0.1).next_to(gl, RIGHT, buff=0.25)
            x2 = chip("no badge", ERR_C, size=20, mono_font=False, fill=0.1).next_to(rn, RIGHT, buff=0.25)
            cap = serif("CI runs with no AWS credentials, by design", 24, S.GREY).move_to([1.3, -3.0, 0])
            self.play(FadeIn(gl), FadeIn(rn), run_time=0.6)
            self.play(FadeIn(x1), FadeIn(x2), FadeIn(cap), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(gl, rn, x1, x2, cap)), FadeOut(bricks), FadeOut(fake), FadeIn(inf),
                  tun.animate.set_opacity(1), run_time=0.6)
        tun.band.set_fill(opacity=0.15)

        # 1 ---------------------------------------------------------------- switch 2: Windows, blank HOME
        with self.voiceover(SAY[1]) as vo:
            self.play(flip(sws[0], on=False), flip(sws[1]), run_time=0.6)
            vo.wait_until("The tunnel starts from your home folder")
            home = mono('HOME = ""', 24, ERR_C).move_to([-1.2, -0.8, 0])
            self.play(FadeIn(home), Indicate(lfold, color=ROUTE_C), run_time=0.8)
            vo.wait_until("if the home variable is blank")
            root = inner_folder(width=2.4, height=0.7, label="/.aws (empty)", color=ERR_C).move_to([1.3, -1.6, 0])
            tun2 = tunnel(root.frame, inf.frame, width=0.26)
            self.play(FadeIn(root), lfold.animate.set_opacity(0.3), run_time=0.6)
            self.play(Transform(tun, tun2), run_time=1.0)
            meas2 = evidence_tag("measured", "blank HOME → source: /.aws").move_to([1.3, -2.55, 0])
            self.play(FadeIn(meas2), run_time=0.5)
            vo.wait_until("The one-line fix")
            ps = VGroup(mono("PS> $env:HOME = $HOME", 24, OK_C), still_true(size=20)).arrange(RIGHT, buff=0.3)
            ps.move_to([1.3, -3.25, 0])
            self.play(FadeIn(ps, shift=UP * 0.1), run_time=0.6)
            tun3 = tunnel(lfold, inf.frame, width=0.26)
            self.play(Transform(tun, tun3), lfold.animate.set_opacity(1), root.animate.set_opacity(0.25),
                      home.animate.set_opacity(0.3), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(home, root, meas2, ps)), run_time=0.5)

        # 2 ---------------------------------------------------------------- switch 3: the cloud
        with self.voiceover(SAY[2]) as vo:
            self.play(flip(sws[1], on=False), flip(sws[2]), run_time=0.6)
            vo.wait_until("On ECS there is no laptop")
            self.play(FadeOut(VGroup(lap, lfold, tun), shift=LEFT * 0.8), FadeOut(inf), run_time=0.8)
            cl = cloud("", width=6.4)
            cl.label.set_opacity(0)
            cl.move_to([2.4, 0.35, 0])
            cl_lab = chip("AWS · ECS", AWS_C, size=22, mono_font=False, fill=0.1).next_to(cl, DOWN, buff=0.1)
            self.play(box.animate.move_to([2.4, 0.2, 0]), run_time=0.8)
            self.play(FadeIn(cl), FadeIn(cl_lab), run_time=0.7)
            nop = chip("no AWS_PROFILE", S.GREY, size=20, fill=0.05).move_to(box.frame).shift(DOWN * 0.4)
            self.play(FadeIn(nop), run_time=0.4)
            vo.wait_until("The container gets a badge of its own")
            trk10 = stations(10)
            h = hat(None, width=1.3).move_to([2.4, 3.6, 0])
            self.play(FadeOut(trk), FadeIn(trk10), run_time=0.4)
            trk = trk10
            self.play(h.animate.next_to(box.frame, UP, buff=0.0).shift(RIGHT * 0.6), run_time=0.9,
                      rate_func=rate_functions.ease_in_quad)
            hl = VGroup(serif("no profile at all · the task role, E9", 24),
                        evidence_tag("code", "deploy/retrieve/README.md:38")).arrange(DOWN, buff=0.2)
            hl.move_to([1.5, -2.95, 0])
            self.play(FadeIn(hl, shift=UP * 0.1), Flash(h, color=BADGE_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(cl, cl_lab, box, nop, h, hl, sws, sw_head)), run_time=0.6)

        # 3 ---------------------------------------------------------------- station 9: the question's route
        with self.voiceover(SAY[3]) as vo:
            trk9 = stations(9)
            self.play(FadeOut(trk), FadeIn(trk9), run_time=0.5)
            trk = trk9
            q = serif(f"“{QUESTION}”", 26, YEL).move_to([0, 2.5, 0])
            web = svc("web", width=2.2, sub_size=20).move_to([-5.2, 1.0, 0])
            ret = svc("retrieve", width=2.2, sub_size=20).move_to([-5.2, -0.8, 0])
            self.play(FadeIn(q), FadeIn(web), FadeIn(ret), run_time=0.8)
            tok = Dot(radius=0.12, color=YEL).move_to(q.get_left())
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(web), run_time=0.7)
            self.play(tok.animate.move_to(ret), run_time=0.6)
            specs = [("STS · which account am I in?", AWS_C, False),
                     (f"bucket {KB_BUCKET}", STORE_C, True),
                     ("S3 GetObject config/knowledge-base.json", STORE_C, True),
                     (f"knowledge base id {KB_ID}", S.GREY, False),
                     ("Bedrock · Retrieve", AWS_C, False)]
            steps = VGroup(*[chip(t, c, size=20, mono_font=m, fill=0.04) for t, c, m in specs])
            steps.arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to([0, -0.15, 0]).align_to([-2.4, 0, 0], LEFT)
            ax = steps.get_left()[0] + 0.4
            arrs = VGroup(*[Arrow([ax, a.get_bottom()[1], 0], [ax, b.get_top()[1], 0], buff=0.02, color=ROUTE_C,
                                  stroke_width=3, max_tip_length_to_length_ratio=0.5)
                            for a, b in zip(steps, steps[1:])])
            entry = Arrow(ret.get_right(), steps[0].get_left(), buff=0.1, color=ROUTE_C, stroke_width=3)
            self.play(FadeIn(steps.copy().set_opacity(0.25)), run_time=0.3)
            ghost = self.mobjects[-1]
            signed = chip("signed by your badge", ROUTE_C, size=20, mono_font=False, fill=0.1).next_to(ret, DOWN,
                                                                                                    buff=0.25).set_x(-4.5)
            self.play(FadeIn(signed), run_time=0.4)
            anchors = ["retrieve first asks STS", "and builds the bucket name", "It reads a small config file",
                       "to learn the knowledge base's", "and only then calls Bedrock's"]
            for i, (st, an) in enumerate(zip(steps, anchors)):
                vo.wait_until(an)
                anims = [FadeIn(st), st.bg.animate.set_fill(st.bg.get_stroke_color(), 0.25)]
                if i == 0:
                    anims += [GrowArrow(entry), tok.animate.move_to(st.get_left())]
                else:
                    anims += [GrowArrow(arrs[i - 1]), tok.animate.move_to(st.get_left())]
                self.play(*anims, run_time=0.6)
            self.play(FadeOut(tok), Flash(steps[4], color=AWS_C), run_time=0.5)
            vo.wait_until("Ask a second question")
            self.play(steps.animate.set_opacity(0.3), arrs.animate.set_opacity(0.3), run_time=0.5)
            tok2 = Dot(radius=0.12, color=YEL).move_to(q.get_left())
            self.play(FadeIn(tok2), run_time=0.2)
            self.play(tok2.animate.move_to(web), run_time=0.5)
            self.play(tok2.animate.move_to(ret), run_time=0.5)
            skip = CurvedArrow(ret.get_right() + DOWN * 0.2, steps[4].get_left() + LEFT * 0.05, color=ROUTE_C,
                               angle=0.6, stroke_width=3)
            vo.wait_until("and only Bedrock lights up")
            self.play(Create(skip), tok2.animate.move_to(steps[4].get_left()), steps[4].animate.set_opacity(1),
                      run_time=0.8)
            self.play(FadeOut(tok2), Flash(steps[4], color=AWS_C), run_time=0.4)
            vo.wait_until("the account and the I D are remembered")
            notes = VGroup()
            for i in (0, 2):
                n = chip("remembered\n(lru_cache)", YEL, size=20, mono_font=False, fill=0.2).rotate(0.05)
                n.next_to(steps[i], RIGHT, buff=0.2)
                notes.add(n)
            self.play(LaggedStart(*[FadeIn(n, shift=DOWN * 0.2) for n in notes], lag_ratio=0.3), run_time=0.8)
            src = evidence_tag("code", "src/retrieve/careonex_retrieve/config.py:27-45").move_to([0, -3.15, 0])
            self.play(FadeIn(src), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(q, web, ret, steps, arrs, entry, ghost, signed, skip, notes, src)), run_time=0.6)

        # 4 ---------------------------------------------------------------- the envelope opened (SigV4)
        with self.voiceover(SAY[4]) as vo:
            env = envelope(0.9).move_to([0, 1.2, 0])
            self.play(FadeIn(env, scale=0.6), run_time=0.5)
            lines = ["POST https://bedrock-agent-runtime.us-east-1.amazonaws.com/…/retrieve",
                     "Authorization: AWS4-HMAC-SHA256 Credential=<key id>/…,",
                     "               Signature=<hex>",
                     "X-Amz-Security-Token: <session token>",
                     "X-Amz-Date: 20261130T…"]
            panel = text_panel(lines, size=20, border=YEL).move_to([0, 1.45, 0])
            vo.wait_until("It is an ordinary HTTPS post")
            self.play(ReplacementTransform(env, panel.bg), FadeIn(panel.rows[0]), run_time=0.8)
            self.play(Indicate(panel.rows[0], color=YEL, scale_factor=1.03), run_time=0.7)
            rbox = box_frame("retrieve", 4.0, 2.3).move_to([-4.3, -1.75, 0])
            b = badge(hours=False, scale=1.0).move_to(rbox.frame).shift(DOWN * 0.3 + LEFT * 0.3)
            self.play(FadeIn(rbox), FadeIn(b), run_time=0.6)
            vo.wait_until("The secret key never travels")
            sec = b.slots[1]
            sec_l = sans("secret", 20, YEL).next_to(b, RIGHT, buff=0.1).set_y(sec.get_y())
            self.play(sec.animate.set_stroke(YEL, 4).set_fill(YEL, 0.35), FadeIn(sec_l), run_time=0.6)
            vo.wait_until("computes a signature")
            sig = chip("signature", ROUTE_C, size=20, fill=0.25).move_to(sec)
            self.play(FadeIn(sig, scale=0.5), run_time=0.4)
            self.play(sig.animate.next_to(panel.rows[2], RIGHT, buff=0.3), run_time=1.0)
            vo.wait_until("which goes into a header")
            self.play(FadeIn(panel.rows[1]), FadeIn(panel.rows[2]), FadeOut(sig), run_time=0.6)
            vo.wait_until("a timestamp")
            self.play(FadeIn(panel.rows[4]), run_time=0.4)
            vo.wait_until("and the session token")
            self.play(FadeIn(panel.rows[3]), Indicate(b.slots[2], color=YEL), run_time=0.5)
            stays = chip("stays in the box", YEL, size=20, mono_font=False, fill=0.1).next_to(rbox, UP, buff=0.15)
            self.play(FadeIn(stays), run_time=0.4)
            vo.wait_until("AWS recomputes the signature")
            desk_f = RoundedRectangle(width=4.6, height=2.3, corner_radius=0.16, stroke_color=AWS_C,
                                      stroke_width=3).set_fill(AWS_C, 0.08)
            desk_h = sans("AWS", 20, AWS_C)
            rows = VGroup(serif("recompute the signature", 24), serif("check the clock", 24),
                          serif("→ the rulebook (next)", 24, S.GREY)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            desk = VGroup(desk_f, desk_h, rows).move_to([3.9, -1.75, 0])
            desk_h.move_to(desk_f.get_corner(UL), aligned_edge=UL).shift(RIGHT * 0.2 + DOWN * 0.12)
            rows.move_to(desk_f).shift(DOWN * 0.15 + LEFT * 0.2)
            small = envelope(0.6).move_to(rbox.frame.get_right() + RIGHT * 0.5)
            self.play(FadeIn(desk_f), FadeIn(desk_h), FadeIn(small), run_time=0.5)
            self.play(small.animate.move_to(desk_f.get_left() + RIGHT * 0.05), run_time=0.8, rate_func=linear)
            self.play(FadeOut(small), FadeIn(rows[0]), run_time=0.4)
            ok1 = mark_ok(0.3).next_to(rows[0], RIGHT, buff=0.2)
            self.play(FadeIn(ok1, scale=1.3), run_time=0.3)
            vo.wait_until("checks the clock")
            ok2 = mark_ok(0.3).next_to(rows[1], RIGHT, buff=0.2).align_to(ok1, LEFT)
            self.play(FadeIn(rows[1]), FadeIn(ok2, scale=1.3), Indicate(panel.rows[4], color=YEL), run_time=0.6)
            vo.wait_until("and only then opens the rulebook")
            self.play(FadeIn(rows[2], shift=RIGHT * 0.1), run_time=0.5)
            tag = inferred("header shape: AWS documentation").move_to([0, -3.3, 0])
            self.play(FadeIn(tag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
