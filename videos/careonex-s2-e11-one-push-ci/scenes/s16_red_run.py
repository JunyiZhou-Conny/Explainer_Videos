"""S16 · Reading a red run (RedRun). `illustration`: built from the MEASURED drift experiment (the renamed key
header; 2 integration tests failed); no red run is recorded in the repo. READ IN CODE ci.yml:105-114, 165-173,
219, 230-258 (system-failure artifact: tests/system/test-results/ + compose-logs.txt, if: failure(), retention 7
days); justfile:111-118, 163-169; tests/system/pyproject.toml:12.

1. A PR with 13 passed chips and one RED integration -> the hand clicks it -> the job log names the failing test
   -> the laptop: just test-integration -k api_key -> the same two tests RED.
2. A RED system chip -> the system-failure artifact (screenshot, trace.zip, compose-logs.txt) -> download ->
   playwright show-trace -> the trace timeline, a playhead walking its steps.
3. The four-row card "CI check -> run it on your laptop".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, NARRATION, PASS_CHIP_C, QUERY_C, STORE_C, UNIT_SERVICES, check_chip,
                    evidence_tag, mono, sans, serif, stored_box, terminal, text_panel)

SAY = NARRATION["S16"]


# ------------------------------------------------------------------ local helpers
def cursor(color=S.WHITE) -> VGroup:
    """The robot hand (same pointer as S14/S15)."""
    tip = Polygon([0, 0, 0], [0, -0.5, 0], [0.12, -0.38, 0], [0.22, -0.6, 0], [0.31, -0.56, 0], [0.21, -0.35, 0],
                  [0.37, -0.35, 0], stroke_color=S.BG, stroke_width=2).set_fill(color, 1)
    ant = VGroup(Line([0.3, -0.62, 0], [0.42, -0.78, 0], color=color, stroke_width=2),
                 Dot([0.44, -0.8, 0], radius=0.05, color=QUERY_C))
    return VGroup(tip, ant).set_z_index(10)


def point_at(hand: VGroup, p) -> Animation:
    p = p.get_center() if hasattr(p, "get_center") else np.array(p)
    return hand.animate.shift(p - hand[0].get_vertices()[0] + np.array([0.05, -0.05, 0]))


def click(scene, target):
    ring = Circle(radius=0.12, stroke_color=QUERY_C, stroke_width=3).move_to(target)
    scene.play(ring.animate.scale(3).set_stroke(opacity=0), run_time=0.4)
    scene.remove(ring)


def term(lines, title, **kw) -> VGroup:
    """Series terminal, with its title re-set at 20 pt (the kit's 18 pt is under the floor)."""
    t = terminal(lines, title=title, **kw)
    t[2].become(sans(title, 20, S.GREY).move_to(t.bar))
    return t


def trail_arrow(a, b) -> Arrow:
    return Arrow(a.get_right(), b.get_left(), buff=0.12, color=S.GREY, stroke_width=3,
                 max_tip_length_to_length_ratio=0.25)


def pr_card(red: str) -> VGroup:
    """A pull request's checks panel: 14 chips in two columns, `red` failed, the rest passed."""
    names = ["lint"] + [f"unit ({s})" for s in UNIT_SERVICES] + ["coverage", "integration", "build", "system"]
    chips = VGroup(*[check_chip(n, "failed" if n == red else "passed", size=20) for n in names])
    col1 = VGroup(*chips[:7]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    col2 = VGroup(*chips[7:]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    cols = VGroup(col1, col2).arrange(RIGHT, buff=0.4, aligned_edge=UP)
    head = sans("Pull request · checks", 22, S.WHITE)
    inner = VGroup(head, cols).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.5, height=inner.height + 0.45, corner_radius=0.14,
                          stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to(inner)
    g = VGroup(bg, inner)
    g.chip = {n: c for n, c in zip(names, chips)}
    return g


class RedRun(VoiceScene):
    def construct(self):
        tag = evidence_tag("illustration", "drawn from our measured drift run", size=20).to_corner(UL, buff=0.55)
        TRAIL_Y = 2.55

        # 1 ---------------------------------------------------------------- red chip -> log -> laptop
        with self.voiceover(SAY[0]) as vo:
            pr = pr_card("integration").move_to([0, -0.4, 0])
            self.play(FadeIn(pr, shift=UP * 0.2), run_time=0.8)
            red = pr.chip["integration"]
            self.play(Indicate(red, color=BAD_C, scale_factor=1.12), run_time=0.8)
            vo.wait_until("This red run")
            self.play(FadeIn(tag), run_time=0.5)
            vo.wait_until("Click the red check")
            hand = cursor().move_to([4.5, -2.5, 0])
            self.play(FadeIn(hand), run_time=0.2)
            self.play(point_at(hand, red.bg.get_right() + LEFT * 0.4), run_time=0.7)
            click(self, red.bg.get_right() + LEFT * 0.4)
            crumb1 = red.copy()
            self.add(crumb1)
            self.play(FadeOut(pr), FadeOut(hand), crumb1.animate.move_to([-4.9, TRAIL_Y, 0]), run_time=0.7)
            log = term(["Run uv run pytest tests/integration",
                            "tests/integration/… ........F..F",
                            "E     … 401 Unauthorized …",
                            "FAILED …::test_the_api_key_is_sent_and_enforced",
                            "2 failed, 8 passed"],
                           title="job log · integration", size=20,
                           colors={2: BAD_C, 3: BAD_C, 4: BAD_C}).move_to([0.6, 0.6, 0])
            self.play(FadeIn(log.bar), FadeIn(log[1]), FadeIn(log[2]), FadeIn(log.body.bg), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.15) for r in log.rows], lag_ratio=0.35), run_time=1.6)
            hl = SurroundingRectangle(log.rows[3], color=QUERY_C, buff=0.06, stroke_width=2.5)
            self.play(Create(hl), run_time=0.5)
            crumb2 = VGroup(mono("test_the_api_key_…", 20, S.WHITE))
            crumb2.add(SurroundingRectangle(crumb2[0], color=QUERY_C, buff=0.08, stroke_width=2))
            crumb2.next_to(crumb1, RIGHT, buff=0.75)
            a1 = trail_arrow(crumb1, crumb2)
            self.play(GrowArrow(a1), TransformFromCopy(log.rows[3], crumb2), run_time=0.7)
            vo.wait_until("The same just recipe")
            self.play(FadeOut(log), FadeOut(hl), run_time=0.4)
            lap = term(["$ just test-integration -k api_key",
                            "…::test_the_api_key_is_sent_and_enforced FAILED",
                            "…::its typed-path twin" + " " * 19 + "FAILED",
                            "2 failed, 8 deselected"],
                           title="your laptop", size=20, colors={1: BAD_C, 2: BAD_C, 3: BAD_C}).move_to([0.4, 0.0, 0])
            self.play(FadeIn(VGroup(lap.bar, lap[1], lap[2], lap.body.bg, lap.rows[0])), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r) for r in lap.rows[1:]], lag_ratio=0.4), run_time=1.0)
            crumb3 = sans("your laptop", 22, S.WHITE).next_to(crumb2, RIGHT, buff=0.75)
            a2 = trail_arrow(crumb2, crumb3)
            self.play(GrowArrow(a2), FadeIn(crumb3), run_time=0.5)
            same = serif("same failure, on your machine", 26, S.WHITE).next_to(lap, DOWN, buff=0.35)
            self.play(FadeIn(same), run_time=0.4)

        # 2 ---------------------------------------------------------------- system-failure artifact -> trace
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(lap, same, crumb1, crumb2, crumb3, a1, a2)), run_time=0.5)
            sysc = check_chip("system", "failed", size=22).move_to([-5.2, TRAIL_Y, 0])
            self.play(FadeIn(sysc, scale=0.9), run_time=0.4)
            hand = cursor().move_to([-3.0, 1.2, 0])
            self.play(FadeIn(hand), point_at(hand, sysc.bg.get_center()), run_time=0.6)
            click(self, sysc.bg.get_center())
            # the artifact card on the run page
            art_head = VGroup(sans("Artifacts", 20, S.GREY), stored_box("system-failure", size=22)
                              ).arrange(RIGHT, buff=0.25)
            files = VGroup(mono("test-results/ … screenshot.png", 20, S.WHITE),
                           mono("test-results/ … trace.zip", 20, S.WHITE),
                           mono("compose-logs.txt", 20, S.WHITE)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            note = serif("uploaded only if the job fails · kept 7 days", 22, S.GREY)
            inner = VGroup(art_head, files, note).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            abg = RoundedRectangle(width=inner.width + 0.5, height=inner.height + 0.4, corner_radius=0.14,
                                   stroke_color=STORE_C, stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to(inner)
            art = VGroup(abg, inner).move_to([-2.6, 0.55, 0])
            ref = mono("ci.yml:219, 230-241", 20, S.GREY).next_to(art, DOWN, buff=0.1).align_to(art, LEFT)
            vo.wait_until("download the failure artifact")
            self.play(FadeIn(art, shift=DOWN * 0.2), FadeIn(ref), run_time=0.6)
            self.play(point_at(hand, art_head[1].get_center()), run_time=0.5)
            click(self, art_head[1].get_center())
            # download: a packet slides to the laptop terminal
            show = term(["$ playwright show-trace \\", "    <folder>/trace.zip"], title="your laptop",
                            size=20).move_to([3.7, 0.9, 0])
            pkt = stored_box("zip", size=20).move_to(art_head[1])
            self.play(FadeIn(show), run_time=0.4)
            self.play(pkt.animate.move_to(show.body.get_left() + RIGHT * 0.3 + DOWN * 0.9), run_time=0.8)
            self.play(FadeOut(pkt), run_time=0.2)
            vo.wait_until("It holds a screenshot")
            self.play(Indicate(files[0], color=QUERY_C), run_time=0.6)
            vo.wait_until("the containers' logs")
            self.play(Indicate(files[2], color=QUERY_C), run_time=0.6)
            vo.wait_until("and a trace")
            self.play(Indicate(files[1], color=QUERY_C), FadeOut(hand), run_time=0.6)
            # trace timeline: steps with a playhead
            line_y = -2.2
            axis = Line([-5.6, line_y, 0], [5.6, line_y, 0], color=S.GREY, stroke_width=3)
            steps = ["goto page", "click start-call", "wait tool-call", "expect source-item"]
            xs = [-4.5, -1.5, 1.5, 4.5]
            marks = VGroup(*[Dot([x, line_y, 0], radius=0.09, color=S.WHITE) for x in xs])
            labs = VGroup(*[mono(s_, 20, S.WHITE).next_to(marks[i], UP, buff=0.18) for i, s_ in enumerate(steps)])
            ttl = sans("trace timeline", 20, S.GREY).next_to(axis, DOWN, buff=0.15).align_to(axis, RIGHT)
            self.play(Create(axis), FadeIn(marks), FadeIn(labs), FadeIn(ttl), run_time=0.7)
            head = Triangle(color=QUERY_C, fill_opacity=1).scale(0.13).rotate(PI).move_to([-5.6, line_y - 0.25, 0])
            self.add(head)
            for i, x in enumerate(xs):
                self.play(head.animate.move_to([x, line_y - 0.25, 0]), run_time=0.5, rate_func=smooth)
                last = i == len(xs) - 1
                self.play(marks[i].animate.set_color(BAD_C if last else PASS_CHIP_C), run_time=0.2)
            fail_l = sans("step-by-step replay", 22, QUERY_C).next_to(labs, UP, buff=0.2)
            self.play(FadeIn(fail_l), run_time=0.3)

        # 3 ---------------------------------------------------------------- every check has a laptop twin
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(tag, sysc, art, ref, show, axis, marks, labs, ttl, head, fail_l)), run_time=0.5)
            hdr = VGroup(sans("CI check", 22, S.GREY), sans("run it on your laptop", 22, S.GREY))
            rows_ci = ["lint", "unit (<svc>)", "integration", "system"]
            rows_lap = [["just lint"],
                        ["just cov <service> <package>", "e.g. just cov retrieve careonex_retrieve"],
                        ["just test-integration"],
                        ["just demo", "then  just test-system"]]
            anchors = ["just lint", "just cov", "just test integration", "and just demo"]
            y0 = 1.9
            hdr[0].move_to([-4.3, y0 + 0.75, 0]).align_to([-2.6, 0, 0], RIGHT)
            hdr[1].move_to([-1.1, y0 + 0.75, 0]).align_to([-1.6, 0, 0], LEFT)
            title_t = serif("Every check has a laptop twin", 30, S.WHITE).move_to([0, 3.15, 0])
            self.play(FadeIn(title_t), FadeIn(hdr), run_time=0.5)
            ys = [y0, y0 - 1.1, y0 - 2.45, y0 - 3.55]
            for name, lap_l, y, anc in zip(rows_ci, rows_lap, ys, anchors):
                vo.wait_until(anc)
                c = check_chip(name, "passed", size=22).move_to([-4.3, y, 0]).align_to([-2.6, 0, 0], RIGHT)
                cmd = VGroup(mono(lap_l[0], 22, S.WHITE))
                if len(lap_l) > 1:
                    cmd.add(mono(lap_l[1], 20, S.GREY))
                cmd.arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([0, y, 0]).align_to([-1.6, 0, 0], LEFT)
                ar = Arrow(c.get_right(), [-1.75, y, 0], buff=0.15, color=S.GREY, stroke_width=3,
                           max_tip_length_to_length_ratio=0.2)
                if len(lap_l) > 1:
                    ar.put_start_and_end_on(c.get_right() + RIGHT * 0.15, [-1.75, cmd[0].get_center()[1], 0])
                    c.set_y(cmd[0].get_center()[1])
                    ar.put_start_and_end_on(c.get_right() + RIGHT * 0.15, [-1.75, cmd[0].get_center()[1], 0])
                self.play(FadeIn(c, shift=RIGHT * 0.2), run_time=0.3)
                self.play(GrowArrow(ar), FadeIn(cmd, shift=RIGHT * 0.2), run_time=0.5)
            ref2 = mono("justfile:111-118, 163-169", 20, S.GREY).to_corner(DR, buff=0.55)
            self.play(FadeIn(ref2), run_time=0.3)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
