"""S14 · Birth certificates and recap (brief S13; set piece V-B BirthCertificates).

1. BirthCertificates: one row per folder (born ET, milestone badge, commit small, one-line "because") filling top to
   bottom while the ribbon cursor runs 10-04 → 11-26; a YELLOW reading box slides over the rows read aloud.
2. Recap: treemap in job colours with the lit call path; two springs → one river (a drop flows); the growth stairs;
   six recap lines tick in on the right.
3. "Test yourself": six questions, ~4.5 s each with a draining bar; end card.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BUILD_C, CODE_TOTAL, EARLY_STEPS, GUESS_C, JOB_C, LIVE_C, MEASURE_C, NARRATION, OK_C,
                    RECAP_QUESTIONS, ROUTE_C, TIPS, evidence_tag, hash_label, mark_ok, milestone_chip, mono, ribbon,
                    sans, serif, treemap)

SAY = NARRATION["S14"]

# folder, born (ET), badge, commit, because (shortened from the BRIEF's V-B table), because INFERRED?
ROWS = [
    ("data, extract, chunk, kb-sync", "10-04", "M2", "c7aa75f", "the library pipeline, as one import", True),
    ("src/retrieve, src/voice", "10-04", "M2", "c7aa75f", "the agent looks things up in retrieve", False),
    ("evaluation/", "10-16", "M2", "15fabb6", "Marco's RAG work brought its fixtures", False),
    ("src/validate", "10-19", "M2", "c3eb863", "catch surprises before a rebuild", False),
    ("src/web", "10-19", "M2", "804cb13", "a browser page instead of the laptop mic", False),
    ("workflows/tests.yml", "10-19", "M2", "57575f1", "offline tests for every service, each push", False),
    ("src/reranker", "11-06", "M3", "c132bdf", "M3 asks for a trained model", False),
    ("deploy/", "11-11", "M3", "dd459dd", "an image with the reranker baked in", False),
    ("providers/fake.py", "11-23", "M4", "eacd413", "a call with no AWS at all", False),
    ("tests/integration/", "11-23", "M4", "78f1e25", "voice → retrieve over real HTTP", False),
    ("tests/system/", "11-23", "M4", "3e4a552", "Playwright browser tests", False),
    ("workflows/ci.yml", "11-26", "M4", "efe1057", "lint, test and build on every push", False),
]
X_FOLDER, W_FOLDER = -6.4, 3.9
X_BORN, X_BADGE, X_COMMIT, X_BEC, W_BEC = -1.95, -0.95, 0.1, 0.95, 5.4
ROW_Y0, ROW_DY = 2.65, 0.42


def fit(m, w):
    if m.width > w:
        m.scale_to_fit_width(w)
    return m


def cert_row(i, row):
    folder, born, badge, commit, because, inferred = row
    y = ROW_Y0 - i * ROW_DY
    f = fit((sans if len(folder) > 24 else mono)(folder, 20, S.WHITE), W_FOLDER)
    f.move_to([X_FOLDER + f.width / 2, y, 0])
    b = mono(born, 20, S.YELLOW).move_to([X_BORN, y, 0])
    m = milestone_chip(badge, size=20).move_to([X_BADGE, y, 0])
    c = hash_label(commit, 20).move_to([X_COMMIT, y, 0])
    bc = fit(serif(because, 22, GUESS_C if inferred else S.WHITE), W_BEC)
    bc.move_to([X_BEC + bc.width / 2, y, 0])
    g = VGroup(f, b, m, c, bc)
    g.y = y
    return g


class Recap(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- birth certificates
        rb = ribbon(y=-3.15, size=22, cursor="10-04")
        heads = VGroup(sans("folder", 20, S.GREY).move_to([X_FOLDER + 0.4, 3.15, 0]),
                       sans("born", 20, S.GREY).move_to([X_BORN, 3.15, 0]),
                       sans("commit", 20, S.GREY).move_to([X_COMMIT, 3.15, 0]),
                       sans("because", 20, S.GREY).move_to([X_BEC + 0.45, 3.15, 0]))
        rule = Line([-6.4, 2.93, 0], [6.4, 2.93, 0], color=S.GREY_DARK, stroke_width=1.5)
        rows = [cert_row(i, r) for i, r in enumerate(ROWS)]
        hl = None

        def highlight(idx):
            ys = [rows[i].y for i in idx]
            top, bot = max(ys) + ROW_DY / 2, min(ys) - ROW_DY / 2
            return Rectangle(width=12.9, height=top - bot, stroke_color=S.YELLOW, stroke_width=2.5
                             ).set_fill(S.YELLOW, 0.07).move_to([0, (top + bot) / 2, 0])

        def show(idx, date, read=None):
            nonlocal hl
            anims = [rb.cursor.animate.move_to(rb.cursor_at(date))]
            self.play(*anims, run_time=0.6)
            self.play(LaggedStart(*[FadeIn(rows[i], shift=RIGHT * 0.25) for i in idx], lag_ratio=0.25),
                      run_time=0.5 + 0.2 * len(idx))
            if read is not None:
                box = highlight(read)
                if hl is None:
                    hl = box
                    self.play(Create(hl), run_time=0.4)
                else:
                    self.play(Transform(hl, box), run_time=0.4)

        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(rb), FadeIn(heads), Create(rule), run_time=0.8)
            mtag = VGroup(evidence_tag("measured"), evidence_tag("git"),
                          sans("purple = INFERRED", 20, GUESS_C)).arrange(RIGHT, buff=0.2)
            mtag.move_to([-6.4 + mtag.width / 2, -2.45, 0])
            self.play(FadeIn(mtag), run_time=0.4)
            vo.wait_until("Four of the library's five steps")
            show([0, 1], "10-04", [0, 1])
            vo.wait_until("Evaluation arrived")
            show([2], "10-16", [2])
            vo.wait_until("Web was born")
            show([3, 4, 5], "10-19", [4])
            vo.wait_until("The reranker came")
            show([6], "11-06", [6])
            show([7], "11-11")
            vo.wait_until("And the CI workflow")
            show([8, 9, 10], "11-23")
            show([11], "11-26", [11])
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- recap
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(rb, heads, rule, mtag, hl, *rows)), run_time=0.7)
            title = serif("To recap", 34, S.WHITE).move_to([2.6, 3.15, 0])
            self.play(FadeIn(title), run_time=0.4)
            lines_txt = ["3 jobs: build 15 % · answer 28 % · measure 52 %",
                         "≈ 28 % on the call path, ≈ 20 % runs",
                         "1 anatomy per service folder, 4 exceptions",
                         "2 springs, 1 river: 10-19 set the shape",
                         "M3 grew the measuring, M4 grew the proof",
                         "plan = owner · git = author · GitHub = merger"]
            lines = []
            for i, t in enumerate(lines_txt):
                tx = fit(sans(t, 24, S.WHITE), 6.6)
                ok = mark_ok(0.26)
                row = VGroup(ok, tx).arrange(RIGHT, buff=0.2)
                row.move_to([-1.0 + row.width / 2, 2.35 - i * 0.95, 0])
                lines.append(row)

            def tick(i):
                self.play(FadeIn(lines[i][1], shift=RIGHT * 0.2), Create(lines[i][0]), run_time=0.6)

            # treemap with the lit call path
            tm = treemap(rect=(-6.3, 0.35, -1.6, 3.25), color_by_job=True, size=20, show_numbers=False)
            for t in tm.tile.values():
                if len(t.label) and t.label[0].font_size < 19.5:
                    t.label.set_opacity(0)
            vo.wait_until("The code has three jobs")
            self.play(FadeIn(tm, lag_ratio=0.05), run_time=0.9)
            tick(0)
            vo.wait_until("About a quarter is on the call path")
            live = [n for n in tm.tile if n in ("src/voice", "src/retrieve", "src/web")]
            xs = [tm.cells[n][0] for n in live] + [tm.cells[n][2] for n in live]
            ys = [tm.cells[n][1] for n in live] + [tm.cells[n][3] for n in live]
            path = Rectangle(width=max(xs) - min(xs), height=max(ys) - min(ys), stroke_color=ROUTE_C,
                             stroke_width=5).move_to([(max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, 0])
            shade = VGroup(*[tm.tile[n].box.copy().set_fill(S.BG, 0.7).set_stroke(width=0)
                             for n in tm.tile if n not in live])
            self.play(Create(path), FadeIn(shade), run_time=0.8)
            tick(1)
            vo.wait_until("Every service folder has one anatomy")
            self.play(FadeOut(shade), FadeOut(path), run_time=0.5)
            tick(2)
            vo.wait_until("Two springs became one river")
            r1, r2 = Dot([-6.0, -0.3, 0], radius=0.11, color=S.GOLD), Dot([-6.0, -1.3, 0], radius=0.11, color=S.GOLD)
            mp = [-4.0, -0.8, 0]
            a1, a2 = Line(r1.get_center(), mp, color=S.GREY, stroke_width=3), Line(r2.get_center(), mp,
                                                                                    color=S.GREY, stroke_width=3)
            river = Line(mp, [-1.8, -0.8, 0], color=S.BLUE, stroke_width=6)
            lab = mono("10-19", 20, S.YELLOW).next_to(Dot(mp), UP, buff=0.2)
            self.play(FadeIn(r1), FadeIn(r2), Create(a1), Create(a2), run_time=0.6)
            d1, d2 = Dot(r1.get_center(), radius=0.08, color=S.BLUE), Dot(r2.get_center(), radius=0.08, color=S.BLUE)
            self.play(MoveAlongPath(d1, a1), MoveAlongPath(d2, a2), FadeIn(lab), run_time=0.8)
            self.play(Create(river), FadeOut(d2), d1.animate.move_to([-1.8, -0.8, 0]), run_time=0.8)
            self.play(FadeOut(d1), run_time=0.2)
            tick(3)
            vo.wait_until("November grew the measuring")
            pts = EARLY_STEPS + [(h, d, c, t) for h, d, c, t in TIPS.values()]
            names = [None, None, None, "M2", "M3", "M4"]
            x0, x1, y0, hgt = -6.1, -1.9, -3.25, 1.35
            step_w = (x1 - x0) / len(pts)
            corners = [[x0, y0, 0]]
            labs = VGroup()
            for k, (_, _, code, _) in enumerate(pts):
                y = y0 + hgt * code / CODE_TOTAL
                corners += [[x0 + k * step_w, y, 0], [x0 + (k + 1) * step_w, y, 0]]
                if names[k]:
                    labs.add(mono(names[k], 20, S.WHITE).move_to([x0 + (k + 0.5) * step_w, y + 0.22, 0]))
            stairs = VMobject(stroke_color=MEASURE_C, stroke_width=4).set_points_as_corners(corners)
            self.play(Create(stairs), run_time=1.0)
            self.play(FadeIn(labs, lag_ratio=0.3), run_time=0.6)
            tick(4)
            vo.wait_until("And the plan names owners")
            tick(5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- test yourself
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
            ty = serif("Test yourself", 44, S.YELLOW).move_to([0, 0.6, 0])
            sub = sans("pause on each question, answer out loud · answers: exercises.md", 24, S.GREY)
            sub.next_to(ty, DOWN, buff=0.35)
            self.play(FadeIn(ty, scale=0.9), FadeIn(sub), run_time=0.8)
        self.play(ty.animate.scale(0.6).move_to([0, 3.05, 0]), FadeOut(sub), run_time=0.6)
        prev = None
        for i, q in enumerate(RECAP_QUESTIONS):
            num = mono(f"{i + 1} / {len(RECAP_QUESTIONS)}", 24, S.YELLOW)
            qt = fit(sans(q, 30, S.WHITE), 12.0)
            card = VGroup(num, qt).arrange(DOWN, buff=0.4).move_to([0, 0.4, 0])
            bar = Line([-4, -1.8, 0], [4, -1.8, 0], color=S.YELLOW, stroke_width=6)
            g = VGroup(card, bar)
            if prev is None:
                self.play(FadeIn(g, shift=UP * 0.2), run_time=0.5)
            else:
                self.play(FadeOut(prev, shift=UP * 0.2), FadeIn(g, shift=UP * 0.2), run_time=0.5)
            self.play(bar.animate(rate_func=linear).put_start_and_end_on([-4, -1.8, 0], [-3.99, -1.8, 0]),
                      run_time=4.0)
            prev = g
        end = VGroup(sans("next", 22, S.GREY), serif("E3 · from your mouth to Nova", 36, S.WHITE)
                     ).arrange(DOWN, buff=0.2).move_to([0, 0.3, 0])
        tip = hash_label("b75a300", 20).move_to([0, -1.0, 0])
        self.play(FadeOut(prev), FadeOut(ty), run_time=0.5)
        self.play(FadeIn(end, shift=UP * 0.2), FadeIn(tip), run_time=0.7)
        self.wait(2.0)
        self.play(FadeOut(end), FadeOut(tip), run_time=0.8)
