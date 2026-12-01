"""S07 · The drawers and the meter (OptMlDrawers + V-N reprise).

0. /opt/ml as a hotel-room cabinet: SageMaker fills the three input drawers from S3 (PINK arrow) and unpacks the
   recipe card into code/ before our script arrives (train.py:6-9, :206-216).
1. The guest (our script, BLUE) finds drawers by SM_* plates, fills model/ (9 files) and output/data/; the RED
   output/failure slot (train.py:357-366).
2. Checkout: housekeeping zips model/ and output/data/, carries them to S3, wipes the room; the stopwatch stops.
3. V-N timeline again + pie inset (≈ 223 s boot+pull · ≈ 97 s training · upload), INFERRED billing window.
4. The training slice: the job's log lines (ILLUSTRATION), fp16 caption, GPU 44 s vs laptop CPU 1,102 s (25×).
5. The account's first reranker job (11-04, BGE) failed after 1,335 billed s; ours saves the best epoch as it goes.
6. Quick check q4 (INFERRED · A4). 7. Two meanings of "serverless".
"""

import math

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ARROW_C, BILLED_S, ERR_C, EPOCHS_S, KITCHEN_C, LAPTOP_EPOCHS_S, MONEY_C, NARRATION, OK_C,
                    OUR_C, PASS_C, RECIPE_C, STORE_C, TRACK, VAL_NDCG_BY_EPOCH, answer_card, chip, coin,
                    evidence_tag, inferred, label_mark, mono, quick_check, sans, serif, stamp, stopwatch,
                    text_panel, training_timeline)

SAY = NARRATION["S07"]


def hop_strip(active: int) -> VGroup:
    """Compact journey tracker: eight hop dots (passed GREY, current PINK) and the current hop's name."""
    dots = VGroup(*[Circle(radius=0.1 if i == active else 0.075, stroke_width=2,
                           stroke_color=ARROW_C if i == active else S.GREY).set_fill(
        ARROW_C if i == active else S.GREY, 1 if i <= active else 0) for i in range(len(TRACK))])
    dots.arrange(RIGHT, buff=0.3)
    links = VGroup(*[Line(a.get_right(), b.get_left(), color=S.GREY_DARK, stroke_width=2)
                     for a, b in zip(dots, dots[1:])])
    lab = sans(f"hop {active + 1} of {len(TRACK)} · {TRACK[active]}", 22, ARROW_C)
    return VGroup(VGroup(links, dots), lab).arrange(RIGHT, buff=0.35).move_to([0, 3.35, 0])


def drawer_row(path: str, plate: str, y: float, color: str = S.GREY, x_left: float = -5.9,
               width: float = 3.9) -> VGroup:
    front = RoundedRectangle(width=width, height=0.56, corner_radius=0.06, stroke_color=color,
                             stroke_width=2).set_fill(S.GREY_DARKER, 1)
    front.move_to([x_left + width / 2, y, 0])
    handle = Line(LEFT * 0.22, RIGHT * 0.22, color=color, stroke_width=4).move_to(front.get_right() + LEFT * 0.4)
    name = mono(path, 22, S.WHITE).move_to(front).align_to(front, LEFT).shift(RIGHT * 0.18)
    g = VGroup(front, handle, name)
    g.front, g.handle, g.name = front, handle, name
    g.plate = None
    if plate:
        p = chip(plate, MONEY_C, size=20, fill=0.15).next_to(front, RIGHT, buff=0.15)
        g.plate = p
    return g


def doc(color: str, w: float = 0.26, h: float = 0.32) -> VGroup:
    r = Polygon([-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2 - 0.08, 0], [w / 2 - 0.08, h / 2, 0],
                [-w / 2, h / 2, 0], stroke_color=color, stroke_width=2).set_fill(color, 0.35)
    return VGroup(r)


def guest(color: str = OUR_C) -> VGroup:
    head = Circle(radius=0.22, stroke_color=color, stroke_width=3).set_fill(color, 0.2)
    body = RoundedRectangle(width=0.8, height=0.6, corner_radius=0.18, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.15).next_to(head, DOWN, buff=0.05)
    return VGroup(head, body)


def open_close(scene, d: VGroup, run_time: float = 0.5):
    scene.play(d.animate.shift(RIGHT * 0.35), run_time=run_time / 2)
    scene.play(d.animate.shift(LEFT * 0.35), run_time=run_time / 2)


class OptMlDrawers(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- the cabinet and the input drawers
        trk = hop_strip(3)
        spec = [("input/data/train", "SM_CHANNEL_TRAIN"), ("input/data/val", "SM_CHANNEL_VAL"),
                ("input/data/test", "SM_CHANNEL_TEST"), ("code/", ""), ("model/", "SM_MODEL_DIR"),
                ("output/data/", "SM_OUTPUT_DATA_DIR"), ("output/failure", "SM_OUTPUT_DIR")]
        ys = [2.05 - i * 0.68 for i in range(len(spec))]
        drawers = [drawer_row(p, pl, y, color=ERR_C if p == "output/failure" else S.GREY)
                   for (p, pl), y in zip(spec, ys)]
        body = RoundedRectangle(width=4.35, height=ys[0] - ys[-1] + 0.95, corner_radius=0.12,
                                stroke_color=S.GREY, stroke_width=3).set_fill(S.BG, 1)
        body.move_to([drawers[0].front.get_center()[0], (ys[0] + ys[-1]) / 2, 0])
        cab_l = VGroup(mono("/opt/ml", 30, S.WHITE), sans("a hotel room with labelled drawers", 22, S.GREY))
        cab_l.arrange(RIGHT, buff=0.3).next_to(body, UP, buff=0.12).align_to(body, LEFT)
        cab = VGroup(body, *[VGroup(d.front, d.handle, d.name) for d in drawers])
        plates = VGroup(*[d.plate for d in drawers if d.plate is not None])
        s3 = VGroup(RoundedRectangle(width=2.2, height=1.4, corner_radius=0.15, stroke_color=STORE_C,
                                     stroke_width=3).set_fill(STORE_C, 0.1), sans("S3", 28, STORE_C))
        s3[1].move_to(s3[0])
        s3.move_to([5.0, 1.3, 0])
        chans = VGroup(*[chip(c, STORE_C, size=20, fill=0.15) for c in ("train", "val", "test")])
        chans.arrange(DOWN, buff=0.1).next_to(s3, DOWN, buff=0.15)
        pipe = Arrow(s3[0].get_left(), [0.95, 1.4, 0], buff=0.1, color=ARROW_C, stroke_width=4)
        before = sans("before our code arrives", 22, ARROW_C).next_to(pipe, UP, buff=0.12).shift(LEFT * 0.45)
        card = VGroup(RoundedRectangle(width=1.0, height=0.62, corner_radius=0.06, stroke_color=RECIPE_C,
                                       stroke_width=2.5).set_fill(RECIPE_C, 0.2),
                      mono("tar.gz", 20, S.WHITE))
        card[1].move_to(card[0])
        card.move_to([5.0, -1.6, 0])
        card_l = sans("the recipe card", 22, RECIPE_C).next_to(card, DOWN, buff=0.12)
        code_note = sans("← entry script + our package", 20, RECIPE_C).next_to(drawers[3].front, RIGHT, buff=0.2)
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.5)
            vo.wait_until("SageMaker promises")
            self.play(FadeIn(body), LaggedStart(*[FadeIn(VGroup(d.front, d.handle, d.name), shift=RIGHT * 0.2)
                                                  for d in drawers], lag_ratio=0.12), FadeIn(cab_l), run_time=1.4)
            vo.wait_until("Before our code arrives")
            self.play(FadeIn(s3), FadeIn(chans), run_time=0.5)
            self.play(GrowArrow(pipe), FadeIn(before), run_time=0.6)
            vo.wait_until("one per channel")
            for i in range(3):
                f = doc(STORE_C).move_to(chans[i])
                self.add(f)
                self.play(f.animate.move_to(pipe.get_end()), drawers[i].animate.shift(RIGHT * 0.35), run_time=0.5)
                self.play(f.animate.move_to(drawers[i].front.get_center() + RIGHT * 0.9).scale(0.7),
                          drawers[i].front.animate.set_stroke(STORE_C), run_time=0.4)
                self.remove(f)
                self.play(drawers[i].animate.shift(LEFT * 0.35), run_time=0.25)
            vo.wait_until("and unpacks the recipe card")
            self.play(FadeIn(card, shift=UP * 0.2), FadeIn(card_l), run_time=0.4)
            lab_t = card[1]
            card.remove(lab_t)
            self.remove(lab_t)
            self.play(card.animate.move_to(drawers[3].front.get_center() + RIGHT * 0.9).scale(0.55),
                      drawers[3].animate.shift(RIGHT * 0.35), FadeOut(card_l), run_time=0.9)
            drawers[3].front.set_stroke(RECIPE_C)
            self.play(FadeOut(card, scale=0.3), drawers[3].animate.shift(LEFT * 0.35), FadeIn(code_note),
                      run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- the guest works
        g = guest().move_to([7.5, -1.2, 0])
        g_l = sans("our script", 22, OUR_C)
        model_note = sans("9 files · careonex_reranker.json on top", 22, STORE_C)
        out_note = sans("metrics.json · scores.test.jsonl · wandb/offline-run-…", 22, STORE_C)
        fail_note = sans("first 1,024 characters → FailureReason on the job's page", 22, ERR_C)
        for n in (model_note, out_note, fail_note):
            n.move_to([0, -3.15, 0])
        src = evidence_tag("code", "train.py:6-9 · :206-216 · :357-366").move_to([3.0, -2.5, 0])
        src.align_to(np.array([6.45, 0, 0]), RIGHT)
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(pipe, before, code_note)), FadeOut(chans), run_time=0.4)
            self.play(g.animate.move_to([3.8, -1.2, 0]), run_time=0.8)
            g_l.next_to(g, DOWN, buff=0.12)
            self.play(FadeIn(g_l), run_time=0.3)
            vo.wait_until("through an environment variable")
            self.play(LaggedStart(*[FadeIn(p, shift=LEFT * 0.15) for p in plates], lag_ratio=0.12),
                      FadeIn(src), run_time=1.2)
            vo.wait_until("It leaves the trained model")
            self.play(Indicate(drawers[4].plate, color=MONEY_C), drawers[4].animate.shift(RIGHT * 0.35),
                      run_time=0.5)
            files = VGroup(*[doc(STORE_C) for _ in range(9)]).arrange(RIGHT, buff=0.06).next_to(g, LEFT, buff=0.2)
            self.play(LaggedStart(*[FadeIn(f, scale=0.5) for f in files], lag_ratio=0.08), run_time=0.6)
            self.play(LaggedStart(*[f.animate.move_to(drawers[4].front.get_center() + RIGHT * (0.6 + 0.08 * k))
                                    .scale(0.6) for k, f in enumerate(files)], lag_ratio=0.06),
                      FadeIn(model_note), run_time=1.0)
            self.remove(*files)
            drawers[4].front.set_stroke(STORE_C)
            self.play(drawers[4].animate.shift(LEFT * 0.35),
                      run_time=0.3)
            vo.wait_until("and its scores and logs")
            self.play(FadeOut(model_note), drawers[5].animate.shift(RIGHT * 0.35), run_time=0.4)
            outs = VGroup(*[doc(STORE_C) for _ in range(3)]).arrange(RIGHT, buff=0.06).next_to(g, LEFT, buff=0.2)
            self.play(FadeIn(outs), FadeIn(out_note), run_time=0.3)
            self.play(LaggedStart(*[f.animate.move_to(drawers[5].front.get_center() + RIGHT * 0.9).scale(0.6)
                                    for f in outs], lag_ratio=0.15), run_time=0.8)
            self.remove(*outs)
            drawers[5].front.set_stroke(STORE_C)
            self.play(drawers[5].animate.shift(LEFT * 0.35),
                      run_time=0.3)
            vo.wait_until("If it fails")
            self.play(FadeOut(out_note), Indicate(drawers[6], color=ERR_C, scale_factor=1.06), run_time=0.6)
            slip = doc(ERR_C).next_to(g, LEFT, buff=0.2)
            self.play(FadeIn(slip), run_time=0.2)
            self.play(slip.animate.move_to(drawers[6].front.get_center() + RIGHT * 0.9).scale(0.6), run_time=0.6)
            self.play(FadeOut(slip), FadeIn(fail_note), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- checkout
        hk = VGroup(RoundedRectangle(width=2.5, height=0.6, corner_radius=0.12, stroke_color=KITCHEN_C,
                                     stroke_width=3).set_fill(KITCHEN_C, 0.15), sans("housekeeping", 22, KITCHEN_C))
        hk[1].move_to(hk[0])
        hk.move_to([2.55, 0.35, 0])
        z1 = chip("model.tar.gz", STORE_C, size=20, fill=0.25)
        z2 = chip("output.tar.gz", STORE_C, size=20, fill=0.25)
        z1.move_to([3.0, drawers[4].front.get_center()[1], 0])
        z2.move_to([3.0, drawers[5].front.get_center()[1], 0])
        sw = stopwatch(radius=0.55, label=f"{BILLED_S} s", size=28).move_to([5.0, -2.35, 0])
        stopped = sans("meter stops", 22, MONEY_C).next_to(sw.ring, DOWN, buff=0.12).shift(RIGHT * 0.5)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(g, g_l, fail_note, src)), FadeIn(hk, shift=LEFT * 0.2), FadeIn(sw), run_time=0.6)
            sw_spin = sw.hand.animate(rate_func=linear).rotate(-2 * PI, about_point=sw.ring.get_center())
            vo.wait_until("housekeeping zips")
            self.play(FadeIn(z1, shift=RIGHT * 1.5), FadeIn(z2, shift=RIGHT * 1.5), sw_spin, run_time=0.9)
            vo.wait_until("carries them to S3")
            arc = ArcBetweenPoints(z1.get_right(), s3.get_bottom() + LEFT * 0.4, angle=0.6)
            arc2 = ArcBetweenPoints(z2.get_right(), s3.get_bottom() + RIGHT * 0.3, angle=0.6)
            self.play(MoveAlongPath(z1, arc), MoveAlongPath(z2, arc2),
                      sw.hand.animate(rate_func=linear).rotate(-2 * PI, about_point=sw.ring.get_center()),
                      run_time=1.2)
            self.play(z1.animate.move_to(s3[0].get_center() + DOWN * 0.95), z2.animate.move_to(
                s3[0].get_center() + DOWN * 1.45), run_time=0.4)
            vo.wait_until("and wipes the room")
            self.play(*[d.front.animate.set_stroke(S.GREY_DARK) for d in drawers],
                      *[d.name.animate.set_opacity(0.35) for d in drawers], plates.animate.set_opacity(0.3),
                      run_time=0.8)
            vo.wait_until("Then the meter stops")
            self.play(FadeIn(stopped), Indicate(sw.readout, color=MONEY_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 3 ---------------------------------------------------------------- V-N again with a pie inset
        tl = training_timeline(width=11.4, y=1.5)
        for t in tl.ticks:
            t.scale(20 / 18)
        head = sans("one job, 2026-11-12 (UTC)", 22, S.GREY).move_to([0, 2.95, 0])
        R = 1.15
        pc = np.array([-3.6, -1.35, 0])
        parts = [(223, KITCHEN_C, "≈ 223 s  start + pull 9.9 GB"), (97, OUR_C, "≈ 97 s  training"),
                 (6, STORE_C, "≈ 6 s  upload")]
        tot = sum(p[0] for p in parts)
        sectors, legend = VGroup(), VGroup()
        ang = PI / 2
        for secs, col, lab in parts:
            a = -2 * PI * secs / tot
            sectors.add(Sector(radius=R, angle=a, start_angle=ang, color=col, fill_opacity=0.75,
                               stroke_width=1.5, stroke_color=S.BG).move_arc_center_to(pc))
            ang += a
            legend.add(VGroup(Square(0.22, stroke_width=0).set_fill(col, 0.9), sans(lab, 22, S.WHITE))
                       .arrange(RIGHT, buff=0.15))
        legend.arrange(DOWN, buff=0.18, aligned_edge=LEFT).next_to(pc, RIGHT, buff=R + 0.35)
        billed = sans("timestamps ≈ 320 s · billed 319 s", 22, MONEY_C).next_to(legend, DOWN, buff=0.25)
        billed.align_to(legend, LEFT)
        inf = inferred("billing window · capture A4").next_to(legend, UP, buff=0.3).align_to(legend, LEFT)
        seventy = serif("about 70 % of the bill was unpacking the kitchen", 28, KITCHEN_C).move_to([0, -3.05, 0])
        pct = sans("70 %", 24, S.BG, weight="BOLD").move_to(pc + np.array([0.45, -0.25, 0]) * 1.0)
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(head), Create(tl.axis), FadeIn(tl.ticks), run_time=0.6)
            self.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in tl.segs], lag_ratio=0.5), FadeIn(tl.labels),
                      run_time=1.6)
            vo.wait_until("As far as we can tell")
            br = Brace(VGroup(tl.segs[1], tl.segs[3]), DOWN, color=MONEY_C, buff=0.45)
            br_l = mono("billed 319 s", 22, MONEY_C).next_to(br, DOWN, buff=0.08)
            self.play(GrowFromCenter(br), FadeIn(br_l), run_time=0.7)
            vo.wait_until("three hundred and twenty seconds")
            self.play(FadeOut(br), FadeOut(br_l), run_time=0.3)
            self.play(LaggedStart(*[GrowFromPoint(s, pc) for s in sectors], lag_ratio=0.3),
                      LaggedStart(*[FadeIn(l) for l in legend], lag_ratio=0.3), FadeIn(billed), FadeIn(inf),
                      run_time=1.4)
            vo.wait_until("About seventy percent")
            self.play(sectors[0].animate.shift((np.array([-0.15, 0.0, 0]))), FadeIn(pct),
                      Indicate(tl.segs[1], color=KITCHEN_C, scale_factor=1.05), FadeIn(seventy, shift=UP * 0.1),
                      run_time=0.9)
            vo.wait_until("With a model this small")
            self.play(Circumscribe(legend[0], color=KITCHEN_C), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(head, sectors, legend, billed, inf, seventy, pct)), run_time=0.5)

        # 4 ---------------------------------------------------------------- the training slice zooms
        log = text_panel(["versions {…} cuda=True gpus=1 … instance=ml.g4dn.xlarge",
                          "training rows 2611 (positives 889, negatives 1722)",
                          "  pos_weight=1.9370 steps/epoch=164 fp16=True",
                          f"epoch 1  METRIC val_ndcg5={VAL_NDCG_BY_EPOCH[0]:.6f}",
                          f"epoch 2  METRIC val_ndcg5={VAL_NDCG_BY_EPOCH[1]:.6f}",
                          f"epoch 3  METRIC val_ndcg5={VAL_NDCG_BY_EPOCH[2]:.6f}"], size=22)
        log.move_to([0, 1.15, 0]).align_to(np.array([-6.4, 0, 0]), LEFT)
        ill = evidence_tag("illustration").move_to([5.3, 2.95, 0])
        fp = sans("fp16 = half-precision numbers, faster on a T4", 20, S.GREY)
        best = VGroup(label_mark(True), sans("best epoch kept", 22, PASS_C)).arrange(RIGHT, buff=0.12)
        ep_cap = sans("epoch = one pass over the data", 20, S.GREY)
        bars_y = -2.0
        gpu_w = 9.0 * EPOCHS_S / LAPTOP_EPOCHS_S
        b_gpu = Rectangle(width=max(gpu_w, 0.08), height=0.36, stroke_width=0).set_fill(OUR_C, 0.9)
        b_cpu = Rectangle(width=9.0, height=0.36, stroke_width=0).set_fill(S.GREY, 0.7)
        l_gpu = sans("GPU (T4)", 22, OUR_C)
        l_cpu = sans("laptop CPU", 22, S.GREY)
        for lab, b, y in ((l_gpu, b_gpu, bars_y), (l_cpu, b_cpu, bars_y - 0.6)):
            lab.move_to([-4.9, y, 0]).align_to(np.array([-6.3, 0, 0]), LEFT)
            b.move_to([-3.85 + b.width / 2, y, 0])
        v_gpu = mono("44 s", 22, S.WHITE).next_to(b_gpu, RIGHT, buff=0.15)
        v_cpu = mono("1,102 s", 22, S.WHITE).next_to(b_cpu, LEFT, buff=0.15).shift(RIGHT * 0.0)
        v_cpu.move_to(b_cpu.get_right() + LEFT * 0.75)
        v_cpu.set_color(S.BG)
        x25 = sans("25× longer", 26, MONEY_C).next_to(b_cpu, DOWN, buff=0.15).align_to(b_cpu, RIGHT)
        bars_h = sans("3 epochs", 22, S.GREY).move_to([-3.85, bars_y + 0.55, 0]).align_to(b_cpu, LEFT)
        with self.voiceover(SAY[4]) as vo:
            sl = tl.sliver()
            self.play(FadeIn(sl), Indicate(tl.segs[2], color=OUR_C), run_time=0.6)
            self.play(FadeOut(tl), FadeOut(sl), run_time=0.4)
            self.play(FadeIn(log.bg), FadeIn(ill), run_time=0.3)
            self.play(FadeIn(log.rows[0], shift=UP * 0.1), run_time=0.4)
            self.play(Indicate(log.rows[0][15:31], color=OUR_C), run_time=0.6)
            vo.wait_until("loads the two thousand")
            self.play(FadeIn(log.rows[1], shift=UP * 0.1), FadeIn(log.rows[2], shift=UP * 0.1), run_time=0.6)
            fp.next_to(log, DOWN, buff=0.15).align_to(log, RIGHT)
            self.play(FadeIn(fp), run_time=0.4)
            vo.wait_until("and makes three passes")
            self.play(FadeOut(fp), run_time=0.2)
            ep_cap.next_to(log, DOWN, buff=0.15).align_to(log, RIGHT)
            vo.wait_until("Each pass is called an epoch")
            self.play(FadeIn(log.rows[3], shift=UP * 0.1), FadeIn(ep_cap), run_time=0.5)
            vo.wait_until("After every epoch")
            self.play(FadeIn(log.rows[4], shift=UP * 0.1), run_time=0.5)
            self.play(FadeIn(log.rows[5], shift=UP * 0.1), run_time=0.5)
            vo.wait_until("keeps the best one")
            best.next_to(log.rows[5], RIGHT, buff=0.3)
            box = SurroundingRectangle(log.rows[5], color=PASS_C, buff=0.06)
            self.play(Create(box), FadeIn(best), FadeOut(ep_cap), run_time=0.6)
            vo.wait_until("The three epochs took")
            self.play(FadeIn(bars_h), FadeIn(l_gpu), GrowFromEdge(b_gpu, LEFT), FadeIn(v_gpu), run_time=0.7)
            vo.wait_until("On a laptop CPU")
            self.play(FadeIn(l_cpu), GrowFromEdge(b_cpu, LEFT), run_time=1.6, rate_func=linear)
            self.play(FadeIn(v_cpu), run_time=0.3)
            vo.wait_until("twenty-five times longer")
            self.play(FadeIn(x25, scale=1.2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(log, ill, best, box, bars_h, l_gpu, b_gpu, v_gpu, l_cpu, b_cpu, v_cpu, x25)),
                  run_time=0.5)

        # 5 ---------------------------------------------------------------- the first reranker job vs best-so-far
        red = RoundedRectangle(width=6.8, height=4.6, corner_radius=0.18, stroke_color=ERR_C,
                               stroke_width=2.5).set_fill(ERR_C, 0.06).move_to([-2.85, 0.2, 0])
        r_h = VGroup(stamp("11-04", ERR_C, size=22, angle=0.0), sans("the account's first reranker job", 22, ERR_C))
        r_h.arrange(RIGHT, buff=0.25).next_to(red.get_top(), DOWN, buff=0.25)
        r_rows = VGroup(sans("a BGE model · an earlier script", 22, S.WHITE),
                        VGroup(label_mark(True), sans("trained fine", 22, S.WHITE)).arrange(RIGHT, buff=0.15),
                        sans("then, writing the results:", 22, S.WHITE),
                        mono("TypeError: Object of type int64", 20, ERR_C),
                        mono("  is not JSON serializable", 20, ERR_C),
                        chip("Failed · 1,335 billed GPU seconds", ERR_C, size=22, fill=0.2))
        r_rows.arrange(DOWN, buff=0.2, aligned_edge=LEFT).next_to(r_h, DOWN, buff=0.3).align_to(red, LEFT)
        r_rows.shift(RIGHT * 0.35)
        r_src = evidence_tag("notes", "monitoring.md:126-139").next_to(red, DOWN, buff=0.15).align_to(red, LEFT)
        mins = sans("≈ 22 minutes", 22, MONEY_C).next_to(r_rows[5], DOWN, buff=0.15).align_to(r_rows[5], LEFT)
        ok_st = stamp("saves the best epoch as it goes", OK_C, size=22, angle=-0.05).move_to([3.4, 1.6, 0])
        timer = VGroup(Circle(radius=0.35, stroke_color=MONEY_C, stroke_width=3),
                       Line(ORIGIN, UP * 0.25, color=MONEY_C, stroke_width=3))
        timer[1].shift(timer[0].get_center())
        timer.move_to([1.5, 0.0, 0])
        cap_l = sans("stopped at the timer", 22, MONEY_C).next_to(timer, RIGHT, buff=0.2)
        left_behind = VGroup(chip("model/", STORE_C, size=22, fill=0.2),
                             mono('metrics.json  "status": "partial"', 20, S.WHITE)).arrange(DOWN, buff=0.15,
                                                                                            aligned_edge=LEFT)
        left_behind.move_to([3.6, -1.4, 0])
        ok_src = evidence_tag("code", "train.py:505-522").move_to([3.6, -2.75, 0])
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeIn(red), FadeIn(r_h), run_time=0.5)
            self.play(FadeIn(r_rows[0]), run_time=0.4)
            vo.wait_until("trained fine")
            self.play(FadeIn(r_rows[1]), run_time=0.4)
            vo.wait_until("and then crashed")
            self.play(FadeIn(r_rows[2]), FadeIn(r_rows[3]), FadeIn(r_rows[4]), run_time=0.6)
            vo.wait_until("after twenty-two billed minutes")
            self.play(FadeIn(r_rows[5], scale=1.1), FadeIn(mins), FadeIn(r_src), run_time=0.6)
            vo.wait_until("Our trainer saves")
            self.play(FadeIn(ok_st, scale=1.3), run_time=0.6)
            vo.wait_until("even a job stopped by the timer")
            self.play(FadeIn(timer), FadeIn(cap_l), run_time=0.4)
            self.play(Rotate(timer[1], -2 * PI, about_point=timer[0].get_center()), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.15) for m in left_behind], lag_ratio=0.3),
                      FadeIn(ok_src), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)

        # 6 ---------------------------------------------------------------- quick check q4
        q = quick_check("The job finishes. Is the GPU still billing?", width=8.5, size=30).move_to([0, 1.6, 0])
        a = answer_card("We believe not: the meter stops after the upload;\nthe model waits in S3.", width=9.0,
                        size=28).move_to([0, -0.4, 0])
        tag = inferred("A4 will show").next_to(a, DOWN, buff=0.3)
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeIn(q, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("We believe not")
            self.play(FadeIn(a, shift=UP * 0.1), FadeIn(tag), run_time=0.6)
            vo.wait_until("and the model simply waits")
            c = VGroup(Circle(radius=0.22, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35),
                       sans("$", 20, S.BG)).move_to(a.get_right() + RIGHT * 0.55)
            self.play(FadeIn(c), run_time=0.3)
            self.play(c.animate.set_opacity(0.15), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(q, a, tag, c)), run_time=0.5)

        # 7 ---------------------------------------------------------------- two meanings of "serverless"
        ttl = VGroup(sans("two meanings of", 30, S.WHITE), serif("serverless", 34, S.WHITE, slant=ITALIC))
        ttl.arrange(RIGHT, buff=0.2).move_to([0, 2.9, 0])

        def panel(head: str, lines: list[str], color: str, x: float, tag_txt: str) -> VGroup:
            bg = RoundedRectangle(width=5.9, height=4.4, corner_radius=0.18, stroke_color=color,
                                  stroke_width=2.5).set_fill(color, 0.06).move_to([x, -0.25, 0])
            h = sans(head, 28, color, weight="BOLD").next_to(bg.get_top(), DOWN, buff=0.3)
            body = VGroup(*[serif(t, 24, S.WHITE) for t in lines]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            body.next_to(h, DOWN, buff=0.3)
            t = chip(tag_txt, color, size=20, mono_font=False, fill=0.12).next_to(bg.get_bottom(), UP, buff=0.25)
            g = VGroup(bg, h, body, t)
            g.body = body
            return g

        L = panel("serverless training", ["job-shaped: rented for one job,", "returned at the end,",
                                          "the meter stops"], OUR_C, -3.15, "this episode")
        Rp = panel("serverless service", ["Fargate: no machine of yours", "to manage, but it runs,",
                                          "and bills, until you delete it"], KITCHEN_C, 3.15, "episode 8")
        # tiny meters: one stops, one keeps going
        m1 = stopwatch(radius=0.3, label="stops", size=20).next_to(L.body, DOWN, buff=0.2)
        m2 = stopwatch(radius=0.3, label="runs on", size=20).next_to(Rp.body, DOWN, buff=0.2)
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeIn(ttl), run_time=0.5)
            self.play(FadeIn(L, shift=RIGHT * 0.2), FadeIn(m1), run_time=0.7)
            self.play(Rotate(m1.hand, -PI, about_point=m1.ring.get_center()), run_time=0.8)
            vo.wait_until("Careful")
            self.play(FadeIn(Rp, shift=LEFT * 0.2), FadeIn(m2), run_time=0.7)
            vo.wait_until("but it keeps running")
            self.play(Rotate(m2.hand, -4 * PI, about_point=m2.ring.get_center()), run_time=max(1.0, vo.until(
                "until you delete it")), rate_func=linear)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
