"""S09 · Who may knock (V-E1f Bouncer).

1. web's doors: two guarded (/ws/voice costs Nova, /api/ask reaches retrieve), one open; no login (server.py:1-5).
2. Fence 1: the 127.0.0.1 sign (S04): the café stranger bounces.
3. But every website open in your browser runs on the laptop: the evil tab passes fence 1.
4. Quick check q6 -> fence two, the Origin check.
5. Fence 2: the bouncer reads Origin (written by the browser; INFERRED MDN); ALLOWED_ORIGINS (server.py:33-34).
6. MEASURED: /api/ask and the WebSocket handshake from evil.example -> 403; errata 1008 vs 403 (server.py:222).
7. Why not CORS (INFERRED MDN; MEASURED no CORS in src/); stamps 9b258df (10-19) and 02e0efc (11-23), Marco.
8. M3: retrieve's key reader x-api-key and the open /health (API.md:20-24). 9. Quick check q9.
10. curl can forge Origin. PONDER 5, answer: both rings.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (AWS_C_, CONTAINER_C, COST_C, DOOR_C, ENVELOPE_C, ERR_C, LAPTOP_C, NARRATION, OK_C_, PROMPT,
                    QUESTION_C, REPLY_403_ASK, answer_card, aws, chip, course, envelope_glyph, inferred, mac_terminal,
                    mark_ok, mono, padlock, person_glyph, quick_check, residents_sign, retrieve_box, sans, serif,
                    source_tag, stamp)

SAY = NARRATION["S09"]


# ------------------------------------------------------------------ helpers (this scene only)
def path(points):
    return VMobject().set_points_as_corners([np.array(p, dtype=float) for p in points])


def coin(size=0.3):
    c = Circle(radius=size / 2, stroke_color=COST_C, stroke_width=2).set_fill(COST_C, 0.85)
    return VGroup(c, sans("$", 20, S.BG).move_to(c))


def sdoor(color=DOOR_C, h=0.62, guarded=True):
    return RoundedRectangle(width=0.3, height=h, corner_radius=0.05, stroke_color=color, stroke_width=3
                            ).set_fill(color, 0.35 if guarded else 0.1)


def sticker_env(origin, color=S.WHITE, bad=False):
    """An envelope with an Origin sticker on it."""
    e = envelope_glyph(width=0.42)
    s = mono(f"Origin: {origin}", 20, ERR_C if bad else S.BG)
    bg = RoundedRectangle(width=s.width + 0.18, height=s.height + 0.14, corner_radius=0.04, stroke_width=0
                          ).set_fill(S.WHITE, 0.95).move_to(s)
    st = VGroup(bg, s)
    g = VGroup(e, st).arrange(RIGHT, buff=0.08).set_z_index(8)
    g.env, g.sticker = e, st
    return g


def the_bouncer(scale=0.9):
    p = person_glyph(ENVELOPE_C, scale)
    return VGroup(p, mono("Origin?", 20, ENVELOPE_C).next_to(p, DOWN, buff=0.06))


def panel(lines, header=None, colors=None, size=20):
    colors = colors or {}
    rows = ([sans(header, 20, S.GREY)] if header else []) + [mono(t, size, colors.get(i, S.WHITE))
                                                            for i, t in enumerate(lines)]
    inner = VGroup(*rows).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.36, height=inner.height + 0.26, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.rows = rows[1:] if header else rows
    return g


def badge(text, color=ERR_C, size=22):
    t = mono(text, size, color)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.06, stroke_color=color,
                          stroke_width=3).set_fill(color, 0.12).move_to(t)
    return VGroup(bg, t).rotate(-0.05)


def tab(text, color):
    return chip(text, color, size=20, fill=0.15)


class WhoMayKnock(VoiceScene):
    def construct(self):
        # ---------------------------------------------------------------- the main stage (built once)
        lap = RoundedRectangle(width=10.8, height=4.6, corner_radius=0.22, stroke_color=LAPTOP_C, stroke_width=4
                               ).move_to([1.0, 0.3, 0])
        lap_lab = VGroup(sans("YOUR LAPTOP", 20, LAPTOP_C), chip("fence 1 · 127.0.0.1", DOOR_C, size=20, fill=0.12)
                         ).arrange(RIGHT, buff=0.25).next_to(lap, UP, buff=0.1).align_to(lap, LEFT)
        LX = lap.get_left()[0]
        wdoor = sdoor().move_to([LX, 0.55, 0])
        sign = residents_sign(22).next_to(wdoor, UP, buff=0.12)
        stranger = person_glyph(ENVELOPE_C).move_to([-5.75, 0.6, 0])
        str_lab = VGroup(sans("café", 20, S.GREY), sans("stranger", 20, S.GREY)).arrange(DOWN, buff=0.02)
        str_lab.next_to(stranger, DOWN, buff=0.1)

        wf = RoundedRectangle(width=4.9, height=3.9, corner_radius=0.16, stroke_color=CONTAINER_C, stroke_width=3
                              ).set_fill(CONTAINER_C, 0.05).move_to([3.75, 0.25, 0])
        wh = VGroup(sans("CONTAINER", 20, CONTAINER_C), mono("web", 24)).arrange(RIGHT, buff=0.15)
        wh.next_to(wf.get_corner(UL), DR, buff=0.14)
        nologin = chip("no login", ERR_C, size=20, mono_font=False, fill=0.15)
        nologin.next_to(wf.get_corner(UR), DL, buff=0.12)
        WX = wf.get_left()[0]
        DY = [1.15, 0.1, -1.0]
        doors = VGroup(sdoor().move_to([WX, DY[0], 0]), sdoor().move_to([WX, DY[1], 0]),
                       sdoor(S.GREY, guarded=False).move_to([WX, DY[2], 0]))
        ws_row = VGroup(mono("/ws/voice", 22, DOOR_C),
                        VGroup(coin(0.26), serif("starts a Nova session", 20, COST_C)).arrange(RIGHT, buff=0.1),
                        serif("on your AWS login", 20, COST_C)).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        ask_row = VGroup(mono("/api/ask", 22, DOOR_C), serif("reaches retrieve", 20, S.GREY)
                         ).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        open_row = VGroup(mono("/ · /static · /api/status", 20, S.GREY), serif("open: the page's files", 20, S.GREY)
                          ).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
        for r, y in zip((ws_row, ask_row, open_row), DY):
            r.move_to([0, y, 0]).align_to([WX + 0.35, 0, 0], LEFT)
        web = VGroup(wf, wh)

        br = RoundedRectangle(width=3.3, height=2.6, corner_radius=0.12, stroke_color=LAPTOP_C, stroke_width=2.5
                              ).move_to([-1.8, 0.55, 0])
        br_lab = sans("BROWSER", 20, LAPTOP_C).next_to(br.get_corner(UL), DR, buff=0.14)
        t_ok = tab("localhost:8765", S.WHITE).move_to([-1.8, 0.75, 0])
        t_bad = tab("evil.example", ERR_C).move_to([-1.8, -0.05, 0])
        t_ok_lab = serif("our page", 20, S.GREY).next_to(t_ok, UP, buff=0.06)
        browser = VGroup(br, br_lab)
        bnc = the_bouncer().move_to([0.5, 0.55, 0])
        f2 = chip("fence 2", S.WHITE, size=20, mono_font=False, fill=0.08).next_to(bnc, DOWN, buff=0.12)

        # 1 ---------------------------------------------------------------- the doors, no login
        srvdoc = chip("src/web/server.py:1-5 · module docstring", S.GREY, size=20, fill=0.06).move_to([0, -2.75, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(web), FadeIn(doors), run_time=0.8)
            self.play(LaggedStart(FadeIn(ws_row[0]), FadeIn(ask_row[0]), FadeIn(open_row), lag_ratio=0.3),
                      run_time=0.9)
            vo.wait_until("The bridge has no login")
            self.play(FadeIn(nologin, scale=1.3), FadeIn(srvdoc, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("could start a Nova")
            self.play(FadeIn(ws_row[1:], shift=RIGHT * 0.1), Indicate(doors[0], color=COST_C, scale_factor=1.3),
                      run_time=0.8)
            vo.wait_until("or send questions")
            self.play(FadeIn(ask_row[1], shift=RIGHT * 0.1), Indicate(doors[1], color=QUESTION_C, scale_factor=1.3),
                      run_time=0.8)
            vo.wait_until("Two fences")
            fences = VGroup(chip("fence 1 · 127.0.0.1", DOOR_C, size=22, fill=0.12),
                            chip("fence 2 · Origin", S.WHITE, size=22, fill=0.08)).arrange(RIGHT, buff=0.5)
            fences.move_to([0, -2.75, 0])
            self.play(FadeOut(srvdoc), FadeIn(fences, shift=UP * 0.1), run_time=0.7)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- fence 1: the door sign
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(fences), Create(lap), FadeIn(lap_lab), run_time=1.0)
            vo.wait_until("one two seven")
            self.play(FadeIn(wdoor, scale=0.6), FadeIn(sign, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("Only programs")
            self.play(Indicate(lap, color=DOOR_C, scale_factor=1.01), run_time=0.8)
            vo.wait_until("so the café stranger")
            self.play(FadeIn(stranger), FadeIn(str_lab), run_time=0.4)
            k = envelope_glyph(width=0.32).move_to(stranger.get_right() + RIGHT * 0.15).set_z_index(8)
            self.play(FadeIn(k), k.animate.move_to([LX - 0.25, 0.55, 0]), run_time=0.6)
            self.play(k.animate.move_to(stranger.get_right() + RIGHT * 0.15).set_color(ERR_C),
                      Flash([LX, 0.55, 0], color=ERR_C, flash_radius=0.35), run_time=0.6)
            self.play(FadeOut(k), run_time=0.3)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- the evil tab passes fence 1
        js = serif("its JavaScript runs on your laptop", 26, ERR_C).move_to([0, -2.6, 0])
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(browser), FadeIn(t_ok), FadeIn(t_ok_lab), run_time=0.7)
            vo.wait_until("include every website")
            self.play(FadeIn(t_bad, shift=UP * 0.1), run_time=0.6)
            self.play(Indicate(t_bad, color=ERR_C), run_time=0.7)
            vo.wait_until("Their JavaScript")
            self.play(FadeIn(js, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("and it can reach localhost")
            e = envelope_glyph(width=0.34).move_to(t_bad.get_right()).set_z_index(8)
            self.play(FadeIn(e), run_time=0.2)
            self.play(MoveAlongPath(e, path([t_bad.get_right(), [0.45, -0.05, 0], [WX - 0.25, DY[1], 0]])),
                      run_time=1.2)
            vo.wait_until("Fence one lets them")
            self.play(Flash(doors[1], color=ERR_C, flash_radius=0.4), Indicate(sign, color=S.WHITE), run_time=0.8)
            self.play(FadeOut(e), run_time=0.3)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- quick check q6
        qc = quick_check("A malicious tab can reach localhost. Which fence stops it?", width=12.6, size=26)
        qc.move_to([0, -2.75, 0])
        ans = answer_card("Fence two: the Origin check, not the 127.0.0.1 bind.", width=12.6, size=26).move_to([0, -2.75, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(js), FadeIn(qc, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Fence two")
            self.play(FadeOut(qc), FadeIn(ans), FadeIn(bnc, shift=UP * 0.1), FadeIn(f2), run_time=0.8)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- fence 2: the bouncer reads Origin
        allowed = panel(['ALLOWED_ORIGINS = frozenset({',
                         '    "http://127.0.0.1:8765", "http://localhost:8765"})'],
                        header="src/web/server.py:33-34", colors={1: OK_C_}).move_to([-1.5, -2.85, 0])
        mdn = inferred("MDN Origin").move_to([4.9, -2.85, 0])
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(ans), run_time=0.4)
            env = sticker_env("http://localhost:8765")
            env.env.move_to(t_ok.get_right() + RIGHT * 0.25)
            env.sticker.next_to(env.env, DOWN, buff=0.06).align_to(env.env, LEFT)
            self.play(FadeIn(env.env, scale=0.6), run_time=0.3)
            vo.wait_until("naming the site")
            self.play(FadeIn(env.sticker, scale=1.3), run_time=0.6)
            vo.wait_until("and the page's own code")
            lock = padlock(size=0.26).next_to(env.sticker, LEFT, buff=0.08)
            self.play(FadeIn(lock, scale=1.4), FadeIn(mdn), run_time=0.6)
            vo.wait_until("The bridge accepts")
            self.play(FadeIn(allowed, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("its own page at localhost")
            self.play(Indicate(allowed.rows[1], color=QUESTION_C, scale_factor=1.03), run_time=0.9)
            # the page's envelope walks in past the bouncer
            grp = VGroup(env, lock)
            self.play(grp.animate.move_to([0.45, 1.75, 0]), run_time=0.8)
            tick = mark_ok(0.3).next_to(bnc, RIGHT, buff=0.1).shift(UP * 0.5)
            self.play(FadeIn(tick, scale=1.4), Indicate(bnc, color=OK_C_), run_time=0.6)
            self.play(grp.animate.scale(0.6).move_to([WX + 0.2, DY[0] + 0.45, 0]).set_opacity(0), run_time=0.7)
            self.play(Flash(doors[0], color=OK_C_, flash_radius=0.4), FadeOut(tick), run_time=0.5)
            self.remove(grp)
            vo.wait_until("It checks them on")
            self.play(Indicate(doors[0], color=S.WHITE, scale_factor=1.4), Indicate(doors[1], color=S.WHITE,
                                                                                    scale_factor=1.4), run_time=0.9)
            self.play(Indicate(ws_row[0], color=QUESTION_C), Indicate(ask_row[0], color=QUESTION_C), run_time=0.8)
            self.wait(vo.remaining())

        stage = VGroup(lap, lap_lab, wdoor, sign, stranger, str_lab, web, nologin, doors, ws_row, ask_row, open_row,
                       browser, t_ok, t_ok_lab, t_bad, bnc, f2)

        # 6 ---------------------------------------------------------------- MEASURED: two 403s
        evil = tab("https://evil.example", ERR_C).move_to([-4.6, 2.6, 0])
        bn2 = the_bouncer(0.8).move_to([0.0, 2.45, 0])
        wd2 = VGroup(sdoor(h=0.56), sans("web", 20, CONTAINER_C))
        wd2[1].next_to(wd2[0], RIGHT, buff=0.12)
        wd2.move_to([4.4, 2.6, 0])
        left = panel(["POST /api/ask HTTP/1.1", "Origin: https://evil.example",
                      "HTTP/1.1 403 Forbidden", '{"error":"forbidden_origin",', ' "message":"Open the application',
                      '  at http://localhost:8765."}'], header="TYPED QUESTION",
                     colors={1: ERR_C, 2: ERR_C}).move_to([-3.25, -0.2, 0])
        right = panel(["GET /ws/voice HTTP/1.1", "Upgrade: websocket", "Origin: https://evil.example",
                       "HTTP/1.1 403 Forbidden", "no 101: no WebSocket", 'log: "WebSocket /ws/voice" 403'],
                      header="WEBSOCKET HANDSHAKE", colors={2: ERR_C, 3: ERR_C, 4: S.GREY, 5: S.GREY}
                      ).move_to([3.25, -0.2, 0])
        meas = source_tag("measured", "scratch run, outside Docker").move_to([0, -1.95, 0])
        errata = VGroup(chip("server.py:222 · ws.close(code=1008, …)", S.GREY, size=20, fill=0.06),
                        serif("errata: on the wire it is HTTP 403 at the handshake (capture L7)", 22, ERR_C)
                        ).arrange(DOWN, buff=0.12).move_to([0, -2.9, 0])
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(stage), FadeOut(allowed), FadeOut(mdn), run_time=0.6)
            self.play(FadeIn(evil), FadeIn(bn2), FadeIn(wd2), run_time=0.6)
            vo.wait_until("A typed question")
            for k, (p, cut) in enumerate(((left, 2), (right, 3))):
                if k == 1:
                    vo.wait_until("A WebSocket from")
                env = sticker_env("evil.example", bad=True)
                env.next_to(evil, DOWN, buff=0.15).align_to(evil, LEFT)
                self.play(FadeIn(env, scale=0.6), FadeIn(p[0]),
                          FadeIn(VGroup(*p.rows[:cut])), FadeIn(p[1][0]), run_time=0.5)
                self.play(env.animate.next_to(bn2, LEFT, buff=0.15).set_y(env.get_y()), run_time=0.6)
                b = badge("403").next_to(bn2, RIGHT, buff=0.2)
                self.play(FadeIn(b, scale=1.5), Indicate(bn2, color=ERR_C), run_time=0.5)
                self.play(env.animate.move_to(evil.get_bottom() + DOWN * 0.5).set_opacity(0.3), run_time=0.6)
                self.play(FadeOut(env), FadeOut(b), FadeIn(VGroup(*p.rows[cut:])), run_time=0.5)
            self.play(FadeIn(meas), run_time=0.4)
            vo.wait_until("The code asks")
            self.play(FadeIn(errata[0], shift=UP * 0.1), run_time=0.6)
            vo.wait_until("uvicorn turns that")
            self.play(FadeIn(errata[1], shift=UP * 0.1), Indicate(right.rows[3], color=ERR_C), run_time=0.8)
            self.wait(vo.remaining())

        # 7 ---------------------------------------------------------------- why not CORS
        grep = VGroup(source_tag("measured"), serif("no CORS middleware anywhere in", 24), mono("src/", 22)
                      ).arrange(RIGHT, buff=0.15).move_to([0, 2.75, 0])
        pg = chip("page from evil.example", ERR_C, size=20, mono_font=False, fill=0.1).move_to([-4.6, 1.2, 0])
        sv = chip("web · server", CONTAINER_C, size=22, mono_font=False, fill=0.1).move_to([4.6, 1.2, 0])
        GX = -2.2
        gate = DashedVMobject(Line([GX, 1.72, 0], [GX, 0.55, 0], color=S.WHITE, stroke_width=4), num_dashes=10)
        gate_lab = VGroup(sans("CORS GATE", 20, S.WHITE), serif("may the page read it?", 20, S.GREY)
                          ).arrange(DOWN, buff=0.04).move_to([GX, 2.08, 0])
        req_a = Arrow(pg.get_right() + UP * 0.2, sv.get_left() + UP * 0.2, buff=0.1, color=DOOR_C, stroke_width=3)
        arrived = serif("the request arrived", 20, OK_C_).next_to(req_a, UP, buff=0.06).shift(RIGHT * 1.6)
        rep_a = Arrow(sv.get_left() + DOWN * 0.2, [GX + 0.08, 1.0, 0], buff=0.1, color=S.GREY, stroke_width=3)
        blocked = serif("reading the reply is blocked", 20, ERR_C).next_to(rep_a, DOWN, buff=0.08).shift(RIGHT * 0.7)
        WSY = -0.65
        ws_l = VGroup(Line([pg.get_x(), 0.9, 0], [pg.get_x(), WSY, 0]), Line([pg.get_x(), WSY, 0], [sv.get_x(), WSY, 0]),
                      Line([sv.get_x(), WSY, 0], [sv.get_x(), 0.9, 0])).set_stroke(DOOR_C, 3)
        ws_lab = serif("WebSocket: not covered by CORS at all", 22, DOOR_C).move_to([-0.6, WSY - 0.3, 0])
        mdn2 = inferred("MDN CORS").next_to(ws_lab, RIGHT, buff=0.3)
        stamps = VGroup(stamp("9b258df · 10-19", "Marco", "WebSocket check"),
                        stamp("02e0efc · 11-23", "Marco", "/api/ask")).arrange(DOWN, buff=0.12).move_to([0, -2.25, 0])
        crs = course("AC215 L18 · 27:55 CORS and the preflight", size=20).move_to([0, -3.2, 0])
        purpose = serif("The team checks Origin itself, on purpose.", 26, QUESTION_C).move_to([0, -1.45, 0])
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(evil, bn2, wd2, left, right, meas, errata)), run_time=0.6)
            self.play(FadeIn(pg), FadeIn(sv), run_time=0.5)
            vo.wait_until("CORS is the browser's")
            self.play(Create(gate), FadeIn(gate_lab), run_time=0.7)
            vo.wait_until("It doesn't stop")
            self.play(GrowArrow(req_a), run_time=0.7)
            self.play(FadeIn(arrived), Flash(sv, color=OK_C_, flash_radius=0.5), run_time=0.5)
            self.play(GrowArrow(rep_a), run_time=0.6)
            self.play(FadeIn(blocked), run_time=0.4)
            vo.wait_until("and it doesn't cover")
            self.play(Create(ws_l), run_time=0.9)
            self.play(FadeIn(ws_lab), FadeIn(mdn2), run_time=0.5)
            vo.wait_until("There is no CORS")
            self.play(FadeIn(grep, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("The team checks")
            self.play(FadeIn(purpose), run_time=0.5)
            vo.wait_until("Marco added")
            self.play(FadeIn(stamps[0], shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("and the same rule")
            self.play(FadeIn(stamps[1], shift=DOWN * 0.1), FadeIn(crs), run_time=0.6)
            self.wait(vo.remaining())

        # 8 ---------------------------------------------------------------- M3: the key reader, /health open
        m3 = DashedVMobject(RoundedRectangle(width=12.4, height=4.2, corner_radius=0.2, stroke_color=AWS_C_,
                                             stroke_width=2), num_dashes=90).move_to([0, 0.75, 0])
        m3_lab = VGroup(sans("M3 · AWS", 20, AWS_C_), chip("the cloud copy, deleted 11-26", S.GREY, size=20,
                                                          mono_font=False, fill=0.05)
                        ).arrange(RIGHT, buff=0.25).next_to(m3.get_corner(UL), DR, buff=0.15)
        rb = retrieve_box(width=3.0, height=2.2, sub=None).move_to([4.4, 0.35, 0])
        RX = rb.frame.get_left()[0]
        kd = sdoor().move_to([RX, 0.95, 0])
        hd = sdoor(S.GREY, guarded=False).move_to([RX, -0.35, 0])
        reader = VGroup(RoundedRectangle(width=0.5, height=0.36, corner_radius=0.05, stroke_color=S.WHITE,
                                         stroke_width=2).set_fill(S.WHITE, 0.2),
                        mono("x-api-key", 20, S.WHITE))
        reader[1].next_to(reader[0], UP, buff=0.06)
        reader.next_to(kd, LEFT, buff=0.15)
        hlab = mono("/health · open", 20, S.GREY).next_to(hd, LEFT, buff=0.15)
        rlab = mono("/retrieve", 20, DOOR_C).next_to(reader, LEFT, buff=0.2)
        lb = aws("aws", "load balancer", None, width=3.3).move_to([-3.8, -0.35, 0])
        caller = chip("a program with the key", S.WHITE, size=20, mono_font=False, fill=0.08).move_to([-3.8, 1.25, 0])
        progs = serif("callers are programs, not pages: no Origin check", 24).move_to([0, -2.25, 0])
        apim = chip("src/retrieve/API.md:20-24 · keyless: GET /, GET /health, /docs", S.GREY, size=20, fill=0.06)
        apim.move_to([0, -2.95, 0])
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(VGroup(pg, sv, gate, gate_lab, req_a, arrived, rep_a, blocked, ws_l, ws_lab, mdn2, grep,
                                     purpose, stamps, crs)), run_time=0.6)
            self.play(Create(m3), FadeIn(m3_lab), FadeIn(rb), FadeIn(kd), FadeIn(hd), run_time=0.9)
            vo.wait_until("because its callers")
            self.play(FadeIn(progs, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("its guard was")
            self.play(FadeIn(reader, shift=RIGHT * 0.1), FadeIn(rlab), FadeIn(caller), run_time=0.7)
            k = VGroup(envelope_glyph(width=0.36), mono("key", 20, QUESTION_C)).arrange(RIGHT, buff=0.06)
            k.move_to(caller.get_right() + RIGHT * 0.4).set_z_index(8)
            self.play(FadeIn(k), run_time=0.2)
            self.play(k.animate.move_to(reader[0].get_left() + LEFT * 0.5), run_time=0.9)
            self.play(Indicate(reader, color=OK_C_), Flash(kd, color=OK_C_, flash_radius=0.35), FadeOut(k), run_time=0.6)
            vo.wait_until("One door stayed open")
            self.play(FadeIn(lb), FadeIn(hlab), run_time=0.6)
            for _ in range(2):
                kn = envelope_glyph(width=0.3).move_to(lb.frame.get_right() + RIGHT * 0.2).set_z_index(8)
                self.play(FadeIn(kn), kn.animate.move_to(hd.get_left() + LEFT * 0.2), run_time=0.6)
                self.play(Flash(hd, color=OK_C_, flash_radius=0.3), FadeOut(kn), run_time=0.4)
            self.play(FadeIn(apim), run_time=0.4)
            self.wait(vo.remaining())

        # 9 ---------------------------------------------------------------- quick check q9
        qc9 = quick_check("Why must /health stay keyless?", width=8, size=26).move_to([0, -2.6, 0])
        ans9 = answer_card("Callers without a key (Compose every 5 s; the M3 load balancer).\nAnd it touches no AWS.",
                           width=12.4, size=24)
        refs = VGroup(chip("docker-compose.yml:105-109", S.GREY, size=20, fill=0.06),
                      chip("express-service.json:6", S.GREY, size=20, fill=0.06),
                      course("AC215 L18 · 11:16 alive vs ready", size=20)).arrange(RIGHT, buff=0.25)
        refs[2].next_to(VGroup(refs[0], refs[1]), DOWN, buff=0.1)
        refs[2].set_x(0)
        a9 = VGroup(ans9, refs).arrange(DOWN, buff=0.12).move_to([0, -2.55, 0])
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(progs), FadeOut(apim), FadeIn(qc9, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Its callers are machines")
            self.play(FadeOut(qc9), FadeIn(ans9), run_time=0.7)
            vo.wait_until("Compose's health check")
            self.play(FadeIn(refs[0]), run_time=0.4)
            vo.wait_until("the load balancer")
            self.play(FadeIn(refs[1]), Indicate(lb, color=QUESTION_C), run_time=0.7)
            vo.wait_until("And it touches no AWS")
            self.play(FadeIn(refs[2]), run_time=0.4)
            self.wait(vo.remaining())

        # 10 --------------------------------------------------------------- curl forges Origin
        term = mac_terminal([f"{PROMPT} curl -H 'Origin: http://localhost:8765' \\",
                             "    -X POST http://localhost:8765/api/ask …"], size=22)
        if term.width > 12.4:
            term.scale_to_fit_width(12.4)
        term.move_to([0, 0.6, 0])
        forged = chip("a forged sticker", ERR_C, size=22, mono_font=False, fill=0.12).move_to([0, -1.2, 0])
        with self.voiceover(SAY[9]) as vo:
            self.play(FadeOut(VGroup(m3, m3_lab, rb, kd, hd, reader, rlab, hlab, lb, caller, a9)), run_time=0.6)
            vo.wait_until("Curl can write")
            self.play(FadeIn(term, shift=UP * 0.1), run_time=0.7)
            row = term.rows[0]
            hl = SurroundingRectangle(row, color=ERR_C, buff=0.06).stretch_to_fit_width(row.width * 0.62)
            hl.align_to(row, RIGHT).shift(RIGHT * 0.06)
            self.play(Create(hl), FadeIn(forged, shift=UP * 0.1), run_time=0.7)
            self.wait(vo.remaining())

        veil = Rectangle(width=13.2, height=7.2, stroke_width=0).set_fill(S.BG, 0.85)
        self.play(FadeIn(veil), run_time=0.5)
        card = pause_and_ponder(self, "curl can forge any Origin.\nIs the Origin check pointless?", seconds=8, width=10)

        # 11 --------------------------------------------------------------- answer: both rings
        bad_env = sticker_env("https://evil.example", bad=True)
        curl_user = VGroup(person_glyph(S.GREY, 0.8), sans("curl user", 20, S.GREY)).arrange(DOWN, buff=0.06)
        curl_user.move_to([-3.4, -1.35, 0])
        with self.voiceover(SAY[10]) as vo:
            self.play(FadeOut(card), FadeOut(veil), FadeOut(term), FadeOut(hl), FadeOut(forged), run_time=0.6)
            self.play(FadeIn(stage), run_time=0.8)
            vo.wait_until("It stops other browser tabs")
            bad_env.move_to(t_bad.get_bottom() + DOWN * 0.35)
            self.play(FadeIn(bad_env, scale=0.6), run_time=0.3)
            self.play(bad_env.animate.move_to(bnc.get_left() + LEFT * 0.2 + DOWN * 0.2), run_time=0.8)
            b = badge("403").next_to(bnc, UP, buff=0.1)
            self.play(FadeIn(b, scale=1.5), Indicate(bnc, color=ERR_C), bad_env.animate.set_opacity(0.3), run_time=0.6)
            self.play(Indicate(f2, color=S.WHITE), run_time=0.6)
            vo.wait_until("Someone running curl")
            self.play(FadeOut(bad_env), FadeOut(b), FadeIn(curl_user, shift=UP * 0.1), run_time=0.6)
            inside = serif("already inside fence 1", 22, S.GREY).next_to(curl_user, RIGHT, buff=0.2)
            self.play(FadeIn(inside), run_time=0.5)
            vo.wait_until("and fence one already")
            self.play(lap.animate.set_stroke(DOOR_C), Indicate(sign, color=S.WHITE), run_time=0.8)
            k = envelope_glyph(width=0.32).move_to(stranger.get_right() + RIGHT * 0.15).set_z_index(8)
            self.play(FadeIn(k), k.animate.move_to([LX - 0.25, 0.55, 0]), run_time=0.5)
            self.play(k.animate.move_to(stranger.get_right() + RIGHT * 0.15).set_color(ERR_C),
                      Flash([LX, 0.55, 0], color=ERR_C, flash_radius=0.35), run_time=0.5)
            self.play(FadeOut(k), run_time=0.2)
            self.wait(vo.remaining())
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
