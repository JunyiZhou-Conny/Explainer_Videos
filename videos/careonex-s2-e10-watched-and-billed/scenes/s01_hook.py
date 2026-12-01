"""S01 · 200 OK, worse answer (PolitelyWrong).

1. Calendar ribbon, cursor on 11-12 with an "M3" stamp. Two identical retrieve boxes (dashed ORANGE Fargate outline,
   green /health lamp). The YELLOW question travels into both; each returns a WHITE 200 OK and three passage cards,
   the curated MLTSS card on top.
2. rerank_status "used" (left) vs "fallback" (right): on the right cards 2 and 3 swap into Bedrock's order, the MLTSS
   card keeps a GREY pin (retriever.py:562), a clock adds "+ ≈ 1 s" (design.md:501), PURPLE tag on the timing,
   caption "no program named → nothing pinned → the whole list in Bedrock's order", chip "see E4".
3. Three judges nod in turn (load balancer, ECS, 5xx counter); then app.py:91-99 with line 96 lit; course tag L18.
4. "Fail politely": headline card, the WHITE receipt "fell back: 1" (RED 1), born-on chip on Caroline's PINK lane.
5. Answered? · Answered well? · Trained well? Then the Part 1 tracker, with Part 2 faint under it.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CAROLINE_C, CONT_C, CURATED_CARD, ERR_C, GUESS_C, HOP_C, MONEY_C, NARRATION, OK_C,
                    QUESTION, QUESTION_C, TRACK_P2, aws_box, born_on, chip, course_tag, dashed_outline,
                    evidence_tag, headline_card, health_lamp, inferred, mark_ok, mono, p1_tracker, passage_card,
                    person, sans, see_chips, serif, stamp, status_badge, svc, text_panel, tracker)

SAY = NARRATION["S01"]


# ------------------------------------------------------------------ local helpers
def indent_fix(panel: VGroup, lines: list[str], size: float) -> VGroup:
    """text_panel's no-break-space indentation renders at zero width: shift each row by its indent."""
    cw = mono("x" * 20, size).width / 20
    for row, ln in zip(panel.rows, lines):
        n = len(ln) - len(ln.lstrip(" "))
        if n:
            row.shift(RIGHT * n * cw)
    need = max(r.get_right()[0] for r in panel.rows) + 0.25 - panel.bg.get_left()[0]
    if need > panel.bg.width:
        left = panel.bg.get_left()
        panel.bg.stretch_to_fit_width(need)
        panel.bg.move_to(left + RIGHT * need / 2)
    return panel


def task(x: float, y: float) -> VGroup:
    box = svc("retrieve", None, width=2.4, height=0.95)
    out = dashed_outline(box, AWS_BOX_C, buff=0.2)
    lab = sans("FARGATE TASK", 20, AWS_BOX_C).next_to(out, UP, buff=0.06).align_to(out, LEFT)
    lamp = health_lamp(True, size=20).next_to(out, RIGHT, buff=0.15)
    g = VGroup(out, box, lab, lamp)
    g.move_to([x, y, 0])
    g.box, g.outline, g.lamp = box, out, lamp
    return g


def ribbon() -> VGroup:
    y = -3.2
    days = ["11-10", "11-11", "11-12", "11-13", "11-14"]
    xs = np.linspace(-5.6, 5.6, len(days))
    g = VGroup(Line([-6.2, y, 0], [6.2, y, 0], color=S.GREY, stroke_width=2.5))
    for d, x in zip(days, xs):
        g.add(Line([x, y - 0.08, 0], [x, y + 0.08, 0], color=S.GREY, stroke_width=2))
        g.add(mono(d, 20, S.GREY).move_to([x, y - 0.3, 0]))
    utc = sans("UTC", 20, S.GREY).move_to([6.2, y + 0.25, 0])
    g.add(utc)
    g.xs = dict(zip(days, xs))
    g.y = y
    return g


def clock(radius: float = 0.32) -> VGroup:
    face = Circle(radius=radius, stroke_color=S.WHITE, stroke_width=2.5)
    h1 = Line(face.get_center(), face.get_center() + UP * radius * 0.7, color=S.WHITE, stroke_width=3)
    h2 = Line(face.get_center(), face.get_center() + RIGHT * radius * 0.5, color=S.WHITE, stroke_width=3)
    g = VGroup(face, h1, h2)
    g.hand = h1
    return g


def receipt() -> VGroup:
    paper = Rectangle(width=2.9, height=1.6, stroke_width=0).set_fill(S.WHITE, 0.95)
    zig = VGroup(*[Polygon([x, 0, 0], [x + 0.145, -0.12, 0], [x + 0.29, 0, 0], stroke_width=0)
                   .set_fill(S.WHITE, 0.95) for x in np.arange(-1.45, 1.44, 0.29)])
    zig.next_to(paper, DOWN, buff=0)
    head = sans("RETRIEVE · 11-12", 20, S.GREY_DARK)
    row = VGroup(mono("fell back:", 28, S.BG), mono("1", 40, ERR_C, weight=BOLD)).arrange(RIGHT, buff=0.2)
    body = VGroup(head, row).arrange(DOWN, buff=0.18).move_to(paper)
    g = VGroup(paper, zig, body)
    g.one = row[1]
    return g


class PolitelyWrong(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- same question, twice, 200 OK
        with self.voiceover(SAY[0]) as vo:
            rb = ribbon()
            cur = Triangle(color=HOP_C).set_fill(HOP_C, 1).scale(0.12).rotate(PI)
            cur.move_to([rb.xs["11-10"], rb.y + 0.28, 0])
            self.play(Create(rb[0]), FadeIn(VGroup(*rb[1:])), FadeIn(cur), run_time=0.9)
            self.play(cur.animate.move_to([rb.xs["11-12"], rb.y + 0.28, 0]), run_time=1.0)
            m3 = stamp("M3", HOP_C, size=24, angle=0.12).next_to(cur, UP, buff=0.08)
            self.play(FadeIn(m3, scale=1.6), run_time=0.4)
            vo.wait_until("our retrieve service")
            L = task(-3.2, 1.35)
            R = task(3.1, 1.35)
            self.play(FadeIn(L), FadeIn(R), run_time=0.8)
            vo.wait_until("The same question")
            q = serif(QUESTION, 26, QUESTION_C).move_to([0, 3.15, 0])
            self.play(FadeIn(q, shift=DOWN * 0.15), run_time=0.7)
            toks = [Dot(q.get_bottom(), radius=0.1, color=QUESTION_C).set_z_index(6) for _ in range(2)]
            self.add(*toks)
            self.play(toks[0].animate.move_to(L.box.frame.get_top()), toks[1].animate.move_to(R.box.frame.get_top()),
                      run_time=0.9)
            self.play(*[FadeOut(t, scale=0.3) for t in toks], Indicate(L.box, color=QUESTION_C),
                      Indicate(R.box, color=QUESTION_C), run_time=0.6)
            vo.wait_until("Both times the answer")

            def answer(t: VGroup):
                badge = status_badge("200 OK", S.WHITE, size=24).next_to(t.outline, DOWN, buff=0.2)
                cards = VGroup(passage_card(CURATED_CARD, width=4.9, size=20, color=QUESTION_C),
                               passage_card("passage A", width=4.9, size=20),
                               passage_card("passage B", width=4.9, size=20)).arrange(DOWN, buff=0.1)
                cards.next_to(badge, DOWN, buff=0.18)
                return badge, cards

            bL, cL = answer(L)
            bR, cR = answer(R)
            self.play(FadeIn(bL, shift=DOWN * 0.2), FadeIn(bR, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("with three passages")
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in cL], lag_ratio=0.25),
                      LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in cR], lag_ratio=0.25), run_time=1.0)
            vo.wait_until("Both times the health light")
            self.play(Indicate(L.lamp, color=OK_C, scale_factor=1.4), Indicate(R.lamp, color=OK_C, scale_factor=1.4),
                      run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- used vs fallback
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(rb, cur, m3)), run_time=0.4)
            tL = chip('rerank_status: "used"', OK_C, size=20).next_to(cL, DOWN, buff=0.2)
            tR = chip('rerank_status: "fallback"', ERR_C, size=20).next_to(cR, DOWN, buff=0.2)
            vo.wait_until("On the left")
            self.play(FadeIn(tL, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("the fine-tuned model")
            libL = serif("the fine-tuned model's order", 22, OK_C).next_to(tL, DOWN, buff=0.12)
            self.play(FadeIn(libL), Indicate(VGroup(cL[1], cL[2]), color=OK_C, scale_factor=1.05), run_time=0.8)
            vo.wait_until("On the right")
            self.play(FadeIn(tR, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("kept Bedrock's order")
            p1, p2 = cR[1].get_center(), cR[2].get_center()
            self.play(cR[1].animate.move_to(p2), cR[2].animate.move_to(p1), path_arc=PI * 0.6, run_time=1.0)
            bedr = serif("Bedrock's order", 22, AWS_BOX_C).next_to(tR, DOWN, buff=0.12)
            self.play(FadeIn(bedr), run_time=0.4)
            vo.wait_until("The curated MLTSS card stays")
            pin = passage_card(CURATED_CARD, width=4.9, size=20, color=QUESTION_C, pinned=True).move_to(cR[0])
            pin.shift(LEFT * (pin.width - cR[0].width) / 2)
            pin_note = VGroup(serif("pinned after the rerank", 22, S.GREY), mono("retriever.py:562", 20, S.GREY)
                              ).arrange(RIGHT, buff=0.2).move_to([0.2, 3.15, 0])
            self.play(FadeOut(q), run_time=0.3)
            self.play(FadeIn(pin.pin, shift=DOWN * 0.15), Indicate(cL[0], color=QUESTION_C),
                      Indicate(cR[0], color=QUESTION_C), FadeIn(pin_note), run_time=0.9)
            vo.wait_until("What moved")
            moved = SurroundingRectangle(VGroup(cR[1], cR[2]), color=ERR_C, buff=0.06, corner_radius=0.06)
            self.play(Create(moved), run_time=0.6)
            vo.wait_until("And the caller on the right")
            ck = clock().move_to([5.6, 0.75, 0])
            ckl = mono("+ ≈ 1 s", 24, ERR_C).next_to(ck, DOWN, buff=0.1)
            self.play(FadeIn(ck), FadeIn(ckl), run_time=0.4)
            self.play(Rotate(ck.hand, -2 * PI, about_point=ck[0].get_center()), run_time=1.0)
            illus = VGroup(inferred(None, 20), serif("the late timing is illustrative; the code path is real", 20,
                                                     GUESS_C)).arrange(RIGHT, buff=0.15)
            illus.move_to([0, 2.72, 0])
            dsrc = mono("design.md:501", 20, S.GREY).next_to(ckl, DOWN, buff=0.08).align_to([6.5, 0, 0], RIGHT)
            self.play(FadeIn(illus), FadeIn(dsrc), run_time=0.5)
            vo.wait_until("For a question that names no program")
            self.play(FadeOut(pin_note), run_time=0.3)
            cap = VGroup(serif("no program named → nothing pinned → the whole list in Bedrock's order", 22, S.GREY),
                         see_chips("E4")).arrange(RIGHT, buff=0.3).move_to([0, 3.15, 0])
            self.play(FadeIn(cap, shift=DOWN * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the usual judges say "fine"
        with self.voiceover(SAY[2]) as vo:
            keep = VGroup(L, R)
            self.play(*[FadeOut(m) for m in list(self.mobjects) if m not in (L, R)], run_time=0.5)
            self.play(L.animate.move_to([-3.4, -1.6, 0]), R.animate.move_to([3.0, -1.6, 0]), run_time=0.6)
            judges = []
            spec = [("load balancer", "200 — fine"), ("ECS", "/health ok — fine"), ("5xx counter", "0 — fine")]
            for (who, says), x in zip(spec, [-4.4, 0.0, 4.4]):
                p = person(None, 0.7)
                lab = sans(who, 22, AWS_BOX_C).next_to(p, DOWN, buff=0.08)
                bub = chip(says, S.WHITE, size=22, fill=0.06).next_to(p, UP, buff=0.15)
                ok = mark_ok(0.26).next_to(bub, RIGHT, buff=0.12)
                g = VGroup(p, lab).move_to([x, 1.2, 0])
                bub.next_to(p, UP, buff=0.15)
                ok.next_to(bub, RIGHT, buff=0.12)
                judges.append((g, p, bub, ok))
            vo.wait_until("Now ask the usual judges")
            self.play(LaggedStart(*[FadeIn(j[0], shift=UP * 0.1) for j in judges], lag_ratio=0.2), run_time=0.8)
            anchors = ["The load balancer saw", "E C S asked", "The error counter"]
            for (g, p, bub, ok), a in zip(judges, anchors):
                vo.wait_until(a)
                probe = Dot(radius=0.08, color=AWS_BOX_C).move_to(p.get_bottom()).set_z_index(6)
                tgt = (L if g.get_x() < -1 else R).box.frame.get_top()
                self.play(FadeIn(probe), run_time=0.1)
                self.play(probe.animate.move_to(tgt), run_time=0.45)
                self.play(probe.animate.move_to(p.get_bottom()), run_time=0.45)
                self.remove(probe)
                self.play(FadeIn(bub, shift=UP * 0.1), p.head.animate(rate_func=there_and_back).shift(DOWN * 0.12),
                          run_time=0.5)
                self.play(FadeIn(ok, scale=0.6), p.head.animate(rate_func=there_and_back).shift(DOWN * 0.12),
                          run_time=0.4)
            vo.wait_until("And here is why")
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.5)
            src = ['@app.get("/health")',
                   'def health() -> dict:',
                   '    mode = configured_rerank_mode()',
                   '    if mode == "none": …',
                   '    body: dict = {"ok": True, "rerank_mode": mode}',
                   '    if mode == "cross_encoder":',
                   '        # ok stays true without the model:',
                   "        # lookups still answer, in Bedrock's order",
                   '        body["reranker"] = (cross_encoder_reranker',
                   '            .process_reranker().health())',
                   '    return body']
            panel = indent_fix(text_panel(src, size=22, colors={5: S.WHITE, 6: QUESTION_C, 7: QUESTION_C},
                                          t2c={'"ok": True': OK_C}), src, 22)
            panel.move_to([0, 0.25, 0])
            ptag = VGroup(mono("app.py:91-99", 20, S.GREY), evidence_tag("code"),
                          serif("line breaks ours", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            ptag.next_to(panel, UP, buff=0.12).align_to(panel, LEFT)
            self.play(FadeIn(panel, shift=UP * 0.1), FadeIn(ptag), run_time=0.8)
            vo.wait_until("ok stays true")
            hl = SurroundingRectangle(VGroup(panel.rows[5], panel.rows[6], panel.rows[7]), buff=0.06,
                                      color=QUESTION_C, corner_radius=0.05)
            self.play(Create(hl), run_time=0.7)
            vo.wait_until("It's an alive check")
            ct = course_tag("AC215 L18 · alive vs ready").next_to(panel, DOWN, buff=0.25)
            alive = VGroup(chip("alive ✓", OK_C, size=22, mono_font=False),
                           chip("ready ?", ERR_C, size=22, mono_font=False)).arrange(RIGHT, buff=0.3)
            row = VGroup(alive, ct).arrange(RIGHT, buff=0.5).next_to(panel, DOWN, buff=0.25)
            self.play(FadeIn(row, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- built to fail politely
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.5)
            title = serif("built to fail politely", 34, S.WHITE).move_to([0, 2.9, 0])
            self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("That's a good design")
            good = VGroup(person(None, 0.6), serif("callers: never an error", 24, OK_C)).arrange(DOWN, buff=0.15)
            bad = VGroup(person(None, 0.6), serif("watchers asking \"is it up?\": blind", 24, ERR_C)
                         ).arrange(DOWN, buff=0.15)
            pair = VGroup(good, bad).arrange(RIGHT, buff=2.0).move_to([0, 1.2, 0])
            self.play(FadeIn(good, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("and a terrible one")
            self.play(FadeIn(bad, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("So what noticed?")
            card = headline_card("Every light is green. Somebody's answer just got worse. What noticed?", width=11.5,
                                 size=28)
            card.move_to([0, 1.2, 0])
            self.play(FadeOut(pair), FadeIn(card, scale=0.95), run_time=0.7)
            vo.wait_until("A number our own code")
            rc = receipt().move_to([8.5, -0.85, 0])
            self.add(rc)
            self.play(rc.animate.move_to([-2.2, -0.85, 0]), run_time=0.9, rate_func=smooth)
            rcap = serif("a number our own code writes down", 24, S.WHITE).next_to(rc, RIGHT, buff=0.4)
            glow = rc.one.copy().set_color(ERR_C).set_stroke(ERR_C, 6, opacity=0.5)
            self.play(FadeIn(rcap), FadeIn(glow), Flash(rc.one, color=ERR_C, flash_radius=0.4), run_time=0.8)
            vo.wait_until("Caroline built the code")
            lane_y = -2.65
            lane = Line([-6.2, lane_y, 0], [6.2, lane_y, 0], color=CAROLINE_C, stroke_width=4, stroke_opacity=0.7)
            lname = sans("Caroline", 20, CAROLINE_C).next_to(lane, DOWN, buff=0.06).align_to(lane, LEFT)
            rb2 = ribbon()
            bo = VGroup(born_on("11-12 00:02 UTC", "Caroline", "9ff2c97"),
                        mono("telemetry.py + deploy/monitoring/", 20, S.GREY)).arrange(RIGHT, buff=0.25)
            bo.move_to([rb2.xs["11-12"] + 0.6, lane_y, 0]).next_to(lane, UP, buff=0.1)
            self.play(FadeIn(rb2), Create(lane), FadeIn(lname), run_time=0.7)
            self.play(FadeIn(bo, scale=0.8), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- three questions, two journeys
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.5)
            qs = [("Answered?", "Was each lookup answered?"), ("Answered well?", "Was it answered well?"),
                  ("Trained well?", "Was the model trained well?")]
            labs = VGroup(*[serif(t, 36, S.WHITE) for t, _ in qs]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
            labs.move_to([-1.0, 0.0, 0])
            src = VGroup(mono("monitoring.md:14-16", 20, S.GREY), evidence_tag("notes")).arrange(RIGHT, buff=0.2)
            src.next_to(labs, DOWN, buff=0.4).align_to(labs, LEFT)
            vo.wait_until("Her monitoring asks")
            three = sans("3 questions, not 1", 26, HOP_C).next_to(labs, RIGHT, buff=1.0)
            labs.set_opacity(0.2)
            self.play(FadeIn(labs), FadeIn(three), run_time=0.6)
            for (t, a), lab in zip(qs, labs):
                vo.wait_until(a)
                self.play(lab.animate.set_opacity(1.0), run_time=0.5)
            self.play(FadeIn(src), run_time=0.4)
            vo.wait_until("In this episode")
            t1 = p1_tracker(None, size=20)
            t1.shift(DOWN * (t1.get_top()[1] - 3.55))
            self.play(VGroup(labs, src, three).animate.move_to([0, -1.0, 0]), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c) for c in t1.stops], lag_ratio=0.12),
                      LaggedStart(*[Create(a) for a in t1.arrows], lag_ratio=0.12), run_time=1.2)
            tok = Dot(radius=0.09, color=QUESTION_C).move_to(t1.stops[0].get_left()).set_z_index(6)
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(t1.stops[-1].get_right()), run_time=1.6, rate_func=linear)
            self.play(FadeOut(tok), run_time=0.2)
            vo.wait_until("Then we follow one dollar")
            t2 = tracker(TRACK_P2, None, size=20, lit_color=MONEY_C)
            t2.next_to(t1, DOWN, buff=0.25)
            t2.set_opacity(0.45)
            cn = Dot(radius=0.11, color=MONEY_C).move_to(t2.stops[0].get_left()).set_z_index(6)
            self.play(FadeIn(t2), run_time=0.8)
            self.play(FadeIn(cn), run_time=0.2)
            self.play(cn.animate.move_to(t2.stops[-1].get_right()), run_time=1.4, rate_func=linear)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
