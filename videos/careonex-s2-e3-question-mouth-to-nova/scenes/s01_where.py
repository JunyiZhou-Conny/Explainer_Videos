"""S01 · Where is the voice agent?

1. Cold open: a schematic browser at localhost:8765; Start pressed, pill -> Connected, "I'm listening". "?"
2. `docker compose ps`: two rows (retrieve, web); an empty "voice?" row with a YELLOW "?". Two BLUE containers.
3. docker-compose.yml: the voice-smoke service (profile smoke); a dashed TEST RUNNER box runs and exits.
4. src/web/pyproject.toml: careonex-voice = { path = "../voice", editable = true }; a magnifier on web
   reveals the bridge and the LIBRARY box careonex_voice.
5. Card: "Not a service. A library inside one."
6. Same library, three hosts + calendar ribbon.
7. Quick check q1.
8. The journey tracker slides in; a 32 ms crate rides mic -> Nova and back; two rule chips.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, LIB_C, LINE_C, NARRATION, NOVA_C, QUESTION_C, WEB_C,
                    answer_card, chip, code_lines, container, crate, inferred, mono, quick_check, sans,
                    serif, source_tag, stamp, strike, tag_box, terminal, tracker, web_box)

SAY = NARRATION["S01"]


def browser_window(width: float = 8.0, height: float = 4.6, url: str = "localhost:8765") -> VGroup:
    """A schematic GREY browser window: title bar with dots and an address field, an empty page."""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=S.GREY,
                             stroke_width=2.5).set_fill(S.GREY_DARKER, 0.9)
    bar = RoundedRectangle(width=width, height=0.5, corner_radius=0.12, stroke_width=0).set_fill(S.GREY_DARK, 1)
    bar.align_to(frame, UP)
    dots = VGroup(*[Dot(radius=0.06, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.1)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.25)
    addr_t = mono(url, 20, S.WHITE)
    addr = RoundedRectangle(width=width * 0.55, height=0.34, corner_radius=0.1, stroke_width=0).set_fill(S.BG, 1)
    addr.move_to(bar)
    addr_t.move_to(addr).align_to(addr, LEFT).shift(RIGHT * 0.15)
    g = VGroup(frame, bar, dots, addr, addr_t)
    g.frame, g.bar = frame, bar
    return g


def panel(lines, header, size=22):
    """code_lines with a 'reformatted' tag at 20 pt (the shared helper draws it at 18)."""
    indents = [len(ln) - len(ln.lstrip(" ")) for ln in lines]
    g = code_lines([ln.lstrip(" ") for ln in lines], header=header, size=size, reformatted=True)
    char_w = mono("x" * 20, size).width / 20
    for row, n in zip(g.body, indents):
        row.shift(RIGHT * n * char_w)
    for m in g.get_family():
        if isinstance(m, Text) and getattr(m, "text", "") == "reformatted":
            m.scale(20 / 18, about_edge=LEFT)
    return g


def web_box2(**kw) -> VGroup:
    """common.web_box with the container's own tag/name/sub moved to a header row at the top-left,
    so they never sit on top of the nested bridge and LIBRARY boxes."""
    wb = web_box(**kw)
    o = wb.outer
    hdr = VGroup(*[m for m in (o.tag, o.name, o.sub) if m is not None]).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
    hdr.next_to(o.frame.get_corner(UL), DR, buff=0.18).shift(RIGHT * 0.2)
    return wb


def spinner(radius: float = 0.22, color: str = WEB_C) -> Arc:
    return Arc(radius=radius, start_angle=0, angle=TAU * 0.7, stroke_color=color, stroke_width=4)


class WhereIsTheAgent(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- cold open: the page answers
        with self.voiceover(SAY[0]) as vo:
            win = browser_window(8.4, 4.8).move_to(DOWN * 0.15)
            tag = chip("illustration · mock mode", S.GREY, size=20, mono_font=False, fill=0.05)
            tag.next_to(win.frame, UP, buff=0.12).align_to(win.frame, RIGHT)
            pill = chip("Ready", S.GREY, size=26, mono_font=False, fill=0.25)
            head = serif("Ready when you are", 40)
            btn_t = sans("Start voice conversation", 26, S.BG)
            btn = RoundedRectangle(width=btn_t.width + 0.6, height=0.7, corner_radius=0.35, stroke_width=0
                                   ).set_fill(S.WHITE, 1)
            btn_t.move_to(btn)
            button = VGroup(btn, btn_t)
            page = VGroup(pill, head, button).arrange(DOWN, buff=0.45).move_to(win.frame).shift(DOWN * 0.25)
            self.play(FadeIn(win), FadeIn(tag), run_time=0.8)
            self.play(FadeIn(page, shift=UP * 0.1), run_time=0.7)
            # a cursor clicks the button
            cursor = Polygon([0, 0, 0], [0.0, -0.42, 0], [0.12, -0.3, 0], [0.3, -0.3, 0], color=S.WHITE,
                             stroke_width=2).set_fill(S.WHITE, 1)
            cursor.move_to(button.get_corner(DR) + DR * 0.6)
            self.add(cursor)
            self.play(cursor.animate.move_to(button.get_center() + DR * 0.15), run_time=0.7)
            self.play(button.animate.scale(0.92), run_time=0.15)
            self.play(button.animate.scale(1 / 0.92), run_time=0.15)
            vo.wait_until("A moment later")
            amber = chip("Connecting", S.GOLD, size=26, mono_font=False, fill=0.3).move_to(pill)
            self.play(Transform(pill, amber), run_time=0.5)
            vo.wait_until("Connected")
            green = chip("Connected", S.GREEN, size=26, mono_font=False, fill=0.35).move_to(pill)
            self.play(Transform(pill, green), Flash(pill, color=S.GREEN, line_length=0.18), run_time=0.6)
            vo.wait_until("The page says")
            new_head = serif("I'm listening", 40).move_to(head)
            self.play(Transform(head, new_head), FadeOut(cursor), run_time=0.7)
            vo.wait_until("So where is it?")
            q = Text("?", font=S.FONT_SANS, font_size=120, color=QUESTION_C).next_to(win.frame, RIGHT, buff=0.3)
            if q.get_right()[0] > 6.4:
                q.shift(LEFT * (q.get_right()[0] - 6.4))
            self.play(FadeIn(q, scale=1.5), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- docker compose ps: two rows
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(win, tag, page, q)), run_time=0.6)
            term = terminal(["$ docker compose ps --format '{{.Service}}  {{.Status}}'",
                             "retrieve  Up 2 minutes (healthy)",
                             "web       Up 2 minutes (healthy)",
                             "voice?"],
                            title="terminal · your laptop", size=22, colors={0: S.GREY, 3: QUESTION_C})
            term.move_to(UP * 1.5)
            term[2].become(sans("terminal · your laptop", 20, S.GREY).move_to(term.bar))
            for r in term.rows[1:]:
                r.set_opacity(0)
            self.play(FadeIn(term), run_time=0.7)
            vo.wait_until("Two services")
            self.play(term.rows[1].animate.set_opacity(1), run_time=0.4)
            self.play(term.rows[2].animate.set_opacity(1), run_time=0.4)
            retr = container("retrieve", "port 8080 · see E4", width=3.2)
            web = container("web", "port 8765", width=3.2)
            ghost = DashedVMobject(RoundedRectangle(width=2.6, height=retr.height, corner_radius=0.14,
                                                    stroke_color=QUESTION_C, stroke_width=2), num_dashes=30)
            ghost_q = mono("voice?", 26, QUESTION_C).move_to(ghost)
            gg = VGroup(ghost, ghost_q)
            VGroup(retr, web, gg).arrange(RIGHT, buff=0.6).move_to(DOWN * 1.2)
            self.play(LaggedStart(TransformFromCopy(term.rows[1], retr), TransformFromCopy(term.rows[2], web),
                                  lag_ratio=0.3), run_time=1.2)
            vo.wait_until("Neither one")
            self.play(term.rows[3].animate.set_opacity(1), FadeIn(gg, shift=UP * 0.1), run_time=0.8)
            tagi = inferred("shape of the ps output, not captured live").to_edge(DOWN, buff=0.5).set_x(0)
            self.play(FadeIn(tagi), Wiggle(ghost_q), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the voice-smoke service
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(term), FadeOut(tagi), FadeOut(gg), VGroup(retr, web).animate.arrange(RIGHT, buff=0.8)
                      .move_to(DOWN * 0.6 + LEFT * 2.7), run_time=0.7)
            panel_ = panel(["# 7. Voice smoke test: WAV question -> Nova 2 Sonic -> ...",
                                "#    A test runner that exits; the live voice agent",
                                "#    runs inside `web` (8).",
                                "voice-smoke:",
                                "  profiles: [smoke]"],
                            header="docker-compose.yml:112-115", size=22)
            panel_.to_edge(UP, buff=0.5)
            self.play(FadeIn(panel_, shift=DOWN * 0.1), run_time=0.8)
            vo.wait_until("But it hides")
            hl = SurroundingRectangle(panel_.body[4], color=LINE_C, buff=0.06, corner_radius=0.05)
            self.play(Create(hl), run_time=0.5)
            vo.wait_until("When you run it")
            smoke = tag_box("test runner · exits", "voice-smoke", "just smoke", WEB_C, width=3.4, fill=0.04)
            smoke_d = VGroup(DashedVMobject(smoke.frame, num_dashes=40), *smoke[1:])
            smoke_d.next_to(VGroup(retr, web), RIGHT, buff=0.9).align_to(retr, UP)
            self.play(FadeIn(smoke_d, shift=UP * 0.1), run_time=0.6)
            sp = spinner().next_to(smoke_d, DOWN, buff=0.25).align_to(smoke_d, LEFT).shift(RIGHT * 0.25)
            wav = sans("plays one WAV question", 22, S.GREY).next_to(sp, RIGHT, buff=0.2)
            self.play(Create(sp), FadeIn(wav), run_time=0.4)
            self.play(Rotate(sp, angle=-TAU * 2, about_point=sp.get_arc_center()), run_time=1.6, rate_func=linear)
            done = mono("report written", 22, S.GREEN).move_to(wav, aligned_edge=LEFT)
            self.play(FadeOut(sp), Transform(wav, done), run_time=0.5)
            self.play(FadeOut(VGroup(smoke_d, wav), shift=DOWN * 0.2), run_time=0.7)
            vo.wait_until("You renamed it")
            st = stamp("11-26", "Conny", "rename voice → voice-smoke", size=22)
            err = VGroup(sans("ERRATA", 20, ERR_C), serif("comment says Nova 2 Sonic; the default is 2.5 (:149)", 22, S.GREY)
                         ).arrange(RIGHT, buff=0.2)
            row = VGroup(st, err).arrange(DOWN, buff=0.3, aligned_edge=LEFT).to_edge(DOWN, buff=0.4).to_edge(LEFT, buff=0.7)
            self.play(FadeIn(st, shift=UP * 0.1), run_time=0.6)
            self.play(FadeIn(err), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- pyproject: a path dependency
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(panel_, hl, row, retr, web)), run_time=0.6)
            pp = panel(["[tool.uv.sources]",
                             'careonex-voice = { path = "../voice", editable = true }'],
                       header="src/web/pyproject.toml:13-16", size=24)
            pp.to_edge(UP, buff=0.4)
            self.play(FadeIn(pp, shift=DOWN * 0.1), run_time=0.7)
            line = pp.body[1]
            hl = SurroundingRectangle(line, color=LIB_C, buff=0.07, corner_radius=0.05)
            self.play(Create(hl), run_time=0.6)
            vo.wait_until("It installs")
            gloss = serif("editable: edits show up without reinstalling", 22, LIB_C)
            gloss.next_to(pp, DOWN, buff=0.15).align_to(pp, RIGHT)
            ctx = chip("build context ./src · see E6", S.GREY_DARK, size=20, mono_font=False, fill=0.05)
            ctx.next_to(pp, DOWN, buff=0.15).align_to(pp, LEFT)
            self.play(FadeIn(gloss), FadeIn(ctx), run_time=0.6)
            vo.wait_until("So the voice agent")
            wb = web_box2(width=7.4, height=3.0, with_library=True).move_to(DOWN * 1.55)
            lib = wb.lib
            self.play(FadeIn(VGroup(wb.outer, wb.door, wb.bridge)), run_time=0.7)
            lens = Circle(radius=1.15, stroke_color=S.WHITE, stroke_width=4).move_to(lib.get_center() + RIGHT * 2.5)
            handle = Line(lens.point_at_angle(-PI / 4), lens.point_at_angle(-PI / 4) + DR * 0.6, stroke_width=8,
                          color=S.WHITE)
            mag = VGroup(lens, handle)
            self.play(FadeIn(mag), run_time=0.4)
            self.play(mag.animate.shift(lib.get_center() - lens.get_center()), run_time=0.8)
            self.play(FadeIn(lib, scale=0.6), run_time=0.7)
            self.play(FadeOut(mag), run_time=0.4)
            vo.wait_until("right next to the bridge")
            imp = Arrow(wb.bridge.get_right(), lib.get_left(), buff=0.03, color=S.WHITE, stroke_width=4,
                        max_tip_length_to_length_ratio=0.5)
            imp_t = mono("import careonex_voice", 20, S.WHITE).next_to(wb.outer.frame, DOWN, buff=0.12)
            self.play(GrowArrow(imp), FadeIn(imp_t), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- not a service: a library inside one
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(pp, hl, gloss, ctx, imp, imp_t)), run_time=0.5)
            card = VGroup(serif("Not a service.", 44), serif("A library inside one.", 44, LIB_C)).arrange(RIGHT, buff=0.3)
            card.to_edge(UP, buff=0.5)
            self.play(Write(card), wb.animate.move_to(DOWN * 1.0 + RIGHT * 2.3), run_time=1.2)
            vo.wait_until("We run two")
            retr2 = container("retrieve", "port 8080", width=3.0).next_to(wb.outer, LEFT, buff=0.6)
            retr2.align_to(wb, UP)
            self.play(FadeIn(retr2, shift=RIGHT * 0.2), run_time=0.6)
            two = serif("microservices at run time: two, retrieve and web", 26, S.GREY).next_to(card, DOWN, buff=0.25)
            self.play(FadeIn(two), run_time=0.5)
            vo.wait_until("The voice agent is not")
            third = DashedVMobject(RoundedRectangle(width=3.0, height=1.0, corner_radius=0.14, stroke_color=S.GREY,
                                                    stroke_width=2), num_dashes=30)
            third_t = mono("voice", 24, S.GREY).move_to(third)
            th = VGroup(third, third_t).next_to(retr2, DOWN, buff=0.4)
            self.play(FadeIn(th), run_time=0.4)
            self.play(Create(strike(th)), run_time=0.4)
            third_n = serif("not a third", 24, ERR_C).next_to(th, DOWN, buff=0.15)
            self.play(FadeIn(third_n), Indicate(wb.lib, color=LIB_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- one library, three hosts
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(*self.mobjects), run_time=0.6)
            head = sans("SAME LIBRARY, THREE HOSTS", 24, LIB_C).to_edge(UP, buff=0.4)
            libc = tag_box("library", "careonex_voice", "src/voice", LIB_C, width=4.2, fill=0.15).move_to(UP * 1.6)
            self.play(FadeIn(head), FadeIn(libc), run_time=0.7)
            hosts_spec = [("web", "browser calls", "just up", "Web"),
                          ("voice-smoke", "one WAV, exits", "just smoke", "Voice smoke"),
                          ("laptop CLI", "PyAudio mic + speakers", "uv run careonex-voice", "And the laptop")]
            hosts = VGroup()
            for name, sub, cmd, _ in hosts_spec:
                b = tag_box("host", name, sub, WEB_C, width=3.7, fill=0.08)
                c = mono(cmd, 20, S.GREY).next_to(b, DOWN, buff=0.12)
                hosts.add(VGroup(b, c))
            hosts.arrange(RIGHT, buff=0.45).move_to(DOWN * 0.55)
            for (_, _, _, anchor), h in zip(hosts_spec, hosts):
                vo.wait_until(anchor)
                ar = Arrow(libc.get_bottom(), h[0].get_top(), buff=0.1, color=LIB_C, stroke_width=3)
                self.play(GrowArrow(ar), FadeIn(h, shift=DOWN * 0.15), run_time=0.7)
                self.add(ar)
            ribbon = VGroup(chip("10-04 · voice agent (pre-M2)", S.GREY, size=22, mono_font=False, fill=0.1),
                            stamp("10-19", "Marco", "page (M2)", size=22),
                            stamp("11-26", "Conny", "rename (M4)", size=22)).arrange(RIGHT, buff=0.3)
            if ribbon.width > 12.6:
                ribbon.scale_to_fit_width(12.6)
            ribbon.to_edge(DOWN, buff=0.4)
            vo.wait_until("the way the team")
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in ribbon], lag_ratio=0.3), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- quick check q1
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(*self.mobjects), run_time=0.5)
            wb2 = web_box2(width=7.4, height=2.8).move_to(DOWN * 1.4)
            qc = quick_check("If web stops, does the voice agent keep running?", width=9.0).to_edge(UP, buff=0.5)
            self.play(FadeIn(qc, shift=DOWN * 0.1), FadeIn(wb2), run_time=0.7)
            vo.wait_until("No.")
            ans = answer_card("No. It is inside web.", width=9.0).move_to(qc)
            stop = VGroup(*[m for m in wb2.get_family() if isinstance(m, (Text, RoundedRectangle))])
            self.play(ReplacementTransform(qc, ans), stop.animate.set_opacity(0.25), run_time=0.8)
            x = mono("stopped", 30, ERR_C).next_to(wb2.outer.frame, DOWN, buff=0.2)
            self.play(FadeIn(x, scale=1.3), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 8 ---------------------------------------------------------------- the journey and the rules
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(*self.mobjects), run_time=0.5)
            tr = tracker(None).shift(DOWN * 0.3)
            self.play(FadeIn(tr, shift=DOWN * 0.3), run_time=0.8)
            stops = tr.stops
            box = crate("32 ms")
            box[1].set_color(CRATE_C)
            box.next_to(stops[0], DOWN, buff=0.25)
            self.play(FadeIn(box, scale=0.5), stops[0].bg.animate.set_stroke(LINE_C), run_time=0.5)
            nova_i = 6
            for i in range(1, nova_i + 1):
                self.play(box.animate.next_to(stops[i], DOWN, buff=0.25), run_time=0.32, rate_func=linear)
            self.play(Indicate(stops[nova_i], color=NOVA_C), run_time=0.5)
            vo.wait_until("back out of your speaker")
            box.set_color(NOVA_C)
            for i in range(nova_i - 1, -1, -1):
                self.play(box.animate.next_to(stops[i], DOWN, buff=0.25), run_time=0.2, rate_func=linear)
            spk = sans("speaker", 22, S.GREY).next_to(box, DOWN, buff=0.12)
            self.play(FadeIn(spk), run_time=0.3)
            vo.wait_until("And we read")
            self.play(FadeOut(box), FadeOut(spk), run_time=0.3)
            wire = VGroup(sans("EVERY MESSAGE ON THE WIRE", 22, LINE_C),
                          VGroup(chip('{"type": "ready", ...}', S.WHITE, size=20, fill=0.05),
                                 chip("1,024 bytes of sound", CRATE_C, size=20, fill=0.2),
                                 chip("audioInput event", NOVA_C, size=20, fill=0.1)).arrange(RIGHT, buff=0.3)
                          ).arrange(DOWN, buff=0.2).move_to(UP * 1.2)
            self.play(FadeIn(wire, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("The exact numbers")
            r1 = VGroup(source_tag("measured"), serif("exact numbers: mock mode · free · no AWS", 28)
                        ).arrange(RIGHT, buff=0.3)
            r2 = VGroup(source_tag("code"), serif("Nova's side: read in our code", 28)).arrange(RIGHT, buff=0.3)
            r3 = VGroup(source_tag("inferred"), serif("not watched live = tagged", 28, S.PURPLE)).arrange(RIGHT, buff=0.3)
            rules = VGroup(r1, r2, r3).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to(DOWN * 1.4)
            self.play(FadeIn(r1, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Nova's own side")
            self.play(FadeIn(r2, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("where we haven't")
            self.play(FadeIn(r3, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.8)
