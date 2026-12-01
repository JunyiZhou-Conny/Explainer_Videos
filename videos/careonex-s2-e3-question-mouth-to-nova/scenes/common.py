"""Shared helpers for CareOneX S2 E3 'One question I: from your mouth to Nova'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips,
terminals and tags; this file adds the episode's colours, measured numbers and small reusable pieces:
the journey tracker, audio crates, JSON note cards, milestone stamps, a quick-check card, and the
nested `web` box (bridge + LIBRARY). Narration comes only from ../script.md (NARRATION["S04"][i]).
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UP, DashedVMobject, Line,  # noqa: E402
                   RoundedRectangle, Square, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import chip, mono, sans, serif, source_tag, tag_box  # noqa: E402
from explainer import style as _S  # noqa: E402
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ episode colours (BRIEF "Colours")
WEB_C = _S.BLUE            # the web container, the bridge, our code
LIB_C = "#9ADCEB"          # lighter BLUE: the careonex_voice LIBRARY, VoiceSession and its phone lines
LINE_C = _S.PINK           # doors / ports and held-open lines (/ws/voice, the Nova stream)
CRATE_C = _S.GREEN         # audio as bytes: sample dots and 1,024-byte crates
NOVA_C = _S.ORANGE         # Nova 2.5 Sonic on Bedrock, the AWS boundary, event frames
NOTE_C = _S.WHITE          # JSON notes / envelopes, clocks
QUESTION_C = _S.YELLOW     # the caller's question, ponder and quick-check cards
ERR_C = _S.RED             # errors, refusals, drops, "Unavailable"
COST_C = _S.GOLD           # money: Nova bills input for the whole session
GUESS = _S.PURPLE          # INFERRED
CONNY_C = "#9FB4FF"
MARCO_C = _S.TEAL
NADIR_C = _S.GOLD
WHO_C = {"Conny": CONNY_C, "Marco": MARCO_C, "Nadir": NADIR_C}

# ------------------------------------------------------------------ facts used on screen (BRIEF SOURCES)
COMMIT = "b75a300"
LINES = {"index.html": 87, "app.js": 317, "mic-worklet.js": 37, "style.css": 51, "server.py": 343,
         "careonex_voice": 3403}
AUDIO = {"mic_rate": 48000, "rate_up": 16000, "rate_down": 24000, "frame_samples": 512,
         "frame_bytes": 1024, "frame_ms": 32, "frames_per_s": 31.25, "bytes_per_s": 32000,
         "quantum": 128, "backlog_limit": 500000, "lead_ms": 55, "ready_timeout_s": 20,
         "poll_s": 0.12, "speech_wait_s": 0.07, "close_wait_s": 4.0}
NOVA = {"model": "amazon.nova-2-5-sonic", "voice": "matthew", "max_tokens": 256, "endpointing": "MEDIUM",
        "tools": ["lookup_program_info", "intake_next_question", "save_intake", "set_conversation_language"],
        "system_chars": 7944, "b64_chars": 1368, "event_bytes": 1519}
# The measured mock call (2026-11-30 scratch run, MEASURED): seconds after connect.
MOCK_TIMELINE = [(0.023, "101 · status · ready"), (0.626, "transcript (user) + tool running"),
                 (0.921, "6 × 3,200-byte beep frames"), (0.986, "transcript (assistant) + tool finished")]
READY_MOCK = ('{"type": "ready", "message": "Connected. You can speak now.", "provider": "fake",\n'
              ' "knowledge_mode": "rag", "input_sample_rate": 16000, "output_sample_rate": 16000}')
STATUS_MOCK = ('{"server_ready": true, "provider": "Scripted fake (mock mode)", "mock": true,\n'
               ' "knowledge_mode": "rag", "region": "us-east-1", "retrieval_configured": true,\n'
               ' "retrieval_running": true,\n'
               ' "message": "Local bridge ready. AWS access is checked when the conversation begins."}')
QUESTION = "What is the income limit for MLTSS in New Jersey?"

TRACKER_STOPS = ["mic", "worklet", "app.js", "/ws/voice", "bridge", "VoiceSession", "Nova", "retrieve: E4"]


# ------------------------------------------------------------------ small pieces
def tracker(active: int | str | None = None, size: float = 20) -> VGroup:
    """The season's journey tracker for this episode, for the top edge. `active` = index or label to light.
    The last stop (retrieve: E4) is always dashed and dim. Returns VGroup with .stops (list of chips)."""
    if isinstance(active, str):
        active = TRACKER_STOPS.index(active)
    stops = []
    for i, name in enumerate(TRACKER_STOPS):
        on = i == active
        c = chip(name, LINE_C if on else _S.GREY_DARK, size=size, fill=0.35 if on else 0.08)
        if name.startswith("retrieve"):
            c.bg.set_stroke(_S.GREY, opacity=0.5)
            c.label.set_opacity(0.5)
            c.bg.become(DashedVMobject(c.bg, num_dashes=24))
        stops.append(c)
    row = VGroup(*stops).arrange(RIGHT, buff=0.12)
    if row.width > 12.6:
        row.scale_to_fit_width(12.6)
    row.to_edge(UP, buff=0.18)
    row.stops = stops
    return row


def crate(label: str | None = None, color: str = CRATE_C, side: float = 0.32, flat: bool = False) -> VGroup:
    """A 1,024-byte audio crate (GREEN square). flat=True draws a silence crate (outline only)."""
    sq = Square(side_length=side, stroke_color=color, stroke_width=2).set_fill(color, 0.0 if flat else 0.55)
    g = VGroup(sq)
    if label:
        g.add(mono(label, 20, _S.WHITE).next_to(sq, DOWN, buff=0.08))
    return g


def note_card(text: str, size: float = 20, color: str = NOTE_C) -> VGroup:
    """A WHITE JSON note (a text frame / an event envelope) with monospace text."""
    t = mono(text, size, _S.WHITE)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.24, corner_radius=0.08,
                          stroke_color=color, stroke_width=1.8).set_fill(_S.BG, 0.95)
    bg.move_to(t)
    g = VGroup(bg, t)
    g.bg, g.label = bg, t
    return g


def stamp(date: str, who: str, what: str, size: float = 20) -> VGroup:
    """A milestone/authorship stamp: '10-19 · Marco · page + bridge' in the person's ribbon colour."""
    color = WHO_C.get(who, _S.GREY)
    return chip(f"{date} · {who} · {what}", color, size=size, mono_font=False, fill=0.12)


def inferred(note: str, size: float = 20) -> VGroup:
    """PURPLE INFERRED tag with its note."""
    return source_tag("inferred", note, size=size)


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


def door(label: str = "8765", height: float = 0.7) -> VGroup:
    """A PINK door (a port, season rule) with its number."""
    r = RoundedRectangle(width=0.42, height=height, corner_radius=0.05, stroke_color=LINE_C,
                         stroke_width=3).set_fill(LINE_C, 0.25)
    return VGroup(r, mono(label, 20, LINE_C).next_to(r, DOWN, buff=0.06))


def double_line(a, b, color: str = LINE_C, gap: float = 0.07, width: float = 3) -> VGroup:
    """A held-open line (V-R style): two parallel strokes from point a to point b."""
    import numpy as np
    a, b = np.array(a, dtype=float), np.array(b, dtype=float)
    d = b - a
    n = np.array([-d[1], d[0], 0.0])
    n = n / (np.linalg.norm(n) or 1.0) * gap
    return VGroup(Line(a + n, b + n, color=color, stroke_width=width),
                  Line(a - n, b - n, color=color, stroke_width=width))


def web_box(width: float = 5.0, height: float = 3.0, with_library: bool = True) -> VGroup:
    """The BLUE `web` CONTAINER with a nested bridge process box and (optionally) the lighter-BLUE
    LIBRARY box careonex_voice. Attributes: .outer, .bridge, .lib (or None), .door."""
    outer = tag_box("container", "web", "one Python process", WEB_C, width=width, height=height, fill=0.06)
    bridge = tag_box("process", "server.py", "bridge · FastAPI", WEB_C, width=width * 0.44, fill=0.12)
    lib = tag_box("library", "careonex_voice", "the voice agent", LIB_C, width=width * 0.44, fill=0.12) \
        if with_library else None
    inner = VGroup(bridge, lib).arrange(RIGHT, buff=0.2) if lib else VGroup(bridge)
    inner.move_to(outer.frame).shift(DOWN * 0.25)
    d = door().next_to(outer.frame, LEFT, buff=-0.21)
    g = VGroup(outer, inner, d)
    g.outer, g.bridge, g.lib, g.door = outer, bridge, lib, d
    return g


def code_lines(lines: list[str], header: str | None = None, size: float = 20, reformatted: bool = False) -> VGroup:
    """Monospace code panel (≤ 12 lines) with an optional `path:lines` header and GREY 'reformatted' tag."""
    body = VGroup(*[mono(s, size) for s in lines]).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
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
