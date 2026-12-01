"""S07 · The voice quirk (TwoGates).

0. Two gates in front of the ORANGE Nova stream. Gate B = the resolver, three lanes env keys -> ~/.aws/credentials ->
   SSO profile (credentials.py:1-3, READ IN CODE). The SSO badge would pass lane 3.
1. Gate A = _nova_preflight (providers/__init__.py:40-44) stands in front: env keys or a file called credentials.
   SSO never creates the file -> the badge is turned back, the five-line message flashes RED.
2. `touch ~/.aws/credentials`: an EMPTY GREEN file (0 bytes). Gate A opens; Gate B skips lane 2 (no section for your
   profile, credentials.py:20-27) and uses lane 3 (TEAM_SETUP.md:618).
3. The browser page's PINK path goes around Gate A (src/web/server.py:201-203). Red dots: cli.py:82, smoke.py:161.
   Born-on 10-18 · Conny · f830a56. Errata chip (screen only): label says 'Nova 2 Sonic'; default is 2.5.
4. Quick check q2 -> "No: the web bridge never calls the preflight."
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, BADGE_C, BORN, ERR_C, NARRATION, OK_C, ROUTE_C, STORE_C, VOICE_MESSAGE, WEB_BRIDGE_QUOTE,
                    answer_card, badge, born_on, chip, doc_glyph, evidence_tag, gate, mark_bad, mark_ok, mono,
                    quick_check, sans, serif, terminal, text_panel)

SAY = NARRATION["S07"]

PREFLIGHT_SHORT = ["def _nova_preflight():",
                   "  has_env = AWS_ACCESS_KEY_ID and …",
                   "  has_file = os.path.exists(",
                   "      expanduser(\"~/.aws/credentials\"))",
                   "  if not has_env and not has_file:",
                   "      raise SystemExit(\"Set AWS …\")"]

GATE_Y = 1.15
LANE_YS = (2.0, 1.15, 0.3)


def gate_b() -> VGroup:
    """Gate B (the resolver): a WHITE frame with three numbered lanes; .lanes[i], .frame, .label."""
    names = ["1  env keys", "2  ~/.aws/credentials", "3  SSO profile"]
    lanes = VGroup(*[chip(n, S.GREY, size=20, fill=0.06) for n in names])
    for ln, y in zip(lanes, LANE_YS):
        ln.move_to([0, y, 0]).align_to([0.95, 0, 0], LEFT)
    fr = RoundedRectangle(width=lanes.width + 0.4, height=2.55, corner_radius=0.14, stroke_color=S.WHITE,
                          stroke_width=2.5).move_to(lanes)
    lab = sans("GATE B · the resolver", 20, S.WHITE).next_to(fr, UP, buff=0.1)
    g = VGroup(fr, lanes, lab)
    g.frame, g.lanes, g.label = fr, lanes, lab
    return g


def mini_badge() -> VGroup:
    """A compact WHITE SSO badge (stamp AC215, three blank slots) that stays readable at gate scale."""
    fr = RoundedRectangle(width=1.35, height=0.95, corner_radius=0.1, stroke_color=BADGE_C,
                          stroke_width=2.5).set_fill(BADGE_C, 0.06)
    st = mono("AC215", 20, BADGE_C).move_to(fr.get_top() + DOWN * 0.22)
    slots = VGroup(*[RoundedRectangle(width=0.95, height=0.1, corner_radius=0.03, stroke_color=BADGE_C,
                                      stroke_width=1.5) for _ in range(3)]).arrange(DOWN, buff=0.07)
    slots.next_to(st, DOWN, buff=0.1)
    return VGroup(fr, st, slots)


def nova_stream() -> VGroup:
    band = RoundedRectangle(width=0.8, height=3.2, corner_radius=0.2, stroke_color=AWS_C,
                            stroke_width=3).set_fill(AWS_C, 0.3)
    waves = VGroup()
    for i in range(5):
        w = FunctionGraph(lambda x: 0.07 * np.sin(9 * x), x_range=[-0.3, 0.3], color=AWS_C, stroke_width=2.5)
        w.move_to(band.get_center() + UP * (1.1 - 0.55 * i))
        waves.add(w)
    lab = sans("Nova\nstream", 20, AWS_C).next_to(band, UP, buff=0.1)
    g = VGroup(band, waves, lab)
    g.band = band
    return g.move_to([5.9, GATE_Y + 0.25, 0])


class TwoGates(VoiceScene):
    def construct(self):
        head = sans("THE HOOK'S THIRD LINE · the voice CLI", 20, S.GREY)
        head.move_to([0, 3.3, 0]).align_to([-6.4, 0, 0], LEFT)
        stream = nova_stream()
        gb = gate_b()
        lane_arrows = VGroup(*[Arrow(ln.get_right(), [stream.band.get_left()[0], ln.get_y(), 0], buff=0.08,
                                     color=S.GREY_DARK, stroke_width=3, max_tip_length_to_length_ratio=0.2)
                               for ln in gb.lanes])
        ga = gate("GATE A · the preflight", color=S.WHITE, height=1.6, size=20).move_to([-1.5, GATE_Y, 0])
        b = mini_badge().move_to([-5.2, GATE_Y, 0])
        b_lab = sans("SSO-only badge", 20, BADGE_C).next_to(b, DOWN, buff=0.12)
        badge_g = VGroup(b, b_lab)

        # 0 ---------------------------------------------------------------- gate B: three lanes
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(head), run_time=0.4)
            vo.wait_until("In front of the Nova stream")
            self.play(FadeIn(stream, shift=LEFT * 0.2), run_time=0.7)
            self.play(Create(gb.frame), FadeIn(gb.label), FadeIn(gb.lanes), GrowArrow(lane_arrows[0]),
                      GrowArrow(lane_arrows[1]), GrowArrow(lane_arrows[2]), run_time=0.9)
            src0 = evidence_tag("code", "credentials.py:1-3 · the order").move_to([2.6, -0.75, 0])
            self.play(FadeIn(src0), run_time=0.4)
            for i, an in enumerate(["it tries keys in the environment", "then a credentials file",
                                    "then your SSO profile"]):
                vo.wait_until(an)
                ln = gb.lanes[i]
                self.play(ln.bg.animate.set_stroke(ROUTE_C).set_fill(ROUTE_C, 0.3),
                          lane_arrows[i].animate.set_color(ROUTE_C), run_time=0.4)
                self.play(ln.bg.animate.set_stroke(S.GREY).set_fill(S.GREY, 0.06),
                          lane_arrows[i].animate.set_color(S.GREY_DARK), run_time=0.4)
            vo.wait_until("Your badge would pass")
            self.play(FadeIn(badge_g, shift=RIGHT * 0.2), run_time=0.5)
            ghost = b.copy().set_opacity(0.35)
            self.play(ghost.animate.move_to(gb.lanes[2].get_left() + LEFT * 0.75), run_time=0.9)
            ok3 = mark_ok(0.32).next_to(gb.lanes[2], DOWN, buff=0.12)
            self.play(gb.lanes[2].bg.animate.set_stroke(OK_C).set_fill(OK_C, 0.2), FadeIn(ok3, scale=1.3),
                      run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 1 ---------------------------------------------------------------- gate A turns the badge back
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(ghost), FadeOut(src0), run_time=0.4)
            self.play(FadeIn(ga, shift=DOWN * 0.2), run_time=0.7)
            vo.wait_until("and it only looks for")
            panel = text_panel(PREFLIGHT_SHORT, size=20, t2c={"~/.aws/credentials": STORE_C,
                                                               "AWS_ACCESS_KEY_ID": ROUTE_C})
            panel.move_to([0, -1.95, 0]).align_to([-6.4, 0, 0], LEFT)
            src1 = evidence_tag("code", "providers/__init__.py:40-44").next_to(panel, RIGHT, buff=0.3)
            src1.align_to(panel, DOWN)
            self.play(FadeIn(panel, shift=UP * 0.15), FadeIn(src1), run_time=0.7)
            self.play(Indicate(panel.rows[1], color=ROUTE_C, scale_factor=1.03), run_time=0.7)
            vo.wait_until("or a file called credentials")
            self.play(Indicate(VGroup(panel.rows[2], panel.rows[3]), color=STORE_C, scale_factor=1.03), run_time=0.8)
            vo.wait_until("SSO never creates that file")
            nofile = chip("~/.aws/credentials · not there", ERR_C, size=20, fill=0.1)
            nofile.next_to(src1, UP, buff=0.3).align_to(src1, LEFT)
            self.play(FadeIn(nofile, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("so gate A turns you away")
            self.play(badge_g.animate.shift(RIGHT * (ga.get_left()[0] - b.get_right()[0] - 0.05)), run_time=0.6,
                      rate_func=rate_functions.ease_in_quad)
            self.play(ga.bar.animate.set_color(ERR_C), Wiggle(ga.bar), run_time=0.5)
            self.play(badge_g.animate.shift(LEFT * (badge_g.get_x() + 5.2)), run_time=0.5)
            msg = VGroup(sans("the voice CLI prints:", 20, ERR_C),
                         text_panel(VOICE_MESSAGE, size=20, colors={0: ERR_C})).arrange(DOWN, buff=0.12,
                                                                                         aligned_edge=LEFT)
            msg.body = msg[1]
            msg.move_to([0, -2.05, 0])
            self.play(FadeOut(VGroup(panel, src1, nofile)), FadeIn(msg, scale=0.95), run_time=0.6)
            self.play(msg.body.bg.animate.set_stroke(ERR_C, 4), run_time=0.3)
            self.play(msg.body.bg.animate.set_stroke(S.GREY_DARK, 2), run_time=0.3)
            self.play(msg.body.bg.animate.set_stroke(ERR_C, 4), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(msg), ga.bar.animate.set_color(S.WHITE), run_time=0.5)

        # 2 ---------------------------------------------------------------- the empty file opens gate A
        with self.voiceover(SAY[2]) as vo:
            term = VGroup(sans("on your laptop:", 20, S.GREY), text_panel(["$ touch ~/.aws/credentials"], size=22))
            term.arrange(DOWN, buff=0.1, aligned_edge=LEFT).move_to([0, -1.6, 0]).align_to([-6.4, 0, 0], LEFT)
            self.play(FadeIn(term), run_time=0.5)
            vo.wait_until("which creates it empty")
            f = doc_glyph(color=STORE_C, width=0.55, height=0.72, lines=0)
            f_lab = VGroup(mono("credentials", 20, STORE_C), sans("0 bytes", 20, S.GREY)).arrange(DOWN, buff=0.06)
            fg = VGroup(f, f_lab).arrange(DOWN, buff=0.1).next_to(term, RIGHT, buff=0.4)
            self.play(FadeIn(fg, scale=0.6), run_time=0.6)
            vo.wait_until("Gate A sees that the file exists")
            pivot = ga.bar.get_start()
            ok_a = VGroup(mark_ok(0.3), sans("the file exists", 20, OK_C)).arrange(RIGHT, buff=0.12)
            ok_a.next_to(ga, DOWN, buff=0.15).align_to(ga[1], RIGHT)
            self.play(Indicate(fg, color=STORE_C), run_time=0.5)
            self.play(ga.bar.animate.set_color(OK_C).rotate(0.4 * PI, about_point=pivot), FadeIn(ok_a),
                      run_time=0.7)
            self.play(FadeOut(b_lab), b.animate.move_to([ga.get_x(), GATE_Y - 0.1, 0]), run_time=0.6)
            vo.wait_until("Gate B finds nothing inside")
            self.play(b.animate.move_to(gb.lanes[1].get_left() + LEFT * 0.75), run_time=0.6)
            skip = chip("no section for your profile", S.GREY, size=20, mono_font=False, fill=0.1)
            skip.move_to([0, -0.95, 0]).align_to([6.5, 0, 0], RIGHT)
            x2 = mark_bad(0.22).next_to(gb.lanes[1], RIGHT, buff=0.08)
            src2 = evidence_tag("code", "credentials.py:20-27").next_to(skip, DOWN, buff=0.15).align_to(skip, RIGHT)
            self.play(gb.lanes[1].animate.set_opacity(0.35), FadeIn(x2), FadeIn(skip), FadeIn(src2), run_time=0.6)
            vo.wait_until("and still uses your SSO lane")
            self.play(b.animate.move_to(gb.lanes[2].get_left() + LEFT * 0.75), run_time=0.5)
            dot = Dot(radius=0.11, color=ROUTE_C).move_to(gb.lanes[2].get_left())
            self.play(FadeIn(dot), run_time=0.2)
            self.play(dot.animate.move_to(stream.band.get_center() + DOWN * 0.85),
                      lane_arrows[2].animate.set_color(ROUTE_C), run_time=0.8)
            self.play(FadeOut(dot), Flash(stream.band, color=AWS_C), run_time=0.5)
            fix_src = evidence_tag("notes", "TEAM_SETUP.md:618 · the documented fix")
            fix_src.next_to(term, DOWN, buff=0.3).align_to(term, LEFT)
            self.play(FadeIn(fix_src), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(term, fg, skip, src2, fix_src, ok_a)), b.animate.move_to([-5.2, GATE_Y, 0]),
                  ga.bar.animate.set_color(S.WHITE).rotate(-0.4 * PI, about_point=pivot), run_time=0.6)
        self.play(FadeIn(b_lab), run_time=0.3)

        # 3 ---------------------------------------------------------------- the browser page goes around gate A
        with self.voiceover(SAY[3]) as vo:
            page = VGroup(RoundedRectangle(width=2.0, height=0.8, corner_radius=0.12, stroke_color=ROUTE_C,
                                           stroke_width=2.5).set_fill(ROUTE_C, 0.08),
                          sans("browser page", 20, ROUTE_C))
            page[1].move_to(page[0])
            page.move_to([-5.0, -0.55, 0])
            route = VMobject(stroke_color=ROUTE_C, stroke_width=4).set_points_smoothly(
                [page.get_right(), [-1.5, -0.6, 0], [0.2, -0.3, 0], gb.lanes[2].get_left() + DOWN * 0.05])
            self.play(FadeIn(page), run_time=0.5)
            self.play(Create(route), run_time=1.0)
            pkt = Dot(radius=0.11, color=ROUTE_C).move_to(page.get_right())
            self.play(MoveAlongPath(pkt, route), run_time=1.0, rate_func=linear)
            self.play(pkt.animate.move_to(stream.band.get_center() + DOWN * 0.85), run_time=0.5)
            self.play(FadeOut(pkt), Flash(stream.band, color=AWS_C), run_time=0.4)
            vo.wait_until("The web bridge skips the preflight")
            quote = text_panel(WEB_BRIDGE_QUOTE.split("\n"), size=20, border=ROUTE_C)
            quote.move_to([0.4, -2.0, 0])
            q_src = evidence_tag("code", "src/web/server.py:201-203").next_to(quote, DOWN, buff=0.15)
            self.play(FadeIn(quote, shift=UP * 0.1), FadeIn(q_src), run_time=0.6)
            vo.wait_until("so only the command-line client")
            dots = VGroup()
            for k, t in enumerate(["cli.py:82", "smoke.py:161"]):
                d = VGroup(Dot(radius=0.1, color=ERR_C), mono(t, 20, ERR_C)).arrange(RIGHT, buff=0.12)
                dots.add(d)
            dots.arrange(RIGHT, buff=0.35).next_to(ga, UP, buff=0.2)
            self.play(LaggedStart(*[FadeIn(d, scale=1.3) for d in dots], lag_ratio=0.4), run_time=0.8)
            vo.wait_until("The check dates from")
            born = born_on(*BORN["preflight"], size=20)
            first = sans("it dates from the first commit", 20, S.GREY)
            bg = VGroup(born, first).arrange(DOWN, buff=0.12).move_to([0.4, -1.5, 0])
            self.play(FadeOut(VGroup(quote, q_src)), run_time=0.3)
            self.play(FadeIn(bg, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("It is a usability bug")
            bug = chip("usability bug · one-line fix waiting", S.GOLD, size=20, mono_font=False, fill=0.12)
            err = chip("errata: the label says 'Nova 2 Sonic'; the default is 2.5", S.GREY, size=20,
                       mono_font=False, fill=0.05)
            VGroup(bug, err).arrange(DOWN, buff=0.15).next_to(bg, DOWN, buff=0.2)
            self.play(FadeIn(bug, shift=UP * 0.1), run_time=0.5)
            self.play(FadeIn(err), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(bg, bug, err)), run_time=0.5)

        # 4 ---------------------------------------------------------------- quick check q2
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Does the browser page need\nthe empty credentials file?", width=8.0)
            qc.move_to([0.2, -2.15, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.5)
            vo.wait_until("No.")
            ans = answer_card("No: the web bridge never calls the preflight.", width=8.0).move_to(qc)
            self.play(FadeOut(qc), FadeIn(ans), Indicate(route, color=ROUTE_C), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
