"""S07 · Names: DNS (V-E1e PhoneBook; the answer to the hook's fourth line).

1. Part 2 title card + milestone ribbon; zoom into web: own walls, own loopback, own localhost.
2. Word four, name: name -> phone book -> number. DNS glossary chip. Tracker lights `phone book`.
3. The Compose network <project>_default (MEASURED m4_default) with its phone book; trip B hops 1-2.
4. The Mac's phone book has no page for retrieve: curl (6) Could not resolve host (INFERRED until L1b).
5. "A name is not a place": three phone books, page one `localhost -> me` (course L10 17:46).
6. Ponder set-up: retrieve's health check on 127.0.0.1:8080 works; web's localhost:8080 fails. PONDER 3.
7. Answer: U-turn inside web, empty door, Connection refused; right address retrieve:8080; server.py:59.
8. Footnotes: the Mac's localhost:8080 works via the publish rule; M3's public phone book (see E9).
9. One switch: CAREONEX_RETRIEVE_URL (config.py:9; docker-compose.cloud.yml:11-14).
"""

from manim import *

from explainer import style as S
from explainer.components import pause_and_ponder
from explainer.scene import VoiceScene

from common import (ADDRESSES, AWS_C_, CONTAINER_C, DOOR_C, ENVELOPE_C, ERR_C, LAPTOP_C, LIB_C, NARRATION,
                    OK_C_, PROMPT, QUESTION_C, aws, chip, code_lines, course, envelope_glyph, inferred, mac_terminal,
                    mark_bad, mark_ok, milestone, mono, person_glyph, retrieve_box, sans, serif, source_tag,
                    tag_box, tracker)

SAY = NARRATION["S07"]
BAND_Y = -2.75


# ------------------------------------------------------------------ helpers (this scene only)
def rider():
    d = Circle(radius=0.17, stroke_width=0).set_fill(QUESTION_C, 1)
    return VGroup(d, envelope_glyph(width=0.2).move_to(d)).set_z_index(8)


def path(points):
    return VMobject().set_points_as_corners([np.array(p, dtype=float) for p in points])


def book(entries, title_, size=20, missing=None, color=DOOR_C):
    """A PINK phone book page (own version: every text >= 20 pt). .rows, .missing (or None)."""
    head = sans(title_.upper(), 20, color)
    rows = [VGroup(mono(n, size, color), mono("→", size, S.GREY), mono(v, size, S.WHITE)).arrange(RIGHT, buff=0.12)
            for n, v in entries]
    miss = None
    if missing:
        miss = VGroup(mono(missing, size, ERR_C), mono("→", size, S.GREY), serif("no page", size, ERR_C)
                      ).arrange(RIGHT, buff=0.12)
    inner = VGroup(head, *rows, *([miss] if miss else [])).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.5, height=inner.height + 0.34, corner_radius=0.08,
                          stroke_color=color, stroke_width=2).set_fill(S.BG, 0.95)
    spine = Line(bg.get_corner(UL) + RIGHT * 0.09 + DOWN * 0.05, bg.get_corner(DL) + RIGHT * 0.09 + UP * 0.05,
                 color=color, stroke_width=5)
    inner.move_to(bg).shift(RIGHT * 0.06)
    g = VGroup(bg, spine, inner)
    g.rows, g.missing, g.head = rows, miss, head
    return g


def room(name, w, h, color=CONTAINER_C):
    """A container drawn as a room: frame + 'CONTAINER name' head at the top-left. .frame, .head."""
    frame = RoundedRectangle(width=w, height=h, corner_radius=0.16, stroke_color=color, stroke_width=3
                             ).set_fill(color, 0.05)
    head = VGroup(sans("CONTAINER", 20, color), mono(name, 24)).arrange(RIGHT, buff=0.15)
    head.next_to(frame.get_corner(UL), DR, buff=0.15)
    g = VGroup(frame, head)
    g.frame, g.head = frame, head
    return g


def vdoor(label, color=DOOR_C, height=0.56, dashed=False, side=RIGHT):
    r = RoundedRectangle(width=0.36, height=height, corner_radius=0.05, stroke_color=color,
                         stroke_width=3 if not dashed else 2).set_fill(color, 0.0 if dashed else 0.3)
    if dashed:
        r = DashedVMobject(r, num_dashes=14)
    num = mono(label, 20, color).next_to(r, side, buff=0.08)
    g = VGroup(r, num)
    g.rect, g.num = r, num
    return g


def label_box(text, color=DOOR_C, size=22, width=3):
    t = mono(text, size, color)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.22, corner_radius=0.08,
                          stroke_color=color, stroke_width=width).set_fill(color, 0.12)
    bg.move_to(t)
    g = VGroup(bg, t)
    g.bg, g.label = bg, t
    return g


def band(*rows, buff=0.16, y=BAND_Y):
    g = VGroup(*rows).arrange(DOWN, buff=buff)
    if g.width > 12.6:
        g.scale_to_fit_width(12.6)
    return g.move_to([0, y, 0])


class NamesNotPlaces(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- Part 2, zoom into web
        part = serif("Part two", 30, S.GREY)
        big = serif("Many machines", 54)
        ribbon = VGroup(milestone("M2 · 10-04"), milestone("M3 · 11-11 → 11-26", dashed=True),
                        milestone("M4 · today")).arrange(RIGHT, buff=0.35)
        tcard = VGroup(part, big, ribbon).arrange(DOWN, buff=0.4).move_to([0, 0.2, 0])
        trk = tracker("web").shift(DOWN * 0.26)

        web = room("web", 9.6, 5.0).move_to([0, -0.3, 0])
        lo = DashedVMobject(RoundedRectangle(width=7.6, height=3.0, corner_radius=0.16, stroke_color=CONTAINER_C,
                                             stroke_width=2.5), num_dashes=70).move_to([0.5, -0.65, 0])
        lo_lab = VGroup(serif("its own loopback ·", 22, CONTAINER_C), mono("127.0.0.1", 20, CONTAINER_C)
                        ).arrange(RIGHT, buff=0.12).next_to(lo, UP, buff=0.1).align_to(lo, LEFT)
        walls_lab = serif("its own walls", 22, CONTAINER_C).next_to(web.frame.get_corner(UR), DL, buff=0.2)
        proc = tag_box("process", "server.py", "the bridge", CONTAINER_C, width=2.6).move_to([-1.3, -0.55, 0])
        d8765 = vdoor("8765").move_to([1.0, -0.55, 0])
        lh = label_box("localhost = me (web)", DOOR_C, 24).move_to([2.9, -1.55, 0])
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(part, shift=DOWN * 0.1), Write(big), run_time=1.0)
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.1) for m in ribbon], lag_ratio=0.25), run_time=0.9)
            vo.wait_until("Zoom into")
            grp = VGroup(web, lo, lo_lab, walls_lab, proc, d8765, lh)
            web.save_state()
            web.scale(0.6).move_to([-2.6, -1.2, 0])
            self.play(FadeOut(tcard), FadeIn(trk, shift=DOWN * 0.2), FadeIn(web), run_time=0.7)
            self.play(Restore(web), run_time=1.1)
            self.play(FadeIn(proc), FadeIn(d8765, scale=0.6), run_time=0.6)
            vo.wait_until("It has its own walls")
            self.play(Indicate(web.frame, color=S.WHITE, scale_factor=1.01), FadeIn(walls_lab), run_time=0.9)
            vo.wait_until("its own loopback")
            self.play(Create(lo), FadeIn(lo_lab), run_time=0.9)
            vo.wait_until("and its own localhost")
            self.play(FadeIn(lh, scale=0.8), run_time=0.6)
            self.play(Indicate(lh, color=QUESTION_C), run_time=0.7)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- word four: name
        word = chip("word 4 · name", DOOR_C, size=24, mono_font=False, fill=0.15).move_to([0, 2.3, 0])
        nm = mono("retrieve", 36, DOOR_C).move_to([-4.6, 0.3, 0])
        nm_cap = VGroup(serif("people and programs", 22, S.GREY), serif("remember names", 22, S.GREY)
                        ).arrange(DOWN, buff=0.06).next_to(nm, DOWN, buff=0.3)
        num = label_box("a private address", S.WHITE, 26).move_to([4.4, 0.3, 0])
        num_cap = serif("computers dial numbers", 22, S.GREY).next_to(num, DOWN, buff=0.3)
        pb = book([("retrieve", "a private address"), ("web", "another one")], "phone book", size=20)
        pb.move_to([0, 0.3, 0])
        gloss = chip("DNS: the phone book from names to numbers", DOOR_C, size=24, mono_font=False, fill=0.1)
        gloss.move_to([0, -2.4, 0])
        trk2 = tracker(["web", "phone book"]).shift(DOWN * 0.26)
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(web, lo, lo_lab, walls_lab, proc, d8765, lh)), run_time=0.6)
            self.play(FadeIn(word, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("Computers dial")
            self.play(FadeIn(num, shift=LEFT * 0.2), FadeIn(num_cap), run_time=0.7)
            vo.wait_until("but people")
            self.play(FadeIn(nm, shift=RIGHT * 0.2), FadeIn(nm_cap), run_time=0.7)
            vo.wait_until("DNS is")
            self.play(FadeIn(pb, scale=0.9), Transform(trk, trk2), run_time=0.8)
            ghost = nm.copy()
            self.play(ghost.animate.scale(0.55).move_to(pb.rows[0][0]).set_opacity(0.0), run_time=0.8)
            self.remove(ghost)
            self.play(Indicate(pb.rows[0], color=QUESTION_C, scale_factor=1.08), run_time=0.7)
            fly = pb.rows[0][2].copy()
            self.play(fly.animate.move_to(num).set_opacity(0), Indicate(num, color=QUESTION_C), run_time=0.8)
            self.remove(fly)
            self.play(FadeIn(gloss, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- the Compose network and its phone book
        CY = -1.0
        cable = Line([-6.2, CY, 0], [6.2, CY, 0], color=DOOR_C, stroke_width=7)
        cab_lab = VGroup(sans("COMPOSE NETWORK", 20, DOOR_C), mono("<project>_default", 22, DOOR_C)
                         ).arrange(RIGHT, buff=0.2).next_to(cable, DOWN, buff=0.12).align_to(cable, LEFT)
        wb = room("web", 3.6, 2.1).move_to([-4.3, 0.75, 0])
        lib = tag_box("library", "voice agent", None, LIB_C, width=2.9, name_size=24, fill=0.12)
        lib.move_to(wb.frame).shift(DOWN * 0.3)
        rt = room("retrieve", 3.8, 2.1).move_to([4.3, 0.75, 0])
        rdoor = vdoor("8080", side=RIGHT).move_to(rt.frame.get_left() + RIGHT * 0.05 + DOWN * 0.3)
        rdoor.num.next_to(rdoor.rect, RIGHT, buff=0.1)
        cb = book([("retrieve", "172.x.x.x"), ("web", "172.x.x.x")], "phone book", size=20)
        cb.move_to([0, 0.95, 0])
        stubs = VGroup(Line(wb.frame.get_bottom(), [wb.frame.get_x(), CY, 0]),
                       Line(rt.frame.get_bottom(), [rt.frame.get_x(), CY, 0]),
                       Line(cb[0].get_bottom(), [0, CY, 0])).set_stroke(DOOR_C, 3)
        meas = VGroup(source_tag("measured"), mono("docker compose config → name: m4_default", 20, S.WHITE)
                      ).arrange(RIGHT, buff=0.2)
        meas2 = serif("(run in a folder named m4) · yours: <your-folder>_default", 22, S.GREY)
        meas_b = band(meas, meas2, buff=0.1, y=-2.45)
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(word, nm, nm_cap, num, num_cap, pb, gloss)), run_time=0.6)
            self.play(FadeIn(wb), FadeIn(lib), FadeIn(rt), FadeIn(rdoor), run_time=0.8)
            vo.wait_until("it builds one")
            self.play(Create(cable), Create(stubs[0]), Create(stubs[1]), run_time=1.0)
            vo.wait_until("named after your folder")
            self.play(FadeIn(cab_lab), FadeIn(meas_b, shift=UP * 0.1), run_time=0.8)
            vo.wait_until("That network has")
            self.play(Create(stubs[2]), FadeIn(cb, shift=DOWN * 0.15), run_time=0.8)
            vo.wait_until("one page per service")
            self.play(LaggedStart(Indicate(cb.rows[0], color=QUESTION_C), Indicate(cb.rows[1], color=QUESTION_C),
                                  lag_ratio=0.4), run_time=1.2)
            vo.wait_until("So inside the network")
            self.play(Circumscribe(cb.rows[0][0], color=QUESTION_C), run_time=0.9)
            vo.wait_until("The voice agent looks")
            ask = mono("retrieve?", 22, QUESTION_C).move_to([-1.85, 2.15, 0])
            h1 = VGroup(Circle(radius=0.17, stroke_width=0).set_fill(QUESTION_C, 1), sans("1", 20, S.BG))
            h1[1].move_to(h1[0])
            h1.next_to(ask, LEFT, buff=0.12)
            tok = rider().move_to(lib.get_right())
            self.play(FadeIn(h1), FadeIn(ask), FadeIn(tok, scale=0.5), run_time=0.5)
            self.play(MoveAlongPath(tok, path([tok.get_center(), [-2.0, 0.75, 0], cb[0].get_left()])), run_time=0.9)
            self.play(Indicate(cb.rows[0], color=QUESTION_C, scale_factor=1.1), run_time=0.6)
            nb = mono("172.x.x.x", 22, QUESTION_C).move_to(ask)
            self.play(FadeOut(ask, shift=UP * 0.1), FadeIn(nb, shift=UP * 0.1), tok.animate.move_to(lib.get_right()),
                      run_time=0.8)
            vo.wait_until("and dials door")
            h2 = h1.copy()
            h2[1].become(sans("2", 20, S.BG).move_to(h2[0]))
            h2.move_to([1.8, CY + 0.35, 0])
            route = [lib.get_right(), [wb.frame.get_x() + 1.4, CY + 0.0, 0], [rt.frame.get_x() - 1.2, CY, 0],
                     [rdoor.get_x() - 0.7, rdoor.get_y(), 0], rdoor.rect.get_left()]
            route = [lib.get_right(), lib.get_bottom(), [wb.frame.get_x(), CY, 0], [rt.frame.get_x(), CY, 0],
                     [rt.frame.get_x(), rt.frame.get_bottom()[1], 0], rdoor.rect.get_center()]
            self.play(tok.animate.move_to(lib.get_bottom()), run_time=0.3)
            route = route[1:]
            trail = path(route).set_stroke(QUESTION_C, 3, opacity=0.6)
            self.play(FadeIn(h2), MoveAlongPath(tok, path(route)), Create(trail), run_time=2.0)
            self.play(Flash(rdoor.rect, color=DOOR_C, flash_radius=0.4), Indicate(rdoor.rect, color=QUESTION_C),
                      run_time=0.6)
            vo.wait_until("No laptop door")
            cap = serif("no laptop door involved", 28, QUESTION_C)
            code = chip("docker-compose.yml:145 · CAREONEX_RETRIEVE_URL: http://retrieve:8080", S.GREY, size=20,
                        fill=0.06)
            b3 = band(cap, code, y=-2.55)
            self.play(FadeOut(meas_b), run_time=0.3)
            self.play(FadeIn(b3, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- the Mac's phone book
        mb = book([("localhost", "127.0.0.1"), ("internet names", "public DNS")], "your Mac's phone book",
                  size=24, missing="retrieve")
        mb.move_to([-3.4, 1.0, 0])
        mac_lab = VGroup(sans("YOUR MAC", 22, LAPTOP_C), serif("(not inside the Compose network)", 22, S.GREY)
                         ).arrange(DOWN, buff=0.08).move_to([3.0, 1.4, 0])
        term = mac_terminal([f"{PROMPT} curl http://retrieve:8080/health",
                             "curl: (6) Could not resolve host: retrieve"], size=22, colors={1: ERR_C})
        term.move_to([0, -1.55, 0])
        if term.width > 12.4:
            term.scale_to_fit_width(12.4)
        tag4 = inferred("until capture L1b").move_to([0, -3.15, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(wb, lib, rt, rdoor, cb, stubs, cable, cab_lab, h1, h2, ask, nb, tok, trail, b3)),
                      run_time=0.6)
            self.play(FadeIn(VGroup(mb[0], mb[1], mb.head)), FadeIn(mac_lab), run_time=0.7)
            vo.wait_until("It knows localhost")
            self.play(FadeIn(mb.rows[0], shift=RIGHT * 0.1), run_time=0.5)
            vo.wait_until("the internet's names")
            self.play(FadeIn(mb.rows[1], shift=RIGHT * 0.1), run_time=0.5)
            vo.wait_until("but it has no page")
            self.play(FadeIn(mb.missing, shift=RIGHT * 0.1), run_time=0.5)
            self.play(Indicate(mb.missing, color=ERR_C), run_time=0.7)
            vo.wait_until("Ask for retrieve")
            self.play(FadeIn(VGroup(term[0], term[1], term[2], term.body.bg)),
                      FadeIn(term.rows[0]), run_time=0.6)
            tk = rider().move_to(term.rows[0].get_top() + UP * 0.1)
            self.play(FadeIn(tk, scale=0.5), run_time=0.2)
            self.play(tk.animate.move_to(mb[0].get_right() + RIGHT * 0.25 + DOWN * 0.5), run_time=0.8)
            self.play(tk.animate.set_color(ERR_C), Flash(mb.missing, color=ERR_C, flash_radius=0.6), run_time=0.5)
            vo.wait_until("and curl fails")
            self.play(FadeOut(tk), FadeIn(term.rows[1], shift=UP * 0.05), FadeIn(tag4), run_time=0.6)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- a name is not a place
        q1 = serif("A name is not a place.", 34, QUESTION_C)
        q2 = serif("It is a page in a phone book, and every machine reads its own.", 28)
        quote = VGroup(q1, q2).arrange(DOWN, buff=0.18).move_to([0, 2.05, 0])
        books = VGroup(*[book([("localhost", "me")], t, size=24) for t in ("your Mac", "web", "retrieve")]
                       ).arrange(RIGHT, buff=0.7).move_to([0, -0.2, 0])
        first = serif("page one of every book", 24, S.GREY).next_to(books, DOWN, buff=0.3)
        crs = course("AC215 L10 · 17:46 A name is not localhost", size=20).move_to([0, -2.85, 0])
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(mb, mac_lab, term, tag4)), run_time=0.6)
            self.play(FadeIn(q1, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("It is a page")
            self.play(FadeIn(q2, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("every machine reads")
            self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.2) for b in books], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("And the first page")
            self.play(FadeIn(first), LaggedStart(*[Indicate(b.rows[0], color=QUESTION_C, scale_factor=1.12)
                                                   for b in books], lag_ratio=0.3), run_time=1.4)
            self.play(FadeIn(crs), run_time=0.5)
            self.wait(vo.remaining())

        # 6 ---------------------------------------------------------------- the ponder set-up
        RY = 1.0
        rl = room("retrieve", 6.0, 3.0).move_to([-3.25, RY, 0])
        rr = room("web", 6.0, 3.0).move_to([3.25, RY, 0])
        hc = chip("health check · every 5 s", OK_C_, size=20, mono_font=False, fill=0.12).move_to([-4.6, RY - 0.3, 0])
        uv = chip("uvicorn", CONTAINER_C, size=20, fill=0.12).move_to([-2.3, RY + 0.5, 0])
        dl = vdoor("8080").move_to([-1.05, RY + 0.5, 0])
        va = tag_box("library", "voice agent", None, LIB_C, width=2.9, name_size=24, fill=0.12).move_to([1.95, RY - 0.55, 0])
        srv = chip("server.py", CONTAINER_C, size=20, fill=0.12).move_to([4.0, RY + 0.5, 0])
        d65 = vdoor("8765")
        d65.shift([5.4 - d65.rect.get_x(), RY + 0.5 - d65.rect.get_y(), 0])
        slot = vdoor("8080", color=ERR_C, dashed=True)
        slot.shift([5.4 - slot.rect.get_x(), RY - 0.45 - slot.rect.get_y(), 0])
        lcode = VGroup(mono("urlopen('http://127.0.0.1:8080/health')", 20, OK_C_),
                       mono("docker-compose.yml:105", 20, S.GREY)).arrange(DOWN, buff=0.08).move_to([-3.1, -0.95, 0])
        rcode = VGroup(mono("http://localhost:8080/retrieve", 20, ERR_C),
                       mono("docker-compose.yml:145 (if it said localhost)", 20, S.GREY)
                       ).arrange(DOWN, buff=0.08).move_to([3.25, -0.95, 0])
        rcode = VGroup(mono("http://localhost:8080/retrieve", 20, ERR_C),
                       serif("from inside web", 22, ERR_C)).arrange(DOWN, buff=0.08).move_to([3.25, -0.95, 0])
        n4 = mono("4", 24, ERR_C)
        fourth = VGroup(n4, label_box(ADDRESSES["D"], ERR_C, 22), serif("from inside web", 24, ERR_C)
                        ).arrange(RIGHT, buff=0.25).move_to([0, -3.05, 0])
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(quote, books, first, crs)), run_time=0.6)
            self.play(FadeIn(rl), FadeIn(rr), run_time=0.7)
            self.play(FadeIn(uv), FadeIn(dl, scale=0.6), FadeIn(srv), FadeIn(d65, scale=0.6), FadeIn(va), run_time=0.7)
            vo.wait_until("Retrieve's health check")
            self.play(FadeIn(hc), FadeIn(lcode, shift=UP * 0.1), run_time=0.6)
            ok_marks = []
            for k in range(2):
                t = rider().move_to(hc.get_top())
                arc = ArcBetweenPoints(hc.get_top() + UP * 0.05, dl.rect.get_left() + LEFT * 0.05, angle=-PI / 2)
                self.play(FadeIn(t, scale=0.5), run_time=0.2)
                self.play(MoveAlongPath(t, arc), run_time=0.8)
                tick = mark_ok(0.32).next_to(dl.rect, UP, buff=0.12)
                self.play(FadeOut(t), Flash(dl.rect, color=OK_C_, flash_radius=0.35), FadeIn(tick, scale=1.4),
                          run_time=0.5)
                if k == 0:
                    self.play(FadeOut(tick), run_time=0.3)
                else:
                    ok_marks.append(tick)
            vo.wait_until("The voice agent calling")
            self.play(FadeIn(rcode, shift=UP * 0.1), run_time=0.6)
            bad = mark_bad(0.3).next_to(va, UP, buff=0.15)
            self.play(FadeIn(bad, scale=1.4), run_time=0.5)
            vo.wait_until("Why?")
            self.play(FadeIn(fourth, shift=UP * 0.1), run_time=0.5)
            self.play(Indicate(fourth, color=ERR_C, scale_factor=1.05), run_time=0.8)
            self.wait(vo.remaining())

        veil = Rectangle(width=13.2, height=7.2, stroke_width=0).set_fill(S.BG, 0.85)
        self.play(FadeIn(veil), run_time=0.5)
        card = pause_and_ponder(self, "retrieve's health check calls 127.0.0.1:8080 from inside retrieve: it works.\n"
                                      "localhost:8080 from inside web fails. Why?", seconds=8, width=11)

        # 7 ---------------------------------------------------------------- the answer
        lhl = label_box("localhost = retrieve", DOOR_C, 22).move_to([-3.25, RY - 1.95, 0])
        lhr = label_box("localhost = web", DOOR_C, 22).move_to([3.25, RY - 1.95, 0])
        err = VGroup(mono("urllib.error.URLError: <urlopen error [Errno 111] Connection refused>", 20, ERR_C),
                     inferred("until capture L1b")).arrange(DOWN, buff=0.12).move_to([0, -1.85, 0])
        right = VGroup(serif("from web:", 24), label_box("http://retrieve:8080", DOOR_C, 24)
                       ).arrange(RIGHT, buff=0.2)
        quote59 = VGroup(mono("src/web/server.py:59", 20, S.GREY),
                         serif("“inside Compose the retrieve service is a hostname, not localhost”", 24)
                         ).arrange(DOWN, buff=0.08)
        ans_b = VGroup(right, quote59).arrange(DOWN, buff=0.15).move_to([0, -1.9, 0])
        explained = serif("explained", 24, S.WHITE)
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(card), FadeOut(veil), FadeOut(lcode), FadeOut(rcode), FadeOut(bad), run_time=0.6)
            self.play(FadeIn(lhl, shift=DOWN * 0.1), FadeIn(lhr, shift=DOWN * 0.1), run_time=0.7)
            vo.wait_until("Inside retrieve, that is")
            self.play(Indicate(lhl, color=QUESTION_C), Indicate(dl.rect, color=QUESTION_C, scale_factor=1.4),
                      run_time=1.0)
            vo.wait_until("Inside web, it is web")
            self.play(Indicate(lhr, color=QUESTION_C), Indicate(d65.rect, color=QUESTION_C, scale_factor=1.4),
                      run_time=1.0)
            vo.wait_until("The letter makes")
            self.play(FadeIn(slot), run_time=0.4)
            t = rider().move_to(va.get_top())
            loop = ArcBetweenPoints(va.get_top() + UP * 0.05, slot.rect.get_left() + LEFT * 0.08, angle=-PI * 0.8)
            self.play(FadeIn(t, scale=0.5), run_time=0.2)
            self.play(MoveAlongPath(t, loop), run_time=1.1)
            bang = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(ERR_C, 6).scale(0.16).move_to(slot.rect)
            self.play(t.animate.shift(LEFT * 0.45).set_color(ERR_C), FadeIn(bang, scale=1.5), run_time=0.5)
            vo.wait_until("and Python reports")
            self.play(FadeIn(err, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("The right address")
            self.play(FadeOut(err), FadeOut(t), run_time=0.4)
            self.play(FadeIn(right, shift=UP * 0.1), run_time=0.6)
            self.play(Indicate(right[1], color=QUESTION_C), run_time=0.8)
            vo.wait_until("The team wrote")
            self.play(FadeIn(quote59, shift=UP * 0.1), run_time=0.7)
            explained.next_to(fourth, RIGHT, buff=0.25)
            new4 = VGroup(mono("4", 24, S.WHITE), label_box(ADDRESSES["D"], S.WHITE, 22),
                          serif("from inside web", 24, S.WHITE), mark_ok(0.28)).arrange(RIGHT, buff=0.25)
            new4.move_to(fourth)
            self.play(FadeOut(fourth), FadeIn(new4), run_time=0.8)
            fourth = new4
            self.wait(vo.remaining())

        # 8 ---------------------------------------------------------------- two footnotes
        X = -3.3
        f_curl = chip("curl localhost:8080 · your Mac", CONTAINER_C, size=20, fill=0.12).move_to([X, 2.4, 0])
        f_door = vdoor("8080", side=LEFT).move_to([X, 1.1, 0])
        f_door.num.next_to(f_door.rect, LEFT, buff=0.1)
        f_sign = chip("publish rule · S04", DOOR_C, size=20, mono_font=False, fill=0.15).next_to(f_door.rect, RIGHT,
                                                                                                buff=0.25)
        f_port = VGroup(person_glyph(S.GREY, 0.7)).move_to([X, -0.05, 0])
        f_plab = sans("porter", 20, S.GREY).next_to(f_port, RIGHT, buff=0.15)
        f_ret = retrieve_box(width=2.8, sub=None).move_to([X, -1.45, 0])
        f_cap = serif("works only because of the publish rule", 24).move_to([X, -2.75, 0])
        mac_wall = Line([X - 2.6, 1.1, 0], [X + 2.6, 1.1, 0], color=LAPTOP_C, stroke_width=2)
        aws_fr = DashedVMobject(RoundedRectangle(width=5.6, height=5.4, corner_radius=0.2, stroke_color=AWS_C_,
                                                 stroke_width=2), num_dashes=60).move_to([3.3, 0.1, 0])
        aws_lab = VGroup(sans("AWS · us-east-1", 20, AWS_C_), milestone("M3", dashed=True)
                         ).arrange(RIGHT, buff=0.2).next_to(aws_fr.get_top(), DOWN, buff=0.18)
        pub = book([("<SERVICE_URL>", "LB addresses")], "public phone book", size=22).move_to([3.3, 0.9, 0])
        lb = aws("aws", "load balancer", None, width=3.3).move_to([3.3, -1.1, 0])
        e9 = chip("see E9", S.GREY, size=20, mono_font=False, fill=0.06).move_to([3.3, -2.15, 0])
        with self.voiceover(SAY[7]) as vo:
            self.play(FadeOut(VGroup(rl, rr, hc, uv, dl, va, srv, d65, slot, bang, lhl, lhr, ans_b, fourth,
                                     *ok_marks, right, quote59)), run_time=0.6)
            self.play(FadeIn(f_curl), FadeIn(f_door), FadeIn(f_ret), FadeIn(f_port), FadeIn(f_plab),
                      run_time=0.8)
            t = rider().move_to(f_curl.get_bottom())
            self.play(FadeIn(t, scale=0.5), run_time=0.2)
            self.play(MoveAlongPath(t, path([f_curl.get_bottom(), f_door.rect.get_center(), f_port.get_top() + UP * 0.1,
                                             f_ret.frame.get_top()])), run_time=1.6)
            vo.wait_until("works only because")
            self.play(FadeIn(f_sign, shift=LEFT * 0.1), FadeIn(f_cap), FadeOut(t), run_time=0.7)
            vo.wait_until("And in Milestone 3")
            self.play(Create(aws_fr), FadeIn(aws_lab), run_time=0.8)
            self.play(FadeIn(pub, shift=DOWN * 0.1), run_time=0.6)
            vo.wait_until("turned the service's name")
            arr = Arrow(pub[0].get_bottom(), lb.frame.get_top(), buff=0.08, color=AWS_C_, stroke_width=3)
            self.play(Indicate(pub.rows[0], color=QUESTION_C), GrowArrow(arr), FadeIn(lb), run_time=1.0)
            self.play(FadeIn(e9), run_time=0.4)
            self.wait(vo.remaining())

        # 9 ---------------------------------------------------------------- one switch
        cfg = code_lines(['RETRIEVE_URL = os.environ.get("CAREONEX_RETRIEVE_URL", "")…'],
                         header="src/voice/careonex_voice/config.py:9", size=22).move_to([0, 2.3, 0])
        agent = tag_box("library", "voice agent", "inside web", LIB_C, width=2.6, fill=0.12).move_to([-4.6, 0.0, 0])
        piv = Dot([-2.3, 0.0, 0], radius=0.09, color=QUESTION_C)
        lever = Line([-2.3, 0, 0], [-1.6, 0.55, 0], color=QUESTION_C, stroke_width=6)
        sw_lab = sans("switch", 20, QUESTION_C).next_to(piv, DOWN, buff=0.2).shift(LEFT * 0.55)
        tgt_a = retrieve_box(width=3.4, sub="http://retrieve:8080").move_to([2.4, 0.75, 0])
        tgt_b = aws("aws", "<SERVICE_URL>", "https:// · the M3 copy", width=3.4, name_size=22).move_to([2.4, -1.05, 0])
        feed = Line(agent.frame.get_right(), piv.get_center(), color=DOOR_C, stroke_width=3)
        to_a = Arrow(lever.get_end(), tgt_a.frame.get_left(), buff=0.06, color=DOOR_C, stroke_width=3)
        lever_b = Line([-2.3, 0, 0], [-1.6, -0.55, 0], color=QUESTION_C, stroke_width=6)
        to_b = Arrow(lever_b.get_end(), tgt_b.frame.get_left(), buff=0.06, color=AWS_C_, stroke_width=3)
        uic = chip("just ui-cloud · M3 · never run in this season", S.GREY, size=20, mono_font=False, fill=0.06)
        uic.move_to([0, -2.85, 0])
        cloud = code_lines(["CAREONEX_RETRIEVE_URL: https://<SERVICE_URL>", "CAREONEX_RETRIEVE_API_KEY: <API_KEY>"],
                           header="docker-compose.cloud.yml:11-14 · web", size=22, colors={0: AWS_C_, 1: AWS_C_})
        cloud.move_to([0, 2.2, 0])
        with self.voiceover(SAY[8]) as vo:
            self.play(FadeOut(VGroup(f_curl, f_door, f_ret, f_port, f_plab, f_sign, f_cap, aws_fr, aws_lab,
                                     pub, lb, arr, e9)), run_time=0.6)
            self.play(FadeIn(agent), Create(feed), FadeIn(piv), Create(lever), FadeIn(sw_lab), run_time=0.8)
            self.play(FadeIn(tgt_a), GrowArrow(to_a), run_time=0.7)
            vo.wait_until("the environment variable")
            self.play(FadeIn(cfg, shift=DOWN * 0.1), run_time=0.7)
            self.play(Indicate(cfg.body, color=QUESTION_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("The cloud Compose file")
            self.play(FadeOut(cfg, shift=UP * 0.1), FadeIn(cloud, shift=UP * 0.1), run_time=0.7)
            vo.wait_until("to point the same agent")
            self.play(Transform(lever, lever_b), FadeOut(to_a), tgt_a.animate.set_opacity(0.35), run_time=0.7)
            self.play(FadeIn(tgt_b), GrowArrow(to_b), run_time=0.7)
            self.play(FadeIn(uic), run_time=0.5)
            self.wait(vo.remaining())
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)
