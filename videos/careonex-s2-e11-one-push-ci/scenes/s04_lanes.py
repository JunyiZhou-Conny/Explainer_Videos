"""S04 · Lanes, and what survives a runner (READ IN CODE ci.yml:16-18, 105-114; TEAM NOTES 4-ci-github-actions.md:591, :602).

1. Lane 1, a pull request (group ci-23, cancel-in-progress true): push 2 cancels run 1, run 2 goes green.
2. Lane 2, pushes to milestone4 (group ci-<run id>): three merges, three groups, three green results.
   Inset: the rejected "one group per branch": one running + one waiting; the third merge replaces the waiting
   run, so the middle merge ends cancelled with no result.
3. RunnerLife (end): summary card floats to the run page, cache and artifacts rise to GitHub storage,
   the runner dissolves; only the GREEN boxes survive.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, NARRATION, QUERY_C, STORE_C, check_chip, evidence_tag, journey, mono, runner_box,
                    sans, serif, stamp, storage_strip, stored_box, text_panel)

SAY = NARRATION["S04"]

LANE_X0, LANE_X1 = -2.6, 6.2


def commit_dot(color=S.WHITE) -> VGroup:
    d = Circle(radius=0.13, stroke_color=color, stroke_width=3).set_fill(S.BG, 1)
    return VGroup(d)


def run_bar(x0: float, x1: float, y: float, color=CODE_C, h: float = 0.36) -> Rectangle:
    r = Rectangle(width=max(0.02, x1 - x0), height=h, stroke_color=color, stroke_width=2).set_fill(color, 0.25)
    r.move_to([(x0 + x1) / 2, y, 0])
    return r


def grow(scene, bar: Rectangle, run_time: float):
    """Grow a bar from its left edge (a run in progress)."""
    left = bar.get_left()
    bar.save_state()
    bar.stretch_to_fit_width(0.02).move_to(left + RIGHT * 0.01)
    scene.add(bar)
    scene.play(bar.animate.restore(), run_time=run_time, rate_func=linear)


def slash_over(m, color=S.GREY) -> Line:
    return Line(m.get_corner(DL) + LEFT * 0.05, m.get_corner(UR) + RIGHT * 0.05, color=color, stroke_width=4)


class ConcurrencyLanes(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- lane 1: a pull request
        with self.voiceover(SAY[0]) as vo:
            jr = journey("runner", y=3.25, size=20)
            code = text_panel(["concurrency:",
                               "  group: ci-${{ github.event_name == 'pull_request'",
                               "            && github.event.pull_request.number || github.run_id }}",
                               "  cancel-in-progress: ${{ github.event_name == 'pull_request' }}"],
                              size=20, colors={0: S.GREY})
            if code.width > 10.6:
                code.scale_to_fit_width(10.6)
            ctag = VGroup(mono("ci.yml:16-18", 20, S.GREY), evidence_tag("code")).arrange(DOWN, buff=0.12,
                                                                                         aligned_edge=LEFT)
            top = VGroup(code, ctag).arrange(RIGHT, buff=0.3).next_to(jr, DOWN, buff=0.3)
            self.play(FadeIn(jr), run_time=0.5)
            self.play(FadeIn(code, shift=DOWN * 0.1), FadeIn(ctag), run_time=0.8)

            vo.wait_until("First, lanes")
            y1 = 0.05
            lab1 = VGroup(mono("PR #23", 24, S.WHITE), VGroup(sans("group", 20, S.GREY), mono("ci-23", 22, QUERY_C)
                                                              ).arrange(RIGHT, buff=0.12)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([-4.9, y1, 0])
            line1 = Line([LANE_X0, y1, 0], [LANE_X1, y1, 0], color=S.GREY_DARK, stroke_width=2)
            lane1_frame = RoundedRectangle(width=13.0, height=1.5, corner_radius=0.12, stroke_color=S.GREY_DARK,
                                           stroke_width=1.5).move_to([0, y1 - 0.1, 0])
            self.play(FadeIn(lane1_frame), FadeIn(lab1), Create(line1), run_time=0.8)
            self.play(Indicate(code.rows[3], color=QUERY_C, scale_factor=1.02), run_time=0.8)

            vo.wait_until("A new push")
            p1x, p2x = -2.2, 0.6
            c1 = commit_dot().move_to([p1x, y1, 0])
            c1l = sans("push 1", 20, S.GREY).next_to(c1, UP, buff=0.12)
            self.play(FadeIn(c1, scale=0.5), FadeIn(c1l), run_time=0.4)
            run1 = run_bar(p1x + 0.2, p2x + 1.0, y1 - 0.45)
            r1l = mono("run 1", 20, S.WHITE).move_to(run1).align_to(run1, LEFT).shift(RIGHT * 0.1)
            grow(self, run1, 1.4)
            self.add(r1l)
            c2 = commit_dot().move_to([p2x, y1, 0])
            c2l = sans("push 2", 20, S.GREY).next_to(c2, UP, buff=0.12)
            self.play(FadeIn(c2, scale=0.5), FadeIn(c2l), run_time=0.4)
            vo.wait_until("cancels that")
            sl = slash_over(run1)
            st = stamp("cancelled", S.GREY, size=20, angle=0.06).move_to(run1).set_z_index(3)
            st[1].set_fill(S.BG, 1)
            self.play(Create(sl), run1.animate.set_fill(S.GREY, 0.12).set_stroke(S.GREY), FadeOut(r1l), FadeIn(st, scale=1.3),
                      run_time=0.6)
            run2 = run_bar(p2x + 0.2, 4.6, y1 - 0.45 + 0.0)
            run2.shift(RIGHT * 0.0)
            # run 2 sits after the cancelled run on the same lane
            run2.stretch_to_fit_width(4.6 - (p2x + 1.15)).move_to([(p2x + 1.15 + 4.6) / 2, y1 - 0.45, 0])
            r2l = mono("run 2", 20, S.WHITE).move_to(run2).align_to(run2, LEFT).shift(RIGHT * 0.1)
            grow(self, run2, max(0.8, vo.remaining() - 1.4))
            self.add(r2l)
            ok2 = check_chip("passed", "passed", size=20).next_to(run2, RIGHT, buff=0.15)
            self.play(FadeIn(ok2, shift=LEFT * 0.1), run_time=0.5)
            lane1 = VGroup(lane1_frame, lab1, line1, c1, c1l, run1, r1l, sl, st, c2, c2l, run2, r2l, ok2)

        # 2 ---------------------------------------------------------------- lane 2: milestone4 pushes
        with self.voiceover(SAY[1]) as vo:
            y2 = -2.1
            lab2 = VGroup(mono("milestone4", 24, S.WHITE), sans("pushes", 20, S.GREY),
                          VGroup(sans("group", 20, S.GREY), mono("ci-<run id>", 20, QUERY_C)).arrange(RIGHT, buff=0.1)
                          ).arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([-4.85, y2, 0])
            line2 = Line([LANE_X0, y2 + 0.55, 0], [LANE_X1, y2 + 0.55, 0], color=S.GREY_DARK, stroke_width=2)
            lane2_frame = RoundedRectangle(width=13.0, height=2.2, corner_radius=0.12, stroke_color=S.GREY_DARK,
                                           stroke_width=1.5).move_to([0, y2 - 0.05, 0])
            self.play(FadeIn(lane2_frame), FadeIn(lab2), Create(line2), run_time=0.8)
            mx = [-2.2, -0.8, 0.6]
            colors = [S.BLUE, S.GOLD, S.PINK]
            runs2, chips2, dots2 = VGroup(), VGroup(), VGroup()
            for i, (x, col) in enumerate(zip(mx, colors)):
                d = commit_dot(col).move_to([x, y2 + 0.55, 0])
                dl = sans(f"merge {i + 1}", 20, S.GREY).next_to(d, UP, buff=0.1)
                dots2.add(VGroup(d, dl))
            ys = [y2 + 0.05, y2 - 0.42, y2 - 0.89]
            vo.wait_until("gets a lane of its own")
            for i in range(3):
                self.play(FadeIn(dots2[i], scale=0.6), run_time=0.35)
            bars = []
            for i, (x, col) in enumerate(zip(mx, colors)):
                b = Rectangle(width=4.0, height=0.36, stroke_color=col, stroke_width=2).set_fill(col, 0.2)
                b.move_to([x + 0.2 + 2.0, ys[i], 0])
                bars.append(b)
            for b in bars:
                left = b.get_left()
                b.save_state()
                b.stretch_to_fit_width(0.02).move_to(left + RIGHT * 0.01)
                self.add(b)
            self.play(*[b.animate.restore() for b in bars], run_time=2.0, rate_func=linear)
            for i, b in enumerate(bars):
                runs2.add(b, mono(f"run {i + 1}", 20, S.WHITE).move_to(b).align_to(b, LEFT).shift(RIGHT * 0.1))
                chips2.add(check_chip("passed", "passed", size=20).next_to(b, RIGHT, buff=0.12))
            self.add(*[m for m in runs2 if isinstance(m, Text)])
            vo.wait_until("never cancelled")
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in chips2], lag_ratio=0.3), run_time=0.9)
            vo.wait_until("and the commit we submit")
            self.play(Indicate(chips2[2], color=QUERY_C), run_time=0.8)
            lane2 = VGroup(lane2_frame, lab2, line2, dots2, runs2, chips2)

            # inset: the rejected "one group per branch"
            vo.wait_until("With one lane per branch")
            self.play(FadeOut(lane1), FadeOut(code), FadeOut(ctag), lane2.animate.set_opacity(0.25), run_time=0.6)
            yi = 1.4
            ihead = VGroup(sans("REJECTED: ONE GROUP PER BRANCH", 22, BAD_C), evidence_tag("notes", ":591")
                           ).arrange(RIGHT, buff=0.3).move_to([0, 2.65, 0])
            iframe = RoundedRectangle(width=13.0, height=2.75, corner_radius=0.12, stroke_color=BAD_C,
                                      stroke_width=1.8).move_to([0, yi + 0.1, 0])
            ilab = VGroup(mono("milestone4", 22), VGroup(sans("group", 20, S.GREY), mono("ci-milestone4", 20, QUERY_C)
                                                         ).arrange(RIGHT, buff=0.1)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([-4.75, yi + 0.1, 0])
            iline = Line([LANE_X0, yi + 0.8, 0], [LANE_X1, yi + 0.8, 0], color=S.GREY_DARK, stroke_width=2)
            self.play(FadeIn(iframe), FadeIn(ihead), FadeIn(ilab), Create(iline), run_time=0.6)
            idots = VGroup()
            for i, (x, col) in enumerate(zip(mx, colors)):
                d = commit_dot(col).move_to([x, yi + 0.8, 0])
                idots.add(d)
            iy = [yi + 0.3, yi - 0.15, yi - 0.6]
            # merge 1 runs
            self.play(FadeIn(idots[0], scale=0.6), run_time=0.3)
            ib1 = Rectangle(width=4.0, height=0.34, stroke_color=colors[0], stroke_width=2).set_fill(colors[0], 0.2)
            ib1.move_to([mx[0] + 0.2 + 2.0, iy[0], 0])
            # merge 2 waits
            w2 = DashedVMobject(Rectangle(width=1.6, height=0.34, stroke_color=colors[1], stroke_width=2),
                                num_dashes=20).move_to([mx[1] + 0.2 + 0.8, iy[1], 0])
            w2l = sans("waiting", 20, S.GREY).move_to(w2)
            left = ib1.get_left()
            ib1.save_state()
            ib1.stretch_to_fit_width(0.02).move_to(left + RIGHT * 0.01)
            self.add(ib1)
            self.play(ib1.animate.restore(), FadeIn(idots[1], scale=0.6, run_time=0.4),
                      Succession(Wait(0.4), FadeIn(VGroup(w2, w2l))), run_time=1.6, rate_func=linear)
            # merge 3 replaces the waiting run
            self.play(FadeIn(idots[2], scale=0.6), run_time=0.3)
            w3 = DashedVMobject(Rectangle(width=1.6, height=0.34, stroke_color=colors[2], stroke_width=2),
                                num_dashes=20).move_to([mx[2] + 0.2 + 0.8, iy[2], 0])
            w3l = sans("waiting", 20, S.GREY).move_to(w3)
            vo.wait_until("the middle one cancelled")
            sl2 = slash_over(w2)
            st2 = stamp("cancelled", S.GREY, size=20, angle=0.0).next_to(w2, RIGHT, buff=1.4)
            self.play(FadeIn(VGroup(w3, w3l)), Create(sl2), FadeIn(st2, scale=1.3), run_time=0.7)
            no_res = serif("the submitted commit has no result", 26, BAD_C).next_to(iframe, DOWN, buff=0.15)
            arr = Arrow(no_res.get_top() + LEFT * 1.0, idots[1].get_bottom() + DOWN * 0.05, buff=0.1, color=BAD_C,
                        stroke_width=3, tip_length=0.16)
            vo.wait_until("with no result")
            self.play(FadeIn(no_res, shift=UP * 0.1), Indicate(idots[1], color=BAD_C, scale_factor=1.4), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))
            inset = VGroup(ihead, iframe, ilab, iline, idots, ib1, w2, w2l, w3, w3l, sl2, st2, no_res)
            del arr

        # 3 ---------------------------------------------------------------- what survives a runner
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(inset), FadeOut(lane2), run_time=0.6)
            strip = storage_strip(width=12.4, height=0.8, size=20)
            strip[0].move_to([0, 2.3, 0])
            strip.frame.move_to([0, 2.3, 0])
            strip[1].next_to(strip.frame, DOWN, buff=0.08).align_to(strip.frame, LEFT)
            rb = runner_box(width=7.4, height=3.4, size=20).move_to([-2.75, -0.95, 0])
            head = sans("RULE 2 · WHAT SURVIVES", 22, QUERY_C).move_to([3.6, 1.5, 0])
            self.play(FadeIn(head), Create(strip[0]), FadeIn(strip[1]), run_time=0.7)
            self.play(Create(rb.frame), FadeIn(rb.tag), run_time=0.7)
            steps = VGroup(*[mono(s, 20, S.GREY) for s in ("checkout", "setup-uv", "uv sync --frozen", "pytest")]
                           ).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            steps.next_to(rb.tag, DOWN, buff=0.3).align_to(rb.tag, LEFT)
            ticks = VGroup(*[Text("✓", font_size=20, color=S.GREEN).next_to(s, LEFT, buff=0.12) for s in steps])
            steps.shift(RIGHT * 0.3)
            ticks.shift(RIGHT * 0.3)
            cache = stored_box("uv cache", size=20).move_to(rb.frame.get_center() + RIGHT * 2.05 + UP * 0.5)
            cov = stored_box("coverage.xml", size=20).move_to(rb.frame.get_center() + RIGHT * 2.05 + DOWN * 0.35)
            summ = text_panel(["### unit: retrieve", "Tests: 201 run, 0 failed", "Coverage: 86%"], size=20,
                              colors={0: S.GREY})
            self.play(LaggedStart(*[AnimationGroup(FadeIn(s), FadeIn(t)) for s, t in zip(steps, ticks)],
                                  lag_ratio=0.3), FadeIn(cache), FadeIn(cov), run_time=1.4)

            vo.wait_until("When a job ends")
            page = RoundedRectangle(width=summ.width + 0.4, height=2.2, corner_radius=0.12, stroke_color=S.GREY,
                                    stroke_width=2)
            page.move_to([6.35 - page.width / 2, -0.55, 0])
            summ.move_to(page)
            summ0 = summ.bg.copy().scale(0.25).move_to(rb.frame.get_center() + DOWN * 1.0)
            page_t = VGroup(sans("run page · Summary", 20, S.GREY), evidence_tag("illustration")
                            ).arrange(DOWN, buff=0.1).next_to(page, DOWN, buff=0.12)
            self.play(FadeIn(page), FadeIn(page_t), FadeIn(summ0), run_time=0.5)
            self.play(ReplacementTransform(summ0, summ.bg), run_time=0.9)
            self.play(FadeIn(summ.rows), run_time=0.4)
            # cache and artifacts rise into GitHub storage
            self.play(cache.animate.move_to(strip.slot(1, 4)), cov.animate.move_to(strip.slot(2, 4)), run_time=1.0)
            ret = mono("retention-days: 7", 20, STORE_C).next_to(cov, RIGHT, buff=0.3)
            # the runner dissolves into particles
            inside = VGroup(rb, steps, ticks)
            rng = np.random.default_rng(4)
            parts = VGroup(*[Dot(radius=0.03, color=S.WHITE).move_to(
                rb.frame.point_from_proportion(rng.random())) for _ in range(70)])
            self.play(FadeIn(parts, run_time=0.2))
            self.play(FadeOut(inside, scale=0.95),
                      *[p.animate.shift(np.array([rng.normal() * 0.8, rng.normal() * 0.8 - 0.4, 0])).set_opacity(0)
                        for p in parts], run_time=1.4)
            self.remove(parts)

            vo.wait_until("the cache")
            cl = serif("next run is faster", 22, S.GREY).next_to(strip.frame, DOWN, buff=0.45).align_to(cache, LEFT)
            self.play(Indicate(cache, color=STORE_C, scale_factor=1.15), FadeIn(cl), run_time=0.8)
            vo.wait_until("and the artifacts")
            al = serif("the reports it leaves behind", 22, S.GREY).next_to(cl, DOWN, buff=0.12).align_to(cl, LEFT)
            self.play(Indicate(cov, color=STORE_C, scale_factor=1.15), FadeIn(al), run_time=0.8)
            vo.wait_until("kept for seven days")
            ret.next_to(cov, RIGHT, buff=0.25)
            self.play(FadeIn(ret, shift=LEFT * 0.1), run_time=0.5)
            cap = serif("only caches and artifacts survive", 32, STORE_C).move_to([-1.6, -1.6, 0])
            self.play(Write(cap), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
