"""S03 · The hidden VM (V-F panel 3).

0  Beside our apartment building (one shared kernel), three GREY houses, each with its own WHITE "kernel" foundation,
   on a "hypervisor" ground; each boots from scratch. Course chip AC215 L1 03:34.
1  Pull back: the building sits inside a dashed GREY house "Docker Desktop's Linux VM" on a "macOS" ground. A memory
   bar fills as containers start; README.md:145 "Give Docker Desktop at least 4 GB of memory"; RED "exit 137" when
   the bar overflows. TEAM NOTES + INFERRED.
2  `retrieve` is lifted out into a dashed ORANGE "FARGATE TASK (microVM)" outline, INFERRED, see E8. The ladder column
   on the right: process -> container -> VM -> Docker Desktop's VM -> Fargate microVM.
   PONDER (8 s): how many Linux kernels on a Mac while just up is up?
3  Answer card: one, inside Docker Desktop's VM. The dashed house pulses once.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, ERR_C, KERNEL_C, NARRATION, VM_C, answer_card, chip, course_tag, evidence_tag,
                    inferred, kernel_slab, mono, pause_and_ponder, sans, see_chips, serif, svc, text_panel)

SAY = NARRATION["S03"]


def building(width: float = 5.4) -> VGroup:
    """Three BLUE apartments on one WHITE kernel slab. .slab, .apts (retrieve, web, chunk)."""
    slab = kernel_slab(width=width, height=0.36, label="Linux kernel", size=20)
    apts = VGroup(*[svc(n, None, width=(width - 0.5) / 3, height=1.25, name_size=22)
                    for n in ("retrieve", "web", "chunk")]).arrange(RIGHT, buff=0.18)
    apts.next_to(slab, UP, buff=0.05)
    g = VGroup(slab, apts)
    g.slab, g.apts = slab, apts
    return g


def house(label: str, width: float = 1.75, height: float = 1.5, dashed: bool = False,
          color: str = VM_C) -> VGroup:
    """A GREY house (a VM) with its own WHITE kernel foundation, labels at 20 pt. .body .roof .found .label"""
    body = Rectangle(width=width, height=height, stroke_color=color, stroke_width=2.5)
    roof = Polygon(body.get_corner(UL), body.get_top() + UP * 0.45, body.get_corner(UR), stroke_color=color,
                   stroke_width=2.5)
    parts = [body, roof]
    if dashed:
        parts = [DashedVMobject(body, num_dashes=int(2 * (width + height) * 5)),
                 DashedVMobject(roof, num_dashes=30)]
    lab = sans(label, 20, color).next_to(roof, UP, buff=0.08)
    g = VGroup(*parts, lab)
    g.body, g.roof, g.label = parts[0], parts[1], lab   # the drawn parts, so they move with the group
    return g


def own_kernel(h: VGroup) -> VGroup:
    k = kernel_slab(width=h.body.width - 0.16, height=0.32, label="kernel", size=20)
    return k.move_to(h.body.get_bottom() + UP * 0.22)


class HiddenVM(VoiceScene):
    def construct(self):
        # 0 ------------------------------------------------------------ houses: a VM has its own kernel
        with self.voiceover(SAY[0]) as vo:
            bld = building(width=6.2).move_to([-3.4, -1.2, 0])
            bcap = serif("containers: one shared kernel", 24, CONT_C).next_to(bld, UP, buff=0.3)
            self.play(FadeIn(bld), FadeIn(bcap), run_time=0.8)
            ct = course_tag("AC215 L1 03:34").to_corner(UR, buff=0.55)
            houses = VGroup(*[house(f"VM {i + 1}", width=1.6) for i in range(3)]).arrange(RIGHT, buff=0.3)
            houses.move_to([3.4, -0.85, 0])
            ground = Rectangle(width=houses.width + 0.5, height=0.36, stroke_color=VM_C,
                               stroke_width=2).set_fill(VM_C, 0.35)
            ground.next_to(houses, DOWN, buff=0.04)
            glab = sans("hypervisor", 20, S.WHITE).move_to(ground)
            vo.wait_until("It is a separate house")
            self.play(FadeIn(ground), FadeIn(glab), LaggedStart(*[Create(h) for h in houses], lag_ratio=0.25),
                      FadeIn(ct), run_time=1.4)
            vo.wait_until("with its own foundation")
            founds = VGroup(*[own_kernel(h) for h in houses])
            self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in founds], lag_ratio=0.3), run_time=1.0)
            vo.wait_until("a whole computer in software")
            defn = serif("VM = a whole computer in software, its own kernel", 28).move_to([0, 2.35, 0])
            self.play(Write(defn), run_time=1.2)
            vo.wait_until("booted from scratch")
            bars = []
            for h in houses:
                fr = Rectangle(width=h.body.width - 0.4, height=0.16, stroke_color=S.WHITE, stroke_width=1.5)
                fr.move_to(h.body.get_center() + UP * 0.25)
                fill = Rectangle(width=0.01, height=0.12, stroke_width=0).set_fill(S.WHITE, 0.9)
                fill.move_to(fr).align_to(fr, LEFT).shift(RIGHT * 0.02)
                bars.append((fr, fill))
            boot = VGroup(*[VGroup(fr, fi) for fr, fi in bars])
            blab = sans("booting…", 20, S.GREY).next_to(houses, UP, buff=0.65)
            self.play(FadeIn(boot), FadeIn(blab), run_time=0.4)
            self.play(*[fi.animate.stretch_to_fit_width(fr.width - 0.04, about_edge=LEFT) for fr, fi in bars],
                      run_time=1.6, rate_func=linear)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(VGroup(houses, founds, ground, glab, boot, blab, defn, bcap)), run_time=0.6)

        # 1 ------------------------------------------------------------ the twist: Docker Desktop's VM
        with self.voiceover(SAY[1]) as vo:
            vm = house("Docker Desktop's Linux VM", width=6.8, height=3.6, dashed=True)
            vm.move_to([-3.05, -0.35, 0])
            mac = Rectangle(width=7.0, height=0.4, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARK, 1)
            mac.next_to(vm.body, DOWN, buff=0.05)
            mlab = sans("macOS (its kernel is not Linux)", 20, S.WHITE).move_to(mac)
            vo.wait_until("A Mac has no Linux kernel")
            self.play(bld.animate.move_to(vm.body.get_center() + DOWN * 0.55), run_time=0.8)
            self.play(Create(vm[0]), Create(vm[1]), FadeIn(vm.label), FadeIn(mac), FadeIn(mlab), run_time=1.4)
            vo.wait_until("and every one of our containers")
            self.play(LaggedStart(*[Indicate(a, color=CONT_C, scale_factor=1.06) for a in bld.apts],
                                  lag_ratio=0.3), run_time=1.2)
            tags = VGroup(evidence_tag("notes", "README.md:145"), inferred("Docker Desktop's VM")).arrange(
                DOWN, buff=0.12, aligned_edge=LEFT).move_to([3.9, -2.4, 0])
            self.play(FadeIn(tags), run_time=0.5)
            vo.wait_until("The memory you give Docker")
            # the memory bar on the side of the dashed house
            bar_fr = Rectangle(width=0.5, height=3.2, stroke_color=S.WHITE, stroke_width=2)
            bar_fr.move_to([0.85, -0.55, 0])
            bar_fill = Rectangle(width=0.42, height=0.01, stroke_width=0).set_fill(CONT_C, 0.8)
            bar_fill.move_to(bar_fr).align_to(bar_fr, DOWN).shift(UP * 0.04)
            mem_lab = sans("VM memory", 20, S.WHITE).next_to(bar_fr, UP, buff=0.12)
            cap = Line(bar_fr.get_corner(UL) + DOWN * 0.3 + LEFT * 0.1, bar_fr.get_corner(UR) + DOWN * 0.3
                       + RIGHT * 0.1, color=S.YELLOW, stroke_width=3)
            gb = mono("4 GB", 22, S.YELLOW).next_to(cap, RIGHT, buff=0.12)
            self.play(Create(bar_fr), FadeIn(mem_lab), FadeIn(bar_fill), Create(cap), FadeIn(gb), run_time=0.8)
            for a, h in zip(bld.apts, (0.8, 1.5, 2.1)):
                self.play(a.frame.animate.set_fill(CONT_C, 0.35),
                          bar_fill.animate.stretch_to_fit_height(h, about_edge=DOWN), run_time=0.6)
            vo.wait_until("Our README asks")
            readme = text_panel(["Give Docker Desktop", "at least 4 GB of memory", "(Settings, Resources)"],
                                size=20, border=S.GREY)
            rhead = sans("README.md:145 · troubleshooting", 20, S.GREY).next_to(readme, UP, buff=0.1)
            rg = VGroup(rhead, readme)
            rhead.align_to(readme, LEFT)
            rg.move_to([4.35, 0.75, 0])
            self.play(FadeIn(rg, shift=LEFT * 0.2), run_time=0.7)
            vo.wait_until("because when the machine runs out")
            build = chip("a big build", S.ORANGE, size=20, mono_font=False, fill=0.15)
            build.next_to(bar_fr, RIGHT, buff=0.3).shift(DOWN * 0.6)
            self.play(FadeIn(build, shift=LEFT * 0.2), run_time=0.4)
            self.play(bar_fill.animate.stretch_to_fit_height(3.12, about_edge=DOWN).set_fill(ERR_C, 0.85),
                      run_time=1.0, rate_func=rush_into)
            boom = mono("exit 137", 28, ERR_C).next_to(bar_fr, RIGHT, buff=0.3)
            self.play(FadeOut(build), run_time=0.2)
            self.play(FadeIn(boom, scale=1.5), Flash(bar_fr.get_top(), color=ERR_C), run_time=0.6)
            killed = sans("killed: out of memory", 20, ERR_C).next_to(boom, DOWN, buff=0.12, aligned_edge=LEFT)
            self.play(FadeIn(killed), run_time=0.4)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(VGroup(bar_fr, bar_fill, cap, gb, boom, killed, rg, tags, mem_lab)),
                  *[a.frame.animate.set_fill(CONT_C, 0.1) for a in bld.apts], run_time=0.6)

        # 2 ------------------------------------------------------------ one more rung: Fargate
        with self.voiceover(SAY[2]) as vo:
            rungs = ["process", "container", "VM", "Docker Desktop's VM", "Fargate microVM"]
            ladder = VGroup(*[chip(t, S.GREY, size=20, mono_font=False, fill=0.08) for t in reversed(rungs)])
            ladder.arrange(DOWN, buff=0.28).move_to([5.05, -0.2, 0])
            arrows = VGroup(*[Arrow(ladder[i + 1].get_top(), ladder[i].get_bottom(), buff=0.03,
                                    color=S.GREY, stroke_width=2, tip_length=0.12)
                              for i in range(len(ladder) - 1)])
            lhead = sans("THE LADDER", 20, S.YELLOW).next_to(ladder, UP, buff=0.2)
            self.play(FadeIn(lhead), LaggedStart(*[FadeIn(c) for c in reversed(ladder)], lag_ratio=0.2),
                      FadeIn(arrows), run_time=1.2)
            self.play(ladder[1].bg.animate.set_stroke(S.YELLOW), run_time=0.3)
            vo.wait_until("In Milestone three")
            ret = bld.apts[0]
            out = DashedVMobject(RoundedRectangle(width=2.5, height=1.8, corner_radius=0.15, stroke_color=AWS_C,
                                                  stroke_width=2.5), num_dashes=40).move_to([2.0, -0.1, 0])
            olab = VGroup(sans("FARGATE TASK", 20, AWS_C), sans("(microVM)", 20, AWS_C)).arrange(DOWN, buff=0.04)
            olab.next_to(out, UP, buff=0.1)
            aws_lab = sans("AWS · Milestone 3", 20, AWS_C).next_to(olab, UP, buff=0.12)
            self.play(FadeIn(aws_lab), run_time=0.4)
            self.play(ret.animate.move_to(out.get_center() + UP * 0.2),
                      path_arc=-0.8, run_time=1.2)
            self.play(Create(out), FadeIn(olab), run_time=0.8)
            vo.wait_until("each task gets its own tiny")
            tk = own_kernel_like(out)
            inf = inferred().next_to(out, DOWN, buff=0.15)
            self.play(FadeIn(tk, shift=UP * 0.1), FadeIn(inf), run_time=0.7)
            self.play(ladder[0].bg.animate.set_stroke(S.YELLOW).set_fill(S.YELLOW, 0.15), run_time=0.4)
            vo.wait_until("but one Amazon runs")
            run_by = sans("run by AWS, not you", 22, AWS_C).next_to(inf, DOWN, buff=0.12)
            self.play(FadeIn(run_by), run_time=0.5)
            vo.wait_until("Episode eight")
            see = see_chips("E8").next_to(lhead, UP, buff=0.25)
            self.play(FadeIn(see), run_time=0.5)
            self.wait(vo.remaining(0.1))
        pk = VGroup(ret, out, olab, aws_lab, tk, inf, run_by, see)
        self.play(FadeOut(pk), run_time=0.5)

        card = pause_and_ponder(self, "On a Mac, how many Linux kernels\nare running while just up is up?",
                                seconds=8)
        self.play(FadeOut(card), run_time=0.5)

        # 3 ------------------------------------------------------------ the answer
        with self.voiceover(SAY[3]) as vo:
            ans = answer_card("One: inside Docker Desktop's VM,\nshared by both containers.\n"
                              "macOS's own kernel is not Linux.", width=8.0, size=26)
            ans.move_to([-3.05, 2.75, 0])
            self.play(FadeOut(vm.label), FadeIn(ans, shift=DOWN * 0.1), run_time=0.7)
            vo.wait_until("and both containers share it")
            self.play(Indicate(bld.slab, color=S.YELLOW, scale_factor=1.05), run_time=0.8)
            self.play(VGroup(vm[0], vm[1]).animate.set_stroke(S.WHITE, 4), run_time=0.4)
            self.play(VGroup(vm[0], vm[1]).animate.set_stroke(VM_C, 2.5), run_time=0.4)
            vo.wait_until("The Mac's own kernel")
            self.play(Indicate(VGroup(mac, mlab), color=S.GREY), run_time=0.8)
            self.wait(vo.remaining(0.1))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)


def own_kernel_like(outline) -> VGroup:
    """The microVM's own kernel slab, at the bottom of the Fargate outline."""
    k = kernel_slab(width=outline.width - 0.3, height=0.3, label="its own kernel", size=20)
    return k.move_to(outline.get_bottom() + UP * 0.28)
