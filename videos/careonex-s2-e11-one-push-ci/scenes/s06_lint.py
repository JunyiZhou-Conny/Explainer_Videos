"""S06 · Spell-checkers for code (ThreeLenses). READ IN CODE ci.yml:29-42, ruff.toml:1-13, eslint.config.mjs:17-23,
.git-blame-ignore-revs:1-2; the snippet's real lines from 57f064b (experiment.py: import hashlib removed) and 032bcb1
(test_snapshot.py: the put lambda; cli.py: l -> subparser). TEAM NOTES the tally (Marco, 11-23) and the args finding.
MEASURED the blame of evaluation/careonex_compare_rerank.py:19-22 with and without the ignore file, and all checks
passing on b75a300.

1. Four lint steps; lint reads without running (illustration lines).  2. The lint lens over our real lines.
3. Format lens (not enforced until M5) and type lens (no type checker in CI).  4. Blame strip.
5. ESLint + lock check + compose check.  6. Quick check q3.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, GUESS_C, NARRATION, OK_C, PEOPLE, QUERY_C, course_tag, evidence_tag, journey,
                    mono, quick_check, sans, serif, stamp, terminal, text_panel)

SAY = NARRATION["S06"]
LINT_C = BAD_C
FORMAT_C = S.GREY
TYPE_C = S.PURPLE


def step_card(title_: str, sub: str, width: float = 2.95) -> VGroup:
    t = sans(title_, 24, S.WHITE)
    s = mono(sub, 20, S.GREY)
    inner = VGroup(t, s).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    if inner.width > width - 0.3:
        inner.scale_to_fit_width(width - 0.3)
    fr = RoundedRectangle(width=width, height=inner.height + 0.4, corner_radius=0.12, stroke_color=CODE_C,
                          stroke_width=2).set_fill(CODE_C, 0.06)
    inner.move_to(fr).align_to(fr, LEFT).shift(RIGHT * 0.15)
    g = VGroup(fr, inner)
    g.frame = fr
    return g


def squiggle(m, color=LINT_C) -> VMobject:
    x0, x1 = m.get_left()[0], m.get_right()[0]
    y = m.get_bottom()[1] - 0.06
    n = max(4, int((x1 - x0) / 0.12))
    pts = [[x0 + (x1 - x0) * i / n, y + (0.04 if i % 2 else -0.04), 0] for i in range(n + 1)]
    return VMobject(stroke_color=color, stroke_width=2.5).set_points_as_corners(pts)


def lens(target, label: str, color, buff: float = 0.18) -> VGroup:
    fr = RoundedRectangle(width=target.width + 2 * buff, height=target.height + 2 * buff, corner_radius=0.16,
                          stroke_color=color, stroke_width=4).set_fill(color, 0.07).move_to(target)
    lab = sans(label, 22, color, weight="BOLD")
    bg = RoundedRectangle(width=lab.width + 0.3, height=lab.height + 0.16, corner_radius=0.08, stroke_width=0
                          ).set_fill(S.BG, 1).move_to(lab)
    tag = VGroup(bg, lab).move_to(fr.get_corner(UL) + RIGHT * (lab.width / 2 + 0.45))
    g = VGroup(fr, tag)
    g.frame = fr
    return g


def code_badge(code: str, color=LINT_C) -> VGroup:
    t = mono(code, 20, S.WHITE)
    bg = RoundedRectangle(width=t.width + 0.24, height=t.height + 0.16, corner_radius=0.07, stroke_width=0
                          ).set_fill(color, 0.85).move_to(t)
    return VGroup(bg, t)


class ThreeLenses(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the lint job, and what lint is
        with self.voiceover(SAY[0]) as vo:
            jr = journey("lint", y=3.3, size=20)
            ct = course_tag("L9", "06:43")
            ct.move_to([6.4 - ct.width / 2, 2.7, 0])
            self.play(FadeIn(jr), FadeIn(ct), run_time=0.6)
            cards = VGroup(step_card("Ruff", "ruff check"), step_card("lock check", "uv lock --check"),
                           step_card("ESLint", "eslint static/"), step_card("compose config", "config -q")
                           ).arrange(RIGHT, buff=0.2).move_to([0, 1.65, 0])
            ctag = VGroup(mono("ci.yml:29-42", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            ctag.next_to(cards, DOWN, buff=0.15).align_to(cards, RIGHT)
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cards], lag_ratio=0.2), FadeIn(ctag),
                      run_time=1.4)
            vo.wait_until("Lint is a spell-checker")
            sc = serif("lint = a spell-checker for code", 32, QUERY_C).move_to([-2.6, 0.2, 0])
            self.play(Write(sc), run_time=0.9)
            ex = VGroup(mono("import os", 24), mono("print(totl)", 24), mono("x = 1; y = 2", 24)
                        ).arrange(DOWN, buff=0.38, aligned_edge=LEFT).move_to([-3.6, -1.75, 0])
            ill = evidence_tag("illustration").next_to(ex, DOWN, buff=0.25).align_to(ex, LEFT)
            self.play(FadeIn(ex), FadeIn(ill), run_time=0.5)
            vo.wait_until("It reads without")
            glass = VGroup(Circle(radius=0.32, stroke_color=S.WHITE, stroke_width=3),
                           Line([0.23, -0.23, 0], [0.5, -0.5, 0], color=S.WHITE, stroke_width=5))
            glass.move_to(ex.get_corner(UL) + LEFT * 0.4)
            norun = VGroup(sans("nothing is run", 22, S.GREY)).next_to(sc, DOWN, buff=0.2).align_to(sc, LEFT)
            self.play(FadeIn(glass), FadeIn(norun), run_time=0.4)
            self.play(glass.animate.move_to(ex.get_corner(DR) + RIGHT * 0.4), run_time=1.4)
            notes = [("F401", "an import you never use", "an import you never use", ex[0]),
                     ("F821", "a name that does not exist", "a name that does not exist", ex[1]),
                     ("E702", "two statements on one line", "two statements crammed", ex[2])]
            found = VGroup()
            for code, text, anchor, line in notes:
                vo.wait_until(anchor)
                b = code_badge(code).move_to([0.4, line.get_y(), 0])
                tx = serif(text, 24, S.WHITE).next_to(b, RIGHT, buff=0.2)
                sq = squiggle(line)
                if code == "F821":
                    sq = squiggle(line[6:10])
                if code == "E702":
                    sq = squiggle(line[3:4])
                self.play(Create(sq), FadeIn(b, shift=LEFT * 0.1), FadeIn(tx), run_time=0.6)
                found.add(sq, b, tx)
            self.play(FadeOut(glass), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the lint lens over our real lines
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(cards, ctag, sc, ex, ill, norun, found, ct)), run_time=0.6)
            lines = ["import hashlib",
                     "put = lambda key, body: s3.put_object(…)",
                     "l = sub.add_parser(name, help=help_)",
                     "def top_k() -> str: return 5"]
            snip = text_panel(lines, size=22, width=8.0)
            snip.move_to([-1.35, 1.0, 0])
            files = VGroup(mono("experiment.py", 20, S.GREY), mono("test_snapshot.py", 20, S.GREY),
                           mono("cli.py", 20, S.GREY), evidence_tag("illustration"))
            for f, r in zip(files, snip.rows):
                f.next_to(snip.bg, RIGHT, buff=0.4).set_y(r.get_y())
            head = VGroup(sans("OUR OWN CODE, BEFORE THE CLEAN-UP", 22, S.WHITE),
                          evidence_tag("code", "57f064b · 032bcb1")).arrange(RIGHT, buff=0.3)
            head.next_to(snip, UP, buff=0.55).align_to(snip, LEFT)
            self.play(FadeIn(head), FadeIn(snip), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.1) for f in files], lag_ratio=0.15), run_time=0.8)
            vo.wait_until("Ruff flags")
            L = lens(snip, "LINT · ruff", LINT_C)
            L.shift(LEFT * 9)
            self.add(L)
            self.play(L.animate.shift(RIGHT * 9), run_time=1.0)
            badges = VGroup()
            for i, (code, anchor) in enumerate([("F401", "the unused import"), ("E731", "the lambda given a name"),
                                                ("E741", "and a variable called l")]):
                vo.wait_until(anchor)
                b = code_badge(code).next_to(snip.bg, LEFT, buff=0.3).set_y(snip.rows[i].get_y())
                badges.add(b)
                self.play(FadeIn(b, shift=RIGHT * 0.1), snip.rows[i].animate.set_color(LINT_C), run_time=0.5)
            ell = VGroup(mono("l", 30, LINT_C), sans("vs", 22, S.GREY), mono("1", 30, S.WHITE), sans("vs", 22, S.GREY),
                         mono("I", 30, S.WHITE)).arrange(RIGHT, buff=0.2)
            ell.next_to(snip, DOWN, buff=0.3).align_to(snip, LEFT).shift(RIGHT * 0.3)
            self.play(FadeIn(ell, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("The fixes are")
            self.play(FadeOut(ell), run_time=0.3)
            gone = Line(snip.rows[0].get_left() + LEFT * 0.05, snip.rows[0].get_right() + RIGHT * 0.05,
                        color=LINT_C, stroke_width=4)
            self.play(Create(gone), run_time=0.4)
            self.play(snip.rows[0].animate.set_opacity(0.25), gone.animate.set_opacity(0.4),
                      badges[0].animate.set_opacity(0.3), run_time=0.4)
            new1 = mono("def put(key, body): return s3.put_object(…)", 22, OK_C).move_to(snip.rows[1], aligned_edge=LEFT)
            new2 = mono("subparser = sub.add_parser(name, help=help_)", 22, OK_C).move_to(snip.rows[2], aligned_edge=LEFT)
            for n in (new1, new2):
                if n.width > 7.6:
                    n.scale_to_fit_width(7.6).align_to(snip.rows[1], LEFT)
            new1.shift(UP * 0.5).set_opacity(0)
            new2.shift(UP * 0.5).set_opacity(0)
            self.play(FadeOut(snip.rows[1], shift=DOWN * 0.3), new1.animate.shift(DOWN * 0.5).set_opacity(1),
                      badges[1].animate.set_opacity(0.3), run_time=0.6)
            self.play(FadeOut(snip.rows[2], shift=DOWN * 0.3), new2.animate.shift(DOWN * 0.5).set_opacity(1),
                      badges[2].animate.set_opacity(0.3), run_time=0.6)
            row3 = snip.rows[3]
            snip.rows.remove(snip.rows[1], snip.rows[2])
            # the tally (on screen only)
            t1 = VGroup(mono("122", 30, LINT_C), sans("findings", 22, S.GREY)).arrange(RIGHT, buff=0.12)
            t2 = VGroup(mono("--fix", 24, S.WHITE), sans("removes", 22, S.GREY), mono("99", 30, OK_C)
                        ).arrange(RIGHT, buff=0.12)
            t3 = VGroup(mono("23", 30, QUERY_C), sans("by hand", 22, S.GREY)).arrange(RIGHT, buff=0.12)
            tally = VGroup(t1, Arrow(LEFT, RIGHT, color=S.GREY, stroke_width=3, tip_length=0.15).scale(0.4), t2,
                           Arrow(LEFT, RIGHT, color=S.GREY, stroke_width=3, tip_length=0.15).scale(0.4), t3
                           ).arrange(RIGHT, buff=0.25).move_to([-0.6, -1.6, 0])
            ttag = evidence_tag("notes", "Marco, 11-23 (on milestone3)").next_to(tally, DOWN, buff=0.2)
            self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.1) for m in tally], lag_ratio=0.25), FadeIn(ttag),
                      run_time=min(1.5, max(0.6, vo.remaining() - 0.2)))
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- not a formatter, not a type checker
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(tally, ttag)), L.animate.shift(RIGHT * 9).set_opacity(0), run_time=0.7)
            self.remove(L)
            F = lens(snip, "FORMAT", FORMAT_C).shift(LEFT * 9)
            self.add(F)
            self.play(F.animate.shift(RIGHT * 9), run_time=0.9)
            demo = VGroup(mono("d = {'k':1}", 24, S.GREY), Arrow(LEFT, RIGHT, color=S.GREY, stroke_width=3,
                                                                  tip_length=0.15).scale(0.4),
                          mono('d = {"k": 1}', 24, S.WHITE)).arrange(RIGHT, buff=0.25)
            dlab = serif("a formatter would re-space, re-quote:", 24, S.GREY)
            if dlab.width > 5.5:
                dlab.scale_to_fit_width(5.5)
            dblk = VGroup(dlab, demo).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            dblk.move_to([0.8 + dblk.width / 2, -0.75, 0])
            self.play(FadeIn(dblk), run_time=0.6)
            vo.wait_until("We turned formatting off")
            toml = text_panel(["[lint]", 'select = ["E", "F", "I"]', 'ignore = ["E501"]',
                               "# formatting is not enforced until M5"], size=20, colors={0: S.GREY, 3: S.GREY})
            tl = VGroup(mono("ruff.toml", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            tblk = VGroup(tl, toml).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            tblk.move_to([-6.3 + tblk.width / 2, -1.75, 0])
            st = stamp("not enforced until M5", S.GREY, size=22, angle=0.06).move_to([3.3, -1.85, 0]).set_z_index(4)
            self.play(FadeIn(tblk), FadeIn(st, scale=1.4), run_time=0.7)
            vo.wait_until("one hundred fifty-nine")
            files_n = VGroup(mono("159", 32, QUERY_C), sans("of", 22, S.GREY), mono("198", 32, S.WHITE),
                             sans("files would change", 22, S.GREY)).arrange(RIGHT, buff=0.15)
            files_n.move_to([0.8 + files_n.width / 2, -2.75, 0])
            fnt = evidence_tag("notes").next_to(files_n, DOWN, buff=0.12).align_to(files_n, LEFT)
            self.play(FadeIn(files_n), FadeIn(fnt), run_time=0.6)
            vo.wait_until("And it is not a type checker")
            self.play(FadeOut(VGroup(st, dblk, files_n, fnt)), F.animate.shift(RIGHT * 9).set_opacity(0),
                      run_time=0.7)
            self.remove(F)
            T = lens(snip, "TYPE CHECK", TYPE_C).shift(LEFT * 9)
            self.add(T)
            self.play(T.animate.shift(RIGHT * 9), run_time=0.9)
            hl = SurroundingRectangle(row3, color=TYPE_C, buff=0.06, corner_radius=0.06)
            why = serif("returns an int, promises a str", 24, TYPE_C).move_to([2.3, -1.3, 0])
            self.play(Create(hl), row3.animate.set_color(TYPE_C), FadeIn(why), run_time=0.7)
            vo.wait_until("nothing in CI")
            st2 = stamp("no type checker in CI", S.GREY, size=22, angle=0.08).next_to(why, DOWN, buff=0.35)
            self.play(FadeIn(st2, scale=1.4), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the blame strip
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(T, hl, why, st2, tblk, snip, new1, new2, gone, badges, files, head)),
                      run_time=0.7)
            fname = VGroup(mono("evaluation/careonex_compare_rerank.py", 22, S.WHITE),
                           evidence_tag("measured", "git blame")).arrange(RIGHT, buff=0.3).move_to([0, 2.5, 0])
            code_lines = ["from careonex_retrieve.rerank import (", "    cosine_similarity,",
                          "    lexical_cosine_scores,", "    titan_embed,"]
            ys = [1.55 - i * 0.55 for i in range(4)]
            nums = VGroup(*[mono(str(19 + i), 20, S.GREY_DARK).move_to([-5.9, y, 0]) for i, y in enumerate(ys)])
            code = VGroup(*[mono(c.replace(" ", " "), 22, S.WHITE).move_to([-1.0, y, 0], aligned_edge=LEFT)
                            for c, y in zip(code_lines, ys)])

            def who(name: str, date: str, color, note: str | None = None) -> VGroup:
                g = VGroup(mono(name, 20, color), mono(date, 20, S.GREY))
                if note:
                    g.add(mono(note, 20, S.GREY))
                return g.arrange(RIGHT, buff=0.15)

            blame = VGroup(*[who("Marco", "11-23", PEOPLE["Marco"], "ruff --fix").move_to([-3.4, y, 0])
                             for y in ys])
            col = RoundedRectangle(width=4.0, height=2.5, corner_radius=0.1, stroke_color=S.GREY_DARK,
                                   stroke_width=1.5).set_fill(S.GREY_DARKER, 1).move_to([-3.4, ys[0] - 0.82, 0])
            self.play(FadeIn(fname), FadeIn(col), FadeIn(nums), FadeIn(code), run_time=0.7)
            vo.wait_until("The clean-up landed")
            self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.1) for b in blame], lag_ratio=0.15), run_time=0.9)
            self.play(Indicate(blame, color=QUERY_C, scale_factor=1.03), run_time=0.7)
            vo.wait_until("A file called")
            ign = text_panel(["# ruff check --fix, the one-time lint auto-fix (PR #10)", "57f064b4bd4d…"], size=20,
                             colors={0: S.GREY, 1: QUERY_C})
            il = VGroup(mono(".git-blame-ignore-revs", 22, S.WHITE), evidence_tag("code", ":1-2")).arrange(RIGHT,
                                                                                                       buff=0.2)
            iblk = VGroup(il, ign).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([0, -1.9, 0])
            self.play(FadeIn(iblk, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("tells blame to skip")
            self.play(Indicate(ign.rows[1], color=QUERY_C), run_time=0.6)
            self.play(LaggedStart(*[b.animate.shift(UP * 0.35).set_opacity(0) for b in blame], lag_ratio=0.1),
                      run_time=0.8)
            real = VGroup(*[who("Nadir", "10-19", PEOPLE["Nadir"]).move_to([-3.4, y + 0.35, 0]).set_opacity(0)
                            for y in ys])
            self.add(real)
            vo.wait_until("so the real author")
            self.play(LaggedStart(*[r.animate.shift(DOWN * 0.35).set_opacity(1) for r in real], lag_ratio=0.12),
                      run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- ESLint, lock check, compose check
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(fname, col, nums, code, blame, real, iblk)), run_time=0.6)
            js = text_panel(["function handleTool(payload){",
                             "  const name=payload.name,",
                             "        args=payload.input||{},",
                             "        result=payload.result||{};",
                             "  …",
                             "}"], size=22)
            jl = VGroup(mono("app.js", 22, S.WHITE), sans("on milestone3", 20, S.GREY), evidence_tag("notes")
                        ).arrange(RIGHT, buff=0.2)
            jblk = VGroup(jl, js).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([-2.6, 0.6, 0])
            rules = VGroup(*[mono(r, 20, S.WHITE) for r in ("no-undef", "no-unused-vars", "no-redeclare",
                                                            "no-dupe-keys", "no-unreachable")])
            rchips = VGroup()
            for r in rules:
                bg = RoundedRectangle(width=r.width + 0.3, height=r.height + 0.2, corner_radius=0.1,
                                      stroke_color=CODE_C, stroke_width=2).set_fill(CODE_C, 0.12).move_to(r)
                rchips.add(VGroup(bg, r))
            rchips.arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            rh = VGroup(mono("eslint.config.mjs", 20, S.GREY), sans("5 rules", 22, S.WHITE)).arrange(DOWN, buff=0.08,
                                                                                                    aligned_edge=LEFT)
            rblk = VGroup(rh, rchips).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([4.3, 0.6, 0])
            vo.wait_until("ESLint does the same")
            self.play(FadeIn(jblk), run_time=0.7)
            vo.wait_until("with just five rules")
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in [rh, *rchips]], lag_ratio=0.15), run_time=1.0)
            vo.wait_until("On its first run")
            arow = js.rows[2]
            sq = squiggle(arow)
            self.play(arow.animate.set_color(LINT_C), Create(sq), Indicate(rchips[1], color=LINT_C), run_time=0.7)
            an = serif("args: assigned, never used", 24, LINT_C).next_to(js, DOWN, buff=0.2).align_to(js, LEFT)
            self.play(FadeIn(an), run_time=0.5)

            vo.wait_until("Two more checks")
            self.play(FadeOut(VGroup(jblk, rblk, sq, an)), run_time=0.6)
            t1 = terminal(["$ uv lock --check            # pyproject.toml edited, no uv lock",
                           "error: The lockfile at `uv.lock` needs to be updated",
                           "$ for d in src/*/ tests/integration tests/system; do uv lock --check …",
                           "11 ok"], title="lock check  ·  MEASURED 11-30", size=20, width=12.4,
                          colors={1: LINT_C, 3: OK_C})
            t1.move_to([0, 1.55, 0])
            t2 = terminal(["$ docker compose --profile pipeline --profile smoke config -q   ✓",
                           "$ … -f docker-compose.mock.yml --profile smoke config -q        ✓",
                           "$ … -f docker-compose.cloud.yml --profile smoke config -q       ✓",
                           "$ uvx ruff@0.16.9 check src evaluation tests",
                           "All checks passed!"], title="compose config · ruff · MEASURED 11-30", size=20,
                          width=12.4, colors={4: OK_C})
            t2.next_to(t1, DOWN, buff=0.3)
            for t, ttl in ((t1, "lock check · MEASURED 11-30"), (t2, "compose config · ruff · MEASURED 11-30")):
                t[2].become(sans(ttl, 20, S.GREY).move_to(t.bar))
            for r in t1.rows:
                r.set_opacity(0)
            for r in t2.rows:
                r.set_opacity(0)
            vo.wait_until("Every lock file")
            self.play(FadeIn(VGroup(*t1[0:3], t1.body.bg)), run_time=0.4)
            self.play(t1.rows[0].animate.set_opacity(1), run_time=0.3)
            self.play(t1.rows[1].animate.set_opacity(1), run_time=0.4)
            self.play(t1.rows[2].animate.set_opacity(1), run_time=0.3)
            self.play(t1.rows[3].animate.set_opacity(1), run_time=0.3)
            vo.wait_until("and our three Compose")
            self.play(FadeIn(VGroup(*t2[0:3], t2.body.bg)), run_time=0.4)
            for i in range(5):
                self.play(t2.rows[i].animate.set_opacity(1), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- quick check q3
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(t1, t2)), run_time=0.6)
            qc = quick_check("Would ruff catch retreive\ninside a URL string?", size=28).move_to([0, 1.9, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            src = 'url = "http://retrieve:8000/retreive"'
            line = mono(src, 28, S.WHITE).move_to([0, -0.4, 0])
            self.play(FadeIn(line), run_time=0.5)
            self.wait(2)
            vo.wait_until("No.")
            L2 = lens(line, "LINT · ruff", LINT_C, buff=0.25)
            self.play(FadeIn(L2), run_time=0.5)
            name_part = line[0:3]
            str_part = line[4:]
            tick = Text("✓", font_size=30, color=OK_C).next_to(name_part, DOWN, buff=0.25)
            nm = sans("a name: checked", 22, OK_C).next_to(tick, DOWN, buff=0.08)
            vo.wait_until("That is text")
            glow = SurroundingRectangle(str_part, color=S.WHITE, buff=0.06, corner_radius=0.06)
            tx = sans("text, not a name", 22, S.GREY).next_to(glow, DOWN, buff=0.35)
            self.play(FadeIn(tick), FadeIn(nm), Create(glow), FadeIn(tx), run_time=0.7)
            vo.wait_until("so a test")
            tt = serif("a test has to catch it", 30, QUERY_C).move_to([0, -2.6, 0])
            self.play(FadeIn(tt, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
