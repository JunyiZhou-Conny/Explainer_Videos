"""Shared helpers for CareOneX S2 E4 'One question II: the tool call, retrieve and the way back'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips,
terminals and tags; this file adds the episode's colours, measured numbers (BRIEF "SOURCES", the
2026-11-30 scratch run: real retrieve and voice code, FAKE Bedrock with passages we chose) and small
reusable pieces: the journey tracker, JSON note cards, passage cards (with a pushpin for the curated
summary), the claim ticket, milestone stamps, quick-check / answer cards, doors, the nested `web` box,
the `retrieve` box, nine stop plates, a coin slot and a stopwatch.

Narration comes only from ../script.md: NARRATION["S05"][i] is the i-th SAY line of S05.
"""

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UP, Circle, DashedVMobject, Dot, Line,  # noqa: E402
                   Polygon, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import chip, mono, sans, serif, source_tag, tag_box  # noqa: E402
from explainer import style as _S  # noqa: E402
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ episode colours (BRIEF "Colours")
WEB_C = _S.BLUE            # the web container, the bridge, retrieve, our code
LIB_C = "#9ADCEB"          # lighter BLUE: the careonex_voice LIBRARY and the (dashed) reranker
LINE_C = _S.PINK           # doors / ports, HTTP arrows, the Nova stream
CARD_C = _S.GREEN          # passages / chunks / the intake JSON file
NOVA_C = _S.ORANGE         # AWS: Nova, Bedrock KB, Titan, S3 Vectors, S3, STS; the dashed boundary
NOTE_C = _S.WHITE          # JSON envelopes, the claim ticket, the guidance sticky note, pushpins
QUESTION_C = _S.YELLOW     # the caller's question and glued facts; ponder and quick-check cards
ERR_C = _S.RED             # errors, refusals, dropped passages
TRAY_C = _S.GREY           # the `superseded` tray (withheld, not deleted)
COST_C = _S.GOLD           # money: coin slot per call, stopwatch on the Nova line
GUESS = _S.PURPLE          # INFERRED
CONNY_C = "#9FB4FF"
WHO_C = {"Nadir": _S.GOLD, "Caroline": _S.PINK, "Conny": CONNY_C, "Marco": _S.TEAL, "Helen": _S.GREY,
         "agent": _S.WHITE}

# ------------------------------------------------------------------ facts used on screen (BRIEF SOURCES)
COMMIT = "b75a300"
QUESTION = "What is the income limit for MLTSS in New Jersey?"
TOOL_ARGS = {"query": QUESTION, "program": "MLTSS", "age": "74", "county": "Monmouth"}   # INFERRED (A9)
GLUED_QUERY = QUESTION + " (person aged 74; Monmouth County)"
TOOLS = ["lookup_program_info", "intake_next_question", "save_intake", "set_conversation_language"]

REQUEST_LINES = [                      # scratch capture (MEASURED), lookup_trace.py §1
    "POST /retrieve HTTP/1.1",
    "host: 127.0.0.1:<port>            ← in Compose: retrieve:8080",
    "content-type: application/json",
    "content-length: 155",
    "user-agent: Python-urllib/3.13    ← 3.12 in the container",
    "",
    '{"query": "What is the income limit for MLTSS in New Jersey?',
    ' (person aged 74; Monmouth County)", "top_k": 5,',
    ' "search_mode": "baseline", "program": "MLTSS"}',
]
RETRIEVE_URL = "http://retrieve:8080/retrieve"
TIMEOUT_S = 12

ENDPOINTS = [  # (path, what, needs key, calls AWS)
    ("/", "I'm alive", False, False),
    ("/health", "I'm alive", False, False),
    ("/retrieve", "searches", True, True),
    ("/rerank", "re-orders · 503 when off", True, False),
    ("/corpus", "lists documents in S3", True, True),
]

STOPS = [  # (n, label, file:lines)
    (1, "key", "api/auth.py:27-33"),
    (2, "validate", "api/models.py:16-25"),
    (3, "filter", "retriever.py:185-199"),
    (4, "ask 10 + curated", "retriever.py:433-440"),
    (5, "drop unverified rows", "retriever.py:328-330"),
    (6, "prefer_latest", "retriever.py:119-138"),
    (7, "rerank (off)", "retriever.py:538-552"),
    (8, "curated pin", "retriever.py:553-562"),
    (9, "cut to 5", "[:top_k]"),
]

FILTER_JSON = ('{"orAll": [{"equals": {"key": "program", "value": "NJ FamilyCare / Medicaid MLTSS"}},\n'
               '           {"equals": {"key": "program", "value": "All DoAS programs"}}]}')
BEDROCK_CALLS = [  # scratch §2 (MEASURED): both start at t = 73 ms
    ("helper 1", "curated", '{"equals": {"key": "source_id", "value": "careonex_curated"}}', 10),
    ("helper 2", "main", '{"orAll": [ …MLTSS… , …All DoAS programs… ]}', 10),
]
TIMING = {"fake_call_s": 0.30, "wall_ms": 334, "latency_ms": 300, "start_ms": 73}
LOG_LINE = ("retrieve 300ms (planning 0ms) mode=baseline status=not_requested searches=1 k=5 "
            "filter=True hits=5 superseded=1 q='What is the income limit…'")
ERR_401 = '{"error":"unauthorized","message":"Missing or wrong x-api-key header."}'
ERR_422 = '{"detail":[{"type":"string_too_short", … "msg":"String should have at least 2 characters"}]}'
ERR_502 = '{"error":"upstream_unavailable","message":"The knowledge base search failed."}'
CURATED_LINE = "Income limit 2026: $2,982 per month for a single applicant"

# The five scratch passages (MEASURED, scratch §3/§5). Keep S01, S05, S06, S08, S12 consistent.
# key: (short title, effective_date or None, curated?)
PASSAGES = {
    "cur_mltss": ("curated · MLTSS", None, True),
    "cur_jacc": ("curated · JACC", None, True),
    "guidance": ("MLTSS Application Guidance", "2026-04-10", False),   # holds the $2,982 figure
    "county": ("County Offices on Aging", "2026-08-11", False),
    "brochure": ("JACC brochure", "2026-03-12", False),
}
RETRIEVE_ORDER = ["cur_mltss", "cur_jacc", "guidance", "county", "brochure"]
VOICE_ORDER = ["cur_mltss", "cur_jacc", "county", "guidance", "brochure"]
TYPED_ORDER_TITLES = ["curated", "Guidance", "County Offices", "JACC brochure", "PACE"]   # S12, MEASURED
FUNNEL_MATH = ("main 10 → −1 unverified → −1 superseded = 8 · curated chute: 7 returned → 2 kept · "
               "2 pinned + (8 − 1 duplicate = 7) → cut to 5")
SUPERSEDED_TOY = '[{"program": "NJ FamilyCare / Medicaid MLTSS", "year": 2025, "superseded_by_year": 2026, …}]'
TABLE_SENTENCE = "JACC; Age: 60+; Income limit 2026: $4,855/mo."
GUIDANCE_CHARS = 2376
GUIDANCE_PHRASES = [
    "one or two short sentences, ideally under 35 spoken words",
    "use the passage marked preferred … otherwise … the latest year, and say the year",
    "Never say 'not eligible' … say who decides … offer the callback",
]
GUIDANCE_TAIL = "Caller facts to check against: person aged 74; Monmouth County."
EVENT_BYTES = (350, 8121, 136)          # ≈350 assumes a 36-character toolUseId (INFERRED)
FAILURES = [  # (road, tool error string) — scratch §7 (MEASURED)
    ("retrieve not configured", "knowledge base unavailable"),
    ("connection refused", "retrieve failed: <urlopen error [Errno 111] Connection refused>"),
    ("12 s timeout", "retrieve failed: timed out"),
    ("401 (key)", "retrieve failed: HTTP Error 401: Unauthorized"),
    ("502 (Bedrock)", "retrieve failed: HTTP Error 502: Bad Gateway"),
    ("200, zero passages", "no verified passages found"),
]
UNVERIFIED_SIGN = "I could not verify that right now"
INTAKE_ORDER = ["kind of help", "county", "relationship", "start time", "name", "phone"]
CALLER = {"name": "Ann", "phone": "201-555-0147", "digits": "2015550147"}   # synthetic (555-01xx)
INTAKE_RUN = [  # checks/intake_gate.py (MEASURED)
    "early save_intake -> {'saved': False, 'missing_field': 'relationship', …}",
    "all answers, no readback -> {'saved': False, 'confirmation_required': True, …}",
    "last-four readback + yes -> {'saved': False, 'confirmation_required': True}",
    "full readback + \"Yes, that's correct.\" -> {'saved': True, 'intake_id': '<12 hex>', …}",
    "same save again -> {'saved': True, 'already_saved': True, …}",
    "open(existing, 'x') -> FileExistsError",
]
# 19 stages (S13): (n, label, lane, cost) — lane: browser | web | retrieve | aws ; cost: free | watch | coin | once
STAGES = [
    (1, "Press Start", "browser", "free"),
    (2, "/ws/voice opens", "browser", "free"),
    (3, "Nova stream opened", "aws", "watch"),
    (4, "ready", "web", "free"),
    (5, "you speak", "browser", "free"),
    (6, "audioInput events", "aws", "watch"),
    (7, "Nova hears you stop", "aws", "watch"),
    (8, "toolUse", "aws", "watch"),
    (9, "record + task + thread", "web", "free"),
    (10, "POST /retrieve", "web", "free"),
    (11, "key, then form", "retrieve", "free"),
    (12, "find KB + filter", "retrieve", "once"),
    (13, "two Bedrock searches", "aws", "coin"),
    (14, "our rules → 5", "retrieve", "free"),
    (15, "voice shaping", "web", "free"),
    (16, "record → cards", "web", "free"),
    (17, "three events to Nova", "aws", "watch"),
    (18, "Nova speaks", "aws", "watch"),
    (19, "stop → close", "web", "watch"),
]
FAKE_STAGES = (3, 6, 7, 8, 13, 17, 18)   # played by fakes in mock mode

TRACKER_STOPS = ["web (toolUse)", "voice tool", "/retrieve", "retrieve", "Bedrock KB", "retrieve",
                 "voice tool", "Nova", "page"]
INTAKE_TRACKER = ["save_intake", "gate", "file"]
SCRATCH = "scratch · fake Bedrock · 2026-11-30"
MOCK = "mock · just demo"


# ------------------------------------------------------------------ small pieces
def tracker(active: int | None = None, stops: list[str] | None = None, size: float = 20) -> VGroup:
    """The journey tracker for the top edge. `active` = index to light (PINK). Returns VGroup with .stops.
    S11 passes stops=INTAKE_TRACKER."""
    stops = stops or TRACKER_STOPS
    chips = []
    for i, name in enumerate(stops):
        on = i == active
        chips.append(chip(name, LINE_C if on else _S.GREY_DARK, size=size, fill=0.35 if on else 0.08))
    row = VGroup(*chips).arrange(RIGHT, buff=0.12)
    if row.width > 12.6:
        row.scale_to_fit_width(12.6)
    row.to_edge(UP, buff=0.18)
    row.stops = chips
    return row


def corner_label(text: str = SCRATCH, size: float = 20, color: str = _S.GREY) -> VGroup:
    """The fake-panel rule: a small label for a panel's corner ('scratch · fake Bedrock · 2026-11-30')."""
    return chip(text, color, size=size, mono_font=False, fill=0.05)


def note_card(text: str, size: float = 20, color: str = NOTE_C) -> VGroup:
    """A WHITE JSON note / envelope with monospace text. .bg, .label."""
    t = mono(text, size, _S.WHITE)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.24, corner_radius=0.08,
                          stroke_color=color, stroke_width=1.8).set_fill(_S.BG, 0.95)
    bg.move_to(t)
    g = VGroup(bg, t)
    g.bg, g.label = bg, t
    return g


def pushpin(color: str = NOTE_C, radius: float = 0.08) -> VGroup:
    """A WHITE pushpin (the curated summary's mark; never GOLD)."""
    head = Circle(radius=radius, stroke_color=color, stroke_width=1.5).set_fill(color, 1)
    pin = Line(head.get_bottom(), head.get_bottom() + DOWN * radius * 1.6, color=color, stroke_width=2)
    return VGroup(head, pin)


def passage_card(title: str, date: str | None = None, curated: bool = False, rank: int | None = None,
                 width: float = 2.4, size: float = 20, color: str = CARD_C) -> VGroup:
    """A GREEN folded-corner passage card: title, optional date, optional rank number, pushpin if curated.
    Attributes: .page, .title, .date (or None), .pin (or None), .rank (or None)."""
    h = 0.95
    f = 0.18
    w = width
    page = Polygon([-w / 2, h / 2, 0], [w / 2 - f, h / 2, 0], [w / 2, h / 2 - f, 0], [w / 2, -h / 2, 0],
                   [-w / 2, -h / 2, 0], stroke_color=color, stroke_width=2).set_fill(color, 0.15)
    t = serif(title, size)
    if t.width > w - 0.3:
        t.scale_to_fit_width(w - 0.3)
    rows = [t]
    d = None
    if date:
        d = mono(date, size - 2, _S.GREY)
        rows.append(d)
    inner = VGroup(*rows).arrange(DOWN, buff=0.08).move_to(page)
    g = VGroup(page, inner)
    g.page, g.title, g.date, g.pin, g.rank = page, t, d, None, None
    if curated:
        p = pushpin().move_to(page.get_corner(UP + LEFT) + RIGHT * 0.22 + DOWN * 0.05)
        g.add(p)
        g.pin = p
    if rank is not None:
        r = mono(str(rank), size - 2, color).next_to(page, LEFT, buff=0.08).align_to(page, UP)
        g.add(r)
        g.rank = r
    return g


def scratch_card(key: str, **kw) -> VGroup:
    """passage_card for one of the five scratch passages (PASSAGES key)."""
    title, date, cur = PASSAGES[key]
    return passage_card(title, date, curated=cur, **kw)


def claim_ticket(number: str = "<tool-use-id>", size: float = 20) -> VGroup:
    """A WHITE claim ticket with a perforated (dashed) left edge: the toolUseId."""
    t = mono(number, size, _S.BG)
    body = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.3, corner_radius=0.06,
                            stroke_width=0).set_fill(NOTE_C, 0.95)
    body.move_to(t)
    perf = DashedVMobject(Line(body.get_corner(UP + LEFT) + RIGHT * 0.16, body.get_corner(DOWN + LEFT) + RIGHT * 0.16,
                               color=_S.BG, stroke_width=2), num_dashes=6)
    g = VGroup(body, perf, t)
    g.body, g.label = body, t
    return g


def stamp(date: str, who: str, what: str, size: float = 20) -> VGroup:
    """A milestone/authorship stamp: '10-08 · Caroline · toolUseId map' in the person's ribbon colour."""
    color = WHO_C.get(who, _S.GREY)
    name = "an agent session" if who == "agent" else who
    return chip(f"{date} · {name} · {what}", color, size=size, mono_font=False, fill=0.12)


def inferred(note: str, size: float = 20) -> VGroup:
    """PURPLE INFERRED tag with its note."""
    return source_tag("inferred", note, size=size)


def measured(note: str | None = None, size: float = 20) -> VGroup:
    return source_tag("measured", note, size=size)


def quick_check(question: str, width: float = 7.5, size: float = 26) -> VGroup:
    """A YELLOW quick-check card (no timer). Swap the answer in with answer_card()."""
    head = sans("QUICK CHECK", 20, QUESTION_C)
    body = serif(question, size)
    inner = VGroup(head, body).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if inner.width > width - 0.4:
        inner.scale_to_fit_width(width - 0.4)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.36, corner_radius=0.12,
                          stroke_color=QUESTION_C, stroke_width=2).set_fill(_S.BG, 0.96)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.bg, g.body = bg, body
    return g


def answer_card(answer: str, width: float = 7.5, size: float = 26, color: str = _S.GREEN) -> VGroup:
    """The answer to a quick check or ponder (GREEN outline)."""
    body = serif(answer, size)
    if body.width > width - 0.4:
        body.scale_to_fit_width(width - 0.4)
    bg = RoundedRectangle(width=body.width + 0.4, height=body.height + 0.32, corner_radius=0.12,
                          stroke_color=color, stroke_width=2).set_fill(_S.BG, 0.96)
    body.move_to(bg)
    g = VGroup(bg, body)
    g.bg, g.body = bg, body
    return g


def door(label: str = "8080", height: float = 0.7) -> VGroup:
    """A PINK door (a port, season rule) with its number."""
    r = RoundedRectangle(width=0.42, height=height, corner_radius=0.05, stroke_color=LINE_C,
                         stroke_width=3).set_fill(LINE_C, 0.25)
    return VGroup(r, mono(label, 20, LINE_C).next_to(r, DOWN, buff=0.06))


def double_line(a, b, color: str = LINE_C, gap: float = 0.07, width: float = 3) -> VGroup:
    """A held-open line (the Nova stream): two parallel strokes from point a to point b."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    d = b - a
    n = np.array([-d[1], d[0], 0.0])
    n = n / (np.linalg.norm(n) or 1.0) * gap
    return VGroup(Line(a + n, b + n, color=color, stroke_width=width),
                  Line(a - n, b - n, color=color, stroke_width=width))


def web_box(width: float = 5.0, height: float = 2.6, with_library: bool = True) -> VGroup:
    """The BLUE `web` CONTAINER with a nested bridge box and (optionally) the lighter-BLUE LIBRARY box
    careonex_voice. Attributes: .outer, .bridge, .lib (or None), .door."""
    outer = tag_box("container", "web", "one Python process", WEB_C, width=width, height=height, fill=0.06)
    bridge = tag_box("process", "server.py", "bridge", WEB_C, width=width * 0.44, fill=0.12)
    lib = tag_box("library", "careonex_voice", "the voice agent", LIB_C, width=width * 0.44, fill=0.12) \
        if with_library else None
    inner = VGroup(bridge, lib).arrange(RIGHT, buff=0.2) if lib else VGroup(bridge)
    inner.move_to(outer.frame).shift(DOWN * 0.25)
    d = door("8765").next_to(outer.frame, LEFT, buff=-0.21)
    g = VGroup(outer, inner, d)
    g.outer, g.bridge, g.lib, g.door = outer, bridge, lib, d
    return g


def retrieve_box(width: float = 5.0, height: float = 1.6, sub: str = "FastAPI · one function") -> VGroup:
    """The BLUE `retrieve` CONTAINER with its PINK door 8080 on the left. .outer, .door."""
    outer = tag_box("container", "retrieve", sub, WEB_C, width=width, height=height, fill=0.06)
    d = door("8080").next_to(outer.frame, LEFT, buff=-0.21)
    g = VGroup(outer, d)
    g.outer, g.door = outer, d
    return g


def reranker_box(width: float = 2.6) -> VGroup:
    """The reranker: lighter-BLUE LIBRARY box drawn dashed, 'off in just up'."""
    b = tag_box("library", "reranker", "off in just up", LIB_C, width=width, fill=0.0)
    dashed = DashedVMobject(b.frame, num_dashes=40)
    g = VGroup(dashed, *b[1:])
    g.frame = dashed
    return g


def stop_plate(n: int, label: str, ref: str, width: float = 1.35, size: float = 20,
               color: str = WEB_C, dashed: bool = False) -> VGroup:
    """One numbered stop plate of the NineStops swimlane: number, label, file:lines (small GREY mono)."""
    num = mono(str(n), size + 4, color)
    lab = serif(label, size)
    ref_m = mono(ref, size - 2, _S.GREY)
    inner = VGroup(num, lab, ref_m).arrange(DOWN, buff=0.06)
    if inner.width > width - 0.12:
        inner.scale_to_fit_width(width - 0.12)
    frame = RoundedRectangle(width=width, height=inner.height + 0.3, corner_radius=0.1,
                             stroke_color=color, stroke_width=2).set_fill(color, 0.08)
    inner.move_to(frame)
    if dashed:
        frame = DashedVMobject(frame, num_dashes=30)
    g = VGroup(frame, inner)
    g.frame, g.num, g.label, g.ref = frame, num, lab, ref_m
    return g


def nine_stops(width: float = 12.6, size: float = 20) -> VGroup:
    """All nine stop plates left to right (stop 7 dashed). Returns VGroup with .plates (list)."""
    w = (width - 8 * 0.08) / 9
    plates = [stop_plate(n, lab, ref, width=w, size=size, dashed=(n == 7)) for n, lab, ref in STOPS]
    row = VGroup(*plates).arrange(RIGHT, buff=0.08)
    row.plates = plates
    return row


def coin_slot(size: float = 0.32, color: str = COST_C) -> VGroup:
    """A GOLD coin slot (pay per call)."""
    box = RoundedRectangle(width=size, height=size, corner_radius=0.05, stroke_color=color,
                           stroke_width=2).set_fill(color, 0.15)
    slot = Line(box.get_center() + LEFT * size * 0.28, box.get_center() + RIGHT * size * 0.28,
                color=color, stroke_width=3)
    return VGroup(box, slot)


def stopwatch(label: str | None = None, radius: float = 0.2, color: str = NOTE_C, size: float = 20) -> VGroup:
    """A small stopwatch (WHITE for timeouts/timings, GOLD for the Nova line), optional label to its right."""
    face = Circle(radius=radius, stroke_color=color, stroke_width=2)
    knob = Line(face.get_top(), face.get_top() + UP * radius * 0.35, color=color, stroke_width=3)
    hand = Line(face.get_center(), face.get_center() + UP * radius * 0.7 + RIGHT * radius * 0.3,
                color=color, stroke_width=2)
    g = VGroup(face, knob, hand, Dot(face.get_center(), radius=0.03, color=color))
    if label:
        g.add(mono(label, size, color).next_to(face, RIGHT, buff=0.1))
    return g


def guidance_note(lines: list[str], size: float = 20, width: float = 5.6) -> VGroup:
    """The WHITE `guidance` sticky note: dark text on a WHITE note. .rows[i] is line i."""
    rows = VGroup(*[serif(t, size, _S.BG) for t in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    if rows.width > width - 0.3:
        rows.scale_to_fit_width(width - 0.3)
    bg = RoundedRectangle(width=rows.width + 0.3, height=rows.height + 0.3, corner_radius=0.04,
                          stroke_width=0).set_fill(NOTE_C, 0.95)
    bg.move_to(rows)
    fold = Polygon(bg.get_corner(DOWN + RIGHT) + LEFT * 0.2, bg.get_corner(DOWN + RIGHT),
                   bg.get_corner(DOWN + RIGHT) + UP * 0.2, stroke_width=0).set_fill(_S.GREY, 1)
    g = VGroup(bg, fold, rows)
    g.bg, g.rows = bg, rows
    return g


def code_lines(lines: list[str], header: str | None = None, size: float = 20, reformatted: bool = False) -> VGroup:
    """Monospace code panel (≤ 12 lines) with an optional `path:lines` header and GREY 'reformatted' tag."""
    body = VGroup(*[mono(s if s else " ", size) for s in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    rows = [body]
    if header:
        h = VGroup(mono(header, size - 2, _S.GREY))
        if reformatted:
            h.add(sans("reformatted", 18, _S.GREY))
            h.arrange(RIGHT, buff=0.2)
        rows.insert(0, h)
    inner = VGroup(*rows).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if inner.width > 12.4:
        inner.scale_to_fit_width(12.4)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.1,
                          stroke_color=_S.GREY_DARK, stroke_width=1.5).set_fill(_S.GREY_DARKER, 0.95)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.bg, g.body = bg, body
    return g


def aws_boundary(width: float = 4.2, height: float = 6.4, label: str = "AWS · us-east-1") -> VGroup:
    """The dashed ORANGE AWS account boundary with a small label at its top. .frame, .label."""
    r = RoundedRectangle(width=width, height=height, corner_radius=0.2, stroke_color=NOVA_C, stroke_width=2)
    d = DashedVMobject(r, num_dashes=80)
    lab = sans(label, 20, NOVA_C).next_to(r.get_top(), DOWN, buff=0.12)
    g = VGroup(d, lab)
    g.frame, g.label = d, lab
    return g
