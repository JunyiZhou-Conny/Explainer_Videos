"""S10 · When things fail (V-E4d, AllRoadsToUnverified).

1. One WHITE sign "I could not verify that right now"; a struck-out "figure from memory".
2. Six roads light one by one, each with its RED placard (scratch §7, MEASURED); a token runs each road to the sign.
3. The _UNVERIFIED_GUIDANCE sticky note (retrieval.py:23-27) clipped to the sign; the page's two messages.
4. Quick check q8: 200 with zero passages -> same guidance.
5. A seventh dotted PURPLE road stops short (INFERRED, not run); the spinner stays on "running".
6-8. The throttle story: Bedrock ThrottlingException with an ARN -> server log only (behind the wall) ->
   fixed 502 -> voice tool "Bad Gateway" -> Nova "could not verify"; the call stays up. Card: fixed text, mask the log.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ERR_502, ERR_C, FAILURES, GUESS, LINE_C, NARRATION, NOTE_C, NOVA_C, QUESTION_C,
                    UNVERIFIED_SIGN, WEB_C, answer_card, chip, corner_label, double_line, guidance_note, inferred,
                    measured, mono, quick_check, sans, serif, source_tag, tag_box, token, TRACKER_STOPS)

SAY = NARRATION["S10"]

def tracker(active=None, stops=None):
    """The episode tracker in tight serif chips (labels >= 20 pt), inside the safe area (as in S06)."""
    chips = []
    for i, name in enumerate(stops or TRACKER_STOPS):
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


ROAD_LINES = [  # placard text, split so every line fits at 20 pt
    ["knowledge base unavailable"],
    ["retrieve failed: <urlopen error [Errno 111]", "Connection refused>"],
    ["retrieve failed: timed out"],
    ["retrieve failed: HTTP Error 401: Unauthorized"],
    ["retrieve failed: HTTP Error 502: Bad Gateway"],
    ["no verified passages found"],
]
ROAD_LABELS = ["no retrieve address configured", "retrieve not running: connection refused",
               "too slow: 12 s timeout", "wrong key: 401", "AWS refusing: 502", "nothing found: 200, zero passages"]


def sign(width=3.0, height=2.0, size=28):
    """The WHITE road sign: dark text on a WHITE board, on a post."""
    t = VGroup(serif("I could not verify", size, S.BG), serif("that right now", size, S.BG)).arrange(DOWN, buff=0.1)
    width = max(width, t.width + 0.5)
    board = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_width=0).set_fill(NOTE_C, 0.97)
    t.move_to(board)
    post = Rectangle(width=0.16, height=0.7, stroke_width=0).set_fill(S.GREY, 1).next_to(board, DOWN, buff=0)
    g = VGroup(post, board, t)
    g.board, g.text = board, t
    return g


def placard(lines, size=20):
    rows = VGroup(*[mono(s, size, S.WHITE) for s in lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    bg = RoundedRectangle(width=rows.width + 0.3, height=rows.height + 0.2, corner_radius=0.06,
                          stroke_color=ERR_C, stroke_width=2).set_fill(ERR_C, 0.22)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg = bg
    return g


def wrap_panel(lines, size=22, color=S.WHITE, width=5.4, border=S.GREY_DARK, header=None):
    rows = VGroup(*[serif(s, size, color) if s.strip() else Rectangle(width=0.1, height=0.12, stroke_width=0, fill_opacity=0)
                    for s in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    parts = [rows]
    if header:
        parts.insert(0, sans(header, 20, S.GREY))
    inner = VGroup(*parts).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    width = max(width, inner.width + 0.4)
    bg = RoundedRectangle(width=width, height=inner.height + 0.4, corner_radius=0.1, stroke_color=border,
                          stroke_width=2).set_fill(S.BG, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.bg, g.rows = bg, rows
    return g


class AllRoadsToUnverified(VoiceScene):
    def clear(self, keep=(), run_time: float = 0.6):
        old = [m for m in self.mobjects if m not in keep]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=run_time)

    def construct(self):
        tr = tracker(6)

        # 1 ---------------------------------------------------------------- the one sign
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(tr), run_time=0.5)
            sg = sign().move_to([0, 0.5, 0])
            self.play(FadeIn(sg, shift=UP * 0.3), run_time=0.8)
            vo.wait_until("Six common failures")
            six = serif("six common failures, one sentence", 24, S.GREY).next_to(sg, DOWN, buff=0.35)
            self.play(FadeIn(six), run_time=0.5)
            vo.wait_until("Never a figure")
            fig = chip("a figure from memory: $2,982?", ERR_C, size=22, mono_font=False, fill=0.1)
            fig.next_to(six, DOWN, buff=0.35)
            x = Line(fig.get_left(), fig.get_right(), color=ERR_C, stroke_width=5)
            self.play(FadeIn(fig), run_time=0.4)
            self.play(Create(x), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 2 ---------------------------------------------------------------- six roads
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(six), FadeOut(fig), FadeOut(x),
                      sg.animate.move_to([4.82, -0.2, 0]), run_time=0.8)
            rows = []
            for lab, lines in zip(ROAD_LABELS, ROAD_LINES):
                l = serif(lab, 20, S.GREY)
                p = placard(lines)
                r = VGroup(l, p).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
                rows.append(r)
            col = VGroup(*rows).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            col.move_to([-2.4, -0.25, 0]).align_to([-6.5, 0, 0], LEFT)
            target = sg.board.get_left() + LEFT * 0.05
            roads = []
            x0 = max(r[1].get_right()[0] for r in rows) + 0.15
            for i, r in enumerate(rows):
                y = r[1].get_y()
                end = target + UP * (0.55 - 0.22 * i)
                stub = Line(r[1].get_right() + RIGHT * 0.05, [x0, y, 0], color=ERR_C, stroke_width=3)
                arr = Arrow([x0, y, 0], end, buff=0, color=ERR_C, stroke_width=3, tip_length=0.16,
                            max_tip_length_to_length_ratio=0.2)
                road = VGroup(stub, arr)
                roads.append(road)
            anchors = ["No retrieve address", "Retrieve not running", "Too slow", "A wrong key", "AWS refusing",
                       "Or simply nothing found"]
            tag = measured("scratch §7").move_to([4.9, -3.0, 0])
            for i, (r, rd, a) in enumerate(zip(rows, roads, anchors)):
                vo.wait_until(a)
                dot = token(ERR_C).move_to(rd[0].get_start())
                self.play(FadeIn(r, shift=RIGHT * 0.2), Create(rd[0]), GrowArrow(rd[1]), run_time=0.6)
                path = VMobject().set_points_as_corners([rd[0].get_start(), rd[1].get_start(), rd[1].get_end()])
                self.play(MoveAlongPath(dot, path), run_time=0.6, rate_func=linear)
                self.play(FadeOut(dot), Indicate(sg.board, color=NOTE_C, scale_factor=1.04), run_time=0.3)
                if i == 0:
                    self.play(FadeIn(tag), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 3 ---------------------------------------------------------------- the guidance and the page
        with self.voiceover(SAY[2]) as vo:
            self.play(*[FadeOut(m) for m in [*rows, *roads, tag]], sg.animate.scale(0.85).move_to([3.9, 1.55, 0]),
                      run_time=0.8)
            vo.wait_until("but the model gets")
            note = guidance_note(["Tell the caller you could not verify that",
                                  "information right now.",
                                  "Do not state figures, coverage or",
                                  "eligibility from memory.",
                                  "Do not say anyone will follow up",
                                  "unless save_intake succeeds."], size=22, width=5.4)
            note.move_to([3.9, -1.3, 0])
            clip = RoundedRectangle(width=0.5, height=0.22, corner_radius=0.05, stroke_width=0).set_fill(S.GREY, 1)
            clip.move_to(note.bg.get_top())
            ref = mono("retrieval.py:23-27", 20, S.GREY).next_to(note, DOWN, buff=0.12)
            self.play(FadeIn(note, shift=UP * 0.4), FadeIn(clip), FadeIn(ref), run_time=0.9)
            vo.wait_until("say you could not")
            self.play(Indicate(note.rows[0], color=QUESTION_C, scale_factor=1.03), run_time=0.6)
            vo.wait_until("don't fill the gap")
            self.play(Indicate(VGroup(note.rows[2], note.rows[3]), color=QUESTION_C, scale_factor=1.03), run_time=0.6)
            vo.wait_until("and don't promise")
            self.play(Indicate(VGroup(note.rows[4], note.rows[5]), color=QUESTION_C, scale_factor=1.03), run_time=0.6)
            vo.wait_until("The page says")
            page = wrap_panel(["The knowledge search could not",
                               "be reached, so CareOneX could",
                               "not check this.",
                               "Nothing here is verified.",
                               " ",
                               "No supporting passages were",
                               "found for this question."], size=22, width=7.2, header="the page · sources panel")
            page.move_to([-2.9, 0.0, 0])
            pref = mono("app.js:109-111", 20, S.GREY).next_to(page, DOWN, buff=0.12)
            self.play(FadeIn(page, shift=RIGHT * 0.3), FadeIn(pref), run_time=0.8)
            self.play(Indicate(page.rows[3], color=QUESTION_C, scale_factor=1.04), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 4 ---------------------------------------------------------------- quick check q8
        with self.voiceover(SAY[3]) as vo:
            self.clear(keep=[tr])
            qc = quick_check("200 with zero passages: can Nova answer from memory?", width=11.2)
            qc.move_to([0, 2.0, 0])
            self.play(FadeIn(qc, scale=1.05), run_time=0.6)
            env = note_like('200 {"passages": []}').move_to([-3.6, -0.3, 0])
            pl = placard(["no verified passages found"]).move_to([1.2, -0.3, 0])
            sg2 = sign(width=2.6, height=1.5, size=24).move_to([5.0, -0.5, 0])
            a1 = Arrow(env.get_right(), pl.get_left(), buff=0.1, color=S.GREY, stroke_width=3, tip_length=0.16)
            a2 = Arrow(pl.get_right(), sg2.board.get_left(), buff=0.1, color=ERR_C, stroke_width=3, tip_length=0.16)
            self.play(FadeIn(env), run_time=0.5)
            self.play(GrowArrow(a1), FadeIn(pl), run_time=0.6)
            self.play(GrowArrow(a2), FadeIn(sg2), run_time=0.6)
            vo.wait_until("No.")
            ans = answer_card("No: the same could-not-verify guidance.", width=8.0, size=26).move_to([0, -2.4, 0])
            self.play(FadeIn(ans, scale=1.05), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 5 ---------------------------------------------------------------- the seventh road (INFERRED)
        with self.voiceover(SAY[4]) as vo:
            self.clear(keep=[tr])
            sg3 = sign(width=2.8, height=1.7, size=26).move_to([4.9, 0.9, 0])
            tgt = sg3.board.get_left() + LEFT * 0.05
            stubs = VGroup(*[Arrow([-6.2, 2.4 - 0.45 * i, 0], tgt + UP * (0.4 - 0.16 * i), buff=0, color=ERR_C,
                                   stroke_width=2, tip_length=0.12, stroke_opacity=0.45) for i in range(6)])
            for s_ in stubs:
                s_.tip.set_fill(opacity=0.45).set_stroke(opacity=0.45)
            six_l = serif("the six common roads", 20, S.GREY).move_to([-4.6, 2.85, 0])
            self.play(FadeIn(sg3), LaggedStart(*[GrowArrow(s_) for s_ in stubs], lag_ratio=0.1), FadeIn(six_l),
                      run_time=1.2)
            vo.wait_until("If the connection drops")
            p7 = DashedVMobject(Line([-6.2, -0.4, 0], [1.6, -0.4, 0], color=GUESS, stroke_width=4), num_dashes=28)
            dot = token(GUESS).move_to([-6.2, -0.4, 0])
            self.play(Create(p7), run_time=1.0)
            self.play(MoveAlongPath(dot, Line([-6.2, -0.4, 0], [1.6, -0.4, 0])), run_time=1.0, rate_func=linear)
            stop = VGroup(Line(UP * 0.18 + LEFT * 0.18, DOWN * 0.18 + RIGHT * 0.18, color=GUESS, stroke_width=5),
                          Line(UP * 0.18 + RIGHT * 0.18, DOWN * 0.18 + LEFT * 0.18, color=GUESS, stroke_width=5))
            stop.move_to([1.9, -0.4, 0])
            self.play(FadeIn(stop, scale=1.4), FadeOut(dot), run_time=0.4)
            lab7 = VGroup(serif("connection dropped mid-answer", 22, GUESS),
                          serif("not caught · no tool result sent", 22, GUESS)).arrange(DOWN, buff=0.06,
                                                                                        aligned_edge=LEFT)
            lab7.next_to([-6.2, -0.4, 0], DOWN, buff=0.2, aligned_edge=LEFT).align_to([-6.2, 0, 0], LEFT)
            self.play(FadeIn(lab7), run_time=0.5)
            vo.wait_until("No tool result")
            spin_c = Arc(radius=0.25, start_angle=0, angle=TAU * 0.75, color=S.GREY, stroke_width=4)
            spin = VGroup(spin_c, sans("running", 22, S.GREY)).arrange(RIGHT, buff=0.2)
            pg = RoundedRectangle(width=spin.width + 0.6, height=1.0, corner_radius=0.1, stroke_color=S.GREY_DARK,
                                  stroke_width=2).set_fill(S.BG, 0.9)
            pgl = sans("the page", 20, S.GREY).next_to(pg, UP, buff=0.08).align_to(pg, LEFT)
            spin.move_to(pg)
            page = VGroup(pg, spin, pgl).move_to([4.6, -1.4, 0])
            self.play(FadeIn(page), run_time=0.5)
            self.play(Rotate(spin_c, -TAU * 2, about_point=spin_c.get_arc_center()), run_time=2.0, rate_func=linear)
            vo.wait_until("We read that")
            why = VGroup(mono("retrieval.py:107 catches only", 20, S.GREY),
                         mono("URLError · TimeoutError · JSONDecodeError", 20, S.WHITE)).arrange(DOWN, buff=0.06,
                                                                                               aligned_edge=LEFT)
            why.move_to([-2.6, -2.45, 0]).align_to([-6.2, 0, 0], LEFT)
            itag = inferred("read in code, not run").move_to([3.8, -3.05, 0])
            self.play(FadeIn(why), FadeIn(itag), Rotate(spin_c, -TAU, about_point=spin_c.get_arc_center()),
                      run_time=1.0)
            self.play(Rotate(spin_c, -TAU * 2, about_point=spin_c.get_arc_center()),
                      run_time=max(0.5, vo.remaining() - 0.1), rate_func=linear)

        # 6 ---------------------------------------------------------------- throttle: Bedrock + ARN
        with self.voiceover(SAY[5]) as vo:
            self.clear(keep=[tr])
            bed = tag_box("aws", "Bedrock KB", None, NOVA_C, width=2.4, fill=0.08, name_size=24).move_to([-5.2, 2.2, 0])
            ret = tag_box("container", "retrieve", None, WEB_C, width=2.4, fill=0.08, name_size=24).move_to([-1.6, 2.2, 0])
            vt = tag_box("library", "voice tool", None, WEB_C, width=2.4, fill=0.08, name_size=24).move_to([1.9, 2.2, 0])
            nova = tag_box("aws", "Nova", None, NOVA_C, width=2.0, fill=0.08, name_size=24).move_to([5.3, 2.2, 0])
            self.play(FadeIn(bed), run_time=0.5)
            vo.wait_until("too many requests")
            exc = placard(["ThrottlingException:", "too many requests …",
                           "arn:aws:…:<TEAM_ACCOUNT_ID>:…"]).move_to([-3.9, 0.35, 0])
            a0 = Arrow(bed.frame.get_bottom(), exc.get_top() + LEFT * 0.9, buff=0.08, color=ERR_C, stroke_width=3,
                       tip_length=0.16)
            self.play(GrowArrow(a0), FadeIn(exc, shift=DOWN * 0.2), run_time=0.8)
            vo.wait_until("an ARN")
            arn_line = exc[1][2]
            self.play(Circumscribe(arn_line, color=QUESTION_C), run_time=0.9)
            arn = VGroup(chip("ARN", NOVA_C, size=22, fill=0.15),
                         VGroup(serif("AWS's full address for a resource;", 22),
                                serif("contains the 12-digit account number", 22)).arrange(DOWN, buff=0.06,
                                                                                         aligned_edge=LEFT))
            arn.arrange(RIGHT, buff=0.25).move_to([0, -2.6, 0])
            self.play(FadeIn(arn, shift=UP * 0.2), run_time=0.6)
            vo.wait_until("our twelve digit")
            self.play(Indicate(arn[1][1], color=QUESTION_C, scale_factor=1.03), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 7 ---------------------------------------------------------------- the wall, the 502, the call stays up
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(arn), FadeOut(a0), FadeIn(ret), run_time=0.5)
            a1 = Arrow(bed.frame.get_right(), ret.frame.get_left(), buff=0.08, color=ERR_C, stroke_width=3,
                       tip_length=0.16)
            self.play(GrowArrow(a1), exc.animate.move_to([-3.6, -1.2, 0]), run_time=0.9)
            logbox = RoundedRectangle(width=5.2, height=2.3, corner_radius=0.1, stroke_color=S.GREY_DARK,
                                      stroke_width=2).set_fill(S.GREY_DARKER, 0.9).move_to([-3.6, -1.45, 0])
            logl = sans("retrieve's server log", 20, S.GREY).next_to(logbox, UP, buff=0.06).align_to(logbox, LEFT)
            wall = Rectangle(width=0.22, height=3.2, stroke_width=0).set_fill(S.GREY, 0.9).move_to([-0.55, -1.25, 0])
            bricks = VGroup(*[Line(wall.get_left() + UP * (1.5 - 0.4 * k), wall.get_right() + UP * (1.5 - 0.4 * k),
                                   color=S.BG, stroke_width=2) for k in range(8)])
            wl = VGroup(sans("server log", 20, S.GREY), sans("only", 20, S.GREY)).arrange(DOWN, buff=0.04)
            wl.next_to(wall, DOWN, buff=0.08)
            exc.set_z_index(3)
            self.play(FadeIn(logbox), FadeIn(logl), exc.animate.move_to(logbox), run_time=0.7)
            self.play(FadeIn(wall), FadeIn(bricks), FadeIn(wl), run_time=0.6)
            mtag = measured().next_to(logbox, DOWN, buff=0.12).align_to(logbox, LEFT)
            self.play(FadeIn(mtag), run_time=0.3)
            vo.wait_until("The caller gets")
            fixed = note_like('502 {"error":"upstream_unavailable",',
                              '     "message":"The knowledge base',
                              '                search failed."}')
            fixed.move_to([1.6, 0.85, 0]).align_to([-0.2, 0, 0], LEFT)
            self.play(FadeIn(vt), run_time=0.4)
            a2 = Arrow(ret.frame.get_right(), vt.frame.get_left(), buff=0.08, color=LINE_C, stroke_width=3,
                       tip_length=0.16)
            self.play(GrowArrow(a2), FadeIn(fixed, shift=RIGHT * 0.3), run_time=0.8)
            vo.wait_until("The voice tool reports")
            bad = placard(["retrieve failed:", "HTTP Error 502: Bad Gateway"])
            bad.move_to([3.2, -0.4, 0]).align_to([-0.2, 0, 0], LEFT)
            self.play(FadeIn(bad, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("Nova says")
            self.play(FadeIn(nova), run_time=0.4)
            a3 = Arrow(vt.frame.get_right(), nova.frame.get_left(), buff=0.08, color=LINE_C, stroke_width=3,
                       tip_length=0.16)
            say = chip(UNVERIFIED_SIGN + " …", NOTE_C, size=22, mono_font=False, fill=0.08)
            say.move_to([3.3, -1.45, 0]).align_to([-0.2, 0, 0], LEFT)
            self.play(GrowArrow(a3), FadeIn(say, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("And the call")
            dl = double_line([0.0, -2.3, 0], [6.4, -2.3, 0])
            cl = serif("the call stays up", 22, LINE_C).next_to(dl, DOWN, buff=0.1)
            self.play(Create(dl), FadeIn(cl), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 8 ---------------------------------------------------------------- fixed text; mask the log
        with self.voiceover(SAY[7]) as vo:
            keep = [tr, logbox, logl, exc, wall, bricks, wl]
            self.clear(keep=keep)
            card = VGroup(serif("fixed error text:", 26, QUESTION_C),
                          serif("AWS's words stay behind the wall", 26)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            card.move_to([3.2, 1.2, 0])
            self.play(FadeIn(card, shift=LEFT * 0.2), run_time=0.7)
            vo.wait_until("But it also means")
            arn_line = exc[1][2]
            mask = Rectangle(width=arn_line.width + 0.1, height=arn_line.height + 0.12, stroke_width=0)
            mask.set_fill(S.GREY, 1).move_to(arn_line).set_z_index(4)
            ml = sans("masked", 20, S.BG).move_to(mask).set_z_index(5)
            card2 = VGroup(serif("mask the server log", 26, ERR_C),
                           serif("before sharing", 26, ERR_C)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            card2.move_to([3.2, -1.0, 0]).align_to(card, LEFT)
            self.play(FadeIn(mask), FadeIn(ml), FadeIn(card2, shift=LEFT * 0.2), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.6))
        self.clear(run_time=0.6)


def note_like(*lines, size=20):
    """A WHITE JSON note with one or more monospace lines."""
    rows = VGroup(*[mono(s, size, S.WHITE) for s in lines]).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    bg = RoundedRectangle(width=rows.width + 0.3, height=rows.height + 0.24, corner_radius=0.08,
                          stroke_color=NOTE_C, stroke_width=1.8).set_fill(S.BG, 0.95)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg = bg
    return g
