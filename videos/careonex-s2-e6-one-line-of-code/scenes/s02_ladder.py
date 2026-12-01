"""S02 · Houses and apartments (V-F panels 1-2).

0  Rung 1, a process: on a laptop's WHITE kernel slab, loose BLUE dots share one open floor (one file tree, one
   process list, one network card, one user). `uvicorn … careonex_retrieve` takes door 8080; a second copy reaches for
   the same door: RED spark "address already in use".
1  Rung 2, containers: walls rise around groups of dots -> apartments retrieve / web / chunk on the same slab. Inside
   retrieve: PID 1, its own files (/app /opt/venv /data), its own network card, nameplate app (uid 1000). Walls =
   namespaces; a WHITE meter on each door = cgroups.
2  Step outside: the same dot, seen from the host, carries PID 48213 (illustration). "one process, two names".
3  The kernel slab glows under all three: "one kernel for all". A GREEN crate "image: files + settings, no kernel",
   chip 317–740 MB (M2 snapshot). TEAM NOTES.
4  Quick check q1 -> answer.
"""

import numpy as np
from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (CONT_C, ERR_C, KERNEL_C, LAYER_C, NARRATION, PORT_C, answer_card, chip, crate, door,
                    evidence_tag, inferred, kernel_slab, mono, quick_check, sans, serif, stamp, svc)

SAY = NARRATION["S02"]


def proc(color: str = CONT_C, r: float = 0.11) -> Dot:
    return Dot(radius=r, color=color).set_fill(color, 0.9)


def meter() -> VGroup:
    """A small WHITE cgroup meter: a frame and a partly filled bar."""
    fr = RoundedRectangle(width=0.62, height=0.2, corner_radius=0.04, stroke_color=KERNEL_C, stroke_width=1.8)
    bar = Rectangle(width=0.3, height=0.12, stroke_width=0).set_fill(KERNEL_C, 0.85)
    bar.move_to(fr).align_to(fr, LEFT).shift(RIGHT * 0.04)
    g = VGroup(fr, bar)
    g.frame, g.bar = fr, bar
    return g


def rung_chip(n: int, what: str) -> VGroup:
    return chip(f"rung {n} · {what}", S.YELLOW, size=22, mono_font=False, fill=0.1).move_to([5.0, 3.2, 0])


class ApartmentBuilding(VoiceScene):
    def construct(self):
        # 0 ------------------------------------------------------------ one open floor
        with self.voiceover(SAY[0]) as vo:
            q = serif("Is a container a small virtual machine?", 34).move_to([-2.2, 3.2, 0])
            self.play(Write(q), run_time=1.2)
            vo.wait_until("Let us climb a ladder")
            ladder = VGroup(*[chip(t, S.GREY_DARK, size=22, mono_font=False, fill=0.06) for t in
                              ("Fargate microVM", "Docker Desktop's VM", "VM", "container", "process")])
            ladder.arrange(DOWN, buff=0.18).move_to([0, -0.2, 0])
            rails = VGroup(Line(ladder.get_corner(UL) + LEFT * 0.25, ladder.get_corner(DL) + LEFT * 0.25),
                           Line(ladder.get_corner(UR) + RIGHT * 0.25, ladder.get_corner(DR) + RIGHT * 0.25)
                           ).set_stroke(S.GREY, 3)
            self.play(Create(rails), LaggedStart(*[FadeIn(c) for c in reversed(ladder)], lag_ratio=0.2),
                      run_time=1.4)
            self.play(ladder[-1].bg.animate.set_stroke(S.YELLOW).set_fill(S.YELLOW, 0.2), run_time=0.4)
            vo.wait_until("Start with no containers")
            r1 = rung_chip(1, "a process")
            self.play(ReplacementTransform(ladder[-1].copy(), r1), FadeOut(ladder), FadeOut(rails), run_time=0.8)

            frame = RoundedRectangle(width=12.8, height=5.95, corner_radius=0.2, stroke_color=S.GREY,
                                     stroke_width=2.5).move_to([0, -0.35, 0])
            flab = sans("LAPTOP · LINUX", 20, S.GREY).next_to(frame.get_corner(UL), DR, buff=0.15)
            slab = kernel_slab(width=12.4, height=0.42, label="Linux kernel", size=22)
            slab.move_to([0, frame.get_bottom()[1] + 0.33, 0])
            self.play(Create(frame), FadeIn(flab), FadeIn(slab, shift=UP * 0.2), run_time=1.0)
            vo.wait_until("A program running")
            rng = np.random.default_rng(6)
            pts = [(-5.6, -1.9), (-4.4, -0.9), (-1.2, -2.1), (0.8, -1.2), (1.9, -2.2), (4.2, -1.7), (5.4, -0.6),
                   (-5.2, 0.3), (2.6, 0.2), (-0.4, 0.1)]
            dots = VGroup(*[proc().move_to([x + rng.uniform(-0.1, 0.1), y, 0]) for x, y in pts])
            uv = proc(r=0.15).move_to([-3.0, -1.3, 0])
            uv_lab = mono("uvicorn … careonex_retrieve", 20, S.WHITE).next_to(uv, DOWN, buff=0.15)
            self.play(LaggedStart(*[GrowFromCenter(d) for d in dots], lag_ratio=0.1), GrowFromCenter(uv),
                      run_time=1.2)
            self.play(FadeIn(uv_lab), run_time=0.5)
            vo.wait_until("Every process on the machine")
            shared = VGroup(*[chip(t, S.GREY, size=22, mono_font=False, fill=0.1) for t in
                              ("one set of files", "one process list", "one network card", "one user")])
            shared.arrange(RIGHT, buff=0.3).move_to([0, 1.65, 0])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in shared], lag_ratio=0.4), run_time=2.0)
            wires = VGroup(*[DashedLine(d.get_center(), shared[k % 4].get_bottom(), stroke_width=1.2,
                                        color=S.GREY, dash_length=0.08).set_opacity(0.5)
                             for k, d in enumerate([*dots, uv])])
            self.play(Create(wires), run_time=1.0)
            vo.wait_until("Start our retrieve server twice")
            self.play(FadeOut(wires), run_time=0.4)
            dr = door("8080", height=0.55).move_to([0.3, 0.45, 0])
            self.play(FadeIn(dr), run_time=0.4)
            a1 = Arrow(uv.get_center(), dr.frame.get_left(), buff=0.18, color=S.GREEN, stroke_width=3,
                       tip_length=0.18)
            self.play(GrowArrow(a1), dr.frame.animate.set_fill(S.GREEN, 0.35), run_time=0.7)
            uv2 = proc(r=0.15).move_to([3.4, -1.3, 0])
            uv2_lab = mono("the same command, again", 20, S.WHITE).next_to(uv2, DOWN, buff=0.15)
            self.play(GrowFromCenter(uv2), FadeIn(uv2_lab), run_time=0.6)
            vo.wait_until("and the second copy crashes")
            a2 = Arrow(uv2.get_center(), dr.frame.get_right(), buff=0.18, color=ERR_C, stroke_width=3,
                       tip_length=0.18)
            self.play(GrowArrow(a2), run_time=0.6)
            boom = Star(n=8, outer_radius=0.32, inner_radius=0.14, color=ERR_C).set_fill(ERR_C, 0.6)
            boom.move_to(a2.get_end() + RIGHT * 0.15)
            err = mono("address already in use", 22, ERR_C).next_to(dr, RIGHT, buff=1.0).shift(DOWN * 0.1)
            self.play(GrowFromCenter(boom), Flash(boom, color=ERR_C), uv2.animate.set_color(ERR_C),
                      FadeIn(err), run_time=0.8)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(VGroup(q, shared, dr, a1, a2, uv2, uv2_lab, boom, err, frame, flab, uv_lab)),
                  run_time=0.6)

        # 1 ------------------------------------------------------------ walls rise
        with self.voiceover(SAY[1]) as vo:
            r2 = rung_chip(2, "a container")
            self.play(Transform(r1, r2), run_time=0.5)
            base_y = slab.get_top()[1] + 0.06
            ret = svc("retrieve", None, width=5.0, height=4.4, name_size=26)
            ret.move_to([-3.7, base_y + 2.2, 0])
            web = svc("web", None, width=2.8, height=2.6, name_size=26).move_to([0.5, base_y + 1.3, 0])
            chk = svc("chunk", None, width=2.8, height=2.6, name_size=26).move_to([3.8, base_y + 1.3, 0])
            apts = VGroup(ret, web, chk)
            for a in apts:   # the name sits in the top-left corner, leaving the room free
                VGroup(a.tag, a.name).next_to(a.frame.get_corner(UL), DR, buff=0.15)
            # the dots gather into three groups, then the walls rise around them
            spare = [d for d in dots]
            targets = {0: ret, 1: ret, 7: ret, 2: web, 3: web, 9: web, 4: chk, 5: chk, 6: chk, 8: chk}
            moves = []
            for i, d in enumerate(spare):
                box = targets[i]
                off = np.array([(i % 3 - 1) * 0.55, -0.6 - 0.25 * (i % 2), 0])
                moves.append(d.animate.move_to(box.frame.get_center() + off))
            moves.append(uv.animate.move_to(ret.frame.get_center() + np.array([-1.2, 0.0, 0])))
            self.play(*moves, run_time=1.2)
            for a in apts:
                a.frame.stretch(0.001, 1, about_edge=DOWN)
            walls = [a.frame.animate.stretch(1000, 1, about_edge=DOWN) for a in apts]
            self.play(*[FadeIn(a.frame) for a in apts], run_time=0.2)
            self.play(*walls, run_time=1.0)
            self.play(*[FadeIn(VGroup(a.tag, a.name)) for a in apts], run_time=0.5)
            # three dots per small apartment are too many: keep one per apartment visible, dim the rest
            for i, d in enumerate(spare):
                if i not in (2, 4):
                    d.set_opacity(0)
            self.play(spare[2].animate.move_to(web.frame.get_center() + DOWN * 0.3),
                      spare[4].animate.move_to(chk.frame.get_center() + DOWN * 0.3), run_time=0.4)
            vo.wait_until("The Linux kernel gives it")
            # its own files (from the image)
            win = VGroup(*[mono(t, 22, LAYER_C) for t in ("/app", "/opt/venv", "/data")]).arrange(
                DOWN, buff=0.1, aligned_edge=LEFT)
            win_bg = RoundedRectangle(width=win.width + 0.4, height=win.height + 0.3, corner_radius=0.08,
                                      stroke_color=LAYER_C, stroke_width=2).set_fill(LAYER_C, 0.08)
            win_bg.move_to(win)
            win_g = VGroup(win_bg, win)
            win_h = sans("own files", 20, LAYER_C).next_to(win_g, UP, buff=0.08)
            wing = VGroup(win_h, win_g).move_to(ret.frame.get_corner(UR) + np.array([-1.15, -1.5, 0]))
            self.play(FadeIn(wing, shift=DOWN * 0.1), run_time=0.7)
            vo.wait_until("its own list of processes")
            pid1 = mono("PID 1", 24, S.WHITE).next_to(uv, UP, buff=0.15)
            self.play(FadeIn(pid1), Indicate(uv, color=S.YELLOW), run_time=0.8)
            vo.wait_until("its own network card")
            nic = chip("own network card · own IP", PORT_C, size=20, mono_font=False, fill=0.1)
            nic.move_to(ret.frame.get_bottom() + UP * 1.35 + LEFT * 0.5)
            self.play(FadeIn(nic, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("and its own users")
            plate = chip("app (uid 1000)", S.WHITE, size=20, fill=0.05)
            plate.move_to(ret.frame.get_bottom() + UP * 0.45 + LEFT * 0.9)
            self.play(FadeIn(plate, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Those walls are called namespaces")
            leg1 = VGroup(sans("namespaces", 26, CONT_C), serif("= walls (what you can see)", 26)).arrange(
                RIGHT, buff=0.15)
            leg1.move_to([-6.3, 3.2, 0], aligned_edge=LEFT)
            self.play(FadeOut(r1), run_time=0.3)
            self.play(FadeIn(leg1), *[a.frame.animate.set_stroke(width=5) for a in apts], run_time=0.6)
            self.play(*[a.frame.animate.set_stroke(width=2.5) for a in apts], run_time=0.4)
            vo.wait_until("The kernel can also put a meter")
            meters = VGroup()
            for a in apts:
                m = meter().next_to(a.frame.get_corner(UR), DL, buff=0.18)
                meters.add(m)
            self.play(LaggedStart(*[FadeIn(m, scale=0.6) for m in meters], lag_ratio=0.3), run_time=0.9)
            self.play(*[m.bar.animate.stretch_to_fit_width(0.5, about_edge=LEFT) for m in meters], run_time=0.7)
            self.play(*[m.bar.animate.stretch_to_fit_width(0.22, about_edge=LEFT) for m in meters], run_time=0.5)
            vo.wait_until("Those are called C groups")
            leg2 = VGroup(sans("cgroups", 26, KERNEL_C), serif("= meter and breaker (CPU, memory)", 26)).arrange(
                RIGHT, buff=0.15)
            leg2.next_to(leg1, DOWN, buff=0.15, aligned_edge=LEFT)
            tags = VGroup(evidence_tag("code", "retrieve/Dockerfile:16-22"),
                          inferred("standard Linux")).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            tags.move_to([0, 1.55, 0]).to_edge(RIGHT, buff=0.55)
            self.play(FadeIn(leg2), FadeIn(tags), run_time=0.7)
            self.wait(vo.remaining(0.1))

        # 2 ------------------------------------------------------------ one process, two names
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(wing, nic, plate, leg1, leg2, tags, meters)), run_time=0.5)
            self.play(*[a.frame.animate.set_stroke(opacity=0.3).set_fill(opacity=0.02) for a in apts],
                      run_time=0.7)
            vo.wait_until("From the host")
            host = mono("PID 48213", 36, S.YELLOW)
            host_cap = sans("seen from the host", 20, S.GREY)
            hg = VGroup(host_cap, host).arrange(DOWN, buff=0.08).move_to([-0.2, 2.1, 0])
            ill = stamp("illustration", S.GREY, size=20, angle=0.06).next_to(hg, RIGHT, buff=0.3)
            line = DashedLine(uv.get_center(), hg.get_bottom() + DOWN * 0.05, color=S.YELLOW, stroke_width=2)
            in_cap = sans("inside the walls", 20, S.GREY).next_to(pid1, UP, buff=0.08)
            self.play(Create(line), FadeIn(hg), FadeIn(in_cap), run_time=1.0)
            self.play(FadeIn(ill), run_time=0.4)
            vo.wait_until("One process, two names")
            two = serif("one process, two names", 34, S.YELLOW).move_to([-1.6, 3.2, 0])
            self.play(Write(two), Indicate(uv, color=S.YELLOW, scale_factor=1.6), run_time=1.0)
            vo.wait_until("Nothing was copied")
            mac = serif("On a Mac, the host here is Docker Desktop's VM: macOS's own ps doesn't list uvicorn.",
                        22, S.GREY)
            mac.next_to(two, DOWN, buff=0.12).set_x(0)
            nothing = chip("nothing copied · nothing emulated", S.GREEN, size=22, mono_font=False, fill=0.1)
            nothing.move_to([0, 1.4, 0]).to_edge(RIGHT, buff=0.55)
            self.play(FadeIn(nothing), FadeIn(mac), run_time=0.7)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(VGroup(two, mac, nothing, hg, ill, line, in_cap)),
                  *[a.frame.animate.set_stroke(opacity=1).set_fill(opacity=0.1) for a in apts], run_time=0.6)

        # 3 ------------------------------------------------------------ one foundation
        with self.voiceover(SAY[3]) as vo:
            glow = slab.frame.copy().set_stroke(S.YELLOW, 6).set_fill(opacity=0)
            self.play(Create(glow), run_time=0.8)
            one = serif("one kernel for all", 30, S.YELLOW).move_to([-2.2, 3.2, 0])
            ups = VGroup(*[Arrow(slab.get_top() + RIGHT * x + DOWN * 0.05, slab.get_top() + RIGHT * x + UP * 0.6,
                                 buff=0, color=S.YELLOW, stroke_width=3, tip_length=0.15)
                           for x in (-3.55, 0.3, 3.5)])
            self.play(Write(one), LaggedStart(*[GrowArrow(a) for a in ups], lag_ratio=0.3), run_time=1.2)
            vo.wait_until("That is why a container starts")
            sec = chip("starts in about a second", S.GREY, size=22, mono_font=False, fill=0.1)
            sec.move_to([3.9, 3.2, 0])
            self.play(FadeIn(sec, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("and why an image carries no kernel")
            # the building slides left to make room for the crate
            bld = VGroup(slab, glow, ups, apts, uv, pid1, spare[2], spare[4])
            labels = VGroup(slab.label, *[VGroup(a.tag, a.name) for a in apts])
            self.play(FadeOut(pid1), labels.animate.set_opacity(0), run_time=0.3)
            bld.remove(pid1)
            self.play(bld.animate.scale(0.62, about_edge=DL), run_time=0.9)
            cr = crate("image", width=3.6, height=1.5, size=24).move_to([3.7, 0.9, 0])
            ccap = serif("files + settings, no kernel", 26).next_to(cr, DOWN, buff=0.2)
            nok = VGroup(kernel_slab(width=1.6, height=0.3, label="kernel", size=20)).next_to(ccap, DOWN,
                                                                                             buff=0.3)
            cross = Line(nok.get_corner(DL) + LEFT * 0.1, nok.get_corner(UR) + RIGHT * 0.1, color=ERR_C,
                         stroke_width=4)
            self.play(FadeIn(cr, shift=LEFT * 0.3), FadeIn(ccap), run_time=0.8)
            self.play(FadeIn(nok), run_time=0.3)
            self.play(Create(cross), run_time=0.5)
            vo.wait_until("Ours were roughly")
            size_chip = VGroup(chip("317–740 MB", LAYER_C, size=24, mono_font=False, fill=0.1),
                               sans("M2 snapshot, 2026-10-20", 20, S.GREY)).arrange(DOWN, buff=0.1)
            size_chip.next_to(nok, DOWN, buff=0.35)
            nt = evidence_tag("notes").next_to(size_chip, DOWN, buff=0.15)
            self.play(FadeIn(size_chip, shift=UP * 0.1), FadeIn(nt), run_time=0.7)
            self.wait(vo.remaining(0.1))
        rest = VGroup(one, sec, cr, ccap, nok, cross, size_chip, nt)

        # 4 ------------------------------------------------------------ quick check
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(rest), run_time=0.5)
            self.play(bld.animate.scale(1 / 0.62, about_edge=DL), run_time=0.8)
            self.play(labels.animate.set_opacity(1), run_time=0.3)
            veil = Rectangle(width=13.2, height=7.2, stroke_width=0).set_fill(S.BG, 0.6)
            self.play(FadeIn(veil), run_time=0.4)
            qc = quick_check("Two containers both listen on port 8080 inside. Clash?", width=10.0, size=26)
            qc.move_to([0, 2.4, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.6)
            vo.wait_until("No.")
            ans = answer_card("No: each apartment has its own network card.\n"
                              "Only the doors on the laptop must differ.", width=10.0, size=26)
            ans.move_to(qc).shift(DOWN * 0.2)
            self.play(FadeOut(qc), FadeIn(ans, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Each apartment has")
            cards = VGroup(*[chip("port 8080 inside", PORT_C, size=20, mono_font=False, fill=0.15)
                             for _ in range(2)])
            cards[0].move_to(ret.frame.get_center() + DOWN * 0.7)
            cards[1].move_to(web.frame.get_center() + DOWN * 0.15)
            self.play(*[FadeIn(c, scale=0.8) for c in cards], *[a.frame.animate.set_stroke(opacity=1)
                                                               for a in (ret, web)], run_time=0.7)
            vo.wait_until("Only the doors")
            doors = VGroup(door("8080", height=0.45), door("8081", height=0.45))
            doors[0].move_to(ret.frame.get_corner(DR) + np.array([-0.45, 0.6, 0]))
            doors[1].move_to(web.frame.get_corner(DR) + np.array([-0.35, 0.6, 0]))
            dlab = sans("laptop doors", 20, PORT_C).next_to(doors[0], LEFT, buff=0.25)
            self.play(LaggedStart(*[FadeIn(d, scale=0.6) for d in doors], lag_ratio=0.4), FadeIn(dlab),
                      run_time=0.8)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
