"""S16 · Recap and test yourself (RecapBadge).

0. The Part 1 journey tracker lights station by station while five thumbnails (badge handshake, mount tunnel,
   rulebook evaluator, hat rack, atlas) shrink onto the fenced building; caption "one building · one badge ·
   one rulebook · six hats · five shelves".
1. The calendar ribbon replays the staircase: M1 09-29 -> M2 10-03, 10-20 -> M3 11-04, 11-11, then the RED
   "deleted 11-26" stamp lands on the ECS slab, then M4 "no new AWS" (a flat line).
2. The three hook lines return, each answered in one line.
3. Three places code runs: your laptop (badge through the tunnel), the M3 cloud (a hat, deleted 11-26), a grader's
   laptop / CI runner (no badge, mock mode; glows, M4 stamp).
4. Quick check q7 -> "Nothing. It deleted the one thing that billed by the hour."
5. "Test yourself" card (7 questions, BRIEF "Recap"; answers in exercises.md), next-episode chips.
TAGS: TEAM NOTES (docs/milestone4/design.md:245-249); READ IN CODE (docker-compose.mock.yml:15,21).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BADGE_C, CODE_C, ERR_C, LAPTOP_C, NARRATION, OK_C, QUESTION_C, ROUTE_C, STATIONS,
                    answer_card, badge, building, chip, cloud, evidence_tag, hat, mark_bad, mark_ok,
                    milestone_stamp, mono, quick_check, ribbon, sans, serif, stamp, tunnel)

SAY = NARRATION["S16"]


# ------------------------------------------------------------------ helpers (this scene only)
def light(c, color=ROUTE_C, fill=0.35):
    return c.bg.animate.set_stroke(color).set_fill(color, fill)


def strip_text(m):
    for sub in list(m.submobjects):
        if isinstance(sub, Text):
            m.remove(sub)
        else:
            strip_text(sub)
    return m


def plain_badge(scale: float = 0.5, grey: bool = False) -> VGroup:
    """The WHITE badge without its tiny lettering (too small to read at thumbnail size)."""
    return strip_text(badge(scale=scale, grey=grey))


def thumb_badge() -> VGroup:
    return plain_badge(0.5)


def thumb_tunnel() -> VGroup:
    a = RoundedRectangle(width=0.42, height=0.42, corner_radius=0.06, stroke_color=LAPTOP_C, stroke_width=2.5)
    b = RoundedRectangle(width=0.42, height=0.42, corner_radius=0.06, stroke_color=CODE_C,
                         stroke_width=2.5).set_fill(CODE_C, 0.15)
    b.next_to(a, RIGHT, buff=0.45)
    t = tunnel(a, b, width=0.16)
    return VGroup(t, a, b)


def thumb_rulebook() -> VGroup:
    page = RoundedRectangle(width=0.85, height=0.75, corner_radius=0.06, stroke_color=S.WHITE, stroke_width=2)
    rows = VGroup(*[Line(LEFT * 0.28, RIGHT * 0.28, color=c, stroke_width=3)
                    for c in (S.WHITE, S.WHITE, ERR_C, S.WHITE)]).arrange(DOWN, buff=0.11).move_to(page)
    return VGroup(page, rows)


def thumb_hats() -> VGroup:
    return VGroup(*[hat(width=0.42) for _ in range(3)]).arrange(RIGHT, buff=0.06)


def thumb_atlas() -> VGroup:
    cols = VGroup()
    for n in (3, 2, 3, 2, 3):
        col = VGroup(*[Rectangle(width=0.14, height=0.13, stroke_color=AWS_C, stroke_width=1.5).set_fill(AWS_C, 0.3)
                       for _ in range(n)]).arrange(DOWN, buff=0.05)
        cols.add(col)
    return cols.arrange(RIGHT, buff=0.06, aligned_edge=UP)


def panel(title_text: str, color, width=4.0, height=3.5) -> VGroup:
    bg = RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=color,
                          stroke_width=2.5).set_fill(S.BG, 0.9)
    t = sans(title_text, 22, color).next_to(bg.get_top(), DOWN, buff=0.18)
    g = VGroup(bg, t)
    g.bg, g.title = bg, t
    return g


class RecapBadge(VoiceScene):
    def construct(self):
        # 0 ------------------------------------------------------------- tracker + five thumbnails on the building
        with self.voiceover(SAY[0]) as vo:
            trk = VGroup(*[chip(s.split(" ", 1)[0], S.GREY_DARK, size=20, fill=0.06) for s in STATIONS])
            trk.arrange(RIGHT, buff=0.32)
            arrows = VGroup(*[Line(a.get_right(), b.get_left(), color=S.GREY_DARK, stroke_width=2)
                              for a, b in zip(trk, trk[1:])])
            trk_lab = sans("Part 1 · the badge's journey", 20, S.GREY)
            top = VGroup(trk_lab, VGroup(trk, arrows)).arrange(RIGHT, buff=0.35).to_edge(UP, buff=0.4)
            bld = building(width=11.6, height=4.2, split=0.4, size=20, rooms=False)
            bld.move_to([0, -0.35, 0])
            bld.door.scale(1.15)
            prod_t = VGroup(serif("production's rooms", 22, AWS_C),
                            serif("(not ours to open)", 22, S.GREY)).arrange(DOWN, buff=0.1)
            prod_t.move_to(bld.left_center).set_opacity(0.6)
            bld.add(prod_t)
            self.play(FadeIn(top), FadeIn(bld), run_time=0.8)

            thumbs = [("badge", thumb_badge()), ("tunnel", thumb_tunnel()), ("rulebook", thumb_rulebook()),
                      ("six hats", thumb_hats()), ("atlas", thumb_atlas())]
            rx = bld.right_center[0]
            xs = [rx - 2.8 + 1.4 * i for i in range(5)]
            groups = []
            for (name, th), x in zip(thumbs, xs):
                th.scale_to_fit_height(min(th.height, 0.75))
                if th.width > 1.2:
                    th.scale_to_fit_width(1.2)
                lab = sans(name, 20, S.WHITE).next_to(th, DOWN, buff=0.15)
                g = VGroup(th, lab).move_to([x, -0.05, 0])
                groups.append(g)
            cap = serif("one building · one badge · one rulebook · six hats · five shelves", 26, QUESTION_C)
            cap.move_to([0, -3.05, 0])
            anchors = [None, "one badge", "one rulebook", "six hats", "and five shelves"]
            for i, (g, a) in enumerate(zip(groups, anchors)):
                if a:
                    vo.wait_until(a)
                big = g.copy().scale(2.2).move_to([g.get_center()[0], 1.4, 0])
                lit = [light(trk[j]) for j in range(2 * i, 2 * i + 2)]
                self.play(FadeIn(big, scale=0.8), *lit, run_time=0.35)
                self.play(ReplacementTransform(big, g), run_time=0.45)
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.4)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(top, bld, *groups, cap)), run_time=0.5)

        # 1 ------------------------------------------------------------- the calendar replays the staircase
        with self.voiceover(SAY[1]) as vo:
            rib = ribbon(y=-2.3, cursor="09-29", size=20, labels=("09-29", "10-20", "11-04", "11-11", "11-26"))
            self.play(FadeIn(rib), run_time=0.5)
            base = -2.3
            spans = [("09-29", "10-03", 0.45), ("10-03", "10-20", 0.95), ("10-20", "11-04", 1.25),
                     ("11-04", "11-11", 1.75), ("11-11", "11-26", 2.3)]
            steps = []
            for i, (a, b, h) in enumerate(spans):
                x0, x1 = rib.x(a), rib.x(b)
                r = Rectangle(width=x1 - x0, height=h, stroke_color=S.WHITE, stroke_width=2)
                r.set_fill(S.WHITE, 0.08 + 0.04 * i).move_to([(x0 + x1) / 2, base + h / 2, 0])
                steps.append(r)
            ms = [("M1", 0), ("M2", 1), ("M3", 3)]
            mchips = {}
            for m, i in ms:
                mchips[m] = milestone_stamp(m, size=20).next_to(steps[i], UP, buff=0.1)
            legend = [sans("M1 · the badge and its first door (Nova Sonic)", 22, S.WHITE),
                      sans("M2 · the library doors (S3, vectors, KB, Titan)", 22, S.WHITE),
                      sans("M3 · compute and operations (SageMaker, ECR, ECS, logs)", 22, S.WHITE)]
            leg = VGroup(*legend).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            leg.move_to([-6.3 + leg.width / 2, 3.25 - leg.height / 2, 0])

            self.play(rib.cursor.animate.move_to(rib.cursor_at("10-03")), GrowFromEdge(steps[0], DOWN),
                      FadeIn(mchips["M1"]), FadeIn(legend[0]), run_time=0.9)
            vo.wait_until("the library doors")
            self.play(rib.cursor.animate.move_to(rib.cursor_at("10-20")), GrowFromEdge(steps[1], DOWN),
                      FadeIn(mchips["M2"]), FadeIn(legend[1]), run_time=0.8)
            self.play(rib.cursor.animate.move_to(rib.cursor_at("11-04")), GrowFromEdge(steps[2], DOWN),
                      run_time=0.6)
            vo.wait_until("and compute and operations")
            self.play(rib.cursor.animate.move_to(rib.cursor_at("11-11")), GrowFromEdge(steps[3], DOWN),
                      FadeIn(mchips["M3"]), FadeIn(legend[2]), run_time=0.7)
            ecs = chip("ECS service · $/h", AWS_C, size=20, mono_font=False, fill=0.3)
            self.play(rib.cursor.animate.move_to(rib.cursor_at("11-26")), GrowFromEdge(steps[4], DOWN),
                      run_time=0.7)
            ecs.next_to(steps[4], UP, buff=0.12)
            self.play(FadeIn(ecs, shift=DOWN * 0.1), run_time=0.4)
            st = stamp("deleted 11-26", ERR_C, size=22).next_to(ecs, UP, buff=0.2)
            cut = Line(ecs.get_left(), ecs.get_right(), color=ERR_C, stroke_width=4)
            self.play(FadeIn(st, scale=1.4), Create(cut), ecs.animate.set_opacity(0.45), run_time=0.5)
            vo.wait_until("Milestone four added")
            flat = DashedLine([rib.x("11-26"), base + 2.3, 0], [6.3, base + 2.3, 0], color=S.GREY, stroke_width=3)
            m4 = VGroup(milestone_stamp("M4", 20), sans("no new AWS", 22, OK_C)).arrange(RIGHT, buff=0.15)
            m4.next_to(st, UP, buff=0.3).align_to(flat, RIGHT)
            self.play(rib.cursor.animate.move_to(rib.cursor_at("12-01")), Create(flat), FadeIn(m4), run_time=0.8)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(rib, *steps, *mchips.values(), leg, ecs, cut, st, flat, m4)), run_time=0.5)

        # 2 ------------------------------------------------------------- the three hook lines, answered
        with self.voiceover(SAY[2]) as vo:
            head = sans("the three lines from the start", 26, QUESTION_C).to_edge(UP, buff=0.4)
            rows_spec = [("line 1 · signed in", OK_C, "an 8-hour SSO badge", "You were signed in"),
                         ("line 2 · can see their names", S.WHITE, "some lists can't be fenced by name",
                          "You could see"),
                         ("line 2 · can't read one", ERR_C, "no rule says yes · silence means no",
                          "You could not read"),
                         ("line 3 · app says: not signed in", ERR_C, "a check stricter than the lock",
                          "And the voice client")]
            lefts, arrs, rights = [], [], []
            for i, (q, qc, a, _) in enumerate(rows_spec):
                y = 1.9 - 1.25 * i
                lc = chip(q, qc, size=22, mono_font=False, fill=0.1)
                lc.move_to([-6.3 + lc.width / 2, y, 0])
                ar = Arrow([-1.6, y, 0], [-0.6, y, 0], color=ROUTE_C, buff=0, stroke_width=4)
                rc = answer_card(a, width=6.6, size=24)
                rc.move_to([-0.4 + rc.width / 2, y, 0])
                lefts.append(lc)
                arrs.append(ar)
                rights.append(rc)
            self.play(FadeIn(head), LaggedStart(*[FadeIn(l, shift=RIGHT * 0.2) for l in lefts], lag_ratio=0.2),
                      run_time=1.0)
            for (q, qc, a, anchor), ar, rc in zip(rows_spec, arrs, rights):
                vo.wait_until(anchor)
                self.play(GrowArrow(ar), run_time=0.3)
                self.play(FadeIn(rc, shift=RIGHT * 0.3), run_time=0.5)
            mini = plain_badge(0.35).next_to(rights[0], RIGHT, buff=0.15)
            self.play(FadeIn(mini), run_time=0.3)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(head, *lefts, *arrs, *rights, mini)), run_time=0.5)

        # 3 ------------------------------------------------------------- three places code runs
        with self.voiceover(SAY[3]) as vo:
            head = sans("three places our code runs", 26, QUESTION_C).to_edge(UP, buff=0.4)
            p1 = panel("your laptop", LAPTOP_C).move_to([-4.3, 0.35, 0])
            p2 = panel("the M3 cloud", AWS_C).move_to([0, 0.35, 0])
            p3 = panel("grader's laptop · CI runner", OK_C).move_to([4.3, 0.35, 0])
            self.play(FadeIn(head), run_time=0.4)

            vo.wait_until("On your laptop")
            b1 = plain_badge(0.42)
            box = RoundedRectangle(width=0.9, height=0.7, corner_radius=0.08, stroke_color=CODE_C,
                                   stroke_width=2.5).set_fill(CODE_C, 0.15)
            box_l = sans("app", 20, S.WHITE).move_to(box)
            VGroup(b1, VGroup(box, box_l)).arrange(RIGHT, buff=1.0).move_to(p1.bg.get_center() + UP * 0.05)
            tn = tunnel(b1, box, width=0.22)
            cap1 = serif("badge through the tunnel", 22, S.WHITE).next_to(p1.bg.get_bottom(), UP, buff=0.25)
            self.play(FadeIn(p1), FadeIn(b1), FadeIn(box), FadeIn(box_l), run_time=0.6)
            self.play(Create(tn), run_time=0.5)
            pk = Dot(tn.start, radius=0.07, color=QUESTION_C)
            self.play(FadeIn(pk), run_time=0.15)
            self.play(pk.animate.move_to(tn.end), run_time=0.6)
            self.play(FadeOut(pk), FadeIn(cap1), run_time=0.3)

            vo.wait_until("In the Milestone three cloud")
            cl = cloud("", width=2.6).move_to(p2.bg.get_center() + UP * 0.1)
            ht = hat(width=0.8).move_to(cl.shape.get_center() + UP * 0.05)
            cap2 = serif("a hat · deleted 11-26", 22, S.WHITE).next_to(p2.bg.get_bottom(), UP, buff=0.25)
            self.play(FadeIn(p2), FadeIn(cl), run_time=0.5)
            self.play(FadeIn(ht, shift=DOWN * 0.3), FadeIn(cap2), run_time=0.5)
            st2 = stamp("deleted 11-26", ERR_C, size=20).move_to(cl.get_center() + DOWN * 0.15)
            self.play(FadeIn(st2, scale=1.4), VGroup(cl, ht).animate.set_opacity(0.35), run_time=0.5)

            vo.wait_until("And on a grader's")
            gb = plain_badge(0.42, grey=True).move_to(p3.bg.get_center() + UP * 0.35 + LEFT * 0.8)
            cross = mark_bad(0.5).move_to(gb)
            mock = chip("mock mode", OK_C, size=22, mono_font=False, fill=0.2)
            mock.move_to(p3.bg.get_center() + UP * 0.35 + RIGHT * 0.9)
            cap3 = serif("no badge at all", 22, S.WHITE).next_to(p3.bg.get_bottom(), UP, buff=0.25)
            self.play(FadeIn(p3), FadeIn(gb), run_time=0.5)
            self.play(FadeIn(cross), FadeIn(mock, shift=LEFT * 0.2), FadeIn(cap3), run_time=0.5)
            src = evidence_tag("code", "docker-compose.mock.yml:15,21").next_to(p3, DOWN, buff=0.3)
            src.align_to(p3, RIGHT)
            self.play(FadeIn(src), run_time=0.3)

            vo.wait_until("Milestone four is graded")
            glow = p3.bg.copy().set_fill(opacity=0).set_stroke(QUESTION_C, 6)
            m4 = stamp("M4 graded here", QUESTION_C, size=20, angle=-0.08).move_to(p3.bg.get_center() + DOWN * 0.45)
            self.play(Create(glow), p1.animate.set_opacity(0.4), p2.animate.set_opacity(0.4), run_time=0.6)
            notes = evidence_tag("notes", "docs/milestone4/design.md:245-249").next_to(src, DOWN, buff=0.15)
            notes.align_to(p3, RIGHT)
            self.play(FadeIn(m4, scale=1.3), FadeIn(notes), run_time=0.5)
            self.wait(vo.remaining())
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)

        # 4 ------------------------------------------------------------- quick check
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Which of these did Milestone 4 add to AWS?", width=9.0, size=28).move_to([0, 2.2, 0])
            opts = VGroup(*[chip(t, S.WHITE, size=24, mono_font=False, fill=0.06)
                            for t in ("a role", "a bucket", "a service", "nothing")]).arrange(RIGHT, buff=0.5)
            opts.move_to([0, 0.6, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.1), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(o, shift=UP * 0.1) for o in opts], lag_ratio=0.2), run_time=0.8)
            vo.wait_until("Nothing. It deleted")
            strikes = [Line(o.get_left(), o.get_right(), color=ERR_C, stroke_width=4) for o in opts[:3]]
            self.play(*[Create(s) for s in strikes], *[o.animate.set_opacity(0.4) for o in opts[:3]],
                      opts[3].bg.animate.set_stroke(OK_C).set_fill(OK_C, 0.25), run_time=0.5)
            ok = mark_ok(0.4).next_to(opts[3], RIGHT, buff=0.15)
            ans = answer_card("Nothing. It deleted the one thing\nthat billed by the hour.", width=8.0, size=28)
            ans.move_to([0, -1.2, 0])
            self.play(FadeIn(ok), FadeIn(ans, shift=UP * 0.1), run_time=0.5)
            self.wait(vo.remaining())
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)

        # 5 ------------------------------------------------------------- test yourself + next episodes
        with self.voiceover(SAY[5]) as vo:
            qs = ["1. Caller ARN: account, role, session. Where is the permission set?",
                  "2. Order the sign-in steps. Which one has a clock?",
                  "3. just up says \"Sign in first\". Who printed it, and why before Docker?",
                  "4. Why does an empty ~/.aws/credentials calm the voice CLI?",
                  "5. One Allow plus one Deny; a request matching nothing. What happens?",
                  "6. Who wears the SageMaker hat? Why not hand the ECS hat to Lambda?",
                  "7. One door each: billing, free, allowed-unused, eval-only, never used."]
            hd = VGroup(sans("TEST YOURSELF", 24, QUESTION_C),
                        sans("answers in exercises.md", 20, S.GREY)).arrange(RIGHT, buff=0.4)
            body = VGroup(*[serif(q, 24) for q in qs]).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            inner = VGroup(hd, body).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
            if inner.width > 11.8:
                inner.scale_to_fit_width(11.8)
            bg = RoundedRectangle(width=inner.width + 0.5, height=inner.height + 0.45, corner_radius=0.14,
                                  stroke_color=QUESTION_C, stroke_width=2.5).set_fill(S.BG, 0.96)
            inner.move_to(bg)
            card = VGroup(bg, inner).move_to([0, 0.75, 0])
            self.play(FadeIn(bg), FadeIn(hd), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(q, shift=RIGHT * 0.15) for q in body], lag_ratio=0.25), run_time=2.2)

            vo.wait_until("Next, episode six")
            nxt = [("E6", "the line of code", "Next, episode six"),
                   ("E7", "the SageMaker hat at work", "episode seven"),
                   ("E8–E9", "the ECS hats", "episodes eight and nine"),
                   ("E10", "the coins", "episode ten")]
            chips = []
            for ep, what, _ in nxt:
                c = VGroup(chip(ep, ROUTE_C, size=22, fill=0.25), serif(what, 22, S.WHITE)).arrange(RIGHT, buff=0.12)
                chips.append(c)
            row = VGroup(*chips).arrange(RIGHT, buff=0.4)
            if row.width > 12.6:
                row.scale_to_fit_width(12.6)
            row.move_to([0, -2.75, 0])
            nl = sans("NEXT", 20, S.GREY).next_to(row, UP, buff=0.15).align_to(row, LEFT)
            self.play(FadeIn(nl), FadeIn(chips[0], shift=UP * 0.1), run_time=0.4)
            for c, (_, _, anchor) in zip(chips[1:], nxt[1:]):
                vo.wait_until(anchor)
                self.play(FadeIn(c, shift=UP * 0.1), run_time=0.4)
            self.wait(vo.remaining())
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
        self.wait(0.3)
