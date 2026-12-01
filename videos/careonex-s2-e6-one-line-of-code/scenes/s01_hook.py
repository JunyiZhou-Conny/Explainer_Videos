"""S01 · One file, one command (the hook).

0  Ribbon at the bottom, cursor 11-22. A terminal types `docker compose up`; nine BLUE cards light (no profiles:).
1  Two laptops: grader (no AWS sign-in) -> seven cards flash RED "credential error"; signed-in teammate -> GOLD coins
   drop on ORANGE S3 / Bedrock ingestion / Nova Sonic. Caption: credentials only from ~/.aws. RED stamp 11-22.
2  Cursor -> 11-23, Conny's lane blinks 3fa3d40: seven cards go dark on both, coins and errors vanish; today's header
   comment types in; MEASURED "2 services".
3  Chip "E1 told you why; here is who changed it": two `docker compose ps` pairs, 0.0.0.0 -> 127.0.0.1, web gains
   (healthy); then-vs-now strip.
4  The question card, then the Part 1 tracker drawn hop by hop, and the two part chips.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONNY_C, CONT_C, ERR_C, MONEY_C, NARRATION, PORT_C, QUESTION_C, SERVICES, TRACK_P1,
                    chip, coin, evidence_tag, mono, ribbon, sans, serif, stamp, terminal, text_panel)

SAY = NARRATION["S01"]
# the old (pre-3fa3d40) service list, in the script's order
OLD_NINE = ["data", "ingest", "extract", "chunk", "validate", "kb-sync", "retrieve", "web", "voice"]
AWS_FAILERS = ["data", "ingest", "extract", "chunk", "validate", "kb-sync", "voice"]


def card(name: str, size: float = 22, width: float = 1.55) -> VGroup:
    """A small BLUE service card (lit)."""
    t = mono(name, size, S.WHITE)
    r = RoundedRectangle(width=width, height=0.48, corner_radius=0.1, stroke_color=CONT_C,
                         stroke_width=2.5).set_fill(CONT_C, 0.25)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    g.name = name
    return g


def card_grid(size: float = 22, width: float = 1.55, buff: float = 0.18) -> VGroup:
    cards = [card(n, size, width) for n in OLD_NINE]
    g = VGroup(*cards).arrange_in_grid(rows=3, cols=3, buff=(buff, buff))
    g.cards = {c.name: c for c in cards}
    return g


def screen(label: str, width: float = 5.7, height: float = 2.9) -> VGroup:
    """A GREY laptop with its label ABOVE the screen at 20 pt."""
    scr = RoundedRectangle(width=width, height=height, corner_radius=0.15, stroke_color=S.GREY, stroke_width=2.5)
    base = Polygon(scr.get_corner(DL) + DOWN * 0.06 + LEFT * 0.25, scr.get_corner(DR) + DOWN * 0.06 + RIGHT * 0.25,
                   scr.get_corner(DR) + DOWN * 0.26 + RIGHT * 0.4, scr.get_corner(DL) + DOWN * 0.26 + LEFT * 0.4,
                   stroke_color=S.GREY, stroke_width=2.5)
    lab = sans(label, 22, S.GREY).next_to(scr, UP, buff=0.12)
    g = VGroup(scr, base, lab)
    g.screen, g.label = scr, lab
    return g


def ps_row(name: str, health: str, port: str, port_color: str = S.WHITE, size: float = 22) -> VGroup:
    """One simplified `docker compose ps` row in three fixed columns."""
    n = mono(name, size, S.WHITE)
    h = mono(health if health else "(healthy)", size, OK_GREEN)
    if not health:
        h.set_opacity(0)
    p = mono(port, size, port_color)
    n.move_to(ORIGIN, aligned_edge=LEFT)
    h.move_to([1.55, 0, 0], aligned_edge=LEFT)
    p.move_to([3.25, 0, 0], aligned_edge=LEFT)
    g = VGroup(n, h, p)
    g.name_t, g.health, g.port = n, h, p
    return g


OK_GREEN = S.GREEN


def dollar(radius: float = 0.18) -> VGroup:
    """A GOLD coin with a 20 pt "$" (the common coin's glyph is 16 pt)."""
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.4)
    return VGroup(c, sans("$", 20, S.BG).move_to(c))


class OneCommand(VoiceScene):
    def construct(self):
        rib = ribbon(y=-3.15, size=20, cursor="11-22")

        # 0 ------------------------------------------------------------ the command that started nine
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(rib), run_time=0.8)
            term = terminal(["$ "], title="grader's terminal · 11-22", size=26, width=5.6)
            term.move_to([-3.4, 1.3, 0])
            term.submobjects[2] = sans("grader's terminal · 11-22", 20, S.GREY).move_to(term.bar)
            self.play(FadeIn(term), run_time=0.6)
            vo.wait_until("docker compose up")
            cmd = mono("docker compose up", 26, S.WHITE).next_to(term.rows[0], RIGHT, buff=0.22)
            self.play(AddTextLetterByLetter(cmd), run_time=1.0)
            grid = card_grid(size=22, width=1.6).move_to([3.4, 1.0, 0])
            for c in grid:
                c.frame.set_fill(opacity=0.03).set_stroke(opacity=0.35)
                c.label.set_opacity(0.35)
            frame_lbl = sans("compose file before 11-23: no profiles:", 20, S.GREY)
            frame_lbl.next_to(grid, UP, buff=0.25)
            tag = evidence_tag("code", "compose file at 3fa3d40^")
            tag.next_to(term, DOWN, buff=0.35).align_to(term, LEFT)
            self.play(FadeIn(grid), FadeIn(frame_lbl), run_time=0.6)
            vo.wait_until("Until the next day")
            pulse = Dot(term.get_right(), color=CONT_C, radius=0.08)
            self.play(pulse.animate.move_to(grid.get_left()), run_time=0.5)
            self.remove(pulse)
            self.play(LaggedStart(*[AnimationGroup(c.frame.animate.set_fill(CONT_C, 0.3).set_stroke(opacity=1),
                                                   c.label.animate.set_opacity(1)) for c in grid],
                                  lag_ratio=0.18), run_time=1.8)
            nine = sans("9 services started", 26, CONT_C).next_to(grid, DOWN, buff=0.3)
            self.play(FadeIn(nine), FadeIn(tag), run_time=0.6)
        self.play(FadeOut(VGroup(term, cmd, grid, frame_lbl, tag, nine)), run_time=0.6)

        # 1 ------------------------------------------------------------ whose laptop?
        with self.voiceover(SAY[1]) as vo:
            lap_l = screen("GRADER · NO AWS SIGN-IN").move_to([-3.35, 0.95, 0])
            lap_r = screen("SIGNED-IN TEAMMATE").move_to([3.35, 0.95, 0])
            grid_l = card_grid(size=20, width=1.62, buff=0.12).move_to(lap_l.screen).shift(UP * 0.55)
            grid_r = card_grid(size=20, width=1.62, buff=0.12).move_to(lap_r.screen).shift(UP * 0.55)
            self.play(FadeIn(lap_l), FadeIn(lap_r), FadeIn(grid_l), FadeIn(grid_r), run_time=0.8)
            cap = serif("AWS credentials come only from the laptop's ~/.aws · nothing is baked into images", 24,
                        S.WHITE)
            cap_tag = evidence_tag("code", "docker-compose.yml:7-9")
            capg = VGroup(cap, cap_tag).arrange(DOWN, buff=0.12).move_to([0, -1.55, 0])
            vo.wait_until("because our containers")
            self.play(FadeIn(capg, shift=UP * 0.1), run_time=0.7)
            # grader: seven red flashes, one after another
            vo.wait_until("On a grader's laptop")
            reds = []
            for n in AWS_FAILERS:
                c = grid_l.cards[n]
                reds.append(AnimationGroup(c.frame.animate.set_stroke(ERR_C).set_fill(ERR_C, 0.35)))
            self.play(LaggedStart(*reds, lag_ratio=0.35), run_time=2.4)
            err = sans("credential error × 7", 22, ERR_C).next_to(grid_l, DOWN, buff=0.15)
            nobill = serif("no bill", 22, S.GREY).next_to(err, RIGHT, buff=0.3)
            self.play(FadeIn(err), FadeIn(nobill), run_time=0.5)
            # teammate: coins on ORANGE boxes
            vo.wait_until("On a signed-in teammate's")
            boxes = VGroup(*[chip(t, AWS_C, size=20, mono_font=False, fill=0.15)
                             for t in ("S3", "Bedrock ingestion", "Nova Sonic")]).arrange(RIGHT, buff=0.15)
            boxes.next_to(grid_r, DOWN, buff=0.4)
            if boxes.width > lap_r.screen.width - 0.3:
                boxes.scale_to_fit_width(lap_r.screen.width - 0.3)
            self.play(FadeIn(boxes), run_time=0.5)
            for n in ("data", "ingest", "extract", "chunk", "validate", "kb-sync", "voice"):
                grid_r.cards[n].frame.set_stroke(AWS_C)
            coins = VGroup()
            vo.wait_until("The pipeline fills a bucket")
            for i, b in enumerate(boxes[:2]):
                c = dollar().move_to(b.get_corner(UR) + UP * 1.2)
                coins.add(c)
                self.play(c.animate.move_to(b.get_corner(UR) + UP * 0.02 + LEFT * 0.02), run_time=0.5,
                          rate_func=rush_into)
            vo.wait_until("and the voice smoke test")
            c = dollar().move_to(boxes[2].get_corner(UR) + UP * 1.2)
            coins.add(c)
            self.play(Indicate(grid_r.cards["voice"], color=AWS_C), run_time=0.6)
            self.play(c.animate.move_to(boxes[2].get_corner(UR) + UP * 0.02 + LEFT * 0.02), run_time=0.5,
                      rate_func=rush_into)
            st = stamp("11-22", ERR_C, size=26).move_to([0, 3.0, 0])
            self.play(FadeIn(st, scale=1.4), run_time=0.4)

        # 2 ------------------------------------------------------------ 11-23: one file changed
        with self.voiceover(SAY[2]) as vo:
            self.play(rib.cursor.animate.move_to(rib.cursor_at("11-23")), FadeOut(st), run_time=1.0)
            blink = rib.blink("Conny", "11-23", "3fa3d40")
            self.play(FadeIn(blink, scale=1.3), run_time=0.5)
            self.play(Flash(blink[0], color=CONNY_C), run_time=0.5)
            vo.wait_until("Today the same command")
            dark = []
            for g in (grid_l, grid_r):
                for n in AWS_FAILERS:
                    c = g.cards[n]
                    dark.append(c.frame.animate.set_stroke(S.GREY_DARK, opacity=1).set_fill(S.GREY_DARKER, 0.2))
                    dark.append(c.label.animate.set_opacity(0.3))
            self.play(*dark, FadeOut(coins), FadeOut(err), FadeOut(nobill),
                      boxes.animate.set_opacity(0.3), run_time=1.0)
            self.play(*[Indicate(g.cards[n], color=CONT_C, scale_factor=1.12) for g in (grid_l, grid_r)
                        for n in ("retrieve", "web")], run_time=0.8)
            header = text_panel(["# The app is the default: `docker compose up` …",
                                 "# starts retrieve + web and nothing else."], size=22, color=S.GREY,
                                border=CONNY_C)
            htag = VGroup(sans("docker-compose.yml:1 · today", 20, S.GREY),
                          evidence_tag("measured", "2 services")).arrange(RIGHT, buff=0.3)
            hg = VGroup(header, htag).arrange(DOWN, buff=0.12).move_to(capg)
            self.play(FadeOut(capg), run_time=0.4)
            self.play(FadeIn(header.bg), AddTextLetterByLetter(header.rows[0]), run_time=1.4)
            self.play(AddTextLetterByLetter(header.rows[1]), run_time=1.0)
            self.play(FadeIn(htag), run_time=0.4)
            vo.wait_until("neither of them calls AWS")
            calm = VGroup(*[sans("no AWS call yet", 20, S.GREEN).next_to(g, DOWN, buff=0.15)
                            for g in (grid_l, grid_r)])
            self.play(FadeIn(calm), run_time=0.5)
        self.play(FadeOut(VGroup(lap_l, lap_r, grid_l, grid_r, boxes, hg, calm)), run_time=0.6)

        # 3 ------------------------------------------------------------ the other near-miss, briefly
        with self.voiceover(SAY[3]) as vo:
            note = chip("E1 told you why; here is who changed it", S.GREY, size=22, mono_font=False, fill=0.1)
            note.move_to([0, 3.15, 0])
            m2_head = sans("M2 · 2026-10-20 (captured) · docker compose ps", 20, S.GREY)
            m2 = VGroup(ps_row("retrieve", "(healthy)", "0.0.0.0:8080->8080/tcp", ERR_C),
                        ps_row("web", None, "127.0.0.1:8765->8765/tcp", PORT_C)).arrange(DOWN, buff=0.14,
                                                                                         aligned_edge=LEFT)
            m2_tag = evidence_tag("notes")
            top = VGroup(VGroup(m2_head, m2_tag).arrange(RIGHT, buff=0.3), m2).arrange(DOWN, buff=0.15,
                                                                                    aligned_edge=LEFT)
            top.move_to([-0.3, 1.75, 0])
            self.play(FadeIn(note), FadeIn(top), run_time=0.8)
            m4_head = sans("M4 · today", 20, S.GREY)
            m4 = m2.copy()
            m4_lab = stamp("illustration", S.GREY, size=20, angle=0.08)
            bot = VGroup(VGroup(m4_head, m4_lab).arrange(RIGHT, buff=0.3), m4).arrange(DOWN, buff=0.15,
                                                                                    aligned_edge=LEFT)
            bot.move_to([-0.3, -0.05, 0]).align_to(top, LEFT)
            self.play(TransformFromCopy(m2, m4), FadeIn(m4_head), FadeIn(m4_lab), run_time=0.9)
            vo.wait_until("you locked retrieve's door")
            new_port = mono("127.0.0.1:8080->8080/tcp", 22, PORT_C).move_to(m4[0].port, aligned_edge=LEFT)
            self.play(Transform(m4[0].port, new_port), run_time=1.0)
            b2 = rib.blink("Conny", "11-23", "49d9253").shift(UP * 0.0)
            # the second blink sits on the same day: put its label one row higher
            b2[1].next_to(blink[1], UP, buff=0.06)
            self.play(FadeIn(b2[1]), Flash(blink[0], color=CONNY_C), run_time=0.6)
            vo.wait_until("and gave web a health check")
            self.play(m4[1].health.animate.set_opacity(1), Indicate(m4[1].health, color=S.GREEN), run_time=0.9)
            vo.wait_until("Episode one")
            old = mono('"8080:8080"', 24, ERR_C)
            new = mono('"127.0.0.1:8080:8080"', 24, PORT_C)
            arr = Arrow(LEFT, RIGHT, color=S.GREY, stroke_width=3, buff=0)
            strip = VGroup(sans("season 1", 20, S.GREY), old, arr, new, sans("today", 20, S.GREY)).arrange(
                RIGHT, buff=0.25)
            box = SurroundingRectangle(strip, color=ERR_C, buff=0.15, corner_radius=0.1, stroke_width=2)
            sg = VGroup(box, strip).move_to([0, -1.75, 0])
            self.play(FadeIn(box), FadeIn(strip[:2]), run_time=0.5)
            self.play(GrowArrow(arr), FadeIn(strip[3:], shift=RIGHT * 0.2), run_time=0.7)
        self.play(FadeOut(VGroup(note, top, bot, sg, b2[1])), FadeOut(rib), FadeOut(blink), run_time=0.6)

        # 4 ------------------------------------------------------------ the question and the route
        with self.voiceover(SAY[4]) as vo:
            q = VGroup(serif("Same code. Same Dockerfiles. One file changed.", 30),
                       serif("Why did  docker compose up  stop failing for graders", 30),
                       serif("and spending for us?", 30)).arrange(DOWN, buff=0.14)
            qbg = RoundedRectangle(width=q.width + 0.6, height=q.height + 0.5, corner_radius=0.15,
                                   stroke_color=QUESTION_C, stroke_width=3).set_fill(S.BG, 0.96)
            qcard = VGroup(qbg, q.move_to(qbg)).move_to([0, 0.6, 0])
            self.play(FadeIn(qcard, scale=0.95), run_time=0.8)
            vo.wait_until("we will follow one line")
            self.play(qcard.animate.scale(0.75).move_to([0, 1.55, 0]), run_time=0.7)
            # the tracker, drawn hop by hop
            chips = [chip(s, S.GREY_DARK, size=20, fill=0.06) for s in TRACK_P1]
            row = VGroup(*chips).arrange(RIGHT, buff=0.26)
            if row.width > 12.8:
                row.scale_to_fit_width(12.8)
            row.move_to([0, -0.4, 0])
            hops = [Line(a.get_right() + RIGHT * 0.02, b.get_left() + LEFT * 0.02, color=S.GREY, stroke_width=2.5)
                    for a, b in zip(chips, chips[1:])]
            for c in chips:
                c.bg.set_stroke(PORT_C).set_fill(PORT_C, 0.3)
            self.play(FadeIn(chips[0]), run_time=0.4)
            anchors = [None, "into a layer", "an image", "a container", "a network", "and a door", "and a door",
                       "By the end"]
            for i in range(1, len(chips)):
                if anchors[i]:
                    vo.wait_until(anchors[i])
                self.play(Create(hops[i - 1]), FadeIn(chips[i], shift=RIGHT * 0.1),
                          chips[i - 1].bg.animate.set_stroke(S.GREY).set_fill(S.GREY, 0.18), run_time=0.35)
            p1 = chip("Part 1 · from a file to a box", S.GREY, size=22, mono_font=False, fill=0.1)
            p2 = chip("Part 2 · from boxes to one command (M4)", S.GREY, size=22, mono_font=False, fill=0.1)
            parts = VGroup(p1, p2).arrange(RIGHT, buff=0.4).move_to([0, -1.6, 0])
            self.play(FadeIn(p1), FadeIn(p2), run_time=0.5)
            promises = VGroup(*[serif(t, 24, S.GREY) for t in
                                ("what a container really is", "what our nine services are",
                                 "which two start, and why", "the sixteen seconds after  just up")])
            promises.arrange_in_grid(rows=2, cols=2, buff=(0.6, 0.12)).move_to([0, -2.65, 0])
            for p, a in zip(promises, ("By the end", "what our nine services", "which two start",
                                       "and what happens in the sixteen")):
                vo.wait_until(a)
                self.play(FadeIn(p, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Most of what")
            built = serif("you built it", 24, CONNY_C).next_to(p2, DOWN, buff=0.1)
            self.play(p2.bg.animate.set_stroke(CONNY_C).set_fill(CONNY_C, 0.2), FadeIn(built),
                      promises.animate.shift(DOWN * 0.25), run_time=0.8)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(VGroup(qcard, row, *hops, parts, promises, built)), run_time=0.8)
