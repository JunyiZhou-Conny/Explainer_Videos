"""S03 · The page loads.

1. The whole frontend: index.html 87 · app.js 317 · mic-worklet.js 37 · style.css 51 (MEASURED wc -l);
   no React / build step / package.json; CI still lints them (npx eslint@10.15.0, E11).
2. "backend" has three meanings (web dev · team docs: a voice provider = "phone line" · your question: retrieve, E4).
3. app.js runs top to bottom, then GET /api/status; the mock reply unfolds; fields -> badge, provider line,
   "Knowledge search connected".
4. retrieval_running = a TCP knock on retrieve:8080 within 0.35 s; the server.py:53 comment; real just up:
   Amazon Nova 2.5 Sonic, mock false, no badge. Conny's M4 badge.
5. The same letter is web's health check (every 5 s); no AWS call; the microphone is not touched yet.
6. Quick check q3.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (COST_C, ERR_C, LIB_C, LINE_C, NARRATION, NOTE_C, NOVA_C, QUESTION_C, WEB_C,
                    answer_card, chip, container, inferred, mono, quick_check, sans, serif, source_tag,
                    stamp, strike, tag_box, text_panel, tracker)

SAY = NARRATION["S03"]


def browser_window(width: float, height: float, url: str = "localhost:8765") -> VGroup:
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=S.GREY,
                             stroke_width=2.5).set_fill(S.GREY_DARKER, 0.9)
    bar = RoundedRectangle(width=width, height=0.46, corner_radius=0.12, stroke_width=0).set_fill(S.GREY_DARK, 1)
    bar.align_to(frame, UP)
    dots = VGroup(*[Dot(radius=0.055, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.1)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.22)
    addr = RoundedRectangle(width=width * 0.6, height=0.32, corner_radius=0.1, stroke_width=0).set_fill(S.BG, 1)
    addr.move_to(bar).shift(RIGHT * 0.2)
    addr_t = mono(url, 20).move_to(addr).align_to(addr, LEFT).shift(RIGHT * 0.12)
    g = VGroup(frame, bar, dots, addr, addr_t)
    g.frame, g.bar = frame, bar
    return g


def sheet(label: str | None = None, color: str = S.WHITE) -> VGroup:
    r = Rectangle(width=0.42, height=0.56, stroke_color=color, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    g = VGroup(r, *[Line(LEFT * 0.13, RIGHT * 0.13, stroke_width=1.5, color=S.GREY).move_to(r).shift(UP * (0.14 - 0.1 * k))
                    for k in range(3)])
    if label:
        g.add(mono(label, 20).next_to(r, RIGHT, buff=0.12))
    return g


def envelope(color: str = NOTE_C, w: float = 0.55, h: float = 0.36) -> VGroup:
    r = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2).set_fill(S.BG, 1)
    v = VMobject(stroke_color=color, stroke_width=2).set_points_as_corners(
        [r.get_corner(UL), r.get_center() + DOWN * h * 0.1, r.get_corner(UR)])
    return VGroup(r, v)


def microphone(color: str = S.GREY, h: float = 0.9) -> VGroup:
    cap = RoundedRectangle(width=h * 0.38, height=h * 0.6, corner_radius=h * 0.19, stroke_color=color,
                           stroke_width=3).set_fill(color, 0.2)
    cup = Arc(radius=h * 0.3, start_angle=PI, angle=PI, stroke_color=color, stroke_width=3)
    cup.move_to(cap.get_bottom() + UP * h * 0.12, aligned_edge=UP).shift(DOWN * h * 0.0)
    cup.next_to(cap, DOWN, buff=-h * 0.22)
    stem = Line(cup.get_bottom(), cup.get_bottom() + DOWN * h * 0.15, stroke_color=color, stroke_width=3)
    base = Line(stem.get_end() + LEFT * h * 0.15, stem.get_end() + RIGHT * h * 0.15, stroke_color=color, stroke_width=3)
    return VGroup(cap, cup, stem, base)


class PageLoads(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the whole frontend
        with self.voiceover(SAY[0]) as vo:
            tr = tracker("app.js").shift(DOWN * 0.3)
            win = browser_window(5.6, 4.4).move_to([-3.5, -0.35, 0])
            self.play(FadeIn(tr), FadeIn(win), run_time=0.7)
            # the page arrives through door 8765 and asks for the rest
            door_pt = np.array([0.4, -0.35, 0])
            idx = sheet("index.html").move_to(door_pt)
            self.add(idx)
            spot_y = [1.05, 0.35, -0.35, -1.05, -1.75]
            self.play(idx.animate.move_to([-4.6, spot_y[0], 0]), run_time=0.8)
            asks = [("style.css", S.WHITE), ("images", S.GREY), ("app.js  (defer)", QUESTION_C)]
            got = VGroup()
            for k, (name, c) in enumerate(asks):
                req = Arrow(idx.get_right() + DOWN * 0.1, door_pt + UP * 0.2, buff=0.1, color=S.GREY, stroke_width=2,
                            max_tip_length_to_length_ratio=0.08)
                s = sheet(name, c).move_to(door_pt)
                self.play(GrowArrow(req), run_time=0.25)
                self.add(s)
                self.play(FadeOut(req), s.animate.move_to([-4.6 + 0.25 * (k == 2) * 0, spot_y[k + 1], 0])
                          .align_to(idx, LEFT), run_time=0.45)
                got.add(s)
            vo.wait_until("An 87-line")
            head = VGroup(sans("THE WHOLE FRONTEND", 22, WEB_C), source_tag("measured", "wc -l")).arrange(RIGHT, buff=0.3)
            rows = VGroup()
            for name, n in (("index.html", 87), ("app.js", 317), ("mic-worklet.js", 37), ("style.css", 51)):
                lab = mono(name, 22).set_width(mono(name, 22).width)
                bar = Rectangle(width=max(0.08, n / 317 * 2.6), height=0.26, stroke_width=0).set_fill(WEB_C, 0.8)
                num = mono(str(n), 22, WEB_C)
                rows.add(VGroup(lab, bar, num))
            for r in rows:
                r[0].move_to([1.0, 0, 0], aligned_edge=LEFT)
                r[1].move_to([3.2, 0, 0], aligned_edge=LEFT)
                r[2].next_to(r[1], RIGHT, buff=0.15)
            rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            name_w = max(r[0].width for r in rows)
            for r in rows:
                r[1].align_to(rows[0][0], LEFT).shift(RIGHT * (name_w + 0.3))
                r[2].next_to(r[1], RIGHT, buff=0.15)
            col = VGroup(head, rows).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([3.4, 1.4, 0])
            if col.get_right()[0] > 6.4:
                col.shift(LEFT * (col.get_right()[0] - 6.4))
            self.play(FadeIn(head), run_time=0.4)
            anchors = ["An 87-line", "a 317-line", "a 37-line", "and 51 lines"]
            for r, a in zip(rows, anchors):
                vo.wait_until(a)
                self.play(FadeIn(r[0]), GrowFromEdge(r[1], LEFT), FadeIn(r[2]), run_time=0.5)
            vo.wait_until("Plain HTML")
            nos = VGroup(*[chip(t, S.GREY, size=22, mono_font=False, fill=0.05) for t in ("React", "build step", "package.json")]
                         ).arrange(RIGHT, buff=0.25).next_to(rows, DOWN, buff=0.45).align_to(rows, LEFT)
            vo.wait_until("with no React")
            self.play(FadeIn(nos), run_time=0.5)
            strikes = VGroup(*[strike(c) for c in nos])
            self.play(LaggedStart(*[Create(k) for k in strikes], lag_ratio=0.3), run_time=0.9)
            nos.add(*strikes)
            vo.wait_until("A framework is a road")
            l18 = chip("L18 · 17:46 Why a framework", S.GREY, size=20, mono_font=False, fill=0.05)
            l18.next_to(nos, DOWN, buff=0.25).align_to(nos, LEFT)
            self.play(FadeIn(l18), run_time=0.5)
            vo.wait_until("Still, CI lints")
            ci = VGroup(sans("CI STILL LINTS THEM (E11)", 20, S.WHITE),
                        mono("npx eslint@10.15.0 src/web/static", 22)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            ci_bg = SurroundingRectangle(ci, color=S.WHITE, buff=0.15, corner_radius=0.1, stroke_width=1.5)
            ci_g = VGroup(ci_bg, ci).next_to(l18, DOWN, buff=0.3).align_to(nos, LEFT)
            self.play(FadeIn(ci_g, shift=UP * 0.1), Indicate(VGroup(idx, got), color=S.WHITE, scale_factor=1.03),
                      run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- "backend": three meanings
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(win, idx, got, col, nos, l18, ci_g)), run_time=0.6)
            title = VGroup(mono("backend", 40, QUESTION_C), serif("= ?", 40)).arrange(RIGHT, buff=0.25)
            title.move_to([0, 2.4, 0])
            self.play(FadeIn(title, shift=DOWN * 0.1), run_time=0.6)
            specs = [("1", "web development", "everything behind the browser:", "bridge · voice library · retrieve", WEB_C),
                     ("2", "the team's docs", "a voice provider (Nova, OpenAI Realtime)", 'here: a "phone line" (S07)', NOVA_C),
                     ("3", "your question", "the retrieve service", "episode 4", S.GREEN)]
            rows = VGroup()
            for n, who, what, note, c in specs:
                num = mono(n, 36, c)
                who_t = sans(who.upper(), 22, c)
                what_t = serif(what, 28)
                note_t = serif(note, 24, S.GREY)
                txt = VGroup(who_t, what_t, note_t).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
                row = VGroup(num, txt).arrange(RIGHT, buff=0.4)
                rows.add(row)
            rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, -0.35, 0])
            bgs = VGroup(*[RoundedRectangle(width=10.5, height=r.height + 0.22, corner_radius=0.12,
                                            stroke_color=specs[i][4], stroke_width=2).set_fill(specs[i][4], 0.06)
                           .move_to(r).align_to(rows, LEFT).shift(LEFT * 0.25) for i, r in enumerate(rows)])
            VGroup(bgs, rows).move_to([0, -0.45, 0])
            tag = source_tag("notes", "README.md:7 · three speech-to-speech backends").next_to(bgs, DOWN, buff=0.2)
            for a, bg, r in zip(["In web development", "In the team's docs", "And in your question"], bgs, rows):
                vo.wait_until(a)
                self.play(Create(bg), FadeIn(r, shift=RIGHT * 0.15), run_time=0.7)
                if a == "In the team's docs":
                    self.play(FadeIn(tag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- app.js runs; the status letter
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(title, rows, bgs, tag)), run_time=0.5)
            win = browser_window(5.0, 5.6).move_to([-4.0, -0.55, 0])
            steps = VGroup(mono("app.js", 22, QUESTION_C),
                           mono("1  wire up the buttons", 20),
                           mono("2  draw the empty states", 20),
                           mono("3  fetch('/api/status')", 20, LINE_C)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            steps.next_to(win.bar, DOWN, buff=0.25).align_to(win.frame, LEFT).shift(RIGHT * 0.3)
            self.play(FadeIn(win), FadeIn(steps[0]), run_time=0.6)
            cur = Triangle(color=QUESTION_C, fill_opacity=1).scale(0.09).rotate(-PI / 2)
            cur.next_to(steps[1], LEFT, buff=0.12)
            vo.wait_until("It wires up")
            self.play(FadeIn(cur), FadeIn(steps[1]), run_time=0.4)
            self.play(cur.animate.next_to(steps[2], LEFT, buff=0.12), FadeIn(steps[2]), run_time=0.5)
            vo.wait_until("then sends one letter")
            self.play(cur.animate.next_to(steps[3], LEFT, buff=0.12), FadeIn(steps[3]), run_time=0.5)
            c2 = tag_box("counter 2", "GET /api/status", "letters", WEB_C, width=3.6).move_to([3.0, 2.15, 0])
            self.play(FadeIn(c2), run_time=0.4)
            env = envelope(QUESTION_C).move_to(steps[3].get_right() + RIGHT * 0.3)
            self.add(env)
            self.play(env.animate.move_to(c2.frame.get_left() + LEFT * 0.1), run_time=0.8)
            self.play(FadeOut(env), run_time=0.2)
            vo.wait_until("In mock mode")
            js = ["{",
                  '  "server_ready": true,',
                  '  "provider": "Scripted fake (mock mode)",',
                  '  "mock": true,',
                  '  "knowledge_mode": "rag",',
                  '  "retrieval_running": true,',
                  '  ...',
                  "}"]
            jp = text_panel(js, size=20)
            jp.next_to(c2, DOWN, buff=0.2)
            jp.set_x(max(-1.25 + jp.width / 2, min(jp.get_x(), 6.5 - jp.width / 2)))
            mtag = source_tag("measured", "mock run, 2026-11-30").next_to(jp, DOWN, buff=0.12).align_to(jp, LEFT)
            for r in jp.rows:
                r.set_opacity(0)
            self.play(FadeIn(jp.bg), FadeIn(mtag), run_time=0.4)
            self.play(LaggedStart(*[r.animate.set_opacity(1) for r in jp.rows], lag_ratio=0.25), run_time=1.6)
            for key, idx in (("provider is the scripted", 2), ("mock is true", 3), ("knowledge mode is rag", 4)):
                vo.wait_until(key)
                self.play(Indicate(jp.rows[idx], color=QUESTION_C, scale_factor=1.04), run_time=0.5)
            vo.wait_until("The page turns")
            # the page's widgets, inside the browser window
            badge = chip("Mock mode · no AWS", S.GOLD, size=22, mono_font=False, fill=0.25)
            prov = VGroup(serif("Scripted fake (mock mode)", 22), serif("rag mode · no AWS", 22, S.GREY)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            know = VGroup(Dot(radius=0.08, color=S.GREEN), serif("Knowledge search connected", 22)).arrange(RIGHT, buff=0.15)
            VGroup(prov, badge, know).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
            widgets = VGroup(badge, prov, know)
            widgets.next_to(steps, DOWN, buff=0.55).align_to(steps, LEFT)
            arrs = VGroup()
            for row_i, w in ((3, badge), (2, prov), (5, know)):
                arrs.add(Arrow(jp.rows[row_i].get_left() + LEFT * 0.05, w.get_right() + RIGHT * 0.05, buff=0.1,
                               color=QUESTION_C, stroke_width=2.5, max_tip_length_to_length_ratio=0.06))
            for k, a in enumerate(["the mock badge", "the provider line", "and Knowledge search"]):
                vo.wait_until(a)
                self.play(GrowArrow(arrs[k]), FadeIn(widgets[k], scale=1.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the knock, and mock vs real
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(win, steps, cur, c2, jp, mtag, arrs, widgets)), run_time=0.6)
            br = tag_box("process", "server.py", "the bridge", WEB_C, width=3.0).move_to([-4.3, 1.9, 0])
            rt = container("retrieve", "port 8080", width=2.8).move_to([1.6, 1.9, 0])
            self.play(FadeIn(br), FadeIn(rt), run_time=0.6)
            vo.wait_until("It knocks")
            knock = Dot(radius=0.1, color=QUESTION_C).move_to(br.frame.get_right())
            clock = ValueTracker(0)
            sw = always_redraw(lambda: mono(f"{clock.get_value():.2f} s", 24, NOTE_C).move_to([-1.05, 2.55, 0]))
            limit = mono("limit 0.35 s", 22, S.GREY).move_to([-1.05, 1.3, 0])
            self.add(knock, sw)
            self.play(FadeIn(limit), run_time=0.3)
            self.play(knock.animate.move_to(rt.frame.get_left()), clock.animate.set_value(0.02), run_time=0.8,
                      rate_func=linear)
            self.play(Indicate(rt.frame, color=S.GREEN, scale_factor=1.05), run_time=0.4)
            self.play(knock.animate.move_to(br.frame.get_right()).set_color(S.GREEN), clock.animate.set_value(0.03),
                      run_time=0.6, rate_func=linear)
            ok = mono("retrieval_running: true", 20, S.GREEN).next_to(rt, RIGHT, buff=0.2)
            if ok.get_right()[0] > 6.5:
                ok.next_to(rt, UP, buff=0.12).align_to(rt, LEFT)
            self.play(FadeOut(knock), FadeIn(ok), run_time=0.4)
            tcp = serif("a raw TCP knock, nothing more", 22, S.GREY).next_to(limit, DOWN, buff=0.18)
            self.play(FadeIn(tcp), run_time=0.3)
            vo.wait_until("Its comment says")
            quote = VGroup(serif("“A configured URL is not evidence that", 28),
                           serif("the retrieval service is running.”", 28),
                           mono("server.py:53", 20, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            quote.move_to([0, -0.4, 0])
            qbar = Line(quote.get_corner(UL) + LEFT * 0.2, quote.get_corner(DL) + LEFT * 0.2, color=WEB_C, stroke_width=4)
            self.play(FadeIn(quote), Create(qbar), run_time=0.8)
            vo.wait_until("With real Nova")
            self.play(FadeOut(VGroup(br, rt, sw, limit, ok, tcp)), VGroup(quote, qbar).animate.move_to([0, 2.2, 0]),
                      run_time=0.6)
            self.remove(sw)
            mock_c = VGroup(sans("MOCK MODE", 22, S.GOLD),
                            mono('"provider": "Scripted fake (mock mode)"', 20),
                            mono('"mock": true', 20),
                            chip("Mock mode · no AWS", S.GOLD, size=22, mono_font=False, fill=0.25)
                            ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            real_c = VGroup(sans("REAL  just up", 22, NOVA_C),
                            mono('"provider": "Amazon Nova 2.5 Sonic"', 20),
                            mono('"mock": false', 20),
                            chip("Mock mode · no AWS", S.GREY_DARK, size=22, mono_font=False, fill=0.0)
                            ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            pair = VGroup(mock_c, real_c).arrange(RIGHT, buff=1.0, aligned_edge=UP).move_to([0, -0.6, 0])
            split = DashedLine(pair.get_top() + UP * 0.1, pair.get_bottom() + DOWN * 0.1, color=S.GREY).move_to(
                [(mock_c.get_right()[0] + real_c.get_left()[0]) / 2, pair.get_center()[1], 0])
            self.play(FadeIn(mock_c), Create(split), run_time=0.6)
            self.play(FadeIn(real_c[:3]), run_time=0.6)
            vo.wait_until("and the badge stays hidden")
            real_c[3].set_opacity(0.35)
            hid = sans("hidden", 22, ERR_C).next_to(real_c[3], RIGHT, buff=0.2)
            self.play(FadeIn(real_c[3]), FadeIn(hid), run_time=0.5)
            vo.wait_until("That badge is yours")
            st = stamp("11-26", "Conny", "mock badge (9604b41)", size=24).move_to([0, -2.85, 0])
            self.play(FadeIn(st, shift=UP * 0.1), Indicate(mock_c[3], color=S.GOLD), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the health check; the microphone
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(quote, qbar, mock_c, real_c, hid, split, st)), run_time=0.5)
            comp = tag_box("docker", "Compose", "health check", S.GREY, width=2.8).move_to([-4.6, 1.0, 0])
            webb = container("web", "/api/status", width=2.8).move_to([0.0, 1.0, 0])
            aws_b = tag_box("aws", "Bedrock · Nova", None, NOVA_C, width=3.5).move_to([4.55, 1.0, 0])
            self.play(FadeIn(comp), FadeIn(webb), run_time=0.6)
            every = mono("every 5 s", 22, S.GREY).move_to([-2.3, 2.05, 0])
            self.play(FadeIn(every), run_time=0.3)
            tick = ValueTracker(0)
            for k in range(3):
                e = envelope(QUESTION_C, w=0.45, h=0.3).move_to(comp.frame.get_right())
                self.add(e)
                self.play(e.animate.move_to(webb.frame.get_left()), run_time=0.5, rate_func=linear)
                r = envelope(S.GREEN, w=0.45, h=0.3).move_to(webb.frame.get_left())
                self.remove(e)
                self.add(r)
                self.play(r.animate.move_to(comp.frame.get_right()), run_time=0.5, rate_func=linear)
                self.remove(r)
                if k < 2:
                    self.wait(0.2)
            healthy = mono("(healthy)", 22, S.GREEN).next_to(comp, DOWN, buff=0.15)
            self.play(FadeIn(healthy), run_time=0.3)
            vo.wait_until("It makes no AWS call")
            self.play(FadeIn(aws_b), run_time=0.4)
            noline = DashedLine(webb.frame.get_right(), aws_b.frame.get_left(), color=S.GREY)
            x = Cross(scale_factor=0.2, stroke_color=ERR_C, stroke_width=6).move_to(noline)
            self.play(Create(noline), FadeIn(x, scale=1.4), run_time=0.6)
            vo.wait_until("And notice the microphone")
            mic = microphone(S.GREY, h=1.1).move_to([-1.0, -1.8, 0])
            mic_t = VGroup(serif("microphone", 28, S.GREY), serif("not touched yet", 28, S.WHITE)
                           ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(mic, RIGHT, buff=0.35)
            self.play(FadeIn(mic, scale=0.8), FadeIn(mic_t), run_time=0.7)
            ci = chip("CI: browser tests run only in mock mode (E11)", S.GREY, size=20, mono_font=False, fill=0.05)
            ci.next_to(webb, DOWN, buff=0.35)
            self.play(FadeIn(ci), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- quick check q3
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(mic, mic_t, ci, healthy, every)), run_time=0.4)
            qc = quick_check("Does loading the page cost anything on AWS?", width=9.8).move_to([0, -1.6, 0])
            self.play(FadeIn(qc, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("No.")
            ans = answer_card("No: /api/status only knocks on retrieve's door.", width=9.8).move_to(qc)
            self.play(ReplacementTransform(qc, ans), Indicate(x, color=ERR_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.8)
