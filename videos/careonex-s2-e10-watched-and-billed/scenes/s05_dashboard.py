"""S05 · The dashboard.

The 24-column grid of deploy/monitoring/dashboard.json drawn to scale (columns; rows stretched to fit the frame):
a 24×2 text box, four 6×6 panels (our EMF, BLUE frames), three 8×6 panels (AWS built-in, ORANGE), one 24×6 panel
(SageMaker training, ORANGE). Brackets: answered well? / answered? / trained well?. Annotation lines 800 / 1000 /
alarm 3 / alarm 1. Placeholders in git. Finally the traced 11-12 shapes (illustration, not live).
"""

from manim import *

from explainer.scene import VoiceScene
from common import (AWS_C, CONT_C, DASH_TEXT, DASHBOARD, ERR_C, NARRATION, QUESTION_C, S, born_on, chip,
                    evidence_tag, mono, p1_tracker, person, sans, serif)

SAY = NARRATION["S05"]
SZ = 20

GX0, GX1, GY0, GY1 = -4.0, 6.55, 2.85, -3.4
UX = (GX1 - GX0) / 24
UY = (GY0 - GY1) / 20

# (title shown, x, y, w, h, colour, annotations [(label, value, colour)], y-max of the plot)
PANELS = [("Lookups per\n5 minutes", 0, 2, 6, 6, CONT_C, [], 4),
          ("Rerank latency\n(ms)", 6, 2, 6, 6, CONT_C, [("deadline 1000", 1000, ERR_C), ("p95 alarm 800", 800, AWS_C)],
           1400),
          ("Reranker fallbacks\n(Bedrock order\nkept)", 12, 2, 6, 6, CONT_C, [("alarm 3", 3, AWS_C)], 4.5),
          ("Search latency,\nBedrock (ms)", 18, 2, 6, 6, CONT_C, [], 1000),
          ("HTTP 5xx from\nthe service", 0, 8, 8, 6, AWS_C, [("alarm 1", 1, AWS_C)], 1.6),
          ("Response time at\nthe load balancer,\np95 (s)", 8, 8, 8, 6, AWS_C, [], 2.0),
          ("Container CPU and\nmemory (%)", 16, 8, 8, 6, AWS_C, [], 25),
          ("Reranker training job: loss and validation NDCG@5", 0, 14, 24, 6, AWS_C, [], 1.0)]
ROWS = [("answered well?", "our EMF", CONT_C, 2), ("answered?", "AWS, built in", AWS_C, 8),
        ("trained well?", "SageMaker (E7)", AWS_C, 14)]


def cell(x, y, w, h, inset=0.05):
    left, top = GX0 + x * UX + inset, GY0 - y * UY - inset
    r = Rectangle(width=w * UX - 2 * inset, height=h * UY - 2 * inset)
    r.move_to([left + r.width / 2, top - r.height / 2, 0])
    return r


def build_panel(spec):
    title, x, y, w, h, color, notes, ymax = spec
    fr = cell(x, y, w, h).set_stroke(S.GREY_DARK, 2).set_fill(S.GREY_DARKER, 0.6)
    t = sans(title, SZ, S.WHITE).next_to(fr.get_corner(UL), DR, buff=0.1)
    t.align_to(fr, LEFT).shift(RIGHT * 0.12)
    left, right = fr.get_left()[0] + 0.14, fr.get_right()[0] - 0.14
    bottom, top = fr.get_bottom()[1] + 0.12, t.get_bottom()[1] - 0.12
    g = VGroup(fr, t)
    g.frame, g.title, g.pcolor = fr, t, color
    g.box = (left, right, bottom, top)
    g.ymax = ymax
    g.xy = lambda u, v: np.array([left + (right - left) * u, bottom + (top - bottom) * min(1.0, v / ymax), 0])
    ann = VGroup()
    for i, (lab, val, c) in enumerate(notes):
        a, b = g.xy(0, val), g.xy(1, val)
        ln = DashedLine(a, b, color=c, stroke_width=3, dash_length=0.08)
        lt = sans(lab, SZ, c)
        if i == 0:
            lt.next_to(ln, UP, buff=0.04).align_to(ln, RIGHT)
        else:
            lt.next_to(ln, DOWN, buff=0.04).align_to(ln, RIGHT)
        lbg = BackgroundRectangle(lt, color=S.GREY_DARKER, fill_opacity=0.9, buff=0.03)
        ann.add(VGroup(ln, VGroup(lbg, lt).set_z_index(3)))
    g.ann = ann
    return g


def trace(p, pts, color=S.WHITE, width=3):
    return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners([p.xy(u, v) for u, v in pts])


def bars(p, pts, color=CONT_C, w=0.05):
    out = VGroup()
    for u, v in pts:
        a = p.xy(u, 0)
        b = p.xy(u, v)
        out.add(Rectangle(width=(p.box[1] - p.box[0]) * w, height=max(0.02, b[1] - a[1]), stroke_width=0)
                .set_fill(color, 0.9).move_to((a + b) / 2))
    return out


class Dashboard(VoiceScene):
    def construct(self):
        trk = p1_tracker("four metrics", size=SZ).shift(DOWN * 0.26)
        self.add(trk)
        panels = [build_panel(s) for s in PANELS]
        tb = cell(0, 0, 24, 2).set_stroke(S.GREY, 2).set_fill(S.GREY_DARKER, 0.6)
        tb_t = sans(DASH_TEXT[0], SZ, S.WHITE).move_to(tb)

        # 1 ---------------------------------------------------------------- the grid, the note at the top
        with self.voiceover(SAY[0]) as vo:
            self.play(Transform(trk, p1_tracker("dashboard / alarm", size=SZ).shift(DOWN * 0.26)), run_time=0.6)
            cols = VGroup(*[Line([GX0 + k * UX, GY0, 0], [GX0 + k * UX, GY1, 0], color=S.GREY_DARK, stroke_width=1)
                            for k in range(25)])
            ncols = sans("24 columns", SZ, S.GREY).move_to([-5.3, 2.55, 0])
            self.play(LaggedStart(*[Create(c) for c in cols], lag_ratio=0.03), FadeIn(ncols), run_time=1.2)
            self.play(Create(tb), FadeIn(tb_t), *[Create(p.frame) for p in panels], run_time=1.2)
            vo.wait_until("each row answers")
            row_bands = VGroup(*[SurroundingRectangle(VGroup(*[p.frame for p in panels if p in grp]), buff=0.02,
                                                      color=S.GREY, stroke_width=3)
                                 for grp in (panels[:4], panels[4:7], panels[7:])])
            self.play(LaggedStart(*[Create(b) for b in row_bands], lag_ratio=0.3), FadeOut(cols), run_time=1.2)
            self.play(FadeOut(row_bands), run_time=0.4)
            vo.wait_until("The note at the top")
            note = VGroup(sans("text box · Markdown", SZ, S.GREY),
                          *[serif(t, 22, S.WHITE) for t in DASH_TEXT]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            nbg = RoundedRectangle(width=note.width + 0.5, height=note.height + 0.4, corner_radius=0.12,
                                   stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 0.97)
            ncard = VGroup(nbg, note.move_to(nbg)).move_to([0.3, 0.4, 0])
            bo = born_on("11-12 ≈ 03:00 UTC", "Caroline", f"dashboard {DASHBOARD}", size=SZ).next_to(ncard, DOWN,
                                                                                                  buff=0.2)
            self.play(TransformFromCopy(tb, nbg), FadeIn(note), run_time=0.8)
            self.play(FadeIn(bo, shift=UP * 0.15), run_time=0.4)
            vo.wait_until("a fallback is not an error")
            ul = Underline(note[2], color=ERR_C, stroke_width=3)
            self.play(Create(ul), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(ncard, bo, ul, ncols)), run_time=0.5)

        def bracket(i):
            q, src, c, y = ROWS[i]
            top, bot = GY0 - y * UY - 0.08, GY0 - (y + 6) * UY + 0.08
            x = GX0 - 0.15
            br = VGroup(Line([x, top, 0], [x, bot, 0], color=S.WHITE, stroke_width=3),
                        Line([x, top, 0], [x + 0.12, top, 0], color=S.WHITE, stroke_width=3),
                        Line([x, bot, 0], [x + 0.12, bot, 0], color=S.WHITE, stroke_width=3))
            lab = VGroup(serif(q, 22, QUESTION_C), sans(src, SZ, c)).arrange(DOWN, buff=0.08, aligned_edge=RIGHT)
            lab.next_to(br, LEFT, buff=0.15)
            return VGroup(br, lab)

        def light(p, run_time=0.5):
            return AnimationGroup(p.frame.animate.set_stroke(p.pcolor, 3), FadeIn(p.title), run_time=run_time)

        # 2 ---------------------------------------------------------------- row 1: ours
        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("lookups")
            self.play(light(panels[0]), run_time=0.6)
            vo.wait_until("rerank time")
            self.play(light(panels[1]), run_time=0.6)
            vo.wait_until("two lines drawn")
            self.play(LaggedStart(*[Create(a) for a in panels[1].ann], lag_ratio=0.5), run_time=1.0)
            vo.wait_until("fallbacks")
            self.play(light(panels[2]), FadeIn(panels[2].ann), run_time=0.6)
            vo.wait_until("Bedrock search time")
            self.play(light(panels[3]), run_time=0.6)
            vo.wait_until("This row answers")
            b1 = bracket(0)
            self.play(FadeIn(b1, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 3 ---------------------------------------------------------------- row 2: AWS, built in
        with self.voiceover(SAY[2]) as vo:
            vo.wait_until("server errors")
            self.play(light(panels[4]), FadeIn(panels[4].ann), run_time=0.6)
            vo.wait_until("response time")
            self.play(light(panels[5]), run_time=0.6)
            vo.wait_until("C P U and memory")
            self.play(light(panels[6]), run_time=0.6)
            vo.wait_until("Target just means")
            row3 = panels[7].frame
            recep = person("load balancer", size=0.55, label_size=SZ)
            clip = VGroup(RoundedRectangle(width=0.4, height=0.55, corner_radius=0.04, stroke_color=S.WHITE,
                                           stroke_width=2.5),
                          *[Line([-0.12, 0.12 - 0.12 * k, 0], [0.12, 0.12 - 0.12 * k, 0], color=S.GREY,
                                 stroke_width=2) for k in range(3)])
            clip_l = VGroup(clip, sans("target group", SZ, S.WHITE)).arrange(DOWN, buff=0.08)
            arrow = Arrow(LEFT * 0.5, RIGHT * 0.5, color=S.GREY, stroke_width=3, buff=0)
            box = VGroup(RoundedRectangle(width=1.6, height=0.6, corner_radius=0.1, stroke_color=CONT_C,
                                          stroke_width=2.5).set_fill(CONT_C, 0.1))
            box.add(mono("retrieve", SZ, S.WHITE).move_to(box[0]))
            e9 = VGroup(chip("see E9", S.GREY, size=SZ, fill=0.06), recep, clip_l, arrow, box).arrange(RIGHT, buff=0.4)
            e9_t = serif("target = our container, as the load balancer sees it", 26, S.WHITE)
            e9g = VGroup(e9, e9_t).arrange(DOWN, buff=0.2).move_to(row3)
            self.play(FadeIn(e9g, shift=UP * 0.15), run_time=0.8)
            vo.wait_until("This row answers")
            b2 = bracket(1)
            self.play(FadeIn(b2, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(e9g), run_time=0.4)

        # 4 ---------------------------------------------------------------- row 3: training; placeholders
        with self.voiceover(SAY[3]) as vo:
            self.play(light(panels[7]), run_time=0.7)
            vo.wait_until("trained well")
            b3 = bracket(2)
            self.play(FadeIn(b3, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("The file in git")
            stick = VGroup()
            for ph in ("<LOAD_BALANCER>", "<TARGET_GROUP>", "<TRAINING_JOB>"):
                t = mono(ph, SZ, S.BG)
                bg = Rectangle(width=t.width + 0.3, height=t.height + 0.26, stroke_width=0).set_fill(QUESTION_C, 0.92)
                stick.add(VGroup(bg, t.move_to(bg)))
            stick.arrange(RIGHT, buff=0.35).move_to(panels[7].frame).shift(UP * 0.05)
            sline = serif("placeholders in git", 24, QUESTION_C)
            sed = VGroup(mono("sed", 24, S.WHITE), serif("fills them at setup: no ids in the repo", 24,
                                                         S.GREY)).arrange(RIGHT, buff=0.2)
            row_bs = VGroup(sline.copy(), sed).arrange(RIGHT, buff=0.4).next_to(stick, DOWN, buff=0.18)
            sline.move_to(row_bs[0])
            self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.2, scale=0.9) for s in stick], lag_ratio=0.3),
                      FadeIn(sline), run_time=1.1)
            vo.wait_until("a setup command fills them")
            self.play(FadeIn(sed, shift=UP * 0.1),
                      *[s[0].animate.set_fill(S.GREY, 0.9) for s in stick], run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(stick, sline, sed)), run_time=0.4)

        # 5 ---------------------------------------------------------------- the traced 11-12 shapes
        with self.voiceover(SAY[4]) as vo:
            p = panels
            tr = [
                bars(p[0], [(0.12, 2), (0.17, 3), (0.22, 2), (0.72, 3), (0.77, 2), (0.82, 3)]),
                trace(p[1], [(0.05, 600), (0.25, 540), (0.45, 420), (0.65, 380), (0.95, 370)], S.WHITE),
                trace(p[2], [(0.0, 0.02), (1.0, 0.02)], S.WHITE),
                trace(p[3], [(0.05, 380), (0.2, 430), (0.35, 350), (0.55, 410), (0.75, 360), (0.95, 400)], S.WHITE),
                trace(p[4], [(0.0, 0.02), (1.0, 0.02)], S.WHITE),
                trace(p[5], [(0.0, 0.2), (0.08, 1.56), (0.12, 0.25), (0.2, 1.4), (0.25, 0.2), (0.32, 1.1),
                             (0.36, 0.15), (0.6, 0.12), (1.0, 0.1)], S.WHITE),
                VGroup(trace(p[6], [(0.0, 2), (0.5, 1), (1.0, 2)], S.WHITE),
                       trace(p[6], [(0.0, 6), (0.4, 8), (1.0, 9)], CONT_C)),
                trace(p[7], [(0.0, 0.02), (0.02, 0.02), (0.04, 0.9), (0.06, 0.02), (1.0, 0.02)], S.WHITE),
            ]
            vo.wait_until("two or three lookups")
            self.play(FadeIn(tr[0], shift=UP * 0.1), run_time=0.7)
            vo.wait_until("rerank time well under")
            self.play(Create(tr[1]), Create(tr[3]), run_time=1.0)
            vo.wait_until("zero fallbacks")
            self.play(Create(tr[2]), run_time=0.6)
            vo.wait_until("zero errors")
            self.play(Create(tr[4]), Create(tr[5]), run_time=0.8)
            vo.wait_until("a nearly idle")
            self.play(Create(tr[6]), Create(tr[7]), run_time=0.9)
            tag = VGroup(evidence_tag("illustration", None, SZ),
                         serif("traced from the team's 11-12 image; not live", 22, S.GREY)).arrange(RIGHT, buff=0.15)
            tag.move_to(panels[7].frame).align_to(panels[7].frame, RIGHT).shift(LEFT * 0.25 + DOWN * 0.1)
            self.play(FadeIn(tag), run_time=0.5)
            self.wait(max(0.1, vo.remaining() + 0.6))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
