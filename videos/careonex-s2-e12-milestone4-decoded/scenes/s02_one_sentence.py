"""S02 · Milestone 4 in one sentence.

1. LayerCake on a CalendarRibbon: account (09-29), M2, M3 (compute half dashed, deleted 11-26), then M4 slides in
   from 11-19: "start it · use it · trust it · explain it".
2. The sentence, four phrases; four icons drop onto the M4 layer.
3. "no new AI · no new cloud" (team-tasks/README.md:6-9), six things a stranger needs; M5 ghost layer.
4-7. ComposeCurtain: before 3fa3d40 nine services (MEASURED), five touch S3, two start billed AWS work; after,
   two run, six behind profiles: [pipeline], voice renamed voice-smoke behind profiles: [smoke] (MEASURED).
   just ui already started two (804cb13, READ IN CODE).
8. Ponder P1. 9. Four ticks: what M4 changed about the containers.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import ponder_drain, ponder_show  # noqa: E402
from common import (AWS_C, CODE_C, M5_C, MONEY_C, NARRATION, OK_C, OLD_SERVICES, PIPELINE_PROFILE, ROUTE_C,
                    BILLED_ON_START, S3_ON_START, STALE_C, chip, clear, doc_glyph, mark_ok, mono, sans, serif,
                    source_tag, stamp)

SAY = NARRATION["S02"]

DATES = [("09-29", 0), ("10-20", 21), ("11-12", 44), ("11-19", 51), ("12-01", 63)]


def date_x(day: float) -> float:
    return -5.0 + 10.0 * day / 63


# ------------------------------------------------------------------ icons
def icon_terminal() -> VGroup:
    r = RoundedRectangle(width=0.7, height=0.5, corner_radius=0.06, stroke_color=CODE_C, stroke_width=2.5)
    t = mono(">_", 20, CODE_C).move_to(r)
    return VGroup(r, t)


def icon_page() -> VGroup:
    r = RoundedRectangle(width=0.7, height=0.55, corner_radius=0.06, stroke_color=S.WHITE, stroke_width=2.5)
    bar = Rectangle(width=0.6, height=0.08, stroke_width=0).set_fill(ROUTE_C, 1).align_to(r, UP).shift(DOWN * 0.07)
    b = RoundedRectangle(width=0.3, height=0.1, corner_radius=0.03, stroke_width=0).set_fill(ROUTE_C, 1)
    b.align_to(r, RIGHT).shift(LEFT * 0.08 + DOWN * 0.02)
    return VGroup(r, bar, b)


def icon_robot() -> VGroup:
    head = RoundedRectangle(width=0.6, height=0.46, corner_radius=0.08, stroke_color=OK_C, stroke_width=2.5)
    eyes = VGroup(Dot(radius=0.05, color=OK_C), Dot(radius=0.05, color=OK_C)).arrange(RIGHT, buff=0.18).move_to(head)
    ant = Line(head.get_top(), head.get_top() + UP * 0.12, stroke_color=OK_C, stroke_width=2.5)
    tip = Dot(ant.get_end(), radius=0.04, color=OK_C)
    return VGroup(head, eyes, ant, tip)


def icon_doc() -> VGroup:
    return doc_glyph(color=S.YELLOW, width=0.45, height=0.58)


def coin() -> VGroup:
    c = Circle(radius=0.17, stroke_color=MONEY_C, stroke_width=2).set_fill(MONEY_C, 0.9)
    return VGroup(c, mono("$", 20, S.BG).move_to(c))


def mini_cloud(color: str = S.GREY) -> VGroup:
    parts = VGroup(Circle(radius=0.1).shift(LEFT * 0.12), Circle(radius=0.14).shift(UP * 0.05),
                   Circle(radius=0.1).shift(RIGHT * 0.13))
    for p in parts:
        p.set_stroke(width=0).set_fill(color, 1)
    return parts


def svc_box(name: str, width: float = 1.75, height: float = 0.6) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=CODE_C,
                         stroke_width=2.5).set_fill(CODE_C, 0.15)
    t = mono(name, 22).move_to(r)
    g = VGroup(r, t)
    g.frame, g.name = r, t
    return g


def grid_positions(center) -> list:
    xs, ys = [-1.95, 0.0, 1.95], [0.75, 0.0, -0.75]
    return [np.array(center) + np.array([xs[i % 3], ys[i // 3], 0]) for i in range(9)]


def screen(center) -> RoundedRectangle:
    return RoundedRectangle(width=6.1, height=2.75, corner_radius=0.14, stroke_color=S.GREY,
                            stroke_width=2.5).move_to(center)


class OneSentence(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the cake on the calendar
        with self.voiceover(SAY[0]) as vo:
            ribbon = Line([-5.6, -3.0, 0], [5.6, -3.0, 0], stroke_color=S.GREY, stroke_width=2)
            ticks, tick_labs = VGroup(), VGroup()
            for lab, d in DATES:
                x = date_x(d)
                ticks.add(Line([x, -3.1, 0], [x, -2.9, 0], stroke_color=S.GREY, stroke_width=2))
                tick_labs.add(mono(lab, 20, S.GREY).move_to([x, -3.38, 0]))
            self.play(Create(ribbon), FadeIn(ticks), FadeIn(tick_labs), run_time=0.8)

            W, H, CX = 7.0, 0.6, -1.0

            def layer(lab, col, y, dashed_right=False):
                if dashed_right:
                    left = Rectangle(width=W / 2, height=H, stroke_color=col, stroke_width=2).set_fill(col, 0.18)
                    right = DashedVMobject(Rectangle(width=W / 2, height=H, stroke_color=col, stroke_width=2),
                                           num_dashes=30)
                    VGroup(left, right).arrange(RIGHT, buff=0)
                    frame = VGroup(left, right)
                else:
                    frame = Rectangle(width=W, height=H, stroke_color=col, stroke_width=2).set_fill(col, 0.18)
                t = serif(lab, 22)
                g = VGroup(frame, t.move_to(frame)).move_to([CX, y, 0])
                return g

            ys = [-2.45, -1.8, -1.15, -0.5]
            l_acc = layer("account", S.GREY, ys[0])
            l_m2 = layer("M2 · library and app", CODE_C, ys[1])
            l_m3 = layer("M3 · cloud training and compute", AWS_C, ys[2], dashed_right=True)
            l_m4 = layer("M4 · start it · use it · trust it · explain it", S.YELLOW, ys[3])
            del_st = stamp("deleted 11-26", size=20).next_to(l_m3, RIGHT, buff=0.3)
            self.play(GrowFromPoint(l_acc, ticks[0].get_center()), run_time=0.8)
            vo.wait_until("Milestone 2 made")
            self.play(GrowFromPoint(l_m2, ticks[1].get_center()), run_time=0.8)
            vo.wait_until("Milestone 3 put")
            self.play(GrowFromPoint(l_m3, ticks[2].get_center()), run_time=0.8)
            self.play(FadeIn(del_st, scale=1.5), run_time=0.4)
            vo.wait_until("Milestone 4 makes")
            self.play(Indicate(tick_labs[3], color=S.YELLOW), GrowFromPoint(l_m4, ticks[3].get_center()), run_time=1.0)

        # 2 ---------------------------------------------------------------- the sentence, four icons
        with self.voiceover(SAY[1]) as vo:
            phrases = [("start it with one command", icon_terminal(), "just demo"),
                       ("use it through a finished page", icon_page(), "the badge"),
                       ("trust it: a robot checks every change", icon_robot(), "CI"),
                       ("explain it: one design doc + a 15-min talk", icon_doc(), "design.md")]
            cells = VGroup()
            for text, ic, _ in phrases:
                cells.add(VGroup(ic, serif(text, 24)).arrange(RIGHT, buff=0.25))
            body = VGroup(*cells).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            box = SurroundingRectangle(body, buff=0.22, corner_radius=0.14, stroke_color=S.WHITE, stroke_width=2)
            VGroup(box, body).move_to([-1.0, 2.05, 0])
            self.play(Create(box), run_time=0.6)
            anchors = ["A stranger can start", "use it through", "and trust it", "All of it"]
            slots = [np.array([CX - 2.6 + 1.75 * i, ys[3] + 0.68, 0]) for i in range(4)]
            for i, a in enumerate(anchors):
                vo.wait_until(a)
                self.play(FadeIn(cells[i][0], scale=1.2), Write(cells[i][1]), run_time=0.9)
                drop = cells[i][0].copy()
                self.play(drop.animate.move_to(slots[i]), run_time=0.6, rate_func=rate_functions.ease_in_quad)
                self.add(drop)
                cells[i].drop = drop
        drops = VGroup(*[c.drop for c in cells])

        # 3 ---------------------------------------------------------------- no new AI, six things
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(box), FadeOut(body), FadeOut(drops), run_time=0.6)
            nochip = chip("no new AI · no new cloud", color=S.GREY, size=20, mono_font=False)
            nochip.next_to(l_m4, RIGHT, buff=0.2)
            tag = VGroup(source_tag("notes"), mono("team-tasks/README.md:6-9", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            tag.to_corner(UR, buff=0.6)
            self.play(FadeIn(nochip, shift=LEFT * 0.3), FadeIn(tag), run_time=0.7)
            vo.wait_until("It added")
            needs = ["typed way in (POST /api/ask)", "visible states", "no-AWS mode", "one command", "a robot (CI)",
                     "a document"]
            nchips = VGroup(*[chip(n, color=S.YELLOW, size=22, mono_font=False) for n in needs])
            r1 = VGroup(*nchips[:3]).arrange(RIGHT, buff=0.3)
            r2 = VGroup(*nchips[3:]).arrange(RIGHT, buff=0.3)
            VGroup(r1, r2).arrange(DOWN, buff=0.3).move_to([0, 2.0, 0])
            vo.wait_until("A typed way in")
            for a, c in zip(["A typed way in", "visible states", "a no-AWS mode", "one command", "a robot",
                             "and a document"], nchips):
                vo.wait_until(a)
                self.play(FadeIn(c, scale=1.3), run_time=0.35)
            vo.wait_until("The whole app in the cloud")
            m5 = DashedVMobject(Rectangle(width=W, height=H, stroke_color=M5_C, stroke_width=2), num_dashes=60)
            m5_t = serif("M5: whole app in the cloud · deploy on merge", 22, M5_C)
            m5g = VGroup(m5, m5_t.move_to(m5)).move_to([CX, ys[3] + 0.65, 0])
            self.play(FadeIn(m5g, shift=DOWN * 0.3), run_time=1.0)
            self.play(m5g.animate.set_opacity(0.0), run_time=vo.remaining(0.6))
            self.remove(m5g)
        clear(self, 0.6)

        # 4 ---------------------------------------------------------------- before: nine boxes
        LC, RC = np.array([-3.35, 1.0, 0]), np.array([3.35, 1.0, 0])
        with self.voiceover(SAY[3]) as vo:
            big = serif("not a new box: boxes disappearing", 34).move_to(UP * 0.4)
            self.play(Write(big), run_time=1.2)
            vo.wait_until("Before November")
            self.play(FadeOut(big), run_time=0.4)
            l_title = VGroup(serif("before 11-23", 26), mono("(3fa3d40^)", 20, S.GREY)).arrange(RIGHT, buff=0.15)
            l_title.next_to(screen(LC), UP, buff=0.15)
            l_scr = screen(LC)
            l_boxes = VGroup(*[svc_box(n).move_to(p) for n, p in zip(OLD_SERVICES, grid_positions(LC))])
            l_cmd = mono("$ docker compose config --services", 20, S.GREY).next_to(l_scr, DOWN, buff=0.25)
            l_out = VGroup(mono("chunk data extract ingest kb-sync", 20),
                           mono("retrieve validate voice web", 20)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            l_out.next_to(l_cmd, DOWN, buff=0.1).align_to(l_cmd, LEFT)
            meas = source_tag("measured").to_corner(DR, buff=0.6)
            self.play(FadeIn(l_scr), FadeIn(l_title), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(b, scale=0.8) for b in l_boxes], lag_ratio=0.1), run_time=1.4)
            self.play(FadeIn(l_cmd), run_time=0.3)
            self.play(AddTextLetterByLetter(l_out[0]), run_time=0.7)
            self.play(AddTextLetterByLetter(l_out[1]), FadeIn(meas), run_time=0.7)

        # 5 ---------------------------------------------------------------- clouds and coins
        with self.voiceover(SAY[4]) as vo:
            leg_c = VGroup(mini_cloud(), serif("touches S3 on start", 22, S.GREY)).arrange(RIGHT, buff=0.15)
            leg_m = VGroup(coin(), serif("starts billed AWS work on start", 22, MONEY_C)).arrange(RIGHT, buff=0.15)
            legend = VGroup(leg_c, leg_m).arrange(RIGHT, buff=0.6).move_to([0, 3.3, 0])
            self.play(FadeIn(legend), run_time=0.6)
            by_name = {n: b for n, b in zip(OLD_SERVICES, l_boxes)}
            clouds = VGroup()
            for n in S3_ON_START:
                c = mini_cloud().move_to(by_name[n].get_corner(UR) + LEFT * 0.12 + UP * 0.02)
                clouds.add(c)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.4) for c in clouds], lag_ratio=0.2), run_time=1.4)
            vo.wait_until("Two started billed")
            coins = VGroup(*[coin().move_to(by_name[n].get_corner(UR) + LEFT * 0.1 + UP * 0.02)
                             for n in BILLED_ON_START])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.4) for c in coins], lag_ratio=0.3), run_time=0.9)
            sub = VGroup(VGroup(mono("kb-sync", 20, MONEY_C), serif("ran a KB ingestion job", 22, MONEY_C)).arrange(RIGHT, buff=0.15),
                         VGroup(mono("voice", 20, MONEY_C), serif("made a Nova Sonic smoke call", 22, MONEY_C)).arrange(RIGHT, buff=0.15)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            sub.next_to(l_out, DOWN, buff=0.3).align_to(l_out, LEFT)
            vo.wait_until("kb-sync ran")
            self.play(FadeIn(sub[0]), Indicate(by_name["kb-sync"], color=MONEY_C), run_time=0.8)
            vo.wait_until("and the voice")
            self.play(FadeIn(sub[1]), Indicate(by_name["voice"], color=MONEY_C), run_time=0.8)

        # 6 ---------------------------------------------------------------- after: two boxes, two curtains
        with self.voiceover(SAY[5]) as vo:
            r_scr = screen(RC)
            r_title = VGroup(serif("after", 26), mono("3fa3d40", 20, S.GREY)).arrange(RIGHT, buff=0.15)
            r_title.next_to(r_scr, UP, buff=0.15)
            r_boxes = VGroup(*[svc_box(n).move_to(p) for n, p in zip(OLD_SERVICES, grid_positions(RC))])
            self.play(FadeIn(r_scr), FadeIn(r_title), FadeIn(r_boxes), run_time=0.8)
            r_by = {n: b for n, b in zip(OLD_SERVICES, r_boxes)}
            r_cmd = mono("$ docker compose config --services", 20, S.GREY).next_to(r_scr, DOWN, buff=0.25)
            r_out = mono("retrieve web", 20).next_to(r_cmd, DOWN, buff=0.1).align_to(r_cmd, LEFT)
            # retrieve and web move to the top row, lit
            top_y = RC[1] + 0.75
            # (QA fix) the six pipeline boxes shrink into their own area and voice steps aside to its
            # [smoke] slot in the same move, so no two boxes ever share a spot
            c1_center = np.array([RC[0] - 1.0, RC[1] - 0.45, 0])
            pipe = [r_by[n] for n in PIPELINE_PROFILE]
            small_pos = [c1_center + np.array([-1.2 + 1.2 * (i % 3), 0.3 - 0.6 * (i // 3), 0]) for i in range(6)]
            self.play(*[FadeOut(b.name) for b in pipe], run_time=0.3)
            for b in pipe:
                b.remove(b.name)
            self.play(r_by["retrieve"].animate.move_to([RC[0] - 1.0, top_y, 0]),
                      r_by["web"].animate.move_to([RC[0] + 1.0, top_y, 0]),
                      r_by["voice"].animate.move_to([RC[0] + 1.95, RC[1] - 0.45, 0]),
                      *[b.animate.scale(0.6).move_to(q) for b, q in zip(pipe, small_pos)],
                      run_time=0.9)
            self.play(r_by["retrieve"].frame.animate.set_stroke(OK_C, 3), r_by["web"].frame.animate.set_stroke(OK_C, 3),
                      FadeIn(r_cmd), run_time=0.4)
            self.play(AddTextLetterByLetter(r_out), run_time=0.6)
            # curtain 1: six pipeline jobs
            c1 = Rectangle(width=3.6, height=1.35, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARK, 0.88)
            c1.move_to([RC[0] - 1.0, RC[1] - 0.45, 0])
            c1_t = mono("profiles: [pipeline]", 20).move_to(c1).shift(UP * 0.35)
            c1_n = serif("6 jobs", 22, S.GREY).move_to(c1).shift(DOWN * 0.25)
            c2 = Rectangle(width=2.2, height=1.35, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARK, 0.97)
            c2.move_to([RC[0] + 1.95, RC[1] - 0.45, 0])
            c2_t = mono("profiles:", 20).move_to(c2).shift(UP * 0.35)
            c2_t2 = mono("[smoke]", 20).next_to(c2_t, DOWN, buff=0.08)
            vo.wait_until("Six pipeline")
            self.play(FadeIn(c1), FadeIn(c1_t), FadeIn(c1_n), run_time=0.7)
            vo.wait_until("The voice container")
            vs = mono("voice-smoke", 22).move_to(r_by["voice"].name)
            self.play(r_by["voice"].frame.animate.stretch_to_fit_width(1.95), Transform(r_by["voice"].name, vs),
                      run_time=0.9)
            self.play(FadeIn(c2), FadeIn(c2_t), FadeIn(c2_t2), run_time=0.6)
            vo.wait_until("A profile is a tag")
            wi = VGroup(sans("PROFILE", 20, S.YELLOW),
                        serif("a tag that keeps a container out of plain compose up until you ask", 22)
                        ).arrange(RIGHT, buff=0.2)
            wi.next_to(sub, DOWN, buff=0.3).set_x(-1.05)
            self.play(FadeIn(wi), run_time=0.6)
            vo.wait_until("The two that remain")
            self.play(Indicate(r_by["retrieve"], color=OK_C), Indicate(r_by["web"], color=OK_C), run_time=1.2)

        # 7 ---------------------------------------------------------------- just ui already did it
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(wi), FadeOut(sub), run_time=0.4)
            note = VGroup(serif("just ui already started only retrieve + web (M2, 804cb13)", 22, S.GREY),
                          serif("— but plain docker compose up started all nine", 22, S.GREY)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            ntag = source_tag("code")
            ng = VGroup(note, ntag).arrange(RIGHT, buff=0.3).move_to([-1.0, -2.45, 0])
            self.play(FadeIn(note[0]), FadeIn(ntag), run_time=0.7)
            vo.wait_until("But the most natural")
            self.play(FadeIn(note[1]), Indicate(l_boxes, color=S.WHITE, scale_factor=1.03), run_time=1.0)

        right_panel = VGroup(r_scr, r_title, *r_boxes, c1, c1_t, c1_n, c2, c2_t, c2_t2, r_cmd, r_out)
        # 8 ---------------------------------------------------------------- ponder
        with self.voiceover(SAY[7]) as vo:
            others = [m for m in self.mobjects if m not in right_panel.submobjects and m is not right_panel]
            self.play(*[FadeOut(m) for m in others], FadeOut(right_panel), run_time=0.8)
            card = ponder_show(self, "M2 already had containers.\nIs M4 'containerized' at all?")
        ponder_drain(self, card, 8)
        self.play(FadeOut(card), run_time=0.5)

        # 9 ---------------------------------------------------------------- four ticks
        with self.voiceover(SAY[8]) as vo:
            right_panel.move_to([-3.4, 0.2, 0])
            self.play(FadeIn(right_panel), run_time=0.7)
            ticks_t = ["profiles: up starts 2", "mock: no AWS needed", "health check: --wait means usable",
                       "retrieve on 127.0.0.1"]
            rows = VGroup(*[VGroup(mark_ok(0.3), serif(t, 24)).arrange(RIGHT, buff=0.25) for t in ticks_t])
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([3.0, 0.3, 0])
            for a, r in zip(["Milestone 4 made plain", "and made them run", "It made the wait", "And it closed"], rows):
                vo.wait_until(a)
                self.play(Create(r[0]), FadeIn(r[1], shift=RIGHT * 0.2), run_time=0.6)
        self.wait(0.6)
        clear(self, 0.8)
