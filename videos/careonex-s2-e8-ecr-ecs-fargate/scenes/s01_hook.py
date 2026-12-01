"""S01 · One variable, eight services (the hook).

1. Calendar strip (cursor on 11-12, M3). Left: the laptop, web -> retrieve:8080 (a packet hops). Right: the
   same web, a long PINK arrow out of the laptop into an empty dashed ORANGE account. YELLOW diff strip:
   docker-compose.cloud.yml:13-14 (masked).
2. The voice client's one new trick (c2268a0) + born-on chip; card "Between those two ends, what got built?"
3. The account fills: row 1 on the request's path (sign, padlock, receptionist, fence, rented machine),
   row 2 behind the scenes (shelf, desk, three hats, locker, diary, smoke detector); coins; meter -> ~$6/day.
4. Eight ORANGE service cards with one-line jobs; footer; cast card.
5. The night ribbon with the eight deploy/retrieve commits (Claude lane, real UTC times); objective 2 chip;
   jump to 11-26: the building gets the RED "deleted 11-26" stamp; three promises.
6. The size riddle card (answered in S06). Fade all.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_BOX_C, CLAUDE_C, CONNY_C, CONT_C, ERR_C, GUESS_C, HAT_C, LAYER_C, LIB_C, MONEY_C,
                    NARRATION, PORT_C, QUESTION_C, born_on, chip, dashed_outline, deleted_stamp, evidence_tag,
                    hat, mono, night_ribbon, sans, serif, smoke_detector, stamp, street_sign, svc)

SAY = NARRATION["S01"]

# the eight deploy/retrieve commits, UTC (MEASURED: git log -- deploy/retrieve at b75a300)
COMMITS = ["19:37", "23:19", "23:35", "01:29", "01:40", "03:21", "03:45", "03:56"]


# ------------------------------------------------------------------ small icons (this scene only)
def web_with_voice(width: float = 2.6) -> VGroup:
    """BLUE web CONTAINER with the lighter-BLUE LIBRARY 'voice agent' inside."""
    frame = RoundedRectangle(width=width, height=1.9, corner_radius=0.14, stroke_color=CONT_C,
                             stroke_width=2.5).set_fill(CONT_C, 0.10)
    tag = sans("CONTAINER", 20, CONT_C)
    name = mono("web", 24)
    head = VGroup(tag, name).arrange(RIGHT, buff=0.2, aligned_edge=DOWN)
    head.next_to(frame.get_corner(UL), DR, buff=0.15)
    lib_f = RoundedRectangle(width=width - 0.3, height=0.95, corner_radius=0.1, stroke_color=LIB_C,
                             stroke_width=2).set_fill(LIB_C, 0.10)
    lib_f.align_to(frame, DOWN).shift(UP * 0.15).set_x(frame.get_x())
    lt = sans("LIBRARY", 20, LIB_C)
    ln = mono("voice agent", 20)
    lib_in = VGroup(lt, ln).arrange(DOWN, buff=0.06, aligned_edge=LEFT).move_to(lib_f)
    return VGroup(frame, head, lib_f, lib_in)


def padlock(color=GUESS_C) -> VGroup:
    body = RoundedRectangle(width=0.62, height=0.5, corner_radius=0.07, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.2)
    shackle = Arc(radius=0.2, start_angle=0, angle=PI, stroke_color=color, stroke_width=4)
    shackle.next_to(body, UP, buff=0)
    key = Dot(radius=0.05, color=color).move_to(body)
    return VGroup(shackle, body, key)


def receptionist(color=AWS_BOX_C) -> VGroup:
    head = Circle(radius=0.14, stroke_color=color, stroke_width=3).set_fill(color, 0.3)
    torso = Arc(radius=0.26, start_angle=0, angle=PI, stroke_color=color, stroke_width=3)
    torso.next_to(head, DOWN, buff=0.02)
    desk = Rectangle(width=1.0, height=0.36, stroke_color=color, stroke_width=3).set_fill(color, 0.2)
    desk.next_to(torso, DOWN, buff=-0.08)
    return VGroup(head, torso, desk)


def fence(color=S.GREY) -> VGroup:
    posts = VGroup(*[Line([x, -0.35, 0], [x, 0.35, 0], color=color, stroke_width=4) for x in (-0.45, -0.15, 0.15, 0.45)])
    rails = VGroup(*[Line([-0.6, y, 0], [0.6, y, 0], color=color, stroke_width=3) for y in (-0.15, 0.18)])
    return VGroup(posts, rails)


def rented_machine() -> VGroup:
    box = svc("retrieve", None, width=1.9)
    out = dashed_outline(box, AWS_BOX_C, buff=0.18, num_dashes=36)
    return VGroup(out, box)


def shelf_icon() -> VGroup:
    crate = RoundedRectangle(width=0.7, height=0.5, corner_radius=0.05, stroke_color=LAYER_C,
                             stroke_width=2.5).set_fill(LAYER_C, 0.3)
    plank = Line([-0.6, 0, 0], [0.6, 0, 0], color=AWS_BOX_C, stroke_width=5)
    plank.next_to(crate, DOWN, buff=0.02)
    legs = VGroup(*[Line(plank.get_center() + RIGHT * dx, plank.get_center() + RIGHT * dx + DOWN * 0.3,
                         color=AWS_BOX_C, stroke_width=4) for dx in (-0.5, 0.5)])
    return VGroup(crate, plank, legs)


def desk_icon() -> VGroup:
    top = Line([-0.6, 0, 0], [0.6, 0, 0], color=AWS_BOX_C, stroke_width=6)
    legs = VGroup(*[Line([dx, 0, 0], [dx, -0.45, 0], color=AWS_BOX_C, stroke_width=4) for dx in (-0.5, 0.5)])
    cards = VGroup(*[RoundedRectangle(width=0.36, height=0.26, corner_radius=0.03, stroke_color=S.WHITE,
                                      stroke_width=2).shift(RIGHT * dx + UP * (0.17 + 0.03 * i))
                     for i, dx in enumerate((-0.2, 0.05))])
    return VGroup(top, legs, cards)


def three_hats() -> VGroup:
    return VGroup(*[hat(None, size=0.42) for _ in range(3)]).arrange(RIGHT, buff=0.08)


def locker() -> VGroup:
    body = RoundedRectangle(width=0.55, height=0.8, corner_radius=0.05, stroke_color=AWS_BOX_C,
                            stroke_width=3).set_fill(AWS_BOX_C, 0.12)
    dial = Circle(radius=0.1, stroke_color=AWS_BOX_C, stroke_width=2.5).move_to(body).shift(RIGHT * 0.1)
    vents = VGroup(*[Line([-0.15, y, 0], [0.15, y, 0], color=AWS_BOX_C, stroke_width=2)
                     for y in (0.28, 0.2)]).move_to(body.get_top() + DOWN * 0.18)
    return VGroup(body, dial, vents)


def diary() -> VGroup:
    cover = RoundedRectangle(width=0.62, height=0.8, corner_radius=0.05, stroke_color=AWS_BOX_C,
                             stroke_width=3).set_fill(AWS_BOX_C, 0.12)
    spine = Line(cover.get_corner(UL) + RIGHT * 0.12, cover.get_corner(DL) + RIGHT * 0.12, color=AWS_BOX_C,
                 stroke_width=3)
    lines = VGroup(*[Line([-0.08, y, 0], [0.2, y, 0], color=S.WHITE, stroke_width=1.5, stroke_opacity=0.7)
                     for y in (0.15, 0.0, -0.15)]).move_to(cover).shift(RIGHT * 0.06)
    return VGroup(cover, spine, lines)


def detector() -> VGroup:
    d = smoke_detector("RollbackAlarm", size=20)
    return VGroup(d[0], d[1], d[2])          # disc, ring, led (the label is drawn by the row)


def gold_coin(radius: float = 0.17) -> VGroup:
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.45)
    return VGroup(c, sans("$", 20, S.BG).move_to(c))


def meter(reading: str = "$0.00") -> VGroup:
    disp = RoundedRectangle(width=2.6, height=0.7, corner_radius=0.1, stroke_color=MONEY_C,
                            stroke_width=3).set_fill(S.GREY_DARKER, 1)
    rd = mono(reading, 28, MONEY_C).move_to(disp)
    head = sans("METER · per day", 20, MONEY_C).next_to(disp, UP, buff=0.08).align_to(disp, LEFT)
    g = VGroup(disp, rd, head)
    g.disp, g.rd = disp, rd
    return g


def yellow_card(lines: list[str], size: float = 32, width: float = 10.0) -> VGroup:
    body = VGroup(*[serif(t, size) for t in lines]).arrange(DOWN, buff=0.18)
    if body.width > width - 0.6:
        body.scale_to_fit_width(width - 0.6)
    bg = RoundedRectangle(width=body.width + 0.7, height=body.height + 0.6, corner_radius=0.15,
                          stroke_color=QUESTION_C, stroke_width=3).set_fill(S.BG, 0.96)
    body.move_to(bg)
    return VGroup(bg, body)


def calendar_strip() -> VGroup:
    days = ["11-10", "11-11", "11-12", "11-13", "11-14"]
    chips = VGroup(*[chip(d, S.GREY_DARK, size=20, fill=0.06) for d in days]).arrange(RIGHT, buff=0.25)
    chips.move_to([-2.3, 2.95, 0])
    cur = Triangle(color=PORT_C).set_fill(PORT_C, 1).scale(0.1).rotate(PI).next_to(chips[2], UP, buff=0.04)
    chips[2].bg.set_stroke(PORT_C, 2.5)
    m3 = stamp("M3", QUESTION_C, size=22, angle=0.1).next_to(chips, RIGHT, buff=0.4)
    g = VGroup(chips, cur, m3)
    g.m3 = m3
    return g


class OneString(VoiceScene):
    def construct(self):
        # 1 ---------------------------------------------------------------- the two ends of one string
        with self.voiceover(SAY[0]) as vo:
            cal = calendar_strip()
            self.play(FadeIn(cal[0]), FadeIn(cal[1]), run_time=0.6)
            self.play(FadeIn(cal.m3, scale=1.4), run_time=0.4)

            lap_l = RoundedRectangle(width=6.1, height=2.6, corner_radius=0.16, stroke_color=S.GREY,
                                     stroke_width=2.5).move_to([-3.45, 0.35, 0])
            lap_l_t = sans("YOUR LAPTOP · one Compose network", 20, S.GREY).next_to(lap_l, UP, buff=0.08) \
                .align_to(lap_l, LEFT)
            web_l = web_with_voice(2.6).move_to([-5.0, 0.3, 0])
            retr_l = svc("retrieve", None, width=2.0, height=1.0).move_to([-1.55, 0.3, 0])
            arr_l = Arrow(web_l[0].get_right(), retr_l.frame.get_left(), buff=0.05, color=PORT_C, stroke_width=4,
                          max_tip_length_to_length_ratio=0.25)
            url_l = mono("http://retrieve:8080", 20, PORT_C).next_to(arr_l, UP, buff=0.12)
            url_l.set_y(1.43).align_to(retr_l.frame, RIGHT)
            left = VGroup(lap_l, lap_l_t, web_l, retr_l, arr_l, url_l)
            self.play(Create(lap_l), FadeIn(lap_l_t), FadeIn(web_l), FadeIn(retr_l), run_time=1.0)
            vo.wait_until("retrieve, port")
            self.play(GrowArrow(arr_l), FadeIn(url_l, shift=DOWN * 0.1), run_time=0.7)
            pk = Dot(arr_l.get_start(), radius=0.09, color=QUESTION_C)
            self.play(pk.animate.move_to(arr_l.get_end()), run_time=0.7)
            self.play(FadeOut(pk), Indicate(retr_l.frame, color=PORT_C, scale_factor=1.05), run_time=0.4)

            vo.wait_until("For Milestone 3")
            lap_r = RoundedRectangle(width=2.5, height=2.6, corner_radius=0.16, stroke_color=S.GREY,
                                     stroke_width=2.5).move_to([1.55, 0.35, 0])
            lap_r_t = sans("LAPTOP · M3", 20, S.GREY).next_to(lap_r, UP, buff=0.08).align_to(lap_r, LEFT)
            web_r = svc("web", None, width=1.9, height=1.0).move_to(lap_r).shift(DOWN * 0.05)
            acct = DashedVMobject(RoundedRectangle(width=2.3, height=2.6, corner_radius=0.16, stroke_color=AWS_BOX_C,
                                                   stroke_width=2.5), num_dashes=40).move_to([5.25, 0.35, 0])
            acct_t = VGroup(sans("AWS ACCOUNT", 20, AWS_BOX_C), serif("empty", 22, S.GREY)) \
                .arrange(DOWN, buff=0.1).move_to(acct)
            self.play(Create(lap_r), FadeIn(lap_r_t), FadeIn(web_r), run_time=0.8)
            vo.wait_until("The same setting")
            arr_r = Arrow(web_r.frame.get_right(), acct.get_left() + RIGHT * 0.05, buff=0.05, color=PORT_C,
                          stroke_width=4, max_tip_length_to_length_ratio=0.12)
            url_r = mono("https://<SERVICE_URL>", 20, PORT_C).move_to([4.5, 1.95, 0])
            self.play(Create(acct), FadeIn(acct_t), run_time=0.6)
            self.play(GrowArrow(arr_r), FadeIn(url_r, shift=DOWN * 0.1), run_time=0.7)
            pk2 = Dot(arr_r.get_start(), radius=0.09, color=QUESTION_C)
            self.play(pk2.animate.move_to(arr_r.get_end()), run_time=0.8)
            self.play(FadeOut(pk2), run_time=0.2)
            right = VGroup(lap_r, lap_r_t, web_r, acct, acct_t, arr_r, url_r)

            hdr = sans("docker-compose.cloud.yml : 13-14   (values masked)", 20, QUESTION_C)
            l1 = mono("CAREONEX_RETRIEVE_URL: ${…CLOUD_URL:-https://<SERVICE_URL>}", 20, S.WHITE,
                      t2c={"https://<SERVICE_URL>": PORT_C})
            l2 = mono("CAREONEX_RETRIEVE_API_KEY: ${CAREONEX_RETRIEVE_API_KEY:?…}", 20, S.WHITE)
            diff_rows = VGroup(hdr, l1, l2).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            diff_bg = RoundedRectangle(width=diff_rows.width + 0.5, height=diff_rows.height + 0.36, corner_radius=0.12,
                                       stroke_color=QUESTION_C, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            diff_bg.move_to([0, -1.95, 0])
            diff_rows.move_to(diff_bg)
            diff = VGroup(diff_bg, diff_rows)
            self.play(FadeIn(diff_bg), FadeIn(hdr), FadeIn(l1, shift=RIGHT * 0.2), run_time=0.8)
            vo.wait_until("and a second setting")
            self.play(FadeIn(l2, shift=RIGHT * 0.2), run_time=0.6)
            tags = VGroup(evidence_tag("code"), evidence_tag("measured", "docker compose config")) \
                .arrange(RIGHT, buff=0.3).move_to([0, -3.25, 0])
            self.play(FadeIn(tags), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- one new trick, then the question
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(diff), FadeOut(tags), run_time=0.5)
            trick = VGroup(serif("+ two lines in the voice client:", 22),
                           serif("send the key if set", 22),
                           mono("c2268a0 · 11-12 03:33 UTC · see E9", 20, S.GREY)).arrange(DOWN, buff=0.08)
            trick_bg = RoundedRectangle(width=trick.width + 0.4, height=trick.height + 0.3, corner_radius=0.12,
                                        stroke_color=S.GREY, stroke_width=2).set_fill(S.GREY_DARKER, 1)
            trick_bg.move_to([3.5, -1.75, 0])
            trick.move_to(trick_bg)
            lead = Line(trick_bg.get_top(), web_r.frame.get_bottom(), color=S.GREY, stroke_width=2)
            self.play(FadeIn(trick_bg), FadeIn(trick), Create(lead), run_time=0.8)
            vo.wait_until("Two lines")
            self.play(Indicate(trick[0], color=S.WHITE, scale_factor=1.06), run_time=0.6)
            vo.wait_until("Everything else")
            born = born_on("11-12 03:48 UTC", "Claude", "docker-compose.cloud.yml born").move_to([0, -3.0, 0])
            self.play(FadeIn(born), Indicate(url_r, color=PORT_C), run_time=0.8)
            vo.wait_until("So between")
            card = yellow_card(["Between those two ends,", "what got built?"], size=40, width=8)
            card.move_to(ORIGIN)
            self.play(FadeOut(VGroup(left, trick_bg, trick, lead, born)),
                      FadeIn(card, scale=0.9), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the account fills, two rows
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(card), FadeOut(cal), FadeOut(VGroup(acct, acct_t, arr_r, url_r)),
                      FadeOut(VGroup(lap_r, web_r, lap_r_t)), run_time=0.8)
            web_r = chip("web", CONT_C, size=24, fill=0.15).move_to([-5.7, 0.85, 0])
            self.play(FadeIn(web_r), run_time=0.3)
            big = DashedVMobject(RoundedRectangle(width=10.9, height=4.9, corner_radius=0.2,
                                                  stroke_color=AWS_BOX_C, stroke_width=2.5),
                                 num_dashes=110).move_to([1.1, -0.35, 0])
            big_t = sans("AWS ACCOUNT · us-east-1", 20, AWS_BOX_C).next_to(big, UP, buff=0.08).align_to(big, LEFT)
            mtr = meter("$0.00").move_to([5.2, 2.85, 0])
            self.play(Create(big), FadeIn(big_t), FadeIn(mtr), run_time=0.8)

            def place_row(items, labels, xs, y, label_y):
                out = []
                for icon, lab, x in zip(items, labels, xs):
                    icon.move_to([x, y, 0])
                    t = serif(lab, 20, S.WHITE).move_to([x, label_y, 0])
                    out.append(VGroup(icon, t))
                return out

            r1_t = serif("on the request's path", 22, PORT_C).move_to([-3.25, 1.75, 0]).align_to(big, LEFT) \
                .shift(RIGHT * 0.3)
            sign = street_sign("URL", size=20)
            r1 = place_row([sign, padlock(), receptionist(), fence(), rented_machine()],
                           ["the address", "certificate", "load balancer", "fence", "rented machine"],
                           [-3.0, -1.0, 1.05, 3.0, 5.15], 0.85, -0.07)
            r2_t = serif("behind the scenes, before and around it", 22, S.GREY).move_to([0, -0.55, 0]) \
                .align_to(big, LEFT).shift(RIGHT * 0.3)
            r2 = place_row([shelf_icon(), desk_icon(), three_hats(), locker(), diary(), detector()],
                           ["shelf", "desk", "three hats", "locker", "diary", "fire alarm"],
                           [-3.0, -1.2, 0.65, 2.45, 3.85, 5.3], -1.55, -2.35)
            path = Line([-4.8, 0.85, 0], [6.3, 0.85, 0])

            self.play(FadeIn(r1_t), run_time=0.4)
            anchors1 = ["a street sign", "A padlock", "A receptionist", "A fence", "And a tiny rented"]
            for g, a in zip(r1, anchors1):
                vo.wait_until(a)
                self.play(FadeIn(g, shift=DOWN * 0.15), run_time=0.5)
            in_arrow = Arrow(web_r.get_right(), r1[0][0].get_left(), buff=0.1, color=PORT_C, stroke_width=3,
                             max_tip_length_to_length_ratio=0.2)
            self.play(GrowArrow(in_arrow), run_time=0.4)
            pk3 = Dot(path.get_start(), radius=0.09, color=QUESTION_C).move_to(web_r)
            self.play(MoveAlongPath(pk3, Line(web_r.get_center(), r1[4][0].get_center())), run_time=1.2,
                      rate_func=linear)
            self.play(FadeOut(pk3), run_time=0.2)

            vo.wait_until("Behind the scenes")
            self.play(FadeIn(r2_t), run_time=0.4)
            anchors2 = ["a shelf", "a desk", "three hats", "a locker", "a diary", "and a fire alarm"]
            for g, a in zip(r2, anchors2):
                vo.wait_until(a)
                self.play(FadeIn(g, shift=DOWN * 0.15), run_time=0.45)

            vo.wait_until("And in the corner")
            coin_at = [r1[0][0], r1[2][0], r1[4][0], r2[0][0], r2[3][0]]
            coins = VGroup(*[gold_coin().move_to(m.get_corner(UR) + RIGHT * 0.12) for m in coin_at])
            self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.5) for c in coins], lag_ratio=0.15), run_time=0.9)
            for txt in ("$1.48", "$3.10", "$4.70", "≈ $6"):
                new = mono(txt, 28, MONEY_C).move_to(mtr.disp)
                self.play(Transform(mtr.rd, new), run_time=0.3)
            tag_n = evidence_tag("notes", "deploy/retrieve/README.md:69-72").move_to([1.1, -3.25, 0])
            self.play(FadeIn(tag_n), Flash(mtr.disp, color=MONEY_C, line_length=0.15), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
            building = VGroup(big, big_t, r1_t, r2_t, *r1, *r2, coins, in_arrow)

        # 4 ---------------------------------------------------------------- eight services
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(building), FadeOut(web_r), FadeOut(tag_n), FadeOut(mtr), run_time=0.7)
            jobs = [("ECR", "stores the box"), ("ECS", "keeps it running"), ("Fargate", "is the machine"),
                    ("Elastic Load Balancing", "answers the door"), ("a certificate", "locks it"),
                    ("IAM roles", "say who may do what"), ("Secrets Manager", "holds the key"),
                    ("CloudWatch", "keeps the diary and the alarm")]
            cards = []
            for i, (n, j) in enumerate(jobs):
                bg = RoundedRectangle(width=6.2, height=1.0, corner_radius=0.12, stroke_color=AWS_BOX_C,
                                      stroke_width=2.5).set_fill(AWS_BOX_C, 0.08)
                nm = sans(n, 26, AWS_BOX_C, weight="BOLD")
                jb = serif(j, 24, S.WHITE)
                inner = VGroup(nm, jb).arrange(DOWN, buff=0.06, aligned_edge=LEFT)
                col, row = i % 2, i // 2
                bg.move_to([-3.25 + 6.5 * col, 2.6 - 1.15 * row, 0])
                inner.move_to(bg).align_to(bg, LEFT).shift(RIGHT * 0.25)
                g = VGroup(bg, inner)
                if n == "a certificate":
                    g.add(chip("managed by Express", GUESS_C, size=20, mono_font=False, fill=0.15)
                          .move_to(bg).align_to(bg, RIGHT).shift(LEFT * 0.2))
                cards.append(g)
            anchors = ["ECR stores", "ECS keeps", "Fargate is", "Elastic Load", "A certificate", "IAM roles",
                       "Secrets Manager", "And CloudWatch"]
            for g, a in zip(cards, anchors):
                vo.wait_until(a)
                self.play(FadeIn(g, shift=UP * 0.1), run_time=0.45)
            vo.wait_until("None of them")
            foot = serif("none of them existed on your laptop", 28, S.GREY).move_to([0, -1.95, 0])
            cast = chip("ECR = shelf  ·  ECS = desk  ·  Fargate = taxi  ·  Express = the builder", AWS_BOX_C,
                        size=24, mono_font=False, fill=0.1).move_to([0, -2.8, 0])
            self.play(FadeIn(foot), run_time=0.5)
            self.play(FadeIn(cast, shift=UP * 0.1), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- one evening, then deleted
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(*cards, foot, cast)), run_time=0.6)
            rib = night_ribbon(y=-0.2, size=20)
            self.play(Create(rib[0]), FadeIn(VGroup(*rib[1:])), run_time=0.9)
            dots = VGroup(*[rib.dot(t) for t in COMMITS])
            self.play(LaggedStart(*[FadeIn(d, scale=2) for d in dots], lag_ratio=0.2), run_time=1.4)
            c8 = chip("8 commits to deploy/retrieve · all authored “Claude”", CLAUDE_C, size=22,
                      mono_font=False, fill=0.06).move_to([0, 1.0, 0])
            obj = chip("runbook written under objective 2 · owner: Conny", CONNY_C, size=22, mono_font=False,
                       fill=0.12).move_to([0, 1.9, 0])
            span = VGroup(mono("19:37", 20, S.WHITE).next_to(dots[0], UP, buff=0.1),
                          mono("03:56", 20, S.WHITE).next_to(dots[-1], UP, buff=0.1))
            self.play(FadeIn(c8), FadeIn(span), run_time=0.6)
            tm = evidence_tag("measured", "git log -- deploy/retrieve").move_to([0, -2.6, 0])
            self.play(FadeIn(obj, shift=DOWN * 0.1), FadeIn(tm), run_time=0.6)

            vo.wait_until("And all of it")
            self.play(FadeOut(VGroup(rib, dots, c8, obj, span, tm)), run_time=0.6)
            keep = VGroup(*[chip(n, AWS_BOX_C, size=24, mono_font=False, fill=0.12) for n in
                            ("ECR", "ECS", "Fargate", "Load Balancer", "certificate", "IAM roles",
                             "Secrets Manager", "CloudWatch")])
            keep = VGroup(VGroup(*keep[:4]).arrange(RIGHT, buff=0.3), VGroup(*keep[4:]).arrange(RIGHT, buff=0.3)) \
                .arrange(DOWN, buff=0.4).move_to([0, 0.2, 0])
            date = chip("11-26", ERR_C, size=24, fill=0.12).move_to([0, 2.65, 0])
            self.play(FadeIn(keep), FadeIn(date), run_time=0.7)
            vo.wait_until("because it billed")
            st = deleted_stamp(size=34).move_to(keep)
            self.play(FadeIn(st, scale=1.6), keep.animate.set_opacity(0.35), run_time=0.6)
            vo.wait_until("By the end")
            promises = VGroup(*[chip(t, S.GREY, size=22, mono_font=False, fill=0.06) for t in
                                ("what each piece is", "which ones cost money", "why we never touched Kubernetes")]
                              ).arrange(RIGHT, buff=0.3).move_to([0, -2.6, 0])
            for p in promises:
                self.play(FadeIn(p, shift=UP * 0.1), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 6 ---------------------------------------------------------------- the size riddle
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(keep, st, date, promises)), run_time=0.6)
            head = sans("A RIDDLE TO CARRY", 22, QUESTION_C).move_to([0, 2.6, 0])
            crate_ic = RoundedRectangle(width=1.4, height=1.0, corner_radius=0.06, stroke_color=LAYER_C,
                                        stroke_width=3).set_fill(LAYER_C, 0.25).move_to([0, 1.55, 0])
            crate_t = mono("same image", 20).next_to(crate_ic, RIGHT, buff=0.2)
            nums = [("about 2.1 GB", "on the machine that built it"), ("547 MB", "on the shelf"),
                    ("88 MB", "uploaded when only the model was swapped")]
            rows = VGroup(*[VGroup(mono(a, 32, LAYER_C), serif(b, 26))
                            .arrange(RIGHT, buff=0.35) for i, (a, b) in enumerate(nums)])
            rows.arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([0, -0.5, 0])
            self.play(FadeIn(head), FadeIn(crate_ic), FadeIn(crate_t), run_time=0.6)
            self.play(FadeIn(rows[0], shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("and 547")
            self.play(FadeIn(rows[1], shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("And swapping")
            self.play(FadeIn(rows[2], shift=RIGHT * 0.2), run_time=0.5)
            vo.wait_until("How can")
            q = Text("?", font=S.FONT_SANS, font_size=110, color=QUESTION_C).next_to(rows, RIGHT, buff=0.5)
            ans = chip("answered in S06", S.GREY, size=20, mono_font=False, fill=0.05).move_to([0, -2.55, 0])
            self.play(FadeIn(q, scale=1.5), FadeIn(ans), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.8))
            self.play(FadeOut(VGroup(head, crate_ic, crate_t, rows, q, ans)), run_time=0.6)
