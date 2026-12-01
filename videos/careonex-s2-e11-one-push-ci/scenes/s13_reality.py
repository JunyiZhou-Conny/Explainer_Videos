"""S13 · Mock mode, the dress rehearsal again (V-M RealityBands). READ IN CODE docker-compose.mock.yml:7-21
(volumes: !reset [], CAREONEX_MOCK: "1", CAREONEX_VOICE_PROVIDER: fake); src/retrieve/careonex_retrieve/config.py:21-23;
src/web/server.py:210-211; test files per band (src/web/tests/test_mock_mode.py; tests/integration/
test_bridge_to_retrieve.py; tests/system/test_user_flows.py; src/retrieve/tests/api/test_live_api.py, 5 skipped
unless CAREONEX_API_URL is set). Course version: AC215 L21, 16:17.

1. Two meanings of "mock": a one-function swap vs a whole-app switch (the overlay sheet from E6), two stand-ins.
2. The journey tracker turns into the RealityBands axis (eleven stations, person -> Bedrock).
3. Bands unit and integration: real = solid, stand-in = dashed FAKE; two "reality ends" edges.
4. Band system (edges move apart) and the dotted live line straight to real Bedrock.
5. Two columns that stay outside every band, haloed: a person's words -> Nova, real Bedrock ranking.
6. Two tripwires (RED code chips), each refusing a token.
7. Quick check q6: the system band pulses.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, CODE_C, FAKE_C, LIB_C, NARRATION, NET_C, QUERY_C, course_tag, evidence_tag,
                    fake_box, journey, mono, quick_check, sans, serif, text_panel)

SAY = NARRATION["S13"]

# ------------------------------------------------------------------ the axis
STATIONS = [("person", S.WHITE), ("mic", S.GREY), ("page\nJS", CODE_C), ("Web-\nSocket", NET_C),
            ("bridge", CODE_C), ("Voice-\nSession", LIB_C), ("Nova", AWS_C), ("lookup", LIB_C),
            ("HTTP", NET_C), ("retrieve", CODE_C), ("Bedrock", AWS_C)]
PITCH = 1.19
X0 = -5.95
CELL_W = 1.1
AXIS_Y = 2.55
BAND_Y = [1.3, 0.35, -0.6, -1.55]      # block centres
BAND_H = 0.42


def cx(i: int) -> float:
    return X0 + PITCH * i


def axis_cell(label: str, color: str) -> VGroup:
    r = RoundedRectangle(width=CELL_W, height=0.82, corner_radius=0.1, stroke_color=color, stroke_width=2.2
                         ).set_fill(color, 0.08)
    t = VGroup(*[sans(s, 20, S.WHITE) for s in label.split("\n")]).arrange(DOWN, buff=0.04)
    if t.width > CELL_W - 0.03:
        t.scale_to_fit_width(CELL_W - 0.03)
    t.move_to(r)
    return VGroup(r, t)


def real_block(i: int, y: float) -> Rectangle:
    c = STATIONS[i][1]
    return RoundedRectangle(width=CELL_W, height=BAND_H, corner_radius=0.07, stroke_color=c, stroke_width=2
                            ).set_fill(c, 0.55).move_to([cx(i), y, 0])


def fake_block(i: int, y: float, label: str = "FAKE", color: str = FAKE_C) -> VGroup:
    r = RoundedRectangle(width=CELL_W, height=BAND_H, corner_radius=0.07, stroke_color=color, stroke_width=2
                         ).move_to([cx(i), y, 0])
    return VGroup(DashedVMobject(r, num_dashes=24), sans(label, 20, color).move_to(r))


def band(name: str, y: float, real: list[int], fakes: dict[int, tuple[str, str]], edges=None) -> VGroup:
    g = VGroup()
    lab = sans(name, 20, S.WHITE).move_to([-6.45, y + BAND_H / 2 + 0.17, 0], aligned_edge=LEFT)
    g.label = lab
    g.blocks = VGroup(*[real_block(i, y) for i in real],
                      *[fake_block(i, y, *fakes[i]) for i in fakes])
    g.add(lab, g.blocks)
    g.edges = VGroup()
    if edges:
        a, b = edges
        for x in (cx(a) - PITCH / 2, cx(b) + PITCH / 2):
            g.edges.add(DashedLine([x, y + 0.34, 0], [x, y - 0.34, 0], color=S.WHITE, stroke_width=3,
                                   dash_length=0.08))
    g.add(g.edges)
    return g


def code_box(lines: list[str], size: float = 20, **kw) -> VGroup:
    """text_panel that keeps indentation (Text drops leading spaces, so shift each row by its indent)."""
    pnl = text_panel([ln.lstrip(" ") for ln in lines], size=size, **kw)
    cw = mono("M" * 20, size).width / 20
    for row, ln in zip(pnl.rows, lines):
        row.shift(RIGHT * cw * (len(ln) - len(ln.lstrip(" "))))
    need = pnl.rows.get_right()[0] + 0.25 - pnl.bg.get_left()[0]
    if need > pnl.bg.width:
        left = pnl.bg.get_left()
        pnl.bg.stretch_to_fit_width(need).move_to(left, aligned_edge=LEFT)
    return pnl


def stand_in(name: str, sub: str) -> VGroup:
    """A dashed ORANGE stand-in box: FAKE tag, name, what plays it."""
    rows = VGroup(sans("FAKE", 20, FAKE_C), mono(name, 22, S.WHITE), serif(sub, 22, S.GREY)
                  ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    r = RoundedRectangle(width=2.6, height=rows.height + 0.35, corner_radius=0.14, stroke_color=FAKE_C,
                         stroke_width=2.5)
    rows.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.2)
    return VGroup(DashedVMobject(r, num_dashes=44), rows)


def file_chip(path: str, note: str | None = None) -> VGroup:
    rows = [mono(path, 20, S.WHITE)]
    if note:
        rows.append(serif(note, 22, S.GREY))
    inner = VGroup(*rows).arrange(DOWN, buff=0.08)
    bg = RoundedRectangle(width=inner.width + 0.35, height=inner.height + 0.24, corner_radius=0.1,
                          stroke_color=S.GREY, stroke_width=1.6).set_fill(S.GREY_DARKER, 1).move_to(inner)
    return VGroup(bg, inner).move_to([0, -2.55, 0])


class RealityBands(VoiceScene):
    def construct(self):
        jr = journey("system", y=3.3, size=20)

        # 1 ---------------------------------------------------------------- two meanings of "mock"
        with self.voiceover(SAY[0]) as vo:
            st = evidence_tag("stand-in").move_to([-5.6, 3.3, 0])
            ct = course_tag("L21", "16:17")
            ct.move_to([6.45 - ct.width / 2, 3.3, 0])
            self.play(FadeIn(st), FadeIn(ct), run_time=0.4)
            # left card: one function, one test
            lc = RoundedRectangle(width=5.9, height=2.5, corner_radius=0.16, stroke_color=S.GREY, stroke_width=2)
            lc.move_to([-3.25, 1.45, 0])
            lh = VGroup(serif("a stand-in in a test", 28, S.WHITE),
                        serif("one function, for one test", 22, S.GREY)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            lh.next_to(lc.get_corner(UL), DR, buff=0.18)
            fn = RoundedRectangle(width=1.9, height=0.75, corner_radius=0.1, stroke_color=LIB_C, stroke_width=2.2
                                  ).set_fill(LIB_C, 0.08).move_to([-4.85, 0.75, 0])
            fn_l = mono("lookup", 20, S.WHITE).move_to(fn)
            sock = Rectangle(width=0.35, height=0.4, stroke_color=LIB_C, stroke_width=2).next_to(fn, RIGHT, buff=0)
            real_plug = VGroup(Rectangle(width=1.6, height=0.4, stroke_color=NET_C, stroke_width=2
                                         ).set_fill(NET_C, 0.2), mono("_post_json", 20, S.WHITE))
            real_plug[1].move_to(real_plug[0])
            real_plug.next_to(sock, RIGHT, buff=0)
            self.play(Create(lc), FadeIn(lh), run_time=0.6)
            self.play(FadeIn(VGroup(fn, fn_l, sock, real_plug)), run_time=0.5)
            vo.wait_until("In a unit test")
            fake_plug = VGroup(DashedVMobject(Rectangle(width=1.6, height=0.4, stroke_color=FAKE_C, stroke_width=2),
                                              num_dashes=20), mono("fake_post", 20, FAKE_C))
            fake_plug[1].move_to(fake_plug[0])
            fake_plug.move_to(real_plug).shift(DOWN * 0.55)
            self.play(real_plug.animate.shift(UP * 0.0 + RIGHT * 0.5).set_opacity(0.25), FadeIn(fake_plug),
                      run_time=0.6)
            self.play(real_plug.animate.shift(DOWN * 0.55), fake_plug.animate.next_to(sock, RIGHT, buff=0),
                      run_time=0.7)
            self.remove(real_plug)
            # right card: mock mode, the whole app
            vo.wait_until("Mock mode is a switch")
            rc = RoundedRectangle(width=5.9, height=2.5, corner_radius=0.16, stroke_color=S.WHITE, stroke_width=2)
            rc.move_to([3.25, 1.45, 0])
            rh = VGroup(serif("mock mode", 28, S.WHITE),
                        serif("a switch for the whole app", 22, S.GREY)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            rh.next_to(rc.get_corner(UL), DR, buff=0.18)
            track = RoundedRectangle(width=1.0, height=0.46, corner_radius=0.23, stroke_color=S.GREY,
                                     stroke_width=2).move_to([1.4, 0.75, 0])
            knob = Circle(radius=0.17, stroke_width=0).set_fill(S.GREY, 1).move_to(track.get_left() + RIGHT * 0.24)
            sw_l = mono('CAREONEX_MOCK = "1"', 20, S.WHITE).next_to(track, RIGHT, buff=0.25)
            self.play(Create(rc), FadeIn(rh), FadeIn(VGroup(track, knob, sw_l)), run_time=0.6)
            self.play(knob.animate.move_to(track.get_right() + LEFT * 0.24).set_fill(QUERY_C, 1),
                      track.animate.set_stroke(QUERY_C), run_time=0.5)
            # the overlay sheets
            vo.wait_until("the dress rehearsal")
            base = code_box(["# docker-compose.yml", "retrieve:", "  volumes:", "    - ~/.aws:/root/.aws",
                               "web:", "  ports: [8765]"], size=20, colors={0: S.GREY})
            base.move_to([-6.45 + base.width / 2, -1.75, 0])
            mock = code_box(["# docker-compose.mock.yml", "retrieve:", "  volumes: !reset []",
                               '  environment: CAREONEX_MOCK: "1"', "web:", "  environment:",
                               "    CAREONEX_VOICE_PROVIDER: fake"], size=20,
                              colors={0: QUERY_C}, border=QUERY_C)
            if mock.width > 6.0:
                mock.scale_to_fit_width(6.0)
            mock.move_to([base.get_right()[0] + 0.15 + mock.width / 2, -1.75, 0]).shift(UP * 4.5)
            self.play(FadeIn(base, shift=UP * 0.2), run_time=0.5)
            self.play(mock.animate.shift(DOWN * 4.5), run_time=0.8)
            plus = sans("on top", 20, QUERY_C).next_to(mock, UP, buff=0.08).align_to(mock, LEFT)
            hl = SurroundingRectangle(mock.rows[2], color=BAD_C, buff=0.05, stroke_width=2)
            cross = Line(base.rows[3].get_left() + LEFT * 0.05, base.rows[3].get_right() + RIGHT * 0.05,
                         color=BAD_C, stroke_width=4)
            self.play(FadeIn(plus), Create(hl), run_time=0.4)
            self.play(Create(cross), base.rows[3].animate.set_opacity(0.4), run_time=0.5)
            vo.wait_until("and two stand-ins")
            f1 = stand_in("Nova", "fake provider").move_to([5.15, -1.1, 0])
            f2 = stand_in("Bedrock", "mock corpus").move_to([5.15, -2.5, 0])
            self.play(FadeIn(f1, shift=LEFT * 0.2), FadeIn(f2, shift=LEFT * 0.2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the axis
        with self.voiceover(SAY[1]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m not in (ct, st)], run_time=0.5)
            self.play(FadeIn(jr), FadeOut(st), FadeOut(ct), run_time=0.4)
            cells = VGroup(*[axis_cell(lab, c).move_to([cx(i), AXIS_Y, 0]) for i, (lab, c) in enumerate(STATIONS)])
            self.play(ReplacementTransform(jr, cells), run_time=1.0)
            q = Dot(radius=0.1, color=QUERY_C).move_to(cells[0].get_center() + UP * 0.6)
            self.play(FadeIn(q), run_time=0.2)
            self.play(q.animate.move_to(cells[-1].get_center() + UP * 0.6), run_time=2.4, rate_func=linear)
            self.play(FadeOut(q), run_time=0.2)
            vo.wait_until("It has two edges")
            e_sp = sans("speech side", 20, S.WHITE).move_to([cx(2), AXIS_Y + 0.68, 0])
            e_se = sans("search side", 20, S.WHITE).move_to([cx(9), AXIS_Y + 0.68, 0])
            el = DashedLine([cx(5) - 0.05, AXIS_Y + 0.5, 0], [cx(5) - 0.05, AXIS_Y - 0.5, 0], color=S.WHITE,
                            stroke_width=3, dash_length=0.08)
            er = el.copy().move_to([cx(7) + 0.05, AXIS_Y, 0])
            self.play(FadeIn(e_sp), FadeIn(e_se), Create(el), Create(er), run_time=0.6)
            vo.wait_until("and they move apart")
            self.play(el.animate.move_to([cx(2) - PITCH / 2, AXIS_Y, 0]),
                      er.animate.move_to([cx(9) + PITCH / 2, AXIS_Y, 0]), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- unit and integration bands
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(el, er, e_sp, e_se)), run_time=0.4)
            b_unit = band("unit", BAND_Y[0], [4, 5, 7], {6: ("FAKE", FAKE_C), 8: ("swap", FAKE_C)}, edges=(4, 7))
            chip_u = file_chip("src/web/tests/test_mock_mode.py")
            self.play(FadeIn(b_unit.label), LaggedStart(*[FadeIn(b, shift=DOWN * 0.15) for b in b_unit.blocks],
                                                        lag_ratio=0.15), FadeIn(chip_u), run_time=1.0)
            self.play(*[Create(e) for e in b_unit.edges], run_time=0.5)
            vo.wait_until("even the network")
            sw = b_unit.blocks[-1]
            self.play(Indicate(sw, color=FAKE_C, scale_factor=1.15), run_time=0.8)
            vo.wait_until("In an integration test")
            b_int = band("integration", BAND_Y[1], [4, 5, 7, 8, 9], {6: ("FAKE", FAKE_C), 10: ("FAKE", FAKE_C)},
                         edges=(4, 9))
            chip_i = file_chip("tests/integration/test_bridge_to_retrieve.py")
            # the edges slide down from the unit band and open up
            ghost = b_unit.edges.copy()
            self.play(FadeIn(b_int.label), LaggedStart(*[FadeIn(b, shift=DOWN * 0.15) for b in b_int.blocks],
                                                       lag_ratio=0.12), FadeOut(chip_u), FadeIn(chip_i),
                      run_time=1.0)
            self.play(ReplacementTransform(ghost, b_int.edges), run_time=0.8)
            vo.wait_until("over real HTTP")
            tok = Dot(radius=0.09, color=QUERY_C).move_to([cx(7), BAND_Y[1], 0]).set_z_index(5)
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to([cx(9), BAND_Y[1], 0]), run_time=1.0, rate_func=linear)
            self.play(FadeOut(tok), run_time=0.2)
            vo.wait_until("and both ends")
            self.play(Indicate(b_int.blocks[-2], color=FAKE_C, scale_factor=1.15),
                      Indicate(b_int.blocks[-1], color=FAKE_C, scale_factor=1.15), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- system band, the live line
        with self.voiceover(SAY[3]) as vo:
            b_sys = band("system", BAND_Y[2], [2, 3, 4, 5, 7, 8, 9],
                         {1: ("wav", S.GREY), 6: ("FAKE", FAKE_C), 10: ("FAKE", FAKE_C)}, edges=(2, 9))
            chip_s = file_chip("tests/system/test_user_flows.py")
            ghost = b_int.edges.copy()
            self.play(FadeIn(b_sys.label), LaggedStart(*[FadeIn(b, shift=DOWN * 0.15) for b in b_sys.blocks],
                                                       lag_ratio=0.1), FadeOut(chip_i), FadeIn(chip_s),
                      run_time=1.0)
            self.play(ReplacementTransform(ghost, b_sys.edges), run_time=0.8)
            vo.wait_until("and still stops")
            self.play(Indicate(b_sys.blocks[-2], color=FAKE_C, scale_factor=1.15),
                      Indicate(b_sys.blocks[-1], color=FAKE_C, scale_factor=1.15), run_time=0.9)
            vo.wait_until("The live test")
            y = BAND_Y[3]
            lab = sans("live (manual)", 20, S.WHITE).move_to([-6.45, y + BAND_H / 2 + 0.17, 0], aligned_edge=LEFT)
            term = VGroup(RoundedRectangle(width=1.0, height=BAND_H, corner_radius=0.06, stroke_color=S.GREY,
                                           stroke_width=2).set_fill(S.GREY_DARKER, 1),
                          mono("$ _", 20, S.WHITE)).move_to([cx(0), y, 0])
            term[1].move_to(term[0])
            rr = real_block(9, y)
            bed = real_block(10, y)
            dotted = DashedLine(term.get_right(), rr.get_left(), color=S.WHITE, stroke_width=2.5, dash_length=0.05,
                                dashed_ratio=0.35)
            chip_l = file_chip("src/retrieve/tests/api/test_live_api.py", "5, skipped unless CAREONEX_API_URL is set")
            self.play(FadeIn(lab), FadeIn(term), FadeOut(chip_s), FadeIn(chip_l), run_time=0.6)
            self.play(Create(dotted), run_time=1.0)
            self.play(FadeIn(rr), FadeIn(bed), run_time=0.5)
            vo.wait_until("and it skips")
            skip = sans("skips every voice box", 20, S.GREY).move_to([cx(5), y + 0.3, 0])
            self.play(FadeIn(skip), run_time=0.4)
            b_live = VGroup(lab, term, rr, bed, dotted, skip)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- outside every band
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(chip_l), run_time=0.3)
            top, bot = BAND_Y[0] + 0.36, BAND_Y[2] - 0.36
            col_n = RoundedRectangle(width=CELL_W + 0.16, height=top - bot, corner_radius=0.1, stroke_color=QUERY_C,
                                     stroke_width=3).move_to([cx(6), (top + bot) / 2, 0])
            col_b = col_n.copy().move_to([cx(10), (top + bot) / 2, 0])
            h1 = VGroup(serif("a person's words", 24, S.WHITE), mono("→ Nova", 22, AWS_C)).arrange(RIGHT, buff=0.15)
            h2 = serif("real Bedrock ranking", 24, S.WHITE)
            for h in (h1, h2):
                h.add_to_back(RoundedRectangle(width=h.width + 0.4, height=h.height + 0.3, corner_radius=0.12,
                                               stroke_color=QUERY_C, stroke_width=2.5).move_to(h))
            h1.move_to([cx(4), -2.75, 0])
            h2.move_to([4.55, -2.75, 0])
            a1 = Line(h1.get_top(), col_n.get_bottom(), color=QUERY_C, stroke_width=2)
            a2 = Line(h2.get_top() + RIGHT * 0.9, col_b.get_bottom(), color=QUERY_C, stroke_width=2)
            self.play(Create(col_n), FadeIn(h1), Create(a1), run_time=0.8)
            vo.wait_until("and Bedrock ranking")
            self.play(Create(col_b), FadeIn(h2), Create(a2), run_time=0.8)
            halo1 = h1[0].copy().set_stroke(QUERY_C, 10, opacity=0.25)
            halo2 = h2[0].copy().set_stroke(QUERY_C, 10, opacity=0.25)
            self.play(FadeIn(halo1), FadeIn(halo2), run_time=0.5)
            self.play(halo1.animate.scale(1.06).set_stroke(opacity=0.1),
                      halo2.animate.scale(1.06).set_stroke(opacity=0.1), run_time=0.8, rate_func=there_and_back)
            self.wait(max(0.1, vo.remaining() - 0.2))
        bands = VGroup(cells, b_unit, b_int, b_sys, b_live)

        # 6 ---------------------------------------------------------------- tripwires
        with self.voiceover(SAY[5]) as vo:
            keep = bands.copy()
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.6)
            head = serif("tripwires, not conventions", 32, S.WHITE).move_to([0, 2.9, 0])
            self.play(FadeIn(head), run_time=0.4)

            def wire(code_lines, where, y, label):
                pnl = text_panel(code_lines, size=20, border=BAD_C)
                pnl.bg.set_stroke(BAD_C, 2.5)
                pnl.move_to([1.6, y, 0])
                src = mono(where, 20, S.GREY).next_to(pnl, DOWN, buff=0.1).align_to(pnl, LEFT)
                who = VGroup(sans(label[0], 20, CODE_C), mono(label[1], 20, QUERY_C)).arrange(DOWN, buff=0.1,
                                                                                              aligned_edge=LEFT)
                who.move_to([-5.0, y, 0])
                return pnl, src, who

            p1, s1, w1 = wire(['raise RuntimeError(', '  "CAREONEX_MOCK=1: mock mode must',
                               '   not create an AWS session")'],
                              "src/retrieve/careonex_retrieve/config.py:21-23", 1.4, ("RETRIEVE", "AWS session?"))
            p2, s2, w2 = wire(['CAREONEX_MOCK=1 needs', 'CAREONEX_VOICE_PROVIDER=fake'],
                              "src/web/server.py:210-211", -1.4, ("BRIDGE", "provider = nova?"))
            for p, s_, w in ((p1, s1, w1), (p2, s2, w2)):
                if p.width > 7.6:
                    VGroup(p, s_).scale_to_fit_width(7.6).move_to([1.9, p.get_center()[1], 0])
            vo.wait_until("Retrieve refuses")
            self.play(FadeIn(p1), FadeIn(s1), FadeIn(w1), run_time=0.6)
            tok = Dot(radius=0.11, color=QUERY_C).move_to(w1.get_right() + RIGHT * 0.2)
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(p1.get_left() + LEFT * 0.15), run_time=0.7)
            self.play(Flash(tok, color=BAD_C, flash_radius=0.35), tok.animate.set_color(BAD_C).shift(LEFT * 0.6),
                      p1.bg.animate.set_fill(BAD_C, 0.15), run_time=0.6)
            self.play(FadeOut(tok), run_time=0.2)
            vo.wait_until("and the bridge refuses")
            self.play(FadeIn(p2), FadeIn(s2), FadeIn(w2), run_time=0.6)
            tok2 = Dot(radius=0.11, color=QUERY_C).move_to(w2.get_right() + RIGHT * 0.2)
            self.play(FadeIn(tok2), run_time=0.2)
            self.play(tok2.animate.move_to(p2.get_left() + LEFT * 0.15), run_time=0.7)
            self.play(Flash(tok2, color=BAD_C, flash_radius=0.35), tok2.animate.set_color(BAD_C).shift(LEFT * 0.6),
                      p2.bg.animate.set_fill(BAD_C, 0.15), run_time=0.6)
            self.play(FadeOut(tok2), run_time=0.2)
            tag = evidence_tag("code").move_to([5.4, -3.15, 0])
            self.play(FadeIn(tag), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- quick check q6
        with self.voiceover(SAY[6]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
            small = keep
            self.play(FadeIn(small), run_time=0.6)
            sysb = small[3]
            qc = quick_check("Which level is the only one where our real page JavaScript runs?", size=24)
            qc.move_to([0, -2.75, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.5)
            self.wait(2)
            vo.wait_until("The system tests")
            row = SurroundingRectangle(sysb[1], color=QUERY_C, buff=0.1, stroke_width=3)
            page_col = SurroundingRectangle(VGroup(small[0][2], sysb[1][0]), color=CODE_C, buff=0.06,
                                            stroke_width=2.5)
            self.play(Create(row), Create(page_col), run_time=0.6)
            self.play(Indicate(sysb[1], color=QUERY_C, scale_factor=1.06), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.wait(1.0)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
