"""S07 · The pipeline at a glance (brief S06). Part 1 ends here.

1. The GREEN room unrolls into a strip: six one-shot containers above one bucket drawn as prefix shelves. Each
   container blinks on, reads the shelf to its left, drops a GREEN box on its own shelf and goes dark. validate
   writes only a WHITE report card (no shelf); kb-sync fills the ORANGE index + Knowledge Base.
2. config/knowledge-base.json: a PINK dotted arrow carries it to the BLUE retrieve tile, which then finds the KB.
3. docker-compose.yml:1-3 ("behind a profile"): `docker compose up` starts only retrieve + web; `just run` walks
   the six jobs one at a time. GREY note: no schedule; data and kb-sync code unchanged since M2.
4. Closing frame of Part 1: treemap in job colours, the strip, the ribbon. "Part 2 · How it grew".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BUILD_C, BUCKET, LIVE_C, NARRATION, ROUTE_C, chip, doc_glyph, evidence_tag, mono,
                    ribbon, sans, see_chips, serif, terminal, text_panel, treemap)

SAY = NARRATION["S07"]
XS = [-5.5, -3.3, -1.1, 1.1, 3.3, 5.5]
JOBS = ["data", "ingest", "extract", "chunk", "validate", "kb-sync"]
CY, SY = 1.75, 0.0          # container row, shelf row


def job_box(label, w=1.9, h=0.75, size=24, color=BUILD_C):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=color, stroke_width=2.5
                         ).set_fill(color, 0.08)
    t = mono(label, size, S.WHITE)
    if t.width > w - 0.2:
        t.scale_to_fit_width(w - 0.2)
    t.move_to(r)
    g = VGroup(r, t)
    g.r, g.t = r, t
    return g


def shelf(label, w=1.9, h=0.95):
    """A prefix shelf whose base line sits at y = -h/2 (place it with shelf(...).shift(...), never move_to)."""
    base = Line([-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], color=AWS_C, stroke_width=4)
    sides = VGroup(Line([-w / 2, -h / 2, 0], [-w / 2, -h / 2 + 0.3, 0], color=AWS_C, stroke_width=2),
                   Line([w / 2, -h / 2, 0], [w / 2, -h / 2 + 0.3, 0], color=AWS_C, stroke_width=2))
    lab = mono(label, 22, AWS_C).next_to(base, DOWN, buff=0.1)
    g = VGroup(base, sides, lab)
    g.base, g.lab = base, lab
    return g


def ctag2(lecture, span, topic):
    t = VGroup(sans(f"Course version: AC215 {lecture}, {span}", 20, S.GREY), sans(f"({topic})", 20, S.GREY)
               ).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2).move_to(t)
    return VGroup(bg, t)


def blink_on(box):
    return box.r.animate.set_fill(BUILD_C, 0.55).set_stroke(width=4)


def go_dark(box):
    return box.r.animate.set_fill(BUILD_C, 0.04).set_stroke(opacity=0.45)


class PipelineStrip(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- unroll the green room
        with self.voiceover(SAY[0]) as vo:
            room = RoundedRectangle(width=6.0, height=1.3, corner_radius=0.15, stroke_color=BUILD_C,
                                    stroke_width=3).set_fill(BUILD_C, 0.15)
            room_lab = sans("BUILD THE LIBRARY", 26, BUILD_C).move_to(room)
            self.play(FadeIn(room), FadeIn(room_lab), run_time=0.8)
            heading = serif("Six one-shot jobs, one bucket", 30, S.WHITE)
            heading.move_to([-6.4 + heading.width / 2, 3.25, 0])
            ctag = ctag2("L3", "01:19–03:12", "the bucket is the message bus")
            ctag.move_to([6.45 - ctag.width / 2, 3.5 - ctag.height / 2, 0])
            if heading.get_right()[0] > ctag.get_left()[0] - 0.2:
                heading.scale_to_fit_width(ctag.get_left()[0] - 0.2 - heading.get_left()[0])
            boxes = VGroup(*[job_box(n).move_to([x, CY, 0]) for n, x in zip(JOBS, XS)])
            self.play(ReplacementTransform(VGroup(room, room_lab), boxes), FadeIn(heading), run_time=1.4)
            self.play(FadeIn(ctag), run_time=0.4)
            for b in boxes:
                b.r.set_stroke(opacity=0.45)
            vo.wait_until("each one reads a shelf")
            shelves = {}
            for (job, out), x in zip([("data", None), ("ingest", "raw/"), ("extract", "text/"),
                                      ("chunk", "chunks/"), ("validate", None), ("kb-sync", "config/")], XS):
                if out:
                    shelves[job] = shelf(out).shift([x, SY, 0])
            frame = DashedVMobject(RoundedRectangle(width=12.9, height=1.75, corner_radius=0.18, stroke_color=AWS_C,
                                                    stroke_width=2.5).move_to([0, SY - 0.05, 0]), num_dashes=110)
            blab = VGroup(sans("S3 BUCKET", 20, AWS_C), mono(BUCKET, 20, S.WHITE)).arrange(RIGHT, buff=0.2)
            blab.next_to(frame, DOWN, buff=0.12).align_to(frame, LEFT).shift(RIGHT * 0.2)
            self.play(LaggedStart(*[FadeIn(s) for s in shelves.values()], lag_ratio=0.15), run_time=1.2)
            arrows = VGroup(*[Arrow([XS[i] + 0.95, CY, 0], [XS[i + 1] - 0.95, CY, 0], buff=0.05, color=S.GREY,
                                    stroke_width=2.5, max_tip_length_to_length_ratio=0.35).set_opacity(0.5)
                              for i in range(5)])
            self.play(FadeIn(arrows), run_time=0.5)

            def drop(job, src_shelf_x=None, label=None, run=0.9):
                """job box blinks on, reads (doc flies up from the shelf to its left), writes onto its own shelf."""
                b = boxes[JOBS.index(job)]
                self.play(blink_on(b), run_time=0.3)
                if src_shelf_x is not None:
                    rd = doc_glyph(BUILD_C, width=0.36, height=0.46).move_to([src_shelf_x, SY - 0.15, 0])
                    self.add(rd)
                    self.play(rd.animate.move_to(b.get_center()).set_opacity(0), run_time=0.6)
                    self.remove(rd)
                return b

            vo.wait_until("Data makes the bucket")
            b = drop("data")
            self.play(Create(frame), FadeIn(blab), run_time=1.0)
            self.play(go_dark(b), run_time=0.3)
            vo.wait_until("Ingest fills")
            b = drop("ingest")
            raw = VGroup(*[doc_glyph(BUILD_C, width=0.3, height=0.4, lines=2) for _ in range(5)]
                         ).arrange(RIGHT, buff=0.04).move_to([XS[1], SY - 0.15, 0])
            src_note = mono("25 sources", 20, S.GREY).move_to([XS[1], SY + 0.3, 0])
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 1.2) for d in raw], lag_ratio=0.12), run_time=0.9)
            self.play(FadeIn(src_note), go_dark(b), run_time=0.4)
            vo.wait_until("Extract writes text")
            b = drop("extract", XS[1])
            txt = doc_glyph(BUILD_C, width=0.42, height=0.52).move_to([XS[2], SY - 0.12, 0])
            self.play(FadeIn(txt, shift=DOWN * 1.2), run_time=0.6)
            self.play(go_dark(b), run_time=0.3)
            vo.wait_until("Chunk writes")
            b = drop("chunk", XS[2])
            chunks = VGroup(*[Rectangle(width=0.16, height=0.36, stroke_width=0).set_fill(BUILD_C, 0.85)
                              for _ in range(7)]).arrange(RIGHT, buff=0.05).move_to([XS[3], SY - 0.2, 0])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 1.2) for c in chunks], lag_ratio=0.1), run_time=0.9)
            side = mono("sidecar < 1 KB", 20, S.GREY).move_to([XS[3], SY + 0.3, 0])
            self.play(FadeIn(side), go_dark(b), run_time=0.4)
            vo.wait_until("Validate writes only")
            b = drop("validate", XS[3])
            card = VGroup(RoundedRectangle(width=1.5, height=0.85, corner_radius=0.08, stroke_color=S.WHITE,
                                           stroke_width=2).set_fill(S.WHITE, 0.1),
                          sans("report", 20, S.WHITE), sans("warn only", 20, S.YELLOW)
                          ).move_to([XS[4], SY, 0])
            VGroup(card[1], card[2]).arrange(DOWN, buff=0.08).move_to(card[0])
            self.play(FadeIn(card, shift=DOWN * 1.2), run_time=0.6)
            self.play(go_dark(b), run_time=0.3)
            vo.wait_until("And K B sync")
            b = drop("kb-sync", XS[3])
            kb_t = sans("S3 Vectors index + Knowledge Base", 22, S.WHITE)
            kb = VGroup(RoundedRectangle(width=kb_t.width + 0.5, height=0.8, corner_radius=0.12, stroke_color=AWS_C,
                                         stroke_width=2.5).set_fill(AWS_C, 0.12), kb_t)
            kb[1].move_to(kb[0])
            kb.move_to([3.3, -2.15, 0])
            path = Line(boxes[5].get_bottom() + LEFT * 0.4, kb.get_top() + RIGHT * 1.0, color=BUILD_C)
            pkts = VGroup(*[Dot(radius=0.06, color=BUILD_C) for _ in range(4)])
            self.play(FadeIn(kb), run_time=0.5)
            self.play(LaggedStart(*[MoveAlongPath(p, path) for p in pkts], lag_ratio=0.25), run_time=1.2)
            self.remove(pkts, *pkts)
            self.play(kb[0].animate.set_fill(AWS_C, 0.3), run_time=0.4)
            tag = evidence_tag("code", "justfile:40-46")
            tag.move_to([-6.4 + tag.width / 2, -3.2, 0])
            self.play(FadeIn(tag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- config/knowledge-base.json → retrieve
        with self.voiceover(SAY[1]) as vo:
            self.play(blink_on(boxes[5]), FadeOut(tag), run_time=0.4)
            cfg = doc_glyph(BUILD_C, width=0.4, height=0.5).move_to([XS[5], SY - 0.12, 0])
            self.play(FadeIn(cfg, shift=DOWN * 1.2), run_time=0.6)
            self.play(go_dark(boxes[5]), run_time=0.3)
            cfg_lab = mono("config/knowledge-base.json", 22, BUILD_C).move_to([3.3, -1.25, 0])
            cfg_lab.align_to(frame, RIGHT).shift(LEFT * 0.15)
            self.play(FadeIn(cfg_lab), kb.animate.move_to([-0.2, -2.15, 0]), FadeOut(blab), run_time=0.8)
            vo.wait_until("That file is how")
            retr = job_box("retrieve", w=2.0, h=0.8, color=LIVE_C).move_to([5.3, -2.15, 0])
            retr.r.set_fill(LIVE_C, 0.3)
            arr = DashedLine(cfg.get_bottom() + DOWN * 0.05, retr.get_top() + UP * 0.05, color=ROUTE_C,
                             stroke_width=3, dash_length=0.08).add_tip(tip_length=0.18)
            self.play(FadeIn(retr), run_time=0.4)
            ghost = cfg.copy()
            self.play(Create(arr), MoveAlongPath(ghost, Line(cfg.get_center(), retr.get_center())), run_time=1.2)
            self.remove(ghost)
            note = serif("this file is how retrieve finds the library", 24, S.WHITE).move_to([1.6, -3.1, 0])
            note.align_to(retr, RIGHT)
            q = Dot(radius=0.09, color=S.YELLOW).move_to(retr.get_left())
            self.play(FadeIn(note), run_time=0.5)
            self.play(q.animate.move_to(kb.get_right()), run_time=0.8)
            self.play(Indicate(kb, color=AWS_C, scale_factor=1.04), FadeOut(q), run_time=0.6)
            tag = evidence_tag("code", "retrieve config.py:36-46")
            tag.move_to([-6.4 + tag.width / 2, -3.2, 0])
            self.play(FadeIn(tag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- one-shot, behind a profile, no schedule
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(retr, arr, note, cfg_lab, kb, tag)), run_time=0.5)
            # one more pass: each job starts, writes, goes dark
            for b in boxes:
                self.play(blink_on(b), run_time=0.18)
                self.play(go_dark(b), run_time=0.18)
            vo.wait_until("They sit behind")
            # make room: strip shrinks up
            strip = VGroup(boxes, arrows, frame, *shelves.values(), raw, src_note, txt, chunks, side, card, cfg)
            self.play(strip.animate.shift(UP * 1.0), FadeOut(ctag), FadeOut(heading), run_time=0.8)
            panel = text_panel(["# docker-compose.yml",
                                "# The app is the default: `docker compose up`",
                                "#   starts retrieve + web and nothing else.",
                                "# Everything else sits behind a profile ...",
                                "  data:",
                                "    profiles: [pipeline]"], size=20, colors={0: S.GREY, 5: S.YELLOW})
            panel.move_to([-6.4 + panel.width / 2, -1.5, 0])
            self.play(FadeIn(panel, shift=UP * 0.1), run_time=0.6)
            term = terminal(["$ docker compose up", "  retrieve, web", "$ just run",
                             "  data → … → kb-sync"], title="terminal", size=20,
                            colors={1: LIVE_C, 3: BUILD_C})
            term.move_to([6.4 - term.width / 2, -1.6, 0])
            self.play(FadeIn(term.bar), FadeIn(term[1]), FadeIn(term[2]), FadeIn(term.body.bg), FadeIn(term.rows[0]),
                      run_time=0.5)
            self.play(FadeIn(term.rows[1]), run_time=0.4)
            vo.wait_until("There is no schedule")
            nosched = VGroup(serif("no schedule: runs when a teammate types just run", 22, S.GREY),
                             serif("data and kb-sync code unchanged since M2", 22, S.GREY)
                             ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            mtag = evidence_tag("measured").next_to(nosched, RIGHT, buff=0.3)
            VGroup(nosched, mtag).next_to(panel, DOWN, buff=0.12).align_to(panel, LEFT)
            self.play(FadeIn(nosched), FadeIn(mtag), run_time=0.6)
            vo.wait_until("The pipeline runs when")
            self.play(FadeIn(term.rows[2]), run_time=0.4)
            for b in boxes:
                self.play(blink_on(b), run_time=0.15)
                self.play(go_dark(b), run_time=0.15)
            self.play(FadeIn(term.rows[3]), run_time=0.4)
            vo.wait_until("What a chunk is")
            chips = see_chips("S1 E2", "E6").next_to(term, DOWN, buff=0.2).align_to(term, RIGHT)
            self.play(FadeIn(chips), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- closing frame of Part 1
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            tm = treemap(rect=(-6.3, 0.5, 3.0, 3.4), color_by_job=True, size=22, show_numbers=False)
            for name, t in tm.tile.items():
                if len(t.label) and t.label[0].font_size < 19.5:
                    t.label.set_opacity(0)
            mini = VGroup(*[job_box(n, w=1.75, h=0.6, size=22) for n in JOBS]).arrange(RIGHT, buff=0.3)
            mini.move_to([0, -0.6, 0])
            mini_arrows = VGroup(*[Arrow(mini[i].get_right(), mini[i + 1].get_left(), buff=0.03, color=BUILD_C,
                                         stroke_width=2.5, max_tip_length_to_length_ratio=0.5)
                                   for i in range(5)])
            mini_bucket = VGroup(Line([-6.0, -1.15, 0], [6.0, -1.15, 0], color=AWS_C, stroke_width=4),
                                 sans("one bucket, one shelf per step", 20, AWS_C).move_to([0, -1.45, 0]))
            rb = ribbon(y=-3.15, size=22)
            self.play(FadeIn(tm), FadeIn(mini), FadeIn(mini_arrows), FadeIn(mini_bucket), run_time=1.0)
            self.play(FadeIn(rb), run_time=0.6)
            vo.wait_until("three rooms")
            jobs = VGroup(chip("answer a caller", LIVE_C, size=20, mono_font=False),
                          chip("build the library", BUILD_C, size=20, mono_font=False),
                          chip("measure and improve", "#7F9CB8", size=20, mono_font=False)
                          ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            jobs.move_to([6.4 - jobs.width / 2, 1.95, 0])
            self.play(FadeIn(jobs), run_time=0.6)
            vo.wait_until("Part two asks")
            p2 = serif("Part 2 · How it grew", 36, S.WHITE).move_to([0, -2.25, 0])
            self.play(Write(p2), rb.cursor.animate.move_to(rb.cursor_at("10-04")), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)
