"""S01 · Sources before speech.

1. Cold open: a schematic browser; the question, the spinner, five source cards, then the voice.
2. A RED "?" over the gap: is the page reading the future?
3. Timeline with three lanes: record first, then send; the bridge's 0.12 s ticks; Nova's long read.
4. "Written down first, said out loud second" + E3's mock inset (beep ~65 ms first) + calendar.
5. V-A, the E4 layout: the token goes web -> retrieve -> two searches -> back; a ghost 19-cell strip.
6. The tracker slides in; the episode's rule about numbers.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CARD_C, ERR_C, LIB_C, LINE_C, MOCK, NARRATION, NOTE_C, NOVA_C, QUESTION, QUESTION_C, TRAY_C,
                    WEB_C, aws_boundary, chip, code_lines, coin_slot, double_line, inferred, measured, mono,
                    pushpin, retrieve_box, sans, serif, source_tag, stamp, tag_box, tracker, web_box)

SAY = NARRATION["S01"]


# ------------------------------------------------------------------ local helpers
def crate(side: float = 0.28, color: str = CARD_C) -> Square:
    return Square(side_length=side, stroke_color=color, stroke_width=2).set_fill(color, 0.55)


def source_card(title: str, line: str | None = None, curated: bool = False, width: float = 5.0,
                size: float = 20) -> VGroup:
    """A compact GREEN source card for the page's 'Helpful resources' column."""
    t = serif(title, size)
    rows = [t]
    if line:
        rows.append(serif(line, size, S.GREY))
    inner = VGroup(*rows).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
    if inner.width > width - 0.7:
        inner.scale_to_fit_width(width - 0.7)
    h = inner.height + 0.22
    f = 0.14
    w = width
    page = Polygon([-w / 2, h / 2, 0], [w / 2 - f, h / 2, 0], [w / 2, h / 2 - f, 0], [w / 2, -h / 2, 0],
                   [-w / 2, -h / 2, 0], stroke_color=CARD_C, stroke_width=2).set_fill(CARD_C, 0.15)
    inner.move_to(page).align_to(page, LEFT).shift(RIGHT * 0.45)
    g = VGroup(page, inner)
    g.page = page
    if curated:
        p = pushpin().move_to(page.get_left() + RIGHT * 0.22 + UP * 0.05)
        g.add(p)
    return g


def fix_web(web: VGroup) -> VGroup:
    """common.web_box centres the outer label over the inner boxes; lift the label to the top edge and
    sit the bridge / library boxes along the bottom so nothing overlaps."""
    f = web.outer.frame
    label = VGroup(*web.outer[1:])
    label.align_to(f, UP).shift(DOWN * 0.1)
    web[1].align_to(f, DOWN).shift(UP * 0.12)
    return web


def spinner(radius: float = 0.16, color: str = S.GREY) -> VGroup:
    ring = Circle(radius=radius, stroke_color=S.GREY_DARK, stroke_width=3)
    arc = Arc(radius=radius, start_angle=0, angle=PI * 0.6, stroke_color=color, stroke_width=3.5)
    return VGroup(ring, arc)


def bubble(text_lines: list[str], color: str, size: float = 22, who: str | None = None) -> VGroup:
    t = VGroup(*[serif(s, size, color) for s in text_lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    bg = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.16,
                          stroke_color=color, stroke_width=2).set_fill(color, 0.08)
    bg.move_to(t)
    g = VGroup(bg, t)
    if who:
        g.add(sans(who, 20, S.GREY).next_to(bg, UP, buff=0.06).align_to(bg, LEFT))
    g.bg = bg
    return g


class SourcesFirst(VoiceScene):
    def clear(self, keep=(), run_time: float = 0.6):
        old = [m for m in self.mobjects if m not in keep]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=run_time)

    def construct(self):
        # 1 ---------------------------------------------------------------- the slow-motion call
        with self.voiceover(SAY[0]) as vo:
            win = RoundedRectangle(width=12.8, height=6.6, corner_radius=0.15, stroke_color=S.GREY,
                                   stroke_width=2).move_to(DOWN * 0.15)
            bar = Rectangle(width=12.8, height=0.42, stroke_width=0).set_fill(S.GREY_DARK, 1)
            bar.align_to(win, UP).set_x(0)
            dots = VGroup(*[Dot(radius=0.05, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.09)
            dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
            url = sans("CareOneX · voice", 20, S.GREY).next_to(dots, RIGHT, buff=0.3)
            ill = VGroup(chip("illustration", S.GREY, size=20, mono_font=False, fill=0.05),
                         inferred("timing: capture A9 settles it", size=20)).arrange(RIGHT, buff=0.15)
            ill.move_to(bar).align_to(bar, RIGHT).shift(LEFT * 0.15)
            browser = VGroup(win, bar, dots, url, ill)
            self.play(FadeIn(browser), run_time=0.8)

            divider = Line(UP * 2.75 + RIGHT * 0.95, DOWN * 3.3 + RIGHT * 0.95, color=S.GREY_DARK, stroke_width=2)
            res_head = sans("Helpful resources", 20, S.GREY).move_to([3.75, 2.55, 0])
            self.play(Create(divider), FadeIn(res_head), run_time=0.5)

            q = bubble(["What is the income limit", "for MLTSS in New Jersey?"], QUESTION_C, size=24, who="you")
            q.move_to([-1.6, 2.0, 0])
            self.play(FadeIn(q, shift=UP * 0.2), run_time=0.8)

            vo.wait_until("A small spinner")
            sp = spinner().move_to([-5.6, 0.75, 0])
            sp_lab = serif("Checking program information…", 22, S.GREY).next_to(sp, RIGHT, buff=0.2)
            self.play(FadeIn(sp), FadeIn(sp_lab), run_time=0.4)
            self.play(Rotate(sp[1], -2 * PI, about_point=sp.get_center()), run_time=1.2, rate_func=linear)

            vo.wait_until("Then five source cards")
            cards = VGroup(
                source_card("curated · MLTSS", "Income limit 2026: $2,982 per month",
                            curated=True),
                source_card("curated · JACC", "a different program", curated=True),
                source_card("County Offices on Aging", "2026-08-11"),
                source_card("MLTSS Application Guidance", "2026-04-10"),
                source_card("JACC brochure", "2026-03-12"),
            ).arrange(DOWN, buff=0.14).move_to([3.75, -0.45, 0])
            self.play(Rotate(sp[1], -2 * PI, about_point=sp.get_center()),
                      LaggedStart(*[FadeIn(c, shift=LEFT * 1.2) for c in cards], lag_ratio=0.25),
                      run_time=2.0)
            self.play(FadeOut(sp), FadeOut(sp_lab), run_time=0.3)

            vo.wait_until("The first one reads")
            hl = SurroundingRectangle(cards[0], color=QUESTION_C, buff=0.06, corner_radius=0.08)
            self.play(Create(hl), run_time=0.6)
            vo.wait_until("The second one")
            qm2 = serif("?", 34, ERR_C).next_to(cards[1].page, RIGHT, buff=-0.45)
            self.play(FadeOut(hl), FadeIn(qm2, scale=1.6), run_time=0.6)
            self.small_q = qm2

            vo.wait_until("Only after the cards")
            a = bubble(["MLTSS's income limit in 2026 is…"], WEB_C, size=24, who="CareOneX")
            a.move_to([-2.6, -0.65, 0])
            spk = VGroup(Polygon([0, 0.1, 0], [0.12, 0.1, 0], [0.26, 0.24, 0], [0.26, -0.24, 0], [0.12, -0.1, 0],
                                 [0, -0.1, 0], stroke_color=S.GREY, stroke_width=2))
            spk.move_to([-5.5, -1.9, 0])
            self.play(FadeIn(a, shift=UP * 0.2), FadeIn(spk), run_time=0.7)
            crates = VGroup(*[crate() for _ in range(6)]).arrange(RIGHT, buff=0.12).next_to(spk, RIGHT, buff=0.25)
            self.play(LaggedStart(*[FadeIn(c, shift=RIGHT * 0.3) for c in crates], lag_ratio=0.3),
                      run_time=max(0.8, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the puzzle
        with self.voiceover(SAY[1]) as vo:
            brace_l = cards.get_left()
            big = serif("?", 110, ERR_C).move_to([-0.2, -2.35, 0])
            t1 = serif("on the page", 20, CARD_C).next_to(cards, DOWN, buff=0.08)
            self.play(FadeIn(big, scale=1.8), run_time=0.9)
            vo.wait_until("Is the page")
            self.play(Indicate(cards, color=QUESTION_C, scale_factor=1.03), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 3 ---------------------------------------------------------------- the timeline
        with self.voiceover(SAY[2]) as vo:
            self.clear(run_time=0.6)
            x0, x1 = -3.0, 6.3
            lanes_y = [0.55, -0.85, -2.25]
            names = [("voice_session.py", WEB_C), ("bridge · server.py", WEB_C), ("Nova", NOVA_C)]
            lanes = VGroup()
            for (nm, c), y in zip(names, lanes_y):
                lab = mono(nm, 20, c).move_to([-4.75, y, 0])
                ln = Line([x0, y, 0], [x1, y, 0], color=S.GREY_DARK, stroke_width=2)
                lanes.add(VGroup(lab, ln))
            axis = Arrow([x0, -3.05, 0], [x1, -3.05, 0], color=S.GREY, stroke_width=2, buff=0, tip_length=0.15)
            ax_lab = sans("time", 20, S.GREY).next_to(axis, UP, buff=0.06).align_to(axis, RIGHT)
            self.play(FadeIn(lanes), GrowArrow(axis), FadeIn(ax_lab), run_time=0.8)

            code = code_lines(['record["output"] = result_json',
                               "try:",
                               "    delivered = await self._send_tool_result(tool_use_id, result_json)"],
                              header="voice/voice_session.py:277-279", size=20)
            code.move_to([0, 2.45, 0])
            tag_c = source_tag("code", size=20).next_to(code, RIGHT, buff=0.15).align_to(code, UP)
            if tag_c.get_right()[0] > 6.5:
                tag_c.next_to(code, DOWN, buff=0.08).align_to(code, RIGHT)
            self.play(FadeIn(code, shift=DOWN * 0.15), run_time=0.7)

            vo.wait_until("our code first writes")
            done = Dot([x0 + 0.2, lanes_y[0], 0], radius=0.07, color=CARD_C)
            self.play(FadeIn(done), run_time=0.3)
            st = chip('record["output"] = …', CARD_C, size=20, fill=0.25).move_to([x0 + 2.0, lanes_y[0], 0])
            hl1 = SurroundingRectangle(code.body[0], color=CARD_C, buff=0.04)
            self.play(FadeIn(st, scale=1.5), Create(hl1), run_time=0.6)

            vo.wait_until("Only then")
            envs = VGroup()
            for i in range(3):
                e = Rectangle(width=0.36, height=0.24, stroke_color=NOTE_C, stroke_width=2).set_fill(S.BG, 1)
                flap = VGroup(Line(e.get_corner(UL), e.get_center() + DOWN * 0.02, color=NOTE_C, stroke_width=1.5),
                              Line(e.get_corner(UR), e.get_center() + DOWN * 0.02, color=NOTE_C, stroke_width=1.5))
                envs.add(VGroup(e, flap).move_to([x0 + 3.4 + i * 0.45, lanes_y[0], 0]))
            send_lab = serif("send to Nova", 20, NOTE_C).next_to(envs, UP, buff=0.1)
            hl2 = SurroundingRectangle(code.body[2], color=NOTE_C, buff=0.04)
            self.play(FadeOut(hl1), Create(hl2), FadeIn(envs), FadeIn(send_lab), run_time=0.5)
            self.play(*[e.animate.move_to([x0 + 3.4 + i * 0.45, lanes_y[2], 0]) for i, e in enumerate(envs)],
                      run_time=1.0)

            vo.wait_until("The bridge glances")
            code2 = code_lines(['state = "finished" if "output" in call else "running"',
                                "await asyncio.sleep(0.12)"],
                               header="src/web/server.py:270-272, 293", size=20).move_to(code)
            ticks = VGroup()
            tx = x0 + 0.3
            while tx < x1 - 0.1:
                ticks.add(Line([tx, lanes_y[1] - 0.12, 0], [tx, lanes_y[1] + 0.12, 0], color=S.GREY, stroke_width=2))
                tx += 0.62
            tick_lab = mono("every 0.12 s", 20, S.GREY).next_to(ticks[-1], UP, buff=0.12).align_to(ticks[-1], RIGHT)
            self.play(FadeOut(code), FadeOut(hl2), FadeIn(code2), Create(ticks), FadeIn(tick_lab), run_time=0.8)
            # the glance that picks the record up: first tick after the stamp
            pick = min((t for t in ticks if t.get_x() > st.get_x() + 0.1), key=lambda t: t.get_x())
            eye = Dot(ticks[0].get_center(), radius=0.09, color=WEB_C)
            self.add(eye)
            self.play(eye.animate.move_to(pick.get_center()), run_time=1.0, rate_func=linear)
            up_arrow = Arrow(st.get_bottom(), pick.get_top(), color=CARD_C, buff=0.05, stroke_width=3,
                             tip_length=0.14)
            cards_out = chip("cards → page", CARD_C, size=20, mono_font=False, fill=0.2)
            cards_out.next_to(pick, DOWN, buff=0.15).shift(RIGHT * 0.6)
            self.play(GrowArrow(up_arrow), FadeIn(cards_out, shift=DOWN * 0.15), Flash(pick, color=CARD_C),
                      run_time=0.8)

            vo.wait_until("Nova, meanwhile")
            bar_start = envs[-1].get_right()[0] + 0.15
            nbar = Rectangle(width=0.05, height=0.32, stroke_width=0).set_fill(NOVA_C, 0.55)
            nbar.move_to([bar_start, lanes_y[2], 0], aligned_edge=LEFT)
            nbar_full = Rectangle(width=3.9, height=0.32, stroke_width=0).set_fill(NOVA_C, 0.55)
            nbar_full.move_to([bar_start, lanes_y[2], 0], aligned_edge=LEFT)
            nlab = serif("reading ≈ 8 KB · generating", 20, S.WHITE).move_to(nbar_full)
            self.add(nbar)
            self.play(Transform(nbar, nbar_full), FadeIn(nlab), run_time=2.0, rate_func=linear)
            first = crate(side=0.3).next_to(nbar_full, RIGHT, buff=0.12)
            first_lab = mono("audioOutput", 20, CARD_C).next_to(first, UP, buff=0.08)
            first_lab.align_to(first, RIGHT)
            self.play(FadeIn(first, scale=1.5), FadeIn(first_lab), run_time=0.5)

            vo.wait_until("The page isn't early")
            gapb = serif("The page isn't early. Nova is busy.", 24, QUESTION_C).move_to([3.4, -3.05, 0])
            tags = VGroup(source_tag("code", size=20),
                          inferred("“cards usually first”", size=20)).arrange(RIGHT, buff=0.2)
            tags.to_edge(LEFT, buff=0.6).set_y(-3.05)
            self.play(FadeIn(gapb), FadeOut(ax_lab), FadeOut(axis), FadeIn(tags), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 4 ---------------------------------------------------------------- written first, a race not a promise
        with self.voiceover(SAY[3]) as vo:
            self.clear(run_time=0.6)
            head = serif("Written down first, said out loud second.", 40, S.WHITE).to_edge(UP, buff=0.5)
            self.play(Write(head), run_time=1.2)
            quote = VGroup(mono("docs/milestone4/design.md:491-492", 20, S.GREY),
                           serif("“the sources often appear on the page", 24, S.WHITE),
                           serif("before the caller hears anything”", 24, S.WHITE),
                           source_tag("notes", size=20)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            quote.next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.7)
            self.play(FadeIn(quote, shift=UP * 0.15), run_time=0.7)

            vo.wait_until("And here is the proof")
            # mock inset: E3's measured timeline
            inset = RoundedRectangle(width=5.4, height=3.0, corner_radius=0.12, stroke_color=NOTE_C, stroke_width=2)
            inset.move_to([3.6, -1.0, 0])
            ilab = VGroup(chip(MOCK, S.GREY, size=20, mono_font=False, fill=0.05),
                          measured("E3", size=20)).arrange(RIGHT, buff=0.15)
            ilab.next_to(inset.get_corner(UL), DR, buff=0.12)
            line = Line(inset.get_left() + RIGHT * 0.4 + DOWN * 0.35, inset.get_right() + LEFT * 0.4 + DOWN * 0.35,
                        color=S.GREY, stroke_width=2)
            self.play(Create(inset), FadeIn(ilab), Create(line), run_time=0.7)

            vo.wait_until("In mock mode")
            beep = crate(side=0.3).move_to(line.point_from_proportion(0.22) + UP * 0.32)
            beep_lab = serif("beep", 22, CARD_C).next_to(beep, UP, buff=0.08)
            cardm = source_card("cards", width=1.6, size=22).move_to(line.point_from_proportion(0.78) + UP * 0.38)
            card_lab = mono("tool finished", 20, S.WHITE).next_to(cardm, UP, buff=0.08)
            self.play(FadeIn(beep, shift=DOWN * 0.2), FadeIn(beep_lab), run_time=0.5)
            self.play(FadeIn(cardm, shift=DOWN * 0.2), FadeIn(card_lab), run_time=0.5)
            ms = BraceBetweenPoints(beep.get_bottom() + DOWN * 0.1, [cardm.get_x(), beep.get_bottom()[1] - 0.1, 0],
                                    direction=DOWN, color=QUESTION_C)
            ms_lab = mono("≈ 65 ms", 20, QUESTION_C).next_to(ms, DOWN, buff=0.06)
            nomodel = serif("no model to wait for", 20, S.GREY).next_to(ms_lab, DOWN, buff=0.05)
            self.play(FadeIn(ms), FadeIn(ms_lab), FadeIn(nomodel), run_time=0.6)

            vo.wait_until("Same code")
            ribbon = VGroup(stamp("10-04", "Nadir", "lookup tool, record first · c7aa75f"),
                            stamp("10-08", "Caroline", "record found by toolUseId · fbdeb53")
                            ).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            if ribbon.width > inset.get_left()[0] - 0.25 + 6.4:
                ribbon.scale_to_fit_width(inset.get_left()[0] - 0.25 + 6.4)
            ribbon.move_to([0, -1.6, 0]).to_edge(LEFT, buff=0.7)
            race = serif("a race, not a promise", 26, QUESTION_C).next_to(inset, DOWN, buff=0.15)
            self.play(FadeIn(ribbon, shift=RIGHT * 0.2), FadeIn(race), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 5 ---------------------------------------------------------------- V-A, the E4 layout
        with self.voiceover(SAY[4]) as vo:
            self.clear(run_time=0.6)
            lap = RoundedRectangle(width=8.4, height=6.0, corner_radius=0.18, stroke_color=S.GREY, stroke_width=2)
            lap.move_to([-2.35, 0.0, 0])
            lap_lab = sans("LAPTOP · just up", 20, S.GREY).next_to(lap.get_corner(UL), DR, buff=0.12)
            brow = tag_box("browser", "page", None, S.GREY, width=1.9, name_size=22, fill=0.05)
            brow.move_to([-5.35, 1.8, 0])
            web = fix_web(web_box().move_to([-0.95, 1.45, 0]))
            ret = retrieve_box(width=5.0, height=1.3, sub="FastAPI").move_to([-0.95, -1.75, 0])
            ret.outer.frame.set_fill(WEB_C, 0.14)
            bnd = aws_boundary(width=3.9, height=6.0).move_to([4.5, 0.0, 0])
            ax = 4.5
            nova = tag_box("aws", "Nova 2.5 Sonic", None, NOVA_C, width=3.3, name_size=22).move_to([ax, 2.05, 0])
            kb = tag_box("aws", "Bedrock KB", None, NOVA_C, width=3.3, name_size=22).move_to([ax, 0.85, 0])
            titan = tag_box("aws", "Titan", "embeds the question", NOVA_C, width=3.3, name_size=22).move_to([ax, -0.25, 0])
            s3v = tag_box("s3 vectors", "program-kb", None, NOVA_C, width=3.3, name_size=22).move_to([ax, -1.35, 0])
            s3 = tag_box("s3", "knowledge-base.json", None, NOVA_C, width=3.3, name_size=20).move_to([ax, -2.3, 0])
            stream = double_line(web.outer.frame.get_right() + UP * 0.45, nova.frame.get_left(), width=4)
            k1 = Arrow(kb.frame.get_bottom(), titan.frame.get_top(), buff=0.03, color=NOVA_C, stroke_width=2,
                       tip_length=0.12)
            k2 = Arrow(titan.frame.get_bottom(), s3v.frame.get_top(), buff=0.03, color=NOVA_C, stroke_width=2,
                       tip_length=0.12)
            br_link = Line(brow.frame.get_right(), web.door.get_left(), color=LINE_C, stroke_width=3)
            self.play(FadeIn(lap), FadeIn(lap_lab), FadeIn(brow), FadeIn(web), FadeIn(ret), Create(br_link),
                      run_time=1.0)
            self.play(FadeIn(bnd), FadeIn(nova), FadeIn(kb), FadeIn(titan), FadeIn(s3v), FadeIn(s3),
                      Create(stream), GrowArrow(k1), GrowArrow(k2), run_time=1.0)

            vo.wait_until("let me check")
            tok = Dot(radius=0.11, color=QUESTION_C).set_z_index(5)
            tok.move_to(nova.frame.get_left() + LEFT * 0.1)
            self.play(FadeIn(tok, scale=0.4), run_time=0.4)
            self.play(tok.animate.move_to(web.lib.frame.get_center()), run_time=0.9)

            vo.wait_until("across one HTTP")
            lib_bottom = web.lib.frame.get_bottom()
            p1a = [lib_bottom[0], lib_bottom[1] - 0.05, 0]
            p1b = [lib_bottom[0], ret.outer.frame.get_top()[1] + 0.05, 0]
            a1 = Arrow(p1a, p1b, buff=0.05, color=LINE_C, stroke_width=4, tip_length=0.16)
            a1_lab = VGroup(mono("① http://retrieve:8080/retrieve", 20, LINE_C)).next_to(a1, LEFT, buff=0.1)
            self.play(GrowArrow(a1), FadeIn(a1_lab), tok.animate.move_to(p1b + DOWN * 0.2), run_time=1.0)

            vo.wait_until("through nine stops")
            f = ret.outer.frame
            stops = VGroup(*[Circle(radius=0.08, stroke_color=WEB_C, stroke_width=2).set_fill(S.BG, 1)
                             for _ in range(9)]).arrange(RIGHT, buff=0.1)
            stops.move_to(f.get_center() + DOWN * 0.3).align_to(f, RIGHT).shift(LEFT * 0.2)
            self.play(FadeIn(stops), run_time=0.3)
            self.play(LaggedStart(*[s.animate.set_fill(QUESTION_C, 0.8) for s in stops], lag_ratio=0.3),
                      tok.animate.move_to(stops[2].get_center() + UP * 0.25), run_time=1.4)

            vo.wait_until("two searches in AWS")
            ra = ret.outer.frame.get_right()
            a2a = Arrow(ra + UP * 0.25, kb.frame.get_left() + DOWN * 0.1, buff=0.08, color=LINE_C, stroke_width=3,
                        tip_length=0.14)
            a2b = Arrow(ra + DOWN * 0.05, kb.frame.get_left() + DOWN * 0.35, buff=0.08, color=LINE_C,
                        stroke_width=3, tip_length=0.14)
            c1 = coin_slot().move_to(a2a.point_from_proportion(0.45) + UP * 0.25)
            c2 = coin_slot().move_to(a2b.point_from_proportion(0.6) + DOWN * 0.25)
            l2 = VGroup(mono("②a", 20, LINE_C).next_to(c1, LEFT, buff=0.08),
                        mono("②b", 20, LINE_C).next_to(c2, LEFT, buff=0.08))
            t2 = tok.copy()
            self.play(GrowArrow(a2a), GrowArrow(a2b), FadeIn(c1), FadeIn(c2), FadeIn(l2), run_time=0.7)
            self.play(tok.animate.move_to(kb.frame.get_left() + RIGHT * 0.25),
                      t2.animate.move_to(kb.frame.get_left() + RIGHT * 0.25 + DOWN * 0.3), run_time=0.9)
            self.play(tok.animate.move_to(s3v.frame.get_center()), t2.animate.move_to(s3v.frame.get_center()),
                      run_time=0.7)

            vo.wait_until("and back")
            self.remove(t2)
            self.play(tok.animate.move_to(ret.outer.frame.get_center()), run_time=0.6)
            self.play(tok.animate.move_to(web.lib.frame.get_center()), run_time=0.6)
            self.play(tok.animate.move_to(nova.frame.get_left() + LEFT * 0.15), run_time=0.6)

            vo.wait_until("Along the way")
            rules = chip("our code's rules", WEB_C, size=20, mono_font=False, fill=0.15)
            rules.next_to(ret.outer.frame, DOWN, buff=0.12)
            self.play(FadeIn(rules, shift=UP * 0.15), Indicate(ret.outer.frame, color=WEB_C), run_time=0.8)

            vo.wait_until("At the end")
            cells = VGroup(*[Square(side_length=0.45, stroke_color=S.GREY, stroke_width=1.5) for _ in range(19)])
            cells.arrange(RIGHT, buff=0.06).move_to([0, -3.38, 0])
            nums = VGroup(*[mono(str(i + 1), 20, S.GREY).move_to(c) for i, c in enumerate(cells)])
            for i in (12,):
                cells[i].set_stroke(S.GOLD, 2.5)
            strip = VGroup(cells, nums)
            self.play(FadeOut(rules), FadeOut(lap_lab), lap.animate.set_stroke(opacity=0.3), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(c) for c in strip[0]], lag_ratio=0.05), FadeIn(nums), run_time=1.0)
            vo.wait_until("only a few")
            coin = coin_slot(size=0.26).next_to(cells[12], UP, buff=0.05)
            self.play(FadeIn(coin, scale=1.5), Indicate(cells[12], color=S.GOLD), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 6 ---------------------------------------------------------------- the tracker and the rule
        with self.voiceover(SAY[5]) as vo:
            self.clear(run_time=0.6)
            tr = tracker()
            tr.shift(DOWN * (tr.get_top()[1] - 3.55))
            self.play(FadeIn(tr, shift=DOWN * 0.3), run_time=0.8)
            vo.wait_until("Exact numbers")
            r1 = chip("exact numbers: scratch runs · fake Bedrock · free", S.GREY, size=26, mono_font=False,
                      fill=0.06)
            r1t = measured(size=20).next_to(r1, RIGHT, buff=0.2)
            row1 = VGroup(r1, r1t).move_to(UP * 0.5)
            self.play(FadeIn(row1, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("Where we haven't")
            r2 = chip("not watched live = tagged", S.GREY, size=26, mono_font=False, fill=0.06)
            r2t = inferred(None, size=20).next_to(r2, RIGHT, buff=0.2)
            row2 = VGroup(r2, r2t).move_to(DOWN * 0.8)
            self.play(FadeIn(row2, shift=UP * 0.2), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.8))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
