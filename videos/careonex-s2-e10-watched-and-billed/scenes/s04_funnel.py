"""S04 · The funnel: EMF.

1. Three strips leave the log group for the EMF funnel: the human line (starts with INFO) and the access line bounce
   off the lip; the machine line goes in, its _aws block works as a stencil and punches four gauges out.
2. The real record (MEASURED, 497 bytes, timestamp masked); the late twin's values replace it in RED; the three
   ride-along fields stay in the diary.
3. emit(): print, not logging; enabled(): CAREONEX_EMF must be exactly "1" (spaces ignored, "true" prints nothing).
4. Dimension: one RerankLatency gauge splits into one line per RerankMode value; alarms.sh names the value.
5. The question is never a label (RED ✗, GOLD fan of billed metrics); where its 80 characters do go. PONDER P1.
6. Answer; four paths that never print a machine line; no SDK, no permission; E7's twin: same trick, other format.
"""

from manim import *

from explainer.scene import VoiceScene
from common import *  # noqa: F401,F403
from common import (AWS_C, CONT_C, DIMENSION, DIM_VALUE, EMF_BYTES, EMF_C, ERR_C, GUESS_C, HOP_C, LIB_C, METRICS,
                    MONEY_C, NARRATION, OK_C, QUESTION, QUESTION_C, S, STDERR_C, STDOUT_C, chip, cloud, coin,
                    evidence_tag, funnel, gauge, inferred, laptop, log_cylinder, mark_ok, mono, no_mark,
                    p1_tracker, pause_and_ponder, sans, serif, speech_bubble, sticky, text_panel, answer_card)

SAY = NARRATION["S04"]
SZ = 20                       # never below 20 pt
CHAR_W = 0.1668 * SZ / 20     # DejaVu Sans Mono advance per character


def paint(row, s: str, sub: str, color: str, start: int = 0):
    """Colour the glyphs of substring `sub` of row string `s` (Text drops whitespace glyphs)."""
    i = s.index(sub, start)
    a = len("".join(s[:i].split()))
    b = a + len("".join(sub.split()))
    row[a:b].set_color(color)
    return row[a:b]


def glyphs(row, s: str, sub: str, start: int = 0):
    i = s.index(sub, start)
    a = len("".join(s[:i].split()))
    return row[a:a + len("".join(sub.split()))]


def code_box(lines, size=SZ, t2c=None, pad=0.22):
    """Monospace rows on a dark panel, keeping leading indentation (Text drops leading spaces)."""
    cw = 0.1668 * size / 20
    rows = VGroup(*[Text(ln.strip(" "), font="DejaVu Sans Mono", font_size=size, color=S.WHITE,
                         t2c={k: v for k, v in (t2c or {}).items() if k in ln}) for ln in lines])
    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.12 * size / 22)
    for r, ln in zip(rows, lines):
        r.shift(RIGHT * cw * (len(ln) - len(ln.lstrip(" "))))
    bg = RoundedRectangle(width=rows.width + 2 * pad, height=rows.height + 2 * pad, corner_radius=0.14,
                          stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def strip(lines, stream="stderr", t2c=None):
    """A short log strip with a stream-coloured left edge."""
    p = text_panel(lines, size=SZ, t2c=t2c, border=S.GREY_DARK, pad=0.16)
    edge = Line(p.bg.get_corner(UL) + RIGHT * 0.04, p.bg.get_corner(DL) + RIGHT * 0.04,
                color=STDERR_C if stream == "stderr" else STDOUT_C, stroke_width=7)
    g = VGroup(p, edge)
    g.panel = p
    return g


# the real record (checks/e10_facts.sh), wrapped for 20 pt; rows 8-11 change for the late twin
REC = ['{"_aws": {"Timestamp": <EPOCH_MS>,',
       '  "CloudWatchMetrics": [{"Namespace": "CareOneX/Retrieve",',
       '    "Dimensions": [["RerankMode"]],',
       '    "Metrics": [{"Name": "SearchLatency", "Unit": "Milliseconds"},',
       '                {"Name": "RerankLatency", "Unit": "Milliseconds"},',
       '                {"Name": "RerankFallback", "Unit": "Count"},',
       '                {"Name": "Lookups", "Unit": "Count"}]}]},',
       ' "RerankMode": "cross_encoder",',
       ' "SearchLatency": 442, "RerankLatency": 419,',
       ' "RerankFallback": 0, "Lookups": 1,',
       ' "RerankStatus": "used", "RerankError": null,',
       ' "Passages": 3}']
LATE_ROWS = {8: ' "SearchLatency": 442, "RerankLatency": 1003,',
             9: ' "RerankFallback": 1, "Lookups": 1,',
             10: ' "RerankStatus": "fallback",',
             11: ' "RerankError": "timeout: over 1000 ms", "Passages": 3}'}

EMIT_SHOW = ['def emit(result: Any) -> None:',
             '    """Print the record on a line of its own when CAREONEX_EMF=1.',
             '    print, not logging: a logger prefix such as \'INFO:...\'',
             '    stops CloudWatch from parsing the line."""',
             '    if not enabled():',
             '        return',
             '    try:',
             '        print(json.dumps(emf_record(result)), flush=True)',
             '    except Exception as exc:  # monitoring must never break a lookup',
             '        log.warning("EMF record not written: %s", exc)']
ENABLED_SHOW = ['def enabled() -> bool:',
                '    return os.environ.get(ENV, "").strip() == "1"']
KW = {"def ": "#FC6255", "return": "#FC6255", "if ": "#FC6255", "try:": "#FC6255", "except": "#FC6255",
      "None": GUESS_C}


def gold_coin():
    c = Circle(radius=0.15, stroke_color=MONEY_C, stroke_width=2).set_fill(MONEY_C, 0.6)
    return VGroup(c, sans("$", SZ, S.BG).move_to(c))


class TheFunnel(VoiceScene):
    def construct(self):
        trk = p1_tracker("funnel", size=SZ).shift(DOWN * 0.26)
        self.add(trk)

        # 1 ---------------------------------------------------------------- the funnel and the stencil
        with self.voiceover(SAY[0]) as vo:
            cyl = log_cylinder("CloudWatch Logs", "log group", width=2.8, height=1.5, size=22).move_to([-5.0, 1.0, 0])
            fun = funnel("EMF extractor (CloudWatch Logs)", width=3.2, height=2.2, size=SZ).move_to([1.2, 0.75, 0])
            self.play(FadeIn(cyl), run_time=0.6)
            self.play(FadeIn(fun, shift=DOWN * 0.2), run_time=0.8)
            human = strip(["INFO … retrieve 442ms …"], "stderr")
            access = strip(['"POST /retrieve HTTP/1.1" 200'], "stdout")
            emf = strip(['{"_aws": {… Metrics: 4 names …},',
                         ' "SearchLatency": 442,', ' "RerankLatency": 419,',
                         ' "RerankFallback": 0,', ' "Lookups": 1, …}'], "stdout",
                        t2c={m: CONT_C for m in METRICS})
            emf_aws = SurroundingRectangle(emf.panel.rows[0], color=EMF_C, buff=0.06, stroke_width=2.5)
            emf_g = VGroup(emf, emf_aws)
            for s in (human, access, emf_g):
                s.next_to(cyl, DOWN, buff=0.35).align_to(cyl, LEFT)
            human.set_y(-1.0)
            access.set_y(-1.0)
            emf_g.next_to(cyl, DOWN, buff=0.3).align_to(cyl, LEFT)
            lip = fun.mouth.get_center() + UP * 0.25
            vo.wait_until("The human line")
            # human line: out of the cylinder, onto the lip, bounces off
            self.play(FadeIn(human, shift=RIGHT * 0.4), run_time=0.5)
            self.play(human.animate.next_to(fun.mouth.get_left(), LEFT, buff=0.02).shift(DOWN * 0.3), run_time=0.7, rate_func=rush_into)
            why = sans("starts with INFO", SZ, STDERR_C).next_to(fun[0], RIGHT, buff=0.3)
            self.play(human.animate.shift(LEFT * 1.2 + DOWN * 1.2).rotate(0.25), FadeIn(why), run_time=0.6,
                      rate_func=rush_from)
            self.play(FadeOut(human, shift=LEFT * 0.5 + DOWN * 0.3), run_time=0.4)
            vo.wait_until("The access line")
            self.play(FadeIn(access, shift=RIGHT * 0.4), run_time=0.4)
            self.play(access.animate.next_to(fun.mouth.get_left(), LEFT, buff=0.02).shift(DOWN * 0.3), run_time=0.6, rate_func=rush_into)
            self.play(access.animate.shift(LEFT * 0.9 + DOWN * 1.3).rotate(-0.25), run_time=0.5, rate_func=rush_from)
            self.play(FadeOut(access, shift=LEFT * 0.4), FadeOut(why), run_time=0.4)
            vo.wait_until("The machine line")
            self.play(FadeIn(emf_g, shift=RIGHT * 0.4), run_time=0.4)
            self.play(emf_g.animate.move_to(fun[0].get_center() + DOWN * 0.1), run_time=0.9)
            vo.wait_until("is a stencil")
            self.play(Indicate(emf_aws, color=EMF_C, scale_factor=1.05), run_time=0.8)
            # four gauges along the bottom
            vals = ["442", "419", "0", "1"]
            gs = VGroup(*[gauge(m, v, dim=None, radius=0.42, size=SZ) for m, v in zip(METRICS, vals)])
            gs.arrange(RIGHT, buff=0.55).move_to([1.2, -2.25, 0])
            vo.wait_until("Search latency")
            spout = fun.spout
            emf_lines = [' "SearchLatency": 442,', ' "RerankLatency": 419,', ' "RerankFallback": 0,',
                         ' "Lookups": 1, …}']
            for i, row in enumerate(emf.panel.rows[1:]):
                val = glyphs(row, emf_lines[i], vals[i], emf_lines[i].index(":"))
                tok = mono(vals[i], 24, S.WHITE).move_to(val)
                hl = SurroundingRectangle(row, color=CONT_C, buff=0.03, stroke_width=2)
                self.play(Create(hl), run_time=0.25)
                path = VMobject().set_points_as_corners([tok.get_center(), spout + UP * 0.1, spout + DOWN * 0.3,
                                                         gs[i].dial.get_center() + UP * 0.25])
                self.play(MoveAlongPath(tok, path), FadeOut(hl), run_time=0.8, rate_func=smooth)
                self.play(FadeIn(gs[i], scale=0.6), FadeOut(tok), run_time=0.4)
            dimtag = chip(f"each tagged {DIMENSION}={DIM_VALUE}", AWS_C, size=SZ, fill=0.08).move_to([-3.2, -1.05, 0])
            self.play(FadeIn(dimtag), Transform(trk, p1_tracker("four metrics", size=SZ).shift(DOWN * 0.26)), run_time=0.6)
            note = inferred("extraction = CloudWatch's documented EMF behaviour, not in our repo", size=SZ)
            note.move_to([0, -3.35, 0])
            self.play(FadeIn(note), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(cyl, fun, emf_g, gs, dimtag, note)), run_time=0.6)

        # 2 ---------------------------------------------------------------- the real record, and the red 1
        with self.voiceover(SAY[1]) as vo:
            rec = code_box(REC, size=SZ, t2c={m: CONT_C for m in METRICS})
            rows = rec.rows
            for i in (1, 2, 7):
                paint(rows[i], REC[i], "RerankMode" if i != 1 else "CareOneX/Retrieve",
                      AWS_C if i != 1 else S.WHITE)
            paint(rows[0], REC[0], "<EPOCH_MS>", QUESTION_C)
            unders = VGroup()
            for i, m in [(3, "SearchLatency"), (4, "RerankLatency"), (5, "RerankFallback"), (6, "Lookups")]:
                gl = glyphs(rows[i], REC[i], m)
                unders.add(Line(gl.get_corner(DL) + DOWN * 0.05, gl.get_corner(DR) + DOWN * 0.05, color=CONT_C,
                                stroke_width=2))
            gl = glyphs(rows[2], REC[2], "RerankMode")
            unders.add(Line(gl.get_corner(DL) + DOWN * 0.05, gl.get_corner(DR) + DOWN * 0.05, color=AWS_C,
                            stroke_width=2))
            edge = Line(rec.bg.get_corner(UL) + RIGHT * 0.04, rec.bg.get_corner(DL) + RIGHT * 0.04, color=STDOUT_C,
                        stroke_width=7)
            aws_box = DashedVMobject(SurroundingRectangle(VGroup(*rows[:7]), buff=0.06, color=EMF_C,
                                                          stroke_width=2.5), num_dashes=60)
            card = VGroup(rec, edge, aws_box, unders).move_to([0, 0.05, 0])
            size_l = VGroup(sans(f"{EMF_BYTES} bytes", SZ, S.WHITE), evidence_tag("measured", None, SZ),
                            mono("one line on standard output", SZ, S.GREY)).arrange(RIGHT, buff=0.3)
            size_l.next_to(rec, DOWN, buff=0.2)
            self.play(FadeIn(card, shift=UP * 0.2), run_time=1.0)
            self.play(FadeIn(size_l), run_time=0.5)
            vo.wait_until("This is its real form")
            late = []
            for i, s in LATE_ROWS.items():
                r = Text(s.strip(" "), font="DejaVu Sans Mono", font_size=SZ, color=S.WHITE,
                         t2c={m: CONT_C for m in METRICS if m in s})
                r.align_to(rows[i], LEFT).align_to(rows[i], UP)
                for sub in ("1003", "fallback", "timeout: over 1000 ms"):
                    if f'"{sub}"' in s or f" {sub}," in s:
                        paint(r, s, sub, ERR_C)
                if i == 9:
                    paint(r, s, "1", ERR_C, s.index(":"))
                late.append((i, r))
            self.play(*[ReplacementTransform(rows[i], r) for i, r in late], run_time=1.2)
            for i, r in late:
                rows.submobjects[i] = r
            red1 = glyphs(rows[9], LATE_ROWS[9], "1", LATE_ROWS[9].index(":"))
            ring = Circle(radius=0.28, color=ERR_C, stroke_width=4).move_to(red1)
            cap = serif("the red 1 from the start, in its real form", 26, ERR_C).next_to(rec, DOWN, buff=0.2)
            self.play(FadeOut(size_l), run_time=0.3)
            self.play(Create(ring), FadeIn(cap, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("Three more fields")
            ride = VGroup(glyphs(rows[10], LATE_ROWS[10], '"RerankStatus"'),
                          glyphs(rows[11], LATE_ROWS[11], '"RerankError"'),
                          glyphs(rows[11], LATE_ROWS[11], '"Passages"'))
            ride_boxes = VGroup(*[SurroundingRectangle(r, color=S.GREY, buff=0.05, stroke_width=2) for r in ride])
            self.play(FadeOut(cap), Create(ride_boxes), run_time=0.7)
            ride_cap = serif("ride along · not metrics", 26, S.GREY).next_to(rec, DOWN, buff=0.2)
            self.play(FadeIn(ride_cap), run_time=0.5)
            vo.wait_until("They stay in the diary")
            cyl2 = log_cylinder("CloudWatch Logs", "30 days", width=2.8, height=1.3, size=22).move_to([5.2, -1.6, 0])
            self.play(FadeIn(cyl2), run_time=0.5)
            whole = VGroup(card, ring, ride_boxes)
            self.play(FadeOut(whole, scale=0.15, target_position=cyl2.get_center()), FadeOut(ride_cap),
                      run_time=1.0)
            rest = serif("searchable · no metric cost", 26, S.WHITE).next_to(cyl2, LEFT, buff=0.4)
            self.play(FadeIn(rest, shift=RIGHT * 0.2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(cyl2, rest)), run_time=0.5)

        # 3 ---------------------------------------------------------------- print, not logging; the switch
        with self.voiceover(SAY[2]) as vo:
            emit = code_box(EMIT_SHOW, size=SZ, t2c=KW).move_to([0, 0.45, 0])
            src = mono("telemetry.py:55-63", SZ, S.GREY).next_to(emit, UP, buff=0.12).align_to(emit, LEFT)
            self.play(FadeIn(emit), FadeIn(src), run_time=0.8)
            pr = SurroundingRectangle(emit.rows[7], color=STDOUT_C, buff=0.06, stroke_width=3)
            self.play(Create(pr), run_time=0.5)
            vo.wait_until("Because the logger")
            doc = SurroundingRectangle(VGroup(*emit.rows[2:4]), color=QUESTION_C, buff=0.06, stroke_width=3)
            bad = VGroup(mono("INFO:", SZ, ERR_C), mono('{"_aws": …}', SZ, S.WHITE)).arrange(RIGHT, buff=0.15)
            bad.next_to(emit, DOWN, buff=0.3)
            badx = serif("not JSON any more", 24, ERR_C).next_to(bad, RIGHT, buff=0.4)
            self.play(Create(doc), FadeIn(bad), run_time=0.7)
            self.play(FadeIn(badx), Indicate(bad[0], color=ERR_C), run_time=0.7)
            vo.wait_until("And it only prints")
            self.play(FadeOut(VGroup(emit, src, pr, doc, bad, badx)), run_time=0.5)
            en = code_box(ENABLED_SHOW, size=24, t2c=KW).move_to([0, 1.7, 0])
            en_src = mono("telemetry.py:31-32", SZ, S.GREY).next_to(en, UP, buff=0.12).align_to(en, LEFT)
            self.play(FadeIn(en), FadeIn(en_src), run_time=0.6)
            st = VGroup(sticky("CAREONEX_EMF", "1", size=22), sticky("CAREONEX_EMF", '" 1 "', size=22),
                        sticky("CAREONEX_EMF", "true", size=22)).arrange(RIGHT, buff=1.0).move_to([0, -0.4, 0])
            out_line = mono('{"_aws": …} printed', SZ, S.WHITE)
            self.play(FadeIn(st[0], shift=UP * 0.2), run_time=0.4)
            ok0 = mark_ok(0.3).next_to(st[0], DOWN, buff=0.25)
            out0 = out_line.copy().next_to(ok0, DOWN, buff=0.15)
            self.play(Create(ok0), FadeIn(out0), Indicate(en.rows[1], color=OK_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("Spaces are ignored")
            self.play(FadeIn(st[1], shift=UP * 0.2), run_time=0.4)
            ok1 = mark_ok(0.3).next_to(st[1], DOWN, buff=0.25)
            self.play(Create(ok1), run_time=0.4)
            vo.wait_until("the word true")
            self.play(FadeIn(st[2], shift=UP * 0.2), run_time=0.4)
            x2 = no_mark(0.5).move_to(st[2])
            n2 = serif("prints nothing", 24, ERR_C).next_to(st[2], DOWN, buff=0.3)
            self.play(Create(x2), FadeIn(n2), run_time=0.6)
            vo.wait_until("a test checks that")
            tst = chip("test_telemetry.py:62-65", S.GREY, size=SZ, fill=0.06).move_to([0, -2.6, 0])
            self.play(FadeIn(tst, shift=UP * 0.15), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(en, en_src, st, ok0, out0, ok1, x2, n2, tst)), run_time=0.5)

        # 4 ---------------------------------------------------------------- a dimension: one line per value
        with self.voiceover(SAY[3]) as vo:
            g1 = gauge("RerankLatency", None, dim=None, radius=0.6, size=22).move_to([-4.6, 0.9, 0])
            self.play(FadeIn(g1, scale=0.8), run_time=0.6)
            vo.wait_until("A label like that")
            frame = Rectangle(width=8.0, height=2.8, stroke_color=S.GREY_DARK, stroke_width=2).move_to([2.4, 0.9, 0])
            x0, x1 = frame.get_left()[0] + 0.3, frame.get_right()[0] - 3.4
            ya, yb = frame.get_top()[1] - 0.8, frame.get_bottom()[1] + 0.7
            pts_a = [[x0 + (x1 - x0) * t, ya + 0.22 * np.sin(5 * t) - 0.1 * t, 0] for t in np.linspace(0, 1, 30)]
            pts_b = [[x0 + (x1 - x0) * t, yb + 0.12 * np.sin(7 * t + 1), 0] for t in np.linspace(0, 1, 30)]
            la = VMobject(stroke_color=AWS_C, stroke_width=4).set_points_smoothly([np.array(p) for p in pts_a])
            lb = VMobject(stroke_color=S.GREY, stroke_width=4).set_points_smoothly([np.array(p) for p in pts_b])
            lab_a = VGroup(cloud("x", width=0.6, color=AWS_C)[0], mono("cross_encoder", SZ, AWS_C)
                           ).arrange(RIGHT, buff=0.12).next_to(la, RIGHT, buff=0.15)
            lap = laptop(width=0.5, height=0.32, label="x")[:2]
            lab_b = VGroup(lap, mono("none", SZ, S.GREY)).arrange(RIGHT, buff=0.15).next_to(lb, RIGHT, buff=0.15)
            lab_b_sub = serif("(if EMF were on there)", 20, S.GREY).next_to(lab_b, DOWN, buff=0.08).align_to(lab_b, LEFT)
            self.add(frame)
            self.play(FadeIn(frame), ReplacementTransform(g1.dial.copy(), la), ReplacementTransform(g1.dial.copy(), lb),
                      run_time=1.0)
            self.play(FadeIn(lab_a), FadeIn(lab_b), FadeIn(lab_b_sub), run_time=0.6)
            dcap = serif("a dimension = one line per value; we have a handful", 26, S.WHITE).move_to([0, -1.25, 0])
            self.play(FadeIn(dcap, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("That's why every alarm")
            card = VGroup(mono("alarms.sh:44", SZ, S.GREY),
                          text_panel(["--dimensions Name=RerankMode,Value=cross_encoder"], size=22,
                                     t2c={"cross_encoder": AWS_C, "RerankMode": AWS_C})).arrange(DOWN, buff=0.1,
                                                                                               aligned_edge=LEFT)
            card.move_to([0, -2.45, 0])
            acap = serif("each alarm names the value it watches", 24, S.GREY)
            acap.next_to(card, DOWN, buff=0.12)
            self.play(FadeIn(card, shift=UP * 0.2), run_time=0.6)
            self.play(Indicate(la, color=AWS_C), Indicate(lab_a, color=AWS_C), FadeIn(acap), run_time=0.9)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(g1, frame, la, lb, lab_a, lab_b, lab_b_sub, dcap, card, acap)), run_time=0.5)

        # 5 ---------------------------------------------------------------- the question is never a label
        with self.voiceover(SAY[4]) as vo:
            fun2 = funnel("EMF extractor", width=2.6, height=1.9, size=22).move_to([-3.2, 0.9, 0])
            self.play(FadeIn(fun2), run_time=0.5)
            bub = speech_bubble("question text", QUESTION_C, size=26).move_to([2.6, 1.6, 0])
            self.play(FadeIn(bub, shift=LEFT * 0.3), run_time=0.5)
            self.play(bub.animate.next_to(fun2.mouth, RIGHT, buff=0.2).shift(DOWN * 0.1), run_time=1.0)
            vo.wait_until("A question can carry")
            xx = no_mark(0.9).move_to(bub)
            ncap = VGroup(serif("never a metric:", 24, ERR_C),
                          serif("personal data, and", 24, S.WHITE),
                          serif("a new paid metric per question", 24, S.WHITE)
                          ).arrange(DOWN, buff=0.08).move_to([-2.6, -1.25, 0])
            self.play(Create(xx), run_time=0.5)
            self.play(FadeIn(ncap), run_time=0.5)
            vo.wait_until("And as a dimension")
            # GOLD inset: one gauge splitting into a growing fan, a coin on each
            inset = RoundedRectangle(width=4.6, height=3.4, corner_radius=0.12, stroke_color=MONEY_C,
                                     stroke_width=2).move_to([3.85, 0.55, 0])
            ititle = sans("if Question were a dimension", SZ, MONEY_C).next_to(inset.get_top(), DOWN, buff=0.12)
            g0 = gauge("RerankLatency", None, dim=None, radius=0.32, size=SZ).move_to(inset.get_center() + UP * 0.25)
            self.play(Create(inset), FadeIn(ititle), FadeIn(g0), run_time=0.6)
            fan = VGroup()
            for k in range(8):
                gg = VGroup(Arc(radius=0.2, start_angle=0, angle=PI, color=AWS_C, stroke_width=2.5),
                            RoundedRectangle(width=0.55, height=0.1, corner_radius=0.05, stroke_width=0)
                            .set_fill(S.GREY, 0.7))
                gg[1].next_to(gg[0], DOWN, buff=0.08)
                c = gold_coin().next_to(gg[0], RIGHT, buff=0.04).shift(UP * 0.05)
                fan.add(VGroup(gg, c))
            fan.arrange_in_grid(rows=2, cols=4, buff=(0.22, 0.25)).move_to(inset.get_center() + DOWN * 0.55)
            self.play(g0.animate.shift(UP * 0.35).set_opacity(0.4), run_time=0.3)
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.3, scale=0.6) for f in fan], lag_ratio=0.25),
                      run_time=2.0)
            more = sans("… one per question, each billed", SZ, MONEY_C).next_to(inset, DOWN, buff=0.1)
            self.play(FadeIn(more), run_time=0.4)
            vo.wait_until("To be plain about it")
            self.play(FadeOut(VGroup(inset, ititle, g0, fan, more, bub, xx, ncap, fun2)), run_time=0.6)
            hl = strip(["INFO … rerank=cross_encoder:used 419ms",
                        "q='What is the income limit for MLTSS in New Jersey?'"], "stderr",
                       t2c={"'What is the income limit for MLTSS in New Jersey?'": QUESTION_C})
            hl.move_to([0, 1.2, 0])
            hl_tag = sans("human line · standard error", SZ, STDERR_C).next_to(hl, UP, buff=0.12).align_to(hl, LEFT)
            q_gl = hl.panel.rows[1]
            ul = Line(q_gl.get_corner(DL) + DOWN * 0.06, q_gl.get_corner(DR) + DOWN * 0.06, color=QUESTION_C,
                      stroke_width=3)
            self.play(FadeIn(hl), FadeIn(hl_tag), run_time=0.6)
            vo.wait_until("its first eighty characters")
            facts = VGroup(chip("first 80 characters", QUESTION_C, size=22, fill=0.08),
                           chip("30 days", AWS_C, size=22, fill=0.08)).arrange(RIGHT, buff=0.4)
            facts.next_to(hl, DOWN, buff=0.35)
            self.play(Create(ul), FadeIn(facts), run_time=0.7)
            vo.wait_until("The machine line never has it")
            mline = strip(['{"_aws": {…}, "SearchLatency": 442, … }'], "stdout").move_to([-1.2, -1.6, 0])
            m_ok = VGroup(mark_ok(0.3), serif("no question here", 24, OK_C)).arrange(RIGHT, buff=0.2)
            m_ok.next_to(mline, RIGHT, buff=0.35)
            self.play(FadeIn(mline), run_time=0.5)
            self.play(Create(m_ok[0]), FadeIn(m_ok[1]), run_time=0.5)
            vo.wait_until("and a test checks that too")
            tst2 = chip("test_telemetry.py: the question must not appear", S.GREY, size=SZ, fill=0.06)
            tst2.next_to(mline, DOWN, buff=0.35).set_x(0)
            self.play(FadeIn(tst2, shift=UP * 0.15), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(hl, hl_tag, ul, facts, mline, m_ok, tst2)), run_time=0.5)
        card = pause_and_ponder(self, "A teammate wants to add Program as a second dimension.\nFine? And Question?",
                                seconds=8)
        self.play(FadeOut(card), run_time=0.5)

        # 6 ---------------------------------------------------------------- answer; what never prints; the twin
        with self.voiceover(SAY[5]) as vo:
            ans = VGroup(
                VGroup(mono("Program:", 24, OK_C),
                       serif("a handful of fixed values → a few extra metrics", 24),
                       serif("(≈ $0.30/month each while published): a judgement call", 22, S.GREY)
                       ).arrange(DOWN, buff=0.08, aligned_edge=LEFT),
                VGroup(mono("Question:", 24, ERR_C),
                       serif("no: personal data, and no limit on the number of paid metrics", 24)
                       ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
            abg = RoundedRectangle(width=ans.width + 0.5, height=ans.height + 0.4, corner_radius=0.12,
                                   stroke_color=OK_C, stroke_width=2).set_fill(S.BG, 0.96)
            acard = VGroup(abg, ans.move_to(abg)).move_to([0, 0.6, 0])
            self.play(FadeIn(acard, scale=0.95), run_time=0.6)
            vo.wait_until("Now notice what never prints")
            self.play(FadeOut(acard), run_time=0.5)
            emit_box = VGroup(RoundedRectangle(width=2.0, height=1.0, corner_radius=0.12, stroke_color=CONT_C,
                                               stroke_width=2.5).set_fill(CONT_C, 0.1))
            emit_box.add(mono("emit()", 24, S.WHITE).move_to(emit_box[0]))
            emit_box.move_to([4.6, 0.6, 0])
            emit_out = sans("machine line", SZ, S.GREY).next_to(emit_box, DOWN, buff=0.12)
            self.play(FadeIn(emit_box), FadeIn(emit_out), run_time=0.5)
            labels = [("failed lookup → 502", "Bedrock raises"), ("POST /rerank", ""), ("mock mode", ""),
                      ("just up, on a laptop", "switch off")]
            ys = [2.0, 1.1, 0.2, -0.7]
            paths = VGroup()
            anchors = ["A lookup that failed", "A call to slash rerank", "A lookup in mock mode",
                       "And anything on your laptop"]
            for (lab, sub), y, anc in zip(labels, ys, anchors):
                vo.wait_until(anc)
                t = mono(lab, SZ, CONT_C)
                row = VGroup(t)
                if sub:
                    row.add(serif(sub, 20, S.GREY))
                row.arrange(RIGHT, buff=0.2).move_to([-6.2, y, 0], aligned_edge=LEFT)
                start = row.get_right() + RIGHT * 0.2
                end = np.array([emit_box.get_left()[0] - 0.9, y, 0])
                dl = DashedLine(start, end, color=CONT_C, stroke_width=3, dash_length=0.12)
                x = no_mark(0.26, stroke=5).move_to(end + RIGHT * 0.25)
                grp = VGroup(row, dl, x)
                self.play(FadeIn(row, shift=RIGHT * 0.2), Create(dl), run_time=0.6)
                self.play(Create(x), run_time=0.25)
                paths.add(grp)
            vo.wait_until("because the switch")
            sw = VGroup(sans("CAREONEX_EMF is set in exactly one file:", SZ, S.WHITE),
                        mono("deploy/retrieve/express-service.json:16-17", SZ, AWS_C)).arrange(DOWN, buff=0.08)
            sw.move_to([0, -1.85, 0])
            self.play(FadeIn(sw, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("Our code never calls")
            self.play(FadeOut(VGroup(paths, sw, emit_box, emit_out)), run_time=0.5)
            tag = serif("no SDK  ·  no network call from our code  ·  no permission in our code", 26, S.WHITE)
            tag.move_to([0, 2.0, 0])
            tsub = serif("the execution role ships every line; our code just prints", 24, S.GREY)
            tsub.next_to(tag, DOWN, buff=0.15)
            self.play(FadeIn(tag), FadeIn(tsub), run_time=0.7)
            vo.wait_until("like the trainer")
            # E7's twin, side by side with ours
            left = VGroup(mono('{"_aws": …, "RerankLatency": 419}', SZ, S.WHITE))
            right = VGroup(mono("METRIC val_ndcg5=0.937200", SZ, S.WHITE))
            fa = funnel("EMF (CloudWatch)", width=1.6, height=1.0, size=SZ)
            fb = funnel("regex (SageMaker)", width=1.6, height=1.0, size=SZ)
            ga = gauge("RerankLatency", None, dim=None, radius=0.3, size=SZ)
            ch = VGroup(Rectangle(width=1.3, height=0.8, stroke_color=AWS_C, stroke_width=2))
            ch.add(VMobject(stroke_color=S.WHITE, stroke_width=3).set_points_as_corners(
                [ch[0].get_corner(DL) + [0.1 + 0.22 * k, 0.12 + 0.5 * (1 - np.exp(-k / 1.5)), 0] for k in range(6)]))
            ch.add(mono("val_ndcg5", SZ, CONT_C).next_to(ch[0], DOWN, buff=0.08))
            colA = VGroup(sans("CareOneX retrieve (this episode)", SZ, S.GREY), left, fa, ga).arrange(DOWN, buff=0.22)
            colB = VGroup(sans("trainer (episode 7)", SZ, S.GREY), right, fb, ch).arrange(DOWN, buff=0.22)
            cols = VGroup(colA, colB).arrange(RIGHT, buff=1.4, aligned_edge=UP).move_to([0, -1.3, 0])
            self.play(FadeIn(colA[:2]), FadeIn(colB[:2]), run_time=0.5)
            self.play(FadeIn(fa), FadeIn(fb), run_time=0.4)
            ta, tb = left.copy(), right.copy()
            self.play(FadeOut(ta, scale=0.3, target_position=fa.spout),
                      FadeOut(tb, scale=0.3, target_position=fb.spout), run_time=0.6)
            self.play(FadeIn(ga, shift=DOWN * 0.2), FadeIn(ch, shift=DOWN * 0.2), run_time=0.5)
            same = serif("same trick, other format", 30, QUESTION_C).move_to([0, 0.9, 0])
            self.play(FadeIn(same, scale=1.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.1))
        self.play(FadeOut(VGroup(tag, tsub, cols, same, trk)), run_time=0.8)
