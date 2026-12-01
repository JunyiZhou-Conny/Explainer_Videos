"""S10 · A sealed envelope (V-E1g, the TLS teaser).

1. Strangers' machines on the internet; the envelope gets a WHITE padlock; HTTPS = HTTP inside TLS;
   only the two ends hold keys; the server shows a certificate.
2. Trip C: envelope with Host / X-Api-Key stickers sealed on the laptop -> public phone book -> load balancer
   door 443 -> seal breaks -> plain letter to door 8080 in the FARGATE TASK; RED deleted stamp; PURPLE INFERRED tag.
3. Inset: cli.py:27 (no certificate argument), MEASURED grep, express-service.json (port 8080, no TLS field).
4. Locally: every hop inside one laptop, no padlock; the microphone prompt at localhost; README.md:144.
5. Quick check q7 + answer; the voice agent's sealed call to Bedrock (AWS SDK).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C_, CONTAINER_C, DOOR_C, ENVELOPE_C, ERR_C, LAPTOP_C, LIB_C, NARRATION, OK_C_, QUESTION_C,
                    answer_card, aws_area, chip, code_lines, deleted_stamp, dim, door, envelope, envelope_glyph,
                    fargate_task, inferred, mono, padlock, person_glyph, phone_book, quick_check, retrieve_box, sans,
                    see, serif, source_tag, tag_box, terminal, tracker)

SAY = NARRATION["S10"]


def letter(sealed: bool = False, width: float = 0.5) -> VGroup:
    """A small envelope glyph; sealed=True puts a padlock on its face. Attribute .lock (or None)."""
    e = envelope_glyph(width=width)
    g = VGroup(e)
    g.lock = None
    if sealed:
        lk = padlock(size=width * 0.42, color=S.GOLD).move_to(e).shift(DOWN * width * 0.05)
        g.add(lk)
        g.lock = lk
    return g.set_z_index(6)


def seal_on(mob, width: float = 0.5):
    """A padlock positioned on an envelope glyph (to be faded/snapped on)."""
    return padlock(size=width * 0.42, color=S.GOLD).move_to(mob).shift(DOWN * width * 0.05).set_z_index(7)


def ride(scene, mob, points, run_time=1.4, rate=smooth):
    path = VMobject().set_points_as_corners([np.array(p, dtype=float) for p in points])
    mob.move_to(points[0])
    scene.play(MoveAlongPath(mob, path), run_time=run_time, rate_func=rate)


def window(title_: str, w: float, h: float, color=LAPTOP_C) -> VGroup:
    """A simple browser window frame with an address bar. Attributes: .frame, .bar."""
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=color, stroke_width=2)
    bar = RoundedRectangle(width=w - 0.4, height=0.42, corner_radius=0.1, stroke_color=S.GREY_DARK,
                           stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
    bar.next_to(frame.get_top(), DOWN, buff=0.18)
    url = mono(title_, 20, DOOR_C).move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.18)
    g = VGroup(frame, bar, url)
    g.frame, g.bar = frame, bar
    return g


class SealedEnvelopeTeaser(VoiceScene):
    def construct(self):
        trk = tracker(active="(AWS)").shift(DOWN * 0.26)
        m3only = chip("M3 only", AWS_C_, size=18, mono_font=False, fill=0.1)
        m3only.next_to(trk.stops[-1], DOWN, buff=0.08)
        self.play(FadeIn(trk, shift=DOWN * 0.2), FadeIn(m3only), run_time=0.7)

        # 1 ---------------------------------------------------------------- the seal, in general
        with self.voiceover(SAY[0]) as vo:
            head = sans("THE SECOND GUARD · THE SEAL", 24, ENVELOPE_C).move_to([0, 2.45, 0])
            you = tag_box("you", "laptop", None, LAPTOP_C, width=2.2, fill=0.06).move_to([-5.3, 0, 0])
            srv = tag_box("server", "the cloud", None, AWS_C_, width=2.4, fill=0.06).move_to([5.3, 0, 0])
            self.play(FadeIn(head), FadeIn(you), FadeIn(srv), run_time=0.8)
            vo.wait_until("Over the internet")
            xs = [-2.6, 0.0, 2.6]
            strangers = VGroup()
            for x in xs:
                p = person_glyph(S.GREY, 1.0).move_to([x, 0.95, 0])
                lab = serif("stranger", 20, S.GREY).next_to(p, UP, buff=0.08)
                strangers.add(VGroup(p, lab))
            wire = Line(you.frame.get_right(), srv.frame.get_left(), color=S.GREY_DARK, stroke_width=3)
            self.play(Create(wire), LaggedStart(*[FadeIn(s, shift=DOWN * 0.15) for s in strangers], lag_ratio=0.2),
                      run_time=1.2)
            # an open letter: each stranger can read it
            env = letter(width=0.6).move_to(you.frame.get_right() + RIGHT * 0.4)
            self.play(FadeIn(env, scale=0.5), run_time=0.3)
            eyes = VGroup()
            for x in xs:
                self.play(env.animate.move_to([x, 0, 0]), run_time=0.45, rate_func=linear)
                e = mono("reads it", 20, ERR_C).move_to([x, -0.55, 0])
                eyes.add(e)
                self.add(e)
            self.play(env.animate.move_to(srv.frame.get_left() + LEFT * 0.4), run_time=0.45)
            vo.wait_until("so they travel in a sealed")
            self.play(FadeOut(eyes), env.animate.move_to(you.frame.get_right() + RIGHT * 0.4), run_time=0.6)
            lk = seal_on(env, 0.6)
            self.play(FadeIn(lk, scale=2.2), run_time=0.4)
            env.add(lk)
            self.play(Flash(env, color=ENVELOPE_C, line_length=0.18), run_time=0.4)
            nots = VGroup()
            for x in xs:
                self.play(env.animate.move_to([x, 0, 0]), run_time=0.4, rate_func=linear)
                n = mono("can't read", 20, OK_C_).move_to([x, -0.55, 0])
                nots.add(n)
                self.add(n)
            self.play(env.animate.move_to(srv.frame.get_left() + LEFT * 0.4), run_time=0.4)
            vo.wait_until("HTTPS is HTTP")
            gl = chip("HTTPS = HTTP inside TLS", ENVELOPE_C, size=28, fill=0.1).move_to([0, -1.6, 0])
            self.play(FadeIn(gl, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("Only the two ends")
            keys = VGroup(*[mono("key", 20, S.GOLD).next_to(b.frame, DOWN, buff=0.15) for b in (you, srv)])
            self.play(you.frame.animate.set_stroke(S.GOLD), srv.frame.animate.set_stroke(S.GOLD),
                      FadeIn(keys, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("proves its name")
            cert = VGroup(sans("CERTIFICATE", 18, S.GOLD), mono("I am <SERVICE_URL>", 20, ENVELOPE_C)).arrange(
                DOWN, buff=0.06)
            cbg = RoundedRectangle(width=cert.width + 0.3, height=cert.height + 0.24, corner_radius=0.08,
                                   stroke_color=S.GOLD, stroke_width=2).set_fill(S.BG, 0.95)
            cbg.move_to(cert)
            certg = VGroup(cbg, cert).next_to(srv, DOWN, buff=0.75).shift(LEFT * 0.6)
            self.play(FadeIn(certg, shift=UP * 0.2), run_time=0.6)
            self.play(Indicate(certg, color=S.GOLD, scale_factor=1.08), run_time=0.7)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(head, you, srv, strangers, wire, env, nots, gl, keys, certg)), run_time=0.6)

        # 2 ---------------------------------------------------------------- Trip C, sealed
        lap = RoundedRectangle(width=4.3, height=4.6, corner_radius=0.2, stroke_color=LAPTOP_C, stroke_width=2.5)
        lap.move_to([-4.3, -0.6, 0])
        lap_lab = sans("YOUR LAPTOP", 18, LAPTOP_C).next_to(lap.get_corner(UL), DR, buff=0.1)
        term = terminal(["$ curl https://..."], title="terminal", size=20)
        term.next_to(lap_lab, DOWN, buff=0.2).align_to(lap_lab, LEFT)
        aws = aws_area(width=5.6, height=4.6).move_to([3.65, -0.6, 0])
        lb = tag_box("aws", "load balancer", None, AWS_C_, width=2.4, fill=0.08).move_to([2.15, -0.4, 0])
        d443 = door("443", height=0.6).next_to(lb.frame, LEFT, buff=0.0)
        far = fargate_task(width=2.5).move_to([5.1, -0.4, 0])
        d80 = door("8080", height=0.5).next_to(far.box.frame, LEFT, buff=0.0)
        book = phone_book([("<SERVICE_URL>", "load balancer")], title_="public phone book", size=18)
        book.move_to([-0.4, 2.3, 0])
        inet = serif("the internet", 22, S.GREY).move_to([-0.95, -2.3, 0])
        stage = VGroup(lap, lap_lab, term, aws, lb, d443, far, d80)

        with self.voiceover(SAY[1]) as vo:
            self.play(FadeIn(stage, lag_ratio=0.05), FadeIn(inet), run_time=1.2)
            vo.wait_until("The envelope, now")
            big = envelope(["POST /retrieve HTTP/1.1", "Host: <SERVICE_URL>", "X-Api-Key: <API_KEY>"], size=22,
                           colors={0: DOOR_C, 1: DOOR_C, 2: S.RED})
            big.move_to([-0.6, 0.1, 0]).set_z_index(9)
            veil = Rectangle(width=13.2, height=5.2, stroke_width=0).set_fill(S.BG, 0.75).move_to([0, -0.6, 0])
            veil.set_z_index(8)
            self.play(FadeIn(veil), FadeIn(big, shift=UP * 0.15), run_time=0.7)
            self.play(Indicate(big.rows[2], color=S.RED), run_time=0.6)
            vo.wait_until("is sealed on your laptop")
            bl = padlock(size=0.6, color=S.GOLD).move_to(big.paper.get_center()).set_z_index(10)
            self.play(FadeIn(bl, scale=2.5), big.paper.animate.set_fill(S.GREY, 0.97), run_time=0.5)
            tok = letter(sealed=True, width=0.5).move_to(term.get_bottom() + DOWN * 0.5)
            self.play(ReplacementTransform(VGroup(big, bl), tok), FadeOut(veil), run_time=0.8)
            sealed_lab = mono("sealed here", 20, S.GOLD).next_to(tok, DOWN, buff=0.15)
            self.play(FadeIn(sealed_lab), run_time=0.3)
            vo.wait_until("A public phone book")
            self.play(FadeIn(book, shift=DOWN * 0.15), run_time=0.6)
            ride(self, tok, [tok.get_center(), [lap.get_right()[0] + 0.2, tok.get_y(), 0],
                             [book.get_left()[0] + 0.3, book.get_bottom()[1] - 0.3, 0]], run_time=1.2)
            self.play(Indicate(book.rows[0], color=DOOR_C), run_time=0.6)
            vo.wait_until("At door four forty-three")
            p1 = [d443.rect.get_left()[0] - 0.35, d443.rect.get_y(), 0]
            ride(self, tok, [tok.get_center(), p1], run_time=0.9)
            self.play(tok.animate.move_to(d443.rect.get_center()), d443.rect.animate.set_fill(DOOR_C, 0.6),
                      run_time=0.4)
            vo.wait_until("the seal breaks")
            lock = tok.lock
            tok.remove(lock)
            halves = VGroup(lock[0], lock[1])
            self.play(halves[0].animate.shift(DOWN * 0.5 + LEFT * 0.2).set_opacity(0),
                      halves[1].animate.shift(UP * 0.5 + RIGHT * 0.2).rotate(0.8).set_opacity(0),
                      Flash(d443.rect, color=S.GOLD), run_time=0.6)
            self.remove(halves)
            tag = inferred("TLS ends at the load balancer · our app has no TLS code · settled in E9", size=20)
            tag.scale_to_fit_width(min(tag.width, 12.6)).move_to([0, -3.35, 0])
            pin = DashedLine(d443.num.get_bottom() + DOWN * 0.08, tag.get_top() + UP * 0.05 + RIGHT * 2.2,
                             color=S.PURPLE, stroke_width=2)
            self.play(FadeIn(tag, shift=UP * 0.1), Create(pin), run_time=0.6)
            vo.wait_until("and a plain letter walks")
            self.play(tok.animate.move_to(lb.frame.get_center()), run_time=0.6)
            ride(self, tok, [tok.get_center(), [d80.rect.get_left()[0] - 0.3, tok.get_y(), 0],
                             [d80.rect.get_left()[0] - 0.3, d80.rect.get_y(), 0], d80.rect.get_center()],
                 run_time=1.1)
            self.play(FadeOut(tok, target_position=far.box.frame.get_center(), scale=0.3),
                      far.box.frame.animate.set_fill(CONTAINER_C, 0.3), d80.rect.animate.set_fill(DOOR_C, 0.6),
                      run_time=0.5)
            plain = mono("plain HTTP", 20, ENVELOPE_C).next_to(far.outline, DOWN, buff=0.1)
            self.play(FadeIn(plain), run_time=0.3)
            vo.wait_until("inside Amazon's private network")
            self.play(Indicate(aws.label, color=AWS_C_), run_time=0.6)
            dele = deleted_stamp().move_to(far.outline.get_bottom() + DOWN * 0.85).rotate(0.06)
            self.play(FadeIn(dele, scale=1.6), far.box.frame.animate.set_fill(CONTAINER_C, 0.06), run_time=0.5)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(stage, inet, book, sealed_lab, tag, pin, plain, dele)), run_time=0.6)

        # 3 ---------------------------------------------------------------- our code has no TLS
        with self.voiceover(SAY[2]) as vo:
            code = code_lines(['uvicorn.run("careonex_retrieve.app:app",',
                               '            host="0.0.0.0", port=args.port,',
                               '            log_level="info")'],
                              header="src/retrieve/careonex_retrieve/cli.py:27", size=22, reformatted=True)
            code.move_to([0, 1.35, 0])
            self.play(FadeIn(code, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("Uvicorn is started")
            ring = SurroundingRectangle(code.body, color=S.GOLD, buff=0.1, corner_radius=0.08)
            nocert = mono("no certificate argument", 22, S.GOLD).next_to(code, DOWN, buff=0.2)
            self.play(Create(ring), FadeIn(nocert), run_time=0.8)
            vo.wait_until("a search of our source")
            grep = VGroup(source_tag("measured"), mono("grep 'ssl_certfile|certfile' src/  →  nothing", 22, S.WHITE)
                          ).arrange(RIGHT, buff=0.2).next_to(nocert, DOWN, buff=0.3)
            ex = VGroup(source_tag("code"), mono("express-service.json:6, 9 · /health · port 8080 · no TLS field", 20,
                                                 S.GREY)).arrange(RIGHT, buff=0.2).next_to(grep, DOWN, buff=0.22)
            for g in (grep, ex):
                if g.width > 12.6:
                    g.scale_to_fit_width(12.6)
            self.play(FadeIn(grep, shift=UP * 0.1), run_time=0.6)
            self.play(FadeIn(ex, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("So we infer")
            inf = inferred("the load balancer opened the envelopes", size=22)
            nine = see("E9", "settles it", size=20)
            row = VGroup(inf, nine).arrange(RIGHT, buff=0.35).next_to(ex, DOWN, buff=0.35)
            self.play(FadeIn(inf, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("episode nine")
            self.play(FadeIn(nine, scale=0.9), run_time=0.5)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(code, ring, nocert, grep, ex, row)), run_time=0.6)

        # 4 ---------------------------------------------------------------- locally: no envelope at all
        with self.voiceover(SAY[3]) as vo:
            lapL = RoundedRectangle(width=6.2, height=4.0, corner_radius=0.2, stroke_color=LAPTOP_C, stroke_width=2.5)
            lapL.move_to([-3.2, 0.0, 0])
            labL = sans("ONE LAPTOP", 18, LAPTOP_C).next_to(lapL.get_corner(UL), DR, buff=0.1)
            br = tag_box("browser", "page", None, LAPTOP_C, width=1.7, fill=0.06).move_to([-5.1, 0.7, 0])
            wb = tag_box("container", "web", None, CONTAINER_C, width=2.0, fill=0.06).move_to([-3.2, -0.9, 0])
            rt = tag_box("container", "retrieve", None, CONTAINER_C, width=2.0, fill=0.06).move_to([-1.3, 0.7, 0])
            self.play(FadeIn(VGroup(lapL, labL, br, wb, rt), lag_ratio=0.1), run_time=0.9)
            loc = letter(width=0.45).move_to(br.frame.get_center())
            self.play(FadeIn(loc, scale=0.5), run_time=0.2)
            ride(self, loc, [br.frame.get_center(), wb.frame.get_center()], run_time=0.8)
            ride(self, loc, [wb.frame.get_center(), rt.frame.get_center()], run_time=0.8)
            ride(self, loc, [rt.frame.get_center(), wb.frame.get_center(), br.frame.get_center()], run_time=1.0)
            nolock = padlock(size=0.42, color=S.GREY).move_to([-3.7, 1.47, 0])
            cross = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(ERR_C, 5).scale(0.3).move_to(nolock)
            nl = serif("no envelope at all", 22, S.GREY).next_to(nolock, RIGHT, buff=0.2)
            self.play(FadeIn(nolock), Create(cross), FadeIn(nl), FadeOut(loc), run_time=0.7)
            vo.wait_until("Browsers still let")
            win = window("http://localhost:8765", 5.4, 3.0).move_to([3.4, 0.4, 0])
            prompt = VGroup(serif("Use your microphone?", 22),
                            VGroup(chip("Block", S.GREY, size=20, mono_font=False, fill=0.05),
                                   chip("Allow", OK_C_, size=20, mono_font=False, fill=0.2)).arrange(RIGHT, buff=0.3)
                            ).arrange(DOWN, buff=0.2)
            pbg = RoundedRectangle(width=prompt.width + 0.4, height=prompt.height + 0.3, corner_radius=0.1,
                                   stroke_color=S.GREY, stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
            pbg.move_to(prompt)
            pr = VGroup(pbg, prompt).next_to(win.bar, DOWN, buff=0.3)
            self.play(FadeIn(win), run_time=0.6)
            self.play(FadeIn(pr, shift=DOWN * 0.1), run_time=0.5)
            allow = prompt[1][1]
            self.play(Indicate(allow, color=OK_C_), run_time=0.6)
            ok = VGroup(mono("mic on", 20, OK_C_)).next_to(pr, DOWN, buff=0.2)
            self.play(FadeIn(ok), run_time=0.3)
            vo.wait_until("because they trust localhost")
            sec = inferred("browsers treat localhost as a secure context · MDN", size=20)
            sec.move_to([0, -2.55, 0])
            self.play(FadeIn(sec, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("That is why the README")
            rd = VGroup(source_tag("code", "README.md:144"),
                        serif("open the page by localhost:8765 or 127.0.0.1:8765, not a LAN IP", 22,
                              S.WHITE)).arrange(RIGHT, buff=0.2)
            rd.scale_to_fit_width(min(rd.width, 12.6)).move_to([0, -3.2, 0])
            self.play(FadeIn(rd, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(lapL, labL, br, wb, rt, nolock, cross, nl, win, pr, ok, sec, rd)), run_time=0.6)

        # 5 ---------------------------------------------------------------- quick check q7
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Does our Python ever open an HTTPS envelope?", width=9.0).move_to([0, 1.7, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Not as a server")
            ans = answer_card("Not as a server: the load balancer did (inferred).\n"
                              "As a client, the AWS SDK seals our calls.", width=9.0, size=24)
            ans.next_to(qc, DOWN, buff=0.3)
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("As a client")
            va = tag_box("library", "voice agent", None, LIB_C, width=2.2, fill=0.12).move_to([-5.3, -2.3, 0])
            br_url = chip("https://bedrock-runtime.us-east-1.amazonaws.com", AWS_C_, size=20, fill=0.08)
            br_url.move_to([0, -2.3, 0]).align_to([6.5, 0, 0], RIGHT)
            arr = Arrow(va.frame.get_right(), br_url.get_left(), buff=0.1, color=DOOR_C, stroke_width=3,
                        max_tip_length_to_length_ratio=0.1)
            self.play(FadeIn(va), FadeIn(br_url), GrowArrow(arr), run_time=0.8)
            sdk = letter(sealed=True, width=0.5).move_to(arr.get_start() + RIGHT * 0.35)
            sdk_lab = mono("AWS SDK", 20, S.GOLD).next_to(arr, DOWN, buff=0.12)
            self.play(FadeIn(sdk, scale=0.5), FadeIn(sdk_lab), run_time=0.4)
            self.play(sdk.animate.move_to(arr.get_end() + LEFT * 0.55), run_time=1.2, rate_func=linear)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(qc, ans, va, br_url, arr, sdk, sdk_lab, trk, m3only)), run_time=0.8)
