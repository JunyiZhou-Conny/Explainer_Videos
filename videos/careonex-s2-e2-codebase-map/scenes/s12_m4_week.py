"""S12 · The M4 week (brief S11).

1. V-P2 swimlane, cursor 11-19 -> 11-28, the M4 band fills: 11-19 the plan and the guides ("Claude") and a merge;
   11-23 the busiest M4 day (three people: lint and the page, mock mode and Compose, integration and browser
   tests); 11-26 20 commits (CI, design doc); 11-27 the page's follow-ups; 11-28 the milestone4 flag at the tip.
   Presence only, no per-person numbers.
2. "You shipped this": Conny's #9FB4FF thread 10-18 -> 11-23; the October PROVIDERS table (nova, openai,
   elevenlabs) with an open socket; the fake entry slides in; arrows to just demo, CI's system job, a TF's laptop.
3. V-O3 third step (+531 code, +1,589 tests) and a balance scale that tips toward tests; the five M4 deliverable
   cards; "see E12".
4. V-M2 ThreeNames for .github/workflows/ci.yml: who answers (plan), who wrote it (git), who pressed merge (GitHub);
   no names on screen; a soft-amber "not all the same person"; the GREEN card; "see E12".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BUILD_C, CONNY_C, DAY_TOTALS, LANES, LIVE_C, MEASURE_C, NARRATION, OK_C, OTHER_C, PERSON_C,
                    QUERY_C, SOFT_AMBER, SOFT_AMBER_OP, branch_flag, commit_dot, date_x, evidence_tag, fmt, mono,
                    ribbon, sans, see_chips, serif, test_strip, text_panel, token)

SAY = NARRATION["S12"]

LX0, LX1 = -5.0, 6.0
LANE_Y = {n: 1.4 - 0.44 * i for i, n in enumerate(LANES)}
BAR_BASE, BAR_MAX = 1.8, 0.95


def lx(mmdd):
    return date_x(mmdd, LX0, LX1)


def swimlanes():
    g = VGroup()
    for n in LANES:
        y = LANE_Y[n]
        ln = (DashedLine if n == "Claude" else Line)([LX0, y, 0], [LX1, y, 0], color=S.GREY_DARK, stroke_width=1.5)
        lab = sans('"Claude"' if n == "Claude" else n, 20, PERSON_C[n])
        lab.move_to([LX0 - 0.15 - lab.width / 2, y, 0])
        g.add(ln, lab)
    return g


def total_bar(mmdd, color=S.WHITE, op=0.8):
    h = BAR_MAX * DAY_TOTALS[mmdd] / 54
    return Rectangle(width=0.13, height=h, stroke_width=0).set_fill(color, op).move_to([lx(mmdd), BAR_BASE + h / 2, 0])


def lane_dot(name, mmdd):
    d = commit_dot(PERSON_C[name], radius=0.1, dashed=(name == "Claude"))
    return d.move_to([lx(mmdd), LANE_Y[name], 0])


def person_chip(who, lines, w=4.0):
    col = PERSON_C[who]
    body = VGroup(*[sans(t, 20, S.WHITE) for t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    bg = RoundedRectangle(width=max(body.width + 0.3, 1.0), height=body.height + 0.22, corner_radius=0.1,
                          stroke_color=col, stroke_width=2).set_fill(col, 0.12)
    body.move_to(bg)
    g = VGroup(bg, body)
    if g.width > w:
        g.scale_to_fit_width(w)
    return g


def day_note(lines, color=S.WHITE):
    t = VGroup(*[sans(s, 22, color) for s in lines]).arrange(DOWN, aligned_edge=RIGHT, buff=0.06)
    t.move_to([3.4 - t.width / 2, 2.75, 0])
    return t


class MFourWeek(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the M4 week on the swimlane
        with self.voiceover(SAY[0]) as vo:
            rb = ribbon(y=-3.15, x0=LX0, x1=LX1, size=22, cursor="11-12")
            lanes = swimlanes()
            heading = serif("Milestone 4: one week", 30, S.WHITE)
            heading.move_to([-6.3 + heading.width / 2, 3.3, 0])
            gtag = evidence_tag("git")
            gtag.move_to([6.4 - gtag.width / 2, 3.3, 0])
            past = VGroup(*[total_bar(d, S.GREY, 0.45) for d in DAY_TOTALS if d < "11-19"])
            self.play(FadeIn(rb), FadeIn(lanes), FadeIn(heading), FadeIn(gtag), FadeIn(past), run_time=0.9)
            band = rb.band["M4"][0]
            self.play(rb.cursor.animate.move_to(rb.cursor_at("11-19")), band.animate.set_fill(S.WHITE, 0.1),
                      run_time=0.8)
            vo.wait_until("On November nineteenth")
            b19 = total_bar("11-19")
            d19 = VGroup(lane_dot("Claude", "11-19"), lane_dot("Conny", "11-19"))
            n19 = day_note(["11-19 · the M4 plan and the guides,", "and a merge"])
            self.play(GrowFromEdge(b19, DOWN), FadeIn(d19, scale=0.4), FadeIn(n19), run_time=0.8)
            vo.wait_until("On the twenty-third")
            b23 = total_bar("11-23", QUERY_C, 0.9)
            d23 = {n: lane_dot(n, "11-23") for n in ("Marco", "Conny", "Helen")}
            n23 = day_note(["11-23 · 23 commits, three people", "the busiest day of M4"], QUERY_C)
            self.play(FadeOut(n19), rb.cursor.animate.move_to(rb.cursor_at("11-23")),
                      band.animate.set_fill(S.WHITE, 0.15), run_time=0.6)
            self.play(GrowFromEdge(b23, DOWN), FadeIn(n23), run_time=0.6)
            specs = [("Marco", ["lint rules,", "the new page"], -4.1, "lint rules"),
                     ("Conny", ["mock mode,", "the Compose files"], 0.0, "mock mode"),
                     ("Helen", ["integration tests,", "browser tests"], 4.1, "and the integration")]
            chips23 = VGroup()
            for who, lines, cx, anc in specs:
                vo.wait_until(anc)
                c = person_chip(who, lines).move_to([cx, -1.65, 0])
                tk = token(PERSON_C[who], radius=0.08).move_to([lx("11-23"), LANE_Y[who], 0])
                self.add(tk)
                self.play(FadeIn(d23[who], scale=0.4), tk.animate.move_to(c.get_top()), run_time=0.5)
                self.remove(tk)
                self.play(FadeIn(c, scale=0.85), run_time=0.3)
                chips23.add(c)
            vo.wait_until("On the twenty-sixth")
            b26 = total_bar("11-26")
            n26 = day_note(["11-26 · 20 commits", "the CI workflow, the design doc"])
            self.play(FadeOut(n23), FadeOut(chips23), rb.cursor.animate.move_to(rb.cursor_at("11-26")),
                      band.animate.set_fill(S.WHITE, 0.18), run_time=0.6)
            self.play(GrowFromEdge(b26, DOWN), FadeIn(n26), run_time=0.6)
            vo.wait_until("The twenty-seventh polished")
            b27 = total_bar("11-27")
            d27 = lane_dot("Marco", "11-27")
            n27 = day_note(["11-27 · the page's follow-ups"])
            self.play(FadeOut(n26), rb.cursor.animate.move_to(rb.cursor_at("11-27")), GrowFromEdge(b27, DOWN),
                      FadeIn(d27, scale=0.4), FadeIn(n27), band.animate.set_fill(S.WHITE, 0.21), run_time=0.7)
            vo.wait_until("and the twenty-eighth")
            b28 = total_bar("11-28")
            fl = branch_flag("milestone4", "M4", size=22)
            fl.shift([lx("11-28") - fl[0].get_x(), -1.55 - fl.get_bottom()[1], 0])
            fl.shift(LEFT * (max(0, fl.get_right()[0] - 6.4)))
            sha = mono("b75a300 · the tip", 20, S.GREY).next_to(fl, DOWN, buff=0.1).align_to(fl, RIGHT)
            self.play(FadeOut(n27), rb.cursor.animate.move_to(rb.cursor_at("11-28")), GrowFromEdge(b28, DOWN),
                      band.animate.set_fill(S.WHITE, 0.24), run_time=0.6)
            self.play(FadeIn(fl, shift=UP * 0.2), FadeIn(sha), run_time=vo.remaining(minimum=0.6))

        # 2 ---------------------------------------------------------------- you shipped this
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            # Conny's thread, October -> November
            tx0, tx1 = -5.2, 0.6
            thread = Line([tx0, 3.15, 0], [tx1, 3.15, 0], color=CONNY_C, stroke_width=4)
            who = sans("Conny", 22, CONNY_C).next_to(thread, LEFT, buff=0.15)
            bead_a = Dot([tx0 + 0.4, 3.15, 0], radius=0.11, color=CONNY_C)
            bead_b = Dot([tx1 - 0.2, 3.15, 0], radius=0.11, color=CONNY_C)
            la = mono("10-18 the table", 20, S.GREY).next_to(bead_a, DOWN, buff=0.1).align_to(bead_a, LEFT)
            lb = mono("11-23 fake", 20, S.GREY).next_to(bead_b, DOWN, buff=0.1).align_to(bead_b, RIGHT)
            self.play(Create(thread), FadeIn(who), FadeIn(bead_a), FadeIn(la), run_time=0.8)
            path = mono("src/voice/careonex_voice/providers/__init__.py", 20, S.GREY)
            oct_lines = ['PROVIDERS = {spec.name: spec for spec in (',
                         '  ProviderSpec("nova", ...),',
                         '  ProviderSpec("openai", ...),',
                         '  ProviderSpec("elevenlabs", ...),',
                         '', '', '',
                         ')}']
            panel = text_panel(oct_lines, size=20, width=8.1,
                               t2c={'"nova"': QUERY_C, '"openai"': QUERY_C, '"elevenlabs"': QUERY_C})
            VGroup(path, panel).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([-6.3, 0.4, 0],
                                                                                    aligned_edge=LEFT)
            rows = panel.rows
            sock = DashedVMobject(RoundedRectangle(width=7.5, height=rows[4].get_top()[1] - rows[6].get_bottom()[1]
                                                   + 0.12, corner_radius=0.08, stroke_color=CONNY_C, stroke_width=2),
                                  num_dashes=60)
            sock.move_to([panel.bg.get_x() + 0.05, (rows[4].get_top()[1] + rows[6].get_bottom()[1]) / 2, 0])
            ctag = evidence_tag("code")
            ctag.move_to([6.4 - ctag.width / 2, 3.3, 0])
            vo.wait_until("The provider table you wrote")
            self.play(FadeIn(path), FadeIn(panel, shift=UP * 0.2), FadeIn(ctag), run_time=0.8)
            vo.wait_until("Nova, OpenAI and ElevenLabs")
            for i in (1, 2, 3):
                self.play(Indicate(rows[i], color=CONNY_C, scale_factor=1.03), run_time=0.35)
            self.play(Create(sock), run_time=0.6)
            vo.wait_until("On November twenty-third")
            fake = VGroup(mono('ProviderSpec("fake", "Scripted provider', 20, S.WHITE, t2c={'"fake"': QUERY_C}),
                          mono('\u00a0\u00a0for mock mode: no model, one real', 20, S.WHITE),
                          mono('\u00a0\u00a0lookup_program_info call", ...),', 20, S.WHITE)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            fake.move_to(sock).align_to(rows[1], LEFT)
            target = fake.copy()
            fake.shift(RIGHT * 8)
            self.play(Create(thread.copy()), FadeIn(bead_b), FadeIn(lb), run_time=0.5)
            self.play(fake.animate.move_to(target), run_time=1.0)
            self.play(sock.animate.set_stroke(OK_C, opacity=0.9), run_time=0.4)
            mtag = evidence_tag("measured", "git log -L")
            mtag.next_to(panel, DOWN, buff=0.2).align_to(panel, LEFT)
            self.play(FadeIn(mtag), run_time=0.4)
            outs = [("just demo", "That one line"), ("CI: the browser tests", "what the browser tests"),
                    ("a TF's laptop, no AWS", "and what lets a teaching fellow")]
            ys = [2.0, 0.75, -0.5]
            for (label, anc), y in zip(outs, ys):
                vo.wait_until(anc)
                box = RoundedRectangle(width=3.6, height=0.62, corner_radius=0.1, stroke_color=CONNY_C,
                                       stroke_width=2).set_fill(CONNY_C, 0.12).move_to([4.6, y, 0])
                t = sans(label, 22, S.WHITE).move_to(box)
                a = Arrow(sock.get_right() + RIGHT * 0.05, box.get_left(), buff=0.08, color=CONNY_C, stroke_width=3,
                          max_tip_length_to_length_ratio=0.12)
                tk = token(CONNY_C, radius=0.08).move_to(sock.get_right())
                self.add(tk)
                self.play(GrowArrow(a), tk.animate.move_to(box.get_left()), run_time=0.5)
                self.remove(tk)
                self.play(FadeIn(box), FadeIn(t), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the last step: proof
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            ttl = serif("The staircase's last step", 30, S.WHITE)
            ttl.move_to([-6.3 + ttl.width / 2, 3.3, 0])
            mtag2 = evidence_tag("measured")
            mtag2.move_to([6.4 - mtag2.width / 2, 3.3, 0])
            Y0, K = -1.0, 3.0 / 21154
            base = Line([-6.2, Y0, 0], [0.2, Y0, 0], color=S.GREY, stroke_width=2)
            tips = [("M2", 12155, 5801), ("M3", 20623, 10742), ("M4", 21154, 12331)]
            stairs = VGroup()
            for (name, code, tests), x in zip(tips, (-5.2, -3.1, -1.0)):
                r = Rectangle(width=0.8, height=code * K, stroke_width=0).set_fill(S.GREY, 0.6)
                r.move_to([x - 0.2, Y0 + code * K / 2, 0])
                ts = test_strip(x + 0.25, Y0, x + 0.6, Y0 + tests * K)
                lab = mono(name, 22, S.WHITE).move_to([x, Y0 - 0.3, 0])
                val = mono(fmt(code), 20, S.WHITE).next_to(r, UP, buff=0.08)
                stairs.add(VGroup(r, ts, lab, val))
            self.play(FadeIn(ttl), FadeIn(mtag2), Create(base), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in stairs[:2]], lag_ratio=0.3), run_time=0.8)
            vo.wait_until("about five hundred thirty")
            self.play(FadeIn(stairs[2], shift=UP * 0.2), run_time=0.6)
            # the balance scale
            pivot = np.array([3.3, 0.2, 0])
            post = Line(pivot + DOWN * 1.3, pivot, color=S.GREY, stroke_width=4)
            foot = Line(pivot + DOWN * 1.3 + LEFT * 0.6, pivot + DOWN * 1.3 + RIGHT * 0.6, color=S.GREY,
                        stroke_width=4)
            beam = Line(pivot + LEFT * 2.0, pivot + RIGHT * 2.0, color=S.WHITE, stroke_width=4)

            def pan(end, label, color):
                s = Line(end, end + DOWN * 0.55, color=S.GREY, stroke_width=2)
                dish = Arc(radius=0.55, start_angle=PI, angle=PI, color=color, stroke_width=3)
                dish.move_to(end + DOWN * 0.55 + DOWN * 0.27)
                t = mono(label, 22, color).next_to(dish, DOWN, buff=0.1)
                return VGroup(s, dish, t)

            lp = pan(beam.get_start(), "+531 code", S.WHITE)
            self.play(Create(post), Create(foot), Create(beam), FadeIn(lp), run_time=0.7)
            vo.wait_until("and about sixteen hundred")
            rp = pan(beam.get_end(), "+1,589 tests", S.WHITE)
            self.play(FadeIn(rp), run_time=0.4)
            tilt = -0.22
            lp_end = pivot + 2.0 * np.array([-np.cos(tilt), -np.sin(tilt), 0])
            rp_end = pivot + 2.0 * np.array([np.cos(tilt), np.sin(tilt), 0])
            self.play(Rotate(beam, tilt, about_point=pivot), lp.animate.shift(lp_end - beam.get_start()),
                      rp.animate.shift(rp_end - beam.get_end()), run_time=1.0)
            vo.wait_until("Three lines of tests")
            three = sans("3 lines of tests for every line of code", 24, QUERY_C).move_to([3.3, 1.6, 0])
            self.play(FadeIn(three, shift=DOWN * 0.15), run_time=0.6)
            cards_spec = [(["typed questions", "over /api/ask"], "typed questions"),
                          (["loading, error,", "empty states"], "a page with loading"),
                          (["test ids", "(data-testid)"], "test ids"),
                          (["mock mode,", "fake provider"], "mock mode"),
                          (["one command", "to start it all"], "and one command")]
            cards = VGroup()
            for i, (lines, anc) in enumerate(cards_spec):
                t = VGroup(*[sans(s, 20, S.WHITE) for s in lines]).arrange(DOWN, buff=0.06)
                bg = RoundedRectangle(width=2.35, height=0.95, corner_radius=0.1, stroke_color=OK_C,
                                      stroke_width=2).set_fill(OK_C, 0.1)
                t.move_to(bg)
                cards.add(VGroup(bg, t))
            cards.arrange(RIGHT, buff=0.15).move_to([0, -2.35, 0])
            see = see_chips("E12")
            see.move_to([6.4 - see.width / 2, -3.2, 0])
            for c, (_, anc) in zip(cards, cards_spec):
                vo.wait_until(anc)
                self.play(FadeIn(c, shift=UP * 0.15), run_time=0.35)
            self.play(FadeIn(see), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- one file, three names
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            fname = mono(".github/workflows/ci.yml", 26, S.WHITE)
            card_bg = RoundedRectangle(width=11.6, height=3.4, corner_radius=0.16, stroke_color=S.GREY,
                                       stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to([0, 1.25, 0])
            fname.next_to(card_bg.get_top(), DOWN, buff=0.25)
            self.play(FadeIn(card_bg), FadeIn(fname), run_time=0.6)
            vo.wait_until("three sources give three names")
            rows_spec = [("who answers for it", "the plan (team-tasks README)", "notes", "The plan names"),
                         ("who wrote it", "git author · one commit", "measured", "Git names"),
                         ("who pressed merge", "GitHub, the merge", "measured", "GitHub names")]
            rows, people = VGroup(), VGroup()
            for i, (q, src, kind, anc) in enumerate(rows_spec):
                y = 1.9 - 0.75 * i
                qt = serif(q, 26, S.WHITE).move_to([-5.6, y, 0], aligned_edge=LEFT)
                st = sans(src, 22, S.GREY).move_to([-1.95, y, 0], aligned_edge=LEFT)
                tg = evidence_tag(kind).move_to([2.65, y, 0], aligned_edge=LEFT)
                ph = VGroup(Circle(radius=0.2, stroke_color=S.WHITE, stroke_width=2).set_fill(S.WHITE, 0.08),
                            sans("?", 22, S.WHITE)).move_to([5.3, y, 0])
                ph[1].move_to(ph[0])
                rows.add(VGroup(qt, st, tg))
                people.add(ph)
            for i, (_, _, _, anc) in enumerate(rows_spec):
                vo.wait_until(anc)
                self.play(FadeIn(rows[i], shift=RIGHT * 0.2), FadeIn(people[i], scale=0.5), run_time=0.5)
            vo.wait_until("In our repository")
            amber = RoundedRectangle(width=0.8, height=2.3, corner_radius=0.2, stroke_color=SOFT_AMBER,
                                     stroke_width=3).set_stroke(opacity=SOFT_AMBER_OP).move_to(people)
            same = sans("not all the same person", 22, SOFT_AMBER).set_opacity(0.85)
            same.next_to(card_bg, DOWN, buff=0.15).align_to(card_bg, RIGHT)
            self.play(Create(amber), FadeIn(same), run_time=0.8)
            vo.wait_until("That is not wrong")
            ok = sans("that is not wrong", 22, S.WHITE).next_to(same, LEFT, buff=0.4)
            self.play(FadeIn(ok), run_time=0.5)
            vo.wait_until("the named owner should")
            green = VGroup(sans("What the team should say", 20, OK_C),
                           serif("the named owner can explain it,", 28, S.WHITE),
                           serif("and the person who wrote it can too.", 28, S.WHITE)
                           ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            gbg = RoundedRectangle(width=green.width + 0.5, height=green.height + 0.35, corner_radius=0.14,
                                   stroke_color=OK_C, stroke_width=2.5).set_fill(OK_C, 0.1)
            green.move_to(gbg)
            gcard = VGroup(gbg, green).move_to([-1.2, -1.85, 0])
            self.play(FadeIn(gcard, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("Episode twelve")
            see2 = see_chips("E12")
            see2.move_to([6.4 - see2.width / 2, -2.6, 0])
            self.play(FadeIn(see2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
