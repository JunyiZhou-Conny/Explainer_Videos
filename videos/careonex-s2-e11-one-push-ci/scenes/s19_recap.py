"""S19 · Recap (Recap). Callbacks only (no new facts). Errata 1-3 and 5 (BRIEF "Errata to state"), the "your files"
table (BRIEF S18 recap: commits recorded under Conny's account; plan owner from the team plan, INFERRED split) and the
eight "Test yourself" questions (BRIEF "Recap: Test yourself").

1. The job graph as a thumbnail: a push token runs the DAG, 14 runner glyphs turn into passed ticks; beside it the
   pyramid (653 · 10 · 11 · live 5 skipped) and the reality-bands line.
2. The six job names light in order next to one-line captions (the DAG node lights with each).
3. The hook returns: WAV bubble (WHITE, no test heard it), the byte counter climbs, the MLTSS strip prints; each with
   the level that saw it. "14 checks · ~3 min · AWS: none", "green = our pieces fit", "people checked", M5 stamp.
4. An index of the three cards lights in turn with the narration; then each card is held silently to pause on:
   docs to fix, your files, Test yourself (two pages), with see E12 · E6 · E8 chips.
"""

import textwrap

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, CODE_C, FAKE_C, GUESS_C, NARRATION, NET_C, PASS_CHIP_C, PERSON_WORDS_C, QUERY_C,
                    RUNNER_C, QUESTION, check_chip, evidence_tag, mono, pyramid, query_strip, runner_glyph, sans,
                    see_chips, serif, speech_bubble, stamp, VMobject_tick)

SAY = NARRATION["S19"]


# ------------------------------------------------------------------ local helpers
def wrap(text: str, n: int) -> str:
    return "\n".join(textwrap.wrap(text, n))


def lines(text: str, n: int, font=serif, size: float = 21, color=S.WHITE) -> VGroup:
    return VGroup(*[font(ln, size, color) for ln in textwrap.wrap(text, n, break_on_hyphens=False)]).arrange(DOWN, buff=0.07,
                                                                                    aligned_edge=LEFT)


def job_node(name: str, n: int, width: float = 1.75) -> VGroup:
    """A DAG node: job name + n runner glyphs (one glyph = one rented machine)."""
    lab = mono(name, 20, S.WHITE)
    glyphs = VGroup(*[runner_glyph(0.18) for _ in range(n)]).arrange(RIGHT, buff=0.05)
    if n > 5:
        glyphs.arrange_in_grid(rows=2, buff=0.05)
    inner = VGroup(lab, glyphs).arrange(DOWN, buff=0.08)
    r = RoundedRectangle(width=max(width, inner.width + 0.25), height=inner.height + 0.22, corner_radius=0.1,
                         stroke_color=RUNNER_C, stroke_width=2)
    inner.move_to(r)
    g = VGroup(r, inner)
    g.rect, g.lab, g.glyphs = r, lab, glyphs
    return g


def card_frame(title_text: str, body: VGroup, color=S.WHITE, width: float = 12.8) -> VGroup:
    head = sans(title_text, 26, color, weight="BOLD")
    VGroup(head, body).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    frame = RoundedRectangle(width=width, height=head.height + body.height + 0.9, corner_radius=0.16,
                             stroke_color=color, stroke_width=2.2)
    grp = VGroup(head, body)
    frame.move_to(grp)
    grp.align_to(frame, LEFT).shift(RIGHT * 0.4)
    g = VGroup(frame, head, body)
    g.box, g.head, g.body = frame, head, body
    return g


def struck(text: str, size: float = 20) -> VGroup:
    t = mono(text, size, S.GREY)
    return VGroup(t, Line(t.get_left(), t.get_right(), color=BAD_C, stroke_width=2.5))


def counter_text(n):
    return mono(f"{int(n):,} bytes", 26, S.WHITE)


class Recap(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- thumbnail DAG + pyramid + bands line
        with self.voiceover(SAY[0]) as vo:
            head = sans("Recap", 30, S.WHITE, weight="BOLD").to_corner(UL, buff=0.55)
            pos = {"lint": (-5.55, 1.05), "unit": (-3.4, 2.15), "integration": (-3.4, 1.05),
                   "build": (-3.4, -0.05), "coverage": (-1.22, 2.15), "system": (-1.22, -0.05)}
            counts = {"lint": 1, "unit": 9, "coverage": 1, "integration": 1, "build": 1, "system": 1}
            nodes = {k: job_node(k, counts[k], width=1.85 if k != "integration" else 1.95).move_to([*pos[k], 0])
                     for k in pos}
            edges = [("lint", "unit"), ("lint", "integration"), ("lint", "build"), ("unit", "coverage"),
                     ("build", "system")]
            arrows = {e: Arrow(nodes[e[0]].get_right(), nodes[e[1]].get_left(), buff=0.06, color=S.GREY,
                               stroke_width=2.2, max_tip_length_to_length_ratio=0.15) for e in edges}
            push = mono("push", 20, QUERY_C).next_to(nodes["lint"], DOWN, buff=0.45)
            dag = VGroup(*nodes.values(), *arrows.values())
            self.play(FadeIn(head), FadeIn(push), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(n) for n in nodes.values()], lag_ratio=0.12),
                      *[GrowArrow(a) for a in arrows.values()], run_time=1.0)

            # right: pyramid with strips + the bands line
            pyr = pyramid(width=4.6, height=2.4, labels=False).move_to([3.6, 1.0, 0])
            for nm, txt in [("unit", "unit · 653"), ("integration", "integration · 10")]:
                pyr.add(mono(txt, 20, S.WHITE).move_to(pyr.layer[nm]).shift(DOWN * 0.08))
            top = pyr.layer["system"]
            sys_t = mono("system · 11", 20, S.WHITE).next_to(top, RIGHT, buff=0.35).shift(UP * 0.1)
            pyr.add(sys_t, Line(sys_t.get_left() + LEFT * 0.05, top.get_center() + RIGHT * 0.12, color=S.GREY,
                                stroke_width=1.5))
            live = DashedVMobject(RoundedRectangle(width=2.4, height=0.42, corner_radius=0.08, stroke_color=S.GREY,
                                                   stroke_width=2), num_dashes=30).next_to(pyr, UP, buff=0.12)
            live_t = mono("live · 5 skipped", 20, S.GREY).move_to(live)
            # reality-bands line (S13): 11 stations person -> Bedrock; band spans
            X0, P, LY = -5.5, 1.1, -1.75
            st_cols = [S.WHITE, S.GREY, CODE_C, NET_C, CODE_C, "#9ADCEB", AWS_C, "#9ADCEB", NET_C, CODE_C, AWS_C]
            dots = VGroup(*[Dot([X0 + P * i, LY, 0], radius=0.08, color=c) for i, c in enumerate(st_cols)])
            axis = Line([X0 - 0.2, LY, 0], [X0 + P * 10 + 0.2, LY, 0], color=S.GREY_DARK, stroke_width=2)
            ends = VGroup(sans("person", 20, S.WHITE).next_to(dots[0], DOWN, buff=0.15),
                          sans("Bedrock", 20, AWS_C).next_to(dots[10], DOWN, buff=0.15))
            spans = [("unit", 4, 7, S.WHITE), ("integration", 4, 9, S.WHITE), ("system", 2, 9, S.WHITE)]
            bands = VGroup()
            for j, (nm, a, b, c) in enumerate(spans):
                y = LY - 0.6 - j * 0.42
                bar = Line([X0 + P * a - 0.3, y, 0], [X0 + P * b + 0.3, y, 0], color=c, stroke_width=6)
                bands.add(VGroup(bar, sans(nm, 20, S.GREY).next_to(bar, LEFT, buff=0.15)))
            live_bar = DashedLine([X0 + P * 8 - 0.3, LY + 0.45, 0], [X0 + P * 10 + 0.3, LY + 0.45, 0],
                                  color=S.GREY, stroke_width=4)
            live_lab = sans("live (by hand)", 20, S.GREY).next_to(live_bar, UP, buff=0.08)
            bands_line = VGroup(axis, dots, ends, bands, live_bar, live_lab)

            # the mechanism: a push token runs the DAG, each glyph becomes a passed tick
            tok = Dot(push.get_center(), radius=0.09, color=QUERY_C).set_z_index(5)
            self.add(tok)
            self.play(tok.animate.move_to(nodes["lint"].get_bottom()), run_time=0.35)
            done = VGroup()
            n_done = ValueTracker(0)
            cnt = always_redraw(lambda: mono(f"{int(n_done.get_value())} / 14 passed", 22, PASS_CHIP_C)
                                .move_to([-3.35, -1.0, 0]))
            self.add(cnt)

            def finish(name):
                node = nodes[name]
                ticks = VGroup(*[VMobject_tick(0.06, PASS_CHIP_C).move_to(g) for g in node.glyphs])
                done.add(ticks)
                return [node.rect.animate.set_stroke(PASS_CHIP_C).set_fill(PASS_CHIP_C, 0.12), FadeIn(ticks),
                        n_done.animate.increment_value(len(node.glyphs))]

            self.play(*finish("lint"), run_time=0.4)
            self.play(*[ShowPassingFlash(arrows[e].copy().set_color(QUERY_C), time_width=0.6)
                        for e in edges[:3]], *finish("unit"), *finish("integration"), *finish("build"),
                      run_time=0.7)
            self.play(*[ShowPassingFlash(arrows[e].copy().set_color(QUERY_C), time_width=0.6)
                        for e in edges[3:]], *finish("coverage"), *finish("system"), FadeOut(tok), run_time=0.7)
            vo.wait_until("one for every check")
            self.play(FadeIn(pyr), FadeIn(live), FadeIn(live_t), run_time=0.5)
            self.play(Create(axis), FadeIn(dots), FadeIn(ends), run_time=0.4)
            self.play(LaggedStart(*[Create(b[0]) for b in bands], lag_ratio=0.3),
                      *[FadeIn(b[1]) for b in bands], Create(live_bar), FadeIn(live_lab), run_time=vo.remaining(0.6))
        self.remove(cnt)
        final_cnt = mono("14 / 14 passed", 22, PASS_CHIP_C).move_to([-3.35, -1.0, 0])
        self.add(final_cnt)

        # 2 ---------------------------------------------------------------- six job names + captions
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(pyr), FadeOut(live), FadeOut(live_t), FadeOut(bands_line), FadeOut(push),
                      run_time=0.5)
            caps = [("lint", "reads the code, runs nothing"),
                    ("unit", "one piece, fakes around it"),
                    ("coverage", "nine reports, one table"),
                    ("integration", "pieces over real HTTP"),
                    ("build", "builds 8 images, keeps none"),
                    ("system", "a real browser, two stand-ins")]
            rows = VGroup()
            for nm, cap in caps:
                c = PASS_CHIP_C if nm != "coverage" else S.GREY
                rows.add(VGroup(mono(nm, 22, S.GREY), serif(cap, 22, S.GREY)))
            for r in rows:
                r[1].move_to([0, 0, 0]).align_to([2.35, 0, 0], LEFT)
                r[0].align_to([0.1, 0, 0], LEFT)
            for i, r in enumerate(rows):
                y = 2.3 - i * 0.78
                r[0].set_y(y)
                r[1].set_y(y)
            self.play(FadeIn(rows), run_time=0.4)
            order = [("Lint reads", 0, "lint"), ("Unit tests check", 1, "unit"),
                     ("Integration checks", 3, "integration"), ("Build proves", 4, "build"),
                     ("and the system test", 5, "system")]
            for anc, i, nm in order:
                vo.wait_until(anc)
                anims = [rows[i][0].animate.set_color(S.WHITE), rows[i][1].animate.set_color(S.WHITE),
                         Indicate(nodes[nm], color=QUERY_C, scale_factor=1.08)]
                if nm == "unit":
                    anims += [rows[2][0].animate.set_color(S.WHITE), rows[2][1].animate.set_color(S.WHITE)]
                self.play(*anims, run_time=0.6)
            vo.wait_until("with two stand-ins")
            st_note = VGroup(sans("stand-ins:", 20, FAKE_C), mono("mock retrieve + fake voice provider", 20, S.WHITE)
                             ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(rows, DOWN, buff=0.35).align_to(rows[0][0], LEFT)
            self.play(FadeIn(st_note, shift=UP * 0.1), run_time=0.5)

        # 3 ---------------------------------------------------------------- the hook returns
        with self.voiceover(SAY[2]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
            facts = VGroup(check_chip("14 checks", "passed", size=22), mono("≈ 3 min", 22, S.WHITE),
                           VGroup(sans("AWS:", 22, AWS_C), mono("none", 22, S.WHITE)).arrange(RIGHT, buff=0.12),
                           sans("by design", 22, S.GREY)).arrange(RIGHT, buff=0.5).move_to([0, 3.1, 0])
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in facts], lag_ratio=0.3), run_time=1.2)

            # three hook pieces, each labelled with the level that saw it
            bub = speech_bubble(width=5.4, size=22).move_to([-3.3, 1.35, 0])
            bub_lab = VGroup(sans("heard by:", 20, S.GREY), sans("no test", 20, BAD_C)).arrange(
                RIGHT, buff=0.12).next_to(bub, DOWN, buff=0.4).align_to(bub, LEFT)
            cbox = RoundedRectangle(width=4.2, height=1.0, corner_radius=0.12, stroke_color=FAKE_C,
                                    stroke_width=2).move_to([3.6, 1.35, 0])
            cbox_d = DashedVMobject(cbox, num_dashes=40)
            ctitle = sans("FakeSession counts", 20, FAKE_C).next_to(cbox, UP, buff=0.1)
            tracker = ValueTracker(0)
            cnt2 = always_redraw(lambda: counter_text(tracker.get_value()).move_to(cbox))
            c_lab = VGroup(sans("seen by:", 20, S.GREY), sans("system test", 20, S.WHITE)).arrange(
                RIGHT, buff=0.12).next_to(cbox, DOWN, buff=0.4).align_to(cbox, LEFT)
            strip = query_strip(QUESTION, size=22).move_to([0, -1.05, 0])
            s_lab = VGroup(sans("seen by:", 20, S.GREY),
                           sans("system test (its assert)", 20, S.WHITE)).arrange(
                RIGHT, buff=0.12).next_to(strip, DOWN, buff=0.2)
            self.play(FadeIn(bub), run_time=0.5)
            self.play(Create(cbox_d), FadeIn(ctitle), run_time=0.4)
            self.add(cnt2)
            wave = VGroup(*[Line(UP * h, DOWN * h, color=PERSON_WORDS_C, stroke_width=3)
                            for h in [0.1, 0.25, 0.18, 0.32, 0.12, 0.28, 0.2, 0.1]]).arrange(RIGHT, buff=0.08)
            wave.next_to(bub, RIGHT, buff=0.15)
            self.play(FadeIn(wave), run_time=0.2)
            self.play(wave.animate.move_to(cbox).scale(0.3).set_opacity(0), tracker.animate.set_value(16000),
                      run_time=1.4)
            self.remove(wave)
            self.play(FadeIn(strip, shift=DOWN * 0.15), run_time=0.5)
            self.play(FadeIn(bub_lab), FadeIn(c_lab), FadeIn(s_lab), run_time=0.6)
            vo.wait_until("Green means")
            green = VGroup(check_chip("green", "passed", size=22), serif("=  our pieces fit", 28, S.WHITE)
                           ).arrange(RIGHT, buff=0.25).move_to([0, -2.35, 0])
            self.play(FadeIn(green, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("It does not mean")
            ppl = VGroup(sans("Nova heard her?", 20, S.GREY), sans("people checked", 20, PERSON_WORDS_C)).arrange(
                RIGHT, buff=0.15).next_to(bub_lab, RIGHT, buff=0.5)
            self.play(Indicate(bub, color=PERSON_WORDS_C, scale_factor=1.03), FadeIn(ppl), run_time=0.8)
            vo.wait_until("And the robot")
            m5 = VGroup(sans("the robot that ships:", 20, S.GREY), stamp("M5", BAD_C, size=24, angle=0.12)
                        ).arrange(RIGHT, buff=0.25).move_to([0, -3.2, 0])
            self.play(FadeIn(m5, scale=1.2), run_time=0.5)
        self.remove(cnt2)
        self.add(counter_text(16000).move_to(cbox))

        # 4 ---------------------------------------------------------------- index of the three cards (narrated)
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)
            idx = VGroup()
            for t, sub in [("docs to fix", "4 small errata"), ("your files", "one answer each"),
                           ("Test yourself", "8 questions")]:
                r = RoundedRectangle(width=3.8, height=1.6, corner_radius=0.14, stroke_color=S.GREY, stroke_width=2)
                tt = VGroup(sans(t, 26, S.WHITE, weight="BOLD"), serif(sub, 20, S.GREY)).arrange(DOWN, buff=0.12)
                tt.move_to(r)
                idx.add(VGroup(r, tt))
            idx.arrange(RIGHT, buff=0.35).move_to([0, 0.5, 0])
            self.play(LaggedStart(*[FadeIn(c) for c in idx], lag_ratio=0.25), run_time=0.8)
            lit = [(None, 0, QUERY_C), ("and your own files", 1, QUERY_C), ("Pause here", 2, QUERY_C)]
            for anc, i, c in lit:
                if anc:
                    vo.wait_until(anc)
                self.play(idx[i][0].animate.set_stroke(c, width=3.5), run_time=0.4)
            vo.wait_until("Pause here")
            pause = sans("pause  ||", 26, QUERY_C).next_to(idx, DOWN, buff=0.5)
            self.play(FadeIn(pause), run_time=0.4)
            vo.wait_until("Episode twelve")
            chips = see_chips("E12", "E6", "E8", size=22).next_to(pause, DOWN, buff=0.45)
            self.play(FadeIn(chips), run_time=0.4)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.5)

        # 5 ---------------------------------------------------------------- the cards, held silently
        # (a) docs to fix
        fixes = [("8 slow training tests", "testing.md:48-49",
                  "7 pipeline tests skip without the SageMaker SDK; the slow-training module (2 tests) "
                  "skips without the train extra."),
                 ("654 unit tests", "README + docs",
                  "653 unit tests (654 rows in CI's results file, which gives one skipped module a row)."),
                 ("7 system tests", "ci/README.md:24",
                  "11 since 11-27: re-capture the evidence page."),
                 ("no sleeps", "testing.md:238-239",
                  "no sleeps, except one 0.5 s wait that checks that nothing happens.")]
        rows = VGroup()
        for was, ref, fix in fixes:
            left = VGroup(struck(was, 20), mono(ref, 20, S.GREY)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            right = lines(fix, 50, serif, 22, S.WHITE)
            arr = Arrow(LEFT * 0.3, RIGHT * 0.3, color=S.GREY, stroke_width=2.5, buff=0)
            row = VGroup(left, arr, right)
            left.move_to([0, 0, 0]).align_to([-6.0, 0, 0], LEFT)
            arr.move_to([-1.75, 0, 0])
            right.align_to([-1.2, 0, 0], LEFT)
            rows.add(row)
        rows.arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        card1 = card_frame("Docs to fix", rows, QUERY_C).move_to([0, 0.1, 0])
        self.play(FadeIn(card1.box), FadeIn(card1.head), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rows], lag_ratio=0.3), run_time=1.5)
        self.wait(10)
        self.play(FadeOut(card1), run_time=0.5)

        # (b) your files
        files = [("ci.yml", "S03–S05, S12, S14",
                  "Six jobs, fourteen checks on every PR and every push to milestone4: lint, unit with coverage, "
                  "integration, image builds and browser tests, with no AWS credentials.", "Caroline"),
                 ("coverage setup", "S09",
                  "Each service's unit job fails below 50 % line coverage; a separate job collects the nine "
                  "reports into one table.", "Caroline"),
                 ("test_provision_steps.py", "S08, S09",
                  "Stubber tests for every provisioning step, because moto has no data sources or ingestion jobs; "
                  "they took kb-sync from 41 % to 100 %.", "Caroline"),
                 ("test_user_flows.py", "S14, S15",
                  "Playwright drives Chromium through the mock app by data-testid, with a recorded mic, faked "
                  "network edges and a fake clock; 11 tests in CI.", "Helen")]
        XF, XA = -6.0, -1.65
        frows = VGroup()
        for fn, sc, ans, plan in files:
            left = VGroup(mono(fn, 20, CODE_C), sans(sc, 20, S.GREY), sans(f"plan: {plan}", 20, S.GREY)).arrange(
                DOWN, buff=0.06, aligned_edge=LEFT)
            mid = lines(ans, 52, serif, 21, S.WHITE)
            left.move_to(ORIGIN).align_to([XF, 0, 0], LEFT)
            mid.move_to(ORIGIN).align_to([XA, 0, 0], LEFT)
            frows.add(VGroup(left, mid))
        frows.arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        hdr = VGroup(sans("file · scenes · plan", 20, S.GREY), sans("one-sentence answer for a TF", 20, S.GREY))
        body2 = VGroup(hdr, frows).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        for h, x in zip(hdr, [XF, XA]):
            h.align_to([x, 0, 0], LEFT)
        card2 = card_frame("Your files · committed: Conny", body2, S.WHITE).move_to([0, 0, 0])
        hx = card2.box.get_left()[0] + 0.4 - XF
        for h, r in zip(hdr, [frows[0][0], frows[0][1]]):
            h.set_x(r.get_left()[0] + h.width / 2)
        inf = evidence_tag("inferred", "how the work was split")
        inf.move_to(card2.head).align_to(card2.box, RIGHT).shift(LEFT * 0.3)
        self.play(FadeIn(card2.box), FadeIn(card2.head), FadeIn(hdr), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in frows], lag_ratio=0.3), FadeIn(inf),
                  run_time=1.5)
        self.wait(14)
        self.play(FadeOut(card2), FadeOut(inf), run_time=0.5)

        # (c) Test yourself, two pages
        qs = ["Name the three things that start our workflow, and the one push that doesn't. "
              "What should you do about it?",
              "Draw the job graph from memory. Which three jobs form the critical path, and roughly how long is it?",
              "1 + 9 + 1 + 1 + 1 + 1: name each term. Which job never checks out our code, and why can it still "
              "work?",
              "Lint, format, type-check: which do we run, and what does each catch that the others can't?",
              "moto, Stubber, monkeypatch, FakeBedrock, the fake provider, mock mode: say in one line what each "
              "replaces and where it's used.",
              "What does bedrock.calls == [] prove in test_the_api_key_is_sent_and_enforced, and why can't a unit "
              "test prove it?",
              "Three guards keep green honest. Name them and the exit code or behaviour each relies on.",
              "Name three things green cannot prove and what covers each instead. Why does CI have no AWS keys, "
              "and what would CD need?"]
        for page in range(2):
            items = VGroup()
            for k in range(4):
                i = page * 4 + k
                num = sans(f"{i + 1}.", 22, QUERY_C)
                body = lines(qs[i], 70, serif, 22, S.WHITE)
                items.add(VGroup(num, body).arrange(RIGHT, buff=0.2, aligned_edge=UP))
            items.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
            card = card_frame(f"Test yourself  ({page + 1}/2)", items, QUERY_C).move_to([0, 0.25, 0])
            ch = see_chips("E12", "E6", "E8", size=20).next_to(card.box, DOWN, buff=0.15).align_to(card.box,
                                                                                                    RIGHT)
            self.play(FadeIn(card.box), FadeIn(card.head), FadeIn(ch), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(it, shift=UP * 0.1) for it in items], lag_ratio=0.3), run_time=1.2)
            self.wait(12)
            self.play(FadeOut(card), FadeOut(ch), run_time=0.6)
