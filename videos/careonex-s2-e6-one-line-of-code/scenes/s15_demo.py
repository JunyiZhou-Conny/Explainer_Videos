"""S15 · just demo: a dress rehearsal (OverlaySheets).

0  the recipe justfile:24-28 (no sts check, no service names); docker-compose.yml as an opaque card, the mock sheet
   slides over it from the right; "later wins": the top sheet's CAREONEX_VOICE_PROVIDER replaces the one below; two
   dashed edge cards (cloud sheet, cross-encoder sheet), unexplained.
1  the mock sheet's keys light one by one; three jobs numbered; born-on chip.
2  split screen just up | just demo: the same two BLUE boxes; on the demo side the ORANGE boxes turn dashed FAKE, the
   ~/.aws tunnel is bricked up (lock 1) and a tripwire sits on retrieve's way to AWS (lock 2).
PONDER P5, then 3 the answer (defence in depth) and the header comment as the bonus.
4  the rehearsal plays: 16,000 bytes of audio, the scripted YELLOW question, one real POST web -> retrieve, 14 passages
   scored by shared words, the top five come back (0.733 ... 0.467), a short tone.
5  real | fake card, CI badge, TEAM NOTES chip, errata line.
Sources: justfile:24-28; docker-compose.mock.yml:7-21; config.py:16-24; mock.py:32-45; fake.py; ci.yml:199, 209-211;
checks/mock_scores.py (MEASURED scores).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, ERR_C, LAYER_C, MOCK_HEADER, MOCK_SCORES, MOCK_YAML, MONEY_C, NARRATION, OK_C,
                    PORT_C, QUESTION, QUESTION_C, TRIPWIRE, answer_card, aws_box, born_on, chip, evidence_tag,
                    inferred, mark_bad, mono, pause_and_ponder, sans, serif, strike, svc, text_panel)

SAY = NARRATION["S15"]

def ipanel(lines, size: float = 20, **kw) -> VGroup:
    """text_panel that keeps leading-space indentation (Text drops leading blanks from its ink box)."""
    p = text_panel(lines, size=size, **kw)
    cw = mono("M" * 20, size).width / 20
    for row, ln in zip(p.rows, lines):
        n = len(ln) - len(ln.lstrip(" "))
        row.shift(RIGHT * n * cw)
    need = p.rows.get_right()[0] - p.bg.get_left()[0] + 0.25
    if need > p.bg.width:
        left = p.bg.get_left()
        p.bg.stretch_to_fit_width(need)
        p.bg.move_to(left, aligned_edge=LEFT)
    return p


BASE = ["x-mounts: &mounts",
        "  volumes:",
        "    - ~/.aws:/home/app/.aws",
        "    - ./data:/data",
        "services:",
        "  retrieve:",
        "    <<: *mounts",
        "  web:",
        "    <<: *mounts"]


def fake_card(title: str, name: str, sub: str, width: float = 2.8) -> VGroup:
    """A dashed ORANGE stand-in box: FAKE title, mono name, serif sub."""
    rows = VGroup(sans(title, 20, AWS_C), mono(name, 20, S.WHITE), serif(sub, 20, S.GREY)).arrange(
        DOWN, buff=0.08, aligned_edge=LEFT)
    r = RoundedRectangle(width=width, height=rows.height + 0.35, corner_radius=0.14, stroke_color=AWS_C,
                         stroke_width=2.5)
    d = DashedVMobject(r, num_dashes=40)
    rows.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.15)
    g = VGroup(d, rows)
    g.frame = r
    return g


def folder_glyph(color: str = S.GREY, width: float = 0.62, height: float = 0.44) -> VGroup:
    body = RoundedRectangle(width=width, height=height, corner_radius=0.05, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.2)
    tab = Polygon(body.get_corner(UL), body.get_corner(UL) + UP * 0.1 + RIGHT * 0.06,
                  body.get_corner(UL) + UP * 0.1 + RIGHT * 0.26, body.get_corner(UL) + RIGHT * 0.32,
                  stroke_color=color, stroke_width=2.5).set_fill(color, 0.2)
    return VGroup(body, tab)


def bricks(width: float = 0.9, height: float = 0.4) -> VGroup:
    r = Rectangle(width=width, height=height, stroke_color=ERR_C, stroke_width=2.5).set_fill(ERR_C, 0.35)
    g = VGroup(r, Line(r.get_left(), r.get_right(), color=ERR_C, stroke_width=1.5))
    for i, y in enumerate((height / 4, -height / 4)):
        for x in ((-0.15, 0.25) if i == 0 else (-0.3, 0.05, 0.35)):
            xx = x * width / 0.9
            g.add(Line(r.get_center() + [xx, y - height / 4, 0], r.get_center() + [xx, y + height / 4, 0],
                       color=ERR_C, stroke_width=1.5))
    return g


def half(cx: float) -> VGroup:
    """One side of the split screen: web, retrieve, Nova, Bedrock KB, ~/.aws with its tunnel."""
    web = svc("web", width=2.3, height=1.0).move_to([cx - 1.75, 1.5, 0])
    ret = svc("retrieve", width=2.3, height=1.0).move_to([cx - 1.75, -0.4, 0])
    nova = aws_box("Nova Sonic", width=2.8).move_to([cx + 1.65, 1.5, 0])
    kb = aws_box("Bedrock KB", width=2.8).move_to([cx + 1.65, -0.4, 0])
    a1 = Arrow(web.frame.get_right(), nova.frame.get_left(), buff=0.08, color=S.GREY, stroke_width=3,
               tip_length=0.16)
    a2 = Arrow(ret.frame.get_right(), kb.frame.get_left(), buff=0.08, color=S.GREY, stroke_width=3, tip_length=0.16)
    a3 = Arrow(web.frame.get_bottom(), ret.frame.get_top(), buff=0.08, color=PORT_C, stroke_width=3,
               tip_length=0.16)
    fold = folder_glyph().move_to([cx - 1.75, -2.45, 0])
    flab = mono("~/.aws", 20, S.WHITE).next_to(fold, LEFT, buff=0.15)
    tun = Line(fold.get_top() + UP * 0.05, ret.frame.get_bottom(), color=S.GREY, stroke_width=5)
    g = VGroup(web, ret, nova, kb, a1, a2, a3, fold, flab, tun)
    g.web, g.ret, g.nova, g.kb, g.a1, g.a2, g.a3, g.fold, g.flab, g.tun = web, ret, nova, kb, a1, a2, a3, fold, flab, tun
    return g


class OverlaySheets(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- the recipe; sheets stack
        with self.voiceover(SAY[0]) as vo:
            rec = ipanel(["demo:   # justfile:24-28",
                              "  docker compose -f docker-compose.yml \\",
                              "      -f docker-compose.mock.yml up --build --wait"], size=20,
                             t2c={"# justfile:24-28": S.GREY})
            rec.move_to([0, 0, 0]).to_corner(UL, buff=0.58)
            self.play(FadeIn(rec), run_time=0.7)
            vo.wait_until("It skips the sign-in check")
            no = VGroup(serif("no sts check", 22, QUESTION_C), serif("no service names", 22, QUESTION_C)
                        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(rec, RIGHT, buff=0.35)
            self.play(FadeIn(no[0]), run_time=0.4)
            self.play(FadeIn(no[1]), run_time=0.4)
            vo.wait_until("lays a second file")
            base = ipanel(BASE, size=20)
            base.move_to([-6.55 + base.width / 2, -0.75, 0])
            bh = sans("docker-compose.yml", 20, S.GREY).next_to(base, UP, buff=0.08).align_to(base, LEFT)
            self.play(FadeIn(base), FadeIn(bh), run_time=0.6)
            mock = ipanel(MOCK_YAML, size=20, border=S.WHITE)
            mock.bg.set_fill(S.GREY_DARKER, 0.88)
            mock.move_to([6.5 - mock.width / 2, -0.85, 0])
            mh = sans("docker-compose.mock.yml", 20, S.WHITE).next_to(mock, UP, buff=0.08).align_to(mock, LEFT)
            target = VGroup(mock, mh)
            start = target.copy().shift(RIGHT * 7)
            self.play(Transform(start, target), run_time=1.1, rate_func=smooth)
            self.remove(start)
            self.add(mock, mh)
            vo.wait_until("Sheets stack")
            vo.wait_until("the later sheet wins")
            lo = base.rows[6]
            hi = mock.rows[5]
            lbox = SurroundingRectangle(lo, buff=0.05, stroke_color=ERR_C, stroke_width=2)
            hbox = SurroundingRectangle(hi, buff=0.05, stroke_color=OK_C, stroke_width=2)
            self.play(Create(lbox), Create(hbox), run_time=0.5)
            s1 = strike(lo, ERR_C, 3)
            wins = VGroup(sans("later", 20, OK_C), sans("wins", 20, OK_C)).arrange(DOWN, buff=0.05)
            wins.move_to([(base.get_right()[0] + mock.get_left()[0]) / 2, hi.get_center()[1] + 0.45, 0])
            warr = Arrow(hbox.get_left(), lbox.get_right(), buff=0.05, color=OK_C, stroke_width=3, tip_length=0.14)
            wins.add(warr)
            self.play(Create(s1), FadeIn(wins), run_time=0.5)
            vo.wait_until("Two more sheets exist")
            edges = VGroup()
            for txt in ("cloud sheet: deleted 11-26 · E8", "cross-encoder sheet: E7, E8"):
                t = serif(txt, 20, S.GREY)
                r = DashedVMobject(RoundedRectangle(width=t.width + 0.3, height=0.48, corner_radius=0.1,
                                                    stroke_color=S.GREY, stroke_width=2), num_dashes=36)
                r.move_to(t)
                edges.add(VGroup(r, t))
            edges.arrange(DOWN, buff=0.12, aligned_edge=RIGHT).to_corner(UR, buff=0.55)
            self.play(FadeOut(no), LaggedStart(*[FadeIn(e, shift=LEFT * 0.3) for e in edges], lag_ratio=0.3), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- the sheet's keys
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(lbox, hbox, s1, wins)), run_time=0.4)
            self.play(FadeOut(edges), run_time=0.3)
            reh2 = VGroup(serif("a dress rehearsal:", 22, QUESTION_C), serif("two stand-ins", 22, QUESTION_C)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(rec, RIGHT, buff=0.35)
            self.play(FadeIn(reh2), run_time=0.5)
            self.play(base.animate.set_opacity(0.3), bh.animate.set_opacity(0.3), run_time=0.4)
            for i in (4, 10):
                self.play(Indicate(mock.rows[i], color=S.GREY, scale_factor=1.02), run_time=0.35)
            vo.wait_until("The sheet does three things")
            born = born_on("11-23", "Conny", "cabdaab · eacd413 · e1c28af")
            born.move_to([-6.5 + born.width / 2, -3.25, 0])
            self.play(FadeIn(born), run_time=0.4)
            groups = [("It turns on mock mode", (3, 8), "1"), ("it picks the fake voice provider", (9,), "2"),
                      ("and it empties the list", (5, 11), "3")]
            for anchor, rows, num in groups:
                vo.wait_until(anchor)
                boxes = VGroup(*[SurroundingRectangle(mock.rows[i], buff=0.04, stroke_color=QUESTION_C,
                                                      stroke_width=2) for i in rows])
                nums = VGroup(*[sans(num, 24, QUESTION_C, weight="BOLD").next_to(mock.bg, LEFT, buff=0.2)
                                .match_y(mock.rows[i]) for i in rows])
                self.play(Create(boxes), FadeIn(nums), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 2 ---------------------------------------------------------------- split screen: two locks
        with self.voiceover(SAY[2]) as vo:
            L, R = half(-3.35), half(3.35)
            div = Line([0, 3.4, 0], [0, -3.0, 0], color=S.GREY_DARK, stroke_width=2)
            hl = mono("just up", 26, S.WHITE).move_to([-3.35, 3.2, 0])
            hr = mono("just demo", 26, QUESTION_C).move_to([3.35, 3.2, 0])
            self.play(FadeIn(L), FadeIn(R), Create(div), FadeIn(hl), FadeIn(hr), run_time=0.9)
            fkb = fake_card("FAKE KB", "mock_corpus.json", "14 passages").move_to(R.kb)
            fnova = fake_card("FAKE Nova", "fake provider", "a scripted caller").move_to(R.nova)
            self.play(FadeOut(R.kb), FadeOut(R.nova), FadeIn(fkb), FadeIn(fnova), run_time=0.8)
            vo.wait_until("Emptying that list is the first lock")
            br = bricks().move_to(R.tun.get_center())
            l1t = mono("volumes: !reset []", 20, ERR_C).next_to(R.fold, RIGHT, buff=0.2)
            l1 = chip("LOCK 1", ERR_C, size=20, mono_font=False).next_to(l1t, RIGHT, buff=0.2)
            self.play(FadeIn(br, scale=1.3), FadeIn(l1), FadeIn(l1t), run_time=0.6)
            vo.wait_until("your AWS sign-in never even enters")
            for side, blocked in ((L, False), (R, True)):
                t = Dot(radius=0.1, color=S.GREY).set_z_index(8).move_to(side.fold.get_top())
                self.add(t)
                if blocked:
                    self.play(t.animate.move_to(br.get_bottom()), run_time=0.5)
                    self.play(Flash(br, color=ERR_C), FadeOut(t), run_time=0.4)
                else:
                    self.play(t.animate.move_to(side.ret.frame.get_bottom()), run_time=0.6)
                    self.play(FadeOut(t), run_time=0.2)
            meas = evidence_tag("measured", "~/.aws mounts: 2 in the base, 0 in the mock").move_to([0, -3.35, 0])
            self.play(FadeIn(meas), run_time=0.4)
            vo.wait_until("The second lock is in retrieve's code")
            wire = Line(R.a2.get_start() + RIGHT * 0.25 + UP * 0.3, R.a2.get_start() + RIGHT * 0.25 + DOWN * 0.3,
                        color=ERR_C, stroke_width=5)
            l2 = chip("LOCK 2", ERR_C, size=20, mono_font=False)
            l2t = VGroup(mono("config.session()", 20, S.WHITE), mono("→ RuntimeError", 20, ERR_C)
                         ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            l2g = VGroup(l2, l2t).arrange(RIGHT, buff=0.2)
            l2g.move_to([2.35 + l2g.width / 2, -1.6, 0])
            self.play(Create(wire), FadeIn(l2g), run_time=0.6)
            vo.wait_until("any attempt to create an Amazon session")
            t = Dot(radius=0.1, color=AWS_C).set_z_index(8).move_to(R.ret.frame.get_right())
            self.add(t)
            self.play(t.animate.move_to(wire.get_center()), run_time=0.5)
            bang = mark_bad(0.3).move_to(wire.get_center() + UP * 0.45)
            self.play(Flash(wire, color=ERR_C), FadeOut(t), FadeIn(bang), run_time=0.5)
            # up side: the real call goes through and costs a coin
            t2 = Dot(radius=0.1, color=AWS_C).set_z_index(8).move_to(L.ret.frame.get_right())
            self.add(t2)
            self.play(t2.animate.move_to(L.kb.frame.get_left()), run_time=0.6)
            cc = Circle(radius=0.2, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.4)
            cn = VGroup(cc, sans("$", 20, S.BG).move_to(cc)).next_to(L.kb.frame, DOWN, buff=0.12)
            self.play(FadeOut(t2), FadeIn(cn, scale=0.5), run_time=0.4)
            vo.wait_until("Two locks on the same door")
            self.play(Indicate(VGroup(br, l1), color=ERR_C), Indicate(VGroup(wire, l2), color=ERR_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # PONDER P5 (8 s)
        card = pause_and_ponder(self, "Either lock alone keeps AWS out.\nWhy build two?", seconds=8)
        self.play(FadeOut(card), run_time=0.5)

        # 3 ---------------------------------------------------------------- the answer; the header comment
        with self.voiceover(SAY[3]) as vo:
            head = serif("Defence in depth", 36, OK_C).move_to([0, 3.0, 0])
            self.play(Write(head), run_time=0.7)
            vo.wait_until("The first lock keeps the credentials out")
            r1 = VGroup(chip("LOCK 1", ERR_C, size=20, mono_font=False),
                        serif("keeps the credentials out of the box", 26, S.WHITE)).arrange(RIGHT, buff=0.3)
            r1.move_to([0, 1.9, 0])
            self.play(FadeIn(r1, shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("The second catches code")
            r2 = VGroup(chip("LOCK 2", ERR_C, size=20, mono_font=False),
                        VGroup(serif("catches any other route: environment variables,", 26, S.WHITE),
                               serif("a future mount, a sheet someone edits later", 26, S.WHITE)
                               ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)).arrange(RIGHT, buff=0.3)
            r2.move_to([0, 0.8, 0])
            r1.align_to(r2, LEFT)
            trip = ipanel(['RuntimeError("CAREONEX_MOCK=1: mock mode',
                               '             must not create an AWS session")'], size=20, colors={0: ERR_C, 1: ERR_C})
            trip.move_to([0, -0.5, 0])
            self.play(FadeIn(r2, shift=RIGHT * 0.2), FadeIn(trip), run_time=0.6)
            vo.wait_until("And the switch itself")
            hdr = ipanel(MOCK_HEADER.split("\n"), size=20, colors={0: S.GREY, 1: S.GREY}).move_to([0, -1.95, 0])
            src = mono("docker-compose.mock.yml:7", 20, S.GREY).next_to(hdr, DOWN, buff=0.1).align_to(hdr, LEFT)
            meas = evidence_tag("measured", "grep: set only in the mock file").next_to(src, RIGHT, buff=0.4)
            self.play(FadeIn(hdr), FadeIn(src), FadeIn(meas), run_time=0.6)
            vo.wait_until("can never turn just up into a demo")
            self.play(Indicate(hdr.rows[1], color=QUESTION_C, scale_factor=1.03), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 4 ---------------------------------------------------------------- the rehearsal plays
        with self.voiceover(SAY[4]) as vo:
            page = RoundedRectangle(width=1.9, height=1.0, corner_radius=0.12, stroke_color=S.WHITE,
                                    stroke_width=2.5).set_fill(S.WHITE, 0.08).move_to([-5.45, 1.2, 0])
            pl = VGroup(sans("PAGE", 20, S.WHITE), serif("mic · call", 20, S.GREY)).arrange(DOWN, buff=0.06).move_to(page)
            web = svc("web", width=2.2, height=1.0).move_to([-2.1, 1.2, 0])
            ret = svc("retrieve", width=2.2, height=1.0).move_to([1.5, 1.2, 0])
            fnova = fake_card("FAKE Nova", "fake provider", "scripted caller", width=2.8).move_to([-2.1, 2.95, 0])
            corpus = VGroup(*[RoundedRectangle(width=1.5, height=0.15, corner_radius=0.03, stroke_color=LAYER_C,
                                               stroke_width=1.5).set_fill(LAYER_C, 0.25) for _ in range(14)])
            corpus.arrange(DOWN, buff=0.05).move_to([4.6, 1.05, 0])
            clab = mono("mock_corpus.json · 14", 20, LAYER_C).next_to(corpus, UP, buff=0.12)
            a_pw = Arrow(page.get_right(), web.frame.get_left(), buff=0.08, color=S.WHITE, stroke_width=3,
                         tip_length=0.15)
            a_wr = Arrow(web.frame.get_right(), ret.frame.get_left(), buff=0.08, color=PORT_C, stroke_width=3,
                         tip_length=0.15)
            self.play(FadeIn(page), FadeIn(pl), FadeIn(web), FadeIn(ret), FadeIn(fnova), FadeIn(corpus),
                      FadeIn(clab), GrowArrow(a_pw), GrowArrow(a_wr), run_time=0.9)
            self.play(Indicate(page, color=QUESTION_C), run_time=0.5)
            vo.wait_until("After half a second of any sound")
            vt = ValueTracker(0)
            ctr = always_redraw(lambda: mono(f"{int(vt.get_value()):,} bytes", 20, S.WHITE).next_to(
                page, DOWN, buff=0.15))
            self.add(ctr)
            dots = VGroup(*[Dot(radius=0.05, color=S.WHITE) for _ in range(5)])
            self.play(vt.animate.set_value(16000),
                      LaggedStart(*[MoveAlongPath(d, Line(a_pw.get_start(), a_pw.get_end())) for d in dots],
                                  lag_ratio=0.2), run_time=1.2, rate_func=linear)
            self.remove(dots)
            vo.wait_until("the fake caller asks our question")
            q = serif(QUESTION, 24, QUESTION_C).move_to([-2.6, -0.25, 0])
            qa = Arrow(fnova.get_bottom(), web.frame.get_top(), buff=0.06, color=QUESTION_C, stroke_width=3,
                       tip_length=0.15)
            self.play(GrowArrow(qa), FadeIn(q, shift=DOWN * 0.1), run_time=0.8)
            vo.wait_until("Then one real request travels")
            body = ipanel(["POST http://retrieve:8080/retrieve",
                               '{"query": "What is the income limit',
                               '   for MLTSS in New Jersey?",',
                               ' "top_k": 5, "search_mode": "baseline",',
                               ' "program": "MLTSS"}'], size=20, colors={0: PORT_C})
            body.move_to([-6.5 + body.width / 2, -2.2, 0])
            self.play(FadeIn(body), run_time=0.5)
            t = Dot(radius=0.1, color=PORT_C).set_z_index(8).move_to(a_wr.get_start())
            self.add(t)
            self.play(t.animate.move_to(a_wr.get_end()), run_time=0.8, rate_func=linear)
            self.play(FadeOut(t), Flash(ret.frame, color=PORT_C), run_time=0.4)
            vo.wait_until("Retrieve scores its fourteen bundled passages")
            self.play(LaggedStart(*[Indicate(c, color=LAYER_C, scale_factor=1.08) for c in corpus], lag_ratio=0.08),
                      run_time=1.4)
            vo.wait_until("and sends back the top five")
            top = [0, 2, 5, 6, 9]
            bars = VGroup()
            for k, (i, sc) in enumerate(zip(top, MOCK_SCORES)):
                b = Rectangle(width=2.6 * sc, height=0.3, stroke_width=0).set_fill(LAYER_C, 0.8)
                v = mono(f"{sc:g}", 20, S.WHITE)
                row = VGroup(mono(f"#{k + 1}", 20, S.GREY), b, v).arrange(RIGHT, buff=0.15)
                bars.add(row)
            bars.arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([3.7, -1.45, 0])
            self.play(*[ReplacementTransform(corpus[i].copy(), bars[k][1]) for k, i in enumerate(top)],
                      *[FadeIn(VGroup(r[0], r[2])) for r in bars], run_time=1.0)
            first = VGroup(serif("#1: NJ home-care program limits 2026", 20, S.WHITE),
                           serif("… $2,982 per month", 20, S.WHITE)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            first.next_to(bars, DOWN, buff=0.15).align_to(bars, LEFT)
            if first.get_right()[0] > 6.5:
                first.shift(LEFT * (first.get_right()[0] - 6.5))
            back = Dot(radius=0.1, color=LAYER_C).set_z_index(8).move_to(a_wr.get_end())
            self.add(back)
            self.play(back.animate.move_to(a_wr.get_start()), FadeIn(first), run_time=0.8, rate_func=linear)
            self.play(FadeOut(back), run_time=0.2)
            vo.wait_until("The fake answers with a short tone")
            wave = FunctionGraph(lambda x: 0.12 * np.sin(14 * x), x_range=[0, 1.2], color=QUESTION_C,
                                 stroke_width=3)
            say = VGroup(wave, serif("\"Mock mode: I found", 20, S.WHITE), serif("5 passages…\"", 20, S.WHITE),
                         serif("+ a 0.6 s tone", 20, QUESTION_C)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            say.move_to([-6.45 + say.width / 2, 2.85, 0])
            self.play(Create(wave), FadeIn(say[1:]), run_time=0.8)
            mt = evidence_tag("measured", "checks/mock_scores.py").to_corner(UR, buff=0.6)
            self.play(FadeIn(mt), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 5 ---------------------------------------------------------------- real | fake; CI; errata
        with self.voiceover(SAY[5]) as vo:
            real = VGroup(sans("REAL", 24, OK_C, weight="BOLD"),
                          *[serif(t, 22, S.WHITE) for t in ("browser, page, WebSocket, every message type",
                                                            "the bridge, the tool call record",
                                                            "the HTTP request to retrieve",
                                                            "retrieve's validation and response shape",
                                                            "both health checks, Docker")]
                          ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            fake = VGroup(sans("FAKE", 24, AWS_C, weight="BOLD"),
                          *[serif(t, 22, S.WHITE) for t in ("Nova: a scripted turn, a tone",
                                                            "Knowledge Base: 14 passages,",
                                                            "    word overlap",
                                                            "no ~/.aws mounted",
                                                            "no AWS anywhere")]
                          ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            cols = VGroup(real, fake).arrange(RIGHT, buff=1.0, aligned_edge=UP).move_to([0, 1.9, 0])
            sep = Line(cols.get_top() + UP * 0.1, cols.get_bottom() + DOWN * 0.1, color=S.GREY_DARK, stroke_width=2)
            sep.set_x((real.get_right()[0] + fake.get_left()[0]) / 2)
            self.play(FadeIn(real), FadeIn(fake), Create(sep), run_time=0.8)
            vo.wait_until("C I's system test")
            ci = ipanel(["# CI system job (ci.yml:199, 209-211)",
                             "COMPOSE_FILE: docker-compose.yml:docker-compose.mock.yml",
                             "refuses to test unless /api/status says mock: true"], size=20,
                            colors={0: S.GREY, 2: QUESTION_C}).move_to([0, -0.85, 0])
            self.play(FadeIn(ci), run_time=0.6)
            vo.wait_until("You checked it")
            tn = evidence_tag("notes", "e1c28af: no AWS profile, empty HOME: healthy in 15 s").move_to([0, -2.25, 0])
            self.play(FadeIn(tn), run_time=0.5)
            vo.wait_until("One small catch")
            err = VGroup(sans("ERRATA", 20, ERR_C), serif("mock intakes are not kept (no /data mount)", 22, S.WHITE),
                         inferred()).arrange(RIGHT, buff=0.2).move_to([0, -3.05, 0])
            self.play(FadeIn(err), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
