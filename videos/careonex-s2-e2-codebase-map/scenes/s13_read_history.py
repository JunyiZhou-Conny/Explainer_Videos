"""S13 · Work that didn't ship, and one stale line (brief S12).

1. Helen's two persona branches grow off the milestone4 line as GREY dashed hollow beads, end in mid-air with a RED
   "not merged" tick; trimmed subjects; GIT merge-base → 1, rev-list → 29; tag pins.
2. main sits 71 commits behind milestone4: a brace counts them; the main flag slides to the tip (fast-forward card).
3. git blame of README.md:351 → written 11-12; a timeline cursor runs to 11-26, RED stamp "deleted 11-26"; the rule;
   two more stale lines as small cards; chip "fix before 12-01: see E12".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (NARRATION, PERSON_C, QUERY_C, STALE_C, commit_dot, evidence_tag, mono, not_merged_tick, pill, sans, see_chips,
                    serif, stamp, terminal, text_panel, what_is)

SAY = NARRATION["S13"]
HELEN = PERSON_C["Helen"]
MY = -0.4                  # milestone4 line
RY, SY = 0.75, 1.9         # refusal_agent, submissive_agent
FORK_X = -3.4


def flag_left(name, x, y_base, height, color=S.WHITE, size=20):
    """A branch flag whose cloth hangs to the LEFT of the pole (stays on screen at the right edge)."""
    pole = Line([x, y_base, 0], [x, y_base + height, 0], color=color, stroke_width=2)
    t = mono(name, size, S.BG)
    cloth = RoundedRectangle(width=t.width + 0.2, height=t.height + 0.14, corner_radius=0.04, stroke_width=0
                             ).set_fill(color, 1)
    cloth.move_to([x - cloth.width / 2, y_base + height - cloth.height / 2, 0])
    t.move_to(cloth)
    return VGroup(pole, cloth, t)


def tag_pin(name, color=HELEN, size=20):
    """A git tag drawn as a luggage label: notched outline + name."""
    t = mono(name, size, color)
    w, h = t.width + 0.5, t.height + 0.22
    body = Polygon([-w / 2 + 0.2, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2, 0], [-w / 2 + 0.2, -h / 2, 0],
                   [-w / 2, 0, 0], stroke_color=color, stroke_width=2).set_fill(color, 0.12)
    hole = Circle(radius=0.04, stroke_color=color, stroke_width=2).move_to([-w / 2 + 0.17, 0, 0])
    t.move_to(body).shift(RIGHT * 0.1)
    return VGroup(body, hole, t)


def term20(lines, title, **kw):
    """The kit terminal with its title at 20 pt (the kit draws it at 18)."""
    t = terminal(lines, title=title, **kw)
    t[2].become(sans(title, 20, S.GREY).move_to(t[2]))
    return t


class ReadHistory(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the branches that did not ship
        main_line = Line([-6.2, MY, 0], [6.2, MY, 0], color=S.GREY, stroke_width=3)
        main_beads = VGroup(*[commit_dot(S.GREY, radius=0.09).move_to([x, MY, 0])
                              for x in np.arange(-6.0, 6.21, 0.55)])
        m4_flag = flag_left("milestone4", 6.2, MY, 0.6)
        with self.voiceover(SAY[0]) as vo:
            head = serif("Not everything ships.", 30, S.WHITE).move_to([-3.6, 3.05, 0])
            self.play(Create(main_line), FadeIn(main_beads, lag_ratio=0.05), FadeIn(m4_flag), FadeIn(head),
                      run_time=1.0)
            vo.wait_until("Helen's two persona branches")
            fork = Dot([FORK_X, MY, 0], radius=0.11, color=HELEN)
            r_stem = DashedLine([FORK_X, MY, 0], [-2.6, RY, 0], color=S.GREY, stroke_width=2.5)
            s_stem = DashedLine([FORK_X, MY, 0], [-2.6, SY, 0], color=S.GREY, stroke_width=2.5)
            r_xs = np.arange(-2.6, -0.55, 0.4)
            s_xs = [-2.6, -2.1]
            r_seg = DashedLine([-2.6, RY, 0], [r_xs[-1], RY, 0], color=S.GREY, stroke_width=2.5)
            s_seg = DashedLine([-2.6, SY, 0], [s_xs[-1], SY, 0], color=S.GREY, stroke_width=2.5)
            r_beads = VGroup(*[commit_dot(HELEN, radius=0.1, hollow=True).move_to([x, RY, 0]) for x in r_xs])
            s_beads = VGroup(*[commit_dot(HELEN, radius=0.1, hollow=True).move_to([x, SY, 0]) for x in s_xs])
            r_lab = VGroup(mono("refusal_agent", 20, HELEN), sans("· 28 commits", 20, S.GREY)).arrange(RIGHT, buff=0.12)
            r_lab.move_to([-2.7 + r_lab.width / 2, RY + 0.42, 0])
            s_lab = VGroup(mono("submissive_agent", 20, HELEN), sans("· 2", 20, S.GREY)).arrange(RIGHT, buff=0.12)
            s_lab.move_to([-2.7 + s_lab.width / 2, SY + 0.42, 0])
            self.play(FadeIn(fork, scale=0.5), Create(r_stem), Create(s_stem), run_time=0.6)
            self.play(Create(r_seg), Create(s_seg), FadeIn(r_beads, lag_ratio=0.15), FadeIn(s_beads, lag_ratio=0.3),
                      FadeIn(r_lab), FadeIn(s_lab), run_time=1.2)
            r_tick = not_merged_tick(20).next_to(r_beads[-1], RIGHT, buff=0.2)
            s_tick = not_merged_tick(20).next_to(s_beads[-1], RIGHT, buff=0.2)
            self.play(FadeIn(r_tick, shift=LEFT * 0.2), FadeIn(s_tick, shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("tried an agent that greets")
            subj = text_panel(["# Helen, 11-05 / 11-06: commit subjects (trimmed)",
                               "· the receptionist prompt",
                               "· the agent speaks first",
                               "· the phone-number confirmation gate",
                               "· the two-stage call"], size=20, colors={0: S.GREY})
            subj.move_to([0, -2.25, 0])
            self.play(FadeIn(subj.bg), FadeIn(subj.rows[0]), FadeIn(subj.rows[1]), run_time=0.5)
            for i, a in zip((2, 3, 4), ("greets the caller first", "a phone number check", "and a two-stage call")):
                vo.wait_until(a)
                self.play(FadeIn(subj.rows[i], shift=RIGHT * 0.15),
                          Indicate(r_beads[min(i + 1, len(r_beads) - 1)], color=HELEN), run_time=0.5)
            vo.wait_until("Twenty-nine commits")
            term = term20(["$ git merge-base --is-ancestor 79dbabc origin/milestone4; echo $?",
                             "1",
                             "$ git rev-list --count ^origin/milestone4 \\",
                             "    origin/refusal_agent origin/submissive_agent",
                             "29"], title="history", size=20, colors={1: STALE_C, 4: S.YELLOW})
            term.move_to([0, -2.2, 0])
            self.play(FadeOut(subj), FadeIn(term), run_time=0.6)
            # count the unmerged beads once: a pulse runs along both branches
            self.play(LaggedStart(*[Indicate(b, color=S.YELLOW, scale_factor=1.5) for b in [*r_beads, *s_beads]],
                                  lag_ratio=0.12), run_time=1.2)
            vo.wait_until("kept as branches and tags")
            r_pin = tag_pin("refusal_agent-pre-intake-rework")
            s_pin = tag_pin("submissive_agent-2026-11-05")
            r_pin.move_to([6.4 - r_pin.width / 2, 3.05, 0])
            s_pin.move_to([6.4 - s_pin.width / 2, 2.45, 0])
            tags_lab = sans("tags", 20, S.GREY).next_to(r_pin, LEFT, buff=0.2)
            self.play(FadeIn(r_pin, shift=DOWN * 0.2), FadeIn(s_pin, shift=DOWN * 0.2), FadeIn(tags_lab),
                      run_time=0.7)
            vo.wait_until("That is normal")
            mtag = evidence_tag("measured")
            mtag.move_to([-6.4 + mtag.width / 2, 2.45, 0])
            self.play(FadeIn(mtag), Circumscribe(VGroup(r_pin, s_pin), color=HELEN), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- main is 71 behind
        with self.voiceover(SAY[1]) as vo:
            side = VGroup(fork, r_stem, s_stem, r_seg, s_seg, r_beads, s_beads, r_lab, s_lab, r_tick, s_tick,
                          r_pin, s_pin, tags_lab, mtag, term, head)
            self.play(FadeOut(side), run_time=0.6)
            main_x = main_beads[3].get_center()[0]
            main_flag = flag_left("main", main_x, MY, 1.15, color=S.GOLD)
            vo.wait_until("it sits seventy-one commits behind")
            self.play(FadeIn(main_flag, shift=DOWN * 0.2), run_time=0.5)
            ahead = VGroup(*main_beads[4:])
            br = Brace(VGroup(*ahead), DOWN, buff=0.15, color=S.YELLOW)
            br_lab = sans("71 commits main has not seen", 22, S.YELLOW).next_to(br, DOWN, buff=0.12)
            self.play(GrowFromCenter(br), FadeIn(br_lab),
                      LaggedStart(*[Indicate(b, color=S.YELLOW, scale_factor=1.6) for b in ahead], lag_ratio=0.08),
                      run_time=1.4)
            term2 = term20(["$ git rev-list --count origin/main..origin/milestone4", "71"], title="history",
                             size=20, colors={1: S.YELLOW})
            term2.move_to([0, -2.7, 0])
            self.play(FadeIn(term2), run_time=0.5)
            vo.wait_until("Catching it up would be a fast-forward")
            card = what_is("fast-forward", ["catching a branch up by just moving its name",
                                            "forward, because nothing diverged"], width=7.0)
            card.head[0].become(sans("WHAT IS", 20, QUERY_C).move_to(card.head[0], aligned_edge=RIGHT))
            card.bg.stretch_to_fit_width(card.bg.width + 0.2).shift(LEFT * 0.1)
            card.move_to([-1.2, 2.2, 0])
            self.play(FadeIn(card, shift=DOWN * 0.2), run_time=0.5)
            target_x = main_beads[-1].get_center()[0]
            self.play(main_flag.animate.shift(RIGHT * (target_x - main_x + 0.0)),
                      LaggedStart(*[b.animate.set_color(S.GOLD) for b in ahead], lag_ratio=0.1),
                      run_time=2.2)
            ff = sans("nothing else changes: same commits, the name moves", 22, S.GOLD)
            ff.move_to([0, 0.75, 0])
            self.play(FadeIn(ff), FadeOut(br), FadeOut(br_lab), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- one stale line
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(main_line, main_beads, m4_flag, main_flag, term2, card, ff)), run_time=0.6)
            hab = serif("When a document says something, check when that sentence was written.", 26, S.WHITE)
            hab.move_to([0, 3.15, 0])
            self.play(FadeIn(hab), run_time=0.6)
            vo.wait_until("Git blame shows")
            blame = term20(["$ git blame -L 351,351 --date=short README.md",
                              "4aac8dc (Claude 2026-11-12 351)",
                              "    The service stays up until Milestone 3 is graded."], title="README.md, line 351",
                             size=20, colors={0: S.GREY})
            blame.move_to([0, 1.75, 0])
            self.play(FadeIn(blame), run_time=0.6)
            # timeline 11-12 → 12-01
            tx0, tx1, TY = -5.0, 5.0, 0.35

            def tx(day):   # day of November (12-01 = 31)
                return tx0 + (tx1 - tx0) * (day - 12) / (31 - 12)
            tl = Line([tx0, TY, 0], [tx1, TY, 0], color=S.GREY, stroke_width=2.5)
            tl_l = VGroup(mono("11-12", 20, S.GREY).move_to([tx(12), TY - 0.32, 0]),
                          mono("11-26", 20, S.GREY).move_to([tx(26), TY - 0.32, 0]),
                          mono("12-01", 20, S.GREY).move_to([tx(31), TY - 0.32, 0]))
            written = Dot([tx(12), TY, 0], radius=0.12, color=S.WHITE)
            date_hl = SurroundingRectangle(blame.rows[1][14:24], color=S.YELLOW, buff=0.05)
            self.play(Create(tl), FadeIn(tl_l), run_time=0.6)
            self.play(Create(date_hl), TransformFromCopy(blame.rows[1][14:24], written), run_time=0.9)
            w_lab = sans("line written", 20, S.WHITE).next_to(written, UP, buff=0.15)
            self.play(FadeIn(w_lab), run_time=0.3)
            vo.wait_until("The service was deleted")
            cur = Triangle(color=S.YELLOW, fill_opacity=1, stroke_width=0).scale(0.11).rotate(PI)
            cur.move_to([tx(12), TY + 0.25, 0])
            self.play(FadeIn(cur), run_time=0.2)
            self.play(cur.animate.move_to([tx(26), TY + 0.25, 0]), run_time=1.2, rate_func=smooth)
            gone = Dot([tx(26), TY, 0], radius=0.12, color=STALE_C)
            st = stamp("deleted 11-26", size=24, angle=0.08).move_to([tx(26), TY - 0.98, 0])
            self.play(FadeIn(gone, scale=0.5), FadeIn(st, scale=1.6), run_time=0.6)
            ul = Line(blame.rows[2].get_corner(DL) + DOWN * 0.05 + RIGHT * 0.35, blame.rows[2].get_corner(DR) +
                      DOWN * 0.05, color=STALE_C, stroke_width=4)
            self.play(Create(ul), blame.rows[2].animate.set_color(STALE_C), run_time=0.7)
            ntag = evidence_tag("notes", "docs/testing.md:166")
            ntag.next_to(st, LEFT, buff=0.4)
            self.play(FadeIn(ntag), run_time=0.3)
            vo.wait_until("A line written before the event")
            rule = pill("a line written before the event it describes may be stale", S.YELLOW, size=24)
            rule.move_to([0, -1.62, 0])
            self.play(FadeIn(rule, scale=0.95), run_time=0.6)
            c1 = text_panel(["docs/OPEN_ITEMS.md · last touched 10-19",
                             "still lists the M2 screenshot as \"to write\""], size=20, font=S.FONT_SANS)
            c2 = text_panel(["providers/__init__.py:56",
                             "still says \"Amazon Nova 2 Sonic\""], size=20, font=S.FONT_SANS)
            for c in (c1, c2):
                c.bg.set_stroke(STALE_C, 1.5)
            VGroup(c1, c2).arrange(RIGHT, buff=0.35).move_to([0, -2.5, 0])
            self.play(FadeIn(c1, shift=UP * 0.2), FadeIn(c2, shift=UP * 0.2), run_time=0.7)
            chip_ = VGroup(pill("fix before 12-01", STALE_C, size=20), see_chips("E12")).arrange(RIGHT, buff=0.2)
            chip_.move_to([6.4 - chip_.width / 2, -3.38, 0])
            ctag = VGroup(evidence_tag("code"), evidence_tag("measured")).arrange(RIGHT, buff=0.15)
            ctag.move_to([-6.4 + ctag.width / 2, -3.38, 0])
            self.play(FadeIn(chip_), FadeIn(ctag), run_time=0.5)
            self.wait(max(0.1, vo.remaining()))
        self.wait(3.0)      # time to read the two extra stale lines
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)

