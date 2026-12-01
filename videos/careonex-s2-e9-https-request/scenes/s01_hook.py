"""S01 · Three calls, one URL (the hook).

1. Title card + calendar strip (cursor 11-12, M3, faint "deleted 11-26"). Laptop -> PINK arrow -> dashed ORANGE
   AWS account with the street sign https://<SERVICE_URL>; BLUE retrieve inside, RED "deleted 11-26" stamp; the
   key glyph slides in at 03:46 UTC. TEAM NOTES.
2. Terminal (illustration of the team's notes): three calls, three status badges (200 / 401 / 200).
3. The 367 circled -> rerank_latency_ms = the reranker's time; whole-trip bar ~1,060 ms with the 367 slice;
   chip "the server's own log agrees (367, 388)".
4. RequestTrace, short form: seven lanes, three traces (health stops at uvicorn, 401 bounces off the gate, the
   third visits Bedrock + reranker). Quick check q1.
5. Answer card; the two traces flash.
6. The two questions card; the journey tracker fades in (all grey). Fade all.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CONT_C, ERR_C, KEY_DEPLOY, LIB_C, NARRATION, PORT_C, QUESTION_C, SERVICE_URL,
                    STOPS, answer_card, chip, dashed_outline, evidence_tag, key_glyph, mono, quick_check,
                    sans, serif, stamp, status_badge, street_sign, svc)

SAY = NARRATION["S01"]


# ------------------------------------------------------------------ scene-only helpers
def calendar_strip() -> VGroup:
    days = ["11-10", "11-11", "11-12", "11-13", "…", "11-26"]
    chips = VGroup(*[chip(d, S.GREY_DARK, size=20, fill=0.06) for d in days]).arrange(RIGHT, buff=0.3)
    chips.move_to([0, -2.75, 0])
    chips[2].bg.set_stroke(PORT_C, 2.5)
    cur = Triangle(color=PORT_C).set_fill(PORT_C, 1).scale(0.1).rotate(PI).next_to(chips[2], UP, buff=0.05)
    m3 = stamp("M3", QUESTION_C, size=22, angle=0.1).next_to(chips, LEFT, buff=0.35)
    gone = stamp("deleted 11-26", ERR_C, size=20, angle=0.08).next_to(chips[5], RIGHT, buff=0.3)
    gone.set_opacity(0.45)
    g = VGroup(chips, cur, m3, gone)
    g.m3, g.gone = m3, gone
    return g


def lane_head(top: str, bottom: str | None, color: str, width: float = 1.72, dashed: bool = False) -> VGroup:
    rows = [mono(top, 20, S.WHITE)]
    if bottom:
        rows.append(sans(bottom, 20, color))
    inner = VGroup(*rows).arrange(DOWN, buff=0.06)
    if inner.width > width - 0.16:
        inner.scale_to_fit_width(width - 0.16)
    frame = RoundedRectangle(width=width, height=0.95, corner_radius=0.1, stroke_color=color,
                             stroke_width=2.5).set_fill(color, 0.1)
    if dashed:
        frame = DashedVMobject(frame, num_dashes=36)
    inner.move_to(frame)
    return VGroup(frame, inner)


def gate_glyph(color: str = S.WHITE, h: float = 0.42) -> VGroup:
    posts = VGroup(*[Line([x, -h / 2, 0], [x, h / 2, 0], color=color, stroke_width=4) for x in (-0.2, 0.2)])
    bars = VGroup(*[Line([-0.2, y, 0], [0.2, y, 0], color=color, stroke_width=3) for y in (-0.08, 0.1)])
    return VGroup(posts, bars)


def trace(scene, points, color, run_time=1.4, token_c=QUESTION_C):
    """Draw a polyline trace with a YELLOW token riding it."""
    path = VMobject(stroke_color=color, stroke_width=3.5).set_points_as_corners([np.array(p) for p in points])
    tok = Dot(points[0], radius=0.09, color=token_c).set_z_index(5)
    scene.add(tok)
    scene.play(Create(path), MoveAlongPath(tok, path.copy()), run_time=run_time, rate_func=linear)
    scene.remove(tok)
    return path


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


class ThreeCallsOneURL(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- title, calendar, the cloud end
        with self.voiceover(SAY[0]) as vo:
            ttl = serif("To the cloud II", 56).move_to([0, 2.2, 0])
            sub = serif("one HTTPS request · who said no?", 30, S.GREY).next_to(ttl, DOWN, buff=0.25)
            cal = calendar_strip()
            self.play(FadeIn(ttl, shift=DOWN * 0.2), FadeIn(sub), run_time=0.8)
            self.play(FadeIn(cal[0]), FadeIn(cal[1]), run_time=0.6)
            self.play(FadeIn(cal.m3, scale=1.4), run_time=0.4)
            self.play(FadeIn(cal.gone), run_time=0.4)

            vo.wait_until("Our retrieve program")
            self.play(FadeOut(ttl), FadeOut(sub), run_time=0.4)
            lap = RoundedRectangle(width=2.6, height=2.2, corner_radius=0.16, stroke_color=S.GREY,
                                   stroke_width=2.5).move_to([-4.9, 0.3, 0])
            lap_t = sans("LAPTOP", 20, S.GREY).next_to(lap, UP, buff=0.08).align_to(lap, LEFT)
            web = svc("web", None, width=1.9, height=1.0).move_to(lap)
            acct_r = RoundedRectangle(width=4.6, height=3.0, corner_radius=0.16).move_to([3.7, 0.3, 0])
            acct = dashed_outline(acct_r, AWS_BOX_C, buff=0.0, num_dashes=60)
            acct_t = sans("AWS ACCOUNT · us-east-1", 20, AWS_BOX_C).next_to(acct, UP, buff=0.08) \
                .align_to(acct, LEFT)
            retr = svc("retrieve", None, width=2.2, height=1.1).move_to(acct_r).shift(RIGHT * 0.6)
            arr = Arrow(lap.get_right(), acct_r.get_left(), buff=0.08, color=PORT_C, stroke_width=5,
                        max_tip_length_to_length_ratio=0.1)
            sign = street_sign(f"https://{SERVICE_URL}", size=20).next_to(arr, UP, buff=0.1)
            notes = evidence_tag("notes", "deploy/retrieve/README.md").move_to([-3.7, -1.6, 0])
            self.play(Create(lap), FadeIn(lap_t), FadeIn(web), run_time=0.7)
            self.play(Create(acct), FadeIn(acct_t), FadeIn(retr), run_time=0.8)
            self.play(GrowArrow(arr), FadeIn(sign, shift=DOWN * 0.1), run_time=0.8)
            dead = stamp("deleted 11-26", ERR_C, size=20, angle=0.1).next_to(retr, DOWN, buff=0.2)
            self.play(FadeIn(dead, scale=1.3), FadeIn(notes), run_time=0.6)

            vo.wait_until("A few minutes")
            key = key_glyph(0.6).move_to(arr.get_center() + DOWN * 0.55)
            when = chip(f"11-12 · {KEY_DEPLOY[0][0]} UTC · key deploy", PORT_C, size=20, mono_font=False,
                        fill=0.1).move_to([2.9, -1.6, 0])
            self.play(FadeIn(key, shift=RIGHT * 0.3), FadeIn(when), run_time=0.7)
            self.play(key.animate.move_to(retr.get_corner(UL) + LEFT * 0.75 + DOWN * 0.25),
                      run_time=vo.remaining(0.8))
        stage1 = VGroup(lap, lap_t, web, acct, acct_t, retr, arr, sign, notes, dead, key, when, cal)
        self.play(FadeOut(stage1), run_time=0.5)

        # 2 ---------------------------------------------------------------- the terminal, three answers
        with self.voiceover(SAY[1]) as vo:
            U = SERVICE_URL
            lines = [f"GET  https://{U}/health",
                     '  → {"ok": true, … "loaded": true}',
                     f"POST https://{U}/retrieve   (no key)",
                     '  → {"error":"unauthorized", …}',
                     f"POST https://{U}/retrieve   x-api-key: ••••",
                     '  → rerank_status "used" · reranked in 367 ms']
            panel_rows = VGroup(*[mono(t, 22, S.WHITE if i % 2 == 0 else S.GREY) for i, t in enumerate(lines)])
            panel_rows.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            # the last row rebuilt in pieces so "367" can be circled
            r5a = mono('  → rerank_status "used" · reranked in', 22, S.WHITE)
            r5b = mono("367", 22, QUESTION_C)
            r5c = mono("ms", 22, S.WHITE)
            r5 = VGroup(r5a, r5b, r5c).arrange(RIGHT, buff=0.15)
            r5.move_to(panel_rows[5], aligned_edge=LEFT)
            panel_rows[5].set_opacity(0)
            bg = RoundedRectangle(width=10.4, height=panel_rows.height + 0.6, corner_radius=0.14,
                                  stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            bar = RoundedRectangle(width=10.4, height=0.4, corner_radius=0.1, stroke_width=0).set_fill(S.GREY_DARK, 1)
            bar.next_to(bg, UP, buff=-0.04)
            dots = VGroup(*[Dot(radius=0.055, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.1)
            dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
            ttl = sans("illustration of the team's notes · 11-12 after 03:56:17 UTC", 20, S.GREY).move_to(bar) \
                .shift(RIGHT * 0.3)
            term = VGroup(bg, bar, dots, ttl)
            panel_rows.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.3)
            r5.move_to(panel_rows[5], aligned_edge=LEFT)
            whole = VGroup(term, panel_rows, r5).move_to([-0.9, 1.6, 0])
            badges = [status_badge(200, size=24), status_badge(401, size=24), status_badge(200, size=24)]
            for b, ri in zip(badges, (1, 3, 5)):
                b.move_to([5.55, panel_rows[ri].get_y(), 0])
            notes = evidence_tag("notes", "deploy/retrieve/README.md:366-374").move_to([0, -2.9, 0])
            self.play(FadeIn(term), FadeIn(notes), run_time=0.6)

            vo.wait_until("Slash health")
            self.play(AddTextLetterByLetter(panel_rows[0]), run_time=0.8)
            self.play(FadeIn(panel_rows[1], shift=RIGHT * 0.2), FadeIn(badges[0], scale=1.5), run_time=0.5)
            vo.wait_until("Slash retrieve, with")
            self.play(AddTextLetterByLetter(panel_rows[2]), run_time=0.8)
            self.play(FadeIn(panel_rows[3], shift=RIGHT * 0.2), FadeIn(badges[1], scale=1.5), run_time=0.5)
            vo.wait_until("Slash retrieve with the key")
            self.play(AddTextLetterByLetter(panel_rows[4]), run_time=0.8)
            self.play(FadeIn(r5, shift=RIGHT * 0.2), FadeIn(badges[2], scale=1.5), run_time=0.5)

        # 3 ---------------------------------------------------------------- 367 is the reranker, not the trip
        with self.voiceover(SAY[2]) as vo:
            ring = Circle(radius=0.36, color=QUESTION_C, stroke_width=3).move_to(r5b)
            self.play(Create(ring), run_time=0.6)
            lab = VGroup(mono("rerank_latency_ms", 22, LIB_C), serif("= the reranker's time, not the trip", 26)) \
                .arrange(RIGHT, buff=0.2).move_to([0, -0.75, 0])
            self.play(FadeIn(lab, shift=UP * 0.15), run_time=0.7)

            vo.wait_until("A whole trip")
            W = 10.0
            x0 = -W / 2
            full = Rectangle(width=W, height=0.5, stroke_color=PORT_C, stroke_width=2).set_fill(PORT_C, 0.12)
            full.move_to([0, -1.85, 0])
            slice_w = W * 367 / 1060
            sl = Rectangle(width=slice_w, height=0.5, stroke_width=0).set_fill(LIB_C, 0.7)
            sl.move_to([x0 + slice_w / 2, -1.85, 0])
            sl_t = mono("367", 22, S.BG).move_to(sl)
            trip_t = sans("whole trip ≈ 1,060 ms", 22, PORT_C).next_to(full, UP, buff=0.1).align_to(full, RIGHT)
            self.play(GrowFromEdge(full, LEFT), FadeIn(trip_t), run_time=0.9)
            self.play(Transform(r5b.copy(), sl_t), GrowFromEdge(sl, LEFT), run_time=0.8)
            self.add(sl_t)

            vo.wait_until("The server's own log")
            agree = chip("the same two lookups, seen from inside: the server's own log agrees (367, 388)",
                         S.GREY, size=22, mono_font=False, fill=0.06).move_to([0, -2.9, 0])
            self.play(FadeIn(agree, shift=UP * 0.15), FadeOut(notes), run_time=0.7)

            vo.wait_until("By the end")
            qs = VGroup(*[serif("?", 30, PORT_C).move_to([x0 + slice_w + (W - slice_w) * f, -1.85, 0])
                          for f in (0.2, 0.5, 0.8)])
            self.play(LaggedStart(*[FadeIn(q, scale=1.6) for q in qs], lag_ratio=0.3), run_time=1.0)
            self.play(Indicate(full, color=PORT_C, scale_factor=1.03), run_time=vo.remaining(0.6))
        stage = VGroup(whole, *badges, ring, lab, full, sl, sl_t, trip_t, agree, qs)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)

        # 4 ---------------------------------------------------------------- RequestTrace, short form
        with self.voiceover(SAY[3]) as vo:
            xs = [-5.4 + i * 1.85 for i in range(7)]
            specs = [("web", "laptop", S.GREY, False), ("DNS", "phone book", AWS_BOX_C, False),
                     ("ALB", "door 443", AWS_BOX_C, False), ("uvicorn", "door 8080", CONT_C, True),
                     ("key", "reader", S.WHITE, False), ("Bedrock", "AWS", AWS_BOX_C, False),
                     ("reranker", "LIBRARY", LIB_C, False)]
            heads = VGroup(*[lane_head(t, b, c, dashed=d).move_to([x, 2.85, 0])
                             for x, (t, b, c, d) in zip(xs, specs)])
            lanes = VGroup(*[DashedLine([x, 2.3, 0], [x, -1.95, 0], dash_length=0.08, color=c, stroke_width=1.6,
                                        stroke_opacity=0.6) for x, (_, _, c, _) in zip(xs, specs)])
            gate = gate_glyph().move_to([xs[4], 2.85, 0]).shift(UP * 0.0)
            heads[4][1].shift(DOWN * 0.18)
            heads[4][1][0].set_opacity(0)    # the gate glyph stands in for the word "key"
            gate.scale(0.8).move_to(heads[4][0]).shift(UP * 0.16)
            task_box = DashedVMobject(RoundedRectangle(width=xs[4] - xs[3] + 1.85, height=1.15, corner_radius=0.12,
                                                       stroke_color=AWS_BOX_C, stroke_width=2),
                                      num_dashes=50).move_to([(xs[3] + xs[4]) / 2, 2.85, 0])
            illus = evidence_tag("illustration").move_to([5.3, -2.2, 0])
            self.play(LaggedStart(*[FadeIn(h, shift=DOWN * 0.15) for h in heads], lag_ratio=0.12),
                      FadeIn(gate), Create(task_box), run_time=1.4)
            self.play(Create(lanes), FadeIn(illus), run_time=0.6)

            vo.wait_until("The health call")
            t1 = trace(self, [[xs[0], 2.1, 0], [xs[1], 1.98, 0], [xs[2], 1.86, 0], [xs[3], 1.74, 0]], PORT_C, 1.1)
            r1 = trace(self, [[xs[3], 1.74, 0], [xs[0], 1.35, 0]], S.WHITE, 0.7, token_c=S.WHITE)
            b1 = status_badge(200, size=20).next_to([xs[0], 1.35, 0], LEFT, buff=0.08).shift(RIGHT * 0.0)
            b1.move_to([xs[0] - 0.55, 1.6, 0])
            stop1 = sans("stops at our server", 20, S.GREY).next_to([xs[3], 1.74, 0], RIGHT, buff=0.2)
            stop1.shift(UP * 0.05)
            self.play(FadeIn(b1, scale=1.4), FadeIn(stop1), run_time=0.4)

            vo.wait_until("The keyless call")
            t2 = trace(self, [[xs[0], 0.95, 0], [xs[1], 0.83, 0], [xs[2], 0.71, 0], [xs[3], 0.59, 0],
                              [xs[4] - 0.08, 0.47, 0]], PORT_C, 1.1)
            bump = gate_glyph(ERR_C, 0.5).move_to([xs[4], 0.47, 0])
            self.play(FadeIn(bump, scale=1.5), run_time=0.3)
            r2 = trace(self, [[xs[4] - 0.08, 0.47, 0], [xs[0], 0.1, 0]], ERR_C, 0.7, token_c=ERR_C)
            b2 = status_badge(401, size=20).move_to([xs[0] - 0.55, 0.3, 0])
            self.play(FadeIn(b2, scale=1.4), run_time=0.3)

            vo.wait_until("The third passes")
            t3 = trace(self, [[xs[0], -0.2, 0], [xs[1], -0.3, 0], [xs[2], -0.4, 0], [xs[3], -0.5, 0],
                              [xs[4], -0.6, 0], [xs[5], -0.8, 0], [xs[6], -1.1, 0]],
                       PORT_C, 1.8)
            pass_g = gate_glyph(S.WHITE, 0.5).move_to([xs[4], -0.6, 0])
            self.add(pass_g)
            r3 = trace(self, [[xs[6], -1.1, 0], [xs[0], -1.75, 0]], S.WHITE, 0.8, token_c=S.WHITE)
            b3 = status_badge(200, size=20).move_to([xs[0] - 0.55, -1.5, 0])
            self.play(FadeIn(b3, scale=1.4), run_time=0.3)

            vo.wait_until("Quick check")
            q1 = quick_check("Which of the three calls never touched Bedrock?", width=9.5).move_to([-0.6, -2.85, 0])
            self.play(FadeOut(illus), FadeIn(q1, shift=UP * 0.2), run_time=0.6)
        diagram = VGroup(heads, lanes, gate, task_box, t1, r1, b1, stop1, t2, bump, r2, b2, t3, pass_g, r3, b3)

        # 5 ---------------------------------------------------------------- the answer
        with self.voiceover(SAY[4]) as vo:
            ans = answer_card("Two: /health never calls AWS; the 401 stopped before any search.",
                              width=9.0).move_to([0, -2.85, 0])
            self.play(FadeOut(q1), FadeIn(ans), run_time=0.5)
            vo.wait_until("Slash health")
            self.play(t1.animate.set_stroke(width=8), r1.animate.set_stroke(width=8), run_time=0.4)
            self.play(t1.animate.set_stroke(width=3.5), r1.animate.set_stroke(width=3.5), run_time=0.4)
            vo.wait_until("and the four")
            self.play(t2.animate.set_stroke(width=8), r2.animate.set_stroke(width=8), run_time=0.4)
            self.play(t2.animate.set_stroke(width=3.5), r2.animate.set_stroke(width=3.5), run_time=0.4)
        self.play(FadeOut(diagram), FadeOut(ans), run_time=0.6)

        # 6 ---------------------------------------------------------------- the two questions, the tracker
        with self.voiceover(SAY[5]) as vo:
            q_a = VGroup(mono("1", 30, QUESTION_C), serif("Same address, three answers. Who said no?", 32)) \
                .arrange(RIGHT, buff=0.3)
            q_b = VGroup(mono("2", 30, QUESTION_C),
                         serif("How did a password reach a computer\nnobody ever logged into?", 32)) \
                .arrange(RIGHT, buff=0.3, aligned_edge=UP)
            qs2 = VGroup(q_a, q_b).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
            frame = RoundedRectangle(width=qs2.width + 0.9, height=qs2.height + 0.8, corner_radius=0.15,
                                     stroke_color=QUESTION_C, stroke_width=3).set_fill(S.BG, 0.96)
            card = VGroup(frame, qs2).move_to([0, -0.1, 0])
            qs2.move_to(frame)
            self.play(Create(frame), run_time=0.5)
            vo.wait_until("Same address")
            self.play(FadeIn(q_a, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("And how did")
            self.play(FadeIn(q_b, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("To answer them")
            trk = dot_tracker(None, "12 stops: web → … → back")
            self.play(card.animate.scale(0.85).move_to([0, -0.2, 0]), FadeIn(trk, shift=DOWN * 0.2), run_time=0.9)
            tok = Dot(radius=0.1, color=QUESTION_C).move_to(trk.stops[0])
            self.play(FadeIn(tok, scale=0.5), run_time=0.3)
            self.play(Succession(*[tok.animate.move_to(s) for s in trk.stops[1:]]), run_time=vo.remaining(1.0))
        self.play(FadeOut(card), FadeOut(trk), FadeOut(tok), run_time=0.7)
        self.wait(0.3)
