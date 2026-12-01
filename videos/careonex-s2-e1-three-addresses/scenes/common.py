"""Shared helpers for CareOneX S2 E1 'One program, three addresses'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips,
terminals and tags; this file adds the episode's colours, the measured outputs shown on screen and
small reusable pieces: the journey tracker, doors (ports) with an optional "residents only" sign, the
HTTP envelope, status badges, the phone book, glyphs (porter, stranger, padlock, bouncer), milestone
stamps, quick-check / answer cards, a code panel and the held-open double line.

Narration comes only from ../script.md: NARRATION["S04"][i] is the i-th SAY line of S04. Scene files
do `with self.voiceover(SAY[i]) as vo:` once per SAY line, in order.

Rules from BRIEF.md: never TEAL for containers; placeholders only (<SERVICE_URL>, <API_KEY>,
<TEAM_ACCOUNT_ID>, <LAN_IP>, prompt you@mac:~/AC215_CareOneX$); PIDs, IPs and dates are not read aloud.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

import numpy as np  # noqa: E402
from manim import (DOWN, LEFT, RIGHT, UP, Arc, Circle, DashedVMobject, Line, Polygon,  # noqa: E402
                   Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import chip, mono, sans, serif, source_tag, tag_box, terminal  # noqa: E402
from explainer import style as _S  # noqa: E402
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ episode colours (BRIEF "Colours")
CONTAINER_C = _S.BLUE       # retrieve and web containers, our code, processes
LIB_C = "#9ADCEB"           # lighter BLUE: the voice agent LIBRARY nested inside web
DOOR_C = _S.PINK            # ports, URLs, hostnames, DNS names, connection lines
LAPTOP_C = _S.GREY          # the laptop frame
QUESTION_C = _S.YELLOW      # the query token, ponder and quick-check cards
ENVELOPE_C = _S.WHITE       # HTTP envelopes, the stranger glyph, the bouncer, the padlock
ERR_C = _S.RED              # connection refused, 401/403/422/5xx, errata
AWS_C_ = _S.ORANGE          # Bedrock, the M3 load balancer, the AWS boundary (dashed)
COST_C = _S.GOLD            # money: a Bedrock call someone else triggers
GUESS = _S.PURPLE           # INFERRED
OK_C_ = _S.GREEN            # a tick, "still true"
CONNY_C = "#9FB4FF"
NADIR_C = _S.GOLD
MARCO_C = _S.TEAL
HELEN_C = _S.GREY
WHO_C = {"Conny": CONNY_C, "Nadir": NADIR_C, "Marco": MARCO_C, "Helen": HELEN_C}

# ------------------------------------------------------------------ facts used on screen (BRIEF SOURCES)
COMMIT = "b75a300"
QUESTION = "What is the income limit for MLTSS in New Jersey?"
BODY_JSON = ['{"query": "What is the income limit for MLTSS in New Jersey?",', ' "top_k": 5}']
ADDRESSES = {
    "A": "http://localhost:8080/retrieve",       # README.md:117 (Mac terminal)
    "B": "http://retrieve:8080/retrieve",        # docker-compose.yml:145 (inside web)
    "C": "https://<SERVICE_URL>/retrieve",       # deploy/retrieve/README.md §6 (M3, deleted 11-26)
    "D": "http://localhost:8080/retrieve",       # the failing fourth line, from inside web
}
PROMPT = "you@mac:~/AC215_CareOneX$"
PUBLISH_RETRIEVE = '"127.0.0.1:8080:8080"'      # docker-compose.yml:104 (49d9253, Conny, 11-23)
PUBLISH_WEB = '"127.0.0.1:8765:8765"'           # docker-compose.yml:155 (804cb13, Nadir, 10-19)
PUBLISH_M2 = '"8080:8080"'                      # 56d9958 (10-04) .. 49d9253
M2_SNAPSHOT = ["retrieve   careonex/retrieve:local   Up 6 minutes (healthy)   "
               "0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp",
               "web        ...                                              127.0.0.1:8765->8765/tcp"]
COMPOSE_COMMENT = ["# 127.0.0.1 only: locally retrieve has no API key, so on all interfaces",
                   "# anyone on the same network could call POST /retrieve and spend Bedrock",
                   "# money. web and voice still reach it as http://retrieve:8080."]
DIFF_49D9253 = ['-      - "8080:8080"', '+      - "127.0.0.1:8080:8080"']
ROUTES = ["GET /", "GET /health", "POST /retrieve", "POST /rerank", "GET /corpus", "GET /docs"]

# MEASURED, scratch run 2026-11-30, bare process outside Docker (title the panel BARE_RUN_TITLE)
BARE_RUN_TITLE = "bare run on the laptop, no Docker"
BARE_RUN = ["INFO:     Started server process [8086]",
            "CAREONEX_API_KEY is not set: the API key check is off",
            "CAREONEX_MOCK=1: /retrieve answers from mock_corpus.json; no AWS calls",
            "INFO:     Uvicorn running on http://0.0.0.0:8080 (Press CTRL+C to quit)"]
# MEASURED: socket listener + lookup_program_info_sync (two scratch-run values, arrows INFERRED)
WIRE_REQUEST = ["POST /retrieve HTTP/1.1",
                "Accept-Encoding: identity",
                "Content-Length: 101",
                "Host: 127.0.0.1:18080",
                "User-Agent: Python-urllib/3.13",
                "Content-Type: application/json",
                "Connection: close",
                "",
                '{"query": "What is the income limit for MLTSS in New Jersey?",',
                ' "top_k": 5, "search_mode": "baseline"}']
WIRE_NOTES = {"Host: 127.0.0.1:18080": "in Compose: retrieve:8080",
              "User-Agent: Python-urllib/3.13": "in the container: 3.12"}
HEALTH_REPLY = ["HTTP/1.1 200 OK", "server: uvicorn", "content-length: 23",
                "content-type: application/json", "", '{"ok":true,"mock":true}']
REPLY_422 = '{"detail":[{"type":"string_too_short", ... "msg":"String should have at least 2 characters"}]}'
REPLY_401 = '{"error":"unauthorized","message":"Missing or wrong x-api-key header."}'
REPLY_502 = '{"error": "upstream_unavailable", "message": "The knowledge base search failed."}'
REPLY_403_ASK = '{"error":"forbidden_origin","message":"Open the application at http://localhost:8765."}'
WS_HANDSHAKE = ["GET /ws/voice HTTP/1.1", "Connection: Upgrade", "Upgrade: websocket",
                "Origin: http://localhost:8765"]
WS_101 = "HTTP/1.1 101 Switching Protocols"
WS_STATUS = '{"type":"status","message":"Connecting to the voice agent…"}'
WS_READY = '{"type":"ready","message":"Connected. You can speak now.","provider":"fake",…}'
ALLOWED_ORIGINS = 'ALLOWED_ORIGINS = frozenset({"http://127.0.0.1:8765", "http://localhost:8765"})'
EVIL = "https://evil.example"
STATUS_ROWS = [("200", "our code", "OK"), ("401 / 403", "our guards", "key reader · bouncer"),
               ("422", "FastAPI", "the form check"), ("502", "our code", "the one I depend on failed"),
               ("503 · HTML", "load balancer", "not us")]

TRACKER_STOPS = ["terminal", "laptop door", "web", "phone book", "retrieve", "(AWS)"]


# ------------------------------------------------------------------ small pieces
def tracker(active=None, size: float = 20) -> VGroup:
    """The season's journey tracker for the top edge. `active` = index, label, or list of either.
    The (AWS) stop is dashed ORANGE ('M3 only'). Returns VGroup with .stops (list of chips)."""
    if active is None:
        on = set()
    elif isinstance(active, (list, tuple, set)):
        on = {TRACKER_STOPS.index(a) if isinstance(a, str) else a for a in active}
    else:
        on = {TRACKER_STOPS.index(active) if isinstance(active, str) else active}
    stops = []
    for i, name in enumerate(TRACKER_STOPS):
        lit = i in on
        if name == "(AWS)":
            c = chip(name, AWS_C_ if lit else _S.GREY_DARK, size=size, fill=0.25 if lit else 0.05)
            c.bg.become(DashedVMobject(c.bg, num_dashes=22))
            if not lit:
                c.label.set_opacity(0.5)
        else:
            c = chip(name, DOOR_C if lit else _S.GREY_DARK, size=size, fill=0.35 if lit else 0.08)
        stops.append(c)
    row = VGroup(*stops).arrange(RIGHT, buff=0.12)
    if row.width > 12.6:
        row.scale_to_fit_width(12.6)
    row.to_edge(UP, buff=0.18)
    row.stops = stops
    return row


def door(label: str = "8080", height: float = 0.7, sign: bool = False, ghost: bool = False,
         color: str = DOOR_C) -> VGroup:
    """A PINK door (a port) with its number underneath. sign=True hangs a small 'residents only'
    plate (127.0.0.1) on it; ghost=True draws it dashed (e.g. the cloud's 443).
    Attributes: .rect, .num, .sign (or None)."""
    r = RoundedRectangle(width=0.42, height=height, corner_radius=0.05, stroke_color=color,
                         stroke_width=3).set_fill(color, 0.08 if ghost else 0.25)
    if ghost:
        r = DashedVMobject(r, num_dashes=18)
    num = mono(label, 20, color).next_to(r, DOWN, buff=0.06)
    g = VGroup(r, num)
    g.rect, g.num, g.sign = r, num, None
    if sign:
        s = residents_sign().next_to(r, UP, buff=0.06)
        g.add(s)
        g.sign = s
    return g


def residents_sign(size: float = 20) -> VGroup:
    """The small 'residents only · 127.0.0.1' plate for a loopback-published door."""
    t = VGroup(sans("residents only", size - 2, _S.BG), mono("127.0.0.1", size - 2, _S.BG)).arrange(DOWN, buff=0.03)
    bg = RoundedRectangle(width=t.width + 0.16, height=t.height + 0.12, corner_radius=0.05,
                          stroke_width=0).set_fill(DOOR_C, 0.95)
    bg.move_to(t)
    return VGroup(bg, t)


def door_dark(d: VGroup) -> VGroup:
    """Turn a door off ('no process, no door'). Returns the door."""
    d.rect.set_stroke(_S.GREY_DARK).set_fill(_S.GREY_DARK, 0.1)
    d.num.set_color(_S.GREY_DARK)
    return d


def process_box(command: str, pid: str = "1", width: float = 3.6, routes: list[str] | None = None) -> VGroup:
    """V-E1a: a BLUE-outline PROCESS box with a PID badge, a uvicorn strip and (optionally) a FastAPI
    card listing routes. Attributes: .frame, .pid, .uvicorn, .fastapi (or None)."""
    rows = [mono(command, 22, _S.WHITE)]
    uv = chip("uvicorn · holds the door, speaks HTTP", CONTAINER_C, size=20, mono_font=False, fill=0.15)
    rows.append(uv)
    fa = None
    if routes:
        lines = VGroup(*[mono(r, 20, _S.WHITE) for r in routes]).arrange(DOWN, buff=0.05, aligned_edge=LEFT)
        head = sans("FASTAPI · ROUTES", 18, CONTAINER_C)
        inner = VGroup(head, lines).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        bg = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.24, corner_radius=0.08,
                              stroke_color=CONTAINER_C, stroke_width=1.5).set_fill(CONTAINER_C, 0.08)
        bg.move_to(inner)
        fa = VGroup(bg, inner)
        rows.append(fa)
    inner = VGroup(*rows).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if inner.width > width - 0.4:
        inner.scale_to_fit_width(width - 0.4)
    frame = RoundedRectangle(width=width, height=inner.height + 0.6, corner_radius=0.1,
                             stroke_color=CONTAINER_C, stroke_width=2).set_fill(_S.BG, 0.0)
    inner.move_to(frame).shift(DOWN * 0.1)
    badge = chip(f"PID {pid}", CONTAINER_C, size=20, fill=0.3).next_to(frame.get_corner(UP + RIGHT), DOWN + LEFT, buff=0.08)
    tag = sans("PROCESS", 18, CONTAINER_C).next_to(frame.get_corner(UP + LEFT), DOWN + RIGHT, buff=0.1)
    g = VGroup(frame, tag, badge, inner)
    g.frame, g.pid, g.uvicorn, g.fastapi = frame, badge, uv, fa
    return g


def envelope(lines: list[str], size: float = 20, width: float | None = None, colors: dict[int, str] | None = None,
             fold_after: int | None = None) -> VGroup:
    """V-E1d: a WHITE paper envelope with monospace lines (request line, header stickers, body).
    `fold_after` = index of the last header line: a dashed fold is drawn under it (the blank line).
    Empty strings in `lines` are skipped (use fold_after instead). Attributes: .paper, .rows (dict index->Text)."""
    colors = colors or {}
    rows, keep = {}, []
    for i, s in enumerate(lines):
        if not s:
            continue
        t = mono(s, size, colors.get(i, _S.BG))
        rows[i] = t
        keep.append(t)
    body = VGroup(*keep).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    if width and body.width > width - 0.4:
        body.scale_to_fit_width(width - 0.4)
    paper = RoundedRectangle(width=(width or body.width + 0.4), height=body.height + 0.4, corner_radius=0.06,
                             stroke_color=_S.GREY, stroke_width=1.5).set_fill(ENVELOPE_C, 0.97)
    body.move_to(paper)
    g = VGroup(paper, body)
    if fold_after is not None and fold_after in rows:
        y = rows[fold_after].get_bottom()[1] - 0.06
        fold = DashedVMobject(Line([paper.get_left()[0] + 0.1, y, 0], [paper.get_right()[0] - 0.1, y, 0],
                                   color=_S.GREY, stroke_width=1.5), num_dashes=30)
        g.add(fold)
    g.paper, g.rows = paper, rows
    return g


def envelope_glyph(color: str = ENVELOPE_C, width: float = 0.42) -> VGroup:
    """A tiny envelope icon (rides on the YELLOW token or along a line)."""
    h = width * 0.66
    r = Rectangle(width=width, height=h, stroke_color=_S.GREY, stroke_width=1.2).set_fill(color, 1)
    flap = Polygon(r.get_corner(UP + LEFT), r.get_corner(UP + RIGHT), r.get_center() + DOWN * h * 0.1,
                   stroke_color=_S.GREY, stroke_width=1.2).set_fill(color, 1)
    return VGroup(r, flap)


def status_badge(code: str, text: str = "", size: float = 24) -> VGroup:
    """A stamped status badge: 2xx WHITE, 4xx/5xx RED."""
    color = ENVELOPE_C if code.strip().startswith("2") or code.strip().startswith("1") else ERR_C
    t = mono(f"{code} {text}".strip(), size, color)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.06,
                          stroke_color=color, stroke_width=3).set_fill(color, 0.12)
    bg.move_to(t)
    g = VGroup(bg, t).rotate(-0.06)
    g.bg, g.label = bg, t
    return g


def phone_book(entries: list[tuple[str, str]], title_: str = "phone book", size: float = 20,
               missing: str | None = None) -> VGroup:
    """V-E1e: a PINK phone book page: 'name → number' rows. `missing` adds a RED 'no page for X' row.
    Attributes: .rows (list), .title."""
    head = sans(title_.upper(), 18, DOOR_C)
    rows = [VGroup(mono(n, size, DOOR_C), mono("→", size, _S.GREY), mono(v, size, _S.WHITE)).arrange(RIGHT, buff=0.12)
            for n, v in entries]
    if missing:
        rows.append(VGroup(mono(missing, size, ERR_C), serif("no page", size, ERR_C)).arrange(RIGHT, buff=0.12))
    inner = VGroup(head, *rows).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.3, corner_radius=0.08,
                          stroke_color=DOOR_C, stroke_width=2).set_fill(_S.BG, 0.95)
    spine = Line(bg.get_corner(UP + LEFT) + RIGHT * 0.08, bg.get_corner(DOWN + LEFT) + RIGHT * 0.08,
                 color=DOOR_C, stroke_width=5)
    inner.move_to(bg).shift(RIGHT * 0.05)
    g = VGroup(bg, spine, inner)
    g.rows, g.title = rows, head
    return g


def person_glyph(color: str = ENVELOPE_C, scale: float = 1.0) -> VGroup:
    """A simple person (the café stranger, the porter, the bouncer): head + shoulders."""
    head = Circle(radius=0.14, stroke_color=color, stroke_width=2.5).set_fill(color, 0.2)
    body = Arc(radius=0.26, start_angle=0, angle=np.pi, stroke_color=color, stroke_width=2.5)
    body.next_to(head, DOWN, buff=0.04)
    return VGroup(head, body).scale(scale)


def porter(scale: float = 0.8) -> VGroup:
    """Docker's porter (GREY) with a tiny label."""
    p = person_glyph(_S.GREY, scale)
    return VGroup(p, sans("porter", 18, _S.GREY).next_to(p, DOWN, buff=0.05))


def bouncer(scale: float = 0.9) -> VGroup:
    """The WHITE bouncer who reads the Origin sticker."""
    p = person_glyph(ENVELOPE_C, scale)
    return VGroup(p, mono("Origin?", 18, ENVELOPE_C).next_to(p, DOWN, buff=0.05))


def padlock(color: str = ENVELOPE_C, size: float = 0.36) -> VGroup:
    """A WHITE padlock (the TLS seal)."""
    body = RoundedRectangle(width=size, height=size * 0.8, corner_radius=0.04, stroke_color=color,
                            stroke_width=2).set_fill(color, 0.85)
    shackle = Arc(radius=size * 0.3, start_angle=0, angle=np.pi, stroke_color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=0)
    return VGroup(body, shackle)


def coin(size: float = 0.24) -> VGroup:
    """A GOLD coin (money someone else spends)."""
    c = Circle(radius=size / 2, stroke_color=COST_C, stroke_width=2).set_fill(COST_C, 0.8)
    return VGroup(c, sans("$", 18, _S.BG).move_to(c))


def stamp(date: str, who: str, what: str, size: float = 20) -> VGroup:
    """A ribbon stamp: '49d9253 · 11-23 · Conny' in the person's colour (name only, never an e-mail)."""
    color = WHO_C.get(who, _S.GREY)
    return chip(f"{date} · {who} · {what}" if what else f"{date} · {who}", color, size=size, fill=0.12)


def milestone(label: str, dashed: bool = False, size: float = 20) -> VGroup:
    """A small GREY milestone chip ('M2 · 10-04'); dashed for M3 (the deleted service)."""
    c = chip(label, _S.GREY, size=size, fill=0.08)
    if dashed:
        c.bg.become(DashedVMobject(c.bg, num_dashes=20))
    return c


def deleted_stamp(size: float = 22) -> VGroup:
    """The RED 'deleted 11-26' stamp for the M3 Fargate task."""
    return status_badge("deleted", "11-26", size=size)


def inferred(note: str, size: float = 20) -> VGroup:
    """PURPLE INFERRED tag with its note."""
    return source_tag("inferred", note, size=size)


def see(ep: str, what: str = "", size: float = 18) -> VGroup:
    """A GREY 'see E6' chip."""
    return chip(f"see {ep}" + (f" · {what}" if what else ""), _S.GREY, size=size, mono_font=False, fill=0.06)


def course(text: str, size: float = 18) -> VGroup:
    """GREY 'Course version' tag, e.g. course('AC215 L4 · 22:56 Who can reach whom')."""
    return chip(f"Course version · {text}", _S.GREY, size=size, mono_font=False, fill=0.06)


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


def answer_card(answer: str, width: float = 7.5, size: float = 26, color: str = OK_C_) -> VGroup:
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


def code_lines(lines: list[str], header: str | None = None, size: float = 20, reformatted: bool = False,
               colors: dict[int, str] | None = None) -> VGroup:
    """Monospace code panel (≤ 12 lines) with an optional `path:lines` header and GREY 'reformatted' tag."""
    colors = colors or {}
    body = VGroup(*[mono(s, size, colors.get(i, _S.WHITE)) for i, s in enumerate(lines)]).arrange(
        DOWN, buff=0.08, aligned_edge=LEFT)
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


def mac_terminal(lines: list[str], width: float | None = None, size: float = 20,
                 colors: dict[int, str] | None = None) -> VGroup:
    """A terminal on 'your Mac' (title 'your Mac'); prefix commands with PROMPT yourself."""
    return terminal(lines, title="your Mac", width=width, size=size, colors=colors)


def double_line(a, b, color: str = DOOR_C, gap: float = 0.07, width: float = 3) -> VGroup:
    """A held-open line (V-R style): two parallel strokes from point a to point b."""
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    d = b - a
    n = np.array([-d[1], d[0], 0.0])
    n = n / (np.linalg.norm(n) or 1.0) * gap
    return VGroup(Line(a + n, b + n, color=color, stroke_width=width),
                  Line(a - n, b - n, color=color, stroke_width=width))


def hop_number(n: int, radius: float = 0.18) -> VGroup:
    """An ordinal hop number in a YELLOW circle."""
    c = Circle(radius=radius, stroke_color=QUESTION_C, stroke_width=2).set_fill(QUESTION_C, 0.9)
    return VGroup(c, sans(str(n), 18, _S.BG).move_to(c))


def web_box(width: float = 4.4, height: float = 2.6, with_library: bool = True) -> VGroup:
    """The BLUE `web` CONTAINER with a nested bridge process box and (optionally) the lighter-BLUE
    LIBRARY box 'voice agent'. Attributes: .outer, .bridge, .lib (or None)."""
    outer = tag_box("container", "web", None, CONTAINER_C, width=width, height=height, fill=0.06)
    bridge = tag_box("process", "server.py", "bridge", CONTAINER_C, width=width * 0.42, fill=0.12)
    lib = tag_box("library", "voice agent", None, LIB_C, width=width * 0.42, fill=0.12) if with_library else None
    inner = VGroup(bridge, lib).arrange(RIGHT, buff=0.2) if lib else VGroup(bridge)
    inner.move_to(outer.frame).shift(DOWN * 0.2)
    g = VGroup(outer, inner)
    g.outer, g.bridge, g.lib = outer, bridge, lib
    return g


def retrieve_box(width: float = 3.0, height: float | None = None, sub: str | None = "careonex-retrieve serve") -> VGroup:
    """The BLUE `retrieve` CONTAINER box (attributes as tag_box: .frame, .tag, .name, .sub)."""
    return tag_box("container", "retrieve", sub, CONTAINER_C, width=width, height=height, fill=0.06)


def fargate_task(width: float = 2.8) -> VGroup:
    """M3: a BLUE retrieve box inside a dashed ORANGE FARGATE TASK outline. Attributes: .outline, .box."""
    box = tag_box("container", "retrieve", "M3 copy", CONTAINER_C, width=width - 0.4, fill=0.06)
    outline = DashedVMobject(RoundedRectangle(width=width, height=box.height + 0.6, corner_radius=0.14,
                                              stroke_color=AWS_C_, stroke_width=2), num_dashes=40)
    outline.move_to(box).shift(UP * 0.12)
    lab = sans("FARGATE TASK", 18, AWS_C_).next_to(outline.get_top(), DOWN, buff=0.06)
    box.next_to(lab, DOWN, buff=0.08)
    g = VGroup(outline, lab, box)
    g.outline, g.box = outline, box
    return g


def aws_area(width: float = 4.0, height: float = 6.4) -> VGroup:
    """The dashed ORANGE AWS boundary (right third of V-A). Attributes: .frame, .label."""
    frame = DashedVMobject(RoundedRectangle(width=width, height=height, corner_radius=0.2,
                                            stroke_color=AWS_C_, stroke_width=2), num_dashes=60)
    lab = sans("AWS · us-east-1", 18, AWS_C_).next_to(frame.get_top(), DOWN, buff=0.12)
    g = VGroup(frame, lab)
    g.frame, g.label = frame, lab
    return g
