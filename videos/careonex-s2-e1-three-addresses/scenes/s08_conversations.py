"""S08 · Three ways to talk (V-R ThreeConversations).

1. Frontend: the browser's GET / ; web answers index.html then app.js (GET /static/...).
2. Four boxes that keep their labels all season: frontend · backend · backend's backend · external (Nova).
3. Quick check q8 (frontend, served from src/web/static/).
4. Style 1, REST: a letter (write, wait, one reply, may close); a ~1 s blip on a 40 s call.
5. Why a voice call can't be letters: both directions at once, and pushed news ("you interrupted").
6. Style 2, WebSocket: app.js:198; MEASURED handshake (Upgrade -> 101) and the first two messages.
7. Style 3, the bidirectional stream to Nova (session.py:84; 16 kHz up, 24 kHz down); FAKE in mock mode.
8. All three on one timeline. 9. Quick check q5 (Nova never sends HTTP to retrieve).
10. Typed path (/api/ask, app.js:302-303) and the who / how long / what table. PONDER 4, answer.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (AWS_C_, CONTAINER_C, DOOR_C, ENVELOPE_C, ERR_C, LAPTOP_C, LIB_C, NARRATION, OK_C_,
                    QUESTION_C, WS_101, WS_HANDSHAKE, WS_STATUS, answer_card, aws, chip, double_line,
                    envelope_glyph, inferred, mono, quick_check, retrieve_box, sans, serif, source_tag, tag_box)

SAY = NARRATION["S08"]


# ------------------------------------------------------------------ helpers (this scene only)
def path(points):
    return VMobject().set_points_as_corners([np.array(p, dtype=float) for p in points])


def browser(w=2.8, h=2.2, url="localhost:8765"):
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=LAPTOP_C, stroke_width=2.5
                             ).set_fill(S.BG, 0.0)
    bar = RoundedRectangle(width=w - 0.2, height=0.4, corner_radius=0.08, stroke_color=LAPTOP_C, stroke_width=1.5
                           ).set_fill(LAPTOP_C, 0.15)
    bar.next_to(frame.get_top(), DOWN, buff=0.1)
    u = mono(url, 20, S.WHITE).move_to(bar)
    if u.width > bar.width - 0.15:
        u.scale_to_fit_width(bar.width - 0.15)
    tag = sans("BROWSER", 20, LAPTOP_C).next_to(bar, DOWN, buff=0.12).align_to(bar, LEFT).shift(RIGHT * 0.05)
    body = RoundedRectangle(width=w - 0.3, height=h - 1.15, corner_radius=0.06, stroke_width=0
                            ).set_fill(LAPTOP_C, 0.06)
    body.next_to(tag, DOWN, buff=0.1).set_x(frame.get_x())
    g = VGroup(frame, bar, u, tag, body)
    g.frame, g.bar, g.url, g.body = frame, bar, u, body
    return g


def sheet(name, color=S.WHITE):
    r = Rectangle(width=0.36, height=0.46, stroke_color=S.GREY, stroke_width=1.2).set_fill(color, 0.95)
    lines = VGroup(*[Line(LEFT * 0.11, RIGHT * 0.11, stroke_width=1.5, color=S.GREY_DARK) for _ in range(3)]
                   ).arrange(DOWN, buff=0.08).move_to(r)
    lab = mono(name, 20, color).next_to(r, RIGHT, buff=0.1)
    return VGroup(r, lines, lab).set_z_index(7)


def letter_chip(text, color=DOOR_C):
    e = envelope_glyph(width=0.34)
    t = mono(text, 20, color)
    return VGroup(e, t).arrange(RIGHT, buff=0.1).set_z_index(7)


def crate(color=DOOR_C, s=0.2):
    return Square(side_length=s, stroke_color=color, stroke_width=1.5).set_fill(color, 0.75).set_z_index(7)


def note(text, color=S.WHITE, size=20):
    t = mono(text, size, S.BG)
    bg = RoundedRectangle(width=t.width + 0.2, height=t.height + 0.16, corner_radius=0.05, stroke_width=0
                          ).set_fill(color, 0.95)
    bg.move_to(t)
    return VGroup(bg, t).set_z_index(7)


def flow(a, b, n=5, color=DOOR_C, off=0.0, s=0.14):
    """n small crates that travel a -> b (offset perpendicular by `off`), as a list of (crate, anim)."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    out = []
    for _ in range(n):
        c = crate(color, s).move_to(a + UP * off)
        out.append((c, c.animate.move_to(b + UP * off)))
    return out


def play_flows(scene, flows, run_time=2.0, lag=0.15):
    crates = [c for f in flows for c, _ in f]
    for c in crates:
        c.set_opacity(0)
    anims = []
    for f in flows:
        anims.append(LaggedStart(*[Succession(c.animate(run_time=0.01).set_opacity(0.85), a,
                                              c.animate(run_time=0.01).set_opacity(0)) for c, a in f],
                                 lag_ratio=lag))
    scene.add(*crates)
    scene.play(*anims, run_time=run_time)
    scene.remove(*crates)


def panel(lines, colors=None, size=20, header=None):
    colors = colors or {}
    rows = ([mono(header, 20, S.GREY)] if header else []) + [mono(t, size, colors.get(i, S.WHITE))
                                                             for i, t in enumerate(lines)]
    inner = VGroup(*rows).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.36, height=inner.height + 0.26, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.rows = rows[1:] if header else rows
    return g


def code_chip(text, size=20):
    return chip(text, S.GREY, size=size, fill=0.06)


class ThreeWaysToTalk(VoiceScene):
    def construct(self):
        BY = 0.8
        # ---------------------------------------------------------------- the four boxes (built once)
        br = browser().move_to([-5.0, BY, 0])
        webf = RoundedRectangle(width=3.8, height=2.8, corner_radius=0.14, stroke_color=CONTAINER_C, stroke_width=2.5
                                ).set_fill(CONTAINER_C, 0.05).move_to([-1.0, BY, 0])
        webh = VGroup(sans("CONTAINER", 20, CONTAINER_C), mono("web", 24)).arrange(RIGHT, buff=0.15)
        webh.next_to(webf.get_corner(UL), DR, buff=0.14)
        bridge = tag_box("process", "server.py", None, CONTAINER_C, width=3.2, name_size=24, fill=0.12)
        lib = tag_box("library", "voice agent", None, LIB_C, width=3.2, name_size=24, fill=0.12)
        VGroup(bridge, lib).arrange(DOWN, buff=0.12).move_to(webf).shift(DOWN * 0.22)
        web = VGroup(webf, webh, bridge, lib)
        d65 = RoundedRectangle(width=0.22, height=0.5, corner_radius=0.04, stroke_color=DOOR_C, stroke_width=2.5
                               ).set_fill(DOOR_C, 0.35).move_to(webf.get_left() + DOWN * 0.7)
        d65n = mono("8765", 20, DOOR_C).next_to(d65, LEFT, buff=0.08).shift(DOWN * 0.45)
        ret = retrieve_box(width=2.3, sub=None).move_to([2.4, BY, 0])
        nova = aws("aws", "Nova Sonic", "Bedrock", width=2.5, name_size=24).move_to([5.1, BY, 0])
        roles = VGroup(*[sans(t, 22, c) for t, c in (("frontend", QUESTION_C), ("backend", CONTAINER_C),
                                                      ("backend's backend", CONTAINER_C), ("external", AWS_C_))])
        for r, m in zip(roles, (br, webf, ret.frame, nova.frame)):
            r.move_to([m.get_x(), 2.62, 0])

        # 1 ---------------------------------------------------------------- frontend
        front_cap = serif("frontend = these files, running in your browser", 26, QUESTION_C).move_to([0, -1.6, 0])
        with self.voiceover(SAY[0]) as vo:
            vo.wait_until("Open localhost")
            self.play(FadeIn(br, shift=UP * 0.1), FadeIn(web), FadeIn(d65), FadeIn(d65n), run_time=0.8)
            vo.wait_until("The browser's first")
            g1 = letter_chip("GET /").move_to(br.frame.get_right() + RIGHT * 0.2 + DOWN * 1.1)
            self.play(FadeIn(g1, scale=0.6), run_time=0.3)
            self.play(g1.animate.move_to(d65.get_center() + DOWN * 1.1 + RIGHT * 0.6), run_time=0.9)
            self.play(Flash(d65, color=DOOR_C, flash_radius=0.35), FadeOut(g1), run_time=0.4)
            vo.wait_until("Web answers")
            s1 = sheet("index.html").move_to(bridge.get_center())
            self.play(FadeIn(s1, scale=0.6), run_time=0.3)
            self.play(s1.animate.move_to(br.body.get_center() + UP * 0.12), run_time=0.9)
            vo.wait_until("and then app")
            g2 = letter_chip("GET /static/…").scale(0.98).move_to([-3.25, -1.0, 0])
            self.play(FadeIn(g2, shift=RIGHT * 0.3), run_time=0.5)
            self.play(FadeOut(g2, shift=RIGHT * 0.6), run_time=0.4)
            s2 = sheet("app.js").move_to(bridge.get_center())
            self.play(FadeIn(s2, scale=0.6), run_time=0.3)
            self.play(s2.animate.move_to(br.body.get_center() + DOWN * 0.38).align_to(s1, LEFT), run_time=0.9)
            vo.wait_until("Those files")
            self.play(br.body.animate.set_fill(QUESTION_C, 0.25), br.frame.animate.set_stroke(QUESTION_C),
                      FadeIn(front_cap, shift=UP * 0.1), FadeIn(roles[0]), run_time=0.9)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- backend, backend's backend, external
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(front_cap), run_time=0.4)
            self.play(FadeIn(roles[1]), Indicate(webf, color=CONTAINER_C, scale_factor=1.02), run_time=0.8)
            vo.wait_until("the bridge in server")
            self.play(Indicate(bridge, color=S.WHITE, scale_factor=1.05), run_time=0.8)
            vo.wait_until("plus the voice agent")
            self.play(Indicate(lib, color=S.WHITE, scale_factor=1.05), run_time=0.8)
            vo.wait_until("Behind it sits")
            self.play(FadeIn(ret, shift=LEFT * 0.2), FadeIn(roles[2]), run_time=0.8)
            vo.wait_until("And outside")
            self.play(FadeIn(nova, shift=LEFT * 0.2), FadeIn(roles[3]), run_time=0.8)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- quick check q8
        qc = quick_check("Which box is the frontend, and where does its code come from?", width=12.6, size=26)
        qc.move_to([0, -2.2, 0])
        ans = answer_card("The browser; web serves its files from src/web/static/.", width=12.6, size=26)
        ans.move_to([0, -2.2, 0])
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(qc, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("The browser.")
            self.play(FadeOut(qc), FadeIn(ans), Indicate(br, color=QUESTION_C, scale_factor=1.04), run_time=0.8)
            vo.wait_until("Its files are served")
            self.play(Indicate(bridge, color=QUESTION_C, scale_factor=1.05), run_time=0.8)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- style 1: REST, a letter
        word = chip("word 5 · connection · three styles", DOOR_C, size=24, mono_font=False, fill=0.15).move_to([0, 2.7, 0])
        va = tag_box("library", "voice agent", None, LIB_C, width=2.8, name_size=24, fill=0.12).move_to([-3.6, 1.45, 0])
        rr = retrieve_box(width=2.4, sub=None).move_to([3.6, 1.45, 0])
        s1lab = chip("1 · REST = a letter", DOOR_C, size=22, mono_font=False, fill=0.1).move_to([0, 1.95, 0])
        # timeline (one lane)
        T0, T1, AY = -4.2, 5.8, -0.55
        def tx(t):
            return T0 + (T1 - T0) * t / 40.0
        axis = Arrow([T0, AY, 0], [T1 + 0.3, AY, 0], buff=0, color=S.GREY, stroke_width=2, tip_length=0.18)
        ticks = VGroup(*[VGroup(Line([tx(t), AY - 0.07, 0], [tx(t), AY + 0.07, 0], color=S.GREY, stroke_width=2),
                                mono(f"{t} s", 20, S.GREY).move_to([tx(t), AY - 0.32, 0])) for t in (0, 10, 20, 30, 40)])
        lane_lab = sans("one 40-second call", 20, S.GREY).next_to([T0, AY + 0.35, 0], RIGHT, buff=0)
        cols = [("who opens it", "the voice agent (or curl)"), ("how long it lives", "one exchange"),
                ("what flows", "one JSON letter each way")]
        cells = VGroup(*[VGroup(sans(h.upper(), 20, S.GREY), serif(v, 24)).arrange(DOWN, buff=0.1)
                         for h, v in cols]).arrange(RIGHT, buff=0.7).move_to([0, -2.55, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(br, web, d65, d65n, ret, nova, roles, ans, s1, s2)), run_time=0.6)
            self.play(FadeIn(word, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("The first is REST")
            self.play(FadeIn(va), FadeIn(rr), FadeIn(s1lab), run_time=0.7)
            vo.wait_until("You write")
            ln = Line(va.frame.get_right(), rr.frame.get_left(), color=DOOR_C, stroke_width=3)
            env = envelope_glyph(width=0.36).move_to(va.frame.get_right()).shift(UP * 0.25).set_z_index(7)
            self.play(Create(ln), FadeIn(env), run_time=0.5)
            self.play(env.animate.move_to(rr.frame.get_left() + UP * 0.25), run_time=0.9)
            vo.wait_until("you wait")
            dots = VGroup(*[Dot(radius=0.05, color=S.GREY) for _ in range(3)]).arrange(RIGHT, buff=0.12)
            dots.next_to(va, DOWN, buff=0.15)
            self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.4), run_time=0.7)
            vo.wait_until("one reply comes back")
            rep = envelope_glyph(width=0.36).move_to(rr.frame.get_left() + DOWN * 0.25).set_z_index(7)
            self.play(FadeIn(rep), FadeOut(env), run_time=0.2)
            self.play(rep.animate.move_to(va.frame.get_right() + DOWN * 0.25), run_time=0.9)
            vo.wait_until("and the connection may close")
            self.play(FadeOut(ln), FadeOut(rep), FadeOut(dots), run_time=0.6)
            vo.wait_until("That is our slash")
            self.play(Create(axis), FadeIn(ticks), FadeIn(lane_lab), run_time=0.8)
            vo.wait_until("out and back")
            for t0 in (12, 26):
                out = Arrow([tx(t0), AY + 0.6, 0], [tx(t0 + 1.2), AY + 0.6, 0], buff=0, color=DOOR_C, stroke_width=4,
                            tip_length=0.12)
                back = Arrow([tx(t0 + 1.2), AY + 0.35, 0], [tx(t0), AY + 0.35, 0], buff=0, color=DOOR_C,
                             stroke_width=4, tip_length=0.12)
                lab = mono("POST /retrieve · ≈1 s", 20, DOOR_C).next_to(out, UP, buff=0.1)
                self.play(GrowArrow(out), FadeIn(lab), run_time=0.4)
                self.play(GrowArrow(back), run_time=0.4)
                self.play(FadeOut(VGroup(out, back, lab)), run_time=0.5)
                if t0 == 12:
                    vo.wait_until("once per lookup")
            vo.wait_until("For a lookup")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.1) for c in cells], lag_ratio=0.3), run_time=1.0)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- a call can't be letters
        PY = 1.5
        page = browser(w=2.6, h=1.9).move_to([-5.0, PY, 0])
        wf = RoundedRectangle(width=3.4, height=1.9, corner_radius=0.14, stroke_color=CONTAINER_C, stroke_width=2.5
                              ).set_fill(CONTAINER_C, 0.05).move_to([-0.6, PY, 0])
        wh = VGroup(sans("CONTAINER", 20, CONTAINER_C), mono("web", 24)).arrange(RIGHT, buff=0.15)
        wh.next_to(wf.get_corner(UL), DR, buff=0.14)
        wl = tag_box("library", "voice agent", None, LIB_C, width=2.9, name_size=24, fill=0.12)
        wl.move_to(wf).shift(DOWN * 0.22)
        w2 = VGroup(wf, wh, wl)
        nv = aws("aws", "Nova Sonic", "Bedrock", width=2.6, name_size=24).move_to([4.8, PY, 0])
        PL, PR = page.frame.get_right()[0], wf.get_left()[0]
        WR, NL = wf.get_right()[0], nv.frame.get_left()[0]
        stuck = VGroup(serif("each letter waits for its reply", 26, ERR_C)).move_to([0, -0.9, 0])
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(word, va, rr, s1lab, axis, ticks, lane_lab, cells)), run_time=0.6)
            self.play(FadeIn(page), FadeIn(w2), FadeIn(nv), run_time=0.8)
            vo.wait_until("Your voice has to")
            for k in range(3):
                c = crate(DOOR_C, 0.22).move_to([PL + 0.25, PY + 0.25, 0])
                self.add(c)
                self.play(c.animate.move_to([PR - 0.25, PY + 0.25, 0]), run_time=0.45)
                dd = VGroup(*[Dot(radius=0.04, color=S.GREY) for _ in range(3)]).arrange(RIGHT, buff=0.08)
                dd.move_to([(PL + PR) / 2, PY - 0.05, 0])
                self.play(FadeIn(dd), run_time=0.25)
                r = crate(S.GREY, 0.16).move_to([PR - 0.25, PY - 0.35, 0])
                self.play(FadeOut(c), FadeIn(r), FadeOut(dd), run_time=0.2)
                self.play(r.animate.move_to([PL + 0.25, PY - 0.35, 0]), run_time=0.4)
                self.remove(r)
                if k == 0:
                    self.play(FadeIn(stuck, shift=UP * 0.1), run_time=0.4)
            vo.wait_until("And the bridge must")
            nt = note("you interrupted", S.WHITE).move_to([wf.get_x(), PY - 1.4, 0])
            self.play(FadeIn(nt, shift=UP * 0.2), run_time=0.5)
            self.play(nt.animate.shift(LEFT * 2.0), run_time=0.7)
            q = mono("?", 40, ERR_C).next_to(nt, LEFT, buff=0.15)
            self.play(nt.animate.shift(RIGHT * 0.5), FadeIn(q, scale=1.5), run_time=0.5)
            nowhere = serif("no open line to the page: nowhere to go", 24, ERR_C).move_to([0, -1.6, 0])
            self.play(FadeIn(nowhere), run_time=0.5)
            self.wait(vo.remaining())

        # 6 ---------------------------------------------------------------- style 2: WebSocket
        s2lab = chip("2 · WebSocket", DOOR_C, size=22, mono_font=False, fill=0.1).move_to([0, 2.85, 0])
        app = code_chip("app.js:198 · new WebSocket(`${scheme}://${location.host}/ws/voice`)").move_to([0, 0.15, 0])
        req = panel(WS_HANDSHAKE, colors={0: DOOR_C, 1: QUESTION_C, 2: QUESTION_C}).move_to([-3.4, -1.15, 0])
        b101 = VGroup(mono(WS_101, 22, S.WHITE))
        b101_bg = RoundedRectangle(width=b101.width + 0.3, height=b101.height + 0.22, corner_radius=0.06,
                                   stroke_color=S.WHITE, stroke_width=3).set_fill(S.WHITE, 0.1).move_to(b101)
        badge = VGroup(b101_bg, b101).move_to([3.2, -0.85, 0])
        meas = source_tag("measured", "curl, scratch run").next_to(badge, DOWN, buff=0.2)
        harr = Arrow(req.get_right(), badge.get_left(), buff=0.15, color=S.GREY, stroke_width=3)
        msgs = panel([WS_STATUS, '{"type":"ready","message":"Connected. You can speak now.",',
                      ' "provider":"fake",…}'], colors={0: S.WHITE, 1: OK_C_, 2: OK_C_}).move_to([0, -2.95, 0])
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(stuck, nowhere, nt, q)), FadeIn(s2lab), run_time=0.6)
            self.play(FadeIn(app, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("It starts life")
            ln = Line([PL, PY + 0.1, 0], [PR, PY + 0.1, 0], color=DOOR_C, stroke_width=3)
            self.play(Create(ln), FadeIn(req, shift=RIGHT * 0.1), run_time=0.8)
            vo.wait_until("asking to upgrade")
            self.play(Indicate(VGroup(req.rows[1], req.rows[2]), color=QUESTION_C, scale_factor=1.05), run_time=0.8)
            vo.wait_until("The server answers")
            self.play(GrowArrow(harr), FadeIn(badge, scale=1.2), FadeIn(meas), run_time=0.8)
            vo.wait_until("From then on")
            dl = double_line([PL, PY + 0.1, 0], [PR, PY + 0.1, 0], DOOR_C, gap=0.1, width=4)
            self.play(ReplacementTransform(ln, dl), run_time=0.6)
            play_flows(self, [flow([PL + 0.1, PY + 0.25, 0], [PR - 0.1, PY + 0.25, 0], 5, DOOR_C),
                              flow([PR - 0.1, PY - 0.05, 0], [PL + 0.1, PY - 0.05, 0], 5, S.WHITE)], run_time=2.0)
            vo.wait_until("The first two messages")
            self.play(FadeOut(app), run_time=0.3)
            for i in range(2):
                n = note("status" if i == 0 else "ready", OK_C_ if i else S.WHITE).move_to([PR - 0.4, PY - 0.45, 0])
                self.play(FadeIn(n, scale=0.6), run_time=0.2)
                self.play(n.animate.move_to([PL + 0.5, PY - 0.45, 0]), run_time=0.6)
                shown = [FadeIn(msgs[0]), FadeIn(msgs.rows[0])] if i == 0 else [FadeIn(msgs.rows[1]),
                                                                                 FadeIn(msgs.rows[2])]
                self.play(FadeOut(n), *shown, run_time=0.3)
            self.wait(vo.remaining())

        # 7 ---------------------------------------------------------------- style 3: the bidirectional stream
        s3lab = chip("3 · bidirectional stream", AWS_C_, size=22, mono_font=False, fill=0.1).move_to([0, 2.85, 0])
        endp = mono("https://bedrock-runtime.us-east-1.amazonaws.com", 20, AWS_C_).move_to([2.0, 0.15, 0])
        sess = code_chip("session.py:84 · invoke_model_with_bidirectional_stream").move_to([0, -0.6, 0])
        rates = VGroup(chip("audio up · 16 kHz", AWS_C_, size=20, mono_font=False, fill=0.1),
                       chip("audio down · 24 kHz", AWS_C_, size=20, mono_font=False, fill=0.1),
                       chip("events both ways", AWS_C_, size=20, mono_font=False, fill=0.1)
                       ).arrange(RIGHT, buff=0.3).move_to([0, -1.45, 0])
        fake = VGroup(chip("FAKE", ERR_C, size=22, fill=0.15),
                      serif("mock mode: the scripted caller never leaves the laptop", 24)).arrange(RIGHT, buff=0.25)
        fake.move_to([0, -2.35, 0])
        h2 = inferred("runs over HTTP/2 (AWS SDK)").move_to([0, -3.15, 0])
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(req, harr, badge, meas, msgs)), FadeOut(s2lab), FadeIn(s3lab), run_time=0.6)
            vo.wait_until("When the call starts")
            nl = double_line([WR, PY + 0.1, 0], [NL, PY + 0.1, 0], AWS_C_, gap=0.14, width=7)
            self.play(Create(nl), Indicate(wl, color=AWS_C_, scale_factor=1.05), run_time=0.9)
            self.play(FadeIn(endp), FadeIn(sess, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("Your audio goes up")
            self.play(FadeIn(rates[0]), run_time=0.4)
            play_flows(self, [flow([WR + 0.1, PY + 0.3, 0], [NL - 0.1, PY + 0.3, 0], 5, AWS_C_)], run_time=1.4)
            vo.wait_until("Nova's comes down")
            self.play(FadeIn(rates[1]), run_time=0.4)
            play_flows(self, [flow([NL - 0.1, PY - 0.1, 0], [WR + 0.1, PY - 0.1, 0], 5, S.WHITE)], run_time=1.4)
            vo.wait_until("and events flow")
            self.play(FadeIn(rates[2]), run_time=0.4)
            vo.wait_until("In mock mode")
            dashed = VGroup(*[DashedVMobject(m, num_dashes=10) for m in nl])
            self.play(ReplacementTransform(nl, dashed), FadeIn(fake, shift=UP * 0.1),
                      run_time=0.8)
            self.play(FadeIn(h2), run_time=0.4)
            self.wait(vo.remaining())

        # 8 ---------------------------------------------------------------- all three on one timeline
        T0, T1, AY = -2.3, 6.0, -1.05
        def tx2(t):
            return T0 + (T1 - T0) * t / 40.0
        LY = [1.85, 0.75, -0.25]
        labs = VGroup(
            VGroup(sans("page ⇄ web", 22, DOOR_C), serif("WebSocket", 20, S.GREY)),
            VGroup(sans("voice agent ⇄ Nova", 22, AWS_C_), serif("bidirectional stream", 20, S.GREY)),
            VGroup(sans("voice agent → retrieve", 22, DOOR_C), serif("REST letter", 20, S.GREY)))
        for g, y in zip(labs, LY):
            g.arrange(DOWN, buff=0.05, aligned_edge=LEFT).move_to([-4.6, y, 0]).align_to([-6.4, 0, 0], LEFT)
        ax2 = Arrow([T0, AY, 0], [T1 + 0.3, AY, 0], buff=0, color=S.GREY, stroke_width=2, tip_length=0.18)
        st = VGroup(Line([T0, AY - 0.08, 0], [T0, AY + 0.08, 0], color=S.GREY), sans("Start", 20, S.GREY)
                    .move_to([T0, AY - 0.32, 0]))
        en = VGroup(Line([tx2(40), AY - 0.08, 0], [tx2(40), AY + 0.08, 0], color=S.GREY), sans("End call", 20, S.GREY)
                    .move_to([tx2(40), AY - 0.32, 0]))
        mid = sans("a 40-second call", 20, S.GREY).move_to([tx2(20), AY - 0.32, 0])
        ws_l = double_line([tx2(0), LY[0], 0], [tx2(40), LY[0], 0], DOOR_C, gap=0.08, width=4)
        nv_l = double_line([tx2(0.8), LY[1], 0], [tx2(40), LY[1], 0], AWS_C_, gap=0.12, width=6)
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(VGroup(page, w2, nv, dl, dashed, endp, sess, rates, fake, h2, s3lab)), run_time=0.6)
            self.play(FadeIn(labs), Create(ax2), FadeIn(st), FadeIn(en), FadeIn(mid), run_time=0.8)
            vo.wait_until("The page holds")
            self.play(Create(ws_l), run_time=1.4)
            vo.wait_until("The voice agent holds")
            self.play(Create(nv_l), run_time=1.4)
            vo.wait_until("And when Nova asks")
            tool = chip("lookup_program_info", AWS_C_, size=20, fill=0.12).move_to([tx2(18), LY[1] + 0.48, 0])
            self.play(FadeIn(tool, scale=0.8), Indicate(nv_l, color=QUESTION_C, scale_factor=1.0), run_time=0.7)
            out = Arrow([tx2(18), LY[2] + 0.12, 0], [tx2(19.6), LY[2] + 0.12, 0], buff=0, color=DOOR_C,
                        stroke_width=4, tip_length=0.12)
            back = Arrow([tx2(19.6), LY[2] - 0.12, 0], [tx2(18), LY[2] - 0.12, 0], buff=0, color=DOOR_C,
                         stroke_width=4, tip_length=0.12)
            self.play(GrowArrow(out), run_time=0.4)
            self.play(GrowArrow(back), run_time=0.4)
            rest_lab = mono("POST /retrieve", 20, DOOR_C).next_to(out, RIGHT, buff=0.15)
            self.play(FadeIn(rest_lab), run_time=0.4)
            self.wait(vo.remaining())

        # 9 ---------------------------------------------------------------- quick check q5
        qc5 = quick_check("Does Nova ever send an HTTP request to retrieve?", width=11.5, size=26).move_to([0, -2.6, 0])
        ans5 = answer_card("No. Nova asks for a tool by name; our process writes the letter.", width=12.6, size=24)
        notes = source_tag("notes", "docs/retrieve-voice-request-path.md:159")
        a5 = VGroup(ans5, notes).arrange(DOWN, buff=0.12).move_to([0, -2.65, 0])
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(VGroup(st, en, mid)), FadeIn(qc5, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("No.")
            ghost = DashedVMobject(Arrow([tx2(31), LY[1] - 0.1, 0], [tx2(31), LY[2] + 0.1, 0], buff=0,
                                         color=S.GREY, stroke_width=3), num_dashes=8)
            self.play(FadeIn(ghost), run_time=0.4)
            x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(ERR_C, 6).scale(0.2).move_to(ghost)
            self.play(Create(x), run_time=0.4)
            self.play(FadeOut(qc5), FadeIn(a5), run_time=0.6)
            vo.wait_until("Nova asks for a tool")
            self.play(Indicate(tool, color=QUESTION_C), run_time=0.8)
            vo.wait_until("Our own process")
            self.play(Indicate(VGroup(out, back, rest_lab), color=QUESTION_C), Indicate(labs[2], color=QUESTION_C),
                      run_time=0.9)
            self.wait(vo.remaining())

        # 10 --------------------------------------------------------------- typed path and the table
        TY = 2.3
        tp = chip("page · Ask in writing", QUESTION_C, size=20, mono_font=False, fill=0.12).move_to([-4.8, TY, 0])
        tw = chip("web", CONTAINER_C, size=22, fill=0.12).move_to([-0.2, TY, 0])
        tr = chip("retrieve", CONTAINER_C, size=22, fill=0.12).move_to([4.6, TY, 0])
        a1 = Arrow(tp.get_right(), tw.get_left(), buff=0.1, color=DOOR_C, stroke_width=3)
        a2 = Arrow(tw.get_right(), tr.get_left(), buff=0.1, color=DOOR_C, stroke_width=3)
        l1 = mono("POST /api/ask", 20, DOOR_C).next_to(a1, DOWN, buff=0.08)
        l2 = mono("POST /retrieve", 20, DOOR_C).next_to(a2, DOWN, buff=0.08)
        appc = mono("app.js:302-303", 20, S.GREY).next_to(tp, DOWN, buff=0.12)
        heads = ["line", "who opens it", "how long it lives", "what flows"]
        data = [("REST letter", "voice agent · page · curl", "one exchange", "one JSON letter each way"),
                ("WebSocket", "the page", "the whole call", "audio frames + JSON notes"),
                ("Nova stream", "the voice agent", "the whole call", "audio + JSON events")]
        colc = [DOOR_C, DOOR_C, AWS_C_]
        xs = [-6.3, -3.9, -0.4, 2.4]
        hrow = VGroup(*[sans(h.upper(), 20, S.GREY).move_to([0, 0.75, 0]).align_to([x, 0, 0], LEFT) for h, x in zip(heads, xs)])
        rows = VGroup()
        for i, (r, c) in enumerate(zip(data, colc)):
            y = 0.1 - 0.62 * i
            row = VGroup(*[(mono(v, 22, c) if j == 0 else serif(v, 22)).move_to([0, y, 0]).align_to([x, 0, 0], LEFT)
                           for j, (v, x) in enumerate(zip(r, xs))])
            rows.add(row)
        rule = Line([-6.4, 0.45, 0], [6.4, 0.45, 0], color=S.GREY_DARK, stroke_width=1.5)
        refs = VGroup(chip("WebSocket messages: E3", S.GREY, size=20, mono_font=False, fill=0.06),
                      chip("the tool call: E4", S.GREY, size=20, mono_font=False, fill=0.06)
                      ).arrange(RIGHT, buff=0.4).move_to([0, -2.7, 0])
        with self.voiceover(SAY[9]) as vo:
            self.play(FadeOut(VGroup(labs, ax2, ws_l, nv_l, tool, out, back, rest_lab, ghost, x, a5)), run_time=0.6)
            vo.wait_until("Ask in writing")
            self.play(FadeIn(tp), FadeIn(tw), FadeIn(tr), FadeIn(appc), run_time=0.6)
            e = envelope_glyph(width=0.32).move_to(tp.get_right()).set_z_index(7)
            self.play(GrowArrow(a1), FadeIn(l1), e.animate.move_to(tw.get_left()), run_time=0.9)
            vo.wait_until("and web writes")
            self.play(GrowArrow(a2), FadeIn(l2), e.animate.move_to(tr.get_left()), run_time=0.9)
            self.play(FadeOut(e), run_time=0.2)
            vo.wait_until("Who opens each line")
            self.play(FadeIn(hrow), Create(rule), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rows], lag_ratio=0.35), run_time=1.6)
            vo.wait_until("Episode three")
            self.play(FadeIn(refs[0], shift=UP * 0.1), run_time=0.5)
            vo.wait_until("and episode four")
            self.play(FadeIn(refs[1], shift=UP * 0.1), run_time=0.5)
            self.wait(vo.remaining())

        veil = Rectangle(width=13.2, height=7.2, stroke_width=0).set_fill(S.BG, 0.85)
        self.play(FadeIn(veil), run_time=0.5)
        card = pause_and_ponder(self, "Why not send your voice as a REST letter every 32 ms?", seconds=8, width=10)

        # 11 --------------------------------------------------------------- answer
        AY3 = 0.9
        pg = browser(w=2.6, h=1.9).move_to([-4.6, AY3, 0])
        wb = VGroup(RoundedRectangle(width=3.0, height=1.9, corner_radius=0.14, stroke_color=CONTAINER_C,
                                     stroke_width=2.5).set_fill(CONTAINER_C, 0.05),
                    VGroup(sans("CONTAINER", 20, CONTAINER_C), mono("web", 24)).arrange(RIGHT, buff=0.15))
        wb[1].move_to(wb[0]).shift(UP * 0.5)
        wb.move_to([4.6, AY3, 0])
        L, R = pg.frame.get_right()[0], wb[0].get_left()[0]
        letters = VGroup(*[envelope_glyph(width=0.3) for _ in range(6)]).arrange(RIGHT, buff=0.25)
        letters.move_to([0, AY3 + 1.3, 0])
        lx = Line(letters.get_left() + LEFT * 0.2, letters.get_right() + RIGHT * 0.2, color=ERR_C, stroke_width=5)
        wsl = double_line([L, AY3, 0], [R, AY3, 0], DOOR_C, gap=0.1, width=4)
        sb = code_chip("server.py:233-235 · await ws.send_bytes(…)").move_to([0, -1.0, 0])
        cap = serif("A WebSocket is one call that stays open both ways.", 28, QUESTION_C).move_to([0, -2.1, 0])
        with self.voiceover(SAY[10]) as vo:
            self.play(FadeOut(card), FadeOut(veil),
                      FadeOut(VGroup(tp, tw, tr, a1, a2, l1, l2, appc, hrow, rule, rows, refs)), run_time=0.6)
            self.play(FadeIn(pg), FadeIn(wb), FadeIn(letters), run_time=0.6)
            vo.wait_until("Each letter waits")
            self.play(Create(lx), letters.animate.set_opacity(0.4), run_time=0.6)
            vo.wait_until("and the server could never")
            self.play(FadeOut(letters), FadeOut(lx), Create(wsl), run_time=0.8)
            play_flows(self, [flow([L + 0.1, AY3 + 0.18, 0], [R - 0.1, AY3 + 0.18, 0], 6, DOOR_C),
                              flow([R - 0.1, AY3 - 0.18, 0], [L + 0.1, AY3 - 0.18, 0], 6, AWS_C_)], run_time=2.0)
            n = note("you interrupted").move_to([R - 1.0, AY3 - 0.55, 0])
            self.play(FadeIn(n, scale=0.6), run_time=0.3)
            self.play(n.animate.move_to([L + 1.0, AY3 - 0.55, 0]), run_time=1.0)
            self.play(Flash(pg.frame.get_right(), color=QUESTION_C, flash_radius=0.4), FadeIn(sb, shift=UP * 0.1),
                      run_time=0.6)
            vo.wait_until("A WebSocket is one")
            self.play(FadeIn(cap, shift=UP * 0.1), Indicate(wsl, color=QUESTION_C, scale_factor=1.0), run_time=0.8)
            self.wait(vo.remaining())
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
