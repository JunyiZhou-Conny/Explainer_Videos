"""S06 · Only the top slab travels (OnlyTheTopSlab).

1. 11-12 01:26 UTC: the model-only swap. Dockerfile.swap-model (ARG BASE / FROM ${BASE} fed by the runbook's digest
   line; RUN rm -rf; COPY). Born-on chip 253bd9d · 11-12 01:40 UTC.
2. The deploy image's slab stack: laptop copy (two new slabs on top) vs ECR's shelf (old stack). ≈ 2 GB vs ≈ 88 MB.
   PONDER P2.
3. The push as a checklist: "do you have sha256:…?" per slab → "already exists"; only the model slab (88 MB counter)
   and a tiny deletion slab travel (PURPLE INFERRED).
4. The deletion sheet: a new top layer hides; it doesn't shrink (PURPLE INFERRED).
5. The riddle: 88 MB = the new layer · 547 MB = vacuum-packed on the shelf · ≈ 2 GB = unpacked on disk.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CLAUDE_C, DEPLOY_STACK, GUESS_C, LAPTOP_MODEL_C, LAYER_C, MODEL_OUTLINE, NARRATION,
                    OK_C, QUESTION_C, STACK_THICK, TRACK_P1, chip, evidence_tag, inferred, mark_ok, mono,
                    pause_and_ponder, sans, serif, slab, strip, terminal, text_panel, tracker)

SAY = NARRATION["S06"]
OLD_MODEL = "/models/reranker · laptop model"
NEW_MODEL = "/models/reranker · SageMaker · 88 MB"
DEL_LABEL = "RUN rm -rf /models/reranker"
# Short screen labels for the stack views, bottom-up (same order as common.DEPLOY_STACK)
SHORT = [("python:3.12-slim", "slab"), ("uv", "slab"), ("pyproject + uv.lock", "slab"),
         ("uv sync: torch …", "thick"), ("code", "slab"), ("uv sync (project)", "slab"), ("useradd app", "slab"),
         ("ENV / CMD", "strip"), ("old model (laptop)", "old")]
SHORT_DEL = "rm -rf model"
SHORT_NEW = "new model · 88 MB"


def thin(label: str, width: float, color: str, fill: float, height: float = 0.32, size: float = 20) -> VGroup:
    """A thin sheet (settings strip or the PURPLE deletion layer) with a readable label."""
    r = Rectangle(width=width, height=height, stroke_color=color, stroke_width=1.5).set_fill(color, fill)
    t = mono(label, size, S.WHITE)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def del_sheet(width: float, height: float = 0.32, size: float = 20, label: str = DEL_LABEL) -> VGroup:
    """The thin translucent PURPLE deletion layer."""
    return thin(label, width, GUESS_C, 0.25, height=height, size=size)


def build_layers(width: float = 4.0, h: float = 0.36, size: float = 20, with_new: bool = True) -> list:
    """Bottom-up list of layer mobjects (not yet arranged): the old deploy stack (laptop model on top), then
    optionally the deletion sheet and the new SageMaker model slab."""
    out = []
    for lab, kind in SHORT:
        if kind == "old":
            m = slab(lab, width=width, height=h, size=size, outline=LAPTOP_MODEL_C)
        elif kind == "strip":
            m = thin(lab, width, S.WHITE, 0.15, height=h * 0.85, size=size)
        else:
            m = slab(lab, width=width, height=h, size=size, thick=(kind == "thick"))
        out.append(m)
    if with_new:
        out.append(del_sheet(width, height=h * 0.85, size=size, label=SHORT_DEL))
        out.append(slab(SHORT_NEW, width=width, height=h, size=size, outline=MODEL_OUTLINE))
    return out


def stack_up(layers: list, buff: float = 0.05) -> VGroup:
    return VGroup(*layers).arrange(UP, buff=buff)


def retitle(term: VGroup, s: str) -> VGroup:
    """Swap the kit terminal's 18 pt title for a 20 pt one."""
    t = sans(s, 20, S.GREY)
    if t.width > term.bar.width - 1.2:
        t.scale_to_fit_width(term.bar.width - 1.2)
    t.move_to(term.bar)
    term.submobjects[2] = t
    return term


class OnlyTheTopSlab(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P1, "ECR shelf")

        # 1 ---------------------------------------------------------------- the model-only swap recipe
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            when = chip("11-12 01:26 UTC", S.GREY, size=22, fill=0.08).next_to(trk, DOWN, buff=0.3)
            self.play(FadeIn(when), run_time=0.5)
            vo.wait_until("the team swapped only the model")
            mini = stack_up([slab(s, width=4.4, height=0.4, size=20) for s in
                             ("python:3.12-slim", "uv sync: torch …", "careonex_retrieve (code)")])
            old = slab("laptop model", width=4.4, height=0.4, size=20, outline=LAPTOP_MODEL_C)
            VGroup(*mini, old).arrange(UP, buff=0.05)
            whole = VGroup(mini, old).move_to([0, -0.4, 0])
            self.play(FadeIn(whole, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("Marco's laptop model out")
            self.play(old.animate.shift(LEFT * 4.2).set_opacity(0.3), run_time=1.0)
            vo.wait_until("the SageMaker model in")
            new = slab("SageMaker model", width=4.4, height=0.4, size=20, outline=MODEL_OUTLINE)
            new.move_to(mini.get_top() + UP * (0.05 + 0.2) + RIGHT * 4.2)
            self.play(new.animate.shift(LEFT * 4.2), FadeOut(old), run_time=1.0)
            vo.wait_until("The recipe starts")
            self.play(FadeOut(VGroup(mini, new, when)), run_time=0.5)
            lines = ["# Replace only the reranker model in a deployed retrieve image …",
                     "# BASE = the deployed image in ECR, pinned by digest. …",
                     "ARG BASE",
                     "FROM ${BASE}",
                     "RUN rm -rf /models/reranker",
                     "COPY --chown=app:app . /models/reranker"]
            panel = text_panel(lines, size=20, colors={0: S.GREY, 1: S.GREY})
            title_ = sans("deploy/retrieve/Dockerfile.swap-model", 20, S.GREY)
            VGroup(title_, panel).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(trk, DOWN, buff=0.2)
            self.play(FadeIn(title_), FadeIn(panel), run_time=0.8)
            vo.wait_until("pinned by its digest")
            base = terminal(["BASE=$(docker image inspect \"$REGISTRY/ac215-retrieve:$LIVE\" \\",
                             "        --format '{{index .RepoDigests 0}}')"], title="runbook", size=20)
            retitle(base, "runbook")
            base.next_to(panel, DOWN, buff=0.35).align_to(panel, LEFT)
            hl = RoundedRectangle(width=VGroup(panel.rows[2], panel.rows[3]).width + 0.16,
                                  height=VGroup(panel.rows[2], panel.rows[3]).height + 0.14, corner_radius=0.05,
                                  stroke_width=0).set_fill(QUESTION_C, 0.22).move_to(VGroup(panel.rows[2], panel.rows[3]))
            arr = CurvedArrow(base.body.bg.get_left() + RIGHT * 0.02, panel.rows[2].get_left() + LEFT * 0.12,
                              angle=-PI / 2, color=QUESTION_C, stroke_width=3)
            self.play(FadeIn(base), run_time=0.6)
            self.play(Create(arr), FadeIn(hl), run_time=0.7)
            cap = serif("pinned by digest, not tag: the exact box that is live", 26, QUESTION_C)
            cap.next_to(base, DOWN, buff=0.3).set_x(0)
            self.play(FadeIn(cap), run_time=0.6)
            vo.wait_until("It deletes the old model folder")
            hl2 = RoundedRectangle(width=panel.rows[4].width + 0.16, height=panel.rows[4].height + 0.14,
                                   corner_radius=0.05, stroke_width=0).set_fill(GUESS_C, 0.3).move_to(panel.rows[4])
            self.play(FadeOut(hl), FadeOut(arr), FadeIn(hl2), run_time=0.5)
            vo.wait_until("and copies in the new one")
            hl3 = RoundedRectangle(width=panel.rows[5].width + 0.16, height=panel.rows[5].height + 0.14,
                                   corner_radius=0.05, stroke_width=0).set_fill(LAYER_C, 0.3).move_to(panel.rows[5])
            born = chip("born 253bd9d · 11-12 01:40 UTC", CLAUDE_C, size=20, fill=0.1)
            tagc = evidence_tag("code")
            foot = VGroup(born, tagc).arrange(RIGHT, buff=0.3).next_to(cap, DOWN, buff=0.3)
            self.play(FadeIn(hl3), FadeIn(foot), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- two stacks, two numbers
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(title_, panel, base, cap, hl2, hl3, foot)), run_time=0.5)
            left_layers = build_layers()
            left = stack_up(left_layers)
            left.move_to([-4.2, 0, 0]).align_to([0, -3.3, 0], DOWN)
            full_right = stack_up(build_layers()).move_to([4.2, 0, 0]).align_to([0, -3.3, 0], DOWN)
            right_layers = build_layers(with_new=False)
            for m, ref in zip(right_layers, full_right):
                m.move_to(ref)
            right = VGroup(*right_layers)
            lh = sans("BUILD MACHINE", 20, S.GREY).next_to(left, UP, buff=0.15)
            rh = sans("ECR SHELF · ac215-retrieve", 20, AWS_C).next_to(full_right, UP, buff=0.15)
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.15) for m in left_layers[:9]], lag_ratio=0.08),
                      LaggedStart(*[FadeIn(m, shift=DOWN * 0.15) for m in right_layers], lag_ratio=0.08),
                      FadeIn(lh), FadeIn(rh), run_time=1.4)
            self.play(LaggedStart(*[FadeIn(m, shift=DOWN * 0.3) for m in left_layers[9:]], lag_ratio=0.4),
                      run_time=0.8)
            vo.wait_until("The image is about")
            n1 = VGroup(serif("image", 26, S.GREY), mono("≈ 2 GB", 32, S.WHITE)).arrange(DOWN, buff=0.1)
            n1.move_to([0, 0.9, 0])
            br = Brace(left, RIGHT, color=S.GREY)
            self.play(FadeIn(n1), GrowFromCenter(br), run_time=0.7)
            vo.wait_until("But the push")
            n2 = VGroup(serif("push", 26, S.GREY), mono("≈ 88 MB", 32, QUESTION_C)).arrange(DOWN, buff=0.1)
            n2.move_to([0, -0.6, 0])
            self.play(FadeIn(n2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        card = pause_and_ponder(self, "Swapping only the model uploads 88 MB, not 2 GB.\nWhy?", seconds=8)

        # 3 ---------------------------------------------------------------- the checklist push
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(card), FadeOut(VGroup(n1, n2, br)), run_time=0.5)
            vo.wait_until("each layer has its own fingerprint")
            fps = VGroup(*[mono("sha256:…", 18, S.WHITE).set_opacity(0.0) for _ in left_layers])
            self.play(LaggedStart(*[Indicate(m.frame, color=S.WHITE, scale_factor=1.03) for m in left_layers],
                                  lag_ratio=0.05), run_time=1.0)
            ex = VGroup(mark_ok(0.3, S.WHITE), serif("already exists", 22, S.WHITE)).arrange(RIGHT, buff=0.12)
            ex.move_to([0, 2.55, 0])
            vo.wait_until("Before uploading")
            ticks = VGroup()

            def ask(i, rt):
                q = chip("have sha256:…?", S.WHITE, size=20, fill=0.05)
                q.next_to(left_layers[i], RIGHT, buff=0.1)
                self.play(FadeIn(q, scale=0.8), run_time=rt * 0.25)
                self.play(q.animate.next_to(right_layers[i], LEFT, buff=0.1), run_time=rt * 0.45)
                t = mark_ok(0.26, S.WHITE).next_to(right_layers[i], RIGHT, buff=0.08)
                ticks.add(t)
                self.play(FadeOut(q), Create(t), run_time=rt * 0.3)

            ask(0, 1.3)
            self.play(FadeIn(ex), run_time=0.4)
            vo.wait_until("Python, uv, torch")
            for i in range(1, 9):
                ask(i, 0.55)
            vo.wait_until("Only the new top layer")
            top = left_layers[10]
            q = chip("have sha256:…?", S.WHITE, size=20, fill=0.05).next_to(top, RIGHT, buff=0.1)
            self.play(FadeIn(q, scale=0.8), run_time=0.3)
            no = serif("no: send it", 22, QUESTION_C).move_to([0, 1.9, 0])
            self.play(q.animate.move_to([0, 1.45, 0]), FadeIn(no), run_time=0.5)
            mb = ValueTracker(0)
            counter = always_redraw(lambda: mono(f"{int(mb.get_value()):>2d} MB", 30, QUESTION_C).move_to([0, 0.6, 0]))
            self.add(counter)
            traveller = top.copy()
            self.play(FadeOut(q), traveller.animate.move_to(full_right[10]), mb.animate.set_value(88),
                      run_time=2.2, rate_func=linear)
            vo.wait_until("plus a tiny layer")
            dtrav = left_layers[9].copy()
            self.play(dtrav.animate.move_to(full_right[9]), run_time=1.0)
            inf = VGroup(inferred(size=20), serif("until the push log is captured", 22, GUESS_C)
                         ).arrange(DOWN, buff=0.1).move_to([0, -0.6, 0])
            self.play(FadeIn(inf), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the deletion sheet
        with self.voiceover(SAY[3]) as vo:
            self.remove(counter)
            self.play(*[FadeOut(m) for m in self.mobjects if m is not trk], run_time=0.6)
            oldm = slab(OLD_MODEL, width=5.6, height=0.75, size=26, outline=LAPTOP_MODEL_C).move_to([0, -1.0, 0])
            below = VGroup(*[slab(s, width=5.6, height=0.5, size=20) for s in ("useradd app", "careonex_retrieve (code)")])
            below.arrange(DOWN, buff=0.06).next_to(oldm, DOWN, buff=0.06)
            self.play(FadeIn(below), FadeIn(oldm), run_time=0.8)
            vo.wait_until("Removing a folder")
            sheet = del_sheet(5.6, height=0.4, size=22).move_to([0, 2.0, 0])
            self.play(FadeIn(sheet, shift=DOWN * 0.3), run_time=0.6)
            self.play(sheet.animate.next_to(oldm, UP, buff=0.06), run_time=0.9)
            vo.wait_until("doesn't shrink the image")
            meter = VGroup(serif("image size:", 24, S.GREY), mono("same bytes", 24, S.WHITE), mono("+ a little", 24, S.WHITE)
                           ).arrange(DOWN, buff=0.08).move_to([4.7, 1.4, 0])
            self.play(FadeIn(meter), run_time=0.6)
            vo.wait_until("It lays a sheet")
            hidden = serif("hidden", 24, S.GREY).next_to(oldm, LEFT, buff=0.2)
            newm = slab("/models/reranker · SageMaker", width=5.6, height=0.75, size=26, outline=MODEL_OUTLINE)
            newm.next_to(sheet, UP, buff=0.06)
            self.play(oldm.frame.animate.set_fill(S.GREY, 0.25).set_stroke(S.GREY), oldm.label.animate.set_opacity(0.5),
                      FadeIn(hidden), FadeIn(newm, shift=DOWN * 0.6), run_time=0.9)
            vo.wait_until("which stays underneath")
            stays = VGroup(Brace(oldm, RIGHT, color=GUESS_C), serif("still stored:\nbytes and all", 22, GUESS_C))
            stays[1].next_to(stays[0], RIGHT, buff=0.12)
            capt = VGroup(inferred(size=20), serif("a new top layer hides; it doesn't shrink", 26, GUESS_C)
                          ).arrange(RIGHT, buff=0.2).move_to([0, -3.0, 0])
            self.play(FadeIn(stays), FadeIn(capt), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the size riddle
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not trk], run_time=0.6)
            riddle = VGroup(sans("THE RIDDLE", 20, QUESTION_C), mono("88 MB · 547 MB · ≈ 2 GB", 24, S.WHITE)
                            ).arrange(RIGHT, buff=0.3).next_to(trk, DOWN, buff=0.25)
            fl = build_layers(width=4.0, h=0.3, size=20)
            fluffy = VGroup(*fl).arrange(UP, buff=0.1).move_to([-4.2, 0, 0]).align_to([0, -2.4, 0], DOWN)
            fh = sans("BUILD MACHINE", 20, S.GREY).next_to(fluffy, DOWN, buff=0.15)
            self.play(FadeIn(riddle), FadeIn(fluffy, lag_ratio=0.05), FadeIn(fh), run_time=1.0)
            vo.wait_until("88 megabytes is that one new layer")
            glow = SurroundingRectangle(fl[10], color=QUESTION_C, buff=0.06, stroke_width=4)
            r88 = VGroup(mono("88 MB", 28, QUESTION_C), serif("= the one new layer", 24, QUESTION_C)
                         ).arrange(DOWN, buff=0.08).move_to([0, 1.6, 0])
            a88 = Arrow(r88.get_left(), glow.get_right(), buff=0.1, color=QUESTION_C, stroke_width=3)
            self.play(Create(glow), FadeIn(r88), GrowArrow(a88), run_time=0.9)
            vo.wait_until("547 megabytes")
            packed = fluffy.copy()
            target = fluffy.copy()
            for m in target:
                m.stretch(0.45, 1)
            target.arrange(UP, buff=0.03).move_to([4.2, 0, 0]).align_to([0, -2.4, 0], DOWN)
            for m in target:
                m.frame.set_stroke(width=2)
                m.label.set_opacity(0)
            self.play(Transform(packed, target), run_time=1.6)
            ph = sans("ECR SHELF", 20, AWS_C).next_to(target, DOWN, buff=0.15).align_to(fh, DOWN)
            r547 = VGroup(mono("547 MB stored", 28, S.WHITE), serif("vacuum-packed", 24, S.GREY)
                          ).arrange(DOWN, buff=0.08).move_to([0, 0.0, 0])
            a547 = Arrow(r547[0].get_right(), target.get_corner(UL) + RIGHT * 0.3, buff=0.1, color=S.GREY,
                         stroke_width=3)
            self.play(FadeIn(ph), FadeIn(r547), GrowArrow(a547), run_time=0.8)
            vo.wait_until("About two gigabytes")
            r2 = VGroup(mono("≈ 2 GB on disk", 28, S.WHITE), serif("unpacked", 24, S.GREY)).arrange(DOWN, buff=0.08)
            r2.move_to([0, -1.6, 0])
            a2 = Arrow(r2.get_left(), fluffy.get_right() + DOWN * 1.2, buff=0.1, color=S.GREY, stroke_width=3)
            self.play(FadeIn(r2), GrowArrow(a2), run_time=0.8)
            inf = inferred("until the shelf is queried", size=20).move_to([0, -2.75, 0])
            self.play(FadeIn(inf), run_time=0.5)
            vo.wait_until("Same box, weighed two ways")
            self.play(Indicate(fluffy, color=S.WHITE, scale_factor=1.02), Indicate(packed, color=S.WHITE,
                                                                                   scale_factor=1.02), run_time=1.0)
            err = chip("226 MB / 1.42 GB = arm64 builds on a Mac (exercise 4)", S.GREY, size=20, mono_font=False,
                       fill=0.05).move_to([0, -3.3, 0])
            self.play(FadeIn(err), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
