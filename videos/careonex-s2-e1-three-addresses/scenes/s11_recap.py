"""S11 · Recap: three addresses, one request.

1. V-A at full size, every hop with its icon: loopback door + porter, Compose phone book, padlock, public phone book,
   load balancer 443, key reader, FARGATE TASK (deleted 11-26). No tracker in this scene.
2. Trip A replay: terminal -> loopback door 8080 -> porter -> retrieve 8080 -> process badge glows.
3. Trip B replay: voice agent -> phone book -> retrieve 8080 -> the same badge glows.
4. Trip C replay: padlock -> public phone book -> 443 -> seal breaks -> key reader -> Fargate retrieve; another badge.
5. Line 4: the U-turn inside web, empty door, "localhost = web itself".
6. Card "five words and two guards" with icons.
7. "Test yourself" card: the eight questions grouped; footer.
8. "See you in" chips E3 / E4 / E6 / E9; ribbon stamp 49d9253 · 11-23 · Conny on door 8080; fade out.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ADDRESSES, AWS_C_, CONTAINER_C, DOOR_C, ENVELOPE_C, ERR_C, LAPTOP_C, LIB_C, NARRATION,
                    OK_C_, QUESTION_C, aws_area, bouncer, chip, deleted_stamp, dim, door, double_line, envelope_glyph,
                    fargate_task, mono, padlock, phone_book, porter, retrieve_box, sans, serif, stamp, tag_box,
                    terminal)

SAY = NARRATION["S11"]


def query_token(sealed: bool = False) -> VGroup:
    """The YELLOW question token carrying a tiny envelope (optionally padlocked). Attribute .lock."""
    d = Circle(radius=0.19, stroke_width=0).set_fill(QUESTION_C, 1)
    e = envelope_glyph(width=0.22).move_to(d)
    g = VGroup(d, e)
    g.lock = None
    if sealed:
        lk = padlock(size=0.2, color=S.GOLD).next_to(d, UR, buff=-0.08)
        g.add(lk)
        g.lock = lk
    return g.set_z_index(6)


def address_label(text: str, color: str = DOOR_C, size: float = 22) -> VGroup:
    t = mono(text, size, color)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.22, corner_radius=0.08,
                          stroke_color=color, stroke_width=2).set_fill(color, 0.12)
    bg.move_to(t)
    return VGroup(bg, t)


def web_simple(width: float = 3.4, height: float = 1.8) -> VGroup:
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=CONTAINER_C,
                             stroke_width=2.5).set_fill(CONTAINER_C, 0.06)
    head = VGroup(sans("CONTAINER", 20, CONTAINER_C), mono("web", 24)).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
    head.next_to(frame.get_corner(UL), DR, buff=0.12)
    lib = tag_box("library", "voice agent", None, LIB_C, width=2.2, fill=0.12)
    lib.next_to(frame.get_corner(DR), UL, buff=0.15)
    g = VGroup(frame, head, lib)
    g.frame, g.lib = frame, lib
    return g


def ride(scene, mob, points, run_time=1.4):
    path = VMobject().set_points_as_corners([np.array(p, dtype=float) for p in points])
    mob.move_to(points[0])
    scene.play(MoveAlongPath(mob, path), run_time=run_time, rate_func=smooth)


def trace(points, color=DOOR_C, opacity=0.35):
    return VMobject().set_points_as_corners([np.array(p, dtype=float) for p in points]).set_fill(
        opacity=0).set_stroke(color, 2, opacity=opacity)


def glow(scene, badge, frame, color=CONTAINER_C):
    scene.play(badge.bg.animate.set_fill(color, 0.9), frame.animate.set_fill(color, 0.3), run_time=0.5)
    scene.play(Indicate(badge, color=S.WHITE, scale_factor=1.15), run_time=0.6)
    scene.play(badge.bg.animate.set_fill(color, 0.2), frame.animate.set_fill(color, 0.06), run_time=0.4)


class RecapAndTest(VoiceScene):
    def construct(self):
        # ---------------------------------------------------------------- the V-A layout, every hop named
        lap = RoundedRectangle(width=7.5, height=5.4, corner_radius=0.2, stroke_color=LAPTOP_C, stroke_width=2.5)
        lap.move_to([-2.8, -0.15, 0])
        lap_lab = sans("YOUR MAC", 20, LAPTOP_C).next_to(lap.get_corner(UL), DR, buff=0.12)
        term = terminal(["$ curl ...   "], title="terminal", size=20, width=2.5)
        term.next_to(lap_lab, DOWN, buff=0.18).align_to(lap_lab, LEFT)
        ldoor = door("8080", height=0.56, sign=True).move_to([-3.1, 1.35, 0])
        ldoor_lab = serif("loopback door", 20, DOOR_C).next_to(ldoor.num, DOWN, buff=0.04)
        prt = porter(0.7).next_to(ldoor.rect, RIGHT, buff=0.25).shift(DOWN * 0.05)
        ret = retrieve_box(width=2.4, sub=None).move_to([-0.2, -0.75, 0])
        rdoor = door("8080", height=0.56).next_to(ret.frame, LEFT, buff=0.0)
        rdoor.num.next_to(rdoor.rect, DOWN, buff=0.05)
        pid = chip("process", CONTAINER_C, size=20, fill=0.2).next_to(ret.frame, UP, buff=0.08).align_to(ret.frame,
                                                                                                         RIGHT)
        web = web_simple().move_to([-4.6, -1.65, 0])
        cbook = phone_book([("retrieve", "its IP")], title_="compose phone book", size=20)
        cbook.move_to([-1.0, -2.05, 0])

        aws = aws_area(width=4.9, height=5.4).move_to([4.05, -0.15, 0])
        pbook = phone_book([("<SERVICE_URL>", "LB")], title_="public phone book", size=20)
        pbook.move_to([4.05, 1.72, 0])
        lb = tag_box("aws", "load balancer", None, AWS_C_, width=2.2, fill=0.08, name_size=22).move_to([2.65, 0.7, 0])
        d443 = door("443", height=0.56).next_to(lb.frame, LEFT, buff=0.0)
        far = fargate_task(width=2.4).move_to([5.25, -0.6, 0])
        fdoor = door("8080", height=0.5).next_to(far.box.frame, LEFT, buff=0.0)
        keyr = chip("key?", ENVELOPE_C, size=20, fill=0.08).next_to(fdoor.rect, LEFT, buff=0.12)
        fpid = chip("another process", CONTAINER_C, size=20, fill=0.2).next_to(far.outline, DOWN, buff=0.08)
        fpid.align_to(far.outline, RIGHT)
        dele = deleted_stamp(size=20).next_to(fpid, DOWN, buff=0.1)

        local = VGroup(lap, lap_lab, term, ret, rdoor, pid, web)
        cloud = VGroup(aws, lb, d443, far, fdoor)
        icons = [VGroup(ldoor, ldoor_lab), prt, cbook, pbook, keyr, fpid, dele]

        def top_label(text, color=DOOR_C):
            return address_label(text, color=color).move_to([0, 3.15, 0])

        def bottom_label(text, color=S.WHITE):
            return serif(text, 24, color).move_to([0, -3.2, 0])

        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(local, lag_ratio=0.05), FadeIn(cloud, lag_ratio=0.05), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(i, scale=0.8) for i in icons], lag_ratio=0.25), run_time=2.0)
            self.wait(vo.remaining())

        # ---------------------------------------------------------------- trip A
        with self.voiceover(SAY[1]) as vo:
            labA = top_label(ADDRESSES["A"])
            self.play(FadeIn(labA, shift=DOWN * 0.1), run_time=0.5)
            tok = query_token().move_to(term.get_right())
            self.play(FadeIn(tok, scale=0.5), run_time=0.3)
            vo.wait_until("through the laptop's loopback door")
            ptsA1 = [term.get_right(), [ldoor.rect.get_left()[0] - 0.25, term.get_y(), 0],
                     [ldoor.rect.get_left()[0] - 0.25, ldoor.rect.get_y(), 0], ldoor.rect.get_center()]
            ride(self, tok, ptsA1, run_time=1.2)
            self.play(ldoor.rect.animate.set_fill(DOOR_C, 0.6), run_time=0.3)
            vo.wait_until("which the publish rule")
            rule = chip('"127.0.0.1:8080:8080"', DOOR_C, size=20, fill=0.12).next_to(ldoor_lab, DOWN, buff=0.12)
            self.play(FadeIn(rule, shift=RIGHT * 0.1), run_time=0.5)
            vo.wait_until("Docker's porter")
            self.play(Indicate(prt, color=S.WHITE), run_time=0.6)
            ptsA2 = [ldoor.rect.get_center(), prt.get_center(), [prt.get_x(), rdoor.rect.get_y(), 0],
                     rdoor.rect.get_center()]
            ride(self, tok, ptsA2, run_time=1.2)
            self.play(rdoor.rect.animate.set_fill(DOOR_C, 0.6), run_time=0.3)
            vo.wait_until("and the retrieve process")
            self.play(tok.animate.move_to(ret.frame.get_center()), run_time=0.4)
            ansA = bottom_label("answered by: the retrieve process on your laptop")
            self.play(FadeIn(ansA, shift=UP * 0.1), run_time=0.4)
            glow(self, pid, ret.frame)
            trA = trace(ptsA1 + ptsA2[1:])
            self.add(trA)
            self.play(FadeOut(tok), ldoor.rect.animate.set_fill(DOOR_C, 0.25), rdoor.rect.animate.set_fill(DOOR_C, 0.25),
                      run_time=0.3)
            self.wait(vo.remaining())

        # ---------------------------------------------------------------- trip B
        with self.voiceover(SAY[2]) as vo:
            labB = top_label(ADDRESSES["B"])
            self.play(FadeOut(labA), FadeOut(ansA), FadeIn(labB, shift=DOWN * 0.1), run_time=0.5)
            tok = query_token().move_to(web.lib.get_center())
            self.play(FadeIn(tok, scale=0.5), run_time=0.3)
            vo.wait_until("a page in the Compose")
            ptsB1 = [web.lib.get_center(), [cbook.get_left()[0] - 0.15, web.lib.get_y(), 0], cbook.rows[0].get_center()]
            ride(self, tok, ptsB1, run_time=0.9)
            self.play(Indicate(cbook.rows[0], color=DOOR_C), run_time=0.6)
            vo.wait_until("straight to retrieve's")
            ptsB2 = [cbook.rows[0].get_center(), [rdoor.rect.get_x(), cbook.get_top()[1] + 0.1, 0],
                     rdoor.rect.get_center()]
            ride(self, tok, ptsB2, run_time=0.9)
            self.play(rdoor.rect.animate.set_fill(DOOR_C, 0.6), run_time=0.3)
            vo.wait_until("The same process")
            self.play(tok.animate.move_to(ret.frame.get_center()), run_time=0.4)
            ansB = bottom_label("answered by: the same process")
            self.play(FadeIn(ansB, shift=UP * 0.1), run_time=0.4)
            glow(self, pid, ret.frame)
            trB = trace(ptsB1 + ptsB2[1:])
            self.add(trB)
            self.play(FadeOut(tok), rdoor.rect.animate.set_fill(DOOR_C, 0.25), run_time=0.3)
            self.wait(vo.remaining())

        # ---------------------------------------------------------------- trip C
        with self.voiceover(SAY[3]) as vo:
            labC = top_label(ADDRESSES["C"])
            self.play(FadeOut(labB), FadeOut(ansB), FadeIn(labC, shift=DOWN * 0.1), run_time=0.5)
            tok = query_token(sealed=True).move_to(term.get_top())
            self.play(FadeIn(tok, scale=0.5), run_time=0.3)
            vo.wait_until("a public name")
            ptsC1 = [term.get_top(), [term.get_x(), 2.7, 0], [pbook.get_left()[0] - 0.2, 2.7, 0],
                     pbook.rows[0].get_center()]
            ride(self, tok, ptsC1, run_time=1.4)
            self.play(Indicate(pbook.rows[0], color=DOOR_C), run_time=0.5)
            vo.wait_until("a sealed envelope")
            ptsC2 = [pbook.rows[0].get_center(), [d443.rect.get_x(), pbook.get_bottom()[1] - 0.15, 0],
                     d443.rect.get_center()]
            ride(self, tok, ptsC2, run_time=0.8)
            lock = tok.lock
            tok.remove(lock)
            self.play(lock.animate.shift(UP * 0.4 + RIGHT * 0.3).rotate(0.8).set_opacity(0),
                      d443.rect.animate.set_fill(DOOR_C, 0.6), Flash(d443.rect, color=S.GOLD), run_time=0.6)
            self.remove(lock)
            vo.wait_until("and a key at the door")
            ptsC3 = [d443.rect.get_center(), [lb.frame.get_x(), lb.frame.get_bottom()[1] - 0.3, 0],
                     [fdoor.rect.get_x() - 0.45, lb.frame.get_bottom()[1] - 0.3, 0],
                     [fdoor.rect.get_x() - 0.45, fdoor.rect.get_y(), 0], fdoor.rect.get_center()]
            ride(self, tok, ptsC3, run_time=1.2)
            self.play(Indicate(keyr, color=OK_C_), keyr.bg.animate.set_stroke(OK_C_), run_time=0.6)
            vo.wait_until("A different process")
            self.play(tok.animate.move_to(far.box.frame.get_center()), run_time=0.4)
            ansC = bottom_label("answered by: a different process, on a Fargate task")
            self.play(FadeIn(ansC, shift=UP * 0.1), run_time=0.4)
            glow(self, fpid, far.box.frame)
            vo.wait_until("the same recipe")
            self.play(Indicate(dele, color=ERR_C), run_time=0.6)
            trC = trace(ptsC1 + ptsC2[1:] + ptsC3[1:])
            self.add(trC)
            self.play(FadeOut(tok), d443.rect.animate.set_fill(DOOR_C, 0.25), run_time=0.3)
            self.wait(vo.remaining())

        # ---------------------------------------------------------------- line 4: web itself
        with self.voiceover(SAY[4]) as vo:
            labD = top_label(ADDRESSES["D"] + "  ·  from inside web", color=ERR_C)
            self.play(FadeOut(labC), FadeOut(ansC), FadeIn(labD, shift=DOWN * 0.1), run_time=0.5)
            tok = query_token().move_to(web.lib.get_center())
            self.play(FadeIn(tok, scale=0.5), run_time=0.3)
            ghost = DashedVMobject(RoundedRectangle(width=0.34, height=0.48, corner_radius=0.05, stroke_color=ERR_C,
                                                    stroke_width=2), num_dashes=12)
            ghost.move_to(web.frame.get_corner(UR) + np.array([-0.35, -0.45, 0]))
            loop = ArcBetweenPoints(web.lib.get_top() + UP * 0.02, ghost.get_left() + LEFT * 0.05, angle=-PI * 0.9)
            tok.move_to(loop.get_start())
            self.play(MoveAlongPath(tok, loop), FadeIn(ghost), run_time=1.0)
            vo.wait_until("that is web itself")
            itself = mono("localhost = web itself", 22, ENVELOPE_C).move_to([0, -3.2, 0])
            self.play(FadeIn(itself, shift=UP * 0.1), web.frame.animate.set_stroke(ERR_C), run_time=0.5)
            vo.wait_until("Nobody is home")
            bang = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(ERR_C, 6).scale(0.14).move_to(ghost)
            self.play(tok.animate.shift(LEFT * 0.3).set_color(ERR_C), FadeIn(bang, scale=1.5), run_time=0.5)
            self.play(Wiggle(ghost), run_time=0.6)
            self.wait(vo.remaining())
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)

        # ---------------------------------------------------------------- five words and two guards
        with self.voiceover(SAY[5]) as vo:
            head = sans("FIVE WORDS · TWO GUARDS", 26, S.WHITE).move_to([0, 2.9, 0])
            self.play(FadeIn(head), run_time=0.4)
            # icons for the five words
            ic_proc = chip("PID 1", CONTAINER_C, size=20, fill=0.3)
            ic_port = VGroup(door("8080", height=0.5), VGroup(mono("127.0.0.1", 20, DOOR_C), mono(":8080:8080", 20, DOOR_C)
                                                              ).arrange(DOWN, buff=0.04)).arrange(DOWN, buff=0.1)
            ic_req = envelope_glyph(width=0.7)
            ic_name = phone_book([("retrieve", "IP")], title_="names", size=20)
            l1 = Arrow(LEFT * 0.6, RIGHT * 0.6, buff=0, color=DOOR_C, stroke_width=3, tip_length=0.15)
            l2 = double_line(LEFT * 0.6, RIGHT * 0.6, gap=0.06)
            l3 = Line(LEFT * 0.6, RIGHT * 0.6, color=AWS_C_, stroke_width=9)
            ic_conn = VGroup(l1, l2, l3).arrange(DOWN, buff=0.18)
            names = ["process", "port", "request", "name", "connection"]
            iconsW = [ic_proc, ic_port, ic_req, ic_name, ic_conn]
            cols = VGroup()
            for n, ic in zip(names, iconsW):
                w = chip(n, DOOR_C, size=26, fill=0.2)
                box = Rectangle(width=0.1, height=1.4, stroke_width=0).set_fill(opacity=0)
                ic.move_to(box)
                cols.add(VGroup(w, VGroup(box, ic)).arrange(DOWN, buff=0.2))
            cols.arrange(RIGHT, buff=0.4, aligned_edge=UP).move_to([0, 1.2, 0])
            if cols.width > 12.6:
                cols.scale_to_fit_width(12.6)
            vo.wait_until("process, port")
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.15) for c in cols], lag_ratio=0.35), run_time=2.6)
            vo.wait_until("Two guards")
            fences_ic = VGroup(door("8765", height=0.5, sign=True), bouncer(0.8),
                               chip("key?", ENVELOPE_C, size=20, fill=0.08)).arrange(RIGHT, buff=0.35)
            seal_ic = padlock(size=0.5, color=S.GOLD)
            gF = VGroup(chip("fences", ENVELOPE_C, size=26, fill=0.1), fences_ic).arrange(DOWN, buff=0.2)
            gS = VGroup(chip("seal", ENVELOPE_C, size=26, fill=0.1), seal_ic).arrange(DOWN, buff=0.3)
            guards = VGroup(gF, gS).arrange(RIGHT, buff=1.4, aligned_edge=UP).move_to([0, -1.55, 0])
            self.play(FadeIn(gF, shift=UP * 0.15), run_time=0.7)
            self.play(FadeIn(gS, shift=UP * 0.15), run_time=0.6)
            vo.wait_until("Later episodes")
            later = serif("later episodes point back here", 24, S.GREY).move_to([0, -3.15, 0])
            self.play(FadeIn(later), run_time=0.5)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(head, cols, guards, later)), run_time=0.6)

        # ---------------------------------------------------------------- test yourself
        with self.voiceover(SAY[6]) as vo:
            qs = [("process", "1. Which process is behind door 8080, and what starts it?"),
                  ("port", '2. Read "127.0.0.1:8080:8080" token by token. What would "8080:8080" change?'),
                  ("request", "3. Write the first line, two headers and the body of the voice tool's request."),
                  ("request", "4. 422, 401, 403, 502, HTML 503: who answered each, whose mistake?"),
                  ("name", "5. Why does http://retrieve:8080 work in web but fail on your Mac?"),
                  ("connection", "6. Which connection opens first, lives longest, comes once per lookup?"),
                  ("fences", "7. Two fences guard the bridge. Which stranger does each one stop?"),
                  ("connection", "8. Which box is the frontend, the backend, the backend's backend?")]
            rows = VGroup()
            for grp, q in qs:
                col = ENVELOPE_C if grp == "fences" else DOOR_C
                g = sans(grp.upper(), 20, col)
                gbox = VGroup(Rectangle(width=1.9, height=0.4, stroke_width=0).set_fill(opacity=0), g)
                g.move_to(gbox[0]).align_to(gbox[0], LEFT)
                rows.add(VGroup(gbox, serif(q, 22)).arrange(RIGHT, buff=0.15))
            rows.arrange(DOWN, buff=0.17, aligned_edge=LEFT)
            if rows.width > 12.2:
                rows.scale_to_fit_width(12.2)
            thead = sans("TEST YOURSELF", 26, QUESTION_C)
            foot = serif("answers + commands: exercises.md · all free in mock mode · stop with just down", 22, S.GREY)
            inner = VGroup(thead, rows, foot).arrange(DOWN, buff=0.28)
            bg = RoundedRectangle(width=min(inner.width + 0.5, 13.0), height=inner.height + 0.4, corner_radius=0.14,
                                  stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            card = VGroup(bg, inner)
            inner.move_to(bg)
            card.move_to(ORIGIN)
            self.play(FadeIn(bg), FadeIn(thead), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.15) for r in rows], lag_ratio=0.2), run_time=2.4)
            vo.wait_until("The answers")
            self.play(FadeIn(foot, shift=UP * 0.1), run_time=0.6)
            self.wait(vo.remaining())
        self.play(FadeOut(card), run_time=0.6)

        # ---------------------------------------------------------------- see you in
        with self.voiceover(SAY[7]) as vo:
            head = sans("SEE YOU IN", 24, S.GREY).move_to([0, 2.7, 0])
            eps = [("E3", "the WebSocket's messages"), ("E4", "the request inside retrieve"),
                   ("E6", "how Compose builds this network"), ("E9", "the sealed envelope, hop by hop")]
            chips_ = VGroup(*[VGroup(chip(e, DOOR_C, size=24, fill=0.2), serif(t, 24)).arrange(RIGHT, buff=0.25)
                              for e, t in eps]).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([-1.6, 0.6, 0])
            self.play(FadeIn(head), FadeIn(chips_[0], shift=RIGHT * 0.15), run_time=0.6)
            vo.wait_until("episode four follows")
            self.play(FadeIn(chips_[1], shift=RIGHT * 0.15), run_time=0.5)
            vo.wait_until("episode six shows")
            self.play(FadeIn(chips_[2], shift=RIGHT * 0.15), run_time=0.5)
            vo.wait_until("episode nine walks")
            self.play(FadeIn(chips_[3], shift=RIGHT * 0.15), run_time=0.5)
            vo.wait_until("And remember")
            fd = door("8080", height=0.9, sign=True).move_to([4.1, 0.75, 0])
            self.play(FadeIn(fd, scale=0.8), run_time=0.5)
            rib = stamp("49d9253 · 11-23", "Conny", "", size=22).next_to(fd, DOWN, buff=0.45)
            self.play(FadeIn(rib, scale=1.4), run_time=0.6)
            self.play(Indicate(rib, color=S.WHITE), fd.rect.animate.set_fill(DOOR_C, 0.6), run_time=0.8)
            closed = serif("you closed this door yourself", 24, DOOR_C).move_to([0, -2.4, 0])
            self.play(FadeIn(closed, shift=UP * 0.1), run_time=0.5)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(head, chips_, fd, rib, closed)), run_time=1.0)
