"""S10 · A recipe with a gate (PipelineDAG).

0. Born-on chip (Marco · 36b9b0a · 11-11 · M3 objective 3); the launcher's single job vs the pipeline's recipe with
   an execution history; the DAG builds box by box: Preprocess → Train → Evaluate → ◇ Decide → (Approve | Fail), each
   with its SageMaker type (ORANGE) and machine (GREY) (pipeline.py:47-66, :239-316).
1. One card per step, with a small mechanism (files flow into Preprocess, channels out; Evaluate opens the tarball).
2. Property references: the first edge becomes a PINK string (the literal reference slides along it), the code panel
   (pipeline.py), the 10 parameters wire into Preprocess and Train (pipeline.py:208-221). Course chip AC215 L15 25:45.
3. The Decide diamond opens into the three written rules (pipeline_steps.py:135-160), a taster at the gate.
4. Under the hood: one JSON definition wrapping the same kind of requests; "who runs where" gets a fourth column
   (processing jobs run pipeline_steps.py: Preprocess, Evaluate, Approve).
5. Quick check q7 with the two hats (your AC215 badge starts the pipeline; the execution role runs the jobs).

`build_dag()` is reused by s12_cache.py.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ARROW_C, ERR_C, ID_C, KITCHEN_C, MONEY_C, NARRATION, OUR_C, PARAMETERS, PASS_C, PROPERTY_REF,
                    QUESTION_C, ROLE_NAME, STORE_C, TRACK, answer_card, born_on, chip, course_tag, hat, label_mark,
                    mono, quick_check, sans, serif, text_panel)

SAY = NARRATION["S10"]


def hop_strip(active: int) -> VGroup:
    """Compact journey tracker: eight hop dots (passed GREY, current PINK) and the current hop's name."""
    dots = VGroup(*[Circle(radius=0.1 if i == active else 0.075, stroke_width=2,
                           stroke_color=ARROW_C if i == active else S.GREY).set_fill(
        ARROW_C if i == active else S.GREY, 1 if i <= active else 0) for i in range(len(TRACK))])
    dots.arrange(RIGHT, buff=0.3)
    links = VGroup(*[Line(a.get_right(), b.get_left(), color=S.GREY_DARK, stroke_width=2)
                     for a, b in zip(dots, dots[1:])])
    lab = sans(f"hop {active + 1} of {len(TRACK)} · {TRACK[active]}", 22, ARROW_C)
    return VGroup(VGroup(links, dots), lab).arrange(RIGHT, buff=0.35).move_to([0, 3.3, 0])


# ------------------------------------------------------------------ the DAG
COL_X = {"Preprocess": -5.25, "Train": -2.65, "Evaluate": -0.05, "Decide": 2.4, "Approve": 5.15, "Fail": 5.15}


def step(name: str, kinds: list[str], machines: list[str], width: float = 2.35, height: float | None = None,
         color: str = OUR_C) -> VGroup:
    """One pipeline step: BLUE frame, mono name, SageMaker type in ORANGE, machine in GREY."""
    rows = [mono(name, 24, S.WHITE)]
    rows += [sans(k, 20, KITCHEN_C) for k in kinds]
    rows += [mono(m, 20, S.GREY) for m in machines]
    inner = VGroup(*rows).arrange(DOWN, buff=0.07)
    for r in rows[1:]:
        r.shift(DOWN * 0.04)
    h = height or inner.height + 0.32
    frame = RoundedRectangle(width=width, height=h, corner_radius=0.14, stroke_color=color,
                             stroke_width=2.5).set_fill(color, 0.10)
    inner.move_to(frame)
    g = VGroup(frame, inner)
    g.frame, g.inner, g.name = frame, inner, rows[0]
    return g


def build_dag(y: float = 0.9) -> VGroup:
    """PipelineDAG: .boxes[name] (Decide is a diamond), .edges (list of (name_from, name_to, Arrow))."""
    boxes = {
        "Preprocess": step("Preprocess", ["ProcessingStep"], ["ml.t3.medium"], height=1.5),
        "Train": step("Train", ["TrainingStep"], ["ml.m5.xlarge |", "ml.g4dn.xlarge"], width=2.6, height=1.5),
        "Evaluate": step("Evaluate", ["ProcessingStep", "+ PropertyFile"], ["ml.t3.medium"], height=1.5),
        "Approve": step("Approve", ["ProcessingStep"], ["ml.t3.medium"]),
        "Fail": step("Fail", ["FailStep"], []),
    }
    for k in ("Preprocess", "Train", "Evaluate"):
        boxes[k].move_to([COL_X[k], y, 0])
    boxes["Approve"].move_to([COL_X["Approve"], y + 0.95, 0])
    boxes["Fail"].move_to([COL_X["Fail"], y - 0.8, 0])
    dia = Polygon([0, 0.72, 0], [0.95, 0, 0], [0, -0.72, 0], [-0.95, 0, 0], stroke_color=OUR_C,
                  stroke_width=2.5).set_fill(OUR_C, 0.10)
    dname = mono("Decide", 22, S.WHITE).move_to(dia)
    dkind = sans("ConditionStep", 20, KITCHEN_C).next_to(dia, DOWN, buff=0.08)
    decide = VGroup(dia, dname, dkind).move_to([COL_X["Decide"], y - 0.12, 0])
    decide.frame, decide.name = dia, dname
    boxes["Decide"] = decide
    edges = []

    def arr(a, b, pa, pb):
        e = Arrow(pa, pb, buff=0.04, color=S.GREY, stroke_width=3, tip_length=0.16,
                  max_tip_length_to_length_ratio=0.5)
        edges.append((a, b, e))

    for a, b in (("Preprocess", "Train"), ("Train", "Evaluate")):
        arr(a, b, boxes[a].frame.get_right(), [boxes[b].frame.get_left()[0], y, 0])
    arr("Evaluate", "Decide", boxes["Evaluate"].frame.get_right(), dia.get_left())
    arr("Decide", "Approve", dia.get_right() + LEFT * 0.35 + UP * 0.26, boxes["Approve"].frame.get_left())
    arr("Decide", "Fail", dia.get_right() + LEFT * 0.35 + DOWN * 0.26, boxes["Fail"].frame.get_left())
    ok = label_mark(True, 0.22).next_to(edges[3][2].get_center(), UP, buff=0.12)
    bad = label_mark(False, 0.2).next_to(edges[4][2].get_center(), UP + RIGHT, buff=0.08)
    order = ["Preprocess", "Train", "Evaluate", "Decide", "Approve", "Fail"]
    g = VGroup(*[boxes[k] for k in order], *[e for _, _, e in edges], ok, bad)
    g.boxes, g.edges, g.order, g.marks = boxes, edges, order, VGroup(ok, bad)
    return g


def card(lines: list[str], color: str = S.WHITE, size: float = 24, border: str = S.GREY_DARK) -> VGroup:
    body = VGroup(*[serif(t, size, color) for t in lines]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    bg = RoundedRectangle(width=body.width + 0.45, height=body.height + 0.35, corner_radius=0.12,
                          stroke_color=border, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    body.move_to(bg)
    g = VGroup(bg, body)
    g.bg, g.body = bg, body
    return g


def file_doc(label: str, color: str = STORE_C) -> VGroup:
    page = Polygon([-0.16, -0.2, 0], [0.16, -0.2, 0], [0.16, 0.12, 0], [0.08, 0.2, 0], [-0.16, 0.2, 0],
                   stroke_color=color, stroke_width=2).set_fill(color, 0.3)
    return VGroup(page, mono(label, 20, color).next_to(page, DOWN, buff=0.06))


def taster(color: str = S.WHITE) -> VGroup:
    head = Circle(radius=0.2, stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    hat_top = VGroup(RoundedRectangle(width=0.34, height=0.26, corner_radius=0.1, stroke_color=color,
                                      stroke_width=2.5).set_fill(color, 0.3)).next_to(head, UP, buff=0.0)
    body = RoundedRectangle(width=0.62, height=0.5, corner_radius=0.16, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.12).next_to(head, DOWN, buff=0.04)
    spoon = Line(body.get_right() + LEFT * 0.05, body.get_right() + RIGHT * 0.3 + UP * 0.35, color=color,
                 stroke_width=3)
    return VGroup(hat_top, head, body, spoon)


def badge(label: str = "AC215", color: str = ID_C) -> VGroup:
    r = RoundedRectangle(width=0.62, height=0.8, corner_radius=0.08, stroke_color=color,
                         stroke_width=2.5).set_fill(color, 0.12)
    clip = Line(UP * 0.12, DOWN * 0.12, color=color, stroke_width=3).next_to(r, UP, buff=0.0)
    t = sans(label, 20, color).next_to(r, DOWN, buff=0.08)
    face = Circle(radius=0.13, stroke_color=color, stroke_width=2).move_to(r.get_center() + UP * 0.1)
    return VGroup(r, clip, face, t)


class PipelineDAG(VoiceScene):
    def construct(self):
        trk = hop_strip(5)
        born = born_on("11-11", "Marco", "36b9b0a · M3 objective 3")
        born.move_to([-6.45 + born.width / 2, 2.72, 0])
        course = course_tag("AC215 L15 25:45")
        course.move_to([6.45 - course.width / 2, 2.72, 0])
        dag = build_dag()
        B = dag.boxes

        # 0 ---------------------------------------------------------------- one job by hand vs a recipe
        launcher = chip("just rerank launch", OUR_C, size=24, fill=0.12).move_to([-3.6, 0.9, 0])
        one_job = VGroup(RoundedRectangle(width=2.6, height=1.2, corner_radius=0.12, stroke_color=KITCHEN_C,
                                          stroke_width=2.5).set_fill(KITCHEN_C, 0.1),
                         sans("one training job", 22, KITCHEN_C))
        one_job[1].move_to(one_job[0])
        one_job.move_to([2.6, 0.9, 0])
        hand = Arrow(launcher.get_right(), one_job.get_left(), buff=0.15, color=ARROW_C, stroke_width=4)
        by_hand = sans("by hand, once", 22, S.GREY).next_to(hand, UP, buff=0.1)
        hist_head = sans("EXECUTIONS", 20, S.GREY)
        hist_rows = VGroup(*[mono(t, 20, S.WHITE) for t in ("wiring-check", "full-gpu", "full-gpu-rerun")])
        hist_in = VGroup(hist_head, hist_rows.arrange(DOWN, buff=0.1, aligned_edge=LEFT)).arrange(
            DOWN, buff=0.15, aligned_edge=LEFT)
        hist_bg = RoundedRectangle(width=hist_in.width + 0.5, height=hist_in.height + 0.4, corner_radius=0.12,
                                   stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARKER, 1)
        hist_in.move_to(hist_bg)
        hist = VGroup(hist_bg, hist_in).move_to([0, -2.3, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.5)
            self.play(FadeIn(launcher), run_time=0.4)
            self.play(GrowArrow(hand), FadeIn(by_hand), FadeIn(one_job, shift=RIGHT * 0.2), run_time=0.8)
            vo.wait_until("Marco's pipeline")
            self.play(FadeIn(born, shift=DOWN * 0.1), FadeOut(VGroup(launcher, hand, by_hand, one_job)),
                      run_time=0.7)
            for k in dag.order[:3]:
                self.play(FadeIn(B[k], shift=UP * 0.15), run_time=0.45)
            vo.wait_until("and it keeps a history")
            self.play(FadeIn(hist, shift=UP * 0.2), run_time=0.6)
            for r in hist_rows:
                self.play(Indicate(r, color=QUESTION_C, scale_factor=1.05), run_time=0.35)
            vo.wait_until("It has five steps")
            self.play(FadeOut(hist), run_time=0.4)
            self.play(Create(dag.edges[0][2]), Create(dag.edges[1][2]), run_time=0.5)
            self.play(FadeIn(B["Decide"], shift=UP * 0.15), Create(dag.edges[2][2]), run_time=0.5)
            self.play(FadeIn(B["Approve"], shift=LEFT * 0.15), FadeIn(B["Fail"], shift=LEFT * 0.15),
                      Create(dag.edges[3][2]), Create(dag.edges[4][2]), FadeIn(dag.marks), run_time=0.7)
            for word, k in (("preprocess, train", "Preprocess"), ("train, evaluate", "Train"),
                            ("evaluate, decide", "Evaluate"), ("decide, and", "Decide"), ("approve or", "Approve"),
                            ("or fail", "Fail")):
                vo.wait_until(word)
                self.play(Indicate(B[k].frame, color=QUESTION_C, scale_factor=1.06), run_time=0.4)

        # 1 ---------------------------------------------------------------- what each step does
        def pointer(k: str, c: VGroup) -> Line:
            f = B[k].frame
            return Line(f.get_bottom() if k != "Decide" else B[k][2].get_bottom(), c.get_top(), color=S.GREY,
                        stroke_width=2)

        def place(c: VGroup, k: str, y: float = -1.75) -> VGroup:
            x = min(max(COL_X[k], -6.5 + c.width / 2), 6.5 - c.width / 2)
            return c.move_to([x, y, 0])

        # Preprocess: two audit files + the exam -> four folders
        pre_files = VGroup(file_doc("audit 1"), file_doc("audit 2"), file_doc("exam", QUESTION_C))
        pre_files.arrange(RIGHT, buff=0.35).move_to([-4.7, -1.0, 0])
        pre_out = VGroup(*[chip(t, STORE_C, size=20, fill=0.15) for t in ("train/", "val/", "test/", "report/")])
        pre_out.arrange(RIGHT, buff=0.15).move_to([-3.6, -1.3, 0]).align_to([-6.4, 0, 0], LEFT)
        no_lab = sans("test/ has no labels", 22, ERR_C).next_to(pre_out, DOWN, buff=0.2).align_to(pre_out, LEFT)
        pre_card = place(card(["Marco's two audit files + the exam", "→ three channels and a report"]), "Preprocess",
                         -2.85)
        tr_card = place(card(["the very same training job", "the launcher sends"]), "Train")
        ev_card = card(["opens output.tar.gz, reads metrics.json,", "writes evaluation.json"])
        ev_refuse = sans("refuses status != complete", 22, ERR_C).next_to(ev_card.body, DOWN, buff=0.12).align_to(
            ev_card.body, LEFT)
        ev_card = VGroup(ev_card, ev_refuse)
        ev_card[0].bg.stretch_to_fit_height(ev_card[0].body.height + ev_refuse.height + 0.5).align_to(
            ev_card[0].body, UP).shift(UP * 0.17)
        place(ev_card, "Evaluate")
        ap_card = card(["copies model.tar.gz + approval.json", "into reranker/models/approved/<execution id>/"])
        ap_card.move_to([6.5 - ap_card.width / 2, -1.75, 0])
        fail_card = card(["stops the execution", "and prints the three scores"], color=S.WHITE, border=ERR_C)
        fail_card.move_to([6.5 - fail_card.width / 2, -2.3, 0])
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(pre_files, shift=UP * 0.1), run_time=0.5)
            self.play(*[f.animate.move_to(B["Preprocess"].frame.get_center()).scale(0.3).set_opacity(0)
                        for f in pre_files], run_time=0.8)
            self.remove(pre_files)
            self.play(LaggedStart(*[FadeIn(c, target_position=B["Preprocess"].frame.get_bottom())
                                    for c in pre_out], lag_ratio=0.2), FadeIn(pre_card), run_time=1.0)
            vo.wait_until("with the test labels cut off")
            self.play(Indicate(pre_out[2], color=ERR_C), FadeIn(no_lab), run_time=0.7)
            vo.wait_until("Train is the very same")
            self.play(FadeOut(VGroup(pre_out, no_lab, pre_card)), run_time=0.4)
            p = pointer("Train", tr_card)
            self.play(B["Train"].frame.animate.set_fill(OUR_C, 0.3), Create(p), FadeIn(tr_card), run_time=0.6)
            vo.wait_until("Evaluate opens")
            p2 = pointer("Evaluate", ev_card)
            self.play(B["Train"].frame.animate.set_fill(OUR_C, 0.1), FadeOut(VGroup(tr_card, p)),
                      B["Evaluate"].frame.animate.set_fill(OUR_C, 0.3), Create(p2), FadeIn(ev_card), run_time=0.6)
            tok = Dot(radius=0.1, color=STORE_C).move_to(B["Train"].frame.get_right())
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(B["Evaluate"].frame.get_center()), run_time=0.6)
            self.play(FadeOut(tok, scale=2), run_time=0.3)
            vo.wait_until("Approve copies")
            p3 = Line(B["Approve"].frame.get_right() + LEFT * 0.3, ap_card.get_top() + RIGHT * 1.0, color=S.GREY,
                      stroke_width=2).set_opacity(0)
            self.play(B["Evaluate"].frame.animate.set_fill(OUR_C, 0.1), FadeOut(VGroup(ev_card, p2)),
                      B["Approve"].frame.animate.set_fill(OUR_C, 0.3), Create(p3), FadeIn(ap_card), run_time=0.6)
            vo.wait_until("Fail stops")
            p4 = Line(B["Fail"].frame.get_bottom(), fail_card.get_top() + RIGHT * 0.6, color=ERR_C, stroke_width=2)
            self.play(B["Approve"].frame.animate.set_fill(OUR_C, 0.1), FadeOut(VGroup(ap_card, p3)),
                      B["Fail"].frame.animate.set_stroke(ERR_C), Create(p4), FadeIn(fail_card), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(fail_card, p4)), B["Fail"].frame.animate.set_stroke(OUR_C), run_time=0.4)

        # 2 ---------------------------------------------------------------- property references, parameters
        e01 = dag.edges[0][2]
        pink = VGroup(*[Line(e.get_start(), e.get_end(), color=ARROW_C, stroke_width=5) for _, _, e in dag.edges])
        ref = mono(PROPERTY_REF, 20, ARROW_C)
        ref.move_to([0, -0.68, 0]).align_to([-6.45, 0, 0], LEFT)
        ref_start = ref.copy().move_to(e01.get_center() + DOWN * 1.2).align_to(e01, RIGHT).set_opacity(0)
        code_lines = ["channel = lambda name: TrainingInput(", "  s3_data=step_pre.properties",
                      "    .ProcessingOutputConfig", "    .Outputs[name]", "    .S3Output.S3Uri, ...)"]
        code = text_panel(code_lines, size=20, t2c={"step_pre.properties": ARROW_C})
        code_head = mono("pipeline.py", 20, S.GREY).next_to(code, UP, buff=0.08).align_to(code, LEFT)
        code_g = VGroup(code, code_head)
        code_g.move_to([6.45 - code_g.width / 2, -2.22, 0])
        resolved = sans("resolved when Train starts", 22, ARROW_C).move_to([-3.6, -1.3, 0])
        knobs = VGroup(*[chip(p, S.GREY, size=20, fill=0.1) for p in PARAMETERS])
        col1, col2 = VGroup(*knobs[:5]), VGroup(*knobs[5:])
        col1.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        col2.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        grid = VGroup(col1, col2).arrange(RIGHT, buff=0.3, aligned_edge=UP)
        params_l = sans("10 PARAMETERS · can change per execution", 20, S.GREY)
        params = VGroup(params_l, grid).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        params.move_to([-6.45 + params.width / 2, -1.9, 0])
        targets = ["Preprocess"] * 4 + ["Preprocess", "Train", "Train", "Train", "Train", "Train"]
        wires = VGroup(*[Line(k.get_top(), B[t].frame.get_bottom() + RIGHT * (0.12 * (i % 5) - 0.24),
                              color=S.GREY_DARK, stroke_width=1.5) for i, (k, t) in enumerate(zip(knobs, targets))])
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(course, shift=DOWN * 0.1), run_time=0.5)
            self.play(*[Indicate(e, color=S.WHITE) for _, _, e in dag.edges], run_time=0.7)
            vo.wait_until("Train's input says")
            self.play(Create(pink[0]), run_time=0.5)
            self.play(Transform(ref_start, ref), run_time=1.6, rate_func=smooth)
            vo.wait_until("That is a property reference")
            self.play(FadeIn(code_g), run_time=0.6)
            tok = Dot(radius=0.11, color=ARROW_C).move_to(B["Preprocess"].frame.get_center())
            self.play(FadeIn(tok), FadeIn(resolved), run_time=0.3)
            self.play(tok.animate.move_to(B["Train"].frame.get_center()), run_time=0.8)
            self.play(FadeOut(tok, scale=2), run_time=0.3)
            vo.wait_until("and it is also what draws the arrow")
            self.play(LaggedStart(*[Create(p) for p in pink[1:]], lag_ratio=0.25), run_time=1.0)
            vo.wait_until("Ten parameters")
            self.play(FadeOut(VGroup(ref_start, resolved, code_g)), run_time=0.4)
            self.play(FadeIn(params_l), LaggedStart(*[FadeIn(k, shift=RIGHT * 0.1) for k in knobs], lag_ratio=0.08),
                      run_time=1.0)
            self.play(LaggedStart(*[Create(w) for w in wires], lag_ratio=0.06), run_time=0.9)
            vo.wait_until("such as the machine type")
            self.play(Indicate(knobs[5], color=QUESTION_C), run_time=0.6)
            vo.wait_until("and the number of epochs")
            self.play(Indicate(knobs[7], color=QUESTION_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(params, wires)), run_time=0.5)

        # 3 ---------------------------------------------------------------- the gate: three written rules
        jget = mono('JsonGet(Evaluation, "best_val_ndcg5")', 20, ARROW_C)
        rules_txt = ["best NDCG@5  >  Bedrock's order", "best NDCG@5  >  untrained MiniLM",
                     "best Hit@1   ≥  Bedrock's order"]
        rules = VGroup(*[mono(t, 22, S.WHITE) for t in rules_txt]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        rhead = sans("APPROVE ONLY IF ALL THREE HOLD", 20, QUESTION_C)
        rin = VGroup(jget, rhead, rules).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        rbg = RoundedRectangle(width=rin.width + 0.5, height=rin.height + 0.4, corner_radius=0.14,
                               stroke_color=OUR_C, stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
        rin.move_to(rbg)
        rpanel = VGroup(rbg, rin).move_to([1.3, -2.0, 0])
        t_glyph = taster().next_to(rbg, LEFT, buff=0.5)
        t_lab = sans("the taster", 20, S.GREY).next_to(t_glyph, DOWN, buff=0.1)
        opens = VGroup(Line(B["Decide"][2].get_bottom(), rbg.get_top() + RIGHT * 0.9, color=OUR_C, stroke_width=2))
        not_mem = sans("a written rule, not anyone's memory", 22, S.GREY).move_to([-4.0, -0.4, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(Indicate(B["Decide"].frame, color=QUESTION_C), run_time=0.6)
            self.play(Create(opens), FadeIn(rbg), FadeIn(jget), FadeIn(rhead), run_time=0.7)
            self.play(FadeIn(t_glyph, shift=UP * 0.2), FadeIn(t_lab), FadeIn(not_mem), run_time=0.6)
            for anchor, r in zip(("beats Bedrock's own order", "beats the same model", "and gets the first passage"),
                                 rules):
                vo.wait_until(anchor)
                self.play(Write(r), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(opens, rpanel, t_glyph, t_lab, not_mem)), run_time=0.5)

        # 4 ---------------------------------------------------------------- one JSON definition; who runs where
        jdoc = VGroup(RoundedRectangle(width=3.8, height=1.7, corner_radius=0.1, stroke_color=S.WHITE,
                                       stroke_width=2).set_fill(S.GREY_DARKER, 1))
        jl = VGroup(mono("{ \"Steps\": [ … ] }", 20, S.WHITE), sans("pipeline definition · JSON", 20, S.GREY))
        jl.arrange(DOWN, buff=0.15).move_to(jdoc[0])
        jdoc.add(jl)
        jdoc.move_to([-4.6, -1.95, 0])
        reqs = VGroup(*[chip(t, KITCHEN_C, size=20, fill=0.12) for t in
                        ("CreateProcessingJob × 3", "CreateTrainingJob")]).arrange(DOWN, buff=0.15)
        reqs.move_to([1.4, -1.85, 0])
        same = sans("same kind of requests as the launcher", 20, S.GREY).next_to(reqs, DOWN, buff=0.15)
        cols = [("laptop", S.GREY, ["pipeline.py"]), ("rented GPU", KITCHEN_C, ["train.py"]),
                ("retrieve", OUR_C, ["serves the model"]),
                ("processing jobs", QUESTION_C, ["pipeline_steps.py", "Preprocess · Evaluate", "· Approve"])]
        who = VGroup()
        for name, col, items in cols:
            h = sans(name, 20, col)
            its = VGroup(*[(mono if "." in t and " " not in t else serif)(t, 20, S.WHITE) for t in items])
            its.arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            inner = VGroup(h, its).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            fr = RoundedRectangle(width=max(inner.width + 0.3, 2.0), height=1.6, corner_radius=0.1, stroke_color=col,
                                  stroke_width=2 if name != "processing jobs" else 3)
            inner.move_to(fr).align_to(fr, UP).shift(DOWN * 0.15)
            who.add(VGroup(fr, inner))
        who.arrange(RIGHT, buff=0.15).move_to([0, -2.1, 0])
        who_l = sans("who runs where", 20, S.GREY).next_to(who, UP, buff=0.1).align_to(who, LEFT)
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeIn(jdoc, shift=UP * 0.2), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in reqs], lag_ratio=0.3), FadeIn(same),
                      run_time=0.8)
            self.play(*[r.animate.move_to(jdoc[0].get_center()).scale(0.3).set_opacity(0) for r in reqs],
                      run_time=0.8)
            self.remove(reqs)
            self.play(Indicate(jdoc[0], color=S.WHITE), run_time=0.5)
            vo.wait_until("Preprocess, evaluate and approve")
            self.play(FadeOut(VGroup(jdoc, same)), run_time=0.4)
            self.play(FadeIn(who_l), LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in who[:3]], lag_ratio=0.15),
                      run_time=0.8)
            self.play(FadeIn(who[3], shift=LEFT * 0.3), run_time=0.6)
            self.play(*[Indicate(B[k].frame, color=QUESTION_C) for k in ("Preprocess", "Evaluate", "Approve")],
                      run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(who, who_l)), run_time=0.5)

        # 5 ---------------------------------------------------------------- quick check q7: whose hat?
        you = badge("AC215").move_to([-4.2, -1.45, 0])
        you_l = serif("your badge: creates and starts the pipeline", 22, S.WHITE).next_to(you, RIGHT, buff=0.3)
        you_l.align_to([-1.5, 0, 0], LEFT)
        role = hat(ROLE_NAME, width=0.8, size=20).move_to([-4.2, -2.75, 0])
        role_l = serif("creates the jobs and is what they run as", 22, S.WHITE)
        role_l.align_to([-1.5, 0, 0], LEFT)
        role_l.shift(UP * (role.shape.get_center()[1] - role_l.get_center()[1]))
        q = quick_check("When the pipeline's Train step runs,\nwhose hat is on the job?", width=6.0, size=24)
        a = answer_card("The execution role's.\nYou only started the pipeline.", width=6.0, size=24)
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(B["Evaluate"], *[e for _, _, e in dag.edges[1:2]], pink[1], B["Decide"], B["Approve"], B["Fail"], *[e for _, _, e in dag.edges[2:]],
                                     dag.marks, pink[2:])), run_time=0.5)
            q.move_to([6.45 - q.width / 2, 0.9, 0])
            self.play(FadeIn(q, shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(you), FadeIn(you_l), run_time=0.5)
            self.play(FadeIn(role), FadeIn(role_l), run_time=0.5)
            vo.wait_until("The execution role's")
            a.move_to(q)
            on_train = role.shape.copy()
            self.play(FadeOut(q), FadeIn(a), run_time=0.5)
            self.play(on_train.animate.scale(0.8).next_to(B["Train"].frame, UP, buff=0.05), run_time=0.9)
            self.play(Indicate(role_l, color=QUESTION_C), run_time=0.6)
            vo.wait_until("You only started")
            self.play(Indicate(you_l, color=QUESTION_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
