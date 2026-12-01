"""S07 · Wish list and receipt (WishListReceipt).

Left GREEN card: the wish list, src/extract/pyproject.toml:7-12 (ranges). Right GREEN card: the receipt,
src/extract/uv.lock (1,231 lines at b75a300), a strip that scrolls past a window: every package with its exact version
and a (shortened) sha256 of its bytes (versions and hash prefixes READ IN CODE at b75a300; the lock's `hash = ...`
sits inside each sdist/wheel entry, condensed here to one line). `--frozen` snaps on as a padlock; the same bytes
travel into a build today and a build next month. Then the eleven receipts as bars (MEASURED `wc -l`, 12,458 lines),
in the four groups of common.LOCK_GROUPS, package counts chunk 30 · web 47 · retrieve 68 (MEASURED), and the CI
check `uv lock --check` (.github/workflows/ci.yml:32) with quick check q5.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CONT_C, ERR_C, LAYER_C, LOCK_GROUPS, LOCK_LINES, LOCK_TOTAL, NARRATION, OK_C, PACKAGES,
                    QUESTION_C, answer_card, born_on, chip, course_tag, crate, evidence_tag, mark_bad, mark_ok, mono,
                    quick_check, sans, serif, text_panel)

SAY = NARRATION["S07"]

WISH = ["dependencies = [",
        '    "boto3>=1.35",',
        '    "pymupdf4llm>=0.0.17",',
        '    "beautifulsoup4>=4.12",',
        '    "lxml>=5.0",',
        '    "markdownify>=0.13",',
        "]"]

# (name, version, first 8 hex of the sdist sha256) from src/extract/uv.lock @ b75a300, in file order
RECEIPT = [("beautifulsoup4", "4.15.0", "288e3ca7"), ("boto3", "1.43.108", "03341f08"),
           ("botocore", "1.43.108", "ee4f75cf"), ("certifi", "2026.7.22", "741e2c3b"),
           ("lxml", "6.1.3", "45222d94"), ("markdownify", "1.2.3", "1a176f05"),
           ("numpy", "2.5.3", "df2d5874"), ("pymupdf", "1.28.2", "5e0be790"),
           ("pymupdf4llm", "1.28.2", "02681698"), ("soupsieve", "2.10", "49e9380d")]


# ------------------------------------------------------------------ local helpers
def card_head(kind: str, path: str, color: str = LAYER_C) -> VGroup:
    return VGroup(sans(kind, 22, color, weight="BOLD"), mono(path, 20, S.GREY)).arrange(DOWN, buff=0.08,
                                                                                         aligned_edge=LEFT)


def receipt_entry(name: str, ver: str, h: str) -> VGroup:
    rows = VGroup(mono("[[package]]", 20, S.GREY_DARK),
                  mono(f'name = "{name}"', 20, S.WHITE),
                  mono(f'version = "{ver}"', 20, S.WHITE),
                  mono(f'hash = "sha256:{h}…"', 20, S.WHITE)).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
    rows.ver, rows.hash = rows[2], rows[3]
    return rows


def padlock(label: str = "--frozen", color: str = QUESTION_C) -> VGroup:
    body = RoundedRectangle(width=0.62, height=0.5, corner_radius=0.06, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.35)
    shackle = Arc(radius=0.2, start_angle=0, angle=PI, stroke_color=color, stroke_width=5)
    shackle.next_to(body, UP, buff=-0.02)
    hole = Dot(body.get_center(), radius=0.06, color=S.BG)
    lab = mono(label, 22, color).next_to(body, RIGHT, buff=0.15)
    g = VGroup(shackle, body, hole, lab)
    g.lock = VGroup(shackle, body, hole)
    return g


def calendar_page(month: str, sub: str) -> VGroup:
    page = RoundedRectangle(width=1.9, height=1.25, corner_radius=0.08, stroke_color=S.WHITE,
                            stroke_width=2).set_fill(S.GREY_DARKER, 1)
    band = Rectangle(width=1.9, height=0.36, stroke_width=0).set_fill(ERR_C, 0.8).align_to(page, UP)
    m = sans(month, 20, S.WHITE).move_to(band)
    s = serif(sub, 20, S.WHITE).move_to(page.get_center() + DOWN * 0.18)
    return VGroup(page, band, m, s)


def receipt_icon(color: str = LAYER_C) -> VGroup:
    p = Rectangle(width=0.42, height=0.6, stroke_color=color, stroke_width=2).set_fill(color, 0.2)
    lines = VGroup(*[Line(LEFT * 0.13, RIGHT * 0.13, color=color, stroke_width=1.5).shift(UP * (0.16 - 0.1 * i))
                     for i in range(4)]).move_to(p)
    return VGroup(p, lines)


class WishListReceipt(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- wish list and receipt
        with self.voiceover(SAY[0]) as vo:
            course = course_tag("AC215 L1 20:37")
            course.move_to([6.5 - course.width / 2, 3.52 - course.height / 2, 0])
            tag = evidence_tag("code")
            tag.move_to([6.5 - tag.width / 2, -3.52 + tag.height / 2, 0])

            wl_head = card_head("WISH LIST", "src/extract/pyproject.toml:7-12")
            wl_panel = text_panel(WISH, size=20, border=LAYER_C)
            wl = VGroup(wl_head, wl_panel).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([-3.45, 0.2, 0])

            rc_head = card_head("RECEIPT", "src/extract/uv.lock · 1,231 lines")
            win = RoundedRectangle(width=4.9, height=4.6, corner_radius=0.12, stroke_color=LAYER_C,
                                   stroke_width=2).set_fill(S.GREY_DARKER, 1)
            rc = VGroup(rc_head, win).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([3.35, -0.2, 0])
            rc_head.align_to(win, LEFT)
            frame_line = win.copy().set_fill(opacity=0)
            # the receipt "scrolls" a page of three packages at a time; a knob on the right shows the position
            pages = []
            for k in range(3):
                pg = VGroup(*[receipt_entry(*e) for e in RECEIPT[3 * k:3 * k + 3]]).arrange(DOWN, buff=0.2,
                                                                                            aligned_edge=LEFT)
                pg.move_to(win).align_to(win, LEFT).shift(RIGHT * 0.25)
                pages.append(pg)
            rail = Line(win.get_corner(UR) + LEFT * 0.15 + DOWN * 0.2, win.get_corner(DR) + LEFT * 0.15 + UP * 0.2,
                        color=S.GREY_DARK, stroke_width=3)
            knob = RoundedRectangle(width=0.1, height=0.5, corner_radius=0.04, stroke_width=0).set_fill(S.GREY, 1)
            knob.move_to(rail.get_start() + DOWN * 0.25)

            self.play(FadeIn(wl_head), FadeIn(wl_panel, shift=UP * 0.2), FadeIn(course), FadeIn(tag), run_time=0.9)
            vo.wait_until("The pyproject file is a wish list")
            self.play(Indicate(wl_head[0], color=LAYER_C), run_time=0.7)
            vo.wait_until("boto3")
            rows = wl_panel.rows
            note = serif("≥ means \"at least\": a range, not a pin", 22, QUESTION_C).next_to(wl_panel, DOWN,
                                                                                            buff=0.25)
            note.align_to(wl_panel, LEFT)
            self.play(rows[1].animate.set_color(QUESTION_C), FadeIn(note), run_time=0.6)
            vo.wait_until("a PDF reader")
            self.play(rows[1].animate.set_color(S.WHITE), rows[2].animate.set_color(QUESTION_C), run_time=0.4)
            vo.wait_until("an HTML parser")
            self.play(rows[2].animate.set_color(S.WHITE), rows[3].animate.set_color(QUESTION_C), run_time=0.4)
            vo.wait_until("and two more")
            self.play(rows[3].animate.set_color(S.WHITE), rows[4].animate.set_color(QUESTION_C),
                      rows[5].animate.set_color(QUESTION_C), run_time=0.4)

            vo.wait_until("The uv dot lock file is the receipt")
            self.play(rows[4].animate.set_color(S.WHITE), rows[5].animate.set_color(S.WHITE),
                      FadeIn(rc_head), FadeIn(win), FadeIn(frame_line), FadeIn(rail), FadeIn(knob),
                      FadeIn(pages[0]), run_time=0.9)
            knob_step = (rail.get_length() - 0.5) / 2

            def flip(old, new, recolor=()):
                for r in recolor:
                    for e in new:
                        r(e)
                self.play(FadeOut(old, shift=UP * 0.25), FadeIn(new, shift=UP * 0.25),
                          knob.animate.shift(DOWN * knob_step), run_time=0.8)

            vo.wait_until("every package that was actually chosen")
            flip(pages[0], pages[1])
            vo.wait_until("its exact version")
            self.play(*[e.ver.animate.set_color(LAYER_C) for e in pages[1]], run_time=0.5)
            vo.wait_until("a fingerprint of its bytes")
            self.play(*[e.hash.animate.set_color(QUESTION_C) for e in pages[1]], run_time=0.5)
            flip(pages[1], pages[2], recolor=(lambda e: e.ver.set_color(LAYER_C),
                                              lambda e: e.hash.set_color(QUESTION_C)))
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- --frozen: same bytes next month
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(wl, note)), run_time=0.5)
            lock = padlock().move_to([2.9, -3.2, 0])
            self.play(FadeIn(lock, shift=UP * 0.6), run_time=0.6)
            self.play(lock.lock.animate.scale(1.15), rate_func=there_and_back, run_time=0.4)
            rule = VGroup(serif("install exactly this;", 24, QUESTION_C),
                          serif("never re-shop", 24, QUESTION_C)).arrange(DOWN, buff=0.06)
            rule.move_to([-3.4, 2.55, 0])
            self.play(FadeIn(rule), run_time=0.6)

            cal = calendar_page("DEC", "today").move_to([-3.4, 1.0, 0])
            c1 = crate("build today", width=2.8, height=0.9, size=20).move_to([-5.0, -1.7, 0])
            c2 = crate("build next month", width=2.8, height=0.9, size=20).move_to([-1.9, -1.7, 0])
            self.play(FadeIn(cal), FadeIn(c1), run_time=0.6)
            src = win.get_left() + DOWN * 0.3

            def pour(target, n=5):
                dots = VGroup(*[Square(0.13, stroke_width=0).set_fill(LAYER_C, 1).move_to(src) for _ in range(n)])
                self.add(dots)
                paths = [ArcBetweenPoints(src, target.get_center() + RIGHT * (i - n / 2) * 0.25, angle=0.6)
                         for i in range(n)]
                self.play(LaggedStart(*[MoveAlongPath(d, p) for d, p in zip(dots, paths)], lag_ratio=0.15),
                          run_time=1.3)
                self.play(FadeOut(dots), target.frame.animate.set_fill(LAYER_C, 0.4), run_time=0.4)

            pour(c1)
            vo.wait_until("So a build next month")
            cal2 = calendar_page("JAN", "next month").move_to(cal)
            self.play(FadeOut(cal, shift=UP * 0.3), FadeIn(cal2, shift=UP * 0.3), FadeIn(c2), run_time=0.7)
            pour(c2)
            eq = VGroup(mark_ok(0.4), serif("same bytes", 26, OK_C)).arrange(RIGHT, buff=0.15)
            eq.next_to(VGroup(c1, c2), DOWN, buff=0.35)
            self.play(FadeIn(eq, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*[m for m in self.mobjects if m not in (course, tag)])), run_time=0.6)

        # 3 ---------------------------------------------------------------- eleven receipts
        with self.voiceover(SAY[2]) as vo:
            order = [n for _, names, _ in LOCK_GROUPS for n in names]
            color_of = {n: c for _, names, c in LOCK_GROUPS for n in names}
            vmax = max(LOCK_LINES.values())
            pitch, bar_h, x_lab, x0, wmax = 0.4, 0.28, -3.7, -3.55, 3.55
            y_top = 2.55
            bars = VGroup()
            row_of = {}
            for i, n in enumerate(order):
                y = y_top - i * pitch
                lab = mono(n, 20, S.WHITE if not n.startswith("tests") else S.GREY)
                lab.move_to([x_lab - lab.width / 2, y, 0])
                col = color_of[n] if color_of[n] != S.GREY_DARK else S.GREY
                b = Rectangle(width=wmax * LOCK_LINES[n] / vmax, height=bar_h, stroke_width=0).set_fill(
                    col, 0.85 if color_of[n] != S.GREY_DARK else 0.4)
                b.move_to([x0 + b.width / 2, y, 0])
                v = mono(f"{LOCK_LINES[n]:,}", 20, S.GREY).next_to(b, RIGHT, buff=0.1)
                row = VGroup(lab, b, v)
                row.lab, row.bar, row.val = lab, b, v
                row_of[n] = row
                bars.add(row)
            head = VGroup(sans("uv.lock", 20, LAYER_C), serif("lines per code folder", 22, S.GREY)
                          ).arrange(RIGHT, buff=0.15).move_to([-3.2, 3.15, 0])
            mtag = evidence_tag("measured", "wc -l", size=20)
            mtag.move_to([6.5 - mtag.width / 2, -3.52 + mtag.height / 2, 0])
            self.play(FadeOut(tag), FadeIn(head), FadeIn(mtag), run_time=0.4)
            self.play(LaggedStart(*[AnimationGroup(FadeIn(r.lab), GrowFromEdge(r.bar, LEFT), FadeIn(r.val))
                                    for r in bars], lag_ratio=0.15), run_time=2.6)
            vo.wait_until("eleven receipts")
            total = VGroup(sans("11", 34, LAYER_C, weight="BOLD"), serif("receipts ·", 24, S.WHITE),
                           sans("12,458", 34, LAYER_C, weight="BOLD"), serif("lines", 24, S.WHITE)
                           ).arrange(RIGHT, buff=0.12)
            total.move_to([3.3, 2.0, 0])
            assert sum(LOCK_LINES.values()) == LOCK_TOTAL
            self.play(FadeOut(course), FadeIn(total, shift=DOWN * 0.1), run_time=0.7)

            vo.wait_until("That is what one container per step buys")
            born = born_on("10-19", "Nadir", "one lock per service").move_to([3.3, 2.75, 0])
            legend = VGroup()
            for text, names, col in LOCK_GROUPS:
                sw = Square(0.22, stroke_width=0).set_fill(S.GREY if col == S.GREY_DARK else col,
                                                           0.4 if col == S.GREY_DARK else 0.85)
                legend.add(VGroup(sw, serif(text, 20, S.WHITE)).arrange(RIGHT, buff=0.15))
            legend.arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([3.55, 1.0, 0])
            self.play(FadeIn(born), LaggedStart(*[FadeIn(l, shift=LEFT * 0.1) for l in legend], lag_ratio=0.2),
                      run_time=1.2)

            vo.wait_until("The chunk container carries")
            pk = VGroup(*[VGroup(mono(n, 20, S.WHITE), sans(str(PACKAGES[n]), 28, LAYER_C, weight="BOLD"),
                                 serif("packages", 20, S.GREY)).arrange(DOWN, buff=0.04)
                          for n in ("chunk", "web", "retrieve")]).arrange(RIGHT, buff=0.45).move_to([3.85, -0.45, 0])
            self.play(FadeIn(pk[0], shift=UP * 0.1), Indicate(row_of["chunk"].bar, color=LAYER_C), run_time=0.8)
            vo.wait_until("not retrieve's")
            self.play(FadeIn(pk[2], shift=UP * 0.1), Indicate(row_of["retrieve"].bar, color=LAYER_C), run_time=0.6)
            vo.wait_until("or web's")
            self.play(FadeIn(pk[1], shift=UP * 0.1), Indicate(row_of["web"].bar, color=CONT_C), run_time=0.6)

            vo.wait_until("Only extract carries the PDF parsers")
            slot = [3.35, -1.65, 0]
            n1 = VGroup(mono("extract", 20, S.WHITE), serif("alone: pymupdf4llm, lxml, bs4", 20, S.WHITE)
                        ).arrange(RIGHT, buff=0.15).move_to(slot)
            hl = SurroundingRectangle(row_of["extract"], color=QUESTION_C, buff=0.05)
            self.play(Create(hl), FadeIn(n1), run_time=0.7)
            vo.wait_until("only retrieve can carry torch")
            n2 = VGroup(VGroup(mono("retrieve", 20, S.WHITE), mono("torch==2.14.0", 20, QUESTION_C)
                               ).arrange(RIGHT, buff=0.15),
                        serif("only with the opt-in extra cross-encoder", 20, S.GREY)).arrange(DOWN, buff=0.08)
            n2.move_to(slot)
            hl2 = SurroundingRectangle(row_of["retrieve"], color=QUESTION_C, buff=0.05)
            self.play(ReplacementTransform(hl, hl2), FadeOut(n1), FadeIn(n2), run_time=0.7)

            vo.wait_until("Notice that the receipts follow code folders")
            cap = serif("11 receipts = 9 code folders + 2 test folders; not the same 9 as the services", 22,
                        QUESTION_C).move_to([0, -3.15, 0])
            if cap.width > 9.8:
                cap.scale_to_fit_width(9.8)
            cap.move_to([-1.3, -3.15, 0])
            self.play(FadeOut(hl2), FadeOut(n2), FadeIn(cap), run_time=0.7)
            vo.wait_until("Ingest has no receipt")
            gy = y_top - len(order) * pitch
            ghost_lab = mono("ingest", 20, ERR_C)
            ghost_lab.move_to([x_lab - ghost_lab.width / 2, gy, 0])
            ghost_bar = DashedVMobject(Rectangle(width=1.0, height=bar_h, stroke_color=ERR_C, stroke_width=2),
                                       num_dashes=14).move_to([x0 + 0.5, gy, 0])
            ghost_note = serif("no receipt: borrows data's image", 20, ERR_C).next_to(ghost_bar, RIGHT, buff=0.15)
            self.play(FadeIn(ghost_lab), Create(ghost_bar), FadeIn(ghost_note), run_time=0.8)
            vo.wait_until("the reranker has a receipt")
            rr = SurroundingRectangle(row_of["reranker"], color=ERR_C, buff=0.05)
            rr_note = serif("no service", 20, ERR_C).next_to(rr, RIGHT, buff=0.1)
            self.play(Create(rr), FadeIn(rr_note), FadeOut(row_of["reranker"].val), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 4 ---------------------------------------------------------------- the price; quick check q5
        with self.voiceover(SAY[3]) as vo:
            names = [n for _, ns, _ in LOCK_GROUPS for n in ns]
            icons = VGroup(*[receipt_icon() for _ in names]).arrange(RIGHT, buff=0.5).move_to([0, 1.95, 0])
            labs = VGroup(*[mono(n.replace("tests/", "t/"), 20, S.GREY) for n in names])
            for ic, lb in zip(icons, labs):
                lb.next_to(ic, DOWN, buff=0.1)
            # staggered labels so neighbours never touch
            for i, lb in enumerate(labs):
                if i % 2:
                    lb.shift(DOWN * 0.3)
            price = serif("the price: 11 receipts to keep honest", 26, S.WHITE).move_to([0, 3.15, 0])
            self.play(FadeIn(price), LaggedStart(*[FadeIn(i, shift=DOWN * 0.2) for i in icons], lag_ratio=0.08),
                      FadeIn(labs), run_time=1.4)
            vo.wait_until("Quick check")
            qc = quick_check("Someone adds a library to chunk/pyproject.toml\nand forgets uv lock. Who notices?",
                             width=10.0, size=26).move_to([0, 0.2, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.7)
            idx = names.index("chunk")
            pen = Dot(icons[idx].get_center(), radius=0.09, color=QUESTION_C)
            self.play(Flash(icons[idx], color=QUESTION_C), icons[idx][0].animate.set_stroke(QUESTION_C),
                      FadeIn(pen), run_time=0.6)
            vo.wait_until("C I does")
            badge = VGroup(sans("CI", 22, S.BG, weight="BOLD"), mono("uv lock --check", 20, S.BG)
                           ).arrange(RIGHT, buff=0.15)
            badge_bg = RoundedRectangle(width=badge.width + 0.4, height=badge.height + 0.25, corner_radius=0.1,
                                        stroke_width=0).set_fill(S.WHITE, 0.95)
            badge = VGroup(badge_bg, badge.move_to(badge_bg))
            src = mono(".github/workflows/ci.yml:32", 20, S.GREY).move_to([0, -3.2, 0])
            ans = answer_card("CI's uv lock --check,\nbefore any image is built", width=8.0, size=26)
            ans.move_to(qc)
            self.play(ReplacementTransform(qc, ans), FadeIn(src), FadeOut(pen), run_time=0.7)
            # the CI scanner walks every folder: ten match, chunk's does not
            scan = Line(UP * 0.45, DOWN * 0.45, color=S.WHITE, stroke_width=4).move_to(icons[0].get_left()
                                                                                         + LEFT * 0.25)
            self.play(Create(scan), run_time=0.3)
            marks = VGroup()
            for i, ic in enumerate(icons):
                m = (mark_bad(0.26) if i == idx else mark_ok(0.3)).next_to(ic, UP, buff=0.08)
                if i == idx:
                    ic[0].set_stroke(ERR_C)
                marks.add(m)
                self.play(scan.animate.move_to(ic.get_right() + RIGHT * 0.16), FadeIn(m), run_time=0.22)
            agree = VGroup(badge, serif("every folder: wish list and receipt still agree?", 24, S.WHITE)
                           ).arrange(RIGHT, buff=0.25).move_to([0, -1.45, 0])
            fail = serif("chunk: no → the pull request fails", 24, ERR_C).next_to(agree, DOWN, buff=0.2)
            self.play(FadeOut(scan), FadeIn(agree), run_time=0.5)
            vo.wait_until("before any image is built")
            self.play(FadeIn(fail, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
