"""S10 · Talking over each other: barge-in in four hops (V-E3e over the V-B lower belt).

0. Three boxes: browser (clock ruler with scheduled reply buffers) | web (audio_queue full of crates, the brain's
   barge_in flag) | Nova (a "generating" bar running ahead of the "playing" bar). The USER audio line on top.
1. Hop 1: a YELLOW bubble rides the still-open USER audio line; Nova's generating bar stops.
2. Hop 2: { "interrupted" : true } or contentEnd stopReason INTERRUPTED rides back; handle_barge_in().
3. Hop 3: barge_in = True; stream_speech (<= 0.07 s) tips audio_queue into a RED bin, clears the flag,
   sends {"type":"interrupt"}.
4. Hop 4: clearPlayback() tips every scheduled buffer into a RED bin; playbackAt resets; next reply +55 ms.
5. Ponder P5; 6. answer "Both" + test chip; 7. echo side card; 8. quick check q10 (mute -> silent frames).
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, LINE_C, NARRATION, NOVA_C, NOTE_C, QUESTION_C, WEB_C, LIB_C, answer_card,
                    chip, crate, double_line, inferred, mono, note_card, quick_check, sans, serif, source_tag)
from common import tracker as _tracker

SAY = NARRATION["S10"]

# geometry: three boxes side by side
BX, WX, NX = -4.55, -0.15, 4.45          # centres: browser | web | Nova
BOX_W = 3.75
TOP, BOT = 1.75, -1.75                   # box top / bottom
LINE_Y = 2.35                            # the USER audio line
CODE_Y = -2.55                           # bottom band: code refs


def tracker(active=None):
    return _tracker(active).shift(DOWN * 0.24)


def box(cx, color, tag, name, fill=0.06):
    fr = RoundedRectangle(width=BOX_W, height=TOP - BOT, corner_radius=0.14, stroke_color=color,
                          stroke_width=2.5).set_fill(color, fill).move_to([cx, (TOP + BOT) / 2, 0])
    head = VGroup(sans(tag.upper(), 20, color), mono(name, 22)).arrange(RIGHT, buff=0.2)
    head.next_to(fr.get_corner(UL), DR, buff=0.14)
    g = VGroup(fr, head)
    g.frame, g.head = fr, head
    return g


def hop(n, at):
    c = Circle(radius=0.24, stroke_color=LINE_C, stroke_width=3).set_fill(LINE_C, 0.85)
    t = sans(str(n), 24, S.BG).move_to(c)
    return VGroup(c, t).move_to(at)


def red_bin(at, label="bin"):
    body = Polygon([-0.45, 0.28, 0], [0.45, 0.28, 0], [0.34, -0.28, 0], [-0.34, -0.28, 0],
                   stroke_color=ERR_C, stroke_width=3).set_fill(ERR_C, 0.15)
    rim = Line([-0.52, 0.28, 0], [0.52, 0.28, 0], color=ERR_C, stroke_width=4)
    g = VGroup(body, rim, sans(label.upper(), 20, ERR_C).next_to(body, DOWN, buff=0.06))
    return g.move_to(at)


def bar(width, color, label, y, x0):
    track = Rectangle(width=width, height=0.26, stroke_color=S.GREY_DARK, stroke_width=2).move_to(
        [x0 + width / 2, y, 0])
    fill = Rectangle(width=0.01, height=0.26, stroke_width=0).set_fill(color, 0.85)
    fill.move_to(track.get_left(), aligned_edge=LEFT)
    lab = sans(label.upper(), 20, color).next_to(track, UP, buff=0.08).align_to(track, LEFT)
    g = VGroup(track, fill, lab)
    g.track, g.fill, g.lab = track, fill, lab
    return g


def fill_to(b, frac):
    """Animation target: bar `b` filled to `frac` of its track."""
    w = max(0.01, b.track.width * frac)
    new = Rectangle(width=w, height=0.26, stroke_width=0).set_fill(b.fill.get_fill_color(), 0.85)
    new.move_to(b.track.get_left(), aligned_edge=LEFT)
    return b.fill.animate.become(new)


def code_band(*items):
    g = VGroup(*items).arrange(RIGHT, buff=0.35)
    if g.width > 12.6:
        g.scale_to_fit_width(12.6)
    return g.move_to([0, CODE_Y, 0])


class BargeIn(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def swap_code(self, new, run_time=0.5):
        old = getattr(self, "code", None)
        anims = [FadeIn(new, shift=UP * 0.1)]
        if old is not None:
            anims.insert(0, FadeOut(old))
        self.play(*anims, run_time=run_time)
        self.code = new

    def construct(self):
        self.code = None
        trk = tracker("VoiceSession")

        # 0 ---------------------------------------------------------------- a full lower belt
        with self.voiceover(SAY[0]) as vo:
            br = box(BX, S.WHITE, "browser", "app.js", fill=0.03)
            wb = box(WX, WEB_C, "container", "web")
            nv = box(NX, NOVA_C, "AWS", "Nova 2.5 Sonic")
            self.play(FadeIn(trk), *[FadeIn(b) for b in (br, wb, nv)], run_time=1.0)

            # Nova: generating vs playing
            gen = bar(3.0, NOVA_C, "generating", 0.3, NX - 1.6)
            ply = bar(3.0, CRATE_C, "playing", -0.65, NX - 1.6)
            self.play(FadeIn(gen), FadeIn(ply), run_time=0.5)

            # web: the brain's flag + the audio_queue
            flag = chip("barge_in = False", LIB_C, size=20, fill=0.1).move_to([WX, 0.45, 0])
            qbox = Rectangle(width=2.35, height=0.5, stroke_color=WEB_C, stroke_width=2).move_to([WX - 0.55, -0.6, 0])
            qlab = mono("audio_queue", 20, WEB_C).next_to(qbox, DOWN, buff=0.08)
            self.play(FadeIn(flag), Create(qbox), FadeIn(qlab), run_time=0.6)

            # browser: the AudioContext clock ruler
            ry = -0.35
            ruler = Line([BX - 1.7, ry, 0], [BX + 1.7, ry, 0], color=S.GREY, stroke_width=3)
            rlab = sans("AUDIOCONTEXT CLOCK", 20, S.GREY).next_to(ruler, DOWN, buff=0.12)
            nowx = BX - 1.45
            now = Line([nowx, ry - 0.15, 0], [nowx, ry + 0.6, 0], color=QUESTION_C, stroke_width=4)
            nowl = mono("now", 20, QUESTION_C).next_to(now, UP, buff=0.06)
            orb = Circle(radius=0.26, stroke_color=CRATE_C, stroke_width=3).set_fill(CRATE_C, 0.3)
            orb.move_to([BX + 1.45, 0.35, 0])
            self.play(Create(ruler), FadeIn(rlab), Create(now), FadeIn(nowl), FadeIn(orb), run_time=0.7)

            vo.wait_until("because Nova makes speech")
            # generating races ahead of playing; crates pile into the queue and onto the clock
            self.play(fill_to(gen, 0.85), fill_to(ply, 0.25), run_time=1.6, rate_func=linear)
            fast = sans("FASTER THAN REAL TIME", 20, NOVA_C).move_to([NX, -1.25, 0])
            self.play(FadeIn(fast), run_time=0.4)

            vo.wait_until("By the time you cut in")
            crates = VGroup(*[crate() for _ in range(6)]).arrange(RIGHT, buff=0.06).move_to(qbox)
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 1.2) for c in crates], lag_ratio=0.15), run_time=1.4)
            bufs = VGroup(*[Rectangle(width=0.52, height=0.34, stroke_color=CRATE_C, stroke_width=2)
                            .set_fill(CRATE_C, 0.45) for _ in range(5)]).arrange(RIGHT, buff=0.0)
            bufs.next_to(ruler, UP, buff=0.06).align_to(now, LEFT).shift(RIGHT * 0.22)
            self.play(LaggedStart(*[FadeIn(b, shift=LEFT * 0.4) for b in bufs], lag_ratio=0.2),
                      orb.animate.scale(1.25), run_time=1.4)
            self.play(orb.animate.scale(0.8), run_time=0.4)
            secs = chip("seconds of reply, already made", CRATE_C, size=20, mono_font=False, fill=0.08)
            secs.move_to([WX - 2.2, CODE_Y, 0])
            src = source_tag("notes", "README:457").move_to([0, CODE_Y, 0])
            self.swap_code(code_band(secs, src))

        # 1 ---------------------------------------------------------------- hop 1: you speak over Nova
        with self.voiceover(SAY[1]) as vo:
            h1 = hop(1, [BX - 1.55, LINE_Y + 0.42, 0])
            self.play(FadeIn(h1, scale=0.6), run_time=0.4)
            vo.wait_until("Remember that the user audio")
            user = double_line([BX + BOX_W / 2, LINE_Y, 0], [NX - BOX_W / 2, LINE_Y, 0], LINE_C, width=3)
            ulab = mono("USER audio block · never closed", 20, LINE_C).next_to(user, UP, buff=0.1)
            self.play(Create(user), FadeIn(ulab), run_time=0.8)
            vo.wait_until("It notices you")
            bub = VGroup(RoundedRectangle(width=1.7, height=0.44, corner_radius=0.2, stroke_color=QUESTION_C,
                                          stroke_width=2).set_fill(QUESTION_C, 0.25),
                         serif("“wait, actually…”", 20, S.WHITE))
            bub[1].move_to(bub[0])
            bub.move_to([BX + BOX_W / 2 - 0.2, LINE_Y, 0])
            self.play(FadeIn(bub, scale=0.7), run_time=0.4)
            self.play(bub.animate.move_to([NX - BOX_W / 2 - 0.1, LINE_Y, 0]), run_time=1.2)
            vo.wait_until("and stops generating")
            stop = sans("STOPPED", 20, ERR_C).next_to(gen.track, RIGHT, buff=0.1)
            if stop.get_right()[0] > 6.3:
                stop.next_to(gen.lab, RIGHT, buff=0.25)
            self.play(gen.fill.animate.set_fill(S.GREY), FadeIn(stop), FadeOut(bub), run_time=0.6)

        # 2 ---------------------------------------------------------------- hop 2: Nova says so
        with self.voiceover(SAY[2]) as vo:
            h2 = hop(2, [NX + 1.55, TOP + 0.27, 0])
            self.play(FadeIn(h2, scale=0.6), run_time=0.4)
            vo.wait_until("with an interrupted marker")
            card = note_card('{ "interrupted" : true }', 20)
            card.move_to([NX, 1.05, 0])
            self.play(FadeIn(card, scale=0.8), run_time=0.4)
            self.play(card.animate.move_to([WX, 1.05, 0]), run_time=0.9)
            vo.wait_until("or with a content end")
            alt = note_card("contentEnd · stopReason: INTERRUPTED", 20, NOVA_C)
            orw = sans("OR", 20, S.GREY)
            band = code_band(orw, alt)
            band.move_to([0, CODE_Y, 0])
            self.swap_code(band)
            vo.wait_until("The Nova reader")
            hb = chip("handle_barge_in()", LIB_C, size=20, fill=0.2).move_to([WX, 1.05, 0])
            self.play(ReplacementTransform(card, hb), run_time=0.7)
            refs = mono("config.py:19-20 · nova_sonic/session.py:131-134, 143-146", 20, S.GREY)
            self.swap_code(code_band(refs))

        # 3 ---------------------------------------------------------------- hop 3: the bridge drains
        with self.voiceover(SAY[3]) as vo:
            h3 = hop(3, [WX + 1.55, TOP + 0.27, 0])
            self.play(FadeIn(h3, scale=0.6), run_time=0.4)
            vo.wait_until("The brain sets a flag")
            flag_on = chip("barge_in = True", ERR_C, size=20, fill=0.25).move_to(flag)
            self.play(FadeOut(hb), Transform(flag, flag_on), run_time=0.6)
            vo.wait_until("Within 70 milliseconds")
            ss = sans("stream_speech: ≤ 0.07 s", 20, WEB_C).next_to(qbox, UP, buff=0.12).set_x(WX)
            self.play(FadeIn(ss), run_time=0.4)
            vo.wait_until("tips the whole audio queue")
            bin1 = red_bin([WX + 1.2, -0.68, 0])
            self.play(FadeIn(bin1), run_time=0.3)
            self.play(LaggedStart(*[c.animate.move_to(bin1[0].get_center()).scale(0.4).set_opacity(0)
                                    for c in crates], lag_ratio=0.08), run_time=1.0)
            self.remove(crates)
            vo.wait_until("clears the flag")
            flag_off = chip("barge_in = False", LIB_C, size=20, fill=0.1).move_to(flag)
            self.play(Transform(flag, flag_off), run_time=0.5)
            vo.wait_until("and sends the page")
            note = note_card('{"type":"interrupt"}', 20).move_to([WX, 1.05, 0])
            self.play(FadeIn(note, scale=0.8), run_time=0.3)
            self.play(note.animate.move_to([BX - 0.2, 1.05, 0]), run_time=0.9)
            refs = mono("voice_session.py:104-113 · server.py:250-254 (under the send lock)", 20, S.GREY)
            self.swap_code(code_band(refs))

        # 4 ---------------------------------------------------------------- hop 4: the browser clears
        with self.voiceover(SAY[4]) as vo:
            h4 = hop(4, [BX + 1.55, TOP + 0.27, 0])
            self.play(FadeIn(h4, scale=0.6), run_time=0.4)
            vo.wait_until("clear playback")
            cp = chip("clearPlayback()", S.WHITE, size=20, fill=0.1).move_to(note)
            self.play(ReplacementTransform(note, cp), run_time=0.5)
            bin2 = red_bin([BX + 1.25, -1.2, 0])
            self.play(FadeIn(bin2), run_time=0.3)
            self.play(LaggedStart(*[b.animate.move_to(bin2[0].get_center()).scale(0.4).set_opacity(0)
                                    for b in bufs], lag_ratio=0.08),
                      FadeOut(orb), run_time=1.2)
            self.remove(bufs)
            vo.wait_until("and resets it")
            pa = mono("playbackAt = 0", 20, S.WHITE).next_to(cp, DOWN, buff=0.15).shift(RIGHT * 0.4)
            self.play(FadeIn(pa), run_time=0.4)
            vo.wait_until("so the next reply")
            nb = Rectangle(width=0.52, height=0.34, stroke_color=CRATE_C, stroke_width=2).set_fill(CRATE_C, 0.15)
            nb = DashedVMobject(nb, num_dashes=16)
            nb.next_to(ruler, UP, buff=0.06).align_to(now, LEFT).shift(RIGHT * 0.22)
            lead = mono("+55 ms", 20, CRATE_C).next_to(nb, RIGHT, buff=0.12)
            self.play(Create(nb), FadeIn(lead), run_time=0.6)
            refs = mono("app.js:132, 214 · clearPlayback() stops every scheduled buffer", 20, S.GREY)
            self.swap_code(code_band(refs))

        # 5 ---------------------------------------------------------------- ponder P5
        diagram = [m for m in self.mobjects if m is not trk]
        with self.voiceover(SAY[5]) as vo:
            veil = Rectangle(width=13.2, height=6.5, stroke_width=0).set_fill(S.BG, 0.8).move_to(DOWN * 0.3)
            self.play(FadeIn(veil), run_time=0.5)
        card = pause_and_ponder(self, "On a barge-in, who stops the speech —\nNova or us?", seconds=8)

        # 6 ---------------------------------------------------------------- answer: both
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(card), FadeOut(veil), run_time=0.6)
            both = serif("Both.", 40, QUESTION_C).move_to([WX, 2.35, 0])
            self.play(FadeOut(user), FadeOut(ulab), FadeIn(both), run_time=0.5)
            vo.wait_until("Nova stops making it")
            self.play(Indicate(gen, color=ERR_C, scale_factor=1.06), run_time=0.9)
            vo.wait_until("once in the bridge")
            self.play(Indicate(bin1, color=ERR_C, scale_factor=1.25), run_time=0.8)
            vo.wait_until("and once in the browser")
            self.play(Indicate(bin2, color=ERR_C, scale_factor=1.25), run_time=0.8)
            vo.wait_until("A unit test")
            test = chip("test_barge_in.py::test_interrupted_text_clears_queued_playback", CRATE_C, size=20, fill=0.08)
            self.swap_code(code_band(test))

        # 7 ---------------------------------------------------------------- echo: side card
        with self.voiceover(SAY[7]) as vo:
            self.clear_stage([trk], run_time=0.6)
            self.code = None
            q = serif("Why doesn't the assistant hear itself?", 32, S.WHITE).move_to([0, 2.35, 0])
            self.play(FadeIn(q), run_time=0.5)
            vo.wait_until("In the browser")
            left = VGroup(sans("BROWSER", 20, S.WHITE), mono("echoCancellation: true", 22, CRATE_C),
                          serif("the browser removes the speaker sound", 22, S.GREY)
                          ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            lbg = SurroundingRectangle(left, buff=0.3, corner_radius=0.12, color=S.WHITE, stroke_width=2)
            lc = VGroup(lbg, left).move_to([-3.25, 0.6, 0])
            self.play(FadeIn(lc, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("The laptop command line")
            right = VGroup(sans("LAPTOP CLI", 20, LIB_C), mono("EchoGate()", 22, LIB_C),
                           serif("built only in DuplexAudio (audio.py:162)", 22, S.GREY)
                           ).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            rbg = SurroundingRectangle(right, buff=0.3, corner_radius=0.12, color=LIB_C, stroke_width=2)
            rc = VGroup(rbg, right).move_to([3.25, 0.6, 0])
            self.play(FadeIn(rc, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("and the exercises")
            ex = chip("the k = 0.03 story: exercise 9", S.GREY, size=22, mono_font=False, fill=0.05)
            ex.move_to([0, -1.3, 0])
            tag = inferred("the browser needs no gate").move_to([0, -2.3, 0])
            self.play(FadeIn(ex), FadeIn(tag), run_time=0.6)

        # 8 ---------------------------------------------------------------- quick check q10
        with self.voiceover(SAY[8]) as vo:
            self.clear_stage([trk], run_time=0.5)
            qc = quick_check("You mute the microphone.\nDoes Nova still receive frames?", width=8.0)
            qc.move_to([0, 1.7, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("Probably yes")
            a = answer_card("Probably: silent frames keep flowing.", width=8.0, size=28)
            a.next_to(qc, DOWN, buff=0.35)
            self.play(FadeIn(a, shift=UP * 0.15), run_time=0.5)
            vo.wait_until("A muted track")
            # muted mic -> worklet -> flat crates riding toward Nova
            y = -1.4
            mute = chip("muted track", S.GREY, size=20, mono_font=False, fill=0.05).move_to([-5.2, y, 0])
            wk = chip("worklet", S.WHITE, size=20, fill=0.05).move_to([-2.6, y, 0])
            nova = chip("Nova", NOVA_C, size=20, fill=0.15).move_to([5.4, y, 0])
            l1 = Arrow(mute.get_right(), wk.get_left(), buff=0.1, color=S.GREY, stroke_width=3, tip_length=0.15)
            belt = Line(wk.get_right() + RIGHT * 0.1, nova.get_left() + LEFT * 0.1, color=LINE_C, stroke_width=3)
            self.play(FadeIn(mute), FadeIn(wk), FadeIn(nova), GrowArrow(l1), Create(belt), run_time=0.7)
            flats = VGroup(*[crate(flat=True) for _ in range(5)])
            for i, c in enumerate(flats):
                c.move_to(belt.get_start() + RIGHT * 0.2)
            anims = [Succession(Wait(i * 0.35), c.animate(rate_func=linear).move_to(belt.get_end() + LEFT * 0.25),
                                FadeOut(c, run_time=0.1)) for i, c in enumerate(flats)]
            self.add(flats)
            self.play(*anims, run_time=3.0)
            vo.wait_until("That one is our inference")
            tg = inferred("capture L2b counts them").move_to([0, -2.55, 0])
            self.play(FadeIn(tg), run_time=0.5)
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=0.8)
        self.wait(0.2)
