"""S06 · The knock on /health (Receptionist, knocks).

1. A robot arm on the desk knocks on the task's /health door on a metronome; each knock drops a GREY uvicorn log
   line into a tray (MEASURED format, uvicorn 0.54.0). Chip "healthCheckPath": "/health" (express-service.json:7).
2. The tray fills fast: 14,566 lines · 8 lookups (TEAM NOTES, monitoring.md:231-232) over ≈ 18 h → ≈ 13 a minute
   (MEASURED arithmetic); PURPLE "mostly knocks"; then one arm per load-balancer node (PURPLE, settle at M5).
3. The birth timeline (23:09:43 steady) + a RED 30-second band: the row stays GREEN, the visitor gets the desk's HTML
   503 (TEAM NOTES), PURPLE on the rule; then our JSON. HTML 503 (desk) vs JSON 503 (us).
4. app.py:91-99 (reflowed), "# ok stays true without the model" lit, the reranker health circled. Course tag
   AC215 L18 · 11:16. PONDER P2.
5. Answer: a GOLD meter ticks per knock if /health called Bedrock; Bedrock flickers RED, knocks fail, the row goes
   RED, a visitor gets the HTML 503, ECS swaps the box. Card: test this box, not its dependencies.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, BIRTH, ERR_C, GUESS_C, HEALTH_LOG, HTML_503, LIB_C, LOG_LINES, LOOKUPS,
                    MONEY_C, NARRATION, OK_C, PORT_C, PRIVATE_IP, QUESTION_C, SERVICE_MIN, STOPS, aws_box,
                    chip, dashed_outline, door, evidence_tag, inferred, mark_bad, mark_ok, mono, pause_and_ponder,
                    sans, serif, status_badge, strike, svc, text_panel)

SAY = NARRATION["S06"]
ROW_C = {"initial": S.GREY, "healthy": OK_C, "draining": "#F5A623", "unhealthy": ERR_C}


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


def desk_box(width: float = 2.8, height: float = 1.0) -> VGroup:
    return aws_box("load balancer", None, width=width, height=height, name_size=22, tag_size=20)


def task_box(width: float = 1.9, height: float = 1.0, name: str = "retrieve") -> VGroup:
    box = svc(name, None, width=width, height=height)
    out = dashed_outline(box, AWS_BOX_C, buff=0.22)
    lab = sans("the machine AWS rents", 20, AWS_BOX_C).next_to(out, UP, buff=0.06)
    g = VGroup(out, box, lab)
    g.box, g.outline, g.label = box, out, lab
    return g


def board(rows: list[tuple[str, str]], width: float = 4.2, size: float = 20) -> VGroup:
    lines = []
    for lab, state in rows:
        light = Dot(radius=0.1, color=ROW_C[state])
        lines.append(VGroup(light, mono(lab, size, S.WHITE)).arrange(RIGHT, buff=0.18))
    body = VGroup(sans("clipboard · target group", size, AWS_BOX_C), *lines).arrange(DOWN, buff=0.18,
                                                                                    aligned_edge=LEFT)
    bd = RoundedRectangle(width=max(width, body.width + 0.4), height=body.height + 0.45, corner_radius=0.08,
                          stroke_color=AWS_BOX_C, stroke_width=2.5).set_fill(AWS_BOX_C, 0.06)
    body.move_to(bd)
    clip = RoundedRectangle(width=0.7, height=0.16, corner_radius=0.04, stroke_width=0).set_fill(AWS_BOX_C, 1)
    clip.next_to(bd, UP, buff=-0.08)
    g = VGroup(bd, body, clip)
    g.rows, g.board = lines, bd
    return g


class Arm(VGroup):
    """A robot arm: a fixed upper arm from `base` to `elbow`, a forearm that follows the fist (redrawn)."""

    def __init__(self, base, elbow, fist_at, color=S.GREY, **kw):
        super().__init__(**kw)
        self.base_dot = Dot(base, radius=0.09, color=color)
        self.upper = Line(base, elbow, color=color, stroke_width=6)
        self.elbow = Dot(elbow, radius=0.08, color=color)
        self.fist = RoundedRectangle(width=0.26, height=0.26, corner_radius=0.06, stroke_color=color,
                                     stroke_width=3).set_fill(color, 0.6).move_to(fist_at)
        self.fore = always_redraw(lambda: Line(self.elbow.get_center(), self.fist.get_center(), color=color,
                                               stroke_width=5))
        self.add(self.upper, self.fore, self.base_dot, self.elbow, self.fist)


def knock_ring(at) -> VGroup:
    return VGroup(*[Arc(radius=r, start_angle=-0.7, angle=1.4, color=S.WHITE, stroke_width=2).move_arc_center_to(at)
                    for r in (0.15, 0.28)])


def html_page(width: float = 4.6, size: float = 20) -> VGroup:
    """The desk's own error page: HTML, not JSON (README.md:437)."""
    lines = VGroup(mono("<html> … <title>", size, S.GREY), mono("503 Service Temporarily", size, ERR_C),
                   mono("Unavailable", size, ERR_C), mono("</title> …", size, S.GREY)
                   ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    r = RoundedRectangle(width=max(width, lines.width + 0.4), height=lines.height + 0.35, corner_radius=0.08,
                         stroke_color=ERR_C, stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
    lines.move_to(r)
    return VGroup(r, lines)


def meter(reading: str = "$0.00", sub: str = "≈ 13 knocks a minute, all day") -> VGroup:
    disp = RoundedRectangle(width=2.8, height=0.8, corner_radius=0.1, stroke_color=MONEY_C,
                            stroke_width=3).set_fill(S.GREY_DARKER, 1)
    rd = mono(reading, 30, MONEY_C).move_to(disp)
    head = sans("BEDROCK METER", 20, MONEY_C).next_to(disp, UP, buff=0.08).align_to(disp, LEFT)
    sb = serif(sub, 20, S.GREY).next_to(disp, DOWN, buff=0.08)
    g = VGroup(disp, rd, head, sb)
    g.display, g.reading = disp, rd
    return g


class KnockOnHealth(VoiceScene):
    def knock(self, arm: Arm, door_mob, extra=(), run_time: float = 0.5):
        """One knock: the fist taps the door, two rings flash, `extra` animations run alongside."""
        hit = door_mob.frame.get_left() + LEFT * 0.16
        back = arm.fist.get_center()
        ring = knock_ring(door_mob.frame.get_left())
        self.play(arm.fist.animate.move_to(hit), *extra, run_time=run_time * 0.45, rate_func=rush_into)
        self.play(arm.fist.animate.move_to(back), FadeIn(ring, rate_func=there_and_back),
                  run_time=run_time * 0.55, rate_func=rush_from)
        self.remove(ring)

    def construct(self):
        # 1 ---------------------------------------------------------------- the robot arm knocks on /health
        with self.voiceover(SAY[0]) as vo:
            tr = trk("clipboard")
            desk = desk_box().move_to([-4.9, 1.2, 0])
            task = task_box().move_to([4.6, 1.2, 0])
            dh = door("/health", height=0.8).next_to(task.outline, LEFT, buff=0.04).align_to(task.box.frame, DOWN)
            base = desk.frame.get_right() + DOWN * 0.1
            arm = Arm(base, [-1.6, 2.1, 0], dh.frame.get_left() + LEFT * 1.0)
            self.play(FadeIn(tr), FadeIn(desk), FadeIn(task), FadeIn(dh), run_time=0.8)
            vo.wait_until("It knocks")
            self.play(Create(arm.upper), FadeIn(arm.base_dot), FadeIn(arm.elbow), FadeIn(arm.fist), run_time=0.6)
            self.add(arm.fore)
            self.knock(arm, dh)
            vo.wait_until("on the path we gave it")
            code = VGroup(mono('"healthCheckPath": "/health"', 22, S.WHITE),
                          VGroup(mono("express-service.json:7", 20, S.GREY), evidence_tag("code")
                                 ).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            code.move_to([-0.8, 0.0, 0])
            code[0][-8:-1].set_color(PORT_C)
            self.play(FadeIn(code, shift=UP * 0.1), Indicate(dh, color=PORT_C), run_time=0.8)
            self.knock(arm, dh)
            vo.wait_until("Each knock our server answers")
            tray = RoundedRectangle(width=11.6, height=1.85, corner_radius=0.1, stroke_color=S.GREY_DARK,
                                    stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to([0, -2.35, 0])
            tlab = VGroup(sans("our server's log", 20, S.GREY), evidence_tag("measured"),
                          serif("format from uvicorn 0.54.0, run locally", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.2).next_to(tray, UP, buff=0.1).align_to(tray, LEFT)
            self.play(FadeIn(tray), FadeIn(tlab), run_time=0.5)
            logs = VGroup()
            slots = [tray.get_top()[1] - 0.35 - 0.38 * k for k in range(4)]

            def drop_line():
                ln = mono(HEALTH_LOG, 20, S.GREY).move_to(dh.get_center())
                ln.set_opacity(0)
                anims = []
                if len(logs) == 4:
                    old = logs[0]
                    logs.remove(old)
                    anims.append(FadeOut(old, shift=UP * 0.2))
                    for k, m in enumerate(logs):
                        anims.append(m.animate.move_to([tray.get_left()[0] + 0.3 + m.width / 2, slots[k], 0]))
                target = [tray.get_left()[0] + 0.3 + ln.width / 2, slots[len(logs)], 0]
                logs.add(ln)
                anims.append(ln.animate.set_opacity(1).move_to(target))
                return anims

            n = 0
            while vo.remaining() > 1.4 and n < 4:
                self.knock(arm, dh, extra=drop_line(), run_time=0.9)
                self.wait(0.15)
                n += 1
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- 14,566 lines, mostly knocks
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(code), run_time=0.3)
            for _ in range(4):
                self.knock(arm, dh, extra=drop_line(), run_time=0.45)
            fill = Rectangle(width=11.6, height=1.85, stroke_width=0).set_fill(S.GREY, 0.0).move_to(tray)
            self.add(fill)
            self.play(fill.animate.set_fill(S.GREY, 0.25), run_time=0.6)
            self.play(FadeOut(VGroup(tray, tlab, logs, fill)), run_time=0.4)
            r1 = VGroup(mono(f"{LOG_LINES:,} log lines", 26, S.WHITE), mono(f"· {LOOKUPS} lookups", 26, QUESTION_C),
                        evidence_tag("notes")).arrange(RIGHT, buff=0.25)
            r2 = serif("a 24-hour search, but the service existed ≈ 18 hours", 22, S.GREY)
            r3 = VGroup(mono(f"{LOG_LINES:,} ÷ {SERVICE_MIN:,} min ≈ 13 lines a minute", 24, S.WHITE),
                        evidence_tag("measured")).arrange(RIGHT, buff=0.25)
            r4 = inferred("mostly knocks", size=20)
            stack = VGroup(r1, r2, r3, r4).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, -1.75, 0])
            self.play(FadeIn(r1, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("in the eighteen hours")
            self.play(FadeIn(r2), run_time=0.5)
            vo.wait_until("That's about thirteen")
            self.play(FadeIn(r3, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Most of them are probably knocks")
            self.play(FadeIn(r4), run_time=0.4)
            self.knock(arm, dh, run_time=0.4)
            vo.wait_until("each node of the load balancer")
            # one knocker per node
            nodes = VGroup(*[VGroup(RoundedRectangle(width=1.9, height=0.5, corner_radius=0.08,
                                                     stroke_color=AWS_BOX_C, stroke_width=2.5
                                                     ).set_fill(AWS_BOX_C, 0.08),
                                    sans(f"node {k + 1}", 20, AWS_BOX_C)) for k in range(3)])
            for nd in nodes:
                nd[1].move_to(nd[0])
            nodes.arrange(DOWN, buff=0.18).move_to([-5.2, 1.2, 0])
            ntitle = sans("load balancer", 20, AWS_BOX_C).next_to(nodes, UP, buff=0.08)
            self.remove(arm.fore)
            self.play(FadeOut(VGroup(arm, desk)), FadeIn(nodes), FadeIn(ntitle), run_time=0.6)
            tip = dh.frame.get_left()
            arms = VGroup()
            for k, nd in enumerate(nodes):
                a = nd[0].get_right()
                end = tip + LEFT * 0.25 + UP * (0.18 * (1 - k))
                arms.add(VGroup(Line(a, end, color=S.GREY, stroke_width=4),
                                Square(0.2, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY, 0.6).move_to(end)))
            self.play(LaggedStart(*[Create(a[0]) for a in arms], lag_ratio=0.2),
                      LaggedStart(*[FadeIn(a[1]) for a in arms], lag_ratio=0.2), run_time=0.8)
            ntag = VGroup(inferred("one knocker per node", size=20),
                          serif("settle at M5: describe-target-groups, dig", 20, GUESS_C)).arrange(RIGHT, buff=0.2)
            ntag.move_to([0, -3.3, 0])
            self.play(FadeIn(ntag), run_time=0.4)
            for k in [0, 2, 1, 0, 2]:
                if vo.remaining() < 0.8:
                    break
                f = arms[k][1]
                self.play(f.animate(rate_func=there_and_back).shift((tip - f.get_center()) * 0.6 + RIGHT * 0.05),
                          run_time=0.45)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- two 503s
        with self.voiceover(SAY[2]) as vo:
            self.play(*[FadeOut(m) for m in list(self.mobjects) if m is not tr], run_time=0.5)
            xs = [-5.3, -2.9, -0.5, 1.9]
            y0 = 2.0
            base = Line([-5.9, y0, 0], [4.6, y0, 0], color=S.GREY, stroke_width=2.5)
            short = ["service created", "task started", "on the clipboard", "steady state"]
            ticks = VGroup(*[VGroup(Line([x, y0 - 0.1, 0], [x, y0 + 0.1, 0], color=S.GREY, stroke_width=2.5),
                                    mono(t, 20, S.WHITE).move_to([x, y0 + 0.32, 0]),
                                    serif(s, 20, S.GREY).move_to([x, y0 - 0.32, 0]))
                             for x, (t, _), s in zip(xs, BIRTH, short)])
            band = Rectangle(width=2.0, height=0.32, stroke_width=0).set_fill(ERR_C, 0.6)
            band.move_to([xs[3] + 0.55 + 1.0, y0, 0])
            band_lab = serif("30 s of\nHTML 503", 20, ERR_C).next_to(band, RIGHT, buff=0.15)
            utc = VGroup(sans("UTC · Nov 11 · from E8", 20, S.GREY), evidence_tag("notes")).arrange(RIGHT, buff=0.2)
            utc.move_to([0, y0 - 0.8, 0])
            self.play(Create(base), LaggedStart(*[FadeIn(t) for t in ticks], lag_ratio=0.2), FadeIn(utc),
                      run_time=1.0)
            self.play(FadeIn(band), FadeIn(band_lab), run_time=0.5)

            vis = VGroup(Circle(radius=0.2, stroke_color=S.WHITE, stroke_width=2.5),
                         sans("visitor", 20, S.WHITE))
            vis[1].next_to(vis[0], DOWN, buff=0.06)
            vis.move_to([-5.8, -0.2, 0])
            dsk = desk_box(2.8, 0.9).move_to([-2.4, -0.15, 0])
            rule = VGroup(sans("route for our name", 20, GUESS_C),
                          serif("probably the listener rule or DNS settling", 20, GUESS_C)
                          ).arrange(DOWN, buff=0.05).next_to(dsk, DOWN, buff=0.15)
            cbd = board([(f"task {PRIVATE_IP}:8080", "healthy")]).move_to([3.7, -0.15, 0])
            self.play(FadeIn(vis), FadeIn(dsk), FadeIn(cbd), run_time=0.6)
            tok = Dot(radius=0.09, color=QUESTION_C).move_to(vis[0].get_right()).set_z_index(6)
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(dsk.frame.get_left()), run_time=0.6)
            page = html_page().move_to([-4.0, -2.45, 0])
            self.play(tok.animate.move_to(vis[0].get_bottom()), FadeIn(page, shift=DOWN * 0.2), run_time=0.7)
            self.remove(tok)
            vo.wait_until("The worker was fine")
            okm = mark_ok(0.3).next_to(cbd.board, DOWN, buff=0.15)
            self.play(Indicate(cbd.rows[0], color=OK_C), FadeIn(okm), run_time=0.8)
            vo.wait_until("The desk's route")
            self.play(FadeIn(rule, shift=UP * 0.1), Indicate(dsk.frame, color=GUESS_C), run_time=0.7)
            tok2 = Dot(radius=0.09, color=QUESTION_C).move_to(vis[0].get_right()).set_z_index(6)
            self.play(FadeIn(tok2), run_time=0.2)
            self.play(tok2.animate.move_to(cbd.rows[0][0].get_center()), run_time=0.8)
            jsn = chip('our JSON: {"ok": true, …}', S.WHITE, size=20).move_to([2.6, -2.45, 0])
            self.play(FadeOut(tok2), FadeIn(jsn, shift=DOWN * 0.1), run_time=0.6)

            vo.wait_until("Rule of thumb")
            self.play(FadeOut(VGroup(vis, dsk, rule, cbd, okm, page, jsn, base, ticks, band, band_lab, utc)),
                      run_time=0.5)
            left = VGroup(sans("from the desk", 22, ERR_C), html_page(4.4)).arrange(DOWN, buff=0.15)
            jl = ['{"error":', '  "knowledge_base_unavailable",', ' "message":', '  "The knowledge base is',
                  '   not available."}']
            right_p = indent_fix(text_panel(jl, size=20, t2c={"knowledge_base_unavailable": ERR_C}), jl, 20)
            right = VGroup(sans("from us", 22, S.BLUE), right_p).arrange(DOWN, buff=0.15)
            pair = VGroup(left, right).arrange(RIGHT, buff=0.8, aligned_edge=UP).move_to([0, 0.3, 0])
            badges = VGroup(status_badge(503, "HTML", size=24), status_badge(503, "JSON", size=24))
            badges[0].next_to(left, DOWN, buff=0.2)
            badges[1].next_to(right, DOWN, buff=0.2)
            e1 = VGroup(sans("see", 20, S.GREY), chip("E1", S.GREY, size=20)).arrange(RIGHT, buff=0.12)
            e1.move_to([0, -2.9, 0])
            self.play(FadeIn(left, shift=RIGHT * 0.2), FadeIn(badges[0]), run_time=0.6)
            vo.wait_until("and a JSON five oh three")
            self.play(FadeIn(right, shift=LEFT * 0.2), FadeIn(badges[1]), FadeIn(e1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- our /health is humble
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(m) for m in list(self.mobjects) if m is not tr], run_time=0.5)
            src = ['@app.get("/health")',
                   'def health() -> dict:',
                   '    mode = configured_rerank_mode()',
                   '    if mode == "none": …',
                   '    body: dict = {"ok": True, "rerank_mode": mode}',
                   '    if mode == "cross_encoder":',
                   '        # ok stays true without the model:',
                   "        # lookups still answer, in Bedrock's order",
                   '        body["reranker"] = (cross_encoder_reranker',
                   '            .process_reranker().health())',
                   '    return body']
            panel = indent_fix(text_panel(src, size=20, colors={6: QUESTION_C, 7: QUESTION_C},
                                          t2c={"/health": PORT_C, '"ok": True': OK_C}), src, 20)
            panel.move_to([-1.85, 0.0, 0])
            ptag = VGroup(mono("app.py:91-99", 20, S.GREY), evidence_tag("code"),
                          serif("line breaks ours", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            ptag.next_to(panel, UP, buff=0.1).align_to(panel, LEFT)
            self.play(FadeIn(panel, shift=UP * 0.1), FadeIn(ptag), run_time=0.8)
            vo.wait_until("It never calls AWS")
            noaws = VGroup(mark_ok(0.26), serif("no AWS call\nin here", 22, OK_C)).arrange(RIGHT, buff=0.15)
            noaws.move_to([4.9, 1.3, 0])
            self.play(FadeIn(noaws, shift=LEFT * 0.1), run_time=0.5)
            vo.wait_until("it stays OK even without the model")
            hl = SurroundingRectangle(VGroup(panel.rows[6], panel.rows[7]), buff=0.06, color=QUESTION_C,
                                      corner_radius=0.05)
            self.play(Create(hl), run_time=0.6)
            vo.wait_until("The reranker's loaded flag")
            circ = SurroundingRectangle(VGroup(panel.rows[8], panel.rows[9]), buff=0.06, color=LIB_C,
                                        corner_radius=0.05)
            loaded = VGroup(mono('"reranker":', 20, LIB_C), mono('  {"loaded": true}', 20, S.WHITE),
                            mono('  or false', 20, S.WHITE)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            loaded.move_to([4.9, -0.6, 0])
            ln = Line(circ.get_right(), loaded.get_left() + LEFT * 0.08, color=LIB_C, stroke_width=2)
            self.play(Create(circ), Create(ln), FadeIn(loaded), run_time=0.8)
            ct = VGroup(RoundedRectangle(width=1, height=1, corner_radius=0.08, stroke_color=S.GREY,
                                         stroke_width=1.2),
                        sans("Course version: AC215 L18 · 11:16 · alive, then ready", 20, S.GREY))
            ct[0].stretch_to_fit_width(ct[1].width + 0.3).stretch_to_fit_height(ct[1].height + 0.2).move_to(ct[1])
            ct.move_to([0, -3.1, 0])
            self.play(FadeIn(ct), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.5)
        card = pause_and_ponder(self, "Suppose /health checked Bedrock.\nWhat happens to the bill, and to the\n"
                                      "service when Bedrock has a bad minute?", seconds=8)

        # 5 ---------------------------------------------------------------- answer: the bill, and the swap
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(card), run_time=0.4)
            tr = trk("clipboard")
            desk = desk_box().move_to([-4.9, 1.3, 0])
            task = task_box().move_to([0.6, 1.25, 0])
            dh = door("/health", height=0.8).next_to(task.outline, LEFT, buff=0.04).align_to(task.box.frame, DOWN)
            bed = aws_box("Bedrock", None, width=2.2, height=1.0, name_size=24, tag_size=20).move_to([5.3, 1.25, 0])
            dep = DashedLine(task.outline.get_right(), bed.frame.get_left(), color=S.GREY, stroke_width=2.5)
            dep_lab = serif("if /health called it", 20, S.GREY).next_to(dep, DOWN, buff=0.1)
            arm = Arm(desk.frame.get_right() + DOWN * 0.1, [-2.6, 2.1, 0], dh.frame.get_left() + LEFT * 0.9)
            m = meter().move_to([-4.2, -1.55, 0])
            cbd = board([(f"task {PRIVATE_IP}:8080", "healthy")]).move_to([4.1, -1.45, 0])
            self.play(FadeIn(tr), FadeIn(desk), FadeIn(task), FadeIn(dh), FadeIn(bed), Create(dep), FadeIn(dep_lab),
                      FadeIn(arm), FadeIn(m), FadeIn(cbd), run_time=0.9)
            readings = ["$0.01", "$0.02", "$0.03", "$0.04", "$0.05", "$0.06"]
            k = 0
            while k < 4 and vo.time_until("And when Bedrock") > 1.6:
                pk = Dot(radius=0.08, color=QUESTION_C).move_to(task.outline.get_right()).set_z_index(6)
                new_rd = mono(readings[k], 30, MONEY_C).move_to(m.display)
                self.knock(arm, dh, run_time=0.5)
                self.play(MoveAlongPath(pk, Line(task.outline.get_right(), bed.frame.get_left())),
                          Transform(m.reading, new_rd), run_time=0.5)
                self.remove(pk)
                k += 1
            illus = chip("illustration: not our code", S.GREY, size=20, mono_font=False).move_to([0.6, -0.3, 0])
            self.play(FadeIn(illus), run_time=0.3)
            vo.wait_until("And when Bedrock")
            self.play(bed.frame.animate.set_stroke(ERR_C).set_fill(ERR_C, 0.25), run_time=0.3)
            self.play(Wiggle(bed, scale_value=1.05, n_wiggles=4), run_time=0.7)
            vo.wait_until("the knocks fail")
            self.knock(arm, dh, run_time=0.5)
            fail = mark_bad(0.3).next_to(dh, DOWN, buff=0.45)
            self.play(FadeIn(fail, scale=0.5), run_time=0.4)
            vo.wait_until("the desk marks")
            self.play(Indicate(cbd.rows[0], color=ERR_C), run_time=0.5)
            self.play(cbd.rows[0][0].animate.set_color(ERR_C), run_time=0.3)
            unh = sans("unhealthy", 20, ERR_C).next_to(cbd.board, DOWN, buff=0.1)
            self.play(FadeIn(unh), run_time=0.3)
            vo.wait_until("visitors get the HTML")
            b503 = status_badge(503, "HTML · from the desk", size=24).move_to([-0.35, -1.45, 0])
            self.play(FadeOut(illus), FadeIn(b503, scale=0.7), run_time=0.5)
            vo.wait_until("and ECS replaces")
            st = Cross(task.box, stroke_color=ERR_C, stroke_width=5)
            self.play(Create(st), run_time=0.4)
            newt = svc("retrieve", None, width=1.9, height=1.0).move_to(task.box)
            newlab = sans("new box", 20, S.BLUE).next_to(task.outline, DOWN, buff=0.08)
            self.play(FadeOut(VGroup(task.box, st), shift=DOWN * 0.3), FadeIn(newt, shift=DOWN * 0.3), FadeIn(newlab), run_time=0.8)
            vo.wait_until("A health check should test")
            final = VGroup(RoundedRectangle(width=1, height=1, corner_radius=0.12, stroke_color=OK_C,
                                            stroke_width=2.5).set_fill(S.BG, 0.97),
                           serif("A health check tests this box, not its dependencies.", 28, S.WHITE))
            final[0].stretch_to_fit_width(final[1].width + 0.5).stretch_to_fit_height(final[1].height + 0.4)
            final[0].move_to(final[1])
            final.move_to([0, -3.05, 0])
            self.play(FadeIn(final, shift=UP * 0.15), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.remove(arm.fore)
        self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.6)
