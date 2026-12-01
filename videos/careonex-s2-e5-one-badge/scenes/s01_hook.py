"""S01 · Signed in, and not (the hook).

1. Line 1: get-caller-identity -> GREEN JSON; a grey blur wipes to the redacted ARN (TEAM NOTES).
2. Line 2: an illustration list of log groups / load balancers; two blurred careonex rows; a cursor clicks one ->
   RED AccessDeniedException (TEAM NOTES).
3. Line 3: uv run careonex-voice -> the five-line message (READ IN CODE).
4. The three lines shrink into a left column; the YELLOW question card; two GREY part chips.
Calendar ribbon at the bottom, cursor on 09-29 "M1".
"""

from manim import *

from common import (ACCOUNT, ERR_C, NARRATION, OK_C, QUESTION_C, VOICE_MESSAGE,
                    blurred_stub, card, chip, evidence_tag, mark_bad, mark_ok, mono, ribbon, sans, serif, stamp,
                    terminal)
from explainer import style as S
from explainer.scene import VoiceScene

SAY = NARRATION["S01"]

TOP_Y = 2.75     # top edge of the main panels


def cursor_glyph(color=S.WHITE) -> VMobject:
    """A mouse pointer."""
    pts = [[0, 0, 0], [0, -0.42, 0], [0.1, -0.32, 0], [0.18, -0.48, 0], [0.25, -0.45, 0], [0.17, -0.29, 0],
           [0.3, -0.29, 0]]
    return Polygon(*pts, stroke_color=S.BG, stroke_width=1.5).set_fill(color, 1).set_z_index(10)


def term(lines, title, **kw) -> VGroup:
    """The kit terminal with a 20 pt title."""
    t = terminal(lines, title=title, **kw)
    t[2].become(sans(title, 20, S.GREY).move_to(t.bar))
    return t


def mini(n: str, text: str, ok: bool) -> VGroup:
    """A small summary row for the left column: number, text, mark."""
    num = chip(n, S.GREY, size=20)
    t = serif(text, 22)
    m = mark_ok(0.26) if ok else mark_bad(0.22)
    return VGroup(num, t, m).arrange(RIGHT, buff=0.18)


class SignedInAndNot(VoiceScene):
    def construct(self):
        rib = ribbon(y=-3.15, cursor="09-29", size=20, labels=("09-29", "10-20", "11-04", "11-11", "11-26"))
        m1 = rib.flag("09-29", "M1", S.WHITE)

        # 1 ---------------------------------------------------------------- line 1: who am I?
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(rib), FadeIn(m1), run_time=0.8)
            cmd = "$ aws sts get-caller-identity --profile careonex-team"
            blur = "############"
            lines = [cmd, "{", '  "UserId": "<…>:<you>",', f'  "Account": "{blur}",',
                     f'  "Arn": "arn:aws:sts::{blur}:assumed-role/',
                     '          AWSReservedSSO_AC215_<…>/<you>"', "}"]
            term1 = term(lines, title="terminal · line 1", size=20,
                             colors={i: OK_C for i in range(1, 7)})
            term1.move_to([0, 0.55, 0]).align_to([0, TOP_Y, 0], UP)
            tag1 = evidence_tag("notes", "TEAM_SETUP.md:608-612").next_to(term1, DOWN, buff=0.3)
            self.play(FadeIn(VGroup(*term1[:3], term1.body.bg)), run_time=0.5)
            self.play(AddTextLetterByLetter(term1.rows[0]), run_time=1.6)
            vo.wait_until("and it answers")
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.08) for r in term1.rows[1:]], lag_ratio=0.15),
                      run_time=1.0)
            # the grey blur over the account digits, then the redacted placeholder
            acc_row, arn_row = term1.rows[3], term1.rows[4]
            covers = VGroup()
            for row, text in ((acc_row, f'  "Account": "{blur}",'), (arn_row, f'  "Arn": "arn:aws:sts::{blur}:assumed-role/')):
                text = text.strip()
                cw = row.width / len(text)
                x0 = row.get_left()[0] + cw * text.index(blur)
                x1 = x0 + cw * len(blur)
                covers.add(RoundedRectangle(width=x1 - x0 + 0.06, height=row.height + 0.08, corner_radius=0.05,
                                            stroke_width=0).set_fill(S.GREY, 0.85).move_to([(x0 + x1) / 2,
                                                                                           row.get_center()[1], 0]))
            self.play(FadeIn(covers), run_time=0.4)
            new_acc = mono(f'  "Account": "{ACCOUNT}",'.replace("  ", "  "), 20, OK_C)
            new_arn = mono(f'  "Arn": "arn:aws:sts::{ACCOUNT}:assumed-role/'.replace("  ", "  "), 20, OK_C)
            new_acc.move_to(acc_row, aligned_edge=LEFT)
            new_arn.move_to(arn_row, aligned_edge=LEFT)
            self.play(FadeOut(covers), ReplacementTransform(acc_row, new_acc),
                      ReplacementTransform(arn_row, new_arn), run_time=0.8)
            vo.wait_until("You are signed in")
            ok1 = mark_ok(0.5).next_to(term1.body.bg, RIGHT, buff=0.3)
            self.play(Create(ok1), FadeIn(tag1), run_time=0.6)
            self.wait(vo.remaining())

        col = VGroup(mini("1", "who am I?  answered", True),
                     mini("2", "their names: visible · read: denied", False),
                     mini("3", "voice client: “set credentials first”", False))
        col.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        col.move_to([-3.45, 0.3, 0])
        if col.width > 6.0:
            col.scale_to_fit_width(6.0)
        col.align_to([-6.4, 0, 0], LEFT)

        # 2 ---------------------------------------------------------------- line 2: names yes, read no
        with self.voiceover(SAY[1]) as vo:
            g1 = VGroup(term1, new_acc, new_arn, ok1)
            self.play(FadeOut(tag1), FadeOut(g1, shift=LEFT * 0.4), run_time=0.7)
            head = sans("log groups · load balancers", 22, S.GREY)
            rows = VGroup(
                mono("/ac215/retrieve…", 22, S.WHITE),
                blurred_stub("careonex…", size=22, width=4.2),
                blurred_stub("Careon…", size=22, width=4.2),
                mono("ac215-…", 22, S.WHITE),
            ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            body = VGroup(head, Line(LEFT * 2.6, RIGHT * 2.6, color=S.GREY_DARK, stroke_width=2), rows)
            body.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            frame = RoundedRectangle(width=6.2, height=body.height + 0.6, corner_radius=0.14,
                                     stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            frame.move_to([-3.25, 0.55, 0])
            body.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.35)
            panel = VGroup(frame, body)
            ill = stamp("illustration", S.GREY, size=18, angle=0.12).next_to(frame.get_corner(UR), DL, buff=0.1)
            ill.next_to(frame, UP, buff=0.1).align_to(frame, RIGHT)
            gloss = VGroup(serif("log group =", 22, S.GREY),
                           serif("   a folder of printed lines (E10)", 22, S.GREY),
                           serif("load balancer =", 22, S.GREY),
                           serif("   the receptionist in front of", 22, S.GREY),
                           serif("   a cloud service (E9)", 22, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            for r in (gloss[1], gloss[3], gloss[4]):
                r.shift(RIGHT * 0.3)
            gloss.next_to(frame, RIGHT, buff=0.4).align_to(frame, UP)
            tag2 = evidence_tag("notes", "TEAM_SETUP.md:474-476").next_to(frame, DOWN, buff=0.3).align_to(frame, LEFT)
            self.play(FadeIn(frame), FadeIn(head), FadeIn(body[1]), FadeIn(ill), run_time=0.6)
            self.play(FadeIn(rows[0]), FadeIn(rows[3]), FadeIn(gloss, lag_ratio=0.2), run_time=0.8)
            vo.wait_until("Between our own names")
            self.play(FadeIn(rows[1], shift=RIGHT * 0.2), FadeIn(rows[2], shift=RIGHT * 0.2), run_time=0.8)
            self.play(Indicate(rows[1][0], color=S.ORANGE), Indicate(rows[2][0], color=S.ORANGE), run_time=0.9)
            vo.wait_until("You try to read")
            cur = cursor_glyph().move_to([3.2, -1.6, 0])
            self.play(FadeIn(cur), run_time=0.3)
            self.play(cur.animate.move_to(rows[1].get_center() + RIGHT * 0.6 + DOWN * 0.15), run_time=1.0)
            self.play(rows[1].animate.set_color(ERR_C), Flash(cur.get_corner(UL), color=ERR_C, line_length=0.15),
                      run_time=0.5)
            vo.wait_until("Access denied")
            err = chip("AccessDeniedException", ERR_C, size=24, fill=0.2)
            err.next_to(gloss, DOWN, buff=0.5).align_to(gloss, LEFT)
            self.play(FadeIn(err, scale=1.2), FadeIn(tag2), run_time=0.5)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- line 3: "set credentials first"
        with self.voiceover(SAY[2]) as vo:
            g2 = VGroup(panel, ill, gloss, cur, err)
            self.play(FadeOut(tag2), FadeOut(g2), run_time=0.6)
            lines3 = ["$ uv run careonex-voice", *VOICE_MESSAGE]
            term3 = term(lines3, title="terminal · line 3", size=20,
                             colors={1: ERR_C, 2: S.WHITE, 3: S.WHITE, 4: S.WHITE, 5: ERR_C})
            term3.move_to([0, 0.6, 0])
            tag3 = evidence_tag("code", "providers/__init__.py:44-49").next_to(term3, DOWN, buff=0.3)
            self.play(FadeIn(VGroup(*term3[:3], term3.body.bg)), run_time=0.4)
            self.play(AddTextLetterByLetter(term3.rows[0]), run_time=1.1)
            vo.wait_until("and it tells you")
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.08) for r in term3.rows[1:]], lag_ratio=0.2),
                      FadeIn(tag3), run_time=1.4)
            vo.wait_until("As if you were")
            self.play(Indicate(term3.rows[1], color=ERR_C, scale_factor=1.04), run_time=0.9)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- the question card
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(tag3), FadeOut(term3, shift=LEFT * 0.4), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in col], lag_ratio=0.3), run_time=1.2)
            q = card("Signed in.\nCan see their names.\nCan't read them.\nYour own app says\nyou're not signed in.",
                     color=QUESTION_C, width=5.2, size=28)
            q.move_to([3.6, 0.75, 0])
            self.play(FadeIn(q, shift=LEFT * 0.2), run_time=0.8)
            vo.wait_until("Whose building")
            who = serif("Whose building is this?", 34, QUESTION_C).next_to(q, DOWN, buff=0.35)
            if who.get_right()[0] > 6.5:
                who.shift(LEFT * (who.get_right()[0] - 6.5))
            self.play(Write(who), run_time=1.0)
            vo.wait_until("By the end")
            parts = VGroup(chip("Part 1 · the badge", S.GREY, size=22, mono_font=False, fill=0.08),
                           chip("Part 2 · the doors", S.GREY, size=22, mono_font=False, fill=0.08)
                           ).arrange(RIGHT, buff=0.4)
            parts.move_to([0, 3.15, 0])
            self.play(FadeIn(parts, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("You will also know")
            self.play(Indicate(parts[1], color=S.WHITE), run_time=1.0)
            self.wait(vo.remaining())
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
