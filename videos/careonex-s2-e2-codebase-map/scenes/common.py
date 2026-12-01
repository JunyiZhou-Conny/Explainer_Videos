"""Shared helpers for CareOneX S2 E2 '21,154 lines: what every folder is for, and how it grew'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, laptop, terminal,
what_is() cards and the system map. This file adds E2's colours (BRIEF "Colours"), the episode data (every number is
MEASURED at b75a300 in the BRIEF; groupings are INFERRED there) and small drawing helpers the scenes share: the
calendar ribbon, evidence / course tags, "see E*n*" chips, stamps, the code treemap, hatched test strips, git-graph
dots, person dots and a stepped bar chart.

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"])
Script scene ids: the BRIEF's S04b is S05 here; brief S05..S13 are S06..S14.
"""

import datetime as _dt
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UP, Circle, DashedVMobject, Dot, Line, Polygon,  # noqa: E402
                   Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import (AWS_C, BAD_C, CODE_C, DATA_C, GUESS_C, OK_C, PEOPLE, QUERY_C, chip,  # noqa: E402
                          mono, sans, serif)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E2 colours (BRIEF "Colours")
LIVE_C = CODE_C            # answer a caller (BLUE); parts that sleep on a call: same colour at SLEEP_OP
SLEEP_OP = 0.35
BUILD_C = DATA_C           # build the library (GREEN)
MEASURE_C = "#7F9CB8"      # measure and improve (GREY-BLUE, the E0 choice)
MEASURE_LIGHT_C = "#A9BCD0"  # retrieve's evaluation slice (lighter GREY-BLUE)
OTHER_C = S.GREY           # docs page, root config
TEST_C = S.WHITE           # hatched test strips
ROUTE_C = S.PINK           # request path, switchboard tracks (default solid, experiments dashed)
LIB_C = "#9ADCEB"          # a library nested inside a container (voice inside web)
STALE_C = BAD_C            # stale doc lines, "deleted", "not merged" tick
SOFT_AMBER = S.YELLOW      # plan-vs-git difference: kit YELLOW at 60 % opacity, never RED
SOFT_AMBER_OP = 0.6
SEPIA_C = "#B59B7A"        # season-1 flashback cards
CLAUDE_C = S.WHITE         # "Claude" author lane: WHITE dashed outline
PERSON_C = {"Nadir": PEOPLE["Nadir"], "Conny": PEOPLE["Junyi"], "Marco": PEOPLE["Marco"],
            "Helen": PEOPLE["Helen"], "Caroline": PEOPLE["Caroline"], "Claude": CLAUDE_C}
LANES = ["Nadir", "Conny", "Marco", "Helen", "Caroline", "Claude"]     # top to bottom (BRIEF V-P2)
CONNY_C = PERSON_C["Conny"]
JOB_C = {"live": LIVE_C, "build": BUILD_C, "measure": MEASURE_C, "other": OTHER_C}
JOB_NAME = {"build": "build the library", "live": "answer a caller", "measure": "measure and improve",
            "other": "other"}

QUESTION = "What is the income limit for MLTSS in New Jersey?"
ANSWER = "$2,982 per month for a single applicant"
SPELLED = "two thousand nine hundred eighty two dollars"

# ------------------------------------------------------------------ inventory (MEASURED at b75a300)
# folder -> (code lines, test lines, job)
FOLDERS = {
    "evaluation": (5912, 2229, "measure"),
    "src/voice": (3403, 2582, "live"),
    "src/reranker": (3168, 1795, "measure"),
    "src/retrieve": (3155, 2875, "live"),
    "src/chunk": (1414, 521, "build"),
    "docs": (982, 0, "other"),
    "src/web": (835, 366, "live"),
    "src/data": (776, 171, "build"),
    "src/extract": (681, 479, "build"),
    "src/validate": (472, 117, "build"),
    "src/kb-sync": (330, 618, "build"),
    "root": (26, 0, "other"),
}
TESTS_DIR = 578            # tests/ (integration + system): test lines only
CODE_TOTAL = 21154
TEST_TOTAL = 12331
assert sum(c for c, _, _ in FOLDERS.values()) == CODE_TOTAL
assert sum(t for _, t, _ in FOLDERS.values()) + TESTS_DIR == TEST_TOTAL

# Three jobs (MEASURED sums, INFERRED assignment)
JOB_TOTALS = {"build": 3118, "live": 5971, "measure": 11057, "other": 1008}
JOB_PCT = {"build": 15, "live": 28, "measure": 52, "other": 5}
assert sum(JOB_TOTALS.values()) == CODE_TOTAL

# Retrieve split: production / experiments / evaluation
RETRIEVE = {"production": 1733, "experiments": 863, "evaluation": 559}
RETRIEVE_PCT = {"production": 55, "experiments": 27, "evaluation": 18}
RETRIEVE_EXPERIMENTS = [("feedback_expansion.py", 570), ("query_expansion.py", 125), ("parent_selection.py", 121),
                        ("parent_context.py", 47)]
RETRIEVE_EVAL = ["batch_eval.py", "evaluate.py", "batch_compare.py", "cross_encoder_latency.py", "ranking_eval.py",
                 "expansion_eval.py"]
RETRIEVE_SIDING = ["batch_eval", "evaluate", "ranking_eval", "expansion_eval", "cross_encoder_latency"]  # ≈ 460
CHUNK_EXPERIMENT = 555     # experiment.py 211 + hierarchical.py 157 + legacy_chunker.py 187
assert sum(RETRIEVE.values()) == 3155

# The hot path (S01): what sleeps on one just-up call (sizes MEASURED, "sleeps" INFERRED)
LIVE_PATH = 5971           # 835 + 3,403 + 1,733
RUNS_ESTIMATE = 4324       # 835 + 2,229 + ≈ 1,260 → "≈ 4,300 ≈ 20 %"
RUNS_SUM_LABEL = "835 + 2,229 + ≈ 1,260"
VOICE_DIM = [("laptop client", 92), ("laptop mic/speaker (audio.py)", 185), ("smoke test", 203), ("OpenAI", 208),
             ("ElevenLabs", 182), ("fake", 83), ("eval", 100), ("corpus loader", 121)]
assert sum(n for _, n in VOICE_DIM) == 1174
VOICE_LIT = 3403 - 1174    # 2,229 ≈ 65 %
RETRIEVE_DIM = [("cross-encoder 219: off in just up", 219), ("experiment branches ≈ 200", 200),
                ("mock 54: off in just up", 54)]

# S03 drawer: lock sizes (packages pinned, "≈"; MEASURED `grep -c '^name = '`)
LOCKS = [("kb-sync", 16), ("voice", 25), ("chunk", 30), ("data", 30), ("validate", 30), ("extract", 45),
         ("web", 47), ("retrieve", 68), ("reranker", 98)]
SRC_FOLDERS = ["data", "extract", "chunk", "validate", "kb-sync", "retrieve", "voice", "web", "reranker"]
ANATOMY = ["Dockerfile", "pyproject.toml", "uv.lock", "README.md", "tests/", "careonex_<name>/"]
EXCEPTIONS = {
    "reranker": "no Dockerfile: trains in AWS's PyTorch image on SageMaker; its model ships inside retrieve",
    "web": "no careonex_web/ package: server.py + static/; built from src/ so it can copy voice/ in",
    "data": "one image, two Compose services: data, ingest",
    "voice": "its image runs only the smoke test; the live agent is imported by web",
}
FUNNEL = [("9", "folders"), ("8", "images"), ("9", "Compose services"), ("2", "running by default")]

# S05 drawers (sizes MEASURED, grouping and decision links INFERRED)
VOICE_BANDS = [("session and phone lines", 1307, "E3", True), ("what it asks the caller", 526, "E4", True),
               ("how it looks things up", 637, "E4", True), ("what it says", 276, "E3", True),
               ("laptop and checks", 657, None, False)]
assert sum(n for _, n, _, _ in VOICE_BANDS) == 3403
EVAL_GROUPS = [("retrieval benchmarks", 2587, "baseline"), ("reranker dataset", 2173, "the M3 reranker"),
               ("feedback grading", 408, "feedback stays off"), ("intent_parent_experiment.py", 356,
                                                                 "parent context off"),
               ("chunking_retrieval_benchmark.py", 152, "chunker 6"), ("pipeline_validation.py", 236, "Nova 2.5")]
assert sum(n for _, n, _ in EVAL_GROUPS) == 5912

# S06 root files (MEASURED)
ROOT_FILES = [("justfile", "186 lines, 39 recipes"), ("docker-compose.yml", "163"), ("docker-compose.mock.yml", "28"),
              ("docker-compose.cross-encoder.yml", "22"), ("docker-compose.cloud.yml", "14"), ("ruff.toml", "13"),
              ("eslint.config.mjs", "26, the only root code"), (".git-blame-ignore-revs", ""),
              ("snapshots.dvc", "6 lines → 5,114 files, 152.8 MB in S3"),
              (".github/workflows/ci.yml", "261 lines; replaced tests.yml (36) of 10-19")]

# S07 pipeline strip: (container, shelf it writes or None)
PIPELINE = [("data", "bucket"), ("ingest", "raw/"), ("extract", "text/"), ("chunk", "chunks/"),
            ("validate", None), ("kb-sync", "config/")]
BUCKET = "ac215-program-kb-<TEAM_ACCOUNT_ID>"

# S10 scoreboard (TEAM NOTES docs/validation/2026-10-19-pipeline-validation.md): (run, passed, bank)
SCOREBOARD = [(1, 9, 11), (2, 10, 11), (3, 11, 11)] + [(r, 14, 14) for r in range(4, 10)] + \
             [(10, 36, 50), (11, 39, 50), (12, 38, 50), (13, 41, 50), (14, 45, 50)]
GHOST_RUN14 = 42           # Nova 2 rescored
DIP_RUN = 12
TEN_NINETEEN = [("00:11", "bd8d8ce", "the new main"), ("00:13", "d21701a", "Pipeline validation harness"),
                ("00:52", "c3eb863", "the validate step"), ("20:13", "41d9ea5", "the merge"),
                ("20:51", "87b87f0", "services/ → src/"), ("22:13", "a86e1ec", "Nova 2.5 the default")]
SIDE_TABLE = ["16:26 / 16:38  careonex_voice rename and split", "20:53  9b258df browser UI",
              "21:07  57575f1 first CI + repo rename", "21:38  PR #2", "22:02  804cb13 the page becomes src/web"]

# S11/S12 growth staircase (MEASURED at each tip): label -> (code, tests)
TIPS = {"M2": ("f2b9f1e", "10-20", 12155, 5801), "M3": ("3fbe08a", "11-12", 20623, 10742),
        "M4": ("b75a300", "11-28", 21154, 12331)}
EARLY_STEPS = [("c7aa75f", "10-04", 3222, 612), ("1d64174", "10-10", 3386, 856), ("41d9ea5", "10-19", 10559, 5650)]
M3_GROWTH = [("evaluation", 4593, "measure"), ("reranker", 3159, "measure"), ("retrieve", 687, "live"),
             ("voice", 29, "live")]

# Swimlane team totals per day (ET, non-merge, all branches; presence only per person, never counts)
DAY_TOTALS = {"10-04": 14, "10-05": 9, "10-08": 2, "10-10": 4, "10-16": 6, "10-18": 3, "10-19": 54, "10-20": 1,
              "10-21": 3, "11-04": 1, "11-05": 18, "11-06": 17, "11-11": 38, "11-12": 3, "11-19": 3, "11-23": 23,
              "11-26": 20, "11-27": 5, "11-28": 1}
assert sum(DAY_TOTALS.values()) == 225

# S14 birth certificates (born ET, badge, commit, because)
BIRTHS = [
    ("src/data, extract, chunk, kb-sync", "10-04", "M2", "c7aa75f", "the library pipeline arrived as one import",
     True),
    ("src/retrieve, src/voice", "10-04", "M2", "c7aa75f", "lookup_program_info calls the retrieve service", False),
    ("evaluation/", "10-16", "M2", "15fabb6", "Marco's RAG work brought in the evaluation/ fixtures", False),
    ("src/validate", "10-19", "M2", "c3eb863", "catch surprises before the index is rebuilt", False),
    ("src/web", "10-19", "M2", "804cb13", "a browser page instead of the laptop mic", False),
    (".github/workflows/tests.yml", "10-19", "M2", "57575f1", "offline tests for every service on each push", False),
    ("src/reranker", "11-06", "M3", "c132bdf", "M3 asks for a trained model", False),
    ("deploy/", "11-11", "M3", "dd459dd", "a deployable image with the reranker baked in", False),
    ("providers/fake.py", "11-23", "M4", "eacd413", "a TF can run a call with no AWS", False),
    ("tests/integration/", "11-23", "M4", "78f1e25", "voice → retrieve over real HTTP, only Bedrock faked", False),
    ("tests/system/", "11-23", "M4", "3e4a552", "Playwright browser tests", False),
    (".github/workflows/ci.yml", "11-26", "M4", "efe1057", "lint, unit, integration, image builds, browser tests",
     False),
]   # last field: the "because" is INFERRED

RECAP_QUESTIONS = [
    "Name the three jobs of the code and one folder in each.\nWhich is biggest? What share is on the call path?",
    "Open any src/ folder: which six things do you expect,\nand why its own uv.lock? Name two exceptions.",
    "What does 'experiment code ships behind a flag' mean in retrieve?\nName the three switches and their defaults.",
    "What happened on 10-19,\nand why is a folder rename a milestone?",
    "What is a root commit? Which commit joins our two roots,\nand whose branch did it merge?",
    "For ci.yml: who answers for it, who wrote it, who pressed merge?\nDoes pressing merge make someone the author?",
]


def fmt(n: int) -> str:
    return f"{n:,}"


# ------------------------------------------------------------------ the calendar ribbon (ET dates, 2026)
RIBBON_START = _dt.date(2026, 9, 29)
RIBBON_END = _dt.date(2026, 12, 1)
FLAGS = {"09-29": "account", "10-04": "first commit", "10-10": "just", "10-19": "burst", "11-11": "M3 busiest",
         "11-23": "M4 busiest", "11-26": "CI + design doc", "11-28": "tip"}
BANDS = [("M2", "10-04", "10-20"), ("M3", "11-04", "11-12"), ("M4", "11-19", "12-01")]
TODAY = "11-30"


def _d(mmdd: str) -> _dt.date:
    m, d = (int(x) for x in mmdd.split("-"))
    return _dt.date(2026, m, d)


def date_x(mmdd: str, x0: float = -6.2, x1: float = 6.2) -> float:
    """x coordinate of a date ("11-11") on a ribbon spanning x0..x1."""
    span = (RIBBON_END - RIBBON_START).days
    return x0 + (x1 - x0) * (_d(mmdd) - RIBBON_START).days / span


def ribbon(y: float = -3.15, x0: float = -6.2, x1: float = 6.2, flags: bool = False, bands: bool = True,
           size: float = 20, cursor: str = TODAY) -> VGroup:
    """The season's calendar ribbon: a line 09-29 → 12-01 with Monday ticks, milestone bands (.band[name]) and
    optional event flags (.flag[mmdd]). .x(mmdd) gives a date's x; .cursor is a YELLOW triangle; move it with
    rb.cursor.animate.move_to(rb.cursor_at("10-19"))."""
    g = VGroup()
    g.add(Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=2.5))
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
            band = VGroup(r, mono(name, size - 2, S.WHITE).move_to(r))
            g.band[name] = band
            g.add(band)
    if flags:
        for mmdd in FLAGS:
            x = date_x(mmdd, x0, x1)
            f = VGroup(Line([x, y, 0], [x, y + 0.55, 0], color=S.GREY, stroke_width=1.5),
                       Polygon([x, y + 0.55, 0], [x + 0.18, y + 0.48, 0], [x, y + 0.41, 0], stroke_width=0
                               ).set_fill(S.GREY, 1))
            g.flag[mmdd] = f
            g.add(f)
    cur = Polygon([0, 0, 0], [-0.11, -0.18, 0], [0.11, -0.18, 0], stroke_width=0).set_fill(QUERY_C, 1)
    g.cursor_y = y - 0.08
    cur.move_to([date_x(cursor, x0, x1), g.cursor_y - 0.09, 0])
    g.cursor = cur
    g.add(cur)
    g.x = lambda mmdd: date_x(mmdd, x0, x1)
    g.cursor_at = lambda mmdd: [date_x(mmdd, x0, x1), g.cursor_y - 0.09, 0]
    return g


# ------------------------------------------------------------------ tags, chips, stamps
EVIDENCE = {"code": "READ IN CODE", "git": "READ IN CODE git", "notes": "TEAM NOTES",
            "video": "TEAM NOTES (video)", "measured": "MEASURED", "inferred": "INFERRED"}


def evidence_tag(kind: str, note: str | None = None, size: float = 20) -> VGroup:
    """Evidence tag; INFERRED is PURPLE and filled, the others GREY outline. Optional note to the right."""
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
    """GREY "Course version: AC215 L2, 05:09–14:34 (Dockerfile, step by step)" tag for the top-right corner
    (.to_corner(UR, buff=0.35)); show only while the idea is on screen."""
    t = sans(f"Course version: AC215 {lecture}, {span} ({topic})", size, S.GREY)
    if t.width > 6.4:
        t.scale_to_fit_width(6.4)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2)
    bg.move_to(t)
    return VGroup(bg, t)


def see_chips(*eps: str, size: float = 20) -> VGroup:
    """GREY "see E3 · E4" chips; place with .to_corner(DR, buff=0.3) (above the ribbon if one is shown)."""
    return VGroup(sans("see", size, S.GREY), *[chip(e, S.GREY, size=size) for e in eps]).arrange(RIGHT, buff=0.12)


def stamp(label: str, color: str = STALE_C, size: float = 26, angle: float = 0.18) -> VGroup:
    """A rubber stamp ("deleted 11-26", "born 10-19"): bold text in a double outline, slightly rotated."""
    t = sans(label.upper(), size, color, weight="BOLD")
    r1 = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.06, stroke_color=color,
                          stroke_width=3.5).move_to(t)
    r2 = RoundedRectangle(width=t.width + 0.55, height=t.height + 0.45, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5).move_to(t)
    return VGroup(r2, r1, t).rotate(angle)


def milestone_chip(name: str, filled: bool = False, size: float = 20) -> VGroup:
    """WHITE outline milestone chip (M2 … M4); the current one filled."""
    t = mono(name, size, S.BG if filled else S.WHITE)
    bg = RoundedRectangle(width=t.width + 0.26, height=t.height + 0.16, corner_radius=0.08, stroke_color=S.WHITE,
                          stroke_width=1.6).set_fill(S.WHITE, 0.95 if filled else 0.0)
    bg.move_to(t)
    return VGroup(bg, t)


def pill(label: str, color: str, size: float = 22, fill: float = 0.15) -> VGroup:
    """A rounded label pill (then-vs-now RED pill, soft-amber outline, job doors)."""
    t = sans(label, size, color)
    bg = RoundedRectangle(width=t.width + 0.32, height=t.height + 0.2, corner_radius=0.12, stroke_color=color,
                          stroke_width=1.8).set_fill(color, fill)
    bg.move_to(t)
    return VGroup(bg, t)


def dashed_outline(mob, color: str = AWS_C, buff: float = 0.15, num_dashes: int = 50,
                   corner_radius: float = 0.15) -> VGroup:
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=corner_radius,
                         stroke_color=color, stroke_width=2.5).move_to(mob)
    return DashedVMobject(r, num_dashes=num_dashes)


def process_box(mob, label: str, color: str = CODE_C, buff: float = 0.12, size: float = 18) -> VGroup:
    """S01 hop overlay: a translucent process box drawn around tiles, with its label at the top-left."""
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=0.12,
                         stroke_color=color, stroke_width=3).set_fill(color, 0.08).move_to(mob)
    lab = sans(label, size, color).next_to(r.get_corner(UP + LEFT), DOWN + RIGHT, buff=0.08)
    g = VGroup(r, lab)
    g.frame, g.label = r, lab
    return g


# ------------------------------------------------------------------ the code treemap (V-O2)
# Columns by job, so the S02 regrouping reads left to right: measure | live | build + other.
TREEMAP_COLUMNS = [["evaluation", "src/reranker"], ["src/voice", "src/retrieve", "src/web"],
                   ["src/chunk", "docs", "src/data", "src/extract", "src/validate", "src/kb-sync", "root"]]
TREEMAP_RECT = (-6.3, -2.6, 2.3, 2.9)   # x0, y0, x1, y1 (leaves room for counters on the right, ribbon below)


def treemap_layout(rect=TREEMAP_RECT, columns=TREEMAP_COLUMNS) -> dict:
    """cells[name] = (x0, y0, x1, y1), area ∝ code lines; columns left to right, folders top to bottom."""
    x0, y0, x1, y1 = rect
    W, H = x1 - x0, y1 - y0
    total = sum(FOLDERS[n][0] for col in columns for n in col)
    cells, x = {}, x0
    for col in columns:
        colsum = sum(FOLDERS[n][0] for n in col)
        cw = W * colsum / total
        y = y1
        for n in col:
            h = H * FOLDERS[n][0] / colsum
            cells[n] = (x, y - h, x + cw, y)
            y -= h
        x += cw
    return cells


def rect_from(r, color: str = S.GREY, opacity: float = 0.25, stroke: str = S.BG, sw: float = 2.0) -> Rectangle:
    x0, y0, x1, y1 = r
    return Rectangle(width=max(x1 - x0, 0.01), height=max(y1 - y0, 0.01), stroke_color=stroke, stroke_width=sw
                     ).set_fill(color, opacity).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])


def short_name(folder: str) -> str:
    return folder.replace("src/", "")


def treemap(rect=TREEMAP_RECT, color_by_job: bool = False, size: float = 20, show_numbers: bool = True) -> VGroup:
    """The code treemap: one tile per folder (GREY, or job colours). .tile[name] is a VGroup(rect, label);
    .cells[name] the (x0,y0,x1,y1) box. Labels shrink to fit; tiny tiles (root) get no label."""
    cells = treemap_layout(rect)
    g = VGroup()
    g.tile, g.cells = {}, cells
    for name, r in cells.items():
        code, _, job = FOLDERS[name]
        color = JOB_C[job] if color_by_job else S.GREY
        box = rect_from(r, color, 0.35 if color_by_job else 0.18)
        lab = VGroup()
        w, h = r[2] - r[0], r[3] - r[1]
        if h > 0.25 and w > 0.5:
            lines = [mono(short_name(name), size, S.WHITE)]
            if show_numbers and h > 0.55:
                lines.append(mono(fmt(code), size - 2, S.GREY))
            lab = VGroup(*lines).arrange(DOWN, buff=0.05)
            if lab.width > w - 0.15:
                lab.scale_to_fit_width(w - 0.15)
            if lab.height > h - 0.1:
                lab.scale_to_fit_height(h - 0.1)
            lab.move_to(box)
        t = VGroup(box, lab)
        t.box, t.label = box, lab
        g.tile[name] = t
        g.add(t)
    return g


def sub_rect(r, frac: float, side: str = "top"):
    """Split a cell box: the first `frac` of it from `side` ("top" | "left"); returns (part, rest)."""
    x0, y0, x1, y1 = r
    if side == "top":
        ym = y1 - (y1 - y0) * frac
        return (x0, ym, x1, y1), (x0, y0, x1, ym)
    xm = x0 + (x1 - x0) * frac
    return (x0, y0, xm, y1), (xm, y0, x1, y1)


def hatch(x0, y0, x1, y1, color: str = TEST_C, spacing: float = 0.11, stroke: float = 1.6) -> VGroup:
    """Diagonal hatching (slope 1) clipped to the box [x0,x1]x[y0,y1]: the WHITE test strips."""
    g = VGroup()
    c = x0 - y1
    while c < x1 - y0:
        pts = []
        for x in (x0, x1):
            y = x - c
            if y0 - 1e-9 <= y <= y1 + 1e-9:
                pts.append((x, y))
        for y in (y0, y1):
            x = y + c
            if x0 - 1e-9 <= x <= x1 + 1e-9:
                pts.append((x, y))
        pts = sorted(set((round(px, 6), round(py, 6)) for px, py in pts))
        if len(pts) >= 2:
            (ax, ay), (bx, by) = pts[0], pts[-1]
            if abs(ax - bx) + abs(ay - by) > 1e-3:
                g.add(Line([ax, ay, 0], [bx, by, 0], color=color, stroke_width=stroke))
        c += spacing
    return g


def test_strip(x0, y0, x1, y1) -> VGroup:
    """A WHITE hatched strip with a thin outline (test lines beside a tile)."""
    frame = Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=TEST_C, stroke_width=1.2
                      ).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    return VGroup(frame, hatch(x0, y0, x1, y1))


# ------------------------------------------------------------------ git graph and swimlane pieces
def commit_dot(color: str, radius: float = 0.11, root: bool = False, dashed: bool = False,
               hollow: bool = False) -> VGroup:
    """A commit: a dot in the person colour; root=True adds the WHITE "no parent" ring; dashed=True is the
    "Claude" style (WHITE dashed outline); hollow=True for unmerged / pre-history dots."""
    if dashed or hollow:
        c = Circle(radius=radius, stroke_color=color, stroke_width=2.5).set_fill(color, 0.0 if hollow else 0.15)
        d = DashedVMobject(c, num_dashes=8) if dashed or hollow else c
        g = VGroup(d)
    else:
        g = VGroup(Dot(radius=radius, color=color))
    if root:
        g.add(Circle(radius=radius + 0.09, stroke_color=S.WHITE, stroke_width=2))
    return g


def hash_label(h: str, size: float = 16, color: str = S.GREY) -> VGroup:
    """A commit hash, always small and never read aloud."""
    return mono(h, size, color)


def branch_flag(name: str, milestone: str | None = None, size: float = 18) -> VGroup:
    """WHITE flag with a branch name (and an M2/M3/M4 chip)."""
    pole = Line([0, 0, 0], [0, 0.55, 0], color=S.WHITE, stroke_width=2)
    t = mono(name, size, S.BG)
    cloth = RoundedRectangle(width=t.width + 0.2, height=t.height + 0.12, corner_radius=0.04, stroke_width=0
                             ).set_fill(S.WHITE, 1)
    cloth.next_to(pole.get_top(), RIGHT, buff=0).align_to(pole, UP)
    t.move_to(cloth)
    g = VGroup(pole, cloth, t)
    if milestone:
        g.add(milestone_chip(milestone, size=size - 2).next_to(cloth, RIGHT, buff=0.08))
    return g


def not_merged_tick(size: float = 18) -> VGroup:
    """Small RED "not merged" tick for the end of an unmerged branch."""
    return VGroup(mark_bad(0.16), sans("not merged", size, STALE_C)).arrange(RIGHT, buff=0.08)


def stepped_bars(values: list[float], max_value: float, width: float = 9.0, height: float = 3.0,
                 colors: list[str] | None = None, gap: float = 0.08) -> VGroup:
    """A plain bar chart for the S10 scoreboard (share passed, 0..max_value): .bars[i], bottom-left at ORIGIN;
    move the whole group after building."""
    n = len(values)
    bw = (width - gap * (n - 1)) / n
    g = VGroup()
    g.bars = []
    for i, v in enumerate(values):
        h = max(height * v / max_value, 0.02)
        col = (colors or [CODE_C] * n)[i]
        b = Rectangle(width=bw, height=h, stroke_width=0).set_fill(col, 0.85)
        b.move_to([i * (bw + gap) + bw / 2, h / 2, 0])
        g.bars.append(b)
        g.add(b)
    return g


def seconds_label(mmss: str, size: float = 18) -> VGroup:
    """'20:13 ET' time label (ET suffix small)."""
    return VGroup(mono(mmss, size, S.WHITE), sans("ET", size - 4, S.GREY)).arrange(RIGHT, buff=0.06)
