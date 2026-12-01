"""S08 · The rulebook (PolicyEvaluator).

0. The AC215 permission set's policy as a tall scroll with 31 statement tabs; zoom to CourseBuckets
   (ac215-permission-set.json:61-88, READ IN CODE): who (implicit) · can do what (actions) · to which things (resources).
   Course tag AC215 L10, 13:19.
1. ARN = a postal address: service · region · account · thing; arn:aws:s3:::ac215-* has two empty slots. Quick check q1.
2. SageMakerInstanceGuard (:189-215): RED Deny, 7 create actions, Resource *, ForAnyValue:StringNotLike on instance
   types. GOLD "money guard".
3. The evaluator: 1 any Deny? -> stop · 2 any Allow? -> yes · 3 otherwise -> implicit deny. Run 1 (PutObject, allow via
   CourseBuckets) and run 2 (CreateTrainingJob on ml.p4d.24xlarge: explicitDeny via the guard).
4. Quick check q3 -> run 3: GetObject on a production bucket (blurred stub) -> implicitDeny.
5. Counter: 31 rules · 2 Deny · 4 with conditions · ≈ 8,980 / 10,240 characters as applied (MEASURED); team's
   "about 9,000" right; INFERRED: about one more widening fits · M5: ask early.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ACCOUNT, ALLOW_C, COURSE_BUCKETS, DENY_C, ERR_C, INSTANCE_GUARD, MONEY_C, NARRATION, OK_C,
                    PATTERN_C, PREFIX_C, QUESTION_C, ROUTE_C, answer_card, blurred_stub, card, chip, course_tag,
                    envelope, evidence_tag, inferred, mark_ok, mono, quick_check, redacted, sans, serif, text_panel)

SAY = NARRATION["S08"]
T2C = {'"Allow"': ALLOW_C, '"Deny"': DENY_C, "ac215-*": PATTERN_C, '"*"': DENY_C}
N_TABS = 31
CB_TAB = 4          # where CourseBuckets sits on the scroll (illustrative position)


def scroll(height: float = 6.3, width: float = 1.3) -> VGroup:
    """The policy as a tall scroll with 31 statement tabs down its right side. .tabs, .body."""
    body = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=S.WHITE,
                            stroke_width=2).set_fill(S.GREY_DARKER, 1)
    curl_t = RoundedRectangle(width=width + 0.25, height=0.22, corner_radius=0.1, stroke_color=S.WHITE,
                              stroke_width=2).set_fill(S.GREY_DARK, 1).move_to(body.get_top())
    curl_b = curl_t.copy().move_to(body.get_bottom())
    tabs = VGroup()
    top, bot = body.get_top()[1] - 0.3, body.get_bottom()[1] + 0.6
    step = (top - bot) / (N_TABS - 1)
    for i in range(N_TABS):
        y = top - i * step
        ln = Line([body.get_left()[0] + 0.15, y, 0], [body.get_right()[0] - 0.12, y, 0], color=S.GREY,
                  stroke_width=2)
        tab = Rectangle(width=0.22, height=step * 0.7, stroke_width=0).set_fill(S.GREY, 0.8)
        tab.move_to([body.get_right()[0] + 0.11, y, 0])
        tabs.add(VGroup(ln, tab))
    g = VGroup(body, curl_t, curl_b, tabs)
    g.body, g.tabs = body, tabs
    return g


def bracket(top: float, bottom: float, x: float, color=S.GREY) -> VGroup:
    """A simple right-hand square bracket from y=top to y=bottom at x."""
    return VGroup(Line([x, top, 0], [x + 0.15, top, 0], color=color, stroke_width=2.5),
                  Line([x + 0.15, top, 0], [x + 0.15, bottom, 0], color=color, stroke_width=2.5),
                  Line([x + 0.15, bottom, 0], [x, bottom, 0], color=color, stroke_width=2.5))


def stage(num: str, question: str, width: float = 4.0, height: float = 2.1) -> VGroup:
    fr = RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=S.WHITE,
                          stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
    n = sans(num, 22, QUESTION_C)
    q = sans(question, 24, S.WHITE)
    hd = VGroup(n, q).arrange(RIGHT, buff=0.18)
    hd.move_to(fr.get_top() + DOWN * 0.5)
    g = VGroup(fr, hd)
    g.frame, g.head = fr, hd
    return g


def slot(st_mob):
    """Where the envelope / matched statement sits inside a stage (computed after layout)."""
    return st_mob.frame.get_center() + DOWN * 0.1


def json_panel(src: str, size: float = 20, border=S.GREY_DARK, t2c=None) -> VGroup:
    """text_panel that keeps JSON indentation (Text trims leading spaces): rows are shifted by their indent."""
    lines = src.split("\n")
    p = text_panel([ln.lstrip(" ") for ln in lines], size=size, t2c=t2c, border=border)
    cw = mono("M" * 10, size).width / 10
    for row, ln in zip(p.rows, lines):
        row.shift(RIGHT * cw * (len(ln) - len(ln.lstrip(" "))))
    left = p.bg.get_left()[0]
    w = p.rows.get_right()[0] - left + 0.25
    p.bg.stretch_to_fit_width(w).align_to([left, 0, 0], LEFT)
    return p


def outcome(text: str, color) -> VGroup:
    t = sans(text, 22, color)
    bg = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.12, stroke_color=color,
                          stroke_width=2).set_fill(color, 0.04)
    bg.move_to(t)
    g = VGroup(bg, t)
    g.bg, g.t = bg, t
    return g


def request_card(*parts) -> VGroup:
    """'request · <action> · <resource>' card at the top of the machine; parts are mobjects or strings."""
    mobs = [sans("REQUEST", 20, QUESTION_C)]
    for p in parts:
        mobs.append(mono(p, 22, S.WHITE) if isinstance(p, str) else p)
    row = VGroup(*mobs).arrange(RIGHT, buff=0.28)
    bg = RoundedRectangle(width=row.width + 0.5, height=row.height + 0.36, corner_radius=0.12,
                          stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 1)
    bg.move_to(row)
    return VGroup(bg, row)


class PolicyEvaluator(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- the scroll and CourseBuckets
        with self.voiceover(SAY[0]) as vo:
            sc = scroll(height=6.0, width=1.2).move_to([-5.8, -0.1, 0])
            for t in sc.tabs:
                t.set_opacity(0)
            title = VGroup(sans("ONE RULEBOOK", 20, S.GREY),
                           serif("the policy inside the AC215 permission set", 26)).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT)
            title.move_to([0, 2.9, 0]).align_to([-4.6, 0, 0], LEFT)
            ctag = course_tag("AC215 L10, 13:19").move_to([0, 3.3, 0]).align_to([6.5, 0, 0], RIGHT)
            self.play(FadeIn(sc.body), FadeIn(sc[1]), FadeIn(sc[2]), FadeIn(title), FadeIn(ctag), run_time=0.8)
            vo.wait_until("It is a list of thirty-one")
            for t in sc.tabs:
                t.set_opacity(1)
            self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.1) for t in sc.tabs], lag_ratio=0.08), run_time=2.0)
            cnt = serif("31 statements", 26, S.WHITE).next_to(sc, RIGHT, buff=0.35).set_y(-3.2)
            self.play(FadeIn(cnt), run_time=0.4)
            vo.wait_until("Here is one, course buckets")
            tab = sc.tabs[CB_TAB]
            self.play(tab[1].animate.set_fill(QUESTION_C, 1), tab[0].animate.set_color(QUESTION_C), run_time=0.4)
            panel = json_panel(COURSE_BUCKETS, size=20, t2c=T2C)
            panel.move_to([-1.0, 0.0, 0])
            panel.align_to([-4.85, 0, 0], LEFT)
            zoom = Polygon(tab[1].get_corner(UR), panel.bg.get_corner(UL), panel.bg.get_corner(DL),
                           tab[1].get_corner(DR), stroke_width=0).set_fill(QUESTION_C, 0.12)
            self.play(FadeOut(cnt), FadeIn(zoom), TransformFromCopy(tab[1], panel.bg), run_time=0.8)
            self.play(FadeIn(panel.rows), FadeOut(zoom), run_time=0.6)
            rows = panel.rows
            vo.wait_until("allow these eighteen")
            self.play(Indicate(rows[2], color=ALLOW_C, scale_factor=1.05), run_time=0.6)
            n18 = chip("18 actions", S.WHITE, size=20, mono_font=False, fill=0.1)
            n18.next_to(rows[5], RIGHT, buff=0.3)
            self.play(Indicate(VGroup(rows[3], rows[4], rows[5]), color=S.WHITE, scale_factor=1.03),
                      FadeIn(n18), run_time=0.9)
            vo.wait_until("on every bucket whose name")
            res = VGroup(rows[6], rows[7])
            self.play(Indicate(res, color=PATTERN_C, scale_factor=1.03), run_time=0.8)
            ul = VGroup()
            for r in (rows[6], rows[7]):
                ul.add(Line(r.get_corner(DL) + DOWN * 0.06, r.get_corner(DR) + DOWN * 0.06, color=PREFIX_C,
                            stroke_width=3))
            self.play(Create(ul[0]), run_time=0.4)
            vo.wait_until("and on everything inside it")
            self.play(Create(ul[1]), run_time=0.4)
            x_br = panel.bg.get_right()[0] + 0.15
            vo.wait_until("Who?")
            self.play(FadeOut(n18), run_time=0.2)
            who = VGroup(sans("who:", 20, QUESTION_C),
                         serif("whoever wears\nAC215 (implicit)", 22)).arrange(DOWN, buff=0.06,
                                                                                      aligned_edge=LEFT)
            who.next_to(panel.bg, RIGHT, buff=0.3).align_to(panel.bg, UP)
            self.play(FadeIn(who, shift=LEFT * 0.1), run_time=0.5)
            vo.wait_until("Doing what?")
            b1 = bracket(rows[3].get_top()[1], rows[5].get_bottom()[1], x_br)
            what = VGroup(sans("can do what:", 20, QUESTION_C), serif("the actions", 22)).arrange(DOWN, buff=0.06,
                                                                                               aligned_edge=LEFT)
            what.next_to(b1, RIGHT, buff=0.15)
            self.play(Create(b1), FadeIn(what), run_time=0.6)
            vo.wait_until("To which things?")
            b2 = bracket(rows[6].get_top()[1], rows[7].get_bottom()[1], x_br)
            which = VGroup(sans("to which things:", 20, QUESTION_C), serif("the resources", 22)).arrange(
                DOWN, buff=0.06, aligned_edge=LEFT)
            which.next_to(b2, RIGHT, buff=0.15)
            self.play(Create(b2), FadeIn(which), run_time=0.6)
            src = evidence_tag("code", "ac215-permission-set.json:61-88 · shortened with …")
            src.move_to([0, -3.15, 0]).align_to([-4.55, 0, 0], LEFT)
            self.play(FadeIn(src), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(panel, ul, who, b1, what, b2, which, src, title)), run_time=0.6)

        # 1 ---------------------------------------------------------------- an ARN is a postal address; q1
        with self.voiceover(SAY[1]) as vo:
            self.play(sc.animate.set_opacity(0.3), run_time=0.3)
            dfn = card("an ARN is a postal address:  service · region · account · thing", color=S.WHITE,
                       width=10.0, size=26).move_to([0.6, 2.4, 0])
            self.play(FadeIn(dfn, shift=DOWN * 0.1), run_time=0.6)
            segs = [("arn:aws:", None), ("s3", "service"), (":", None), ("", "region"), (":", None),
                    ("", "account"), (":", None), ("ac215-*", "thing")]
            row = VGroup()
            labels = VGroup()
            empties = VGroup()
            for txt, lab in segs:
                if txt:
                    m = mono(txt, 34, PATTERN_C if txt == "ac215-*" else S.WHITE)
                else:
                    m = RoundedRectangle(width=1.1, height=0.55, corner_radius=0.08, stroke_color=S.GREY,
                                         stroke_width=2)
                    empties.add(m)
                row.add(m)
            row.arrange(RIGHT, buff=0.3).move_to([0.6, 0.75, 0])
            for m, (txt, lab) in zip(row, segs):
                if lab:
                    labels.add(sans(lab, 22, S.GREY).next_to(m, DOWN, buff=0.18).set_y(0.05))
            vo.wait_until("service, region, account, thing")
            self.play(FadeIn(row), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in labels], lag_ratio=0.35), run_time=1.4)
            vo.wait_until("Quick check")
            rings = VGroup(*[Ellipse(width=e.width + 0.3, height=e.height + 0.4, color=QUESTION_C,
                                     stroke_width=3).move_to(e) for e in empties])
            qc = quick_check("Our bucket address has no region and no account.\nHow does AWS know whose bucket it is?",
                             width=9.0).move_to([0.6, -1.75, 0])
            self.play(Create(rings), FadeIn(qc, scale=0.95), run_time=0.8)
            vo.wait_until("S3 bucket names are global")
            ans_t = answer_card("S3 bucket names are global across all of AWS:\nthe name alone must be unique.",
                                width=9.0).move_to([0.6, -1.45, 0])
            self.play(FadeOut(qc), FadeIn(ans_t), run_time=0.6)
            vo.wait_until("That is why ours ends")
            name = VGroup(mono("ac215-program-kb-", 26, PATTERN_C), redacted(ACCOUNT, size=22)).arrange(RIGHT,
                                                                                                    buff=0.1)
            name.move_to([0.6, -2.85, 0])
            self.play(FadeIn(name, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("and why we never show it")
            self.play(Indicate(name[1], color=QUESTION_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(dfn, row, labels, rings, ans_t, name)), run_time=0.6)

        # 2 ---------------------------------------------------------------- a Deny: the instance guard
        with self.voiceover(SAY[2]) as vo:
            tab2 = sc.tabs[27]
            self.play(sc.animate.set_opacity(1), run_time=0.3)
            self.play(tab2[1].animate.set_fill(DENY_C, 1), tab2[0].animate.set_color(DENY_C),
                      sc.tabs[CB_TAB][1].animate.set_fill(S.GREY, 0.8), sc.tabs[CB_TAB][0].animate.set_color(S.GREY),
                      run_time=0.4)
            g = json_panel(INSTANCE_GUARD, size=20, t2c=T2C, border=DENY_C)
            g.move_to([-0.9, 0.45, 0]).align_to([-4.75, 0, 0], LEFT)
            chip_y = g.bg.get_bottom()[1] - 0.4
            self.play(TransformFromCopy(tab2[1], g.bg), run_time=0.7)
            self.play(FadeIn(g.rows), run_time=0.5)
            gr = g.rows
            gx = g.bg.get_right()[0] + 0.3
            vo.wait_until("It denies the seven actions")
            c7 = chip("7 create actions", DENY_C, size=20, mono_font=False, fill=0.1)
            c7.move_to([0, chip_y, 0]).align_to(g.bg, LEFT)
            self.play(Indicate(gr[2], color=DENY_C), FadeIn(c7), gr[3].animate.set_color(DENY_C), run_time=0.8)
            vo.wait_until("on anything")
            any_c = chip("on anything", S.GREY, size=20, mono_font=False, fill=0.1)
            any_c.next_to(c7, RIGHT, buff=0.25)
            self.play(Indicate(gr[4], color=DENY_C), FadeIn(any_c), run_time=0.6)
            vo.wait_until("if any requested machine type")
            t7 = chip("unless every type is on a list of 7", S.GREY, size=20, mono_font=False, fill=0.1)
            t7.next_to(any_c, RIGHT, buff=0.25)
            self.play(Indicate(VGroup(gr[5], gr[6]), color=QUESTION_C, scale_factor=1.03), FadeIn(t7), run_time=0.9)
            src = evidence_tag("code", "ac215-permission-set.json:189-215 · shortened")
            src.move_to([0, chip_y - 0.6, 0]).align_to(g.bg, LEFT)
            self.play(FadeIn(src), run_time=0.4)
            vo.wait_until("It is not about production")
            self.play(Indicate(gr[4], color=S.GREY), run_time=0.6)
            vo.wait_until("It is a money guard")
            money = chip("money guard: no giant GPU machines", MONEY_C, size=24, mono_font=False, fill=0.15)
            money.move_to([0, -3.15, 0]).align_to(g.bg, LEFT)
            self.play(FadeIn(money, scale=1.2), Flash(money, color=MONEY_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(g, c7, any_c, t7, src, money, sc, ctag)), run_time=0.6)

        # 3 ---------------------------------------------------------------- the evaluator, runs 1 and 2
        with self.voiceover(SAY[3]) as vo:
            head = sans("HOW AWS READS THE RULEBOOK · every request, the same way", 20, S.GREY)
            head.move_to([0, 3.4, 0])
            st = VGroup(stage("1", "any Deny\nmatches?"), stage("2", "any Allow\nmatches?"),
                        stage("3", "otherwise"))
            st.arrange(RIGHT, buff=0.32).move_to([0, 0.05, 0])
            arrs = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.06, color=S.GREY, stroke_width=3,
                                  max_tip_length_to_length_ratio=0.35) for a, b in zip(st, st[1:])])
            outs = VGroup(outcome("NO · explicit deny\nstop here", DENY_C), outcome("YES ✓ allowed", ALLOW_C),
                          outcome("NO · implicit deny\nno rule = no", S.GREY))
            for o, s_ in zip(outs, st):
                o.next_to(s_, DOWN, buff=0.45)
            drops = VGroup(*[Arrow(s_.get_bottom(), o.get_top(), buff=0.06, color=S.GREY_DARK, stroke_width=3,
                                   max_tip_length_to_length_ratio=0.3) for s_, o in zip(st, outs)])
            self.play(FadeIn(head), run_time=0.4)
            vo.wait_until("First, does any Deny match?")
            self.play(FadeIn(st[0], shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Then the answer is no")
            self.play(GrowArrow(drops[0]), FadeIn(outs[0]), run_time=0.6)
            vo.wait_until("Next, does any Allow match?")
            self.play(GrowArrow(arrs[0]), FadeIn(st[1], shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Then yes")
            self.play(GrowArrow(drops[1]), FadeIn(outs[1]), run_time=0.5)
            vo.wait_until("Otherwise, no")
            self.play(GrowArrow(arrs[1]), FadeIn(st[2], shift=UP * 0.1), GrowArrow(drops[2]), FadeIn(outs[2]),
                      run_time=0.7)

            # run 1
            vo.wait_until("Run one writes a chunk")
            r1 = request_card("s3:PutObject", "ac215-program-kb-<…>/chunks/x.json").move_to([0, 2.3, 0])
            self.play(FadeIn(r1, shift=DOWN * 0.15), run_time=0.5)
            env = envelope(0.6).move_to(r1.get_bottom() + DOWN * 0.25)
            self.play(FadeIn(env), run_time=0.2)
            vo.wait_until("no Deny")
            self.play(env.animate.move_to(slot(st[0])), run_time=0.6)
            no1 = sans("no Deny matches", 20, S.GREY).move_to(slot(st[0]) + DOWN * 0.5)
            self.play(st[0].frame.animate.set_stroke(S.GREY), FadeIn(no1), run_time=0.4)
            vo.wait_until("and course buckets allows it")
            self.play(env.animate.move_to(slot(st[1])), run_time=0.6)
            m1 = chip("CourseBuckets", ALLOW_C, size=20, fill=0.15).move_to(slot(st[1]) + DOWN * 0.5)
            self.play(st[1].frame.animate.set_stroke(ALLOW_C, 4), FadeIn(m1, scale=1.2), run_time=0.5)
            vo.wait_until("so yes")
            self.play(env.animate.move_to(outs[1]), run_time=0.5)
            self.play(FadeOut(env), outs[1].bg.animate.set_fill(OK_C, 0.3).set_stroke(OK_C, 3), run_time=0.4)
            ok = mark_ok(0.4).next_to(outs[1], RIGHT, buff=0.15)
            self.play(FadeIn(ok, scale=1.3), run_time=0.3)

            # run 2
            vo.wait_until("Run two starts a training job")
            r2 = request_card("sagemaker:CreateTrainingJob", "ac215-big · ml.p4d.24xlarge").move_to([0, 2.3, 0])
            self.play(FadeOut(VGroup(r1, no1, m1, ok)), outs[1].bg.animate.set_fill(ALLOW_C, 0.04).set_stroke(
                ALLOW_C, 2), st[0].frame.animate.set_stroke(S.WHITE, 2.5), st[1].frame.animate.set_stroke(S.WHITE, 2.5),
                run_time=0.4)
            self.play(FadeIn(r2, shift=DOWN * 0.15), run_time=0.5)
            gpu = chip("a huge GPU machine", MONEY_C, size=20, mono_font=False, fill=0.1).next_to(r2, DOWN, buff=0.1)
            gpu.align_to(r2, RIGHT)
            self.play(FadeIn(gpu), run_time=0.3)
            vo.wait_until("an Allow matches")
            m2 = chip("CourseSageMaker", ALLOW_C, size=20, fill=0.1).move_to(slot(st[1]) + DOWN * 0.5)
            m2.set_opacity(0.45)
            self.play(FadeIn(m2), run_time=0.4)
            env = envelope(0.6).move_to(r2.get_bottom() + DOWN * 0.25)
            vo.wait_until("but the guard's Deny catches it first")
            self.play(FadeIn(env), run_time=0.2)
            self.play(env.animate.move_to(slot(st[0])), run_time=0.6)
            d2 = chip("SageMakerInstanceGuard", DENY_C, size=20, fill=0.2).move_to(slot(st[0]) + DOWN * 0.5)
            self.play(st[0].frame.animate.set_stroke(DENY_C, 4), FadeIn(d2, scale=1.2), run_time=0.5)
            vo.wait_until("so it is an explicit deny")
            self.play(env.animate.move_to(outs[0]), run_time=0.5)
            self.play(FadeOut(env), outs[0].bg.animate.set_fill(DENY_C, 0.3).set_stroke(DENY_C, 3), run_time=0.4)
            ex = mono("explicitDeny", 22, DENY_C).next_to(outs[0], DOWN, buff=0.15)
            self.play(FadeIn(ex, shift=UP * 0.1), Wiggle(outs[0]), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(r2, gpu, m2, d2, ex)), outs[0].bg.animate.set_fill(DENY_C, 0.04).set_stroke(DENY_C, 2),
                  st[0].frame.animate.set_stroke(S.WHITE, 2.5), run_time=0.5)

        # 4 ---------------------------------------------------------------- quick check q3 -> run 3
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Reading an object from a production bucket:\nDeny, Allow, or neither?", width=8.0)
            qc.move_to([0, 2.35, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.5)
            vo.wait_until("Neither.")
            r3 = request_card("s3:GetObject", blurred_stub(size=22, width=2.6)).move_to([0, 2.3, 0])
            self.play(FadeOut(qc), FadeIn(r3), run_time=0.5)
            env = envelope(0.6).move_to(r3.get_bottom() + DOWN * 0.25)
            self.play(FadeIn(env), run_time=0.2)
            self.play(env.animate.move_to(slot(st[0])), run_time=0.5)
            n1 = sans("no Deny matches", 20, S.GREY).move_to(slot(st[0]) + DOWN * 0.5)
            self.play(FadeIn(n1), run_time=0.3)
            vo.wait_until("No statement mentions it")
            self.play(env.animate.move_to(slot(st[1])), run_time=0.5)
            n2 = sans("no Allow matches", 20, S.GREY).move_to(slot(st[1]) + DOWN * 0.5)
            self.play(FadeIn(n2), run_time=0.3)
            self.play(env.animate.move_to(slot(st[2])), run_time=0.5)
            vo.wait_until("so the answer is an implicit deny")
            self.play(env.animate.move_to(outs[2]), run_time=0.5)
            self.play(FadeOut(env), outs[2].bg.animate.set_fill(S.GREY, 0.3).set_stroke(S.WHITE, 3), run_time=0.4)
            im = mono("implicitDeny", 22, S.GREY).next_to(outs[2], DOWN, buff=0.15)
            self.play(FadeIn(im, shift=UP * 0.1), run_time=0.4)
            vo.wait_until("That silence is what protects production")
            sil = serif("silence protects production", 26, S.WHITE).next_to(outs[1], DOWN, buff=0.5)
            self.play(FadeIn(sil, shift=UP * 0.1), Indicate(outs[2], color=S.WHITE), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 5 ---------------------------------------------------------------- the size counter
        with self.voiceover(SAY[5]) as vo:
            sc2 = scroll(height=5.6).move_to([-5.3, 0.1, 0])
            self.play(FadeIn(sc2), run_time=0.6)
            rows = VGroup(serif("31 rules", 30), serif("2 Deny", 30, DENY_C), serif("4 with conditions", 30))
            rows.arrange(RIGHT, buff=0.6).move_to([0.9, 2.5, 0])
            vo.wait_until("The rulebook may hold")
            self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.1) for r in rows], lag_ratio=0.3), run_time=0.9)
            limit = VGroup(sans("limit", 22, S.GREY), mono("10,240 characters", 34)).arrange(RIGHT, buff=0.3)
            limit.move_to([0.9, 1.2, 0])
            self.play(FadeIn(limit), run_time=0.5)
            vo.wait_until("and ours uses about nine thousand")
            tr = ValueTracker(0)
            num = always_redraw(lambda: mono(f"≈ {int(tr.get_value()):,}", 34, QUESTION_C).move_to([0.9, 0.0, 0])
                                .align_to(limit[1], RIGHT))
            used = sans("as applied", 22, S.GREY)
            self.add(num)
            self.play(tr.animate.set_value(8980), run_time=1.6, rate_func=rate_functions.ease_out_cubic)
            used.next_to(num, LEFT, buff=0.3)
            self.play(FadeIn(used), run_time=0.3)
            vo.wait_until("close to ninety percent")
            pct = serif("≈ 88 % used", 30, QUESTION_C).move_to([0.9, -1.1, 0])
            meas = evidence_tag("measured").next_to(pct, RIGHT, buff=0.3)
            team = sans("team's figure “about 9,000”: right", 22, S.GREY).next_to(pct, DOWN, buff=0.25)
            self.play(FadeIn(pct), FadeIn(meas), FadeIn(team), run_time=0.6)
            vo.wait_until("There is room for about one more widening")
            ghost = DashedVMobject(Rectangle(width=0.22, height=0.12), num_dashes=8).set_stroke(QUESTION_C, 2)
            ghost.move_to(sc2.tabs[-1][1].get_center() + DOWN * 0.22)
            plus = sans("+1?", 20, QUESTION_C).next_to(ghost, RIGHT, buff=0.12)
            self.play(Create(ghost), FadeIn(plus), run_time=0.6)
            inf = inferred("about one more widening fits · M5: ask early").move_to([0.9, -2.85, 0])
            self.play(FadeIn(inf, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("ask Nadir early")
            self.play(Indicate(inf, color=QUESTION_C, scale_factor=1.04), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        num.clear_updaters()
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
