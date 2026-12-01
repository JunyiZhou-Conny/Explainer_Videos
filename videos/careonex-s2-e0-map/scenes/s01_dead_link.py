"""S01 · The dead link (cold open, no ribbon).

1. README's "Call the API" table: the PINK base URL floats to an empty dashed ORANGE outline.
2. `just ui-cloud` stops (no API key); README 186-188: the service is deleted after M3.
3. A GOLD taxi meter runs 11-11 -> 11-26 (~$6/day), then the RED stamp "deleted 11-26".
4. Split screen: `just demo` on a laptop, two BLUE containers healthy, a browser with "Mock mode · no AWS".
5. The evidence-tag legend card and the placeholders line.
6. The question: what is the app, where does it run?  + ponder P1.
7. The answer: FAKE twins stand behind the same PINK doors.
"""

import datetime as dt

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CODE_C, DATA_C, GUESS_C, MONEY_C, NARRATION, QUERY_C, STALE_C, URL_C, aws,
                    container, course_tag, dashed_outline, doc_glyph, evidence_tag, fake_twin, laptop, mark_ok,
                    mono, money_tag, pause_and_ponder, sans, see_chips, serif, stamp, terminal, text_panel)

SAY = NARRATION["S01"]


def empty_lot(width: float = 3.2, height: float = 2.1) -> VGroup:
    """The dashed ORANGE outline where a server was."""
    r = RoundedRectangle(width=width, height=height, corner_radius=0.15, stroke_color=AWS_C, stroke_width=2.5)
    d = DashedVMobject(r, num_dashes=46)
    g = VGroup(d)
    g.rect = r
    return g


def meter(width: float = 3.9) -> VGroup:
    """A GOLD taxi meter: frame, a METER label and two readout slots (filled by updaters)."""
    fr = RoundedRectangle(width=width, height=1.25, corner_radius=0.12, stroke_color=MONEY_C,
                          stroke_width=3).set_fill(S.GREY_DARKER, 1)
    lab = sans("TAXI METER", 20, MONEY_C).next_to(fr.get_top(), DOWN, buff=0.1)
    g = VGroup(fr, lab)
    g.frame = fr
    return g


def browser(url: str, width: float = 5.0, height: float = 1.9) -> VGroup:
    """A GREY browser drawing: title bar with a PINK URL pill, an empty page."""
    fr = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=S.GREY, stroke_width=2.5)
    bar = Line(fr.get_corner(UL) + DOWN * 0.45, fr.get_corner(UR) + DOWN * 0.45, color=S.GREY, stroke_width=2)
    dots = VGroup(*[Circle(radius=0.05, stroke_color=S.GREY, stroke_width=1.5) for _ in range(3)]).arrange(
        RIGHT, buff=0.08).move_to(fr.get_corner(UL) + DOWN * 0.225 + RIGHT * 0.35)
    u = mono(url, 20, URL_C)
    pill = RoundedRectangle(width=u.width + 0.3, height=0.32, corner_radius=0.1, stroke_color=URL_C,
                            stroke_width=1.5).move_to(fr.get_top() + DOWN * 0.225)
    u.move_to(pill)
    g = VGroup(fr, bar, dots, pill, u)
    g.frame, g.url = fr, u
    g.page_c = (bar.get_center() + fr.get_bottom()) / 2
    return g


def fix_title(term: VGroup, title: str) -> VGroup:
    """The kit's terminal title is 18 pt: redraw it at 20 pt (same place)."""
    old = term[2]
    new = sans(title, 20, S.GREY).move_to(old)
    term.submobjects[2] = new
    return term


def fix_laptop(lap: VGroup, label: str) -> VGroup:
    """The kit's laptop label is 18 pt: redraw it at 20 pt."""
    new = sans(label.upper(), 20, S.GREY).move_to(lap.label)
    lap.submobjects[2] = new
    lap.label = new
    return lap


def coin_tag(label: str, size: float = 26) -> VGroup:
    coin = Circle(radius=0.19, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    coin.add(sans("$", 20, S.BG).move_to(coin))
    return VGroup(coin, mono(label, size, MONEY_C)).arrange(RIGHT, buff=0.14)


def twin(box: VGroup, sub: str) -> VGroup:
    """A dashed FAKE twin of a box (same colour), label 20 pt."""
    frame = box[0]
    color = frame.get_stroke_color()
    d = DashedVMobject(frame.copy().set_fill(opacity=0), num_dashes=40).set_stroke(color, 2.5)
    lab = VGroup(sans("FAKE", 20, color), serif(sub, 22, color)).arrange(DOWN, buff=0.08)
    lab.move_to(d)
    return VGroup(d, lab)


class DeadLink(VoiceScene):
    def clear(self, run_time: float = 0.6, keep=()):
        mobs = [m for m in self.mobjects if m not in keep]
        if mobs:
            self.play(*[FadeOut(m) for m in mobs], run_time=run_time)

    def construct(self):
        ct = VGroup(sans("Course version: AC215 L1, 03:34–05:57", 20, S.GREY),
                    sans("(Renting a computer: the VM)", 20, S.GREY)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        ctag = VGroup(RoundedRectangle(width=ct.width + 0.3, height=ct.height + 0.22, corner_radius=0.08,
                                       stroke_color=S.GREY, stroke_width=1.2).move_to(ct), ct)
        ctag.to_corner(UR, buff=0.55)

        # 1 ------------------------------------------------------------ the README promise, the empty lot
        with self.voiceover(SAY[0]) as vo:
            readme = text_panel(["## Call the API",
                                 "",
                                 "| Base URL | https://<SERVICE_URL> |",
                                 "  …",
                                 "The service stays up until",
                                 "Milestone 3 is graded."],
                                size=22, colors={0: S.WHITE, 3: S.GREY, 4: S.GREY, 5: S.GREY},
                                t2c={"https://<SERVICE_URL>": URL_C}, border=S.GREY)
            head = sans("README.md · lines 333–351", 20, S.GREY)
            readme.move_to([-2.9, 0.2, 0])
            head.next_to(readme, UP, buff=0.12).align_to(readme, LEFT)
            tag = evidence_tag("code").next_to(readme, DOWN, buff=0.25).align_to(readme, LEFT)
            self.play(FadeIn(head), FadeIn(readme.bg), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.1) for r in readme.rows], lag_ratio=0.15),
                      run_time=1.4)
            self.play(FadeIn(tag), FadeIn(ctag), run_time=0.5)
            vo.wait_until("and one promise")
            promise = SurroundingRectangle(VGroup(readme.rows[4], readme.rows[5]), color=QUERY_C, buff=0.08,
                                           corner_radius=0.06, stroke_width=2)
            self.play(Create(promise), run_time=0.6)
            vo.wait_until("Follow that address")
            lot = empty_lot().move_to([4.4, -0.4, 0])
            url_src = readme.rows[2]
            url = mono("https://<SERVICE_URL>", 22, URL_C)
            # start exactly over the coloured URL inside the table row
            url.move_to(url_src).align_to(url_src, RIGHT).shift(LEFT * url_src.width * 0.06)
            self.play(Create(lot), run_time=0.8)
            self.play(url.animate.next_to(lot, UP, buff=0.25), run_time=1.3)
            arrow = Arrow(url.get_bottom(), lot.get_top(), buff=0.06, color=URL_C, stroke_width=3,
                          max_tip_length_to_length_ratio=0.5, tip_length=0.15)
            self.play(GrowArrow(arrow), run_time=0.4)
            vo.wait_until("an empty space")
            nothing = serif("nothing here", 26, S.GREY).move_to(lot)
            self.play(FadeIn(nothing), lot.animate.set_opacity(0.55), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ------------------------------------------------------------ just ui-cloud stops; the README says why
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(head, readme, tag, promise)), run_time=0.5)
            term = terminal(["conny@laptop:~/AC215_CareOneX$ just ui-cloud",
                             "",
                             "… export CAREONEX_RETRIEVE_API_KEY first",
                             "  (see docker-compose.cloud.yml)"],
                            title="terminal", size=20, colors={0: S.WHITE, 2: STALE_C, 3: S.GREY})
            fix_title(term, "terminal")
            term.move_to([-2.6, 1.45, 0])
            self.play(FadeIn(term.bar), FadeIn(term[1]), FadeIn(term.body.bg), FadeIn(term[2]), run_time=0.5)
            self.play(AddTextLetterByLetter(term.rows[0], time_per_char=0.03), run_time=1.2)
            # for a viewer new to the tooling: what "just" and a "recipe" are
            jcap = VGroup(mono("just", 20, S.WHITE), serif("the repo's command runner;", 20, S.GREY),
                          serif("ui-cloud is one recipe in its justfile", 20, S.GREY)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.06).next_to([1.65, -2.2, 0], RIGHT, buff=0)
            self.play(FadeIn(jcap), run_time=0.4)
            vo.wait_until("It stops before")
            self.play(FadeIn(term.rows[2]), FadeIn(term.rows[3]), run_time=0.6)
            st = stamp("stopped", STALE_C, size=28).next_to(term.body.bg, DOWN, buff=0.05).align_to(term.body.bg, RIGHT)
            self.play(FadeIn(st, scale=1.6), run_time=0.4)
            vo.wait_until("And even with the key")
            qhead = sans("README.md · lines 186–188", 20, S.GREY)
            q = VGroup(serif("“…the team deletes it after Milestone 3", 26),
                       serif("is graded, to stop its hourly cost …", 26),
                       serif("and from then on they fail to connect.”", 26)).arrange(DOWN, buff=0.1,
                                                                                     aligned_edge=LEFT)
            qbg = RoundedRectangle(width=q.width + 0.5, height=q.height + 0.45, corner_radius=0.12,
                                   stroke_color=S.GREY, stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
            qbg.move_to([-2.6, -1.75, 0])
            q.move_to(qbg)
            qhead.next_to(qbg, UP, buff=0.1).align_to(qbg, LEFT)
            qtag = evidence_tag("code").next_to(qbg, DOWN, buff=0.18).align_to(qbg, LEFT)
            self.play(FadeIn(qbg), FadeIn(qhead), FadeIn(q, shift=UP * 0.1), FadeIn(qtag), run_time=0.8)
            vo.wait_until("fail to connect")
            ul = Line(q[2].get_left(), q[2].get_right(), color=STALE_C, stroke_width=3).next_to(q[2], DOWN, buff=0.04)
            self.play(Create(ul), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ------------------------------------------------------------ rented by the hour: the taxi meter
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(term, st, qbg, q, qhead, qtag, ul, jcap)), FadeOut(arrow), FadeOut(url),
                      FadeOut(nothing), run_time=0.5)
            big = serif("the cloud = someone else's computer, rented by the hour", 30).move_to([0, 1.75, 0])
            self.play(lot.animate.set_opacity(1).move_to([-2.2, -0.3, 0]), FadeIn(big, shift=DOWN * 0.1),
                      run_time=0.9)
            vo.wait_until("We rented one")
            box = container("retrieve", None, width=2.6, name_size=28).move_to(lot)
            m = meter().move_to([2.9, -0.3, 0])
            days = ValueTracker(0)
            start = dt.date(2026, 11, 11)

            def readout():
                d = int(round(days.get_value()))
                date = (start + dt.timedelta(days=d)).strftime("%m-%d")
                return VGroup(mono(date, 28, S.WHITE), mono(f"≈ ${6 * d}", 28, MONEY_C)).arrange(
                    RIGHT, buff=0.5).move_to(m.frame.get_center() + DOWN * 0.18)

            ro = always_redraw(readout)
            self.play(FadeIn(box, scale=0.9), FadeIn(m), FadeIn(ro), run_time=0.7)
            wire = DashedLine(lot.get_right(), m.frame.get_left(), color=MONEY_C, stroke_width=2, dash_length=0.08)
            self.play(Create(wire), run_time=0.3)
            rate = coin_tag("≈ $6 / day", 26).next_to(m, DOWN, buff=0.35)
            ntag = evidence_tag("notes", "deploy/retrieve/README.md").next_to(rate, DOWN, buff=0.2)
            self.play(days.animate.set_value(15), run_time=max(1.5, vo.until("Then we gave it back") - 0.3),
                      rate_func=linear)
            self.play(FadeIn(rate), FadeIn(ntag), run_time=0.3)
            vo.wait_until("Then we gave it back")
            dead = stamp("deleted 11-26", STALE_C, size=28).move_to(lot)
            self.play(FadeOut(box, scale=0.8), run_time=0.6)
            self.play(FadeIn(dead, scale=1.6), m.frame.animate.set_stroke(S.GREY), run_time=0.5)
            ro.clear_updaters()
            vo.wait_until("so the link goes nowhere")
            nowhere = mono("https://<SERVICE_URL>", 22, URL_C).next_to(lot, DOWN, buff=0.3)
            cross = Line(nowhere.get_left(), nowhere.get_right(), color=STALE_C, stroke_width=4)
            self.play(FadeIn(nowhere), run_time=0.4)
            self.play(Create(cross), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ------------------------------------------------------------ split screen: just demo on a laptop
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(big, m, ro, wire, rate, ntag, nowhere, cross)), FadeOut(ctag), run_time=0.5)
            dead_side = VGroup(lot, dead)
            self.play(dead_side.animate.scale(0.85).move_to([-4.0, 0.3, 0]), run_time=0.7)
            divider = DashedLine([-1.2, 3.3, 0], [-1.2, -2.7, 0], color=S.GREY_DARK, stroke_width=2)
            self.play(Create(divider), run_time=0.4)
            t2 = terminal(["$ git clone …", "$ just demo"], title="a laptop with no AWS", size=22, width=5.2)
            fix_title(t2, "a laptop with no AWS")
            t2.move_to([2.7, 2.6, 0])
            self.play(FadeIn(t2.bar), FadeIn(t2[1]), FadeIn(t2[2]), FadeIn(t2.body.bg), FadeIn(t2.rows[0]),
                      run_time=0.6)
            vo.wait_until("type just demo")
            self.play(AddTextLetterByLetter(t2.rows[1], time_per_char=0.05), run_time=0.6)
            ret = container("retrieve", None, width=2.4, name_size=26).move_to([1.35, 0.85, 0])
            web = container("web", None, width=2.4, name_size=26).move_to([4.1, 0.85, 0])
            # boxes "fill" bottom-up while they build
            fills = VGroup()
            for b in (ret, web):
                f = Rectangle(width=b.frame.width - 0.1, height=0.01, stroke_width=0).set_fill(CODE_C, 0.35)
                f.move_to(b.frame.get_bottom() + UP * 0.06)
                fills.add(f)
            self.play(FadeIn(ret), FadeIn(web), run_time=0.5)
            self.play(*[f.animate.stretch_to_fit_height(b.frame.height - 0.12).move_to(b.frame)
                        for f, b in zip(fills, (ret, web))], run_time=1.2)
            vo.wait_until("report healthy")
            oks = VGroup()
            for b in (ret, web):
                ok = VGroup(mark_ok(0.26), sans("healthy", 20, DATA_C)).arrange(RIGHT, buff=0.1)
                ok.next_to(b, DOWN, buff=0.12)
                oks.add(ok)
            self.play(FadeIn(oks, shift=UP * 0.1), fills.animate.set_fill(opacity=0.12), run_time=0.6)
            vo.wait_until("a browser page opens")
            br = browser("localhost:8765", width=5.2, height=1.85).move_to([2.75, -1.35, 0])
            pc = (br[1].get_center() + br.frame.get_bottom()) / 2
            page = serif("voice agent · press to talk", 22, S.GREY).move_to(pc + UP * 0.28)
            self.play(Create(br.frame), FadeIn(VGroup(*br[1:])), run_time=0.7)
            self.play(FadeIn(page), run_time=0.4)
            vo.wait_until("Mock mode")
            badge_t = sans("Mock mode · no AWS", 22, QUERY_C)
            badge = VGroup(RoundedRectangle(width=badge_t.width + 0.3, height=badge_t.height + 0.2,
                                            corner_radius=0.1, stroke_color=QUERY_C, stroke_width=2
                                            ).set_fill(QUERY_C, 0.12), badge_t)
            badge_t.move_to(badge[0])
            badge.move_to(pc + DOWN * 0.32)
            self.play(FadeIn(badge, scale=1.3), run_time=0.5)
            ctag2 = evidence_tag("code", "src/web/index.html").next_to(br, DOWN, buff=0.2).align_to(br, LEFT)
            self.play(FadeIn(ctag2), run_time=0.4)
            vo.wait_until("The first run")
            inf = evidence_tag("inferred", "a few minutes the first time, seconds after").to_corner(DL, buff=0.55)
            self.play(FadeIn(inf), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        laptop_side = VGroup(t2, ret, web, fills, oks, br, page, badge)

        # 5 ------------------------------------------------------------ legend card: the evidence tags
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(dead_side, divider, laptop_side, ctag2, inf)), run_time=0.6)
            ttl = serif("Every claim carries a label", 36).to_edge(UP, buff=0.55)
            rows = [("code", "we read it in the repository"),
                    ("notes", "the team wrote it down"),
                    ("measured", "we counted or ran it ourselves"),
                    ("inferred", "our own guess, with a reason"),
                    ("live", "a real output, ids masked (with its date)")]
            legend = VGroup()
            for kind, gloss in rows:
                legend.add(VGroup(evidence_tag(kind, size=22), serif(gloss, 26, S.WHITE)))
            tagw = max(r[0].width for r in legend)
            for i, r in enumerate(legend):
                r[0].move_to([-4.2 + r[0].width / 2 - tagw / 2, 1.75 - i * 0.68, 0])
                r[1].next_to([-4.2 + tagw / 2, r[0].get_y(), 0], RIGHT, buff=0.4)
            self.play(FadeIn(ttl), run_time=0.5)
            anchors = ["Read in code", "team notes", "measured", "inferred for", "captured live"]
            for r, a in zip(legend, anchors):
                vo.wait_until(a)
                self.play(FadeIn(r, shift=RIGHT * 0.15), run_time=0.45)
            vo.wait_until("The repository is public")
            pub = serif("This repository is public: these stay placeholders", 26, S.GREY)
            phs = VGroup(*[mono(p, 24, URL_C if p == "<SERVICE_URL>" else S.WHITE)
                           for p in ("<SERVICE_URL>", "<KB_ID>", "<TEAM_ACCOUNT_ID>")]).arrange(RIGHT, buff=0.7)
            foot = VGroup(pub, phs).arrange(DOWN, buff=0.22).move_to([0, -2.45, 0])
            self.play(FadeIn(pub), run_time=0.4)
            self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.1) for p in phs], lag_ratio=0.3), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ------------------------------------------------------------ the question
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(ttl, legend, foot)), run_time=0.5)
            dead_side.scale(0.9).move_to([-3.5, -0.2, 0])
            cloud_lab = sans("THE CLOUD (M3)", 20, AWS_C).next_to(dead_side, UP, buff=0.25)
            lap = fix_laptop(laptop(width=5.0, height=2.6, label="a laptop, today"), "a laptop, today").move_to([3.0, 0.0, 0])
            r2 = container("retrieve", None, width=2.1, name_size=24).move_to(lap.screen.get_center() + LEFT * 1.2)
            w2 = container("web", None, width=2.1, name_size=24).move_to(lap.screen.get_center() + RIGHT * 1.2)
            ok2 = VGroup(*[mark_ok(0.24).next_to(b, DOWN, buff=0.15) for b in (r2, w2)])
            self.play(FadeIn(dead_side), FadeIn(cloud_lab), FadeIn(lap), FadeIn(r2), FadeIn(w2), FadeIn(ok2),
                      run_time=0.8)
            vo.wait_until("What exactly is the app")
            qq = VGroup(serif("So what, exactly, is “the app”,", 36, QUERY_C),
                        serif("and where does it run?", 36, QUERY_C)).arrange(DOWN, buff=0.12).to_edge(UP, buff=0.5)
            self.play(AddTextLetterByLetter(qq[0], time_per_char=0.035), run_time=1.0)
            self.play(AddTextLetterByLetter(qq[1], time_per_char=0.035), run_time=0.8)
            vo.wait_until("we draw the map")
            chips = see_chips("E8", "E6", "E12").to_corner(DR, buff=0.55)
            self.play(FadeIn(chips), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        card = pause_and_ponder(self, "just demo works with no AWS account.\nSo what did it replace?", seconds=8)
        self.play(FadeOut(card), FadeOut(VGroup(dead_side, cloud_lab, qq, chips)), run_time=0.6)

        # 7 ------------------------------------------------------------ the answer: FAKE twins behind the same doors
        with self.voiceover(SAY[6]) as vo:
            g_lap = VGroup(lap, r2, w2, ok2)
            big_lap = fix_laptop(laptop(width=8.4, height=4.4, label="a laptop, today"), "a laptop, today").move_to([-1.75, 0.35, 0])
            web_b = container("web", "the page + voice agent", width=3.3, name_size=26, sub_size=20)
            ret_b = container("retrieve", "the search service", width=3.3, name_size=26, sub_size=20)
            web_b.move_to(big_lap.screen.get_center() + LEFT * 2.3 + UP * 1.0)
            ret_b.move_to(big_lap.screen.get_center() + LEFT * 2.3 + DOWN * 1.0)
            doors = VGroup()
            for b in (web_b, ret_b):
                d = RoundedRectangle(width=0.18, height=0.62, corner_radius=0.05, stroke_color=URL_C,
                                     stroke_width=2.5).set_fill(URL_C, 0.5)
                d.next_to(b, RIGHT, buff=0.0)
                doors.add(d)
            self.play(ReplacementTransform(g_lap, VGroup(big_lap, web_b, ret_b)), run_time=0.9)
            self.play(FadeIn(doors), run_time=0.4)
            nova = aws("bedrock", "Nova 2.5 Sonic", "the voice model", width=3.3, name_size=22, sub_size=20)
            kb = aws("bedrock", "Knowledge Base", "search over our library", width=3.4, name_size=22, sub_size=20)
            nova.move_to([4.85, web_b.get_y(), 0])
            kb.move_to([4.85, ret_b.get_y(), 0])
            a1 = Arrow(doors[0].get_right(), nova.get_left(), buff=0.08, color=URL_C, stroke_width=3, tip_length=0.15)
            a2 = Arrow(doors[1].get_right(), kb.get_left(), buff=0.08, color=URL_C, stroke_width=3, tip_length=0.15)
            self.play(FadeIn(nova), FadeIn(kb), GrowArrow(a1), GrowArrow(a2), run_time=0.8)
            vo.wait_until("A scripted caller")
            tw_n = twin(nova, "scripted caller")
            tw_k = twin(kb, "14 bundled passages")
            tw_n.move_to(big_lap.screen.get_center() + RIGHT * 1.85 + UP * 1.0)
            tw_k.move_to(big_lap.screen.get_center() + RIGHT * 1.85 + DOWN * 1.0)
            self.play(FadeOut(a1), FadeOut(a2), nova.animate.set_opacity(0.2), kb.animate.set_opacity(0.2),
                      run_time=0.6)
            b1 = Arrow(doors[0].get_right(), tw_n.get_left(), buff=0.08, color=URL_C, stroke_width=3, tip_length=0.15)
            b2 = Arrow(doors[1].get_right(), tw_k.get_left(), buff=0.08, color=URL_C, stroke_width=3, tip_length=0.15)
            self.play(FadeIn(tw_n, shift=LEFT * 0.3), GrowArrow(b1), run_time=0.7)
            vo.wait_until("fourteen bundled passages")
            self.play(FadeIn(tw_k, shift=LEFT * 0.3), GrowArrow(b2), run_time=0.7)
            vo.wait_until("behind the same doors")
            self.play(Indicate(doors, color=URL_C, scale_factor=1.3), run_time=0.8)
            vo.wait_until("The page and the two containers")
            real = VGroup(SurroundingRectangle(web_b, color=S.WHITE, buff=0.08, corner_radius=0.16, stroke_width=2),
                          SurroundingRectangle(ret_b, color=S.WHITE, buff=0.08, corner_radius=0.16, stroke_width=2))
            rl = serif("solid = real   ·   dashed = FAKE", 26, S.WHITE).next_to(big_lap.label, DOWN, buff=0.3)
            self.play(Create(real), FadeIn(rl), run_time=0.6)
            badge_t = sans("Mock mode · no AWS", 22, QUERY_C)
            badge = VGroup(RoundedRectangle(width=badge_t.width + 0.3, height=badge_t.height + 0.2,
                                            corner_radius=0.1, stroke_color=QUERY_C, stroke_width=2
                                            ).set_fill(QUERY_C, 0.12), badge_t)
            badge_t.move_to(badge[0])
            badge.next_to(big_lap.screen, UP, buff=0.15)
            self.play(FadeIn(badge), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(*self.mobjects), run_time=0.8)
