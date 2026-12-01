"""Shared helpers for CareOneX S2 E12 'Milestone 4 decoded'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, terminal,
laptop, chips and source tags. This file adds the episode's colours, data (from BRIEF.md, every value
tagged there) and a few drawing helpers used by several scenes:

    ep_chip("E6")                 an episode call-back chip
    deliverable_card(...)         S03/S04 card: ASK · GAP ON 11-19 · OURS · PROOF · EPISODE slots
    faked(box)                    turn a box's frame dashed (a stand-in / not called / deleted)
    stamp("deleted 11-26")        a RED rotated stamp
    ring_timer(r)                 a GREY ring timer (Arc you can animate with .animate / Create)
    layer_cake(...)               the season's layer cake (V-P), simple version
    tf_card(n, q, lines, chip)    a TF-drill card (S07/S08)
    split_panel(doc, code, fix)   S06 doc-vs-code call-out
    browser(w, h, url)            a schematic browser window (an illustration, never a screenshot)
    clear(scene)                  fade out everything on stage (end of a beat / scene)

Narration: NARRATION["S01"] … from script.md (scenes do `SAY = NARRATION["S0n"]`).
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, ORIGIN, RIGHT, UP, Arc, Circle, DashedVMobject, FadeOut, Line,  # noqa: E402
                   Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import chip, mono, sans, serif  # noqa: E402
from explainer import style as _S  # noqa: E402
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ episode colours (BRIEF "Colours")
JUNYI_C = "#9FB4FF"        # Conny's own items (a thin thread only)
ROUTE_C = _S.PINK          # ports, URLs, the dead link
MONEY_C = _S.GOLD          # ≈ $6/day, cents of Nova
AMBER_C = "#C9A94A"        # plan-vs-git differences: kit YELLOW at ~60 % (never RED)
OPEN_C = _S.GREY           # open / unknown deliverables (never RED)
M5_C = _S.GREY             # Milestone 5, dashed
STALE_C = _S.RED           # stale lines in our docs, failures

# ------------------------------------------------------------------ episode data (BRIEF; tags there)
LAPTOP_URL = "http://localhost:8765"
DEAD_URL = "https://<SERVICE_URL>"
QUESTION = "What is the income limit for MLTSS in New Jersey?"
OLD_SERVICES = ["data", "ingest", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice", "web"]
S3_ON_START = ["data", "ingest", "extract", "chunk", "validate"]          # GREY cloud
BILLED_ON_START = ["kb-sync", "voice"]                                     # GOLD coin
PIPELINE_PROFILE = ["data", "ingest", "extract", "chunk", "validate", "kb-sync"]

# design.md sections: (number, short label, heading line, episodes)
DOC_SECTIONS = [
    (1, "what the app does", 6, "E0 E3"),
    (2, "users and flows", 24, "E3 E4 E6"),
    (3, "architecture", 186, "E0 E2 E5 E8"),
    (4, "technologies, patterns", 271, "E2 E3 E6 E8 E9 E10"),
    (5, "data flow", 309, "E2 E4 E6"),
    (6, "sequence diagrams", 391, "E3 E4 E6"),
    (7, "API contract", 568, "E1 E3 E4 E9"),
    (8, "code organization", 658, "E2"),
    (9, "running it", 690, "E6"),
    (10, "testing and CI", 707, "E11"),
    (11, "security and privacy", 723, "E1 E5 E9"),
    (12, "decisions, known limits", 741, "E4 E7 E11 E12"),
    (13, "next: Milestone 5", 767, "E12"),
    (14, "open questions", 774, "E12"),
]
DOC_LINES = 777
DOC_GROUPS = [("what it is", 1, 3), ("how it works", 4, 8), ("how we run, test and decide", 9, 14)]

# ------------------------------------------------------------------ small helpers


def ep_chip(label: str, size: float = 20, color: str = _S.GREY) -> VGroup:
    """An episode call-back chip, e.g. ep_chip("E6")."""
    return chip(label, color=color, size=size, mono_font=True)


def faked(box, dash_len: float = 0.12):
    """Replace a kit box's frame stroke with a dashed copy (stand-in / not called / deleted).
    Works on any VGroup whose first member is the frame. Returns the box."""
    frame = box[0]
    dashed = DashedVMobject(frame.copy(), num_dashes=max(12, int(frame.get_arc_length() / dash_len / 2)))
    frame.set_stroke(opacity=0)
    box.add(dashed)
    box.dashed = dashed
    return box


def stamp(text: str, color: str = STALE_C, size: float = 24, angle: float = 0.18) -> VGroup:
    """A rotated rubber stamp: bold mono text in a double frame."""
    t = mono(text, size, color)
    r1 = Rectangle(width=t.width + 0.36, height=t.height + 0.26, stroke_color=color, stroke_width=3)
    r2 = Rectangle(width=t.width + 0.5, height=t.height + 0.4, stroke_color=color, stroke_width=1.5)
    g = VGroup(r2, r1, t)
    g.rotate(angle)
    return g


def ring_timer(radius: float = 0.45, color: str = _S.GREY, label: str = "30 s", size: float = 20) -> VGroup:
    """A ring timer: a faint full circle, an Arc `g.arc` to animate (Create(g.arc)), a centre label."""
    base = Circle(radius=radius, stroke_color=_S.GREY_DARK, stroke_width=5)
    arc = Arc(radius=radius, start_angle=1.5708, angle=-6.2831, stroke_color=color, stroke_width=5)
    lab = sans(label, size, color)
    g = VGroup(base, arc, lab)
    g.arc, g.label = arc, lab
    return g


def browser(width: float = 5.0, height: float = 3.2, url: str = LAPTOP_URL, size: float = 20) -> VGroup:
    """A schematic browser window: bar with a PINK url, empty body. g.bar, g.url, g.body."""
    body = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=_S.GREY,
                            stroke_width=2).set_fill(_S.GREY_DARKER, 0.6)
    bar = Rectangle(width=width - 0.2, height=0.36, stroke_width=0).set_fill(_S.GREY_DARK, 1)
    bar.align_to(body, UP).shift(DOWN * 0.1)
    u = mono(url, size, ROUTE_C)
    if u.width > bar.width - 0.3:
        u.scale_to_fit_width(bar.width - 0.3)
    u.move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.15)
    g = VGroup(body, bar, u)
    g.body, g.bar, g.url = body, bar, u
    return g


def slot(label: str, text: str, width: float, color: str = _S.WHITE, size: float = 20,
         mono_text: bool = False) -> VGroup:
    """One labelled row of a deliverable card: small GREY label, then the text (wrapped by '\\n')."""
    lab = sans(label, 16, _S.GREY)
    body = (mono if mono_text else serif)(text, size, color)
    if body.width > width:
        body.scale_to_fit_width(width)
    g = VGroup(lab, body).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
    g.label, g.body = lab, body
    return g


def deliverable_card(num: str, name: str, ask: str, gap: str, ours: str, proof: str, episode: str,
                     width: float = 6.2) -> VGroup:
    """S03/S04 card. Returns VGroup(frame, head, ask, gap, ours, proof, ep) with attributes of the same
    names, built fully (animate the slots in with FadeIn one by one; strike the gap with kit strike()).
    Text sizes stay ≥ 20 pt at width 6.2; use '\\n' in long strings."""
    inner_w = width - 0.5
    head = VGroup(mono(num, 26, _S.YELLOW), serif(name, 28)).arrange(RIGHT, buff=0.2)
    s_ask = slot("ASK", ask, inner_w)
    s_gap = slot("GAP ON 11-19", gap, inner_w, color=_S.GREY)
    s_ours = slot("OURS", ours, inner_w)
    s_proof = slot("PROOF", proof, inner_w, color=_S.GREY, mono_text=True)
    s_ep = ep_chip(episode)
    col = VGroup(head, s_ask, s_gap, s_ours, s_proof, s_ep).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    frame = RoundedRectangle(width=width, height=col.height + 0.45, corner_radius=0.16, stroke_color=_S.WHITE,
                             stroke_width=2).set_fill(_S.BG, 0.95)
    col.move_to(frame).align_to(frame, LEFT).shift(RIGHT * 0.25)
    g = VGroup(frame, head, s_ask, s_gap, s_ours, s_proof, s_ep)
    g.frame, g.head, g.ask, g.gap, g.ours, g.proof, g.ep = frame, head, s_ask, s_gap, s_ours, s_proof, s_ep
    return g


def mini_card(label: str, color: str = _S.WHITE, width: float = 1.6, height: float = 0.9,
              size: float = 20) -> VGroup:
    """A small card for the row of seven deliverables (fill in a tick with kit mark_ok())."""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=color, stroke_width=2)
    t = serif(label, size, color)
    if t.width > width - 0.2:
        t.scale_to_fit_width(width - 0.2)
    t.move_to(frame)
    g = VGroup(frame, t)
    g.frame, g.label = frame, t
    return g


def layer_cake(layers: list[tuple[str, str]], width: float = 7.0, height: float = 0.62,
               dashed_top: str | None = None) -> VGroup:
    """The season cake, bottom-up. layers = [(label, colour)]; dashed_top adds a GREY dashed M5 layer.
    g.layers[i] is VGroup(rect, label)."""
    rows = []
    for lab, col in layers:
        r = Rectangle(width=width, height=height, stroke_color=col, stroke_width=2).set_fill(col, 0.18)
        t = serif(lab, 22)
        if t.width > width - 0.3:
            t.scale_to_fit_width(width - 0.3)
        rows.append(VGroup(r, t.move_to(r)))
    if dashed_top:
        r = DashedVMobject(Rectangle(width=width, height=height, stroke_color=M5_C, stroke_width=2), num_dashes=60)
        rows.append(VGroup(r, serif(dashed_top, 22, M5_C).move_to(r)))
    g = VGroup(*rows).arrange(UP, buff=0.06)
    g.layers = rows
    return g


def tf_card(n: int, question: str, lines: list[str], chips: str, width: float = 8.4, star: bool = False) -> VGroup:
    """A TF-drill card: YELLOW question on top, answer lines (≤ 3) below, episode chips bottom right.
    g.q, g.answer (VGroup of lines), g.chips, g.frame. The ring timer is placed by the scene."""
    q = serif(f"{n}. {question}" + ("  ★" if star else ""), 30, _S.YELLOW)
    ans = VGroup(*[serif(t, 24) for t in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    for m in (q, ans):
        if m.width > width - 0.6:
            m.scale_to_fit_width(width - 0.6)
    ch = VGroup(*[ep_chip(c) for c in chips.split()]).arrange(RIGHT, buff=0.12)
    col = VGroup(q, ans).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
    frame = RoundedRectangle(width=width, height=col.height + ch.height + 0.8, corner_radius=0.16,
                             stroke_color=_S.WHITE, stroke_width=2).set_fill(_S.BG, 0.95)
    col.move_to(frame).align_to(frame, LEFT + UP).shift(RIGHT * 0.3 + DOWN * 0.3)
    ch.align_to(frame, RIGHT + DOWN).shift(LEFT * 0.25 + UP * 0.2)
    g = VGroup(frame, q, ans, ch)
    g.frame, g.q, g.answer, g.chips = frame, q, ans, ch
    return g


def split_panel(doc_ref: str, doc_text: str, code_ref: str, code_text: str, fix: str,
                width: float = 12.4) -> VGroup:
    """S06 call-out: left 'doc says' (RED underline), right 'code does', GREEN fix line below.
    g.doc, g.code, g.fix, g.underline."""
    half = (width - 0.4) / 2

    def side(head, ref, body, col, font):
        h = sans(head, 18, col)
        r = mono(ref, 20, _S.GREY)
        b = font(body, 22)
        for m in (r, b):
            if m.width > half - 0.3:
                m.scale_to_fit_width(half - 0.3)
        return VGroup(h, r, b).arrange(DOWN, aligned_edge=LEFT, buff=0.12)

    doc = side("THE DOC SAYS", doc_ref, doc_text, STALE_C, serif)
    code = side("THE CODE DOES", code_ref, code_text, _S.BLUE, mono)
    VGroup(doc, code).arrange(RIGHT, buff=0.4, aligned_edge=UP)
    doc.shift(LEFT * (doc.get_left()[0] + width / 2 - 0.1))
    code.align_to(doc, UP).shift(RIGHT * (width / 2 - 0.1 - code.get_right()[0]))
    ul = Line(doc[2].get_corner(DOWN + LEFT), doc[2].get_corner(DOWN + RIGHT), stroke_color=STALE_C,
              stroke_width=3).shift(DOWN * 0.06)
    f = serif("fix: " + fix, 24, _S.GREEN)
    if f.width > width:
        f.scale_to_fit_width(width)
    f.next_to(VGroup(doc, code), DOWN, buff=0.45)
    g = VGroup(doc, code, ul, f)
    g.doc, g.code, g.underline, g.fix = doc, code, ul, f
    return g


def clear(scene, run_time: float = 0.6):
    """Fade out every mobject on stage (end of a beat or of the scene)."""
    if scene.mobjects:
        scene.play(*[FadeOut(m) for m in scene.mobjects], run_time=run_time)




# ---------------------------------------------------------------- ponder, card first (assembly QA fix)
# The question is read aloud while its card is already on screen; the timer drains after the voice.
# (The kit's pause_and_ponder shows the card only after the narration, which left 4-10 s of empty
# stage while the question was being read.)
def ponder_show(scene, question: str, **kw):
    from manim import FadeIn
    from explainer.components import ponder_card
    card = ponder_card(question, **kw)
    scene.play(FadeIn(card, scale=0.95), run_time=0.6)
    return card


def ponder_drain(scene, card, seconds: float = 8.0):
    from manim import linear
    bar = card[3]
    target = bar.copy().scale(0.001, about_point=bar.get_start())
    scene.play(bar.animate(rate_func=linear).become(target), run_time=seconds)
