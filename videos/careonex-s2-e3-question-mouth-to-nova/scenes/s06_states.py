"""S06 · States the TF will click (V-E3b PageStateMachine).

1. The state machine builds state by state: Ready -> Preparing -> Connecting -> Listening <-> Speaking / Muted -> Ended.
2. Seven RED exits land on one box, Unavailable (listed); stamp 10-19 Marco; M4 made each exit specific.
3. Conny's e1c28af (SystemExit reaches the page); the onerror subtlety (sawError); INFERRED, settle: exercise 7.
4. The robot's view: 18 data-testid name tags (15 + 3); Playwright clicks start-call and checks.
5. Time travel: fake clock, silent WebSocket, fast-forward 21 s, the error box appears.
6. M4 card (deliverable 2a) and the two TF questions.
7. Quick check q5.
8. Final frame of Part 1: the machine, the PINK line into `web`, the question for Part 2.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, LINE_C, NARRATION, QUESTION_C, WEB_C, answer_card, chip, crate, double_line,
                    inferred, mono, quick_check, sans, serif, source_tag, stamp, tag_box, door, LIB_C)
from common import tracker as _tracker

SAY = NARRATION["S06"]
AMBER = S.GOLD


def tracker(active=None):
    """The episode tracker, nudged down into the safe area (top edge y <= 3.6)."""
    return _tracker(active).shift(DOWN * 0.24)


def code_lines(lines, header=None, size=20):
    """Monospace code panel with a `path:lines` header (all text >= 20 pt); leading spaces kept."""
    body = VGroup()
    for s in lines:
        t = mono(s.lstrip(" "), size)
        t.indent = len(s) - len(s.lstrip(" "))
        body.add(t)
    body.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    cw = mono("0" * 20, size).width / 20
    for t in body:
        t.shift(RIGHT * cw * t.indent)
    rows = [body]
    if header:
        rows.insert(0, mono(header, 20, S.GREY))
    inner = VGroup(*rows).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.bg, g.body = bg, body
    return g


def state_box(name, head, color=S.WHITE, width=2.15, pill_c=None):
    """A state: rounded box, the state's name, and the page's own headline (or pill) under it."""
    n = sans(name, 24, color)
    h = serif(head, 20, S.GREY) if pill_c is None else chip(head, pill_c, size=20, mono_font=False, fill=0.3)
    inner = VGroup(n, h).arrange(DOWN, buff=0.1)
    r = RoundedRectangle(width=width, height=max(0.95, inner.height + 0.3), corner_radius=0.14, stroke_color=color,
                         stroke_width=2.5).set_fill(S.BG, 1)
    inner.move_to(r)
    g = VGroup(r, inner)
    g.box = r
    return g


def tick(color=CRATE_C, size=0.26):
    return VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(
        [[-0.5, 0, 0], [-0.15, -0.38, 0], [0.5, 0.42, 0]]).scale_to_fit_width(size)


def cross(color=ERR_C, size=0.22):
    h = size / 2
    return VGroup(Line([-h, -h, 0], [h, h, 0], color=color, stroke_width=5),
                  Line([-h, h, 0], [h, -h, 0], color=color, stroke_width=5))


def arrow(a, b, color=S.GREY, stroke=3):
    return Arrow(a, b, buff=0.05, color=color, stroke_width=stroke, tip_length=0.15,
                 max_tip_length_to_length_ratio=0.3)


def small_web():
    """The BLUE `web` container with its PINK door, the bridge and the LIBRARY box stacked inside."""
    bridge = tag_box("process", "server.py", "bridge · FastAPI", WEB_C, width=3.5, fill=0.12)
    lib = tag_box("library", "careonex_voice", "the voice agent", LIB_C, width=3.5, fill=0.12)
    inner = VGroup(bridge, lib).arrange(DOWN, buff=0.2)
    outer = RoundedRectangle(width=4.2, height=inner.height + 0.95, corner_radius=0.16, stroke_color=WEB_C,
                             stroke_width=3).set_fill(WEB_C, 0.06)
    lab = VGroup(sans("CONTAINER", 20, WEB_C), mono("web", 26)).arrange(RIGHT, buff=0.2)
    lab.next_to(outer.get_top(), DOWN, buff=0.15).align_to(outer, LEFT).shift(RIGHT * 0.25)
    inner.next_to(lab, DOWN, buff=0.18).set_x(outer.get_x())
    d = door().next_to(outer, LEFT, buff=-0.21)
    g = VGroup(outer, lab, inner, d)
    g.lib, g.door = lib, d
    return g


class PageStates(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.trk = tracker("app.js")
        y = 1.0
        # 1 ---------------------------------------------------------------- the states
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.5)
            ready = state_box("Ready", "Ready when\nyou are").move_to([-5.2, y, 0])
            prep = state_box("Preparing", "Preparing your\nmicrophone…").move_to([-2.6, y, 0])
            conn = state_box("Connecting", "Connecting", pill_c=AMBER).move_to([0.0, y, 0])
            lis = state_box("Listening", "Connected ·\nI'm listening", CRATE_C).move_to([2.6, y, 0])
            spk = state_box("Speaking", "the orb pulses", CRATE_C).move_to([1.3, 2.5, 0])
            mut = state_box("Muted", "Microphone\nmuted").move_to([3.9, 2.5, 0])
            end = state_box("Ended", "Conversation\nended").move_to([5.25, y, 0])
            a1 = arrow(ready.get_right(), prep.get_left())
            a2 = arrow(prep.get_right(), conn.get_left())
            a3 = arrow(conn.get_right(), lis.get_left())
            a4 = arrow(lis.get_right(), end.get_left())
            up = VGroup(arrow(lis.get_top() + LEFT * 0.75, spk.get_bottom() + RIGHT * 0.15),
                        arrow(spk.get_bottom() + RIGHT * 0.65, lis.get_top() + LEFT * 0.3))
            dn = VGroup(arrow(lis.get_top() + RIGHT * 0.3, mut.get_bottom() + LEFT * 0.65),
                        arrow(mut.get_bottom() + LEFT * 0.15, lis.get_top() + RIGHT * 0.75))
            title = VGroup(sans("A SMALL STATE MACHINE", 20, S.GREY), serif("always exactly one state", 24)
                           ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([-4.2, 2.45, 0])
            self.play(FadeIn(title), run_time=0.6)
            vo.wait_until("Ready.")
            self.play(FadeIn(ready, scale=0.9), run_time=0.5)
            dot = Dot(radius=0.1, color=QUESTION_C).move_to(ready.box.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.2)
            self.play(FadeIn(dot), run_time=0.2)
            for anchor, arr, st in [("Preparing your", a1, prep), ("Connecting.", a2, conn), ("Listening,", a3, lis)]:
                vo.wait_until(anchor)
                self.play(GrowArrow(arr), FadeIn(st, shift=RIGHT * 0.15), run_time=0.5)
                self.play(arr.animate.set_color(QUESTION_C), dot.animate.move_to(st.box.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.2),
                          run_time=0.4)
                self.play(arr.animate.set_color(S.GREY), run_time=0.2)
            vo.wait_until("which flips to Speaking")
            self.play(FadeIn(spk, shift=UP * 0.15), GrowArrow(up[0]), GrowArrow(up[1]), run_time=0.6)
            self.play(Indicate(spk.box, color=CRATE_C), run_time=0.6)
            vo.wait_until("or to Muted")
            self.play(FadeIn(mut, shift=DOWN * 0.15), GrowArrow(dn[0]), GrowArrow(dn[1]), run_time=0.6)
            vo.wait_until("And finally")
            self.play(GrowArrow(a4), FadeIn(end, shift=RIGHT * 0.15), run_time=0.6)
            self.play(dot.animate.move_to(end.box.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.2), run_time=0.5)
        machine = VGroup(ready, prep, conn, lis, spk, mut, end, a1, a2, a3, a4, up, dn)

        # 2 ---------------------------------------------------------------- seven red exits
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(title), FadeOut(dot), run_time=0.4)
            un = state_box("Unavailable", "+ error box", ERR_C, width=2.7, pill_c=ERR_C).move_to([-4.0, -1.9, 0])
            ebox = VGroup()
            self.play(FadeIn(un, scale=0.9), FadeIn(ebox), run_time=0.6)
            srcs = [(ready, -0.4), (prep, -0.3), (conn, -0.6), (conn, -0.2), (conn, 0.2), (conn, 0.6), (lis, -0.7)]
            exits = ["bridge down at Start", "mic blocked / not found", "no ready in 20 s",
                     "an error message", "ws.onerror: socket error", "line closes before ready",
                     "close ≠ 1000 after ready"]
            head = sans("SEVEN EXITS", 20, ERR_C).move_to([-1.2, -1.2, 0], aligned_edge=LEFT)
            self.play(FadeIn(head), run_time=0.3)
            rows, arrs = VGroup(), VGroup()
            anchors = ["The bridge is down", "The microphone is blocked", "No ready within", "An error message",
                       "A socket error", "The line closes", "Or it closes"]
            for i, ((src, dx), txt, anc) in enumerate(zip(srcs, exits, anchors)):
                start = src.box.get_bottom() + RIGHT * dx
                if src is lis:
                    start = src.box.get_corner(DL) + RIGHT * 0.05 + UP * 0.1
                endp = un.box.get_top() + RIGHT * (-1.05 + 0.35 * i)
                a = arrow(start, endp, ERR_C, stroke=2.5)
                num = mono(str(i + 1), 20, ERR_C)
                r = VGroup(num, serif(txt, 21)).arrange(RIGHT, buff=0.15)
                rows.add(r)
                arrs.add(a)
            colA = VGroup(*rows[:4]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            colB = VGroup(*rows[4:]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            colA.next_to(head, DOWN, buff=0.2, aligned_edge=LEFT)
            colB.move_to(colA, aligned_edge=UL).shift(RIGHT * (colA.width + 0.3))
            sw = VGroup(Circle(radius=0.14, stroke_color=S.WHITE, stroke_width=2),
                        Line(ORIGIN, UP * 0.1, color=S.WHITE, stroke_width=2))
            sw[1].move_to(sw[0].get_center() + UP * 0.05)
            sw.next_to(rows[2], RIGHT, buff=0.2)
            for i, anc in enumerate(anchors):
                vo.wait_until(anc)
                anims = [GrowArrow(arrs[i]), FadeIn(rows[i], shift=LEFT * 0.1)]
                if i == 2:
                    anims.append(FadeIn(sw))
                self.play(*anims, run_time=0.45)
            vo.wait_until("The Unavailable state is")
            st = stamp("10-19", "Marco", "first page", size=20).next_to(un, DOWN, buff=0.18)
            self.play(FadeIn(st), Indicate(un.box, color=ERR_C), run_time=0.7)
            vo.wait_until("and Milestone 4 made")
            m4 = chip("M4: every exit says something specific", ERR_C, size=20, mono_font=False, fill=0.1)
            m4.next_to(head, RIGHT, buff=0.3)
            if m4.get_right()[0] > 6.45:
                m4.shift(LEFT * (m4.get_right()[0] - 6.45))
            self.play(FadeIn(m4, shift=LEFT * 0.1), run_time=0.6)

        # 3 ---------------------------------------------------------------- provider errors, onerror subtlety
        with self.voiceover(SAY[2]) as vo:
            vo.wait_until("Your commit")
            self.play(FadeOut(rows), FadeOut(head), FadeOut(m4), FadeOut(sw), run_time=0.5)
            cst = VGroup(stamp("11-23", "Conny", "e1c28af", size=20), serif("provider errors reach the page", 22)
                         ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            cnote = VGroup(mono("server.py:314-320", 20, S.GREY),
                           serif("catches SystemExit (an expired SSO login);", 22),
                           serif("fixed error text, exception only in the log", 22, S.GREY)
                           ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            blk = VGroup(cst, cnote).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            blk.move_to([-0.6, -0.75, 0], aligned_edge=UL)
            self.play(FadeIn(blk, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("One subtlety")
            self.play(arrs[4].animate.set_stroke(QUESTION_C, width=5), arrs[4].tip.animate.set_color(QUESTION_C),
                      run_time=0.5)
            vo.wait_until("Then the page says")
            self.play(FadeOut(blk), run_time=0.4)
            sub = VGroup(serif("bridge dies mid-call → ws.onerror first?", 22, QUESTION_C),
                         serif("“The local voice server is unavailable…”", 22),
                         serif("not “The call was interrupted”", 22, S.GREY),
                         mono("onerror sets sawError → both onclose", 20, S.GREY),
                         mono("branches stay silent (app.js:33, 222-223)", 20, S.GREY)
                         ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([-0.6, -0.75, 0], aligned_edge=UL)
            if sub.get_right()[0] > 6.45:
                sub.scale_to_fit_width(7.0)
                sub.move_to([-0.6, -0.75, 0], aligned_edge=UL)
            self.play(FadeIn(sub, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("That depends")
            tg = inferred("lands on onerror? settle: exercise 7")
            tg.next_to(sub, DOWN, buff=0.18).align_to(sub, LEFT)
            if tg.get_right()[0] > 6.45:
                tg.scale_to_fit_width(6.45 - tg.get_left()[0])
            self.play(FadeIn(tg), run_time=0.5)

        # 4 ---------------------------------------------------------------- the robot's view
        with self.voiceover(SAY[3]) as vo:
            self.clear_stage([self.trk])
            frame = RoundedRectangle(width=8.3, height=5.3, corner_radius=0.16, stroke_color=S.GREY, stroke_width=2.5)
            frame.set_fill(S.GREY_DARKER, 0.6).move_to([-2.1, -0.3, 0])
            ttl = sans("THE PAGE, AS A ROBOT SEES IT", 20, S.GREY).next_to(frame, UP, buff=0.1).align_to(frame, LEFT)
            self.play(FadeIn(frame), FadeIn(ttl), run_time=0.6)

            def tagc(name, dyn=False):
                return chip(name, QUESTION_C if dyn else WEB_C, size=20, fill=0.12)
            rows_spec = [["mock-badge", "connection-pill", "voice-status"],
                         ["lookup-indicator", "start-call", "mute-call"],
                         ["end-call", "ask-input", "ask-submit"],
                         ["ask-loading", "error-box", "sources-tab"]]
            static = {}
            srows = VGroup()
            for spec in rows_spec:
                r = VGroup(*[tagc(n) for n in spec]).arrange(RIGHT, buff=0.18)
                for n, c in zip(spec, r):
                    static[n] = c
                srows.add(r)
            tr_box = VGroup(tagc("transcript"))
            dyn_t = VGroup(tagc("transcript-message", True), tagc("transcript-message", True), tagc("tool-call", True)
                           ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            src_t = VGroup(tagc("sources-list"), tagc("source-item", True)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            intake = tagc("intake-fields")
            static["transcript"], static["sources-list"], static["intake-fields"] = tr_box[0], src_t[0], intake
            lower = VGroup(VGroup(tr_box, dyn_t).arrange(DOWN, buff=0.1, aligned_edge=LEFT),
                           VGroup(src_t, intake).arrange(DOWN, buff=0.15, aligned_edge=LEFT)).arrange(RIGHT, buff=0.4,
                                                                                                      aligned_edge=UP)
            allp = VGroup(*srows, lower).arrange(DOWN, buff=0.17, aligned_edge=LEFT)
            if allp.width > frame.width - 0.4:
                allp.scale_to_fit_width(frame.width - 0.4)
            allp.move_to(frame)
            vo.wait_until("Eighteen elements")
            statics = [m for m in static.values()]
            self.play(LaggedStart(*[FadeIn(m, scale=0.8) for m in statics], lag_ratio=0.08), run_time=2.0)
            self.play(LaggedStart(*[FadeIn(m, scale=0.8) for m in [*dyn_t, src_t[1]]], lag_ratio=0.2), run_time=0.9)
            count = VGroup(mono("15", 26, WEB_C), serif("in index.html  +", 22), mono("3", 26, QUESTION_C),
                           serif("stamped by app.js  = 18", 22)).arrange(RIGHT, buff=0.15)
            count.next_to(frame, DOWN, buff=0.15)
            if count.get_bottom()[1] < -3.55:
                count.shift(UP * (-3.55 - count.get_bottom()[1]))
            self.play(FadeIn(count), run_time=0.5)
            vo.wait_until("A test finds")
            rob = VGroup(sans("PLAYWRIGHT", 22, QUESTION_C), serif("a robot with a browser", 22, S.GREY)
                         ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([4.5, 2.3, 0])
            hand = Dot(radius=0.12, color=QUESTION_C).move_to([4.5, 1.4, 0])
            self.play(FadeIn(rob), FadeIn(hand), run_time=0.5)
            tgt = static["start-call"]
            self.play(hand.animate.move_to(tgt.get_center()), run_time=0.8)
            self.play(Flash(tgt, color=QUESTION_C), tgt.bg.animate.set_fill(QUESTION_C, 0.4), run_time=0.6)
            checks = VGroup(*[VGroup(tick(), mono(t, 20)).arrange(RIGHT, buff=0.15) for t in
                              ["connection-pill", "tool-call[data-status", "  =finished]", "transcript-message ×2",
                               "source-item ×5"]]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            checks[2][0].set_opacity(0)
            checks.move_to([4.6, 0.25, 0])
            if checks.get_right()[0] > 6.45:
                checks.shift(LEFT * (checks.get_right()[0] - 6.45))
            self.play(hand.animate.move_to(checks.get_left() + LEFT * 0.3), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in checks], lag_ratio=0.3), run_time=1.6)
            vo.wait_until("The system tests drive")
            fm = VGroup(serif("fake mic: Chromium", 22), serif("plays a WAV (E11)", 22)
                        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            fmc = VGroup(SurroundingRectangle(fm, buff=0.16, corner_radius=0.1, color=S.GREY, stroke_width=2), fm)
            fmc.next_to(checks, DOWN, buff=0.35).align_to([6.45, 0, 0], RIGHT)
            mst = stamp("11-23", "Marco", "e4c7a50", size=20).next_to(fmc, DOWN, buff=0.25).align_to([6.45, 0, 0], RIGHT)
            self.play(FadeIn(fmc), FadeIn(mst), run_time=0.6)

        # 5 ---------------------------------------------------------------- time travel
        with self.voiceover(SAY[4]) as vo:
            self.clear_stage([self.trk])
            code = code_lines(['page.clock.install()',
                               'page.route_web_socket("**/ws/voice", lambda ws: None)',
                               '    # accepted, then silent',
                               '…',
                               'page.clock.fast_forward("00:21")',
                               'expect(page.get_by_test_id("error-box"))',
                               '    .to_contain_text("Could not connect to the voice provider")'],
                              header="tests/system/test_user_flows.py:152-163")
            if code.width > 12.6:
                code.scale_to_fit_width(12.6)
            code.move_to([0, 1.3, 0])
            self.play(FadeIn(code), run_time=0.7)
            body = code.body

            def hl(i, j=None):
                grp = VGroup(*body[i:(j or i) + 1])
                return SurroundingRectangle(grp, color=QUESTION_C, buff=0.06, stroke_width=2)
            vo.wait_until("It installs a fake clock")
            box = hl(0)
            self.play(Create(box), run_time=0.4)
            vo.wait_until("fakes a WebSocket")
            self.play(Transform(box, hl(1)), run_time=0.4)
            vo.wait_until("presses Start")
            self.play(Transform(box, hl(3)), run_time=0.4)
            vo.wait_until("and fast-forwards")
            self.play(Transform(box, hl(4)), run_time=0.4)
            dial = Circle(radius=0.85, stroke_color=S.WHITE, stroke_width=3).move_to([-3.2, -1.95, 0])
            tks = VGroup(*[Line(dial.get_center() + rotate_vector(UP * 0.72, -k * TAU / 12),
                                dial.get_center() + rotate_vector(UP * 0.85, -k * TAU / 12), color=S.GREY,
                                stroke_width=2) for k in range(12)])
            ang = ValueTracker(0)
            handm = always_redraw(lambda: Line(dial.get_center(), dial.get_center() + rotate_vector(UP * 0.7, -ang.get_value()),
                                               color=QUESTION_C, stroke_width=4))
            secs = always_redraw(lambda: mono(f"{ang.get_value() / TAU * 20:4.1f} s", 26, QUESTION_C)
                                 .next_to(dial, RIGHT, buff=0.3))
            self.add(handm, secs)
            self.play(FadeIn(dial), FadeIn(tks), run_time=0.4)
            self.play(ang.animate.set_value(TAU * 21 / 20), run_time=0.8, rate_func=rush_into)
            handm.clear_updaters()
            secs.clear_updaters()
            inst = sans("IN AN INSTANT", 20, QUESTION_C).next_to(dial, DOWN, buff=0.15)
            self.play(FadeIn(inst), run_time=0.3)
            vo.wait_until("The error box appears")
            self.play(Transform(box, hl(5, 6)), run_time=0.4)
            err = VGroup(chip("Unavailable", ERR_C, size=22, mono_font=False, fill=0.3),
                         serif("Could not connect to the voice provider…", 22, ERR_C)).arrange(DOWN, buff=0.12,
                                                                                               aligned_edge=LEFT)
            eb = VGroup(SurroundingRectangle(err, buff=0.2, corner_radius=0.1, color=ERR_C, stroke_width=2.5), err)
            eb.move_to([2.4, -1.95, 0])
            tagt = mono('data-testid="error-box"', 20, S.GREY).next_to(eb, DOWN, buff=0.12)
            self.play(FadeIn(eb, scale=1.1), FadeIn(tagt), run_time=0.6)
            vo.wait_until("That is how CI")
            ci = serif("a 20-second timer, tested without waiting 20 seconds", 26, CRATE_C).move_to([0, -3.3, 0])
            self.play(FadeIn(ci), run_time=0.6)

        # 6 ---------------------------------------------------------------- the M4 card and the TF questions
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage([self.trk])
            hdr = VGroup(sans("MILESTONE 4 · DELIVERABLE 2a", 20, WEB_C), serif("Frontend wired to the API", 30)
                         ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            items = [("page states", True), ("data-testids", True), ("mock badge", True),
                     ("ask in writing (E4)", True), ("error states", True), ("60–90 s real-voice recording (E12)", False)]
            lst = VGroup(*[VGroup(tick() if ok else cross(), serif(t, 24, S.WHITE if ok else ERR_C)).arrange(RIGHT, buff=0.2)
                           for t, ok in items]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            card = VGroup(hdr, lst).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            cbg = SurroundingRectangle(card, buff=0.25, corner_radius=0.12, color=WEB_C, stroke_width=2)
            m4 = VGroup(cbg, card).move_to([-3.6, 0.3, 0])
            m4.shift(RIGHT * max(0, -6.4 - m4.get_left()[0]))
            notes = source_tag("notes", "SEASON2 · what we hand in").next_to(m4, DOWN, buff=0.2).align_to(m4, LEFT)
            self.play(FadeIn(cbg), FadeIn(hdr), FadeIn(notes), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in lst[:5]], lag_ratio=0.25), run_time=1.6)
            vo.wait_until("except the short")
            self.play(FadeIn(lst[5], shift=RIGHT * 0.1), run_time=0.5)
            vo.wait_until("Here are two questions")
            qh = sans("THE TF MAY ASK", 20, QUESTION_C).move_to([1.0, 2.55, 0], aligned_edge=LEFT)
            self.play(FadeIn(qh), run_time=0.4)
            q1 = serif("Where is the voice agent?", 26, QUESTION_C)
            a1 = serif("A Python library inside\nthe web container.", 24)
            q2 = serif("How does the page talk to it?", 26, QUESTION_C)
            a2 = serif("One WebSocket, /ws/voice:\n1,024-byte audio frames up;\naudio plus JSON notes down.", 24)
            qa = VGroup(q1, a1, q2, a2).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            qa[2].shift(DOWN * 0.2)
            qa[3].shift(DOWN * 0.2)
            qa.next_to(qh, DOWN, buff=0.25, aligned_edge=LEFT)
            vo.wait_until("Where is the voice agent?")
            self.play(FadeIn(q1), run_time=0.4)
            vo.wait_until("A Python library")
            self.play(FadeIn(a1, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("How does the page talk")
            self.play(FadeIn(q2), run_time=0.4)
            vo.wait_until("One WebSocket")
            self.play(FadeIn(a2, shift=UP * 0.1), run_time=0.5)

        # 7 ---------------------------------------------------------------- quick check q5
        with self.voiceover(SAY[6]) as vo:
            self.clear_stage([self.trk])
            q = quick_check("Your SSO login expired an hour ago. You press Start.\nWhich RED arrow do you take?", width=9.4)
            q.move_to([0, 1.3, 0])
            self.play(FadeIn(q, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("Usually")
            a = answer_card("Usually the error message: “Could not connect to the\nvoice provider…”, "
                            "because the bridge catches SystemExit.", width=9.4, size=26)
            a.next_to(q, DOWN, buff=0.4)
            self.play(FadeIn(a, shift=UP * 0.15), run_time=0.6)

        # 8 ---------------------------------------------------------------- end of Part 1
        with self.voiceover(SAY[7]) as vo:
            self.clear_stage([self.trk])
            names = [("Ready", S.WHITE), ("Preparing", S.WHITE), ("Connecting", AMBER), ("Listening", CRATE_C),
                     ("Ended", S.WHITE)]
            col = VGroup(*[chip(n, c, size=20, mono_font=False, fill=0.1) for n, c in names]).arrange(DOWN, buff=0.28)
            col.move_to([-5.3, 0.4, 0])
            carr = VGroup(*[arrow(col[i].get_bottom(), col[i + 1].get_top(), S.GREY, 2) for i in range(4)])
            side = VGroup(chip("Speaking", CRATE_C, size=20, mono_font=False, fill=0.1),
                          chip("Muted", S.WHITE, size=20, mono_font=False, fill=0.1)).arrange(DOWN, buff=0.15)
            side.next_to(col[3], RIGHT, buff=0.35)
            un = chip("Unavailable", ERR_C, size=20, mono_font=False, fill=0.25).next_to(col, DOWN, buff=0.4)
            rx = DashedLine(col.get_left() + LEFT * 0.15 + UP * 1.0, un.get_left() + LEFT * 0.05, color=ERR_C,
                            dash_length=0.08)
            mach = VGroup(col, carr, side, un, rx)
            self.play(FadeIn(mach), run_time=0.8)
            web = small_web().move_to([3.9, 0.3, 0])
            self.play(FadeIn(web), run_time=0.7)
            line = double_line([-3.4, web.door.get_center()[1] + 0.15, 0], web.door[0].get_left(), LINE_C, width=4)
            lab = mono("/ws/voice", 22, LINE_C).next_to(line, UP, buff=0.12)
            self.play(Create(line), FadeIn(lab), run_time=0.7)
            vo.wait_until("Every 32 milliseconds")
            ys = line.get_center()[1]
            cs = [crate(side=0.28).move_to([-3.2, ys, 0]) for _ in range(4)]
            anims = [Succession(FadeIn(c, run_time=0.1), c.animate(rate_func=linear, run_time=1.0).move_to(
                web.door.get_center() + RIGHT * 0.1).set_opacity(0.0)) for c in cs]
            ms = mono("32 ms", 20, CRATE_C).next_to(line, DOWN, buff=0.15)
            self.play(FadeIn(ms), LaggedStart(*anims, lag_ratio=0.3, run_time=2.2))
            self.remove(*cs)
            vo.wait_until("What happens")
            qq = serif("Every 32 ms a frame goes into web.\nWhat happens to it in there?", 32, QUESTION_C)
            qq.move_to([0, -2.75, 0])
            self.play(FadeIn(qq, shift=UP * 0.15), Indicate(web.lib, color=QUESTION_C), run_time=1.0)
        self.wait(1.0)
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=0.9)
        self.wait(0.2)
