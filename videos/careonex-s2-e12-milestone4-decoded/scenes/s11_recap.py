"""S11 · Season recap: the whole thing lit.

1. V-Q JourneyStrip (from E4's brief table, stages 1-19; E4 not rendered yet, so drawn here without changes to
   its stage list): cells coloured by where they run (browser / web / retrieve / AWS). The YELLOW token walks it;
   stamps: M2 under all 19; M3 on 11 (the key) and 14 (the reranker, dashed: deployed only); M4 on 1, 2, 9, 16
   with one label each; dashed FAKE-able outlines on 3, 6-8, 12-13, 17-19.
2. "The same kind of answer, three ways of asking" on a calendar ribbon: M2 10-20 a terminal card (the JACC CLI
   sample run, 3 passages, 1,193 ms; docs/milestone2/sample-run/README.md:13), M3 11-12 a PINK envelope to
   https://<SERVICE_URL> with x-api-key, rerank_status used, 545 ms (src/retrieve/API.md:200-243; KB id never
   drawn), M4 11-23 a PINK envelope to localhost:8080, mock, 14 bundled passages, rerank_status not_requested
   (retriever.py:64; MEASURED in E6/E4).
3. The layer cake fully lit with the dashed M5 layer; episode chips land on their layers.
4. Callback to E0's guess. 5. The S02 sentence + "Test yourself" card; hold 4 s; fade out.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, M5_C, NARRATION, ROUTE_C, chip, clear, ep_chip, mono, sans, serif,
                    source_tag, terminal, token)

SAY = NARRATION["S11"]

LANE_C = {"browser": S.WHITE, "web": S.BLUE, "retrieve": S.TEAL, "AWS": S.ORANGE}
STAGES = [  # (number, short name, where it mainly runs) — E4 BRIEF S13 table
    (1, "press\nStart", "browser"), (2, "socket\n+ Origin", "web"), (3, "Nova\nopens", "AWS"),
    (4, "ready", "web"), (5, "you\nspeak", "browser"), (6, "audio\nin", "AWS"), (7, "words\nback", "AWS"),
    (8, "toolUse", "AWS"), (9, "record\n+ task", "web"), (10, "HTTP\nPOST", "web"),
    (11, "key +\nform", "retrieve"), (12, "find\nthe KB", "retrieve"), (13, "Bedrock\nsearch", "AWS"),
    (14, "our\nrules", "retrieve"), (15, "voice\nshaping", "web"), (16, "source\ncards", "browser"),
    (17, "result\nto Nova", "AWS"), (18, "Nova\nspeaks", "AWS"), (19, "end", "browser"),
]
FAKE_GROUPS = [(3, 3), (6, 8), (12, 13), (17, 19)]
CW, CH, GAP = 1.15, 1.05, 0.1


def cell(n, name, lane):
    col = LANE_C[lane]
    r = RoundedRectangle(width=CW, height=CH, corner_radius=0.08, stroke_color=col, stroke_width=2.2)
    r.set_fill(col, 0.06)
    num = mono(str(n), 20, S.GREY).move_to(r.get_corner(UL) + RIGHT * 0.22 + DOWN * 0.18)
    lab = sans(name, 20, S.WHITE)
    if lab.width > CW - 0.1:
        lab.scale_to_fit_width(CW - 0.1)
    lab.move_to(r.get_center() + DOWN * 0.13)
    g = VGroup(r, num, lab)
    g.frame, g.num, g.lab = r, num, lab
    return g


def stamp_chip(text, color, dashed=False):
    c = chip(text, color=color, size=20, fill=0.25)
    if dashed:
        d = DashedVMobject(c.bg.copy(), num_dashes=16)
        c.bg.set_stroke(opacity=0)
        c.add(d)
    return c


def envelope(lines, width=4.2, color=ROUTE_C):
    body = VGroup(*[mono(t, 20) for t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    if body.width > width - 0.3:
        body.scale_to_fit_width(width - 0.3)
    h = body.height + 0.85
    r = Rectangle(width=width, height=h, stroke_color=color, stroke_width=2.5).set_fill(color, 0.06)
    flap = VMobject(stroke_color=color, stroke_width=2).set_points_as_corners(
        [r.get_corner(UL), r.get_top() + DOWN * 0.38, r.get_corner(UR)])
    body.move_to(r).align_to(r, DOWN).shift(UP * 0.2).align_to(r, LEFT).shift(RIGHT * 0.15)
    return VGroup(r, flap, body)


class Recap(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the journey strip, lit
        with self.voiceover(SAY[0]) as vo:
            ttl = serif("One question, 19 stages", 30).move_to([-3.9, 3.25, 0])
            legend = VGroup()
            for lane, col in LANE_C.items():
                sw = RoundedRectangle(width=0.32, height=0.24, corner_radius=0.04, stroke_color=col, stroke_width=2)
                legend.add(VGroup(sw, sans(lane, 20, col)).arrange(RIGHT, buff=0.1))
            fk = DashedVMobject(RoundedRectangle(width=0.32, height=0.24, corner_radius=0.04, stroke_color=S.WHITE,
                                                 stroke_width=2), num_dashes=8)
            legend.add(VGroup(fk, sans("FAKE-able", 20, S.GREY)).arrange(RIGHT, buff=0.1))
            legend.arrange(RIGHT, buff=0.3).move_to([2.6, 3.25, 0])
            cells = VGroup(*[cell(*s) for s in STAGES])
            rowA = VGroup(*cells[:10]).arrange(RIGHT, buff=GAP).move_to([0, 1.55, 0])
            rowB = VGroup(*cells[10:]).arrange(RIGHT, buff=GAP).move_to([0, -0.55, 0])
            self.play(Write(ttl), FadeIn(legend), run_time=0.9)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cells], lag_ratio=0.06), run_time=1.8)

            vo.wait_until("Follow the question")
            tok = token(radius=0.11).move_to(cells[0].frame.get_left() + LEFT * 0.2)
            self.play(FadeIn(tok, scale=0.5), run_time=0.2)
            for c in cells:
                self.play(tok.animate.move_to(c.frame.get_center() + UP * 0.32),
                          c.frame.animate.set_fill(opacity=0.3), run_time=0.28, rate_func=linear)
            self.play(FadeOut(tok, scale=0.5), run_time=0.2)

            vo.wait_until("Milestone 2 built")
            bars = VGroup(*[Line(c.frame.get_corner(DL) + DOWN * 0.09 + RIGHT * 0.05,
                                 c.frame.get_corner(DR) + DOWN * 0.09 + LEFT * 0.05,
                                 stroke_color=CODE_C, stroke_width=6) for c in cells])
            leg_rows = VGroup()
            r_m2 = VGroup(stamp_chip("M2", CODE_C), serif("built every stage (the blue bar)", 22))
            r_m3 = VGroup(stamp_chip("M3", AWS_C),
                          serif("11 the API key on the cloud address · 14 the reranker, deployed only", 22))
            r_m4a = VGroup(stamp_chip("M4", S.YELLOW), serif("1 page states + mock badge · 2 Origin check → 403", 22))
            r_m4b = serif("9 lookup indicator · 16 source cards with test ids", 22)
            for r in (r_m2, r_m3, r_m4a):
                r.arrange(RIGHT, buff=0.2)
            leg_rows.add(r_m2, r_m3, r_m4a, r_m4b)
            leg_rows.arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to([0, -2.45, 0])
            r_m4b.align_to(r_m4a[1], LEFT)
            self.play(LaggedStart(*[Create(b) for b in bars], lag_ratio=0.05), FadeIn(r_m2), run_time=1.4)

            vo.wait_until("Milestone 3 added")
            m3 = [stamp_chip("M3", AWS_C).next_to(cells[10], UP, buff=0.08),
                  stamp_chip("M3", AWS_C, dashed=True).next_to(cells[13], UP, buff=0.08)]
            self.play(FadeIn(m3[0], shift=DOWN * 0.3), FadeIn(r_m3[0]), run_time=0.5)
            self.play(FadeIn(r_m3[1]), run_time=0.4)
            vo.wait_until("and the reranker")
            self.play(FadeIn(m3[1], shift=DOWN * 0.3), run_time=0.5)

            vo.wait_until("Milestone 4 stamped")
            m4 = {n: stamp_chip("M4", S.YELLOW).next_to(cells[n - 1], UP, buff=0.08) for n in (1, 2, 9, 16)}
            self.play(FadeIn(r_m4a[0]), run_time=0.3)
            r_m4a_parts = r_m4a[1]
            for a, n in [("the page states", 1), ("the origin check", 2), ("the lookup indicator", 9),
                         ("and the source cards", 16)]:
                vo.wait_until(a)
                anims = [FadeIn(m4[n], shift=DOWN * 0.3), Indicate(cells[n - 1].frame, color=S.YELLOW)]
                if n == 1:
                    anims.append(FadeIn(r_m4a_parts))
                if n == 9:
                    anims.append(FadeIn(r_m4b))
                self.play(*anims, run_time=0.5)

            vo.wait_until("Every dashed outline")
            outlines = VGroup()
            for a, b in FAKE_GROUPS:
                grp = VGroup(*[cells[i - 1].frame for i in range(a, b + 1)])
                outlines.add(DashedVMobject(SurroundingRectangle(grp, buff=0.045, corner_radius=0.1,
                                                                 stroke_color=S.WHITE, stroke_width=2.5),
                                            num_dashes=24 * (b - a + 1)))
            self.play(LaggedStart(*[Create(o) for o in outlines], lag_ratio=0.25), run_time=1.4)
            self.wait(vo.remaining(0.3))
        clear(self, 0.7)

        # 2 ---------------------------------------------------------------- three ways of asking
        with self.voiceover(SAY[1]) as vo:
            head = serif("The same kind of answer, three ways of asking", 32).to_edge(UP, buff=0.45)
            self.play(Write(head), run_time=1.0)
            ribbon = Line([-6.3, -2.95, 0], [6.3, -2.95, 0], stroke_color=S.GREY, stroke_width=2)
            xs = [-4.35, 0.0, 4.35]
            dates = ["10-20", "11-12", "11-23 →"]
            ticks = VGroup(*[Line([x, -3.05, 0], [x, -2.85, 0], stroke_color=S.GREY, stroke_width=2) for x in xs])
            dlabs = VGroup(*[mono(d, 20, S.GREY).move_to([x, -3.3, 0]) for d, x in zip(dates, xs)])
            self.play(Create(ribbon), FadeIn(ticks), FadeIn(dlabs), run_time=0.8)

            term = terminal(['$ careonex-retrieve', '  query "What is the', '  income limit for the',
                             '  JACC program?"', '  --program JACC', '  --top-k 3'], title="M2 · CLI")
            term[2].become(sans("M2 · CLI", 20, S.GREY).move_to(term[2]))
            env3 = envelope(["POST https://", "  <SERVICE_URL>/retrieve", "x-api-key: <key>",
                             '"program": "MLTSS"', '"rerank_status": "used"', '"rerank_latency_ms": 545'])
            env4 = envelope(["POST localhost:8080", "  /retrieve", "mock · 14 passages",
                             '"program": "MLTSS"', '"rerank_mode": "none"', '"rerank_status":',
                             '    "not_requested"'])
            heads = [serif("October · a command line", 22), serif("November · a cloud address", 22),
                     serif("now · a laptop address", 22)]
            results = [VGroup(serif("3 passages · 1,193 ms", 22, S.GREEN),
                              serif("same JSON, no rerank fields", 20, S.GREY)),
                       VGroup(serif("reranker used · 545 ms", 22, S.GREEN), serif("API key + cloud address", 20, S.GREY)),
                       VGroup(serif("no AWS called", 22, S.GREEN), serif("rerank: not_requested", 20, S.GREY))]
            tags = [source_tag("notes"), source_tag("notes"), source_tag("measured")]
            cols = []
            for i, (card, hd, res, tg) in enumerate(zip([term, env3, env4], heads, results, tags)):
                res.arrange(DOWN, buff=0.08)
                col = VGroup(hd, card, res, tg).arrange(DOWN, buff=0.18)
                col.move_to([xs[i], -0.15, 0])
                col.align_to(head, DOWN).shift(DOWN * (col.height + 0.3))
                cols.append(col)
            tok = token(radius=0.12).move_to([-6.2, -2.95, 0])
            self.play(FadeIn(tok), run_time=0.2)
            for i, a in enumerate(["In October", "In November", "Now, a laptop"]):
                vo.wait_until(a)
                self.play(tok.animate.move_to([xs[i], -2.95, 0]), run_time=0.6)
                hd, card, res, tg = cols[i]
                self.play(FadeIn(hd), GrowFromPoint(card, [xs[i], -2.95, 0]), run_time=0.8)
                if i == 0:
                    self.play(LaggedStart(*[FadeIn(r) for r in card.rows], lag_ratio=0.3), run_time=0.9)
                self.play(FadeIn(res, shift=UP * 0.15), FadeIn(tg), run_time=0.5)
            self.wait(vo.remaining(0.3))
        clear(self, 0.7)

        # 3 ---------------------------------------------------------------- the cake, episode by episode
        CW2, CH2 = 5.8, 0.5
        with self.voiceover(SAY[2]) as vo:
            ttl3 = serif("The whole season, one layer at a time", 32).to_edge(UP, buff=0.45)
            spec = [("account", S.GREY, False, ["E5"]),
                    ("M2 · library + app", CODE_C, False, ["E2", "E3", "E4", "E6"]),
                    ("M3 · the cloud", AWS_C, True, ["E7", "E8", "E9", "E10"]),
                    ("M4 · packaging + robot", S.YELLOW, False, ["E6", "E11"])]
            layers = VGroup()
            chipsets = []
            for lab, col, dashed_right, eps in spec:
                if dashed_right:
                    a = Rectangle(width=CW2 / 2, height=CH2, stroke_color=col, stroke_width=2).set_fill(col, 0.18)
                    b = DashedVMobject(Rectangle(width=CW2 / 2, height=CH2, stroke_color=col, stroke_width=2),
                                       num_dashes=26)
                    fr = VGroup(a, b).arrange(RIGHT, buff=0)
                else:
                    fr = Rectangle(width=CW2, height=CH2, stroke_color=col, stroke_width=2).set_fill(col, 0.18)
                t = serif(lab, 20).move_to(fr).align_to(fr, LEFT).shift(RIGHT * 0.15)
                layers.add(VGroup(fr, t))
                chipsets.append(eps)
            m5f = DashedVMobject(Rectangle(width=CW2, height=CH2, stroke_color=M5_C, stroke_width=2), num_dashes=60)
            layers.add(VGroup(m5f, serif("M5 · next", 20, M5_C).move_to(m5f).align_to(m5f, LEFT).shift(RIGHT * 0.15)))
            layers.arrange(UP, buff=0.06).move_to([0, -1.0, 0])
            e12 = chip("E12 · the stranger's path, tying them together", color=S.WHITE, size=20, mono_font=False)
            e12.next_to(layers, UP, buff=0.14)
            chip_groups = []
            for i, eps in enumerate(chipsets):
                g = VGroup(*[ep_chip(e) for e in eps]).arrange(RIGHT, buff=0.08)
                g.move_to(layers[i][0]).align_to(layers[i][0], RIGHT).shift(LEFT * 0.1)
                chip_groups.append(g)
            self.play(Write(ttl3), LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in layers], lag_ratio=0.15),
                      run_time=1.5)
            for i, a in enumerate(["The account and its badge", "The library and the app", "The cloud that came",
                                   "The packaging and the robot"]):
                vo.wait_until(a)
                self.play(layers[i][0].animate.set_fill(opacity=0.38) if i != 2 else layers[i][0][0].animate.set_fill(opacity=0.38),
                          LaggedStart(*[FadeIn(c, shift=DOWN * 0.4) for c in chip_groups[i]], lag_ratio=0.2),
                          run_time=0.8)
            vo.wait_until("And the stranger's path")
            self.play(FadeIn(e12, shift=DOWN * 0.4), run_time=0.8)
            self.wait(vo.remaining(0.3))
        cake = VGroup(layers, *chip_groups, e12)

        # 4 ---------------------------------------------------------------- E0's guess, answered
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(ttl3), cake.animate.move_to([-3.5, -1.55, 0]), run_time=0.9)
            q = serif("E0: which episode was\nwhich milestone?", 26, S.YELLOW)
            ans = VGroup(serif("M4 = its own thing.", 26),
                         serif("Not a new technology:", 24, S.GREY),
                         serif("how a stranger starts,", 24),
                         serif("checks and understands it.", 24)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            inner = VGroup(q, ans).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
            box = SurroundingRectangle(inner, buff=0.3, corner_radius=0.14, stroke_color=S.WHITE, stroke_width=2)
            card = VGroup(box, inner).move_to([3.3, 0.3, 0])
            self.play(Create(box), FadeIn(q), run_time=0.8)
            vo.wait_until("Milestone 4 turned out")
            self.play(FadeIn(ans[0]), Indicate(layers[3], color=S.YELLOW, scale_factor=1.03), run_time=0.8)
            vo.wait_until("Not a new technology")
            self.play(FadeIn(ans[1]), run_time=0.4)
            self.play(FadeIn(ans[2]), FadeIn(ans[3]), run_time=0.6)
            self.wait(vo.remaining(0.3))

        # 5 ---------------------------------------------------------------- the sentence + Test yourself
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(card), run_time=0.5)
            sent = VGroup(serif("A stranger can", 22, S.GREY),
                          serif("start it with one command,", 22),
                          serif("use it through a finished page,", 22),
                          serif("trust it: a robot checks every change,", 22),
                          serif("explain it: one document, one talk.", 22, S.YELLOW)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            sent.next_to(cake, UP, buff=0.4).align_to(cake, LEFT)
            qs = [["Say M4 in one sentence."],
                  ["Which two containers start on just demo?", "Which two AWS pieces does mock replace?"],
                  ["Which proof was planned, not committed?"],
                  ["Which file shows the page talks over", "one WebSocket?"],
                  ["One design.md line that doesn't match", "the code, and its fix?"],
                  ["Where did the M3 service go, when, why?"],
                  ["What must be true of the hash on Canvas?"],
                  ["What does M5 need that CI doesn't have?"]]
            qlines = VGroup()
            for i, ls in enumerate(qs):
                body = VGroup(*[serif(t, 20) for t in ls]).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
                n = serif(str(i + 1), 20, S.YELLOW)
                row = VGroup(n, body).arrange(RIGHT, buff=0.2, aligned_edge=UP)
                qlines.add(row)
            qlines.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            thead = serif("Test yourself", 28, S.YELLOW)
            tfoot = serif("answers: exercises.md, in this episode's folder", 20, S.GREY)
            tin = VGroup(thead, qlines, tfoot).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
            if tin.width > 6.0:
                tin.scale_to_fit_width(6.0)
            tbox = SurroundingRectangle(tin, buff=0.25, corner_radius=0.14, stroke_color=S.YELLOW, stroke_width=2)
            tcard = VGroup(tbox, tin).move_to([3.3, 0.2, 0])
            for i, a in enumerate(["A stranger can start", "use it through", "and trust it", "All of it"]):
                vo.wait_until(a)
                ms = [sent[0], sent[1]] if i == 0 else [sent[i + 1]]
                self.play(*[FadeIn(m, shift=RIGHT * 0.2) for m in ms], run_time=0.6)
            vo.wait_until("Test yourself")
            self.play(Create(tbox), FadeIn(thead), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(l) for l in qlines], lag_ratio=0.12), run_time=1.6)
            self.play(FadeIn(tfoot), run_time=0.4)
            self.wait(vo.remaining(0.3))
        self.wait(4.0)
        clear(self, 1.0)
