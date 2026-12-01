"""S08 · The TF drill II: cloud, CI, and "explain this file" (cards 6-10, two ponders, the routine).

0. Card 6 (reality bands) + 14 check lights.  1-2. Ponder P3, then Nova's taxi meter vs two cheap searches.
3-4. Card 7 (the deleted M3 service) + four cloud words.  5-6. Card 8 (Rosetta stone) + desired count, rolling
deploy, control plane.  7. Card 9 (nine coverage files -> one table) + the highlighter.  8-9. Card 10 (no push)
+ OIDC.  10. The 2 x 5 answer sheet.  11-12. Ponder P4, then `!reset []`.  13-16. Explain this file: four steps on
corpus.py, then the 20-second summary.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene  # noqa: F401

from common import ponder_drain, ponder_show  # noqa: E402
from common import (AMBER_C, AWS_C, CODE_C, MONEY_C, NARRATION, OK_C, ROUTE_C, aws, clear, container, ep_chip,
                    faked, mark_bad, mark_ok, mono, sans, serif, source_tag, stamp, text_panel, token)
from s07_tf_drill_1 import LiveRing, DrillScene, box, coin, drill_card, push_header

SAY = NARRATION["S08"]

SHEET = [
    ("What runs on\njust demo?", "retrieve + web,\nmock, no AWS", "E6"),
    ("Where is the\nvoice agent?", "a Python library\ninside web", "E3"),
    ("How does the\npage talk to it?", "WebSocket\n/ws/voice;\nPOST /api/ask", "E3"),
    ("How does it\nget facts?", "tool → retrieve\n10 candidates → 5", "E4"),
    ("Why can't\nstrangers use it?", "127.0.0.1 only\nOrigin check: 403\nM3: x-api-key", "E1 E9"),
    ("What does\nCI prove?", "our paths work,\nAWS faked;\nnot AI quality", "E11"),
    ("Where is your\ncloud\ndeployment?", "M3: ECS Express\n≈ $6/day\ndeleted 11-26", "E8"),
    ("Why no\nKubernetes?", "one stateless\nservice; no EKS\npermissions", "E8"),
    ("Is coverage\n100 %?", "no: floor 50 %;\nwe are at\n66–100 %", "E11"),
    ("Is there CD?", "no: needs an\nIAM change → M5", "E11 E12"),
]


def ipanel(lines, size=22, colors=None):
    """text_panel that keeps indentation (Text drops leading spaces): rows are shifted by their indent."""
    stripped = [ln.lstrip(" ") for ln in lines]
    cw = mono("M" * 10, size).width / 10
    width = max(len(ln) for ln in lines) * cw + 0.6
    g = text_panel(stripped, size=size, colors=colors, width=width)
    for row, ln in zip(g.rows, lines):
        row.shift(RIGHT * (len(ln) - len(ln.lstrip(" "))) * cw)
    return g


def counter_text(s, color=MONEY_C):
    return mono(s, 24, color)


class TFDrillTwo(DrillScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- card 6
        c6 = drill_card(6, "What does CI prove?",
                        ["our code paths work together, AWS faked everywhere",
                         "lint · 9 unit suites + coverage · real HTTP between services",
                         "8 images build · a real Chromium drives the mock app",
                         "NOT proven: Nova hears, Bedrock ranks well"], "E11", ".github/workflows/ci.yml",
                        line_size=22)
        c6.answer[3].set_color(AWS_C)
        with self.voiceover(SAY[0]) as vo:
            self.show_card(c6)
            vo.wait_until("That our code")
            self.write_line(c6, 0, 0.7)
            # thumbnail: reality bands, 4 levels x 8 hops; Nova (3) and Bedrock/S3 (6) dashed everywhere
            levels = ["unit", "integ.", "system", "demo"]
            real = [{5}, {2, 4, 5}, {1, 2, 4, 5, 7}, {1, 2, 4, 5, 7}]
            rows = VGroup()
            for lv, rs in zip(levels, real):
                cells = VGroup()
                for h in range(8):
                    r = Rectangle(width=0.34, height=0.28, stroke_width=2,
                                  stroke_color=CODE_C if h in rs else (AWS_C if h in (3, 6) else S.GREY))
                    if h in rs:
                        r.set_fill(CODE_C, 0.5)
                        cells.add(r)
                    else:
                        cells.add(DashedVMobject(r, num_dashes=10))
                cells.arrange(RIGHT, buff=0.06)
                rows.add(VGroup(sans(lv, 20, S.GREY), cells).arrange(RIGHT, buff=0.15))
            for r in rows:
                r[1].shift(RIGHT * (rows[0][1].get_left()[0] - r[1].get_left()[0] + 0) * 0)
            rows.arrange(DOWN, buff=0.14, aligned_edge=RIGHT).move_to(c6.thumb + DOWN * 0.05)
            hop = VGroup(sans("Nova", 20, AWS_C).next_to(rows[0][1][3], UP, buff=0.12),
                         sans("Bedrock", 20, AWS_C).next_to(rows[0][1][6], UP, buff=0.12))
            vo.wait_until("lint, unit")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.2), run_time=1.0)
            self.write_line(c6, 1, 0.8)
            vo.wait_until("eight images")
            self.write_line(c6, 2, 0.8)
            vo.wait_until("It does not prove")
            self.play(FadeIn(hop), run_time=0.3)
            self.write_line(c6, 3, 0.7)
            cols = VGroup(*[SurroundingRectangle(VGroup(*[r[1][h] for r in rows]), color=AWS_C, buff=0.04,
                                                 stroke_width=2) for h in (3, 6)])
            self.play(Create(cols), run_time=0.5)
            self.foot(c6)
            vo.wait_until("Each of the fourteen")
            hdr = push_header()
            groups = [("lint", 1), ("unit", 9), ("coverage", 1), ("integration", 1), ("build", 1), ("system", 1)]
            lights = VGroup()
            glabs = VGroup()
            gx = VGroup()
            for name, k in groups:
                g = VGroup(*[Circle(radius=0.17, stroke_color=S.GREY, stroke_width=2) for _ in range(k)])
                g.arrange(RIGHT, buff=0.08)
                lab = sans(name, 20, S.GREY)
                gx.add(VGroup(g, lab.next_to(g, DOWN, buff=0.15)))
                lights.add(*g)
            gx.arrange(RIGHT, buff=0.35).move_to([0, -1.3, 0])
            eq = serif("14 checks = 1 + 9 + 1 + 1 + 1 + 1", 26).move_to([0, -2.4, 0])
            cr = serif("check run = one green-or-red light per job, on the commit", 22, S.GREY).next_to(eq, DOWN, buff=0.15)
            self.play(FadeIn(hdr), FadeIn(gx), run_time=0.5)
            self.play(LaggedStart(*[l.animate.set_fill(OK_C, 0.9).set_stroke(OK_C) for l in lights], lag_ratio=0.12),
                      Write(eq), run_time=1.6)
            self.play(FadeIn(cr), run_time=0.4)
            self.hold(vo)
        c6.ring.stop()
        clear(self)

        # 1 ---------------------------------------------------------------- ponder P3
        with self.voiceover(SAY[1]) as vo:
            card = ponder_show(self, "With just up: which AWS services does one\nspoken question touch? "
                                     "Which bills per second?")
            self.hold(vo, 0.0)
        ponder_drain(self, card, 8)
        self.play(FadeOut(card), run_time=0.5)

        # 2 ---------------------------------------------------------------- the answer: taxi meter vs searches
        with self.voiceover(SAY[2]) as vo:
            nova = aws("AWS", "Nova Sonic", "the voice", width=3.8).move_to([-3.3, 1.6, 0])
            kb = aws("AWS", "Bedrock Knowledge Base", "the lookup", width=5.4).move_to([3.3, 1.6, 0])
            self.play(FadeIn(nova, shift=DOWN * 0.2), run_time=0.5)
            vo.wait_until("and the Bedrock")
            self.play(FadeIn(kb, shift=DOWN * 0.2), run_time=0.5)
            c_a, c_b = coin(), coin()
            cc = VGroup(c_a, c_b).arrange(RIGHT, buff=0.12).next_to(kb, DOWN, buff=0.35)
            kb_t = serif("2 searches · a fraction of a cent", 24, MONEY_C).next_to(cc, DOWN, buff=0.15)
            self.play(FadeIn(cc, scale=1.4), FadeIn(kb_t), run_time=0.6)
            vo.wait_until("Nova bills")
            meter = RoundedRectangle(width=2.6, height=0.9, corner_radius=0.1, stroke_color=MONEY_C,
                                     stroke_width=3).next_to(nova, DOWN, buff=0.35)
            secs = ValueTracker(0)
            num = counter_text("0:00").move_to(meter)
            num.add_updater(lambda m: m.become(counter_text(
                f"{int(secs.get_value()) // 60}:{int(secs.get_value()) % 60:02d}").move_to(meter)))
            m_t = serif("bills by audio, silence included", 24, MONEY_C).next_to(meter, DOWN, buff=0.15)
            taxi = sans("TAXI METER", 20, MONEY_C).next_to(meter, UP, buff=0.08)
            self.add(meter, num)
            self.play(FadeIn(meter), FadeIn(taxi), FadeIn(m_t), run_time=0.4)
            # sound bars: speech then silence; the meter keeps going through both
            bars = VGroup(*[Rectangle(width=0.08, height=h, stroke_width=0).set_fill(S.WHITE, 0.8)
                            for h in (0.3, 0.6, 0.4, 0.7, 0.2, 0.05, 0.05, 0.05, 0.05, 0.05)]).arrange(RIGHT, buff=0.06)
            bars.next_to(meter, LEFT, buff=0.3)
            self.play(FadeIn(bars), secs.animate.set_value(37), run_time=max(1.0, vo.until("And just demo") - 0.2),
                      rate_func=linear)
            num.clear_updaters()
            vo.wait_until("And just demo")
            demo = serif("just demo touches none of them", 28, S.GREY).move_to([0, -2.6, 0])
            self.play(Write(demo), run_time=0.7)
            self.play(nova.animate.set_opacity(0.35), kb.animate.set_opacity(0.35), run_time=0.5)
            self.hold(vo)
        clear(self)

        # 3 ---------------------------------------------------------------- card 7
        c7 = drill_card(7, "Where is your cloud deployment?",
                        ["M3: retrieve on ECS Express Mode",
                         "1 Fargate task · 4 vCPU / 8 GB · load balancer + HTTPS",
                         "image in ECR, model baked in",
                         "≈ $6 a day · deleted 11-26 · M5 recreates it"], "E8", "deploy/retrieve/README.md",
                        star=True, line_size=22)
        with self.voiceover(SAY[3]) as vo:
            self.show_card(c7)
            svc = aws("ECS EXPRESS", "retrieve", "1 Fargate task", width=2.6).move_to(c7.thumb + LEFT * 0.7 + UP * 0.2)
            vo.wait_until("In Milestone 3")
            self.play(FadeIn(svc, shift=DOWN * 0.2), run_time=0.5)
            self.write_line(c7, 0, 0.6)
            vo.wait_until("one Fargate task")
            self.write_line(c7, 1, 0.9)
            url = mono("https://…", 20, ROUTE_C).next_to(svc, DOWN, buff=0.2)
            self.play(FadeIn(url), run_time=0.3)
            vo.wait_until("and its image")
            self.write_line(c7, 2, 0.6)
            vo.wait_until("It cost about")
            cn = coin().next_to(svc, RIGHT, buff=0.55).shift(UP * 0.2)
            per = mono("≈ $6/day", 20, MONEY_C).next_to(cn, DOWN, buff=0.1)
            self.play(FadeIn(cn, scale=1.5), FadeIn(per), run_time=0.5)
            self.play(Rotate(cn, angle=TAU, axis=UP), run_time=0.6)
            vo.wait_until("It was deleted")
            faked(svc)
            st = stamp("deleted 11-26", size=20, angle=0.12).move_to(svc).set_z_index(5)
            self.play(svc.animate.set_opacity(0.2), FadeOut(url), run_time=0.4)
            self.play(FadeIn(st, scale=1.6), run_time=0.4)
            vo.wait_until("and Milestone 5")
            self.write_line(c7, 3, 0.8)
            tag = source_tag("notes").next_to(c7.foot, RIGHT, buff=0.3)
            self.foot(c7)
            self.play(FadeIn(tag), run_time=0.3)
            self.hold(vo)

        # 4 ---------------------------------------------------------------- push: four cloud words
        with self.voiceover(SAY[4]) as vo:
            hdr = push_header()
            self.play(FadeIn(hdr), run_time=0.3)
            xs = [-4.8, -1.6, 1.6, 4.8]
            gy, ty = -1.25, -2.6
            # ECR: a shelf, an image box slides on
            vo.wait_until("ECR is")
            shelf = VGroup(Line(LEFT * 1.1, RIGHT * 1.1, stroke_color=AWS_C, stroke_width=4),
                           Line(LEFT * 1.1, LEFT * 1.1 + UP * 0.8, stroke_color=AWS_C, stroke_width=3),
                           Line(RIGHT * 1.1, RIGHT * 1.1 + UP * 0.8, stroke_color=AWS_C, stroke_width=3))
            shelf.move_to([xs[0], gy - 0.1, 0])
            imgs = VGroup(*[Square(0.34, stroke_color=CODE_C, stroke_width=2).set_fill(CODE_C, 0.3) for _ in range(3)])
            imgs.arrange(RIGHT, buff=0.15).next_to(shelf[0], UP, buff=0.02)
            t0 = serif("ECR = a private\nshelf for images", 22).move_to([xs[0], ty, 0])
            self.play(Create(shelf), FadeIn(t0), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(i, shift=RIGHT * 0.6) for i in imgs], lag_ratio=0.3), run_time=0.8)
            # Fargate: a rented computer just big enough for one container
            vo.wait_until("Fargate rents")
            pc = RoundedRectangle(width=1.4, height=1.0, corner_radius=0.08, stroke_color=AWS_C, stroke_width=3)
            pc.move_to([xs[1], gy, 0])
            one = Square(0.5, stroke_color=CODE_C, stroke_width=2).set_fill(CODE_C, 0.4).move_to(pc)
            t1 = serif("Fargate =\na rented computer,\n1 container", 22).move_to([xs[1], ty, 0])
            self.play(Create(pc), FadeIn(t1), run_time=0.5)
            self.play(FadeIn(one, shift=DOWN * 0.5), pc.animate.stretch_to_fit_width(0.8), run_time=0.7)
            # ECS Express: image in, HTTPS address out
            vo.wait_until("ECS Express Mode means")
            im = Square(0.4, stroke_color=CODE_C, stroke_width=2).set_fill(CODE_C, 0.3).move_to([xs[2] - 1.2, gy, 0])
            ex = box("ECS", AWS_C, w=0.9, h=0.6, size=20).move_to([xs[2], gy, 0])
            out = mono("https://", 20, ROUTE_C).move_to([xs[2] + 1.15, gy, 0])
            t2 = serif("ECS Express =\nimage in,\nHTTPS address out", 22).move_to([xs[2], ty, 0])
            self.play(FadeIn(ex), FadeIn(im), FadeIn(t2), run_time=0.4)
            self.play(im.animate.move_to(ex).set_opacity(0), run_time=0.5)
            self.play(FadeIn(out, shift=RIGHT * 0.3), run_time=0.4)
            # load balancer: the receptionist forwards visitors to running copies
            vo.wait_until("And a load balancer")
            rec = Circle(radius=0.22, stroke_color=AWS_C, stroke_width=3).move_to([xs[3] - 0.7, gy, 0])
            copies = VGroup(*[Square(0.34, stroke_color=CODE_C, stroke_width=2).set_fill(CODE_C, 0.3)
                              for _ in range(2)]).arrange(DOWN, buff=0.25).move_to([xs[3] + 0.8, gy, 0])
            t3 = serif("load balancer =\nthe receptionist", 22).move_to([xs[3], ty, 0])
            self.play(FadeIn(rec), FadeIn(copies), FadeIn(t3), run_time=0.4)
            for k in range(2):
                v = Dot(radius=0.07, color=S.WHITE).move_to([xs[3] - 1.4, gy, 0])
                self.add(v)
                self.play(v.animate.move_to(rec.get_center()), run_time=0.3)
                self.play(v.animate.move_to(copies[k].get_left()), run_time=0.3)
                self.remove(v)
            self.hold(vo)
        c7.ring.stop()
        clear(self)

        # 5 ---------------------------------------------------------------- card 8
        c8 = drill_card(8, "Why no Kubernetes?",
                        ["one stateless service · no EKS permissions",
                         "ECS Express was enough",
                         "0 mentions of Kubernetes in the repo"], "E8", "design.md:244-250", star=True)
        with self.voiceover(SAY[5]) as vo:
            self.show_card(c8)
            vo.wait_until("One stateless")
            self.write_line(c8, 0, 0.7)
            hk, he = sans("KUBERNETES", 20, S.GREY), sans("ECS", 20, AWS_C)
            pairs = [("Deployment", "service"), ("Pod", "task")]
            tbl = VGroup(VGroup(hk, he).arrange(RIGHT, buff=1.2))
            for a, b in pairs:
                tbl.add(VGroup(mono(a, 22), mono(b, 22, AWS_C)).arrange(RIGHT, buff=1.2))
            for r in tbl[1:]:
                r[0].move_to([hk.get_center()[0], r.get_center()[1], 0])
                r[1].move_to([he.get_center()[0], r.get_center()[1], 0])
            tbl.arrange(DOWN, buff=0.3)
            for r in tbl[1:]:
                r[0].move_to([hk.get_center()[0], r[0].get_center()[1], 0])
                r[1].move_to([he.get_center()[0], r[1].get_center()[1], 0])
            tbl.move_to(c8.thumb + DOWN * 0.1)
            arrows = VGroup(*[DoubleArrow(r[0].get_right(), r[1].get_left(), buff=0.12, stroke_width=2, tip_length=0.12,
                                          color=S.GREY) for r in tbl[1:]])
            vo.wait_until("ECS Express gave")
            self.play(FadeIn(tbl[0]), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(r[0], shift=RIGHT * 0.2) for r in tbl[1:]], lag_ratio=0.2), run_time=0.5)
            self.play(LaggedStart(*[GrowFromCenter(a) for a in arrows], lag_ratio=0.2),
                      LaggedStart(*[FadeIn(r[1], shift=LEFT * 0.2) for r in tbl[1:]], lag_ratio=0.2), run_time=0.7)
            self.write_line(c8, 1, 0.6)
            vo.wait_until("and Kubernetes appears")
            self.write_line(c8, 2, 0.7)
            tag = source_tag("measured").next_to(c8.answer[2], RIGHT, buff=0.25)
            self.play(FadeIn(tag), run_time=0.3)
            self.foot(c8)
            self.hold(vo)

        # 6 ---------------------------------------------------------------- push: desired count, rolling, control plane
        with self.voiceover(SAY[6]) as vo:
            hdr = push_header()
            self.play(FadeIn(hdr), run_time=0.3)
            xs, gy, ty = [-4.4, 0.0, 4.4], -1.2, -2.6
            vo.wait_until("Desired count")
            cp = box("copy 1", CODE_C, w=1.4, h=0.6).move_to([xs[0], gy, 0])
            t0 = serif("desired count = 1:\nkeep 1 copy running", 22).move_to([xs[0], ty, 0])
            self.play(FadeIn(cp), FadeIn(t0), run_time=0.4)
            x = mark_bad(0.4).move_to(cp)
            self.play(Create(x), cp.animate.set_opacity(0.3), run_time=0.4)
            cp2 = box("copy 1", CODE_C, w=1.4, h=0.6).move_to([xs[0], gy, 0])
            self.play(FadeOut(x), FadeOut(cp), FadeIn(cp2, scale=0.6), run_time=0.5)
            vo.wait_until("A rolling deploy")
            v1 = box("v1", CODE_C, w=1.0, h=0.6).move_to([xs[1] - 0.7, gy, 0])
            v2 = faked(box("v2", CODE_C, w=1.0, h=0.6, fill=0.0)).move_to([xs[1] + 0.7, gy, 0])
            t1 = serif("rolling deploy: new copy healthy,\nthen the old one stops", 22).move_to([xs[1], ty, 0])
            self.play(FadeIn(v1), FadeIn(t1), run_time=0.4)
            vo.wait_until("waits until")
            self.play(FadeIn(v2), run_time=0.4)
            ok = mark_ok(0.3).next_to(v2, UP, buff=0.1)
            v2s = box("v2", CODE_C, w=1.0, h=0.6).move_to(v2)
            self.play(Create(ok), FadeOut(v2), FadeIn(v2s), run_time=0.5)
            vo.wait_until("then stops")
            self.play(v1.animate.set_opacity(0.0), run_time=0.5)
            vo.wait_until("And the control plane")
            mgr = VGroup(*[box("mgr", S.GREY, w=0.8, h=0.45, size=20) for _ in range(3)]).arrange(RIGHT, buff=0.12)
            app = box("app", CODE_C, w=1.0, h=0.45, size=20)
            stackk = VGroup(mgr, app).arrange(DOWN, buff=0.3).move_to([xs[2], gy, 0])
            t2 = serif("control plane =\nthe manager servers", 22).move_to([xs[2], ty, 0])
            self.play(FadeIn(mgr, shift=DOWN * 0.2), FadeIn(t2), run_time=0.5)
            self.play(FadeIn(app, shift=UP * 0.2), run_time=0.4)
            vo.wait_until("With ECS")
            aw = sans("with ECS: AWS's problem", 20, AWS_C)
            frame = SurroundingRectangle(mgr, color=AWS_C, buff=0.1, corner_radius=0.1)
            aw.next_to(frame, UP, buff=0.08)
            self.play(Create(frame), FadeIn(aw), mgr.animate.set_opacity(0.4), run_time=0.6)
            self.hold(vo)
        c8.ring.stop()
        clear(self)

        # 7 ---------------------------------------------------------------- card 9
        c9 = drill_card(9, "Is coverage 100 %?",
                        ["No · floor 50 % per service",
                         "we are at 66–100 % (86 % on retrieve)",
                         "coverage = lines that ran, not behaviour checked"], "E11", "docs/milestone4/ci/README.md")
        with self.voiceover(SAY[7]) as vo:
            self.show_card(c9)
            files = VGroup(*[Polygon([-0.17, 0.22, 0], [0.1, 0.22, 0], [0.17, 0.15, 0], [0.17, -0.22, 0],
                                     [-0.17, -0.22, 0], stroke_color=S.GREEN, stroke_width=2).set_fill(S.GREEN, 0.15)
                             for _ in range(9)]).arrange(RIGHT, buff=0.1)
            files.move_to(c9.thumb + UP * 0.6)
            flab = mono("9 × coverage.xml", 20, S.GREY).next_to(files, UP, buff=0.1)
            vo.wait_until("No. The floor")
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.2) for f in files], lag_ratio=0.08), FadeIn(flab),
                      run_time=0.7)
            self.write_line(c9, 0, 0.6)
            table = VGroup(Rectangle(width=2.6, height=1.0, stroke_color=S.WHITE, stroke_width=2),
                           *[Line(LEFT * 1.3, RIGHT * 1.3, stroke_color=S.GREY, stroke_width=1).shift(UP * (0.25 - 0.25 * i))
                             for i in range(3)])
            table.move_to(c9.thumb + DOWN * 0.55)
            vo.wait_until("and we are at")
            self.play(*[f.animate.move_to(table.get_center()).set_opacity(0) for f in files], FadeIn(table), run_time=0.8)
            val = mono("retrieve 86 %", 20, OK_C).move_to(table)
            self.play(FadeIn(val), run_time=0.3)
            self.write_line(c9, 1, 0.7)
            vo.wait_until("And coverage counts")
            self.write_line(c9, 2, 0.8)
            self.foot(c9)
            vo.wait_until("It is a highlighter")
            hdr = push_header()
            code = ipanel(["def add(a, b):", "    return a - b      # a bug", "",
                           "def test_add():", "    add(2, 3)         # no assert"], size=22)
            code.move_to([-2.0, -1.75, 0])
            self.play(FadeIn(hdr), FadeIn(code), run_time=0.5)
            hl = VGroup()
            for i in (0, 1, 3, 4):
                r = code.rows[i]
                hl.add(Rectangle(width=r.width + 0.1, height=r.height + 0.08, stroke_width=0)
                       .set_fill(S.YELLOW, 0.3).move_to(r))
            for h in hl:
                h.stretch_to_fit_width(0.01).align_to(code.rows[0], LEFT)
            targets = [Rectangle(width=code.rows[i].width + 0.1, height=code.rows[i].height + 0.08, stroke_width=0)
                       .set_fill(S.YELLOW, 0.3).move_to(code.rows[i]) for i in (0, 1, 3, 4)]
            self.play(LaggedStart(*[Transform(h, t) for h, t in zip(hl, targets)], lag_ratio=0.3), run_time=1.2)
            note = VGroup(serif("100 % of these lines ran", 24, S.YELLOW),
                          serif("the bug is still there", 24, S.RED)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            note.next_to(code, RIGHT, buff=0.5)
            self.play(FadeIn(note[0]), run_time=0.4)
            self.play(FadeIn(note[1]), Indicate(code.rows[1], color=S.RED), run_time=0.6)
            self.hold(vo)
        c9.ring.stop()
        clear(self)

        # 8 ---------------------------------------------------------------- card 10
        c10 = drill_card(10, "Is there CD?",
                         ["No · build builds 8 images, never pushes",
                          "0 secrets in ci.yml (measured)",
                          "deploy on merge needs AWS credentials in CI",
                          "= an IAM change → Milestone 5"], "E11 E12", ".github/workflows/ci.yml", line_size=22)
        with self.voiceover(SAY[8]) as vo:
            self.show_card(c10)
            bj = RoundedRectangle(width=1.9, height=1.3, corner_radius=0.1, stroke_color=S.WHITE, stroke_width=2)
            bj.move_to(c10.thumb + LEFT * 0.9 + DOWN * 0.15)
            bjl = mono("build", 20).next_to(bj.get_top(), DOWN, buff=0.1)
            ims = VGroup(*[Square(0.26, stroke_color=CODE_C, stroke_width=1.5).set_fill(CODE_C, 0.35)
                           for _ in range(8)]).arrange_in_grid(rows=2, cols=4, buff=0.08)
            ims.move_to(bj.get_center() + DOWN * 0.18)
            ecr = box("ECR", AWS_C, w=1.0, h=0.6, size=20).move_to(c10.thumb + RIGHT * 1.35 + DOWN * 0.15)
            vo.wait_until("The build job")
            self.play(Create(bj), FadeIn(bjl), FadeIn(ecr), run_time=0.4)
            self.play(LaggedStart(*[GrowFromCenter(i) for i in ims], lag_ratio=0.1), run_time=0.7)
            push = Arrow(bj.get_right(), ecr.get_left(), buff=0.08, color=S.GREY, stroke_width=3, tip_length=0.15)
            pl = sans("push", 20, S.GREY).next_to(push, UP, buff=0.05)
            self.play(GrowArrow(push), FadeIn(pl), run_time=0.4)
            self.play(Create(mark_bad(0.3).move_to(push)), run_time=0.3)
            self.write_line(c10, 0, 0.7)
            vo.wait_until("and there are no secrets")
            self.write_line(c10, 1, 0.6)
            vo.wait_until("Deploy on merge")
            self.write_line(c10, 2, 0.7)
            vo.wait_until("That is an IAM")
            self.write_line(c10, 3, 0.6)
            self.foot(c10)
            self.hold(vo)

        # 9 ---------------------------------------------------------------- push: OIDC
        with self.voiceover(SAY[9]) as vo:
            hdr = push_header()
            inf = source_tag("inferred", "OIDC: the likely M5 mechanism")
            inf.move_to([0, -0.75, 0]).align_to(hdr[1], RIGHT)
            self.play(FadeIn(hdr), FadeIn(inf), run_time=0.4)
            run = box("GITHUB RUNNER", S.WHITE, w=2.6, h=0.7, size=20, fill=0.0, font=sans).move_to([-4.3, -2.0, 0])
            gate = VGroup(Line(UP * 0.6, DOWN * 0.6, stroke_color=AWS_C, stroke_width=6),
                          sans("AWS", 22, AWS_C)).arrange(DOWN, buff=0.1).move_to([1.0, -1.95, 0])
            vo.wait_until("GitHub shows")
            self.play(FadeIn(run), FadeIn(gate), run_time=0.4)
            idc = VGroup(RoundedRectangle(width=1.3, height=0.8, corner_radius=0.08, stroke_color=S.WHITE,
                                          stroke_width=2).set_fill(S.BG, 1))
            idc.add(sans("ID", 20).move_to(idc[0].get_center() + UP * 0.15),
                    sans("15 min", 20, S.GREY).move_to(idc[0].get_center() + DOWN * 0.18))
            idc.next_to(run, UP, buff=0.12)
            self.play(FadeIn(idc, shift=UP * 0.2), run_time=0.4)
            self.play(idc.animate.next_to(gate, LEFT, buff=0.15).shift(UP * 0.1), run_time=0.8)
            pw = VGroup(mono("password", 20, S.GREY), ).next_to(idc, DOWN, buff=0.2)
            not_pw = serif("not a stored password", 22, S.GREY).move_to([-1.4, -3.0, 0])
            self.play(FadeIn(not_pw), run_time=0.3)
            vo.wait_until("and AWS lends")
            hat = VGroup(Polygon([-0.45, 0, 0], [0.45, 0, 0], [0.25, 0.35, 0], [-0.25, 0.35, 0], stroke_color=AWS_C,
                                 stroke_width=2).set_fill(AWS_C, 0.6), sans("role", 20, AWS_C))
            hat[1].next_to(hat[0], RIGHT, buff=0.1)
            hat.move_to(gate.get_right() + RIGHT * 1.0)
            self.play(FadeIn(hat), run_time=0.3)
            self.play(hat.animate.next_to(run, UP, buff=0.1), FadeOut(idc), run_time=0.9)
            vo.wait_until("Creating that role")
            iam = serif("creating that role\n= the IAM change", 24, AWS_C).move_to([4.4, -2.0, 0])
            self.play(Write(iam), run_time=0.7)
            self.hold(vo)
        c10.ring.stop()
        clear(self)

        # 10 --------------------------------------------------------------- the answer sheet
        with self.voiceover(SAY[10]) as vo:
            head = serif("The answer sheet", 36).move_to(UP * 3.25)
            cards = VGroup()
            for i, (q, a, ch) in enumerate(SHEET):
                fr = RoundedRectangle(width=2.5, height=2.95, corner_radius=0.12, stroke_color=S.WHITE,
                                      stroke_width=2).set_fill(S.BG, 1)
                qt = serif(f"{i + 1}. {q}", 20, S.YELLOW)
                at = serif(a, 20)
                chs = VGroup(*[ep_chip(c, size=20) for c in ch.split()]).arrange(RIGHT, buff=0.08)
                for t in (qt, at):
                    if t.width > 2.34:
                        t.scale_to_fit_width(2.34)
                qt.move_to(fr.get_top() + DOWN * 0.15, aligned_edge=UP)
                at.next_to(qt, DOWN, buff=0.2)
                at.move_to([fr.get_center()[0], at.get_center()[1], 0])
                chs.move_to(fr.get_bottom() + UP * 0.12, aligned_edge=DOWN)
                cards.add(VGroup(fr, qt, at, chs))
            cards.arrange_in_grid(rows=2, cols=5, buff=(0.1, 0.12)).move_to(DOWN * 0.35)
            self.play(FadeIn(head), run_time=0.4)
            deck = [c.copy().move_to(DOWN * 0.3 + RIGHT * 0.03 * i + UP * 0.02 * i) for i, c in enumerate(cards)]
            self.add(*deck)
            self.play(*[Transform(d, c) for d, c in zip(deck, cards)], run_time=1.4, lag_ratio=0.0)
            self.remove(*deck)
            self.add(cards)
            vo.wait_until("Print this frame")
            self.play(Indicate(head, color=S.YELLOW), run_time=0.6)
            self.hold(vo)
        self.wait(3.0)       # hold the answer sheet (screenshot-able)

        # 11 --------------------------------------------------------------- ponder P4
        with self.voiceover(SAY[11]) as vo:
            self.play(FadeOut(VGroup(head, cards), shift=UP * 0.5), run_time=0.7)
            card = ponder_show(self, "docker-compose.mock.yml:\nwhat does  volumes: !reset []  do, and why?")
            self.hold(vo, 0.0)
        ponder_drain(self, card, 8)
        self.play(FadeOut(card), run_time=0.5)

        # 12 --------------------------------------------------------------- the answer: !reset []
        with self.voiceover(SAY[12]) as vo:
            base = ipanel(["# docker-compose.yml", "retrieve:", "  volumes:", "    - ~/.aws:/root/.aws:ro"],
                              size=22, colors={0: S.GREY})
            over = ipanel(["# docker-compose.mock.yml", "retrieve:", "  volumes: !reset []"], size=22,
                              colors={0: S.GREY})
            base.move_to([-3.5, 2.0, 0])
            over.next_to(base, DOWN, buff=0.6).align_to(base, LEFT)
            plus = sans("+", 36, S.GREY).move_to((base.get_bottom() + over.get_top()) / 2)
            merged = ipanel(["# merged (mock mode)", "retrieve:", "  volumes:", "    - ~/.aws:/root/.aws:ro"],
                                size=22, colors={0: S.GREY, 3: AMBER_C})
            merged.move_to([3.3, 1.2, 0])
            arr = Arrow(VGroup(base, over).get_right() + RIGHT * 0.05, merged.get_left(), buff=0.15, color=S.GREY,
                        stroke_width=3, tip_length=0.18)
            self.play(FadeIn(base), run_time=0.4)
            self.play(FadeIn(plus), FadeIn(over), run_time=0.4)
            self.play(GrowArrow(arr), FadeIn(merged), run_time=0.6)
            norm = serif("normally: lists add up", 22, AMBER_C).next_to(merged, DOWN, buff=0.15)
            self.play(FadeIn(norm), Indicate(merged.rows[3], color=AMBER_C), run_time=0.7)
            vo.wait_until("The reset tag")
            self.play(Indicate(over.rows[2], color=S.YELLOW), run_time=0.6)
            new2 = mono("volumes: []", 22).move_to(merged.rows[2], aligned_edge=LEFT)
            self.play(FadeOut(merged.rows[3]), Transform(merged.rows[2], new2), FadeOut(norm), run_time=0.7)
            ctr = container("retrieve (mock)", width=3.6).move_to([3.3, -1.5, 0])
            folder = VGroup(Polygon([-0.35, 0.2, 0], [-0.1, 0.2, 0], [0, 0.12, 0], [0.35, 0.12, 0], [0.35, -0.2, 0],
                                    [-0.35, -0.2, 0], stroke_color=AMBER_C, stroke_width=2).set_fill(AMBER_C, 0.3))
            fl = mono("~/.aws", 20, AMBER_C).next_to(folder, DOWN, buff=0.08)
            fg = VGroup(folder, fl).move_to([-1.2, -1.5, 0])
            self.play(FadeIn(ctr), FadeIn(fg), run_time=0.4)
            self.play(fg.animate.move_to(ctr.get_left() + LEFT * 0.55), run_time=0.6, rate_func=rush_into)
            self.play(fg.animate.move_to([-1.2, -1.5, 0]), run_time=0.6, rate_func=rush_from)
            none = serif("no AWS credentials in a mock container", 24, OK_C).next_to(ctr, DOWN, buff=0.2)
            if none.get_right()[0] > 6.3:
                none.shift(LEFT * (none.get_right()[0] - 6.3))
            self.play(FadeIn(none), run_time=0.4)
            vo.wait_until("It needs Compose")
            need = serif("needs Compose ≥ 2.24.4", 24, S.GREY).move_to([-3.5, -2.7, 0])
            tag = source_tag("code", "docker-compose.mock.yml:8-9, 15, 21").next_to(need, DOWN, buff=0.2)
            tag.align_to(need, LEFT)
            self.play(FadeIn(need), FadeIn(tag), run_time=0.5)
            self.hold(vo)
        clear(self)

        # 13 --------------------------------------------------------------- explain this file: four steps
        steps = ["Which folder / service?", "Read its top docstring", "Find its test", "Find its design-doc section"]
        with self.voiceover(SAY[13]) as vo:
            st_rows = VGroup(*[VGroup(mono(str(i + 1), 26, S.YELLOW), serif(t, 26)).arrange(RIGHT, buff=0.25)
                               for i, t in enumerate(steps)]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            st_head = serif("Explain this file", 34)
            st_sub = sans("FOUR STEPS, IN THIS ORDER", 20, S.GREY)
            inner = VGroup(st_head, st_sub, st_rows).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
            st_fr = RoundedRectangle(width=inner.width + 0.6, height=inner.height + 0.6, corner_radius=0.16,
                                     stroke_color=S.WHITE, stroke_width=2.5).set_fill(S.BG, 1)
            st_card = VGroup(st_fr, inner.move_to(st_fr))
            rule = serif("anyone can be asked about any file", 26, S.GREY).move_to(UP * 3.0)
            self.play(FadeIn(rule), run_time=0.5)
            vo.wait_until("So the last skill")
            self.play(FadeIn(st_fr), FadeIn(st_head), FadeIn(st_sub), run_time=0.6)
            vo.wait_until("Four questions")
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in st_rows], lag_ratio=0.25), run_time=1.2)
            self.hold(vo)

        # 14 --------------------------------------------------------------- corpus.py: steps 1 and 2
        with self.voiceover(SAY[14]) as vo:
            self.play(FadeOut(rule), st_card.animate.move_to([-6.3 + st_card.width / 2, 0.9, 0]), run_time=0.7)
            x0 = st_card.get_right()[0] + 0.35
            path = mono("src/retrieve/careonex_retrieve/corpus.py", 22)
            if path.width > 6.4 - x0:
                path.scale_to_fit_width(6.4 - x0)
            path.move_to([x0, 3.0, 0], aligned_edge=LEFT)
            vo.wait_until("corpus dot py")
            self.play(Write(path), run_time=0.8)
            vo.wait_until("Step one")
            hi = SurroundingRectangle(st_rows[0], color=S.YELLOW, buff=0.08)
            self.play(Create(hi), run_time=0.4)
            vo.wait_until("The retrieve folder")
            folder_hl = SurroundingRectangle(path[0:13], color=CODE_C, buff=0.05)
            ctr = container("retrieve", width=2.4).move_to([x0, 2.0, 0], aligned_edge=LEFT)
            self.play(Create(folder_hl), run_time=0.4)
            self.play(TransformFromCopy(path[0:13], ctr), run_time=0.7)
            vo.wait_until("Step two")
            self.play(hi.animate.become(SurroundingRectangle(st_rows[1], color=S.YELLOW, buff=0.08)), run_time=0.4)
            doc = text_panel(['"""The extracted document set, read',
                              'straight from the knowledge bucket',
                              'for GET /corpus …"""'], size=20, colors={0: S.GREEN, 1: S.GREEN, 2: S.GREEN})
            doc.move_to([x0, 0.55, 0], aligned_edge=LEFT)
            dl = mono("corpus.py:1-4", 20, S.GREY).next_to(doc, UP, buff=0.08).align_to(doc, RIGHT)
            vo.wait_until("It says")
            self.play(FadeIn(doc), FadeIn(dl), run_time=0.5)
            self.play(LaggedStart(*[Indicate(r, color=S.YELLOW, scale_factor=1.02) for r in doc.rows], lag_ratio=0.3),
                      run_time=max(0.8, vo.remaining() - 0.3))
            self.hold(vo)

        # 15 --------------------------------------------------------------- steps 3 and 4
        with self.voiceover(SAY[15]) as vo:
            self.play(hi.animate.become(SurroundingRectangle(st_rows[2], color=S.YELLOW, buff=0.08)), run_time=0.4)
            test = mono("src/retrieve/tests/test_corpus_endpoint.py", 22, S.WHITE)
            if test.width > 6.55 - x0:
                test.scale_to_fit_width(6.55 - x0)
            test.move_to([x0, -0.75, 0], aligned_edge=LEFT)
            vo.wait_until("test corpus endpoint")
            self.play(Write(test), run_time=0.8)
            vo.wait_until("Step four")
            self.play(hi.animate.become(SurroundingRectangle(st_rows[3], color=S.YELLOW, buff=0.08)), run_time=0.4)
            row = text_panel(["design.md §7.1 · GET /corpus", "reads text/ in S3 …",
                              "503 corpus_unavailable (always in mock)"], size=20, colors={0: S.YELLOW, 2: AWS_C})
            row.move_to([x0, -2.15, 0], aligned_edge=LEFT)
            vo.wait_until("Section seven")
            self.play(FadeIn(row, shift=UP * 0.2), run_time=0.6)
            vo.wait_until("it reads from S3")
            self.play(Indicate(row.rows[1], color=S.YELLOW), run_time=0.6)
            vo.wait_until("and in mock mode")
            self.play(Indicate(row.rows[2], color=S.YELLOW), run_time=0.7)
            self.hold(vo)

        # 16 --------------------------------------------------------------- say it in 20 seconds
        with self.voiceover(SAY[16]) as vo:
            ring = LiveRing(total=20, speed=20 / max(4.0, vo.duration), radius=0.5)
            ring.move_to([st_card.get_center()[0], -2.4, 0])
            pieces = VGroup(path, ctr, folder_hl, doc, dl, test, row)
            summ = VGroup(*[serif(t, 26) for t in [
                "serves the whole document set,\nfor the agent's full-context mode",
                "reads S3 → mock mode answers 503",
                "test: test_corpus_endpoint.py",
                "contract: design.md §7.1"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            if summ.width > 6.4 - x0 - 0.5:
                summ.scale_to_fit_width(6.4 - x0 - 0.5)
            sfr = RoundedRectangle(width=6.4 - x0, height=summ.height + 0.8, corner_radius=0.16, stroke_color=S.YELLOW,
                                   stroke_width=2.5).set_fill(S.BG, 1)
            sfr.move_to([x0 + (6.4 - x0) / 2, 0.3, 0])
            summ.move_to(sfr)
            self.play(FadeIn(ring), run_time=0.3)
            ring.start()
            self.play(ReplacementTransform(pieces, sfr), FadeOut(hi), run_time=0.8)
            for line, phrase in zip(summ, ["It serves", "It reads S3", "Its test", "and its contract"]):
                vo.wait_until(phrase)
                self.play(FadeIn(line, shift=RIGHT * 0.15), run_time=0.5)
            self.hold(vo)
        self.wait(0.8)
        ring.stop()
        clear(self)
