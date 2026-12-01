"""S12 · Eight images, no shelf (EightDishes). READ IN CODE .github/workflows/ci.yml:175-192 (efe1057: the
targets line, one gha cache scope per target), :208-209 (system: docker compose up --build); docker-compose.yml
(8 build: blocks; ingest uses careonex/data:local); deploy/retrieve/Dockerfile:1-3 (cross-encoder + one fine-tuned
model folder, not in targets); deploy/retrieve/README.md:95-96 (built by hand). MEASURED: config --services -> 9,
grep -c build: -> 8; grep login|push -> only line 1 (a comment) and line 9 (the push: trigger); secrets. -> 0.
INFERRED (PURPLE): the system job rebuilds retrieve and web without the build job's cache (settle: G1-d).

1. The build job's question; ci.yml:175-192 with the targets line highlighted.
2. EightDishes: the compose menu (9 services, 8 with build:, ingest shares data's plate); eight pots cook in
   parallel, each fed from its own drawer in GitHub's cache; MEASURED 9 / 8.
3. The ninth recipe, uncooked: deploy/retrieve/Dockerfile (built by hand).
4. The crates go to the ECR door: no key (no login), no push; they dissolve with the runner. Grep panel.
5. Inset: the system job's own kitchen rebuilds retrieve and web (INFERRED).
6. Quick check q5: an empty shelf.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, CODE_C, GUESS_C, NARRATION, QUERY_C, STORE_C, aws, behind_glass, course_tag,
                    evidence_tag, journey, mono, quick_check, runner_box, sans, serif, storage_strip, terminal,
                    text_panel)

SAY = NARRATION["S12"]
TARGETS = ["data", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice-smoke", "web"]
MENU = ["data", "ingest", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice-smoke", "web"]


def code_box(lines: list[str], size: float = 20, **kw) -> VGroup:
    """text_panel that keeps indentation (Text drops leading spaces, so shift each row by its indent)."""
    pnl = text_panel([ln.lstrip(" ") for ln in lines], size=size, **kw)
    cw = mono("M" * 20, size).width / 20
    for row, ln in zip(pnl.rows, lines):
        row.shift(RIGHT * cw * (len(ln) - len(ln.lstrip(" "))))
    need = pnl.rows.get_right()[0] + 0.25 - pnl.bg.get_left()[0]
    if need > pnl.bg.width:
        left = pnl.bg.get_left()
        pnl.bg.stretch_to_fit_width(need).move_to(left, aligned_edge=LEFT)
    return pnl


def pot(name: str, width: float = 2.05) -> VGroup:
    """A pot on the stove: a box with the image name and an empty progress bar along its bottom."""
    fr = RoundedRectangle(width=width, height=0.72, corner_radius=0.1, stroke_color=CODE_C, stroke_width=2.2)
    lab = mono(name, 20, S.WHITE).move_to(fr).shift(UP * 0.08)
    track = Rectangle(width=width - 0.3, height=0.08, stroke_width=0).set_fill(S.GREY_DARK, 1)
    track.next_to(fr.get_bottom(), UP, buff=0.1)
    g = VGroup(fr, lab, track)
    g.frame, g.label, g.track = fr, lab, track
    return g


def full(p: VGroup) -> Rectangle:
    """The pot's progress bar, full (built where the pot is now)."""
    return p.track.copy().set_fill(STORE_C, 1)


def drawer(name: str, width: float) -> VGroup:
    fr = RoundedRectangle(width=width, height=0.42, corner_radius=0.06, stroke_color=STORE_C, stroke_width=1.8
                          ).set_fill(STORE_C, 0.15)
    t = mono(name, 20, S.WHITE).move_to(fr)
    if t.width > width - 0.15:
        t.scale_to_fit_width(width - 0.15)
    return VGroup(fr, t)


class EightDishes(VoiceScene):
    def construct(self):
        jr = journey("build", y=3.3, size=20)
        # 1 ---------------------------------------------------------------- the question, the job
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(jr), run_time=0.4)
            code = code_box(["build:",
                             "  needs: lint",
                             "  runs-on: ubuntu-latest",
                             "  steps:",
                             "    - uses: actions/checkout@v4",
                             "    - uses: docker/setup-buildx-action@v3",
                             "    - run: |",
                             '        targets="data extract chunk validate',
                             '          kb-sync retrieve voice-smoke web"',
                             "        docker buildx bake -f docker-compose.yml",
                             "          … $targets"], size=20)
            code.move_to([-1.0, 0.2, 0])
            src = VGroup(mono("ci.yml:175-192", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            src.next_to(code, DOWN, buff=0.12).align_to(code, LEFT)
            ct = course_tag("L21", "12:36")
            ct.move_to([6.4 - ct.width / 2, 2.6, 0])
            self.play(FadeIn(code), FadeIn(src), FadeIn(ct), run_time=0.6)
            hl = SurroundingRectangle(VGroup(code.rows[7], code.rows[8]), color=QUERY_C, buff=0.06, stroke_width=2.5)
            self.play(Create(hl), run_time=0.5)
            vo.wait_until("does every image")
            q = serif("does every image build from a clean clone?", 28, S.WHITE).move_to([0, -3.0, 0])
            self.play(FadeIn(q, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- eight pots, eight drawers
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(code, src, hl, q, ct)), run_time=0.5)
            strip = storage_strip(width=12.6, height=1.05, size=20).move_to([0, 2.05, 0])
            strip[1].next_to(strip[0], UP, buff=0.04).align_to(strip[0], LEFT)
            strip_lab = sans("GitHub's cache", 20, STORE_C).next_to(strip[0], UP, buff=0.04).align_to(
                strip[0], RIGHT)
            dw = 12.6 / 4 - 0.25
            drawers = VGroup(*[drawer(n, dw) for n in TARGETS]).arrange_in_grid(rows=2, cols=4, buff=(0.25, 0.08))
            drawers.move_to(strip[0])
            kitchen = runner_box(width=10.3, height=4.5, sub="build", size=20).move_to([-1.35, -1.1, 0])
            self.play(FadeIn(kitchen), run_time=0.5)
            # the menu: the compose file, 9 services
            rows = VGroup(*[mono(n, 20, S.WHITE) for n in MENU]).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            mhead = mono("docker-compose.yml", 20, S.GREY)
            menu_in = VGroup(mhead, rows).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            menu_fr = RoundedRectangle(width=menu_in.width + 0.35, height=menu_in.height + 0.3, corner_radius=0.1,
                                       stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            menu_in.move_to(menu_fr)
            menu = VGroup(menu_fr, menu_in).move_to([-4.75, -1.2, 0])
            self.play(FadeIn(menu, shift=RIGHT * 0.2), run_time=0.6)
            ingest_row = rows[1]
            ingest_row.set_color(S.GREY)
            pots = VGroup(*[pot(n) for n in TARGETS])
            pots.arrange_in_grid(rows=3, cols=3, buff=(0.22, 0.22)).move_to([0.4, -0.75, 0])
            bake = mono("docker buildx bake", 20, QUERY_C).next_to(pots, UP, buff=0.2).align_to(pots, RIGHT)
            # the menu rows fly to their pots (ingest has no build:)
            flights = []
            for i, n in enumerate(TARGETS):
                src_row = rows[MENU.index(n)]
                flights.append(TransformFromCopy(src_row, pots[i]))
            self.play(FadeIn(bake), LaggedStart(*flights, lag_ratio=0.08), run_time=1.6)

            vo.wait_until("which cooks all eight")
            fills0 = [full(p).stretch_to_fit_width(0.01).align_to(p.track, LEFT) for p in pots]
            for f in fills0:
                self.add(f)
            speeds = [0.6, 0.8, 0.55, 0.65, 0.5, 1.0, 0.75, 0.9]
            self.play(*[Transform(f0, full(p), rate_func=lambda t, k=k: min(1.0, t / k))
                        for f0, p, k in zip(fills0, pots, speeds)], run_time=3.0)
            fills = VGroup(*fills0)

            vo.wait_until("Each image gets")
            self.play(FadeIn(strip), FadeIn(strip_lab), LaggedStart(*[FadeIn(d) for d in drawers], lag_ratio=0.06),
                      run_time=0.8)
            own = mono("each image gets its own drawer", 20, STORE_C).move_to([3.0, 1.33, 0])
            # ingredients down, leftovers back up
            toks = VGroup(*[Square(0.14, stroke_width=0).set_fill(STORE_C, 1).move_to(d) for d in drawers])
            self.play(FadeIn(toks), FadeIn(own), run_time=0.3)
            self.play(*[t.animate.move_to(p.frame.get_center() + RIGHT * 0.75) for t, p in zip(toks, pots)],
                      run_time=1.0)
            self.play(*[t.animate.move_to(d) for t, d in zip(toks, drawers)], run_time=1.0)
            self.play(FadeOut(toks), run_time=0.3)

            vo.wait_until("Eight images from nine")
            plate = mono("→ data", 20, QUERY_C).next_to(ingest_row, RIGHT, buff=0.15)
            share = serif("ingest shares\ndata's plate", 22, S.GREY).next_to(menu, UP, buff=0.12).align_to(menu, LEFT)
            self.play(FadeIn(plate), FadeIn(share), run_time=0.6)
            term = terminal(["$ … config --services | wc -l   9",
                             "$ … config | grep -c build:     8"], size=20)
            term.move_to([0.4, -2.6, 0])
            meas = evidence_tag("measured").move_to([5.1, -2.6, 0])
            self.play(FadeOut(share), FadeIn(term, shift=UP * 0.1), FadeIn(meas), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the ninth recipe, uncooked
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(term, meas)), run_time=0.4)
            rec = VGroup(mono("deploy/retrieve/Dockerfile", 22, S.WHITE),
                         serif("the image M3 deployed: retrieve +", 22, S.GREY),
                         serif("cross-encoder + a model folder baked in", 22, S.GREY)
                         ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            rfr = DashedVMobject(RoundedRectangle(width=rec.width + 0.4, height=rec.height + 0.35, corner_radius=0.1,
                                                  stroke_color=S.GREY, stroke_width=2).move_to(rec), num_dashes=50)
            recipe = VGroup(rfr, rec).move_to([0.2, -2.6, 0])
            self.play(FadeIn(recipe, shift=UP * 0.2), run_time=0.6)
            vo.wait_until("That one was built")
            nb = VGroup(sans("NOT BUILT IN CI", 20, S.GREY), serif("built by hand", 22, S.GREY),
                        mono("README.md:95-96", 20, S.GREY)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            nb.move_to([5.25, -2.55, 0])
            self.play(FadeIn(nb), FadeOut(own), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- no login, no push: gone with the runner
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(recipe, nb)), run_time=0.4)
            # pots become finished crates
            self.play(*[p.frame.animate.set_stroke(STORE_C).set_fill(STORE_C, 0.35) for p in pots],
                      FadeOut(fills), *[FadeOut(p.track) for p in pots], run_time=0.6)
            ecr_box = aws("ECR", "the shelf", "registry", width=2.3)
            ecr = behind_glass(ecr_box, opacity=0.6).move_to([5.25, -0.45, 0])
            ecr_box.frame.set_fill(AWS_C, 0.06)
            self.play(FadeIn(ecr), run_time=0.5)
            vo.wait_until("There is no login")
            crates = VGroup(*[VGroup(p.frame, p.label) for p in pots])
            self.play(crates.animate.shift(RIGHT * 0.35), run_time=0.6)
            lock = VGroup(Circle(radius=0.16, stroke_color=BAD_C, stroke_width=3),
                          Line([-0.2, -0.2, 0], [0.2, 0.2, 0], color=BAD_C, stroke_width=3))
            lock.next_to(ecr, UP, buff=0.15)
            nologin = sans("no login step", 20, BAD_C).next_to(lock, UP, buff=0.1)
            self.play(FadeIn(lock), FadeIn(nologin), run_time=0.4)
            vo.wait_until("no push")
            nopush = sans("no push step", 20, BAD_C).next_to(ecr, DOWN, buff=0.15)
            self.play(FadeIn(nopush), Wiggle(crates, scale_value=1.03), run_time=0.7)
            vo.wait_until("and no secret")
            grep = terminal(['$ grep -n "login\\|push" ci.yml',
                             "1:  # … (a comment)",
                             "9:    push:   (the trigger)",
                             '$ grep -c "secrets\\." ci.yml',
                             "0"], size=20, colors={4: QUERY_C})
            grep.move_to([0.4, -1.0, 0])
            gm = evidence_tag("measured").next_to(grep, DOWN, buff=0.12).align_to(grep, RIGHT)
            self.play(crates.animate.set_opacity(0.25), FadeIn(grep, shift=UP * 0.1), FadeIn(gm), run_time=0.6)
            vo.wait_until("The images vanish")
            self.play(FadeOut(VGroup(grep, gm)), crates.animate.set_opacity(1), run_time=0.4)
            np.random.seed(3)
            dots = VGroup(*[Dot(radius=0.04, color=S.WHITE).move_to(
                kitchen.frame.get_center() + np.array([np.random.uniform(-4.5, 4.5), np.random.uniform(-2.2, 2.2), 0]))
                for _ in range(60)])
            self.play(FadeOut(VGroup(kitchen, crates, menu, plate, bake)), FadeIn(dots), run_time=0.8)
            self.play(*[d.animate.shift(UP * np.random.uniform(0.3, 1.0)).set_opacity(0) for d in dots], run_time=0.8)
            self.remove(dots)
            vo.wait_until("That is the line")
            ci = VGroup(sans("CI", 28, S.WHITE), serif("build, test", 24, S.GREY)).arrange(DOWN, buff=0.08)
            cd = VGroup(sans("CD", 28, S.GREY_DARK), serif("push, deploy (M5)", 24, S.GREY_DARK)).arrange(DOWN,
                                                                                                    buff=0.08)
            ci.move_to([-2.5, -0.6, 0])
            cd.move_to([1.5, -0.6, 0])
            line = DashedLine([-0.5, 0.4, 0], [-0.5, -1.6, 0], color=S.WHITE, stroke_width=3)
            self.play(FadeIn(ci), Create(line), FadeIn(cd), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the system job's own kitchen
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(ci, cd, line, lock, nologin, nopush, strip, strip_lab, drawers)), run_time=0.5)
            sk = runner_box(width=6.4, height=3.3, sub="system", size=20).move_to([-2.6, 0.2, 0])
            cmd = mono("docker compose up --build", 22, QUERY_C).next_to(sk.tag, DOWN, buff=0.25).align_to(sk.tag, LEFT)
            sp = VGroup(pot("retrieve"), pot("web")).arrange(RIGHT, buff=0.4).next_to(cmd, DOWN, buff=0.35)
            sp.align_to(cmd, LEFT)
            src = VGroup(mono("ci.yml:208-209", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            src.next_to(sk, DOWN, buff=0.15).align_to(sk, LEFT)
            demo = serif("same as  just demo  on your laptop", 24, S.GREY).next_to(src, DOWN, buff=0.15).align_to(
                src, LEFT)
            self.play(FadeIn(sk), FadeIn(cmd), FadeIn(src), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.15) for p in sp], lag_ratio=0.3), FadeIn(demo),
                      run_time=0.7)
            vo.wait_until("As far as we can tell")
            f0 = [full(p).stretch_to_fit_width(0.01).align_to(p.track, LEFT) for p in sp]
            self.add(*f0)
            self.play(*[Transform(a, full(p)) for a, p in zip(f0, sp)], run_time=2.5, rate_func=linear)
            nodrawer = VGroup(Square(0.4, stroke_color=STORE_C, stroke_width=2).set_fill(STORE_C, 0.1),
                              sans("no drawer", 20, STORE_C)).arrange(RIGHT, buff=0.15)
            nodrawer.next_to(sk, RIGHT, buff=0.4).shift(UP * 0.7)
            strike = Line(nodrawer[0].get_corner(DL), nodrawer[0].get_corner(UR), color=BAD_C, stroke_width=3)
            inf = evidence_tag("inferred").next_to(nodrawer, DOWN, buff=0.3).align_to(nodrawer, LEFT)
            inf_note = VGroup(serif("without the build job's cache", 22, GUESS_C),
                              serif("(a log count, G1-d, settles it)", 22, GUESS_C)).arrange(DOWN, buff=0.06,
                                                                                         aligned_edge=LEFT)
            inf_note.next_to(inf, DOWN, buff=0.12).align_to(inf, LEFT)
            self.play(FadeIn(nodrawer), Create(strike), FadeIn(inf), FadeIn(inf_note), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- quick check q5
        with self.voiceover(SAY[5]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not jr], run_time=0.5)
            qc = quick_check("After a green run, where is\nthe retrieve image CI built?", size=28).move_to([0, 1.6, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Nowhere")
            shelf_box = aws("ECR", "the shelf", "empty", width=2.6)
            shelf = behind_glass(shelf_box, opacity=0.6).move_to([-2.6, -1.3, 0])
            shelf_box.frame.set_fill(AWS_C, 0.06)
            shelf_line = Line([-4.0, -2.0, 0], [-1.2, -2.0, 0], color=AWS_C, stroke_width=3).set_opacity(0.5)
            ans = VGroup(serif("Nowhere.", 34, S.WHITE),
                         serif("thrown away with the runner", 26, S.GREY)).arrange(DOWN, buff=0.12,
                                                                                    aligned_edge=LEFT)
            ans.move_to([2.4, -1.3, 0])
            self.play(FadeIn(shelf), Create(shelf_line), run_time=0.5)
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
