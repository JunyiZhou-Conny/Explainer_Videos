"""S05 · A warehouse shelf: ECR (V-H stations 3–4).

1. The four shelf words as a zoom: ORANGE warehouse ECR (registry address = placeholder) → one shelf, the
   repository ac215-retrieve.
2. A crate with its YELLOW tag sticky note, decoded (TEAL: Marco's SageMaker run = the model · GREY: the commit);
   the WHITE digest card (illustrative); the note can move to another box, the fingerprint can't.
3. The runbook's five commands, one per beat: create-repository (scanner sweeps), get-login-password (a pass),
   TAG=…, docker tag, docker push (the crate rides a PINK arrow onto the shelf).
4. The shelf's night: five crates (two laptop model, three SageMaker model), PINK rollback arrow.
5. Two habits: names not values; the badge only touches ac215-* repositories (E5's fence).
6. Quick check q2: same tag pushed again → the sticky note moves; the old box stays, reachable by digest (INFERRED).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, DIGEST, ERR_C, GUESS_C, LAPTOP_C, LAPTOP_MODEL_C, LAST_TAG, LAYER_C, MODEL_RUN,
                    NARRATION, OK_C, PORT_C, QUESTION_C, REGISTRY, SHELF, TRACK_P1, answer_card, chip, course_tag,
                    crate, evidence_tag, fingerprint, inferred, mark_bad, mark_ok, mono, quick_check, sans, serif,
                    tag_note, terminal, tracker)

SAY = NARRATION["S05"]


def retitle(term: VGroup, s: str) -> VGroup:
    """Swap the kit terminal's 18 pt title for a 20 pt one."""
    t = sans(s, 20, S.GREY)
    if t.width > term.bar.width - 1.2:
        t.scale_to_fit_width(term.bar.width - 1.2)
    t.move_to(term.bar)
    term.submobjects[2] = t
    return term


def warehouse(width: float = 7.0, height: float = 3.4, title_size: float = 40) -> VGroup:
    """An ORANGE warehouse: walls, a roof, the word ECR on the roof."""
    walls = Rectangle(width=width, height=height, stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.06)
    roof = Polygon(walls.get_corner(UL) + LEFT * 0.25, walls.get_corner(UR) + RIGHT * 0.25,
                   walls.get_top() + UP * 0.8, stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.15)
    t = sans("ECR", title_size, AWS_C, weight="BOLD").move_to(roof).shift(DOWN * 0.15)
    if t.height > 0.5:
        t.scale_to_fit_height(0.4)
    g = VGroup(walls, roof, t)
    g.walls, g.roof, g.title = walls, roof, t
    return g


def box_only(width: float, height: float) -> VGroup:
    """A crate with no label (an empty Text would skew the bounds)."""
    c = crate("x", width=width, height=height)
    c.remove(c.label)
    return c


def plank(x0: float, x1: float, y: float, color: str = AWS_C) -> Line:
    return Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=6)


class Shelf(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P1, "tag")

        # 1 ---------------------------------------------------------------- registry → repository
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            wh = warehouse().move_to([0, -0.2, 0])
            name = serif("Elastic Container Registry", 28, AWS_C).next_to(wh, UP, buff=0.15)
            self.play(Create(wh.walls), Create(wh.roof), Write(wh.title), run_time=1.2)
            self.play(FadeIn(name), run_time=0.6)
            vo.wait_until("inside our own AWS account")
            acct = chip("our AWS account", AWS_C, size=20, mono_font=False, fill=0.05).next_to(wh.walls, LEFT, buff=0.2)
            acct.align_to(wh.walls, UP)
            if acct.get_left()[0] < -6.5:
                acct.next_to(wh.walls, DOWN, buff=0.15).align_to(wh.walls, LEFT)
            self.play(FadeIn(acct), run_time=0.5)
            vo.wait_until("Its address starts")
            addr = VGroup(sans("registry:", 20, S.GREY),
                          mono(REGISTRY, 20, S.WHITE, t2c={"<TEAM_ACCOUNT_ID>": QUESTION_C})).arrange(RIGHT, buff=0.15)
            addr.next_to(wh.walls, DOWN, buff=0.25)
            self.play(FadeIn(addr, shift=UP * 0.1), run_time=0.8)
            vo.wait_until("so on screen")
            self.play(Indicate(addr[1][:17], color=QUESTION_C, scale_factor=1.1), run_time=0.8)
            vo.wait_until("Inside the warehouse")
            shelves = VGroup(*[plank(wh.walls.get_left()[0] + 0.4, wh.walls.get_right()[0] - 0.4,
                                     wh.walls.get_bottom()[1] + 0.6 + 1.0 * k) for k in range(3)])
            self.play(LaggedStart(*[Create(p) for p in shelves], lag_ratio=0.3), run_time=1.0)
            vo.wait_until("a repository is one shelf")
            ours = shelves[1]
            for p in (shelves[0], shelves[2]):
                p.set_stroke(opacity=0.35)
            self.play(ours.animate.set_stroke(width=9), run_time=0.5)
            boxes = VGroup(*[box_only(0.9, 0.55) for _ in range(3)]).arrange(RIGHT, buff=0.2)
            boxes.next_to(ours, UP, buff=0.02).align_to(ours, LEFT).shift(RIGHT * 0.3)
            self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.3) for b in boxes], lag_ratio=0.3), run_time=0.9)
            vo.wait_until("Ours is called")
            rlab = VGroup(sans("repository:", 20, S.GREY), mono("ac215-retrieve", 24, LAYER_C)).arrange(RIGHT, buff=0.15)
            rlab.next_to(ours, UP, buff=0.12).align_to(ours, RIGHT).shift(LEFT * 0.2)
            self.play(FadeIn(rlab, shift=LEFT * 0.2), run_time=0.7)
            ct = course_tag("AC215 L15 · 22:35").to_corner(DR, buff=0.56)
            self.play(FadeIn(ct), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- tag and digest
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(wh, name, acct, addr, shelves, boxes, rlab, ct)), run_time=0.6)
            box = crate("ac215-retrieve", width=3.2, height=1.4, size=22).move_to([-3.6, -0.6, 0])
            self.play(FadeIn(box, shift=UP * 0.2), run_time=0.6)
            small = tag_note("tag", 20).next_to(box.frame, UP, buff=-0.15).align_to(box.frame, LEFT).shift(RIGHT * 0.2)
            self.play(FadeIn(small, shift=DOWN * 0.3), run_time=0.5)
            vo.wait_until("a sticky note with a name you choose")
            p1 = mono(MODEL_RUN, 24, S.BG)
            p2 = mono("-0d0ce6f", 24, S.BG)
            words = VGroup(p1, p2).arrange(RIGHT, buff=0.0, aligned_edge=DOWN)
            big_bg = Rectangle(width=words.width + 0.4, height=words.height + 0.3, stroke_width=0
                               ).set_fill(QUESTION_C, 0.92)
            words.move_to(big_bg)
            big = VGroup(big_bg, words).move_to([0, 2.45, 0])
            self.play(TransformFromCopy(small, big), run_time=0.9)
            vo.wait_until("Ours always says two things")
            u1 = Line(p1.get_corner(DL) + DOWN * 0.22, p1.get_corner(DR) + DOWN * 0.22, color=LAPTOP_MODEL_C,
                      stroke_width=5)
            u2 = Line(p2[1:].get_corner(DL) + DOWN * 0.22, p2.get_corner(DR) + DOWN * 0.22, color=S.GREY,
                      stroke_width=5)
            l1 = serif("Marco's SageMaker run = the model", 24, LAPTOP_MODEL_C).next_to(u1, DOWN, buff=0.12)
            l1.align_to(u1, LEFT)
            l2 = serif("the code commit", 24, S.GREY).next_to(u2, DOWN, buff=0.5).align_to(u2, RIGHT)
            vo.wait_until("which model run")
            self.play(Create(u1), FadeIn(l1), run_time=0.7)
            vo.wait_until("and which code commit")
            self.play(Create(u2), FadeIn(l2), run_time=0.7)
            vo.wait_until("The last tag of the night")
            self.play(Indicate(p2, color=S.GREY, scale_factor=1.1), run_time=0.8)
            vo.wait_until("with Marco's SageMaker run")
            self.play(Indicate(p1, color=LAPTOP_MODEL_C, scale_factor=1.05), run_time=0.8)
            vo.wait_until("Under the tag is the digest")
            fp = fingerprint(DIGEST, 22).next_to(box.frame, DOWN, buff=0.15)
            pin = Dot(fp[0].get_top(), radius=0.07, color=S.WHITE)
            fpl = VGroup(sans("DIGEST", 20, S.WHITE), evidence_tag("illustrative")).arrange(RIGHT, buff=0.2)
            fpl.next_to(fp, DOWN, buff=0.15)
            self.play(FadeIn(fp, shift=UP * 0.2), FadeIn(pin), FadeIn(fpl), run_time=0.8)
            vo.wait_until("computed from the box's contents")
            arr = CurvedArrow(box.frame.get_right() + DOWN * 0.3, fp[0].get_right() + RIGHT * 0.05, angle=-PI / 2,
                              color=S.GREY, stroke_width=3)
            comp = serif("computed from the contents", 22, S.GREY).next_to(arr, RIGHT, buff=0.15)
            self.play(Create(arr), FadeIn(comp), run_time=0.8)
            vo.wait_until("A sticky note can be moved")
            other = crate("another box", width=2.6, height=1.2, size=20).move_to([3.9, -0.6, 0])
            self.play(FadeIn(other), FadeOut(comp), FadeOut(arr), run_time=0.5)
            self.play(small.animate.next_to(other.frame, UP, buff=-0.15).align_to(other.frame, LEFT)
                      .shift(RIGHT * 0.2), run_time=1.0)
            vo.wait_until("A fingerprint can't")
            self.play(Wiggle(fp, scale_value=1.05, rotation_angle=0.03 * TAU), run_time=0.8)
            stay = chip("stays with its contents", S.WHITE, size=20, mono_font=False, fill=0.05)
            stay.next_to(fpl, DOWN, buff=0.15)
            self.play(FadeIn(stay), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- five commands
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(box, small, big, u1, u2, l1, l2, fp, pin, fpl, other, stay)), run_time=0.6)
            lines = ["aws ecr create-repository --repository-name ac215-retrieve \\",
                     "    --image-scanning-configuration scanOnPush=true",
                     'aws ecr get-login-password | docker login … "$REGISTRY"',
                     "TAG=local-marco1-$(git rev-parse --short HEAD)",
                     'docker tag ac215-retrieve:local-marco1 "$REGISTRY/ac215-retrieve:$TAG"',
                     'docker push "$REGISTRY/ac215-retrieve:$TAG"']
            term = retitle(terminal(lines, title="", size=20), "deploy/retrieve/README.md · the five commands")
            if term.width > 12.6:
                term.scale_to_fit_width(12.6)
            term.next_to(trk, DOWN, buff=0.2)
            for r in term.rows:
                r.set_opacity(0)
            # stage: laptop left, warehouse right
            lap = RoundedRectangle(width=3.4, height=2.0, corner_radius=0.12, stroke_color=LAPTOP_C, stroke_width=2.5)
            lapl = sans("LAPTOP", 20, S.GREY).next_to(lap, DOWN, buff=0.08)
            lapg = VGroup(lap, lapl).move_to([-4.3, -2.2, 0])
            box = crate("ac215-retrieve", width=2.7, height=0.9, size=20).move_to(lap).shift(DOWN * 0.3)
            wh = warehouse(width=3.6, height=1.9, title_size=30).move_to([4.2, -1.95, 0])
            shelf = plank(wh.walls.get_left()[0] + 0.25, wh.walls.get_right()[0] - 0.25, wh.walls.get_bottom()[1] + 0.5)
            rl = mono("ac215-retrieve", 20, LAYER_C).next_to(shelf, DOWN, buff=0.08)
            self.play(FadeIn(term.bar), FadeIn(term[1]), FadeIn(term[2]), FadeIn(term.body.bg),
                      FadeIn(lapg), FadeIn(box), run_time=0.7)
            vo.wait_until("Create the repository once")
            self.play(term.rows[0].animate.set_opacity(1), term.rows[1].animate.set_opacity(1),
                      FadeIn(wh), Create(shelf), FadeIn(rl), run_time=1.0)
            vo.wait_until("every new box is checked")
            beam = Line(wh.walls.get_corner(UL) + DOWN * 0.05, wh.walls.get_corner(DL) + UP * 0.05,
                        color=QUESTION_C, stroke_width=6).set_opacity(0.8)
            scan = chip("scan on push · known vulnerabilities", QUESTION_C, size=20, mono_font=False, fill=0.05)
            scan.next_to(wh, UP, buff=0.1).align_to(wh.walls, RIGHT)
            self.play(FadeIn(beam), FadeIn(scan), run_time=0.4)
            self.play(beam.animate.move_to(wh.walls.get_right() + LEFT * 0.05), run_time=1.4)
            self.play(FadeOut(beam), run_time=0.3)
            vo.wait_until("Get login password")
            self.play(FadeOut(scan), term.rows[2].animate.set_opacity(1), run_time=0.6)
            pas = VGroup(RoundedRectangle(width=1.3, height=0.6, corner_radius=0.08, stroke_color=S.WHITE,
                                          stroke_width=2).set_fill(S.GREY_DARKER, 1),
                         sans("PASS", 20, S.WHITE))
            pas[1].move_to(pas[0])
            pas.move_to(wh.walls.get_left() + RIGHT * 0.9 + UP * 0.2)
            self.play(FadeIn(pas, scale=0.6), run_time=0.4)
            self.play(pas.animate.next_to(lap, UP, buff=0.1).align_to(lap, RIGHT), run_time=1.0)
            short = VGroup(inferred(size=20), serif("short-lived, 12 h", 22, GUESS_C)).arrange(RIGHT, buff=0.15)
            short.next_to(pas, RIGHT, buff=0.2)
            self.play(FadeIn(short), run_time=0.5)
            vo.wait_until("Then build the tag")
            self.play(FadeOut(short), FadeOut(pas), term.rows[3].animate.set_opacity(1), run_time=0.6)
            note = tag_note("local-marco1-dd459dd", 20).next_to(lap, UP, buff=0.1).align_to(lap, LEFT)
            self.play(FadeIn(note, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("tag the box")
            self.play(term.rows[4].animate.set_opacity(1), run_time=0.5)
            self.play(note.animate.next_to(box.frame, UP, buff=-0.1).align_to(box.frame, LEFT), run_time=0.7)
            vo.wait_until("and push it")
            road = Arrow(lap.get_right(), wh.walls.get_left(), buff=0.1, color=PORT_C, stroke_width=5)
            self.play(term.rows[5].animate.set_opacity(1), GrowArrow(road), run_time=0.4)
            unit = VGroup(box, note)
            self.play(unit.animate.next_to(shelf, UP, buff=0.02), run_time=1.0)
            self.play(Indicate(unit, color=OK_C, scale_factor=1.08), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- five boxes in one night
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(term, lapg, unit, wh, shelf, rl, road)), run_time=0.6)
            head = VGroup(sans("THE SHELF", 22, AWS_C), mono("ac215-retrieve", 22, LAYER_C),
                          sans("· ONE NIGHT · UTC", 22, S.GREY)).arrange(RIGHT, buff=0.2).next_to(trk, DOWN, buff=0.3)
            board = plank(-6.4, 6.4, 0.0)
            self.play(FadeIn(head), Create(board), run_time=0.8)
            cols = VGroup()
            for i, (tag, when, note_s, kind) in enumerate(SHELF):
                x = -5.1 + 2.55 * i
                lap_m = kind == "laptop"
                col_c = LAPTOP_MODEL_C if lap_m else LAYER_C
                c = box_only(2.2, 0.9)
                c.frame.set_stroke(col_c)
                c.move_to([x, 0.5, 0])
                kl = serif("laptop\nmodel" if lap_m else "SageMaker\nmodel", 22, col_c).move_to(c)
                cut = tag.rfind("-") + 1
                t1, t2 = tag[:cut], tag[cut:]
                tg = VGroup(mono(t1, 20, QUESTION_C), mono(t2, 20, QUESTION_C)).arrange(DOWN, buff=0.06)
                wl = mono(when, 20, S.WHITE)
                nl = VGroup(*[serif(s.strip(), 20, S.GREY) for s in note_s.split("·")]).arrange(DOWN, buff=0.05)
                below = VGroup(tg, wl, nl).arrange(DOWN, buff=0.12).next_to(board, DOWN, buff=0.15).set_x(x)
                cols.add(VGroup(c, kl, below))
            vo.wait_until("Five boxes")
            self.play(LaggedStart(*[FadeIn(col, shift=DOWN * 0.4) for col in cols], lag_ratio=0.35), run_time=2.4)
            vo.wait_until("Two carried")
            b1 = SurroundingRectangle(VGroup(cols[0][0].frame, cols[1][0].frame), color=LAPTOP_MODEL_C, buff=0.1)
            self.play(Create(b1), run_time=0.6)
            vo.wait_until("and three the SageMaker")
            b2 = SurroundingRectangle(VGroup(cols[2][0].frame, cols[4][0].frame), color=LAYER_C, buff=0.1)
            self.play(Create(b2), run_time=0.6)
            vo.wait_until("Because every tag")
            self.play(FadeOut(b1), FadeOut(b2), run_time=0.4)
            self.play(LaggedStart(*[Indicate(col[2][0], color=QUESTION_C, scale_factor=1.08) for col in cols],
                                  lag_ratio=0.15), run_time=1.2)
            vo.wait_until("point the service")
            rb = CurvedArrow(cols[1][0].frame.get_top() + UP * 0.05, cols[0][0].frame.get_top() + UP * 0.05, angle=PI / 2.2,
                             color=PORT_C, stroke_width=4)
            rbl = serif("rollback = point at the previous sticky note", 24, PORT_C).next_to(rb, UP, buff=0.1)
            rbl.set_x(max(rbl.get_x(), -6.5 + rbl.width / 2))
            src = evidence_tag("notes", "README.md:14, 290").to_corner(DR, buff=0.56)
            self.play(Create(rb), FadeIn(rbl), FadeIn(src), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- two habits
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(head, board, cols, rb, rbl, src)), run_time=0.6)
            vo.wait_until("The commands keep")
            pv = VGroup(sans("PRIVACY", 22, QUESTION_C),
                        VGroup(mono("$ACCT", 24, QUESTION_C), serif("and", 24), mono("$REGISTRY", 24, QUESTION_C))
                        .arrange(RIGHT, buff=0.15),
                        serif("hold the account id:", 24),
                        serif("use the names, never paste the values", 24),
                        sans("deploy/retrieve/README.md:84-89", 20, S.GREY)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            pvb = RoundedRectangle(width=pv.width + 0.5, height=pv.height + 0.4, corner_radius=0.14,
                                   stroke_color=QUESTION_C, stroke_width=2).move_to(pv)
            privacy = VGroup(pvb, pv).move_to([-3.35, 1.2, 0])
            self.play(FadeIn(privacy, shift=RIGHT * 0.2), run_time=0.8)
            vo.wait_until("use their names")
            var = mono("$ACCT", 26, QUESTION_C).move_to([-4.6, -1.5, 0])
            val = mono("<TEAM_ACCOUNT_ID>", 26, QUESTION_C).move_to([-2.1, -1.5, 0])
            okm = mark_ok(0.35).next_to(var, DOWN, buff=0.15)
            badm = mark_bad(0.28).next_to(val, DOWN, buff=0.15)
            self.play(FadeIn(var), Create(okm), run_time=0.5)
            self.play(FadeIn(val), FadeIn(badm), run_time=0.5)
            vo.wait_until("And our team badge")
            pol = VGroup(sans("OUR BADGE · E5's FENCE", 22, AWS_C),
                         VGroup(sans("Sid", 20, S.GREY), mono("CourseECR", 24)).arrange(RIGHT, buff=0.15),
                         VGroup(sans("Action", 20, S.GREY), mono("ecr:*", 24)).arrange(RIGHT, buff=0.15),
                         VGroup(sans("Resource", 20, S.GREY), mono("…:repository/ac215-*", 24, LAYER_C)
                                ).arrange(RIGHT, buff=0.15),
                         sans("permission set · ARN prefix masked", 20, S.GREY)
                         ).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            plb = RoundedRectangle(width=pol.width + 0.5, height=pvb.height, corner_radius=0.14,
                                   stroke_color=AWS_C, stroke_width=2).move_to(pol)
            policy = VGroup(plb, pol).move_to([3.35, 1.2, 0])
            self.play(FadeIn(policy, shift=LEFT * 0.2), run_time=0.8)
            vo.wait_until("whose names start with")
            s_ok = VGroup(plank(1.0, 3.2, -1.6), mono("ac215-retrieve", 20, LAYER_C))
            s_ok[1].next_to(s_ok[0], DOWN, buff=0.1)
            s_no = VGroup(plank(3.8, 6.0, -1.6, S.GREY), mono("other-repo", 20, S.GREY))
            s_no[1].next_to(s_no[0], DOWN, buff=0.1)
            fence = Line([3.5, -0.9, 0], [3.5, -2.3, 0], color=ERR_C, stroke_width=6)
            badge = Dot([2.1, -1.1, 0], radius=0.15, color=AWS_C)
            self.play(FadeIn(s_ok), FadeIn(s_no), FadeIn(badge), run_time=0.6)
            self.play(Create(mark_ok(0.35).next_to(s_ok[0], UP, buff=0.5).shift(RIGHT * 0.6)), run_time=0.4)
            self.play(Create(fence), badge.animate.move_to([3.25, -1.1, 0]), run_time=0.6)
            xb = mark_bad(0.28).next_to(fence, UP, buff=0.1)
            self.play(FadeIn(xb), badge.animate.move_to([2.1, -1.1, 0]), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- quick check q2
        with self.voiceover(SAY[5]) as vo:
            self.play(*[FadeOut(m) for m in self.mobjects if m is not trk], run_time=0.6)
            qc = quick_check("You push a new box under the same tag.\nWhat happens to the old box?", width=8.0)
            qc.next_to(trk, DOWN, buff=0.35)
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            old = crate("old box", width=2.6, height=1.1, size=20).move_to([-3.2, -1.0, 0])
            ofp = fingerprint(DIGEST, 20).next_to(old, DOWN, buff=0.12)
            note = tag_note("same tag", 20).next_to(old.frame, UP, buff=-0.12).align_to(old.frame, LEFT).shift(RIGHT * 0.15)
            new = crate("new box", width=2.6, height=1.1, size=20, glow=True).move_to([3.2, -1.0, 0])
            nfp = fingerprint("sha256:51ab…", 20).next_to(new, DOWN, buff=0.12)
            ill = evidence_tag("illustrative").to_corner(DR, buff=0.56)
            self.play(FadeIn(old), FadeIn(ofp), FadeIn(note), FadeIn(ill), run_time=0.6)
            self.play(FadeIn(new, shift=LEFT * 0.4), FadeIn(nfp, shift=LEFT * 0.4), run_time=0.7)
            vo.wait_until("The sticky note moves")
            ans = answer_card("The sticky note moves to the new box.\nThe old box stays, reachable by its digest.",
                              width=8.0).move_to(qc)
            self.play(FadeOut(qc), FadeIn(ans), run_time=0.5)
            self.play(note.animate.next_to(new.frame, UP, buff=-0.12).align_to(new.frame, LEFT).shift(RIGHT * 0.15),
                      run_time=1.2)
            vo.wait_until("The old one stays")
            self.play(old.frame.animate.set_stroke(opacity=0.5), Indicate(ofp, color=S.WHITE, scale_factor=1.12),
                      run_time=0.9)
            inf = VGroup(inferred(size=20), serif("ECR tags are mutable by default; ours not checked", 22, GUESS_C)
                         ).arrange(RIGHT, buff=0.15).move_to([0, -2.7, 0])
            if inf.width > 9.8:
                inf.scale_to_fit_width(9.8)
            self.play(FadeIn(inf), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
