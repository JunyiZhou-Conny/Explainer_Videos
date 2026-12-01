"""S03 · Ports are numbered doors.

1. One machine (IP = which building) with a wall of numbered door slots (1 … 65,535); a letter finds the
   building by IP, then slides to one door by port; one door, one listening process.
2. Our three doors: 8080 retrieve, 8765 web (bridge, serves the page), ghost 443 on the ORANGE side (HTTPS);
   code chips compose:104, compose:155, express-service.json:9.
3. M3: a receptionist (load balancer) at 443 forwards each letter to retrieve's 8080 (see E9).
4. Quick check: why no :443 in the cloud URL? -> the ghost ":443" slides into the URL.
5. Season 1's door picture "still true"; a second process tries 8080: "port is already allocated" (TEAM NOTES).
6. The fifth word: a connection (TCP) is a phone call between two doors; letters ride on it;
   Connection: close hangs up; a WebSocket stays open.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ADDRESSES, AWS_C_, CONTAINER_C, DOOR_C, ERR_C, LAPTOP_C, NARRATION, OK_C_, QUESTION_C,
                    answer_card, aws_area, chip, double_line, door, envelope_glyph, mark_bad, milestone, mono,
                    person_glyph, sans, see, serif, source_tag, tracker)

SAY = NARRATION["S03"]


def proc_glyph(label: str = "process", color: str = CONTAINER_C) -> VGroup:
    """A small BLUE process blob (a listener standing behind a door)."""
    r = RoundedRectangle(width=1.5, height=0.5, corner_radius=0.2, stroke_color=color, stroke_width=2.5
                         ).set_fill(color, 0.2)
    t = mono(label, 20, S.WHITE).move_to(r)
    if t.width > r.width - 0.15:
        r.stretch_to_fit_width(t.width + 0.3)
    return VGroup(r, t)


def ride(scene, mob, points, run_time=1.2, rate=smooth):
    path = VMobject().set_points_as_corners([np.array(p, dtype=float) for p in points])
    mob.move_to(points[0])
    scene.play(MoveAlongPath(mob, path), run_time=run_time, rate_func=rate)


def card(lines: list[str], color: str, head: str | None = None, size: float = 28) -> VGroup:
    rows = [sans(head, 20, color)] if head else []
    rows += [serif(t, size) for t in lines]
    inner = VGroup(*rows).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.5, height=inner.height + 0.4, corner_radius=0.12,
                          stroke_color=color, stroke_width=2).set_fill(S.BG, 0.96)
    inner.move_to(bg)
    return VGroup(bg, inner)


class NumberedDoors(VoiceScene):
    def construct(self):
        trk = tracker(["laptop door", "retrieve"]).shift(DOWN * 0.26)

        # 1 ---------------------------------------------------------------- IP = building, port = door
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(trk, shift=DOWN * 0.2), run_time=0.5)
            bld = RoundedRectangle(width=8.6, height=3.0, corner_radius=0.15, stroke_color=LAPTOP_C, stroke_width=3
                                   ).set_fill(LAPTOP_C, 0.05).move_to([0.6, 0.4, 0])
            bld_lab = sans("ONE MACHINE", 20, LAPTOP_C).next_to(bld.get_corner(UL), DR, buff=0.12)
            street = Line([-6.5, -1.55, 0], [6.5, -1.55, 0], color=LAPTOP_C, stroke_width=2)
            ip = chip("IP address = which machine", LAPTOP_C, size=22, mono_font=False, fill=0.08)
            ip.next_to(street, DOWN, buff=0.15).to_edge(LEFT, buff=0.6)
            self.play(Create(bld), FadeIn(bld_lab), Create(street), run_time=0.8)
            vo.wait_until("An IP address")
            self.play(FadeIn(ip, shift=UP * 0.1), run_time=0.5)
            letter = envelope_glyph(width=0.45).move_to([-6.2, -1.3, 0]).set_z_index(5)
            self.play(FadeIn(letter), run_time=0.2)
            ride(self, letter, [[-6.2, -1.3, 0], [bld.get_left()[0] + 0.3, -1.3, 0]], run_time=1.0)
            self.play(Indicate(bld, color=S.WHITE, scale_factor=1.02), run_time=0.5)
            vo.wait_until("A port picks")
            nums = ["1", "2", "3", "…", "443", "…", "8080", "8765", "…", "65535"]
            slots = VGroup()
            for n in nums:
                if n == "…":
                    slots.add(mono("…", 26, LAPTOP_C))
                else:
                    d = door(n, height=0.55, color=LAPTOP_C)
                    d.rect.set_fill(LAPTOP_C, 0.05)
                    slots.add(d)
            slots.arrange(RIGHT, buff=0.32, aligned_edge=UP).move_to(bld.get_bottom() + UP * 0.6)
            for s_ in slots:
                if isinstance(s_, Text):
                    s_.align_to(slots[0].rect if hasattr(slots[0], "rect") else slots[0], DOWN)
            self.play(LaggedStart(*[FadeIn(s_, shift=UP * 0.1) for s_ in slots], lag_ratio=0.08), run_time=1.2)
            target = slots[6]
            ride(self, letter, [letter.get_center(), [target.rect.get_center()[0], -1.3, 0],
                                target.rect.get_bottom() + DOWN * 0.05], run_time=1.1)
            self.play(target.rect.animate.set_stroke(DOOR_C).set_fill(DOOR_C, 0.4), target.num.animate.set_color(DOOR_C),
                      FadeOut(letter, scale=0.5), run_time=0.5)
            pchip = chip("port = which door", DOOR_C, size=22, mono_font=False, fill=0.1).next_to(ip, RIGHT, buff=0.3)
            self.play(FadeIn(pchip, shift=UP * 0.1), run_time=0.4)
            vo.wait_until("There are about")
            cap = serif("doors 1 … 65,535", 26, S.GREY).next_to(bld.get_corner(UR), DL, buff=0.15)
            self.play(FadeIn(cap), run_time=0.5)
            vo.wait_until("and behind each")
            lis = proc_glyph("one listener").next_to(target.rect, UP, buff=0.2)
            self.play(FadeIn(lis, shift=DOWN * 0.15), run_time=0.6)
            gl = chip("port: a numbered door; one door, one listening process", LAPTOP_C, size=22, mono_font=False,
                      fill=0.06).move_to([0, -2.95, 0])
            self.play(FadeIn(gl, shift=UP * 0.1), run_time=0.5)
            self.wait(vo.remaining())

        # 2 ---------------------------------------------------------------- our three doors
        lap = RoundedRectangle(width=8.0, height=3.4, corner_radius=0.15, stroke_color=LAPTOP_C, stroke_width=2.5
                               ).move_to([-2.4, 0.9, 0])
        lap_lab = sans("YOUR MAC", 20, LAPTOP_C).next_to(lap.get_corner(UL), DR, buff=0.12)
        aws = aws_area(width=4.0, height=4.6).move_to([4.45, 0.3, 0])

        def holder(name, subs, num, x):
            box = RoundedRectangle(width=3.0, height=1.35, corner_radius=0.12, stroke_color=CONTAINER_C,
                                   stroke_width=2.5).set_fill(CONTAINER_C, 0.06)
            t = VGroup(mono(name, 26), *[serif(sb, 20, S.GREY) for sb in subs]).arrange(DOWN, buff=0.06)
            t.move_to(box)
            d = door(num, height=0.6).next_to(box, RIGHT, buff=0)
            g = VGroup(box, t, d)
            g.shift(np.array([x - box.get_center()[0], 0.75 - box.get_center()[1], 0]))
            g.box, g.door = box, d
            return g

        r_h = holder("retrieve", ["the lookup service"], "8080", -4.65)
        w_h = holder("web", ["the bridge", "serves the page"], "8765", -1.0)
        g443 = door("443", height=0.6, ghost=True, color=AWS_C_).move_to([3.0, 0.6, 0])
        https = chip("HTTPS", AWS_C_, size=20, fill=0.1).next_to(g443, UP, buff=0.15)
        codes = VGroup(
            VGroup(mono("docker-compose.yml:104", 20, S.GREY), mono('- "127.0.0.1:8080:8080"', 20, DOOR_C)),
            VGroup(mono("docker-compose.yml:155", 20, S.GREY), mono('- "127.0.0.1:8765:8765"', 20, DOOR_C)),
            VGroup(mono("deploy/retrieve/express-service.json:9", 20, S.GREY), mono('"containerPort": 8080', 20, DOOR_C)),
        )
        for c in codes:
            c.arrange(RIGHT, buff=0.3)
        codes.arrange(DOWN, buff=0.12, aligned_edge=LEFT).move_to([0, -2.6, 0])

        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(VGroup(bld, bld_lab, street, ip, pchip, slots, cap, lis, gl)), run_time=0.6)
            self.play(Create(lap), FadeIn(lap_lab), FadeIn(aws), run_time=0.8)
            vo.wait_until("Eighty-eighty is retrieve")
            self.play(FadeIn(r_h, shift=UP * 0.1), FadeIn(codes[0], shift=UP * 0.1), run_time=0.7)
            self.play(Flash(r_h.door.rect, color=DOOR_C, flash_radius=0.4), run_time=0.4)
            vo.wait_until("Eighty-seven sixty-five")
            self.play(FadeIn(w_h, shift=UP * 0.1), FadeIn(codes[1], shift=UP * 0.1), run_time=0.7)
            self.play(Flash(w_h.door.rect, color=DOOR_C, flash_radius=0.4), run_time=0.4)
            vo.wait_until("And four forty-three")
            self.play(FadeIn(g443, scale=1.3), FadeIn(https), FadeIn(codes[2], shift=UP * 0.1), run_time=0.7)
            self.wait(vo.remaining())

        # 3 ---------------------------------------------------------------- the receptionist at 443
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(codes), FadeOut(w_h), run_time=0.5)
            task = DashedVMobject(RoundedRectangle(width=2.6, height=1.5, corner_radius=0.12, stroke_color=AWS_C_,
                                                   stroke_width=2), num_dashes=36).move_to([4.75, -1.0, 0])
            task_lab = sans("FARGATE TASK", 20, AWS_C_).next_to(task.get_top(), DOWN, buff=0.08)
            rbox = VGroup(mono("retrieve", 24, CONTAINER_C)).move_to(task).shift(DOWN * 0.15 + RIGHT * 0.25)
            fd = door("8080", height=0.5).next_to(task, LEFT, buff=0).shift(DOWN * 0.1)
            self.play(FadeIn(task), FadeIn(task_lab), FadeIn(rbox), FadeIn(fd), run_time=0.7)
            vo.wait_until("none of our code")
            nobody = mark_bad(0.22).next_to(g443, RIGHT, buff=0.15)
            self.play(FadeIn(nobody, scale=1.4), run_time=0.4)
            vo.wait_until("A receptionist did")
            rec = person_glyph(AWS_C_, 1.0).next_to(g443, RIGHT, buff=0.2)
            rec_lab = sans("load balancer", 20, AWS_C_).next_to(rec, RIGHT, buff=0.12)
            self.play(FadeOut(nobody), FadeIn(rec, shift=LEFT * 0.1), FadeIn(rec_lab), run_time=0.6)
            vo.wait_until("It took each letter")
            env = envelope_glyph(width=0.4).set_z_index(5)
            ride(self, env, [lap.get_right() + UP * 0.3, [g443.rect.get_left()[0] - 0.05, 0.9, 0], g443.rect.get_center()],
                 run_time=1.0)
            fwd = Arrow(rec.get_bottom(), fd.rect.get_top(), buff=0.1, color=AWS_C_, stroke_width=3)
            self.play(GrowArrow(fwd), run_time=0.5)
            ride(self, env, [env.get_center(), rec.get_bottom(), fd.rect.get_center()], run_time=1.0)
            self.play(Flash(fd.rect, color=DOOR_C, flash_radius=0.35), FadeOut(env, scale=0.5), run_time=0.5)
            vo.wait_until("Episode nine")
            e9 = see("E9", "the load balancer", size=20).next_to(aws.frame, DOWN, buff=0.15)
            self.play(FadeIn(e9), run_time=0.4)
            self.wait(vo.remaining())

        # 4 ---------------------------------------------------------------- quick check: no :443 in the URL
        with self.voiceover(SAY[3]) as vo:
            self.play(FadeOut(VGroup(lap, lap_lab, r_h, aws, g443, https, task, task_lab, rbox, fd, rec, rec_lab,
                                     fwd, e9)), run_time=0.6)
            q = card(["Why did the cloud address have no 443 in it?"], QUESTION_C, head="QUICK CHECK")
            q.move_to([0, 1.7, 0])
            url_a = mono("https://<SERVICE_URL>", 30, DOOR_C)
            url_b = mono("/retrieve", 30, DOOR_C)
            url = VGroup(url_a, url_b).arrange(RIGHT, buff=0.02).move_to([0, 0.0, 0])
            self.play(FadeIn(q, shift=DOWN * 0.1), FadeIn(url), run_time=0.7)
            vo.wait_until("Because")
            url2 = Text("https://<SERVICE_URL>:443/retrieve", font="DejaVu Sans Mono", font_size=30, color=DOOR_C,
                        t2c={":443": S.GREY}).move_to(url)
            self.play(TransformMatchingShapes(url, url2), run_time=0.9)
            port = url2
            ans = answer_card("443 is HTTPS's default door; curl and browsers fill it in.", width=10.5, size=28)
            ans.move_to([0, -1.6, 0])
            self.play(FadeIn(ans, shift=UP * 0.15), Indicate(url2, color=AWS_C_, scale_factor=1.05), run_time=0.8)
            self.wait(vo.remaining())

        # 5 ---------------------------------------------------------------- still true; one door, one listener
        with self.voiceover(SAY[4]) as vo:
            self.play(FadeOut(VGroup(q, url2, ans)), run_time=0.5)
            mini_doors = VGroup(*[door(n, height=0.45, color=LAPTOP_C) for n in ("22", "80", "8080")]).arrange(RIGHT, buff=0.3)
            s1 = VGroup(sans("SEASON 1 · E0 S09", 20, LAPTOP_C), serif("a port is a numbered door", 24), mini_doors
                        ).arrange(DOWN, buff=0.15)
            s1_bg = RoundedRectangle(width=s1.width + 0.5, height=s1.height + 0.4, corner_radius=0.12,
                                     stroke_color=LAPTOP_C, stroke_width=2)
            s1_bg.move_to(s1)
            s1_card = VGroup(s1_bg, s1).move_to([-4.0, 1.6, 0])
            still = chip("still true", OK_C_, size=22, mono_font=False, fill=0.15).rotate(0.08)
            still.next_to(s1_bg, RIGHT, buff=0.2).align_to(s1_bg, UP)
            self.play(FadeIn(s1_card), run_time=0.6)
            vo.wait_until("and that is still true")
            self.play(FadeIn(still, scale=1.5), run_time=0.5)
            vo.wait_until("Start a second program")
            d = door("8080", height=0.9).move_to([2.2, 1.0, 0])
            holder_p = proc_glyph("retrieve").next_to(d, LEFT, buff=0.2).shift(UP * 0.12)
            second = proc_glyph("second program", ERR_C).move_to([5.3, 2.1, 0])
            self.play(FadeIn(d), FadeIn(holder_p), run_time=0.5)
            self.play(FadeIn(second, shift=LEFT * 0.2), run_time=0.4)
            self.play(second.animate.next_to(d, RIGHT, buff=0.1), run_time=0.7)
            self.play(second.animate.shift(RIGHT * 0.9 + DOWN * 0.3), Wiggle(d), run_time=0.6)
            vo.wait_until("and Docker says")
            err = VGroup(mono("Bind for 127.0.0.1:8080 failed:", 22, ERR_C), mono("port is already allocated", 22, ERR_C)
                         ).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            err_bg = RoundedRectangle(width=err.width + 0.4, height=err.height + 0.3, corner_radius=0.1,
                                      stroke_color=ERR_C, stroke_width=1.5).set_fill(S.GREY_DARKER, 0.95)
            err_bg.move_to(err)
            err_g = VGroup(err_bg, err).move_to([0, -1.2, 0])
            self.play(FadeIn(err_g, shift=UP * 0.1), run_time=0.6)
            fix = VGroup(source_tag("notes", "fix: find the holder"), mono("lsof -nP -iTCP:8080 -sTCP:LISTEN", 22, S.WHITE)
                         ).arrange(RIGHT, buff=0.3).next_to(err_g, DOWN, buff=0.3)
            if fix.width > 12.6:
                fix.scale_to_fit_width(12.6)
            self.play(FadeIn(fix), run_time=0.5)
            vo.wait_until("One door, one listener")
            motto = serif("one door, one listener", 30, DOOR_C).move_to([2.2, 2.3, 0])
            self.play(FadeIn(motto, shift=DOWN * 0.1), Indicate(holder_p, color=CONTAINER_C), run_time=0.7)
            self.wait(vo.remaining())

        # 6 ---------------------------------------------------------------- the fifth word: connection
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(VGroup(s1_card, still, d, holder_p, second, err_g, fix, motto)), run_time=0.6)
            left = VGroup(sans("terminal", 22, LAPTOP_C), door("·", height=0.9)).arrange(DOWN, buff=0.12)
            left[1].num.set_opacity(0)
            right = VGroup(sans("retrieve", 22, CONTAINER_C), door("8080", height=0.9)).arrange(DOWN, buff=0.12)
            left.move_to([-4.5, 0.9, 0])
            right.move_to([4.5, 0.9, 0])
            ld, rd = left[1].rect, right[1].rect
            right.shift(UP * (ld.get_center()[1] - rd.get_center()[1]))
            self.play(FadeIn(left), FadeIn(right), run_time=0.6)
            vo.wait_until("the two sides open")
            call = Line(ld.get_right(), rd.get_left(), color=DOOR_C, stroke_width=4)
            call_lab = mono("connection (TCP)", 24, DOOR_C).next_to(call, UP, buff=0.15)
            self.play(Create(call), run_time=1.0)
            self.play(FadeIn(call_lab), run_time=0.4)
            vo.wait_until("a phone call")
            gl2 = chip("connection: a phone call between two doors", LAPTOP_C, size=22, mono_font=False,
                       fill=0.06).move_to([0, -0.4, 0])
            self.play(FadeIn(gl2, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("HTTP letters travel")
            e1 = envelope_glyph(width=0.4).set_z_index(5)
            ride(self, e1, [ld.get_right(), rd.get_left()], run_time=0.9)
            self.play(FadeOut(e1, scale=0.5), run_time=0.2)
            e2 = envelope_glyph(width=0.4).set_z_index(5)
            ride(self, e2, [rd.get_left(), ld.get_right()], run_time=0.9)
            self.play(FadeOut(e2, scale=0.5), run_time=0.2)
            vo.wait_until("A request can ask")
            pv1 = chip("Connection: close  → S05", LAPTOP_C, size=22, fill=0.06).move_to([-3.0, -2.75, 0])
            self.play(FadeIn(pv1), run_time=0.4)
            self.play(ShowPassingFlash(call.copy().set_stroke(S.WHITE, 6), time_width=0.5), run_time=0.6)
            self.play(call.animate.set_stroke(opacity=0.15), FadeOut(call_lab), run_time=0.6)
            vo.wait_until("and a WebSocket")
            held = double_line(ld.get_right() + DOWN * 1.8, rd.get_left() + DOWN * 1.8)
            hl = VGroup(sans("WebSocket", 22, DOOR_C), serif("a call that stays open", 22, S.GREY)
                        ).arrange(RIGHT, buff=0.25).next_to(held, DOWN, buff=0.2)
            pv2 = chip("WebSocket  → S08", LAPTOP_C, size=22, fill=0.06).move_to([3.0, -2.75, 0])
            held_g = VGroup(held, hl)
            self.play(FadeOut(gl2), FadeIn(pv2), run_time=0.4)
            self.play(Create(held), FadeIn(hl), run_time=0.9)
            for k in range(3):
                e = envelope_glyph(width=0.3).set_z_index(5)
                a, b = (held.get_left(), held.get_right()) if k % 2 == 0 else (held.get_right(), held.get_left())
                ride(self, e, [a, b], run_time=0.6, rate=linear)
                self.remove(e)
            self.wait(vo.remaining())
        self.play(FadeOut(VGroup(left, right, call, pv1, pv2, held_g, trk)), run_time=0.8)
