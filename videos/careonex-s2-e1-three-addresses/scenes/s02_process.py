"""S02 · A program is a process.

1. Recipe (program on disk) vs a pot on the flame (process, with a PID ticket).
2. V-E1a: retrieve container -> process box (PID 1, INFERRED) -> uvicorn strip -> FastAPI routes;
   Dockerfile and cli.py panels.
3. The bare run (MEASURED, outside Docker) scrolls; on the last line door 8080 lights; knocks arrive.
4. Start-up makes no AWS call: lazy Bedrock client, /health -> GREEN "no AWS"; a health knock every 5 s.
5. The web container: python server.py, door 8765 (INFERRED); a ghost 443 on the ORANGE side.
6. One recipe, two kitchens: laptop retrieve and the M3 FARGATE copy (deleted 11-26).
7. Quick check: the process stops -> door 8080 goes dark.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C_, BARE_RUN, BARE_RUN_TITLE, CONTAINER_C, DOOR_C, ERR_C, LAPTOP_C, NARRATION, OK_C_,
                    QUESTION_C, ROUTES, answer_card, aws_area, chip, code_lines, deleted_stamp, door, door_dark,
                    envelope_glyph, inferred, mark_ok, milestone, mono, process_box, quick_check, sans, see, serif,
                    source_tag, terminal, tracker)

SAY = NARRATION["S02"]
NB = " "


def ind(s: str) -> str:
    return s


def code_box(lines: list[str], header: str, size: float = 22, colors: dict[int, str] | None = None) -> VGroup:
    """Monospace code panel that keeps leading indentation (shifts each row by its spaces).
    Attributes: .bg, .body (rows; empty lines are invisible spacers)."""
    colors = colors or {}
    cw = mono("x" * 10, size).width / 10
    rows = []
    for i, ln in enumerate(lines):
        n = len(ln) - len(ln.lstrip(" "))
        t = mono(ln.strip() or "|", size, colors.get(i, S.WHITE))
        if not ln.strip():
            t.set_opacity(0)
        t.n_indent = n
        rows.append(t)
    body = VGroup(*rows).arrange(DOWN, buff=0.09, aligned_edge=LEFT)
    for t in rows:
        t.shift(RIGHT * cw * t.n_indent)
    head = mono(header, 20, S.GREY)
    inner = VGroup(head, body).arrange(DOWN, buff=0.16, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.1,
                          stroke_color=S.GREY_DARK, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.bg, g.body = bg, body
    return g


def recipe_card(title_: str = "src/retrieve/", width: float = 2.6, height: float | None = None,
                fracs=(0.7, 0.55, 0.68, 0.45, 0.6)) -> VGroup:
    """A GREY recipe card (a program on disk)."""
    bg = RoundedRectangle(width=width, height=height or width * 1.15, corner_radius=0.1, stroke_color=LAPTOP_C,
                          stroke_width=2.5).set_fill(LAPTOP_C, 0.08)
    head = mono(title_, 22, S.WHITE).next_to(bg.get_top(), DOWN, buff=0.25)
    lines = VGroup(*[Line(LEFT, RIGHT, color=LAPTOP_C, stroke_width=3).set_length(width * f)
                     for f in fracs]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    lines.next_to(head, DOWN, buff=0.3).align_to(head, LEFT)
    return VGroup(bg, head, lines)


def pot_on_flame(scale: float = 1.0) -> VGroup:
    """A BLUE pot on an ORANGE flame (a process: the recipe being cooked now). .flame for flicker."""
    body = Polygon([-1.0, 0.5, 0], [1.0, 0.5, 0], [0.85, -0.55, 0], [-0.85, -0.55, 0],
                   stroke_color=CONTAINER_C, stroke_width=3).set_fill(CONTAINER_C, 0.15)
    rim = Line([-1.2, 0.5, 0], [1.2, 0.5, 0], color=CONTAINER_C, stroke_width=5)
    steam = VGroup(*[ArcBetweenPoints([x, 0.7, 0], [x + 0.05, 1.2, 0], angle=0.8).set_stroke(LAPTOP_C, 2.5)
                     for x in (-0.4, 0.0, 0.4)])
    flame = VGroup(*[Polygon([x - 0.18, -0.95, 0], [x + 0.18, -0.95, 0], [x, -0.6, 0], stroke_width=0)
                     .set_fill(AWS_C_, 0.9) for x in (-0.45, 0.0, 0.45)])
    g = VGroup(body, rim, steam, flame).scale(scale)
    g.flame, g.steam = flame, steam
    return g


def container_frame(name: str, inner: Mobject, width: float, height: float) -> VGroup:
    """A BLUE CONTAINER frame around `inner` with its tag and name top left. .frame"""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.16, stroke_color=CONTAINER_C,
                             stroke_width=2.5).set_fill(CONTAINER_C, 0.05)
    head = VGroup(sans("CONTAINER", 20, CONTAINER_C), mono(name, 26)).arrange(RIGHT, buff=0.2)
    head.next_to(frame.get_corner(UL), DR, buff=0.15)
    inner.next_to(frame.get_bottom(), UP, buff=0.18)
    g = VGroup(frame, head)
    g.frame, g.head = frame, head
    return g


def proc_box(command: str, pid: str = "1", routes: list[str] | None = None, min_width: float = 3.4) -> VGroup:
    """V-E1a at full size (the common.process_box shrinks its text below 20 pt): a BLUE-outline PROCESS box,
    PID badge, command, uvicorn strip and an optional two-column FastAPI route card.
    Attributes: .frame, .tag, .pid, .cmd, .uvicorn, .fastapi (or None), .routes (dict route -> Text)."""
    cmd = mono(command, 22)
    uv_t = VGroup(mono("uvicorn", 22, CONTAINER_C),
                  VGroup(serif("holds the door,", 20, S.GREY), serif("speaks HTTP", 20, S.GREY)
                         ).arrange(DOWN, buff=0.04, aligned_edge=LEFT)).arrange(RIGHT, buff=0.25)
    uv_bg = RoundedRectangle(width=uv_t.width + 0.3, height=uv_t.height + 0.2, corner_radius=0.08,
                             stroke_color=CONTAINER_C, stroke_width=1.5).set_fill(CONTAINER_C, 0.12)
    uv = VGroup(uv_bg, uv_t.move_to(uv_bg))
    rows = [cmd, uv]
    fa, rmap = None, {}
    if routes:
        cols = []
        half = (len(routes) + 1) // 2
        for chunk in (routes[:half], routes[half:]):
            col = VGroup(*[mono(r, 20) for r in chunk]).arrange(DOWN, buff=0.07, aligned_edge=LEFT)
            cols.append(col)
            for r, t in zip(chunk, col):
                rmap[r] = t
        grid = VGroup(*cols).arrange(RIGHT, buff=0.35, aligned_edge=UP)
        head = sans("FASTAPI · ROUTES", 20, CONTAINER_C)
        inner = VGroup(head, grid).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        bg = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.22, corner_radius=0.08,
                              stroke_color=CONTAINER_C, stroke_width=1.5).set_fill(CONTAINER_C, 0.08)
        bg.move_to(inner)
        fa = VGroup(bg, inner)
        rows.append(fa)
    body = VGroup(*rows).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    tag = sans("PROCESS", 20, CONTAINER_C)
    badge = chip(f"PID {pid}", CONTAINER_C, size=20, fill=0.3)
    width = max(min_width, body.width + 0.4, tag.width + badge.width + 0.6)
    frame = RoundedRectangle(width=width, height=body.height + 0.32 + badge.height, corner_radius=0.1,
                             stroke_color=CONTAINER_C, stroke_width=2).set_fill(S.BG, 0.0)
    tag.next_to(frame.get_corner(UL), DR, buff=0.12)
    badge.next_to(frame.get_corner(UR), DL, buff=0.08)
    body.next_to(frame.get_bottom(), UP, buff=0.15).align_to(frame, LEFT).shift(RIGHT * 0.2)
    g = VGroup(frame, tag, badge, body)
    g.frame, g.tag, g.pid, g.cmd, g.uvicorn, g.fastapi, g.routes = frame, tag, badge, cmd, uv, fa, rmap
    return g


def knock(scene, target, start, run_time=0.7, color=S.WHITE):
    """A small envelope rides from `start` to `target` and flashes there."""
    e = envelope_glyph(width=0.3).move_to(start)
    scene.play(FadeIn(e, run_time=0.15))
    scene.play(e.animate.move_to(target), run_time=run_time, rate_func=smooth)
    scene.play(FadeOut(e, scale=0.4), Flash(target, color=color, line_length=0.15, num_lines=8,
                                              flash_radius=0.3), run_time=0.4)


class ProgramIsProcess(VoiceScene):
    def construct(self):
        trk = tracker("retrieve").shift(DOWN * 0.26)

        # 1 ---------------------------------------------------------------- recipe vs cooking
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("A program on disk")
            rec = recipe_card().move_to([-3.9, 0.5, 0])
            rec_cap = serif("program = a recipe on disk", 24, LAPTOP_C).next_to(rec, DOWN, buff=0.3)
            self.play(FadeIn(rec, shift=UP * 0.2), FadeIn(rec_cap), run_time=0.8)
            vo.wait_until("A process is")
            pot = pot_on_flame(0.95).move_to([3.0, 0.6, 0])
            pot_cap = serif("process = the recipe being cooked now", 24, CONTAINER_C).next_to(pot, DOWN, buff=0.35)
            arr = Arrow(rec.get_right(), pot.get_left(), buff=0.3, color=LAPTOP_C, stroke_width=3)
            self.play(GrowArrow(arr), FadeIn(pot, shift=UP * 0.2), FadeIn(pot_cap), run_time=1.0)
            self.play(LaggedStart(*[Indicate(f, scale_factor=1.25, color=S.GOLD) for f in pot.flame], lag_ratio=0.3),
                      run_time=1.0)
            vo.wait_until("The operating system")
            ticket = chip("PID", QUESTION_C, size=26, fill=0.25).rotate(0.12).next_to(pot, UR, buff=-0.1)
            self.play(FadeIn(ticket, shift=DOWN * 0.3, scale=1.4), run_time=0.6)
            gl = chip("PID: the ticket number the OS hands a running process", LAPTOP_C, size=22, mono_font=False,
                      fill=0.06).move_to([0, -2.9, 0])
            self.play(FadeIn(gl, shift=UP * 0.1),
                      LaggedStart(*[Wiggle(f, scale_value=1.15) for f in pot.flame], lag_ratio=0.2), run_time=1.0)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- V-E1a: container, process, uvicorn, FastAPI
        pb = proc_box("careonex-retrieve serve", "1", routes=ROUTES)
        cont = container_frame("retrieve", pb, width=pb.width + 0.4, height=pb.height + 0.72)
        cont_all = VGroup(cont, pb)
        cont_all.move_to([-6.45 + cont.frame.width / 2, 0.0, 0]).align_to([0, 2.95, 0], UP)
        cmd, uv, fa = pb.cmd, pb.uvicorn, pb.fastapi
        d80 = door("8080", height=0.6).next_to(cont.frame, RIGHT, buff=0.0)
        door_dark(d80)
        grp = VGroup(cont_all, d80)
        RX = d80.get_right()[0] + 0.3          # left edge of the free right-hand area
        RC = (RX + 6.5) / 2
        RW = 6.5 - RX

        dock = code_box(["ENV ... PORT=8080 ...", "EXPOSE 8080", 'ENTRYPOINT ["careonex-retrieve"]', 'CMD ["serve"]'],
                          header="src/retrieve/Dockerfile:19-22",
                          colors={2: CONTAINER_C, 3: CONTAINER_C})
        cli = code_box(["uvicorn.run(", ind('  "careonex_retrieve.app:app",'),
                          ind('  host="0.0.0.0", port=args.port,'), ind('  log_level="info")')],
                         header="cli.py:24-28 · reformatted",
                         colors={2: CONTAINER_C})
        panels = VGroup(dock, cli).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        panels.move_to([RC, 1.05, 0])
        pid_tag = VGroup(inferred("PID 1 · until capture L1"), see("E6", size=20)).arrange(RIGHT, buff=0.2)
        pid_tag.next_to(cont.frame, DOWN, buff=0.25).align_to(cont.frame, LEFT)

        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(rec, rec_cap, pot, pot_cap, arr, ticket, gl)), run_time=0.6)
            self.play(Create(cont.frame), FadeIn(cont.head), FadeIn(d80), run_time=0.8)
            self.play(FadeIn(dock, shift=LEFT * 0.2), run_time=0.6)
            self.play(Create(pb.frame), FadeIn(pb.tag), AddTextLetterByLetter(cmd), run_time=1.2)
            self.play(Indicate(dock.body[2], color=CONTAINER_C), Indicate(dock.body[3], color=CONTAINER_C), run_time=0.8)
            vo.wait_until("In its container")
            self.play(FadeIn(pb.pid, scale=1.6), run_time=0.5)
            self.play(FadeIn(pid_tag, shift=UP * 0.1), Indicate(pb.pid, color=QUESTION_C), run_time=0.8)
            vo.wait_until("It starts uvicorn")
            self.play(FadeIn(cli, shift=LEFT * 0.2), run_time=0.5)
            self.play(FadeIn(uv, shift=DOWN * 0.15), Indicate(cli.body[1], color=CONTAINER_C), run_time=0.9)
            vo.wait_until("Inside uvicorn sits FastAPI")
            self.play(FadeIn(fa, shift=DOWN * 0.15), run_time=0.8)
            vo.wait_until("like slash health")
            self.play(Indicate(pb.routes["GET /health"], color=QUESTION_C),
                      Indicate(pb.routes["POST /retrieve"], color=QUESTION_C), run_time=1.0)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- the bare run; the door lights
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(dock, cli, pid_tag)), run_time=0.5)
            term = terminal(BARE_RUN, title=BARE_RUN_TITLE, size=20)
            if term.width > 12.6:
                term.scale_to_fit_width(12.6)
            term.move_to([0, -3.55 + term.height / 2, 0])
            for r in term.rows:
                r.set_opacity(0)
            meas = source_tag("measured", "scratch run · outside Docker").move_to([RC, 1.4, 0])
            self.play(FadeIn(VGroup(term.bar, term[1], term[2], term.body.bg)), FadeIn(meas), run_time=0.6)
            for i, anchor in enumerate(["It prints", "says the key", "says lookups", "and ends with"]):
                vo.wait_until(anchor)
                self.play(term.rows[i].animate.set_opacity(1), run_time=0.5)
            vo.wait_until("Uvicorn running")
            self.play(d80.rect.animate.set_stroke(DOOR_C).set_fill(DOOR_C, 0.6), d80.num.animate.set_color(DOOR_C),
                      Indicate(term.rows[3], color=DOOR_C, scale_factor=1.03), run_time=0.8)
            self.play(Flash(d80.rect, color=DOOR_C, flash_radius=0.4), run_time=0.5)
            vo.wait_until("To serve means")
            wait_lab = serif("serve = wait at the door for knocks, forever", 24, DOOR_C)
            wait_lab.move_to([RC, 2.3, 0])
            if wait_lab.width > RW:
                wait_lab.scale_to_fit_width(RW)
            self.play(FadeIn(wait_lab), run_time=0.5)
            for k in range(3):
                knock(self, d80.rect.get_right(), [5.8, 0.8 + 0.35 * (k - 1), 0], run_time=0.6, color=DOOR_C)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- no AWS at start-up; /health is free
        app = code_box(["_runtime = None",
                          "def runtime():",
                          ind("  if _runtime is None:"),
                          ind("    _runtime = session().client(...)"),
                          ind("  return _runtime"),
                          '@app.get("/health")',
                          "def health():",
                          ind('  return {"ok": True, "mock": True}')],
                         header="app.py:58-62 · 91-99 · reformatted",
                         colors={2: QUESTION_C, 3: AWS_C_, 5: OK_C_, 7: OK_C_})
        if app.width > RW:
            app.scale_to_fit_width(RW)
        app.move_to([RC, 0.6, 0])
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(term, meas, wait_lab)), run_time=0.5)
            vo.wait_until("it makes no AWS call")
            noaws = chip("start-up: no AWS call", OK_C_, size=22, mono_font=False, fill=0.1)
            noaws.next_to(cont.frame, DOWN, buff=0.3).align_to(cont.frame, LEFT)
            self.play(FadeIn(noaws, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("The Bedrock client")
            self.play(FadeIn(app, shift=LEFT * 0.2), run_time=0.8)
            self.play(Indicate(app.body[2], color=QUESTION_C), Indicate(app.body[3], color=AWS_C_), run_time=1.0)
            vo.wait_until("and slash health")
            hr = SurroundingRectangle(VGroup(app.body[5], app.body[7]), color=OK_C_, buff=0.08, corner_radius=0.06)
            ok = mark_ok(0.22).next_to(pb.routes["GET /health"], RIGHT, buff=0.1)
            self.play(Create(hr), FadeIn(ok, scale=1.5), run_time=0.7)
            vo.wait_until("That is why")
            hb = VGroup(sans("health check", 20, OK_C_), mono("every 5 s", 20, OK_C_)).arrange(DOWN, buff=0.04)
            hb.next_to(noaws, RIGHT, buff=0.4)
            born = milestone("c7aa75f · 10-04 · /health born with the first tool call").move_to([0, -3.2, 0])
            self.play(FadeIn(hb), FadeIn(born), run_time=0.5)
            for _ in range(2):
                knock(self, d80.rect.get_right(), hb.get_top() + UP * 0.1, run_time=0.5,
                      color=OK_C_)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- the web container
        wpb = proc_box("python server.py", "1")
        wcont = container_frame("web", wpb, width=wpb.width + 0.4, height=wpb.height + 0.85)
        wall = VGroup(wcont, wpb).move_to([RX + 0.2 + wcont.frame.width / 2, 1.2, 0])
        d87 = door("8765", height=0.6).next_to(wcont.frame, RIGHT, buff=0.0)
        listen = VGroup(serif("listening on 0.0.0.0:8765", 22, S.GREY), serif("inside the container", 22, S.GREY)
                        ).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
        listen.next_to(wcont.frame, DOWN, buff=0.25).align_to(wcont.frame, LEFT)
        wtag = inferred("Dockerfile:13-14 · until L1").next_to(listen, DOWN, buff=0.15).align_to(listen, LEFT)
        ghost = door("443", height=0.6, ghost=True, color=AWS_C_).move_to([6.0, 1.2, 0])
        ghost_lab = sans("AWS", 20, AWS_C_).next_to(ghost, UP, buff=0.15)
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(app, hr, hb, born)), run_time=0.5)
            self.play(Create(wcont.frame), FadeIn(wcont.head), FadeIn(wpb), run_time=1.0)
            vo.wait_until("behind door")
            self.play(FadeIn(d87, shift=LEFT * 0.1), FadeIn(listen), FadeIn(wtag), run_time=0.7)
            self.play(Flash(d87.rect, color=DOOR_C, flash_radius=0.4), FadeIn(ghost), FadeIn(ghost_lab), run_time=0.6)
            self.wait(vo.remaining())

        # 6 ---------------------------------------------------------------- one recipe, two kitchens
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(wall, d87, listen, wtag, ghost, ghost_lab, ok, noaws)), run_time=0.5)
            area = aws_area(width=6.2, height=4.8).move_to([3.35, 0.45, 0])
            fpb = proc_box("careonex-retrieve serve", "1")
            far_outline = DashedVMobject(RoundedRectangle(width=fpb.width + 0.4, height=fpb.height + 0.75,
                                                          corner_radius=0.14, stroke_color=AWS_C_, stroke_width=2),
                                         num_dashes=40)
            far_lab = sans("FARGATE TASK", 20, AWS_C_).next_to(far_outline.get_top(), DOWN, buff=0.08)
            fpb.move_to(far_outline).shift(DOWN * 0.15)
            far = VGroup(far_outline, far_lab, fpb).move_to([3.35, 0.45, 0])
            rec2 = recipe_card(width=2.5, height=1.4, fracs=(0.7, 0.5)).move_to([-0.6, -2.55, 0])
            self.play(FadeIn(rec2, shift=DOWN * 0.2), run_time=0.6)
            vo.wait_until("The retrieve on your laptop")
            a1 = Arrow(rec2.get_left(), cont.frame.get_bottom() + RIGHT * 1.0, buff=0.1, color=LAPTOP_C, stroke_width=3)
            self.play(GrowArrow(a1), Indicate(cont.frame, color=CONTAINER_C), run_time=0.7)
            vo.wait_until("and the retrieve that ran")
            a2 = Arrow(rec2.get_right(), area.frame.get_bottom() + LEFT * 1.4, buff=0.1, color=LAPTOP_C, stroke_width=3)
            self.play(FadeIn(area), FadeIn(far), GrowArrow(a2), run_time=1.0)
            vo.wait_until("but two different")
            cap = serif("one program · two processes", 30, QUESTION_C).move_to([3.6, -2.75, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), Indicate(pb.pid), Indicate(fpb.pid), run_time=0.8)
            dele = deleted_stamp().move_to(far_outline.get_corner(DR) + LEFT * 0.9)
            self.play(FadeIn(dele, scale=1.5), run_time=0.5)
            vo.wait_until("That is the third")
            three = chip("address 3 from the opening", QUESTION_C, size=20, mono_font=False, fill=0.1)
            three.next_to(far_outline, DOWN, buff=0.12)
            self.play(FadeIn(three), run_time=0.5)
            self.wait(vo.remaining())

        # 7 ---------------------------------------------------------------- quick check: no process, no door
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(VGroup(area, far, rec2, a1, a2, cap, dele, three)), run_time=0.5)
            qhead = sans("QUICK CHECK", 20, QUESTION_C)
            qbody = VGroup(serif("If retrieve's process stops,", 28), serif("what happens to door 8080?", 28)
                           ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            qin = VGroup(qhead, qbody).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
            qbg = RoundedRectangle(width=qin.width + 0.5, height=qin.height + 0.4, corner_radius=0.12,
                                   stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
            qin.move_to(qbg)
            qc = VGroup(qbg, qin).move_to([RC, 1.4, 0])
            self.play(FadeIn(qc, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("It goes dark")
            self.play(pb.animate.set_opacity(0.12), run_time=0.7)
            self.play(d80.rect.animate.set_stroke(S.GREY_DARK).set_fill(S.GREY_DARK, 0.1),
                      d80.num.animate.set_color(S.GREY_DARK), run_time=0.6)
            ans = answer_card("It goes dark. No process, no door.", width=RW, size=30).next_to(qc, DOWN, buff=0.35)
            self.play(FadeIn(ans, shift=UP * 0.15), run_time=0.6)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(grp, qc, ans, trk)), run_time=0.8)
