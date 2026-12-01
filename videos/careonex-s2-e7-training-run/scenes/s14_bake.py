"""S14 · From S3 to a Docker layer (ModelConveyor, beat 1).

0. A belt right → left. The job's model.tar.gz (S3, job output) rides to a teammate's laptop
   (`just rerank fetch --eval-run marco1 --with-model`: download, unpack into 9 files), then a PINK arrow publishes the
   folder back to S3 under reranker/models/<job>/model/ (9 files, 91.6 MB, published 2026-11-12;
   training-run.md:90-91). The publish command is not in the docs: INFERRED.
1. A deployer syncs that folder down (deploy/retrieve/README.md:314) and runs docker build with it as the build
   context: layers rise (python:3.12-slim → uv → deps (+ the cross-encoder extra) → our code → the model folder,
   GREEN, on top); a tag sticker <job>-<commit> (README:323-337). Chip "Dockerfile, HF_HUB_OFFLINE, why bake: E8";
   course chip AC215 L2 18:47.
2. Traceability: a folder without careonex_reranker.json bounces off retrieve (cross_encoder_reranker.py:112-124,
   read_model_info) with the code's own sentence. Who-runs-where reprise: cross_encoder_reranker.py lit in retrieve.
3. Every hop is a person running a command (no CD, E11); 11-12 01:25–01:36 UTC the live service switched
   (README:326-337); the image leaves through the dashed "ECR → ECS (E8)" door.
"""

from manim import *

from explainer import style as S
from explainer.components import person_icon
from explainer.scene import VoiceScene

from common import (ARROW_C, ERR_C, JOB, NARRATION, OUR_C, PASS_C, QUESTION_C, STORE_C, chip, course_tag,
                    evidence_tag, inferred, mark_bad, mark_ok, mono, sans, serif)
from s10_pipeline import hop_strip

SAY = NARRATION["S14"]

BELT_Y = -0.9


def conveyor(x0: float = -6.4, x1: float = 6.4, y: float = BELT_Y) -> VGroup:
    top = Line([x0, y + 0.13, 0], [x1, y + 0.13, 0], color=S.GREY, stroke_width=3)
    bot = Line([x0, y - 0.13, 0], [x1, y - 0.13, 0], color=S.GREY, stroke_width=3)
    rollers = VGroup(*[Circle(radius=0.1, stroke_color=S.GREY_DARK, stroke_width=2).move_to([x, y, 0])
                       for x in np.arange(x0 + 0.2, x1, 0.55)])
    arrows = VGroup(*[Triangle(color=S.GREY_DARK, stroke_width=0).set_fill(S.GREY_DARK, 1).scale(0.07)
                      .rotate(PI / 2).move_to([x, y - 0.32, 0]) for x in np.arange(x0 + 0.8, x1, 2.4)])
    return VGroup(top, bot, rollers, arrows)


def small_laptop(width: float = 2.0, height: float = 1.25, color: str = S.GREY) -> VGroup:
    screen = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=color,
                              stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
    base = Polygon(screen.get_corner(DL) + DOWN * 0.05 + LEFT * 0.15, screen.get_corner(DR) + DOWN * 0.05 + RIGHT * 0.15,
                   screen.get_corner(DR) + DOWN * 0.2 + RIGHT * 0.3, screen.get_corner(DL) + DOWN * 0.2 + LEFT * 0.3,
                   stroke_color=color, stroke_width=2.5)
    g = VGroup(screen, base)
    g.screen = screen
    return g


def tarball(h: float = 0.8, color: str = STORE_C) -> VGroup:
    w = h * 0.8
    page = Polygon([-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2 - 0.18, 0], [w / 2 - 0.18, h / 2, 0],
                   [-w / 2, h / 2, 0], stroke_color=color, stroke_width=2.5).set_fill(color, 0.45)
    band = Line([-w / 2, 0, 0], [w / 2, 0, 0], color=S.BG, stroke_width=4)
    return VGroup(page, band)


def mini_file(color: str = STORE_C) -> VGroup:
    return Rectangle(width=0.2, height=0.26, stroke_color=color, stroke_width=1.5).set_fill(color, 0.55)


def slab(label: str, color: str, width: float = 5.4, height: float = 0.46, size: float = 20,
         text_color: str = S.WHITE) -> VGroup:
    if "\n" in label:
        height = height * 1.8
    r = RoundedRectangle(width=width, height=height, corner_radius=0.06, stroke_color=color,
                         stroke_width=2).set_fill(color, 0.3)
    t = sans(label, size, text_color)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    t.move_to(r)
    return VGroup(r, t)


def model_folder_icon(width: float = 1.3, height: float = 0.95) -> VGroup:
    body = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=STORE_C,
                            stroke_width=2.5).set_fill(STORE_C, 0.2)
    tab = Polygon([0, 0, 0], [0.55, 0, 0], [0.45, 0.14, 0], [0.08, 0.14, 0], stroke_color=STORE_C,
                  stroke_width=2.5).set_fill(STORE_C, 0.35)
    tab.next_to(body, UP, buff=0).align_to(body, LEFT).shift(RIGHT * 0.1)
    return VGroup(body, tab)


class ModelConveyor(VoiceScene):
    def construct(self):
        trk = hop_strip(6)
        belt = conveyor()

        # 0 ---------------------------------------------------------------- fetch, unpack, publish
        src = tarball(0.85).move_to([4.9, BELT_Y + 0.6, 0])
        src_l = VGroup(sans("S3 · the job's output", 20, STORE_C),
                       mono("…/marco1/<job>/output/model.tar.gz", 20, S.GREY)).arrange(DOWN, buff=0.06)
        src_l.move_to([4.1, BELT_Y - 0.75, 0])
        src_l.align_to([6.45, 0, 0], RIGHT)
        lap = small_laptop().move_to([0.2, BELT_Y + 0.85, 0])
        lap_l = sans("a teammate's laptop", 20, S.GREY).move_to([0.2, BELT_Y - 0.55, 0])
        cmd = VGroup(mono("$", 22, S.GREY), mono("just rerank fetch --eval-run marco1 --with-model", 22, S.WHITE))
        cmd.arrange(RIGHT, buff=0.15).move_to([0, -2.55, 0])
        cmd_note = sans("download, then unpack", 20, S.GREY).next_to(cmd, DOWN, buff=0.12)
        fold = RoundedRectangle(width=6.9, height=1.95, corner_radius=0.14, stroke_color=STORE_C,
                                stroke_width=2.5).set_fill(STORE_C, 0.06).move_to([-2.9, 1.6, 0])
        fold_tab = Polygon([0, 0, 0], [1.2, 0, 0], [1.0, 0.2, 0], [0.15, 0.2, 0], stroke_color=STORE_C,
                           stroke_width=2.5).set_fill(STORE_C, 0.25)
        fold_tab.next_to(fold, UP, buff=0).align_to(fold, LEFT).shift(RIGHT * 0.25)
        fold_l = VGroup(sans("S3 · for serving", 20, STORE_C), mono("reranker/models/", 20, STORE_C),
                        mono(f"{JOB}/model/", 20, STORE_C)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        fold_l.move_to(fold).align_to(fold, LEFT).align_to(fold, UP).shift(RIGHT * 0.25 + DOWN * 0.15)
        fold_n = serif("9 files · 91.6 MB · published 2026-11-12", 22, S.WHITE)
        fold_n.next_to(fold_l, DOWN, buff=0.12).align_to(fold_l, LEFT)
        pub = CurvedArrow(lap.get_top() + UP * 0.1, fold.get_right() + DOWN * 0.3, angle=PI / 3, color=ARROW_C,
                          stroke_width=4)
        pub_l = sans("publish for serving", 22, ARROW_C).move_to([2.9, 1.35, 0])
        inf = inferred("command not in the docs").move_to([3.6, 2.35, 0])
        notes_tag = evidence_tag("notes", "training-run.md").move_to([-3.5, 0.2, 0])
        files = VGroup(*[mini_file() for _ in range(9)]).arrange_in_grid(3, 3, buff=0.08)
        files.move_to(lap.screen)
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), Create(belt), run_time=0.8)
            self.play(FadeIn(src, shift=DOWN * 0.2), FadeIn(src_l), run_time=0.5)
            vo.wait_until("It is a folder")
            self.play(Indicate(src, color=STORE_C), run_time=0.6)
            vo.wait_until("A person fetches")
            self.play(FadeIn(lap), FadeIn(lap_l), FadeIn(cmd, shift=UP * 0.1), run_time=0.5)
            self.play(src.animate.move_to([0.2, BELT_Y + 0.55, 0]), run_time=1.2, rate_func=linear)
            self.play(src.animate.move_to(lap.screen.get_center()).scale(0.7), run_time=0.4)
            vo.wait_until("and unpacks it")
            self.play(FadeIn(cmd_note), FadeOut(src, scale=1.5),
                      LaggedStart(*[FadeIn(f, scale=0.3) for f in files], lag_ratio=0.1), run_time=0.9)
            vo.wait_until("Then the folder is published")
            self.play(FadeIn(fold), FadeIn(fold_tab), FadeIn(fold_l), run_time=0.5)
            self.play(Create(pub), FadeIn(pub_l), FadeIn(inf), run_time=0.7)
            dest = VGroup(*[mini_file() for _ in range(9)]).arrange(RIGHT, buff=0.08)
            dest.move_to(fold.get_corner(DR) + LEFT * (dest.width / 2 + 0.25) + UP * 0.3)
            self.play(LaggedStart(*[MoveAlongPath(f, ArcBetweenPoints(f.get_center(), d.get_center(), angle=PI / 3))
                                    for f, d in zip(files, dest)], lag_ratio=0.08), run_time=1.4)
            vo.wait_until("nine files")
            self.play(FadeIn(fold_n), FadeIn(notes_tag), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(src_l, lap, lap_l, cmd, cmd_note, pub, pub_l, inf, notes_tag, fold, fold_tab, fold_l,
                                 fold_n, files)), run_time=0.5)

        # 1 ---------------------------------------------------------------- sync down, docker build, the top layer
        ficon = model_folder_icon().move_to([5.0, 1.55, 0])
        ficon_l = VGroup(sans("the model folder", 20, STORE_C), mono("…/<job>/model/", 20, S.GREY)).arrange(
            DOWN, buff=0.05).next_to(ficon, DOWN, buff=0.12)
        dep = small_laptop().move_to([2.0, BELT_Y + 0.85, 0])
        dep_l = sans("a deployer's laptop", 20, S.GREY).move_to([2.0, BELT_Y - 0.55, 0])
        sync = Arrow(ficon.get_left() + DOWN * 0.1, dep.get_top() + RIGHT * 0.3, buff=0.1, color=ARROW_C,
                     stroke_width=3)
        sync_l = sans("aws s3 sync (down)", 20, ARROW_C).move_to([2.55, 1.5, 0])
        build = VGroup(mono("$", 22, S.GREY), mono("docker build", 22, S.WHITE),
                       sans("with the model folder as the build context", 22, S.GREY)).arrange(RIGHT, buff=0.15)
        build.move_to([0, -2.55, 0])
        layers = [("python:3.12-slim", S.GREY), ("uv", S.GREY),
                  ("deps + the cross-encoder extra\n(CPU torch, sentence-transformers)", S.GREY),
                  ("our code: careonex_retrieve", OUR_C), ("the model folder", STORE_C)]
        stack = VGroup(*[slab(t, c) for t, c in layers]).arrange(UP, buff=0.05)
        stack.move_to([-3.5, 0, 0]).align_to([0, BELT_Y + 0.15, 0], DOWN)
        top_lab = sans("top layer", 20, STORE_C).next_to(stack[4], RIGHT, buff=0.15)
        tag = VGroup(mono(JOB, 20, S.BG), mono("-<commit>", 20, S.BG)).arrange(RIGHT, buff=0.0)
        tag_bg = RoundedRectangle(width=tag.width + 0.3, height=tag.height + 0.22, corner_radius=0.08,
                                  stroke_width=0).set_fill(QUESTION_C, 0.95)
        tag_bg.move_to(tag)
        sticker = VGroup(tag_bg, tag).next_to(stack, UP, buff=0.2).align_to(stack, LEFT)
        pins = serif("one tag pins both the code and the model", 24, QUESTION_C).move_to([0, -3.25, 0])
        e8 = chip("the Dockerfile, HF_HUB_OFFLINE and why we bake: E8", S.GREY, size=20, mono_font=False, fill=0.05)
        course = VGroup(course_tag("AC215 L2 18:47"), serif("“The layer cache”", 20, S.GREY)).arrange(
            DOWN, buff=0.06, aligned_edge=RIGHT)
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(ficon), FadeIn(ficon_l), FadeIn(dep), FadeIn(dep_l), run_time=0.5)
            self.play(GrowArrow(sync), FadeIn(sync_l), run_time=0.5)
            mf = ficon.copy()
            self.play(mf.animate.move_to(dep.screen).scale(0.6), run_time=0.6)
            vo.wait_until("and builds")
            self.play(FadeIn(build, shift=UP * 0.1), run_time=0.4)
            for s in stack[:4]:
                self.play(FadeIn(s, shift=UP * 0.3), run_time=0.3)
            target = stack[4].get_center()
            stack[4].move_to(dep.screen)
            self.play(FadeOut(mf), FadeIn(stack[4]), run_time=0.2)
            self.play(stack[4].animate.move_to(target), path_arc=PI / 4, run_time=0.8)
            self.play(FadeIn(top_lab), Indicate(stack[4], color=STORE_C), run_time=0.5)
            vo.wait_until("So one image tag")
            self.play(FadeIn(sticker, shift=DOWN * 0.2), FadeIn(pins), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.9))
            e8.move_to([2.6, 2.55, 0])
            course.move_to([3.4, -1.9, 0])
            self.play(FadeOut(build), FadeIn(e8), FadeIn(course), run_time=0.5)
        big = VGroup(stack, top_lab, sticker)
        image = VGroup(*[RoundedRectangle(width=1.6, height=0.2, corner_radius=0.04, stroke_color=c,
                                          stroke_width=1.5).set_fill(c, 0.4) for _, c in layers]).arrange(UP, buff=0.03)
        image.add(sans("retrieve image", 20, S.WHITE).next_to(image, UP, buff=0.1))
        image.move_to([-4.6, 0, 0]).align_to([0, BELT_Y + 0.15, 0], DOWN)
        self.play(FadeOut(VGroup(ficon, ficon_l, dep, dep_l, sync, sync_l, pins, e8, course)),
                  ReplacementTransform(big, image), run_time=0.7)

        # 2 ---------------------------------------------------------------- the birth certificate
        ret = RoundedRectangle(width=4.9, height=2.6, corner_radius=0.15, stroke_color=OUR_C,
                               stroke_width=3).set_fill(OUR_C, 0.08).move_to([3.95, 0.75, 0])
        ret_l = VGroup(sans("CONTAINER", 20, OUR_C), mono("retrieve", 24, S.WHITE)).arrange(DOWN, buff=0.06)
        ret_l.move_to(ret.get_top() + DOWN * 0.45)
        ret_f = mono("cross_encoder_reranker.py", 20, OUR_C).move_to(ret.get_center() + DOWN * 0.2)
        ret_fn = mono("read_model_info()", 20, S.GREY).next_to(ret_f, DOWN, buff=0.12)
        door = Line(ret.get_left() + UP * 0.6, ret.get_left() + DOWN * 0.6, color=S.WHITE, stroke_width=5)
        good = VGroup(model_folder_icon(1.1, 0.8), chip("careonex_reranker.json", STORE_C, size=20, fill=0.2))
        good.arrange(DOWN, buff=0.1).move_to([-0.6, 1.4, 0])
        bad = model_folder_icon(1.1, 0.8).move_to([-0.6, 0.4, 0])
        bad_l = sans("no careonex_reranker.json", 20, ERR_C).next_to(bad, DOWN, buff=0.1)
        ok = mark_ok(0.4, PASS_C)
        no = mark_bad(0.36, ERR_C)
        quote = serif("“serving a model whose run and data cannot be traced is not allowed”", 24, S.WHITE)
        quote.move_to([0.6, -2.15, 0])
        q_tag = evidence_tag("code", "cross_encoder_reranker.py · read_model_info").move_to([0.6, -2.85, 0])
        who = VGroup(*[chip(t, c, size=20, mono_font=False, fill=f) for t, c, f in
                       (("laptop", S.GREY, 0.03), ("rented GPU", S.GREY, 0.03), ("retrieve", OUR_C, 0.3))])
        who.arrange(RIGHT, buff=0.12)
        who_h = sans("who runs where:", 20, S.GREY)
        who_g = VGroup(who_h, who).arrange(RIGHT, buff=0.2).move_to([0, 2.55, 0])
        who[0].set_opacity(0.5)
        who[1].set_opacity(0.5)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(ret), FadeIn(ret_l), FadeIn(who_g), run_time=0.5)
            self.play(FadeIn(ret_f), FadeIn(ret_fn), Create(door), Indicate(who[2]), run_time=0.6)
            vo.wait_until("checks the birth certificate")
            self.play(FadeIn(good, shift=RIGHT * 0.3), run_time=0.4)
            self.play(good.animate.move_to(door.get_center() + LEFT * (good.width / 2 + 0.1)), run_time=0.7)
            ok.move_to(ret.get_corner(UR) + DL * 0.4)
            self.play(FadeIn(ok, scale=1.5), FadeOut(good), run_time=0.4)
            vo.wait_until("A model folder that cannot")
            self.play(FadeIn(bad, shift=RIGHT * 0.3), FadeIn(bad_l), run_time=0.4)
            bad_g = VGroup(bad, bad_l)
            self.play(bad_g.animate.shift(RIGHT * (door.get_center()[0] - 0.45 - bad.get_center()[0])),
                      run_time=0.5)
            no.move_to(door.get_center() + LEFT * 0.45 + UP * 0.6)
            self.play(bad_g.animate.shift(LEFT * 1.5).set_opacity(0.5), FadeIn(no, scale=1.6),
                      door.animate.set_color(ERR_C), run_time=0.5)
            vo.wait_until("is refused")
            self.play(FadeIn(quote, shift=UP * 0.1), FadeIn(q_tag), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.3))
        self.play(FadeOut(VGroup(ret, ret_l, ret_f, ret_fn, door, bad, bad_l, ok, no, quote, q_tag, who_g)),
                  run_time=0.5)

        # 3 ---------------------------------------------------------------- every hop is a person; out the door
        hops = [("fetch", 4.4), ("publish", 1.6), ("sync + build", -1.2), ("push: E8", -3.9)]
        people = VGroup()
        for name, x in hops:
            p = person_icon(S.GREY, height=0.5).move_to([x, BELT_Y + 2.35, 0])
            lab = sans(name, 20, S.GREY).next_to(p, UP, buff=0.08)
            people.add(VGroup(p, lab))
        cap = serif("Every hop here is a person running a command: no CD (E11)", 26, S.WHITE).move_to([0, 2.45, 0])
        door2 = DashedVMobject(RoundedRectangle(width=1.4, height=2.0, corner_radius=0.08, stroke_color=S.GREY,
                                                stroke_width=2.5), num_dashes=40).move_to([-5.3, BELT_Y + 0.95, 0])
        door2_l = VGroup(sans("ECR → ECS", 20, S.GREY), sans("(E8)", 20, S.GREY)).arrange(DOWN, buff=0.04)
        door2_l.next_to(door2, UP, buff=0.12)
        line1 = serif("11-12 · 01:25–01:36 UTC", 24, QUESTION_C)
        line2 = serif("the live service switched from the laptop model to this one", 24, S.WHITE)
        tl = VGroup(line1, line2).arrange(DOWN, buff=0.08).move_to([0.8, -2.55, 0])
        how = chip("how: E8", S.GREY, size=20, mono_font=False, fill=0.05)
        tl_tag = VGroup(evidence_tag("notes", "deploy/retrieve/README.md"), how).arrange(RIGHT, buff=0.3)
        tl_tag.move_to([0.8, -3.35, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(image.animate.move_to([2.2, 0, 0]).align_to([0, BELT_Y + 0.15, 0], DOWN), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(p, shift=DOWN * 0.15) for p in people], lag_ratio=0.2),
                      FadeIn(cap), run_time=1.2)
            vo.wait_until("There is no automatic")
            self.play(Indicate(cap, color=QUESTION_C, scale_factor=1.05), run_time=0.7)
            vo.wait_until("In the early hours")
            self.play(FadeIn(tl, shift=UP * 0.1), FadeIn(tl_tag), run_time=0.6)
            vo.wait_until("How the image travels")
            self.play(Create(door2), FadeIn(door2_l), run_time=0.5)
            self.play(image.animate.move_to([-5.3, 0, 0]).align_to([0, BELT_Y + 0.15, 0], DOWN), run_time=1.6,
                      rate_func=linear)
            self.play(image.animate.shift(LEFT * 1.0).set_opacity(0), door2.animate.set_color(ARROW_C), run_time=0.6)
            self.play(Indicate(trk[1], color=ARROW_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
