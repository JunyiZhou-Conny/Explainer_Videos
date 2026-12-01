"""S01 · The graded first minutes (hook).

1. Pre-roll card: what a stranger needs installed (README.md:80-81, :96-100). Then a laptop terminal types the
   README's three lines (README.md:84-86).
2. Two stopwatches (cold: minutes, INFERRED; warm: ~15 s, TEAM NOTES) and three beats: build -> two boxes
   healthy -> page. The terminal prints the URL (justfile:25-28).
3. Schematic page (an illustration), microphone prompt allowed, badge "Mock mode · no AWS" (index.html:23),
   a sound meter fills to 0.5 s (fake.py:19).
4. RequestTrace, mock form: page -> WebSocket -> web (fake voice agent) -> POST /retrieve -> retrieve; AWS dashed,
   not called. Five source cards; real vs stand-ins.
5. Every minute is graded; Conny's thread (details in S05).
6. The dead link: README "Call the API", https://<SERVICE_URL>, could not connect; ECS deleted 11-26;
   README.md:351 still promises it (snapshot b75a300, 11-28).
7. The question: what else is no longer true? Four things this video answers.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, DEAD_URL, JUNYI_C, LAPTOP_URL, NARRATION, OK_C, QUESTION, ROUTE_C, STALE_C,
                    browser, chip, clear, container, faked, mono, sans, serif, source_tag, stamp, terminal,
                    text_panel)

SAY = NARRATION["S01"]


# ------------------------------------------------------------------ local helpers
def stopwatch(radius: float = 0.38, color: str = S.GREY) -> VGroup:
    face = Circle(radius=radius, stroke_color=color, stroke_width=3)
    knob = Rectangle(width=0.14, height=0.1, stroke_width=0).set_fill(color, 1).next_to(face, UP, buff=0.02)
    hand = Line(face.get_center(), face.get_center() + UP * (radius - 0.08), stroke_color=S.WHITE, stroke_width=3)
    g = VGroup(face, knob, hand)
    g.face, g.hand = face, hand
    return g


def spinner(radius: float = 0.22, color: str = S.YELLOW) -> Arc:
    return Arc(radius=radius, start_angle=0, angle=4.2, stroke_color=color, stroke_width=4)


def cursor_arrow(color: str = S.WHITE) -> Polygon:
    p = Polygon([0, 0, 0], [0, -0.42, 0], [0.11, -0.31, 0], [0.24, -0.5, 0], [0.31, -0.46, 0], [0.18, -0.27, 0],
                [0.32, -0.27, 0], stroke_color=S.BG, stroke_width=1.5).set_fill(color, 1)
    return p


def source_card(text: str | None, width: float, color: str = OK_C) -> VGroup:
    r = RoundedRectangle(width=width, height=0.36, corner_radius=0.06, stroke_color=color,
                         stroke_width=2).set_fill(S.GREY_DARKER, 1)
    g = VGroup(r)
    if text:
        t = serif(text, 20).move_to(r)
        if t.width > width - 0.2:
            t.scale_to_fit_width(width - 0.2)
        g.add(t)
    else:
        bars = Line(r.get_left() + RIGHT * 0.18, r.get_right() + LEFT * (0.18 + width * 0.3),
                    stroke_color=S.GREY, stroke_width=4)
        g.add(bars)
    return g


class FirstMinutes(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- what is installed, three lines
        with self.voiceover(SAY[0]) as vo:
            head = serif("What a stranger needs installed", 36).move_to(UP * 2.2)
            item1 = VGroup(mono("Docker Desktop", 28, CODE_C), serif("·  Compose ≥ 2.24.4", 28)).arrange(RIGHT, buff=0.2)
            item2 = VGroup(mono("just", 28, CODE_C), serif("·  a small command runner", 28, S.GREY)
                           ).arrange(RIGHT, buff=0.2)
            items = VGroup(item1, item2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).next_to(head, DOWN, buff=0.6)
            alt = VGroup(serif("or one raw line:", 22, S.GREY),
                         mono("docker compose -f … -f … up --build --wait", 22, S.GREY)
                         ).arrange(RIGHT, buff=0.2).next_to(items, DOWN, buff=0.5)
            tag = VGroup(source_tag("code"), mono("README.md:80-81", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            tag.next_to(alt, DOWN, buff=0.5)
            frame = SurroundingRectangle(VGroup(head, items, alt, tag), buff=0.4, corner_radius=0.16,
                                         stroke_color=S.GREY_DARK, stroke_width=2)
            self.play(FadeIn(frame), FadeIn(head, shift=DOWN * 0.15), run_time=0.8)
            vo.wait_until("All they have installed")
            self.play(LaggedStart(*[FadeIn(i, shift=RIGHT * 0.2) for i in items], lag_ratio=0.5), run_time=1.4)
            self.play(FadeIn(alt), FadeIn(tag), run_time=0.7)
            vo.wait_until("They type")
            self.play(FadeOut(VGroup(frame, head, items, alt, tag)), run_time=0.5)

            screen = RoundedRectangle(width=9.6, height=4.4, corner_radius=0.15, stroke_color=S.GREY, stroke_width=2.5)
            base = Polygon(screen.get_corner(DL) + DOWN * 0.08 + LEFT * 0.3, screen.get_corner(DR) + DOWN * 0.08 + RIGHT * 0.3,
                           screen.get_corner(DR) + DOWN * 0.35 + RIGHT * 0.6, screen.get_corner(DL) + DOWN * 0.35 + LEFT * 0.6,
                           stroke_color=S.GREY, stroke_width=2.5)
            lap = VGroup(screen, base).move_to(DOWN * 0.1)
            lap_lab = sans("A LAPTOP WITH NO AWS ACCOUNT", 20, S.GREY).next_to(base, DOWN, buff=0.15)
            term = terminal(["$ git clone https://github.com/<owner>/AC215_CareOneX.git",
                             "$ cd AC215_CareOneX",
                             "$ just demo"], size=22)
            term[2].become(sans("terminal", 20, S.GREY).move_to(term.bar))
            term.move_to(screen)
            self.play(FadeIn(lap), FadeIn(lap_lab), FadeIn(VGroup(term.bar, term[1], term[2], term.body.bg)),
                      run_time=0.6)
            t_each = max(0.5, (vo.remaining() - 0.4) / 3)
            for row in term.rows:
                self.play(AddTextLetterByLetter(row), run_time=min(1.6, t_each))
        self.play(FadeOut(VGroup(lap, lap_lab, term)), run_time=0.5)

        # 2 ---------------------------------------------------------------- stopwatches, three beats
        with self.voiceover(SAY[1]) as vo:
            sw_cold = stopwatch().move_to([-5.9, 2.95, 0])
            cold_t = VGroup(serif("cold, first run:", 24), serif("minutes", 24, S.WHITE)).arrange(RIGHT, buff=0.15)
            cold_t.next_to(sw_cold, RIGHT, buff=0.25).shift(UP * 0.22)
            cold_tag = source_tag("inferred", size=20).next_to(cold_t, DOWN, buff=0.12, aligned_edge=LEFT)
            sw_warm = stopwatch().move_to([1.0, 2.95, 0])
            warm_t = VGroup(serif("warm, every run after:", 24), serif("≈ 15 s", 24, S.GREEN)).arrange(RIGHT, buff=0.15)
            warm_t.next_to(sw_warm, RIGHT, buff=0.25).shift(UP * 0.22)
            warm_tag = source_tag("notes", size=20).next_to(warm_t, DOWN, buff=0.12, aligned_edge=LEFT)

            beats = VGroup(*[chip(t, color=S.GREY, size=22, mono_font=False)
                             for t in ("build", "two boxes healthy", "page")]).arrange(RIGHT, buff=1.1)
            beats.move_to(UP * 1.25)
            arrows = VGroup(*[Arrow(beats[i].get_right(), beats[i + 1].get_left(), buff=0.12, stroke_width=3,
                                    color=S.GREY, max_tip_length_to_length_ratio=0.25) for i in range(2)])

            term = terminal(["$ just demo", "docker compose … up --build --wait", ""], width=6.4, size=20)
            term[2].become(sans("terminal", 20, S.GREY).move_to(term.bar))
            term.move_to([-3.0, -1.2, 0])
            web = container("web", width=2.6).move_to([2.0, -1.2, 0])
            ret = container("retrieve", width=2.6).move_to([5.0, -1.2, 0])
            for b in (web, ret):
                b.frame.set_stroke(opacity=0.4)

            self.play(FadeIn(VGroup(sw_cold, cold_t, cold_tag)), FadeIn(VGroup(sw_warm, warm_t, warm_tag)),
                      FadeIn(term), FadeIn(beats), FadeIn(arrows), FadeIn(web), FadeIn(ret), run_time=1.0)
            # cold run: a long grey build bar under the beats
            bar_bg = Rectangle(width=11.0, height=0.2, stroke_color=S.GREY_DARK, stroke_width=1.5).move_to(UP * 0.35)
            bar = Rectangle(width=11.0, height=0.2, stroke_width=0).set_fill(S.GREY, 0.8).move_to(bar_bg)
            bar_lab = serif("building two images …", 22, S.GREY).next_to(bar_bg, DOWN, buff=0.12)
            self.play(beats[0].bg.animate.set_stroke(S.WHITE).set_fill(S.WHITE, 0.25), FadeIn(bar_bg), FadeIn(bar_lab),
                      run_time=0.5)
            self.play(GrowFromEdge(bar, LEFT),
                      Rotate(sw_cold.hand, angle=-4 * PI, about_point=sw_cold.face.get_center()),
                      run_time=max(1.0, vo.until("Every run after") - 0.1), rate_func=linear)
            vo.wait_until("Every run after")
            self.play(Rotate(sw_warm.hand, angle=-PI / 2, about_point=sw_warm.face.get_center()),
                      Indicate(warm_t[1], color=S.GREEN), run_time=1.2)
            vo.wait_until("Two boxes")
            self.play(beats[1].bg.animate.set_stroke(S.WHITE).set_fill(S.WHITE, 0.25),
                      web.frame.animate.set_stroke(OK_C, opacity=1), ret.frame.animate.set_stroke(OK_C, opacity=1),
                      run_time=0.9)
            healthy = VGroup(sans("HEALTHY", 20, OK_C).next_to(web, DOWN, buff=0.15),
                             sans("HEALTHY", 20, OK_C).next_to(ret, DOWN, buff=0.15))
            self.play(FadeIn(healthy), run_time=0.4)
            vo.wait_until("and the terminal")
            url_row = VGroup(mono("Mock mode. UI:", 20), mono(LAPTOP_URL, 20, ROUTE_C)).arrange(RIGHT, buff=0.15)
            url_row.move_to(term.rows[2]).align_to(term.rows[0], LEFT)
            self.play(beats[2].bg.animate.set_stroke(S.WHITE).set_fill(S.WHITE, 0.25),
                      AddTextLetterByLetter(url_row[0]), run_time=0.6)
            self.play(AddTextLetterByLetter(url_row[1]), run_time=0.9)
            self.play(Circumscribe(url_row[1], color=ROUTE_C), run_time=1.0)
        clear(self, 0.5)

        # 3 ---------------------------------------------------------------- the page, the microphone, the badge
        with self.voiceover(SAY[2]) as vo:
            page = browser(width=8.0, height=4.6).move_to(UP * 0.3)
            ill = sans("ILLUSTRATION · NOT A SCREENSHOT", 20, S.GREY).next_to(page, DOWN, buff=0.12).align_to(page, LEFT)
            ttl = serif("CareOneX", 28).move_to(page.body).align_to(page.body, LEFT + UP)
            ttl.shift(RIGHT * 0.3 + DOWN * 0.65)
            call_btn = chip("Start call", color=OK_C, size=22, mono_font=False).next_to(ttl, DOWN, buff=0.4, aligned_edge=LEFT)
            self.play(FadeIn(page), FadeIn(ill), FadeIn(ttl), FadeIn(call_btn), run_time=0.9)
            prompt_bg = RoundedRectangle(width=6.3, height=1.5, corner_radius=0.1, stroke_color=S.WHITE,
                                         stroke_width=1.5).set_fill(S.GREY_DARK, 1)
            prompt_bg.move_to(page.body).shift(DOWN * 0.5 + RIGHT * 0.5)
            ptxt = serif("localhost:8765 wants to use your microphone", 20).move_to(prompt_bg).shift(UP * 0.3)
            block = chip("Block", color=S.GREY, size=20, mono_font=False)
            allow = chip("Allow", color=S.BLUE, size=20, mono_font=False)
            btns = VGroup(block, allow).arrange(RIGHT, buff=0.3).next_to(ptxt, DOWN, buff=0.25)
            btns.align_to(prompt_bg, RIGHT).shift(LEFT * 0.25)
            prompt = VGroup(prompt_bg, ptxt, btns)
            vo.wait_until("The browser asks")
            self.play(FadeIn(prompt, shift=DOWN * 0.15), run_time=0.5)
            cur = cursor_arrow().move_to(page.body.get_center() + LEFT * 2.0 + DOWN * 1.6)
            self.play(FadeIn(cur), run_time=0.2)
            self.play(cur.animate.move_to(allow.get_center() + RIGHT * 0.15 + DOWN * 0.22), run_time=0.7)
            self.play(allow.bg.animate.set_fill(S.BLUE, 0.7), run_time=0.2)
            self.play(FadeOut(prompt), FadeOut(cur), run_time=0.4)
            vo.wait_until("and the corner")
            badge = chip("Mock mode · no AWS", color=ROUTE_C, size=22, mono_font=False)
            badge.move_to(page.body).align_to(page.body, UP + RIGHT).shift(LEFT * 0.25 + DOWN * 0.6)
            self.play(FadeIn(badge, scale=1.2), run_time=0.7)
            self.play(Indicate(badge, color=ROUTE_C), run_time=0.8)
            vo.wait_until("Even the fake")
            meter_bg = Rectangle(width=4.0, height=0.32, stroke_color=S.GREY, stroke_width=1.5)
            meter_bg.move_to(page.body).align_to(call_btn, LEFT).shift(DOWN * 0.95)
            meter = Rectangle(width=4.0, height=0.32, stroke_width=0).set_fill(S.YELLOW, 0.8).move_to(meter_bg)
            mic_lab = sans("SOUND", 20, S.GREY).next_to(meter_bg, UP, buff=0.1, aligned_edge=LEFT)
            m_end = mono("0.5 s", 22, S.YELLOW).next_to(meter_bg, RIGHT, buff=0.2)
            self.play(FadeIn(meter_bg), FadeIn(mic_lab), run_time=0.4)
            self.play(GrowFromEdge(meter, LEFT), run_time=1.3, rate_func=linear)
            self.play(FadeIn(m_end), run_time=0.3)
            vo.wait_until("It counts bytes")
            cap = VGroup(serif("the fake counts bytes — it never listens", 24, S.GREY),
                         mono("fake.py:19", 20, S.GREY)).arrange(RIGHT, buff=0.3)
            cap.next_to(meter_bg, DOWN, buff=0.35).align_to(meter_bg, LEFT)
            self.play(FadeIn(cap), run_time=0.6)
        clear(self, 0.5)

        # 4 ---------------------------------------------------------------- one request, real vs stand-ins
        with self.voiceover(SAY[3]) as vo:
            page = browser(width=3.85, height=3.6, url="localhost:8765").move_to([-4.65, 0.55, 0])
            web = container("web", width=2.7, height=2.5).move_to([-0.85, 0.55, 0])
            web.tag.align_to(web.frame, UP).shift(DOWN * 0.15)
            web.name.next_to(web.tag, DOWN, buff=0.08, aligned_edge=LEFT)
            agent = RoundedRectangle(width=2.35, height=1.05, corner_radius=0.1, stroke_color=S.GREY, stroke_width=2)
            agent = DashedVMobject(agent, num_dashes=40).move_to(web.frame).shift(DOWN * 0.5)
            agent_t = VGroup(serif("voice agent", 20, S.GREY), sans("FAKE", 20, S.GREY)).arrange(DOWN, buff=0.06)
            agent_t.move_to(agent)
            ret = container("retrieve:8080", width=2.8, name_size=22).move_to([2.6, 0.55, 0])
            aws_box = RoundedRectangle(width=1.9, height=2.5, corner_radius=0.14, stroke_color=AWS_C, stroke_width=2.5)
            aws_box = DashedVMobject(aws_box, num_dashes=40).move_to([5.5, 0.55, 0])
            aws_t = VGroup(sans("AWS", 22, AWS_C), serif("not called", 20, S.GREY)).arrange(DOWN, buff=0.12)
            aws_t.move_to(aws_box)
            # double PINK WebSocket line
            y0 = 0.55
            ws = VGroup(Line([page.get_right()[0], y0 + 0.07, 0], [web.get_left()[0], y0 + 0.07, 0], color=ROUTE_C,
                             stroke_width=3),
                        Line([page.get_right()[0], y0 - 0.07, 0], [web.get_left()[0], y0 - 0.07, 0], color=ROUTE_C,
                             stroke_width=3))
            ws_lab = VGroup(sans("WEBSOCKET", 20, ROUTE_C), mono("/ws/voice", 20, ROUTE_C)).arrange(DOWN, buff=0.06)
            ws_lab.move_to([ws.get_center()[0], 2.95, 0])
            ws_ptr = Line(ws_lab.get_bottom(), ws.get_top() + UP * 0.05, stroke_color=ROUTE_C, stroke_width=1.5)
            post = Arrow(web.get_right(), ret.get_left(), buff=0.05, color=ROUTE_C, stroke_width=3,
                         max_tip_length_to_length_ratio=0.3)
            post_lab = mono("POST /retrieve", 20, ROUTE_C).move_to([post.get_center()[0], 2.85, 0])
            post_ptr = Line(post_lab.get_bottom(), post.get_top() + UP * 0.05, stroke_color=ROUTE_C, stroke_width=1.5)
            self.play(FadeIn(page), FadeIn(web), Create(agent), FadeIn(agent_t), FadeIn(ret), Create(aws_box),
                      FadeIn(aws_t), run_time=1.0)
            self.play(Create(ws), FadeIn(ws_lab), Create(ws_ptr), GrowArrow(post), FadeIn(post_lab), Create(post_ptr),
                      run_time=0.8)
            vo.wait_until("What is the income")
            q = VGroup(sans("SCRIPTED CALLER", 20, S.YELLOW), serif(QUESTION, 26, S.YELLOW)).arrange(DOWN, buff=0.08)
            q.move_to([0, -2.3, 0])
            self.play(FadeIn(q, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("A lookup indicator")
            spin = spinner().move_to(page.body).shift(UP * 0.85)
            look = serif("looking it up…", 20, S.YELLOW).next_to(spin, RIGHT, buff=0.15)
            VGroup(spin, look).move_to(page.body).shift(UP * 0.85)
            tok = Dot(radius=0.12, color=S.YELLOW).move_to(page.body.get_center())
            self.play(FadeIn(spin), FadeIn(look), FadeIn(tok), run_time=0.3)
            self.play(Rotate(spin, angle=-2 * PI, about_point=spin.get_center()),
                      tok.animate.move_to(web.frame.get_center() + UP * 0.1), run_time=0.9)
            self.play(Rotate(spin, angle=-2 * PI, about_point=spin.get_center()),
                      tok.animate.move_to(ret.get_center()), run_time=0.9)
            self.play(Rotate(spin, angle=-2 * PI, about_point=spin.get_center()), Flash(ret, color=S.YELLOW),
                      run_time=0.6)
            back = Dot(radius=0.1, color=OK_C).move_to(ret.get_center())
            self.remove(tok)
            self.add(back)
            self.play(Rotate(spin, angle=-2 * PI, about_point=spin.get_center()),
                      back.animate.move_to(page.body.get_center()), run_time=1.0)
            cards = VGroup(source_card("$2,982 per month in 2026", 3.6),
                           *[source_card(None, 3.6) for _ in range(4)]).arrange(DOWN, buff=0.1)
            cards.move_to(page.body).shift(DOWN * 0.3)
            self.play(FadeOut(back), FadeOut(spin), FadeOut(look),
                      LaggedStart(*[FadeIn(c, shift=LEFT * 0.4) for c in cards], lag_ratio=0.2), run_time=1.2)
            vo.wait_until("The page and")
            real = serif("real: page · web · retrieve", 24, CODE_C)
            stand = serif("stand-ins: the voice · the library", 24, S.GREY)
            stand_fr = DashedVMobject(SurroundingRectangle(stand, buff=0.12, stroke_color=S.GREY, stroke_width=1.5),
                                      num_dashes=40)
            labs = VGroup(real, VGroup(stand, stand_fr)).arrange(RIGHT, buff=0.8).move_to([0, -3.1, 0])
            self.play(q.animate.shift(UP * 0.35), FadeIn(real), run_time=0.6)
            self.play(VGroup(page.body, web.frame, ret.frame).animate.set_stroke(width=4), run_time=0.4)
            vo.wait_until("The voice and")
            self.play(FadeIn(VGroup(stand, stand_fr)), Indicate(agent_t, color=S.WHITE),
                      Indicate(aws_t, color=AWS_C), run_time=1.0)

        # 5 ---------------------------------------------------------------- every minute is graded
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(q), FadeOut(labs), run_time=0.7)
            cap = serif("every one of these minutes is graded", 32).move_to(DOWN * 2.0)
            self.play(Write(cap), run_time=1.0)
            vo.wait_until("and much")
            thread = Line([-4.5, -2.85, 0], [0.6, -2.85, 0], stroke_color=JUNYI_C, stroke_width=2)
            jchip = chip("Conny · workstream 3 (see S05)", color=JUNYI_C, size=22, mono_font=False)
            jchip.next_to(thread, RIGHT, buff=0.15)
            self.play(Create(thread), FadeIn(jchip, shift=LEFT * 0.2), run_time=vo.remaining(0.8))
        clear(self, 0.5)

        # 6 ---------------------------------------------------------------- the dead link
        with self.voiceover(SAY[5]) as vo:
            readme = text_panel(["# CareOneX", "## Run it on a laptop", "just demo", "…", "## Call the API",
                                 "Base address:", "https://<SERVICE_URL>"], size=22, width=5.2,
                                colors={4: S.YELLOW, 6: ROUTE_C})
            readme.move_to([-3.55, 1.6, 0])
            rlab = mono("README.md", 20, S.GREY).next_to(readme, UP, buff=0.1, aligned_edge=LEFT)
            hl = SurroundingRectangle(readme.rows[1], buff=0.06, stroke_color=S.YELLOW, stroke_width=2)
            self.play(FadeIn(readme), FadeIn(rlab), Create(hl), run_time=0.8)
            self.play(Transform(hl, SurroundingRectangle(readme.rows[4], buff=0.06, stroke_color=S.YELLOW,
                                                         stroke_width=2)), run_time=0.9)
            vo.wait_until("and pastes")
            br = browser(width=5.6, height=2.6, url="x").move_to([3.3, 1.65, 0])
            br.remove(br.url)
            self.play(FadeIn(br), run_time=0.4)
            pasted = readme.rows[6].copy()
            target = mono(DEAD_URL, 20, ROUTE_C).move_to(br.bar).align_to(br.bar, LEFT).shift(RIGHT * 0.15)
            self.play(Transform(pasted, target), run_time=0.9)
            spin = spinner().move_to(br.body).shift(DOWN * 0.2)
            self.play(FadeIn(spin), run_time=0.2)
            self.play(Rotate(spin, angle=-4 * PI, about_point=spin.get_center()), run_time=min(1.6, vo.until("Nothing answers") + 0.6))
            vo.wait_until("Nothing answers")
            err = serif("could not connect", 28, STALE_C).move_to(br.body).shift(DOWN * 0.2)
            st = Line(target.get_left(), target.get_right(), color=STALE_C, stroke_width=4)
            self.play(FadeOut(spin), Create(st), FadeIn(err), run_time=0.6)
            vo.wait_until("That service")
            ecs = faked(tag_box_ecs()).move_to([1.4, -0.85, 0])
            self.play(FadeIn(ecs), run_time=0.5)
            stp = stamp("deleted 11-26", size=22).next_to(ecs, RIGHT, buff=0.3)
            self.play(FadeIn(stp, scale=1.6), run_time=0.4)
            vo.wait_until("Yet in")
            quote = serif("“The service stays up until Milestone 3 is graded.”", 28).move_to([-0.4, -2.35, 0])
            ul = Line(quote.get_corner(DL), quote.get_corner(DR), color=STALE_C, stroke_width=3).shift(DOWN * 0.08)
            qtag = mono("README.md:351 · at b75a300 (11-28)", 20, S.GREY).next_to(quote, DOWN, buff=0.25)
            self.play(FadeIn(quote), run_time=0.7)
            vo.wait_until("The service stays")
            self.play(Create(ul), FadeIn(qtag), run_time=vo.remaining(0.8))
        clear(self, 0.5)

        # 7 ---------------------------------------------------------------- the question
        with self.voiceover(SAY[6]) as vo:
            q = serif("What else here is no longer true?", 44, S.YELLOW).move_to(UP * 1.0)
            self.play(Write(q), run_time=1.5)
            words = VGroup(*[serif(w, 26, S.GREY) for w in ("what we hand in", "what was missing",
                                                            "where the proof lives", "how to read any file")])
            dots = [serif("·", 26, S.GREY) for _ in range(3)]
            r1 = VGroup(words[0], dots[0], words[1]).arrange(RIGHT, buff=0.25)
            r2 = VGroup(words[2], dots[2], words[3]).arrange(RIGHT, buff=0.25)
            row = VGroup(r1, r2).arrange(DOWN, buff=0.35).next_to(q, DOWN, buff=0.9)
            dots[1].set_opacity(0)
            vo.wait_until("By the end")
            anchors = ["every piece", "what was missing", "where its proof", "how to read"]
            for i, a in enumerate(anchors):
                vo.wait_until(a)
                anims = [FadeIn(words[i], shift=UP * 0.15)]
                if i:
                    anims.append(FadeIn(dots[i - 1]))
                self.play(*anims, run_time=0.5)
        self.wait(0.6)
        clear(self, 0.8)


def tag_box_ecs():
    from common import aws
    return aws("ECS", "retrieve (M3)", width=3.0)
