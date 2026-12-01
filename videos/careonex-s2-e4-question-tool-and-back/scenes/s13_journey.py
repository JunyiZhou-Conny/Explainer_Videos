"""S13 · One question, 19 stages (V-Q, JourneyStrip).

A swimlane grid: four lanes (browser · web · retrieve · AWS) x 19 numbered cells; the YELLOW token walks
cell to cell, each cell lights and its detail row (label, cost badge, who decides) appears below.
1. The strip and its four places.          2-4. Cells 1-6, 7-12, 13-19 (GOLD stopwatch bar grows under 3-19).
5. Three conversations: held WebSocket, thick Nova line, one short HTTP letter; the AWS boundary glows.
6. Ponder: which stages cost money?        7. Answer: stopwatch bar, coin slots on 13, 12 negligible, rest free.
8. Rough numbers (TEAM NOTES rates, INFERRED arithmetic).   9. Scorecard: who decides.
10. Milestones; mock switch: AWS cells dashed FAKE.          11. Test yourself; the token walks the whole strip.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CARD_C, COST_C, ERR_C, LINE_C, NARRATION, NOVA_C, QUESTION_C, STAGES, WEB_C, chip,
                    coin_slot, double_line, inferred, mono, sans, serif, source_tag, stamp, stopwatch, token)

SAY = NARRATION["S13"]

LANES = ["browser", "web", "retrieve", "AWS"]
LANE_KEY = {"browser": 0, "web": 1, "retrieve": 2, "aws": 3}
LANE_Y = [2.72, 1.97, 1.22, 0.27]
LANE_C = [S.GREY, WEB_C, WEB_C, NOVA_C]
X0, X1 = -4.8, 6.2
CELL = 0.5
ROW_Y0, ROW_DY = -0.86, 0.4
TOK_UP = UP * 0.34
BAR_Y = -0.2

DETAIL = {
    1: "Press Start: /api/status, mic, worklet",
    2: "/ws/voice opens; Origin checked",
    3: "session built; Nova stream opened: 4 tools + system prompt",
    4: "ready (16 kHz in, 24 kHz out)",
    5: "you speak: 1,024-byte frames, ~31 a second",
    6: "each frame → a base64 audioInput event",
    7: "Nova hears you stop; transcript reaches the page",
    8: "toolUse lookup_program_info",
    9: "record + task + helper thread; spinner on the page",
    10: "question built; POST /retrieve to retrieve:8080",
    11: "key, then the form (401 / 422 before any cost)",
    12: "find the KB (first lookup only) + build the filter",
    13: "two Bedrock searches in parallel: Titan embeds, S3 Vectors finds",
    14: "our rules: table rows, prefer_latest, (rerank off), pin, cut to 5",
    15: "voice shaping: dedupe, ≤ 6, speakable, newest first, guidance",
    16: "output recorded → next poll → source cards",
    17: "three events back to Nova",
    18: "Nova speaks: 24 kHz audioOutput → queue → speaker",
    19: "stop → close() waits ≤ 4 s for tools → sessionEnd",
}
WHO = {7: "Nova", 8: "Nova", 18: "Nova", 13: "Bedrock"}
WHO_COL = {"Nova": NOVA_C, "Bedrock": NOVA_C, "our code": WEB_C}


def col_x(n: int) -> float:
    return X0 + (X1 - X0) * (n - 1) / 18


def cell_pos(n: int) -> np.ndarray:
    lane = LANE_KEY[STAGES[n - 1][2]]
    return np.array([col_x(n), LANE_Y[lane], 0.0])


def make_cell(n: int) -> VGroup:
    lane = LANE_KEY[STAGES[n - 1][2]]
    c = LANE_C[lane]
    sq = RoundedRectangle(width=CELL, height=CELL, corner_radius=0.08, stroke_color=c,
                          stroke_width=2).set_fill(c, 0.06)
    back = RoundedRectangle(width=CELL, height=CELL, corner_radius=0.08, stroke_width=0).set_fill(S.BG, 1)
    num = mono(str(n), 20, S.WHITE)
    g = VGroup(back, sq, num).move_to(cell_pos(n))
    g.sq, g.num, g.lane_c = sq, num, c
    return g


def cost_glyph(n: int) -> VGroup:
    cost = STAGES[n - 1][3]
    if cost == "watch":
        return stopwatch(radius=0.11, color=COST_C)
    if cost == "coin":
        return VGroup(coin_slot(0.24), coin_slot(0.24)).arrange(RIGHT, buff=0.06)
    if cost == "once":
        return mono("once", 20, S.GREY)
    return mono("free", 20, CARD_C)


def detail_row(n: int) -> VGroup:
    num = mono(f"{n:>2}", 22, QUESTION_C)
    lab = serif(DETAIL[n], 22)
    if lab.width > 8.4:
        lab.scale_to_fit_width(8.4)
    who = WHO.get(n, "our code")
    w = mono(who, 20, WHO_COL[who])
    g = VGroup(num, lab, cost_glyph(n), w)
    num.move_to([-6.1, 0, 0])
    lab.next_to(num, RIGHT, buff=0.2)
    g[2].move_to([3.6, 0, 0])
    w.move_to([5.4, 0, 0])
    return g


def text_block(lines, size=22, color=S.WHITE, head=None, head_color=QUESTION_C, width=12.4):
    rows = [serif(s, size, color) for s in lines]
    if head:
        rows.insert(0, sans(head, 20, head_color))
    g = VGroup(*rows).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    if g.width > width:
        g.scale_to_fit_width(width)
    return g


class JourneyStrip(VoiceScene):
    def clear_bottom(self, run_time=0.4):
        if len(self.bottom):
            self.play(FadeOut(self.bottom), run_time=run_time)
        self.bottom = VGroup()

    def light(self, n: int, run_time: float = 0.45):
        """Token hops to cell n; the cell lights; its detail row appears."""
        cell = self.cells[n - 1]
        anims = [self.tok.animate.move_to(cell.get_center() + TOK_UP),
                 cell.sq.animate.set_fill(cell.lane_c, 0.45).set_stroke(width=3)]
        k = len(self.rows)
        row = detail_row(n)
        row.shift(UP * (ROW_Y0 - k * ROW_DY - row.get_center()[1]))
        self.rows.add(row)
        self.bottom.add(row)
        anims.append(FadeIn(row, shift=RIGHT * 0.15))
        if n == 3:
            self.bar_start = np.array([col_x(3) - CELL / 2, BAR_Y, 0])
            self.bar.put_start_and_end_on(self.bar_start, self.bar_start + RIGHT * 0.01)
            self.add(self.bar)
            anims.append(FadeIn(self.watch))
        if n >= 3:
            anims.append(self.bar.animate.put_start_and_end_on(
                self.bar_start, np.array([col_x(n) + CELL / 2, BAR_Y, 0])))
        if n == 13:
            anims.append(FadeIn(self.coins, scale=1.3))
        self.play(*anims, run_time=run_time)
        self.play(Flash(cell, color=QUESTION_C, line_length=0.12, flash_radius=0.4), run_time=0.3)

    def group(self, vo, stages, anchors):
        self.clear_bottom()
        self.rows = VGroup()
        for n, a in zip(stages, anchors):
            if a:
                vo.wait_until(a)
            self.light(n)

    def construct(self):
        self.bottom = VGroup()
        self.rows = VGroup()

        # grid pieces
        title = serif("One question, 19 stages", 24, S.GREY).move_to([-3.6, 3.38, 0])
        heads = VGroup(*[mono(name, 20, c).move_to([-6.0, y, 0]).align_to([-6.45, 0, 0], LEFT) for name, y, c in zip(LANES, LANE_Y, LANE_C)])
        guides = VGroup(*[DashedLine([X0 - 0.45, y, 0], [X1 + 0.3, y, 0], color=S.GREY_DARK, stroke_width=1,
                                     dash_length=0.06) for y in LANE_Y])
        self.cells = [make_cell(n) for n in range(1, 20)]
        cells = VGroup(*self.cells)
        path = VGroup(*[Line(cell_pos(n), cell_pos(n + 1), color=S.GREY_DARK, stroke_width=2)
                        for n in range(1, 19)])
        path.set_z_index(-1)
        guides.set_z_index(-2)
        aws_r = RoundedRectangle(width=X1 - X0 + 1.1, height=CELL + 0.2, corner_radius=0.12,
                                 stroke_color=NOVA_C, stroke_width=2).move_to([(X0 + X1) / 2 - 0.2, LANE_Y[3], 0])
        aws_b = DashedVMobject(aws_r, num_dashes=90)
        self.tok = token().move_to([X0 - 0.6, LANE_Y[0] + 0.45, 0])
        self.bar = Line([0, BAR_Y, 0], [0.01, BAR_Y, 0], color=COST_C, stroke_width=7)
        self.watch = stopwatch(radius=0.13, color=COST_C).move_to([col_x(3) - 0.6, BAR_Y + 0.02, 0])
        self.coins = VGroup(coin_slot(0.24), coin_slot(0.24)).arrange(RIGHT, buff=0.05)
        self.coins.move_to([col_x(13), BAR_Y - 0.33, 0])

        # 1 ---------------------------------------------------------------- the strip, four places
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(title), Create(guides), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in self.cells], lag_ratio=0.08),
                      Create(path), run_time=2.2)
            vo.wait_until("across four places")
            self.play(Write(heads[0]), run_time=0.4)
            vo.wait_until("web, retrieve")
            self.play(Write(heads[1]), run_time=0.3)
            self.play(Write(heads[2]), run_time=0.3)
            vo.wait_until("and AWS")
            self.play(Write(heads[3]), Create(aws_b), run_time=0.6)
            self.play(FadeIn(self.tok, scale=1.5), run_time=0.3)

        # 2-4 ---------------------------------------------------------------- the 19 stages
        with self.voiceover(SAY[1]) as vo:
            self.group(vo, range(1, 7), ["One:", "Two:", "Three:", "Four:", "Five:", "Six:"])
            self.wait(max(0.1, vo.remaining() - 0.1))
        with self.voiceover(SAY[2]) as vo:
            self.group(vo, range(7, 13), ["Seven:", "Eight:", "Nine:", "Ten:", "Eleven:", "Twelve:"])
            self.wait(max(0.1, vo.remaining() - 0.1))
        with self.voiceover(SAY[3]) as vo:
            self.group(vo, range(13, 20), ["Thirteen:", "Fourteen:", "Fifteen:", "Sixteen:", "Seventeen:",
                                           "Eighteen:", "Nineteen:"])
            end_w = stopwatch(radius=0.13, color=COST_C).move_to([col_x(19), BAR_Y - 0.36, 0])
            self.play(FadeIn(end_w), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 5 ---------------------------------------------------------------- three conversations
        with self.voiceover(SAY[4]) as vo:
            self.clear_bottom()
            ws_y = (LANE_Y[0] + LANE_Y[1]) / 2
            ws = Line([col_x(2), ws_y, 0], [col_x(19), ws_y, 0], color=LINE_C, stroke_width=3)
            nova_y = (LANE_Y[2] + LANE_Y[3]) / 2 + 0.05
            nova = double_line([col_x(3), nova_y, 0], [col_x(19), nova_y, 0], gap=0.06, width=4)
            letter = VGroup(Arrow(cell_pos(10), cell_pos(11), buff=0.28, color=LINE_C, stroke_width=3,
                                  max_tip_length_to_length_ratio=0.35, tip_length=0.14),
                            Arrow(cell_pos(14), cell_pos(15), buff=0.28, color=LINE_C, stroke_width=3,
                                  tip_length=0.14))
            l1 = VGroup(Line(ORIGIN, RIGHT * 0.8, color=LINE_C, stroke_width=3),
                        serif("a held WebSocket: page ↔ web, the whole call", 22)).arrange(RIGHT, buff=0.25)
            l2 = VGroup(double_line(ORIGIN, RIGHT * 0.8, gap=0.06, width=4),
                        serif("the thick Nova line: web ↔ Nova, the whole call", 22)).arrange(RIGHT, buff=0.25)
            l3 = VGroup(Arrow(ORIGIN, RIGHT * 0.8, buff=0, color=LINE_C, stroke_width=3, tip_length=0.14),
                        serif("one short HTTP letter: web → retrieve → web (10–15)", 22)).arrange(RIGHT, buff=0.25)
            legend = VGroup(l1, l2, l3).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([-1.2, -1.5, 0])
            self.play(Create(ws), FadeIn(l1), run_time=0.8)
            vo.wait_until("the thick Nova line")
            self.play(Create(nova), FadeIn(l2), run_time=0.8)
            vo.wait_until("one short HTTP letter")
            self.play(GrowArrow(letter[0]), GrowArrow(letter[1]), FadeIn(l3), run_time=0.8)
            vo.wait_until("And the money")
            cross = VGroup(*[Dot([col_x(n), aws_r.get_top()[1], 0], radius=0.07, color=NOVA_C)
                             for n in (3, 6, 7, 8, 12, 13, 17, 18, 19)])
            money = chip("money: only where an arrow crosses into AWS", COST_C, size=20, mono_font=False,
                         fill=0.12).move_to([0, -3.1, 0])
            self.play(aws_b.animate.set_stroke(width=5), FadeIn(cross, scale=2), FadeIn(money), run_time=0.7)
            self.play(Indicate(cross, color=COST_C, scale_factor=1.4), aws_b.animate.set_stroke(width=2),
                      run_time=0.9)
            self.bottom = VGroup(legend, money)
            self.convo = VGroup(ws, nova, letter, cross)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 6 ---------------------------------------------------------------- ponder
        with self.voiceover(SAY[5]) as vo:
            self.clear_bottom()
            self.play(FadeOut(self.convo), run_time=0.4)
            self.play(Indicate(self.coins, color=QUESTION_C), Indicate(self.bar, color=QUESTION_C), run_time=1.0)
        dim = Rectangle(width=14.4, height=8.2, stroke_width=0).set_fill(S.BG, 0.82)   # dim the stage under the card
        self.play(FadeIn(dim), run_time=0.4)
        card = pause_and_ponder(self, "Which of the 19 stages cost money?", seconds=8.0, width=9.0)

        # 7 ---------------------------------------------------------------- answer
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(card), FadeOut(dim), run_time=0.5)
            a1 = VGroup(stopwatch(radius=0.13, color=COST_C),
                        serif("the Nova line, 3 → 19: the whole call, silence included", 22)).arrange(RIGHT, buff=0.3)
            a2 = VGroup(coin_slot(0.26),
                        serif("stage 13 only · pays for: embedding the question (Titan)", 22)).arrange(RIGHT, buff=0.3)
            a2b = serif("+ one vector query (S3 Vectors), each · price in E10", 22)
            a3 = VGroup(mono("12", 22, S.GREY), serif("finding the KB: negligible, once", 22, S.GREY)
                        ).arrange(RIGHT, buff=0.3)
            a4 = VGroup(mono("free", 22, CARD_C), serif("every browser, web and retrieve stage", 22)
                        ).arrange(RIGHT, buff=0.3)
            a2g = VGroup(a2, a2b).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            a2b.align_to(a2[1], LEFT)
            ans = VGroup(a1, a2g, a3, a4).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([-1.6, -1.95, 0])
            tag = inferred("billing model · E10 settles it", size=20).next_to(a3, RIGHT, buff=0.5)
            vo.wait_until("One stopwatch")
            self.play(self.bar.animate.set_stroke(width=11), FadeIn(a1), run_time=0.6)
            self.play(self.bar.animate.set_stroke(width=7), run_time=0.4)
            vo.wait_until("And coin slots")
            self.play(FadeIn(a2g), FadeIn(tag), Indicate(self.coins, color=COST_C, scale_factor=1.5),
                      Flash(self.cells[12], color=COST_C, flash_radius=0.45), run_time=0.8)
            vo.wait_until("Finding the knowledge base")
            self.play(FadeIn(a3), self.cells[11].sq.animate.set_stroke(S.GREY, width=4), run_time=0.6)
            vo.wait_until("Everything on the laptop")
            free = [c for c, s in zip(self.cells, STAGES) if s[2] != "aws" and s[0] != 12]
            self.play(FadeIn(a4), *[c.sq.animate.set_stroke(CARD_C, width=3) for c in free], run_time=0.7)
            self.bottom = VGroup(a1, a2, a2b, a3, a4, tag)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 8 ---------------------------------------------------------------- rough numbers
        with self.voiceover(SAY[7]) as vo:
            self.clear_bottom()
            rows = [
                ("open line ≈ 1,500 input speech tokens a minute", "≈ $0.0045 / min"),
                ("a minute of Nova speaking", "≈ $0.018"),
                ("a 2-minute call with 30 s of answer", "≈ 1–2 cents"),
                ("each lookup's two searches", "a fraction of a cent"),
            ]
            lines = VGroup()
            for i, (l, r) in enumerate(rows):
                y = -0.85 - i * 0.48
                lt = serif(l, 22)
                rt = mono(r, 22, COST_C)
                lt.move_to([0, y, 0]).align_to([-5.8, 0, 0], LEFT)
                rt.move_to([0, y, 0]).align_to([2.0, 0, 0], LEFT)
                lines.add(VGroup(lt, rt))
            tags = VGroup(source_tag("notes", "rates for Nova 2 Sonic"),
                          inferred("arithmetic"),
                          chip("the real bill: E10", COST_C, size=20, mono_font=False, fill=0.1)
                          ).arrange(RIGHT, buff=0.25)
            tags.move_to([0, -3.0, 0])
            self.play(FadeIn(tags), run_time=0.5)
            vo.wait_until("An open line")
            self.play(FadeIn(lines[0], shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("and a minute of Nova")
            self.play(FadeIn(lines[1], shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("So a two minute call")
            self.play(FadeIn(lines[2], shift=RIGHT * 0.2), run_time=0.5)
            self.play(Indicate(lines[2][1], color=COST_C), run_time=0.6)
            vo.wait_until("Each lookup")
            self.play(FadeIn(lines[3], shift=RIGHT * 0.2), Indicate(self.coins, color=COST_C), run_time=0.6)
            vo.wait_until("Episode 10")
            self.play(Indicate(tags[2], color=COST_C), run_time=0.6)
            self.bottom = VGroup(lines, tags)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 9 ---------------------------------------------------------------- scorecard
        with self.voiceover(SAY[8]) as vo:
            self.clear_bottom()
            q = serif("Who decides what you hear?", 26, QUESTION_C).move_to([-2.6, -0.82, 0])
            self.play(FadeIn(q), run_time=0.5)

            def column(head, items, color, x):
                h = sans(head, 22, color)
                body = VGroup(*[serif(s, 22) for s in items]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
                g = VGroup(h, body).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
                if g.width > 3.7:
                    g.scale_to_fit_width(3.7)
                bg = RoundedRectangle(width=3.95, height=1.95, corner_radius=0.12, stroke_color=color,
                                      stroke_width=2).set_fill(color, 0.06).move_to([x, -2.05, 0])
                g.move_to(bg).align_to(bg, UP).shift(DOWN * 0.18)
                return VGroup(bg, g)

            c1 = column("Nova decides", ["look up or not", "the arguments", "the wording"], NOVA_C, -4.2)
            c2 = column("Bedrock decides", ["which chunks are near"], NOVA_C, 0.0)
            c3 = column("our code decides", ["everything else:", "stages 12, 14, 15", "+ the callback gate"],
                        WEB_C, 4.2)
            vo.wait_until("Nova decides")
            self.play(FadeIn(c1), *[Indicate(self.cells[n - 1], color=NOVA_C) for n in (7, 8, 18)], run_time=0.9)
            vo.wait_until("Bedrock decides")
            self.play(FadeIn(c2), Indicate(self.cells[12], color=NOVA_C), run_time=0.8)
            vo.wait_until("Our code decides")
            self.play(FadeIn(c3), run_time=0.6)
            vo.wait_until("twelve, fourteen")
            hl = VGroup(*[SurroundingRectangle(self.cells[n - 1], color=QUESTION_C, buff=0.06, stroke_width=3)
                          for n in (12, 14, 15)])
            self.play(Create(hl), run_time=0.7)
            vo.wait_until("And because a lookup")
            foot = mono("just smoke --expect-tool: a lookup is not guaranteed", 20, S.GREY).move_to([0, -3.32, 0])
            self.play(FadeOut(q), FadeIn(foot), run_time=0.5)
            self.bottom = VGroup(c1, c2, c3, foot, hl)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 10 --------------------------------------------------------------- milestones; the mock switch
        with self.voiceover(SAY[9]) as vo:
            self.clear_bottom()
            m2 = chip("M2 · built this path", WEB_C, size=22, mono_font=False, fill=0.1)
            m3 = chip("M3 · a key and a reranker on 11 and 14", WEB_C, size=22, mono_font=False, fill=0.1)
            m4 = chip("M4 · runnable without AWS", CARD_C, size=22, mono_font=False, fill=0.1)
            ribbon = VGroup(m2, m3, m4).arrange(RIGHT, buff=0.25)
            if ribbon.width > 12.4:
                ribbon.scale_to_fit_width(12.4)
            ribbon.move_to([0, -0.95, 0])
            self.play(FadeIn(m2, shift=RIGHT * 0.2), Indicate(path, color=WEB_C), run_time=0.8)
            vo.wait_until("Milestone 3")
            r11 = SurroundingRectangle(self.cells[10], color=WEB_C, buff=0.06)
            r14 = SurroundingRectangle(self.cells[13], color=WEB_C, buff=0.06)
            self.play(FadeIn(m3, shift=RIGHT * 0.2), Create(r11), Create(r14), run_time=0.8)
            vo.wait_until("Milestone 4")
            self.play(FadeIn(m4, shift=RIGHT * 0.2), FadeOut(r11), FadeOut(r14), run_time=0.6)
            # the mock switch
            sw_bg = RoundedRectangle(width=1.0, height=0.46, corner_radius=0.23, stroke_color=S.GREY,
                                     stroke_width=2).set_fill(S.GREY_DARKER, 1)
            knob = Dot(radius=0.16, color=S.GREY).move_to(sw_bg.get_left() + RIGHT * 0.23)
            sw_l = VGroup(mono("mock", 22, S.WHITE))
            switch = VGroup(sw_bg, knob, sw_l)
            sw_l.next_to(sw_bg, RIGHT, buff=0.2)
            switch.move_to([-3.4, -2.05, 0])
            self.play(FadeIn(switch), run_time=0.4)
            vo.wait_until("the AWS stages are played")
            aws_cells = [self.cells[n - 1] for n in (3, 6, 7, 8, 13, 17, 18)]
            dashed = [DashedVMobject(c.sq.copy().set_fill(opacity=0), num_dashes=12) for c in aws_cells]
            fakes = VGroup(*[mono("FAKE", 20, ERR_C).rotate(0.35).move_to(c.get_center() + DOWN * 0.02)
                             for c in aws_cells])
            for f in fakes:
                f.scale_to_fit_width(CELL + 0.1)
            self.play(knob.animate.move_to(sw_bg.get_right() + LEFT * 0.23).set_color(CARD_C),
                      sw_bg.animate.set_stroke(CARD_C), run_time=0.4)
            self.play(*[FadeOut(c.sq) for c in aws_cells], *[FadeIn(d) for d in dashed],
                      *[c.num.animate.set_opacity(0.35) for c in aws_cells], run_time=0.6)
            self.play(LaggedStart(*[FadeIn(f, scale=1.4) for f in fakes], lag_ratio=0.12), run_time=0.9)
            vo.wait_until("so a robot")
            robot = chip("testable by a robot → E11", CARD_C, size=22, mono_font=False, fill=0.1)
            robot.next_to(switch, RIGHT, buff=0.8)
            self.play(FadeIn(robot, shift=LEFT * 0.2), run_time=0.5)
            self.bottom = VGroup(ribbon, switch, robot)
            self.fake = VGroup(*dashed, fakes)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 11 --------------------------------------------------------------- test yourself; final walk
        with self.voiceover(SAY[10]) as vo:
            self.clear_bottom()
            # back to the real strip (mock off) for the final picture
            self.play(FadeOut(self.fake), *[FadeIn(self.cells[n - 1].sq) for n in (3, 6, 7, 8, 13, 17, 18)],
                      *[self.cells[n - 1].num.animate.set_opacity(1) for n in (3, 6, 7, 8, 13, 17, 18)],
                      run_time=0.5)
            head = sans("TEST YOURSELF", 22, QUESTION_C)
            qtxt = VGroup(serif("Nova “calls” lookup_program_info.", 24),
                          serif("Who opens the HTTP connection, from which container, to which address?", 24)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            more = serif("answers + eight more questions: in the exercises", 20, S.GREY)
            inner = VGroup(head, qtxt, more).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            if inner.width > 11.6:
                inner.scale_to_fit_width(11.6)
            bg = RoundedRectangle(width=inner.width + 0.5, height=inner.height + 0.4, corner_radius=0.12,
                                  stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            card = VGroup(bg, inner.move_to(bg)).move_to([0, -1.95, 0])
            self.play(FadeIn(card), self.tok.animate.move_to(self.cells[0].get_center() + TOK_UP), run_time=0.6)
            vo.wait_until("The answers")
            self.play(Indicate(self.cells[9], color=QUESTION_C), run_time=0.6)
            vo.wait_until("Next time")
            nxt = chip("next · E5: the AWS account behind all of this", NOVA_C, size=20, mono_font=False,
                       fill=0.1).move_to([0, -3.35, 0])
            self.play(FadeIn(nxt), run_time=0.4)
            # the token walks the whole strip in the time left
            left = max(2.0, vo.remaining() - 0.4)
            step_t = left / 18
            for n in range(2, 20):
                self.play(self.tok.animate.move_to(self.cells[n - 1].get_center() + TOK_UP), run_time=step_t,
                          rate_func=smooth)
        self.wait(1.2)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
