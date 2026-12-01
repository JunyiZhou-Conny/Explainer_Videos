"""S03 · Building the question.

1. Nova's four arguments drop onto the workbench (INFERRED which ones Nova passes).
2. build_lookup_query glues age and county into a bracketed tail; program goes to its own slot (a filter).
3. Quick check q2: why is age glued into the text?
4. The trap: county "New Jersey" -> normalize_county -> None; one line added to the guidance note.
5. The smoke fixture literally says "My mother lives in New Jersey".
6. Intake side: "mom mouth" -> possible_county -> "Did you mean Monmouth County?" until the caller confirms.
7. build_lookup_query shared with evaluation/: test queries = production queries.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ERR_C, NARRATION, NOTE_C, NOVA_C, QUESTION, QUESTION_C, SCRATCH, WEB_C, answer_card, chip,
                    code_lines, corner_label, guidance_note, inferred, mono, note_card, quick_check, sans, serif,
                    source_tag, stamp, tag_box, tracker)

SAY = NARRATION["S03"]


# ------------------------------------------------------------------ local helpers
def top_tracker(active: int) -> VGroup:
    tr = tracker(active)
    tr.shift(DOWN * (tr.get_top()[1] - 3.55))
    return tr


def arg_tag(key: str, value: str, size: float = 22, color: str = QUESTION_C) -> VGroup:
    """A YELLOW argument tag: key: "value" in dark text on a yellow label."""
    t = VGroup(mono(f"{key}:", size, S.BG), mono(f'"{value}"', size, S.BG)).arrange(RIGHT, buff=0.12)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.22, corner_radius=0.06,
                          stroke_width=0).set_fill(color, 0.92)
    bg.move_to(t)
    g = VGroup(bg, t)
    g.bg, g.key, g.value = bg, t[0], t[1]
    return g


def speech(text: str, color: str = NOTE_C, size: float = 24, dashed: bool = False) -> VGroup:
    t = serif(text, size, color)
    bg = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.16, stroke_color=color,
                          stroke_width=2).set_fill(color, 0.06)
    bg.move_to(t)
    if dashed:
        bg = DashedVMobject(bg, num_dashes=36)
    g = VGroup(bg, t)
    g.bg, g.label = bg, t
    return g


class BuildingTheQuestion(VoiceScene):
    def clear(self, keep=(), run_time: float = 0.6):
        old = [m for m in self.mobjects if m not in keep]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=run_time)

    def construct(self):
        # 1 ---------------------------------------------------------------- four arguments on the workbench
        with self.voiceover(SAY[0]) as vo:
            tr = top_tracker(1)
            bench = Line([-6.0, -0.75, 0], [6.0, -0.75, 0], color=S.GREY, stroke_width=4)
            bench_lab = sans("workbench · the voice tool", 20, S.GREY).next_to(bench, DOWN, buff=0.1).align_to(bench, LEFT)
            self.play(FadeIn(tr, shift=DOWN * 0.2), Create(bench), FadeIn(bench_lab), run_time=0.8)
            t_q = arg_tag("query", QUESTION)
            t_p = arg_tag("program", "MLTSS")
            t_a = arg_tag("age", "74")
            t_c = arg_tag("county", "Monmouth")
            row2 = VGroup(t_p, t_a, t_c).arrange(RIGHT, buff=0.35)
            VGroup(t_q, row2).arrange(DOWN, buff=0.25)
            row2.next_to(bench, UP, buff=0.05)
            t_q.next_to(row2, UP, buff=0.25)
            tags = [t_q, t_p, t_a, t_c]
            anchors = ["the question", "the program", "the age", "the county"]
            for tg, an in zip(tags, anchors):
                vo.wait_until(an)
                self.play(FadeIn(tg, shift=DOWN * 1.2), run_time=0.5)
            inf = inferred("which arguments Nova really passes (capture A9)", size=20).move_to([0, 2.45, 0])
            self.play(FadeIn(inf), run_time=0.4)
            vo.wait_until("The model gives")
            m1 = VGroup(sans("NOVA", 20, NOVA_C), serif("gives arguments", 26, S.WHITE)).arrange(RIGHT, buff=0.2)
            m1.move_to([-3.2, -2.2, 0])
            self.play(FadeIn(m1, shift=UP * 0.2), run_time=0.5)
            vo.wait_until("Our code decides")
            m2 = VGroup(sans("OUR CODE", 20, WEB_C), serif("decides what reaches the search", 26, S.WHITE)
                        ).arrange(RIGHT, buff=0.2).move_to([2.6, -2.2, 0])
            self.play(FadeIn(m2, shift=UP * 0.2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 2 ---------------------------------------------------------------- build_lookup_query glues the tail
        with self.voiceover(SAY[1]) as vo:
            fn = tag_box("function", "build_lookup_query", "voice/knowledge/retrieval.py:39-54", WEB_C, width=5.2,
                         name_size=26).move_to([0, 2.15, 0])
            self.play(FadeOut(m1), FadeOut(m2), FadeOut(inf), FadeOut(bench_lab), FadeOut(bench), FadeIn(fn),
                      run_time=0.6)
            qline = serif(QUESTION, 28, QUESTION_C)
            tail_t = serif("(person aged 74; Monmouth County)", 24, QUESTION_C)
            qbox = VGroup(qline, tail_t).arrange(DOWN, buff=0.14)
            bub = RoundedRectangle(width=qbox.width + 0.5, height=qbox.height + 0.4, corner_radius=0.18,
                                   stroke_color=QUESTION_C, stroke_width=2.5).set_fill(QUESTION_C, 0.07)
            VGroup(bub, qbox).move_to([0, 0.35, 0])
            bub.move_to(qbox)
            self.play(t_q.animate.move_to(qline).set_opacity(0), FadeIn(bub), FadeIn(qline), run_time=0.9)
            vo.wait_until("glues the age")
            pa = mono("person aged 74", 24, QUESTION_C).move_to(t_a)
            self.play(Transform(t_a, pa), run_time=0.4)
            self.play(t_a.animate.move_to(tail_t.get_left() + RIGHT * 1.0), run_time=0.8)
            pc = mono("Monmouth County", 24, QUESTION_C).move_to(t_c)
            self.play(Transform(t_c, pc), run_time=0.4)
            self.play(t_c.animate.move_to(tail_t.get_right() + LEFT * 1.2), run_time=0.8)
            vo.wait_until("person aged 74, Monmouth")
            self.play(FadeOut(t_a), FadeOut(t_c), FadeIn(tail_t), run_time=0.5)
            vo.wait_until("The program goes")
            slot = RoundedRectangle(width=3.5, height=1.0, corner_radius=0.1, stroke_color=WEB_C,
                                    stroke_width=2).move_to([4.6, -1.15, 0])
            slot_lab = serif("→ a filter (stop ③)", 22, WEB_C).next_to(slot, DOWN, buff=0.08)
            self.play(Create(slot), FadeIn(slot_lab), run_time=0.5)
            self.play(t_p.animate.move_to(slot), run_time=0.8)
            vo.wait_until("It will become")
            term = code_lines(["build_lookup_query ->",
                               "  'What is the income limit for MLTSS in New Jersey?",
                               "   (person aged 74; Monmouth County)'"], size=20)
            term.move_to([-1.95, -1.55, 0])
            cl = corner_label(SCRATCH).next_to(term, DOWN, buff=0.08).align_to(term, RIGHT)
            ms = source_tag("measured", size=20).next_to(cl, LEFT, buff=0.15)
            self.play(FadeIn(term, shift=UP * 0.15), FadeIn(cl), FadeIn(ms), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 3 ---------------------------------------------------------------- quick check q2
        with self.voiceover(SAY[2]) as vo:
            qc = quick_check("Why is the age glued into the text,\nnot sent as a filter?", width=6.8, size=26)
            qc.move_to([-2.5, -1.75, 0])
            self.play(FadeOut(term), FadeOut(cl), FadeOut(ms), FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Because")
            ac = answer_card("No “age” label on the shelves:\nfilters match exact labels only.", width=6.8,
                             size=26).move_to(qc)
            self.play(FadeOut(qc), FadeIn(ac, scale=1.05), run_time=0.6)
            vo.wait_until("but text can still")
            arr = Arrow(tail_t.get_bottom() + DOWN * 0.05 + LEFT * 1.0, ac.get_top() + UP * 0.05 + RIGHT * 0.6,
                        color=QUESTION_C, buff=0.05, stroke_width=3, tip_length=0.14)
            steer = serif("text still steers", 22, QUESTION_C).next_to(arr, LEFT, buff=0.1)
            self.play(GrowArrow(arr), FadeIn(steer), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 4 ---------------------------------------------------------------- the trap: county "New Jersey"
        with self.voiceover(SAY[3]) as vo:
            self.clear(keep=[tr])
            vo.wait_until("Sometimes the model")
            bad = arg_tag("county", "New Jersey").move_to([-4.6, 1.3, 0])
            self.play(FadeIn(bad, shift=DOWN * 0.8), run_time=0.6)
            vo.wait_until("The tool's description")
            desc = VGroup(mono("voice/tools.py:43-44", 20, S.GREY),
                          serif("“Never the state name 'New Jersey' and never a town”", 24, S.WHITE)
                          ).arrange(RIGHT, buff=0.25).move_to([0, 2.55, 0])
            self.play(FadeIn(desc, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("A function called")
            gate = tag_box("function", "normalize_county", "voice/counties.py:21-28", WEB_C, width=3.6,
                           name_size=24).move_to([0.2, 1.3, 0])
            self.play(FadeIn(gate), run_time=0.5)
            self.play(bad.animate.move_to(gate.frame.get_left() + LEFT * 0.2).scale(0.8), run_time=0.8)
            vo.wait_until("for New Jersey it returns")
            none = mono("None", 30, S.GREY).move_to([3.6, 1.3, 0])
            self.play(FadeOut(bad, shift=RIGHT * 1.0), Flash(gate.frame.get_right(), color=ERR_C),
                      FadeIn(none, shift=RIGHT * 0.5), run_time=0.8)
            vo.wait_until("So no county")
            qq = serif(QUESTION, 24, QUESTION_C)
            qb = RoundedRectangle(width=qq.width + 0.4, height=qq.height + 0.3, corner_radius=0.16,
                                  stroke_color=QUESTION_C, stroke_width=2).set_fill(QUESTION_C, 0.07)
            qline = VGroup(qb, qq).move_to([-1.7, -0.5, 0])
            qb.move_to(qq)
            notail = serif("no tail glued on", 22, S.GREY).next_to(qline, DOWN, buff=0.1)
            self.play(FadeIn(qline), FadeIn(notail), run_time=0.6)
            vo.wait_until("Instead, one line")
            note = guidance_note(["guidance: …",
                                  "'New Jersey' is not a New Jersey county,",
                                  "so no county was used;",
                                  "ask which county if it matters."], size=22, width=6.2)
            note.move_to([3.2, -2.2, 0])
            src = mono("retrieval.py:176", 20, S.GREY).next_to(note, UP, buff=0.08).align_to(note, RIGHT)
            self.play(FadeIn(note.bg), FadeIn(note[1]), FadeIn(note.rows[0]),
                      FadeIn(src), run_time=0.5)
            self.play(Write(note.rows[1]), Write(note.rows[2]), Write(note.rows[3]), run_time=1.4)
            st = stamp("10-08", "Caroline", "normalize_county").move_to([-3.6, -2.3, 0])
            self.play(FadeIn(st, scale=1.3), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 5 ---------------------------------------------------------------- the smoke fixture
        with self.voiceover(SAY[4]) as vo:
            self.clear(keep=[tr])
            panel = code_lines(['Default question (fixtures/question.wav):',
                                '"My mother lives in New Jersey. Does Medicaid pay for',
                                ' someone to come to the house to help her?"',
                                'which should make the model call lookup_program_info.'],
                               header="voice/smoke.py:3-4", size=24).move_to([0, 0.2, 0])
            self.play(FadeIn(panel, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("literally says")
            hl = SurroundingRectangle(panel.body[1][0:26], color=ERR_C, buff=0.06, stroke_width=3)
            self.play(Create(hl), run_time=0.6)
            lab = serif("the state, not a county", 26, ERR_C).next_to(panel, DOWN, buff=0.3)
            self.play(FadeIn(lab), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 6 ---------------------------------------------------------------- "mom mouth" on the intake side
        with self.voiceover(SAY[5]) as vo:
            self.clear(keep=[tr])
            head = VGroup(sans("INTAKE SIDE", 22, S.GREY), mono("voice/intake/questions.py:118-123", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.3).move_to([0, 2.6, 0])
            self.play(FadeIn(head), run_time=0.4)
            vo.wait_until("The caller says")
            said = VGroup(sans("CALLER", 20, NOTE_C), speech("“mom mouth”")).arrange(DOWN, buff=0.08,
                                                                                   aligned_edge=LEFT)
            said.move_to([-5.0, 1.2, 0])
            self.play(FadeIn(said, shift=RIGHT * 0.3), run_time=0.6)
            vo.wait_until("A helper suggests")
            helper = tag_box("function", "possible_county", "voice/counties.py:33-37", WEB_C, width=3.4,
                             name_size=24).move_to([-0.6, 1.2, 0])
            a1 = Arrow(said.get_right(), helper.frame.get_left(), buff=0.12, color=S.GREY, stroke_width=3,
                       tip_length=0.14)
            guess = speech("Monmouth?", QUESTION_C, dashed=True).move_to([3.6, 1.2, 0])
            a2 = Arrow(helper.frame.get_right(), guess.get_left(), buff=0.12, color=S.GREY, stroke_width=3,
                       tip_length=0.14)
            self.play(GrowArrow(a1), FadeIn(helper), run_time=0.6)
            self.play(GrowArrow(a2), FadeIn(guess), run_time=0.6)
            vo.wait_until("but the answer is a question")
            res = note_card("{'field': 'county', 'ask': 'Did you mean Monmouth County?', …}", size=20)
            res.move_to([0, -0.6, 0])
            cl = corner_label(SCRATCH).next_to(res, DOWN, buff=0.08).align_to(res, RIGHT)
            self.play(FadeIn(res, shift=UP * 0.2), FadeIn(cl), run_time=0.7)
            vo.wait_until("A phonetic guess")
            not_yet = serif("not a county yet", 22, ERR_C).next_to(guess, DOWN, buff=0.1)
            self.play(FadeIn(not_yet), run_time=0.4)
            yes = VGroup(sans("CALLER", 20, NOTE_C), speech("“Yes, Monmouth.”")).arrange(DOWN, buff=0.08,
                                                                                         aligned_edge=LEFT)
            yes.move_to([-3.8, -2.3, 0])
            vo.wait_until("never an accepted")
            solid = speech("Monmouth", QUESTION_C).move_to(guess)
            ok = serif("confirmed", 22, S.GREEN).next_to(guess, DOWN, buff=0.1)
            st = stamp("10-16", "Marco", "ported county hints").move_to([3.4, -2.3, 0])
            self.play(FadeIn(yes, shift=RIGHT * 0.3), FadeIn(st), run_time=0.6)
            vo.wait_until("until the caller confirms")
            self.play(Transform(guess, solid), FadeOut(not_yet), FadeIn(ok), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.wait(1.2)

        # 7 ---------------------------------------------------------------- shared with evaluation
        with self.voiceover(SAY[6]) as vo:
            self.clear(keep=[tr])
            fn2 = tag_box("function", "build_lookup_query", "voice/knowledge/retrieval.py:42-44", WEB_C, width=5.0,
                          name_size=26).move_to([2.2, 0.6, 0])
            v = chip("voice tool", WEB_C, size=24, fill=0.12).move_to([-4.2, 1.6, 0])
            e = chip("evaluation/", S.GREY, size=24, fill=0.08).move_to([-4.2, -0.4, 0])
            self.play(FadeIn(fn2), FadeIn(v), run_time=0.6)
            av = Arrow(v.get_right(), fn2.frame.get_left() + UP * 0.3, buff=0.1, color=WEB_C, stroke_width=3,
                       tip_length=0.16)
            self.play(GrowArrow(av), run_time=0.5)
            vo.wait_until("was pulled out")
            st = chip("11-06 · pulled out so evaluation sends the same query", S.GREY, size=22, mono_font=False,
                      fill=0.08).move_to([0, 2.65, 0])
            self.play(FadeIn(st, scale=1.2), run_time=0.5)
            vo.wait_until("so that the evaluation")
            ae = Arrow(e.get_right(), fn2.frame.get_left() + DOWN * 0.3, buff=0.1, color=S.GREY, stroke_width=3,
                       tip_length=0.16)
            self.play(FadeIn(e), GrowArrow(ae), run_time=0.7)
            tok_v = Dot(v.get_right(), radius=0.09, color=QUESTION_C)
            tok_e = Dot(e.get_right(), radius=0.09, color=QUESTION_C)
            self.play(MoveAlongPath(tok_v, Line(v.get_right(), fn2.frame.get_left() + UP * 0.3)),
                      MoveAlongPath(tok_e, Line(e.get_right(), fn2.frame.get_left() + DOWN * 0.3)), run_time=1.0)
            self.play(FadeOut(tok_v), FadeOut(tok_e), Indicate(fn2.frame, color=QUESTION_C), run_time=0.6)
            vo.wait_until("Test queries")
            card = answer_card("test queries = production queries", width=8.0, size=32,
                               color=QUESTION_C).move_to([0, -2.2, 0])
            self.play(FadeIn(card, shift=UP * 0.2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
