"""S14 · Teardown: what goes, what stays.

1. The calendar jumps to 11-26; a terminal types `aws ecs delete-express-gateway-service --service-arn "$SVC"`
   (deploy/retrieve/README.md:422; TEAM NOTES docs/milestone4/design.md:248).
2. The building comes down piece by piece, each stamped "deleted 11-26": task, ALB, URL, IPv4 coins, target group,
   security groups (PURPLE INFERRED: Express removes what it built). The taxi meter stops.
3. What stays lit: the ECR shelf with five crates (cents a month), the secret's locker (E9), the diary (30-day
   retention; PURPLE "survived?"), three team alarms (PURPLE, E10).
4. The laptop: `just ui-cloud` → RED "fails to connect" (README.md:186-189). "M5 recreates it from the runbook" +
   PURPLE "fix the stale lines first (E9)".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, DELETE_CMD, ERR_C, GUESS_C, LAYER_C, MONEY_C, NARRATION, OK_C, PORT_C, TRACK_P2,
                    aws_box, chip, crate, deleted_stamp, evidence_tag, inferred, meter_reading,
                    mono, sans, serif, street_sign, taxi_meter, terminal, tracker)

SAY = NARRATION["S14"]


# ------------------------------------------------------------------ helpers (this scene only)
def dim_all(g, k: float = 0.25):
    """Dim every part of a group (strokes, fills and text) to k of what it was."""
    for m in g.get_family():
        if isinstance(m, VMobject):
            m.set_stroke(opacity=m.get_stroke_opacity() * k, family=False)
            m.set_fill(opacity=m.get_fill_opacity() * k, family=False)
    return g


def locker(color: str = AWS_C) -> VGroup:
    body = RoundedRectangle(width=0.9, height=1.1, corner_radius=0.08, stroke_color=color, stroke_width=3
                            ).set_fill(color, 0.1)
    shackle = Arc(radius=0.16, start_angle=0, angle=PI, color=color, stroke_width=3)
    lock = VGroup(RoundedRectangle(width=0.36, height=0.28, corner_radius=0.04, stroke_color=color,
                                   stroke_width=2.5).set_fill(color, 0.4))
    shackle.next_to(lock, UP, buff=0)
    VGroup(shackle, lock).move_to(body)
    return VGroup(body, shackle, lock)


def diary(color: str = AWS_C) -> VGroup:
    cover = RoundedRectangle(width=0.9, height=1.1, corner_radius=0.06, stroke_color=color, stroke_width=3
                             ).set_fill(color, 0.1)
    spine = Line(cover.get_corner(UL) + RIGHT * 0.15, cover.get_corner(DL) + RIGHT * 0.15, color=color,
                 stroke_width=3)
    lines = VGroup(*[Line(LEFT * 0.22, RIGHT * 0.22, color=color, stroke_width=1.5).move_to(
        cover.get_center() + RIGHT * 0.07 + UP * dy) for dy in (0.2, 0.0, -0.2)])
    return VGroup(cover, spine, lines)


def bell(color: str = GUESS_C) -> VGroup:
    dome = Arc(radius=0.2, start_angle=0, angle=PI, color=color, stroke_width=3)
    rim = Line(LEFT * 0.26, RIGHT * 0.26, color=color, stroke_width=3).next_to(dome, DOWN, buff=0)
    clap = Dot(radius=0.05, color=color).next_to(rim, DOWN, buff=0.03)
    return VGroup(dome, rim, clap)


def fence(color: str = AWS_C) -> VGroup:
    posts = VGroup(*[Line(DOWN * 0.3, UP * 0.3, color=color, stroke_width=3).shift(RIGHT * 0.25 * k)
                     for k in range(5)])
    rails = VGroup(*[Line(LEFT * 0.05, RIGHT * 1.05, color=color, stroke_width=2).shift(UP * dy)
                     for dy in (-0.12, 0.15)])
    return VGroup(posts, rails)


def coin2(r: float = 0.17) -> VGroup:
    """A GOLD coin with a 20 pt "$" (the shared coin's label is 16 pt)."""
    c = Circle(radius=r, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    return VGroup(c, sans("$", 20, S.BG).move_to(c))


def task_glyph() -> VGroup:
    """The Fargate task: a BLUE retrieve box inside a dashed ORANGE outline (no small labels)."""
    box = RoundedRectangle(width=1.6, height=0.55, corner_radius=0.08, stroke_color=CONT_C, stroke_width=2.5
                           ).set_fill(CONT_C, 0.15)
    t = mono("retrieve", 20, S.WHITE).move_to(box)
    out = DashedVMobject(RoundedRectangle(width=2.1, height=0.95, corner_radius=0.1), num_dashes=36
                         ).set_stroke(AWS_C, 2.5)
    return VGroup(out, box, t)


def piece(icon, label: str, color: str = AWS_C) -> VGroup:
    lab = sans(label, 22, color)
    g = VGroup(icon, lab).arrange(DOWN, buff=0.15)
    g.icon, g.label = icon, lab
    return g


class Teardown(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P2, "teardown")

        # 1 ---------------------------------------------------------------- 11-26: one command
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            x0, x1, y = -5.6, 5.6, 1.9
            base = Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=3)

            def dx(day: int) -> float:
                return x0 + (x1 - x0) * (day - 11) / 15

            ticks = VGroup(*[Line([dx(d), y - 0.08, 0], [dx(d), y + 0.08, 0], color=S.GREY, stroke_width=2)
                             for d in range(11, 27)])
            labs = VGroup(*[mono(f"11-{d}", 20, S.GREY).move_to([dx(d), y - 0.35, 0]) for d in (11, 16, 21, 26)])
            live = Rectangle(width=dx(26) - dx(11), height=0.14, stroke_width=0).set_fill(AWS_C, 0.5)
            live.move_to([(dx(11) + dx(26)) / 2, y, 0])
            livel = serif("the service exists (and bills)", 22, AWS_C).move_to([0, y + 0.4, 0])
            self.play(Create(base), FadeIn(ticks), FadeIn(labs), run_time=0.8)
            self.play(GrowFromEdge(live, LEFT), FadeIn(livel), run_time=1.2)
            marker = Triangle(color=PORT_C).set_fill(PORT_C, 1).scale(0.14).rotate(PI).move_to([dx(12), y + 0.25, 0])
            self.add(marker)
            self.play(marker.animate.move_to([dx(26), y + 0.25, 0]), run_time=0.9, rate_func=rush_into)
            self.play(Indicate(labs[3], color=PORT_C, scale_factor=1.3), run_time=0.6)
            vo.wait_until("Milestone 3 had been graded")
            graded = chip("after M3 was graded", S.GREY, size=22, mono_font=False, fill=0.06
                          ).next_to(labs[3], DOWN, buff=0.15).align_to(labs[3], RIGHT)
            self.play(FadeIn(graded), run_time=0.5)
            vo.wait_until("one command switched the meter off")
            term = terminal(["$ " + DELETE_CMD], title="11-26 · the runbook's last step", size=20)
            term.move_to([0, -0.4, 0])
            term[2].become(sans("11-26 · the runbook's last step", 20, S.GREY).move_to(term.bar))
            self.play(FadeIn(term.bar), FadeIn(term[1]), FadeIn(term[2]), FadeIn(term.body.bg), run_time=0.5)
            self.play(AddTextLetterByLetter(term.rows[0], time_per_char=0.025), run_time=1.6)
            svc = VGroup(mono('"$SVC"', 22, PORT_C), serif("= the service's name (its ARN), never shown", 22, S.GREY)
                         ).arrange(RIGHT, buff=0.2).next_to(term, DOWN, buff=0.3)
            src = evidence_tag("notes", "README.md:422 · docs/milestone4/design.md:248").next_to(svc, DOWN, buff=0.3)
            self.play(FadeIn(svc), FadeIn(src), run_time=0.6)
            vo.wait_until("delete express gateway service")
            self.play(Indicate(term.rows[0], color=ERR_C, scale_factor=1.03), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the building comes down
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(base, ticks, labs, live, livel, marker, graded, svc, src)),
                      term.animate.move_to([0, 2.55, 0]), run_time=0.7)
            task = piece(task_glyph(), "the task (Fargate)")
            alb = piece(aws_box("ALB", "load balancer", width=2.2, sub_size=20), "receptionist")
            url = piece(street_sign(f"https://<SERVICE_URL>", size=20), "the address", PORT_C)
            ips = piece(VGroup(*[coin2(0.17) for _ in range(3)]).arrange(RIGHT, buff=0.12), "public IPv4", MONEY_C)
            tg = piece(aws_box("target group", width=2.4), "target group")
            sg = piece(fence(), "security groups")
            pieces = [task, alb, url, ips, tg, sg]
            top = VGroup(task, alb, url).arrange(RIGHT, buff=0.3)
            bot = VGroup(ips, tg, sg).arrange(RIGHT, buff=0.45)
            bld = VGroup(top, bot).arrange(DOWN, buff=0.45).move_to([0, -0.85, 0])
            bld.set_x(max(-6.05 + bld.width / 2, 3.2 - bld.width / 2))
            bout = DashedVMobject(RoundedRectangle(width=bld.width + 0.5, height=bld.height + 0.5, corner_radius=0.15),
                                  num_dashes=80).set_stroke(AWS_C, 2).move_to(bld)
            blab = sans("WHAT EXPRESS BUILT", 20, AWS_C).next_to(bout, UP, buff=0.06).align_to(bout, LEFT)
            meter = taxi_meter("$0.24/h", sub="running", width=2.4, size=28).move_to([4.95, -0.6, 0])
            meter[2].become(sans("METER", 20, MONEY_C).next_to(meter.display, UP, buff=0.06).align_to(meter.display, LEFT))
            meter[3].next_to(meter.display, DOWN, buff=0.06)
            self.play(FadeIn(bld), Create(bout), FadeIn(blab), FadeIn(meter), run_time=0.9)
            for _ in range(2):
                cs = [coin2(0.15).move_to(c) for c in ips.icon]
                self.add(*cs)
                self.play(*[c.animate.move_to(meter.display) for c in cs], run_time=0.8)
                self.play(*[FadeOut(c, scale=0.3) for c in cs], Indicate(meter.display, color=MONEY_C,
                                                                         scale_factor=1.05), run_time=0.3)
            stamps = []
            for p in pieces:
                st = deleted_stamp(20).move_to(p.icon)
                stamps.append(st)
            self.play(term.rows[0].animate.set_color(ERR_C), run_time=0.3)
            order = [0, 1, 2, 3, 4, 5]
            for i in order:
                if i == 1:
                    vo.wait_until("the load balancer")
                elif i == 2:
                    vo.wait_until("the address")
                elif i == 3:
                    vo.wait_until("and its public IPs")
                self.play(FadeIn(stamps[i], scale=1.6), run_time=0.3)
                self.play(pieces[i].animate.set_opacity(0.22), run_time=0.35)
            inf = inferred("Express removes what it built").next_to(bout, DOWN, buff=0.15).align_to(bout, LEFT)
            self.play(FadeIn(inf), run_time=0.4)
            vo.wait_until("And the taxi meter stopped")
            self.play(Transform(meter.reading, meter_reading(meter, "$0.00/h", size=28)),
                      Transform(meter[3], serif("stopped", 22, OK_C).move_to(meter[3])), run_time=0.7)
            self.play(Indicate(meter.display, color=OK_C, scale_factor=1.05), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        gone = VGroup(term, bld, bout, blab, *stamps, inf, meter)

        # 3 ---------------------------------------------------------------- what stays lit
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(gone), run_time=0.6)
            head = serif("What stayed", 30, S.WHITE).move_to([0, 2.65, 0])
            self.play(FadeIn(head), run_time=0.4)
            # the shelf
            crates = VGroup(*[crate(t, width=1.45, height=0.62, size=20) for t in
                              ("dd459dd", "4e01387", "4e01387", "7ba0d70", "0d0ce6f")]).arrange(RIGHT, buff=0.1)
            plank = Line(crates.get_corner(DL) + LEFT * 0.15 + DOWN * 0.05, crates.get_corner(DR) + RIGHT * 0.15
                         + DOWN * 0.05, color=AWS_C, stroke_width=5)
            shelf_lab = VGroup(sans("ECR SHELF", 22, AWS_C), mono("ac215-retrieve · 5 boxes", 20, S.WHITE)
                               ).arrange(RIGHT, buff=0.25).next_to(plank, DOWN, buff=0.15)
            shelf = VGroup(crates, plank, shelf_lab).move_to([-1.9, 1.25, 0])
            pig = VGroup(coin2(0.17), serif("cents a month", 22, MONEY_C)).arrange(RIGHT, buff=0.12
                                                                                ).next_to(shelf, RIGHT, buff=0.5)
            vo.wait_until("The shelf, with its five boxes")
            self.play(FadeIn(plank), FadeIn(shelf_lab), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in crates],
                                                                    lag_ratio=0.15), run_time=1.0)
            glow = SurroundingRectangle(shelf, color=LAYER_C, buff=0.15, corner_radius=0.1, stroke_width=2.5)
            self.play(Create(glow), run_time=0.5)
            vo.wait_until("because they cost cents a month")
            self.play(FadeIn(pig, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Milestone 5 will need them")
            m5 = chip("M5 needs them", OK_C, size=22, mono_font=False, fill=0.1).next_to(pig, DOWN, buff=0.2
                                                                                        ).align_to(pig, LEFT)
            self.play(FadeIn(m5), run_time=0.4)

            vo.wait_until("Probably the key's locker")
            lk = piece(locker(), "the key's locker")
            lk_n = VGroup(coin2(0.17), chip("E9", S.GREY, size=20)).arrange(RIGHT, buff=0.12)
            dy = piece(diary(), "the diary")
            dy_n = VGroup(chip("30-day retention", S.GREY, size=20), inferred("survived?")
                          ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            al = piece(VGroup(*[bell() for _ in range(3)]).arrange(RIGHT, buff=0.2), "three team alarms", GUESS_C)
            al_n = VGroup(inferred(), chip("E10", S.GREY, size=20)).arrange(RIGHT, buff=0.12)
            row = VGroup(VGroup(lk, lk_n).arrange(RIGHT, buff=0.25), VGroup(dy, dy_n).arrange(RIGHT, buff=0.25),
                         VGroup(al, al_n).arrange(DOWN, buff=0.15)).arrange(RIGHT, buff=0.7).move_to([0, -1.55, 0])
            if row.width > 12.6:
                row.scale_to_fit_width(12.6)
            self.play(FadeIn(row[0]), run_time=0.6)
            vo.wait_until("and the diary too")
            self.play(FadeIn(row[1]), run_time=0.6)
            vo.wait_until("episodes nine and ten check")
            self.play(FadeIn(row[2]), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stays = VGroup(head, shelf, glow, pig, m5, row)

        # 4 ---------------------------------------------------------------- the laptop can't reach it
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(stays), run_time=0.6)
            lt = terminal(["$ just ui-cloud"], title="your laptop", size=24).move_to([-3.6, 1.2, 0])
            lt[2].become(sans("your laptop", 20, S.GREY).move_to(lt.bar))
            sign = street_sign("https://<SERVICE_URL>", size=20).move_to([3.2, 1.2, 0])
            ghost = dim_all(sign.copy(), 0.3)
            gst = deleted_stamp(18).move_to(ghost.plate)
            self.play(FadeIn(lt), FadeIn(ghost), FadeIn(gst), run_time=0.7)
            vo.wait_until("now fails to connect")
            tok = Dot(radius=0.11, color=S.YELLOW).move_to(lt.get_right())
            self.play(tok.animate.move_to(ghost.plate.get_left() + LEFT * 0.2), run_time=0.8)
            self.play(tok.animate.set_color(ERR_C), run_time=0.2)
            self.play(tok.animate.move_to(lt.get_right()), run_time=0.6)
            fail = mono("fails to connect", 26, ERR_C).next_to(lt, DOWN, buff=0.3)
            self.play(FadeOut(tok), FadeIn(fail, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("the address it points to is gone")
            src = evidence_tag("notes", "README.md:186-189").next_to(fail, DOWN, buff=0.25)
            self.play(Indicate(gst, color=ERR_C), FadeIn(src), run_time=0.7)
            vo.wait_until("Milestone 5 can recreate")
            card = VGroup(serif("M5 recreates it from the runbook", 28, S.WHITE))
            cbg = RoundedRectangle(width=card.width + 0.5, height=card.height + 0.4, corner_radius=0.12,
                                   stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 0.95)
            card.move_to(cbg)
            cardg = VGroup(cbg, card).move_to([0, -1.9, 0])
            self.play(FadeIn(cardg, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("after fixing a few stale lines")
            chk = inferred("checklist: fix the stale lines first (E9)").next_to(cardg, DOWN, buff=0.25)
            self.play(FadeIn(chk), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.wait(1.0)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
