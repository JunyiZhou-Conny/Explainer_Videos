"""S08 · What an orchestrator promises: the OrchestratorDesk.

1. The crate on the shelf, nothing running. A GREY laptop with a container; the lid closes, the container blinks out.
   The L22 cold-open question card "Who restarts it at 2 a.m.?" with a course-version tag.
2. The desk: an ORANGE "ECS" desk, card 1 "task definition" (a form), card 2 "service" (a standing order), the dashed
   cluster `default` (created 11-11 · empty · free, TEAM NOTES). A task is stamped out of card 1 into the cluster.
3. The loop observe → compare → act, three chips with arrows: run 1 (1 = 1, nothing), run 2 (RED lightning, 0 ≠ 1,
   a new task from card 1, back to 1).
4. Run 3, the rolling deploy: card 1′ arrives, a task from it starts next to the old one, a WHITE health tick, then the
   old task retires; both bill (coins) — README.md:295-300. Then the dial min 1 · max 1 with the ghost "default
   max 20" crossed out (README.md:45, express-service.json:30-33). Course version AC215 L22 · 10:49.
5. Quick check q3b → answer card.
6. Final frame of Part 1: crate on the shelf, the desk with a blank service card, the empty dashed building
   "standing order: keep 1 running"; card "Who keeps that promise, and on what machine?" · "Part 2 →".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, ERR_C, HAT_C, LAPTOP_C, MONEY_C, NARRATION, OK_C, QUESTION_C, TRACK_P1, answer_card,
                    chip, coin, course_tag, crate, evidence_tag, mark_ok, mono, quick_check, sans, serif, strike,
                    svc, tracker)

SAY = NARRATION["S08"]


def card(title: str, lines: list[str], width: float = 3.3, color: str = AWS_C, size: float = 20) -> VGroup:
    """A file card on the desk: a heading and a few serif lines. .bg, .head, .body"""
    head = sans(title.upper(), 20, color)
    body = VGroup(*[serif(t, size) if t else serif("x", size).set_opacity(0) for t in lines]
                  ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    inner = VGroup(head, body).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if inner.width > width - 0.3:
        inner.scale_to_fit_width(width - 0.3)
    bg = RoundedRectangle(width=width, height=inner.height + 0.36, corner_radius=0.1, stroke_color=color,
                          stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
    inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.15)
    g = VGroup(bg, inner)
    g.bg, g.head, g.body = bg, head, body
    return g


def desk(width: float = 2.8) -> VGroup:
    """The ORANGE ECS desk: a table top with two legs and the word ECS."""
    top = RoundedRectangle(width=width, height=0.5, corner_radius=0.08, stroke_color=AWS_C,
                           stroke_width=3).set_fill(AWS_C, 0.25)
    legs = VGroup(*[Line(top.get_bottom() + RIGHT * dx, top.get_bottom() + RIGHT * dx + DOWN * 0.45, color=AWS_C,
                         stroke_width=4) for dx in (-width / 2 + 0.25, width / 2 - 0.25)])
    lab = sans("ECS", 30, AWS_C, weight="BOLD").move_to(top)
    sub = serif("the orchestrator", 20, AWS_C).next_to(top, UP, buff=0.08)
    g = VGroup(top, legs, lab, sub)
    g.top = top
    return g


def task(label: str = "task", width: float = 2.4) -> VGroup:
    """A BLUE container box in a dashed ORANGE outline: one running copy. .box, .outline"""
    box = svc("retrieve", None, width=width, height=0.95)
    out = DashedVMobject(RoundedRectangle(width=width + 0.3, height=1.25, corner_radius=0.12), num_dashes=40)
    out.set_stroke(AWS_C, 2.5).move_to(box)
    lab = sans(label, 20, AWS_C).next_to(out, UP, buff=0.05).align_to(out, LEFT)
    g = VGroup(out, box, lab)
    g.box, g.outline, g.label = box, out, lab
    return g


def cluster(width: float, height: float, label: str = "cluster default") -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.2)
    d = DashedVMobject(r, num_dashes=90).set_stroke(S.GREY, 2)
    lab = sans(label or "x", 22, S.GREY).next_to(r, UP, buff=-0.4).align_to(r, LEFT).shift(RIGHT * 0.25)
    if not label:
        lab.set_opacity(0)
    g = VGroup(d, lab)
    g.rect, g.label = r, lab
    return g


def lightning(height: float = 1.2) -> VMobject:
    pts = [[0.15, 0.5, 0], [-0.15, 0.05, 0], [0.08, 0.05, 0], [-0.15, -0.5, 0], [0.25, -0.0, 0], [0.0, 0.0, 0],
           [0.3, 0.5, 0]]
    m = Polygon(*pts, stroke_color=ERR_C, stroke_width=2).set_fill(ERR_C, 0.9)
    return m.scale_to_fit_height(height)


def shelf_with_crate() -> VGroup:
    plank = Line([-1.5, 0, 0], [1.5, 0, 0], color=AWS_C, stroke_width=6)
    c = crate("ac215-retrieve", width=2.7, height=0.7, size=20).next_to(plank, UP, buff=0.02)
    lab = sans("ECR shelf", 20, AWS_C).next_to(plank, DOWN, buff=0.1)
    return VGroup(plank, c, lab)


class OrchestratorDesk(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P1, None, done_through=len(TRACK_P1) - 1)

        # 1 ---------------------------------------------------------------- who restarts it at 2 a.m.?
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            sh = shelf_with_crate().move_to([-4.3, 1.6, 0])
            idle = serif("nothing running yet", 24, S.GREY).next_to(sh, RIGHT, buff=0.5)
            self.play(FadeIn(sh), run_time=0.7)
            self.play(FadeIn(idle), run_time=0.5)
            vo.wait_until("A container on your laptop")
            screen = RoundedRectangle(width=4.0, height=2.3, corner_radius=0.12, stroke_color=LAPTOP_C,
                                      stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
            base = Polygon([-2.3, 0, 0], [2.3, 0, 0], [2.6, -0.25, 0], [-2.6, -0.25, 0], stroke_color=LAPTOP_C,
                           stroke_width=2.5)
            screen.next_to(base, UP, buff=0.04)
            lapg = VGroup(screen, base).move_to([-2.3, -1.6, 0])
            ctr = svc("retrieve", None, width=2.6).move_to(screen)
            lapl = sans("LAPTOP", 20, S.GREY).next_to(base, DOWN, buff=0.1)
            self.play(FadeIn(lapg), FadeIn(lapl), FadeIn(ctr, scale=0.8), run_time=0.8)
            vo.wait_until("close the lid")
            # the lid closes: the screen folds down onto the base, the container blinks out
            self.play(Flash(ctr, color=ERR_C, line_length=0.25), run_time=0.5)
            self.play(FadeOut(ctr, scale=0.3),
                      screen.animate.stretch_to_fit_height(0.08).move_to(base.get_top() + UP * 0.06), run_time=1.0)
            gone = serif("…and nobody brings it back", 24, ERR_C).next_to(lapl, RIGHT, buff=0.4)
            self.play(FadeIn(gone), run_time=0.5)
            vo.wait_until("Who restarts it")
            q = VGroup(serif("“Who restarts it at 2 a.m.?”", 34, QUESTION_C, slant=ITALIC))
            qb = RoundedRectangle(width=q.width + 0.6, height=q.height + 0.5, corner_radius=0.14,
                                  stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            qcard = VGroup(qb, q.move_to(qb)).move_to([2.9, -1.0, 0])
            ct = course_tag("AC215 L22 · 00:00").next_to(qcard, DOWN, buff=0.2)
            self.play(FadeIn(qcard, scale=0.9), FadeIn(ct), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the desk, the cards, the cluster
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(sh, idle, lapg, lapl, gone, qcard, ct)), run_time=0.6)
            dk = desk().move_to([0, 2.05, 0])
            self.play(FadeIn(dk, shift=DOWN * 0.2), run_time=0.7)
            vo.wait_until("compare what you asked for")
            asked = chip("asked for", QUESTION_C, size=20, mono_font=False, fill=0.1).move_to([-2.3, 0.4, 0])
            actual = chip("actually running", S.BLUE, size=20, mono_font=False, fill=0.1).move_to([2.3, 0.4, 0])
            vs = sans("≟", 30, S.WHITE).move_to([0, 0.4, 0])
            self.play(FadeIn(asked), FadeIn(actual), FadeIn(vs), run_time=0.6)
            vo.wait_until("and fix the difference")
            self.play(Indicate(vs, color=AWS_C, scale_factor=1.4), run_time=0.7)
            vo.wait_until("In ECS words, a task definition")
            self.play(FadeOut(VGroup(asked, actual, vs)), run_time=0.4)
            c1 = card("task definition", ["the form for one copy:", "image · port", "CPU · memory",
                                          "settings · secrets · roles"], width=3.95).move_to([-4.5, 1.75, 0])
            self.play(FadeIn(c1, shift=RIGHT * 0.3), run_time=0.7)
            vo.wait_until("image, port, CPU")
            self.play(LaggedStart(*[Indicate(r, color=AWS_C, scale_factor=1.06) for r in c1.body[1:]], lag_ratio=0.4),
                      run_time=1.6)
            cl = cluster(12.4, 2.75).move_to([0, -2.05, 0])
            vo.wait_until("A task is one running copy")
            self.play(Create(cl[0]), FadeIn(cl.label), run_time=0.8)
            t1 = task("task").move_to([-3.2, -2.2, 0])
            ghost = c1.bg.copy().set_fill(opacity=0)
            self.play(ReplacementTransform(ghost, t1.outline), run_time=0.8)
            self.play(FadeIn(t1.box), FadeIn(t1.label), run_time=0.4)
            vo.wait_until("A service is the standing order")
            c2 = card("service", ["the standing order:", "keep 1 copy of card 1", "running, behind this address",
                                  "new versions, no gap"], width=3.95).move_to([4.5, 1.75, 0])
            self.play(FadeIn(c2, shift=LEFT * 0.3), run_time=0.7)
            link = DashedLine(c2.bg.get_bottom(), t1.outline.get_top() + RIGHT * 0.6, dash_length=0.1, color=AWS_C,
                              stroke_width=2, stroke_opacity=0.6)
            self.play(Create(link), run_time=0.6)
            vo.wait_until("And a cluster")
            self.play(Indicate(cl.label, color=S.WHITE, scale_factor=1.15), cl[0].animate.set_stroke(S.WHITE),
                      run_time=0.8)
            vo.wait_until("Ours is called default")
            vo.wait_until("free")
            born = chip("created 11-11 · empty · free", S.GREY, size=20, mono_font=False, fill=0.05)
            born.next_to(cl.label, RIGHT, buff=0.3)
            nt = evidence_tag("notes", "iam/as-built/README.md:44")
            nt.move_to([6.3 - nt.width / 2, -3.05, 0])
            self.play(FadeIn(born), FadeIn(nt), cl[0].animate.set_stroke(S.GREY), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the loop: observe → compare → act
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(link), FadeOut(nt), run_time=0.4)
            names = ["observe", "compare", "act"]
            loop = VGroup(*[chip(n, AWS_C, size=24, mono_font=False, fill=0.12) for n in names]).arrange(RIGHT, buff=1.4)
            loop.move_to([0, 0.35, 0])
            arrs = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.1, color=AWS_C, stroke_width=3)
                            for a, b in zip(loop, loop[1:])])
            back = CurvedArrow(loop[2].get_top() + UP * 0.05, loop[0].get_top() + UP * 0.05, angle=PI / 5,
                               color=AWS_C, stroke_width=3)
            self.play(LaggedStart(*[FadeIn(c) for c in loop], lag_ratio=0.3), run_time=0.9)
            self.play(*[GrowArrow(a) for a in arrs], Create(back), run_time=0.7)

            def readout(i: int, text: str, color: str = S.WHITE) -> Text:
                return serif(text, 22, color).next_to(loop[i], DOWN, buff=0.12)

            vo.wait_until("Observe: one task running")
            r0 = readout(0, "running: 1")
            self.play(Indicate(loop[0], color=S.WHITE), FadeIn(r0), Indicate(t1, color=S.BLUE, scale_factor=1.05),
                      run_time=0.8)
            vo.wait_until("Compare: one was asked for")
            r1 = readout(1, "1 = 1", OK_C)
            self.play(Indicate(loop[1], color=S.WHITE), FadeIn(r1), Indicate(c2.body[1], color=AWS_C), run_time=0.8)
            vo.wait_until("Act: nothing")
            r2 = readout(2, "nothing to do", S.GREY)
            self.play(Indicate(loop[2], color=S.WHITE), FadeIn(r2), run_time=0.7)
            vo.wait_until("Now the task crashes")
            self.play(FadeOut(VGroup(r0, r1, r2)), run_time=0.3)
            bolt = lightning(1.3).move_to(t1.get_top() + UP * 0.4 + RIGHT * 0.3)
            self.play(FadeIn(bolt, shift=DOWN * 0.4), run_time=0.3)
            self.play(t1.box.frame.animate.set_stroke(ERR_C), Flash(t1, color=ERR_C), run_time=0.5)
            self.play(FadeOut(t1, scale=0.6), FadeOut(bolt), run_time=0.6)
            vo.wait_until("Observe: zero")
            r0 = readout(0, "running: 0", ERR_C)
            self.play(Indicate(loop[0], color=S.WHITE), FadeIn(r0), run_time=0.7)
            vo.wait_until("Zero is not one")
            r1 = readout(1, "0 ≠ 1", ERR_C)
            self.play(Indicate(loop[1], color=ERR_C), FadeIn(r1), run_time=0.7)
            vo.wait_until("Act: start a new task")
            r2 = readout(2, "start one from card 1", OK_C)
            self.play(Indicate(loop[2], color=S.WHITE), FadeIn(r2), run_time=0.6)
            t1 = task("task").move_to([-3.2, -2.2, 0])
            ghost = c1.bg.copy().set_fill(opacity=0)
            self.play(ReplacementTransform(ghost, t1.outline), run_time=0.9)
            self.play(FadeIn(t1.box), FadeIn(t1.label), run_time=0.4)
            vo.wait_until("Back to one")
            self.play(FadeOut(r0), run_time=0.2)
            r0 = readout(0, "running: 1", OK_C)
            ok = mark_ok(0.35).next_to(t1, RIGHT, buff=0.2)
            self.play(FadeIn(r0), Create(ok), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(loop, arrs, back, r0, r1, r2, ok)), run_time=0.4)

        # 4 ---------------------------------------------------------------- run 3: the rolling deploy; min 1 · max 1
        with self.voiceover(SAY[3]) as vo:
            c1b = card("task definition 1′", ["the same form,", "a new image tag", "", ""], width=3.95)
            c1b.move_to(c1).shift(UP * 0.12 + RIGHT * 0.15)
            c1b.bg.set_stroke(S.WHITE)
            self.play(FadeIn(c1b, shift=DOWN * 0.4), c1[1].animate.set_opacity(0), run_time=0.7)
            vo.wait_until("The service starts a task")
            t2 = task("task from 1′").move_to([0.4, -2.2, 0])
            ghost = c1b.bg.copy().set_fill(opacity=0)
            self.play(ReplacementTransform(ghost, t2.outline), run_time=0.9)
            self.play(FadeIn(t2.box), FadeIn(t2.label), run_time=0.4)
            coins = VGroup(coin().next_to(t1.outline, RIGHT, buff=0.12).shift(UP * 0.2),
                           coin().next_to(t2.outline, RIGHT, buff=0.12).shift(UP * 0.2))
            self.play(FadeIn(coins, shift=UP * 0.2), run_time=0.5)
            vo.wait_until("waits until its health check passes")
            probe = Dot(radius=0.08, color=S.WHITE).move_to(c2.bg.get_bottom())
            self.play(probe.animate.move_to(t2.box.get_top()), run_time=0.8)
            tick = mark_ok(0.4, HAT_C).next_to(t2.outline, DOWN, buff=-0.05).shift(RIGHT * 0.9)
            tick.move_to(t2.outline.get_corner(DR) + LEFT * 0.25 + UP * 0.2)
            self.play(FadeOut(probe), Create(tick), run_time=0.6)
            vo.wait_until("and only then retires the old task")
            self.play(FadeOut(t1), FadeOut(coins[0]), FadeOut(ok), run_time=1.0)
            both = VGroup(serif("during the resize both tasks ran 23:24:42 → 23:32:05 UTC;", 22, S.WHITE),
                          serif("the extra task bills too", 22, MONEY_C)).arrange(DOWN, buff=0.08)
            both.move_to([0, 0.35, 0])
            src = evidence_tag("notes", "README.md:295-300").next_to(both, DOWN, buff=0.12)
            self.play(FadeIn(both), FadeIn(src), run_time=0.6)
            vo.wait_until("Our standing order said")
            self.play(FadeOut(both), FadeOut(src), run_time=0.4)
            dial = VGroup(mono("scalingTarget", 22, S.WHITE), chip("min 1 · max 1", AWS_C, size=22, fill=0.2)
                          ).arrange(RIGHT, buff=0.2)
            dial.move_to([-1.9, 0.35, 0])
            self.play(TransformFromCopy(c2.body[1], dial), run_time=0.9)
            vo.wait_until("Minimum one, maximum one")
            self.play(Indicate(dial[1], color=AWS_C, scale_factor=1.12), run_time=0.7)
            vo.wait_until("The default maximum is twenty")
            g20 = chip("default max 20", S.GREY, size=22, fill=0.03).next_to(dial, RIGHT, buff=0.5)
            self.play(FadeIn(g20), run_time=0.5)
            self.play(Create(strike(g20, ERR_C)), run_time=0.4)
            vo.wait_until("and every task bills")
            bills = serif("each task bills", 22, MONEY_C).next_to(g20, RIGHT, buff=0.3)
            ct = course_tag("AC215 L22 · 10:49").move_to([-3.4, -3.05, 0])
            self.play(FadeIn(bills), FadeIn(ct), Wiggle(coins[1]), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- quick check q3b
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not trk], run_time=0.6)
            qc = quick_check("Scaling is pinned at max 1, yet during every deploy\ntwo tasks run for several minutes. How?",
                             width=10.0).move_to([0, 2.2, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            dial = chip("max 1", AWS_C, size=24, fill=0.2).move_to([0, 0.6, 0])
            ta = task("old task").move_to([-2.2, -1.3, 0])
            tb = task("new task").move_to([2.2, -1.3, 0])
            ca = coin().next_to(ta.outline, DOWN, buff=0.15)
            cb = coin().next_to(tb.outline, DOWN, buff=0.15)
            self.play(FadeIn(dial), FadeIn(ta), FadeIn(tb), FadeIn(ca), FadeIn(cb), run_time=0.8)
            vo.wait_until("The deploy's extra task")
            ans = answer_card("The deploy's temporary extra task isn't the scaling target.\nIt bills too.",
                              width=10.0).move_to(qc)
            self.play(FadeOut(qc), FadeIn(ans), run_time=0.5)
            tmp = chip("temporary · outside the count", MONEY_C, size=20, mono_font=False, fill=0.08)
            tmp.next_to(tb.outline, RIGHT, buff=0.2)
            if tmp.get_right()[0] > 6.5:
                tmp.next_to(cb, DOWN, buff=0.15)
            self.play(Indicate(tb, color=MONEY_C, scale_factor=1.06), FadeIn(tmp), run_time=0.8)
            vo.wait_until("and it bills too")
            self.play(Wiggle(ca), Wiggle(cb), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- end of part one
        with self.voiceover(SAY[5]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not trk], run_time=0.6)
            sh = shelf_with_crate().move_to([-4.5, 0.6, 0])
            dk = desk(2.4).move_to([0, 1.0, 0])
            blank = card("service", ["", "", ""], width=2.4).next_to(dk, DOWN, buff=0.35)
            bl = cluster(3.8, 2.6, "").move_to([4.4, 0.4, 0])
            bll = VGroup(serif("standing order:", 22, S.GREY), serif("keep 1 running", 22, S.GREY)
                         ).arrange(DOWN, buff=0.06).move_to(bl[0])
            self.play(FadeIn(sh), FadeIn(dk), FadeIn(blank), Create(bl[0]), FadeIn(bll), run_time=1.0)
            vo.wait_until("a standing order not yet filed")
            self.play(Indicate(blank, color=AWS_C, scale_factor=1.06), run_time=0.8)
            vo.wait_until("Who keeps that promise")
            q = serif("Who keeps that promise, and on what machine?", 32, QUESTION_C)
            qb = RoundedRectangle(width=q.width + 0.6, height=q.height + 0.5, corner_radius=0.14,
                                  stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            qcard = VGroup(qb, q.move_to(qb)).move_to([0, -2.2, 0])
            nxt = sans("Part 2 →", 26, S.PINK).next_to(qcard, RIGHT, buff=0.3)
            if nxt.get_right()[0] > 6.5:
                nxt.next_to(qcard, DOWN, buff=0.15).align_to(qcard, RIGHT)
            self.play(FadeIn(qcard, scale=0.95), run_time=0.7)
            self.play(FadeIn(nxt, shift=RIGHT * 0.2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
