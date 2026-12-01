"""S08 · Test doubles: fake, stub, swap (DoublesBench). READ IN CODE docs/testing.md:62-63 (the rule and its three
reasons), src/chunk/tests/conftest.py:13-16 (mock_aws), src/kb-sync/tests/test_provision_steps.py:199-214 (Stubber
queue with chunkingStrategy NONE), src/web/tests/test_mock_mode.py:47-48 (monkeypatch of retrieval._post_json),
ci.yml:62-65 (testing placeholder keys). TEAM NOTES moto's coverage for our calls (4-ci-github-actions.md:651-652).

1. One piece, neighbours swapped for stand-ins; the rule sign; three reasons.
2. Station 1 · fake: moto's in-memory S3 really stores and lists.
3. Station 2 · stub: Stubber's queue of expected calls; a wrong parameter flashes RED; matching calls pop the cards.
4. Station 3 · swap: monkeypatch pulls the voice library's lookup helper inside web and plugs in fake_post.
5. Who uses which; placeholder keys refuse an escaping call; ponder P2.
6. Answer: no data sources in moto; a fake would store anything; the Stubber card goes RED on FIXED_SIZE.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, CODE_C, DATA_C, FAKE_C, LIB_C, NARRATION, QUERY_C, aws, chip, cloud, container,
                    course_tag, doc_glyph, evidence_tag, fake_box, journey, library_box, mono, pause_and_ponder,
                    sans, serif, tag_box, text_panel)

SAY = NARRATION["S08"]
CLIENT_C = "#7FA7C0"     # a real boto3 client: BLUE-grey
SWAP_C = S.GREY



def fix_indent(panel: VGroup, lines: list[str], size: float) -> VGroup:
    """text_panel loses leading spaces on screen: shift each indented row right by its space count."""
    cw = mono("x" * 20, size).width / 20
    left = panel.bg.get_left()[0]
    for row, ln in zip(panel.rows, lines):
        n = len(ln) - len(ln.lstrip(" "))
        if n:
            row.shift(RIGHT * n * cw)
    need = max(r.get_right()[0] for r in panel.rows) - left + 0.25
    if need > panel.bg.width:
        panel.bg.stretch_to_fit_width(need, about_edge=LEFT)
    return panel


def tpanel(lines: list[str], size: float = 22, **kw) -> VGroup:
    return fix_indent(text_panel(lines, size=size, **kw), lines, size)

def station_head(n: int, kind: str, rest: str) -> VGroup:
    g = VGroup(mono(f"{n}", 26, S.BG), sans(kind, 26, S.WHITE, weight="BOLD"), serif(rest, 26, S.GREY))
    disc = Circle(radius=0.24, stroke_width=0).set_fill(QUERY_C, 1)
    g[0].move_to(disc)
    head = VGroup(VGroup(disc, g[0]), g[1], g[2]).arrange(RIGHT, buff=0.2)
    head.move_to([-6.3 + head.width / 2, 2.55, 0])
    return head


def coverage_card(size: float = 20) -> VGroup:
    items = [("S3", True), ("S3 Vectors", True), ("Knowledge Base", True), ("data sources", False),
             ("ingestion jobs", False)]
    chips = VGroup()
    for name, ok in items:
        mark = mono("✓" if ok else "✗", size + 2, S.GREEN if ok else BAD_C)
        c = VGroup(mono(name, size, S.WHITE if ok else BAD_C), mark).arrange(RIGHT, buff=0.12)
        chips.add(c)
    chips.arrange(RIGHT, buff=0.4)
    head = VGroup(sans("moto covers, for our calls:", 20, S.GREY), evidence_tag("notes")).arrange(RIGHT, buff=0.3)
    row = VGroup(head, chips).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    fr = RoundedRectangle(width=row.width + 0.5, height=row.height + 0.35, corner_radius=0.12,
                          stroke_color=FAKE_C, stroke_width=2).set_fill(S.BG, 0.95).move_to(row)
    g = VGroup(fr, row)
    g.chips = chips
    return g


def fake(name: str, sub: str | None = None, **kw) -> VGroup:
    """common.fake_box with its FAKE tag lifted from 16 pt to 20 pt (lint floor)."""
    g = fake_box(name, sub, **kw)
    g[1].scale(1.25, about_edge=LEFT)
    return g


def index_card(call: str, params: str, reply: str, width: float = 6.6) -> VGroup:
    c = mono(call, 22, S.WHITE)
    p = mono(params, 20, QUERY_C)
    r = mono(reply, 20, S.GREY)
    inner = VGroup(c, p, r).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    if inner.width > width - 0.3:
        inner.scale_to_fit_width(width - 0.3)
    fr = RoundedRectangle(width=width, height=inner.height + 0.3, corner_radius=0.08, stroke_color=S.WHITE,
                          stroke_width=2).set_fill(S.GREY_DARKER, 1)
    inner.move_to(fr).align_to(fr, LEFT).shift(RIGHT * 0.15)
    g = VGroup(fr, inner)
    g.frame, g.call, g.params, g.reply = fr, c, p, r
    return g


def plug(label: str, color, dashed: bool = False) -> VGroup:
    t = mono(label, 20, S.WHITE)
    fr = RoundedRectangle(width=t.width + 0.35, height=t.height + 0.3, corner_radius=0.08, stroke_color=color,
                          stroke_width=2.5).set_fill(color, 0.2).move_to(t)
    if dashed:
        fr = DashedVMobject(fr, num_dashes=36)
    prongs = VGroup(*[Line(ORIGIN, LEFT * 0.22, color=color, stroke_width=4).move_to(
        fr.get_left() + LEFT * 0.11 + UP * dy) for dy in (0.1, -0.1)])
    return VGroup(fr, t, prongs)


class DoublesBench(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- stand-ins, the rule, three reasons
        with self.voiceover(SAY[0]) as vo:
            jr = journey("unit", y=3.3, size=20)
            ct = course_tag("L9", "02:55")
            ct.move_to([6.4 - ct.width / 2, -3.35, 0])
            self.play(FadeIn(jr), FadeIn(ct), run_time=0.5)
            piece = container("chunk", "the piece under test", width=3.0).move_to([0, 0.3, 0])
            s3 = aws("S3", "raw/ bucket", width=2.6).move_to([-4.4, 0.3, 0])
            bed = aws("AWS", "boto3 calls", width=2.6).move_to([4.4, 0.3, 0])
            l1 = Line(s3.get_right(), piece.get_left(), color=S.GREY, stroke_width=2)
            l2 = Line(piece.get_right(), bed.get_left(), color=S.GREY, stroke_width=2)
            self.play(FadeIn(piece), run_time=0.5)
            self.play(FadeIn(s3), FadeIn(bed), Create(l1), Create(l2), run_time=0.6)
            vo.wait_until("you replace its neighbours")
            fs3 = fake("S3", "stand-in", width=2.6).move_to(s3)
            fbed = fake("AWS", "stand-in", width=2.6).move_to(bed)
            self.play(ReplacementTransform(s3, fs3), ReplacementTransform(bed, fbed), run_time=1.0)
            vo.wait_until("called test doubles")
            td = serif("test doubles", 28, FAKE_C).next_to(VGroup(fs3, fbed), DOWN, buff=0.35)
            td1 = td.copy().next_to(fs3, DOWN, buff=0.35)
            td2 = td.copy().next_to(fbed, DOWN, buff=0.35)
            self.play(FadeIn(td1), FadeIn(td2), run_time=0.5)

            vo.wait_until("Our rule")
            sign_t = serif("fake AWS, run everything else", 36, S.WHITE)
            sign = VGroup(RoundedRectangle(width=sign_t.width + 0.7, height=sign_t.height + 0.45, corner_radius=0.1,
                                           stroke_color=QUERY_C, stroke_width=3).set_fill(S.BG, 1), sign_t)
            sign_t.move_to(sign[0])
            sign.move_to([0, 2.3, 0])
            sign_src = VGroup(mono("docs/testing.md:62-63", 20, S.GREY), evidence_tag("code")
                              ).arrange(RIGHT, buff=0.2).next_to(sign, DOWN, buff=0.1)
            self.play(FadeIn(sign, shift=DOWN * 0.2), FadeIn(sign_src), run_time=0.7)

            vo.wait_until("There are three reasons")
            reasons = VGroup(chip("no credentials", S.GREY, size=22, mono_font=False),
                             chip("every real call costs money", S.GOLD, size=22, mono_font=False),
                             chip("AWS's answers change", S.GREY, size=22, mono_font=False)
                             ).arrange(RIGHT, buff=0.3).move_to([0, -2.1, 0])
            for anchor, c in zip(["CI has no credentials", "every real call", "and AWS's answers"], reasons):
                vo.wait_until(anchor)
                self.play(FadeIn(c, shift=UP * 0.15), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- station 1: moto
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(piece, fs3, fbed, l1, l2, td1, td2, sign, sign_src, reasons)), run_time=0.5)
            head = station_head(1, "fake", "· moto, the toy kitchen")
            code = tpanel(["@pytest.fixture",
                               "def aws():",
                               "    with mock_aws():",
                               '        yield boto3.client("s3", …)'], size=20, t2c={"mock_aws()": FAKE_C})
            code.move_to([-6.3 + code.width / 2, 1.0, 0])
            csrc = VGroup(mono("chunk/tests/conftest.py:13-16", 20, S.GREY), evidence_tag("code")
                          ).arrange(RIGHT, buff=0.2).next_to(code, DOWN, buff=0.12).align_to(code, LEFT)
            self.play(FadeIn(head), FadeIn(code), FadeIn(csrc), run_time=0.6)
            # the dome
            base = Line([1.0, -1.9, 0], [5.4, -1.9, 0], color=S.GREY, stroke_width=3)
            dome = Arc(radius=2.2, start_angle=0, angle=PI, arc_center=[3.2, -1.9, 0], stroke_color="#A9D6E5",
                       stroke_width=2.5)
            dome_fill = dome.copy().set_stroke(width=0).set_fill("#A9D6E5", 0.06)
            mini = fake("S3", "in memory", width=2.2).move_to([3.2, -1.05, 0])
            self.play(Create(base), Create(dome), FadeIn(dome_fill), FadeIn(mini), run_time=0.8)

            vo.wait_until("really stores")
            put = chip('put_object("raw/x.html")', DATA_C, size=20).move_to([-3.4, -1.5, 0])
            self.play(FadeIn(put, shift=RIGHT * 0.2), run_time=0.3)
            card = doc_glyph(DATA_C, width=0.36, height=0.48).move_to(put)
            self.play(put.animate.move_to([3.2, 0.6, 0]).set_opacity(0.0), FadeIn(card), run_time=0.7)
            self.play(card.animate.move_to(mini.get_right() + LEFT * 0.4), run_time=0.5)
            stored = mono("raw/x.html", 20, DATA_C).next_to(mini, UP, buff=0.15)
            self.play(FadeIn(stored), run_time=0.3)

            vo.wait_until("really lists it back")
            lst = chip("list_objects_v2()", S.GREY, size=20).move_to([-3.4, -1.5, 0])
            self.play(FadeIn(lst, shift=RIGHT * 0.2), run_time=0.3)
            self.play(lst.animate.move_to(mini.get_left() + LEFT * 0.9), run_time=0.6)
            back = VGroup(card.copy(), mono('["raw/x.html"]', 20, DATA_C)).arrange(RIGHT, buff=0.15)
            back.move_to([-3.4, -2.4, 0])
            ghost = card.copy()
            self.play(FadeOut(lst), Transform(ghost, back[0]), FadeIn(back[1], shift=LEFT * 0.3), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- station 2: Stubber
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(head, code, csrc, base, dome, dome_fill, mini, card, stored, ghost, back, put)),
                      run_time=0.5)
            head = station_head(2, "stub", "· Stubber, the switchboard with a script")
            kb = container("kb-sync", "code under test", width=2.3).move_to([-5.35, 0.75, 0])
            client = tag_box("boto3 client", "bedrock-agent", "+ Stubber", CLIENT_C, width=3.1
                             ).move_to([-2.45, 0.75, 0])
            wire = Line(kb.get_right(), client.get_left(), color=S.GREY, stroke_width=2)
            self.play(FadeIn(head), FadeIn(kb), FadeIn(client), Create(wire), run_time=0.7)

            vo.wait_until("holds a queue")
            c1 = index_card("list_data_sources", "{knowledgeBaseId: KB1, maxResults: 100}", "reply: [DS0]")
            c2 = index_card("create_data_source", '{… chunkingStrategy: "NONE" …}', "reply: DS2")
            c1.move_to([3.25, 1.3, 0])
            c2.move_to([3.25, 0.0, 0])
            qlab = sans("the script: expected calls, in order", 20, S.GREY).next_to(c1, UP, buff=0.15)
            ptr = Arrow(c1.get_left() + LEFT * 0.6, c1.get_left(), buff=0.05, color=QUERY_C, stroke_width=3)
            src2 = VGroup(mono("test_provision_steps.py:199-214", 20, S.GREY), evidence_tag("code")
                          ).arrange(RIGHT, buff=0.2).next_to(c2, DOWN, buff=0.15).align_to(c2, RIGHT)
            self.play(FadeIn(qlab), LaggedStart(FadeIn(c2, shift=LEFT * 0.3), FadeIn(c1, shift=LEFT * 0.3),
                                                lag_ratio=0.3), FadeIn(src2), run_time=1.0)
            self.play(GrowArrow(ptr), run_time=0.3)
            vo.wait_until("exact parameters")
            self.play(Indicate(c1.params, color=QUERY_C), Indicate(c2.params, color=QUERY_C), run_time=0.8)
            vo.wait_until("canned replies")
            self.play(c1.reply.animate.set_color(S.WHITE), c2.reply.animate.set_color(S.WHITE), run_time=0.4)

            vo.wait_until("it fails the test")
            bad = chip("list_data_sources(…, 50)", BAD_C, size=20).next_to(wire, UP, buff=0.25)
            bad.set_x(-3.75)
            self.play(FadeIn(bad, shift=RIGHT * 0.2), run_time=0.3)
            self.play(bad.animate.move_to(client.get_center() + UP * 1.05), run_time=0.5)
            err = VGroup(mono("expected maxResults: 100", 20, BAD_C), mono("got 50  →  test fails", 20, BAD_C)
                         ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(client, DOWN, buff=0.3)
            self.play(c1.frame.animate.set_stroke(BAD_C, 4), FadeIn(err), run_time=0.4)
            self.play(Wiggle(c1, scale_value=1.04), run_time=0.6)
            self.play(FadeOut(bad), FadeOut(err), c1.frame.animate.set_stroke(S.WHITE, 2), run_time=0.4)

            vo.wait_until("That matters for kb-sync")
            cov = coverage_card().move_to([0, -2.45, 0])
            self.play(FadeIn(cov, shift=UP * 0.2), run_time=0.6)
            vo.wait_until("no data sources")
            self.play(Indicate(cov.chips[3], color=BAD_C), Indicate(cov.chips[4], color=BAD_C), run_time=0.8)
            # matching calls pop the cards
            for i, (card_, label) in enumerate([(c1, "list_data_sources(KB1, 100)"),
                                                (c2, 'create_data_source(… "NONE" …)')]):
                call = chip(label, S.GREY, size=20).next_to(wire, UP, buff=0.25).set_x(-3.75)
                if i == 1:
                    vo.wait_until("exactly the calls")
                self.play(FadeIn(call), run_time=0.2)
                self.play(call.animate.move_to(client.get_center() + UP * 1.05).set_opacity(0), run_time=0.4)
                tick = mono("✓", 30, S.GREEN).next_to(card_, LEFT, buff=0.1)
                self.play(FadeIn(tick), card_.frame.animate.set_stroke(S.GREEN, 3), run_time=0.25)
                rep = card_.reply.copy()
                anims = [FadeOut(VGroup(card_, tick), shift=RIGHT * 1.5),
                         rep.animate.move_to(kb.get_bottom() + DOWN * 0.35).set_color(S.WHITE)]
                if i == 0:
                    anims.append(c2.animate.move_to(c1.get_center()))
                self.play(*anims, run_time=0.6)
                self.play(FadeOut(rep), run_time=0.2)
            empty = mono("stub.assert_no_pending_responses()  ✓", 20, S.GREEN).move_to([3.25, 1.3, 0])
            self.play(FadeOut(ptr), FadeIn(empty), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- station 3: monkeypatch
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(head, kb, client, wire, qlab, src2, cov, empty)), run_time=0.5)
            head = station_head(3, "swap", "· monkeypatch")
            web = container("web", None, width=10.0, height=3.0).move_to([0, 0.35, 0])
            lib = library_box("voice agent", "careonex_voice", width=7.2, height=2.0)
            lib.move_to(web.frame.get_center() + DOWN * 0.3 + RIGHT * 1.15)
            self.play(FadeIn(head), FadeIn(web), run_time=0.5)
            self.play(FadeIn(lib, scale=0.95), run_time=0.5)
            sock_c = lib.frame.get_center() + RIGHT * 1.45 + DOWN * 0.15
            socket = RoundedRectangle(width=3.9, height=0.75, corner_radius=0.08, stroke_color=LIB_C,
                                      stroke_width=2).set_fill(S.BG, 1).move_to(sock_c)
            sock_l = sans("lookup helper", 20, LIB_C).next_to(socket, DOWN, buff=0.08).align_to(socket, LEFT)
            orig = plug("retrieval._post_json", CODE_C).move_to(sock_c + RIGHT * 0.12)
            self.play(FadeIn(socket), FadeIn(sock_l), FadeIn(orig), run_time=0.5)

            vo.wait_until("Pytest's monkeypatch")
            line = tpanel(['monkeypatch.setattr(retrieval, "_post_json", fake_post)'], size=20)
            line.move_to([0, -1.75, 0])
            lsrc = VGroup(mono("web/tests/test_mock_mode.py:47-48", 20, S.GREY), evidence_tag("code")
                          ).arrange(RIGHT, buff=0.2).next_to(line, DOWN, buff=0.1).align_to(line, RIGHT)
            self.play(FadeIn(line), FadeIn(lsrc), run_time=0.5)
            vo.wait_until("pulls out")
            parked = orig.copy().move_to([4.6, 2.5, 0]).set_opacity(0.45)
            self.play(Transform(orig, parked), run_time=0.8)
            vo.wait_until("plugs in a function")
            fplug = plug("fake_post", SWAP_C, dashed=True).move_to([-5.0, -2.55, 0])
            self.play(FadeIn(fplug), run_time=0.3)
            self.play(fplug.animate.move_to(sock_c + LEFT * 0.4), run_time=0.9)
            psg = VGroup(doc_glyph(DATA_C, width=0.32, height=0.42), serif("one passage", 22, DATA_C)
                         ).arrange(RIGHT, buff=0.12).next_to(socket, UP, buff=0.08).align_to(socket, RIGHT)
            self.play(FadeIn(psg, shift=UP * 0.3), run_time=0.6)

            vo.wait_until("When the test ends")
            self.play(FadeOut(psg), fplug.animate.move_to([-5.0, -2.55, 0]).set_opacity(0), run_time=0.5)
            home = plug("retrieval._post_json", CODE_C).move_to(sock_c + RIGHT * 0.12)
            self.play(Transform(orig, home), run_time=0.35, rate_func=rate_functions.rush_into)
            self.play(Flash(socket.get_right(), color=CODE_C, flash_radius=0.3), run_time=0.4)
            note = VGroup(serif("the test lives in src/web/tests/ ·", 22, S.GREY),
                          serif("the helper lives in the voice library that runs inside web", 22, S.GREY)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            note.move_to([-6.3 + note.width / 2, -2.85, 0])
            self.play(FadeOut(lsrc), FadeIn(note), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- who uses which; placeholder keys; ponder
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(head, web, lib, socket, sock_l, orig, fplug, line, note)), run_time=0.5)
            tab = VGroup()
            for k, v, c in [("moto", "data · extract · chunk · validate", FAKE_C), ("Stubber", "kb-sync", CLIENT_C),
                            ("monkeypatch", "everywhere", S.GREY)]:
                r = VGroup(mono(k, 22, c), mono("→", 22, S.GREY), mono(v, 22, S.WHITE))
                r[0].move_to([-6.2, 0, 0], aligned_edge=LEFT)
                r[1].move_to([-3.6, 0, 0])
                r[2].move_to([-3.2, 0, 0], aligned_edge=LEFT)
                tab.add(r)
            for i, r in enumerate(tab):
                r.set_y(2.4 - 0.45 * i)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in tab], lag_ratio=0.2), run_time=0.9)
            keys = tpanel(["env:",
                               "  AWS_ACCESS_KEY_ID: testing",
                               "  AWS_SECRET_ACCESS_KEY: testing",
                               "  AWS_DEFAULT_REGION: us-east-1"], size=20, t2c={"testing": QUERY_C})
            keys.move_to([-6.2 + keys.width / 2, -0.8, 0])
            ksrc = VGroup(mono("ci.yml:62-65", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            ksrc.next_to(keys, DOWN, buff=0.12).align_to(keys, LEFT)
            self.play(FadeIn(keys), FadeIn(ksrc), run_time=0.5)
            vo.wait_until("so a call that escapes")
            fk = fake("S3", "moto", width=1.9).move_to([1.6, -0.8, 0])
            aw = cloud("real AWS", width=2.8).move_to([5.0, -0.8, 0])
            self.play(FadeIn(fk), FadeIn(aw), run_time=0.4)
            tok = chip("key: testing", QUERY_C, size=20).next_to(fk, UP, buff=0.15)
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(aw.get_left() + RIGHT * 0.2 + UP * 0.9), run_time=0.8)
            refused = VGroup(mono("refused", 24, BAD_C, weight="BOLD"), serif("not a real key", 22, BAD_C)
                             ).arrange(DOWN, buff=0.05).next_to(aw, DOWN, buff=0.2)
            self.play(tok.animate.set_color(BAD_C).shift(LEFT * 0.6).set_opacity(0.4), FadeIn(refused), run_time=0.5)
            note2 = serif("placeholders: an escaping call is refused by AWS", 24, S.WHITE).move_to([0, -2.75, 0])
            self.play(FadeIn(note2), run_time=0.4)

            vo.wait_until("Your turn")
            self.play(FadeOut(VGroup(tab, keys, ksrc, fk, aw, tok, refused, note2)), run_time=0.5)
            kb2 = container("kb-sync", width=2.4).move_to([-3.6, 0.2, 0])
            call = chip('create_data_source(… chunkingStrategy: "NONE" …)', QUERY_C, size=20)
            call.next_to(kb2, RIGHT, buff=0.4)
            self.play(FadeIn(kb2), FadeIn(call, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(kb2, call)), run_time=0.3)
        card = pause_and_ponder(self, "kb-sync asks for chunkingStrategy: NONE.\nWhy would moto alone never\n"
                                      "catch a typo there?", seconds=8)

        # 6 ---------------------------------------------------------------- the answer
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(card), run_time=0.5)
            cov = coverage_card().move_to([0, 2.3, 0])
            self.play(FadeIn(cov), run_time=0.5)
            vo.wait_until("Moto has no data sources")
            ring = SurroundingRectangle(cov.chips[3], color=BAD_C, buff=0.08, stroke_width=3)
            self.play(Create(ring), Indicate(cov.chips[3], color=BAD_C), run_time=0.8)
            self.play(Indicate(cov.chips[3], color=BAD_C), run_time=0.6)

            vo.wait_until("and even a fake")
            imag = fake("data sources", "an imagined fake", width=3.2).move_to([-3.9, -0.4, 0])
            self.play(FadeIn(imag), run_time=0.4)
            typo = chip('"FIXED_SIZE"', BAD_C, size=20).next_to(imag, UP, buff=0.3)
            self.play(FadeIn(typo, shift=DOWN * 0.1), run_time=0.3)
            self.play(typo.animate.move_to(imag.frame.get_center()).set_opacity(0), run_time=0.6)
            kept = VGroup(mono("stored ✓", 22, S.GREY), serif("no complaint", 22, S.GREY)
                          ).arrange(RIGHT, buff=0.2).next_to(imag, DOWN, buff=0.25)
            self.play(FadeIn(kept), run_time=0.4)

            vo.wait_until("A Stubber holds")
            exp = index_card("create_data_source", '{… chunkingStrategy: "NONE" …}', "expected", width=6.0)
            exp.move_to([3.3, -0.4, 0])
            self.play(FadeIn(exp, shift=LEFT * 0.2), run_time=0.5)
            got = chip('got "FIXED_SIZE"', BAD_C, size=20).next_to(exp, UP, buff=0.3)
            self.play(FadeIn(got, shift=DOWN * 0.1), run_time=0.3)
            vo.wait_until("fails on any difference")
            self.play(exp.frame.animate.set_stroke(BAD_C, 4).set_fill(BAD_C, 0.15), run_time=0.3)
            self.play(Wiggle(exp, scale_value=1.04), run_time=0.6)
            fails = mono("test fails", 24, BAD_C, weight="BOLD").next_to(exp, DOWN, buff=0.25)
            ex3 = chip("exercise 3", S.GREY, size=20).next_to(fails, RIGHT, buff=0.3)
            self.play(FadeIn(fails), FadeIn(ex3), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 1.0))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
