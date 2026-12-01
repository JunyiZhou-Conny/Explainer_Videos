"""S12 · Recap and test yourself.

0. V-A replays one mock call in ~20 s: dots from the mic, GREEN crates up the PINK line, the bridge forwards and polls,
   the brain's phone lines, ORANGE envelopes to Nova, notes and crates back; the tracker lights hop by hop.
1. "Who decides" card: page | bridge | voice package | Nova, filling one column at a time.
2. The journey strip (19 stages): 1-8 lit, 9-17 ghosted with an E4 chip, 18-19 lit.
3. The message table, row by row (direction, message, what it carries, page reaction).
4. V-R: three conversations (WebSocket; one two-way stream; HTTP per lookup to retrieve, lit, E4).
5. Test-yourself card (no tracker), first question highlighted; then the message table as the final frame.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, LIB_C, LINE_C, NARRATION, NOTE_C, NOVA_C, QUESTION_C, WEB_C, chip, crate,
                    double_line, mono, sans, serif, source_tag, tag_box)
from common import tracker as _tracker

SAY = NARRATION["S12"]
AMBER = S.GOLD


def tracker(active=None):
    return _tracker(active).shift(DOWN * 0.24)


# ------------------------------------------------------------------ V-A / V-R layout
def build_map():
    """browser | web (bridge + careonex_voice) | AWS boundary with Nova; retrieve (dim) below web."""
    kw = dict(name_size=20, sub_size=20, tag_size=20)
    br = tag_box("browser", "app.js", "the page", S.WHITE, width=2.2, fill=0.03, **kw)
    br.move_to([-5.4, 0.55, 0])
    web = RoundedRectangle(width=5.8, height=2.7, corner_radius=0.14, stroke_color=WEB_C, stroke_width=2.5
                           ).set_fill(WEB_C, 0.05).move_to([-0.9, 0.55, 0])
    wl = VGroup(sans("CONTAINER", 20, WEB_C), mono("web", 22)).arrange(RIGHT, buff=0.15)
    wl.next_to(web.get_corner(UL), DR, buff=0.12)
    bridge = tag_box("process", "server.py", "bridge", WEB_C, width=2.6, fill=0.12, **kw)
    lib = tag_box("library", "careonex_voice", "the brain", LIB_C, width=2.6, fill=0.12, **kw)
    VGroup(bridge, lib).arrange(RIGHT, buff=0.2).move_to(web).shift(DOWN * 0.25)
    aws = DashedVMobject(RoundedRectangle(width=4.1, height=3.6, corner_radius=0.16, stroke_color=NOVA_C,
                                          stroke_width=2), num_dashes=50).move_to([4.42, 0.35, 0])
    awsl = sans("AWS · BEDROCK", 20, NOVA_C).next_to(aws.get_corner(UL), DR, buff=0.12)
    nova = tag_box("model", "Nova 2.5 Sonic", "speech to speech", NOVA_C, width=3.0, fill=0.12, **kw)
    nova.move_to([4.6, 0.3, 0])
    ret = tag_box("container", "retrieve", "see E4", WEB_C, width=2.6, fill=0.02, **kw)
    ret.move_to([0.55, -2.35, 0])
    ret.set_opacity(0.35)
    l1 = double_line(br.frame.get_right() + RIGHT * 0.05, [web.get_left()[0] - 0.05, 0.55, 0], LINE_C, width=3)
    l2 = double_line([web.get_right()[0] + 0.05, 0.3, 0], nova.frame.get_left() + LEFT * 0.05, LINE_C,
                     gap=0.1, width=5)
    l3 = Arrow(lib.frame.get_bottom(), ret.frame.get_top() + RIGHT * 0.55 * 0 , buff=0.08, color=S.GREY,
               stroke_width=2, tip_length=0.14)
    l3.put_start_and_end_on(lib.frame.get_bottom() + DOWN * 0.05, [lib.get_x(), ret.frame.get_top()[1] + 0.05, 0])
    l3.set_opacity(0.35)
    g = VGroup(br, web, wl, bridge, lib, aws, awsl, nova, ret, l1, l2, l3)
    g.br, g.web, g.bridge, g.lib, g.nova, g.ret, g.l1, g.l2, g.l3 = br, web, bridge, lib, nova, ret, l1, l2, l3
    return g


# ------------------------------------------------------------------ the message table
TABLE = [
    ("up", "binary", "1,024 bytes · ~31/s, silence too", "—"),
    ("up", "stop", '{"type":"stop"}', "— (the page is hanging up)"),
    ("down", "status", "“Connecting to the voice agent…”", "amber pill"),
    ("down", "ready", "provider · the two sample rates", "stop the 20 s timer · set the rate"),
    ("down", "binary", "Nova's reply · PCM16 at 24 kHz", "schedule back to back · 55 ms lead"),
    ("down", "transcript", "role · text", "a chat bubble"),
    ("down", "tool", "name · status · result", "a tool line (sources: E4)"),
    ("down", "intake_state", "up to four validated fields", "“What I've shared”"),
    ("down", "interrupt", "—", "stop all scheduled audio"),
    ("down", "error", "a fixed sentence", "error box · end the call"),
]
CX = (-6.45, -6.0, -3.75, 1.3)   # arrow centre, message, carries, page reaction (left edges)


def table_rows():
    head = VGroup(sans("MESSAGE", 20, S.GREY).move_to([CX[1], 2.6, 0], aligned_edge=LEFT),
                  sans("WHAT IT CARRIES", 20, S.GREY).move_to([CX[2], 2.6, 0], aligned_edge=LEFT),
                  sans("PAGE REACTION", 20, S.GREY).move_to([CX[3], 2.6, 0], aligned_edge=LEFT))
    rule = Line([-6.6, 2.35, 0], [6.6, 2.35, 0], color=S.GREY_DARK, stroke_width=2)
    rows = VGroup()
    for i, (d, msg, what, react) in enumerate(TABLE):
        y = 2.0 - i * 0.49
        col = LINE_C if d == "up" else WEB_C
        a = Arrow([CX[0], y - 0.2, 0], [CX[0], y + 0.2, 0], buff=0, color=col, stroke_width=4, tip_length=0.13)
        if d == "down":
            a.rotate(PI)
        m = mono(msg, 20, col).move_to([CX[1], y, 0], aligned_edge=LEFT)
        w = serif(what, 22, S.WHITE if what != "—" else S.GREY).move_to([CX[2], y, 0], aligned_edge=LEFT)
        r = serif(react, 22, CRATE_C if react[0] != "—" else S.GREY).move_to([CX[3], y, 0], aligned_edge=LEFT)
        rows.add(VGroup(a, m, w, r))
    return VGroup(head, rule), rows


class RecapTable(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def light(self, name, run_time=0.4):
        new = tracker(name)
        self.play(Transform(self.trk, new), run_time=run_time)

    def ride(self, mobs, path, run_time=1.0, lag=0.15):
        """Move copies of `mobs` along a polyline `path`, fading at the end."""
        anims = []
        for k, m in enumerate(mobs):
            m.move_to(path[0])
            self.add(m)
            seg = VMobject().set_points_as_corners([*path])
            anims.append(Succession(Wait(k * lag), MoveAlongPath(m, seg, rate_func=linear), FadeOut(m, run_time=0.1)))
        self.play(*anims, run_time=run_time + lag * (len(mobs) - 1))

    def construct(self):
        self.trk = tracker("mic")

        # 0 ---------------------------------------------------------------- the whole call in 20 seconds
        with self.voiceover(SAY[0]) as vo:
            mp = build_map()
            self.play(FadeIn(self.trk), FadeIn(mp), run_time=1.0)
            y1 = 0.55
            vo.wait_until("Numbers from the microphone")
            self.light("worklet")
            dots = VGroup(*[Dot(radius=0.05, color=CRATE_C) for _ in range(12)]).arrange(RIGHT, buff=0.08)
            dots.move_to(mp.br.frame.get_bottom() + UP * 0.32)
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots], lag_ratio=0.08), run_time=0.8)
            vo.wait_until("Crates on a held line")
            self.light("/ws/voice")
            box1 = crate().move_to(dots)
            self.play(ReplacementTransform(dots, box1), run_time=0.4)
            cr = [crate() for _ in range(3)]
            self.remove(box1)
            self.ride(cr, [mp.br.frame.get_right() + LEFT * 0.2 + UP * 0 * y1, [mp.bridge.get_x(), y1, 0]],
                      run_time=0.9)
            vo.wait_until("A bridge that forwards")
            self.light("bridge")
            self.ride([crate() for _ in range(2)], [[mp.bridge.get_x(), 0.3, 0], [mp.lib.get_x(), 0.3, 0]],
                      run_time=0.6)
            # the poll: notes go back toward the page
            sweep = Circle(radius=0.32, stroke_color=NOTE_C, stroke_width=2).move_to(mp.bridge.frame.get_top()
                                                                                    + DOWN * 0.05)
            self.play(Create(sweep), run_time=0.4)
            self.play(FadeOut(sweep), run_time=0.2)
            vo.wait_until("A brain with interchangeable")
            self.light("VoiceSession")
            lines = VGroup(*[chip(n, LIB_C, size=20, fill=0.1) for n in ("Nova", "OpenAI", "ElevenLabs", "Fake")])
            lines.arrange(RIGHT, buff=0.12).next_to(mp.web, UP, buff=0.15)
            if lines.width > 5.6:
                lines.scale_to_fit_width(5.6)
            self.play(Indicate(mp.lib, color=LIB_C, scale_factor=1.05),
                      LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in lines], lag_ratio=0.15), run_time=1.0)
            self.play(lines[1:].animate.set_opacity(0.3), run_time=0.4)
            vo.wait_until("And Russian-doll events")
            self.light("Nova")
            env = [VGroup(Rectangle(width=0.42, height=0.3, stroke_color=NOVA_C, stroke_width=2).set_fill(S.BG, 1),
                          Square(0.16, stroke_width=0).set_fill(CRATE_C, 0.8)) for _ in range(3)]
            self.ride(env, [[mp.lib.frame.get_right()[0], 0.3, 0], mp.nova.frame.get_left() + RIGHT * 0.2],
                      run_time=0.9)
            vo.wait_until("and back")
            back = [crate() for _ in range(2)] + [chip("transcript", NOTE_C, size=20, fill=0.0)]
            self.ride(back, [mp.nova.frame.get_left() + RIGHT * 0.1, [mp.bridge.get_x(), 0.3, 0],
                             [mp.bridge.get_x(), y1, 0], mp.br.frame.get_right() + LEFT * 0.3], run_time=1.4,
                      lag=0.25)

        # 1 ---------------------------------------------------------------- who decides what
        with self.voiceover(SAY[1]) as vo:
            self.clear_stage([self.trk], run_time=0.5)
            ttl = serif("Who decides what?", 34, S.WHITE).move_to([0, 2.5, 0])
            self.play(FadeIn(ttl), run_time=0.4)
            cols = [("the page", S.WHITE, ["when to send a frame", "(the four lamps)", "when to give up: 20 s",
                                          "playback: 55 ms lead", "which state to show"]),
                    ("the bridge", WEB_C, ["who may connect:", "the Origin check", "which frames are valid",
                                           "how often to look: 0.12 s", "what error text you see"]),
                    ("voice package", LIB_C, ["which provider", "the prompt + the tools", "the intake rules",
                                              "on close: waits up to", "4 s for tools"]),
                    ("Nova", NOVA_C, ["when you've finished", "speaking", "what to say", "when to call a tool",
                                      "when you interrupted"])]
            xs = (-4.95, -1.65, 1.65, 4.95)
            groups = []
            for (name, col, items), x in zip(cols, xs):
                head = chip(name, col, size=22, mono_font=False, fill=0.15).move_to([x, 1.45, 0])
                body = VGroup(*[serif(t, 20, S.WHITE) for t in items]).arrange(DOWN, buff=0.18)
                if body.width > 3.1:
                    body.scale_to_fit_width(3.1)
                body.next_to(head, DOWN, buff=0.3)
                frame = RoundedRectangle(width=3.2, height=4.2, corner_radius=0.12, stroke_color=col,
                                         stroke_width=2).set_fill(col, 0.04).move_to([x, -0.25, 0])
                groups.append((frame, head, body))
            for (frame, head, body), anchor in zip(groups, ["The page decides", "The bridge decides",
                                                           "The voice package decides", "Nova decides"]):
                vo.wait_until(anchor)
                self.play(FadeIn(frame), FadeIn(head), run_time=0.35)
                self.play(LaggedStart(*[FadeIn(t, shift=DOWN * 0.08) for t in body], lag_ratio=0.25),
                          run_time=min(2.2, max(0.8, vo.remaining() / 4)))

        # 2 ---------------------------------------------------------------- the journey strip
        with self.voiceover(SAY[2]) as vo:
            self.clear_stage([self.trk], run_time=0.5)
            ttl = sans("THE JOURNEY STRIP · 19 STAGES", 22, S.GREY).move_to([0, 2.55, 0])
            cells = VGroup()
            for k in range(1, 20):
                lit = k <= 8 or k >= 18
                c = Circle(radius=0.26, stroke_color=LINE_C if lit else S.GREY_DARK, stroke_width=2.5)
                c.set_fill(LINE_C if lit else S.BG, 0.0)
                t = sans(str(k), 20, S.WHITE if lit else S.GREY)
                cells.add(VGroup(c, t))
            cells.arrange(RIGHT, buff=0.1).move_to([0, 1.7, 0])
            for cl in cells:
                cl[1].move_to(cl[0])
            self.play(FadeIn(ttl), FadeIn(cells), run_time=0.6)
            vo.wait_until("we have lit the first eight")
            self.play(LaggedStart(*[cells[i][0].animate.set_fill(LINE_C, 0.55) for i in range(8)], lag_ratio=0.15),
                      run_time=1.4)
            names = ["Start + the mic", "/ws/voice + Origin", "session + Nova stream", "ready",
                     "frames", "base64 audioInput", "your transcript", "toolUse"]
            lst = VGroup(*[serif(f"{i + 1}  {n}", 22, S.WHITE) for i, n in enumerate(names)])
            lst.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            colA, colB = VGroup(*lst[:4]), VGroup(*lst[4:])
            colB.next_to(colA, RIGHT, buff=0.5).align_to(colA, UP)
            block = VGroup(colA, colB).move_to([-3.3, -0.2, 0])
            block.shift(RIGHT * (-6.3 - block.get_left()[0]))
            self.play(LaggedStart(*[FadeIn(t) for t in lst], lag_ratio=0.12), run_time=1.6)
            vo.wait_until("and the last two")
            self.play(cells[17][0].animate.set_fill(CRATE_C, 0.55).set_stroke(CRATE_C),
                      cells[18][0].animate.set_fill(CRATE_C, 0.55).set_stroke(CRATE_C), run_time=0.6)
            tail = VGroup(serif("18  Nova speaks → queue → frames → speaker", 22, CRATE_C),
                          serif("19  the hang-up", 22, CRATE_C)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            tail.move_to([0, -2.35, 0])
            self.play(FadeIn(tail), run_time=0.5)
            vo.wait_until("The middle")
            mid = VGroup(*cells[8:17])
            dash = DashedVMobject(SurroundingRectangle(mid, buff=0.1, corner_radius=0.1, color=S.GREY),
                                  num_dashes=40)
            e4 = chip("E4", NOVA_C, size=22, fill=0.15).next_to(dash, DOWN, buff=0.15)
            midl = serif("tool → retrieve → back", 22, S.GREY).next_to(e4, RIGHT, buff=0.3)
            self.play(Create(dash), FadeIn(e4), FadeIn(midl), run_time=0.8)

        # 3 ---------------------------------------------------------------- every message on the wire
        with self.voiceover(SAY[3]) as vo:
            self.clear_stage([self.trk], run_time=0.5)
            head, rows = table_rows()
            self.play(FadeIn(head), run_time=0.4)
            vo.wait_until("Going up")
            for r in rows[:2]:
                self.play(FadeIn(r, shift=RIGHT * 0.1), run_time=0.45)
            vo.wait_until("Coming down")
            per = max(0.3, (vo.until("Each one has a job") - 0.2) / 8)
            for r in rows[2:]:
                self.play(FadeIn(r, shift=RIGHT * 0.1), run_time=per)
            vo.wait_until("Each one has a job")
            self.play(LaggedStart(*[Indicate(r[3], color=CRATE_C, scale_factor=1.05) for r in rows],
                                  lag_ratio=0.08), run_time=1.4)

        # 4 ---------------------------------------------------------------- three conversations
        with self.voiceover(SAY[4]) as vo:
            self.clear_stage([self.trk], run_time=0.5)
            mp = build_map()
            self.play(FadeIn(mp), run_time=0.8)
            vo.wait_until("The browser and the bridge")
            t1 = chip("WebSocket", LINE_C, size=20, fill=0.15).move_to([-4.85, -0.6, 0])
            self.play(Indicate(mp.l1, color=LINE_C), FadeIn(t1), run_time=0.8)
            self.ride([crate() for _ in range(2)], [mp.br.frame.get_right(), [mp.web.get_left()[0], 0.55, 0]],
                      run_time=0.6)
            vo.wait_until("The bridge and Nova")
            t2 = chip("one two-way stream", LINE_C, size=20, fill=0.15)
            t2.move_to([4.42, -1.9, 0])
            self.play(Indicate(mp.l2, color=LINE_C), FadeIn(t2), run_time=0.8)
            vo.wait_until("And the voice package calls")
            lit = Arrow(mp.l3.get_start(), mp.l3.get_end(), buff=0, color=QUESTION_C, stroke_width=4,
                        tip_length=0.16)
            t3 = VGroup(chip("HTTP · one per lookup", QUESTION_C, size=20, fill=0.1),
                        chip("E4", NOVA_C, size=22, fill=0.15)).arrange(RIGHT, buff=0.15)
            t3.next_to(mp.ret, LEFT, buff=0.3)
            self.play(GrowArrow(lit), mp.ret.frame.animate.set_stroke(opacity=1).set_fill(opacity=0.08),
                      VGroup(*mp.ret[1:]).animate.set_opacity(1), FadeIn(t3), run_time=0.8)
            vo.wait_until("That thin arrow")
            self.play(Indicate(lit, color=QUESTION_C, scale_factor=1.2), run_time=0.9)

        # 5 ---------------------------------------------------------------- test yourself, then the table
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage([], run_time=0.6)
            qs = ["Where does the voice agent run, and which configuration line puts it there?",
                  "Name the bridge's three counters. Which one stays open for the whole call?",
                  "From a 48 kHz mic: frame size, frame duration, bytes per second up?",
                  "What does ready tell the page that it could not safely assume?",
                  "Nova's events from sessionStart to the first audioInput: which block stays open?",
                  "The voice package sends no WebSocket message. How does the page hear of a transcript?",
                  "Barge-in: the four hops, and the two places we throw audio away?",
                  "Who decides you've finished speaking? Who decides how often the page hears news?"]
            title = VGroup(sans("TEST YOURSELF", 24, QUESTION_C), serif("answers: exercises.md", 22, S.GREY)
                           ).arrange(RIGHT, buff=0.4)
            items = VGroup(*[serif(f"{i + 1}.  {q}", 22, S.WHITE) for i, q in enumerate(qs)])
            items.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            if items.width > 12.3:
                items.scale_to_fit_width(12.3)
            card = VGroup(title, items).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([0, 0.1, 0])
            self.play(FadeIn(title), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(t) for t in items], lag_ratio=0.1), run_time=1.6)
            hl = SurroundingRectangle(items[0], buff=0.08, corner_radius=0.08, color=QUESTION_C, stroke_width=2)
            self.play(Create(hl), items[1:].animate.set_opacity(0.55), run_time=0.5)
            vo.wait_until("The voice agent is a library")
            head, rows = table_rows()
            self.play(FadeOut(card), FadeOut(hl), run_time=0.5)
            self.trk = tracker("Nova")
            self.play(FadeIn(self.trk), FadeIn(head), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.06),
                      run_time=1.4)
        self.wait(1.0)
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=1.0)
        self.wait(0.2)
