"""S04 · Plugs and sockets: amd64 (SocketCheck + V-H stations 2 & 6).

1. Inspect: the deploy crate's programs are machine code for one chip family; docker image inspect → linux/amd64,
   a socket badge stamps onto the crate.
2. Two families: x86-64 (Intel, AMD: amd64 · x86_64 · X86_64) and ARM (Apple M, Graviton: arm64 · ARM64).
3. The JSON line "cpuArchitecture": "X86_64" becomes a wall socket; the crate's badge becomes a plug; it fits.
4. A Mac-built crate linux/arm64 rides to the rented machine: spark, exec format error, three blinks. PONDER P1.
5. Answer: arm64 bytes fed to an x86-64 chip → "?"; PURPLE: another copy starts and fails the same way.
6. Two exits: buildx --platform linux/amd64 (a slow emulating gear) or cpuArchitecture ARM64 (GOLD: ~20 % cheaper).
7. Plan vs commit: the M3 task file said ARM64, the commit says X86_64 (built on an x86 cloud machine). M5 decides.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, ERR_C, GUESS_C, LAPTOP_C, LAYER_C, MONEY_C, NARRATION, OK_C, PORT_C, QUESTION_C,
                    TRACK_P1, INSPECT_CMD, chip, course_tag, crate, evidence_tag, inferred, mark_bad, mark_ok,
                    mono, pause_and_ponder, plug, sans, serif, socket, terminal, text_panel, tracker)

SAY = NARRATION["S04"]


def retitle(term: VGroup, s: str) -> VGroup:
    """Swap the kit terminal's 18 pt title for a 20 pt one."""
    t = sans(s, 20, S.GREY)
    if t.width > term.bar.width - 1.2:
        t.scale_to_fit_width(term.bar.width - 1.2)
    t.move_to(term.bar)
    term.submobjects[2] = t
    return term


# ------------------------------------------------------------------ local helpers
def chip_glyph(label: str, color: str = S.WHITE, size: float = 0.9, label_size: float = 20) -> VGroup:
    """A CPU chip: a square with pins on all four sides and a label inside."""
    body = RoundedRectangle(width=size, height=size, corner_radius=0.06, stroke_color=color,
                            stroke_width=3).set_fill(S.GREY_DARKER, 1)
    pins = VGroup()
    n = 4
    for i in range(n):
        f = (i + 0.5) / n - 0.5
        for d in (UP, DOWN):
            pins.add(Line(body.get_center() + d * size / 2 + RIGHT * f * size,
                          body.get_center() + d * (size / 2 + 0.12) + RIGHT * f * size, color=color, stroke_width=2))
        for d in (LEFT, RIGHT):
            pins.add(Line(body.get_center() + d * size / 2 + UP * f * size,
                          body.get_center() + d * (size / 2 + 0.12) + UP * f * size, color=color, stroke_width=2))
    lab = mono(label, label_size, color)
    if lab.width > size - 0.1:
        lab.scale_to_fit_width(size - 0.1)
    lab.move_to(body)
    g = VGroup(pins, body, lab)
    g.body = body
    return g


def gear(radius: float = 0.45, teeth: int = 10, color: str = S.GREY) -> VGroup:
    pts = []
    for i in range(teeth * 2):
        a = i * PI / teeth
        r = radius if i % 2 == 0 else radius * 0.78
        a0, a1 = a - PI / teeth * 0.35, a + PI / teeth * 0.35
        pts += [[r * np.cos(a0), r * np.sin(a0), 0], [r * np.cos(a1), r * np.sin(a1), 0]]
    outer = Polygon(*pts, stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    hole = Circle(radius=radius * 0.28, stroke_color=color, stroke_width=3)
    return VGroup(outer, hole)


def spark(color: str = ERR_C, r: float = 0.45) -> VGroup:
    rays = VGroup(*[Line(ORIGIN, r * np.array([np.cos(a), np.sin(a), 0]), color=color, stroke_width=5)
                    for a in np.linspace(0, TAU, 9)[:-1]])
    return rays


def byte_strip(bytes_: list[str], color: str = S.WHITE, size: float = 20) -> VGroup:
    cells = VGroup()
    for b in bytes_:
        t = mono(b, size, color)
        r = Rectangle(width=0.55, height=0.42, stroke_color=color, stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
        t.move_to(r)
        cells.add(VGroup(r, t))
    return cells.arrange(RIGHT, buff=0)


class SocketCheck(VoiceScene):
    def construct(self):
        trk = tracker(TRACK_P1, "linux/amd64")

        # 1 ---------------------------------------------------------------- inspect: linux/amd64
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), run_time=0.6)
            box = crate("ac215-retrieve:local-marco1", width=4.8, height=1.5, size=20)
            box.move_to([-3.9, 0.2, 0])
            files = VGroup(*[Rectangle(width=0.32, height=0.42, stroke_color=LAYER_C, stroke_width=1.5)
                             .set_fill(LAYER_C, 0.2) for _ in range(4)]).arrange(RIGHT, buff=0.12)
            files.next_to(box, DOWN, buff=0.35)
            self.play(FadeIn(box, shift=RIGHT * 0.3), run_time=0.8)
            files_lab = serif("files", 22, S.GREY).next_to(files, RIGHT, buff=0.2)
            self.play(FadeIn(files, lag_ratio=0.2), FadeIn(files_lab), run_time=0.6)
            vo.wait_until("Its programs are machine code")
            code = byte_strip(["48", "89", "e5", "…"], S.WHITE, 20).next_to(files, DOWN, buff=0.45)
            cpu = chip_glyph("x86-64", S.WHITE, size=1.15).next_to(code, RIGHT, buff=0.55)
            fam = serif("machine code for one chip family", 22, S.GREY).next_to(VGroup(code, cpu), DOWN, buff=0.25)
            self.play(FadeIn(code, shift=DOWN * 0.2), run_time=0.6)
            self.play(FadeIn(cpu), FadeIn(fam), run_time=0.7)
            for cell in code[:3]:
                self.play(cell[1].animate.set_color(OK_C), cell[0].animate.set_stroke(OK_C), run_time=0.25)
            vo.wait_until("Ask Docker")
            term = terminal(["$ docker image inspect ac215-retrieve:local-marco1 \\",
                             "    --format '{{.Os}}/{{.Architecture}}'", ""], title="illustration", size=20)
            retitle(term, "illustration")
            term.move_to([1.7, 2.3, 0])
            exp = evidence_tag("expected").next_to(term, DOWN, buff=0.15).align_to(term, RIGHT)
            self.play(FadeIn(term), run_time=0.7)
            vo.wait_until("our deploy image answers")
            out = mono("linux/amd64", 22, OK_C).move_to(term.rows[2], aligned_edge=LEFT)
            self.play(Write(out), FadeIn(exp), run_time=0.8)
            vo.wait_until("linux, amd sixty-four")
            badge = chip("linux/amd64", OK_C, size=20, fill=0.3)
            badge.move_to(out)
            self.play(badge.animate.next_to(box.frame, RIGHT, buff=0.12), run_time=0.9)
            self.play(Indicate(badge, color=OK_C, scale_factor=1.15), run_time=0.5)
            ct = course_tag("AC215 L2 · 22:46").to_corner(DR, buff=0.56)
            self.play(FadeIn(ct), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- two families
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(box, files, files_lab, code, cpu, fam, term, out, exp, badge, ct)), run_time=0.6)

            def family(title_s, makers, chipname, color, spellings):
                cpu_ = chip_glyph(chipname, color, size=1.1, label_size=22)
                head = serif(title_s, 30, color)
                who = serif(makers, 24, S.GREY)
                top = VGroup(head, who).arrange(DOWN, buff=0.12)
                sp = VGroup(*[VGroup(mono(a, 26, S.WHITE), serif(f"({b})", 22, S.GREY)).arrange(RIGHT, buff=0.15)
                              for a, b in spellings]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
                col = VGroup(top, cpu_, sp).arrange(DOWN, buff=0.4)
                frame = RoundedRectangle(width=5.6, height=4.9, corner_radius=0.2, stroke_color=color,
                                         stroke_width=2).move_to(col)
                g = VGroup(frame, top, cpu_, sp)
                g.top, g.cpu, g.sp, g.frame = top, cpu_, sp, frame
                return g

            x86 = family("x86-64", "Intel · AMD", "x86-64", S.BLUE,
                         [("amd64", "Docker"), ("x86_64", "Linux"), ("X86_64", "ECS")]).move_to([-3.1, -0.3, 0])
            arm = family("ARM", "Apple M chips · AWS Graviton", "arm", S.PURPLE,
                         [("arm64", "Docker"), ("ARM64", "ECS")]).move_to([3.1, -0.3, 0])
            arm.sp.align_to(x86.sp, UP)
            self.play(Create(x86.frame), FadeIn(x86.top), GrowFromCenter(x86.cpu), run_time=0.9)
            vo.wait_until("which Docker calls amd")
            self.play(FadeIn(x86.sp[0], shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("Apple's M chips")
            self.play(Create(arm.frame), FadeIn(arm.top), GrowFromCenter(arm.cpu), run_time=0.9)
            vo.wait_until("which Docker calls arm")
            self.play(FadeIn(arm.sp[0], shift=RIGHT * 0.2), run_time=0.6)
            vo.wait_until("Different spellings")
            self.play(LaggedStart(FadeIn(x86.sp[1:], shift=RIGHT * 0.2), FadeIn(arm.sp[1:], shift=RIGHT * 0.2),
                                  lag_ratio=0.4), run_time=1.0)
            self.play(Indicate(x86.cpu, color=S.BLUE), Indicate(arm.cpu, color=S.PURPLE), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the socket and the plug
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(x86, arm)), run_time=0.6)
            js = text_panel(['"cpu": "4096",', '"memory": "8192",', '"cpuArchitecture": "X86_64",'], size=24,
                            t2c={"X86_64": AWS_C})
            js.move_to([0, 1.9, 0])
            src = sans("express-service.json · line 29", 20, S.GREY).next_to(js, DOWN, buff=0.12)
            self.play(FadeIn(js), FadeIn(src), run_time=0.7)
            vo.wait_until("CPU architecture")
            hl = RoundedRectangle(width=js.rows[2].width + 0.16, height=js.rows[2].height + 0.14, corner_radius=0.05,
                                  stroke_width=0).set_fill(QUESTION_C, 0.25).move_to(js.rows[2])
            self.play(FadeIn(hl), run_time=0.5)
            vo.wait_until("That line is the socket")
            sock = socket("X86_64", AWS_C, size=24).scale(1.4).move_to([2.6, -1.3, 0])
            sock[2].next_to(sock.plate, RIGHT, buff=0.2)
            self.play(TransformFromCopy(js.rows[2], sock), run_time=1.1)
            vo.wait_until("The image's platform is the plug")
            box = crate("ac215-retrieve", width=2.8, height=1.2, size=20).move_to([-4.6, -1.3, 0])
            pl = plug("linux/amd64", LAYER_C, size=24).scale(1.4)
            pl[2].next_to(pl.body, UP, buff=0.3).align_to(pl.body, LEFT)
            pl.next_to(box, RIGHT, buff=0.4)
            cord = Line(box.get_right(), pl.body.get_left(), color=LAYER_C, stroke_width=4)
            unit = VGroup(box, cord, pl)
            self.play(FadeIn(box), Create(cord), FadeIn(pl, shift=RIGHT * 0.2), run_time=0.9)
            vo.wait_until("When they match")
            target = sock.plate.get_center() - (pl[1].get_right() - pl.body.get_center()) + LEFT * 0.12
            self.play(unit.animate.shift(target - pl.body.get_center()), run_time=1.2)
            tick = mark_ok(0.55).next_to(sock[2], RIGHT, buff=0.3)
            runs = serif("the box runs", 28, OK_C).next_to(sock.plate, DOWN, buff=0.35)
            self.play(Create(tick), FadeIn(runs), sock.plate.animate.set_stroke(OK_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the Mac-built crate: exec format error
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(js, src, hl, unit, tick, runs, sock)), run_time=0.6)
            vo.wait_until("Suppose your Mac")
            mac = RoundedRectangle(width=3.0, height=1.7, corner_radius=0.12, stroke_color=LAPTOP_C, stroke_width=2.5)
            base = Line(mac.get_corner(DL) + LEFT * 0.2 + DOWN * 0.12, mac.get_corner(DR) + RIGHT * 0.2 + DOWN * 0.12,
                        color=LAPTOP_C, stroke_width=4)
            mac_lab = sans("MAC · APPLE M", 20, S.GREY).next_to(base, DOWN, buff=0.12)
            macg = VGroup(mac, base, mac_lab).move_to([-4.7, 0.6, 0])
            self.play(FadeIn(macg), run_time=0.6)
            box2 = crate("ac215-retrieve", width=2.6, height=0.8, size=20).move_to(mac)
            b2 = chip("linux/arm64", S.PURPLE, size=20, fill=0.3).next_to(box2, UP, buff=0.08)
            arm_box = VGroup(box2, b2)
            self.play(FadeIn(arm_box, scale=0.8), run_time=0.7)
            shelf = RoundedRectangle(width=3.0, height=1.4, corner_radius=0.1, stroke_color=AWS_C, stroke_width=2.5)
            shelf.move_to([-0.6, 0.6, 0])
            shelf_lab = sans("ECR SHELF", 20, AWS_C).next_to(shelf, UP, buff=0.1)
            belt1 = Arrow(mac.get_right(), shelf.get_left(), buff=0.1, color=PORT_C, stroke_width=4)
            self.play(FadeIn(shelf), FadeIn(shelf_lab), GrowArrow(belt1), run_time=0.6)
            self.play(arm_box.animate.move_to(shelf), run_time=1.0)
            vo.wait_until("AWS rents the machine")
            outline = DashedVMobject(RoundedRectangle(width=3.2, height=2.2, corner_radius=0.15), num_dashes=46)
            outline.set_stroke(AWS_C, 2.5).move_to([4.3, 0.6, 0])
            olab = VGroup(sans("the machine AWS rents", 20, AWS_C), mono("X86_64", 20, AWS_C)
                          ).arrange(RIGHT, buff=0.2).next_to(outline, UP, buff=0.1)
            belt2 = Arrow(shelf.get_right(), outline.get_left(), buff=0.1, color=PORT_C, stroke_width=4)
            self.play(Create(outline), FadeIn(olab), GrowArrow(belt2), run_time=0.9)
            self.play(arm_box.animate.move_to(outline), run_time=1.0)
            vo.wait_until("the task never starts")
            err = mono("exec format error", 28, ERR_C).next_to(outline, DOWN, buff=0.35)
            count = VGroup()
            for k in range(3):
                sp = spark().move_to(outline.get_center() + RIGHT * 1.05)
                self.play(FadeIn(sp, scale=0.3), outline.animate.set_stroke(ERR_C), run_time=0.3)
                if k == 0:
                    self.play(FadeIn(err), run_time=0.3)
                self.play(FadeOut(sp), outline.animate.set_stroke(opacity=0.1), arm_box.animate.set_opacity(0.15),
                          run_time=0.35)
                x = mark_bad(0.22).move_to([3.4 + 0.5 * k, -1.6, 0])
                count.add(x)
                self.play(FadeIn(x), run_time=0.15)
                if k < 2:
                    self.play(outline.animate.set_stroke(AWS_C, opacity=1), arm_box.animate.set_opacity(1),
                              run_time=0.4)
            vo.wait_until("Its last words")
            self.play(Indicate(err, color=ERR_C, scale_factor=1.15), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        card = pause_and_ponder(self, "Your Mac builds the image and pushes it.\n"
                                      "The task never starts: exec format error. Why?", seconds=8)

        # 5 ---------------------------------------------------------------- why: wrong family
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(card), FadeOut(VGroup(macg, shelf, shelf_lab, belt1, belt2, outline, olab, arm_box,
                                                    err, count)), run_time=0.6)
            pl = plug("linux/arm64", S.PURPLE, size=24).move_to([-5.3, 1.2, 0])
            sock = socket("X86_64", AWS_C, size=24).move_to([-3.0, 1.2, 0])
            sock[2].next_to(sock.plate, RIGHT, buff=0.15)
            self.play(FadeIn(pl), FadeIn(sock), run_time=0.7)
            self.play(pl.animate.shift(RIGHT * 0.4), run_time=0.6)
            xx = mark_bad(0.4).move_to(VGroup(pl, sock).get_center() + UP * 0.9)
            self.play(FadeIn(xx, scale=1.5), run_time=0.4)
            vo.wait_until("The very first instruction")
            strip_ = byte_strip(["fd", "7b", "bf", "a9", "…"], S.PURPLE, 20).move_to([1.0, 1.2, 0])
            strip_lab = VGroup(serif("arm64 instruction bytes", 22, S.GREY), evidence_tag("illustrative")
                               ).arrange(RIGHT, buff=0.2).next_to(strip_, UP, buff=0.2)
            cpu = chip_glyph("x86-64", S.BLUE, size=1.1, label_size=22).move_to([4.9, 1.2, 0])
            self.play(FadeIn(strip_), FadeIn(strip_lab), FadeIn(cpu), run_time=0.7)
            first = strip_[0].copy()
            self.play(first.animate.move_to(cpu.body), run_time=0.9)
            q = sans("?", 48, ERR_C).next_to(cpu, DOWN, buff=0.25)
            self.play(FadeOut(first), FadeIn(q, scale=1.6), cpu.body.animate.set_stroke(ERR_C), run_time=0.6)
            vo.wait_until("so Linux refuses")
            refuse = mono("exec format error", 24, ERR_C).next_to(q, LEFT, buff=0.5)
            self.play(FadeIn(refuse), run_time=0.6)
            vo.wait_until("AWS starts another copy")
            tasks = VGroup()
            for k in range(3):
                o = DashedVMobject(RoundedRectangle(width=1.6, height=1.0, corner_radius=0.1), num_dashes=24)
                o.set_stroke(AWS_C, 2.5).move_to([-4.6 + 2.0 * k, -1.5, 0])
                tasks.add(o)
            for o in tasks:
                self.play(Create(o), run_time=0.35)
                self.play(o.animate.set_stroke(ERR_C), run_time=0.2)
                self.play(o.animate.set_stroke(opacity=0.25), run_time=0.2)
            note = VGroup(inferred(size=20),
                          serif("a new task starts and fails the same way; on a first create it keeps trying;", 22,
                                GUESS_C),
                          serif("on an update the deploy is rolled back (S13)", 22, GUESS_C)
                          ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            note.next_to(tasks, DOWN, buff=0.3).align_to(tasks, LEFT)
            src = evidence_tag("notes", "README.md:109-110, 436").next_to(tasks, RIGHT, buff=0.4)
            self.play(FadeIn(note), FadeIn(src), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- two ways out
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(pl, sock, xx, strip_, strip_lab, cpu, first, q, refuse, tasks, note, src)),
                      run_time=0.6)
            mac = RoundedRectangle(width=2.2, height=1.3, corner_radius=0.1, stroke_color=LAPTOP_C, stroke_width=2.5)
            macl = sans("YOUR MAC", 20, S.GREY).next_to(mac, DOWN, buff=0.1)
            macg = VGroup(mac, macl).move_to([0, -2.4, 0])
            fork_l = Arrow(mac.get_top(), [-3.4, -0.4, 0], buff=0.1, color=S.GREY, stroke_width=4)
            fork_r = Arrow(mac.get_top(), [3.4, -0.4, 0], buff=0.1, color=S.GREY, stroke_width=4)
            exits = sans("TWO WAYS OUT", 22, QUESTION_C).move_to([0, 2.6, 0])
            self.play(FadeIn(macg), FadeIn(exits), GrowArrow(fork_l), GrowArrow(fork_r), run_time=0.8)
            vo.wait_until("Rebuild for amd")
            lt = serif("rebuild for amd64", 28, S.BLUE)
            lc = VGroup(mono("docker buildx build", 22, S.WHITE), mono("--platform linux/amd64 …", 22, S.WHITE)
                        ).arrange(DOWN, buff=0.08)
            lcol = VGroup(lt, lc).arrange(DOWN, buff=0.15).move_to([-3.4, 1.85, 0])
            self.play(FadeIn(lcol, shift=UP * 0.2), run_time=0.8)
            vo.wait_until("On a Mac that emulates")
            g = gear(0.42).move_to([-5.0, 0.75, 0])
            interp = VGroup(byte_strip(["48", "89", "e5"], S.BLUE, 20), Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0,
                                                                            color=S.GREY, stroke_width=3),
                            byte_strip(["fd", "7b", "bf"], S.PURPLE, 20)).arrange(RIGHT, buff=0.15)
            interp.next_to(g, RIGHT, buff=0.3)
            slow = chip("emulated · slow", ERR_C, size=20, mono_font=False, fill=0.1).next_to(VGroup(g, interp), DOWN,
                                                                                               buff=0.2)
            for c in interp[2]:
                c.set_opacity(0)
            self.play(FadeIn(g), FadeIn(interp[0]), FadeIn(interp[1]), FadeIn(slow), run_time=0.6)
            for k in range(3):
                self.play(Rotate(g, -PI / 3, rate_func=linear), interp[0][k][1].animate.set_color(QUESTION_C),
                          run_time=0.7)
                self.play(Rotate(g, -PI / 6, rate_func=linear), interp[2][k].animate.set_opacity(1), run_time=0.4)
            vo.wait_until("Or change the socket")
            rt = serif("change the socket", 28, S.PURPLE)
            rc = mono('"cpuArchitecture": "ARM64"', 22, S.WHITE)
            rcol = VGroup(rt, rc).arrange(DOWN, buff=0.15).move_to([3.4, 1.85, 0])
            self.play(FadeIn(rcol, shift=UP * 0.2), Rotate(g, -PI / 3, rate_func=linear), run_time=0.8)
            vo.wait_until("Those tasks are about twenty")
            gold = chip("about 20 % cheaper", MONEY_C, size=22, mono_font=False, fill=0.2).move_to([3.4, 0.75, 0])
            self.play(FadeIn(gold, scale=1.2), Rotate(g, -PI / 3, rate_func=linear), run_time=0.8)
            vo.wait_until("but they need")
            need = chip("needs an arm64 image", S.PURPLE, size=22, mono_font=False, fill=0.1).next_to(gold, DOWN,
                                                                                                     buff=0.2)
            src = evidence_tag("notes", "README.md:76-77").move_to([3.9, -3.2, 0])
            self.play(FadeIn(need), FadeIn(src), Rotate(g, -PI / 3, rate_func=linear), run_time=0.8)
            self.play(Rotate(g, -PI / 2, rate_func=linear), run_time=max(0.3, vo.remaining() - 0.2))

        # 7 ---------------------------------------------------------------- plan vs commit
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(macg, exits, fork_l, fork_r, lcol, g, interp, slow, rcol, gold, need, src)),
                      run_time=0.6)
            head = sans("PLAN VS COMMIT", 24, QUESTION_C).move_to([0, 2.7, 0])
            self.play(FadeIn(head), run_time=0.5)

            def card_(title_s, color, lines, src_s):
                t = sans(title_s, 22, color)
                body = VGroup(*lines).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
                s = VGroup(*[sans(x, 20, S.GREY) for x in src_s.split("\n")]).arrange(DOWN, buff=0.06,
                                                                                      aligned_edge=LEFT)
                inner = VGroup(t, body, s).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
                if inner.width > 5.9:
                    inner.scale_to_fit_width(5.9)
                bg = RoundedRectangle(width=6.25, height=3.8, corner_radius=0.15, stroke_color=color,
                                      stroke_width=2.5).set_fill(S.GREY_DARKER, 0.6)
                inner.move_to(bg)
                return VGroup(bg, inner)

            vo.wait_until("The plan you were given")
            plan = card_("THE PLAN · M3 TASK FILE", S.PURPLE,
                         [serif("“On a Mac it prints", 26), mono("linux/arm64", 26, S.PURPLE),
                          serif("… Use ARM64.”", 26)],
                         "docs/milestone3/team-tasks/\n2-deployment-ecs-express.md:134-139").move_to([-3.25, 0.4, 0])
            self.play(FadeIn(plan, shift=RIGHT * 0.2), run_time=0.9)
            vo.wait_until("The file that shipped")
            ship = card_("WHAT SHIPPED · THE COMMIT", S.BLUE,
                         [mono('"cpuArchitecture": "X86_64"', 22, AWS_C),
                          serif("“built on an x86 machine (like the", 22),
                          serif("cloud machine this image was built on)”", 22)],
                         "deploy/retrieve/README.md:111").move_to([3.25, 0.4, 0])
            self.play(FadeIn(ship, shift=LEFT * 0.2), run_time=0.9)
            vo.wait_until("Both are right")
            t1 = mark_ok(0.4).next_to(plan, DOWN, buff=0.2)
            t2 = mark_ok(0.4).next_to(ship, DOWN, buff=0.2)
            self.play(Create(t1), Create(t2), run_time=0.6)
            vo.wait_until("Milestone 5")
            foot = serif("not an error: a plan that changed with the build machine · M5 decides", 26, S.GREY)
            foot.next_to(VGroup(t1, t2), DOWN, buff=0.25).set_x(0)
            ct = course_tag("AC215 L2 · 22:46").to_corner(DR, buff=0.56)
            self.play(FadeIn(foot), FadeIn(ct), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.8)
