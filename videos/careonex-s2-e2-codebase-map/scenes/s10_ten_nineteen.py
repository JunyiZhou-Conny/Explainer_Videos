"""S10 · 10-19, the day the repo got its shape (brief S09).

1. The season ribbon zooms into one day (00:00 -> 24:00 ET) beside a 24-hour clock; 57 dots rain onto the day.
2. Landmarks 1-3 pop up as numbered flags: new main + validation harness (a question runs the whole chain and is
   scored), the validate step slides in between chunk and kb-sync, the merge (two lines, one dot). Un-narrated side
   table at the right edge.
3. Landmark 4: services/ -> src/ in one animated rename; the drawer anatomy is stamped "born 10-19"; src/web and the
   first CI file arrive the same evening.
4. Landmark 5: Nova 2.5 the default (config.py:6-8); ET vs UTC axes: 22:13 ET lands on 10-20 in UTC.
5. The scoreboard: runs 1-14, share passed, bank under each bar; the bank jumps 14 -> 50 (jolt); RED run 12; after
   midnight UTC 45/50 beside a ghost 42/50.
6. Run 12's note; "$2,982" vs the spelled-out words: != turns into =, and the bar climbs 42 -> 45.
7. Why a rename is a milestone: the stamp with three arrows; milestone2 flag at 10-20. Ponder P8.
8. The answer: one run wobbles; the forbidden-phrase line; INFERRED "repeat both runs".
"""

import random

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ANATOMY, BAD_C, CODE_C, CONNY_C, GUESS_C, NARRATION, OK_C, PERSON_C, QUERY_C, SCOREBOARD,
                    SIDE_TABLE, branch_flag, chip, evidence_tag, mark_ok, mono, pause_and_ponder, pill, ribbon, sans,
                    see_chips, serif, stamp, text_panel, token)

SAY = NARRATION["S10"]

AX_Y = -2.0                 # the day axis
AX_X0, AX_X1 = -6.2, 6.2


def hx(h: float) -> float:
    """x of an hour of 10-19 (ET) on the day axis."""
    return AX_X0 + (AX_X1 - AX_X0) * h / 24.0


def hm(s: str) -> float:
    h, m = (int(x) for x in s.split(":"))
    return h + m / 60.0


def badge(n: int, color=S.WHITE, r: float = 0.19):
    c = Circle(radius=r, stroke_color=color, stroke_width=2.5).set_fill(S.BG, 1)
    return VGroup(c, mono(str(n), 20, color).move_to(c))


def flag_at(hour: float, n: int, y_top: float):
    x = hx(hour)
    pole = Line([x, AX_Y + 0.02, 0], [x, y_top - 0.19, 0], color=S.WHITE, stroke_width=2)
    b = badge(n).move_to([x, y_top, 0])
    return VGroup(pole, b)


def mini_box(label, color, w=1.55, h=0.5, size=20):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=2.2
                         ).set_fill(color, 0.15)
    t = mono(label, size, S.WHITE)
    if t.width > w - 0.15:
        t.scale_to_fit_width(w - 0.15)
    t.move_to(r)
    g = VGroup(r, t)
    g.r = r
    return g


def rain_dots():
    """57 commits as a dot plot over the day (seeded; presence only, times impressionistic between landmarks)."""
    rng = random.Random(1019)
    windows = [(0.1, 1.4, 6), (8.5, 12.0, 8), (12.0, 18.0, 18), (18.0, 23.8, 25)]
    hours = []
    for a, b, n in windows:
        hours += [rng.uniform(a, b) for _ in range(n)]
    hours.sort()
    cols = [PERSON_C[p] for p in ("Nadir", "Conny", "Marco", "Claude")]
    dots, stacks = VGroup(), {}
    for h in hours:
        b = int((hx(h) - AX_X0) / 0.15)
        k = stacks.get(b, 0)
        if k >= 5:                      # keep the band low: spill into the next column
            b += 1
            k = stacks.get(b, 0)
        stacks[b] = k + 1
        x = AX_X0 + 0.075 + b * 0.15
        d = Dot([x, AX_Y + 0.14 + 0.14 * k, 0], radius=0.06, color=rng.choice(cols))
        dots.add(d)
    return dots


class TenNineteen(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- zoom into one day
        with self.voiceover(SAY[0]) as vo:
            rb = ribbon(y=-3.15, size=22, cursor="10-04")
            self.play(FadeIn(rb), run_time=0.6)
            self.play(rb.cursor.animate.move_to(rb.cursor_at("10-19")), run_time=0.8)
            xd = rb.x("10-19")
            axis = Line([AX_X0, AX_Y, 0], [AX_X1, AX_Y, 0], color=S.WHITE, stroke_width=3)
            hticks = VGroup()
            for h in range(0, 25, 3):
                hticks.add(Line([hx(h), AX_Y - 0.07, 0], [hx(h), AX_Y + 0.07, 0], color=S.GREY, stroke_width=2))
            hlabs = VGroup(*[mono(f"{h:02d}:00", 20, S.GREY).move_to([hx(h), AX_Y - 0.3, 0]) for h in (6, 12, 18)])
            hlabs.add(mono("00:00 ET", 20, S.GREY).next_to([AX_X0, AX_Y - 0.3, 0], RIGHT, buff=0).shift(UP * 0.0))
            hlabs[-1].move_to([AX_X0 + hlabs[-1].width / 2, AX_Y - 0.3, 0])
            wedge = VGroup(Line([xd, -2.9, 0], [AX_X0, AX_Y, 0], color=S.GREY, stroke_width=1.5),
                           Line([xd, -2.9, 0], [AX_X1, AX_Y, 0], color=S.GREY, stroke_width=1.5)
                           ).set_opacity(0.45)
            heading = serif("October 19 · one day in New York time", 28, S.WHITE)
            heading.move_to([-6.3 + heading.width / 2, 3.3, 0])
            self.play(Create(wedge), GrowFromPoint(axis, [xd, -2.9, 0]), FadeIn(heading), run_time=1.2)
            self.play(FadeIn(hticks), FadeIn(hlabs), run_time=0.5)
            # the 24-hour clock
            face = Circle(radius=1.05, stroke_color=S.WHITE, stroke_width=2.5).move_to([4.9, 1.6, 0])
            marks = VGroup()
            for h in range(24):
                ang = PI / 2 - TAU * h / 24
                r0 = 0.88 if h % 6 else 0.8
                marks.add(Line(face.get_center() + r0 * np.array([np.cos(ang), np.sin(ang), 0]),
                               face.get_center() + 1.0 * np.array([np.cos(ang), np.sin(ang), 0]),
                               color=S.GREY, stroke_width=2))
            nums = VGroup(*[mono(t, 20, S.GREY).move_to(face.get_center() + 0.58 * np.array(
                [np.cos(PI / 2 - TAU * h / 24), np.sin(PI / 2 - TAU * h / 24), 0]))
                for h, t in ((0, "0"), (6, "6"), (12, "12"), (18, "18"))])
            hand = Line(face.get_center(), face.get_center() + UP * 0.85, color=QUERY_C, stroke_width=4)
            clock = VGroup(face, marks, nums, hand)
            self.play(FadeIn(clock), run_time=0.5)
            vo.wait_until("fifty-seven commits")
            dots = rain_dots()
            sweep = ValueTracker(0.0)
            c0 = face.get_center()
            hand.add_updater(lambda m: m.put_start_and_end_on(
                c0, c0 + 0.85 * np.array([np.sin(TAU * sweep.get_value() / 24),
                                          np.cos(TAU * sweep.get_value() / 24), 0])))
            for d in dots:
                d.save_state()
                d.shift(UP * 4.5).set_opacity(0)
            self.play(sweep.animate.set_value(24),
                      LaggedStart(*[d.animate.restore() for d in dots], lag_ratio=0.05),
                      run_time=3.2, rate_func=linear)
            hand.clear_updaters()
            count = VGroup(serif("57 commits", 40, S.WHITE), sans("(New York time)", 22, S.GREY)
                           ).arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
            count.move_to([-6.2 + count.width / 2, 1.9, 0])
            mtag = evidence_tag("measured").next_to(count, DOWN, buff=0.25).align_to(count, LEFT)
            self.play(FadeIn(count, shift=UP * 0.2), FadeIn(mtag), run_time=0.8)
            vo.wait_until("Five of them")
            five = sans("five landmarks", 24, QUERY_C).next_to(mtag, DOWN, buff=0.3).align_to(count, LEFT)
            self.play(FadeIn(five), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(clock, count, mtag, five, wedge)), run_time=0.5)

        # 2 ---------------------------------------------------------------- landmarks 1-3, side table
        with self.voiceover(SAY[1]) as vo:
            rows = []
            for i, ln in enumerate(SIDE_TABLE):
                t, _, rest = ln.partition("  ")
                rows.append(VGroup(mono(t, 20, S.GREY), sans(rest, 20, S.WHITE)
                                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.04))
            tbl = VGroup(sans("ALSO THAT DAY", 20, S.GREY), *rows).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            tbl_bg = RoundedRectangle(width=tbl.width + 0.35, height=tbl.height + 0.3, corner_radius=0.12,
                                      stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 0.9)
            side = VGroup(tbl_bg, tbl)
            tbl.move_to(tbl_bg)
            side.move_to([6.45 - side.width / 2, 3.55 - side.height / 2, 0])
            gtag = evidence_tag("git")
            gtag.move_to([6.4 - gtag.width / 2, -2.4, 0])
            f1 = flag_at(hm("00:12"), 1, -1.0)
            self.play(Create(f1[0]), FadeIn(f1[1], scale=0.6), FadeIn(side), FadeIn(gtag), run_time=0.8)

            def item(n, when, text, y):
                g = VGroup(badge(n), mono(when, 22, S.WHITE), serif(text, 26, S.WHITE)).arrange(RIGHT, buff=0.2)
                g.move_to([-6.3 + g.width / 2, y, 0])
                return g

            it1 = item(1, "00:11", "a new main", 2.6)
            it1b = VGroup(mono("00:13", 22, S.WHITE), serif("a validation harness", 26, S.WHITE)
                          ).arrange(RIGHT, buff=0.2)
            it1b.next_to(it1[1], DOWN, buff=0.22, aligned_edge=LEFT)
            self.play(FadeIn(it1, shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("a validation harness")
            self.play(FadeIn(it1b, shift=RIGHT * 0.2), run_time=0.5)
            # the harness: a caller-style question runs the whole chain and is scored
            chain = VGroup(mini_box("question", QUERY_C, w=1.5), mini_box("voice", CODE_C, w=1.2),
                           mini_box("retrieve", CODE_C, w=1.45), mini_box("score", OK_C, w=1.2)
                           ).arrange(RIGHT, buff=0.4).move_to([-3.05, 0.3, 0])
            arrs = VGroup(*[Arrow(chain[i].get_right(), chain[i + 1].get_left(), buff=0.04, color=S.GREY,
                                  stroke_width=2.5, max_tip_length_to_length_ratio=0.3) for i in range(3)])
            self.play(FadeIn(chain), FadeIn(arrs), run_time=0.6)
            vo.wait_until("scores the answers")
            tok = token(radius=0.11).move_to(chain[0])
            self.add(tok)
            for i in range(1, 4):
                self.play(tok.animate.move_to(chain[i]), run_time=0.45)
            tick = mark_ok(0.32).next_to(chain[3], UP, buff=0.1)
            self.play(FadeOut(tok), Create(tick), chain[3].r.animate.set_fill(OK_C, 0.5), run_time=0.5)
            vo.wait_until("Forty minutes later")
            f2 = flag_at(hm("00:52"), 2, -0.6)
            it2 = item(2, "00:52", "the validate step", 1.5)
            it2.shift(UP * 0)
            self.play(FadeOut(VGroup(chain, arrs, tick)), Create(f2[0]), FadeIn(f2[1], scale=0.6),
                      FadeIn(it2, shift=RIGHT * 0.2), run_time=0.7)
            pipe = VGroup(mini_box("chunk", S.GREEN, w=1.3), mini_box("kb-sync", S.GREEN, w=1.45)
                          ).arrange(RIGHT, buff=2.2).move_to([-3.05, 0.3, 0])
            parr = Arrow(pipe[0].get_right(), pipe[1].get_left(), buff=0.05, color=S.GREY, stroke_width=2.5,
                         max_tip_length_to_length_ratio=0.12)
            self.play(FadeIn(pipe), GrowArrow(parr), run_time=0.5)
            vo.wait_until("between chunk")
            val = mini_box("validate", S.GREEN, w=1.5).move_to(parr.get_center() + UP * 0.7)
            self.play(FadeIn(val, shift=DOWN * 0.2), run_time=0.4)
            a1 = Arrow(pipe[0].get_right(), pipe[0].get_right() + RIGHT * 0.36, buff=0.04, color=S.GREY,
                       stroke_width=2.5, max_tip_length_to_length_ratio=0.4)
            a2 = Arrow(pipe[1].get_left() + LEFT * 0.36, pipe[1].get_left(), buff=0.04, color=S.GREY,
                       stroke_width=2.5, max_tip_length_to_length_ratio=0.4)
            self.play(val.animate.move_to(parr.get_center()), ReplacementTransform(parr, VGroup(a1, a2)),
                      val.r.animate.set_fill(S.GREEN, 0.45), run_time=0.7)
            vo.wait_until("At eight in the evening")
            f3 = flag_at(hm("20:13"), 3, -1.0)
            it3 = item(3, "20:13", "the merge: two parents", 1.5)
            it3.shift(DOWN * 0.55)
            self.play(FadeOut(VGroup(pipe, val, a1, a2)), Create(f3[0]), FadeIn(f3[1], scale=0.6),
                      FadeIn(it3, shift=RIGHT * 0.2), run_time=0.7)
            up = Line([-6.0, 0.6, 0], [-3.4, 0.3, 0], color=S.GOLD, stroke_width=4)
            lo = Line([-6.0, -0.2, 0], [-3.4, 0.1, 0], color=S.GOLD, stroke_width=4)
            md = Dot([-3.3, 0.2, 0], radius=0.13, color=S.GOLD)
            river = Line([-3.3, 0.2, 0], [-0.8, 0.2, 0], color=S.GOLD, stroke_width=6)
            self.play(Create(up), Create(lo), run_time=0.6)
            self.play(FadeIn(md, scale=0.5), Create(river), run_time=vo.remaining(minimum=0.5))
        flags = VGroup(f1, f2, f3)

        # 3 ---------------------------------------------------------------- landmark 4: services/ -> src/
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(it1, it1b, it2, it3, up, lo, md, river)), run_time=0.5)
            f4 = flag_at(hm("20:51"), 4, -0.6)
            self.play(Create(f4[0]), FadeIn(f4[1], scale=0.6), run_time=0.5)
            self.play(Indicate(f4[1], color=QUERY_C), run_time=0.5)
            flags.add(f4)
            names = ["data", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice"]
            pre, post, sfx = VGroup(), VGroup(), VGroup()
            for i, n in enumerate(names):
                y = 2.65 - 0.3 * i
                p = mono("services/", 22, S.GREY)
                p.move_to([-6.2 + p.width / 2, y, 0])
                s = mono(n + "/", 22, S.WHITE)
                pre.add(p)
                sfx.add(s)
            for p, s in zip(pre, sfx):
                s.next_to(p, RIGHT, buff=0.05)
            self.play(LaggedStart(*[FadeIn(VGroup(p, s)) for p, s in zip(pre, sfx)], lag_ratio=0.08),
                      run_time=0.9)
            vo.wait_until("The services folder became source")
            for p, s in zip(pre, sfx):
                q = mono("src/", 22, CODE_C)
                q.move_to([-6.2 + q.width / 2, p.get_y(), 0])
                post.add(q)
            self.play(*[ReplacementTransform(p, q) for p, q in zip(pre, post)],
                      *[s.animate.next_to(q, RIGHT, buff=0.05) for s, q in zip(sfx, post)], run_time=1.2)
            vo.wait_until("one container per step")
            head = sans("EACH FOLDER", 20, S.GREY)
            parts = VGroup(*[mono(a, 20, S.WHITE) for a in ANATOMY]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            card_in = VGroup(head, parts).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            card_bg = RoundedRectangle(width=card_in.width + 0.45, height=card_in.height + 0.4, corner_radius=0.14,
                                       stroke_color=CODE_C, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            card_in.move_to(card_bg)
            card = VGroup(card_bg, card_in)
            card.move_to([-3.3 + card.width / 2, 1.6, 0])
            self.play(FadeIn(card_bg), FadeIn(head), run_time=0.4)
            for anc, idx in (("each with a Dockerfile", [0]), ("a uv project", [1, 2]), ("a README", [3]),
                             ("and tests", [4, 5])):
                vo.wait_until(anc)
                self.play(*[FadeIn(parts[i], shift=RIGHT * 0.15) for i in idx], run_time=0.4)
            st = stamp("born 10-19", color=QUERY_C, size=22).next_to(card, RIGHT, buff=0.25).align_to(card, UP)
            self.play(FadeOut(side), run_time=0.3)
            self.play(FadeIn(st, scale=1.6), run_time=0.4)
            vo.wait_until("The same evening")
            web = VGroup(mono("src/", 22, CODE_C), mono("web/", 22, QUERY_C)).arrange(RIGHT, buff=0.05)
            web.move_to([-6.2 + web.width / 2, 2.65 - 0.3 * 7, 0])
            self.play(FadeIn(web, shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("and the first file")
            ci = chip(".github/workflows/tests.yml", S.GREY, size=20)
            ci.move_to([-6.25 + ci.width / 2, -0.05, 0])
            ci_lab = sans("runs the tests on every push", 20, S.GREY).next_to(ci, RIGHT, buff=0.2)
            self.play(FadeIn(ci, shift=UP * 0.15), FadeIn(ci_lab), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.3))
        rename = VGroup(post, sfx, web)

        # 4 ---------------------------------------------------------------- landmark 5: Nova 2.5
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(rename, card, st, ci, ci_lab, side, heading)), run_time=0.5)
            f5 = flag_at(hm("22:13"), 5, -1.0)
            flags.add(f5)
            self.play(Create(f5[0]), FadeIn(f5[1], scale=0.6), run_time=0.5)
            self.play(Indicate(f5[1], color=QUERY_C), run_time=0.5)
            path = mono("src/voice/.../nova_sonic/config.py:6-8", 20, S.GREY)
            code = text_panel(["# Nova 2.5 Sonic since 2026-10-20",
                               "# (validation run 14: 45/50 against",
                               "#  Nova 2's 42/50 ...)",
                               "MODEL_ID = os.environ.get(",
                               "    \"NOVA_SONIC_MODEL_ID\",",
                               "    \"amazon.nova-2-5-sonic\")"], size=20,
                              colors={0: S.GREY, 1: S.GREY, 2: S.GREY}, t2c={"amazon.nova-2-5-sonic": QUERY_C})
            VGroup(path, code).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([-6.25, 1.95, 0], aligned_edge=LEFT)
            ctag = evidence_tag("code").move_to([6.4, -2.4, 0], aligned_edge=RIGHT)
            self.play(FadeIn(path), FadeIn(code, shift=UP * 0.2), FadeOut(gtag), FadeIn(ctag), run_time=0.8)
            vo.wait_until("The switch rides")
            logo = VGroup(sans("the switch rides in the logo commit", 22, S.WHITE),
                          VGroup(mono("a86e1ec", 20, S.GREY), sans("; see its message body", 22, S.WHITE)
                                 ).arrange(RIGHT, buff=0.08)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            logo.move_to([0.9, 2.7, 0], aligned_edge=LEFT)
            self.play(FadeIn(logo, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("The code comment says")
            self.play(Indicate(code.rows[0], color=QUERY_C, scale_factor=1.04), run_time=0.8)
            # ET vs UTC: the same instant on two clocks
            tx0, tx1, t0, t1 = 0.9, 6.3, 20.0, 28.0      # ET hours 20:00 -> 04:00 next day

            def tx(t):
                return tx0 + (tx1 - tx0) * (t - t0) / (t1 - t0)

            ety, uty = 1.45, 0.35
            et_ax = Line([tx0, ety, 0], [tx1, ety, 0], color=S.WHITE, stroke_width=2.5)
            ut_ax = Line([tx0, uty, 0], [tx1, uty, 0], color=S.WHITE, stroke_width=2.5)
            et_l = mono("ET", 20, S.GREY).next_to(et_ax, UP, buff=0.08).align_to(et_ax, LEFT)
            ut_l = mono("UTC", 20, S.GREY).next_to(ut_ax, UP, buff=0.08).align_to(ut_ax, LEFT)
            et_mid = DashedLine([tx(24), ety - 0.15, 0], [tx(24), ety + 0.15, 0], color=S.GREY)
            ut_mid = DashedLine([tx(20), uty - 0.15, 0], [tx(20), uty + 0.15, 0], color=S.GREY)
            et_days = VGroup(mono("10-19", 20, S.GREY).next_to([tx(24) - 0.15, ety, 0], DL, buff=0.12),
                             mono("10-20", 20, S.GREY).next_to([tx(24) + 0.15, ety, 0], DR, buff=0.12))
            ut_days = VGroup(mono("10-20", 20, QUERY_C).next_to([tx(20) + 0.15, uty, 0], DR, buff=0.12))
            self.play(Create(et_ax), Create(ut_ax), FadeIn(VGroup(et_l, ut_l, et_mid, ut_mid, et_days, ut_days)),
                      run_time=0.8)
            vo.wait_until("because the deciding run")
            pt = Dot([tx(20.5), ety, 0], radius=0.1, color=QUERY_C)
            self.play(FadeIn(pt), run_time=0.2)
            self.play(pt.animate.move_to([tx(22.2), ety, 0]), run_time=0.7)
            lab = mono("22:13", 20, QUERY_C).next_to(pt, UP, buff=0.12)
            self.play(FadeIn(lab), run_time=0.3)
            drop = DashedLine([tx(22.2), ety, 0], [tx(22.2), uty, 0], color=QUERY_C)
            pt2 = pt.copy()
            self.play(Create(drop), pt2.animate.move_to([tx(22.2), uty, 0]), run_time=0.6)
            lab2 = mono("02:13", 20, QUERY_C).next_to(pt2, DOWN, buff=0.12)
            note = sans("the night of 10-19 ET = 10-20 UTC", 22, S.WHITE).move_to([3.6, -0.55, 0])
            self.play(FadeIn(lab2), Indicate(ut_days, color=QUERY_C), FadeIn(note), run_time=vo.remaining(0.6))
        utc = VGroup(et_ax, ut_ax, et_l, ut_l, et_mid, ut_mid, et_days, ut_days, pt, pt2, lab, lab2, drop, note)

        # 5 ---------------------------------------------------------------- the scoreboard
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            ttl = serif("Validation runs, night of 10-19 (UTC)", 28, S.WHITE)
            ttl.move_to([-6.3 + ttl.width / 2, 3.3, 0])
            ntag = evidence_tag("notes")
            ntag.move_to([6.4 - ntag.width / 2, -3.2, 0])
            ref = mono("docs/validation/2026-10-19-pipeline-validation.md", 20, S.GREY)
            ref.next_to(ntag, LEFT, buff=0.25)
            Y0, HMAX, X0, SLOT = -2.0, 4.2, -5.25, 0.77
            BW = 0.58
            base = Line([X0 - 0.1, Y0, 0], [X0 + SLOT * 15 + 0.05, Y0, 0], color=S.GREY, stroke_width=2)
            grid = VGroup()
            for frac, t in ((0.5, "50%"), (1.0, "100%")):
                grid.add(DashedLine([X0 - 0.1, Y0 + HMAX * frac, 0], [X0 + SLOT * 15, Y0 + HMAX * frac, 0],
                                    color=S.GREY_DARK, dash_length=0.08))
                grid.add(mono(t, 20, S.GREY).next_to([X0 - 0.1, Y0 + HMAX * frac, 0], LEFT, buff=0.08))
            self.play(FadeIn(ttl), Create(base), FadeIn(grid), FadeIn(ntag), FadeIn(ref), run_time=0.8)

            def slot_x(i):
                return X0 + SLOT * (i + 0.5)

            def make_bar(i, passed, bank, color=CODE_C, ghost=False):
                h = HMAX * passed / bank
                if ghost:
                    r = DashedVMobject(Rectangle(width=BW, height=h, stroke_color=S.GREY, stroke_width=2.5),
                                       num_dashes=24)
                else:
                    r = Rectangle(width=BW, height=h, stroke_width=0).set_fill(color, 0.85)
                r.move_to([slot_x(i), Y0 + h / 2, 0])
                top = mono(str(passed), 20, S.GREY if ghost else S.WHITE).next_to(r, UP, buff=0.08)
                rn = mono(str(SCOREBOARD[min(i, 13)][0]), 20, S.GREY).move_to([slot_x(i), Y0 - 0.25, 0])
                bk = mono(f"/{bank}", 20, S.GREY).move_to([slot_x(i), Y0 - 0.58, 0])
                g = VGroup(r, top, rn, bk)
                g.r, g.top = r, top
                return g

            run_lab = sans("run", 20, S.GREY).next_to([X0 - 0.1, Y0 - 0.25, 0], LEFT, buff=0.08)
            bank_lab = sans("bank", 20, S.GREY).next_to([X0 - 0.1, Y0 - 0.58, 0], LEFT, buff=0.08)
            bars = [make_bar(i, p, b) for i, (_, p, b) in enumerate(SCOREBOARD)]

            def grow(gs, rt):
                anims = []
                for g in gs:
                    anims.append(GrowFromEdge(g.r, DOWN))
                    anims.append(FadeIn(VGroup(g.top, g[2], g[3])))
                return LaggedStart(*anims, lag_ratio=0.1, run_time=rt)

            self.play(FadeIn(run_lab), FadeIn(bank_lab), run_time=0.3)
            vo.wait_until("Run one passed")
            self.play(grow(bars[0:1], 0.7))
            vo.wait_until("run three, all eleven")
            self.play(grow(bars[1:3], 0.8))
            vo.wait_until("The bank grew to fourteen")
            self.play(grow(bars[3:9], 1.6))
            vo.wait_until("Then it jumped to fifty")
            chart = VGroup(base, grid, *bars[:9])
            self.play(Wiggle(chart, scale_value=1.02, rotation_angle=0.015 * TAU), run_time=0.8)
            harder = pill("bank 14 → 50: the test got harder", QUERY_C, size=22)
            harder.move_to([3.6, 2.85, 0])
            self.play(FadeIn(harder, shift=DOWN * 0.2), run_time=0.5)
            vo.wait_until("thirty-six, thirty-nine")
            self.play(grow(bars[9:11], 0.8))
            vo.wait_until("then thirty-eight")
            bars[11].r.set_fill(BAD_C, 0.9)
            self.play(grow(bars[11:12], 0.5))
            vo.wait_until("then forty-one")
            self.play(grow(bars[12:13], 0.5))
            vo.wait_until("And after midnight")
            midx = X0 + SLOT * 13
            mid = DashedLine([midx, Y0, 0], [midx, Y0 + HMAX + 0.3, 0], color=S.GREY)
            mid_l = sans("after midnight UTC", 20, S.GREY).next_to(mid, UP, buff=0.08)
            self.play(FadeOut(harder), Create(mid), FadeIn(mid_l), run_time=0.6)
            self.play(grow(bars[13:14], 0.6))
            ghost = make_bar(14, 42, 50, ghost=True)
            ghost[2].set_opacity(0)
            self.play(Create(ghost.r), FadeIn(ghost.top), FadeIn(ghost[3]), run_time=0.7)
            legend = VGroup(VGroup(Square(0.22, stroke_width=0).set_fill(CODE_C, 0.85), sans("Nova 2.5", 20)
                                   ).arrange(RIGHT, buff=0.1),
                            VGroup(DashedVMobject(Square(0.22, stroke_color=S.GREY, stroke_width=2), num_dashes=8),
                                   sans("Nova 2, rescored", 20, S.GREY)).arrange(RIGHT, buff=0.1)
                            ).arrange(RIGHT, buff=0.35)
            legend.move_to([6.35 - legend.width / 2, 3.3, 0])
            self.play(FadeIn(legend), run_time=vo.remaining(minimum=0.5))
        board = VGroup(ttl, base, grid, run_lab, bank_lab, *bars, ghost, mid, mid_l, legend, ref, ntag)

        # 6 ---------------------------------------------------------------- run 12 and the spelled-out number
        with self.voiceover(SAY[5]) as vo:
            r12 = bars[11]
            note = VGroup(sans("+2 fixed by curated content", 22, OK_C),
                          sans("−4 slipped: variance, exact words", 22, BAD_C)).arrange(DOWN, aligned_edge=LEFT,
                                                                                         buff=0.1)
            nbg = RoundedRectangle(width=note.width + 0.3, height=note.height + 0.24, corner_radius=0.1,
                                   stroke_color=S.GREY, stroke_width=1.5).set_fill(S.BG, 0.95)
            note.move_to(nbg)
            ncard = VGroup(nbg, note).move_to([0.9, 2.05, 0])
            nl = Line(ncard.get_corner(DR) + LEFT * 0.3, r12.top.get_top() + UP * 0.05, color=S.GREY,
                      stroke_width=1.5)
            self.play(*[b.animate.set_opacity(0.2) for b in bars[:9]], run_time=0.4)
            self.play(Indicate(r12.r, color=BAD_C), FadeIn(ncard), Create(nl), run_time=0.9)
            vo.wait_until("the model words things")
            self.play(Indicate(note[1], color=BAD_C, scale_factor=1.05), run_time=0.8)
            vo.wait_until("And our running example")
            self.play(FadeOut(VGroup(board, ncard, nl)), run_time=0.6)
            # run 14 alone, large, with its ghost
            BY0, BH = -1.7, 3.6
            r14 = Rectangle(width=0.9, height=BH * 45 / 50, stroke_width=0).set_fill(CODE_C, 0.85)
            r14.move_to([-5.2, BY0 + r14.height / 2, 0])
            g14 = DashedVMobject(Rectangle(width=0.9, height=BH * 42 / 50, stroke_color=S.GREY, stroke_width=2.5),
                                 num_dashes=28).move_to([-4.0, BY0 + BH * 42 / 100, 0])
            b14 = Line([-5.9, BY0, 0], [-3.3, BY0, 0], color=S.GREY, stroke_width=2)
            v14 = mono("45", 26, S.WHITE).next_to(r14, UP, buff=0.1)
            vg = mono("42", 22, S.GREY).next_to(g14, UP, buff=0.1)
            l14 = VGroup(sans("Nova 2.5", 20, S.WHITE).move_to([-5.2, BY0 - 0.3, 0]),
                         sans("Nova 2", 20, S.GREY).move_to([-4.0, BY0 - 0.3, 0]),
                         mono("run 14, of 50", 20, S.GREY).move_to([-4.6, BY0 - 0.65, 0]))
            self.play(FadeIn(VGroup(b14, r14, g14, vg, l14)), FadeIn(v14), run_time=0.7)
            vo.wait_until("first scored only forty-two")
            v42 = mono("42", 26, S.WHITE).move_to([r14.get_x(), BY0 + BH * 42 / 50 + 0.1 + v14.height / 2, 0])
            self.play(r14.animate.stretch_to_fit_height(BH * 42 / 50, about_edge=DOWN),
                      ReplacementTransform(v14, v42), run_time=0.9)
            vo.wait_until("because it spelled")
            exp_l = sans("the check expects", 22, S.GREY)
            exp_v = mono("$2,982", 36, QUERY_C)
            said_l = sans("Nova 2.5 said", 22, S.GREY)
            said_v = serif("two thousand nine hundred eighty two dollars", 28, S.WHITE)
            top_row = VGroup(exp_l, exp_v).arrange(DOWN, buff=0.12)
            bot_row = VGroup(said_l, said_v).arrange(DOWN, buff=0.12)
            top_row.move_to([1.6, 2.0, 0])
            bot_row.move_to([1.6, -0.6, 0])
            neq = mono("≠", 48, BAD_C).move_to([1.6, 0.75, 0])
            self.play(FadeIn(bot_row, shift=UP * 0.2), run_time=0.6)
            self.play(FadeIn(top_row, shift=DOWN * 0.2), FadeIn(neq, scale=1.4), run_time=0.7)
            ref2 = mono("pipeline-validation.md:843-847", 20, S.GREY)
            ntag2 = evidence_tag("notes")
            refrow = VGroup(ref2, ntag2).arrange(RIGHT, buff=0.25)
            refrow.move_to([6.4 - refrow.width / 2, -2.6, 0])
            self.play(FadeIn(refrow), run_time=0.4)
            vo.wait_until("Once the harness learned")
            eq = mono("=", 48, OK_C).move_to(neq)
            self.play(ReplacementTransform(neq, eq), run_time=0.6)
            v45 = mono("45", 26, S.WHITE).move_to([r14.get_x(), BY0 + BH * 45 / 50 + 0.1 + v42.height / 2, 0])
            self.play(r14.animate.stretch_to_fit_height(BH * 45 / 50, about_edge=DOWN),
                      ReplacementTransform(v42, v45), run_time=vo.remaining(minimum=0.8))

        # 7 ---------------------------------------------------------------- why a rename is a milestone
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            parts2 = VGroup(*[mono(a, 22, S.WHITE) for a in ANATOMY]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            pbg = RoundedRectangle(width=parts2.width + 0.45, height=parts2.height + 0.4, corner_radius=0.14,
                                   stroke_color=CODE_C, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            parts2.move_to(pbg)
            acard = VGroup(pbg, parts2).move_to([-4.6, 0.9, 0])
            st2 = stamp("born 10-19", color=QUERY_C, size=22).next_to(acard, UP, buff=0.15)
            self.play(FadeIn(acard), FadeIn(st2, scale=1.5), run_time=0.8)
            vo.wait_until("Because the shape is a promise")
            promise = serif("the shape is a promise", 30, QUERY_C).move_to([1.8, 3.1, 0])
            self.play(Write(promise), run_time=0.8)
            claims = VGroup(serif("the same six parts in every folder", 26),
                            serif("the TF finds the API service where the template says", 26),
                            serif("Dockerfiles, Compose, CI all point at these paths", 26))
            for c, y in zip(claims, (2.1, 0.9, -0.3)):
                if c.width > 8.3:
                    c.scale_to_fit_width(8.3)
                c.move_to([-2.0 + c.width / 2, y, 0])
            arrows = VGroup(*[Arrow(acard.get_right(), c.get_left(), buff=0.12, color=S.GREY, stroke_width=2.5,
                                    max_tip_length_to_length_ratio=0.15) for c in claims])
            for anc, i in (("Every folder now has", 0), ("a teaching fellow finds", 1), ("and every later file", 2)):
                vo.wait_until(anc)
                self.play(GrowArrow(arrows[i]), FadeIn(claims[i], shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("The next evening")
            rb2 = ribbon(y=-3.15, size=22, cursor="10-19")
            self.play(FadeIn(rb2), run_time=0.5)
            fl = branch_flag("milestone2", "M2", size=22)
            fl.move_to([rb2.x("10-20"), -2.72 + fl.height / 2, 0], aligned_edge=LEFT)
            fl.shift(RIGHT * (rb2.x("10-20") - fl[0].get_x()))
            sha = mono("f2b9f1e", 20, S.GREY).next_to(fl, RIGHT, buff=0.15)
            chips = see_chips("E3", "E6", "E11")
            chips.move_to([6.4 - chips.width / 2, -1.6, 0])
            self.play(rb2.cursor.animate.move_to(rb2.cursor_at("10-20")), FadeIn(fl, shift=UP * 0.2), FadeIn(sha),
                      FadeIn(chips), rb2.band["M2"][0].animate.set_fill(S.WHITE, 0.18), run_time=vo.remaining(0.8))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)
        card = pause_and_ponder(self, "Nova 2.5 beat Nova 2\nby 3 points out of 50,\none run each.\n"
                                      "Is that enough to switch?", seconds=8)

        # 8 ---------------------------------------------------------------- the answer
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(card), run_time=0.5)
            # left: the 3-point gap; right: run 12's wobble
            BY0, BH = -0.2, 2.6
            gb1 = Rectangle(width=0.8, height=BH * 45 / 50, stroke_width=0).set_fill(CODE_C, 0.85
                                                                                       ).move_to([-5.0, BY0 + BH * 0.45, 0])
            gb2 = DashedVMobject(Rectangle(width=0.8, height=BH * 42 / 50, stroke_color=S.GREY, stroke_width=2.5),
                                 num_dashes=24).move_to([-3.9, BY0 + BH * 0.42, 0])
            gl = VGroup(mono("45", 22).next_to(gb1, UP, buff=0.08), mono("42", 22, S.GREY).next_to(gb2, UP, buff=0.08))
            gap = VGroup(sans("the gap: 3 points", 24, QUERY_C)).move_to([-4.45, -0.6, 0])
            gnames = VGroup(sans("Nova 2.5", 20).move_to([-5.0, BY0 - 0.0, 0]).shift(DOWN * 0.0),
                            sans("Nova 2", 20, S.GREY))
            gnames[0].next_to(gb1, DOWN, buff=0.1)
            gnames[1].next_to(gb2, DOWN, buff=0.1)
            gap.next_to(VGroup(gnames), DOWN, buff=0.25)
            left = VGroup(gb1, gb2, gl, gnames, gap)
            wb = VGroup(mono("run 11 → run 12", 22, S.WHITE),
                        sans("+2 fixed,  −4 slipped", 24, BAD_C),
                        sans("one run wobbles by a few points", 24, QUERY_C)).arrange(DOWN, aligned_edge=LEFT,
                                                                                     buff=0.2)
            wb.move_to([-1.9, 1.3, 0], aligned_edge=LEFT)
            self.play(FadeIn(left), run_time=0.6)
            vo.wait_until("run twelve just showed")
            self.play(FadeIn(wb[0]), FadeIn(wb[1]), run_time=0.5)
            self.play(Indicate(wb[1], color=BAD_C), Indicate(gap, color=QUERY_C), FadeIn(wb[2]), run_time=1.0)
            vo.wait_until("The stronger evidence")
            green = VGroup(sans("TEAM NOTES · pipeline-validation.md:854-856", 20, S.GREY),
                           serif("“not one Nova 2.5 reply contained a forbidden phrase”", 28, OK_C)
                           ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            gbg = RoundedRectangle(width=green.width + 0.4, height=green.height + 0.3, corner_radius=0.12,
                                   stroke_color=OK_C, stroke_width=2).set_fill(OK_C, 0.08)
            green.move_to(gbg)
            gcard = VGroup(gbg, green).move_to([0, -1.75, 0])
            self.play(FadeIn(gcard, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("Repeating both runs")
            inf = evidence_tag("inferred", "repeat both runs to settle the 3 points")
            inf.move_to([0, -3.0, 0])
            self.play(FadeIn(inf, shift=UP * 0.15), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
