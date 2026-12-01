"""S03 · Bake it in (BakeOrMount).

1. Left, the laptop: a GREY host folder, a PINK read-only tube into retrieve's /models/reranker:ro
   (docker-compose.cross-encoder.yml:21-22; Conny's file, d7ce161).
2. Right, the cloud: no laptop, the tube dangles (RED "no laptop folder to mount"); the folder pours into the crate
   as a GREEN slab.
3. The team's comparison table (2-deployment-ecs-express.md:95-102); "one tag pins code and model" lights.
   Quick check q1 -> answer (S3, read permission, a download on every start: bucket, hat, stopwatch).
4. Guard rails: HF_HUB_OFFLINE=1 (RED-crossed cloud); the loader's gate refuses a folder without its label file.
5. Six seconds: the x86 cloud machine behind a proxy gate (INFERRED); chip "x86 -> S04".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CONNY_C, CONT_C, ERR_C, HAT_C, LAYER_C, NARRATION, PORT_C, QUESTION_C, TRACK_P1,
                    answer_card, chip, evidence_tag, hat, inferred, mono, quick_check, sans, serif, svc)

SAY = NARRATION["S03"]


# ------------------------------------------------------------------ helpers (this scene only)
def trk(active: int) -> VGroup:
    chips = []
    for i, name in enumerate(TRACK_P1):
        on, passed = i == active, i < active
        chips.append(chip(name, PORT_C if on else (S.GREY if passed else S.GREY_DARK), size=20, mono_font=False,
                          fill=0.35 if on else (0.18 if passed else 0.06)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.24)
    arrows = [Line(a.get_right() + RIGHT * 0.03, b.get_left() + LEFT * 0.03, color=S.GREY_DARK, stroke_width=2)
              for a, b in zip(chips, chips[1:])]
    return VGroup(row, *arrows).to_edge(UP, buff=0.42)


def folder_icon(label: str, color=S.GREY, size: float = 20) -> VGroup:
    t = mono(label, size, S.WHITE)
    body = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.4, corner_radius=0.06, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.15)
    tab = RoundedRectangle(width=0.5, height=0.16, corner_radius=0.04, stroke_color=color,
                           stroke_width=2.5).set_fill(color, 0.3)
    tab.next_to(body, UP, buff=-0.02).align_to(body, LEFT).shift(RIGHT * 0.1)
    t.move_to(body)
    g = VGroup(tab, body, t)
    g.body = body
    return g


def retrieve_with_slot(slot_label: str = "/models/reranker:ro", slot_color=PORT_C) -> VGroup:
    frame = RoundedRectangle(width=3.7, height=1.9, corner_radius=0.14, stroke_color=CONT_C,
                             stroke_width=2.5).set_fill(CONT_C, 0.10)
    head = VGroup(sans("CONTAINER", 20, CONT_C), mono("retrieve", 24)).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
    head.next_to(frame.get_corner(UL), DR, buff=0.18)
    box = VGroup(frame, head)
    box.frame = frame
    slot = RoundedRectangle(width=3.4, height=0.55, corner_radius=0.06, stroke_color=slot_color,
                            stroke_width=2.5).set_fill(slot_color, 0.1)
    slot.align_to(frame, DOWN).shift(UP * 0.18).set_x(frame.get_x())
    st = mono(slot_label, 20, slot_color).move_to(slot)
    g = VGroup(box, slot, st)
    g.box, g.slot, g.st = box, slot, st
    return g


def code_rows(lines: list[str], size: float = 20, header: str | None = None) -> VGroup:
    rows = VGroup(*[mono(ln.lstrip(" "), size) for ln in lines])
    rows.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    cw = mono("x" * 20, size).width / 20
    for r, ln in zip(rows, lines):
        r.shift(RIGHT * cw * (len(ln) - len(ln.lstrip(" "))))
    bg = RoundedRectangle(width=rows.width + 0.5, height=rows.height + 0.36, corner_radius=0.12,
                          stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    rows.move_to(bg)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    if header:
        g.add(sans(header, 20, S.GREY).next_to(bg, UP, buff=0.08).align_to(bg, LEFT))
    return g


def bucket(label: str = "S3", color=LAYER_C) -> VGroup:
    b = Polygon([-0.4, 0.3, 0], [0.4, 0.3, 0], [0.3, -0.35, 0], [-0.3, -0.35, 0], stroke_color=color,
                stroke_width=3).set_fill(color, 0.15)
    rim = Ellipse(width=0.8, height=0.16, stroke_color=color, stroke_width=3).move_to([0, 0.3, 0])
    return VGroup(b, rim, sans(label, 20, color).move_to(b).shift(DOWN * 0.05))


def stopwatch(color=QUESTION_C) -> VGroup:
    face = Circle(radius=0.32, stroke_color=color, stroke_width=3)
    knob = Rectangle(width=0.12, height=0.1, stroke_color=color, stroke_width=2).next_to(face, UP, buff=0.0)
    hand = Line(face.get_center(), face.get_center() + UP * 0.24, color=color, stroke_width=3)
    g = VGroup(face, knob, hand)
    g.hand, g.face = hand, face
    return g


def cloud_glyph(color=S.GREY) -> VGroup:
    parts = VGroup(Circle(radius=0.32).shift(LEFT * 0.35), Circle(radius=0.42).shift(UP * 0.12),
                   Circle(radius=0.3).shift(RIGHT * 0.4))
    parts.set_stroke(color, 3).set_fill(S.BG, 1)
    return parts


def gate(color=S.WHITE) -> VGroup:
    l = Line([0, -0.8, 0], [0, 0.8, 0], color=color, stroke_width=5).shift(LEFT * 1.55)
    r = Line([0, -0.8, 0], [0, 0.8, 0], color=color, stroke_width=5).shift(RIGHT * 1.55)
    bar = Line([-1.55, 0.8, 0], [1.55, 0.8, 0], color=color, stroke_width=5)
    return VGroup(l, r, bar)


class BakeOrMount(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- laptop: a read-only tube
        with self.voiceover(SAY[0]) as vo:
            tr = trk(2)
            self.add(tr)
            lap = RoundedRectangle(width=6.2, height=3.9, corner_radius=0.16, stroke_color=S.GREY,
                                   stroke_width=2.5).move_to([-3.35, 0.75, 0])
            lap_t = sans("LAPTOP · just serve-cross-encoder", 20, S.GREY).next_to(lap.get_corner(UL), DR, buff=0.12)
            host = folder_icon("src/reranker/runs/<run>/model").move_to([-3.5, 1.85, 0])
            rl = retrieve_with_slot().move_to([-2.2, -0.2, 0])
            self.play(Create(lap), FadeIn(lap_t), run_time=0.7)
            self.play(FadeIn(rl), run_time=0.5)
            vo.wait_until("Your cross encoder")
            panel = code_rows(["volumes:",
                               "  - ${CAREONEX_RERANKER_MODEL_HOST_DIR:?…}:/models/reranker:ro"],
                              header="docker-compose.cross-encoder.yml : 21-22 (message shortened)")
            panel.move_to([-0.5, -2.2, 0])
            born = chip("d7ce161 · 11-11 · Conny (co-authored with Claude)", CONNY_C, size=20, mono_font=False,
                        fill=0.12).move_to([3.1, -3.25, 0])
            self.play(FadeIn(host, shift=DOWN * 0.2), FadeIn(panel), run_time=0.7)
            tube = CubicBezier(host.body.get_bottom(), host.body.get_bottom() + DOWN * 0.8,
                               rl.slot.get_left() + LEFT * 1.0, rl.slot.get_left(),
                               stroke_color=PORT_C, stroke_width=7)
            self.play(Create(tube), FadeIn(born), run_time=0.9)
            vo.wait_until("The model stays")
            ro = chip("read-only", PORT_C, size=20, mono_font=False, fill=0.12).next_to(tube, LEFT, buff=0.15) \
                .shift(DOWN * 0.15)
            self.play(FadeIn(ro), run_time=0.4)
            for _ in range(2):
                drops = VGroup(*[Dot(radius=0.07, color=LAYER_C) for _ in range(4)])
                self.play(LaggedStart(*[MoveAlongPath(d, tube) for d in drops], lag_ratio=0.25), run_time=1.2)
                self.remove(*drops)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- cloud: the tube dangles
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(panel), FadeOut(born), run_time=0.4)
            cl = DashedVMobject(RoundedRectangle(width=5.9, height=3.9, corner_radius=0.16, stroke_color=AWS_BOX_C,
                                                 stroke_width=2.5), num_dashes=70).move_to([3.4, 0.75, 0])
            cl_t = sans("CLOUD · no laptop here", 20, AWS_BOX_C).next_to(cl.get_corner(UL), DR, buff=0.12)
            rr = retrieve_with_slot().move_to([3.4, -0.2, 0])
            self.play(Create(cl), FadeIn(cl_t), FadeIn(rr), run_time=0.8)
            vo.wait_until("The tube has nothing")
            dang = CubicBezier(rr.slot.get_left(), rr.slot.get_left() + LEFT * 0.7,
                               rr.slot.get_left() + LEFT * 0.9 + UP * 0.8, rr.slot.get_left() + LEFT * 0.5 + UP * 1.6,
                               stroke_color=PORT_C, stroke_width=7)
            self.play(Create(dang), run_time=0.6)
            self.play(Rotate(dang, angle=0.25, about_point=rr.slot.get_left()), run_time=0.3)
            self.play(Rotate(dang, angle=-0.25, about_point=rr.slot.get_left()), run_time=0.3)
            no = chip("no laptop folder to mount", ERR_C, size=22, mono_font=False, fill=0.12).move_to([3.4, 2.0, 0])
            self.play(FadeIn(no, scale=1.2), dang.animate.set_stroke(ERR_C), run_time=0.5)
            vo.wait_until("So the model")
            cr = RoundedRectangle(width=3.7, height=1.9, corner_radius=0.06, stroke_color=LAYER_C,
                                  stroke_width=3).set_fill(LAYER_C, 0.12).move_to(rr.box.frame)
            baked = RoundedRectangle(width=3.4, height=0.55, corner_radius=0.06, stroke_color=LAYER_C,
                                     stroke_width=3).set_fill(LAYER_C, 0.55).move_to(rr.slot)
            baked_t = mono("/models/reranker", 20).move_to(baked)
            fly = folder_icon("model/", LAYER_C, size=22).move_to(host)
            self.play(FadeOut(dang), FadeOut(no), FadeIn(fly), run_time=0.3)
            self.play(fly.animate.move_to(rr.slot), run_time=1.0)
            self.play(ReplacementTransform(fly, baked), FadeOut(rr.slot), FadeOut(rr.st), FadeIn(baked_t),
                      Create(cr), run_time=0.7)
            btag = chip("baked in", LAYER_C, size=22, mono_font=False, fill=0.15).move_to([3.4, 2.0, 0])
            self.play(FadeIn(btag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the team's table + quick check
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(lap, lap_t, host, rl, tube, ro, cl, cl_t, rr.box, cr, baked, baked_t, btag)),
                      run_time=0.6)
            cols_w = [2.3, 4.7, 5.4]
            xs = [-6.3 + sum(cols_w[:i]) + cols_w[i] / 2 for i in range(3)]
            head = ["", "baked into the image", "downloaded at startup"]
            data = [("image size", "about 90 MB bigger", "unchanged"),
                    ("startup", "faster: no download", "a download on every start"),
                    ("versioning", "the image tag pins\ncode and model together", "the model can change\nwithout a new image"),
                    ("permissions", "none extra", "the task role needs S3\nread on the model path")]
            heights = [0.55, 0.55, 0.55, 0.85, 0.85]
            top = 2.75
            ys, y = [], top
            for h in heights:
                ys.append(y - h / 2)
                y -= h
            title = VGroup(sans("the team's comparison · 2-deployment-ecs-express.md : 95-102", 20, S.GREY),
                           evidence_tag("notes")).arrange(RIGHT, buff=0.3).move_to([0, 3.2, 0])
            self.play(FadeOut(tr), FadeIn(title), run_time=0.4)
            hdr = VGroup(serif(head[1], 24, LAYER_C).move_to([xs[1], ys[0], 0]),
                         serif(head[2], 24, S.GREY).move_to([xs[2], ys[0], 0]))
            ghost = DashedVMobject(RoundedRectangle(width=cols_w[2] - 0.1, height=sum(heights) + 0.1,
                                                    corner_radius=0.1, stroke_color=S.GREY, stroke_width=2),
                                   num_dashes=60).move_to([xs[2], top - sum(heights) / 2, 0])
            lines = VGroup(*[Line([-6.3, top - sum(heights[:i + 1]), 0], [6.1, top - sum(heights[:i + 1]), 0],
                                  color=S.GREY_DARK, stroke_width=1.5) for i in range(len(heights) - 1)])
            self.play(FadeIn(hdr), Create(ghost), run_time=0.6)
            rows = []
            for i, (a, b, c) in enumerate(data):
                y = ys[i + 1]
                rows.append(VGroup(serif(a, 22, S.GREY).move_to([xs[0], y, 0]),
                                   serif(b, 22).move_to([xs[1], y, 0]),
                                   serif(c, 22, S.GREY).move_to([xs[2], y, 0])))
            anchors = ["The team compared", "start-up time", "versioning", "and permissions"]
            for i, (r, a) in enumerate(zip(rows, anchors)):
                vo.wait_until(a)
                self.play(FadeIn(r, shift=UP * 0.08), Create(lines[i]), run_time=0.4)
            vo.wait_until("Baking wins")
            hl = SurroundingRectangle(rows[2][1], color=LAYER_C, buff=0.1, stroke_width=3)
            self.play(Create(hl), rows[2][1].animate.set_color(LAYER_C), run_time=0.6)
            vo.wait_until("What is running")
            one = chip("one tag then says exactly what is running", LAYER_C, size=24, mono_font=False,
                       fill=0.15).move_to([0, -0.95, 0])
            self.play(FadeIn(one, shift=UP * 0.1), run_time=0.5)

            vo.wait_until("Quick check")
            qc = quick_check("If the model were downloaded at start-up instead:\nfrom where, and what would the task need?",
                             width=9.6, size=26).move_to([-1.5, -2.15, 0])
            self.play(FadeIn(qc, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("From S3")
            ans = answer_card("From S3, with read permission on the model's path,\nand a download on every single start.",
                              width=9.6, size=26).move_to(qc)
            bk = bucket().move_to([3.95, -2.15, 0])
            ht = hat("s3:GetObject", size=0.5, label_size=20).move_to([5.45, -2.0, 0])
            self.play(ReplacementTransform(qc, ans), FadeIn(bk, shift=DOWN * 0.2), FadeIn(ht, shift=DOWN * 0.2),
                      run_time=0.7)
            vo.wait_until("And a download")
            sw = stopwatch().move_to([5.0, -1.0, 0])
            self.play(FadeIn(sw), run_time=0.3)
            self.play(Rotate(sw.hand, angle=-TAU, about_point=sw.face.get_center()), run_time=1.0, rate_func=linear)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- two guard rails
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(title, hdr, ghost, lines, *rows, hl, one, ans, bk, ht, sw)), run_time=0.6)
            gr = sans("TWO GUARD RAILS", 22, S.GREY).move_to([0, 3.0, 0])
            self.play(FadeIn(gr), run_time=0.3)
            vo.wait_until("The base image")
            base = RoundedRectangle(width=3.6, height=1.8, corner_radius=0.06, stroke_color=LAYER_C,
                                    stroke_width=3).set_fill(LAYER_C, 0.12).move_to([-3.4, -0.4, 0])
            base_t = mono("base image", 22).move_to(base).shift(DOWN * 0.45)
            note_bg = Rectangle(width=3.0, height=0.5, stroke_width=0).set_fill(S.WHITE, 0.92)
            note_t = mono("HF_HUB_OFFLINE=1", 22, S.BG).move_to(note_bg)
            note = VGroup(note_bg, note_t).move_to(base).shift(UP * 0.25).rotate(0.05)
            self.play(FadeIn(base), FadeIn(base_t), run_time=0.5)
            self.play(FadeIn(note, shift=DOWN * 0.3, scale=1.2), run_time=0.5)
            hub = cloud_glyph().move_to([-3.4, 1.85, 0])
            hub_t = sans("Hugging Face Hub", 20, S.GREY).next_to(hub, RIGHT, buff=0.15)
            dl = Arrow(hub.get_bottom(), base.get_top(), buff=0.08, color=S.GREY, stroke_width=3)
            self.play(FadeIn(hub), FadeIn(hub_t), GrowArrow(dl), run_time=0.6)
            vo.wait_until("may never download")
            x = Cross(VGroup(hub, dl), stroke_color=ERR_C, stroke_width=5).scale(0.8)
            never = serif("never download a model at run time", 22, ERR_C).next_to(base, DOWN, buff=0.3)
            src1 = sans("src/retrieve/Dockerfile : 19", 20, S.GREY).next_to(never, DOWN, buff=0.1)
            self.play(Create(x), FadeIn(never), FadeIn(src1), run_time=0.7)

            vo.wait_until("And the loader")
            gt = gate().move_to([4.75, -0.3, 0])
            gt_t = sans("the loader", 20, S.WHITE).next_to(gt, UP, buff=0.1)
            self.play(Create(gt), FadeIn(gt_t), run_time=0.5)
            bad = folder_icon("model/ (no label)", S.GREY).move_to([0.8, 0.05, 0])
            self.play(FadeIn(bad), run_time=0.3)
            self.play(bad.animate.move_to([1.45, 0.05, 0]), run_time=0.6, rate_func=rate_functions.ease_in_quad)
            self.play(bad.animate.move_to([0.6, 0.95, 0]).rotate(0.2).set_opacity(0.5), run_time=0.5)
            refused = chip("refused", ERR_C, size=22, mono_font=False, fill=0.15).next_to(bad, RIGHT, buff=0.15)
            self.play(FadeIn(refused, scale=1.3), run_time=0.4)
            vo.wait_until("so every model")
            good = folder_icon("model/ + label", LAYER_C).move_to([1.0, -0.65, 0])
            self.play(FadeIn(good), run_time=0.3)
            self.play(good.animate.move_to([4.75, -0.65, 0]), run_time=1.0)
            ok = chip("traces back to a training run", LAYER_C, size=22, mono_font=False, fill=0.12)
            ok.next_to(gt, DOWN, buff=0.15)
            if ok.get_right()[0] > 6.5:
                ok.shift(LEFT * (ok.get_right()[0] - 6.5))
            src2 = VGroup(sans("cross_encoder_reranker.py : 112-124", 20, S.GREY), evidence_tag("code")) \
                .arrange(RIGHT, buff=0.25).move_to([2.4, -3.1, 0])
            self.play(FadeIn(ok), FadeIn(src2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- where the box was built
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(gr, base, base_t, note, hub, hub_t, dl, x, never, src1, gt, gt_t, bad,
                                     refused, good, ok, src2)), run_time=0.5)
            mach = RoundedRectangle(width=3.6, height=2.2, corner_radius=0.12, stroke_color=S.GREY,
                                    stroke_width=3).set_fill(S.GREY_DARKER, 1).move_to([-2.2, 0.2, 0])
            mt = VGroup(sans("CLOUD BUILD MACHINE", 20, S.GREY), mono("x86_64", 32, S.WHITE)) \
                .arrange(DOWN, buff=0.15).move_to(mach)
            proxy = VGroup(*[Line([0, -1.1, 0], [0, 1.1, 0], color=S.PURPLE, stroke_width=4).shift(RIGHT * dx)
                             for dx in (-0.25, 0.0, 0.25)]).move_to([1.0, 0.2, 0])
            px_t = sans("proxy", 20, S.PURPLE).next_to(proxy, UP, buff=0.1)
            self.play(FadeIn(mach), FadeIn(mt), run_time=0.6)
            self.play(Create(proxy), FadeIn(px_t), run_time=0.5)
            inf = inferred("from deploy/retrieve/README.md : 111, 115-117").move_to([0, -1.9, 0])
            self.play(FadeIn(inf), run_time=0.4)
            vo.wait_until("Hold on")
            self.play(Indicate(mt[1], color=QUESTION_C, scale_factor=1.2), run_time=0.7)
            vo.wait_until("It explains")
            nxt = chip("x86  →  S04", QUESTION_C, size=26, fill=0.12).move_to([4.2, 0.2, 0])
            self.play(FadeIn(nxt, shift=LEFT * 0.2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.8))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
