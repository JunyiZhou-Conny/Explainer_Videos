"""S12 · The rerun that rented nothing (PipelineDAG cache beat).

0. full-gpu-rerun: Preprocess, Train, Evaluate grey out one by one with "cached · 1 s" badges under a PINK
   "cache key = arguments" lens; the T4 chip on Train goes dark ("no GPU rented"); Decide and Approve run; execution
   strip full-gpu 11.5 min vs rerun 2 min 40 s, with no Train segment (TEAM NOTES pipeline.md:295-304);
   CacheConfig(enable_caching=True, expire_after="P30D") (pipeline.py:222).
1. The order slip: what is in a step's cache key (processing / training) and what is not (pipeline.md:145-172).
2. The trap (same path → cache hit → stale data) and the fix: InputVersion from the four input files' ETags
   (pipeline.py:212-213, :380-396).
3. Quick check q8: change only Epochs → Train, Evaluate, Decide, Approve (never cached); Preprocess cached
   (pipeline.py:295-306; pipeline.md:297).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ARROW_C, ERR_C, KITCHEN_C, MONEY_C, NARRATION, OK_C, OUR_C, PASS_C, QUESTION_C, STORE_C,
                    answer_card, chip, evidence_tag, mono, quick_check, sans, serif)
from s10_pipeline import build_dag, hop_strip

SAY = NARRATION["S12"]


def gpu_chip() -> VGroup:
    sq = RoundedRectangle(width=0.52, height=0.46, corner_radius=0.05, stroke_color=S.WHITE,
                          stroke_width=2).set_fill(KITCHEN_C, 0.6)
    pins = VGroup(*[Line(sq.get_top() + RIGHT * (0.1 * i - 0.15), sq.get_top() + RIGHT * (0.1 * i - 0.15) + UP * 0.07,
                         color=S.WHITE, stroke_width=1.5) for i in range(4)])
    t = mono("T4", 20, S.WHITE).move_to(sq)
    g = VGroup(sq, pins, t)
    g.sq = sq
    return g


def lens() -> VGroup:
    c = Circle(radius=0.34, stroke_color=ARROW_C, stroke_width=4).set_fill(ARROW_C, 0.08)
    h = Line(c.get_center() + DR * 0.25, c.get_center() + DR * 0.55, color=ARROW_C, stroke_width=5)
    return VGroup(c, h)


def _badge() -> VGroup:
    t = mono("cached · 1 s", 20, S.BG)
    bg = RoundedRectangle(width=t.width + 0.25, height=t.height + 0.18, corner_radius=0.1, stroke_width=0)
    bg.set_fill(PASS_C, 1)
    t.move_to(bg)
    return VGroup(bg, t).set_z_index(4)


def dim_box(b: VGroup, op: float = 0.3):
    return b.animate.set_opacity(op)


def doc(color: str = STORE_C) -> VGroup:
    return VGroup(Polygon([-0.16, -0.2, 0], [0.16, -0.2, 0], [0.16, 0.12, 0], [0.08, 0.2, 0], [-0.16, 0.2, 0],
                          stroke_color=color, stroke_width=2).set_fill(color, 0.35))


class CacheRerun(VoiceScene):
    def construct(self):
        trk = hop_strip(5)
        dag = build_dag()
        B = dag.boxes
        name = chip("full-gpu-rerun", OUR_C, size=24, fill=0.2)
        name.move_to([-6.45 + name.width / 2, 2.72, 0])
        same = sans("nothing changed", 22, S.GREY).next_to(name, RIGHT, buff=0.3)
        gpu = gpu_chip().move_to(B["Train"].frame.get_corner(UR) + LEFT * 0.3 + UP * 0.05)
        no_gpu = sans("no GPU rented", 22, KITCHEN_C).next_to(gpu, UP, buff=0.12)

        # execution strip
        x0, per_min = -3.4, 8.2 / 11.5
        lab_full = mono("full-gpu", 22, S.WHITE).move_to([-5.0, -1.35, 0])
        lab_rr = mono("full-gpu-rerun", 22, S.WHITE).move_to([-5.0, -2.15, 0])
        lab_full.align_to([-6.45, 0, 0], LEFT)
        lab_rr.align_to([-6.45, 0, 0], LEFT)
        full = Rectangle(width=11.5 * per_min, height=0.4, stroke_width=0).set_fill(OUR_C, 0.6)
        full.move_to([x0 + full.width / 2, -1.35, 0])
        full_t = mono("11.5 min", 22, S.WHITE).next_to(full, RIGHT, buff=0.12)
        full_gpu = sans("Train on a rented GPU", 20, S.BG).move_to(full)
        slivers = VGroup(*[Rectangle(width=0.05, height=0.4, stroke_width=0).set_fill(PASS_C, 1)
                           .move_to([x0 + 0.03 + 0.09 * i, -2.15, 0]) for i in range(3)])
        rest_w = 2.5 * per_min
        rest = Rectangle(width=rest_w, height=0.4, stroke_width=0).set_fill(OUR_C, 0.6)
        rest.move_to([x0 + 0.3 + rest_w / 2, -2.15, 0])
        rest_l = sans("Decide + Approve", 20, S.GREY).next_to(rest, DOWN, buff=0.1)
        rr_t = mono("2 min 40 s", 26, QUESTION_C).next_to(rest, RIGHT, buff=0.15)
        no_train = sans("no Train segment at all", 22, KITCHEN_C).next_to(rr_t, RIGHT, buff=0.3)
        cfg = mono('CacheConfig(enable_caching=True, expire_after="P30D")', 20, ARROW_C)
        cfg_l = sans("same step + same arguments + within 30 days → the earlier result", 22, S.WHITE)
        cfg_g = VGroup(cfg_l, cfg).arrange(DOWN, buff=0.12).move_to([0, -1.75, 0])
        ln = lens()
        ln_l = sans("cache key = arguments", 20, ARROW_C)
        badges = []
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), FadeIn(dag), FadeIn(gpu), run_time=0.8)
            self.play(FadeIn(name, shift=RIGHT * 0.2), FadeIn(same), run_time=0.5)
            vo.wait_until("It finished in")
            self.play(FadeIn(lab_full), GrowFromEdge(full, LEFT), run_time=1.0)
            self.play(FadeIn(full_t), FadeIn(full_gpu), run_time=0.3)
            self.play(FadeIn(lab_rr), FadeIn(slivers), GrowFromEdge(rest, LEFT), run_time=0.7)
            self.play(FadeIn(rr_t, scale=1.2), FadeIn(rest_l), run_time=0.4)
            vo.wait_until("and rented no GPU")
            self.play(gpu.sq.animate.set_fill(S.GREY_DARK, 1), gpu.animate.set_opacity(0.35), FadeIn(no_gpu),
                      FadeIn(no_train), run_time=0.7)
            vo.wait_until("Preprocess, train and evaluate each")
            self.play(FadeOut(VGroup(lab_full, full, full_t, full_gpu, lab_rr, slivers, rest, rest_l, rr_t, no_train)),
                      run_time=0.4)
            ln.move_to(B["Preprocess"].frame.get_left() + RIGHT * 0.3 + DOWN * 0.2)
            ln_l.move_to([-2.6, -0.65, 0])
            self.play(FadeIn(ln), FadeIn(ln_l), run_time=0.4)
            for k in ("Preprocess", "Train", "Evaluate"):
                tgt = B[k].frame.get_left() + RIGHT * 0.3 + DOWN * 0.2
                self.play(ln.animate.move_to(tgt), run_time=0.45)
                bd = _badge().move_to(B[k].frame.get_center())
                badges.append(bd)
                self.play(B[k].animate.set_opacity(0.3), FadeIn(bd, scale=1.3), run_time=0.45)
            self.play(FadeOut(ln), FadeOut(ln_l), run_time=0.3)
            vo.wait_until("SageMaker remembers")
            tok = Dot(radius=0.11, color=QUESTION_C).move_to(B["Evaluate"].frame.get_right())
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(B["Decide"].frame.get_center()), Indicate(B["Decide"].frame), run_time=0.6)
            self.play(tok.animate.move_to(B["Approve"].frame.get_center()), run_time=0.5)
            self.play(B["Approve"].frame.animate.set_fill(OK_C, 0.35), FadeOut(tok, scale=2), run_time=0.4)
            vo.wait_until("Ask for the same step")
            self.play(FadeIn(cfg_g, shift=UP * 0.2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(dag, gpu, no_gpu, name, same, cfg_g, *badges)), run_time=0.6)

        # 1 ---------------------------------------------------------------- the order slip
        def column(head: str, rows: list[str], color: str) -> VGroup:
            h = sans(head, 22, color)
            rs = VGroup(*[serif(r, 24, S.WHITE if color != S.GREY else S.GREY) for r in rows])
            rs.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            return VGroup(h, rs).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

        c1 = column("PROCESSING STEP", ["image", "arguments", "environment", "inputs, as S3 paths"], OUR_C)
        c2 = column("TRAINING STEP", ["algorithm", "hyperparameters", "environment", "inputs, as S3 paths"], OUR_C)
        c3 = column("NOT IN THE KEY", ["the output locations", "the bytes behind", "an S3 path"], S.GREY)
        cols = VGroup(c1, c2, c3).arrange(RIGHT, buff=0.9, aligned_edge=UP)
        slip_t = serif("What is in a step's cache key: the order slip", 30, S.WHITE)
        slip_bg = RoundedRectangle(width=c1.width + c2.width + 1.4, height=cols.height + 0.6, corner_radius=0.12,
                                   stroke_color=S.WHITE, stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
        not_bg = DashedVMobject(RoundedRectangle(width=c3.width + 0.6, height=cols.height + 0.6, corner_radius=0.12,
                                                 stroke_color=S.GREY, stroke_width=2), num_dashes=50)
        body = VGroup(cols, slip_bg, not_bg)
        slip_bg.move_to(VGroup(c1, c2))
        not_bg.move_to(c3)
        grp = VGroup(slip_t, body).arrange(DOWN, buff=0.4).move_to([0, -0.2, 0])
        slip_bg.move_to(VGroup(c1, c2))
        not_bg.move_to(c3)
        tag = evidence_tag("code").move_to([5.4, -3.25, 0])
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(slip_t), run_time=0.5)
            vo.wait_until("the order slip")
            self.play(FadeIn(slip_bg), FadeIn(c1[0]), FadeIn(c2[0]), FadeIn(tag), run_time=0.5)
            vo.wait_until("The image, the arguments")
            self.play(LaggedStart(*[FadeIn(VGroup(a, b), shift=DOWN * 0.1) for a, b in zip(c1[1][:3], c2[1][:3])],
                                  lag_ratio=0.3), run_time=1.2)
            vo.wait_until("and the input folders by name")
            self.play(FadeIn(c1[1][3]), FadeIn(c2[1][3]), run_time=0.4)
            self.play(Indicate(c1[1][3], color=ARROW_C), Indicate(c2[1][3], color=ARROW_C), run_time=0.7)
            vo.wait_until("Not the groceries")
            self.play(Create(not_bg), FadeIn(c3), run_time=0.7)
            self.play(Indicate(c3[1][1:], color=ERR_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(slip_t, body, tag)), run_time=0.5)

        # 2 ---------------------------------------------------------------- the trap and the fix
        folder = RoundedRectangle(width=3.6, height=3.0, corner_radius=0.14, stroke_color=STORE_C,
                                  stroke_width=2.5).set_fill(STORE_C, 0.05).move_to([-4.6, 0.55, 0])
        folder_l = sans("S3 · the four input files", 20, STORE_C).next_to(folder, UP, buff=0.1)
        ys = [1.6, 0.9, 0.2, -0.5]
        docs = [doc().move_to([-5.9, y, 0]) for y in ys]
        dlabs = VGroup(*[sans(f"input {i + 1}", 20, S.GREY).move_to([-5.05, y, 0]) for i, y in enumerate(ys)])
        slip_rows = VGroup(*[serif(t, 22, S.WHITE) for t in ("image", "arguments", "environment",
                                                             "inputs: the same S3 paths")])
        slip_rows.arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        slip_h = sans("THE ORDER SLIP", 20, S.WHITE)
        slip_in = VGroup(slip_h, slip_rows).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        sbg = RoundedRectangle(width=4.7, height=3.0, corner_radius=0.12, stroke_color=S.WHITE,
                               stroke_width=2.5).set_fill(S.GREY_DARKER, 1).move_to([1.2, 0.55, 0])
        slip_in.move_to(sbg).align_to(sbg, UP).align_to(sbg, LEFT).shift(DOWN * 0.25 + RIGHT * 0.3)
        cache = VGroup(RoundedRectangle(width=1.8, height=1.4, corner_radius=0.12, stroke_color=S.GREY,
                                        stroke_width=2.5), sans("cached\nresult", 22, S.GREY))
        cache[1].move_to(cache[0])
        cache.move_to([5.55, 0.55, 0])
        s2c = Arrow(sbg.get_right(), cache.get_left(), buff=0.1, color=S.GREY, stroke_width=3)
        trap = VGroup(*[chip(t, ERR_C, size=22, fill=0.15, mono_font=False)
                        for t in ("same path", "cache hit", "stale data")]).arrange(RIGHT, buff=0.7)
        trap.move_to([0.5, -1.65, 0])
        trap_a = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=ERR_C, stroke_width=3)
                          for a, b in zip(trap, trap[1:])])
        etags = [chip("ETag", ARROW_C, size=20, fill=0.2).move_to([-3.55, y, 0]) for y in ys]
        iv = serif("InputVersion = 4 ETags", 22, ARROW_C)
        iv.next_to(slip_rows, DOWN, buff=0.14).align_to(slip_rows, LEFT)
        etag_cap = sans("ETag = a fingerprint S3 keeps for every file · one HEAD request each", 22, S.GREY)
        etag_cap.move_to([0, -3.15, 0])
        fix = VGroup(*[chip(t, c, size=22, fill=0.15, mono_font=False)
                       for t, c in (("new data", STORE_C), ("new ETag", ARROW_C), ("new slip", S.WHITE),
                                    ("fresh run", OK_C))]).arrange(RIGHT, buff=0.55)
        fix.move_to([0.2, -2.25, 0])
        fix_a = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.06, color=OK_C, stroke_width=3)
                         for a, b in zip(fix, fix[1:])])
        start = chip("just rerank pipeline start", OUR_C, size=20, fill=0.15).move_to([-0.5, 2.62, 0])
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(folder), FadeIn(folder_l), *[FadeIn(d) for d in docs], FadeIn(dlabs), run_time=0.6)
            self.play(FadeIn(sbg), FadeIn(slip_in), Create(s2c), FadeIn(cache), run_time=0.7)
            vo.wait_until("replaced a data file")
            new = doc(QUESTION_C).move_to(docs[0].get_center() + UP * 1.0).set_opacity(0)
            self.play(docs[0].animate.shift(RIGHT * 0.5).set_opacity(0), run_time=0.5)
            self.play(new.animate.move_to(docs[0].get_center() + LEFT * 0.5).set_opacity(1), run_time=0.6)
            docs[0] = new
            self.play(Indicate(slip_rows[3], color=QUESTION_C), run_time=0.6)
            vo.wait_until("the cache would happily")
            self.play(FadeIn(trap[0]), run_time=0.3)
            self.play(GrowArrow(trap_a[0]), FadeIn(trap[1]), Indicate(cache[0], color=ERR_C), run_time=0.6)
            self.play(GrowArrow(trap_a[1]), FadeIn(trap[2]), run_time=0.5)
            vo.wait_until("The fix is small")
            self.play(FadeOut(VGroup(trap, trap_a)), run_time=0.4)
            vo.wait_until("Before starting")
            self.play(FadeIn(start, shift=DOWN * 0.1), run_time=0.4)
            heads = VGroup(*[Line(start.get_bottom(), e.get_right(), color=ARROW_C, stroke_width=1.5,
                                  stroke_opacity=0.6) for e in etags])
            self.play(Create(heads), LaggedStart(*[FadeIn(e, scale=1.3) for e in etags], lag_ratio=0.2),
                      FadeIn(etag_cap), run_time=1.0)
            vo.wait_until("and writes it onto the slip")
            flying = [e.copy() for e in etags]
            self.play(*[f.animate.move_to(iv.get_center()).scale(0.4).set_opacity(0) for f in flying],
                      FadeOut(heads), run_time=0.8)
            self.remove(*flying)
            self.play(FadeIn(iv, scale=1.1), run_time=0.4)
            vo.wait_until("New data, new slip")
            self.play(etags[0].bg.animate.set_stroke(QUESTION_C).set_fill(QUESTION_C, 0.3), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(f, shift=RIGHT * 0.1) for f in fix], lag_ratio=0.25),
                      LaggedStart(*[GrowArrow(a) for a in fix_a], lag_ratio=0.25), run_time=1.0)
            self.play(Indicate(iv, color=QUESTION_C), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(Group(*[m for m in self.mobjects if m is not trk])), run_time=0.6)

        # 3 ---------------------------------------------------------------- quick check q8
        dag2 = build_dag()
        B2 = dag2.boxes
        knob = chip("Epochs: changed", QUESTION_C, size=22, fill=0.15).move_to([-5.0, -1.1, 0])
        knob.move_to([-6.45 + knob.width / 2, -1.2, 0])
        wire = Line(knob.get_top(), B2["Train"].frame.get_bottom(), color=QUESTION_C, stroke_width=2)
        q = quick_check("You change only Epochs.\nWhich steps rerun?", width=5.6, size=26)
        q.move_to([6.45 - q.width / 2, -1.9, 0])
        a = answer_card("Train and Evaluate rerun, then Decide,\nand Approve if the gate passes:"
                        " it is never cached.\nPreprocess comes from the cache.", width=8.6, size=24)
        a.move_to([6.45 - a.width / 2, -2.45, 0])
        pre_badge = _badge().move_to(B2["Preprocess"].frame.get_center())
        always = sans("never cached", 20, QUESTION_C).next_to(B2["Approve"].frame, LEFT, buff=0.1).shift(UP * 0.35)
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(dag2), run_time=0.6)
            self.play(FadeIn(q, shift=UP * 0.2), run_time=0.5)
            vo.wait_until("You change only")
            self.play(FadeIn(knob), Create(wire), run_time=0.6)
            vo.wait_until("Train and evaluate")
            self.play(FadeOut(q), FadeIn(a), run_time=0.5)
            self.play(*[B2[k].frame.animate.set_stroke(QUESTION_C).set_fill(QUESTION_C, 0.2)
                        for k in ("Train", "Evaluate")], run_time=0.6)
            vo.wait_until("then the decision")
            self.play(B2["Decide"].frame.animate.set_stroke(QUESTION_C).set_fill(QUESTION_C, 0.2), run_time=0.4)
            vo.wait_until("and approve if")
            self.play(B2["Approve"].frame.animate.set_stroke(QUESTION_C).set_fill(QUESTION_C, 0.2), FadeIn(always),
                      run_time=0.5)
            vo.wait_until("Preprocess comes from")
            self.play(B2["Preprocess"].animate.set_opacity(0.3), FadeIn(pre_badge, scale=1.3), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
