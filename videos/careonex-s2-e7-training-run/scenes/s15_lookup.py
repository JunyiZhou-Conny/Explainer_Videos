"""S15 · Inside one lookup, then the voice side (OneLookup; ModelConveyor beat 2 and 3).

0. The season's YELLOW question enters the BLUE retrieve container. The /rerank toy (ILLUSTRATION of API.md:127-146,
   scored by the laptop-trained twin): two passages fly into the cross-encoder; -9.19 and +5.11 pop out and land on a
   logit number line; the cards swap (order [1, 0]); latency_ms 23.
1. A real /retrieve reply, trimmed (API.md:195-243, KB id as <KB_ID>): ten pairs enter the library in one batch; the
   pinned summary (rerank_score null, preferred true), the $2,982 passage 3.90, rerank_status used, 545 ms.
   INFERRED: scored by the laptop-trained twin (date arithmetic, BRIEF conflict table).
2. One worker desk and a 1,000 ms clock (cross_encoder_reranker.py:56-73, :97-109): run 1 reorders (used); run 2 the
   clock runs out, the passages slide past the desk in Bedrock's order (fallback). Teaser: E8.
3. Two terminals: just up -> not_requested (rerank.py:25-29) vs just serve-cross-encoder -> used (justfile:52-54).
   Errata design.md:398.
4. The last hop: JSON -> the BLUE voice agent's 3-row table (retrieval.py:57-67, :101; default baseline mode) -> Nova;
   hop 8 lights fully.
5. PONDER P5 "GPU to train, CPU to serve. Why?" and its answer (2,611 x 3 passes vs 10 pairs; an always-on GPU bills
   every hour).
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder, person_icon
from explainer.scene import VoiceScene

from common import (ARROW_C, ERR_C, KITCHEN_C, LIB_C, MONEY_C, NARRATION, OUR_C, PASS_C, QUESTION_C, SEASON_Q,
                    STORE_C, chip, coin, evidence_tag, inferred, mono, sans, serif, terminal, text_panel)
from s10_pipeline import hop_strip

SAY = NARRATION["S15"]


def box(tag: str, name: str, color: str, width: float, height: float, name_size: float = 24) -> VGroup:
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=color,
                             stroke_width=2.5).set_fill(color, 0.08)
    t = sans(tag.upper(), 20, color)
    n = mono(name, name_size, S.WHITE)
    lab = VGroup(t, n).arrange(DOWN, buff=0.06)
    lab.move_to(frame.get_top() + DOWN * (lab.height / 2 + 0.15))
    g = VGroup(frame, lab)
    g.frame, g.lab = frame, lab
    return g


def card(i: int, color: str = S.WHITE, side: float = 0.4) -> VGroup:
    sq = RoundedRectangle(width=side, height=side, corner_radius=0.05, stroke_color=color,
                          stroke_width=2).set_fill(color, 0.15)
    return VGroup(sq, mono(str(i), 20, S.WHITE).move_to(sq))


def gpu_chip(label: str, color: str, side: float = 1.3) -> VGroup:
    sq = RoundedRectangle(width=side, height=side, corner_radius=0.1, stroke_color=color,
                          stroke_width=3).set_fill(color, 0.15)
    pins = VGroup()
    for k in range(5):
        off = -side / 2 + side * (k + 1) / 6
        pins.add(Line(sq.get_top() + RIGHT * off, sq.get_top() + RIGHT * off + UP * 0.15, color=color,
                      stroke_width=2))
        pins.add(Line(sq.get_bottom() + RIGHT * off, sq.get_bottom() + RIGHT * off + DOWN * 0.15, color=color,
                      stroke_width=2))
    return VGroup(sq, pins, mono(label, 30, S.WHITE).move_to(sq))


class OneLookup(VoiceScene):
    def construct(self):
        trk = hop_strip(7)
        half = trk[0][1][7]
        half.set_fill(ARROW_C, 0.3)
        trk[1].set_opacity(0.6)

        # 0 ---------------------------------------------------------------- the /rerank toy
        q = VGroup(serif(SEASON_Q, 26, S.BG))
        q_bg = RoundedRectangle(width=q.width + 0.4, height=q.height + 0.26, corner_radius=0.1,
                                stroke_width=0).set_fill(QUESTION_C, 0.95)
        q_bg.move_to(q)
        qs = VGroup(q_bg, q).move_to([0, 2.5, 0])
        ret = box("container", "retrieve", OUR_C, 2.7, 2.6).move_to([-4.95, 0.55, 0])
        lib = RoundedRectangle(width=2.35, height=1.0, corner_radius=0.1, stroke_color=LIB_C,
                               stroke_width=2).set_fill(LIB_C, 0.1)
        lib.move_to(ret.frame.get_bottom() + UP * 0.75)
        lib_l = VGroup(sans("LIBRARY", 20, LIB_C), mono("cross-encoder", 20, S.WHITE)).arrange(DOWN, buff=0.04)
        lib_l.move_to(lib)
        texts = ["LTSS are additional services…", "If your income is higher than $2,982 per month in 2026…"]
        cards = VGroup()
        for k, t in enumerate(texts):
            tt = serif(t, 20, S.WHITE)
            bg = RoundedRectangle(width=7.95, height=0.62, corner_radius=0.1, stroke_color=S.WHITE,
                                  stroke_width=1.8).set_fill(S.GREY_DARKER, 1)
            if tt.width > 7.55:
                tt.scale_to_fit_width(7.55)
            tt.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.2)
            idx = mono(str(k), 20, S.GREY).next_to(bg, LEFT, buff=0.12)
            cards.add(VGroup(bg, tt, idx))
        cards[0].move_to([0.95, 1.25, 0])
        cards[1].move_to([0.95, 0.35, 0])
        scores = [mono("−9.19", 26, ERR_C), mono("+5.11", 26, PASS_C)]
        for sc, c in zip(scores, cards):
            sc.next_to(c[0], RIGHT, buff=0.2)
        # the logit number line
        nl_x0, nl_x1, lo, hi = -2.0, 5.6, -10.0, 6.0
        val_x = lambda v: nl_x0 + (nl_x1 - nl_x0) * (v - lo) / (hi - lo)  # noqa: E731
        nl_y = -1.05
        nline = Line([nl_x0, nl_y, 0], [nl_x1, nl_y, 0], color=S.GREY, stroke_width=2.5)
        nticks = VGroup()
        for v in (-10, -5, 0, 5):
            nticks.add(Line([val_x(v), nl_y - 0.08, 0], [val_x(v), nl_y + 0.08, 0], color=S.GREY, stroke_width=2))
            nticks.add(mono(f"{v:+d}" if v else "0", 20, S.GREY).move_to([val_x(v), nl_y - 0.35, 0]))
        more = VGroup(sans("higher = more relevant", 20, S.GREY),
                      Arrow(ORIGIN, RIGHT * 0.8, buff=0, color=S.GREY, stroke_width=3)).arrange(RIGHT, buff=0.1)
        more.next_to(nline, UP, buff=0.12).align_to(nline, RIGHT)
        dots = [Dot([val_x(-9.19), nl_y, 0], radius=0.11, color=ERR_C),
                Dot([val_x(5.11), nl_y, 0], radius=0.11, color=PASS_C)]
        cap = serif("a logit: higher = more relevant; not a probability", 26, S.WHITE).move_to([0.5, -2.35, 0])
        order = VGroup(mono("order [1, 0]", 20, S.WHITE), mono("latency_ms 23", 20, S.GREY)).arrange(
            DOWN, buff=0.08, aligned_edge=LEFT).move_to([-4.95, -1.2, 0])
        tag0 = VGroup(evidence_tag("illustration", "POST /rerank · API.md"),
                      inferred("scored by the laptop-trained twin")).arrange(RIGHT, buff=0.35).move_to([0, -3.2, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), FadeIn(qs, shift=DOWN * 0.2), run_time=0.7)
            self.play(FadeIn(ret), FadeIn(lib), FadeIn(lib_l), run_time=0.5)
            qc = qs.copy()
            self.play(qc.animate.scale(0.2).move_to(ret.frame.get_center() + UP * 0.1).set_opacity(0),
                      Indicate(ret.frame, color=QUESTION_C), run_time=0.9)
            self.remove(qc)
            vo.wait_until("Give the model two passages")
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.3) for c in cards], lag_ratio=0.3),
                      FadeIn(tag0), run_time=0.8)
            for k, (anchor_a, anchor_b) in enumerate((("The one that explains", "scores minus nine"),
                                                     ("The one with the two thousand", "scores plus five"))):
                vo.wait_until(anchor_a)
                ghost = cards[k][0].copy().set_fill(opacity=0.3)
                self.play(ghost.animate.scale(0.15).move_to(lib), Indicate(cards[k][1], color=QUESTION_C,
                                                                           scale_factor=1.03), run_time=0.8)
                self.remove(ghost)
                vo.wait_until(anchor_b)
                sc = scores[k]
                src = sc.copy().move_to(lib)
                self.play(Flash(lib, color=LIB_C, line_length=0.15), run_time=0.3)
                self.play(Transform(src, sc), run_time=0.6)
                self.remove(src)
                self.add(sc)
            vo.wait_until("These are raw scores")
            self.play(Create(nline), FadeIn(nticks), run_time=0.6)
            self.play(*[TransformFromCopy(scores[k], dots[k]) for k in range(2)],
                      FadeIn(more), run_time=0.8)
            pos = [cards[0].get_center(), cards[1].get_center()]
            spos = [scores[0].get_center(), scores[1].get_center()]
            self.play(cards[1].animate.move_to(pos[0]), cards[0].animate.move_to(pos[1]),
                      scores[1].animate.move_to(spos[0]), scores[0].animate.move_to(spos[1]),
                      FadeIn(order, shift=UP * 0.1), path_arc=PI / 3, run_time=0.9)
            vo.wait_until("and they are not probabilities")
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(cards, *scores, nline, nticks, more, *dots, cap, order, tag0)), run_time=0.5)

        # 1 ---------------------------------------------------------------- a real /retrieve reply
        lines = ['{"passages": [',
                 '  {"text": "… income limit … (reviewed summary)",',
                 '   "rerank_score": null, "preferred": true},',
                 '  {"text": "… higher than $2,982 per month …",',
                 '   "rerank_score": 3.90},',
                 '  …],',
                 ' "knowledge_base_id": "<KB_ID>",',
                 ' "rerank_mode": "cross_encoder",',
                 ' "rerank_status": "used",',
                 ' "rerank_latency_ms": 545}']
        reply = text_panel(lines, size=20, border=OUR_C, width=8.2)
        reply.move_to([2.4, -0.4, 0])
        reply_h = mono("POST /retrieve → 200", 20, ARROW_C).next_to(reply, UP, buff=0.1).align_to(reply, LEFT)
        hl = {k: SurroundingRectangle(VGroup(*[reply.rows[i] for i in rows]), color=QUESTION_C, buff=0.05,
                                      stroke_width=2)
              for k, rows in (("pin", (1, 2)), ("score", (3, 4)), ("status", (8,)), ("lat", (9,)))}
        pin = VGroup(Circle(radius=0.11, stroke_width=0).set_fill(ERR_C, 1),
                     Line(ORIGIN, DOWN * 0.25, color=S.GREY, stroke_width=3).shift(DOWN * 0.1))
        pin.move_to([-2.5, (hl["pin"].get_center()[1]) + 0.1, 0])
        pin_l = VGroup(sans("pinned,", 20, QUESTION_C), sans("unscored", 20, QUESTION_C)).arrange(DOWN, buff=0.05)
        pin_l.next_to(pin, DOWN, buff=0.1)
        pairs = VGroup(*[card(i + 1, S.WHITE, 0.36) for i in range(10)]).arrange_in_grid(2, 5, buff=0.08)
        pairs.move_to([-4.95, -1.65, 0])
        pairs_l = sans("10 candidate pairs", 20, S.GREY).next_to(pairs, DOWN, buff=0.12)
        batch = sans("one batch", 20, LIB_C).next_to(ret.frame, DOWN, buff=0.15)
        tag1 = VGroup(evidence_tag("notes", "API.md, trimmed"), inferred("laptop-trained twin")).arrange(
            RIGHT, buff=0.35).move_to([1.5, -3.3, 0])
        arr = Arrow([ret.frame.get_right()[0], -0.5, 0], [reply.get_left()[0], -0.5, 0], buff=0.1, color=ARROW_C,
                    stroke_width=3)
        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("retrieve scores all ten")
            self.play(LaggedStart(*[FadeIn(p, scale=0.5) for p in pairs], lag_ratio=0.06), FadeIn(pairs_l),
                      run_time=0.8)
            self.play(*[p.animate.move_to(lib.get_center()).scale(0.4).set_opacity(0) for p in pairs],
                      FadeOut(pairs_l), run_time=0.9)
            self.play(Flash(lib, color=LIB_C, line_length=0.2), FadeIn(batch), run_time=0.4)
            self.play(GrowArrow(arr), FadeIn(reply), FadeIn(reply_h), FadeIn(tag1), run_time=0.7)
            vo.wait_until("Our reviewed summary")
            self.play(Create(hl["pin"]), FadeIn(pin, shift=DOWN * 0.2), FadeIn(pin_l), run_time=0.5)
            vo.wait_until("The passage with the answer")
            self.play(ReplacementTransform(hl["pin"], hl["score"]), run_time=0.4)
            vo.wait_until("The reply says")
            self.play(ReplacementTransform(hl["score"], hl["status"]), run_time=0.4)
            vo.wait_until("and that it took")
            self.play(ReplacementTransform(hl["status"], hl["lat"]), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(qs, ret, lib, lib_l, batch, reply, reply_h, hl["lat"], pin, pin_l, tag1, arr)),
                  run_time=0.5)
        self.remove(*pairs)

        # 2 ---------------------------------------------------------------- one desk, one clock
        cont = RoundedRectangle(width=12.8, height=4.4, corner_radius=0.16, stroke_color=OUR_C,
                                stroke_width=2.5).set_fill(OUR_C, 0.05).move_to([0, 0.3, 0])
        cont_l = VGroup(sans("CONTAINER", 20, OUR_C), mono("retrieve", 22, S.WHITE)).arrange(RIGHT, buff=0.15)
        cont_l.move_to(cont.get_corner(UL) + RIGHT * (cont_l.width / 2 + 0.25) + DOWN * 0.3)
        libx = RoundedRectangle(width=3.6, height=3.4, corner_radius=0.12, stroke_color=LIB_C,
                                stroke_width=2).set_fill(LIB_C, 0.06).move_to([0, 0.05, 0])
        libx_l = sans("LIBRARY · cross-encoder", 20, LIB_C).next_to(libx, UP, buff=0.08)
        desk_y = -0.6
        desk = VGroup(Rectangle(width=1.5, height=0.14, stroke_width=0).set_fill(S.GREY, 1).move_to([0, desk_y, 0]),
                      Line([-0.6, desk_y, 0], [-0.6, desk_y - 0.55, 0], color=S.GREY, stroke_width=3),
                      Line([0.6, desk_y, 0], [0.6, desk_y - 0.55, 0], color=S.GREY, stroke_width=3))
        worker = person_icon(LIB_C, height=0.55).next_to(desk[0], UP, buff=0.04).shift(LEFT * 0.2)
        desk_l = sans("1 worker", 20, S.GREY).move_to([0, desk_y - 0.85, 0])
        clk_c = np.array([-0.55, 0.95, 0])
        clk = Circle(radius=0.42, stroke_color=S.WHITE, stroke_width=3).move_to(clk_c)
        clk_ticks = VGroup(*[Line(clk_c + 0.34 * np.array([np.sin(a), np.cos(a), 0]),
                                  clk_c + 0.42 * np.array([np.sin(a), np.cos(a), 0]), color=S.WHITE, stroke_width=2)
                             for a in np.linspace(0, 2 * PI, 4, endpoint=False)])
        hand = Line(clk_c, clk_c + UP * 0.36, color=S.WHITE, stroke_width=4)
        clk_l = mono("1,000 ms", 20, S.WHITE).next_to(clk, RIGHT, buff=0.15).shift(UP * 0.17)
        rd_x, rd_y = clk_l.get_left()[0], clk_l.get_center()[1] - 0.36

        def rd(t: str, color=S.GREY):
            m = mono(t, 20, color)
            return m.move_to([rd_x + m.width / 2, rd_y, 0])

        readout = rd("0 ms")
        clock = VGroup(clk, clk_ticks, hand, clk_l)

        def row_at(order_ids, x0, y=desk_y + 0.05):
            g = VGroup(*[card(i, S.WHITE, 0.36) for i in order_ids]).arrange(RIGHT, buff=0.05)
            g.move_to([x0, y, 0])
            return g

        q_x, o_x = -4.1, 4.1
        queue = row_at(range(1, 11), q_x)
        q_lab = sans("Bedrock's order", 20, S.GREY).next_to(queue, DOWN, buff=0.15)
        nxt = VGroup(*[RoundedRectangle(width=0.3, height=0.3, corner_radius=0.04, stroke_color=S.GREY, stroke_width=2) for i in range(1, 11)]).arrange(RIGHT, buff=0.04).set_opacity(0.5)
        nxt.move_to([q_x, 1.25, 0])
        nxt_l = sans("next lookup waits", 20, S.GREY).next_to(nxt, UP, buff=0.1)
        new_order = [2, 1, 5, 3, 4, 7, 6, 8, 10, 9]
        out_pos = row_at(range(1, 11), o_x)
        o_lab_y = desk_y - 0.65
        used = chip("rerank_status: used", PASS_C, size=20, fill=0.15).move_to([o_x, o_lab_y, 0])
        fb = chip("rerank_status: fallback", ERR_C, size=20, fill=0.2).move_to([o_x, o_lab_y, 0])
        cap2 = serif("retrieve keeps Bedrock's order; the voice agent then sorts by date", 24, S.WHITE)
        cap2.move_to([0, -2.4, 0])
        tease = sans("on a smaller machine the clock sometimes ran out: E8", 20, S.GREY).move_to([0, -2.95, 0])
        tag2 = evidence_tag("code", "cross_encoder_reranker.py · rerank_or_keep_order").move_to([0, -3.4, 0])
        better = serif("better, never broken", 24, QUESTION_C).move_to([o_x, 1.25, 0])

        def run_clock(ms: float, rt: float, color=None):
            anims = [Rotate(hand, angle=-2 * PI * ms / 1000, about_point=clk_c),
                     Transform(readout, rd(f"{int(ms):,} ms", color or S.GREY))]
            return AnimationGroup(*anims, run_time=rt, rate_func=linear)

        with self.voiceover(SAY[2]) as vo:
            self.play(FadeIn(cont), FadeIn(cont_l), FadeIn(libx), FadeIn(libx_l), run_time=0.5)
            self.play(FadeIn(desk), FadeIn(worker), FadeIn(desk_l), FadeIn(clock), FadeIn(readout), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in queue], lag_ratio=0.05), FadeIn(q_lab),
                      run_time=0.6)
            vo.wait_until("so one lookup")
            self.play(FadeIn(nxt), FadeIn(nxt_l), run_time=0.4)
            # run 1: in, scored, out reordered
            for c in queue:
                c[1].set_opacity(0)
            self.play(*[c.animate.move_to([0.45, desk_y + 0.2, 0]).scale(0.5) for c in queue], FadeOut(q_lab),
                      run_time=0.7)
            self.play(run_clock(545, 1.1), Wiggle(worker), run_time=1.1)
            by_id = {i + 1: queue[i] for i in range(10)}
            self.play(*[by_id[i].animate.scale(2).move_to(out_pos[k]) for k, i in enumerate(new_order)],
                      run_time=0.8)
            for c in queue:
                c[1].set_opacity(1)
            self.play(FadeIn(used, scale=1.3), run_time=0.3)
            vo.wait_until("And a clock stands")
            self.play(Indicate(clock, color=QUESTION_C), run_time=0.8)
            self.play(FadeOut(queue), FadeOut(used), FadeOut(nxt), FadeOut(nxt_l),
                      Rotate(hand, angle=2 * PI * 545 / 1000, about_point=clk_c),
                      Transform(readout, rd("0 ms")), run_time=0.5)
            q2 = row_at(range(1, 11), q_x)
            self.play(FadeIn(q2), FadeIn(q_lab), run_time=0.4)
            vo.wait_until("If the scores are not back")
            for c in q2:
                c[1].set_opacity(0)
            self.play(*[c.animate.move_to([0.45, desk_y + 0.2, 0]).scale(0.5) for c in q2], FadeOut(q_lab),
                      run_time=0.6)
            self.play(run_clock(1000, 1.6, ERR_C), run_time=1.6)
            self.play(clk.animate.set_color(ERR_C), hand.animate.set_color(ERR_C), Flash(clk, color=ERR_C),
                      run_time=0.4)
            vo.wait_until("retrieve keeps Bedrock's order")
            self.play(*[c.animate.scale(2).move_to([c.get_center()[0], desk_y - 0.55, 0]) for c in q2], run_time=0.3)
            for c in q2:
                c[1].set_opacity(1)
            self.play(*[c.animate.move_to([out_pos[k].get_center()[0], desk_y - 0.55, 0]) for k, c in enumerate(q2)],
                      run_time=0.9)
            self.play(*[c.animate.move_to(out_pos[k]) for k, c in enumerate(q2)], run_time=0.3)
            self.play(FadeIn(fb, scale=1.3), FadeIn(cap2), run_time=0.5)
            vo.wait_until("The reranker can make")
            self.play(FadeIn(tease), FadeIn(tag2), FadeIn(better), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(cont, cont_l, libx, libx_l, desk, worker, desk_l, clock, readout, q2, fb, cap2,
                                 tease, tag2, better)), run_time=0.5)

        # 3 ---------------------------------------------------------------- on your laptop
        t_left = terminal(["$ just up", "…", '"rerank_status":', '   "not_requested"'],
                          title="your laptop · default", width=5.4, size=22)
        t_right = terminal(["$ just serve-cross-encoder \\", "    <model folder>", '"rerank_status":', '   "used"'],
                           title="your laptop · on request", width=5.4, size=22)
        for t, ttl in ((t_left, "your laptop · default"), (t_right, "your laptop · on request")):
            t[2].become(sans(ttl, 20, S.GREY).move_to(t.bar))
        t_left.move_to([-3.2, 0.3, 0])
        t_right.move_to([3.2, 0.3, 0])
        env = VGroup(mono("CAREONEX_RETRIEVE_RERANK unset", 20, S.GREY), mono("→ rerank mode none", 20, S.GREY))
        env.arrange(DOWN, buff=0.06).next_to(t_left, DOWN, buff=0.25)
        cloud = chip("Milestone 3 cloud service · rerank_status: used", OUR_C, size=20, mono_font=False, fill=0.12)
        cloud.move_to([0, 2.5, 0])
        errata = serif("errata: design.md:398 says just up reranks; it does not (:388-389 agrees)", 22, ERR_C)
        errata.move_to([0, -2.85, 0])
        tag3 = evidence_tag("code", "rerank.py · justfile").move_to([3.2, -1.65, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeIn(t_left.bar), FadeIn(t_left[1]), FadeIn(t_left[2]), FadeIn(t_left.body.bg),
                      FadeIn(t_left.rows[0]), run_time=0.5)
            self.play(FadeIn(t_left.rows[1]), run_time=0.3)
            vo.wait_until("Just up reports")
            self.play(FadeIn(t_left.rows[2]), FadeIn(t_left.rows[3]), run_time=0.4)
            self.play(t_left.rows[3].animate.set_color(S.GREY), FadeIn(env), run_time=0.4)
            vo.wait_until("The reranker ran in")
            self.play(FadeIn(cloud, shift=DOWN * 0.15), run_time=0.5)
            vo.wait_until("and it runs locally")
            self.play(FadeIn(t_right.bar), FadeIn(t_right[1]), FadeIn(t_right[2]), FadeIn(t_right.body.bg),
                      FadeIn(t_right.rows[0]), FadeIn(t_right.rows[1]), run_time=0.5)
            self.play(FadeIn(t_right.rows[2]), FadeIn(t_right.rows[3]), run_time=0.4)
            self.play(t_right.rows[3].animate.set_color(PASS_C), FadeIn(tag3), FadeIn(errata), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.5))
        self.play(FadeOut(VGroup(t_left, t_right, env, cloud, errata, tag3)), run_time=0.5)

        # 4 ---------------------------------------------------------------- the voice side
        b_ret = box("container", "retrieve", OUR_C, 2.8, 1.05).move_to([-4.6, 1.95, 0])
        b_voice = box("container", "voice agent", OUR_C, 3.0, 1.05).move_to([0, 1.95, 0])
        b_nova = box("AWS model", "Nova", KITCHEN_C, 2.6, 1.05).move_to([4.6, 1.95, 0])
        a1 = Arrow(b_ret.frame.get_right(), b_voice.frame.get_left(), buff=0.08, color=ARROW_C, stroke_width=3)
        a2 = Arrow(b_voice.frame.get_right(), b_nova.frame.get_left(), buff=0.08, color=ARROW_C, stroke_width=3)
        pkt = chip("JSON", ARROW_C, size=20, fill=0.3).move_to(b_ret.frame.get_right())
        tab_bg = RoundedRectangle(width=12.6, height=2.75, corner_radius=0.14, stroke_color=OUR_C,
                                  stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to([0, -0.55, 0])
        link = DashedLine(b_voice.frame.get_bottom(), tab_bg.get_top(), color=OUR_C, stroke_width=2)
        tab_t = sans("inside the voice agent (default baseline mode)", 20, OUR_C)
        tab_t.next_to(link, RIGHT, buff=0.15)
        cx = [-6.0, -1.85, 2.3]
        heads = [sans("rerank_status", 20, S.GREY), sans("order Nova hears", 20, S.GREY), sans("then", 20, S.GREY)]
        rows_y = [0.45, -0.2, -0.85, -1.5]
        for h, x in zip(heads, cx):
            h.move_to([x, rows_y[0], 0], aligned_edge=LEFT)
        data = [("used", "the model's order kept"), ("fallback", "newest effective_date first"),
                ("not_requested (just up)", "newest effective_date first")]
        cells = []
        for (st, od), y in zip(data, rows_y[1:]):
            c1 = mono(st, 20, PASS_C if st == "used" else (ERR_C if st == "fallback" else S.WHITE))
            c2 = serif(od, 22, S.WHITE)
            c3 = serif("reviewed summary on top", 22, QUESTION_C)
            for c, x in zip((c1, c2, c3), cx):
                c.move_to([x, y, 0], aligned_edge=LEFT)
            cells.append(VGroup(c1, c2, c3))
        rule = Line([-6.2, (rows_y[0] + rows_y[1]) / 2, 0], [6.2, (rows_y[0] + rows_y[1]) / 2, 0], color=S.GREY_DARK,
                    stroke_width=1.5)
        rhl = [SurroundingRectangle(VGroup(*cells[k][:2]), color=QUESTION_C, buff=0.07, stroke_width=2)
               for k in range(3)]
        col3 = SurroundingRectangle(VGroup(*[c[2] for c in cells]), color=QUESTION_C, buff=0.1, stroke_width=2)
        tag4 = VGroup(evidence_tag("code", "voice · knowledge/retrieval.py"), sans("as in E4", 20, S.GREY)).arrange(
            RIGHT, buff=0.3).move_to([0, -2.4, 0])
        phone = VGroup(RoundedRectangle(width=0.34, height=0.6, corner_radius=0.06, stroke_color=S.WHITE,
                                        stroke_width=2.5),
                       Dot(radius=0.03, color=S.WHITE).shift(DOWN * 0.22))
        phone.next_to(b_nova.frame, RIGHT, buff=0.15)
        final = serif("a file in S3 → a phone call", 26, S.WHITE).move_to([0, -3.15, 0])
        trk_full = hop_strip(7)
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeIn(b_ret), FadeIn(b_voice), FadeIn(b_nova), GrowArrow(a1), GrowArrow(a2), run_time=0.6)
            self.play(FadeIn(pkt), run_time=0.2)
            self.play(pkt.animate.move_to(b_voice.frame.get_left()), run_time=0.8)
            self.play(pkt.animate.scale(0.3).move_to(b_voice.frame.get_center()).set_opacity(0), run_time=0.3)
            vo.wait_until("The voice agent keeps")
            self.play(Create(link), FadeIn(tab_t), FadeIn(tab_bg), FadeIn(VGroup(*heads)), Create(rule),
                      FadeIn(VGroup(*[c[:2] for c in cells])), run_time=0.7)
            self.play(Create(rhl[0]), run_time=0.4)
            vo.wait_until("Otherwise it puts")
            self.play(ReplacementTransform(rhl[0], rhl[1]), Create(rhl[2]), FadeIn(tag4), run_time=0.5)
            vo.wait_until("Either way")
            self.play(FadeOut(rhl[1]), FadeOut(rhl[2]), LaggedStart(*[FadeIn(c[2], shift=LEFT * 0.2) for c in cells],
                                                                    lag_ratio=0.2), run_time=0.7)
            self.play(Create(col3), run_time=0.4)
            vo.wait_until("That is how a file")
            pkt.scale(1 / 0.3).set_opacity(1).move_to(b_voice.frame.get_right())
            self.play(pkt.animate.move_to(b_nova.frame.get_left()), run_time=0.8)
            self.play(FadeOut(pkt), FadeIn(phone, shift=UP * 0.1), Indicate(b_nova.frame, color=KITCHEN_C),
                      Transform(trk, trk_full), FadeIn(final), run_time=0.8)
            self.play(Flash(trk[0][1][7], color=ARROW_C), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.3))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 5 ---------------------------------------------------------------- ponder: GPU to train, CPU to serve
        g = gpu_chip("GPU", KITCHEN_C).move_to([-2.6, 0.2, 0])
        c = gpu_chip("CPU", OUR_C).move_to([2.6, 0.2, 0])
        g_l = sans("train", 26, KITCHEN_C).next_to(g, DOWN, buff=0.35)
        c_l = sans("serve", 26, OUR_C).next_to(c, DOWN, buff=0.35)
        with self.voiceover(SAY[5]) as vo:
            vo.wait_until("We trained on a GPU")
            self.play(FadeIn(g, scale=0.8), FadeIn(g_l), run_time=0.5)
            vo.wait_until("but we serve on a CPU")
            self.play(FadeIn(c, scale=0.8), FadeIn(c_l), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(g, c, g_l, c_l)), run_time=0.4)
        card_p = pause_and_ponder(self, "GPU to train, CPU to serve. Why?", seconds=8)

        # 6 ---------------------------------------------------------------- the answer
        lab_x = -6.3
        y_a, y_b, y_c = 1.9, 0.0, -1.8
        la = VGroup(sans("Training", 24, KITCHEN_C), sans("once, on a GPU", 20, S.GREY)).arrange(
            DOWN, buff=0.06, aligned_edge=LEFT).move_to([lab_x, y_a, 0], aligned_edge=LEFT)
        bars = VGroup()
        for e in range(3):
            frame = Rectangle(width=6.0, height=0.26, stroke_color=KITCHEN_C, stroke_width=1.5)
            fill = Rectangle(width=6.0, height=0.26, stroke_width=0).set_fill(KITCHEN_C, 0.6)
            ticks = VGroup(*[Line(UP * 0.13, DOWN * 0.13, color=S.BG, stroke_width=1).move_to(
                [-3.0 + 6.0 * j / 40, 0, 0]) for j in range(1, 40)])
            grp = VGroup(frame, fill, ticks).move_to([-1.15, y_a + 0.35 - e * 0.35, 0])
            bars.add(grp)
        bars_l = VGroup(mono("2,611 × 3 ≈ 7,800", 22, S.WHITE),
                        serif("forward + backward passes", 20, S.GREY)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        bars_l.next_to(bars, RIGHT, buff=0.3)
        lb = VGroup(sans("A lookup", 24, OUR_C), sans("all day, on a CPU", 20, S.GREY)).arrange(
            DOWN, buff=0.06, aligned_edge=LEFT).move_to([lab_x, y_b, 0], aligned_edge=LEFT)
        ten = VGroup(*[card(i + 1, OUR_C, 0.34) for i in range(10)]).arrange(RIGHT, buff=0.06)
        ten.move_to([-3.7 + ten.width / 2, y_b, 0])
        ten_l = VGroup(mono("10 pairs · ≈ 0.5 s", 22, S.WHITE), serif("forward only, one batch", 20, S.GREY)).arrange(
            DOWN, buff=0.06, aligned_edge=LEFT).next_to(ten, RIGHT, buff=0.3)
        lc = VGroup(sans("Always-on GPU", 24, MONEY_C), sans("waiting for calls", 20, S.GREY)).arrange(
            DOWN, buff=0.06, aligned_edge=LEFT).move_to([lab_x, y_c, 0], aligned_edge=LEFT)
        hours = VGroup(*[Line(UP * 0.12, DOWN * 0.12, color=S.GREY, stroke_width=2) for _ in range(24)]).arrange(
            RIGHT, buff=0.22)
        hours.move_to([-3.55 + hours.width / 2, y_c - 0.25, 0])
        h_axis = Line(hours.get_left(), hours.get_right(), color=S.GREY_DARK, stroke_width=2)
        coins = VGroup(*[Circle(radius=0.1, stroke_color=MONEY_C, stroke_width=2).set_fill(MONEY_C, 0.6).move_to(h.get_center() + UP * 0.35) for h in hours])
        c_l = VGroup(mono("24 h", 22, S.WHITE), serif("bills every hour, calls or not", 20, S.GREY)).arrange(
            DOWN, buff=0.06, aligned_edge=LEFT).next_to(hours, RIGHT, buff=0.3).shift(UP * 0.2)
        tag6 = evidence_tag("notes", "training-run.md · API.md").move_to([0, -3.2, 0])
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(card_p), run_time=0.4)
            self.play(FadeIn(la), *[FadeIn(b[0]) for b in bars], run_time=0.4)
            self.play(LaggedStart(*[GrowFromEdge(b[1], LEFT) for b in bars], lag_ratio=0.5),
                      *[FadeIn(b[2]) for b in bars], run_time=1.8)
            self.play(FadeIn(bars_l), run_time=0.4)
            vo.wait_until("A lookup scores")
            self.play(FadeIn(lb), LaggedStart(*[FadeIn(t, scale=0.5) for t in ten], lag_ratio=0.08), run_time=0.8)
            self.play(FadeIn(ten_l), Indicate(ten, color=OUR_C, scale_factor=1.05), run_time=0.6)
            vo.wait_until("And a GPU waiting")
            self.play(FadeIn(lc), Create(h_axis), FadeIn(hours), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(cn, shift=DOWN * 0.3) for cn in coins], lag_ratio=0.15),
                      FadeIn(c_l), FadeIn(tag6), run_time=2.2)
            self.wait(max(0.1, vo.remaining() - 0.3))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
