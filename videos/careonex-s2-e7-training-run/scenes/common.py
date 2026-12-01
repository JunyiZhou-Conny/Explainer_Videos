"""Shared helpers for CareOneX S2 E7 'One training run'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips, panels,
laptop, terminal, sticky notes and tags. This file adds E7's colours (BRIEF "Colours"), the episode data (TEAM NOTES,
READ IN CODE or MEASURED at milestone4 @ b75a300, see ../BRIEF.md SOURCES) and the small pieces every scene of this
episode shares: the journey tracker, quick-check / answer cards, evidence tags, stamps, born-on chips, the calendar
ribbon (11-01 -> 11-15), GOLD coins and the stopwatch, the V-N TrainingTimeline bar, the kitchen pieces (crate,
recipe card, hat, oven), the /opt/ml drawer, the fence rings, S3 prefix labels and pipeline step boxes.

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"]; one `with self.voiceover(SAY[i])`
per SAY line, in order). Narration lives only in ../script.md.
Privacy: never a 12-digit number on screen; use the placeholders below.
"""

import datetime as _dt
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UP, Arc, Circle, DashedVMobject, Dot, Line, Polygon,  # noqa: E402
                   Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import (AWS_C, BAD_C, CODE_C, DATA_C, GUESS_C, OK_C, PEOPLE, QUERY_C, chip,  # noqa: E402
                          mono, sans, serif, tag_box)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E7 colours (BRIEF "Colours")
OUR_C = CODE_C             # our code: trainer, launcher, pipeline steps, retrieve (BLUE)
LIB_C = "#9ADCEB"          # the reranker LIBRARY nested inside the BLUE retrieve container
KITCHEN_C = AWS_C          # AWS managed + AWS's PyTorch image crate + the rented machine (ORANGE)
RECIPE_C = CODE_C          # our code tarball, the recipe card (BLUE)
STORE_C = DATA_C           # rows, channels, model.tar.gz, S3 prefixes, the model folder (GREEN)
ARROW_C = S.PINK           # request arrows, S3 URIs, property references (DAG edges)
MONEY_C = S.GOLD           # stopwatch, price tags, worst-case tags
ID_C = S.WHITE             # badge, hat, padlock
QUESTION_C = QUERY_C       # the question strip, quick-check and ponder cards (YELLOW)
ERR_C = BAD_C              # stale docs, the leak, refusals, wrong labels
PASS_C = S.WHITE           # gate approved, positive label
OUTER_FENCE_C = AWS_C      # account policy ring (ORANGE dashed)
INNER_FENCE_C = CODE_C     # launcher ring (BLUE solid)
BASE_UNTRAINED_C = S.GREY  # untrained MiniLM bars
BASE_BEDROCK_C = AWS_C     # Bedrock's order bars
FINETUNED_C = CODE_C       # fine-tuned bars
CONNY_C = PEOPLE["Junyi"]  # #9FB4FF, ribbon only
MARCO_C = PEOPLE["Marco"]  # TEAL, ribbon / born-on only
NADIR_C = PEOPLE["Nadir"]  # GOLD, ribbon / born-on only
CAROLINE_C = PEOPLE["Caroline"]
WHO_C = {"Conny": CONNY_C, "Junyi": CONNY_C, "Marco": MARCO_C, "Nadir": NADIR_C, "Caroline": CAROLINE_C,
         "Claude": S.WHITE}

# ------------------------------------------------------------------ placeholders (never real values)
ACCOUNT = "<TEAM_ACCOUNT_ID>"
DLC_ACCOUNT = "<AWS_DLC_ACCOUNT>"
BUCKET = f"ac215-program-kb-{ACCOUNT}"
ROLE_NAME = "AC215-SageMakerExecutionRole"
ROLE_ARN = f"arn:aws:iam::{ACCOUNT}:role/{ROLE_NAME}"
WANDB_PROJECT = "careonex-reranker"
WANDB_ENTITY = "<WANDB_ENTITY>"
KB_ID = "<KB_ID>"

# ------------------------------------------------------------------ the run (TEAM NOTES training-run.md; MEASURED)
JOB = "ac215-rr-marco1-20261112-000941"          # the graded job (Job 2)
JOB1 = "ac215-rr-marco1-20261111-233230"          # Job 1 (the leak), S08 only
LAPTOP_RUN = "local-marco1-20261111-001921"       # laptop-trained twin (S15 toy, S16 TEST30)
EVAL_RUN = "marco1"
INSTANCE = "ml.g4dn.xlarge"
INSTANCE_SPEC = "1 NVIDIA T4 · 4 vCPU · 16 GiB · $0.736/h"
PRICE_H = 0.736
BILLED_S = 319
COST = BILLED_S * PRICE_H / 3600                  # 0.0652 (MEASURED arithmetic)
IMAGE = f"{DLC_ACCOUNT}.dkr.ecr.us-east-1.amazonaws.com/pytorch:2.14.0-cu133-amzn2023-sagemaker"
IMAGE_SHORT = "pytorch:2.14.0-cu133-amzn2023-sagemaker"
IMAGE_GB = 9.9
TARBALL_BYTES = 20542
TARBALL_MEMBERS = ["sagemaker_entry.py", "requirements.txt", "careonex_reranker/__init__.py",
                   "careonex_reranker/data.py", "careonex_reranker/metrics.py", "careonex_reranker/train.py",
                   "careonex_reranker/wandb_setup.py"]
DATA_HASH = "da91e43b0827"                        # shown truncated, never read aloud
LAUNCH_CMD = "just rerank launch --eval-run marco1 --instance-type ml.g4dn.xlarge"

# V-N TrainingTimeline (UTC, 2026-11-12; training-run.md:28-33). (label, start "HH:MM:SS", seconds, colour, billed)
TIMELINE_T0 = "00:09:45"
TIMELINE_T1 = "00:18:45"
TIMELINE = [
    ("Pending", "00:09:45", 214, S.GREY, False),               # 3 min 34 s, free (INFERRED · A4)
    ("Starting + Downloading", "00:13:19", 223, AWS_C, True),  # 3 min 43 s: boot, pull 9.9 GB
    ("Training", "00:17:02", 97, CODE_C, True),                # ≈ 1 min 37 s; script 86 s, 3 epochs 44 s
    ("Uploading", "00:18:39", 6, DATA_C, True),                # seconds
]
EPOCHS_S = 44
SCRIPT_S = 86
LAPTOP_EPOCHS_S = 1102                                       # 3 epochs on the laptop CPU ("25×")
VAL_NDCG_BY_EPOCH = [0.923, 0.935, 0.937]

# The data (TEAM NOTES training-run.md:21; RERANKER_DATASET.md; MEASURED pos_weight)
COUNTS = {"questions": 304, "train_pairs": 2611, "train_pos": 889, "train_neg": 1722, "val_pairs": 371,
          "val_questions": 38, "test_pairs": 2471, "test_questions": 232, "chunks": 339,
          "split": (270, 39, 30)}
POS_WEIGHT = 1722 / 889                                      # 1.937
SUSSEX_Q = "What is the phone number for Sussex County Division of Social Services?"
ROW_FIELDS = ["qid", "query", "passage", "label", "chunk_id", "pool_rank", "label_source", "split",
              "source_chunk_id", "program", "doc_id", "fact_group"]   # 12; only query/passage/label reach the loss
LIT_FIELDS = ("query", "passage", "label")
TEST_FIELDS = ("qid", "chunk_id", "query", "passage")       # data.py:25

# TEST30 (TEAM NOTES TEST30_BASELINE.md)
TEST30 = {"top5": 27, "rank1": 5, "pinned_rank1": 26, "first_source": 15, "first_source_ce": 18}

# The request body walk (S05): (JSON key, kitchen part, abridged value)
REQUEST_FIELDS = [
    ("TrainingJobName", "the order slip", JOB),
    ("RoleArn", "the hat", ROLE_ARN),
    ("TrainingImage", "the kitchen (9.9 GB)", IMAGE_SHORT),
    ("HyperParameters", "the recipe's margin notes", "epochs 3 · lr 2e-05 · batch-size 16 · … 25 in all"),
    ("InputDataConfig", "the groceries", "train · val · test"),
    ("ResourceConfig", "the oven and counter", "ml.g4dn.xlarge × 1 · 30 GB"),
    ("StoppingCondition", "the kitchen timer", "MaxRuntimeInSeconds 7200"),
    ("OutputDataConfig", "the shelf for the cake", "s3://…/reranker/output/marco1/"),
    ("MetricDefinitions", "14 funnels on the wall", "METRIC train_loss=([-+0-9.eE]+) … 13 more"),
    ("Environment", "the sticky board (no key)", "WANDB_MODE offline · WANDB_PROJECT careonex-reranker"),
    ("Tags", "labels on the door", "project · component · eval-run · git-commit"),
]
DRY_RUN_TAIL = [
    f"uploads: … sourcedir.tar.gz ({TARBALL_BYTES:,} bytes) …",
    "cost: ml.g4dn.xlarge at $0.736/h on demand; worst case $1.48",
    "      if it runs the full 2.0 h (MaxRuntimeInSeconds 7200)",
    "dry run: nothing uploaded, no job created.",
    "Add --confirm to upload and start the job.",
]
METRIC_LINE = "METRIC val_ndcg5=0.937200"
METRIC_REGEX = "METRIC val_ndcg5=([-+0-9.eE]+)"

# /opt/ml drawers (S07): (path, SM_* plate, who fills it)
DRAWERS = [
    ("input/data/train", "SM_CHANNEL_TRAIN", "sagemaker"),
    ("input/data/val", "SM_CHANNEL_VAL", "sagemaker"),
    ("input/data/test", "SM_CHANNEL_TEST", "sagemaker"),
    ("code", "", "sagemaker"),
    ("model", "SM_MODEL_DIR", "script"),
    ("output/data", "SM_OUTPUT_DATA_DIR", "script"),
    ("output/failure", "SM_OUTPUT_DIR", "script"),
]

# Fences (S09): account policy (Nadir, 11-11) and launcher (11-06)
ACCOUNT_TYPES = ["ml.t3.medium", "ml.m5.large", "ml.m5.xlarge", "ml.m5.2xlarge", "ml.c5.xlarge", "ml.g4dn.xlarge",
                 "ml.g5.xlarge"]
ACCOUNT_MAX_S = 14400
LAUNCHER_TYPES = ["ml.m5.xlarge", "ml.g4dn.xlarge"]
LAUNCHER_MAX_S = 7200
REFUSAL = ["- ml.p4d.24xlarge: the AC215 policy allows only ml.m5.xlarge, ml.g4dn.xlarge",
           "  (--outside-policy if the owner changed it)",
           "- MaxRuntimeInSeconds 14400: the AC215 policy caps it at 7200"]
WORST_CASE = {"inner": "$1.48", "outer": "$2.97"}           # compute + 30 GB volume (launch.py estimate_cost)
BUDGET = "AC215-SageMaker-Monthly: $40/month · e-mails at 50/80/100 % · stops nothing"

# Pipeline (S10-S12; pipeline.py, pipeline.md)
STEPS = [("Preprocess", "ProcessingStep", "ml.t3.medium"),
         ("Train", "TrainingStep", "ml.m5.xlarge | ml.g4dn.xlarge"),
         ("Evaluate", "ProcessingStep + PropertyFile", "ml.t3.medium"),
         ("Decide", "ConditionStep", ""),
         ("Approve", "ProcessingStep", "ml.t3.medium"),
         ("Fail", "FailStep", "")]
PARAMETERS = ["DatasetS3Uri", "ExamS3Uri", "LeakageRule", "InputVersion", "ProcessingInstanceType",
              "TrainInstanceType", "TrainImage", "Epochs", "MaxLength", "LimitTrain"]
PROPERTY_REF = "Steps.Preprocess.ProcessingOutputConfig.Outputs['train'].S3Output.S3Uri"
GATE_RULES = ["best NDCG@5 > Bedrock's order", "best NDCG@5 > untrained MiniLM", "best Hit@1 ≥ Bedrock's order"]
# executions of 2026-11-11: (name, fine-tuned, bedrock, untrained, hit1 fine-tuned, hit1 bedrock, approved, note)
EXECUTIONS = [
    ("wiring-check", 0.8832, 0.8601, 0.8848, 0.9474, 0.8947, False,
     "CPU ml.m5.xlarge · 1 epoch · 50 training rows · 256 tokens · 14 min"),
    ("full-gpu", 0.9372, 0.8601, 0.9062, 1.0000, 0.8947, True,
     "ml.g4dn.xlarge · 3 epochs · 2,611 rows · 512 tokens · 11.5 min · Train billed 321 s ≈ $0.07"),
]
RERUN = ("full-gpu-rerun", "2 min 40 s", "11.5 min")
APPROVED_PREFIX = "reranker/models/approved/goepo9l2z0d6/"
LIVE_PREFIX = f"reranker/models/{JOB}/model/"
APPROVAL_KEYS = ["approved_at", "pipeline_execution_id", "source_model_uri", "model_sha256", "rule", "evaluation"]

# Into a call (S14-S15)
SEASON_Q = "What is the income limit for MLTSS in New Jersey?"
RERANK_TOY = [("LTSS are additional services…", -9.19),
              ("If your income is higher than $2,982 per month in 2026…", 5.11)]
RETRIEVE_SCORE = 3.90
RETRIEVE_LATENCY_MS = 545
DEADLINE_MS = 1000
VOICE_ORDER = [("used", "the model's order kept; the reviewed summary on top"),
               ("fallback", "newest effective_date first; the reviewed summary on top"),
               ("not_requested (just up)", "newest effective_date first; the reviewed summary on top")]
TESTS_COLLECTED = 131                                        # MEASURED 2026-11-30 (CI reported 132)

# ------------------------------------------------------------------ journey tracker (8 hops)
TRACK = ["labelled pairs", "one request", "rented GPU", "/opt/ml drawers", "model in S3", "the gate",
         "a Docker layer", "a live lookup → Nova"]


def tracker(active: int | str | None = None, done_through: int | None = None, stops: list[str] | None = None,
            size: float = 18) -> VGroup:
    """The journey strip for the top edge. `active` (index or label) is lit PINK; stops up to `done_through`
    are GREY-filled (already passed). Returns VGroup with .stops (list of chips) and .arrows."""
    stops = stops or TRACK
    if isinstance(active, str):
        active = stops.index(active)
    chips, arrows = [], []
    for i, name in enumerate(stops):
        on = i == active
        passed = done_through is not None and i <= done_through and not on
        chips.append(chip(name, ARROW_C if on else (S.GREY if passed else S.GREY_DARK), size=size,
                          fill=0.35 if on else (0.18 if passed else 0.06)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.24)
    for a, b in zip(chips, chips[1:]):
        arrows.append(Line(a.get_right() + RIGHT * 0.03, b.get_left() + LEFT * 0.03, color=S.GREY_DARK,
                           stroke_width=2))
    g = VGroup(row, *arrows)
    if g.width > 12.8:
        g.scale_to_fit_width(12.8)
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
    """READ IN CODE / TEAM NOTES / MEASURED / INFERRED (PURPLE, filled) / CAPTURED LIVE / ILLUSTRATION."""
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
    """GREY "Course version: AC215 L13 09:20" chip; place with .to_corner(UR, buff=0.35)."""
    t = sans(f"Course version: {text}", size, S.GREY)
    if t.width > 6.0:
        t.scale_to_fit_width(6.0)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2)
    bg.move_to(t)
    return VGroup(bg, t)


def see_chips(*eps: str, size: float = 20) -> VGroup:
    """GREY "see E4 · E8" chips; place with .to_corner(DR, buff=0.3)."""
    return VGroup(sans("see", size, S.GREY), *[chip(e, S.GREY, size=size) for e in eps]).arrange(RIGHT, buff=0.12)


def born_on(date: str, who: str, what: str, size: float = 20) -> VGroup:
    """Authorship / born-on chip: '11-11 · Marco · e4b7fa1 · dataset' in the person's ribbon colour."""
    return chip(f"{date} · {who} · {what}", WHO_C.get(who, S.GREY), size=size, mono_font=False, fill=0.12)


def stamp(label: str, color: str = ERR_C, size: float = 26, angle: float = 0.18) -> VGroup:
    """A rubber stamp ("11-11", "never uploaded", "not used"): bold text in a double outline, slightly rotated."""
    t = sans(label.upper(), size, color, weight="BOLD")
    r1 = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.06, stroke_color=color,
                          stroke_width=3.5)
    r2 = RoundedRectangle(width=t.width + 0.55, height=t.height + 0.45, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5)
    r1.move_to(t)
    r2.move_to(t)
    return VGroup(r2, r1, t).rotate(angle)


def milestone_stamp(label: str = "M3 · objective 1", size: float = 22) -> VGroup:
    return stamp(label, S.WHITE, size=size, angle=0.0)


def coin(radius: float = 0.14) -> VGroup:
    """A GOLD coin (a billed thing)."""
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    return VGroup(c, sans("$", 16, S.BG).move_to(c))


def price_tag(text: str, size: float = 24) -> VGroup:
    """A GOLD price tag ("$0.065", "$1.48")."""
    return chip(text, MONEY_C, size=size, fill=0.2)


def stopwatch(radius: float = 0.7, label: str = "0 s", size: float = 30) -> VGroup:
    """V-J stopwatch (GOLD): a ring, a crown, a hand (.hand, rotate about .ring.get_center()) and a readout
    (.readout, a mono Text you can Transform). Animate the count with a ValueTracker in the scene."""
    ring = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=4)
    crown = RoundedRectangle(width=0.22, height=0.16, corner_radius=0.04, stroke_color=MONEY_C,
                             stroke_width=3).next_to(ring, UP, buff=0.02)
    hand = Line(ring.get_center(), ring.get_center() + UP * radius * 0.8, color=MONEY_C, stroke_width=4)
    readout = mono(label, size, MONEY_C).next_to(ring, RIGHT, buff=0.3)
    g = VGroup(ring, crown, hand, readout)
    g.ring, g.hand, g.readout = ring, hand, readout
    return g


# ------------------------------------------------------------------ the calendar ribbon (2026, ET dates)
RIBBON_START = _dt.date(2026, 11, 1)
RIBBON_END = _dt.date(2026, 11, 15)
RIBBON_MARKS = {"11-04": "first smoke job", "11-06": "trainer", "11-11": "dataset, pipeline, guard rails, Job 1",
                "11-12": "Job 2, model live"}


def _d(mmdd: str) -> _dt.date:
    m, d = (int(x) for x in mmdd.split("-"))
    return _dt.date(2026, m, d)


def date_x(mmdd: str, x0: float = -6.2, x1: float = 6.2) -> float:
    span = (RIBBON_END - RIBBON_START).days
    return x0 + (x1 - x0) * (_d(mmdd) - RIBBON_START).days / span


def ribbon(y: float = -3.2, x0: float = -6.2, x1: float = 6.2, size: float = 18, cursor: str = "11-12",
           marks: bool = True) -> VGroup:
    """CalendarRibbon 11-01 → 11-15: a GREY line, date labels at the four E7 dates, a YELLOW cursor (.cursor; move it
    to .cursor_at(mmdd)). .x(mmdd) gives a date's x; .blink(who, mmdd, label) returns a small coloured flag."""
    g = VGroup()
    g.add(Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=2.5))
    if marks:
        for lab in RIBBON_MARKS:
            g.add(Line([date_x(lab, x0, x1), y - 0.07, 0], [date_x(lab, x0, x1), y + 0.07, 0], color=S.GREY,
                       stroke_width=2))
            g.add(mono(lab, size, S.GREY).move_to([date_x(lab, x0, x1), y - 0.28, 0]))
    cur = Polygon([0, 0, 0], [-0.11, -0.18, 0], [0.11, -0.18, 0], stroke_width=0).set_fill(QUESTION_C, 1)
    g.cursor_y = y + 0.3
    cur.move_to([date_x(cursor, x0, x1), g.cursor_y, 0])
    g.cursor = cur
    g.add(cur)
    g.x = lambda mmdd: date_x(mmdd, x0, x1)
    g.cursor_at = lambda mmdd: [date_x(mmdd, x0, x1), g.cursor_y, 0]

    def blink(who: str, mmdd: str, label: str) -> VGroup:
        dot = Dot([date_x(mmdd, x0, x1), y + 0.22, 0], radius=0.07, color=WHO_C.get(who, S.GREY))
        t = mono(label, size, WHO_C.get(who, S.GREY)).next_to(dot, UP, buff=0.08)
        return VGroup(dot, t)

    g.blink = blink
    return g


# ------------------------------------------------------------------ V-N TrainingTimeline
def _secs(hms: str) -> int:
    h, m, s = (int(x) for x in hms.split(":"))
    return h * 3600 + m * 60 + s


def training_timeline(width: float = 11.4, height: float = 0.55, y: float = -0.6, size: float = 20,
                      segments: list | None = None) -> VGroup:
    """The V-N bar: a time axis 00:09:45 → 00:18:45 UTC and four segments (Pending hatched GREY, Starting +
    Downloading ORANGE, Training BLUE, Uploading GREEN). Returns VGroup with .axis, .segs (list of Rectangles,
    draw them left to right with Create / GrowFromEdge(LEFT)), .labels, .ticks, and .x(hms) for any UTC time,
    and .sliver(seconds_from_training_start, seconds) to build the bright '3 epochs · 44 s' sliver."""
    segments = segments or TIMELINE
    t0, t1 = _secs(TIMELINE_T0), _secs(TIMELINE_T1)
    x0 = -width / 2

    def x(hms_or_s) -> float:
        s = _secs(hms_or_s) if isinstance(hms_or_s, str) else hms_or_s
        return x0 + width * (s - t0) / (t1 - t0)

    axis = Line([x0, y - height / 2 - 0.08, 0], [x0 + width, y - height / 2 - 0.08, 0], color=S.GREY_DARK,
                stroke_width=2)
    ticks = VGroup(*[mono(t, size - 2, S.GREY).move_to([x(t), y - height / 2 - 0.35, 0])
                     for t in (TIMELINE_T0, "00:13:19", "00:17:02", TIMELINE_T1)])
    segs, labels = [], VGroup()
    for name, start, dur, color, billed in segments:
        a, b = x(start), x(_secs(start) + dur)
        r = Rectangle(width=max(b - a, 0.04), height=height, stroke_color=color, stroke_width=2)
        r.set_fill(color, 0.55 if billed else 0.12)
        r.move_to([(a + b) / 2, y, 0])
        if not billed:   # hatch the free part
            hatch = VGroup(*[Line([a + i * 0.25, y - height / 2, 0], [a + i * 0.25 + 0.2, y + height / 2, 0],
                                  color=color, stroke_width=1.5, stroke_opacity=0.6)
                             for i in range(int((b - a - 0.2) / 0.25) + 1)])
            r = VGroup(r, hatch)
        segs.append(r)
        if dur > 60:
            labels.add(sans(name, size, color if color != S.GREY else S.GREY).next_to(r, UP, buff=0.12))
    g = VGroup(axis, ticks, *segs, labels)
    g.axis, g.ticks, g.segs, g.labels, g.x = axis, ticks, segs, labels, x

    def sliver(offset_s: float = 0, seconds: float = EPOCHS_S, color: str = S.WHITE) -> Rectangle:
        a = x(_secs("00:17:02") + offset_s)
        b = x(_secs("00:17:02") + offset_s + seconds)
        return Rectangle(width=b - a, height=height * 0.5, stroke_width=0).set_fill(color, 0.95).move_to(
            [(a + b) / 2, y, 0])

    g.sliver = sliver
    return g


# ------------------------------------------------------------------ kitchen pieces
def crate(label: str = "AWS PyTorch image", size_label: str = "9.9 GB", width: float = 2.6, height: float = 1.8,
          size: float = 20) -> VGroup:
    """AWS's Deep Learning Container as an ORANGE crate with planks, a tag and a size sticker."""
    box = Rectangle(width=width, height=height, stroke_color=KITCHEN_C, stroke_width=3).set_fill(KITCHEN_C, 0.12)
    planks = VGroup(*[Line(box.get_left() + UP * (height / 2 - i * height / 3), box.get_right() + UP *
                           (height / 2 - i * height / 3), color=KITCHEN_C, stroke_width=1.5) for i in (1, 2)])
    diag = Line(box.get_corner(DOWN + LEFT), box.get_corner(UP + RIGHT), color=KITCHEN_C, stroke_width=1.5,
                stroke_opacity=0.5)
    tag = sans(label, size, KITCHEN_C).next_to(box, UP, buff=0.1)
    sticker = chip(size_label, KITCHEN_C, size=size, fill=0.35).move_to(box)
    g = VGroup(box, planks, diag, tag, sticker)
    g.box, g.tag, g.sticker = box, tag, sticker
    return g


def recipe_card(label: str = "sourcedir.tar.gz", size_label: str = "20,542 bytes", width: float = 2.0,
                height: float = 1.2, size: float = 20) -> VGroup:
    """Our code tarball as a BLUE index card with ruled lines and a size sticker."""
    card = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=RECIPE_C,
                            stroke_width=2.5).set_fill(RECIPE_C, 0.12)
    rules = VGroup(*[Line(card.get_left() + RIGHT * 0.15 + UP * (height / 2 - 0.3 - i * 0.2),
                          card.get_right() + LEFT * 0.15 + UP * (height / 2 - 0.3 - i * 0.2),
                          color=RECIPE_C, stroke_width=1, stroke_opacity=0.5) for i in range(4)])
    name = mono(label, size, S.WHITE).next_to(card, UP, buff=0.08)
    sticker = mono(size_label, size, RECIPE_C).next_to(card, DOWN, buff=0.08)
    g = VGroup(card, rules, name, sticker)
    g.card, g.name, g.sticker = card, name, sticker
    return g


def hat(label: str = ROLE_NAME, width: float = 1.0, size: float = 20, color: str = ID_C) -> VGroup:
    """The execution role as a WHITE hat (brim + crown) with its name underneath."""
    brim = Line(LEFT * width / 2, RIGHT * width / 2, color=color, stroke_width=4)
    crown = Polygon(LEFT * width * 0.3, LEFT * width * 0.22 + UP * width * 0.45, RIGHT * width * 0.22 + UP *
                    width * 0.45, RIGHT * width * 0.3, stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    shape = VGroup(crown, brim)
    lab = mono(label, size, color).next_to(shape, DOWN, buff=0.1)
    g = VGroup(shape, lab)
    g.shape, g.label = shape, lab
    return g


def padlock(label: str | None = "W&B key", size: float = 20, color: str = ID_C, scale: float = 1.0) -> VGroup:
    body = RoundedRectangle(width=0.44, height=0.34, corner_radius=0.06, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.15)
    shackle = Arc(radius=0.15, start_angle=0, angle=3.14159, color=color, stroke_width=3).next_to(body, UP, buff=0)
    g = VGroup(shackle, body).scale(scale)
    if label:
        g.add(mono(label, size, color).next_to(body, DOWN, buff=0.08))
    return g


def machine(label: str = INSTANCE, width: float = 3.0, height: float = 2.0, size: float = 20,
            gpu: bool = True) -> VGroup:
    """The rented machine: an ORANGE dashed outline (AWS runs it) with a small T4 chip glyph inside (.chip)."""
    frame = DashedVMobject(RoundedRectangle(width=width, height=height, corner_radius=0.15, stroke_color=KITCHEN_C,
                                            stroke_width=2.5), num_dashes=40)
    lab = mono(label, size, KITCHEN_C).next_to(frame, UP, buff=0.08)
    g = VGroup(frame, lab)
    g.frame, g.label = frame, lab
    if gpu:
        sq = RoundedRectangle(width=0.5, height=0.5, corner_radius=0.05, stroke_color=S.WHITE,
                              stroke_width=2).set_fill(S.GREY_DARK, 1)
        pins = VGroup(*[Line(sq.get_top() + LEFT * 0.15 + RIGHT * 0.1 * i, sq.get_top() + LEFT * 0.15 + RIGHT *
                             0.1 * i + UP * 0.08, color=S.WHITE, stroke_width=1.5) for i in range(4)])
        t = mono("T4", 16, S.WHITE).move_to(sq)
        chip_g = VGroup(sq, pins, t).move_to(frame.get_corner(DOWN + RIGHT) + LEFT * 0.45 + UP * 0.45)
        g.add(chip_g)
        g.chip = chip_g
    return g


def s3_label(prefix: str, size: float = 20) -> VGroup:
    """A GREEN S3 prefix label ('reranker/output/marco1/…')."""
    return chip(prefix, STORE_C, size=size, fill=0.12)


def drawer(path: str, plate: str = "", width: float = 4.2, height: float = 0.55, size: float = 20,
           color: str = S.GREY) -> VGroup:
    """One /opt/ml drawer: a front panel with the path, a handle, and a small brass plate (SM_* variable)."""
    front = RoundedRectangle(width=width, height=height, corner_radius=0.06, stroke_color=color,
                             stroke_width=2).set_fill(S.GREY_DARKER, 1)
    handle = Line(LEFT * 0.25, RIGHT * 0.25, color=color, stroke_width=4).move_to(front.get_right() + LEFT * 0.45)
    name = mono(path, size, S.WHITE).move_to(front).align_to(front, LEFT).shift(RIGHT * 0.15)
    g = VGroup(front, handle, name)
    g.front, g.handle, g.name = front, handle, name
    if plate:
        p = chip(plate, MONEY_C, size=size - 4, fill=0.15).next_to(front, RIGHT, buff=0.12)
        g.add(p)
        g.plate = p
    return g


def fence_ring(radius: float, color: str, dashed: bool, stroke: float = 4) -> object:
    """A fence ring around the 'rent a machine' button: ORANGE dashed (account) or BLUE solid (launcher)."""
    c = Circle(radius=radius, stroke_color=color, stroke_width=stroke)
    return DashedVMobject(c, num_dashes=int(radius * 18)) if dashed else c


def step_box(name: str, kind: str = "", machine_name: str = "", width: float = 2.0, size: float = 20,
             color: str = OUR_C) -> VGroup:
    """A pipeline step: BLUE box with the step name, its SageMaker type in small ORANGE text and its machine
    in GREY. .frame, .name, .kind, .machine."""
    b = tag_box(kind or "step", name, machine_name or None, color, width=width, name_size=size + 4,
                sub_size=size - 2, tag_size=size - 4)
    if kind:
        b.tag.set_color(KITCHEN_C)
    b.kind, b.machine = b.tag, b.sub
    return b


def label_mark(ok: bool, size: float = 0.3) -> object:
    """A row label: WHITE ✓ (positive, 1) or RED ✗ (negative, 0)."""
    return mark_ok(size, PASS_C) if ok else mark_bad(size * 0.85, ERR_C)
