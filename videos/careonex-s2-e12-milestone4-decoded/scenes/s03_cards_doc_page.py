"""S03 · Five asks, five answers I: the document and the page.

1. "What the course asks — and what we lacked on 11-19" (team-tasks/README.md:15-27, TEAM NOTES); a row of seven
   cards; the five slots ASK · GAP ON 11-19 · OURS · PROOF · EPISODE.
2-3. Card 1, design document: gap struck and turned GREEN; 777 lines, 14 sections, 4 Mermaid diagrams (MEASURED);
   docs/milestone4/design.md, docs/milestone4/wireframes/.
4-5. Card 2a, frontend wired to the API; src/web/, docs/milestone4/demo/ (9 screenshots, 4 of a real Nova call).
6. 18 data-testid name tags on a schematic page (15 in index.html + 3 set by app.js, MEASURED); a robot finds a
   button by its name, so a redesign does not break the test (E11).
7. The course's "screenshot or demo" is met; the team's planned 60-90 s recording is an extra, still open
   (team-tasks/README.md:23, 232; design.md:774-777). 8. Quick check.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (NARRATION, MONEY_C, OK_C, OPEN_C, ROUTE_C, chip, clear, ep_chip, mark_ok, mono, sans, serif,
                    source_tag)

SAY = NARRATION["S03"]

ROW = [("1", "Design doc"), ("2a", "Frontend"), ("2b", "One command"), ("3", "CI"), ("4", "Tests"),
       ("5", "Test docs"), ("", "Talk")]
SLOTS = ["ASK", "GAP ON 11-19", "OURS", "PROOF", "EPISODE"]

TESTIDS_HTML = ["connection-pill", "mock-badge", "voice-status", "start-call", "mute-call", "end-call",
                "transcript", "lookup-indicator", "sources-tab", "sources-list", "intake-fields", "ask-input",
                "ask-submit", "ask-loading", "error-box"]
TESTIDS_JS = ["transcript-message", "tool-call", "source-item"]


# ------------------------------------------------------------------ local helpers
def mini(num: str, name: str, color: str = S.WHITE) -> VGroup:
    frame = RoundedRectangle(width=1.83, height=0.92, corner_radius=0.1, stroke_color=color, stroke_width=2)
    rows = [serif(name, 20, color)]
    if num:
        rows.insert(0, mono(num, 20, S.YELLOW))
    t = VGroup(*rows).arrange(DOWN, buff=0.06).move_to(frame)
    g = VGroup(frame, t)
    g.frame = frame
    return g


def slot(label: str, text: str, width: float, color: str = S.WHITE, mono_text: bool = False) -> VGroup:
    lab = sans(label, 20, S.GREY)
    body = (mono if mono_text else serif)(text, 22 if not mono_text else 20, color)
    if body.width > width:
        body.scale_to_fit_width(width)
    g = VGroup(lab, body).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    g.label, g.body = lab, body
    return g


def big_card(num: str, name: str, episodes: str, ask: str, gap: str, ours: str, proof: str,
             note: str | None = None, width: float = 8.6) -> VGroup:
    inner = width - 0.5
    head = VGroup(mono(num, 28, S.YELLOW), serif(name, 30)).arrange(RIGHT, buff=0.2)
    eps = VGroup(sans("EPISODE", 20, S.GREY), *[ep_chip(e) for e in episodes.split(",")]).arrange(RIGHT, buff=0.12)
    s_ask = slot("ASK", ask, inner)
    s_gap = slot("GAP ON 11-19", gap, inner, color=S.GREY)
    s_ours = slot("OURS", ours, inner)
    s_proof = slot("PROOF", proof, inner, color=S.GREY, mono_text=True)
    if note:
        s_proof.add(serif(note, 20, S.GREY).next_to(s_proof, DOWN, buff=0.06, aligned_edge=LEFT))
    col = VGroup(head, s_ask, s_gap, s_ours, s_proof).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    frame = RoundedRectangle(width=width, height=col.height + 0.5, corner_radius=0.16, stroke_color=S.WHITE,
                             stroke_width=2).set_fill(S.BG, 0.97)
    col.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.25)
    eps.align_to(frame, RIGHT).shift(LEFT * 0.25).match_y(head)
    g = VGroup(frame, head, eps, s_ask, s_gap, s_ours, s_proof)
    g.frame, g.head, g.eps, g.ask, g.gap, g.ours, g.proof = frame, head, eps, s_ask, s_gap, s_ours, s_proof
    return g


def strike_lines(body, n: int) -> VGroup:
    """One GREEN strike per text line of a multi-line Text (lines split evenly by height)."""
    top, h = body.get_top()[1], body.height
    return VGroup(*[Line([body.get_left()[0] - 0.05, top - h * (i + 0.55) / n, 0],
                         [body.get_right()[0] + 0.05, top - h * (i + 0.55) / n, 0], color=S.GREEN, stroke_width=3)
                    for i in range(n)])


def robot(scale: float = 1.0, color: str = OK_C) -> VGroup:
    head = RoundedRectangle(width=0.6, height=0.46, corner_radius=0.08, stroke_color=color,
                            stroke_width=2.5).set_fill(S.BG, 1)
    eyes = VGroup(Dot(radius=0.05, color=color), Dot(radius=0.05, color=color)).arrange(RIGHT, buff=0.18).move_to(head)
    ant = Line(head.get_top(), head.get_top() + UP * 0.12, stroke_color=color, stroke_width=2.5)
    return VGroup(head, eyes, ant, Dot(ant.get_end(), radius=0.04, color=color)).scale(scale)


class CardsDocPage(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the row of seven cards
        with self.voiceover(SAY[0]) as vo:
            head = serif("What the course asks — and what we lacked on 11-19", 34).move_to(UP * 2.9)
            tag = VGroup(source_tag("notes"), mono("team-tasks/README.md:15-27", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            tag.next_to(head, DOWN, buff=0.2)
            row = VGroup(*[mini(n, t, S.WHITE if n else OPEN_C) for n, t in ROW]).arrange(RIGHT, buff=0.05)
            row.move_to(UP * 0.7)
            self.play(Write(head), run_time=1.0)
            self.play(LaggedStart(*[Create(c.frame) for c in row], lag_ratio=0.12),
                      LaggedStart(*[FadeIn(c[1]) for c in row], lag_ratio=0.12), run_time=1.6)
            five = Brace(VGroup(*row[:6]), DOWN, color=S.GREY)
            five_t = serif("five asks (2 is split in two)", 22, S.GREY).next_to(five, DOWN, buff=0.1)
            talk_t = serif("+ a talk", 22, S.GREY).next_to(row[6], DOWN, buff=0.32)
            self.play(GrowFromCenter(five), FadeIn(five_t), FadeIn(talk_t), run_time=0.8)
            vo.wait_until("On November")
            self.play(FadeIn(tag), run_time=0.6)
            vo.wait_until("So we check")
            self.play(FadeOut(five), FadeOut(five_t), FadeOut(talk_t), run_time=0.4)
            labs = VGroup(*[chip(s, color=S.GREY, size=20, mono_font=False) for s in SLOTS]).arrange(RIGHT, buff=0.35)
            arrows = VGroup(*[Arrow(labs[i].get_right(), labs[i + 1].get_left(), buff=0.05, stroke_width=2,
                                    color=S.GREY, max_tip_length_to_length_ratio=0.35) for i in range(4)])
            VGroup(labs, arrows).move_to(DOWN * 1.2)
            for a, l in zip(["what was asked", "what was missing", "what we built", "where the file", "and which"],
                            labs):
                vo.wait_until(a)
                i = list(labs).index(l)
                anims = [FadeIn(l, shift=UP * 0.15)]
                if i:
                    anims.append(GrowArrow(arrows[i - 1]))
                self.play(*anims, run_time=0.4)
            self.play(Indicate(labs, color=S.YELLOW, scale_factor=1.05), run_time=vo.remaining(0.6))
        self.play(FadeOut(head), FadeOut(tag), FadeOut(labs), FadeOut(arrows), row.animate.move_to(UP * 3.1),
                  run_time=0.8)

        # 2 ---------------------------------------------------------------- card 1: ask and gap
        c1 = big_card("1", "Design document", "E12,+ all",
                      "wireframes · user flows · architecture · data flow ·\nsequence diagram · API contract · code organization",
                      "no design doc · no sequence diagram ·\nWebSocket messages written down nowhere",
                      "777 lines · 14 sections · 4 Mermaid diagrams ·\nevery /ws/voice message",
                      "docs/milestone4/design.md\ndocs/milestone4/wireframes/")
        c1.move_to([-1.2, -0.55, 0])
        with self.voiceover(SAY[1]) as vo:
            self.play(row[0].frame.animate.set_stroke(S.YELLOW, 3), run_time=0.3)
            self.play(TransformFromCopy(row[0].frame, c1.frame), run_time=0.8)
            self.play(FadeIn(c1.head), FadeIn(c1.eps), run_time=0.5)
            vo.wait_until("The course asks")
            self.play(FadeIn(c1.ask, shift=UP * 0.1), run_time=0.8)
            vo.wait_until("On the nineteenth")
            self.play(FadeIn(c1.gap, shift=UP * 0.1), run_time=0.8)

        # 3 ---------------------------------------------------------------- card 1: ours, proof, tick
        with self.voiceover(SAY[2]) as vo:
            st = strike_lines(c1.gap.body, 2)
            self.play(Create(st), c1.gap.body.animate.set_color(S.GREEN), run_time=0.8)
            vo.wait_until("Now there is")
            self.play(FadeIn(c1.proof, shift=UP * 0.1), run_time=0.8)
            vo.wait_until("Seven hundred")
            self.play(FadeIn(c1.ours, shift=UP * 0.1), run_time=0.8)
            nums = VGroup(mono("777", 34, S.YELLOW), serif("lines", 22, S.GREY), mono("14", 34, S.YELLOW),
                          serif("sections", 22, S.GREY), mono("4", 34, S.YELLOW), serif("diagrams", 22, S.GREY)
                          ).arrange(DOWN, buff=0.08).next_to(c1.frame, RIGHT, buff=0.35)
            # the tag sits under the numbers (it used to overlap "diagrams")
            meas = source_tag("measured").next_to(nums, DOWN, buff=0.2)
            self.play(LaggedStart(*[FadeIn(n, shift=LEFT * 0.2) for n in nums], lag_ratio=0.15), FadeIn(meas),
                      run_time=1.2)
            vo.wait_until("It is the spine")
            tick = mark_ok(0.45).move_to(c1.frame.get_corner(UR) + LEFT * 0.4 + DOWN * 0.95)
            self.play(Create(tick), c1.frame.animate.set_stroke(OK_C), run_time=0.6)
            vo.wait_until("and later")
            card1 = VGroup(c1, st, tick)
            self.play(FadeOut(nums), FadeOut(meas), run_time=0.4)
            self.play(card1.animate.scale(0.18).move_to(row[0]).set_opacity(0), run_time=0.9)
            self.remove(card1)
            t1 = mark_ok(0.3).move_to(row[0].frame.get_corner(UR) + LEFT * 0.2 + DOWN * 0.2)
            self.play(row[0].frame.animate.set_stroke(S.WHITE, 2), Create(t1), run_time=0.5)

        # 4 ---------------------------------------------------------------- card 2a: ask and gap
        c2 = big_card("2a", "Frontend wired to the API", "E3,E4",
                      "loading indicators · error and empty states ·\na screenshot or demo of it working end to end",
                      "no 'looking it up' indicator · no typed input\n(needs a mic + AWS) · no M4 screenshot",
                      "voice call + live transcript · lookup indicator · source cards ·\n"
                      "Ask in writing (POST /api/ask) · loading / error / empty states ·\nmock badge",
                      "src/web/\ndocs/milestone4/demo/", note="9 screenshots · 4 from a real Nova call", width=9.8)
        c2.move_to([0, -0.55, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(row[1].frame.animate.set_stroke(S.YELLOW, 3), run_time=0.3)
            self.play(TransformFromCopy(row[1].frame, c2.frame), run_time=0.8)
            self.play(FadeIn(c2.head), FadeIn(c2.eps), run_time=0.5)
            vo.wait_until("The course asks")
            self.play(FadeIn(c2.ask, shift=UP * 0.1), run_time=0.8)
            vo.wait_until("On the nineteenth")
            self.play(FadeIn(c2.gap, shift=UP * 0.1), run_time=0.8)

        # 5 ---------------------------------------------------------------- card 2a: ours, proof, tick
        with self.voiceover(SAY[4]) as vo:
            st2 = strike_lines(c2.gap.body, 2)
            self.play(Create(st2), c2.gap.body.animate.set_color(S.GREEN), run_time=0.8)
            self.play(FadeIn(c2.ours, shift=UP * 0.1), run_time=1.0)
            vo.wait_until("The proof is")
            self.play(FadeIn(c2.proof, shift=UP * 0.1), run_time=0.8)
            vo.wait_until("four of them")
            tick2 = mark_ok(0.45).move_to(c2.frame.get_corner(UR) + LEFT * 0.4 + DOWN * 0.95)
            self.play(Create(tick2), c2.frame.animate.set_stroke(OK_C), run_time=0.6)
        card2 = VGroup(c2, st2, tick2)
        self.play(card2.animate.scale(0.18).move_to(row[1]).set_opacity(0), run_time=0.8)
        self.remove(card2)
        t2 = mark_ok(0.3).move_to(row[1].frame.get_corner(UR) + LEFT * 0.2 + DOWN * 0.2)
        self.play(row[1].frame.animate.set_stroke(S.WHITE, 2), Create(t2), run_time=0.4)

        # 6 ---------------------------------------------------------------- 18 name tags on the page
        with self.voiceover(SAY[5]) as vo:
            page = RoundedRectangle(width=12.6, height=4.3, corner_radius=0.14, stroke_color=S.GREY,
                                    stroke_width=2).set_fill(S.GREY_DARKER, 0.6).move_to([0, -0.95, 0])
            ill = sans("THE PAGE · ILLUSTRATION", 20, S.GREY).next_to(page, UP, buff=0.1).align_to(page, LEFT)
            names = TESTIDS_HTML + TESTIDS_JS
            tags = VGroup()
            for n in names:
                col = ROUTE_C if n in TESTIDS_JS else S.WHITE
                tags.add(chip(n, color=col, size=20, fill=0.12))
            grid = VGroup(*tags).arrange_in_grid(rows=6, cols=3, buff=(0.35, 0.16), col_alignments="lll",
                                                 flow_order="dr")
            grid.move_to(page)
            counter = VGroup(mono("15", 24), serif("in index.html  +", 22, S.GREY), mono("3", 24, ROUTE_C),
                             serif("set by app.js  =", 22, S.GREY), mono("18", 28, S.YELLOW),
                             serif("data-testid labels", 22, S.GREY)).arrange(RIGHT, buff=0.15)
            meas = source_tag("measured")
            cg = VGroup(counter, meas).arrange(RIGHT, buff=0.4).next_to(ill, UP, buff=0.12).set_x(0)
            self.play(FadeIn(page), FadeIn(ill), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(t, scale=1.3) for t in tags], lag_ratio=0.08), run_time=2.4)
            vo.wait_until("There are eighteen")
            self.play(FadeIn(cg), run_time=0.7)
            vo.wait_until("A robot test")
            bot = robot().move_to(page.get_corner(DR) + UP * 0.5 + LEFT * 0.5)
            target = tags[names.index("start-call")]
            self.play(FadeIn(bot), run_time=0.3)
            beam = always_redraw(lambda: DashedLine(bot.get_left(), target.get_right(), color=OK_C, stroke_width=2))
            self.add(beam)
            self.play(target.bg.animate.set_stroke(OK_C, 3).set_fill(OK_C, 0.3), run_time=0.8)
            vo.wait_until("so a redesign")
            order = [4, 11, 0, 16, 7, 2, 13, 9, 5, 17, 1, 14, 8, 3, 12, 6, 15, 10]
            shuffled = VGroup(*[tags[i].copy() for i in order]).arrange_in_grid(
                rows=6, cols=3, buff=(0.35, 0.16), col_alignments="lll", flow_order="dr").move_to(page)
            self.play(*[tags[i].animate.move_to(shuffled[k]) for k, i in enumerate(order)], run_time=1.4)
            self.play(Indicate(target, color=OK_C), run_time=0.8)
            vo.wait_until("Episode eleven")
            e11 = ep_chip("E11").next_to(bot, UP, buff=0.2)
            self.play(FadeIn(e11), run_time=0.5)
        self.remove(beam)
        self.play(FadeOut(VGroup(page, ill, tags, cg, bot, e11)), run_time=0.6)

        # 7 ---------------------------------------------------------------- one honest note
        with self.voiceover(SAY[6]) as vo:
            met = VGroup(serif("the course's 'screenshot or demo': met by the screenshots", 26), mark_ok(0.35)
                         ).arrange(RIGHT, buff=0.25).move_to([0, 1.55, 0])
            link1 = Line(row[1].get_bottom(), met.get_top() + UP * 0.05, stroke_color=S.GREY, stroke_width=2)
            self.play(Create(link1), FadeIn(met), run_time=0.9)
            vo.wait_until("The team also")
            child_t = VGroup(serif("team's planned extra:", 24, OPEN_C),
                             serif("60–90 s recording of a real call (open)", 24, OPEN_C)
                             ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            q = serif("?", 44, OPEN_C)
            body = VGroup(q, child_t).arrange(RIGHT, buff=0.35)
            frame = DashedVMobject(RoundedRectangle(width=body.width + 0.6, height=body.height + 0.5,
                                                    corner_radius=0.14, stroke_color=OPEN_C, stroke_width=2),
                                   num_dashes=60)
            child = VGroup(frame, body.move_to(frame)).move_to([-1.0, -0.4, 0])
            link2 = Line(met.get_bottom() + LEFT * 1.0, child.get_top(), stroke_color=OPEN_C, stroke_width=2)
            self.play(Create(link2), FadeIn(child, shift=DOWN * 0.3), run_time=1.0)
            ntag = VGroup(source_tag("notes"), mono("team-tasks/README.md:23, 232 · design.md:774-777", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.2).move_to([0, -2.95, 0])
            self.play(FadeIn(ntag), run_time=0.5)
            vo.wait_until("it needs a person")
            needs = VGroup(serif("needs: a person speaking", 24, S.GREY), serif("·", 24, S.GREY),
                           serif("a few cents of Nova", 24, MONEY_C)).arrange(RIGHT, buff=0.2)
            needs.next_to(child, DOWN, buff=0.35)
            self.play(FadeIn(needs[0]), run_time=0.5)
            vo.wait_until("and a few cents")
            self.play(FadeIn(needs[1]), FadeIn(needs[2]), run_time=0.5)

        # 8 ---------------------------------------------------------------- quick check
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(needs), FadeOut(ntag), run_time=0.4)
            qc = serif("Quick check: which proof did the team plan but not commit yet?", 28, S.YELLOW)
            qc.move_to([0, -2.4, 0])
            self.play(FadeIn(qc), run_time=0.6)
            vo.wait_until("The recording")
            self.play(Indicate(child, color=S.YELLOW, scale_factor=1.06), run_time=1.0)
            vo.wait_until("The course's own")
            self.play(Indicate(met, color=OK_C), run_time=vo.remaining(0.8))
        self.wait(0.5)
        clear(self, 0.8)
