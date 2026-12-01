"""S09 · One JSON file builds a building: ExpressBuilds (keys).

1. Part 2 title card, the Part 2 tracker (JSON lit), the UTC night ribbon with its cursor on 11-11 23:04. An order
   flies into a three-layer card: Express Mode (the builder) → ECS (the orchestrator) → Fargate (the machine).
2. A GREY "classic ECS by hand" checklist (PURPLE INFERRED: general knowledge, ours never ran it) collapses into the
   single `aws ecs create-express-gateway-service` line.
3. express-service.json, top half (READ IN CODE): each key lights and throws its piece into the row below: name
   plate, three WHITE hats (builder · stage hand · our code, "see E9"), the /health stethoscope, the crate, the PINK
   door 8080.
4. Bottom half: two sticky notes, the padlocked locker piping the secret by reference, the dashed microVM sizing
   itself (footnote: strings, CPU units and MiB), the X86_64 socket, the 1–1 dial; then the born-on diff
   dd459dd 19:37 → c38c449 23:35 (MEASURED, git show).
5. Same crate, two orders: "five images, six deployments" (MEASURED). The send step: the committed file's three
   YELLOW placeholders pass through `sed` into a temporary copy, and one command sends it (README.md:182-191);
   errata chip "the runbook says two placeholders: there are three".
6. What isn't in the file: three empty GREY slots (machine? network? load balancer?) "built by Express"; quick
   check q4 → "Nowhere".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CPU_HISTORY, ERR_C, GUESS_C, HAT_C, JSON_T2C, LAYER_C, NARRATION, OK_C, PORT_C,
                    QUESTION_C, TRACK_P2, answer_card, born_on, chip, crate, door, evidence_tag, hat, inferred,
                    mono, night_ribbon, quick_check, sans, see_chips, serif, socket, strike, svc, terminal,
                    text_panel, tracker)
from careonex_kit import doc_glyph, sticky

SAY = NARRATION["S09"]

TOP_HALF = ['{',
            '  "serviceName": "ac215-retrieve",',
            '  "infrastructureRoleArn": "…/AC215-EcsInfrastructureRoleForExpress",',
            '  "executionRoleArn": "…/AC215-EcsTaskExecutionRole",',
            '  "taskRoleArn": "…/AC215-EcsTaskRole",',
            '  "healthCheckPath": "/health",',
            '  "primaryContainer": {',
            '    "image": "<TEAM_ACCOUNT_ID>.dkr.ecr…/ac215-retrieve:<IMAGE_TAG>",',
            '    "containerPort": 8080,']
BOTTOM_HALF = ['    "environment": [AWS_DEFAULT_REGION=us-east-1, CAREONEX_EMF=1],',
               '    "secrets": [{"name": "CAREONEX_API_KEY",',
               '                 "valueFrom": "<API_KEY_SECRET_ARN>"}]',
               '  },',
               '  "cpu": "4096",',
               '  "memory": "8192",',
               '  "cpuArchitecture": "X86_64",',
               '  "scalingTarget": {"minTaskCount": 1, "maxTaskCount": 1}',
               '}']
SEND_CMDS = ['sed "s/<TEAM_ACCOUNT_ID>/${ACCT}/g; s/<IMAGE_TAG>/${TAG}/g; …" \\',
             '    deploy/retrieve/express-service.json > "$REQ"',
             'aws ecs create-express-gateway-service \\',
             '    --cli-input-json "file://$REQ"']


def retitle(term: VGroup, s: str) -> VGroup:
    t = sans(s, 20, S.GREY)
    if t.width > term.bar.width - 1.2:
        t.scale_to_fit_width(term.bar.width - 1.2)
    t.move_to(term.bar)
    term.submobjects[2] = t
    return term


def layer(name: str, desc: str, width: float = 10.4, dashed: bool = False) -> VGroup:
    """One of the three layers: an ORANGE band with a bold name (fixed column) and a job (one or two lines)."""
    d = serif(desc, 24, S.WHITE)
    r = RoundedRectangle(width=width, height=max(0.95, d.height + 0.35), corner_radius=0.14, stroke_color=AWS_C,
                         stroke_width=2.5)
    r.set_fill(AWS_C, 0.08 if dashed else 0.14)
    frame = DashedVMobject(r, num_dashes=70) if dashed else r
    n = sans(name, 30, AWS_C, weight="BOLD")
    n.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.3)
    d.move_to(r).align_to(r, LEFT).shift(RIGHT * 3.4)
    g = VGroup(frame, n, d)
    if dashed:
        g.add_to_back(r.set_stroke(opacity=0))
    g.frame, g.name, g.desc = r, n, d
    return g


def name_plate(text: str = "ac215-retrieve") -> VGroup:
    t = mono(text, 20, LAYER_C)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.3, corner_radius=0.05, stroke_color=S.WHITE,
                          stroke_width=2).set_fill(S.GREY_DARKER, 1)
    t.move_to(bg)
    screws = VGroup(*[Dot(bg.get_corner(c) + v * 0.08, radius=0.03, color=S.GREY)
                      for c, v in ((UL, DR), (UR, DL), (DL, UR), (DR, UL))])
    return VGroup(bg, t, screws)


def stethoscope(label: str = "/health") -> VGroup:
    """A small stethoscope: a Y of tubes ending in a round chest piece, the path below."""
    ear = VGroup(Line([-0.25, 0.35, 0], [-0.08, 0.0, 0]), Line([0.25, 0.35, 0], [0.08, 0.0, 0])).set_stroke(PORT_C, 3)
    tube = CubicBezier([0, 0, 0], [0, -0.35, 0], [0.45, -0.1, 0], [0.45, -0.3, 0]).set_stroke(PORT_C, 3)
    piece = Circle(radius=0.12, stroke_color=PORT_C, stroke_width=3).set_fill(PORT_C, 0.3).move_to([0.45, -0.42, 0])
    icon = VGroup(ear, tube, piece)
    lab = mono(label, 20, PORT_C).next_to(icon, DOWN, buff=0.08)
    return VGroup(icon, lab)


def locker() -> VGroup:
    """A padlocked locker (Secrets Manager) with a pipe into a BLUE box: the secret by reference."""
    body = RoundedRectangle(width=0.9, height=1.0, corner_radius=0.06, stroke_color=AWS_C, stroke_width=2.5
                            ).set_fill(AWS_C, 0.1)
    shackle = Arc(radius=0.13, start_angle=0, angle=PI, stroke_color=S.WHITE, stroke_width=3)
    lock = RoundedRectangle(width=0.32, height=0.24, corner_radius=0.04, stroke_color=S.WHITE, stroke_width=2
                            ).set_fill(S.WHITE, 0.3).move_to(body)
    shackle.next_to(lock, UP, buff=0)
    box = svc("retrieve", None, width=2.4).next_to(body, RIGHT, buff=0.7)
    pipe = Line(body.get_right(), box.get_left(), stroke_color=AWS_C, stroke_width=6, stroke_opacity=0.6)
    g = VGroup(body, shackle, lock, pipe, box)
    g.pipe, g.box = pipe, box
    return g


def dial(text: str = "1 – 1") -> VGroup:
    arc = Arc(radius=0.45, start_angle=PI * 0.1, angle=PI * 0.8, stroke_color=AWS_C, stroke_width=4)
    needle = Line([0, 0, 0], [0, 0.42, 0], stroke_color=S.WHITE, stroke_width=3)
    hub = Dot([0, 0, 0], radius=0.05, color=S.WHITE)
    lab = mono(text, 20, AWS_C).next_to(hub, DOWN, buff=0.12)
    return VGroup(arc, needle, hub, lab)


def slot(label: str) -> VGroup:
    r = RoundedRectangle(width=3.2, height=0.95, corner_radius=0.12)
    d = DashedVMobject(r, num_dashes=50).set_stroke(S.GREY, 2)
    t = VGroup(serif(label, 26, S.GREY), sans("built by Express", 20, AWS_C)).arrange(DOWN, buff=0.06).move_to(r)
    return VGroup(r.set_stroke(opacity=0), d, t)


class ExpressJson(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- Part 2, the night, three layers
        with self.voiceover(SAY[0]) as vo:
            pt = VGroup(sans("PART 2", 28, S.PINK), serif("One call builds a building", 48)).arrange(DOWN, buff=0.25)
            self.play(FadeIn(pt, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("Just after eleven")
            trk = tracker(TRACK_P2, "JSON")
            rib = night_ribbon(y=-2.75, size=20)
            cur = rib.dot("23:04", "23:04 UTC")
            self.play(FadeOut(pt), FadeIn(trk), Create(rib), run_time=0.9)
            self.play(FadeIn(cur, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("one call to AWS filed the order")
            layers = VGroup(layer("Express Mode", "the builder: one call that also puts up\nthe receptionist, address, alarm and diary"),
                            layer("ECS", "the orchestrator: task definition, service,\nthe keep-1-running loop"),
                            layer("Fargate", "the rented machine the task runs on", dashed=True)
                            ).arrange(DOWN, buff=0.35).move_to([0.6, 0.55, 0])
            downs = VGroup(*[Arrow(a.frame.get_bottom(), b.frame.get_top(), buff=0.03, color=AWS_C, stroke_width=3,
                                   max_tip_length_to_length_ratio=0.5) for a, b in zip(layers, layers[1:])])
            order = doc_glyph(QUESTION_C, width=0.55, height=0.72).move_to(cur[0].get_center() + UP * 0.6)
            ol = sans("the order", 20, QUESTION_C).next_to(order, RIGHT, buff=0.12)
            self.play(FadeIn(order), FadeIn(ol), run_time=0.4)
            vo.wait_until("Three layers answered it")
            self.play(FadeOut(ol), order.animate.move_to(layers[0].frame.get_left() + LEFT * 0.6), run_time=0.8)
            vo.wait_until("Express Mode is the builder")
            self.play(FadeIn(layers[0], shift=DOWN * 0.15), run_time=0.6)
            vo.wait_until("ECS is the orchestrator")
            self.play(GrowArrow(downs[0]), FadeIn(layers[1], shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("And Fargate is the rented machine")
            self.play(GrowArrow(downs[1]), FadeIn(layers[2], shift=DOWN * 0.15), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the classic, by hand → one command
        with self.voiceover(SAY[1]) as vo:
            mini = VGroup(*[chip(n, AWS_C, size=24, mono_font=False, fill=0.14) for n in ("Express Mode", "ECS", "Fargate")]
                          ).arrange(DOWN, buff=0.35).move_to([-4.6, 0.9, 0])
            mdowns = VGroup(*[Arrow(a.get_bottom(), b.get_top(), buff=0.04, color=AWS_C, stroke_width=3,
                                    max_tip_length_to_length_ratio=0.5) for a, b in zip(mini, mini[1:])])
            self.play(FadeOut(rib), FadeOut(cur), FadeOut(order), FadeOut(downs),
                      *[ReplacementTransform(l, m) for l, m in zip(layers, mini)], run_time=0.9)
            self.play(*[GrowArrow(a) for a in mdowns], run_time=0.4)
            stack = VGroup(mini, mdowns)
            head = VGroup(sans("CLASSIC ECS, BY HAND", 22, S.GREY), inferred("general knowledge; ours never ran it")
                          ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            items = ["register a task definition", "create a load balancer", "a listener", "a target group",
                     "security groups", "the service", "the autoscaling"]
            rows = VGroup(*[VGroup(Square(0.24, stroke_color=S.GREY, stroke_width=2), serif(t, 24, S.GREY)
                                   ).arrange(RIGHT, buff=0.18) for t in items]).arrange(DOWN, buff=0.12,
                                                                                         aligned_edge=LEFT)
            col = VGroup(head, rows).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([2.2, 0.8, 0])
            if col.get_right()[0] > 6.4:
                col.shift(LEFT * (col.get_right()[0] - 6.4))
            self.play(FadeIn(head), run_time=0.5)
            anchors = ["register a task definition", "create a load balancer", "a listener", "a target group",
                       "security groups", "the service", "and the autoscaling"]
            for row, a in zip(rows, anchors):
                vo.wait_until(a)
                self.play(FadeIn(row, shift=LEFT * 0.15), run_time=0.35)
            vo.wait_until("Express folds all of that")
            cmd = mono("aws ecs create-express-gateway-service", 26, AWS_C)
            cbg = RoundedRectangle(width=cmd.width + 0.5, height=cmd.height + 0.4, corner_radius=0.12,
                                   stroke_color=AWS_C, stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
            one = VGroup(cbg, cmd.move_to(cbg)).move_to([0, -2.6, 0])
            self.play(ReplacementTransform(rows.copy(), one), rows.animate.set_opacity(0.25), run_time=1.2)
            oc = sans("one command", 22, AWS_C).next_to(one, UP, buff=0.12)
            self.play(FadeIn(oc), Indicate(mini[0], color=AWS_C, scale_factor=1.1), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the order, top half
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(stack, head, rows, one, oc)), run_time=0.6)
            title = VGroup(mono("deploy/retrieve/express-service.json", 20, S.WHITE),
                           sans("· 34 lines, condensed", 20, S.GREY), evidence_tag("code")).arrange(RIGHT, buff=0.2)
            title.move_to([0, 3.0, 0])
            arnnote = VGroup(sans("role ARNs:", 20, S.GREY), mono("arn:aws:iam::<TEAM_ACCOUNT_ID>:role/…", 20, S.GREY,
                                                                 t2c={"<TEAM_ACCOUNT_ID>": QUESTION_C})
                             ).arrange(RIGHT, buff=0.15)
            top = text_panel(TOP_HALF, size=20, t2c=JSON_T2C)
            if top.width > 12.6:
                top.scale_to_fit_width(12.6)
            top.next_to(title, DOWN, buff=0.15)
            arnnote.next_to(top, DOWN, buff=0.08).align_to(top, RIGHT)
            self.play(FadeIn(title), FadeIn(top.bg), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r) for r in top.rows], lag_ratio=0.1), run_time=1.4)
            y_row = -2.55
            hl = None

            def light(i: int, color: str = QUESTION_C):
                nonlocal hl
                r = top.rows[i]
                bar = RoundedRectangle(width=r.width + 0.12, height=r.height + 0.12, corner_radius=0.05,
                                       stroke_width=0).set_fill(color, 0.22).move_to(r)
                if hl is None:
                    self.play(FadeIn(bar), run_time=0.3)
                else:
                    self.play(ReplacementTransform(hl, bar), run_time=0.35)
                hl = bar
                return r

            vo.wait_until("A name")
            r = light(1)
            plate = name_plate().move_to([-5.3, y_row, 0])
            self.play(TransformFromCopy(r, plate), run_time=0.8)
            vo.wait_until("Three hats")
            self.play(FadeIn(arnnote), run_time=0.4)
            hats = VGroup(*[hat(lab, size=0.7, label_size=20) for lab in ("builder", "stage hand", "our code")]
                          ).arrange(RIGHT, buff=0.25).move_to([-1.4, y_row, 0])
            e9 = see_chips("E9").next_to(hats, UP, buff=0.12)
            vo.wait_until("one for the builder")
            r = light(2, HAT_C)
            self.play(TransformFromCopy(r, hats[0]), run_time=0.7)
            vo.wait_until("one for the stage hand")
            r = light(3, HAT_C)
            self.play(TransformFromCopy(r, hats[1]), run_time=0.7)
            vo.wait_until("and one for our own code")
            r = light(4, HAT_C)
            self.play(TransformFromCopy(r, hats[2]), FadeIn(e9), run_time=0.7)
            vo.wait_until("Where the receptionist should knock")
            r = light(5, PORT_C)
            st = stethoscope().move_to([1.95, y_row, 0])
            self.play(TransformFromCopy(r, st), run_time=0.8)
            vo.wait_until("Which box to take")
            r = light(7, LAYER_C)
            cr = crate("image", width=1.4, height=0.7, size=20).move_to([3.6, y_row, 0])
            self.play(TransformFromCopy(r, cr), run_time=0.8)
            vo.wait_until("And which door")
            r = light(8, PORT_C)
            dr = door("8080").move_to([5.3, y_row, 0])
            self.play(TransformFromCopy(r, dr), run_time=0.8)
            self.play(Indicate(dr, color=PORT_C, scale_factor=1.15), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(hl, top, arnnote, plate, hats, e9, st, cr, dr)), run_time=0.5)

        # 4 ---------------------------------------------------------------- the order, bottom half
        with self.voiceover(SAY[3]) as vo:
            bot = text_panel(BOTTOM_HALF, size=20, t2c=JSON_T2C).next_to(title, DOWN, buff=0.15)
            self.play(FadeIn(bot.bg), LaggedStart(*[FadeIn(r) for r in bot.rows], lag_ratio=0.08), run_time=1.0)
            y_row = -2.4
            hl = None

            def light(i, color: str = QUESTION_C, upto: int | None = None):
                nonlocal hl
                rr = VGroup(*bot.rows[i:(upto or i) + 1])
                bar = RoundedRectangle(width=rr.width + 0.12, height=rr.height + 0.12, corner_radius=0.05,
                                       stroke_width=0).set_fill(color, 0.22).move_to(rr)
                if hl is None:
                    self.play(FadeIn(bar), run_time=0.3)
                else:
                    self.play(ReplacementTransform(hl, bar), run_time=0.35)
                hl = bar
                return rr

            vo.wait_until("Two settings")
            r = light(0)
            n1 = sticky("AWS_DEFAULT_REGION", "us-east-1")
            n2 = sticky("CAREONEX_EMF", "1")
            notes = VGroup(n1, n2).arrange(RIGHT, buff=0.25).move_to([-3.6, y_row + 0.15, 0])
            self.play(TransformFromCopy(r, notes), run_time=0.8)
            vo.wait_until("which prints one metric line")
            emf = serif("one metric line per lookup", 22, QUESTION_C).next_to(notes, DOWN, buff=0.12)
            emf.align_to(n2, RIGHT)
            self.play(FadeIn(emf), run_time=0.5)
            vo.wait_until("One secret")
            r = light(1, AWS_C, 2)
            lk = locker().move_to([2.8, y_row + 0.1, 0])
            pipe_path = Line(lk.pipe.get_start(), lk.pipe.get_end())
            self.play(TransformFromCopy(r, lk), run_time=0.8)
            ref = serif("by reference only", 22, AWS_C).next_to(lk, DOWN, buff=0.1)
            vo.wait_until("by reference only")
            pulse = Dot(radius=0.08, color=QUESTION_C).move_to(pipe_path.get_start())
            self.play(FadeIn(ref), MoveAlongPath(pulse, pipe_path), run_time=0.8)
            self.remove(pulse)
            vo.wait_until("the key itself is never in this file")
            self.play(Indicate(bot.rows[2], color=QUESTION_C, scale_factor=1.04), run_time=0.7)
            vo.wait_until("The size of the rented machine")
            self.play(FadeOut(VGroup(notes, emf, lk, ref)), run_time=0.4)
            r = light(4, AWS_C, 5)
            small = RoundedRectangle(width=1.4, height=0.8, corner_radius=0.1).move_to([-4.3, y_row, 0])
            big = RoundedRectangle(width=2.8, height=1.3, corner_radius=0.12).move_to([-4.3, y_row, 0])
            vm = DashedVMobject(small, num_dashes=30).set_stroke(AWS_C, 3)
            vml = sans("the rented machine", 20, AWS_C).next_to(big, UP, buff=0.06)
            self.play(Create(vm), FadeIn(vml), run_time=0.5)
            vo.wait_until("four vee CPUs")
            size_l = mono("4 vCPU · 8 GB", 20, S.WHITE).move_to(big)
            self.play(Transform(vm, DashedVMobject(big, num_dashes=46).set_stroke(AWS_C, 3)), FadeIn(size_l), run_time=0.9)
            fn = serif("strings: CPU units (1024 = 1 vCPU) and MiB", 20, S.GREY).next_to(big, DOWN, buff=0.1)
            fn.align_to(big, LEFT)
            self.play(FadeIn(fn), run_time=0.4)
            vo.wait_until("The chip family")
            r = light(6, AWS_C)
            sk = socket("X86_64", AWS_C).move_to([0.6, y_row + 0.1, 0])
            self.play(TransformFromCopy(r, sk), run_time=0.7)
            vo.wait_until("And scaling")
            r = light(7, AWS_C)
            dl = dial("min 1 · max 1").move_to([3.6, y_row + 0.1, 0])
            self.play(TransformFromCopy(r, dl), run_time=0.7)
            vo.wait_until("exactly one copy")
            self.play(Rotate(dl[1], angle=-0.3, about_point=dl[2].get_center()), run_time=0.4)
            self.play(Rotate(dl[1], angle=0.3, about_point=dl[2].get_center()), run_time=0.4)
            vo.wait_until("The size has a history")
            self.play(FadeOut(VGroup(sk, dl)), hl.animate.become(
                RoundedRectangle(width=VGroup(*bot.rows[4:6]).width + 0.12, height=VGroup(*bot.rows[4:6]).height + 0.12,
                                 corner_radius=0.05, stroke_width=0).set_fill(AWS_C, 0.22).move_to(VGroup(*bot.rows[4:6]))),
                run_time=0.5)
            d1 = VGroup(mono(CPU_HISTORY[0][0], 20, ERR_C), chip("dd459dd · 19:37", S.WHITE, size=20, fill=0.08)
                        ).arrange(RIGHT, buff=0.25)
            d2 = VGroup(mono(CPU_HISTORY[1][0], 20, OK_C), chip("c38c449 · 23:35", S.WHITE, size=20, fill=0.08)
                        ).arrange(RIGHT, buff=0.25)
            meas = evidence_tag("measured", "git show · UTC, 11-11")
            dg = VGroup(meas, d1, d2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            dg.move_to([6.4 - dg.width / 2, y_row - 0.05, 0])
            vo.wait_until("The file was born asking")
            self.play(FadeIn(meas), FadeIn(d1, shift=RIGHT * 0.2), run_time=0.6)
            small_l = mono("2 vCPU · 4 GB", 20, S.WHITE).move_to(small)
            self.play(Transform(vm, DashedVMobject(small, num_dashes=30).set_stroke(AWS_C, 3)),
                      Transform(size_l, small_l), run_time=0.6)
            vo.wait_until("and changed to four and eight")
            self.play(FadeIn(d2, shift=RIGHT * 0.2), run_time=0.6)
            self.play(Transform(vm, DashedVMobject(big, num_dashes=46).set_stroke(AWS_C, 3)),
                      Transform(size_l, mono("4 vCPU · 8 GB", 20, S.WHITE).move_to(big)), run_time=0.7)
            vo.wait_until("Scene eleven shows why")
            s11 = chip("why: scene 11", S.GREY, size=20, mono_font=False, fill=0.05).next_to(meas, RIGHT, buff=0.3)
            self.play(FadeIn(s11), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- deployments vs images; the send step
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(hl, bot, title, vm, vml, size_l, fn, dg, s11)), run_time=0.6)
            box = crate("ac215-retrieve:local-marco1-dd459dd", width=6.3, height=0.9, size=20).move_to([-3.2, 0.9, 0])
            o1 = VGroup(doc_glyph(QUESTION_C, 0.5, 0.66), VGroup(serif("order · 23:04", 22),
                                                                mono("2 vCPU · 4 GB", 20, S.GREY)
                                                                ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
                        ).arrange(RIGHT, buff=0.2).move_to([3.4, 1.6, 0])
            o2 = VGroup(doc_glyph(QUESTION_C, 0.5, 0.66), VGroup(serif("order · 23:23 resize", 22),
                                                                mono("4 vCPU · 8 GB", 20, S.WHITE)
                                                                ).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
                        ).arrange(RIGHT, buff=0.2).move_to([3.4, 0.1, 0])
            a1 = Arrow(o1.get_left(), box.get_right() + UP * 0.2, buff=0.15, color=S.GREY, stroke_width=3)
            a2 = Arrow(o2.get_left(), box.get_right() + DOWN * 0.2, buff=0.15, color=S.GREY, stroke_width=3)
            self.play(FadeIn(box), FadeIn(o1), GrowArrow(a1), run_time=0.8)
            vo.wait_until("with the same box")
            self.play(FadeIn(o2, shift=DOWN * 0.2), GrowArrow(a2), run_time=0.8)
            same = serif("same box, new order", 24, S.WHITE).next_to(box, DOWN, buff=0.2)
            self.play(FadeIn(same), run_time=0.4)
            vo.wait_until("that night saw five images")
            tally = VGroup(chip("5 images", LAYER_C, size=24, mono_font=False, fill=0.12),
                           chip("6 deployments", AWS_C, size=24, mono_font=False, fill=0.12),
                           evidence_tag("measured")).arrange(RIGHT, buff=0.3).move_to([0, -1.4, 0])
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in tally], lag_ratio=0.3), run_time=1.0)
            vo.wait_until("The committed file keeps placeholders")
            self.play(FadeOut(VGroup(box, o1, o2, a1, a2, same, tally)), run_time=0.5)
            f1 = VGroup(doc_glyph(S.WHITE, 0.6, 0.8), mono("express-service.json", 20, S.WHITE))
            f1[1].next_to(f1[0], DOWN, buff=0.1)
            f1.move_to([-4.6, 0.25, 0])
            ph = VGroup(*[tag for tag in (chip("<TEAM_ACCOUNT_ID>", QUESTION_C, size=20, fill=0.1),
                                          chip("<IMAGE_TAG>", QUESTION_C, size=20, fill=0.1),
                                          chip("<API_KEY_SECRET_ARN>", QUESTION_C, size=20, fill=0.1))]
                        ).arrange(DOWN, buff=0.1).next_to(f1, DOWN, buff=0.2)
            cm = sans("committed", 20, S.GREY).next_to(f1[0], LEFT, buff=0.15)
            self.play(FadeIn(f1), FadeIn(cm), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(p) for p in ph], lag_ratio=0.3), run_time=0.9)
            err = chip("errata: the runbook says two placeholders; there are three", ERR_C, size=20, mono_font=False,
                       fill=0.06).move_to([0, -3.2, 0])
            self.play(FadeIn(err), run_time=0.4)
            vo.wait_until("At deploy time")
            term = retitle(terminal(SEND_CMDS, title="", size=20), "deploy/retrieve/README.md:182-191")
            if term.width > 12.4:
                term.scale_to_fit_width(12.4)
            term.next_to(trk, DOWN, buff=0.12)
            sedb = chip("sed", S.WHITE, size=24, fill=0.1).move_to([-0.9, 0.4, 0])
            f2 = VGroup(doc_glyph(OK_C, 0.6, 0.8), mono('"$REQ"  (temporary)', 20, OK_C))
            f2[1].next_to(f2[0], DOWN, buff=0.1)
            f2.move_to([2.3, 0.25, 0])
            ar1 = Arrow(f1[0].get_right(), sedb.get_left(), buff=0.15, color=S.GREY, stroke_width=3)
            ar2 = Arrow(sedb.get_right(), f2[0].get_left(), buff=0.15, color=S.GREY, stroke_width=3)
            self.play(FadeIn(term.bar), FadeIn(term[1]), FadeIn(term[2]), FadeIn(term.body.bg), run_time=0.4)
            self.play(FadeIn(term.rows[0]), FadeIn(term.rows[1]), FadeIn(sedb), GrowArrow(ar1), GrowArrow(ar2),
                      run_time=0.6)
            filled = VGroup(*[chip(v, OK_C, size=20, fill=0.1) for v in ("$ACCT", "$TAG", "secret ARN")]
                            ).arrange(DOWN, buff=0.1).next_to(f2, DOWN, buff=0.2)
            self.play(LaggedStart(*[TransformFromCopy(p, q) for p, q in zip(ph, filled)], lag_ratio=0.25),
                      FadeIn(f2), run_time=1.3)
            note = serif("the committed file keeps the placeholders;\nsed fills a temporary copy", 22, QUESTION_C)
            note.move_to([-0.5, -2.45, 0])
            vo.wait_until("and one command sends it")
            ecs = VGroup(RoundedRectangle(width=1.6, height=0.9, corner_radius=0.12, stroke_color=AWS_C,
                                          stroke_width=2.5).set_fill(AWS_C, 0.12), sans("AWS · ECS", 20, AWS_C))
            ecs[1].move_to(ecs[0])
            ecs.move_to([5.4, 0.4, 0])
            ar3 = Arrow(f2[0].get_right(), ecs.get_left(), buff=0.15, color=AWS_C, stroke_width=3)
            self.play(FadeIn(term.rows[2]), FadeIn(term.rows[3]), FadeIn(ecs), GrowArrow(ar3), run_time=0.6)
            pk = f2[0].copy()
            self.play(pk.animate.scale(0.6).move_to(ecs), run_time=0.8)
            self.play(FadeOut(pk), Indicate(ecs, color=AWS_C), FadeIn(note), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects if m is not trk], run_time=0.6)

        # 6 ---------------------------------------------------------------- what isn't in the file; quick check q4
        with self.voiceover(SAY[5]) as vo:
            fx = VGroup(doc_glyph(S.WHITE, 1.4, 1.8, lines=7), mono("express-service.json", 22, S.WHITE))
            fx[1].next_to(fx[0], DOWN, buff=0.12)
            fx.move_to([-3.8, 0.0, 0])
            self.play(FadeIn(fx), run_time=0.5)
            slots = VGroup(*[slot(t) for t in ("machine?", "network?", "load balancer?")]).arrange(DOWN, buff=0.3)
            slots.move_to([3.2, 0.0, 0])
            vo.wait_until("no machine")
            for s, a in zip(slots, ("no machine", "no network", "no load balancer")):
                vo.wait_until(a)
                self.play(FadeIn(s, shift=LEFT * 0.2), run_time=0.4)
            vo.wait_until("Those are what Express builds")
            br = Brace(slots, LEFT, color=AWS_C)
            self.play(GrowFromCenter(br), LaggedStart(*[Indicate(s[2][1], color=AWS_C) for s in slots], lag_ratio=0.2),
                      run_time=0.9)
            vo.wait_until("Quick check")
            self.play(FadeOut(VGroup(slots, br)), fx.animate.move_to([-4.0, -0.6, 0]), run_time=0.5)
            qc = quick_check("Where in this file is the word 'Fargate'?", width=8.5).move_to([0, 2.3, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.5)
            # a magnifier sweeps the file and finds nothing
            lens = VGroup(Circle(radius=0.35, stroke_color=QUESTION_C, stroke_width=4),
                          Line([0.25, -0.25, 0], [0.55, -0.55, 0], color=QUESTION_C, stroke_width=6))
            lens.move_to(fx[0].get_corner(UL) + RIGHT * 0.3 + DOWN * 0.3)
            self.play(FadeIn(lens), run_time=0.3)
            self.play(lens.animate.move_to(fx[0].get_corner(DR) + LEFT * 0.3 + UP * 0.3), run_time=1.2)
            vo.wait_until("Nowhere")
            ans = answer_card("Nowhere. Express always runs on Fargate;\nyou give CPU, memory and architecture.",
                              width=8.5).move_to(qc)
            self.play(FadeOut(qc), FadeIn(ans), FadeOut(lens), run_time=0.5)
            zero = sans("0 matches", 24, ERR_C).next_to(fx, RIGHT, buff=0.4).shift(UP * 0.6)
            self.play(FadeIn(zero), run_time=0.4)
            vo.wait_until("You only say CPU")
            keys = VGroup(*[mono(t, 22, AWS_C) for t in ('"cpu": "4096"', '"memory": "8192"',
                                                          '"cpuArchitecture": "X86_64"')]
                          ).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(zero, DOWN, buff=0.35).align_to(zero, LEFT)
            self.play(LaggedStart(*[FadeIn(k, shift=RIGHT * 0.2) for k in keys], lag_ratio=0.3), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
