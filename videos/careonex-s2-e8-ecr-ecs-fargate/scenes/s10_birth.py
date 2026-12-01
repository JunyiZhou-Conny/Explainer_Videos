"""S10 · What it built, and a five-minute birth.

1. `ExpressBuilds` ring: an ORANGE builder in a WHITE hard-hat (the infrastructure role) builds, one by one, the ALB
   desk (PINK door :443, PURPLE padlock = certificate, INFERRED), the street sign https://<SERVICE_URL>, the target
   group clipboard, two fence segments (security groups), the scaling dial 1–1, the log group book, the RollbackAlarm
   smoke detector. Every piece then gets a small WHITE hat: "built by the infrastructure hat". TEAM NOTES.
2. Two dashed GREY "left out on purpose" boxes (cluster → default, networkConfiguration → the ready-made private
   network, E9). A callout on the ALB and the fences: "you can look; only Express may change them" (E5's doors).
3. Why a receptionist for one copy: a visitor goes sign → desk → task; the task restarts and its IP label changes
   (10.x.x.7 → 10.x.x.42, ILLUSTRATIVE) while the sign stays put; the stethoscope taps /health before a visitor is
   sent. INFERRED (general ALB behaviour).
4. `BirthTimeline` 23:04:41 → 23:10:15 UTC, four ticks, three coloured segments with INFERRED labels, a cursor that
   runs along it, count-up to 302 s (MEASURED). Tracker: building → task → steady.
5. A thin RED 30 s stripe after steady ("HTML 503 from the receptionist: see E9"), then GREEN /health 200
   "loaded": true, "threads": 2. Claude's 23:19 born-on chip (02acec1, record the first deployment).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BIRTH, BIRTH_SECONDS, ERR_C, GUESS_C, HAT_C, LOG_GROUP, NARRATION, OK_C, PORT_C,
                    QUESTION_C, SERVICE_URL, TRACK_P2, born_on, chip, evidence_tag, hat, inferred, mark_ok, mono,
                    sans, serif, smoke_detector, svc, token, tracker)

SAY = NARRATION["S10"]

GLYPH_C = AWS_C


# ------------------------------------------------------------------ glyphs (this scene only)
def padlock(color: str = GUESS_C, s: float = 0.22) -> VGroup:
    body = RoundedRectangle(width=s * 1.3, height=s, corner_radius=0.03, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.35)
    shackle = Arc(radius=s * 0.42, start_angle=0, angle=PI, color=color, stroke_width=2.5)
    shackle.next_to(body, UP, buff=0)
    return VGroup(body, shackle)


def desk(width: float = 1.5) -> VGroup:
    """The receptionist desk (ALB): a counter top and front panel, PINK door :443 behind it, padlock."""
    top = Line([-width / 2, 0, 0], [width / 2, 0, 0], color=GLYPH_C, stroke_width=5)
    front = Rectangle(width=width * 0.9, height=0.42, stroke_color=GLYPH_C, stroke_width=2.5
                      ).set_fill(GLYPH_C, 0.2).next_to(top, DOWN, buff=0)
    dr = RoundedRectangle(width=0.3, height=0.55, corner_radius=0.04, stroke_color=PORT_C, stroke_width=3
                          ).set_fill(PORT_C, 0.25).next_to(top, RIGHT, buff=0.18).align_to(front, DOWN)
    drl = mono(":443", 20, PORT_C).next_to(dr, UP, buff=0.06)
    lock = padlock().next_to(dr, RIGHT, buff=0.1).align_to(dr, DOWN)
    g = VGroup(top, front, dr, drl, lock)
    g.lock, g.door = lock, dr
    return g


def clipboard() -> VGroup:
    board = RoundedRectangle(width=0.7, height=0.9, corner_radius=0.06, stroke_color=GLYPH_C, stroke_width=2.5
                             ).set_fill(GLYPH_C, 0.15)
    clip = RoundedRectangle(width=0.32, height=0.14, corner_radius=0.03, stroke_width=0).set_fill(GLYPH_C, 1
                                                                                                  ).next_to(board, UP, buff=-0.08)
    lines = VGroup(*[Line(LEFT * 0.22, RIGHT * 0.22, color=S.WHITE, stroke_width=1.5)
                     .move_to(board.get_center() + UP * dy) for dy in (0.18, 0.0, -0.18)])
    return VGroup(board, clip, lines)


def fence(n: int = 4) -> VGroup:
    pickets = VGroup(*[Polygon([0, 0, 0], [0.16, 0, 0], [0.16, 0.6, 0], [0.08, 0.72, 0], [0, 0.6, 0],
                               stroke_color=GLYPH_C, stroke_width=2).set_fill(GLYPH_C, 0.2) for _ in range(n)]
                     ).arrange(RIGHT, buff=0.1)
    rails = VGroup(*[Line(pickets.get_left() + LEFT * 0.05, pickets.get_right() + RIGHT * 0.05, color=GLYPH_C,
                          stroke_width=2.5).set_y(pickets.get_bottom()[1] + dy) for dy in (0.15, 0.45)])
    return VGroup(pickets, rails)


def dial(reading: str = "1–1") -> VGroup:
    arc = Arc(radius=0.45, start_angle=PI * 0.05, angle=PI * 0.9, color=GLYPH_C, stroke_width=4)
    needle = Line(arc.get_arc_center(), arc.get_arc_center() + UP * 0.38, color=S.WHITE, stroke_width=3)
    hub = Dot(arc.get_arc_center(), radius=0.05, color=S.WHITE)
    lab = mono(reading, 20, S.WHITE).next_to(hub, DOWN, buff=0.06)
    return VGroup(arc, needle, hub, lab)


def book() -> VGroup:
    left = Polygon([0, 0, 0], [-0.45, 0.08, 0], [-0.45, 0.68, 0], [0, 0.6, 0], stroke_color=GLYPH_C,
                   stroke_width=2.5).set_fill(GLYPH_C, 0.2)
    right = left.copy().flip(UP, about_point=ORIGIN)
    lines = VGroup(*[Line([0.08, 0.2 + 0.12 * k, 0], [0.36, 0.24 + 0.12 * k, 0], color=S.WHITE, stroke_width=1.2)
                     for k in range(3)])
    return VGroup(left, right, lines)


def sign(label: str = f"https://{SERVICE_URL}", size: float = 20) -> VGroup:
    t = mono(label, size, S.WHITE)
    plate = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.24, corner_radius=0.06, stroke_color=PORT_C,
                             stroke_width=2.5).set_fill(PORT_C, 0.25)
    t.move_to(plate)
    post = Line(plate.get_bottom(), plate.get_bottom() + DOWN * 0.35, color=PORT_C, stroke_width=4)
    g = VGroup(post, plate, t)
    g.plate = plate
    return g


def builder() -> VGroup:
    """An ORANGE builder figure in a WHITE hard-hat."""
    head = Circle(radius=0.2, stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.3)
    body = RoundedRectangle(width=0.55, height=0.7, corner_radius=0.12, stroke_color=AWS_C, stroke_width=3
                            ).set_fill(AWS_C, 0.3).next_to(head, DOWN, buff=0.06)
    h = hat(None, size=0.45).next_to(head, UP, buff=-0.08)
    lab = VGroup(sans("the builder", 20, AWS_C), mono("infrastructure role", 20, HAT_C)
                 ).arrange(DOWN, buff=0.06).next_to(body, DOWN, buff=0.1)
    g = VGroup(head, body, h, lab)
    g.hat = h
    return g


def piece(glyph, name: str, sub: str | None = None, sub_mono: bool = True) -> VGroup:
    """Glyph over an ORANGE sans name and an optional sub line."""
    rows = [glyph, sans(name, 22, AWS_C)]
    if sub:
        rows.append(mono(sub, 20, S.WHITE) if sub_mono else serif(sub, 22, S.GREY))
    g = VGroup(*rows).arrange(DOWN, buff=0.1)
    g.glyph = glyph
    return g


def dimmed(g: VGroup, k: float = 0.35) -> VGroup:
    """A copy of g with every stroke and fill scaled by k (unlike set_opacity, empty fills stay empty)."""
    t = g.copy()
    for m in t.get_family():
        if isinstance(m, VMobject):
            m.set_stroke(opacity=m.get_stroke_opacity() * k, family=False)
            m.set_fill(opacity=m.get_fill_opacity() * k, family=False)
    return t


def left_out(key: str, value: str, width: float = 6.0) -> VGroup:
    k = mono(f'"{key}"', 22, S.GREY)
    v = serif(f"→ {value}", 22, S.WHITE)
    inner = VGroup(k, v).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    if inner.width > width - 0.3:
        inner.scale_to_fit_width(width - 0.3)
    r = RoundedRectangle(width=width, height=inner.height + 0.3, corner_radius=0.1, stroke_color=S.GREY,
                         stroke_width=2)
    inner.move_to(r)
    return VGroup(DashedVMobject(r, num_dashes=40), inner)


class BirthOfAService(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P2, "building")

        # 1 ---------------------------------------------------------------- the ring: the builder builds
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            jcard = VGroup(mono("express-service.json", 20, S.WHITE),
                           sans("one create call", 20, S.GREY)).arrange(DOWN, buff=0.08)
            jbg = RoundedRectangle(width=jcard.width + 0.4, height=jcard.height + 0.3, corner_radius=0.1,
                                   stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            jbg.move_to(jcard)
            jsn = VGroup(jbg, jcard).move_to([-1.35, 0.05, 0])
            bld = builder().move_to([1.5, 0.1, 0])
            self.play(FadeIn(jsn), run_time=0.6)
            arr = Arrow(jsn.get_right(), bld.get_left() + LEFT * 0.05, buff=0.1, color=S.GREY, stroke_width=3,
                        max_tip_length_to_length_ratio=0.2)
            self.play(GrowArrow(arr), FadeIn(bld, shift=LEFT * 0.2), run_time=0.8)

            p_alb = piece(desk(), "load balancer (ALB)").move_to([-4.6, 1.75, 0])
            p_url = piece(sign(), "public HTTPS address").move_to([0.0, 1.85, 0])
            p_tg = piece(clipboard(), "target group", "task IP :8080").move_to([4.6, 1.6, 0])
            p_sg = piece(VGroup(fence(3), fence(3)).arrange(RIGHT, buff=0.25), "security groups").move_to([-4.7, -0.45, 0])
            p_sc = piece(dial("1–1"), "scaling rule", "min 1 · max 1").move_to([4.7, -0.45, 0])
            p_log = piece(book(), "log group", LOG_GROUP).move_to([0.9, -2.55, 0])
            sd = smoke_detector("RollbackAlarm", size=20)
            p_al = piece(VGroup(*sd[:3]), "smoke detector", "RollbackAlarm").move_to([-5.0, -2.55, 0])
            pieces = [p_alb, p_url, p_tg, p_sg, p_sc, p_log, p_al]

            def build(p, rt=0.8):
                tgt = p.copy()
                p.scale(0.15).move_to(bld.get_center())
                tk = token(AWS_C, 0.08).move_to(bld.get_center())
                self.play(Transform(p, tgt), bld.hat.animate.shift(UP * 0.08), run_time=rt)
                self.play(bld.hat.animate.shift(DOWN * 0.08), Flash(tgt.glyph, color=AWS_C, line_length=0.15,
                                                                   num_lines=8, flash_radius=0.5), run_time=0.35)
                self.remove(tk)

            vo.wait_until("A load balancer")
            self.add(p_alb)
            build(p_alb)
            vo.wait_until("with a public HTTPS address")
            self.add(p_url)
            build(p_url)
            vo.wait_until("A target group")
            self.add(p_tg)
            build(p_tg)
            vo.wait_until("Security groups")
            self.add(p_sg)
            build(p_sg)
            vo.wait_until("A scaling rule")
            self.add(p_sc)
            build(p_sc, 0.6)
            self.play(Rotate(p_sc.glyph[1], angle=-0.4, about_point=p_sc.glyph[2].get_center()), run_time=0.3)
            self.play(Rotate(p_sc.glyph[1], angle=0.4, about_point=p_sc.glyph[2].get_center()), run_time=0.3)
            vo.wait_until("A log group")
            self.add(p_log)
            build(p_log)
            vo.wait_until("And a rollback alarm")
            self.add(p_al)
            build(p_al)
            vo.wait_until("Each one was built")
            hats = VGroup(*[hat(None, size=0.32).next_to(p.glyph, UR, buff=0.02) for p in pieces])
            self.play(LaggedStart(*[TransformFromCopy(bld.hat, h) for h in hats], lag_ratio=0.12), run_time=1.6)
            tags = VGroup(evidence_tag("notes"), chip("built by the infrastructure hat", HAT_C, size=20,
                                                      mono_font=False, fill=0.08)).arrange(RIGHT, buff=0.2)
            tags.next_to(bld, DOWN, buff=0.15).set_x(0.2)
            # keep clear of the log group below
            tags.set_y(-1.36)
            self.play(FadeIn(tags), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- left out on purpose; look, don't touch
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(tags, arr, bld, jsn)), run_time=0.6)
            lo_head = sans("LEFT OUT ON PURPOSE", 20, S.GREY)
            lo1 = left_out("cluster", "the one called default")
            lo2 = left_out("networkConfiguration", "the ready-made private network (E9)")
            lo = VGroup(lo_head, lo1, lo2).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([0.0, -0.35, 0])
            vo.wait_until("No cluster")
            self.play(FadeIn(lo_head), Create(lo1[0]), FadeIn(lo1[1]), run_time=0.8)
            vo.wait_until("No network")
            self.play(Create(lo2[0]), FadeIn(lo2[1]), run_time=0.8)
            vo.wait_until("And a detail from episode five")
            self.play(FadeOut(lo), run_time=0.5)
            eye = VGroup(Ellipse(width=0.7, height=0.36, color=S.WHITE, stroke_width=2.5),
                         Dot(radius=0.09, color=S.WHITE))
            call = VGroup(eye, VGroup(serif("you can look at these;", 26),
                                      serif("only Express may change them", 26, AWS_C)).arrange(DOWN, buff=0.06,
                                                                                               aligned_edge=LEFT)
                          ).arrange(RIGHT, buff=0.25)
            cbg = RoundedRectangle(width=call.width + 0.4, height=call.height + 0.3, corner_radius=0.12,
                                   stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 0.95)
            cbg.move_to(call)
            callout = VGroup(cbg, call).move_to([0.2, -0.3, 0])
            ring_alb = SurroundingRectangle(p_alb, color=S.WHITE, buff=0.1)
            ring_sg = SurroundingRectangle(p_sg, color=S.WHITE, buff=0.1)
            l1 = Line(cbg.get_corner(UL), ring_alb.get_bottom(), color=S.WHITE, stroke_width=2)
            l2 = Line(cbg.get_left(), ring_sg.get_right(), color=S.WHITE, stroke_width=2)
            others = VGroup(p_url, p_tg, p_sc, p_log, p_al, *[hats[i] for i in (1, 2, 4, 5, 6)])
            self.play(FadeIn(callout), Create(ring_alb), Create(ring_sg), Create(l1), Create(l2),
                      Transform(others, dimmed(others, 0.3)), run_time=1.0)
            self.play(Wiggle(hats[0]), Wiggle(hats[3]), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        ring_all = VGroup(*pieces, hats, callout, ring_alb, ring_sg, l1, l2)

        # 3 ---------------------------------------------------------------- why a receptionist for one copy
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(ring_all), run_time=0.6)
            st = sign().move_to([-4.6, 1.3, 0])
            dk = piece(desk(1.7), "receptionist (ALB)").move_to([-0.9, 0.9, 0])
            task = svc("retrieve", None, width=2.4, height=1.0).move_to([4.3, 1.0, 0])
            hd = RoundedRectangle(width=0.3, height=0.5, corner_radius=0.04, stroke_color=PORT_C, stroke_width=3
                                  ).set_fill(PORT_C, 0.25).next_to(task, LEFT, buff=0.0).shift(DOWN * 0.15)
            ip = chip("10.x.x.7", PORT_C, size=20).next_to(task, DOWN, buff=0.15)
            ipl = evidence_tag("illustrative").next_to(ip, DOWN, buff=0.1)
            vis = VGroup(Circle(radius=0.13, color=QUESTION_C, stroke_width=3).set_fill(QUESTION_C, 0.4),
                         sans("visitor", 20, QUESTION_C))
            vis[1].next_to(vis[0], LEFT, buff=0.1)
            vis.next_to(st, DOWN, buff=0.9).shift(LEFT * 0.4)
            self.play(FadeIn(st), FadeIn(dk), FadeIn(task), FadeIn(hd), FadeIn(ip), FadeIn(ipl), run_time=0.8)
            self.play(FadeIn(vis), run_time=0.3)
            path1 = VMobject().set_points_as_corners([vis[0].get_center(), st.plate.get_bottom() + DOWN * 0.6,
                                                     dk.glyph.door.get_left() + LEFT * 0.2,
                                                     hd.get_left() + LEFT * 0.05])
            v = vis[0].copy()
            self.play(MoveAlongPath(v, path1), run_time=1.4, rate_func=linear)
            self.play(FadeOut(v), run_time=0.2)
            vo.wait_until("Because the copy's own address")
            # the task restarts: a new box, a new IP, the sign stays put
            for new in ("10.x.x.42",):
                ghost = task.copy()
                self.play(FadeOut(task, scale=0.8), FadeOut(hd), ip.animate.set_opacity(0.2), run_time=0.6)
                ip2 = chip(new, PORT_C, size=20).move_to(ip)
                self.play(FadeIn(ghost, scale=1.2), FadeIn(hd), Transform(ip, ip2), run_time=0.8)
                task = ghost
                self.play(Indicate(ip, color=PORT_C, scale_factor=1.2), run_time=0.6)
            vo.wait_until("The receptionist is the address that stays")
            stays = serif("stays put", 24, PORT_C).next_to(st, UP, buff=0.15)
            self.play(Indicate(st, color=PORT_C, scale_factor=1.08), FadeIn(stays), run_time=0.9)
            vo.wait_until("And it only sends visitors")
            # the stethoscope: desk taps /health on the door first
            steth = DashedLine(dk.glyph.door.get_right() + RIGHT * 0.35, hd.get_left(), color=OK_C, dash_length=0.12,
                               stroke_width=3).shift(DOWN * 0.45)
            hl = mono("/health", 20, OK_C).next_to(steth, DOWN, buff=0.1)
            self.play(Create(steth), FadeIn(hl), run_time=0.6)
            ping = token(OK_C, 0.08).move_to(steth.get_start())
            self.play(ping.animate.move_to(steth.get_end()), run_time=0.6, rate_func=linear)
            ok = mark_ok(0.35).next_to(steth, UP, buff=0.1)
            self.play(FadeOut(ping), FadeIn(ok, scale=1.4), run_time=0.4)
            v = vis[0].copy()
            self.play(MoveAlongPath(v, path1), run_time=1.2, rate_func=linear)
            self.play(FadeOut(v), run_time=0.2)
            inf = inferred("general ALB behaviour; our task IP is not recorded").move_to([0, -2.6, 0])
            if inf.width > 12.4:
                inf.scale_to_fit_width(12.4)
            self.play(FadeIn(inf), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage3 = VGroup(st, dk, task, hd, ip, ipl, vis, stays, steth, hl, ok, inf)

        # 4 ---------------------------------------------------------------- the birth timeline
        T_END = 334.0                               # 23:10:15
        X0, X1, Y = -5.9, 6.0, 0.35

        def tx(sec: float) -> float:
            return X0 + (X1 - X0) * sec / T_END

        secs = [0.0, 222.0, 261.0, 302.0]
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(stage3), Transform(trk, tracker(TRACK_P2, "task")), run_time=0.7)
            base = Line([X0, Y, 0], [X1, Y, 0], color=S.GREY, stroke_width=3)
            ends = VGroup(mono("23:04:41", 20, S.GREY).next_to(base.get_start(), DOWN, buff=0.15).align_to(base, LEFT),
                          )
            hdr = VGroup(sans("THE BIRTH · 2026-11-11 UTC", 20, S.GREY), evidence_tag("notes")
                         ).arrange(RIGHT, buff=0.25).to_edge(LEFT, buff=0.65).set_y(2.45)
            secv = ValueTracker(0)
            counter = always_redraw(lambda: mono(f"{int(round(secv.get_value()))} s", 44, S.WHITE)
                                    .move_to([1.2, 2.45, 0]))
            self.play(Create(base), FadeIn(ends), FadeIn(hdr), FadeIn(counter), run_time=0.9)
            cursor = Triangle(color=S.WHITE).set_fill(S.WHITE, 1).scale(0.1).rotate(PI).move_to([X0, Y + 0.22, 0])
            self.add(cursor)

            seg_cols = [AWS_C, S.BLUE, PORT_C]
            segs = [Line([tx(a), Y, 0], [tx(b), Y, 0], color=c, stroke_width=10)
                    for (a, b), c in zip(zip(secs, secs[1:]), seg_cols)]
            above = [(0, 0.7), (1, 0.7), (2, 1.12), (3, 0.7)]
            labels = ["created", "task started", "registered", "steady"]
            tick_m = []
            for i, (k, dy) in enumerate(above):
                x = tx(secs[k])
                tk = Line([x, Y - 0.15, 0], [x, Y + 0.15, 0], color=S.WHITE, stroke_width=3)
                lab = serif(labels[i], 22, S.WHITE).move_to([x, Y + dy, 0])
                if i == 0:
                    lab.align_to(base, LEFT)
                lead = Line([x, Y + 0.18, 0], [x, lab.get_bottom()[1] - 0.03, 0], color=S.GREY, stroke_width=1.5)
                tm = mono(BIRTH[i][0], 20, S.GREY).move_to([x, Y - 0.5 - (0.4 if i == 2 else 0), 0])
                if i == 0:
                    tm = VGroup()
                tick_m.append(VGroup(tk, lead, lab, tm))

            legend_rows = [("3 min 42 s", "building the ALB and URL · finding a microVM · pulling 547 MB"),
                           ("39 s", "unpacking to ≈ 2 GB, starting, model load, first /health"),
                           ("41 s", "the receptionist adds the worker")]
            legend = VGroup()
            for (d, txt), c in zip(legend_rows, seg_cols):
                sw = Rectangle(width=0.4, height=0.14, stroke_width=0).set_fill(c, 1)
                row = VGroup(sw, mono(d, 20, c), serif(txt, 22, S.WHITE)).arrange(RIGHT, buff=0.2)
                legend.add(row)
            legend.arrange(DOWN, buff=0.14, aligned_edge=LEFT).to_edge(LEFT, buff=0.65).set_y(-1.55)
            for row in legend:
                row[1].set_x(row[0].get_right()[0] + 0.2 + row[1].width / 2)
            dur_w = max(r[1].width for r in legend)
            for row in legend:
                row[2].next_to(row[0], RIGHT, buff=0.2 + dur_w + 0.25)
            inf_leg = inferred("segment labels").next_to(legend, DOWN, buff=0.15).align_to(legend, LEFT)

            vo.wait_until("The service was created")
            self.play(FadeIn(tick_m[0]), Flash(base.get_start(), color=S.WHITE), run_time=0.6)
            vo.wait_until("Three minutes and forty-two seconds later")
            self.play(Create(segs[0]), cursor.animate.set_x(tx(secs[1])),
                      secv.animate.set_value(222), run_time=2.2, rate_func=linear)
            self.play(FadeIn(tick_m[1]), Transform(trk, tracker(TRACK_P2, "task")), run_time=0.5)
            vo.wait_until("time to build the load balancer")
            self.play(FadeIn(legend[0], shift=UP * 0.1), run_time=0.6)
            vo.wait_until("547 megabytes")
            self.play(Indicate(legend[0][2], color=AWS_C, scale_factor=1.04), run_time=0.8)
            vo.wait_until("Thirty-nine seconds later")
            self.play(Create(segs[1]), cursor.animate.set_x(tx(secs[2])), secv.animate.set_value(261),
                      FadeIn(legend[1], shift=UP * 0.1), run_time=1.2, rate_func=linear)
            self.play(FadeIn(tick_m[2]), run_time=0.5)
            vo.wait_until("Forty-one seconds after that")
            self.play(Create(segs[2]), cursor.animate.set_x(tx(secs[3])), secv.animate.set_value(BIRTH_SECONDS),
                      FadeIn(legend[2], shift=UP * 0.1), run_time=1.2, rate_func=linear)
            self.play(FadeIn(tick_m[3]), Transform(trk, tracker(TRACK_P2, "steady")), FadeIn(inf_leg), run_time=0.6)
            vo.wait_until("About five minutes in all")
            meas = evidence_tag("measured").move_to([3.3, 2.45, 0])
            self.play(Indicate(counter, color=OK_C, scale_factor=1.2), FadeIn(meas), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- 30 s of HTML 503, then 200
        with self.voiceover(SAY[4]) as vo:
            red = Line([tx(302), Y, 0], [tx(332), Y, 0], color=ERR_C, stroke_width=10)
            e503 = VGroup(chip("HTML 503 from the receptionist", ERR_C, size=20, mono_font=False, fill=0.15),
                          chip("see E9", S.GREY, size=20)).arrange(RIGHT, buff=0.12)
            e503.move_to([0, 1.92, 0]).align_to(base, RIGHT).shift(RIGHT * 0.35)
            self.play(Create(red), cursor.animate.set_x(tx(332)), FadeIn(e503, shift=DOWN * 0.1),
                      run_time=1.2, rate_func=linear)
            for _ in range(2):
                self.play(red.animate.set_stroke(opacity=0.3), run_time=0.3)
                self.play(red.animate.set_stroke(opacity=1), run_time=0.3)
            vo.wait_until("Then health came back 200")
            good = text_ok = VGroup(chip("/health 200", OK_C, size=20, fill=0.15),
                                    mono('"loaded": true, "threads": 2', 20, OK_C)).arrange(RIGHT, buff=0.2)
            text_ok.move_to(e503).align_to(e503, RIGHT)
            self.play(FadeOut(e503, shift=UP * 0.1), FadeIn(good, shift=UP * 0.1), cursor.animate.set_x(X1),
                      run_time=0.8)
            cl = born_on("23:19 UTC", "Claude", "02acec1 · record the first deployment").move_to([2.6, -3.15, 0])
            if cl.get_right()[0] > 6.5:
                cl.shift(LEFT * (cl.get_right()[0] - 6.5))
            self.play(FadeIn(cl), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
