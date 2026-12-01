"""S02 · One request, three milestones (ThreeEnvelopes).

The calendar ribbon draws (first time) with three envelope pins: 10-20 (M2), 11-11 (M3), 11-23 -> today (M4).
Each envelope opens in turn (JSON re-typed and trimmed; the KB id is always the placeholder <KB_ID>), with the
writer that produced it on the right. Then: the latency numbers are not a race; the shared fields form one band,
"the contract"; one Python result with three ways in; ponder P2; the two give-away fields.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, DATA_C, ENV_M3, ENV_M4, LAPTOP_C, NARRATION, QUERY_C, STALE_C, URL_C, aws,
                    container, doc_glyph, evidence_tag, fargate_task, laptop, mono, pause_and_ponder, ribbon, sans,
                    see_chips, serif, tag_box, terminal, text_panel)

SAY = NARRATION["S02"]

ENV_M2 = [
    '{',
    '  "query": "…for the JACC program?",',
    '  "knowledge_base_id": "<KB_ID>",',
    '  "filter": {"orAll": [ … "JACC" … ]},',
    '  "top_k": 3,',
    '  "latency_ms": 1193,',
    '  "passages": [ …3… ],',
    '  "search_mode": "baseline",',
    '  "planning_latency_ms": …,',
    '  "parent_fetch_latency_ms": …,',
    '  "expansion_status": …',
    '}',
]

# compact envelopes for the line-up: rows 0-3 shared (the contract), 4-5 the KB id, 6-7 rerank_status
COMPACT = {
    "M2": ['"query": "…JACC…"', '"top_k": 3', '"latency_ms": 1193', '"passages": […3…]',
           '"knowledge_base_id":', '   "<KB_ID>"', '', ''],
    "M3": ['"query": "…MLTSS…"', '"top_k": 5', '"latency_ms": 412', '"passages": […5…]',
           '"knowledge_base_id":', '   "<KB_ID>"', '"rerank_status":', '   "used"'],
    "M4": ['"query": "…MLTSS…"', '"top_k": 5', '"latency_ms": 0', '"passages": […5…]',
           '"knowledge_base_id":', '   "mock"', '"rerank_status":', '   "not_requested"'],
}
HEADS = {"M2": "M2 · 10-20 · laptop CLI", "M3": "M3 · 11-11 · HTTPS", "M4": "M4 · today · FAKE on laptop"}


def make_env(lines, size=20, width=None, colors=None, t2c=None) -> VGroup:
    """A paper envelope: a flap triangle over a JSON panel. .flap, .panel, .rows."""
    panel = text_panel(lines, size=size, width=width, colors=colors, t2c=t2c, border=S.GREY)
    w = panel.bg.width
    top = panel.bg.get_top()
    flap = Polygon(top + LEFT * w / 2, top + RIGHT * w / 2, top + UP * 0.4, stroke_color=S.GREY,
                   stroke_width=2).set_fill(S.GREY_DARKER, 1)
    g = VGroup(flap, panel)
    g.flap, g.panel, g.rows = flap, panel, panel.rows
    return g


def pin_icon(color=S.GREY) -> VGroup:
    r = Rectangle(width=0.44, height=0.3, stroke_color=color, stroke_width=2).set_fill(S.BG, 1)
    v = VMobject(stroke_color=color, stroke_width=2).set_points_as_corners(
        [r.get_corner(UL), r.get_center() + DOWN * 0.03, r.get_corner(UR)])
    return VGroup(r, v)


def padlock(color=URL_C, h=0.34) -> VGroup:
    body = RoundedRectangle(width=h * 1.05, height=h * 0.75, corner_radius=0.04, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.4)
    shackle = Arc(radius=h * 0.32, start_angle=0, angle=PI, stroke_color=color, stroke_width=2.5)
    shackle.next_to(body, UP, buff=0)
    return VGroup(body, shackle)


def ftask(name: str = "retrieve", width: float = 2.3, height: float = 0.95) -> VGroup:
    """BLUE container in a dashed ORANGE outline tagged FARGATE TASK (label 20 pt)."""
    box = container(name, None, width=width, height=height, name_size=24)
    r = RoundedRectangle(width=width + 0.36, height=height + 0.36, corner_radius=0.15, stroke_color=AWS_C,
                         stroke_width=2.5).move_to(box)
    out = DashedVMobject(r, num_dashes=50)
    lab = sans("FARGATE TASK", 20, AWS_C).next_to(out, UP, buff=0.06).align_to(out, LEFT)
    g = VGroup(out, box, lab)
    g.box, g.outline = box, out
    return g


def fix_title(term: VGroup, title: str) -> VGroup:
    new = sans(title, 20, S.GREY).move_to(term[2])
    term.submobjects[2] = new
    return term


def fix_laptop(lap: VGroup, label: str) -> VGroup:
    new = sans(label.upper(), 20, S.GREY).move_to(lap.label)
    lap.submobjects[2] = new
    lap.label = new
    return lap


def head_line(date: str, ms: str, what: str) -> VGroup:
    return VGroup(mono(date, 26, QUERY_C), mono(ms, 26, S.WHITE), serif(what, 28, S.WHITE)).arrange(RIGHT, buff=0.3)


def term_in(scene, term, run_time=0.9):
    scene.play(FadeIn(term[0]), FadeIn(term[1]), FadeIn(term[2]), FadeIn(term.body.bg), run_time=0.4)
    scene.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in term.rows], lag_ratio=0.2), run_time=run_time)


def open_env(scene, env, run_time=1.4):
    """The envelope arrives closed (flap only + panel outline), the flap flips up, the JSON rows slide out."""
    scene.play(FadeIn(env.flap), FadeIn(env.panel.bg), run_time=0.4)
    scene.play(env.flap.animate.set_fill(S.GREY_DARK, 1), run_time=0.2)
    scene.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.08) for r in env.rows], lag_ratio=0.08), run_time=run_time)


class ThreeEnvelopes(VoiceScene):
    def construct(self):
        rb = ribbon(size=22)
        pins = {}
        for d in ("10-20", "11-11", "11-23"):
            pins[d] = pin_icon().move_to([rb.x(d), -2.15, 0])

        # 1 ------------------------------------------------------------ the puzzle; the ribbon (first time)
        with self.voiceover(SAY[0]) as vo:
            t1 = serif("Here is a puzzle.", 40).move_to([0, 2.2, 0])
            t2 = VGroup(serif("same kind of question", 30), serif("·", 30, S.GREY), serif("three apps", 30),
                        serif("·", 30, S.GREY), serif("three points in time", 30)).arrange(RIGHT, buff=0.25)
            t2.next_to(t1, DOWN, buff=0.5)
            self.play(FadeIn(t1), run_time=0.6)
            self.play(Create(rb[0]), FadeIn(VGroup(*rb[1:])), run_time=1.4)
            vo.wait_until("The same kind of question")
            self.play(FadeIn(t2, shift=UP * 0.1), run_time=0.7)
            for d in ("10-20", "11-11", "11-23"):
                self.play(FadeIn(pins[d], shift=DOWN * 0.3), run_time=0.35)
            vo.wait_until("Each answer came back")
            env_icon = make_env(['{ "query": …,', '  "passages": … }'], size=22)
            env_icon.next_to(t2, DOWN, buff=0.55)
            self.play(FadeIn(env_icon.flap), FadeIn(env_icon.panel), run_time=0.7)
            jlab = serif("a small piece of JSON", 26, S.GREY).next_to(env_icon, RIGHT, buff=0.35)
            vo.wait_until("a small piece of JSON")
            self.play(FadeIn(jlab), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(t1, t2, env_icon, jlab)), run_time=0.5)

        # 2 ------------------------------------------------------------ 10-20 · M2 · a laptop CLI
        with self.voiceover(SAY[1]) as vo:
            self.play(rb.cursor.animate.move_to(rb.cursor_at("10-20")), Indicate(pins["10-20"], color=QUERY_C),
                      run_time=0.9)
            hl = head_line("10-20", "M2", "a laptop CLI").to_corner(UR, buff=0.6)
            env = make_env(ENV_M2, colors={8: S.GREY_DARK, 9: S.GREY_DARK, 10: S.GREY_DARK}, t2c={"<KB_ID>": S.GREY})
            env.to_corner(UL, buff=0.6)
            self.play(FadeIn(hl), run_time=0.5)
            term = fix_title(terminal(['$ careonex-retrieve query \\', '  "What is the income limit',
                                       '   for the JACC program?" \\', '  --program JACC --top-k 3'],
                                      title="terminal · M2 sample run", size=20), "terminal · M2 sample run")
            term.move_to([3.55, 2.85 - term.height / 2, 0])
            vo.wait_until("A laptop asked")
            term_in(self, term)
            lap = laptop(width=1.6, height=0.8, label="laptop")
            lap.remove(lap.label)
            lap.shift(np.array([1.5, 0.25, 0]) - lap.screen.get_center())
            lap_p = mono("$ _", 22, S.WHITE).move_to(lap.screen)
            kb = aws("bedrock", "Knowledge Base", None, width=2.9, name_size=22).move_to([5.05, 0.25, 0])
            line = Arrow(lap.screen.get_right(), kb.get_left(), buff=0.1, color=S.GREY, stroke_width=3,
                         tip_length=0.15)
            nolab = serif("no server, no HTTP", 22, S.GREY).next_to(kb, DOWN, buff=0.12)
            self.play(FadeIn(lap), FadeIn(lap_p), FadeIn(kb), run_time=0.6)
            self.play(GrowArrow(line), FadeIn(nolab), run_time=0.6)
            dot = Dot(radius=0.08, color=S.WHITE).move_to(line.get_start())
            self.play(FadeIn(dot), run_time=0.15)
            self.play(dot.animate.move_to(kb.get_left()), run_time=0.6)
            self.play(dot.animate.move_to(lap.screen.get_right()), run_time=0.5)
            self.play(FadeOut(dot), run_time=0.15)
            vo.wait_until("To be honest")
            open_env(self, env, run_time=1.2)
            jacc = SurroundingRectangle(env.rows[1], color=S.WHITE, buff=0.05, stroke_width=2)
            self.play(Create(jacc), run_time=0.5)
            vo.wait_until("It got three passages")
            hi = VGroup(SurroundingRectangle(env.rows[5], color=S.WHITE, buff=0.04, stroke_width=2),
                        SurroundingRectangle(env.rows[6], color=S.WHITE, buff=0.04, stroke_width=2))
            self.play(ReplacementTransform(jacc, hi), run_time=0.6)
            tags = VGroup(evidence_tag("notes"), evidence_tag("measured")).arrange(RIGHT, buff=0.2)
            tags.move_to([4.6, -1.72, 0])
            self.play(FadeIn(tags), run_time=0.4)
            vo.wait_until("Notice what is missing")
            slot = DashedVMobject(RoundedRectangle(width=3.6, height=0.75, corner_radius=0.1, stroke_color=S.GREY,
                                                   stroke_width=2), num_dashes=36)
            slot_t = VGroup(mono("rerank_*", 22, S.GREY), serif("not born yet", 22, S.GREY)).arrange(RIGHT, buff=0.25)
            slot.move_to([4.4, -1.08, 0])
            slot_t.move_to(slot)
            self.play(FadeOut(hi), Create(slot), FadeIn(slot_t), run_time=0.8)
            vo.wait_until("And three of these October fields")
            br = Brace(VGroup(env.rows[8], env.rows[9], env.rows[10]), RIGHT, color=S.GREY, buff=0.12)
            br.next_to(env.panel.bg, RIGHT, buff=0.08).match_y(VGroup(env.rows[8], env.rows[10]))
            ret = serif("retired later", 24, S.GREY).next_to(br, RIGHT, buff=0.12)
            self.play(FadeOut(tags), GrowFromCenter(br), FadeIn(ret), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(hl, env, term, lap, lap_p, kb, line, nolab, slot, slot_t, br, ret)), run_time=0.6)

        # 3 ------------------------------------------------------------ 11-11 · M3 · an HTTPS address
        with self.voiceover(SAY[2]) as vo:
            self.play(rb.cursor.animate.move_to(rb.cursor_at("11-11")), Indicate(pins["11-11"], color=QUERY_C),
                      run_time=0.9)
            hl = head_line("11-11", "M3", "a rented machine").to_corner(UR, buff=0.6)
            self.play(FadeIn(hl), run_time=0.5)
            term = fix_title(terminal(['$ curl -s "$URL/retrieve" \\', '  -H "x-api-key: …" \\',
                                       "  -d '{\"query\": \"What is the",
                                       '  income limit for MLTSS in', "  New Jersey?\", \"top_k\": 5}'"],
                                      title="the request", size=20), "the request")
            term.move_to([3.55, 2.95 - term.height / 2, 0])
            term_in(self, term, run_time=0.9)
            vo.wait_until("Now the question")
            qrows = VGroup(term.rows[2], term.rows[3], term.rows[4])
            self.play(qrows.animate.set_color(QUERY_C), run_time=0.6)
            task = ftask("retrieve", width=2.0).move_to([5.2, -0.8, 0])
            lock = padlock().move_to([3.75, -0.8, 0])
            url = mono("https://<SERVICE_URL>", 20, URL_C).move_to([4.6, -1.8, 0])
            vo.wait_until("It travels over HTTPS")
            self.play(FadeIn(task), FadeIn(lock), FadeIn(url), run_time=0.7)
            path = [[2.9, term.body.bg.get_bottom()[1], 0], [2.9, -0.8, 0], lock.get_left()]
            wire = VMobject(stroke_color=URL_C, stroke_width=3).set_points_as_corners([np.array(p) for p in path])
            klab = mono("x-api-key", 20, URL_C).next_to([2.9, -0.05, 0], LEFT, buff=0.12)
            self.play(Create(wire), FadeIn(klab), run_time=0.6)
            tok = Dot(radius=0.11, color=QUERY_C).set_z_index(5).move_to(path[0])
            self.play(FadeIn(tok, scale=0.5), run_time=0.15)
            self.play(MoveAlongPath(tok, wire.copy()), run_time=1.0, rate_func=linear)
            self.play(tok.animate.move_to(task.box), run_time=0.3)
            vo.wait_until("The answer carries")
            env = make_env(ENV_M3, t2c={"$2,982": QUERY_C, "<KB_ID>": S.GREY})
            env.to_corner(UL, buff=0.6)
            self.play(FadeOut(tok), run_time=0.2)
            open_env(self, env, run_time=1.0)
            fl_lock = padlock(h=0.28).move_to(env.flap.get_center() + UP * 0.02)
            self.play(FadeIn(fl_lock), run_time=0.4)
            glow = SurroundingRectangle(VGroup(env.rows[8], env.rows[9], env.rows[10]), color=CODE_C, buff=0.06,
                                        stroke_width=3).set_fill(CODE_C, 0.12)
            new = sans("NEW", 20, CODE_C).next_to(glow, RIGHT, buff=0.12)
            self.play(FadeIn(glow), FadeIn(new), *[env.rows[i].animate.set_color(CODE_C) for i in (8, 9, 10)],
                      run_time=0.7)
            ntag = evidence_tag("notes", "src/retrieve/API.md").next_to(env, DOWN, buff=0.12).align_to(env, LEFT)
            vo.wait_until("A small model we trained")
            # three passages, re-ordered by the reranker
            ps = VGroup(*[VGroup(RoundedRectangle(width=1.2, height=0.3, corner_radius=0.05, stroke_color=S.GREY,
                                                  stroke_width=1.5).set_fill(DATA_C, 0.25),
                                 mono(f"p{i + 1}", 20, S.WHITE)) for i in range(3)])
            for p in ps:
                p[1].move_to(p[0])
            ps.arrange(DOWN, buff=0.08).move_to([1.3, -1.25, 0])
            rl = sans("RERANKER", 20, CODE_C).next_to(ps, UP, buff=0.1)
            self.play(FadeIn(ps), FadeIn(rl), run_time=0.4)
            y0, y1, y2 = (p.get_y() for p in ps)
            self.play(ps[2].animate.set_y(y0), ps[0].animate.set_y(y1), ps[1].animate.set_y(y2), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(hl, env, fl_lock, glow, new, term, task, lock, url, wire, klab, ps, rl)),
                  run_time=0.6)

        # 4 ------------------------------------------------------------ 11-23 -> today · M4 · a fake on a laptop
        with self.voiceover(SAY[3]) as vo:
            self.play(rb.cursor.animate.move_to(rb.cursor_at("11-23")), Indicate(pins["11-23"], color=QUERY_C),
                      run_time=0.7)
            self.play(rb.cursor.animate.move_to(rb.cursor_at("11-30")), run_time=0.5)
            hl = head_line("today", "M4", "a fake, on the laptop").to_corner(UR, buff=0.6)
            self.play(FadeIn(hl), run_time=0.4)
            term = fix_title(terminal(['$ just demo', '$ curl -s \\', ' http://localhost:8080/retrieve \\',
                                       "   -d '{\"query\": …, \"top_k\": 5}'"],
                                      title="the same body, to the laptop", size=20, colors={2: URL_C}),
                             "the same body, to the laptop")
            term.move_to([3.55, 2.85 - term.height / 2, 0])
            vo.wait_until("After just demo")
            term_in(self, term, run_time=0.8)
            lap = laptop(width=2.6, height=1.3, label="laptop")
            lap.remove(lap.label)
            lap.shift(np.array([4.6, -0.8, 0]) - lap.screen.get_center())
            fake = container("retrieve", None, width=2.3, height=0.9, name_size=24)
            fake_d = DashedVMobject(fake.frame.copy().set_fill(opacity=0), num_dashes=36).set_stroke(CODE_C, 2.5)
            fake_g = VGroup(fake_d, VGroup(sans("FAKE", 20, CODE_C), mono("retrieve", 24, S.WHITE)).arrange(
                DOWN, buff=0.06)).move_to(lap.screen)
            fake_g[1].move_to(fake_d)
            self.play(FadeIn(lap), FadeIn(fake_g), run_time=0.6)
            env = make_env(ENV_M4, colors={7: QUERY_C, 8: QUERY_C}, t2c={'"mock"': QUERY_C})
            env.to_corner(UL, buff=0.6)
            vo.wait_until("The knowledge base id")
            open_env(self, env, run_time=1.0)
            mk = SurroundingRectangle(env.rows[3], color=QUERY_C, buff=0.05, stroke_width=2)
            self.play(Create(mk), run_time=0.4)
            vo.wait_until("fourteen passages")
            corpus = doc_glyph(DATA_C, width=0.5, height=0.66)
            badge = VGroup(Circle(radius=0.2, stroke_color=DATA_C, stroke_width=2).set_fill(DATA_C, 0.9),
                           mono("14", 20, S.BG))
            badge[1].move_to(badge[0])
            badge.move_to(corpus.get_corner(UR) + RIGHT * 0.05)
            cname = mono("mock_corpus.json", 20, DATA_C).next_to(corpus, RIGHT, buff=0.15)
            cg = VGroup(corpus, badge, cname).move_to([1.55, -1.35, 0])
            self.play(FadeIn(cg, shift=UP * 0.1), run_time=0.5)
            arr = Arrow(corpus.get_top(), lap.screen.get_left() + DOWN * 0.2, buff=0.08, color=DATA_C,
                        stroke_width=2.5, tip_length=0.14)
            self.play(GrowArrow(arr), run_time=0.4)
            vo.wait_until("The top passage")
            top = SurroundingRectangle(VGroup(env.rows[6], env.rows[7], env.rows[8]), color=QUERY_C, buff=0.05,
                                       stroke_width=2)
            self.play(ReplacementTransform(mk, top), run_time=0.6)
            vo.wait_until("The code explains")
            qhead = sans("mock.py · lines 1–4", 20, S.GREY)
            q = VGroup(*[serif(t, 24) for t in ["“…a real RetrievalResult, so its",
                                                 "JSON has exactly the fields of a",
                                                 "Bedrock-backed answer; only the",
                                                 "ranking differs (keyword overlap",
                                                 "instead of vector search).”"]]).arrange(DOWN, buff=0.08,
                                                                                         aligned_edge=LEFT)
            qbg = RoundedRectangle(width=q.width + 0.4, height=q.height + 0.35, corner_radius=0.12,
                                   stroke_color=S.GREY, stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
            qbg.move_to([3.55, 2.6 - qbg.height / 2, 0])
            q.move_to(qbg)
            qhead.next_to(qbg, UP, buff=0.08).align_to(qbg, LEFT)
            self.play(FadeOut(term), FadeIn(qbg), FadeIn(qhead), FadeIn(q, shift=UP * 0.1), run_time=0.8)
            tags = VGroup(evidence_tag("code"), evidence_tag("measured")).arrange(RIGHT, buff=0.2)
            tags.next_to(qbg, DOWN, buff=0.12).align_to(qbg, LEFT)
            self.play(FadeIn(tags), run_time=0.4)
            vo.wait_until("only the ranking differs")
            self.play(Indicate(VGroup(q[3], q[4]), color=QUERY_C, scale_factor=1.05), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(hl, env, top, qbg, qhead, q, lap, fake_g, cg, arr, tags)), run_time=0.6)

        # 5 ------------------------------------------------------------ latency: not a speed race
        with self.voiceover(SAY[4]) as vo:
            scale = 3.0 / 1193
            base_y = -1.85
            bars = VGroup()
            for d, ms, lab in (("10-20", 1193, "1193 ms"), ("11-11", 412, "412 ms"), ("11-23", 0, "0 ms")):
                b = Rectangle(width=0.7, height=max(0.02, ms * scale), stroke_width=0).set_fill(S.WHITE, 0.85)
                b.move_to([rb.x(d), base_y + b.height / 2, 0])
                t = mono(lab, 22, S.WHITE).next_to(b, UP, buff=0.1)
                bars.add(VGroup(b, t))
            rr = DashedVMobject(Rectangle(width=0.7, height=545 * scale, stroke_color=S.WHITE, stroke_width=2),
                                num_dashes=24)
            rr.next_to(bars[1][0], UP, buff=0)
            rr_t = VGroup(mono("+545 ms", 22, S.GREY), serif("rerank", 22, S.GREY)).arrange(DOWN, buff=0.05)
            rr_t.next_to(rr, RIGHT, buff=0.15)
            self.play(LaggedStart(*[GrowFromEdge(b[0], DOWN) for b in bars], lag_ratio=0.2), run_time=0.9)
            self.play(FadeIn(VGroup(*[b[1] for b in bars])), run_time=0.4)
            bars[1][1].next_to(rr, UP, buff=0.1)
            vo.wait_until("They time the search alone")
            self.play(Create(rr), FadeIn(rr_t), bars[1][1].animate.next_to(rr, UP, buff=0.1), run_time=0.7)
            f1 = VGroup(mono("latency_ms", 24, S.WHITE), serif("= the search only; the M3 rerank added 545 ms on top",
                                                                  26)).arrange(RIGHT, buff=0.2)
            f2 = serif("mock's 0 means no network at all.  Not a speed race.", 26, S.WHITE)
            f3 = evidence_tag("code", "src/retrieve/careonex_retrieve/retriever.py")
            foot = VGroup(f1, f2, f3).arrange(DOWN, buff=0.18).move_to([0, 2.75, 0])
            self.play(FadeIn(f1), run_time=0.5)
            vo.wait_until("and the mock's zero")
            self.play(FadeIn(f2), FadeIn(f3), run_time=0.5)
            self.play(*[b[0].animate.set_fill(S.GREY_DARK, 1) for b in bars],
                      *[b[1].animate.set_color(S.GREY) for b in bars], rr.animate.set_stroke(S.GREY_DARK), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(bars, rr, rr_t, foot)), run_time=0.5)

        # 6 ------------------------------------------------------------ the contract; one result, three ways in
        def compact_set():
            envs = VGroup()
            for k in ("M2", "M3", "M4"):
                e = make_env(COMPACT[k], size=20, width=3.95,
                             t2c={'"used"': CODE_C, '"not_requested"': S.GREY, '"mock"': QUERY_C})
                h = sans(HEADS[k], 20, S.WHITE).next_to(e.flap, UP, buff=0.12)
                g = VGroup(e, h)
                g.env, g.head = e, h
                envs.add(g)
            envs.arrange(RIGHT, buff=0.3).move_to([0, 0.55, 0])
            for e in envs:   # align the panels' rows exactly
                e.env.align_to(envs[0].env, UP)
            hole = DashedVMobject(SurroundingRectangle(VGroup(envs[0].env.rows[6], envs[0].env.rows[7]),
                                                       buff=0.06, stroke_width=1.5, color=S.GREY), num_dashes=30)
            hole.stretch_to_fit_width(envs[0].env.panel.bg.width - 0.4).move_to(
                [envs[0].env.panel.bg.get_x(), hole.get_y(), 0])
            hole_t = serif("absent", 22, S.GREY).move_to(hole)
            envs[0].add(hole, hole_t)
            envs.hole = hole
            return envs

        with self.voiceover(SAY[5]) as vo:
            envs = compact_set()
            starts = [pins["10-20"], pins["11-11"], pins["11-23"]]
            self.play(*[TransformFromCopy(p, e) for p, e in zip(starts, envs)], run_time=1.2)
            vo.wait_until("the shared fields form a band")
            rows03 = VGroup(*[e.env.rows[i] for e in envs for i in range(4)])
            band = Rectangle(width=13.0, height=rows03.height + 0.2, stroke_color=S.WHITE,
                             stroke_width=2.5).set_fill(S.WHITE, 0.08).move_to([0, rows03.get_y(), 0])
            self.play(GrowFromCenter(band), run_time=0.8)
            vo.wait_until("That band is the contract")
            clab = serif("the white band = the contract", 30, S.WHITE).move_to([0, -1.55, 0])
            self.play(FadeIn(clab, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("All three writers")
            self.play(FadeOut(VGroup(envs, band, clab)), run_time=0.6)
            rbox = tag_box("python", "RetrievalResult.as_dict()", "the same dictionary, every time", CODE_C,
                           width=5.9, name_size=26, sub_size=22).move_to([2.6, 0.6, 0])
            self.play(FadeIn(rbox, scale=0.95), run_time=0.6)

            def way(top, sub):
                t = VGroup(mono(top, 22, URL_C), serif(sub, 22, S.GREY)).arrange(DOWN, buff=0.05)
                bg = RoundedRectangle(width=3.6, height=t.height + 0.25, corner_radius=0.12, stroke_color=URL_C,
                                      stroke_width=2).set_fill(URL_C, 0.08)
                t.move_to(bg)
                return VGroup(bg, t)

            ways = VGroup(way("CLI", "M2 · on the laptop"), way("POST /retrieve", "M3 · over HTTPS"),
                          way("mock", "M4 · just demo")).arrange(DOWN, buff=0.3).move_to([-4.3, 0.6, 0])
            arrows = VGroup(*[Arrow(w.get_right(), rbox.frame.get_left() + UP * (0.35 - 0.35 * i), buff=0.1,
                                    color=URL_C, stroke_width=3, tip_length=0.16) for i, w in enumerate(ways)])
            vo.wait_until("The command line")
            for w, a in zip(ways, arrows):
                self.play(FadeIn(w, shift=RIGHT * 0.15), GrowArrow(a), run_time=0.45)
                tk = Dot(radius=0.09, color=QUERY_C).move_to(a.get_start()).set_z_index(5)
                self.play(tk.animate.move_to(a.get_end()), run_time=0.35, rate_func=linear)
                self.remove(tk)
            cap = serif("the contract is this dictionary; HTTP is just one way in (E1)", 28).move_to([0, -1.45, 0])
            self.play(FadeIn(cap), run_time=0.5)
            chips = see_chips("E4", "E9", "E6", "E1").to_corner(UR, buff=0.6)
            self.play(FadeIn(chips), run_time=0.4)
            vo.wait_until("What changed most")
            who = SurroundingRectangle(ways, color=QUERY_C, buff=0.15, corner_radius=0.15, stroke_width=2.5)
            wl = serif("who writes it, and where", 26, QUERY_C).next_to(who, UP, buff=0.12)
            self.play(Create(who), FadeIn(wl), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(rbox, ways, arrows, cap, chips, who, wl)), run_time=0.5)
        card = pause_and_ponder(self, "Cover the date. Which fields tell you\nwhether the trained reranker ran,\n"
                                      "and whether AWS was involved at all?", seconds=8)
        self.play(FadeOut(card), run_time=0.5)

        # 7 ------------------------------------------------------------ the give-away fields
        with self.voiceover(SAY[6]) as vo:
            envs = compact_set()
            self.play(FadeIn(envs), run_time=0.8)
            vo.wait_until("Rerank status goes")
            r_rows = [VGroup(e.env.rows[6], e.env.rows[7]) for e in envs[1:]]
            hl1 = VGroup(*[SurroundingRectangle(r, color=QUERY_C, buff=0.06, stroke_width=3) for r in r_rows])
            hl1.add(SurroundingRectangle(envs.hole, color=QUERY_C, buff=0.03, stroke_width=3))
            self.play(Create(hl1), run_time=0.8)
            steps = VGroup(serif("missing", 26, QUERY_C), serif("→", 26, QUERY_C), serif("used", 26, QUERY_C),
                           serif("→", 26, QUERY_C), serif("not requested", 26, QUERY_C)).arrange(RIGHT, buff=0.25)
            steps.move_to([0, -1.6, 0])
            self.play(FadeIn(steps, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("And the knowledge base id")
            k_rows = [VGroup(e.env.rows[4], e.env.rows[5]) for e in envs]
            hl2 = VGroup(*[SurroundingRectangle(r, color=QUERY_C, buff=0.06, stroke_width=3) for r in k_rows])
            steps2 = VGroup(serif("real id (hidden)", 26, QUERY_C), serif("·", 26, QUERY_C),
                            serif("real id (hidden)", 26, QUERY_C), serif("·", 26, QUERY_C),
                            serif("the word mock", 26, QUERY_C)).arrange(RIGHT, buff=0.25).move_to(steps)
            self.play(ReplacementTransform(hl1, hl2), FadeOut(steps), FadeIn(steps2), run_time=0.8)
            vo.wait_until("A latency of zero")
            hl3 = SurroundingRectangle(envs[2].env.rows[2], color=QUERY_C, buff=0.06, stroke_width=3)
            bonus = chip_bonus().next_to(hl3, RIGHT, buff=0.1).align_to(hl3, UP)
            self.play(ReplacementTransform(hl2, hl3), FadeOut(steps2), FadeIn(bonus), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.8)


def chip_bonus() -> VGroup:
    t = sans("bonus", 20, S.BG)
    bg = RoundedRectangle(width=t.width + 0.25, height=t.height + 0.16, corner_radius=0.08, stroke_width=0
                          ).set_fill(QUERY_C, 1)
    t.move_to(bg)
    return VGroup(bg, t)
