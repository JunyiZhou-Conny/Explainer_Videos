"""S10 · Integration: real pieces, fake cloud (IntegrationRig). READ IN CODE tests/integration/conftest.py:10-13,
22-44, 47-57, 60-65 (b75a300); tests/integration/fakes.py:13-25; tests/integration/test_voice_to_retrieve.py:25-30;
the bridge tests use FastAPI's TestClient (test_bridge_to_retrieve.py:70). MEASURED: 10 passed, 1 warning in 2.70s.

1. Part 2 title; the three grey jobs (integration, build, system) light one by one.
2. voice + retrieve, each green on its own unit tests, a "?" between them; both slide into one runner.
3. The rig: one runner > one pytest process > the real retrieve app on uvicorn in a background thread behind a PINK
   door (free port, 127.0.0.1); the voice agent's retrieval module pointed at it. Code panel conftest.py:28-44.
4. Four glosses (uvicorn, free port, background thread, daemon=True), each lighting its part of the rig.
5. The sieve (conftest.py:10-13); "real HTTP, JSON, validation, key check"; FakeBedrock plugs into _runtime with
   its diary (calls = []).
6. The first test: one YELLOW token over the real socket, one diary line. Contrast: TestClient -> bridge, no network.
7. Pyramid middle layer: 10 = 4 + 5 + 1; MEASURED terminal.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CODE_C, FAKE_C, LIB_C, NARRATION, NET_C, QUERY_C, BAD_C, check_chip, evidence_tag, fake_box,
                    journey, mono, pyramid, runner_box, sans, serif, tag_box, terminal, text_panel)

SAY = NARRATION["S10"]


def light(j: VGroup, names) -> list:
    anims = []
    for n in names:
        bg, t = j.hop[n]
        anims += [bg.animate.set_fill(S.WHITE, 0.95).set_stroke(S.WHITE), t.animate.set_color(S.BG)]
    return anims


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


def job_box(name: str, color=S.GREY_DARK) -> VGroup:
    t = mono(name, 24, S.GREY)
    r = RoundedRectangle(width=max(2.3, t.width + 0.5), height=0.75, corner_radius=0.12, stroke_color=color,
                         stroke_width=2.5).move_to(t)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def build_rig():
    """The IntegrationRig on the left half of the frame. Returns a dict of named parts."""
    p = {}
    runner = runner_box(width=6.5, height=5.75, sub="integration", size=20).move_to([-3.3, -0.4, 0])
    p["runner"] = runner
    proc = RoundedRectangle(width=6.1, height=4.95, corner_radius=0.14, stroke_color=CODE_C, stroke_width=2.5
                            ).move_to([-3.3, -0.72, 0])
    proc_lab = sans("ONE PYTEST PROCESS", 20, CODE_C).next_to(proc, UP, buff=0.06).align_to(proc, RIGHT)
    p["proc"] = VGroup(proc, proc_lab)
    # lanes: the tests (main thread) on top, the app (background thread) below
    lane_top = Line([-6.2, 0.35, 0], [-0.4, 0.35, 0], color=S.GREY_DARK, stroke_width=2)
    lane_dash = DashedVMobject(lane_top, num_dashes=40)
    main_lab = sans("main thread: the tests", 20, S.GREY).move_to([-1.9, 1.25, 0])
    bg_lab = sans("background thread", 20, S.GREY).next_to(lane_top, DOWN, buff=0.1).align_to(lane_top, RIGHT)
    p["lanes"] = VGroup(lane_dash, main_lab)
    p["bg_lab"] = bg_lab
    retr = tag_box("library", "retrieval", "voice agent", LIB_C, width=2.6, name_size=24, sub_size=20,
                   tag_size=20).move_to([-4.85, 1.15, 0])
    p["retrieval"] = retr
    app = tag_box("our code", "retrieve app", "FastAPI on uvicorn", CODE_C, width=2.75, name_size=24, sub_size=20,
                  tag_size=20).move_to([-1.75, -0.85, 0])
    p["app"] = app
    door = Rectangle(width=0.24, height=0.75, stroke_color=NET_C, stroke_width=2.5).set_fill(NET_C, 0.45)
    door.move_to(app.frame.get_left() + LEFT * 0.12)
    door_lab = VGroup(mono("free port", 20, NET_C), mono("127.0.0.1", 20, NET_C)).arrange(DOWN, buff=0.06,
                                                                                     aligned_edge=LEFT)
    door_lab.move_to([-6.0 + door_lab.width / 2, -1.25, 0])
    p["door"] = VGroup(door, door_lab)
    a0 = retr.frame.get_bottom() + DOWN * 0.04
    corner = np.array([a0[0], door.get_center()[1], 0])
    seg = Line(a0, corner, color=NET_C, stroke_width=4)
    arr = Arrow(corner + LEFT * 0.02, door.get_left(), buff=0.02, color=NET_C, stroke_width=4, tip_length=0.2,
                max_stroke_width_to_length_ratio=20)
    p["arrow"] = VGroup(seg, arr)
    p["path"] = [a0, corner, door.get_center(), app.frame.get_center()]
    sock = sans("real socket", 20, NET_C).next_to(seg, RIGHT, buff=0.1).shift(UP * 0.05)
    p["sock"] = sock
    return p


class IntegrationRig(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- part 2, three grey boxes left
        with self.voiceover(SAY[0]) as vo:
            ttl = VGroup(sans("PART 2", 24, S.GREY), serif("From real HTTP to a real browser", 44, S.WHITE)
                         ).arrange(DOWN, buff=0.2)
            self.play(FadeIn(ttl, shift=UP * 0.2), run_time=0.8)
            self.wait(0.4)
            ttl2 = VGroup(sans("PART 2", 20, S.GREY), serif("From real HTTP to a real browser", 30, S.WHITE)
                          ).arrange(RIGHT, buff=0.3).move_to([0, 2.55, 0])
            self.play(ReplacementTransform(ttl, ttl2), run_time=0.6)
            ttl = ttl2
            names = {"lint": [-4.6, 0.3], "unit": [-1.3, 1.2], "coverage": [2.0, 1.2],
                     "integration": [-1.3, 0.0], "build": [-1.3, -1.2], "system": [2.0, -1.2]}
            boxes = {}
            for n, (x, y) in names.items():
                boxes[n] = job_box(n).move_to([x, y - 0.4, 0])
            done = VGroup()
            for n in ("lint", "unit", "coverage"):
                boxes[n].frame.set_stroke(S.GREEN, 2.5)
                boxes[n].label.set_color(S.WHITE)
                done.add(check_chip("passed", "passed", size=20).next_to(boxes[n], DOWN, buff=0.08))
            edges = VGroup(*[Arrow(boxes[a].get_right(), boxes[b].get_left(), buff=0.1, color=S.GREY_DARK,
                                   stroke_width=2.5, tip_length=0.16)
                             for a, b in (("lint", "unit"), ("lint", "integration"), ("lint", "build"),
                                          ("unit", "coverage"), ("build", "system"))])
            self.play(FadeIn(VGroup(*boxes.values())), Create(edges), FadeIn(done), run_time=0.9)
            for n in ("integration", "build", "system"):
                vo.wait_until(n if n != "integration" else "integration,")
                self.play(boxes[n].frame.animate.set_stroke(S.WHITE, 3.5), boxes[n].label.animate.set_color(S.WHITE),
                          Indicate(boxes[n], color=S.WHITE, scale_factor=1.08), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- both green, still disagree?
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(ttl, *boxes.values(), edges, done)), run_time=0.5)
            jr = journey("integration", y=3.3, size=20)
            self.play(FadeIn(jr), run_time=0.4)
            v = tag_box("our code", "voice", "unit tests", CODE_C, width=2.6).move_to([-3.6, 0.6, 0])
            r = tag_box("our code", "retrieve", "unit tests", CODE_C, width=2.6).move_to([3.6, 0.6, 0])
            vc = check_chip("passed", "passed", size=20).next_to(v, DOWN, buff=0.15)
            rc = check_chip("passed", "passed", size=20).next_to(r, DOWN, buff=0.15)
            self.play(FadeIn(v, shift=RIGHT * 0.2), FadeIn(r, shift=LEFT * 0.2), run_time=0.6)
            self.play(FadeIn(vc, scale=0.8), FadeIn(rc, scale=0.8), run_time=0.5)
            # each tested against a fake neighbour
            fv = fake_box("retrieve", width=2.0, height=0.8, size=20).next_to(v, UP, buff=0.3)
            fr = fake_box("voice", width=2.0, height=0.8, size=20).next_to(r, UP, buff=0.3)
            self.play(FadeIn(fv, shift=DOWN * 0.1), FadeIn(fr, shift=DOWN * 0.1), run_time=0.6)

            vo.wait_until("so two services")
            q_arrow = Arrow(v.get_right(), r.get_left(), buff=0.25, color=NET_C, stroke_width=4)
            qm = mono("?", 48, NET_C).next_to(q_arrow, UP, buff=0.1)
            cap = serif("both green, still disagree?", 30, S.WHITE).move_to([0, -2.2, 0])
            self.play(GrowArrow(q_arrow), FadeIn(qm, scale=1.4), run_time=0.7)
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.5)

            vo.wait_until("Integration tests put")
            self.play(FadeOut(VGroup(fv, fr, cap, qm)), run_time=0.4)
            room = runner_box(width=7.6, height=2.7, sub="integration", size=20).move_to([0, -0.1, 0])
            self.play(FadeIn(room), run_time=0.5)
            self.play(VGroup(v, vc).animate.move_to([-1.9, -0.35, 0]), VGroup(r, rc).animate.move_to([1.9, -0.35, 0]),
                      q_arrow.animate.put_start_and_end_on([-0.55, 0.0, 0], [0.55, 0.0, 0]), run_time=1.0)
            one = serif("one room", 32, S.WHITE).next_to(room, DOWN, buff=0.25)
            self.play(FadeIn(one, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the rig
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(room, v, vc, r, rc, q_arrow, one)), run_time=0.5)
            P = build_rig()
            self.play(FadeIn(P["runner"]), run_time=0.4)
            self.play(Create(P["proc"][0]), FadeIn(P["proc"][1]), FadeIn(P["lanes"]), run_time=0.7)
            code = code_box(["port = _free_port()",
                               "server = uvicorn.Server(",
                               "  uvicorn.Config(retrieve_app.app,",
                               '    host="127.0.0.1", port=port))',
                               "thread = threading.Thread(",
                               "  target=server.run, daemon=True)",
                               "thread.start()",
                               "while not server.started:",
                               "  time.sleep(0.05)"], size=20)
            code.move_to([0.3 + code.width / 2, 0.75, 0])
            src = VGroup(mono("tests/integration/conftest.py:28-44", 20, S.GREY)).next_to(code, DOWN, buff=0.12)
            src.align_to(code, LEFT)
            tag = evidence_tag("code").next_to(src, DOWN, buff=0.12).align_to(code, LEFT)
            self.play(FadeIn(code), FadeIn(src), FadeIn(tag), run_time=0.6)

            vo.wait_until("retrieve app")
            hl = SurroundingRectangle(VGroup(code.rows[1], code.rows[2], code.rows[3]), color=QUERY_C, buff=0.05, stroke_width=2)
            self.play(FadeIn(P["app"], shift=UP * 0.2), Create(hl), run_time=0.7)
            vo.wait_until("on a spare port")
            hl2 = SurroundingRectangle(code.rows[0], color=QUERY_C, buff=0.05, stroke_width=2)
            self.play(FadeIn(P["door"]), ReplacementTransform(hl, hl2), run_time=0.6)
            vo.wait_until("in a background thread")
            hl3 = SurroundingRectangle(VGroup(code.rows[4], code.rows[6]), color=QUERY_C, buff=0.05, stroke_width=2)
            self.play(FadeIn(P["bg_lab"]), P["lanes"][0].animate.set_stroke(S.WHITE),
                      ReplacementTransform(hl2, hl3), run_time=0.6)
            vo.wait_until("Then it points")
            self.play(FadeIn(P["retrieval"], shift=DOWN * 0.2), FadeOut(hl3), run_time=0.6)
            self.play(Create(P["arrow"]), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- four glosses
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(code, src, tag)), run_time=0.5)
            gl = [("uvicorn", "the program that makes a FastAPI\napp answer on a port", P["app"]),
                  ("free port", "a numbered door on this machine\nnobody else is using", P["door"][0]),
                  ("background thread", "a second worker inside\nthe same program", P["bg_lab"]),
                  ("daemon=True", "it stops when the test\nprogram stops", P["proc"][0])]
            items = VGroup()
            for term, meaning, _ in gl:
                it = VGroup(mono(term, 24, S.WHITE), serif(meaning, 24, S.GREY)).arrange(DOWN, buff=0.08,
                                                                                         aligned_edge=LEFT)
                items.add(it)
            items.arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to([3.4, -0.35, 0])
            anchors = ["Uvicorn is", "A free port", "A background thread", "and daemon"]
            for (term, meaning, target), it, a in zip(gl, items, anchors):
                vo.wait_until(a)
                self.play(FadeIn(it, shift=LEFT * 0.15), Indicate(target, color=QUERY_C, scale_factor=1.04),
                          run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the sieve, FakeBedrock and its diary
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(items), run_time=0.4)
            shell = sans("your shell", 20, S.GREY).move_to([3.4, 2.45, 0])
            sieve = DashedVMobject(Line([0.9, 0.2, 0], [5.9, 0.2, 0], color=S.WHITE, stroke_width=4), num_dashes=24)
            sv_lab = mono("conftest.py:10-13", 20, S.GREY).next_to(sieve, DOWN, buff=0.12).align_to(sieve, RIGHT)
            self.play(FadeIn(shell), Create(sieve), FadeIn(sv_lab), run_time=0.6)
            drops = VGroup(*[mono(n, 20, QUERY_C) for n in ("AWS_PROFILE", "CAREONEX_API_KEY",
                                                              "CAREONEX_RETRIEVE_RERANK")])
            drops.arrange(DOWN, buff=0.18).move_to([3.4, 1.35, 0])
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.2) for d in drops], lag_ratio=0.2), run_time=0.8)
            self.play(drops.animate.shift(DOWN * 0.35), run_time=0.4)
            xs = VGroup(*[Line(d.get_left() + LEFT * 0.05, d.get_right() + RIGHT * 0.05, color=BAD_C, stroke_width=4)
                          for d in drops])
            self.play(Create(xs), drops.animate.set_color(BAD_C), run_time=0.5)
            self.play(FadeOut(VGroup(drops, xs), shift=UP * 0.3), run_time=0.5)

            vo.wait_until("Real HTTP")
            reals = VGroup(*[chip_white(t) for t in ("real HTTP", "real JSON", "real validation", "real key check")])
            reals.arrange_in_grid(rows=2, cols=2, buff=(0.25, 0.25)).move_to([3.35, -1.1, 0])
            self.play(LaggedStart(*[FadeIn(c, scale=0.9) for c in reals], lag_ratio=0.2), run_time=1.2)

            vo.wait_until("Only Bedrock")
            self.play(FadeOut(VGroup(shell, sieve, sv_lab, reals)), run_time=0.4)
            fb = fake_box("FakeBedrock", width=2.6, height=0.95, size=22).move_to([-1.75, -2.3, 0])
            plug = Line(P["app"].frame.get_bottom(), fb.frame.get_top(), color=FAKE_C, stroke_width=3)
            plug_lab = mono("_runtime", 20, FAKE_C).next_to(plug, RIGHT, buff=0.1)
            self.play(FadeIn(fb, shift=UP * 0.4), run_time=0.6)
            self.play(Create(plug), FadeIn(plug_lab), run_time=0.4)
            fk = code_box(["class FakeBedrock:",
                             "  def retrieve(self,",
                             "      knowledgeBaseId,",
                             "      retrievalQuery, ...):",
                             "    self.calls.append(",
                             '      retrievalQuery["text"])',
                             '    return {"retrievalResults":',
                             "            self.results}"], size=20,
                            t2c={"self.calls.append(": QUERY_C})
            fk.move_to([0.4 + fk.width / 2, 0.85, 0])
            fk_src = VGroup(mono("tests/integration/fakes.py:13-25", 20, S.GREY), evidence_tag("code")
                            ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).next_to(fk, DOWN, buff=0.12).align_to(fk, LEFT)
            self.play(FadeIn(fk), FadeIn(fk_src), run_time=0.6)

            vo.wait_until("keeps a diary")
            diary = diary_box().move_to([-4.7, -2.3, 0])
            self.play(FadeIn(diary, shift=RIGHT * 0.2), run_time=0.6)
            self.play(Indicate(VGroup(fk.rows[4], fk.rows[5]), color=QUERY_C, scale_factor=1.03), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- the first test; the in-process contrast
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(fk, fk_src)), run_time=0.4)
            tst = VGroup(mono("test_a_lookup_returns_", 20, S.WHITE), mono("  retrieves_passages", 20, S.WHITE),
                         mono("test_voice_to_retrieve.py:25-30", 20, S.GREY)).arrange(DOWN, buff=0.08,
                                                                                    aligned_edge=LEFT)
            tst.move_to([0.4 + tst.width / 2, 1.95, 0])
            self.play(FadeIn(tst), FadeIn(P["sock"]), run_time=0.5)
            tok = Dot(radius=0.12, color=QUERY_C).set_z_index(6).move_to(P["path"][0])
            path = VMobject().set_points_as_corners(P["path"])
            self.play(FadeIn(tok, scale=0.5), run_time=0.2)
            self.play(MoveAlongPath(tok, path), run_time=1.4, rate_func=linear)
            self.play(tok.animate.move_to(fb.frame.get_center()), run_time=0.5)
            line1 = mono('1. "<the query>"', 20, S.WHITE)
            diary.add_line(self, line1)
            back = VMobject().set_points_as_corners([fb.frame.get_center(), P["app"].frame.get_center()]
                                                    + P["path"][::-1][1:])
            self.play(tok.animate.set_color(S.WHITE), run_time=0.2)
            self.play(MoveAlongPath(tok, back), run_time=1.4, rate_func=linear)
            got = mono("3 passages back", 20, S.WHITE).move_to([-1.9, 0.72, 0])
            self.play(FadeOut(tok), FadeIn(got), run_time=0.4)

            vo.wait_until("One precision")
            bridge_t = mono("bridge tests", 22, S.GREY).move_to([3.4, 0.6, 0])
            tc = RoundedRectangle(width=2.1, height=0.75, corner_radius=0.12, stroke_color=S.WHITE, stroke_width=2)
            tc_lab = mono("TestClient", 22, S.WHITE).move_to(tc)
            tcg = VGroup(tc, tc_lab).move_to([1.75, -0.4, 0])
            br = tag_box("our code", "bridge.app", None, CODE_C, width=2.1, name_size=22, tag_size=20
                         ).move_to([5.05, -0.4, 0])
            call = Arrow(tcg.get_right(), br.get_left(), buff=0.08, color=S.WHITE, stroke_width=3, tip_length=0.18)
            no_net = serif("in-process: no network", 24, S.WHITE).next_to(VGroup(tcg, br), DOWN, buff=0.25)
            self.play(FadeIn(bridge_t), FadeIn(tcg), FadeIn(br), run_time=0.6)
            self.play(GrowArrow(call), FadeIn(no_net), run_time=0.6)

            vo.wait_until("The hop that crosses")
            self.play(Indicate(P["arrow"], color=NET_C, scale_factor=1.05), Indicate(P["sock"], color=NET_C),
                      run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- ten tests, under three seconds
        with self.voiceover(SAY[6]) as vo:
            rest = [m for m in self.mobjects if m is not jr]
            self.play(*[FadeOut(m) for m in rest], run_time=0.6)
            py = pyramid(width=5.6, height=3.6, labels=False).move_to([-3.4, -0.4, 0])
            lab_u = mono("unit · 653", 22, S.GREY).move_to(py.layer["unit"])
            lab_s = mono("system · 11", 20, S.GREY).next_to(py.layer["system"], RIGHT, buff=0.15)
            self.play(Create(py), FadeIn(lab_u), FadeIn(lab_s), run_time=1.0)
            mid = py.layer["integration"]
            lab_i = VGroup(mono("10", 28, S.BG).move_to(mid),
                           mono("integration", 22, S.WHITE).next_to(mid, RIGHT, buff=0.15))
            self.play(mid.animate.set_fill(LIB_C, 0.85).set_stroke(S.WHITE, 3), FadeIn(lab_i), run_time=0.8)
            rows = VGroup()
            for n, what in (("4", "voice → retrieve"), ("5", "bridge → voice → retrieve"),
                            ("1", "pipeline on moto's S3")):
                rows.add(VGroup(mono(n, 28, QUERY_C), mono(what, 22, S.WHITE)).arrange(RIGHT, buff=0.3))
            rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([2.9, 1.0, 0])
            sub = serif("extract → chunk → validate", 22, S.GREY).next_to(rows[2], DOWN, buff=0.1
                                                                         ).align_to(rows[2][1], LEFT)
            anchors = ["four from voice", "five through", "and one for"]
            for row, a in zip(rows, anchors):
                vo.wait_until(a)
                self.play(FadeIn(row, shift=LEFT * 0.2), run_time=0.5)
            self.play(FadeIn(sub), run_time=0.3)
            vo.wait_until("Together they")
            term = terminal(["$ uv run pytest tests/integration", "10 passed, 1 warning in 2.70s"], size=20,
                            colors={1: S.GREEN}).move_to([2.9, -1.75, 0])
            meas = evidence_tag("measured").next_to(term, DOWN, buff=0.15).align_to(term, RIGHT)
            self.play(FadeIn(term, shift=UP * 0.1), FadeIn(meas), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)


def chip_white(label: str) -> VGroup:
    t = mono(label, 22, S.WHITE)
    bg = RoundedRectangle(width=t.width + 0.35, height=t.height + 0.26, corner_radius=0.12, stroke_color=S.WHITE,
                          stroke_width=2).move_to(t)
    return VGroup(bg, t)


def diary_box() -> VGroup:
    """FakeBedrock's call log, a clipboard: title + 'calls = []' that turns into numbered lines."""
    frame = RoundedRectangle(width=3.0, height=1.25, corner_radius=0.1, stroke_color=FAKE_C, stroke_width=2
                             ).set_fill(S.GREY_DARKER, 1)
    clip_ = RoundedRectangle(width=0.8, height=0.16, corner_radius=0.05, stroke_width=0).set_fill(FAKE_C, 1)
    clip_.move_to(frame.get_top())
    head = sans("diary: bedrock.calls", 20, FAKE_C).next_to(frame.get_top(), DOWN, buff=0.18)
    empty = mono("[ ]", 22, S.WHITE).next_to(head, DOWN, buff=0.15)
    g = VGroup(frame, clip_, head, empty)
    g.frame, g.head, g.empty = frame, head, empty
    g.lines = VGroup()

    def add_line(scene, m: Mobject):
        if g.empty in g:
            scene.play(FadeOut(g.empty), run_time=0.2)
            g.remove(g.empty)
        if m.width > frame.width - 0.25:
            m.scale_to_fit_width(frame.width - 0.25)
        anchor = g.lines[-1] if len(g.lines) else g.head
        m.next_to(anchor, DOWN, buff=0.12).align_to(frame, LEFT).shift(RIGHT * 0.12)
        scene.play(FadeIn(m, shift=DOWN * 0.1), run_time=0.4)
        g.lines.add(m)
        g.add(m)
    g.add_line = add_line
    return g
