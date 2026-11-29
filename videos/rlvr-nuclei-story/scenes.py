"""Pickier or smarter? What RL really did to a nucleus finder — 3b1b scenes.

Narration and frame budgets come from the engine's plan (script.json). Every number drawn
here is read from data/ (generated from the project's result files) or quoted from
SOURCES.md with its fact ID in a comment. Real images are only the crops in assets/.

Semantic colours, kept for the whole episode:
  yellow  = the truth (annotated outlines)      blue   = the pointer's boxes / points
  green   = hit                                 red    = false alarm
  orange  = near-miss                           grey   = miss / inactive
  teal    = PQ                                  purple = coverage
  gold    = RL arms                             light blue = extra (matched) SFT

The 3b1b preset reserves the bottom 170 px for the burned captions: every object stays
above y = -2.55 (the band starts at y = -2.74).
"""
import json
import os
from pathlib import Path

import numpy as np
from PIL import Image
from manim import *

from explainer.scene import VoiceScene
from explainer.styles import swiss  # only for the project-font registration

swiss.setup_fonts()

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
ASSETS = HERE / "assets"

BG = "#0D0F14"
WHITE_ = "#ECECEC"
GREY_ = "#8A8F98"
DIM = "#3A3F4A"
BLUE_ = "#58C4DD"
TEAL_ = "#5CD0B3"
GREEN_ = "#83C167"
YELLOW_ = "#FFD54F"
GOLD_ = "#E8B04B"
ORANGE_ = "#FF8F40"
RED_ = "#FC6255"
PURPLE_ = "#B189F5"
SFTBLUE = "#7FA7FF"

LATIN = "Inter"
CJK = "Noto Sans CJK SC"
MONO = "DejaVu Sans Mono"
FLOOR = -2.55            # lowest y any object may reach (caption band above -2.74)

config.background_color = BG

CROPS = json.loads((DATA / "crops.json").read_text())["crops"]
CURVE9 = json.loads((DATA / "vote_curve_9b.json").read_text())
CURVE224 = json.loads((DATA / "vote_curve_224.json").read_text())
DEMO = json.loads((DATA / "demo_whole_image.json").read_text())


# ------------------------------------------------------------------ text helpers
def _has_cjk(s):
    return any("一" <= c <= "鿿" for c in s)


def T(s, size=30, color=WHITE_, bold=False, font=None, width=None):
    t = Text(s, font=font or (CJK if _has_cjk(s) else LATIN), font_size=size, color=color,
             weight=BOLD if bold else NORMAL)
    if width and t.width > width:
        t.scale_to_fit_width(width)
    return t


def M(s, size=26, color=WHITE_):
    return Text(s, font=MONO, font_size=size, color=color)


def at(m, x, y):
    return m.move_to([x, y, 0])


def tag(s, color, size=22, fill=BG):
    """A small rounded label: number badges, arm names."""
    t = T(s, size, color, bold=True)
    r = RoundedRectangle(corner_radius=0.08, width=t.width + 0.28, height=t.height + 0.2,
                         stroke_color=color, stroke_width=2, fill_color=fill, fill_opacity=1)
    return VGroup(r, t.move_to(r))


def ponder(question, sub=None, y=0.0, width=9.6):
    """3b1b-style pause-and-ponder card."""
    head = T("Pause and ponder", 24, YELLOW_, bold=True)
    q = T(question, 34, WHITE_, width=width - 0.8)
    parts = [head, q]
    if sub:
        parts.append(T(sub, 24, GREY_, width=width - 0.8))
    body = VGroup(*parts).arrange(DOWN, buff=0.22)
    frame = RoundedRectangle(corner_radius=0.18, width=max(width, body.width + 0.8),
                             height=body.height + 0.6, stroke_color=YELLOW_, stroke_width=3,
                             fill_color=BG, fill_opacity=0.96)
    return VGroup(frame, body.move_to(frame)).move_to([0, y, 0])


# ------------------------------------------------------------------ crops
_IMG_CACHE = {}


def crop_image(key, side):
    """The real 128 px crop, upscaled 4x with Lanczos in memory (pixels unchanged on disk)."""
    if key not in _IMG_CACHE:
        img = Image.open(ASSETS / f"crop_{key}.png").convert("RGB").resize((512, 512), Image.LANCZOS)
        _IMG_CACHE[key] = np.array(img)
    im = ImageMobject(_IMG_CACHE[key])
    im.height = side
    return im


class CropView:
    """A crop on screen plus a pixel -> scene mapping for its boxes, points and outlines."""

    def __init__(self, key, side=3.6, center=(0, 0)):
        self.key, self.side = key, side
        self.c = np.array([center[0], center[1], 0.0])
        self.data = CROPS[key]
        self.image = crop_image(key, side).move_to(self.c)
        self.frame = Square(side, stroke_color=GREY_, stroke_width=1.5).move_to(self.c)

    def p(self, x, y):
        s = self.side
        return self.c + np.array([(x / 128 - 0.5) * s, (0.5 - y / 128) * s, 0])

    def group(self):
        return Group(self.image, self.frame)

    def box(self, b, color=BLUE_, width=3.5, opacity=1.0):
        x0, y0, x1, y1 = b
        p0, p1 = self.p(x0, y0), self.p(x1, y1)
        w, h = max(abs(p1[0] - p0[0]), 0.02), max(abs(p1[1] - p0[1]), 0.02)
        return Rectangle(width=w, height=h, stroke_color=color, stroke_width=width,
                         stroke_opacity=opacity).move_to((p0 + p1) / 2)

    def dot(self, pt, color=WHITE_, r=0.06):
        return Dot(self.p(*pt), radius=r, color=color)

    def outline(self, idx, color=YELLOW_, width=3.0):
        rings = self.data["gt"][idx]["outline_px"]
        g = VGroup()
        for ring in rings:
            if len(ring) < 3:
                continue
            g.add(Polygon(*[self.p(x, y) for x, y in ring], stroke_color=color,
                          stroke_width=width, fill_opacity=0))
        return g

    def outlines(self, color=YELLOW_, width=3.0):
        return VGroup(*[self.outline(i, color, width) for i in range(len(self.data["gt"]))])

    def poly(self, rings, color, width=3.0):
        g = VGroup()
        for ring in rings:
            if len(ring) >= 3:
                g.add(Polygon(*[self.p(x, y) for x, y in ring], stroke_color=color,
                              stroke_width=width, fill_opacity=0))
        return g

    def centre_of(self, idx):
        x0, y0, x1, y1 = self.data["gt"][idx]["box_px"]
        return self.p((x0 + x1) / 2, (y0 + y1) / 2)


KIND_COLOUR = {"hit": GREEN_, "near_miss": ORANGE_, "no_nucleus": RED_, "weak_overlap": RED_,
               "duplicate": RED_}


def answer_boxes(view, answer, by_kind=True, width=3.5, opacity=1.0, color=BLUE_):
    return VGroup(*[view.box(o["box_px"], KIND_COLOUR.get(o["kind"], RED_) if by_kind else color,
                             width, opacity) for o in answer["objects"]])


# ------------------------------------------------------------------ charts
class Plot:
    """A plain 2-D chart: data -> scene coordinates, with axes and tick labels."""

    def __init__(self, x0, x1, y0, y1, origin=(-5.6, -2.1), size=(6.0, 4.2),
                 xlabel="", ylabel="", xticks=(), yticks=(), color=GREY_, log_x=False):
        self.x0, self.x1, self.y0, self.y1 = x0, x1, y0, y1
        self.o = np.array([origin[0], origin[1], 0.0])
        self.w, self.h = size
        self.log_x = log_x
        ax = VGroup(Line(self.o, self.o + RIGHT * self.w, color=color, stroke_width=2),
                    Line(self.o, self.o + UP * self.h, color=color, stroke_width=2))
        labels = VGroup()
        for v in xticks:
            p = self.p(v, y0)
            labels.add(Line(p, p + DOWN * 0.08, color=color, stroke_width=2),
                       at(T(f"{v:g}", 18, GREY_), p[0], p[1] - 0.26))
        for v in yticks:
            p = self.p(x0, v)
            labels.add(Line(p, p + LEFT * 0.08, color=color, stroke_width=2),
                       at(T(f"{v:g}", 18, GREY_), p[0] - 0.36, p[1]))
        if xlabel:
            labels.add(T(xlabel, 22, GREY_).next_to(self.o + RIGHT * self.w / 2, DOWN, buff=0.5))
        if ylabel:
            yl = T(ylabel, 22, GREY_).rotate(PI / 2)
            labels.add(yl.next_to(self.o + UP * self.h / 2, LEFT, buff=0.62))
        self.axes = VGroup(ax, labels)

    def p(self, x, y):
        if self.log_x:
            fx = (np.log10(x) - np.log10(self.x0)) / (np.log10(self.x1) - np.log10(self.x0))
        else:
            fx = (x - self.x0) / (self.x1 - self.x0)
        fy = (y - self.y0) / (self.y1 - self.y0)
        return self.o + np.array([fx * self.w, fy * self.h, 0])


# ------------------------------------------------------------------ the scene base
class EpisodeScene(VoiceScene):
    pad_after_clip = .18
    chapters = {1: "THE PUZZLE", 2: "THE TASK", 3: "HOW WE SCORE", 4: "THE JOURNEY",
                5: "NIGHT 1", 6: "WHAT'S NEXT"}

    def setup(self):
        super().setup()
        self.camera.background_color = BG
        plan = json.loads(Path(os.environ["EPISODE_PLAN"]).read_text())
        self.spec = next(s for s in plan["scenes"] if s["id"].upper() == self.__class__.__name__)

    def header(self, animate=True):
        ch = self.spec.get("chapter", 0)
        kicker = T(f"{ch} · {self.chapters.get(ch, '')}", 18, GREY_, bold=True)
        title = T(self.spec["title_en"], 38, WHITE_, bold=True)
        kicker.to_corner(UL, buff=0.5).shift(DOWN * 0.02)
        title.next_to(kicker, DOWN, aligned_edge=LEFT, buff=0.14)
        self.title_group = VGroup(kicker, title)
        if animate:
            self.play(FadeIn(kicker), FadeIn(title, shift=UP * 0.1), run_time=0.5)
        else:
            self.add(kicker, title)
        return self.title_group

    def say(self, i):
        return self.voiceover(self.spec["lines"][i]["en"])

    def cue(self, vo, f, *anims, run_time=0.6):
        """Play at fraction f of the current clip (never earlier than now)."""
        delay = vo.duration * f - vo.elapsed
        if delay > .04:
            self.wait(delay)
        if anims:
            self.play(*anims, run_time=run_time)

    def at_word(self, vo, phrase, *anims, run_time=0.6):
        vo.wait_until(phrase)
        if anims:
            self.play(*anims, run_time=run_time)

    def clear_stage(self, keep=(), run_time=0.4):
        keep = set(keep) | set(self.title_group)
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def finish(self):
        remaining = self.spec["duration"] - self.renderer.time
        if remaining < -0.02:
            print(f"BUDGET OVERRUN {self.spec['id']}: {-remaining:.2f}s", flush=True)
        if remaining > .5:
            self.wait(remaining - .40)
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=.40)
        elif remaining > .015:
            self.wait(remaining)


# ================================================================== chapter 1
class S01(EpisodeScene):
    def construct(self):
        self.header()
        A = CROPS["A"]
        # line 0: the score went up (D3: start 0.450 -> RL λ 0.25 seed 42 0.486)
        with self.say(0) as vo:
            lbl = T("score (PQ), 64 validation patches", 26, GREY_)
            before = T("0.450", 64, TEAL_, bold=True)
            after = T("0.486", 64, TEAL_, bold=True)
            arrow = Arrow(LEFT, RIGHT, color=GREY_, stroke_width=5).scale(0.8)
            row = VGroup(before, arrow, after).arrange(RIGHT, buff=0.5)
            cap1 = T("start", 24, WHITE_).next_to(before, DOWN, buff=0.25)
            cap2 = T("after RL", 24, GOLD_).next_to(after, DOWN, buff=0.25)
            block = VGroup(lbl, row, cap1, cap2)
            lbl.next_to(row, UP, buff=0.5)
            block.move_to([0, 0.3, 0])
            self.cue(vo, 0.25, FadeIn(lbl), FadeIn(before), FadeIn(cap1))
            self.at_word(vo, "score went up", GrowArrow(arrow), FadeIn(after, shift=UP * 0.3),
                         FadeIn(cap2), run_time=0.8)
        # line 1: but on this patch it finds fewer nuclei
        with self.say(1) as vo:
            self.play(block.animate.scale(0.5).move_to([4.6, 2.55, 0]), run_time=0.7)
            left = CropView("A", 3.5, (-3.2, -0.15))
            right = CropView("A", 3.5, (3.2, -0.15))
            l_lab = T("before RL", 28, WHITE_).next_to(left.frame, UP, buff=0.18)
            r_lab = T("after RL", 28, GOLD_).next_to(right.frame, UP, buff=0.18)
            self.play(FadeIn(left.group()), FadeIn(l_lab), run_time=0.6)
            self.play(FadeIn(right.group()), FadeIn(r_lab), run_time=0.6)
        # line 2: before — four boxes: 2 hits, 2 false alarms; crop PQ 0.280 (B9)
        g0 = A["greedy"]["start"]
        g1 = A["greedy"]["rl_price025_s42"]
        with self.say(2) as vo:
            bx0 = answer_boxes(left, g0, by_kind=False)
            self.cue(vo, 0.12, LaggedStart(*[Create(b) for b in bx0], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("Two land")
            self.play(*[b.animate.set_stroke(KIND_COLOUR[o["kind"]])
                        for b, o in zip(bx0, g0["objects"])], run_time=0.6)
            leg = VGroup(tag("2 hits", GREEN_), tag("2 false alarms", RED_)).arrange(RIGHT, buff=0.2)
            leg.next_to(left.frame, DOWN, buff=0.2)
            self.play(FadeIn(leg), run_time=0.4)
            s0 = T("patch score 0.280", 26, TEAL_).next_to(leg, DOWN, buff=0.14)
            self.at_word(vo, "0.280", FadeIn(s0))
        # line 3: after — one false alarm gone, score 0.351
        with self.say(3) as vo:
            bx1 = answer_boxes(right, g1, by_kind=False)
            self.cue(vo, 0.08, LaggedStart(*[Create(b) for b in bx1], lag_ratio=0.3), run_time=1.0)
            self.play(*[b.animate.set_stroke(KIND_COLOUR[o["kind"]])
                        for b, o in zip(bx1, g1["objects"])], run_time=0.5)
            leg1 = VGroup(tag("2 hits", GREEN_), tag("1 false alarm", RED_)).arrange(RIGHT, buff=0.2)
            leg1.next_to(right.frame, DOWN, buff=0.2)
            self.play(FadeIn(leg1), run_time=0.4)
            s1 = T("patch score 0.351  ▲", 26, TEAL_).next_to(leg1, DOWN, buff=0.14)
            self.at_word(vo, "0.351", FadeIn(s1))
        # line 4: sixteen tries before (B7: 10, 15, 4, 1, 1 -> 5 of 5)
        k0 = A["answers_k16"]["start"]
        k1 = A["answers_k16"]["rl_price025_s42"]
        with self.say(4) as vo:
            self.play(FadeOut(bx0), FadeOut(bx1), FadeOut(leg), FadeOut(leg1), FadeOut(s0),
                      FadeOut(s1), run_time=0.4)
            ol0, ol1 = left.outlines(width=2.5), right.outlines(width=2.5)
            self.play(Create(ol0), Create(ol1), run_time=0.8)
            vo.wait_until("try sixteen")
            cloud0 = VGroup()
            for ans in k0["answers"]:
                if ans.get("valid") and ans.get("objects"):
                    cloud0.add(answer_boxes(left, ans, by_kind=False, width=2, opacity=0.35))
            self.play(LaggedStart(*[FadeIn(c) for c in cloud0], lag_ratio=0.25), run_time=2.4)
            badges0 = self.badges(left, k0["hit_counts_per_nucleus"])
            self.play(LaggedStart(*[FadeIn(b, scale=1.3) for b in badges0], lag_ratio=0.2),
                      run_time=1.0)
            cov0 = T("found by some try: 5 of 5", 26, PURPLE_).next_to(left.frame, DOWN, buff=0.25)
            self.play(FadeIn(cov0), run_time=0.4)
        # line 5: after — 16, 16, 0, 4, 0 -> 3 of 5 (B8)
        with self.say(5) as vo:
            cloud1 = VGroup()
            for ans in k1["answers"]:
                if ans.get("valid") and ans.get("objects"):
                    cloud1.add(answer_boxes(right, ans, by_kind=False, width=2, opacity=0.35))
            self.cue(vo, 0.03, LaggedStart(*[FadeIn(c) for c in cloud1], lag_ratio=0.25),
                     run_time=2.2)
            badges1 = self.badges(right, k1["hit_counts_per_nucleus"])
            self.play(LaggedStart(*[FadeIn(b, scale=1.3) for b in badges1], lag_ratio=0.2),
                      run_time=0.9)
            lost = VGroup(*[Circle(radius=0.5, color=RED_, stroke_width=4).move_to(right.centre_of(i))
                            for i, n in enumerate(k1["hit_counts_per_nucleus"]) if n == 0])
            self.play(Create(lost), run_time=0.6)
            cov1 = T("found by some try: 3 of 5", 26, PURPLE_).next_to(right.frame, DOWN, buff=0.25)
            self.at_word(vo, "three of five", FadeIn(cov1))
        # line 6: ponder
        with self.say(6) as vo:
            dim = [m for m in self.mobjects]
            card = ponder("Score up, fewer nuclei found. How?", y=-0.3)
            self.cue(vo, 0.15, *[m.animate.set_opacity(0.15) for m in dim if hasattr(m, "set_opacity")],
                     FadeIn(card, shift=UP * 0.1), run_time=0.6)
        self.wait(1.2)
        self.finish()

    def badges(self, view, counts):
        g = VGroup()
        for i, n in enumerate(counts):
            col = PURPLE_ if n > 0 else RED_
            b = tag(str(n), col, size=20)
            c = view.centre_of(i)
            # keep the badge inside the crop frame
            half = view.side / 2 - 0.3
            x = np.clip(c[0], view.c[0] - half, view.c[0] + half)
            y = np.clip(c[1], view.c[1] - half, view.c[1] + half)
            g.add(b.move_to([x, y, 0]))
        return g
