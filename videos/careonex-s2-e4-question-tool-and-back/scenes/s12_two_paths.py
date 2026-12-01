"""S12 · Two paths, one retrieve (V-E4f, TwoPaths).

1. The typed request, literally (POST /api/ask, Origin, body); stamp 11-23 · Marco · /api/ask (02e0efc).
2. Split screen around one `retrieve`: right, the bridge's origin bouncer (403 forbidden_origin), the small form,
   forward_to_retrieve with the voice tool's HTTP client; left, the spoken path in miniature. The two bodies.
3. A different product: no model, no answer; passages under the banner; no re-sort; a smaller shape; errors mapped.
4. Quick check q9: two card stacks (MEASURED) and why they differ.
5. Two GOLD coin slots on both sides of retrieve (2 Bedrock calls, MEASURED). "Same library, two front desks."
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CARD_C, COST_C, ERR_C, LINE_C, NARRATION, NOTE_C, NOVA_C, QUESTION_C, WEB_C, answer_card, chip,
                    coin_slot, measured, mono, pushpin, quick_check, sans, serif, stamp, tag_box)

SAY = NARRATION["S12"]

TYPED = [("curated", True), ("Guidance", False), ("County Offices", False), ("JACC brochure", False),
         ("PACE", False)]
SPOKEN = [("curated MLTSS", True), ("curated JACC", True), ("County Offices", False), ("Guidance", False),
          ("JACC brochure", False)]


def note(lines, color=NOTE_C, size=20, head=None):
    rows = VGroup(*[mono(s, size, S.WHITE) if s.strip() else Rectangle(width=0.1, height=0.12, stroke_width=0,
                                                                      fill_opacity=0)
                    for s in lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    parts = [rows]
    if head:
        parts.insert(0, sans(head, 20, color))
    inner = VGroup(*parts).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.24, corner_radius=0.08,
                          stroke_color=color, stroke_width=1.8).set_fill(S.BG, 0.95)
    bg.move_to(inner)
    g = VGroup(bg, inner)
    g.bg, g.rows = bg, rows
    return g


def step(label, color=WEB_C, width=3.6, size=22):
    t = serif(label, size)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    r = RoundedRectangle(width=width, height=0.56, corner_radius=0.1, stroke_color=color,
                         stroke_width=2).set_fill(color, 0.1)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame = r
    return g


def mini_card(title, curated=False, rank=None, width=3.4):
    r = RoundedRectangle(width=width, height=0.5, corner_radius=0.06, stroke_color=CARD_C, stroke_width=2)
    r.set_fill(CARD_C, 0.12)
    t = serif(title, 22).move_to(r)
    g = VGroup(r, t)
    if curated:
        p = pushpin().scale(0.9).move_to(r.get_left() + RIGHT * 0.25 + UP * 0.02)
        g.add(p)
    if rank is not None:
        n = mono(str(rank), 20, S.GREY).next_to(r, LEFT, buff=0.12)
        g.add(n)
    g.frame, g.title = r, t
    return g


class TwoPaths(VoiceScene):
    def clear(self, keep=(), run_time: float = 0.6):
        old = [m for m in self.mobjects if m not in keep]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=run_time)

    def construct(self):
        # 1 ---------------------------------------------------------------- the second customer
        with self.voiceover(SAY[0]) as vo:
            ret = tag_box("container", "retrieve", "one front desk so far", WEB_C, width=3.0, fill=0.08)
            ret.move_to([-4.4, 0.6, 0])
            voice = step("voice tool", WEB_C, width=2.4).next_to(ret, DOWN, buff=0.9)
            va = Arrow(voice.get_top(), ret.frame.get_bottom(), buff=0.08, color=LINE_C, stroke_width=3,
                       tip_length=0.16)
            self.play(FadeIn(ret), FadeIn(voice), GrowArrow(va), run_time=0.8)
            vo.wait_until("Marco's typed question box")
            stp = stamp("11-23", "Marco", "/api/ask (02e0efc)").move_to([2.2, 2.6, 0])
            qtxt = serif("What is the income limit for MLTSS in New Jersey?", 20, S.WHITE)
            box = VGroup(RoundedRectangle(width=qtxt.width + 0.4, height=0.6, corner_radius=0.08, stroke_color=QUESTION_C,
                                          stroke_width=2).set_fill(S.BG, 1),
                         qtxt)
            box[1].move_to(box[0]).align_to(box[0], LEFT).shift(RIGHT * 0.15)
            box.move_to([2.2, 1.6, 0])
            bl = sans("typed question box", 20, QUESTION_C).next_to(box, UP, buff=0.06).align_to(box, LEFT)
            self.play(FadeIn(stp), FadeIn(box), FadeIn(bl), run_time=0.7)
            vo.wait_until("sends the same question")
            req = note(["POST /api/ask",
                        "Origin: http://localhost:8765",
                        " ",
                        '{"query": "What is the income limit',
                        '  for MLTSS in New Jersey?",',
                        ' "top_k": 5}'], color=LINE_C)
            req.move_to([2.2, -1.0, 0])
            ra = Arrow(box.get_bottom(), req.get_top(), buff=0.08, color=LINE_C, stroke_width=3, tip_length=0.16)
            self.play(GrowArrow(ra), FadeIn(req, shift=DOWN * 0.2), run_time=0.8)
            self.play(Indicate(req.rows[0], color=LINE_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 2 ---------------------------------------------------------------- the bridge; one client; two bodies
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(stp, box, bl, req, ra, voice, va)), run_time=0.5)
            ret2 = tag_box("container", "retrieve", None, WEB_C, width=2.4, fill=0.08, name_size=24)
            ret2.move_to([0, 2.35, 0])
            self.play(ReplacementTransform(ret, ret2), run_time=0.7)
            ret = ret2
            hr = sans("typed path", 22, QUESTION_C).move_to([4.4, 2.75, 0])
            hl = sans("spoken path", 22, LINE_C).move_to([-4.4, 2.75, 0])
            s1 = step("1 · origin check", WEB_C, width=4.4, size=20).move_to([4.25, 2.05, 0])
            s2 = step("2 · form: 2–1000 · 1–10", WEB_C, width=4.4, size=20).move_to([4.25, 1.3, 0])
            s3 = step("3 · forward_to_retrieve", WEB_C, width=4.4, size=20).move_to([4.25, 0.55, 0])
            bridge_l = sans("bridge · server.py:132-156", 20, S.GREY).next_to(s3, DOWN, buff=0.1)
            l1 = step("Nova → toolUse", NOVA_C).move_to([-4.4, 2.05, 0])
            l2 = step("voice tool", WEB_C).move_to([-4.4, 1.3, 0])
            la = Arrow(l2.get_right(), ret.frame.get_left() + DOWN * 0.15, buff=0.1, color=LINE_C, stroke_width=3,
                       tip_length=0.16)
            self.play(FadeIn(hr), FadeIn(hl), FadeIn(l1), FadeIn(l2), GrowArrow(la), run_time=0.7)
            vo.wait_until("checks the origin first")
            self.play(FadeIn(s1), FadeIn(bridge_l), run_time=0.5)
            bad = Dot(radius=0.1, color=ERR_C).move_to([6.4, 2.05, 0])
            self.play(FadeIn(bad), bad.animate.move_to(s1.frame.get_right() + RIGHT * 0.05), run_time=0.5)
            f403 = chip("→ 403 forbidden_origin", ERR_C, size=20, fill=0.12).move_to([4.3, -0.45, 0])
            self.play(bad.animate.move_to([5.5, -0.1, 0]), FadeIn(f403), run_time=0.5)
            self.play(FadeOut(bad), run_time=0.2)
            vo.wait_until("then a small form")
            self.play(FadeIn(s2), run_time=0.5)
            vo.wait_until("and forwards")
            self.play(FadeIn(s3), FadeOut(f403), run_time=0.5)
            ra2 = Arrow(s3.frame.get_left(), ret.frame.get_right() + DOWN * 0.15, buff=0.1, color=QUESTION_C,
                        stroke_width=3, tip_length=0.16)
            self.play(GrowArrow(ra2), run_time=0.5)
            client = VGroup(serif("one HTTP client for both", 22, WEB_C),
                            mono('"keeps the typed path and the voice path on one client"', 20, S.GREY)
                            ).arrange(DOWN, buff=0.06)
            if client.width > 12.4:
                client.scale_to_fit_width(12.4)
            client.move_to([0, 1.05, 0])
            # both arrows pulse
            self.play(Indicate(la, color=WEB_C), Indicate(ra2, color=WEB_C), FadeIn(client), run_time=0.8)
            vo.wait_until("But the body is plain")
            bt = note(['{"query": "What is the income',
                       '  limit for MLTSS in New Jersey?",',
                       ' "top_k": 5}'], color=QUESTION_C, head="body to retrieve").move_to([3.4, -1.15, 0])
            bs = note(['{"query": "… (person aged 74;',
                       '  Monmouth County)",',
                       ' "top_k": 5,',
                       ' "search_mode": "baseline",',
                       ' "program": "MLTSS"}'], color=LINE_C, head="body to retrieve").move_to([-3.4, -1.3, 0])
            self.play(FadeOut(client), FadeIn(bt, shift=UP * 0.2), FadeIn(bs, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("No program")
            miss = VGroup(serif("no program", 22, ERR_C), serif("no caller facts", 22, ERR_C),
                          serif("no search_mode", 22, ERR_C)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            miss.next_to(bt, DOWN, buff=0.2).align_to(bt, LEFT)
            self.play(FadeIn(miss), Indicate(bs.rows[4], color=QUESTION_C), Indicate(bs.rows[0], color=QUESTION_C),
                      run_time=0.8)
            mt = measured().move_to([0, -3.2, 0])
            self.play(FadeIn(mt), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 3 ---------------------------------------------------------------- a different product
        with self.voiceover(SAY[2]) as vo:
            self.clear()
            vo.wait_until("There is no model")
            nova = tag_box("aws", "Nova", "no model on this path", NOVA_C, width=3.4, fill=0.05).move_to([-4.4, 2.3, 0])
            x = Line(nova.frame.get_corner(DL), nova.frame.get_corner(UR), color=ERR_C, stroke_width=4)
            nans = serif("so no answer", 24, ERR_C).next_to(nova, RIGHT, buff=0.4)
            self.play(FadeIn(nova), run_time=0.4)
            self.play(Create(x), FadeIn(nans), run_time=0.5)
            vo.wait_until("The page shows passages")
            banner_t = serif("These are passages from the knowledge base, not an answer.", 24, QUESTION_C)
            banner = VGroup(RoundedRectangle(width=banner_t.width + 0.5, height=0.65, corner_radius=0.08,
                                             stroke_color=QUESTION_C, stroke_width=2).set_fill(QUESTION_C, 0.08),
                            banner_t)
            banner_t.move_to(banner[0])
            banner.move_to([0, 1.2, 0])
            cards = VGroup(*[mini_card(t, c, width=2.3) for t, c in TYPED[:3]]).arrange(RIGHT, buff=0.25)
            cards.next_to(banner, DOWN, buff=0.3)
            aref = mono("app.js:284-292", 20, S.GREY).next_to(banner, UP, buff=0.06).align_to(banner, RIGHT)
            self.play(FadeIn(banner), FadeIn(aref), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.15) for c in cards], lag_ratio=0.2), run_time=0.8)
            vo.wait_until("There is no re-sort")
            nrs = chip("no re-sort", S.GREY, size=20, mono_font=False, fill=0.05).next_to(cards, RIGHT, buff=0.3)
            self.play(FadeIn(nrs), run_time=0.4)
            vo.wait_until("the passage shape is smaller")
            shape = VGroup(mono("title · program · source_url · effective_date · heading_path ·", 20),
                           mono("text · score · rerank_score · preferred", 20),
                           mono("+ rerank_status · latency_ms (measured by the bridge)", 20, S.GREY)
                           ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([0, -1.3, 0])
            self.play(FadeIn(shape, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("and errors become")
            e1 = chip("retrieve 401 → bridge 502", ERR_C, size=22, fill=0.1)
            e2 = chip("timeout → 504", ERR_C, size=22, fill=0.1)
            errs = VGroup(e1, e2).arrange(RIGHT, buff=0.5).move_to([0, -2.85, 0])
            el = sans("errors become the page's own sentences", 20, S.GREY).next_to(errs, UP, buff=0.12)
            self.play(FadeIn(el), run_time=0.3)
            vo.wait_until("retrieve's 401")
            self.play(FadeIn(e1, shift=UP * 0.1), run_time=0.4)
            vo.wait_until("and a timeout")
            self.play(FadeIn(e2, shift=UP * 0.1), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 4 ---------------------------------------------------------------- quick check q9: two stacks
        with self.voiceover(SAY[3]) as vo:
            self.clear()
            qc = quick_check("Same question, two card stacks. Why different?", width=9.0).move_to([0, 2.55, 0])
            ls = VGroup(*[mini_card(t, c, rank=i + 1) for i, (t, c) in enumerate(SPOKEN)]).arrange(DOWN, buff=0.1)
            rs = VGroup(*[mini_card(t, c, rank=i + 1) for i, (t, c) in enumerate(TYPED)]).arrange(DOWN, buff=0.1)
            ls.move_to([-3.6, -0.2, 0])
            rs.move_to([3.6, -0.2, 0])
            lh = sans("spoken", 22, LINE_C).next_to(ls, UP, buff=0.15)
            rh = sans("typed", 22, QUESTION_C).next_to(rs, UP, buff=0.15)
            self.play(FadeIn(qc), run_time=0.5)
            self.play(FadeIn(lh), FadeIn(rh), LaggedStart(*[FadeIn(c) for c in ls], lag_ratio=0.12),
                      LaggedStart(*[FadeIn(c) for c in rs], lag_ratio=0.12), run_time=1.2)
            links = VGroup()
            for i, (t, _) in enumerate(SPOKEN):
                for j, (u, _) in enumerate(TYPED):
                    if t == u:
                        links.add(DashedLine(ls[i].frame.get_right() + RIGHT * 0.05,
                                             rs[j].frame.get_left() + LEFT * 0.45, color=S.GREY, stroke_width=2))
            self.play(Create(links), run_time=0.7)
            vo.wait_until("Different query")
            a1 = serif("1 · different query: facts glued on, or not", 22)
            a2 = serif("2 · different curated groups: only one says county", 22)
            a3 = serif("3 · only the spoken path re-sorts by date", 22)
            ans_rows = VGroup(a1, a2, a3).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            bg = RoundedRectangle(width=ans_rows.width + 0.4, height=ans_rows.height + 0.3, corner_radius=0.12,
                                  stroke_color=CARD_C, stroke_width=2).set_fill(S.BG, 0.97)
            ans_rows.move_to(bg)
            ans = VGroup(bg, ans_rows).move_to([0, -2.72, 0])
            self.play(FadeIn(bg), FadeIn(a1), run_time=0.5)
            vo.wait_until("Different curated groups")
            self.play(FadeIn(a2), run_time=0.4)
            vo.wait_until("And only the spoken path")
            self.play(FadeIn(a3), run_time=0.4)
            self.play(Indicate(VGroup(ls[2], ls[3]), color=QUESTION_C, scale_factor=1.03), run_time=0.7)
            mt = measured().move_to([5.6, 2.55, 0])
            self.play(FadeIn(mt), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 5 ---------------------------------------------------------------- what stays the same
        with self.voiceover(SAY[4]) as vo:
            self.clear()
            ret = tag_box("container", "retrieve", "same library", WEB_C, width=3.0, fill=0.08).move_to([0, 0.9, 0])
            lft = step("voice tool", LINE_C, width=2.6).move_to([-4.6, 0.9, 0])
            rgt = step("typed box", QUESTION_C, width=2.6).move_to([4.6, 0.9, 0])
            al = Arrow(lft.get_right(), ret.frame.get_left(), buff=0.1, color=LINE_C, stroke_width=3, tip_length=0.16)
            ar = Arrow(rgt.get_left(), ret.frame.get_right(), buff=0.1, color=QUESTION_C, stroke_width=3,
                       tip_length=0.16)
            self.play(FadeIn(ret), FadeIn(lft), FadeIn(rgt), GrowArrow(al), GrowArrow(ar), run_time=0.8)
            vo.wait_until("two Bedrock calls")
            cl = VGroup(coin_slot(0.4), coin_slot(0.4)).arrange(RIGHT, buff=0.12).next_to(ret, DOWN, buff=0.3).shift(LEFT * 1.0)
            cr = VGroup(coin_slot(0.4), coin_slot(0.4)).arrange(RIGHT, buff=0.12).next_to(ret, DOWN, buff=0.3).shift(RIGHT * 1.0)
            self.play(FadeIn(cl), FadeIn(cr), run_time=0.4)
            self.play(*[c[0].animate.set_fill(COST_C, 0.8) for c in [*cl, *cr]], run_time=0.5)
            calls = VGroup(serif("2 Bedrock calls each", 22, COST_C),
                           serif("the question itself names MLTSS", 20, S.GREY)).arrange(DOWN, buff=0.06)
            calls.next_to(VGroup(cl, cr), DOWN, buff=0.2)
            self.play(FadeIn(calls), run_time=0.4)
            vo.wait_until("Same library")
            card = answer_card("Same library, two front desks.", width=7.0, size=30, color=WEB_C).move_to([0, -2.5, 0])
            self.play(FadeIn(card, scale=1.05), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.6))
        self.clear(run_time=0.6)
