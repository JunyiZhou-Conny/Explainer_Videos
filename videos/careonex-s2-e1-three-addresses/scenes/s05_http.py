"""S05 · Anatomy of an HTTP request (V-E1d HttpEnvelope).

1. The real bytes the voice tool sends (MEASURED, scratch run, socket listener), simplest case.
2. The request line: POST /retrieve HTTP/1.1 with glosses.
3. The header stickers, exactly as captured; Host and User-Agent notes are INFERRED (in Compose / in the container).
4. The fold and the JSON body (query highlighted).
5. The code that wrote it: retrieval.py:30-36, :98 (reformatted); see E4 for the fuller letter.
6. Quick check q3: Content-Type.
7. The reply to GET /health (MEASURED): 200 OK, server: uvicorn, JSON body.
8. FastAPI's form (api/models.py:16-25): {"query":"x"} -> 422, our function never runs (MEASURED).
9. M3 variant (practice key, mock mode, MEASURED): no x-api-key -> 401; with it -> 200 (api/auth.py:27-33, 5eba552).
10. Quick check q4: locally the key check is off; the door sign is the guard.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C_, CONTAINER_C, DOOR_C, ENVELOPE_C, ERR_C, GUESS, HEALTH_REPLY, NARRATION, OK_C_,
                    QUESTION_C, REPLY_422, WHO_C, WIRE_REQUEST, answer_card, chip, code_lines, envelope_glyph,
                    dim, inferred, mono, quick_check, residents_sign, sans, see, serif, source_tag, status_badge, tag_box,
                    tracker)

SAY = NARRATION["S05"]

INK = S.BG                 # text on the white paper
INK_PINK = "#B0306A"       # PINK, darkened so it reads on white
INK_GREY = "#6B7078"
PAPER_L, PAPER_T = -6.3, 2.35
SIZE = 22


def on_paper(s, color=INK, size=SIZE):
    return mono(s, size, color)


def paper_rect(x0, y0, x1, y1):
    r = RoundedRectangle(width=x1 - x0, height=y0 - y1, corner_radius=0.06, stroke_color=S.GREY,
                         stroke_width=1.5).set_fill(ENVELOPE_C, 0.97)
    return r.move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])


def rider(color=QUESTION_C):
    d = Circle(radius=0.17, stroke_width=0).set_fill(color, 1)
    return VGroup(d, envelope_glyph(width=0.2).move_to(d)).set_z_index(8)


def top_tracker():
    t = tracker("retrieve")
    return t.shift(DOWN * (t.get_top()[1] - 3.5))


def panel(header, lines, size=20, colors=None):
    """Monospace panel with every row >= 20 pt (header included)."""
    colors = colors or {}
    rows = [mono(header, 20, S.GREY)] + [mono(t, size, colors.get(i, S.WHITE)) for i, t in enumerate(lines)]
    inner = VGroup(*rows).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.26, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.body = VGroup(*rows[1:])
    return g


def reply_card(code: str, text: str, lines: list[str], size: float = 20) -> VGroup:
    b = status_badge(code, text, size=24)
    body = VGroup(*[mono(s, size, ERR_C if not code.startswith("2") else S.WHITE) for s in lines]).arrange(
        DOWN, buff=0.06, aligned_edge=LEFT)
    return VGroup(b, body).arrange(RIGHT, buff=0.3)


class HttpEnvelopeScene(VoiceScene):
    def construct(self):
        trk = top_tracker()

        # ---------------------------------------------------------------- the request envelope (as captured)
        req = WIRE_REQUEST
        row_y = [2.05 - 0.33 * i for i in range(7)]          # request line + 6 headers
        method = on_paper("POST", INK_PINK)
        pth = on_paper("/retrieve", INK_PINK)
        ver = on_paper("HTTP/1.1", INK_GREY)
        rline = VGroup(method, pth, ver).arrange(RIGHT, buff=0.2)
        heads = VGroup(*[on_paper(s, INK_GREY if s.startswith(("Accept", "Connection")) else INK) for s in req[1:7]])
        rows = VGroup(rline, *heads)
        for r, y in zip(rows, row_y):
            r.move_to([0, y, 0]).align_to([PAPER_L + 0.25, 0, 0], LEFT)
        paper_small = paper_rect(PAPER_L, PAPER_T, -0.4, row_y[-1] - 0.3)
        body_y = [row_y[-1] - 0.62, row_y[-1] - 0.95]
        q_open = on_paper('{"query": ')
        q_str = on_paper('"What is the income limit for MLTSS in New Jersey?"')
        q_end = on_paper(",")
        b0 = VGroup(q_open, q_str, q_end).arrange(RIGHT, buff=0.0, aligned_edge=DOWN)
        b1 = on_paper(' "top_k": 5, "search_mode": "baseline"}')
        for r, y in zip((b0, b1), body_y):
            r.move_to([0, y, 0]).align_to([PAPER_L + 0.25, 0, 0], LEFT)
        b1.shift(RIGHT * 0.13)
        hl = Rectangle(width=q_str.width + 0.0, height=q_str.height + 0.14, stroke_width=0).set_fill(QUESTION_C, 0.85)
        hl.move_to(q_str)
        paper_big = paper_rect(PAPER_L, PAPER_T, max(b0.get_right()[0], -0.4) + 0.3, body_y[-1] - 0.3)
        fold_y = row_y[-1] - 0.3
        fold = DashedVMobject(Line([PAPER_L + 0.1, fold_y, 0], [paper_big.get_right()[0] - 0.1, fold_y, 0],
                                   color=S.GREY, stroke_width=1.5), num_dashes=40)
        paper = paper_small.copy()

        # 1 ---------------------------------------------------------------- the real bytes
        cap = serif("the bytes the voice tool sends · simplest case: no caller details yet", 22)
        meas = source_tag("measured", "scratch run, socket listener")
        cap.next_to(trk, DOWN, buff=0.12)
        meas.move_to([0, -3.25, 0])
        top = VGroup(cap, meas)
        voice = chip("voice tool", CONTAINER_C, size=20, mono_font=False, fill=0.15).move_to([-4.5, -2.6, 0])
        lis = chip("small listener", S.GREY, size=20, mono_font=False, fill=0.1).move_to([4.5, -2.6, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("HTTP is a letter")
            self.play(FadeIn(voice), FadeIn(lis), run_time=0.5)
            g = envelope_glyph(width=0.5).move_to(voice.get_right() + RIGHT * 0.4)
            self.play(FadeIn(g), run_time=0.2)
            self.play(g.animate.move_to(lis.get_left() + LEFT * 0.4), run_time=1.2)
            vo.wait_until("caught by")
            self.play(Indicate(lis, color=S.WHITE), run_time=0.6)
            self.play(ReplacementTransform(g, paper), FadeIn(rows, lag_ratio=0.05), run_time=1.2)
            vo.wait_until("This is the simplest")
            self.play(FadeIn(top, shift=DOWN * 0.1), run_time=0.6)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- the request line
        gx = 0.2
        gl = [VGroup(mono("POST", 22, DOOR_C), serif("= here is something to process", 22)),
              VGroup(mono("GET", 22, DOOR_C), serif("= give me", 22)),
              VGroup(mono("/retrieve", 22, DOOR_C), serif("= the function behind the door", 22)),
              VGroup(mono("HTTP/1.1", 22, S.GREY), serif("= the protocol version", 22))]
        for i, g in enumerate(gl):
            g.arrange(RIGHT, buff=0.15).move_to([0, 1.9 - 0.5 * i, 0]).align_to([gx, 0, 0], LEFT)
        mark = SurroundingRectangle(rline, color=DOOR_C, buff=0.06, stroke_width=3)
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(voice), FadeOut(lis), heads.animate.set_opacity(0.25), Create(mark), run_time=0.8)
            vo.wait_until("The method, POST")
            self.play(Indicate(method, color=DOOR_C), FadeIn(gl[0], shift=LEFT * 0.1), run_time=0.8)
            vo.wait_until("GET would")
            self.play(FadeIn(gl[1], shift=LEFT * 0.1), run_time=0.6)
            vo.wait_until("Then the path")
            self.play(Indicate(pth, color=DOOR_C), FadeIn(gl[2], shift=LEFT * 0.1), run_time=0.8)
            vo.wait_until("Then the protocol")
            self.play(Indicate(ver, color=S.GREY), FadeIn(gl[3], shift=LEFT * 0.1), run_time=0.8)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- the header stickers
        # heads: 0 Accept-Encoding, 1 Content-Length, 2 Host, 3 User-Agent, 4 Content-Type, 5 Connection
        def note(i, s, color=S.WHITE, font=serif):
            t = font(s, 22, color)
            return t.move_to([0, heads[i].get_y(), 0]).align_to([gx, 0, 0], LEFT)
        n_host = note(2, "→ in Compose: retrieve:8080", GUESS)
        n_type = note(4, "→ the body is JSON")
        n_len = note(1, "→ how many bytes to expect")
        n_ua = note(3, "→ in the container: 3.12", GUESS)
        n_conn = note(5, "→ hang up after one reply")
        guess = inferred("PURPLE = the Compose case")
        guess.move_to([0, -1.4, 0]).align_to([gx, 0, 0], LEFT)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(*gl)), FadeOut(mark), heads.animate.set_opacity(1), run_time=0.6)
            self.play(LaggedStart(*[Indicate(h, color=INK_PINK, scale_factor=1.04) for h in heads], lag_ratio=0.15),
                      run_time=1.4)
            for anchor, i, n in (("Host names", 2, n_host), ("Content type says", 4, n_type),
                                 ("Content length", 1, n_len), ("User agent", 3, n_ua), ("And connection", 5, n_conn)):
                vo.wait_until(anchor)
                box = SurroundingRectangle(heads[i], color=DOOR_C, buff=0.05, stroke_width=2.5)
                self.play(Create(box), FadeIn(n, shift=LEFT * 0.1), run_time=0.6)
                self.play(FadeOut(box), run_time=0.3)
                if i == 2:
                    self.play(FadeIn(guess), run_time=0.4)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- the fold and the body
        notes = VGroup(n_host, n_type, n_len, n_ua, n_conn, guess)
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(notes), run_time=0.5)
            self.play(Transform(paper, paper_big), run_time=0.7)
            vo.wait_until("one blank line")
            self.play(Create(fold), run_time=0.6)
            vo.wait_until("and the body")
            self.play(FadeIn(b0), FadeIn(b1), run_time=0.8)
            vo.wait_until("with the question")
            self.play(FadeIn(hl), run_time=0.5)
            self.bring_to_front(q_str)
            vo.wait_until("top k")
            u = Underline(b1[1:11], color=INK_PINK, buff=0.03)
            self.play(Create(u), run_time=0.5)
            self.wait(vo.remaining())
        env = VGroup(paper, rows, fold, hl, b0, b1, u)

        # 5 ---------------------------------------------------------------- the code that wrote it
        code = panel("src/voice/careonex_voice/knowledge/retrieval.py:30-36 · :98 · reformatted", ['headers = {"content-type": "application/json"}',
                           'if os.environ.get("CAREONEX_RETRIEVE_API_KEY"):',
                           '    headers["x-api-key"] = …',
                           'req = urllib.request.Request(url, data=…, headers=headers, method="POST")',
                           '…',
                           '_post_json(f"{RETRIEVE_URL}/retrieve", payload, RETRIEVE_TIMEOUT_S)'])
        code.move_to([0, -3.55 + code.height / 2, 0])
        e4 = VGroup(see("E4", size=20), serif("the fuller letter: age, county, program", 22, S.GREY)).arrange(RIGHT, buff=0.2)
        e4.move_to([0, 3.3, 0])
        cl = code.body

        def pair(i, target, color=QUESTION_C):
            return [Create(SurroundingRectangle(cl[i], color=color, buff=0.04, stroke_width=2.5)),
                    Create(SurroundingRectangle(target, color=color, buff=0.04, stroke_width=2.5))]
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(trk), env.animate.shift(UP * 0.55), FadeOut(top), run_time=0.7)
            self.play(FadeIn(code, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("It sets the content")
            a = pair(0, heads[4])
            self.play(*a, run_time=0.7)
            vo.wait_until("adds a key header")
            nokey = serif("no key configured: no sticker", 22, S.GREY).next_to(code, UP, buff=0.12).align_to(code, RIGHT)
            b = [Create(SurroundingRectangle(cl[1:3], color=S.GREY, buff=0.04, stroke_width=2))]
            self.play(*b, FadeIn(nokey), run_time=0.7)
            vo.wait_until("and posts the JSON")
            c = pair(3, rline)
            d = pair(5, VGroup(b0, b1))
            self.play(*c, *d, run_time=0.9)
            vo.wait_until("once per lookup")
            tok = rider().move_to(cl[5].get_right() + RIGHT * 0.3)
            self.play(FadeIn(tok, scale=0.5), run_time=0.3)
            self.play(tok.animate.shift(RIGHT * 1.5).set_opacity(0), run_time=0.6)
            vo.wait_until("In a real call")
            self.play(FadeIn(e4, shift=DOWN * 0.1), run_time=0.6)
            self.wait(vo.remaining())
            boxes = [m for m in self.mobjects if isinstance(m, SurroundingRectangle)]

        # 6 ---------------------------------------------------------------- quick check q3
        qc = quick_check("Which line tells retrieve that the body is JSON?", width=9.5).move_to([0, -2.3, 0])
        ans = answer_card("Content-Type: application/json", width=9.5).move_to([0, -2.3, 0])
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(code), FadeOut(nokey), FadeOut(e4), *[FadeOut(bx) for bx in boxes], run_time=0.5)
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Content type: application")
            glow = SurroundingRectangle(heads[4], color=QUESTION_C, buff=0.05, stroke_width=4)
            self.play(Create(glow), ReplacementTransform(qc, ans), run_time=0.8)
            self.play(Indicate(heads[4], color=INK_PINK, scale_factor=1.05), run_time=0.8)
            self.wait(vo.remaining())

        # 7 ---------------------------------------------------------------- the reply is a letter too
        trk2 = top_tracker()
        curl = VGroup(chip("you", S.GREY, size=20, mono_font=False, fill=0.08),
                      mono("curl -v localhost:8080/health", 22, S.WHITE)).arrange(RIGHT, buff=0.2)
        curl.move_to([-3.2, 2.35, 0])
        rbox = tag_box("container", "retrieve", "uvicorn · FastAPI", CONTAINER_C, width=2.8).move_to([4.6, 2.3, 0])
        badge = status_badge("HTTP/1.1 200", "OK", size=26)
        rh = VGroup(*[on_paper(s) for s in HEALTH_REPLY[1:4]]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        rb = on_paper(HEALTH_REPLY[5])
        stack = VGroup(rh, rb).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        rpaper = RoundedRectangle(width=stack.width + 0.8, height=stack.height + 0.6, corner_radius=0.06,
                                  stroke_color=S.GREY, stroke_width=1.5).set_fill(ENVELOPE_C, 0.97)
        rpaper.move_to([0, -0.9, 0])
        stack.move_to(rpaper)
        rfold = DashedVMobject(Line([rpaper.get_left()[0] + 0.1, rh.get_bottom()[1] - 0.2, 0],
                                    [rpaper.get_right()[0] - 0.1, rh.get_bottom()[1] - 0.2, 0],
                                    color=S.GREY, stroke_width=1.5), num_dashes=24)
        badge.next_to(rpaper, UP, buff=0.12)
        rmeas = source_tag("measured", "curl -v, scratch run").next_to(rpaper, DOWN, buff=0.25)
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(env), FadeOut(glow), FadeOut(ans), FadeIn(trk2), run_time=0.7)
            self.play(FadeIn(curl), FadeIn(rbox), run_time=0.6)
            vo.wait_until("Ask retrieve")
            tok = rider().move_to(curl.get_right() + RIGHT * 0.2)
            self.play(FadeIn(tok, scale=0.5), run_time=0.2)
            self.play(tok.animate.move_to(rbox.get_left() + LEFT * 0.1), run_time=0.9)
            self.play(Indicate(rbox, color=CONTAINER_C), FadeOut(tok), run_time=0.5)
            back = envelope_glyph(width=0.5).move_to(rbox.get_bottom() + DOWN * 0.3)
            self.play(FadeIn(back), run_time=0.2)
            self.play(ReplacementTransform(back, rpaper), run_time=0.8)
            vo.wait_until("two hundred")
            self.play(FadeIn(badge, scale=1.6), run_time=0.5)
            vo.wait_until("Then its own headers")
            self.play(FadeIn(rh, lag_ratio=0.3), run_time=0.9)
            vo.wait_until("Then a body")
            self.play(Create(rfold), FadeIn(rb), FadeIn(rmeas), run_time=0.8)
            self.wait(vo.remaining())

        # ---------------------------------------------------------------- the stage inside retrieve
        frame = RoundedRectangle(width=8.9, height=2.6, corner_radius=0.14, stroke_color=CONTAINER_C,
                                 stroke_width=2.5).set_fill(CONTAINER_C, 0.04).move_to([1.85, 1.5, 0])
        flab = sans("RETRIEVE CONTAINER", 20, CONTAINER_C).next_to(frame.get_corner(UR), DL, buff=0.1)
        door_r = RoundedRectangle(width=0.3, height=0.6, corner_radius=0.05, stroke_color=DOOR_C,
                                  stroke_width=3).set_fill(DOOR_C, 0.35).move_to([frame.get_left()[0], 1.5, 0])
        guard = tag_box("guard", "key reader", "x-api-key", ENVELOPE_C, width=2.6, fill=0.04, name_size=22).move_to([-1.1, 1.5, 0])
        form = tag_box("fastapi", "form check", "RetrieveRequest", CONTAINER_C, width=2.6, name_size=22).move_to([1.75, 1.5, 0])
        fn = tag_box("our code", "retrieve()", "search runs here", CONTAINER_C, width=2.6, name_size=22).move_to([4.75, 1.5, 0])
        off = sans("OFF · no key set", 20, S.GREY).next_to(guard, UP, buff=0.08)
        guard_dim = dim(guard.copy(), 0.3)
        fn_orig = fn.copy()
        sender = chip("you · curl", S.GREY, size=20, mono_font=False, fill=0.08).move_to([-5.3, 1.5, 0])
        lane = 0.42   # tokens ride under the boxes

        def ride_to(mob, x, run_time=1.2):
            pts = [mob.get_center(), [door_r.get_x() - 0.3, mob.get_y(), 0], [door_r.get_x() + 0.2, lane, 0],
                   [x, lane, 0]]
            p = VMobject().set_points_as_corners([np.array(q, dtype=float) for q in pts])
            return MoveAlongPath(mob, p, run_time=run_time)

        # 8 ---------------------------------------------------------------- FastAPI's form: 422
        models = panel("src/retrieve/careonex_retrieve/api/models.py:16-25 · reformatted",
                       ["class RetrieveRequest(BaseModel):",
                        "    query: str = Field(min_length=2, max_length=1000)",
                        "    top_k: int = Field(default=…, ge=1, le=20)"], size=22)
        models.move_to([0, -3.55 + models.height / 2, 0])
        r422 = reply_card("422", "", ['{"detail":[{"type":"string_too_short", …',
                                      ' "msg":"String should have at least 2 characters"}]}'])
        r422.move_to([0, -0.35, 0])
        never = serif("FastAPI answers; our function never runs", 24, ERR_C).next_to(r422, DOWN, buff=0.2)
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(VGroup(curl, rbox, badge, rpaper, rh, rb, rfold, rmeas)), run_time=0.6)
            self.play(Create(frame), FadeIn(flab), FadeIn(door_r), FadeIn(form), FadeIn(fn), FadeIn(sender),
                      FadeIn(guard_dim), FadeIn(off), run_time=1.0)
            vo.wait_until("The query must")
            self.play(FadeIn(models, shift=UP * 0.2), run_time=0.7)
            self.play(Indicate(models.body[1], color=QUESTION_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("and top k")
            self.play(Indicate(models.body[2], color=QUESTION_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("Send a one-letter")
            letter = VGroup(chip('{"query":"x"}', QUESTION_C, size=20, fill=0.2)).set_z_index(8)
            letter.next_to(sender, DOWN, buff=0.2)
            self.play(FadeIn(letter), run_time=0.3)
            self.play(ride_to(letter, form.get_left()[0] - 0.2), run_time=1.3)
            self.play(Indicate(form, color=ERR_C), Flash(letter, color=ERR_C), run_time=0.6)
            self.play(FadeOut(letter), FadeIn(r422, shift=LEFT * 0.4), fn.animate.become(dim(fn.copy(), 0.35)), run_time=0.7)
            self.play(FadeIn(never), run_time=0.5)
            self.wait(vo.remaining())

        # 9 ---------------------------------------------------------------- M3 variant: 401 / 200
        m3 = DashedVMobject(SurroundingRectangle(VGroup(frame, sender), buff=0.18, corner_radius=0.15,
                                                 color=AWS_C_, stroke_width=2), num_dashes=70)
        m3lab = VGroup(sans("M3 VARIANT", 20, AWS_C_), serif("retrieve with a practice key, mock mode", 22, AWS_C_),
                       source_tag("measured")).arrange(RIGHT, buff=0.2)
        m3lab.next_to(m3, DOWN, buff=0.1).align_to(m3, LEFT)
        r401 = reply_card("401", "", ['{"error":"unauthorized",', ' "message":"Missing or wrong x-api-key header."}'])
        r401.move_to([0, -0.85, 0])
        r200 = status_badge("200", "OK", size=26).move_to([0, -1.85, 0])
        auth = panel("api/auth.py:27-33", ["require_api_key → secrets.compare_digest(…)"]).move_to([-2.3, -2.9, 0])
        helen = chip("5eba552 · 11-11 · Helen", WHO_C["Helen"], size=20, fill=0.12)
        helen.next_to(auth, RIGHT, buff=0.3)
        guard_on = guard.copy()
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(models), FadeOut(r422), FadeOut(never), FadeOut(off), fn.animate.become(fn_orig),
                      run_time=0.6)
            self.play(Create(m3), FadeIn(m3lab), run_time=0.8)
            vo.wait_until("When retrieve has a key")
            self.play(ReplacementTransform(guard_dim, guard_on), run_time=0.7)
            vo.wait_until("a guard at the door")
            l1 = chip('{"query": …}', QUESTION_C, size=20, fill=0.2).set_z_index(8).next_to(sender, DOWN, buff=0.2)
            self.play(FadeIn(l1), run_time=0.3)
            self.play(ride_to(l1, guard_on.get_left()[0] - 0.2), run_time=1.2)
            self.play(Indicate(guard_on, color=ERR_C), Flash(l1, color=ERR_C), run_time=0.6)
            self.play(FadeOut(l1), FadeIn(r401, shift=LEFT * 0.4), run_time=0.6)
            vo.wait_until("With the right key")
            l2 = VGroup(chip('{"query": …}', QUESTION_C, size=20, fill=0.2),
                        chip("X-Api-Key: <API_KEY>", ENVELOPE_C, size=20, fill=0.15)).arrange(RIGHT, buff=0.08)
            l2.set_z_index(8).next_to(sender, DOWN, buff=0.2).align_to(sender, LEFT)
            self.play(FadeIn(l2), run_time=0.4)
            self.play(ride_to(l2, 3.4, run_time=1.6), run_time=1.6)
            self.play(Indicate(fn, color=OK_C_), FadeOut(l2), FadeIn(r200, scale=1.5), run_time=0.7)
            vo.wait_until("Helen added")
            self.play(FadeIn(auth), FadeIn(helen, shift=LEFT * 0.1), run_time=0.7)
            self.wait(vo.remaining())

        # 10 --------------------------------------------------------------- quick check q4
        qc4 = quick_check("Locally, why do you never see that 401?", width=8).move_to([0, -1.6, 0])
        a_body = VGroup(serif("Compose never sets CAREONEX_API_KEY, so the check is off (api/auth.py:30-31).", 24),
                        serif("Locally, the guard is the door sign.", 24)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        a_bg = RoundedRectangle(width=a_body.width + 0.4, height=a_body.height + 0.36, corner_radius=0.12,
                                stroke_color=OK_C_, stroke_width=2).set_fill(S.BG, 0.96)
        a_body.move_to(a_bg)
        ans4 = VGroup(a_bg, a_body).move_to([0, -1.6, 0])
        if ans4.width > 12.8:
            ans4.scale_to_fit_width(12.8)
        sign = residents_sign(22).next_to(door_r, LEFT, buff=0.1).shift(DOWN * 0.65)
        with self.voiceover(SAY[9]) as vo:
            self.play(FadeOut(VGroup(r401, r200, auth, helen, m3, m3lab)), run_time=0.6)
            self.play(FadeIn(qc4, scale=0.95), run_time=0.6)
            vo.wait_until("Because")
            self.play(guard_on.animate.become(dim(guard.copy(), 0.3)), ReplacementTransform(qc4, ans4), run_time=0.8)
            vo.wait_until("Locally, the guard")
            self.play(FadeIn(sign, shift=DOWN * 0.15), Indicate(door_r, color=DOOR_C, scale_factor=1.4), run_time=0.9)
            self.wait(vo.remaining())
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
