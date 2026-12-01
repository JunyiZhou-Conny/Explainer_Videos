"""S11 · The seating chart (SeatingChart).

docker-compose.yml (163 lines @ b75a300) scrolls past a window on the left with a minimap; on the right the seating
chart: nine seats that gain an image crate, a settings sticky, lent folders, doors and "waits for" arrows as each
clause is spoken. Then the x-aws-env stamp (docker-compose.yml:12-17; `environment: *aws-env` on 5 services,
`<<: *aws-env` + extra lines on 4; kb-sync adds CAREONEX_KB_ROLE_ARN), the `:-` sticky note with its fallback and the
`:?` note that refuses to stick (docker-compose.cloud.yml:10, 14; docker-compose.cross-encoder.yml:22), the retrieve
service in full (lines 94-110) with each key flying onto a BLUE box diagram, and the deliverable 2b end card
(MEASURED: grep -n '${' docker-compose.yml docker-compose.mock.yml | grep -v ':-' -> only ${HOME}, line 22).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONNY_C, CONT_C, ERR_C, LAYER_C, NARRATION, OK_C, PORT_C, QUESTION_C, RETRIEVE_SERVICE,
                    chip, course_tag, crate, door, evidence_tag, mark_bad, mark_ok, mono, probe_tick, sans, serif,
                    text_panel)

SAY = NARRATION["S11"]

COMPOSE_TOP = [
    'x-aws-env: &aws-env', '  AWS_PROFILE: ${AWS_PROFILE:-…', '  AWS_DEFAULT_REGION: ${AWS_DE…',
    '  AWS_SDK_LOAD_CONFIG: "1"', '  # Leave empty to use ac215-p…', '  CAREONEX_KB_BUCKET: ${CAREON…', '',
    'x-mounts: &mounts', '  volumes:', '    # SSO token cache lives un…', '    - ${HOME}/.aws:/home/app/.…',
    '    # Pipeline outputs: snapsh…', '    - ./data:/data', '', 'services:', '  # 1. Ensure the knowledge bu…',
    '  data:', '    profiles: [pipeline]', '    build: ./src/data', '    image: careonex/data:local',
    '    environment: *aws-env', '    <<: *mounts', '    command: ["ensure-buckets"]', '',
    '  # 2. Catalog sources -> raw/…', '  ingest:', '    profiles: [pipeline]', '    image: careonex/data:local',
    '    depends_on:', '      data: { condition: servi…', '    environment: *aws-env', '    <<: *mounts',
    '    command: ["ingest"]', '', '  # 3. raw/ PDF+HTML -> clean …', '  extract:', '    profiles: [pipeline]',
    '    build: ./src/extract', '    image: careonex/extract:lo…', '    depends_on:',
    '      ingest: { condition: ser…', '    environment: *aws-env', '    <<: *mounts', '    command: ["run"]', '',
    '  # 4. text/ -> section-aware …', '  chunk:', '    profiles: [pipeline]', '    build: ./src/chunk',
    '    image: careonex/chunk:local', '    depends_on:', '      extract: { condition: se…',
    '    environment: *aws-env', '    <<: *mounts', '    command: ["run"]', '', '  # 5. Checks before indexing:…',
    '  #    Writes data/<date>/vali…', '  validate:', '    profiles: [pipeline]', '    build: ./src/validate',
    '    image: careonex/validate:l…', '    depends_on:', '      chunk: { condition: serv…',
    '    environment: *aws-env', '    <<: *mounts', '    command: ["run"]', '', '  # 6. S3 Vectors index + Bedr…',
    '  kb-sync:', '    profiles: [pipeline]', '    build: ./src/kb-sync', '    image: careonex/kb-sync:lo…',
    '    depends_on:', '      validate: { condition: s…', '    environment:', '      <<: *aws-env',
    '      CAREONEX_KB_ROLE_ARN: ${…', '    <<: *mounts', '    command: ["sync"]', '',
    '  # 7. Retrieval API (long-run…', '  retrieve:', '    build: ./src/retrieve', '    image: careonex/retrieve:l…',
    '    environment:', '      <<: *aws-env', '      CAREONEX_KB_ID: ${CAREON…', '    <<: *mounts',
    '    # 127.0.0.1 only: locally …', '    # call POST /retrieve and …', '    ports:',
    '      - "127.0.0.1:8080:8080"', '    healthcheck:', '      test: ["CMD", "python", …', '      interval: 5s',
    '      timeout: 3s', '      retries: 10', '    command: ["serve"]',
]  # docker-compose.yml:12-110 @ b75a300, cut at 31 characters


SEATS = [("data", 1.85, 1.05), ("ingest", 1.85, 3.3), ("extract", 1.85, 5.55),
         ("kb-sync", 0.35, 1.05), ("validate", 0.35, 3.3), ("chunk", 0.35, 5.55),
         ("web", -1.15, 1.05), ("retrieve", -1.15, 3.3), ("voice-smoke", -1.15, 5.55)]
WAITS = [("ingest", "data"), ("extract", "ingest"), ("chunk", "extract"), ("validate", "chunk"),
         ("kb-sync", "validate"), ("web", "retrieve"), ("voice-smoke", "retrieve")]
PLAIN = ["data", "ingest", "extract", "chunk", "validate"]          # environment: *aws-env
PLUS = ["kb-sync", "retrieve", "voice-smoke", "web"]                 # environment: <<: *aws-env + more
DOORS = {"retrieve": "8080", "web": "8765"}


# ------------------------------------------------------------------ local helpers
def seat(name: str) -> VGroup:
    r = RoundedRectangle(width=1.95, height=1.0, corner_radius=0.12, stroke_color=CONT_C,
                         stroke_width=2.5).set_fill(CONT_C, 0.08)
    t = mono(name, 20, S.WHITE).move_to(r.get_center() + UP * 0.24)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def mini_crate() -> VGroup:
    r = Rectangle(width=0.34, height=0.22, stroke_color=LAYER_C, stroke_width=2).set_fill(LAYER_C, 0.4)
    return VGroup(r, Line(r.get_left(), r.get_right(), color=LAYER_C, stroke_width=1))


def mini_sticky() -> VGroup:
    sq = Square(0.24, stroke_width=0).set_fill(QUESTION_C, 0.9)
    return VGroup(sq)


def mini_folder(color=S.GREY) -> VGroup:
    body = Rectangle(width=0.3, height=0.2, stroke_color=color, stroke_width=1.5).set_fill(color, 0.3)
    tab = Rectangle(width=0.12, height=0.06, stroke_width=0).set_fill(color, 0.8)
    tab.next_to(body, UP, buff=0).align_to(body, LEFT)
    return VGroup(body, tab)


def mini_door() -> VGroup:
    return VGroup(RoundedRectangle(width=0.16, height=0.28, corner_radius=0.03, stroke_color=PORT_C,
                                   stroke_width=2).set_fill(PORT_C, 0.4))


def rubber_stamp(label: str = "aws-env") -> VGroup:
    base = RoundedRectangle(width=1.5, height=0.42, corner_radius=0.06, stroke_color=QUESTION_C,
                            stroke_width=3).set_fill(QUESTION_C, 0.25)
    t = mono(label, 20, QUESTION_C).move_to(base)
    neck = Rectangle(width=0.22, height=0.3, stroke_width=0).set_fill(S.GREY, 1).next_to(base, UP, buff=0)
    knob = Circle(radius=0.2, stroke_width=0).set_fill(S.GREY, 1).next_to(neck, UP, buff=-0.04)
    g = VGroup(knob, neck, base, t)
    g.base = base
    return g


def imprint(plus: bool = False) -> VGroup:
    t = mono("aws-env", 20, QUESTION_C)
    r = RoundedRectangle(width=t.width + 0.16, height=0.32, corner_radius=0.05, stroke_color=QUESTION_C,
                         stroke_width=2)
    t.move_to(r)
    g = VGroup(r, t)
    if plus:
        g.add(sans("+1", 20, AWS_C).next_to(r, RIGHT, buff=0.06))
    return g


def indented_panel(src_lines, size: float = 20, pad: float = 0.25) -> VGroup:
    """Like the kit's text_panel, but keeps YAML indentation by shifting each row (no-break spaces have no
    width in this renderer)."""
    rows = VGroup(*[mono(l.strip(), size, S.WHITE) for l in src_lines]).arrange(DOWN, buff=0.12,
                                                                                aligned_edge=LEFT)
    for r, l in zip(rows, src_lines):
        r.shift(RIGHT * 0.165 * (len(l) - len(l.lstrip(" "))))
    bg = RoundedRectangle(width=rows.width + 2 * pad, height=rows.height + 2 * pad, corner_radius=0.14,
                          stroke_color=S.GREY_DARK, stroke_width=2).set_fill(S.GREY_DARKER, 1)
    rows.move_to(bg)
    g = VGroup(bg, rows)
    g.bg, g.rows = bg, rows
    return g


def note_card(lines, color=S.GREY, size=20):
    body = VGroup(*[serif(s, size, color) for s in lines]).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
    return body


def big_sticky(name: str, w: float = 4.6, h: float = 1.35, color=QUESTION_C) -> VGroup:
    bg = Rectangle(width=w, height=h, stroke_width=0).set_fill(color, 0.92)
    fold = Polygon(bg.get_corner(DR) + LEFT * 0.25, bg.get_corner(DR), bg.get_corner(DR) + UP * 0.25,
                   stroke_width=0).set_fill(S.GREY_DARK, 1)
    n = mono(name, 22, S.BG).move_to(bg.get_center() + UP * 0.3)
    g = VGroup(bg, fold, n)
    g.bg, g.name = bg, n
    g.slot = bg.get_center() + DOWN * 0.25
    return g


class SeatingChart(VoiceScene):
    def construct(self):
        # 0 ---------------------------------------------------------------- the file and the chart
        with self.voiceover(SAY[0]) as vo:
            code_tag = evidence_tag("code").move_to([0, -3.35, 0]).to_edge(RIGHT, buff=0.55)
            course = course_tag("AC215 L4 27:44").next_to(code_tag, LEFT, buff=0.2)

            win = RoundedRectangle(width=5.5, height=5.3, corner_radius=0.12, stroke_color=S.GREY_DARK,
                                   stroke_width=2).set_fill(S.GREY_DARKER, 1).move_to([-3.8, -0.05, 0])
            head = VGroup(mono("docker-compose.yml", 20, S.WHITE), serif("163 lines", 20, S.GREY)
                          ).arrange(RIGHT, buff=0.2).next_to(win, UP, buff=0.12).align_to(win, LEFT)
            SHOWN = COMPOSE_TOP[:52]
            lines = VGroup(*[mono(l.replace("  ", "  ") if l.strip() else "|", 20,
                                  S.GREY if l.strip().startswith("#") else S.WHITE).set_opacity(1 if l.strip() else 0)
                             for l in SHOWN]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            for row, src in zip(lines, SHOWN):
                row.shift(RIGHT * 0.165 * (len(src) - len(src.lstrip(" "))))
            lines.next_to(win.get_top(), DOWN, buff=0.2).align_to(win, LEFT).shift(RIGHT * 0.25)
            w_top, w_bot = win.get_top()[1] - 0.12, win.get_bottom()[1] + 0.12

            offset = ValueTracker(0)
            y0 = lines.get_center()[1]

            def clip(g):
                g.set_y(y0 + offset.get_value())
                for row, src in zip(g, SHOWN):
                    y = row.get_center()[1]
                    row.set_opacity(1 if (w_bot < y < w_top and src.strip()) else 0)
            lines.add_updater(clip)
            clip(lines)
            edge = win.copy().set_fill(opacity=0).set_z_index(6)
            head.set_z_index(6)
            # minimap: 163 thin bars, a viewport box
            mm = VGroup(*[Line(LEFT * 0.14, LEFT * 0.14 + RIGHT * (0.08 + 0.2 * ((i * 37) % 11) / 10),
                               color=S.GREY_DARK, stroke_width=1.2).shift(DOWN * i * 0.03) for i in range(163)])
            mm.move_to([-0.6, -0.05, 0]).set_z_index(6)
            view = Rectangle(width=0.4, height=5.3 / (0.39 * 163) * mm.height, stroke_color=QUESTION_C,
                             stroke_width=1.5).move_to(mm.get_top(), aligned_edge=UP).set_z_index(7)

            self.play(FadeIn(win), FadeIn(edge), FadeIn(head), FadeIn(lines), FadeIn(mm), FadeIn(view),
                      FadeIn(course), FadeIn(code_tag), run_time=0.9)
            scroll_total = lines.height - 4.8
            self.play(offset.animate.increment_value(scroll_total * 0.25),
                      view.animate.shift(DOWN * mm.height * 0.12), run_time=vo.until("Think of it"),
                      rate_func=linear)

            seats = {n: seat(n).move_to([x, y, 0]) for n, y, x in SEATS}
            title_c = sans("SEATING CHART", 22, CONT_C).move_to([3.3, 2.95, 0])
            capt = serif("which boxes exist", 26, S.WHITE).move_to([3.3, -2.35, 0])
            self.play(FadeIn(title_c), LaggedStart(*[FadeIn(s, scale=0.9) for s in seats.values()], lag_ratio=0.08),
                      FadeIn(capt), offset.animate.increment_value(scroll_total * 0.1),
                      view.animate.shift(DOWN * mm.height * 0.05), run_time=1.4)

            def icon_slot(n, k):
                f = seats[n].frame
                return f.get_left() + RIGHT * (0.3 + 0.45 * k) + UP * (f.get_center()[1] - f.get_left()[1] - 0.2)

            def step(text, anchor, k, make, names=None):
                vo.wait_until(anchor)
                names = names or [n for n, _, _ in SEATS]
                icons = VGroup(*[make().move_to(icon_slot(n, k)) for n in names])
                new_c = serif(text, 26, S.WHITE).move_to(capt)
                self.play(Transform(capt, new_c), LaggedStart(*[FadeIn(i, scale=0.5) for i in icons], lag_ratio=0.05),
                          offset.animate.increment_value(scroll_total * 0.12), view.animate.shift(DOWN * mm.height * 0.06),
                          run_time=0.9)
                return icons

            ic1 = step("which image each uses", "which image each uses", 0, mini_crate)
            ic2 = step("which settings and folders", "which settings and folders", 1, mini_sticky)
            ic3 = VGroup(*[mini_folder().move_to(icon_slot(n, 2)) for n, _, _ in SEATS])
            self.play(LaggedStart(*[FadeIn(i, scale=0.5) for i in ic3], lag_ratio=0.05), run_time=0.6)
            ic4 = step("which doors it opens", "which doors it opens", 3, mini_door, list(DOORS))
            vo.wait_until("and who waits for whom")
            waits = VGroup()
            for a, b in WAITS:
                fa, fb = seats[a].frame, seats[b].frame
                d = fb.get_center() - fa.get_center()
                if abs(d[0]) > abs(d[1]):
                    s, e = (fa.get_left(), fb.get_right()) if d[0] < 0 else (fa.get_right(), fb.get_left())
                    if a == "voice-smoke":
                        s, e = fa.get_top() + LEFT * 0.4, fb.get_top() + RIGHT * 0.4
                        waits.add(CurvedArrow(s, e, angle=0.9, color=QUESTION_C, stroke_width=3, tip_length=0.14))
                        continue
                else:
                    s, e = fa.get_top(), fb.get_bottom()
                waits.add(Arrow(s, e, buff=0.02, color=QUESTION_C, stroke_width=3, tip_length=0.14,
                                max_tip_length_to_length_ratio=0.5))
            new_c = serif("who waits for whom", 26, S.WHITE).move_to(capt)
            self.play(Transform(capt, new_c), LaggedStart(*[GrowArrow(w) if isinstance(w, Arrow) else Create(w)
                                                            for w in waits], lag_ratio=0.1),
                      offset.animate.increment_value(scroll_total * 0.12), view.animate.shift(DOWN * mm.height * 0.06),
                      run_time=1.2)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- copy-paste stamps
        with self.voiceover(SAY[1]) as vo:
            lines.clear_updaters()
            self.play(FadeOut(VGroup(win, edge, head, lines, mm, view, ic1, ic2, ic3, ic4, waits, capt)),
                      run_time=0.6)
            p1 = text_panel(["x-aws-env: &aws-env"], size=22, border=QUESTION_C)
            n1 = note_card(["docker-compose.yml:12-17", "defined once"])
            g1 = VGroup(p1, n1).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            p2 = text_panel(["environment: *aws-env"], size=22)
            n2 = note_card(["paste: data, ingest, extract,", "chunk, validate"])
            g2 = VGroup(p2, n2).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            p3 = text_panel(["environment:", "  <<: *aws-env", "  CAREONEX_KB_ROLE_ARN: ${…}"], size=22)
            n3 = note_card(["paste, then add: kb-sync,", "retrieve, voice-smoke, web"])
            g3 = VGroup(p3, n3).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            left = VGroup(g1, g2, g3).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
            left.move_to([-6.5 + left.width / 2, 0.2, 0])
            self.play(FadeIn(g1, shift=RIGHT * 0.2), run_time=0.6)
            stamp = rubber_stamp().next_to(p1, RIGHT, buff=0.3).set_z_index(9)
            self.play(FadeIn(stamp, shift=DOWN * 0.2), run_time=0.4)

            vo.wait_until("One block of AWS settings")
            self.play(Indicate(p1, color=QUESTION_C, scale_factor=1.04), run_time=0.6)
            vo.wait_until("and stamped onto all nine")
            self.play(FadeIn(g2, shift=RIGHT * 0.2), run_time=0.4)
            prints = {}

            def press(n, plus=False):
                f = seats[n].frame
                target = f.get_center() + DOWN * 0.2
                self.play(stamp.animate.move_to(target + UP * 0.45), run_time=0.22)
                self.play(stamp.animate.shift(DOWN * 0.25), run_time=0.08)
                im = imprint(plus).move_to(target)
                if plus:
                    im.shift(RIGHT * 0.1)
                self.add(im)
                prints[n] = im
                self.play(stamp.animate.shift(UP * 0.25), run_time=0.1)

            for n in PLAIN:
                press(n)
            vo.wait_until("a few services take the stamp")
            self.play(FadeIn(g3, shift=RIGHT * 0.2), run_time=0.4)
            for n in PLUS:
                press(n, plus=True)
            self.play(FadeOut(stamp), run_time=0.3)

            vo.wait_until("On K B sync")
            hl = SurroundingRectangle(p3.rows[2], color=AWS_C, buff=0.05)
            hk = SurroundingRectangle(seats["kb-sync"], color=AWS_C, buff=0.06)
            self.play(Create(hl), Create(hk), run_time=0.5)
            vo.wait_until("then adds one more")
            role = VGroup(sans("+1 =", 20, AWS_C), serif("the role the knowledge base uses", 22, S.WHITE)
                          ).arrange(RIGHT, buff=0.12).move_to([3.3, -2.35, 0])
            self.play(FadeIn(role), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(left, hl, hk, role, title_c, *seats.values(), *prints.values())), run_time=0.6)

        # 2 ---------------------------------------------------------------- :- and :?
        with self.voiceover(SAY[2]) as vo:
            line1 = mono("AWS_PROFILE: ${AWS_PROFILE:-careonex-team}", 24, S.WHITE,
                         t2c={":-": QUESTION_C}).move_to([0, 2.7, 0])
            src1 = mono("docker-compose.yml:13", 20, S.GREY).next_to(line1, DOWN, buff=0.1)
            st = big_sticky("AWS_PROFILE").move_to([1.6, 0.6, 0])
            shell = chip("your shell / .env", S.WHITE, size=22, mono_font=False).move_to([-4.2, 0.6, 0])
            fb = chip("careonex-team", S.GREY, size=22).move_to([1.6, -1.2, 0])
            fb_l = serif("fallback, after :-", 20, S.GREY).next_to(fb, DOWN, buff=0.1)
            arr = Arrow(shell.get_right(), st.bg.get_left(), buff=0.1, color=S.WHITE, stroke_width=3)
            self.play(FadeIn(line1), FadeIn(src1), FadeIn(st), run_time=0.6)
            self.play(FadeIn(shell), GrowArrow(arr), FadeIn(fb), FadeIn(fb_l), run_time=0.6)
            val = mono("<your profile>", 22, S.BG).move_to(shell)
            self.play(val.animate.move_to(st.slot), run_time=0.8)
            vo.wait_until("and if there is none")
            empty = serif("(not set)", 22, S.GREY).move_to(shell)
            self.play(FadeOut(val), Transform(shell, chip("your shell / .env", S.GREY_DARK, size=22,
                                                               mono_font=False).move_to(shell)),
                      FadeIn(empty.next_to(shell, DOWN, buff=0.12)), arr.animate.set_opacity(0.25), run_time=0.5)
            vo.wait_until("fall back to careonex team")
            v2 = fb[1].copy()
            self.play(v2.animate.move_to(st.slot).set_color(S.BG), run_time=0.8)

            vo.wait_until("A different form")
            self.play(FadeOut(VGroup(line1, src1, st, shell, fb, fb_l, arr, empty, v2)), run_time=0.5)
            line2 = mono("${CAREONEX_RETRIEVE_API_KEY:?export CAREONEX_RETRIEVE_API_KEY first …}", 20,
                         S.WHITE, t2c={":?": ERR_C}).move_to([0, 2.7, 0])
            st2 = big_sticky("CAREONEX_RETRIEVE_API_KEY", w=5.0, color=ERR_C).move_to([0, 1.4, 0])
            card = RoundedRectangle(width=2.6, height=1.0, corner_radius=0.12, stroke_color=CONT_C,
                                    stroke_width=2.5).set_fill(CONT_C, 0.1).move_to([0, -0.6, 0])
            card_l = mono("web", 22, S.WHITE).move_to(card)
            self.play(FadeIn(line2), FadeIn(card), FadeIn(card_l), FadeIn(st2), run_time=0.6)
            vo.wait_until("refuses to start")
            self.play(st2.animate.move_to(card.get_top() + UP * 0.75), run_time=0.5, rate_func=rush_into)
            self.play(st2.animate.shift(UP * 0.6).rotate(0.25), run_time=0.4, rate_func=rush_from)
            no = VGroup(mark_bad(0.28), serif("Compose won't start until you set it", 24, ERR_C)
                        ).arrange(RIGHT, buff=0.15).next_to(card, DOWN, buff=0.25)
            self.play(FadeIn(no), run_time=0.4)
            vo.wait_until("That form appears only")
            files = VGroup(chip("docker-compose.cloud.yml:10, 14", S.GREY, size=20),
                           chip("docker-compose.cross-encoder.yml:22", S.GREY, size=20)).arrange(DOWN, buff=0.12)
            opt = sans("OPTIONAL EXTRA FILES", 20, S.GREY)
            fg = VGroup(opt, files).arrange(RIGHT, buff=0.25).move_to([0, -2.4, 0])
            self.play(FadeIn(fg, shift=LEFT * 0.2), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(line2, st2, card, card_l, no, fg)), run_time=0.6)

        # 3 ---------------------------------------------------------------- retrieve in full
        with self.voiceover(SAY[3]) as vo:
            pan = indented_panel(RETRIEVE_SERVICE)
            psrc = mono("docker-compose.yml:94-110 (condensed)", 20, S.GREY)
            pg = VGroup(psrc, pan).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            pg.move_to([-6.5 + pg.width / 2, 0.15, 0])
            rows = pan.rows
            box = RoundedRectangle(width=2.0, height=1.3, corner_radius=0.14, stroke_color=CONT_C,
                                   stroke_width=3).set_fill(CONT_C, 0.12).move_to([3.9, -0.25, 0])
            bname = mono("retrieve", 22, S.WHITE).move_to(box.get_center() + UP * 0.3)
            self.play(FadeIn(pg), FadeIn(box), FadeIn(bname), run_time=0.8)

            targets = {}
            b_build = chip("build: ./src/retrieve", S.GREY, size=20).move_to([3.9, 3.0, 0])
            b_img = crate("careonex/retrieve:local", width=4.0, height=0.6, size=20).move_to([3.9, 2.0, 0])
            b_env = VGroup(Square(0.5, stroke_width=0).set_fill(QUESTION_C, 0.9),
                           serif("settings", 20, QUESTION_C)).arrange(DOWN, buff=0.08).next_to(box, LEFT, buff=0.35)
            b_mnt = VGroup(VGroup(mini_folder(LAYER_C).scale(1.6), mono("~/.aws", 20, S.WHITE)).arrange(RIGHT, buff=0.1),
                           VGroup(mini_folder(LAYER_C).scale(1.6), mono("./data", 20, S.WHITE)).arrange(RIGHT, buff=0.1)
                           ).arrange(RIGHT, buff=0.4).next_to(box, DOWN, buff=0.35)
            b_port = VGroup(door("8080"), serif("127.0.0.1", 20, PORT_C), serif("only", 20, PORT_C)).arrange(DOWN, buff=0.06)
            b_port.next_to(box, RIGHT, buff=0.12)
            b_hc = VGroup(probe_tick(True, 0.3), serif("/health every 5 s", 20, S.WHITE)).arrange(RIGHT, buff=0.12)
            b_hc.next_to(b_mnt, DOWN, buff=0.3)
            b_cmd = mono("serve", 22, CONT_C).move_to(box.get_center() + DOWN * 0.2)
            steps = [("where to build it", [1], b_build), ("what to call the image", [2], b_img),
                     ("its settings", [3, 4, 5], b_env), ("two lent folders", [6], b_mnt),
                     ("one door", [7, 8], b_port), ("a health check", [9, 10], b_hc),
                     ("and the command", [11], b_cmd)]
            for anchor, idx, tgt in steps:
                vo.wait_until(anchor)
                grp = VGroup(*[rows[i] for i in idx])
                fly = grp.copy().set_color(QUESTION_C)
                self.play(grp.animate.set_color(QUESTION_C), run_time=0.2)
                self.play(ReplacementTransform(fly, tgt), grp.animate.set_color(S.GREY), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(pg, box, bname, *[t for _, _, t in steps])), run_time=0.6)

        # 4 ---------------------------------------------------------------- deliverable 2b
        with self.voiceover(SAY[4]) as vo:
            who = VGroup(sans("DELIVERABLE 2b", 22, CONNY_C), serif("Conny's workstream: no configuration", 24,
                                                                       S.WHITE)).arrange(RIGHT, buff=0.25)
            who.move_to([0, 3.0, 0])
            two = sans(":-", 96, QUESTION_C, weight="BOLD").move_to([0, 1.5, 0])
            two_l = serif("two characters", 24, QUESTION_C).next_to(two, DOWN, buff=0.1)
            self.play(FadeIn(who), run_time=0.5)
            vo.wait_until("written in two characters")
            self.play(FadeIn(two, scale=1.4), FadeIn(two_l), run_time=0.7)

            vo.wait_until("Every variable in the main file")
            vars_ = ["${AWS_PROFILE:-careonex-team}", "${AWS_DEFAULT_REGION:-us-east-1}", "${CAREONEX_KB_BUCKET:-}",
                     "${CAREONEX_KB_ID:-}", "${CAREONEX_VOICE_PROVIDER:-nova}", "${HOME}"]
            vl = VGroup(*[mono(v, 20, S.WHITE if v != "${HOME}" else S.GREY, t2c={":-": QUESTION_C})
                          for v in vars_]).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
            self.play(FadeOut(two), FadeOut(two_l), run_time=0.3)
            vl.move_to([-3.0, 0.7, 0])
            ticks = VGroup(*[mark_ok(0.22).next_to(v, LEFT, buff=0.15) for v in vl[:-1]])
            home = serif("your home folder", 20, S.GREY).next_to(vl[-1], RIGHT, buff=0.2)
            self.play(LaggedStart(*[FadeIn(v, shift=RIGHT * 0.1) for v in vl], lag_ratio=0.12), run_time=1.2)
            self.play(LaggedStart(*[FadeIn(t) for t in ticks], lag_ratio=0.1), run_time=0.6)
            vo.wait_until("apart from your home folder")
            self.play(FadeIn(home), run_time=0.4)
            mtag = evidence_tag("measured", "grep → only ${HOME}, line 22")
            mtag.move_to([6.5 - mtag.width / 2, 1.5, 0])
            notes = VGroup(sans("TEAM NOTES", 20, S.GREY), mono("3-one-command-mock-mode.md:17", 20, S.GREY)
                           ).arrange(DOWN, buff=0.06, aligned_edge=RIGHT).next_to(mtag, DOWN, buff=0.2)
            notes.align_to(mtag, RIGHT)
            env = VGroup(RoundedRectangle(width=1.1, height=1.3, corner_radius=0.08, stroke_color=S.WHITE,
                                          stroke_width=2), mono(".env", 24, S.WHITE)).move_to([3.3, -0.4, 0])
            env[1].move_to(env[0])
            x = mark_bad(0.5).move_to(env)
            end = VGroup(serif("No configuration = every ${…} in the base and mock files has a :- fallback", 22,
                               S.WHITE, t2c={":-": QUESTION_C}),
                         serif("(or is ${HOME}); :? appears only in the optional cloud and cross-encoder sheets.", 22,
                               S.WHITE, t2c={":?": ERR_C})).arrange(DOWN, buff=0.08)
            if end.width > 12.2:
                end.scale_to_fit_width(12.2)
            ebg = RoundedRectangle(width=end.width + 0.4, height=end.height + 0.3, corner_radius=0.12,
                                   stroke_color=OK_C, stroke_width=2).set_fill(S.BG, 0.95)
            end.move_to(ebg)
            ecard = VGroup(ebg, end).move_to([0, -2.0, 0])
            self.play(FadeIn(mtag), FadeIn(notes), FadeIn(ecard, shift=UP * 0.1), run_time=0.6)

            vo.wait_until("So a stranger needs no dot env file")
            self.play(FadeIn(env), run_time=0.3)
            self.play(Create(x), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.7)
