"""S06 · AWS's kitchen, our recipe (Kitchen).

0. The 9.9 GB crate beside the 20,542-byte card at the same scale (a speck), then a log ruler 10 KB -> 10 GB:
   "≈ 480,000×" (TEAM NOTES training-run.md:31; MEASURED tarball size).
1. No Dockerfile for training: AWS's Deep Learning Container is the equipped kitchen (CUDA, PyTorch). The recipe card
   unfolds into its 7 members (MEASURED), stamped "sorted members · mtime 0 · byte-identical"; it drops into the
   crate, where the toolkit's two moves type out (pip install, python sagemaker_entry.py …; launch.py:257-272).
2. GREY flashback 11-04: the smoke test's own image; SageMaker starts it as "<image> train": ENTRYPOINT, not CMD.
3. The hat: you ask, the execution role does the work; PassRole refused on 11-11, Nadir's widening, the hat passes.
"""

import math

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (TRACK, ARROW_C, CODE_C, ERR_C, ID_C, IMAGE_SHORT, KITCHEN_C, NADIR_C, NARRATION, OUR_C, PASS_C,
                    QUESTION_C, RECIPE_C, ROLE_NAME, STORE_C, TARBALL_BYTES, TARBALL_MEMBERS, born_on, chip,
                    course_tag, evidence_tag, label_mark, mono, sans, serif, stamp, text_panel)

SAY = NARRATION["S06"]


def course_chip(stamp_txt: str, quote: str) -> VGroup:
    """'Course version: AC215 L13 09:20' with the lecture's words under it (both >= 20 pt)."""
    return VGroup(course_tag(stamp_txt), serif(f"“{quote}”", 20, S.GREY)).arrange(DOWN, buff=0.08,
                                                                                    aligned_edge=RIGHT)


def hop_strip(active: int) -> VGroup:
    """A compact journey tracker: eight hop dots (passed GREY, current PINK) and the current hop's name."""
    dots = VGroup(*[Circle(radius=0.1 if i == active else 0.075, stroke_width=2,
                           stroke_color=ARROW_C if i == active else S.GREY).set_fill(
        ARROW_C if i == active else S.GREY, 1 if i <= active else 0) for i in range(len(TRACK))])
    dots.arrange(RIGHT, buff=0.3)
    links = VGroup(*[Line(a.get_right(), b.get_left(), color=S.GREY_DARK, stroke_width=2)
                     for a, b in zip(dots, dots[1:])])
    lab = sans(f"hop {active + 1} of {len(TRACK)} · {TRACK[active]}", 22, ARROW_C)
    g = VGroup(VGroup(links, dots), lab).arrange(RIGHT, buff=0.35).move_to([0, 3.3, 0])
    return g


def robot(color: str = KITCHEN_C) -> VGroup:
    head = RoundedRectangle(width=0.7, height=0.52, corner_radius=0.1, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.2)
    eyes = VGroup(Dot(radius=0.06, color=color), Dot(radius=0.06, color=color)).arrange(RIGHT, buff=0.2).move_to(head)
    body = RoundedRectangle(width=0.95, height=0.62, corner_radius=0.1, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.12).next_to(head, DOWN, buff=0.06)
    g = VGroup(head, eyes, body)
    g.head, g.body = head, body
    return g


def hat_shape(color: str = ID_C, width: float = 1.0) -> VGroup:
    brim = Line(LEFT * width / 2, RIGHT * width / 2, color=color, stroke_width=4)
    crown = Polygon(LEFT * width * 0.3, LEFT * width * 0.22 + UP * width * 0.45, RIGHT * width * 0.22 + UP *
                    width * 0.45, RIGHT * width * 0.3, stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    return VGroup(crown, brim)


def badge(scale: float = 1.0) -> VGroup:
    card = RoundedRectangle(width=1.2, height=1.5, corner_radius=0.12, stroke_color=ID_C,
                            stroke_width=2.5).set_fill(ID_C, 0.06)
    clip_ = RoundedRectangle(width=0.4, height=0.1, corner_radius=0.04, stroke_color=ID_C,
                             stroke_width=2).next_to(card.get_top(), DOWN, buff=0.12)
    head = Circle(radius=0.18, stroke_color=ID_C, stroke_width=2).move_to(card).shift(UP * 0.1)
    t = mono("AC215", 20, ID_C).next_to(head, DOWN, buff=0.12)
    return VGroup(card, clip_, head, t).scale(scale)


def big_crate(width: float = 6.0, height: float = 4.2) -> VGroup:
    box = Rectangle(width=width, height=height, stroke_color=KITCHEN_C, stroke_width=3.5).set_fill(KITCHEN_C, 0.06)
    corners = VGroup(*[Line(box.get_corner(c), box.get_corner(c) + d * 0.45, color=KITCHEN_C, stroke_width=3)
                       for c, d in ((UL, DOWN), (UR, DOWN), (DL, UP), (DR, UP))])
    tag = mono(IMAGE_SHORT, 20, KITCHEN_C).next_to(box, UP, buff=0.12)
    sticker = chip("9.9 GB", KITCHEN_C, size=22, fill=0.35).move_to(box.get_corner(UR) + LEFT * 0.75 + DOWN * 0.4)
    g = VGroup(box, corners, tag, sticker)
    g.box, g.tag, g.sticker = box, tag, sticker
    return g


def small_card(width: float = 1.6, height: float = 1.0) -> VGroup:
    card = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=RECIPE_C,
                            stroke_width=2.5).set_fill(RECIPE_C, 0.15)
    rules = VGroup(*[Line(LEFT * (width / 2 - 0.15), RIGHT * (width / 2 - 0.15), color=RECIPE_C, stroke_width=1,
                          stroke_opacity=0.6) for _ in range(4)]).arrange(DOWN, buff=height / 6).move_to(card)
    return VGroup(card, rules)


class Kitchen(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- same scale, then a log ruler
        trk = hop_strip(2)
        side = 4.0
        crate_sq = Square(side_length=side, stroke_color=KITCHEN_C, stroke_width=3).set_fill(KITCHEN_C, 0.25)
        crate_sq.move_to([-2.2, -0.2, 0])
        crate_l = VGroup(sans("AWS's PyTorch image", 22, KITCHEN_C), mono("9.9 GB", 30, S.WHITE)).arrange(
            DOWN, buff=0.12).move_to(crate_sq)
        speck_side = side * math.sqrt(TARBALL_BYTES / 9.9e9)       # ≈ 0.006: drawn at a visible minimum
        speck = Square(side_length=max(speck_side, 0.03), stroke_width=0).set_fill(RECIPE_C, 1)
        speck.move_to([2.6, -0.2, 0])
        ring = Circle(radius=0.3, color=RECIPE_C, stroke_width=3).move_to(speck)
        speck_l = VGroup(sans("our code tarball", 22, RECIPE_C), mono(f"{TARBALL_BYTES:,} bytes", 26, S.WHITE),
                         serif("same scale (area)", 20, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        speck_l.next_to(ring, RIGHT, buff=0.3)
        # the log ruler
        x0, dec = -5.6, 1.85
        ry = -1.0

        def lx(nbytes: float) -> float:
            return x0 + (math.log10(nbytes) - 4) * dec

        axis = Line([x0 - 0.2, ry, 0], [lx(1e10) + 0.2, ry, 0], color=S.GREY, stroke_width=3)
        ticks = VGroup()
        for k, lab in enumerate(["10 KB", "100 KB", "1 MB", "10 MB", "100 MB", "1 GB", "10 GB"]):
            x = lx(10 ** (4 + k))
            ticks.add(VGroup(Line([x, ry - 0.1, 0], [x, ry + 0.1, 0], color=S.GREY, stroke_width=2),
                             mono(lab, 20, S.GREY).move_to([x, ry - 0.4, 0])))
        log_l = sans("log scale: each step ×10", 20, S.GREY).move_to([0, ry - 0.95, 0])
        d_code = Dot([lx(TARBALL_BYTES), ry, 0], radius=0.11, color=RECIPE_C)
        d_img = Dot([lx(9.9e9), ry, 0], radius=0.11, color=KITCHEN_C)
        l_code = mono("20 KB", 22, RECIPE_C).next_to(d_code, UP, buff=0.2)
        l_img = mono("9.9 GB", 22, KITCHEN_C).next_to(d_img, UP, buff=0.2)
        span = DoubleArrow([lx(TARBALL_BYTES), ry + 1.0, 0], [lx(9.9e9), ry + 1.0, 0], buff=0, color=S.WHITE,
                           stroke_width=3, tip_length=0.2)
        times = mono("≈ 480,000×", 34, S.WHITE).next_to(span, UP, buff=0.15)
        rsrc = evidence_tag("notes", "training-run.md:31 · tarball size MEASURED").move_to([0, -3.2, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.5)
            vo.wait_until("AWS's image is nine point nine")
            self.play(GrowFromCenter(crate_sq), FadeIn(crate_l), run_time=0.9)
            vo.wait_until("Our code is twenty kilobytes")
            self.play(FadeIn(speck), Create(ring), FadeIn(speck_l, shift=LEFT * 0.1), run_time=0.8)
            self.play(Indicate(ring, color=RECIPE_C, scale_factor=1.3), run_time=0.7)
            vo.wait_until("about half a million")
            self.play(FadeOut(VGroup(crate_sq, crate_l, speck, ring, speck_l)), run_time=0.4)
            self.play(Create(axis), FadeIn(ticks), FadeIn(log_l), run_time=0.6)
            self.play(FadeIn(d_code, scale=1.5), FadeIn(l_code), FadeIn(d_img, scale=1.5), FadeIn(l_img), run_time=0.5)
            self.play(GrowFromEdge(span, LEFT), FadeIn(times, shift=UP * 0.1), FadeIn(rsrc), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(trk, axis, ticks, log_l, d_code, d_img, l_code, l_img, span, times, rsrc)),
                  run_time=0.5)

        # 1 ---------------------------------------------------------------- the kitchen and the recipe card
        dock = VGroup(Rectangle(width=0.9, height=1.15, stroke_color=S.GREY, stroke_width=2),
                      mono("Dockerfile", 22, S.GREY)).arrange(DOWN, buff=0.12).move_to([-4.6, 1.3, 0])
        no_dock = VGroup(Line(dock[0].get_corner(UL), dock[0].get_corner(DR), color=ERR_C, stroke_width=5),
                         Line(dock[0].get_corner(DL), dock[0].get_corner(UR), color=ERR_C, stroke_width=5))
        no_l = serif("none for training", 22, ERR_C).next_to(dock, DOWN, buff=0.15)
        crate = big_crate().move_to([3.1, -0.35, 0])
        inside = VGroup(chip("CUDA", KITCHEN_C, size=22, fill=0.12), chip("PyTorch 2.14", KITCHEN_C, size=22, fill=0.12),
                        chip("Python", KITCHEN_C, size=22, fill=0.12), chip("SageMaker toolkit", KITCHEN_C, size=22,
                                                                          fill=0.12))
        inside.arrange_in_grid(rows=2, cols=2, buff=(0.3, 0.3)).move_to(crate.box).shift(DOWN * 0.1)
        dlc = sans("AWS Deep Learning Container: a fully equipped kitchen", 22, KITCHEN_C)
        dlc.next_to(crate.tag, UP, buff=0.12).align_to(crate.box, RIGHT)
        card = small_card().move_to([-4.3, 1.4, 0])
        card_l = VGroup(mono("sourcedir.tar.gz", 22, S.WHITE), mono(f"{TARBALL_BYTES:,} bytes", 20, RECIPE_C))
        card_l.arrange(DOWN, buff=0.08).next_to(card, DOWN, buff=0.12)
        members = VGroup(*[mono(m, 20, S.WHITE) for m in TARBALL_MEMBERS]).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
        members.move_to([-3.6, -0.6, 0]).align_to(np.array([-6.3, 0, 0]), LEFT)
        mem_h = sans("the recipe card: 7 files", 22, RECIPE_C).next_to(members, UP, buff=0.2).align_to(members, LEFT)
        st = stamp("sorted · mtime 0 · byte-identical", S.WHITE, size=20, angle=0.06)
        st.next_to(members, DOWN, buff=0.3).align_to(members, LEFT)
        ctag = course_chip("AC215 L13 16:17", "What goes in the tarball").to_corner(UR, buff=0.6)
        moves = VGroup(mono("$ pip install -r requirements.txt", 20, S.WHITE),
                       sans("18 pinned packages", 20, S.GREY),
                       mono("$ python sagemaker_entry.py", 20, S.WHITE),
                       mono("    --batch-size 16 --epochs 3 …", 20, S.WHITE),
                       sans("settings → command-line flags", 20, S.GREY))
        moves.arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to(crate.box).shift(DOWN * 0.75)
        moves[1].shift(RIGHT * 0.3)
        moves[4].shift(RIGHT * 0.3)
        tk = sans("AWS's toolkit:", 22, KITCHEN_C).next_to(moves, UP, buff=0.22).align_to(moves, LEFT)
        msrc = evidence_tag("measured", "tarball members · argv.json · launch.py:257-272").move_to([3.1, -3.3, 0])
        msrc.align_to(np.array([6.45, 0, 0]), RIGHT)
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(dock), run_time=0.5)
            self.play(Create(no_dock), FadeIn(no_l), run_time=0.5)
            vo.wait_until("AWS's deep learning container")
            self.play(FadeIn(crate), FadeIn(dlc), run_time=0.7)
            vo.wait_until("with CUDA and PyTorch")
            self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in inside], lag_ratio=0.2), run_time=1.0)
            vo.wait_until("In what AWS calls script mode")
            self.play(FadeOut(VGroup(dock, no_dock, no_l)), FadeIn(card, shift=RIGHT * 0.2), FadeIn(card_l),
                      FadeIn(ctag), run_time=0.6)
            vo.wait_until("seven files")
            self.play(FadeOut(card_l), card.animate.move_to([-4.6, 2.5, 0]).scale(0.7), run_time=0.5)
            self.play(FadeIn(mem_h), LaggedStart(*[FadeIn(m, target_position=card) for m in members], lag_ratio=0.12),
                      run_time=1.3)
            vo.wait_until("packed the same way every time")
            self.play(FadeIn(st, scale=1.3), run_time=0.5)
            vo.wait_until("Inside the kitchen")
            pack = VGroup(members, mem_h, st)
            self.play(FadeOut(inside), run_time=0.3)
            self.play(FadeOut(pack, target_position=card, scale=0.2), run_time=0.6)
            self.play(card.animate.move_to(crate.box.get_left() + RIGHT * 0.9 + UP * 1.3), run_time=0.8)
            self.play(FadeIn(tk), run_time=0.3)
            vo.wait_until("It installs our pinned")
            self.play(AddTextLetterByLetter(moves[0]), run_time=1.0, rate_func=linear)
            self.play(FadeIn(moves[1]), run_time=0.3)
            vo.wait_until("and then runs our entry script")
            self.play(AddTextLetterByLetter(moves[2]), run_time=0.8, rate_func=linear)
            self.play(AddTextLetterByLetter(moves[3]), run_time=0.8, rate_func=linear)
            self.play(FadeIn(moves[4]), FadeIn(msrc), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(crate, dlc, card, tk, moves, msrc, ctag)), run_time=0.5)

        # 2 ---------------------------------------------------------------- flashback 11-04: ENTRYPOINT, not CMD
        fb = RoundedRectangle(width=12.6, height=5.6, corner_radius=0.2, stroke_color=S.GREY,
                              stroke_width=2).set_fill(S.GREY_DARKER, 0.6).move_to([0, -0.2, 0])
        fb_h = VGroup(stamp("11-04", S.GREY, size=22, angle=0.0), sans("flashback: the first smoke test", 22, S.GREY))
        fb_h.arrange(RIGHT, buff=0.3).next_to(fb.get_corner(UL), DR, buff=0.25)
        img = RoundedRectangle(width=3.0, height=0.8, corner_radius=0.1, stroke_color=OUR_C,
                               stroke_width=2.5).set_fill(OUR_C, 0.1).move_to([-3.6, 1.0, 0])
        img_t = mono("ac215-train-smoke", 20, S.WHITE).move_to(img)
        ecr = RoundedRectangle(width=1.6, height=0.8, corner_radius=0.1, stroke_color=KITCHEN_C,
                               stroke_width=2.5).set_fill(KITCHEN_C, 0.1).move_to([0.6, 1.0, 0])
        ecr_t = sans("ECR", 22, KITCHEN_C).move_to(ecr)
        push = Arrow(img.get_right(), ecr.get_left(), buff=0.1, color=S.GREY, stroke_width=3)
        push_l = sans("its own image", 20, S.GREY).next_to(push, UP, buff=0.05)
        runs = VGroup(sans("SageMaker starts it as", 22, S.WHITE), mono("<image> train", 24, QUESTION_C))
        runs.arrange(RIGHT, buff=0.25).move_to([0, 0.0, 0])
        cmd = mono('CMD ["python", "train.py"]', 22, S.WHITE).move_to([-2.3, -0.95, 0])
        ent = mono('ENTRYPOINT ["python", "train.py"]', 22, S.WHITE).move_to([-2.3, -1.85, 0])
        cmd.align_to(ent, LEFT)
        e6 = VGroup(sans("see", 20, S.GREY), chip("E6", S.GREY, size=20)).arrange(RIGHT, buff=0.12)
        e6.next_to(fb.get_corner(DR), UL, buff=0.25)
        fsrc = evidence_tag("notes", "sagemaker-smoke-2026-11-04.md").next_to(fb.get_corner(DL), UR, buff=0.25)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(fb), FadeIn(fb_h), run_time=0.6)
            self.play(FadeIn(img), FadeIn(img_t), run_time=0.4)
            self.play(GrowArrow(push), FadeIn(push_l), FadeIn(ecr), FadeIn(ecr_t), run_time=0.6)
            vo.wait_until("It learned that SageMaker starts")
            self.play(FadeIn(runs, shift=UP * 0.1), FadeIn(fsrc), run_time=0.6)
            self.play(FadeIn(cmd), FadeIn(ent), run_time=0.5)
            w1 = runs[1][7:].copy()
            self.play(w1.animate.next_to(cmd, RIGHT, buff=0.3), run_time=0.7)
            x_cmd = VGroup(Line(cmd.get_left(), cmd.get_right(), color=ERR_C, stroke_width=4),
                           label_mark(False).next_to(w1, RIGHT, buff=0.3))
            rep = serif("\"train\" replaces CMD", 22, ERR_C).next_to(x_cmd[1], RIGHT, buff=0.2)
            self.play(Create(x_cmd[0]), FadeIn(x_cmd[1], scale=1.3), FadeIn(rep), cmd.animate.set_opacity(0.4),
                      run_time=0.6)
            vo.wait_until("so the program must sit in the entry point")
            w2 = runs[1][7:].copy()
            self.play(w2.animate.next_to(ent, RIGHT, buff=0.3), run_time=0.7)
            ok = label_mark(True).next_to(w2, RIGHT, buff=0.3)
            arg = serif("an argument to it", 22, PASS_C).next_to(ok, RIGHT, buff=0.2)
            self.play(FadeIn(ok, scale=1.3), FadeIn(arg), Indicate(ent, color=PASS_C, scale_factor=1.04), FadeIn(e6),
                      run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(fb, fb_h, img, img_t, ecr, ecr_t, push, push_l, runs, cmd, ent, w1, x_cmd, rep,
                                 w2, ok, arg, e6, fsrc)), run_time=0.6)

        # 3 ---------------------------------------------------------------- the hat and PassRole
        me = badge().move_to([-5.3, 0.5, 0])
        me_l = sans("you", 22, ID_C).next_to(me, DOWN, buff=0.12)
        rb = robot().move_to([4.6, 0.5, 0])
        rb_l = sans("SageMaker job", 22, KITCHEN_C).next_to(rb, DOWN, buff=0.12)
        hat = hat_shape().move_to([-3.3, 0.45, 0])
        hat_l = chip(f"the hat: {ROLE_NAME}", ID_C, size=22, fill=0.06).move_to([-1.3, 2.7, 0])
        ctag2 = course_chip("AC215 L13 21:05", "Who submits, who runs").to_corner(UR, buff=0.6)
        duties = VGroup(chip("reads S3", STORE_C, size=20, mono_font=False, fill=0.1),
                        chip("pulls the image", KITCHEN_C, size=20, mono_font=False, fill=0.1),
                        chip("writes the logs", S.GREY, size=20, mono_font=False, fill=0.1))
        duties.arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([4.5, -1.55, 0])
        duty_lines = VGroup(*[Line(rb.body.get_bottom(), d.get_top(), color=S.GREY_DARK, stroke_width=2)
                              for d in duties[:1]])
        gate = Line([0.9, -0.5, 0], [0.9, 1.6, 0], color=S.WHITE, stroke_width=7)
        gate_l = mono("iam:PassRole", 22, ARROW_C).next_to(gate, UP, buff=0.12)
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(me), FadeIn(me_l), FadeIn(rb), FadeIn(rb_l), run_time=0.6)
            self.play(FadeIn(hat, shift=DOWN * 0.2), FadeIn(hat_l), run_time=0.5)
            vo.wait_until("You ask for the job")
            env = Rectangle(width=0.5, height=0.34, stroke_color=ARROW_C, stroke_width=2).set_fill(ARROW_C, 0.3)
            env.move_to(me.get_right() + RIGHT * 0.3 + DOWN * 1.1)
            self.play(FadeIn(env), run_time=0.2)
            self.play(env.animate.move_to(rb.body.get_left() + LEFT * 0.4 + DOWN * 0.6), run_time=1.0)
            nr = serif("but the job does not run as you", 22, S.WHITE).move_to([0, -1.0, 0])
            self.play(FadeOut(env), FadeIn(nr), run_time=0.5)
            vo.wait_until("It runs as the execution role")
            ghost = hat.copy().set_stroke(opacity=0.35).set_fill(opacity=0.05).move_to(rb.head.get_top() + UP * 0.35)
            self.play(FadeIn(ghost), run_time=0.4)
            vo.wait_until("which reads S3")
            self.play(LaggedStart(*[FadeIn(d, shift=UP * 0.1) for d in duties], lag_ratio=0.45), run_time=1.6)
            vo.wait_until("Handing that hat over")
            self.play(FadeOut(nr), Create(gate), FadeIn(gate_l), FadeIn(ctag2), run_time=0.6)
            vo.wait_until("On November eleventh")
            home = hat.get_center()
            self.play(hat.animate.move_to([0.45, 0.6, 0]), run_time=0.7, rate_func=rate_functions.rush_into)
            refused = VGroup(stamp("11-11 · refused", ERR_C, size=22, angle=0.08),
                             serif("first submit refused at iam:PassRole", 22, ERR_C)).arrange(DOWN, buff=0.15)
            refused.move_to([-3.0, -1.8, 0])
            self.play(Flash(gate, color=ERR_C), gate.animate.set_color(ERR_C), hat.animate.set_color(ERR_C),
                      run_time=0.4)
            self.play(hat.animate(path_arc=0.5).move_to(home).set_color(ID_C), FadeIn(refused, scale=1.2),
                      run_time=0.7)
            vo.wait_until("The same day")
            nadir = born_on("11-11", "Nadir", "8f742a8 · PassRole → sagemaker.amazonaws.com")
            nadir.move_to([-1.0, -3.15, 0])
            if nadir.get_left()[0] < -6.5:
                nadir.shift(RIGHT * (-6.5 - nadir.get_left()[0]))
            psrc = evidence_tag("code", "ac215-permission-set.json:136-148").move_to([-2.6, -2.2, 0])
            self.play(FadeOut(refused), FadeIn(nadir, shift=UP * 0.15), FadeIn(psrc), run_time=0.6)
            self.play(gate.animate.set_color(NADIR_C).set_opacity(0.35), gate_l.animate.set_color(NADIR_C),
                      run_time=0.5)
            vo.wait_until("and the hat went through")
            self.play(hat.animate(path_arc=-0.6).move_to(rb.head.get_top() + UP * 0.35), run_time=1.1)
            self.remove(ghost)
            self.play(Flash(rb, color=PASS_C), *[d.animate.set_opacity(1) for d in duties],
                      FadeIn(label_mark(True).next_to(rb, LEFT, buff=0.3)), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
