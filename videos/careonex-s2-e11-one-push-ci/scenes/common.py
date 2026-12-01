"""Shared helpers for CareOneX S2 E11 'One push: fourteen green checks, and what green proved'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, terminal, laptop,
code panels and the system map. This file adds E11's colours (BRIEF "Colours"), the episode data (job timings,
test counts, coverage, the two questions) and small drawing helpers every scene of this episode shares:
the GitHub runner box, check chips (passed / failed / skipped / cancelled), the "GitHub storage" strip, the
journey tracker, quick-check cards, one-line glosses, evidence / course tags, stamps, GOLD minute tags, FAKE
outlines, the LIBRARY box and the test pyramid.

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"])
"""

import datetime as _dt
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UP, Circle, DashedVMobject, Line, Polygon,  # noqa: E402
                   RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import (AWS_C, CODE_C, DATA_C, GUESS_C, OK_C, PEOPLE, QUERY_C, BAD_C, chip,  # noqa: E402
                          mono, sans, serif, tag_box)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E11 colours (BRIEF "Colours")
RUNNER_C = S.WHITE          # a GitHub runner: WHITE outline, tagged GITHUB RUNNER, never BLUE
LIB_C = "#9ADCEB"           # a library nested inside a container (the voice agent inside web)
STORE_C = DATA_C            # things that survive a runner: caches, artifacts (GREEN, folded corner)
NET_C = S.PINK              # HTTP hops, ports, URLs, the WebSocket
MONEY_C = S.GOLD            # Actions minutes (never AWS money: there is none)
LAPTOP_C = S.GREY
PERSON_WORDS_C = S.WHITE    # the WAV's real question: WHITE bubble, never YELLOW (the system never hears it)
FAKE_C = AWS_C              # a stand-in playing AWS: dashed ORANGE + "FAKE"
CONNY_C = PEOPLE["Junyi"]
PASS_CHIP_C = S.GREEN       # the only GREEN-on-chip use (kept small)
STALE_C = BAD_C

# ------------------------------------------------------------------ the two questions (hook)
QUESTION = "What is the income limit for MLTSS in New Jersey?"
WAV_QUESTION = ("My mother lives in New Jersey. Does Medicaid pay for someone "
                "to come to the house to help her?")
MLTSS_GLOSS = "MLTSS = New Jersey Medicaid's long-term-care program"
TRIGGER_BYTES = 16000       # providers/fake.py:19-20 (16,000 Hz × 2 bytes × 0.5 s)
PRACTICE_KEY = "integration-key"

# ------------------------------------------------------------------ the first run of ci.yml (PR #23, 11-26; TEAM NOTES)
# job -> (start s, duration s, timeout-minutes). Unit cards: 12–24 s each.
JOBS = {
    "lint": (0, 21, 5),
    "unit": (21, 24, 10),
    "coverage": (45, 6, 5),
    "integration": (21, 18, 10),
    "build": (21, 87, 20),
    "system": (108, 84, 20),
}
UNIT_SERVICES = ["data", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice", "web", "reranker"]
UNIT_TIMES = {"data": 18, "extract": 21, "chunk": 17, "validate": 18, "kb-sync": 12, "retrieve": 24,
              "voice": 14, "web": 16, "reranker": 18}   # first run, docs/milestone4/ci/README.md:9-24 (TEAM NOTES)
CRITICAL_PATH = ["lint", "build", "system"]          # 21 + 87 + 84 = 192 s
CRITICAL_S = 192
RUN_TOTAL = "3 min 20 s"
CHECKS = [("lint", 1), ("unit", 9), ("coverage", 1), ("integration", 1), ("build", 1), ("system", 1)]
assert sum(n for _, n in CHECKS) == 14
assert sum(JOBS[j][1] for j in CRITICAL_PATH) == CRITICAL_S

# ------------------------------------------------------------------ tests (MEASURED, b75a300)
UNIT_COUNTS = {"retrieve": 201, "voice": 168, "reranker": 131, "kb-sync": 47, "chunk": 33, "web": 32,
               "extract": 24, "data": 10, "validate": 7}
UNIT_TOTAL = 653            # 654 rows in CI's results file (one skipped module gets a row)
EVAL_TESTS = 116
INTEGRATION = 10            # 4 voice→retrieve · 5 bridge→voice→retrieve · 1 pipeline
SYSTEM = 11
LIVE = 5
assert sum(UNIT_COUNTS.values()) == UNIT_TOTAL

# Coverage per service (TEAM NOTES docs/milestone4/ci/README.md:28-38); floor 50 %
COVERAGE = {"data": 66, "extract": 78, "chunk": 81, "validate": 79, "kb-sync": 100, "retrieve": 86,
            "voice": 77, "web": 85, "reranker": 72}
COV_FLOOR = 50
KB_SYNC_BEFORE = 42         # MEASURED with only the pre-M4 test files (team: 41 % on milestone3)
RETRIEVE_LINES = (1594, 1861)

# Journey tracker hops
JOURNEY = ["push", "runner", "lint", "unit", "integration", "build", "system"]

# Calendar ribbon (ET dates, 2026)
RIBBON_START = _dt.date(2026, 9, 29)
RIBBON_END = _dt.date(2026, 12, 1)


def _d(mmdd: str) -> _dt.date:
    m, d = (int(x) for x in mmdd.split("-"))
    return _dt.date(2026, m, d)


def date_x(mmdd: str, x0: float = -6.0, x1: float = 6.0) -> float:
    """x coordinate of a date ("11-26") on a ribbon spanning x0..x1."""
    span = (RIBBON_END - RIBBON_START).days
    return x0 + (x1 - x0) * (_d(mmdd) - RIBBON_START).days / span


# ------------------------------------------------------------------ tags, chips, cards
EVIDENCE = {"code": "READ IN CODE", "notes": "TEAM NOTES", "measured": "MEASURED", "inferred": "INFERRED",
            "illustration": "illustration", "stand-in": "stand-in"}


def evidence_tag(kind: str, note: str | None = None, size: float = 20) -> VGroup:
    """GREY outlined tag (READ IN CODE, TEAM NOTES, MEASURED, illustration, stand-in); INFERRED is PURPLE and
    filled. Optional note beside it."""
    color = GUESS_C if kind == "inferred" else S.GREY
    t = sans(EVIDENCE[kind], size, color)
    bg = RoundedRectangle(width=t.width + 0.26, height=t.height + 0.18, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5).set_fill(color, 0.12 if kind == "inferred" else 0.0)
    bg.move_to(t)
    g = VGroup(bg, t)
    if note:
        g.add(serif(note, size + 2, color if kind == "inferred" else S.GREY).next_to(bg, RIGHT, buff=0.15))
    return g


def course_tag(lecture: str, at: str, topic: str | None = None, size: float = 20) -> VGroup:
    """GREY "Course version: AC215 L21, 06:57 (Six jobs, one graph)"; place with .to_corner(UR, buff=0.35)."""
    s = f"Course version: AC215 {lecture}, {at}" + (f" ({topic})" if topic else "")
    t = sans(s, size, S.GREY)
    if t.width > 6.0:
        t.scale_to_fit_width(6.0)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2)
    bg.move_to(t)
    return VGroup(bg, t)


def see_chips(*eps: str, size: float = 20) -> VGroup:
    """GREY "see E12 · E6" chips."""
    return VGroup(sans("see", size, S.GREY), *[chip(e, S.GREY, size=size) for e in eps]).arrange(RIGHT, buff=0.12)


def stamp(label: str, color: str = STALE_C, size: float = 26, angle: float = 0.18) -> VGroup:
    """A rubber stamp ("cancelled", "M5", "not enforced until M5"): bold text in a double outline, rotated."""
    t = sans(label.upper(), size, color, weight="BOLD")
    r1 = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.06, stroke_color=color,
                          stroke_width=3.5).move_to(t)
    r2 = RoundedRectangle(width=t.width + 0.55, height=t.height + 0.45, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5).move_to(t)
    g = VGroup(r2, r1, t)
    g.rotate(angle)
    return g


def money_tag(label: str, size: float = 22) -> VGroup:
    """GOLD coin tag for Actions minutes ("≈ 16 billed min / run")."""
    coin = Circle(radius=0.14, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    coin.add(sans("$", 16, S.BG).move_to(coin))
    return VGroup(coin, mono(label, size, MONEY_C)).arrange(RIGHT, buff=0.12)


def check_chip(label: str, status: str = "passed", size: float = 20) -> VGroup:
    """A status check on a PR: passed = WHITE tick on a small green chip; failed = RED cross; skipped = GREY dash;
    cancelled = GREY slash; pending = GREY outline. .mark is the status glyph, .label the text."""
    color = {"passed": PASS_CHIP_C, "failed": BAD_C, "skipped": S.GREY, "cancelled": S.GREY,
             "pending": S.GREY_DARK}[status]
    lab = mono(label, size, S.WHITE if status in ("passed", "failed") else S.GREY)
    h = lab.height + 0.22
    m = 0.11
    if status == "passed":
        mark = VMobject_tick(m, S.WHITE)
    elif status == "failed":
        mark = VGroup(Line([-m, -m, 0], [m, m, 0], color=S.WHITE, stroke_width=4),
                      Line([-m, m, 0], [m, -m, 0], color=S.WHITE, stroke_width=4))
    elif status == "skipped":
        mark = Line([-m, 0, 0], [m, 0, 0], color=S.GREY, stroke_width=4)
    elif status == "cancelled":
        mark = Line([-m, -m, 0], [m, m, 0], color=S.GREY, stroke_width=4)
    else:
        mark = Circle(radius=m * 0.8, stroke_color=S.GREY, stroke_width=2)
    inner = VGroup(mark, lab).arrange(RIGHT, buff=0.14)
    bg = RoundedRectangle(width=inner.width + 0.3, height=h, corner_radius=0.1, stroke_color=color,
                          stroke_width=1.8).set_fill(color, 0.55 if status in ("passed", "failed") else 0.08)
    bg.move_to(inner)
    g = VGroup(bg, inner)
    g.mark, g.label, g.bg, g.status = mark, lab, bg, status
    return g


def VMobject_tick(m: float, color: str):
    from manim import VMobject
    return VMobject(stroke_color=color, stroke_width=4).set_points_as_corners(
        [[-m, 0, 0], [-m * 0.3, -m * 0.75, 0], [m, m * 0.8, 0]])


def runner_box(width: float = 4.2, height: float = 1.6, sub: str | None = "ubuntu-latest", size: float = 18) -> VGroup:
    """WHITE outline box tagged GITHUB RUNNER (one box = one rented machine; dissolve it at job end).
    .frame is the outline; .tag the label."""
    r = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=RUNNER_C, stroke_width=2.5)
    lab = sans("GITHUB RUNNER", size, RUNNER_C)
    if sub:
        lab = VGroup(lab, mono(sub, size, S.GREY)).arrange(RIGHT, buff=0.2)
    lab.next_to(r.get_top(), DOWN, buff=0.12).align_to(r, LEFT).shift(RIGHT * 0.15)
    g = VGroup(r, lab)
    g.frame, g.tag = r, lab
    return g


def runner_glyph(size: float = 0.32) -> VGroup:
    """A tiny WHITE runner glyph (a small outlined box with a dot) for "one check = one machine"."""
    r = RoundedRectangle(width=size * 1.4, height=size, corner_radius=0.05, stroke_color=RUNNER_C, stroke_width=1.8)
    return VGroup(r, Circle(radius=size * 0.1, stroke_width=0).set_fill(RUNNER_C, 1).move_to(r))


def stored_box(name: str, size: float = 18, width: float | None = None) -> VGroup:
    """GREEN folded-corner box for something that survives a runner (coverage.xml, a cache, junit.xml)."""
    t = mono(name, size, S.WHITE)
    w = width or t.width + 0.45
    h = t.height + 0.3
    f = 0.14
    body = Polygon([-w / 2, h / 2, 0], [w / 2 - f, h / 2, 0], [w / 2, h / 2 - f, 0], [w / 2, -h / 2, 0],
                   [-w / 2, -h / 2, 0], stroke_color=STORE_C, stroke_width=2).set_fill(STORE_C, 0.15)
    t.move_to(body)
    return VGroup(body, t)


def storage_strip(width: float = 12.4, height: float = 0.75, size: float = 18) -> VGroup:
    """The "GitHub storage" strip that lives OUTSIDE every runner (place at the top). .slot(i, n) gives the
    centre of slot i of n along it."""
    r = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=STORE_C, stroke_width=1.5)
    d = DashedVMobject(r, num_dashes=80)
    lab = sans("GitHub storage", size, STORE_C).next_to(r, DOWN, buff=0.06).align_to(r, LEFT)
    g = VGroup(d, lab)
    g.frame = r

    def slot(i: int, n: int):
        x0 = r.get_left()[0] + width / (2 * n)
        return [x0 + i * width / n, r.get_center()[1], 0]
    g.slot = slot
    return g


def journey(current: str | None = None, y: float = 3.45, size: float = 18, deploy: bool = True) -> VGroup:
    """The small journey tracker for the top strip: push → runner → lint → unit → integration → build → system
    (+ a dashed "deploy (M5)"). The current hop is lit WHITE, the rest GREY. .hop[name] is each chip."""
    hops = VGroup()
    g = VGroup()
    g.hop = {}
    for name in JOURNEY:
        lit = name == current
        t = mono(name, size, S.BG if lit else S.GREY)
        bg = RoundedRectangle(width=t.width + 0.22, height=t.height + 0.14, corner_radius=0.07,
                              stroke_color=S.WHITE if lit else S.GREY_DARK, stroke_width=1.4
                              ).set_fill(S.WHITE, 0.95 if lit else 0.0).move_to(t)
        c = VGroup(bg, t)
        g.hop[name] = c
        hops.add(c)
    if deploy:
        t = mono("deploy (M5)", size, S.GREY_DARK)
        bg = DashedVMobject(RoundedRectangle(width=t.width + 0.22, height=t.height + 0.14, corner_radius=0.07,
                                             stroke_color=S.GREY_DARK, stroke_width=1.4).move_to(t), num_dashes=24)
        c = VGroup(bg, t)
        g.hop["deploy"] = c
        hops.add(c)
    hops.arrange(RIGHT, buff=0.22)
    arrows = VGroup(*[Line(hops[i].get_right() + RIGHT * 0.03, hops[i + 1].get_left() + LEFT * 0.03,
                           color=S.GREY_DARK, stroke_width=1.5) for i in range(len(hops) - 1)])
    g.add(arrows, hops)
    if g.width > 12.6:
        g.scale_to_fit_width(12.6)
    g.move_to([0, y, 0])
    return g


def quick_check(question: str, size: float = 26, width: float | None = None) -> VGroup:
    """Untimed quick-check card: YELLOW outline, header "Quick check", the question (use \\n for lines)."""
    head = sans("Quick check", 20, QUERY_C, weight="BOLD")
    q = serif(question, size, S.WHITE)
    body = VGroup(head, q).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    w = width or body.width + 0.6
    frame = RoundedRectangle(width=w, height=body.height + 0.45, corner_radius=0.16, stroke_color=QUERY_C,
                             stroke_width=2.5).set_fill(S.BG, 0.95)
    body.move_to(frame)
    g = VGroup(frame, body)
    g.frame, g.question = frame, q
    return g


def gloss(term: str, meaning: str, size: float = 22) -> VGroup:
    """One-line GREY gloss: mono term + " = " + serif meaning ("uvicorn = the program that makes …")."""
    return VGroup(mono(term, size, S.WHITE), serif("= " + meaning, size + 2, S.GREY)).arrange(RIGHT, buff=0.15)


def query_strip(text: str = QUESTION, size: float = 24) -> VGroup:
    """The season's YELLOW query strip."""
    t = serif(text, size + 2, S.BG)
    bg = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.25, corner_radius=0.1, stroke_width=0
                          ).set_fill(QUERY_C, 1).move_to(t)
    return VGroup(bg, t)


def speech_bubble(text: str = WAV_QUESTION, width: float = 5.6, size: float = 24) -> VGroup:
    """WHITE speech bubble for the person's real words (never YELLOW). Wraps at ~38 characters per line."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > 38:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    t = VGroup(*[serif(ln, size, S.WHITE) for ln in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    bg = RoundedRectangle(width=max(width, t.width + 0.5), height=t.height + 0.4, corner_radius=0.25,
                          stroke_color=PERSON_WORDS_C, stroke_width=2).move_to(t)
    tail = Polygon(bg.get_corner(DOWN + LEFT) + RIGHT * 0.5, bg.get_corner(DOWN + LEFT) + RIGHT * 0.9,
                   bg.get_corner(DOWN + LEFT) + RIGHT * 0.3 + DOWN * 0.3, stroke_color=PERSON_WORDS_C,
                   stroke_width=2)
    g = VGroup(bg, tail, t)
    g.lines = t
    return g


# ------------------------------------------------------------------ boxes
def library_box(name: str, sub: str | None = None, **kw) -> VGroup:
    """A lighter-BLUE box tagged LIBRARY, meant to sit nested inside a container (the voice agent in web)."""
    kw.setdefault("width", 2.2)
    return tag_box("library", name, sub, LIB_C, **kw)


def dashed_outline(mob, color: str = FAKE_C, buff: float = 0.15, num_dashes: int = 50,
                   corner_radius: float = 0.15) -> DashedVMobject:
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=corner_radius,
                         stroke_color=color, stroke_width=2.5).move_to(mob)
    return DashedVMobject(r, num_dashes=num_dashes)


def fake_box(name: str, sub: str | None = None, width: float = 2.6, height: float = 1.0, color: str = FAKE_C,
             size: float = 22) -> VGroup:
    """A dashed box tagged FAKE (a stand-in: moto's S3, FakeBedrock, the scripted provider, mock retrieve)."""
    rows = [sans("FAKE", 16, color), mono(name, size, S.WHITE)]
    if sub:
        rows.append(serif(sub, size - 2, S.GREY))
    inner = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    r = RoundedRectangle(width=max(width, inner.width + 0.4), height=max(height, inner.height + 0.35),
                         corner_radius=0.14, stroke_color=color, stroke_width=2.5)
    frame = DashedVMobject(r, num_dashes=44)
    inner.move_to(r).align_to(r, LEFT).shift(RIGHT * 0.18)
    g = VGroup(frame, *rows)
    g.frame = frame
    return g


def behind_glass(box: VGroup, opacity: float = 0.35) -> VGroup:
    """Grey a solid box out and put a pale glass pane over it: a place CI never reaches (real Nova, ECR)."""
    box.set_opacity(opacity)
    pane = RoundedRectangle(width=box.width + 0.2, height=box.height + 0.2, corner_radius=0.12,
                            stroke_color="#A9D6E5", stroke_width=2, stroke_opacity=0.6
                            ).set_fill("#A9D6E5", 0.08).move_to(box)
    return VGroup(box, pane)


def pyramid(width: float = 6.0, height: float = 3.6, labels: bool = True, size: float = 20) -> VGroup:
    """The test pyramid outline in three layers (bottom unit, middle integration, top system), drawn as trapezoids.
    .layer["unit" | "integration" | "system"] is each trapezoid; .label[...] its "name · count" text."""
    g = VGroup()
    g.layer, g.label = {}, {}
    h = height / 3
    names = [("unit", UNIT_TOTAL), ("integration", INTEGRATION), ("system", SYSTEM)]
    for i, (name, n) in enumerate(names):
        yb, yt = -height / 2 + i * h, -height / 2 + (i + 1) * h
        wb = width * (1 - i / 3)
        wt = width * (1 - (i + 1) / 3)
        tr = Polygon([-wb / 2, yb, 0], [wb / 2, yb, 0], [wt / 2, yt, 0], [-wt / 2, yt, 0],
                     stroke_color=S.GREY, stroke_width=2)
        g.layer[name] = tr
        g.add(tr)
        if labels:
            t = mono(f"{name} · {n}", size, S.WHITE).move_to([0, (yb + yt) / 2, 0])
            if t.width > wt * 0.95 and i == 2:
                t = mono(f"system\n{n}", size, S.WHITE).move_to([0, (yb + yt) / 2 - 0.05, 0])
            g.label[name] = t
            g.add(t)
    return g


def laptop_frame(width: float = 4.0, height: float = 2.5, label: str = "your laptop") -> VGroup:
    """A simple GREY laptop frame: screen outline + base line + label under it."""
    scr = RoundedRectangle(width=width, height=height, corner_radius=0.1, stroke_color=LAPTOP_C, stroke_width=2.5)
    base = Line(scr.get_corner(DOWN + LEFT) + LEFT * 0.3 + DOWN * 0.12,
                scr.get_corner(DOWN + RIGHT) + RIGHT * 0.3 + DOWN * 0.12, color=LAPTOP_C, stroke_width=4)
    lab = sans(label, 18, LAPTOP_C).next_to(base, DOWN, buff=0.08)
    g = VGroup(scr, base, lab)
    g.screen = scr
    return g


def status_badge(code: str, size: float = 20) -> VGroup:
    """A response status badge: 200 WHITE; 401 / 403 / 502 RED."""
    color = S.WHITE if code.startswith("2") else BAD_C
    t = mono(code, size, color)
    bg = RoundedRectangle(width=t.width + 0.24, height=t.height + 0.16, corner_radius=0.08, stroke_color=color,
                          stroke_width=2).set_fill(color, 0.12).move_to(t)
    return VGroup(bg, t)

# all 14 job times of the first run sum to 374 s of machine time (≈ 16 billed minutes, MEASURED arithmetic)
assert sum(UNIT_TIMES.values()) + sum(JOBS[j][1] for j in ("lint", "coverage", "integration", "build", "system")) == 374
