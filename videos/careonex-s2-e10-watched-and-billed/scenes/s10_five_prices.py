"""S10 · Five prices (Part 2 opens).

1. Part 2 title card; S09's GOLD coin spins in from the dark corner and lands. The Part 2 tracker slides in.
   Five GOLD price tags flip in one per quoted price, each with its file path in GREY under it (TEAM NOTES).
2. The tags stack aside; the hook card "Same service. Which one is real?" and a padlocked "Billing → Cost Explorer"
   door with the one key held by a WHITE glyph (the owner, Nadir). GREY milestone line. Then the four GOLD
   instruments appear dim: three meters plus rent.
"""

from manim import *

from explainer.scene import VoiceScene
from common import (MONEY_C, coin_slot, piggy_bank, stopwatch, NARRATION, PRICES, S, coin, evidence_tag, headline_card, key_glyph, meter_frame, mono,
                    p2_tracker, padlock, person, price_tag, sans, serif)

SAY = NARRATION["S10"]
SZ = 20


def flip_in(mob, run_time=0.6):
    """A tag flipping over on its vertical axis (squashed to a sliver, then opened)."""
    mob.stretch(0.02, 0)
    return mob.animate(run_time=run_time, rate_func=smooth).stretch(50, 0)


def spin(scene, c, turns=3, run_time=1.2):
    """A coin spinning: repeatedly squash/unsquash its width."""
    w = c.width
    for _ in range(turns):
        scene.play(c.animate.stretch_to_fit_width(w * 0.08), run_time=run_time / (2 * turns))
        scene.play(c.animate.stretch_to_fit_width(w), run_time=run_time / (2 * turns))


class FivePrices(VoiceScene):
    def construct(self):
        # ------------------------------------------------------------ Part 2 title + the coin lands
        part = sans("PART 2", 26, S.GREY).move_to([0, 1.0, 0])
        ttl = serif("One dollar, followed", 52, MONEY_C).next_to(part, DOWN, buff=0.25)
        c = coin(0.45).move_to([5.6, -2.9, 0])
        cl = sans("cost: not watched", SZ, S.GREY).next_to(c, LEFT, buff=0.2)
        self.add(c, cl)
        self.play(FadeIn(part), FadeIn(ttl, shift=UP * 0.2), run_time=0.8)
        spin(self, c, 3, 1.2)
        self.play(FadeOut(cl), c.animate.move_to([0, -1.2, 0]), run_time=1.0, rate_func=smooth)
        self.play(c.animate(rate_func=there_and_back).shift(UP * 0.25), run_time=0.4)
        self.wait(0.6)
        trk = p2_tracker(None, size=SZ)
        trk.shift(DOWN * (trk.get_top()[1] - 3.55))
        self.play(FadeOut(part), FadeOut(ttl), FadeIn(trk),
                  c.animate.scale(0.55).move_to([-5.9, 2.4, 0]), run_time=0.9)

        # ------------------------------------------------------------ five tags, one per beat
        tags = VGroup(*[price_tag(p, src, size=28, src_size=SZ) for p, src in PRICES])
        pos = [[-3.2, 1.55, 0], [2.6, 1.55, 0], [-3.2, 0.0, 0], [2.6, 0.0, 0], [0.0, -1.65, 0]]
        for t, p in zip(tags, pos):
            t.move_to(p)
        note = evidence_tag("notes", "five documents, one team", SZ).move_to([0, -3.05, 0])
        anchors = ["About fifty", "A dollar seventy", "Two fifty", "Three to four", "And five sixty"]
        with self.voiceover(SAY[0]) as vo:
            vo.wait_until("Our team's own")
            self.play(FadeIn(note), run_time=0.4)
            for t, a in zip(tags, anchors):
                vo.wait_until(a)
                drop = c.copy()
                self.play(drop.animate.move_to(t.tag.get_center()).set_opacity(0), flip_in(t), run_time=0.6)
                self.remove(drop)
            self.play(Indicate(tags[-1].price, color=MONEY_C, scale_factor=1.08), run_time=0.8)

        # ------------------------------------------------------------ the hook and the locked door
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(tags), FadeOut(note), run_time=0.5)
            hook = headline_card("Same service. Which one is real —\nand why can only one person on the team check?",
                                 width=10.5, size=30, color=MONEY_C).move_to([0, 1.75, 0])
            self.play(FadeIn(hook, shift=DOWN * 0.15), run_time=0.6)

            # the padlocked door: Billing → Cost Explorer
            dr = RoundedRectangle(width=1.6, height=2.0, corner_radius=0.08, stroke_color=S.ORANGE,
                                  stroke_width=3).set_fill(S.GREY_DARKER, 1).move_to([-1.2, -0.85, 0])
            knob = Dot(dr.get_right() + LEFT * 0.25, radius=0.06, color=S.ORANGE)
            lock = padlock(0.42, S.WHITE).move_to(dr.get_center() + DOWN * 0.1)
            dlab = sans("Billing → Cost Explorer", SZ, S.ORANGE).next_to(dr, LEFT, buff=0.3)
            owner = person("the owner (Nadir)", 0.75, SZ).move_to([2.6, -0.8, 0])
            k = key_glyph(0.5).next_to(owner, LEFT, buff=0.2)
            mil = sans("M1: Bedrock budget  ·  M3: SageMaker + ECS  ·  M4: teardown (A7) and no new AWS", SZ,
                       S.GREY).move_to([0, -2.7, 0])
            vo.wait_until("And why can")
            self.play(FadeIn(dr), FadeIn(knob), FadeIn(lock), FadeIn(dlab), run_time=0.6)
            self.play(FadeIn(owner), FadeIn(k, shift=LEFT * 0.2), run_time=0.5)
            self.play(k.animate.next_to(lock, RIGHT, buff=0.12), run_time=0.7)
            self.play(Wiggle(lock), run_time=0.6)
            self.play(k.animate.next_to(owner, LEFT, buff=0.2), FadeIn(mil), run_time=0.6)

            vo.wait_until("Before we decide")
            self.play(FadeOut(VGroup(hook, dr, knob, lock, dlab, owner, k, mil)), run_time=0.5)
            heads = serif("AWS doesn't charge one way", 34, S.WHITE).move_to([0, 1.7, 0])
            self.play(FadeIn(heads), run_time=0.5)
            meters = VGroup(meter_frame("coin slot", "per call", width=2.8, height=2.3, size=SZ),
                            meter_frame("stopwatch", "per second\nwhile running", width=2.8, height=2.3, size=SZ),
                            meter_frame("taxi meter", "per hour\nwhile it exists", width=2.8, height=2.3, size=SZ),
                            meter_frame("piggy bank", "rent", width=2.8, height=2.3, size=SZ))
            meters.arrange(RIGHT, buff=0.3).move_to([0, -0.4, 0])
            icons = VGroup(coin_slot(0.8), stopwatch(0.38),
                           VGroup(RoundedRectangle(width=1.3, height=0.45, corner_radius=0.06, stroke_color=MONEY_C,
                                                   stroke_width=2.5).set_fill(S.GREY_DARKER, 1),
                                  mono("$ · · ·", SZ, MONEY_C)),
                           piggy_bank(1.0))
            for ic, m in zip(icons, meters):
                ic.move_to(m.frame.get_bottom() + UP * 0.6)
                m.add(ic)
            veils = VGroup(*[Rectangle(width=m.frame.width + 0.1, height=m.frame.height + 0.1, stroke_width=0)
                             .set_fill(S.BG, 0.7).move_to(m.frame) for m in meters])
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in meters], lag_ratio=0.2), FadeIn(veils),
                      run_time=1.2)
            vo.wait_until("It has three meters")
            for v in veils[:3]:
                self.play(FadeOut(v), run_time=0.35)
            vo.wait_until("plus rent")
            self.play(FadeOut(veils[3]), run_time=0.4)
            brace = VGroup(Line(meters[0].get_corner(DL) + DOWN * 0.2, meters[2].get_corner(DR) + DOWN * 0.2,
                                color=MONEY_C, stroke_width=3))
            bl = sans("three meters", SZ + 4, MONEY_C).next_to(brace, DOWN, buff=0.15)
            rl = sans("+ rent", SZ + 4, S.GREY).next_to(meters[3], DOWN, buff=0.35)
            self.play(Create(brace), FadeIn(bl), FadeIn(rl), run_time=0.6)
        self.wait(1.5)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
