"""S04 · Loopback vs every interface (V-E1b TwoWalls, V-E1c CafeFence).

1. One machine, two walls: inner wall loopback 127.0.0.1 (= localhost), outer wall Wi-Fi card <LAN_IP>.
2. listen 127.0.0.1 -> door in the inner wall only; listen 0.0.0.0 -> the same door in every wall.
3. Nest: the retrieve container gets its own network room (own walls, same kernel, see E6); uvicorn
   listens on 0.0.0.0 inside it; the porter arrives at the container's card (INFERRED).
4. Trip A hops 1-2: curl -> laptop door 8080 (connection A) -> porter -> container door 8080 (connection B).
5. The publish rule "127.0.0.1:8080:8080" split in three (MEASURED rendered config).
6. M2 café: "8080:8080" = all interfaces; door in the Wi-Fi wall; the stranger's lookups cost Bedrock money.
7. 49d9253 (11-23, Conny): residents-only sign; the stranger bounces "connection refused".
8. web's door 8765 had the sign from day one (804cb13, 10-19, Nadir).
PONDER 1, then the answer.
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (AWS_C_, COMPOSE_COMMENT, CONTAINER_C, COST_C, DIFF_49D9253, DOOR_C, ENVELOPE_C, ERR_C,
                    LAPTOP_C, NARRATION, OK_C_, QUESTION_C, aws, chip, course, envelope_glyph,
                    inferred, milestone, mono, person_glyph, residents_sign, sans, see, serif, source_tag,
                    WHO_C, tag_box)

SAY = NARRATION["S04"]

Y = 0.2                      # the horizontal line every door sits on
X_WIFI, X_LO = -5.0, -3.3    # laptop walls (left edges)
X_CCARD, X_CLO = -1.6, 0.0   # container walls (left edges)
BAND_Y = -2.6                # centre of the text band under the picture


def wall(x0, x1, y0, y1, color, width=4, dashed=False):
    r = RoundedRectangle(width=x1 - x0, height=y1 - y0, corner_radius=0.18, stroke_color=color,
                         stroke_width=width).set_fill(color, 0.0)
    r.move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    if dashed:
        r = DashedVMobject(r, num_dashes=70)
    return r


def wall_door(x, label="8080", num_side=RIGHT, height=0.62, y=Y):
    """A PINK door centred on a vertical wall at x; its number sits beside it (top-aligned)."""
    r = RoundedRectangle(width=0.36, height=height, corner_radius=0.05, stroke_color=DOOR_C,
                         stroke_width=3).set_fill(DOOR_C, 0.35).move_to([x, y, 0])
    num = mono(label, 20, DOOR_C).next_to(r, num_side, buff=0.06).align_to(r, UP)
    g = VGroup(r, num)
    g.rect, g.num = r, num
    return g


def ghost_gap(x, y=Y, height=0.62):
    """A RED dashed outline where a door is NOT (a blank stretch of wall)."""
    r = RoundedRectangle(width=0.36, height=height, corner_radius=0.05, stroke_color=ERR_C, stroke_width=2)
    return DashedVMobject(r.move_to([x, y, 0]), num_dashes=14)


def porter(scale=0.7):
    p = person_glyph(S.GREY, scale)
    return VGroup(p, sans("porter", 20, S.GREY).next_to(p, DOWN, buff=0.05))


def coin(size=0.3):
    c = Circle(radius=size / 2, stroke_color=COST_C, stroke_width=2).set_fill(COST_C, 0.85)
    return VGroup(c, sans("$", 20, S.BG).move_to(c))


def quote_panel(header, prose, code=(), colors=None):
    """A code-ish panel that stays >= 20 pt: mono header, the comment as serif prose, mono code lines."""
    colors = colors or {}
    rows = [mono(header, 20, S.GREY)]
    rows += [serif(t, 22, S.GREY) for t in prose]
    rows += [mono(t, 22, colors.get(i, S.WHITE)) for i, t in enumerate(code)]
    inner = VGroup(*rows).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.26, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.rows = rows
    return g


def ribbon(text, who):
    return chip(text, WHO_C[who], size=20, fill=0.12)


def path(points):
    return VMobject().set_points_as_corners([np.array(p, dtype=float) for p in points])


def rider():
    d = Circle(radius=0.17, stroke_width=0).set_fill(QUESTION_C, 1)
    return VGroup(d, envelope_glyph(width=0.2).move_to(d)).set_z_index(8)


def band(*rows, buff=0.16):
    g = VGroup(*rows).arrange(DOWN, buff=buff)
    if g.width > 12.8:
        g.scale_to_fit_width(12.8)
    return g.move_to([0, BAND_Y, 0])


class LoopbackAndCafe(VoiceScene):
    def construct(self):
        # ---------------------------------------------------------------- the laptop's two walls
        outer = wall(X_WIFI, 4.4, -1.5, 2.7, LAPTOP_C, width=5)
        inner = wall(X_LO, 4.2, -1.32, 2.5, DOOR_C, width=3, dashed=True)
        lap_lab = VGroup(sans("YOUR LAPTOP", 20, LAPTOP_C),
                         serif("outer wall: Wi-Fi card ·", 22, LAPTOP_C), mono("<LAN_IP>", 20, LAPTOP_C)
                         ).arrange(RIGHT, buff=0.15).next_to(outer, UP, buff=0.1).align_to(outer, LEFT)
        in_lab = VGroup(serif("inner wall: loopback ·", 22, DOOR_C), mono("127.0.0.1", 20, DOOR_C)
                        ).arrange(RIGHT, buff=0.12).move_to([0, 2.22, 0]).align_to(inner, LEFT).shift(RIGHT * 0.25)
        gloss = chip("localhost = the name of 127.0.0.1", DOOR_C, size=20, fill=0.12)
        gloss.move_to([0, BAND_Y, 0])
        term = VGroup(sans("terminal", 20, S.GREY), chip("curl", CONTAINER_C, size=20, fill=0.15)
                      ).arrange(DOWN, buff=0.06).move_to([-4.15, 1.75, 0])
        server = tag_box("process", "a server", "listening", CONTAINER_C, width=2.4).move_to([0.9, Y, 0])
        stranger = person_glyph(ENVELOPE_C).move_to([-6.05, Y + 0.1, 0])
        str_lab = sans("outside", 20, S.GREY).next_to(stranger, DOWN, buff=0.06)

        # 1 ---------------------------------------------------------------- two walls
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(server), run_time=0.6)
            vo.wait_until("Each of its")
            self.play(Create(outer), Create(inner), run_time=1.4)
            vo.wait_until("The inner wall")
            self.play(Indicate(inner, color=DOOR_C, scale_factor=1.02), FadeIn(in_lab), run_time=1.0)
            vo.wait_until("also called localhost")
            self.play(FadeIn(gloss, shift=LEFT * 0.1), run_time=0.6)
            vo.wait_until("Only programs")
            self.play(FadeIn(term, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("The outer wall")
            self.play(Indicate(outer, color=LAPTOP_C, scale_factor=1.01), FadeIn(lap_lab), run_time=1.0)
            self.play(FadeIn(stranger), FadeIn(str_lab), run_time=0.5)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- listen 127.0.0.1 vs 0.0.0.0
        lo_door = wall_door(X_LO, num_side=LEFT)
        wifi_door = wall_door(X_WIFI, num_side=LEFT)
        lab127 = VGroup(mono("listen 127.0.0.1", 24, DOOR_C), serif("→ inner wall only", 26))
        lab0 = VGroup(mono("listen 0.0.0.0", 24, DOOR_C), serif("→ every wall", 26))
        for g in (lab127, lab0):
            g.arrange(RIGHT, buff=0.2)
        labs = VGroup(lab127, lab0).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, BAND_Y + 0.3, 0])
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(gloss), Indicate(server, color=CONTAINER_C), run_time=0.8)
            vo.wait_until("Listening on loopback")
            self.play(FadeIn(lo_door, scale=0.6), FadeIn(lab127, shift=UP * 0.1), run_time=0.8)
            tok = rider().move_to(term[1].get_bottom() + DOWN * 0.2)
            self.play(FadeIn(tok, scale=0.5), run_time=0.2)
            self.play(MoveAlongPath(tok, path([tok.get_center(), [-4.15, Y, 0], [X_LO, Y, 0],
                                                server.get_left()])), run_time=1.2)
            self.play(FadeOut(tok), run_time=0.2)
            knock = rider().move_to(stranger.get_right() + RIGHT * 0.2)
            self.play(FadeIn(knock), knock.animate.move_to([X_WIFI - 0.2, Y, 0]), run_time=0.6)
            self.play(knock.animate.move_to(stranger.get_right() + RIGHT * 0.2), Flash([X_WIFI, Y, 0], color=ERR_C),
                      run_time=0.5)
            self.play(FadeOut(knock), run_time=0.2)
            vo.wait_until("Listening on zero")
            self.play(FadeIn(wifi_door, scale=0.6), FadeIn(lab0, shift=UP * 0.1), run_time=0.8)
            k2 = rider().move_to(stranger.get_right() + RIGHT * 0.2)
            self.play(FadeIn(k2, scale=0.5), run_time=0.2)
            self.play(MoveAlongPath(k2, path([k2.get_center(), [X_WIFI, Y, 0], [X_LO, Y, 0], server.get_left()])),
                      run_time=1.3)
            self.play(FadeOut(k2), run_time=0.2)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- the container's own room
        c_outer = wall(X_CCARD, 4.0, -1.1, 1.9, CONTAINER_C, width=4)
        c_inner = wall(X_CLO, 3.8, -0.9, 1.4, CONTAINER_C, width=2.5, dashed=True)
        c_lab = VGroup(sans("RETRIEVE CONTAINER", 20, CONTAINER_C), serif("· own network card", 20, CONTAINER_C)
                       ).arrange(RIGHT, buff=0.12).move_to([0, 1.66, 0]).align_to(c_outer, LEFT).shift(RIGHT * 0.2)
        ci_lab = serif("its own loopback", 20, CONTAINER_C).move_to([0, 1.15, 0]).align_to(c_inner, LEFT).shift(RIGHT * 0.2)
        uv = tag_box("process", "uvicorn", "listen 0.0.0.0:8080", CONTAINER_C, width=2.9).move_to([2.25, Y - 0.05, 0])
        cd_card = wall_door(X_CCARD, num_side=RIGHT)
        cd_lo = wall_door(X_CLO, num_side=LEFT)
        cd_card.num.next_to(cd_card.rect, RIGHT, buff=0.06).align_to(cd_card.rect, DOWN)
        ns = VGroup(serif("network namespace (own walls), same kernel", 24, CONTAINER_C), see("E6", "what it shares", size=20)
                    ).arrange(RIGHT, buff=0.3)
        port = porter(0.7).move_to([-2.3, Y - 0.05, 0])
        guess = inferred("porter arrives at the container's card · settle: /proc/net/tcp (team doc :40)")
        band3 = band(ns, guess)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(labs), FadeOut(wifi_door), FadeOut(lo_door), run_time=0.5)
            self.play(FadeOut(server), Create(c_outer), Create(c_inner), run_time=1.2)
            self.play(FadeIn(c_lab), FadeIn(ci_lab), run_time=0.6)
            vo.wait_until("It is not a separate")
            self.play(FadeIn(ns, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("Uvicorn listens")
            self.play(FadeIn(uv), run_time=0.6)
            self.play(FadeIn(cd_card, scale=0.6), FadeIn(cd_lo, scale=0.6), run_time=0.7)
            vo.wait_until("Docker's porter")
            self.play(FadeIn(port, shift=UP * 0.1), run_time=0.6)
            self.play(Indicate(cd_card.rect, color=DOOR_C, scale_factor=1.4), run_time=0.8)
            self.play(FadeIn(guess, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("so a loopback-only")
            x_mark = Cross(cd_card.rect, stroke_color=ERR_C, stroke_width=4).scale(0.9)
            self.play(FadeOut(cd_card), run_time=0.4)
            reach = Arrow(port.get_right(), [X_CLO - 0.25, Y, 0], buff=0.05, color=ERR_C, stroke_width=3,
                          max_tip_length_to_length_ratio=0.2)
            self.play(GrowArrow(reach), run_time=0.6)
            self.play(Create(x_mark), run_time=0.4)
            self.wait(max(0.3, vo.remaining() - 1.0))
            self.play(FadeOut(reach), FadeOut(x_mark), FadeIn(cd_card, scale=0.6), run_time=0.6)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- the porter at work (trip A)
        lo_door = wall_door(X_LO, num_side=LEFT)
        lo_door.num.align_to(lo_door.rect, DOWN)
        lineA = Line(term[1].get_bottom(), [-4.15, Y, 0], color=DOOR_C, stroke_width=3)
        lineA2 = Line([-4.15, Y, 0], [X_LO, Y, 0], color=DOOR_C, stroke_width=3)
        labA = sans("A", 22, DOOR_C)
        lineB = Line([-2.0, Y, 0], [X_CCARD, Y, 0], color=DOOR_C, stroke_width=3)
        labB = sans("B", 22, DOOR_C)
        hop1 = VGroup(Circle(radius=0.16, stroke_width=0).set_fill(QUESTION_C, 1), sans("1", 20, S.BG))
        hop1[1].move_to(hop1[0])
        hop2 = hop1.copy()
        hop2[1].become(sans("2", 20, S.BG).move_to(hop2[0]))
        hop1.next_to(lineA, LEFT, buff=0.1)
        hop2.move_to([-1.95, Y + 0.5, 0])
        labA.next_to(hop1, DOWN, buff=0.08)
        labB.next_to(hop2, RIGHT, buff=0.08)
        cap4 = VGroup(serif("Docker moves bytes, it does not read HTTP", 28),
                      serif("A: terminal → laptop door 8080  ·  B: porter → container door 8080", 22, DOOR_C)
                      ).arrange(DOWN, buff=0.1)
        notes = source_tag("notes", "docs/retrieve-voice-request-path.md:45-71")
        band4 = band(cap4, notes)
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(band3), run_time=0.5)
            vo.wait_until("Your curl")
            self.play(FadeIn(lo_door, scale=0.6), FadeIn(hop1), run_time=0.5)
            tok = rider().move_to(term[1].get_bottom())
            self.play(FadeIn(tok, scale=0.5), Create(lineA), run_time=0.5)
            self.play(Create(lineA2), MoveAlongPath(tok, path([tok.get_center(), [-4.15, Y, 0], [X_LO, Y, 0]])),
                      run_time=1.2)
            self.play(FadeIn(labA), run_time=0.4)
            vo.wait_until("The porter picks up")
            self.play(tok.animate.move_to(port[0].get_top() + UP * 0.22), Indicate(port, color=S.WHITE), run_time=0.8)
            self.play(Create(lineB), FadeIn(hop2), FadeIn(labB), run_time=0.8)
            vo.wait_until("and moves the bytes")
            self.play(MoveAlongPath(tok, path([tok.get_center(), [-2.15, Y, 0], [X_CCARD, Y, 0], [X_CLO, Y, 0],
                                               uv.get_left()])), run_time=1.6)
            self.play(Indicate(uv, color=CONTAINER_C), FadeOut(tok), run_time=0.7)
            vo.wait_until("Docker moves bytes")
            self.play(FadeIn(cap4, shift=UP * 0.1), run_time=0.6)
            self.play(FadeIn(notes), run_time=0.4)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- the publish rule, in three parts
        hdr = mono("host_ip : host_port : container_port", 22, S.GREY)
        toks = VGroup(mono('"127.0.0.1', 30, DOOR_C), mono(":", 30, S.GREY), mono("8080", 30, DOOR_C),
                      mono(":", 30, S.GREY), mono('8080"', 30, DOOR_C)).arrange(RIGHT, buff=0.06)
        meanings = ["which laptop wall", "laptop's door", "container's door"]
        measured = VGroup(source_tag("measured"),
                          mono('host_ip: 127.0.0.1  published: "8080"  target: 8080', 20, S.GREY)
                          ).arrange(RIGHT, buff=0.2)
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(band4), FadeOut(labA), FadeOut(labB), FadeOut(hop1), FadeOut(hop2), run_time=0.5)
            toks.move_to([0, -2.2, 0])
            self.play(FadeIn(toks, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("Read it in")
            self.play(toks[0].animate.shift(LEFT * 1.0), toks[1].animate.shift(LEFT * 0.5),
                      toks[3].animate.shift(RIGHT * 0.5), toks[4].animate.shift(RIGHT * 1.0), run_time=0.8)
            hdr.next_to(toks, UP, buff=0.14)
            hdr.set_y(-1.72)
            self.play(FadeIn(hdr), run_time=0.4)
            means = VGroup()
            for i, (k, target) in enumerate(zip((0, 2, 4), (inner, lo_door, cd_card))):
                anchor = ("First, one", "Then eighty-eighty, the", "Then eighty-eighty again")[i]
                vo.wait_until(anchor)
                m = serif(meanings[i], 24).next_to(toks[k], DOWN, buff=0.16)
                means.add(m)
                hi = target if i == 0 else target.rect
                self.play(FadeIn(m, shift=UP * 0.1), Indicate(toks[k], color=QUESTION_C),
                          Indicate(hi, color=QUESTION_C, scale_factor=1.02 if i == 0 else 1.4), run_time=0.9)
            measured.next_to(means, DOWN, buff=0.22).set_x(0)
            if measured.width > 12.6:
                measured.scale_to_fit_width(12.6)
            self.play(FadeIn(measured), run_time=0.5)
            self.wait(vo.remaining())

        # 6 ---------------------------------------------------------------- M2: the café
        rule_m2 = VGroup(milestone("M2"), mono('- "8080:8080"', 24, ERR_C), serif("= all interfaces", 24, ERR_C)
                         ).arrange(RIGHT, buff=0.25)
        snap = VGroup(mono("retrieve   … (healthy)   0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp", 20, S.WHITE),
                      mono("web        …             127.0.0.1:8765->8765/tcp", 20, S.GREY)
                      ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
        snap_tag = source_tag("notes", "M2 snapshot, docs/milestone2/running-instances.md")
        band6 = band(rule_m2, snap, snap_tag, buff=0.14)
        wifi_door = wall_door(X_WIFI, num_side=LEFT)
        cafe = sans("café Wi-Fi", 20, S.GREY).next_to(stranger, UP, buff=0.12).set_x(-5.9)
        bed = aws("aws", "Bedrock", width=1.9).move_to([5.45, Y, 0])
        nokey = chip("no key locally", ERR_C, size=20, mono_font=False, fill=0.1).move_to([5.45, -0.6, 0])
        pays = VGroup(serif("the team pays", 22, COST_C), serif("per lookup", 22, COST_C)).arrange(DOWN, buff=0.04).move_to([5.45, -1.8, 0])
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(hdr), FadeOut(toks), FadeOut(means), FadeOut(measured), run_time=0.5)
            self.play(FadeIn(rule_m2), run_time=0.6)
            vo.wait_until("Docker reads that")
            self.play(FadeIn(snap), FadeIn(snap_tag), run_time=0.7)
            self.play(Indicate(snap[0], color=ERR_C, scale_factor=1.02), FadeIn(wifi_door, scale=0.5), run_time=0.9)
            vo.wait_until("Picture a café")
            self.play(str_lab.animate.set_opacity(0), FadeIn(cafe), stranger.animate.set_color(ENVELOPE_C), run_time=0.6)
            self.play(FadeIn(bed), run_time=0.5)
            vo.wait_until("A stranger")
            route = [stranger.get_right() + RIGHT * 0.15, [X_WIFI, Y, 0], [X_LO, Y, 0],
                     port[0].get_top() + UP * 0.22, [-2.15, Y, 0], [X_CCARD, Y, 0], [X_CLO, Y, 0], uv.get_left()]
            trail = path(route).set_stroke(DOOR_C, 3)
            k = rider().move_to(route[0])
            self.play(FadeIn(k, scale=0.5), run_time=0.2)
            self.play(MoveAlongPath(k, path(route)), Create(trail), run_time=2.0)
            vo.wait_until("Locally, retrieve")
            self.play(FadeIn(nokey), run_time=0.4)
            call = Arrow(uv.get_right(), bed.get_left(), buff=0.05, color=AWS_C_, stroke_width=3)
            self.play(FadeOut(k), GrowArrow(call), run_time=0.6)
            coins = VGroup()
            for i in range(3):
                c = coin().move_to(bed.get_bottom() + DOWN * 0.1)
                self.add(c)
                self.play(c.animate.move_to([5.1 + 0.35 * i, -1.15, 0]), Flash(bed, color=COST_C, line_length=0.15),
                          run_time=0.5)
                coins.add(c)
            self.play(FadeIn(pays), run_time=0.4)
            self.wait(vo.remaining())

        # 7 ---------------------------------------------------------------- 49d9253: residents only
        words = " ".join(c.lstrip("# ") for c in COMPOSE_COMMENT).split(" ")
        n = len(words)
        prose = [" ".join(words[:n // 3]), " ".join(words[n // 3:2 * n // 3]), " ".join(words[2 * n // 3:])]
        diff = quote_panel("docker-compose.yml:101-104 · 49d9253", prose,
                           DIFF_49D9253, colors={0: ERR_C, 1: OK_C_})
        diff.move_to([0, -3.55 + diff.height / 2, 0])
        st_c = ribbon("49d9253 · 11-23 · Conny", "Conny").move_to([0, 3.25, 0]).to_edge(RIGHT, buff=0.55)
        sign = residents_sign(22).next_to(lo_door.rect, UP, buff=0.06)
        gap = ghost_gap(X_WIFI)
        refused = VGroup(serif("connection", 20, ERR_C), serif("refused", 20, ERR_C)).arrange(DOWN, buff=0.04)
        refused.next_to(cafe, UP, buff=0.1).set_x(-5.85)
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(band6), FadeOut(trail), FadeOut(call), FadeOut(coins), FadeOut(pays), FadeOut(nokey),
                      run_time=0.6)
            self.play(FadeIn(st_c, shift=DOWN * 0.1), FadeIn(diff[0]), FadeIn(diff.rows[0]), run_time=0.6)
            self.play(FadeIn(VGroup(*diff.rows[4:])), run_time=0.6)
            vo.wait_until("Retrieve's door now")
            self.play(FadeIn(sign, shift=DOWN * 0.15), FadeOut(wifi_door), FadeIn(gap), run_time=0.9)
            vo.wait_until("The comment above")
            self.play(FadeIn(VGroup(*diff.rows[1:4])), run_time=0.9)
            vo.wait_until("The stranger's knock")
            k = rider().move_to(stranger.get_right() + RIGHT * 0.15)
            self.play(FadeIn(k, scale=0.5), run_time=0.2)
            self.play(k.animate.move_to([X_WIFI - 0.22, Y, 0]), run_time=0.5)
            self.play(k.animate.move_to(stranger.get_right() + RIGHT * 0.15).set_color(ERR_C),
                      Flash([X_WIFI, Y, 0], color=ERR_C), FadeIn(refused), run_time=0.6)
            self.play(FadeOut(k), run_time=0.3)
            self.wait(vo.remaining())

        # 8 ---------------------------------------------------------------- web's door, closed from day one
        web_door = wall_door(X_LO, "8765", num_side=LEFT, height=0.42, y=-0.85)
        web_sign = residents_sign(22).next_to(web_door.rect, RIGHT, buff=0.08)
        st_n = ribbon("804cb13 · 10-19 · Nadir", "Nadir")
        day1 = serif("closed from day one", 24, S.GOLD)
        dock = quote_panel("src/web/Dockerfile:13-14",
                           ["Compose publishes the port on 127.0.0.1 only (the bridge has no authentication)"])
        band8 = band(VGroup(st_n, day1).arrange(RIGHT, buff=0.3), dock)
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(diff), run_time=0.5)
            self.play(FadeIn(web_door, scale=0.6), FadeIn(web_sign, shift=RIGHT * 0.1), run_time=0.8)
            self.play(FadeIn(st_n, shift=DOWN * 0.1), FadeIn(day1), run_time=0.7)
            vo.wait_until("because the bridge")
            self.play(FadeIn(dock), run_time=0.6)
            vo.wait_until("You closed")
            self.play(Indicate(sign, color=S.WHITE), run_time=0.8)
            self.play(Indicate(web_sign, color=S.WHITE), run_time=0.8)
            self.wait(vo.remaining())

        self.play(FadeOut(band8), FadeOut(refused), run_time=0.4)
        veil = Rectangle(width=13.2, height=7.2, stroke_width=0).set_fill(S.BG, 0.85)
        self.play(FadeIn(veil), run_time=0.5)
        card = pause_and_ponder(self, "uvicorn listens on 0.0.0.0 inside the retrieve container.\n"
                                      "Can the stranger at the café reach it?", seconds=8, width=10)

        # 9 ---------------------------------------------------------------- answer
        rule = VGroup(mono('"127.0.0.1:8080:8080"', 28, DOOR_C), serif("= loopback only", 26)).arrange(RIGHT, buff=0.25)
        crs = course("AC215 L4 · 22:56 Who can reach whom", size=20)
        band9 = band(rule, crs)
        no_door = serif("no door", 22, ERR_C).move_to([-5.9, -0.45, 0])
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(card), FadeOut(veil), run_time=0.6)
            vo.wait_until("All interfaces")
            self.play(Indicate(cd_card.rect, color=QUESTION_C, scale_factor=1.5),
                      Indicate(cd_lo.rect, color=QUESTION_C, scale_factor=1.5),
                      c_outer.animate.set_stroke(QUESTION_C), run_time=1.2)
            vo.wait_until("The laptop's Wi-Fi")
            self.play(Indicate(gap, color=ERR_C, scale_factor=1.3), FadeIn(no_door), run_time=1.0)
            vo.wait_until("and this rule")
            self.play(FadeIn(rule, shift=UP * 0.1), run_time=0.6)
            self.play(Indicate(rule[0], color=QUESTION_C), FadeIn(crs), run_time=0.9)
            self.wait(vo.remaining())
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
