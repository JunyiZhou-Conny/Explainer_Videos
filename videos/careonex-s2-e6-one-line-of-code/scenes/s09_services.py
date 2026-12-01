"""S09 · What are our microservices? (ServiceTable). Opens part 2 (stamped M4).

1. "Previously": four cards (walled process on a shared kernel; layers with code baked in; ENTRYPOINT + command:
   one image, two services; the publish rule 127.0.0.1:8080:8080 and the cafe fence).
2. what_is cards: bridge (src/web/server.py), uvicorn, intake.
3. The TF's question; the textbook answer: web -> retrieve over HTTP (two microservices).
4. ServiceTable by kind: six one-shot jobs that only touch the bucket (ingest borrows data's image), two long-running
   services with their LIBRARY boxes (reranker off locally; voice agent inside web), one test (voice-smoke). The
   ghost `voice` card: never a container for the live call; renamed voice-smoke 11-26 (07349cc).
5. Counters 9 · 8 · 2 · 1 (MEASURED, checks/compose_facts.sh); retrieve's dashed ORANGE halo (M3 deploy, deleted).
6. service / job / library; why one container per step and its price; what runs on the laptop with uv
   (justfile:131-132, 173-178).
7. Quick check q7: two containers during a voice call.
READ IN CODE: docker-compose.yml:1-6, :112-113; src/web/server.py:23-28, :205-206; 07349cc message.
"""

from manim import *

from explainer import style as S
from explainer.components import person_icon
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, COUNTERS, ERR_C, JOBS, LAYER_C, LIB_C, NARRATION, OK_C, PORT_C, QUESTION_C,
                    answer_card, born_on, chip, counter_row, dashed_outline, evidence_tag, kernel_slab, library_box,
                    mark_bad, mark_ok, mono, quick_check, sans, serif, stamp, svc, what_is)

SAY = NARRATION["S09"]


# ------------------------------------------------------------------ local helpers
def prev_card(center, caption: str, width: float = 6.1, height: float = 2.9) -> VGroup:
    bg = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=S.GREY_DARK,
                          stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to(center)
    cap = VGroup(*[serif(t, 22, S.WHITE) for t in caption.split("\n")]).arrange(DOWN, buff=0.05)
    if cap.width > width - 0.4:
        cap.scale_to_fit_width(width - 0.4)
    cap.move_to(bg.get_bottom() + UP * (0.2 + cap.height / 2))
    g = VGroup(bg, cap)
    g.bg, g.cap = bg, cap
    g.glyph_center = bg.get_center() + UP * 0.5
    return g


def fence(n: int = 7, h: float = 0.8, gap: float = 0.16) -> VGroup:
    posts = VGroup(*[Line(DOWN * h / 2, UP * h / 2, color=S.GREY, stroke_width=3).shift(RIGHT * i * gap)
                     for i in range(n)])
    rails = VGroup(*[Line(posts.get_left() + UP * dy, posts.get_right() + UP * dy, color=S.GREY, stroke_width=2)
                     for dy in (-0.18, 0.18)])
    return VGroup(posts, rails)


def kind_col(head: str, color: str, lines: list[str], width: float = 3.9) -> VGroup:
    h = sans(head.upper(), 22, color, weight="BOLD")
    body = VGroup(*[serif(t, 20, S.WHITE) for t in lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    inner = VGroup(h, body).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    bg = RoundedRectangle(width=width, height=inner.height + 0.36, corner_radius=0.12, stroke_color=color,
                          stroke_width=2).set_fill(color, 0.06)
    inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.2)
    return VGroup(bg, inner)


class ServiceTable(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- part 2 title and "previously"
        with self.voiceover(SAY[0]) as vo:
            ttl = serif("Part 2 · From boxes to one command", 40, S.WHITE).move_to([0, 0.4, 0])
            m4 = stamp("M4", color=QUESTION_C, size=30).next_to(ttl, DOWN, buff=0.4)
            self.play(FadeIn(ttl, shift=UP * 0.2), run_time=0.8)
            self.play(FadeIn(m4, scale=1.4), run_time=0.5)
            vo.wait_until("A container is an ordinary process")
            small = serif("Previously", 26, S.GREY).move_to([-5.4, 3.2, 0])
            m4s = stamp("M4", color=QUESTION_C, size=20).move_to([5.9, 3.2, 0])
            self.play(ReplacementTransform(ttl, small), ReplacementTransform(m4, m4s), run_time=0.6)

            cards = [prev_card([-3.15, 1.25, 0], "a container = a walled process\non a shared kernel"),
                     prev_card([3.15, 1.25, 0], "code is baked in:\nedit → rebuild → new container"),
                     prev_card([-3.15, -1.9, 0], "one image, two services"),
                     prev_card([3.15, -1.9, 0], "only this laptop may knock")]
            # card 1: walls on one kernel
            k = kernel_slab(width=4.2, height=0.32, size=20).move_to(cards[0].glyph_center + DOWN * 0.55)
            rooms = VGroup(*[RoundedRectangle(width=1.1, height=0.8, corner_radius=0.06, stroke_color=CONT_C,
                                              stroke_width=2.5).set_fill(CONT_C, 0.1) for _ in range(3)]
                           ).arrange(RIGHT, buff=0.25).next_to(k, UP, buff=0.06)
            procs = VGroup(*[Dot(r.get_center(), radius=0.09, color=CONT_C) for r in rooms])
            g1 = VGroup(k, rooms, procs)
            self.play(FadeIn(cards[0].bg), FadeIn(k), run_time=0.5)
            self.play(LaggedStart(*[GrowFromEdge(r, DOWN) for r in rooms], lag_ratio=0.2), FadeIn(procs),
                      FadeIn(cards[0].cap), run_time=1.0)
            self.play(*[d.animate.shift(RIGHT * 0.25) for d in procs], rate_func=there_and_back, run_time=0.8)

            vo.wait_until("An image is a stack of layers")
            slabs = VGroup(*[RoundedRectangle(width=2.2, height=0.28, corner_radius=0.04, stroke_color=LAYER_C,
                                              stroke_width=2).set_fill(LAYER_C, 0.4) for _ in range(3)]
                           ).arrange(DOWN, buff=0.06).move_to(cards[1].glyph_center + LEFT * 1.3)
            code = RoundedRectangle(width=2.2, height=0.28, corner_radius=0.04, stroke_color=QUESTION_C,
                                    stroke_width=2).set_fill(QUESTION_C, 0.35)
            code.next_to(slabs, UP, buff=0.06)
            code_t = mono("our code", 20, S.WHITE).move_to(code)
            box = svc("new", width=2.0).move_to(cards[1].glyph_center + RIGHT * 1.7)
            ar = Arrow(slabs.get_right() + RIGHT * 0.05, box.get_left(), buff=0.1, color=S.GREY, stroke_width=2.5)
            self.play(FadeIn(cards[1].bg), LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in slabs[::-1]],
                                                       lag_ratio=0.2), run_time=0.8)
            self.play(FadeIn(VGroup(code, code_t), shift=DOWN * 0.3), FadeIn(cards[1].cap), run_time=0.6)
            vo.wait_until("so an edit means a rebuild")
            self.play(GrowArrow(ar), FadeIn(box), run_time=0.7)

            vo.wait_until("An image names a program")
            ep = mono('ENTRYPOINT ["careonex-data"]', 20, S.WHITE)
            cm = VGroup(mono("command:", 20, S.GREY), chip('["status"]', PORT_C, size=20, fill=0.12)
                        ).arrange(RIGHT, buff=0.15)
            g3 = VGroup(ep, cm).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(cards[2].glyph_center)
            self.play(FadeIn(cards[2].bg), FadeIn(g3), run_time=0.6)
            vo.wait_until("and Compose can swap its argument")
            new_cm = chip('["ingest"]', PORT_C, size=20, fill=0.12).move_to(cm[1]).align_to(cm[1], LEFT)
            self.play(FadeOut(cm[1], shift=UP * 0.2), FadeIn(new_cm, shift=UP * 0.2), FadeIn(cards[2].cap),
                      run_time=0.7)

            vo.wait_until("And a publish rule decides")
            rule = chip("127.0.0.1:8080:8080", PORT_C, size=22, fill=0.15).move_to(cards[3].glyph_center
                                                                                 + UP * 0.45)
            fc = fence().move_to(cards[3].glyph_center + DOWN * 0.45)
            lap = mono("laptop", 20, S.WHITE).next_to(fc, RIGHT, buff=0.35)
            stranger = person_icon(S.GREY, height=0.5).next_to(fc, LEFT, buff=0.9)
            self.play(FadeIn(cards[3].bg), FadeIn(rule), FadeIn(fc), FadeIn(lap), FadeIn(stranger), run_time=0.7)
            vo.wait_until("ours says only this laptop")
            knock = Dot(stranger.get_right(), radius=0.08, color=ERR_C)
            self.play(knock.animate.move_to(fc.get_left() + LEFT * 0.05), run_time=0.5)
            self.play(knock.animate.move_to(stranger.get_right() + RIGHT * 0.1), FadeIn(cards[3].cap),
                      run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not m4s])), run_time=0.6)

        # 2 ---------------------------------------------------------------- three words
        with self.voiceover(SAY[1]) as vo:
            head = serif("Three words we will need", 28, S.WHITE).move_to([0, 3.15, 0])
            self.play(FadeIn(head), run_time=0.5)
            w1 = what_is("bridge", ["the program in web (src/web/server.py): serves the page and",
                                    "relays your microphone over a WebSocket to the voice agent"],
                         width=11.5, size=24).move_to([0, 1.85, 0])
            w2 = what_is("uvicorn", ["the web server that runs our Python (FastAPI) apps"],
                         width=11.5, size=24).move_to([0, 0.15, 0])
            w3 = what_is("intake", ["the callback form the voice agent saves (JSON)",
                                    "when a caller wants a person to call back"],
                         width=11.5, size=24).move_to([0, -1.75, 0])
            for w in (w1, w2, w3):
                w.align_to(w1, LEFT)
                w.head.submobjects[0] = sans("WHAT IS", 20, QUESTION_C).move_to(w.head[0])
            vo.wait_until("The bridge is")
            self.play(FadeIn(w1, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("Uvicorn is")
            self.play(FadeIn(w2, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("And an intake is")
            self.play(FadeIn(w3, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(head, w1, w2, w3)), run_time=0.5)

        # 3 ---------------------------------------------------------------- the TF's question; the textbook answer
        with self.voiceover(SAY[2]) as vo:
            tf = VGroup(person_icon(QUESTION_C, height=0.7), mono("TF", 20, QUESTION_C)).arrange(DOWN, buff=0.08)
            qc = quick_check("What are your microservices?", width=8.6, size=30)
            qc[1].submobjects[0] = sans("A TEACHING FELLOW ASKS", 20, QUESTION_C).move_to(qc[1][0]).align_to(qc[1][0], LEFT)
            qg = VGroup(tf, qc).arrange(RIGHT, buff=0.3).move_to([0, 2.5, 0])
            self.play(FadeIn(qg, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("Microservices are separate programs")
            web = svc("web", width=2.6).move_to([-2.6, -0.2, 0])
            ret = svc("retrieve", width=2.6).move_to([2.6, -0.2, 0])
            http = Arrow(web.get_right(), ret.get_left(), buff=0.1, color=PORT_C, stroke_width=4)
            hl = mono("HTTP", 20, PORT_C).next_to(http, UP, buff=0.08)
            cap = serif("independently deployable services that talk over the network", 24, S.GREY
                        ).move_to([0, -1.75, 0])
            self.play(FadeIn(web), FadeIn(ret), FadeIn(cap), run_time=0.8)
            vo.wait_until("that talk to each other over the network")
            self.play(GrowArrow(http), FadeIn(hl), run_time=0.6)
            vo.wait_until("In that sense we have two")
            two = VGroup(sans("2", 44, QUESTION_C, weight="BOLD"), serif("in the textbook sense", 24, QUESTION_C)
                         ).arrange(RIGHT, buff=0.2).move_to([0, -2.75, 0])
            self.play(FadeIn(two, scale=1.2), run_time=0.6)
            vo.wait_until("Web calls retrieve")
            pk = Dot(web.get_right(), radius=0.1, color=PORT_C)
            self.play(MoveAlongPath(pk, Line(web.get_right(), ret.get_left())), run_time=0.8)
            self.play(FadeOut(pk), Flash(ret.frame, color=PORT_C), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(qg, cap, two, hl)), run_time=0.5)

        # 4 ---------------------------------------------------------------- the ServiceTable
        with self.voiceover(SAY[3]) as vo:
            # row 2 target boxes (web and retrieve grow into their cards)
            R2Y = -0.8
            ret2 = svc("retrieve", width=4.4, height=1.7).move_to([-4.25, R2Y, 0])
            web2 = svc("web", width=4.4, height=1.7).move_to([0.3, R2Y, 0])
            for b in (ret2, web2):
                VGroup(b.tag, b.name).shift(UP * 0.35)
            http2 = Arrow(web2.get_left(), ret2.get_right(), buff=0.06, color=PORT_C, stroke_width=4)
            self.play(ReplacementTransform(ret, ret2), ReplacementTransform(web, web2),
                      ReplacementTransform(http, http2), FadeOut(m4s), run_time=0.9)
            lab2 = serif("long-running services (wait for requests)", 22, S.GREY).move_to([0, 0.37, 0])
            lab2.align_to(ret2, LEFT)
            self.play(FadeIn(lab2), run_time=0.4)

            vo.wait_until("a pipeline of six one-shot jobs")
            jobs = VGroup(*[svc(n, width=1.95, name_size=22) for n in JOBS]).arrange(RIGHT, buff=0.1)
            jobs.move_to([0, 2.35, 0])
            J = {n: b for n, b in zip(JOBS, jobs)}
            lab1 = serif("one-shot jobs (exit when done)", 22, S.GREY).next_to(jobs, UP, buff=0.12)
            lab1.align_to(jobs, LEFT)
            self.play(FadeIn(lab1), LaggedStart(*[FadeIn(b, shift=DOWN * 0.15) for b in jobs], lag_ratio=0.1),
                      run_time=1.2)
            vo.wait_until("that never talk to each other")
            bucket = RoundedRectangle(width=jobs.width, height=0.36, corner_radius=0.08, stroke_color=LAYER_C,
                                      stroke_width=2).set_fill(LAYER_C, 0.2).next_to(jobs, DOWN, buff=0.45)
            blab = mono("S3 bucket", 20, S.WHITE).move_to(bucket)
            self.play(FadeIn(bucket), FadeIn(blab), run_time=0.5)
            ticks = VGroup(*[Line(b.get_bottom(), [b.get_center()[0], bucket.get_top()[1], 0], color=LAYER_C,
                                  stroke_width=2) for b in jobs])
            dots = VGroup(*[Dot(b.get_bottom(), radius=0.07, color=LAYER_C) for b in jobs])
            self.play(Create(ticks), run_time=0.4)
            self.play(LaggedStart(*[d.animate.move_to([d.get_center()[0], bucket.get_top()[1], 0]) for d in dots],
                                  lag_ratio=0.12), run_time=1.0)
            self.remove(dots)
            ing = J["ingest"]
            ghost = DashedVMobject(ing.frame.copy(), num_dashes=40).set_stroke(LAYER_C, 2)
            note = serif("ingest = data's image, another command", 20, LAYER_C).next_to(bucket, DOWN, buff=0.1)
            note.align_to(bucket, LEFT)
            self.play(Create(ghost), FadeIn(note), run_time=0.6)

            vo.wait_until("and one test")
            vs = svc("voice-smoke", width=3.2, height=1.7).move_to([4.85, R2Y, 0])
            VGroup(vs.tag, vs.name).shift(UP * 0.35)
            vs_sub = serif("runs, reports, exits", 20, S.GREY).move_to(vs.frame.get_center() + DOWN * 0.4)
            lab3 = serif("test", 22, S.GREY).move_to([0, 0.37, 0]).align_to(vs, LEFT)
            self.play(FadeIn(vs), FadeIn(vs_sub), FadeIn(lab3), run_time=0.7)

            vo.wait_until("Retrieve is the search service")
            rr = library_box("reranker", "off locally", width=2.3, sub_size=20).move_to(
                ret2.frame.get_center() + RIGHT * 0.95 + DOWN * 0.1)
            self.play(Indicate(ret2.frame, color=CONT_C, scale_factor=1.02), run_time=0.6)
            vo.wait_until("the reranker is a library inside it")
            self.play(FadeIn(rr, scale=0.8), run_time=0.6)
            vo.wait_until("switched off locally")
            rmode = mono("rerank_mode: none", 20, S.GREY).next_to(ret2, DOWN, buff=0.1).align_to(ret2, LEFT)
            self.play(FadeIn(rmode), run_time=0.4)
            vo.wait_until("Web serves the page")
            va = library_box("voice agent", "src/voice", width=2.3, sub_size=20).move_to(
                web2.frame.get_center() + RIGHT * 0.95 + DOWN * 0.1)
            src_v = mono("voice/", 20, LIB_C).move_to([-2.2, -2.3, 0])
            self.play(FadeIn(src_v), run_time=0.3)
            self.play(src_v.animate.move_to(va.get_center()), run_time=0.7)
            self.play(FadeOut(src_v), FadeIn(va, scale=0.8), run_time=0.5)

            vo.wait_until("There is no voice container")
            gb = RoundedRectangle(width=3.8, height=0.9, corner_radius=0.12, stroke_color=ERR_C, stroke_width=2)
            gbd = DashedVMobject(gb, num_dashes=40)
            gt = VGroup(mono("voice", 22, ERR_C), serif("(a container for the live call)", 20, ERR_C)
                        ).arrange(DOWN, buff=0.04)
            gcard = VGroup(gbd, gt.move_to(gb)).move_to([0.3, -2.5, 0])
            gx = VGroup(Line(gb.get_corner(UL), gb.get_corner(DR), color=ERR_C, stroke_width=3),
                        Line(gb.get_corner(DL), gb.get_corner(UR), color=ERR_C, stroke_width=3)).move_to(gcard)
            gnote = serif("never existed · renamed voice-smoke 11-26 (07349cc)", 20, ERR_C).move_to([0.3, -3.3, 0])
            self.play(FadeIn(gcard), run_time=0.5)
            self.play(Create(gx), FadeIn(gnote), run_time=0.6)
            vo.wait_until("The test is called voice smoke")
            born = born_on("11-26", "Conny", "renamed").next_to(vs, DOWN, buff=0.15)
            self.play(Indicate(vs.name, color=QUESTION_C), FadeIn(born), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.8))
            self.play(FadeOut(VGroup(gcard, gx, gnote, born, rmode)), run_time=0.8)

        # 5 ---------------------------------------------------------------- counters and the AWS halo
        with self.voiceover(SAY[4]) as vo:
            row = counter_row(COUNTERS, size=26).move_to([0, -2.5, 0])
            all_cards = VGroup(*jobs, ret2, web2, vs)
            vo.wait_until("Nine services")
            self.play(FadeIn(row[0]), LaggedStart(*[Indicate(b.frame, color=CONT_C, scale_factor=1.03)
                                                    for b in all_cards], lag_ratio=0.06), run_time=1.0)
            vo.wait_until("eight images")
            self.play(FadeIn(row[1]), Indicate(ghost, color=LAYER_C), run_time=0.8)
            vo.wait_until("two by default")
            self.play(FadeIn(row[2]), ret2.frame.animate.set_stroke(QUESTION_C, 4),
                      web2.frame.animate.set_stroke(QUESTION_C, 4), run_time=0.7)
            vo.wait_until("one service ever on AWS")
            halo = dashed_outline(ret2, AWS_C, buff=0.12, num_dashes=60, stroke_width=3)
            hl = VGroup(serif("on AWS: M3, 11-11 → 11-26, deleted · as a heavier deploy image · see E7, E8", 20,
                              AWS_C)).move_to([-0.6, -3.25, 0])
            self.play(FadeIn(row[3]), Create(halo), run_time=0.8)
            vo.wait_until("as a heavier deploy image")
            mt = evidence_tag("measured", size=20)
            mt.move_to([6.5 - mt.width / 2, -3.25, 0])
            room = mt.get_left()[0] - 0.25 + 6.45
            if hl.width > room:
                hl.scale_to_fit_width(room)
            hl.move_to([-6.45 + hl.width / 2, -3.25, 0])
            self.play(FadeIn(hl), FadeIn(mt), run_time=0.6)
            vo.wait_until("Our training script also ran there")
            self.play(Indicate(hl, color=AWS_C, scale_factor=1.02), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.6)

        # 6 ---------------------------------------------------------------- why one container per step
        with self.voiceover(SAY[5]) as vo:
            cols = VGroup(kind_col("service", CONT_C, ["waits for requests;", "a port and a health check"]),
                          kind_col("job", LAYER_C, ["does one thing,", "exits 0"]),
                          kind_col("library", LIB_C, ["code inside someone", "else's box, no port"])
                          ).arrange(RIGHT, buff=0.3, aligned_edge=UP).move_to([0, 2.35, 0])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in cols], lag_ratio=0.25), run_time=1.2)
            head = serif("why one container per step", 26, QUESTION_C).move_to([0, 1.0, 0])
            vo.wait_until("Because each step needs different libraries")
            # four reasons, each with a small glyph
            libs = VGroup(*[RoundedRectangle(width=0.7, height=0.18, corner_radius=0.04, stroke_width=0
                                             ).set_fill(c, 0.8) for c in (LAYER_C, CONT_C, QUESTION_C)]
                          ).arrange(DOWN, buff=0.06)
            rerun = VGroup(mark_bad(0.3), Arrow(LEFT * 0.3, RIGHT * 0.3, buff=0, color=S.GREY, stroke_width=3),
                           mark_ok(0.36)).arrange(RIGHT, buff=0.1)
            fold = VGroup(RoundedRectangle(width=0.8, height=0.5, corner_radius=0.05, stroke_color=S.GREY,
                                           stroke_width=2),
                          RoundedRectangle(width=0.3, height=0.12, corner_radius=0.03, stroke_color=S.GREY,
                                           stroke_width=2))
            fold[1].next_to(fold[0], UP, buff=-0.02).align_to(fold[0], LEFT)
            small_box = RoundedRectangle(width=0.5, height=0.4, corner_radius=0.05, stroke_color=CONT_C,
                                         stroke_width=2.5).set_fill(CONT_C, 0.15)
            texts = [["different", "libraries"], ["fail and rerun", "one step (just validate)"],
                     ["one folder per step,", "its own tests"], ["small", "boxes"]]
            reasons = VGroup()
            for gl, tx in zip((libs, rerun, fold, small_box), texts):
                t = VGroup(*[serif(s, 20, S.WHITE) for s in tx]).arrange(DOWN, buff=0.04)
                reasons.add(VGroup(gl, t).arrange(DOWN, buff=0.15))
            for r, x in zip(reasons, (-4.65, -1.55, 1.55, 4.65)):
                r.move_to([x, -0.15, 0])
                gl = r[0]
                r[0].move_to([x, 0.2, 0])
                r[1].next_to(gl, DOWN, buff=0.15).set_x(x)
            self.play(FadeIn(head), FadeIn(reasons[0], shift=UP * 0.1), run_time=0.7)
            vo.wait_until("and can fail and be rerun")
            self.play(FadeIn(reasons[1], shift=UP * 0.1), run_time=0.6)
            vo.wait_until("One job, one box")
            self.play(FadeIn(reasons[2], shift=UP * 0.1), FadeIn(reasons[3], shift=UP * 0.1), run_time=0.6)
            price = serif("its price: 8 images, 11 receipts", 24, S.WHITE).move_to([0, -1.55, 0])
            self.play(FadeIn(price), run_time=0.5)
            vo.wait_until("not the definition of a microservice")
            notdef = serif("a reason for the split, not the definition of a microservice", 22, QUESTION_C)
            notdef.next_to(price, DOWN, buff=0.15)
            self.play(FadeIn(notdef), run_time=0.6)
            vo.wait_until("And not everything runs in a box")
            strip_t = VGroup(serif("Not everything runs in a box: tests, evaluation (just reval) and the", 20,
                                   S.WHITE),
                             serif("SageMaker launcher (just rerank) run on the laptop with uv.", 20, S.WHITE)
                             ).arrange(DOWN, buff=0.05)
            strip_bg = RoundedRectangle(width=12.4, height=strip_t.height + 0.3, corner_radius=0.1,
                                        stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            strip = VGroup(strip_bg, strip_t.move_to(strip_bg)).move_to([0, -3.0, 0])
            self.play(FadeIn(strip, shift=UP * 0.15), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*[m for m in self.mobjects])), run_time=0.6)

        # 7 ---------------------------------------------------------------- quick check q7
        with self.voiceover(SAY[6]) as vo:
            qc = quick_check("During a voice call under just up,\nhow many containers are running?", width=8.5,
                             size=28).move_to([0, 2.3, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.7)
            r = svc("retrieve", width=3.2, height=1.7).move_to([-3.0, -0.6, 0])
            w = svc("web", width=4.2, height=1.7).move_to([2.4, -0.6, 0])
            for b in (r, w):
                VGroup(b.tag, b.name).shift(UP * 0.35)
            va = library_box("voice agent", None, width=2.3).move_to(w.frame.get_center() + RIGHT * 0.85
                                                                     + DOWN * 0.1)
            caller = person_icon(S.WHITE, height=0.6).move_to([6.1, -0.6, 0])
            self.play(FadeIn(r), FadeIn(w), FadeIn(va), FadeIn(caller), run_time=0.7)
            vo.wait_until("Two.")
            sound = VGroup(*[Arc(radius=0.18 + 0.14 * i, start_angle=PI * 0.75, angle=PI / 2, color=S.WHITE,
                                 stroke_width=3) for i in range(3)]).next_to(caller, LEFT, buff=0.05)
            ans = answer_card("Two. The voice agent is inside web.", width=8.5, size=28).move_to(qc)
            self.play(ReplacementTransform(qc, ans), FadeIn(sound), Flash(va, color=LIB_C), run_time=0.8)
            nums = VGroup(sans("1", 36, QUESTION_C, weight="BOLD").next_to(r, DOWN, buff=0.2),
                          sans("2", 36, QUESTION_C, weight="BOLD").next_to(w, DOWN, buff=0.2))
            self.play(LaggedStart(*[FadeIn(n, scale=1.4) for n in nums], lag_ratio=0.4), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
