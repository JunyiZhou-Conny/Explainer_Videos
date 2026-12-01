"""S11 · Two names, one key; one question, two searches (IntegrationRig, beats). READ IN CODE
tests/integration/test_voice_to_retrieve.py:33-40 (b75a300); tests/integration/test_bridge_to_retrieve.py:68-93
(:88-91 the two searches); src/retrieve/careonex_retrieve/api/auth.py; src/voice/careonex_voice/knowledge/
retrieval.py:30-36. MEASURED: the drift experiment (header renamed in the client and its unit test:
voice client 4 passed, retrieve auth 5 passed, integration 2 failed / 8 passed).

1. Setup card; the rig's three layers: variable (may differ), header (must match), value (must match).
2. Beat 1: the server has the key, the client does not: token bounces with 401; the diary stays empty.
3. Beat 2: the client gets integration-key: the passage comes back (200).
4. Each side's unit test checks its own copy of the header.
5. The drift experiment: only the client's header changes; both unit suites green, two integration tests red.
6. The diary counts searches: MLTSS named -> two searches; no program -> one.
7. Ponder P3.  8. Answer: the two integration tests; the two unit copies with a "≠".
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (BAD_C, CODE_C, FAKE_C, LIB_C, NARRATION, NET_C, QUERY_C, PRACTICE_KEY, chip, evidence_tag,
                    fake_box, journey, mono, sans, serif, status_badge, sticky, tag_box, terminal, text_panel)

SAY = NARRATION["S11"]
Y = 0.4                      # the arrow's height
CL_X, SV_X = -4.6, 4.2       # client and server centres


def small_tag(label: str, color=S.GREY) -> VGroup:
    t = sans(label, 20, color)
    bg = RoundedRectangle(width=t.width + 0.26, height=t.height + 0.18, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5).move_to(t)
    return VGroup(bg, t)


def diary_box() -> VGroup:
    """FakeBedrock's call log (a clipboard)."""
    frame = RoundedRectangle(width=3.2, height=1.35, corner_radius=0.1, stroke_color=FAKE_C, stroke_width=2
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
        anchor = g.lines[-1] if len(g.lines) else g.head
        m.next_to(anchor, DOWN, buff=0.1).align_to(frame, LEFT).shift(RIGHT * 0.15)
        scene.play(FadeIn(m, shift=DOWN * 0.1), run_time=0.35)
        g.lines.add(m)
        g.add(m)
    g.add_line = add_line
    return g


def unit_card(line: str, src: str) -> VGroup:
    a = mono(line, 22, S.WHITE)
    b = mono(src, 20, S.GREY)
    inner = VGroup(sans("UNIT TEST · ITS OWN COPY", 20, CODE_C), a, b).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    fr = RoundedRectangle(width=inner.width + 0.35, height=inner.height + 0.3, corner_radius=0.1,
                          stroke_color=CODE_C, stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to(inner)
    g = VGroup(fr, inner)
    g.frame, g.line = fr, a
    return g


def code_line(text: str) -> VGroup:
    p = text_panel([text], size=20)
    return p.move_to([0, -2.95, 0])


class TwoAndTwo(VoiceScene):
    def construct(self):
        jr = journey("integration", y=3.3, size=20)
        # 1 ---------------------------------------------------------------- setup card, the three layers
        with self.voiceover(SAY[0]) as vo:
            self.add(jr)
            card = VGroup(
                VGroup(serif("retrieve keeps its key in", 28, S.WHITE), mono("CAREONEX_API_KEY", 26, QUERY_C)
                       ).arrange(RIGHT, buff=0.2),
                VGroup(serif("the voice agent sends it from", 28, S.WHITE),
                       mono("CAREONEX_RETRIEVE_API_KEY", 26, QUERY_C)).arrange(RIGHT, buff=0.2),
                VGroup(serif("in the header", 28, S.WHITE), mono("x-api-key", 26, NET_C)).arrange(RIGHT, buff=0.2),
            ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            cfr = RoundedRectangle(width=card.width + 0.6, height=card.height + 0.5, corner_radius=0.14,
                                   stroke_color=S.GREY, stroke_width=2).move_to(card)
            setup = VGroup(cfr, card).move_to([0, 0.3, 0])
            self.play(FadeIn(setup, scale=0.95), run_time=0.7)
            vo.wait_until("Retrieve keeps")
            self.wait(1.2)
            self.play(FadeOut(setup), run_time=0.4)
            # the rig
            client = tag_box("library", "retrieval", "voice agent", LIB_C, width=2.8).move_to([CL_X, Y, 0])
            server = tag_box("our code", "retrieve app", "key check", CODE_C, width=2.8).move_to([SV_X, Y, 0])
            door = Rectangle(width=0.24, height=0.75, stroke_color=NET_C, stroke_width=2.5).set_fill(NET_C, 0.45)
            door.move_to(server.frame.get_left() + LEFT * 0.12)
            arr = Arrow(client.frame.get_right(), door.get_left(), buff=0.05, color=NET_C, stroke_width=4,
                        tip_length=0.2)
            self.play(FadeIn(client), FadeIn(server), FadeIn(door), GrowArrow(arr), run_time=0.8)
            s_st = sticky("CAREONEX_API_KEY", PRACTICE_KEY).move_to([SV_X, 2.0, 0])
            c_st = sticky("CAREONEX_RETRIEVE_API_KEY", PRACTICE_KEY).move_to([-4.3, 2.0, 0])
            self.play(FadeIn(s_st, shift=DOWN * 0.15), run_time=0.5)
            vo.wait_until("and the voice agent")
            self.play(FadeIn(c_st, shift=DOWN * 0.15), run_time=0.5)
            vo.wait_until("in a header")
            h_cl = mono("x-api-key", 22, NET_C).move_to([-2.2, Y + 0.32, 0])
            h_sv = mono("x-api-key", 22, NET_C).move_to([1.5, Y + 0.32, 0])
            self.play(FadeIn(h_cl, shift=UP * 0.1), FadeIn(h_sv, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("The variable names differ")
            t_var = VGroup(sans("names:", 20, S.GREY), small_tag("may differ")).arrange(RIGHT, buff=0.12)
            t_var.move_to([0.3, 2.22, 0])
            self.play(FadeIn(t_var), Indicate(VGroup(c_st.name, s_st.name), color=S.WHITE, scale_factor=1.04),
                      run_time=0.7)
            vo.wait_until("the header name")
            t_hdr = VGroup(sans("header:", 20, S.GREY), small_tag("must match", S.WHITE)).arrange(RIGHT, buff=0.12)
            t_hdr.move_to([-0.9, Y - 0.38, 0])
            self.play(FadeIn(t_hdr), Indicate(VGroup(h_cl, h_sv), color=NET_C), run_time=0.6)
            vo.wait_until("and the value")
            t_val = VGroup(sans("value:", 20, S.GREY), small_tag("must match", S.WHITE)).arrange(RIGHT, buff=0.12)
            t_val.move_to([0.3, 1.72, 0])
            self.play(FadeIn(t_val), Indicate(VGroup(c_st.value, s_st.value), color=S.WHITE, scale_factor=1.04),
                      run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- beat 1: no client key -> 401
        with self.voiceover(SAY[1]) as vo:
            fb = fake_box("FakeBedrock", width=2.6, height=0.95, size=22).move_to([SV_X, -1.4, 0])
            plug = Line(server.frame.get_bottom(), fb.frame.get_top(), color=FAKE_C, stroke_width=3)
            diary = diary_box().move_to([0.9, -1.45, 0])
            c_off = sticky("CAREONEX_RETRIEVE_API_KEY", "(not set)").move_to(c_st).set_opacity(0.3)
            self.play(FadeIn(fb), Create(plug), FadeIn(diary), Transform(c_st, c_off), run_time=0.7)
            tst = mono("test_the_api_key_is_sent_and_enforced", 20, S.GREY).move_to([0, -2.6, 0])
            self.play(FadeIn(tst), run_time=0.3)

            vo.wait_until("First, the server")
            cl1 = code_line('monkeypatch.setenv("CAREONEX_API_KEY", "integration-key")').move_to([0, -3.15, 0])
            self.play(FadeIn(cl1), Indicate(s_st, color=QUERY_C, scale_factor=1.06), run_time=0.7)
            vo.wait_until("The request bounces")
            cl2 = code_line("no_key = lookup(QUESTION)").move_to([0, -3.15, 0])
            self.play(ReplacementTransform(cl1, cl2), run_time=0.3)
            tok = Dot(radius=0.12, color=QUERY_C).set_z_index(6).move_to(client.frame.get_right())
            self.play(FadeIn(tok, scale=0.5), run_time=0.2)
            self.play(tok.animate.move_to(door.get_left() + LEFT * 0.12), run_time=1.0, rate_func=linear)
            b401 = status_badge("401", 24).move_to([1.6, Y - 0.45, 0])
            self.play(Flash(door, color=BAD_C), tok.animate.set_color(BAD_C).shift(LEFT * 1.2), FadeIn(b401),
                      run_time=0.6)
            self.play(FadeOut(tok), run_time=0.3)
            vo.wait_until("and Bedrock's diary")
            cl3 = code_line("assert bedrock.calls == []").move_to([0, -3.15, 0])
            hl = SurroundingRectangle(cl3[1], color=QUERY_C, buff=0.08, stroke_width=2.5)
            self.play(ReplacementTransform(cl2, cl3), Create(hl), Indicate(diary.empty, color=QUERY_C,
                                                                             scale_factor=1.5), run_time=0.8)
            vo.wait_until("so the refusal")
            cap = serif("refused before any\nbillable search", 26, S.WHITE).move_to([-4.3, -1.45, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- beat 2: the client sends the key -> 200
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(cap, hl)), run_time=0.3)
            c_on = sticky("CAREONEX_RETRIEVE_API_KEY", PRACTICE_KEY).move_to(c_st)
            cl4 = code_line('monkeypatch.setenv("CAREONEX_RETRIEVE_API_KEY", "integration-key")'
                            ).move_to([0, -3.15, 0])
            if cl4.width > 13.0:
                cl4.scale_to_fit_width(13.0)
            self.play(Transform(c_st, c_on), ReplacementTransform(cl3, cl4), run_time=0.7)
            tok = Dot(radius=0.12, color=QUERY_C).set_z_index(6).move_to(client.frame.get_right())
            self.play(FadeIn(tok, scale=0.5), FadeOut(b401), run_time=0.2)
            self.play(tok.animate.move_to(server.frame.get_center()), run_time=1.0, rate_func=linear)
            self.play(tok.animate.move_to(fb.frame.get_center()), run_time=0.4)
            diary.add_line(self, mono("1. the question", 20, S.WHITE))
            self.play(tok.animate.set_color(S.WHITE).move_to(server.frame.get_center()), run_time=0.35)
            b200 = status_badge("200", 24).move_to([1.6, Y - 0.45, 0])
            self.play(tok.animate.move_to(client.frame.get_center()), FadeIn(b200), run_time=0.9, rate_func=linear)
            got = mono("1 passage", 22, S.WHITE).next_to(client, DOWN, buff=0.2)
            e9 = chip("E9 · P4", S.GREY, size=20).next_to(got, DOWN, buff=0.25)
            self.play(FadeOut(tok), FadeIn(got), FadeIn(e9), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- each side, its own copy
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(fb, plug, diary, b200, got, e9, tst, cl4)), run_time=0.5)
            sv_card = unit_card("I want x-api-key", "test_auth.py").move_to([SV_X + 0.25, -1.45, 0])
            cl_card = unit_card("I send x-api-key", "test_retrieve_client.py").move_to([CL_X + 0.1, -1.45, 0])
            vo.wait_until("the server's tests")
            self.play(FadeIn(sv_card, shift=UP * 0.2), Indicate(h_sv, color=NET_C), run_time=0.7)
            vo.wait_until("and the client's tests")
            self.play(FadeIn(cl_card, shift=UP * 0.2), Indicate(h_cl, color=NET_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the drift experiment
        with self.voiceover(SAY[4]) as vo:
            meas = evidence_tag("measured", "we tried it").move_to([-0.3, -0.55, 0])
            self.play(FadeIn(meas), run_time=0.4)
            vo.wait_until("Rename the header")
            h_cl2 = mono("x-retrieve-key", 22, QUERY_C).move_to([-1.7, Y + 0.32, 0])
            self.play(Transform(h_cl, h_cl2), run_time=0.7)
            self.play(Indicate(h_cl, color=QUERY_C), run_time=0.5)
            vo.wait_until("update the client's")
            new_line = mono("I send x-retrieve-key", 22, QUERY_C).move_to(cl_card.line, aligned_edge=LEFT)
            self.play(Transform(cl_card.line, new_line), run_time=0.6)
            vo.wait_until("and both unit suites")
            t_cl = terminal(["4 passed"], title="voice client", size=20, width=3.4, colors={0: S.GREEN})
            t_cl.next_to(cl_card, DOWN, buff=0.2)
            t_sv = terminal(["5 passed"], title="retrieve auth", size=20, width=3.4, colors={0: S.GREEN})
            t_sv.next_to(sv_card, DOWN, buff=0.2)
            self.play(FadeIn(t_cl, shift=UP * 0.1), FadeIn(t_sv, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Only the integration")
            t_in = terminal(["2 failed, 8 passed",
                             "…_sent_and_enforced  401",
                             "…_typed_path_too     502",
                             "  (401 behind it)"], title="integration", size=20,
                            colors={0: BAD_C, 1: BAD_C, 2: BAD_C, 3: S.GREY}).move_to([0.0, -2.25, 0])
            self.play(FadeIn(t_in, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("one sees retrieve's")
            hl1 = SurroundingRectangle(t_in.rows[1], color=BAD_C, buff=0.05, stroke_width=2)
            self.play(Create(hl1), run_time=0.4)
            vo.wait_until("and its typed path")
            hl2 = SurroundingRectangle(VGroup(t_in.rows[2], t_in.rows[3]), color=BAD_C, buff=0.05, stroke_width=2)
            self.play(ReplacementTransform(hl1, hl2), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- the diary counts searches
        with self.voiceover(SAY[5]) as vo:
            keep = [jr]
            self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=0.6)
            cols = []
            for x, q, n, lab in ((-3.4, "“…MLTSS…”", 2, "bridge test · names a program"),
                                 (3.4, "“…no program…”", 1, "voice → retrieve test")):
                head = sans(lab, 22, S.GREY).move_to([x, 2.55, 0])
                qc = chip(q, QUERY_C, size=22, mono_font=False).move_to([x, 1.85, 0])
                rv = tag_box("our code", "retrieve", None, CODE_C, width=2.4, name_size=24).move_to([x, 0.75, 0])
                a = Arrow(qc.get_bottom(), rv.get_top(), buff=0.08, color=NET_C, stroke_width=3, tip_length=0.16)
                d = diary_box().move_to([x, -0.9, 0])
                cols.append((head, qc, rv, a, d, n))
            for head, qc, rv, a, d, n in cols:
                self.play(FadeIn(head), FadeIn(qc), FadeIn(rv), GrowArrow(a), FadeIn(d), run_time=0.6)
            vo.wait_until("Naming a program")
            for (head, qc, rv, a, d, n), anchor in zip(cols, ["Naming a program", "while a question"]):
                vo.wait_until(anchor)
                labels = ["main search", "curated search"][:n]
                toks = VGroup(*[Dot(radius=0.11, color=QUERY_C).set_z_index(6).move_to(rv) for _ in range(n)])
                self.play(FadeIn(toks), run_time=0.2)
                for i, (tk, lb) in enumerate(zip(toks, labels)):
                    self.play(tk.animate.move_to(d.frame.get_top() + DOWN * 0.2), run_time=0.45)
                    self.play(FadeOut(tk), run_time=0.15)
                    d.add_line(self, mono(f"{i + 1}. {lb}", 20, S.WHITE))
                    if d.lines[-1].width > d.frame.width - 0.3:
                        d.lines[-1].scale_to_fit_width(d.frame.width - 0.3)
            vo.wait_until("A hidden cost")
            a2 = text_panel(["assert bedrock.calls ==", "    [fake.SCRIPTED_QUESTION] * 2"], size=20)
            a1 = text_panel(["assert bedrock.calls ==", "    [QUESTION['query']]"], size=20)
            a2.next_to(cols[0][4], DOWN, buff=0.25)
            a1.next_to(cols[1][4], DOWN, buff=0.25)
            e4 = chip("E4 · P2", S.GREY, size=20).move_to([0, -0.9, 0])
            self.play(FadeIn(a2), FadeIn(a1), FadeIn(e4), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- ponder P3
        with self.voiceover(SAY[6]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not jr], run_time=0.6)
            rig = VGroup(client, server, door, arr, h_sv, mono("x-api-key", 22, NET_C).move_to([-2.2, Y + 0.32, 0]))
            rig.set_opacity(0.3)
            self.play(FadeIn(rig), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        ponder = pause_and_ponder(self, "Both unit suites pass,\nyet retrieve answers every lookup with 401.\n"
                                        "Which test catches it, and why\ncan't the unit tests?", seconds=8, width=10.5)

        # 8 ---------------------------------------------------------------- the answer
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(ponder), FadeOut(rig), run_time=0.5)
            names = VGroup(mono("test_the_api_key_is_sent_and_enforced", 22, S.WHITE),
                           mono("test_the_api_key_travels_on_the_typed_path_too", 22, S.WHITE)
                           ).arrange(DOWN, buff=0.3)
            for nm in names:
                if nm.width > 11.5:
                    nm.scale_to_fit_width(11.5)
            names.move_to([0, 1.7, 0])
            frames = VGroup(*[SurroundingRectangle(nm, color=BAD_C, buff=0.12, stroke_width=2.5) for nm in names])
            self.play(FadeIn(names[0]), Create(frames[0]), run_time=0.6)
            vo.wait_until("and its typed path")
            self.play(FadeIn(names[1]), Create(frames[1]), run_time=0.6)
            vo.wait_until("Each unit suite")
            c1 = unit_card("I send x-retrieve-key", "client's copy").move_to([-3.4, -1.0, 0])
            c2 = unit_card("I want x-api-key", "server's copy").move_to([3.4, -1.0, 0])
            ne = mono("≠", 72, S.WHITE).move_to([0, -1.0, 0])
            self.play(FadeIn(c1, shift=RIGHT * 0.2), FadeIn(c2, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("only a test that")
            self.play(FadeIn(ne, scale=1.5), run_time=0.5)
            both = serif("only a test that runs both ends compares the copies", 28, S.WHITE).move_to([0, -2.7, 0])
            self.play(FadeIn(both, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
