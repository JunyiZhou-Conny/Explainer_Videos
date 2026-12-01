"""S07 · The answer JSON (V-A return leg; RetrievalResult, retriever.py:48-69).

1. The JSON envelope flies back up the PINK arrow to `web` with a WHITE 200 badge; it unfolds as a tree
   (top level left, one passage right). Chip "API.md · Compatibility (:287-295)".
2. A blur bar slides over knowledge_base_id, stamped <KB_ID>.
3. Two rulers on a time line: latency_ms (main search only, stops before the curated search is collected)
   and rerank_latency_ms (rerank only). Chip "dashboards: E10".
4. The M3 deployed answer (API.md:195-243, TEAM NOTES): curated 0.818 / rerank_score null; $2,982 passage
   0.796 / 3.90; latency_ms 412, rerank_latency_ms 545.
5. Quick check q6: why is rerank_score null on the first passage?
6. Side by side: deployed vs mock (mock.py:52-54, MEASURED).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CARD_C, COST_C, ERR_C, LIB_C, LINE_C, MOCK, NARRATION, NOTE_C, QUESTION_C, TRACKER_STOPS,
                    WEB_C, answer_card, chip, corner_label, measured, mono, passage_card, quick_check, sans,
                    serif, source_tag, tag_box, token)

SAY = NARRATION["S07"]


def tracker(active=None):
    """Episode tracker in serif chips (>= 20 pt), inside the safe area."""
    chips = []
    for i, name in enumerate(TRACKER_STOPS):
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


def json_panel(lines, size=20, border=S.GREY_DARK, t2c=None):
    """Monospace JSON lines keeping indentation by hand. .rows[i], .bg."""
    rows = VGroup()
    cw = mono("0" * 20, size).width / 20
    for ln in lines:
        ind = len(ln) - len(ln.lstrip(" "))
        body = ln.lstrip(" ") or "|"
        t = Text(body, font="DejaVu Sans Mono", font_size=size, color=S.WHITE,
                 t2c={k: v for k, v in (t2c or {}).items() if k in body})
        if not ln.strip():
            t.set_opacity(0)
        t.indent = ind
        rows.add(t)
    rows.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    for t in rows:
        t.shift(RIGHT * cw * t.indent)
    bg = RoundedRectangle(width=rows.width + 0.45, height=rows.height + 0.4, corner_radius=0.12,
                          stroke_color=border, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def small_box(tag, name, color=WEB_C, width=2.6, sub=None):
    return tag_box(tag, name, sub, color, width=width, fill=0.08, name_size=24)


def hl_box(m, color=QUESTION_C):
    return SurroundingRectangle(m, color=color, buff=0.05, corner_radius=0.05, stroke_width=2.5)


KEY_C = {'"query"': QUESTION_C, '"knowledge_base_id"': S.WHITE, '"passages"': CARD_C, '"latency_ms"': COST_C,
         '"rerank_latency_ms"': COST_C}

TOP = [
    "{",
    '  "query": "What is the income limit …",',
    '  "knowledge_base_id": "kb-…",',
    '  "filter": {"orAll": […]},',
    '  "top_k": 5,',
    '  "latency_ms": 300,',
    '  "passages": [ {…}, {…} ],',
    '  "superseded": […],',
    '  "search_mode": "baseline",',
    '  "queries_used": […],',
    '  "rerank_mode": …, "rerank_status": …,',
    '  "rerank_error": …, "rerank_latency_ms": …',
    "}",
]
PASSAGE = [
    "{",
    '  "text": "…",',
    '  "score": …,',
    '  "title": "…",',
    '  "program": "…",',
    '  "effective_date": "…",',
    '  "s3_key": "…",',
    '  "rerank_score": …,',
    '  "preferred": …,  …',
    "}",
]


class AnswerJSON(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def set_tracker(self, i):
        self.play(Transform(self.trk, tracker(i)), run_time=0.4)

    def construct(self):
        self.trk = tracker(5)
        keep = [self.trk]

        # 1 ------------------------------------------------------------ the envelope flies back; the tree
        with self.voiceover(SAY[0]) as vo:
            part = VGroup(sans("PART 2", 24, QUESTION_C), serif("Back to the voice", 44)).arrange(DOWN, buff=0.2)
            self.play(FadeIn(part, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("Retrieve's answer")
            self.play(FadeOut(part), FadeIn(self.trk), run_time=0.5)
            web = small_box("container", "web", width=3.4, sub="careonex_voice inside").move_to(UP * 1.75)
            ret = small_box("container", "retrieve", width=3.4, sub="door 8080").move_to(DOWN * 2.1)
            arr = Arrow(ret.frame.get_top(), web.frame.get_bottom(), buff=0.08, color=LINE_C, stroke_width=5,
                        max_tip_length_to_length_ratio=0.08)
            self.play(FadeIn(web), FadeIn(ret), GrowArrow(arr), run_time=0.8)
            env = VGroup(
                RoundedRectangle(width=1.1, height=0.72, corner_radius=0.06, stroke_color=NOTE_C,
                                 stroke_width=2).set_fill(S.BG, 1),
                mono("{ … }", 22, NOTE_C))
            env[1].move_to(env[0])
            badge = chip("200", NOTE_C, size=20, fill=0.5).next_to(env[0], RIGHT, buff=0.1)
            letter = VGroup(env, badge).move_to(ret.frame.get_top() + UP * 0.45)
            self.play(FadeIn(letter, scale=0.6), run_time=0.4)
            self.play(letter.animate.move_to(web.frame.get_bottom() + DOWN * 0.45), run_time=1.2)
            self.set_tracker(6)
            self.play(Flash(web.frame.get_bottom(), color=NOTE_C), run_time=0.4)

            vo.wait_until("Unfold it")
            top = json_panel(TOP, size=20, border=NOTE_C, t2c=KEY_C)
            psg = json_panel(PASSAGE, size=20, border=CARD_C,
                             t2c={'"text"': CARD_C, '"score"': CARD_C, '"title"': CARD_C, '"program"': CARD_C,
                                  '"effective_date"': CARD_C, '"rerank_score"': CARD_C})
            pair = VGroup(top, psg).arrange(RIGHT, buff=0.45, aligned_edge=UP)
            if pair.width > 13.0:
                pair.scale_to_fit_width(13.0)
            pair.move_to(DOWN * 0.55)
            src = mono("RetrievalResult · retriever.py:48-69", 20, S.GREY)
            src.next_to(top, UP, buff=0.12).align_to(top, LEFT)
            self.play(FadeOut(web), FadeOut(ret), FadeOut(arr), ReplacementTransform(env[0], top.bg),
                      FadeOut(env[1]), FadeOut(badge), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in top.rows], lag_ratio=0.08),
                      FadeIn(src), run_time=1.4)
            self.add(top)
            hl = hl_box(top.rows[1])
            vo.wait_until("The query")
            self.play(Create(hl), run_time=0.4)
            vo.wait_until("the filter")
            self.play(hl.animate.become(hl_box(top.rows[3])), run_time=0.3)
            vo.wait_until("top K")
            self.play(hl.animate.become(hl_box(top.rows[4])), run_time=0.3)
            vo.wait_until("the passages")
            self.play(hl.animate.become(hl_box(top.rows[6], CARD_C)), run_time=0.3)
            link = Arrow(top.rows[6].get_right(), psg.bg.get_left() + UP * 0.6, buff=0.08, color=CARD_C,
                         stroke_width=3, max_tip_length_to_length_ratio=0.12)
            plab = VGroup(mono("passages[0]", 20, CARD_C), source_tag("code")).arrange(RIGHT, buff=0.2)
            plab.next_to(psg, UP, buff=0.12).align_to(psg, LEFT)
            self.play(GrowArrow(link), FadeIn(psg.bg), FadeIn(plab), run_time=0.6)
            vo.wait_until("each with its text")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in psg.rows], lag_ratio=0.15),
                      run_time=vo.until("a few diagnostics", 1.0) * 0.9)
            self.add(psg)
            vo.wait_until("a few diagnostics")
            diag = VGroup(*top.rows[7:12])
            self.play(hl.animate.become(hl_box(diag, LIB_C)), run_time=0.4)
            vo.wait_until("The API doc's")
            api = chip("API.md · Compatibility (:287-295)", NOTE_C, size=20, mono_font=False)
            api.next_to(psg, DOWN, buff=0.3).align_to(psg, LEFT)
            relies = serif("the fields the voice side relies on", 22, S.GREY).next_to(api, DOWN, buff=0.12)
            relies.align_to(api, LEFT)
            self.play(FadeOut(hl), FadeIn(api, shift=UP * 0.1), FadeIn(relies), run_time=0.6)

        # 2 ------------------------------------------------------------ the KB id is never shown
        with self.voiceover(SAY[1]) as vo:
            row = top.rows[2]
            self.play(Indicate(row, color=ERR_C, scale_factor=1.05), run_time=0.7)
            blur = Rectangle(width=row.width + 0.15, height=row.height + 0.14, stroke_width=0)
            blur.set_fill(S.GREY_DARK, 1).move_to(row)
            stampt = mono('"knowledge_base_id": "<KB_ID>"', 20, NOTE_C).move_to(blur).align_to(row, LEFT)
            blur.save_state()
            blur.stretch(0.02, 0, about_edge=LEFT)
            vo.wait_until("It must never be shown")
            self.play(Restore(blur), run_time=0.7)
            self.play(FadeIn(stampt, scale=1.2), run_time=0.4)
            vo.wait_until("so every real capture")
            rule = chip("real captures delete it first (jq)", ERR_C, size=20, mono_font=False)
            rule.move_to(relies).align_to(relies, LEFT)
            self.play(FadeOut(relies), FadeIn(rule, shift=UP * 0.1), run_time=0.6)

        # 3 ------------------------------------------------------------ two latency rulers
        with self.voiceover(SAY[2]) as vo:
            self.clear_stage(keep=keep)
            x0, unit = -5.0, 1.0
            axis = Arrow([x0 - 0.2, -2.3, 0], [6.3, -2.3, 0], buff=0, color=S.GREY, stroke_width=2,
                         max_tip_length_to_length_ratio=0.03)
            tl = serif("time →  (not to scale)", 20, S.GREY).next_to(axis, DOWN, buff=0.12).align_to(axis, RIGHT)

            def bar(a, b, y, color, label):
                r = Rectangle(width=(b - a) * unit, height=0.42, stroke_width=0).set_fill(color, 0.75)
                r.move_to([x0 + (a + b) / 2 * unit, y, 0])
                lab = serif(label, 22).move_to(r)
                return VGroup(r, lab)

            main = bar(0, 4.2, 0.9, CARD_C, "main search")
            cur = bar(0, 6.6, 0.25, S.GREY, "curated search (parallel)")
            rr = bar(5.0, 8.6, -0.4, LIB_C, "rerank")
            for b in (main, cur, rr):
                b[1].set_color(S.BG)
            collect = DashedLine([x0 + 9.2, 1.3, 0], [x0 + 9.2, -1.0, 0], color=NOTE_C, dash_length=0.1)
            clab = serif("curated collected", 20, NOTE_C).next_to(collect, UP, buff=0.08)
            self.play(Create(axis), FadeIn(tl), run_time=0.5)
            for b in (main, cur, rr):
                b[0].save_state()
                b[0].stretch(0.01, 0, about_edge=LEFT)
            self.play(Restore(main[0]), Restore(cur[0]), FadeIn(main[1]), FadeIn(cur[1]), run_time=1.0)
            self.play(Restore(rr[0]), FadeIn(rr[1]), run_time=0.6)
            self.play(Create(collect), FadeIn(clab), run_time=0.5)

            def ruler(a, b, y, label, color=COST_C):
                l = DoubleArrow([x0 + a * unit, y, 0], [x0 + b * unit, y, 0], buff=0, color=color, stroke_width=3,
                                tip_length=0.16)
                t = mono(label, 22, color).next_to(l, DOWN, buff=0.08)
                return VGroup(l, t)

            r1 = ruler(0, 4.2, -1.15, "latency_ms")
            r2 = ruler(5.0, 8.6, -1.15, "rerank_latency_ms")
            vo.wait_until("timed separately")
            self.play(GrowFromCenter(r1), run_time=0.6)
            self.play(GrowFromCenter(r2), run_time=0.6)
            vo.wait_until("so a dashboard")
            e10 = chip("dashboards: E10", S.GREY, size=20, mono_font=False).move_to([0, 2.35, 0])
            self.play(FadeIn(e10, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("And remember")
            self.play(Indicate(r1, color=QUESTION_C), run_time=0.8)
            vo.wait_until("Its timer stops")
            ref = mono("retriever.py:438, 530, 555-557", 20, S.GREY).next_to(e10, DOWN, buff=0.15)
            stop = DashedLine([x0 + 4.2, 1.3, 0], [x0 + 4.2, -1.0, 0], color=COST_C, dash_length=0.1)
            self.play(Create(stop), FadeIn(ref), run_time=0.5)
            vo.wait_until("it can understate")
            span = DoubleArrow([x0 + 4.2, -1.68, 0], [x0 + 9.2, -1.68, 0], buff=0, color=ERR_C, stroke_width=3,
                               tip_length=0.14)
            miss = serif("not counted in latency_ms", 22, ERR_C).next_to(span, DOWN, buff=0.06)
            self.play(GrowFromCenter(span), FadeIn(miss), run_time=0.6)

        # 4 ------------------------------------------------------------ the M3 deployed answer
        with self.voiceover(SAY[3]) as vo:
            self.clear_stage(keep=keep)
            head = VGroup(serif("Milestone 3 · the deployed service", 28),
                          source_tag("notes", "API.md:195-243 · 2026-11-11")).arrange(RIGHT, buff=0.35)
            head.move_to(UP * 2.55)
            self.play(FadeIn(head), run_time=0.6)
            c1 = passage_card("curated summary", curated=True, width=3.3, size=22)
            c2 = passage_card("the $2,982 passage", width=3.3, size=22)
            f1 = VGroup(mono("score 0.818", 22), mono("rerank_score: null", 22, ERR_C)).arrange(DOWN, buff=0.1,
                                                                                            aligned_edge=LEFT)
            f2 = VGroup(mono("score 0.796", 22), mono("rerank_score: 3.90", 22, LIB_C)).arrange(DOWN, buff=0.1,
                                                                                             aligned_edge=LEFT)
            r1 = VGroup(mono("1", 24, CARD_C), c1, f1).arrange(RIGHT, buff=0.3)
            r2 = VGroup(mono("2", 24, CARD_C), c2, f2).arrange(RIGHT, buff=0.3)
            rows = VGroup(r1, r2).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(LEFT * 2.3 + UP * 0.45)
            lat = VGroup(mono("latency_ms: 412", 22, COST_C), mono("rerank_latency_ms: 545", 22, COST_C),
                         mono('knowledge_base_id: "<KB_ID>"', 20, S.GREY)).arrange(DOWN, buff=0.15,
                                                                                 aligned_edge=LEFT)
            lat.next_to(rows, RIGHT, buff=0.4)
            self.play(LaggedStart(FadeIn(r1, shift=UP * 0.1), FadeIn(r2, shift=UP * 0.1), lag_ratio=0.4),
                      run_time=1.0)
            self.play(FadeIn(lat), run_time=0.5)
            vo.wait_until("The reranker ran")
            gate = DashedVMobject(RoundedRectangle(width=1.9, height=0.6, corner_radius=0.1, stroke_color=LIB_C,
                                                   stroke_width=2), num_dashes=24)
            gl = serif("reranker ran", 20, LIB_C).move_to(gate)
            gg = VGroup(gate, gl).next_to(f2, DOWN, buff=0.25).align_to(f2, LEFT)
            self.play(FadeIn(gg), run_time=0.4)
            vo.wait_until("has a rerank score")
            self.play(Indicate(f2[1], color=LIB_C, scale_factor=1.15), run_time=0.8)
            vo.wait_until("The curated passage")
            self.play(Circumscribe(f1[1], color=ERR_C), run_time=0.9)
            self.m3 = VGroup(rows, lat)

        # 5 ------------------------------------------------------------ quick check q6
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(gg), FadeOut(lat), FadeOut(head), run_time=0.4)
            qc = quick_check("Why is rerank_score null on the first passage?", width=8.5).move_to(UP * 2.4)
            self.play(FadeIn(qc, scale=0.95), rows.animate.move_to(LEFT * 2.6 + DOWN * 0.15), run_time=0.7)
            steps = VGroup(chip("⑦ rerank", LIB_C, size=22, mono_font=False),
                           chip("⑧ curated pin", NOTE_C, size=22, mono_font=False)).arrange(DOWN, buff=0.7)
            steps.move_to(RIGHT * 3.6 + DOWN * 0.15)
            down = Arrow(steps[0].get_bottom(), steps[1].get_top(), buff=0.08, color=S.GREY, stroke_width=3)
            vo.wait_until("Because")
            self.play(FadeIn(steps[0]), GrowArrow(down), FadeIn(steps[1]), run_time=0.6)
            self.play(Indicate(r1[1].pin, color=NOTE_C, scale_factor=1.6), run_time=0.6)
            ans = answer_card("It's the pinned summary, added after the rerank.", width=9.0).move_to(DOWN * 2.45)
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)

        # 6 ------------------------------------------------------------ deployed vs mock
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage(keep=keep)
            dep_lines = ['"knowledge_base_id": "<KB_ID>"', '"filter": {"orAll": […]}', '"queries_used": […]',
                         '"latency_ms": 412', '"rerank_status": "used"', '"score": 0.818 … 0.796 …']
            mock_lines = ['"knowledge_base_id": "mock"', '"filter": null', '"queries_used": []',
                          '"latency_ms": 0', '"rerank_status": "not_requested"', '"score": 0.733 … 0.467']
            dep = json_panel(dep_lines, size=20, border=S.GREY)
            mk = json_panel(mock_lines, size=20, border=LIB_C)
            pair = VGroup(dep, mk).arrange(RIGHT, buff=0.5).move_to(UP * 0.4)
            if pair.width > 12.8:
                pair.scale_to_fit_width(12.8)
            h1 = VGroup(serif("deployed (M3)", 24), source_tag("notes")).arrange(RIGHT, buff=0.2)
            h2 = VGroup(serif("mock", 24, LIB_C), corner_label(MOCK), measured()).arrange(RIGHT, buff=0.2)
            h1.next_to(dep, UP, buff=0.15).align_to(dep, LEFT)
            h2.next_to(mk, UP, buff=0.15).align_to(mk, LEFT)
            ref = mono("mock.py:52-54", 20, S.GREY).next_to(mk, DOWN, buff=0.15).align_to(mk, LEFT)
            shape = chip("same shape · search skipped", NOTE_C, size=22, mono_font=False)
            shape.next_to(pair, DOWN, buff=0.7)
            self.play(FadeIn(dep), FadeIn(h1), run_time=0.6)
            # the mock answer appears row by row beside the deployed one, as if the same template filled in
            self.play(FadeIn(mk.bg), FadeIn(h2), FadeIn(ref), run_time=0.5)
            self.play(LaggedStart(*[TransformFromCopy(a, b) for a, b in zip(dep.rows, mk.rows)], lag_ratio=0.12),
                      run_time=1.6)
            self.play(FadeIn(shape, shift=UP * 0.1), run_time=0.5)
            for anchor, i in (("The knowledge base is called mock", 0), ("the latency is zero", 3),
                              ("the list of queries used is empty", 2)):
                vo.wait_until(anchor)
                self.play(Create(hl_box(mk.rows[i], LIB_C)), Indicate(mk.rows[i], color=LIB_C, scale_factor=1.05),
                          run_time=0.6)
            self.wait(vo.remaining(0.2) * 0.5)
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=max(0.5, min(1.0, vo.remaining(0.5))))
