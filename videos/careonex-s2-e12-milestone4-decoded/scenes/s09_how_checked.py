"""S09 · How a submission is checked, and the talk (retrospective, past tense).

0. FreezeClock: 12:00-18:00 work (WHITE), the padlock at 18:00, 18:00-22:00 verify and post (GREY); the hash
   lands on a GREY Canvas card.  1. The final hash, not the badge: a branch, two pointers, 14 GREY "?" rows.
2. Why build must be a required check: build fails -> system skipped -> "skipped = passing" -> merge lights.
3. TalkRibbon: seven segments, 1 3 3 2 2 2 2 minutes, a playhead.  4. Two prerequisite tags.
5. A free error state: two spaces into "Ask in writing", send, the error box.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, MONEY_C, NARRATION, OK_C, chip, clear, ep_chip, mark_bad, mono, sans, serif,
                    source_tag)

SAY = NARRATION["S09"]


def clock_point(center, r, hour):
    """Point on a 12-hour clock face (hour in 0..12, 12 at the top)."""
    a = PI / 2 - TAU * (hour % 12) / 12
    return center + r * np.array([np.cos(a), np.sin(a), 0])


def padlock(color=S.WHITE, s=1.0):
    body = RoundedRectangle(width=0.5, height=0.4, corner_radius=0.06, stroke_color=color, stroke_width=3)
    body.set_fill(color, 0.25)
    shackle = Arc(radius=0.16, start_angle=0, angle=PI, stroke_color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=-0.02)
    return VGroup(body, shackle).scale(s)


def job_box(name, color=S.WHITE, w=2.0, h=0.8):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.12, stroke_color=color, stroke_width=2.5)
    t = mono(name, 24)
    g = VGroup(r, t.move_to(r))
    g.frame, g.label = r, t
    return g


class HowChecked(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- the freeze clock
        with self.voiceover(SAY[0]) as vo:
            head = serif("How a submission is checked", 40).move_to(UP * 3.15)
            self.play(Write(head), run_time=0.9)
            c = np.array([-2.85, -0.2, 0])
            R = 2.1
            face = Circle(radius=R, stroke_color=S.GREY_DARK, stroke_width=3).move_to(c)
            ticks = VGroup(*[Line(clock_point(c, R - 0.15, h), clock_point(c, R, h), stroke_color=S.GREY, stroke_width=2)
                             for h in range(12)])
            nums = VGroup(*[sans(lab, 22, S.GREY).move_to(clock_point(c, R - 0.45, h))
                            for h, lab in ((0, "12"), (3, "3"), (6, "6 pm"), (9, "9"))])
            ten = sans("10", 22, S.GREY).move_to(clock_point(c, R - 0.42, 10))
            date = sans("DEC 1 · ET", 20, S.GREY).move_to(c + UP * 0.6)
            vo.wait_until("Here is the habit")
            self.play(Create(face), FadeIn(ticks), FadeIn(nums), FadeIn(ten), FadeIn(date), run_time=0.9)
            hand = Line(c, clock_point(c, R - 0.35, 0), stroke_color=S.YELLOW, stroke_width=4)
            hub = Dot(c, radius=0.07, color=S.YELLOW)
            self.play(Create(hand), FadeIn(hub), run_time=0.3)
            work = Arc(radius=R + 0.18, start_angle=PI / 2, angle=-PI, arc_center=c, stroke_color=S.WHITE,
                       stroke_width=8)
            w_t = serif("work", 26).move_to(clock_point(c, R + 0.6, 3) + RIGHT * 0.15)
            vo.wait_until("On December first")
            self.play(Create(work), Rotate(hand, angle=-PI, about_point=c), FadeIn(w_t), run_time=1.6,
                      rate_func=linear)
            vo.wait_until("the freeze")
            lock = padlock().move_to(clock_point(c, R + 0.55, 6))
            fz = sans("FREEZE 18:00", 20).next_to(lock, RIGHT, buff=0.15)
            self.play(FadeIn(lock, scale=1.5), FadeIn(fz), run_time=0.5)
            vo.wait_until("After that")
            verify = Arc(radius=R + 0.18, start_angle=-PI / 2, angle=-TAU / 3, arc_center=c, stroke_color=S.GREY,
                         stroke_width=8)
            v_t = serif("verify\nand post", 24, S.GREY).move_to(clock_point(c, R + 0.85, 8.2))
            push = VGroup(sans("git push", 20, S.GREY), )
            push.move_to(c + DOWN * 0.95)
            x = mark_bad(0.3).move_to(push)
            self.play(FadeIn(push), run_time=0.3)
            self.play(Create(x), run_time=0.3)
            vo.wait_until("Then the full")
            self.play(Create(verify), Rotate(hand, angle=-TAU / 3, about_point=c), FadeIn(v_t), run_time=1.3,
                      rate_func=linear)
            canvas = RoundedRectangle(width=5.0, height=2.4, corner_radius=0.14, stroke_color=S.GREY,
                                      stroke_width=2.5).set_fill(S.GREY_DARKER, 0.8).move_to([3.65, 0.2, 0])
            cv_h = sans("CANVAS · MILESTONE 4", 20, S.GREY).move_to(canvas.get_corner(UL) + RIGHT * 0.25 + DOWN * 0.3,
                                                                     aligned_edge=UL)
            fld = RoundedRectangle(width=4.4, height=0.6, corner_radius=0.08, stroke_color=S.GREY_DARK,
                                   stroke_width=2).move_to(canvas.get_center() + DOWN * 0.2)
            fl_l = sans("commit hash (40 characters)", 20, S.GREY).next_to(fld, UP, buff=0.1).align_to(fld, LEFT)
            hsh = mono("<final full hash>", 24, S.WHITE).move_to(fld)
            self.play(FadeIn(canvas), FadeIn(cv_h), FadeIn(fld), FadeIn(fl_l), run_time=0.5)
            tk = Dot(radius=0.08, color=S.WHITE).move_to(clock_point(c, R + 0.18, 10))
            self.play(tk.animate.move_to(fld.get_center()), run_time=0.6)
            self.remove(tk)
            self.play(AddTextLetterByLetter(hsh), run_time=0.8)
            tag = source_tag("notes", "team-tasks/README.md:471").move_to([3.65, -1.6, 0])
            tag.shift(RIGHT * min(0, 6.3 - tag.get_right()[0]))
            self.play(FadeIn(tag), run_time=0.3)
            self.wait(max(0.05, vo.remaining() - 0.2))
        clear(self)

        # 1 ---------------------------------------------------------------- the final hash, not the badge
        with self.voiceover(SAY[1]) as vo:
            vo.wait_until("First")
            t1 = serif("1 · the final hash, not the badge", 34).move_to(UP * 3.1)
            self.play(Write(t1), run_time=0.8)
            xs = [-5.0, -2.8, -0.6, 1.6, 3.8]
            y = 1.55
            line = Line([-5.8, y, 0], [5.0, y, 0], stroke_color=S.GREY, stroke_width=3)
            dots = VGroup(*[Dot([x_, y, 0], radius=0.14, color=S.WHITE) for x_ in xs])
            br = mono("milestone4", 20, S.GREY).next_to(line, LEFT, buff=0.1).shift(UP * 0.35 + RIGHT * 1.0)
            self.play(Create(line), LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.15), FadeIn(br),
                      run_time=0.9)
            vo.wait_until("The badge shows")
            badge = chip("CI badge: latest run", OK_C, size=20, mono_font=False)
            badge.move_to([xs[4], y + 0.95, 0])
            ba = Arrow(badge.get_bottom(), dots[4].get_top(), buff=0.06, color=OK_C, stroke_width=3, tip_length=0.15)
            self.play(FadeIn(badge, shift=DOWN * 0.2), GrowArrow(ba), run_time=0.6)
            vo.wait_until("which may not")
            cv = chip("Canvas: <final hash>", S.GREY, size=20)
            cv.move_to([xs[2], y - 0.95, 0])
            ca = Arrow(cv.get_top(), dots[2].get_bottom(), buff=0.06, color=S.WHITE, stroke_width=3, tip_length=0.15)
            self.play(FadeIn(cv, shift=UP * 0.2), GrowArrow(ca), Indicate(dots[2], color=S.YELLOW), run_time=0.7)
            vo.wait_until("So you look up")
            names = ["lint"] + ["unit"] * 9 + ["coverage", "integration", "build", "system"]
            rows = VGroup()
            for n in names:
                r = RoundedRectangle(width=2.35, height=0.46, corner_radius=0.08, stroke_color=S.GREY,
                                     stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
                lab = mono(n, 20, S.GREY).move_to(r).align_to(r, LEFT).shift(RIGHT * 0.12)
                q = sans("?", 22, S.GREY).move_to(r).align_to(r, RIGHT).shift(LEFT * 0.15)
                rows.add(VGroup(r, lab, q))
            rows.arrange_in_grid(rows=3, cols=5, buff=(0.1, 0.1), flow_order="rd")
            rows.move_to([0, -1.55, 0])
            th = sans("CHECK RUNS ON <FINAL HASH>", 20, S.GREY).next_to(rows, UP, buff=0.15).align_to(rows, LEFT)
            src = VGroup(*[DashedLine(dots[2].get_center(), rows.get_top() + UP * 0.05, stroke_color=S.GREY,
                                      stroke_width=1.5, dash_length=0.08)])
            self.play(FadeIn(th), Create(src), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(r, shift=DOWN * 0.1) for r in rows], lag_ratio=0.05), run_time=1.2)
            vo.wait_until("and expect fourteen")
            exp = serif("expect: 14 green rows", 26, OK_C).move_to([0, -3.15, 0])
            self.play(FadeIn(exp, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.05, vo.remaining() - 0.2))
        clear(self)

        # 2 ---------------------------------------------------------------- build must be required
        with self.voiceover(SAY[2]) as vo:
            t2 = serif("2 · build must be a required check", 34).move_to(UP * 3.1)
            self.play(Write(t2), run_time=0.8)
            b = job_box("build").move_to([-3.6, 1.2, 0])
            sy = job_box("system").move_to([0.4, 1.2, 0])
            vo.wait_until("The system job")
            nd = Arrow(b.get_right(), sy.get_left(), buff=0.1, color=S.GREY, stroke_width=3, tip_length=0.18)
            ndl = sans("needs", 20, S.GREY).next_to(nd, UP, buff=0.08)
            self.play(FadeIn(b), FadeIn(sy), GrowArrow(nd), FadeIn(ndl), run_time=0.7)
            vo.wait_until("If build fails")
            xb = mark_bad(0.32).next_to(b, UP, buff=0.12)
            self.play(b.frame.animate.set_stroke(S.RED).set_fill(S.RED, 0.15), Create(xb), run_time=0.5)
            sk = sans("skipped", 20, S.GREY).next_to(sy, UP, buff=0.12)
            self.play(sy.frame.animate.set_stroke(S.GREY), sy.label.animate.set_opacity(0.5), FadeIn(sk), run_time=0.5)
            vo.wait_until("and GitHub counts")
            req = VGroup(sans("REQUIRED CHECKS", 20, S.GREY), mono("system", 22)).arrange(DOWN, aligned_edge=LEFT,
                                                                                       buff=0.1)
            req.move_to([4.6, 1.2, 0])
            rule = serif("skipped = passing", 28, S.YELLOW).move_to([-1.6, -0.4, 0])
            mb = RoundedRectangle(width=3.0, height=0.8, corner_radius=0.12, stroke_color=S.GREY, stroke_width=2.5)
            mb_t = sans("Merge pull request", 22, S.GREY).move_to(mb)
            merge = VGroup(mb, mb_t).move_to([3.0, -0.4, 0])
            self.play(FadeIn(req), FadeIn(merge), run_time=0.4)
            sk_tok = sk.copy()
            self.play(sk_tok.animate.move_to(req[1].get_center() + DOWN * 0.45), run_time=0.6)
            self.play(Write(rule), run_time=0.6)
            self.play(mb.animate.set_stroke(OK_C).set_fill(OK_C, 0.35), mb_t.animate.set_color(S.WHITE), run_time=0.5)
            vo.wait_until("Without build")
            cap = serif("without build on the required list,\na broken Dockerfile could merge", 28, S.WHITE)
            cap.move_to([-1.0, -2.1, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.6)
            add = mono("+ build", 22, OK_C).next_to(req[1], RIGHT, buff=0.25)
            tag = source_tag("notes", "4-ci-github-actions.md:780-781").move_to([0, -3.2, 0])
            self.play(FadeIn(add, shift=LEFT * 0.2), FadeIn(tag), run_time=0.5)
            self.wait(max(0.05, vo.remaining() - 0.2))
        clear(self)

        # 3 ---------------------------------------------------------------- the talk ribbon
        segs = [("what changed\nsince M3", 1, "S02"), ("architecture,\none call", 3, "S06"), ("live demo", 3, "S01"),
                ("containers\n+ mock", 2, "S02"), ("CI run\npage", 2, "S04"), ("pyramid +\ncoverage", 2, "S04"),
                ("what's\nnext", 2, "S10")]
        x0, total_w, y = -6.3, 12.6, 1.15
        unit = total_w / 15
        with self.voiceover(SAY[3]) as vo:
            t3 = serif("The talk: 7 segments, 15 minutes", 34).move_to(UP * 3.2)
            self.play(Write(t3), run_time=0.8)
            ribbon = VGroup()
            labels = VGroup()
            x = x0
            for i, (lab, m, sc) in enumerate(segs):
                w = m * unit
                r = Rectangle(width=w, height=0.62, stroke_color=S.WHITE, stroke_width=2).set_fill(
                    S.BLUE if i % 2 == 0 else S.TEAL, 0.18)
                r.move_to([x + w / 2, y, 0])
                mn = mono(f"{m}", 22).move_to(r)
                t = serif(lab, 20)
                ch = ep_chip(sc, size=20)
                if i % 2 == 0:
                    grp = VGroup(t, ch).arrange(DOWN, buff=0.08).next_to(r, UP, buff=0.12)
                else:
                    grp = VGroup(ch, t).arrange(DOWN, buff=0.08).next_to(r, DOWN, buff=0.12)
                if grp.get_left()[0] < -6.5:
                    grp.shift(RIGHT * (-6.5 - grp.get_left()[0]))
                ribbon.add(VGroup(r, mn))
                labels.add(grp)
                x += w
            mins = sans("MINUTES", 20, S.GREY).next_to(ribbon, LEFT, buff=0.1)
            head = Triangle(color=S.YELLOW).set_fill(S.YELLOW, 1).scale(0.12).rotate(PI)
            head.move_to([x0, y + 0.45, 0])
            phrases = ["What changed", "Architecture and", "A live demo", "Containers and", "The CI run",
                       "The test pyramid", "And what comes"]
            vo.wait_until("seven segments")
            self.play(LaggedStart(*[FadeIn(r[0]) for r in ribbon], lag_ratio=0.1), run_time=0.8)
            for i, ph in enumerate(phrases):
                vo.wait_until(ph)
                r = ribbon[i][0]
                anims = [FadeIn(ribbon[i][1]), FadeIn(labels[i], shift=(DOWN if i % 2 == 0 else UP) * 0.1),
                         r.animate.set_fill(S.BLUE if i % 2 == 0 else S.TEAL, 0.45)]
                if i == 0:
                    self.add(head)
                self.play(head.animate.move_to([r.get_right()[0], y + 0.45, 0]), *anims, run_time=0.6,
                          rate_func=linear)
            tag = source_tag("notes", "team-tasks/README.md:492-500").move_to([3.4, -0.35, 0])
            tag.shift(RIGHT * (6.3 - tag.get_right()[0]) + DOWN * 0.8)
            self.play(FadeIn(tag), FadeOut(head), run_time=0.3)
            self.wait(max(0.05, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- prerequisites
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(tag), run_time=0.3)
            vo.wait_until("The live demo")
            s3 = ribbon[2][0]
            g_tag = VGroup(serif("real question: just up", 22, MONEY_C), serif("+ SSO login + a few cents of Nova", 22,
                                                                               MONEY_C)).arrange(DOWN, buff=0.06)
            g_bg = RoundedRectangle(width=g_tag.width + 0.3, height=g_tag.height + 0.25, corner_radius=0.1,
                                    stroke_color=MONEY_C, stroke_width=2).set_fill(S.BG, 1)
            gold = VGroup(g_bg, g_tag.move_to(g_bg)).move_to([s3.get_center()[0], -1.0, 0])
            st1 = Line(s3.get_bottom(), gold.get_top(), stroke_color=MONEY_C, stroke_width=2)
            self.play(FadeIn(gold, shift=DOWN * 0.4), Create(st1), run_time=0.6)
            vo.wait_until("And the CI run page")
            s5 = ribbon[4][0]
            p_tag = VGroup(serif("private page: needs a screenshot", 22, S.GREY),
                           mono("(ci-run.png does not exist)", 20, S.GREY)).arrange(DOWN, buff=0.06)
            p_bg = RoundedRectangle(width=p_tag.width + 0.3, height=p_tag.height + 0.25, corner_radius=0.1,
                                    stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 1)
            grey = VGroup(p_bg, p_tag.move_to(p_bg)).move_to([s5.get_center()[0] + 0.3, -1.0, 0])
            if grey.get_right()[0] > 6.4:
                grey.shift(LEFT * (grey.get_right()[0] - 6.4))
            if grey.get_left()[0] < gold.get_right()[0] + 0.2:
                grey.shift(RIGHT * (gold.get_right()[0] + 0.2 - grey.get_left()[0]))
            st2 = Line(s5.get_bottom(), [s5.get_center()[0], grey.get_top()[1], 0], stroke_color=S.GREY, stroke_width=2)
            self.play(FadeIn(grey, shift=DOWN * 0.4), Create(st2), run_time=0.6)
            self.wait(max(0.05, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- a free error state
        with self.voiceover(SAY[5]) as vo:
            free = chip("error state: free", S.GREY, size=20, mono_font=False)
            free.next_to(gold, DOWN, buff=0.12)
            self.play(FadeIn(free, shift=DOWN * 0.2), run_time=0.4)
            box_ = RoundedRectangle(width=3.4, height=0.65, corner_radius=0.1, stroke_color=S.WHITE, stroke_width=2)
            box_.move_to([-4.6, -2.95, 0])
            ask = sans("ASK IN WRITING", 20, S.GREY).next_to(box_, UP, buff=0.08).align_to(box_, LEFT)
            send = RoundedRectangle(width=1.1, height=0.65, corner_radius=0.1, stroke_color=CODE_C,
                                    stroke_width=2).set_fill(CODE_C, 0.2).next_to(box_, RIGHT, buff=0.15)
            send_t = sans("Send", 22).move_to(send)
            vo.wait_until("type two spaces")
            self.play(FadeIn(box_), FadeIn(ask), FadeIn(send), FadeIn(send_t), run_time=0.5)
            cur = Line(UP * 0.2, DOWN * 0.2, stroke_color=S.WHITE, stroke_width=2).move_to(box_.get_left() + RIGHT * 0.25)
            spaces = VGroup(*[Rectangle(width=0.14, height=0.06, stroke_width=0).set_fill(S.GREY, 0.8)
                              for _ in range(2)]).arrange(RIGHT, buff=0.05)
            spaces.move_to(box_.get_left() + RIGHT * 0.32 + DOWN * 0.18)
            sp_l = sans("2 spaces", 20, S.GREY).move_to(box_.get_center() + RIGHT * 0.5)
            self.add(cur)
            self.play(FadeIn(spaces[0]), cur.animate.shift(RIGHT * 0.19), run_time=0.3)
            self.play(FadeIn(spaces[1]), cur.animate.shift(RIGHT * 0.19), FadeIn(sp_l), run_time=0.3)
            vo.wait_until("and press send")
            self.play(Indicate(VGroup(send, send_t), color=S.YELLOW), run_time=0.5)
            vo.wait_until("The page sends nothing")
            nothing = sans("nothing sent", 20, S.GREY).next_to(send, UP, buff=0.12)
            self.play(FadeIn(nothing), run_time=0.3)
            err_t = serif("Type a question of 2 to 1000 characters.", 22, S.RED)
            err_bg = RoundedRectangle(width=err_t.width + 0.4, height=err_t.height + 0.35, corner_radius=0.1,
                                      stroke_color=S.RED, stroke_width=2).set_fill(S.RED, 0.12)
            err = VGroup(err_bg, err_t.move_to(err_bg)).next_to(send, RIGHT, buff=0.35)
            if err.get_right()[0] > 6.4:
                err.shift(LEFT * (err.get_right()[0] - 6.4))
            vo.wait_until("Type a question")
            self.play(FadeIn(err, shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("A system test")
            tag = source_tag("code", "test_user_flows.py:113-121").move_to([0, -2.2, 0])
            tag.shift(RIGHT * (6.3 - tag.get_right()[0]))
            self.play(FadeIn(tag), run_time=0.4)
            self.wait(max(0.05, vo.remaining() - 0.2))
        self.wait(0.8)
        clear(self)
