"""S01 · The microphone that hears one thing (TwoQuestions).

1. Title "One push" + calendar ribbon (cursor 11-26, M4). A schematic Chromium window, the three fake-mic flags
   (conftest.py:49-53), a person + WHITE bubble, the question.wav cassette plugs into the mic.
2. The waveform flows page -> /ws/voice -> bridge -> FakeSession; the transcript prints the YELLOW MLTSS strip;
   the assert (test_user_flows.py:39) and a passed chip.
3. Side by side: every unshared word struck RED, only "New Jersey" survives; MLTSS gloss.
4. Silence in (8,000 silent samples): same strip, passed chip; "Bug?" card.
5. Reveal: FakeSession's byte counter 0 -> 16,000, ears crossed out, SCRIPTED_QUESTION drawer, fake.py panel,
   INFERRED "My moth-".
6. Quick check q1 + answer.
7. Pull back: the real chain around the dashed dummy; journey tracker ("push") and "14 checks".
"""

import random

from manim import *

from explainer import style as S
from explainer.components import person_icon
from explainer.scene import VoiceScene

from common import (CODE_C, LIB_C, NARRATION, NET_C, QUERY_C, BAD_C, MLTSS_GLOSS, QUESTION, WAV_QUESTION,
                    check_chip, date_x, evidence_tag, journey, mono, quick_check, query_strip, sans, serif,
                    speech_bubble, text_panel, chip)

SAY = NARRATION["S01"]


# ------------------------------------------------------------------ local helpers
def mic_icon(color=S.WHITE, h=0.42):
    cap = RoundedRectangle(width=h * 0.45, height=h * 0.7, corner_radius=h * 0.22, stroke_color=color,
                           stroke_width=2.5)
    arc = Arc(radius=h * 0.38, start_angle=PI, angle=PI, stroke_color=color, stroke_width=2.5)
    arc.move_to(cap.get_center() + DOWN * h * 0.18)
    stem = Line(arc.get_bottom(), arc.get_bottom() + DOWN * h * 0.2, color=color, stroke_width=2.5)
    return VGroup(cap, arc, stem)


def cassette(label="question.wav", w=1.7, h=1.05):
    body = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=S.WHITE, stroke_width=2.5)
    win = RoundedRectangle(width=w * 0.6, height=h * 0.32, corner_radius=0.06, stroke_color=S.GREY,
                           stroke_width=1.5).move_to(body).shift(DOWN * h * 0.08)
    reels = VGroup(*[Circle(radius=h * 0.11, stroke_color=S.WHITE, stroke_width=2).move_to(win.get_center() + RIGHT * dx)
                     for dx in (-w * 0.17, w * 0.17)])
    lab = mono(label, 20, S.WHITE).next_to(body, DOWN, buff=0.1)
    return VGroup(body, win, reels, lab)


def wave_bars(n=14, w=1.2, h=0.5, color=S.WHITE, seed=3, flat=False):
    rnd = random.Random(seed)
    bars = VGroup()
    for i in range(n):
        hh = 0.04 if flat else h * (0.25 + 0.75 * abs(rnd.gauss(0, 0.6)) % 1.0)
        bars.add(Rectangle(width=w / n * 0.55, height=hh, stroke_width=0).set_fill(color, 0.9))
    bars.arrange(RIGHT, buff=w / n * 0.45)
    return bars


def chromium(w=5.4, h=3.5):
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.14, stroke_color=S.GREY, stroke_width=2.5)
    bar = RoundedRectangle(width=w, height=0.42, corner_radius=0.12, stroke_width=0).set_fill(S.GREY_DARK, 1)
    bar.align_to(frame, UP)
    dots = VGroup(*[Dot(radius=0.05, color=c) for c in (S.RED, S.GOLD, S.GREEN)]).arrange(RIGHT, buff=0.09)
    dots.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    name = sans("Chromium · 1280 × 800", 20, S.WHITE).move_to(bar)
    page = RoundedRectangle(width=w - 0.5, height=h - 0.85, corner_radius=0.1, stroke_color=CODE_C,
                            stroke_width=2).set_fill(CODE_C, 0.06).next_to(bar, DOWN, buff=0.18)
    plab = sans("PAGE · CareOneX", 20, CODE_C).next_to(page.get_corner(UL), DR, buff=0.12)
    g = VGroup(frame, bar, dots, name, page, plab)
    g.frame, g.page = frame, page
    return g


def word_row(text, size, color, max_chars=40):
    """Words as separate Text mobjects (so each can be struck), wrapped into rows."""
    words, lines, cur = text.split(), [], []
    for w in words:
        if sum(len(x) + 1 for x in cur) + len(w) > max_chars:
            lines.append(cur)
            cur = []
        cur.append(w)
    lines.append(cur)
    rows = VGroup()
    allw = []
    for ln in lines:
        r = serif(" ".join(ln), size, color)
        i = 0
        for w in ln:
            allw.append((w, r[i:i + len(w)]))
            i += len(w)
        rows.add(r)
    rows.arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    rows.words = allw
    return rows


def indent_panel(lines, size=20, **kw):
    """text_panel that keeps leading-space indentation (Text drops leading spaces)."""
    g = text_panel(lines, size=size, **kw)
    cw = mono("M" * 20, size).width / 20
    for ln, row in zip(lines, g.rows):
        n = len(ln) - len(ln.lstrip(" "))
        if n and ln.strip():
            row.shift(RIGHT * n * cw)
    left = g.bg.get_left()[0]
    g.bg.stretch_to_fit_width(g.rows.get_right()[0] - left + 0.25)
    g.bg.align_to([left, 0, 0], LEFT)
    return g


def counter_text(n):
    return mono(f"{int(n):,} bytes", 30, S.WHITE)


class TwoQuestions(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the browser and the recording
        with self.voiceover(SAY[0]) as vo:
            ttl = serif("One push", 60, S.WHITE).move_to(UP * 0.9)
            rib = Line([-5, 0, 0], [5, 0, 0], color=S.GREY_DARK, stroke_width=3).shift(DOWN * 0.5)
            ends = VGroup(mono("09-29", 20, S.GREY).next_to(rib.get_left(), DOWN, buff=0.15),
                          mono("12-01", 20, S.GREY).next_to(rib.get_right(), DOWN, buff=0.15))
            cx = date_x("11-26", -5, 5)
            cur = Triangle(color=QUERY_C, fill_opacity=1).scale(0.12).rotate(PI).move_to([cx, -0.3, 0])
            curl = VGroup(mono("11-26", 20, QUERY_C), chip("M4", S.GREY, size=20)).arrange(RIGHT, buff=0.15)
            curl.next_to(cur, UP, buff=0.12)
            title_g = VGroup(ttl, rib, ends, cur, curl)
            self.play(FadeIn(ttl, shift=UP * 0.2), Create(rib), FadeIn(ends), run_time=1.0)
            self.play(FadeIn(cur, shift=DOWN * 0.2), FadeIn(curl), run_time=0.6)
            self.wait(0.6)
            self.play(FadeOut(title_g), run_time=0.5)

            win = chromium().move_to([-3.2, 0.6, 0])
            mic = mic_icon(S.WHITE).next_to(win.frame, DOWN, buff=0.1).shift(LEFT * 1.2)
            mic_lab = sans("mic", 20, S.GREY).next_to(mic, LEFT, buff=0.12)
            ill = evidence_tag("illustration").next_to(win.frame, UP, buff=0.12).align_to(win.frame, LEFT)
            flags = text_panel(["# tests/system/conftest.py:49-53",
                                "--use-fake-ui-for-media-stream",
                                "--use-fake-device-for-media-stream",
                                "--use-file-for-fake-audio-capture=",
                                "    …/question.wav"], size=20, colors={0: S.GREY})
            flags.move_to([3.4, 1.4, 0])
            code_tag = evidence_tag("code").next_to(flags, DOWN, buff=0.15).align_to(flags, RIGHT)
            self.play(FadeIn(win), FadeIn(ill), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in [flags.bg, *flags.rows]], lag_ratio=0.2),
                      FadeIn(code_tag), run_time=1.6)
            vo.wait_until("plugs a recording")
            cas = cassette().move_to([-3.2, -2.6, 0]).shift(RIGHT * 3)
            self.play(FadeIn(mic), FadeIn(mic_lab), FadeIn(cas, shift=LEFT * 0.4), run_time=0.7)
            plug = Line(cas[0].get_left(), mic.get_bottom() + DOWN * 0.05, color=S.GREY, stroke_width=2.5)
            self.play(cas.animate.next_to(mic, RIGHT, buff=0.6).shift(DOWN * 0.45), run_time=0.8)
            plug = Line(cas[0].get_left(), mic[2].get_end(), color=S.GREY, stroke_width=2.5)
            self.play(Create(plug), Indicate(mic, color=QUERY_C), run_time=0.7)
            meas = VGroup(evidence_tag("measured"), mono("mono · 16-bit · 16 kHz · 5.3 s", 20, S.WHITE)
                          ).arrange(RIGHT, buff=0.15).next_to(cas, RIGHT, buff=0.35).align_to(cas[0], UP)
            self.play(FadeIn(meas), run_time=0.5)
            vo.wait_until("On the recording")
            self.play(FadeOut(VGroup(flags, code_tag)), run_time=0.5)
            who = person_icon(S.WHITE, height=0.75).move_to([0.2, 1.2, 0])
            bub = speech_bubble(WAV_QUESTION, width=4.6, size=24)
            bub.move_to([0, 2.0, 0]).set_x(6.45 - bub.width / 2)
            who.move_to([bub.get_left()[0] + 0.2, bub.get_bottom()[1] - 0.55, 0])
            self.play(FadeIn(who), FadeIn(bub[0]), FadeIn(bub[1]), run_time=0.6)
            self.play(AddTextLetterByLetter(bub.lines[0]), run_time=1.0)
            for ln in bub.lines[1:]:
                self.play(FadeIn(ln), run_time=0.5)
            self.wait(vo.remaining(0.1))

        scene1 = VGroup(win, mic, mic_lab, ill, cas, plug, meas, who, bub)

        # 2 ---------------------------------------------------------------- the waveform travels; MLTSS prints
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(win, mic, mic_lab, ill, plug, meas, who, bub)),
                      cas.animate.move_to([-5.5, 1.75, 0]), run_time=0.8)
            y = 1.6
            page = VGroup(RoundedRectangle(width=2.6, height=1.1, corner_radius=0.12, stroke_color=CODE_C,
                                           stroke_width=2.5).set_fill(CODE_C, 0.08),
                          sans("PAGE", 20, CODE_C), mono("app.js", 22)).move_to([-3.15, y, 0])
            page[1].next_to(page[0].get_top(), DOWN, buff=0.12)
            page[2].next_to(page[1], DOWN, buff=0.1)
            bridge = VGroup(RoundedRectangle(width=2.6, height=1.1, corner_radius=0.12, stroke_color=CODE_C,
                                             stroke_width=2.5).set_fill(CODE_C, 0.08),
                            sans("CONTAINER · web", 20, CODE_C), mono("bridge", 22)).move_to([1.45, y, 0])
            bridge[1].next_to(bridge[0].get_top(), DOWN, buff=0.12)
            bridge[2].next_to(bridge[1], DOWN, buff=0.1)
            fake = VGroup(RoundedRectangle(width=2.5, height=1.1, corner_radius=0.12, stroke_color=LIB_C,
                                           stroke_width=2.5).set_fill(LIB_C, 0.1),
                          sans("LIBRARY · voice", 20, LIB_C), mono("FakeSession", 22)).move_to([5.05, y, 0])
            fake[1].next_to(fake[0].get_top(), DOWN, buff=0.12)
            fake[2].next_to(fake[1], DOWN, buff=0.1)
            l1 = Line(page[0].get_right() + UP * 0.07, bridge[0].get_left() + UP * 0.07, color=NET_C, stroke_width=3)
            l2 = Line(page[0].get_right() + DOWN * 0.07, bridge[0].get_left() + DOWN * 0.07, color=NET_C,
                      stroke_width=3)
            ws = mono("/ws/voice", 20, NET_C).next_to(VGroup(l1, l2), UP, buff=0.12)
            a3 = Arrow(bridge[0].get_right(), fake[0].get_left(), buff=0.05, color=S.GREY, stroke_width=3,
                       max_tip_length_to_length_ratio=0.2)
            feed = Arrow(cas[0].get_right(), page[0].get_left(), buff=0.1, color=S.GREY, stroke_width=3,
                         max_tip_length_to_length_ratio=0.2)
            self.play(FadeIn(page), Create(feed), run_time=0.6)
            self.play(Create(l1), Create(l2), FadeIn(ws), FadeIn(bridge), run_time=0.8)
            self.play(GrowArrow(a3), FadeIn(fake), run_time=0.6)
            # waveform packets travel along the chain
            path_pts = [cas[0].get_right(), page[0].get_center(), bridge[0].get_center(), fake[0].get_center()]
            packets = [wave_bars(8, 0.6, 0.38, S.WHITE, seed=i) for i in range(7)]
            anims = []
            for p in packets:
                p.move_to(path_pts[0])
                path = VMobject().set_points_as_corners(path_pts)
                anims.append(Succession(FadeIn(p, run_time=0.1),
                                        MoveAlongPath(p, path, run_time=2.2, rate_func=linear),
                                        FadeOut(p, scale=0.3, run_time=0.25)))
            self.play(LaggedStart(*anims, lag_ratio=0.18), run_time=3.6)
            vo.wait_until("A moment later")
            slot = VGroup(sans("TRANSCRIPT (on the page)", 20, S.GREY),
                          ).move_to([-1.0, -0.1, 0])
            strip = query_strip(QUESTION, 24).next_to(slot, DOWN, buff=0.15)
            slot.align_to(strip, LEFT)
            slink = DashedLine(page[0].get_bottom(), [page[0].get_x(), slot.get_top()[1] + 0.08, 0], color=S.GREY,
                               stroke_width=2)
            slot.next_to(slink, DOWN, buff=0.08)
            strip.next_to(slot, DOWN, buff=0.15).align_to(slot, LEFT)
            if strip.get_right()[0] > 6.5:
                strip.shift(LEFT * (strip.get_right()[0] - 6.5))
            self.play(Create(slink), FadeIn(slot), run_time=0.5)
            self.play(FadeIn(strip, shift=DOWN * 0.15), run_time=0.8)
            vo.wait_until("The test checks")
            asrt = text_panel(["# tests/system/test_user_flows.py:39",
                               "expect(messages.first).to_contain_text(",
                               '    "What is the income limit for MLTSS in New Jersey?")'],
                              size=20, colors={0: S.GREY})
            asrt.next_to(strip, DOWN, buff=0.3).set_x(0)
            self.play(FadeIn(asrt, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("and it passes")
            ok = check_chip("test_a_voice_call_end_to_end · passed", "passed", size=20)
            ok.next_to(asrt, DOWN, buff=0.2)
            self.play(FadeIn(ok, scale=1.2), run_time=0.6)
            self.wait(vo.remaining(0.1))

        chain = VGroup(page, bridge, fake, l1, l2, ws, a3, feed, slink, slot)

        # 3 ---------------------------------------------------------------- side by side: two shared words
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(chain, cas, asrt, ok)), strip.animate.move_to([0, 3.0, 0]), run_time=0.8)
            top = word_row(WAV_QUESTION, 34, S.WHITE, max_chars=44)
            box = RoundedRectangle(width=top.width + 0.6, height=top.height + 0.5, corner_radius=0.25,
                                   stroke_color=S.WHITE, stroke_width=2)
            top_g = VGroup(box, top)
            box.move_to(top)
            top_g.move_to([0, 1.1, 0])
            low = word_row(QUESTION, 34, S.BG, max_chars=60)
            lbg = RoundedRectangle(width=low.width + 0.5, height=low.height + 0.3, corner_radius=0.1,
                                   stroke_width=0).set_fill(QUERY_C, 1)
            lbg.move_to(low)
            low_g = VGroup(lbg, low).move_to([0, -0.9, 0])
            self.play(FadeIn(top_g), ReplacementTransform(strip, low_g), run_time=0.9)
            vo.wait_until("They share two words")
            keep = {"new", "jersey"}
            strikes, keepers = VGroup(), VGroup()
            for w, m in top.words + low.words:
                if w.strip("?.,").lower() in keep:
                    keepers.add(m)
                else:
                    strikes.add(Line(m.get_left() + LEFT * 0.03, m.get_right() + RIGHT * 0.03, color=BAD_C,
                                     stroke_width=3).move_to(m))
            self.play(LaggedStart(*[Create(s) for s in strikes], lag_ratio=0.05), run_time=1.6)
            dims = [m for w, m in top.words if w.strip("?.,").lower() not in keep]
            self.play(*[m.animate.set_opacity(0.35) for m in dims],
                      *[Indicate(m, color=S.WHITE, scale_factor=1.12) for m in keepers[:2]], run_time=0.8)
            hl = VGroup(*[Underline(VGroup(*keepers[i:i + 2]), color=S.WHITE, stroke_width=3, buff=0.08)
                          for i in (0, 2)])
            self.play(Create(hl), run_time=0.6)
            vo.wait_until("MLTSS is")
            gl = serif(MLTSS_GLOSS, 28, S.GREY).move_to([0, -2.3, 0])
            self.play(FadeIn(gl, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("so this is not")
            nope = serif("not a paraphrase", 30, BAD_C).next_to(gl, DOWN, buff=0.3)
            self.play(FadeIn(nope), run_time=0.5)
            self.wait(vo.remaining(0.1))

        # 4 ---------------------------------------------------------------- silence in
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(top_g, strikes, hl, gl, nope, low_g)), run_time=0.6)
            vbox = VGroup(RoundedRectangle(width=2.8, height=1.1, corner_radius=0.12, stroke_color=LIB_C,
                                           stroke_width=2.5).set_fill(LIB_C, 0.1),
                          sans("voice · mock mode", 20, LIB_C), mono("FakeSession", 22)).move_to([0.6, 1.6, 0])
            vbox[1].next_to(vbox[0].get_top(), DOWN, buff=0.12)
            vbox[2].next_to(vbox[1], DOWN, buff=0.1)
            rec = VGroup(wave_bars(16, 2.2, 0.6, S.WHITE, seed=7), sans("the recording (Medicaid)", 20, S.WHITE))
            rec.arrange(DOWN, buff=0.12).move_to([-4.4, 1.6, 0])
            sil = VGroup(wave_bars(16, 2.2, 0.6, S.GREY, flat=True), sans("silence", 20, S.GREY))
            sil.arrange(DOWN, buff=0.12).move_to(rec)
            silsrc = VGroup(mono("8,000 silent samples", 20, S.WHITE), mono("test_bridge_to_retrieve.py:55", 20, S.GREY)
                            ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            silsrc.next_to(sil, DOWN, buff=0.3).align_to(sil, LEFT).shift(LEFT * 0.5)
            ar = Arrow(rec.get_right(), vbox[0].get_left(), color=S.GREY, buff=0.15, stroke_width=3)
            out = query_strip(QUESTION, 22).move_to([0, -0.6, 0])
            self.play(FadeIn(vbox), FadeIn(rec), GrowArrow(ar), run_time=0.7)
            vo.wait_until("Now feed it silence")
            self.play(FadeOut(rec, shift=UP * 0.4), FadeIn(sil, shift=UP * 0.4), run_time=0.8)
            vo.wait_until("One of our integration tests")
            self.play(FadeIn(silsrc), run_time=0.5)
            flat_p = wave_bars(8, 0.6, 0.3, S.GREY, flat=True).move_to(sil[0])
            self.play(flat_p.animate.move_to(vbox), run_time=0.9)
            self.remove(flat_p)
            vo.wait_until("the very same MLTSS")
            ar2 = Arrow(vbox[0].get_bottom(), out.get_top(), color=S.GREY, buff=0.08, stroke_width=3)
            ok2 = check_chip("passed", "passed", size=20).next_to(out, RIGHT, buff=0.25)
            if ok2.get_right()[0] > 6.5:
                ok2.next_to(out, DOWN, buff=0.2)
            self.play(GrowArrow(ar2), FadeIn(out, shift=DOWN * 0.2), run_time=0.7)
            self.play(FadeIn(ok2, scale=1.2), run_time=0.4)
            vo.wait_until("Medicaid in, or silence in")
            card = VGroup(serif("Medicaid in — or silence in.", 30, S.WHITE),
                          serif("Same MLTSS out. Green.", 30, S.WHITE),
                          serif("Bug?", 36, BAD_C)).arrange(DOWN, buff=0.12)
            cbg = RoundedRectangle(width=card.width + 0.8, height=card.height + 0.5, corner_radius=0.16,
                                   stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 0.97)
            cg = VGroup(cbg, card)
            cbg.move_to(card)
            cg.move_to([0, -2.35, 0])
            self.play(FadeIn(cg, scale=0.95), run_time=0.6)
            self.wait(vo.remaining(0.1))

        # 5 ---------------------------------------------------------------- the reveal: the counter
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(vbox, sil, silsrc, ar, ar2, ok2, cg)),
                      out.animate.set_opacity(0), run_time=0.6)
            self.remove(out)
            dbox = RoundedRectangle(width=5.4, height=4.2, corner_radius=0.16, stroke_color=LIB_C,
                                    stroke_width=2.5).set_fill(LIB_C, 0.06).move_to([-3.75, 0.45, 0])
            dlab = VGroup(sans("LIBRARY · voice · mock mode", 20, LIB_C), mono("FakeSession", 26)
                          ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            dlab.next_to(dbox.get_corner(UL), DR, buff=0.2)
            dummy = sans("a ventriloquist's dummy", 22, S.GREY).next_to(dbox, UP, buff=0.12).align_to(dbox, LEFT)
            vo.wait_until("No, it is a design")
            self.play(FadeIn(dbox), FadeIn(dlab), run_time=0.7)
            vo.wait_until("a ventriloquist")
            self.play(FadeIn(dummy), run_time=0.5)
            # ears icon, crossed out
            ear = VGroup(Arc(radius=0.28, start_angle=-PI * 0.6, angle=PI * 1.5, stroke_color=S.GREY, stroke_width=3),
                         Arc(radius=0.13, start_angle=-PI * 0.4, angle=PI * 1.2, stroke_color=S.GREY, stroke_width=2.5))
            ear.next_to(dbox.get_corner(UR), DL, buff=0.3)
            ear_x = Line(ear.get_corner(UL) + UL * 0.06, ear.get_corner(DR) + DR * 0.06, color=BAD_C, stroke_width=4)
            ear_lab = sans("ears", 20, S.GREY).next_to(ear, DOWN, buff=0.08)
            # the counter
            tracker = ValueTracker(0)
            cnt = always_redraw(lambda: counter_text(tracker.get_value()).move_to(dbox.get_center() + UP * 0.25))
            cnt_bg = RoundedRectangle(width=3.6, height=0.7, corner_radius=0.1, stroke_color=S.GREY,
                                      stroke_width=1.5).move_to(dbox.get_center() + UP * 0.25)
            math_l = mono("16,000 Hz × 2 bytes × 0.5 s", 20, S.GREY).next_to(cnt_bg, DOWN, buff=0.15)
            drawer = VGroup(Rectangle(width=4.0, height=0.55, stroke_color=S.GREY, stroke_width=2),
                            mono("SCRIPTED_QUESTION", 20, S.GREY))
            drawer[1].move_to(drawer[0])
            drawer.next_to(dbox.get_bottom(), UP, buff=0.2)
            # code panel on the right
            code = indent_panel(["# providers/fake.py:19-20",
                                 "TRIGGER_BYTES = SAMPLE_RATE * 2 // 2",
                                 'SCRIPTED_QUESTION = "What is the …"',
                                 "",
                                 "# :51-54",
                                 "async def send_audio(self, pcm_bytes):",
                                 "    self._heard += len(pcm_bytes)",
                                 "    if (self._turn is None and",
                                 "        self._heard >= TRIGGER_BYTES):",
                                 "        … self._scripted_turn()"],
                                size=20, colors={0: S.GREY, 4: S.GREY})
            code.move_to([2.75, 0.55, 0])
            if code.get_right()[0] > 6.55:
                code.shift(LEFT * (code.get_right()[0] - 6.55))
            vo.wait_until("It counts")
            self.play(FadeIn(cnt_bg), FadeIn(cnt), FadeIn(math_l), FadeIn(drawer), FadeIn(code), run_time=0.7)
            # waveform swallowed while the counter climbs
            pk = [wave_bars(8, 0.6, 0.35, S.WHITE, seed=20 + i).move_to([-6.2, 0.65, 0]) for i in range(6)]
            swallow = [Succession(FadeIn(p, run_time=0.1), p.animate(run_time=0.9, rate_func=linear)
                                  .move_to(cnt_bg.get_left() + RIGHT * 0.1).scale(0.2).set_opacity(0))
                       for p in pk]
            self.play(LaggedStart(*swallow, lag_ratio=0.25),
                      tracker.animate(rate_func=linear).set_value(16000), run_time=2.6)
            self.play(Flash(cnt_bg, color=QUERY_C, line_length=0.3), cnt_bg.animate.set_stroke(QUERY_C, 3),
                      run_time=0.6)
            circ = SurroundingRectangle(code.rows[1], color=QUERY_C, buff=0.06, corner_radius=0.08)
            self.play(Create(circ), run_time=0.5)
            vo.wait_until("and then reads")
            st = VGroup(serif("What is the income limit", 24, S.BG), serif("for MLTSS in New Jersey?", 24, S.BG)
                        ).arrange(DOWN, buff=0.06)
            sbg = RoundedRectangle(width=st.width + 0.4, height=st.height + 0.25, corner_radius=0.1,
                                   stroke_width=0).set_fill(QUERY_C, 1).move_to(st)
            scard = VGroup(sbg, st).next_to(dbox, DOWN, buff=0.12)
            self.play(FadeIn(scard, shift=DOWN * 0.8), drawer[0].animate.set_stroke(QUERY_C), run_time=0.9)
            vo.wait_until("It never listens")
            self.play(FadeIn(ear), FadeIn(ear_lab), run_time=0.4)
            self.play(Create(ear_x), run_time=0.5)
            vo.wait_until("Roughly the first")
            inf = VGroup(evidence_tag("inferred"),
                         serif("≈ first half-second — “My moth—” — then the script", 24, S.PURPLE)
                         ).arrange(RIGHT, buff=0.15)
            inf.move_to([0, -3.05, 0])
            self.play(FadeOut(scard), FadeIn(inf, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining(0.1))

        reveal = VGroup(dbox, dlab, dummy, ear, ear_x, ear_lab, cnt_bg, math_l, drawer, code, circ, inf)

        # 6 ---------------------------------------------------------------- quick check
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(reveal), FadeOut(cnt), run_time=0.6)
            qc = quick_check("So what would make the page print\na different question?", size=32).move_to(UP * 0.9)
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Only editing")
            ans = VGroup(serif("only editing", 30, S.WHITE), mono("SCRIPTED_QUESTION", 28, QUERY_C),
                         serif("in", 30, S.WHITE), mono("fake.py", 28, S.WHITE)).arrange(RIGHT, buff=0.18)
            ans.next_to(qc, DOWN, buff=0.5)
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("No recording")
            nr = serif("no recording ever could", 28, BAD_C).next_to(ans, DOWN, buff=0.3)
            self.play(FadeIn(nr), run_time=0.5)
            self.wait(vo.remaining(0.1))

        # 7 ---------------------------------------------------------------- the real chain around the dummy
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(qc, ans, nr)), run_time=0.5)

            def node(tag, name, color, dashed=False, w=2.6):
                r = RoundedRectangle(width=w, height=1.0, corner_radius=0.12, stroke_color=color, stroke_width=2.5)
                r.set_fill(color, 0.08)
                frame = DashedVMobject(r, num_dashes=40) if dashed else r
                t = VGroup(sans(tag, 20, color), mono(name, 20, S.WHITE)).arrange(DOWN, buff=0.08)
                t.move_to(r)
                g = VGroup(frame, t)
                g.r = r
                return g

            row1 = [node("PAGE", "Chromium page", CODE_C), node("PAGE", "mic code", CODE_C),
                    node("WEBSOCKET", "/ws/voice", NET_C), node("CONTAINER · web", "bridge", CODE_C)]
            row2 = [node("FAKE", "FakeSession", LIB_C, dashed=True), node("REAL", "tool call", CODE_C),
                    node("HTTP", "POST /retrieve", NET_C), node("CONTAINER", "retrieve", CODE_C)]
            r1 = VGroup(*row1).arrange(RIGHT, buff=0.55).move_to([0, 1.1, 0])
            r2 = VGroup(*row2[::-1]).arrange(RIGHT, buff=0.55).move_to([0, -0.9, 0])
            arrows = VGroup()
            seq = row1 + row2
            for a, b in zip(seq[:-1], seq[1:]):
                p0, p1 = self._edge(a[0], b[0])
                arrows.add(Arrow(p0, p1, buff=0.0, color=S.GREY, stroke_width=2.5, tip_length=0.16,
                                 max_tip_length_to_length_ratio=0.5))
            dummy_lab = sans("the dummy", 20, LIB_C).next_to(row2[0], DOWN, buff=0.12)
            vo.wait_until("Everything around")
            self.play(FadeIn(row2[0]), FadeIn(dummy_lab), run_time=0.5)
            others = row1 + row2[1:]
            self.play(LaggedStart(*[FadeIn(n) for n in others], lag_ratio=0.15),
                      LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.15), run_time=3.0)
            real = VGroup(*[n for n in others])
            self.play(*[n[0].animate.set_stroke(width=4) for n in others], run_time=0.5)
            self.play(*[n[0].animate.set_stroke(width=2.5) for n in others], run_time=0.5)
            vo.wait_until("By the end")
            jt = journey("push", y=3.3, size=20)
            n14 = chip("14 checks", S.GREY, size=22).move_to([0, -2.6, 0])
            self.play(FadeIn(jt, shift=DOWN * 0.2), run_time=0.8)
            vo.wait_until("fourteen")
            self.play(FadeIn(n14, scale=1.2), run_time=0.5)
            vo.wait_until("why there is no AWS")
            noaws = serif("no AWS anywhere", 26, S.GREY).next_to(n14, LEFT, buff=0.6)
            green = serif("what green can promise", 26, S.GREY).next_to(n14, RIGHT, buff=0.6)
            self.play(FadeIn(noaws), run_time=0.5)
            vo.wait_until("what green")
            self.play(FadeIn(green), run_time=0.5)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(VGroup(real, row2[0], dummy_lab, arrows, jt, n14, noaws, green)), run_time=0.8)

    @staticmethod
    def _edge(a, b):
        """Start/end points between two boxes: side to side in a row, bottom to top between rows."""
        ca, cb = a.get_center(), b.get_center()
        if abs(ca[1] - cb[1]) < 0.3:
            if cb[0] > ca[0]:
                return a.get_right() + RIGHT * 0.05, b.get_left() + LEFT * 0.05
            return a.get_left() + LEFT * 0.05, b.get_right() + RIGHT * 0.05
        return a.get_bottom() + DOWN * 0.05, b.get_top() + UP * 0.05
