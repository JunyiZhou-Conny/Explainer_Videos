"""S03 · One lookup, two lines (TwoLines; the left third of EMFFunnel).

1. Tracker "lookup". The retrieve container (dashed ORANGE Fargate outline) with a timeline bar that grows: search
   442 ms (PINK edge, SearchLatency), rerank 419 ms (lighter BLUE, RerankLatency); a dotted curated side-lane outside
   the brackets; a WHITE bracket "≥ 861 ms + the curated join"; an ORANGE load-balancer bracket around everything
   (TargetResponseTime). Chips: a real lookup 11-12 17:12 UTC (TEAM NOTES); E9's ≈ 1,060 ms was medians.
2. Tracker "two lines". retriever.py:633-639 (condensed): log.info lit GREY ("for people"), telemetry.emit lit WHITE
   ("for machines"); "the last thing a lookup does".
3. Door 2 (stderr) lets out the GREY-edged human strip (q='…' YELLOW, PURPLE "reconstructed"); "retrieve 442ms" boxed:
   the search, not the whole wait. Door 1 (stdout) lets out the WHITE EMF strip (_aws ORANGE, contents in S04) and
   the thin access line. logging → standard error · print → standard output (MEASURED).
4. Tracker "log group". No network call from our code (✗). The GREY log driver in E9's WHITE execution-role hat
   gathers all three strips and carries them into the ORANGE CloudWatch Logs cylinder (30 days). Counter: 14,566 lines
   · 8 lookups (TEAM NOTES), PURPLE "most of the rest: health checks and access lines".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ACCESS_LINE, AWS_BOX_C, CONT_C, GUESS_C, HOP_C, LIB_C, LOG_24H, LOG_GROUP, NARRATION,
                    QUESTION_C, RERANK_MS, SEARCH_MS, TOTAL_MIN_MS, chip, dashed_outline, door, evidence_tag,
                    inferred, log_cylinder, log_strip, mono, no_mark, p1_tracker, person, sans, see_chips, serif,
                    text_panel)

SAY = NARRATION["S03"]
HUMAN_ROWS = ["INFO careonex_retrieve.retriever: retrieve 442ms",
              "(planning 0ms) mode=baseline status=not_requested",
              "searches=1 k=3 filter=True hits=3 superseded=0",
              "rerank=cross_encoder:used 419ms",
              "q='What is the income limit for MLTSS in New Jersey?'"]


# ------------------------------------------------------------------ local helpers
def trk(active: str) -> VGroup:
    t = p1_tracker(active, size=20)
    t.shift(DOWN * (t.get_top()[1] - 3.55))
    return t


def indent_fix(panel: VGroup, lines: list[str], size: float) -> VGroup:
    """text_panel's no-break-space indentation renders at zero width: shift each row by its indent."""
    cw = mono("x" * 20, size).width / 20
    for row, ln in zip(panel.rows, lines):
        n = len(ln) - len(ln.lstrip(" "))
        if n:
            row.shift(RIGHT * n * cw)
    need = max(r.get_right()[0] for r in panel.rows) + 0.25 - panel.bg.get_left()[0]
    if need > panel.bg.width:
        left = panel.bg.get_left()
        panel.bg.stretch_to_fit_width(need)
        panel.bg.move_to(left + RIGHT * need / 2)
    return panel


def task_box(center, width: float, height: float) -> VGroup:
    """Our BLUE container with its tag and name at the top-left, in the dashed ORANGE Fargate outline."""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=CONT_C,
                             stroke_width=2.5).set_fill(CONT_C, 0.08).move_to(center)
    head = VGroup(sans("CONTAINER", 20, CONT_C), mono("retrieve", 26, S.WHITE)).arrange(DOWN, buff=0.06,
                                                                                         aligned_edge=LEFT)
    head.next_to(frame.get_corner(UL), DR, buff=0.15)
    out = dashed_outline(frame, AWS_BOX_C, buff=0.2, num_dashes=70)
    lab = sans("FARGATE TASK", 20, AWS_BOX_C).next_to(out, UP, buff=0.06).align_to(out, LEFT)
    g = VGroup(out, frame, head, lab)
    g.frame, g.head, g.out, g.lab = frame, head, out, lab
    return g


def bracket(x0: float, x1: float, y: float, color=S.WHITE, down: bool = False, stroke: float = 3) -> VGroup:
    d = -0.15 if not down else 0.15
    return VGroup(Line([x0, y + d, 0], [x0, y, 0], color=color, stroke_width=stroke),
                  Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=stroke),
                  Line([x1, y, 0], [x1, y + d, 0], color=color, stroke_width=stroke))


def driver_figure() -> VGroup:
    """The GREY log driver wearing E9's WHITE execution-role hat."""
    p = person(None, 0.75, color=S.GREY)
    brim = Line(LEFT * 0.25, RIGHT * 0.25, color=S.WHITE, stroke_width=4)
    crown = Rectangle(width=0.28, height=0.16, stroke_color=S.WHITE, stroke_width=2.5).set_fill(S.WHITE, 0.8)
    crown.next_to(brim, UP, buff=0)
    hat = VGroup(brim, crown).next_to(p.head, UP, buff=-0.03)
    g = VGroup(p, hat)
    g.hat, g.body = hat, p
    return g


class TwoLines(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- one lookup, timed
        with self.voiceover(SAY[0]) as vo:
            tr = trk("lookup")
            tb = task_box([-0.3, 0.55, 0], 10.8, 2.8)
            self.play(FadeIn(tr), FadeIn(tb), run_time=0.8)
            x0, x1 = -4.9, 3.7
            xs = x0 + (x1 - x0) * SEARCH_MS / TOTAL_MIN_MS
            by, bh = 0.75, 0.46
            seg_s = Rectangle(width=xs - x0, height=bh, stroke_color=HOP_C, stroke_width=3).set_fill(HOP_C, 0.18)
            seg_s.move_to([(x0 + xs) / 2, by, 0])
            seg_r = Rectangle(width=x1 - xs, height=bh, stroke_color=LIB_C, stroke_width=3).set_fill(LIB_C, 0.25)
            seg_r.move_to([(xs + x1) / 2, by, 0])
            lab_s = mono(f"search {SEARCH_MS} ms", 22, S.WHITE).move_to(seg_s)
            lab_r = mono(f"rerank {RERANK_MS} ms", 22, S.WHITE).move_to(seg_r)
            met_s = mono("SearchLatency", 20, CONT_C).next_to(seg_s, DOWN, buff=0.1)
            met_r = mono("RerankLatency", 20, CONT_C).next_to(seg_r, DOWN, buff=0.1)
            src = VGroup(serif("timings: a real lookup, 11-12 17:12 UTC · question: our usual one", 22, S.GREY),
                         evidence_tag("notes")).arrange(RIGHT, buff=0.2).move_to([0, -2.45, 0])
            vo.wait_until("The timings come from")
            self.play(FadeIn(src, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("The search took")
            head = Line([x0, by - bh / 2 - 0.1, 0], [x0, by + bh / 2 + 0.1, 0], color=S.WHITE, stroke_width=3)
            self.add(head)
            self.play(GrowFromEdge(seg_s, LEFT), head.animate.set_x(xs), run_time=1.6, rate_func=linear)
            self.play(FadeIn(lab_s), FadeIn(met_s), run_time=0.4)
            vo.wait_until("and the rerank another")
            self.play(GrowFromEdge(seg_r, LEFT), head.animate.set_x(x1), run_time=1.5, rate_func=linear)
            self.play(FadeIn(lab_r), FadeIn(met_r), FadeOut(head), run_time=0.4)
            vo.wait_until("So the caller waited")
            br = bracket(x0, x1, by + bh / 2 + 0.15, S.WHITE)
            brl = mono(f"≥ {TOTAL_MIN_MS} ms + the curated join", 22, S.WHITE).next_to(br, UP, buff=0.08)
            brl.set_x(0.8)
            self.play(Create(br), FadeIn(brl), run_time=0.7)
            vo.wait_until("plus a curated search")
            lane_y = -0.35
            lane = DashedLine([x0, lane_y, 0], [x0 + 2.6, lane_y, 0], color=S.GREY, stroke_width=4, dash_length=0.1)
            lane_l = serif("curated search (in parallel)", 22, S.GREY)
            lane_l.next_to(lane, RIGHT, buff=0.2)
            self.play(Create(lane), FadeIn(lane_l), run_time=1.0)
            vo.wait_until("Only the load balancer")
            alb = bracket(tb.out.get_left()[0], tb.out.get_right()[0], tb.out.get_bottom()[1] - 0.15, AWS_BOX_C,
                          down=True, stroke=4)
            alb_l = VGroup(sans("load balancer", 22, AWS_BOX_C), mono("TargetResponseTime", 22, AWS_BOX_C),
                           serif("sees all of it", 22, AWS_BOX_C)).arrange(RIGHT, buff=0.18)
            alb_l.next_to(alb, DOWN, buff=0.1)
            self.play(Create(alb), FadeIn(alb_l), run_time=0.8)
            e9 = serif("E9's ≈ 1,060 ms = 4 vCPU medians from the client; this is one real lookup", 20, S.GREY)
            e9.move_to([0, -3.05, 0])
            self.play(FadeIn(e9), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the last two lines
        with self.voiceover(SAY[1]) as vo:
            small = task_box([-5.1, 0.3, 0], 2.3, 2.2)
            self.play(FadeOut(VGroup(seg_s, seg_r, lab_s, lab_r, met_s, met_r, br, brl, lane, lane_l, alb, alb_l,
                                     src, e9)), run_time=0.5)
            tr2 = trk("two lines")
            self.play(Transform(tb.frame, small.frame), Transform(tb.out, small.out), Transform(tb.head, small.head),
                      Transform(tb.lab, small.lab), Transform(tr, tr2), run_time=0.9)
            lines = ['log.info("retrieve %dms ... q=%r",',
                     '         latency_ms, ...,',
                     '         query[:80])',
                     'telemetry.emit(result)',
                     'return result']
            code = indent_fix(text_panel(lines, size=24, t2c={"query[:80]": QUESTION_C}), lines, 24)
            code.move_to([0.6, 0.45, 0])
            ctag = VGroup(mono("retriever.py:633-639", 20, S.GREY), evidence_tag("code"),
                          serif("condensed", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            ctag.next_to(code, UP, buff=0.12).align_to(code, LEFT)
            cap = serif("the last thing a lookup does", 26, S.WHITE).next_to(code, DOWN, buff=0.35)
            arr = Arrow(small.frame.get_right(), code.get_left(), buff=0.15, color=S.GREY, stroke_width=3)
            vo.wait_until("When the lookup is done")
            self.play(FadeIn(code, shift=LEFT * 0.2), FadeIn(ctag), GrowArrow(arr), run_time=0.8)
            self.play(FadeIn(cap), run_time=0.4)
            vo.wait_until("The first writes a line for people")
            h1 = SurroundingRectangle(VGroup(*code.rows[:3]), color=S.GREY, buff=0.08, corner_radius=0.05)
            l1 = sans("for people", 24, S.GREY).next_to(h1, RIGHT, buff=0.25)
            self.play(Create(h1), FadeIn(l1), run_time=0.6)
            vo.wait_until("The second writes a line for machines")
            h2 = SurroundingRectangle(code.rows[3], color=S.WHITE, buff=0.08, corner_radius=0.05)
            l2 = sans("for machines", 24, S.WHITE).next_to(h2, RIGHT, buff=0.25)
            self.play(Create(h2), FadeIn(l2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- two doors, three strips
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(code, ctag, cap, arr, h1, l1, h2, l2)), run_time=0.5)
            fr = tb.frame
            d2 = door(2, "stderr", size=20)
            d2.shift(fr.get_right() + DOWN * 0.05 - d2.frame.get_center())
            d1 = door(1, "stdout", size=20)
            d1.shift(fr.get_right() + DOWN * 0.7 - d1.frame.get_center())
            self.play(FadeIn(d2), FadeIn(d1), run_time=0.5)
            human = log_strip(HUMAN_ROWS, "stderr", size=20, t2c={HUMAN_ROWS[4]: QUESTION_C})
            human.move_to([0, 1.6, 0]).align_to([6.5, 0, 0], RIGHT)
            human.save_state()
            human.scale(0.05).move_to(d2.frame.get_center())
            vo.wait_until("The human line says")
            self.play(Restore(human), run_time=1.0)
            rec = VGroup(inferred(None, 20), serif("reconstructed from the format string", 20, GUESS_C)
                         ).arrange(RIGHT, buff=0.15).move_to([2.4, -3.25, 0])
            self.play(FadeIn(rec), run_time=0.4)
            rows = human.panel.rows
            vo.wait_until("how long the search took")
            self.play(Indicate(rows[0][-13:], color=HOP_C), run_time=0.7)
            vo.wait_until("how many hits came back")
            self.play(Indicate(rows[2][-18:-12], color=S.WHITE), run_time=0.7)
            vo.wait_until("whether the rerank was used")
            self.play(Indicate(rows[3], color=LIB_C), run_time=0.7)
            vo.wait_until("the first eighty characters")
            self.play(Circumscribe(rows[4], color=QUESTION_C), run_time=1.0)
            vo.wait_until("Its four forty-two")
            box442 = SurroundingRectangle(rows[0][-13:], color=HOP_C, buff=0.05, corner_radius=0.04)
            n442 = serif("retrieve 442ms: the search, not the whole wait", 22, HOP_C)
            n442.next_to(human, DOWN, buff=0.15).align_to(human, LEFT)
            self.play(Create(box442), FadeIn(n442, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("The two lines leave")
            self.play(FadeOut(n442), run_time=0.3)
            emf = log_strip(['{"_aws": { … },', ' … 4 numbers, 3 notes … }'], "stdout", size=20, emf=True)
            emf.next_to(human, DOWN, buff=0.3).align_to(human, LEFT)
            emf.save_state()
            emf.scale(0.05).move_to(d1.frame.get_center())
            self.play(Restore(emf), Indicate(d1, color=S.WHITE), Indicate(d2, color=S.GREY), run_time=1.0)
            later = serif("its contents: next scene", 20, S.GREY).next_to(emf, RIGHT, buff=0.25)
            self.play(FadeIn(later), run_time=0.3)
            notes = VGroup(serif("logging →\nstandard error", 22, S.GREY),
                           serif("print →\nstandard output", 22, S.WHITE),
                           evidence_tag("measured")).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            notes.next_to(tb.out, DOWN, buff=0.3).align_to(tb.out, LEFT)
            vo.wait_until("Python's logging writes")
            self.play(FadeIn(notes[0], shift=UP * 0.1), Indicate(d2, color=S.GREY), run_time=0.6)
            vo.wait_until("A plain print writes")
            self.play(FadeIn(notes[1], shift=UP * 0.1), Indicate(d1, color=S.WHITE), run_time=0.6)
            self.play(FadeIn(notes[2]), run_time=0.3)
            vo.wait_until("And the web server adds")
            acc = log_strip(ACCESS_LINE, "stdout", size=20)
            acc.next_to(emf, DOWN, buff=0.3).align_to(emf, LEFT)
            acc.save_state()
            acc.scale(0.05).move_to(d1.frame.get_center())
            self.play(Restore(acc), run_time=0.8)
            accl = serif("access line · uvicorn", 20, S.GREY).next_to(acc, RIGHT, buff=0.25)
            self.play(FadeIn(accl), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the log driver ships every line
        with self.voiceover(SAY[3]) as vo:
            tr3 = trk("log group")
            strips = VGroup(human, emf, acc)
            self.play(FadeOut(VGroup(rec, notes, later, accl, box442)), Transform(tr, tr3), run_time=0.5)
            pile_at = np.array([-2.7, -1.6, 0])
            papers = VGroup()
            for s_, edge_c in zip(strips, (S.GREY, S.WHITE, S.WHITE)):
                pg = Rectangle(width=1.1, height=0.32, stroke_color=S.GREY_DARK, stroke_width=2).set_fill(
                    S.GREY_DARKER, 1)
                ln = Line(pg.get_left() + RIGHT * 0.25, pg.get_right() + LEFT * 0.12, color=S.GREY, stroke_width=2)
                ed = Line(pg.get_corner(UL), pg.get_corner(DL), color=edge_c, stroke_width=6)
                papers.add(VGroup(pg, ln, ed))
            papers.arrange(DOWN, buff=0.08).move_to(pile_at)
            self.play(*[ReplacementTransform(a, b) for a, b in zip(strips, papers)], run_time=0.9)
            strips = papers
            vo.wait_until("But our code makes no network call")
            net = VGroup(chip("network call from our code", S.GREY, size=22, mono_font=False))
            net.move_to([0.6, 1.9, 0])
            x = no_mark(0.4).next_to(net, LEFT, buff=0.15)
            self.play(FadeIn(net), run_time=0.4)
            self.play(Create(x), run_time=0.4)
            cyl = log_cylinder("CloudWatch Logs", "30 days", width=2.9, height=1.6, size=24).move_to([4.9, 0.6, 0])
            vo.wait_until("So who carries")
            self.play(FadeIn(cyl), run_time=0.6)
            vo.wait_until("E C S does")
            drv = driver_figure().move_to([-3.6, -1.4, 0])
            dl = sans("log driver · ECS", 22, S.GREY).next_to(drv, LEFT, buff=0.15)
            self.play(FadeIn(drv, shift=UP * 0.2), FadeIn(dl), run_time=0.6)
            vo.wait_until("Its log driver collects both doors")
            self.play(Indicate(d1, color=S.WHITE), Indicate(d2, color=S.GREY), run_time=0.6)
            self.play(strips.animate.next_to(drv, RIGHT, buff=0.05).align_to(drv, UP), run_time=0.6)
            vo.wait_until("and ships every line")
            carry = VGroup(drv, dl, strips)
            path = VMobject().set_points_smoothly([carry.get_center(), np.array([0.6, -1.6, 0]),
                                                   np.array([2.4, -1.2, 0])])
            self.play(MoveAlongPath(carry, path), run_time=1.6)
            vo.wait_until("wearing the execution role")
            role = VGroup(chip("execution role", S.WHITE, size=22, mono_font=False), see_chips("E9")
                          ).arrange(RIGHT, buff=0.2).next_to(dl, UP, buff=0.25).align_to(dl, RIGHT)
            self.play(Indicate(drv.hat, color=S.WHITE, scale_factor=1.5), FadeIn(role), run_time=0.8)
            vo.wait_until("They all land")
            self.play(FadeOut(role), run_time=0.2)
            for s in strips:
                self.play(s.animate.scale(0.4).move_to(cyl.top.get_center()), run_time=0.35)
                self.play(FadeOut(s, shift=DOWN * 0.4), Indicate(cyl.body, color=AWS_BOX_C, scale_factor=1.05),
                          run_time=0.35)
            lg = mono(LOG_GROUP, 20, AWS_BOX_C).next_to(cyl, DOWN, buff=0.2).align_to([6.5, 0, 0], RIGHT)
            onegroup = VGroup(inferred(None, 20), serif("both doors → one log group; stream detail: A15", 20,
                                                        GUESS_C)).arrange(RIGHT, buff=0.15).move_to([0, -3.25, 0])
            ships = serif("our code only prints; the platform ships every line", 26, S.WHITE).move_to([0, -2.55, 0])
            self.play(FadeIn(lg), FadeOut(VGroup(drv, dl)), FadeIn(ships), FadeIn(onegroup), run_time=0.7)
            vo.wait_until("And the diary is mostly noise")
            cnt = ValueTracker(0)
            num = always_redraw(lambda: mono(f"{int(cnt.get_value()):,} lines", 30, S.WHITE)
                                .move_to([-1.2, 1.0, 0]).align_to([-6.0, 0, 0], LEFT))
            head = VGroup(serif("24 h on 11-12:", 26, S.GREY), evidence_tag("notes")).arrange(RIGHT, buff=0.2)
            head.next_to([-6.0, 1.0, 0], UP, buff=0.4).align_to([-6.0, 0, 0], LEFT)
            self.play(FadeOut(VGroup(net, x, tb, d1, d2)), FadeIn(head), run_time=0.4)
            self.add(num)
            self.play(cnt.animate.set_value(LOG_24H["lines"]), run_time=2.0, rate_func=rush_from)
            self.remove(num)
            num = mono(f"{LOG_24H['lines']:,} lines", 30, S.WHITE).move_to([-1.2, 1.0, 0]).align_to([-6.0, 0, 0],
                                                                                                    LEFT)
            self.add(num)
            look = mono(f"· {LOG_24H['lookups']} lookups", 30, QUESTION_C).next_to(num, RIGHT, buff=0.25)
            rest = VGroup(inferred(None, 20), serif("most of the rest: health checks and access lines", 20,
                                                    GUESS_C)).arrange(RIGHT, buff=0.15)
            rest.next_to(num, DOWN, buff=0.3).align_to(num, LEFT)
            self.play(FadeIn(look, scale=1.3), run_time=0.5)
            self.play(FadeIn(rest), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
