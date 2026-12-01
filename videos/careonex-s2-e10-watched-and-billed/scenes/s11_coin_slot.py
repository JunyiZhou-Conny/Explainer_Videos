"""S11 · The coin slot (CostMeters, meter 1).

Left: the CostMeters panel, four GOLD instruments, all veiled but (1) the coin slot.
1. A Nova 2.5 Sonic call: a thick PINK double line from the laptop; coins drop into the slot at a steady rate the
   whole call, including while a WHITE "…" bubble shows nobody talking. A 1-second waveform turns into 25 ticks.
2. Arithmetic card (MEASURED arithmetic on TEAM_SETUP.md:657-668): listen $0.0225, talk $0.036 → ≈ $0.06 vs the
   team's table $0.06–0.08 per 5-minute test.
3. Fine print: prices for Nova 2 (PURPLE: the default is 2.5).
4. A lookup: one coin per Bedrock KB search; a lookup that names a program drops two (see E4).
5. The pipeline's own coin: `just run` ends with a billed ingestion job (TEAM_SETUP.md:9-10). Then silence.
"""

from manim import *

from explainer.scene import VoiceScene
from common import (AWS_C, CONT_C, chip, HOP_C, MONEY_C, NARRATION, NOVA, OK_C, S, aws_box, coin, coin_slot, evidence_tag,
                    inferred, mono, p2_tracker, person, piggy_bank, sans, see_chips, serif, speech_bubble, stopwatch,
                    svc)

SAY = NARRATION["S11"]
SZ = 20


def tracker_at(active):
    trk = p2_tracker(active, size=SZ)
    trk.shift(DOWN * (trk.get_top()[1] - 3.55))
    return trk


def cost_panel(lit=0):
    """The CostMeters column (left edge): four small GOLD instruments; all but `lit` veiled. .veils, .cells"""
    names = ["coin slot", "stopwatch", "taxi meter", "piggy bank"]
    icons = [coin_slot(0.62), stopwatch(0.3),
             VGroup(RoundedRectangle(width=1.0, height=0.36, corner_radius=0.05, stroke_color=MONEY_C,
                                     stroke_width=2.5).set_fill(S.GREY_DARKER, 1), mono("$ · ·", SZ, MONEY_C)),
             piggy_bank(0.8)]
    cells = VGroup()
    for n, ic in zip(names, icons):
        fr = RoundedRectangle(width=1.75, height=1.42, corner_radius=0.12, stroke_color=MONEY_C,
                              stroke_width=2.2).set_fill(S.GREY_DARKER, 1)
        t = sans(n, SZ, MONEY_C).next_to(fr.get_top(), DOWN, buff=0.1)
        ic.move_to(fr.get_center() + DOWN * 0.2)
        cells.add(VGroup(fr, t, ic))
    cells.arrange(DOWN, buff=0.1).move_to([-5.65, -0.35, 0])
    veils = VGroup(*[Rectangle(width=c[0].width + 0.06, height=c[0].height + 0.06, stroke_width=0)
                     .set_fill(S.BG, 0.72).move_to(c[0]) for i, c in enumerate(cells) if i != lit])
    g = VGroup(cells, veils)
    g.cells, g.veils = cells, veils
    return g


def falls(src, dst, n, run_time, radius=0.13, lag=None):
    """n coins falling one after another from src into dst (each hidden before and after its fall)."""
    src, dst = np.array(src, dtype=float), np.array(dst, dtype=float)
    proto = coin(radius)
    coins = [proto.copy() for _ in range(n)]

    def mk(c):
        def upd(m, a):
            m.become(proto.copy().move_to(src + (dst - src) * a * a))
            if a <= 0.001 or a >= 0.96:
                m.set_opacity(0)
        return upd
    anims = [UpdateFromAlphaFunc(c, mk(c), run_time=0.55) for c in coins]
    return coins, LaggedStart(*anims, lag_ratio=lag if lag is not None else 1.0, run_time=run_time)


def laptop_glyph(label="laptop · browser"):
    scr = RoundedRectangle(width=1.6, height=1.0, corner_radius=0.08, stroke_color=S.GREY, stroke_width=2.5)
    base = Polygon(scr.get_corner(DL) + LEFT * 0.15 + DOWN * 0.06, scr.get_corner(DR) + RIGHT * 0.15 + DOWN * 0.06,
                   scr.get_corner(DR) + RIGHT * 0.25 + DOWN * 0.2, scr.get_corner(DL) + LEFT * 0.25 + DOWN * 0.2,
                   stroke_color=S.GREY, stroke_width=2.5)
    lab = sans(label, SZ, S.GREY).next_to(base, DOWN, buff=0.08)
    mic = VGroup(RoundedRectangle(width=0.16, height=0.3, corner_radius=0.08, stroke_color=S.WHITE, stroke_width=2),
                 Arc(radius=0.15, start_angle=PI, angle=PI, color=S.WHITE, stroke_width=2)).move_to(scr)
    mic[1].move_to(mic[0].get_bottom() + UP * 0.02)
    return VGroup(scr, base, lab, mic)


def double_line(a, b, color=HOP_C, gap=0.06, width=5):
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    return VGroup(Line(a + UP * gap, b + UP * gap, color=color, stroke_width=width),
                  Line(a + DOWN * gap, b + DOWN * gap, color=color, stroke_width=width))


def row(*parts, buff=0.15):
    return VGroup(*parts).arrange(RIGHT, buff=buff)


class CoinSlot(VoiceScene):
    def construct(self):
        trk = tracker_at("coin slot")
        panel = cost_panel(0)
        self.add(trk)
        self.play(FadeIn(panel), run_time=0.6)

        # ------------------------------------------------------------ 1 · the Nova call
        lap = laptop_glyph().move_to([-3.0, 1.75, 0])
        nova = aws_box("Nova 2.5 Sonic", "speech in and out", width=3.2, name_size=22, sub_size=20).move_to([4.9, 1.85, 0])
        call = double_line(lap[0].get_right() + RIGHT * 0.25, nova.get_left() + LEFT * 0.05)
        slot = coin_slot(1.3).move_to([0.9, -0.05, 0])
        slot_l = sans("per call", SZ, MONEY_C).next_to(slot, RIGHT, buff=0.2)
        src = [0.9, 1.75, 0]
        dst = slot.slit.get_center()

        with self.voiceover(SAY[0]) as vo:
            self.play(Indicate(panel.cells[0], color=MONEY_C, scale_factor=1.05), run_time=0.8)
            self.play(FadeIn(slot, shift=UP * 0.2), FadeIn(slot_l), run_time=0.6)
            vo.wait_until("A voice call")
            self.play(FadeIn(lap), FadeIn(nova), run_time=0.6)
            self.play(Create(call), run_time=0.7)
            cs, rain = falls(src, dst, 5, 2.5)
            self.play(rain)
            self.remove(*cs)

            vo.wait_until("and Nova cuts")
            xs = np.linspace(-2.6, 3.6, 400)
            env = 0.25 + 0.3 * np.abs(np.sin(xs * 0.9 + 0.4))
            pts = [np.array([x, -1.35 + e * np.sin(x * 26) * np.cos(x * 3.1), 0]) for x, e in zip(xs, env)]
            wave = VMobject(stroke_color=S.WHITE, stroke_width=2.5).set_points_smoothly(pts)
            span = VGroup(Line([-2.6, -2.15, 0], [3.6, -2.15, 0], color=S.GREY, stroke_width=2),
                          Line([-2.6, -2.25, 0], [-2.6, -2.05, 0], color=S.GREY, stroke_width=2),
                          Line([3.6, -2.25, 0], [3.6, -2.05, 0], color=S.GREY, stroke_width=2))
            span_l = sans("1 second of speech", SZ, S.GREY).next_to(span, DOWN, buff=0.08)
            cs, rain = falls(src, dst, 3, 1.5)
            self.play(Create(wave), FadeIn(span), FadeIn(span_l), rain, run_time=1.5)
            self.remove(*cs)
            ticks = VGroup(*[Line([x, -1.75, 0], [x, -0.95, 0], color=MONEY_C, stroke_width=4)
                             for x in np.linspace(-2.45, 3.45, NOVA["tok_per_s"])])
            cs, rain = falls(src, dst, 3, 1.5)
            self.play(ReplacementTransform(wave, ticks), rain, run_time=1.5)
            self.remove(*cs)
            tl = row(mono("25 tokens", SZ + 4, MONEY_C), sans("a second · tokens are priced", SZ + 2, S.WHITE))
            tl.next_to(span_l, DOWN, buff=0.12)
            self.play(FadeIn(tl, shift=UP * 0.1), run_time=0.5)

            vo.wait_until("Our page streams")
            bub = speech_bubble("…", S.WHITE, 30).move_to([-1.2, 0.75, 0])
            self.play(FadeIn(bub), run_time=0.4)
            sil = sans("nobody talking: the coins keep dropping", SZ + 2, S.WHITE).next_to(slot, DOWN, buff=0.3)
            sil.set_x(slot.get_x())
            self.play(FadeOut(VGroup(ticks, span, span_l, tl)), run_time=0.4)
            self.play(FadeIn(sil), run_time=0.4)
            n = max(3, int(vo.remaining() / 0.5))
            cs, rain = falls(src, dst, n, max(1.0, vo.remaining() - 0.2))
            self.play(rain)
            self.remove(*cs)

        # ------------------------------------------------------------ 2 · the arithmetic card
        X0 = -4.25
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(lap, nova, call, slot, slot_l, bub, sil)), run_time=0.5)
            hdr = row(sans("NOVA PRICES", SZ, MONEY_C), mono("input $3 / million tokens", SZ + 2, S.WHITE),
                      mono("· output $12 / million", SZ + 2, S.WHITE), buff=0.2)
            hdr.move_to([0, 2.55, 0]).align_to([X0, 0, 0], LEFT)
            r1a = serif("5 minutes of open microphone, listening:", SZ + 4, S.WHITE)
            r1b = row(mono("300 s × 25 × $3/M =", SZ + 2, S.GREY), mono("$0.0225", SZ + 6, MONEY_C))
            r2a = serif("say the agent talks 2 of the 5 minutes:", SZ + 4, S.WHITE)
            r2n = sans("assumption", SZ, S.PURPLE)
            r2b = row(mono("120 s × 25 × $12/M =", SZ + 2, S.GREY), mono("$0.036", SZ + 6, MONEY_C))
            r1 = VGroup(r1a, r1b).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            r2 = VGroup(row(r2a, r2n), r2b).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            r1.move_to([0, 1.55, 0]).align_to([X0, 0, 0], LEFT)
            r2.move_to([0, 0.2, 0]).align_to([X0, 0, 0], LEFT)
            # coin columns: listening and talking, then their sum
            BX, BASE, K = 4.6, -1.55, 0.05    # K = height per tenth of a cent
            col1 = Rectangle(width=0.7, height=22.5 * K, stroke_color=MONEY_C, stroke_width=2).set_fill(MONEY_C, 0.45)
            col1.move_to([BX - 0.5, BASE + col1.height / 2, 0])
            col2 = Rectangle(width=0.7, height=36 * K, stroke_color=MONEY_C, stroke_width=2).set_fill(MONEY_C, 0.75)
            col2.move_to([BX + 0.5, BASE + col2.height / 2, 0])
            c1l = mono("2¢", SZ, MONEY_C).next_to(col1, DOWN, buff=0.08)
            c2l = mono("4¢", SZ, MONEY_C).next_to(col2, DOWN, buff=0.08)
            vo.wait_until("Listening is priced")
            self.play(FadeIn(hdr), run_time=0.5)
            self.play(FadeIn(r1a, shift=RIGHT * 0.1), run_time=0.4)
            self.play(FadeIn(r1b), GrowFromEdge(col1, DOWN), FadeIn(c1l), run_time=0.8)
            vo.wait_until("Talking back")
            self.play(FadeIn(r2[0], shift=RIGHT * 0.1), run_time=0.4)
            vo.wait_until("if the agent talks")
            self.play(FadeIn(r2b), GrowFromEdge(col2, DOWN), FadeIn(c2l), run_time=0.8)
            vo.wait_until("So a five-minute")
            line = Line([X0, -0.75, 0], [2.4, -0.75, 0], color=S.GREY_DARK, stroke_width=2)
            tot = row(serif("≈", SZ + 8, MONEY_C), mono("$0.06", SZ + 8, MONEY_C),
                      serif("a five-minute test call", SZ + 4, S.WHITE))
            tot.next_to(line, DOWN, buff=0.2).align_to([X0, 0, 0], LEFT)
            team = row(sans("team's table:", SZ + 2, S.GREY), mono("$0.06–0.08 per 5-minute test", SZ + 2, MONEY_C))
            team2 = mono("$0.70–0.80 per hour", SZ + 2, MONEY_C)
            tv = VGroup(team, team2).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            tv.next_to(tot, DOWN, buff=0.2).align_to([X0, 0, 0], LEFT)
            stack = VGroup()
            six = mono("≈ 6¢", SZ + 4, MONEY_C).next_to(col1, UP, buff=col2.height + 0.1)
            self.play(Create(line), FadeIn(tot), col2.animate.next_to(col1, UP, buff=0), FadeOut(c2l),
                      FadeIn(six), run_time=0.8)
            self.play(FadeIn(tv, shift=UP * 0.1), Circumscribe(tv, color=MONEY_C), run_time=1.0)
            mtag = evidence_tag("measured", "arithmetic on TEAM_SETUP.md:657-668", SZ)
            mtag.move_to([0.5, -3.15, 0])
            self.play(FadeIn(mtag), run_time=0.4)

        # ------------------------------------------------------------ 3 · the footnote
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(mtag), run_time=0.3)
            fine = row(sans("prices for", SZ, S.GREY), mono("Nova 2", SZ, S.WHITE), sans("— we run", SZ, S.GREY),
                       mono("Nova 2.5", SZ, S.WHITE))
            fine.move_to([0, -2.55, 0]).align_to([X0, 0, 0], LEFT)
            self.play(FadeIn(fine), Indicate(hdr, color=S.WHITE, scale_factor=1.03), run_time=0.8)
            vo.wait_until("Whether it costs")
            note = inferred("the default is 2.5: the repo doesn't say if 2.5 costs the same", SZ)
            note.next_to(fine, DOWN, buff=0.15).align_to([X0, 0, 0], LEFT)
            if note.get_right()[0] > 6.5:
                note.scale_to_fit_width(6.5 - X0)
                note.align_to([X0, 0, 0], LEFT)
            self.play(FadeIn(note, shift=UP * 0.1), run_time=0.5)

        card = VGroup(hdr, r1, r2, col1, col2, c1l, six, line, tot, tv, fine, note)

        # ------------------------------------------------------------ 4 · per search, one or two coins
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(card), run_time=0.5)
            ret = svc("retrieve", "one lookup", width=2.4, sub_size=20).move_to([-2.6, 1.3, 0])
            kb = aws_box("Bedrock KB", "Knowledge Base", width=3.0, name_size=22, sub_size=20).move_to([4.6, 1.3, 0])
            pipe = Arrow(ret.get_right(), kb.get_left(), buff=0.1, color=S.GREY, stroke_width=3)
            slot2 = coin_slot(1.1).move_to([4.6, -1.0, 0])
            s2l = sans("per search", SZ, MONEY_C).next_to(slot2, LEFT, buff=0.25)
            frac = sans("a fraction of a cent each", SZ + 2, S.WHITE).next_to(slot2, DOWN, buff=0.25)
            api = mono("src/retrieve/API.md:57", SZ, S.GREY).next_to(frac, DOWN, buff=0.1)
            self.play(FadeIn(ret), FadeIn(kb), GrowArrow(pipe), FadeIn(slot2), FadeIn(s2l), run_time=0.8)

            def search(k=1):
                toks = [Dot(radius=0.1, color=S.YELLOW).move_to(ret.get_right()) for _ in range(k)]
                self.play(LaggedStart(*[t.animate.move_to(kb.get_left()) for t in toks], lag_ratio=0.5),
                          run_time=0.8)
                self.remove(*toks)
                cs, rain = falls(kb.get_bottom() + DOWN * 0.05, slot2.slit.get_center(), k, 0.6 + 0.5 * k, 0.15)
                self.play(Flash(kb.get_bottom(), color=MONEY_C, flash_radius=0.3), rain)
                self.remove(*cs)

            vo.wait_until("charges per search")
            search(1)
            self.play(FadeIn(frac), FadeIn(api), run_time=0.5)
            vo.wait_until("A lookup that names")
            prog = row(sans("names a program", SZ + 2, S.YELLOW), sans("→ 2 searches", SZ + 2, S.WHITE))
            prog.next_to(ret, DOWN, buff=0.3)
            e4 = see_chips("E4", size=SZ).next_to(prog, DOWN, buff=0.15)
            self.play(FadeIn(prog), FadeIn(e4), run_time=0.5)
            search(2)
            two = mono("2 coins", SZ + 4, MONEY_C).next_to(slot2, UP, buff=0.2)
            self.play(FadeIn(two, scale=1.2), run_time=0.4)

        # ------------------------------------------------------------ 5 · the pipeline's own coin; then silence
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(ret, pipe, prog, e4, frac, api, two, s2l)), run_time=0.5)
            run = svc("just run", "kb-sync pipeline", width=2.8, sub_size=20).move_to([-2.4, 1.3, 0])
            steps = VGroup(*[chip(s, S.GREY, size=SZ) for s in ("fetch", "chunk", "upload", "start ingestion")])
            steps.arrange(DOWN, buff=0.08).next_to(run, DOWN, buff=0.2)
            self.play(FadeIn(run), run_time=0.5)
            vo.wait_until("Every pipeline run")
            self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.1) for s in steps], lag_ratio=0.4), run_time=1.4)
            self.play(steps[-1].bg.animate.set_stroke(MONEY_C), run_time=0.3)
            big = coin(0.3).move_to(kb.get_bottom() + DOWN * 0.1)
            bl = sans("ingestion job", SZ, MONEY_C).next_to(big, LEFT, buff=0.15)
            path = Arrow(steps[-1].get_right(), kb.get_left() + DOWN * 0.2, buff=0.1, color=MONEY_C, stroke_width=3)
            self.play(GrowArrow(path), run_time=0.5)
            vo.wait_until("and that job is billed")
            self.play(FadeIn(big), FadeIn(bl), run_time=0.3)
            self.play(big.animate(rate_func=rush_into).move_to(slot2.slit), FadeOut(bl), run_time=0.6)
            self.play(FadeOut(big), Flash(slot2.slit.get_center(), color=MONEY_C, flash_radius=0.45), run_time=0.4)
            warn = VGroup(serif("“starts billed Knowledge Base ingestion jobs”", SZ + 4, S.WHITE),
                          mono("TEAM_SETUP.md:9-10", SZ, S.GREY)).arrange(DOWN, buff=0.08)
            warn.move_to([0.9, -2.55, 0])
            vo.wait_until("That's why")
            who = person(None, 0.5).move_to([0.6, 1.3, 0])
            ask = speech_bubble("ask first", S.WHITE, SZ + 2).next_to(who, UP, buff=0.08)
            self.play(FadeIn(warn), FadeIn(who), FadeIn(ask), run_time=0.6)
            price = inferred("priced by embedding work; no figure in the repo", SZ)
            price.move_to([0.4, -3.25, 0])
            if price.width > 9.0:
                price.scale_to_fit_width(9.0)
            warn.shift(UP * 0.15)
            self.play(FadeIn(price), run_time=0.4)

            vo.wait_until("And when nobody")
            self.play(FadeOut(VGroup(run, steps, path, who, ask, warn, price, kb)), run_time=0.6)
            quiet = VGroup(serif("nobody calls → nothing drops", SZ + 10, S.WHITE),
                           ).next_to(slot2, LEFT, buff=0.6)
            self.play(slot2.animate.move_to([3.6, -0.2, 0]), run_time=0.5)
            quiet.next_to(slot2, LEFT, buff=0.6)
            self.play(FadeIn(quiet), run_time=0.5)
        self.wait(1.2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
