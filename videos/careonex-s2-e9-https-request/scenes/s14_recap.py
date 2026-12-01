"""S14 · Recap: one request, three hats, one key (RecapAndTest).

1. The request replayed fast along one row of season names: web → phone book → door list A (443) → receptionist
   (the sealed envelope opens) → clipboard → door list B (8080) → key reader. The three hats hover over the moments
   they act; the key glyph travels its two lanes (with the request from the laptop; from the locker at start-up).
2. The hook's two question cards return with their answers.
3. "If the TF asks" card, two answers in E9's words (TEAM NOTES, SEASON2 "Ten likely TF questions" 5 and 7).
4. Chip: the README lines still advertising the deleted URL are an M4 fix today.
5. "Test yourself": eight questions (BRIEF "Recap"); a pause.
6. Milestone ribbon 11-11 built · 11-12 key · 11-26 deleted · 12-01 M4 due (laptop only) · M5 rebuild; next: E10.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CONT_C, ERR_C, HAT_C, KEY_C, NARRATION, OK_C, PORT_C, QUESTION_C, answer_card,
                    chip, envelope, evidence_tag, hat, key_glyph, locker, mono, padlock, sans, serif, stamp)

SAY = NARRATION["S14"]


def station(name: str, sub: str | None, color: str, width: float = 1.74) -> VGroup:
    rows = [sans(name, 20, S.WHITE)]
    if sub:
        rows.append(mono(sub, 20, color))
    inner = VGroup(*rows).arrange(DOWN, buff=0.06)
    if inner.width > width - 0.14:
        inner.scale_to_fit_width(width - 0.14)
    fr = RoundedRectangle(width=width, height=1.0, corner_radius=0.1, stroke_color=color,
                          stroke_width=2.5).set_fill(color, 0.08)
    inner.move_to(fr)
    g = VGroup(fr, inner)
    g.frame = fr
    return g


def secrets_box() -> VGroup:
    """Secrets Manager's locker (ORANGE box + WHITE padlock), labels at 20 pt. .box"""
    box = RoundedRectangle(width=2.6, height=1.0, corner_radius=0.08, stroke_color=AWS_BOX_C,
                           stroke_width=3).set_fill(AWS_BOX_C, 0.08)
    lk = padlock(size=0.36).move_to(box.get_center() + LEFT * 0.85)
    lab = VGroup(sans("Secrets", 20, AWS_BOX_C), sans("Manager", 20, AWS_BOX_C)).arrange(DOWN, buff=0.04)
    lab.next_to(lk, RIGHT, buff=0.25)
    g = VGroup(box, lk, lab)
    g.box = box
    return g


def card(lines, head: str, color: str, width: float = 11.6, size: float = 24, head_size: float = 22) -> VGroup:
    """A framed card; `lines` items are strings or lists of strings (a block of lines kept together)."""
    h = sans(head, head_size, color)
    blocks = []
    for t in lines:
        if isinstance(t, str):
            blocks.append(serif(t, size))
        else:
            blocks.append(VGroup(*[serif(x, size) for x in t]).arrange(DOWN, buff=0.12, aligned_edge=LEFT))
    body = VGroup(*blocks).arrange(DOWN, buff=0.22 if all(isinstance(t, str) for t in lines) else 0.4,
                                   aligned_edge=LEFT)
    inner = VGroup(h, body).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
    if inner.width > width - 0.6:
        inner.scale_to_fit_width(width - 0.6)
    fr = RoundedRectangle(width=inner.width + 0.6, height=inner.height + 0.5, corner_radius=0.14,
                          stroke_color=color, stroke_width=2.5).set_fill(S.BG, 0.96)
    inner.move_to(fr)
    g = VGroup(fr, inner)
    g.frame, g.head, g.body = fr, h, body
    return g


class RecapAndTest(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the whole trip, fast
        with self.voiceover(SAY[0]) as vo:
            top = chip("recap", S.GREY, size=20, mono_font=False, fill=0.06).move_to([0, 3.2, 0])
            specs = [("web", "laptop", CONT_C), ("phone book", "DNS", AWS_BOX_C), ("door list A", "443", PORT_C),
                     ("receptionist", "ALB", AWS_BOX_C), ("clipboard", "targets", AWS_BOX_C),
                     ("door list B", "8080", PORT_C), ("key reader", "our Python", S.WHITE)]
            xs = [-5.55 + i * 1.85 for i in range(7)]
            y0 = 0.6
            sts = VGroup(*[station(n, s, c).move_to([x, y0, 0]) for x, (n, s, c) in zip(xs, specs)])
            road = Line([xs[0], y0 - 0.85, 0], [xs[-1], y0 - 0.85, 0], color=S.GREY_DARK, stroke_width=3)
            self.play(FadeIn(top), LaggedStart(*[FadeIn(s, shift=UP * 0.1) for s in sts], lag_ratio=0.08),
                      Create(road), run_time=1.0)
            # the sealed envelope with the key inside rides the road
            env = envelope(0.6, 0.38, sealed=True).move_to([xs[0], y0 - 0.85, 0])
            rider = key_glyph(0.3, dots=False).next_to(env, DOWN, buff=0.05)
            pack = VGroup(env, rider)
            self.play(FadeIn(pack, scale=0.6), run_time=0.3)

            anchors = ["A name in the phone book", "Door list A", "The sealed envelope", "The clipboard",
                       "Door list B", "And the key reader"]
            targets = [1, 2, 3, 4, 5, 6]
            lanes = None
            for a, ti in zip(anchors, targets):
                vo.wait_until(a)
                self.play(pack.animate.move_to([xs[ti], y0 - 0.85 - 0.1, 0]),
                          sts[ti].frame.animate.set_fill(sts[ti].frame.get_stroke_color(), 0.3), run_time=0.5)
                if ti == 3:      # the seal opens at the receptionist
                    self.play(env.lock.animate.shift(UP * 0.5).set_opacity(0), run_time=0.4)
                    hat_i = VGroup(hat(None, size=0.6), sans("infrastructure hat", 20, HAT_C)).arrange(DOWN,
                                                                                                    buff=0.06)
                    hat_i.move_to([(xs[3] + xs[4]) / 2, 2.05, 0])
                    self.play(FadeIn(hat_i, shift=DOWN * 0.2), run_time=0.4)
                if ti == 6:
                    ok = sts[6].frame.copy().set_fill(opacity=0).set_stroke(OK_C, 5)
                    self.play(rider.animate.move_to(sts[6].get_bottom() + DOWN * 0.3 + LEFT * 0.45), FadeOut(env),
                              Create(ok), run_time=0.5)
                    # the other lane: the execution hat brings the key from the locker at start-up
                    lk = secrets_box().move_to([xs[5] - 0.3, -2.0, 0])
                    hat_e = VGroup(hat(None, size=0.6), sans("execution hat", 20, HAT_C)).arrange(DOWN, buff=0.06)
                    hat_e.next_to(lk, LEFT, buff=0.35)
                    hat_t = VGroup(hat(None, size=0.6), sans("task hat", 20, HAT_C)).arrange(DOWN, buff=0.06)
                    hat_t.move_to([xs[6] - 0.1, 2.05, 0])
                    self.play(FadeIn(lk), FadeIn(hat_e, shift=DOWN * 0.2), FadeIn(hat_t, shift=DOWN * 0.2),
                              run_time=0.6)
                    k2 = key_glyph(0.3, dots=False).move_to(lk.box.get_right() + RIGHT * 0.1)
                    lane = DashedLine(k2.get_center(), sts[6].get_bottom() + DOWN * 0.3 + RIGHT * 0.45,
                                      dash_length=0.1, color=KEY_C, stroke_width=2)
                    path = Line(lane.get_start(), lane.get_end())
                    self.play(Create(lane), MoveAlongPath(k2, path), run_time=0.9)
                    lanes = VGroup(ok, lk, hat_e, hat_t, k2, lane)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(sts, road, rider, hat_i, lanes)), run_time=0.6)

        # 2 ---------------------------------------------------------------- the hook's two questions, answered
        with self.voiceover(SAY[1]) as vo:
            q1 = VGroup(mono("1", 28, QUESTION_C), serif("Same address, three answers. Who said no?", 28)) \
                .arrange(RIGHT, buff=0.3)
            q2 = VGroup(mono("2", 28, QUESTION_C), serif("How did a password reach a computer nobody logged into?",
                                                         28)).arrange(RIGHT, buff=0.3)
            qs = VGroup(q1, q2).arrange(DOWN, buff=1.75, aligned_edge=LEFT).move_to([0, 0.75, 0])
            if qs.width > 12.2:
                qs.scale_to_fit_width(12.2)
            self.play(FadeIn(q1, shift=RIGHT * 0.2), FadeIn(q2, shift=RIGHT * 0.2), run_time=0.7)
            vo.wait_until("Not anyone in AWS")
            a1 = answer_card("Not AWS: require_api_key, seven lines of our Python", width=10.5, size=26)
            a1.next_to(q1, DOWN, buff=0.2).align_to(q1, LEFT).shift(RIGHT * 0.5)
            self.play(FadeIn(a1, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("behind a receptionist")
            sub1 = serif("behind a receptionist who lets everyone in, and a door list that admits only her", 22,
                         S.GREY).next_to(a1, DOWN, buff=0.12).align_to(a1, LEFT)
            if sub1.width > 11.5:
                sub1.scale_to_fit_width(11.5)
            self.play(FadeIn(sub1), run_time=0.5)
            vo.wait_until("And the key reached")
            a2 = answer_card("The execution hat redeemed a ticket at start-up", width=10.5, size=26)
            a2.next_to(q2, DOWN, buff=0.2).align_to(q2, LEFT).shift(RIGHT * 0.5)
            self.play(FadeIn(a2, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("never because")
            sub2 = serif("never typed by anyone", 22, S.GREY).next_to(a2, DOWN, buff=0.12).align_to(a2, LEFT)
            self.play(FadeIn(sub2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(qs, a1, a2, sub1, sub2)), run_time=0.6)

        # 3 ---------------------------------------------------------------- if the TF asks
        with self.voiceover(SAY[2]) as vo:
            tf = card([["Strangers: the load balancer lets everyone in;",
                        "our key check at /retrieve stops them;",
                        "the key came from Secrets Manager at task start."],
                       ["Cloud deployment: one ECS Express task behind an ALB",
                        "in M3, deleted 11-26, recreated in M5."]], "IF THE TF ASKS", QUESTION_C, size=24,
                      width=12.4, head_size=24)
            tf.move_to([0, 0.5, 0])
            src = VGroup(evidence_tag("notes"), serif("season plan · TF questions 5 and 7", 20, S.GREY)) \
                .arrange(RIGHT, buff=0.15).next_to(tf, DOWN, buff=0.2)
            self.play(Create(tf.frame), FadeIn(tf.head), FadeIn(src), run_time=0.6)
            self.remove(tf.body)
            vo.wait_until("the load balancer lets")
            self.play(FadeIn(tf.body[0], shift=RIGHT * 0.1), run_time=0.7)
            vo.wait_until("If they ask where")
            self.play(FadeIn(tf.body[1], shift=RIGHT * 0.1), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 4 ---------------------------------------------------------------- the README fix for tonight
        with self.voiceover(SAY[3]) as vo:
            fix = chip("the README lines still advertising the deleted URL: an M4 fix today, not only M5", ERR_C,
                       size=22, mono_font=False, fill=0.1)
            if fix.width > 12.4:
                fix.scale_to_fit_width(12.4)
            fix.move_to([0, -2.6, 0])
            self.play(FadeOut(src), FadeIn(fix, shift=UP * 0.15), run_time=0.6)
            self.play(Indicate(fix, color=ERR_C, scale_factor=1.04), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(tf, fix)), run_time=0.6)

        # 5 ---------------------------------------------------------------- test yourself
        with self.voiceover(SAY[4]) as vo:
            qs8 = ["1 · Order the hops a request meets, and nickname each.",
                   "2 · Two 503s, one HTML, one JSON: who sent each?",
                   "3 · Where does the padlock break, and what is the evidence?",
                   "4 · The three hats: who may wear each, one thing each did on 11-12.",
                   "5 · The key from openssl rand to compare_digest: ticket or value?",
                   "6 · Why is /health keyless, and why must it never call Bedrock?",
                   "7 · 354 + 559 + ? = 1,060: what is the ?, and why buy CPU?",
                   "8 · Name three things M5 must fix before the runbook runs again."]
            ty = card(qs8, "TEST YOURSELF · answers in exercises.md", QUESTION_C, size=24, width=12.4)
            ty.move_to([0, 0.15, 0])
            self.play(Create(ty.frame), FadeIn(ty.head), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in ty.body], lag_ratio=0.15),
                      run_time=min(2.0, vo.remaining(0.8)))
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.wait(5.0)      # pause-and-try
        self.play(FadeOut(ty), run_time=0.6)

        # 6 ---------------------------------------------------------------- milestone ribbon, next episode
        with self.voiceover(SAY[5]) as vo:
            marks = [("11-11", "built", S.GREY), ("11-12", "key", S.GREY), ("11-26", "deleted", ERR_C),
                     ("12-01", "M4 due (laptop only)", QUESTION_C), ("M5", "rebuild", PORT_C)]
            xs = [-5.0, -2.7, -0.4, 2.1, 4.9]
            line = Line([-5.8, 1.0, 0], [5.8, 1.0, 0], color=S.GREY, stroke_width=3)
            ms = VGroup()
            for (d, lab, c), x in zip(marks, xs):
                ms.add(VGroup(Dot([x, 1.0, 0], radius=0.1, color=c), mono(d, 22, c).move_to([x, 1.45, 0]),
                              serif(lab, 22, c).move_to([x, 0.5, 0])))
            self.play(Create(line), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in ms], lag_ratio=0.2), run_time=1.2)
            vo.wait_until("the log lines")
            nxt = VGroup(sans("NEXT", 22, S.GREY), chip("E10 · Watched and billed", PORT_C, size=26,
                                                       mono_font=False, fill=0.15)).arrange(RIGHT, buff=0.3)
            nxt.move_to([0, -1.2, 0])
            self.play(FadeIn(nxt, shift=UP * 0.15), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.wait(0.8)
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.8)
        self.wait(0.3)
