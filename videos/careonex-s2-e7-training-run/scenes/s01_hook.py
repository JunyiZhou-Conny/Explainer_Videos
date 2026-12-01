"""S01 · 319 seconds, 44 of them learning (the hook).

0  Black frame. A GOLD stopwatch counts 0 -> 319 s, a GOLD price tag counts $0.000 -> $0.065, the arithmetic and
   the instance line under it; the calendar ribbon (cursor 11-12) and the stamp "M3 · objective 1".
1  The V-N TrainingTimeline draws left to right (Pending hatched/free/INFERRED, Starting + Downloading ORANGE with
   "boot · pull 9.9 GB", Training BLUE, Uploading GREEN). The stopwatch restarts only when Pending ends.
2  A bright sliver inside Training: "3 passes over the data · 44 s", the dim remainder "baselines, test scoring,
   saving · 42 s". The YELLOW question card.
3  The card shrinks; the journey tracker draws and a PINK token walks the eight hops; the ribbon shows its four dates.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BILLED_S, COST, EPOCHS_S, INSTANCE_SPEC, MONEY_C, NARRATION, PRICE_H, QUESTION_C, RIBBON_MARKS,
                    TRACK, ARROW_C, chip, evidence_tag, inferred, milestone_stamp, mono, price_tag, ribbon, sans,
                    serif, stopwatch, tracker, training_timeline)

SAY = NARRATION["S01"]
HOUR_RATE = PRICE_H
TL_SHIFT = 0.7


def watch_group(radius: float = 0.75, size: float = 40):
    """Stopwatch whose readout and hand follow a ValueTracker of seconds."""
    sw = stopwatch(radius=radius, label="0 s", size=size)
    secs = ValueTracker(0)

    def upd_hand(m):
        c = sw.ring.get_center()
        r = sw.ring.width / 2 * 0.8
        ang = PI / 2 - TAU * (secs.get_value() % 60) / 60
        m.put_start_and_end_on(c, c + r * np.array([np.cos(ang), np.sin(ang), 0.0]))

    sw.hand.add_updater(upd_hand)
    ro = sw.readout

    def upd_ro(m):
        new = mono(f"{int(round(secs.get_value()))} s", size, MONEY_C)
        new.move_to(m, aligned_edge=LEFT)
        m.become(new)

    ro.add_updater(upd_ro)
    sw.secs = secs
    return sw


def price_group(size: float = 36):
    dollars = ValueTracker(0)
    tag = price_tag("$0.000", size=size)

    def upd(m):
        new = price_tag(f"${dollars.get_value():.3f}", size=size)
        new.move_to(m, aligned_edge=LEFT)
        m.become(new)

    tag.add_updater(upd)
    tag.dollars = dollars
    return tag


def two_row_tracker(size: float = 20) -> VGroup:
    """The 8-hop journey strip in two rows of four (one row does not fit at >= 20 pt)."""
    chips = [chip(n, S.GREY_DARK, size=size, fill=0.06) for n in TRACK]
    r1 = VGroup(*chips[:4]).arrange(RIGHT, buff=0.3)
    r2 = VGroup(*chips[4:]).arrange(RIGHT, buff=0.3)
    r1.move_to([0, 3.22, 0])
    r2.move_to([0, 2.55, 0])
    arrows = []
    for a, b in list(zip(chips[:4], chips[1:4])) + list(zip(chips[4:], chips[5:])):
        arrows.append(Arrow(a.get_right(), b.get_left(), buff=0.03, color=S.GREY, stroke_width=2,
                            tip_length=0.12, max_tip_length_to_length_ratio=0.5))
    a4, b5 = chips[3], chips[4]
    bend = VMobject(color=S.GREY, stroke_width=2).set_points_as_corners(
        [a4.get_right() + RIGHT * 0.05, [r1.get_right()[0] + 0.25, a4.get_y(), 0],
         [r1.get_right()[0] + 0.25, 2.9, 0], [b5.get_left()[0] - 0.25, 2.9, 0],
         [b5.get_left()[0] - 0.25, b5.get_y(), 0], b5.get_left() + LEFT * 0.05])
    arrows.append(bend)
    g = VGroup(*chips, *arrows)
    g.stops, g.arrows = chips, arrows
    return g


class TrainingTimelineHook(VoiceScene):
    def construct(self):
        # 0 ------------------------------------------------------------- the bill
        with self.voiceover(SAY[0]) as vo:
            sw = watch_group()
            sw.move_to([-2.4, 1.6, 0])
            tag = price_group()
            tag.move_to([3.0, 1.6, 0])
            rib = ribbon(y=-3.0, cursor="11-12", size=20)
            date_lab = sans("12 Nov 2026 · just after 00:09 UTC", 22, S.GREY).next_to(rib.cursor, UP, buff=0.12)
            date_lab.shift(LEFT * 1.0)
            self.play(Create(rib), run_time=1.0)
            self.play(FadeIn(rib.cursor, shift=DOWN * 0.2), FadeIn(date_lab), run_time=0.6)
            vo.wait_until("our team rented one GPU")
            spec = mono("one ml.g4dn.xlarge · " + INSTANCE_SPEC, 22, S.GREY).move_to([0, -0.3, 0])
            self.play(FadeIn(sw), FadeIn(spec, shift=UP * 0.1), run_time=0.8)
            vo.wait_until("The bill came back")
            self.play(sw.secs.animate.set_value(BILLED_S), run_time=3.2, rate_func=rate_functions.ease_out_cubic)
            vo.wait_until("At about seventy-four cents")
            self.play(FadeIn(tag), run_time=0.4)
            self.play(tag.dollars.animate.set_value(COST), run_time=2.0, rate_func=rate_functions.ease_out_cubic)
            arith = mono(f"319 × ${HOUR_RATE:.3f} / 3600 = ${COST:.4f}", 28, MONEY_C).move_to([0, 0.35, 0])
            meas = evidence_tag("measured").next_to(arith, RIGHT, buff=0.3)
            notes = evidence_tag("notes", "training-run.md").move_to([-3.9, -1.4, 0])
            stmp = milestone_stamp().move_to([3.8, -1.4, 0])
            self.play(FadeIn(arith, shift=UP * 0.1), FadeIn(meas), run_time=0.8)
            self.play(FadeIn(notes), FadeIn(stmp, scale=1.4), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ------------------------------------------------------------- the timeline draws itself
        with self.voiceover(SAY[1]) as vo:
            sw2 = watch_group(radius=0.5, size=32)
            sw2.move_to([-3.4, 2.5, 0])
            tag2 = price_group(size=30)
            tag2.move_to([3.6, 2.5, 0])
            self.play(FadeOut(VGroup(arith, meas, notes, stmp, spec, rib, date_lab)), FadeOut(sw), FadeOut(tag),
                      run_time=0.8)
            sw, tag = sw2, tag2
            starts = sans("meter starts when Pending ends", 20, S.GREY).next_to(sw, DOWN, buff=0.12)
            self.play(FadeIn(sw), FadeIn(tag), FadeIn(starts), run_time=0.6)
            tl = training_timeline(width=10.4, y=0.2, size=22)
            tl.shift(LEFT * TL_SHIFT)
            pend, start, train, upl = tl.segs
            lab_pend, lab_start, lab_train = tl.labels
            self.play(Create(tl.axis), FadeIn(tl.ticks[0]), FadeIn(tl.ticks[3]), run_time=0.8)
            utc = sans("UTC, 12 Nov", 20, S.GREY).next_to(tl.ticks[3], DOWN, buff=0.1)
            self.play(FadeIn(utc), run_time=0.3)
            vo.wait_until("First, three and a half minutes")
            self.play(GrowFromEdge(pend, LEFT), FadeIn(lab_pend), run_time=1.6, rate_func=linear)
            free = serif("waiting for a free machine · free", 22, S.GREY)
            free.next_to(tl.ticks, DOWN, buff=0.35).align_to(pend, LEFT)
            inf = inferred("A4 · billing window").next_to(free, DOWN, buff=0.15).align_to(free, LEFT)
            self.play(FadeIn(free), FadeIn(inf), FadeIn(tl.ticks[1]), run_time=0.7)
            vo.wait_until("Then almost four minutes")
            sub = mono("boot · pull 9.9 GB", 20, S.WHITE).move_to(start.get_center())
            self.play(GrowFromEdge(start, LEFT), FadeIn(lab_start), sw.secs.animate.set_value(223),
                      tag.dollars.animate.set_value(223 * PRICE_H / 3600), run_time=2.4, rate_func=linear)
            self.play(FadeIn(sub), FadeIn(tl.ticks[2]), run_time=0.5)
            vo.wait_until("Then about a minute and a half")
            self.play(GrowFromEdge(train, LEFT), FadeIn(lab_train), sw.secs.animate.set_value(313),
                      tag.dollars.animate.set_value(313 * PRICE_H / 3600), run_time=1.4, rate_func=linear)
            vo.wait_until("and a few seconds of uploading")
            up_lab = sans("Uploading", 22, S.GREEN).next_to(upl, RIGHT, buff=0.15)
            self.play(GrowFromEdge(upl, LEFT), FadeIn(up_lab), sw.secs.animate.set_value(BILLED_S),
                      tag.dollars.animate.set_value(COST), run_time=0.8, rate_func=linear)
            billed = Brace(VGroup(start, train, upl), UP, color=MONEY_C, buff=0.55)
            billed_t = sans("billed: 319 s", 22, MONEY_C).next_to(billed, UP, buff=0.08)
            self.play(GrowFromCenter(billed), FadeIn(billed_t), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ------------------------------------------------------------- 44 seconds of learning
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(free, inf, billed, billed_t)), run_time=0.5)
            sl = tl.sliver(offset_s=20, seconds=EPOCHS_S).shift(LEFT * TL_SHIFT)
            self.play(train.animate.set_fill(opacity=0.25), run_time=0.4)
            vo.wait_until("three passes over the training data")
            self.play(GrowFromEdge(sl, LEFT), run_time=1.4, rate_func=linear)
            sl_lab = VGroup(sans("3 passes over the data · 44 s", 22, S.WHITE),
                            serif("the only learning", 20, S.GREY)).arrange(DOWN, buff=0.06)
            sl_lab.move_to([tl.x("00:17:02") - TL_SHIFT + 0.4, -1.35, 0])
            sl_line = Line(sl.get_bottom(), sl_lab.get_top() + UP * 0.05, color=S.WHITE, stroke_width=2)
            rest = serif("baselines, test scoring, saving · 42 s", 20, S.GREY)
            rest.next_to(sl_lab, DOWN, buff=0.2).align_to(sl_lab, RIGHT)
            self.play(FadeOut(tl.ticks[2]), FadeOut(tl.ticks[3]), FadeOut(utc), run_time=0.3)
            self.play(Create(sl_line), FadeIn(sl_lab), run_time=0.7)
            self.play(FadeIn(rest), run_time=0.5)
            vo.wait_until("We paid for three hundred")
            card_t = serif("We paid for 319 seconds of a GPU.\nThe model learned for 44 of them.\nWhat were we paying for?",
                           34, S.WHITE)
            card_bg = RoundedRectangle(width=card_t.width + 0.6, height=card_t.height + 0.45, corner_radius=0.15,
                                       stroke_color=QUESTION_C, stroke_width=3).set_fill(S.BG, 0.96)
            card = VGroup(card_bg, card_t)
            card_t.move_to(card_bg)
            card.move_to([0, 2.15, 0])
            self.play(FadeOut(sw), FadeOut(tag), FadeOut(starts), run_time=0.5)
            self.play(FadeIn(card, scale=0.95), run_time=0.8)
            vo.wait_until("So what were we paying for")
            self.play(Indicate(card_t, color=QUESTION_C, scale_factor=1.05), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ------------------------------------------------------------- the journey
        with self.voiceover(SAY[3]) as vo:
            rest_all = VGroup(tl, sl, sl_lab, sl_line, rest, up_lab, sub)
            self.play(FadeOut(rest_all), card.animate.scale(0.62).move_to([0, 0.6, 0]), run_time=0.9)
            trk = two_row_tracker()
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in trk.stops], lag_ratio=0.08),
                      LaggedStart(*[Create(a) for a in trk.arrows], lag_ratio=0.08), run_time=1.4)
            rib = ribbon(y=-3.0, cursor="11-04", size=20)
            y = -3.0
            ev = VGroup()
            spots = {"11-04": (1.2, ORIGIN), "11-06": (0.7, ORIGIN), "11-11": (1.7, RIGHT), "11-12": (0.7, LEFT)}
            for mmdd, text in RIBBON_MARKS.items():
                dy, edge = spots[mmdd]
                t = serif(text, 22, S.GREY)
                x = rib.x(mmdd)
                if np.allclose(edge, ORIGIN):
                    t.move_to([x, y + dy, 0])
                elif np.allclose(edge, RIGHT):
                    t.move_to([x, y + dy, 0], aligned_edge=RIGHT)
                else:
                    t.move_to([x, y + dy, 0], aligned_edge=LEFT)
                ev.add(t)
            self.play(Create(rib), run_time=0.8)
            # a PINK token walks the tracker while the narration names each hop
            dot = Dot(radius=0.09, color=ARROW_C).set_z_index(6).next_to(trk.stops[0], DOWN, buff=0.12)
            anchors = ["From a table of labelled pairs", "to a single request", "a rented GPU", "a cabinet of drawers",
                       "and a model in S3", "Then a pipeline whose gate", "And finally a Docker layer",
                       "on its way to the voice model"]
            # which ribbon date to show per hop
            date_for = {0: "11-11", 1: "11-06", 2: "11-04", 5: "11-11", 7: "11-12"}
            shown = set()
            lit = None
            for i, a in enumerate(anchors):
                vo.wait_until(a)
                stop = trk.stops[i]
                anims = [stop.bg.animate.set_fill(ARROW_C, 0.4).set_stroke(ARROW_C)]
                if lit is not None:
                    anims.append(lit.bg.animate.set_fill(S.GREY, 0.18).set_stroke(S.GREY))
                if i == 0:
                    anims.append(FadeIn(dot))
                else:
                    anims.append(dot.animate.next_to(stop, DOWN, buff=0.12))
                if i in date_for:
                    d = date_for[i]
                    anims.append(rib.cursor.animate.move_to(rib.cursor_at(d)))
                    if d not in shown:
                        shown.add(d)
                        anims.append(FadeIn(ev[list(RIBBON_MARKS).index(d)]))
                self.play(*anims, run_time=0.6)
                lit = stop
            rest_ev = [ev[k] for k, d in enumerate(RIBBON_MARKS) if d not in shown]
            if rest_ev:
                self.play(*[FadeIn(e) for e in rest_ev], run_time=0.4)
            self.play(lit.bg.animate.set_fill(S.GREY, 0.18).set_stroke(S.GREY), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.8)
