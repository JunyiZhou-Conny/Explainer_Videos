"""S07 · The neighbourhood (Neighbourhood).

1. Region us-east-1 as a city of six buildings (Availability Zones), each with its own power; one blacks out, the
   others stay lit. Glossary chip.
2. The account (ORANGE dashed) around a walled town (default VPC), six pale ORANGE streets (public subnets, PURPLE
   "one street per building"), one internet gateway at the wall; roads light up. Field note (TEAM NOTES).
3. The desk's nodes as ORANGE dots in several streets (the phone book's address cards), the BLUE task in one street.
4. Inset: Docker's porter on the laptop vs Fargate's network card (ENI) with three things hanging on it.
5. GOLD coins drip $0.005/h; the runbook's estimate → 3–7 addresses = 2–6 desk nodes + 1 task (MEASURED arithmetic).
6. The stranger's RED arrow at the task's public address, door 8080. PONDER P3.
7. Two door lists on the route (PURPLE INFERRED): list A at 443 before the seal, list B at 8080; the stranger
   bounces off list B before any handshake; "/retrieve still wants the key".
8. The L16 toggle: private street, no coin, road out through a NAT booth with its own meter; why the plain last hop
   is fine here.
9. Part-1 end frame: the route lit stop by stop, the 401 RED inside the box.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CONT_C, ERR_C, GUESS_C, IPV4_HOURLY, LAPTOP_C, MONEY_C, NARRATION, OK_C, PORT_C,
                    PRIVATE_IP, QUESTION_C, STOPS, STREET_C, TLS_C, chip, coin, dashed_outline, door,
                    evidence_tag, inferred, mark_bad, mark_ok, mono, padlock, pause_and_ponder, sans, serif,
                    status_badge)

SAY = NARRATION["S07"]
XS = [-5.0, -3.2, -1.4, 0.4, 2.2, 4.0]       # street / building centres on the town map


# ------------------------------------------------------------------ local helpers
def trk(active: str) -> VGroup:
    """A readable five-stop window of the twelve-stop journey (as S04-S06)."""
    i = STOPS.index(active)
    lo = max(0, min(i - 2, len(STOPS) - 5))
    chips = []
    for j in range(lo, lo + 5):
        on = j == i
        col = PORT_C if on else (S.GREY if j < i else S.GREY_DARK)
        chips.append(chip(STOPS[j], col, size=20, fill=0.35 if on else (0.15 if j < i else 0.04)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.24)
    arrows = VGroup(*[Line(a.get_right() + RIGHT * 0.04, b.get_left() + LEFT * 0.04, color=S.GREY_DARK,
                           stroke_width=2) for a, b in zip(chips, chips[1:])])
    count = sans(f"stop {i + 1} of {len(STOPS)}", 20, S.GREY)
    g = VGroup(count, VGroup(row, arrows)).arrange(RIGHT, buff=0.3)
    if g.width > 13.1:
        g = VGroup(row, arrows)
    if g.width > 13.1:
        g.scale_to_fit_width(13.1)
    g.to_edge(UP, buff=0.42)
    return g


def boxed(mob, color: str, buff: float = 0.18, fill: float = 0.95, sw: float = 2) -> VGroup:
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=0.1,
                         stroke_color=color, stroke_width=sw).set_fill(S.BG, fill).move_to(mob)
    return VGroup(r, mob)


def bolt(h: float = 0.4, color: str = MONEY_C) -> VMobject:
    pts = np.array([[0.1, 0.5, 0], [-0.25, -0.05, 0], [0.02, -0.05, 0], [-0.1, -0.5, 0], [0.25, 0.08, 0],
                    [-0.02, 0.08, 0], [0.1, 0.5, 0]])
    return Polygon(*pts, stroke_color=color, stroke_width=2).set_fill(color, 0.8).scale(h)


def building(w: float = 1.5, h: float = 2.4) -> VGroup:
    body = Rectangle(width=w, height=h, stroke_color=S.GREY, stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
    wins = VGroup(*[Square(0.2, stroke_width=0).set_fill(QUESTION_C, 0.75) for _ in range(9)])
    wins.arrange_in_grid(3, 3, buff=0.22).move_to(body).shift(DOWN * 0.15)
    b = bolt(0.5).next_to(body.get_top(), DOWN, buff=0.12)
    g = VGroup(body, wins, b)
    g.body, g.wins, g.bolt = body, wins, b
    return g


def task_chip(w: float = 0.95, h: float = 0.55, label: str = "task") -> VGroup:
    r = RoundedRectangle(width=w, height=h, corner_radius=0.06, stroke_color=CONT_C,
                         stroke_width=2.5).set_fill(CONT_C, 0.25)
    return VGroup(r, sans(label, 20, S.WHITE).move_to(r))


def person(color: str = ERR_C, s: float = 0.5) -> VGroup:
    head = Circle(radius=s * 0.22, stroke_color=color, stroke_width=3).set_fill(color, 0.3)
    body = Arc(radius=s * 0.4, start_angle=0, angle=PI, stroke_color=color, stroke_width=3)
    body.next_to(head, DOWN, buff=0.04)
    return VGroup(head, body)


def list_card(title: str, rule: str, color: str = S.WHITE, size: float = 20) -> VGroup:
    head = sans(title, size, S.GREY)
    body = mono(rule, size, color)
    inner = VGroup(head, body).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    card = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.26, corner_radius=0.06,
                            stroke_color=GUESS_C, stroke_width=2).set_fill(S.BG, 0.95)
    inner.move_to(card)
    clip = RoundedRectangle(width=0.4, height=0.12, corner_radius=0.03, stroke_width=0).set_fill(S.GREY, 1)
    clip.next_to(card, UP, buff=-0.06)
    g = VGroup(card, inner, clip)
    g.card = card
    return g


def eni_card() -> VGroup:
    r = RoundedRectangle(width=2.1, height=0.7, corner_radius=0.06, stroke_color=S.GREEN,
                         stroke_width=2.5).set_fill(S.GREEN, 0.15)
    pins = VGroup(*[Rectangle(width=0.08, height=0.16, stroke_width=0).set_fill(MONEY_C, 1) for _ in range(8)])
    pins.arrange(RIGHT, buff=0.12).next_to(r, DOWN, buff=0)
    lab = sans("network card", 20, S.WHITE).move_to(r)
    g = VGroup(r, pins, lab)
    g.frame = r
    return g


def town_map() -> VGroup:
    """Account outline, AZ columns, VPC wall, six streets, the internet gateway and its roads."""
    cols = VGroup(*[Rectangle(width=1.6, height=4.1, stroke_color=S.GREY_DARK, stroke_width=1.5)
                    .set_fill(S.GREY_DARKER, 0.6).move_to([x, -0.35, 0]) for x in XS])
    bolts = VGroup(*[bolt(0.32).move_to([x + 0.55, -2.15, 0]) for x in XS])
    acct = dashed_outline(Rectangle(width=13.0, height=5.4).move_to([0, -0.1, 0]), AWS_BOX_C, buff=0.0,
                          num_dashes=90)
    acct_lab = sans("our AWS account", 20, AWS_BOX_C).move_to([-5.0, 2.35, 0])
    wall = DashedVMobject(Rectangle(width=11.2, height=3.4, stroke_color=AWS_BOX_C, stroke_width=2)
                          .move_to([-0.5, -0.2, 0]), num_dashes=80)
    wall_lab = sans("default VPC · a walled town", 20, AWS_BOX_C).move_to([-3.6, 1.8, 0])
    streets = VGroup()
    for x, ch in zip(XS, "abcdef"):
        strip = Rectangle(width=0.95, height=2.6, stroke_width=0).set_fill(STREET_C, 0.85).move_to([x, -0.45, 0])
        lab = mono(f"1{ch}", 22, S.BG).move_to([x, -1.45, 0])
        streets.add(VGroup(strip, lab))
    gate = RoundedRectangle(width=1.0, height=0.6, corner_radius=0.06, stroke_color=PORT_C,
                            stroke_width=3).set_fill(PORT_C, 0.25).move_to([5.7, 1.15, 0])
    gate_lab = sans("internet\ngateway", 20, PORT_C).next_to(gate, DOWN, buff=0.1)
    out = Arrow(gate.get_top(), gate.get_top() + UP * 0.75, buff=0.02, color=PORT_C, stroke_width=3)
    road = Line([XS[0], 1.15, 0], gate.get_left(), color=PORT_C, stroke_width=4)
    stubs = VGroup(*[Line([x, 0.85, 0], [x, 1.15, 0], color=PORT_C, stroke_width=4) for x in XS])
    g = VGroup(cols, bolts, acct, acct_lab, wall, wall_lab, streets, gate, gate_lab, out, road, stubs)
    (g.cols, g.bolts, g.acct, g.acct_lab, g.wall, g.wall_lab, g.streets, g.gate, g.gate_lab, g.out, g.road,
     g.stubs) = (cols, bolts, acct, acct_lab, wall, wall_lab, streets, gate, gate_lab, out, road, stubs)
    return g


class Neighbourhood(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the region: six buildings
        with self.voiceover(SAY[0]) as vo:
            head = VGroup(sans("region", 24, S.GREY), mono("us-east-1", 28, AWS_BOX_C),
                          serif("· a city", 26, S.GREY)).arrange(RIGHT, buff=0.18).move_to([0, 2.7, 0])
            blds = VGroup(*[building() for _ in range(6)]).arrange(RIGHT, buff=0.5).move_to([0, 0.4, 0])
            ground = Line([-6.3, blds.get_bottom()[1], 0], [6.3, blds.get_bottom()[1], 0], color=S.GREY,
                          stroke_width=2)
            self.play(FadeIn(head), Create(ground), run_time=0.7)
            vo.wait_until("called Availability Zones")
            self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in blds], lag_ratio=0.15), run_time=1.6)
            gl = chip("Availability Zone = a building with its own power and network", AWS_BOX_C, size=24,
                      mono_font=False, fill=0.1).move_to([0, -1.85, 0])
            self.play(FadeIn(gl, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Each has its own power")
            self.play(LaggedStart(*[Indicate(b.bolt, color=MONEY_C, scale_factor=1.4) for b in blds],
                                  lag_ratio=0.1), run_time=1.4)
            vo.wait_until("so a failure in one")
            dead = blds[2]
            self.play(dead.wins.animate.set_fill(S.GREY_DARK, 0.6), dead.bolt.animate.set_fill(ERR_C, 0.8)
                      .set_stroke(ERR_C), dead.body.animate.set_stroke(ERR_C), run_time=0.6)
            x = mark_bad(0.4).next_to(dead, UP, buff=0.12)
            ok = VGroup(*[mark_ok(0.3).next_to(b, UP, buff=0.12) for i, b in enumerate(blds) if i != 2])
            self.play(FadeIn(x), LaggedStart(*[FadeIn(o) for o in ok], lag_ratio=0.1), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the account, the town, six streets
        with self.voiceover(SAY[1]) as vo:
            m = town_map()
            self.play(FadeOut(VGroup(head, ground, gl, x, ok)), ReplacementTransform(blds, m.cols), run_time=1.0)
            self.play(FadeIn(m.bolts), run_time=0.4)
            vo.wait_until("Every AWS account")
            self.play(Create(m.acct), FadeIn(m.acct_lab), run_time=1.0)
            vo.wait_until("a private, walled town")
            self.play(Create(m.wall), FadeIn(m.wall_lab), run_time=1.0)
            vo.wait_until("Ours had six public subnets")
            self.play(LaggedStart(*[GrowFromEdge(s, DOWN) for s in m.streets], lag_ratio=0.12), run_time=1.3)
            inf = VGroup(inferred(size=20), serif("one street per building · us-east-1a … f", 20, GUESS_C)
                         ).arrange(RIGHT, buff=0.15).move_to([2.2, 1.8, 0])
            self.play(FadeIn(inf), run_time=0.5)
            vo.wait_until("Public means")
            self.play(FadeIn(m.gate), FadeIn(m.gate_lab), GrowArrow(m.out), run_time=0.7)
            self.play(Create(m.road), LaggedStart(*[Create(s) for s in m.stubs], lag_ratio=0.1), run_time=1.0)
            # a dot drives up street 1a to the gate
            car = Dot(radius=0.09, color=QUESTION_C).move_to([XS[0], -0.2, 0]).set_z_index(5)
            path = VMobject().set_points_as_corners([[XS[0], -0.2, 0], [XS[0], 1.15, 0], m.gate.get_left(),
                                                     m.gate.get_top() + UP * 0.6])
            self.play(FadeIn(car), run_time=0.2)
            self.play(MoveAlongPath(car, path), run_time=1.4)
            self.play(FadeOut(car), run_time=0.2)
            vo.wait_until("The team left the network section")
            note = VGroup(evidence_tag("notes"),
                          serif("networkConfiguration left out on purpose → the default VPC's public subnets", 22,
                                S.WHITE)).arrange(RIGHT, buff=0.2)
            note = boxed(note, S.GREY)
            note.scale_to_fit_width(min(note.width, 12.8)).move_to([0, -3.15, 0])
            self.play(FadeIn(note, shift=UP * 0.1), run_time=0.6)
            self.play(Indicate(m.wall, color=AWS_BOX_C, scale_factor=1.02), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the desk's nodes, the task
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(note), FadeOut(inf), run_time=0.4)
            nodes = VGroup(*[Dot([XS[i], 0.1, 0], radius=0.16, color=AWS_BOX_C).set_z_index(4) for i in (0, 1, 2)])
            joint = DashedLine(nodes[0].get_center(), nodes[2].get_center(), color=AWS_BOX_C, stroke_width=3)
            nlab = boxed(serif("load balancer: one desk, several streets", 22, AWS_BOX_C), AWS_BOX_C,
                         buff=0.12).move_to([-3.2, -3.2, 0])
            self.play(LaggedStart(*[GrowFromCenter(n) for n in nodes], lag_ratio=0.2), Create(joint),
                      FadeIn(nlab), run_time=1.2)
            vo.wait_until("Those are the handful")
            cards = VGroup(*[chip("x.x.x.x", PORT_C, size=20, fill=0.12).move_to([XS[i], 0.55, 0]).set_z_index(5)
                             for i in (0, 1, 2)])
            src = chip("the phone book's answer (S02)", S.GREY, size=20, mono_font=False).move_to([2.6, 2.3, 0])
            self.play(FadeIn(src), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in cards], lag_ratio=0.15),
                      run_time=1.0)
            vo.wait_until("Our worker, the task")
            task = task_chip().move_to([XS[3], 0.1, 0]).set_z_index(4)
            self.play(FadeIn(task, shift=DOWN * 0.3), run_time=0.6)
            tlab = boxed(serif("our task: one street", 22, CONT_C), CONT_C, buff=0.12).move_to([2.6, -3.2, 0])
            self.play(FadeIn(tlab), Indicate(m.streets[3], color=CONT_C, scale_factor=1.03), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- porter vs network card
        with self.voiceover(SAY[3]) as vo:
            self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.6)
            lap = RoundedRectangle(width=5.2, height=3.4, corner_radius=0.15, stroke_color=LAPTOP_C,
                                   stroke_width=2.5).move_to([-3.6, 0.6, 0])
            lap_lab = sans("LAPTOP · E1", 20, S.GREY).next_to(lap, UP, buff=0.1).align_to(lap, LEFT)
            port = mono("127.0.0.1:8080", 22, PORT_C).move_to([-4.6, 1.6, 0])
            porter = chip("Docker's porter", S.GREY, size=20, mono_font=False).move_to([-4.6, 0.6, 0])
            ctr = task_chip(1.6, 0.8, "retrieve").move_to([-2.2, -0.4, 0])
            a1 = Arrow(port.get_bottom(), porter.get_top(), buff=0.08, color=PORT_C, stroke_width=3)
            a2 = Arrow(porter.get_right(), ctr.get_left(), buff=0.08, color=PORT_C, stroke_width=3)
            self.play(Create(lap), FadeIn(lap_lab), FadeIn(port), FadeIn(porter), FadeIn(ctr), run_time=0.8)
            tok = Dot(radius=0.08, color=QUESTION_C).move_to(port.get_bottom()).set_z_index(6)
            self.play(GrowArrow(a1), GrowArrow(a2), run_time=0.6)
            self.play(FadeIn(tok), run_time=0.1)
            self.play(MoveAlongPath(tok, VMobject().set_points_as_corners(
                [port.get_bottom(), porter.get_center(), ctr.get_center()])), run_time=1.0)
            self.play(FadeOut(tok), run_time=0.2)
            vo.wait_until("Here there is no porter")
            street = Rectangle(width=1.5, height=5.6, stroke_width=0).set_fill(STREET_C, 0.85).move_to([0.9, -0.2, 0])
            st_lab = mono("street 1d", 20, S.BG).move_to([0.9, -2.7, 0])
            ftask = task_chip(1.3, 0.7).move_to([0.9, 1.5, 0])
            fout = dashed_outline(ftask, AWS_BOX_C, buff=0.15)
            nop = boxed(serif("here: no porter", 22, ERR_C), ERR_C, buff=0.12).move_to([-3.6, -2.45, 0])
            self.play(FadeIn(street), FadeIn(st_lab), FadeIn(ftask), Create(fout), FadeIn(nop), run_time=0.9)
            vo.wait_until("Fargate plugs a network card")
            card = eni_card().move_to([4.5, 0.3, 0])
            self.play(FadeIn(card, shift=LEFT * 0.4), run_time=0.4)
            self.play(card.animate.move_to([0.9, 0.1, 0]), run_time=0.9)
            plug = Line(fout.get_bottom(), card.frame.get_top(), color=S.GREEN, stroke_width=4)
            eni = sans("ENI", 20, S.GREEN).next_to(card, LEFT, buff=0.1)
            self.play(Create(plug), FadeIn(eni), run_time=0.5)
            vo.wait_until("Three things hang")
            a = card.frame.get_right()
            priv = VGroup(mono(f"private {PRIVATE_IP}", 22, PORT_C),
                          serif("the address the clipboard lists", 20, S.GREY)).arrange(DOWN, buff=0.06,
                                                                                    aligned_edge=LEFT)
            priv.move_to([4.6, 1.75, 0])
            pub = VGroup(coin(0.2), sans("public address", 22, MONEY_C), inferred(size=20)).arrange(RIGHT, buff=0.15)
            pub.move_to([4.6, 0.1, 0])
            if pub.get_right()[0] > 6.5: pub.shift(LEFT * (pub.get_right()[0] - 6.5))
            sg = list_card("security group = door list", "8080 ← ?").move_to([4.6, -1.55, 0])
            hooks = VGroup(*[Line(a, it.get_left() + LEFT * 0.08, color=S.GREY, stroke_width=2)
                             for it in (priv, pub, sg)])
            vo.wait_until("the private address the clipboard")
            self.play(Create(hooks[0]), FadeIn(priv, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("a public address")
            self.play(Create(hooks[1]), FadeIn(pub, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("and a security group")
            self.play(Create(hooks[2]), FadeIn(sg, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- coins
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.6)
            big = coin(0.4).move_to([-3.2, 2.5, 0])
            price = VGroup(mono("$0.005 / hour", 28, MONEY_C), serif("per public address, used or not", 22,
                                                                     S.GREY)).arrange(DOWN, buff=0.08,
                                                                                      aligned_edge=LEFT)
            price.next_to(big, RIGHT, buff=0.3)
            self.play(FadeIn(big, scale=0.5), FadeIn(price), run_time=0.7)
            vo.wait_until("The runbook's own estimate")
            slots = VGroup()
            labels = ["desk", "desk", "desk?", "desk?", "desk?", "desk?", "task"]
            xs = [-4.8 + 1.5 * i for i in range(7)]
            for xx, lab in zip(xs, labels):
                c = coin(0.3).move_to([xx, -0.2, 0])
                if lab == "desk?":
                    c.set_opacity(0.35)
                t = sans(lab, 20, CONT_C if lab == "task" else AWS_BOX_C).next_to(c, DOWN, buff=0.12)
                slots.add(VGroup(c, t))
            self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.3) for s in slots], lag_ratio=0.12), run_time=1.4)
            drips = VGroup(*[Dot(radius=0.05, color=MONEY_C).move_to(s[0].get_bottom()) for s in slots])
            self.play(LaggedStart(*[d.animate.shift(DOWN * 0.8).set_opacity(0) for d in drips], lag_ratio=0.08),
                      run_time=1.0)
            eq1 = mono("$0.015–0.035/h ÷ $0.005/h = 3–7 addresses", 24, S.WHITE).move_to([0, -1.65, 0])
            self.play(Write(eq1), run_time=1.2)
            vo.wait_until("two to six for the desk's nodes")
            br1 = BraceBetweenPoints([xs[5] + 0.35, 0.35, 0], [xs[0] - 0.35, 0.35, 0], direction=UP, color=AWS_BOX_C)
            b1 = sans("2–6 desk nodes", 22, AWS_BOX_C).next_to(br1, UP, buff=0.08)
            self.play(FadeIn(br1), FadeIn(b1), run_time=0.6)
            vo.wait_until("and one for the task")
            br2 = BraceBetweenPoints([xs[6] + 0.35, 0.35, 0], [xs[6] - 0.35, 0.35, 0], direction=UP, color=CONT_C)
            b2 = sans("+ 1 task", 22, CONT_C).next_to(br2, UP, buff=0.08)
            self.play(FadeIn(br2), FadeIn(b2), run_time=0.5)
            tag = VGroup(evidence_tag("measured"), serif("arithmetic on the runbook's estimate", 20, S.GREY)
                         ).arrange(RIGHT, buff=0.15).move_to([0, -2.55, 0])
            self.play(FadeIn(tag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- the stranger; ponder
        with self.voiceover(SAY[5]) as vo:
            self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.5)
            wall = DashedLine([-1.6, -2.6, 0], [-1.6, 2.4, 0], color=AWS_BOX_C, stroke_width=3)
            wlab = sans("town wall", 20, AWS_BOX_C).next_to(wall, UP, buff=0.08)
            street = Rectangle(width=1.6, height=5.0, stroke_width=0).set_fill(STREET_C, 0.25).move_to([2.6, -0.1, 0])
            task = task_chip(1.4, 0.8).move_to([3.1, 0.0, 0])
            d8080 = door("8080", height=0.7).next_to(task, LEFT, buff=0.02)
            pc = VGroup(coin(0.22), sans("public address", 20, MONEY_C)).arrange(RIGHT, buff=0.1)
            pc.next_to(task, UP, buff=0.35).shift(RIGHT * 0.4)
            d8080.set_z_index(2); task.set_z_index(2); pc.set_z_index(2)
            self.play(Create(wall), FadeIn(wlab), FadeIn(street), FadeIn(task), FadeIn(d8080), FadeIn(pc),
                      run_time=0.8)
            vo.wait_until("The task had a public address")
            stranger = person().move_to([-5.0, -0.1, 0])
            slab = sans("a stranger", 20, ERR_C).next_to(stranger, DOWN, buff=0.1)
            arr = Arrow(stranger.get_right(), d8080.frame.get_left(), buff=0.12, color=ERR_C, stroke_width=4)
            self.play(FadeIn(stranger), FadeIn(slab), run_time=0.4)
            self.play(GrowArrow(arr), Indicate(pc, color=MONEY_C), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.5)
        pcard = pause_and_ponder(self, "The task had a public address.\nCould a stranger skip the receptionist\n"
                                       "and knock on 8080 directly?", seconds=8)

        # 7 ---------------------------------------------------------------- two door lists on the route
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(pcard), run_time=0.4)
            tr = trk("door list A")
            web = task_chip(1.2, 0.7, "web").move_to([-5.6, 0.3, 0])
            wlab = sans("laptop", 20, S.GREY).next_to(web, DOWN, buff=0.1)
            desk = RoundedRectangle(width=2.6, height=1.4, corner_radius=0.1, stroke_color=AWS_BOX_C,
                                    stroke_width=3).set_fill(AWS_BOX_C, 0.08).move_to([-0.7, 0.3, 0])
            dlab = sans("load balancer", 22, S.WHITE).move_to(desk)
            d443 = door("443", height=0.8).next_to(desk, LEFT, buff=0.02)
            task = task_chip(1.6, 1.0).move_to([4.6, 0.3, 0])
            tout = dashed_outline(task, AWS_BOX_C, buff=0.15)
            d8080 = door("8080", height=0.8).next_to(tout, LEFT, buff=0.02)
            self.play(FadeIn(tr), FadeIn(web), FadeIn(wlab), FadeIn(desk), FadeIn(dlab), FadeIn(d443),
                      FadeIn(task), Create(tout), FadeIn(d8080), run_time=0.8)
            vo.wait_until("There are two on our route")
            la = list_card("door list A", "443 ← anyone").next_to(d443, UP, buff=0.3)
            lb = list_card("door list B", "8080 ← only the desk").next_to(d8080, UP, buff=0.3)
            la.shift(LEFT * 0.4)
            lb.shift(LEFT * 0.6)
            inf = VGroup(inferred(size=20), serif("most likely · settle at M5: describe-security-groups", 20,
                                                  GUESS_C)).arrange(RIGHT, buff=0.15).move_to([0, -3.1, 0])
            self.play(FadeIn(la, shift=DOWN * 0.15), FadeIn(lb, shift=DOWN * 0.15), FadeIn(inf), run_time=0.8)
            vo.wait_until("The load balancer's list is checked")
            tok = Dot(radius=0.1, color=QUESTION_C).move_to(web.get_right()).set_z_index(6)
            self.play(FadeIn(tok), run_time=0.2)
            self.play(tok.animate.move_to(d443.frame.get_left() + LEFT * 0.25), run_time=0.8)
            self.play(Indicate(la, color=OK_C, scale_factor=1.06), run_time=0.6)
            ck = mark_ok(0.3).next_to(la, RIGHT, buff=0.1)
            self.play(FadeIn(ck), run_time=0.3)
            vo.wait_until("before any envelope is sealed")
            seal = padlock(0.32).next_to(d443, DOWN, buff=0.45)
            sl = serif("then the seal", 20, TLS_C).next_to(seal, DOWN, buff=0.08)
            order = VGroup(chip("1 · door list", GUESS_C, size=20, mono_font=False),
                           chip("2 · seal (TLS)", S.WHITE, size=20, mono_font=False)).arrange(RIGHT, buff=0.25)
            order.move_to([-0.6, -2.3, 0])
            self.play(FadeIn(seal, scale=0.5), FadeIn(sl), FadeIn(order), run_time=0.7)
            vo.wait_until("and it most likely says")
            self.play(Indicate(la[1][1], color=QUESTION_C), run_time=0.7)
            vo.wait_until("The task's list is checked")
            tr2 = trk("door list B")
            self.play(ReplacementTransform(tr, tr2), FadeOut(order), run_time=0.5)
            tr = tr2
            self.play(tok.animate.move_to(desk.get_center() + DOWN * 0.45), run_time=0.6)
            self.play(tok.animate.move_to(d8080.frame.get_left() + LEFT * 0.25), run_time=0.8)
            self.play(Indicate(lb, color=OK_C, scale_factor=1.06), run_time=0.6)
            ck2 = mark_ok(0.3).next_to(lb, RIGHT, buff=0.1)
            self.play(FadeIn(ck2), tok.animate.move_to(task.get_center()), run_time=0.5)
            self.play(FadeOut(tok), run_time=0.2)
            vo.wait_until("So a stranger")
            stranger = person().move_to([0.6, -2.0, 0])
            self.play(FadeIn(stranger), run_time=0.3)
            tgt = d8080.frame.get_bottom() + DOWN * 0.1
            arr = Arrow(stranger.get_top(), tgt, buff=0.05, color=ERR_C, stroke_width=4)
            self.play(GrowArrow(arr), run_time=0.6)
            self.play(Indicate(lb, color=ERR_C, scale_factor=1.08), run_time=0.5)
            bounce = Arrow(tgt, stranger.get_top() + LEFT * 0.7, buff=0.05, color=ERR_C, stroke_width=4)
            no = mark_bad(0.32).next_to(d8080, DOWN, buff=0.05).shift(LEFT * 0.5)
            self.play(ReplacementTransform(arr, bounce), FadeIn(no), run_time=0.6)
            bh = serif("turned away before any handshake", 22, ERR_C).next_to(stranger, RIGHT, buff=0.25)
            self.play(FadeIn(bh), run_time=0.4)
            vo.wait_until("And even then")
            keyc = chip("and /retrieve still wants the key", S.WHITE, size=20, mono_font=False)
            keyc.next_to(tout, DOWN, buff=0.35).align_to(tout, RIGHT)
            self.play(FadeIn(keyc, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 8 ---------------------------------------------------------------- the L16 toggle
        with self.voiceover(SAY[7]) as vo:
            self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.6)
            wall = DashedVMobject(Rectangle(width=7.4, height=4.6, stroke_color=AWS_BOX_C, stroke_width=2)
                                  .move_to([-2.4, -0.15, 0]), num_dashes=70)
            pub_st = Rectangle(width=1.5, height=3.8, stroke_width=0).set_fill(STREET_C, 0.85).move_to([-4.4, -0.15, 0])
            pub_l = sans("public street", 20, AWS_BOX_C).next_to(pub_st, UP, buff=0.06)
            prv_st = Rectangle(width=1.5, height=3.8, stroke_width=0).set_fill(S.GREY_DARK, 0.9).move_to([-0.4, -0.15, 0])
            prv_l = sans("private street", 20, S.GREY).next_to(prv_st, UP, buff=0.06)
            gate = RoundedRectangle(width=0.9, height=0.45, corner_radius=0.05, stroke_color=PORT_C,
                                    stroke_width=3).set_fill(PORT_C, 0.25).move_to([-5.9, 1.5, 0])
            glab = sans("gateway", 20, PORT_C).next_to(gate, DOWN, buff=0.08)
            task = task_chip(1.2, 0.6).move_to([-4.4, -0.3, 0]).set_z_index(5)
            tc = coin(0.18).next_to(task, UP, buff=0.1)
            ctag = VGroup(RoundedRectangle(width=1, height=1, corner_radius=0.08, stroke_color=S.GREY,
                                           stroke_width=1.2),
                          sans("Course version: AC215 L16 · 03:45 · private subnets, route tables and NAT", 20,
                               S.GREY))
            ctag[0].stretch_to_fit_width(ctag[1].width + 0.3).stretch_to_fit_height(ctag[1].height + 0.2)
            ctag[0].move_to(ctag[1])
            ctag.move_to([0, -3.15, 0])
            self.play(Create(wall), FadeIn(pub_st), FadeIn(pub_l), FadeIn(gate), FadeIn(glab), FadeIn(task),
                      FadeIn(tc), FadeIn(ctag), run_time=0.8)
            vo.wait_until("the task in a private street")
            self.play(FadeIn(prv_st), FadeIn(prv_l), run_time=0.5)
            self.play(task.animate.move_to([-0.4, -0.3, 0]), FadeOut(tc, shift=UP * 0.3), run_time=1.0)
            nocoin = serif("no public address", 20, S.GREY).next_to(task, DOWN, buff=0.15)
            self.play(FadeIn(nocoin), run_time=0.4)
            vo.wait_until("its road out through a NAT gateway")
            nat = RoundedRectangle(width=1.2, height=0.7, corner_radius=0.06, stroke_color=AWS_BOX_C,
                                   stroke_width=3).set_fill(S.BG, 1).move_to([-4.4, -1.4, 0]).set_z_index(4)
            natl = sans("NAT", 22, AWS_BOX_C).move_to(nat).set_z_index(5)
            self.play(FadeIn(nat), FadeIn(natl), run_time=0.5)
            path = VMobject().set_points_as_corners([task.get_left(), [-2.4, -0.3, 0], [-2.4, -1.4, 0],
                                                     nat.get_right(), nat.get_left() + LEFT * 0.0,
                                                     [-5.4, -1.4, 0], [-5.4, 1.5, 0], gate.get_right()])
            road = path.copy().set_stroke(PORT_C, 3)
            self.play(Create(road), run_time=1.0)
            pk = Dot(radius=0.08, color=QUESTION_C).move_to(task.get_left()).set_z_index(6)
            self.play(FadeIn(pk), run_time=0.1)
            self.play(MoveAlongPath(pk, path), run_time=1.6)
            self.play(FadeOut(pk), run_time=0.1)
            vo.wait_until("Safer, and one more hourly meter")
            meter = VGroup(coin(0.2), mono("≈ $1/day + data", 22, MONEY_C), inferred(size=20)).arrange(RIGHT, buff=0.12)
            meter.move_to([3.7, -0.8, 0])
            safer = VGroup(mark_ok(0.28), serif("safer: no public address", 22, OK_C)).arrange(RIGHT, buff=0.15)
            safer.move_to([3.5, 0.2, 0]).align_to(meter, LEFT)
            mline = DashedLine(nat.get_right() + RIGHT * 0.05, meter.get_left(), color=MONEY_C, stroke_width=2)
            self.play(FadeIn(safer), run_time=0.4)
            self.play(Create(mline), FadeIn(meter), run_time=0.6)
            vo.wait_until("For one course service")
            prag = boxed(serif("ours: public streets,\na key at the door", 22, S.WHITE), S.GREY, buff=0.15)
            prag.move_to([3.6, 1.7, 0])
            self.play(FadeIn(prag, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("And the unsealed last hop")
            why = VGroup(sans("why the plain last hop is fine here", 22, GUESS_C),
                         serif("inside our own VPC\nbetween two door lists", 22, S.WHITE),
                         inferred(size=20)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            why = boxed(why, GUESS_C, buff=0.18).move_to([3.7, -2.0, 0])
            self.play(FadeOut(mline), FadeOut(meter), FadeIn(why, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 9 ---------------------------------------------------------------- Part-1 end frame
        with self.voiceover(SAY[8]) as vo:
            self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.6)
            names = STOPS[:9]
            chips = [chip(n, S.GREY_DARK, size=20, fill=0.05) for n in names]
            row1 = VGroup(*chips[:5]).arrange(RIGHT, buff=0.4).move_to([0, 1.7, 0])
            row2 = VGroup(*chips[5:]).arrange(RIGHT, buff=0.4)
            inside = VGroup(RoundedRectangle(width=2.3, height=1.0, corner_radius=0.1, stroke_color=CONT_C,
                                             stroke_width=2.5).set_fill(CONT_C, 0.12),
                            sans("inside the box", 20, CONT_C))
            inside[1].move_to(inside[0]).shift(UP * 0.22)
            inside.next_to(chips[8], RIGHT, buff=0.4)
            VGroup(row2, inside).move_to([0, 0.2, 0])
            links = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.06, color=S.GREY_DARK, stroke_width=3,
                                   max_tip_length_to_length_ratio=0.3)
                             for a, b in zip(chips[:4], chips[1:5])],
                           *[Arrow(a.get_right(), b.get_left(), buff=0.06, color=S.GREY_DARK, stroke_width=3,
                                   max_tip_length_to_length_ratio=0.3)
                             for a, b in zip(chips[5:8], chips[6:9])])
            p0 = chips[4].get_bottom() + DOWN * 0.05
            p3 = chips[5].get_top() + UP * 0.32
            midy = (p0[1] + p3[1]) / 2
            turn = VGroup(Line(p0, [p0[0], midy, 0]), Line([p0[0], midy, 0], [p3[0], midy, 0]),
                          Arrow([p3[0], midy + 0.1, 0], p3, buff=0, max_tip_length_to_length_ratio=0.5))
            turn.set_color(S.GREY_DARK).set_stroke(width=3)
            ia = Arrow(chips[8].get_right(), inside.get_left(), buff=0.06, color=S.GREY_DARK, stroke_width=3)
            hdr = sans("PART 1 · GETTING THERE · the route so far", 22, S.GREY).move_to([0, 2.9, 0])
            self.play(FadeIn(hdr), LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.05), Create(links),
                      Create(turn), FadeIn(inside), Create(ia), run_time=1.2)

            def lite(i):
                c = chips[i]
                return AnimationGroup(c.bg.animate.set_stroke(S.WHITE).set_fill(S.WHITE, 0.15),
                                      Flash(c, color=S.WHITE, flash_radius=c.width * 0.55, line_length=0.12))

            def lite_link(i):
                return links[i].animate.set_color(S.WHITE)

            self.play(lite(0), run_time=0.4)
            steps = [("The phone book", [1], [0]), ("door list A", [2, 3], [1, 2]), ("the seal", [4], [3]),
                     ("the receptionist", [5], []), ("the clipboard", [6], [4]), ("door list B", [7], [5]),
                     ("door eighty eighty", [8], [6])]
            for anchor, idx, li in steps:
                vo.wait_until(anchor)
                extra = [turn.animate.set_color(S.WHITE)] if 5 in idx else []
                self.play(*[lite(i) for i in idx], *[lite_link(i) for i in li], *extra, run_time=0.45)
            vo.wait_until("Every one of them let the request through")
            ticks = VGroup(*[mark_ok(0.22).next_to(c, UP, buff=0.06) for c in chips])
            self.play(LaggedStart(*[FadeIn(t) for t in ticks], lag_ratio=0.06), run_time=0.8)
            vo.wait_until("The no came from inside the box")
            b401 = status_badge(401, size=24).move_to(inside[0].get_center() + DOWN * 0.2 + LEFT * 0.4)
            self.play(ia.animate.set_color(S.WHITE), FadeIn(b401, scale=0.5),
                      inside[0].animate.set_stroke(ERR_C), run_time=0.6)
            self.play(Indicate(b401, color=ERR_C, scale_factor=1.3), run_time=0.6)
            cap = serif("The “no” came from inside the box —\nand so did a key nobody typed.", 30,
                        S.WHITE)
            cap = boxed(cap, QUESTION_C, buff=0.25).move_to([0, -1.9, 0])
            self.play(FadeIn(cap, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("and so did a key")
            kg = VGroup(Circle(radius=0.12, stroke_color=S.WHITE, stroke_width=3),
                        Line(ORIGIN, RIGHT * 0.4, color=S.WHITE, stroke_width=3))
            kg[1].next_to(kg[0], RIGHT, buff=0)
            kg.next_to(b401, RIGHT, buff=0.2)
            self.play(FadeIn(kg, scale=0.5), run_time=0.4)
            endc = chip("end of Part 1 · next: who is allowed, and as whom", S.GREY, size=20, mono_font=False)
            endc.move_to([0, -3.25, 0])
            self.play(FadeIn(endc), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(mm) for mm in list(self.mobjects)], run_time=0.8)
