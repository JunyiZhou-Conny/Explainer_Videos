"""S06 · The design document as a map of this season.

1. design.md as a tall 777-line strip, 14 tabs at their real heading lines, leaders to 14 rows; the episode
   column E0–E12; three group brackets. 2–4. Each group lights; episode chips fly from the column into the
   section rows as each section is spoken. 5. §6–7 outlined GREEN; four RED underlines on the strip.
6–9. Four split panels (doc says / code does), each with a small mechanism and a GREEN fix line.
10. The four fixes as a checklist and the quick check. 11. The clean frame for the part cut.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CODE_C, DOC_LINES, DOC_SECTIONS, NARRATION, OK_C, QUERY_C, STALE_C, clear, ep_chip, mark_ok,
                    mono, sans, serif, source_tag, token)

SAY = NARRATION["S06"]

STRIP_X, STRIP_W, Y_TOP, Y_BOT = -6.05, 0.42, 2.95, -3.35
ROW_Y0, ROW_DY = 2.95, 0.47
LABEL_X = -5.5
CHIP_X0 = -1.75
GROUP_X = 2.6
EP_X = 6.0
EPISODES = [f"E{i}" for i in range(13)]
GROUPS = [("what it is", "§1–3", 0, 3), ("how it works", "§4–8", 3, 8), ("how we run,\ntest and decide", "§9–14", 8, 14)]
RED_LINES = [297, 398, 614, 626]


def line_y(n: float) -> float:
    return Y_TOP - (n / DOC_LINES) * (Y_TOP - Y_BOT)


def row_y(i: int) -> float:
    return ROW_Y0 - i * ROW_DY


def dim_row(label, chips, op: float) -> list:
    """Animations that dim (or restore) one section row without filling its chips."""
    anims = [label.animate.set_opacity(op)]
    for c in chips:
        anims.append(c[0].animate.set_stroke(opacity=op).set_fill(opacity=0.18 * op))
        anims.append(c[1].animate.set_opacity(op))
    return anims


def panel(num: str, sec: str, doc_ref: str, doc_text: str, right_head: str, right_items, fix: str) -> VGroup:
    """A split call-out: header, left 'THE DOC SAYS' (RED underline), right column, GREEN fix at the bottom.
    right_items = [(ref, text, is_code)]. Returns VGroup with .head .doc .code .fix .ul."""
    head = VGroup(mono(num, 30, QUERY_C), mono(sec, 26, S.WHITE)).arrange(RIGHT, buff=0.3).move_to([0, 3.25, 0])
    dh = sans("THE DOC SAYS", 20, STALE_C)
    dr = mono(doc_ref, 20, S.GREY)
    dt = serif(doc_text, 24, S.WHITE)
    if dt.width > 5.9:
        dt.scale_to_fit_width(5.9)
    doc = VGroup(dh, dr, dt).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    doc.move_to([-3.3, 1.75, 0]).align_to([-6.3, 0, 0], LEFT).align_to([0, 2.75, 0], UP)
    ul = VGroup(Line(dt.get_corner(DL) + DOWN * 0.08, dt.get_corner(DR) + DOWN * 0.08, color=STALE_C, stroke_width=3),
                Line(dt.get_corner(UL) + LEFT * 0.12 + UP * 0.04, dt.get_corner(DL) + LEFT * 0.12 + DOWN * 0.08,
                     color=STALE_C, stroke_width=3))
    ch = sans(right_head, 20, CODE_C)
    items = [ch]
    for ref, text, is_code in right_items:
        t = (mono(text, 20, S.WHITE) if is_code else serif(text, 22, S.WHITE))
        if t.width > 5.9:
            t.scale_to_fit_width(5.9)
        items += ([mono(ref, 20, S.GREY)] if ref else []) + [t]
    code = VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    code.align_to([0.4, 0, 0], LEFT).align_to([0, 2.75, 0], UP)
    f = serif("fix: " + fix, 26, OK_C).move_to([0, -3.2, 0])
    g = VGroup(head, doc, ul, code, f)
    g.head, g.doc, g.ul, g.code, g.fix = head, doc, ul, code, f
    return g


class DocMap(VoiceScene):
    def show_panel(self, p, vo, code_at):
        self.play(FadeIn(p.head, shift=DOWN * 0.1), run_time=0.4)
        self.play(FadeIn(p.doc, shift=RIGHT * 0.15), run_time=0.6)
        self.play(Create(p.ul), run_time=0.5)
        vo.wait_until(code_at)
        self.play(FadeIn(p.code, shift=LEFT * 0.15), run_time=0.6)

    def construct(self):
        # ---------------------------------------------------------------- build the map
        title = VGroup(mono("design.md", 22, S.WHITE), sans("· 777 lines", 20, S.GREY)).arrange(RIGHT, buff=0.12)
        title.move_to([0, 3.4, 0]).align_to([-6.3, 0, 0], LEFT)
        mtag = source_tag("measured", "headings", size=20).next_to(title, RIGHT, buff=0.3)
        strip = Rectangle(width=STRIP_W, height=Y_TOP - Y_BOT, stroke_color=S.GREY, stroke_width=2)
        strip.set_fill(S.GREY_DARKER, 1).move_to([STRIP_X, (Y_TOP + Y_BOT) / 2, 0])
        texture = VGroup(*[Line([STRIP_X - STRIP_W / 2 + 0.06, y, 0], [STRIP_X + STRIP_W / 2 - 0.06 - 0.1 * (k % 3 == 2), y, 0],
                                stroke_color=S.GREY_DARK, stroke_width=1) for k, y in enumerate(np.arange(Y_TOP - 0.1, Y_BOT, -0.12))])
        tabs, leaders, labels = VGroup(), VGroup(), VGroup()
        for i, (n, lab, ln, eps) in enumerate(DOC_SECTIONS):
            y_t = line_y(ln)
            tab = Line([STRIP_X - STRIP_W / 2, y_t, 0], [STRIP_X + STRIP_W / 2 + 0.08, y_t, 0], color=S.WHITE,
                       stroke_width=3)
            tabs.add(tab)
            leaders.add(Line([STRIP_X + STRIP_W / 2 + 0.08, y_t, 0], [LABEL_X - 0.08, row_y(i), 0],
                             stroke_color=S.GREY_DARK, stroke_width=1.5))
            t = VGroup(mono(f"§{n}", 20, QUERY_C), serif(lab, 20, S.WHITE)).arrange(RIGHT, buff=0.12)
            t.move_to([0, row_y(i), 0]).align_to([LABEL_X, 0, 0], LEFT)
            labels.add(t)
        col = VGroup(*[ep_chip(e, size=20) for e in EPISODES])
        for k, c in enumerate(col):
            c.move_to([EP_X, 2.95 - k * 0.5, 0])
        col_head = sans("EPISODES", 20, S.GREY).move_to([0, 3.4, 0]).align_to([6.45, 0, 0], RIGHT)
        brackets = VGroup()
        for name, rng, a, b in GROUPS:
            ya, yb = row_y(a) + 0.18, row_y(b - 1) - 0.18
            br = VGroup(Line([GROUP_X, ya, 0], [GROUP_X, yb, 0]), Line([GROUP_X - 0.12, ya, 0], [GROUP_X, ya, 0]),
                        Line([GROUP_X - 0.12, yb, 0], [GROUP_X, yb, 0])).set_stroke(S.GREY, 2)
            txt = VGroup(serif(name, 22, S.WHITE), mono(rng, 20, QUERY_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            txt.move_to([0, (ya + yb) / 2, 0]).align_to([GROUP_X + 0.15, 0, 0], LEFT)
            brackets.add(VGroup(br, txt))
        row_chips = [VGroup() for _ in DOC_SECTIONS]

        # 1 ---------------------------------------------------------------- the strip and the groups
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(title), FadeIn(strip), Create(texture), run_time=0.8)
            self.play(LaggedStart(*[Create(t) for t in tabs], lag_ratio=0.08), FadeIn(mtag), run_time=1.2)
            self.play(Create(leaders), run_time=0.8)
            vo.wait_until("and it is also")
            self.play(FadeIn(col_head), LaggedStart(*[FadeIn(c, shift=LEFT * 0.1) for c in col], lag_ratio=0.06),
                      run_time=1.2)
            vo.wait_until("Its fourteen sections")
            self.play(LaggedStart(*[FadeIn(b, shift=RIGHT * 0.1) for b in brackets], lag_ratio=0.3), run_time=1.2)
            for b in brackets:
                b.set_opacity(0.35)
            self.wait(max(0.1, vo.remaining() - 0.2))

        def light_section(i, rt=0.9):
            n, lab, ln, eps = DOC_SECTIONS[i]
            anims = [FadeIn(labels[i], shift=RIGHT * 0.1), leaders[i].animate.set_stroke(S.WHITE, 2),
                     tabs[i].animate.set_color(QUERY_C)]
            self.play(*anims, run_time=0.4)
            flying = []
            x = CHIP_X0
            for e in eps.split():
                src = col[EPISODES.index(e)]
                c = src.copy()
                target = ep_chip(e, size=20)
                target.move_to([x + target.width / 2, row_y(i), 0])
                x += target.width + 0.08
                flying.append((c, target))
                row_chips[i].add(c)
            self.play(*[Indicate(col[EPISODES.index(e)], color=QUERY_C, scale_factor=1.1) for e in eps.split()],
                      *[c.animate.move_to(t.get_center()) for c, t in flying], run_time=rt)
            self.play(tabs[i].animate.set_color(S.WHITE), run_time=0.2)

        def light_group(g, prev=None):
            anims = [brackets[g].animate.set_opacity(1)]
            if prev is not None:
                anims.append(brackets[prev].animate.set_opacity(0.35))
                a, b = GROUPS[prev][2], GROUPS[prev][3]
                for k in range(a, b):
                    anims += dim_row(labels[k], row_chips[k], 0.4)
            self.play(*anims, run_time=0.5)

        anchors = [["Section one says", "Section two shows", "Section three is"],
                   ["Section four names", "Section five is", "Section six holds", "Section seven is",
                    "Section eight is"],
                   ["Running it", "Testing and CI", "Security and privacy", "Decisions and known",
                    "Then the Milestone", "and one open question"]]
        # 2-4 ------------------------------------------------------------- the three groups
        for g in range(3):
            with self.voiceover(SAY[1 + g]) as vo:
                light_group(g, g - 1 if g else None)
                for k, anchor in zip(range(GROUPS[g][2], GROUPS[g][3]), anchors[g]):
                    vo.wait_until(anchor)
                    light_section(k)
                self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- precise; four RED sentences
        with self.voiceover(SAY[4]) as vo:
            self.play(*[an for k in range(14) for an in dim_row(labels[k], row_chips[k], 1)],
                      FadeOut(brackets), FadeOut(col), FadeOut(col_head), run_time=0.8)
            box67 = SurroundingRectangle(VGroup(labels[5], labels[6], row_chips[5], row_chips[6]), color=OK_C,
                                         buff=0.1, corner_radius=0.1, stroke_width=3)
            cap = VGroup(serif("§6–7: checked row by row", 24, OK_C), serif("against the code ✓", 24, OK_C),
                         source_tag("code", size=20)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
            cap.move_to([4.5, row_y(5) - 0.2, 0])
            vo.wait_until("Sections six and seven")
            self.play(Create(box67), run_time=0.6)
            vo.wait_until("and checked row by row")
            self.play(FadeIn(cap, shift=LEFT * 0.15), run_time=0.6)
            vo.wait_until("Except for four")
            reds = VGroup(*[Line([STRIP_X - STRIP_W / 2 - 0.05, line_y(ln), 0], [STRIP_X + STRIP_W / 2 + 0.05,
                                                                                  line_y(ln), 0], color=STALE_C,
                                 stroke_width=5) for ln in RED_LINES])
            self.play(LaggedStart(*[Create(r) for r in reds], lag_ratio=0.3), run_time=1.2)
            self.play(Indicate(reds, color=STALE_C, scale_factor=1.3), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        the_map = VGroup(title, mtag, strip, texture, tabs, leaders, labels, *row_chips)
        self.play(FadeOut(VGroup(the_map, box67, cap, reds)), run_time=0.6)

        # 6 ---------------------------------------------------------------- 1: depends_on vs --no-deps
        with self.voiceover(SAY[5]) as vo:
            p = panel("1", "§4.2", "design.md:297",
                      "depends_on keeps the order\n(service_completed_successfully\nfor the pipeline …)",
                      "THE CODE DOES",
                      [("justfile:41", "docker compose --profile pipeline\n  run --rm --no-deps data", True),
                       ("", "+ 5 more lines like it", False)], "the justfile's line order is the pipeline order")
            self.show_panel(p, vo, "But just run")
            steps = ["data", "ingest", "extract", "chunk", "validate", "kb-sync"]
            boxes = VGroup(*[VGroup(RoundedRectangle(width=1.75, height=0.6, corner_radius=0.08, stroke_color=CODE_C,
                                                     stroke_width=2), mono(s, 20, S.WHITE)) for s in steps])
            for b in boxes:
                b[1].move_to(b[0])
            boxes.arrange(RIGHT, buff=0.3).move_to([0, -1.55, 0])
            nums = VGroup(*[sans(f"line {k + 1}", 20, S.GREY).next_to(b, UP, buff=0.12) for k, b in enumerate(boxes)])
            nodeps = mono("--no-deps", 20, STALE_C).next_to(boxes, DOWN, buff=0.25)
            self.play(FadeIn(boxes), FadeIn(nums), run_time=0.6)
            self.play(FadeIn(nodeps), run_time=0.3)
            vo.wait_until("The order is simply")
            tk = token(QUERY_C, 0.12).move_to(boxes[0].get_top() + UP * 0.05)
            self.add(tk)
            for b in boxes:
                self.play(tk.animate.move_to(b.get_center()), b[0].animate.set_fill(CODE_C, 0.35), run_time=0.3)
            self.remove(tk)
            self.play(FadeIn(p.fix, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(p, boxes, nums, nodeps)), run_time=0.5)

        # 7 ---------------------------------------------------------------- 2: the reranker
        with self.voiceover(SAY[6]) as vo:
            p = panel("2", "§6.1", "design.md:398-399",
                      "The real app (just up) … with the\nreranker on (as in the M3 deployment)",
                      "THE SAME DOCS, ELSEWHERE",
                      [("design.md:699", "Bedrock's order (reranker off locally)", False),
                       ("README.md:193", "The local stack keeps Bedrock's order", False)],
                      "reranker off locally; on only in the M3 deployment")
            self.show_panel(p, vo, "Locally it is off")

            def toggle(label, on):
                lab = serif(label, 22, S.WHITE)
                track = RoundedRectangle(width=1.1, height=0.5, corner_radius=0.25, stroke_color=S.GREY,
                                         stroke_width=2)
                knob = Dot(radius=0.18, color=S.WHITE)
                knob.move_to(track.get_left() + RIGHT * 0.27)
                st = sans("reranker", 20, S.GREY)
                g = VGroup(lab, VGroup(st, track).arrange(RIGHT, buff=0.2)).arrange(DOWN, buff=0.15)
                knob.move_to(track.get_left() + RIGHT * 0.27)
                g.add(knob)
                g.track, g.knob = track, knob
                return g
            t_loc = toggle("local just up", False).move_to([-3.0, -1.5, 0])
            t_m3 = toggle("M3 deployment", True).move_to([3.0, -1.5, 0])
            for t in (t_loc, t_m3):
                t.knob.move_to(t.track.get_right() + LEFT * 0.27)
                t.track.set_fill(OK_C, 0.5)
            self.play(FadeIn(t_loc), FadeIn(t_m3), run_time=0.6)
            vo.wait_until("Locally it is off")
            off = sans("off", 20, S.GREY)
            self.play(t_loc.knob.animate.move_to(t_loc.track.get_left() + RIGHT * 0.27),
                      t_loc.track.animate.set_fill(S.GREY_DARK, 0.6), run_time=0.6)
            off.next_to(t_loc.track, RIGHT, buff=0.15)
            on = sans("on", 20, OK_C).next_to(t_m3.track, RIGHT, buff=0.15)
            self.play(FadeIn(off), FadeIn(on), run_time=0.3)
            vo.wait_until("and the document itself")
            self.play(Indicate(p.code[2], color=QUERY_C, scale_factor=1.04), run_time=0.8)
            self.play(FadeIn(p.fix, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(p, t_loc, t_m3, off, on)), run_time=0.5)

        # 8 ---------------------------------------------------------------- 3: 1008 vs 403
        with self.voiceover(SAY[7]) as vo:
            p = panel("3", "§7.3", "design.md:614",
                      "a WebSocket from a foreign page\nis closed with code 1008",
                      "THE CODE DOES",
                      [("server.py:220-224", "ws.close(code=1008, …)\nbefore ws.accept()", True)],
                      "refused at the handshake with HTTP 403")
            self.show_panel(p, vo, "In fact the server")
            page = VGroup(RoundedRectangle(width=2.6, height=0.9, corner_radius=0.1, stroke_color=S.PINK,
                                           stroke_width=2), serif("a foreign page", 22, S.WHITE))
            page[1].move_to(page[0])
            srv = VGroup(RoundedRectangle(width=2.6, height=0.9, corner_radius=0.1, stroke_color=CODE_C,
                                          stroke_width=2), mono("web", 24, S.WHITE))
            srv[1].move_to(srv[0])
            page.move_to([-4.0, -1.45, 0])
            srv.move_to([4.0, -1.45, 0])
            req = Arrow(page.get_right() + UP * 0.2, srv.get_left() + UP * 0.2, buff=0.1, color=S.PINK,
                        stroke_width=3, tip_length=0.15)
            req_l = mono("upgrade: websocket", 20, S.PINK).next_to(req, UP, buff=0.08)
            self.play(FadeIn(page), FadeIn(srv), run_time=0.5)
            tk = token(S.PINK, 0.1).move_to(req.get_start())
            self.play(GrowArrow(req), FadeIn(req_l), MoveAlongPath(tk, Line(req.get_start(), req.get_end())),
                      run_time=0.9)
            self.remove(tk)
            vo.wait_until("so the handshake fails")
            resp = Arrow(srv.get_left() + DOWN * 0.2, page.get_right() + DOWN * 0.2, buff=0.1, color=STALE_C,
                         stroke_width=3, tip_length=0.15)
            resp_l = mono("HTTP/1.1 403 Forbidden", 22, STALE_C).next_to(resp, DOWN, buff=0.1)
            mt = source_tag("measured", size=20).next_to(resp_l, DOWN, buff=0.12)
            self.play(GrowArrow(resp), FadeIn(resp_l), run_time=0.7)
            self.play(FadeIn(mt), run_time=0.3)
            vo.wait_until("and no WebSocket")
            self.play(FadeIn(p.fix, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(p, page, srv, req, req_l, resp, resp_l, mt)), run_time=0.5)

        # 9 ---------------------------------------------------------------- 4: holds vs drops
        with self.voiceover(SAY[8]) as vo:
            p = panel("4", "§7.3", "design.md:626",
                      "holds frames back while more than\n500,000 bytes are unsent",
                      "THE CODE DOES",
                      [("app.js:129", "if(…&&ws.bufferedAmount<500000)\n  {ws.send(e.data);}", True)],
                      "the page drops frames; it never queues them")
            self.play(FadeIn(p.head, shift=DOWN * 0.1), run_time=0.4)
            self.play(FadeIn(p.doc, shift=RIGHT * 0.15), Create(p.ul), run_time=0.7)
            # mechanism: frames arrive at a gate; a gauge of unsent bytes; over 500 KB → into the bin
            gate = Line([0.0, -0.75, 0], [0.0, -2.05, 0], color=S.GREY, stroke_width=4)
            gate_l = sans("send?", 20, S.GREY).next_to(gate, UP, buff=0.08)
            mic = sans("audio frames", 20, S.GREY).move_to([-4.6, -0.75, 0])
            gauge_bg = Rectangle(width=3.4, height=0.36, stroke_color=S.GREY, stroke_width=2).move_to([3.9, -1.0, 0])
            gauge_l = sans("unsent bytes", 20, S.GREY).next_to(gauge_bg, UP, buff=0.1)
            mark500 = DashedLine(gauge_bg.get_left() + RIGHT * 2.4 + DOWN * 0.3, gauge_bg.get_left() + RIGHT * 2.4 + UP * 0.3,
                                 color=QUERY_C, dash_length=0.06)
            m500 = mono("500 KB", 20, QUERY_C).next_to(mark500, DOWN, buff=0.06)
            fillbar = Rectangle(width=0.01, height=0.32, stroke_width=0).set_fill(CODE_C, 0.8)
            fillbar.move_to(gauge_bg.get_left(), aligned_edge=LEFT)
            binb = VGroup(Line([-0.9, -2.85, 0], [-0.7, -2.45, 0]), Line([-0.9, -2.85, 0], [0.9, -2.85, 0]),
                          Line([0.9, -2.85, 0], [0.7, -2.45, 0])).set_stroke(STALE_C, 3)
            bin_l = sans("dropped", 20, STALE_C).next_to(binb, RIGHT, buff=0.15)
            self.play(FadeIn(VGroup(gate, gate_l, mic, gauge_bg, gauge_l, mark500, m500, binb, bin_l)), FadeIn(fillbar),
                      run_time=0.6)
            sent_w = [0.7, 1.4, 2.1, 2.7, 3.1]
            for k, w in enumerate(sent_w):
                if k == 3:
                    vo.wait_until("The page drops them")
                    self.play(FadeIn(p.code, shift=LEFT * 0.15), run_time=0.5)
                fr = Square(0.28, stroke_color=QUERY_C, stroke_width=2).set_fill(QUERY_C, 0.5).move_to([-4.6, -1.35, 0])
                over = w > 2.4
                self.add(fr)
                self.play(fr.animate.move_to([-0.35, -1.35, 0]), run_time=0.35, rate_func=linear)
                if not over:
                    new = Rectangle(width=w, height=0.32, stroke_width=0).set_fill(CODE_C, 0.8)
                    new.move_to(gauge_bg.get_left(), aligned_edge=LEFT)
                    self.play(fr.animate.move_to([1.6, -1.35, 0]).set_opacity(0), Transform(fillbar, new), run_time=0.35)
                else:
                    if k == 3:
                        self.play(fillbar.animate.set_fill(STALE_C, 0.85).stretch_to_fit_width(2.8, about_edge=LEFT),
                                  run_time=0.3)
                    self.play(fr.animate.move_to([-0.25 + 0.5 * (k - 3), -2.65, 0]).set_color(STALE_C), run_time=0.4)
                self.remove(fr) if not over else None
            vo.wait_until("and never queued")
            self.play(FadeIn(p.fix, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        clear(self)

        # 10 --------------------------------------------------------------- the checklist and the quick check
        with self.voiceover(SAY[9]) as vo:
            fixes = [("§4.2", "the justfile's line order is the pipeline order"),
                     ("§6.1", "reranker off locally; on only in the M3 deployment"),
                     ("§7.3", "refused at the handshake with HTTP 403"),
                     ("§7.3", "the page drops frames; it never queues them")]
            rows = VGroup()
            for k, (sec, f) in enumerate(fixes):
                r = VGroup(mark_ok(0.32), mono(f"{k + 1}", 22, QUERY_C), mono(sec, 22, S.WHITE), serif(f, 24, S.WHITE)
                           ).arrange(RIGHT, buff=0.25)
                rows.add(r)
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([0, 1.7, 0])
            head = sans("FOUR ONE-LINE FIXES", 20, S.GREY).next_to(rows, UP, buff=0.25).align_to(rows, LEFT)
            self.play(FadeIn(head), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.25),
                      run_time=1.6)
            vo.wait_until("Quick check")
            q = serif("Audio goes missing on a slow connection.\nWhich section, what correction?", 28, QUERY_C)
            q.move_to([0, -0.9, 0])
            self.play(FadeIn(q, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Section seven point three")
            ans = VGroup(mono("§7.3", 28, S.WHITE), serif("drops, not holds", 30, OK_C)).arrange(RIGHT, buff=0.3)
            ans.move_to([0, -2.5, 0])
            self.play(FadeIn(ans, scale=1.1), Indicate(rows[3], color=OK_C, scale_factor=1.03), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        clear(self)

        # 11 --------------------------------------------------------------- the clean frame for the part cut
        with self.voiceover(SAY[10]) as vo:
            for k in range(14):
                leaders[k].set_stroke(S.WHITE, 2)
            self.play(FadeIn(the_map), run_time=1.0)
            line = VGroup(serif("§6 and §7 match", 24, S.WHITE), serif("the code, row by row,", 24, S.WHITE),
                          serif("except these four", 24, S.WHITE), serif("sentences.", 24, S.WHITE)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            line.move_to([0, 0.8, 0]).align_to([2.8, 0, 0], LEFT)
            reds2 = VGroup(*[Line([STRIP_X - STRIP_W / 2 - 0.05, line_y(ln), 0], [STRIP_X + STRIP_W / 2 + 0.05,
                                                                                   line_y(ln), 0], color=STALE_C,
                                  stroke_width=5) for ln in RED_LINES])
            self.play(FadeIn(line, shift=LEFT * 0.1), Create(reds2), run_time=0.8)
            vo.wait_until("Now the teaching fellow")
            nxt = serif("Now the TF\nstarts asking.", 28, QUERY_C).next_to(line, DOWN, buff=0.5).align_to(line, LEFT)
            self.play(FadeIn(nxt, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.wait(2.0)
        clear(self, run_time=0.8)
