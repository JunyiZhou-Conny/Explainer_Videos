"""S09 · Two springs, one river (brief S08; set piece V-G2).

A left-to-right git graph (schematic x, chronological order) over the ribbon (cursor walks 10-04 → 10-19).
1. git log --all --max-parents=0 → two lines; two GOLD root dots with WHITE "no parent" rings.
2. Upper spring: 23cde75 "make → just" (10-10); 15fabb6 (TEAL, 10-16) gets a slow look: its message body beside a
   small treemap whose sub-tiles glow TEAL as each phrase lights. Caption "born 10-16 …".
3. Conny's two beads (#9FB4FF): f830a56 provider registry (10-18), dc049ad careonex_voice (10-19 afternoon).
4. Lower spring: bd8d8ce "232 files, +48,629 lines"; d21701a, c3eb863, runs 1–13, 4c21749.
5. The merge 41d9ea5: two parents; edges flash; water flows from both springs into one river.
6. Callback card (parent / root / merge), PURPLE INFERRED "why main was restarted", 87b87f0 and four dimmed branch
   flags. Chip see E12.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (FOLDERS, NARRATION, PERSON_C, VOICE_BANDS, commit_dot, evidence_tag, mono, ribbon, sans,
                    see_chips, serif, sub_rect, terminal, text_panel, treemap)

SAY = NARRATION["S09"]
UY, LY, MY = -0.35, -2.0, -1.2      # upper line, lower line, river
NADIR, MARCO, CONNY = PERSON_C["Nadir"], PERSON_C["Marco"], PERSON_C["Conny"]
WATER = "#58C4DD"


def bead(color, x, y, root=False, r=0.12):
    return commit_dot(color, radius=r, root=root).move_to([x, y, 0])


def blabel(text, x, y, color=S.WHITE, size=20, font=sans):
    return font(text, size, color).move_to([x, y, 0])


def at_left(m, x=-6.4):
    return m.shift(RIGHT * (x - m.get_left()[0]))


def at_right(m, x=6.4):
    return m.shift(RIGHT * (x - m.get_right()[0]))


def left_flag(name, x, y_base, height, size=20, dim_op=0.6):
    """A branch flag whose cloth hangs to the LEFT of the pole (so flags at the right edge stay on screen)."""
    pole = Line([x, y_base, 0], [x, y_base + height, 0], color=S.WHITE, stroke_width=2)
    t = mono(name, size, S.BG)
    cloth = RoundedRectangle(width=t.width + 0.2, height=t.height + 0.14, corner_radius=0.04, stroke_width=0
                             ).set_fill(S.WHITE, 1)
    cloth.move_to([x - cloth.width / 2, y_base + height - cloth.height / 2, 0])
    t.move_to(cloth)
    g = VGroup(pole, cloth, t)
    g.set_opacity(dim_op)
    return g


class TwoSprings(VoiceScene):
    def construct(self):
        rb = ribbon(y=-3.15, size=22, cursor="10-04")
        # 1 ---------------------------------------------------------------- two root commits
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(rb), run_time=0.6)
            q = serif("Most histories have one beginning. Ours has two.", 30, S.WHITE).move_to([0, 2.9, 0])
            self.play(FadeIn(q), run_time=0.6)
            vo.wait_until("Ask git for root commits")
            term = terminal(["$ git log --all --max-parents=0 --format='%h %ad %s' --date=short",
                             "bd8d8ce 2026-10-19 Curated review …",
                             "c7aa75f 2026-10-04 Add Nova Sonic tool use: …"], title="root commits", size=20)
            term.move_to([0, 1.55, 0])
            self.play(FadeOut(q), FadeIn(term.bar), FadeIn(term[1]), FadeIn(term[2]), FadeIn(term.body.bg),
                      FadeIn(term.rows[0]), run_time=0.6)
            cap = serif("a root commit has no parent", 24, S.YELLOW).next_to(term, DOWN, buff=0.15)
            self.play(FadeIn(term.rows[1]), FadeIn(term.rows[2]), FadeIn(cap), run_time=0.7)
            vo.wait_until("one from October fourth")
            up_root = bead(NADIR, -5.6, UY, root=True)
            up_lab = VGroup(mono("c7aa75f", 20, S.GREY), sans("10-04", 20, S.WHITE)).arrange(RIGHT, buff=0.15)
            up_lab.next_to(up_root, DOWN, buff=0.2)
            at_left(up_lab, -6.4) if up_lab.get_left()[0] < -6.4 else None
            self.play(Indicate(term.rows[2], color=S.GOLD, scale_factor=1.02),
                      TransformFromCopy(term.rows[2][0:7], up_root), FadeIn(up_lab), run_time=1.0)
            vo.wait_until("and one from October nineteenth")
            lo_root = bead(NADIR, -1.9, LY, root=True)
            lo_lab = VGroup(mono("bd8d8ce", 20, S.GREY), sans("10-19 00:11", 20, S.WHITE)).arrange(RIGHT, buff=0.15)
            lo_lab.next_to(lo_root, DOWN, buff=0.2)
            self.play(Indicate(term.rows[1], color=S.GOLD, scale_factor=1.02),
                      TransformFromCopy(term.rows[1][0:7], lo_root), FadeIn(lo_lab), run_time=1.0)
            mtag = evidence_tag("measured")
            mtag.move_to([-6.4 + mtag.width / 2, 3.3, 0])
            self.play(FadeIn(mtag), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the first spring, and 15fabb6
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(term, cap, mtag)), run_time=0.4)
            xs = {"23cde75": -4.3, "15fabb6": -2.6, "f830a56": -0.6, "dc049ad": 1.4}
            seg1 = Line(up_root.get_center(), [xs["23cde75"], UY, 0], color=S.GREY, stroke_width=3)
            b1 = bead(S.GREY, xs["23cde75"], UY)
            l1 = blabel("make → just", xs["23cde75"], UY + 0.4)
            h1 = VGroup(mono("23cde75", 20, S.GREY), sans("10-10", 20, S.WHITE)).arrange(RIGHT, buff=0.12)
            h1.next_to(b1, DOWN, buff=0.2)
            vo.wait_until("On October tenth")
            self.play(Create(seg1), rb.cursor.animate.move_to(rb.cursor_at("10-10")), run_time=0.6)
            self.play(FadeIn(b1, scale=0.5), FadeIn(l1), run_time=0.5)
            vo.wait_until("On October sixteenth")
            self.play(FadeOut(VGroup(h1)), run_time=0.01)
            seg2 = Line(b1.get_center(), [xs["15fabb6"], UY, 0], color=S.GREY, stroke_width=3)
            b2 = bead(MARCO, xs["15fabb6"], UY, r=0.16)
            l2 = blabel("Marco's branch", xs["15fabb6"], UY - 0.42, MARCO)
            self.play(Create(seg2), rb.cursor.animate.move_to(rb.cursor_at("10-16")), run_time=0.6)
            self.play(FadeIn(b2, scale=0.5), FadeIn(l2), run_time=0.5)
            vo.wait_until("Its message lists")
            body = text_panel(["# 15fabb6 body: Marco's RAG + voice work",
                               "· retrieve rerank, feedback expansion, RRF,",
                               "  parent context and evaluators",
                               "· section-safe chunker v4",
                               "· DoAS side-by-side table extractor (v5)",
                               "· voice intake confirmation, county names,",
                               "  language switching, text evaluation",
                               "· the evaluation/ fixtures"], size=20, colors={0: S.GREY})
            at_left(body.move_to([0, 1.92, 0]))
            for r in body.rows[1:]:
                r.set_opacity(0.45)
            rect = (1.6, 0.55, 6.4, 3.3)
            tm = treemap(rect=rect, color_by_job=False, size=20, show_numbers=False)
            for t in tm.tile.values():
                if len(t.label) and t.label[0].font_size < 19.5:
                    t.label.set_opacity(0)
            self.play(FadeIn(body), FadeIn(tm), run_time=0.7)
            cells = tm.cells
            # glow regions
            r_full = cells["src/retrieve"]
            prod_frac = 1733 / 3155
            _, r_rest = sub_rect(r_full, prod_frac, "top")
            v = cells["src/voice"]
            top_frac = VOICE_BANDS[0][1] / 3403
            intake_frac = VOICE_BANDS[1][1] / 3403
            _, v_rest = sub_rect(v, top_frac, "top")
            v_intake, _ = sub_rect(v_rest, intake_frac / (1 - top_frac), "top")

            def glow(r):
                x0, y0, x1, y1 = r
                return Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=MARCO, stroke_width=4
                                 ).set_fill(MARCO, 0.35).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
            glows = [(body.rows[1:3], glow(r_rest)), (body.rows[3:4], glow(cells["src/chunk"])),
                     (body.rows[4:5], glow(cells["src/extract"])), (body.rows[5:7], glow(v_intake)),
                     (body.rows[7:8], glow(cells["evaluation"]))]
            anchors = ["retrieve's reranking", "a section-safe chunker", "a side-by-side table extractor",
                       "the voice agent's intake", "and the evaluation fixtures"]
            for (rows, g), a in zip(glows, anchors):
                vo.wait_until(a)
                self.play(rows.animate.set_opacity(1), FadeIn(g), run_time=0.5)
            vo.wait_until("Watch the tiles light up")
            gl = VGroup(*[g for _, g in glows])
            self.play(LaggedStart(*[Indicate(g, color=MARCO, scale_factor=1.04) for g in gl], lag_ratio=0.15),
                      run_time=1.4)
            vo.wait_until("This is where")
            capn = VGroup(serif("born 10-16: where the measure-and-improve code", 24, S.WHITE),
                          serif("and the voice intake first arrived", 24, S.WHITE)
                          ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
            gtag = evidence_tag("git")
            capbox = VGroup(capn, gtag).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            at_left(capbox.move_to([0, 2.0, 0]))
            self.play(FadeOut(body), FadeIn(capbox), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- Conny's two beads
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(capbox, tm, gl)), run_time=0.5)
            seg3 = Line(b2.get_center(), [xs["f830a56"], UY, 0], color=S.GREY, stroke_width=3)
            b3 = bead(CONNY, xs["f830a56"], UY, r=0.14)
            l3 = blabel("provider registry", xs["f830a56"], UY + 0.4, CONNY)
            vo.wait_until("On October eighteenth")
            self.play(Create(seg3), rb.cursor.animate.move_to(rb.cursor_at("10-18")), run_time=0.6)
            self.play(FadeIn(b3, scale=0.5), FadeIn(l3), run_time=0.5)
            reg = text_panel(["the table that lets the voice", "agent swap models"], size=22, font="Sans")
            reg.move_to([xs["f830a56"], 1.6, 0])
            self.play(FadeIn(reg, shift=DOWN * 0.1), run_time=0.5)
            vo.wait_until("And on the afternoon")
            seg4 = Line(b3.get_center(), [xs["dc049ad"], UY, 0], color=S.GREY, stroke_width=3)
            b4 = bead(CONNY, xs["dc049ad"], UY, r=0.14)
            l4 = blabel("careonex_voice", xs["dc049ad"] - 0.3, UY - 0.42, CONNY, font=mono)
            self.play(Create(seg4), rb.cursor.animate.move_to(rb.cursor_at("10-19")), FadeOut(reg), run_time=0.6)
            self.play(FadeIn(b4, scale=0.5), FadeIn(l4), run_time=0.5)
            pkg = text_panel(["voice code renamed and split", "into its own package (10-19 pm)"], size=22,
                             font="Sans")
            pkg.move_to([xs["dc049ad"] + 0.6, 1.6, 0])
            self.play(FadeIn(pkg, shift=DOWN * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- the second spring
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(pkg), Indicate(lo_root, color=S.GOLD, scale_factor=1.6), run_time=0.8)
            vo.wait_until("two hundred thirty-two files")
            snap = VGroup(mono("bd8d8ce", 22, S.GREY), serif("232 files, +48,629 lines:", 26, S.WHITE),
                          serif("a whole repo in one commit", 26, S.WHITE)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            stag = evidence_tag("measured")
            snapbox = VGroup(snap, stag).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            at_left(snapbox.move_to([0, 2.0, 0]), -5.6)
            pkts = VGroup(*[Square(0.09, stroke_width=0).set_fill(S.GOLD, 0.9) for _ in range(30)])
            for i, p in enumerate(pkts):
                p.move_to(snap[1].get_center() + [((i * 37) % 30) / 10 - 1.5, ((i * 13) % 7) / 20, 0])
            self.play(FadeIn(snapbox), run_time=0.6)
            self.play(LaggedStart(*[p.animate.move_to(lo_root.get_center()).set_opacity(0) for p in pkts],
                                  lag_ratio=0.03), run_time=1.2)
            self.remove(pkts, *pkts)
            vo.wait_until("It became the new main")
            main_tag = VGroup(sans("new main", 20, S.WHITE)).next_to(lo_root, LEFT, buff=0.3)
            self.play(FadeIn(main_tag), run_time=0.4)
            vo.wait_until("a test harness")
            lx = {"d21701a": -0.6, "c3eb863": 0.6, "runs0": 1.1, "runs1": 2.2, "4c21749": 2.75}
            prev = lo_root
            lseg = VGroup()
            lbeads = VGroup()
            for key, lab, a in [("d21701a", "validation harness", None), ("c3eb863", "validate step", "a validate step")]:
                if a:
                    vo.wait_until(a)
                s_ = Line(prev.get_center(), [lx[key], LY, 0], color=S.GREY, stroke_width=3)
                b = bead(NADIR, lx[key], LY)
                t = blabel(lab, lx[key], LY + (0.4 if key == "d21701a" else -0.42))
                self.play(Create(s_), FadeIn(b, scale=0.5), FadeIn(t), run_time=0.6)
                lseg.add(s_), lbeads.add(b, t)
                prev = b
            vo.wait_until("thirteen runs")
            runs = VGroup(*[Dot(radius=0.05, color=S.GREY_LIGHT if hasattr(S, "GREY_LIGHT") else S.WHITE)
                            for _ in range(13)])
            for i, d in enumerate(runs):
                d.move_to([lx["runs0"] + (lx["runs1"] - lx["runs0"]) * i / 12, LY, 0])
            s_ = Line(prev.get_center(), [lx["4c21749"], LY, 0], color=S.GREY, stroke_width=3)
            rl = blabel("runs 1–13", (lx["runs0"] + lx["runs1"]) / 2, LY + 0.4)
            self.play(Create(s_), LaggedStart(*[FadeIn(d, scale=0.3) for d in runs], lag_ratio=0.1), FadeIn(rl),
                      run_time=1.2)
            lseg.add(s_), lbeads.add(runs, rl)
            vo.wait_until("and a data snapshot")
            b = bead(NADIR, lx["4c21749"], LY)
            t = blabel("snapshot", lx["4c21749"] + 0.2, LY - 0.42)
            self.play(FadeIn(b, scale=0.5), FadeIn(t), run_time=0.5)
            lbeads.add(b, t)
            lo_tip = b
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the merge
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(snapbox, main_tag)), run_time=0.4)
            mx = 3.6
            merge = bead(NADIR, mx, MY, r=0.17)
            e_up = Line(b4.get_center(), merge.get_center(), color=S.GREY, stroke_width=3)
            e_lo = Line(lo_tip.get_center(), merge.get_center(), color=S.GREY, stroke_width=3)
            term = terminal(["$ git log -1 --format='%h %p %an %ad' --date=iso 41d9ea5",
                             "41d9ea5 4c21749 dc049ad Nadir 2026-10-19 20:13:19 -0400"], title="the merge",
                            size=20, t2c=None) if False else \
                terminal(["$ git log -1 --format='%h %p %an %ad' --date=iso 41d9ea5",
                          "41d9ea5 4c21749 dc049ad Nadir 2026-10-19 20:13:19 -0400"], title="the merge", size=20)
            term.move_to([0, 2.3, 0])
            self.play(FadeIn(term.bar), FadeIn(term[1]), FadeIn(term[2]), FadeIn(term.body.bg), FadeIn(term.rows[0]),
                      run_time=0.5)
            self.play(FadeIn(term.rows[1]), Create(e_up), Create(e_lo), FadeIn(merge, scale=0.5), run_time=0.9)
            mlab = VGroup(mono("41d9ea5", 20, S.GREY), sans("20:13", 20, S.WHITE)).arrange(RIGHT, buff=0.12)
            mlab.move_to([3.5 + mlab.width / 2, -0.75, 0])
            self.play(FadeIn(mlab), run_time=0.3)
            vo.wait_until("Its two parents")
            # the two parent hashes in the output, and the two edges
            r1 = term.rows[1]
            p1 = SurroundingRectangle(r1[7:14], color=S.YELLOW, buff=0.04)
            p2 = SurroundingRectangle(r1[14:21], color=CONNY, buff=0.04)
            self.play(Create(p1), e_lo.animate.set_color(S.YELLOW).set_stroke(width=6), run_time=0.6)
            self.play(Create(p2), e_up.animate.set_color(CONNY).set_stroke(width=6), run_time=0.6)
            two = sans("one commit, two parents", 22, S.YELLOW)
            two.move_to([3.5 + two.width / 2, -0.3, 0])
            at_right(two) if two.get_right()[0] > 6.4 else None
            self.play(FadeIn(two), Flash(merge, color=S.YELLOW), run_time=0.6)
            vo.wait_until("It is the first commit")
            # water: both springs flow into the river
            up_path = VMobject().set_points_as_corners([up_root.get_center(), b4.get_center(), merge.get_center()])
            lo_path = VMobject().set_points_as_corners([lo_root.get_center(), lo_tip.get_center(), merge.get_center()])
            drops = VGroup()
            anims = []
            for path in (up_path, lo_path):
                for k in range(6):
                    d = Dot(radius=0.06, color=WATER)
                    drops.add(d)
                    anims.append(Succession(Wait(0.18 * k), MoveAlongPath(d, path, run_time=1.6, rate_func=linear)))
            self.play(*anims, run_time=1.6 + 0.18 * 5)
            self.remove(drops, *drops)
            vo.wait_until("its message says")
            self.play(FadeOut(VGroup(p1, p2)), FadeOut(term), run_time=0.4)
            msg = text_panel(["Merge feat/voice-providers-rag-toggle",
                              "… main's tool changes … re-applied",
                              "   in knowledge/retrieval.py"], size=22, colors={0: S.WHITE, 1: S.GREY, 2: S.GREY})
            msg.move_to([0, 2.2, 0])
            gtag = evidence_tag("git").next_to(msg, DOWN, buff=0.12).align_to(msg, RIGHT)
            self.play(FadeIn(msg, shift=DOWN * 0.1), FadeIn(gtag), run_time=0.6)
            vo.wait_until("From here on")
            river = Line(merge.get_center(), [4.7, MY, 0], color=WATER, stroke_width=6)
            self.play(Create(river), FadeOut(two), run_time=0.6)
            rdrops = VGroup(*[Dot(radius=0.06, color=WATER) for _ in range(10)])
            ranims = []
            for k, d in enumerate(rdrops[:5]):
                ranims.append(Succession(Wait(0.15 * k), MoveAlongPath(d, up_path, run_time=1.2, rate_func=linear)))
            for k, d in enumerate(rdrops[5:]):
                ranims.append(Succession(Wait(0.15 * k), MoveAlongPath(d, lo_path, run_time=1.2, rate_func=linear)))
            self.play(*ranims, run_time=1.8)
            self.remove(rdrops, *rdrops)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- the three words, and on
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(msg, gtag)), run_time=0.4)
            words = VGroup(
                VGroup(sans("parent", 24, S.YELLOW), serif("the commit you built on", 24, S.WHITE)),
                VGroup(sans("root", 24, S.YELLOW), serif("has no parent", 24, S.WHITE)),
                VGroup(sans("merge", 24, S.YELLOW), serif("has two", 24, S.WHITE)))
            for w in words:
                w.arrange(RIGHT, buff=0.3)
            words.arrange(DOWN, aligned_edge=LEFT, buff=0.15)
            head = sans("FROM THE GIT-BRANCH-POINTER EPISODE", 20, S.GREY)
            cb = VGroup(head, words).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            cbg = RoundedRectangle(width=cb.width + 0.5, height=cb.height + 0.4, corner_radius=0.12,
                                   stroke_color=S.GREY, stroke_width=2).move_to(cb)
            card_ = VGroup(cbg, cb)
            at_left(card_.move_to([0, 2.15, 0]), -6.3)
            vo.wait_until("A parent is")
            self.play(FadeIn(cbg), FadeIn(head), FadeIn(words[0]), Indicate(b3, color=S.YELLOW), run_time=0.6)
            vo.wait_until("A root has")
            self.play(FadeIn(words[1]), Indicate(up_root, color=S.YELLOW, scale_factor=1.6),
                      Indicate(lo_root, color=S.YELLOW, scale_factor=1.6), run_time=0.7)
            vo.wait_until("A merge has two")
            self.play(FadeIn(words[2]), Indicate(merge, color=S.YELLOW, scale_factor=1.6), run_time=0.7)
            vo.wait_until("Why was main restarted")
            why = evidence_tag("inferred", "why main was restarted: a clean start before DVC? ask Nadir")
            why.next_to(card_, RIGHT, buff=0.35).align_to(card_, UP)
            if why.get_right()[0] > 6.4:
                why = VGroup(evidence_tag("inferred"),
                             serif("why main was restarted:", 22, S.PURPLE),
                             serif("a clean start before DVC? ask Nadir", 22, S.PURPLE)
                             ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
                at_right(why.move_to([0, 2.3, 0]))
            self.play(FadeIn(why), Indicate(lo_root, color=S.PURPLE, scale_factor=1.6), run_time=0.7)
            vo.wait_until("The river flows on")
            # 87b87f0 and four dimmed branch flags at the right
            b5 = bead(S.GREY, 4.7, MY)
            l5 = mono("87b87f0", 20, S.GREY).next_to(b5, DOWN, buff=0.2)
            on = DashedLine([4.8, MY, 0], [6.4, MY, 0], color=WATER, stroke_width=4)
            self.play(FadeIn(b5, scale=0.5), FadeIn(l5), Create(on), FadeOut(mlab), rb.cursor.animate.move_to(rb.cursor_at("11-28")),
                      run_time=0.8)
            flags = VGroup(*[left_flag(n, x, MY + 0.12, h) for n, x, h in
                             [("milestone2", 5.1, 0.7), ("milestone3", 5.55, 1.15), ("main", 6.0, 1.6),
                              ("milestone4", 6.4, 2.05)]])
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.15) for f in flags], lag_ratio=0.2), run_time=1.0)
            chips = see_chips("E12")
            chips.move_to([6.4 - chips.width / 2, -2.45, 0])
            self.play(FadeIn(chips), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(Group(*self.mobjects)), run_time=0.5)
