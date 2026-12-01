"""S10 · Milestone 5: the sixth layer.

1. The season cake on the calendar ribbon (account, M2, M3 with its compute half dashed, M4); the GREY dashed
   sixth layer "M5" slides in past 12-01 (design.md:767-772, TEAM NOTES).
2. Three items land on it: (a) laptop's web + retrieve lift into a dashed ORANGE account (ECS, sign-in padlock);
   (b) GITHUB RUNNER --CD--> ECR crate --> ECS, dashed (future); (c) a `ruff format` chip.
3. A WHITE hat on the CD arrow: "an IAM role for CI (OIDC)", needs the account owner (INFERRED).
4. The inheritance list, five rows with GREY "?".
5. Ponder P5. 6. Answer: key -> lock -> account owner; AGENTS.md:44 quote card (TEAM NOTES).
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import ponder_drain, ponder_show  # noqa: E402
from common import (AWS_C, CODE_C, DATA_C, M5_C, NARRATION, ROUTE_C, chip, clear, container, laptop, mono,
                    sans, serif, source_tag, stamp, strike, token)

SAY = NARRATION["S10"]

DATES = [("09-29", 0), ("10-20", 21), ("11-12", 44), ("11-19", 51), ("12-01", 63)]


def date_x(day: float) -> float:
    return -5.6 + 9.4 * day / 63


# ------------------------------------------------------------------ small drawings
def dashed_box(width, height, color, label=None, size=20, num=70):
    r = DashedVMobject(RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=color,
                                        stroke_width=2.5), num_dashes=num)
    g = VGroup(r)
    g.frame = r
    if label:
        t = sans(label, size, color)
        t.next_to(r, UP, buff=0.08).align_to(r, LEFT).shift(RIGHT * 0.1)
        g.add(t)
        g.label = t
    return g


def padlock(color=S.YELLOW, s=0.32):
    body = RoundedRectangle(width=s, height=s * 0.8, corner_radius=0.04, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.85)
    shackle = Arc(radius=s * 0.3, start_angle=0, angle=PI, stroke_color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=0)
    return VGroup(shackle, body)


def crate(label="ECR", color=DATA_C):
    r = Square(side_length=0.75, stroke_color=color, stroke_width=2.5).set_fill(color, 0.2)
    d1 = Line(r.get_corner(UL), r.get_corner(DR), stroke_color=color, stroke_width=1.5)
    d2 = Line(r.get_corner(UR), r.get_corner(DL), stroke_color=color, stroke_width=1.5)
    t = sans(label, 20, color).next_to(r, DOWN, buff=0.08)
    g = VGroup(r, d1, d2, t)
    g.box = r
    return g


def hat(color=S.WHITE):
    crown = Polygon([-0.22, 0, 0], [0.22, 0, 0], [0.16, 0.3, 0], [-0.16, 0.3, 0], stroke_color=color,
                    stroke_width=2.5).set_fill(color, 0.9)
    brim = Line([-0.38, 0, 0], [0.38, 0, 0], stroke_color=color, stroke_width=4)
    band = Line([-0.2, 0.07, 0], [0.2, 0.07, 0], stroke_color=S.BG, stroke_width=3)
    return VGroup(crown, brim, band)


def key_icon(color=S.GOLD):
    ring = Circle(radius=0.22, stroke_color=color, stroke_width=4)
    shaft = Line(ring.get_right(), ring.get_right() + RIGHT * 0.6, stroke_color=color, stroke_width=4)
    t1 = Line(shaft.get_end(), shaft.get_end() + DOWN * 0.18, stroke_color=color, stroke_width=4)
    t2 = Line(shaft.get_end() + LEFT * 0.18, shaft.get_end() + LEFT * 0.18 + DOWN * 0.14, stroke_color=color,
              stroke_width=4)
    return VGroup(ring, shaft, t1, t2)


def person_icon(color=S.WHITE):
    head = Circle(radius=0.18, stroke_color=color, stroke_width=3)
    body = Arc(radius=0.36, start_angle=0, angle=PI, stroke_color=color, stroke_width=3)
    body.next_to(head, DOWN, buff=0.06)
    return VGroup(head, body)


def svc_box(name, width=1.7, height=0.6):
    r = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=CODE_C,
                         stroke_width=2.5).set_fill(CODE_C, 0.15)
    return VGroup(r, mono(name, 22).move_to(r))


def qmark(size=24):
    c = Circle(radius=0.22, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    return VGroup(c, sans("?", size, S.GREY).move_to(c))


def num_dot(n, color=M5_C):
    c = Circle(radius=0.17, stroke_color=color, stroke_width=2).set_fill(S.BG, 1)
    return VGroup(c, mono(str(n), 20, S.WHITE).move_to(c))


class MilestoneFive(VoiceScene):
    def construct(self):
        W, H, CX = 7.0, 0.55, -1.0
        ys = [-2.4, -1.8, -1.2, -0.6, 0.0]

        def layer(lab, col, y, dashed_right=False):
            if dashed_right:
                left = Rectangle(width=W / 2, height=H, stroke_color=col, stroke_width=2).set_fill(col, 0.18)
                right = DashedVMobject(Rectangle(width=W / 2, height=H, stroke_color=col, stroke_width=2),
                                       num_dashes=30)
                frame = VGroup(left, right).arrange(RIGHT, buff=0)
            else:
                frame = Rectangle(width=W, height=H, stroke_color=col, stroke_width=2).set_fill(col, 0.18)
            return VGroup(frame, serif(lab, 22).move_to(frame)).move_to([CX, y, 0])

        # 1 ---------------------------------------------------------------- the cake, the sixth layer
        with self.voiceover(SAY[0]) as vo:
            ribbon = Line([-6.0, -3.0, 0], [6.2, -3.0, 0], stroke_color=S.GREY, stroke_width=2)
            ticks, tick_labs = VGroup(), VGroup()
            for lab, d in DATES:
                x = date_x(d)
                ticks.add(Line([x, -3.1, 0], [x, -2.9, 0], stroke_color=S.GREY, stroke_width=2))
                tick_labs.add(mono(lab, 20, S.GREY).move_to([x, -3.38, 0]))
            after = mono("after 12-01 →", 20, M5_C).move_to([4.9, -2.7, 0])
            cake = VGroup(layer("account", S.GREY, ys[0]),
                          layer("M2 · library and app", CODE_C, ys[1]),
                          layer("M3 · cloud training and compute", AWS_C, ys[2], dashed_right=True),
                          layer("M4 · start it · use it · trust it · explain it", S.YELLOW, ys[3]))
            del_st = stamp("deleted 11-26", size=20).next_to(cake[2], RIGHT, buff=0.3)
            self.play(Create(ribbon), FadeIn(ticks), FadeIn(tick_labs), run_time=0.8)
            self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.2) for l in cake], lag_ratio=0.25), FadeIn(del_st),
                      run_time=1.6)
            m5_frame = DashedVMobject(Rectangle(width=W, height=H, stroke_color=M5_C, stroke_width=2.5),
                                      num_dashes=60)
            m5_lab = serif("M5 · the sixth layer", 22, M5_C)
            m5 = VGroup(m5_frame, m5_lab.move_to(m5_frame)).move_to([CX, ys[4], 0])
            vo.wait_until("It is a sixth layer")
            m5.shift(RIGHT * 9)
            self.play(FadeIn(after), Indicate(tick_labs[4], color=S.WHITE), run_time=0.6)
            self.play(m5.animate.shift(LEFT * 9), run_time=1.4, rate_func=rate_functions.ease_out_cubic)
            self.wait(vo.remaining(0.2))

        # 2 ---------------------------------------------------------------- three items, each with a picture
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(ribbon), FadeOut(ticks), FadeOut(tick_labs), FadeOut(after), FadeOut(del_st),
                      run_time=0.4)
            sw, sh = 4.4, 0.38
            mini = VGroup()
            for lab, col in [("account", S.GREY), ("M2", CODE_C), ("M3", AWS_C), ("M4", S.YELLOW)]:
                r = Rectangle(width=sw, height=sh, stroke_color=col, stroke_width=2).set_fill(col, 0.18)
                mini.add(VGroup(r, serif(lab, 20).move_to(r).align_to(r, LEFT).shift(RIGHT * 0.15)))
            r5 = DashedVMobject(Rectangle(width=sw, height=sh, stroke_color=M5_C, stroke_width=2), num_dashes=40)
            mini.add(VGroup(r5, serif("M5", 20, M5_C).move_to(r5).align_to(r5, LEFT).shift(RIGHT * 0.15)))
            mini.arrange(UP, buff=0.04).move_to([-4.1, -2.37, 0])
            self.play(*[ReplacementTransform(a, b) for a, b in zip([*cake, m5], mini)], run_time=1.0)
            m5s = mini[4]
            slots = [m5s.get_right() + LEFT * (0.3 + 0.42 * (2 - i)) for i in range(3)]

            tag = VGroup(source_tag("notes"), mono("design.md:767-772", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            tag.move_to([1.6, 3.35, 0])
            self.play(FadeIn(tag), run_time=0.4)

            # (a) the whole app in the cloud
            vo.wait_until("First, the whole app")
            lap = laptop(width=3.7, height=1.9, label="laptop").move_to([-4.2, 1.5, 0])
            lap.label.become(sans("LAPTOP", 20, S.GREY).move_to(lap.label))
            web = svc_box("web").move_to(lap.screen).shift(LEFT * 0.9)
            ret = svc_box("retrieve").move_to(lap.screen).shift(RIGHT * 0.9)
            acct = dashed_box(4.0, 2.0, AWS_C, label="AWS ACCOUNT · ECS (future)").move_to([0.55, 1.45, 0])
            self.play(FadeIn(lap), FadeIn(web), FadeIn(ret), run_time=0.6)
            self.play(Create(acct.frame), FadeIn(acct.label), run_time=0.7)
            web2, ret2 = web.copy(), ret.copy()
            self.play(web2.animate.move_to(acct.frame.get_center() + LEFT * 0.92),
                      ret2.animate.move_to(acct.frame.get_center() + RIGHT * 0.92),
                      web.animate.set_opacity(0.25), ret.animate.set_opacity(0.25),
                      run_time=1.2, path_arc=-0.6)
            vo.wait_until("with sign-in")
            lock = padlock().next_to(web2, UP, buff=0.05).align_to(web2, RIGHT)
            sub_a = serif("web + retrieve on ECS, with sign-in", 20).next_to(acct.frame, DOWN, buff=0.12)
            self.play(FadeIn(lock, shift=DOWN * 0.3), FadeIn(sub_a), run_time=0.6)
            d1 = num_dot(1).move_to(acct.frame.get_corner(UR) + LEFT * 0.3 + DOWN * 0.3)
            self.play(FadeIn(d1, scale=1.4), run_time=0.3)
            self.play(d1.copy().animate.move_to(slots[0]), run_time=0.8)

            # (b) deploy on merge
            vo.wait_until("Second, deploy on merge")
            runner = VGroup(RoundedRectangle(width=2.6, height=0.7, corner_radius=0.1, stroke_color=S.WHITE,
                                             stroke_width=2.5),
                            sans("GITHUB RUNNER", 20))
            runner[1].move_to(runner[0])
            runner.move_to([5.0, 2.6, 0])
            ecr = crate().move_to([5.0, 0.25, 0])
            self.play(FadeIn(runner, shift=DOWN * 0.2), run_time=0.5)
            cd_line = DashedLine(runner.get_bottom(), ecr.box.get_top() + UP * 0.05, stroke_color=S.WHITE,
                                 stroke_width=3, dash_length=0.12)
            cd_tip = Triangle(stroke_width=0).set_fill(S.WHITE, 1).scale(0.09).rotate(PI)
            cd_tip.move_to(ecr.box.get_top() + UP * 0.1)
            cd_lab = sans("CD", 22, S.WHITE).next_to(cd_line, LEFT, buff=0.12).shift(UP * 0.4)
            self.play(Create(cd_line), FadeIn(cd_tip), FadeIn(cd_lab), run_time=0.7)
            self.play(FadeIn(ecr, scale=0.8), run_time=0.4)
            to_ecs = DashedLine(ecr.box.get_left(), acct.frame.get_right() + DOWN * 0.45 + RIGHT * 0.05,
                                stroke_color=AWS_C, stroke_width=3, dash_length=0.12)
            ecs_tip = Triangle(stroke_width=0).set_fill(AWS_C, 1).scale(0.09).rotate(PI / 2)
            ecs_tip.move_to(to_ecs.get_end() + RIGHT * 0.02)
            self.play(Create(to_ecs), FadeIn(ecs_tip), run_time=0.6)
            # a build travels the CD path
            pkt = Square(side_length=0.22, stroke_width=0).set_fill(DATA_C, 1).set_z_index(5)
            pkt.move_to(runner.get_bottom())
            self.play(FadeIn(pkt, scale=0.5), run_time=0.2)
            self.play(pkt.animate.move_to(ecr.box.get_center()), run_time=0.7, rate_func=linear)
            self.play(pkt.animate.move_to(ret2.get_center()), run_time=0.8, rate_func=linear)
            self.play(FadeOut(pkt), Indicate(ret2, color=DATA_C), run_time=0.5)
            d2 = num_dot(2).next_to(runner, LEFT, buff=0.15)
            self.play(FadeIn(d2, scale=1.4), run_time=0.3)
            self.play(d2.copy().animate.move_to(slots[1]), run_time=0.8)

            # (c) ruff format
            vo.wait_until("Third, enforcing")
            ruff = chip("ruff format", color=S.GREY, size=22).move_to([-3.6, -0.3, 0])
            ruff_sub = serif("deferred: would rewrite most files", 20, S.GREY).next_to(ruff, DOWN, buff=0.12)
            ruff_sub.set_x(-4.0)
            d3 = num_dot(3).next_to(ruff, LEFT, buff=0.15)
            self.play(FadeIn(ruff, scale=1.3), FadeIn(d3), run_time=0.5)
            vo.wait_until("deferred because")
            self.play(FadeIn(ruff_sub), run_time=0.5)
            self.play(d3.copy().animate.move_to(slots[2]), run_time=0.8)
            self.wait(vo.remaining(0.2))

        # 3 ---------------------------------------------------------------- the hat on the CD arrow
        with self.voiceover(SAY[2]) as vo:
            self.play(Indicate(VGroup(cd_line, cd_lab), color=S.YELLOW), run_time=0.9)
            vo.wait_until("AWS credentials")
            cred = chip("AWS credentials", color=S.GOLD, size=22).move_to([2.6, -1.4, 0])
            q = Cross(cred, stroke_color=S.RED, stroke_width=3, scale_factor=0.9)
            self.play(FadeIn(cred, shift=RIGHT * 0.2), run_time=0.5)
            ci_has = serif("CI has none, on purpose", 20, S.GREY).next_to(cred, DOWN, buff=0.1)
            self.play(Create(q), FadeIn(ci_has), run_time=0.6)
            vo.wait_until("Most likely")
            h = hat().scale(1.2).move_to(cd_line.get_center() + RIGHT * 0.02)
            h.set_z_index(6)
            h_lab = sans("IAM role", 20, S.WHITE).next_to(h, LEFT, buff=0.15).shift(DOWN * 0.25)
            self.play(FadeOut(q), FadeOut(cred), FadeOut(ci_has), FadeIn(h, shift=DOWN * 0.5), run_time=0.7)
            note = VGroup(serif("the hat: an IAM role for CI (OIDC)", 22),
                          serif("GitHub borrows it for minutes", 22, S.GREY),
                          serif("— needs the account owner", 22, S.YELLOW)).arrange(DOWN, aligned_edge=LEFT,
                                                                                    buff=0.1)
            inf = source_tag("inferred")
            ng = VGroup(note, inf).arrange(RIGHT, buff=0.3, aligned_edge=UP).move_to([2.6, -1.95, 0])
            pointer = h_lab
            self.play(FadeIn(pointer), FadeIn(note[0]), FadeIn(inf), run_time=0.7)
            self.play(FadeIn(note[1]), run_time=0.4)
            vo.wait_until("and only the account owner")
            self.play(FadeIn(note[2]), Indicate(h, color=S.YELLOW), run_time=0.8)
            self.wait(vo.remaining(0.2))
        clear(self, 0.7)

        # 4 ---------------------------------------------------------------- the inheritance list
        with self.voiceover(SAY[3]) as vo:
            head = serif("Milestone 5 inherits five items", 34).to_edge(UP, buff=0.5)
            self.play(Write(head), run_time=0.8)
            rows_t = [
                ("recreate retrieve from the runbook", "→ new URL: update the cloud compose file + README"),
                ("deploy the whole app with authentication", "today the bridge has none, so it stays on 127.0.0.1"),
                ("deploy on merge, from CI", None),
                ("enforce ruff format", None),
                ("monitoring: re-arm the dashboard and alarms,", "or delete them"),
            ]
            rows = VGroup()
            for i, (a, b) in enumerate(rows_t):
                txt = VGroup(serif(f"{i + 1}  {a}", 24))
                if b:
                    txt.add(serif(b, 20, S.GREY))
                txt.arrange(DOWN, aligned_edge=LEFT, buff=0.06)
                rows.add(VGroup(qmark(), txt).arrange(RIGHT, buff=0.3))
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(head, DOWN, buff=0.45).set_x(-0.6)
            anchors = ["Recreate retrieve", "Deploy the whole app", "Deploy on merge from", "Enforce ruff",
                       "And decide about"]
            urls = None
            for i, a in enumerate(anchors):
                vo.wait_until(a)
                self.play(FadeIn(rows[i][0], scale=1.3), FadeIn(rows[i][1][0], shift=RIGHT * 0.2), run_time=0.5)
                if i == 0:
                    old = mono("<SERVICE_URL>", 20, ROUTE_C)
                    new = mono("<NEW_URL>", 20, ROUTE_C)
                    urls = VGroup(old, new).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
                    urls.next_to(rows[0], RIGHT, buff=0.4)
                    self.play(FadeIn(old), run_time=0.3)
                    st = strike(old, stroke=3)
                    self.play(Create(st), FadeIn(new, shift=DOWN * 0.2), FadeIn(rows[i][1][1]), run_time=0.7)
                    urls.add(st)
                elif len(rows[i][1]) > 1:
                    self.play(FadeIn(rows[i][1][1]), run_time=0.4)
            self.wait(vo.remaining(0.2))

        # 5 ---------------------------------------------------------------- ponder P5
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(head), FadeOut(rows), FadeOut(urls), run_time=0.7)
            card = ponder_show(self, "Why couldn't we just add\ndeploy-on-merge to ci.yml?")
        ponder_drain(self, card, 8)
        self.play(FadeOut(card), run_time=0.5)

        # 6 ---------------------------------------------------------------- the answer: key, lock, owner
        with self.voiceover(SAY[5]) as vo:
            k = VGroup(key_icon(), serif("AWS credentials in CI", 22)).arrange(DOWN, buff=0.25)
            l = VGroup(padlock(S.GREY, 0.6), serif("an IAM change", 22)).arrange(DOWN, buff=0.25)
            p = VGroup(person_icon(), serif("the account owner", 22)).arrange(DOWN, buff=0.25)
            chain = VGroup(k, l, p).arrange(RIGHT, buff=1.6).move_to([0, 1.3, 0])
            a1 = Arrow(k.get_right(), l.get_left(), buff=0.2, color=S.GREY, stroke_width=3)
            a2 = Arrow(l.get_right(), p.get_left(), buff=0.2, color=S.GREY, stroke_width=3)
            self.play(FadeIn(k, shift=UP * 0.2), run_time=0.6)
            vo.wait_until("which means a new IAM")
            self.play(GrowArrow(a1), FadeIn(l, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("The team rule")
            quote = serif("“Never create or change IAM roles, policies or account settings.”", 24)
            src = VGroup(source_tag("notes"), mono("AGENTS.md:44", 20, S.GREY)).arrange(RIGHT, buff=0.2)
            qbox_in = VGroup(quote, src).arrange(DOWN, buff=0.25)
            qbox = SurroundingRectangle(qbox_in, buff=0.3, corner_radius=0.14, stroke_color=S.WHITE,
                                        stroke_width=2)
            qg = VGroup(qbox, qbox_in).move_to([0, -1.5, 0])
            self.play(Create(qbox), FadeIn(qbox_in), run_time=0.9)
            vo.wait_until("Only the account owner")
            self.play(GrowArrow(a2), FadeIn(p, shift=UP * 0.2), run_time=0.8)
            self.play(Indicate(p, color=S.YELLOW), run_time=0.8)
            self.wait(vo.remaining(0.2))
        self.wait(0.6)
        clear(self, 0.8)
