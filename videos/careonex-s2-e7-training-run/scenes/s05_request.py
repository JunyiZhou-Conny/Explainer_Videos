"""S05 · One request rents a kitchen (RequestBody).

0. "Who runs where": files fly from the reranker package into three columns (laptop: launch / jobs / pipeline;
   the rented GPU: exactly the 7 tarball members; retrieve: cross_encoder_reranker.py). The card shrinks to a chip.
1. Not a server we log into: one API call, CreateTrainingJob. A terminal types the launch command (dry run, toy
   export: "extra · built offline, not sent"). The JSON panel (abridged, real keys) and an empty kitchen.
2. The PINK box walks the JSON; each key flies into the kitchen and becomes its part (launch.py:301-323).
3. The fingerprint in the S3 keys (launch.py:190-202) and the dry run's last lines: it prints and stops.
4. Quick check q3.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (TRACK, ARROW_C, CODE_C, DATA_HASH, ERR_C, ID_C, JOB, KITCHEN_C, LAUNCH_CMD, MONEY_C, NARRATION,
                    OUR_C, PASS_C, QUESTION_C, RECIPE_C, STORE_C, TARBALL_BYTES, answer_card, chip, course_tag,
                    evidence_tag, label_mark, mono, quick_check, sans, serif, text_panel)

SAY = NARRATION["S05"]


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


def term_panel(lines: list[str], width: float | None = None, size: float = 20, colors: dict | None = None,
               title: str = "terminal") -> VGroup:
    """A terminal window (title bar with three dots) whose texts are all >= 20 pt."""
    body = text_panel(lines, size=size, width=width, colors=colors, border=S.GREY_DARK)
    bar = RoundedRectangle(width=body.bg.width, height=0.4, corner_radius=0.1, stroke_width=0).set_fill(S.GREY_DARK, 1)
    bar.next_to(body.bg, UP, buff=-0.02)
    dots = VGroup(*[Dot(radius=0.055, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.1)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    ttl = sans(title, 20, S.GREY).move_to(bar)
    g = VGroup(bar, dots, ttl, body)
    g.rows, g.bar, g.body = body.rows, bar, body
    return g


# ------------------------------------------------------------------ kitchen icons (small, no text below 20 pt)
def icon_slip() -> VGroup:
    page = Rectangle(width=0.5, height=0.62, stroke_color=S.WHITE, stroke_width=2).set_fill(S.WHITE, 0.08)
    rows = VGroup(*[Line(LEFT * 0.16, RIGHT * 0.16, color=S.WHITE, stroke_width=1.5) for _ in range(4)])
    rows.arrange(DOWN, buff=0.1).move_to(page)
    return VGroup(page, rows)


def icon_hat(color: str = ID_C, width: float = 0.8) -> VGroup:
    brim = Line(LEFT * width / 2, RIGHT * width / 2, color=color, stroke_width=4)
    crown = Polygon(LEFT * width * 0.3, LEFT * width * 0.22 + UP * width * 0.45, RIGHT * width * 0.22 + UP *
                    width * 0.45, RIGHT * width * 0.3, stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    return VGroup(crown, brim)


def icon_crate(w: float = 0.85, h: float = 0.6) -> VGroup:
    box = Rectangle(width=w, height=h, stroke_color=KITCHEN_C, stroke_width=2.5).set_fill(KITCHEN_C, 0.15)
    planks = VGroup(*[Line(box.get_left() + UP * (h / 2 - i * h / 3), box.get_right() + UP * (h / 2 - i * h / 3),
                           color=KITCHEN_C, stroke_width=1.5) for i in (1, 2)])
    diag = Line(box.get_corner(DL), box.get_corner(UR), color=KITCHEN_C, stroke_width=1.5, stroke_opacity=0.6)
    return VGroup(box, planks, diag)


def icon_recipe() -> VGroup:
    card = RoundedRectangle(width=0.75, height=0.5, corner_radius=0.05, stroke_color=RECIPE_C,
                            stroke_width=2).set_fill(RECIPE_C, 0.15)
    rules = VGroup(*[Line(LEFT * 0.25, RIGHT * 0.2, color=RECIPE_C, stroke_width=1.2) for _ in range(3)])
    rules.arrange(DOWN, buff=0.08).move_to(card).shift(LEFT * 0.04)
    notes = VGroup(*[Line(ORIGIN, RIGHT * 0.12, color=QUESTION_C, stroke_width=2).rotate(0.4)
                     for _ in range(3)]).arrange(DOWN, buff=0.06).next_to(card, RIGHT, buff=0.06)
    return VGroup(card, rules, notes)


def icon_groceries() -> VGroup:
    return VGroup(*[Rectangle(width=0.36, height=0.3, stroke_color=STORE_C, stroke_width=2).set_fill(STORE_C, 0.25)
                    for _ in range(3)]).arrange(RIGHT, buff=0.08)


def icon_oven() -> VGroup:
    body = RoundedRectangle(width=0.8, height=0.55, corner_radius=0.06, stroke_color=KITCHEN_C,
                            stroke_width=2.5).set_fill(KITCHEN_C, 0.1)
    chipq = Square(side_length=0.24, stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY_DARK, 1).move_to(body)
    counter = Rectangle(width=1.2, height=0.08, stroke_width=0).set_fill(S.GREY, 0.8).next_to(body, DOWN, buff=0.03)
    return VGroup(body, chipq, counter)


def icon_timer() -> VGroup:
    ring = Circle(radius=0.28, stroke_color=MONEY_C, stroke_width=3)
    hand = Line(ring.get_center(), ring.get_center() + UP * 0.2, color=MONEY_C, stroke_width=3)
    knob = Rectangle(width=0.1, height=0.08, stroke_color=MONEY_C, stroke_width=2).next_to(ring, UP, buff=0.0)
    return VGroup(ring, hand, knob)


def icon_shelf() -> VGroup:
    plank = Rectangle(width=1.0, height=0.08, stroke_width=0).set_fill(STORE_C, 0.9)
    brk = VGroup(Line(plank.get_left() + RIGHT * 0.15, plank.get_left() + RIGHT * 0.15 + DOWN * 0.22,
                      color=STORE_C, stroke_width=2),
                 Line(plank.get_right() + LEFT * 0.15, plank.get_right() + LEFT * 0.15 + DOWN * 0.22,
                      color=STORE_C, stroke_width=2))
    spot = DashedVMobject(Rectangle(width=0.45, height=0.35, stroke_color=STORE_C, stroke_width=2),
                          num_dashes=12).next_to(plank, UP, buff=0.02)
    return VGroup(plank, brk, spot)


def icon_funnels() -> VGroup:
    fs = VGroup(*[Polygon(LEFT * 0.08 + UP * 0.08, RIGHT * 0.08 + UP * 0.08, DOWN * 0.08, stroke_color=KITCHEN_C,
                          stroke_width=1.5).set_fill(KITCHEN_C, 0.3) for _ in range(14)])
    return fs.arrange_in_grid(rows=2, cols=7, buff=0.05)


def icon_board() -> VGroup:
    board = Rectangle(width=0.9, height=0.55, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    notes = VGroup(*[Square(side_length=0.16, stroke_width=0).set_fill(QUESTION_C, 0.8) for _ in range(3)])
    notes.arrange(RIGHT, buff=0.06).move_to(board).shift(LEFT * 0.12 + UP * 0.08)
    x = label_mark(False, 0.2).move_to(board).shift(RIGHT * 0.25 + DOWN * 0.12)
    return VGroup(board, notes, x)


def icon_door() -> VGroup:
    door = Rectangle(width=0.5, height=0.7, stroke_color=S.GREY, stroke_width=2)
    knob = Dot(radius=0.03, color=S.GREY).move_to(door.get_right() + LEFT * 0.1)
    tags = VGroup(*[Rectangle(width=0.14, height=0.09, stroke_width=0).set_fill(ARROW_C, 0.9) for _ in range(4)])
    tags.arrange(DOWN, buff=0.05).next_to(door, RIGHT, buff=0.06)
    return VGroup(door, knob, tags)


CELL_X = [2.0, 3.75, 5.45]
CELL_Y = [2.15, 0.75, -0.65, -2.05]


def cell(icon: VGroup, line1: str, line2: str | None, r: int, c: int, color: str = S.WHITE) -> VGroup:
    x, y = CELL_X[c], CELL_Y[r]
    icon.move_to([x, y + 0.32, 0])
    labs = VGroup(sans(line1, 20, color))
    if line2:
        labs.add(sans(line2, 20, S.GREY))
    labs.arrange(DOWN, buff=0.05).move_to([x, y - 0.3, 0])
    g = VGroup(icon, labs)
    g.icon, g.labs = icon, labs
    return g


class RequestBody(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- who runs where
        trk = hop_strip(1)
        cols = [("on your laptop", S.GREY, -4.55, 3.7), ("inside the rented GPU", KITCHEN_C, -0.65, 3.7),
                ("inside retrieve", CODE_C, 3.95, 5.0)]
        frames = VGroup()
        heads = VGroup()
        for name, col, x, w in cols:
            fr = RoundedRectangle(width=w, height=4.6, corner_radius=0.15, stroke_color=col, stroke_width=2.5)
            if col == KITCHEN_C:
                fr = DashedVMobject(fr, num_dashes=60)
            fr.move_to([x, -0.6, 0])
            frames.add(fr)
            heads.add(sans(name, 22, col).move_to([x, 1.95, 0]))
        repo = chip("src/reranker/careonex_reranker/", OUR_C, size=22, fill=0.1).move_to([0, 2.75, 0])

        def fentry(name: str, desc: list[str], x: float, y: float) -> VGroup:
            f = mono(name, 22, OUR_C)
            d = VGroup(*[serif(t, 20, S.GREY) for t in desc]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            g = VGroup(f, d).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            g.move_to([x, y, 0])
            return g

        lap_files = VGroup(fentry("launch.py", ["builds and sends", "the request"], -4.7, 1.15),
                           fentry("jobs.py", ["status, logs, fetch,", "wandb sync"], -4.7, -0.3),
                           fentry("pipeline.py", ["the pipeline (later)"], -4.7, -1.6))
        for g in lap_files:
            g.align_to(frames[0], LEFT).shift(RIGHT * 0.25)
        gpu_lines = ["sagemaker_entry.py", "requirements.txt", "careonex_reranker/", "  __init__.py", "  data.py",
                     "  metrics.py", "  train.py", "  wandb_setup.py"]
        gpu_files = VGroup(*[mono(" " * (len(t) - len(t.lstrip())) + t.lstrip(), 20,
                                  S.WHITE if i != 2 else S.GREY) for i, t in enumerate(gpu_lines)])
        gpu_files.arrange(DOWN, buff=0.14, aligned_edge=LEFT).move_to([-0.65, -0.55, 0])
        gpu_files.align_to(frames[1], LEFT).shift(RIGHT * 0.3)
        for k in range(3, 8):
            gpu_files[k].shift(RIGHT * 0.35)
        seven = sans("7 files = the code tarball", 20, KITCHEN_C).next_to(frames[1], DOWN, buff=0.12)
        ret = VGroup(mono("careonex_retrieve/", 20, S.GREY), mono("  cross_encoder_reranker.py", 20, OUR_C),
                     serif("serves the model", 20, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        ret.move_to([3.95, 0.6, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.6)
            self.play(FadeIn(repo, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("Three files run on your laptop")
            self.play(Create(frames[0]), FadeIn(heads[0]), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(g, target_position=repo) for g in lap_files], lag_ratio=0.3), run_time=1.4)
            vo.wait_until("Seven small files travel")
            self.play(Create(frames[1]), FadeIn(heads[1]), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(g, target_position=repo) for g in gpu_files], lag_ratio=0.12),
                      run_time=1.4)
            self.play(FadeIn(seven), run_time=0.4)
            vo.wait_until("And one file runs inside retrieve")
            self.play(Create(frames[2]), FadeIn(heads[2]), run_time=0.5)
            self.play(FadeIn(ret, shift=DOWN * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 1.2))
            card = VGroup(trk, repo, frames, heads, lap_files, gpu_files, seven, ret)
            mini = chip("who runs where: laptop · GPU · retrieve", OUR_C, size=20, mono_font=False, fill=0.1)
            mini.move_to([-3.7, -3.25, 0])
            self.play(ReplacementTransform(card, mini), run_time=0.9)

        # 1 ---------------------------------------------------------------- one API call; the launcher builds it
        srv = RoundedRectangle(width=2.4, height=1.6, corner_radius=0.12, stroke_color=S.GREY, stroke_width=2.5)
        srv.move_to([-3.5, 1.2, 0])
        srv_t = VGroup(sans("a server", 22, S.GREY), mono("$ ssh …", 22, S.GREY)).arrange(DOWN, buff=0.15)
        srv_t.move_to(srv)
        cross = VGroup(Line(srv.get_corner(UL), srv.get_corner(DR), color=ERR_C, stroke_width=5),
                       Line(srv.get_corner(DL), srv.get_corner(UR), color=ERR_C, stroke_width=5))
        sm = RoundedRectangle(width=2.6, height=1.4, corner_radius=0.12, stroke_color=KITCHEN_C,
                              stroke_width=2.5).set_fill(KITCHEN_C, 0.1).move_to([3.6, 1.2, 0])
        sm_t = VGroup(sans("AWS", 20, KITCHEN_C), mono("SageMaker", 24, S.WHITE)).arrange(DOWN, buff=0.1).move_to(sm)
        lap = RoundedRectangle(width=1.6, height=1.0, corner_radius=0.1, stroke_color=S.GREY, stroke_width=2.5)
        lap.move_to([-3.2, 1.2, 0])
        lap_t = sans("laptop", 20, S.GREY).move_to(lap)
        env = VGroup(Rectangle(width=0.5, height=0.34, stroke_color=ARROW_C, stroke_width=2).set_fill(ARROW_C, 0.3))
        env.add(Line(env[0].get_corner(UL), env[0].get_center() + DOWN * 0.04, color=ARROW_C, stroke_width=2),
                Line(env[0].get_corner(UR), env[0].get_center() + DOWN * 0.04, color=ARROW_C, stroke_width=2))
        call_arrow = Arrow(lap.get_right(), sm.get_left(), buff=0.1, color=ARROW_C, stroke_width=4)
        call_l = mono("CreateTrainingJob", 22, ARROW_C).next_to(call_arrow, UP, buff=0.35)
        order_l = serif("its body: a complete order", 22, S.WHITE).next_to(call_arrow, DOWN, buff=0.35)
        term = term_panel([f"$ {LAUNCH_CMD}"], title="terminal · dry run").move_to([0, -1.7, 0])
        extra = chip("extra · built offline, not sent", S.GREY, size=20, mono_font=False, fill=0.05)
        extra.next_to(term, DOWN, buff=0.15).align_to(term, RIGHT)
        ctag = course_chip("AC215 L13 09:20", "Rent the machine, not the server").to_corner(UR, buff=0.6)
        with self.voiceover(SAY[1]) as vo:
            self.play(Create(srv), FadeIn(srv_t), run_time=0.6)
            self.play(Create(cross), run_time=0.5)
            vo.wait_until("It is one API call")
            self.play(FadeOut(VGroup(srv, srv_t, cross)), FadeIn(lap), FadeIn(lap_t), FadeIn(sm), FadeIn(sm_t),
                      FadeIn(ctag), run_time=0.6)
            self.play(GrowArrow(call_arrow), FadeIn(call_l), run_time=0.6)
            env.move_to(call_arrow.get_start())
            self.play(FadeIn(env), run_time=0.2)
            self.play(env.animate.move_to(call_arrow.get_end()), run_time=0.9)
            self.play(FadeOut(env), Flash(sm, color=ARROW_C), FadeIn(order_l), run_time=0.5)
            vo.wait_until("Here is the launcher building one")
            typed = term.rows[0]
            self.play(FadeIn(VGroup(term.bar, term.dots if hasattr(term, "dots") else VGroup(), term[1], term[2],
                                    term.body.bg)), run_time=0.4)
            self.play(AddTextLetterByLetter(typed), run_time=1.6, rate_func=linear)
            self.play(FadeIn(extra), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the JSON walk builds the kitchen
        js = ['{',
              '  "TrainingJobName": "ac215-rr-marco1-…",',
              '  "RoleArn": "…:<TEAM_ACCOUNT_ID>:role/…",',
              '  "AlgorithmSpecification": {',
              '    "TrainingImage": "…/pytorch:2.14.0-…",',
              '    "MetricDefinitions": [ 14 regexes ] },',
              '  "HyperParameters": { 25 settings },',
              '  "InputDataConfig": [ train, val, test ],',
              '  "ResourceConfig": { g4dn.xlarge ×1, 30 },',
              '  "StoppingCondition": { 7200 },',
              '  "OutputDataConfig": { "s3://…/output/" },',
              '  "Environment": { WANDB_MODE: offline … },',
              '  "Tags": [ 4 tags ]',
              '}']
        panel = text_panel(js, size=20, t2c={"<TEAM_ACCOUNT_ID>": QUESTION_C}).move_to([-2.9, 0.15, 0])
        for k in (4, 5):
            panel.rows[k].shift(RIGHT * 0.3)
        pan_src = evidence_tag("code", "launch.py:301-323 · abridged").next_to(panel, UP, buff=0.12)
        pan_src.align_to(panel, LEFT)
        job_full = mono(JOB, 20, S.WHITE)
        graded = VGroup(job_full, sans("as in the graded job", 20, S.GREY)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        graded.next_to(panel, DOWN, buff=0.12).align_to(panel, LEFT)
        dl = DashedLine(job_full.get_corner(DL) + DOWN * 0.05, job_full.get_corner(DR) + DOWN * 0.05, color=S.GREY,
                        stroke_width=2)
        kfr = DashedVMobject(RoundedRectangle(width=5.5, height=6.1, corner_radius=0.2, stroke_color=KITCHEN_C,
                                              stroke_width=2.5), num_dashes=70).move_to([3.8, 0.05, 0])
        k_l = sans("the kitchen", 22, KITCHEN_C).move_to([3.8, 2.9, 0])
        cells = {
            1: cell(icon_slip(), "order slip", "job name", 0, 0),
            2: cell(icon_hat(), "the hat", "a role", 0, 1),
            4: cell(icon_crate(), "the kitchen", "9.9 GB", 0, 2, KITCHEN_C),
            6: cell(icon_recipe(), "recipe", "25 notes", 1, 0, RECIPE_C),
            7: cell(icon_groceries(), "3 channels", "groceries", 1, 1, STORE_C),
            8: cell(icon_oven(), "T4 oven", "30 GB counter", 1, 2, KITCHEN_C),
            9: cell(icon_timer(), "2:00:00", "max time", 2, 0, MONEY_C),
            10: cell(icon_shelf(), "S3 shelf", "for the cake", 2, 1, STORE_C),
            5: cell(icon_funnels(), "14 funnels", "log patterns", 2, 2, KITCHEN_C),
            11: cell(icon_board(), "settings", "no key", 3, 0),
            12: cell(icon_door(), "4 tags", "on the door", 3, 1, ARROW_C),
        }
        steps = [(None, [1]), ("and a role, the hat", [2]), ("Which kitchen", [4]), ("Which recipe", [6]),
                 ("Which groceries", [7]), ("Which oven", [8]), ("and a two-hour timer", [9]),
                 ("Where to put the cake", [10]), ("And how we watch", [5]), ("a few settings with no key", [11]),
                 ("and four tags", [12])]
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(lap, lap_t, sm, sm_t, call_arrow, call_l, order_l, term, extra, ctag, mini)), run_time=0.5)
            self.play(FadeIn(panel, shift=RIGHT * 0.2), FadeIn(pan_src), Create(kfr), FadeIn(k_l), run_time=0.8)
            self.play(FadeIn(graded), Create(dl), run_time=0.5)
            vo.wait_until("Who: a job name")
            box = SurroundingRectangle(panel.rows[1], color=ARROW_C, buff=0.05, corner_radius=0.05, stroke_width=3)
            first = True
            for anchor, idxs in steps:
                if anchor:
                    vo.wait_until(anchor)
                row = panel.rows[idxs[0]]
                tgt = SurroundingRectangle(row, color=ARROW_C, buff=0.05, corner_radius=0.05, stroke_width=3)
                if first:
                    self.play(Create(box), run_time=0.4)
                    first = False
                else:
                    self.play(Transform(box, tgt), run_time=0.35)
                for k in idxs:
                    ghost = row.copy().set_color(ARROW_C)
                    c = cells[k]
                    self.play(ReplacementTransform(ghost, c.icon), FadeIn(c.labs, shift=UP * 0.1), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the fingerprint, the last lines
        out = [f"uploads: … sourcedir.tar.gz ({TARBALL_BYTES:,} bytes) …",
               f"  s3://…/reranker/code/marco1/{DATA_HASH}/",
               f"  s3://…/reranker/data/marco1/{DATA_HASH}/train/",
               "cost: ml.g4dn.xlarge at $0.736/h on demand; worst case $1.48",
               "      if it runs the full 2.0 h (MaxRuntimeInSeconds 7200)",
               "dry run: nothing uploaded, no job created.",
               "Add --confirm to upload and start the job."]
        tail = term_panel(out, title="the end of the dry run", colors={3: MONEY_C, 4: MONEY_C, 5: S.WHITE,
                                                                      6: S.WHITE}).move_to([0, 1.55, 0])
        # the toy sizes in GREY: the layout is real
        tsrc = evidence_tag("measured", "launch.py dry run on the test suite's toy export").next_to(tail, DOWN, buff=0.1)
        tsrc.align_to(tail, RIGHT)
        hashes = []
        for k in (1, 2):
            row = tail.rows[k]
            txt = row.text
            start = txt.replace(" ", "").replace(" ", "").find(DATA_HASH)
            hashes.append(row[start:start + len(DATA_HASH)])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(panel, pan_src, graded, dl, kfr, k_l, box, *cells.values())), run_time=0.5)
            self.play(FadeIn(tail.bar), FadeIn(tail[1]), FadeIn(tail[2]), FadeIn(tail.body.bg), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.08) for r in tail.rows], lag_ratio=0.15), run_time=1.2)
            self.play(FadeIn(tsrc), run_time=0.3)
            vo.wait_until("They carry a fingerprint")
            hl = VGroup(*[SurroundingRectangle(h, color=ARROW_C, buff=0.04, stroke_width=3) for h in hashes])
            self.play(Create(hl), *[h.animate.set_color(ARROW_C) for h in hashes], run_time=0.6)
            ins = VGroup(chip("the data rows", STORE_C, size=20, mono_font=False, fill=0.1),
                         chip("the 7 code files", RECIPE_C, size=20, mono_font=False, fill=0.1))
            ins.arrange(DOWN, buff=0.2).move_to([-4.6, -1.75, 0])
            hb = RoundedRectangle(width=1.6, height=0.8, corner_radius=0.1, stroke_color=S.WHITE,
                                  stroke_width=2).move_to([-1.6, -1.75, 0])
            hb_t = sans("hash", 22, S.WHITE).move_to(hb)
            a1 = VGroup(*[Arrow(c.get_right(), hb.get_left(), buff=0.08, color=S.GREY, stroke_width=3) for c in ins])
            hv = mono(DATA_HASH, 24, ARROW_C).move_to([1.4, -1.75, 0])
            a2 = Arrow(hb.get_right(), hv.get_left(), buff=0.1, color=ARROW_C, stroke_width=3)
            addr = serif("same inputs → same S3 keys", 24, S.WHITE).next_to(hv, RIGHT, buff=0.35)
            if addr.get_right()[0] > 6.5:
                addr.next_to(hv, DOWN, buff=0.2)
            hsrc = evidence_tag("code", "launch.py:190-202").move_to([-4.6, -2.85, 0]).align_to(np.array([-6.4, 0, 0]), LEFT)
            self.play(FadeIn(ins), FadeIn(hb), FadeIn(hb_t), run_time=0.5)
            self.play(LaggedStart(*[GrowArrow(a) for a in a1], lag_ratio=0.2), run_time=0.5)
            self.play(GrowArrow(a2), FadeIn(hv, shift=RIGHT * 0.2), run_time=0.5)
            self.play(TransformFromCopy(hv, hashes[0]), TransformFromCopy(hv, hashes[1]), FadeIn(addr), FadeIn(hsrc),
                      run_time=0.8)
            vo.wait_until("And notice the last lines")
            self.play(FadeOut(VGroup(ins, hb, hb_t, a1, a2, hv, addr, hsrc, hl)), run_time=0.4)
            last = VGroup(*[SurroundingRectangle(tail.rows[k], color=MONEY_C, buff=0.04, stroke_width=2)
                            for k in (3, 4)])
            self.play(Create(last), run_time=0.5)
            vo.wait_until("and then it stops")
            lap2 = RoundedRectangle(width=1.8, height=1.0, corner_radius=0.1, stroke_color=S.GREY,
                                    stroke_width=2.5).move_to([-4.6, -2.0, 0])
            lap2_t = sans("laptop", 22, S.GREY).move_to(lap2)
            aws2 = RoundedRectangle(width=2.2, height=1.0, corner_radius=0.1, stroke_color=KITCHEN_C,
                                    stroke_width=2.5).set_fill(KITCHEN_C, 0.08).move_to([4.4, -2.0, 0])
            aws2_t = sans("AWS", 22, KITCHEN_C).move_to(aws2)
            wall = Line([0.6, -1.4, 0], [0.6, -2.6, 0], color=S.WHITE, stroke_width=8)
            wall_l = mono("--confirm ?", 22, S.WHITE).next_to(wall, DOWN, buff=0.12)
            self.play(FadeIn(VGroup(lap2, lap2_t, aws2, aws2_t)), Create(wall), FadeIn(wall_l), run_time=0.6)
            req = VGroup(Rectangle(width=0.5, height=0.34, stroke_color=ARROW_C, stroke_width=2).set_fill(ARROW_C, 0.3))
            req.move_to(lap2.get_right() + RIGHT * 0.35)
            self.play(FadeIn(req), run_time=0.2)
            self.play(req.animate.move_to([0.25, -2.0, 0]), run_time=0.8, rate_func=rate_functions.rush_into)
            stop = label_mark(False).next_to(wall, UP, buff=0.12)
            self.play(Flash(wall, color=ERR_C), FadeIn(stop, scale=1.4), req.animate.shift(LEFT * 0.3), run_time=0.5)
            vo.wait_until("Nothing is uploaded")
            nb = VGroup(*[SurroundingRectangle(tail.rows[k], color=S.WHITE, buff=0.04, stroke_width=2) for k in (5, 6)])
            self.play(Create(nb), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(tail, tsrc, last, nb, lap2, lap2_t, aws2, aws2_t, wall, wall_l, req, stop,
                                 *hashes)), run_time=0.6)

        # 4 ---------------------------------------------------------------- quick check q3
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Why does the launcher print the whole request and then stop?", width=11.8,
                             size=24)
            qc.move_to([0, 1.5, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Because every value")
            ans = answer_card("Anyone allowed to describe the job can read every value later,\n"
                              "and a typo fails on your laptop, before anything is uploaded or billed.\n"
                              "--confirm is a deliberate second step.", width=12.0, size=24)
            ans.next_to(qc, DOWN, buff=0.4)
            self.play(FadeIn(ans, shift=UP * 0.15), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
