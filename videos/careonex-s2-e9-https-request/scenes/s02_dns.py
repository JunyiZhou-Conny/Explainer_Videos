"""S02 · The phone book (DNS).

1. Tracker lights "phone book". A name -> a number. E1's Compose phone book thumbnail (retrieve -> 172.x.x.x),
   "same idea · see E1"; it shrinks to a corner chip.
2. The PINK name <name>.ecs.us-east-1.on.aws; the laptop's resolver; three ORANGE desks read right to left
   (.aws -> on.aws -> ecs.us-east-1.on.aws). A YELLOW token visits each desk; each desk points to the next.
3. The last desk returns a stack of address cards (x.x.x.x) with ticking TTL clocks; INFERRED tag (one per
   load-balancer node, 2 to 6; settle: dig +short). Second lookup: answered from memory, no desk lights.
4. We never bought a domain: AWS owns on.aws, Express gave us the rest (TEAM NOTES); born-on chip 23:04:41;
   the runbook's step 5 query + the https prefix.
5. Quick check q2; 6. answer: the book lists the receptionist's addresses, never the task; 11-26 stamp.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CONT_C, ERR_C, NARRATION, PORT_C, QUESTION_C, SERVICE_URL, STOPS, address_card,
                    answer_card, aws_box, chip, dashed_outline, evidence_tag, inferred, mono, quick_check,
                    sans, serif, stamp, svc, text_panel)

SAY = NARRATION["S02"]


# ------------------------------------------------------------------ scene-only helpers
def dot_tracker(active: int | None = None, label: str | None = None) -> VGroup:
    """The twelve-stop journey (STOPS) as a row of dots at the top edge, readable at 20 pt: the active stop is
    a big PINK dot and its name sits at the right end. .stops (dots), .label"""
    xs = [-4.6 + i * 0.78 for i in range(len(STOPS))]
    line = Line([xs[0], 3.3, 0], [xs[-1], 3.3, 0], color=S.GREY_DARK, stroke_width=2)
    dots = []
    for i, x in enumerate(xs):
        on = i == active
        passed = active is not None and i < active
        d = Dot([x, 3.3, 0], radius=0.13 if on else 0.08,
                color=PORT_C if on else (S.GREY if passed else S.GREY_DARK))
        dots.append(d)
    text = label if label is not None else (f"{active + 1}/12 · {STOPS[active]}" if active is not None else "")
    lab = sans(text, 20, PORT_C if active is not None else S.GREY)
    lab.next_to(dots[-1], RIGHT, buff=0.25)
    if lab.get_right()[0] > 6.5:
        lab.next_to(line, DOWN, buff=0.18)
    g = VGroup(line, *dots, lab)
    g.stops, g.label = dots, lab
    return g


def the_name(size: float = 34) -> VGroup:
    """<name> (GREY box) + .ecs.us-east-1.on.aws (PINK). .head, .tail (Text, one submobject per char)."""
    head = mono("<name>", size, S.GREY)
    box = SurroundingRectangle(head, color=S.GREY, buff=0.06, corner_radius=0.05, stroke_width=2) \
        .set_fill(S.GREY_DARK, 0.4)
    tail = mono(".ecs.us-east-1.on.aws", size, PORT_C)
    g = VGroup(VGroup(box, head), tail).arrange(RIGHT, buff=0.08, aligned_edge=DOWN)
    g.head, g.tail = VGroup(box, head), tail
    return g


def underline(mob, color, y_off: float = 0.12, stroke: float = 4) -> Line:
    return Line(mob.get_corner(DL) + DOWN * y_off, mob.get_corner(DR) + DOWN * y_off, color=color,
                stroke_width=stroke)


class PhoneBook(VoiceScene):
    def construct(self):
        trk = dot_tracker(1)

        # 1 ---------------------------------------------------------------- a name, a number; E1's phone book
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("The voice tool")
            nm = chip("a name", PORT_C, size=26, mono_font=False, fill=0.12).move_to([-3.0, 1.6, 0])
            num = chip("a number  x.x.x.x", S.GREY, size=26, mono_font=False, fill=0.08).move_to([3.0, 1.6, 0])
            arr = Arrow(nm.get_right(), num.get_left(), buff=0.15, color=S.GREY, stroke_width=3)
            q = serif("?", 34, QUESTION_C).next_to(arr, UP, buff=0.08)
            self.play(FadeIn(nm), run_time=0.5)
            vo.wait_until("but computers")
            self.play(GrowArrow(arr), FadeIn(num), FadeIn(q), run_time=0.8)

            vo.wait_until("In episode one")
            book = text_panel(["retrieve  →  172.x.x.x"], size=26)
            head = sans("E1 · Compose's tiny phone book", 22, S.GREY).next_to(book, UP, buff=0.12) \
                .align_to(book, LEFT)
            same = chip("same idea · see E1", S.GREY, size=20, mono_font=False, fill=0.06).next_to(book, DOWN, buff=0.2)
            thumb = VGroup(book, head, same).move_to([0, -0.7, 0])
            self.play(FadeIn(thumb, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("the name retrieve")
            self.play(Indicate(book.rows[0], color=PORT_C, scale_factor=1.06), run_time=0.8)

            vo.wait_until("Out on the internet")
            corner = chip("E1: Compose's phone book", S.GREY, size=20, mono_font=False, fill=0.06) \
                .move_to([-4.6, -3.15, 0])
            self.play(ReplacementTransform(thumb, corner), FadeOut(nm), FadeOut(num), FadeOut(arr), FadeOut(q),
                      run_time=0.9)
            big = serif("the internet's phone book is much bigger", 30, S.GREY).move_to([0, 0.5, 0])
            self.play(FadeIn(big, scale=1.2), run_time=vo.remaining(0.6))
        self.play(FadeOut(big), run_time=0.3)

        # 2 ---------------------------------------------------------------- the name, read right to left
        with self.voiceover(SAY[1]) as vo:
            name = the_name().move_to([0.6, 2.3, 0])
            self.play(FadeIn(name.head), run_time=0.5)
            self.play(AddTextLetterByLetter(name.tail), run_time=1.4)

            vo.wait_until("Before a single")
            lap = RoundedRectangle(width=2.8, height=3.6, corner_radius=0.16, stroke_color=S.GREY,
                                   stroke_width=2.5).move_to([-5.0, -0.55, 0])
            lap_t = sans("LAPTOP", 20, S.GREY).next_to(lap, UP, buff=0.08).align_to(lap, LEFT)
            res = chip("the resolver", S.GREY, size=22, mono_font=False, fill=0.12).move_to([-5.0, 0.75, 0])
            self.play(Create(lap), FadeIn(lap_t), run_time=0.6)
            vo.wait_until("asks a helper")
            self.play(FadeIn(res, scale=1.2), run_time=0.5)
            who = serif("who is this?", 26, QUESTION_C).next_to(res, DOWN, buff=0.2)
            self.play(FadeIn(who), run_time=0.4)

            vo.wait_until("The resolver reads")
            tail = name.tail
            seg_aws = tail[-4:]          # .aws
            seg_on = tail[-7:]           # .on.aws
            seg_ecs = tail[1:]           # ecs.us-east-1.on.aws
            u1 = underline(seg_aws, AWS_BOX_C, 0.12)
            u2 = underline(seg_on, AWS_BOX_C, 0.24)
            u3 = underline(seg_ecs, AWS_BOX_C, 0.36)
            sweep = Arrow(name.get_right() + DOWN * 0.55 + RIGHT * 0.1, name.get_left() + DOWN * 0.55,
                          color=QUESTION_C, stroke_width=3, buff=0, max_tip_length_to_length_ratio=0.05)
            self.play(GrowArrow(sweep), run_time=0.8)
            self.play(FadeOut(sweep), FadeOut(who), run_time=0.3)

            desks = []
            for x, w, (nme, sub) in zip([4.95, 1.95, -1.15], [2.3, 2.3, 3.7],
                                        [(".aws", "→ ask on.aws"), ("on.aws", "→ ask ecs…"),
                                         ("ecs.us-east-1.on.aws", "run by AWS")]):
                d = aws_box(nme, sub, width=w, name_size=20, sub_size=20).move_to([x, -0.3, 0])
                desks.append(d)

            def visit(desk, rt=1.0):
                top = desk.get_top() + UP * 0.05
                pts = [res.get_right(), [res.get_right()[0] + 0.3, 1.25, 0], [top[0], 1.25, 0], top]
                path = VMobject().set_points_as_corners([np.array(p) for p in pts])
                tok = Dot(radius=0.1, color=QUESTION_C).move_to(pts[0]).set_z_index(5)
                self.add(tok)
                self.play(MoveAlongPath(tok, path), run_time=rt, rate_func=smooth)
                self.play(Indicate(desk.frame, color=QUESTION_C, scale_factor=1.04), run_time=0.4)
                back = path.copy().reverse_points()
                self.play(MoveAlongPath(tok, back), run_time=rt * 0.7, rate_func=smooth)
                self.remove(tok)

            def point(a, b):
                p = CurvedArrow(a.get_bottom() + DOWN * 0.05, b.get_bottom() + DOWN * 0.05, angle=-1.0,
                                color=AWS_BOX_C, stroke_width=2.5, tip_length=0.18)
                lab = sans("ask them", 20, AWS_BOX_C).next_to(p, DOWN, buff=0.05)
                return VGroup(p, lab)

            vo.wait_until("One desk knows")
            self.play(FadeIn(desks[0], shift=UP * 0.2), Create(u1), run_time=0.6)
            visit(desks[0], 0.8)
            vo.wait_until("That desk points")
            self.play(FadeIn(desks[1], shift=UP * 0.2), Create(u2), run_time=0.6)
            p1 = point(desks[0], desks[1])
            self.play(Create(p1[0]), FadeIn(p1[1]), run_time=0.6)
            visit(desks[1], 0.7)
            vo.wait_until("And the last desk")
            self.play(FadeIn(desks[2], shift=UP * 0.2), Create(u3), run_time=0.6)
            p2 = point(desks[1], desks[2])
            self.play(Create(p2[0]), FadeIn(p2[1]), run_time=0.5)
            visit(desks[2], 0.6)
            knows = mono("✓ knows our name", 20, S.GREEN).next_to(desks[2], DOWN, buff=0.15)
            self.play(FadeIn(knows), run_time=0.4)

        # 3 ---------------------------------------------------------------- a handful of addresses, a TTL clock
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(p1), FadeOut(p2), FadeOut(knows), run_time=0.3)
            cards = [address_card(width=1.6, size=22) for _ in range(4)]
            for i, c in enumerate(cards):
                c.move_to(desks[2].get_center())
            slots = [[-5.15, 0.05 - i * 0.5, 0] for i in range(4)]
            self.add(*cards)
            self.play(LaggedStart(*[c.animate.move_to(s) for c, s in zip(cards, slots)], lag_ratio=0.25),
                      run_time=1.4)
            vo.wait_until("Each most likely")
            inf = inferred("one address per load-balancer node · 2 to 6").move_to([1.6, -2.35, 0])
            settle = mono(f"settle at M5:  dig +short {SERVICE_URL}", 20, S.GREY).next_to(inf, DOWN, buff=0.15)
            self.play(FadeIn(inf), FadeIn(settle), run_time=0.7)

            vo.wait_until("Each answer also")
            ttl = sans("TTL", 20, S.GREY).next_to(cards[0].clock, UP, buff=0.1)
            self.play(FadeIn(ttl), run_time=0.3)
            hands = [c.clock[1] for c in cards]
            self.play(*[Rotate(h, angle=-TAU, about_point=c.clock[0].get_center()) for h, c in zip(hands, cards)],
                      run_time=1.6, rate_func=linear)

            vo.wait_until("Until it runs out")
            dimmed = VGroup(*desks, u1, u2, u3)
            self.play(dimmed.animate.set_opacity(0.25), run_time=0.5)
            ask = Dot(radius=0.1, color=QUESTION_C).move_to(res.get_left() + LEFT * 0.4).set_z_index(5)
            self.play(FadeIn(ask), ask.animate.move_to(res.get_center()), run_time=0.5)
            self.play(Indicate(VGroup(*cards), color=QUESTION_C, scale_factor=1.04), run_time=0.5)
            self.play(ask.animate.move_to(res.get_left() + LEFT * 0.4), run_time=0.4)
            mem = chip("answered from memory · no desk visited", S.GREY, size=20, mono_font=False, fill=0.06) \
                .move_to([1.85, 1.25, 0])
            self.play(FadeOut(ask), FadeIn(mem), run_time=0.5)
            self.play(*[Rotate(h, angle=-TAU / 2, about_point=c.clock[0].get_center()) for h, c in zip(hands, cards)],
                      run_time=vo.remaining(0.6), rate_func=linear)
        self.play(*[FadeOut(m) for m in [*desks, u1, u2, u3, lap, lap_t, res, *cards, inf, settle, ttl, mem,
                                         corner]], name.animate.move_to([0.0, 2.3, 0]), run_time=0.6)

        # 4 ---------------------------------------------------------------- we never bought a domain
        with self.voiceover(SAY[3]) as vo:
            seg_on = name.tail[-6:]                       # on.aws
            seg_ours = VGroup(name.head, name.tail[:-7])  # <name>.ecs.us-east-1
            lo = underline(seg_on, AWS_BOX_C, 0.14, 5)
            lo_t = sans("AWS owns", 22, AWS_BOX_C).next_to(lo, DOWN, buff=0.1)
            lu = underline(seg_ours, CONT_C, 0.14, 5)
            lu_t = sans("Express gave our service this part", 22, CONT_C).next_to(lu, DOWN, buff=0.1)
            self.play(Create(lo), FadeIn(lo_t), run_time=0.6)
            never = VGroup(evidence_tag("notes"), serif("we never registered a domain", 26)) \
                .arrange(RIGHT, buff=0.2).move_to([0, 0.75, 0])
            self.play(FadeIn(never), run_time=0.6)
            vo.wait_until("Express Mode")
            self.play(Create(lu), FadeIn(lu_t), run_time=0.7)
            vo.wait_until("just after eleven")
            born = chip("11-11 23:04:41 UTC · service created; Express sets up the load balancer and the URL",
                        S.GREY, size=20, mono_font=False, fill=0.12).move_to([0, 0.0, 0])
            self.play(FadeIn(born, shift=UP * 0.15), run_time=0.6)

            vo.wait_until("The runbook's step five")
            code = text_panel(["# runbook step 5 · deploy/retrieve/README.md:205-207",
                               "URL=$(aws ecs describe-express-gateway-service …",
                               "  --query 'service.activeConfigurations[0]",
                               "            .ingressPaths[0].endpoint' …)",
                               'case "$URL" in http*) ;; *) URL="https://$URL" ;; esac'],
                              size=22, colors={0: S.GREY})
            code.move_to([0, -1.85, 0])
            self.play(FadeIn(code, shift=UP * 0.2), run_time=0.7)
            hl = VGroup(*[RoundedRectangle(width=code.rows[i].width + 0.12, height=code.rows[i].height + 0.12,
                                           corner_radius=0.05, stroke_width=0).set_fill(QUESTION_C, 0.22)
                          .move_to(code.rows[i]) for i in (2, 3)])
            self.play(FadeIn(hl), run_time=0.5)
            vo.wait_until("and put HTTPS")
            hl2 = RoundedRectangle(width=code.rows[4].width + 0.12, height=code.rows[4].height + 0.12,
                                   corner_radius=0.05, stroke_width=0).set_fill(PORT_C, 0.25).move_to(code.rows[4])
            self.play(FadeOut(hl), FadeIn(hl2), run_time=0.5)
        self.play(*[FadeOut(m) for m in [name, lo, lo_t, lu, lu_t, never, born, code, hl2]], run_time=0.6)

        # 5 ---------------------------------------------------------------- quick check
        with self.voiceover(SAY[4]) as vo:
            page = RoundedRectangle(width=5.5, height=3.4, corner_radius=0.1, stroke_color=S.WHITE,
                                    stroke_width=2).set_fill(S.GREY_DARKER, 0.9).move_to([-3.75, 0.45, 0])
            page_t = mono("<name>.ecs.us-east-1.on.aws", 22, PORT_C).next_to(page.get_top(), DOWN, buff=0.25)
            page_h = sans("PHONE BOOK PAGE", 20, S.GREY).next_to(page, UP, buff=0.08).align_to(page, LEFT)
            pcards = VGroup(*[address_card(width=1.6, size=22, ttl=False) for _ in range(3)]) \
                .arrange(DOWN, buff=0.25).next_to(page_t, DOWN, buff=0.3).align_to(page, LEFT).shift(RIGHT * 0.4)
            desk = aws_box("load balancer", "the receptionist", width=2.6, name_size=22, sub_size=20) \
                .move_to([1.6, 0.45, 0])
            task = svc("retrieve", None, width=2.0, height=1.0)
            task_o = dashed_outline(task, AWS_BOX_C, buff=0.2, num_dashes=40)
            task_g = VGroup(task_o, task).move_to([4.95, 0.45, 0])
            behind = sans("behind the desk", 20, S.GREY).next_to(task_g, UP, buff=0.12)
            self.play(FadeIn(page), FadeIn(page_h), FadeIn(page_t), FadeIn(pcards), run_time=0.7)
            self.play(FadeIn(desk), FadeIn(task_g), FadeIn(behind), run_time=0.6)
            q2 = quick_check("Does the phone book give out our container's address?", width=11.0) \
                .move_to([0, -2.9, 0])
            self.play(FadeIn(q2, shift=UP * 0.2), run_time=0.6)

        # 6 ---------------------------------------------------------------- the answer; 11-26
        with self.voiceover(SAY[5]) as vo:
            ans = answer_card("No: the receptionist's. The container stays behind the desk.", width=9.5) \
                .move_to([0, -2.9, 0])
            self.play(FadeOut(q2), FadeIn(ans), run_time=0.5)
            vo.wait_until("It gives out")
            labs = VGroup(*[sans("→ load balancer", 20, AWS_BOX_C).next_to(c, RIGHT, buff=0.2) for c in pcards])
            ptrs = VGroup(*[Arrow(l.get_right(), desk.frame.get_left(), buff=0.12, color=AWS_BOX_C, stroke_width=2,
                                  max_tip_length_to_length_ratio=0.12) for l in labs])
            self.play(LaggedStart(*[FadeIn(l, shift=RIGHT * 0.1) for l in labs], lag_ratio=0.2),
                      LaggedStart(*[GrowArrow(p) for p in ptrs], lag_ratio=0.2), run_time=1.0)
            vo.wait_until("Our container's own")
            notin = chip("not in the book", ERR_C, size=20, mono_font=False, fill=0.1).next_to(task_g, DOWN, buff=0.15)
            self.play(FadeIn(notin, scale=1.2), Indicate(task_g, color=CONT_C, scale_factor=1.04), run_time=0.7)

            vo.wait_until("And since November")
            st = stamp("11-26: no answer", ERR_C, size=26, angle=0.08).next_to(page, DOWN, buff=0.15)
            inf = inferred("the service was deleted on 11-26").next_to(page, UP, buff=0.12).align_to(page, LEFT)
            self.play(FadeOut(page_h), FadeIn(st, scale=1.5), FadeIn(inf), run_time=0.7)
            self.play(VGroup(pcards, labs, ptrs).animate.set_opacity(0.3), run_time=vo.remaining(0.5))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.7)
        self.wait(0.3)
