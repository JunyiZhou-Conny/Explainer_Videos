"""S08 · Russian dolls: Nova's events (V-C EventBrackets).

1. Stage 0: the SSO session's keys are copied into three environment variables (names only); boto3 vs the
   experimental streaming package.
2. The line opens: one two-way stream from web to Bedrock, events ride it.
3-6. The dolls build on the left ("we send"): sessionStart, promptStart, the closed SYSTEM block, the open USER
   AUDIO block with audioInput envelopes streaming in; the real JSON shown in the right column.
7. Quick check q7: 1,024 bytes -> 1,368 base64 characters -> 1,519-byte event; 47 KB/s vs 32 KB/s.
8. Nova's blocks on the right: USER transcript, ASSISTANT (SPECULATIVE) text and audio, toolUse -> door E4.
9. Card: our code moves bytes and keeps rules.
10. Hang-up: the dolls close inside-out.
11. Quick check q8: Nova never sees the browser.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CRATE_C, ERR_C, GUESS, LIB_C, LINE_C, NARRATION, NOVA_C, QUESTION, QUESTION_C, WEB_C, answer_card,
                    chip, crate, door, double_line, mono, quick_check, sans, serif, source_tag, sticky, tag_box)
from common import tracker as _tracker

SAY = NARRATION["S08"]


def tracker(active=None):
    return _tracker(active).shift(DOWN * 0.24)


def arrow(a, b, color=S.GREY, stroke=3):
    return Arrow(a, b, buff=0.05, color=color, stroke_width=stroke, tip_length=0.15,
                 max_tip_length_to_length_ratio=0.3)


def tick(color=CRATE_C, size=0.26):
    return VMobject(stroke_color=color, stroke_width=5).set_points_as_corners(
        [[-0.5, 0, 0], [-0.15, -0.38, 0], [0.5, 0.42, 0]]).scale_to_fit_width(size)


def cross(color=ERR_C, size=0.22):
    h = size / 2
    return VGroup(Line([-h, -h, 0], [h, h, 0], color=color, stroke_width=5),
                  Line([-h, h, 0], [h, -h, 0], color=color, stroke_width=5))


def ref(s):
    return mono(s, 20, S.GREY)


def json_card(lines, color=S.WHITE, size=20):
    """WHITE JSON note with one Text per line (leading spaces kept) so single lines can be highlighted."""
    body = VGroup()
    for s in lines:
        t = mono(s.lstrip(" "), size)
        t.indent = len(s) - len(s.lstrip(" "))
        body.add(t)
    body.arrange(DOWN, buff=0.09, aligned_edge=LEFT)
    cw = mono("0" * 20, size).width / 20
    for t in body:
        t.shift(RIGHT * cw * t.indent)
    bg = RoundedRectangle(width=body.width + 0.34, height=body.height + 0.28, corner_radius=0.08,
                          stroke_color=color, stroke_width=1.8).set_fill(S.BG, 0.95)
    bg.move_to(body)
    g = VGroup(bg, body)
    g.bg, g.body = bg, body
    return g


class Bracket(VGroup):
    """A nesting frame: left, top and right edges; the bottom edge is drawn only when the block closes."""

    def __init__(self, x0, x1, top, bot, color=NOVA_C, width=2.5, open_label=None, uuid=None):
        super().__init__()
        self.left = Line([x0, top, 0], [x0, bot, 0], color=color, stroke_width=width)
        self.top = Line([x0, top, 0], [x1, top, 0], color=color, stroke_width=width)
        self.right = Line([x1, top, 0], [x1, bot, 0], color=color, stroke_width=width)
        self.bottom = Line([x0, bot, 0], [x1, bot, 0], color=color, stroke_width=width)
        self.open_bottom = DashedLine([x0, bot, 0], [x1, bot, 0], color=color, stroke_width=1.5, dash_length=0.1,
                                      stroke_opacity=0.5)
        self.add(self.left, self.top, self.right)
        self.x0, self.x1, self.top_y, self.bot_y = x0, x1, top, bot
        self.label = None
        if open_label:
            self.label = chip(open_label, color, size=20, fill=0.0)
            self.label.bg.set_fill(S.BG, 1)
            self.label.move_to([x0 + 0.2 + self.label.width / 2, top, 0])
        self.uuid = None
        if uuid:
            self.uuid = chip(uuid, S.WHITE, size=20, fill=0.0)
            self.uuid.bg.set_fill(S.BG, 1)
            self.uuid.move_to([x1 - 0.2 - self.uuid.width / 2, top, 0])

    def opening(self):
        anims = [Create(self.left), Create(self.top), Create(self.right)]
        if self.label is not None:
            anims.append(FadeIn(self.label))
        return AnimationGroup(*anims)


def envelope(w=0.46, h=0.32):
    r = Rectangle(width=w, height=h, stroke_color=S.WHITE, stroke_width=1.5).set_fill(S.BG, 1)
    flap = VMobject(stroke_color=S.WHITE, stroke_width=1.2).set_points_as_corners(
        [r.get_corner(UL), r.get_center() + DOWN * h * 0.1, r.get_corner(UR)])
    sq = Square(side_length=h * 0.45, stroke_width=0).set_fill(CRATE_C, 0.9).move_to(r.get_center() + DOWN * h * 0.15)
    return VGroup(r, flap, sq)


class EventBrackets(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.trk = tracker("VoiceSession")

        # 1 ---------------------------------------------------------------- stage 0: credentials
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.5)
            badge = VGroup(chip("SSO session (~/.aws)", S.WHITE, size=22, fill=0.12),
                           chip("E0", S.GREY, size=20, fill=0.0)).arrange(RIGHT, buff=0.15)
            badge.move_to([-4.0, 2.25, 0])
            self.play(FadeIn(badge, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("The usual AWS library")
            rx0, rx1 = 0.9, 6.2
            b3 = VGroup(mono("boto3", 24), serif("Knowledge Base (E4)", 20, S.GREY)).arrange(RIGHT, buff=0.25)
            b3.move_to([rx0, 2.2, 0], aligned_edge=LEFT)
            ry = 1.55
            req = arrow([rx0 + 0.1, ry + 0.12, 0], [rx1 - 0.6, ry + 0.12, 0], S.GREY)
            rep = arrow([rx1 - 0.6, ry - 0.12, 0], [rx0 + 0.1, ry - 0.12, 0], S.GREY)
            self.play(FadeIn(b3), run_time=0.4)
            d1 = Dot(radius=0.08, color=S.WHITE).move_to(req.get_start())
            self.play(GrowArrow(req), run_time=0.4)
            self.play(d1.animate.move_to(req.get_end()), run_time=0.5)
            self.play(GrowArrow(rep), d1.animate.move_to(rep.get_end()), run_time=0.6)
            rr = serif("request, then reply", 20, S.GREY).next_to(rep, DOWN, buff=0.1)
            self.play(FadeIn(rr), FadeOut(d1), run_time=0.3)
            vo.wait_until("Nova Sonic needs a line")
            neq = serif("≠", 34, ERR_C).move_to([rx0 + 0.3, 0.55, 0])
            sdk = mono("aws_sdk_bedrock_runtime", 24).move_to([rx0, -0.15, 0], aligned_edge=LEFT)
            sub = serif("Nova stream · pinned <0.2.0", 20, S.GREY).next_to(sdk, DOWN, buff=0.1).align_to(sdk, LEFT)
            self.play(FadeIn(neq), FadeIn(sdk), run_time=0.5)
            ly = -1.25
            dl = double_line([rx0 + 0.1, ly, 0], [rx1 - 0.6, ly, 0], NOVA_C, gap=0.1)
            self.play(FadeIn(sub), Create(dl), run_time=0.5)
            da = Dot(radius=0.08, color=S.WHITE).move_to([rx0 + 0.1, ly + 0.1, 0])
            db = Dot(radius=0.08, color=NOVA_C).move_to([rx1 - 0.6, ly - 0.1, 0])
            self.play(da.animate.move_to([rx1 - 0.6, ly + 0.1, 0]), db.animate.move_to([rx0 + 0.1, ly - 0.1, 0]),
                      run_time=1.0, rate_func=linear)
            self.play(FadeOut(da), FadeOut(db), run_time=0.2)
            vo.wait_until("so AWS ships")
            exp = chip("experimental", NOVA_C, size=20, mono_font=False, fill=0.1).next_to(neq, RIGHT, buff=0.3)
            tg = source_tag("inferred").move_to([rx0, -2.0, 0], aligned_edge=LEFT)
            tn = serif("boto3 can't keep sending while Nova talks", 20, GUESS).next_to(tg, DOWN, buff=0.08)
            tn.align_to(tg, LEFT)
            self.play(FadeIn(exp), FadeIn(tg), FadeIn(tn), run_time=0.6)
            vo.wait_until("That package only reads keys")
            mod = chip("credentials.py · copies keys", WEB_C, size=20, fill=0.1).move_to([-4.0, 1.3, 0])
            names = ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN"]
            sts = VGroup(*[sticky(n, "<value never shown>", size=20) for n in names]).arrange(DOWN, buff=0.18)
            sts.move_to([-4.0, -0.75, 0])
            env = sans("ENVIRONMENT VARIABLES", 20, QUESTION_C).next_to(sts, UP, buff=0.2)
            self.play(FadeIn(env), run_time=0.4)
            vo.wait_until("so a short credentials module")
            a1 = arrow(badge.get_bottom(), mod.get_top(), S.GREY)
            self.play(FadeIn(mod), GrowArrow(a1), run_time=0.5)
            for s_ in sts:
                cp = badge[0].copy()
                self.play(cp.animate.move_to(s_).set_opacity(0), FadeIn(s_), run_time=0.5)
                self.remove(cp)
            vo.wait_until("If your session has expired")
            ex = VGroup(sans("EXPIRED?", 20, ERR_C), mono("Run: aws sso login …", 20, ERR_C)).arrange(RIGHT, buff=0.2)
            exb = VGroup(SurroundingRectangle(ex, buff=0.12, corner_radius=0.08, color=ERR_C, stroke_width=2), ex)
            exb.move_to([-3.6, -3.05, 0])
            cr = ref("credentials.py:1-3").move_to([3.4, -3.15, 0])
            self.play(FadeIn(exb), FadeIn(cr), run_time=0.5)

        # 2 ---------------------------------------------------------------- the line opens
        with self.voiceover(SAY[1]) as vo:
            self.clear_stage([self.trk])
            self.play(self.trk.stops[6].bg.animate.set_stroke(LINE_C).set_fill(LINE_C, 0.35),
                      self.trk.stops[5].bg.animate.set_stroke(S.GREY_DARK).set_fill(S.GREY_DARK, 0.08), run_time=0.4)
            web = tag_box("container", "web", "bridge + voice package", WEB_C, width=3.9).move_to([-4.45, 0.0, 0])
            bnd = DashedLine([0.3, 1.0, 0], [0.3, -1.4, 0], color=NOVA_C, dash_length=0.12)
            bl = sans("AWS", 20, NOVA_C).next_to(bnd, DOWN, buff=0.1)
            nova = tag_box("bedrock", "Nova 2.5 Sonic", "amazon.nova-2-5-sonic", NOVA_C, width=3.7).move_to([4.5, 0.0, 0])
            self.play(FadeIn(web), FadeIn(bnd), FadeIn(bl), run_time=0.5)
            vo.wait_until("one long-lived")
            ln = double_line(web.frame.get_right(), nova.frame.get_left(), LINE_C, gap=0.09, width=4)
            self.play(Create(ln), run_time=0.8)
            vo.wait_until("model Nova 2.5 Sonic")
            url = mono("https://bedrock-runtime.us-east-1.amazonaws.com", 20, S.GREY).move_to([0, -2.2, 0])
            self.play(FadeIn(nova), FadeIn(url), run_time=0.6)
            vo.wait_until("On it travel")
            xa, xb = web.frame.get_right()[0] + 0.3, nova.frame.get_left()[0] - 0.3
            outs = [envelope().move_to([xa, 0.3, 0]) for _ in range(4)]
            ins = [envelope().move_to([xb, -0.3, 0]) for _ in range(3)]
            for e in ins:
                e[2].set_fill(NOVA_C)
            an = [Succession(FadeIn(e, run_time=0.1), e.animate(rate_func=linear, run_time=1.3).move_to([xb, 0.3, 0]),
                             FadeOut(e, run_time=0.1)) for e in outs]
            an += [Succession(FadeIn(e, run_time=0.1), e.animate(rate_func=linear, run_time=1.3).move_to([xa, -0.3, 0]),
                              FadeOut(e, run_time=0.1)) for e in ins]
            self.play(LaggedStart(*an, lag_ratio=0.15), run_time=2.6)
            vo.wait_until("Like a radio protocol")
            zoom = json_card(['{"event": {"audioInput": {', '  "promptName": "<prompt-uuid>",',
                              '  "contentName": "<audio-uuid>",', '  "content": "…" }}}'])
            zoom.move_to([0, 1.95, 0])
            self.play(FadeIn(zoom, shift=DOWN * 0.15), run_time=0.6)
            self.play(*[Indicate(zoom.body[i], color=QUESTION_C, scale_factor=1.05) for i in (1, 2)], run_time=1.0)
            cap = serif("which conversation · which part", 24, QUESTION_C).move_to([0, -2.95, 0])
            self.play(FadeIn(cap), run_time=0.4)

        # 3 ---------------------------------------------------------------- dolls: session
        with self.voiceover(SAY[2]) as vo:
            self.clear_stage([self.trk])
            h1 = sans("WE SEND", 20, WEB_C).move_to([-5.9, 2.78, 0], aligned_edge=LEFT)
            h2 = sans("NOVA SENDS", 20, NOVA_C).move_to([1.35, 2.78, 0], aligned_edge=LEFT)
            down = Arrow([6.45, 2.2, 0], [6.45, -2.9, 0], buff=0, color=S.GREY_DARK, stroke_width=2, tip_length=0.15)
            self.play(FadeIn(h1), GrowArrow(down), run_time=0.5)   # NOVA SENDS waits for S08 beat 8 (QA: the JSON cards
            # on the right are what WE send; under a NOVA SENDS header they read as Nova's)
            sess = Bracket(-6.45, 0.95, 2.35, -3.25, open_label="sessionStart")
            prm = Bracket(-6.2, 0.7, 1.7, -2.8, open_label="promptStart", uuid="<prompt-uuid>")
            sysb = Bracket(-5.95, 0.45, 1.05, 0.4, color=S.WHITE, width=2, open_label="SYSTEM · text",
                           uuid="<system-uuid>")
            aud = Bracket(-5.95, 0.45, -0.1, -2.35, color=CRATE_C, width=2, open_label="USER · audio",
                          uuid="<audio-uuid>")
            vo.wait_until("The events nest")
            mini = VGroup(*[RoundedRectangle(width=w, height=h, corner_radius=0.08, stroke_color=NOVA_C, stroke_width=2)
                            for w, h in ((2.6, 1.6), (1.9, 1.05), (1.2, 0.5))]).move_to([3.9, 0.6, 0])
            ml = serif("session ⊃ prompt ⊃ content", 24).next_to(mini, DOWN, buff=0.25)
            self.play(LaggedStart(*[Create(m) for m in mini], lag_ratio=0.4), FadeIn(ml), run_time=1.4)
            vo.wait_until("We open the session")
            self.play(FadeOut(mini), FadeOut(ml), sess.opening(), run_time=0.8)
            js = json_card(['"sessionStart": {', '  "maxTokens": 256,', '  "topP": 0.9,', '  "temperature": 0.7,',
                            '  "endpointingSensitivity":', '      "MEDIUM" }'])
            js.move_to([3.9, 0.7, 0])
            mt = source_tag("measured").next_to(js, DOWN, buff=0.15).align_to(js, LEFT)
            self.play(FadeIn(js, shift=LEFT * 0.15), FadeIn(mt), run_time=0.6)
            vo.wait_until("max tokens of 256")
            hb = SurroundingRectangle(js.body[1], color=QUESTION_C, buff=0.05, stroke_width=2)
            note = serif("keeps replies short", 22, QUESTION_C).next_to(mt, DOWN, buff=0.15).align_to(js, LEFT)
            self.play(Create(hb), FadeIn(note), run_time=0.5)
            vo.wait_until("and endpointing medium")
            note2 = serif("pause length that means “done”", 22, QUESTION_C).move_to(note, aligned_edge=LEFT)
            self.play(Transform(hb, SurroundingRectangle(VGroup(js.body[4], js.body[5]), color=QUESTION_C, buff=0.05,
                                                         stroke_width=2)), Transform(note, note2), run_time=0.5)

        # 4 ---------------------------------------------------------------- promptStart
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(js), FadeOut(hb), FadeOut(note), FadeOut(mt), prm.opening(), FadeIn(prm.uuid),
                      run_time=0.7)
            jp = json_card(['"promptStart": {', '  "sampleRateHertz": 24000,',
                            '  "voiceId": "matthew",', '  "tools": [', '    lookup_program_info,',
                            '    intake_next_question,', '    save_intake,', '    set_conversation_language', '  ]}'])
            jp.move_to([3.9, 0.15, 0])
            self.play(FadeIn(jp, shift=LEFT * 0.15), run_time=0.6)
            hb = SurroundingRectangle(jp.body[1], color=QUESTION_C, buff=0.05, stroke_width=2)
            vo.wait_until("at 24 kilohertz")
            self.play(Create(hb), run_time=0.4)
            vo.wait_until("in the voice called")
            self.play(Transform(hb, SurroundingRectangle(jp.body[2], color=QUESTION_C, buff=0.05, stroke_width=2)),
                      run_time=0.4)
            vo.wait_until("with four tools")
            self.play(Transform(hb, SurroundingRectangle(VGroup(*jp.body[3:9]), color=QUESTION_C, buff=0.05,
                                                         stroke_width=2)), run_time=0.4)
            self.play(LaggedStart(*[Indicate(jp.body[i], color=QUESTION_C, scale_factor=1.04) for i in range(4, 8)],
                                  lag_ratio=0.3), run_time=1.4)

        # 5 ---------------------------------------------------------------- SYSTEM block
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(jp), FadeOut(hb), sysb.opening(), FadeIn(sysb.uuid), run_time=0.6)
            scroll = VGroup(*[Line([-5.7, y, 0], [-5.7, y, 0], color=S.WHITE, stroke_width=2) for y in (0.75, 0.6)])
            targets = [Line([-5.7, 0.75, 0], [0.2, 0.75, 0], color=S.WHITE, stroke_width=2),
                       Line([-5.7, 0.6, 0], [-1.5, 0.6, 0], color=S.WHITE, stroke_width=2)]
            self.add(scroll)
            self.play(*[Transform(s_, t) for s_, t in zip(scroll, targets)], run_time=1.0)
            vo.wait_until("7,944 characters")
            big = VGroup(mono("7,944", 44, S.WHITE), serif("characters of instructions", 24, S.GREY)
                         ).arrange(DOWN, buff=0.15).move_to([3.9, 0.7, 0])
            cl = chip("contentEnd", S.WHITE, size=20, fill=0.0)
            cl.bg.set_fill(S.BG, 1)
            cl.move_to([-2.6, 0.4, 0])
            self.play(FadeIn(big), run_time=0.5)
            self.play(Create(sysb.bottom), FadeIn(cl), run_time=0.6)
            closed = serif("closed at once", 22, S.GREY).next_to(big, DOWN, buff=0.3)
            self.play(FadeIn(closed), run_time=0.4)

        # 6 ---------------------------------------------------------------- USER AUDIO block, envelopes stream in
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(big), FadeOut(closed), aud.opening(), FadeIn(aud.uuid), run_time=0.7)
            ja = json_card(['"contentStart": {', '  "type": "AUDIO",', '  "role": "USER",', '  "interactive": true,',
                            '  "sampleRateHertz": 16000,', '  "encoding": "base64" }'])
            ja.move_to([3.9, 1.0, 0])
            self.play(FadeIn(ja, shift=LEFT * 0.15), run_time=0.5)
            vo.wait_until("and we never close it")
            self.play(Create(aud.open_bottom), run_time=0.4)
            opn = sans("STAYS OPEN", 20, CRATE_C).move_to([-2.75, -2.05, 0])
            self.play(FadeIn(opn), run_time=0.3)
            vo.wait_until("Every 32-millisecond frame")
            rate = mono("audioInput · 31 per second", 20, CRATE_C).move_to([-2.75, -1.6, 0])
            self.play(FadeIn(rate), run_time=0.3)
            envs = [envelope().move_to([-5.5, -0.75, 0]) for _ in range(9)]
            an = [Succession(FadeIn(e, run_time=0.1), e.animate(rate_func=linear, run_time=1.3).move_to([1.5, -0.75, 0]),
                             FadeOut(e, run_time=0.15)) for e in envs]
            self.play(LaggedStart(*an, lag_ratio=0.18), run_time=3.0)
            vo.wait_until("JSON can't carry raw bytes")
            cbig = crate("1,024 bytes", side=0.36).move_to([2.2, -1.15, 0])
            b64 = mono('"AAEC/f7+…"', 22, S.WHITE).move_to([4.9, -1.0, 0])
            ar = arrow(cbig[0].get_right(), b64.get_left(), S.GREY)
            bl = mono("base64 text", 20, S.GREY).next_to(b64, DOWN, buff=0.1)
            rf = ref("session.py:100-107").move_to([3.9, -2.25, 0])
            self.play(FadeIn(cbig), run_time=0.3)
            self.play(GrowArrow(ar), FadeIn(b64), FadeIn(bl), FadeIn(rf), run_time=0.6)
            more = [envelope().move_to([-5.5, -0.75, 0]) for _ in range(4)]
            an = [Succession(FadeIn(e, run_time=0.1), e.animate(rate_func=linear, run_time=1.3).move_to([1.5, -0.75, 0]),
                             FadeOut(e, run_time=0.15)) for e in more]
            self.play(LaggedStart(*an, lag_ratio=0.2), run_time=max(1.6, min(2.4, vo.remaining() - 0.1)))

        dolls = VGroup(h1, h2, down, sess, sess.label, prm, prm.label, prm.uuid, sysb, sysb.label, sysb.uuid,
                       sysb.bottom, scroll, cl, aud, aud.label, aud.uuid, aud.open_bottom, opn, rate)

        # 7 ---------------------------------------------------------------- quick check q7: sizes
        with self.voiceover(SAY[6]) as vo:
            self.clear_stage([self.trk])
            q = quick_check("1,024 bytes of your voice go into the WebSocket.\nHow many bytes leave web toward Nova?",
                            width=9.0)
            q.move_to([0, 1.85, 0])
            self.play(FadeIn(q, shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("About 1,519")
            y = -0.35
            s1 = VGroup(crate(side=0.5), mono("1,024 bytes", 22, CRATE_C)).arrange(DOWN, buff=0.12).move_to([-4.6, y, 0])
            s2 = VGroup(mono('"AAEC/f7+…"', 22), mono("1,368 base64 chars", 22)).arrange(DOWN, buff=0.12)
            s2.move_to([-0.2, y, 0])
            s3 = VGroup(envelope(0.9, 0.6), mono("1,519-byte event", 22)).arrange(DOWN, buff=0.12).move_to([4.3, y, 0])
            a1 = arrow(s1.get_right(), s2.get_left())
            a2 = arrow(s2.get_right(), s3.get_left())
            self.play(FadeIn(s1), run_time=0.4)
            self.play(GrowArrow(a1), FadeIn(s2), GrowArrow(a2), FadeIn(s3), run_time=0.9)
            vo.wait_until("Base 64 makes")
            l1 = serif("+ a third", 22, QUESTION_C).move_to([a1.get_center()[0], 0.45, 0])
            self.play(FadeIn(l1), run_time=0.4)
            vo.wait_until("and the JSON wrapper")
            l2 = serif("+ JSON wrapper", 22, QUESTION_C).move_to([a2.get_center()[0], 0.45, 0])
            self.play(FadeIn(l2), run_time=0.4)
            vo.wait_until("That is about 47")
            unit = 4.0 / 47
            r1 = Rectangle(width=32 * unit, height=0.36, stroke_width=0).set_fill(CRATE_C, 0.8)
            r2 = Rectangle(width=47 * unit, height=0.36, stroke_width=0).set_fill(NOVA_C, 0.8)
            t1 = serif("from the browser", 22).move_to([-1.3, -1.95, 0], aligned_edge=RIGHT)
            t2 = serif("to Nova", 22).move_to([-1.3, -2.55, 0], aligned_edge=RIGHT)
            r1.move_to([-1.1, -1.95, 0], aligned_edge=LEFT)
            r2.move_to([-1.1, -2.55, 0], aligned_edge=LEFT)
            v1 = mono("32 KB/s", 22).next_to(r1, RIGHT, buff=0.15)
            v2 = mono("≈ 47 KB/s", 22).next_to(r2, RIGHT, buff=0.15)
            tg = source_tag("inferred", "31.25 × 1,519").move_to([0, -3.25, 0])
            self.play(GrowFromEdge(r1, LEFT), FadeIn(t1), FadeIn(v1), run_time=0.5)
            self.play(GrowFromEdge(r2, LEFT), FadeIn(t2), FadeIn(v2), FadeIn(tg), run_time=0.6)

        # 8 ---------------------------------------------------------------- Nova's blocks on the right
        with self.voiceover(SAY[7]) as vo:
            self.clear_stage([self.trk], run_time=0.5)
            self.play(FadeIn(dolls), run_time=0.6)
            nx0, nx1 = 1.35, 6.35
            u = Bracket(nx0, nx1, 2.35, 0.95, open_label="contentStart · USER")
            utext = serif("“" + QUESTION.replace("for MLTSS", "\nfor MLTSS") + "”", 22, QUESTION_C)
            ulab = mono("textOutput", 20, S.GREY)
            ug = VGroup(ulab, utext).arrange(DOWN, buff=0.08, aligned_edge=LEFT).move_to([nx0 + 0.25, 1.6, 0],
                                                                                        aligned_edge=LEFT)
            vo.wait_until("First, what it heard")
            self.play(u.opening(), run_time=0.5)
            self.play(FadeIn(ug), Create(u.bottom), run_time=0.6)
            vo.wait_until("Then what it is about to say")
            asb = Bracket(nx0, nx1, 0.6, -1.25, open_label="contentStart · ASSISTANT")
            spec = chip("SPECULATIVE", QUESTION_C, size=20, mono_font=False, fill=0.12)
            spec.move_to([nx0 + 0.25, 0.15, 0], aligned_edge=LEFT)
            tx = VGroup(mono("textOutput", 20, S.GREY), serif("→ the bubble", 22)).arrange(RIGHT, buff=0.15)
            tx.move_to([nx0 + 0.25, -0.35, 0], aligned_edge=LEFT)
            self.play(asb.opening(), run_time=0.5)
            self.play(FadeIn(spec), run_time=0.4)
            vo.wait_until("we record that speculative")
            self.play(FadeIn(tx), Indicate(spec, color=QUESTION_C), run_time=0.8)
            vo.wait_until("Then the audio itself")
            ao = mono("audioOutput × N", 20, CRATE_C).move_to([nx0 + 0.25, -0.85, 0], aligned_edge=LEFT)
            crs = VGroup(*[crate(side=0.22) for _ in range(6)]).arrange(RIGHT, buff=0.08).next_to(ao, RIGHT, buff=0.2)
            self.play(FadeIn(ao), LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in crs], lag_ratio=0.2), run_time=1.0)
            vo.wait_until("And sometimes")
            tu = chip("toolUse", NOVA_C, size=22, fill=0.25).move_to([nx0 + 1.0, -1.85, 0])
            dr = door("E4", height=0.6).move_to([5.9, -1.75, 0])
            self.play(FadeIn(tu, shift=DOWN * 0.1), FadeIn(dr), run_time=0.5)
            vo.wait_until("and that door")
            self.play(tu.animate.move_to(dr[0]).scale(0.5).set_opacity(0), run_time=1.0)
            pn = VGroup(sans("NOT YET WATCHED LIVE", 20, GUESS),
                        serif("names as our reader expects them", 20, GUESS)).arrange(DOWN, buff=0.06,
                                                                                         aligned_edge=LEFT)
            pn.move_to([nx0, -2.75, 0], aligned_edge=LEFT)
            self.play(FadeIn(pn), run_time=0.4)
        novacol = VGroup(u, u.label, u.bottom, ug, asb, asb.label, spec, tx, ao, crs, dr, pn)

        # 9 ---------------------------------------------------------------- our code vs Nova
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(novacol), run_time=0.5)
            hd = sans("OUR CODE", 22, WEB_C)
            rows = VGroup(*[VGroup(cross(size=0.2), serif(t, 24)).arrange(RIGHT, buff=0.2)
                            for t in ("speech recognition", "reasoning", "speech")]).arrange(DOWN, buff=0.15,
                                                                                            aligned_edge=LEFT)
            nv = VGroup(sans("NOVA", 22, NOVA_C), serif("all three", 24)).arrange(RIGHT, buff=0.2)
            mv = serif("We move bytes\nand keep rules.", 28, QUESTION_C)
            card = VGroup(hd, rows, nv, mv).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
            cbg = SurroundingRectangle(card, buff=0.3, corner_radius=0.12, color=S.GREY, stroke_width=2)
            cbg.set_fill(S.BG, 0.95)
            grp = VGroup(cbg, card).move_to([3.85, 0.1, 0])
            self.play(FadeIn(cbg), FadeIn(hd), run_time=0.5)
            for r, an in zip(rows, ["There is no speech recognition", "no reasoning", "and no voice in it"]):
                vo.wait_until(an)
                self.play(FadeIn(r, shift=RIGHT * 0.1), run_time=0.4)
            vo.wait_until("Nova does all three")
            self.play(FadeIn(nv), run_time=0.4)
            vo.wait_until("We move bytes")
            self.play(FadeIn(mv, shift=UP * 0.1), run_time=0.5)

        # 10 --------------------------------------------------------------- hang-up: inside-out
        with self.voiceover(SAY[9]) as vo:
            self.play(FadeOut(grp), FadeOut(rate), FadeOut(opn), run_time=0.5)
            ends = [(aud, "contentEnd", -4.7), (prm, "promptEnd", -2.6), (sess, "sessionEnd", -0.6)]
            ancs = ["the audio block", "then the prompt", "then the session"]
            for (b, lab, x), an in zip(ends, ancs):
                vo.wait_until(an)
                c = chip(lab, NOVA_C, size=20, fill=0.0)
                c.bg.set_fill(S.BG, 1)
                c.move_to([x, b.bot_y, 0])
                anims = [Create(b.bottom), FadeIn(c, shift=UP * 0.1)]
                if b is aud:
                    anims.append(FadeOut(aud.open_bottom))
                self.play(*anims, run_time=0.6)
                self.add(c)
            s11 = chip("S11", S.GREY, size=20, fill=0.0).move_to([1.8, -3.25, 0])
            self.play(FadeIn(s11), run_time=0.3)

        # 11 --------------------------------------------------------------- quick check q8
        with self.voiceover(SAY[10]) as vo:
            self.clear_stage([self.trk])
            q = quick_check("Does Nova ever see our browser?", width=7.0)
            q.move_to([0, 2.0, 0])
            self.play(FadeIn(q, shift=DOWN * 0.15), run_time=0.6)
            y = -1.2
            brw = chip("browser", S.WHITE, size=22, mono_font=False, fill=0.08).move_to([-5.3, y, 0])
            web = tag_box("container", "web", "the bridge", WEB_C, width=2.8).move_to([-0.6, y, 0])
            nov = tag_box("bedrock", "Nova", None, NOVA_C, width=2.4).move_to([4.6, y, 0])
            l1 = double_line(brw.get_right() + RIGHT * 0.05, web.frame.get_left(), LINE_C, gap=0.07)
            l2 = double_line(web.frame.get_right(), nov.frame.get_left(), NOVA_C, gap=0.07)
            t1 = mono("/ws/voice", 20, LINE_C).next_to(l1, UP, buff=0.12)
            t2 = serif("one stream", 22, NOVA_C).next_to(l2, UP, buff=0.12)
            self.play(FadeIn(brw), FadeIn(web), FadeIn(nov), Create(l1), Create(l2), FadeIn(t1), FadeIn(t2),
                      run_time=0.8)
            vo.wait_until("No. Nova sees")
            a = answer_card("No. One stream from web.", width=7.0).move_to([0, 0.55, 0])
            self.play(FadeIn(a, shift=UP * 0.1), run_time=0.5)
            e1 = envelope().move_to(web.frame.get_right() + RIGHT * 0.3)
            self.play(e1.animate(rate_func=linear).move_to(nov.frame.get_left() + LEFT * 0.3), run_time=1.0)
            self.remove(e1)
            vo.wait_until("The browser's line ends")
            stop = Line(web.frame.get_left() + UP * 0.45, web.frame.get_left() + DOWN * 0.45, color=ERR_C,
                        stroke_width=6)
            en = serif("the browser's line ends at the bridge", 24, LINE_C).move_to([-1.2, -2.6, 0])
            self.play(Create(stop), FadeIn(en), run_time=0.6)
        self.wait(1.0)
        self.play(*[FadeOut(mo) for mo in self.mobjects], run_time=0.9)
        self.wait(0.2)
