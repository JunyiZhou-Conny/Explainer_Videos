"""S08 · Your guess, graded (HypothesisTable).

Beats: Conny's sentence types in her lane colour -> the table: one row per topic, each verdict flips from a grey "?"
to GREEN right / YELLOW partly / RED no milestone, milestone chips beside it -> banner "mostly right" and four WHITE
correction cards flip over -> card 4 expands (a grep beam sweeps the repository and finds nothing; no IaC; no CD)
-> the missing piece: the M4 quote card, its key lines lit as they are said -> five M4 hand-in rows tick done, one
grey team extra -> ponder P5 -> CI vs CD: built images travel to a wall; the CD box and the M5 chip stay ghosts.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, CONNY_C, NARRATION, OK_C, PARTLY_C, QUERY_C, RUNNER_C, STALE_C,
                    doc_glyph, evidence_tag, mark_ok, milestone_chip, mono, sans, see_chips, serif, verdict)

SAY = NARRATION["S08"]

X_TOPIC, X_VERDICT, X_NOTE = -6.3, 1.45, 2.55

ROWS = [  # topic, verdict, milestone chips, note
    ("ECR, ECS, Fargate, load balancer, HTTPS,\nsecrets, CloudWatch, SageMaker", "right", ["M3"],
     "service deleted 11-26"),
    ("pipeline, retrieve, voice agent, page, WebSocket", "right", ["M2"], ""),
    ("AWS account, sign-in, permission set", "partly", [], "09-29, widened 4×"),
    ("S3, S3 Vectors, Knowledge Base, Titan, Nova", "partly", ["M2"], "before / during"),
    ("Docker, containers, Compose", "partly", ["M2", "M4"], "reworked in M4"),
    ("CI/CD", "partly", ["M2", "M4"], "CI only · no CD"),
    ("unit, integration, system tests", "partly", ["M4"], "counted in M4"),
    ("Kubernetes", "no", [], "none"),
    ("API key, reranker in retrieve", "partly", ["M3"], "stamp on M2 code"),
    ("typed questions, mock mode, one command", "partly", ["M4"], "stamp on M2 code"),
]


def make_row(topic, kind, chips, note, y):
    t = sans(topic, 20, S.WHITE, line_spacing=0.9)
    if t.width > X_VERDICT - 0.75 - X_TOPIC:
        t.scale_to_fit_width(X_VERDICT - 0.75 - X_TOPIC)
    t.move_to([X_TOPIC + t.width / 2, y, 0])
    q = verdict("?", 20).move_to([X_VERDICT, y, 0])
    v = verdict(kind, 20).move_to([X_VERDICT, y, 0])
    parts = [milestone_chip(c, size=20) for c in chips]
    if note:
        parts.append(sans(note, 20, S.GREY))
    n = VGroup(*parts).arrange(RIGHT, buff=0.12)
    if n.width > 6.45 - X_NOTE:
        n.scale_to_fit_width(6.45 - X_NOTE)
    n.move_to([X_NOTE + n.width / 2, y, 0])
    g = VGroup(t, q, n)
    g.topic, g.q, g.v, g.note = t, q, v, n
    return g


def flip_card(front: VGroup):
    """Returns (back, animations-maker): back is a WHITE card with a '?', same size as front."""
    back = RoundedRectangle(width=front[0].width, height=front[0].height, corner_radius=0.15, stroke_color=S.WHITE,
                            stroke_width=2).set_fill(S.GREY_DARK, 1).move_to(front)
    return back


class HypothesisTable(VoiceScene):
    def flip(self, back, front, run_time=0.8):
        self.play(back.animate.stretch(0.02, 0), run_time=run_time / 2, rate_func=rush_into)
        self.remove(back)
        front.stretch(0.02, 0)
        self.add(front)
        self.play(front.animate.stretch(50, 0), run_time=run_time / 2, rate_func=rush_from)

    def construct(self):
        # ------------------------------------------------------------------ her sentence
        sent = serif("“Episode 1 (cloud infra) seems to be Milestone 3;\n"
                     "episode 2 (how the app runs) seems to be Milestone 2.”", 26, CONNY_C, line_spacing=0.9)
        sent.move_to([0, 3.05, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(AddTextLetterByLetter(sent), run_time=min(4.0, vo.until("Let us grade")))
            vo.wait_until("Let us grade")
            head = VGroup(sans("TOPIC IN YOUR REQUEST", 20, S.GREY).move_to([X_TOPIC, 2.2, 0], aligned_edge=LEFT),
                          sans("VERDICT", 20, S.GREY).move_to([X_VERDICT, 2.2, 0]),
                          sans("MILESTONE", 20, S.GREY).move_to([X_NOTE, 2.2, 0], aligned_edge=LEFT))
            rule = Line([-6.4, 1.98, 0], [6.4, 1.98, 0], color=S.GREY_DARK, stroke_width=2)
            rows = []
            y = 1.92
            for i, (topic, kind, chips, note) in enumerate(ROWS):
                h = 0.8 if "\n" in topic else 0.48
                rows.append(make_row(topic, kind, chips, note, y - h / 2))
                y -= h
            self.play(FadeIn(head), Create(rule), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(VGroup(r.topic, r.q), shift=UP * 0.08) for r in rows], lag_ratio=0.12),
                      run_time=vo.remaining(1.0))

        def grade(idx, rt=0.6):
            anims = []
            for i in idx:
                r = rows[i]
                anims += [ReplacementTransform(r.q, r.v), FadeIn(r.note, shift=LEFT * 0.1)]
            self.play(*anims, run_time=rt)

        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("right, all")
            grade([0])
            vo.wait_until("The pipeline")
            self.play(Indicate(rows[1].topic, color=CODE_C, scale_factor=1.04), run_time=0.6)
            vo.wait_until("right, Milestone two")
            grade([1])
            vo.wait_until("The account")
            grade([2, 3])
            vo.wait_until("Docker")
            grade([4])
            vo.wait_until("the tests")
            grade([5, 6])
            vo.wait_until("And Kubernetes")
            grade([7])
            self.play(Circumscribe(rows[7], color=STALE_C), run_time=0.8)
            grade([8, 9], rt=vo.remaining(0.6))

        # ------------------------------------------------------------------ verdict and four corrections
        table = VGroup(head, rule, *[VGroup(r.topic, r.v, r.note) for r in rows])
        banner_t = serif("mostly right", 40, OK_C)
        banner = VGroup(RoundedRectangle(width=banner_t.width + 0.8, height=banner_t.height + 0.35,
                                         corner_radius=0.2, stroke_color=OK_C, stroke_width=3).set_fill(OK_C, 0.12),
                        banner_t)
        banner[1].move_to(banner[0])
        banner.move_to([0, 2.95, 0])
        sub = serif("with four corrections", 26, S.GREY).next_to(banner, DOWN, buff=0.15)

        texts = ["Only the cloud compute is M3.\nThe AWS foundations are older than M2.",
                 "CI and testing are M4, and not cloud:\nGitHub's machines, no AWS keys, no CD.",
                 "“How the app runs” is M2 at the core,\nwith M3 and M4 stamps.",
                 "Some topics belong\nto no milestone."]
        cards = []
        for i, tx in enumerate(texts):
            fr = RoundedRectangle(width=6.25, height=2.0, corner_radius=0.15, stroke_color=S.WHITE,
                                  stroke_width=2.5).set_fill(S.BG, 1)
            num = mono(str(i + 1), 30, QUERY_C).next_to(fr.get_corner(UL), DR, buff=0.18)
            body = serif(tx, 22, S.WHITE, line_spacing=0.95)
            if body.width > 5.3:
                body.scale_to_fit_width(5.3)
            body.move_to(fr).align_to(fr, LEFT).shift(RIGHT * 0.65)
            cards.append(VGroup(fr, num, body))
        grid = VGroup(*cards).arrange_in_grid(rows=2, cols=2, buff=(0.3, 0.3)).move_to([0, -0.85, 0])
        backs = []
        for c in cards:
            b = flip_card(c)
            b.add(sans("?", 36, S.GREY).move_to(b))
            backs.append(b)

        with self.voiceover(SAY[2]) as vo:
            self.play(sent.animate.set_opacity(0), table.animate.scale(0.3).move_to([0, -0.9, 0]).set_opacity(0),
                      run_time=0.9)
            self.remove(sent, table)
            self.play(FadeIn(banner, scale=1.2), run_time=0.6)
            self.play(FadeIn(sub), LaggedStart(*[FadeIn(b) for b in backs], lag_ratio=0.15), run_time=0.8)
            for i, anchor in enumerate(["One:", "Two:", "Three:", "Four:"]):
                vo.wait_until(anchor)
                self.flip(backs[i], cards[i])

        # ------------------------------------------------------------------ card 4 expands: nothing to find
        big = RoundedRectangle(width=12.8, height=6.2, corner_radius=0.2, stroke_color=S.WHITE,
                               stroke_width=2.5).set_fill(S.BG, 1).move_to([0, -0.1, 0])
        c4_title = serif("Some topics belong to no milestone", 30, S.WHITE).move_to([-0.8, 2.6, 0])
        ct = VGroup(sans("Course version: AC215 L22, 01:29–03:05", 20, S.GREY),
                    sans("(From one box to a fleet)", 20, S.GREY)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        ctag = VGroup(RoundedRectangle(width=ct.width + 0.3, height=ct.height + 0.25, corner_radius=0.08,
                                       stroke_color=S.GREY, stroke_width=1.2).move_to(ct), ct)
        ctag.move_to([6.2 - ctag.width / 2, -2.6, 0])
        with self.voiceover(SAY[3]) as vo:
            others = VGroup(banner, sub, *cards[:3])
            self.play(FadeOut(others), ReplacementTransform(cards[3][0], big),
                      ReplacementTransform(VGroup(cards[3][1], cards[3][2]), c4_title), run_time=0.9)
            # the repository as a shelf of files, a grep beam sweeps it
            k_lab = sans("NO KUBERNETES", 20, STALE_C).move_to([-6.0, 1.95, 0], aligned_edge=LEFT)
            cmd = mono("git grep -I -i -c -E 'kubernetes|kubectl|\\beks\\b|\\bhelm\\b'", 20, S.WHITE)
            cmd.next_to(k_lab, RIGHT, buff=0.3)
            files = VGroup(*[doc_glyph(CODE_C if i % 3 else S.GREY, width=0.36, height=0.48) for i in range(22)])
            files.arrange(RIGHT, buff=0.18).move_to([0, 1.15, 0])
            self.play(FadeIn(k_lab), FadeIn(cmd), FadeIn(files, lag_ratio=0.05), FadeIn(ctag), run_time=1.0)
            beam = Rectangle(width=0.12, height=0.8, stroke_width=0).set_fill(QUERY_C, 0.7).move_to(
                files.get_left() + LEFT * 0.2)
            self.add(beam)
            self.play(beam.animate.move_to(files.get_right() + RIGHT * 0.2), files.animate.set_opacity(0.35),
                      run_time=1.6, rate_func=linear)
            self.remove(beam)
            res = VGroup(sans("→", 24, S.GREY), serif("no output", 26, S.WHITE),
                         evidence_tag("measured")).arrange(RIGHT, buff=0.2).move_to([-2.0, 0.45, 0])
            self.play(FadeIn(res, shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("In Milestone three")
            ecs = VGroup(serif("In M3, ECS Express kept one copy running instead.", 24, S.GREY),
                         sans("see E8", 20, S.GREY)).arrange(RIGHT, buff=0.3).move_to([-0.6, -0.35, 0])
            copy_box = RoundedRectangle(width=0.5, height=0.35, corner_radius=0.06, stroke_color=CODE_C,
                                        stroke_width=2).set_fill(CODE_C, 0.3).next_to(ecs, RIGHT, buff=0.3)
            self.play(FadeIn(ecs), FadeIn(copy_box, scale=0.5), run_time=0.7)
            self.play(Indicate(copy_box, color=CODE_C, scale_factor=1.3), run_time=0.6)
            vo.wait_until("We wrote no")
            iac = VGroup(sans("NO INFRASTRUCTURE-AS-CODE", 20, STALE_C),
                         serif("the deploy was the AWS CLI + one JSON file", 24, S.WHITE)).arrange(RIGHT, buff=0.3)
            iac.move_to([-6.0, -1.25, 0], aligned_edge=LEFT)
            self.play(FadeIn(iac, shift=RIGHT * 0.2), run_time=0.7)
            vo.wait_until("And there is no")
            cd = VGroup(sans("NO CD", 20, STALE_C), serif("deploy-on-merge is Milestone 5", 24, S.WHITE),
                        milestone_chip("M5").set_opacity(0.5)).arrange(RIGHT, buff=0.3)
            cd.move_to([-6.0, -2.1, 0], aligned_edge=LEFT)
            self.play(FadeIn(cd, shift=RIGHT * 0.2), run_time=vo.remaining(0.6))

        self.play(FadeOut(VGroup(big, c4_title, k_lab, cmd, files, res, ecs, copy_box, iac, cd, ctag)),
                  run_time=0.6)

        # ------------------------------------------------------------------ the missing piece: the M4 quote
        qlines = ["Milestone 4 is about the whole application on a laptop:",
                  "a user-facing frontend wired to the API,",
                  "started with one command,",
                  "checked by CI on every push,",
                  "with unit, integration and system tests, a coverage report,",
                  "and a design document that explains it.",
                  "Cloud deployment of the whole app and deploy-on-merge",
                  "wait for Milestone 5."]
        qrows = VGroup(*[serif(s, 26, S.WHITE) for s in qlines]).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
        qrows[6].set_color(S.GREY)
        qrows[7].set_color(S.GREY)
        qbg = RoundedRectangle(width=12.4, height=qrows.height + 0.7, corner_radius=0.15, stroke_color=S.GREY_DARK,
                               stroke_width=2).set_fill(S.GREY_DARKER, 1)
        qbar = Rectangle(width=0.08, height=qrows.height + 0.3, stroke_width=0).set_fill(QUERY_C, 1)
        qhdr = mono("docs/milestone4/team-tasks/README.md · 6–9", 20, S.GREY)
        quote = VGroup(qbg, qrows, qbar)
        qbg.move_to([0, -0.55, 0])
        qrows.move_to(qbg).align_to(qbg, LEFT).shift(RIGHT * 0.55)
        qbar.next_to(qrows, LEFT, buff=0.2)
        qhdr.next_to(qbg, UP, buff=0.12).align_to(qbg, LEFT)
        qtag = evidence_tag("notes").next_to(qbg, UP, buff=0.12).align_to(qbg, RIGHT)
        mtitle = serif("What your two episodes left out: Milestone 4 itself", 32, S.WHITE).move_to([0, 3.15, 0])
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeIn(mtitle, shift=DOWN * 0.1), run_time=0.7)
            vo.wait_until("It changes")
            self.play(FadeIn(qbg), FadeIn(qhdr), FadeIn(qtag), FadeIn(qbar), FadeIn(qrows, lag_ratio=0.1),
                      run_time=1.2)
            self.play(qrows.animate.set_opacity(0.45), run_time=0.4)

            def lit(i, rt=0.5):
                hl = SurroundingRectangle(qrows[i], color=QUERY_C, buff=0.05, corner_radius=0.05, stroke_width=2)
                self.play(qrows[i].animate.set_opacity(1), Create(hl), run_time=rt)
                return hl

            vo.wait_until("the whole application")
            hls = [lit(0)]
            vo.wait_until("started with")
            hls.append(lit(2))
            vo.wait_until("checked by")
            hls.append(lit(3))
            vo.wait_until("with tests")
            hls.append(lit(4, 0.4))
            hls.append(lit(5, 0.4))
            self.wait(vo.remaining(0.3))

        self.play(FadeOut(VGroup(quote, qhdr, qtag, *hls)), mtitle.animate.set_opacity(0), run_time=0.6)
        self.remove(mtitle)

        # ------------------------------------------------------------------ five hand-ins
        items = [("design document", "docs/milestone4/design.md · wireframes/"),
                 ("frontend + one command", "src/web · docker-compose*.yml · justfile"),
                 ("CI", ".github/workflows/ci.yml"),
                 ("tests, coverage ≥ 50 %", "src/*/tests · tests/"),
                 ("test documentation", "docs/testing.md")]
        htitle = serif("What Milestone 4 hands in", 34, S.WHITE).move_to([-1.6, 3.15, 0])
        due = VGroup(sans("DUE", 20, QUERY_C), mono("12-01 · 22:00 ET", 22, QUERY_C)).arrange(RIGHT, buff=0.15)
        due.move_to([4.6, 3.15, 0])
        hrows = []
        for i, (name, path) in enumerate(items):
            y = 2.25 - i * 0.92
            fr = RoundedRectangle(width=11.2, height=0.8, corner_radius=0.12, stroke_color=S.WHITE,
                                  stroke_width=2).set_fill(S.WHITE, 0.04).move_to([-0.6, y, 0])
            num = mono(str(i + 1), 24, QUERY_C).move_to([-5.85, y, 0])
            nm = serif(name, 24, S.WHITE).move_to([-5.45, y + 0.16, 0], aligned_edge=LEFT)
            pth = mono(path, 20, S.GREY).move_to([-5.45, y - 0.19, 0], aligned_edge=LEFT)
            done = VGroup(mark_ok(0.28), sans("done", 20, OK_C)).arrange(RIGHT, buff=0.1).move_to([4.4, y, 0])
            g = VGroup(fr, num, nm, pth)
            g.done = done
            hrows.append(g)
        extra_fr = DashedVMobject(RoundedRectangle(width=11.2, height=0.68, corner_radius=0.12,
                                                   stroke_color=S.GREY, stroke_width=2), num_dashes=60)
        extra_fr.move_to([-0.6, 2.25 - 5 * 0.92 - 0.05, 0])
        extra = VGroup(extra_fr,
                       sans("TEAM EXTRA", 20, S.GREY).next_to(extra_fr.get_left(), RIGHT, buff=0.3),
                       serif("a recording: 60–90 s of a real voice call", 24, S.GREY).move_to(
                           [-3.9, extra_fr.get_y(), 0], aligned_edge=LEFT),
                       sans("open", 20, QUERY_C).move_to([4.4, extra_fr.get_y(), 0]))
        enote = serif("course ask “a screenshot or demo”: met by 9 committed screenshots", 22, S.GREY)
        enote.next_to(extra_fr, DOWN, buff=0.15).align_to(extra_fr, LEFT)
        you = VGroup(Line([5.55, 2.6, 0], [5.55, -1.8, 0], color=CONNY_C, stroke_width=4),
                     sans("your\nname", 20, CONNY_C).move_to([6.1, 0.6, 0]))
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeIn(htitle), FadeIn(due), run_time=0.6)
            for i, anchor in enumerate(["The design", "The frontend", "CI.", "Tests, with", "And the test"]):
                vo.wait_until(anchor)
                self.play(FadeIn(hrows[i], shift=RIGHT * 0.3), run_time=0.45)
                self.play(FadeIn(hrows[i].done, scale=1.4), run_time=0.3)
            vo.wait_until("One team extra")
            self.play(FadeIn(extra, shift=RIGHT * 0.3), run_time=0.6)
            self.play(FadeIn(enote), run_time=0.5)
            vo.wait_until("Much of this")
            chips = see_chips("E11", "E12")
            chips.move_to([6.45 - chips.width / 2, -3.25, 0])
            self.play(Create(you[0]), FadeIn(you[1]), FadeIn(chips), run_time=vo.remaining(0.6))

        self.play(FadeOut(VGroup(htitle, due, extra, enote, you, *hrows, *[r.done for r in hrows])), run_time=0.6)
        card = pause_and_ponder(self, "Your list said 'CI/CD'.\nWhich half do we have?", seconds=8)
        self.play(FadeOut(card), run_time=0.5)

        # ------------------------------------------------------------------ CI yes, CD no
        push = VGroup(RoundedRectangle(width=1.4, height=0.7, corner_radius=0.12, stroke_color=S.WHITE,
                                       stroke_width=2), mono("push", 22)).move_to([-5.6, 0.6, 0])
        push[1].move_to(push[0])
        ci_fr = RoundedRectangle(width=4.6, height=2.9, corner_radius=0.15, stroke_color=RUNNER_C,
                                 stroke_width=2.5).move_to([-2.0, 0.6, 0])
        ci_lab = sans("CI · GITHUB RUNNER", 20, RUNNER_C).next_to(ci_fr.get_top(), DOWN, buff=0.12)
        jobs = VGroup(*[VGroup(RoundedRectangle(width=1.95, height=0.48, corner_radius=0.1, stroke_color=CODE_C,
                                                stroke_width=2).set_fill(CODE_C, 0.1), mono(j, 20))
                        for j in ("lint", "unit", "coverage", "integration", "system", "build")])
        for j in jobs:
            j[1].move_to(j[0])
        jobs.arrange_in_grid(rows=3, cols=2, buff=(0.2, 0.15)).move_to(ci_fr).shift(DOWN * 0.2)
        build = jobs[5]
        tick = VGroup(mark_ok(0.4), sans("CI", 26, OK_C)).arrange(RIGHT, buff=0.12).next_to(ci_fr, DOWN, buff=0.2)
        wall = Rectangle(width=0.25, height=2.6, stroke_width=0).set_fill(S.GREY_DARK, 1).move_to([1.55, 0.6, 0])
        bricks = VGroup(*[Line([1.43, y, 0], [1.67, y, 0], color=S.GREY, stroke_width=1.5)
                          for y in np.arange(-0.55, 1.85, 0.35)])
        wall_lab = serif("images built,\nnever pushed", 24, S.WHITE).next_to(wall, DOWN, buff=0.2)
        cd_box = DashedVMobject(RoundedRectangle(width=2.7, height=1.5, corner_radius=0.15, stroke_color=S.GREY,
                                                 stroke_width=2.5), num_dashes=40).move_to([3.6, 0.6, 0])
        cd_lab = VGroup(sans("CD", 26, S.GREY), serif("deploy to AWS", 22, S.GREY)).arrange(DOWN, buff=0.1)
        cd_lab.move_to(cd_box)
        m5 = VGroup(milestone_chip("M5"), sans("deploy-on-merge", 20, S.GREY)).arrange(RIGHT, buff=0.12)
        m5.next_to(cd_box, DOWN, buff=0.25).set_opacity(0.55)
        keys = serif("needs AWS credentials in CI", 24, AWS_C).next_to(cd_box, UP, buff=0.3)
        keys.move_to([6.4 - keys.width / 2, keys.get_y(), 0])
        ctitle = serif("CI / CD: which half do we have?", 32, S.WHITE).move_to([0, 3.1, 0])
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeIn(ctitle), FadeIn(push), Create(ci_fr), FadeIn(ci_lab), run_time=0.6)
            p_arrow = Arrow(push.get_right(), ci_fr.get_left(), buff=0.08, color=S.GREY, stroke_width=3)
            self.play(GrowArrow(p_arrow), LaggedStart(*[FadeIn(j) for j in jobs], lag_ratio=0.12), run_time=0.9)
            self.play(LaggedStart(*[j[0].animate.set_fill(OK_C, 0.3).set_stroke(OK_C) for j in jobs[:5]],
                                  lag_ratio=0.15), FadeIn(tick, scale=1.3), run_time=1.0)
            vo.wait_until("The build job")
            self.play(FadeIn(wall), FadeIn(bricks), FadeIn(cd_box), FadeIn(cd_lab), run_time=0.6)
            imgs = VGroup(*[RoundedRectangle(width=0.3, height=0.24, corner_radius=0.04, stroke_color=CODE_C,
                                             stroke_width=2).set_fill(CODE_C, 0.6) for _ in range(3)])
            for k, im in enumerate(imgs):
                im.move_to(build.get_right() + RIGHT * 0.1 + UP * (k - 1) * 0.3)
            self.play(FadeIn(imgs), build[0].animate.set_fill(OK_C, 0.3).set_stroke(OK_C), run_time=0.4)
            self.play(*[im.animate.move_to([1.25, build.get_y() + (k - 1) * 0.3, 0]) for k, im in enumerate(imgs)],
                      run_time=0.9, rate_func=rush_into)
            self.play(*[im.animate.shift(LEFT * 0.25) for im in imgs], Indicate(wall, color=STALE_C), run_time=0.4)
            self.play(FadeIn(wall_lab), run_time=0.4)
            vo.wait_until("and nothing deploys")
            self.play(Indicate(cd_lab, color=S.GREY), run_time=0.6)
            vo.wait_until("That would need")
            self.play(FadeIn(keys, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("planned for")
            self.play(FadeIn(m5, shift=UP * 0.1), run_time=vo.remaining(0.6))

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
        self.wait(0.2)
