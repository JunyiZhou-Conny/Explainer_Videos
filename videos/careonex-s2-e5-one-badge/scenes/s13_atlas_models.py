"""S13 · The atlas II: models (AtlasModels).

The models column of V-S ServiceAtlas stands on the left (x = -5.2); the stage to its right shows one band at a
time, and each band collapses into the column when its beat ends.
0. Bedrock = a menu of hosted models called by name: an envelope carries a model id from our code to the menu and a
   coin drops (pay per use); idle, nothing drops. Band 1 "used": Nova 2.5 Sonic `amazon.nova-2-5-sonic`
   (nova_sonic/config.py:6-8) + ghost Nova 2 Sonic (one env var away) + RED then-vs-now strip (on screen only);
   Titan Text Embeddings V2 turns chunks and questions into vectors (careonex_kb/config.py:16).
1. Band 2 "evaluation only" (10-20): Nova Pro writes, Nova 2 Lite judges (retrieval_eval.py:75-76); Cohere Rerank
   3.5 vs our reranker (careonex_compare_rerank.py:129); retrieve's search_mode switch: baseline by default,
   `intent` -> Nova Lite (retriever.py:445-452, docker-compose.yml:146).
2. `us.` = cross-region inference profile (INFERRED, AWS documentation): the call may be served from any US region,
   the bill and the rulebook stay with our account.
3. Band 3 "allowed but unused" (dotted): six cards, Claude with a padlock; a search finds them only in IAM documents
   (MEASURED); a closed door with a still coin slot.
4. Quick check q5: the mic streams the whole session, silence included (TEAM_SETUP.md:659-669).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, ERR_C, GUESS_C, MONEY_C, NARRATION, OK_C, QUESTION_C, ROUTE_C, STORE_C, answer_card,
                    chip, envelope, evidence_tag, inferred, mark_bad, mark_ok, meter, mono, padlock, quick_check,
                    sans, serif, svc)

SAY = NARRATION["S13"]

COL_X = -5.2
COL_W = 2.52
COL_TOP, COL_BOT = 2.95, -1.55
SLOTS = [2.45 - 0.88 * i for i in range(5)]
STAGE_X = 1.4          # centre of the stage to the right of the column (x from -3.7 to 6.5)
EVAL_C = S.PURPLE


def strip_text(m):
    for sub in list(m.submobjects):
        if isinstance(sub, Text):
            m.remove(sub)
        else:
            strip_text(sub)
    return m


def icon(kind: str, size: float = 0.32) -> VGroup:
    return strip_text(meter(kind, size))


def grid_card(name: str, second: str | None, status: str = "billing", meter_kind: str | None = None,
              slot: int = 0, second_color: str = S.GREY) -> VGroup:
    """Compact atlas card (same look as S12's)."""
    w, h = COL_W - 0.1, 0.76
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=AWS_C, stroke_width=2.5)
    frame.set_fill(AWS_C, 0.22 if status == "billing" else 0.03)
    rows = [sans(name, 20, S.WHITE)]
    if second:
        rows.append(sans(second, 20, second_color))
    inner = VGroup(*rows).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
    if inner.width > w - 0.25:
        inner.scale_to_fit_width(w - 0.25)
    inner.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.1)
    g = VGroup(frame, inner)
    if status == "unused":
        frame.set_stroke(opacity=0)
        g.add(DashedVMobject(frame.copy().set_fill(opacity=0).set_stroke(AWS_C, 2.5, opacity=1), num_dashes=30))
    if status == "eval":
        frame.set_stroke(EVAL_C)
    g.meter = None
    if meter_kind:
        m = icon(meter_kind, 0.26).move_to(frame.get_corner(DR) + LEFT * 0.3 + UP * 0.2)
        g.add(m)
        g.meter = m
    g.frame = frame
    g.move_to([COL_X, SLOTS[slot], 0])
    return g


def model_card(name: str, sub: str | None = None, width: float = 4.4, color: str = AWS_C, fill: float = 0.22,
               dashed: bool = False, name_size: float = 24, sub_size: float = 20, sub_color: str = S.GREY) -> VGroup:
    """A larger stage card: sans name over a serif subtitle."""
    rows = [sans(name, name_size, S.WHITE)]
    if sub:
        rows.append(serif(sub, sub_size, sub_color))
    inner = VGroup(*rows).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    width = max(width, inner.width + 0.45)
    frame = RoundedRectangle(width=width, height=inner.height + 0.36, corner_radius=0.12, stroke_color=color,
                             stroke_width=2.5).set_fill(color, fill)
    inner.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.2)
    g = VGroup(frame, inner)
    if dashed:
        frame.set_stroke(opacity=0)
        g.add(DashedVMobject(frame.copy().set_fill(opacity=0).set_stroke(color, 2.5, opacity=1), num_dashes=40))
    g.frame = frame
    return g


def vector_bars(n: int = 8, seed: int = 3, color: str = STORE_C) -> VGroup:
    import random
    rnd = random.Random(seed)
    bars = VGroup()
    for i in range(n):
        v = rnd.uniform(-1, 1)
        b = Rectangle(width=0.14, height=max(0.04, abs(v) * 0.5), stroke_width=0).set_fill(color, 0.85)
        b.move_to([i * 0.2, v * 0.25, 0])
        bars.add(b)
    axis = Line([-0.12, 0, 0], [n * 0.2 - 0.08, 0, 0], color=S.GREY, stroke_width=1.5)
    return VGroup(axis, bars)


def stage_title(text: str, color: str = AWS_C) -> Text:
    return sans(text, 24, color).move_to([STAGE_X, 3.2, 0])


class AtlasModels(VoiceScene):
    def construct(self):
        # the models column of the atlas, on the left
        head = chip("models", S.GREY_DARK, size=20, fill=0.06).move_to([COL_X, 3.3, 0])
        col = RoundedRectangle(width=COL_W, height=COL_TOP - COL_BOT, corner_radius=0.14,
                               stroke_color=S.GREY_DARK, stroke_width=2).move_to([COL_X, (COL_TOP + COL_BOT) / 2, 0])
        head.bg.set_stroke(ROUTE_C).set_fill(ROUTE_C, 0.35)

        # 0 ---------------------------------------------------------------- Bedrock menu; band 1 "used"
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(head, shift=DOWN * 0.1), Create(col), run_time=0.6)
            ttl = stage_title("AMAZON BEDROCK · hosted models, called by name")
            ids = ["amazon.nova-2-5-sonic", "amazon.titan-embed-text-v2:0", "amazon.nova-pro-v1:0",
                   "us.amazon.nova-2-lite-v1:0", "cohere.rerank-v3-5:0", "…"]
            lines = VGroup(*[mono(t, 20, S.WHITE) for t in ids]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            mhead = sans("THE MENU", 20, AWS_C)
            menu_in = VGroup(mhead, lines).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            menu_bg = RoundedRectangle(width=menu_in.width + 0.6, height=menu_in.height + 0.45, corner_radius=0.14,
                                       stroke_color=AWS_C, stroke_width=2.5).set_fill(AWS_C, 0.06)
            menu_in.move_to(menu_bg)
            menu = VGroup(menu_bg, menu_in).move_to([2.4, 0.6, 0])
            code = svc("our code", None, width=2.0).move_to([-2.5, 0.6, 0])
            slot_m = icon("coin", 0.9).move_to([5.75, 0.6, 0])
            slot_l = sans("per use", 20, MONEY_C).next_to(slot_m, DOWN, buff=0.15)
            self.play(FadeIn(ttl), FadeIn(menu, shift=UP * 0.1), FadeIn(code), run_time=0.8)
            vo.wait_until("You pay per use")
            self.play(FadeIn(slot_m), FadeIn(slot_l), run_time=0.4)
            env = envelope(0.5).next_to(code, RIGHT, buff=0.1)
            self.play(FadeIn(env), run_time=0.2)
            hl = SurroundingRectangle(lines[0], color=QUESTION_C, buff=0.06, corner_radius=0.05)
            self.play(env.animate.move_to(lines[0].get_left() + LEFT * 0.45), run_time=0.7)
            self.play(Create(hl), FadeOut(env), run_time=0.4)
            drop = icon("coin", 0.9)[2].copy().move_to(slot_m.get_top() + UP * 0.4)
            self.play(FadeIn(drop), run_time=0.2)
            self.play(drop.animate.move_to(slot_m[2]), run_time=0.5)
            self.play(FadeOut(drop), Indicate(slot_m, color=MONEY_C), run_time=0.5)
            vo.wait_until("and nothing while idle")
            idle = VGroup(serif("idle: no call, no coin", 22, S.GREY)).next_to(VGroup(code, menu), DOWN, buff=0.45)
            self.play(FadeOut(hl), slot_m.animate.set_opacity(0.35), FadeIn(idle), run_time=0.6)

            vo.wait_until("Two models carry the product")
            band1 = sans("USED · two models carry the product", 24, AWS_C).move_to([STAGE_X, 3.2, 0])
            self.play(FadeOut(VGroup(menu, code, slot_m, slot_l, idle)), ReplacementTransform(ttl, band1),
                      run_time=0.6)
            nova = model_card("Nova 2.5 Sonic", "hears and speaks · billed per second\nof a call, silence included",
                              width=4.6)
            nova_id = mono("amazon.nova-2-5-sonic", 20, AWS_C).next_to(nova, DOWN, buff=0.1).align_to(nova, LEFT)
            nova_m = icon("coin", 0.4).next_to(nova, DOWN, buff=0.08).align_to(nova, RIGHT).shift(LEFT * 0.1)
            nova_g = VGroup(nova, nova_id, nova_m).move_to([-1.1, 1.95, 0])
            ghost = model_card("Nova 2 Sonic", "the M1 default · one env var away", width=4.3, fill=0.0,
                               dashed=True, color=S.GREY)
            ghost.move_to([4.15, 2.1, 0])
            strip_t = serif("season 1: Nova 2 Sonic  →  now: Nova 2.5 Sonic\n"
                            "validation run 14: 45/50 vs 42/50", 20)
            strip_bg = RoundedRectangle(width=strip_t.width + 0.4, height=strip_t.height + 0.3, corner_radius=0.1,
                                        stroke_color=ERR_C, stroke_width=2).set_fill(S.BG, 0.9)
            strip_t.move_to(strip_bg)
            strip = VGroup(strip_bg, strip_t).move_to([STAGE_X + 0.6, 0.5, 0])
            vo.wait_until("Nova two point five Sonic hears")
            self.play(FadeIn(nova_g, shift=RIGHT * 0.2), run_time=0.7)
            vo.wait_until("and its older sibling")
            link = DashedLine(nova.frame.get_right(), ghost.frame.get_left(), color=S.GREY, stroke_width=2)
            self.play(Create(link), FadeIn(ghost, shift=LEFT * 0.2), run_time=0.7)
            self.play(FadeIn(strip, shift=UP * 0.1), run_time=0.5)

            vo.wait_until("Titan text embeddings turns")
            titan = model_card("Titan Text Embeddings V2", "embeds chunks and questions", width=4.6)
            titan_id = mono("amazon.titan-embed-text-v2:0", 20, AWS_C).next_to(titan, DOWN, buff=0.1)
            titan_id.align_to(titan, LEFT)
            titan_m = icon("coin", 0.4).next_to(titan, DOWN, buff=0.08).align_to(titan, RIGHT).shift(LEFT * 0.1)
            titan_g = VGroup(titan, titan_id, titan_m).move_to([-1.1, -0.85, 0])
            self.play(FadeIn(titan_g, shift=RIGHT * 0.2), run_time=0.6)
            chunk = chip("a chunk", STORE_C, size=20, mono_font=False, fill=0.12)
            qn = chip("a question", QUESTION_C, size=20, mono_font=False, fill=0.12)
            ins = VGroup(chunk, qn).arrange(DOWN, buff=0.25).move_to([2.6, -0.85, 0])
            arr = Arrow([3.55, -0.85, 0], [4.35, -0.85, 0], color=ROUTE_C, buff=0, stroke_width=4)
            vec = vector_bars().move_to([5.4, -0.85, 0])
            vec_l = sans("vectors", 20, STORE_C).next_to(vec, DOWN, buff=0.2)
            self.play(FadeIn(ins), run_time=0.4)
            self.play(GrowArrow(arr), run_time=0.3)
            self.play(TransformFromCopy(ins, vec), FadeIn(vec_l), run_time=0.8)
            src = evidence_tag("code", "nova_sonic/config.py:6-8 · careonex_kb/config.py:16")
            src.move_to([STAGE_X, -3.1, 0])
            self.play(FadeIn(src), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 1.4))
            c0 = grid_card("Nova 2.5 Sonic", "M2 · 10-20", "billing", "coin", 0)
            c1 = grid_card("Titan Embed V2", "M2 · 10-03", "billing", "coin", 1)
            self.play(ReplacementTransform(nova_g, c0), ReplacementTransform(titan_g, c1),
                      FadeOut(VGroup(ghost, link, strip, ins, arr, vec, vec_l, src, band1)), run_time=1.0)

        # 1 ---------------------------------------------------------------- band 2 "evaluation only"
        with self.voiceover(SAY[1]) as vo:
            band2 = VGroup(sans("EVALUATION ONLY · let in on 10-20", 24, EVAL_C),
                           chip("EVAL", EVAL_C, size=20, fill=0.15)).arrange(RIGHT, buff=0.3)
            band2.move_to([STAGE_X, 3.2, 0])
            self.play(FadeIn(band2, shift=DOWN * 0.1), run_time=0.5)
            # offline evaluation: generator -> judge
            vo.wait_until("Nova Pro writes answers")
            q_env = envelope(0.45)
            pro = model_card("Nova Pro", "answer generator", width=2.5, color=EVAL_C, fill=0.08, name_size=22)
            ans = chip("answer", S.WHITE, size=20, mono_font=False, fill=0.05)
            judge = model_card("Nova 2 Lite", "judge", width=2.3, color=EVAL_C, fill=0.08, name_size=22)
            score = chip("score", OK_C, size=20, mono_font=False, fill=0.15)
            row_a = VGroup(q_env, pro, ans, judge, score).arrange(RIGHT, buff=0.45).move_to([STAGE_X, 1.95, 0])
            arrows_a = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.06, color=ROUTE_C, stroke_width=3,
                                      max_tip_length_to_length_ratio=0.35)
                                for a, b in zip(row_a, row_a[1:])])
            off = sans("offline evaluation", 20, S.GREY).next_to(row_a, UP, buff=0.18)
            self.play(FadeIn(q_env), FadeIn(pro), FadeIn(off), run_time=0.5)
            self.play(GrowArrow(arrows_a[0]), run_time=0.3)
            self.play(GrowArrow(arrows_a[1]), FadeIn(ans, shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("and Nova two Lite judges")
            self.play(FadeIn(judge), GrowArrow(arrows_a[2]), run_time=0.5)
            self.play(GrowArrow(arrows_a[3]), FadeIn(score, scale=1.3), run_time=0.5)
            # Cohere Rerank vs ours
            vo.wait_until("Cohere Rerank competes")
            coh = model_card("Cohere Rerank 3.5", "comparison", width=3.3, color=EVAL_C, fill=0.08, name_size=22)
            ours = svc("our reranker", None, width=3.0)
            vs = serif("vs", 26, S.GREY)
            row_b = VGroup(coh, vs, ours).arrange(RIGHT, buff=0.4).move_to([STAGE_X - 0.5, 0.1, 0])
            self.play(FadeIn(coh, shift=RIGHT * 0.2), FadeIn(vs), FadeIn(ours, shift=LEFT * 0.2), run_time=0.6)
            bars = VGroup(*[Rectangle(width=0.5, height=0.12, stroke_width=0).set_fill(c, 0.9)
                            for c in (STORE_C, QUESTION_C, ROUTE_C, S.BLUE)]).arrange(DOWN, buff=0.06)
            bars.next_to(row_b, RIGHT, buff=0.5)
            self.play(FadeIn(bars), run_time=0.3)
            order = [2, 0, 3, 1]
            tgt = [bars[i].get_center() for i in range(4)]
            self.play(*[bars[i].animate.move_to(tgt[order.index(i)]) for i in range(4)], run_time=0.7)
            # retrieve's search mode switch
            vo.wait_until("And Nova Lite plans")
            ret = svc("retrieve", "search_mode", width=2.6, sub_size=20)
            base = chip("baseline · default", OK_C, size=20, mono_font=False, fill=0.15)
            intent = chip("intent", S.GREY, size=20, mono_font=True, fill=0.05)
            modes = VGroup(base, intent).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            lite = model_card("Nova Lite", "plans extra searches", width=2.9, color=EVAL_C, fill=0.08,
                              name_size=22)
            row_c = VGroup(ret, modes, lite).arrange(RIGHT, buff=0.5).move_to([STAGE_X, -1.75, 0])
            knob = SurroundingRectangle(base, color=QUESTION_C, buff=0.05, corner_radius=0.1)
            to_lite = Arrow(intent.get_right(), lite.get_left(), buff=0.08, color=ROUTE_C, stroke_width=3)
            lite.set_opacity(0.4)
            self.play(FadeIn(ret), FadeIn(modes), FadeIn(lite), Create(knob), run_time=0.6)
            vo.wait_until("in one optional search mode")
            self.play(knob.animate.move_to(intent).stretch_to_fit_width(intent.width + 0.1), run_time=0.4)
            self.play(GrowArrow(to_lite), lite.animate.set_opacity(1), run_time=0.5)
            vo.wait_until("which is off by default")
            self.play(knob.animate.move_to(base).stretch_to_fit_width(base.width + 0.1), FadeOut(to_lite),
                      lite.animate.set_opacity(0.4), run_time=0.5)
            src2 = evidence_tag("code", "retriever.py:445-452 · docker-compose.yml:146")
            src2.move_to([STAGE_X, -3.1, 0])
            self.play(FadeIn(src2), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 1.0))
            c2 = grid_card("4 models", "eval only", "eval", "coin", 2, second_color=EVAL_C)
            self.play(ReplacementTransform(VGroup(pro, judge, coh, lite), c2),
                      FadeOut(VGroup(band2, q_env, ans, score, arrows_a, off, vs, ours, bars, ret, modes, knob, src2)),
                      run_time=0.9)

        # 2 ---------------------------------------------------------------- "us." = a cross-region profile
        with self.voiceover(SAY[2]) as vo:
            mid = mono("us.amazon.nova-2-lite-v1:0", 32, S.WHITE).move_to([STAGE_X, 2.1, 0])
            us_part = mid[:3]
            self.play(FadeIn(mid), run_time=0.5)
            vo.wait_until("start with U S dot")
            ul = Underline(us_part, color=QUESTION_C, stroke_width=4)
            self.play(us_part.animate.set_color(QUESTION_C), Create(ul), run_time=0.5)
            vo.wait_until("That marks a cross-region profile")
            prof = chip("cross-region inference profile", QUESTION_C, size=22, mono_font=False, fill=0.12)
            prof.next_to(mid, DOWN, buff=0.3)
            self.play(FadeIn(prof, shift=UP * 0.1), run_time=0.5)
            acct = RoundedRectangle(width=3.0, height=1.5, corner_radius=0.14, stroke_color=AWS_C, stroke_width=2.5)
            acct = DashedVMobject(acct, num_dashes=40)
            acct_l = VGroup(sans("our account", 22, AWS_C), sans("calls from us-east-1", 20, S.GREY))
            acct_l.arrange(DOWN, buff=0.08)
            acct_g = VGroup(acct, acct_l).move_to([-1.6, -0.7, 0])
            acct_l.move_to(acct)
            regions = VGroup()
            for i, r in enumerate(("us-east-1", "us-east-2", "us-west-2")):
                d = Dot(radius=0.1, color=AWS_C)
                lab = mono(r, 20, S.WHITE).next_to(d, RIGHT, buff=0.15)
                regions.add(VGroup(d, lab).move_to([4.6, 0.3 - 0.8 * i, 0]))
            self.play(FadeIn(acct_g), LaggedStart(*[FadeIn(r) for r in regions], lag_ratio=0.2), run_time=0.8)
            vo.wait_until("AWS may serve the call")
            for k in (2, 1):
                e = envelope(0.4).move_to(acct.get_right() + RIGHT * 0.3)
                self.play(FadeIn(e), run_time=0.15)
                self.play(e.animate.move_to(regions[k][0].get_center() + LEFT * 0.35), run_time=0.6)
                self.play(Flash(regions[k][0], color=AWS_C), FadeOut(e), run_time=0.4)
            vo.wait_until("but the bill and the rulebook")
            bill = VGroup(icon("coin", 0.4), sans("bill + rulebook", 20, MONEY_C)).arrange(RIGHT, buff=0.15)
            back = CurvedArrow(regions[1][0].get_center() + DOWN * 0.2, acct.get_bottom() + DOWN * 0.05,
                               color=MONEY_C, angle=-TAU / 6)
            bill.next_to(back, DOWN, buff=0.1)
            self.play(Create(back), FadeIn(bill), run_time=0.8)
            self.play(Indicate(acct_l[0], color=AWS_C), run_time=0.6)
            tag = inferred("AWS documentation").move_to([STAGE_X, -3.1, 0])
            self.play(FadeIn(tag), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(VGroup(mid, ul, prof, acct_g, regions, back, bill, tag)), run_time=0.6)

        # 3 ---------------------------------------------------------------- band 3 "allowed but unused"
        with self.voiceover(SAY[3]) as vo:
            band3 = sans("ALLOWED BUT UNUSED · never called", 24, AWS_C).move_to([STAGE_X, 3.2, 0])
            self.play(FadeIn(band3), run_time=0.4)
            specs = [("Nova Micro", None), ("Nova Multimodal\nEmbeddings", None), ("Cohere Embed v4", None),
                     ("Voxtral Mini / Small", None), ("Polly", "text to speech"), ("Claude Sonnet /\nHaiku 5.5", None)]
            cards = VGroup(*[model_card(n, s, width=3.2, fill=0.0, dashed=True, name_size=22) for n, s in specs])
            for c in cards:
                c.frame.stretch_to_fit_height(0.95)
                c[1].move_to(c.frame).align_to(c.frame, LEFT).shift(RIGHT * 0.2)
                c[2].become(DashedVMobject(c.frame.copy().set_fill(opacity=0).set_stroke(AWS_C, 2.5, opacity=1),
                                           num_dashes=40))
            cards.arrange_in_grid(rows=2, cols=3, buff=(0.25, 0.2)).move_to([STAGE_X, 1.85, 0])
            lock = padlock(S.WHITE, 0.35).move_to(cards[5].frame.get_corner(UR) + LEFT * 0.3 + DOWN * 0.32)
            lock_note = serif("AWS hadn't enabled them for the account on 10-20", 20, S.GREY)
            lock_note.next_to(cards, DOWN, buff=0.15).align_to(cards, RIGHT)
            groups = [("Nova Micro", [0]), ("two embedding models", [1, 2]), ("Voxtral", [3]), ("Polly", [4]),
                      ("and two Claude models", [5])]
            for an, idx in groups:
                vo.wait_until(an)
                self.play(*[FadeIn(cards[i], shift=DOWN * 0.1) for i in idx], run_time=0.4)
            vo.wait_until("that AWS had not even enabled")
            self.play(FadeIn(lock, scale=1.3), FadeIn(lock_note), run_time=0.5)
            # the search: IAM documents vs our code
            vo.wait_until("They appear only in the permission documents")
            pile_a = VGroup(*[RoundedRectangle(width=0.42, height=0.55, corner_radius=0.05, stroke_color=S.WHITE,
                                               stroke_width=2) for _ in range(4)]).arrange(RIGHT, buff=0.1)
            pile_b = VGroup(*[RoundedRectangle(width=0.42, height=0.55, corner_radius=0.05, stroke_color=S.BLUE,
                                               stroke_width=2) for _ in range(6)]).arrange(RIGHT, buff=0.1)
            la = sans("IAM documents", 20, S.WHITE).next_to(pile_a, UP, buff=0.12)
            lb = sans("app + eval code", 20, S.BLUE).next_to(pile_b, UP, buff=0.12)
            A = VGroup(la, pile_a)
            B = VGroup(lb, pile_b)
            VGroup(A, B).arrange(RIGHT, buff=1.2).move_to([STAGE_X - 0.6, -1.3, 0])
            self.play(FadeIn(A), FadeIn(B), run_time=0.5)
            lens = VGroup(Circle(radius=0.22, stroke_color=QUESTION_C, stroke_width=3),
                          Line([0.15, -0.15, 0], [0.4, -0.4, 0], color=QUESTION_C, stroke_width=4))
            lens.move_to(pile_a[0])
            self.play(FadeIn(lens), run_time=0.2)
            hits = VGroup()
            for d in pile_a:
                self.play(lens.animate.move_to(d), run_time=0.18)
                hits.add(mark_ok(0.24).move_to(d))
                self.add(hits[-1])
            self.play(lens.animate.move_to(pile_b[0]), run_time=0.3)
            self.play(lens.animate.move_to(pile_b[-1]), run_time=0.7)
            zero = sans("0 hits", 22, ERR_C).next_to(pile_b, RIGHT, buff=0.25)
            self.play(FadeOut(lens), FadeIn(zero), run_time=0.4)
            meas = evidence_tag("measured", "found only in IAM documents, never in app or eval code")
            meas.move_to([STAGE_X, -2.3, 0])
            self.play(FadeIn(meas), run_time=0.4)
            vo.wait_until("An allowed door you never open")
            door = VGroup(RoundedRectangle(width=0.6, height=0.9, corner_radius=0.05, stroke_color=AWS_C,
                                           stroke_width=2.5), Dot(radius=0.05, color=AWS_C).shift(RIGHT * 0.17))
            still = icon("coin", 0.5)
            nothing = serif("an allowed door you never open costs nothing", 24, MONEY_C)
            row = VGroup(door, still, nothing).arrange(RIGHT, buff=0.3).move_to([STAGE_X, -3.1, 0])
            self.play(FadeIn(row), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 1.0))
            c3 = grid_card("6 models", "allowed only", "unused", None, 3)
            self.play(ReplacementTransform(cards, c3),
                      FadeOut(VGroup(band3, lock, lock_note, A, B, hits, zero, meas, row)), run_time=0.9)

        # 4 ---------------------------------------------------------------- quick check: silence is billed
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Which model bills even while nobody speaks?", width=9.0)
            qc.move_to([STAGE_X, 2.4, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.5)
            # a call timeline: speech, silence, speech; coins fall at a steady rate all along
            x0, x1, y = -2.8, 4.2, -0.2
            lane = Line([x0, y, 0], [x1, y, 0], color=S.GREY_DARK, stroke_width=2)
            mic = VGroup(RoundedRectangle(width=0.3, height=0.5, corner_radius=0.15, stroke_color=S.WHITE,
                                          stroke_width=2.5),
                         Line([0, -0.35, 0], [0, -0.5, 0], color=S.WHITE, stroke_width=2.5))
            mic.next_to(lane, LEFT, buff=0.35)
            import math
            segs = [(x0, 0.0, True), (0.0, 2.0, False), (2.0, x1, True)]
            wave = VGroup()
            for a, b, talk in segs:
                pts = []
                n = int((b - a) * 12)
                for k in range(n + 1):
                    x = a + (b - a) * k / n
                    amp = 0.35 * abs(math.sin(x * 3.1)) * math.sin(x * 17) if talk else 0.0
                    pts.append([x, y + amp, 0])
                w = VMobject(stroke_color=ROUTE_C if talk else S.GREY, stroke_width=3).set_points_as_corners(pts)
                wave.add(w)
            sil = sans("silence", 20, S.GREY).move_to([1.0, y + 0.45, 0])
            slot = icon("coin", 0.7).move_to([5.6, y, 0])
            self.play(FadeIn(mic), Create(lane), run_time=0.4)
            vo.wait_until("Nova Sonic")
            ans = answer_card("Nova Sonic: the mic streams the whole session,\nsilence included. Close the call.",
                              width=8.5, size=24)
            ans.move_to([STAGE_X, -2.15, 0])
            self.play(FadeIn(ans, shift=UP * 0.1), Create(wave, rate_func=linear), FadeIn(sil), FadeIn(slot),
                      run_time=1.6)
            coins = [icon("coin", 0.7)[2].copy().move_to([x, y - 0.6, 0]) for x in (-2.0, -0.6, 1.0, 2.6)]
            for c in coins:
                self.play(FadeIn(c), run_time=0.1)
                self.play(c.animate.move_to(slot[2]), run_time=0.3)
                self.remove(c)
            vo.wait_until("so silence is billed")
            billed = sans("billed as input too", 20, MONEY_C).move_to([1.0, y - 0.55, 0])
            self.play(FadeIn(billed), Indicate(sil, color=MONEY_C), run_time=0.6)
            vo.wait_until("Close the call")
            hang = mark_bad(0.4).move_to(mic)
            self.play(FadeIn(hang), wave.animate.set_stroke(opacity=0.3), slot.animate.set_opacity(0.35),
                      run_time=0.6)
            src = evidence_tag("notes", "TEAM_SETUP.md:659-669").move_to([STAGE_X, -3.25, 0])
            self.play(FadeIn(src), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
