"""S11 · The whole trip, timed (RequestTrace + LatencyBudget).

1. RequestTrace in full, time flowing down a ms ruler (y ∝ ms, the first ~70 ms of hops at their real scale):
   web → phone book (usually from memory) → load balancer (door list A, connect + seal, every lookup) → task (door
   list B, 8080, key reader ✓). The tracker lights each stop; a side list names them.
2. The handler: two parallel ORANGE arrows to Bedrock (main + curated summary, see E4), ≈ 354 ms; the reranker
   sub-lane: 10 candidates in, 5 out, ≈ 559 ms; the JSON climbs back. TEAM NOTES (medians of 20, README.md:241-251).
3. LatencyBudget: the 12,000 ms bar with a thin sliver; zoom to 0 → 1,600 ms; Bedrock + rerank = 913, the client's
   1,060, the fuzzy PINK "everything else ≈ 150 ms" (arithmetic on medians, PURPLE split inside). The rerank deadline
   (RED dashed) is drawn 1 s after each bar's rerank block starts (CAREONEX_RERANKER_TIMEOUT_MS is the reranker's own
   budget, not a whole-request one).
4. 2 vCPU bar slides in (≈ 150 + 378 + 976 ≈ 1,500), its rerank block brushing its deadline; "4 of 20 fell back".
   Quick check q5.  5. Answer CPU: the fuzzy blocks glow together, the rerank blocks pulse (976 → 559, 4/20 → 0/20).
6. Zoom back out to 12,000 ms: GREY "voice client timeout 12 s"; side card retrieval.py:78-79.
7. Chip "first lookup after a start: + STS + S3 (cached afterwards)"; L22 strip Ingress → Service → Pod.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, BUDGET, CONT_C, ERR_C, GUESS_C, LIB_C, NARRATION, OK_C, PORT_C, QUESTION_C,
                    STOPS, TURN_NOTE, answer_card, budget_block, chip, course_tag, evidence_tag, inferred, mark_ok,
                    mono, padlock, quick_check, sans, serif, text_panel)

SAY = NARRATION["S11"]


# ------------------------------------------------------------------ local helpers
def trk(active: str) -> VGroup:
    """A readable five-stop window of the twelve-stop journey (the full strip would be ~10 pt)."""
    i = STOPS.index(active)
    lo = max(0, min(i - 2, len(STOPS) - 5))
    chips = []
    for j in range(lo, lo + 5):
        on = j == i
        col = PORT_C if on else (S.GREY if j < i else S.GREY_DARK)
        chips.append(chip(STOPS[j], col, size=20, fill=0.35 if on else (0.15 if j < i else 0.04)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.24)
    arrows = VGroup(*[Line(a.get_right() + RIGHT * 0.04, b.get_left() + LEFT * 0.04, color=S.GREY_DARK,
                           stroke_width=2) for a, b in zip(chips, chips[1:])])
    count = sans(f"stop {i + 1} of {len(STOPS)}", 20, S.GREY)
    g = VGroup(count, VGroup(row, arrows)).arrange(RIGHT, buff=0.3)
    if g.width > 13.1:
        g = VGroup(row, arrows)
    if g.width > 13.1:
        g.scale_to_fit_width(13.1)
    g.set_x(0)
    g.to_edge(UP, buff=0.42)
    return g


# the trace's geometry: lanes (x) and time (y = Y0 - K * ms)
LANES = {"web": -4.8, "dns": -3.3, "desk": -1.7, "task": 0.2, "rr": 1.7, "br": 4.3}
Y0, Y1060 = 1.9, -3.25
K = (Y0 - Y1060) / 1060


def ty(ms: float) -> float:
    return Y0 - K * ms


def P(lane: str, y: float) -> np.ndarray:
    return np.array([LANES[lane], y, 0.0])


# the budget bars (x = BX0 + BK * ms)
BX0 = -4.8
BK = 11.2 / 1600


def bx(ms: float) -> float:
    return BX0 + BK * ms


def block(label: str, ms: float, color: str, scale: float = BK, fuzzy: bool = False, height: float = 0.55) -> VGroup:
    return budget_block(label, ms, scale, color, height=height, size=20, fuzzy=fuzzy)


def bar_row(cpu: str, y: float) -> VGroup:
    """rest (fuzzy PINK) + Bedrock (ORANGE) + rerank (light BLUE), left to right from BX0, at height y."""
    b = BUDGET[cpu]
    rest = block(f"≈ {round(b['rest'], -1):.0f}", b["rest"], PORT_C, fuzzy=True)
    br = block(f"Bedrock ≈ {b['bedrock']}", b["bedrock"], AWS_BOX_C)
    rr = block(f"rerank ≈ {b['rerank']}", b["rerank"], LIB_C)
    rest.move_to([BX0 + rest.rect.width / 2, y, 0])
    br.move_to([bx(b["rest"]) + br.rect.width / 2, y, 0])
    rr.move_to([bx(b["rest"] + b["bedrock"]) + rr.rect.width / 2, y, 0])
    for m in (rest, br, rr):
        m.label.move_to(m.rect)
    g = VGroup(rest, br, rr)
    g.rest, g.br, g.rr = rest, br, rr
    return g


def deadline(cpu: str, y: float, h: float = 0.85) -> DashedLine:
    b = BUDGET[cpu]
    x = bx(b["rest"] + b["bedrock"] + 1000)
    return DashedLine([x, y + h / 2, 0], [x, y - h / 2, 0], color=ERR_C, stroke_width=4, dash_length=0.08)


class TripTimed(VoiceScene):
    def hop(self, a, b, color=PORT_C, run_time=0.5, width=3):
        arr = Arrow(a, b, buff=0, color=color, stroke_width=width, max_tip_length_to_length_ratio=0.08,
                    tip_length=0.14)
        tok = Dot(a, radius=0.07, color=QUESTION_C)
        self.add(tok)
        self.play(GrowArrow(arr), tok.animate.move_to(b), run_time=run_time)
        self.remove(tok)
        return arr

    def construct(self):
        # 1 ---------------------------------------------------------------- the trace, top half
        with self.voiceover(SAY[0]) as vo:
            tr = trk("web")
            heads = VGroup(sans("web", 20, CONT_C).move_to([LANES["web"], 2.4, 0]),
                           sans("phone\nbook", 20, AWS_BOX_C).move_to([LANES["dns"], 2.4, 0]),
                           sans("load\nbalancer", 20, AWS_BOX_C).move_to([LANES["desk"], 2.4, 0]),
                           sans("task", 20, CONT_C).move_to([LANES["task"], 2.4, 0]),
                           sans("reranker", 20, LIB_C).move_to([LANES["rr"], 2.4, 0]),
                           sans("Bedrock", 20, AWS_BOX_C).move_to([LANES["br"], 2.4, 0]))
            lanes = VGroup(*[DashedLine([x, Y0 + 0.1, 0], [x, Y1060 - 0.1, 0], color=S.GREY_DARK, stroke_width=1.5,
                                        dash_length=0.1) for x in LANES.values()])
            ruler = VGroup(Line([-6.15, Y0, 0], [-6.15, Y1060, 0], color=S.GREY, stroke_width=2.5))
            for ms in (0, 250, 500, 750, 1000):
                ruler.add(Line([-6.25, ty(ms), 0], [-6.05, ty(ms), 0], color=S.GREY, stroke_width=2.5),
                          mono(str(ms), 20, S.GREY).next_to([-6.05, ty(ms), 0], RIGHT, buff=0.08))
            ruler.add(sans("ms", 20, S.GREY).next_to(ruler[0], UP, buff=0.1))
            tag = evidence_tag("notes", "4 vCPU · medians of 20").move_to([-3.35, -2.15, 0])
            tr_box = [tr]
            self.play(FadeIn(tr), FadeIn(heads), Create(lanes), FadeIn(ruler), run_time=1.0)
            self.play(FadeIn(tag), run_time=0.3)

            side = VGroup()

            def note(text: str, color=S.WHITE):
                t = serif(text, 20, color)
                bg = RoundedRectangle(width=t.width + 0.26, height=t.height + 0.16, corner_radius=0.06,
                                      stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.BG, 1)
                bg.move_to(t)
                g = VGroup(bg, t)
                y = 1.05 - 0.5 * len(side)
                g.move_to([-3.35, y, 0])
                side.add(g)
                return FadeIn(g, shift=LEFT * 0.1)

            def light(stop: str):
                nonlocal_tr = trk(stop)
                anim = AnimationGroup(FadeOut(tr_box[0]), FadeIn(nonlocal_tr))
                tr_box[0] = nonlocal_tr
                return anim

            vo.wait_until("The laptop sends")
            send = Dot(P("web", ty(0)), radius=0.08, color=QUESTION_C)
            self.play(FadeIn(send, scale=2), run_time=0.3)
            vo.wait_until("The phone book")
            self.play(light("phone book"), run_time=0.3)
            a1 = self.hop(P("web", 1.9), P("dns", 1.84), AWS_BOX_C, 0.4, 2)
            a2 = self.hop(P("dns", 1.84), P("web", 1.78), AWS_BOX_C, 0.4, 2)
            self.play(note("phone book · usually from memory", S.GREY), run_time=0.4)
            vo.wait_until("Door list A")
            self.play(light("door list A"), run_time=0.3)
            a3 = self.hop(P("web", 1.78), P("desk", 1.64), PORT_C, 0.6)
            ckA = mark_ok(0.2).move_to(P("desk", 1.64) + LEFT * 0.3 + UP * 0.12)
            self.play(FadeIn(ckA), note("door list A ✓"), run_time=0.4)
            vo.wait_until("Connect and seal")
            self.play(light("seal"), run_time=0.3)
            lk = padlock(0.22).move_to(P("desk", 1.64) + RIGHT * 0.35 + UP * 0.12)
            self.play(FadeIn(lk, scale=0.5), note("connect + seal · every lookup", PORT_C), run_time=0.5)
            vo.wait_until("Then the receptionist")
            self.play(light("receptionist"), run_time=0.3)
            self.play(note("receptionist → clipboard"), run_time=0.4)
            vo.wait_until("the clipboard")
            self.play(light("clipboard"), run_time=0.3)
            vo.wait_until("door list B")
            self.play(light("door list B"), run_time=0.3)
            a4 = self.hop(P("desk", 1.64), P("task", 1.56), PORT_C, 0.5)
            self.play(note("door list B ✓ → door 8080"), run_time=0.4)
            vo.wait_until("door eighty eighty")
            self.play(light("door 8080"), run_time=0.3)
            vo.wait_until("and the key reader")
            self.play(light("key reader"), run_time=0.3)
            ckK = mark_ok(0.2).move_to(P("task", 1.56) + LEFT * 0.3 + UP * 0.12)
            self.play(FadeIn(ckK), note("key reader ✓"), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- Bedrock and the reranker
        with self.voiceover(SAY[1]) as vo:
            self.play(light("Bedrock + reranker"), run_time=0.3)
            vo.wait_until("two Bedrock searches")
            yA, yB = ty(75), ty(90)
            b1 = Arrow(P("task", yA), P("br", yA) + LEFT * 0.15, buff=0, color=AWS_BOX_C, stroke_width=3,
                       tip_length=0.14, max_tip_length_to_length_ratio=0.08)
            b2 = Arrow(P("task", yB), P("br", yB) + RIGHT * 0.15, buff=0, color=AWS_BOX_C, stroke_width=3,
                       tip_length=0.14, max_tip_length_to_length_ratio=0.08)
            l1 = sans("main search", 20, AWS_BOX_C).move_to([2.6, yA + 0.22, 0])
            l2 = sans("curated summary", 20, AWS_BOX_C).move_to([2.75, yB - 0.25, 0])
            t1, t2 = Dot(P("task", yA), radius=0.07, color=QUESTION_C), Dot(P("task", yB), radius=0.07,
                                                                            color=QUESTION_C)
            self.add(t1, t2)
            self.play(GrowArrow(b1), GrowArrow(b2), t1.animate.move_to(b1.get_end()), t2.animate.move_to(b2.get_end()),
                      run_time=0.7)
            self.remove(t1, t2)
            self.play(FadeIn(l1), FadeIn(l2), run_time=0.4)
            e4 = chip("see E4", S.GREY, size=20).move_to([5.75, 2.4, 0])
            self.play(FadeIn(e4), run_time=0.3)
            vo.wait_until("The searching took")
            s1 = Rectangle(width=0.22, height=yA - ty(429), stroke_width=0).set_fill(AWS_BOX_C, 0.6)
            s1.move_to([LANES["br"] - 0.15, (yA + ty(429)) / 2, 0])
            s2 = Rectangle(width=0.22, height=yB - ty(395), stroke_width=0).set_fill(AWS_BOX_C, 0.35)
            s2.move_to([LANES["br"] + 0.15, (yB + ty(395)) / 2, 0])
            s1.save_state()
            s2.save_state()
            s1.stretch(0.01, 1, about_edge=UP)
            s2.stretch(0.01, 1, about_edge=UP)
            self.play(Restore(s1), Restore(s2), run_time=1.4, rate_func=linear)
            yr = ty(429)
            back = Arrow(P("br", yr) + LEFT * 0.26, P("task", yr), buff=0, color=AWS_BOX_C, stroke_width=3,
                         tip_length=0.14, max_tip_length_to_length_ratio=0.08)
            ms354 = mono("≈ 354 ms", 22, AWS_BOX_C).move_to([5.55, 0.75, 0])
            self.play(GrowArrow(back), FadeIn(ms354), run_time=0.5)
            vo.wait_until("Then the reranker")
            ya = ty(432)
            to_rr = Arrow(P("task", ya), P("rr", ya), buff=0, color=LIB_C, stroke_width=3, tip_length=0.14,
                          max_tip_length_to_length_ratio=0.2)
            self.play(GrowArrow(to_rr), run_time=0.3)
            cards = VGroup(*[RoundedRectangle(width=0.3, height=0.18, corner_radius=0.03, stroke_color=S.WHITE,
                                              stroke_width=1.5).set_fill(S.WHITE, 0.15) for _ in range(10)])
            cards.arrange_in_grid(5, 2, buff=(0.12, 0.08)).move_to([2.9, -0.95, 0])
            inl = sans("10 in", 22, S.WHITE).next_to(cards, RIGHT, buff=0.2)
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.2) for c in cards], lag_ratio=0.08), FadeIn(inl),
                      run_time=0.8)
            rb = Rectangle(width=0.3, height=ty(432) - ty(991), stroke_width=0).set_fill(LIB_C, 0.6)
            rb.move_to([LANES["rr"], (ty(432) + ty(991)) / 2, 0])
            rb.save_state()
            rb.stretch(0.01, 1, about_edge=UP)
            keep = [0, 3, 4, 7, 8]
            out5 = sans("5 out", 22, OK_C).move_to(inl)
            self.play(Restore(rb), *[c.animate.set_opacity(0.1) for i, c in enumerate(cards) if i not in keep],
                      *[cards[i].animate.set_stroke(OK_C).set_fill(OK_C, 0.3) for i in keep],
                      Transform(inl, out5), run_time=1.8, rate_func=linear)
            ms559 = mono("≈ 559 ms", 22, LIB_C).move_to([2.9, -1.9, 0])
            self.play(FadeIn(ms559), run_time=0.4)
            # the JSON climbs back
            self.play(light("back"), run_time=0.3)
            yb = ty(993)
            r1 = self.hop(P("rr", yb), P("task", yb), LIB_C, 0.3)
            r2 = self.hop(P("task", yb), P("desk", ty(1030)), PORT_C, 0.4)
            r3 = self.hop(P("desk", ty(1030)), P("web", ty(1060)), PORT_C, 0.5)
            js = chip("JSON", QUESTION_C, size=20).next_to(P("web", ty(1060)), RIGHT, buff=0.15).shift(UP * 0.05)
            self.play(FadeIn(js), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))
        trace = VGroup(heads, lanes, ruler, tag, send, a1, a2, a3, a4, ckA, ckK, lk, side, b1, b2, l1, l2, e4, s1, s2,
                       back, ms354, to_rr, cards, inl, rb, ms559, r1, r2, r3, js)

        # 3 ---------------------------------------------------------------- the budget bar
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(trace), run_time=0.5)
            # first the whole 12 s the client would wait, with the request as a sliver
            full = Rectangle(width=11.2, height=0.55, stroke_color=S.GREY, stroke_width=2).move_to([0.8, 1.55, 0])
            sl = Rectangle(width=11.2 * 1060 / 12000, height=0.55, stroke_width=0).set_fill(QUESTION_C, 0.8)
            sl.align_to(full, LEFT).set_y(1.55)
            ax_big = VGroup(mono("0", 20, S.GREY).next_to(full, UP, buff=0.12).align_to(full, LEFT),
                            mono("12,000 ms", 20, S.GREY).next_to(full, UP, buff=0.12).align_to(full, RIGHT))
            self.play(Create(full), FadeIn(sl), FadeIn(ax_big), run_time=0.6)
            zoom = sans("zoom × 7.5", 20, S.GREY).move_to([0.8, 0.95, 0])
            axis = VGroup(Line([BX0, 2.25, 0], [bx(1600), 2.25, 0], color=S.GREY, stroke_width=2))
            for ms in (0, 400, 800, 1200, 1600):
                axis.add(Line([bx(ms), 2.18, 0], [bx(ms), 2.32, 0], color=S.GREY, stroke_width=2),
                         mono(f"{ms:,}" + (" ms" if ms == 1600 else ""), 20, S.GREY).move_to([bx(ms), 2.55, 0]))
            axis[-1].align_to([bx(1600), 0, 0], RIGHT)
            self.play(FadeIn(zoom), sl.animate.stretch_to_fit_width(BK * 1060).align_to(full, LEFT),
                      FadeOut(full), FadeOut(ax_big), FadeIn(axis), run_time=1.0)
            lab4 = sans("4 vCPU", 22, S.WHITE).move_to([-5.75, 1.55, 0])
            bar4 = bar_row("4", 1.55)
            b4 = BUDGET["4"]
            vo.wait_until("Together that's")
            br0 = bar4.br.copy().shift(LEFT * BK * b4["rest"])
            rr0 = bar4.rr.copy().shift(LEFT * BK * b4["rest"])
            self.play(FadeOut(sl), FadeOut(zoom), FadeIn(lab4), FadeIn(br0, shift=RIGHT * 0.2), run_time=0.6)
            self.play(FadeIn(rr0, shift=RIGHT * 0.2), run_time=0.5)
            s913 = mono("≈ 913", 22, S.WHITE).next_to([bx(913), 1.55 - 0.3, 0], DOWN, buff=0.1)
            self.play(FadeIn(s913), run_time=0.4)
            vo.wait_until("The client measured")
            tick = Line([bx(1060), 2.0, 0], [bx(1060), 1.1, 0], color=QUESTION_C, stroke_width=4)
            tlab = mono("≈ 1,060 end to end", 22, QUESTION_C).next_to(tick, DOWN, buff=0.1)
            self.play(Create(tick), FadeOut(s913), FadeIn(tlab), run_time=0.6)
            vo.wait_until("So everything we drew")
            self.play(Transform(br0, bar4.br), Transform(rr0, bar4.rr), run_time=0.8)
            self.play(FadeIn(bar4.rest), run_time=0.6)
            self.remove(br0, rr0)
            self.add(bar4)
            vo.wait_until("costs roughly")
            self.play(Indicate(bar4.rest, color=PORT_C, scale_factor=1.15), run_time=0.8)
            vo.wait_until("That's a rough budget")
            n1 = VGroup(chip("everything else ≈ 150 ms", PORT_C, size=20, mono_font=False),
                        serif("arithmetic on medians: a rough budget", 22, S.GREY)).arrange(RIGHT, buff=0.25)
            n1.move_to([0, -0.05, 0])
            split = VGroup(inferred(size=20), serif("inside: connect · TLS · desk · the slower search's wait · handler"
                                                    " · JSON", 20, GUESS_C)).arrange(RIGHT, buff=0.2)
            if split.width > 12.8:
                split.scale_to_fit_width(12.8)
            split.move_to([0, -0.6, 0])
            ptr = Arrow(n1[0].get_top(), bar4.rest.get_bottom(), buff=0.1, color=PORT_C, stroke_width=3)
            self.play(FadeIn(n1), GrowArrow(ptr), run_time=0.6)
            vo.wait_until("and it also holds")
            self.play(FadeIn(split, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- 2 vCPU, quick check
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(n1, split, ptr)), run_time=0.4)
            dl4 = deadline("4", 1.55)
            dlab = sans("rerank deadline: 1 s after the rerank starts", 20, ERR_C)
            dlab.move_to([0, 0.75, 0]).align_to([bx(1600), 0, 0], RIGHT)
            self.play(Create(dl4), FadeIn(dlab), FadeOut(tlab), run_time=0.5)
            tlab.next_to(tick, DOWN, buff=0.1)
            vo.wait_until("At two vee CPUs")
            lab2 = sans("2 vCPU", 22, S.WHITE).move_to([-5.75, -0.15, 0])
            bar2 = bar_row("2", -0.15)
            dl2 = deadline("2", -0.15)
            self.play(FadeIn(lab2), FadeIn(bar2, shift=LEFT * 1.5), run_time=0.9)
            self.play(Create(dl2), run_time=0.4)
            t2 = mono("≈ 1,500", 22, S.WHITE).next_to([bx(1500), -0.45, 0], DOWN, buff=0.12).align_to(
                [bx(1500), 0, 0], RIGHT)
            fb = chip("4 of 20 fell back", ERR_C, size=20, mono_font=False).move_to([bx(900), -0.85, 0])
            self.play(FadeIn(t2), FadeIn(fb), run_time=0.5)
            vo.wait_until("Network or CPU")
            qc = quick_check("Network or CPU: which one made 2 vCPU too slow?", width=10).move_to([0, -2.4, 0])
            self.play(FadeIn(qc, shift=UP * 0.15), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- answer: CPU
        with self.voiceover(SAY[4]) as vo:
            ans = answer_card("CPU", width=3, size=30).move_to([-4.6, -2.3, 0])
            self.play(FadeOut(qc), FadeIn(ans), run_time=0.5)
            vo.wait_until("The leftover was")
            same = VGroup(chip("about the same both times", PORT_C, size=20, mono_font=False))
            same.move_to([-2.0, 0.75, 0])
            self.play(Indicate(bar4.rest, color=PORT_C, scale_factor=1.15), Indicate(bar2.rest, color=PORT_C,
                                                                                       scale_factor=1.15),
                      FadeIn(same), run_time=1.0)
            vo.wait_until("What clearly changed")
            self.play(Indicate(bar2.rr, color=S.WHITE, scale_factor=1.06), Indicate(bar4.rr, color=S.WHITE,
                                                                                     scale_factor=1.06), run_time=1.0)
            vo.wait_until("nine hundred seventy-six")
            c1 = mono("rerank   976 → 559 ms", 24, LIB_C).move_to([1.4, -2.0, 0])
            self.play(FadeIn(c1, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("and fallbacks")
            c2 = mono("fallbacks  4/20 → 0/20", 24, OK_C).move_to([1.4, -2.65, 0])
            self.play(FadeIn(c2, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("the reranker sat right")
            self.play(Indicate(dl2, color=ERR_C, scale_factor=1.3), Indicate(bar2.rr, color=ERR_C, scale_factor=1.04),
                      run_time=1.0)
            vo.wait_until("That's why the team doubled")
            dbl = chip("2 → 4 vCPU: the team doubled the task", OK_C, size=20, mono_font=False).move_to([1.4, -3.3, 0])
            self.play(FadeIn(dbl, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- back out to 12 seconds
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(ans, same, c1, c2, dbl, dl4, dl2, dlab, t2, fb, tick, tlab, bar2, lab2)),
                      run_time=0.5)
            s12 = 1600 / 12000
            self.play(bar4.animate.stretch(s12, 0, about_point=np.array([BX0, 1.55, 0])), FadeOut(axis), run_time=1.0)
            for m in (bar4.rest, bar4.br, bar4.rr):
                m.label.set_opacity(0)
            axis2 = VGroup(Line([BX0, 2.25, 0], [bx(1600), 2.25, 0], color=S.GREY, stroke_width=2))
            for ms in (0, 3000, 6000, 9000, 12000):
                x = BX0 + 11.2 * ms / 12000
                axis2.add(Line([x, 2.18, 0], [x, 2.32, 0], color=S.GREY, stroke_width=2),
                          mono(f"{ms:,}" + (" ms" if ms == 12000 else ""), 20, S.GREY).move_to([x, 2.55, 0]))
            axis2[-1].align_to([bx(1600), 0, 0], RIGHT)
            trip = mono("the trip ≈ 1 s", 22, QUESTION_C).next_to(bar4, DOWN, buff=0.15).align_to(bar4, LEFT)
            self.play(FadeIn(axis2), FadeIn(trip), run_time=0.5)
            vo.wait_until("The voice tool would wait")
            xt = bx(1600)
            tmark = Line([xt, 2.0, 0], [xt, 0.9, 0], color=S.GREY, stroke_width=5)
            tml = VGroup(sans("voice client timeout 12 s", 22, S.GREY),
                         mono("careonex_voice/config.py:10", 20, S.GREY)).arrange(DOWN, buff=0.06, aligned_edge=RIGHT)
            tml.next_to(tmark, DOWN, buff=0.1).align_to(tmark, RIGHT)
            span = DoubleArrow([bx(0) + BK * 1600 * 1060 / 12000 + 0.12, 1.55, 0], [xt - 0.08, 1.55, 0], buff=0, color=S.GREY,
                               stroke_width=2, tip_length=0.15)
            self.play(Create(tmark), FadeIn(tml), run_time=0.6)
            vo.wait_until("more than ten times")
            ten = sans("more than 10 × the trip", 22, S.WHITE).next_to(span, UP, buff=0.08)
            self.play(GrowFromCenter(span), FadeIn(ten), run_time=0.6)
            vo.wait_until("A phone conversation")
            card = text_panel([TURN_NOTE], size=20, colors={0: S.GREY}).move_to([0, -1.55, 0])
            cl = VGroup(mono("retrieval.py:78-79", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            cl.next_to(card, UP, buff=0.1).align_to(card, LEFT)
            turn = Line([bx(0) + BK * 1600 * 1000 / 12000, 1.95, 0], [bx(0) + BK * 1600 * 1000 / 12000, 1.15, 0],
                        color=OK_C, stroke_width=4)
            turnl = VGroup(Line(ORIGIN, UP * 0.3, color=OK_C, stroke_width=4), sans("1 s turn target", 20, OK_C)
                           ).arrange(RIGHT, buff=0.12).next_to(trip, RIGHT, buff=0.4)
            self.play(FadeIn(card), FadeIn(cl), run_time=0.6)
            vo.wait_until("a single lookup already overshoots")
            self.play(Create(turn), FadeIn(turnl), Indicate(card, color=S.WHITE, scale_factor=1.03), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- first lookup; the same journey in L22
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(bar4, lab4, axis2, trip, tmark, tml, span, ten, card, cl, turn, turnl)),
                      run_time=0.5)
            first = VGroup(chip("first lookup after a start: + STS + S3 (cached afterwards)", S.GREY, size=22,
                                mono_font=False),
                           VGroup(mono("config.py · lru_cache", 20, S.GREY), evidence_tag("code")).arrange(RIGHT,
                                                                                                         buff=0.2)
                           ).arrange(DOWN, buff=0.15).move_to([0, 1.6, 0])
            self.play(FadeIn(first, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("And in lecture twenty-two's")
            ct = VGroup(course_tag("AC215 L22 · 21:57"), serif("the journey of one click", 22, S.GREY)
                        ).arrange(RIGHT, buff=0.25).move_to([0, 0.2, 0])
            top = ["Ingress", "Service", "Pod"]
            bot = ["ALB", "target group", "task"]
            xs = [-3.6, 0, 3.6]
            topm = VGroup(*[chip(t, S.GREY, size=24, mono_font=False).move_to([x, -1.0, 0]) for t, x in zip(top, xs)])
            botm = VGroup(*[chip(t, AWS_BOX_C if i < 2 else CONT_C, size=24, mono_font=False).move_to([x, -2.3, 0])
                            for i, (t, x) in enumerate(zip(bot, xs))])
            ta = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.12, color=S.GREY, stroke_width=3)
                          for a, b in zip(topm, topm[1:])])
            ba = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.12, color=PORT_C, stroke_width=3)
                          for a, b in zip(botm, botm[1:])])
            ups = VGroup(*[DashedLine(b.get_top(), t.get_bottom(), color=S.GREY_DARK, stroke_width=2,
                                      dash_length=0.08) for t, b in zip(topm, botm)])
            self.play(FadeIn(ct), FadeIn(topm), *[GrowArrow(a) for a in ta], run_time=0.8)
            vo.wait_until("here a load balancer")
            self.play(FadeIn(botm), *[GrowArrow(a) for a in ba], Create(ups), run_time=0.8)
            tok = Dot(botm[0].get_left() + LEFT * 0.3, radius=0.08, color=QUESTION_C)
            self.add(tok)
            self.play(MoveAlongPath(tok, VMobject().set_points_as_corners([botm[0].get_left() + LEFT * 0.3,
                                                                            botm[2].get_center()])),
                      run_time=min(1.5, max(0.5, vo.remaining() - 0.4)), rate_func=linear)
            self.remove(tok)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
