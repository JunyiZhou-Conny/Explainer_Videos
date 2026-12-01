"""S04 · The request, literally (V-A, the tool leg; E1's envelope anatomy).

1. The YELLOW token leaves careonex_voice in `web`; lookup_program_info_sync on the helper thread builds the JSON body
   field by field (retrieval.py:77-91).
2. _post_json (urllib, no framework), then the scratch capture of the request, line by line highlighted (MEASURED).
3. PINK arrow 1 `http://retrieve:8080/retrieve`; a phone book: Compose DNS turns `retrieve` into the container.
4. Quick check q3: localhost:8080 inside web loops back into web, where nothing listens.
5. The empty x-api-key slot: filled only when CAREONEX_RETRIEVE_API_KEY is set (Helen, 11-11); empty in just up.
6. Stopwatch 12 s on arrow 1; the code comment (1.2 s vs a 1 s turn target): baseline default, feedback opt in.
7. Why a separate service? Three reasons as three small diagrams. 8. evaluation/ imports the library, no door.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (COMMIT, COST_C, ERR_C, GLUED_QUERY, LIB_C, LINE_C, NARRATION, NOTE_C, NOVA_C, QUESTION_C,
                    REQUEST_LINES, RETRIEVE_URL, TIMEOUT_S, WEB_C, answer_card, chip, corner_label, door,
                    measured, mono, quick_check, retrieve_box, sans, serif, source_tag, stamp, sticky, stopwatch,
                    tag_box, text_panel, token, web_box)
from common import TRACKER_STOPS

SAY = NARRATION["S04"]


def tracker(active=None):
    """The episode tracker (common.tracker's stops), in tighter serif chips so the labels stay >= 20 pt,
    nudged into the safe area (top edge y <= 3.6)."""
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
    bg = RoundedRectangle(width=rows.width + 0.5, height=rows.height + 0.5, corner_radius=0.14,
                          stroke_color=border, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    bg.move_to(rows)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def ret_box(width=3.0, height=1.4, sub="FastAPI"):
    """retrieve_box with its text moved right, clear of the half-inset door and its 8080 label."""
    g = retrieve_box(width=width, height=height, sub=sub)
    VGroup(*g.outer[1:]).shift(RIGHT * 0.45)
    return g


def own_web(width=6.8, height=2.5):
    """The BLUE web container with the bridge and the careonex_voice LIBRARY box (labels >= 20 pt)."""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=WEB_C,
                             stroke_width=2.5).set_fill(WEB_C, 0.06)
    lab = VGroup(sans("CONTAINER", 20, WEB_C), mono("web", 26), serif("one Python process", 20, S.GREY)
                 ).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
    lab.move_to(frame.get_corner(UL) + RIGHT * (lab.width / 2 + 0.2) + DOWN * (lab.height / 2 + 0.15))
    outer = VGroup(frame, lab)
    outer.frame = frame
    bridge = tag_box("process", "server.py", "bridge", WEB_C, width=2.5, fill=0.12, name_size=24)
    lib = tag_box("library", "careonex_voice", "the voice agent", LIB_C, width=3.4, fill=0.12, name_size=24)
    inner = VGroup(bridge, lib).arrange(RIGHT, buff=0.2).move_to(outer.frame).align_to(outer.frame, DOWN)
    inner.shift(UP * 0.15 + RIGHT * 0.2)
    g = VGroup(outer, inner)
    g.outer, g.bridge, g.lib = outer, bridge, lib
    return g


def small_box(tag, name, color=WEB_C, width=2.6, sub=None):
    return tag_box(tag, name, sub, color, width=width, fill=0.08, name_size=24)


class TheRequest(VoiceScene):
    def clear_stage(self, keep=(), run_time=0.6):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def set_tracker(self, i):
        self.play(Transform(self.trk, tracker(i)), run_time=0.4)

    def construct(self):
        self.trk = tracker(1)
        keep = [self.trk]

        # 1 ------------------------------------------------------------ the tool builds a JSON body
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(self.trk), run_time=0.5)
            web = own_web().move_to(LEFT * 2.75 + UP * 1.65)
            self.play(FadeIn(web), run_time=0.8)
            fn = mono("lookup_program_info_sync", 20, QUESTION_C)
            thread = chip("on the helper thread", LIB_C, size=20, mono_font=False)
            side = VGroup(fn, thread).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            side.next_to(web, RIGHT, buff=0.25).align_to(web, UP).shift(DOWN * 0.3)
            tok = token().move_to(web.lib.frame.get_center())
            self.play(FadeIn(tok, scale=0.5), FadeIn(fn, shift=LEFT * 0.1), FadeIn(thread), run_time=0.8)

            cut = GLUED_QUERY.index(" New Jersey")
            lines = [f'{{"query": "{GLUED_QUERY[:cut]}',
                     f'  {GLUED_QUERY[cut + 1:]}",',
                     ' "top_k": 5,',
                     ' "search_mode": "baseline",',
                     ' "program": "MLTSS"}']
            body = code_block(lines, size=20, border=NOTE_C, t2c={'"baseline"': LINE_C, '"MLTSS"}': LINE_C})
            body.move_to(LEFT * 1.9 + DOWN * 1.45)
            src = VGroup(serif("the JSON body", 22, NOTE_C), mono("retrieval.py:77-91", 20, S.GREY)
                         ).arrange(RIGHT, buff=0.25)
            src.next_to(body, UP, buff=0.12).align_to(body, LEFT)
            path = Line(tok.get_center(), body.bg.get_top() + DOWN * 0.15 + LEFT * 1.0)
            self.play(MoveAlongPath(tok, path), FadeIn(body.bg), FadeIn(src), run_time=1.0)
            vo.wait_until("the glued question")
            self.play(FadeIn(body.rows[0], shift=LEFT * 0.2), FadeIn(body.rows[1], shift=LEFT * 0.2),
                      FadeOut(tok), run_time=0.8)
            vo.wait_until("five passages")
            self.play(FadeIn(body.rows[2], shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("the search mode")
            self.play(FadeIn(body.rows[3], shift=LEFT * 0.2), run_time=0.5)
            vo.wait_until("and the program")
            self.play(FadeIn(body.rows[4], shift=LEFT * 0.2), run_time=0.5)
            note = serif("only if Nova named one", 22, S.GREY).next_to(body, RIGHT, buff=0.25).align_to(body, DOWN)
            self.play(FadeIn(note), Indicate(body.rows[4], color=LINE_C), run_time=0.8)

        # 2 ------------------------------------------------------------ one POST with urllib; the capture
        with self.voiceover(SAY[1]) as vo:
            self.clear_stage(keep=keep)
            self.set_tracker(2)
            code = code_block([
                "def _post_json(url, payload, timeout):",
                '    headers = {"content-type": "application/json"}',
                "    req = urllib.request.Request(url, data=…,",
                '                headers=headers, method="POST")',
                "    with urllib.request.urlopen(req, timeout=timeout) as resp:",
                "        return json.loads(resp.read())",
            ], size=20, t2c={"urllib.request": LINE_C, '"POST"': LINE_C})
            hdr = VGroup(mono("retrieval.py:28-34", 20, S.GREY), sans("REFORMATTED", 20, S.GREY)).arrange(RIGHT, buff=0.25)
            hdr.next_to(code, UP, buff=0.15).align_to(code, LEFT)
            lab = VGroup(chip("urllib · Python's own HTTP client", LINE_C, size=22, mono_font=False),
                         chip("no framework", S.GREY, size=22, mono_font=False)).arrange(RIGHT, buff=0.3)
            grp = VGroup(hdr, code, lab).arrange(DOWN, buff=0.3).move_to(DOWN * 0.3)
            hdr.align_to(code, LEFT)
            self.play(FadeIn(hdr), FadeIn(code, shift=UP * 0.1), run_time=0.8)
            self.play(FadeIn(lab), run_time=0.6)
            vo.wait_until("Here is the request")
            self.play(FadeOut(grp), run_time=0.5)
            req = code_block(REQUEST_LINES, size=20, border=NOTE_C,
                             t2c={"POST /retrieve": LINE_C, "← in Compose: retrieve:8080": S.GREY,
                                  "← 3.12 in the container": S.GREY})
            req.move_to(DOWN * 0.45)
            top = VGroup(chip("the envelope · see E1", NOTE_C, size=20, mono_font=False),
                         corner_label(), measured()).arrange(RIGHT, buff=0.25)
            top.next_to(req, UP, buff=0.18)
            self.play(FadeIn(top), FadeIn(req, shift=UP * 0.1), run_time=0.9)
            hl = SurroundingRectangle(req.rows[0], color=QUESTION_C, buff=0.06, corner_radius=0.05)
            vo.wait_until("The request line")
            self.play(Create(hl), run_time=0.5)
            for anchor, row in (("A content type", 2), ("A body of", 3), ("And a user agent", 4)):
                vo.wait_until(anchor)
                self.play(hl.animate.become(SurroundingRectangle(req.rows[row], color=QUESTION_C, buff=0.06,
                                                                 corner_radius=0.05)), run_time=0.4)
            self.wait(vo.remaining(0.2) * 0.5)
            self.play(hl.animate.become(SurroundingRectangle(VGroup(*req.rows[6:]), color=CARD_GLOW, buff=0.06,
                                                             corner_radius=0.05)), run_time=0.4)

        # 3 ------------------------------------------------------------ the address and Compose DNS
        with self.voiceover(SAY[2]) as vo:
            self.clear_stage(keep=keep)
            web = small_box("container", "web", width=2.8, sub="voice tool inside").move_to(LEFT * 5.0 + UP * 0.6)
            ret = ret_box(width=3.0, height=1.4).move_to(RIGHT * 4.75 + UP * 0.6)
            arr = Arrow(web.frame.get_right(), ret.door.get_left() + LEFT * 0.02, buff=0.08, color=LINE_C,
                        stroke_width=4, max_tip_length_to_length_ratio=0.06)
            url = mono(RETRIEVE_URL, 22, LINE_C).next_to(arr, UP, buff=0.12)
            one = mono("①", 24, LINE_C).next_to(arr, DOWN, buff=0.1)
            self.play(FadeIn(web), FadeIn(ret), run_time=0.7)
            self.play(GrowArrow(arr), FadeIn(url), FadeIn(one), run_time=0.9)
            vo.wait_until("Retrieve is a Compose service name")
            book = text_panel(["retrieve  →  the retrieve container"], size=22, border=S.GREY)
            book_t = VGroup(sans("COMPOSE DNS · THE PHONE BOOK", 20, S.GREY),
                            mono("docker-compose.yml:145-146", 20, S.GREY)).arrange(RIGHT, buff=0.35)
            bk = VGroup(book_t, book).arrange(DOWN, buff=0.12).move_to(DOWN * 1.9)
            e1 = chip("see E1", S.GREY, size=20, mono_font=False).next_to(book, RIGHT, buff=0.25)
            self.play(FadeIn(bk, shift=UP * 0.1), FadeIn(e1), run_time=0.8)
            vo.wait_until("Inside the web container")
            tok = token().move_to(web.frame.get_center())
            self.play(FadeIn(tok), run_time=0.3)
            self.play(tok.animate.move_to(book.get_left() + RIGHT * 0.3), run_time=0.7)
            self.play(Indicate(book, color=QUESTION_C, scale_factor=1.04), run_time=0.7)
            self.play(MoveAlongPath(tok, Line(tok.get_center(), ret.door.get_center())), run_time=1.0)
            self.play(Flash(ret.door, color=LINE_C), FadeOut(tok), run_time=0.5)

        # 4 ------------------------------------------------------------ quick check q3
        with self.voiceover(SAY[3]) as vo:
            self.clear_stage(keep=keep)
            qc = quick_check("Inside web, what does localhost:8080 reach?", width=8.0).move_to(UP * 1.9)
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            w = small_box("container", "web", width=3.0).move_to(DOWN * 0.6)
            loop = CurvedArrow(w.frame.get_right() + UP * 0.2, w.frame.get_top() + RIGHT * 0.4, angle=PI * 0.9,
                               color=LINE_C, stroke_width=3)
            lh = mono("localhost:8080", 20, LINE_C).next_to(loop, RIGHT, buff=0.1)
            self.play(FadeIn(w), run_time=0.4)
            vo.wait_until("Web itself")
            self.play(Create(loop), FadeIn(lh), run_time=0.6)
            x = Cross(w.frame, stroke_color=ERR_C, stroke_width=4).scale(0.35).move_to(w.frame.get_right() + LEFT * 0.4)
            ans = answer_card("web itself: nothing listens on 8080 there (E1)", width=8.0).move_to(DOWN * 2.6)
            self.play(Create(x), FadeIn(ans, shift=UP * 0.1), run_time=0.7)

        # 5 ------------------------------------------------------------ the empty x-api-key slot
        with self.voiceover(SAY[4]) as vo:
            self.clear_stage(keep=keep)
            hdrs = text_panel(["POST /retrieve HTTP/1.1", "host: retrieve:8080", "content-type: application/json"],
                              size=22, border=NOTE_C, t2c={"POST /retrieve": LINE_C})
            hdrs.move_to(LEFT * 2.2 + UP * 1.4)
            slot_t = mono("x-api-key: …", 22, S.GREY)
            slot_r = DashedVMobject(RoundedRectangle(width=hdrs.bg.width, height=0.55, corner_radius=0.08,
                                                     stroke_color=S.GREY, stroke_width=2), num_dashes=40)
            slot_r.next_to(hdrs, DOWN, buff=0.12)
            slot_t.move_to(slot_r).align_to(hdrs.rows, LEFT)
            self.play(FadeIn(hdrs), run_time=0.6)
            self.play(Create(slot_r), FadeIn(slot_t), run_time=0.7)
            vo.wait_until("The voice tool adds it")
            env = sticky("CAREONEX_RETRIEVE_API_KEY", "<secret>").move_to(RIGHT * 3.8 + UP * 1.0)
            self.play(FadeIn(env, shift=LEFT * 0.2), run_time=0.6)
            filled = mono("x-api-key: <secret>", 22, QUESTION_C).move_to(slot_t, aligned_edge=LEFT)
            tk = token().move_to(env.get_left())
            self.play(FadeIn(tk), run_time=0.2)
            self.play(tk.animate.move_to(slot_r.get_right() + LEFT * 0.3), run_time=0.6)
            self.play(FadeOut(tk), Transform(slot_t, filled), run_time=0.5)
            vo.wait_until("Helen added that")
            st = stamp("11-11", "Helen", "key header (c2268a0)").move_to(DOWN * 1.1)
            m3 = serif("Milestone 3: retrieve ran in the cloud, behind a key", 24, S.GREY).next_to(st, DOWN, buff=0.25)
            self.play(FadeIn(st, shift=UP * 0.1), FadeIn(m3), run_time=0.7)
            vo.wait_until("In just up")
            empty = mono("x-api-key: …", 22, S.GREY).move_to(slot_t, aligned_edge=LEFT)
            never = chip("just up: never set", ERR_C, size=22, mono_font=False).move_to(DOWN * 2.85)
            self.play(FadeOut(env), Transform(slot_t, empty), FadeIn(never, shift=UP * 0.1), run_time=0.8)

        # 6 ------------------------------------------------------------ 12 s stopwatch; why only baseline
        with self.voiceover(SAY[5]) as vo:
            self.clear_stage(keep=keep)
            web = small_box("container", "web", width=2.6).move_to(LEFT * 4.4 + UP * 1.2)
            ret = ret_box(width=2.8, height=1.3).move_to(RIGHT * 4.6 + UP * 1.2)
            arr = Arrow(web.frame.get_right(), ret.door.get_left(), buff=0.08, color=LINE_C, stroke_width=4,
                        max_tip_length_to_length_ratio=0.06)
            sw = stopwatch(radius=0.32).move_to(arr.get_center() + UP * 0.6)
            sw_l = mono(f"{TIMEOUT_S} s", 28, NOTE_C).next_to(sw, RIGHT, buff=0.15)
            cfg = mono("voice/config.py:9-10 · RETRIEVE_TIMEOUT_S", 20, S.GREY).move_to(DOWN * 0.3)
            self.play(FadeIn(web), FadeIn(ret), GrowArrow(arr), run_time=0.8)
            self.play(FadeIn(sw), FadeIn(sw_l), FadeIn(cfg), run_time=0.6)
            hand = sw[2]
            self.play(Rotate(hand, angle=-2 * PI, about_point=sw[0].get_center()), run_time=1.6, rate_func=linear)
            vo.wait_until("the longest the tool waits")
            gives = chip('then: "retrieve failed: timed out" → see S10', ERR_C, size=20, mono_font=False)
            gives.next_to(cfg, DOWN, buff=0.2)
            self.play(FadeIn(gives), run_time=0.6)
            vo.wait_until("Why only one search mode")
            self.play(*[FadeOut(m) for m in (web, ret, arr, sw, sw_l, cfg, gives)], run_time=0.5)
            cmt = text_panel([
                "# Default is one Retrieve call per lookup (baseline):",
                "# a single call already takes ~1.2 s against the 1 s",
                "# turn target. CAREONEX_VOICE_SEARCH_MODE=feedback",
                "# opts in to model-free feedback ...",
            ], size=20, color=S.GREY)
            cm_h = VGroup(mono("retrieval.py:78-81", 20, S.GREY), sans("REFORMATTED", 20, S.GREY),
                          source_tag("notes")).arrange(RIGHT, buff=0.25)
            cg = VGroup(cm_h, cmt).arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to(UP * 1.45)
            self.play(FadeIn(cg, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("against a target")
            unit = 3.2
            b1 = Rectangle(width=unit * 1.2, height=0.36, stroke_width=0).set_fill(ERR_C, 0.8)
            b2 = Rectangle(width=unit * 1.0, height=0.36, stroke_width=0).set_fill(S.GREEN, 0.8)
            l1 = serif("one lookup", 24).next_to(b1, LEFT, buff=0.2)
            l2 = serif("turn target", 24).next_to(b2, LEFT, buff=0.2)
            r1 = VGroup(l1, b1)
            r2 = VGroup(l2, b2)
            bars = VGroup(r1, r2).arrange(DOWN, buff=0.25, aligned_edge=RIGHT).move_to(LEFT * 0.6 + DOWN * 0.75)
            b2.align_to(b1, LEFT)
            l2.next_to(b2, LEFT, buff=0.2)
            v1 = mono("≈ 1.2 s", 22).next_to(b1, RIGHT, buff=0.15)
            v2 = mono("1 s", 22).next_to(b2, RIGHT, buff=0.15)
            for b in (b1, b2):
                b.save_state()
                b.stretch(0.01, 0, about_edge=LEFT)
            self.play(FadeIn(l1), FadeIn(l2), Restore(b1), Restore(b2), run_time=1.0)
            self.play(FadeIn(v1), FadeIn(v2), run_time=0.4)
            vo.wait_until("So the default is baseline")
            modes = VGroup(chip("baseline · default · one search", S.GREEN, size=22, mono_font=False),
                           chip("feedback · opt in · up to 3 searches", S.GREY, size=22, mono_font=False)
                           ).arrange(RIGHT, buff=0.4).move_to(DOWN * 2.6)
            self.play(FadeIn(modes[0], shift=UP * 0.1), run_time=0.5)
            vo.wait_until("the slower feedback mode")
            self.play(FadeIn(modes[1], shift=UP * 0.1), run_time=0.5)

        # 7 ------------------------------------------------------------ why a separate service?
        with self.voiceover(SAY[6]) as vo:
            self.clear_stage(keep=keep)
            ttl = VGroup(serif("Why is retrieve a separate service?", 32, QUESTION_C),
                         chip("see E6", S.GREY, size=20, mono_font=False),
                         chip("see E8, E9", S.GREY, size=20, mono_font=False)).arrange(RIGHT, buff=0.25)
            ttl.move_to(UP * 2.55)
            self.play(FadeIn(ttl), run_time=0.6)
            lib = small_box("library", "careonex_voice", LIB_C, width=3.8, sub="E3: a library inside web")
            lib.move_to(DOWN * 0.2)
            self.play(FadeIn(lib), run_time=0.5)
            vo.wait_until("Three reasons")
            self.play(FadeOut(lib), run_time=0.4)
            cols_x = (-4.35, 0.0, 4.35)
            heads = [serif("1 · two callers, one door", 22), serif("2 · heavy parts inside", 22),
                     serif("3 · M3: only retrieve moved", 22)]
            for h, x in zip(heads, cols_x):
                h.move_to([x, 1.75, 0])
            # column 1: two callers at the same door
            vo.wait_until("First, more than one caller")
            d1 = door("8080").move_to([cols_x[0] + 1.3, -0.3, 0])
            c_a = chip("voice tool", WEB_C, size=20, mono_font=False).move_to([cols_x[0] - 1.0, 0.5, 0])
            c_b = chip("typed box (S12)", WEB_C, size=20, mono_font=False).move_to([cols_x[0] - 1.0, -1.1, 0])
            a_a = Arrow(c_a.get_right(), d1[0].get_left(), buff=0.08, color=LINE_C, stroke_width=3)
            a_b = Arrow(c_b.get_right(), d1[0].get_left(), buff=0.08, color=LINE_C, stroke_width=3)
            ref1 = mono("server.py:132-156", 20, S.GREY).move_to([cols_x[0], -2.0, 0])
            self.play(FadeIn(heads[0]), FadeIn(d1), FadeIn(c_a), FadeIn(c_b), run_time=0.6)
            ta, tb = token(), token()
            self.play(GrowArrow(a_a), GrowArrow(a_b), FadeIn(ref1), run_time=0.7)
            ta.move_to(c_a.get_right()), tb.move_to(c_b.get_right())
            self.play(MoveAlongPath(ta, Line(c_a.get_right(), d1[0].get_center())),
                      MoveAlongPath(tb, Line(c_b.get_right(), d1[0].get_center())), run_time=0.9)
            self.play(FadeOut(ta), FadeOut(tb), run_time=0.2)
            # column 2: what retrieve carries
            vo.wait_until("Second, retrieve carries")
            rb = small_box("container", "retrieve", width=3.6).move_to([cols_x[1], 0.75, 0])
            inside = VGroup(chip("AWS libraries", NOVA_C, size=20, mono_font=False),
                            chip("reranker", LIB_C, size=20, mono_font=False)).arrange(RIGHT, buff=0.15)
            inside.next_to(rb.frame, DOWN, buff=-0.0).shift(UP * 0.0)
            inside.move_to(rb.frame.get_bottom() + DOWN * 0.45)
            wb = small_box("container", "web", width=3.6, sub="stays light").move_to([cols_x[1], -1.4, 0])
            self.play(FadeIn(heads[1]), FadeIn(rb), FadeIn(wb), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.2) for c in inside], lag_ratio=0.3), run_time=0.8)
            # column 3: retrieve alone moved to the cloud
            vo.wait_until("Third, in Milestone 3")
            cloudb = DashedVMobject(RoundedRectangle(width=3.6, height=1.5, corner_radius=0.15, stroke_color=NOVA_C,
                                                     stroke_width=2), num_dashes=50).move_to([cols_x[2], 0.6, 0])
            cl = sans("AWS CLOUD", 20, NOVA_C).move_to(cloudb.get_corner(UL) + RIGHT * 0.75 + DOWN * 0.25)
            lap = RoundedRectangle(width=3.6, height=1.2, corner_radius=0.15, stroke_color=NOTE_C,
                                   stroke_width=2).move_to([cols_x[2], -1.35, 0])
            ll = sans("LAPTOP", 20, S.GREY).move_to(lap.get_corner(DR) + LEFT * 0.55 + UP * 0.22)
            v3 = chip("voice (web)", WEB_C, size=20, mono_font=False).move_to(lap.get_center() + LEFT * 0.7 + DOWN * 0.12)
            r3 = chip("retrieve", WEB_C, size=20, mono_font=False).move_to(lap.get_center() + RIGHT * 1.0 + DOWN * 0.12)
            self.play(FadeIn(heads[2]), FadeIn(lap), FadeIn(ll), FadeIn(v3), FadeIn(r3), FadeIn(cloudb), FadeIn(cl),
                      run_time=0.6)
            self.play(r3.animate.move_to(cloudb.get_center() + RIGHT * 0.4 + DOWN * 0.1), run_time=1.0)
            up = Arrow(v3.get_top(), r3.get_bottom(), buff=0.06, color=LINE_C, stroke_width=3)
            self.play(GrowArrow(up), run_time=0.5)
            vo.wait_until("Same request, different address")
            addr = mono("POST <SERVICE_URL>/retrieve", 20, LINE_C).next_to(lap, DOWN, buff=0.2)
            t3 = token().move_to(v3.get_top())
            self.play(FadeIn(addr), FadeIn(t3), run_time=0.4)
            self.play(MoveAlongPath(t3, Line(v3.get_top(), r3.get_bottom())), run_time=0.8)
            self.play(FadeOut(t3), run_time=0.2)

        # 8 ------------------------------------------------------------ evaluation imports the library
        with self.voiceover(SAY[7]) as vo:
            self.clear_stage(keep=keep)
            ev = small_box("scripts", "evaluation/", S.GREY, width=3.2, sub="offline experiments").move_to(LEFT * 3.8 + UP * 0.3)
            lb = small_box("library", "careonex_retrieve", LIB_C, width=4.2, sub="the same retrieve code").move_to(RIGHT * 3.6 + UP * 0.3)
            VGroup(*lb[1:]).shift(RIGHT * 0.3)
            dr = door("8080").next_to(lb.frame, LEFT, buff=-0.21)
            self.play(FadeIn(ev), FadeIn(lb), FadeIn(dr), run_time=0.7)
            imp = DashedLine(ev.frame.get_right(), lb.frame.get_corner(UL) + DOWN * 0.1 + RIGHT * 0.3, color=LIB_C, stroke_width=3,
                             dash_length=0.12)
            il = mono("import", 22, LIB_C).next_to(imp, DOWN, buff=0.12)
            self.play(Create(imp), FadeIn(il), run_time=0.8)
            x = Cross(dr, stroke_color=ERR_C, stroke_width=4).scale(0.9)
            no = serif("no door, no HTTP", 26, S.GREY).move_to(DOWN * 1.6)
            ref = mono("evaluation/intent_parent_experiment.py:33", 20, S.GREY).next_to(no, DOWN, buff=0.2)
            self.play(Create(x), FadeIn(no), FadeIn(ref), run_time=0.7)
            self.wait(vo.remaining(0.2) * 0.6)
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=max(0.5, min(1.0, vo.remaining(0.5))))


CARD_GLOW = S.GREEN
