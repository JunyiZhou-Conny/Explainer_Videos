"""S12 · Light switches (ProfileSwitchboard).

The nine services on a dark board; four WHITE switches: "no profile", pipeline, smoke, '*'. Each flip types its real
terminal line (MEASURED 2026-11-30, Compose v5.7.1, sorted): 2 -> 8 -> 3 -> 9 lit cards. The mock overlay line
(-f docker-compose.yml -f docker-compose.mock.yml config --services -> retrieve web) and the rule card from the compose
header (docker-compose.yml:2, 5). Before/after: the board on 11-22 (no switches, nine lit, GOLD coins on the jobs and
voice), then 11-23 (3fa3d40, Conny): switches appear, seven cards go dark; just build (justfile:9-10) builds with both
profiles on. Quick check q9: `docker compose run --rm --no-deps data whoami` with no --profile starts data.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CONNY_C, CONT_C, ERR_C, JOBS, LAYER_C, MOCK_CMD, MONEY_C, NARRATION, OK_C, PROFILE_CMD,
                    PROFILES, QUESTION_C, answer_card, born_on, chip, evidence_tag, light_switch, lever_target,
                    mark_ok, mono, quick_check, ribbon, sans, serif, stamp, text_panel)

SAY = NARRATION["S12"]

ROW2 = ["retrieve", "web", "voice-smoke"]
SWITCHES = ["no profile", "pipeline", "smoke", "*"]
SW_X = [-3.9, -1.3, 1.3, 3.9]
SW_Y = -0.5


def card(name: str, width: float) -> VGroup:
    r = RoundedRectangle(width=width, height=0.7, corner_radius=0.12, stroke_color=CONT_C,
                         stroke_width=2.5).set_fill(CONT_C, 0.08)
    t = mono(name, 20, S.WHITE).move_to(r)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def small_coin(radius: float = 0.15) -> VGroup:
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.4)
    return VGroup(c, sans("$", 20, S.BG).move_to(c))


class ProfileSwitchboard(VoiceScene):
    def light(self, names, run_time=0.6, extra=()):
        anims = []
        for n, c in self.cards.items():
            on = n in names
            anims += [c.frame.animate.set_stroke(CONT_C if on else S.GREY_DARK).set_fill(CONT_C, 0.35 if on else 0.0),
                      c.label.animate.set_color(S.WHITE if on else S.GREY_DARK)]
        cnt = sans(f"{len(names)} / 9", 34, CONT_C, weight="BOLD").move_to(self.count)
        anims.append(Transform(self.count, cnt))
        self.play(*anims, *extra, run_time=run_time)

    def flip(self, on_set):
        anims = []
        for name, sw in self.sw.items():
            anims.append(Transform(sw.lever, lever_target(sw, name in on_set)))
        return anims

    def construct(self):
        # 0 ---------------------------------------------------------------- four switches
        with self.voiceover(SAY[0]) as vo:
            self.cards = {}
            for i, n in enumerate(JOBS):
                self.cards[n] = card(n, 1.8).move_to([-4.95 + 1.98 * i, 2.3, 0])
            for i, n in enumerate(ROW2):
                self.cards[n] = card(n, 2.1).move_to([-2.3 + 2.3 * i, 1.2, 0])
            board = SurroundingRectangle(VGroup(*self.cards.values()), buff=0.25, corner_radius=0.15,
                                         stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 0.6)
            head = sans("NINE SERVICES", 20, S.GREY).next_to(board, UP, buff=0.08).align_to(board, LEFT)
            self.count = sans("9 / 9", 34, CONT_C, weight="BOLD").move_to([5.6, 3.3, 0])
            cl = serif("what Compose sees", 20, S.GREY).next_to(self.count, LEFT, buff=0.2)
            self.play(FadeIn(board), FadeIn(head), LaggedStart(*[FadeIn(c, scale=0.9) for c in self.cards.values()],
                                                               lag_ratio=0.05), run_time=1.2)
            vo.wait_until("Profiles.")
            self.sw = {n: light_switch(n, False).move_to([x, SW_Y, 0]) for n, x in zip(SWITCHES, SW_X)}
            vo.wait_until("A profile is a light switch")
            self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in self.sw.values()], lag_ratio=0.12),
                      FadeIn(self.count), FadeIn(cl), run_time=1.0)
            mtag = evidence_tag("measured", "Compose v5.7.1, sorted").move_to([0, -3.35, 0]).to_edge(RIGHT, buff=0.55)
            self.play(FadeIn(mtag), run_time=0.3)

            term = None

            def show(profile, anchor):
                nonlocal term
                vo.wait_until(anchor)
                t = text_panel(["$ " + PROFILE_CMD[profile], " ".join(PROFILES[profile])], size=20,
                               colors={1: CONT_C})
                t.move_to([0, -2.15, 0])
                on = {profile}
                anims = self.flip(on) + [self.sw[profile].label.animate.set_color(QUESTION_C)]
                anims += [s.label.animate.set_color(S.WHITE) for n, s in self.sw.items() if n != profile]
                self.play(*anims, (FadeOut(term) if term else Wait(0.01)), run_time=0.4)
                self.play(FadeIn(t.bg), Write(t.rows[0]), run_time=0.7)
                self.light(PROFILES[profile], extra=[FadeIn(t.rows[1], shift=UP * 0.1)])
                term = t

            show("no profile", "With no switch on")
            vo.wait_until("the whole app")
            app = VGroup(*[self.cards[n] for n in ("retrieve", "web")])
            brace = serif("the whole app", 22, CONT_C).next_to(app, DOWN, buff=0.12)
            self.play(FadeIn(brace), run_time=0.4)
            self.play(FadeOut(brace), run_time=0.3)
            show("pipeline", "The pipeline switch")
            show("smoke", "The smoke switch")
            show("*", "The star")
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- the rule; the mock overlay
        with self.voiceover(SAY[1]) as vo:
            mock = text_panel(["$ docker compose -f docker-compose.yml \\",
                               "    -f docker-compose.mock.yml config --services",
                               "retrieve web"], size=20, colors={2: CONT_C}).move_to([0, -2.3, 0])
            self.play(FadeOut(term), *self.flip(set()), *[s.label.animate.set_color(S.WHITE)
                                                          for s in self.sw.values()], run_time=0.4)
            self.play(FadeIn(mock.bg), Write(VGroup(mock.rows[0], mock.rows[1])), run_time=0.8)
            self.light(PROFILES["no profile"], extra=[FadeIn(mock.rows[2])])

            vo.wait_until("A service with a profile starts only")
            rule = VGroup(serif("A service with profiles: starts only when its profile is on,", 24, S.WHITE),
                          serif("or when you name it on the command line.", 24, S.WHITE)
                          ).arrange(DOWN, buff=0.08)
            rsrc = mono("docker-compose.yml:2, 5", 20, S.GREY)
            rin = VGroup(rule, rsrc).arrange(DOWN, buff=0.12)
            rbg = RoundedRectangle(width=rin.width + 0.5, height=rin.height + 0.35, corner_radius=0.12,
                                   stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            rin.move_to(rbg)
            rcard = VGroup(rbg, rin).move_to([0, SW_Y - 0.2, 0])
            self.play(FadeOut(VGroup(*self.sw.values())), FadeIn(rcard, shift=UP * 0.1), run_time=0.6)

            vo.wait_until("or when you name it")
            byname = chip("docker compose run data", QUESTION_C, size=20)
            byname.move_to([-6.3 + byname.width / 2, 3.33, 0])
            d = self.cards["data"]
            self.play(FadeOut(head), FadeIn(byname, shift=UP * 0.1), d.frame.animate.set_stroke(QUESTION_C).set_fill(QUESTION_C, 0.3),
                      d.label.animate.set_color(S.WHITE), run_time=0.6)

            vo.wait_until("So the pipeline and the smoke test still exist")
            self.play(FadeOut(byname), FadeIn(head), d.frame.animate.set_stroke(S.GREY_DARK).set_fill(CONT_C, 0.0),
                      d.label.animate.set_color(S.GREY_DARK), run_time=0.4)
            dark = [n for n in self.cards if n not in PROFILES["no profile"]]
            outl = VGroup(*[DashedVMobject(self.cards[n].frame.copy().set_fill(opacity=0), num_dashes=24)
                            .set_stroke(S.GREY, 2) for n in dark])
            self.play(Create(outl), *[self.cards[n].label.animate.set_color(S.GREY) for n in dark], run_time=0.8)
            vo.wait_until("They just never start by accident")
            st = stamp("never by accident", OK_C, size=22, angle=0.08)
            st.move_to([-6.25 + st.width / 2, 0.3, 0])
            self.play(FadeIn(st, scale=1.4), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(rcard, mock, outl, st)), *[self.cards[n].label.animate.set_color(S.GREY_DARK)
                                                                for n in dark], run_time=0.6)

        # 2 ---------------------------------------------------------------- 11-22 -> 11-23
        with self.voiceover(SAY[2]) as vo:
            rib = ribbon(y=-3.2, size=20, cursor="11-22")
            self.play(FadeIn(rib), FadeOut(mtag), run_time=0.5)
            vo.wait_until("Before November twenty-third")
            when = stamp("11-22", ERR_C, size=26).move_to([5.3, 0.3, 0])
            vlab = mono("voice", 20, S.WHITE).move_to(self.cards["voice-smoke"].label)
            old_lab = self.cards["voice-smoke"].label
            self.play(FadeIn(when), FadeTransform(old_lab.copy(), vlab), FadeOut(old_lab), run_time=0.5)
            self.cards["voice-smoke"].label = vlab
            coins = VGroup(*[small_coin().next_to(self.cards[n].frame, UP, buff=-0.12).shift(RIGHT * 0.75)
                             for n in JOBS + ["voice-smoke"]])
            for c in coins:
                c.set_z_index(5)
            self.light(list(self.cards), extra=[LaggedStart(*[FadeIn(c, scale=0.4) for c in coins], lag_ratio=0.08)])
            nos = serif("no switches: every card starts", 24, ERR_C).move_to([-2.2, 0.38, 0])
            self.play(FadeIn(nos), run_time=0.4)

            vo.wait_until("Your commit added them")
            when2 = stamp("11-23", OK_C, size=26).move_to(when)
            flag = rib.blink("Conny", "11-23", "3fa3d40")
            born = born_on("11-23", "Conny", "profiles").move_to([-2.2, 0.38, 0])
            self.play(rib.cursor.animate.move_to(rib.cursor_at("11-23")), FadeIn(flag), Transform(when, when2),
                      FadeOut(nos), FadeIn(born), run_time=0.7)
            sws = VGroup(*self.sw.values())
            for s in self.sw.values():
                s.lever.become(lever_target(s, False))
            self.play(FadeIn(sws, shift=UP * 0.2), run_time=0.6)
            vo.wait_until("and seven cards went dark")
            self.light(PROFILES["no profile"], extra=[FadeOut(coins)])
            notes = chip("TEAM NOTES · \"A grader's first command must start only the app\"", S.GREY, size=20,
                         mono_font=False).move_to([0, -1.8, 0])
            self.play(FadeIn(notes), run_time=0.4)

            vo.wait_until("It also made just build")
            build = text_panel(["$ just build   →   docker compose --profile pipeline --profile smoke build",
                                "# justfile:9-10"], size=20, colors={1: S.GREY}).move_to([0, -1.85, 0])
            src = VGroup()
            self.play(FadeOut(notes), FadeIn(build), FadeIn(src),
                      *[Transform(self.sw[n].lever, lever_target(self.sw[n], True)) for n in ("pipeline", "smoke")],
                      run_time=0.6)
            crates = VGroup(*[Rectangle(width=0.3, height=0.2, stroke_color=LAYER_C, stroke_width=2)
                              .set_fill(LAYER_C, 0.6).next_to(c.frame, UP, buff=-0.1).shift(RIGHT * 0.7)
                              for c in self.cards.values()])
            for c in crates:
                c.set_z_index(5)
            self.play(LaggedStart(*[FadeIn(c, scale=0.4) for c in crates], lag_ratio=0.06), run_time=0.9)
            vo.wait_until("so the pipeline never runs")
            fresh = serif("every image fresh, so just run never uses a stale one", 22, OK_C).move_to(born)
            self.play(FadeOut(born), FadeIn(fresh), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(rib, flag, when, sws, build, src, crates, fresh)), run_time=0.6)

        # 3 ---------------------------------------------------------------- quick check q9
        with self.voiceover(SAY[3]) as vo:
            vs = mono("voice-smoke", 20, S.GREY_DARK).move_to(self.cards["voice-smoke"].label)
            self.play(Transform(self.cards["voice-smoke"].label, vs), run_time=0.3)
            qc = quick_check("docker compose run --rm --no-deps data whoami,\nno --profile. Does data start?",
                             width=9.0, size=26).move_to([0, -1.2, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("Yes.")
            ans = answer_card("Yes: naming a service on the command line\nstarts it, whatever its profile.",
                              width=9.0, size=26).move_to(qc)
            d = self.cards["data"]
            tick = mark_ok(0.3).next_to(d.frame, DOWN, buff=0.1)
            self.play(ReplacementTransform(qc, ans), d.frame.animate.set_stroke(OK_C).set_fill(OK_C, 0.3),
                      d.label.animate.set_color(S.WHITE), FadeIn(tick), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
