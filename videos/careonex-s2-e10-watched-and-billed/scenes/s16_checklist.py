"""S16 · Your cost checklist.

1. Column 1 "You can · read-only · free": a terminal types the two describe-budget calls (a limit / actual / forecast
   table prints, values blurred: not captured), `export ACCT=$(…)` gets a RED "never echo" sticky, then
   `ecs list-services` prints [] (expect none) and `list-training-jobs` prints 0. The terminal folds into a column.
2. Column 2 "Ask the owner (Nadir)": a dotted "ask" line runs to Nadir (WHITE glyph with key); three padlocked rows:
   Cost Explorer by service (settles ≈ $79–92, INFERRED), the $200 budget, AWS/Billing EstimatedCharges (RED sign).
3. Column 3 RED "Never, even though your role allows it": set-alarm-state (an envelope flies out), delete-alarms (a
   detector vanishes), get-secret-value (a masked secret flashes RED). GREY card: AGENTS.md rule 3; exercise 5 card.
   Ponder P4.
4. Answer: allowed is not harmless; the 03:00:22 envelope flies to the team again. M4 lens: no AWS added; the one AWS
   action was switching the taxi off (A7); the meter reads "stopped 11-26".
"""

from manim import *

from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene
from common import (AGENTS_RULE_3, AWS_C, ERR_C, GUESS_C, M3_TOTAL, MONEY_C, NARRATION, OK_C, S, SNS_TOPIC,
                    envelope, evidence_tag, key_glyph, mail_tray, mark_ok, meter_reading, mono, p2_tracker, padlock,
                    person, sans, serif, set_state, smoke_detector, taxi_meter)

SAY = NARRATION["S16"]
SZ = 20
COL_X = [-4.45, 0.0, 4.45]
COL_W = 4.2
COL_TOP = 2.85


def red_sticky(text, size=SZ):
    t = sans(text, size, S.BG, weight="BOLD")
    bg = Rectangle(width=t.width + 0.3, height=t.height + 0.22, stroke_width=0).set_fill(ERR_C, 0.95).move_to(t)
    return VGroup(bg, t).rotate(-0.06)


def blur_bar(width=1.1):
    """A value nobody has captured yet: a soft GREY smear."""
    g = VGroup(*[RoundedRectangle(width=width * f, height=0.2, corner_radius=0.08, stroke_width=0)
                 .set_fill(S.GREY, o) for f, o in ((1.0, 0.18), (0.8, 0.28), (0.55, 0.4))])
    return g


def col_header(title, sub, color, x):
    frame = RoundedRectangle(width=COL_W, height=0.95, corner_radius=0.12, stroke_color=color,
                             stroke_width=2.5).set_fill(color, 0.1)
    t = VGroup(sans(title, 24, color, weight="BOLD"), serif(sub, SZ, S.GREY)).arrange(DOWN, buff=0.05)
    if t.width > COL_W - 0.3:
        t.scale_to_fit_width(COL_W - 0.3)
    frame.move_to([x, COL_TOP - 0.475, 0])
    t.move_to(frame)
    return VGroup(frame, t)


def item(cmd_lines, note, note_color, x, y, icon=None, mono_cmd=True):
    """One checklist row: a command (or a thing) over a short note; optional icon on the right."""
    f = mono if mono_cmd else serif
    cmd = VGroup(*[f(ln, SZ, S.WHITE) for ln in cmd_lines]).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
    nt = serif(note, SZ + 2, note_color) if note else VGroup()
    body = VGroup(cmd, nt).arrange(DOWN, buff=0.08, aligned_edge=LEFT) if note else VGroup(cmd)
    room = COL_W - 0.3 - (0.6 if icon is not None else 0)
    if body.width > room:
        body.scale_to_fit_width(room)
    body.move_to([x, y, 0]).align_to([x - COL_W / 2 + 0.15, 0, 0], LEFT)
    g = VGroup(body)
    g.cmd, g.note = cmd, nt
    if icon is not None:
        icon.move_to([x + COL_W / 2 - 0.35, body.get_center()[1], 0])
        g.add(icon)
    g.icon = icon
    return g


def fix_meter(m):
    """The kit's meter labels are 18 pt; redraw them at 20 pt (METER in GOLD over the display's left edge)."""
    for i, sub in enumerate(list(m.submobjects)):
        if isinstance(sub, Text) and sub.font_size < SZ - 0.5:
            if sub.text == "METER":
                new = sans("METER", SZ, MONEY_C).next_to(m.display, UP, buff=0.08).align_to(m.display, LEFT)
            else:
                new = mono(sub.text.replace("passengers:", "passengers: "), SZ, S.WHITE)
                new.next_to(m.display, UP, buff=0.08).align_to(m.display, RIGHT)
            m.submobjects[i] = new
    return m


ROW_Y = [1.35, 0.25, -0.85]


class CostChecklist(VoiceScene):
    def construct(self):
        trk = p2_tracker("who sees it", size=SZ).shift(DOWN * 0.26)
        self.add(trk)

        # ------------------------------------------------------------ 1: what you can check yourself
        hdr1 = col_header("You can", "read-only · free", S.WHITE, COL_X[0])
        big_hdr = VGroup(sans("You can · read-only · free", 30, S.WHITE, weight="BOLD"),
                         serif("tonight, in two minutes, without asking anyone", 24, S.GREY)
                         ).arrange(DOWN, buff=0.08).move_to([0, 2.5, 0])
        lines = ['$ export ACCT=$(…)',
                 '$ aws budgets describe-budget \\',
                 '    --account-id "$ACCT" \\',
                 '    --budget-name AC215-Bedrock-Monthly \\',
                 '    --query …',
                 '  (and AC215-SageMaker-Monthly)',
                 '$ aws ecs list-services --cluster default',
                 '$ aws sagemaker list-training-jobs \\',
                 '    --status-equals InProgress']
        rows = VGroup(*[mono(ln.replace("    ", "\u00a0" * 4).replace("  (", "\u00a0\u00a0("), SZ, S.GREY if i == 5 else S.WHITE,
                             t2c={"AC215-Bedrock-Monthly": MONEY_C, "AC215-SageMaker-Monthly": MONEY_C,
                                  "ACCT": S.YELLOW})
                        for i, ln in enumerate(lines)]).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
        for i in (2, 3, 4, 8):          # continuation lines: Text drops leading spaces, so indent by hand
            rows[i].shift(RIGHT * 0.45)
        for i in (5,):
            rows[i].shift(RIGHT * 0.2)
        tbg = RoundedRectangle(width=rows.width + 0.5, height=rows.height + 0.5, corner_radius=0.14,
                               stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
        tbg.move_to([-2.35, -0.5, 0])
        rows.move_to(tbg)
        bar = RoundedRectangle(width=tbg.width, height=0.32, corner_radius=0.1, stroke_width=0
                               ).set_fill(S.GREY_DARK, 1).next_to(tbg, UP, buff=-0.02)
        tl = sans("terminal", 18 + 2, S.GREY).move_to(bar)
        term = VGroup(bar, tl, tbg)

        # the budget table (values blurred until captured)
        tx = 4.25
        tab_rows = VGroup()
        for name in ("limit", "actual", "forecast"):
            r = VGroup(serif(name, SZ + 2, S.WHITE), blur_bar(1.1)).arrange(RIGHT, buff=0.3)
            r[0].set_width(r[0].width)
            tab_rows.add(r)
        for r in tab_rows:
            r[1].next_to(r[0], RIGHT, buff=0.3)
        tab_rows.arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        for r in tab_rows:
            r[1].move_to([tab_rows.get_left()[0] + 1.75, r[0].get_center()[1], 0])
        tab_bg = RoundedRectangle(width=3.3, height=tab_rows.height + 0.4, corner_radius=0.1,
                                  stroke_color=MONEY_C, stroke_width=2)
        tab = VGroup(tab_bg, tab_rows)
        tab_rows.move_to(tab_bg)
        tab.move_to([tx, rows[2].get_center()[1] + 0.05, 0])
        tab_note = serif("values: not captured", SZ, S.GREY).next_to(tab_bg, DOWN, buff=0.08)

        out_ecs = VGroup(mono('"serviceArns": []', SZ, S.WHITE), serif("expect none", SZ + 2, OK_C)
                         ).arrange(DOWN, buff=0.05, aligned_edge=LEFT).move_to([tx, rows[6].get_center()[1] + 0.1, 0])
        out_sm = VGroup(mono('InProgress: 0', SZ, S.WHITE), serif("expect 0", SZ + 2, OK_C)
                        ).arrange(DOWN, buff=0.05, aligned_edge=LEFT).move_to([tx, rows[7].get_center()[1] - 0.2, 0])
        out_ecs.align_to(tab_bg, LEFT)
        out_sm.align_to(tab_bg, LEFT)

        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(big_hdr, shift=DOWN * 0.1), run_time=0.6)
            self.play(FadeIn(term), run_time=0.5)
            vo.wait_until("First, the two budgets")
            for i in (1, 2, 3, 4):
                self.play(AddTextLetterByLetter(rows[i], time_per_char=0.012), run_time=0.45)
            self.play(FadeIn(rows[5]), run_time=0.3)
            # the response travels to the table
            pkt = Dot(rows[4].get_right() + RIGHT * 0.2, radius=0.08, color=MONEY_C)
            self.play(FadeIn(pkt), run_time=0.15)
            self.play(pkt.animate.move_to(tab_bg.get_left()), run_time=0.5)
            self.play(FadeOut(pkt), Create(tab_bg), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in tab_rows], lag_ratio=0.3),
                      FadeIn(tab_note), run_time=0.9)
            vo.wait_until("Keep the account number")
            self.play(AddTextLetterByLetter(rows[0], time_per_char=0.02), run_time=0.4)
            stk = red_sticky("never echo it").next_to(rows[0], RIGHT, buff=0.5)
            self.play(FadeIn(stk, scale=1.3), run_time=0.4)
            vo.wait_until("Second, is anything")
            meter = fix_meter(taxi_meter("?", sub="by the hour?", width=1.6, size=26, passengers=None))
            meter.move_to([tx + 0.3, 2.3, 0])
            self.play(big_hdr.animate.shift(LEFT * 2.2), FadeIn(meter), run_time=0.6)
            vo.wait_until("List the E C S")
            self.play(AddTextLetterByLetter(rows[6], time_per_char=0.012), run_time=0.5)
            self.play(FadeIn(out_ecs[0], shift=RIGHT * 0.15), run_time=0.4)
            self.play(FadeIn(out_ecs[1]), run_time=0.3)
            vo.wait_until("List the training jobs")
            self.play(AddTextLetterByLetter(rows[7], time_per_char=0.012), run_time=0.4)
            self.play(AddTextLetterByLetter(rows[8], time_per_char=0.012), run_time=0.35)
            self.play(FadeIn(out_sm[0], shift=RIGHT * 0.15), run_time=0.4)
            self.play(FadeIn(out_sm[1]), Transform(meter.reading, meter_reading(meter, "off", 26)),
                      run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 1.4))
            # fold the terminal into column 1
            c1 = VGroup(
                item(["describe-budget × 2"], "limit · actual · forecast", MONEY_C, COL_X[0], ROW_Y[0]),
                item(["ecs list-services"], "expect none", OK_C, COL_X[0], ROW_Y[1]),
                item(["list-training-jobs"], "expect 0", OK_C, COL_X[0], ROW_Y[2]))
            c1_stk = red_sticky("never echo $ACCT", 18 + 2).move_to([COL_X[0], -1.75, 0])
            self.play(FadeOut(VGroup(term, rows, tab, tab_note, out_ecs, out_sm, meter, stk), scale=0.6,
                              target_position=[COL_X[0], 0.2, 0]),
                      ReplacementTransform(big_hdr, hdr1), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(c) for c in c1], lag_ratio=0.2), FadeIn(c1_stk), run_time=0.6)

        # ------------------------------------------------------------ 2: ask the owner
        hdr2 = col_header("Ask the owner", "Nadir has the key", S.WHITE, COL_X[1])
        nad_icon = VGroup(person(None, 0.5), key_glyph(0.3)).arrange(RIGHT, buff=0.05)
        nad_icon.scale(0.8).move_to(hdr2[0].get_right() + LEFT * 0.45)
        hdr2[1].shift(LEFT * 0.25)
        c2 = VGroup(
            item(["Cost Explorer by service", "11-11 → 11-26"], f"settles {M3_TOTAL}", GUESS_C, COL_X[1], ROW_Y[0],
                 icon=padlock(0.36), mono_cmd=False),
            item(["the $200 budget"], "details unknown", S.GREY, COL_X[1], ROW_Y[1],
                 icon=padlock(0.36), mono_cmd=False),
            item(["AWS/Billing", "EstimatedCharges"], "", S.GREY, COL_X[1], ROW_Y[2], icon=padlock(0.36)))
        sign = red_sticky("includes production: ask first", 18 + 2)
        if sign.width > COL_W - 0.2:
            sign.scale_to_fit_width(COL_W - 0.2)
        sign.move_to([COL_X[1], -1.75, 0])

        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(hdr2), FadeIn(nad_icon), run_time=0.8)
            vo.wait_until("The real bill")
            self.play(FadeIn(c2[0], shift=UP * 0.1), run_time=0.5)
            k = key_glyph(0.3).move_to(nad_icon[1])
            self.play(k.animate.move_to(c2[0].icon.get_left() + LEFT * 0.15), run_time=0.6)
            self.play(FadeOut(k), Indicate(c2[0].icon, color=S.WHITE), run_time=0.4)
            self.play(Indicate(c2[0].note, color=GUESS_C), run_time=0.6)
            vo.wait_until("The two hundred dollar budget")
            self.play(FadeIn(c2[1], shift=UP * 0.1), run_time=0.5)
            vo.wait_until("And the account-wide billing metric")
            self.play(FadeIn(c2[2], shift=UP * 0.1), run_time=0.5)
            vo.wait_until("so ask before you look")
            self.play(FadeIn(sign, scale=1.3), run_time=0.4)
            self.play(Wiggle(sign), run_time=0.6)

        # ------------------------------------------------------------ 3: never, even though your role allows it
        hdr3 = col_header("Never", "even though your role allows it", ERR_C, COL_X[2])
        det = smoke_detector(None, "OK", radius=0.22)
        sec = VGroup(RoundedRectangle(width=0.62, height=0.32, corner_radius=0.06, stroke_color=S.GREY,
                                      stroke_width=2), mono("••••", 18 + 2, S.GREY))
        sec[1].move_to(sec[0])
        env0 = envelope(0.45, 0.3)
        c3 = VGroup(
            item(["aws cloudwatch", "set-alarm-state"], "e-mails the team", ERR_C, COL_X[2], ROW_Y[0], icon=env0),
            item(["aws cloudwatch", "delete-alarms"], "removes the watchers", ERR_C, COL_X[2], ROW_Y[1], icon=det),
            item(["aws secretsmanager", "get-secret-value"], "prints a secret", ERR_C, COL_X[2], ROW_Y[2], icon=sec))
        for c in c3:
            c.note.set_opacity(0)
        rule = VGroup(sans("CareOneX AGENTS.md · rule 3", SZ, S.GREY),
                      serif("Ask before anything that costs money or creates, changes or deletes AWS resources.",
                            SZ + 2, S.WHITE),
                      serif("Read-only describe, list and get calls are fine, except those that print secrets.",
                            SZ + 2, S.WHITE)).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
        if rule.width > 12.2:
            rule.scale_to_fit_width(12.2)
        rbg = RoundedRectangle(width=12.7, height=rule.height + 0.3, corner_radius=0.12, stroke_color=S.GREY,
                               stroke_width=2).set_fill(S.BG, 0.97)
        rule_card = VGroup(rbg, rule.move_to(rbg)).move_to([0, -2.5, 0])
        ex_card = VGroup(sans("full checklist:", SZ, S.GREY), mono("exercises.md", SZ, S.WHITE),
                         sans("· exercise 5", SZ, S.GREY)).arrange(RIGHT, buff=0.12).move_to([0, -3.38, 0])
        tag = evidence_tag("code", None, SZ).next_to(ex_card, RIGHT, buff=0.4)

        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(hdr3), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c) for c in c3], lag_ratio=0.25), run_time=0.9)
            vo.wait_until("Set alarm state")
            self.play(Indicate(c3[0].cmd, color=ERR_C), run_time=0.6)
            vo.wait_until("but it e-mails")
            flock = VGroup(*[env0.copy() for _ in range(3)])
            self.play(c3[0].note.animate.set_opacity(1), run_time=0.3)
            self.play(LaggedStart(*[e.animate.move_to([6.3 - 0.0, 2.0 - 0.45 * i, 0]).set_opacity(0)
                                    for i, e in enumerate(flock)], lag_ratio=0.25), run_time=1.0)
            self.remove(*flock)
            vo.wait_until("Delete alarms")
            self.play(c3[1].note.animate.set_opacity(1), run_time=0.3)
            self.play(det.animate.scale(0.2).set_opacity(0.0), run_time=0.7)
            vo.wait_until("Get secret value")
            self.play(c3[2].note.animate.set_opacity(1), run_time=0.3)
            self.play(sec[0].animate.set_stroke(ERR_C), sec[1].animate.set_color(ERR_C), run_time=0.3)
            self.play(Flash(sec, color=ERR_C, flash_radius=0.45), run_time=0.5)
            vo.wait_until("The team's rule")
            # shrink the columns' bottom stickies out of the rule card's way
            self.play(FadeOut(c1_stk), FadeOut(sign), run_time=0.3)
            self.play(FadeIn(rule_card, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("read-only describe")
            self.play(Indicate(rule[2], color=OK_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("ask before anything")
            self.play(Indicate(rule[1], color=S.YELLOW, scale_factor=1.03), run_time=0.8)
            self.play(FadeIn(ex_card), FadeIn(tag), run_time=0.4)

        stage = VGroup(hdr1, c1, hdr2, nad_icon, c2, hdr3, c3, rule_card, ex_card, tag)
        self.play(FadeOut(stage), run_time=0.5)
        card = pause_and_ponder(self, "Your role is allowed to run set-alarm-state.\nWhy is it still not read-only?",
                                seconds=8)
        self.play(FadeOut(card), run_time=0.4)

        # ------------------------------------------------------------ 4: the answer, then the M4 lens
        ans = VGroup(serif("Allowed is not harmless:", 30, OK_C),
                     serif(f"it changes an alarm's state, and the alarm e-mails everyone on {SNS_TOPIC}.", 24,
                           S.WHITE)).arrange(DOWN, buff=0.1)
        abg = RoundedRectangle(width=max(ans.width + 0.5, 6), height=ans.height + 0.35, corner_radius=0.12,
                               stroke_color=OK_C, stroke_width=2).set_fill(S.BG, 0.96)
        ans_card = VGroup(abg, ans.move_to(abg)).move_to([0, 2.15, 0])
        d2 = smoke_detector(None, "OK", radius=0.5).move_to([-4.6, 0.0, 0])
        d2l = mono("set-alarm-state", SZ, S.WHITE).next_to(d2, DOWN, buff=0.15)
        tray = mail_tray(SNS_TOPIC, width=1.8, size=SZ + 2).move_to([-0.6, 0.1, 0])
        team = VGroup(*[person(None, 0.45) for _ in range(5)]).arrange(RIGHT, buff=0.22).move_to([3.9, 0.05, 0])
        team_l = sans("everyone on the list", SZ, S.GREY).next_to(team, DOWN, buff=0.15)
        clk = mono("03:00:22 UTC", 26, S.WHITE).move_to([-4.6, -1.45, 0])
        a1 = Arrow(d2.get_right(), tray.tray.get_left(), buff=0.2, color=S.GREY, stroke_width=3)
        a2 = Arrow(tray.tray.get_right(), team.get_left(), buff=0.2, color=S.GREY, stroke_width=3)
        lens = VGroup(sans("M4 LENS", SZ, S.GREY, weight="BOLD"),
                      serif("Milestone 4 added no AWS.", 28, S.WHITE),
                      serif("Its one AWS action: switching the taxi off", 26, S.WHITE),
                      sans("A7 · your task", SZ, MONEY_C)).arrange(DOWN, buff=0.1)
        lbg = RoundedRectangle(width=lens.width + 0.6, height=lens.height + 0.4, corner_radius=0.14,
                               stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 0.96)
        lens_card = VGroup(lbg, lens.move_to(lbg)).move_to([-2.4, -0.4, 0])
        taxi = fix_meter(taxi_meter("$5.64–6.12", sub="per day", width=3.0, size=28, passengers=None))
        taxi.move_to([3.9, -0.4, 0])

        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(ans_card, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("It changes an alarm's state")
            self.play(FadeIn(d2), FadeIn(d2l), GrowArrow(a1), FadeIn(tray), GrowArrow(a2), FadeIn(team),
                      FadeIn(team_l), run_time=0.8)
            self.play(Transform(d2.lights, set_state(d2, "ALARM")), d2.disc.animate.set_fill(ERR_C, 0.4),
                      run_time=0.4)
            vo.wait_until("exactly what Caroline's test")
            self.play(FadeIn(clk), run_time=0.3)
            e = envelope(0.55, 0.37).move_to(d2.get_right() + RIGHT * 0.3)
            self.play(FadeIn(e), run_time=0.2)
            self.play(e.animate.move_to(tray.tray), run_time=0.7)
            copies = VGroup(*[e.copy() for _ in team])
            self.remove(e)
            self.add(copies)
            self.play(LaggedStart(*[c.animate.move_to(p.get_center() + UP * 0.55) for c, p in zip(copies, team)],
                                  lag_ratio=0.12), run_time=1.0)
            self.play(LaggedStart(*[Indicate(p, color=S.WHITE) for p in team], lag_ratio=0.1), run_time=0.6)
            vo.wait_until("One last thing")
            self.play(FadeOut(VGroup(d2, d2l, a1, a2, tray, team, team_l, clk, copies, ans_card)), run_time=0.5)
            self.play(FadeIn(lens_card[0]), FadeIn(lens[0]), FadeIn(lens[1]), run_time=0.5)
            vo.wait_until("Its one AWS action")
            self.play(FadeIn(lens[2]), FadeIn(taxi), run_time=0.5)
            self.play(Transform(taxi.reading, meter_reading(taxi, "stopped 11-26", 28)), run_time=0.6)
            self.play(Circumscribe(taxi.display, color=MONEY_C), run_time=0.8)
            vo.wait_until("and that task was addressed")
            self.play(FadeIn(lens[3], shift=UP * 0.1), run_time=0.3)
            self.play(Indicate(lens[3], color=MONEY_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        self.play(FadeOut(VGroup(lens_card, taxi, trk)), run_time=0.6)
