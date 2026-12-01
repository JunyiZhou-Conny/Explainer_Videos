"""S05 · Through the receptionist (Receptionist).

1. E8's desk and clipboard, already built (hat silhouette "built by Express"). New: the listener card behind door
   443 and its one rule card (PURPLE INFERRED, settle at M5: describe-rules) pointing to the clipboard (one GREEN row).
   Course tag AC215 L20 · 09:44 "nginx: one public door".
2. A letter arrives: the desk reads only the Host line, matches the rule, forwards to the row. "who sent it?" struck.
3. The two-row canary of the key deploy (TEAM NOTES, README.md:366-371, 375-376, 383): UTC strip, two rows, 5 % of
   visitors to the new row, the old row drains (amber) and is removed.
4. Quick check q3. 5. Answer: a keyless token lands on the old row at 03:50 and comes back WHITE 200.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, DRAIN_C, ERR_C, GUESS_C, HAT_C, KEY_DEPLOY, KEY_DOTS, NARRATION, OK_C, PORT_C,
                    PRIVATE_IP, QUESTION_C, SERVICE_URL, STOPS, answer_card, chip, course_tag, door,
                    evidence_tag, hat, inferred, mark_bad, mono, quick_check, sans, serif, status_badge,
                    strike, text_panel)

SAY = NARRATION["S05"]
ROW_C = {"initial": S.GREY, "healthy": OK_C, "draining": DRAIN_C, "unhealthy": ERR_C}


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


def ctag_full(text: str, size: float = 20) -> VGroup:
    """The GREY course-version chip, without the kit's 6-unit width cap (keeps 20 pt)."""
    t = sans(f"Course version: {text}", size, S.GREY)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2).move_to(t)
    return VGroup(bg, t)


def eye(color: str = S.WHITE, w: float = 0.5) -> VGroup:
    up = ArcBetweenPoints(LEFT * w / 2, RIGHT * w / 2, angle=-1.6, color=color, stroke_width=3)
    dn = ArcBetweenPoints(LEFT * w / 2, RIGHT * w / 2, angle=1.6, color=color, stroke_width=3)
    return VGroup(up, dn, Dot(radius=w * 0.13, color=color))


def board(rows: list[tuple[str, str]], width: float = 4.6, size: float = 20) -> VGroup:
    """The target group clipboard at 20 pt: rows (label, state). .rows (VGroup(light, text)), .board"""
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


def card(title: str, body: str, color: str, size: float = 20, width: float | None = None) -> VGroup:
    head = sans(title, size, color)
    txt = mono(body, size, S.WHITE)
    inner = VGroup(head, txt).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    r = RoundedRectangle(width=width or inner.width + 0.35, height=inner.height + 0.3, corner_radius=0.08,
                         stroke_color=color, stroke_width=2).set_fill(S.BG, 0.95)
    inner.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.17)
    g = VGroup(r, inner)
    g.frame, g.head, g.body = r, head, txt
    return g


def mini_letter(w: float = 0.5, h: float = 0.36, color: str = QUESTION_C) -> VGroup:
    page = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2).set_fill(S.BG, 1)
    rows = VGroup(*[Line(LEFT * w * 0.35, RIGHT * w * 0.35, color=color, stroke_width=1.5)
                    for _ in range(3)]).arrange(DOWN, buff=h * 0.18).move_to(page)
    return VGroup(page, rows).set_z_index(6)


class Receptionist(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the desk E8 built; listener + rule
        with self.voiceover(SAY[0]) as vo:
            tr = trk("receptionist")
            desk = RoundedRectangle(width=6.0, height=3.3, corner_radius=0.15, stroke_color=AWS_BOX_C,
                                    stroke_width=3).set_fill(AWS_BOX_C, 0.05).move_to([-2.8, 0.95, 0])
            dtitle = VGroup(sans("AWS", 20, AWS_BOX_C), mono("Application Load Balancer", 22, S.WHITE)
                            ).arrange(RIGHT, buff=0.2).next_to(desk.get_top(), DOWN, buff=0.18)
            dtitle.align_to(desk, LEFT).shift(RIGHT * 0.25)
            d443 = door("443", height=0.9).next_to(desk, LEFT, buff=0.02).shift(DOWN * 0.3)
            built = VGroup(hat(None, size=0.45).set_opacity(0.6), serif("built by Express", 20, S.GREY)
                           ).arrange(RIGHT, buff=0.15).next_to(desk, UP, buff=0.1).align_to(desk, RIGHT)
            cb = board([(f"task {PRIVATE_IP}:8080", "healthy")]).move_to([3.6, 0.95, 0])
            e8 = chip("E8 built this desk · now we walk through it", S.GREY, size=22, mono_font=False)
            e8.move_to([0, -1.25, 0])
            self.play(FadeIn(tr), FadeIn(desk), FadeIn(dtitle), FadeIn(d443), FadeIn(cb), run_time=0.9)
            self.play(FadeIn(built), FadeIn(e8, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("Behind door four forty-three")
            listener = card("LISTENER · the rule book for door 443", "port 443, HTTPS", PORT_C)
            listener.next_to(dtitle, DOWN, buff=0.25).align_to(dtitle, LEFT)
            self.play(Indicate(d443, color=PORT_C), FadeIn(listener, shift=RIGHT * 0.2), run_time=0.9)
            vo.wait_until("The rule we infer")
            rule = card("RULE", f"if Host is {SERVICE_URL}\n  → target group", GUESS_C, width=4.9)
            rule.next_to(listener, DOWN, buff=0.18).align_to(listener, LEFT)
            rtag = VGroup(inferred(size=20), serif("settle at M5: aws elbv2 describe-rules", 20, GUESS_C)
                          ).arrange(RIGHT, buff=0.15).move_to([-2.4, -1.95, 0])
            self.play(FadeIn(rule, shift=DOWN * 0.1), FadeIn(rtag), run_time=0.8)
            vo.wait_until("go to our clipboard")
            ptr = Arrow(rule.frame.get_right(), cb.board.get_left() + DOWN * 0.1, buff=0.08, color=GUESS_C,
                        stroke_width=3)
            self.play(GrowArrow(ptr), Indicate(cb.board, color=AWS_BOX_C, scale_factor=1.03), run_time=0.9)
            vo.wait_until("which lists our one worker")
            self.play(Indicate(cb.rows[0], color=OK_C), run_time=0.8)
            ctag = ctag_full("AC215 L20 · 09:44 · nginx: one public door").move_to([0, -3.0, 0])
            self.play(FadeIn(ctag), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- reads where, never who
        with self.voiceover(SAY[1]) as vo:
            tr2 = trk("clipboard")
            self.play(FadeOut(tr), FadeIn(tr2), FadeOut(e8), FadeOut(ctag), FadeOut(rtag), run_time=0.6)
            tr = tr2
            lt = text_panel(["POST /retrieve HTTP/1.1", f"Host: {SERVICE_URL}", f"X-Api-Key: {KEY_DOTS}"],
                            size=20)
            lt_frame = RoundedRectangle(width=lt.width + 0.1, height=lt.height + 0.1, corner_radius=0.08,
                                        stroke_color=QUESTION_C, stroke_width=2.5).move_to(lt)
            letter = VGroup(lt, lt_frame).move_to([-3.4, -2.2, 0])
            self.play(FadeIn(letter, shift=RIGHT * 0.3), run_time=0.6)
            host_hl = SurroundingRectangle(lt.rows[1], buff=0.06, color=PORT_C, corner_radius=0.05
                                           ).set_fill(PORT_C, 0.2)
            peek = eye(S.WHITE, 0.5).next_to(letter, RIGHT, buff=0.3).shift(UP * 0.15)
            self.play(FadeIn(host_hl), FadeIn(peek, scale=0.6), run_time=0.6)
            # the token goes through door 443, past the rule, to the clipboard row
            tok = mini_letter().move_to(d443.frame.get_center())
            self.play(FadeIn(tok, scale=0.6), run_time=0.3)
            self.play(tok.animate.move_to(rule.frame.get_center()), Indicate(rule.frame, color=GUESS_C),
                      run_time=0.8)
            self.play(tok.animate.move_to(cb.rows[0].get_left() + LEFT * 0.35), run_time=0.7)
            self.play(Flash(cb.rows[0][0], color=OK_C, flash_radius=0.25), run_time=0.4)
            vo.wait_until("It never checks who sent it")
            who = chip("who sent it?", ERR_C, size=22, mono_font=False).move_to([2.3, -2.2, 0])
            st = strike(who, ERR_C)
            self.play(FadeIn(who), run_time=0.4)
            self.play(Create(st), Indicate(lt.rows[2], color=S.GREY), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the two-row canary (key deploy, 11-12)
        with self.voiceover(SAY[2]) as vo:
            keep = VGroup(tr)
            self.play(*[FadeOut(m) for m in self.mobjects if m is not tr], run_time=0.6)
            desk_s = VGroup(RoundedRectangle(width=2.8, height=1.0, corner_radius=0.1, stroke_color=AWS_BOX_C,
                                             stroke_width=2.5).set_fill(AWS_BOX_C, 0.06),
                            mono("load balancer", 20, S.WHITE))
            desk_s[1].move_to(desk_s[0])
            desk_s.move_to([-4.9, 0.9, 0])
            ROWS2 = [("old task · no key check", "healthy"), ("new task · key check", "healthy")]
            cb1 = board([ROWS2[0]], width=4.8).move_to([1.6, 0.9, 0])
            cb2 = board(ROWS2, width=4.8).move_to([1.6, 0.9, 0])
            cb1.rows[0][0].set_color(OK_C)
            # UTC strip
            xs = [-5.0, -1.8, 1.6, 4.8]
            base = Line([-5.6, -2.3, 0], [5.6, -2.3, 0], color=S.GREY, stroke_width=2.5)
            ticks = VGroup()
            for x, (t, what) in zip(xs, KEY_DEPLOY):
                short = {"update sent": "update sent", "steady state": "steady state",
                         "old task drained": "old drained"}.get(what, "new task")
                ticks.add(VGroup(Line([x, -2.4, 0], [x, -2.2, 0], color=S.GREY, stroke_width=2.5),
                                 mono(t, 20, S.WHITE).move_to([x, -1.95, 0]),
                                 serif(short, 20, S.GREY).move_to([x, -2.65, 0])))
            utc = VGroup(sans("UTC · Nov 12", 20, S.GREY), evidence_tag("notes")).arrange(RIGHT, buff=0.2)
            utc.move_to([0, -3.15, 0])
            marker = Triangle(color=QUESTION_C).set_fill(QUESTION_C, 1).scale(0.1).rotate(PI)
            marker.move_to([xs[0], -1.68, 0])
            self.play(FadeIn(desk_s), FadeIn(cb1), Create(base), FadeIn(ticks[0]), FadeIn(utc), FadeIn(marker),
                      run_time=0.8)
            vo.wait_until("During the key deploy")
            self.play(marker.animate.move_to([xs[1], -1.68, 0]), FadeIn(ticks[1]), run_time=0.7)
            self.play(ReplacementTransform(cb1, cb2), run_time=0.7)
            span = VGroup(Line([xs[1], -1.45, 0], [xs[2], -1.45, 0], color=QUESTION_C, stroke_width=3),
                          serif("about eight minutes, two workers", 20, QUESTION_C).move_to([0, -1.2, 0]))
            span[1].set_x((xs[1] + xs[2]) / 2)
            self.play(FadeIn(span), run_time=0.5)
            vo.wait_until("The new one checks the key")
            gate = VGroup(RoundedRectangle(width=0.5, height=0.36, corner_radius=0.05, stroke_color=S.WHITE,
                                           stroke_width=2), sans("key", 20, S.WHITE))
            gate[1].move_to(gate[0])
            gate.next_to(cb2.board, RIGHT, buff=0.15).match_y(cb2.rows[1])
            self.play(FadeIn(gate), Indicate(cb2.rows[1], color=OK_C), run_time=0.7)
            vo.wait_until("The old one was built")
            nogate = VGroup(RoundedRectangle(width=0.5, height=0.36, corner_radius=0.05, stroke_color=ERR_C,
                                             stroke_width=2).set_stroke(opacity=0.6), mark_bad(0.2))
            nogate.next_to(cb2.board, RIGHT, buff=0.15).match_y(cb2.rows[0])
            self.play(FadeIn(nogate), Indicate(cb2.rows[0], color=ERR_C), run_time=0.7)

            vo.wait_until("For three minutes")
            canary = chip("5 % → new, for 3 minutes (E8's canary)", S.GREY, size=20, mono_font=False)
            canary.next_to(desk_s, DOWN, buff=0.35).align_to(desk_s, LEFT)
            self.play(FadeIn(canary), run_time=0.4)
            start = desk_s.get_right() + RIGHT * 0.1
            toks, anims = [], []
            for k in range(20):
                row = cb2.rows[1] if k == 13 else cb2.rows[0]
                d = Dot(radius=0.07, color=QUESTION_C).move_to(start).set_z_index(6)
                toks.append(d)
                path = Line(start, row[0].get_left() + LEFT * 0.1)
                anims.append(Succession(FadeIn(d, run_time=0.05), MoveAlongPath(d, path, run_time=0.8),
                                        FadeOut(d, run_time=0.1)))
            self.play(LaggedStart(*anims, lag_ratio=0.12), run_time=3.2)

            vo.wait_until("Then the old row drained")
            self.play(marker.animate.move_to([xs[2], -1.68, 0]), FadeIn(ticks[2]), run_time=0.6)
            self.play(cb2.rows[0][0].animate.set_color(DRAIN_C), cb2.rows[0][1].animate.set_color(DRAIN_C),
                      run_time=0.6)
            drain = sans("draining", 20, DRAIN_C).next_to(nogate, RIGHT, buff=0.12)
            self.play(FadeIn(drain), run_time=0.4)
            vo.wait_until("removed")
            cb3 = board([ROWS2[1]], width=4.8)
            cb3.move_to(cb2).align_to(cb2, UP)
            self.play(FadeOut(cb2.rows[0], shift=LEFT * 0.4), FadeOut(nogate), FadeOut(drain), run_time=0.5)
            self.play(ReplacementTransform(VGroup(cb2.board, cb2.submobjects[1], cb2.submobjects[2]), cb3),
                      gate.animate.match_y(cb3.rows[0]), run_time=0.6)
            self.play(marker.animate.move_to([xs[3], -1.68, 0]), FadeIn(ticks[3]), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- quick check q3
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not tr], run_time=0.5)
            qc = quick_check("At 03:50 UTC a keyless /retrieve\ncame back 200. Bug?", width=8.0, size=30)
            qc.move_to([0, 0.6, 0])
            self.play(FadeIn(qc, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- answer: the old worker answered
        with self.voiceover(SAY[4]) as vo:
            ans = answer_card("No: the receptionist picked the old worker,\nwhose code had no key check.",
                              width=9.0, size=26).move_to([0, 2.0, 0])
            self.play(ReplacementTransform(qc, ans), run_time=0.6)
            desk_a = VGroup(RoundedRectangle(width=2.8, height=1.0, corner_radius=0.1, stroke_color=AWS_BOX_C,
                                             stroke_width=2.5).set_fill(AWS_BOX_C, 0.06),
                            mono("load balancer", 20, S.WHITE))
            desk_a[1].move_to(desk_a[0])
            desk_a.move_to([-3.9, -0.6, 0])
            cba = board([("old task · no key check", "healthy"), ("new task · key check", "healthy")],
                        width=4.8).move_to([1.9, -0.6, 0])
            when = chip("03:50 UTC", QUESTION_C, size=22).next_to(desk_a, UP, buff=0.3)
            inf = VGroup(inferred(size=20), serif("for any one call · the timeline is TEAM NOTES", 20, GUESS_C)
                         ).arrange(RIGHT, buff=0.15).move_to([0, -2.6, 0])
            self.play(FadeIn(desk_a), FadeIn(cba), FadeIn(when), run_time=0.6)
            tok = mini_letter().move_to(desk_a.get_left() + LEFT * 0.45)
            nokey = sans("no key", 20, QUESTION_C).next_to(tok, DOWN, buff=0.1)
            self.play(FadeIn(tok), FadeIn(nokey), run_time=0.3)
            self.play(tok.animate.move_to(desk_a.get_center()), FadeOut(nokey), run_time=0.5)
            self.play(tok.animate.move_to(cba.rows[0].get_left() + LEFT * 0.35), run_time=0.7)
            ok = status_badge(200).next_to(cba.board, RIGHT, buff=0.25).match_y(cba.rows[0])
            self.play(FadeIn(ok, scale=0.6), FadeIn(inf), run_time=0.5)
            back = ok.copy()
            self.play(back.animate.move_to(desk_a.get_left() + LEFT * 0.6), FadeOut(tok), run_time=0.8)
            vo.wait_until("That's why the team tested only after steady state")
            steady = chip("tested after 03:56:17 steady state", OK_C, size=20, mono_font=False)
            steady.move_to([0, -1.8, 0])
            self.play(FadeIn(steady, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("and why one address can give different answers")
            self.play(Indicate(cba.rows[0], color=QUESTION_C), Indicate(cba.rows[1], color=QUESTION_C),
                      run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
