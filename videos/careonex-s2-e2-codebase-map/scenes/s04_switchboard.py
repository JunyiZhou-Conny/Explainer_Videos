"""S04 · Inside retrieve: 55 / 27 / 18 (V-S4 switchboard).

1. The retrieve tile becomes a pie: production 1,733 / experiments 863 / evaluation 559 (MEASURED, INFERRED split).
2. The pie flattens into a railway switchboard: POST /retrieve passes three switches; each lever sweeps its options
   and settles on the default (baseline, none, false). Experiment tracks dashed.
3. The YELLOW token rides the lit track; the voice agent's comment (retrieval.py:78-82); then-vs-now: the lever goes
   to feedback (10-10) and back to baseline (10-16).
4. Pull back: experiment modules are wagons coupled to the train; evaluation scripts on a siding; batch_compare on a
   spur that cli.py imports. Ponder P4.
5. Answer: the five siding files glow (≈ 460 lines); wagons and the spur get an "imported" padlock.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (BAD_C, LIVE_C, MEASURE_C, MEASURE_LIGHT_C, NARRATION, QUERY_C, RETRIEVE, RETRIEVE_EXPERIMENTS,
                    RETRIEVE_PCT, ROUTE_C, evidence_tag, fmt, mono, pause_and_ponder, pill, sans, see_chips, serif,
                    text_panel, token)

SAY = NARRATION["S04"]

MAIN_Y = 2.0          # the lit main line
ROW = 0.5             # vertical spacing of the experiment branches
SWITCHES = [          # (friendly name, identifier, x0, x1, options, default index)
    ("search mode", "search_mode", -5.3, -2.0, ["baseline", "expanded", "intent", "feedback"]),
    ("reranker", "CAREONEX_RETRIEVE_RERANK", -1.6, 2.2, ["none", "lexical", "titan", "cross_encoder"]),
    ("parent context", "include_parent_context", 2.6, 6.5, ["false", "true"]),
]
NOTES = [("intent", "asks Nova Lite to rewrite the question"),
         ("feedback", "up to 2 extra searches, merged with RRF"),
         ("cross_encoder", "the M3 model"),
         ("true", "400 unless the staging KB")]


def branch_points(x0, x1, k):
    y = MAIN_Y - ROW * k
    if k == 0:
        return [np.array([x0, MAIN_Y, 0]), np.array([x1, MAIN_Y, 0])]
    return [np.array(p) for p in ([x0, MAIN_Y, 0], [x0 + 0.45, y, 0], [x1 - 0.45, y, 0], [x1, MAIN_Y, 0])]


def track(points, lit: bool) -> VMobject:
    path = VMobject().set_points_as_corners(points)
    if lit:
        return path.set_stroke(ROUTE_C, 6)
    return DashedVMobject(path.set_stroke(ROUTE_C, 3), num_dashes=22).set_stroke(opacity=0.5)


def lever_line(x0, k, length=0.42):
    pivot = np.array([x0, MAIN_Y, 0])
    end = np.array([x0 + 0.45, MAIN_Y - ROW * k, 0])
    d = (end - pivot) / np.linalg.norm(end - pivot)
    return Line(pivot, pivot + d * length, color=QUERY_C, stroke_width=6).set_z_index(4)


def build_switchboard():
    g = VGroup()
    g.tracks, g.labels, g.levers, g.headers, g.branch = [], [], [], VGroup(), []
    entry = Line([-6.5, MAIN_Y, 0], [-5.3, MAIN_Y, 0], color=ROUTE_C, stroke_width=6)
    exit_ = Line([6.5, MAIN_Y, 0], [6.5, MAIN_Y, 0], color=ROUTE_C, stroke_width=6)
    g.entry = entry
    g.add(entry)
    links = VGroup()
    for i, (name, ident, x0, x1, opts) in enumerate(SWITCHES):
        trk, labs, pts = [], [], []
        for k, opt in enumerate(opts):
            p = branch_points(x0, x1, k)
            pts.append(p)
            t = track(p, lit=(k == 0))
            trk.append(t)
            y = MAIN_Y - ROW * k
            lab = mono(opt, 20, ROUTE_C if k == 0 else S.GREY)
            back = Rectangle(width=lab.width + 0.16, height=lab.height + 0.1, stroke_width=0).set_fill(S.BG, 1)
            cx = (x0 + x1) / 2
            VGroup(back, lab).move_to([cx, y, 0])
            labs.append(VGroup(back, lab))
        g.tracks.append(trk)
        g.labels.append(labs)
        g.branch.append(pts)
        cx = (x0 + x1) / 2
        hdr = VGroup(sans(name, 24, S.WHITE), mono(ident, 20, S.GREY)).arrange(DOWN, buff=0.08).move_to([cx, 3.0, 0])
        g.headers.add(hdr)
        pivot = Dot([x0, MAIN_Y, 0], radius=0.08, color=QUERY_C).set_z_index(4)
        lev = VGroup(pivot, lever_line(x0, 0))
        g.levers.append(lev)
        if i < len(SWITCHES) - 1:
            links.add(Line([x1, MAIN_Y, 0], [SWITCHES[i + 1][2], MAIN_Y, 0], color=ROUTE_C, stroke_width=6))
    g.links = links
    g.add(links, exit_)
    for i in range(len(SWITCHES)):
        g.add(*g.tracks[i], *g.labels[i], g.levers[i])
    g.add(g.headers)
    post = mono("POST /retrieve", 20, ROUTE_C).move_to([-6.5, MAIN_Y + 0.33, 0], aligned_edge=LEFT)
    g.post = post
    g.add(post)
    return g


def padlock(color=S.WHITE) -> VGroup:
    body = RoundedRectangle(width=0.26, height=0.2, corner_radius=0.04, stroke_color=color, stroke_width=2
                            ).set_fill(color, 0.6)
    shackle = Arc(radius=0.09, start_angle=0, angle=PI, stroke_color=color, stroke_width=2.5)
    shackle.next_to(body, UP, buff=-0.01)
    return VGroup(body, shackle)


def wagon(lines, color, w, h=1.05, op=0.4, size=20):
    box = RoundedRectangle(width=w, height=h, corner_radius=0.08, stroke_color=color, stroke_width=2.5
                           ).set_fill(color, op)
    txt = VGroup(*[mono(t, size, S.WHITE) for t in lines]).arrange(DOWN, buff=0.04)
    if txt.width > w - 0.12:
        txt.scale_to_fit_width(w - 0.12)
    txt.move_to(box)
    wheels = VGroup(*[Circle(radius=0.09, stroke_color=S.GREY, stroke_width=2).set_fill(S.BG, 1)
                      .move_to(box.get_bottom() + RIGHT * dx * w + DOWN * 0.02) for dx in (-0.3, 0.3)])
    g = VGroup(box, txt, wheels)
    g.box = box
    return g


class Switchboard(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the pie
        with self.voiceover(SAY[0]) as vo:
            tile = Rectangle(width=3.4, height=3.4, stroke_color=S.BG, stroke_width=2).set_fill(LIVE_C, 0.35)
            tile.move_to([-4.0, 0.2, 0])
            tlab = VGroup(mono("src/retrieve", 24), mono(fmt(3155), 22, S.GREY)).arrange(DOWN, buff=0.08).move_to(tile)
            self.play(FadeIn(tile), FadeIn(tlab), run_time=0.8)
            vo.wait_until("experiment code that ships")
            ships = pill("experiment code that ships, switched off", MEASURE_C, size=24).move_to([2.4, 0.2, 0])
            self.play(FadeIn(ships, shift=LEFT * 0.2), run_time=0.7)
            vo.wait_until("Of its three thousand")
            R, c = 1.9, np.array([-4.0, 0.2, 0])
            parts = [("production", LIVE_C, 0.8), ("experiments", MEASURE_C, 0.75), ("evaluation", MEASURE_LIGHT_C, 0.75)]
            total = sum(RETRIEVE.values())
            sectors, start = [], PI / 2
            for key, col, op in parts:
                ang = -TAU * RETRIEVE[key] / total
                s = Sector(radius=R, angle=ang, start_angle=start, stroke_color=S.BG, stroke_width=3,
                           fill_color=col, fill_opacity=op).shift(c)
                s.mid = start + ang / 2
                sectors.append(s)
                start += ang
            disc = Circle(radius=R, stroke_width=0).set_fill(LIVE_C, 0.35).move_to(c)
            head = sans("src/retrieve · 3,155 lines", 26, S.WHITE).move_to([-4.0, 2.75, 0])
            self.play(FadeOut(ships), FadeOut(tlab), ReplacementTransform(tile, disc), FadeIn(head), run_time=1.0)
            self.add(*sectors)
            self.remove(disc)

            def legend_entry(key, col, files, cols=1):
                h = VGroup(mono(f"{RETRIEVE_PCT[key]} %", 28, col), sans(key, 26, S.WHITE),
                           mono(fmt(RETRIEVE[key]), 22, S.GREY)).arrange(RIGHT, buff=0.25)
                rows = VGroup()
                for line in files:
                    rows.add(mono(line, 20, S.GREY))
                if len(rows):
                    rows.arrange(DOWN, aligned_edge=LEFT, buff=0.08)
                    return VGroup(h, rows).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
                return VGroup(h)

            e_prod = legend_entry("production", LIVE_C, [])
            e_exp = legend_entry("experiments", MEASURE_C, [f"{n} {fmt(v)}" for n, v in RETRIEVE_EXPERIMENTS])
            e_eval = legend_entry("evaluation", MEASURE_LIGHT_C, ["batch_eval.py · evaluate.py",
                                                                    "batch_compare.py · ranking_eval.py",
                                                                    "expansion_eval.py",
                                                                    "cross_encoder_latency.py"])
            legend = VGroup(e_prod, e_exp, e_eval).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
            legend.move_to([2.6, 0.25, 0])
            for e in legend:
                e.align_to(legend, LEFT)
            legend.set_x(-1.2 + legend.width / 2)
            tags = VGroup(evidence_tag("measured", "wc -l"), evidence_tag("inferred", "split read from the imports")
                          ).arrange(RIGHT, buff=0.4).move_to([0, -2.85, 0])
            for key, entry, s, anchor in [("production", e_prod, sectors[0], "fifty-five percent"),
                                          ("experiments", e_exp, sectors[1], "twenty-seven percent"),
                                          ("evaluation", e_eval, sectors[2], "eighteen percent")]:
                vo.wait_until(anchor)
                d = np.array([np.cos(s.mid), np.sin(s.mid), 0])
                self.play(s.animate.shift(d * 0.12), FadeIn(entry, shift=LEFT * 0.2), run_time=0.7)
            self.play(FadeIn(tags), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the switchboard
        with self.voiceover(SAY[1]) as vo:
            sb = build_switchboard()
            flat = Line([-6.5, MAIN_Y, 0], [6.5, MAIN_Y, 0], color=ROUTE_C, stroke_width=6)
            pie = VGroup(*sectors)
            self.play(FadeOut(legend), FadeOut(tags), FadeOut(head),
                      pie.animate.stretch(0.04, 1).move_to([-2.0, MAIN_Y, 0]), run_time=0.9)
            self.play(ReplacementTransform(pie, flat), run_time=0.6)
            self.add(sb.entry, sb.links)
            for i in range(3):
                self.add(sb.tracks[i][0])
            self.remove(flat)
            cap = serif("every request is a train: one way in, three switches", 24, S.GREY).move_to([0, -3.0, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("It enters at post retrieve")
            tok = token(radius=0.12).move_to([-6.4, MAIN_Y, 0])
            self.play(FadeIn(sb.post), FadeIn(tok, scale=0.5), run_time=0.6)
            self.play(tok.animate.move_to([-5.45, MAIN_Y, 0]), run_time=0.5)

            notes = VGroup()
            for opt, txt in NOTES:
                notes.add(VGroup(mono(opt, 20, S.WHITE), serif(txt, 22, S.GREY)).arrange(RIGHT, buff=0.25))
            notes.arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to([0, -1.05, 0])
            notes.set_x(-5.6 + notes.width / 2)
            note_of = {"intent": notes[0], "feedback": notes[1], "cross_encoder": notes[2], "true": notes[3]}

            def sweep(i, anchors, default_anchor):
                _, _, x0, x1, opts = SWITCHES[i]
                lev = sb.levers[i]
                for k, anc in enumerate(anchors):
                    if anc:
                        vo.wait_until(anc)
                    anims = [Transform(lev[1], lever_line(x0, k))]
                    if k > 0:
                        anims += [Create(sb.tracks[i][k]), FadeIn(sb.labels[i][k])]
                    else:
                        anims += [FadeIn(sb.labels[i][0])]
                    if opts[k] in note_of:
                        anims.append(FadeIn(note_of[opts[k]], shift=UP * 0.1))
                    self.play(*anims, run_time=0.5)
                vo.wait_until(default_anchor)
                self.play(Transform(lev[1], lever_line(x0, 0)),
                          Indicate(sb.labels[i][0][1], color=QUERY_C, scale_factor=1.25), run_time=0.7)

            vo.wait_until("The first is search mode")
            self.play(FadeIn(sb.headers[0], shift=DOWN * 0.1), FadeIn(sb.levers[0]), FadeOut(cap), run_time=0.5)
            sweep(0, ["baseline;", "expanded;", "intent, which", "or feedback"], "The default is baseline")
            vo.wait_until("The second is the reranker")
            self.play(FadeIn(sb.headers[1], shift=DOWN * 0.1), FadeIn(sb.levers[1]),
                      tok.animate.move_to([-1.75, MAIN_Y, 0]), run_time=0.6)
            sweep(1, ["none, lexical", "lexical, Titan", "Titan, or", "the cross encoder"], "The default is none")
            vo.wait_until("The third is parent context")
            self.play(FadeIn(sb.headers[2], shift=DOWN * 0.1), FadeIn(sb.levers[2]),
                      tok.animate.move_to([2.45, MAIN_Y, 0]), run_time=0.6)
            sweep(2, ["off by default", "and refused unless"], "and refused unless")
            code_tag = evidence_tag("code", "api/models.py:24-25").move_to([0, -2.85, 0])
            self.play(FadeIn(code_tag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the token rides the lit track
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(notes), FadeOut(code_tag), tok.animate.move_to([-6.4, MAIN_Y, 0]), run_time=0.6)
            self.play(tok.animate(rate_func=linear).move_to([6.4, MAIN_Y, 0]), run_time=3.0)
            vo.wait_until("The voice agent asks")
            panel = text_panel([
                "# src/voice/careonex_voice/knowledge/retrieval.py:78-82",
                "# Default is one Retrieve call per lookup (baseline): a single",
                "# call already takes ~1.2 s against the 1 s turn target. …",
                "# Switch the default once the eval shows the accuracy is",
                "# worth the latency.",
            ], size=20, colors={0: S.GREY}).move_to([0, -0.95, 0])
            self.play(FadeIn(panel, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("one call already takes")
            hl = SurroundingRectangle(panel.rows[2], color=QUERY_C, buff=0.05, stroke_width=2)
            self.play(Create(hl), run_time=0.6)
            vo.wait_until("so switch the default")
            hl2 = SurroundingRectangle(VGroup(panel.rows[3], panel.rows[4]), color=QUERY_C, buff=0.05, stroke_width=2)
            self.play(ReplacementTransform(hl, hl2), run_time=0.6)

            vo.wait_until("It was not always so")
            x0 = SWITCHES[0][2]
            self.play(FadeOut(panel), FadeOut(hl2), FadeOut(tok), run_time=0.5)
            day1 = pill("10-10", BAD_C, size=22).move_to([-6.0, 0.6, 0])
            fb = sb.tracks[0][3]
            fb_lit = track(sb.branch[0][3], lit=True).set_z_index(-1)
            vo.wait_until("On October tenth")
            self.play(FadeIn(day1), Transform(sb.levers[0][1], lever_line(x0, 3)), FadeIn(fb_lit),
                      sb.labels[0][3][1].animate.set_color(ROUTE_C),
                      sb.tracks[0][0].animate.set_stroke(opacity=0.3), run_time=0.7)
            tok2 = token(radius=0.12)
            path = VMobject().set_points_as_corners([np.array([-6.4, MAIN_Y, 0])] + sb.branch[0][3] +
                                                    [np.array([-1.6, MAIN_Y, 0])])
            tok2.move_to(path.get_start())
            self.add(tok2)
            self.play(MoveAlongPath(tok2, path), run_time=2.0, rate_func=linear)
            vo.wait_until("By October sixteenth")
            then_now = pill("10-10: voice default feedback (season 1 E0, E6)  →  10-16: baseline", BAD_C, size=22)
            then_now.move_to([0, -0.9, 0])
            self.play(FadeOut(day1), FadeOut(fb_lit), FadeOut(tok2), Transform(sb.levers[0][1], lever_line(x0, 0)),
                      sb.labels[0][3][1].animate.set_color(S.GREY),
                      sb.tracks[0][0].animate.set_stroke(opacity=1), FadeIn(then_now, shift=UP * 0.1), run_time=0.8)
            vo.wait_until("feedback lost on latency")
            lost = serif("feedback lost on latency: ~1.2 s per call against a 1 s target", 24, S.GREY)
            lost.next_to(then_now, DOWN, buff=0.3)
            git_tag = evidence_tag("git").move_to([0, -2.85, 0])
            self.play(FadeIn(lost), FadeIn(git_tag), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- pull back: wagons, siding, spur
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(then_now), FadeOut(lost), FadeOut(git_tag),
                      sb.animate.scale(0.35).move_to([0, 3.4, 0]).set_opacity(0), run_time=1.0)
            self.remove(sb)
            ML = 1.35
            main = Line([-6.5, ML, 0], [6.5, ML, 0], color=ROUTE_C, stroke_width=6)
            main_lab = mono("main line: POST /retrieve", 20, ROUTE_C)
            main_lab.move_to([6.4 - main_lab.width / 2, ML - 0.3, 0])
            self.play(Create(main), FadeIn(main_lab), run_time=0.7)
            loco = wagon(["retriever.py", "the train"], LIVE_C, 2.2, op=0.45)
            wag = [wagon([n.replace(".py", "").replace("_", "_\n").split("\n")[0],
                          n.replace(".py", "").split("_", 1)[1], fmt(v)], MEASURE_C, 1.7, h=1.15, op=0.45)
                   for n, v in RETRIEVE_EXPERIMENTS]
            train = VGroup(*wag, loco).arrange(RIGHT, buff=0.18)
            train.move_to([0, 0, 0]).align_to(main, DOWN).shift(UP * 0.12)
            train.set_x(-0.3)
            couplers = VGroup(*[Line(train[i].box.get_right(), train[i + 1].box.get_left(), color=S.WHITE,
                                     stroke_width=3) for i in range(len(train) - 1)])
            train_g = VGroup(couplers, train)
            train_g.shift(LEFT * 8)
            self.add(train_g)
            self.play(train_g.animate.shift(RIGHT * 8), run_time=2.0, rate_func=smooth)
            vo.wait_until("the retriever imports them")
            imp = serif("imported at the top of retriever.py: they load every time the service starts", 24, S.WHITE)
            imp.move_to([0, 3.15, 0])
            code_tag = evidence_tag("code", "retriever.py:14-22")
            code_tag.move_to([-6.4 + code_tag.width / 2, -2.95, 0])
            self.play(FadeIn(imp, shift=DOWN * 0.1), FadeIn(code_tag),
                      LaggedStart(*[Indicate(c, color=QUERY_C, scale_factor=1.6) for c in couplers],
                                  lag_ratio=0.2), run_time=1.4)

            vo.wait_until("The evaluation scripts sit")
            SY = -0.85
            siding = VMobject().set_points_as_corners([[-6.5, ML, 0], [-6.1, SY, 0], [6.5, SY, 0]])
            siding.set_stroke(S.GREY, 4)
            names = [["batch_eval"], ["evaluate"], ["ranking_eval"], ["expansion_eval"], ["cross_encoder", "_latency"]]
            sid = VGroup(*[wagon(n, MEASURE_LIGHT_C, max(mono(t, 20).width for t in n) + 0.3, h=0.9, op=0.25) for n in names])
            sid.arrange(RIGHT, buff=0.22).align_to(siding, DOWN).shift(UP * 0.12)
            sid.set_y(SY + 0.12 + sid.height / 2)
            sid.set_x(0.3)
            sid_lab = serif("siding: never loaded by the app", 24, S.GREY).move_to([-2.0, 0.55, 0])
            sid_lab.set_x(-4.9 + sid_lab.width / 2)
            self.play(Create(siding), FadeIn(sid_lab), run_time=0.7)
            self.play(LaggedStart(*[FadeIn(w, shift=RIGHT * 0.3) for w in sid], lag_ratio=0.15), run_time=1.4)

            vo.wait_until("except one, batch compare")
            PY = -2.25
            spur = Line([-6.5, PY, 0], [-1.2, PY, 0], color=S.GREY, stroke_width=4)
            bc = wagon(["batch_compare"], MEASURE_LIGHT_C, 2.5, h=0.7, op=0.25)
            cli = wagon(["cli.py"], LIVE_C, 1.3, h=0.7, op=0.45)
            spur_train = VGroup(bc, cli).arrange(RIGHT, buff=0.18)
            spur_train.move_to([-3.9, PY + 0.12 + 0.35, 0])
            cpl = Line(bc.box.get_right(), cli.box.get_left(), color=S.WHITE, stroke_width=3)
            spur_lab = serif("spur: cli.py imports it at start-up", 24, S.GREY)
            spur_lab.next_to(spur, RIGHT, buff=0.3).shift(UP * 0.3)
            self.play(Create(spur), FadeIn(spur_train), Create(cpl), FadeIn(spur_lab), run_time=1.0)
            vo.wait_until("Why keep the wagons")
            chips = see_chips("S1 E6", "E4", "E7").move_to([4.6, -2.95, 0])
            self.play(FadeIn(chips), Indicate(VGroup(*wag), color=QUERY_C, scale_factor=1.05), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        card = pause_and_ponder(self, "Which files of retrieve could you\ndelete without changing\n"
                                      "a single live call in just up?", seconds=8)
        self.play(FadeOut(card), run_time=0.6)

        # 5 ---------------------------------------------------------------- the answer
        with self.voiceover(SAY[4]) as vo:
            tok3 = token(radius=0.12).move_to([-6.4, ML, 0])
            self.play(FadeIn(tok3), FadeOut(imp), run_time=0.4)
            self.play(tok3.animate(rate_func=linear).move_to([6.4, ML, 0]), run_time=1.8)
            self.play(FadeOut(tok3), run_time=0.3)
            vo.wait_until("But deleting their files")
            locks = VGroup()
            for w in list(wag) + [bc]:
                lk = VGroup(padlock(), sans("imported", 20, S.WHITE)).arrange(RIGHT, buff=0.08)
                lk.next_to(w.box, UP, buff=0.08)
                locks.add(lk)
            self.play(LaggedStart(*[FadeIn(lk, shift=DOWN * 0.1) for lk in locks], lag_ratio=0.15), run_time=1.4)
            vo.wait_until("So only the five")
            glow = VGroup(*[SurroundingRectangle(w.box, color=QUERY_C, buff=0.06, stroke_width=3) for w in sid])
            n460 = mono("≈ 460 lines", 26, QUERY_C).move_to([2.2, 0.55, 0])
            self.play(LaggedStart(*[Create(gw) for gw in glow], lag_ratio=0.12),
                      *[w.box.animate.set_fill(QUERY_C, 0.25) for w in sid], FadeIn(n460), run_time=1.4)
            vo.wait_until("That is our reading")
            settle = evidence_tag("inferred", "settle: delete on a throwaway branch, run just test-retrieve and just demo")
            if settle.width > 12.6:
                settle.scale_to_fit_width(12.6)
            settle.move_to([0, 3.32, 0])
            self.play(FadeIn(settle, shift=DOWN * 0.1), FadeOut(chips), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
