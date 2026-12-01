"""Shared helpers for CareOneX S2 E0 'Which milestone is which? The map of CareOneX'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, laptop, terminal and
system map. This file adds E0's colours (BRIEF "Colours"), the episode data (dates, treemap numbers, envelopes) and a
few small drawing helpers every scene of this episode shares: the calendar ribbon, evidence / course tags, "see E*n*"
chips, stamps, FAKE twins, the Fargate task, the account building and the JSON envelope.

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"])
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UP, DashedLine, DashedVMobject, Dot, Line, Polygon,  # noqa: E402
                   Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import (AWS_C, CODE_C, DATA_C, GUESS_C, MONO, PEOPLE, QUERY_C, BAD_C, chip,  # noqa: E402
                          mono, sans, serif, tag_box, text_panel)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E0 colours (BRIEF "Colours")
LIB_C = "#9ADCEB"          # a library nested inside a container (voice agent in web, reranker in retrieve)
URL_C = S.PINK             # URLs, ports, hostnames, request arrows
MONEY_C = S.GOLD           # money tags
RUNNER_C = S.WHITE         # GitHub runner (outline only)
LAPTOP_C = S.GREY          # the laptop frame
MEASURE_C = "#7F9CB8"      # "measure and improve" tiles (GREY-BLUE)
STALE_C = BAD_C            # stale facts, dead link, deleted things
PARTLY_C = S.YELLOW        # "partly" verdict, drawn at 60 % opacity
CONNY_C = PEOPLE["Junyi"]  # her lane colour (#9FB4FF)
PROD_C = S.GREY_DARK       # the production side of the glass wall

QUESTION = "What is the income limit for MLTSS in New Jersey?"
BODY = '{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}'
ANSWER = "$2,982 per month for a single applicant"

# ------------------------------------------------------------------ the calendar ribbon (ET dates, 2026)
import datetime as _dt  # noqa: E402

RIBBON_START = _dt.date(2026, 9, 29)
RIBBON_END = _dt.date(2026, 12, 1)
FLAGS = {"09-29": "account ready", "10-04": "first commit", "10-19": "repo gets its shape",
         "11-11": "deployed", "11-26": "teardown"}
BANDS = [("M2", "10-04", "10-20"), ("M3", "11-04", "11-12"), ("M4", "11-19", "12-01")]
TODAY = "11-30"


def _d(mmdd: str) -> _dt.date:
    m, d = (int(x) for x in mmdd.split("-"))
    return _dt.date(2026, m, d)


def date_x(mmdd: str, x0: float = -6.2, x1: float = 6.2) -> float:
    """x coordinate of a date ("11-11") on a ribbon spanning x0..x1."""
    span = (RIBBON_END - RIBBON_START).days
    return x0 + (x1 - x0) * (_d(mmdd) - RIBBON_START).days / span


def ribbon(y: float = -3.15, x0: float = -6.2, x1: float = 6.2, flags: bool = True, bands: bool = True,
           size: float = 20) -> VGroup:
    """The season's CalendarRibbon, simplified: a line 09-29 → 12-01 with Monday ticks, milestone bands (WHITE
    outline chips; .band[name]) and event flags (.flag[mmdd]). .x(mmdd) gives a date's x. .cursor is a YELLOW
    triangle at TODAY; move it with ribbon.cursor.animate.move_to(...) using rb.cursor_at(mmdd)."""
    g = VGroup()
    base = Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=2.5)
    g.add(base)
    ticks = VGroup()
    d = RIBBON_START
    while d <= RIBBON_END:
        if d.weekday() == 0:
            x = date_x(d.strftime("%m-%d"), x0, x1)
            ticks.add(Line([x, y - 0.06, 0], [x, y + 0.06, 0], color=S.GREY_DARK, stroke_width=2))
        d += _dt.timedelta(days=1)
    g.add(ticks)
    for lab in ("09-29", "11-01", "12-01"):
        g.add(mono(lab, size - 2, S.GREY).move_to([date_x(lab, x0, x1), y - 0.3, 0]))
    g.band, g.flag = {}, {}
    if bands:
        for name, a, b in BANDS:
            xa, xb = date_x(a, x0, x1), date_x(b, x0, x1)
            r = RoundedRectangle(width=max(xb - xa, 0.3), height=0.24, corner_radius=0.08, stroke_color=S.WHITE,
                                 stroke_width=1.5).set_fill(S.WHITE, 0.05).move_to([(xa + xb) / 2, y + 0.22, 0])
            t = mono(name, size - 2, S.WHITE).move_to(r)
            band = VGroup(r, t)
            g.band[name] = band
            g.add(band)
    if flags:
        for mmdd in FLAGS:
            x = date_x(mmdd, x0, x1)
            f = VGroup(Line([x, y, 0], [x, y + 0.55, 0], color=S.GREY, stroke_width=1.5),
                       Polygon([x, y + 0.55, 0], [x + 0.18, y + 0.48, 0], [x, y + 0.41, 0], stroke_width=0
                               ).set_fill(STALE_C if mmdd == "11-26" else S.GREY, 1))
            g.flag[mmdd] = f
            g.add(f)
    cur = Polygon([0, 0, 0], [-0.11, -0.18, 0], [0.11, -0.18, 0], stroke_width=0).set_fill(QUERY_C, 1)
    g.cursor_y = y - 0.08
    cur.move_to([date_x(TODAY, x0, x1), g.cursor_y - 0.09, 0])
    g.cursor = cur
    g.add(cur)
    g.x = lambda mmdd: date_x(mmdd, x0, x1)
    g.cursor_at = lambda mmdd: [date_x(mmdd, x0, x1), g.cursor_y - 0.09, 0]
    return g


# ------------------------------------------------------------------ tags and chips
EVIDENCE = {"code": "READ IN CODE", "notes": "TEAM NOTES", "measured": "MEASURED", "inferred": "INFERRED",
            "live": "CAPTURED LIVE"}


def evidence_tag(kind: str, note: str | None = None, size: float = 20) -> VGroup:
    """Like the kit's source_tag, plus "live" (CAPTURED LIVE). INFERRED is PURPLE and filled."""
    color = GUESS_C if kind == "inferred" else S.GREY
    t = sans(EVIDENCE[kind], size, color)
    bg = RoundedRectangle(width=t.width + 0.26, height=t.height + 0.18, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5).set_fill(color, 0.12 if kind == "inferred" else 0.0)
    bg.move_to(t)
    g = VGroup(bg, t)
    if note:
        g.add(serif(note, size + 2, color if kind == "inferred" else S.GREY).next_to(bg, RIGHT, buff=0.15))
    return g


def course_tag(lecture: str, span: str, topic: str, size: float = 20) -> VGroup:
    """GREY "Course version: AC215 L1, 03:34–05:57 (Renting a computer: the VM)" tag, for the top-right corner
    (place with .to_corner(UR, buff=0.35)); show only while the idea is on screen."""
    t = sans(f"Course version: AC215 {lecture}, {span} ({topic})", size, S.GREY)
    if t.width > 6.4:
        t.scale_to_fit_width(6.4)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2)
    bg.move_to(t)
    return VGroup(bg, t)


def see_chips(*eps: str, size: float = 20) -> VGroup:
    """GREY "see E8 · E6" chips; place with .to_corner(DR, buff=0.3) (above the ribbon if one is shown)."""
    g = VGroup(sans("see", size, S.GREY), *[chip(e, S.GREY, size=size) for e in eps]).arrange(RIGHT, buff=0.12)
    return g


def stamp(label: str, color: str = STALE_C, size: float = 26, angle: float = 0.18) -> VGroup:
    """A rubber stamp ("deleted 11-26", "stopped"): bold coloured text in a double outline, slightly rotated."""
    t = sans(label.upper(), size, color, weight="BOLD")
    r1 = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.06, stroke_color=color,
                          stroke_width=3.5)
    r2 = RoundedRectangle(width=t.width + 0.55, height=t.height + 0.45, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5)
    g = VGroup(r2, r1, t)
    r1.move_to(t)
    r2.move_to(t)
    g.rotate(angle)
    return g


def money_tag(label: str, size: float = 22) -> VGroup:
    """GOLD coin tag: a small coin and a label ("≈ $6 / day")."""
    from manim import Circle
    coin = Circle(radius=0.14, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    coin.add(sans("$", 16, S.BG).move_to(coin))
    return VGroup(coin, mono(label, size, MONEY_C)).arrange(RIGHT, buff=0.12)


def verdict(kind: str, size: float = 22) -> VGroup:
    """S08 grade pill: 'right' (GREEN), 'partly' (YELLOW at 60 %), 'no' → 'no milestone' (RED), '?' (GREY)."""
    color, label = {"right": (OK_C, "right"), "partly": (PARTLY_C, "partly"), "no": (STALE_C, "no milestone"),
                    "?": (S.GREY, "?")}[kind]
    t = sans(label, size, color)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.1, stroke_color=color,
                          stroke_width=1.8).set_fill(color, 0.6 * 0.25 if kind == "partly" else 0.15)
    bg.move_to(t)
    if kind == "partly":
        t.set_opacity(0.85)
    return VGroup(bg, t)


def milestone_chip(name: str, filled: bool = False, size: float = 20) -> VGroup:
    """WHITE outline milestone chip (M1 … M5); the current one filled."""
    t = mono(name, size, S.BG if filled else S.WHITE)
    bg = RoundedRectangle(width=t.width + 0.26, height=t.height + 0.16, corner_radius=0.08, stroke_color=S.WHITE,
                          stroke_width=1.6).set_fill(S.WHITE, 0.95 if filled else 0.0)
    bg.move_to(t)
    return VGroup(bg, t)


# ------------------------------------------------------------------ boxes specific to E0
def library_box(name: str, sub: str | None = None, **kw) -> VGroup:
    """A lighter-BLUE box tagged LIBRARY, meant to sit nested inside a container."""
    kw.setdefault("width", 2.0)
    return tag_box("library", name, sub, LIB_C, **kw)


def fake_twin(box: VGroup, label: str = "FAKE", sub: str | None = None) -> VGroup:
    """A dashed copy of a box's outline in the same colour, tagged FAKE (and an optional sub line), placed
    exactly over the original: move it aside with .next_to(...) if both must be seen."""
    frame = box[0] if len(box) else box
    color = frame.get_stroke_color()
    d = DashedVMobject(frame.copy().set_fill(opacity=0), num_dashes=40).set_stroke(color, 2.5)
    lab = sans(label, 18, color).next_to(d.get_top(), DOWN, buff=0.12)
    g = VGroup(d, lab)
    if sub:
        g.add(serif(sub, 20, color).next_to(lab, DOWN, buff=0.08))
    g.move_to(box)
    return g


def dashed_outline(mob, color: str = AWS_C, buff: float = 0.15, num_dashes: int = 50,
                   corner_radius: float = 0.15) -> VGroup:
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=corner_radius,
                         stroke_color=color, stroke_width=2.5).move_to(mob)
    return DashedVMobject(r, num_dashes=num_dashes)


def fargate_task(name: str = "retrieve", width: float = 2.4, height: float = 1.1) -> VGroup:
    """BLUE container inside a dashed ORANGE outline tagged FARGATE TASK (M3 only). .box is the container."""
    from careonex_kit import container
    box = container(name, None, width=width, height=height)
    out = dashed_outline(box, AWS_C, buff=0.18)
    lab = sans("FARGATE TASK", 16, AWS_C).next_to(out, UP, buff=0.06).align_to(out, LEFT)
    g = VGroup(out, box, lab)
    g.box, g.outline = box, out
    return g


def account_building(width: float = 5.6, height: float = 4.6, wall: bool = True, size: float = 20) -> VGroup:
    """The AWS account: a dashed ORANGE building (a roof line on top), and a glass wall dividing it: left side
    ours ("ac215-*"), right side greyed "production" (no other label, ever). .left_c / .right_c are the
    centres of the two halves; .wall the glass wall."""
    body = DashedVMobject(Rectangle(width=width, height=height, stroke_color=AWS_C, stroke_width=2.5),
                          num_dashes=70)
    roof = Polygon(body.get_corner(UP + LEFT), body.get_top() + UP * 0.45, body.get_corner(UP + RIGHT),
                   stroke_color=AWS_C, stroke_width=2.5)
    lab = sans("ONE AWS ACCOUNT", size, AWS_C).next_to(roof, UP, buff=0.08)
    g = VGroup(body, roof, lab)
    g.body = body
    left_w = width * 0.62
    xw = body.get_left()[0] + left_w
    g.left_c = [body.get_left()[0] + left_w / 2, body.get_center()[1], 0]
    g.right_c = [(xw + body.get_right()[0]) / 2, body.get_center()[1], 0]
    if wall:
        w = Line([xw, body.get_bottom()[1] + 0.1, 0], [xw, body.get_top()[1] - 0.1, 0], color="#A9D6E5",
                 stroke_width=5, stroke_opacity=0.55)
        ours = mono("ac215-*", size, AWS_C).move_to([g.left_c[0], body.get_top()[1] - 0.3, 0])
        prod = sans("production", size, S.GREY).move_to([g.right_c[0], body.get_top()[1] - 0.3, 0])
        shade = Rectangle(width=body.get_right()[0] - xw - 0.1, height=height - 0.2, stroke_width=0
                          ).set_fill(PROD_C, 0.35).move_to(g.right_c)
        g.add(shade, w, ours, prod)
        g.wall, g.ours, g.prod, g.shade = w, ours, prod, shade
    return g


def runner_box(width: float = 4.2, height: float = 1.4, size: float = 18) -> VGroup:
    """WHITE outline box tagged GITHUB RUNNER (drawn, then thrown away)."""
    r = RoundedRectangle(width=width, height=height, corner_radius=0.12, stroke_color=RUNNER_C, stroke_width=2.5)
    lab = sans("GITHUB RUNNER", size, RUNNER_C).next_to(r.get_top(), DOWN, buff=0.12).align_to(r, LEFT).shift(
        RIGHT * 0.15)
    g = VGroup(r, lab)
    g.frame = r
    return g


def envelope(json_lines: list[str], header: str | None = None, width: float = 4.1, size: float = 18,
             colors: dict[int, str] | None = None) -> VGroup:
    """A paper envelope (flap triangle) above a JSON text panel (≤ 12 lines, monospace). .flap, .panel,
    .rows[i] (the JSON lines), .header (optional GREY caption above the flap)."""
    panel = text_panel(json_lines, size=size, width=width, colors=colors, border=S.GREY)
    w = panel.bg.width
    top = panel.bg.get_top()
    flap = Polygon(top + LEFT * w / 2, top + RIGHT * w / 2, top + UP * 0.45, stroke_color=S.GREY,
                   stroke_width=2).set_fill(S.GREY_DARKER, 1)
    g = VGroup(flap, panel)
    g.flap, g.panel, g.rows = flap, panel, panel.rows
    if header:
        h = serif(header, size + 4, S.GREY).next_to(flap, UP, buff=0.1)
        g.add(h)
        g.header = h
    return g


# ------------------------------------------------------------------ episode data (BRIEF, MEASURED at b75a300)
# Treemap: folder -> (code lines, test lines or None, job). Jobs: live | build | measure | other.
TREEMAP = [
    ("evaluation", 5912, "measure"),
    ("src/voice", 3403, "live"),
    ("src/reranker", 3168, "measure"),
    ("src/retrieve", 3155, "live"),
    ("src/chunk", 1414, "build"),
    ("docs", 982, "other"),
    ("src/web", 835, "live"),
    ("src/data", 776, "build"),
    ("src/extract", 681, "build"),
    ("src/validate", 472, "build"),
    ("src/kb-sync", 330, "build"),
    ("root", 26, "other"),
]
JOB_C = {"live": CODE_C, "build": DATA_C, "measure": MEASURE_C, "other": S.GREY}
CODE_TOTAL = 21154
TEST_TOTAL = 12331
TESTS_DIR = 578            # tests/ (integration + system), part of TEST_TOTAL
KB_SYNC_TESTS = 618
LIVE_PATH = 5971           # 835 + 3,403 + 1,733 (retrieve production)
RETRIEVE_SPLIT = (0.55, 0.27, 0.18)   # production / experiments / evaluation
assert sum(n for _, n, _ in TREEMAP) == CODE_TOTAL

# S02 envelopes (re-typed and trimmed; never the raw sample-run file: it holds a real KB id).
ENV_M2 = [
    '{',
    '  "query": "What is the income limit',
    '            for the JACC program?",',
    '  "knowledge_base_id": "<KB_ID>",',
    '  "filter": {"orAll": [ … "JACC" … ]},',
    '  "top_k": 3,',
    '  "latency_ms": 1193,',
    '  "passages": [ …3… ],',
    '  "search_mode": "baseline",',
    '  "planning_latency_ms": …,',
    '  "expansion_status": …',
    '}',
]
ENV_M3 = [
    '{',
    '  "query": "What is the income limit',
    '            for MLTSS in New Jersey?",',
    '  "knowledge_base_id": "<KB_ID>",',
    '  "top_k": 5,',
    '  "latency_ms": 412,',
    '  "passages": [ … "rerank_score": 3.90…,',
    '    "…higher than $2,982 per month…" ],',
    '  "rerank_mode": "cross_encoder",',
    '  "rerank_status": "used",',
    '  "rerank_latency_ms": 545',
    '}',
]
ENV_M4 = [
    '{',
    '  "query": "What is the income limit',
    '            for MLTSS in New Jersey?",',
    '  "knowledge_base_id": "mock",',
    '  "top_k": 5,',
    '  "latency_ms": 0,',
    '  "passages": [ …5…  score 0.733,',
    '    "…$2,982 per month for a single',
    '     applicant…" ],',
    '  "rerank_mode": "none",',
    '  "rerank_status": "not_requested"',
    '}',
]

# S05 CI job chips: (job, one-line caption)
CI_JOBS = [("lint", "style rules, ruff + ESLint"), ("unit", "one function, e.g. build_filter"),
           ("coverage", "how much code the unit tests touched"), ("integration", "real retrieve over HTTP, fake Bedrock"),
           ("build", "all 8 images build"), ("system", "a real browser clicks the mock page")]

# AWS boxes' "our use" subtitles (BRIEF V-P)
OUR_USE = {
    "Identity Center": "our team's sign-in door",
    "AC215": "one rulebook for our logins",
    "Bedrock": "Amazon's models, rented per call",
    "Nova 2.5 Sonic": "the voice that listens and speaks",
    "Nova 2 Sonic": "the voice that listens and speaks",
    "S3": "folders for our documents",
    "Knowledge Base": "search desk over the library",
    "S3 Vectors + Titan": "the library's index",
    "SageMaker": "rented GPU for training",
    "SageMaker Pipelines": "the training recipe, step by step",
    "ECR": "shelf for our images",
    "ECS Express": "rented computer that ran retrieve",
    "Load balancer": "receptionist with a padlocked address",
    "Secrets Manager": "locker for the API key",
    "CloudWatch + SNS": "diary, alarm, e-mail",
    "STS": "the who-am-I desk",
}


def aws_use(name: str, tag: str = "AWS", **kw) -> VGroup:
    """ORANGE AWS box with its 3–6-word "our use" subtitle."""
    from careonex_kit import aws
    kw.setdefault("width", 2.8)
    kw.setdefault("name_size", 20)
    kw.setdefault("sub_size", 18)
    return aws(tag, name, OUR_USE.get(name), **kw)
