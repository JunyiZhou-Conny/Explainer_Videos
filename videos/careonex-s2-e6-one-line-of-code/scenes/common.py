"""Shared helpers for CareOneX S2 E6 'One line of code'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips, panels,
laptop, terminal, sticky notes and tags. This file adds E6's colours (BRIEF "Colours"), the episode data (all
MEASURED or READ IN CODE at milestone4 @ b75a300, see ../BRIEF.md SOURCES) and the small pieces every scene of
this episode shares: the journey trackers, quick-check / answer cards, evidence tags, stamps and ribbon, GOLD coins,
PINK doors, GREEN layer slabs and WHITE settings strips, image crates, the kernel slab, VM houses, LIBRARY boxes,
FAKE twins, the Fargate task, light switches and health-probe ticks.

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"]; one `with self.voiceover(SAY[i])`
per SAY line, in order). Narration lives only in ../script.md.
"""

import datetime as _dt
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UL, UP, UR, Circle, DashedVMobject, Dot, Line, Polygon,  # noqa: E402
                   Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import (AWS_C, BAD_C, CODE_C, DATA_C, GUESS_C, OK_C, PEOPLE, QUERY_C, chip,  # noqa: E402
                          container, mark_ok, mono, sans, serif, tag_box, text_panel)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E6 colours (BRIEF "Colours")
CONT_C = CODE_C            # our containers (BLUE, tag CONTAINER). Never TEAL (Marco's lane colour).
LIB_C = "#9ADCEB"          # a library nested inside a container (voice agent in web, reranker in retrieve)
KERNEL_C = S.WHITE         # the shared kernel slab
VM_C = S.GREY              # VM houses; Docker Desktop's VM is a dashed GREY house
LAYER_C = DATA_C           # images, layers, lockfiles, S3 prefixes, ./data (GREEN)
STRIP_C = S.WHITE          # ENV / USER / WORKDIR / ENTRYPOINT / CMD settings strips (metadata, not files)
PORT_C = S.PINK            # ports, publish rules, service DNS names, the Compose network
QUESTION_C = QUERY_C       # the season's question token, quick-check and ponder cards (YELLOW)
PROBE_C = S.WHITE          # health-probe ticks (a failed probe RED)
SWITCH_C = S.WHITE         # profile light switches
MONEY_C = S.GOLD           # billed calls
ERR_C = BAD_C              # errors, near-misses, stale doc lines
CACHED_C = S.WHITE         # "CACHED" layers
REBUILD_C = S.ORANGE       # rebuilt layers shimmer
CONNY_C = PEOPLE["Junyi"]  # #9FB4FF, her lane on the ribbon
NADIR_C = PEOPLE["Nadir"]  # GOLD, his lane on the ribbon
WHO_C = {"Conny": CONNY_C, "Junyi": CONNY_C, "Nadir": NADIR_C, "Marco": PEOPLE["Marco"]}

# ------------------------------------------------------------------ episode data
QUESTION = "What is the income limit for MLTSS in New Jersey?"
REQUEST_BODY = ('{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5, '
                '"search_mode": "baseline", "program": "MLTSS"}')
MOCK_SCORES = [0.733, 0.6, 0.533, 0.533, 0.467]          # MEASURED (checks/mock_scores.py)
MOCK_PASSAGES = 14                                       # MEASURED (mock_corpus.json)
FIRST_PASSAGE = "New Jersey home-care program limits for 2026 (curated summary) > MLTSS"
ANSWER = "$2,982 per month for a single applicant"
BUCKET = "ac215-program-kb-<TEAM_ACCOUNT_ID>"
NETWORK = "<project>_default"
SOURCES_N = 25                                           # catalog rows (MEASURED, digest)

# Services by kind (ServiceTable rows), in compose/justfile order.
JOBS = ["data", "ingest", "extract", "chunk", "validate", "kb-sync"]
LONG_RUNNING = ["retrieve", "web"]
TESTS = ["voice-smoke"]
SERVICES = JOBS + LONG_RUNNING + TESTS                   # 9 services (MEASURED)
OLD_SERVICES = JOBS + ["retrieve", "voice", "web"]       # before 3fa3d40 (voice renamed voice-smoke 11-26)
IMAGES = ["data", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice-smoke", "web"]   # 8 (MEASURED)
IMAGE_OF = {s: f"careonex/{s}:local" for s in IMAGES}
IMAGE_OF["ingest"] = "careonex/data:local"               # ingest has no build: and reuses data's image
DEFAULT_ON = ["retrieve", "web"]
COUNTERS = [("9", "services"), ("8", "images"), ("2", "by default"), ("1", "service ever on AWS")]

# `docker compose [--profile X] config --services` (MEASURED 2026-11-30, Compose v5.7.1; sorted for the screen)
PROFILES = {
    "no profile": ["retrieve", "web"],
    "pipeline": ["chunk", "data", "extract", "ingest", "kb-sync", "retrieve", "validate", "web"],
    "smoke": ["retrieve", "voice-smoke", "web"],
    "*": sorted(SERVICES),
}
PROFILE_CMD = {
    "no profile": "docker compose config --services",
    "pipeline": "docker compose --profile pipeline config --services",
    "smoke": "docker compose --profile smoke config --services",
    "*": "docker compose --profile '*' config --services",
}
MOCK_CMD = "docker compose -f docker-compose.yml -f docker-compose.mock.yml config --services"

# depends_on chain walked back from kb-sync (MEASURED from the rendered JSON)
DEPENDS_CHAIN = ["kb-sync", "validate", "chunk", "extract", "ingest", "data"]

# S10 relay: (runner, reads tray, writes tray). None = no tray.
RELAY = [("data", None, "bucket"), ("ingest", None, "raw/"), ("extract", "raw/", "text/"),
         ("chunk", "text/", "chunks/"), ("validate", "chunks/", "./data/<date>/ report"),
         ("kb-sync", "chunks/", "config/knowledge-base.json")]
TRAYS = ["raw/", "text/", "chunks/", "config/"]

# Lockfiles (MEASURED `wc -l`, 12,458 lines in all) and package counts (MEASURED grep -c '[[package]]').
LOCK_LINES = {"kb-sync": 291, "voice": 595, "chunk": 841, "data": 845, "validate": 845, "web": 1159,
              "extract": 1231, "retrieve": 1467, "tests/integration": 2162, "reranker": 2822, "tests/system": 200}
LOCK_TOTAL = 12458
assert sum(LOCK_LINES.values()) == LOCK_TOTAL
LOCK_GROUPS = [("7 service folders with their own image", ["data", "extract", "chunk", "validate", "kb-sync",
                                                           "retrieve", "voice"], LAYER_C),
               ("web: shares one image with voice's code", ["web"], CONT_C),
               ("reranker: no container", ["reranker"], S.GREY),
               ("2 test folders", ["tests/integration", "tests/system"], S.GREY_DARK)]
PACKAGES = {"chunk": 30, "extract": 45, "web": 47, "retrieve": 68, "reranker": 98}

# Image sizes, M2 snapshot 2026-10-20 (TEAM NOTES, docs/milestone2/running-instances.md): 317–740 MB.
IMAGE_MB_RANGE = (317, 740)

# ------------------------------------------------------------------ code on screen (b75a300, verbatim)
DATA_DOCKERFILE = """# syntax=docker/dockerfile:1.7
FROM python:3.12-slim AS runtime

# uv for reproducible installs from uv.lock
COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv

ENV UV_COMPILE_BYTECODE=1 \\
    UV_LINK_MODE=copy \\
    UV_PROJECT_ENVIRONMENT=/opt/venv \\
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dependencies first so they cache independently of source changes
COPY pyproject.toml uv.lock README.md ./
RUN --mount=type=cache,target=/root/.cache/uv \\
    uv sync --frozen --no-dev --no-install-project

COPY careonex_data ./careonex_data
COPY catalog ./catalog
RUN --mount=type=cache,target=/root/.cache/uv \\
    uv sync --frozen --no-dev

# Non-root user; /data is where snapshot manifests land (mount it)
RUN useradd --create-home --uid 1000 app \\
    && mkdir -p /data \\
    && chown -R app:app /app /data
USER app

ENV PATH="/opt/venv/bin:$PATH" \\
    CAREONEX_CATALOG=/app/catalog/ragfile_list.csv \\
    CAREONEX_DATA_DIR=/data \\
    AWS_DEFAULT_REGION=us-east-1

ENTRYPOINT ["careonex-data"]
CMD ["status"]"""
DATA_LINES = DATA_DOCKERFILE.split("\n")                 # DATA_LINES[n - 1] is line n
assert len(DATA_LINES) == 36

CHUNK_DOCKERFILE = """# syntax=docker/dockerfile:1.7
FROM python:3.12-slim AS runtime
COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PROJECT_ENVIRONMENT=/opt/venv PYTHONUNBUFFERED=1
WORKDIR /app
COPY pyproject.toml uv.lock README.md ./
RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev --no-install-project
COPY careonex_chunk ./careonex_chunk
RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev
RUN useradd --create-home --uid 1000 app && mkdir -p /data && chown -R app:app /app /data
USER app
ENV PATH="/opt/venv/bin:$PATH" CAREONEX_DATA_DIR=/data AWS_DEFAULT_REGION=us-east-1
ENTRYPOINT ["careonex-chunk"]
CMD ["run"]"""
CHUNK_LINES = CHUNK_DOCKERFILE.split("\n")
assert len(CHUNK_LINES) == 14

# Short labels for the V-G LayerStack, bottom-up: (label, kind) with kind "slab" (files) or "strip" (settings).
CHUNK_STACK = [("FROM python:3.12-slim", "slab"), ("COPY uv", "slab"), ("ENV … / WORKDIR /app", "strip"),
               ("COPY pyproject.toml uv.lock README.md", "slab"), ("uv sync --no-install-project", "slab"),
               ("COPY careonex_chunk", "slab"), ("uv sync", "slab"), ("useradd app … chown", "slab"),
               ("USER / ENV / ENTRYPOINT / CMD", "strip")]
CHUNK_THICK = 4          # index of the thick dependency install ("≈ 30 packages")
CHUNK_BREAK_CODE = 5     # editing chunker.py breaks here: 4 slabs + lower strip CACHED, 3 slabs rebuilt
CHUNK_BREAK_LOCK = 3     # editing uv.lock breaks here
WEB_STACK = [("FROM python:3.12-slim", "slab"), ("COPY uv", "slab"), ("ENV … / WORKDIR /app", "strip"),
             ("COPY voice", "slab"), ("COPY web", "slab"), ("uv sync", "slab"), ("useradd app … chown", "slab"),
             ("USER / ENV / EXPOSE / CMD", "strip")]
WEB_BREAK_JS = 4         # editing src/web/static/app.js breaks at COPY web; the one uv sync sits above it
WEB_MIDDLE = ["COPY voice ./voice", "COPY web ./web", "WORKDIR /app/web",
              "RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev"]   # src/web/Dockerfile:7-10

JUST_RUN = [f"docker compose --profile pipeline run --rm --no-deps {s}" for s in JOBS]   # justfile:41-46
JUST_UP = ['@aws sts get-caller-identity --profile "${AWS_PROFILE:-careonex-team}" > /dev/null || '
           '{ echo "Sign in first: aws sso login --profile careonex-team"; exit 1; }',
           "docker compose up --build --wait retrieve web",
           '@echo "UI:  http://localhost:8765"',
           '@echo "API: http://localhost:8080/docs"',
           '@echo "Logs: docker compose logs -f    Stop: just down"']                   # justfile:12-18
JUST_DEMO = ["docker compose -f docker-compose.yml -f docker-compose.mock.yml up --build --wait",
             '@echo "Mock mode. UI: http://localhost:8765  API: http://localhost:8080/docs"',
             '@echo "Stop: just down"']                                                   # justfile:24-28
MOCK_YAML = ["services:",
             "  retrieve:",
             "    environment:",
             '      CAREONEX_MOCK: "1"',
             "      CAREONEX_RETRIEVE_RERANK: none",
             "    volumes: !reset []",
             "  web:",
             "    environment:",
             '      CAREONEX_MOCK: "1"',
             "      CAREONEX_VOICE_PROVIDER: fake",
             "      CAREONEX_KNOWLEDGE_MODE: rag",
             "    volumes: !reset []"]                                                    # docker-compose.mock.yml:10-21
MOCK_HEADER = ("# CAREONEX_MOCK=1 is set here and nowhere else, so a stray value\n"
               "# in someone's .env never changes `just up`.")                            # docker-compose.mock.yml:7
RETRIEVE_SERVICE = ["retrieve:",
                    "  build: ./src/retrieve",
                    "  image: careonex/retrieve:local",
                    "  environment:",
                    "    <<: *aws-env",
                    "    CAREONEX_KB_ID: ${CAREONEX_KB_ID:-}",
                    "  <<: *mounts",
                    "  ports:",
                    '    - "127.0.0.1:8080:8080"',
                    "  healthcheck: { … /health …,",
                    "    interval: 5s, timeout: 3s, retries: 10 }",
                    '  command: ["serve"]']                                                 # docker-compose.yml:94-110 (condensed)
TRIPWIRE = 'RuntimeError("CAREONEX_MOCK=1: mock mode must not create an AWS session")'      # config.py:23
RIBBON_COMMITS = {"3fa3d40": ("11-23", "Conny", "profiles"), "49d9253": ("11-23", "Conny", "web health check, 127.0.0.1"),
                  "e1c28af": ("11-23", "Conny", "mock file + just demo"), "07349cc": ("11-26", "Conny", "voice → voice-smoke"),
                  "56d9958": ("10-04", "Nadir", "retrieve health check"), "804cb13": ("10-19", "Nadir", "src/ layout, web"),
                  "bd8d8ce": ("10-19", "Nadir", "just run --no-deps")}

# ------------------------------------------------------------------ journey trackers
TRACK_P1 = ["editor", "build context", "layer", "image", "container", "network", "door", "curl"]
TRACK_P2 = ["just up", "sign-in check", "build", "network", "retrieve healthy", "web healthy", "page"]
TRACK_P2_DEMO = ["just demo", "mock sheet", "build", "network", "retrieve healthy", "web healthy", "page"]


def tracker(stops: list[str], active: int | str | None = None, done_through: int | None = None,
            size: float = 18) -> VGroup:
    """The journey strip for the top edge. `active` (index or label) is lit PINK; stops up to `done_through` are
    drawn GREY-filled (already passed). Returns VGroup with .stops (list of chips) and .arrows."""
    if isinstance(active, str):
        active = stops.index(active)
    chips, arrows = [], []
    for i, name in enumerate(stops):
        on = i == active
        passed = done_through is not None and i <= done_through and not on
        c = chip(name, PORT_C if on else (S.GREY if passed else S.GREY_DARK), size=size,
                 fill=0.35 if on else (0.18 if passed else 0.06))
        chips.append(c)
    row = VGroup()
    for i, c in enumerate(chips):
        row.add(c)
    row.arrange(RIGHT, buff=0.28)
    for a, b in zip(chips, chips[1:]):
        ar = Line(a.get_right() + RIGHT * 0.03, b.get_left() + LEFT * 0.03, color=S.GREY_DARK, stroke_width=2)
        arrows.append(ar)
    g = VGroup(row, *arrows)
    if g.width > 12.6:
        g.scale_to_fit_width(12.6)
    g.to_edge(UP, buff=0.15)
    g.stops, g.arrows = chips, arrows
    return g


# ------------------------------------------------------------------ cards and tags
def quick_check(question: str, width: float = 7.5, size: float = 26) -> VGroup:
    """A YELLOW quick-check card (no timer). Swap the answer in with answer_card()."""
    head = sans("QUICK CHECK", 20, QUESTION_C)
    body = serif(question, size)
    inner = VGroup(head, body).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    if inner.width > width - 0.4:
        inner.scale_to_fit_width(width - 0.4)
    bg = RoundedRectangle(width=inner.width + 0.4, height=inner.height + 0.36, corner_radius=0.12,
                          stroke_color=QUESTION_C, stroke_width=2).set_fill(S.BG, 0.96)
    inner.move_to(bg)
    g = VGroup(bg, inner)
    g.bg, g.body = bg, body
    return g


def answer_card(answer: str, width: float = 7.5, size: float = 26, color: str = OK_C) -> VGroup:
    """The answer to a quick check or ponder (GREEN outline). Multi-line: pass '\\n' in `answer`."""
    body = serif(answer, size)
    if body.width > width - 0.4:
        body.scale_to_fit_width(width - 0.4)
    bg = RoundedRectangle(width=body.width + 0.4, height=body.height + 0.32, corner_radius=0.12,
                          stroke_color=color, stroke_width=2).set_fill(S.BG, 0.96)
    body.move_to(bg)
    g = VGroup(bg, body)
    g.bg, g.body = bg, body
    return g


EVIDENCE = {"code": "READ IN CODE", "notes": "TEAM NOTES", "measured": "MEASURED", "inferred": "INFERRED",
            "live": "CAPTURED LIVE", "illustration": "ILLUSTRATION"}


def evidence_tag(kind: str, note: str | None = None, size: float = 20) -> VGroup:
    """Like the kit's source_tag, plus "live" and "illustration". INFERRED is PURPLE and filled."""
    color = GUESS_C if kind == "inferred" else S.GREY
    t = sans(EVIDENCE[kind], size, color)
    bg = RoundedRectangle(width=t.width + 0.26, height=t.height + 0.18, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5).set_fill(color, 0.12 if kind == "inferred" else 0.0)
    bg.move_to(t)
    g = VGroup(bg, t)
    if note:
        g.add(serif(note, size + 2, color if kind == "inferred" else S.GREY).next_to(bg, RIGHT, buff=0.15))
    return g


def inferred(note: str | None = None, size: float = 20) -> VGroup:
    return evidence_tag("inferred", note, size)


def course_tag(text: str, size: float = 20) -> VGroup:
    """GREY "Course version: AC215 L2 18:47" chip for the top-right corner (.to_corner(UR, buff=0.35))."""
    t = sans(f"Course version: {text}", size, S.GREY)
    if t.width > 6.0:
        t.scale_to_fit_width(6.0)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2)
    bg.move_to(t)
    return VGroup(bg, t)


def see_chips(*eps: str, size: float = 20) -> VGroup:
    """GREY "see E8 · E7" chips; place with .to_corner(DR, buff=0.3)."""
    return VGroup(sans("see", size, S.GREY), *[chip(e, S.GREY, size=size) for e in eps]).arrange(RIGHT, buff=0.12)


def born_on(date: str, who: str, what: str, size: float = 20) -> VGroup:
    """Authorship / born-on chip: '11-23 · Conny · profiles' in the person's ribbon colour."""
    return chip(f"{date} · {who} · {what}", WHO_C.get(who, S.GREY), size=size, mono_font=False, fill=0.12)


def stamp(label: str, color: str = ERR_C, size: float = 26, angle: float = 0.18) -> VGroup:
    """A rubber stamp ("11-22", "illustration", "deleted 11-26"): bold text in a double outline, slightly rotated."""
    t = sans(label.upper(), size, color, weight="BOLD")
    r1 = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.06, stroke_color=color,
                          stroke_width=3.5)
    r2 = RoundedRectangle(width=t.width + 0.55, height=t.height + 0.45, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5)
    r1.move_to(t)
    r2.move_to(t)
    return VGroup(r2, r1, t).rotate(angle)


def coin(radius: float = 0.14) -> VGroup:
    """A GOLD coin (a billed call)."""
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    return VGroup(c, sans("$", 16, S.BG).move_to(c))


# ------------------------------------------------------------------ the calendar ribbon (ET dates, 2026)
RIBBON_START = _dt.date(2026, 10, 1)
RIBBON_END = _dt.date(2026, 12, 1)


def _d(mmdd: str) -> _dt.date:
    m, d = (int(x) for x in mmdd.split("-"))
    return _dt.date(2026, m, d)


def date_x(mmdd: str, x0: float = -6.2, x1: float = 6.2) -> float:
    span = (RIBBON_END - RIBBON_START).days
    return x0 + (x1 - x0) * (_d(mmdd) - RIBBON_START).days / span


def ribbon(y: float = -3.2, x0: float = -6.2, x1: float = 6.2, lanes: bool = True, size: float = 18,
           cursor: str = "11-22") -> VGroup:
    """Simplified CalendarRibbon 10-01 → 12-01: a GREY line with labels, optional two thin lanes above it (Nadir
    GOLD, Conny #9FB4FF; .lane[who] is a Line), a YELLOW cursor triangle (.cursor; move it to .cursor_at(mmdd)).
    .x(mmdd) gives a date's x. Use .blink(who, mmdd, label) to get a small lane flag to FadeIn."""
    g = VGroup()
    base = Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=2.5)
    g.add(base)
    for lab in ("10-04", "10-19", "11-23", "12-01"):
        g.add(mono(lab, size, S.GREY).move_to([date_x(lab, x0, x1), y - 0.28, 0]))
    g.lane = {}
    if lanes:
        for i, who in enumerate(("Nadir", "Conny")):
            ly = y + 0.22 + 0.16 * i
            ln = Line([x0, ly, 0], [x1, ly, 0], color=WHO_C[who], stroke_width=1.5, stroke_opacity=0.5)
            g.lane[who] = ln
            g.add(ln)
    cur = Polygon([0, 0, 0], [-0.11, -0.18, 0], [0.11, -0.18, 0], stroke_width=0).set_fill(QUESTION_C, 1)
    g.cursor_y = y - 0.02
    cur.move_to([date_x(cursor, x0, x1), g.cursor_y - 0.09, 0])
    g.cursor = cur
    g.add(cur)
    g.x = lambda mmdd: date_x(mmdd, x0, x1)
    g.cursor_at = lambda mmdd: [date_x(mmdd, x0, x1), g.cursor_y - 0.09, 0]

    def blink(who: str, mmdd: str, label: str) -> VGroup:
        ly = g.lane[who].get_center()[1] if who in g.lane else y + 0.3
        dot = Dot([date_x(mmdd, x0, x1), ly, 0], radius=0.07, color=WHO_C.get(who, S.GREY))
        t = mono(label, size, WHO_C.get(who, S.GREY)).next_to(dot, UP, buff=0.08)
        return VGroup(dot, t)

    g.blink = blink
    return g


# ------------------------------------------------------------------ ports, doors, names
def door(label: str = "8080", height: float = 0.6, size: float = 20) -> VGroup:
    """A PINK door (a port) with its number below."""
    r = RoundedRectangle(width=0.38, height=height, corner_radius=0.05, stroke_color=PORT_C,
                         stroke_width=3).set_fill(PORT_C, 0.25)
    g = VGroup(r, mono(label, size, PORT_C).next_to(r, DOWN, buff=0.06))
    g.frame = r
    return g


def name_tag(label: str, size: float = 20) -> VGroup:
    """A PINK name tag ("retrieve:8080", "127.0.0.1:8765")."""
    return chip(label, PORT_C, size=size, fill=0.15)


def publish_rule(host_ip: str = "127.0.0.1", host_port: str = "8080", cont_port: str = "8080",
                 size: float = 26) -> VGroup:
    """The publish rule split into three PINK tokens: .ip · .host · .cont (captions under each)."""
    parts = [(host_ip, "laptop address"), (host_port, "laptop door"), (cont_port, "container door")]
    toks = []
    for val, cap in parts:
        t = chip(val, PORT_C, size=size, fill=0.15)
        c = serif(cap, 20, S.GREY).next_to(t, DOWN, buff=0.1)
        toks.append(VGroup(t, c))
    colons = [mono(":", size, PORT_C) for _ in range(2)]
    row = VGroup(toks[0], colons[0], toks[1], colons[1], toks[2]).arrange(RIGHT, buff=0.12, aligned_edge=UP)
    for c, t in zip(colons, (toks[0], toks[1])):
        c.match_y(t[0])
    row.ip, row.host, row.cont = toks
    return row


# ------------------------------------------------------------------ boxes
def svc(name: str, sub: str | None = None, width: float = 2.2, height: float | None = None, **kw) -> VGroup:
    """A BLUE CONTAINER card for one of our services."""
    kw.setdefault("name_size", 24)
    kw.setdefault("sub_size", 18)
    return container(name, sub, width=width, height=height, **kw)


def library_box(name: str, sub: str | None = None, **kw) -> VGroup:
    """A lighter-BLUE box tagged LIBRARY, to nest inside a container (never its own CONTAINER tag)."""
    kw.setdefault("width", 2.0)
    kw.setdefault("name_size", 20)
    kw.setdefault("sub_size", 18)
    return tag_box("library", name, sub, LIB_C, **kw)


def aws_box(name: str, sub: str | None = None, **kw) -> VGroup:
    """ORANGE AWS box with tag AWS."""
    kw.setdefault("width", 2.4)
    kw.setdefault("name_size", 20)
    kw.setdefault("sub_size", 18)
    return tag_box("aws", name, sub, AWS_C, **kw)


def dashed_outline(mob, color: str = AWS_C, buff: float = 0.15, num_dashes: int = 50,
                   corner_radius: float = 0.15, stroke_width: float = 2.5) -> VGroup:
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=corner_radius,
                         stroke_color=color, stroke_width=stroke_width).move_to(mob)
    return DashedVMobject(r, num_dashes=num_dashes)


def fake_twin(box: VGroup, label: str = "FAKE", sub: str | None = None) -> VGroup:
    """A dashed copy of a box's outline in the same colour, tagged FAKE, placed over the original."""
    frame = box.frame if hasattr(box, "frame") else box[0]
    color = frame.get_stroke_color()
    d = DashedVMobject(frame.copy().set_fill(opacity=0), num_dashes=40).set_stroke(color, 2.5)
    lab = sans(label, 18, color).next_to(d.get_top(), DOWN, buff=0.12)
    g = VGroup(d, lab)
    if sub:
        g.add(serif(sub, 20, color).next_to(lab, DOWN, buff=0.08))
    g.move_to(box)
    return g


def fargate_task(name: str = "retrieve", width: float = 2.4, height: float = 1.1) -> VGroup:
    """BLUE container inside a dashed ORANGE outline "FARGATE TASK (microVM)" + PURPLE INFERRED tag.
    .box is the container, .outline the dashed frame, .tag the INFERRED tag."""
    box = svc(name, None, width=width, height=height)
    out = dashed_outline(box, AWS_C, buff=0.2)
    lab = sans("FARGATE TASK (microVM)", 18, AWS_C).next_to(out, UP, buff=0.06).align_to(out, LEFT)
    tag = inferred(size=18).next_to(out, DOWN, buff=0.1).align_to(out, LEFT)
    g = VGroup(out, box, lab, tag)
    g.box, g.outline, g.tag = box, out, tag
    return g


def kernel_slab(width: float = 8.0, height: float = 0.38, label: str = "Linux kernel", size: float = 22) -> VGroup:
    """The WHITE foundation slab every container stands on."""
    r = Rectangle(width=width, height=height, stroke_color=KERNEL_C, stroke_width=2).set_fill(KERNEL_C, 0.85)
    t = sans(label, size, S.BG).move_to(r)
    g = VGroup(r, t)
    g.frame, g.label = r, t
    return g


def vm_house(label: str = "VM", width: float = 2.2, height: float = 1.6, dashed: bool = False,
             size: float = 20, kernel: bool = True) -> VGroup:
    """A GREY house (a VM): walls + roof + its own WHITE kernel foundation. dashed=True for Docker Desktop's VM.
    .body is the wall rectangle, .foundation the kernel slab, .label the caption above the roof."""
    body = Rectangle(width=width, height=height, stroke_color=VM_C, stroke_width=2.5)
    roof = Polygon(body.get_corner(UL), body.get_top() + UP * 0.45, body.get_corner(UR), stroke_color=VM_C,
                   stroke_width=2.5)
    parts = [body, roof]
    if dashed:
        parts = [DashedVMobject(body, num_dashes=max(30, int(2 * (width + height) * 4))),
                 DashedVMobject(roof, num_dashes=24)]
    g = VGroup(*parts)
    lab = sans(label, size, VM_C).next_to(roof, UP, buff=0.08)
    g.add(lab)
    found = None
    if kernel:
        found = kernel_slab(width=width - 0.2, height=0.22, label="kernel", size=16)
        found.move_to(body.get_bottom() + UP * 0.2)
        g.add(found)
    g.body, g.roof, g.foundation, g.label = body, roof, found, lab
    return g


def crate(name: str, width: float = 2.0, height: float = 0.9, size: float = 18, glow: bool = False) -> VGroup:
    """A GREEN image crate with a tag sticky note (`careonex/retrieve:local`). .frame, .label."""
    r = RoundedRectangle(width=width, height=height, corner_radius=0.06, stroke_color=LAYER_C,
                         stroke_width=4 if glow else 2.5).set_fill(LAYER_C, 0.25 if glow else 0.12)
    slats = VGroup(*[Line(r.get_left() + RIGHT * 0.1 + UP * dy, r.get_right() + LEFT * 0.1 + UP * dy,
                          color=LAYER_C, stroke_width=1, stroke_opacity=0.5) for dy in (-0.15, 0.15)])
    t = mono(name, size, S.WHITE)
    if t.width > width - 0.2:
        t.scale_to_fit_width(width - 0.2)
    t.move_to(r)
    g = VGroup(r, slats, t)
    g.frame, g.label = r, t
    return g


def slab(label: str, width: float = 5.0, height: float = 0.42, size: float = 20, thick: bool = False) -> VGroup:
    """A GREEN layer slab (one filesystem-changing instruction). thick=True doubles the height (the big install).
    .frame, .label. Mark it with cached(), rebuilt() or changed()."""
    h = height * (1.8 if thick else 1.0)
    r = RoundedRectangle(width=width, height=h, corner_radius=0.05, stroke_color=LAYER_C,
                         stroke_width=2).set_fill(LAYER_C, 0.45)
    t = mono(label, size, S.WHITE)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame, g.label, g.kind = r, t, "slab"
    return g


def strip(label: str, width: float = 5.0, height: float = 0.26, size: float = 18) -> VGroup:
    """A thin WHITE settings strip (ENV / USER / WORKDIR / ENTRYPOINT / CMD: metadata, not files)."""
    r = Rectangle(width=width, height=height, stroke_color=STRIP_C, stroke_width=1.5).set_fill(STRIP_C, 0.15)
    t = mono(label, size, S.WHITE)
    if t.height > height - 0.04:
        t.scale_to_fit_height(height - 0.04)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame, g.label, g.kind = r, t, "strip"
    return g


def layer_stack(spec: list[tuple[str, str]], width: float = 5.0, thick: int | None = None, size: float = 20,
                buff: float = 0.06) -> VGroup:
    """Build a stack BOTTOM-UP from [(label, "slab"|"strip"), …]. Returns VGroup with .layers (index 0 = bottom)."""
    layers = []
    for i, (lab, kind) in enumerate(spec):
        m = slab(lab, width=width, size=size, thick=(i == thick)) if kind == "slab" else strip(lab, width=width,
                                                                                                size=size - 2)
        layers.append(m)
    g = VGroup(*reversed(layers)).arrange(DOWN, buff=buff)    # top of the screen = last layer
    g.layers = layers
    return g


def cached(layer: VGroup) -> VGroup:
    """Return a small WHITE 'CACHED' label placed at the layer's right edge (FadeIn it; also dim the slab)."""
    return sans("CACHED", 16, CACHED_C).next_to(layer.frame, RIGHT, buff=0.12)


def rebuilt(layer: VGroup) -> VGroup:
    """Return an ORANGE 'rebuilt' label with a small clock glyph for the layer's right edge."""
    clock = Circle(radius=0.1, stroke_color=REBUILD_C, stroke_width=2)
    hand = Line(clock.get_center(), clock.get_center() + UP * 0.07, color=REBUILD_C, stroke_width=2)
    g = VGroup(VGroup(clock, hand), sans("rebuilt", 16, REBUILD_C)).arrange(RIGHT, buff=0.08)
    return g.next_to(layer.frame, RIGHT, buff=0.12)


def changed(layer: VGroup) -> RoundedRectangle:
    """A RED outline around the first layer whose inputs changed."""
    f = layer.frame
    return RoundedRectangle(width=f.width + 0.12, height=f.height + 0.12, corner_radius=0.07, stroke_color=ERR_C,
                            stroke_width=4).move_to(f)


# ------------------------------------------------------------------ switches and probes
def light_switch(label: str, on: bool = False, size: float = 20) -> VGroup:
    """A WHITE light switch with a label under it. .plate, .lever, .label; flip with switch_lever(sw, on)."""
    plate = RoundedRectangle(width=0.5, height=0.8, corner_radius=0.08, stroke_color=SWITCH_C, stroke_width=2)
    lever = RoundedRectangle(width=0.24, height=0.3, corner_radius=0.05, stroke_width=0).set_fill(
        SWITCH_C, 0.95 if on else 0.35)
    lever.move_to(plate.get_center() + (UP if on else DOWN) * 0.17)
    lab = mono(label, size, S.WHITE).next_to(plate, DOWN, buff=0.1)
    g = VGroup(plate, lever, lab)
    g.plate, g.lever, g.label = plate, lever, lab
    return g


def lever_target(sw: VGroup, on: bool) -> RoundedRectangle:
    """The lever as it looks when flipped: `self.play(Transform(sw.lever, lever_target(sw, True)))`."""
    t = sw.lever.copy().set_fill(SWITCH_C, 0.95 if on else 0.35)
    return t.move_to(sw.plate.get_center() + (UP if on else DOWN) * 0.17)


def probe_tick(ok: bool = True, size: float = 0.22) -> VGroup:
    """A health-probe tick: WHITE heartbeat with a ✓ (ok) or a RED one with ✗."""
    color = PROBE_C if ok else ERR_C
    beat = Line([-size, 0, 0], [size, 0, 0], color=color, stroke_width=2)
    peak = Polygon([-size * 0.3, 0, 0], [0, size, 0], [size * 0.3, 0, 0], stroke_color=color, stroke_width=2)
    g = VGroup(beat, peak)
    from careonex_kit import mark_bad
    mark = mark_ok(size * 0.9, color=OK_C) if ok else mark_bad(size * 0.7)
    mark.next_to(g, UP, buff=0.04)
    g.add(mark)
    return g


def counter_row(items=COUNTERS, size: float = 26) -> VGroup:
    """The '9 services · 8 images · 2 by default · 1 service ever on AWS' strip; .nums[i] are the big numbers."""
    cells, nums = [], []
    for n, lab in items:
        num = sans(n, size + 10, S.WHITE, weight="BOLD")
        t = serif(lab, size - 4, S.GREY)
        cells.append(VGroup(num, t).arrange(RIGHT, buff=0.12))
        nums.append(num)
    row = VGroup(*cells).arrange(RIGHT, buff=0.5)
    if row.width > 12.4:
        row.scale_to_fit_width(12.4)
    row.nums = nums
    return row


def file_tree(entries: list[str], size: float = 20, color: str = S.GREY) -> VGroup:
    """A GREY monospace file tree, one entry per row (e.g. ['src/', '  chunk/', …]). .rows[i]."""
    return text_panel(entries, size=size, color=color, border=S.GREY_DARK)


SRC_TREE = ["src/", "  chunk/", "  data/", "  extract/", "  kb-sync/", "  reranker/", "  retrieve/", "  validate/",
            "  voice/", "  web/", "  .dockerignore"]
DOCKERIGNORE = ["**/.venv", "**/__pycache__", "**/.pytest_cache", "**/*.pyc", "**/tests", "**/data", "**/*.wav"]
