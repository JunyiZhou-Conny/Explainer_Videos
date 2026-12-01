"""S02 · "Let me check" is an event (V-E4a, ClaimTickets).

1. The menu: four tools + the RAG ON DEMAND line.      2. "Nova's choice": no code forces a lookup.
3. The toolUse envelope arrives; ponder P1.              4. Answer: our web container; the envelope unfolded.
5. The clerk: ticket, record card, asyncio task; the audio conveyor keeps moving.
6. Helper thread; the "what if" counterfactual (the cook on the phone, conveyor frozen).
7. Quick check q1.   8. Two tickets, fast returns first.   9. RED "before 10-08" inset and the fix.
10. The bridge's lighthouse sweeps the board -> tool running -> the page spinner.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CARD_C, ERR_C, LINE_C, NARRATION, NOTE_C, NOVA_C, QUESTION_C, WEB_C, answer_card, chip,
                    claim_ticket, code_lines, double_line, mono, note_card, quick_check, sans, serif, source_tag,
                    stamp, tag_box, tracker)

SAY = NARRATION["S02"]


# ------------------------------------------------------------------ local helpers
def top_tracker(active: int) -> VGroup:
    tr = tracker(active)
    tr.shift(DOWN * (tr.get_top()[1] - 3.55))
    return tr


def crate(side: float = 0.26, color: str = CARD_C) -> Square:
    return Square(side_length=side, stroke_color=color, stroke_width=2).set_fill(color, 0.55)


def envelope(color: str = NOTE_C, w: float = 0.42, h: float = 0.28) -> VGroup:
    e = Rectangle(width=w, height=h, stroke_color=color, stroke_width=2).set_fill(S.BG, 1)
    flap = VGroup(Line(e.get_corner(UL), e.get_center() + DOWN * 0.03, color=color, stroke_width=1.5),
                  Line(e.get_corner(UR), e.get_center() + DOWN * 0.03, color=color, stroke_width=1.5))
    return VGroup(e, flap)


def record_card(ticket: str, rows: list[tuple[str, str]], width: float = 4.4, size: float = 20) -> VGroup:
    """A WHITE-edged record card on the tool_calls board: a claim ticket on top, then key: value rows.
    .ticket, .vals[i] (value Text of row i), .bg"""
    t = claim_ticket(ticket, size=size)
    lines = VGroup()
    vals = []
    for k, v in rows:
        km = mono(f"{k}:", size, S.GREY)
        vm = mono(v, size, S.WHITE)
        row = VGroup(km, vm).arrange(RIGHT, buff=0.15)
        lines.add(row)
        vals.append(vm)
    inner = VGroup(t, lines.arrange(DOWN, buff=0.08, aligned_edge=LEFT)).arrange(DOWN, buff=0.14,
                                                                                aligned_edge=LEFT)
    if inner.width > width - 0.3:
        inner.scale_to_fit_width(width - 0.3)
    bg = RoundedRectangle(width=width, height=inner.height + 0.3, corner_radius=0.08, stroke_color=NOTE_C,
                          stroke_width=1.8).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.15)
    g = VGroup(bg, inner)
    g.bg, g.ticket, g.vals = bg, t, vals
    return g


def runner(label: str, color: str = WEB_C) -> VGroup:
    """A runner: a small figure (head + body) with its label underneath."""
    head = Circle(radius=0.11, stroke_color=color, stroke_width=2.5).set_fill(color, 0.6)
    body = RoundedRectangle(width=0.3, height=0.36, corner_radius=0.1, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.3).next_to(head, DOWN, buff=0.03)
    fig = VGroup(head, body)
    lab = mono(label, 20, color).next_to(fig, DOWN, buff=0.06)
    g = VGroup(fig, lab)
    g.fig, g.label = fig, lab
    return g


def phone(color: str = NOTE_C) -> VGroup:
    hand = RoundedRectangle(width=0.5, height=0.16, corner_radius=0.07, stroke_color=color,
                            stroke_width=2).set_fill(color, 0.5)
    e1 = RoundedRectangle(width=0.14, height=0.18, corner_radius=0.05, stroke_color=color,
                          stroke_width=2).set_fill(color, 0.5).move_to(hand.get_left() + DOWN * 0.08 + RIGHT * 0.07)
    e2 = e1.copy().move_to(hand.get_right() + DOWN * 0.08 + LEFT * 0.07)
    return VGroup(hand, e1, e2)


class Conveyor(VGroup):
    """32 ms audio crates riding a PINK line toward Nova. Speed is self.speed (units / s); 0 freezes it."""

    def __init__(self, x0: float, x1: float, y: float, gap: float = 0.62, speed: float = 1.3):
        super().__init__()
        self.x0, self.x1, self.speed = x0, x1, speed
        self.track = Line([x0, y, 0], [x1, y, 0], color=LINE_C, stroke_width=3)
        n = int((x1 - x0) / gap)
        self.span = n * gap
        self.crates = VGroup(*[crate().move_to([x0 + 0.2 + i * gap, y + 0.2, 0]) for i in range(n)])
        self.add(self.track, self.crates)

        def upd(m, dt):
            for c in m.crates:
                c.shift(RIGHT * m.speed * dt)
                if c.get_x() > m.x1 - 0.1:
                    c.shift(LEFT * m.span)
        self.add_updater(upd)


class ClaimTickets(VoiceScene):
    def clear(self, keep=(), run_time: float = 0.6):
        old = [m for m in self.mobjects if m not in keep]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=run_time)

    def construct(self):
        # 1 ---------------------------------------------------------------- the menu
        with self.voiceover(SAY[0]) as vo:
            tr = top_tracker(0)
            self.play(FadeIn(tr, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("our code hands Nova")
            head = VGroup(sans("TOOLS GIVEN TO NOVA", 20, NOVA_C), mono("voice/tools.py:128", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.3)
            names = VGroup(*[mono(n, 26, S.WHITE) for n in ["lookup_program_info", "intake_next_question",
                                                            "save_intake", "set_conversation_language"]]
                           ).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            menu_in = VGroup(head, names).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            menu_bg = RoundedRectangle(width=menu_in.width + 0.5, height=menu_in.height + 0.4, corner_radius=0.12,
                                       stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARKER, 0.9)
            menu_in.move_to(menu_bg)
            menu = VGroup(menu_bg, menu_in).move_to([-2.4, 1.3, 0])
            self.play(FadeIn(menu_bg), FadeIn(head), run_time=0.5)
            vo.wait_until("lookup program info")
            self.play(LaggedStart(*[FadeIn(n, shift=RIGHT * 0.2) for n in names], lag_ratio=0.5), run_time=2.6)

            vo.wait_until("The system prompt")
            pr = VGroup(mono("voice/prompt.py:79-88", 20, S.GREY),
                        serif("“RAG ON DEMAND: Call lookup_program_info for a complete specific factual question …",
                              24, S.WHITE),
                        serif("Do NOT call retrieval for greetings …”", 24, S.WHITE),
                        VGroup(mono("tools.py:22-30", 20, S.GREY),
                               serif("“Only use for a complete factual question…”", 24, S.GREY)
                               ).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            if pr.width > 12.4:
                pr.scale_to_fit_width(12.4)
            pr.move_to([0, -1.85, 0])
            self.play(FadeIn(pr, shift=UP * 0.2), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 2 ---------------------------------------------------------------- Nova's choice
        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("No line of our code")
            choice = chip("Nova's choice: prompt only, no code check", S.GREY, size=22, mono_font=False, fill=0.85)
            choice.bg.set_fill(S.GREY_DARK, 0.95)
            choice.next_to(menu, DOWN, buff=0.18).align_to(menu, LEFT)
            self.play(FadeIn(choice, scale=1.4), run_time=0.6)
            vo.wait_until("That is why")
            smoke = chip("just smoke --expect-tool", WEB_C, size=24, fill=0.12).move_to([4.0, 1.9, 0])
            after = VGroup(serif("checks afterwards:", 22, S.GREY), serif("did a lookup happen?", 22, S.GREY)
                           ).arrange(DOWN, buff=0.06).next_to(smoke, DOWN, buff=0.2)
            arr = Arrow(after.get_bottom() + DOWN * 0.05, after.get_bottom() + DOWN * 0.65, color=S.GREY,
                        buff=0.02, stroke_width=3, tip_length=0.14)
            tick = serif("✓ toolUse seen", 22, CARD_C).next_to(arr, DOWN, buff=0.06)
            tags = VGroup(source_tag("code", size=20),
                          source_tag("notes", "…request-path.md:144", size=20)
                          ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            tags.move_to([0, -0.55, 0]).to_edge(RIGHT, buff=0.6)
            self.play(FadeIn(smoke, shift=LEFT * 0.2), run_time=0.5)
            self.play(FadeIn(after), GrowArrow(arr), FadeIn(tick), run_time=0.8)
            self.play(FadeIn(tags), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 3 ---------------------------------------------------------------- the toolUse envelope, ponder
        with self.voiceover(SAY[2]) as vo:
            self.clear(keep=[tr])
            web = tag_box("container", "web", "our code", WEB_C, width=2.1, height=4.8, fill=0.06).move_to([-5.4, -0.4, 0])
            nova = tag_box("aws", "Nova", "2.5 Sonic", NOVA_C, width=2.1, height=4.8, fill=0.06).move_to([5.4, -0.4, 0])
            for b in (web, nova):
                VGroup(*b[1:]).align_to(b.frame, UP).shift(DOWN * 0.15)
            line = double_line(web.frame.get_right() + UP * 1.2, nova.frame.get_left() + UP * 1.2, width=4)
            lab = sans("the line we opened (E3)", 20, LINE_C).next_to(line, UP, buff=0.1)
            self.play(FadeIn(web), FadeIn(nova), Create(line), FadeIn(lab), run_time=0.9)
            env = note_card('{"toolName": "lookup_program_info",\n "toolUseId": "<tool-use-id>",\n'
                            ' "content": "{\\"query\\": …}"}', size=20)
            env_tag = chip("toolUse", NOTE_C, size=20, fill=0.1).next_to(env, UP, buff=0.1).align_to(env, LEFT)
            letter = VGroup(env, env_tag).move_to(nova.frame.get_left() + LEFT * 2.0 + DOWN * 0.6)
            self.play(FadeIn(letter, shift=LEFT * 1.0), run_time=0.9)
            self.play(letter.animate.move_to([0, -0.6, 0]), run_time=0.9)
            vo.wait_until("Predict before")
            qm = serif("?", 60, QUESTION_C).next_to(env, DOWN, buff=0.25)
            self.play(FadeIn(qm, scale=1.5), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        dim = Rectangle(width=14.4, height=8.2, stroke_width=0).set_fill(S.BG, 0.82)   # dim the stage under the card
        self.play(FadeIn(dim), run_time=0.4)
        card = pause_and_ponder(self, "Nova wants a fact. Who opens the network connection:\n"
                                      "Nova, AWS, or our web container?", seconds=8)

        # 4 ---------------------------------------------------------------- answer: our web container
        with self.voiceover(SAY[3]) as vo:
            ans = answer_card("Our web container.", width=5.0, size=30)
            ans.move_to([0, 2.45, 0])
            self.play(FadeOut(card), FadeOut(dim), FadeOut(qm), FadeIn(ans, scale=1.1), Indicate(web.frame, color=WEB_C),
                      run_time=0.8)
            vo.wait_until("It asks, by name")
            rows = VGroup(
                VGroup(mono("toolName", 22, S.GREY), mono('"lookup_program_info"', 22, S.WHITE)),
                VGroup(mono("toolUseId", 22, S.GREY), claim_ticket("<tool-use-id>", size=22)),
                VGroup(mono("content", 22, S.GREY), mono('"{\\"query\\": \\"What is the…\\"}"', 22, QUESTION_C)),
            )
            for r in rows:
                r.arrange(RIGHT, buff=0.3)
            rows.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, -0.2, 0])
            jstr = serif("a JSON string", 20, QUESTION_C).next_to(rows[2], DOWN, buff=0.08).align_to(rows[2][1], LEFT)
            self.play(FadeOut(env), env_tag.animate.next_to(rows, UP, buff=0.2).align_to(rows, LEFT),
                      LaggedStart(*[FadeIn(r, shift=DOWN * 0.15) for r in rows], lag_ratio=0.35), run_time=1.4)
            self.play(FadeIn(jstr), run_time=0.4)
            code = VGroup(mono("nova_sonic/session.py:140-141", 20, S.GREY),
                          mono('elif "toolUse" in event: self._start_tool(event["toolUse"])', 20, S.WHITE)
                          ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([0, -2.45, 0])
            code_bg = RoundedRectangle(width=code.width + 0.3, height=code.height + 0.2, corner_radius=0.08,
                                       stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.BG, 1).move_to(code)
            code = VGroup(code_bg, code)
            course = chip("AC215 L6 09:36 · the model writes the call", S.GREY, size=20, mono_font=False, fill=0.05)
            course.next_to(code, DOWN, buff=0.12)
            self.play(FadeIn(code), FadeIn(course), run_time=0.6)
            vo.wait_until("Nova never learns")
            unknown = VGroup(*[serif(t, 22, S.GREY) for t in ["retrieve?", "port 8080?", "HTTP?"]]
                             ).arrange(DOWN, buff=0.25).move_to(nova.frame.get_center() + DOWN * 0.5)
            strikes = VGroup(*[Line(u.get_left() + LEFT * 0.08, u.get_right() + RIGHT * 0.08, color=ERR_C,
                                    stroke_width=4) for u in unknown])
            self.play(FadeIn(unknown), run_time=0.5)
            self.play(LaggedStart(*[Create(s) for s in strikes], lag_ratio=0.3), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 5 ---------------------------------------------------------------- the clerk, the board, the runner
        with self.voiceover(SAY[4]) as vo:
            self.clear(keep=[tr])
            conv = Conveyor(-6.3, 4.9, -3.05)
            conv_lab = sans("your audio → Nova · 32 ms crates", 20, LINE_C).move_to([-3.6, -2.6, 0])
            nova_s = chip("Nova", NOVA_C, size=22, fill=0.2).move_to([5.75, -3.05, 0])
            self.add(conv)
            self.play(FadeIn(conv_lab), FadeIn(nova_s), run_time=0.5)
            clerk = tag_box("function", "_start_tool", None, WEB_C, width=2.5, name_size=24).move_to([-5.15, 2.4, 0])
            roll = VGroup(Circle(radius=0.22, stroke_color=NOTE_C, stroke_width=2),
                          Circle(radius=0.07, stroke_color=NOTE_C, stroke_width=2)).next_to(clerk, DOWN, buff=0.2)
            board = RoundedRectangle(width=5.4, height=3.4, corner_radius=0.1, stroke_color=S.GREY,
                                     stroke_width=2).set_fill(S.GREY_DARKER, 0.5).move_to([-0.6, 1.0, 0])
            board_lab = mono("tool_calls", 22, S.GREY).next_to(board.get_corner(UL), DR, buff=0.12)
            self.play(FadeIn(clerk), FadeIn(roll), FadeIn(board), FadeIn(board_lab), run_time=0.7)
            vo.wait_until("A record card")
            rc = record_card("<tool-use-id>", [("name", "lookup_program_info"),
                                               ("input", '{"query": …}'),
                                               ("requested_at", "…"),
                                               ("result_sent", "false")], width=5.0)
            rc.move_to(board.get_center() + DOWN * 0.2)
            tk = claim_ticket("<tool-use-id>", size=20).move_to(roll)
            self.play(FadeIn(tk, scale=0.3), run_time=0.4)
            self.play(tk.animate.move_to(rc.ticket), run_time=0.8)
            self.play(FadeIn(rc.bg), FadeIn(rc[1]), run_time=0.6)
            self.remove(tk)
            rs = rc.vals[3]
            self.play(Indicate(rs, color=ERR_C), run_time=0.7)

            vo.wait_until("Then it starts")
            run1 = runner("asyncio task").move_to([3.6, 1.6, 0])
            code1 = VGroup(mono("voice/voice_session.py:121-130", 20, S.GREY),
                           mono("asyncio.create_task(self._run_tool(…))", 20, S.WHITE)
                           ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to([-2.8, -1.45, 0])
            self.play(FadeIn(run1, shift=LEFT * 0.4), FadeIn(code1), run_time=0.7)
            vo.wait_until("so audio keeps flowing")
            self.play(Indicate(conv.crates, color=CARD_C, scale_factor=1.15), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 6 ---------------------------------------------------------------- the helper thread and "what if"
        with self.voiceover(SAY[5]) as vo:
            room = DashedVMobject(RoundedRectangle(width=3.3, height=1.7, corner_radius=0.12, stroke_color=WEB_C,
                                                   stroke_width=2), num_dashes=40).move_to([4.75, -0.35, 0])
            room_lab = sans("helper thread", 20, WEB_C).next_to(room, UP, buff=0.06).align_to(room, LEFT)
            self.play(Create(room), FadeIn(room_lab), run_time=0.6)
            ph = phone().move_to(room.get_center() + RIGHT * 0.75 + DOWN * 0.1)
            http = mono("HTTP call", 20, NOTE_C).next_to(ph, UP, buff=0.12)
            self.play(run1.animate.move_to(room.get_center() + LEFT * 0.75), run_time=1.0)
            self.play(FadeIn(ph), FadeIn(http), run_time=0.4)
            code2 = VGroup(mono("voice/tools.py:139", 20, S.GREY),
                           mono("run_in_executor(None, lookup_program_info_sync, args)", 20, S.WHITE)
                           ).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(code1, aligned_edge=LEFT)
            self.play(FadeOut(code1), FadeIn(code2), run_time=0.5)

            vo.wait_until("Why bother?")
            whatif = Rectangle(width=13.2, height=6.7, stroke_color=ERR_C, stroke_width=5).move_to([0, -0.25, 0])
            wlab = chip("what if", ERR_C, size=24, mono_font=False, fill=0.2).next_to(whatif.get_corner(UR), DL,
                                                                                      buff=0.12)
            cook = runner("event loop", NOTE_C).move_to([-5.3, 0.35, 0])
            self.play(Create(whatif), FadeIn(wlab), FadeIn(cook), run_time=0.7)
            vo.wait_until("If he made")
            ph2 = ph.copy()
            self.play(ph2.animate.next_to(cook.fig, RIGHT, buff=0.08), run_time=0.7)
            conv.speed = 0
            sil = Rectangle(width=0.05, height=0.36, stroke_width=0).set_fill(ERR_C, 0.6)
            sil.move_to([5.75, -2.4, 0])
            sil_full = Rectangle(width=1.4, height=0.36, stroke_width=0).set_fill(ERR_C, 0.6).move_to(sil)
            sil_lab = mono("1.2 s silence", 20, ERR_C).next_to(sil_full, LEFT, buff=0.12)
            frozen = serif("conveyor stopped", 22, ERR_C).move_to([0.5, -2.55, 0])
            self.play(Transform(sil, sil_full), FadeIn(sil_lab), FadeIn(frozen), run_time=1.6)
            vo.wait_until("So the cook hands")
            self.play(FadeOut(whatif), FadeOut(wlab), FadeOut(sil), FadeOut(sil_lab), FadeOut(frozen),
                      FadeOut(ph2), run_time=0.6)
            conv.speed = 1.3
            keeps = serif("keeps stirring", 22, CARD_C).next_to(cook, DOWN, buff=0.08)
            self.play(FadeIn(keeps), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 7 ---------------------------------------------------------------- quick check q1
        with self.voiceover(SAY[6]) as vo:
            qc = quick_check("While the lookup runs, does your audio still reach Nova?", width=8.5)
            qc.move_to([0, 1.0, 0])
            self.play(FadeIn(qc, scale=0.95), *[FadeOut(m) for m in (clerk, roll, board, board_lab, rc, code2,
                                                                     cook, keeps)], run_time=0.6)
            vo.wait_until("Yes.")
            ac = answer_card("Yes: the tool has its own task.", width=8.5).move_to(qc)
            self.play(FadeOut(qc), FadeIn(ac, scale=1.05), Indicate(conv.crates, color=CARD_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 8 ---------------------------------------------------------------- two tickets, fast first
        with self.voiceover(SAY[7]) as vo:
            conv.clear_updaters()
            self.clear(keep=[tr])
            nova2 = tag_box("aws", "Nova", None, NOVA_C, width=1.8, height=4.6, fill=0.06).move_to([5.6, -0.3, 0])
            VGroup(*nova2[1:]).align_to(nova2.frame, UP).shift(DOWN * 0.15)
            slow = record_card("tu-slow", [("output", "—")], width=3.6).move_to([-4.3, 1.5, 0])
            fast = record_card("tu-fast", [("output", "—")], width=3.6).move_to([-4.3, -0.9, 0])
            bl = mono("tool_calls", 20, S.GREY).next_to(slow, UP, buff=0.12).align_to(slow, LEFT)
            self.play(FadeIn(nova2), FadeIn(bl), run_time=0.4)
            self.play(FadeIn(slow, shift=RIGHT * 0.3), run_time=0.5)
            self.play(FadeIn(fast, shift=RIGHT * 0.3), run_time=0.5)
            rs_ = runner("slow").move_to([-1.2, 1.5, 0])
            rf_ = runner("fast").move_to([-1.2, -0.9, 0])
            room2 = DashedVMobject(RoundedRectangle(width=2.0, height=4.4, corner_radius=0.12, stroke_color=WEB_C,
                                                    stroke_width=2), num_dashes=50).move_to([2.2, 0.3, 0])
            room2_lab = sans("helper threads", 20, WEB_C).next_to(room2, DOWN, buff=0.08)
            self.play(FadeIn(rs_), FadeIn(rf_), Create(room2), FadeIn(room2_lab), run_time=0.6)
            self.play(rs_.animate.move_to(room2.get_center() + UP * 1.2),
                      rf_.animate.move_to(room2.get_center() + DOWN * 1.2), run_time=1.0)
            vo.wait_until("The fast runner")
            ansf = VGroup(crate(color=CARD_C), mono("answer", 20, CARD_C)).arrange(RIGHT, buff=0.08)
            ansf.next_to(rf_, LEFT, buff=0.1)
            self.play(rf_.animate.move_to([-1.2, -0.9, 0]), ansf.animate.move_to([-1.0, -0.4, 0]), run_time=0.8)
            newf = mono("passages…", 20, CARD_C).move_to(fast.vals[0], aligned_edge=LEFT)
            self.play(ansf.animate.move_to(fast.vals[0]), run_time=0.6)
            self.play(FadeOut(ansf), Transform(fast.vals[0], newf), run_time=0.4)
            anss = VGroup(crate(color=CARD_C), mono("answer", 20, CARD_C)).arrange(RIGHT, buff=0.08)
            anss.next_to(rs_, LEFT, buff=0.1)
            self.play(rs_.animate.move_to([-1.2, 1.5, 0]), anss.animate.move_to([-1.0, 2.0, 0]), run_time=0.9)
            news = mono("passages…", 20, CARD_C).move_to(slow.vals[0], aligned_edge=LEFT)
            self.play(anss.animate.move_to(slow.vals[0]), run_time=0.6)
            self.play(FadeOut(anss), Transform(slow.vals[0], news), run_time=0.4)
            vo.wait_until("Each answer goes back")
            sends = VGroup()
            for card_, name in ((fast, "tu-fast"), (slow, "tu-slow")):
                for k in range(3):
                    e = envelope().move_to(card_.get_right() + RIGHT * (0.35 + 0.5 * k))
                    sends.add(e)
            self.play(FadeIn(sends), run_time=0.4)
            self.play(*[e.animate.move_to(nova2.frame.get_center() + DOWN * (0.3 * (i % 3) - 0.3)
                                          + UP * (0.9 if i >= 3 else -0.9))
                        for i, e in enumerate(sends)], run_time=1.4)
            got = VGroup(chip("tu-fast ✓", NOTE_C, size=20, fill=0.1), chip("tu-slow ✓", NOTE_C, size=20, fill=0.1))
            got[0].move_to(nova2.frame.get_center() + DOWN * 1.6)
            got[1].move_to(nova2.frame.get_center() + DOWN * 0.1)
            self.play(FadeOut(sends), FadeIn(got), run_time=0.5)
            note = note_card("Nova always got the right ticket (since 10-04)", size=22).move_to([0, -2.95, 0])
            self.play(FadeIn(note, shift=UP * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 9 ---------------------------------------------------------------- before 10-08: the newest card
        with self.voiceover(SAY[8]) as vo:
            self.clear(keep=[tr])
            panel = RoundedRectangle(width=12.8, height=5.0, corner_radius=0.15, stroke_color=ERR_C,
                                     stroke_width=3).move_to([0, 0.45, 0])
            plab = chip("before 10-08 · our own notebook", ERR_C, size=22, mono_font=False, fill=0.15)
            plab.next_to(panel.get_corner(UL), DR, buff=0.12)
            rule = mono("write the answer to tool_calls[-1]  (the newest card)", 22, ERR_C)
            rule.next_to(plab, DOWN, buff=0.12).align_to(plab, LEFT)
            slow2 = record_card("tu-slow", [("output", "—")], width=3.6).move_to([-3.0, 0.6, 0])
            fast2 = record_card("tu-fast", [("output", "—")], width=3.6).move_to([-3.0, -1.0, 0])
            newest = sans("← newest", 20, ERR_C).next_to(fast2, RIGHT, buff=0.15)
            self.play(Create(panel), FadeIn(plab), run_time=0.6)
            vo.wait_until("Before that")
            self.play(FadeIn(rule), FadeIn(slow2), FadeIn(fast2), FadeIn(newest), run_time=0.8)
            vo.wait_until("With two overlapping")
            a_f = chip("fast answer", CARD_C, size=20, fill=0.2).move_to([3.4, -1.0, 0])
            self.play(FadeIn(a_f, shift=LEFT * 0.3), run_time=0.4)
            nf = mono("fast passages", 20, CARD_C).move_to(fast2.vals[0], aligned_edge=LEFT)
            self.play(a_f.animate.move_to(fast2.vals[0]), run_time=0.6)
            self.play(FadeOut(a_f), Transform(fast2.vals[0], nf), run_time=0.3)
            a_s = chip("slow answer", QUESTION_C, size=20, fill=0.2).move_to([3.4, 0.6, 0])
            self.play(FadeIn(a_s, shift=LEFT * 0.3), run_time=0.4)
            wrong = CurvedArrow(a_s.get_left() + LEFT * 0.05, fast2.bg.get_right() + UP * 0.2, color=ERR_C,
                                angle=0.6)
            self.play(Create(wrong), run_time=0.5)
            ns = mono("slow passages", 20, QUESTION_C).move_to(fast2.vals[0], aligned_edge=LEFT)
            self.play(a_s.animate.move_to(fast2.vals[0]), run_time=0.6)
            self.play(FadeOut(a_s), Transform(fast2.vals[0], ns), run_time=0.3)
            over = serif("overwritten", 22, ERR_C).next_to(fast2, DOWN, buff=0.1)
            empty = serif("shows nothing", 22, ERR_C).next_to(slow2, RIGHT, buff=0.15)
            surf = serif("page · smoke report: wrong", 22, ERR_C).move_to([3.4, -1.0, 0])
            self.play(FadeIn(over), FadeIn(empty), FadeIn(surf), run_time=0.6)

            vo.wait_until("Now each answer")
            fixed_panel = panel.copy().set_stroke(CARD_C)
            fixc = VGroup(mono("voice/voice_session.py:68-71", 20, S.GREY),
                          serif("“a record is found by its toolUseId (never “the last one”)”", 22, S.WHITE)
                          ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
            fixc.next_to(plab, DOWN, buff=0.12).align_to(plab, LEFT)
            plab2 = chip("since 10-08", CARD_C, size=22, mono_font=False, fill=0.15).move_to(plab, aligned_edge=LEFT)
            ok_s = mono("slow passages", 20, QUESTION_C).move_to(slow2.vals[0], aligned_edge=LEFT)
            ok_f = mono("fast passages", 20, CARD_C).move_to(fast2.vals[0], aligned_edge=LEFT)
            self.play(Transform(panel, fixed_panel), Transform(plab, plab2), FadeOut(rule), FadeIn(fixc),
                      FadeOut(wrong), FadeOut(over), FadeOut(empty), FadeOut(surf), FadeOut(newest), run_time=0.8)
            self.play(Transform(fast2.vals[0], ok_f), FadeIn(ok_s), FadeOut(slow2.vals[0]), run_time=0.8)
            by_t = VGroup(serif("found by ticket", 22, CARD_C).next_to(slow2, RIGHT, buff=0.3),
                          serif("found by ticket", 22, CARD_C).next_to(fast2, RIGHT, buff=0.3))
            self.play(FadeIn(by_t), run_time=0.5)
            vo.wait_until("and a test pins it")
            st = stamp("10-08", "Caroline", "fbdeb53").move_to([3.6, 0.0, 0])
            test = VGroup(mono("test_overlapping_tool_calls_keep_their_own_outputs", 20, S.WHITE),
                          mono("src/voice/tests/test_tool_results.py:22", 20, S.GREY)
                          ).arrange(DOWN, buff=0.05).move_to([0, -2.6, 0])
            st.next_to(by_t, RIGHT, buff=0.3).set_y(0)
            if st.get_right()[0] > 6.4:
                st.shift(LEFT * (st.get_right()[0] - 6.4))
            self.play(FadeIn(st, scale=1.3), FadeIn(test, shift=UP * 0.2), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 10 --------------------------------------------------------------- the lighthouse and the spinner
        with self.voiceover(SAY[9]) as vo:
            self.clear(keep=[tr])
            board3 = RoundedRectangle(width=4.6, height=2.0, corner_radius=0.1, stroke_color=S.GREY,
                                      stroke_width=2).set_fill(S.GREY_DARKER, 0.5).move_to([-3.9, -1.3, 0])
            b3l = mono("tool_calls", 20, S.GREY).next_to(board3, UP, buff=0.08).align_to(board3, LEFT)
            rc3 = record_card("<tool-use-id>", [("output", "(none yet)")], width=4.0).move_to(board3)
            bridge = tag_box("process", "server.py", "the bridge", WEB_C, width=2.6, name_size=24).move_to([-3.9, 1.9, 0])
            code3 = mono("src/web/server.py:270-281", 20, S.GREY).next_to(bridge, UP, buff=0.12).align_to(bridge, LEFT)
            page = RoundedRectangle(width=5.0, height=3.6, corner_radius=0.12, stroke_color=S.GREY,
                                    stroke_width=2).move_to([3.7, -0.85, 0])
            page_lab = sans("the page", 20, S.GREY).next_to(page, UP, buff=0.08).align_to(page, LEFT)
            self.play(FadeIn(board3), FadeIn(b3l), FadeIn(rc3), FadeIn(bridge), FadeIn(code3), FadeIn(page),
                      FadeIn(page_lab), run_time=0.8)
            vo.wait_until("sweeps the board")
            src = bridge.frame.get_bottom()
            beam = Polygon(src, src + np.array([-1.0, -2.2, 0]), src + np.array([1.0, -2.2, 0]),
                           stroke_width=0).set_fill(QUESTION_C, 0.22)
            beam.rotate(-50 * DEGREES, about_point=src)
            self.play(FadeIn(beam), run_time=0.3)
            self.play(Rotate(beam, 100 * DEGREES, about_point=src), run_time=1.4)
            self.play(Rotate(beam, -50 * DEGREES, about_point=src), run_time=0.7)
            vo.wait_until("It sees a record")
            self.play(Indicate(rc3.vals[0], color=QUESTION_C), run_time=0.8)
            vo.wait_until("and sends")
            msg = note_card('{"type": "tool", "state": "running"}', size=20).next_to(bridge, DOWN, buff=0.1)
            msg.shift(RIGHT * 1.9 + DOWN * 0.1)
            self.play(FadeOut(beam), FadeIn(msg, scale=0.8), run_time=0.5)
            self.play(msg.animate.move_to([3.0, 1.62, 0]), run_time=0.9)
            vo.wait_until("The page shows")
            sp_ring = Circle(radius=0.15, stroke_color=S.GREY_DARK, stroke_width=3)
            sp_arc = Arc(radius=0.15, angle=PI * 0.6, stroke_color=S.GREY, stroke_width=3.5)
            spin = VGroup(sp_ring, sp_arc).move_to(page.get_center() + UP * 0.35)
            sp_t = serif("Checking program information…", 22, S.GREY).next_to(spin, DOWN, buff=0.2)
            app = mono("src/web/static/app.js:63", 20, S.GREY).next_to(page, DOWN, buff=0.1)
            tr2 = top_tracker(1)
            self.play(Indicate(msg, color=QUESTION_C), FadeIn(spin), FadeIn(sp_t), FadeIn(app), Transform(tr, tr2), run_time=0.7)
            self.play(Rotate(sp_arc, -4 * PI, about_point=spin.get_center()), run_time=max(1.0, vo.remaining() - 0.2),
                      rate_func=linear)
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
