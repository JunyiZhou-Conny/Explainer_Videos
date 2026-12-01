"""S11 · Ending a call, and the 8-minute wall.

0. "End call" pressed; page lane: stop note -> close socket -> stop mic tracks -> close AudioContext -> Ready /
   "Conversation ended" (app.js:147-169).
1. Bridge lane: leave receive loop -> cancel both loops -> await session.close() (server.py:323-336). Brain lane:
   a WHITE 4 s clock; an in-flight save_intake finishes and lands as a GREEN file in time (voice_session.py:288-309).
2. The V-C frames close inside out: contentEnd (audio) -> promptEnd -> sessionEnd -> close (session.py:164-174).
3. Timeline to 9 min, PURPLE dashed wall at ~8 min (TEAM NOTES); GOLD coins tick (silence billed); cost chip.
4. INFERRED dashed path at the wall -> the page's RED exit; "No timer, no reconnect, no renewal"; settle note.
5. Quick check q11: closing the tab hangs up (beforeunload, app.js:256; the bridge's finally).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (COST_C, CRATE_C, ERR_C, GUESS, LIB_C, LINE_C, NARRATION, NOVA_C, WEB_C, answer_card, chip,
                    double_line, inferred, mono, quick_check, sans, serif, source_tag)
from common import tracker as _tracker
from careonex_kit import doc_glyph

SAY = NARRATION["S11"]
LANE_X = -5.75            # centre of the lane labels
STEP_X0 = -4.9           # first step's left edge


def tracker(active=None):
    return _tracker(active).shift(DOWN * 0.24)


def lane_label(name, color, y):
    t = sans(name.upper(), 20, color)
    bg = RoundedRectangle(width=1.5, height=0.5, corner_radius=0.1, stroke_color=color, stroke_width=2
                          ).set_fill(color, 0.1)
    t.move_to(bg)
    return VGroup(bg, t).move_to([LANE_X, y, 0])


def step(text, color=S.WHITE, font="mono"):
    """A plain step label (no pill: the rows are long)."""
    return mono(text, 20, color) if font == "mono" else serif(text, 22, color)


def clock(radius=0.45, label="4 s"):
    face = Circle(radius=radius, stroke_color=S.WHITE, stroke_width=3).set_fill(S.BG, 1)
    ang = ValueTracker(0)
    sweep = always_redraw(lambda: Sector(radius=radius * 0.92, angle=-max(ang.get_value(), 0.001),
                                         start_angle=PI / 2, color=S.WHITE, fill_opacity=0.25,
                                         stroke_width=0).move_arc_center_to(face.get_center()))
    hand = always_redraw(lambda: Line(face.get_center(), face.get_center() +
                                      rotate_vector(UP * radius * 0.85, -ang.get_value()),
                                      color=S.WHITE, stroke_width=4))
    lab = mono(label, 22, S.WHITE).next_to(face, DOWN, buff=0.1)
    g = VGroup(face, sweep, hand, lab)
    g.ang = ang
    return g


def row(items, y, x0=STEP_X0, buff=0.3, max_w=11.7):
    g = VGroup(*items).arrange(RIGHT, buff=buff)
    if g.width > max_w:
        g.scale_to_fit_width(max_w)
    g.move_to([x0 + g.width / 2, y, 0])
    arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.06, color=S.GREY, stroke_width=3,
                            tip_length=0.13, max_tip_length_to_length_ratio=0.4)
                      for a, b in zip(g[:-1], g[1:])])
    return g, arrows


class EndingACall(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def show_step(self, items, arrows, i, run_time=0.5):
        anims = [FadeIn(items[i], shift=RIGHT * 0.15)]
        if i > 0:
            anims.append(GrowArrow(arrows[i - 1]))
        self.play(*anims, run_time=run_time)

    def construct(self):
        trk = tracker("bridge")

        # 0 ---------------------------------------------------------------- the page lane
        with self.voiceover(SAY[0]) as vo:
            yP, yB, yV = 2.35, 0.95, -0.55
            lanes = VGroup(lane_label("page", S.WHITE, yP), lane_label("bridge", WEB_C, yB),
                           lane_label("brain", LIB_C, yV))
            seps = VGroup(*[DashedLine([-6.5, y, 0], [6.5, y, 0], color=S.GREY_DARK, dash_length=0.1)
                            for y in ((yP + yB) / 2, (yB + yV) / 2)])
            self.play(FadeIn(trk), FadeIn(lanes), Create(seps), run_time=0.8)
            vo.wait_until("You press End call")
            btn = chip("End call", ERR_C, size=20, mono_font=False, fill=0.35)
            pitems, parrows = row([btn, step('{"type":"stop"}'), step("ws.close()"), step("stop mic", font="s"),
                                   step("close AudioContext", font="s"),
                                   chip("Ready", S.GREY, size=20, mono_font=False, fill=0.2)], yP, buff=0.2)
            self.play(FadeIn(btn), run_time=0.3)
            self.play(btn.bg.animate.set_fill(ERR_C, 0.8), run_time=0.15)
            self.play(btn.bg.animate.set_fill(ERR_C, 0.35), run_time=0.15)
            for i, anchor in ((1, "sends a stop note"), (2, "closes the socket"), (3, "releases the microphone"),
                              (4, "closes its audio clock"), (5, "says Conversation ended")):
                vo.wait_until(anchor)
                self.show_step(pitems, parrows, i, run_time=0.45)
            ended = serif("“Conversation ended”", 22, S.GREY).next_to(pitems[5], DOWN, buff=0.12)
            ended.align_to(pitems[5], RIGHT)
            src = mono("app.js:147-169", 20, S.GREY).move_to([0, -3.05, 0])
            self.play(FadeIn(ended), FadeIn(src), run_time=0.4)

        # 1 ---------------------------------------------------------------- bridge lane + the 4 s rule
        with self.voiceover(SAY[1]) as vo:
            bitems, barrows = row([step("leave receive loop", font="s"), step("cancel both loops", font="s"),
                                   step("await session.close()")], yB)
            self.show_step(bitems, barrows, 0)
            vo.wait_until("cancels its two jobs")
            self.show_step(bitems, barrows, 1)
            vo.wait_until("asks the session to close")
            self.show_step(bitems, barrows, 2)
            src2 = mono("app.js:147-169 · server.py:323-336", 20, S.GREY).move_to(src)
            self.play(Transform(src, src2), run_time=0.4)
            vo.wait_until("Here is the one subtle rule")
            ck = clock().move_to([5.6, yV - 0.3, 0])
            down = Arrow(bitems[2].get_bottom(), ck[0].get_top(), buff=0.08, color=LIB_C,
                         stroke_width=3, tip_length=0.13)
            ckl = serif("close() waits:\nany running tool may finish", 22, S.WHITE)
            ckl.next_to(ck, LEFT, buff=0.3).shift(UP * 0.1)
            self.play(GrowArrow(down), FadeIn(ck), FadeIn(ckl), run_time=0.6)
            vo.wait_until("If a caller hangs up")
            tool = chip("save_intake · running", CRATE_C, size=20, fill=0.08).move_to([-3.05, yV - 0.05, 0])
            track = Rectangle(width=2.6, height=0.18, stroke_color=S.GREY_DARK, stroke_width=2)
            track.next_to(tool, DOWN, buff=0.15)
            prog = Rectangle(width=0.01, height=0.18, stroke_width=0).set_fill(CRATE_C, 0.9)
            prog.move_to(track.get_left(), aligned_edge=LEFT)
            self.play(FadeIn(tool), FadeIn(track), FadeIn(prog), run_time=0.5)
            note = text = serif("“A caller may press Enter immediately after confirming their number…”", 22, S.GREY)
            note.move_to([0, -2.15, 0])
            if note.width > 12.6:
                note.scale_to_fit_width(12.6)
            self.play(FadeIn(note), run_time=0.5)
            vo.wait_until("So close waits")
            full = Rectangle(width=2.6, height=0.18, stroke_width=0).set_fill(CRATE_C, 0.9)
            full.move_to(track.get_left(), aligned_edge=LEFT)
            self.play(ck.ang.animate(rate_func=linear).set_value(1.25 * PI), prog.animate.become(full), run_time=2.0)
            f = doc_glyph(CRATE_C, width=0.4, height=0.52).next_to(track, RIGHT, buff=0.3)
            fl = sans("SAVED", 20, CRATE_C).next_to(f, RIGHT, buff=0.1)
            done = chip("save_intake · finished", CRATE_C, size=20, fill=0.25).move_to(tool)
            self.play(Transform(tool, done), FadeIn(f, shift=DOWN * 0.3), FadeIn(fl), run_time=0.6)
            src3 = mono("voice_session.py:288-309 · timeout=4.0", 20, S.GREY).move_to(src)
            self.play(Transform(src, src3), run_time=0.4)
            self.play(ck.ang.animate(rate_func=linear).set_value(2 * PI), run_time=max(0.4, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the dolls close inside out
        with self.voiceover(SAY[2]) as vo:
            self.clear_stage([trk], run_time=0.5)
            dolls = VGroup()
            names = [("session", "sessionEnd", 6.4, 4.0), ("prompt", "promptEnd", 5.0, 2.9),
                     ("USER audio", "contentEnd", 3.6, 1.8)]
            for name, end, w, h in names:
                fr = RoundedRectangle(width=w, height=h, corner_radius=0.14, stroke_color=NOVA_C, stroke_width=3)
                fr.move_to([0, -0.15, 0])
                lab = mono(name, 20, NOVA_C).next_to(fr.get_corner(UL), DR, buff=0.12)
                endl = mono(end, 20, S.WHITE).next_to(fr.get_corner(DR), UL, buff=0.12)
                d = VGroup(fr, lab)
                d.endl = endl
                dolls.add(d)
            crates_in = VGroup(*[Square(0.28, stroke_color=CRATE_C, stroke_width=2).set_fill(CRATE_C, 0.5)
                                 for _ in range(4)]).arrange(RIGHT, buff=0.12).move_to([0, -0.3, 0])
            self.play(FadeIn(dolls), FadeIn(crates_in), run_time=0.5)
            src = mono("nova_sonic/session.py:164-174", 20, S.GREY).move_to([0, -2.85, 0])
            self.play(FadeIn(src), run_time=0.3)
            vo.wait_until("and the dolls close")
            per = max(0.5, (vo.remaining() - 0.8) / 3)
            for i, d in enumerate(reversed(dolls)):
                extra = [FadeOut(crates_in)] if i == 0 else []
                self.play(FadeIn(d.endl, scale=1.2), *extra, run_time=per * 0.45)
                self.play(FadeOut(d), FadeOut(d.endl), run_time=per * 0.55)
            hang = chip("close", NOVA_C, size=24, fill=0.2).move_to([0, -0.15, 0])
            self.play(FadeIn(hang, scale=0.8), run_time=0.4)

        # 3 ---------------------------------------------------------------- the 8-minute wall
        with self.voiceover(SAY[3]) as vo:
            self.clear_stage([trk], run_time=0.5)
            ty = 1.35
            x0, x1 = -5.6, 5.6
            u = (x1 - x0) / 9
            axis = Line([x0, ty, 0], [x1, ty, 0], color=S.GREY, stroke_width=3)
            ticks = VGroup(*[Line([x0 + u * k, ty - 0.1, 0], [x0 + u * k, ty + 0.1, 0], color=S.GREY,
                                  stroke_width=2) for k in range(10)])
            tl = VGroup(*[mono(f"{k}", 20, S.GREY).next_to(ticks[k], DOWN, buff=0.1) for k in range(10)])
            minl = sans("MINUTES INTO A CALL", 20, S.GREY).next_to(axis, DOWN, buff=0.5)
            self.play(Create(axis), FadeIn(ticks), FadeIn(tl), FadeIn(minl), run_time=0.8)
            vo.wait_until("The team's notes say")
            wx = x0 + 8 * u
            wall = DashedLine([wx, ty - 0.55, 0], [wx, ty + 0.95, 0], color=GUESS, stroke_width=5, dash_length=0.12)
            wl = mono("~8 min", 22, GUESS).next_to(wall, UP, buff=0.08)
            wsrc = source_tag("notes", "README:457").next_to(wl, LEFT, buff=0.25)
            self.play(Create(wall), FadeIn(wl), FadeIn(wsrc), run_time=0.7)
            # GOLD coins tick along the timeline: input billed for the whole session, silence included
            coins = VGroup(*[Circle(radius=0.12, stroke_color=COST_C, stroke_width=2).set_fill(COST_C, 0.6)
                             .move_to([x0 + u * (k + 0.5), ty + 0.4, 0]) for k in range(8)])
            cl = serif("input billed, silence included", 22, COST_C).move_to([-3.2, ty + 0.95, 0])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.25) for c in coins], lag_ratio=0.3),
                      FadeIn(cl), run_time=2.0)
            vo.wait_until("costs under 20 cents")
            cost = chip("forgotten stream: under $0.20", COST_C, size=24, mono_font=False, fill=0.12)
            cost.move_to([0, -0.85, 0])
            csrc = source_tag("notes", "TEAM_SETUP.md:659, 665").next_to(cost, DOWN, buff=0.2)
            self.play(FadeIn(cost), FadeIn(csrc), run_time=0.6)
            vo.wait_until("Those notes were written")
            older = serif("written for Nova 2 Sonic · the 2.5 price is not in the repo", 24, GUESS)
            older.move_to([0, -2.4, 0])
            self.play(FadeIn(older), run_time=0.6)

        # 4 ---------------------------------------------------------------- at the wall: the inferred path
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(cost), FadeOut(csrc), FadeOut(older), FadeOut(cl), FadeOut(minl),
                      run_time=0.5)
            nobox = VGroup(serif("No timer, no reconnect, no renewal in our code.", 26, S.WHITE))
            nb_bg = SurroundingRectangle(nobox, buff=0.18, corner_radius=0.1, color=S.WHITE, stroke_width=2)
            nob = VGroup(nb_bg, nobox).move_to([0, -1.85, 0])
            self.play(FadeIn(nob), run_time=0.6)
            vo.wait_until("What probably happens")
            steps_txt = ["Bedrock ends\nthe stream", "reader prints\n“Error reading\nSonic stream”",
                         "next sweep sees\nthe reader done", "error:\n“The voice\nservice stopped.”"]
            boxes = VGroup()
            for t in steps_txt:
                tx = serif(t, 22, S.WHITE)
                bx = DashedVMobject(RoundedRectangle(width=2.45, height=1.25, corner_radius=0.12,
                                                     stroke_color=GUESS, stroke_width=2.5), num_dashes=40)
                tx.move_to(bx)
                if tx.width > 2.3:
                    tx.scale_to_fit_width(2.3)
                boxes.add(VGroup(bx, tx))
            red = chip("Unavailable", ERR_C, size=22, mono_font=False, fill=0.3)
            chain = VGroup(*boxes, red).arrange(RIGHT, buff=0.25).move_to([0, -0.45, 0])
            if chain.width > 12.8:
                chain.scale_to_fit_width(12.8)
            arrows = VGroup(*[DashedLine(a.get_right(), b.get_left(), color=GUESS, dash_length=0.08,
                                         buff=0.05).add_tip(tip_length=0.12)
                              for a, b in zip(chain[:-1], chain[1:])])
            drop = DashedLine([wx, ty - 0.55, 0], chain[0].get_top() + UP * 0.05, color=GUESS,
                              dash_length=0.08).add_tip(tip_length=0.12)
            anchors = [None, "our reader logs an error", "the next sweep notices", "and the page says"]
            self.play(Create(drop), FadeIn(chain[0]), run_time=0.7)
            for i in range(1, 4):
                vo.wait_until(anchors[i])
                self.play(Create(arrows[i - 1]), FadeIn(chain[i]), run_time=0.6)
            self.play(Create(arrows[3]), FadeIn(red), run_time=0.5)
            refs = mono("nova_sonic/session.py:155-156 · server.py:290-292", 20, S.GREY).move_to([0, -2.55, 0])
            self.play(FadeIn(refs), run_time=0.4)
            vo.wait_until("That is our inference")
            tag = inferred("settle: one silent real call for 9 min (capture A9b)").move_to([0, -3.1, 0])
            self.play(FadeIn(tag), run_time=0.6)

        # 5 ---------------------------------------------------------------- quick check q11
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage([trk], run_time=0.5)
            qc = quick_check("You close the tab mid-call.\nDoes the Nova stream stay open?", width=8.0)
            qc.move_to([0, 1.75, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("No.")
            y = -0.3
            tab = chip("browser tab", S.WHITE, size=20, mono_font=False, fill=0.05).move_to([-4.8, y, 0])
            brg = chip("bridge", WEB_C, size=20, fill=0.15).move_to([0, y, 0])
            nova = chip("Nova", NOVA_C, size=20, fill=0.15).move_to([4.8, y, 0])
            l1 = double_line(tab.get_right() + RIGHT * 0.1, brg.get_left() + LEFT * 0.1, LINE_C)
            l2 = double_line(brg.get_right() + RIGHT * 0.1, nova.get_left() + LEFT * 0.1, LINE_C, width=5)
            self.play(FadeIn(tab), FadeIn(brg), FadeIn(nova), Create(l1), Create(l2), run_time=0.6)
            vo.wait_until("The page closes the socket")
            x1 = VGroup(Line(UL * 0.2, DR * 0.2, color=ERR_C, stroke_width=6),
                        Line(UR * 0.2, DL * 0.2, color=ERR_C, stroke_width=6)).next_to(tab, RIGHT, buff=0.15)
            bu = mono("beforeunload · app.js:256", 20, S.GREY).next_to(tab, UP, buff=0.2).align_to(tab, LEFT)
            self.play(FadeIn(x1), FadeOut(l1), FadeIn(bu), run_time=0.6)
            vo.wait_until("and its cleanup hangs up")
            fin = mono("finally: session.close()", 20, WEB_C).next_to(brg, DOWN, buff=0.2)
            self.play(FadeIn(fin), FadeOut(l2), run_time=0.6)
            a = answer_card("No: the socket closes, and the bridge's finally hangs up.", width=9.5, size=26)
            a.move_to([0, -2.2, 0])
            self.play(FadeIn(a, shift=UP * 0.15), run_time=0.5)
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=0.8)
        self.wait(0.2)
