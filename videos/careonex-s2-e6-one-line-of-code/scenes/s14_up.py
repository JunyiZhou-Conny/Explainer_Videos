"""S14 · just up, second by second (UpTimeline).

The recipe justfile:12-18 (condensed) top left, station callouts top right, and the UpWaitTimeline below: lanes for
the host (inside the GREY laptop frame) and build / network / retrieve / web (inside the dashed GREY Docker Desktop VM
outline), plus a dark ORANGE "first AWS call" lane outside the laptop. A YELLOW cursor sweeps 0 -> ~16 s:
0  host: aws sts get-caller-identity (WHITE check) before Docker; the failure text.
1  build CACHED x2, network created, retrieve starts as app with its mounts, uvicorn on 0.0.0.0:8080; no AWS yet.
2  the probe: a small loop that stays on retrieve's own lane (127.0.0.1 = retrieve's own apartment), first tick OK.
3  web's GREY hold bar releases; web starts; start_period band; /api/status always 200; side beat: retrieve greys out,
   web stays healthy, "retrieval_running": false.
4  --wait returns; echo lines; born-on chips; the AWS lane stayed dark.
PONDER P4, then the answer: healthy means listening; sso login.
Sources: justfile:12-18; docker-compose.yml:101-109, 141-142, 156-163; app.py:41-62, 91-99; src/web/server.py:51-74;
49d9253 ("exits 0 in 16 s"). The per-second composition is INFERRED.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, ERR_C, NARRATION, OK_C, PORT_C, QUESTION_C, VM_C, answer_card, born_on,
                    evidence_tag, mark_bad, mark_ok, mono, pause_and_ponder, sans, serif, strike, text_panel)

SAY = NARRATION["S14"]

def ipanel(lines, size: float = 20, **kw) -> VGroup:
    """text_panel that keeps leading-space indentation (Text drops leading blanks from its ink box)."""
    p = text_panel(lines, size=size, **kw)
    cw = mono("M" * 20, size).width / 20
    for row, ln in zip(p.rows, lines):
        n = len(ln) - len(ln.lstrip(" "))
        row.shift(RIGHT * n * cw)
    need = p.rows.get_right()[0] - p.bg.get_left()[0] + 0.25
    if need > p.bg.width:
        left = p.bg.get_left()
        p.bg.stretch_to_fit_width(need)
        p.bg.move_to(left, aligned_edge=LEFT)
    return p


X0, PER_S = -4.4, 0.6625          # x of t = 0 s and scene units per second (t = 16 s -> x = 6.2)
LANES = {"host": 0.8, "build": 0.15, "network": -0.4, "retrieve": -0.95, "web": -1.5, "first AWS call": -2.75}
AXIS_Y = -3.15
BAR_H = 0.36


def X(t: float) -> float:
    return X0 + t * PER_S


def bar(lane: str, a: float, b: float, color: str, fill: float = 0.35, label: str | None = None) -> VGroup:
    r = Rectangle(width=max(0.05, X(b) - X(a)), height=BAR_H, stroke_color=color, stroke_width=2).set_fill(color, fill)
    r.move_to([(X(a) + X(b)) / 2, LANES[lane], 0])
    g = VGroup(r)
    g.rect = r
    if label:
        t = sans(label, 20, S.WHITE)
        if t.width < r.width - 0.15:
            t.move_to(r)
        else:
            t.next_to(r, RIGHT, buff=0.12)
        g.add(t)
        g.label = t
    return g


def tick(t: float, lane: str, ok: bool = True) -> VGroup:
    """A probe tick on a lane: WHITE heartbeat dot with a GREEN check (or RED x)."""
    c = Circle(radius=0.15, stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 1)
    m = mark_ok(0.2) if ok else mark_bad(0.16)
    m.move_to(c)
    return VGroup(c, m).move_to([X(t), LANES[lane], 0]).set_z_index(6)


class UpTimeline(VoiceScene):
    def callout(self, mob, run_time=0.5):
        mob.move_to([4.25, 1.95, 0])
        if mob.width > 4.6:
            mob.scale_to_fit_width(4.6)
        anims = [FadeIn(mob, shift=UP * 0.1)]
        if self.co is not None:
            anims.append(FadeOut(self.co))
        self.play(*anims, run_time=run_time)
        self.co = mob

    def lines(self, rows, color=S.WHITE, size=22):
        out = VGroup()
        for r in rows:
            if isinstance(r, tuple):
                txt, col, kind = r
            else:
                txt, col, kind = r, color, "serif"
            out.add(mono(txt, 20, col) if kind == "mono" else serif(txt, size, col))
        return out.arrange(DOWN, buff=0.1, aligned_edge=LEFT)

    def hl(self, row, run_time=0.4):
        r = self.code.rows[row]
        box = SurroundingRectangle(r, buff=0.06, stroke_color=QUESTION_C, stroke_width=2, corner_radius=0.05)
        anims = [Create(box) if self.hbox is None else Transform(self.hbox, box)]
        self.play(*anims, run_time=run_time)
        if self.hbox is None:
            self.hbox = box

    def sweep(self, t_to, run_time, *anims):
        self.play(self.t.animate.set_value(t_to), *anims, run_time=run_time, rate_func=linear)

    def construct(self):
        self.co, self.hbox = None, None
        # 0 ---------------------------------------------------------------- station 1: the badge check on the host
        with self.voiceover(SAY[0]) as vo:
            self.code = ipanel(["up:          # justfile:12-18",
                                    "  @aws sts get-caller-identity … || exit 1",
                                    "  docker compose up --build --wait retrieve web",
                                    '  @echo "UI:  http://localhost:8765"',
                                    '  @echo "API: http://localhost:8080/docs"'], size=20, t2c={"# justfile:12-18": S.GREY})
            self.code.move_to([0, 0, 0]).to_corner(UL, buff=0.58)
            src = VGroup()
            tags = VGroup(evidence_tag("notes", "exits 0 in 16 s"), evidence_tag("inferred", "the per-second split")
                          ).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([4.25, 3.15, 0])
            lap = RoundedRectangle(width=13.1, height=3.5, corner_radius=0.15, stroke_color=S.GREY,
                                   stroke_width=2.5).move_to([0, -0.6, 0])
            vm = DashedVMobject(Rectangle(width=12.9, height=2.35, stroke_color=VM_C, stroke_width=2).move_to(
                [0, -0.7, 0]), num_dashes=110)
            laplab = sans("YOUR LAPTOP", 20, S.GREY).move_to([2.6, LANES["host"], 0])
            vmlab = sans("Docker Desktop's VM", 20, VM_C).move_to([2.6, LANES["build"], 0])
            labels = VGroup(*[sans(n, 20, AWS_C if n == "first AWS call" else S.WHITE).move_to([0, y, 0])
                              for n, y in LANES.items()])
            for lab in labels:
                lab.shift(RIGHT * (-4.6 - lab.get_right()[0]))
            axis = Line([X0, AXIS_Y, 0], [X(16) + 0.2, AXIS_Y, 0], color=S.GREY, stroke_width=2)
            ticks = VGroup()
            for s in (0, 4, 8, 12, 16):
                ticks.add(Line([X(s), AXIS_Y - 0.06, 0], [X(s), AXIS_Y + 0.06, 0], color=S.GREY, stroke_width=2))
                ticks.add(mono(f"{s} s", 20, S.GREY).move_to([X(s), AXIS_Y - 0.27, 0]))
            awsline = DashedLine([X0, LANES["first AWS call"], 0], [X(16), LANES["first AWS call"], 0],
                                 dash_length=0.12, color=AWS_C, stroke_width=2).set_opacity(0.25)
            self.play(FadeIn(self.code), FadeIn(src), run_time=0.7)
            self.play(Create(lap), Create(vm), FadeIn(vmlab), FadeIn(labels), Create(axis),
                      FadeIn(ticks), FadeIn(awsline), FadeIn(tags), run_time=1.0)
            self.t = ValueTracker(0)
            cursor = always_redraw(lambda: Line([X(self.t.get_value()), 1.12, 0], [X(self.t.get_value()), AXIS_Y, 0],
                                                color=QUESTION_C, stroke_width=2.5))
            self.add(cursor)
            self.cursor = cursor
            vo.wait_until("First, on the laptop itself")
            self.hl(1)
            hb = bar("host", 0, 1, S.WHITE, 0.3)
            self.sweep(1, 0.9, GrowFromEdge(hb, LEFT))
            vo.wait_until("one free question to Amazon")
            who = VGroup(mono("aws sts get-caller-identity", 20, S.WHITE), mark_ok(0.26)).arrange(RIGHT, buff=0.15)
            who.next_to(hb, RIGHT, buff=0.15)
            self.play(FadeIn(who), run_time=0.5)
            self.callout(self.lines(["Station 1, on the laptop:", "who am I? A free question,",
                                     "asked before Docker starts."]))
            vo.wait_until("If your sign-in has run out")
            fail = mono('else: "Sign in first: aws sso login --profile careonex-team"', 20, ERR_C)
            fail.next_to(hb, RIGHT, buff=0.15)
            self.play(FadeOut(who), FadeIn(fail), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
            okm = VGroup(mono("sts", 20, S.WHITE), mark_ok(0.26)).arrange(RIGHT, buff=0.12).next_to(hb, RIGHT, 0.15)
            self.play(FadeOut(fail), FadeIn(okm), FadeIn(laplab), run_time=0.4)

        # 1 ---------------------------------------------------------------- stations 2-4: build, network, retrieve
        with self.voiceover(SAY[1]) as vo:
            self.hl(2)
            b = bar("build", 1, 3, S.WHITE, 0.15, "CACHED ×2")
            self.sweep(3, 1.2, GrowFromEdge(b.rect, LEFT))
            self.play(FadeIn(b.label), run_time=0.3)
            vo.wait_until("creates the private network")
            n = bar("network", 3, 3.5, PORT_C, 0.5, "<project>_default created")
            self.sweep(3.5, 0.5, GrowFromEdge(n.rect, LEFT))
            self.play(FadeIn(n.label), run_time=0.3)
            vo.wait_until("and starts retrieve")
            self.r1 = bar("retrieve", 3.5, 5, CONT_C, 0.35)
            self.sweep(5, 1.0, GrowFromEdge(self.r1, LEFT))
            self.callout(self.lines(["retrieve starts: user app,", "two folders mounted"]))
            vo.wait_until("Uvicorn starts listening")
            uv = sans("uvicorn :8080", 20, S.WHITE)
            uv.move_to([X(5) + 0.1 + uv.width / 2, LANES["retrieve"], 0])
            self.callout(self.lines([("INFO: Uvicorn running on", S.WHITE, "mono"),
                                     ("  http://0.0.0.0:8080", S.WHITE, "mono")]))
            self.play(FadeIn(uv), run_time=0.4)
            vo.wait_until("Retrieve does not call AWS yet")
            self.callout(self.lines(["No AWS call yet: the Bedrock", "client is made on the", "first lookup."],
                                    color=AWS_C))
            self.play(Indicate(awsline, color=AWS_C, scale_factor=1.0), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- station 5: the probe, inside the box
        with self.voiceover(SAY[2]) as vo:
            self.callout(self.lines(["A health check: Docker asks", "inside the box, every 5 s:", "are you listening?"]))
            r2 = bar("retrieve", 5, 8.5, CONT_C, 0.35)
            hold = bar("web", 3.5, 8.5, S.GREY, 0.25)
            hl_lab = sans("waits for service_healthy", 20, S.WHITE).move_to([X(3.5) + 0.12, LANES["web"], 0],
                                                                            aligned_edge=LEFT)
            hl_lab.shift(RIGHT * (X(3.5) + 0.12 - hl_lab.get_left()[0]))
            self.sweep(8.5, 2.5, GrowFromEdge(r2, LEFT), GrowFromEdge(hold, LEFT))
            self.play(FadeIn(hl_lab), run_time=0.3)
            vo.wait_until("For retrieve, it is a one-line Python request")
            loop = Arc(radius=0.16, start_angle=PI / 2, angle=-1.7 * PI, stroke_color=S.WHITE,
                       stroke_width=2.5).add_tip(tip_length=0.1, tip_width=0.1)
            loop.move_to([X(8.5), LANES["retrieve"], 0])
            self.callout(VGroup(mono("GET 127.0.0.1:8080/health", 20, S.WHITE),
                                serif("Python urllib, not curl", 20, S.GREY),
                                serif("127.0.0.1 here = retrieve's", 20, PORT_C),
                                serif("own apartment", 20, PORT_C)).arrange(DOWN, buff=0.08, aligned_edge=LEFT))
            self.play(Create(loop), run_time=0.6)
            self.play(Rotate(loop, -2 * PI), run_time=0.8)
            vo.wait_until("The first answer")
            t1 = tick(8.5, "retrieve")
            self.play(FadeOut(loop), FadeIn(t1, scale=0.5), run_time=0.5)
            vo.wait_until("and retrieve turns healthy")
            hy = sans("healthy", 20, OK_C).move_to([X(8.5) + 0.3, LANES["retrieve"], 0], aligned_edge=LEFT)
            hy.shift(RIGHT * (X(8.5) + 0.25 - hy.get_left()[0]))
            self.callout(VGroup(mono("→ 200 {\"ok\": true}", 20, OK_C),
                                serif("retrieve: (healthy)", 22, OK_C)).arrange(DOWN, buff=0.1, aligned_edge=LEFT))
            self.play(FadeIn(hy), Flash(t1, color=OK_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- stations 6-7: web
        with self.voiceover(SAY[3]) as vo:
            self.play(Indicate(hold, color=QUESTION_C, scale_factor=1.0), run_time=0.6)
            vo.wait_until("Only once retrieve is healthy")
            r3 = bar("retrieve", 8.5, 13.6, CONT_C, 0.35)
            w1 = bar("web", 8.6, 13.6, CONT_C, 0.35)
            band = Rectangle(width=X(16) - X(8.6), height=BAR_H + 0.14, stroke_width=0).set_fill(S.WHITE, 0.12)
            band.move_to([(X(8.6) + X(16)) / 2, LANES["web"], 0])
            bandlab = sans("start_period 10s", 20, S.GREY).move_to([(X(8.6) + X(13.6)) / 2, LANES["web"], 0])
            self.play(FadeOut(hl_lab), hold.rect.animate.set_fill(S.GREY, 0.08), run_time=0.3)
            self.sweep(13.6, 2.2, GrowFromEdge(r3, LEFT), GrowFromEdge(w1, LEFT), FadeIn(band), FadeIn(bandlab))
            self.callout(self.lines(["web starts. start_period 10 s:", "grace, not delay."]))
            vo.wait_until("its own check asks the bridge")
            t2 = tick(13.6, "web")
            t3 = tick(13.5, "retrieve")
            self.callout(VGroup(mono("GET /api/status", 20, S.WHITE),
                                serif("always 200 once the bridge", 22, S.WHITE),
                                serif("is listening", 22, S.WHITE)).arrange(DOWN, buff=0.08, aligned_edge=LEFT))
            self.play(FadeIn(t2, scale=0.5), FadeIn(t3, scale=0.5), run_time=0.5)
            vo.wait_until("It also peeks at retrieve's door")
            peek = Arrow([X(13.6), LANES["web"] + 0.15, 0], [X(13.6), LANES["retrieve"] - 0.16, 0], buff=0,
                         color=PORT_C, stroke_width=2.5, tip_length=0.12)
            self.callout(VGroup(serif("a 0.35 s TCP peek at retrieve", 22, PORT_C),
                                serif("only fills one field:", 22, S.WHITE),
                                mono('"retrieval_running": true', 20, OK_C)).arrange(DOWN, buff=0.08,
                                                                                     aligned_edge=LEFT))
            self.play(GrowArrow(peek), run_time=0.5)
            vo.wait_until("If retrieve died later")
            rgroup = VGroup(self.r1, r2, r3)
            dead = mark_bad(0.2).move_to([X(13.5), LANES["retrieve"], 0]).set_z_index(7)
            self.play(rgroup.animate.set_fill(S.GREY_DARK, 0.6).set_stroke(S.GREY_DARK), FadeIn(dead),
                      FadeOut(t3), run_time=0.6)
            vo.wait_until("web would stay healthy")
            self.play(Flash(t2, color=OK_C), Indicate(t2, color=OK_C), run_time=0.7)
            vo.wait_until("and that field would simply say false")
            false = mono('"retrieval_running": false', 20, ERR_C).move_to(self.co[2], aligned_edge=LEFT)
            self.play(Transform(self.co[2], false), run_time=0.5)
            vo.wait_until("Web waits for retrieve only once")
            self.play(rgroup.animate.set_fill(CONT_C, 0.35).set_stroke(CONT_C), FadeOut(dead), FadeIn(t3),
                      FadeOut(peek), run_time=0.5)
            self.callout(VGroup(mono("depends_on:", 20, S.WHITE), mono("  condition: service_healthy", 20, S.WHITE),
                                serif("= waits once, at the start", 22, QUESTION_C)).arrange(DOWN, buff=0.08,
                                                                                            aligned_edge=LEFT))
            self.play(Indicate(hold, color=QUESTION_C, scale_factor=1.0), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- station 8: --wait returns
        with self.voiceover(SAY[3 + 1]) as vo:
            r4 = bar("retrieve", 13.6, 16, CONT_C, 0.35)
            w2 = bar("web", 13.6, 16, CONT_C, 0.35)
            self.sweep(15.5, 1.0, GrowFromEdge(r4, LEFT), GrowFromEdge(w2, LEFT))
            wl = Line([X(15.5), 1.12, 0], [X(15.5), AXIS_Y, 0], color=QUESTION_C, stroke_width=4)
            wlab = mono("--wait returns", 20, QUESTION_C).move_to([X(15.5) - 1.15, LANES["host"], 0])
            self.remove(self.cursor)
            self.play(FadeIn(wl), FadeIn(wlab), FadeOut(laplab), run_time=0.5)
            self.callout(self.lines(["--wait: no terminal back", "until every box says yes."]))
            vo.wait_until("Before your change")
            chips = VGroup(born_on("10-04", "Nadir", "retrieve probe"),
                           born_on("10-19", "Nadir", "service_healthy"),
                           born_on("11-23", "Conny", "web probe")).arrange(DOWN, buff=0.1,
                                                                                    aligned_edge=LEFT)
            self.play(FadeOut(tags), run_time=0.3)
            self.callout(chips)
            self.play(chips.animate.move_to([4.25, 2.45, 0]), run_time=0.3)
            vo.wait_until("Now it returns with two addresses")
            term = ipanel(["UI:  http://localhost:8765", "API: http://localhost:8080/docs",
                               "Logs: docker compose logs -f    Stop: just down"], size=20, colors={0: OK_C, 1: OK_C})
            term.move_to(self.code).align_to(self.code, LEFT).align_to(self.code, UP)
            self.play(FadeOut(self.hbox), FadeOut(src), ReplacementTransform(self.code, term), run_time=0.7)
            vo.wait_until("And notice the lane that stayed dark")
            dark = serif("dark all the way: no call to AWS at all", 22, AWS_C)
            dark.move_to([1.6, LANES["first AWS call"], 0])
            dark.add_background_rectangle(color=S.BG, opacity=1, buff=0.08)
            self.play(Indicate(awsline, color=AWS_C, scale_factor=1.0), FadeIn(dark), run_time=0.8)
            vo.wait_until("no call to AWS at all")
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # PONDER P4 (8 s)
        card = pause_and_ponder(self, "just up says healthy.\nYour first question fails: 'Token has expired'.\n"
                                      "Contradiction?", seconds=8)
        self.play(FadeOut(card), run_time=0.5)

        # 5 ---------------------------------------------------------------- the answer
        with self.voiceover(SAY[5]) as vo:
            ans = answer_card("No. Health checks never call AWS. The sign-in was checked once,\n"
                              "on the laptop, and an 8-hour session can run out between two commands (E5).",
                              width=12.4, size=26).move_to([0, 2.4, 0])
            self.play(FadeIn(ans, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("Healthy means listening")
            hm = serif("healthy = listening", 34, OK_C).move_to([0, 0.95, 0])
            self.play(Write(hm), run_time=0.8)
            vo.wait_until("It does not mean")
            items = VGroup(serif("your sign-in is still valid", 26, S.GREY),
                           serif("the knowledge base exists", 26, S.GREY),
                           serif("Nova will answer", 26, S.GREY)).arrange(DOWN, buff=0.18).move_to([0, -0.5, 0])
            nots = VGroup()
            for it, a in zip(items, ("your sign-in is still valid", "the knowledge base exists", "Nova will answer")):
                vo.wait_until(a)
                s = strike(it, ERR_C, 3)
                self.play(FadeIn(it), Create(s), run_time=0.4)
                nots.add(s)
            vo.wait_until("Those are checked at the first question")
            first = serif("→ checked at the first question, by design", 26, AWS_C).move_to([0, -1.75, 0])
            self.play(FadeIn(first), run_time=0.5)
            vo.wait_until("Sessions last eight hours")
            sso = ipanel(["$ aws sso login --profile careonex-team"], size=22).move_to([0, -2.6, 0])
            tn = evidence_tag("notes", "README.md:142").next_to(sso, DOWN, buff=0.15)
            self.play(FadeIn(sso), FadeIn(tn), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
