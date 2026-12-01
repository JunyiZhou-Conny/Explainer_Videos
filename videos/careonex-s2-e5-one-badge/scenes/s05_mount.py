"""S05 · The badge enters a container (MountTunnel).

0. Station 8. Gloss: container = sealed box from an image; Compose = which boxes, what each sees (see E6).
   Two kinds of profile.
1. ~/.aws on the laptop; retrieve's empty /home/app/.aws; the mount line glows and becomes a PINK tunnel; three
   sticky notes (docker-compose.yml:8-22, READ IN CODE). "Nothing is baked into images."
2. botocore's ladder (INFERRED, botocore documentation): env? -> SSO profile ✓ -> ... -> on AWS a role.
3. Ponder P2: why read-write?  4. Answer: botocore rewrites the token cache (MEASURED: plain bind, no read_only).
5. web: the Nova resolver copies the three slots into env vars once (credentials.py:71-83, session.py:65; INFERRED).
6. Ponder P1: log in again at 5:31.  7. Answer: retrieve re-mints, web probably not -> just down && just up.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (AWS_C, BADGE_C, CONT_C, ERR_C, LIB_C, NARRATION, NOVA_ENV, OK_C, ROUTE_C, STATIONS, STICKIES,
                    STORE_C, badge, card, chip, evidence_tag, inferred, library_box, mark_bad, mark_ok, mono, sans,
                    see_chips, serif, sticky, text_panel, tunnel)

SAY = NARRATION["S05"]
LABELS = {8: "~/.aws mount"}


# ------------------------------------------------------------------ local helpers
def stations(active: int) -> VGroup:
    row = VGroup()
    for i in range(1, 11):
        on, passed = i == active, i < active
        col = ROUTE_C if on else (S.GREY if passed else S.GREY_DARK)
        c = Circle(radius=0.21, stroke_color=col, stroke_width=2).set_fill(col, 0.45 if on else (0.15 if passed else 0))
        n = sans(str(i), 20, S.WHITE if (on or passed) else S.GREY).move_to(c)
        row.add(VGroup(c, n))
    row.arrange(RIGHT, buff=0.1)
    head = sans("THE BADGE'S JOURNEY", 20, S.GREY)
    lab = sans(LABELS.get(active, STATIONS[active - 1]), 22, ROUTE_C)
    g = VGroup(head, row, lab).arrange(RIGHT, buff=0.25)
    g.move_to(ORIGIN).to_edge(LEFT, buff=0.6).set_y(3.3)
    return g


def my_laptop(width=3.5, height=2.9, label="your laptop") -> VGroup:
    screen = RoundedRectangle(width=width, height=height, corner_radius=0.15, stroke_color=S.GREY, stroke_width=2.5)
    base = Polygon(screen.get_corner(DL) + DOWN * 0.08 + LEFT * 0.2, screen.get_corner(DR) + DOWN * 0.08 + RIGHT * 0.2,
                   screen.get_corner(DR) + DOWN * 0.28 + RIGHT * 0.35, screen.get_corner(DL) + DOWN * 0.28 + LEFT * 0.35,
                   stroke_color=S.GREY, stroke_width=2.5)
    lab = sans(label.upper(), 20, S.GREY).next_to(screen, UP, buff=0.12)
    g = VGroup(screen, base, lab)
    g.screen, g.label = screen, lab
    return g


def aws_folder(width=3.0) -> VGroup:
    """The laptop's ~/.aws: a GREY folder with two cards, config and the GREEN token cache."""
    cfg = chip("config", S.GREY, size=20, fill=0.1)
    cache = chip("sso/cache/…", STORE_C, size=20, fill=0.2)
    cards = VGroup(cfg, cache).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    head = mono("~/.aws", 22, S.WHITE)
    inner = VGroup(head, cards).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    frame = RoundedRectangle(width=width, height=inner.height + 0.35, corner_radius=0.1, stroke_color=S.GREY,
                             stroke_width=2).set_fill(S.GREY, 0.06)
    inner.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.2)
    g = VGroup(frame, inner)
    g.frame, g.cfg, g.cache, g.head = frame, cfg, cache, head
    return g


def box_frame(name: str, width: float, height: float) -> VGroup:
    """A BLUE container frame with its CONTAINER tag and name in the top-left corner."""
    fr = RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=CONT_C,
                          stroke_width=3).set_fill(CONT_C, 0.06)
    hd = VGroup(sans("CONTAINER", 20, CONT_C), mono(name, 24)).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
    hd.move_to(fr.get_corner(UL), aligned_edge=UL).shift(RIGHT * 0.2 + DOWN * 0.15)
    g = VGroup(fr, hd)
    g.frame, g.head = fr, hd
    return g


def inner_folder(width=2.5, height=1.1) -> VGroup:
    r = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=S.GREY, stroke_width=2)
    d = DashedVMobject(r, num_dashes=40)
    t = mono("/home/app/.aws", 20, S.GREY).next_to(r.get_top(), DOWN, buff=0.1)
    g = VGroup(d, t)
    g.frame, g.label = d, t
    return g


def gear(radius=0.3, color=AWS_C) -> VGroup:
    body = Circle(radius=radius, stroke_color=color, stroke_width=3).set_fill(color, 0.08)
    hub = Circle(radius=radius * 0.35, stroke_color=color, stroke_width=2.5)
    teeth = VGroup()
    for k in range(8):
        t = Rectangle(width=radius * 0.32, height=radius * 0.32, stroke_color=color, stroke_width=2.5).set_fill(color, 0.6)
        t.move_to(UP * (radius + radius * 0.12)).rotate(k * TAU / 8, about_point=ORIGIN)
        teeth.add(t)
    return VGroup(teeth, body, hub)


def no_stamp(b):
    b.remove(b.stamp)
    return b


def eye(color=LIB_C) -> VGroup:
    e = Ellipse(width=0.5, height=0.26, stroke_color=color, stroke_width=2.5)
    p = Dot(radius=0.06, color=color)
    return VGroup(e, p)


class MountTunnel(VoiceScene):
    def construct(self):
        trk = stations(8)
        # 0 ---------------------------------------------------------------- gloss: container, Compose, two profiles
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            vo.wait_until("A container is a sealed box")
            img = VGroup(*[RoundedRectangle(width=1.3, height=0.22, corner_radius=0.05, stroke_color=CONT_C,
                                            stroke_width=2).set_fill(CONT_C, 0.2 + 0.1 * i) for i in range(3)]
                         ).arrange(DOWN, buff=0.06)
            img_l = sans("image", 22, CONT_C).next_to(img, DOWN, buff=0.12)
            img_g = VGroup(img, img_l).move_to([-5.4, 0.6, 0])
            box = box_frame("a container", 3.4, 2.4).move_to([-1.9, 0.6, 0])
            fold = VGroup(*[VGroup(RoundedRectangle(width=1.1, height=0.5, corner_radius=0.06, stroke_color=S.GREY,
                                                    stroke_width=2), mono(n, 20, S.GREY))
                            for n in ("/app", "/home")])
            for f in fold:
                f[1].move_to(f[0])
            fold.arrange(RIGHT, buff=0.2).move_to(box.frame).shift(DOWN * 0.45)
            start = Arrow(img_g.get_right(), box.frame.get_left(), buff=0.12, color=CONT_C, stroke_width=4)
            st_l = sans("start", 20, CONT_C).next_to(start, UP, buff=0.05)
            gl1 = serif("a sealed box with its own folders,\nstarted from an image", 24).next_to(
                VGroup(img_g, box), DOWN, buff=0.35)
            self.play(FadeIn(img_g), run_time=0.5)
            self.play(GrowArrow(start), FadeIn(st_l), FadeIn(box, scale=0.9), FadeIn(fold), run_time=1.0)
            self.play(FadeIn(gl1), run_time=0.6)
            vo.wait_until("and Compose is the file")
            page = text_panel(["services:", "  retrieve:", "    volumes: …", "  web:", "    volumes: …"], size=20,
                              color=S.GREY)
            page_l = sans("COMPOSE · docker-compose.yml", 20, S.GREY).next_to(page, UP, buff=0.1)
            page_g = VGroup(page_l, page).move_to([3.6, 1.0, 0])
            gl2 = serif("which boxes just up starts,\nand what each one sees", 24).next_to(page_g, DOWN, buff=0.35)
            self.play(FadeIn(page_g, shift=LEFT * 0.2), run_time=0.7)
            self.play(Indicate(page.rows[1], color=CONT_C), Indicate(page.rows[3], color=CONT_C), FadeIn(gl2),
                      run_time=1.0)
            vo.wait_until("Episode six builds them")
            see = see_chips("E6").move_to([5.4, -2.6, 0])
            self.play(FadeIn(see), run_time=0.5)
            vo.wait_until("One warning about words")
            self.play(FadeOut(VGroup(img_g, box, fold, start, st_l, gl1, page_g, gl2)), run_time=0.6)
            head = sans("TWO KINDS OF “PROFILE”", 22, S.YELLOW)
            r1 = VGroup(serif("AWS profile", 26), mono("careonex-team", 24, S.WHITE), serif("= which badge", 26,
                                                                                            BADGE_C),
                        no_stamp(badge(slots=True, hours=False, scale=0.55)))
            r2 = VGroup(serif("Compose profile", 26), mono("--profile pipeline", 24, S.WHITE),
                        serif("= which group of boxes", 26, CONT_C),
                        VGroup(*[RoundedRectangle(width=0.45, height=0.35, corner_radius=0.05, stroke_color=CONT_C,
                                                  stroke_width=2).set_fill(CONT_C, 0.15) for _ in range(3)]
                               ).arrange(RIGHT, buff=0.08))
            for r in (r1, r2):
                r.arrange(RIGHT, buff=0.35)
            # column-align the two rows
            cols = [max(r1[i].width, r2[i].width) for i in range(4)]
            x = -6.0
            for i in range(4):
                for r in (r1, r2):
                    r[i].move_to([x + cols[i] / 2, r[i].get_y(), 0])
                x += cols[i] + 0.4
            r1.set_y(0.5)
            r2.set_y(-0.6)
            for r in (r1, r2):
                for m in r:
                    m.set_y(r.get_y())
            head.move_to([0, 1.6, 0])
            grp = VGroup(head, r1, r2)
            grp.shift(RIGHT * (0 - VGroup(r1, r2).get_center()[0]))
            self.play(FadeIn(head), FadeIn(r1, shift=RIGHT * 0.2), run_time=0.8)
            vo.wait_until("while a Compose profile")
            self.play(FadeIn(r2, shift=RIGHT * 0.2), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(grp, see)), run_time=0.6)

        # 1 ---------------------------------------------------------------- the tunnel
        lap = my_laptop().move_to([-4.5, -0.4, 0])
        fol = aws_folder(width=3.0).move_to(lap.screen).shift(DOWN * 0.35)
        ret = box_frame("retrieve", 6.6, 3.6).move_to([3.2, -0.4, 0])
        inf = inner_folder(height=1.5).move_to([1.35, -1.4, 0])
        with self.voiceover(SAY[1]) as vo:
            comp = text_panel(["volumes:", "  # ... mounted read-write so botocore can refresh it.",
                               "  - ${HOME}/.aws:/home/app/.aws"], size=20).move_to([1.6, 2.3, 0])
            comp_l = sans("docker-compose.yml", 20, S.GREY).next_to(comp, LEFT, buff=0.2).align_to(comp, DOWN)
            self.play(FadeIn(lap), FadeIn(fol), run_time=0.7)
            vo.wait_until("and the box cannot see")
            self.play(FadeIn(ret), FadeIn(inf), run_time=0.7)
            vo.wait_until("So Compose opens a tunnel")
            self.play(FadeIn(comp), FadeIn(comp_l), run_time=0.6)
            self.play(Indicate(comp.rows[2], color=ROUTE_C, scale_factor=1.05), run_time=0.8)
            tun = tunnel(fol.frame, inf.frame)
            ghost = comp.rows[2].copy()
            self.play(ghost.animate.scale(0.5).move_to(tun.get_center()).set_opacity(0), Create(tun), run_time=1.0)
            self.remove(ghost)
            vo.wait_until("that folder appears inside the box")
            copies = VGroup(fol.cfg.copy(), fol.cache.copy())
            targets = VGroup(fol.cfg.copy(), fol.cache.copy()).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            targets.next_to(inf.label, DOWN, buff=0.1)
            self.play(*[c.animate.move_to(t) for c, t in zip(copies, targets)], run_time=1.2)
            vo.wait_until("and three sticky notes")
            stk = VGroup(*[sticky(n, v, size=20) for n, v in STICKIES]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            stk.move_to([4.7, -0.55, 0]).align_to(ret.frame, RIGHT).shift(LEFT * 0.2)
            for s in stk:
                self.play(FadeIn(s, shift=DOWN * 0.3, scale=1.1), run_time=0.35)
            vo.wait_until("The file's own comment")
            quote = VGroup(serif("“Nothing is baked into images.”", 26, S.WHITE),
                           evidence_tag("code", "docker-compose.yml:8-22")).arrange(RIGHT, buff=0.4)
            quote.move_to([0, -2.95, 0])
            self.play(FadeIn(quote, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("If an image were pushed")
            img = chip("image: 0 keys inside", CONT_C, size=20, mono_font=False, fill=0.1)
            img.next_to(ret.head, RIGHT, buff=0.4)
            self.play(FadeIn(img, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- botocore's ladder
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(stk), FadeOut(img), FadeOut(quote), run_time=0.5)
            rung_txt = ["1 keys in env?", "2 profile in config (SSO)", "3 credentials file …", "4 on AWS: a role"]
            rungs = VGroup()
            for t in rung_txt:
                tx = sans(t, 20, S.WHITE)
                bg = RoundedRectangle(width=3.6, height=0.46, corner_radius=0.08, stroke_color=S.GREY,
                                      stroke_width=2).set_fill(S.GREY, 0.05)
                tx.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.15)
                rungs.add(VGroup(bg, tx))
            rungs.arrange(DOWN, buff=0.14).move_to([4.35, -0.35, 0])
            rails = VGroup(*[Line(rungs.get_corner(UP + s) + UP * 0.15, rungs.get_corner(DOWN + s) + DOWN * 0.15,
                                  color=S.GREY_DARK, stroke_width=3) for s in (LEFT, RIGHT)])
            gr = gear().move_to([rungs.get_left()[0] - 0.55, rungs[0].get_y(), 0])
            gl = sans("botocore", 20, AWS_C).next_to(gr, LEFT, buff=0.15)
            tag = inferred("botocore documentation").move_to([0, -2.95, 0])
            self.play(FadeIn(rails), FadeIn(rungs), FadeIn(gr), FadeIn(gl), FadeIn(tag), run_time=0.8)
            vo.wait_until("keys in the environment first")
            self.play(rungs[0][0].animate.set_stroke(AWS_C), Rotate(gr, -PI / 2), run_time=0.5)
            x0 = mark_bad(0.22).next_to(rungs[0], RIGHT, buff=0.12)
            self.play(FadeIn(x0), rungs[0][0].animate.set_stroke(S.GREY), run_time=0.4)
            vo.wait_until("then your profile")
            self.play(gr.animate.set_y(rungs[1].get_y()).rotate(-PI / 2), gl.animate.set_y(rungs[1].get_y()),
                      run_time=0.6)
            ok1 = mark_ok(0.28).next_to(rungs[1], RIGHT, buff=0.1)
            self.play(rungs[1][0].animate.set_stroke(OK_C).set_fill(OK_C, 0.15), FadeIn(ok1), run_time=0.5)
            vo.wait_until("then other places")
            self.play(rungs[2].animate.set_opacity(0.35), run_time=0.5)
            vo.wait_until("and on AWS")
            self.play(rungs[3].animate.set_opacity(0.35), run_time=0.5)
            vo.wait_until("reads the token through the tunnel")
            dot = Dot(radius=0.11, color=STORE_C).move_to(fol.cache)
            path = VMobject().set_points_as_corners([fol.cache.get_center(), tun.start, tun.end,
                                                     copies[1].get_center(), gr.get_center()])
            self.play(FadeIn(dot, scale=0.5), run_time=0.2)
            self.play(MoveAlongPath(dot, path), run_time=1.6, rate_func=linear)
            self.play(FadeOut(dot), Rotate(gr, -PI), Flash(gr, color=AWS_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- ponder P2: why read-write?
        with self.voiceover(SAY[3]) as vo:
            vo.wait_until("Why is that tunnel two-way")
            self.play(tun.band.animate.set_fill(opacity=0.5), run_time=0.5)
            self.play(tun.band.animate.set_fill(opacity=0.15), run_time=0.5)
            self.play(tun.band.animate.set_fill(opacity=0.5), run_time=0.5)
            self.play(tun.band.animate.set_fill(opacity=0.15), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))
        pc = pause_and_ponder(self, "Why is ~/.aws mounted read-write,\nnot read-only?", seconds=8)
        self.play(FadeOut(pc), run_time=0.5)

        # 4 ---------------------------------------------------------------- answer: botocore rewrites the cache
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(tag), run_time=0.3)
            vo.wait_until("it rewrites it")
            new = chip("sso/cache/… (fresh)", STORE_C, size=20, fill=0.45).move_to(gr.get_center())
            path = VMobject().set_points_as_corners([gr.get_center(), copies[1].get_center(), tun.end, tun.start,
                                                     fol.cache.get_center()])
            self.play(FadeIn(new, scale=0.4), run_time=0.4)
            self.play(MoveAlongPath(new, path), run_time=1.8, rate_func=linear)
            fresh = chip("sso/cache/…", STORE_C, size=20, fill=0.45).move_to(fol.cache)
            self.play(FadeOut(new), FadeOut(fol.cache), FadeIn(fresh), Flash(fresh, color=STORE_C), run_time=0.6)
            fol.cache = fresh
            self.play(Indicate(comp.rows[1], color=ROUTE_C, scale_factor=1.04), run_time=1.0)
            vo.wait_until("With a read-only tunnel")
            meas = evidence_tag("measured", "docker compose config: plain bind, no read_only").move_to([0, -2.95, 0])
            self.play(FadeIn(meas, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- web: frozen keys
        with self.voiceover(SAY[5]) as vo:
            ret2 = box_frame("retrieve", 6.6, 1.55).move_to([3.2, 2.05, 0])
            inf2 = inner_folder(width=3.4, height=1.05).move_to([3.6, 1.98, 0])
            cp2 = VGroup(fol.cfg.copy(), fol.cache.copy()).arrange(RIGHT, buff=0.12)
            cp2.next_to(inf2.label, DOWN, buff=0.08)
            gr2 = gear().move_to([5.85, 2.2, 0])
            self.play(FadeOut(VGroup(comp, comp_l, rungs, rails, x0, ok1, meas, tun)),
                      ReplacementTransform(ret, ret2), ReplacementTransform(inf, inf2),
                      ReplacementTransform(copies, cp2), ReplacementTransform(gr, gr2), FadeOut(gl),
                      run_time=1.0)
            tun_r = tunnel(fol.frame, inf2.frame, width=0.26)
            self.play(FadeIn(tun_r), run_time=0.4)
            vo.wait_until("Our second box, web")
            web = box_frame("web", 6.6, 3.45).move_to([3.2, -0.75, 0])
            winf = inner_folder(height=1.45).move_to([1.2, -1.72, 0])
            wcp = VGroup(fol.cfg.copy(), fol.cache.copy()).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            wcp.next_to(winf.label, DOWN, buff=0.08)
            lib = library_box("Nova resolver", None, width=2.5).move_to([1.2, -0.35, 0])
            tun_w = tunnel(fol.frame, winf.frame, width=0.26)
            self.play(FadeIn(web), FadeIn(winf), FadeIn(wcp), FadeIn(tun_w), run_time=0.8)
            self.play(FadeIn(lib), run_time=0.5)
            vo.wait_until("Inside it, the voice library copies")
            ey = eye().next_to(lib, RIGHT, buff=0.12).shift(DOWN * 0.45)
            self.play(FadeIn(ey), run_time=0.3)
            dot = Dot(radius=0.11, color=STORE_C).move_to(wcp[1])
            self.play(FadeIn(dot), run_time=0.2)
            self.play(dot.animate.move_to(lib), run_time=0.6)
            notes = VGroup(*[sticky(n, "(copied once)", size=20) for n in NOVA_ENV]).arrange(DOWN, buff=0.1,
                                                                                             aligned_edge=LEFT)
            notes.move_to([4.6, -0.95, 0]).align_to(web.frame, RIGHT).shift(LEFT * 0.15)
            flies = [Dot(radius=0.09, color=QUESTION_C).move_to(lib) for _ in notes]
            self.play(FadeOut(dot), *[FadeIn(f) for f in flies], run_time=0.2)
            self.play(*[f.animate.move_to(n) for f, n in zip(flies, notes)], run_time=0.7)
            self.play(*[FadeOut(f) for f in flies], LaggedStart(*[FadeIn(n, scale=1.1) for n in notes],
                                                                 lag_ratio=0.25), run_time=0.9)
            vo.wait_until("On every later call")
            for _ in range(2):
                self.play(Indicate(notes, color=S.WHITE, scale_factor=1.03), Indicate(lib.frame, color=LIB_C),
                          run_time=0.6)
            code = chip("credentials.py:71-83 fills only if not set · session.py:65 once per session", S.GREY,
                        size=20, mono_font=False, fill=0.05).move_to([0, -2.8, 0])
            self.play(FadeIn(code), run_time=0.5)
            vo.wait_until("never looks through the tunnel again")
            self.play(ey[0].animate.stretch(0.08, 1), FadeOut(ey[1]), run_time=0.5)
            vo.wait_until("That is our reading")
            tag2 = inferred("frozen keys: not yet tested past an expiry").move_to([0, -3.35, 0])
            self.play(FadeIn(tag2, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- ponder P1: 5:31
        with self.voiceover(SAY[6]) as vo:
            clk = chip("17:31", S.YELLOW, size=26, fill=0.1).next_to(lap.label, UP, buff=0.25)
            self.play(FadeIn(clk, scale=1.2), run_time=0.5)
            fresh2 = chip("sso/cache/…", STORE_C, size=20, fill=0.7).move_to(fol.cache)
            self.play(FadeOut(fol.cache), FadeIn(fresh2), Flash(fresh2, color=STORE_C), run_time=0.7)
            fol.cache = fresh2
            self.wait(max(0.1, vo.remaining() - 0.2))
        pc = pause_and_ponder(self, "You log in again at 5:31.\nDoes the browser call work without restarting anything?",
                              seconds=8)
        self.play(FadeOut(pc), run_time=0.5)

        # 7 ---------------------------------------------------------------- answer: retrieve yes, web probably not
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(code), FadeOut(tag2), run_time=0.4)
            vo.wait_until("The search part does")
            dot = Dot(radius=0.11, color=STORE_C).move_to(fol.cache)
            path = VMobject().set_points_as_corners([fol.cache.get_center(), tun_r.start, tun_r.end,
                                                     cp2[1].get_center(), gr2.get_center()])
            self.play(FadeIn(dot), run_time=0.2)
            self.play(MoveAlongPath(dot, path), run_time=1.3, rate_func=linear)
            okr = mark_ok(0.32).move_to([5.85, 1.55, 0])
            self.play(FadeOut(dot), Rotate(gr2, -PI), FadeIn(okr, scale=1.3), run_time=0.6)
            vo.wait_until("The voice part probably not")
            self.play(notes.animate.set_opacity(0.4), run_time=0.5)
            env = chip("next voice call", S.YELLOW, size=24, mono_font=False, fill=0.1).move_to(notes)
            env.bg.set_fill(S.BG, 0.95)
            self.play(FadeIn(env, shift=UP * 0.2), run_time=0.4)
            bad = chip("ExpiredToken", ERR_C, size=24, fill=0.2).move_to(notes)
            bad.bg.set_fill(S.BG, 0.95)
            self.play(ReplacementTransform(env, bad), run_time=0.5)
            vo.wait_until("Log in again")
            fix = VGroup(chip("aws sso login", S.WHITE, size=22, fill=0.05),
                         serif("→ if a call still fails:", 24),
                         chip("just down && just up", S.WHITE, size=22, fill=0.05), inferred()).arrange(RIGHT, buff=0.25)
            fix.move_to([0, -3.0, 0])
            self.play(FadeIn(fix, shift=UP * 0.1), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)


QUESTION_C = S.YELLOW
