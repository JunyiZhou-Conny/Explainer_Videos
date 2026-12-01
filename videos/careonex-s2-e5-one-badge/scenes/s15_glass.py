"""S15 · What you can and can't see (GlassWall).

0. IAM fences by name (`ac215-*`); "list everything" actions take `Resource: "*"`. The table builds in front of the
   glass: left "you can list (names)" with each row's `"*"` line in the permission set (:362, :292, :278, :241,
   :301), each landing as a blurred production name passes THROUGH the glass; right "you cannot read (contents)":
   generic production labels, each with a padlock, a request bouncing off the glass (TEAM_SETUP.md:474-476).
1. Inverse surprise: `ListSecrets` and `sns:ListTopics` withheld, the glass frosts (as-built/README.md:62-63).
2. The bill row: two budgets ✓ · Cost Explorer ✗ · the $200 budget probably ✗ (INFERRED, capture A3).
3. The secret locker: describe-secret -> a WHITE metadata card (no value); get-secret-value: the padlock would open
   (CourseSecrets, :372-375) but a hand stops it; three RED ghosts; the runbook's $(…) form prints nothing
   (deploy/retrieve/README.md:409-413).
4. Quick check q6.
5. `ac215-program-kb-<TEAM_ACCOUNT_ID>` with the placeholder blurred: S3 names are global (AGENTS.md:26-30).
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (ACCOUNT, AWS_C, ERR_C, GLASS_C, GUESS_C, MONEY_C, NARRATION, OK_C, PREFIX_C, QUESTION_C,
                    ROUTE_C, SECRET_NAME, SAFE_SECRET, STORE_C, answer_card, blurred_stub, chip, envelope,
                    evidence_tag, inferred, mark_bad, mark_ok, mono, padlock, quick_check, sans, serif, terminal)

SAY = NARRATION["S15"]

ROWS_Y = [1.75 - 0.68 * i for i in range(5)]
LX, RX = -6.3, 0.55       # left edges of the two table columns


def dots(n: int = 6, color: str = ERR_C) -> VGroup:
    return VGroup(*[Dot(radius=0.06, color=color) for _ in range(n)]).arrange(RIGHT, buff=0.08)


def stop_hand(color: str = ERR_C) -> VGroup:
    """A raised palm: four fingers, a thumb and a palm, in RED outline."""
    palm = RoundedRectangle(width=0.7, height=0.62, corner_radius=0.16, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.15)
    fingers = VGroup(*[RoundedRectangle(width=0.15, height=h, corner_radius=0.07, stroke_color=color,
                                        stroke_width=3).set_fill(color, 0.15)
                       for h in (0.42, 0.5, 0.48, 0.38)]).arrange(RIGHT, buff=0.03, aligned_edge=DOWN)
    fingers.next_to(palm, UP, buff=-0.06)
    thumb = RoundedRectangle(width=0.15, height=0.4, corner_radius=0.07, stroke_color=color,
                             stroke_width=3).set_fill(color, 0.15).rotate(0.6)
    thumb.next_to(palm, LEFT, buff=-0.1).shift(UP * 0.05)
    return VGroup(fingers, thumb, palm)


class GlassWall(VoiceScene):
    def construct(self):
        glass = Rectangle(width=0.18, height=5.0, stroke_color=GLASS_C, stroke_width=1.5,
                          stroke_opacity=0.6).set_fill(GLASS_C, 0.16).move_to([0, 0.15, 0])
        glass_l = sans("the glass wall", 20, S.GREY).next_to(glass, DOWN, buff=0.1)

        # 0 ---------------------------------------------------------------- names, never contents
        with self.voiceover(SAY[0]) as vo:
            hook = sans("the hook's second line", 22, QUESTION_C).move_to([0, 3.25, 0])
            self.play(FadeIn(hook), FadeIn(glass), FadeIn(glass_l), run_time=0.6)
            vo.wait_until("IAM can only fence")
            fence = VGroup(sans("fenced by name:", 20, S.WHITE), mono('"Resource": "…:ac215-*"', 20, STORE_C))
            fence.arrange(RIGHT, buff=0.2)
            star = VGroup(sans("list-all actions:", 20, S.WHITE), mono('"Resource": "*"', 20, PREFIX_C))
            star.arrange(RIGHT, buff=0.2)
            rules = VGroup(fence, star).arrange(RIGHT, buff=0.6).move_to([0, 3.25, 0])
            self.play(FadeOut(hook), FadeIn(fence), run_time=0.5)
            vo.wait_until("and some list everything actions")
            self.play(FadeIn(star, shift=LEFT * 0.1), run_time=0.5)
            lh = sans("YOU CAN LIST (names)", 22, OK_C).move_to([0, 2.55, 0]).align_to([LX, 0, 0], LEFT)
            rh = sans("YOU CANNOT READ (contents)", 22, ERR_C).move_to([0, 2.55, 0]).align_to([RX, 0, 0], LEFT)
            self.play(FadeIn(lh), FadeIn(rh), run_time=0.4)
            vo.wait_until("Listing log groups")
            names = [("log groups", ":362"), ("load balancers", ":292"), ("ECS services and clusters", ":278"),
                     ("ECR repository names", ":241"), ("metric values", ":301")]
            anchors = ["Listing log groups", "load balancers", "ECS services", "image shelves", "and metrics"]
            lrows = VGroup()
            for (n, line), y, an in zip(names, ROWS_Y, anchors):
                if an != "Listing log groups":
                    vo.wait_until(an)
                lab = serif(n, 22).move_to([0, y, 0]).align_to([LX, 0, 0], LEFT)
                cite = chip(f'"*" {line}', PREFIX_C, size=20, fill=0.08).move_to([-1.05, y, 0])
                stub = blurred_stub(size=20, width=1.9).move_to([3.4, y, 0])
                self.play(FadeIn(stub), run_time=0.15)
                self.play(stub.animate.move_to([-2.5, y, 0]).set_opacity(0.0), FadeIn(lab, shift=LEFT * 0.2),
                          FadeIn(cite), run_time=0.45)
                self.remove(stub)
                lrows.add(VGroup(lab, cite))
            vo.wait_until("works across the whole account")
            acc = sans("across the whole account", 20, PREFIX_C).move_to([-3.4, ROWS_Y[-1] - 0.6, 0])
            self.play(FadeIn(acc), run_time=0.4)
            vo.wait_until("So through the glass")
            self.play(Indicate(lrows, color=OK_C, scale_factor=1.03), run_time=0.7)
            vo.wait_until("but never their contents")
            contents = ["production log lines", "a production secret", "a production bucket", "a production database",
                        "the production stack"]
            c_anchors = ["its log lines", "its secret", "its bucket", "or its database", None]
            rrows = VGroup()
            for k, (txt, y) in enumerate(zip(contents, ROWS_Y)):
                if c_anchors[k]:
                    vo.wait_until(c_anchors[k])
                lock = padlock(S.WHITE, 0.3).move_to([RX + 0.2, y, 0])
                lab = serif(txt, 22, S.WHITE).set_opacity(0.75).next_to(lock, RIGHT, buff=0.25)
                env = envelope(0.36).move_to([-0.6, y, 0])
                x = mark_bad(0.22).move_to([0, y, 0])
                self.play(FadeIn(lab), FadeIn(lock), FadeIn(env), run_time=0.2)
                self.play(env.animate.move_to([-0.25, y, 0]), run_time=0.2)
                self.play(env.animate.move_to([-0.7, y, 0]).set_opacity(0), FadeIn(x), run_time=0.25)
                self.remove(env)
                rrows.add(VGroup(lock, lab, x))
            src = evidence_tag("code", "permission set :241-362 · TEAM_SETUP.md:474-476").move_to([0, -2.85, 0])
            self.play(FadeIn(src), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(VGroup(rules, lrows, rrows, acc, src, lh, rh)), run_time=0.6)

        # 1 ---------------------------------------------------------------- two lists withheld
        with self.voiceover(SAY[1]) as vo:
            sub = serif("two lists withheld on purpose", 24, ERR_C).move_to([0, 3.25, 0])
            self.play(FadeIn(sub), run_time=0.4)
            withheld = [("secretsmanager:ListSecrets", "all secrets"), ("sns:ListTopics", "all alert topics")]
            wrows = VGroup()
            frost = VGroup()
            for k, ((act, what), an) in enumerate(zip(withheld, ["all secrets", "and all alert topics"])):
                vo.wait_until(an)
                y = 1.6 - 0.9 * k
                a = mono(act, 22, S.WHITE).move_to([0, y, 0]).align_to([LX, 0, 0], LEFT)
                w = serif(what, 22, S.GREY).next_to(a, DOWN, buff=0.06).align_to(a, LEFT)
                env = envelope(0.36).move_to([-0.7, y, 0])
                f = Rectangle(width=0.5, height=0.7, stroke_width=0).set_fill(S.WHITE, 0.55).move_to([0, y - 0.1, 0])
                x = mark_bad(0.3).move_to([-1.2, y - 0.1, 0])
                self.play(FadeIn(a), FadeIn(w), FadeIn(env), run_time=0.3)
                self.play(env.animate.move_to([-0.3, y, 0]), FadeIn(f), run_time=0.3)
                self.play(env.animate.set_opacity(0), FadeIn(x, scale=1.3), run_time=0.3)
                self.remove(env)
                frost.add(f)
                wrows.add(VGroup(a, w, x))
                rh_txt = blurred_stub(size=20, width=2.2).move_to([2.2, y - 0.1, 0]).set_opacity(0.25)
                wrows.add(rh_txt)
            vo.wait_until("Their names alone")
            q = serif("their names alone\nwould leak production", 24, S.WHITE).move_to([3.4, 0.9, 0])
            q2 = evidence_tag("code", "as-built/README.md:62-63").next_to(q, DOWN, buff=0.15)
            self.play(FadeIn(q, shift=UP * 0.1), FadeIn(q2), run_time=0.5)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 2 ---------------------------------------------------------------- the bill row
        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(VGroup(q, q2, glass, glass_l, frost)), run_time=0.4)
            money = sans("MONEY", 22, MONEY_C).move_to([0, -1.05, 0]).align_to([LX, 0, 0], LEFT)
            b1 = VGroup(chip("your two budgets", MONEY_C, size=20, mono_font=False, fill=0.1), mark_ok(0.3))
            b2 = VGroup(chip("Cost Explorer", S.GREY, size=20, mono_font=False, fill=0.05), mark_bad(0.24))
            b3 = VGroup(chip("the $200 budget", S.GREY, size=20, mono_font=False, fill=0.05), mark_bad(0.24),
                        inferred("probably"))
            for b in (b1, b2, b3):
                b.arrange(RIGHT, buff=0.15)
            brow = VGroup(b1, b2, b3).arrange(RIGHT, buff=0.45).move_to([0, -1.75, 0])
            self.play(FadeIn(money), run_time=0.3)
            vo.wait_until("Your view of money ends")
            self.play(FadeIn(b1, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("Cost Explorer is closed")
            self.play(FadeIn(b2, shift=UP * 0.1), run_time=0.5)
            vo.wait_until("and the account's overall budget")
            self.play(FadeIn(b3, shift=UP * 0.1), run_time=0.5)
            bsrc = evidence_tag("notes", "TEAM_SETUP.md:653-655 · capture A3 pending").move_to([0, -2.75, 0])
            self.play(FadeIn(bsrc), run_time=0.3)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(VGroup(sub, wrows, money, brow, bsrc)), run_time=0.6)

        # 3 ---------------------------------------------------------------- the secret locker
        with self.voiceover(SAY[3]) as vo:
            ttl = sans("THE STRONGEST DOOR YOUR BADGE OPENS", 22, AWS_C).move_to([0, 3.3, 0])
            self.play(FadeIn(ttl), run_time=0.4)
            vo.wait_until("Describe secret")
            term = terminal(["$ aws secretsmanager describe-secret \\",
                             f"    --secret-id {SECRET_NAME} \\",
                             "    --query '{name:Name,created:CreatedDate}'"], title="terminal", size=20)
            term.remove(term[2])
            term.move_to([0, 2.1, 0]).align_to([-6.3, 0, 0], LEFT)
            self.play(FadeIn(term, shift=UP * 0.1), run_time=0.6)
            vo.wait_until("returns a name and a date")
            meta_rows = VGroup(sans("name", 20, S.GREY), mono(SECRET_NAME, 20, S.WHITE),
                               sans("created", 20, S.GREY), mono("<date>", 20, S.WHITE),
                               sans("no value", 22, OK_C)).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
            meta_bg = RoundedRectangle(width=meta_rows.width + 0.4, height=meta_rows.height + 0.5,
                                       corner_radius=0.12, stroke_color=S.WHITE, stroke_width=2.5).set_fill(S.BG, 0.9)
            meta_rows.move_to(meta_bg)
            meta = VGroup(meta_bg, meta_rows).move_to([4.4, 2.0, 0])
            arr = Arrow(term.get_right(), meta.get_left(), buff=0.1, color=ROUTE_C, stroke_width=3)
            self.play(GrowArrow(arr), FadeIn(meta, shift=LEFT * 0.1), run_time=0.6)
            vo.wait_until("Get secret value would open")
            gsv = mono("$ aws secretsmanager get-secret-value …", 20, S.WHITE).move_to([0, 0.35, 0])
            gsv.align_to([-6.3, 0, 0], LEFT)
            lock = padlock(S.WHITE, 0.7).move_to([1.0, 0.35, 0])
            self.play(FadeIn(gsv), FadeIn(lock), run_time=0.5)
            vo.wait_until("because the rulebook allows it")
            rule = VGroup(mono("CourseSecrets", 20, S.WHITE), mono("secretsmanager:*", 20, STORE_C),
                          mono("on secret:ac215/*", 20, STORE_C))
            rule.arrange(DOWN, buff=0.06, aligned_edge=LEFT).next_to(lock, RIGHT, buff=0.4)
            opened = padlock(S.WHITE, 0.7, open_=True).move_to(lock)
            self.play(FadeIn(rule), Transform(lock, opened), run_time=0.6)
            vo.wait_until("The team rule is never")
            hand = stop_hand().move_to([-3.0, -0.95, 0])
            self.play(FadeIn(hand, scale=1.3), run_time=0.5)
            ghosts = VGroup()
            for k, (g, an) in enumerate(zip(["terminal", "history", "screen recording"],
                                            ["because it would land", "its history", "and any screen recording"])):
                vo.wait_until(an)
                box = RoundedRectangle(width=2.5, height=0.75, corner_radius=0.1, stroke_color=ERR_C, stroke_width=2)
                box = DashedVMobject(box, num_dashes=30)
                lab = sans(g, 20, ERR_C).next_to(box.get_top(), DOWN, buff=0.08)
                d = dots().next_to(lab, DOWN, buff=0.1)
                gg = VGroup(box, lab, d).move_to([-0.9 + 2.65 * k, -1.0, 0]).set_opacity(0.6)
                ghosts.add(gg)
                self.play(FadeIn(gg, shift=RIGHT * 0.1), run_time=0.4)
            vo.wait_until("The runbook captures it")
            safe = mono(SAFE_SECRET, 20, S.WHITE)
            safe_bg = RoundedRectangle(width=safe.width + 0.4, height=safe.height + 0.3, corner_radius=0.1,
                                       stroke_color=OK_C, stroke_width=2).set_fill(S.BG, 0.9)
            safe.move_to(safe_bg)
            sg = VGroup(safe_bg, safe).move_to([-0.3, -2.45, 0])
            self.play(FadeIn(sg, shift=UP * 0.1), run_time=0.5)
            val = dots(4, OK_C).move_to(sg.get_top() + UP * 0.35 + RIGHT * 1.5)
            var = safe[6:22]     # CAREONEX_API_KEY
            self.play(FadeIn(val), run_time=0.2)
            self.play(val.animate.move_to(var.get_center()).scale(0.5).set_opacity(0), var.animate.set_color(OK_C),
                      run_time=0.8)
            vo.wait_until("so nothing is printed")
            pn = chip("prints nothing", OK_C, size=20, mono_font=False, fill=0.15).next_to(sg, DOWN, buff=0.12)
            ssrc = evidence_tag("notes", "deploy/retrieve/README.md:409-413")
            VGroup(pn, ssrc).arrange(RIGHT, buff=0.3).next_to(sg, DOWN, buff=0.12)
            self.play(FadeIn(pn), FadeIn(ssrc), run_time=0.4)
            self.wait(max(0.1, vo.remaining() - 0.7))
            self.play(FadeOut(VGroup(ttl, term, arr, meta, gsv, lock, rule, hand, ghosts, sg, val, pn, ssrc)),
                      run_time=0.6)

        # 4 ---------------------------------------------------------------- quick check q6
        with self.voiceover(SAY[4]) as vo:
            qc = quick_check("Your badge may read ac215/* secret values.\nWhy don't we?", width=8.5)
            qc.move_to([0, 1.8, 0])
            self.play(FadeIn(qc, scale=0.95), run_time=0.5)
            vo.wait_until("Because the value")
            ans = answer_card("It would print.\nCapture it in $(…) or don't run it.", width=8.5, size=28)
            ans.move_to([0, -0.6, 0])
            self.play(FadeIn(ans, shift=UP * 0.1), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.6))
            self.play(FadeOut(VGroup(qc, ans)), run_time=0.5)

        # 5 ---------------------------------------------------------------- a bucket name is an account id in disguise
        with self.voiceover(SAY[5]) as vo:
            name = mono(f"ac215-program-kb-{ACCOUNT}", 34, S.WHITE).move_to([0, 1.2, 0])
            self.play(FadeIn(name), run_time=0.6)
            vo.wait_until("S3 names are global")
            globe = VGroup(Circle(radius=1.0, stroke_color=STORE_C, stroke_width=2.5),
                           Ellipse(width=0.9, height=2.0, stroke_color=STORE_C, stroke_width=1.5),
                           Line([-1.0, 0, 0], [1.0, 0, 0], color=STORE_C, stroke_width=1.5))
            globe.move_to([-3.6, -1.5, 0])
            gl = serif("one name space, worldwide:\nno two buckets share a name", 22, S.GREY)
            gl.next_to(globe, RIGHT, buff=0.4)
            self.play(Create(globe), FadeIn(gl), run_time=0.8)
            vo.wait_until("so ours carries the account number")
            tail = name[len("ac215-program-kb-"):]
            ul = Underline(tail, color=PREFIX_C, stroke_width=4)
            self.play(Create(ul), run_time=0.5)
            vo.wait_until("and that number is the one thing")
            blur = VGroup(*[RoundedRectangle(width=tail.width * f + 0.2, height=tail.height + 0.25, corner_radius=0.1,
                                             stroke_width=0).set_fill(S.GREY, o).move_to(tail)
                            for f, o in ((1.0, 0.85), (0.85, 0.35), (0.6, 0.3))])
            self.play(FadeIn(blur), run_time=0.7)
            vo.wait_until("A bucket name is an account number")
            cap = serif("a bucket name is an account id in disguise", 32, QUESTION_C).move_to([0, 2.6, 0])
            asrc = evidence_tag("notes", "AGENTS.md:26-30").move_to([0, -3.1, 0])
            self.play(FadeIn(cap, shift=DOWN * 0.1), FadeIn(asrc), run_time=0.6)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.8)
