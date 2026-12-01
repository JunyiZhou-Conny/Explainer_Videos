"""S09 · A key in a locker (SecretJourney, server lane).

1. "Never typed, pasted or committed" (struck chips). Step 9 of the runbook in a GREY terminal; the inner
   $(openssl rand -hex 24) closes into a box; 48 dots (count MEASURED, characters never shown) fall into the
   padlocked locker ac215/retrieve-api-key (born-on 11-12 02:02 UTC, TEAM NOTES).
2. The locker hands out a claim ticket: the ARN shape with <TEAM_ACCOUNT_ID> and its random tail highlighted.
3. express-service.json's secrets block: the ticket glues into valueFrom; the task definition under a magnifier
   holds the ticket, no value. Born-on chips in UTC order. Repository / image / task definition → only a ticket.
4. 03:47:01: the execution hat redeems the ticket at the locker and hangs the key in the box as CAREONEX_API_KEY.
5. Quick check q4. 6. Answer; who may open ac215/* lockers (two ECS hats, SageMaker's hat, every teammate's SSO
   badge, E5); PURPLE "a rotated secret reaches only new tasks"; GOLD $0.40 / month; course tag L23 · 21:53.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ACCOUNT, AWS_BOX_C, CONT_C, ERR_C, GUESS_C, HAT_C, HATS, JSON_LINES, KEY_C, KEY_DOTS,
                    LAPTOP_C, MONEY_C, NARRATION, OK_C, PORT_C, QUESTION_C, SECRET_NAME, SERVER_KEY_VAR, STEP9_CMD,
                    answer_card, chip, dashed_outline, evidence_tag, inferred, mark_bad, mark_ok, mono, padlock,
                    quick_check, sans, serif, strike, terminal, text_panel)

SAY = NARRATION["S09"]
CHAR_W = 0.16683                     # DejaVu Sans Mono advance at 20 pt, scene units (measured)


# ------------------------------------------------------------------ local helpers
def boxed(mob, color: str, buff: float = 0.18, fill: float = 0.95, sw: float = 2) -> VGroup:
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=0.1,
                         stroke_color=color, stroke_width=sw).set_fill(S.BG, fill).move_to(mob)
    return VGroup(r, mob)


def big_hat(size: float = 0.9, color: str = HAT_C) -> VGroup:
    brim = Line([-size * 0.62, 0, 0], [size * 0.62, 0, 0], color=color, stroke_width=5)
    crown = RoundedRectangle(width=size * 0.72, height=size * 0.5, corner_radius=size * 0.12, stroke_color=color,
                             stroke_width=4).set_fill(color, 0.15)
    crown.next_to(brim, UP, buff=0)
    band = Line(crown.get_corner(DL) + UP * size * 0.1, crown.get_corner(DR) + UP * size * 0.1, color=color,
                stroke_width=2)
    return VGroup(brim, crown, band)


def hat_row(lit: int | None) -> VGroup:
    items = []
    for i, (short, _, _) in enumerate(HATS):
        g = VGroup(big_hat(0.32), sans(short, 20, HAT_C if lit == i else S.GREY)).arrange(RIGHT, buff=0.12)
        bg = RoundedRectangle(width=g.width + 0.25, height=g.height + 0.16, corner_radius=0.08,
                              stroke_color=PORT_C if lit == i else S.GREY_DARK, stroke_width=1.5)
        bg.set_fill(PORT_C, 0.25 if lit == i else 0.0).move_to(g)
        items.append(VGroup(bg, g))
    row = VGroup(*items).arrange(RIGHT, buff=0.35)
    lab = sans("who is it?", 20, S.GREY)
    return VGroup(lab, row).arrange(RIGHT, buff=0.3).move_to([0, 3.25, 0])


def robot(label: str, color: str = AWS_BOX_C, s: float = 1.0) -> VGroup:
    head = RoundedRectangle(width=0.95 * s, height=0.65 * s, corner_radius=0.1, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.15)
    eyes = VGroup(Dot(radius=0.07 * s, color=color), Dot(radius=0.07 * s, color=color)).arrange(RIGHT, buff=0.25 * s)
    eyes.move_to(head)
    body = RoundedRectangle(width=1.2 * s, height=0.85 * s, corner_radius=0.1, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.08)
    body.next_to(head, DOWN, buff=0.08)
    lab = sans(label, 20, color).next_to(body, DOWN, buff=0.1)
    g = VGroup(head, eyes, body, lab)
    g.head, g.body = head, body
    return g


def key_icon(s: float = 0.45, dots: bool = False) -> VGroup:
    ring = Circle(radius=s * 0.22, stroke_color=KEY_C, stroke_width=3)
    shaft = Line(ring.get_right(), ring.get_right() + RIGHT * s * 0.7, color=KEY_C, stroke_width=3)
    t1 = Line(shaft.get_end(), shaft.get_end() + DOWN * s * 0.18, color=KEY_C, stroke_width=3)
    t2 = Line(shaft.get_end() + LEFT * s * 0.2, shaft.get_end() + LEFT * s * 0.2 + DOWN * s * 0.14, color=KEY_C,
              stroke_width=3)
    g = VGroup(ring, shaft, t1, t2)
    if dots:
        g.add(mono(KEY_DOTS, 20, KEY_C).next_to(shaft, RIGHT, buff=0.1))
    return g


def locker_box(w: float = 4.1, h: float = 1.5) -> VGroup:
    box = RoundedRectangle(width=w, height=h, corner_radius=0.08, stroke_color=AWS_BOX_C,
                           stroke_width=3).set_fill(AWS_BOX_C, 0.08)
    lock = padlock(0.4).move_to(box.get_center() + UP * 0.25)
    lab = mono(SECRET_NAME, 20, S.WHITE).next_to(lock, DOWN, buff=0.14)
    tag = sans("Secrets Manager locker", 20, AWS_BOX_C).next_to(box, UP, buff=0.08)
    g = VGroup(box, lock, lab, tag)
    g.box, g.lock, g.label = box, lock, lab
    return g


def ticket(scale_tail: bool = True) -> VGroup:
    l1 = mono(f"arn:aws:secretsmanager:us-east-1:{ACCOUNT}:", 20, QUESTION_C)
    head = mono(f"secret:{SECRET_NAME}", 20, QUESTION_C)
    tail = mono("-<6 random>", 20, PORT_C)
    l2 = VGroup(head, tail).arrange(RIGHT, buff=0.02, aligned_edge=DOWN)
    txt = VGroup(l1, l2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    r = RoundedRectangle(width=txt.width + 0.6, height=txt.height + 0.35, corner_radius=0.04,
                         stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 1)
    txt.move_to(r)
    notches = VGroup(Circle(radius=0.09, stroke_width=0).set_fill(S.BG, 1).move_to(r.get_left()),
                     Circle(radius=0.09, stroke_width=0).set_fill(S.BG, 1).move_to(r.get_right()))
    hdr = sans("claim ticket · the secret's ARN", 20, S.GREY).next_to(r, UP, buff=0.08).align_to(r, LEFT)
    g = VGroup(r, notches, txt, hdr)
    g.frame, g.tail, g.hdr = r, tail, hdr
    return g


def mini_ticket(w: float = 0.7, h: float = 0.36) -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.03, stroke_color=S.WHITE,
                         stroke_width=2).set_fill(QUESTION_C, 0.35)
    lines = VGroup(*[Line(LEFT * w * 0.3, RIGHT * w * 0.3, color=S.BG, stroke_width=2) for _ in range(2)]
                   ).arrange(DOWN, buff=h * 0.22).move_to(r)
    return VGroup(r, lines).set_z_index(6)


def task_box(dim: bool = True, w: float = 2.8, h: float = 1.6, label: str = "retrieve") -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=CONT_C if not dim else S.GREY,
                         stroke_width=2.5).set_fill(CONT_C, 0.05 if dim else 0.3)
    lab = mono(label, 22, S.GREY if dim else S.WHITE).move_to(r.get_top() + DOWN * 0.28)
    out = dashed_outline(r, AWS_BOX_C, buff=0.15)
    g = VGroup(out, r, lab)
    g.frame, g.label, g.outline = r, lab, out
    return g


def born(time: str, what: str, color: str = S.GREY) -> VGroup:
    t = mono(time, 20, QUESTION_C)
    w = serif(what, 20, S.WHITE)
    inner = VGroup(t, w).arrange(DOWN, buff=0.06)
    r = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.22, corner_radius=0.1,
                         stroke_color=color, stroke_width=1.8).set_fill(color, 0.06).move_to(inner)
    return VGroup(r, inner)


def badge(s: float = 1.0) -> VGroup:
    card = RoundedRectangle(width=0.5 * s, height=0.68 * s, corner_radius=0.06, stroke_color=HAT_C,
                            stroke_width=2.5).set_fill(HAT_C, 0.1)
    head = Circle(radius=0.1 * s, stroke_color=HAT_C, stroke_width=2).move_to(card.get_center() + UP * 0.12 * s)
    line = Line(LEFT * 0.14 * s, RIGHT * 0.14 * s, color=HAT_C, stroke_width=2).move_to(card.get_center() + DOWN * 0.14 * s)
    return VGroup(card, head, line)


class SecretJourney(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- one command, a closed box, a locker
        with self.voiceover(SAY[0]) as vo:
            q = serif("How did the key get into the box?", 34, S.WHITE).move_to([0, 2.9, 0])
            self.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("It was never typed")
            nots = VGroup(*[chip(w, S.GREY, size=22, mono_font=False) for w in ("typed", "pasted", "committed")]
                          ).arrange(RIGHT, buff=0.35).move_to([0, 2.05, 0])
            self.play(LaggedStart(*[FadeIn(n) for n in nots], lag_ratio=0.2), run_time=0.7)
            strikes = VGroup(*[strike(n, ERR_C) for n in nots])
            self.play(LaggedStart(*[Create(st) for st in strikes], lag_ratio=0.2), run_time=0.7)
            vo.wait_until("At two in the morning")
            term = terminal(STEP9_CMD, title="", size=20).move_to([-2.3, 0.4, 0])
            term.remove(term[2])
            ttl = sans("runbook step 9", 20, S.GREY).move_to(term.bar)
            lk = locker_box().move_to([4.25, 0.25, 0])
            bo = VGroup(chip("11-12 02:02 UTC", QUESTION_C, size=20, mono_font=False), evidence_tag("notes")
                        ).arrange(RIGHT, buff=0.15).next_to(lk, DOWN, buff=0.2).align_to(lk.box, RIGHT)
            self.play(FadeOut(q), nots.animate.shift(UP * 0.75), strikes.animate.shift(UP * 0.75), run_time=0.4)
            self.play(FadeIn(term.bar), FadeIn(term[1]), FadeIn(ttl), FadeIn(term.body.bg), run_time=0.4)
            for r in term.rows:
                self.play(AddTextLetterByLetter(r), run_time=0.5)
            self.play(FadeIn(lk), FadeIn(bo), run_time=0.5)
            vo.wait_until("one command rolled")
            row = term.rows[2]
            line = STEP9_CMD[2]
            lead = len(line) - len(line.lstrip(" "))
            i0 = line.index("$(") - lead
            inner_len = len("$(openssl rand -hex 24)")
            cw = row.width / len(line.strip())
            box = Rectangle(width=inner_len * cw + 0.1, height=row.height + 0.16, stroke_color=S.WHITE,
                            stroke_width=2.5)
            box.move_to([row.get_left()[0] + (i0 + inner_len / 2) * cw, row.get_center()[1], 0])
            self.play(Create(box), run_time=0.5)
            shut = box.copy().set_fill(S.GREY_DARK, 1).set_stroke(S.WHITE, 2.5)
            shut_l = sans("closed box", 20, S.WHITE).move_to(box)
            dice = VGroup(sans("24 random bytes", 20, QUESTION_C)).next_to(term, DOWN, buff=0.2).align_to(term, LEFT)
            self.play(FadeIn(shut), FadeIn(shut_l), FadeIn(dice), run_time=0.6)
            vo.wait_until("and wrote them straight into")
            dots = VGroup(*[Dot(radius=0.045, color=S.WHITE) for _ in range(48)]).arrange_in_grid(4, 12, buff=0.1)
            dots.move_to(box).set_z_index(7)
            self.play(FadeIn(dots, scale=0.5), run_time=0.3)
            dst = lk.box.get_center() + DOWN * 0.35
            anims = []
            for k, d in enumerate(dots):
                end = dst + np.array([(k % 12 - 5.5) * 0.12, (k // 12 - 1.5) * 0.08, 0])
                anims.append(MoveAlongPath(d, ArcBetweenPoints(d.get_center(), end, angle=-1.0)))
            self.play(LaggedStart(*anims, lag_ratio=0.03), run_time=2.2)
            cnt = VGroup(sans("48 characters, never shown", 20, S.WHITE), evidence_tag("measured")
                         ).arrange(DOWN, buff=0.1, aligned_edge=RIGHT).next_to(bo, DOWN, buff=0.15)
            cnt.align_to(lk.box, RIGHT)
            self.play(FadeOut(dots), Indicate(lk.lock, color=HAT_C, scale_factor=1.3), FadeIn(cnt), run_time=0.8)
            vo.wait_until("It did that inside a nested command")
            scr = chip("screen: nothing printed", OK_C, size=20, mono_font=False).next_to(dice, RIGHT, buff=0.4)
            self.play(Indicate(VGroup(shut, shut_l), color=S.WHITE, scale_factor=1.06), FadeIn(scr), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the claim ticket
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(nots, strikes, term, ttl, box, shut, shut_l, dice, scr, cnt, bo)), run_time=0.5)
            self.play(lk.animate.move_to([-3.6, 1.6, 0]), run_time=0.6)
            tk = ticket().move_to([0.6, -0.6, 0])
            self.play(FadeIn(tk, shift=DOWN * 0.4), run_time=0.8)
            vo.wait_until("with a random tail")
            hl = SurroundingRectangle(tk.tail, buff=0.05, color=PORT_C, corner_radius=0.04)
            tl = sans("added by AWS", 20, PORT_C).next_to(hl, DOWN, buff=0.12)
            self.play(Create(hl), FadeIn(tl), run_time=0.6)
            vo.wait_until("A ticket can be written anywhere")
            notk = VGroup(key_icon(0.5), mark_bad(0.3)).arrange(RIGHT, buff=0.12)
            nl = VGroup(notk, serif("not the secret: safe to write down", 22, S.WHITE)).arrange(RIGHT, buff=0.2)
            nl.move_to([0.6, -2.5, 0])
            self.play(FadeIn(nl), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- into the JSON, into the task definition
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(hl, tl, nl, lk)), run_time=0.4)
            jl = [ln[8:] if ln.startswith("        ") else ln for ln in JSON_LINES[19:25]]
            jp = text_panel(jl, size=20, t2c={"<API_KEY_SECRET_ARN>": QUESTION_C, SERVER_KEY_VAR: KEY_C})
            jp.move_to([-3.3, 1.45, 0])
            jt = sans("express-service.json · secrets", 20, S.GREY).next_to(jp, UP, buff=0.08).align_to(jp, LEFT)
            self.play(FadeIn(jp), FadeIn(jt), run_time=0.8)
            vrow = jp.rows[3]
            hlv = SurroundingRectangle(vrow, buff=0.05, color=QUESTION_C, corner_radius=0.04)
            mt = mini_ticket().move_to(tk)
            self.play(FadeIn(mt), FadeOut(tk), run_time=0.4)
            self.play(mt.animate.move_to(vrow.get_right() + RIGHT * 0.5), Create(hlv), run_time=0.9)
            vo.wait_until("So the task definition holds")
            td = VGroup(sans("task definition", 22, AWS_BOX_C),
                        VGroup(mono(SERVER_KEY_VAR, 20, KEY_C), mono("←", 20, S.WHITE), mini_ticket(0.6, 0.3)
                               ).arrange(RIGHT, buff=0.15)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            td = boxed(td, AWS_BOX_C, buff=0.2).move_to([3.4, 0.9, 0])
            mt2 = mt.copy()
            self.play(FadeIn(td[0]), FadeIn(td[1][0]), FadeIn(td[1][1][:2]), run_time=0.5)
            self.play(mt2.animate.move_to(td[1][1][2]).scale(0.85), run_time=0.7)
            self.remove(mt2)
            self.add(td[1][1][2])
            lens = Circle(radius=0.55, stroke_color=S.WHITE, stroke_width=3).move_to(td[1][1][2].get_center())
            handle = Line(lens.point_at_angle(-PI / 4), lens.point_at_angle(-PI / 4) + np.array([0.35, -0.35, 0]),
                          color=S.WHITE, stroke_width=5)
            nv = sans("no value here", 22, OK_C).next_to(td, DOWN, buff=0.45)
            self.play(Create(lens), Create(handle), run_time=0.5)
            self.play(FadeIn(nv), run_time=0.4)
            chain = VGroup(born("02:02", "secret created"), born("03:33", "key check 5eba552"),
                           born("03:45", "secrets block 0d0ce6f"), born("03:46:32", "deploy")
                           ).arrange(RIGHT, buff=0.45).move_to([0, -1.35, 0])
            carr = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.05, color=S.GREY, stroke_width=2,
                                  max_tip_length_to_length_ratio=0.35) for a, b in zip(chain, chain[1:])])
            utc = sans("UTC · 11-12", 20, S.GREY).next_to(chain, LEFT, buff=0.2)
            if utc.get_left()[0] < -6.5:
                utc.next_to(chain, UP, buff=0.08).align_to(chain, LEFT)
            self.play(LaggedStart(*[FadeIn(c) for c in chain], lag_ratio=0.2), Create(carr), FadeIn(utc), run_time=1.2)
            vo.wait_until("Anyone reading")
            readers = VGroup(*[chip(w, S.GREY, size=20, mono_font=False) for w in
                               ("our repository", "our image", "the task definition")]).arrange(RIGHT, buff=1.2)
            outs = VGroup(*[mini_ticket(0.5, 0.28).next_to(r, RIGHT, buff=0.3) for r in readers])
            only = sans("only a ticket", 22, QUESTION_C).next_to(outs[-1], RIGHT, buff=0.2)
            VGroup(readers, outs, only).move_to([0, -2.75, 0])
            rarr = VGroup(*[Arrow(r.get_right(), o.get_left(), buff=0.05, color=S.GREY, stroke_width=2,
                                  max_tip_length_to_length_ratio=0.4) for r, o in zip(readers, outs)])
            self.play(LaggedStart(*[FadeIn(r) for r in readers], lag_ratio=0.2), run_time=0.6)
            self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(o, scale=0.5)) for a, o in zip(rarr, outs)],
                                  lag_ratio=0.3), FadeIn(only), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the execution hat redeems it
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.5)
            hr = hat_row(1)
            agent = robot("ECS agent", AWS_BOX_C).move_to([-5.2, -0.4, 0])
            hat = big_hat(0.9).move_to(agent.head.get_top() + UP * 0.22)
            lk = locker_box().move_to([-0.6, 1.4, 0])
            tb = task_box().move_to([4.4, -0.6, 0])
            when = VGroup(chip("03:47:01 UTC · a task starts", QUESTION_C, size=20, mono_font=False),
                          evidence_tag("notes")).arrange(RIGHT, buff=0.15).move_to([0, -2.9, 0])
            tick = mini_ticket().next_to(agent.body, RIGHT, buff=0.05)
            self.play(FadeIn(hr), FadeIn(agent), FadeIn(hat), FadeIn(lk), FadeIn(tb), FadeIn(when), FadeIn(tick),
                      run_time=0.7)
            whole = VGroup(agent, hat, tick)
            vo.wait_until("does the execution hat walk to the locker")
            self.play(whole.animate.move_to(lk.box.get_bottom() + DOWN * 1.6 + LEFT * 0.2), run_time=1.0)
            vo.wait_until("redeem the ticket")
            self.play(tick.animate.move_to(lk.box.get_center() + DOWN * 0.3).scale(0.8), run_time=0.6)
            self.play(Indicate(lk.lock, color=HAT_C, scale_factor=1.3), FadeOut(tick), run_time=0.6)
            ky = key_icon(0.55, dots=True).move_to(lk.box.get_center() + DOWN * 0.3)
            self.play(FadeIn(ky, scale=0.5), run_time=0.4)
            vo.wait_until("and hang the key inside the box")
            self.play(ky.animate.move_to(tb.frame.get_center() + DOWN * 0.25), run_time=1.0)
            vo.wait_until("as an environment variable")
            ev = mono(f"{SERVER_KEY_VAR} = {KEY_DOTS}", 20, KEY_C).next_to(tb.outline, UP, buff=0.12)
            self.play(FadeIn(ev, shift=UP * 0.1), Indicate(tb.frame, color=CONT_C, scale_factor=1.03), run_time=0.7)
            src = chip("auth.py reads it", S.GREY, size=20, mono_font=False).next_to(tb.outline, DOWN, buff=0.15)
            self.play(FadeIn(src), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- quick check q4
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.5)
            qc = quick_check("Where is the key written\nin our repository?", width=8.0, size=32).move_to([0, 0.5, 0])
            self.play(FadeIn(qc, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- answer; who may open the locker
        with self.voiceover(SAY[5]) as vo:
            ans = answer_card("Nowhere: only a placeholder for the ticket.", width=9.0, size=28).move_to([0, 2.75, 0])
            self.play(ReplacementTransform(qc, ans), run_time=0.6)
            vo.wait_until("Redeeming the ticket takes")
            lk = locker_box().move_to([0, 0.95, 0])
            lk_note = mono("ac215/* lockers", 20, S.GREY).next_to(lk.box, RIGHT, buff=0.2)
            self.play(FadeIn(lk), FadeIn(lk_note), run_time=0.5)
            ops = VGroup(
                VGroup(big_hat(0.55), sans("execution hat", 20, HAT_C)).arrange(DOWN, buff=0.1),
                VGroup(big_hat(0.55), sans("task hat", 20, HAT_C)).arrange(DOWN, buff=0.1),
                VGroup(big_hat(0.55), sans("SageMaker's hat", 20, HAT_C)).arrange(DOWN, buff=0.1),
                VGroup(badge(0.8), sans("every teammate's SSO badge", 20, HAT_C)).arrange(DOWN, buff=0.1),
            ).arrange(RIGHT, buff=0.7, aligned_edge=DOWN).move_to([0, -0.85, 0])
            links = VGroup(*[Line(o.get_top(), lk.box.get_bottom(), color=HAT_C, stroke_width=2, stroke_opacity=0.6)
                             for o in ops])
            for anchor, idx in [("the two ECS hats", [0, 1]), ("SageMaker's hat", [2]),
                                ("and every teammate's SSO badge", [3])]:
                vo.wait_until(anchor)
                self.play(*[FadeIn(ops[i], shift=UP * 0.15) for i in idx], *[Create(links[i]) for i in idx],
                          run_time=0.6)
            vo.wait_until("including yours")
            yours = chip("including yours", QUESTION_C, size=20, mono_font=False).next_to(ops[3], UP, buff=0.12)
            yours.shift(RIGHT * 0.6)
            self.play(FadeIn(yours), Indicate(ops[3][0], color=QUESTION_C), run_time=0.6)
            vo.wait_until("That's why episode five")
            e5 = chip("see E5: never print it", S.GREY, size=20, mono_font=False).next_to(lk.box, LEFT, buff=0.3)
            self.play(FadeIn(e5), run_time=0.4)
            vo.wait_until("One more consequence")
            rot = VGroup(inferred(size=20), serif("change the secret → only new tasks see it", 22, GUESS_C)
                         ).arrange(RIGHT, buff=0.15).move_to([0, -1.95, 0])
            self.play(FadeIn(rot, shift=UP * 0.1), run_time=0.5)
            # an old task keeps the old key; a new one picks up the new one
            vo.wait_until("The locker costs")
            cost = VGroup(Circle(radius=0.16, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35),
                          mono("$0.40 / month while it exists", 20, MONEY_C)).arrange(RIGHT, buff=0.15)
            cost.move_to([0, -2.5, 0])
            ct = VGroup(RoundedRectangle(width=1, height=1, corner_radius=0.08, stroke_color=S.GREY,
                                         stroke_width=1.2),
                        sans("Course version: AC215 L23 · 21:53 · secrets and the runner", 20, S.GREY))
            ct[0].stretch_to_fit_width(ct[1].width + 0.3).stretch_to_fit_height(ct[1].height + 0.2).move_to(ct[1])
            ct.move_to([0, -3.15, 0])
            self.play(FadeIn(cost), FadeIn(ct), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.8)
