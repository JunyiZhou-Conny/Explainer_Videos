"""S06 · Status codes as a vocabulary (V-E1d continued).

1. The first digit is the whole story: 2 worked · 4 you sent something wrong · 5 we (or someone behind us) failed.
2. "Who answered": five rows (200 our code · 401/403 our guards · 422 FastAPI's form · 502 our code · 503 HTML
   the load balancer, held back for the ponder). Full table with line refs: exercises.md.
3. The tear-off: AWS's long error (ARN with <TEAM_ACCOUNT_ID>) goes to the server log; the caller gets our
   short card {"error": "upstream_unavailable", ...} (READ IN CODE api/errors.py:3-4, app.py:155-157).
4. Honest footnote (MEASURED): FastAPI's own 404/405/422 keep the {"detail": ...} shape; only the bridge rewrites 422.
5. Whatever fails, the voice agent tells Nova "could not verify" (retrieval.py:23-27); see E4.
PONDER 2, answer (TEAM NOTES deploy/retrieve/README.md:223-224), then the seam to part two.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (ADDRESSES, AWS_C_, CONTAINER_C, DOOR_C, ENVELOPE_C, ERR_C, LIB_C, NARRATION, QUESTION_C,
                    chip, envelope_glyph, mono, person_glyph, sans, see, serif, source_tag, status_badge, tag_box)

SAY = NARRATION["S06"]


def panel(header, lines, size=22, colors=None):
    colors = colors or {}
    rows = [mono(header, 20, S.GREY)] + [mono(t, size, colors.get(i, S.WHITE)) for i, t in enumerate(lines)]
    inner = VGroup(*rows).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.body = VGroup(*rows[1:])
    return g


def answerer(kind: str) -> VGroup:
    """The glyph of who answered: our code (BLUE), our guards (WHITE people), FastAPI (BLUE), load balancer (ORANGE)."""
    if kind == "code":
        return chip("our code", CONTAINER_C, size=22, mono_font=False, fill=0.15)
    if kind == "guards":
        ppl = VGroup(person_glyph(ENVELOPE_C, 0.6), person_glyph(ENVELOPE_C, 0.6)).arrange(RIGHT, buff=0.1)
        return VGroup(ppl, serif("our guards", 22)).arrange(RIGHT, buff=0.15)
    if kind == "fastapi":
        return chip("FastAPI's form", CONTAINER_C, size=22, mono_font=False, fill=0.06)
    return chip("load balancer", AWS_C_, size=22, mono_font=False, fill=0.15)


ROWS = [("200", "OK", "code", "it worked"),
        ("401 / 403", "", "guards", "key reader · bouncer"),
        ("422", "", "fastapi", "the form check"),
        ("502", "", "code", "the one I depend on failed"),
        ("503 · HTML", "", "lb", "not us")]


def who_table() -> VGroup:
    rows = VGroup()
    for i, (code, txt, kind, gloss) in enumerate(ROWS):
        b = status_badge(code, txt, size=24)
        a = answerer(kind)
        g = serif(gloss, 24, S.GREY if kind == "lb" else S.WHITE)
        y = 2.0 - 0.92 * i
        b.move_to([-4.6, y, 0])
        a.move_to([-0.9, y, 0])
        g.move_to([0, y, 0]).align_to([1.2, 0, 0], LEFT)
        arr = Arrow(a.get_left(), b.get_right(), buff=0.15, color=S.GREY_DARK, stroke_width=2,
                    max_tip_length_to_length_ratio=0.15)
        row = VGroup(b, arr, a, g)
        row.badge, row.arr, row.who, row.gloss = b, arr, a, g
        rows.add(row)
    head = VGroup(sans("REPLY", 20, S.GREY).move_to([-4.6, 2.75, 0]), sans("WHO ANSWERED", 20, S.GREY).move_to([-0.9, 2.75, 0]))
    foot = serif("full table: exercises.md", 22, S.GREY).move_to([0, -2.55, 0]).align_to([1.2, 0, 0], LEFT)
    t = VGroup(head, rows, foot)
    t.rows, t.head, t.foot = rows, head, foot
    return t


class StatusVocabulary(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the first digit
        digits = VGroup()
        for d, col, x, gl in (("2", ENVELOPE_C, -4.4, "it worked"), ("4", ERR_C, -0.2, "you sent something wrong"),
                              ("5", ERR_C, 3.9, "we, or someone behind us,\nfailed")):
            big = Text(d, font=S.FONT_HEAVY, font_size=150, color=col, weight=HEAVY)
            lines = gl.split("\n")
            cap = VGroup(*[serif(t, 26, col) for t in lines]).arrange(DOWN, buff=0.08)
            g = VGroup(big, cap).arrange(DOWN, buff=0.3).move_to([x, 0.2, 0])
            g.big, g.cap = big, cap
            digits.add(g)
        sample = {"2": "200", "4": "422", "5": "502"}
        with self.voiceover(SAY[0]) as vo:
            badges = VGroup(*[status_badge(sample[c], size=30).move_to([-4.2 + 4.2 * i, 2.6, 0])
                              for i, c in enumerate("245")])
            self.play(LaggedStart(*[FadeIn(b, scale=1.4) for b in badges], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("the first digit")
            self.play(*[Indicate(b.label[:1], color=QUESTION_C, scale_factor=1.5) for b in badges], run_time=0.9)
            for i, anchor in enumerate(("Two: it worked", "Four: you", "Five: we")):
                vo.wait_until(anchor)
                self.play(ReplacementTransform(badges[i].label[0].copy(), digits[i].big),
                          FadeIn(digits[i].cap, shift=UP * 0.1), run_time=0.8)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- who answered
        tbl = who_table()
        last = tbl.rows[4]
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(digits), FadeOut(badges), run_time=0.5)
            self.play(FadeIn(tbl.head), run_time=0.4)
            for i, anchor in enumerate(("Two hundred comes", "Four oh one", "Four twenty-two", "And five oh two")):
                vo.wait_until(anchor)
                r = tbl.rows[i]
                self.play(FadeIn(r.who), run_time=0.4)
                env = envelope_glyph(width=0.42).move_to(r.who.get_left() + LEFT * 0.2).set_z_index(5)
                self.play(FadeIn(env), GrowArrow(r.arr), run_time=0.3)
                self.play(env.animate.move_to(r.badge.get_right() + RIGHT * 0.3), run_time=0.6)
                self.play(FadeOut(env), FadeIn(r.badge, scale=1.4), FadeIn(r.gloss, shift=LEFT * 0.1), run_time=0.5)
            q = serif("?", 34, QUESTION_C).move_to(last.who)
            self.play(FadeIn(last.badge.set_opacity(0.35)), FadeIn(q), FadeIn(tbl.foot), run_time=0.6)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- the tear-off
        caller = chip("caller", S.GREY, size=22, mono_font=False, fill=0.08).move_to([-5.5, 1.6, 0])
        rbox = tag_box("container", "retrieve", "our code", CONTAINER_C, width=2.4).move_to([-1.3, 1.6, 0])
        aws = tag_box("aws", "Knowledge Base", "Bedrock", AWS_C_, width=2.8, name_size=22).move_to([4.6, 1.6, 0])
        card = VGroup(status_badge("502", size=24),
                      VGroup(mono('{"error": "upstream_unavailable",', 22, ERR_C),
                             mono(' "message": "The knowledge base search failed."}', 22, ERR_C)
                             ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)).arrange(RIGHT, buff=0.3)
        card.move_to([0, -0.4, 0]).align_to([-6.4, 0, 0], LEFT)
        f_code = serif("a stable code, for programs", 22, QUESTION_C)
        f_msg = serif("a fixed sentence, for people", 22, QUESTION_C)
        fields = VGroup(f_code, f_msg).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(card, DOWN, buff=0.3)
        fields.align_to(card[1], LEFT)
        scroll_lines = ["AWS error: long text …", "… naming a resource:",
                        "arn:aws:…:<TEAM_ACCOUNT_ID>:…", "…", "…"]
        sl = VGroup(*[mono(t, 21, S.BG) for t in scroll_lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        sbg = Rectangle(width=sl.width + 0.3, height=sl.height + 0.3, stroke_color=AWS_C_,
                        stroke_width=2).set_fill(ENVELOPE_C, 0.95)
        sl.move_to(sbg)
        scroll = VGroup(sbg, sl).move_to([3.85, -1.65, 0])
        log = tag_box("server log", "full error", "never sent to the caller", S.GREY, width=3.8, fill=0.06)
        log.move_to([4.6, -2.93, 0])
        errs = VGroup(source_tag("code"), mono("api/errors.py:3-4 · app.py:155-157", 20, S.GREY)).arrange(RIGHT, buff=0.2)
        errs.move_to([-2.3, -3.3, 0])
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(tbl), FadeOut(q), run_time=0.5)
            self.play(FadeIn(caller), FadeIn(rbox), FadeIn(aws), run_time=0.7)
            back = envelope_glyph(width=0.45).move_to(rbox.get_left() + LEFT * 0.3)
            self.play(FadeIn(back), back.animate.move_to(caller.get_right() + RIGHT * 0.3), run_time=0.8)
            self.play(ReplacementTransform(back, card), run_time=0.7)
            vo.wait_until("a stable code")
            self.play(Indicate(card[1][0], color=QUESTION_C, scale_factor=1.03), FadeIn(f_code), run_time=0.8)
            vo.wait_until("and a fixed sentence")
            self.play(Indicate(card[1][1], color=QUESTION_C, scale_factor=1.03), FadeIn(f_msg), run_time=0.8)
            vo.wait_until("We never forward")
            self.play(FadeIn(scroll, shift=DOWN * 0.6), Flash(aws, color=AWS_C_), run_time=1.0)
            block = Cross(scroll, stroke_color=ERR_C, stroke_width=4).scale(0.5)
            vo.wait_until("It can contain")
            arn = SurroundingRectangle(sl[2], color=ERR_C, buff=0.04, stroke_width=3)
            self.play(Create(arn), run_time=0.6)
            self.play(Create(block), run_time=0.5)
            vo.wait_until("The full error")
            self.play(FadeOut(block), FadeOut(arn), run_time=0.3)
            self.play(FadeIn(log), scroll.animate.scale(0.25).move_to(log.frame.get_center()), run_time=1.0)
            self.play(FadeOut(scroll), Indicate(log, color=S.GREY), FadeIn(errs), run_time=0.8)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- honest footnote
        foot = panel("MEASURED · FastAPI's own answers", ['404 {"detail":"Not Found"}',
                                                          '405 {"detail":"Method Not Allowed"}',
                                                          '422 {"detail":[…]}                 retrieve',
                                                          '422 {"error":"invalid_request",…}  the bridge (/api/ask)'],
                     colors={3: QUESTION_C})
        foot.move_to([0, 0.7, 0])
        errata = chip("not 'always error + message': only for errors our code raises", ERR_C, size=22,
                      mono_font=False, fill=0.1).next_to(foot, DOWN, buff=0.4)
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(caller, rbox, aws, card, fields, log, errs)), run_time=0.5)
            self.play(FadeIn(foot, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("keep FastAPI's")
            self.play(*[Indicate(foot.body[i], color=S.WHITE, scale_factor=1.03) for i in range(3)], run_time=0.9)
            vo.wait_until("Only the bridge")
            self.play(Indicate(foot.body[3], color=QUESTION_C, scale_factor=1.04), run_time=0.8)
            self.play(FadeIn(errata, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- the voice agent never guesses
        fail = chip("a lookup fails", ERR_C, size=22, mono_font=False, fill=0.12).move_to([-4.8, 0.8, 0])
        agent = tag_box("library", "voice agent", None, LIB_C, width=2.6).move_to([-0.9, 0.8, 0])
        nova = tag_box("aws", "Nova", "the voice model", AWS_C_, width=2.4).move_to([4.5, 0.8, 0])
        note = chip("could not verify", QUESTION_C, size=22, mono_font=False, fill=0.12)
        memo = serif("a figure from memory", 26, S.GREY).move_to([1.8, -0.8, 0])
        memo_x = Cross(memo, stroke_color=ERR_C, stroke_width=5)
        code = VGroup(source_tag("code"), mono("src/voice/careonex_voice/knowledge/retrieval.py:23-27", 20, S.GREY)
                      ).arrange(RIGHT, buff=0.2).move_to([0, -2.2, 0])
        e4 = see("E4", "that story", size=20).next_to(code, DOWN, buff=0.25)
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(foot), FadeOut(errata), run_time=0.5)
            self.play(FadeIn(fail), FadeIn(agent), FadeIn(nova), run_time=0.7)
            a1 = Arrow(fail.get_right(), agent.get_left(), buff=0.1, color=ERR_C, stroke_width=3)
            self.play(GrowArrow(a1), run_time=0.5)
            vo.wait_until("tells Nova")
            note.move_to(agent.get_right() + RIGHT * 0.9)
            self.play(FadeIn(note), run_time=0.3)
            self.play(note.animate.move_to(nova.get_left() + LEFT * 1.1 + UP * 0.0), run_time=0.9)
            vo.wait_until("never a figure")
            self.play(FadeIn(memo), run_time=0.4)
            self.play(Create(memo_x), run_time=0.5)
            vo.wait_until("Episode four")
            self.play(FadeIn(code), FadeIn(e4), run_time=0.6)
            self.wait(vo.remaining())

        self.play(FadeOut(VGroup(fail, agent, nova, note, memo, memo_x, a1, code, e4)), run_time=0.5)
        card = pause_and_ponder(self, "A reply says 503 and its body is an HTML page.\nWho sent it?", seconds=8, width=10)

        # 6 ---------------------------------------------------------------- answer: the load balancer
        tbl2 = who_table()
        recep = person_glyph(AWS_C_, 0.9)
        page = VGroup(Rectangle(width=0.9, height=0.62, stroke_color=AWS_C_, stroke_width=2).set_fill(ENVELOPE_C, 0.95),
                      mono("<html>", 20, S.BG)).set_z_index(3)
        page[1].move_to(page[0])
        rec = VGroup(recep, page).arrange(RIGHT, buff=0.12)
        rec.next_to(tbl2.rows[4].gloss, RIGHT, buff=0.4)
        cap = VGroup(serif("~30 s after a deploy · no healthy target yet", 26, AWS_C_),
                     source_tag("notes", "deploy/retrieve/README.md:223-224")).arrange(DOWN, buff=0.15)
        cap.move_to([1.0, -2.85, 0])
        ours = chip("our 503s: JSON with an error code", CONTAINER_C, size=22, mono_font=False, fill=0.08)
        ours.move_to([3.6, 2.75, 0])
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(card), run_time=0.5)
            self.play(FadeIn(VGroup(tbl2.head, *tbl2.rows[:4])), run_time=0.6)
            vo.wait_until("Our five oh threes")
            self.play(FadeIn(ours), run_time=0.6)
            vo.wait_until("In Milestone 3")
            r5 = tbl2.rows[4]
            self.play(FadeIn(r5.who), GrowArrow(r5.arr), run_time=0.6)
            self.play(FadeIn(r5.badge, scale=1.4), FadeIn(r5.gloss), FadeIn(rec, shift=LEFT * 0.2), run_time=0.7)
            vo.wait_until("the load balancer answered")
            glow = SurroundingRectangle(r5, color=AWS_C_, buff=0.12, corner_radius=0.1, stroke_width=3)
            self.play(Create(glow), FadeIn(cap), run_time=0.8)
            self.wait(vo.remaining())

        # 7 ---------------------------------------------------------------- the seam: web has its own room
        badges5 = VGroup(*[r.badge for r in tbl2.rows])
        rest = VGroup(tbl2.head, glow, *[VGroup(r.arr, r.who, r.gloss) for r in tbl2.rows])
        col = VGroup(*[status_badge(c, t, size=24) for c, t, _, _ in ROWS]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        col.move_to([-5.0, 0.6, 0])
        web = tag_box("container", "web", "server.py · voice agent", CONTAINER_C, width=3.6).move_to([2.6, 0.5, 0])
        w_in = RoundedRectangle(width=4.2, height=web.height + 0.6, corner_radius=0.16, stroke_color=CONTAINER_C,
                                stroke_width=2.5)
        w_in = DashedVMobject(w_in.move_to(web), num_dashes=40)
        w_out = RoundedRectangle(width=5.0, height=web.height + 1.4, corner_radius=0.2, stroke_color=CONTAINER_C,
                                 stroke_width=4).move_to(web)
        w_lab = VGroup(serif("its own walls · its own localhost · its own address", 22, CONTAINER_C)).next_to(w_out, UP, buff=0.15)
        e6 = see("E6", size=20).next_to(w_out, DOWN, buff=0.15)
        fourth = VGroup(mono(ADDRESSES["D"], 22, ERR_C), serif("from inside web · connection refused", 22, ERR_C)
                        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        fbg = SurroundingRectangle(fourth, buff=0.15, corner_radius=0.08, color=ERR_C, stroke_width=2)
        fourth = VGroup(fbg, fourth).to_corner(DR, buff=0.6)
        room = serif("Everything so far: one network room.", 26).move_to([-3.4, -2.9, 0])
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(rec), FadeOut(cap), FadeOut(ours), run_time=0.5)
            self.play(FadeOut(rest), Transform(badges5, col), run_time=1.0)
            self.play(FadeIn(room, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("But web has")
            self.play(FadeIn(web), run_time=0.6)
            self.play(Create(w_in), Create(w_out), run_time=1.2)
            self.play(FadeIn(w_lab), FadeIn(e6), run_time=0.6)
            vo.wait_until("That is where")
            self.play(FadeIn(fourth, shift=UP * 0.1), run_time=0.7)
            self.play(Indicate(fourth, color=ERR_C, scale_factor=1.04), run_time=0.8)
            self.wait(vo.remaining())
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
