"""S05 · Who runs, as whom (DockerfileReader, tail).

READ IN CODE (milestone4 @ b75a300): src/data/Dockerfile:24-28 (useradd --uid 1000 app, chown, USER app) and :35-36
(ENTRYPOINT ["careonex-data"], CMD ["status"]); docker-compose.yml:22 (${HOME}/.aws lent to /home/app/.aws), :34
(data: command ["ensure-buckets"]), :37-44 (ingest: no build:, image careonex/data:local, command ["ingest"]);
src/web/Dockerfile:16 (no ENTRYPOINT, only CMD; exercise 5).
1. A person "app · uid 1000" replaces root as the one who runs; an intruder would land on app; /home/app is where
   Compose later lends ~/.aws; no keys in the image.
2. ENTRYPOINT = the verb, CMD = the default object; Compose's command: swaps only the object: one image, two
   services.
3. Quick check q3: ingest has no Dockerfile. What does it run?
"""

from manim import *

from explainer import style as S
from explainer.components import person_icon
from explainer.scene import VoiceScene

from common import (CONT_C, DATA_LINES, ERR_C, LAYER_C, MONO, NARRATION, QUESTION_C, TRACK_P1, answer_card, chip,
                    evidence_tag, mono, quick_check, sans, serif, stamp)

SAY = NARRATION["S05"]

KEYWORDS = ("FROM", "COPY", "RUN", "ENV", "WORKDIR", "USER", "ENTRYPOINT", "CMD")
PITCH = 0.32
CODE_SIZE = 20
PANEL_X, PANEL_TOP = -6.55, 2.55


# ------------------------------------------------------------------ local helpers (this scene only)
def track(active: str, size: float = 20) -> VGroup:
    chips = []
    for name in TRACK_P1:
        on = name == active
        chips.append(chip(name, S.PINK if on else S.GREY_DARK, size=size, fill=0.35 if on else 0.06))
    row = VGroup(*chips).arrange(RIGHT, buff=0.2)
    arrows = [Line(a.get_right() + RIGHT * 0.02, b.get_left() + LEFT * 0.02, color=S.GREY_DARK, stroke_width=2)
              for a, b in zip(chips, chips[1:])]
    g = VGroup(row, *arrows)
    g.move_to([0, 3.55 - g.height / 2, 0])
    return g


def code_line(text: str, size: float = CODE_SIZE) -> Text:
    color = S.GREY if text.lstrip().startswith("#") else S.WHITE
    t2c = {}
    if not text.lstrip().startswith("#"):
        for k in KEYWORDS:
            if text.startswith(k + " "):
                t2c[k] = CONT_C
    t = Text("|" + text, font=MONO, font_size=size, color=color, t2c=t2c)
    t[0].set_opacity(0)
    return t


def code_window(lines: list[str], numbers: list, width: float, top_left) -> VGroup:
    """Dark panel, fixed pitch; `numbers[i]` is the line number shown for row i (None = blank)."""
    x0, y0 = top_left[0], top_left[1]
    pad = 0.2
    rows, nums = VGroup(), VGroup()
    for i, ln in enumerate(lines):
        y = y0 - pad - PITCH * (i + 0.5)
        lab = "" if numbers[i] is None else f"{numbers[i]:>2}"
        n = Text("|" + lab, font=MONO, font_size=CODE_SIZE, color=S.GREY_DARK)
        n[0].set_opacity(0)
        n.move_to([x0 + 0.1, y, 0], aligned_edge=LEFT)
        t = code_line(ln)
        t.move_to([x0 + 0.62, y, 0], aligned_edge=LEFT)
        rows.add(t)
        nums.add(n)
    h = PITCH * len(lines) + 2 * pad
    bg = RoundedRectangle(width=width, height=h, corner_radius=0.12, stroke_color=S.GREY_DARK,
                          stroke_width=2).set_fill(S.GREY_DARKER, 1)
    bg.move_to([x0 + width / 2, y0 - h / 2, 0])
    g = VGroup(bg, nums, rows)
    g.bg, g.rows, g.nums = bg, rows, nums
    return g


def light(panel: VGroup, i0: int, i1: int | None = None) -> VGroup:
    """YELLOW band + underline behind rows i0..i1 (row indices)."""
    i1 = i0 if i1 is None else i1
    top = panel.rows[i0].get_center()[1] + PITCH / 2
    bot = panel.rows[i1].get_center()[1] - PITCH / 2
    band = Rectangle(width=panel.bg.width - 0.16, height=top - bot, stroke_width=0).set_fill(QUESTION_C, 0.13)
    band.move_to([panel.bg.get_center()[0], (top + bot) / 2, 0])
    ul = Line([band.get_left()[0] + 0.55, bot + 0.02, 0], [band.get_right()[0] - 0.1, bot + 0.02, 0],
              color=QUESTION_C, stroke_width=2.5)
    return VGroup(band, ul)


def abridge(line: str, n: int = 50) -> str:
    return line if len(line) <= n else line[: n - 1].rstrip() + "…"


def crown(color: str = S.WHITE, w: float = 0.6, h: float = 0.36) -> VGroup:
    pts = [[-w / 2, 0, 0], [-w / 2, h, 0], [-w / 4, h * 0.45, 0], [0, h, 0], [w / 4, h * 0.45, 0], [w / 2, h, 0],
           [w / 2, 0, 0]]
    return Polygon(*pts, stroke_color=color, stroke_width=2.5).set_fill(color, 0.2)


def word_box(text: str, color: str, size: float = 24) -> VGroup:
    t = mono(text, size, S.WHITE)
    r = RoundedRectangle(width=t.width + 0.36, height=0.62, corner_radius=0.1, stroke_color=color,
                         stroke_width=2.5).set_fill(color, 0.18)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def run_box(name: str, command: str, width: float = 6.0) -> VGroup:
    """A BLUE CONTAINER card with the command it runs."""
    tg = sans("CONTAINER", 20, CONT_C)
    nm = mono(name, 24, S.WHITE)
    head = VGroup(tg, nm).arrange(RIGHT, buff=0.2)
    cmd = mono(command, 22, QUESTION_C)
    inner = VGroup(head, cmd).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    r = RoundedRectangle(width=width, height=inner.height + 0.34, corner_radius=0.14, stroke_color=CONT_C,
                         stroke_width=2.5).set_fill(CONT_C, 0.1)
    inner.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.2)
    g = VGroup(r, head, cmd)
    g.frame, g.cmd = r, cmd
    return g


def image_crate(name: str, width: float = 3.6) -> VGroup:
    t = mono(name, 20, S.WHITE)
    r = RoundedRectangle(width=width, height=0.8, corner_radius=0.06, stroke_color=LAYER_C,
                         stroke_width=2.5).set_fill(LAYER_C, 0.15)
    tg = sans("IMAGE", 20, LAYER_C)
    VGroup(tg, t).arrange(DOWN, buff=0.06).move_to(r)
    return VGroup(r, tg, t)


class WhoRuns(VoiceScene):
    def construct(self):
        trk = track("image")

        # 1 ---------------------------------------------------------------- a user with no keys
        with self.voiceover(SAY[0]) as vo:
            head = VGroup(mono("src/data/Dockerfile", 22, S.WHITE), sans("lines 24-28", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.25)
            head.move_to([PANEL_X + 0.1, PANEL_TOP + 0.25, 0], aligned_edge=LEFT)
            panel = code_window([abridge(x) for x in DATA_LINES[23:28]], list(range(24, 29)), 9.15,
                                [PANEL_X, PANEL_TOP])
            # the image: a GREEN crate; outside it, the laptop's ~/.aws
            box = RoundedRectangle(width=7.6, height=3.4, corner_radius=0.1, stroke_color=LAYER_C,
                                   stroke_width=3).set_fill(LAYER_C, 0.05).move_to([-2.6, -1.65, 0])
            box_lab = sans("INSIDE THE IMAGE", 20, LAYER_C).next_to(box.get_corner(UL), DR, buff=0.12)
            # root with its crown, who would run by default
            root = person_icon(S.GREY, height=0.75).move_to([-4.9, -1.75, 0])
            root_cr = crown(S.WHITE).next_to(root, UP, buff=0.05)
            root_lab = mono("root", 22, S.GREY).next_to(root, DOWN, buff=0.12)
            proc = VGroup(Dot(radius=0.13, color=CONT_C), mono("careonex-data", 20, CONT_C)).arrange(RIGHT, buff=0.12)
            proc.next_to(root_cr, RIGHT, buff=0.25).shift(UP * 0.15)
            runs = serif("runs as", 20, S.GREY).next_to(proc, UP, buff=0.08)
            self.play(FadeIn(trk), FadeIn(head), FadeIn(panel), run_time=1.0)
            self.play(Create(box), FadeIn(box_lab), FadeIn(VGroup(root, root_cr, root_lab)), run_time=0.9)
            dflt = serif("the default: root", 20, S.GREY).next_to(root_lab, DOWN, buff=0.1)
            self.play(FadeIn(proc), FadeIn(runs), FadeIn(dflt), run_time=0.6)

            vo.wait_until("The box creates an ordinary user")
            hl = light(panel, 1, 3)
            app = person_icon(S.WHITE, height=0.75).move_to([-2.4, -1.75, 0])
            app_lab = VGroup(mono("app", 22, S.WHITE), serif("uid 1000", 20, S.GREY)).arrange(RIGHT, buff=0.15)
            app_lab.next_to(app, DOWN, buff=0.12)
            self.play(FadeIn(hl), FadeIn(app, shift=UP * 0.2), FadeIn(app_lab), run_time=0.9)
            vo.wait_until("and switches to it")
            hl2 = light(panel, 4)
            self.play(ReplacementTransform(hl, hl2), run_time=0.4)
            self.play(VGroup(proc, runs).animate.next_to(app, UP, buff=0.15).shift(UP * 0.15),
                      root_cr.animate.next_to(root, LEFT, buff=0.08).align_to(root, DOWN).set_opacity(0.35),
                      root.animate.set_opacity(0.4), root_lab.animate.set_opacity(0.4), FadeOut(dflt),
                      run_time=1.2)

            vo.wait_until("If a bug ever")
            hole = Dot(box.get_right() + LEFT * 0.02 + UP * 0.6, radius=0.05, color=ERR_C)
            intr = Arrow([1.2 + 1.6, 0.1, 0], app.get_right() + RIGHT * 0.1 + UP * 0.1, buff=0.05, color=ERR_C,
                         stroke_width=4)
            land = serif("a shell here is app, not root", 20, ERR_C).next_to(app_lab, DOWN, buff=0.12)
            self.play(GrowArrow(intr), FadeIn(hole), run_time=0.8)
            self.play(FadeIn(land), Indicate(app, color=ERR_C), run_time=0.8)

            vo.wait_until("The user's home folder")
            self.play(FadeOut(intr), FadeOut(hole), FadeOut(land), run_time=0.4)
            home = VGroup(Rectangle(width=0.5, height=0.36, stroke_color=S.WHITE, stroke_width=2),
                          mono("/home/app", 20, S.WHITE)).arrange(RIGHT, buff=0.12).move_to([-0.2, -2.55, 0])
            laptop_lab = sans("YOUR LAPTOP", 20, S.GREY).move_to([4.4, -1.2, 0])
            aws = VGroup(Rectangle(width=0.5, height=0.36, stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY, 0.2),
                         mono("~/.aws", 22, S.GREY)).arrange(RIGHT, buff=0.12).move_to([4.4, -2.0, 0])
            self.play(FadeIn(home, shift=UP * 0.1), FadeIn(laptop_lab), FadeIn(aws), run_time=0.8)
            vo.wait_until("exactly where Compose")
            lend = DashedLine(aws.get_left() + LEFT * 0.08, home.get_right() + RIGHT * 0.08, color=S.GREY,
                              stroke_width=3, dash_length=0.1)
            lend_lab = VGroup(serif("lent at run time (E5)", 20, S.GREY), mono("docker-compose.yml:22", 20, S.GREY)
                              ).arrange(DOWN, buff=0.06).next_to(aws, DOWN, buff=0.2)
            self.play(Create(lend), FadeIn(lend_lab), run_time=1.0)

            vo.wait_until("Nothing secret")
            ring = VGroup(Circle(radius=0.16, stroke_color=S.WHITE, stroke_width=2.5),
                          serif("no keys in the image", 20, S.WHITE)).arrange(RIGHT, buff=0.15)
            ring.next_to(app_lab, DOWN, buff=0.18)
            st = stamp("no secrets baked in", LAYER_C, size=20, angle=0.06).move_to([-1.0, -2.9, 0])
            self.play(FadeIn(ring), run_time=0.6)
            self.play(FadeIn(st, scale=1.3), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not trk])), run_time=0.6)

        # 2 ---------------------------------------------------------------- the verb and its default object
        with self.voiceover(SAY[1]) as vo:
            head = VGroup(mono("src/data/Dockerfile", 22, S.WHITE), sans("lines 35-36", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.25)
            head.move_to([PANEL_X + 0.1, PANEL_TOP + 0.25, 0], aligned_edge=LEFT)
            dp = code_window(DATA_LINES[34:36], [35, 36], 5.6, [PANEL_X, PANEL_TOP])
            self.play(FadeIn(head), FadeIn(dp), run_time=0.8)

            vo.wait_until("ENTRYPOINT is the program")
            h35 = light(dp, 0)
            verb = word_box("careonex-data", CONT_C).move_to([-4.3, 0.55, 0])
            vlab = serif("ENTRYPOINT: the program", 20, CONT_C).next_to(verb, DOWN, buff=0.12)
            self.play(FadeIn(h35), run_time=0.3)
            self.play(TransformFromCopy(dp.rows[0], verb), run_time=0.9)
            self.play(FadeIn(vlab), run_time=0.4)
            vo.wait_until("CMD is its default argument")
            h36 = light(dp, 1)
            obj = word_box("status", S.GREY).next_to(verb, RIGHT, buff=0.2)
            olab = serif("CMD: default argument", 20, S.GREY).next_to(obj, DOWN, buff=0.45).align_to(obj, LEFT)
            self.play(ReplacementTransform(h35, h36), run_time=0.3)
            self.play(TransformFromCopy(dp.rows[1], obj), run_time=0.8)
            self.play(FadeIn(olab), run_time=0.4)

            vo.wait_until("In the compose file")
            chead = mono("docker-compose.yml", 22, S.WHITE).move_to([0.9, PANEL_TOP + 0.25, 0], aligned_edge=LEFT)
            comp = code_window(["data:", '  command: ["ensure-buckets"]', "ingest:", "  image: careonex/data:local",
                                '  command: ["ingest"]'], [None, 34, 37, 39, 44], 5.7, [0.8, PANEL_TOP])
            self.play(FadeOut(h36), FadeIn(chead), FadeIn(comp), run_time=0.8)
            vo.wait_until("replaces only the argument")
            hc = light(comp, 1)
            new_obj = word_box("ensure-buckets", QUESTION_C).move_to(obj, aligned_edge=LEFT)
            self.play(FadeIn(hc), run_time=0.3)
            self.play(obj.animate.shift(DOWN * 0.9).set_opacity(0), FadeOut(olab),
                      TransformFromCopy(comp.rows[1], new_obj), run_time=1.0)
            self.remove(obj)
            nlab = serif("command: replaces only this", 20, QUESTION_C).next_to(new_obj, DOWN, buff=0.45
                                                                               ).align_to(new_obj, LEFT)
            self.play(FadeIn(nlab), run_time=0.4)

            vo.wait_until("So one image becomes two services")
            img = image_crate("careonex/data:local").move_to([-4.6, -2.0, 0])
            c_data = run_box("data", "careonex-data ensure-buckets").move_to([2.9, -1.15, 0])
            c_ing = run_box("ingest", "careonex-data ingest").move_to([2.9, -2.65, 0])
            a1 = Arrow(img.get_right(), c_data.frame.get_left(), buff=0.1, color=LAYER_C, stroke_width=3)
            a2 = Arrow(img.get_right(), c_ing.frame.get_left(), buff=0.1, color=LAYER_C, stroke_width=3)
            self.play(FadeOut(VGroup(vlab, nlab, hc)), FadeIn(img), run_time=0.6)
            self.play(GrowArrow(a1), ReplacementTransform(VGroup(verb, new_obj), c_data), run_time=1.1)
            vo.wait_until("and ingest runs ingest")
            hc2 = light(comp, 3, 4)
            self.play(FadeIn(hc2), GrowArrow(a2), FadeIn(c_ing, shift=RIGHT * 0.2), run_time=1.0)
            foot = VGroup(mono("src/web/Dockerfile:16", 20, S.GREY),
                          serif('has no ENTRYPOINT, only CMD ["python", "server.py"] (exercise 5)', 20, S.GREY)
                          ).arrange(RIGHT, buff=0.15).to_edge(DOWN, buff=0.45)
            self.play(FadeIn(foot), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not trk])), run_time=0.6)

        # 3 ---------------------------------------------------------------- quick check q3
        with self.voiceover(SAY[2]) as vo:
            qc = quick_check("ingest has no Dockerfile. What does it run?", width=8.0).move_to([0, 2.2, 0])
            snip = code_window(["ingest:", "  image: careonex/data:local", '  command: ["ingest"]'], [37, 39, 44],
                               5.7, [-6.4, 1.0])
            nobuild = serif("no build: line", 22, ERR_C).next_to(snip, DOWN, buff=0.2).align_to(snip, LEFT)
            box = run_box("ingest", "?", width=5.4).move_to([3.4, -0.2, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.7)
            self.play(FadeIn(snip), FadeIn(box), run_time=0.7)
            self.play(FadeIn(nobuild), run_time=0.5)
            vo.wait_until("Careonex data ingest")
            ans = answer_card("careonex-data ingest: data's image, a different CMD", width=8.0).move_to(qc)
            img = image_crate("careonex/data:local").move_to([3.4, -2.3, 0])
            new_cmd = mono("careonex-data ingest", 22, QUESTION_C).move_to(box.cmd, aligned_edge=LEFT)
            up = Arrow(img.get_top(), box.frame.get_bottom(), buff=0.08, color=LAYER_C, stroke_width=3)
            self.play(ReplacementTransform(qc, ans), run_time=0.7)
            self.play(FadeIn(img), GrowArrow(up), Transform(box.cmd, new_cmd), run_time=0.9)
            tag = VGroup(evidence_tag("code"), mono("docker-compose.yml:37-44", 20, S.GREY)
                         ).arrange(RIGHT, buff=0.2).move_to([-6.45, -3.25, 0], aligned_edge=LEFT)
            self.play(FadeIn(tag), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.8))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
