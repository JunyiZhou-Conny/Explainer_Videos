"""S16 · Recap and test yourself (Recap).

0  The Part 1 tracker (editor -> ... -> curl) and the Part 2 tracker (just up -> ... -> page) light end to end; a PINK
   token runs along each while the episode's set pieces replay as thumbnails (apartment, layer stack, spotlight,
   service table, relay, switchboard, laptop, timeline, sheets). The refrain counters 9 / 8 / 2 / 1 pop in; chips for
   retrieve's heavier deploy image (E8) and the training script in AWS's own container (E7); $0 until a question; the
   mock sheet keeps AWS out.
1  "Test yourself": the nine questions of BRIEF "Recap" (answers in exercises.md), chips see E8 / E11 / E12.
2  Last frame: the M4 deliverable row 2b (README.md:224) with Conny's name in her colour; the box ticks.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONNY_C, CONT_C, COUNTERS, ERR_C, KERNEL_C, LAYER_C, MONEY_C, NARRATION, OK_C, PORT_C,
                    QUESTION_C, REBUILD_C, SWITCH_C, TRACK_P1, TRACK_P2, chip, counter_row, mark_ok, mono, sans,
                    see_chips, serif, stamp, tracker)

SAY = NARRATION["S16"]

QUESTIONS = [
    "Container vs VM: on Linux, on a Mac, on Fargate?",
    "Edit chunker.py, then uv.lock: which layers rebuild? Why is web different?",
    "pyproject.toml vs uv.lock: what does --frozen promise?",
    "Why does web build from src/? Name one file not in its image.",
    "\"What are your microservices?\" Answer with 9, 8, 2 and 1.",
    "Why does just run pass --no-deps?",
    "What do profiles change? Which command did 3fa3d40 make safe?",
    "just demo: what is real, what is fake? Name the two locks.",
    "Which syntax would break 2b in docker-compose.mock.yml?",
]


# ------------------------------------------------------------------ tiny thumbnail drawings (fit in ~1.5 x 0.6)
def ico_apartment() -> VGroup:
    base = Rectangle(width=1.5, height=0.14, stroke_color=KERNEL_C, stroke_width=1.5).set_fill(KERNEL_C, 0.85)
    boxes = VGroup(*[RoundedRectangle(width=0.36, height=0.36, corner_radius=0.04, stroke_color=CONT_C,
                                      stroke_width=2).set_fill(CONT_C, 0.3) for _ in range(3)]).arrange(RIGHT, buff=0.1)
    boxes.next_to(base, UP, buff=0.05)
    return VGroup(boxes, base)


def ico_layers() -> VGroup:
    sl = [RoundedRectangle(width=1.3, height=0.11, corner_radius=0.02, stroke_color=LAYER_C, stroke_width=1.5)
          .set_fill(LAYER_C, 0.5) for _ in range(4)]
    sl[0].set_stroke(REBUILD_C).set_fill(REBUILD_C, 0.5)
    return VGroup(*sl).arrange(DOWN, buff=0.04)


def ico_spotlight() -> VGroup:
    folder = RoundedRectangle(width=1.1, height=0.28, corner_radius=0.03, stroke_color=S.GREY, stroke_width=1.5)
    cone = Polygon([-0.08, 0.55, 0], [0.08, 0.55, 0], [0.5, 0.0, 0], [-0.5, 0.0, 0], stroke_width=0).set_fill(
        QUESTION_C, 0.35)
    folder.next_to(cone, DOWN, buff=0)
    return VGroup(cone, folder)


def ico_services() -> VGroup:
    sq = [RoundedRectangle(width=0.15, height=0.15, corner_radius=0.02, stroke_color=CONT_C, stroke_width=1.5)
          .set_fill(CONT_C, 0.6 if i in (6, 7) else 0.1) for i in range(9)]
    return VGroup(*sq).arrange_in_grid(rows=3, cols=3, buff=0.05)


def ico_relay() -> VGroup:
    dots = VGroup(*[Dot(radius=0.06, color=CONT_C) for _ in range(4)]).arrange(RIGHT, buff=0.32)
    arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.03, stroke_width=2, color=LAYER_C,
                            max_tip_length_to_length_ratio=0.35) for a, b in zip(dots, dots[1:])])
    return VGroup(dots, arrows)


def ico_switches() -> VGroup:
    out = VGroup()
    for on in (True, False, False):
        plate = RoundedRectangle(width=0.24, height=0.42, corner_radius=0.04, stroke_color=SWITCH_C, stroke_width=1.5)
        lever = RoundedRectangle(width=0.12, height=0.14, corner_radius=0.02, stroke_width=0).set_fill(
            SWITCH_C, 0.95 if on else 0.35).move_to(plate.get_center() + (UP if on else DOWN) * 0.09)
        out.add(VGroup(plate, lever))
    return out.arrange(RIGHT, buff=0.14)


def ico_laptop() -> VGroup:
    screen = RoundedRectangle(width=1.0, height=0.46, corner_radius=0.04, stroke_color=S.GREY, stroke_width=1.5)
    base = Line(screen.get_corner(DL) + LEFT * 0.15 + DOWN * 0.05, screen.get_corner(DR) + RIGHT * 0.15 + DOWN * 0.05,
                color=S.GREY, stroke_width=2.5)
    d = RoundedRectangle(width=0.12, height=0.26, corner_radius=0.02, stroke_color=PORT_C, stroke_width=2).set_fill(
        PORT_C, 0.3).move_to(screen)
    return VGroup(screen, base, d)


def ico_timeline() -> VGroup:
    ln = Line(LEFT * 0.7, RIGHT * 0.7, color=S.GREY, stroke_width=2)
    ticks = VGroup(*[Line(UP * 0.07, DOWN * 0.07, color=S.GREY, stroke_width=2).move_to(ln.point_from_proportion(p))
                     for p in (0.1, 0.4, 0.7, 0.95)])
    oks = VGroup(*[mark_ok(0.16).next_to(ticks[i], UP, buff=0.05) for i in (2, 3)])
    return VGroup(ln, ticks, oks)


def ico_sheets() -> VGroup:
    a = Rectangle(width=0.62, height=0.5, stroke_color=S.WHITE, stroke_width=1.5).set_fill(S.BG, 1)
    b = DashedVMobject(Rectangle(width=0.62, height=0.5), num_dashes=20).set_stroke(QUESTION_C, 2)
    b.shift(RIGHT * 0.22 + DOWN * 0.1)
    lines = VGroup(*[Line(LEFT * 0.2, RIGHT * 0.2, color=S.GREY, stroke_width=1.5).shift(UP * dy)
                     for dy in (0.1, 0.0, -0.1)]).move_to(a)
    return VGroup(a, lines, b)


def tile(icon: VGroup, label: str, width: float) -> VGroup:
    r = RoundedRectangle(width=width, height=1.15, corner_radius=0.1, stroke_color=S.GREY_DARK, stroke_width=2)
    r.set_fill(S.GREY_DARKER, 0.5)
    if icon.width > width - 0.3:
        icon.scale_to_fit_width(width - 0.3)
    if icon.height > 0.6:
        icon.scale_to_fit_height(0.6)
    icon.move_to(r.get_top() + DOWN * 0.42)
    t = sans(label, 20, S.GREY).move_to(r.get_bottom() + UP * 0.22)
    g = VGroup(r, icon, t)
    g.frame, g.icon, g.label = r, icon, t
    g.set_opacity(0.3)
    return g


def lit(t: VGroup, color: str):
    """Animations that light a thumbnail tile."""
    return [t.icon.animate.set_opacity(1), t.label.animate.set_opacity(1).set_color(S.WHITE),
            t.frame.animate.set_stroke(color, opacity=1).set_fill(S.GREY_DARKER, 0.5)]


def light_stop(tr: VGroup, i: int):
    c = tr.stops[i]
    return [c.bg.animate.set_stroke(PORT_C).set_fill(PORT_C, 0.35), c.label.animate.set_color(S.WHITE)]


class Recap(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- both journeys light end to end
        with self.voiceover(SAY[0]) as vo:
            p1 = tracker(TRACK_P1, size=18).move_to([0, 3.3, 0])
            p2 = tracker(TRACK_P2, size=18).move_to([0, 0.95, 0])
            p1.set_x(0)
            p2.set_x(0)
            l1 = sans("PART 1", 20, S.GREY).move_to([-4.0, 2.15, 0])
            l2 = sans("PART 2", 20, S.GREY).move_to([-5.85, -0.22, 0])
            t1 = VGroup(tile(ico_spotlight(), "spotlight", 2.4), tile(ico_layers(), "layer stack", 2.4),
                        tile(ico_apartment(), "apartment", 2.4)).arrange(RIGHT, buff=0.3).move_to([0.9, 2.15, 0])
            t2 = VGroup(tile(ico_services(), "services", 1.7), tile(ico_relay(), "relay", 1.7),
                        tile(ico_switches(), "switches", 1.7), tile(ico_laptop(), "laptop", 1.7),
                        tile(ico_timeline(), "timeline", 1.7), tile(ico_sheets(), "sheets", 1.7)
                        ).arrange(RIGHT, buff=0.12).move_to([0.75, -0.22, 0])
            spot, layers, apt = t1
            services, relay, switches, lap, timeline, sheets = t2
            self.play(FadeIn(p1), FadeIn(p2), FadeIn(l1), FadeIn(l2), FadeIn(t1), FadeIn(t2), run_time=0.8)

            tok = Dot(radius=0.09, color=PORT_C).next_to(p1.stops[0], DOWN, buff=0.08)

            def run_to(tr, idxs, tiles=(), color=LAYER_C, rt=0.5):
                anims = []
                for i in idxs:
                    anims += light_stop(tr, i)
                for t in tiles:
                    anims += lit(t, color)
                target = tr.stops[idxs[-1]]
                self.play(tok.animate.next_to(target, DOWN, buff=0.08), *anims, run_time=rt)

            vo.wait_until("One line of code")
            self.play(FadeIn(tok, scale=0.5), *light_stop(p1, 0), run_time=0.4)
            run_to(p1, [1], [spot], QUESTION_C)
            vo.wait_until("one layer")
            run_to(p1, [2], [layers], LAYER_C)
            vo.wait_until("then one image")
            run_to(p1, [3])
            vo.wait_until("then one container")
            run_to(p1, [4], [apt], CONT_C)
            vo.wait_until("behind a door")
            run_to(p1, [5, 6, 7], rt=0.8)

            # the refrain counters
            cnt = counter_row(COUNTERS, size=24).move_to([0, -1.55, 0])
            self.play(tok.animate.next_to(p2.stops[0], DOWN, buff=0.08).set_opacity(0.0), run_time=0.3)
            vo.wait_until("Nine services")
            self.play(FadeIn(cnt[0], shift=UP * 0.15), *lit(services, CONT_C), run_time=0.4)
            vo.wait_until("eight images")
            self.play(FadeIn(cnt[1], shift=UP * 0.15), *lit(relay, LAYER_C), run_time=0.4)
            vo.wait_until("two by default")
            self.play(FadeIn(cnt[2], shift=UP * 0.15), *lit(switches, SWITCH_C), run_time=0.4)
            vo.wait_until("one service ever on AWS")
            self.play(FadeIn(cnt[3], shift=UP * 0.15), run_time=0.4)
            vo.wait_until("as a heavier deploy image")
            n1 = VGroup(chip("retrieve → heavier deploy image", AWS_C, size=20, mono_font=False),
                        see_chips("E8")).arrange(RIGHT, buff=0.15)
            n1.move_to([-3.2, -2.4, 0])
            self.play(FadeIn(n1, shift=UP * 0.1), cnt.nums[3].animate.set_color(AWS_C), run_time=0.5)
            vo.wait_until("Our training script")
            n2 = VGroup(chip("training → AWS's own container", AWS_C, size=20, mono_font=False),
                        see_chips("E7")).arrange(RIGHT, buff=0.15)
            n2.move_to([3.3, -2.4, 0])
            self.play(FadeIn(n2, shift=UP * 0.1), run_time=0.5)

            vo.wait_until("Two start.")
            tok.set_opacity(1)
            self.play(FadeIn(tok), *light_stop(p2, 0), run_time=0.3)
            run_to(p2, [1, 2], rt=0.5)
            run_to(p2, [3], [lap], PORT_C, rt=0.4)
            run_to(p2, [4, 5, 6], [timeline], OK_C, rt=0.7)
            vo.wait_until("Neither costs a cent")
            c = Circle(radius=0.17, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
            cz = VGroup(c, sans("$", 20, S.BG).move_to(c))
            n3 = VGroup(cz, serif("0 until someone asks a question", 22, MONEY_C)).arrange(RIGHT, buff=0.15)
            n3.move_to([-3.2, -3.1, 0])
            self.play(FadeIn(n3, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("and with one extra sheet")
            n4 = chip("+ docker-compose.mock.yml", QUESTION_C, size=20)
            n4.move_to([2.2, -3.1, 0])
            self.play(FadeIn(n4, shift=UP * 0.1), *lit(sheets, QUESTION_C), run_time=0.5)
            vo.wait_until("nothing touches AWS")
            st = stamp("no AWS", OK_C, size=20, angle=0.1).next_to(n4, RIGHT, buff=0.25)
            self.play(FadeIn(st, scale=1.4), cnt.nums[3].animate.set_color(S.GREY_DARK), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(p1, p2, l1, l2, t1, t2, tok, cnt, n1, n2, n3, n4, st)), run_time=0.5)

        # 1 ---------------------------------------------------------------- test yourself
        with self.voiceover(SAY[1]) as vo:
            head = sans("TEST YOURSELF", 26, QUESTION_C, weight="BOLD")
            rows = VGroup()
            boxes = VGroup()
            for i, q in enumerate(QUESTIONS, 1):
                bx = RoundedRectangle(width=0.24, height=0.24, corner_radius=0.04, stroke_color=QUESTION_C,
                                      stroke_width=2)
                num = sans(f"{i}", 20, QUESTION_C)
                txt = serif(q, 22, S.WHITE)
                row = VGroup(bx, num, txt).arrange(RIGHT, buff=0.18)
                rows.add(row)
                boxes.add(bx)
            rows.arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            if rows.width > 11.6:
                rows.scale_to_fit_width(11.6)
            card = VGroup(head, rows).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            bg = RoundedRectangle(width=card.width + 0.6, height=card.height + 0.45, corner_radius=0.15,
                                  stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            card.move_to(bg)
            whole = VGroup(bg, card).move_to([0, 0.3, 0])
            chips = VGroup(see_chips("E8", "E11", "E12"),
                           serif("answers + 8 free exercises: exercises.md", 20, S.GREY)).arrange(RIGHT, buff=0.5)
            chips.move_to([0, -3.25, 0])
            self.play(FadeIn(bg), FadeIn(head), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.15), run_time=2.2)
            vo.wait_until("The answers")
            self.play(FadeIn(chips, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        # hold the card so the viewer can pause (silent)
        self.wait(6.0)
        self.play(FadeOut(VGroup(whole, chips)), run_time=0.5)

        # 2 ---------------------------------------------------------------- deliverable 2b
        with self.voiceover(SAY[2]) as vo:
            hdr = sans("M4 DELIVERABLES", 22, S.GREY)
            box = RoundedRectangle(width=0.42, height=0.42, corner_radius=0.06, stroke_color=OK_C, stroke_width=2.5)
            code = sans("2b", 30, S.WHITE, weight="BOLD")
            what = serif("Containerized, one command, no configuration", 30, S.WHITE)
            who = serif("Conny", 30, CONNY_C)
            dot1, dot2 = serif("·", 30, S.GREY), serif("·", 30, S.GREY)
            row = VGroup(box, code, dot1, what, dot2, who).arrange(RIGHT, buff=0.22)
            if row.width > 12.2:
                row.scale_to_fit_width(12.2)
            line_top = Line(LEFT * 6.3, RIGHT * 6.3, color=S.GREY_DARK, stroke_width=1.5).next_to(row, UP, buff=0.3)
            line_bot = line_top.copy().next_to(row, DOWN, buff=0.3)
            hdr.next_to(line_top, UP, buff=0.2).align_to(line_top, LEFT)
            src = mono("README.md:224", 20, S.GREY).next_to(line_bot, DOWN, buff=0.2).align_to(line_bot, RIGHT)
            self.play(FadeIn(hdr), Create(line_top), Create(line_bot), run_time=0.5)
            self.play(FadeIn(VGroup(box, code, dot1)), Write(what), run_time=1.2)
            self.play(FadeIn(dot2), FadeIn(src), run_time=0.3)
            vo.wait_until("And it is yours")
            tick = mark_ok(0.34).move_to(box)
            self.play(FadeIn(who, scale=1.2), Create(tick), box.animate.set_fill(OK_C, 0.2), run_time=0.7)
            self.wait(max(0.1, vo.remaining()))
        self.wait(1.5)
        self.play(FadeOut(VGroup(hdr, line_top, line_bot, row, src, tick)), run_time=0.8)
