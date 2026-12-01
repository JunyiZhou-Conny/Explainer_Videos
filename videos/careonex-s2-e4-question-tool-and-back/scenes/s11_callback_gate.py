"""S11 · The callback gate (V-E4e, IntakeFunnel).

1. Tracker switches to save_intake · gate · file. A scale: wrong figure (fixable) vs wrong phone (nobody calls).
2. Six DASHED question boxes in INTAKE_ORDER (suggested) over a SOLID save gate (enforced). Course chip L7 13:51.
3. The model's arguments fly at a WHITE gate "did the caller say it?"; the transcript scroll says "It's for my mom."
4. relationship: "daughter" bounces; ponder P4 (8 s).
5. Answer; docstring; test; the scroll gains "I'm her daughter." and the arrow passes.
6. The other fields drift in as given (voice_session.py:175).
7. save_intake too early -> missing_field; all answers -> confirmation_required (MEASURED, checks/intake_gate.py).
8. The phone gate (fail-closed): ten slots; a last-four readback lights four -> refused; an unrelated yes -> refused.
9. The full readback + "Yes, that's correct." -> ten slots, the green lamp. Course chip L6 26:17.
10. A GREEN JSON file drops into ./data/intakes/ under open(…, "x"); a second save bounces: already_saved.
11. The page's saved line; "What I've shared"; .gitignore chip; nothing to staff / database / AWS.
12. PURPLE INFERRED caveat: the readback check reads speculative text.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CALLER, CARD_C, ERR_C, GUESS, INTAKE_ORDER, INTAKE_TRACKER, LINE_C, NARRATION, NOTE_C,
                    QUESTION_C, WEB_C, answer_card, chip, inferred, measured, mono, sans, serif, source_tag, stamp,
                    TRACKER_STOPS)

SAY = NARRATION["S11"]

def tracker(active=None, stops=None):
    """The episode tracker in tight serif chips (labels >= 20 pt), inside the safe area (as in S06)."""
    chips = []
    for i, name in enumerate(stops or TRACKER_STOPS):
        on = i == active
        t = serif(name, 20)
        bg = RoundedRectangle(width=t.width + 0.2, height=t.height + 0.2, corner_radius=0.1,
                              stroke_color=LINE_C if on else S.GREY_DARK, stroke_width=2)
        bg.set_fill(LINE_C if on else S.GREY_DARK, 0.35 if on else 0.08)
        t.move_to(bg)
        chips.append(VGroup(bg, t))
    row = VGroup(*chips).arrange(RIGHT, buff=0.08)
    row.move_to([0, 3.6 - 0.05 - row.height / 2, 0])
    return row



def qbox(label, width=3.0, height=0.5, color=S.GREY, dashed=True):
    r = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=color, stroke_width=2)
    r.set_fill(color, 0.05)
    t = serif(label, 22).move_to(r)
    frame = DashedVMobject(r, num_dashes=30) if dashed else r
    g = VGroup(frame, t)
    g.frame, g.label, g.rect = frame, t, r
    return g


def mono_note(lines, color=NOTE_C, size=20, fill=0.0):
    rows = VGroup(*[mono(s, size, S.WHITE) for s in lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    bg = RoundedRectangle(width=rows.width + 0.3, height=rows.height + 0.24, corner_radius=0.08,
                          stroke_color=color, stroke_width=2).set_fill(color if fill else S.BG, fill or 0.95)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def scroll_panel(width=4.2, height=4.2, title="transcript · synthetic call"):
    bg = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=S.GREY_DARK,
                          stroke_width=2).set_fill(S.GREY_DARKER, 0.9)
    t = sans(title, 20, S.GREY).next_to(bg, UP, buff=0.06).align_to(bg, LEFT)
    g = VGroup(bg, t)
    g.bg = bg
    return g


def turn(who, text, size=22):
    c = QUESTION_C if who == "caller" else S.GREY
    w = sans(who, 20, c)
    t = serif(text, size)
    return VGroup(w, t).arrange(RIGHT, buff=0.15)


def digit_slots(n=10, w=0.5, h=0.66, gap=0.08):
    slots = VGroup()
    for k in range(n):
        r = RoundedRectangle(width=w, height=h, corner_radius=0.06, stroke_color=S.GREY, stroke_width=2)
        r.set_fill(S.BG, 0.9)
        slots.add(r)
    slots.arrange(RIGHT, buff=gap)
    # dashes between groups 3-3-4
    for k in range(3, n):
        slots[k].shift(RIGHT * 0.18)
    for k in range(6, n):
        slots[k].shift(RIGHT * 0.18)
    slots.center()
    return slots


def lamp(color=S.GREY, radius=0.24):
    c = Circle(radius=radius, stroke_color=S.GREY, stroke_width=2).set_fill(color, 0.25)
    return c


def folder(label="./data/intakes/", width=4.2, height=1.6):
    body = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=CARD_C,
                            stroke_width=2.5).set_fill(CARD_C, 0.06)
    tab = RoundedRectangle(width=1.4, height=0.34, corner_radius=0.08, stroke_color=CARD_C,
                           stroke_width=2.5).set_fill(CARD_C, 0.06)
    tab.next_to(body, UP, buff=-0.08).align_to(body, LEFT).shift(RIGHT * 0.2)
    lab = mono(label, 22, CARD_C).next_to(body, DOWN, buff=0.1)
    g = VGroup(tab, body, lab)
    g.body = body
    return g


def file_card(name="<created_at>-<intake_id>.json", color=CARD_C):
    t = mono(name, 20, S.WHITE)
    w, h, f = t.width + 0.4, 0.62, 0.16
    page = Polygon([-w / 2, h / 2, 0], [w / 2 - f, h / 2, 0], [w / 2, h / 2 - f, 0], [w / 2, -h / 2, 0],
                   [-w / 2, -h / 2, 0], stroke_color=color, stroke_width=2).set_fill(color, 0.2)
    t.move_to(page)
    return VGroup(page, t)


def padlock(color=NOTE_C):
    body = RoundedRectangle(width=0.42, height=0.34, corner_radius=0.05, stroke_color=color,
                            stroke_width=2).set_fill(color, 0.3)
    shackle = Arc(radius=0.14, start_angle=0, angle=PI, color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=0)
    return VGroup(body, shackle)


class IntakeFunnel(VoiceScene):
    def clear(self, keep=(), run_time: float = 0.6):
        old = [m for m in self.mobjects if m not in keep]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=run_time)

    def construct(self):
        tr = tracker(1, stops=INTAKE_TRACKER)

        # 1 ---------------------------------------------------------------- the stakes flip: a scale
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(tr), run_time=0.5)
            ttl = serif("the callback request", 30).move_to([0, 2.4, 0])
            self.play(FadeIn(ttl), run_time=0.5)
            vo.wait_until("the stakes flip")
            pivot = Triangle(color=S.GREY, fill_opacity=0.4).scale(0.35).move_to([0, -1.75, 0])
            post = Line([0, -1.45, 0], [0, 0.6, 0], color=S.GREY, stroke_width=4)
            beam = Line([-3.6, 0.6, 0], [3.6, 0.6, 0], color=S.WHITE, stroke_width=5)
            pl = VGroup(serif("wrong figure", 24), serif("→ corrected on a callback", 22, S.GREY)).arrange(
                DOWN, buff=0.06)
            pr = VGroup(serif("wrong phone number", 24, ERR_C), serif("→ nobody ever calls", 22, ERR_C)).arrange(
                DOWN, buff=0.06)
            panl = VGroup(Line(LEFT * 1.6, RIGHT * 1.6, color=S.WHITE, stroke_width=4), pl)
            pl.next_to(panl[0], DOWN, buff=0.1)
            panr = VGroup(Line(LEFT * 1.6, RIGHT * 1.6, color=S.WHITE, stroke_width=4), pr)
            pr.next_to(panr[0], DOWN, buff=0.1)
            panl.move_to(beam.get_left() + DOWN * 0.6 + RIGHT * 0.2)
            panr.move_to(beam.get_right() + DOWN * 0.6 + LEFT * 0.2)
            panl.shift(DOWN * (panl[0].get_y() - (beam.get_y() - 0.9)))
            panr.shift(DOWN * (panr[0].get_y() - (beam.get_y() - 0.9)))
            strl = Line(beam.get_left() + RIGHT * 0.2, panl[0].get_center(), color=S.GREY, stroke_width=2)
            strr = Line(beam.get_right() + LEFT * 0.2, panr[0].get_center(), color=S.GREY, stroke_width=2)
            self.play(FadeIn(pivot), Create(post), Create(beam), run_time=0.6)
            vo.wait_until("A wrong figure")
            self.play(FadeIn(panl), Create(strl), run_time=0.6)
            vo.wait_until("A wrong phone number")
            self.play(FadeIn(panr), Create(strr), run_time=0.6)
            # tilt: the right side drops
            ang = -0.12
            left_end = beam.get_left()
            right_end = beam.get_right()
            c = beam.get_center()
            def rot(p):
                v = p - c
                return c + np.array([v[0] * np.cos(ang) - v[1] * np.sin(ang), v[0] * np.sin(ang) + v[1] * np.cos(ang), 0])
            nl, nr = rot(left_end + RIGHT * 0.2), rot(right_end + LEFT * 0.2)
            dl = nl - (left_end + RIGHT * 0.2)
            dr = nr - (right_end + LEFT * 0.2)
            self.play(Rotate(beam, ang, about_point=c), panl.animate.shift(dl), panr.animate.shift(dr),
                      strl.animate.shift(dl), strr.animate.shift(dr), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 2 ---------------------------------------------------------------- suggested vs enforced
        with self.voiceover(SAY[1]) as vo:
            self.clear(keep=[tr])
            boxes = VGroup(*[qbox(f) for f in INTAKE_ORDER]).arrange(DOWN, buff=0.14).move_to([-4.4, 0.75, 0])
            arrows = VGroup(*[Arrow(boxes[i].get_bottom(), boxes[i + 1].get_top(), buff=0.02, color=S.GREY,
                                    stroke_width=2, tip_length=0.1, max_tip_length_to_length_ratio=0.5)
                              for i in range(5)])
            sug = VGroup(serif("Suggested to Nova:", 26, QUESTION_C), serif("the next question", 24),
                         mono("intake_next_question", 20, S.GREY)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            sug.move_to([1.6, 1.5, 0]).align_to([-1.9, 0, 0], LEFT)
            vo.wait_until("Suggested to Nova")
            self.play(FadeIn(sug), run_time=0.5)
            names = ["Kind of help", "county,", "relationship,", "start time,", "name,", "and phone"]
            for b, nm in zip(boxes, names):
                vo.wait_until(nm)
                self.play(FadeIn(b, shift=DOWN * 0.1), run_time=0.3)
                self.play(b.frame.animate.set_color(QUESTION_C), run_time=0.15)
                self.play(b.frame.animate.set_color(S.GREY), run_time=0.15)
            self.play(FadeIn(arrows), run_time=0.3)
            vo.wait_until("Nova may follow")
            src = mono("intake/questions.py:26-33", 20, S.GREY).next_to(sug, DOWN, buff=0.15).align_to(sug, LEFT)
            p1, p2 = boxes[1].get_center(), boxes[2].get_center()
            self.play(boxes[1].animate.move_to(p2), boxes[2].animate.move_to(p1), FadeIn(src), run_time=0.7)
            self.play(boxes[1].animate.move_to(p1), boxes[2].animate.move_to(p2), run_time=0.7)
            vo.wait_until("Enforced by code")
            gate = RoundedRectangle(width=4.4, height=0.75, corner_radius=0.1, stroke_color=NOTE_C, stroke_width=4)
            gate.set_fill(NOTE_C, 0.12).move_to([-4.2, -2.55, 0])
            gl = mono("save gate", 24, S.WHITE).move_to(gate)
            enf_rows = [serif("Enforced by code:", 26, NOTE_C), serif("what counts as a fact", 24),
                        serif("nothing saved until every field and the readback pass", 22),
                        serif("one file, never overwritten", 24)]
            enf = VGroup(*enf_rows).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            enf.move_to([1.6, -1.6, 0]).align_to([-1.9, 0, 0], LEFT)
            ga = Arrow(boxes[-1].get_bottom(), gate.get_top(), buff=0.05, color=S.GREY, stroke_width=2,
                       tip_length=0.12)
            self.play(FadeIn(gate), FadeIn(gl), GrowArrow(ga), FadeIn(enf_rows[0]), run_time=0.6)
            for k, a in zip(range(1, 4), ["what counts as a fact", "nothing saved", "and one file"]):
                vo.wait_until(a)
                self.play(FadeIn(enf_rows[k], shift=RIGHT * 0.15), Indicate(gate, color=NOTE_C, scale_factor=1.03),
                          run_time=0.5)
            course = chip("AC215 L7 13:51 · rails, not suggestions", S.GREY, size=20, mono_font=False, fill=0.05)
            course.move_to([3.3, -3.2, 0])
            self.play(FadeIn(course), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 3 ---------------------------------------------------------------- the model's arguments vs the transcript
        with self.voiceover(SAY[2]) as vo:
            self.clear(keep=[tr])
            sc = scroll_panel(width=4.4, height=4.6).move_to([4.3, -0.3, 0])
            t1 = turn("agent", "Who is the care for?").move_to(sc.bg.get_top() + DOWN * 0.45)
            t1.align_to(sc.bg, LEFT).shift(RIGHT * 0.2)
            t2 = turn("caller", "It's for my mom.").next_to(t1, DOWN, buff=0.25, aligned_edge=LEFT)
            gate_bar = Rectangle(width=0.22, height=3.8, stroke_width=0).set_fill(NOTE_C, 0.9).move_to([-0.6, -0.3, 0])
            gate_l = VGroup(serif("did the caller", 22), serif("say it?", 22)).arrange(DOWN, buff=0.04)
            gate_l.next_to(gate_bar, UP, buff=0.1)
            eref = mono("evidence.py:11-52", 20, S.GREY).next_to(gate_bar, DOWN, buff=0.1)
            chk = DashedLine(gate_bar.get_right() + RIGHT * 0.05, sc.bg.get_left() + LEFT * 0.05, color=S.GREY,
                             stroke_width=2).shift(UP * 0.9)
            self.play(FadeIn(sc), FadeIn(t1), FadeIn(gate_bar), FadeIn(gate_l), FadeIn(eref), Create(chk),
                      run_time=0.8)
            args = [('relationship: "daughter"', "Three details"), ('timeline: "now"', "start time"),
                    ('caller_name: "Ann"', "and name")]
            chips = []
            ys = [0.9, -0.2, -1.3]
            for (a, anc), y in zip(args, ys):
                vo.wait_until(anc)
                c = chip(a, QUESTION_C, size=20, fill=0.1).move_to([-4.2, y, 0])
                arr = DashedLine(c.get_right() + RIGHT * 0.1, [gate_bar.get_left()[0] - 0.1, y, 0], color=QUESTION_C,
                                 stroke_width=3)
                self.play(FadeIn(c, shift=RIGHT * 0.2), Create(arr), run_time=0.5)
                chips.append(VGroup(c, arr))
            ml = sans("the model's arguments", 20, S.GREY).next_to(chips[0], UP, buff=0.2).align_to(chips[0], LEFT)
            self.play(FadeIn(ml), run_time=0.3)
            vo.wait_until("when the caller has only said")
            self.play(FadeIn(t2, shift=UP * 0.1), run_time=0.5)
            self.play(Indicate(t2[1], color=QUESTION_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 4 ---------------------------------------------------------------- bounce + ponder P4
        with self.voiceover(SAY[3]) as vo:
            dot = Dot(radius=0.11, color=QUESTION_C).move_to(chips[0][0].get_right())
            gx = gate_bar.get_left()[0] - 0.12
            self.play(FadeIn(dot), run_time=0.2)
            self.play(dot.animate.move_to([gx, ys[0], 0]), run_time=0.6, rate_func=rate_functions.ease_in_quad)
            self.play(Flash([gx, ys[0], 0], color=ERR_C, flash_radius=0.3),
                      dot.animate.move_to([gx - 1.6, ys[0] - 0.3, 0]).set_color(ERR_C), run_time=0.6)
            self.play(FadeOut(dot), chips[0][0].animate.set_opacity(0.5), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.1))
        dim = Rectangle(width=14.4, height=8.2, stroke_width=0).set_fill(S.BG, 0.82)   # dim the stage under the card
        self.play(FadeIn(dim), run_time=0.4)
        card = pause_and_ponder(self, "The model passes relationship: daughter.\nWhy is it dropped?", seconds=8)

        # 5 ---------------------------------------------------------------- answer; the scroll gains the line
        with self.voiceover(SAY[4]) as vo:
            ans = answer_card("The caller never said it.", width=4.6, size=24).move_to([-4.2, 2.45, 0])
            self.play(FadeOut(card), FadeOut(dim), FadeIn(ans), chips[1].animate.set_opacity(0.35),
                      chips[2].animate.set_opacity(0.35), run_time=0.7)
            vo.wait_until("My mom tells us")
            doc = VGroup(mono('"Do not store a role inferred from', 20, S.GREY),
                         mono(" 'my mother' or 'my father'\"", 20, S.GREY),
                         mono("test_my_mom_does_not_prove_daughter", 20, S.WHITE)).arrange(DOWN, buff=0.06,
                                                                                         aligned_edge=LEFT)
            doc.move_to([-3.6, -3.0, 0]).align_to([-6.4, 0, 0], LEFT)
            self.play(FadeIn(doc), Indicate(t2[1], color=QUESTION_C), run_time=0.8)
            vo.wait_until("The model's arguments are not")
            self.play(Circumscribe(chips[0][0], color=ERR_C), run_time=0.8)
            vo.wait_until("Only when the transcript")
            t3 = turn("agent", "How are you related?").next_to(t2, DOWN, buff=0.25, aligned_edge=LEFT)
            t4 = turn("caller", "I'm her daughter.").next_to(t3, DOWN, buff=0.25, aligned_edge=LEFT)
            self.play(FadeIn(t3), run_time=0.4)
            vo.wait_until("I'm her daughter")
            self.play(FadeIn(t4, shift=UP * 0.1), run_time=0.5)
            solid = Line(chips[0][0].get_right() + RIGHT * 0.1, [gate_bar.get_left()[0] - 0.1, ys[0], 0],
                         color=QUESTION_C, stroke_width=4)
            self.play(chips[0][0].animate.set_opacity(1), ReplacementTransform(chips[0][1], solid), run_time=0.5)
            dot = Dot(radius=0.11, color=CARD_C).move_to(chips[0][0].get_right())
            kept = chip("relationship: daughter ✓", CARD_C, size=20, fill=0.12)
            kept.move_to([0.0, ys[0] + 1.5, 0])
            self.play(MoveAlongPath(dot, VMobject().set_points_as_corners(
                [dot.get_center(), [0.3, ys[0], 0], [0.6, ys[0] + 0.4, 0]])), run_time=0.9, rate_func=linear)
            self.play(FadeOut(dot), Indicate(t4[1], color=CARD_C), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 6 ---------------------------------------------------------------- the others: taken as given
        with self.voiceover(SAY[5]) as vo:
            self.clear(keep=[tr])
            bin_ = RoundedRectangle(width=5.6, height=3.4, corner_radius=0.12, stroke_color=WEB_C,
                                    stroke_width=2.5).set_fill(WEB_C, 0.05).move_to([2.6, -0.4, 0])
            bl = sans("kept by the session", 22, WEB_C).next_to(bin_, UP, buff=0.08).align_to(bin_, LEFT)
            rel = chip("relationship ✓ checked", CARD_C, size=20, fill=0.12)
            rel.move_to(bin_.get_top() + DOWN * 0.45)
            self.play(FadeIn(bin_), FadeIn(bl), FadeIn(rel), run_time=0.6)
            fields = ["county", "kind_of_help", "age", "hours", "payer", "language", "notes"]
            anchors = ["county", "kind of help", "age", "hours", "payer", "language", "notes"]
            srcs = VGroup(*[chip(f, S.GREY, size=20, fill=0.08) for f in fields]).arrange(DOWN, buff=0.1)
            srcs.move_to([-4.6, -0.4, 0])
            ml = sans("from the model", 20, S.GREY).next_to(srcs, UP, buff=0.12)
            self.play(FadeIn(ml), run_time=0.3)
            spots = []
            for k in range(7):
                col, row = k % 3, k // 3
                spots.append(bin_.get_center() + np.array([-1.8 + 1.8 * col, 0.25 - 0.6 * row, 0]))
            for c, a, sp in zip(srcs, anchors, spots):
                vo.wait_until(a)
                c.move_to(srcs[0].get_center() * 0 + c.get_center())
                self.play(FadeIn(c), run_time=0.15)
                self.play(c.animate.move_to(sp), run_time=0.45)
            vo.wait_until("are taken")
            given = VGroup(serif("taken as given: no transcript check", 22, S.GREY),
                           mono("voice_session.py:175", 20, S.GREY)).arrange(DOWN, buff=0.06)
            given.next_to(bin_, DOWN, buff=0.2)
            self.play(FadeIn(given), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 7 ---------------------------------------------------------------- save_intake refused twice
        with self.voiceover(SAY[6]) as vo:
            self.clear(keep=[tr])
            si = chip("save_intake", QUESTION_C, size=24, fill=0.12).move_to([-4.8, 1.8, 0])
            g = RoundedRectangle(width=2.6, height=0.9, corner_radius=0.1, stroke_color=NOTE_C, stroke_width=4)
            g.set_fill(NOTE_C, 0.1).move_to([0.6, 1.8, 0])
            gl = mono("save gate", 24).move_to(g)
            fold = folder(width=2.4, height=1.0).move_to([5.0, 2.0, 0])
            arr = Arrow(si.get_right(), g.get_left(), buff=0.1, color=S.GREY, stroke_width=3, tip_length=0.16)
            arr2 = DashedLine(g.get_right() + RIGHT * 0.1, fold.body.get_left() + LEFT * 0.1, color=S.GREY_DARK,
                              stroke_width=2)
            self.play(FadeIn(si), FadeIn(g), FadeIn(gl), GrowArrow(arr), FadeIn(fold), Create(arr2), run_time=0.8)
            tag = measured("checks/intake_gate.py").move_to([3.6, -3.1, 0])

            def attempt(reply_lines, y, color=ERR_C):
                d = Dot(radius=0.11, color=QUESTION_C).move_to(si.get_right())
                self.play(FadeIn(d), run_time=0.15)
                self.play(d.animate.move_to(g.get_left()), run_time=0.5)
                self.play(Flash(g.get_left(), color=ERR_C, flash_radius=0.3), d.animate.move_to([-1.2, y, 0]).set_color(ERR_C),
                          run_time=0.5)
                rep = mono_note(reply_lines, color=color).move_to([0, y, 0])
                self.play(FadeOut(d), FadeIn(rep, shift=DOWN * 0.1), run_time=0.5)
                return rep

            vo.wait_until("Called too early")
            r1 = attempt(["{'saved': False, 'missing_field': 'relationship', …}"], 0.3)
            self.play(FadeIn(tag), run_time=0.3)
            vo.wait_until("With every answer in")
            r2 = attempt(["{'saved': False, 'confirmation_required': True,",
                          " 'callback_phone': '2015550147', …}"], -1.35)
            self.play(Indicate(r2.rows[0], color=QUESTION_C, scale_factor=1.03), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 8 ---------------------------------------------------------------- the phone gate: fail closed
        with self.voiceover(SAY[7]) as vo:
            self.clear(keep=[tr])
            head = VGroup(serif("phone gate", 30), chip("Fail-closed", ERR_C, size=20, mono_font=False, fill=0.1),
                          mono("intake/confirmation.py", 20, S.GREY)).arrange(RIGHT, buff=0.3).move_to([0, 2.45, 0])
            slots = digit_slots().move_to([-0.5, 1.4, 0])
            lp = lamp().next_to(slots, RIGHT, buff=0.5)
            self.play(FadeIn(head), FadeIn(slots), FadeIn(lp), run_time=0.7)
            vo.wait_until("The assistant's last turn")
            rule1 = serif("assistant's last turn: all ten digits in a row + asks if correct", 22)
            rule2 = serif("caller's very next turn: a plain yes", 22)
            rules = VGroup(rule1, rule2).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([0, 0.3, 0])
            self.play(FadeIn(rule1), run_time=0.5)
            vo.wait_until("The caller's very next turn")
            self.play(FadeIn(rule2), run_time=0.5)
            vo.wait_until("A readback of the last four")
            a1 = VGroup(turn("agent", "… zero one four seven. Is that correct?"), turn("caller", "Yes.")).arrange(
                DOWN, buff=0.08, aligned_edge=LEFT).move_to([-1.6, -1.0, 0])
            self.play(FadeIn(a1), run_time=0.5)
            digs = CALLER["digits"]
            lit = VGroup()
            for k in range(6, 10):
                d = mono(digs[k], 26, QUESTION_C).move_to(slots[k])
                lit.add(d)
            self.play(LaggedStart(*[AnimationGroup(FadeIn(d), slots[k].animate.set_stroke(QUESTION_C))
                                    for d, k in zip(lit, range(6, 10))], lag_ratio=0.2), run_time=0.8)
            no1 = chip("refused", ERR_C, size=22, mono_font=False, fill=0.15).next_to(a1, RIGHT, buff=0.5)
            self.play(FadeIn(no1, scale=1.2), Flash(lp, color=ERR_C), run_time=0.5)
            vo.wait_until("And an unrelated yes")
            self.play(FadeOut(lit), *[slots[k].animate.set_stroke(S.GREY) for k in range(6, 10)], run_time=0.3)
            a2 = VGroup(turn("caller", "Yes.", ), serif("(to an earlier question)", 20, S.GREY)).arrange(
                RIGHT, buff=0.2).move_to([-1.6, -2.1, 0]).align_to(a1, LEFT)
            no2 = chip("refused", ERR_C, size=22, mono_font=False, fill=0.15).next_to(a2, RIGHT, buff=0.5)
            no2.align_to(no1, LEFT)
            self.play(FadeIn(a2), run_time=0.4)
            self.play(FadeIn(no2, scale=1.2), Flash(lp, color=ERR_C), run_time=0.5)
            tests = chip("11 + 6 tests on the gate", S.GREY, size=20, mono_font=False, fill=0.05).move_to([3.9, -3.1, 0])
            self.play(FadeIn(tests), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 9 ---------------------------------------------------------------- the full readback opens the gate
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(VGroup(a1, a2, no1, no2, tests)), run_time=0.4)
            f1 = turn("agent", "two zero one, five five five, zero one four seven.").move_to([0, -0.9, 0])
            f1b = serif("Is that callback number correct?", 22).next_to(f1, DOWN, buff=0.06).align_to(f1[1], LEFT)
            f2 = turn("caller", "Yes, that's correct.").next_to(f1b, DOWN, buff=0.2).align_to(f1, LEFT)
            groups = [(0, 3), (3, 6), (6, 10)]
            self.play(FadeIn(f1[0]), run_time=0.2)
            allds = VGroup()
            for (a, b), anc in zip(groups, ["Two oh one", "five five five", "oh one four seven"]):
                vo.wait_until(anc)
                ds = VGroup(*[mono(digs[k], 26, QUESTION_C).move_to(slots[k]) for k in range(a, b)])
                allds.add(*ds)
                if a == 0:
                    self.play(FadeIn(f1[1]), run_time=0.3)
                self.play(LaggedStart(*[FadeIn(d, scale=1.3) for d in ds], lag_ratio=0.2),
                          *[slots[k].animate.set_stroke(QUESTION_C) for k in range(a, b)], run_time=0.5)
            vo.wait_until("Is that callback")
            self.play(FadeIn(f1b), run_time=0.4)
            vo.wait_until("Yes, that's correct")
            self.play(FadeIn(f2), run_time=0.4)
            vo.wait_until("Now the gate opens")
            self.play(lp.animate.set_fill(CARD_C, 1).set_stroke(CARD_C), Flash(lp, color=CARD_C),
                      *[s.animate.set_stroke(CARD_C) for s in slots], run_time=0.6)
            course = chip("AC215 L6 26:17 · only a human says yes", S.GREY, size=20, mono_font=False, fill=0.05)
            course.move_to([3.3, -3.15, 0])
            self.play(FadeIn(course), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 10 --------------------------------------------------------------- one file, mode "x"
        with self.voiceover(SAY[9]) as vo:
            self.clear(keep=[tr])
            fo = folder(width=5.6, height=1.7).move_to([-3.5, -1.4, 0])
            self.play(FadeIn(fo), run_time=0.5)
            fc = file_card().move_to([-3.5, 2.3, 0])
            self.play(FadeIn(fc), run_time=0.3)
            self.play(fc.animate.move_to(fo.body.get_center() + UP * 0.1), run_time=0.8,
                      rate_func=rate_functions.ease_in_quad)
            vo.wait_until("It is opened in mode x")
            lk = padlock().next_to(fo.body, RIGHT, buff=0.4).shift(UP * 0.25)
            lkl = mono('open(…, "x")', 22).next_to(lk, RIGHT, buff=0.15)
            self.play(FadeIn(lk), FadeIn(lkl), run_time=0.5)
            vo.wait_until("create, and fail")
            mx = serif("create; fail if the file already exists", 22, S.GREY).next_to(VGroup(lk, lkl), DOWN, buff=0.2)
            mx.align_to(lk, LEFT)
            sref = mono("intake/store.py:41-56", 20, S.GREY).next_to(mx, DOWN, buff=0.1).align_to(mx, LEFT)
            self.play(FadeIn(mx), FadeIn(sref), run_time=0.5)
            vo.wait_until("If the model calls save twice")
            fc2 = file_card().move_to([-3.5, 2.3, 0])
            self.play(FadeIn(fc2), run_time=0.3)
            self.play(fc2.animate.move_to(fo.body.get_top() + UP * 0.45), run_time=0.6,
                      rate_func=rate_functions.ease_in_quad)
            self.play(Flash(fo.body.get_top(), color=ERR_C), fc2.animate.shift(UP * 1.0).set_opacity(0.35),
                      run_time=0.5)
            vo.wait_until("the second call gets")
            r = VGroup(mono("{'saved': True, 'already_saved': True, …}", 20),
                       mono("open(existing, 'x') → FileExistsError", 20, ERR_C)).arrange(DOWN, buff=0.08,
                                                                                       aligned_edge=LEFT)
            r.move_to([3.2, 1.5, 0]).align_to([-0.7, 0, 0], LEFT)
            self.play(FadeOut(fc2), FadeIn(r), run_time=0.5)
            stp = stamp("10-16", "Marco", 'port · gate and "x"').move_to([3.5, -3.15, 0])
            tg = measured().move_to([-4.8, -3.15, 0])
            self.play(FadeIn(stp), FadeIn(tg), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 11 --------------------------------------------------------------- just a local file
        with self.voiceover(SAY[10]) as vo:
            self.clear(keep=[tr])
            page_bg = RoundedRectangle(width=12.2, height=1.4, corner_radius=0.1, stroke_color=S.GREY_DARK,
                                       stroke_width=2).set_fill(S.GREY_DARKER, 0.9).move_to([0, 2.05, 0])
            pl1 = serif("✓ Callback request saved locally · Reference …", 24, CARD_C)
            pl2 = serif("No coordinator has been notified and no callback time is guaranteed.", 22)
            pls = VGroup(pl1, pl2).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(page_bg)
            ptl = sans("the page", 20, S.GREY).next_to(page_bg, UP, buff=0.05).align_to(page_bg, LEFT)
            fl = file_card().move_to([-3.7, -0.3, 0])
            fll = sans("a local file", 20, CARD_C).next_to(fl, DOWN, buff=0.1)
            self.play(FadeIn(fl), FadeIn(fll), run_time=0.5)
            vo.wait_until("Nothing goes to")
            dests = VGroup(*[chip(d, S.GREY, size=22, mono_font=False, fill=0.05) for d in ("staff", "a database", "AWS")])
            dests.arrange(DOWN, buff=0.25).move_to([0.6, -0.5, 0])
            ars = VGroup(*[DashedLine(fl.get_right() + RIGHT * 0.1, d.get_left() + LEFT * 0.1, color=S.GREY_DARK,
                                      stroke_width=2) for d in dests])
            xs = VGroup(*[Line(d.get_left(), d.get_right(), color=ERR_C, stroke_width=4) for d in dests])
            self.play(FadeIn(dests), Create(ars), run_time=0.6)
            self.play(Create(xs), run_time=0.5)
            vo.wait_until("and the tool tells")
            self.play(FadeIn(page_bg), FadeIn(ptl), FadeIn(pls), run_time=0.7)
            vo.wait_until("no coordinator")
            self.play(Indicate(pl2, color=QUESTION_C, scale_factor=1.02), run_time=0.8)
            inset = VGroup(sans("What I've shared", 20, S.GREY),
                           *[mono(k, 20) for k in ("caller_name", "kind_of_help", "county", "timeline")],
                           serif("never phone or relationship", 20, ERR_C)).arrange(DOWN, buff=0.08,
                                                                                    aligned_edge=LEFT)
            ib = SurroundingRectangle(inset, buff=0.15, color=S.GREY_DARK, corner_radius=0.08)
            ins = VGroup(ib, inset).move_to([4.6, -0.6, 0])
            gi = VGroup(mono(".gitignore", 20, S.GREY), serif("Voice intake records (caller PII)", 20, S.GREY)).arrange(
                RIGHT, buff=0.2).move_to([0, -3.15, 0])
            self.play(FadeIn(ins), FadeIn(gi), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 12 --------------------------------------------------------------- the honest caveat (INFERRED)
        with self.voiceover(SAY[11]) as vo:
            self.clear(keep=[tr])
            sc = scroll_panel(width=10.4, height=2.6, title="transcript · what Nova planned to say").move_to([0, 0.9, 0])
            pl_a = serif("two zero one, five five five, zero one four seven.", 22)
            pl_b = serif("Is that callback number correct?", 22)
            planned = VGroup(pl_a, pl_b).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            pt = VGroup(sans("agent", 20, S.GREY), planned).arrange(RIGHT, buff=0.15, aligned_edge=UP)
            pt.move_to(sc.bg.get_center() + UP * 0.4)
            self.play(FadeIn(sc), FadeIn(pt), run_time=0.6)
            spec = mono("nova_sonic/session.py:127 · speculative text", 20, S.GREY).next_to(sc.bg, DOWN, buff=0.12)
            self.play(FadeIn(spec), run_time=0.4)
            vo.wait_until("After an interruption")
            heard = Rectangle(width=pl_b.width + 0.2, height=pl_b.height + 0.15,
                              stroke_width=0).set_fill(S.BG, 0.7).move_to(pl_b)
            bi = turn("caller", "Wait, sorry —").next_to(pt, DOWN, buff=0.3).align_to(pt, LEFT)
            self.play(FadeIn(bi), FadeIn(heard), run_time=0.6)
            nh = serif("never fully heard", 22, GUESS).next_to(heard, RIGHT, buff=0.3)
            self.play(FadeIn(nh), run_time=0.4)
            vo.wait_until("it could credit")
            cr = chip("gate could still credit the readback", GUESS, size=22, mono_font=False, fill=0.1)
            cr.move_to([0, -1.6, 0])
            self.play(FadeIn(cr, shift=UP * 0.2), run_time=0.5)
            vo.wait_until("That's inferred")
            it = inferred("a live test settles it").move_to([0, -2.6, 0])
            self.play(FadeIn(it), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
        self.clear(run_time=0.6)
