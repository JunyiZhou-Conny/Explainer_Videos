"""S15 · The Kubernetes we didn't use.

1. "the road not taken". A scan over the repository and the team badge: 0 files mention Kubernetes, 0 `eks:`
   permissions (MEASURED).
2. Left, GREY dashed: L22's cluster (control plane run by Google, two worker nodes with pods, a Deployment, an
   Ingress, the manifest). Right: our ECS picture (desk, JSON, service card, one Fargate task, ALB). Both share the
   loop "keep what I declared running"; Kubernetes grows many knobs. Course-version chip AC215 L22 · 03:05.
3–4. V-T `RosettaStone`: the pictures shrink to icons at the top; the tablet engraves eight rows, each flashing the
   matching parts of both pictures. PURPLE INFERRED: the mapping is our reading.
5. The last two rows (Node ↔ hidden by Fargate · control plane fee ↔ no cluster fee) and the shared idea
   "desired state, kept by a loop".
6. Ponder P6 (M5: web, retrieve and the voice agent, deploy-on-merge).
7. Answer card in two columns, EKS fee PURPLE (AWS list price, not in the repo), closing strip.
"""

from manim import *

from explainer import style as S
from explainer.scene import VoiceScene

from common import (AWS_C, CONT_C, EKS_FEE, ERR_C, GUESS_C, K8S_C, MONEY_C, NARRATION, OK_C, QUESTION_C, ROSETTA,
                    answer_card, aws_box, chip, doc_glyph, evidence_tag, free_tag, inferred, mono,
                    pause_and_ponder, road_label, sans, serif, svc)

SAY = NARRATION["S15"]


# ------------------------------------------------------------------ helpers (this scene only)
def dashed_rect(w: float, h: float, color: str = K8S_C, n: int = 40, sw: float = 2.5) -> VMobject:
    return DashedVMobject(RoundedRectangle(width=w, height=h, corner_radius=0.1), num_dashes=n).set_stroke(color, sw)


def loop_icon(color: str = S.WHITE, r: float = 0.3) -> VGroup:
    """A circular arrow: the reconcile loop (observe, compare, act)."""
    arc = Arc(radius=r, start_angle=PI / 2, angle=1.6 * PI, color=color, stroke_width=4)
    arc.add_tip(tip_length=0.14, tip_width=0.14)
    return VGroup(arc)


def knob(color: str = K8S_C) -> VGroup:
    c = Circle(radius=0.17, stroke_color=color, stroke_width=2)
    t = Line(ORIGIN, UP * 0.15, color=color, stroke_width=3)
    return VGroup(c, t)


def k8s_picture():
    """Shapes (no text) and labels separately, so the shapes can shrink to icons later."""
    shapes, labels, parts = VGroup(), VGroup(), {}
    cp = dashed_rect(3.0, 0.75).move_to([-2.7, 1.85, 0])
    cpl = serif("control plane (Google)", 20, S.WHITE).move_to(cp)
    yaml = doc_glyph(K8S_C, width=0.45, height=0.6).move_to([-5.3, 1.85, 0])
    yl = mono("manifest.yaml", 20, S.GREY).next_to(yaml, DOWN, buff=0.08)
    dep = RoundedRectangle(width=2.2, height=0.5, corner_radius=0.08, stroke_color=K8S_C, stroke_width=2.5
                           ).move_to([-2.9, 0.95, 0])
    depl = sans("Deployment", 20, S.WHITE).move_to(dep)
    nodes, pods, nlabs, plabs = VGroup(), VGroup(), VGroup(), VGroup()
    for k, x in enumerate((-4.15, -1.65)):
        n = dashed_rect(2.3, 1.45, n=36).move_to([x, -0.4, 0])
        nodes.add(n)
        nlabs.add(sans("node", 20, S.GREY).next_to(n.get_corner(UL), DR, buff=0.08))
        for j, dx in enumerate((-0.55, 0.55)):
            p = RoundedRectangle(width=0.85, height=0.5, corner_radius=0.08, stroke_color=CONT_C, stroke_width=2.5
                                 ).set_fill(CONT_C, 0.15).move_to([x + dx, -0.62, 0])
            pods.add(p)
            plabs.add(mono("pod", 20, S.WHITE).move_to(p))
    ing = RoundedRectangle(width=1.9, height=0.5, corner_radius=0.08, stroke_color=K8S_C, stroke_width=2.5
                           ).move_to([-2.9, -1.75, 0])
    ingl = sans("Ingress", 20, S.WHITE).move_to(ing)
    links = VGroup(*[Line(ing.get_top(), n.get_bottom(), color=K8S_C, stroke_width=2) for n in nodes],
                   Line(dep.get_bottom(), nodes[0].get_top(), color=K8S_C, stroke_width=2),
                   Line(dep.get_bottom(), nodes[1].get_top(), color=K8S_C, stroke_width=2),
                   Line(cp.get_bottom(), dep.get_top(), color=K8S_C, stroke_width=2))
    shapes.add(links, cp, yaml, dep, nodes, pods, ing)
    labels.add(cpl, yl, depl, nlabs, plabs, ingl)
    parts.update(cp=cp, yaml=yaml, dep=dep, nodes=nodes, pods=pods, ing=ing)
    return shapes, labels, parts


def ecs_picture():
    shapes, labels, parts = VGroup(), VGroup(), {}
    desk = RoundedRectangle(width=2.6, height=0.75, corner_radius=0.1, stroke_color=AWS_C, stroke_width=2.5
                            ).set_fill(AWS_C, 0.1).move_to([2.9, 1.85, 0])
    deskl = serif("ECS (AWS runs it)", 20, S.WHITE).move_to(desk)
    js = doc_glyph(S.GREEN, width=0.45, height=0.6).move_to([5.4, 1.85, 0])
    jl = mono("JSON", 20, S.GREY).next_to(js, DOWN, buff=0.08)
    card = RoundedRectangle(width=2.2, height=0.5, corner_radius=0.08, stroke_color=AWS_C, stroke_width=2.5
                            ).move_to([2.9, 0.95, 0])
    cardl = sans("service · 1/1", 20, S.WHITE).move_to(card)
    vm = dashed_rect(2.3, 1.45, AWS_C, n=36).move_to([2.9, -0.4, 0])
    box = RoundedRectangle(width=1.5, height=0.5, corner_radius=0.08, stroke_color=CONT_C, stroke_width=2.5
                           ).set_fill(CONT_C, 0.15).move_to([2.9, -0.62, 0])
    boxl = mono("task", 20, S.WHITE).move_to(box)
    vml = sans("Fargate", 20, AWS_C).next_to(vm.get_corner(UL), DR, buff=0.08)
    alb = RoundedRectangle(width=1.9, height=0.5, corner_radius=0.08, stroke_color=AWS_C, stroke_width=2.5
                           ).set_fill(AWS_C, 0.1).move_to([2.9, -1.75, 0])
    albl = sans("ALB", 20, S.WHITE).move_to(alb)
    links = VGroup(Line(alb.get_top(), vm.get_bottom(), color=AWS_C, stroke_width=2),
                   Line(card.get_bottom(), vm.get_top(), color=AWS_C, stroke_width=2),
                   Line(desk.get_bottom(), card.get_top(), color=AWS_C, stroke_width=2))
    shapes.add(links, desk, js, card, vm, box, alb)
    labels.add(deskl, jl, cardl, boxl, vml, albl)
    parts.update(desk=desk, js=js, card=card, vm=vm, box=box, alb=alb)
    return shapes, labels, parts


class RosettaStone(VoiceScene):
    def construct(self):
        road = road_label("the road not taken")

        # 1 ---------------------------------------------------------------- 0 files, 0 permissions
        with self.voiceover(SAY[0]) as vo:
            self.play(FadeIn(road), run_time=0.6)
            files = VGroup(*[doc_glyph(S.GREY, width=0.42, height=0.56) for _ in range(14)]).arrange(RIGHT, buff=0.3)
            files.move_to([0, 1.5, 0])
            fl = sans("our repository", 22, S.GREY).next_to(files, UP, buff=0.15)
            self.play(LaggedStart(*[FadeIn(f, shift=DOWN * 0.1) for f in files], lag_ratio=0.05), FadeIn(fl),
                      run_time=0.8)
            vo.wait_until("nothing in our repository uses Kubernetes")
            scan = Line(UP * 0.5, DOWN * 0.5, color=QUESTION_C, stroke_width=5).move_to(files.get_left() + LEFT * 0.2)
            self.add(scan)
            self.play(scan.animate.move_to(files.get_right() + RIGHT * 0.2), run_time=1.4, rate_func=linear)
            self.remove(scan)
            c1 = VGroup(serif("files mentioning Kubernetes:", 26, S.WHITE), mono("0", 34, QUESTION_C)
                        ).arrange(RIGHT, buff=0.3).move_to([0, 0.35, 0])
            self.play(FadeIn(c1), run_time=0.5)
            badge = VGroup(*[Line(LEFT * 0.9, RIGHT * 0.9, color=S.GREY, stroke_width=3) for _ in range(5)]
                           ).arrange(DOWN, buff=0.16)
            bbg = RoundedRectangle(width=2.3, height=badge.height + 0.5, corner_radius=0.12, stroke_color=S.WHITE,
                                   stroke_width=2.5)
            badge.move_to(bbg)
            bg_ = VGroup(bbg, badge, sans("team badge (IAM)", 20, S.GREY).next_to(bbg, DOWN, buff=0.1))
            bg_.move_to([-3.6, -1.6, 0])
            scan2 = Line(LEFT * 1.1, RIGHT * 1.1, color=QUESTION_C, stroke_width=5).move_to(bbg.get_top())
            self.play(FadeIn(bg_), run_time=0.5)
            self.add(scan2)
            self.play(scan2.animate.move_to(bbg.get_bottom()), run_time=1.0, rate_func=linear)
            self.remove(scan2)
            c2 = VGroup(mono('"eks:" permissions:', 26, S.WHITE), mono("0", 34, QUESTION_C)).arrange(RIGHT, buff=0.3)
            c2.next_to(bg_, RIGHT, buff=0.6)
            meas = evidence_tag("measured", "git grep · the badge policy").next_to(c2, DOWN, buff=0.25
                                                                                 ).align_to(c2, LEFT)
            self.play(FadeIn(c2), FadeIn(meas), run_time=0.6)
            vo.wait_until("Here is what stood in for it")
            self.play(Indicate(c1[1], color=QUESTION_C), Indicate(c2[1], color=QUESTION_C), run_time=0.8)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage0 = VGroup(files, fl, c1, bg_, c2, meas)

        # 2 ---------------------------------------------------------------- two pictures, one promise
        with self.voiceover(SAY[1]) as vo:
            self.play(FadeOut(stage0), run_time=0.6)
            ks, kl, kp = k8s_picture()
            es, el, ep = ecs_picture()
            kt = sans("Kubernetes (L22's cluster on GKE)", 22, K8S_C).move_to([-3.4, 2.75, 0])
            et = sans("ECS Express (our retrieve)", 22, AWS_C).move_to([3.3, 2.75, 0])
            div = DashedLine([0, 2.4, 0], [0, -2.2, 0], color=S.GREY_DARK, dash_length=0.12)
            self.play(FadeIn(kt), Create(ks), FadeIn(kl), run_time=1.4)
            vo.wait_until("It makes the same promise as ECS")
            self.play(FadeIn(et), Create(div), Create(es), FadeIn(el), run_time=1.2)
            vo.wait_until("keep what I declared running")
            lk = loop_icon(K8S_C).next_to(kp["cp"], RIGHT, buff=0.2)
            le = loop_icon(AWS_C).next_to(ep["desk"], LEFT, buff=0.2)
            self.play(FadeIn(lk), FadeIn(le), run_time=0.4)
            self.play(Rotate(lk, -TAU, about_point=lk[0].get_arc_center()),
                      Rotate(le, -TAU, about_point=le[0].get_arc_center()), run_time=1.4)
            vo.wait_until("It just has its own words")
            self.play(Indicate(kl, color=K8S_C, scale_factor=1.03), run_time=0.7)
            vo.wait_until("many more knobs")
            knobs = VGroup(*[knob() for _ in range(8)])
            spots = [[-6.1, 0.9], [-6.1, 0.2], [-6.1, -0.5], [-6.1, -1.2], [-5.0, -1.75], [-0.8, -1.75],
                     [-0.75, 0.95], [-5.0, 0.95]]
            for k, (x, y) in zip(knobs, spots):
                k.move_to([x, y, 0])
            self.play(LaggedStart(*[FadeIn(k, scale=0.5) for k in knobs], lag_ratio=0.08), run_time=0.8)
            self.play(*[Rotate(k[1], angle=(-1) ** i * PI / 2, about_point=k[0].get_center())
                        for i, k in enumerate(knobs)], run_time=0.8)
            ct = chip("Course version: AC215 L22 · 03:05 Inside a cluster", S.GREY, size=20, mono_font=False,
                      fill=0.0).move_to([0, -2.85, 0])
            self.play(FadeIn(ct), run_time=0.4)
            vo.wait_until("you watched Google run the brain")
            self.play(Indicate(kp["cp"], color=S.WHITE, scale_factor=1.08), run_time=0.9)
            vo.wait_until("while your cluster's worker nodes ran the pods")
            self.play(Indicate(kp["nodes"], color=S.WHITE, scale_factor=1.04), run_time=0.8)
            self.play(LaggedStart(*[Indicate(p, color=CONT_C, scale_factor=1.15) for p in kp["pods"]],
                                  lag_ratio=0.2), run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 3 ---------------------------------------------------------------- the tablet, rows 1-4
        stone = RoundedRectangle(width=12.9, height=4.75, corner_radius=0.2, stroke_color=S.GREY, stroke_width=2.5
                                 ).set_fill(S.GREY_DARKER, 1).move_to([0, -1.1, 0])
        h_l = sans("Kubernetes (L22 on GKE)", 22, K8S_C).move_to([-3.8, 0.85, 0])
        h_r = sans("ECS Express (our retrieve)", 22, AWS_C).move_to([2.8, 0.85, 0])
        rule = Line([-6.2, 0.6, 0], [6.2, 0.6, 0], color=S.GREY_DARK, stroke_width=2)
        XL, XA, XR = -6.15, -1.1, -0.7

        def make_row(i: int, left: str, right: str, y: float, size: float = 22, color: str = S.WHITE):
            lt = serif(left, size, color)
            code = right.startswith(("/", "aws ", "scalingTarget"))
            rt = mono(right, size - 2, color) if code else serif(right, size, color)
            lt.move_to([XL + lt.width / 2, y, 0])
            ar = mono("↔", size, S.GREY).move_to([XA, y, 0])
            rt.move_to([XR + rt.width / 2, y, 0])
            if rt.get_right()[0] > 6.25:
                rt.scale_to_fit_width(6.25 - XR)
                rt.move_to([XR + rt.width / 2, y, 0])
            return VGroup(lt, ar, rt)

        def engrave(row, lparts, rparts):
            hl = Rectangle(width=12.5, height=row.height + 0.14, stroke_width=0).set_fill(QUESTION_C, 0.12
                                                                                          ).move_to([0, row.get_y(), 0])
            self.play(FadeIn(hl), Write(row[0]), FadeIn(row[1]), Write(row[2]), run_time=0.8)
            fl = [Indicate(p, color=QUESTION_C, scale_factor=1.2) for p in lparts + rparts]
            self.play(*fl, FadeOut(hl), run_time=0.8) if fl else self.play(FadeOut(hl), run_time=0.4)

        with self.voiceover(SAY[2]) as vo:
            self.play(FadeOut(kl), FadeOut(el), FadeOut(knobs), FadeOut(lk), FadeOut(le), FadeOut(ct), FadeOut(kt),
                      FadeOut(et), FadeOut(div), run_time=0.6)
            self.play(ks.animate.scale(0.45).move_to([-4.7, 2.3, 0]), es.animate.scale(0.45).move_to([4.9, 2.3, 0]),
                      run_time=0.9)
            inf = inferred("the mapping is our reading").move_to([0, 1.65, 0])
            self.play(FadeIn(stone), FadeIn(h_l), FadeIn(h_r), Create(rule), FadeIn(inf), run_time=0.8)
            ys = [0.25 - 0.45 * i for i in range(8)]
            rows = [make_row(i, l, r, ys[i]) for i, (l, r) in enumerate(ROSETTA[:8])]
            vo.wait_until("A pod is a task")
            engrave(rows[0], [kp["pods"]], [ep["box"]])
            vo.wait_until("A deployment is our service")
            engrave(rows[1], [kp["dep"]], [ep["card"]])
            vo.wait_until("The YAML manifest is our JSON file")
            engrave(rows[2], [kp["yaml"]], [ep["js"]])
            vo.wait_until("And the ingress is the load balancer")
            engrave(rows[3], [kp["ing"]], [ep["alb"]])
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 4 ---------------------------------------------------------------- rows 5-8
        with self.voiceover(SAY[3]) as vo:
            engrave(rows[4], [kp["pods"]], [ep["box"]])
            vo.wait_until("The horizontal pod autoscaler")
            engrave(rows[5], [kp["dep"]], [ep["card"]])
            vo.wait_until("A Kubernetes secret is Secrets Manager")
            engrave(rows[6], [], [ep["box"]])
            vo.wait_until("And kubectl apply")
            engrave(rows[7], [kp["cp"]], [ep["desk"]])
            self.wait(max(0.1, vo.remaining() - 0.2))

        # 5 ---------------------------------------------------------------- the bottom rows, and the shared loop
        with self.voiceover(SAY[4]) as vo:
            self.play(*[FadeOut(r) for r in rows], run_time=0.6)
            big = [make_row(8, ROSETTA[8][0], ROSETTA[8][1], 0.1, size=26),
                   make_row(9, "control plane\n(Google runs it, you pay a fee)",
                            "ECS itself\n(AWS runs it, no cluster fee)", -0.85, size=24)]
            vo.wait_until("In Kubernetes you can see the nodes")
            engrave(big[0], [kp["nodes"]], [])
            vo.wait_until("With Fargate there are none to see")
            self.play(ep["vm"].animate.set_stroke(opacity=0.2), run_time=0.4)
            self.play(Indicate(big[0][2], color=AWS_C), ep["vm"].animate.set_stroke(opacity=1), run_time=0.8)
            vo.wait_until("And the brain")
            engrave(big[1], [kp["cp"]], [ep["desk"]])
            fee = VGroup(Circle(radius=0.17, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35), serif("fee", 22, MONEY_C)).arrange(RIGHT, buff=0.1
                                                                         ).next_to(big[1], DOWN, buff=0.2)
            fee.next_to(big[1][0], DOWN, buff=0.12).align_to(big[1][0], LEFT)
            ft = free_tag(20).next_to(big[1][2], RIGHT, buff=0.25)
            self.play(FadeIn(fee), FadeIn(ft), run_time=0.6)
            vo.wait_until("Underneath, both share one idea")
            line = Line([-6.2, -2.0, 0], [6.2, -2.0, 0], color=S.GREY_DARK, stroke_width=2)
            idea = serif("desired state, kept by a loop", 30, S.WHITE).move_to([0, -2.7, 0])
            l1 = loop_icon(K8S_C, 0.32).move_to([-4.9, -2.7, 0])
            l2 = loop_icon(AWS_C, 0.32).move_to([4.9, -2.7, 0])
            self.play(Create(line), FadeIn(idea), FadeIn(l1), FadeIn(l2), run_time=0.8)
            self.play(Rotate(l1, -TAU, about_point=l1[0].get_arc_center()),
                      Rotate(l2, -TAU, about_point=l2[0].get_arc_center()), run_time=1.4)
            self.wait(max(0.1, vo.remaining() - 0.2))
        stage = VGroup(ks, es, inf, stone, h_l, h_r, rule, *big, fee, ft, line, idea, l1, l2)

        # 6 ---------------------------------------------------------------- the M5 question
        with self.voiceover(SAY[5]) as vo:
            self.play(FadeOut(stage), run_time=0.6)
            setup = chip("M5: web, retrieve and the voice agent in the cloud, deploy-on-merge", QUESTION_C,
                         size=22, mono_font=False, fill=0.08).move_to([0, 2.55, 0])
            self.play(FadeIn(setup), run_time=0.5)
            boxes = VGroup(svc("web", width=2.8), svc("retrieve", width=2.8), svc("voice agent", width=2.8)
                           ).arrange(RIGHT, buff=0.5).move_to([0, 0.9, 0])
            cloud_ = dashed_rect(9.0, 1.7, AWS_C, n=70).move_to([0, -1.4, 0])
            cl = sans("the cloud (M5)", 22, AWS_C).next_to(cloud_, DOWN, buff=0.1)
            self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.1) for b in boxes], lag_ratio=0.2), Create(cloud_),
                      FadeIn(cl), run_time=1.0)
            vo.wait_until("deployed on every merge")
            merge = chip("merge", S.GREEN, size=22, fill=0.12).move_to([-5.5, 0.9, 0])
            self.play(FadeIn(merge), run_time=0.3)
            self.play(*[b.animate.move_to([b.get_x(), -1.4, 0]) for b in boxes], run_time=1.0)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.play(FadeOut(VGroup(setup, boxes, cloud_, cl, merge)), run_time=0.4)
        pcard = pause_and_ponder(self, "M5 wants web, retrieve and the voice agent\nin the cloud, deploy-on-merge.\n"
                                       "One thing that would make Kubernetes pay off,\n"
                                       "and one that still argues for ECS Express?", seconds=8)

        # 7 ---------------------------------------------------------------- the answer, in two columns
        with self.voiceover(SAY[6]) as vo:
            self.play(FadeOut(pcard), run_time=0.5)
            lh = sans("KUBERNETES PAYS OFF", 22, K8S_C)
            lb = VGroup(*[serif(t, 22, S.WHITE) for t in ("several services sharing one cluster's nodes",
                                                          "one manifest style for all",
                                                          "portable to GKE")]).arrange(DOWN, buff=0.14,
                                                                                         aligned_edge=LEFT)
            lc = VGroup(lh, lb).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            rh = sans("STILL ECS EXPRESS", 22, AWS_C)
            rb = VGroup(serif("no control plane to run, patch and pay for", 22, S.WHITE),
                        VGroup(inferred(size=20), serif(f"EKS {EKS_FEE}", 22, GUESS_C)).arrange(RIGHT, buff=0.12),
                        serif("AWS list price, not in the repo", 20, GUESS_C),
                        VGroup(serif("no eks: in our badge", 22, S.WHITE), evidence_tag("measured", "0")
                               ).arrange(RIGHT, buff=0.15),
                        serif("the runbook already works", 22, S.WHITE)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
            rc = VGroup(rh, rb).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
            lc.move_to([0, 1.25, 0]).to_edge(LEFT, buff=0.65).align_to(np.array([0, 2.9, 0]), UP)
            rc.move_to([0, 1.0, 0]).align_to(np.array([0.5, 0, 0]), LEFT).align_to(np.array([0, 2.9, 0]), UP)
            if rc.get_right()[0] > 6.4:
                rc.scale_to_fit_width(6.4 - 0.5).align_to(np.array([0.5, 0, 0]), LEFT)
            mid = DashedLine([0.2, 3.0, 0], [0.2, -1.2, 0], color=S.GREY_DARK, dash_length=0.12)
            self.play(FadeIn(lh), Create(mid), run_time=0.5)
            for t in lb:
                self.play(FadeIn(t, shift=RIGHT * 0.1), run_time=0.45)
            vo.wait_until("ECS Express still wins")
            self.play(FadeIn(rh), FadeIn(rb[0], shift=RIGHT * 0.1), run_time=0.6)
            vo.wait_until("about two dollars forty a day")
            self.play(FadeIn(rb[1]), FadeIn(rb[2]), run_time=0.6)
            vo.wait_until("Our team badge has no Kubernetes permissions")
            self.play(FadeIn(rb[3], shift=RIGHT * 0.1), run_time=0.5)
            vo.wait_until("and the runbook already works")
            self.play(FadeIn(rb[4], shift=RIGHT * 0.1), run_time=0.5)
            vo.wait_until("One stateless service")
            strip_ = answer_card("one stateless service · no eks: · a control plane we'd pay for\n"
                                 "that's why not Kubernetes", width=11.5, size=26).move_to([0, -2.4, 0])
            self.play(FadeIn(strip_, shift=UP * 0.1), run_time=0.7)
            self.wait(max(0.1, vo.remaining() - 0.2))
        self.wait(1.2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=0.6)
