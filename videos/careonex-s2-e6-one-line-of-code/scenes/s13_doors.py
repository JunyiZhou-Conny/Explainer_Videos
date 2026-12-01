"""S13 · Doors, names and lent folders (LaptopAtUp).

GREY laptop (macOS) -> dashed GREY "Docker Desktop's Linux VM" -> PINK Compose network <project>_default with the two
BLUE boxes, web (door 8765) and retrieve (door 8080). Two PINK host doors 127.0.0.1:8765 / 127.0.0.1:8080 on the macOS
side, carried across the VM wall by a PINK Docker Desktop port forwarder (PURPLE INFERRED). ORANGE AWS boxes outside,
their dashed lines dark (S14's point).
0  a request to 127.0.0.1:8080 travels: host door -> forwarder -> publish rule -> retrieve's door.
1  the publish rule splits into three tokens; 0.0.0.0 chips inside; the cafe stranger bounces off the laptop wall.
2  browser -> 127.0.0.1:8765 -> web; web -> Docker DNS name tag -> retrieve:8080; ghost localhost:8080 loops into web.
3  lent folders: ~/.aws (rw) and ./data -> /data through the GREY file-sharing band; an intake JSON lands in both.
4  quick check q10: localhost in web refused, 127.0.0.1 in retrieve works.
Sources: docker-compose.yml:101-104, 122, 145, 154-155, 19-24; src/web/Dockerfile:13-14; src/web/server.py:59;
.gitignore:36, 39. INFERRED: the Docker Desktop forwarder / file sharing (lsof on a Mac shows a Docker process).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, ERR_C, LAYER_C, NARRATION, OK_C, PORT_C, QUESTION_C, VM_C, answer_card, aws_box,
                    course_tag, door, inferred, mark_bad, mono, quick_check, sans, see_chips, serif, stamp, svc)

SAY = NARRATION["S13"]


def folder_glyph(color: str = S.GREY, width: float = 0.62, height: float = 0.44) -> VGroup:
    """A GREY folder: a tab and a body."""
    body = RoundedRectangle(width=width, height=height, corner_radius=0.05, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.2)
    tab = Polygon(body.get_corner(UL), body.get_corner(UL) + UP * 0.1 + RIGHT * 0.06,
                  body.get_corner(UL) + UP * 0.1 + RIGHT * 0.26, body.get_corner(UL) + RIGHT * 0.32,
                  stroke_color=color, stroke_width=2.5).set_fill(color, 0.2)
    return VGroup(body, tab)


def stranger(color: str = S.GREY) -> VGroup:
    head = Circle(radius=0.14, stroke_color=color, stroke_width=2.5)
    body = Arc(radius=0.28, start_angle=0, angle=PI, stroke_color=color, stroke_width=2.5)
    body.next_to(head, DOWN, buff=0.04)
    return VGroup(head, body)


def laptop_at_up() -> VGroup:
    """The static LaptopAtUp set piece. Attributes: frame, vm, net, web, retrieve, wdoor, rdoor, h8765, h8080, fwd,
    aws (dict), aws_lines."""
    g = VGroup()
    frame = RoundedRectangle(width=10.9, height=5.9, corner_radius=0.2, stroke_color=S.GREY, stroke_width=3)
    frame.move_to([-1.1, -0.1, 0])
    flab = sans("YOUR LAPTOP · macOS", 20, S.GREY).move_to([-4.75, 2.55, 0])
    vm_r = Rectangle(width=5.85, height=5.3, stroke_color=VM_C, stroke_width=2.5).move_to([1.225, -0.2, 0])
    vm = DashedVMobject(vm_r, num_dashes=90)
    vlab = sans("Docker Desktop's Linux VM", 20, VM_C).move_to([1.225, 2.2, 0])
    net = RoundedRectangle(width=5.25, height=2.5, corner_radius=0.15, stroke_color=PORT_C,
                           stroke_width=2.5).set_fill(PORT_C, 0.04).move_to([1.225, 0.7, 0])
    nlab = sans("Compose network <project>_default", 20, PORT_C).move_to([1.225, 1.72, 0])
    web = svc("web", width=1.95, height=1.1, name_size=22).move_to([0.0, 0.5, 0])
    ret = svc("retrieve", width=1.95, height=1.1, name_size=22).move_to([2.6, 0.5, 0])
    wdoor = door("8765", height=0.5)
    wdoor[1].next_to(wdoor.frame, UP, buff=0.06)
    rdoor = door("8080", height=0.5)
    rdoor[1].next_to(rdoor.frame, UP, buff=0.06)
    rdoor.shift(ret.frame.get_left() + LEFT * 0.2 + UP * 0.15 - rdoor.frame.get_center())
    wdoor.shift(web.frame.get_left() + LEFT * 0.2 + UP * 0.15 - wdoor.frame.get_center())
    h8765 = door("127.0.0.1:8765", height=0.5)
    h8765.shift(np.array([-3.25, 1.3, 0]) - h8765.frame.get_center())
    h8080 = door("127.0.0.1:8080", height=0.5)
    h8080.shift(np.array([-3.25, -0.1, 0]) - h8080.frame.get_center())
    fwd = RoundedRectangle(width=0.3, height=2.0, corner_radius=0.08, stroke_color=PORT_C,
                           stroke_width=2.5).set_fill(PORT_C, 0.45).move_to([-1.7, 0.6, 0])
    aws = {}
    for name, y in (("Bedrock KB", 0.9), ("Nova Sonic", -0.5), ("STS", -1.9)):
        aws[name] = aws_box(name, width=2.0).move_to([5.58, y, 0])
    lines = VGroup(
        DashedLine(ret.frame.get_right(), aws["Bedrock KB"].frame.get_left(), dash_length=0.1,
                   color=S.GREY_DARK, stroke_width=2),
        DashedLine(net.get_right() + DOWN * 0.95, aws["Nova Sonic"].frame.get_left(), dash_length=0.1,
                   color=S.GREY_DARK, stroke_width=2),
        DashedLine(frame.get_right() * [1, 0, 0] + UP * -1.9, aws["STS"].frame.get_left(), dash_length=0.1,
                   color=S.GREY_DARK, stroke_width=2))
    g.add(frame, flab, vm, vlab, net, nlab, web, ret, wdoor, rdoor, h8765, h8080, fwd, *aws.values(), lines)
    g.frame, g.vm, g.net, g.web, g.retrieve = frame, vm, net, web, ret
    g.wdoor, g.rdoor, g.h8765, g.h8080, g.fwd, g.aws, g.aws_lines = wdoor, rdoor, h8765, h8080, fwd, aws, lines
    g.labels = VGroup(flab, vlab, nlab)
    return g


def rule_tokens(size: float = 20) -> VGroup:
    """The publish rule as three PINK tokens with short captions: .ip .host .cont (each VGroup(chip, caption))."""
    from common import chip
    toks = []
    for val, cap in (("127.0.0.1", "laptop IP"), ("8080", "laptop door"), ("8080", "container door")):
        t = chip(val, PORT_C, size=size, fill=0.15)
        toks.append(VGroup(t, serif(cap, 20, S.GREY).next_to(t, DOWN, buff=0.1)))
    colons = [mono(":", size, PORT_C) for _ in range(2)]
    row = VGroup(toks[0], colons[0], toks[1], colons[1], toks[2]).arrange(RIGHT, buff=0.1, aligned_edge=UP)
    for c, t in zip(colons, toks[:2]):
        c.match_y(t[0])
    row.ip, row.host, row.cont = toks
    return row


class LaptopAtUp(VoiceScene):
    def tok(self, color=PORT_C):
        return Dot(radius=0.1, color=color).set_z_index(10)

    def run(self, mob, pts, rt=1.4):
        path = VMobject().set_points_as_corners([np.array(p) for p in pts])
        mob.move_to(pts[0])
        self.play(FadeIn(mob, scale=0.5), run_time=0.2)
        self.play(MoveAlongPath(mob, path), run_time=rt, rate_func=linear)

    def swap_course(self, text):
        new = course_tag(text).move_to([0, -3.35, 0]).to_edge(RIGHT, buff=0.65)
        anims = [FadeIn(new)]
        if getattr(self, "ctag", None) is not None:
            anims.append(FadeOut(self.ctag))
        self.play(*anims, run_time=0.4)
        self.ctag = new

    def construct(self):
        self.ctag = None
        L = laptop_at_up()
        # 0 ---------------------------------------------------------------- the Mac step: forwarder
        with self.voiceover(SAY[0]) as vo:
            self.play(Create(L.frame), FadeIn(L.labels[0]), run_time=0.8)
            vo.wait_until("the containers live inside")
            self.play(Create(L.vm), FadeIn(L.labels[1]), run_time=0.8)
            self.play(FadeIn(L.net), FadeIn(L.labels[2]), FadeIn(L.web), FadeIn(L.retrieve), FadeIn(L.wdoor),
                      FadeIn(L.rdoor), FadeIn(*L.aws.values()), Create(L.aws_lines), run_time=1.0)
            vo.wait_until("so a request to one two seven")
            curl = VGroup(mono("$ curl 127.0.0.1:8080", 20, S.WHITE))
            cbg = RoundedRectangle(width=curl.width + 0.3, height=curl.height + 0.25, corner_radius=0.08,
                                   stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to(curl)
            curl = VGroup(cbg, curl).move_to([-4.65, -1.05, 0])
            self.play(FadeIn(curl), FadeIn(L.h8765), FadeIn(L.h8080), run_time=0.6)
            t = self.tok()
            self.run(t, [curl.get_top() + UP * 0.02, [-4.65, -0.1, 0], L.h8080.frame.get_center()], rt=0.8)
            vo.wait_until("is most likely picked up")
            self.play(FadeIn(L.fwd), Indicate(L.h8080.frame, color=PORT_C), run_time=0.6)
            flab = serif("Docker Desktop\nport forwarder", 22, PORT_C).move_to([-4.7, -1.95, 0])
            fline = Line(flab.get_right() + RIGHT * 0.08, L.fwd.get_bottom() + DOWN * 0.02, color=PORT_C,
                         stroke_width=1.5)
            itag = inferred("lsof shows Docker")
            itag.move_to([-6.45 + itag.width / 2, -2.7, 0])
            self.play(FadeOut(curl), FadeIn(flab), Create(fline), FadeIn(itag), run_time=0.6)
            self.play(t.animate.move_to(L.fwd.get_center() + DOWN * 0.7), run_time=0.5)
            vo.wait_until("then through the publish rule")
            self.play(MoveAlongPath(t, VMobject().set_points_as_corners(
                [L.fwd.get_center() + DOWN * 0.7, [1.25, -0.1, 0], L.rdoor.frame.get_center()])),
                run_time=1.0, rate_func=linear)
            self.play(Flash(L.rdoor.frame, color=PORT_C), FadeOut(t), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(flab, fline)), run_time=0.4)

        # 1 ---------------------------------------------------------------- publish rule, 0.0.0.0, the stranger
        with self.voiceover(SAY[1]) as vo:
            self.swap_course("AC215 L4 21:43, 22:56")
            z1 = mono("0.0.0.0", 20, S.WHITE)
            chips = VGroup()
            for box in (L.web, L.retrieve):
                c = VGroup(RoundedRectangle(width=z1.width + 0.3, height=0.4, corner_radius=0.1, stroke_color=CONT_C,
                                            stroke_width=2).set_fill(S.BG, 1), mono("0.0.0.0", 20, S.WHITE))
                c[1].move_to(c[0])
                c.move_to([box.get_center()[0] + 0.2, -0.3, 0])
                chips.add(c)
            ztxt = serif("0.0.0.0 = every network card\nof this apartment", 22, CONT_C).move_to([1.25, -1.35, 0])
            self.play(LaggedStart(*[FadeIn(c, scale=0.8) for c in chips], lag_ratio=0.3), FadeIn(ztxt), run_time=0.8)
            vo.wait_until("The publish rule decides")
            raw = mono('"127.0.0.1:8080:8080"', 24, PORT_C).move_to([1.25, -1.25, 0])
            self.play(FadeOut(ztxt), FadeIn(raw, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("It has three parts")
            rule = rule_tokens().move_to([1.22, -1.45, 0])
            self.play(ReplacementTransform(raw, rule), run_time=0.9)
            e1 = see_chips("E1").move_to([3.3, -2.45, 0])
            self.play(FadeIn(e1), run_time=0.3)
            for part, a in ((rule.ip, "the laptop's address"), (rule.host, "the laptop's door"),
                            (rule.cont, "and the container's door")):
                vo.wait_until(a)
                self.play(Indicate(part[0], color=QUESTION_C, scale_factor=1.15), run_time=0.5)
            vo.wait_until("Ours says only this laptop")
            st = stranger().move_to([5.6, 2.45, 0])
            stl = serif("café stranger", 20, S.GREY).next_to(st, DOWN, buff=0.08)
            self.play(FadeIn(st), FadeIn(stl), Indicate(rule.ip[0], color=PORT_C), run_time=0.6)
            vo.wait_until("so a stranger in the café bounces off")
            t = self.tok(S.GREY)
            wall = np.array([4.38, 2.45, 0])
            t.move_to(st.get_left() + LEFT * 0.1)
            self.play(FadeIn(t), run_time=0.2)
            self.play(t.animate.move_to(wall), run_time=0.5, rate_func=rush_into)
            x = mark_bad(0.3).move_to(wall + RIGHT * 0.3 + UP * 0.3)
            self.play(t.animate.move_to(wall + RIGHT * 0.5 + DOWN * 0.25), FadeIn(x), run_time=0.4,
                      rate_func=rush_from)
            self.play(FadeOut(t), run_time=0.2)
            vo.wait_until("Zero dot zero dot zero dot zero inside the box")
            self.play(*[Indicate(c, color=CONT_C) for c in chips], run_time=0.7)
            vo.wait_until("The publish rule does, and ours does not")
            self.play(Indicate(rule.ip[0], color=PORT_C), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(rule, e1, chips, x)), run_time=0.5)

        # 2 ---------------------------------------------------------------- names: Docker DNS; localhost loops back
        with self.voiceover(SAY[2]) as vo:
            self.swap_course("AC215 L10 17:46")
            br = RoundedRectangle(width=1.6, height=0.55, corner_radius=0.1, stroke_color=S.WHITE,
                                  stroke_width=2.5).set_fill(S.WHITE, 0.1).move_to([-5.4, 1.3, 0])
            brl = sans("browser", 20, S.WHITE).move_to(br)
            self.play(FadeIn(br), FadeIn(brl), run_time=0.4)
            t = self.tok(S.WHITE)
            self.run(t, [br.get_right(), L.h8765.frame.get_center()], rt=0.6)
            self.play(MoveAlongPath(t, VMobject().set_points_as_corners(
                [L.h8765.frame.get_center(), [-1.7, 1.3, 0], [-1.25, 0.6, 0], L.wdoor.frame.get_center()])),
                run_time=0.8, rate_func=linear)
            self.play(FadeOut(t), Flash(L.wdoor.frame, color=PORT_C), run_time=0.4)
            vo.wait_until("Inside the Compose network")
            url = mono("http://retrieve:8080", 22, PORT_C).move_to([1.25, -1.0, 0])
            self.play(FadeIn(url, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Docker's own phone book")
            tag = VGroup(mono("retrieve → 172.x.x.x", 20, S.WHITE))
            tbg = RoundedRectangle(width=tag.width + 0.3, height=tag.height + 0.25, corner_radius=0.1,
                                   stroke_color=PORT_C, stroke_width=2).set_fill(PORT_C, 0.15).move_to(tag)
            tag = VGroup(tbg, tag)
            dns = sans("Docker DNS", 20, PORT_C)
            nrow = VGroup(tag, dns).arrange(RIGHT, buff=0.2).move_to([1.25, -1.7, 0])
            self.play(FadeIn(nrow, shift=UP * 0.1), run_time=0.5)
            t = self.tok()
            self.run(t, [L.web.frame.get_bottom(), [0.0, -1.4, 0], tag.get_top() + LEFT * 0.4], rt=0.6)
            self.play(Indicate(tag, color=PORT_C), run_time=0.4)
            self.play(MoveAlongPath(t, VMobject().set_points_as_corners(
                [tag.get_top() + LEFT * 0.4, [1.25, -0.1, 0], L.rdoor.frame.get_center()])), run_time=0.7,
                rate_func=linear)
            self.play(FadeOut(t), Flash(L.rdoor.frame, color=PORT_C), run_time=0.4)
            vo.wait_until("Localhost inside web means web itself")
            loop = CurvedArrow(L.web.frame.get_top() + RIGHT * 0.55, L.web.frame.get_top() + LEFT * 0.35,
                               angle=PI * 0.9, color=S.GREY, stroke_width=2.5, tip_length=0.15)
            ghost = serif("in web, localhost = web itself:", 20, S.GREY)
            VGroup(ghost, serif("refused", 20, ERR_C).next_to(ghost, RIGHT, buff=0.15)).move_to([1.22, -2.4, 0])
            self.play(Create(loop), FadeIn(ghost), run_time=0.8)
            vo.wait_until("where nothing listens")
            xx = mark_bad(0.22).move_to(L.web.frame.get_top() + LEFT * 0.35 + UP * 0.14)
            refused = serif("refused", 20, ERR_C).next_to(ghost, RIGHT, buff=0.15)
            self.play(FadeIn(xx, scale=1.3), FadeIn(refused), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(url, nrow, loop, ghost, xx, refused, br, brl, itag)), run_time=0.5)

        # 3 ---------------------------------------------------------------- lent folders
        with self.voiceover(SAY[3]) as vo:
            self.swap_course("AC215 L3 11:29")
            fa = folder_glyph().move_to([-5.25, -1.85, 0])
            fd = folder_glyph(LAYER_C).move_to([-3.0, -1.85, 0])
            fal = VGroup(mono("~/.aws", 20, S.WHITE), serif("rw: token refresh", 20, S.GREY)
                         ).arrange(DOWN, buff=0.06).next_to(fa, DOWN, buff=0.1)
            fdl = VGroup(mono("./data", 20, S.WHITE), serif("/data: intakes", 20, S.GREY)
                         ).arrange(DOWN, buff=0.06).next_to(fd, DOWN, buff=0.1)
            band = Rectangle(width=0.3, height=1.4, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY, 0.45)
            band.move_to([-1.7, -1.55, 0])
            blab = sans("file sharing", 20, S.GREY).move_to([-0.75, -2.45, 0])
            vo.wait_until("Two laptop folders are lent")
            self.play(FadeIn(fa), FadeIn(fd), FadeIn(fal), FadeIn(fdl), FadeIn(band), FadeIn(blab), run_time=0.7)
            ya, yd = -1.42, -1.85
            ta = VMobject(stroke_color=S.GREY, stroke_width=4).set_points_as_corners(
                [fa.get_top(), [-5.25, ya, 0], [2.85, ya, 0], [2.85, L.retrieve.frame.get_bottom()[1], 0]])
            ta2 = VMobject(stroke_color=S.GREY, stroke_width=4).set_points_as_corners(
                [[0.25, ya, 0], [0.25, L.web.frame.get_bottom()[1], 0]])
            td = VMobject(stroke_color=LAYER_C, stroke_width=4).set_points_as_corners(
                [fd.get_right(), [2.35, yd, 0], [2.35, L.retrieve.frame.get_bottom()[1], 0]])
            td2 = VMobject(stroke_color=LAYER_C, stroke_width=4).set_points_as_corners(
                [[-0.25, yd, 0], [-0.25, L.web.frame.get_bottom()[1], 0]])
            vo.wait_until("Your AWS sign-in")
            self.play(Create(ta), Create(ta2), Indicate(fal[0], color=QUESTION_C), run_time=1.0)
            vo.wait_until("read and write")
            self.play(Indicate(fal[1], color=QUESTION_C), run_time=0.6)
            vo.wait_until("never baked into an image")
            nb = serif("lent, never baked in", 22, S.WHITE).move_to([1.6, -2.45, 0])
            self.play(FadeIn(nb), run_time=0.4)
            vo.wait_until("And the data folder")
            self.play(FadeOut(nb), Create(td), Create(td2), run_time=1.0)
            vo.wait_until("where a callback request")
            from common import doc_glyph
            j1 = doc_glyph(LAYER_C, width=0.3, height=0.4, lines=3).move_to(L.web.frame.get_right() + LEFT * 0.32
                                                                             + DOWN * 0.18)
            j2 = doc_glyph(LAYER_C, width=0.3, height=0.4, lines=3).move_to(fd).shift(RIGHT * 0.05)
            self.play(FadeIn(j1, scale=0.3), FadeIn(j2, scale=0.3), Flash(j1, color=LAYER_C),
                      Flash(j2, color=LAYER_C), run_time=0.8)
            two = serif("one folder, two names", 22, LAYER_C).move_to([1.7, -2.45, 0])
            gi = stamp("git-ignored", S.GREY, size=20, angle=0.0).move_to([-5.3, -0.98, 0])
            self.play(FadeIn(two), FadeIn(gi, scale=1.3), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
            self.ctag = None

        # 4 ---------------------------------------------------------------- quick check q10
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Inside web: localhost:8080 → refused.\n"
                             "Inside retrieve: the health check's 127.0.0.1:8080 → works.\nWhy both?",
                             width=12.4, size=26).move_to([0, 1.3, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.1), run_time=0.6)
            w = svc("web", width=2.4, height=1.0).move_to([-2.6, -1.4, 0])
            r = svc("retrieve", width=2.4, height=1.0).move_to([2.6, -1.4, 0])
            self.play(FadeIn(w), FadeIn(r), run_time=0.5)
            vo.wait_until("Localhost always means")
            la = CurvedArrow(w.frame.get_top() + RIGHT * 0.6, w.frame.get_top() + LEFT * 0.6, angle=PI * 0.9,
                             color=ERR_C, stroke_width=3, tip_length=0.15)
            lb = CurvedArrow(r.frame.get_top() + RIGHT * 0.6, r.frame.get_top() + LEFT * 0.6, angle=PI * 0.9,
                             color=OK_C, stroke_width=3, tip_length=0.15)
            xw = mark_bad(0.28).next_to(w, DOWN, buff=0.2)
            from common import mark_ok
            okr = mark_ok(0.36).next_to(r, DOWN, buff=0.2)
            self.play(Create(la), Create(lb), run_time=0.7)
            self.play(FadeIn(xw), FadeIn(okr), run_time=0.4)
            vo.wait_until("Only retrieve's own server")
            ans = answer_card("localhost / 127.0.0.1 always means this container.\nOnly retrieve listens on 8080.",
                              width=12.4, size=28).move_to(qc)
            l8080 = mono("listens on 8080", 20, CONT_C).next_to(okr, DOWN, buff=0.12)
            self.play(ReplacementTransform(qc, ans), FadeIn(l8080), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
