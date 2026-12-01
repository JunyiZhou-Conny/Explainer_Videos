"""S03 · Two halves, then a third (TwoHalves).

1. Why: a family at 9 pm, "Mom needs help at home"; the offices open at 9 am; our agent answers now, from approved
   documents only, and takes a callback request (TEAM NOTES docs/milestone4/design.md:7-13).
2. The system in two halves (season 1's map, redrawn with today's numbers, text >= 20 pt): build the library
   (25 public docs -> six pipeline containers -> S3 -> Knowledge Base) and answer a caller (browser -> web with the
   nested voice-agent LIBRARY -> Nova 2.5 Sonic; tool lookup_program_info -> retrieve -> KB).
3. A third band slides in beneath: measure and improve. Then the "two things called pipeline" card.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, DATA_C, LIB_C, MEASURE_C, NARRATION, QUERY_C, URL_C, aws, container, doc_glyph,
                    evidence_tag, mono, sans, see_chips, serif, sticky, tag_box)

SAY = NARRATION["S03"]
STEPS = ["data", "ingest", "extract", "chunk", "validate", "kb-sync"]


def person(color=S.WHITE, h=1.6) -> VGroup:
    head = Circle(radius=h * 0.14, stroke_color=color, stroke_width=3)
    body = Line(ORIGIN, DOWN * h * 0.42, color=color, stroke_width=3)
    head.next_to(body, UP, buff=0)
    arms = Line(LEFT * h * 0.22, RIGHT * h * 0.22, color=color, stroke_width=3).move_to(body.point_from_proportion(0.25))
    legs = VGroup(Line(body.get_end(), body.get_end() + DOWN * h * 0.3 + LEFT * h * 0.15, color=color, stroke_width=3),
                  Line(body.get_end(), body.get_end() + DOWN * h * 0.3 + RIGHT * h * 0.15, color=color,
                       stroke_width=3))
    return VGroup(head, body, arms, legs)


def clock(r=0.5) -> VGroup:
    face = Circle(radius=r, stroke_color=S.WHITE, stroke_width=3)
    ticks = VGroup(*[Line(UP * r * 0.8, UP * r, color=S.GREY, stroke_width=2).rotate(a * PI / 6, about_point=ORIGIN)
                     for a in range(12)])
    hour = Line(ORIGIN, LEFT * r * 0.5, color=S.WHITE, stroke_width=4)       # 9 o'clock
    minute = Line(ORIGIN, UP * r * 0.75, color=S.WHITE, stroke_width=3)
    return VGroup(face, ticks, hour, minute)


def bubble(text: str, size=28) -> VGroup:
    t = serif(text, size)
    bg = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.4, corner_radius=0.2, stroke_color=S.WHITE,
                          stroke_width=2.5)
    t.move_to(bg)
    tail = Polygon(bg.get_corner(DL) + RIGHT * 0.4 + UP * 0.02, bg.get_corner(DL) + RIGHT * 0.8 + UP * 0.02,
                   bg.get_corner(DL) + LEFT * 0.1 + DOWN * 0.35, stroke_color=S.WHITE, stroke_width=2.5
                   ).set_fill(S.BG, 1)
    return VGroup(tail, bg, t)


def phone() -> VGroup:
    body = RoundedRectangle(width=0.62, height=1.05, corner_radius=0.1, stroke_color=S.GREY, stroke_width=2.5)
    scr = Rectangle(width=0.48, height=0.72, stroke_color=S.GREY, stroke_width=1.5).move_to(body).shift(UP * 0.05)
    btn = Circle(radius=0.04, stroke_color=S.GREY, stroke_width=1.5).next_to(scr, DOWN, buff=0.05)
    return VGroup(body, scr, btn)


def step_box(name: str, w=1.55, h=0.62) -> VGroup:
    fr = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=CODE_C, stroke_width=2.5
                          ).set_fill(CODE_C, 0.1)
    t = mono(name, 20, S.WHITE).move_to(fr)
    g = VGroup(fr, t)
    g.frame = fr
    return g


def band_head(text: str) -> Text:
    return sans(text, 22, S.GREY)


def arrow(a, b, color, stroke=3):
    return Arrow(a, b, buff=0.06, color=color, stroke_width=stroke, tip_length=0.14,
                 max_tip_length_to_length_ratio=0.4)


class TwoHalves(VoiceScene):
    def construct(self):
        # 1 ------------------------------------------------------------ 9 pm: why any of this exists
        with self.voiceover(SAY[0]) as vo:
            q = serif("Why does any of this exist?", 36).to_edge(UP, buff=0.5)
            self.play(FadeIn(q), run_time=0.6)
            vo.wait_until("It is nine in the evening")
            fam = person().move_to([-5.0, -0.6, 0])
            clk = clock().move_to([-5.0, 1.55, 0])
            pm = mono("9 pm", 24, S.WHITE).next_to(clk, RIGHT, buff=0.2)
            self.play(FadeIn(fam), FadeIn(clk), FadeIn(pm), run_time=0.7)
            self.play(Rotate(clk[3], -2 * PI, about_point=clk[0].get_center()), run_time=0.8)
            vo.wait_until("a family realises")
            bub = bubble("Mom needs help at home").move_to([-1.6, 0.45, 0])
            self.play(FadeIn(bub, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("The offices are closed")
            ph = phone().move_to([2.0, 1.55, 0])
            pht = serif("offices open at 9 am", 26, S.GREY).next_to(ph, RIGHT, buff=0.25)
            self.play(FadeIn(ph), FadeIn(pht), run_time=0.6)
            self.play(VGroup(ph, pht).animate.set_opacity(0.25), run_time=0.8)
            vo.wait_until("Our agent answers")
            agent = container("voice agent", "answers now", width=3.0, name_size=26, sub_size=22).move_to([3.4, -0.6, 0])
            call = arrow(fam.get_right() + RIGHT * 0.2 + UP * 0.1, agent.get_left(), URL_C)
            self.play(FadeIn(agent), GrowArrow(call), run_time=0.7)
            vo.wait_until("from approved documents")
            docs = VGroup(*[doc_glyph(DATA_C, width=0.5, height=0.66).shift(RIGHT * 0.12 * i + UP * 0.08 * i)
                            for i in range(3)])
            dl = serif("approved documents", 24, DATA_C).next_to(docs, DOWN, buff=0.1)
            dg = VGroup(docs, dl).move_to([0.2, -2.25, 0])
            da = arrow(docs.get_right() + RIGHT * 0.1, agent.get_bottom() + LEFT * 0.6, DATA_C, stroke=2.5)
            self.play(FadeIn(dg), GrowArrow(da), run_time=0.7)
            vo.wait_until("takes a request for a call back")
            note = sticky("callback request", "tomorrow morning", size=20).move_to([4.6, -2.35, 0])
            self.play(FadeIn(note, shift=UP * 0.15), run_time=0.6)
            tag = evidence_tag("notes", "docs/milestone4/design.md").to_corner(DL, buff=0.55)
            self.play(FadeIn(tag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.6)

        # 2 ------------------------------------------------------------ two halves
        with self.voiceover(SAY[1]) as vo:
            # band 1: build the library
            h1 = band_head("1 · BUILD THE LIBRARY").move_to([-6.5, 3.35, 0], aligned_edge=LEFT)
            src = doc_glyph(DATA_C, width=0.36, height=0.46, lines=3)
            srct = serif("source list: 25 public docs", 24, DATA_C)
            srcg = VGroup(src, srct).arrange(RIGHT, buff=0.15).next_to(h1, RIGHT, buff=0.6)
            mtag = evidence_tag("measured").next_to(srcg, RIGHT, buff=0.25)
            steps = VGroup(*[step_box(n) for n in STEPS])
            for i, b in enumerate(steps):
                b.move_to([-5.6 + 1.62 * i, 2.45, 0])
            chain = VGroup(*[arrow(a.get_right(), b.get_left(), S.GREY, stroke=2.5) for a, b in zip(steps, steps[1:])])
            s3 = RoundedRectangle(width=steps.width + 0.2, height=0.42, corner_radius=0.1, stroke_color=DATA_C,
                                  stroke_width=2).set_fill(DATA_C, 0.08).move_to([steps.get_x(), 1.7, 0])
            s3t = mono("S3 · snapshots/ raw/ text/ chunks/", 20, DATA_C).move_to(s3)
            kb = aws("bedrock", "Knowledge Base", "searchable", width=2.95, name_size=20, sub_size=20)
            kb.move_to([5.1, 2.2, 0])
            to_kb = arrow(steps[-1].get_right(), kb.get_left() + UP * 0.25, DATA_C)
            vo.wait_until("One builds the library")
            self.play(FadeIn(h1), run_time=0.4)
            vo.wait_until("six pipeline steps")
            self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.1) for b in steps], lag_ratio=0.12),
                      LaggedStart(*[GrowArrow(a) for a in chain], lag_ratio=0.12), run_time=1.2)
            self.play(FadeIn(s3), FadeIn(s3t), run_time=0.5)
            vo.wait_until("twenty-five public documents")
            self.play(FadeIn(srcg), FadeIn(mtag), run_time=0.5)
            # a green file rides the pipeline: down into S3 and back up at each step, then into the KB
            pts = [srcg[0].get_center(), steps[0].get_top() + UP * 0.05]
            for b in steps:
                pts += [b.get_center(), [b.get_x(), s3.get_y(), 0], b.get_center()]
            pts += [kb.get_left() + UP * 0.25]
            pts = [np.array(p) for p in pts]
            path = VMobject().set_points_as_corners(pts)
            f = doc_glyph(DATA_C, width=0.3, height=0.38, lines=2).set_z_index(5).move_to(pts[0])
            self.play(FadeIn(kb), GrowArrow(to_kb), run_time=0.5)
            self.add(f)
            self.play(MoveAlongPath(f, path), run_time=max(1.5, min(3.0, vo.until("The other answers") - 0.3)),
                      rate_func=linear)
            self.play(FadeOut(f), Indicate(kb, color=AWS_C, scale_factor=1.05), run_time=0.5)
            band1 = VGroup(h1, srcg, mtag, steps, chain, s3, s3t, kb, to_kb)

            # band 2: answer a caller
            vo.wait_until("The other answers")
            h2 = band_head("2 · ANSWER A CALLER").move_to([-6.5, 1.0, 0], aligned_edge=LEFT)
            ctag = evidence_tag("code", "labels").next_to(h2, RIGHT, buff=0.5)
            brw = VGroup(RoundedRectangle(width=1.7, height=0.8, corner_radius=0.12, stroke_color=S.WHITE,
                                          stroke_width=2.5), mono("browser", 22, S.WHITE))
            brw[1].move_to(brw[0])
            brw.move_to([-5.6, -0.15, 0])
            wfr = RoundedRectangle(width=2.8, height=1.75, corner_radius=0.14, stroke_color=CODE_C,
                                   stroke_width=2.5).set_fill(CODE_C, 0.08).move_to([-2.75, -0.15, 0])
            wt = VGroup(sans("CONTAINER", 20, CODE_C), mono("web", 24, S.WHITE)).arrange(RIGHT, buff=0.2)
            wt.next_to(wfr.get_corner(UL), DR, buff=0.12)
            lib = tag_box("library", "voice agent", None, LIB_C, width=2.4, name_size=22, tag_size=20)
            lib.next_to(wfr.get_bottom(), UP, buff=0.12)
            web = VGroup(wfr, wt, lib)
            nova = aws("bedrock", "Nova 2.5 Sonic", None, width=2.95, name_size=22).move_to([0.75, 0.3, 0])
            tool = VGroup(RoundedRectangle(width=3.6, height=0.5, corner_radius=0.12, stroke_color=CODE_C,
                                           stroke_width=2).set_fill(CODE_C, 0.15),
                          mono("lookup_program_info", 20, S.WHITE))
            tool[1].move_to(tool[0])
            tool.move_to([0.75, -0.75, 0])
            ret = container("retrieve", None, width=2.2, name_size=24).move_to([4.4, -0.75, 0])
            a_bw = arrow(brw.get_right(), wfr.get_left(), URL_C)
            a_wn = arrow(wfr.get_right() + UP * 0.45, nova.get_left(), AWS_C)
            a_wt = arrow(wfr.get_right() + DOWN * 0.6, tool.get_left(), CODE_C)
            a_tr = arrow(tool.get_right(), ret.get_left(), CODE_C)
            a_rk = arrow(ret.get_top(), kb.get_bottom() + LEFT * 0.4, QUERY_C)
            self.play(FadeIn(h2), FadeIn(ctag), run_time=0.4)
            vo.wait_until("the browser")
            self.play(FadeIn(brw), run_time=0.4)
            vo.wait_until("the voice agent")
            self.play(FadeIn(web), GrowArrow(a_bw), run_time=0.6)
            vo.wait_until("Amazon's Nova voice model")
            self.play(FadeIn(nova), GrowArrow(a_wn), run_time=0.6)
            vo.wait_until("and a lookup in retrieve")
            self.play(FadeIn(tool), GrowArrow(a_wt), run_time=0.5)
            self.play(FadeIn(ret), GrowArrow(a_tr), GrowArrow(a_rk), run_time=0.6)
            tk = Dot(radius=0.1, color=QUERY_C).set_z_index(6)
            route = VMobject().set_points_as_corners([np.array(p) for p in [
                brw.get_right(), wfr.get_left(), wfr.get_right() + DOWN * 0.6, tool.get_left(), tool.get_right(),
                ret.get_left(), ret.get_top(), kb.get_bottom() + LEFT * 0.4]])
            tk.move_to(route.get_start())
            self.add(tk)
            self.play(MoveAlongPath(tk, route), run_time=max(0.8, min(2.0, vo.remaining() - 0.4)),
                      rate_func=linear)
            self.remove(tk)
            self.wait(max(0.1, vo.remaining() - 0.2))
            band2 = VGroup(h2, ctag, brw, web, nova, tool, ret, a_bw, a_wn, a_wt, a_tr, a_rk)

        # 3 ------------------------------------------------------------ a third half; two things called "pipeline"
        with self.voiceover(SAY[2]) as vo:
            h3 = band_head("3 · MEASURE AND IMPROVE").move_to([-6.5, -1.55, 0], aligned_edge=LEFT)
            ms = VGroup(*[tag_box("measure", n, None, MEASURE_C, width=3.3, name_size=22, tag_size=20)
                          for n in ("evaluation sets", "reranker", "validation runs")])
            for b, x in zip(ms, (-4.85, -1.25, 2.35)):
                b.move_to([x, -2.45, 0])
            band3 = VGroup(h3, ms)
            self.play(FadeIn(band3, shift=UP * 1.2), run_time=1.0)
            vo.wait_until("with the evaluation sets")
            self.play(Indicate(ms[0], color=MEASURE_C, scale_factor=1.05), run_time=0.6)
            vo.wait_until("and the reranker")
            self.play(Indicate(ms[1], color=MEASURE_C, scale_factor=1.05), run_time=0.6)
            vo.wait_until("One warning about a word")
            shade = Rectangle(width=13.2, height=4.7, stroke_width=0).set_fill(S.BG, 0.85).move_to([0, -0.95, 0])
            self.play(FadeIn(shade), run_time=0.6)
            card_bg = RoundedRectangle(width=12.4, height=2.35, corner_radius=0.18, stroke_color=S.GREY,
                                       stroke_width=2).set_fill(S.BG, 0.96).move_to([0, -1.35, 0])
            ttl = sans("TWO THINGS CALLED “PIPELINE”", 22, S.GREY)
            r1 = VGroup(serif("data pipeline", 30, CODE_C),
                        serif("six containers that build the library · laptop → S3 · M2", 26, S.WHITE)
                        ).arrange(RIGHT, buff=0.35)
            r2 = VGroup(serif("SageMaker Pipelines", 30, AWS_C),
                        serif("the training recipe · on AWS · M3", 26, S.WHITE)).arrange(RIGHT, buff=0.35)
            body = VGroup(ttl, r1, r2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to(card_bg)
            self.play(FadeIn(card_bg), FadeIn(ttl), run_time=0.5)
            vo.wait_until("The data pipeline")
            box6 = SurroundingRectangle(steps, color=CODE_C, buff=0.12, corner_radius=0.15, stroke_width=3)
            self.play(FadeIn(r1, shift=UP * 0.1), Create(box6), run_time=0.7)
            vo.wait_until("SageMaker Pipelines")
            self.play(FadeIn(r2, shift=UP * 0.1), run_time=0.6)
            chips = see_chips("E2", "E7").to_corner(DR, buff=0.55)
            self.play(FadeIn(chips), run_time=0.4)
            vo.wait_until("Now let us stack")
            self.play(FadeOut(VGroup(card_bg, body, box6, chips, shade)), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.8)
