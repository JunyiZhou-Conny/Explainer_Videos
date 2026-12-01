"""S09 · The route (RouteMap).

A ghost of S08's table collapses into the E0 start station. Three metro lines grow out of it, station by station as
the narration names them: arc A (BLUE, how the app runs: E1–E4), arc B (ORANGE, the cloud and the machinery:
E5–E10), arc C (WHITE, Milestone 4: E11, E12) peeling off at E6, which becomes an interchange (Part 2, M4 chip).
Then three dashed express tracks draw on top, each with a legend row; the YELLOW token rides the M4 fast track once.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import AWS_C, CODE_C, NARRATION, QUERY_C, evidence_tag, milestone_chip, mono, sans, serif
from careonex_kit import token, travel  # noqa: E402  (common puts the kit on sys.path)

SAY = NARRATION["S09"]

YA, YB, YC = 2.45, 0.75, -0.95
E0 = np.array([-5.55, YB, 0])
POS = {
    "E1": [-3.6, YA], "E2": [-1.6, YA], "E3": [0.4, YA], "E4": [2.4, YA],
    "E5": [-4.4, YB], "E6": [-2.85, YB], "E7": [-1.3, YB], "E8": [0.25, YB], "E9": [1.8, YB], "E10": [3.35, YB],
    "E11": [-0.6, YC], "E12": [1.4, YC],
}
POS = {k: np.array([x, y, 0]) for k, (x, y) in POS.items()}
WORD = {"E1": "addresses", "E2": "folders", "E3": "question 1", "E4": "question 2",
        "E5": "badge", "E6": "container", "E7": "training", "E8": "shelf", "E9": "HTTPS",
        "E10": "billed", "E11": "one push", "E12": "M4 decoded"}
CHIPS = {"E1": "M2", "E2": "M2", "E3": "M2", "E4": "M2", "E5": "M1", "E6": "M2", "E7": "M3", "E8": "M3",
         "E9": "M3", "E10": "M3", "E11": "M4", "E12": "M4"}
LINE_C = {"A": CODE_C, "B": AWS_C, "C": S.WHITE}


def station(name: str, color: str) -> VGroup:
    dot = Circle(radius=0.15, stroke_color=color, stroke_width=4).set_fill(S.BG, 1).move_to(POS[name])
    lab = VGroup(mono(name, 20, S.WHITE), sans(WORD[name], 20, S.GREY)).arrange(DOWN, buff=0.04)
    lab.next_to(dot, UP, buff=0.12)
    ch = milestone_chip(CHIPS[name], size=20).next_to(dot, DOWN, buff=0.12)
    g = VGroup(dot, lab, ch)
    g.dot, g.lab, g.chip = dot, lab, ch
    return g


def track(points, color: str, width: float = 7) -> VMobject:
    return VMobject().set_points_as_corners([np.array(p) for p in points]).set_stroke(color, width)


def dashed(points, color: str, offset) -> VGroup:
    pts = [np.array(p) + np.array(offset) for p in points]
    return VGroup(*[DashedLine(a, b, color=color, stroke_width=5, dash_length=0.16)
                    for a, b in zip(pts[:-1], pts[1:])])


class RouteMap(VoiceScene):
    def construct(self):
        # ------------------------------------------------------------------ the table collapses into E0
        ghost = VGroup(*[RoundedRectangle(width=10.5, height=0.36, corner_radius=0.08, stroke_color=S.GREY_DARK,
                                          stroke_width=2).set_fill(S.GREY_DARKER, 1) for _ in range(10)])
        ghost.arrange(DOWN, buff=0.12).move_to([0, 0.2, 0])
        e0 = VGroup(Circle(radius=0.3, stroke_color=S.WHITE, stroke_width=5).set_fill(QUERY_C, 0.9),
                    mono("E0", 20, S.BG)).move_to(E0)
        e0_lab = VGroup(sans("START", 20, QUERY_C), sans("this episode", 20, S.GREY)).arrange(DOWN, buff=0.04)
        e0_lab.next_to(e0, DOWN, buff=0.15)

        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(ghost, lag_ratio=0.05), run_time=0.6)
            self.play(ghost.animate.scale(0.03).move_to(E0).set_opacity(0), run_time=1.0)
            self.remove(ghost)
            self.play(GrowFromCenter(e0), FadeIn(e0_lab), run_time=0.6)
            vo.wait_until("Your episode two")
            pa = [E0, E0 + UP * (YA - YB) + RIGHT * 1.0, POS["E4"] + RIGHT * 0.6]
            la = track(pa, CODE_C)
            st = {k: station(k, CODE_C) for k in ("E1", "E2", "E3", "E4")}
            a_lab = VGroup(sans("ARC A", 20, CODE_C), serif("how the app runs", 24, S.WHITE),
                           sans("M2 + M3/M4 stamps", 20, S.GREY)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            a_lab.next_to(pa[-1], RIGHT, buff=0.25)
            self.play(Create(la), FadeIn(a_lab), run_time=1.0)
            for k, anchor in (("E1", "the addresses"), ("E2", "a map of"), ("E3", "and one spoken")):
                vo.wait_until(anchor)
                self.play(GrowFromCenter(st[k]), run_time=0.45)
            vo.wait_until("in two parts")
            self.play(GrowFromCenter(st["E4"]), run_time=0.45)

        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("Your episode one")
            pb = [E0, POS["E10"] + RIGHT * 0.6]
            lb = track(pb, AWS_C)
            b_lab = VGroup(sans("ARC B", 20, AWS_C), serif("the cloud", 24, S.WHITE),
                           sans("M1–M3", 20, S.GREY), sans("(+M2/M4 in E6)", 20, S.GREY)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            b_lab.next_to(pb[-1], RIGHT, buff=0.25)
            self.play(Create(lb), FadeIn(b_lab), run_time=1.0)
            self.bring_to_front(e0)
            stb = {k: station(k, AWS_C) for k in ("E5", "E6", "E7", "E8", "E9", "E10")}
            stb["E6"].chip.next_to(stb["E6"].dot, DOWN, buff=0.12).shift(LEFT * 0.45)
            for k, anchor in (("E5", "the sign-in"), ("E6", "one line of code"), ("E7", "the training"),
                              ("E8", "the shelf"), ("E9", "HTTPS"), ("E10", "and finally")):
                vo.wait_until(anchor)
                self.play(GrowFromCenter(stb[k]), run_time=0.4)
            st.update(stb)

        with self.voiceover(SAY[2]) as vo:
            vo.wait_until("Its testing half")
            pc = [POS["E6"], POS["E6"] + DOWN * (YB - YC), POS["E12"] + RIGHT * 0.6]
            lc = track(pc, S.WHITE)
            c_lab = VGroup(sans("ARC C", 20, S.WHITE), serif("Milestone 4", 24, S.WHITE)).arrange(
                DOWN, buff=0.05, aligned_edge=LEFT)
            c_lab.next_to(pc[-1], RIGHT, buff=0.25)
            self.play(Create(lc), FadeIn(c_lab), run_time=1.0)
            self.bring_to_front(st["E6"])
            stc = {k: station(k, S.WHITE) for k in ("E11", "E12")}
            vo.wait_until("one push")
            self.play(GrowFromCenter(stc["E11"]), run_time=0.45)
            vo.wait_until("and Milestone four decoded")
            self.play(GrowFromCenter(stc["E12"]), run_time=0.45)
            st.update(stc)
            vo.wait_until("The second part")
            # E6 becomes an interchange: a capsule spanning both lines, Part 2 with an M4 chip
            inter = RoundedRectangle(width=0.42, height=YB - YC + 0.42, corner_radius=0.21, stroke_color=S.WHITE,
                                     stroke_width=4).set_fill(S.BG, 1).move_to((POS["E6"] + POS["E6"] +
                                                                               DOWN * (YB - YC)) / 2)
            p2 = VGroup(mono("E6 P2", 20, S.WHITE), milestone_chip("M4", size=20)).arrange(
                RIGHT, buff=0.1).next_to(inter, LEFT, buff=0.15).shift(DOWN * 0.45)
            self.play(FadeOut(st["E6"].chip), ReplacementTransform(st["E6"].dot, inter), run_time=0.7)
            self.play(FadeIn(p2, shift=RIGHT * 0.1), Indicate(inter, color=QUERY_C), run_time=vo.remaining(0.6))

        # ------------------------------------------------------------------ express tracks
        e6b = POS["E6"] + DOWN * (YB - YC)
        fast = [E0, e6b, POS["E3"], POS["E11"], POS["E12"]]
        app = [E0, POS["E1"], POS["E2"], POS["E3"], POS["E4"]]
        cloud = [E0, POS["E1"], POS["E5"], POS["E10"]]

        def legend(i, color, name, route, length=None):
            row = VGroup(DashedLine(LEFT * 0.35, RIGHT * 0.35, color=color, stroke_width=4, dash_length=0.12),
                         sans(name, 20, color), mono(route, 20, S.WHITE))
            if length:
                row.add(sans(length, 20, QUERY_C))
            row.arrange(RIGHT, buff=0.2)
            row.move_to([-6.3 + row.width / 2, -2.25 - i * 0.5, 0])
            return row

        base = VGroup(la, lb, lc, a_lab, b_lab, c_lab, inter, p2, *[g for k, g in st.items() if k != "E6"],
                      st["E6"].lab)
        with self.voiceover(SAY[3]) as vo:
            dimmed = base.copy()
            for m in dimmed.get_family():
                if isinstance(m, Text):
                    m.set_opacity(0.45)
                else:
                    m.set_stroke(opacity=0.4)
            self.play(Transform(base, dimmed), run_time=0.6)
            vo.wait_until("For Milestone four")
            d1 = dashed(fast, QUERY_C, [0.0, 0.0, 0])
            l1 = legend(0, QUERY_C, "M4 fast track", "E0 → E6 P2 → E3 → E11 → E12", "≈ 2 h 10 min")
            due = VGroup(sans("MILESTONE 4 DUE", 20, QUERY_C), mono("12-01 · 22:00 ET", 22, S.WHITE),
                         evidence_tag("notes")).arrange(DOWN, buff=0.1)
            dbg = RoundedRectangle(width=due.width + 0.4, height=due.height + 0.3, corner_radius=0.12,
                                   stroke_color=QUERY_C, stroke_width=2).move_to(due)
            due = VGroup(dbg, due)
            due.move_to([6.45 - due.width / 2, -2.75, 0])
            self.play(Create(d1), FadeIn(l1, shift=RIGHT * 0.2), run_time=1.2)
            tok = token(QUERY_C, 0.14)
            travel(self, tok, fast, run_time=2.4)
            self.play(FadeIn(due), run_time=0.5)
            vo.wait_until("To understand how")
            d2 = dashed(app, CODE_C, [0.0, 0.2, 0])
            l2 = legend(1, CODE_C, "how the app runs", "E0 → E1 → E2 → E3 → E4")
            self.play(Create(d2), FadeIn(l2, shift=RIGHT * 0.2), d1.animate.set_opacity(0.35), run_time=1.0)
            vo.wait_until("To understand the cloud")
            d3 = dashed(cloud, AWS_C, [0.0, -0.2, 0])
            l3 = legend(2, AWS_C, "the cloud", "E0 → E1 → E5 → E6 → … → E10")
            self.play(Create(d3), FadeIn(l3, shift=RIGHT * 0.2), d2.animate.set_opacity(0.35),
                      run_time=vo.remaining(0.8))

        self.wait(0.6)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
        self.wait(0.2)
