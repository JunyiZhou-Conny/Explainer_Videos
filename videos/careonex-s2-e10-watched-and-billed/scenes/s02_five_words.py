"""S02 · Diary, thermometer, smoke detector (FiveWords).

1-4. Five cards dealt one by one: each first big (icon animating its job, definition, our object), then shrunk into
     its slot: log → metric → alarm → notification on the top row, dashboard under the metric. Arrows snap in data
     order and a token runs log → metric → alarm → notification, and metric → dashboard. Caption under all.
5.   The three questions from S01 attach to their sources: answered? → load balancer metrics (AWS built in),
     trained well? → SageMaker metrics (E7's twin trick), answered well? → our own metrics (glowing). TEAM NOTES.
6-7. Quick check q1 over the five icons; the answer card replaces it and the Log icon flashes.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ALARMS, AWS_BOX_C, CONT_C, DASHBOARD, ERR_C, LOG_GROUP, METRICS, NAMESPACE, NARRATION, OK_C,
                    QUESTION_C, SNS_TOPIC, STATE_C, answer_card, chip, envelope, evidence_tag, inbox, mail_tray, mono,
                    quick_check, sans, serif, set_state, smoke_detector, state_word)

SAY = NARRATION["S02"]
ROW_Y = 1.75
SLOTS = {"log": (-5.1, ROW_Y), "metric": (-1.7, ROW_Y), "alarm": (1.7, ROW_Y), "notification": (5.1, ROW_Y),
         "dashboard": (-1.7, -0.75)}
MINI_W, MINI_H = 2.9, 1.75
BIG_CENTER = np.array([0, -1.45, 0])


# ------------------------------------------------------------------ icons (built around the origin, ~1 unit tall)
def diary_icon(color=S.WHITE) -> VGroup:
    page = Rectangle(width=0.8, height=1.0, stroke_color=color, stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
    spine = Line(page.get_corner(UL), page.get_corner(DL), color=color, stroke_width=5)
    lines = VGroup(*[Line([-0.25, 0.3 - 0.17 * k, 0], [0.3, 0.3 - 0.17 * k, 0], color=S.GREY, stroke_width=2.5)
                     for k in range(4)])
    g = VGroup(page, spine, lines)
    g.lines = lines
    return g


def thermo_icon(color=AWS_BOX_C) -> VGroup:
    tube = RoundedRectangle(width=0.2, height=0.8, corner_radius=0.1, stroke_color=color, stroke_width=2.5)
    bulb = Circle(radius=0.15, stroke_color=color, stroke_width=2.5).set_fill(ERR_C, 0.9)
    bulb.next_to(tube, DOWN, buff=-0.06)
    merc = Rectangle(width=0.08, height=0.35, stroke_width=0).set_fill(ERR_C, 0.9)
    merc.align_to(tube, DOWN).shift(UP * 0.02).set_x(tube.get_x())
    th = VGroup(tube, bulb, merc)
    ax = VGroup(Line([0, 0, 0], [0, 0.85, 0], color=S.GREY, stroke_width=2),
                Line([0, 0, 0], [1.0, 0, 0], color=S.GREY, stroke_width=2))
    pts = [[0.08, 0.25, 0], [0.3, 0.45, 0], [0.5, 0.3, 0], [0.7, 0.6, 0], [0.92, 0.5, 0]]
    trace = VMobject(stroke_color=color, stroke_width=3).set_points_as_corners([np.array(p) for p in pts])
    chart = VGroup(ax, trace).next_to(th, RIGHT, buff=0.2).align_to(th, DOWN)
    g = VGroup(th, chart).move_to(ORIGIN)
    g.merc, g.trace, g.tube = merc, trace, tube
    return g


def alarm_icon() -> VGroup:
    return smoke_detector(None, "OK", radius=0.45)


def notify_icon() -> VGroup:
    tray = Polygon([-0.5, 0.2, 0], [-0.38, -0.2, 0], [0.38, -0.2, 0], [0.5, 0.2, 0], stroke_color=AWS_BOX_C,
                   stroke_width=3).set_fill(AWS_BOX_C, 0.1)
    env = envelope(0.5, 0.32).move_to(tray.get_center() + UP * 0.05)
    box = inbox(None, 0.45).next_to(tray, RIGHT, buff=0.35)
    g = VGroup(tray, env, box).move_to(ORIGIN)
    g.env, g.tray, g.box = env, tray, box
    return g


def dash_icon(color=AWS_BOX_C) -> VGroup:
    frame = RoundedRectangle(width=1.5, height=0.85, corner_radius=0.1, stroke_color=color, stroke_width=2.5)
    gauges = VGroup()
    for k in range(3):
        c = frame.get_center() + RIGHT * (k - 1) * 0.45 + DOWN * 0.12
        arc = Arc(radius=0.18, start_angle=0, angle=PI, color=color, stroke_width=2.5).move_arc_center_to(c)
        nd = Line(c, c + 0.15 * np.array([np.cos(PI * (0.3 + 0.2 * k)), np.sin(PI * (0.3 + 0.2 * k)), 0]),
                  color=S.WHITE, stroke_width=2.5)
        gauges.add(VGroup(arc, nd))
    g = VGroup(frame, gauges)
    g.gauges = gauges
    return g


ICONS = {"log": diary_icon, "metric": thermo_icon, "alarm": alarm_icon, "notification": notify_icon,
         "dashboard": dash_icon}
TERM_C = {"log": S.WHITE, "metric": AWS_BOX_C, "alarm": AWS_BOX_C, "notification": AWS_BOX_C, "dashboard": AWS_BOX_C}
NICK = {"log": "diary", "metric": "thermometer", "alarm": "smoke detector", "notification": "the shout",
        "dashboard": "wall of gauges"}


def big_card(key: str, definition: str, objects: list[VGroup]) -> VGroup:
    icon = ICONS[key]().scale(1.5)
    head = VGroup(sans(key.upper(), 32, TERM_C[key]), serif(f"· {NICK[key]}", 28, S.GREY)).arrange(RIGHT, buff=0.2)
    body = VGroup(head, serif(definition, 26, S.WHITE), *objects).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    inner = VGroup(icon, body).arrange(RIGHT, buff=0.5)
    bg = RoundedRectangle(width=max(9.0, inner.width + 0.6), height=inner.height + 0.5, corner_radius=0.15,
                          stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 0.96)
    inner.move_to(bg)
    g = VGroup(bg, inner).move_to(BIG_CENTER)
    g.icon, g.body, g.bg = icon, body, bg
    return g


def mini_card(key: str, obj: str) -> VGroup:
    icon = ICONS[key]()
    if icon.height > 0.75:
        icon.scale_to_fit_height(0.75)
    term = sans(key, 26, TERM_C[key])
    o = mono(obj, 20, S.GREY)
    inner = VGroup(icon, term, o).arrange(DOWN, buff=0.1)
    bg = RoundedRectangle(width=MINI_W, height=MINI_H, corner_radius=0.12, stroke_color=S.GREY_DARK,
                          stroke_width=2).set_fill(S.GREY_DARKER, 1)
    inner.move_to(bg)
    g = VGroup(bg, inner).move_to([*SLOTS[key], 0])
    g.icon, g.bg = icon, bg
    return g


class FiveWords(VoiceScene):
    def deal(self, big: VGroup, mini: VGroup):
        """Shrink a big card into its slot: the icon flies, the rest swaps."""
        self.play(ReplacementTransform(big.icon, mini.icon), FadeOut(VGroup(big.bg, big.body)),
                  FadeIn(VGroup(mini.bg, *[m for m in mini[1] if m is not mini.icon])), run_time=0.8)
        self.bring_to_front(mini.icon)

    def construct(self):
        minis = {}
        # 1 ---------------------------------------------------------------- log: a diary
        with self.voiceover(SAY[0]) as vo:
            ttl = serif("five words that sound alike", 32, S.WHITE).move_to([0, 3.2, 0])
            self.play(FadeIn(ttl, shift=DOWN * 0.1), run_time=0.6)
            slots = VGroup(*[RoundedRectangle(width=MINI_W, height=MINI_H, corner_radius=0.12,
                                              stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(opacity=0)
                             .move_to([*SLOTS[k], 0]) for k in ("log", "metric", "alarm", "notification")])
            self.play(LaggedStart(*[Create(s) for s in slots], lag_ratio=0.15), run_time=0.8)
            vo.wait_until("A log is a diary")
            big = big_card("log", "a line of text with a time, kept in a log group",
                           [mono(LOG_GROUP, 20, S.GREY),
                            VGroup(chip("30 days", S.GREY, size=20), evidence_tag("notes")).arrange(RIGHT, buff=0.2)])
            for ln in big.icon.lines:
                ln.set_opacity(0)
            self.play(FadeIn(big.bg), FadeIn(big.icon), FadeIn(big.body[:2]), run_time=0.7)
            vo.wait_until("Every line is a sentence")
            for ln in big.icon.lines:
                ln.set_opacity(1)
            self.play(LaggedStart(*[Create(ln) for ln in big.icon.lines], lag_ratio=0.4), run_time=1.6)
            vo.wait_until("Ours live in one log group")
            self.play(FadeIn(big.body[2], shift=UP * 0.1), run_time=0.6)
            vo.wait_until("each line is kept thirty days")
            self.play(FadeIn(big.body[3], shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 1.0))
            minis["log"] = mini_card("log", "log group · 30 d")
            self.deal(big, minis["log"])

        # 2 ---------------------------------------------------------------- metric: a thermometer
        with self.voiceover(SAY[1]) as vo:
            big = big_card("metric", "a named number over time, cut by labels",
                           [mono(f"{NAMESPACE} · RerankLatency", 20, CONT_C),
                            mono("RerankMode=cross_encoder", 20, AWS_BOX_C),
                            VGroup(chip("15 months, rolled up", S.GREY, size=20), evidence_tag("notes")
                                   ).arrange(RIGHT, buff=0.2)])
            vo.wait_until("A metric is a thermometer")
            tr = big.icon.trace
            self.play(FadeIn(big.bg), FadeIn(VGroup(*[m for m in big.icon if m is not big.icon[1]])),
                      FadeIn(big.icon[1][0]), FadeIn(big.body[:2]), run_time=0.7)
            vo.wait_until("It is one named number")
            m0 = big.icon.merc
            self.play(m0.animate.stretch(1.8, 1, about_edge=DOWN), Create(tr), run_time=1.6)
            self.play(m0.animate.stretch(0.7, 1, about_edge=DOWN), run_time=0.5)
            vo.wait_until("Ours live in a namespace")
            self.play(FadeIn(big.body[2:4], shift=UP * 0.1), run_time=0.6)
            vo.wait_until("and they're kept for fifteen months")
            self.play(FadeIn(big.body[4], shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 1.0))
            minis["metric"] = mini_card("metric", NAMESPACE)
            self.deal(big, minis["metric"])

        # 3 ---------------------------------------------------------------- alarm: a smoke detector
        with self.voiceover(SAY[2]) as vo:
            states = VGroup(*[state_word(s, 20) for s in ("OK", "ALARM", "INSUFFICIENT_DATA")]).arrange(RIGHT, buff=0.15)
            big = big_card("alarm", "a rule on a metric with three states",
                           [mono(ALARMS[1][0], 20, AWS_BOX_C), states])
            vo.wait_until("An alarm is a smoke detector")
            self.play(FadeIn(big.bg), FadeIn(big.icon), FadeIn(big.body[:2]), run_time=0.7)
            vo.wait_until("It's a rule on a metric")
            self.play(FadeIn(big.body[2]), run_time=0.4)
            vo.wait_until("with three states")
            det = big.icon
            for st, chipm in zip(("OK", "ALARM", "INSUFFICIENT_DATA"), states):
                self.play(Transform(det.lights, set_state(det, st)), FadeIn(chipm, scale=0.8), run_time=0.45)
            self.play(Transform(det.lights, set_state(det, "OK")), run_time=0.3)
            vo.wait_until("It shouts")
            self.play(Transform(det.lights, set_state(det, "ALARM")), det.disc.animate.set_stroke(ERR_C), run_time=0.3)
            rings = VGroup(*[Arc(radius=r, start_angle=-PI / 4, angle=PI / 2, color=ERR_C, stroke_width=3)
                             .move_arc_center_to(det.disc.get_center()) for r in (0.85, 1.05)])
            rings2 = rings.copy().rotate(PI, about_point=det.disc.get_center())
            self.play(FadeIn(rings, scale=0.7), FadeIn(rings2, scale=0.7), run_time=0.4)
            self.play(FadeOut(rings, scale=1.3), FadeOut(rings2, scale=1.3), run_time=0.4)
            self.play(Transform(det.lights, set_state(det, "OK")), det.disc.animate.set_stroke(AWS_BOX_C),
                      run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 1.0))
            minis["alarm"] = mini_card("alarm", "3 alarms")
            self.deal(big, minis["alarm"])

        # 4 ---------------------------------------------------------------- notification, dashboard, data order
        with self.voiceover(SAY[3]) as vo:
            big = big_card("notification", "what the alarm does",
                           [VGroup(sans("SNS topic", 22, AWS_BOX_C), mono(SNS_TOPIC, 22, AWS_BOX_C),
                                   serif("→ e-mail to the team", 24, S.WHITE)).arrange(RIGHT, buff=0.15)])
            vo.wait_until("The notification is the shout")
            self.play(FadeIn(big), run_time=0.7)
            vo.wait_until("Our alarms post to a mailing list")
            env = big.icon.env
            start = env.get_center()
            for _ in range(2):
                self.play(env.animate.move_to(big.icon.box[1].get_center()).scale(0.6), run_time=0.7)
                self.play(Indicate(big.icon.box, color=S.WHITE), run_time=0.4)
                env.move_to(start).scale(1 / 0.6)
            self.wait(max(0.1, vo.time_until("And a dashboard") - 0.9))
            minis["notification"] = mini_card("notification", SNS_TOPIC)
            self.deal(big, minis["notification"])
            big = big_card("dashboard", "a saved page of graphs", [mono(DASHBOARD, 22, S.WHITE)])
            vo.wait_until("And a dashboard")
            self.play(FadeIn(big), run_time=0.6)
            self.play(*[Rotate(g[1], 0.6 * (-1) ** k, about_point=g[0].get_arc_center(), rate_func=there_and_back)
                        for k, g in enumerate(big.icon.gauges)], run_time=1.0)
            self.wait(max(0.1, vo.time_until("Data flows") - 0.9))
            minis["dashboard"] = mini_card("dashboard", DASHBOARD)
            self.deal(big, minis["dashboard"])
            self.remove(slots)
            vo.wait_until("Data flows")
            order = ["log", "metric", "alarm", "notification"]
            arrows = {}
            for a, b in zip(order, order[1:]):
                arrows[(a, b)] = Arrow(minis[a].bg.get_right(), minis[b].bg.get_left(), buff=0.03, color=S.WHITE,
                                       stroke_width=4, max_tip_length_to_length_ratio=0.5, tip_length=0.16)
            arrows[("metric", "dashboard")] = Arrow(minis["metric"].bg.get_bottom(), minis["dashboard"].bg.get_top(),
                                                    buff=0.03, color=S.WHITE, stroke_width=4, tip_length=0.18)
            self.play(LaggedStart(*[GrowArrow(a) for a in arrows.values()], lag_ratio=0.2), run_time=1.0)
            tok = Dot(radius=0.11, color=QUESTION_C).set_z_index(8)
            hops = [("Our log lines become metrics", "log", "metric"), ("metrics trip alarms", "metric", "alarm"),
                    ("alarms send notifications", "alarm", "notification"),
                    ("and the dashboard draws", "metric", "dashboard")]
            for anchor, a, b in hops:
                vo.wait_until(anchor)
                tok.move_to(minis[a].bg.get_center())
                self.add(tok)
                self.play(tok.animate.move_to(minis[b].bg.get_center()), Indicate(minis[b].bg, color=QUESTION_C),
                          run_time=0.7)
                self.remove(tok)
            cap = serif("you read a diary; you graph a thermometer; a smoke detector shouts", 26, S.GREY)
            cap.move_to([0, -2.55, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the three questions attach
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.5)
            rows = {}
            spec = [("Answered?", "load balancer metrics", "built in by AWS", AWS_BOX_C, 1.7),
                    ("Answered well?", "our own metrics", "we had to print them", CONT_C, 0.2),
                    ("Trained well?", "SageMaker metrics", "E7's twin trick", AWS_BOX_C, -1.3)]
            for q, src, note, col, y in spec:
                lab = serif(q, 32, S.WHITE).move_to([-4.9, y, 0])
                th = thermo_icon(col).scale(0.75).move_to([-1.5, y, 0])
                txt = VGroup(sans(src, 26, col), serif(note, 24, S.GREY)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
                txt.next_to(th, RIGHT, buff=0.35)
                arr = Arrow(lab.get_right(), th.get_left(), buff=0.15, color=S.GREY, stroke_width=3, tip_length=0.16)
                rows[q] = (lab, arr, th, txt)
            vo.wait_until("Now attach the three questions")
            self.play(LaggedStart(*[FadeIn(rows[q][0], shift=RIGHT * 0.2) for q, *_ in spec], lag_ratio=0.2),
                      run_time=0.9)
            for anchor, q in [("AWS measures that", "Answered?"), ("That's the twin trick", "Trained well?"),
                              ("But answered well?", "Answered well?")]:
                vo.wait_until(anchor)
                lab, arr, th, txt = rows[q]
                self.play(GrowArrow(arr), FadeIn(th), FadeIn(txt, shift=LEFT * 0.2), run_time=0.7)
                if q == "Answered?":
                    self.play(th.merc.animate.stretch(1.6, 1, about_edge=DOWN), run_time=0.5)
            vo.wait_until("Nobody at AWS knows")
            lab, arr, th, txt = rows["Answered well?"]
            aw = VGroup(chip("AWS", AWS_BOX_C, size=20, mono_font=False), mono('"fallback"?', 22, AWS_BOX_C))
            aw.arrange(RIGHT, buff=0.15).next_to(txt, RIGHT, buff=0.3)
            self.play(FadeIn(aw), run_time=0.4)
            self.play(Wiggle(aw, n_wiggles=3), run_time=0.7)
            vo.wait_until("That number we had to make")
            glow = SurroundingRectangle(VGroup(lab, txt), color=CONT_C, buff=0.08, corner_radius=0.1, stroke_width=3)
            src = VGroup(mono("monitoring.md:9-28", 20, S.GREY), evidence_tag("notes")).arrange(RIGHT, buff=0.2)
            src.move_to([0, -2.7, 0])
            self.play(Create(glow), FadeIn(src), th.merc.animate.set_fill(CONT_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- quick check
        with self.voiceover(SAY[5]) as vo:
            self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.4)
            keys = ["log", "metric", "alarm", "notification", "dashboard"]
            five = VGroup()
            for k in keys:
                ic = ICONS[k]()
                ic.scale_to_fit_height(0.7) if ic.height > 0.7 else None
                five.add(VGroup(ic, sans(k, 24, TERM_C[k])).arrange(DOWN, buff=0.15))
            five.arrange(RIGHT, buff=0.7).move_to([0, 1.9, 0])
            qc = quick_check("The alarm went off.\nWhich of the five do you open to learn why?", width=9.0, size=28)
            qc.move_to([0, -0.9, 0])
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in five], lag_ratio=0.1),
                      FadeIn(qc, scale=0.95), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- answer: the log
        with self.voiceover(SAY[6]) as vo:
            ans = answer_card("The log: the diary says why; the metric only says how much.", width=11.0, size=28)
            ans.move_to([0, -0.9, 0])
            self.play(FadeOut(qc), FadeIn(ans, scale=0.95),
                      *[f.animate.fade(0.7) for f in five[1:]], run_time=0.6)
            self.play(Circumscribe(five[0], color=QUESTION_C), five[0].animate.scale(1.25), run_time=1.0)
            vo.wait_until("The metric only says")
            self.play(Indicate(five[1], color=AWS_BOX_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in list(self.mobjects)], run_time=0.6)
