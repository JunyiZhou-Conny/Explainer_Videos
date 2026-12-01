"""S03 · The sealed envelope (TLS, beats 1-4).

1. Tracker lights "door 443". Laptop (left), the load balancer's door 443 (right); a PINK phone line opens with two
   ticks: "connect".
2. A PINK cloud of strangers (café Wi-Fi · internet provider · routers); the YELLOW letter (the HTTP request);
   title "HTTPS = HTTP inside TLS"; four step markers.
3. Beat 1 (tracker "seal"): hello postcard with the name on the outside + cipher options.
4. Beat 2: the WHITE certificate card, held against the shelf of trusted stamps -> GREEN tick; INFERRED
   "AWS-managed certificate" + settle command; chip "express-service.json: no certificate field anywhere".
5. Beat 3: two paint pots; public colour + private colour; half-mixes cross; both end with the same colour that
   never crossed ("key exchange").
6. Beat 4: the letter goes into the envelope, the padlock closes; inside blurs; strangers see only the outside.
7. Connection: close (measured in E1) -> the four beats again for every lookup; MEASURED inset: tls 0.000000 at
   home.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, ERR_C, GUESS_C, NARRATION, PORT_C, QUESTION_C, SERVICE_URL, STOPS, aws_box, chip,
                    cloud, door, envelope, evidence_tag, inferred, mark_ok, mono, padlock, sans, serif, terminal,
                    text_panel)

SAY = NARRATION["S03"]

LETTER_LINES = ["POST /retrieve HTTP/1.1",
                f"Host: {SERVICE_URL}",
                "Content-Type: application/json",
                "X-Api-Key: ••••",
                "Connection: close",
                '{"query": "…income limit for MLTSS…"}']


# ------------------------------------------------------------------ scene-only helpers
def dot_tracker(active: int | None = None, label: str | None = None) -> VGroup:
    """The twelve-stop journey (STOPS) as a row of dots at the top edge, readable at 20 pt: the active stop is
    a big PINK dot and its name sits at the right end. .stops (dots), .label"""
    xs = [-4.6 + i * 0.78 for i in range(len(STOPS))]
    line = Line([xs[0], 3.3, 0], [xs[-1], 3.3, 0], color=S.GREY_DARK, stroke_width=2)
    dots = []
    for i, x in enumerate(xs):
        on = i == active
        passed = active is not None and i < active
        d = Dot([x, 3.3, 0], radius=0.13 if on else 0.08,
                color=PORT_C if on else (S.GREY if passed else S.GREY_DARK))
        dots.append(d)
    text = label if label is not None else (f"{active + 1}/12 · {STOPS[active]}" if active is not None else "")
    lab = sans(text, 20, PORT_C if active is not None else S.GREY)
    lab.next_to(dots[-1], RIGHT, buff=0.25)
    if lab.get_right()[0] > 6.5:
        lab.next_to(line, DOWN, buff=0.18)
    g = VGroup(line, *dots, lab)
    g.stops, g.label = dots, lab
    return g


def yellow_letter(size: float = 20) -> VGroup:
    p = text_panel(LETTER_LINES, size=size, colors={0: QUESTION_C})
    frame = RoundedRectangle(width=p.width + 0.1, height=p.height + 0.1, corner_radius=0.08,
                             stroke_color=QUESTION_C, stroke_width=2.5).move_to(p)
    g = VGroup(p, frame)
    g.rows = p.rows
    return g


def pot(color: str, w: float = 0.8, h: float = 0.7) -> VGroup:
    body = Polygon([-w / 2, h / 2, 0], [w / 2, h / 2, 0], [w * 0.38, -h / 2, 0], [-w * 0.38, -h / 2, 0],
                   stroke_color=S.WHITE, stroke_width=2.5).set_fill(color, 0.9)
    rim = Line([-w / 2 - 0.06, h / 2, 0], [w / 2 + 0.06, h / 2, 0], color=S.WHITE, stroke_width=4)
    g = VGroup(body, rim)
    g.body = body
    return g


def drop(color: str, r: float = 0.13) -> Dot:
    return Dot(radius=r, color=color).set_z_index(4)


def cert_card() -> VGroup:
    head = sans("CERTIFICATE", 20, S.WHITE)
    l1 = mono("issued to: *.ecs.us-east-1.on.aws", 20, S.WHITE)
    l2 = serif("stamped by: an authority", 22, S.GREY)
    inner = VGroup(head, l1, l2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    seal = VGroup(Circle(radius=0.22, stroke_color=S.GOLD, stroke_width=3).set_fill(S.GOLD, 0.3),
                  Star(n=5, outer_radius=0.12, color=S.GOLD).set_fill(S.GOLD, 1))
    seal.next_to(inner, RIGHT, buff=0.25).align_to(inner, DOWN)
    body = VGroup(inner, seal)
    bg = RoundedRectangle(width=body.width + 0.4, height=body.height + 0.3, corner_radius=0.08,
                          stroke_color=S.WHITE, stroke_width=2.5).set_fill(S.GREY_DARKER, 1).move_to(body)
    g = VGroup(bg, body)
    g.seal = seal
    return g


def postcard() -> VGroup:
    to = mono("to: <name>.ecs.us-east-1.on.aws", 20, PORT_C)
    ciph = sans("hello · cipher options: …", 20, S.GREY)
    inner = VGroup(sans("POSTCARD", 20, S.WHITE), to, ciph).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.06,
                          stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to(inner)
    g = VGroup(bg, inner)
    g.to = to
    return g


def mini_icons() -> VGroup:
    """The four beats in miniature: postcard, card with a seal, a pot, a padlock."""
    pc = RoundedRectangle(width=0.55, height=0.36, corner_radius=0.04, stroke_color=S.WHITE, stroke_width=2)
    cc = VGroup(RoundedRectangle(width=0.55, height=0.36, corner_radius=0.04, stroke_color=S.WHITE,
                                 stroke_width=2),
                Dot(radius=0.07, color=S.GOLD).shift(RIGHT * 0.15 + DOWN * 0.06))
    pt = pot("#9C7A4E", 0.45, 0.38)
    lk = padlock(0.36)
    return VGroup(pc, cc, pt, lk).arrange(RIGHT, buff=0.35)


def flat_cloud(label: str, width: float, height: float) -> VGroup:
    c = cloud(label, width=width, color=PORT_C)
    c.shape.stretch_to_fit_height(height)
    c.label.move_to(c.shape)
    if c.label.width > width - 0.6:
        c.shape.stretch_to_fit_width(c.label.width + 0.8)
    return c


class SealedEnvelope(VoiceScene):
    def construct(self):
        trk = dot_tracker(3)
        Y = -0.6
        lap = RoundedRectangle(width=2.0, height=2.2, corner_radius=0.16, stroke_color=S.GREY,
                               stroke_width=2.5).move_to([-5.45, Y, 0])
        lap_t = sans("LAPTOP", 20, S.GREY).next_to(lap, UP, buff=0.08).align_to(lap, LEFT)
        web = mono("web", 24, S.WHITE).move_to(lap)
        lb = aws_box("load", "balancer", width=1.9, name_size=22, sub_size=22).move_to([5.6, Y, 0])
        d443 = door("443", height=0.9, size=22)
        d443.frame.next_to(lb.frame, LEFT, buff=0.05)
        d443[1].next_to(d443.frame, DOWN, buff=0.06)
        ends = VGroup(lap, lap_t, web, lb, d443)

        # 1 ---------------------------------------------------------------- dial door 443
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), FadeIn(ends), run_time=0.8)
            vo.wait_until("the laptop dials")
            a, b = lap.get_right() + RIGHT * 0.05, d443.frame.get_left() + LEFT * 0.05
            wire = Line(a, b, color=PORT_C, stroke_width=4)
            self.play(Create(wire), run_time=1.0)
            vo.wait_until("the standard door")
            self.play(Indicate(d443, color=PORT_C, scale_factor=1.15), run_time=0.7)
            vo.wait_until("That dial")
            tick = Dot(a, radius=0.08, color=S.WHITE)
            self.play(FadeIn(tick), run_time=0.15)
            self.play(tick.animate.move_to(b), run_time=0.6)
            self.play(tick.animate.move_to(a), run_time=0.6)
            self.play(FadeOut(tick), run_time=0.15)
            conn = sans("connect", 22, PORT_C).next_to(wire, UP, buff=0.12)
            self.play(FadeIn(conn, shift=UP * 0.1), run_time=0.4)
            vo.wait_until("before any letter")
            nolet = serif("then letters can travel", 24, S.GREY).next_to(wire, DOWN, buff=0.2)
            self.play(FadeIn(nolet), run_time=0.5)
        self.play(FadeOut(nolet), FadeOut(conn), run_time=0.3)

        # 2 ---------------------------------------------------------------- strangers, the letter, HTTPS = HTTP in TLS
        with self.voiceover(SAY[1]) as vo:
            strangers = flat_cloud("café Wi-Fi · internet provider · routers", 6.4, 1.3).move_to([-0.3, -2.6, 0])
            eyes = VGroup(*[Line([x, -1.95, 0], [x, Y - 0.05, 0], color=PORT_C, stroke_width=1.5, stroke_opacity=0.6)
                            for x in (-2.2, -0.3, 1.6)])
            self.play(FadeIn(strangers), run_time=0.8)
            self.play(Create(eyes), run_time=0.5)
            vo.wait_until("So it travels")
            let = yellow_letter(20).move_to([-0.3, 1.55, 0])
            let_t = sans("the letter (the HTTP request)", 20, QUESTION_C).next_to(let, LEFT, buff=0.2) \
                .align_to(let, UP)
            if let_t.get_left()[0] < -6.5:
                let_t.next_to(let, UP, buff=0.08).align_to(let, LEFT)
            self.play(FadeIn(let, shift=DOWN * 0.2), run_time=0.7)
            vo.wait_until("HTTPS is just")
            small = RoundedRectangle(width=0.7, height=0.5, corner_radius=0.05, stroke_color=QUESTION_C,
                                     stroke_width=2.5).set_fill(QUESTION_C, 0.2).move_to([-5.45, 1.05, 0])
            self.play(ReplacementTransform(let, small), run_time=0.8)
            title = VGroup(mono("HTTPS", 32, PORT_C), serif("= HTTP inside TLS", 32)).arrange(RIGHT, buff=0.2) \
                .move_to([-0.3, 2.35, 0])
            self.play(FadeIn(title, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("Sealing it takes")
            steps = VGroup(*[VGroup(Circle(radius=0.22, stroke_color=S.GREY, stroke_width=2),
                                    mono(str(i + 1), 22, S.GREY)) for i in range(4)]).arrange(RIGHT, buff=0.22)
            steps.move_to([4.6, 2.35, 0])
            self.play(LaggedStart(*[FadeIn(s, scale=1.3) for s in steps], lag_ratio=0.2), run_time=0.8)
            self.play(FadeOut(strangers), FadeOut(eyes), run_time=vo.remaining(0.4))

        def light(i):
            c, n = steps[i]
            return AnimationGroup(c.animate.set_stroke(PORT_C, 3).set_fill(PORT_C, 0.3), n.animate.set_color(S.WHITE))

        # 3 ---------------------------------------------------------------- beat 1: hello, the name outside
        with self.voiceover(SAY[2]) as vo:
            trk2 = dot_tracker(4)
            self.play(Transform(trk, trk2), light(0), run_time=0.5)
            pc = postcard().move_to([-2.0, 0.75, 0])
            self.play(FadeIn(pc, shift=RIGHT * 0.3), run_time=0.5)
            self.play(pc.animate.move_to([1.2, 0.75, 0]), run_time=1.2)
            vo.wait_until("writes the name")
            outside = sans("the name, on the outside", 22, QUESTION_C).next_to(pc, DOWN, buff=0.12) \
                .align_to(pc, LEFT)
            self.play(Indicate(pc.to, color=QUESTION_C, scale_factor=1.06), FadeIn(outside), run_time=0.8)
        self.play(FadeOut(pc), FadeOut(outside), run_time=0.4)

        # 4 ---------------------------------------------------------------- beat 2: the certificate
        with self.voiceover(SAY[3]) as vo:
            self.play(light(1), run_time=0.3)
            cc = cert_card().move_to([2.6, 0.75, 0])
            self.play(FadeIn(cc, shift=LEFT * 0.3), run_time=0.5)
            self.play(cc.animate.move_to([-0.9, 0.75, 0]), run_time=1.2)
            vo.wait_until("stamped by an authority")
            shelf = Line([-6.3, 1.55, 0], [-4.6, 1.55, 0], color=S.GREY, stroke_width=4)
            stamps = VGroup(*[Circle(radius=0.17, stroke_color=c, stroke_width=3).set_fill(c, 0.3)
                              for c in (S.GREY, S.GOLD, S.GREY)]).arrange(RIGHT, buff=0.15) \
                .next_to(shelf, UP, buff=0.03)
            shelf_t = VGroup(sans("trusted stamps,", 20, S.GREY), sans("already on the laptop", 20, S.GREY)) \
                .arrange(DOWN, buff=0.05, aligned_edge=LEFT).next_to(stamps, UP, buff=0.1).align_to(shelf, LEFT)
            self.play(FadeOut(small), FadeIn(shelf), FadeIn(stamps), FadeIn(shelf_t), run_time=0.6)
            probe = cc.seal.copy()
            self.play(probe.animate.move_to(stamps[1].get_center() + DOWN * 0.55), run_time=0.8)
            ok = mark_ok(0.4).next_to(probe, RIGHT, buff=0.1)
            self.play(stamps[1].animate.set_stroke(S.GREEN, 4), FadeIn(ok, scale=1.5), run_time=0.5)

            vo.wait_until("Our runbook")
            inf = inferred("AWS-managed certificate").move_to([-3.7, -2.25, 0])
            nofield = chip("express-service.json · no certificate field anywhere", S.GREY, size=20,
                           mono_font=False, fill=0.06).move_to([2.9, -2.25, 0])
            settle = mono("settle at M5:  curl -sv … | grep -E 'subject:|issuer:'", 20, GUESS_C) \
                .move_to([0, -2.95, 0])
            self.play(FadeIn(nofield), run_time=0.5)
            self.play(FadeIn(inf), FadeIn(settle), run_time=0.6)
        self.play(*[FadeOut(m) for m in (cc, shelf, stamps, shelf_t, probe, ok, inf, nofield, settle)], run_time=0.4)

        # 5 ---------------------------------------------------------------- beat 3: paint pots
        with self.voiceover(SAY[4]) as vo:
            self.play(light(2), run_time=0.3)
            PUB, SL, SR = S.YELLOW, "#58C4DD", "#FC6255"
            mix_l = average_color(PUB, SL)
            mix_r = average_color(PUB, SR)
            final = average_color(PUB, SL, SR)
            yl, yr = 1.15, 1.15
            L1 = pot(PUB).move_to([-3.2, yl, 0])
            R1 = pot(PUB).move_to([2.4, yr, 0])
            pub = sans("same public start", 20, S.GREY).move_to([-0.4, 0.3, 0])
            self.play(FadeIn(L1), FadeIn(R1), FadeIn(pub), run_time=0.5)
            dl, dr = drop(SL).move_to([-3.2, 0.1, 0]), drop(SR).move_to([2.4, 0.1, 0])
            priv_l = sans("private", 20, SL).next_to(dl, DOWN, buff=0.08)
            priv_r = sans("private", 20, SR).next_to(dr, DOWN, buff=0.08)
            self.play(FadeIn(dl), FadeIn(dr), FadeIn(priv_l), FadeIn(priv_r), run_time=0.4)
            self.play(dl.animate.move_to(L1), dr.animate.move_to(R1), run_time=0.5)
            self.play(FadeOut(dl), FadeOut(dr), L1.body.animate.set_fill(mix_l), R1.body.animate.set_fill(mix_r),
                      run_time=0.4)
            vo.wait_until("without ever sending")
            bl, br = drop(mix_l, 0.16).move_to(L1), drop(mix_r, 0.16).move_to(R1)
            path_lr = ArcBetweenPoints(L1.get_center(), [1.2, yr, 0], angle=-PI / 3)
            path_rl = ArcBetweenPoints(R1.get_center(), [-2.0, yl, 0], angle=-PI / 3)
            half = sans("half-mixes cross over", 20, S.WHITE).move_to([-0.4, 0.3, 0])
            self.play(FadeOut(pub), FadeIn(half), run_time=0.3)
            self.play(MoveAlongPath(bl, path_lr), MoveAlongPath(br, path_rl), run_time=1.2)
            L2 = pot(mix_r).move_to([-2.0, yl, 0])
            R2 = pot(mix_l).move_to([1.2, yr, 0])
            self.play(FadeOut(bl), FadeOut(br), FadeIn(L2), FadeIn(R2), run_time=0.4)
            dl2, dr2 = drop(SL).move_to([-3.2, 0.1, 0]), drop(SR).move_to([2.4, 0.1, 0])
            self.add(dl2, dr2)
            self.play(dl2.animate.move_to(L2), dr2.animate.move_to(R2), run_time=0.6)
            self.play(FadeOut(dl2), FadeOut(dr2), L2.body.animate.set_fill(final), R2.body.animate.set_fill(final),
                      run_time=0.5)
            vo.wait_until("like two painters")
            same = VGroup(SurroundingRectangle(L2, color=S.GREEN, buff=0.1),
                          SurroundingRectangle(R2, color=S.GREEN, buff=0.1))
            never = sans("same colour on both sides · it never crossed", 22, S.GREEN).move_to([-0.4, 0.3, 0])
            kx = chip("key exchange", S.WHITE, size=20, mono_font=False, fill=0.08).move_to([-0.4, 1.15, 0])
            self.play(Create(same), FadeIn(never), FadeOut(half), FadeIn(kx), run_time=0.8)
        self.play(*[FadeOut(m) for m in (L1, R1, L2, R2, same, never, kx, priv_l, priv_r)], run_time=0.4)

        # 6 ---------------------------------------------------------------- beat 4: sealed
        with self.voiceover(SAY[5]) as vo:
            self.play(light(3), run_time=0.3)
            let = yellow_letter(20).move_to([0.5, 0.75, 0])
            self.play(FadeIn(let, shift=DOWN * 0.15), run_time=0.5)
            env = envelope(width=2.6, height=1.5).move_to([-4.4, 1.5, 0])
            self.play(FadeIn(env), let.animate.move_to([0.5, 0.75, 0]), run_time=0.6)
            ghost = RoundedRectangle(width=2.2, height=1.1, corner_radius=0.05, stroke_width=0) \
                .set_fill(QUESTION_C, 0.25).move_to(env.body)
            self.play(ReplacementTransform(let, ghost), run_time=0.8)
            lock = padlock(0.55).move_to(env.body.get_center() + DOWN * 0.15)
            lock.shackle.shift(UP * 0.3)
            self.play(FadeIn(lock), run_time=0.3)
            self.play(lock.shackle.animate.shift(DOWN * 0.3), run_time=0.4)
            sealed = VGroup(env, ghost, lock)

            vo.wait_until("From now on")
            hidden = VGroup(*[mono(t, 22, S.WHITE) for t in ("/retrieve", "headers", "x-api-key: ••••",
                                                              "the question")]).arrange(DOWN, buff=0.18,
                                                                                         aligned_edge=LEFT)
            hidden.move_to([2.4, 0.9, 0])
            hid_t = sans("now hidden", 22, S.GREY).next_to(hidden, UP, buff=0.15).align_to(hidden, LEFT)
            self.play(FadeIn(hidden), FadeIn(hid_t), run_time=0.5)
            bars = VGroup(*[Rectangle(width=h.width + 0.1, height=h.height + 0.1, stroke_width=0)
                            .set_fill(S.GREY_DARK, 0.85).move_to(h) for h in hidden])
            self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.25), run_time=1.0)

            vo.wait_until("Strangers can see")
            strangers = flat_cloud("strangers", 3.6, 1.2).move_to([-1.4, -2.6, 0])
            self.play(FadeIn(strangers), FadeOut(hidden), FadeOut(bars), FadeOut(hid_t), run_time=0.5)
            self.play(sealed.animate.scale(0.6).move_to([-1.6, Y + 0.05, 0]), run_time=0.7)
            outside = mono(f"to: {SERVICE_URL} · about 200 bytes", 22, PORT_C).move_to([0.6, 0.45, 0])
            self.play(sealed.animate.move_to([0.6, Y + 0.05, 0]), FadeIn(outside), run_time=1.0)
            sees = VGroup(sans("sees: the address, roughly the size", 20, S.WHITE),
                          sans("not: what it says", 20, ERR_C)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            sees.next_to(strangers, RIGHT, buff=0.3)
            self.play(FadeIn(sees), run_time=0.5)
            self.play(sealed.animate.move_to([3.0, Y + 0.05, 0]), run_time=vo.remaining(0.6))
        self.play(*[FadeOut(m) for m in (sealed, outside, strangers, sees, title, steps, wire, ends)], run_time=0.5)

        # 7 ---------------------------------------------------------------- every lookup; none at home
        with self.voiceover(SAY[6]) as vo:
            cc_row = VGroup(mono("Connection: close", 24, QUESTION_C),
                            chip("measured in E1", S.GREY, size=20, mono_font=False, fill=0.06)) \
                .arrange(RIGHT, buff=0.3).move_to([0, 2.45, 0])
            self.play(FadeIn(cc_row), run_time=0.5)
            rows = VGroup()
            for k in range(2):
                lab = sans(f"lookup {k + 1}", 22, S.GREY)
                icons = mini_icons()
                hang = sans("hang up", 20, ERR_C)
                r = VGroup(lab, icons, hang).arrange(RIGHT, buff=0.4)
                rows.add(r)
            rows.arrange(DOWN, buff=0.35).move_to([0, 1.0, 0])
            for r in rows:
                self.play(FadeIn(r[0]), run_time=0.2)
                self.play(LaggedStart(*[FadeIn(ic, scale=1.4) for ic in r[1]], lag_ratio=0.3), run_time=0.9)
                self.play(FadeIn(r[2], shift=RIGHT * 0.1), run_time=0.3)

            vo.wait_until("At home")
            term = terminal(["$ curl -so /dev/null -w '… tls %{time_appconnect} …' \\",
                             "      http://127.0.0.1:8081/health",
                             "… tls 0.000000 …"], title="re-enacted locally, 2026-11-30", size=20)
            term[2].become(sans("re-enacted locally, 2026-11-30", 20, S.GREY).move_to(term.bar))
            term.move_to([-1.4, -1.65, 0])
            self.play(FadeIn(term, shift=UP * 0.2), run_time=0.6)
            hl = SurroundingRectangle(term.rows[2], color=S.GREEN, buff=0.08)
            meas = evidence_tag("measured").next_to(term, RIGHT, buff=0.3).align_to(term, UP)
            home = serif("no envelope\nat home", 26, S.GREEN).next_to(meas, DOWN, buff=0.25).align_to(meas, LEFT)
            self.play(Create(hl), FadeIn(meas), FadeIn(home), run_time=vo.remaining(0.6))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)
        self.wait(0.3)
