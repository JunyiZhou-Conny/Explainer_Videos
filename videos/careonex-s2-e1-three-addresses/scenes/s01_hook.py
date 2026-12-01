"""S01 · Three addresses, one request (the hook).

1. Cold open: the JSON body (YELLOW).
2. V-A layout; trip A terminal -> localhost:8080 -> retrieve (stamp M2 10-04, READ IN CODE README.md:117).
3. Trip B: web's voice agent -> "?" -> retrieve:8080 (code chip compose:145, history chip).
4. Trip C: terminal -> AWS -> FARGATE TASK copy (stamp M3 11-11 -> 11-26, RED deleted stamp).
5. The failing fourth line: localhost:8080 from inside web, U-turn, RED "connection refused" (INFERRED).
6. Card "Same body. Same program. Three addresses work, one fails. Why?" with the four labels on the left.
7. Five words · two guards; rule chips; the journey tracker slides in.
No porter, phone book, padlock or load balancer yet (each is revealed in the scene that teaches it).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ADDRESSES, AWS_C_, BODY_JSON, CONTAINER_C, DOOR_C, ERR_C, ENVELOPE_C, LAPTOP_C, NARRATION,
                    QUESTION_C, aws_area, chip, LIB_C, tag_box, mark_ok, mark_bad, dim, deleted_stamp, door, envelope_glyph, fargate_task, inferred,
                    milestone, mono, retrieve_box, sans, serif, source_tag, terminal, tracker, web_box)

SAY = NARRATION["S01"]


def query_token() -> VGroup:
    """The YELLOW question token carrying a tiny envelope."""
    d = Circle(radius=0.17, stroke_width=0).set_fill(QUESTION_C, 1)
    e = envelope_glyph(width=0.2).move_to(d)
    return VGroup(d, e).set_z_index(6)


def address_label(text: str, color: str = DOOR_C, size: float = 22, bad: bool = False) -> VGroup:
    t = mono(text, size, color)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.22, corner_radius=0.08,
                          stroke_color=color, stroke_width=3 if bad else 2).set_fill(color, 0.12)
    bg.move_to(t)
    return VGroup(bg, t)


def web_simple(width: float = 4.4, height: float = 2.3) -> VGroup:
    """The BLUE web container with only its LIBRARY box 'voice agent' (S01 needs nothing else).
    Attributes: .outer (with .frame), .lib (tag_box)."""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=CONTAINER_C,
                             stroke_width=2.5).set_fill(CONTAINER_C, 0.06)
    head = VGroup(sans("CONTAINER", 20, CONTAINER_C), mono("web", 26)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    head.next_to(frame.get_corner(UL), DR, buff=0.15)
    lib = tag_box("library", "voice agent", None, LIB_C, width=2.5, fill=0.12)
    lib.next_to(frame.get_corner(DR), UL, buff=0.2)
    outer = VGroup(frame, head)
    outer.frame = frame
    g = VGroup(outer, lib)
    g.outer, g.lib = outer, lib
    return g


def ride(scene, mob, points, run_time=1.4):
    path = VMobject().set_points_as_corners([np.array(p) for p in points])
    mob.move_to(points[0])
    scene.play(MoveAlongPath(mob, path), run_time=run_time, rate_func=smooth)


class ThreeAddresses(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- cold open: the letter
        with self.voiceover(SAY[0]) as vo:
            body = VGroup(*[mono(s, 24, QUESTION_C) for s in BODY_JSON]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            frame = RoundedRectangle(width=body.width + 0.6, height=body.height + 0.5, corner_radius=0.12,
                                     stroke_color=QUESTION_C, stroke_width=2).set_fill(QUESTION_C, 0.06)
            letter = VGroup(frame, body)
            head = sans("ONE SMALL LETTER · THE BODY", 20, QUESTION_C).next_to(frame, UP, buff=0.2)
            self.play(FadeIn(head, shift=DOWN * 0.1), Create(frame), run_time=0.8)
            vo.wait_until("What is the income")
            self.play(AddTextLetterByLetter(body[0]), run_time=2.2)
            vo.wait_until("Send me the top")
            self.play(Write(body[1]), run_time=0.9)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- V-A layout and trip A
        lap = RoundedRectangle(width=8.5, height=5.5, corner_radius=0.2, stroke_color=LAPTOP_C, stroke_width=2.5)
        lap.move_to([-2.15, 0.05, 0])
        lap_lab = sans("YOUR MAC", 20, LAPTOP_C).next_to(lap.get_corner(UL), DR, buff=0.12)
        term = terminal(["you@mac:~$ curl ..."], title="terminal", size=20)
        term.move_to(lap.get_corner(UL) + np.array([1.75, -1.15, 0]))
        web = web_simple(width=4.4, height=2.3).move_to(lap.get_corner(DL) + np.array([2.4, 1.3, 0]))
        ret = retrieve_box(width=2.6, sub=None).move_to([0.45, 0.6, 0])
        d80 = door("8080", height=0.6).next_to(ret.frame, LEFT, buff=0.0)
        d80.num.next_to(d80.rect, DOWN, buff=0.05)
        aws = aws_area(width=3.9, height=5.5).move_to([4.5, 0.05, 0])
        far = fargate_task(width=3.0).move_to([4.5, -0.35, 0])
        far_door = door("8080", height=0.5).next_to(far.box.frame, LEFT, buff=0.0)
        layout = VGroup(lap, lap_lab, term, web, ret, d80, aws)

        def strip(*mobs):
            g = VGroup(*mobs).arrange(RIGHT, buff=0.25)
            g.move_to([0, -3.22, 0])
            if g.width > 12.8:
                g.scale_to_fit_width(12.8)
            return g

        with self.voiceover(SAY[1]) as vo:
            tok = query_token().move_to([-6.0, 3.22, 0])
            self.play(FadeOut(head), ReplacementTransform(letter, tok), run_time=1.0)
            self.play(FadeIn(layout, lag_ratio=0.05), run_time=1.4)
            vo.wait_until("it goes to localhost")
            labA = address_label(ADDRESSES["A"])
            barA = strip(labA, source_tag("code", "README.md:117"), milestone("M2 · 10-04"))
            self.play(FadeIn(barA, shift=UP * 0.15), run_time=0.7)
            start = term.get_right() + RIGHT * 0.05
            ride(self, tok, [tok.get_center(), start, [start[0] + 0.4, d80.get_center()[1], 0], d80.get_left()],
                 run_time=1.6)
            vo.wait_until("The retrieve program answers")
            self.play(tok.animate.move_to(ret.frame.get_center()), ret.frame.animate.set_fill(CONTAINER_C, 0.3),
                      run_time=0.6)
            self.play(ret.frame.animate.set_fill(CONTAINER_C, 0.06), run_time=0.4)
            trA = VMobject().set_points_as_corners([start, [start[0] + 0.4, d80.get_center()[1], 0], d80.get_left()])
            trA.set_fill(opacity=0).set_stroke(DOOR_C, 2, opacity=0.35)
            self.add(trA)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- trip B from web
        with self.voiceover(SAY[2]) as vo:
            labB = address_label(ADDRESSES["B"])
            code = source_tag("code", "docker-compose.yml:145")
            barB = strip(labB, code)
            self.play(FadeOut(barA, shift=DOWN * 0.15), FadeOut(tok), run_time=0.4)
            self.play(FadeIn(barB, shift=UP * 0.15), run_time=0.7)
            tokB = query_token().move_to(web.lib.get_center())
            self.play(FadeIn(tokB, scale=0.5), web.lib.frame.animate.set_fill(CONTAINER_C, 0.3), run_time=0.5)
            vo.wait_until("to a different address")
            q = mono("?", 36, DOOR_C).move_to([-1.2, -0.85, 0])
            qc = Circle(radius=0.3, stroke_color=DOOR_C, stroke_width=2).move_to(q)
            self.play(FadeIn(VGroup(qc, q), scale=0.6), run_time=0.5)
            ride(self, tokB, [tokB.get_center(), web.lib.get_top() + UP * 0.05, q.get_center(),
                              d80.get_bottom() + DOWN * 0.05], run_time=1.8)
            hist = chip("retrieve:8080 since 10-04 (voice container) · from web since 10-19", LAPTOP_C, size=20,
                        mono_font=False, fill=0.06)
            hist.next_to(lap, UP, buff=0.1).align_to(lap, LEFT)
            self.play(FadeIn(hist), run_time=0.5)
            vo.wait_until("The same program answers")
            self.play(tokB.animate.move_to(ret.frame.get_center()), ret.frame.animate.set_fill(CONTAINER_C, 0.3),
                      run_time=0.6)
            self.play(ret.frame.animate.set_fill(CONTAINER_C, 0.06), run_time=0.4)
            trB = VMobject(color=DOOR_C, stroke_width=2).set_points_as_corners(
                [web.lib.get_top(), q.get_center(), d80.get_bottom()]).set_fill(opacity=0).set_stroke(DOOR_C, 2, opacity=0.35)
            self.add(trB)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- trip C to the cloud copy
        with self.voiceover(SAY[3]) as vo:
            labC = address_label(ADDRESSES["C"])
            key = chip("x-api-key: <API_KEY>", ENVELOPE_C, size=20, fill=0.08)
            barC = strip(labC, key)
            self.play(FadeOut(barB, shift=DOWN * 0.15), FadeOut(tokB), FadeOut(hist), run_time=0.4)
            self.play(FadeIn(barC, shift=UP * 0.15), FadeIn(far), FadeIn(far_door), run_time=0.8)
            tokC = query_token().move_to(term.get_right())
            self.play(FadeIn(tokC, scale=0.5), run_time=0.3)
            ptsC = [term.get_right(), term.get_right() + np.array([0.3, 0.75, 0]), [3.15, 2.35, 0],
                    [3.15, far_door.get_center()[1], 0], far_door.get_left()]
            ride(self, tokC, ptsC, run_time=2.2)
            self.play(tokC.animate.move_to(far.box.frame.get_center()),
                      far.box.frame.animate.set_fill(CONTAINER_C, 0.3), run_time=0.6)
            trC = VMobject().set_points_as_corners(ptsC).set_fill(opacity=0).set_stroke(DOOR_C, 2, opacity=0.35)
            self.add(trC)
            vo.wait_until("Again retrieve answered")
            self.play(far.box.frame.animate.set_fill(CONTAINER_C, 0.06), run_time=0.4)
            m3 = milestone("M3 · 11-11 → 11-26", dashed=True).next_to(far.outline, DOWN, buff=0.45)
            self.play(FadeIn(m3), run_time=0.5)
            vo.wait_until("That service was deleted")
            dele = deleted_stamp().move_to(far.outline.get_bottom()).rotate(0.08)
            self.play(FadeIn(dele, scale=1.6), run_time=0.5)
            dim(far.box, 0.45)
            vo.wait_until("so its address")
            ph = chip("<SERVICE_URL> = placeholder", LAPTOP_C, size=20, fill=0.06).move_to(key).align_to(key, LEFT)
            self.play(FadeOut(key, shift=UP * 0.1), FadeIn(ph, shift=UP * 0.1), run_time=0.5)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- the failing fourth line
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(barC, shift=DOWN * 0.15), FadeOut(tokC), FadeOut(ph), run_time=0.4)
            vo.wait_until("Send the first address")
            labD = address_label(ADDRESSES["D"], color=ERR_C, bad=True)
            frm = serif("from inside web", 24, ERR_C)
            barD = strip(labD, frm, inferred("until capture L1b"))
            self.play(FadeIn(barD, shift=UP * 0.15), run_time=0.6)
            tokD = query_token().move_to(web.lib.get_center())
            self.play(FadeIn(tokD, scale=0.5), run_time=0.3)
            # a tiny U-turn inside web, toward a door that is not there
            ghost = DashedVMobject(RoundedRectangle(width=0.36, height=0.5, corner_radius=0.05, stroke_color=ERR_C,
                                                    stroke_width=2), num_dashes=12)
            ghost.move_to(web.outer.frame.get_right() + LEFT * 0.35 + UP * 0.55)
            loop = ArcBetweenPoints(web.lib.get_top() + UP * 0.02, ghost.get_left() + LEFT * 0.05, angle=-PI * 0.9)
            tokD.move_to(loop.get_start())
            self.play(MoveAlongPath(tokD, loop), FadeIn(ghost), run_time=1.0)
            vo.wait_until("Connection refused")
            bang = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(ERR_C, 6).scale(0.16).move_to(ghost)
            refused = status_label = mono("connection refused", 22, ERR_C)
            refused.next_to(web.outer.frame, UP, buff=0.12).align_to(web.outer.frame, LEFT)
            self.play(tokD.animate.shift(LEFT * 0.35).set_color(ERR_C), FadeIn(bang, scale=1.5),
                      FadeIn(refused, shift=UP * 0.1), web.outer.frame.animate.set_stroke(ERR_C), run_time=0.6)
            self.play(Wiggle(refused), run_time=0.7)
            self.wait(vo.remaining())

        # 6 ---------------------------------------------------------------- the puzzle card
        with self.voiceover(SAY[5]) as vo:
            labels = VGroup(*[address_label(ADDRESSES[k], color=ERR_C if k == "D" else DOOR_C, size=20, bad=k == "D")
                              for k in "ABCD"])
            nums = VGroup(*[mono(str(i + 1), 22, ERR_C if i == 3 else S.GREY) for i in range(4)])
            rows = VGroup(*[VGroup(n, lb).arrange(RIGHT, buff=0.2) for n, lb in zip(nums, labels)])
            rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(LEFT, buff=0.65)
            marks = VGroup(*[mark_ok(0.28) for _ in range(3)], mark_bad(0.24))
            for m, r in zip(marks, rows):
                m.next_to(r, RIGHT, buff=0.2)
            self.play(FadeOut(VGroup(layout, far, far_door, trA, trB, trC, m3, dele, tokD, q, qc, ghost, bang, refused,
                                     barD)), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.2), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in marks], lag_ratio=0.2), run_time=0.8)
            card_t = VGroup(serif("Same body. Same program.", 28, QUESTION_C),
                            serif("Three addresses work, one fails.", 28, QUESTION_C),
                            serif("Why?", 40, QUESTION_C)).arrange(DOWN, buff=0.22)
            card_bg = RoundedRectangle(width=card_t.width + 0.6, height=card_t.height + 0.6, corner_radius=0.14,
                                       stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.95)
            card = VGroup(card_bg, card_t)
            card.to_edge(RIGHT, buff=0.6).match_y(rows)
            vo.wait_until("Three addresses work")
            self.play(FadeIn(card, scale=0.95), run_time=0.8)
            vo.wait_until("By the end")
            hops = serif("by the end: name every hop on all four lines", 26, S.GREY).move_to([0, -2.4, 0])
            self.play(FadeIn(hops, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining())

        # 7 ---------------------------------------------------------------- five words · two guards
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(rows, marks, card, hops)), run_time=0.5)
            head = sans("FIVE WORDS · TWO GUARDS", 24, S.WHITE).move_to([0, 1.9, 0])
            words = VGroup(*[chip(w, DOOR_C, size=28, fill=0.2) for w in
                             ["process", "port", "request", "name", "connection"]]).arrange(RIGHT, buff=0.3)
            words.next_to(head, DOWN, buff=0.4)
            guards = VGroup(*[chip(w, ENVELOPE_C, size=28, fill=0.1) for w in ["fences", "seal"]]).arrange(RIGHT, buff=0.3)
            guards.next_to(words, DOWN, buff=0.4)
            self.play(FadeIn(head), run_time=0.4)
            vo.wait_until("process, port")
            self.play(LaggedStart(*[FadeIn(w, shift=UP * 0.15) for w in words], lag_ratio=0.35), run_time=2.2)
            vo.wait_until("And two guards")
            self.play(LaggedStart(*[FadeIn(g, shift=UP * 0.15) for g in guards], lag_ratio=0.4), run_time=1.0)
            vo.wait_until("This is the dictionary")
            dic = serif("the dictionary episode: later episodes use these words", 26, S.GREY).next_to(guards, DOWN, buff=0.35)
            self.play(FadeIn(dic), run_time=0.6)
            vo.wait_until("Everything you see today")
            rules = VGroup(chip("everything today: laptop · mock mode · no AWS · free", S.GREEN, size=20,
                                mono_font=False, fill=0.08),
                           chip("cloud address = placeholder · service deleted 11-26", LAPTOP_C, size=20,
                                mono_font=False, fill=0.06)).arrange(DOWN, buff=0.18).next_to(dic, DOWN, buff=0.35)
            self.play(FadeIn(rules, shift=UP * 0.1), run_time=0.7)
            trk = tracker().shift(DOWN * 0.26)
            self.play(FadeIn(trk, shift=DOWN * 0.3), run_time=0.8)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(head, words, guards, dic, rules, trk)), run_time=0.8)
