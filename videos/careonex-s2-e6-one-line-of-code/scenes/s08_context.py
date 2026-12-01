"""S08 · Same files, two images (ContextSpotlight), then the end of part 1.

READ IN CODE (milestone4 @ b75a300): docker-compose.yml:95 (retrieve: build ./src/retrieve), :116 (voice-smoke:
build ./src/voice), :137-139 (web: context ./src, dockerfile web/Dockerfile, "the bridge depends on the sibling voice
package"); src/.dockerignore (**/tests, **/data, **/*.wav); src/voice/.dockerignore (no *.wav);
src/voice/careonex_voice/fixtures/question.wav; fake.py:1-6, 19-20 (counts bytes, then its scripted question);
retrieve app.py:84 (the "about" text; the edited value on screen is ILLUSTRATION); justfile:15, 26 (--build --wait).
1. Narrow spotlight = the build context of one folder; seven services build from their own folder.
2. Web's wide spotlight over all of src/; the voice agent library comes along; .dockerignore is a stencil.
3. Voice-smoke's narrow spotlight keeps question.wav: same files, two images.
4. Quick check q6 (the fake caller can't hear).
5. The one-line edit travels: baked in, not lent; rebuild and recreate; skip --build and the old box answers.
6. Parked question over the shelf of eight images.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, ERR_C, IMAGES, LAYER_C, LIB_C, NARRATION, OK_C, PORT_C, QUESTION_C, TRACK_P1,
                    answer_card, chip, crate, door, evidence_tag, mark_bad, mono, quick_check, sans, serif, svc,
                    terminal)

SAY = NARRATION["S08"]

FOLDERS = ["chunk", "data", "extract", "kb-sync", "reranker", "retrieve", "validate", "voice", "web"]
OWN_CONTEXT = ["data", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice"]   # voice = voice-smoke's
ROW_Y = 0.85
LAMP_Y = 2.5
STENCIL_Y = -0.75
CRATE_Y = -2.45
LIGHT = QUESTION_C


# ------------------------------------------------------------------ local helpers
def track(active: str, size: float = 20) -> VGroup:
    chips = []
    for name in TRACK_P1:
        on = name == active
        chips.append(chip(name, S.PINK if on else S.GREY_DARK, size=size, fill=0.35 if on else 0.06))
    row = VGroup(*chips).arrange(RIGHT, buff=0.2)
    arrows = [Line(a.get_right() + RIGHT * 0.02, b.get_left() + LEFT * 0.02, color=S.GREY_DARK, stroke_width=2)
              for a, b in zip(chips, chips[1:])]
    g = VGroup(row, *arrows)
    if g.width > 12.8:
        g.scale_to_fit_width(12.8)
    g.move_to([0, 3.55 - g.height / 2, 0])
    return g


def folder(name: str) -> VGroup:
    t = mono(name, 20, S.WHITE)
    body = RoundedRectangle(width=t.width + 0.24, height=0.5, corner_radius=0.06, stroke_color=S.GREY,
                            stroke_width=2).set_fill(S.GREY_DARKER, 1)
    tab = RoundedRectangle(width=0.4, height=0.14, corner_radius=0.04, stroke_color=S.GREY, stroke_width=2
                           ).set_fill(S.GREY_DARKER, 1)
    tab.next_to(body, UP, buff=-0.04).align_to(body, LEFT).shift(RIGHT * 0.08)
    t.move_to(body)
    g = VGroup(tab, body, t)
    g.body, g.label = body, t
    return g


def lamp(x: float) -> VGroup:
    shade = Polygon([-0.28, 0, 0], [0.28, 0, 0], [0.16, 0.24, 0], [-0.16, 0.24, 0], stroke_color=S.WHITE,
                    stroke_width=2).set_fill(S.GREY_DARK, 1)
    return shade.move_to([x, LAMP_Y + 0.12, 0])


def cone(x: float, left: float, right: float, y_bottom: float = ROW_Y - 0.3) -> Polygon:
    return Polygon([x - 0.22, LAMP_Y, 0], [x + 0.22, LAMP_Y, 0], [right, y_bottom, 0], [left, y_bottom, 0],
                   stroke_width=0).set_fill(LIGHT, 0.16)


def big_crate(name: str, width: float = 4.4, height: float = 1.25) -> VGroup:
    c = crate(name, width=width, height=height, size=20)
    c.label.move_to(c.frame.get_top() + DOWN * 0.25)
    return c


def item(label: str, color: str = S.WHITE) -> VGroup:
    return chip(label, color, size=20, fill=0.15)


def clamp(m, lo: float = -6.5, hi: float = 6.5):
    """Shift m horizontally so it stays inside [lo, hi]."""
    if m.get_left()[0] < lo:
        m.shift(RIGHT * (lo - m.get_left()[0]))
    if m.get_right()[0] > hi:
        m.shift(LEFT * (m.get_right()[0] - hi))
    return m


class ContextSpotlight(VoiceScene):
    def construct(self):
        trk = track("build context")
        tag = evidence_tag("code")
        tag.move_to([6.5 - tag.width / 2, -3.52 + tag.height / 2, 0])

        row = VGroup(*[folder(n) for n in FOLDERS]).arrange(RIGHT, buff=0.14)
        if row.width > 12.6:
            row.scale_to_fit_width(12.6)
        row.move_to([0, ROW_Y, 0])
        F = {n: f for n, f in zip(FOLDERS, row)}
        src_line = Line([row.get_left()[0], ROW_Y - 0.42, 0], [row.get_right()[0], ROW_Y - 0.42, 0],
                        color=S.GREY_DARK, stroke_width=2)
        src_lab = mono("src/", 20, S.GREY).next_to(src_line, DOWN, buff=0.08).align_to(src_line, RIGHT)

        # 1 ---------------------------------------------------------------- narrow cone: retrieve
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk), FadeIn(tag), LaggedStart(*[FadeIn(f, shift=UP * 0.15) for f in row],
                                                             lag_ratio=0.08), FadeIn(src_line), FadeIn(src_lab),
                      run_time=1.4)
            vo.wait_until("A build can only see")
            fr = F["retrieve"]
            lp = lamp(fr.get_center()[0])
            cn = cone(fr.get_center()[0], fr.get_left()[0] - 0.05, fr.get_right()[0] + 0.05)
            ctx = VGroup(chip("context: ./src/retrieve", LIGHT, size=20, fill=0.12),
                         mono("docker-compose.yml:95", 20, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            ctx.next_to(lp, LEFT, buff=0.4).shift(DOWN * 0.3)
            self.play(FadeIn(lp), FadeIn(cn), fr.body.animate.set_stroke(LIGHT, 3), FadeIn(ctx), run_time=0.9)
            vo.wait_until("called the build context")
            word = serif("the build context = the folder you hand the build", 24, LIGHT).move_to([0, -0.4, 0])
            rc = big_crate("careonex/retrieve:local").move_to([fr.get_center()[0] - 0.4, CRATE_Y, 0])
            tok = item("retrieve/", LAYER_C).move_to(fr)
            self.play(FadeIn(word), FadeIn(rc), run_time=0.7)
            self.play(tok.animate.move_to(rc.frame.get_center() + DOWN * 0.2), run_time=1.0)
            vo.wait_until("Seven of our services")
            self.play(FadeOut(word), FadeOut(ctx), FadeOut(tok), FadeOut(rc), run_time=0.5)
            dots = VGroup()
            cur_cn, cur_lp, prev = cn, lp, fr
            for n in OWN_CONTEXT:
                f = F[n]
                x = f.get_center()[0]
                ncn = cone(x, f.get_left()[0] - 0.05, f.get_right()[0] + 0.05)
                nlp = lamp(x)
                d = Dot([x, ROW_Y - 0.65, 0], radius=0.08, color=LAYER_C)
                self.play(Transform(cur_cn, ncn), Transform(cur_lp, nlp), prev.body.animate.set_stroke(S.GREY, 2),
                          f.body.animate.set_stroke(LIGHT, 3), FadeIn(d, scale=0.5), run_time=0.45)
                dots.add(d)
                prev = f
            cnt = VGroup(sans("7", 40, LAYER_C, weight="BOLD"),
                         serif("services hand over just their own folder", 26, S.WHITE)).arrange(RIGHT, buff=0.2)
            cnt.move_to([0, -1.3, 0])
            note = serif("(voice: for the voice-smoke test)", 22, S.GREY).next_to(cnt, DOWN, buff=0.15)
            self.play(FadeIn(cnt), FadeIn(note), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.5))
            self.play(FadeOut(VGroup(cur_cn, cur_lp, dots, cnt, note)), prev.body.animate.set_stroke(S.GREY, 2),
                      run_time=0.5)

        # 2 ---------------------------------------------------------------- web: the wide cone and the stencil
        with self.voiceover(SAY[1]) as vo:
            wl = lamp(0)
            wcn = Polygon([-0.25, LAMP_Y, 0], [0.25, LAMP_Y, 0], [row.get_right()[0] + 0.1, ROW_Y - 0.3, 0],
                          [row.get_left()[0] - 0.1, ROW_Y - 0.3, 0], stroke_width=0).set_fill(LIGHT, 0.12)
            wctx = VGroup(chip("context: ./src", LIGHT, size=20, fill=0.12),
                          mono("docker-compose.yml:137-139", 20, S.GREY)).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            wctx.move_to([-4.3, 2.35, 0])
            quote = serif("\"the bridge depends on the\nsibling voice package\"", 20, S.GREY)
            quote.move_to([4.3, 2.35, 0])
            self.play(FadeIn(wl), FadeIn(wcn), F["web"].body.animate.set_stroke(CONT_C, 3), FadeIn(wctx),
                      run_time=0.8)
            vo.wait_until("The live voice agent is a library")
            lib = chip("LIBRARY · voice agent", LIB_C, size=20, fill=0.15).move_to(F["voice"].get_center()
                                                                                  + DOWN * 0.75)
            clamp(lib)
            self.play(FadeIn(lib, shift=DOWN * 0.1), FadeIn(quote), run_time=0.6)
            vo.wait_until("from its sibling folder")
            end = F["web"].get_center() + DOWN * 0.75
            end[0] = min(end[0], 6.45 - lib.width / 2)
            arc = ArcBetweenPoints(lib.get_center(), end, angle=-1.2)
            self.play(MoveAlongPath(lib, arc), run_time=1.2)
            self.play(FadeOut(lib), Flash(F["web"].body, color=LIB_C), run_time=0.5)

            vo.wait_until("So web hands over the whole source folder")
            self.play(*[f.body.animate.set_stroke(LIGHT, 2.5) for f in row], run_time=0.6)
            stencil = DashedLine([-6.3, STENCIL_Y, 0], [6.3, STENCIL_Y, 0], dash_length=0.18, color=S.WHITE,
                                 stroke_width=3)
            st_lab = VGroup(mono("src/.dockerignore", 20, S.WHITE),
                            mono("**/tests  **/data  **/*.wav", 20, S.GREY)).arrange(RIGHT, buff=0.35)
            st_lab.next_to(stencil, DOWN, buff=0.12)
            wc = big_crate("careonex/web:local").move_to([0, CRATE_Y - 0.25, 0])
            self.play(FadeOut(src_line), FadeOut(src_lab), Create(stencil), FadeIn(st_lab), FadeIn(wc),
                      run_time=0.8)
            # what passes the stencil and what does not
            drops = [("chunk/tests/", "chunk", False), ("voice/", "voice", True),
                     ("web/", "web", True)]
            for lab, n, ok in drops:
                it = clamp(item(lab, LAYER_C if ok else S.WHITE).move_to(F[n].get_center() + DOWN * 0.7))
                self.play(FadeIn(it, shift=DOWN * 0.1), run_time=0.25)
                if ok:
                    self.play(it.animate.move_to(wc.frame.get_center() + DOWN * 0.2
                                                    + RIGHT * (0.8 if n == "web" else -0.8)), run_time=0.7)
                else:
                    self.play(it.animate.move_to([it.get_center()[0], STENCIL_Y + 0.25, 0]), run_time=0.4)
                    self.play(it.animate.set_opacity(0.3), FadeIn(mark_bad(0.22).next_to(it, RIGHT, buff=0.08)), run_time=0.3)
            vo.wait_until("keeps tests")
            self.play(Indicate(st_lab[1], color=ERR_C), run_time=0.6)
            vo.wait_until("data folders")
            dx = mark_bad(0.3).move_to(F["data"].body)
            self.play(F["data"].animate.set_opacity(0.3), FadeIn(dx), run_time=0.6)
            vo.wait_until("audio recordings out")
            wav = clamp(item("question.wav", S.WHITE).move_to(F["voice"].get_center() + DOWN * 0.7 + RIGHT * 0.5))
            self.play(FadeIn(wav, shift=DOWN * 0.1), run_time=0.3)
            self.play(wav.animate.move_to([wav.get_center()[0], STENCIL_Y + 0.25, 0]), run_time=0.4)
            wx = mark_bad(0.22).next_to(wav, LEFT, buff=0.08)
            self.play(wav.animate.set_opacity(0.3), FadeIn(wx), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.6))
            keep = {trk, tag, *row}
            self.play(FadeOut(Group(*[m for m in self.mobjects if m not in keep and m is not wc])),
                      F["data"].animate.set_opacity(1), *[f.body.animate.set_stroke(S.GREY, 2) for f in row],
                      wc.animate.move_to([3.3, CRATE_Y, 0]), run_time=0.7)
            F["data"].body.set_fill(S.GREY_DARKER, 1)

        # 3 ---------------------------------------------------------------- voice-smoke: same file, two images
        with self.voiceover(SAY[2]) as vo:
            fv = F["voice"]
            vlp = lamp(fv.get_center()[0])
            vcn = cone(fv.get_center()[0], fv.get_left()[0] - 0.05, fv.get_right()[0] + 0.05)
            vctx = VGroup(chip("context: ./src/voice", LIGHT, size=20, fill=0.12),
                          serif("its own .dockerignore: no *.wav", 22, S.GREY)).arrange(DOWN, buff=0.1,
                                                                                         aligned_edge=LEFT)
            vctx.next_to(vlp, LEFT, buff=0.4).shift(DOWN * 0.3)
            vs = big_crate("careonex/voice-smoke:local", width=4.9).move_to([-3.3, CRATE_Y, 0])
            self.play(FadeIn(vlp), FadeIn(vcn), fv.body.animate.set_stroke(LIGHT, 3), FadeIn(vctx), FadeIn(vs),
                      run_time=0.9)
            vo.wait_until("which does not mention recordings")
            fx = clamp(item("fixtures/question.wav", LAYER_C).move_to(fv.get_center() + DOWN * 0.75 + LEFT * 0.6))
            self.play(FadeIn(fx, shift=DOWN * 0.1), Flash(fx, color=LIGHT), run_time=0.7)
            vo.wait_until("So the same file")
            in_vs = item("question.wav", LAYER_C).move_to(vs.frame.get_center() + DOWN * 0.2)
            self.play(fx.animate.become(in_vs), run_time=1.1)
            vo.wait_until("and not inside web's")
            ghost_t = mono("question.wav", 20, ERR_C)
            ghost_b = DashedVMobject(RoundedRectangle(width=ghost_t.width + 0.3, height=ghost_t.height + 0.22,
                                                      corner_radius=0.12, stroke_color=ERR_C, stroke_width=2),
                                     num_dashes=24)
            ghost = VGroup(ghost_b, ghost_t.move_to(ghost_b)).move_to(wc.frame.get_center() + DOWN * 0.2)
            nh = serif("not here", 22, ERR_C).next_to(wc, RIGHT, buff=0.12)
            if nh.get_right()[0] > 6.5:
                nh.next_to(wc, DOWN, buff=0.08)
            self.play(Create(ghost_b), FadeIn(ghost_t), FadeIn(nh), run_time=0.8)
            cap = serif("same files, two images", 28, S.WHITE).move_to([0, -1.25, 0])
            self.play(FadeIn(cap, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*[m for m in self.mobjects if m is not tag])), run_time=0.6)

        # 4 ---------------------------------------------------------------- quick check q6: the fake can't hear
        with self.voiceover(SAY[3]) as vo:
            qc = quick_check("In mock mode, why can't the fake caller\njust play question.wav?", width=9.0,
                             size=26).move_to([0, 2.55, 0])
            self.play(FadeIn(qc, shift=DOWN * 0.15), run_time=0.7)
            vo.wait_until("Without Nova")
            nova = VGroup(sans("NOVA SONIC", 20, AWS_C), serif("speech → words", 22, S.WHITE)).arrange(DOWN, buff=0.08)
            nova_b = DashedVMobject(RoundedRectangle(width=nova.width + 0.5, height=nova.height + 0.35,
                                                     corner_radius=0.12, stroke_color=AWS_C, stroke_width=2),
                                    num_dashes=40)
            nova = VGroup(nova_b, nova.move_to(nova_b)).move_to([-4.3, 0.35, 0])
            nx = mark_bad(0.5).move_to(nova)
            off = serif("not in mock mode", 22, ERR_C).next_to(nova, DOWN, buff=0.15)
            self.play(FadeIn(nova), run_time=0.5)
            self.play(FadeIn(nx), FadeIn(off), run_time=0.5)

            vo.wait_until("The fake never decodes audio")
            wave = VMobject(stroke_color=S.WHITE, stroke_width=3).set_points_smoothly(
                [[-1.1 + 0.11 * i, 0.28 * np.sin(i * 1.3) * (1 if i % 3 else 0.4), 0] for i in range(21)])
            wave.move_to([-1.3, -1.55, 0])
            fake = VGroup(sans("FAKE CALLER", 20, CONT_C), mono("fake.py", 20, S.GREY)).arrange(DOWN, buff=0.06)
            fake_b = DashedVMobject(RoundedRectangle(width=3.0, height=1.75, corner_radius=0.12, stroke_color=CONT_C,
                                                     stroke_width=2.5), num_dashes=44)
            fake_b.move_to([1.8, -1.45, 0])
            fake.move_to(fake_b.get_top() + DOWN * 0.38)
            meter = Rectangle(width=2.2, height=0.22, stroke_color=S.WHITE, stroke_width=1.5).move_to(
                fake_b.get_center() + DOWN * 0.12)
            fill = Rectangle(width=0.01, height=0.2, stroke_width=0).set_fill(LIGHT, 0.9).align_to(meter, LEFT)
            fill.move_to(meter.get_left() + RIGHT * 0.005)
            mlab = serif("bytes counted", 20, S.GREY).next_to(meter, DOWN, buff=0.08)
            self.play(Create(wave), FadeIn(fake_b), FadeIn(fake), FadeIn(meter), FadeIn(mlab), run_time=0.8)
            vo.wait_until("it waits for half a second")
            full = Rectangle(width=2.18, height=0.2, stroke_width=0).set_fill(LIGHT, 0.9).move_to(meter)
            blips = VGroup(*[Dot(wave.get_end(), radius=0.05, color=S.WHITE) for _ in range(4)])
            self.add(fill)
            self.play(LaggedStart(*[d.animate.move_to(meter.get_left()) for d in blips], lag_ratio=0.25),
                      Transform(fill, full), run_time=1.6)
            self.remove(blips)
            half = serif("0.5 s of any sound", 22, LIGHT).next_to(fake_b, UP, buff=0.12)
            self.play(FadeIn(half), run_time=0.4)
            vo.wait_until("then reads its script")
            script = VGroup(sans("SCRIPT", 20, S.WHITE), serif("its own question", 22, S.WHITE)
                            ).arrange(DOWN, buff=0.06)
            sb = RoundedRectangle(width=script.width + 0.4, height=script.height + 0.3, corner_radius=0.08,
                                  stroke_color=S.WHITE, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            script = VGroup(sb, script.move_to(sb)).move_to([5.0, -1.45, 0])
            ar = Arrow(fake_b.get_right(), script.get_left(), buff=0.1, color=S.WHITE, stroke_width=3)
            self.play(GrowArrow(ar), FadeIn(script), run_time=0.7)
            vo.wait_until("it is not in web's image anyway")
            ans = answer_card("No speech recogniser without Nova,\nand the WAV isn't in web's image anyway",
                              width=9.0, size=26).move_to(qc)
            src = mono("fake.py:1-6, 19-20 · src/.dockerignore", 20, S.GREY).move_to([-1.8, -3.3, 0])
            self.play(ReplacementTransform(qc, ans), FadeIn(src), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)

        # 5 ---------------------------------------------------------------- one line, all the way
        with self.voiceover(SAY[4]) as vo:
            trk2 = track("editor")
            shelf = VGroup(*[crate(n, width=2.2, height=0.55, size=20) for n in IMAGES]).arrange_in_grid(
                2, 4, buff=(0.2, 0.18))
            shelf.move_to([-1.4, 2.25, 0])
            plank = Line(shelf.get_corner(DL) + DOWN * 0.08 + LEFT * 0.1, shelf.get_corner(DR) + DOWN * 0.08
                         + RIGHT * 0.1, color=S.GREY, stroke_width=3)
            shelf_lab = mono("careonex/…:local", 20, S.GREY).next_to(shelf, RIGHT, buff=0.3).align_to(shelf, DOWN)
            clamp(shelf_lab)
            C = {n: c for n, c in zip(IMAGES, shelf)}
            self.play(FadeIn(trk2), LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in shelf], lag_ratio=0.08),
                      Create(plank), FadeIn(shelf_lab), run_time=1.2)
            self.play(C["retrieve"].frame.animate.set_stroke(LIGHT, 4), run_time=0.5)

            # the path: editor -> COPY slab -> new crate -> container -> door
            Y = 0.15
            ed = VGroup(mono("app.py:84", 20, S.GREY), mono('"about": "…"', 20, S.WHITE)
                        ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            ed_bg = RoundedRectangle(width=3.0, height=ed.height + 0.35, corner_radius=0.1, stroke_color=S.GREY_DARK,
                                     stroke_width=2).set_fill(S.GREY_DARKER, 1)
            ed = VGroup(ed_bg, ed.move_to(ed_bg)).move_to([-4.95, Y, 0])
            slab_r = RoundedRectangle(width=2.9, height=0.75, corner_radius=0.05, stroke_color=LAYER_C,
                                      stroke_width=2).set_fill(LAYER_C, 0.45)
            slab_t = VGroup(mono("COPY", 20, S.WHITE), mono("careonex_retrieve", 20, S.WHITE)).arrange(DOWN,
                                                                                                     buff=0.05)
            slab = VGroup(slab_r, slab_t.move_to(slab_r)).move_to([-1.75, Y, 0])
            new_crate = crate("retrieve", width=1.7, height=0.75, size=20).move_to([0.95, Y, 0])
            old_box = svc("retrieve", width=2.0).move_to([3.15, Y, 0])
            new_box = svc("retrieve", width=2.0).move_to([3.15, Y, 0])
            new_lab = serif("new", 22, LIGHT).next_to(new_box, UP, buff=0.08)
            dr = door("127.0.0.1:8080").move_to([5.3, Y - 0.15, 0])
            arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.08, color=S.GREY, stroke_width=2.5,
                                    max_tip_length_to_length_ratio=0.3)
                              for a, b in ((ed, slab), (slab, new_crate), (new_crate, old_box))])
            arrows.add(Arrow(old_box.get_right(), dr.frame.get_left(), buff=0.08, color=PORT_C, stroke_width=2.5,
                             max_tip_length_to_length_ratio=0.3))
            term = terminal(["$ curl -s localhost:8080/", '{"about": "Retrieval API of…", …}'], size=20)
            term.submobjects[2] = sans("terminal", 20, S.GREY).move_to(term[2])
            term.move_to([2.9, -2.15, 0])
            self.play(FadeIn(ed), FadeIn(old_box), FadeIn(dr), FadeIn(arrows[3]), FadeIn(term), run_time=0.8)

            vo.wait_until("Edit the about text")
            new_line = mono('"about": "new!"', 20, LIGHT).move_to(ed[1][1]).align_to(ed[1][1], LEFT)
            self.play(Transform(ed[1][1], new_line), Flash(ed, color=LIGHT), run_time=0.8)
            ill = evidence_tag("illustration", size=20).next_to(ed, DOWN, buff=0.15)
            self.play(FadeIn(ill), run_time=0.3)

            vo.wait_until("Your source folder is not lent")
            lent = DashedLine(ed.get_bottom() + DOWN * 0.55 + RIGHT * 1.1, [old_box.get_center()[0], Y - 1.15, 0],
                              color=S.GREY, stroke_width=3)
            lx = mark_bad(0.3).move_to(lent)
            llab = serif("src/ is not mounted", 22, ERR_C).next_to(lx, DOWN, buff=0.1)
            self.play(Create(lent), run_time=0.6)
            self.play(FadeIn(lx), FadeIn(llab), run_time=0.4)
            vo.wait_until("the code is baked in")
            baked = serif("baked in, not lent", 24, LIGHT).next_to(lent, UP, buff=0.1)
            self.play(FadeIn(baked), run_time=0.5)

            vo.wait_until("So nothing changes until a build")
            self.play(FadeOut(VGroup(lent, lx, llab, baked)), run_time=0.4)
            tok = Dot(ed.get_right(), radius=0.1, color=LIGHT)
            self.play(FadeIn(slab), GrowArrow(arrows[0]), FadeIn(tok), run_time=0.6)
            self.play(tok.animate.move_to(slab.get_center()), run_time=0.5)
            self.play(FadeIn(new_crate), GrowArrow(arrows[1]), tok.animate.move_to(new_crate.get_center()),
                      run_time=0.7)
            vo.wait_until("Compose replaces the old container")
            cross = VGroup(Line(old_box.get_corner(UL), old_box.get_corner(DR), color=ERR_C, stroke_width=4),
                           Line(old_box.get_corner(DL), old_box.get_corner(UR), color=ERR_C, stroke_width=4))
            self.play(Create(cross), run_time=0.4)
            old_g = VGroup(old_box, cross)
            rec = serif("recreated", 22, ERR_C)
            self.play(old_g.animate.move_to([-4.6, -1.6, 0]), run_time=0.7)
            rec.next_to(old_g, DOWN, buff=0.1)
            self.play(FadeIn(new_box), FadeIn(new_lab), GrowArrow(arrows[2]), FadeIn(rec),
                      tok.animate.move_to(new_box.get_center()), run_time=0.7)
            self.play(tok.animate.move_to(dr.frame.get_center()), run_time=0.5)
            out = mono('{"about": "new!", …}', 20, LIGHT).move_to(term.rows[1]).align_to(term.rows[1], LEFT)
            self.play(tok.animate.move_to(term.rows[1].get_center()), run_time=0.5)
            self.play(Transform(term.rows[1], out), FadeOut(tok), run_time=0.5)

            vo.wait_until("That is why just up and just demo")
            jf = VGroup(mono("justfile:15, 26", 20, S.GREY), chip("docker compose up --build --wait", LIGHT, size=20,
                                                                  fill=0.12)).arrange(RIGHT, buff=0.25)
            jf.move_to([-0.6, -3.3, 0])
            self.play(FadeIn(jf, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("Skip it")
            ghost = DashedVMobject(old_box[0].copy().set_fill(opacity=0), num_dashes=36).set_stroke(ERR_C, 2.5)
            gl = VGroup(sans("skip --build", 20, ERR_C), serif("old \"about\"", 22, ERR_C)
                        ).arrange(DOWN, buff=0.06).move_to(ghost)
            ghost_g = VGroup(ghost, gl)
            self.play(FadeOut(rec), FadeOut(old_g), FadeIn(ghost_g.move_to(old_g)), run_time=0.6)
            self.play(Indicate(ghost_g, color=ERR_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.6))
            keep = {trk2, plank, shelf_lab, *shelf}
            self.play(FadeOut(Group(*[m for m in self.mobjects if m not in keep])),
                      C["retrieve"].frame.animate.set_stroke(LAYER_C, 2.5), run_time=0.6)

        # 6 ---------------------------------------------------------------- the parked question
        with self.voiceover(SAY[5]) as vo:
            card = quick_check("Eight images. Nine services.\nWhich two start when a stranger types one command?",
                               width=10.0, size=28)
            card[1].submobjects[0] = sans("PARKED QUESTION", 20, QUESTION_C).move_to(card[1][0]).align_to(card[1][0], LEFT)
            card.move_to([0, -0.9, 0])
            n8 = sans("8 images", 26, LAYER_C).move_to([5.3, 2.7, 0])
            self.play(FadeIn(n8), LaggedStart(*[Indicate(c.frame, color=LAYER_C, scale_factor=1.05)
                                                for c in shelf], lag_ratio=0.08), run_time=1.2)
            vo.wait_until("But there are nine services")
            self.play(FadeIn(card, shift=UP * 0.15), run_time=0.7)
            vo.wait_until("only two start")
            self.play(C["retrieve"].frame.animate.set_stroke(LIGHT, 4), C["web"].frame.animate.set_stroke(LIGHT, 4),
                      run_time=0.6)
            vo.wait_until("That is part two")
            p2 = serif("Part 2 · From boxes to one command", 30, S.WHITE).move_to([0, -2.75, 0])
            self.play(FadeIn(p2, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() + 0.3))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
