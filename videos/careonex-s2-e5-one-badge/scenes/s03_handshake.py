"""S03 · From face to badge (V-E2 BadgeHandshake, stations 1-6).

1. The ten-station strip; (1) the invite envelope; (2) `aws configure sso` prompts fill a GREY ~/.aws/config card,
   stamp "no keys in this file" (TEAM NOTES TEAM_SETUP.md:586-600).
2. (3) `aws sso login`: a browser tile (illustration, no URL): password dots, then a phone "MFA" (TEAM_SETUP.md:27).
3. (4) IAM Identity Center drops a GREEN token file into ~/.aws/sso/cache/ with a lock and a small clock.
4. (5) the token rides a PINK arrow to STS; STS prints the WHITE badge AC215: three blank slots, a big 8 h clock.
5. (6) get-caller-identity: the badge in a mirror; the redacted ARN with three underlines; INFERRED on the role shape.
6. The decoder card (permission set / role / profile), kept to the end.
7. Contrast strip: IAM user (crossed out, course L15 02:33) vs ours (TEAM_SETUP.md:524).
"""

from manim import *

from common import (ACCOUNT, ACCOUNT_C, AWS_C, BADGE_C, CONFIG_CARD, CONFIGURE_SSO, ERR_C, LAPTOP_C, NARRATION,
                    OK_C, PROFILE, ROUTE_C, STATIONS, STORE_C, aws_box, badge, card, clock_face, course_tag,
                    doc_glyph, envelope, evidence_tag, inferred, mark_ok, mono, padlock, sans, serif, stamp, strike,
                    terminal, text_panel)
from explainer import style as S
from explainer.scene import VoiceScene

SAY = NARRATION["S03"]

STRIP_Y = 3.3
NAMES = ["invite", "configure sso", "sso login + MFA", "token cache", "STS · 8 h", "get-caller-identity",
         "just up's gate", "~/.aws mount", "the SDK signs", "ECS: a hat"]


def station_strip() -> VGroup:
    """Ten numbered circles joined by lines; .dots[i], .nums[i]; the active station's name goes under it."""
    xs = np.linspace(-6.0, 6.0, 10)
    dots, nums = VGroup(), VGroup()
    for i, x in enumerate(xs):
        c = Circle(radius=0.24, stroke_color=S.GREY_DARK, stroke_width=2.5).set_fill(S.BG, 1).move_to([x, STRIP_Y, 0])
        dots.add(c)
        nums.add(mono(str(i + 1), 20, S.GREY).move_to(c))
    lines = VGroup(*[Line(a.get_right(), b.get_left(), color=S.GREY_DARK, stroke_width=2)
                     for a, b in zip(dots, dots[1:])])
    g = VGroup(lines, dots, nums)
    g.dots, g.nums = dots, nums
    return g


def term(lines, title, **kw) -> VGroup:
    t = terminal(lines, title=title, **kw)
    t[2].become(sans(title, 20, S.GREY).move_to(t.bar))
    return t


def folder(label: str, width: float = 3.6, height: float = 2.2) -> VGroup:
    """A GREY folder card on the laptop (~/.aws/sso/cache/)."""
    body = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=LAPTOP_C,
                            stroke_width=2.5).set_fill(LAPTOP_C, 0.06)
    tab = RoundedRectangle(width=width * 0.4, height=0.3, corner_radius=0.08, stroke_color=LAPTOP_C,
                           stroke_width=2.5).set_fill(LAPTOP_C, 0.12)
    tab.next_to(body.get_corner(UL), UR, buff=0).shift(DOWN * 0.05)
    lab = mono(label, 22, S.WHITE).next_to(body.get_top(), DOWN, buff=0.18)
    g = VGroup(tab, body, lab)
    g.body = body
    return g


def browser_tile(width: float = 5.4, height: float = 3.2) -> VGroup:
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.14, stroke_color=S.GREY,
                             stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
    bar = Rectangle(width=width - 0.2, height=0.36, stroke_width=0).set_fill(S.GREY_DARK, 1)
    bar.next_to(frame.get_top(), DOWN, buff=0.1)
    url = RoundedRectangle(width=width * 0.6, height=0.22, corner_radius=0.1, stroke_width=0).set_fill(S.GREY, 0.3)
    url.move_to(bar)
    title = serif("Sign in", 26, S.WHITE).next_to(bar, DOWN, buff=0.25)
    field = RoundedRectangle(width=width * 0.7, height=0.5, corner_radius=0.08, stroke_color=S.GREY,
                             stroke_width=2).next_to(title, DOWN, buff=0.55)
    flab = sans("password", 20, S.GREY).next_to(field, UP, buff=0.06).align_to(field, LEFT)
    g = VGroup(frame, bar, url, title, flab, field)
    g.field = field
    return g


def phone(code: str = "MFA") -> VGroup:
    body = RoundedRectangle(width=1.1, height=1.9, corner_radius=0.16, stroke_color=S.WHITE,
                            stroke_width=2.5).set_fill(S.BG, 1)
    btn = Circle(radius=0.07, stroke_color=S.WHITE, stroke_width=2).move_to(body.get_bottom() + UP * 0.18)
    lab = sans(code, 24, S.WHITE).move_to(body).shift(UP * 0.3)
    digits = VGroup(*[Dot(radius=0.05, color=OK_C) for _ in range(6)]).arrange(RIGHT, buff=0.07)
    digits.next_to(lab, DOWN, buff=0.22)
    g = VGroup(body, btn, lab, digits)
    g.digits = digits
    return g


def big_badge() -> VGroup:
    """The WHITE badge AC215: three blank slots (never values) and a big 8 h clock. .slots, .clock."""
    b = badge(hours=False, scale=1.45)
    clk = clock_face(radius=0.6, color=BADGE_C).next_to(b, RIGHT, buff=0.35)
    h8 = sans("8 h", 30, BADGE_C).next_to(clk, DOWN, buff=0.1)
    g = VGroup(b, clk, h8)
    g.card, g.slots, g.clock = b, b.slots, clk
    return g


class BadgeHandshake(VoiceScene):
    def construct(self):
        strip = station_strip()
        state = {"name": None}

        def light(i: int, run_time: float = 0.6):
            """Light station i (0-based), grey the previous one, swap the name under the strip."""
            anims = []
            for j in range(i):
                anims.append(strip.dots[j].animate.set_fill(S.GREY_DARK, 1).set_stroke(S.GREY))
            anims.append(strip.dots[i].animate.set_fill(ROUTE_C, 0.35).set_stroke(ROUTE_C))
            anims.append(strip.nums[i].animate.set_color(S.WHITE))
            name = sans(f"{i + 1} · {NAMES[i]}", 22, ROUTE_C).next_to(strip.dots[i], DOWN, buff=0.12)
            if name.get_left()[0] < -6.5:
                name.align_to([-6.5, 0, 0], LEFT)
            if name.get_right()[0] > 6.5:
                name.align_to([6.5, 0, 0], RIGHT)
            if state["name"] is not None:
                anims.append(FadeOut(state["name"]))
            anims.append(FadeIn(name))
            state["name"] = name
            self.play(*anims, run_time=run_time)

        # 1 ---------------------------------------------------------------- stations 1 and 2
        with self.voiceover(SAY[0]) as vo:
            vo.wait_until("Follow the ten stations")
            self.play(LaggedStart(*[FadeIn(VGroup(d, n), scale=0.6) for d, n in zip(strip.dots, strip.nums)],
                                  lag_ratio=0.1), Create(strip[0]), run_time=1.6)
            vo.wait_until("Station one")
            light(0)
            env = envelope(width=1.6).move_to([-7.5, 0.6, 0])
            self.play(env.animate.move_to([0, 0.8, 0]), run_time=1.0)
            inv = serif("invite · open it the same day;", 28).next_to(env, DOWN, buff=0.35)
            inv2 = serif("the link expires", 28, ERR_C).next_to(inv, DOWN, buff=0.12)
            self.play(FadeIn(inv), run_time=0.5)
            clk = clock_face(radius=0.3, color=ERR_C).next_to(inv2, LEFT, buff=0.25)
            self.play(FadeIn(inv2), FadeIn(clk), Rotate(clk.hand, -2 * PI, about_point=clk[0].get_center()),
                      run_time=1.2)
            vo.wait_until("Station two")
            self.play(FadeOut(VGroup(env, inv, inv2, clk)), run_time=0.5)
            light(1)
            t2 = term(CONFIGURE_SSO, "terminal · once", size=20)
            t2.move_to([-3.25, 0.35, 0])
            cfg = text_panel(CONFIG_CARD, size=20, width=5.6)
            cfg_lab = mono("~/.aws/config", 22, LAPTOP_C).next_to(cfg, UP, buff=0.12).align_to(cfg, LEFT)
            cfg_g = VGroup(cfg, cfg_lab).move_to([3.5, 0.35, 0])
            tag = evidence_tag("notes", "TEAM_SETUP.md:586-600").move_to([0, -2.85, 0])
            self.play(FadeIn(VGroup(*t2[:3], t2.body.bg)), FadeIn(cfg.bg), FadeIn(cfg_lab), FadeIn(tag),
                      run_time=0.6)
            self.play(AddTextLetterByLetter(t2.rows[0]), run_time=1.0)
            vo.wait_until("It asks for")
            # the prompts appear; each answer lands as a line in the config card
            feed = [(1, [5]), (2, [6]), (3, [3]), (4, []), (5, [2, 1]), (6, [0])]
            pace = max(0.5, (vo.time_until("and saves a profile") - 0.2) / 5)
            for k, (row, targets) in enumerate(feed):
                if k == 5:
                    vo.wait_until("and saves a profile")
                anims = [FadeIn(t2.rows[row], shift=UP * 0.06)]
                for ti in targets:
                    anims.append(FadeIn(cfg.rows[ti], shift=RIGHT * 0.3))
                self.play(*anims, run_time=min(0.6, pace))
                if k < 5:
                    self.wait(max(0.0, pace - 0.6))
            vo.wait_until("Look at what it writes")
            self.play(Indicate(cfg.rows, color=S.WHITE, scale_factor=1.03), run_time=1.0)
            vo.wait_until("No keys")
            nokeys = stamp("no keys in this file", OK_C, size=22, angle=0.1).next_to(cfg, DOWN, buff=0.3)
            self.play(FadeIn(nokeys, scale=1.3), run_time=0.5)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- station 3: sso login + MFA
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(t2, cfg_g, nokeys, tag)), run_time=0.5)
            light(2)
            t3 = term(["$ aws sso login --profile careonex-team"], "terminal", size=20).move_to([0, 1.85, 0])
            self.play(FadeIn(VGroup(*t3[:3], t3.body.bg)), run_time=0.3)
            self.play(AddTextLetterByLetter(t3.rows[0]), run_time=1.0)
            vo.wait_until("A browser opens")
            br = browser_tile().move_to([-1.4, -0.85, 0])
            ill = stamp("illustration", S.GREY, size=18, angle=0.1).next_to(br.get_corner(UL), LEFT, buff=0.08)
            tag3 = evidence_tag("notes", "TEAM_SETUP.md:27").next_to(br, DOWN, buff=0.2)
            ct = course_tag("AC215 L10, 03:05").to_corner(DR, buff=0.45).shift(LEFT * 0.15 + UP * 0.1)
            self.play(FadeIn(br, shift=UP * 0.2), FadeIn(ill), FadeIn(tag3), FadeIn(ct), run_time=0.7)
            vo.wait_until("with your password")
            pw = VGroup(*[Dot(radius=0.07, color=S.WHITE) for _ in range(10)]).arrange(RIGHT, buff=0.1)
            pw.move_to(br.field).align_to(br.field, LEFT).shift(RIGHT * 0.2)
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in pw], lag_ratio=0.2), run_time=1.0)
            vo.wait_until("and a second factor")
            ph = phone().next_to(br, RIGHT, buff=0.8)
            self.play(FadeIn(ph, shift=LEFT * 0.3), run_time=0.6)
            self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in ph.digits], lag_ratio=0.2), run_time=0.8)
            okm = mark_ok(0.45).next_to(br.field, DOWN, buff=0.25)
            self.play(Create(okm), run_time=0.4)
            vo.wait_until("That is the only step")
            only = card("the only step where a person is checked", color=S.WHITE, width=6.0, size=24)
            only.move_to([2.6, -2.95, 0])
            self.play(FadeOut(tag3), FadeOut(ct), FadeIn(only, shift=UP * 0.15), run_time=0.6)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- station 4: the token cache
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(t3, br, ill, pw, ph, okm, only)), run_time=0.5)
            light(3)
            cache = folder("~/.aws/sso/cache/", width=5.0, height=2.6).move_to([-3.4, -0.2, 0])
            lap_lab = sans("YOUR LAPTOP", 20, LAPTOP_C).next_to(cache, DOWN, buff=0.15)
            desk = aws_box("IAM Identity Center", "the reception desk", width=3.8, name_size=22, sub_size=20)
            desk.move_to([3.6, -0.2, 0])
            self.play(FadeIn(cache), FadeIn(lap_lab), run_time=0.5)
            vo.wait_until("called IAM Identity Center")
            self.play(FadeIn(desk, shift=LEFT * 0.2), run_time=0.6)
            vo.wait_until("remembers that sign-in")
            tok = doc_glyph(STORE_C, width=0.7, height=0.9).move_to(desk).set_z_index(5)
            arc = ArcBetweenPoints(desk.get_left() + LEFT * 0.1, cache.body.get_center() + DOWN * 0.25 + LEFT * 1.3, angle=0.6)
            self.play(FadeIn(tok, scale=0.5), run_time=0.3)
            self.play(MoveAlongPath(tok, arc), run_time=1.3)
            vo.wait_until("a cache file")
            lock = padlock(BADGE_C, size=0.4).next_to(tok, RIGHT, buff=0.2).shift(UP * 0.15)
            small = clock_face(radius=0.22, color=BADGE_C).next_to(lock, DOWN, buff=0.1)
            self.play(FadeIn(lock), FadeIn(small), run_time=0.5)
            vo.wait_until("with a clock")
            sess = sans("sign-in session", 20, BADGE_C).next_to(small, RIGHT, buff=0.15)
            self.play(FadeIn(sess), Rotate(small.hand, -PI, about_point=small[0].get_center()), run_time=1.0)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- station 5: STS prints the badge
        with self.voiceover(SAY[3]) as vo:
            light(4)
            sts = aws_box("STS", "the badge printer", width=3.8, name_size=26, sub_size=20).move_to(desk)
            self.play(FadeOut(desk), run_time=0.3)
            self.play(FadeIn(sts), run_time=0.3)
            vo.wait_until("it carries that token")
            rider = tok.copy().set_z_index(6)
            arrow = Arrow(cache.body.get_right(), sts.get_left(), color=ROUTE_C, buff=0.15, stroke_width=4)
            self.play(GrowArrow(arrow), run_time=0.6)
            self.play(rider.animate.move_to(sts.get_left() + LEFT * 0.3), run_time=1.0)
            self.play(FadeOut(rider, scale=0.4), Indicate(sts, color=AWS_C), run_time=0.6)
            vo.wait_until("STS prints")
            bb = big_badge().move_to([1.0, -0.2, 0])
            self.play(FadeOut(arrow), FadeOut(VGroup(cache, lap_lab, tok, lock, small, sess)),
                      sts.animate.move_to([4.4, 1.5, 0]), run_time=0.7)
            self.play(FadeIn(bb.card, shift=DOWN * 0.3 + LEFT * 0.3), run_time=0.7)
            vo.wait_until("an access key")
            labs = VGroup(*[sans(t, 22, S.GREY) for t in ("access key", "secret", "session token")])
            for lab, slot in zip(labs, bb.slots):
                lab.next_to(slot, LEFT, buff=0.3)
            for lab in labs:
                lab.align_to(bb.card.frame.get_left() + LEFT * 0.25, RIGHT)
            for lab, slot in zip(labs, bb.slots):
                self.play(FadeIn(lab, shift=RIGHT * 0.15), Indicate(slot, color=S.WHITE), run_time=0.45)
            blank = serif("three blank slots: never shown", 22, S.GREY).next_to(bb, DOWN, buff=0.45)
            self.play(FadeIn(blank), run_time=0.4)
            vo.wait_until("good for eight hours")
            self.play(FadeIn(bb.clock), FadeIn(bb[2]), run_time=0.4)
            self.play(Rotate(bb.clock.hand, -2 * PI, about_point=bb.clock[0].get_center()), run_time=1.2)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- station 6: the mirror
        with self.voiceover(SAY[4]) as vo:
            light(5)
            self.play(FadeOut(VGroup(sts, labs, blank)), bb.animate.scale(0.8).move_to([-3.4, 0.45, 0]), run_time=0.7)
            t6 = term(["$ aws sts get-caller-identity --profile careonex-team"], "terminal", size=20)
            t6.move_to([0, 2.5, 0])
            mirror = RoundedRectangle(width=4.6, height=2.3, corner_radius=0.5, stroke_color=S.WHITE,
                                      stroke_width=2.5).set_fill(S.WHITE, 0.08).move_to([3.5, 0.45, 0])
            shine = Line(mirror.get_corner(UL) + RIGHT * 0.5 + DOWN * 0.3, mirror.get_corner(UL) + RIGHT * 0.9 + DOWN * 0.1,
                         color=S.WHITE, stroke_width=2).set_opacity(0.5)
            self.play(FadeOut(state["name"]), FadeIn(VGroup(*t6[:3], t6.body.bg)), run_time=0.3)
            state["name"] = None
            self.play(AddTextLetterByLetter(t6.rows[0]), FadeIn(mirror), FadeIn(shine), run_time=1.0)
            vo.wait_until("holds the badge up")
            refl = bb.copy().move_to(mirror).fade(0.55)
            refl.flip(UP)
            self.play(bb.animate.shift(RIGHT * 1.2), run_time=0.6)
            self.play(FadeIn(refl), run_time=0.6)
            vo.wait_until("The answer is an address")
            parts = [("arn:aws:sts::", S.GREY), (ACCOUNT, ACCOUNT_C), (":assumed-role/", S.GREY),
                     ("AWSReservedSSO_AC215_<…>", BADGE_C), ("/", S.GREY), ("<you>", ROUTE_C)]
            arn = VGroup(*[mono(t, 22, c) for t, c in parts]).arrange(RIGHT, buff=0.02)
            for p in arn:
                p.align_to(arn[0], DOWN)
            if arn.width > 12.8:
                arn.scale_to_fit_width(12.8)
            arn.move_to([0, -1.25, 0])
            self.play(FadeIn(arn, lag_ratio=0.1), run_time=1.0)

            def under(m, color, text, dy):
                u = Line(m.get_corner(DL) + DOWN * 0.08, m.get_corner(DR) + DOWN * 0.08, color=color, stroke_width=3)
                lab = serif(text, 22, color).next_to(u, DOWN, buff=0.12 + dy)
                return u, lab

            u1, l1 = under(arn[1], ACCOUNT_C, "the building (our account, hidden)", 0.0)
            u2, l2 = under(arn[3], BADGE_C, "the role your template became", 0.45)
            u3, l3 = under(arn[5], ROUTE_C, "your session", 0.0)
            l1.align_to(u1, LEFT)
            l3.align_to(u3, RIGHT)
            l2.align_to(u2, LEFT)
            if l2.get_right()[0] > 6.5:
                l2.shift(LEFT * (l2.get_right()[0] - 6.5))
            vo.wait_until("the building")
            self.play(Create(u1), FadeIn(l1), run_time=0.6)
            vo.wait_until("a role whose name")
            inf = inferred("role-name shape · capture A1").next_to(l2, DOWN, buff=0.2).align_to(l2, LEFT)
            if inf.get_right()[0] > 6.5:
                inf.shift(LEFT * (inf.get_right()[0] - 6.5))
            self.play(Create(u2), FadeIn(l2), FadeIn(inf), run_time=0.6)
            vo.wait_until("and your session")
            self.play(Create(u3), FadeIn(l3), run_time=0.6)
            self.wait(vo.remaining())

        # 6 ---------------------------------------------------------------- the decoder card
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(t6, mirror, shine, refl, bb, arn, u1, u2, u3, l1, l2, l3, inf)), run_time=0.6)
            rows_spec = [("permission set", "AC215", "the template Nadir edits, in one place", S.WHITE),
                         ("role", "AWSReservedSSO_AC215_…", "what the template becomes inside the account", BADGE_C),
                         ("profile", PROFILE, "your laptop's nickname for this account + this role", LAPTOP_C)]
            rows = VGroup()
            for term_, name, desc, col in rows_spec:
                head = VGroup(sans(term_, 24, col), mono(name, 22, col)).arrange(RIGHT, buff=0.3)
                d = serif("= " + desc, 22, S.GREY)
                rows.add(VGroup(head, d).arrange(DOWN, buff=0.08, aligned_edge=LEFT))
            rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            # align the names in a column
            name_x = max(r[0][0].get_right()[0] for r in rows) + 0.3
            for r in rows:
                r[0][1].align_to([name_x, 0, 0], LEFT)
            box = RoundedRectangle(width=rows.width + 0.6, height=rows.height + 0.45, corner_radius=0.14,
                                   stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 0.95)
            dec = VGroup(box, rows)
            rows.move_to(box)
            dec.move_to([0, 2.55 - dec.height / 2, 0])
            dhead = sans("DECODER", 20, S.GREY).next_to(box, UP, buff=0.06).align_to(box, LEFT)
            self.play(Create(box), FadeIn(dhead), run_time=0.6)
            for k, anchor in enumerate(("The permission set", "The role is", "The profile")):
                vo.wait_until(anchor)
                self.play(FadeIn(rows[k], shift=RIGHT * 0.2), run_time=0.7)
            self.wait(vo.remaining())

        # 7 ---------------------------------------------------------------- contrast strip
        with self.voiceover(SAY[6]) as vo:
            left = card("IAM user:\npermanent badge +\nkey on disk forever", color=S.GREY, width=4.6, size=24)
            right = card("ours: SSO only · no IAM users ·\ntemporary keys · MFA ·\none place to revoke",
                         color=S.WHITE, width=6.4, size=24)
            left.move_to([-3.9, dec.get_bottom()[1] - 0.3 - left.height / 2, 0])
            right.move_to([2.75, left.get_center()[1], 0])
            ct2 = course_tag("AC215 L15, 02:33").next_to(left, DOWN, buff=0.2)
            tag7 = evidence_tag("notes", "TEAM_SETUP.md:524").next_to(right, DOWN, buff=0.2)
            vo.wait_until("Nobody on the team")
            self.play(FadeIn(left, shift=UP * 0.15), FadeIn(ct2), run_time=0.7)
            vo.wait_until("like the one")
            x = strike(left.bg, ERR_C)
            self.play(Create(x), run_time=0.5)
            vo.wait_until("That is a choice")
            self.play(FadeIn(right, shift=UP * 0.15), FadeIn(tag7), run_time=0.7)
            vo.wait_until("temporary keys")
            self.play(Indicate(right.body, color=S.WHITE, scale_factor=1.03), run_time=1.0)
            self.wait(vo.remaining())
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
