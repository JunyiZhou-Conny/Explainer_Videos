"""S05 · Retrieve's nine stops (V-E4b swimlane; V-D starts at stop 4).

1. retrieve fills the screen: door 8080, five counters (endpoints). 2. Locks on three, GOLD coin slots on two.
3. The nine-stop lane moves to the top; stop 1 the key (bouncer): no key -> waved through; wrong key -> 401, Bedrock 0.
4. Stop 2 the form: query 2-1000, top_k 1-20, one of four modes; {"query": "x"} -> 422. Coins untouched.
5. The side door: CAREONEX_KB_ID, else STS -> bucket -> config/knowledge-base.json (first lookup only) -> else 503.
6. The mock switch: stops 3-9 grey out, a FAKE box with 14 cards answers (Conny, 11-23).
7. Stop 3: alias table, MLTSS -> two exact labels; the orAll filter JSON; unknown name -> no filter.
8. Stop 4: one PINK arrow, numberOfResults 10. 9. Ponder: how many Bedrock searches? (8 s)
10. Two: the curated summary card. 11. Why its own search: JACC web page $1,156 above curated ~$1,090; trigger rule.
12. Two arrows leave at once (helper 1 / helper 2, 73 ms), 0.30 s each, the voice tool 334 ms not ~600.
13. Three traps: API.md says one; latency_ms times the main search only; searches=1 counts variants.
14. Conny's integration test asserts two calls. 15. Quick check q4; stops 5-9 glow: next, our rules.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (CARD_C, COST_C, CURATED_LINE, ERR_401, ERR_C, LIB_C, LINE_C, NARRATION, NOTE_C, NOVA_C,
                    QUESTION_C, STOPS, TIMING, TRACKER_STOPS, WEB_C, answer_card, chip, coin_slot, corner_label,
                    door, measured, mono, pushpin, quick_check, sans, serif, source_tag, stamp, sticky, stopwatch,
                    strike, tag_box, token)

SAY = NARRATION["S05"]

PLATE_LABELS = [("key", ""), ("validate", ""), ("filter", ""), ("ask 10", "+ curated"), ("drop", "unverified"),
                ("prefer", "latest"), ("rerank", "(off)"), ("curated", "pin"), ("cut to 5", "")]


def tracker(active=None):
    """The episode tracker (common.TRACKER_STOPS) in tight serif chips (labels >= 20 pt), inside the safe area."""
    chips = []
    for i, name in enumerate(TRACKER_STOPS):
        on = i == active
        t = serif(name, 20)
        bg = RoundedRectangle(width=t.width + 0.2, height=t.height + 0.2, corner_radius=0.1,
                              stroke_color=LINE_C if on else S.GREY_DARK, stroke_width=2)
        bg.set_fill(LINE_C if on else S.GREY_DARK, 0.35 if on else 0.08)
        t.move_to(bg)
        chips.append(VGroup(bg, t))
    row = VGroup(*chips).arrange(RIGHT, buff=0.08)
    row.move_to([0, 3.6 - 0.05 - row.height / 2, 0])
    return row


def code_block(lines, size=20, t2c=None, color=S.WHITE, border=S.GREY_DARK):
    """Monospace panel that keeps indentation (Text drops leading spaces, so indent by hand). .rows[i]."""
    rows = VGroup()
    cw = mono("0" * 20, size).width / 20
    for ln in lines:
        ind = len(ln) - len(ln.lstrip(" "))
        body = ln.lstrip(" ") or "|"
        t = Text(body, font="DejaVu Sans Mono", font_size=size, color=color,
                 t2c={k: v for k, v in (t2c or {}).items() if k in body})
        if not ln.strip():
            t.set_opacity(0)
        t.indent = ind
        rows.add(t)
    rows.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    for t in rows:
        t.shift(RIGHT * cw * t.indent)
    bg = RoundedRectangle(width=rows.width + 0.5, height=rows.height + 0.4, corner_radius=0.12,
                          stroke_color=border, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def lane_plate(n, l1, l2, width):
    num = mono(str(n), 24, WEB_C)
    rows = [num, serif(l1, 20)]
    if l2:
        rows.append(serif(l2, 20))
    inner = VGroup(*rows).arrange(DOWN, buff=0.06)
    frame = RoundedRectangle(width=width, height=1.15, corner_radius=0.1, stroke_color=WEB_C,
                             stroke_width=2).set_fill(WEB_C, 0.08)
    inner.move_to(frame)
    if n == 7:
        frame = DashedVMobject(frame, num_dashes=30)
    g = VGroup(frame, inner)
    g.frame, g.num = frame, num
    return g


def lane():
    w = (12.6 - 8 * 0.08) / 9
    plates = [lane_plate(n, a, b, w) for n, (a, b) in zip(range(1, 10), PLATE_LABELS)]
    row = VGroup(*plates).arrange(RIGHT, buff=0.08).move_to(UP * 2.42)
    row.plates = plates
    return row


def lock_icon(color=NOTE_C, s=1.0):
    body = RoundedRectangle(width=0.32, height=0.24, corner_radius=0.04, stroke_color=color,
                            stroke_width=2).set_fill(color, 0.6)
    shackle = Arc(radius=0.1, start_angle=0, angle=PI, stroke_color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=-0.01)
    return VGroup(body, shackle).scale(s)


def counter(path, what, width=2.2):
    p = mono(path, 24, NOTE_C)
    w = serif(what, 20, S.GREY)
    inner = VGroup(p, w).arrange(DOWN, buff=0.12)
    frame = RoundedRectangle(width=width, height=1.3, corner_radius=0.1, stroke_color=LINE_C,
                             stroke_width=2).set_fill(LINE_C, 0.06)
    inner.move_to(frame)
    g = VGroup(frame, inner)
    g.frame = frame
    return g


def kb_box(width=3.0, sub="Knowledge Base"):
    return tag_box("aws · bedrock", "Bedrock KB", sub, NOVA_C, width=width, fill=0.08, name_size=24)


def card_glyph(color=CARD_C, w=0.34, h=0.44):
    return Rectangle(width=w, height=h, stroke_color=color, stroke_width=1.5).set_fill(color, 0.35)


class NineStops(VoiceScene):
    def clear_detail(self, run_time=0.5):
        keep = {id(self.trk)}
        if getattr(self, "ln", None) is not None:
            keep |= {id(self.ln)} | {id(p) for p in self.ln.plates}
        gone = [m for m in self.mobjects if id(m) not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def light(self, i, on=True):
        """Animations that light (or unlight) plate i (1-based)."""
        p = self.ln.plates[i - 1]
        fr = p.frame
        if on:
            return [fr.animate.set_stroke(QUESTION_C, width=3).set_fill(WEB_C, 0.3)]
        return [fr.animate.set_stroke(WEB_C, width=2).set_fill(WEB_C, 0.08)]

    def construct(self):
        self.trk = tracker(3)

        # 1 ------------------------------------------------------------ the counters behind door 8080
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.4)
            big = RoundedRectangle(width=12.0, height=5.6, corner_radius=0.2, stroke_color=WEB_C,
                                   stroke_width=3).set_fill(WEB_C, 0.05).move_to(DOWN * 0.45 + RIGHT * 0.3)
            lab = VGroup(sans("CONTAINER", 22, WEB_C), mono("retrieve", 30),
                         serif("a small FastAPI program", 24, S.GREY)).arrange(RIGHT, buff=0.25, aligned_edge=DOWN)
            lab.move_to(big.get_corner(UL) + RIGHT * (lab.width / 2 + 0.7) + DOWN * 0.45)
            d = door("8080", height=1.0).next_to(big, LEFT, buff=-0.21).shift(UP * 0.2)
            self.play(FadeIn(big), FadeIn(lab), FadeIn(d), run_time=0.9)
            src = mono("retrieve/app.py:78-158", 20, S.GREY).next_to(lab, DOWN, buff=0.12).align_to(lab, LEFT)
            fn = chip("the real work: one function, retrieve()", WEB_C, size=22, mono_font=False)
            fn.move_to(big.get_bottom() + UP * 0.55)
            self.play(FadeIn(src), FadeIn(fn), run_time=0.6)
            vo.wait_until("First, the counters")
            specs = [("/", "I'm alive"), ("/health", "I'm alive"), ("/retrieve", "searches"),
                     ("/rerank", "re-orders"), ("/corpus", "lists S3 docs")]
            self.counters = VGroup(*[counter(p, w) for p, w in specs]).arrange(RIGHT, buff=0.12)
            self.counters.move_to([0.45, big.get_center()[1] + 0.05, 0])
            foot = chip("+ FastAPI's own /docs, /openapi.json · keyless · see E1/E9", S.GREY, size=20,
                        mono_font=False).next_to(self.counters, DOWN, buff=0.3)
            vo.wait_until("Slash, and slash health")
            self.play(FadeIn(self.counters[0], shift=UP * 0.1), FadeIn(self.counters[1], shift=UP * 0.1), run_time=0.6)
            for anchor, i in (("Slash retrieve searches", 2), ("Slash rerank", 3), ("Slash corpus", 4)):
                vo.wait_until(anchor)
                self.play(FadeIn(self.counters[i], shift=UP * 0.1), run_time=0.5)
                if i == 3:
                    off = chip("off in just up → 503", ERR_C, size=20, mono_font=False)
                    off.next_to(self.counters[3], UP, buff=0.12)
                    vo.wait_until("answers 503")
                    self.play(FadeIn(off), run_time=0.4)
            self.play(FadeIn(foot), run_time=0.5)
            self.s1 = VGroup(big, lab, d, src, fn, foot, off)

        # 2 ------------------------------------------------------------ locks and coin slots
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(self.s1[5]), FadeOut(self.s1[4]), run_time=0.3)
            locks = VGroup(*[lock_icon().next_to(self.counters[i].frame, DOWN, buff=0.18) for i in (2, 3, 4)])
            self.play(LaggedStart(*[FadeIn(lk, shift=DOWN * 0.15) for lk in locks], lag_ratio=0.3), run_time=0.9)
            kl = serif("needs the key", 22, NOTE_C).next_to(locks, DOWN, buff=0.15)
            self.play(FadeIn(kl), run_time=0.4)
            vo.wait_until("Two of them can cost money")
            coins = VGroup(*[coin_slot(0.4).next_to(locks[j], RIGHT, buff=0.15) for j in (0, 2)])
            self.play(LaggedStart(*[FadeIn(c, scale=1.4) for c in coins], lag_ratio=0.3), run_time=0.7)
            vo.wait_until("retrieve asks Bedrock")
            aw = VGroup(chip("Bedrock", NOVA_C, size=20, mono_font=False).next_to(coins[0], DOWN, buff=0.55),
                        chip("S3", NOVA_C, size=20, mono_font=False).next_to(coins[1], DOWN, buff=0.55))
            self.play(FadeIn(aw[0], shift=DOWN * 0.1), Indicate(coins[0], color=COST_C), run_time=0.6)
            vo.wait_until("corpus reads S3")
            self.play(FadeIn(aw[1], shift=DOWN * 0.1), Indicate(coins[1], color=COST_C), run_time=0.6)

        # 3 ------------------------------------------------------------ the lane; stop 1, the key
        with self.voiceover(SAY[2]) as vo:
            self.ln = None
            self.clear_detail()
            self.ln = lane()
            self.play(LaggedStart(*[FadeIn(p, shift=RIGHT * 0.2) for p in self.ln.plates], lag_ratio=0.12),
                      run_time=1.4)
            vo.wait_until("Fast API runs two checks")
            br = Brace(VGroup(*self.ln.plates[:2]), DOWN, color=S.GREY)
            bt = serif("FastAPI, before our code", 22, S.GREY).next_to(br, DOWN, buff=0.08).align_to(self.ln.plates[0], LEFT)
            self.play(FadeIn(br), FadeIn(bt), *self.light(1), *self.light(2), run_time=0.6)
            vo.wait_until("Stop one is the key")
            self.play(FadeOut(br), FadeOut(bt), *self.light(2, False), run_time=0.4)
            gate = VGroup(Line(UP * 0.55, DOWN * 0.55, color=NOTE_C, stroke_width=6),
                          Circle(radius=0.16, color=NOTE_C, stroke_width=3).shift(UP * 0.8))
            gate.move_to(LEFT * 1.0 + DOWN * 0.15)
            gl = VGroup(mono("dependencies=[Depends(require_api_key)]", 20, NOTE_C),
                        mono("app.py:137 · api/auth.py:27-33", 20, S.GREY)).arrange(DOWN, buff=0.08)
            gl.move_to(UP * 1.15)
            self.play(FadeIn(gate), FadeIn(gl), run_time=0.6)
            # run A: no key set
            vo.wait_until("With no key set")
            ra = serif("no key set (your laptop)", 22, S.GREY).move_to(LEFT * 4.6 + UP * 0.25)
            tok = token().move_to(LEFT * 6.0 + DOWN * 0.2)
            self.play(FadeIn(ra), FadeIn(tok), run_time=0.3)
            self.play(tok.animate.move_to(RIGHT * 2.5 + DOWN * 0.2), run_time=1.0, rate_func=linear)
            log = code_block(["log: API key check is off"], size=20, color=S.GREY).move_to(RIGHT * 4.0 + UP * 0.25)
            self.play(FadeOut(tok), FadeIn(log), run_time=0.5)
            # run B: key set, wrong header
            vo.wait_until("With a key set")
            rb = serif("key set · wrong header", 22, S.GREY).move_to(LEFT * 4.6 + DOWN * 1.05)
            tok2 = token().move_to(LEFT * 6.0 + DOWN * 1.45)
            self.play(FadeIn(rb), FadeIn(tok2), run_time=0.3)
            self.play(tok2.animate.move_to(LEFT * 1.15 + DOWN * 1.45), run_time=0.7, rate_func=linear)
            self.play(tok2.animate.set_color(ERR_C).move_to(LEFT * 5.0 + DOWN * 1.45), run_time=0.6)
            err = code_block(['401 {"error":"unauthorized",',
                              '     "message":"Missing or wrong x-api-key header."}'], size=20, color=ERR_C,
                             border=ERR_C).move_to(DOWN * 2.3)
            code401 = VGroup()
            self.play(FadeOut(tok2), FadeIn(err), FadeIn(code401), run_time=0.5)
            vo.wait_until("the Bedrock counter")
            bc = VGroup(serif("Bedrock calls:", 24), mono("0", 28, S.GREEN)).arrange(RIGHT, buff=0.15)
            bc.move_to(RIGHT * 4.3 + DOWN * 1.05)
            tags = VGroup(stamp("11-11", "Helen", "key and error shape"), measured(),
                          chip("AC215 L18 05:42", S.GREY, size=20, mono_font=False)).arrange(RIGHT, buff=0.25)
            tags.move_to(DOWN * 3.2)
            self.play(FadeIn(bc), FadeIn(tags), run_time=0.6)

        # 4 ------------------------------------------------------------ stop 2, the form
        with self.voiceover(SAY[3]) as vo:
            self.clear_detail()
            self.play(*self.light(1, False), *self.light(2), run_time=0.4)
            form = VGroup(sans("THE FORM · api/models.py:16-25", 20, S.GREY),
                          mono("query        2 – 1,000 characters", 22),
                          mono("top_k        1 – 20", 22),
                          mono("search_mode  one of four", 22)).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            fbg = RoundedRectangle(width=form.width + 0.5, height=form.height + 0.4, corner_radius=0.12,
                                   stroke_color=WEB_C, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            fbg.move_to(form)
            fg = VGroup(fbg, form).move_to(RIGHT * 2.2 + UP * 0.4)
            vo.wait_until("The body must fit")
            self.play(FadeIn(fg), run_time=0.6)
            for i, anchor in ((1, "a query of 2"), (2, "top K from"), (3, "and one of four")):
                vo.wait_until(anchor)
                self.play(Indicate(form[i], color=QUESTION_C, scale_factor=1.05), run_time=0.5)
            vo.wait_until("A query of one letter")
            bad = mono('{"query": "x"}', 22, QUESTION_C).move_to(LEFT * 4.7 + UP * 0.4)
            self.play(FadeIn(bad, shift=RIGHT * 0.2), run_time=0.4)
            self.play(bad.animate.next_to(fg, LEFT, buff=0.05), run_time=0.6)
            self.play(bad.animate.set_color(ERR_C).move_to(LEFT * 4.7 + DOWN * 0.6), run_time=0.6)
            err = code_block(['{"detail":[{"type":"string_too_short", …',
                              ' "msg":"String should have at least 2 characters"}]}'], size=20, color=ERR_C,
                             border=ERR_C).move_to(DOWN * 1.75 + RIGHT * 0.4)
            c422 = mono("422", 26, ERR_C).next_to(err, LEFT, buff=0.15)
            self.play(FadeIn(err), FadeIn(c422), run_time=0.5)
            vo.wait_until("Both refusals")
            cs = coin_slot(0.45)
            ok = VGroup(cs, serif("no coin spent: both refusals come first", 24, S.GREEN)).arrange(RIGHT, buff=0.2)
            ok.move_to(DOWN * 3.05)
            self.play(FadeIn(ok), run_time=0.6)

        # 5 ------------------------------------------------------------ the side door: where is the library?
        with self.voiceover(SAY[4]) as vo:
            self.clear_detail()
            p2 = self.ln.plates[1]
            sd = door("?", height=0.4)[0].next_to(p2, DOWN, buff=0.1)
            q = serif("where is the library?", 24, QUESTION_C).next_to(sd, RIGHT, buff=0.2)
            cfg = mono("config.py:36-46", 20, S.GREY).next_to(q, RIGHT, buff=0.3)
            self.play(FadeIn(sd), FadeIn(q), FadeIn(cfg), run_time=0.6)
            vo.wait_until("Retrieve reads the knowledge base")
            env = sticky("CAREONEX_KB_ID", "<kb id>").move_to(LEFT * 4.8 + UP * 0.3)
            self.play(FadeIn(env, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("If that isn't set")
            env_x = Cross(env, stroke_color=ERR_C, stroke_width=4).scale(0.6)
            s3 = tag_box("s3", "config/knowledge-base.json", "written by kb-sync", NOVA_C, width=5.3, fill=0.08,
                         name_size=22).move_to(RIGHT * 2.65 + UP * 0.3)
            a1 = Arrow(env.get_right(), s3.frame.get_left(), buff=0.1, color=S.GREY, stroke_width=3)
            el = serif("not set →", 22, S.GREY).next_to(a1, UP, buff=0.05)
            self.play(Create(env_x), GrowArrow(a1), FadeIn(el), FadeIn(s3), run_time=0.8)
            vo.wait_until("To name that bucket")
            sts = tag_box("aws · sts", "STS", "who am I?", NOVA_C, width=2.4, fill=0.08, name_size=24)
            sts.move_to(LEFT * 3.6 + DOWN * 1.6)
            self.play(FadeIn(sts), run_time=0.5)
            acct = mono("→ account number", 20, NOVA_C).next_to(sts, RIGHT, buff=0.2)
            bucket = mono("bucket ac215-program-kb-<TEAM_ACCOUNT_ID>", 20, NOTE_C).next_to(acct, DOWN, buff=0.15)
            bucket.align_to(acct, LEFT)
            self.play(FadeIn(acct), run_time=0.5)
            self.play(FadeIn(bucket), run_time=0.5)
            a2 = DashedLine(bucket.get_top() + RIGHT * 1.4, s3.frame.get_bottom() + RIGHT * 0.5, color=NOVA_C,
                            stroke_width=2)
            self.play(Create(a2), run_time=0.5)
            vo.wait_until("That happens once")
            once = chip("first lookup only, then cached", S.GREEN, size=22, mono_font=False).move_to(DOWN * 2.85 + LEFT * 2.2)
            self.play(FadeIn(once), run_time=0.5)
            vo.wait_until("So no I D lives")
            noid = serif("no ID in the code", 24, S.GREEN).move_to([4.4, -1.0, 0])
            self.play(FadeIn(noid), run_time=0.4)
            vo.wait_until("If neither works")
            e503 = chip("neither → 503", ERR_C, size=22, mono_font=False).next_to(once, RIGHT, buff=0.5)
            self.play(FadeIn(e503, shift=UP * 0.1), run_time=0.5)

        # 6 ------------------------------------------------------------ the mock switch
        with self.voiceover(SAY[5]) as vo:
            self.clear_detail()
            track = RoundedRectangle(width=1.0, height=0.46, corner_radius=0.23, stroke_color=NOTE_C, stroke_width=2)
            knob = Circle(radius=0.17, color=NOTE_C, fill_opacity=1).move_to(track.get_left() + RIGHT * 0.24)
            sw = VGroup(track, knob)
            swl = mono("CAREONEX_MOCK=1", 24, NOTE_C).next_to(sw, RIGHT, buff=0.25)
            swg = VGroup(sw, swl).move_to(LEFT * 3.6 + UP * 0.6)
            arrow = Arrow(self.ln.plates[1].get_bottom(), swg.get_top(), buff=0.1, color=S.GREY, stroke_width=2)
            self.play(FadeIn(swg), GrowArrow(arrow), run_time=0.6)
            self.play(knob.animate.move_to(track.get_right() + LEFT * 0.24).set_color(NOVA_C),
                      track.animate.set_fill(NOVA_C, 0.3), run_time=0.5)
            for p in self.ln.plates[2:]:
                p.save_state()
            dims = [p.animate.set_opacity(0.2) for p in self.ln.plates[2:]]
            self.play(*dims, run_time=0.6)
            vo.wait_until("a fake box")
            fake_r = RoundedRectangle(width=5.0, height=2.3, corner_radius=0.15, stroke_color=NOVA_C, stroke_width=2)
            fake = DashedVMobject(fake_r, num_dashes=60).move_to(RIGHT * 3.0 + DOWN * 0.6)
            fl = VGroup(sans("FAKE", 22, NOVA_C), mono("app.py:140-141", 20, S.GREY)).arrange(RIGHT, buff=0.3)
            fl.next_to(fake, UP, buff=0.1)
            cards = VGroup(*[card_glyph() for _ in range(14)]).arrange_in_grid(rows=2, cols=7, buff=0.15)
            cards.move_to(fake.get_center() + UP * 0.25)
            qu = mono("queries_used: []", 20, NOVA_C).next_to(cards, DOWN, buff=0.2)
            self.play(Create(fake), FadeIn(fl), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in cards], lag_ratio=0.08), FadeIn(qu),
                      run_time=1.2)
            fourteen = serif("14 passages", 24, CARD_C).next_to(swg, DOWN, buff=0.4)
            st = stamp("11-23", "Conny", "mock branch (cabdaab)").next_to(fourteen, DOWN, buff=0.3)
            self.play(FadeIn(fourteen), FadeIn(st), run_time=0.5)
            vo.wait_until("and every stop after")
            self.play(*[Indicate(p, color=S.GREY, scale_factor=1.03) for p in self.ln.plates[2:]], run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 1.3))
            self.play(knob.animate.move_to(track.get_left() + RIGHT * 0.24).set_color(NOTE_C),
                      track.animate.set_fill(NOTE_C, 0), *[Restore(p) for p in self.ln.plates[2:]],
                      run_time=0.8)

        # 7 ------------------------------------------------------------ stop 3, the filter
        with self.voiceover(SAY[6]) as vo:
            self.clear_detail()
            self.play(*self.light(2, False), *self.light(3), run_time=0.4)
            src = mono("retriever.py:185-199", 20, S.GREY).move_to(UP * 1.45)
            self.play(FadeIn(src), run_time=0.3)
            vo.wait_until("S3 Vectors can only match")
            exact = serif("S3 Vectors matches labels exactly", 24, S.GREY).move_to(UP * 1.05)
            self.play(FadeIn(exact), run_time=0.4)
            mlt = chip("MLTSS", QUESTION_C, size=24).move_to(LEFT * 5.4 + UP * 0.2)
            tbl = tag_box("table", "alias table", "retriever.py:143-161", WEB_C, width=2.8, fill=0.1,
                          name_size=24).move_to(LEFT * 2.2 + UP * 0.2)
            labs = VGroup(chip("NJ FamilyCare / Medicaid MLTSS", CARD_C, size=20),
                          chip("All DoAS programs", CARD_C, size=20)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            labs.move_to(RIGHT * 3.3 + UP * 0.2)
            self.play(FadeIn(mlt), FadeIn(tbl), run_time=0.5)
            vo.wait_until("MLTSS becomes two")
            self.play(mlt.animate.move_to(tbl.frame.get_center()).set_opacity(0), run_time=0.7)
            a1 = Arrow(tbl.frame.get_right(), labs[0].get_left(), buff=0.08, color=CARD_C, stroke_width=3)
            a2 = Arrow(tbl.frame.get_right(), labs[1].get_left(), buff=0.08, color=CARD_C, stroke_width=3)
            self.play(GrowArrow(a1), FadeIn(labs[0], shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("and All DoAS programs")
            self.play(GrowArrow(a2), FadeIn(labs[1], shift=RIGHT * 0.2), run_time=0.6)
            fj = code_block(['{"orAll": [',
                             '  {"equals": {"key": "program",',
                             '    "value": "NJ FamilyCare / Medicaid MLTSS"}},',
                             '  {"equals": {"key": "program",',
                             '    "value": "All DoAS programs"}}]}'], size=20,
                            t2c={'"NJ FamilyCare / Medicaid MLTSS"': CARD_C, '"All DoAS programs"': CARD_C})
            fj.move_to(LEFT * 2.4 + DOWN * 1.85)
            fjt = VGroup(measured(), sans("REFORMATTED", 20, S.GREY)).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            fjt.next_to(fj, RIGHT, buff=0.25).align_to(fj, UP)
            self.play(FadeIn(fj, shift=UP * 0.1), FadeIn(fjt), run_time=0.7)
            vo.wait_until("An unknown name")
            side = VGroup(serif("unknown name →", 22), serif("no filter,", 22, S.GREEN),
                          serif("not no results", 22, S.GREEN)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
            sbg = RoundedRectangle(width=side.width + 0.4, height=side.height + 0.3, corner_radius=0.1,
                                   stroke_color=S.GREEN, stroke_width=2).set_fill(S.BG, 1)
            sbg.move_to(side)
            sg = VGroup(sbg, side).next_to(fjt, DOWN, buff=0.2).align_to(fjt, LEFT)
            course = chip("AC215 L5 21:27 · Filters come first", S.GREY, size=20, mono_font=False)
            course.move_to([4.1, 1.45, 0])
            self.play(FadeIn(sg), FadeIn(course), run_time=0.6)

        # 8 ------------------------------------------------------------ stop 4, ask for ten
        with self.voiceover(SAY[7]) as vo:
            self.clear_detail()
            self.play(*self.light(3, False), *self.light(4), run_time=0.4)
            here = Dot(LEFT * 5.2 + DOWN * 0.3, radius=0.12, color=WEB_C)
            hl = serif("stop 4", 22, WEB_C).next_to(here, DOWN, buff=0.15)
            kb = kb_box().move_to(RIGHT * 4.3 + DOWN * 0.3)
            self.play(FadeIn(here), FadeIn(hl), FadeIn(kb), run_time=0.5)
            arr = Arrow(here.get_right(), kb.frame.get_left(), buff=0.1, color=LINE_C, stroke_width=4)
            al = mono("numberOfResults: 10", 22, LINE_C).next_to(arr, UP, buff=0.12)
            ref = mono("retriever.py:316-317, 433", 20, S.GREY).next_to(arr, DOWN, buff=0.12)
            vo.wait_until("Not for five passages")
            self.play(GrowArrow(arr), FadeIn(al), FadeIn(ref), run_time=0.7)
            tk = token().move_to(here)
            self.play(MoveAlongPath(tk, Line(here.get_center(), kb.frame.get_left())), run_time=0.8)
            self.play(FadeOut(tk), run_time=0.2)
            ten = VGroup(*[card_glyph() for _ in range(10)]).arrange(RIGHT, buff=0.1)
            ten.move_to(UP * 1.2)
            vo.wait_until("Shortlist ten")
            self.play(LaggedStart(*[FadeIn(c, shift=LEFT * 0.4) for c in ten], lag_ratio=0.08), run_time=0.9)
            five = serif("shortlist ten, keep five", 26, QUESTION_C).move_to(DOWN * 1.6)
            self.play(FadeIn(five), *[c.animate.set_fill(opacity=0.1).set_stroke(opacity=0.4) for c in ten[5:]],
                      run_time=0.6)
            vo.wait_until("Bedrock embeds the question")
            kn = chip("embed + nearest chunks · season 1 E2 / AC215 L5", S.GREY, size=20, mono_font=False)
            kn.move_to(DOWN * 2.6)
            self.play(FadeIn(kn), run_time=0.5)
            self.s8 = VGroup(here, hl, kb, arr, al, ref)

        # 9 ------------------------------------------------------------ ponder: how many searches?
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(ten), FadeOut(five), FadeOut(kn), run_time=0.4)
            cnt = VGroup(serif("Bedrock searches:", 26), mono("?", 30, QUESTION_C)).arrange(RIGHT, buff=0.2)
            cnt.move_to(DOWN * 1.7)
            self.play(FadeIn(cnt), run_time=0.4)
            self.play(Indicate(arr, color=QUESTION_C, scale_factor=1.03), run_time=0.8)
            self.play(Indicate(arr, color=QUESTION_C, scale_factor=1.03), run_time=0.8)
        self.play(FadeOut(self.s8), FadeOut(cnt), run_time=0.4)
        card = pause_and_ponder(self, "This lookup names MLTSS.\nHow many Bedrock searches will it make?",
                                seconds=8.0, width=10.0)
        card.generate_target()

        # 10 ----------------------------------------------------------- Two. The curated summary
        with self.voiceover(SAY[9]) as vo:
            two = serif("Two.", 56, QUESTION_C).move_to(LEFT * 4.6 + UP * 0.4)
            self.play(FadeOut(card), FadeIn(two, scale=1.3), run_time=0.6)
            vo.wait_until("Meet the curated summary")
            lines = VGroup(serif("CareOneX curated summary", 28),
                           mono("source_id: careonex_curated", 20, S.GREY),
                           serif("written by the team · 10-04 · Nadir", 22),
                           serif("figures reviewed 10-19 · its own search since 10-19", 22)
                           ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            cbg = RoundedRectangle(width=lines.width + 0.7, height=lines.height + 0.5, corner_radius=0.12,
                                   stroke_color=CARD_C, stroke_width=2.5).set_fill(CARD_C, 0.12)
            cbg.move_to(lines)
            pin = pushpin(radius=0.12).move_to(cbg.get_corner(UL) + RIGHT * 0.3 + DOWN * 0.05)
            cc = VGroup(cbg, lines, pin).move_to(RIGHT * 1.9 + UP * 0.5)
            self.play(FadeIn(cbg), FadeIn(pin, shift=DOWN * 0.3), FadeIn(lines[0]), FadeIn(lines[1]), run_time=0.7)
            vo.wait_until("Nadir added it")
            self.play(FadeIn(lines[2]), run_time=0.4)
            vo.wait_until("and its figures")
            self.play(FadeIn(lines[3]), run_time=0.4)
            vo.wait_until("Its MLTSS line")
            qt = VGroup(mono(f'"{CURATED_LINE}"', 22, QUESTION_C),
                        mono("nj_doas_2026_program_limits.md:43", 20, S.GREY)).arrange(DOWN, buff=0.1)
            qt.move_to(DOWN * 1.9)
            self.play(FadeIn(qt, shift=UP * 0.1), run_time=0.6)

        # 11 ----------------------------------------------------------- why the curated search exists
        with self.voiceover(SAY[10]) as vo:
            self.clear_detail()
            hd = serif("similarity alone, before 10-19", 24, S.GREY).move_to(UP * 1.3)
            c1 = VGroup(mono("1", 26, CARD_C), chip("JACC web page · $1,156", CARD_C, size=22, mono_font=False)
                        ).arrange(RIGHT, buff=0.2)
            c2 = VGroup(mono("2", 26, CARD_C), chip("curated · up to about $1,090", CARD_C, size=22, mono_font=False)
                        ).arrange(RIGHT, buff=0.2)
            stack = VGroup(c1, c2).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to(LEFT * 2.5 + UP * 0.2)
            pin = pushpin(radius=0.1).move_to(c2[1].get_corner(UL) + RIGHT * 0.2)
            vo.wait_until("Similarity alone")
            self.play(FadeIn(hd), FadeIn(c2, shift=UP * 0.2), FadeIn(pin), run_time=0.5)
            self.play(FadeIn(c1, shift=DOWN * 0.3), run_time=0.6)
            vo.wait_until("which carried a different figure")
            bad = mark_x = Cross(c1[1], stroke_color=ERR_C, stroke_width=3).scale(0.3).next_to(c1, RIGHT, buff=0.2)
            self.play(Create(mark_x), Indicate(c1[1], color=ERR_C), run_time=0.6)
            vo.wait_until("against the reviewed figure")
            okm = Circle(radius=0.15, color=S.GREEN, stroke_width=4).next_to(c2, RIGHT, buff=0.2)
            self.play(Create(okm), Indicate(c2[1], color=S.GREEN), run_time=0.6)
            src = VGroup(mono("retriever.py:287-293", 20, S.GREY), chip("10-19 · commit 07712d6", S.GREY, size=20)
                         ).arrange(RIGHT, buff=0.3).next_to(stack, RIGHT, buff=0.5).align_to(stack, UP)
            src.arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(stack, RIGHT, buff=0.9)
            self.play(FadeIn(src), run_time=0.4)
            vo.wait_until("So whenever the program")
            rule = VGroup(serif("trigger:", 24, QUESTION_C),
                          serif("the program field, or the question text,", 24),
                          serif("names a program with a reviewed section", 24),
                          serif("→ a curated search runs in parallel", 24, LINE_C),
                          mono("retriever.py:269-277", 20, S.GREY)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            rbg = RoundedRectangle(width=rule.width + 0.5, height=rule.height + 0.35, corner_radius=0.12,
                                   stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 1)
            rbg.move_to(rule)
            rg = VGroup(rbg, rule).move_to(DOWN * 1.95)
            self.play(FadeIn(rg, shift=UP * 0.1), run_time=0.7)
            del bad

        # 12 ----------------------------------------------------------- two arrows leave at the same instant
        with self.voiceover(SAY[11]) as vo:
            self.clear_detail()
            here = Dot(LEFT * 5.4 + UP * 0.2, radius=0.12, color=WEB_C)
            hl = serif("stop 4", 22, WEB_C).next_to(here, DOWN, buff=0.15)
            kb = kb_box(width=2.8).move_to(RIGHT * 4.9 + UP * 0.2)
            ya, yb = 0.9, -0.6
            p0 = here.get_center()
            pa_end = kb.frame.get_left() + UP * 0.35
            pb_end = kb.frame.get_left() + DOWN * 0.35
            path_a = VMobject().set_points_as_corners([p0, [-4.4, ya, 0], [pa_end[0] - 0.3, ya, 0], pa_end])
            path_b = VMobject().set_points_as_corners([p0, [-4.4, yb, 0], [pb_end[0] - 0.3, yb, 0], pb_end])
            for pth in (path_a, path_b):
                pth.set_stroke(LINE_C, 4)
            la = VGroup(mono("helper 1 · curated", 20, LINE_C),
                        mono("source_id = careonex_curated · 10", 20, S.GREY)).arrange(DOWN, buff=0.05)
            la.next_to([-1.0, ya, 0], UP, buff=0.1)
            lb = VGroup(mono("helper 2 · main", 20, LINE_C),
                        mono("orAll MLTSS filter · 10", 20, S.GREY)).arrange(DOWN, buff=0.05)
            lb.next_to([-1.0, yb, 0], DOWN, buff=0.1)
            self.play(FadeIn(here), FadeIn(hl), FadeIn(kb), run_time=0.5)
            vo.wait_until("Watch the two arrows")
            ta, tb = token(), token()
            ta.move_to(p0), tb.move_to(p0)
            t0 = VGroup(serif("both start", 22, NOTE_C), mono("at t = 73 ms", 22, NOTE_C)).arrange(DOWN, buff=0.06)
            t0.move_to([-5.25, 1.4, 0])
            self.play(Create(path_a), Create(path_b), FadeIn(la), FadeIn(lb), FadeIn(t0), run_time=0.8)
            self.add(ta, tb)
            self.play(MoveAlongPath(ta, path_a), MoveAlongPath(tb, path_b), run_time=1.6, rate_func=linear)
            coins = VGroup(coin_slot(0.4).next_to(pa_end, LEFT, buff=0.15).shift(UP * 0.35),
                           coin_slot(0.4).next_to(pb_end, LEFT, buff=0.15).shift(DOWN * 0.35))
            self.play(FadeIn(coins, scale=1.5), FadeOut(ta), FadeOut(tb), run_time=0.4)
            self.play(Indicate(coins, color=COST_C, scale_factor=1.3), run_time=0.5)
            vo.wait_until("each fake search took")
            swa = stopwatch(f"{TIMING['fake_call_s']:.2f} s").move_to([2.6, ya + 0.4, 0])
            swb = stopwatch(f"{TIMING['fake_call_s']:.2f} s").move_to([2.6, yb - 0.4, 0])
            self.play(FadeIn(swa), FadeIn(swb), run_time=0.5)
            self.play(Rotate(swa[2], -2 * PI, about_point=swa[0].get_center()),
                      Rotate(swb[2], -2 * PI, about_point=swb[0].get_center()), run_time=1.0)
            vo.wait_until("and the whole voice tool")
            wall = VGroup(serif("the whole voice tool:", 26), mono(f"{TIMING['wall_ms']} ms", 30, S.GREEN)
                          ).arrange(RIGHT, buff=0.25)
            six = mono("~600", 28, S.GREY).next_to(wall, RIGHT, buff=0.4)
            wg = VGroup(wall, six).move_to([-2.0, -2.15, 0])
            self.play(FadeIn(wall), run_time=0.5)
            vo.wait_until("not 600")
            self.play(FadeIn(six), run_time=0.3)
            self.play(Create(strike(six)), run_time=0.4)
            vo.wait_until("Both run at once")
            why = serif("in parallel: about the slower search, not the sum", 22, QUESTION_C).move_to(DOWN * 2.95)
            tags = VGroup(corner_label(), measured()).arrange(RIGHT, buff=0.2).to_corner(DR, buff=0.45)
            tags.arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([4.05, -2.45, 0])
            why.move_to([-2.0, -2.95, 0])
            self.play(FadeIn(why), FadeIn(tags), run_time=0.6)
            del wg

        # 13 ----------------------------------------------------------- the doc says one; two traps
        with self.voiceover(SAY[12]) as vo:
            self.clear_detail()
            api = VGroup(mono("src/retrieve/API.md:57", 20, S.GREY),
                         serif('"Each /retrieve makes one Bedrock knowledge-base query"', 26)
                         ).arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to(UP * 0.9 + LEFT * 0.8)
            tn = source_tag("notes").next_to(api, UP, buff=0.12).align_to(api, LEFT)
            self.play(FadeIn(api), FadeIn(tn), run_time=0.6)
            vo.wait_until("though our API doc")
            two = chip("two", ERR_C, size=26, mono_font=False, fill=0.3).rotate(0.12).next_to(api, RIGHT, buff=0.25)
            self.play(FadeIn(two, scale=1.6), run_time=0.4)
            vo.wait_until("And two traps")
            self.play(FadeOut(api), FadeOut(tn), FadeOut(two), run_time=0.4)
            # trap 1: latency_ms on the main arrow only
            a_main = Arrow(LEFT * 3.0 + UP * 0.6, RIGHT * 3.2 + UP * 0.6, buff=0, color=LINE_C, stroke_width=4)
            a_cur = Arrow(LEFT * 3.0 + DOWN * 0.2, RIGHT * 4.6 + DOWN * 0.2, buff=0, color=LINE_C, stroke_width=4)
            lm = serif("main search", 22, LINE_C).next_to(a_main, LEFT, buff=0.2)
            lc = serif("curated search", 22, LINE_C).next_to(a_cur, LEFT, buff=0.2)
            self.play(GrowArrow(a_main), GrowArrow(a_cur), FadeIn(lm), FadeIn(lc), run_time=0.7)
            vo.wait_until("The answer's latency field")
            ruler = VGroup(Line(LEFT * 3.0, RIGHT * 3.2, color=NOTE_C, stroke_width=3),
                           Line(LEFT * 3.0 + UP * 0.12, LEFT * 3.0 + DOWN * 0.12, color=NOTE_C, stroke_width=3),
                           Line(RIGHT * 3.2 + UP * 0.12, RIGHT * 3.2 + DOWN * 0.12, color=NOTE_C, stroke_width=3)
                           ).move_to([0.1, 1.1, 0])
            rl = mono(f"latency_ms: {TIMING['latency_ms']}", 22, NOTE_C).next_to(ruler, RIGHT, buff=0.2)
            ruler.save_state()
            ruler.stretch(0.01, 0, about_edge=LEFT)
            self.play(Restore(ruler), run_time=0.8)
            self.play(FadeIn(rl), run_time=0.3)
            note1 = serif("stops before the curated answer is collected", 22, S.GREY).move_to(DOWN * 0.85)
            r1 = mono("retriever.py:438, 530, 555-557", 20, S.GREY).next_to(note1, RIGHT, buff=0.3)
            VGroup(note1, r1).move_to(DOWN * 0.85)
            VGroup(note1, r1).move_to(DOWN * 0.8)
            self.play(FadeIn(note1), FadeIn(r1), run_time=0.5)
            vo.wait_until("And the log line")
            logp = code_block(["retrieve 300ms (planning 0ms) mode=baseline",
                               "status=not_requested searches=1 k=5 filter=True",
                               "hits=5 superseded=1 q='What is the income limit…'"], size=20, color=S.GREY,
                              t2c={"searches=1": QUESTION_C})
            logp.move_to(DOWN * 2.4).align_to(LEFT * 6.3, LEFT)
            self.play(FadeIn(logp, shift=UP * 0.1), run_time=0.6)
            row = logp.rows[1]
            circ = Ellipse(width=1.9, height=0.5, color=ERR_C, stroke_width=3).move_to(row[20:30])
            cv = VGroup(serif("counts query variants,", 22, ERR_C), serif("not calls → E10", 22, ERR_C)
                        ).arrange(DOWN, buff=0.05, aligned_edge=LEFT).next_to(logp, RIGHT, buff=0.25)
            self.play(Create(circ), FadeIn(cv), run_time=0.6)

        # 14 ----------------------------------------------------------- Conny's integration test
        with self.voiceover(SAY[13]) as vo:
            self.clear_detail()
            test = code_block(["# tests/integration/test_bridge_to_retrieve.py:88-91",
                               "assert bedrock.calls == [fake.SCRIPTED_QUESTION] * 2"], size=22,
                              t2c={"* 2": QUESTION_C, "# tests/integration/test_bridge_to_retrieve.py:88-91": S.GREY})
            test.move_to(UP * 0.4)
            self.play(FadeIn(test, shift=UP * 0.1), run_time=0.7)
            tg = VGroup(stamp("11-26", "Conny", "1384460"), chip("AC215 L9 · three kinds of test", S.GREY, size=20,
                                                                  mono_font=False)).arrange(RIGHT, buff=0.3)
            tg.next_to(test, DOWN, buff=0.4)
            vo.wait_until("It asserts exactly two")
            self.play(Indicate(test.rows[1], color=QUESTION_C, scale_factor=1.04), FadeIn(tg), run_time=0.8)
            vis = serif("a hidden cost, made a visible number", 26, S.GREEN).next_to(tg, DOWN, buff=0.4)
            self.play(FadeIn(vis), run_time=0.5)

        # 15 ----------------------------------------------------------- quick check q4; next: our rules
        with self.voiceover(SAY[14]) as vo:
            self.clear_detail()
            self.play(*self.light(4, False), run_time=0.3)
            qc = quick_check("Which of retrieve's five endpoints call AWS?", width=8.0).move_to(UP * 0.85)
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("Slash retrieve and slash corpus")
            ans = answer_card("/retrieve (Bedrock; first time also STS + one S3 read)\n"
                              "and /corpus (S3; first time STS). The other three: never.", width=10.5, size=24)
            ans.move_to(DOWN * 0.85)
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("And stops five to nine")
            nxt = chip("next: our rules", QUESTION_C, size=24, mono_font=False)
            nxt.next_to(VGroup(*self.ln.plates[4:]), DOWN, buff=0.15)
            br = VGroup(*[p.frame for p in self.ln.plates[4:]])
            self.play(FadeOut(qc), ans.animate.move_to(DOWN * 1.6),
                      *[f.animate.set_stroke(QUESTION_C, width=3).set_fill(WEB_C, 0.25) for f in br],
                      FadeIn(nxt), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.9))
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
