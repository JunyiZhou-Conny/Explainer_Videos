"""S03 · A robot with a clean room (RunnerLife, first half).

1. Journey tracker ("runner"). ci.yml:7-14; three triggers each start a run (a WHITE dot to a run box); a fourth,
   "push to m4/foo, no PR", hits a wall (shown, not narrated). Course tag L21 05:21.
2. A WHITE GITHUB RUNNER box materialises empty; the laptop and yesterday's run are crossed out. Course tag 12:36.
3. The runner fills along a timeline: checkout (code slides in), setup-uv (a GREEN cache box drops from the
   GitHub storage strip, keyed on src/retrieve/uv.lock), uv sync --frozen, pytest (a progress bar).
4. The visitor badge GITHUB_TOKEN · contents: read; push · comment · release struck; the `just` sticky note;
   the push that starts nothing. PONDER (8 s).
5. Two runs for one PR push merge into one; "open a draft PR on your first push" (TEAM NOTES).
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, MONEY_C, NARRATION, QUERY_C, RUNNER_C, STORE_C, check_chip, chip, course_tag,
                    doc_glyph, evidence_tag, journey, laptop_frame, mono, runner_box, runner_glyph, sans, serif,
                    sticky, storage_strip, stored_box, text_panel)

SAY = NARRATION["S03"]


def indent_panel(lines, size=20, **kw):
    """text_panel that keeps leading-space indentation (Text drops leading spaces)."""
    g = text_panel(lines, size=size, **kw)
    cw = mono("M" * 20, size).width / 20
    for ln, row in zip(lines, g.rows):
        n = len(ln) - len(ln.lstrip(" "))
        if n and ln.strip():
            row.shift(RIGHT * n * cw)
    left = g.bg.get_left()[0]
    g.bg.stretch_to_fit_width(g.rows.get_right()[0] - left + 0.25)
    g.bg.align_to([left, 0, 0], LEFT)
    return g


def run_box(label="run", color=S.WHITE):
    r = RoundedRectangle(width=1.3, height=0.6, corner_radius=0.1, stroke_color=color, stroke_width=2)
    return VGroup(r, sans(label, 20, color).move_to(r))


def cross(m, color=BAD_C, w=4):
    return VGroup(Line(m.get_corner(UL), m.get_corner(DR), color=color, stroke_width=w),
                  Line(m.get_corner(DL), m.get_corner(UR), color=color, stroke_width=w))


class RunnerLife(VoiceScene):
    def construct(self):
        jt = journey("runner", y=3.3, size=20)

        # 1 ---------------------------------------------------------------- when does it wake up?
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(jt, shift=DOWN * 0.2), run_time=0.7)
            panel = indent_panel(["# .github/workflows/ci.yml:7-14",
                                  "on:",
                                  "  pull_request:",
                                  "  push:",
                                  "    branches: [main, milestone4]",
                                  "  workflow_dispatch:",
                                  "",
                                  "permissions:",
                                  "  contents: read"], size=20, colors={0: S.GREY})
            panel.move_to([0, 0.35, 0]).set_x(-6.45 + panel.width / 2)
            ctag = course_tag("L21", "05:21")
            ctag.move_to([-6.45 + ctag.width / 2, -3.2, 0])
            vo.wait_until("A workflow is a recipe")
            self.play(FadeIn(panel, shift=RIGHT * 0.2), FadeIn(ctag), run_time=0.8)
            # triggers -> run boxes
            tx, rx, wall_x = 0.95, 5.6, 4.1
            ys = [1.85, 0.75, -0.35, -1.6]
            trig = [chip("pull_request", S.WHITE, size=20),
                    chip("push · main / milestone4", S.WHITE, size=20),
                    VGroup(RoundedRectangle(width=2.2, height=0.5, corner_radius=0.1, stroke_color=S.WHITE,
                                            stroke_width=2).set_fill(S.GREY_DARK, 1),
                           sans("Run workflow  ▾", 20, S.WHITE)),
                    chip("push · m4/foo · no PR", S.GREY, size=20)]
            trig[2][1].move_to(trig[2][0])
            for t, y in zip(trig, ys):
                t.move_to([0, y, 0]).set_x(tx + t.width / 2 - 1.0)
            runs = [run_box("run").move_to([rx, y, 0]) for y in ys[:3]]
            hl_rows = [[2], [3, 4], [5]]
            anchors = ["any pull request", "a push to main", "a button"]
            hl = None
            for i in range(3):
                vo.wait_until(anchors[i])
                new_hl = SurroundingRectangle(VGroup(*[panel.rows[k] for k in hl_rows[i]]), color=QUERY_C,
                                              buff=0.05, corner_radius=0.05)
                dot = Dot(trig[i].get_right() + RIGHT * 0.1, radius=0.09, color=S.WHITE)
                self.play(FadeIn(trig[i], shift=LEFT * 0.2),
                          (ReplacementTransform(hl, new_hl) if hl else Create(new_hl)), run_time=0.5)
                hl = new_hl
                self.add(dot)
                self.play(dot.animate.move_to(runs[i].get_left()), run_time=0.6, rate_func=linear)
                self.play(FadeOut(dot, scale=0.3), FadeIn(runs[i], scale=0.8), run_time=0.35)
            # the fourth push hits a wall (shown, not narrated)
            wall = Line([wall_x, ys[3] - 0.4, 0], [wall_x, ys[3] + 0.4, 0], color=BAD_C, stroke_width=6)
            self.play(FadeIn(trig[3], shift=LEFT * 0.2), Create(wall), run_time=0.5)
            dot = Dot(trig[3].get_right() + RIGHT * 0.1, radius=0.09, color=S.GREY)
            self.add(dot)
            self.play(dot.animate.move_to([wall_x - 0.15, ys[3], 0]), run_time=0.45, rate_func=rush_into)
            nothing = sans("nothing starts", 20, S.GREY).move_to([rx, ys[3], 0])
            self.play(FadeOut(dot, scale=0.2), Wiggle(wall), FadeIn(nothing), run_time=0.6)
            self.wait(vo.remaining(0.1))

        # 2 ---------------------------------------------------------------- a fresh rented machine
        RX, RY, RW, RH = 1.0, -0.95, 10.4, 3.5
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(panel, hl, ctag, wall, nothing, *trig, *runs)), run_time=0.6)
            runner = runner_box(RW, RH, "ubuntu-latest", size=20).move_to([RX, RY, 0])
            fresh = VGroup(serif("fresh VM, nothing installed", 30, S.WHITE),
                           serif("clean on arrival · wiped at checkout", 26, S.GREY)).arrange(DOWN, buff=0.2)
            fresh.move_to(runner.frame).shift(DOWN * 0.15)
            ctag2 = course_tag("L21", "12:36")
            ctag2.move_to([6.45 - ctag2.width / 2, -3.2, 0])
            vo.wait_until("brand new")
            self.play(Create(runner.frame), FadeIn(runner.tag), run_time=1.0)
            self.play(FadeIn(fresh[0]), FadeIn(ctag2), run_time=0.6)
            vo.wait_until("Think of a hotel")
            self.play(FadeIn(fresh[1], shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Nothing from your laptop")
            lap = laptop_frame(1.5, 0.95, "your laptop")
            lap.remove(lap[2])
            lap.add(sans("your laptop", 20, S.GREY).next_to(lap, DOWN, buff=0.1))
            lap.move_to([-5.55, 0.15, 0])
            lap_x = cross(lap[0])
            yest = VGroup(runner_glyph(0.5), sans("yesterday's run", 20, S.GREY)).arrange(DOWN, buff=0.12)
            yest.move_to([-5.55, -1.9, 0])
            yest_x = cross(yest[0])
            self.play(FadeIn(lap), run_time=0.4)
            self.play(Create(lap_x), run_time=0.4)
            vo.wait_until("and nothing from yesterday")
            self.play(FadeIn(yest), run_time=0.4)
            self.play(Create(yest_x), run_time=0.4)
            self.wait(vo.remaining(0.1))

        # 3 ---------------------------------------------------------------- one runner's life
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(fresh, lap, lap_x, yest, yest_x, ctag2)), run_time=0.5)
            strip = storage_strip(width=RW, height=0.7, size=20).move_to([RX, 1.85, 0])
            strip[1].next_to(strip[0], DOWN, buff=0.06).align_to(strip[0], RIGHT)
            cols = [RX - RW / 2 + RW / 8 * (2 * i + 1) for i in range(4)]
            step_y = runner.frame.get_top()[1] - 0.85
            names = ["checkout", "setup-uv", "uv sync --frozen", "pytest"]
            steps = VGroup(*[mono(n, 20, S.WHITE).move_to([x, step_y, 0]) for n, x in zip(names, cols)])
            seps = VGroup(*[DashedLine([RX - RW / 2 + RW / 4 * k, step_y + 0.3, 0],
                                       [RX - RW / 2 + RW / 4 * k, runner.frame.get_bottom()[1] + 0.55, 0],
                                       color=S.GREY_DARK, stroke_width=1.5) for k in (1, 2, 3)])
            time_ar = Arrow([RX - RW / 2 + 0.3, runner.frame.get_bottom()[1] + 0.3, 0],
                            [RX + RW / 2 - 0.3, runner.frame.get_bottom()[1] + 0.3, 0], color=S.GREY_DARK,
                            stroke_width=2, buff=0, tip_length=0.15)
            tag_code = evidence_tag("code", "ci.yml:25-28, 76-82")
            tag_code.move_to([-6.45 + tag_code.width / 2, -3.2, 0])
            vis_y = step_y - 1.05
            self.play(FadeIn(strip), Create(seps), GrowArrow(time_ar), FadeIn(tag_code), run_time=0.8)
            # checkout
            vo.wait_until("checks out our code")
            self.play(FadeIn(steps[0]), run_time=0.3)
            code = VGroup(*[doc_glyph(CODE_C, width=0.42, height=0.55, lines=3) for _ in range(3)]
                          ).arrange(RIGHT, buff=0.12).move_to([cols[0], vis_y, 0])
            code_lab = sans("our code", 20, CODE_C).next_to(code, DOWN, buff=0.15)
            self.play(LaggedStart(*[FadeIn(d, shift=RIGHT * 1.2) for d in code], lag_ratio=0.2),
                      FadeIn(code_lab), run_time=0.9)
            # setup-uv + the cache restored from storage
            vo.wait_until("It restores")
            self.play(FadeIn(steps[1]), run_time=0.3)
            cache = stored_box("uv cache", size=20).move_to([cols[1], strip[0].get_center()[1], 0])
            self.play(FadeIn(cache, scale=0.8), run_time=0.4)
            self.play(cache.animate.move_to([cols[1], vis_y + 0.05, 0]), run_time=0.8, rate_func=smooth)
            vo.wait_until("keyed on the lock file")
            key = VGroup(sans("key", 20, S.GREY), mono("src/retrieve/", 20, QUERY_C), mono("uv.lock", 20, QUERY_C)
                         ).arrange(DOWN, buff=0.06)
            key.next_to(cache, DOWN, buff=0.15)
            self.play(FadeIn(key, shift=UP * 0.1), run_time=0.5)
            # uv sync --frozen
            vo.wait_until("and installs exactly")
            self.play(FadeIn(steps[2]), run_time=0.3)
            pkgs = VGroup(*[Square(0.28, stroke_color=CODE_C, stroke_width=1.5).set_fill(CODE_C, 0.35)
                            for _ in range(12)]).arrange_in_grid(rows=3, cols=4, buff=0.1)
            pkgs.move_to([cols[2], vis_y + 0.05, 0])
            lock_frame = DashedVMobject(SurroundingRectangle(pkgs, buff=0.12, corner_radius=0.08), num_dashes=30)
            lock_frame.set_stroke(QUERY_C, 2)
            lock_lab = sans("exactly the lock file", 20, QUERY_C).next_to(lock_frame, DOWN, buff=0.12)
            self.play(Create(lock_frame), FadeIn(lock_lab), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in pkgs], lag_ratio=0.08), run_time=1.2)
            # pytest
            vo.wait_until("Then it runs the tests")
            self.play(FadeIn(steps[3]), run_time=0.3)
            bar_bg = RoundedRectangle(width=2.1, height=0.32, corner_radius=0.08, stroke_color=S.GREY,
                                      stroke_width=1.5).move_to([cols[3], vis_y + 0.2, 0])
            bar = Rectangle(width=0.01, height=0.24, stroke_width=0).set_fill(S.WHITE, 0.9)
            bar.move_to(bar_bg.get_left() + RIGHT * 0.05, aligned_edge=LEFT)
            self.play(FadeIn(bar_bg), run_time=0.2)
            self.play(bar.animate.stretch_to_fit_width(2.0).move_to(bar_bg.get_left() + RIGHT * 0.05,
                                                                      aligned_edge=LEFT),
                      run_time=1.2, rate_func=linear)
            ok = check_chip("passed", "passed", size=20).next_to(bar_bg, DOWN, buff=0.25)
            self.play(FadeIn(ok, scale=1.2), run_time=0.4)
            self.wait(vo.remaining(0.1))

        life = VGroup(steps, seps, time_ar, code, code_lab, cache, key, pkgs, lock_frame, lock_lab, bar_bg, bar, ok)

        # 4 ---------------------------------------------------------------- the badge; no `just`
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(life), FadeOut(tag_code), run_time=0.6)
            badge_t = VGroup(mono("GITHUB_TOKEN", 24, S.BG), mono("contents: read", 24, S.BG)
                             ).arrange(DOWN, buff=0.08)
            badge_bg = RoundedRectangle(width=badge_t.width + 0.5, height=badge_t.height + 0.4, corner_radius=0.12,
                                        stroke_width=0).set_fill(S.WHITE, 0.95)
            clip_ = RoundedRectangle(width=0.5, height=0.14, corner_radius=0.05, stroke_width=0
                                     ).set_fill(S.GREY, 1).next_to(badge_bg, UP, buff=-0.07)
            badge = VGroup(badge_bg, badge_t, clip_)
            badge_bg.move_to(badge_t)
            clip_.next_to(badge_bg, UP, buff=-0.07)
            badge.move_to([RX - 2.4, RY + 0.6, 0])
            self.play(FadeIn(badge, shift=DOWN * 0.4), run_time=0.7)
            vo.wait_until("can read our code")
            can = VGroup(mono("read the code", 22, S.WHITE), check_chip("yes", "passed", size=20)
                         ).arrange(RIGHT, buff=0.25)
            acts = VGroup(*[mono(a, 22, S.GREY) for a in ("push", "comment", "release")]).arrange(RIGHT, buff=0.45)
            col = VGroup(can, acts).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(badge, RIGHT, buff=0.8)
            self.play(FadeIn(can), run_time=0.5)
            vo.wait_until("but it cannot push")
            self.play(FadeIn(acts), run_time=0.4)
            strikes = VGroup(*[Line(a.get_left() + LEFT * 0.06, a.get_right() + RIGHT * 0.06, color=BAD_C,
                                    stroke_width=4) for a in acts])
            self.play(LaggedStart(*[Create(s_) for s_ in strikes], lag_ratio=0.3), run_time=0.9)
            vo.wait_until("And just is not installed")
            note = sticky("just isn't installed on the runners —", "each step names the recipe it mirrors",
                          size=20, color=QUERY_C)
            note.move_to([RX, RY - 1.2, 0])
            note.align_to(runner.frame, DOWN).shift(UP * 0.25)
            note_src = mono("ci.yml:4", 20, S.GREY).next_to(note, RIGHT, buff=0.2)
            self.play(FadeIn(note, shift=UP * 0.2, rotate=0.05), FadeIn(note_src), run_time=0.6)
            step_name = mono('- name: Unit tests with coverage (just cov)', 20, S.WHITE)
            # (the recipe in the step name, shown just above the sticky note)
            step_name.next_to(note, UP, buff=0.2).set_x(RX)
            self.play(FadeIn(step_name), run_time=0.5)
            vo.wait_until("Now notice the push")
            self.play(FadeOut(VGroup(badge, can, acts, strikes, note, note_src, step_name, runner, strip)),
                      run_time=0.6)
            foo = chip("push · m4/foo · no PR", S.GREY, size=22).move_to([-2.8, 0, 0])
            wall = Line([0.6, -0.6, 0], [0.6, 0.6, 0], color=BAD_C, stroke_width=6)
            none = sans("nothing starts", 22, S.GREY).move_to([3.0, 0, 0])
            self.play(FadeIn(foo), Create(wall), run_time=0.5)
            dot = Dot(foo.get_right() + RIGHT * 0.1, radius=0.1, color=S.GREY)
            self.add(dot)
            self.play(dot.animate.move_to([0.45, 0, 0]), run_time=0.5, rate_func=rush_into)
            self.play(FadeOut(dot, scale=0.2), Wiggle(wall), FadeIn(none), run_time=0.6)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(VGroup(foo, wall, none)), run_time=0.4)
        ponder = pause_and_ponder(self, "The old tests.yml ran on every push.\nWhy did ci.yml stop doing that?",
                                  seconds=8, width=10.5)

        # 5 ---------------------------------------------------------------- two runs become one
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(ponder), run_time=0.5)
            commit = VGroup(Dot(radius=0.12, color=S.WHITE), mono("one push to a PR branch", 22, S.WHITE)
                            ).arrange(RIGHT, buff=0.2).move_to([-3.6, 1.3, 0])
            r_push = VGroup(runner_glyph(0.42), sans("run · push", 20, S.WHITE)).arrange(RIGHT, buff=0.15)
            r_pr = VGroup(runner_glyph(0.42), sans("run · pull_request", 20, S.WHITE)).arrange(RIGHT, buff=0.15)
            r_push.move_to([2.6, 1.9, 0])
            r_pr.move_to([2.6, 0.7, 0])
            a1 = Arrow(commit.get_right(), r_push.get_left(), color=S.GREY, buff=0.2, stroke_width=3)
            a2 = Arrow(commit.get_right(), r_pr.get_left(), color=S.GREY, buff=0.2, stroke_width=3)
            old_lab = sans("old tests.yml", 20, S.GOLD).next_to(commit, UP, buff=0.3)
            self.play(FadeIn(commit), FadeIn(old_lab), run_time=0.5)
            vo.wait_until("once as a push")
            self.play(GrowArrow(a1), FadeIn(r_push, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("and once as a pull request")
            self.play(GrowArrow(a2), FadeIn(r_pr, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("doubling the minutes")
            coin = VGroup(Circle(radius=0.16, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35),
                          mono("× 2 minutes", 24, MONEY_C)).arrange(RIGHT, buff=0.15)
            coin.next_to(VGroup(r_push, r_pr), RIGHT, buff=0.4)
            if coin.get_right()[0] > 6.5:
                coin.shift(LEFT * (coin.get_right()[0] - 6.5))
            self.play(FadeIn(coin, scale=1.2), run_time=0.5)
            vo.wait_until("Now a feature branch")
            new_lab = sans("ci.yml", 20, "#9FB4FF").move_to(old_lab)
            one = VGroup(runner_glyph(0.42), sans("run · pull_request", 20, S.WHITE)).arrange(RIGHT, buff=0.15)
            one.move_to([2.6, 1.3, 0])
            a3 = Arrow(commit.get_right(), one.get_left(), color=S.GREY, buff=0.2, stroke_width=3)
            self.play(ReplacementTransform(VGroup(r_push, r_pr), one), ReplacementTransform(VGroup(a1, a2), a3),
                      FadeOut(coin), ReplacementTransform(old_lab, new_lab), run_time=1.0)
            vo.wait_until("So open a draft")
            draft = VGroup(serif("open a draft PR on your first push", 34, S.WHITE))
            dbg = RoundedRectangle(width=draft.width + 0.7, height=draft.height + 0.5, corner_radius=0.14,
                                   stroke_color=QUERY_C, stroke_width=2.5).move_to(draft)
            dg = VGroup(dbg, draft).move_to([0, -1.2, 0])
            notes = evidence_tag("notes", "4-ci-github-actions.md:611-614").next_to(dg, DOWN, buff=0.3)
            self.play(FadeIn(dg, scale=0.95), FadeIn(notes), run_time=0.7)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(VGroup(commit, new_lab, one, a3, dg, notes, jt)), run_time=0.8)
