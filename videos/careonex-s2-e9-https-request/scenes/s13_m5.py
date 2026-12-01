"""S13 · A to-do list for M5 (RunbookFreshShell).

1. Milestone ribbon, cursor on M5. A GREY terminal ("a fresh shell") and a shelf of shell variables ACCT, REGISTRY,
   TAG, SVC, SECRET_ARN that fill as the steps run. Step 4's sed (README.md:184) pulls ${SECRET_ARN} from an EMPTY
   slot; the output line "valueFrom": "" turns RED (MEASURED, re-enacted in an empty shell, 2026-11-30).
2. Quick check q6: "Why did nobody notice?"
3. UTC strip on two rails (step 4, step 8): 11-11 23:04:41 the only create ran step 4 · 11-12 03:45:22 0d0ce6f edits
   step 4 · 03:46:32 the key deploy goes through step 8, which looks SECRET_ARN up itself (README.md:277). "latent".
4. Step 6's loop (README.md:229-233): four keyless requests → four RED 401s → KeyError: 'rerank_status'.
5. The M5 checklist (four mini errata lines; item 3 PURPLE INFERRED, settle: describe-listeners) + E8 errata chip.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CLAUDE_C, ERR_C, GUESS_C, KEY_C, NARRATION, OK_C, PORT_C, QUESTION_C, SERVICE_URL, STEP4_OUT,
                    chip, evidence_tag, inferred, key_glyph,
                    mono, quick_check, sans, serif, status_badge, terminal, text_panel)

SAY = NARRATION["S13"]


# ------------------------------------------------------------------ scene-only helpers
def ribbon(active: str = "M5") -> VGroup:
    """The milestone ribbon (top edge) with the cursor on `active`."""
    marks = [("11-11", "built"), ("11-12", "key"), ("11-26", "deleted"), ("12-01", "M4"), ("M5", "rebuild")]
    xs = [-5.0, -3.0, -0.4, 2.2, 4.8]
    line = Line([-5.8, 3.15, 0], [5.8, 3.15, 0], color=S.GREY, stroke_width=2.5)
    g = VGroup(line)
    for (lab, sub), x in zip(marks, xs):
        on = lab == active
        c = PORT_C if on else S.GREY
        g.add(Line([x, 3.05, 0], [x, 3.25, 0], color=c, stroke_width=3),
              mono(lab, 20, c).move_to([x, 3.45, 0]),
              sans(sub, 20, c).move_to([x + 0.0, 2.82, 0]))
        if on:
            g.add(Triangle(color=PORT_C, fill_opacity=1).scale(0.1).rotate(-PI / 2).move_to([x - 0.5, 3.45, 0]))
    return g


def var_slot(name: str, width: float = 3.4) -> VGroup:
    """One shelf slot: the variable's name over an empty value box. .box, .name"""
    n = mono(name, 20, S.WHITE)
    box = RoundedRectangle(width=width, height=0.42, corner_radius=0.06, stroke_color=S.GREY,
                           stroke_width=2).set_fill(S.GREY_DARKER, 1)
    g = VGroup(n, box).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    g.box, g.name = box, n
    return g


class RunbookFreshShell(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the fresh shell
        with self.voiceover(SAY[0]) as vo:
            rib = ribbon("M5")
            self.play(FadeIn(rib, shift=DOWN * 0.1), run_time=0.7)

            vo.wait_until("So let's run it")
            lines = ["# steps 1-3: build, push, name it",
                     "$ ACCT=…   REGISTRY=…",
                     "$ TAG=…    SVC=…",
                     "# step 4: fill in the request",
                     '$ sed "…#${SECRET_ARN}#g" \\',
                     "      express-service.json",
                     "  …",
                     "  " + STEP4_OUT]
            term = terminal(lines, title="a fresh shell", size=20,
                            colors={0: S.GREY, 3: S.GREY, 6: S.GREY, 7: S.WHITE})
            term.move_to([-2.35, 0.2, 0])
            for r in term.rows:
                r.set_opacity(0)
            term.bar.set_opacity(1)
            shelf_t = sans("shell variables", 20, S.GREY)
            slots = VGroup(*[var_slot(n, 3.0) for n in ["ACCT", "REGISTRY", "TAG", "SVC", "SECRET_ARN"]])
            slots.arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            shelf = VGroup(shelf_t, slots).arrange(DOWN, buff=0.15, aligned_edge=LEFT).move_to([4.75, 0.0, 0])
            src = VGroup(mono("README.md:184", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.15)
            src.next_to(term, DOWN, buff=0.2).align_to(term, LEFT)
            self.play(FadeIn(term[:3]), FadeIn(term.body.bg), FadeIn(shelf), run_time=0.7)
            # steps 1-3 fill four slots
            self.play(term.rows[0].animate.set_opacity(1), run_time=0.3)
            fills = []
            for ri, si in ((1, 0), (1, 1), (2, 2), (2, 3)):
                if term.rows[ri].get_fill_opacity() < 0.5:
                    self.play(term.rows[ri].animate.set_opacity(1), run_time=0.3)
                tok = Dot(term.rows[ri].get_right(), radius=0.07, color=QUESTION_C)
                self.add(tok)
                self.play(tok.animate.move_to(slots[si].box.get_left() + RIGHT * 0.2), run_time=0.4)
                self.remove(tok)
                f = mono("set", 20, OK_C).move_to(slots[si].box)
                self.play(slots[si].box.animate.set_stroke(OK_C).set_fill(OK_C, 0.15), FadeIn(f), run_time=0.25)
                fills.append(f)
            empty = mono("(empty)", 20, ERR_C).move_to(slots[4].box)
            self.play(FadeIn(empty), slots[4].box.animate.set_stroke(ERR_C), run_time=0.4)

            vo.wait_until("At step four")
            self.play(term.rows[3].animate.set_opacity(1), term.rows[4].animate.set_opacity(1),
                      term.rows[5].animate.set_opacity(1), FadeIn(src), run_time=0.6)
            vo.wait_until("reads a variable")
            hl = SurroundingRectangle(term.rows[4], color=QUESTION_C, buff=0.05, stroke_width=2)
            self.play(Create(hl), Indicate(slots[4].name, color=QUESTION_C), run_time=0.6)
            ghost = Circle(radius=0.11, stroke_color=ERR_C, stroke_width=3).move_to(slots[4].box.get_left()
                                                                                   + RIGHT * 0.2)
            self.add(ghost)
            self.play(ghost.animate.move_to(term.rows[4].get_right() + LEFT * 1.2), run_time=0.9)
            self.remove(ghost)

            vo.wait_until("In a fresh shell")
            self.play(Indicate(empty, color=ERR_C, scale_factor=1.3), run_time=0.6)
            vo.wait_until("so the ticket")
            out = term.rows[7]
            out.set_color(ERR_C)
            ohl = SurroundingRectangle(out, color=ERR_C, buff=0.06, stroke_width=3)
            self.play(term.rows[6].animate.set_opacity(1), out.animate.set_opacity(1), Create(ohl), run_time=0.6)
            meas = VGroup(evidence_tag("measured"), serif("re-enacted in an empty shell, 2026-11-30", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.15).next_to(src, DOWN, buff=0.15).align_to(src, LEFT)
            self.play(FadeIn(meas, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        stage1 = VGroup(term, shelf, src, hl, ohl, meas, empty, *fills)

        # 2 ---------------------------------------------------------------- quick check
        with self.voiceover(SAY[1]) as vo:
            q = quick_check("Why did nobody notice?", width=6.0, size=30).move_to([0, 0.2, 0])
            self.play(stage1.animate.set_opacity(0.15), FadeIn(q, scale=0.9), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(stage1), FadeOut(q), run_time=0.6)

        # 3 ---------------------------------------------------------------- the UTC strip: step 4 never re-ran
        with self.voiceover(SAY[2]) as vo:
            x_create, x_edit, x_m5 = -3.2, 1.4, 5.6
            rail_y = {4: 0.8, 8: -1.15}
            rails = VGroup()
            for k, y in rail_y.items():
                rails.add(Line([-4.9, y, 0], [6.0, y, 0], color=S.GREY_DARK, stroke_width=3),
                          sans(f"step {k}", 22, S.WHITE).move_to([-5.75, y, 0]))
            axis_y = -2.05
            axis = VGroup(Line([-4.9, axis_y, 0], [6.0, axis_y, 0], color=S.GREY, stroke_width=2),
                          mono("11-11 23:04", 20, S.GREY).move_to([x_create, axis_y - 0.3, 0]),
                          mono("11-12 03:45", 20, S.GREY).move_to([x_edit, axis_y - 0.3, 0]),
                          mono("M5", 20, PORT_C).move_to([x_m5, axis_y - 0.3, 0]),
                          sans("UTC", 20, S.GREY).move_to([-5.75, axis_y, 0]))
            gap = sans("… 4.5 hours …", 20, S.GREY).move_to([(x_create + x_edit) / 2, axis_y + 0.25, 0])
            self.play(Create(rails), Create(axis), run_time=0.8)

            vo.wait_until("The only create")
            d1 = Dot([x_create, rail_y[4], 0], radius=0.13, color=OK_C)
            l1 = VGroup(sans("the only create", 20, OK_C), mono("23:04:41", 20, S.WHITE)) \
                .arrange(DOWN, buff=0.06).next_to(d1, UP, buff=0.15)
            self.play(FadeIn(d1, scale=1.6), FadeIn(l1), run_time=0.6)
            vo.wait_until("and the edit came")
            self.play(FadeIn(gap), run_time=0.4)
            ed = VGroup(Line([x_edit - 0.14, rail_y[4] - 0.14, 0], [x_edit + 0.14, rail_y[4] + 0.14, 0]),
                        Line([x_edit - 0.14, rail_y[4] + 0.14, 0], [x_edit + 0.14, rail_y[4] - 0.14, 0])
                        ).set_stroke(CLAUDE_C, 4)
            l2 = VGroup(sans("0d0ce6f edits step 4", 20, CLAUDE_C), mono("03:45:22", 20, S.WHITE)) \
                .arrange(DOWN, buff=0.06).next_to(ed, UP, buff=0.15)
            self.play(Create(ed), FadeIn(l2), run_time=0.6)

            vo.wait_until("Every later deploy")
            d3 = Dot([x_edit + 0.35, rail_y[8], 0], radius=0.13, color=PORT_C)
            l3 = VGroup(sans("key deploy · 03:46:32", 20, PORT_C),
                        mono("SECRET_ARN=$(… describe-secret …)", 20, S.WHITE),
                        mono("README.md:277", 20, S.GREY)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            l3.next_to(d3, UP, buff=0.12).shift(RIGHT * 0.9)
            if l3.get_right()[0] > 6.4:
                l3.shift(LEFT * (l3.get_right()[0] - 6.4))
            tok = Dot([-4.9, rail_y[8], 0], radius=0.09, color=QUESTION_C)
            self.add(tok)
            self.play(tok.animate.move_to(d3), run_time=0.8, rate_func=linear)
            self.play(FadeIn(d3, scale=1.5), FadeIn(l3), FadeOut(tok), run_time=0.5)
            later = VGroup(*[Dot([x, rail_y[8], 0], radius=0.08, color=PORT_C) for x in (2.6, 3.3, 4.0)])
            self.play(LaggedStart(*[FadeIn(d, scale=1.5) for d in later], lag_ratio=0.3), run_time=0.7)
            idle = DashedLine([x_edit + 0.2, rail_y[4], 0], [x_m5, rail_y[4], 0], dash_length=0.12,
                              color=ERR_C, stroke_width=3)
            m5q = mono("?", 30, ERR_C).move_to([x_m5, rail_y[4] + 0.4, 0])
            lat = serif("latent: step 4 has not run since the edit", 22, ERR_C)
            lat.move_to([3.2, rail_y[4] - 0.4, 0])
            self.play(Create(idle), FadeIn(m5q), FadeIn(lat), run_time=0.8)
            gitt = VGroup(evidence_tag("code"), serif("README.md + git show 0d0ce6f", 20, S.GREY)) \
                .arrange(RIGHT, buff=0.15).move_to([0.6, -2.85, 0])
            self.play(FadeIn(gitt), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))
        strip = VGroup(rails, axis, gap, d1, l1, ed, l2, d3, l3, later, idle, m5q, lat, gitt)
        self.play(FadeOut(strip), run_time=0.6)

        # 4 ---------------------------------------------------------------- step 6: the keyless test
        with self.voiceover(SAY[3]) as vo:
            loop = text_panel(["# step 6: test it",
                               "for q in …; do",
                               '  curl -s "$URL/retrieve" \\',
                               "    -H 'content-type: …' -d …",
                               "done | python -c '…",
                               "  r[\"rerank_status\"]'"],
                              size=20, colors={0: S.GREY})
            loop.move_to([-3.9, 0.9, 0])
            lsrc = VGroup(mono("README.md:229-233", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.15)
            lsrc.next_to(loop, DOWN, buff=0.15).align_to(loop, LEFT)
            url = chip(f"{SERVICE_URL}/retrieve", PORT_C, size=20, fill=0.12).move_to([3.9, 2.1, 0])
            gate = VGroup(*[Line([x, -0.3, 0], [x, 0.3, 0], color=S.WHITE, stroke_width=4) for x in (-0.22, 0.22)],
                          *[Line([-0.22, y, 0], [0.22, y, 0], color=S.WHITE, stroke_width=3) for y in (-0.08, 0.12)])
            gate.move_to([3.9, 1.2, 0])
            gl = sans("key reader", 20, S.WHITE).next_to(gate, RIGHT, buff=0.2)
            self.play(FadeIn(loop), FadeIn(lsrc), FadeIn(url), FadeIn(gate), FadeIn(gl), run_time=0.7)

            vo.wait_until("Its test loop sends no key")
            nokey = VGroup(key_glyph(0.45, dots=False), Line(LEFT * 0.35 + DOWN * 0.25, RIGHT * 0.35 + UP * 0.25,
                                                              color=ERR_C, stroke_width=4))
            nokey[1].move_to(nokey[0])
            nokey.next_to(loop.bg, RIGHT, buff=0.3).match_y(loop.rows[3])
            self.play(Indicate(loop.rows[3], color=QUESTION_C), FadeIn(nokey, scale=1.3), run_time=0.7)

            vo.wait_until("every call is a four oh one")
            badges = []
            for i in range(4):
                env = Rectangle(width=0.42, height=0.28, stroke_color=QUESTION_C,
                                stroke_width=2).set_fill(QUESTION_C, 0.15).move_to(loop.rows[2].get_right()
                                                                                    + RIGHT * 0.3)
                self.add(env)
                self.play(env.animate.move_to(gate.get_left() + LEFT * 0.3), run_time=0.35, rate_func=linear)
                b = status_badge(401, size=20).move_to([1.6 + i * 1.15, -0.25, 0])
                self.play(ReplacementTransform(env, b), Indicate(gate, color=ERR_C, scale_factor=1.1),
                          run_time=0.35)
                badges.append(b)

            vo.wait_until("and the little check")
            crash = terminal(["Traceback (most recent call last):", "  …", "KeyError: 'rerank_status'"],
                             title="step 6, once the key exists", size=20, colors={0: S.GREY, 1: S.GREY, 2: ERR_C})
            crash.move_to([3.0, -1.85, 0])
            arr = Arrow([loop.bg.get_right()[0], loop.rows[5].get_y(), 0], crash.get_left(), buff=0.1, color=ERR_C,
                        stroke_width=3, max_tip_length_to_length_ratio=0.15)
            self.play(GrowArrow(arr), FadeIn(crash, shift=UP * 0.1), run_time=0.7)
            self.play(Indicate(crash.rows[2], color=ERR_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(loop, lsrc, url, gate, gl, nokey, *badges, crash, arr)), run_time=0.6)

        # 5 ---------------------------------------------------------------- the M5 to-do list
        with self.voiceover(SAY[4]) as vo:
            head = sans("BEFORE M5 RECREATES THE SERVICE", 22, QUESTION_C)
            items_txt = [("define SECRET_ARN (the describe-secret line) before step 4", None),
                         ('add -H "x-api-key: $CAREONEX_API_KEY" to step 6\'s loop', None),
                         ("/api/status: knock on 443 for https, not 80 (server.py:61)", "port 80 may not "
                          "exist on the desk · settle: describe-listeners"),
                         ("settle the PURPLE tags: curl -sv · describe-listeners",
                          "describe-rules · describe-security-groups · dig")]
            rows = []
            for i, (t, sub) in enumerate(items_txt):
                box = Square(0.3, stroke_color=S.WHITE, stroke_width=2)
                num = mono(f"{i + 1}", 22, QUESTION_C)
                txt = mono(t, 20, S.WHITE)
                line = VGroup(box, num, txt).arrange(RIGHT, buff=0.2)
                g = VGroup(line)
                if sub:
                    if i == 2:
                        s = VGroup(inferred(size=20), serif(sub, 20, GUESS_C)).arrange(RIGHT, buff=0.15)
                    else:
                        s = mono(sub, 20, S.WHITE)
                    s.next_to(txt, DOWN, buff=0.1, aligned_edge=LEFT)
                    g.add(s)
                g.box = box
                rows.append(g)
            body = VGroup(head, *rows).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
            if body.width > 12.4:
                body.scale_to_fit_width(12.4)
            frame = RoundedRectangle(width=body.width + 0.6, height=body.height + 0.5, corner_radius=0.14,
                                     stroke_color=QUESTION_C, stroke_width=2.5).set_fill(S.BG, 0.96)
            card = VGroup(frame, body).move_to([0, 0.3, 0])
            body.move_to(frame)
            self.play(Create(frame), FadeIn(head), run_time=0.6)
            anchors = ["Define the secret ARN", "Add the key", "Make the web page's status", "And while the service"]
            for r, a in zip(rows, anchors):
                vo.wait_until(a)
                self.play(FadeIn(r, shift=RIGHT * 0.1), run_time=0.5)
                tick = VGroup(Line(LEFT * 0.1 + UP * 0.0, DOWN * 0.1, color=OK_C, stroke_width=4),
                              Line(DOWN * 0.1, RIGHT * 0.16 + UP * 0.14, color=OK_C, stroke_width=4))
                tick.move_to(r.box)
                self.play(Create(tick), run_time=0.3)
                card.add(tick)
            vo.wait_until("None of this is hard")
            e8 = chip("the stale host defaults: see E8's errata", S.GREY, size=20, mono_font=False, fill=0.05)
            meter = VGroup(sans("cheaper before the meter starts", 22, QUESTION_C), mono("$0.00 / day", 22,
                                                                                         S.GOLD)
                           ).arrange(RIGHT, buff=0.3)
            foot = VGroup(e8, meter).arrange(RIGHT, buff=0.6).next_to(card, DOWN, buff=0.3)
            self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.7)
        self.wait(0.2)
