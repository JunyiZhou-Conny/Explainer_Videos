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


def _display_image_mobject(self, image_mobject, pixel_array):
    """Manim 0.19's Camera.display_image_mobject builds its canvas with
    Image.fromarray(np.zeros((h, w)), mode="RGBA"), which Pillow >= 12 rejects. Same
    drawing, with the canvas made by Image.new. Episode-local; real crops only use it."""
    from scipy.spatial.distance import pdist
    from manim.utils.space_ops import angle_of_vector
    ul, ur, dl, _ = self.points_to_pixel_coords(image_mobject, image_mobject.points)
    right_vect, down_vect = ur - ul, dl - ul
    center = ul + (right_vect + down_vect) / 2
    sub = Image.fromarray(np.asarray(image_mobject.get_pixel_array(), dtype=np.uint8))
    sub = sub.convert("RGBA").resize((max(int(pdist([ul, ur]).item()), 1),
                                      max(int(pdist([ul, dl]).item()), 1)),
                                     resample=image_mobject.resampling_algorithm)
    full = Image.new("RGBA", (self.pixel_width, self.pixel_height), (0, 0, 0, 0))
    corner = (center - np.array(sub.size) / 2).astype(int)
    full.paste(sub, box=(corner[0], corner[1], corner[0] + sub.size[0], corner[1] + sub.size[1]))
    self.overlay_PIL_image(pixel_array, full)


Camera.display_image_mobject = _display_image_mobject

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
        img = Image.open(ASSETS / f"crop_{key}.png").convert("RGB").resize((512, 512), Image.LANCZOS).convert("RGBA")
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

    def veil(self, opacity=0.82):
        """Dim everything under a ponder card (images do not fade cleanly with set_opacity)."""
        return Rectangle(width=16, height=9, stroke_width=0, fill_color=BG, fill_opacity=opacity)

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
            self.play(block.animate.scale(0.5).move_to([4.9, 3.05, 0]), run_time=0.7)
            left = CropView("A", 3.4, (-3.2, 0.3))
            right = CropView("A", 3.4, (3.2, 0.3))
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
            leg.next_to(left.frame, DOWN, buff=0.18)
            self.play(FadeIn(leg), run_time=0.4)
            s0 = T("patch score 0.280", 26, TEAL_).next_to(leg, DOWN, buff=0.12)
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
            card = ponder("Score up, fewer nuclei found. How?", y=0.0)
            self.cue(vo, 0.15, FadeIn(self.veil()), FadeIn(card, shift=UP * 0.1), run_time=0.6)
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


# ================================================================== chapter 2
class S02(EpisodeScene):
    def construct(self):
        self.header()
        C = CropView("C", 4.5, (-3.4, -0.1))
        with self.say(0) as vo:
            self.cue(vo, 0.05, FadeIn(C.group()), run_time=0.8)
            info = VGroup(T("a thin slice of tissue", 28), T("stained · 40× magnification", 28, GREY_),
                          T("H&E stain", 40, WHITE_, bold=True)).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
            info.move_to([2.3, 1.2, 0])
            self.play(FadeIn(info[0]), FadeIn(info[1]), run_time=0.6)
            self.at_word(vo, "called H and E", FadeIn(info[2], shift=UP * 0.1))
        with self.say(1) as vo:
            sw_h = Square(0.55, fill_color="#5B2C83", fill_opacity=1, stroke_width=0)
            sw_e = Square(0.55, fill_color="#E99AC4", fill_opacity=1, stroke_width=0)
            r1 = VGroup(sw_h, T("Hematoxylin → nuclei: dark purple", 26)).arrange(RIGHT, buff=0.3)
            r2 = VGroup(sw_e, T("Eosin → most of the rest, pink", 26)).arrange(RIGHT, buff=0.3)
            rows = VGroup(r1, r2).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(info, DOWN, buff=0.5,
                                                                                     aligned_edge=LEFT)
            self.cue(vo, 0.02, FadeIn(r1, shift=RIGHT * 0.2))
            self.at_word(vo, "Eosin", FadeIn(r2, shift=RIGHT * 0.2))
        with self.say(2) as vo:
            outl = [C.outline(i, width=3.5) for i in range(len(C.data["gt"]))]
            count = T("0", 44, YELLOW_, bold=True)
            cl = VGroup(count, T("nuclei, outlined by annotators", 26, YELLOW_)).arrange(RIGHT, buff=0.25)
            self.cue(vo, 0.3, FadeOut(info[:2]), FadeOut(rows), run_time=0.4)
            cl.next_to(info[2], DOWN, buff=0.5, aligned_edge=LEFT)
            vo.wait_until("This patch")
            self.add(cl)
            for i, o in enumerate(outl):
                new = T(str(i + 1), 44, YELLOW_, bold=True).move_to(count)
                self.play(Create(o), Transform(count, new), run_time=0.45)
        with self.say(3) as vo:
            job = VGroup(T("The job:", 30, WHITE_, bold=True),
                         T("1. find every nucleus", 28), T("2. trace its exact outline", 28)
                         ).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
            job.next_to(cl, DOWN, buff=0.55, aligned_edge=LEFT)
            self.cue(vo, 0.05, FadeIn(job[0]), FadeIn(job[1]), run_time=0.4)
            self.at_word(vo, "trace", FadeIn(job[2]), *[o.animate.set_stroke(width=6) for o in outl],
                         run_time=0.5)
            self.play(*[o.animate.set_stroke(width=3.5) for o in outl], run_time=0.4)
        # dataset funnel (A1-A5)
        with self.say(4) as vo:
            crop_small = Group(C.image, C.frame, *outl)
            self.cue(vo, 0.02, FadeOut(info[2]), FadeOut(cl), FadeOut(job),
                     crop_small.animate.scale(0.55).move_to([-5.0, 0.6, 0]), run_time=0.7)
            src = T("MoNuSeg", 34, WHITE_, bold=True).move_to([-1.2, 1.9, 0])
            imgs30 = VGroup(*[Square(0.32, stroke_color=GREY_, stroke_width=1.5, fill_color="#B9799E",
                                     fill_opacity=0.5) for _ in range(30)]).arrange_in_grid(3, 10, buff=0.08)
            imgs30.move_to([2.4, 1.9, 0])
            lab30 = T("30 official training images", 24, GREY_).next_to(imgs30, DOWN, buff=0.15)
            self.play(FadeIn(src), LaggedStart(*[FadeIn(s) for s in imgs30], lag_ratio=0.03),
                      FadeIn(lab30), run_time=1.0)
            vo.wait_until("twenty-three")
            out7 = [imgs30[i] for i in (4, 9, 13, 18, 22, 26, 29)]
            self.play(*[s.animate.set_opacity(0.12) for s in out7], run_time=0.5)
            lab23 = T("23 used (5 annotation defects, 2 without a usable crop)", 22, WHITE_
                      ).next_to(imgs30, DOWN, buff=0.15)
            self.play(Transform(lab30, lab23), run_time=0.4)
        with self.say(5) as vo:
            tr = VGroup(*[Square(0.13, stroke_width=0, fill_color=GREY_, fill_opacity=0.7)
                          for _ in range(256)]).arrange_in_grid(8, 32, buff=0.04)
            va = VGroup(*[Square(0.13, stroke_width=0, fill_color=TEAL_, fill_opacity=0.9)
                          for _ in range(64)]).arrange_in_grid(8, 8, buff=0.04)
            tr.move_to([0.2, -0.45, 0]); va.move_to([4.6, -0.45, 0])
            ltr = T("256 training crops", 24, GREY_).next_to(tr, DOWN, buff=0.15)
            lva = T("64 validation crops", 24, TEAL_).next_to(va, DOWN, buff=0.15)
            px = T("each 128 × 128 px", 24, WHITE_).move_to([-5.0, -1.1, 0])
            self.cue(vo, 0.05, FadeIn(px), run_time=0.4)
            self.at_word(vo, "256", LaggedStart(*[FadeIn(s) for s in tr], lag_ratio=0.002), FadeIn(ltr),
                         run_time=0.9)
            self.at_word(vo, "64 for", LaggedStart(*[FadeIn(s) for s in va], lag_ratio=0.01), FadeIn(lva),
                         run_time=0.7)
        with self.say(6) as vo:
            big = VGroup(T("384", 60, YELLOW_, bold=True), T("nuclei in the validation crops", 26)
                         ).arrange(RIGHT, buff=0.3)
            pts = VGroup(T("4 held-out patients · never in training", 24, GREY_),
                         T("official test set: sealed", 24, RED_)).arrange(DOWN, buff=0.15)
            blk = VGroup(big, pts).arrange(DOWN, buff=0.25).move_to([2.4, -2.0, 0])
            self.play(FadeOut(tr), FadeOut(ltr), run_time=0.3)
            self.play(va.animate.move_to([-1.5, -0.45, 0]), lva.animate.next_to([-1.5, -1.15, 0], DOWN, buff=0.0),
                      run_time=0.5)
            blk.move_to([3.0, -0.6, 0])
            self.play(FadeIn(big, shift=UP * 0.2), run_time=0.5)
            self.at_word(vo, "four patients", FadeIn(pts[0]))
            self.at_word(vo, "test set", FadeIn(pts[1]))
        self.finish()


class S03(EpisodeScene):
    def construct(self):
        self.header()
        B = CropView("B", 3.4, (-4.3, -0.55))
        demo = B.data["pointer_tracer_demo"]["objects"][0]

        def unit(name, sub, color, x):
            r = RoundedRectangle(corner_radius=0.15, width=3.9, height=1.2, stroke_color=color,
                                 stroke_width=3, fill_color=BG, fill_opacity=1).move_to([x, 0.95, 0])
            g = VGroup(T(name, 30, color, bold=True), T(sub, 19, GREY_)).arrange(DOWN, buff=0.1)
            return VGroup(r, g.move_to(r))

        pointer = unit("pointer", "Qwen3.5-9B · vision-language", BLUE_, 0.3)
        tracer = unit("tracer", "SAM 2.1 tiny · segmentation", TEAL_, 4.85)
        link = Arrow(pointer.get_right(), tracer.get_left(), color=GREY_, buff=0.1, stroke_width=4)
        with self.say(0) as vo:
            self.cue(vo, 0.1, FadeIn(B.group()), FadeIn(pointer), run_time=0.6)
            self.play(GrowArrow(link), FadeIn(tracer), run_time=0.6)
        with self.say(1) as vo:
            a1 = Arrow(B.frame.get_right() + UP * 1.0, pointer.get_left(), color=GREY_, buff=0.1,
                       stroke_width=3)
            self.cue(vo, 0.3, GrowArrow(a1), Indicate(pointer, color=BLUE_, scale_factor=1.05),
                     run_time=0.8)
            txt = M('{"box": [x0, y0, x1, y1],\n "point": [x, y]}', 24, BLUE_)
            txt.move_to([0.3, -0.45, 0])
            self.at_word(vo, "writes text", Write(txt), run_time=1.0)
        with self.say(2) as vo:
            grid = VGroup()
            for v in (0, 250, 500, 750, 1000):
                x = B.p(v * 128 / 1000, 0)[0]
                grid.add(Line(B.p(v * 128 / 1000, 0), B.p(v * 128 / 1000, 128), color=WHITE_,
                              stroke_width=1, stroke_opacity=0.35))
                grid.add(Line(B.p(0, v * 128 / 1000), B.p(128, v * 128 / 1000), color=WHITE_,
                              stroke_width=1, stroke_opacity=0.35))
            ticks = VGroup(*[at(T(str(v), 16, GREY_), B.p(v * 128 / 1000, 0)[0], B.frame.get_top()[1] + 0.2)
                             for v in (0, 500, 1000)])
            self.cue(vo, 0.25, Create(grid), FadeIn(ticks), run_time=0.8)
            bx = B.box(demo["box_px"], BLUE_, 4)
            pt = B.dot(demo["point_px"], WHITE_, 0.07)
            self.at_word(vo, "a box", Create(bx), run_time=0.5)
            self.at_word(vo, "a point", FadeIn(pt, scale=2), run_time=0.4)
            lim = T("at most 8 objects per answer", 24, GREY_).move_to([0.3, -1.35, 0])
            self.at_word(vo, "At most", FadeIn(lim))
        with self.say(3) as vo:
            self.cue(vo, 0.15, Indicate(tracer, color=TEAL_, scale_factor=1.05), run_time=0.7)
            sam = B.poly(demo["sam_outline_px"], TEAL_, 4)
            vo.wait_until("Here is one")
            self.play(Indicate(bx, color=BLUE_), Indicate(pt), run_time=0.6)
            self.at_word(vo, "the outline SAM", Create(sam), run_time=1.2)
            real = T("real box + point → real SAM outline", 22, TEAL_).next_to(B.frame, DOWN, buff=0.12)
            self.play(FadeIn(real), run_time=0.4)
        with self.say(4) as vo:
            lock = VGroup(T("frozen", 24, TEAL_, bold=True), T("0 trainable parameters", 20, GREY_)
                          ).arrange(DOWN, buff=0.06).next_to(tracer, DOWN, buff=0.25)
            self.cue(vo, 0.05, FadeIn(lock, shift=DOWN * 0.1), tracer[0].animate.set_stroke(opacity=0.5))
            lora = VGroup(T("trained: LoRA, rank 16", 24, GOLD_, bold=True),
                          T("on the language layers only", 20, GREY_)).arrange(DOWN, buff=0.06)
            lora.next_to(pointer, UP, buff=0.2)
            self.at_word(vo, "Only a small", FadeIn(lora, shift=DOWN * 0.1),
                         pointer[0].animate.set_stroke(GOLD_, width=5))
        with self.say(5) as vo:
            msg = T("every gain = the pointer pointing better", 30, GOLD_)
            msg.move_to([2.4, -2.15, 0])
            self.cue(vo, 0.1, FadeOut(lim), FadeIn(msg, shift=UP * 0.1))
        # grid ponder (A6): 500..600 on the 0-1000 grid -> 64..76.8 px
        with self.say(6) as vo:
            self.cue(vo, 0.02, *[FadeOut(m) for m in (txt, msg, a1, lock, lora, real)], run_time=0.4)
            nl = Line([-0.6, -0.5, 0], [5.8, -0.5, 0], color=GREY_, stroke_width=3)
            def nx(v):  # grid value -> x on the number line
                return -0.6 + 6.4 * v / 1000
            tk = VGroup(*[VGroup(Line([nx(v), -0.6, 0], [nx(v), -0.4, 0], color=GREY_),
                                 at(T(str(v), 20, GREY_), nx(v) + (0.12 if v == 600 else -0.12 if v == 500 else 0), -0.2))
                          for v in (0, 500, 600, 1000)])
            seg = Line([nx(500), -0.5, 0], [nx(600), -0.5, 0], color=BLUE_, stroke_width=10)
            lab = T("on the 0–1000 grid", 22, GREY_).move_to([2.6, 0.08, 0])
            self.play(Create(nl), FadeIn(tk), FadeIn(lab), run_time=0.6)
            self.at_word(vo, "from 500", Create(seg), run_time=0.5)
            q = ponder("Where is 500 → 600 on a 128-pixel patch?", y=-1.65, width=7.2).shift(RIGHT * 2.6)
            self.at_word(vo, "Where is", FadeIn(q, shift=UP * 0.1), run_time=0.5)
        self.wait(1.0)
        with self.say(7) as vo:
            pl = Line([-0.6, -1.3, 0], [5.8, -1.3, 0], color=GREY_, stroke_width=3)
            ptk = VGroup(*[VGroup(Line([nx(v), -1.4, 0], [nx(v), -1.2, 0], color=GREY_),
                                  at(T(lbl, 20, WHITE_), nx(v) + (0.18 if v == 600 else -0.12 if v == 500 else 0), -1.6))
                           for v, lbl in ((0, "0 px"), (500, "64"), (600, "76.8"), (1000, "128 px"))])
            pseg = Line([nx(500), -1.3, 0], [nx(600), -1.3, 0], color=BLUE_, stroke_width=10)
            f = T("× 128 / 1000", 26, YELLOW_).move_to([2.6, -2.2, 0])
            self.cue(vo, 0.02, FadeOut(q), run_time=0.3)
            self.play(Create(pl), FadeIn(f), run_time=0.5)
            self.play(TransformFromCopy(seg, pseg), FadeIn(ptk), run_time=0.8)
            row = B.p(0, 64)
            band = Rectangle(width=B.side * 12.8 / 128, height=B.side, stroke_width=0, fill_color=BLUE_,
                             fill_opacity=0.25).move_to(B.p(70.4, 64))
            self.at_word(vo, "pixel 64", FadeIn(band), run_time=0.5)
        self.finish()


# ================================================================== chapter 3
def _iou(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    ua = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / ua if ua > 0 else 0.0


class S04(EpisodeScene):
    def construct(self):
        self.header()
        W, H = 2.6, 2.2
        cx, cy = -2.4, -0.1
        truth = [cx - W / 2, cy - H / 2, cx + W / 2, cy + H / 2]
        dx, dy = ValueTracker(2.2), ValueTracker(0.9)

        def model_box():
            return [truth[0] + dx.get_value(), truth[1] + dy.get_value(),
                    truth[2] + dx.get_value(), truth[3] + dy.get_value()]

        def rect(b, **kw):
            return Rectangle(width=b[2] - b[0], height=b[3] - b[1], **kw).move_to(
                [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 0])

        t_box = rect(truth, stroke_color=YELLOW_, stroke_width=5)
        t_lab = T("true box", 22, YELLOW_).next_to(t_box, DOWN, buff=0.15)
        m_box = always_redraw(lambda: rect(model_box(), stroke_color=BLUE_, stroke_width=5))

        def inter():
            a, b = truth, model_box()
            x0, y0, x1, y1 = max(a[0], b[0]), max(a[1], b[1]), min(a[2], b[2]), min(a[3], b[3])
            if x1 - x0 < 0.01 or y1 - y0 < 0.01:
                return VGroup()
            return rect([x0, y0, x1, y1], stroke_width=0, fill_color=GREEN_, fill_opacity=0.45)

        shade = always_redraw(inter)
        val = always_redraw(lambda: T(f"{_iou(truth, model_box()):.2f}", 64,
                                      GREEN_ if _iou(truth, model_box()) > 0.5 else WHITE_, bold=True
                                      ).move_to([4.0, 0.0, 0]))
        with self.say(0) as vo:
            self.cue(vo, 0.3, Create(t_box), FadeIn(t_lab), run_time=0.6)
            self.play(Create(m_box), run_time=0.5)
            ml = T("model's box", 22, BLUE_).move_to([cx + 2.2, cy + H / 2 + 1.2, 0])
            self.play(FadeIn(ml), run_time=0.3)
        with self.say(1) as vo:
            frm = VGroup(T("IoU =", 34, WHITE_), T("area shared", 30, GREEN_),
                         T("÷  area either covers", 30, WHITE_)).arrange(DOWN, buff=0.18).move_to([4.0, 1.65, 0])
            self.cue(vo, 0.3, FadeIn(frm[0]), FadeIn(shade), FadeIn(frm[1]), run_time=0.6)
            self.at_word(vo, "divided", FadeIn(frm[2]), FadeIn(val), run_time=0.6)
            self.play(dx.animate.set_value(1.2), dy.animate.set_value(0.4), FadeOut(ml), run_time=1.4)
        with self.say(2) as vo:
            self.cue(vo, 0.05, dx.animate.set_value(0), dy.animate.set_value(0), run_time=1.2)
            self.at_word(vo, "don't touch", dx.animate.set_value(3.0), dy.animate.set_value(0), run_time=1.2)
        with self.say(3) as vo:
            bar = VGroup(T("hit: IoU > 0.5", 30, GREEN_, bold=True)).move_to([4.0, -1.35, 0])
            self.cue(vo, 0.05, dx.animate.set_value(0.55), dy.animate.set_value(0.2), run_time=1.4)
            self.play(FadeIn(bar), run_time=0.4)
            vo.wait_until("Each nucleus")
            dup = rect([truth[0] - 0.45, truth[1] + 0.1, truth[2] - 0.45, truth[3] + 0.1],
                       stroke_color=RED_, stroke_width=4)
            dl = T("a second box on the same nucleus: not a hit", 22, RED_).next_to(t_lab, DOWN, buff=0.15)
            self.play(Create(dup), FadeIn(dl), run_time=0.6)
        with self.say(4) as vo:
            self.cue(vo, 0.02, FadeOut(dup), FadeOut(dl), run_time=0.3)
            legend = VGroup(
                VGroup(Square(0.32, stroke_color=GREEN_, stroke_width=4), T("hit (true positive)", 24)),
                VGroup(Square(0.32, stroke_color=RED_, stroke_width=4), T("false alarm: box matches no nucleus", 24)),
                VGroup(DashedVMobject(Circle(0.17, color=GREY_, stroke_width=4), num_dashes=8),
                       T("miss: nucleus no box matched", 24))).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            for row in legend:
                row.arrange(RIGHT, buff=0.25)
            legend.arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.3, -1.9, 0])
            self.play(FadeOut(bar), FadeIn(legend[0]), run_time=0.4)
            self.at_word(vo, "false alarm", FadeIn(legend[1]))
            self.at_word(vo, "is a miss", FadeIn(legend[2]))
        self.finish()


class S05(EpisodeScene):
    def construct(self):
        self.header()
        B = CropView("B", 4.3, (-3.6, -0.15))
        ans = B.data["greedy"]["start"]
        objs = ans["objects"]
        with self.say(0) as vo:
            self.cue(vo, 0.02, FadeIn(B.group()), run_time=0.5)
            ol = B.outlines(width=3)
            self.play(Create(ol), run_time=0.7)
            gtl = T("3 true nuclei (yellow)", 22, YELLOW_).next_to(B.frame, UP, buff=0.12)
            self.play(FadeIn(gtl), run_time=0.3)
            boxes = VGroup(*[B.box(o["box_px"], BLUE_, 4) for o in objs])
            self.at_word(vo, "four boxes", LaggedStart(*[Create(b) for b in boxes], lag_ratio=0.25),
                         run_time=1.0)

        def iou_tag(i, color):
            o = objs[i]
            x0, y0, x1, y1 = o["box_px"]
            return tag(f"{o['best_iou']:.2f}", color, 20).next_to(boxes[i], UR, buff=0.04)

        rows = VGroup()
        with self.say(1) as vo:
            hits = [i for i, o in enumerate(objs) if o["kind"] == "hit"]
            self.cue(vo, 0.1, *[boxes[i].animate.set_stroke(GREEN_) for i in hits], run_time=0.5)
            self.play(*[FadeIn(iou_tag(i, GREEN_)) for i in hits], run_time=0.4)
            r = T("2 hits · IoU 0.69, 0.65", 28, GREEN_)
            rows.add(r)
            self.play(FadeIn(r.move_to([2.4, 1.8, 0]).align_to([0.4, 0, 0], LEFT)), run_time=0.4)
        with self.say(2) as vo:
            fa = [i for i, o in enumerate(objs) if o["kind"] == "no_nucleus"][0]
            self.cue(vo, 0.15, boxes[fa].animate.set_stroke(RED_), run_time=0.5)
            self.at_word(vo, "zero", FadeIn(iou_tag(fa, RED_)), run_time=0.4)
            r = T("1 false alarm · IoU 0.00", 28, RED_).next_to(rows, DOWN, aligned_edge=LEFT, buff=0.25)
            rows.add(r)
            self.play(FadeIn(r), run_time=0.4)
        with self.say(3) as vo:
            nm = [i for i, o in enumerate(objs) if o["kind"] == "near_miss"][0]
            g = objs[nm]["best_gt"]
            self.cue(vo, 0.1, Indicate(boxes[nm], color=ORANGE_), run_time=0.7)
            self.at_word(vo, "0.41", boxes[nm].animate.set_stroke(ORANGE_), FadeIn(iou_tag(nm, ORANGE_)),
                         run_time=0.5)
            self.play(Indicate(ol[g], color=YELLOW_, scale_factor=1.15), run_time=0.7)
            r = T("1 near-miss · IoU 0.41 < 0.5", 28, ORANGE_).next_to(rows, DOWN, aligned_edge=LEFT, buff=0.25)
            rows.add(r)
            self.at_word(vo, "near-miss", FadeIn(r))
        with self.say(4) as vo:
            q = ponder("How many times is\na near-miss punished?", width=5.8).move_to([3.4, -1.15, 0])
            self.cue(vo, 0.05, FadeIn(q, shift=UP * 0.1), run_time=0.5)
        self.wait(1.2)
        with self.say(5) as vo:
            self.cue(vo, 0.0, FadeOut(q), run_time=0.3)
            tw = VGroup(T("Twice:", 30, ORANGE_, bold=True),
                        T("① the box counts as a false alarm", 25),
                        T("② its nucleus still counts as a miss", 25)).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            tw.next_to(rows, DOWN, aligned_edge=LEFT, buff=0.45)
            self.play(FadeIn(tw[0]), run_time=0.3)
            self.at_word(vo, "The box", FadeIn(tw[1]), boxes[nm].animate.set_stroke(RED_), run_time=0.4)
            miss = DashedVMobject(Circle(radius=0.55, color=GREY_, stroke_width=5), num_dashes=12
                                  ).move_to(B.centre_of(g))
            self.at_word(vo, "nucleus underneath", FadeIn(tw[2]), Create(miss), run_time=0.5)
        with self.say(6) as vo:
            self.cue(vo, 0.02, FadeOut(tw), FadeOut(rows), run_time=0.3)
            tally = VGroup(tag("2 hits", GREEN_, 26), tag("2 false alarms", RED_, 26), tag("1 miss", GREY_, 26)
                           ).arrange(RIGHT, buff=0.25).move_to([3.1, 1.2, 0])
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.1) for t in tally], lag_ratio=0.3), run_time=0.9)
            sam = VGroup(T("scored with SAM's outlines:", 24, GREY_),
                         T("TP 2 · FP 2 · FN 1  (same counts)", 26, TEAL_),
                         T("this crop's PQ: 0.415", 22, GREY_)).arrange(DOWN, buff=0.15).move_to([3.1, -0.3, 0])
            self.at_word(vo, "Scored with", FadeIn(sam), run_time=0.6)
        self.finish()


def _demo_image(side):
    img = Image.open(ASSETS / "demo_whole_overlay.jpg").convert("RGB").resize((800, 800), Image.LANCZOS)
    im = ImageMobject(np.array(img.convert("RGBA")))
    im.height = side
    return im


class S06(EpisodeScene):
    def construct(self):
        self.header()
        PQ = T("PQ", 60, TEAL_, bold=True)
        eq = T("=", 54)
        SQ = T("SQ", 54, PURPLE_, bold=True)
        x = T("×", 54)
        DQ = T("DQ", 54, GREEN_, bold=True)
        top = VGroup(PQ, eq, SQ, x, DQ).arrange(RIGHT, buff=0.3).move_to([0, 1.7, 0])
        with self.say(0) as vo:
            name = T("panoptic quality", 30, GREY_).next_to(PQ, DOWN, buff=0.15)
            self.cue(vo, 0.45, FadeIn(PQ, scale=1.2), FadeIn(name), run_time=0.6)
            puz = T("(the score in our puzzle)", 24, GREY_).next_to(name, DOWN, buff=0.1)
            self.at_word(vo, "That was", FadeIn(puz))
        with self.say(1) as vo:
            self.cue(vo, 0.05, FadeOut(name), FadeOut(puz), FadeIn(VGroup(eq, SQ, x)), FadeIn(DQ), run_time=0.6)
            dq_q = T("DQ: did you find the right things?", 28, GREEN_).move_to([0, 0.6, 0])
            self.at_word(vo, "Detection", FadeIn(dq_q), Indicate(DQ, color=GREEN_), run_time=0.6)
        with self.say(2) as vo:
            num = T("hits", 32, GREEN_)
            den = VGroup(T("hits", 32, GREEN_), T("+ ½ false alarms", 32, RED_), T("+ ½ misses", 32, GREY_)
                         ).arrange(RIGHT, buff=0.2)
            ln = Line(LEFT, RIGHT, color=WHITE_).set_width(den.width + 0.2)
            frac = VGroup(num, ln, den).arrange(DOWN, buff=0.15)
            dqf = VGroup(T("DQ =", 32, GREEN_), frac).arrange(RIGHT, buff=0.3).move_to([0, -0.6, 0])
            self.cue(vo, 0.05, FadeIn(dqf[0]), FadeIn(num), Create(ln), run_time=0.5)
            self.at_word(vo, "plus half the false", FadeIn(den[0]), FadeIn(den[1]), run_time=0.4)
            self.at_word(vo, "half the misses", FadeIn(den[2]), run_time=0.4)
        with self.say(3) as vo:
            sq_q = T("SQ: how good are the outlines of the hits?", 28, PURPLE_).move_to([0, 0.6, 0])
            self.cue(vo, 0.05, FadeOut(dq_q), FadeIn(sq_q), Indicate(SQ, color=PURPLE_), run_time=0.6)
            sqf = T("SQ = average IoU of the matched pairs", 30, PURPLE_).move_to([0, -1.9, 0])
            self.at_word(vo, "average overlap", FadeIn(sqf))
        # the whole-image demo (B1-B4)
        with self.say(4) as vo:
            img = _demo_image(4.5).move_to([-4.2, -0.3, 0])
            self.cue(vo, 0.02, FadeOut(sq_q), FadeOut(dqf), FadeOut(sqf),
                     top.animate.scale(0.7).move_to([3.0, 2.3, 0]), run_time=0.6)
            cap = T("one whole validation image · 1000 × 1000 px", 18, GREY_, width=4.5).next_to(img, UP, buff=0.1)
            self.play(FadeIn(img), FadeIn(cap), run_time=0.8)
            c1 = VGroup(T("313", 44, BLUE_, bold=True), T("outlines drawn", 26, BLUE_)).arrange(RIGHT, buff=0.2)
            c2 = VGroup(T("359", 44, YELLOW_, bold=True), T("nuclei in the reference", 26, YELLOW_)
                        ).arrange(RIGHT, buff=0.2)
            cnt = VGroup(c1, c2).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([2.6, 1.0, 0])
            self.at_word(vo, "313", FadeIn(c1))
            self.at_word(vo, "359", FadeIn(c2))
        with self.say(5) as vo:
            t3 = VGroup(tag("283 hits", GREEN_, 26), tag("30 false alarms", RED_, 26), tag("76 misses", GREY_, 26)
                        ).arrange(RIGHT, buff=0.2).move_to([2.6, -0.1, 0])
            self.cue(vo, 0.03, LaggedStart(*[FadeIn(t) for t in t3], lag_ratio=0.35), run_time=1.2)
            dqn = T("DQ = 283 / (283 + 15 + 38) = 283 / 336 = 0.842", 28, GREEN_).move_to([2.6, -0.95, 0])
            self.at_word(vo, "DQ is", Write(dqn), run_time=1.2)
        with self.say(6) as vo:
            sqn = T("SQ = 0.732", 28, PURPLE_).move_to([2.6, -1.55, 0])
            self.cue(vo, 0.05, FadeIn(sqn), run_time=0.5)
            pqn = T("PQ = 0.732 × 0.842 = 0.616", 34, TEAL_, bold=True).move_to([2.6, -2.2, 0])
            self.at_word(vo, "Multiply", FadeIn(pqn, scale=1.1), run_time=0.6)
            gpu = T("whole image: 118 s on one H200 GPU", 20, GREY_).next_to(img, DOWN, buff=0.08)
            self.play(FadeIn(gpu), run_time=0.4)
        with self.say(7) as vo:
            self.cue(vo, 0.02, *[FadeOut(m) for m in (img, cap, c1, c2, t3, dqn, sqn, gpu)],
                     pqn.animate.move_to([0, 1.2, 0]), run_time=0.6)
            grid = VGroup(*[Square(0.26, stroke_width=0, fill_color=TEAL_, fill_opacity=0.85)
                            for _ in range(64)]).arrange_in_grid(4, 16, buff=0.06).move_to([0, -0.2, 0])
            gl = T("from here on: PQ = average over the 64 validation patches", 26).next_to(grid, DOWN, buff=0.25)
            g2 = T("one greedy answer per patch (no randomness)", 24, GREY_).next_to(gl, DOWN, buff=0.12)
            self.play(FadeOut(pqn), LaggedStart(*[FadeIn(s) for s in grid], lag_ratio=0.01), FadeIn(gl),
                      run_time=0.9)
            self.at_word(vo, "greedy", FadeIn(g2))
        self.finish()


class S07(EpisodeScene):
    def construct(self):
        self.header()
        A = CropView("A", 4.0, (-3.9, -0.2))
        k0 = A.data["answers_k16"]["start"]
        n = len(A.data["gt"])
        with self.say(0) as vo:
            self.cue(vo, 0.1, FadeIn(A.group()), run_time=0.5)
            ol = A.outlines(width=2.5)
            self.play(Create(ol), run_time=0.6)
            q = T("What can the model find at all?", 30, PURPLE_).move_to([2.6, 2.0, 0])
            self.at_word(vo, "what can", FadeIn(q))
        counts = [0] * n
        labels = VGroup(*[tag("0", GREY_, 20).move_to(self._badge_pos(A, i)) for i in range(n)])
        with self.say(1) as vo:
            tl = T("16 tries · temperature 1", 26, WHITE_).next_to(A.frame, DOWN, buff=0.15)
            self.cue(vo, 0.05, FadeIn(tl), FadeIn(labels), run_time=0.4)
            self.try_lbl = T("try 0 / 16", 24, GREY_).next_to(A.frame, UP, buff=0.12)
            self.add(self.try_lbl)
            self.play_tries(A, k0["answers"][:6], counts, labels, 0, 0.45)
        with self.say(2) as vo:
            self.play_tries(A, k0["answers"][6:], counts, labels, 6, 0.32)
            assert counts == k0["hit_counts_per_nucleus"], (counts, k0["hit_counts_per_nucleus"])
            self.at_word(vo, "Even the rare", *[Indicate(labels[i], color=PURPLE_) for i in range(n)
                                                if counts[i] == 1], run_time=0.6)
        with self.say(3) as vo:
            self.cue(vo, 0.1, *[o.animate.set_stroke(PURPLE_, width=4) for o in ol], run_time=0.6)
            cv = T("covered: 5 of 5", 28, PURPLE_).next_to(tl, DOWN, buff=0.1)
            self.play(FadeOut(tl), FadeIn(cv.next_to(A.frame, DOWN, buff=0.15)), run_time=0.4)
            df = VGroup(T("coverage =", 28, PURPLE_), T("covered nuclei / 384", 28, WHITE_)).arrange(RIGHT, buff=0.2)
            df.move_to([2.6, 1.3, 0])
            self.at_word(vo, "Coverage is", FadeIn(df))
        # coverage vs tries (B10, B11)
        pl = Plot(1, 16, 0.4, 0.8, origin=(-0.1, -1.95), size=(5.6, 2.6), log_x=True,
                  xticks=(1, 2, 4, 8, 16), yticks=(0.4, 0.6, 0.8), xlabel="tries", ylabel="")
        vals = [(1, 0.428), (2, 0.558), (4, 0.660), (8, 0.731), (16, 0.789)]
        with self.say(4) as vo:
            self.cue(vo, 0.05, Create(pl.axes), run_time=0.6)
            d1 = Dot(pl.p(1, 0.428), color=PURPLE_, radius=0.08)
            l1 = T("42.8%", 22, PURPLE_).next_to(d1, UP, buff=0.1)
            self.at_word(vo, "42.8", FadeIn(d1, scale=2), FadeIn(l1))
            qq = T("16 tries: ?", 30, YELLOW_).move_to(pl.p(16, 0.8) + LEFT * 0.4 + UP * 0.1)
            self.at_word(vo, "What do you", FadeIn(qq))
        self.wait(1.0)
        with self.say(5) as vo:
            dots = VGroup(*[Dot(pl.p(k, v), color=PURPLE_, radius=0.08) for k, v in vals])
            path = VMobject(color=PURPLE_, stroke_width=4).set_points_as_corners([pl.p(k, v) for k, v in vals])
            self.cue(vo, 0.02, FadeOut(qq), run_time=0.2)
            self.play(Create(path), LaggedStart(*[FadeIn(d) for d in dots[1:]], lag_ratio=0.3), run_time=1.6)
            labs = VGroup(*[T(f"{v * 100:.1f}%", 20, PURPLE_).next_to(dots[i], UP, buff=0.1)
                            for i, (k, v) in enumerate(vals) if k in (2, 8)])
            self.play(FadeIn(labs), run_time=0.4)
            fin = T("78.9% = 303 of 384", 26, PURPLE_, bold=True).next_to(dots[-1], LEFT, buff=0.2).shift(DOWN * 0.45)
            self.at_word(vo, "sixteen find", FadeIn(fin), run_time=0.5)
        with self.say(6) as vo:
            self.cue(vo, 0.02, *[FadeOut(m) for m in self.mobjects if m not in self.title_group], run_time=0.4)
            c1 = VGroup(T("PQ", 40, TEAL_, bold=True), T("one greedy answer", 26), T("SAM's outlines (mask IoU)", 26)
                        ).arrange(DOWN, buff=0.2)
            c2 = VGroup(T("coverage", 40, PURPLE_, bold=True), T("16 tries at temperature 1", 26),
                        T("box overlap (box IoU)", 26)).arrange(DOWN, buff=0.2)
            fr1 = SurroundingRectangle(c1, color=TEAL_, buff=0.35, corner_radius=0.15)
            fr2 = SurroundingRectangle(c2, color=PURPLE_, buff=0.35, corner_radius=0.15)
            g1, g2 = VGroup(fr1, c1).move_to([-3.0, 0.0, 0]), VGroup(fr2, c2).move_to([3.0, 0.0, 0])
            self.play(FadeIn(g1), run_time=0.5)
            self.at_word(vo, "Coverage", FadeIn(g2), run_time=0.5)
        self.finish()

    @staticmethod
    def _badge_pos(view, i):
        c = view.centre_of(i)
        half = view.side / 2 - 0.3
        return [np.clip(c[0], view.c[0] - half, view.c[0] + half),
                np.clip(c[1], view.c[1] - half, view.c[1] + half), 0]

    def play_tries(self, A, answers, counts, labels, start, rt):
        for j, ans in enumerate(answers):
            objs = ans.get("objects") or [] if ans.get("valid") else []
            boxes = VGroup(*[A.box(o["box_px"], BLUE_, 3) for o in objs])
            hit = {o["hit_gt"] for o in objs if o.get("hit_gt") is not None}
            for g in hit:
                counts[g] += 1
            new_lbl = T(f"try {start + j + 1} / 16" + ("  (invalid answer)" if not ans.get("valid") else ""),
                        24, GREY_).move_to(self.try_lbl)
            anims = [FadeIn(boxes, run_time=rt * 0.5), Transform(self.try_lbl, new_lbl)]
            for g in hit:
                anims.append(Transform(labels[g], tag(str(counts[g]), PURPLE_, 20).move_to(labels[g])))
            self.play(*anims, run_time=rt * 0.5)
            self.play(FadeOut(boxes), run_time=rt * 0.5)


# ================================================================== chapter 4
DAYS = {"Sep 27": 0, "Oct 9": 12, "Oct 16": 19, "Oct 17": 20, "Oct 20": 23, "Nov 13": 47, "Nov 27": 61}


class Timeline:
    """Sep 27 -> Nov 27 along the top of the frame (journey.csv dates)."""
    x0, x1, y = -5.6, 6.2, 2.05

    def __init__(self):
        self.line = Line([self.x0, self.y, 0], [self.x1, self.y, 0], color=DIM, stroke_width=3)

    def x(self, day):
        return self.x0 + (self.x1 - self.x0) * day / 61

    def mark(self, label, color=WHITE_, below=False, dx=0.0):
        d = DAYS[label]
        p = np.array([self.x(d), self.y, 0])
        dot = Dot(p, radius=0.07, color=color)
        txt = T(label, 18, color).move_to(p + (DOWN if below else UP) * 0.28 + RIGHT * dx)
        return VGroup(dot, txt)


def pq_bar(plot_x, value, color, label, width=0.62, y0=-2.15, scale=4.6, size=18):
    """A vertical PQ bar (0..0.8 mapped onto `scale` units) with its value on top."""
    h = max(value / 0.8 * scale * 0.8, 0.02)
    r = Rectangle(width=width, height=h, stroke_width=0, fill_color=color, fill_opacity=0.9)
    r.move_to([plot_x, y0 + h / 2, 0])
    v = T(f"{value:.3f}", size, color).next_to(r, UP, buff=0.08)
    lab = VGroup(*[T(w, 15, GREY_) for w in label.split("\n") if w]).arrange(DOWN, buff=0.04)
    lab.next_to(r, DOWN, buff=0.1)
    return VGroup(r, v, lab)


class S08(EpisodeScene):
    def construct(self):
        self.header()
        tl = Timeline()
        with self.say(0) as vo:
            self.cue(vo, 0.3, Create(tl.line), run_time=0.8)
            m0 = tl.mark("Sep 27")
            self.at_word(vo, "September", FadeIn(m0, shift=DOWN * 0.1))
        with self.say(1) as vo:
            idea = VGroup(T("Idea 1", 26, GOLD_, bold=True),
                          T("base model  →  RL (GRPO)", 34, WHITE_),
                          T("no supervised training first", 24, GREY_)).arrange(DOWN, buff=0.2).move_to([0, 0.5, 0])
            self.cue(vo, 0.05, FadeIn(idea[0]), FadeIn(idea[1], shift=UP * 0.1), run_time=0.6)
            self.at_word(vo, "straight from", FadeIn(idea[2]))
        with self.say(2) as vo:
            m1 = tl.mark("Oct 9", GOLD_)
            self.cue(vo, 0.02, FadeIn(m1), idea.animate.scale(0.7).move_to([-4.8, 1.1, 0]), run_time=0.6)
            row = VGroup(T("PQ", 30, TEAL_, bold=True), T("0.013", 46, TEAL_), Arrow(LEFT, RIGHT, color=GREY_),
                         T("0.013", 46, TEAL_)).arrange(RIGHT, buff=0.35).move_to([1.6, 0.6, 0])
            note = T("50 GRPO steps · Qwen2.5-VL-7B · 16 pilot crops", 20, GREY_).next_to(row, DOWN, buff=0.2)
            self.at_word(vo, "0.013", FadeIn(row[:2]), run_time=0.4)
            self.play(GrowArrow(row[2]), FadeIn(row[3]), FadeIn(note), run_time=0.6)
            self.at_word(vo, "Nothing", Indicate(row[3], color=RED_), run_time=0.5)
        with self.say(3) as vo:
            m2 = tl.mark("Oct 16", GOLD_)
            self.cue(vo, 0.02, FadeIn(m2), FadeOut(row), FadeOut(note), run_time=0.5)
            ov = VGroup(T("overnight RL from base models (7B, 32B)", 24, GREY_),
                        T("best final PQ 0.046", 34, TEAL_)).arrange(DOWN, buff=0.15).move_to([1.6, 0.9, 0])
            self.play(FadeIn(ov), run_time=0.5)
            dots = VGroup(*[Dot(radius=0.06, color=DIM) for _ in range(384)]).arrange_in_grid(12, 32, buff=0.07)
            dots.move_to([1.6, -1.2, 0])
            dl = T("384 validation nuclei", 20, GREY_).next_to(dots, LEFT, buff=0.3)
            self.play(FadeIn(dots), FadeIn(dl), run_time=0.5)
            self.at_word(vo, "at most 12", *[dots[i].animate.set_color(GREEN_).scale(1.6)
                                              for i in (5, 40, 77, 101, 150, 170, 199, 230, 266, 301, 333, 370)],
                         run_time=0.6)
            ml = T("at most 12 matched", 22, GREEN_).next_to(dots, DOWN, buff=0.15)
            self.play(FadeIn(ml), run_time=0.3)
        with self.say(4) as vo:
            self.cue(vo, 0.05, FadeOut(dots), FadeOut(dl), FadeOut(ml), FadeOut(ov), FadeOut(idea), run_time=0.4)
            b1 = Rectangle(width=1.89 * 1.1, height=0.55, stroke_width=0, fill_color=BLUE_, fill_opacity=0.9)
            b2 = Rectangle(width=6.0 * 1.1, height=0.55, stroke_width=0, fill_color=YELLOW_, fill_opacity=0.9)
            l1 = T("objects written per patch: 1.02–1.89", 24, BLUE_)
            l2 = T("real nuclei per patch: 6.0 on average", 24, YELLOW_)
            g1 = VGroup(l1, b1).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            g2 = VGroup(l2, b2).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            bars = VGroup(g1, g2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([-0.6, -0.4, 0])
            self.play(FadeIn(g1), run_time=0.5)
            self.at_word(vo, "six nuclei", FadeIn(g2), run_time=0.5)
            moral = T("RL cannot reward what the model never tries", 30, GOLD_).move_to([0, -2.1, 0])
            self.at_word(vo, "RL cannot", FadeIn(moral, shift=UP * 0.1))
        self.finish()


class S09(EpisodeScene):
    def construct(self):
        self.header()
        tl = Timeline()
        self.add(tl.line, tl.mark("Sep 27"), tl.mark("Oct 9", GOLD_), tl.mark("Oct 16", GOLD_))
        ax = Line([0.3, -2.15, 0], [6.6, -2.15, 0], color=GREY_, stroke_width=2)
        xs = [0.8, 1.6, 2.6, 3.4, 4.6, 5.9]
        with self.say(0) as vo:
            C = CropView("C", 2.9, (-4.3, -0.4))
            self.cue(vo, 0.05, FadeIn(C.group()), run_time=0.5)
            gtb = VGroup(*[C.box(g["box_px"], YELLOW_, 3) for g in C.data["gt"]])
            self.at_word(vo, "true boxes", Create(gtb), run_time=0.7)
            sft = T("SFT: imitate the true boxes + points", 22, YELLOW_).next_to(C.frame, DOWN, buff=0.15)
            self.play(FadeIn(sft), FadeIn(ax), run_time=0.4)
        with self.say(1) as vo:
            m = tl.mark("Oct 17", WHITE_, below=True, dx=-0.3)
            bars = [pq_bar(xs[0], 0.038, DIM, "9B\nbase"), pq_bar(xs[1], 0.375, TEAL_, "9B\nSFT"),
                    pq_bar(xs[2], 0.158, DIM, "27B\nbase"), pq_bar(xs[3], 0.429, TEAL_, "27B\nSFT")]
            self.cue(vo, 0.05, FadeIn(m), FadeIn(bars[0]), run_time=0.4)
            self.at_word(vo, "to 0.375", GrowFromEdge(bars[1], DOWN), run_time=0.6)
            self.at_word(vo, "twenty-seven", FadeIn(bars[2]), run_time=0.4)
            self.at_word(vo, "to 0.429", GrowFromEdge(bars[3], DOWN), run_time=0.6)
            ylab = T("PQ", 22, TEAL_).move_to([0.3, 1.4, 0])
            self.play(FadeIn(ylab), run_time=0.2)
        with self.say(2) as vo:
            self.cue(vo, 0.02, FadeOut(gtb), FadeOut(sft), run_time=0.3)
            small = Group(crop_image("C", 1.6), Square(1.6, stroke_color=GREY_, stroke_width=1.5)).move_to([-5.3, 0.3, 0])
            big = Group(crop_image("C", 2.9), Square(2.9, stroke_color=GREY_, stroke_width=1.5)).move_to([-2.6, -0.35, 0])

            def grid(sq, n, color):
                s = sq.width
                g = VGroup()
                for i in range(1, n):
                    g.add(Line(sq.get_corner(UL) + RIGHT * s * i / n, sq.get_corner(DL) + RIGHT * s * i / n,
                               color=color, stroke_width=1.2))
                    g.add(Line(sq.get_corner(UL) + DOWN * s * i / n, sq.get_corner(UR) + DOWN * s * i / n,
                               color=color, stroke_width=1.2))
                return g

            self.play(FadeOut(C.group()), FadeIn(small), run_time=0.5)
            g7 = grid(small[1], 7, WHITE_)
            l7 = T("224 px: 7 × 7 tokens", 20).next_to(small, DOWN, buff=0.15)
            self.at_word(vo, "seven by seven", Create(g7), FadeIn(l7), run_time=0.6)
            g14 = grid(big[1], 14, WHITE_)
            l14 = T("448 px: 14 × 14 tokens", 20).next_to(big, DOWN, buff=0.15)
            self.at_word(vo, "fourteen", FadeIn(big), Create(g14), FadeIn(l14), run_time=0.8)
            up = T("128 px patch, enlarged", 18, GREY_).next_to(small, UP, buff=0.12)
            self.play(FadeIn(up), run_time=0.3)
        with self.say(3) as vo:
            m = tl.mark("Oct 20", WHITE_, below=True, dx=0.32)
            b5 = pq_bar(xs[4], 0.450, GREEN_, "9B SFT\n448 px")
            self.cue(vo, 0.1, FadeIn(m), GrowFromEdge(b5, DOWN), run_time=0.7)
            star = T("our strong start", 20, GREEN_, bold=True).next_to(b5[1], UP, buff=0.1)
            self.at_word(vo, "strong start", FadeIn(star))
        with self.say(4) as vo:
            b6 = pq_bar(xs[5], 0.773, YELLOW_, "ceiling\n(oracle)")
            self.cue(vo, 0.35, GrowFromEdge(b6, DOWN), run_time=0.8)
            how = VGroup(T("true boxes + points", 20, YELLOW_), T("→ frozen SAM: 372 of 384", 20, YELLOW_)
                         ).arrange(DOWN, buff=0.05).next_to(b6[1], LEFT, buff=0.15)
            self.at_word(vo, "372", FadeIn(how))
        with self.say(5) as vo:
            top45 = b5[0].get_top()[1]
            top77 = b6[0].get_top()[1]
            br = BraceBetweenPoints([6.35, top45, 0], [6.35, top77, 0], direction=RIGHT, color=GOLD_)
            self.cue(vo, 0.05, FadeOut(how), run_time=0.2)
            gl = VGroup(T("the gap is", 18, GOLD_), T("in the pointing", 20, GOLD_, bold=True)
                        ).arrange(DOWN, buff=0.04).move_to([xs[4] + 0.05, (top45 + top77) / 2 + 0.45, 0])
            dash = DashedLine([xs[4] - 0.3, top45, 0], [6.4, top45, 0], color=GOLD_, stroke_width=2)
            self.play(Create(dash), GrowFromCenter(br), FadeIn(gl), run_time=0.7)
            tracer_ok = T("the tracer is fine", 24, TEAL_).move_to([2.4, 1.45, 0])
            self.play(FadeIn(tracer_ok), run_time=0.3)
        self.finish()


class S10(EpisodeScene):
    def construct(self):
        self.header()
        rng = np.random.default_rng(7)
        heights = [0.9, 1.6, 0.5, 1.2, 2.0, 0.7, 1.4, 1.0]   # ILLUSTRATIVE (no per-try rewards in the pack)
        xs = np.linspace(-4.9, 4.9, 8)
        with self.say(0) as vo:
            g = T("GRPO", 72, GOLD_, bold=True).move_to([0, 0.4, 0])
            sub = T("group relative policy optimization", 24, GREY_).next_to(g, DOWN, buff=0.15)
            self.cue(vo, 0.4, FadeIn(g, scale=1.1), FadeIn(sub), run_time=0.6)
        cards = VGroup()
        with self.say(1) as vo:
            self.cue(vo, 0.0, FadeOut(g), FadeOut(sub), run_time=0.3)
            for i, x in enumerate(xs):
                fr = RoundedRectangle(corner_radius=0.08, width=1.05, height=1.05, stroke_color=BLUE_,
                                      stroke_width=2).move_to([x, 1.25, 0])
                bx = VGroup(*[Rectangle(width=0.18 + 0.1 * rng.random(), height=0.18 + 0.1 * rng.random(),
                                        stroke_color=BLUE_, stroke_width=2).move_to(
                    fr.get_center() + np.array([rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), 0]))
                    for _ in range(int(rng.integers(2, 6)))])
                lab = T(f"try {i + 1}", 18, GREY_).next_to(fr, UP, buff=0.08)
                cards.add(VGroup(fr, bx, lab))
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in cards], lag_ratio=0.12), run_time=1.6)
            tl = T("8 tries per training patch · temperature 1", 24).move_to([0, 2.35, 0]).shift(RIGHT * 2.2)
            self.play(FadeIn(tl), run_time=0.3)
        base = -1.9
        bars = VGroup()
        with self.say(2) as vo:
            for x, h in zip(xs, heights):
                bars.add(Rectangle(width=0.7, height=h, stroke_width=0, fill_color=GREY_, fill_opacity=0.85
                                   ).move_to([x, base + h / 2, 0]))
            self.cue(vo, 0.15, LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.1), run_time=1.2)
            rl = VGroup(T("reward: SAM's outlines vs the truth", 22), T("(illustrative heights)", 18, GREY_)
                        ).arrange(RIGHT, buff=0.25).move_to([0, 0.25, 0])
            self.play(FadeIn(rl), run_time=0.3)
        with self.say(3) as vo:
            avg = base + float(np.mean(heights))
            mean = DashedLine([xs[0] - 0.6, avg, 0], [xs[-1] + 0.6, avg, 0], color=WHITE_, stroke_width=3)
            ml = T("group average", 20).next_to(mean, RIGHT, buff=0.1).shift(LEFT * 1.6 + UP * 0.22)
            self.cue(vo, 0.05, Create(mean), FadeIn(ml), run_time=0.6)
            ups = [i for i, h in enumerate(heights) if base + h > avg]
            dns = [i for i in range(8) if i not in ups]
            arr_up = VGroup(*[Arrow([xs[i], 0.55, 0], [xs[i], 0.95, 0], color=GREEN_, buff=0, stroke_width=5)
                              for i in ups])
            arr_dn = VGroup(*[Arrow([xs[i], 0.95, 0], [xs[i], 0.55, 0], color=RED_, buff=0, stroke_width=5)
                              for i in dns])
            self.at_word(vo, "Better than", *[bars[i].animate.set_fill(GREEN_) for i in ups],
                         *[cards[i][0].animate.set_stroke(GREEN_, width=4) for i in ups], FadeIn(arr_up),
                         FadeOut(rl), run_time=0.6)
            self.at_word(vo, "Worse", *[bars[i].animate.set_fill(RED_) for i in dns],
                         *[cards[i][0].animate.set_stroke(RED_, width=3) for i in dns], FadeIn(arr_dn), run_time=0.6)
        with self.say(4) as vo:
            leash = VGroup(T("KL leash (β = 0.04) → stay near the SFT start", 22, GREY_)).move_to([0, -2.3, 0])
            self.cue(vo, 0.1, FadeIn(leash), run_time=0.5)
        with self.say(5) as vo:
            self.cue(vo, 0.02, *[FadeOut(m) for m in (arr_up, arr_dn, leash, ml)], run_time=0.3)
            zeros = VGroup(*[T("0", 26, RED_, bold=True).move_to(c[0].get_center()) for c in cards])
            nuc = T("one hard nucleus: hit in 0 of 8 tries", 24, RED_).move_to([0, 0.25, 0])
            self.play(*[c[1].animate.set_opacity(0.2) for c in cards], FadeIn(zeros), FadeIn(nuc), run_time=0.6)
            q = ponder("What can GRPO learn about it?", width=6.4).move_to([0, -1.0, 0])
            self.at_word(vo, "what can GRPO", FadeIn(self.veil(0.6)), FadeIn(q), run_time=0.5)
        self.wait(0.9)
        with self.say(6) as vo:
            ans = VGroup(T("Nothing.", 40, WHITE_, bold=True),
                         T("every try missed it the same way → no difference → no signal", 26, GREY_)
                         ).arrange(DOWN, buff=0.2)
            fr = SurroundingRectangle(ans, color=RED_, buff=0.35, corner_radius=0.15)
            blk = VGroup(fr, ans).move_to([0, -1.0, 0])
            self.cue(vo, 0.02, FadeOut(q), FadeIn(blk), run_time=0.5)
        self.finish()


class S11(EpisodeScene):
    def construct(self):
        self.header()
        RLc, SFc = GOLD_, SFTBLUE
        with self.say(0) as vo:
            st = tag("same start", WHITE_, 24).move_to([0, 1.6, 0])
            a = tag("RL (GRPO)", RLc, 26).move_to([-2.6, 0.6, 0])
            b = tag("matched SFT", SFc, 26).move_to([2.6, 0.6, 0])
            ar1 = Arrow(st.get_bottom(), a.get_top(), color=RLc, buff=0.1)
            ar2 = Arrow(st.get_bottom(), b.get_top(), color=SFc, buff=0.1)
            same = T("same number of steps", 22, GREY_).move_to([0, 0.15, 0])
            self.cue(vo, 0.25, FadeIn(st), run_time=0.4)
            self.play(GrowArrow(ar1), FadeIn(a), run_time=0.5)
            self.at_word(vo, "matched SFT", GrowArrow(ar2), FadeIn(b), run_time=0.5)
            self.at_word(vo, "trained just", FadeIn(same))
        fork = VGroup(st, a, b, ar1, ar2, same)
        with self.say(1) as vo:
            self.cue(vo, 0.02, fork.animate.scale(0.6).move_to([-4.6, 1.75, 0]), run_time=0.6)
            px = T("start: the 224 px model", 20, GREY_).next_to(fork, DOWN, buff=0.1)
            self.play(FadeIn(px), run_time=0.3)
            ax = Line([-6.4, -2.15, 0], [-1.6, -2.15, 0], color=GREY_)
            bars = VGroup(pq_bar(-5.8, 0.470, RLc, "", width=0.55, scale=3.2),
                          pq_bar(-5.1, 0.406, SFc, "", width=0.55, scale=3.2),
                          pq_bar(-3.9, 0.479, RLc, "", width=0.55, scale=3.2),
                          pq_bar(-3.2, 0.419, SFc, "", width=0.55, scale=3.2))
            steps = VGroup(T("step 200", 16, GREY_).move_to([-5.45, -2.35, 0]),
                           T("step 400", 16, GREY_).move_to([-3.55, -2.35, 0]))
            pl = T("PQ", 22, TEAL_).move_to([-6.3, 0.25, 0])
            self.at_word(vo, "RL reached", FadeIn(ax), FadeIn(pl), FadeIn(steps), GrowFromEdge(bars[0], DOWN),
                         GrowFromEdge(bars[2], DOWN), run_time=0.7)
            self.at_word(vo, "Matched SFT reached", GrowFromEdge(bars[1], DOWN), GrowFromEdge(bars[3], DOWN),
                         run_time=0.7)
        with self.say(2) as vo:
            def hbar(y, val, color, lab):
                r = Rectangle(width=val / 40, height=0.38, stroke_width=0, fill_color=color, fill_opacity=0.9)
                r.move_to([0.2 + val / 80, y, 0])
                return VGroup(r, T(f"{lab} {val}", 20, color).next_to(r, RIGHT, buff=0.12))
            hd1 = T("step 400 · box hits", 22, GREEN_).move_to([1.9, 1.0, 0]).align_to([0.2, 0, 0], LEFT)
            h1, h2 = hbar(0.5, 209, RLc, "RL"), hbar(0.0, 208, SFc, "SFT")
            hd2 = T("step 400 · false alarms", 22, RED_).move_to([1.9, -0.6, 0]).align_to([0.2, 0, 0], LEFT)
            f1, f2 = hbar(-1.1, 62, RLc, "RL"), hbar(-1.6, 135, SFc, "SFT")
            self.cue(vo, 0.1, FadeIn(hd1), GrowFromEdge(h1, LEFT), GrowFromEdge(h2, LEFT), run_time=0.8)
            self.at_word(vo, "False alarms", FadeIn(hd2), GrowFromEdge(f1, LEFT), GrowFromEdge(f2, LEFT),
                         run_time=0.8)
            verdict = T("same hits, half the false alarms", 26, GOLD_, bold=True).move_to([2.9, -2.2, 0])
            self.at_word(vo, "Same hits", FadeIn(verdict))
        with self.say(3) as vo:
            self.cue(vo, 0.02, *[FadeOut(m) for m in self.mobjects if m not in self.title_group], run_time=0.4)
            nl = NumberLine(x_range=[-40, 15, 5], length=9, color=GREY_, include_numbers=False).move_to([0.3, -0.3, 0])
            nums = VGroup(*[T(f"{v:+d}" if v else "0", 18, GREY_).next_to(nl.n2p(v), DOWN, buff=0.12)
                            for v in (-40, -20, 0, 10)])
            zero = DashedLine(nl.n2p(0) + UP * 2.0, nl.n2p(0) + DOWN * 0.1, color=WHITE_)
            hit_r = Line(nl.n2p(-20) + UP * 1.4, nl.n2p(11) + UP * 1.4, color=GREEN_, stroke_width=12)
            fa_r = Line(nl.n2p(-40) + UP * 0.7, nl.n2p(-6) + UP * 0.7, color=RED_, stroke_width=12)
            hl = T("hits: −20 … +11", 22, GREEN_).next_to(hit_r, UP, buff=0.12)
            fl = T("false alarms: −40 … −6", 22, RED_).next_to(fa_r, UP, buff=0.12)
            hd = T("27B · six matched pairs (RL − matched SFT)", 24).move_to([0.3, 2.0, 0])
            self.play(FadeIn(hd), Create(nl), FadeIn(nums), Create(zero), run_time=0.7)
            self.at_word(vo, "hits barely", Create(hit_r), FadeIn(hl), run_time=0.6)
            self.at_word(vo, "false alarms fell", Create(fa_r), FadeIn(fl), run_time=0.6)
        with self.say(4) as vo:
            self.cue(vo, 0.02, *[FadeOut(m) for m in (nl, nums, zero, hit_r, fa_r, hl, fl, hd)], run_time=0.4)
            sq = VGroup(*[Square(0.27, stroke_width=0, fill_color=PURPLE_, fill_opacity=0.85) for _ in range(100)]
                        ).arrange_in_grid(10, 10, buff=0.05).move_to([-3.3, -0.25, 0])
            self.play(FadeIn(sq), run_time=0.5)
            never = sorted(np.random.default_rng(3).choice(100, 20, replace=False).tolist())
            lbl = VGroup(T("19.7%", 44, WHITE_, bold=True), T("of nuclei: hit in none of the 8 tries", 22),
                         T("→ no learning signal", 22, RED_),
                         T("27B, 3-dataset mix, early in training", 18, GREY_),
                         T("(MoNuSeg-only October runs: 26%)", 18, GREY_)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            lbl.move_to([2.3, 0.0, 0])
            self.at_word(vo, "19.7", *[sq[i].animate.set_fill(DIM) for i in never], FadeIn(lbl[:2]), run_time=0.7)
            self.at_word(vo, "no signal", FadeIn(lbl[2:]))
        with self.say(5) as vo:
            self.cue(vo, 0.02, FadeOut(sq), FadeOut(lbl), run_time=0.4)
            w = 8.0
            g = Rectangle(width=w * 0.30, height=0.7, stroke_width=0, fill_color=GREEN_, fill_opacity=0.9)
            r = Rectangle(width=w * 0.70, height=0.7, stroke_width=0, fill_color=RED_, fill_opacity=0.9)
            split = VGroup(g, r).arrange(RIGHT, buff=0).move_to([0, 0.3, 0])
            gl = T("0.30 hit", 24, BG, bold=True).move_to(g)
            rl_ = T("0.70 false alarm", 24, BG, bold=True).move_to(r)
            hd = T("one extra box, on average", 26).next_to(split, UP, buff=0.25)
            self.play(FadeIn(hd), GrowFromEdge(split, LEFT), FadeIn(gl), FadeIn(rl_), run_time=0.8)
            worth = T("reward ≈ +0.003 per extra box (MoNuSeg-only: 0.18 / 0.82)", 22, GREY_).next_to(split, DOWN, buff=0.25)
            self.at_word(vo, "about nothing", FadeIn(worth))
            moral = T("RL learned to drop boxes, not to find new nuclei", 30, GOLD_, bold=True).move_to([0, -1.6, 0])
            self.at_word(vo, "So RL", FadeIn(moral, shift=UP * 0.1))
        with self.say(6) as vo:
            tl = Timeline()
            self.cue(vo, 0.02, FadeOut(split), FadeOut(gl), FadeOut(rl_), FadeOut(hd), FadeOut(worth), run_time=0.3)
            self.play(Create(tl.line), FadeIn(tl.mark("Sep 27")), FadeIn(tl.mark("Oct 20")),
                      FadeIn(tl.mark("Nov 13", GOLD_)), moral.animate.move_to([0, 0.6, 0]), run_time=0.7)
            n1 = tl.mark("Nov 27", RED_)
            self.at_word(vo, "Night 1", FadeIn(n1, scale=1.3), Flash(n1[0], color=RED_), run_time=0.7)
        self.finish()
