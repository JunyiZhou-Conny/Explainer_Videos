"""S17 · How many microservices? and recap.

1. LadderTop: E6's ladder as a column, built bottom-up while a PINK token climbs it: process → container → VM →
   Docker Desktop's VM → Fargate task, one container in its own tiny VM (dashed ORANGE; PURPLE INFERRED footnote:
   AWS has said Fargate tasks run in Firecracker microVMs; not checked for ours).
2. Three trays: on AWS 1 (retrieve, LIBRARY reranker inside) · on the laptop by default 2 · in Compose 9 services
   from 8 images. ORANGE "services we call, not run" (CALLED_NOT_RUN); tokens go out from retrieve and come back.
   M4 stamp: the AWS tray empties ("deleted 11-26 · M4 adds no AWS"); M5: a dashed "recreate" outline.
3. "If the TF asks" (M4 due 12-01): #7 and #8 from SEASON2's TF questions, revealed clause by clause; an errata
   ticker (BRIEF "Errata" 1–4, 6, 9, 13) changes one chip at a time along the bottom.
4. "Test yourself" (BRIEF "Recap", nine questions) + see E9 / E10 / E11 chips. Hold, fade all.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CALLED_NOT_RUN, CONT_C, ERR_C, GUESS_C, LIB_C, NARRATION, OK_C, PORT_C, QUESTION_C,
                    chip, dashed_outline, inferred, mono, road_label, sans, serif, stamp)

SAY = NARRATION["S17"]


# ------------------------------------------------------------------ helpers (this scene only)
def blue_chip(name: str, size: float = 20, color: str = CONT_C) -> VGroup:
    t = mono(name, size, S.WHITE)
    r = RoundedRectangle(width=t.width + 0.36, height=t.height + 0.3, corner_radius=0.08, stroke_color=color,
                         stroke_width=2.5).set_fill(color, 0.15).move_to(t)
    return VGroup(r, t)


def retrieve_box() -> VGroup:
    lib = VGroup(sans("LIBRARY", 20, LIB_C), mono("reranker", 20, S.WHITE)).arrange(RIGHT, buff=0.15)
    libr = RoundedRectangle(width=lib.width + 0.3, height=lib.height + 0.24, corner_radius=0.06,
                            stroke_color=LIB_C, stroke_width=2).set_fill(LIB_C, 0.12).move_to(lib)
    name = VGroup(sans("CONTAINER", 20, CONT_C), mono("retrieve", 24, S.WHITE)).arrange(RIGHT, buff=0.2)
    inner = VGroup(name, VGroup(libr, lib)).arrange(DOWN, buff=0.15)
    frame = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.1,
                             stroke_color=CONT_C, stroke_width=3).set_fill(CONT_C, 0.1).move_to(inner)
    return VGroup(frame, inner)


def tray(label: str, width: float, height: float, color: str = S.GREY) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=color, stroke_width=2.5
                         ).set_fill(color, 0.05)
    lab = serif(label, 22, S.WHITE).next_to(r.get_corner(UL), DR, buff=0.12)
    g = VGroup(r, lab)
    g.frame, g.label = r, lab
    return g


def qa_card(num: str, question: str, answer_lines: list[str], width: float = 12.2) -> VGroup:
    q = VGroup(mono(num, 22, QUESTION_C), serif(question, 26, QUESTION_C)).arrange(RIGHT, buff=0.2)
    ans = VGroup(*[serif(a, 22, S.WHITE) for a in answer_lines]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    inner = VGroup(q, ans).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    if inner.width > width - 0.5:
        inner.scale_to_fit_width(width - 0.5)
    bg = RoundedRectangle(width=width, height=inner.height + 0.4, corner_radius=0.12, stroke_color=QUESTION_C,
                          stroke_width=2).set_fill(S.BG, 0.95)
    inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.25)
    g = VGroup(bg, inner)
    g.bg, g.q, g.ans = bg, q, ans
    return g


ERRATA = ["README: ‘deployed’ → it ran 11-11 to 11-26",
          "‘two placeholders’ → there are three",
          "‘secrets left out’ → now in the JSON",
          "‘EMF does nothing’ → it shipped 11-12",
          "cloud compose file → points at a deleted host",
          "image size four ways → label each number",
          "‘a bad image never takes traffic’ → 5 % for 3 min, then 100 %"]

TEST = ["Two builds of the deploy image: why bake the model in?",
        "Mac says linux/arm64: two fixes and their cost",
        "Decode the image address; why pin BASE by digest?",
        "2.1 GB, 547 MB, 88 MB: what does each one weigh?",
        "Our cluster, service, task definition and task?",
        "Read three fields of the JSON; name two keys left out",
        "Why 4 vCPU and not 2? Why does idle still cost?",
        "Four Rosetta rows; two reasons we skipped Kubernetes",
        "Microservices on AWS in M3? And in M4?"]


class LadderTopRecap(VoiceScene):
    def construct(self):
        top = road_label("recap").to_edge(UP, buff=0.4)

        # 1 ---------------------------------------------------------------- the ladder gets its last rung
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(top), run_time=0.5)
            cx, w, h, pitch, y0 = -2.3, 5.6, 0.78, 1.1, -2.55
            rails = VGroup(Line([cx - w / 2 - 0.25, y0 - 0.55, 0], [cx - w / 2 - 0.25, y0 + 4 * pitch + 0.55, 0]),
                           Line([cx + w / 2 + 0.25, y0 - 0.55, 0], [cx + w / 2 + 0.25, y0 + 4 * pitch + 0.55, 0])
                           ).set_stroke(S.GREY_DARK, 4)
            spec = [("a process", "a program running on a computer", S.GREY),
                    ("a container", "a process with its own box of files", CONT_C),
                    ("a virtual machine", "a whole pretend computer", S.WHITE),
                    ("Docker Desktop's VM", "the hidden one on a Mac", S.GREY)]
            rungs = []
            for i, (name, sub, col) in enumerate(spec):
                r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=col, stroke_width=2.5
                                     ).set_fill(col, 0.08).move_to([cx, y0 + i * pitch, 0])
                t = VGroup(serif(name, 24, S.WHITE), serif(sub, 20, S.GREY)).arrange(DOWN, buff=0.04)
                if t.width > w - 0.3:
                    t.scale_to_fit_width(w - 0.3)
                t.move_to(r)
                rungs.append(VGroup(r, t))
            # the top rung: a dashed ORANGE microVM around a single BLUE container
            frect = RoundedRectangle(width=w, height=h + 0.25, corner_radius=0.12).move_to([cx, y0 + 4 * pitch + 0.1, 0])
            fout = DashedVMobject(frect, num_dashes=60).set_stroke(AWS_C, 3)
            box = blue_chip("1 container", 20).move_to(frect).align_to(frect, LEFT).shift(RIGHT * 0.3)
            ftxt = VGroup(sans("FARGATE TASK", 20, AWS_C), serif("in its own tiny VM", 22, S.WHITE)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(box, RIGHT, buff=0.3)
            rung5 = VGroup(fout, box, ftxt)
            tok = Dot(radius=0.11, color=PORT_C).move_to([cx - w / 2 - 0.25, y0 - 0.55, 0])
            self.play(Create(rails), FadeIn(tok), run_time=0.6)
            anchors = ["a process", "a container", "a virtual machine", "Docker Desktop's hidden one"]
            for i, a in enumerate(anchors):
                vo.wait_until(a)
                self.play(FadeIn(rungs[i], shift=UP * 0.15), tok.animate.move_to([cx - w / 2 - 0.25, y0 + i * pitch, 0]),
                          run_time=0.6)
            vo.wait_until("Fargate adds the last rung")
            self.play(Create(fout), tok.animate.move_to([cx - w / 2 - 0.25, y0 + 4 * pitch + 0.1, 0]), run_time=0.8)
            self.play(FadeIn(box), FadeIn(ftxt), run_time=0.6)
            vo.wait_until("one container in its own tiny virtual machine")
            note = VGroup(inferred(size=20),
                          serif("AWS has said Fargate tasks\nrun in Firecracker microVMs;\nnot checked for ours", 20,
                                GUESS_C)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            note.move_to([3.9, y0 + 4 * pitch - 0.3, 0])
            arrow = Arrow(note.get_left() + LEFT * 0.05, frect.get_right(), buff=0.1, color=GUESS_C, stroke_width=3,
                          max_tip_length_to_length_ratio=0.2)
            self.play(Indicate(rung5, color=AWS_C, scale_factor=1.04), FadeIn(note), GrowArrow(arrow), run_time=0.9)
        ladder = VGroup(rails, *rungs, rung5, tok, note, arrow)

        # 2 ---------------------------------------------------------------- how many microservices?
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(ladder), run_time=0.6)
            tw = 6.2
            t_aws = tray("on AWS:", tw, 1.9, AWS_C).move_to([-3.2, 1.6, 0])
            n_aws = mono("1", 30, AWS_C).next_to(t_aws.label, RIGHT, buff=0.15)
            rb = retrieve_box().move_to(t_aws.frame).shift(DOWN * 0.22)
            t_lap = tray("on the laptop by default: 2", tw, 1.25).move_to([-3.2, -0.3, 0])
            lap = VGroup(blue_chip("retrieve"), blue_chip("web + voice agent")).arrange(RIGHT, buff=0.3)
            lap.move_to(t_lap.frame).shift(DOWN * 0.2)
            t_cmp = tray("in Compose: 9 services from 8 images", tw, 1.25).move_to([-3.2, -1.85, 0])
            sq = VGroup(*[RoundedRectangle(width=0.42, height=0.42, corner_radius=0.05, stroke_color=CONT_C,
                                           stroke_width=2).set_fill(CONT_C, 0.2) for _ in range(9)]
                        ).arrange(RIGHT, buff=0.14).move_to(t_cmp.frame).shift(DOWN * 0.2)
            vo.wait_until("how many microservices")
            self.play(FadeIn(t_aws), run_time=0.6)
            vo.wait_until("One.")
            self.play(FadeIn(n_aws, scale=1.6), run_time=0.5)
            vo.wait_until("Retrieve, with the reranker")
            self.play(FadeIn(rb, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("as a library")
            self.play(Indicate(rb[1][1], color=LIB_C, scale_factor=1.1), run_time=0.6)

            vo.wait_until("Everything else on AWS")
            head = sans("SERVICES WE CALL, NOT RUN", 20, AWS_C).move_to([3.75, 2.75, 0])
            calls = VGroup(*[chip(n, AWS_C, size=20, mono_font=False, fill=0.1) for n in CALLED_NOT_RUN])
            col_a = VGroup(*calls[:4]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            col_b = VGroup(*calls[4:]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            cols = VGroup(col_a, col_b).arrange(RIGHT, buff=0.3, aligned_edge=UP).next_to(head, DOWN, buff=0.25)
            if cols.get_right()[0] > 6.5:
                cols.shift(LEFT * (cols.get_right()[0] - 6.5))
            self.play(FadeIn(head), LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in calls], lag_ratio=0.1),
                      run_time=1.0)
            # tokens: a call goes out to each and an answer comes back
            start = rb.get_right()
            outs = [Dot(start, radius=0.07, color=PORT_C) for _ in calls]
            self.play(LaggedStart(*[d.animate.move_to(c.get_left()) for d, c in zip(outs, calls)], lag_ratio=0.08),
                      run_time=1.0)
            self.play(LaggedStart(*[d.animate.move_to(start) for d in outs], lag_ratio=0.08), run_time=0.9)
            self.remove(*outs)

            vo.wait_until("The voice agent and the web page")
            self.play(FadeIn(t_lap), FadeIn(lap), FadeIn(t_cmp), LaggedStart(*[FadeIn(s) for s in sq], lag_ratio=0.1),
                      run_time=1.0)
            never = serif("never ran on AWS", 22, ERR_C).next_to(t_lap.frame, RIGHT, buff=0.3)
            self.play(Indicate(lap[1], color=ERR_C), FadeIn(never), run_time=0.7)

            vo.wait_until("And since November 26th")
            self.play(rb.animate.set_opacity(0.0), Transform(n_aws, mono("0", 30, ERR_C).move_to(n_aws)),
                      run_time=0.8)
            m4 = stamp("M4: deleted 11-26\nadds no AWS", ERR_C, size=20, angle=0.06)
            m4.move_to([t_aws.frame.get_left()[0] + 0.25 + m4.width / 2, rb.get_center()[1], 0])
            self.play(FadeIn(m4, scale=1.5), run_time=0.5)
        trays = VGroup(t_aws, n_aws, rb, m4, t_lap, lap, t_cmp, sq, head, calls, never)
        # M5: a dashed outline "recreate", where retrieve stood
        ghost = DashedVMobject(RoundedRectangle(width=2.35, height=1.05, corner_radius=0.1), num_dashes=36
                               ).set_stroke(OK_C, 2.5)
        ghost.move_to([t_aws.frame.get_right()[0] - 0.25 - ghost.width / 2, rb.get_center()[1], 0])
        m5 = VGroup(sans("M5", 20, OK_C), serif("recreate from\nthe runbook", 20, OK_C)
                    ).arrange(DOWN, buff=0.06).move_to(ghost)
        self.play(Create(ghost), FadeIn(m5), run_time=0.8)
        self.wait(0.6)

        # 3 ---------------------------------------------------------------- if the TF asks
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(trays, ghost, m5)), run_time=0.6)
            hdr = VGroup(sans("IF THE TF ASKS", 24, QUESTION_C), chip("M4 due 12-01", S.GREY, size=20,
                                                                         mono_font=False, fill=0.06)
                         ).arrange(RIGHT, buff=0.3).move_to([0, 2.75, 0])
            c7 = qa_card("#7", "Where is your cloud deployment?",
                         ["M3: one container (retrieve + reranker) on ECS Express / Fargate,",
                          "4 vCPU / 8 GB, ≈ $6/day. Deleted 11-26: M4 runs everything locally",
                          "with ‘just demo’; M5 recreates it from the runbook."])
            c8 = qa_card("#8", "Why no Kubernetes?",
                         ["One stateless service, no EKS permissions. ECS gave us a desired count,",
                          "canary deploys and a load balancer, with no control plane to run."])
            VGroup(c7, c8).arrange(DOWN, buff=0.25).next_to(hdr, DOWN, buff=0.25)
            # errata ticker along the bottom
            elab = VGroup(sans("ERRATA", 20, ERR_C), sans("fix the stale bits first", 20, S.GREY)
                          ).arrange(DOWN, buff=0.05, aligned_edge=LEFT).move_to([-5.05, -3.1, 0])
            echips = [chip(e, ERR_C, size=20, mono_font=False, fill=0.08) for e in ERRATA]
            for e in echips:
                if e.width > 8.6:
                    e.scale_to_fit_width(8.6)
                e.move_to([1.6, -3.1, 0])
            counter = [0]

            def tick():
                i = counter[0]
                anims = []
                if i > 0:
                    anims.append(FadeOut(echips[i - 1], shift=LEFT * 0.6))
                if i < len(echips):
                    anims.append(FadeIn(echips[i], shift=LEFT * 0.6))
                counter[0] += 1
                return anims

            for c in (c7, c8):
                c.ans.set_opacity(0)
            self.play(FadeIn(hdr), FadeIn(c7.bg), FadeIn(c7.q), FadeIn(elab), *tick(), run_time=0.7)
            vo.wait_until("in Milestone 3, one container")
            self.play(c7.ans[0].animate.set_opacity(1), *tick(), run_time=0.6)
            vo.wait_until("at four vee CPUs")
            self.play(c7.ans[1].animate.set_opacity(1), *tick(), run_time=0.6)
            vo.wait_until("and Milestone 5 recreates it")
            self.play(c7.ans[2].animate.set_opacity(1), *tick(), run_time=0.6)
            vo.wait_until("And if they ask why not Kubernetes")
            self.play(FadeIn(c8.bg), FadeIn(c8.q), *tick(), run_time=0.6)
            vo.wait_until("one stateless service")
            self.play(c8.ans[0].animate.set_opacity(1), *tick(), run_time=0.6)
            vo.wait_until("canary deploys and a load balancer")
            self.play(c8.ans[1].animate.set_opacity(1), *tick(), run_time=0.6)
            vo.wait_until("with no control plane to run")
            self.play(Indicate(c8.ans[1], color=OK_C, scale_factor=1.02), run_time=0.7)
        shown = [e for e in echips if e in self.mobjects]
        tf = VGroup(hdr, c7, c8, elab, *shown)

        # 4 ---------------------------------------------------------------- test yourself
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(tf), run_time=0.6)
            th = sans("TEST YOURSELF", 24, QUESTION_C)
            rows = VGroup(*[VGroup(mono(f"{i + 1}.", 22, QUESTION_C), serif(q, 22, S.WHITE)).arrange(RIGHT, buff=0.15)
                            for i, q in enumerate(TEST)]).arrange(DOWN, buff=0.13, aligned_edge=LEFT)
            body = VGroup(th, rows).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            if body.width > 7.9:
                body.scale_to_fit_width(7.9)
            bg = RoundedRectangle(width=body.width + 0.5, height=body.height + 0.4, corner_radius=0.12,
                                  stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.95)
            card = VGroup(bg, body)
            body.move_to(bg)
            card.move_to([0, -0.25, 0]).to_edge(LEFT, buff=0.55)
            see = VGroup(*[VGroup(chip(ep, S.GREY, size=20, fill=0.08), serif(txt, 20, S.GREY)
                                  ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
                           for ep, txt in (("see E9", "one request, three hats,\nthe locker"),
                                           ("see E10", "the diary, the alarm, the bill"),
                                           ("see E11", "CI builds, never pushes"))]).arrange(DOWN, buff=0.4,
                                                                                         aligned_edge=LEFT)
            see.next_to(card, RIGHT, buff=0.3)
            if see.get_right()[0] > 6.5:
                see.shift(LEFT * (see.get_right()[0] - 6.5))
            ans = serif("answers and hands-on exercises: exercises.md, in this episode's folder", 20, S.GREY)
            ans.next_to(card, DOWN, buff=0.15).align_to(card, LEFT)
            self.play(FadeIn(bg), FadeIn(th), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.15), run_time=1.8)
            self.play(FadeIn(ans), run_time=0.4)
            vo.wait_until("You now know the shelf")
            self.play(LaggedStart(*[FadeIn(s) for s in see], lag_ratio=0.3), run_time=1.0)
            vo.wait_until("Next time")
            self.play(Indicate(see[0][0], color=PORT_C), run_time=0.8)
        self.wait(3.0)       # the pause to test yourself
        self.play(FadeOut(VGroup(top, card, see, ans)), run_time=1.0)
