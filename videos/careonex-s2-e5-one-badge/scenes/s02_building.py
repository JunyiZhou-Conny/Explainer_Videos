"""S02 · Two businesses, one building (V-E FencedBuilding).

1. The ORANGE dashed account draws ("one AWS account · one bill · us-east-1"); a GOLD bill pulses; a map inset lights
   us-east-1 (still true · season 1); the IAM rulebook card. Course tag AC215 L15, 01:10; TEAM NOTES :22.
2. The glass wall slides in; production's rooms dim behind it with the plaque; the AC215 door; five badges queue;
   Nadir's second gold-edged key AC215-Admin. Ribbon 09-29 (M1).
3. The naming fence: ac215-* stamp (GREEN, YELLOW underline) vs blurred careonex-*; a pulse from the door reaches only
   ac215-*; another bounces off the glass. Quote TEAM_SETUP.md:45-46.
4. Side note: why not a separate account (TEAM_SETUP.md:525).
5. Quick check: careonex-test; a badge bounces at the glass; answer card.
"""

from manim import *

from common import (ACCOUNT_C, BADGE_C, ERR_C, MONEY_C, NADIR_C, NARRATION, OK_C, PATTERN_C, PREFIX_C, QUESTION_C,
                    ROUTE_C, TEAM, WHO_C, answer_card, badge, blurred_stub, building, card, chip, course_tag,
                    evidence_tag, mark_bad, mono, quick_check, ribbon, sans, serif, still_true, store_box)
from explainer import style as S
from explainer.scene import VoiceScene

SAY = NARRATION["S02"]

B_Y = 0.15          # building centre y


def map_inset() -> VGroup:
    """A schematic US east coast (GREY outline) with a lit dot: us-east-1 · Northern Virginia."""
    frame = RoundedRectangle(width=4.2, height=2.5, corner_radius=0.12, stroke_color=S.GREY_DARK,
                             stroke_width=2).set_fill(S.BG, 0.9)
    coast = VMobject(stroke_color=S.GREY, stroke_width=2.5).set_points_smoothly([
        [-0.2, 1.0, 0], [0.35, 0.85, 0], [0.55, 0.55, 0], [0.3, 0.3, 0], [0.45, 0.05, 0], [0.25, -0.15, 0],
        [0.2, -0.45, 0], [-0.05, -0.75, 0], [0.1, -1.0, 0]])
    coast.move_to(frame).shift(RIGHT * 1.2)
    dot = Dot(coast.point_from_proportion(0.52) + LEFT * 0.15, radius=0.09, color=ACCOUNT_C)
    lab = VGroup(mono("us-east-1", 20, ACCOUNT_C), serif("Northern Virginia", 20, S.WHITE)
                 ).arrange(DOWN, buff=0.06, aligned_edge=RIGHT)
    lab.next_to(dot, LEFT, buff=0.2)
    g = VGroup(frame, coast, dot, lab)
    g.dot = dot
    return g


def prod_rooms(width: float) -> VGroup:
    """Production's rooms, generic (never what they hold): name + blurred careonex stub, dimmed ORANGE."""
    rows = VGroup()
    for name in ("cluster", "database", "load balancer", "bucket", "secret"):
        fr = RoundedRectangle(width=width, height=0.5, corner_radius=0.08, stroke_color=ACCOUNT_C,
                              stroke_width=2).set_fill(ACCOUNT_C, 0.06)
        t = serif(name, 20, S.WHITE).next_to(fr.get_left(), RIGHT, buff=0.18)
        st = blurred_stub(size=20, width=1.9).next_to(fr.get_right(), LEFT, buff=0.12)
        row = VGroup(fr, t, st).set_opacity(0.55)
        fr.set_fill(ACCOUNT_C, 0.06)
        rows.add(row)
    return rows.arrange(DOWN, buff=0.12)


def door() -> VGroup:
    d = RoundedRectangle(width=1.1, height=0.55, corner_radius=0.06, stroke_color=BADGE_C,
                         stroke_width=2.5).set_fill(S.BG, 1)
    return VGroup(d, mono("AC215", 20, BADGE_C).move_to(d))


def mini_badge(name: str, color: str) -> VGroup:
    fr = RoundedRectangle(width=1.05, height=0.62, corner_radius=0.08, stroke_color=BADGE_C,
                          stroke_width=2.5).set_fill(BADGE_C, 0.06)
    b = VGroup(fr, mono("AC215", 20, BADGE_C).move_to(fr))
    lab = sans(name, 20, color).next_to(b, DOWN, buff=0.08)
    g = VGroup(b, lab)
    g.card = b
    return g


def admin_key() -> VGroup:
    """Nadir's second, gold-edged key AC215-Admin."""
    c = chip("AC215-Admin", NADIR_C, size=20, fill=0.15)
    ring = Circle(radius=0.12, stroke_color=NADIR_C, stroke_width=3).next_to(c, LEFT, buff=0.04)
    return VGroup(ring, c)


class FencedBuilding(VoiceScene):
    def construct(self):
        b = building(width=12.4, height=4.6, rooms=False)
        b.shift(UP * (B_Y - b.outline.get_center()[1]))
        b.remove(b.door)
        b.door = door().move_to(b.door)
        b.prod = prod_rooms(12.4 * 0.4 - 0.5)
        b.prod.next_to(b.plaque, DOWN, buff=0.2)
        glass_x = b.glass.get_center()[0]
        right_x0 = glass_x + 0.2
        right_x1 = b.outline.get_right()[0] - 0.2

        # 1 ---------------------------------------------------------------- account, region, IAM
        with self.voiceover(SAY[0]) as vo:
            ct = course_tag("AC215 L15, 01:10").to_corner(UR, buff=0.4).shift(LEFT * 0.15)
            tag = evidence_tag("notes", "TEAM_SETUP.md:22").next_to(ct, LEFT, buff=0.3)
            vo.wait_until("An AWS account")
            self.play(Create(b.outline), run_time=1.6)
            self.play(FadeIn(b.label, shift=DOWN * 0.1), FadeIn(ct), FadeIn(tag), run_time=0.7)
            vo.wait_until("one bill")
            bill = VGroup(RoundedRectangle(width=1.6, height=0.9, corner_radius=0.08, stroke_color=MONEY_C,
                                           stroke_width=2.5).set_fill(MONEY_C, 0.12),
                          sans("one bill", 22, MONEY_C))
            bill[1].move_to(bill[0])
            bill.move_to([0, B_Y, 0])
            dots = VGroup(*[Dot([x, y, 0], radius=0.07, color=MONEY_C)
                            for x, y in ((-4.5, 1.2), (-3.5, -1.3), (3.8, 1.4), (4.6, -1.0), (1.5, -1.6))])
            self.play(FadeIn(dots, lag_ratio=0.2), run_time=0.6)
            self.play(*[d.animate.move_to(bill) for d in dots], FadeIn(bill, scale=0.8), run_time=1.1)
            self.remove(dots)
            self.play(Indicate(bill, color=MONEY_C), run_time=0.6)
            vo.wait_until("A region")
            m = map_inset().move_to([-3.3, B_Y, 0])
            st = still_true(size=20).next_to(m[0], UP, buff=0.1).align_to(m[0], LEFT)
            self.play(FadeOut(bill), FadeIn(m), FadeIn(st), run_time=0.8)
            vo.wait_until("Northern Virginia")
            self.play(Flash(m.dot, color=ACCOUNT_C, line_length=0.2), m.dot.animate.scale(1.5), run_time=0.8)
            vo.wait_until("And IAM")
            iam = card("IAM = the security desk's rulebook:\nwho may do which action\nto which thing",
                       color=S.WHITE, width=5.6, size=26)
            iam.move_to([2.9, B_Y, 0])
            self.play(FadeIn(iam, shift=LEFT * 0.2), run_time=0.8)
            vo.wait_until("who may do")
            self.play(Indicate(iam.body, color=S.WHITE, scale_factor=1.04), run_time=1.0)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- the glass wall, the visitors
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(m, st, iam, tag)), run_time=0.6)
            vo.wait_until("This building is not ours")
            g0 = b.glass.copy().move_to([b.outline.get_left()[0] + 0.2, B_Y, 0]).set_opacity(0)
            self.play(Transform(g0, b.glass), run_time=1.0)
            self.remove(g0)
            self.add(b.glass)
            vo.wait_until("behind a glass wall")
            self.play(FadeIn(b.plaque, shift=DOWN * 0.1), LaggedStart(*[FadeIn(r) for r in b.prod], lag_ratio=0.2),
                      run_time=1.8)
            vo.wait_until("We are visitors")
            self.play(FadeIn(b.door, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("In September")
            rib = ribbon(y=-3.1, cursor="09-29", size=20, labels=("09-29", "10-20", "11-04", "11-11", "11-26"))
            fl_dot = Dot([rib.x("09-29"), -3.1, 0], radius=0.07, color=S.WHITE)
            fl_txt = sans("M1 · Identity Center on · AC215 set · four teammates", 20, S.WHITE)
            fl_txt.next_to(fl_dot, RIGHT, buff=0.15).shift(UP * 0.22)
            self.play(FadeIn(rib), FadeIn(fl_dot), FadeIn(fl_txt, shift=RIGHT * 0.1), run_time=0.8)
            vo.wait_until("made one kind")
            q = VGroup(*[mini_badge(n, WHO_C[n]) for n in TEAM]).arrange(RIGHT, buff=0.25)
            q.move_to([(right_x0 + right_x1) / 2, B_Y - 1.0, 0])
            self.play(Indicate(b.door, color=BADGE_C), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.3) for x in q], lag_ratio=0.2), run_time=1.6)
            vo.wait_until("He keeps")
            key = admin_key().next_to(q[4], UP, buff=0.2)
            if key.get_right()[0] > right_x1:
                key.shift(LEFT * (key.get_right()[0] - right_x1))
            self.play(FadeIn(key, shift=DOWN * 0.2), Indicate(q[4].card, color=NADIR_C), run_time=0.9)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- the naming fence
        with self.voiceover(SAY[2]) as vo:
            ours = chip("ac215-*", PATTERN_C, size=28, fill=0.15)
            ul = Line(ours.label.get_corner(DL) + DOWN * 0.06, ours.label.get_corner(DR) + DOWN * 0.06,
                      color=PREFIX_C, stroke_width=3)
            ours_g = VGroup(ours, ul).move_to([(right_x0 + right_x1) / 2 - 1.6, B_Y + 1.3, 0])
            theirs = VGroup(blurred_stub("careonex-*", size=24, width=3.2))
            bg = RoundedRectangle(width=theirs.width + 0.3, height=theirs.height + 0.25, corner_radius=0.1,
                                  stroke_color=ACCOUNT_C, stroke_width=2).set_fill(S.BG, 0.92)
            theirs = VGroup(bg, theirs.move_to(bg)).move_to([b.left_center[0], B_Y - 1.85, 0])
            self.play(FadeIn(ours_g, scale=1.2), run_time=0.7)
            vo.wait_until("Everything production owns")
            self.play(FadeIn(theirs, scale=1.2), run_time=0.7)
            vo.wait_until("Our rulebook")
            p1 = Dot(b.door.get_center(), radius=0.1, color=ROUTE_C).set_z_index(5)
            path1 = VMobject().set_points_smoothly([b.door.get_center(), b.door.get_center() + UP * 0.9 + RIGHT * 0.9,
                                                    ours_g.get_bottom() + DOWN * 0.1])
            self.play(MoveAlongPath(p1, path1), run_time=1.0)
            self.play(Flash(ours_g, color=OK_C), ours.bg.animate.set_fill(PATTERN_C, 0.35), FadeOut(p1), run_time=0.6)
            p2 = Dot(b.door.get_center(), radius=0.1, color=ROUTE_C).set_z_index(5)
            hit = [glass_x + 0.15, B_Y - 0.4, 0]
            self.play(p2.animate.move_to(hit), run_time=0.8)
            xm = mark_bad(0.22).move_to(hit).shift(LEFT * 0.35)
            self.play(p2.animate.set_color(ERR_C).shift(RIGHT * 0.5), FadeIn(xm), run_time=0.4)
            self.play(FadeOut(p2), run_time=0.3)
            quote = serif("\u201ceverything the course creates is named ac215-*;\nevery production resource"
                          " is named careonex-*\nand never appears below\u201d", 22, S.GREY)
            if quote.width > right_x1 - right_x0 - 0.3:
                quote.scale_to_fit_width(right_x1 - right_x0 - 0.3)
            quote.move_to([(right_x0 + right_x1) / 2, ours_g.get_bottom()[1] - 0.3 - quote.height / 2, 0])
            src = evidence_tag("notes", "TEAM_SETUP.md:45-46").next_to(ct, LEFT, buff=0.3)
            self.play(FadeIn(quote), FadeIn(src), FadeOut(key), run_time=0.7)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- why not a separate account?
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(quote, xm, src)), run_time=0.5)
            note = card("Why not a separate account?\n“Acceptable for a course team\nworking on synthetic data”\n"
                        "move if the team grows\nor real calls arrive", color=S.GREY, width=5.2, size=24)
            note.move_to([(right_x0 + right_x1) / 2 + 0.4, B_Y + 0.75, 0])
            src2 = evidence_tag("notes", "TEAM_SETUP.md:525").next_to(ct, LEFT, buff=0.3)
            self.play(FadeOut(ours_g), FadeIn(note, shift=UP * 0.2), FadeIn(src2), run_time=0.8)
            vo.wait_until("and say to move")
            self.play(Indicate(note.body, color=S.WHITE, scale_factor=1.03), run_time=1.0)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- quick check
        with self.voiceover(SAY[4]) as vo:
            walker = q[2].card.copy()
            self.add(walker)
            self.play(FadeOut(note), FadeOut(src2), FadeOut(q), walker.animate.move_to([right_x1 - 0.8, B_Y + 0.1, 0]),
                      run_time=0.6)
            qc = quick_check("A new bucket is called careonex-test.\nCan your badge touch it?", width=6.6, size=24)
            qc.move_to([(right_x0 + right_x1) / 2, B_Y + 1.15, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.7)
            bucket = store_box("careonex-test", None, tag="S3", width=b.prod.width, name_size=20, tag_size=20).move_to([b.left_center[0], B_Y + 0.3, 0])
            bucket_bg = BackgroundRectangle(bucket, color=S.BG, fill_opacity=0.95, buff=0.1)
            self.play(FadeIn(bucket_bg), FadeIn(bucket, scale=0.8), run_time=0.6)
            vo.wait_until("No.")
            self.play(walker.animate.move_to([glass_x + 0.75, B_Y + 0.1, 0]), run_time=0.9)
            xm2 = mark_bad(0.3).move_to([glass_x, B_Y + 0.1, 0]).set_z_index(6)
            self.play(FadeIn(xm2, scale=1.4), walker.animate.shift(RIGHT * 0.3).set_color(ERR_C), run_time=0.4)
            vo.wait_until("The rulebook never")
            ans = answer_card("No: the rulebook only names ac215-*,\nand silence means no.", width=5.6, size=24)
            ans.move_to([qc.get_center()[0], B_Y - 1.2, 0])
            self.play(FadeIn(ans, shift=UP * 0.15), run_time=0.7)
            self.wait(vo.remaining())
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
