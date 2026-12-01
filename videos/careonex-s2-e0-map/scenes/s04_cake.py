"""S04 · A cake in four layers (V-P: LayerCake on the CalendarRibbon).

Layout (fixed for the whole scene after beat 1):
  bottom      the calendar ribbon 09-29 -> 12-01 (x -3.0 .. 6.2), bands M2/M3/M4, five flags
  above it    the cake: four layer bars, each grows from the date it began (ghost layer 5 last)
  left column the permission staircase climbing the account's wall (one rung per widening)
  top area    a "callout" for the beat's pieces; at the end of a beat they drop into their layer
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BAD_C, CODE_C, CONNY_C, DATA_C, GUESS_C, MONEY_C, NARRATION, QUERY_C, STALE_C,
                    account_building, evidence_tag, milestone_chip, mono, ribbon, sans, see_chips,
                    serif, stamp, strike, terminal)

SAY = NARRATION["S04"]

X0, X1 = -3.0, 6.2              # ribbon span
RIB_Y = -3.15
LAYER_H = 0.4
LAYER_Y = [-2.35, -1.9, -1.45, -1.0, -0.55]     # centres of layers 1..5
WALL_X = -6.45
RUNG_X1 = -3.35
CALL_TOP, CALL_BOT = 3.5, -0.1                  # callout area (x from -3.1 to 6.5)


def wrap(s: str, maxw: float, size: float = 20) -> str:
    """Greedy word wrap for a serif line so it fits `maxw` scene units."""
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if cur and serif(t, size).width > maxw:
            out.append(cur)
            cur = w
        else:
            cur = t
    out.append(cur)
    return "\n".join(out)


def card(name: str, sub: str | None = None, color: str = AWS_C, width: float = 3.05, font: str = "mono") -> VGroup:
    """A compact box: NAME in the colour, an optional serif 'our use' line (wrapped to fit) under it."""
    nm = (mono if font == "mono" else sans)(name, 20, color)
    if nm.width > width - 0.3:
        nm = sans(name, 20, color)
    rows = [nm]
    if sub:
        rows.append(serif(wrap(sub, width - 0.35), 20, S.GREY))
    inner = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    frame = RoundedRectangle(width=width, height=inner.height + 0.3, corner_radius=0.12, stroke_color=color,
                             stroke_width=2.2).set_fill(color, 0.08)
    inner.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.15)
    g = VGroup(frame, inner)
    g.frame, g.inner = frame, inner
    return g


def coin_tag(label: str) -> VGroup:
    coin = Circle(radius=0.16, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    return VGroup(coin, mono(label, 20, MONEY_C)).arrange(RIGHT, buff=0.12)


def grid(cards, cols: int, top: float = CALL_TOP, left: float = -3.05, width: float = 9.5, gap: float = 0.15):
    """Place cards in rows of `cols`, rows top-aligned, starting at `top`."""
    cw = (width - (cols - 1) * gap) / cols
    y = top
    for r in range(0, len(cards), cols):
        row = cards[r:r + cols]
        h = max(c.height for c in row)
        for i, c in enumerate(row):
            c.move_to([left + cw / 2 + i * (cw + gap), y - c.height / 2, 0])
        y -= h + gap
    return VGroup(*cards)


def layer_bar(i: int, start: str, label: str, stroke: str, fill: str, fill_op: float = 0.25, end_x: float = X1,
              rb=None) -> VGroup:
    xa = rb.x(start)
    r = Rectangle(width=end_x - xa, height=LAYER_H, stroke_color=stroke, stroke_width=2.2).set_fill(fill, fill_op)
    r.move_to([(xa + end_x) / 2, LAYER_Y[i], 0])
    lab = sans(label, 20, S.WHITE)
    if lab.width < r.width - 1.3:
        lab.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.15)
    else:
        lab.next_to(r, LEFT, buff=0.15)
    g = VGroup(r, lab)
    g.rect, g.label = r, lab
    return g


def rung(i: int, text: str, color: str = S.WHITE) -> VGroup:
    y = LAYER_Y[i] if i < 5 else LAYER_Y[4] + 0.45
    ln = Line([WALL_X, y - 0.12, 0], [RUNG_X1, y - 0.12, 0], color=color, stroke_width=3)
    t = sans(text, 20, color).next_to(ln, UP, buff=0.06).align_to(ln, LEFT).shift(RIGHT * 0.12)
    g = VGroup(ln, t)
    g.line, g.text = ln, t
    return g


class LayerCake(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- one account, two tenants
        with self.voiceover(SAY[0]) as vo:
            bld = account_building(width=8.0, height=4.0, size=24).move_to(UP * 0.55)
            self.play(Create(bld.body), Create(bld[1]), FadeIn(bld[2]), run_time=1.2)
            self.play(FadeIn(bld.shade), Create(bld.wall), run_time=0.8)
            vo.wait_until("Nadir's real production")
            prod_note = serif("Nadir's real\nproduction", 22, S.GREY).move_to(bld.right_c)
            self.play(FadeIn(bld.prod), FadeIn(prod_note), run_time=0.8)
            vo.wait_until("our course project")
            ours_note = serif("our course project", 22, S.WHITE).move_to(bld.left_c).shift(UP * 0.3)
            self.play(FadeIn(bld.ours, scale=1.3), FadeIn(ours_note), run_time=0.8)
            vo.wait_until("One rulebook")
            rule = VGroup(mono("permission set AC215", 22, QUERY_C),
                          serif("one rulebook saying what our logins may touch", 24, S.WHITE)
                          ).arrange(RIGHT, buff=0.3).move_to(DOWN * 2.35)
            tag = evidence_tag("notes").to_corner(UR, buff=0.6)
            self.play(FadeIn(rule, shift=UP * 0.15), FadeIn(tag), run_time=0.8)
            # a login walks in on our side, then bounces off the glass wall
            key = VGroup(Dot(radius=0.11, color=QUERY_C), sans("our login", 20, QUERY_C)).arrange(RIGHT, buff=0.1)
            key.move_to(bld.left_c).shift(DOWN * 0.6 + LEFT * 1.6)
            self.play(FadeIn(key, shift=RIGHT * 0.5), run_time=0.5)
            wall_x = bld.wall.get_x()
            self.play(key.animate.shift(RIGHT * (wall_x - key.get_right()[0] - 0.08)), run_time=0.8, rate_func=rush_into)
            x = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(BAD_C, 6).scale(0.18).move_to(
                [wall_x + 0.25, key.get_y(), 0])
            self.play(FadeIn(x, scale=1.6), key.animate.shift(LEFT * 0.7), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 1 ---------------------------------------------------------------- layer 1, 09-29
        with self.voiceover(SAY[1]) as vo:
            wall = DashedLine([WALL_X, -2.6, 0], [WALL_X, 1.5, 0], color=AWS_C, stroke_width=3, dash_length=0.12)
            wall_lab = VGroup(sans("the rulebook,", 20, AWS_C), sans("step by step", 20, AWS_C)).arrange(
                DOWN, aligned_edge=LEFT, buff=0.06).next_to(wall.get_top(), RIGHT, buff=0.12).shift(DOWN * 0.15)
            self.play(FadeOut(VGroup(rule, prod_note, ours_note, key, x, tag)),
                      FadeOut(VGroup(*[m for m in bld if m is not bld.body])),
                      ReplacementTransform(bld.body, wall), run_time=1.0)
            rb = ribbon(y=RIB_Y, x0=X0, x1=X1, size=22)
            cursor_src = rb.cursor
            rb.remove(cursor_src)
            for m in list(rb.submobjects):
                if isinstance(m, Text) and m.text == "12-01":
                    rb.remove(m)
            self.rb = rb
            self.play(Create(rb[0]), FadeIn(VGroup(*rb[1:])), FadeIn(wall_lab), run_time=1.2)
            today = self.today_line("11-30")
            self.play(FadeIn(today), run_time=0.4)

            L1 = layer_bar(0, "09-29", "1 · The account", AWS_C, AWS_C, 0.12, rb=rb)
            r1 = rung(0, "09-29 · Nova only")
            self.play(GrowFromEdge(L1.rect, LEFT), Indicate(rb.flag["09-29"], color=AWS_C), run_time=1.2)
            self.play(FadeIn(L1.label), Create(r1.line), FadeIn(r1.text), run_time=0.7)
            quote = VGroup(serif("“Status (2026-09-29): the account side is done.”", 22, S.WHITE),
                           sans("TEAM_SETUP.md", 20, S.GREY)).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
            quote.move_to([0, CALL_TOP - 0.2, 0]).align_to([-3.05, 0, 0], LEFT)
            cards = [card("Identity Center", "our team's sign-in door", width=4.65),
                     card("AC215 permission set", "one rulebook for our logins", width=4.65),
                     card("Nova 2 Sonic", "the voice that listens and speaks", width=4.65),
                     card("Bedrock budget", "$30 / month", MONEY_C, width=4.65)]
            cg = grid(cards, 2, top=CALL_TOP - 0.6)
            vo.wait_until("Our sign-in door")
            self.play(FadeIn(quote), LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in cards[:2]], lag_ratio=0.4),
                      run_time=1.2)
            vo.wait_until("exactly one model")
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in cards[2:]], lag_ratio=0.4), run_time=1.0)
            vo.wait_until("still there today")
            self.play(FadeOut(cg, target_position=L1.rect.get_center(), scale=0.1), FadeOut(quote),
                      L1.rect.animate.set_fill(AWS_C, 0.3), run_time=1.0)
            self.play(L1.rect.animate.set_fill(AWS_C, 0.12), run_time=0.4)

        # 2 ---------------------------------------------------------------- layer 2, October, M2
        with self.voiceover(SAY[2]) as vo:
            L2 = layer_bar(1, "10-03", "2 · The library and the app", DATA_C, CODE_C, 0.22, rb=rb)
            self.play(GrowFromEdge(L2.rect, LEFT), run_time=1.2)
            self.play(FadeIn(L2.label), run_time=0.4)
            vo.wait_until("On October third")
            r2 = rung(1, "10-03 · + S3, Vectors, KB")
            aws_cards = [card("S3", "folders for our documents"), card("S3 Vectors + Titan", "the library's index"),
                         card("Knowledge Base", "search desk over the library")]
            grid(aws_cards, 3)
            self.play(Create(r2.line), FadeIn(r2.text),
                      LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in aws_cards], lag_ratio=0.3), run_time=1.4)
            vo.wait_until("The first commit")
            code_cards = [card("6 pipeline jobs", None, CODE_C, width=2.3, font="sans"),
                          card("retrieve", None, CODE_C, width=2.3),
                          card("voice agent", None, CODE_C, width=2.3, font="sans"),
                          card("web (the page)", None, CODE_C, width=2.3, font="sans")]
            grid(code_cards, 4, top=CALL_TOP - aws_cards[0].height - 0.25)
            first = VGroup(mono("10-04", 20, S.WHITE), mono("c7aa75f", 20, S.GREY),
                           serif("first commit: Nova Sonic tool use calls retrieve", 22, S.WHITE)
                           ).arrange(RIGHT, buff=0.25)
            first.next_to(VGroup(*code_cards), DOWN, buff=0.3).align_to(code_cards[0], LEFT)
            self.play(Indicate(rb.flag["10-04"], color=CODE_C, scale_factor=1.6),
                      LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in code_cards], lag_ratio=0.2),
                      FadeIn(first), run_time=1.4)
            inf = evidence_tag("inferred", "code existed before git: commit one added 7,903 lines")
            inf.next_to(first, DOWN, buff=0.2).align_to(first, LEFT)
            self.play(FadeIn(inf), run_time=0.6)
            vo.wait_until("October nineteenth")
            burst = VGroup(mono("10-19", 20, S.WHITE),
                           serif("the repo gets its shape: src/ layout · src/web · first CI file", 22, S.WHITE)
                           ).arrange(RIGHT, buff=0.25).next_to(inf, DOWN, buff=0.2).align_to(first, LEFT)
            spark = VGroup(*[Line(ORIGIN, 0.25 * np.array([np.cos(a), np.sin(a), 0]), color=QUERY_C, stroke_width=3)
                             .shift(0.12 * np.array([np.cos(a), np.sin(a), 0])) for a in np.linspace(0, TAU, 9)[:-1]])
            spark.move_to(rb.flag["10-19"].get_top())
            self.play(FadeIn(burst), FadeIn(spark, scale=0.3), Indicate(rb.flag["10-19"], color=QUERY_C), run_time=1.0)
            self.play(FadeOut(spark, scale=1.6), run_time=0.4)
            vo.wait_until("Milestone two is a layer")
            r3 = rung(2, "10-20 · + model ARNs")
            m2 = milestone_chip("M2", filled=True).move_to([5.0, LAYER_Y[1], 0])
            callout = VGroup(*aws_cards, *code_cards, first, inf, burst)
            self.play(FadeOut(callout, target_position=L2.rect.get_center(), scale=0.1),
                      Create(r3.line), FadeIn(r3.text), run_time=1.0)
            self.play(FadeIn(m2, scale=1.5), run_time=0.5)

        # 3 ---------------------------------------------------------------- layer 3, November, M3
        with self.voiceover(SAY[3]) as vo:
            L3 = layer_bar(2, "11-04", "3 · Cloud training and compute", AWS_C, AWS_C, 0.3, rb=rb)
            self.play(GrowFromEdge(L3.rect, LEFT), FadeIn(L3.label), run_time=1.2)
            c3 = [card("SageMaker", "rented GPU for training"),
                  card("SageMaker Pipelines", "the training recipe,\nstep by step"),
                  card("ECR", "shelf for our images"),
                  card("ECS Express · Fargate", "rented computer that\nran retrieve"),
                  card("Load balancer + HTTPS", "receptionist with a\npadlocked address"),
                  card("Secrets Manager", "locker for the API key"),
                  card("CloudWatch + SNS", "diary, alarm, e-mail")]
            grid(c3, 3)
            self.l3_cards = c3
            vo.wait_until("Each new kind")
            key = Dot(radius=0.1, color=QUERY_C).move_to(r3.line.get_center() + UP * 0.02)
            self.play(FadeIn(key, scale=0.4), run_time=0.3)
            vo.wait_until("SageMaker and the image shelf")
            r4 = rung(3, "11-04 · + SageMaker, ECR")
            self.play(Create(r4.line), FadeIn(r4.text), key.animate.move_to(r4.line.get_center()),
                      Indicate(L3.rect, color=AWS_C, scale_factor=1.02),
                      LaggedStart(*[FadeIn(c3[i], shift=DOWN * 0.2) for i in (0, 1, 2)], lag_ratio=0.3), run_time=1.4)
            vo.wait_until("then the service")
            r5 = rung(4, "11-11 · + ECS & more")
            self.play(Create(r5.line), FadeIn(r5.text), key.animate.move_to(r5.line.get_center()),
                      Indicate(rb.flag["11-11"], color=AWS_C, scale_factor=1.6),
                      LaggedStart(*[FadeIn(c3[i], shift=DOWN * 0.2) for i in (3, 4, 5, 6)], lag_ratio=0.25),
                      run_time=1.6)
            vo.wait_until("Once, a bigger key")
            r6 = rung(5, "4 × FullAccess", BAD_C)
            self.play(Create(r6.line), FadeIn(r6.text), key.animate.move_to(r6.line.get_center()), run_time=0.9)
            vo.wait_until("declined")
            st = strike(r6.text, BAD_C)
            why = serif("declined: would reach\nproduction next door", 20, BAD_C).next_to(r6.text, UP, buff=0.15
                                                                                         ).align_to(r6.text, LEFT)
            self.play(Create(st), key.animate.move_to(r5.line.get_center()), FadeIn(why), run_time=0.9)
            self.play(FadeOut(key), run_time=0.3)
            vo.wait_until("Milestone three is a layer")
            m3 = milestone_chip("M3", filled=True).move_to([(rb.x("11-04") + rb.x("11-12")) / 2, LAYER_Y[2], 0])
            self.play(FadeIn(m3, scale=1.5), run_time=0.5)
            vo.wait_until("as far as we can tell")
            inf3 = evidence_tag("inferred", "deploy runbook written in agent sessions")
            inf3.next_to(VGroup(*c3), DOWN, buff=0.15).align_to(c3[0], LEFT)
            self.play(FadeIn(inf3), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 4 ---------------------------------------------------------------- 11-26: the serving part given back
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(inf3), self.today.animate.set_x(self.rb.x("11-26")),
                      Indicate(rb.flag["11-26"], color=STALE_C, scale_factor=1.6), run_time=0.8)
            gone = [c3[3], c3[4]]
            dashed = VGroup(*[DashedVMobject(c.frame.copy().set_fill(opacity=0), num_dashes=40).set_stroke(STALE_C, 2.5)
                              for c in gone])
            self.play(*[FadeOut(c.frame) for c in gone], FadeIn(dashed),
                      *[c.inner.animate.set_opacity(0.45) for c in gone], run_time=0.8)
            stp = stamp("deleted 11-26", size=24).move_to(VGroup(*gone).get_center())
            self.play(FadeIn(stp, scale=1.6), run_time=0.5)
            # the deleted serving part shows as a dashed red end on layer 3
            cut = DashedLine([rb.x("11-26"), LAYER_Y[2] - LAYER_H / 2, 0], [rb.x("11-26"), LAYER_Y[2] + LAYER_H / 2, 0],
                             color=STALE_C, stroke_width=4)
            self.play(Create(cut), run_time=0.4)
            vo.wait_until("The shelf")
            kept = [c3[2], c3[5], c3[6]]
            self.play(*[c.frame.animate.set_stroke(S.GREY, opacity=0.6).set_fill(S.GREY, 0.05) for c in kept],
                      *[c.inner.animate.set_opacity(0.5) for c in kept], run_time=0.6)
            still = VGroup(coin_tag("still here, ≈ $1–2 / month"), evidence_tag("inferred"), mono("→ E10", 20, S.GREY)
                           ).arrange(RIGHT, buff=0.25)
            still.next_to(VGroup(*c3), DOWN, buff=0.15).align_to(c3[0], LEFT)
            self.play(FadeIn(still, shift=UP * 0.15), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 5 ---------------------------------------------------------------- layer 4, M4: packaging and proof
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(*c3, dashed, stp, still), target_position=L3.rect.get_center(), scale=0.1),
                      self.today.animate.set_x(self.rb.x("11-30")), run_time=1.0)
            L4 = layer_bar(3, "11-19", "4 · Packaging and proof", S.WHITE, CODE_C, 0.25, rb=rb)
            self.play(GrowFromEdge(L4.rect, LEFT), FadeIn(L4.label), Indicate(rb.band["M4"], color=S.WHITE),
                      run_time=1.2)
            c4 = [card(n, None, c) for n, c in
                  [("Compose profiles", CODE_C), ("just up · just demo", CODE_C), ("mock mode", CODE_C),
                   ("the finished page", CODE_C), ("ci.yml", S.WHITE), ("3 test levels", S.WHITE),
                   ("design.md", S.WHITE)]]
            grid(c4, 3)
            vo.wait_until("Compose profiles")
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in c4], lag_ratio=0.35),
                      run_time=vo.until("with no new AWS", minimum=1.0))
            no_aws = VGroup(sans("new AWS in this layer:", 22, S.GREY), mono("none", 22, AWS_C)).arrange(RIGHT, buff=0.2)
            no_aws.next_to(VGroup(*c4), DOWN, buff=0.3).align_to(c4[0], LEFT)
            self.play(FadeIn(no_aws), run_time=0.6)
            m4 = milestone_chip("M4", filled=True).move_to([rb.x("11-25") - 0.2, LAYER_Y[3], 0])
            self.play(FadeIn(m4, scale=1.5), run_time=0.5)
            vo.wait_until("Now look")
            self.play(FadeOut(VGroup(*c4, no_aws), target_position=L4.rect.get_center(), scale=0.1), run_time=0.8)
            term = terminal(["$ git log --format='%h %an %s'   # names mapped",
                             "3fa3d40 Junyi (Conny) compose profiles",
                             "49d9253 Junyi (Conny) retrieve on 127.0.0.1 + health",
                             "cabdaab Junyi (Conny) retrieve: mock mode, no AWS",
                             "efe1057 Junyi (Conny) CI: lint, unit, integration…"],
                            title="git log, 11-23 → 11-26", size=20, colors={0: S.GREY})
            term[2].become(sans("git log, 11-23 → 11-26", 20, S.GREY).move_to(term.bar))
            term.move_to([1.7, 1.75, 0])
            self.play(FadeIn(term, shift=UP * 0.2), run_time=0.8)
            names = VGroup(*[SurroundingRectangle(term.rows[i][7:19], color=CONNY_C, buff=0.04, corner_radius=0.05)
                             for i in range(1, 5)])
            meas = evidence_tag("measured").next_to(term, DOWN, buff=0.15).align_to(term, RIGHT)
            vo.wait_until("You shipped this")
            shipped = serif("you shipped this", 26, CONNY_C).next_to(term, DOWN, buff=0.15).align_to(term, LEFT)
            self.play(LaggedStart(*[Create(n) for n in names], lag_ratio=0.2), FadeIn(meas), FadeIn(shipped),
                      L4.rect.animate.set_stroke(CONNY_C, 3.5), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.1))

        # 6 ---------------------------------------------------------------- the ghost layer 5
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(term, names, meas, shipped)), run_time=0.6)
            xa = rb.x("11-19")
            ghost_r = DashedVMobject(Rectangle(width=X1 + 0.3 - xa, height=LAYER_H, stroke_color=S.GREY, stroke_width=2),
                                     num_dashes=40).move_to([(xa + X1 + 0.3) / 2, LAYER_Y[4], 0])
            ghost_l = serif("5 · M5: the whole app in the cloud, deploy-on-merge", 22, S.GREY).next_to(
                ghost_r, UP, buff=0.12).align_to(ghost_r, RIGHT)
            self.play(Create(ghost_r), FadeIn(ghost_l, shift=UP * 0.1), run_time=1.2)
            chips = see_chips("E5", "E7", "E8", "E10", "E12").move_to([1.7, 2.6, 0])
            note = evidence_tag("notes", "design.md, “M5”").next_to(chips, DOWN, buff=0.3)
            self.play(FadeIn(chips), FadeIn(note), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.1))

        self.play(FadeOut(Group(*self.mobjects)), run_time=1.0)
        self.wait(0.3)

    # ------------------------------------------------------------------ a YELLOW "today" line over the cake
    def today_pos(self, mmdd: str):
        return [self.rb.x(mmdd), (RIB_Y + LAYER_Y[3] + LAYER_H / 2) / 2, 0]

    def today_line(self, mmdd: str) -> VGroup:
        ln = DashedLine([0, RIB_Y, 0], [0, LAYER_Y[3] + LAYER_H / 2 + 0.05, 0], color=QUERY_C, stroke_width=2.5,
                        dash_length=0.08)
        tri = Polygon([0, RIB_Y - 0.02, 0], [-0.1, RIB_Y - 0.2, 0], [0.1, RIB_Y - 0.2, 0], stroke_width=0
                      ).set_fill(QUERY_C, 1)
        g = VGroup(ln, tri)
        g.move_to(self.today_pos(mmdd), coor_mask=np.array([1, 0, 0]))
        self.today = g
        return g
