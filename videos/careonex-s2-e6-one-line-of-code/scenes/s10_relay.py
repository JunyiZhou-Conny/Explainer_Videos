"""S10 · Six runners and a baton (PipelineRelay).

A GREEN bucket `ac215-program-kb-<TEAM_ACCOUNT_ID>` with trays raw/ text/ chunks/ config/ and an ORANGE "S3 Vectors +
Knowledge Base" box. Six BLUE runners on a track in justfile order (justfile:40-46 @ b75a300). Each runner lights its
recipe line, wakes, reads one tray, writes the next and is thrown away (--rm). validate writes only a GREY report to
./data/<date>/. kb-sync hands chunks/ to the ORANGE box (Titan, GOLD coin) and writes config/knowledge-base.json.
Then depends_on (docker-compose.yml:40-41, 51-52, 62-63, 74-75, 85-86), the near miss (justfile:37-39), PONDER P3 and
the ghost beat: `docker compose run kb-sync status` without --no-deps walks the chain back to data (MEASURED from the
rendered JSON), five ghost runners write to the bucket; with --no-deps only kb-sync status reads one file.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BUCKET, CONNY_C, CONT_C, DEPENDS_CHAIN, ERR_C, JOBS, LAYER_C, NARRATION, OK_C,
                    QUESTION_C, born_on, coin, course_tag, evidence_tag, mark_bad, mark_ok, mono, pause_and_ponder,
                    sans, see_chips, serif, text_panel)

SAY = NARRATION["S10"]

CMD = "docker compose --profile pipeline run --rm --no-deps "
RUN_X = [-5.6, -3.8, -2.0, -0.2, 1.6, 3.4]
RUN_Y = -0.15
TRAY_X = {"raw/": -5.0, "text/": -2.95, "chunks/": -0.9, "config/": 1.15}
TRAY_Y = -1.95


# ------------------------------------------------------------------ local helpers
def runner(name: str, width: float = 1.62, height: float = 0.62) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=CONT_C,
                         stroke_width=2.5).set_fill(CONT_C, 0.08)
    t = mono(name, 20, S.WHITE).move_to(r)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def ghost(name: str) -> VGroup:
    r = RoundedRectangle(width=1.62, height=0.62, corner_radius=0.12, stroke_color=S.GREY, stroke_width=2)
    d = DashedVMobject(r, num_dashes=24)
    t = mono(name, 20, S.GREY).move_to(r)
    g = VGroup(d, t)
    g.frame, g.label = d, t
    return g


def tray(label: str, width: float = 1.8, height: float = 0.66) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=LAYER_C,
                         stroke_width=2).set_fill(LAYER_C, 0.05)
    t = mono(label, 20, LAYER_C).move_to(r)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def doc_token(color: str = LAYER_C) -> VGroup:
    p = Rectangle(width=0.22, height=0.28, stroke_color=color, stroke_width=1.5).set_fill(color, 0.85)
    return VGroup(p).set_z_index(8)


def report_card() -> VGroup:
    t1 = mono("./data/", 20, S.GREY)
    t0 = mono("<date>/", 20, S.GREY)
    t2 = serif("report,", 20, S.GREY)
    t3 = serif("warn-only", 20, S.GREY)
    inner = VGroup(t1, t0, t2, t3).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    r = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.25, corner_radius=0.1, stroke_color=S.GREY,
                         stroke_width=2).set_fill(S.GREY_DARKER, 1)
    inner.move_to(r)
    g = VGroup(r, inner)
    g.frame = r
    return g


def margin_note(head: str, lines: list[str], width: float = 2.95) -> VGroup:
    h = VGroup(*[mono(w, 20, QUESTION_C) for w in head.split(" ")]).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
    body = VGroup(*[serif(s, 20, S.WHITE) for s in lines]).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
    inner = VGroup(h, body).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    if inner.width > width - 0.25:
        inner.scale_to_fit_width(width - 0.25)
    bg = RoundedRectangle(width=width, height=inner.height + 0.25, corner_radius=0.1, stroke_color=QUESTION_C,
                          stroke_width=1.5).set_fill(S.BG, 0.9)
    inner.move_to(bg)
    return VGroup(bg, inner)


class PipelineRelay(VoiceScene):
    def send(self, start, end, color=LAYER_C, run_time=0.55):
        tok = doc_token(color).move_to(start)
        self.play(FadeIn(tok, scale=0.5), run_time=0.15)
        self.play(tok.animate.move_to(end), run_time=run_time, rate_func=smooth)
        self.play(FadeOut(tok, scale=0.5), run_time=0.12)

    def construct(self):
        # ------------------------------------------------------------ the stage
        code_tag = evidence_tag("code").move_to([0, -3.35, 0]).to_edge(RIGHT, buff=0.55)
        course = course_tag("AC215 L3 01:19").next_to(code_tag, LEFT, buff=0.2)

        panel = text_panel([CMD + s for s in JOBS], size=20)
        src = mono("justfile:40-46 · just run", 20, S.GREY)
        src.next_to(panel, UP, buff=0.1).align_to(panel, LEFT)
        rec = VGroup(src, panel)
        rec.move_to([-6.55 + rec.width / 2, 3.55 - rec.height / 2, 0])
        rows = panel.rows

        trays = {k: tray(k).move_to([x, TRAY_Y, 0]) for k, x in TRAY_X.items()}
        tray_g = VGroup(*trays.values())
        bframe = RoundedRectangle(width=tray_g.width + 0.5, height=tray_g.height + 0.4, corner_radius=0.16,
                                  stroke_color=LAYER_C, stroke_width=2.5).move_to(tray_g)
        blab = mono(f"S3 bucket · {BUCKET}", 20, LAYER_C).next_to(bframe, DOWN, buff=0.08).align_to(bframe, LEFT)
        bucket = VGroup(bframe, blab)
        vec = RoundedRectangle(width=2.6, height=1.06, corner_radius=0.14, stroke_color=AWS_C,
                               stroke_width=2.5).set_fill(AWS_C, 0.1)
        vec_t = VGroup(sans("S3 Vectors +", 20, AWS_C), sans("Knowledge Base", 20, AWS_C)).arrange(DOWN, buff=0.05)
        vec.move_to([4.95, TRAY_Y, 0])
        vec_t.move_to(vec)
        vbox = VGroup(vec, vec_t)

        runners = [runner(n).move_to([x, RUN_Y, 0]) for n, x in zip(JOBS, RUN_X)]
        track = Line([-6.45, RUN_Y - 0.42, 0], [4.6, RUN_Y - 0.42, 0], color=S.GREY_DARK, stroke_width=3)
        report = report_card()
        report.move_to([6.55 - report.width / 2, 0.2, 0])

        m1 = margin_note("--profile pipeline", ["= flip the pipeline", "switch (two scenes", "from now)"])
        m2 = margin_note("--rm", ["= throw the box", "away when it exits"])
        VGroup(m1, m2).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
        VGroup(m1, m2).move_to([6.55 - m1.width / 2, 3.55 - VGroup(m1, m2).height / 2, 0])

        # 0 ------------------------------------------------------------ six jobs, one at a time
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(bucket), FadeIn(tray_g), FadeIn(vbox), FadeIn(course), run_time=0.8)
            self.play(Create(track), LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in runners], lag_ratio=0.12),
                      run_time=1.2)
            vo.wait_until("Just run starts them")
            see = see_chips("S1 E2: what each step does")
            see.move_to([-6.55 + see.width / 2, -3.35, 0])
            self.play(FadeIn(rec), FadeIn(code_tag), FadeIn(see), run_time=0.7)
            for i, r in enumerate(rows):
                self.play(r.animate.set_color(QUESTION_C), runners[i].frame.animate.set_stroke(QUESTION_C),
                          run_time=0.22)
                self.play(r.animate.set_color(S.WHITE), runners[i].frame.animate.set_stroke(CONT_C), run_time=0.15)
            vo.wait_until("stops at the first failure")
            bad = mark_bad(0.22).next_to(runners[2], UP, buff=0.08)
            self.play(FadeIn(bad), rows[2].animate.set_color(ERR_C),
                      *[rows[j].animate.set_opacity(0.3) for j in (3, 4, 5)],
                      *[runners[j].animate.set_stroke(opacity=0.3) for j in (3, 4, 5)],
                      *[runners[j].label.animate.set_opacity(0.3) for j in (3, 4, 5)], run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.9))
            self.play(FadeOut(bad), rows[2].animate.set_color(S.WHITE),
                      *[rows[j].animate.set_opacity(1) for j in (3, 4, 5)],
                      *[runners[j].animate.set_stroke(opacity=1) for j in (3, 4, 5)],
                      *[runners[j].label.animate.set_opacity(1) for j in (3, 4, 5)], FadeIn(m1), FadeIn(m2),
                      run_time=0.6)

        # 1 ------------------------------------------------------------ the relay
        slots = [ghost(n).move_to(r) for n, r in zip(JOBS, runners)]

        def wake(i):
            self.play(rows[i].animate.set_color(QUESTION_C), runners[i].frame.animate.set_fill(CONT_C, 0.45),
                      run_time=0.25)

        def leave(i, note="exit 0 · --rm"):
            lab = sans(note, 20, OK_C).next_to(runners[i], UP, buff=0.08)
            self.play(FadeIn(lab, shift=UP * 0.1), run_time=0.2)
            self.play(FadeOut(runners[i], scale=0.6), FadeIn(slots[i]), FadeOut(lab),
                      rows[i].animate.set_color(S.GREY), run_time=0.4)

        def up(name, i):
            return trays[name].frame.get_top(), runners[i].frame.get_bottom()

        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(m1), FadeOut(m2), run_time=0.3)
            # data: checks the bucket exists
            wake(0)
            self.send(runners[0].get_bottom(), bframe.get_corner(UL) + RIGHT * 0.6 + DOWN * 0.05)
            ok = mark_ok(0.26).next_to(bframe.get_corner(UL), UP, buff=0.05).shift(RIGHT * 0.25)
            self.play(Indicate(bframe, color=LAYER_C, scale_factor=1.02), FadeIn(ok), run_time=0.5)
            leave(0)
            self.play(FadeOut(ok), run_time=0.2)

            vo.wait_until("Ingest fetches")
            wake(1)
            web = VGroup(sans("25 sources", 20, S.WHITE))
            web.next_to(runners[1], UP, buff=0.12)
            self.play(FadeIn(web), run_time=0.25)
            self.send(web.get_bottom(), runners[1].get_top(), color=S.WHITE, run_time=0.35)
            self.send(runners[1].frame.get_bottom(), trays["raw/"].frame.get_top())
            self.play(trays["raw/"].frame.animate.set_fill(LAYER_C, 0.4), FadeOut(web), run_time=0.3)
            leave(1)

            vo.wait_until("extract turns them")
            wake(2)
            a, b = up("raw/", 2)
            self.send(a, b)
            self.send(runners[2].frame.get_bottom(), trays["text/"].frame.get_top())
            self.play(trays["text/"].frame.animate.set_fill(LAYER_C, 0.4), run_time=0.25)
            leave(2)

            vo.wait_until("chunk cuts the text")
            wake(3)
            a, b = up("text/", 3)
            self.send(a, b)
            self.send(runners[3].frame.get_bottom(), trays["chunks/"].frame.get_top())
            self.play(trays["chunks/"].frame.animate.set_fill(LAYER_C, 0.4), run_time=0.25)
            leave(3)

            vo.wait_until("validate writes a report")
            wake(4)
            a, b = up("chunks/", 4)
            self.send(a, b)
            self.play(FadeIn(report, shift=LEFT * 0.2), run_time=0.3)
            self.send(runners[4].frame.get_right(), report.frame.get_left(), color=S.GREY, run_time=0.4)
            leave(4, "exit 0 · warn-only")

            vo.wait_until("and K B sync hands")
            wake(5)
            a, b = up("chunks/", 5)
            self.send(a, b, run_time=0.7)
            self.send(runners[5].frame.get_bottom(), vec.get_top(), run_time=0.5)
            vo.wait_until("which embeds them")
            c = coin(0.18)
            c[1].become(sans("$", 20, S.BG).move_to(c[0]))
            c.next_to(vec, UP, buff=0.12).shift(RIGHT * 0.75)
            titan = sans("Titan embeds", 20, S.GOLD).next_to(c, LEFT, buff=0.12)
            self.play(FadeIn(c, scale=0.4), FadeIn(titan), vec.animate.set_fill(AWS_C, 0.3), run_time=0.6)

            vo.wait_until("Validate only warns")
            hl = SurroundingRectangle(report, color=QUESTION_C, buff=0.06)
            note = serif("no tray", 22, QUESTION_C).next_to(report, DOWN, buff=0.1)
            self.play(Create(hl), FadeIn(note), run_time=0.5)

            vo.wait_until("And K B sync writes one small file back")
            self.play(FadeOut(hl), FadeOut(note), run_time=0.3)
            self.send(runners[5].frame.get_bottom(), trays["config/"].frame.get_top(), run_time=0.6)
            kbj = mono("knowledge-base.json", 20, LAYER_C).next_to(bframe, UP, buff=0.12).align_to(
                trays["config/"], RIGHT).shift(RIGHT * 0.3)
            self.play(trays["config/"].frame.animate.set_fill(LAYER_C, 0.4), FadeIn(kbj), run_time=0.4)
            vo.wait_until("which retrieve reads later")
            rd = serif("← retrieve reads it later", 20, S.GREY).next_to(kbj, RIGHT, buff=0.1)
            if rd.get_right()[0] > 6.5:
                rd.next_to(kbj, UP, buff=0.06).align_to(kbj, LEFT)
            self.play(FadeOut(c), FadeOut(titan), FadeIn(rd), run_time=0.4)
            leave(5)

            vo.wait_until("The runners never touch each other")
            self.play(FadeOut(rd), run_time=0.3)
            xs = VGroup(*[mark_bad(0.18).move_to((slots[i].get_right() + slots[i + 1].get_left()) / 2)
                          for i in range(5)])
            self.play(LaggedStart(*[FadeIn(x, scale=0.5) for x in xs], lag_ratio=0.12), run_time=0.8)
            vo.wait_until("The bucket is the message bus")
            pairs = [(4, "raw/"), (1, "raw/"), (2, "text/"), (3, "chunks/"), (5, "config/")]
            arrows = VGroup(*[DoubleArrow(slots[i].get_bottom(), trays[t].frame.get_top(), buff=0.05,
                                          color=LAYER_C, stroke_width=2.5, tip_length=0.14)
                              for i, t in pairs[1:]])
            bus = VGroup(sans("the bucket is", 24, LAYER_C, weight="BOLD"),
                         sans("the message bus", 24, LAYER_C, weight="BOLD")).arrange(DOWN, buff=0.06)
            bus.move_to([6.5 - bus.width / 2, 0.85, 0])
            self.play(LaggedStart(*[GrowFromCenter(a) for a in arrows], lag_ratio=0.1), FadeOut(kbj),
                      FadeOut(report), FadeIn(bus), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ------------------------------------------------------------ depends_on, switched off
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(arrows, bus, xs)), *[rows[i].animate.set_color(S.WHITE)
                                                                  for i in range(6)], run_time=0.5)
            dep_arrows = VGroup(*[CurvedArrow(slots[i + 1].get_top() + UP * 0.05, slots[i].get_top() + UP * 0.05,
                                              angle=0.9, color=QUESTION_C, stroke_width=2.5, tip_length=0.14)
                                  for i in range(5)])
            dep_lab = mono("depends_on: { <previous>: { condition: service_completed_successfully } }", 20,
                           QUESTION_C)
            if dep_lab.width > 12.4:
                dep_lab.scale_to_fit_width(12.4)
            dep_src = mono("docker-compose.yml:40-41, 51-52, 62-63, 74-75, 85-86", 20, S.GREY)
            dep = VGroup(dep_lab, dep_src).arrange(DOWN, buff=0.1).move_to([0, 1.55, 0])
            self.play(FadeOut(rec), run_time=0.3)
            self.play(FadeIn(dep), LaggedStart(*[Create(a) for a in dep_arrows], lag_ratio=0.15), run_time=1.3)

            vo.wait_until("But just run switches that off")
            self.play(FadeOut(dep), run_time=0.3)
            self.play(FadeIn(rec), run_time=0.4)
            nd_marks = VGroup(*[SurroundingRectangle(VGroup(*r[len(CMD.replace(" ", "")) - len("--no-deps"):
                                                             len(CMD.replace(" ", ""))]),
                                                     color=QUESTION_C, buff=0.03, stroke_width=2)
                                for r in rows])
            self.play(LaggedStart(*[Create(m) for m in nd_marks], lag_ratio=0.1),
                      FadeOut(dep_arrows), run_time=1.0)

            vo.wait_until("Nadir set it up")
            self.play(FadeOut(VGroup(bucket, tray_g, vbox)), run_time=0.4)
            near = VGroup(sans("NEAR MISS · justfile:37-39", 20, ERR_C),
                          mono("# `docker compose up --abort-on-container-exit`", 20, S.WHITE),
                          mono("# raced: the bucket step exits by design, and if", 20, S.WHITE),
                          mono("# ingest had not started yet compose stopped everything.", 20, S.WHITE)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            if near.width > 9.4:
                near.scale_to_fit_width(9.4)
            nbg = RoundedRectangle(width=near.width + 0.4, height=near.height + 0.3, corner_radius=0.12,
                                   stroke_color=ERR_C, stroke_width=2.5).set_fill(S.BG, 0.95)
            near.move_to(nbg)
            ncard = VGroup(nbg, near).move_to([-1.2, -2.05, 0])
            born = born_on("10-19", "Nadir", "--no-deps in run").next_to(ncard, RIGHT, buff=0.2)
            if born.get_right()[0] > 6.5:
                born.next_to(ncard, UP, buff=0.12).align_to(ncard, RIGHT)
            self.play(FadeIn(ncard, shift=UP * 0.15), FadeIn(born), run_time=0.7)

            vo.wait_until("Our design document still says")
            doc = VGroup(sans("DESIGN DOC (stale line)", 20, S.GREY),
                         serif("\"depends_on keeps the order\"", 24, S.WHITE)).arrange(DOWN, buff=0.08)
            dbg = RoundedRectangle(width=doc.width + 0.4, height=doc.height + 0.3, corner_radius=0.12,
                                   stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 0.95)
            doc.move_to(dbg)
            dcard = VGroup(dbg, doc).move_to(ncard)
            st = Line(doc[1].get_left(), doc[1].get_right(), color=ERR_C, stroke_width=4)
            self.play(FadeOut(ncard), FadeIn(dcard), run_time=0.5)
            self.play(Create(st), run_time=0.4)

            vo.wait_until("in practice")
            order = Arrow(panel.get_corner(UR) + RIGHT * 0.2 + DOWN * 0.25,
                          panel.get_corner(DR) + RIGHT * 0.2 + UP * 0.25, buff=0,
                          color=OK_C, stroke_width=4, tip_length=0.16)
            olab = VGroup(serif("the order =", 22, OK_C), serif("line order", 22, OK_C)).arrange(DOWN, buff=0.05)
            olab.next_to(order, RIGHT, buff=0.12)
            self.play(GrowArrow(order), FadeIn(olab), run_time=0.6)
            for r in rows:
                self.play(r.animate.set_color(OK_C), run_time=0.15)
            vo.wait_until("There is a second reason")
            self.play(*[r.animate.set_color(S.WHITE) for r in rows], run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        card = pause_and_ponder(self, "Why might docker compose run kb-sync status,\njust a status check, "
                                      "re-run the whole pipeline?", seconds=8)
        self.play(FadeOut(card), run_time=0.5)

        # 3 ------------------------------------------------------------ the ghost beat
        with self.voiceover(SAY[3]) as vo:
            term = text_panel(["$ docker compose run kb-sync status"], size=22).move_to([0, 2.75, 0])
            gy = 0.55
            kb = runner("kb-sync").move_to([RUN_X[5], gy, 0])
            stat = mono("status", 20, CONT_C).next_to(kb, UP, buff=0.08)
            trays2 = {k: tray(k).move_to([x, TRAY_Y, 0]) for k, x in TRAY_X.items()}
            t2g = VGroup(*trays2.values())
            bf2 = RoundedRectangle(width=t2g.width + 0.5, height=t2g.height + 0.4, corner_radius=0.16,
                                   stroke_color=LAYER_C, stroke_width=2.5).move_to(t2g)
            bl2 = mono("S3 bucket", 20, LAYER_C).next_to(bf2, DOWN, buff=0.08).align_to(bf2, LEFT)
            mtag = evidence_tag("measured", "chain from the rendered JSON").move_to([0, -3.35, 0]).to_edge(
                RIGHT, buff=0.55)
            self.play(FadeIn(term), FadeIn(kb), FadeIn(stat), FadeIn(VGroup(bf2, bl2, t2g)), run_time=0.8)

            vo.wait_until("Ask K B sync for its status")
            chain = DEPENDS_CHAIN[1:]                      # validate, chunk, extract, ingest, data
            ghosts = {n: ghost(n).move_to([RUN_X[JOBS.index(n)], gy, 0]) for n in chain}
            prev = kb
            links = VGroup()
            vo.wait_until("the chain walks back")
            self.play(FadeIn(mtag), run_time=0.3)
            for n in chain:
                g = ghosts[n]
                ar = Arrow(prev.get_left(), g.get_right(), buff=0.04, color=QUESTION_C, stroke_width=3,
                           tip_length=0.14)
                self.play(GrowArrow(ar), FadeIn(g, shift=LEFT * 0.2), run_time=0.45)
                links.add(ar)
                prev = g
            vo.wait_until("and runs all five")
            write_to = {"data": bf2.get_corner(UL) + RIGHT * 0.6, "ingest": trays2["raw/"].frame.get_top(),
                        "extract": trays2["text/"].frame.get_top(), "chunk": trays2["chunks/"].frame.get_top(),
                        "validate": trays2["chunks/"].frame.get_top() + RIGHT * 0.5}
            for n in reversed(chain):
                g = ghosts[n]
                self.play(g.frame.animate.set_stroke(ERR_C), g.label.animate.set_color(ERR_C), run_time=0.15)
                tok = doc_token(ERR_C).move_to(g.get_bottom())
                self.add(tok)
                self.play(tok.animate.move_to(write_to[n]), run_time=0.35)
                self.remove(tok)
            writes = serif("5 jobs run, writing to the bucket", 24, ERR_C).move_to([-1.9, -0.55, 0])
            vo.wait_until("before your status check")
            wait_l = serif("status waits…", 22, S.GREY).next_to(kb, DOWN, buff=0.12)
            self.play(FadeIn(writes), FadeIn(wait_l), run_time=0.5)

            vo.wait_until("Dash dash no deps means")
            term2 = text_panel(["$ docker compose run --no-deps kb-sync status"], size=22,
                               t2c={"--no-deps": QUESTION_C}).move_to(term)
            self.play(FadeTransform(term, term2), run_time=0.6)
            self.play(FadeOut(VGroup(*ghosts.values(), links, writes, wait_l)), run_time=0.6)
            self.play(kb.frame.animate.set_fill(CONT_C, 0.45), run_time=0.3)
            tok = doc_token().move_to(trays2["config/"].frame.get_top())
            self.add(tok)
            self.play(tok.animate.move_to(kb.get_bottom()), run_time=0.6)
            self.remove(tok)
            one = VGroup(mark_ok(0.26), serif("reads one file, writes nothing", 22, OK_C)).arrange(RIGHT, buff=0.12)
            one.next_to(kb, DOWN, buff=0.15).align_to(kb, RIGHT)
            self.play(FadeIn(one), run_time=0.4)

            vo.wait_until("On November twenty-third")
            b2 = born_on("11-23", "Conny", "--no-deps on status, whoami, snapshot")
            quote = serif("3fa3d40: \"just status re-ran the pipeline first\"", 24, CONNY_C)
            g2 = VGroup(b2, quote).arrange(DOWN, buff=0.15).move_to([-2.2, -0.8, 0])
            self.play(FadeIn(g2, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
