"""S08 · Before this history (brief S07). Part 2 opens.

1. Part 2 title card. The treemap shrinks back to an empty rectangle while the ribbon cursor rewinds to 09-29; the
   swimlane ribbon (V-P2) appears with only its pre-history strip lit; TEAM_SETUP.md:5,7 quote (TEAM NOTES).
2. A sepia card for the old repo <owner>/careonex-agents; its two hollow dot clusters fly into the pre-history strip.
3. git cat-file -e e26d20e^{commit} → fatal: the bridge from the old dots to 10-04 breaks. INFERRED tag.
4. git show --stat c7aa75f: 87 files fly in as GREY confetti and settle into a small 3,222-line square; three
   identical timestamps; a GREEN card for nova_sonic/ and its README's first line.
5. PURPLE INFERRED card on where the batch came from; "the earliest page that was kept". Chip see E5.
"""

import random

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BUILD_C, LANES, NARRATION, PERSON_C, SEPIA_C, STALE_C, commit_dot, evidence_tag, mono, ribbon,
                    sans, see_chips, serif, terminal, text_panel, treemap)

SAY = NARRATION["S08"]
X0, X1 = -4.6, 6.2            # ribbon span (lane names sit left of it)
LANE_Y0, LANE_DY = 0.55, 0.42


def lane_y(name):
    return LANE_Y0 - LANE_DY * LANES.index(name)


def swimlanes(rb):
    g = VGroup()
    g.lines, g.names = {}, {}
    for n in LANES:
        y = lane_y(n)
        ln = Line([X0, y, 0], [X1, y, 0], color=S.GREY_DARK, stroke_width=1.5)
        lab = sans(n, 20, PERSON_C[n] if n != "Claude" else S.GREY)
        lab.move_to([-5.0 - lab.width / 2, y, 0])
        g.lines[n], g.names[n] = ln, lab
        g.add(ln, lab)
    return g


def card(lines, color, width=None, size=22, title=None, title_color=None, font=serif):
    rows = VGroup(*[font(t, size, S.WHITE) for t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    if title:
        rows = VGroup(sans(title, 20, title_color or color), rows).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    w = width or rows.width + 0.5
    if rows.width > w - 0.4:
        rows.scale_to_fit_width(w - 0.4)
    bg = RoundedRectangle(width=w, height=rows.height + 0.4, corner_radius=0.12, stroke_color=color,
                          stroke_width=2.2).set_fill(color, 0.1)
    rows.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.2)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def at_left(m, x=-6.4):
    return m.shift(RIGHT * (x - m.get_left()[0]))


def at_right(m, x=6.4):
    return m.shift(RIGHT * (x - m.get_right()[0]))


class BeforeHistory(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- rewind the clock
        with self.voiceover(SAY[0]) as vo:
            t1 = serif("Part 2", 30, S.GREY)
            t2 = serif("How it grew", 52, S.WHITE)
            ttl = VGroup(t1, t2).arrange(DOWN, buff=0.25)
            self.play(FadeIn(ttl, shift=UP * 0.2), run_time=0.8)
            self.wait(0.8)
            self.play(FadeOut(ttl), run_time=0.5)
            rect = (-3.6, -1.6, 3.6, 2.4)
            tm = treemap(rect=rect, color_by_job=True, size=22, show_numbers=False)
            for t in tm.tile.values():
                if len(t.label) and t.label[0].font_size < 19.5:
                    t.label.set_opacity(0)
            outline = Rectangle(width=rect[2] - rect[0], height=rect[3] - rect[1], stroke_color=S.GREY,
                                stroke_width=2).move_to([(rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2, 0])
            rb = ribbon(y=-3.15, x0=X0, x1=X1, size=22)
            self.play(FadeIn(tm), FadeIn(outline), FadeIn(rb), run_time=0.8)
            vo.wait_until("until the treemap is empty")
            self.play(*[t.animate.scale(0.05).set_opacity(0) for t in tm.tile.values()],
                      rb.cursor.animate.move_to(rb.cursor_at("09-29")), run_time=2.4, rate_func=smooth)
            self.remove(tm)
            empty = serif("empty", 26, S.GREY).move_to(outline)
            self.play(FadeIn(empty), run_time=0.4)
            vo.wait_until("The account came first")
            self.play(FadeOut(VGroup(outline, empty)), run_time=0.5)
            lanes = swimlanes(rb)
            pre = Rectangle(width=rb.x("10-04") - (X0 - 0.35), height=LANE_DY * 6 + 0.1, stroke_width=0
                            ).set_fill(SEPIA_C, 0.18)
            pre.move_to([(rb.x("10-04") + X0 - 0.35) / 2, (lane_y("Nadir") + lane_y("Claude")) / 2, 0])
            for m in lanes:
                m.set_opacity(0.35)
            self.play(FadeIn(lanes), run_time=0.7)
            self.play(FadeIn(pre), run_time=0.5)
            flag = VGroup(Line([rb.x("09-29"), -3.15, 0], [rb.x("09-29"), -2.55, 0], color=S.WHITE, stroke_width=2),
                          sans("account", 20, S.WHITE))
            flag[1].next_to(flag[0].get_top(), RIGHT, buff=0.08)
            self.play(Create(flag[0]), FadeIn(flag[1]), run_time=0.5)
            vo.wait_until("By September twenty-ninth")
            quote = text_panel(["# TEAM_SETUP.md",
                                "Status (2026-09-29): the account side is done.",
                                "… one model, Amazon Nova 2 Sonic, in us-east-1."],
                               size=22, colors={0: S.GREY}, t2c={"Amazon Nova 2 Sonic": S.ORANGE})
            quote.move_to([0, 2.55, 0])
            qtag = evidence_tag("notes").next_to(quote, DOWN, buff=0.12).align_to(quote, RIGHT)
            self.play(FadeIn(quote, shift=DOWN * 0.1), run_time=0.6)
            self.play(FadeIn(qtag), run_time=0.3)
            vo.wait_until("Amazon Nova two Sonic")
            self.play(Indicate(quote.rows[2], color=S.ORANGE, scale_factor=1.03), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the older repository
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(quote, qtag)), run_time=0.4)
            sep = card(["main · Sep 17–29: Conny's Nova Sonic foundation,", "              Nadir's team AWS setup",
                        "feat/prompt-tuning · Conny, Sep 28–Oct 2"], SEPIA_C, size=22,
                       title="OLDER REPO  <owner>/careonex-agents", font=mono)
            sep.move_to([0.6, 2.45, 0])
            dots_main = VGroup(*[commit_dot(PERSON_C[n], hollow=True) for n in ("Nadir", "Conny", "Conny")]
                               ).arrange(RIGHT, buff=0.12)
            dots_branch = VGroup(*[commit_dot(PERSON_C["Conny"], hollow=True) for _ in range(2)]
                                 ).arrange(RIGHT, buff=0.12)
            dots_main.next_to(sep.bg, LEFT, buff=0.25).align_to(sep.rows[1][0], UP)
            dots_branch.next_to(sep.bg, LEFT, buff=0.25).align_to(sep.rows[1][2], UP)
            stag = evidence_tag("video", "season 1 E1").next_to(sep, DOWN, buff=0.12).align_to(sep, RIGHT)
            vo.wait_until("in an older repository")
            self.play(FadeIn(sep), FadeIn(dots_main), FadeIn(dots_branch), run_time=0.8)
            self.play(FadeIn(stag), run_time=0.3)
            vo.wait_until("Season one's notes")
            px = (X0 - 0.35 + rb.x("10-04")) / 2
            targets = [[px - 0.35, lane_y("Nadir"), 0], [px - 0.1, lane_y("Conny"), 0], [px + 0.2, lane_y("Conny"), 0]]
            self.play(*[d.animate.move_to(t) for d, t in zip(dots_main, targets)],
                      *[d.animate.move_to([px + 0.45 + 0.25 * i, lane_y("Conny"), 0]) for i, d in enumerate(dots_branch)],
                      lanes.names["Nadir"].animate.set_opacity(1), lanes.names["Conny"].animate.set_opacity(1),
                      run_time=1.4)
            old_lab = sans("old repo, Sep 17–29 (season 1 notes)", 20, SEPIA_C)
            old_lab.next_to(pre, UP, buff=0.1).align_to(pre, LEFT)
            self.play(FadeIn(old_lab), run_time=0.4)
            vo.wait_until("which those notes say was yours")
            self.play(Indicate(sep.rows[1][0], color=PERSON_C["Conny"], scale_factor=1.03),
                      *[Indicate(d, color=PERSON_C["Conny"]) for d in (dots_main[1], dots_main[2])], run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- they did not survive
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(sep, stag)), run_time=0.4)
            bridge = DashedLine([px + 1.0, lane_y("Conny"), 0], [rb.x("10-04") + 0.6, lane_y("Conny"), 0],
                                color=S.WHITE, stroke_width=3)
            self.play(Create(bridge), run_time=0.6)
            vo.wait_until("Ask git")
            term = terminal(["$ git cat-file -e e26d20e^{commit}",
                             "fatal: Not a valid object name e26d20e^{commit}"], title="today's repository",
                            size=22, colors={1: STALE_C})
            at_left(term.move_to([0, 2.45, 0]), -6.3)
            self.play(FadeIn(term.bar), FadeIn(term[1]), FadeIn(term[2]), FadeIn(term.body.bg),
                      FadeIn(term.rows[0]), run_time=0.5)
            self.play(FadeIn(term.rows[1]), run_time=0.5)
            mtag = evidence_tag("measured").next_to(term, RIGHT, buff=0.2).align_to(term, DOWN)
            gap = Cross(Square(0.3), stroke_color=STALE_C, stroke_width=5).move_to(bridge)
            self.play(FadeIn(mtag), bridge.animate.set_opacity(0.25), Create(gap), run_time=0.7)
            vo.wait_until("Our guess")
            guess = evidence_tag("inferred", "left out when the services line became main · settle: capture G3",
                                 size=20)
            if guess.width > 12.8:
                guess.scale_to_fit_width(12.8)
            guess.move_to([1.0, -2.05, 0])
            self.play(FadeIn(guess), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the first page that was kept
        with self.voiceover(SAY[3]) as vo:
            keep = VGroup(rb)
            self.play(FadeOut(VGroup(term, mtag, guess, gap, bridge, lanes, pre, old_lab, dots_main, dots_branch,
                                     flag)), rb.cursor.animate.move_to(rb.cursor_at("10-04")), run_time=0.8)
            term2 = terminal(["$ git show --stat c7aa75f | tail -1",
                              " 87 files changed, 7903 insertions(+)"], title="first commit", size=22,
                             colors={1: S.WHITE})
            at_left(term2.move_to([0, 2.65, 0]))
            self.play(FadeIn(term2.bar), FadeIn(term2[1]), FadeIn(term2[2]), FadeIn(term2.body.bg),
                      FadeIn(term2.rows[0]), run_time=0.5)
            self.play(FadeIn(term2.rows[1]), run_time=0.4)
            box = Rectangle(width=4.6, height=2.6, stroke_color=S.GREY, stroke_width=2).move_to([-4.0, -0.75, 0])
            self.play(FadeIn(box), run_time=0.3)
            random.seed(4)
            conf = VGroup(*[Square(0.11, stroke_width=0).set_fill(S.GREY, 0.9) for _ in range(87)])
            for c in conf:
                c.move_to(term2.rows[1].get_center() + [random.uniform(-1.5, 1.5), random.uniform(-0.1, 0.1), 0])
            sq = Square(1.45, stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY, 0.35).move_to(box)
            grid = VGroup(*[Square(0.13, stroke_width=0).set_fill(S.GREY, 0.9) for _ in range(87)])
            grid.arrange_in_grid(rows=9, cols=10, buff=0.03).move_to(box)
            self.add(conf)
            self.play(LaggedStart(*[c.animate.move_to(g.get_center()).rotate(PI / 2) for c, g in zip(conf, grid)],
                                  lag_ratio=0.02), run_time=2.0)
            vo.wait_until("Three commits share")
            stamps = VGroup(*[VGroup(mono(h, 22, S.GREY), mono("2026-10-04 04:59:39 −0400", 22, S.WHITE)
                                     ).arrange(RIGHT, buff=0.3) for h in ("c7aa75f", "·······", "·······")]
                            ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            at_right(stamps.move_to([3.2, 1.55, 0]))
            self.play(LaggedStart(*[FadeIn(s, shift=LEFT * 0.2) for s in stamps], lag_ratio=0.3), run_time=1.0)
            same = SurroundingRectangle(VGroup(*[s[1] for s in stamps]), color=S.YELLOW, buff=0.08,
                                        corner_radius=0.06)
            batch = VGroup(serif("the very same second", 22, S.YELLOW),
                           evidence_tag("inferred", "one batch")).arrange(RIGHT, buff=0.25)
            at_right(batch.next_to(stamps, DOWN, buff=0.22))
            self.play(Create(same), FadeIn(batch), run_time=0.7)
            vo.wait_until("Only about three thousand")
            sq.move_to(box)
            sq_lab = VGroup(mono("3,222", 26, S.WHITE), sans("lines of code", 20, S.GREY)).arrange(DOWN, buff=0.06)
            sq.shift(UP * 0.3)
            sq_lab.next_to(sq, DOWN, buff=0.12)
            self.play(ReplacementTransform(conf, sq), FadeIn(sq_lab), run_time=1.0)
            vo.wait_until("Among them")
            self.play(FadeOut(VGroup(same, batch, stamps)), run_time=0.4)
            nova = card(["session.py   247", "events.py    142", "audio.py      99",
                         "README.md: line 1 → AWS's public", "  Nova 2 Sonic sample (console-python)"],
                        BUILD_C, size=22, title="nova_sonic/  (at the repo root)", font=mono)
            at_right(nova.move_to([3.2, -0.45, 0]))
            gtag = evidence_tag("git").next_to(nova, DOWN, buff=0.1).align_to(nova, RIGHT)
            arrow = Arrow(box.get_right(), nova.get_left(), buff=0.1, color=BUILD_C, stroke_width=3)
            self.play(GrowArrow(arrow), FadeIn(nova, shift=LEFT * 0.2), run_time=0.8)
            self.play(FadeIn(gtag), run_time=0.3)
            self.play(Indicate(nova.rows[1][3], color=BUILD_C, scale_factor=1.03), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- where it came from (a guess)
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(term2, nova, gtag, arrow)), run_time=0.5)
            q = serif("Where did that batch come from?", 30, S.WHITE).move_to([1.6, 2.6, 0])
            self.play(FadeIn(q), run_time=0.5)
            vo.wait_until("Most likely")
            inf = card(["six services: most likely Nadir's data-retrieval",
                        "   branch, Oct 3–10 (season 1 notes)",
                        "nova_sonic/: most likely September's main",
                        "settle: G3, G4, or ask Nadir"], S.PURPLE, size=22, title="INFERRED")
            at_right(inf.move_to([0, 0.95, 0]))
            a1 = Arrow(inf.get_left() + DOWN * 0.1, sq.get_top() + RIGHT * 0.3, buff=0.1, color=S.PURPLE,
                       stroke_width=3)
            self.play(FadeIn(inf, shift=DOWN * 0.1), GrowArrow(a1), run_time=0.8)
            vo.wait_until("but nothing in this repository")
            self.play(Indicate(inf.rows[1][3], color=S.PURPLE, scale_factor=1.03), run_time=0.8)
            vo.wait_until("So the first commit")
            page = VGroup(serif("The first commit is not the beginning.", 28, S.WHITE),
                          serif("It is the earliest page that was kept.", 28, S.YELLOW)
                          ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            at_right(page.move_to([0, -1.25, 0]))
            self.play(FadeIn(page[0]), run_time=0.6)
            vo.wait_until("It is the earliest page")
            self.play(FadeIn(page[1]), run_time=0.6)
            chips = see_chips("E5")
            chips.move_to([6.4 - chips.width / 2, -2.25, 0])
            self.play(FadeIn(chips), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)
