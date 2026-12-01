"""S04 · Where the seal breaks (SealedEnvelope, the break).

1. The sealed envelope crosses the PINK cloud of strangers' routers (they see only the outside) and reaches the
   load balancer's door 443. Zoom into the task: cli.py:27 starts uvicorn with a host and a port only (READ IN CODE);
   grep for certfile finds nothing (MEASURED).
2. At the desk the padlock breaks in two (PURPLE INFERRED, settle at M5); the plain letter walks a tunnel "inside
   AWS's network (the VPC)" to door 8080 (config.py:13, express-service.json:9). Team sketch: HTTPS on hop 1 only.
3. The plain letter at the desk: the key line readable, an eye above the desk. PONDER P1.
4. Answer card; the "if not" path: a second padlock on the last hop, a certificate inside the container.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, dashed_outline, CLI_RUN, ERR_C, GUESS_C, KEY_DOTS, LAPTOP_C, NARRATION, OK_C, PORT_C,
                    QUESTION_C, SERVICE_URL, STOPS, TEAM_SKETCH, TLS_C, answer_card, aws_box, chip, door,
                    envelope, evidence_tag, fargate_task, inferred, mark_bad, mono, padlock, pause_and_ponder,
                    sans, serif, svc, text_panel)

SAY = NARRATION["S04"]


# ------------------------------------------------------------------ local helpers
def trk(active: str) -> VGroup:
    """A readable five-stop window of the twelve-stop journey (the full strip would be ~10 pt)."""
    i = STOPS.index(active)
    lo = max(0, min(i - 2, len(STOPS) - 5))
    chips = []
    for j in range(lo, lo + 5):
        on = j == i
        col = PORT_C if on else (S.GREY if j < i else S.GREY_DARK)
        chips.append(chip(STOPS[j], col, size=20, fill=0.35 if on else (0.15 if j < i else 0.04)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.24)
    arrows = VGroup(*[Line(a.get_right() + RIGHT * 0.04, b.get_left() + LEFT * 0.04, color=S.GREY_DARK,
                           stroke_width=2) for a, b in zip(chips, chips[1:])])
    count = sans(f"stop {i + 1} of {len(STOPS)}", 20, S.GREY)
    g = VGroup(count, VGroup(row, arrows)).arrange(RIGHT, buff=0.3)
    if g.width > 13.1:
        g = VGroup(row, arrows)
    if g.width > 13.1:
        g.scale_to_fit_width(13.1)
    g.to_edge(UP, buff=0.42)
    return g


def task_box(width: float = 1.9, height: float = 1.0) -> VGroup:
    """The task: BLUE retrieve CONTAINER in a dashed ORANGE microVM outline, labelled at 20 pt. .box .outline"""
    box = svc("retrieve", None, width=width, height=height)
    out = dashed_outline(box, AWS_BOX_C, buff=0.22)
    lab = sans("the machine AWS rents", 20, AWS_BOX_C).next_to(out, UP, buff=0.06)
    g = VGroup(out, box, lab)
    g.box, g.outline, g.label = box, out, lab
    return g


def desk_box(width: float = 2.8, height: float = 1.0) -> VGroup:
    return aws_box("load balancer", None, width=width, height=height, name_size=22, tag_size=20)


def indent_fix(panel: VGroup, lines: list[str], size: float) -> VGroup:
    """text_panel's no-break-space indentation renders at zero width here: shift each row by its indent."""
    cw = mono("x" * 20, size).width / 20
    for row, ln in zip(panel.rows, lines):
        n = len(ln) - len(ln.lstrip(" "))
        if n:
            row.shift(RIGHT * n * cw)
    need = max(r.get_right()[0] for r in panel.rows) + 0.25 - panel.bg.get_left()[0]
    if need > panel.bg.width:
        left = panel.bg.get_left()
        panel.bg.stretch_to_fit_width(need)
        panel.bg.move_to(left + RIGHT * need / 2)
    return panel


def eye(color: str = S.WHITE, w: float = 0.5) -> VGroup:
    up = ArcBetweenPoints(LEFT * w / 2, RIGHT * w / 2, angle=-1.6, color=color, stroke_width=3)
    dn = ArcBetweenPoints(LEFT * w / 2, RIGHT * w / 2, angle=1.6, color=color, stroke_width=3)
    pupil = Dot(radius=w * 0.13, color=color)
    return VGroup(up, dn, pupil)


def stranger_cloud(width: float = 2.9, height: float = 1.6) -> VGroup:
    """A PINK dashed cloud of strangers' routers (three small router discs)."""
    blobs = VGroup(*[Circle(radius=r).move_to([x, y, 0]) for r, x, y in
                     [(0.55, -0.75, -0.1), (0.7, 0.0, 0.15), (0.55, 0.8, -0.1), (0.45, 0.35, -0.35),
                      (0.45, -0.35, -0.35)]])
    outline = Union(*blobs, color=PORT_C, stroke_width=2.5).set_fill(PORT_C, 0.06)
    outline.stretch_to_fit_width(width).stretch_to_fit_height(height)
    outline = DashedVMobject(outline, num_dashes=60)
    routers = VGroup(*[VGroup(Circle(radius=0.16, stroke_color=PORT_C, stroke_width=2).set_fill(S.BG, 1),
                              Line(LEFT * 0.09, RIGHT * 0.09, color=PORT_C, stroke_width=2))
                       for _ in range(3)])
    routers.arrange(RIGHT, buff=0.55).move_to(outline).shift(UP * 0.05)
    g = VGroup(outline, routers)
    g.outline, g.routers = outline, routers
    return g


def plain_letter(size: float = 20) -> VGroup:
    """A short, unsealed version of the letter (the lines that matter here)."""
    lines = ["POST /retrieve HTTP/1.1", f"Host: {SERVICE_URL}", f"X-Api-Key: {KEY_DOTS}",
             '{"query": "What is the income limit…"}']
    p = text_panel(lines, size=size)
    frame = RoundedRectangle(width=p.width + 0.1, height=p.height + 0.1, corner_radius=0.08,
                             stroke_color=QUESTION_C, stroke_width=2.5).move_to(p)
    g = VGroup(p, frame)
    g.rows = p.rows
    return g


def mini_letter(w: float = 0.55, h: float = 0.4) -> VGroup:
    """A tiny open YELLOW letter (a page with lines) for travelling."""
    page = Rectangle(width=w, height=h, stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 1)
    rows = VGroup(*[Line(LEFT * w * 0.35, RIGHT * w * 0.35, color=QUESTION_C, stroke_width=1.5)
                    for _ in range(3)]).arrange(DOWN, buff=h * 0.18).move_to(page)
    return VGroup(page, rows).set_z_index(6)


class WhereTheSealBreaks(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- envelope crosses; not in our code
        with self.voiceover(SAY[0]) as vo:
            tr = trk("seal")
            # the route along the top: laptop · cloud · desk (door 443) · task (door 8080)
            web = VGroup(RoundedRectangle(width=1.1, height=0.6, corner_radius=0.08, stroke_color=S.BLUE,
                                          stroke_width=2.5).set_fill(S.BLUE, 0.12), mono("web", 24, S.WHITE))
            lap_frame = RoundedRectangle(width=1.5, height=1.1, corner_radius=0.1, stroke_color=LAPTOP_C,
                                         stroke_width=2.5).move_to(web)
            lap_lab = sans("laptop", 20, LAPTOP_C).next_to(lap_frame, DOWN, buff=0.08)
            laptop = VGroup(lap_frame, web, lap_lab).move_to([-5.75, 1.4, 0])
            cloud = stranger_cloud(2.5, 1.5).move_to([-3.35, 1.55, 0])
            cloud_lab = serif("strangers' routers", 20, PORT_C).next_to(cloud, DOWN, buff=0.1)
            desk = desk_box().move_to([0.35, 1.45, 0])
            d443 = door("443").next_to(desk.frame, LEFT, buff=0.04).align_to(desk.frame, DOWN)
            task = task_box().move_to([4.95, 1.3, 0])
            d8080 = door("8080").next_to(task.outline, LEFT, buff=0.02).align_to(task.box.frame, DOWN)
            self.play(FadeIn(tr), FadeIn(laptop), FadeIn(cloud), FadeIn(cloud_lab), run_time=0.8)
            self.play(FadeIn(desk), FadeIn(d443), FadeIn(task), FadeIn(d8080), run_time=0.8)

            # the sealed envelope rides across; every router sees only the outside
            env = envelope(0.8, 0.5, sealed=True).move_to(laptop.get_right() + RIGHT * 0.1 + UP * 0.1)
            env.set_z_index(6)
            outside = VGroup(mono(f"to: {SERVICE_URL}", 20, PORT_C), mono("about 200 bytes", 20, PORT_C)
                             ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            outside.next_to(cloud_lab, DOWN, buff=0.18)
            eyes = VGroup(*[eye(PORT_C, 0.34).next_to(r, UP, buff=0.08) for r in cloud.routers])
            self.play(FadeIn(env, scale=0.6), run_time=0.4)
            self.play(env.animate.move_to(cloud.get_center() + DOWN * 0.05), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(e, shift=DOWN * 0.05) for e in eyes], lag_ratio=0.25),
                      FadeIn(outside), run_time=0.8)
            self.play(env.animate.move_to(d443.frame.get_center() + LEFT * 0.5), FadeOut(eyes), run_time=0.9)
            vo.wait_until("Not in our code")

            # zoom into the task: cli.py:27, host and port only
            cl = ["# cli.py:27", 'uvicorn.run("careonex_retrieve.app:app",', '            host="0.0.0.0", port=args.port,',
                  '            log_level="info")']
            code = indent_fix(text_panel(cl, size=22, colors={0: S.GREY}, t2c={"host=": PORT_C, "port=": PORT_C}),
                              cl, 22)
            code.move_to([-1.6, -1.35, 0])
            zoom = DashedLine(task.get_bottom(), code.get_corner(UR) + LEFT * 0.4, color=S.GREY, stroke_width=2)
            ctag = evidence_tag("code").next_to(code, UP, buff=0.1).align_to(code, LEFT)
            self.play(FadeOut(outside), Create(zoom), FadeIn(code, shift=UP * 0.1), FadeIn(ctag), run_time=0.9)
            vo.wait_until("started with a host and a port")
            hp = VGroup(*[SurroundingRectangle(code.rows[2], buff=0.06, color=PORT_C, corner_radius=0.06)])
            self.play(Create(hp), run_time=0.6)
            vo.wait_until("no certificate")
            nocert = VGroup(chip("no certificate argument", ERR_C, size=22, mono_font=False),
                            chip("no key file · no TLS", ERR_C, size=22, mono_font=False)
                            ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            nocert.next_to(code, RIGHT, buff=0.35).align_to(code, UP)
            self.play(FadeIn(nocert[0], shift=LEFT * 0.1), run_time=0.5)
            self.play(FadeIn(nocert[1], shift=LEFT * 0.1), run_time=0.5)
            vo.wait_until("Nowhere in our source")
            grep = VGroup(mono('$ grep -rn "ssl_certfile\\|certfile" src/', 20, S.WHITE),
                          mono("(nothing)", 20, S.GREY)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            gbox = SurroundingRectangle(grep, buff=0.15, color=S.GREY_DARK, corner_radius=0.08
                                        ).set_fill(S.GREY_DARKER, 1)
            gtag = evidence_tag("measured")
            ggrp = VGroup(VGroup(gbox, grep), gtag).arrange(RIGHT, buff=0.25)
            ggrp.next_to(code, DOWN, buff=0.2).align_to(code, LEFT)
            self.play(FadeIn(ggrp, shift=UP * 0.1), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the desk opens it; plain to 8080
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(code, ctag, hp, nocert, ggrp, zoom)), run_time=0.5)
            self.play(env.animate.move_to(desk.frame.get_top() + UP * 0.38), run_time=0.7)
            # the padlock breaks into two halves that fall away
            lock = env.lock
            broken = padlock(size=lock.width, broken=True).move_to(lock)
            self.remove(lock)
            env.remove(lock)
            self.add(broken.set_z_index(7))
            vo.wait_until("the load balancer opens the envelope")
            self.play(broken[0].animate.shift(DOWN * 0.7 + LEFT * 0.3).rotate(0.6).set_opacity(0),
                      broken[1].animate.shift(DOWN * 0.7 + RIGHT * 0.3).rotate(-0.6).set_opacity(0),
                      broken[2].animate.shift(UP * 0.4).set_opacity(0), run_time=0.9)
            self.remove(broken)
            brk = VGroup(inferred("TLS ends at the load balancer", size=20),
                         serif("settle at M5: describe-listeners, describe-target-groups", 20, GUESS_C)
                         ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            brk.move_to([-0.2, -0.45, 0])
            pin = Line(brk.get_top() + UP * 0.02, desk.frame.get_bottom(), color=GUESS_C, stroke_width=2)
            ml = mini_letter().move_to(env)
            self.play(FadeOut(env, scale=0.8), FadeIn(ml, scale=0.8), FadeIn(brk), Create(pin), run_time=0.8)

            # the tunnel inside AWS's network to door 8080
            y = desk.get_center()[1] - 0.1
            x0, x1 = desk.frame.get_right()[0] + 0.05, d8080.frame.get_left()[0] - 0.05
            tunnel = VGroup(Line([x0, y + 0.32, 0], [x1, y + 0.32, 0], color=AWS_BOX_C, stroke_width=2),
                            Line([x0, y - 0.32, 0], [x1, y - 0.32, 0], color=AWS_BOX_C, stroke_width=2))
            tlab = serif("inside AWS's network (the VPC)", 20, AWS_BOX_C).move_to([2.4, 0.22, 0])
            self.play(Create(tunnel), FadeIn(tlab), run_time=0.7)
            self.play(ml.animate.move_to([x1 - 0.35, y, 0]), run_time=1.2)
            self.play(Indicate(d8080, color=PORT_C), run_time=0.6)
            ports = VGroup(VGroup(mono('config.py:13   PORT … "8080"', 20, S.WHITE), evidence_tag("code")
                                  ).arrange(RIGHT, buff=0.2),
                           VGroup(mono('express-service.json:9   "containerPort": 8080', 20, S.WHITE),
                                  evidence_tag("code")).arrange(RIGHT, buff=0.2)
                           ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            ports.move_to([1.3, -1.6, 0])
            self.play(FadeIn(ports, shift=UP * 0.1), run_time=0.7)

            vo.wait_until("The sketch labels only the first hop")
            sk = mono(TEAM_SKETCH, 20, S.WHITE)
            sk_box = SurroundingRectangle(sk, buff=0.18, color=S.GREY_DARK, corner_radius=0.08
                                          ).set_fill(S.GREY_DARKER, 1)
            sk_tag = VGroup(evidence_tag("notes"), mono("2-deployment-ecs-express.md:32", 20, S.GREY)
                            ).arrange(RIGHT, buff=0.2)
            sketch = VGroup(VGroup(sk_box, sk), sk_tag).arrange(DOWN, buff=0.12)
            sketch.move_to([0, -2.75, 0])
            # circle "--HTTPS-->" (the first hop only)
            n0 = TEAM_SKETCH.index("--HTTPS-->")
            chars = [c for c in TEAM_SKETCH if not c.isspace()]
            a = len([c for c in TEAM_SKETCH[:n0] if not c.isspace()])
            b = a + len("--HTTPS-->")
            ring = SurroundingRectangle(sk[a:b], buff=0.07, color=PORT_C, corner_radius=0.06)
            self.play(FadeIn(sketch, shift=UP * 0.1), run_time=0.7)
            self.play(Create(ring), run_time=0.6)
            assert len(chars) == len(sk)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the desk can read it all
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(sketch, ring, ports, brk, pin, cloud, cloud_lab, laptop, tunnel, tlab, ml)),
                      run_time=0.6)
            row = VGroup(desk, d443, task, d8080)
            self.play(row.animate.shift(UP * 0.2), run_time=0.5)
            pl = plain_letter(22).move_to([0.3, -1.3, 0])
            peek = eye(S.WHITE, 0.6).next_to(desk, UP, buff=0.12)
            look = DashedLine(desk.get_bottom() + DOWN * 0.05, pl.get_top() + UP * 0.05, color=S.GREY,
                              stroke_width=2)
            self.play(FadeIn(pl, shift=UP * 0.1), run_time=0.7)
            self.play(FadeIn(peek, scale=0.6), Create(look), run_time=0.6)
            vo.wait_until("our key included")
            key_hl = SurroundingRectangle(pl.rows[2], buff=0.07, color=QUESTION_C, corner_radius=0.06)
            unsealed = chip("unsealed: readable", S.WHITE, size=20, mono_font=False).next_to(pl, DOWN, buff=0.2)
            self.play(Create(key_hl), FadeIn(unsealed), run_time=0.7)
            vo.wait_until("Is that a problem")
            self.play(Indicate(pl.rows[2], color=QUESTION_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.5)
        card = pause_and_ponder(self, "The load balancer can read our key.\nWhy is that acceptable here, and what\n"
                                      "would you change if it weren't?", seconds=8)

        # 4 ---------------------------------------------------------------- answer + the "if not" path
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(card), run_time=0.4)
            ans = answer_card("AWS's own machine\nthe plain hop stays inside our VPC\n"
                              "the task's door list admits only the load balancer", width=8.4, size=26)
            ans.move_to([-1.6, 1.85, 0])
            inf = inferred("door list: S07", size=20).next_to(ans, RIGHT, buff=0.25)
            self.play(FadeIn(ans, shift=DOWN * 0.1), run_time=0.7)
            vo.wait_until("the task's door list")
            self.play(FadeIn(inf), Indicate(ans.bg, color=OK_C, scale_factor=1.02),
                      run_time=0.7)
            vo.wait_until("If that weren't enough")
            # the end-to-end path: a padlock on both hops, a certificate inside the container
            desk2 = desk_box(2.8, 0.9).move_to([-1.5, -1.2, 0])
            task2 = task_box(1.9, 0.9).move_to([3.4, -1.35, 0])
            hop1 = Arrow([-5.3, -1.2, 0], desk2.frame.get_left(), buff=0.05, color=PORT_C, stroke_width=3)
            lap2 = sans("laptop", 20, S.GREY).next_to(hop1, LEFT, buff=0.1)
            hop2 = Arrow(desk2.frame.get_right(), task2.outline.get_left(), buff=0.05, color=PORT_C,
                         stroke_width=3)
            l1 = padlock(0.32).next_to(hop1, UP, buff=0.08)
            l2 = padlock(0.32).next_to(hop2, UP, buff=0.08)
            iflab = serif("If not: seal the last hop too (end-to-end TLS)", 24, S.WHITE).move_to([0, 0.05, 0])
            self.play(FadeIn(iflab), FadeIn(lap2), FadeIn(desk2), FadeIn(task2), GrowArrow(hop1), FadeIn(l1), run_time=0.8)
            self.play(GrowArrow(hop2), run_time=0.5)
            self.play(FadeIn(l2, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("with a certificate inside the container")
            cert = VGroup(RoundedRectangle(width=1.5, height=0.5, corner_radius=0.05, stroke_color=TLS_C,
                                           stroke_width=2).set_fill(S.BG, 1),
                          sans("certificate", 20, TLS_C))
            cert[1].move_to(cert[0])
            cert.next_to(task2.outline, DOWN, buff=0.12)
            self.play(FadeIn(cert, shift=UP * 0.2), run_time=0.6)
            vo.wait_until("and then you would have to")
            care = chip("HTTPS target group · you renew and rotate it", S.GREY, size=20, mono_font=False)
            care.move_to([-1.0, -3.05, 0])
            self.play(FadeIn(care, shift=UP * 0.1), Indicate(cert, color=QUESTION_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
