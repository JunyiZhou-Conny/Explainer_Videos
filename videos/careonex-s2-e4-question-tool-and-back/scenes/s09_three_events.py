"""S09 · Three events back to Nova (V-C, the TOOL block, "a letter inside an envelope").

1. On the held-open PINK line web -> Nova: contentStart (TOOL/TOOL, toolUseId with the WHITE claim ticket from
   S02) -> toolResult -> contentEnd under a fresh content UUID (events.py:55-78); the three envelopes travel.
2. Zoom into toolResult.content: the escaped string unfolds into a smaller letter; sizes 350 · 8,121 · 136
   bytes (MEASURED, toolUseId length INFERRED). Course chip "AC215 L6 11:21".
3. Quick check q7: why a string? Nova's content field is text.
4. Two parallel arrows from the record: bridge tick -> page (cards); three envelopes -> Nova -> GOLD
   generating bar -> audio crates. "the hook, from the inside".
5. result_sent (session.py:158-162; voice_session.py:278-286): delivered only if all three went out on an
   open stream; a stream that closes mid-call leaves it false.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CARD_C, COST_C, ERR_C, EVENT_BYTES, LINE_C, NARRATION, NOTE_C, NOVA_C, QUESTION_C,
                    TRACKER_STOPS, WEB_C, answer_card, chip, claim_ticket, corner_label, double_line, inferred,
                    measured, mono, quick_check, sans, serif, source_tag, tag_box, token)

SAY = NARRATION["S09"]


def tracker(active=None):
    chips = []
    for i, name in enumerate(TRACKER_STOPS):
        on = i == active
        t = serif(name, 20)
        bg = RoundedRectangle(width=t.width + 0.2, height=t.height + 0.2, corner_radius=0.1,
                              stroke_color=LINE_C if on else S.GREY_DARK, stroke_width=2)
        bg.set_fill(LINE_C if on else S.GREY_DARK, 0.35 if on else 0.08)
        t.move_to(bg)
        chips.append(VGroup(bg, t))
    row = VGroup(*chips).arrange(RIGHT, buff=0.08)
    row.move_to([0, 3.6 - 0.05 - row.height / 2, 0])
    return row


def envelope(name, lines, width=6.6, size=20, color=NOTE_C):
    """A WHITE event envelope: a flap (V) on top, the event name, then monospace field lines. .rows, .bg."""
    head = mono(name, 24, color)
    rows = VGroup(*[mono(t, size) for t in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT) if lines else VGroup()
    inner = VGroup(head, rows).arrange(DOWN, buff=0.12, aligned_edge=LEFT) if lines else VGroup(head)
    w = max(width, inner.width + 0.5)
    bg = RoundedRectangle(width=w, height=inner.height + 0.4, corner_radius=0.08, stroke_color=color,
                          stroke_width=2).set_fill(S.BG, 0.97)
    inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.25)
    tl, tr = bg.get_corner(UL), bg.get_corner(UR)
    flap = VMobject(stroke_color=color, stroke_width=1.5, stroke_opacity=0.5).set_points_as_corners(
        [tl, (tl + tr) / 2 + DOWN * 0.22, tr])
    g = VGroup(bg, flap, inner)
    g.bg, g.head, g.rows = bg, head, rows
    return g


def mini_env(color=NOTE_C, w=0.42, h=0.28):
    r = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2).set_fill(S.BG, 1)
    tl, tr = r.get_corner(UL), r.get_corner(UR)
    f = VMobject(stroke_color=color, stroke_width=1.5).set_points_as_corners([tl, (tl + tr) / 2 + DOWN * h * 0.5, tr])
    return VGroup(r, f).set_z_index(4)


def small_box(tag, name, color=WEB_C, width=2.6, sub=None):
    return tag_box(tag, name, sub, color, width=width, fill=0.08, name_size=24)


class LetterInEnvelope(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def construct(self):
        self.trk = tracker(7)
        keep = [self.trk]

        # 1 ------------------------------------------------------------ the TOOL bracket on the same line
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.5)
            web = small_box("container", "web", width=2.6).move_to([-5.15, 2.25, 0])
            nova = small_box("aws", "Nova 2.5 Sonic", NOVA_C, width=3.0).move_to([4.95, 2.25, 0])
            line = double_line(web.frame.get_right() + RIGHT * 0.05, nova.frame.get_left() + LEFT * 0.05)
            ll = serif("the same held-open line", 20, LINE_C).next_to(line, UP, buff=0.1)
            self.play(FadeIn(web), FadeIn(nova), Create(line), FadeIn(ll), run_time=0.9)
            ref = VGroup(mono("events.py:55-78", 20, S.GREY), source_tag("code")).arrange(RIGHT, buff=0.2)
            ref.move_to([3.9, -3.25, 0])
            vo.wait_until("Three events")
            e1 = envelope("contentStart", ['type: "TOOL",  role: "TOOL"',
                                           "toolResultInputConfiguration.toolUseId:"])
            e2 = envelope("toolResult", ['content: "{\\"passages\\": [{\\"text\\": …"'])
            e3 = envelope("contentEnd", [])
            envs = VGroup(e1, e2, e3).arrange(DOWN, buff=0.2).move_to([-0.05, -0.75, 0])
            for e in envs:
                e.bg.stretch_to_fit_width(envs.width).align_to(envs, LEFT)
                e[1].become(VMobject(stroke_color=NOTE_C, stroke_width=1.5, stroke_opacity=0.5).set_points_as_corners(
                    [e.bg.get_corner(UL), (e.bg.get_corner(UL) + e.bg.get_corner(UR)) / 2 + DOWN * 0.22,
                     e.bg.get_corner(UR)]))
            brace = Brace(envs, LEFT, color=NOTE_C)
            bl = VGroup(sans("TOOL BLOCK", 20, NOTE_C), mono("contentName:", 20, S.GREY),
                        mono("<content-uuid>", 20, S.GREY), serif("fresh", 20, S.GREY)).arrange(DOWN, buff=0.08)
            bl.next_to(brace, LEFT, buff=0.15)
            self.play(LaggedStart(*[FadeIn(e, shift=DOWN * 0.15) for e in envs], lag_ratio=0.25),
                      GrowFromCenter(brace), FadeIn(bl), FadeIn(ref), run_time=1.2)
            vo.wait_until("Content start opens")
            self.play(Indicate(e1.head, color=QUESTION_C), run_time=0.6)
            vo.wait_until("the same tool use I D")
            tk = claim_ticket("<tool-use-id>").move_to([-5.0, -2.9, 0])
            tkl = serif("claim ticket from S02", 20, S.GREY).next_to(tk, UP, buff=0.1)
            self.play(FadeIn(tk, shift=RIGHT * 0.3), FadeIn(tkl), run_time=0.5)
            self.play(tk.animate.next_to(e1.rows[1], RIGHT, buff=0.15), FadeOut(tkl), run_time=0.9)
            self.play(Flash(tk.get_left(), color=NOTE_C, flash_radius=0.25), run_time=0.4)
            vo.wait_until("Tool result carries")
            self.play(Indicate(e2.head, color=CARD_C), run_time=0.6)
            vo.wait_until("Content end closes")
            self.play(Indicate(e3.head, color=QUESTION_C), run_time=0.5)
            # the three envelopes ride the line to Nova, in order
            path_y = line[0].get_center()[1] - 0.07
            ms = [mini_env() for _ in range(3)]
            anims = []
            for i, (m, e) in enumerate(zip(ms, envs)):
                m.move_to(e.bg.get_top())
                p = VMobject().set_points_as_corners([e.bg.get_top(), [line.get_left()[0] + 0.6 + 0 * i, path_y, 0],
                                                      [nova.frame.get_left()[0] - 0.1, path_y, 0]])
                anims.append(Succession(FadeIn(m, run_time=0.1), MoveAlongPath(m, p, run_time=1.4),
                                        FadeOut(m, run_time=0.15)))
            self.play(LaggedStart(*anims, lag_ratio=0.3), run_time=2.4)
            self.play(Flash(nova.frame.get_left(), color=LINE_C), run_time=0.4)
            self.envs, self.tk, self.top = envs, tk, VGroup(web, nova, line, ll)

        # 2 ------------------------------------------------------------ the letter inside the envelope; sizes
        with self.voiceover(SAY[1]) as vo:
            rest = [m for m in self.mobjects if m not in (self.trk, e2)]
            self.play(*[FadeOut(m) for m in rest], e2.animate.move_to([0, 1.75, 0]).scale(1.25), run_time=0.8)
            vo.wait_until("Its content field is a string")
            q = e2.rows[0]
            self.play(Circumscribe(q, color=QUESTION_C), run_time=0.8)
            str_l = serif("a string: JSON, escaped", 22, QUESTION_C).next_to(e2, DOWN, buff=0.12).align_to(e2, LEFT)
            self.play(FadeIn(str_l), run_time=0.4)
            vo.wait_until("A letter folded")
            letter_lines = ['{"passages": [', '  {"text": "…", "document": "…",', '   "effective_date": "…"}, …],',
                            ' "guidance": "…"}']
            lt = VGroup(*[mono(t.lstrip(), 20) for t in letter_lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            for t, src in zip(lt, letter_lines):
                t.shift(RIGHT * 0.166 * (len(src) - len(src.lstrip())))
            w, h, f = lt.width + 0.5, lt.height + 0.4, 0.25
            page = Polygon([-w / 2, h / 2, 0], [w / 2 - f, h / 2, 0], [w / 2, h / 2 - f, 0], [w / 2, -h / 2, 0],
                           [-w / 2, -h / 2, 0], stroke_color=CARD_C, stroke_width=2).set_fill(CARD_C, 0.1)
            lt.move_to(page)
            letter = VGroup(page, lt).move_to([-3.3, -0.85, 0])
            ll2 = serif("the letter inside (the tool result)", 20, CARD_C).next_to(letter, DOWN, buff=0.1)
            self.play(TransformFromCopy(q, letter), run_time=1.2)
            self.play(FadeIn(ll2), run_time=0.4)
            vo.wait_until("With real length")
            bars = VGroup()
            maxw = 2.8
            for name, b in zip(("contentStart", "toolResult", "contentEnd"), EVENT_BYTES):
                r = Rectangle(width=max(0.06, maxw * b / max(EVENT_BYTES)), height=0.32, stroke_width=0)
                r.set_fill(NOTE_C if name != "toolResult" else CARD_C, 0.85)
                lab = mono(name, 20, S.GREY)
                val = mono(f"≈ {b:,} B" if name == "contentStart" else f"{b:,} B", 20)
                bars.add(VGroup(lab, r, val))
            labw = max(b[0].width for b in bars)
            x_l = 0.1
            for i, b in enumerate(bars):
                y = -0.3 - i * 0.55
                b[0].move_to([x_l + b[0].width / 2, y, 0])
                b[1].move_to([x_l + labw + 0.2 + b[1].width / 2, y, 0])
                b[2].next_to(b[1], RIGHT, buff=0.12)
            for b in bars:
                b[1].save_state()
                b[1].stretch(0.01, 0, about_edge=LEFT)
            self.play(*[FadeIn(b[0]) for b in bars], run_time=0.3)
            for b in bars:
                self.play(Restore(b[1]), FadeIn(b[2]), run_time=0.5)
            tags = VGroup(measured("real-length ids"), inferred("toolUseId 36 chars")).arrange(DOWN, buff=0.1,
                                                                                              aligned_edge=LEFT)
            tags.move_to([x_l + tags.width / 2, -2.4, 0])
            l6 = chip("AC215 L6 11:21", S.GREY, size=20, mono_font=False).move_to([-3.3, -3.15, 0])
            self.play(FadeIn(tags), FadeIn(l6), run_time=0.5)

        # 3 ------------------------------------------------------------ quick check q7
        with self.voiceover(SAY[2]) as vo:
            self.clear_stage(keep=keep)
            qc = quick_check("Why is the result a string, not an object?", width=8.5).move_to([0, 2.3, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            outer = envelope("toolResult", ['content: "…text…"'], width=6.0).move_to([0, 0.35, 0])
            self.play(FadeIn(outer), run_time=0.5)
            vo.wait_until("Because")
            ftype = chip("content: text", LINE_C, size=22).next_to(outer, RIGHT, buff=0.2)
            if ftype.get_right()[0] > 6.5:
                ftype.next_to(outer, DOWN, buff=0.15)
            self.play(FadeIn(ftype), Indicate(outer.rows[0], color=LINE_C), run_time=0.7)
            ans = answer_card("Nova's content field is text: JSON inside JSON.", width=9.0).move_to([0, -2.4, 0])
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)

        # 4 ------------------------------------------------------------ two things in parallel
        with self.voiceover(SAY[3]) as vo:
            self.clear_stage(keep=keep)
            rec = VGroup(sans("RECORD", 20, NOTE_C), mono("tool_calls[id]", 22), mono("result ✓", 20, CARD_C))
            rec.arrange(DOWN, buff=0.08)
            rbg = RoundedRectangle(width=rec.width + 0.4, height=rec.height + 0.3, corner_radius=0.1,
                                   stroke_color=NOTE_C, stroke_width=2).set_fill(NOTE_C, 0.06)
            rbg.move_to(rec)
            record = VGroup(rbg, rec).move_to([-5.0, -0.2, 0])
            self.play(FadeIn(record), run_time=0.5)
            up_y, dn_y = 1.35, -1.7
            tick = chip("bridge · next tick", WEB_C, size=20, mono_font=False).move_to([-1.6, up_y, 0])
            pg = VGroup(*[RoundedRectangle(width=0.45, height=0.55, corner_radius=0.05, stroke_color=CARD_C,
                                           stroke_width=2).set_fill(CARD_C, 0.25) for _ in range(3)])
            pg.arrange(RIGHT, buff=0.08)
            pgl = serif("page · source cards", 22)
            page = VGroup(pgl, pg).arrange(RIGHT, buff=0.2).move_to([3.6, up_y, 0])
            evs = VGroup(*[mini_env() for _ in range(3)]).arrange(RIGHT, buff=0.06).move_to([-1.9, dn_y, 0])
            evl = serif("3 events", 20, NOTE_C).next_to(evs, DOWN, buff=0.12)
            nv = chip("Nova", NOVA_C, size=22, mono_font=False).move_to([0.2, dn_y, 0])
            gen = Rectangle(width=1.6, height=0.3, stroke_color=COST_C, stroke_width=2).set_fill(COST_C, 0.0)
            gen.move_to([2.4, dn_y, 0])
            genl = serif("generating", 20, COST_C).next_to(gen, DOWN, buff=0.1)
            crates = VGroup(*[Square(0.3, stroke_color=LINE_C, stroke_width=2).set_fill(LINE_C, 0.3)
                              for _ in range(4)]).arrange(RIGHT, buff=0.06).move_to([4.95, dn_y, 0])
            crl = serif("audio", 20, LINE_C).next_to(crates, DOWN, buff=0.1)
            a_up1 = Arrow(record.get_right(), tick.get_left(), buff=0.1, color=WEB_C, stroke_width=3)
            a_up2 = Arrow(tick.get_right(), page.get_left(), buff=0.1, color=WEB_C, stroke_width=3)
            a_dn1 = Arrow(record.get_right(), evs.get_left(), buff=0.1, color=LINE_C, stroke_width=3)
            a_dn2 = Arrow(evs.get_right(), nv.get_left(), buff=0.1, color=LINE_C, stroke_width=3)
            a_dn3 = Arrow(nv.get_right(), gen.get_left(), buff=0.1, color=LINE_C, stroke_width=3)
            a_dn4 = Arrow(gen.get_right(), crates.get_left(), buff=0.1, color=LINE_C, stroke_width=3)
            vo.wait_until("The bridge's next tick")
            self.play(GrowArrow(a_up1), FadeIn(tick), GrowArrow(a_up2), FadeIn(pgl),
                      GrowArrow(a_dn1), FadeIn(evs), FadeIn(evl), run_time=0.8)
            t1, t2 = token(WEB_C), token(LINE_C)
            t1.move_to(record.get_right())
            t2.move_to(record.get_right())
            self.play(FadeIn(t1), FadeIn(t2), run_time=0.2)
            self.play(MoveAlongPath(t1, VMobject().set_points_as_corners([record.get_right(), tick.get_center(),
                                                                          page.get_left()])),
                      MoveAlongPath(t2, VMobject().set_points_as_corners([record.get_right(), evs.get_center()])),
                      run_time=1.4)
            self.play(FadeOut(t1), LaggedStart(*[FadeIn(c, scale=0.6) for c in pg], lag_ratio=0.3), run_time=0.8)
            vo.wait_until("And Nova reads")
            kb = mono("≈ 8 KB", 20, NOTE_C).next_to(nv, UP, buff=0.12)
            self.play(GrowArrow(a_dn2), FadeIn(nv), FadeIn(kb), MoveAlongPath(t2, Line(evs.get_center(),
                                                                                       nv.get_center())),
                      run_time=0.8)
            self.play(FadeOut(t2), GrowArrow(a_dn3), FadeIn(gen), FadeIn(genl), run_time=0.5)
            self.play(gen.animate.set_fill(COST_C, 0.7), run_time=1.0)
            self.play(GrowArrow(a_dn4), LaggedStart(*[FadeIn(c, shift=RIGHT * 0.2) for c in crates], lag_ratio=0.25),
                      FadeIn(crl), run_time=1.0)
            vo.wait_until("That's the hook")
            hook = chip("the hook, from the inside (S01)", QUESTION_C, size=22, mono_font=False).move_to([0, -3.1, 0])
            par = serif("in parallel", 22, S.GREY).move_to([-1.5, -0.2, 0])
            self.play(FadeIn(hook, shift=UP * 0.1), FadeIn(par), run_time=0.6)

        # 5 ------------------------------------------------------------ result_sent
        with self.voiceover(SAY[4]) as vo:
            self.clear_stage(keep=keep)
            flag_t = mono("result_sent:", 26)
            val_f = mono("false", 26, ERR_C)
            flag = VGroup(flag_t, val_f).arrange(RIGHT, buff=0.2)
            fbg = RoundedRectangle(width=flag.width + 0.6, height=flag.height + 0.45, corner_radius=0.1,
                                   stroke_color=NOTE_C, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            fbox = VGroup(fbg, flag).move_to([0, 2.2, 0])
            flag.move_to(fbg)
            refs = mono("nova_sonic/session.py:158-162 · voice_session.py:278-286", 20, S.GREY)
            refs.next_to(fbox, DOWN, buff=0.15)
            self.play(FadeIn(fbox), FadeIn(refs), run_time=0.6)

            def lane(y, broken=False):
                a = [-5.6, y, 0]
                b = [4.0, y, 0]
                dl = double_line(a, b)
                nv = chip("Nova", NOVA_C, size=22, mono_font=False).move_to([5.1, y, 0])
                return dl, nv

            dl1, nv1 = lane(0.35)
            l1 = serif("open stream", 20, S.GREY).next_to(dl1, UP, buff=0.08).align_to(dl1, LEFT)
            vo.wait_until("Our session marks")
            self.play(Create(dl1), FadeIn(nv1), FadeIn(l1), run_time=0.6)
            cnt = mono("0 / 3", 24).next_to(nv1, DOWN, buff=0.15)
            self.play(FadeIn(cnt), run_time=0.2)
            for i in range(3):
                m = mini_env().move_to([-5.4, 0.35, 0])
                self.add(m)
                self.play(m.animate.move_to([3.9, 0.35, 0]), run_time=0.55, rate_func=linear)
                self.remove(m)
                self.play(Transform(cnt, mono(f"{i + 1} / 3", 24).move_to(cnt)), run_time=0.15)
            val_t = mono("true", 26, CARD_C).move_to(val_f, aligned_edge=LEFT)
            self.play(Transform(val_f, val_t), Flash(fbox, color=CARD_C), run_time=0.6)
            vo.wait_until("A stream can close")
            dl2, nv2 = lane(-1.55)
            l2 = serif("closes mid call", 20, ERR_C).next_to(dl2, UP, buff=0.08).align_to(dl2, LEFT)
            flag2 = VGroup(mono("result_sent:", 22), mono("false", 22, ERR_C)).arrange(RIGHT, buff=0.15)
            flag2.next_to(nv2, DOWN, buff=0.2).align_to(nv2, RIGHT)
            self.play(Create(dl2), FadeIn(nv2), FadeIn(l2), run_time=0.6)
            m = mini_env().move_to([-5.4, -1.55, 0])
            self.add(m)
            self.play(m.animate.move_to([3.9, -1.55, 0]), run_time=0.55, rate_func=linear)
            self.remove(m)
            cut = Cross(Square(0.4), stroke_color=ERR_C, stroke_width=5).move_to([-0.6, -1.55, 0])
            self.play(dl2.animate.set_color(ERR_C), Create(cut), run_time=0.5)
            m2 = mini_env().move_to([-5.4, -1.55, 0])
            self.add(m2)
            self.play(m2.animate.move_to([-1.0, -1.55, 0]), run_time=0.45, rate_func=linear)
            self.play(FadeOut(m2, scale=0.3), FadeIn(flag2), run_time=0.4)
            vo.wait_until("and a fluent answer")
            note = chip("a fluent answer is not proof the tool worked", QUESTION_C, size=22, mono_font=False)
            note.move_to([0, -3.0, 0])
            self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining(0.2) * 0.6)
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=max(0.5, min(1.0, vo.remaining(0.5))))
