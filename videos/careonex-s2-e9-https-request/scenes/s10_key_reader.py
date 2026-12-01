"""S10 · The key reader (KeyReader).

1. api/auth.py:27-33 (reflowed, docstring trimmed), compare_digest line lit; born-on chips (plan 87fd0ac, built
   5eba552); chip "see E1 · the bouncer is a different guard".
2. Inside the task, behind door 8080: six counters. /retrieve, /rerank, /corpus share one WHITE key reader
   (app.py:102, 114, 137); /health, /, /docs pass freely, "no AWS here" (MEASURED: 4 keyless routes).
3. The stopwatch: a plain == stops at the first wrong character (time grows with the right prefix, RED), while
   compare_digest reads every character (same time, GREEN). Characters are an illustration, never a key.
4. Order: no key + broken body meets the key reader first → 401; the form checker (422) never looks. MEASURED
   terminal (checks/key_gate.py, practice key). Chip: the form is public (/docs, /openapi.json).
5. The client side: docker-compose.cloud.yml → web → retrieval.py:30-33 writes x-api-key on the envelope → sealed →
   opened at the desk → the key reader. Two name tags meet (compared / sent) + the live test's borrowed name.
   PONDER P5.
6. Answer: different programs; unit tests fake the other side; only the integration test (E11) runs both ends.
7. Footnote: no key configured → check off; just up's port fenced to 127.0.0.1 (49d9253 · Conny · 11-23).
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CLIENT_KEY_VAR, CONNY_C, CONT_C, ERR_C, GUESS_C, KEY_C, KEY_DOTS, KEY_GATE,
                    NARRATION, OK_C, PORT_C, QUESTION_C, SERVER_KEY_VAR, STOPS, answer_card, aws_box, born_on,
                    chip, dashed_outline, door, envelope, evidence_tag, highlight, inferred, key_glyph,
                    mark_bad, mark_ok, mono, padlock, pause_and_ponder, rerun_label, sans, serif, status_badge,
                    svc, text_panel)

SAY = NARRATION["S10"]

AUTH_SHOW = ['def require_api_key(',
             '        x_api_key: str | None = Header(default=None)) -> None:',
             '    expected = os.environ.get(API_KEY_ENV)',
             '    if not expected:',
             '        return',
             '    if x_api_key is None or not secrets.compare_digest(',
             '            x_api_key.encode(), expected.encode()):',
             '        raise ApiError(401, "unauthorized",',
             '                       "Missing or wrong x-api-key header.")']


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


def code(lines: list[str], size: float = 20, **kw) -> VGroup:
    return indent_fix(text_panel(lines, size=size, **kw), lines, size)


def figure(color: str = KEY_C, prop: str = "key", scale: float = 1.0) -> VGroup:
    """A small standing guard: head, shoulders, and what it holds (a key glyph or a clipboard)."""
    head = Circle(radius=0.17, stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    body = RoundedRectangle(width=0.56, height=0.5, corner_radius=0.18, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.12).next_to(head, DOWN, buff=0.04)
    if prop == "key":
        held = key_glyph(0.5, color=color, dots=False).next_to(body, RIGHT, buff=0.05)
    else:
        board = Rectangle(width=0.3, height=0.4, stroke_color=color, stroke_width=2.5).set_fill(color, 0.1)
        lines = VGroup(*[Line(LEFT * 0.09, RIGHT * 0.09, color=color, stroke_width=1.5) for _ in range(3)]
                       ).arrange(DOWN, buff=0.07).move_to(board)
        held = VGroup(board, lines).next_to(body, RIGHT, buff=0.05)
    g = VGroup(head, body, held).scale(scale)
    g.body = body
    return g


def counter(route: str, width: float = 1.6) -> VGroup:
    r = RoundedRectangle(width=width, height=0.85, corner_radius=0.08, stroke_color=CONT_C,
                         stroke_width=2.5).set_fill(CONT_C, 0.1)
    t = mono(route, 20, S.WHITE).move_to(r)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def stopwatch(radius: float = 0.55) -> VGroup:
    face = Circle(radius=radius, stroke_color=S.WHITE, stroke_width=3).set_fill(S.GREY_DARKER, 1)
    knob = RoundedRectangle(width=0.2, height=0.14, corner_radius=0.03, stroke_width=0).set_fill(S.WHITE, 1)
    knob.next_to(face, UP, buff=0.02)
    ticks = VGroup(*[Line(face.get_center() + radius * 0.82 * np.array([np.sin(a), np.cos(a), 0]),
                          face.get_center() + radius * 0.95 * np.array([np.sin(a), np.cos(a), 0]),
                          color=S.GREY, stroke_width=2) for a in np.linspace(0, 2 * PI, 12, endpoint=False)])
    hand = Line(face.get_center(), face.get_center() + UP * radius * 0.78, color=QUESTION_C, stroke_width=4)
    g = VGroup(face, knob, ticks, hand)
    g.face, g.hand = face, hand
    return g


def slot(ch: str, color: str = S.GREY) -> VGroup:
    sq = RoundedRectangle(width=0.5, height=0.5, corner_radius=0.06, stroke_color=color, stroke_width=2.5)
    return VGroup(sq, mono(ch, 24, S.WHITE).move_to(sq))


class KeyReader(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the seven-line function
        with self.voiceover(SAY[0]) as vo:
            tr = trk("key reader")
            self.play(FadeIn(tr), run_time=0.6)
            panel = code(AUTH_SHOW, 20, t2c={"require_api_key": QUESTION_C, "compare_digest": OK_C,
                                             "401": ERR_C}).move_to([0, 0.25, 0])
            lab = VGroup(mono("api/auth.py:27-33", 20, S.GREY), evidence_tag("code"),
                         serif("docstring trimmed", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            lab.next_to(panel, UP, buff=0.12).align_to(panel, LEFT)
            vo.wait_until("It came from")
            self.play(FadeIn(lab), FadeIn(panel.bg), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in panel.rows],
                                                                 lag_ratio=0.15), run_time=1.6)
            vo.wait_until("called require API key")
            hl0 = highlight(panel.rows[0])
            self.play(FadeIn(hl0), run_time=0.4)
            hl = highlight(VGroup(panel.rows[5], panel.rows[6]), OK_C)
            self.play(FadeIn(hl), run_time=0.4)
            vo.wait_until("The plan you wrote")
            b1 = born_on("11-11", "Conny", "the plan: 87fd0ac")
            b2 = born_on("11-12 03:33 UTC", "Claude", "built: 5eba552 · objective 5")
            row = VGroup(b1, b2).arrange(RIGHT, buff=0.4).move_to([0, -2.25, 0])
            self.play(FadeIn(b1, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("the objective five commit")
            self.play(FadeIn(b2, shift=UP * 0.1), run_time=0.5)
            e1 = VGroup(chip("see E1", S.GREY, size=20),
                        serif("the bouncer is a different guard (the Origin check on web)", 20, S.GREY)
                        ).arrange(RIGHT, buff=0.2).move_to([0, -3.0, 0])
            self.play(FadeIn(e1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- six counters, one key reader
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(panel, lab, hl0, hl, row, e1)), run_time=0.5)
            hall = DashedVMobject(RoundedRectangle(width=11.9, height=4.1, corner_radius=0.15,
                                                   stroke_color=AWS_BOX_C, stroke_width=2.5),
                                  num_dashes=80).move_to([0.25, 0.25, 0])
            hlab = sans("inside the task", 20, AWS_BOX_C).next_to(hall, UP, buff=0.06).align_to(hall, LEFT)
            d8080 = door("8080", height=0.8).move_to([hall.get_left()[0], -0.6, 0])
            xs = [-4.1, -2.35, -0.6, 1.5, 3.25, 5.0]
            routes = ["/health", "/", "/docs", "/retrieve", "/rerank", "/corpus"]
            counters = VGroup(*[counter(r).move_to([x, 1.25, 0]) for r, x in zip(routes, xs)])
            self.play(Create(hall), FadeIn(hlab), FadeIn(d8080), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in counters], lag_ratio=0.1), run_time=0.9)
            vo.wait_until("FastAPI lets us hang")
            kr = figure().move_to([3.25, -0.55, 0])
            bracket = VGroup(Line([0.75, 0.5, 0], [5.75, 0.5, 0], color=S.WHITE, stroke_width=3),
                             *[Line([x, 0.5, 0], [x, 0.82, 0], color=S.WHITE, stroke_width=3) for x in xs[3:]],
                             Line([3.25, 0.5, 0], kr.get_top() + UP * 0.05, color=S.WHITE, stroke_width=3))
            krlab = mono("Depends(require_api_key)", 20, S.WHITE).next_to(kr, DOWN, buff=0.12)
            self.play(FadeIn(kr, shift=UP * 0.2), Create(bracket), FadeIn(krlab), run_time=0.9)
            vo.wait_until("Slash retrieve")
            refs = [":102", ":114", ":137"]
            flashes = VGroup(*[mono(r, 20, QUESTION_C).next_to(c, UP, buff=0.1) for r, c in zip(refs, counters[3:])])
            flashes.add(mono("app.py", 20, QUESTION_C).next_to(flashes[0], LEFT, buff=0.35))
            for c, f in zip(counters[3:], flashes):
                self.play(FadeIn(f, shift=DOWN * 0.1), Indicate(c, color=S.WHITE, scale_factor=1.06), run_time=0.45)
            dep = mono("dependencies=[Depends(require_api_key)]", 20, QUESTION_C).move_to([0.25, -2.25, 0])
            self.play(FadeIn(dep), run_time=0.4)
            # a token through the key reader to /retrieve
            env = envelope(0.6, 0.38).move_to(d8080.frame.get_center())
            path = [d8080.frame.get_center(), [2.0, -0.6, 0], kr.get_left() + LEFT * 0.1,
                    [2.4, 0.3, 0], counters[3].get_bottom()]
            self.play(FadeIn(env, scale=0.6), run_time=0.25)
            self.play(MoveAlongPath(env, VMobject().set_points_as_corners([np.array(p, dtype=float) for p in path])),
                      run_time=1.3)
            ck = mark_ok(0.3).next_to(kr, LEFT, buff=0.1).shift(UP * 0.35)
            self.play(FadeIn(ck), FadeOut(env), run_time=0.3)
            vo.wait_until("Slash health")
            notes = VGroup(*[VGroup(sans("no AWS", 20, S.GREY), sans("here", 20, S.GREY)).arrange(DOWN, buff=0.06).next_to(c, DOWN, buff=0.15) for c in counters[:3]])
            toks = VGroup()
            anims = []
            for c in counters[:3]:
                e = envelope(0.5, 0.32).move_to(d8080.frame.get_center())
                toks.add(e)
                p = [d8080.frame.get_center(), [c.get_x(), -0.6, 0], c.get_bottom() + DOWN * 0.7]
                anims.append(MoveAlongPath(e, VMobject().set_points_as_corners([np.array(q, dtype=float) for q in p])))
            self.add(toks)
            self.play(LaggedStart(*anims, lag_ratio=0.25), run_time=1.4)
            self.play(FadeOut(toks), *[c.frame.animate.set_stroke(S.GREY).set_fill(S.GREY, 0.15) for c in counters[:3]],
                      run_time=0.5)
            vo.wait_until("and none of those touches AWS")
            self.play(LaggedStart(*[FadeIn(n) for n in notes], lag_ratio=0.2), run_time=0.7)
            four = VGroup(evidence_tag("measured"),
                          serif("four keyless routes: /health, /, /docs, /openapi.json", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.2).move_to([0.25, -3.05, 0])
            self.play(FadeIn(four), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the stopwatch: == vs compare_digest
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(hall, hlab, d8080, counters, kr, bracket, krlab, flashes, dep, ck, notes, four)),
                      run_time=0.5)
            hdr = chip("x-api-key header", QUESTION_C, size=20).move_to([-4.3, 2.35, 0])
            env_c = chip(SERVER_KEY_VAR, S.WHITE, size=20).move_to([-0.4, 2.35, 0])
            cmp_box = chip("compare_digest", OK_C, size=22).move_to([3.8, 2.35, 0])
            a1 = Arrow(hdr.get_right(), env_c.get_left(), buff=0.1, color=S.GREY, stroke_width=3)
            a2 = Arrow(env_c.get_right(), cmp_box.get_left(), buff=0.1, color=S.GREY, stroke_width=3)
            self.play(FadeIn(hdr, shift=RIGHT * 0.1), run_time=0.4)
            vo.wait_until("reads the environment variable")
            self.play(FadeIn(env_c, shift=RIGHT * 0.1), GrowArrow(a1), run_time=0.5)
            vo.wait_until("and compares them")
            self.play(FadeIn(cmp_box, shift=RIGHT * 0.1), GrowArrow(a2), run_time=0.5)

            vo.wait_until("Why not a plain equals")
            stored_txt, n = "ABCDEFGH", 8
            x0 = -3.4
            stored = VGroup(*[slot(c).move_to([x0 + 0.6 * k, 1.2, 0]) for k, c in enumerate(stored_txt)])
            guess = VGroup(*[slot("?").move_to([x0 + 0.6 * k, 0.45, 0]) for k in range(n)])
            slab = VGroup(sans("stored", 20, S.GREY).next_to(stored, LEFT, buff=0.3),
                          sans("guess", 20, S.GREY).next_to(guess, LEFT, buff=0.3))
            illus = chip("illustration, not a key", S.GREY, size=20, mono_font=False, fill=0.05
                         ).next_to(stored, UP, buff=0.15).align_to(stored, LEFT)
            sw = stopwatch().move_to([3.6, 1.15, 0])
            swl = sans("time to answer", 20, S.GREY).next_to(sw, DOWN, buff=0.1)
            ptr = Triangle(color=QUESTION_C, fill_opacity=1).scale(0.12).move_to(guess[0].get_bottom() + DOWN * 0.2)
            col_eq = VGroup(mono("==", 24, ERR_C), sans("stops at the first wrong one", 20, S.GREY)
                            ).arrange(RIGHT, buff=0.2).move_to([-3.0, -0.45, 0])
            col_cd = VGroup(mono("compare_digest", 22, OK_C), sans("reads all", 20, S.GREY)
                            ).arrange(RIGHT, buff=0.2).move_to([3.6, -0.45, 0])
            self.play(FadeIn(stored), FadeIn(guess), FadeIn(slab), FadeIn(illus), FadeIn(sw), FadeIn(swl),
                      FadeIn(col_eq), run_time=0.7)
            ys = [-0.95, -1.55, -2.15]
            step_w = 0.55

            def run_try(t: int, text: str, full: bool, x_left: float, color: str, step_t: float = 0.16):
                new = VGroup(*[mono(c, 24, S.WHITE).move_to(guess[k][0]) for k, c in enumerate(text)])
                anims = [Transform(guess[k][1], new[k]) for k in range(n)]
                anims += [guess[k][0].animate.set_stroke(S.GREY) for k in range(n)]
                anims += [ptr.animate.move_to(guess[0].get_bottom() + DOWN * 0.2)]
                lab = sans(f"try {t + 1}", 20, S.GREY).move_to([x_left - 0.55, ys[t], 0])
                self.play(*anims, FadeIn(lab), Rotate(sw.hand, angle=PI / 2 - sw.hand.get_angle(),
                                                      about_point=sw.face.get_center()), run_time=0.3 if not full else 0.15)
                bar = Rectangle(width=0.02, height=0.32, stroke_width=0).set_fill(color, 0.8)
                bar.move_to([x_left + 0.01, ys[t], 0])
                self.add(bar)
                steps = 0
                for k in range(n):
                    ok = text[k] == stored_txt[k]
                    steps += 1
                    nb = Rectangle(width=step_w * steps, height=0.32, stroke_width=0).set_fill(color, 0.8)
                    nb.move_to([x_left + step_w * steps / 2, ys[t], 0])
                    self.play(ptr.animate.move_to(guess[k].get_bottom() + DOWN * 0.2),
                              guess[k][0].animate.set_stroke(OK_C if ok else ERR_C),
                              Transform(bar, nb), Rotate(sw.hand, angle=-2 * PI / 9, about_point=sw.face.get_center()),
                              run_time=step_t)
                    if not ok and not full:
                        break
                return VGroup(lab, bar)

            tries = ["AXXXXXXX", "ABCDXXXX", "ABCDEFXX"]
            eq_bars = VGroup()
            vo.wait_until("A plain comparison stops")
            eq_bars.add(run_try(0, tries[0], False, -4.9, ERR_C))
            vo.wait_until("so it answers slightly faster")
            eq_bars.add(run_try(1, tries[1], False, -4.9, ERR_C))
            eq_bars.add(run_try(2, tries[2], False, -4.9, ERR_C))
            vo.wait_until("Over many tries")
            leak = sans("leaks how close you are", 22, ERR_C).move_to([-3.0, -2.8, 0])
            grow = Arrow([-0.4, -0.95, 0], [-0.4, -2.3, 0], color=ERR_C, stroke_width=3, buff=0)
            self.play(FadeIn(leak, shift=UP * 0.1), GrowArrow(grow), run_time=0.6)
            vo.wait_until("Compare digest always reads")
            self.play(FadeIn(col_cd), run_time=0.3)
            cd_bars = VGroup()
            for t, tx in enumerate(tries):
                cd_bars.add(run_try(t, tx, True, 1.6, OK_C, step_t=0.07))
            same = sans("same time every try", 22, OK_C).move_to([3.6, -2.8, 0])
            self.play(FadeIn(same, shift=UP * 0.1), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- order: 401 before 422
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(hdr, env_c, cmp_box, a1, a2, stored, guess, slab, illus, sw, swl, ptr, col_eq,
                                     col_cd, eq_bars, cd_bars, leak, grow, same)), run_time=0.5)
            kr = figure().move_to([-1.4, 1.75, 0])
            krl = sans("key reader", 20, S.WHITE).next_to(kr, DOWN, buff=0.08)
            fc = figure(S.GREY, prop="board").move_to([2.2, 1.75, 0])
            fcl = sans("form checker · 422", 20, S.GREY).next_to(fc, DOWN, buff=0.08)
            hd = svc("handler", None, width=2.1).move_to([5.3, 1.75, 0])
            lane = Line([-6.3, 1.75, 0], [4.3, 1.75, 0], color=S.GREY_DARK, stroke_width=2)
            self.play(FadeIn(lane), FadeIn(kr), FadeIn(krl), FadeIn(fc), FadeIn(fcl), FadeIn(hd), run_time=0.6)
            vo.wait_until("Re-enacted on a laptop")
            env = envelope(0.9, 0.55).move_to([-5.4, 1.85, 0])
            elab = VGroup(sans("no key", 20, ERR_C), sans("broken body", 20, ERR_C)
                          ).arrange(DOWN, buff=0.04).next_to(env, UP, buff=0.1)
            self.play(FadeIn(env), FadeIn(elab), run_time=0.4)
            self.play(env.animate.move_to([-2.25, 1.85, 0]), elab.animate.next_to([-2.25, 2.2, 0], UP, buff=0.05),
                      run_time=1.0)
            b401 = status_badge(401, "unauthorized", size=24).move_to([-1.4, 0.55, 0])
            self.play(env.animate.shift(LEFT * 0.5), FadeIn(b401, scale=0.7), Indicate(kr, color=S.WHITE), run_time=0.6)
            never = sans("never looks", 20, S.GREY).next_to(fcl, DOWN, buff=0.1)
            self.play(FadeIn(never), fc.animate.set_opacity(0.4), run_time=0.4)
            lines = []
            for (route, cond, status) in KEY_GATE:
                lines.append(f"{route:<15} {cond:<18} → {status}")
            term = text_panel(lines, size=20, colors={0: S.WHITE, 1: ERR_C, 2: ERR_C, 3: QUESTION_C})
            term.move_to([0, -1.55, 0])
            rl = VGroup(rerun_label(size=20), evidence_tag("measured")).arrange(RIGHT, buff=0.2)
            rl.next_to(term, UP, buff=0.12)
            self.play(FadeIn(rl), FadeIn(term.bg), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in term.rows[:3]], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("not four twenty-two")
            box3 = SurroundingRectangle(term.rows[2], color=ERR_C, buff=0.06)
            self.play(Create(box3), run_time=0.4)
            vo.wait_until("Only with the right key")
            self.play(FadeIn(term.rows[3], shift=RIGHT * 0.1), run_time=0.5)
            # with the key, the envelope gets past the reader and the form checker answers
            env2 = envelope(0.9, 0.55).move_to([-5.4, 1.85, 0])
            k2 = key_glyph(0.35, dots=False).move_to(env2.get_center() + UP * 0.05)
            g2 = VGroup(env2, k2)
            self.play(FadeOut(env), FadeOut(elab), FadeOut(b401), FadeOut(never), fc.animate.set_opacity(1),
                      FadeIn(g2), run_time=0.4)
            self.play(g2.animate.move_to([0.7, 1.85, 0]), run_time=1.0)
            b422 = status_badge(422, "bad body", size=24).move_to([2.2, 0.55, 0])
            self.play(FadeIn(b422, scale=0.7), Indicate(fc, color=S.WHITE), run_time=0.5)
            vo.wait_until("The form itself is no secret")
            pub = chip("the form itself is public: GET /docs, /openapi.json", S.GREY, size=20, mono_font=False,
                       fill=0.05).move_to([0, -3.25, 0])
            self.play(FadeIn(pub, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the client side: two names
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(kr, krl, fc, fcl, hd, lane, g2, b422, term, rl, box3, pub)), run_time=0.5)
            comp = code(["CAREONEX_RETRIEVE_API_KEY: ${CAREONEX_RETRIEVE_API_KEY:?export … first}"], 20)
            comp.move_to([0, 1.75, 0])
            clab = VGroup(mono("docker-compose.cloud.yml", 20, S.GREY), serif("whoever ran just ui-cloud", 20, S.GREY),
                          inferred("Conny or her agent session", size=20)).arrange(RIGHT, buff=0.2)
            clab.next_to(comp, UP, buff=0.1)
            if clab.width > 13:
                clab.scale_to_fit_width(13)
            web = svc("web", "voice client", width=2.4, sub_size=20).move_to([-5.0, 0.25, 0])
            desk = aws_box("load balancer", None, width=2.4, height=1.0, name_size=20).move_to([1.2, 0.25, 0])
            kr = figure().move_to([5.0, 0.3, 0])
            krl = sans("key reader", 20, S.WHITE).next_to(kr, DOWN, buff=0.08)
            route = VGroup(Line(web.get_right(), desk.get_left(), color=PORT_C, stroke_width=2.5),
                           Line(desk.get_right(), kr.get_left() + LEFT * 0.15, color=PORT_C, stroke_width=2.5))
            vo.wait_until("The voice client reads")
            self.play(FadeIn(comp), FadeIn(clab), FadeIn(web), FadeIn(desk), FadeIn(kr), FadeIn(krl), Create(route),
                      run_time=0.8)
            key = key_glyph(0.45, dots=False).move_to(comp.get_center() + DOWN * 0.05)
            self.play(FadeIn(key, scale=0.6), run_time=0.3)
            self.play(key.animate.scale(0.8).move_to(web.get_center() + DOWN * 0.0), run_time=0.8)
            cli = code(['if os.environ.get("CAREONEX_RETRIEVE_API_KEY"):',
                        '    headers["x-api-key"] = os.environ["CAREONEX_RETRIEVE_API_KEY"]'], 20,
                       t2c={"x-api-key": QUESTION_C}).move_to([0, 1.75, 0])
            cll = VGroup(mono("retrieval.py:30-33", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            cll.next_to(cli, UP, buff=0.1)
            vo.wait_until("and writes it on the envelope")
            self.play(FadeOut(comp), FadeOut(clab), FadeIn(cli), FadeIn(cll), run_time=0.5)
            env = envelope(0.9, 0.55).move_to(web.get_right() + RIGHT * 0.7)
            self.play(FadeIn(env), key.animate.scale(0.6).move_to(env.get_center() + LEFT * 0.08), run_time=0.6)
            lock = padlock(0.3).move_to(env.get_corner(UR) + LEFT * 0.12 + DOWN * 0.12)
            self.play(FadeIn(lock, scale=0.5), run_time=0.3)
            mov = VGroup(env, key, lock)
            self.play(mov.animate.move_to(desk.get_left() + LEFT * 0.6), run_time=0.8)
            self.play(FadeOut(lock, shift=UP * 0.3), mov[:2].animate.move_to(desk.get_right() + RIGHT * 0.6), run_time=0.8)
            self.play(VGroup(env, key).animate.move_to(kr.get_left() + LEFT * 0.75), run_time=0.6)
            vo.wait_until("One name is compared")
            sent = VGroup(chip(CLIENT_KEY_VAR, QUESTION_C, size=20), sans("sent", 20, QUESTION_C)
                          ).arrange(DOWN, buff=0.08).move_to([-3.4, -1.55, 0])
            comp_t = VGroup(chip(SERVER_KEY_VAR, S.WHITE, size=20), sans("compared", 20, S.WHITE)
                            ).arrange(DOWN, buff=0.08).move_to([3.4, -1.55, 0])
            s1 = Line(web.get_bottom(), sent.get_top(), color=S.GREY, stroke_width=2)
            s2 = Line(kr.get_bottom() + DOWN * 0.35, comp_t.get_top(), color=S.GREY, stroke_width=2)
            self.play(Create(s1), FadeIn(sent, shift=DOWN * 0.2), run_time=0.5)
            self.play(Create(s2), FadeIn(comp_t, shift=DOWN * 0.2), run_time=0.5)
            self.play(Rotate(sent, 0.12, rate_func=there_and_back), Rotate(comp_t, -0.12, rate_func=there_and_back),
                      run_time=0.6)
            vo.wait_until("and the same value")
            eq = VGroup(mono(KEY_DOTS, 24, S.WHITE), mono("=", 26, OK_C), mono(KEY_DOTS, 24, S.WHITE)
                        ).arrange(RIGHT, buff=0.2).move_to([0, -1.55, 0])
            third = VGroup(chip("the live test borrows the server's name", S.GREY, size=20, mono_font=False, fill=0.05),
                           mono("test_live_api.py:15-16", 20, S.GREY)).arrange(RIGHT, buff=0.2).move_to([0, -2.8, 0])
            self.play(FadeIn(eq, scale=0.8), run_time=0.5)
            self.play(FadeIn(third), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(cli, cll, web, desk, kr, krl, route, env, key, sent, comp_t, s1, s2, eq, third)),
                  run_time=0.5)
        card = pause_and_ponder(self, "Why does the server's variable name\ndiffer from the client's?", seconds=8)

        # 6 ---------------------------------------------------------------- answer: only both ends together
        with self.voiceover(SAY[5]) as vo:
            ans = answer_card("Different programs on different machines:\none compares, one sends."
                              " Nothing forces the names to match.", width=11.5, size=24).move_to([0, 2.2, 0])
            self.play(FadeOut(card), FadeIn(ans), run_time=0.6)
            srv = svc("retrieve", "server unit tests", width=2.8, sub_size=20).move_to([-3.6, 0.35, 0])
            clt = svc("web", "client unit tests", width=2.8, sub_size=20).move_to([3.6, 0.35, 0])
            fk1 = DashedVMobject(RoundedRectangle(width=1.8, height=0.8, corner_radius=0.1, stroke_color=S.GREY,
                                                  stroke_width=2), num_dashes=30).move_to([-0.95, 0.35, 0])
            fk1l = sans("fake client", 20, S.GREY).move_to(fk1)
            fk2 = DashedVMobject(RoundedRectangle(width=1.8, height=0.8, corner_radius=0.1, stroke_color=S.GREY,
                                                  stroke_width=2), num_dashes=30).move_to([0.95, 0.35, 0])
            fk2l = sans("fake server", 20, S.GREY).move_to(fk2)
            vo.wait_until("Each side's unit tests")
            self.play(FadeIn(srv), FadeIn(clt), Create(fk1), FadeIn(fk1l), Create(fk2), FadeIn(fk2l), run_time=0.8)
            five = VGroup(evidence_tag("measured"), serif("5 auth unit tests pass", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.2).next_to(srv, DOWN, buff=0.15)
            self.play(FadeIn(five), run_time=0.4)
            vo.wait_until("so only a test")
            both = DoubleArrow(srv.get_right(), clt.get_left(), buff=0.1, color=OK_C, stroke_width=4)
            self.play(FadeOut(VGroup(fk1, fk1l, fk2, fk2l)), GrowFromCenter(both), run_time=0.7)
            vo.wait_until("That's the integration test")
            tl = ['# the server requires it',
                  f'monkeypatch.setenv("{SERVER_KEY_VAR}", …)',
                  '# the client sends it',
                  f'monkeypatch.setenv("{CLIENT_KEY_VAR}", …)']
            tp = text_panel(tl, size=20, colors={0: S.GREY, 2: S.GREY}).move_to([0, -2.25, 0])
            tpl = VGroup(chip("see E11", S.GREY, size=20), mono("tests/integration/test_voice_to_retrieve.py:33-40",
                                                                 20, S.GREY)).arrange(RIGHT, buff=0.2)
            tpl.next_to(tp, UP, buff=0.1)
            self.play(FadeOut(five), FadeIn(tpl), FadeIn(tp, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- footnote: off without a key
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(ans, srv, clt, both, tp, tpl)), run_time=0.5)
            fn = sans("FOOTNOTE", 20, QUESTION_C).move_to([-3.1, 2.4, 0])
            fcode = code(['expected = os.environ.get(API_KEY_ENV)', 'if not expected:', '    return'], 20,
                         t2c={"return": QUESTION_C}).move_to([-3.05, 1.5, 0])
            fnote = serif("no key configured → check off\n(a warning at startup)", 22, S.WHITE).move_to([-3.1, 0.2, 0])
            kr = figure().move_to([-3.1, -1.3, 0])
            lane = Line([-6.2, -1.2, 0], [-0.6, -1.2, 0], color=S.GREY_DARK, stroke_width=2).set_z_index(-1)
            self.play(FadeIn(fn), FadeIn(fcode), FadeIn(lane), FadeIn(kr), run_time=0.6)
            vo.wait_until("With no key configured")
            self.play(FadeIn(fnote), kr.animate.set_stroke(opacity=0.25), run_time=0.6)
            off = sans("off", 22, S.GREY).next_to(kr, DOWN, buff=0.1)
            env = envelope(0.7, 0.42).move_to([-6.0, -1.15, 0])
            self.play(FadeIn(off), FadeIn(env), run_time=0.3)
            self.play(env.animate.move_to([-0.9, -1.15, 0]), run_time=1.2)
            self.play(FadeOut(env), run_time=0.2)
            vo.wait_until("That's how just up runs")
            lap = RoundedRectangle(width=5.4, height=3.2, corner_radius=0.15, stroke_color=S.WHITE,
                                   stroke_width=2.5).move_to([3.4, 0.9, 0])
            lapl = sans("YOUR LAPTOP · just up", 20, S.GREY).next_to(lap, UP, buff=0.08)
            rv = svc("retrieve", "no key set", width=2.4, sub_size=20).move_to([4.6, 1.2, 0])
            d = door("8080", height=0.7).move_to([2.3, 1.2, 0])
            dl = Line(d.frame.get_right(), rv.get_left(), color=PORT_C, stroke_width=2)
            self.play(Create(lap), FadeIn(lapl), FadeIn(rv), FadeIn(d), Create(dl), run_time=0.7)
            vo.wait_until("and why its port is fenced")
            ln = mono('"127.0.0.1:8080:8080"', 22, PORT_C).move_to([3.4, -1.25, 0])
            lnl = mono("docker-compose.yml:101-104", 20, S.GREY).next_to(ln, DOWN, buff=0.1)
            fence = DashedVMobject(Circle(radius=0.6, stroke_color=OK_C, stroke_width=3), num_dashes=24
                                   ).move_to(d.frame)
            flab = sans("127.0.0.1 only", 20, OK_C).next_to(fence, UP, buff=0.04)
            self.play(FadeIn(ln), FadeIn(lnl), Create(fence), FadeIn(flab), run_time=0.7)
            out_env = envelope(0.6, 0.38).move_to([0.3, -0.3, 0])
            self.play(FadeIn(out_env), run_time=0.2)
            self.play(out_env.animate.move_to(fence.get_left() + LEFT * 0.35 + UP * 0.2), run_time=0.6)
            xx = mark_bad(0.25).next_to(out_env, UP, buff=0.05)
            self.play(out_env.animate.shift(LEFT * 0.6 + UP * 0.3), FadeIn(xx), run_time=0.4)
            bo = VGroup(evidence_tag("code"), born_on("11-23", "Conny", "49d9253")).arrange(RIGHT, buff=0.2)
            bo.next_to(lnl, DOWN, buff=0.12)
            self.play(FadeIn(bo), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
