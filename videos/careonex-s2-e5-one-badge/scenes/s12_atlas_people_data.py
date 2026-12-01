"""S12 · The atlas I: people and data (AtlasPeopleData).

0. V-S ServiceAtlas frame: five column headers people · data · models · compute · operations (they double as the
   Part 2 strip), a grey shelf "never used", the card-style legend and the four GOLD meters.
1. The trace: the YELLOW question flies across the empty grid and lights only Nova Sonic, Titan, the KB, S3 Vectors,
   STS and S3 ("every call"), then they dim back.
2. People column (outline, free): Identity Center, IAM, STS (M1), Access Analyzer + policy simulator (M3, 11-11,
   policy-simulation-2026-11-11.md:1-7). "free" is INFERRED (AWS pricing, not in the repo).
3. Data column (solid, shelf rent): the KB bucket (config.py:1-5, buckets.py: versioned), the ML bucket, S3 Vectors
   (src/kb-sync/README.md:26-27: cents vs ~$175/month), the Knowledge Base (coin slot per query), ECR
   (deploy/retrieve/README.md:75: ~ $0.05/month for the 547 MB image). A detail panel over the empty columns carries
   each card's one-liner as it lands.
4. Callback chip: "the KB, from the inside: season 1 E2".
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ACCOUNT, AWS_C, DOORS, GUESS_C, MONEY_C, NARRATION, PATTERN_C, QUESTION_C, ROUTE_C, STORE_C,
                    chip, envelope, evidence_tag, inferred, meter, mono, sans, serif)

SAY = NARRATION["S12"]

XS = [-5.2, -2.6, 0.0, 2.6, 5.2]
COL_W = 2.52
COL_TOP, COL_BOT = 2.95, -1.55
SLOTS = [2.45 - 0.88 * i for i in range(5)]
PANEL_C = (2.6, 0.7)
PANEL_W, PANEL_H = 7.7, 4.5


def strip_text(m):
    """Remove every Text inside a meter glyph (its tiny '$' / 'GB·mo' labels) so the icon is pure shape."""
    for sub in list(m.submobjects):
        if isinstance(sub, Text):
            m.remove(sub)
        else:
            strip_text(sub)
    return m


def icon(kind: str, size: float = 0.32) -> VGroup:
    m = strip_text(meter(kind, size))
    if kind == "taxi":   # a little roof sign, so the empty box still reads as a taxi meter
        sign = Polygon([-size * 0.25, 0, 0], [size * 0.25, 0, 0], [size * 0.15, size * 0.18, 0],
                       [-size * 0.15, size * 0.18, 0], stroke_color=MONEY_C, stroke_width=2).set_fill(MONEY_C, 0.5)
        sign.next_to(m, UP, buff=0.0)
        m.add(sign)
    return m


def grid_card(name: str, milestone: str | None, status: str = "billing", meter_kind: str | None = None,
              col: int = 0, slot: int = 0, color: str = AWS_C) -> VGroup:
    """A compact atlas card for the grid: name (sans 20) over milestone; meter icon at the right."""
    w, h = COL_W - 0.1, 0.76
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=color, stroke_width=2.5)
    frame.set_fill(color, 0.22 if status == "billing" else 0.03)
    nm = sans(name, 20, S.WHITE)
    rows = [nm]
    if milestone:
        rows.append(sans(milestone, 20, S.GREY))
    inner = VGroup(*rows).arrange(DOWN, buff=0.04, aligned_edge=LEFT)
    inner.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.1)
    g = VGroup(frame, inner)
    if status == "unused":
        frame.set_stroke(opacity=0)
        g.add(DashedVMobject(frame.copy().set_fill(opacity=0).set_stroke(color, 2.5, opacity=1), num_dashes=30))
    if meter_kind:
        m = icon(meter_kind, 0.26).move_to(frame.get_corner(DR) + LEFT * 0.3 + UP * 0.2)
        g.add(m)
        g.meter = m
    g.frame = frame
    g.move_to([XS[col], SLOTS[slot], 0])
    return g


def panel_bg() -> RoundedRectangle:
    return RoundedRectangle(width=PANEL_W, height=PANEL_H, corner_radius=0.16, stroke_color=AWS_C,
                            stroke_width=2).set_fill(S.BG, 0.97).move_to([*PANEL_C, 0])


def place_in_panel(content: VGroup, bg: RoundedRectangle) -> VGroup:
    content.next_to(bg.get_corner(UL), DR, buff=0.3)
    return content


def swatch(style: str) -> VGroup:
    r = RoundedRectangle(width=0.6, height=0.34, corner_radius=0.06, stroke_color=AWS_C, stroke_width=2.5)
    if style == "solid":
        r.set_fill(AWS_C, 0.35)
    elif style == "dotted":
        d = DashedVMobject(r.copy(), num_dashes=14).set_stroke(AWS_C, 2.5)
        r.set_stroke(opacity=0)
        return VGroup(r, d)
    elif style == "grey":
        r.set_stroke(S.GREY)
    elif style == "eval":
        f = sans("EVAL", 20, S.PURPLE)
        return VGroup(r.set_stroke(S.PURPLE), f.next_to(r, RIGHT, buff=0.08))
    return VGroup(r)


def detail(title: str, lines: list, title_color: str = AWS_C) -> VGroup:
    """Detail-panel body: an ORANGE mono title, then serif lines (str) or ready-made mobjects."""
    rows = [mono(title, 20, title_color)]
    for ln in lines:
        rows.append(serif(ln, 22) if isinstance(ln, str) else ln)
    return VGroup(*rows).arrange(DOWN, buff=0.2, aligned_edge=LEFT)


class AtlasPeopleData(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- the empty atlas and its legends
        heads = VGroup(*[chip(d, S.GREY_DARK, size=20, fill=0.06).move_to([x, 3.3, 0]) for d, x in zip(DOORS, XS)])
        cols = VGroup(*[RoundedRectangle(width=COL_W, height=COL_TOP - COL_BOT, corner_radius=0.14,
                                         stroke_color=S.GREY_DARK, stroke_width=2)
                        .move_to([x, (COL_TOP + COL_BOT) / 2, 0]) for x in XS])
        shelf = RoundedRectangle(width=12.85, height=0.5, corner_radius=0.12, stroke_color=S.GREY,
                                 stroke_width=2).set_fill(S.GREY, 0.08).move_to([0, -1.97, 0])
        shelf_l = sans("never used", 20, S.GREY).move_to(shelf).align_to(shelf, LEFT).shift(RIGHT * 0.25)
        legend_items = [VGroup(icon(k, 0.38), serif(t, 20, MONEY_C)).arrange(RIGHT, buff=0.15)
                        for k, t in [("coin", "coin slot: per call"), ("stopwatch", "stopwatch: per second running"),
                                     ("taxi", "taxi meter: per hour it exists"),
                                     ("shelf", "shelf rent: per GB-month")]]
        legend = VGroup(VGroup(*legend_items[:2]).arrange(RIGHT, buff=0.6),
                        VGroup(*legend_items[2:]).arrange(RIGHT, buff=0.6)).arrange(DOWN, buff=0.14)
        legend.move_to([0, -2.95, 0])
        with self.voiceover(SAY[0]) as vo:
            ttl = serif("the service atlas", 44).move_to([0, 0.7, 0])
            self.play(FadeIn(ttl, shift=UP * 0.2), run_time=0.7)
            vo.wait_until("It has five columns")
            self.play(FadeOut(ttl), run_time=0.3)
            for i, an in enumerate(["people", "data", "models", "compute", "operations"]):
                if i:
                    vo.wait_until(an)
                self.play(FadeIn(heads[i], shift=DOWN * 0.1), Create(cols[i]), run_time=0.35)
            vo.wait_until("and a grey shelf below")
            self.play(FadeIn(shelf), FadeIn(shelf_l), run_time=0.6)
            # the card styles, briefly, over the empty right-hand columns
            bg = panel_bg()
            styles = [("solid", "used and billing"), ("outline", "used and free"), ("dotted", "allowed but unused"),
                      ("eval", "evaluation only"), ("grey", "never used")]
            srows = VGroup(*[VGroup(swatch(s), serif(t, 22)).arrange(RIGHT, buff=0.25) for s, t in styles])
            srows.arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            sh = sans("CARD STYLES", 20, S.GREY)
            sty = place_in_panel(VGroup(sh, srows).arrange(DOWN, buff=0.25, aligned_edge=LEFT), bg)
            self.play(FadeIn(bg), FadeIn(sty), run_time=0.6)
            vo.wait_until("Money runs on four meters")
            self.play(FadeOut(VGroup(bg, sty)), run_time=0.4)
            for item, an in zip(legend_items, ["a coin slot", "a stopwatch", "a taxi meter", "and shelf rent"]):
                vo.wait_until(an)
                self.play(FadeIn(item, shift=UP * 0.1), run_time=0.35)
                self.play(Indicate(item[0], color=MONEY_C, scale_factor=1.3), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- the trace: one question, six doors
        trace = [("Nova Sonic", 2, 0), ("Titan Embed V2", 2, 1), ("Knowledge Base", 1, 3), ("S3 Vectors", 1, 2),
                 ("STS", 0, 2), ("S3 · KB bucket", 1, 0)]
        anchors = ["Nova Sonic", "Titan", "the knowledge base", "the vector store", "STS", "and S3"]
        faint = [grid_card(n, None, "free", None, c, s, color=QUESTION_C) for n, c, s in trace]
        with self.voiceover(SAY[1]) as vo:
            env = envelope(0.5).move_to([-5.5, -1.2, 0])
            q = sans("the question", 20, QUESTION_C).next_to(env, UP, buff=0.08)
            rider = VGroup(env, q)
            self.play(FadeIn(rider, shift=RIGHT * 0.2), run_time=0.5)
            every = chip("every call", QUESTION_C, size=22, mono_font=False, fill=0.12).move_to([XS[3], 1.6, 0])
            lit = VGroup()
            for card, an in zip(faint, anchors):
                vo.wait_until(an)
                card.frame.set_fill(QUESTION_C, 0.12)
                self.play(rider.animate.move_to(card.get_center() + DOWN * 0.05), run_time=0.45)
                self.play(FadeIn(card, scale=0.9), run_time=0.3)
                lit.add(card)
                if len(lit) == 1:
                    self.play(FadeIn(every), run_time=0.3)
            self.play(rider.animate.move_to([XS[3], 0.5, 0]), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 1.0))
            self.play(FadeOut(VGroup(lit, rider, every)), run_time=0.7)

        # 2 ---------------------------------------------------------------- people: free doors
        people = [("Identity Center", "IAM Identity Center", "the reception desk", "M1"),
                  ("IAM", "IAM", "the rulebook", "M1"),
                  ("STS", "STS", "the badge printer", "M1"),
                  ("Access Analyzer", "Access Analyzer + policy simulator", "the policy checker: 51 tests", "M3 · 11-11")]
        p_anchors = ["the reception desk", "the rulebook", "the badge printer", "and the policy checker"]
        with self.voiceover(SAY[2]) as vo:
            self.play(heads[0].bg.animate.set_stroke(ROUTE_C).set_fill(ROUTE_C, 0.35), run_time=0.4)
            bg = panel_bg()
            ph = VGroup(sans("PEOPLE · all free", 22, AWS_C), inferred("free: AWS pricing")).arrange(RIGHT, buff=0.3)
            body = VGroup()
            for short, full, nick, ms in people:
                body.add(VGroup(mono(full, 20, AWS_C),
                                VGroup(serif(nick, 22), sans(ms, 20, S.GREY)).arrange(RIGHT, buff=0.25))
                         .arrange(DOWN, buff=0.06, aligned_edge=LEFT))
            body.arrange(DOWN, buff=0.16, aligned_edge=LEFT)
            src = evidence_tag("notes", "policy-simulation-2026-11-11.md:1-7")
            content = place_in_panel(VGroup(ph, body, src).arrange(DOWN, buff=0.2, aligned_edge=LEFT), bg)
            self.play(FadeIn(bg), FadeIn(ph), run_time=0.5)
            pcards = VGroup()
            for i, ((short, full, nick, ms), an) in enumerate(zip(people, p_anchors)):
                vo.wait_until(an)
                c = grid_card(short, ms.split(" ")[0], "free", None, 0, i)
                self.play(FadeIn(body[i], shift=RIGHT * 0.1), FadeIn(c, shift=LEFT * 0.4), run_time=0.5)
                pcards.add(c)
            self.play(FadeIn(src), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(ph, body, src)), heads[0].bg.animate.set_stroke(S.GREY_DARK).set_fill(S.GREY_DARK,
                                                                                                         0.06),
                  run_time=0.4)

        # 3 ---------------------------------------------------------------- data: rent by the GB-month
        with self.voiceover(SAY[3]) as vo:
            self.play(heads[1].bg.animate.set_stroke(ROUTE_C).set_fill(ROUTE_C, 0.35), run_time=0.4)
            rent = VGroup(icon("shelf", 0.9), serif("storage is rented\nby the gigabyte-month", 28, MONEY_C))
            rent.arrange(RIGHT, buff=0.4)
            dh = sans("DATA · a little every month, just by existing", 22, AWS_C)
            cur = place_in_panel(VGroup(dh, rent).arrange(DOWN, buff=0.5, aligned_edge=LEFT), bg)
            self.play(FadeIn(cur), run_time=0.5)
            vo.wait_until("because storage is rented")
            self.play(Indicate(rent[0], color=MONEY_C, scale_factor=1.15), run_time=0.8)

            def swap(new, card):
                nonlocal cur
                place_in_panel(new, bg)
                self.play(FadeOut(cur), FadeIn(new, shift=UP * 0.1), FadeIn(card, shift=LEFT * 0.4), run_time=0.6)
                cur = new

            dcards = VGroup()
            # the knowledge bucket
            vo.wait_until("The knowledge bucket holds")
            prefixes = VGroup(*[chip(p, STORE_C, size=20, fill=0.1) for p in
                                ("raw/", "text/", "chunks/", "config/", "dvc/", "reranker/")])
            prefixes.arrange_in_grid(rows=2, cols=3, buff=(0.15, 0.12), flow_order="rd")
            ver = chip("versioned: old copies stay", STORE_C, size=20, mono_font=False, fill=0.12)
            d0 = detail(f"S3 · ac215-program-kb-{ACCOUNT}",
                        ["the library's shelves, snapshots, reranker data",
                         VGroup(prefixes, ver).arrange(DOWN, buff=0.15, aligned_edge=LEFT),
                         evidence_tag("code", "config.py:1-5 · buckets.py")])
            c0 = grid_card("S3 · KB bucket", "M2", "billing", "shelf", 1, 0)
            swap(d0, c0)
            dcards.add(c0)
            vo.wait_until("with versioning")
            self.play(Indicate(ver, color=STORE_C), run_time=0.7)
            # the ML bucket
            vo.wait_until("A second bucket holds")
            d1 = detail(f"S3 · ac215-ml-{ACCOUNT}", ["SageMaker's output", sans("M3", 20, S.GREY)])
            c1 = grid_card("S3 · ML bucket", "M3", "billing", "shelf", 1, 1)
            swap(d1, c1)
            dcards.add(c1)
            # S3 Vectors: cents vs ~$175
            vo.wait_until("The vector store is the shelf")
            bar_lab1 = serif("S3 Vectors: cents a month", 22, MONEY_C)
            bar_lab2 = serif("OpenSearch Serverless: ~ $175 a month", 22, S.GREY)
            b1 = Rectangle(width=0.12, height=0.26, stroke_width=0).set_fill(MONEY_C, 0.9)
            b2 = Rectangle(width=6.6, height=0.26, stroke_width=0).set_fill(S.GREY, 0.7)
            bars = VGroup(VGroup(bar_lab1, b1).arrange(DOWN, buff=0.08, aligned_edge=LEFT),
                          VGroup(bar_lab2, b2).arrange(DOWN, buff=0.08, aligned_edge=LEFT)).arrange(
                DOWN, buff=0.2, aligned_edge=LEFT)
            d2 = detail("S3 Vectors", [mono(f"ac215-program-vectors-{ACCOUNT}", 20, S.WHITE),
                                       VGroup(sans("index", 20, S.GREY), mono("program-kb", 20, STORE_C))
                                       .arrange(RIGHT, buff=0.15),
                                       "the shelf the knowledge base searches"])
            c2 = grid_card("S3 Vectors", "M2", "billing", "shelf", 1, 2)
            swap(d2, c2)
            dcards.add(c2)
            vo.wait_until("chosen because it costs cents")
            d2b = detail("S3 Vectors", ["the shelf the knowledge base searches", bars,
                                        evidence_tag("notes", "src/kb-sync/README.md:26-27")])
            place_in_panel(d2b, bg)
            b1.stretch(0.01, 0, about_edge=LEFT)
            b2.stretch(0.01 / 6.6, 0, about_edge=LEFT)
            self.play(FadeOut(cur), FadeIn(d2b), run_time=0.5)
            cur = d2b
            self.play(b1.animate.stretch(100, 0, about_edge=LEFT), run_time=0.6)
            self.play(b2.animate.stretch(6.6 / 0.01, 0, about_edge=LEFT), run_time=1.4)
            # the knowledge base: a coin per query
            vo.wait_until("The knowledge base itself charges")
            slot = icon("coin", 0.8)
            k_env = envelope(0.45)
            q_row = VGroup(k_env, Arrow(LEFT, RIGHT, color=ROUTE_C, stroke_width=4).scale(0.5), slot)
            q_row.arrange(RIGHT, buff=0.25)
            d3 = detail("Bedrock Knowledge Base · ac215-program-kb",
                        [q_row, serif("a coin per query; idle costs nothing", 22, MONEY_C), sans("M2", 20, S.GREY)])
            c3 = grid_card("Knowledge Base", "M2", "billing", "coin", 1, 3)
            swap(d3, c3)
            dcards.add(c3)
            drop = icon("coin", 0.8)[2].copy()
            drop.move_to(slot.get_top() + UP * 0.35)
            self.play(k_env.animate.shift(RIGHT * 0.3), FadeIn(drop), run_time=0.4)
            self.play(drop.animate.move_to(slot[2]), k_env.animate.shift(LEFT * 0.3), run_time=0.5)
            self.play(FadeOut(drop), Indicate(slot, color=MONEY_C), run_time=0.4)
            # ECR
            vo.wait_until("And ECR is a private shelf")
            imgs = VGroup(*[chip(n, STORE_C, size=20, fill=0.1) for n in ("ac215-retrieve", "ac215-train-smoke")])
            imgs.arrange(RIGHT, buff=0.2)
            d4 = detail("ECR", ["a private shelf for our Docker images (E8)", imgs,
                                sans("M3", 20, S.GREY)])
            c4 = grid_card("ECR", "M3", "billing", "shelf", 1, 4)
            swap(d4, c4)
            dcards.add(c4)
            vo.wait_until("about five cents a month")
            cost = chip("≈ $0.05 / month for the 547 MB image", MONEY_C, size=20, mono_font=False, fill=0.12)
            esrc = evidence_tag("notes", "deploy/retrieve/README.md:75")
            VGroup(cost, esrc).arrange(DOWN, buff=0.15, aligned_edge=LEFT).next_to(d4, DOWN, buff=0.2,
                                                                                    aligned_edge=LEFT)
            self.play(FadeIn(cost, shift=UP * 0.1), FadeIn(esrc), Indicate(imgs[0], color=STORE_C), run_time=0.7)
            cur = VGroup(cur, cost, esrc)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(cur, bg)), heads[1].bg.animate.set_stroke(S.GREY_DARK).set_fill(S.GREY_DARK, 0.06),
                  run_time=0.5)

        # 4 ---------------------------------------------------------------- callback: here, just a door
        with self.voiceover(SAY[4]) as vo:
            cb = chip("the KB, from the inside: season 1 E2", S.GREY, size=22, mono_font=False, fill=0.06)
            cb.bg.set_fill(S.BG, 1)
            cb.move_to([XS[3] + 0.6, SLOTS[3], 0])
            link = Line(c3.frame.get_right(), cb.get_left(), color=S.GREY, stroke_width=2)
            self.play(Create(link), FadeIn(cb, shift=LEFT * 0.1), run_time=0.6)
            vo.wait_until("Here, it is just a door")
            self.play(Indicate(c3, color=QUESTION_C, scale_factor=1.08), run_time=0.8)
            self.play(LaggedStart(*[Indicate(c.meter, color=MONEY_C, scale_factor=1.3) for c in dcards],
                                  lag_ratio=0.15), run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
