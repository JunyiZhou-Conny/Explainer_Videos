"""Shared helpers for CareOneX S2 E10 'Watched and billed: one lookup into CloudWatch, one dollar to the bill'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips, panels, laptop,
terminal, sticky notes and tags. This file adds E10's colours (BRIEF "Colours"), the episode data (READ IN CODE /
TEAM NOTES / MEASURED at CareOneX milestone4 @ b75a300, see ../BRIEF.md SOURCES) and the pieces the scenes share:
the two journey trackers, quick-check / answer cards, evidence / course tags, stamps, born-on chips, the calendar
ribbon, log strips (stderr / stdout), the CloudWatch Logs cylinder, the EMF funnel, metric gauges, smoke detectors
with three state lights, the SNS tray and envelopes, person glyphs, the GREY "in the dark" scrim, and the money
instruments (coin, price tag, coin slot, stopwatch, taxi meter, piggy bank, GOLD-rimmed budget detector).

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"]; one `with self.voiceover(SAY[i])` per SAY
line, in order; PONDER after its SAY block with pause_and_ponder). Narration lives only in ../script.md.

PRIVACY (BRIEF "Things never to do"): never put the account id, the service hostname, any ARN, a log-group suffix, the
13-digit EMF timestamp, an e-mail address, a real caller question or a non-AC215 budget name on screen. Use the
placeholders below. The only question ever shown is QUESTION.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

import numpy as np  # noqa: E402
from manim import (DOWN, LEFT, RIGHT, UP, Arc, Circle, DashedLine, DashedVMobject, Dot, Ellipse, Line,  # noqa: E402,F401
                   Polygon, Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import (AWS_C, BAD_C, CODE_C, GUESS_C, OK_C, PEOPLE, QUERY_C, chip, container,  # noqa: E402,F401
                          mono, sans, serif, tag_box, text_panel)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E10 colours (BRIEF "Colours")
CONT_C = CODE_C            # our retrieve container (BLUE); web on the laptop. Never TEAL.
LIB_C = "#9ADCEB"          # lighter BLUE: the reranker LIBRARY inside retrieve; the rerank segment of the bar
AWS_BOX_C = AWS_C          # CloudWatch Logs, gauges, dashboard, detectors, SNS tray, Cost Explorer (ORANGE)
EMF_C = AWS_C              # the _aws block outline on the EMF strip
STDERR_C = S.GREY          # left edge of a stderr strip (the human line)
STDOUT_C = S.WHITE         # left edge of a stdout strip (EMF line, access line)
HOP_C = S.PINK             # network hops (ALB → task); the search segment edge; used sparingly
QUESTION_C = QUERY_C       # the scripted question, its 80 characters in the log, quick-check / ponder cards
MONEY_C = S.GOLD           # coins, price tags, meters, piggy bank, budget rims. Never a person.
ERR_C = BAD_C              # fallbacks, 5xx, 503, the 1000 ms deadline
STATE_C = {"OK": S.WHITE, "ALARM": ERR_C, "INSUFFICIENT_DATA": S.GREY}
PERSON_GLYPH_C = S.WHITE   # Conny, Caroline, Nadir as glyphs (Nadir never GOLD)
CONNY_C = PEOPLE["Junyi"]  # #9FB4FF, ribbon lane only
CAROLINE_C = PEOPLE["Caroline"]  # PINK, ribbon lane only
SCRIM_OPACITY = 0.6        # "in the dark": a 60 % GREY scrim, never black

# ------------------------------------------------------------------ placeholders (never real values)
ACCOUNT = "<TEAM_ACCOUNT_ID>"
SERVICE_URL = "<SERVICE_URL>"
KB_ID = "<KB_ID>"
EPOCH_MS = "<EPOCH_MS>"
LOG_GROUP = "/aws/ecs/default/ac215-retrieve-<suffix>"
QUESTION = "What is the income limit for MLTSS in New Jersey?"
CURATED_CARD = "MLTSS · $2,982 per month in 2026"

# ------------------------------------------------------------------ the objects (BRIEF "Running example")
NAMESPACE = "CareOneX/Retrieve"
METRICS = ["SearchLatency", "RerankLatency", "RerankFallback", "Lookups"]      # telemetry.py:23-28
DIMENSION = "RerankMode"
DIM_VALUE = "cross_encoder"
RIDE_ALONG = ["RerankStatus", "RerankError", "Passages"]                       # not metrics: no metric cost
DASHBOARD = "AC215-CareOneX"
SNS_TOPIC = "ac215-alerts"
ROLLBACK_ALARM = "default/ac215-retrieve/RollbackAlarm"
# (name, metric, rule, periods) — alarms.sh:26-49, DRY_RUN output (MEASURED); all treat missing data as notBreaching
ALARMS = [("ac215-retrieve-5xx", "HTTPCode_Target_5XX_Count", "Sum ≥ 1", "1 × 300 s"),
          ("ac215-retrieve-rerank-fallbacks", "RerankFallback", "Sum ≥ 3", "1 × 300 s"),
          ("ac215-retrieve-rerank-latency-p95", "RerankLatency", "p95 > 800", "3 × 300 s")]
ALARM_CARDS = [f"{n} · {m} · {r} · {p}" for n, m, r, p in ALARMS]
ROLLBACK_RULE = "> 1 % of requests fail in 2 of 3 one-minute windows"
TEST_ALARM = {"fired": "03:00:22", "ok": "03:01:33", "published": 1, "delivered": 1, "failed": 0}
ROLLBACK_EVENT = "11-12 00:25 UTC: rolled back a deploy · retry at 00:33 went through"

# ------------------------------------------------------------------ the lookup (11-12 17:12 UTC, TEAM NOTES)
SEARCH_MS, RERANK_MS, PASSAGES = 442, 419, 3
TOTAL_MIN_MS = SEARCH_MS + RERANK_MS                                            # 861
LATE = {"RerankLatency": 1003, "RerankFallback": 1, "RerankStatus": "fallback",
        "RerankError": "timeout: over 1000 ms"}                                  # illustrative timing, real path
HUMAN_LINE = ("INFO careonex_retrieve.retriever: retrieve 442ms (planning 0ms) mode=baseline "
              "status=not_requested searches=1 k=3 filter=True hits=3 superseded=0 "
              "rerank=cross_encoder:used 419ms q='What is the income limit for MLTSS in New Jersey?'")
HUMAN_LINE_ROWS = ["INFO careonex_retrieve.retriever: retrieve 442ms (planning 0ms)",
                   "mode=baseline status=not_requested searches=1 k=3 filter=True",
                   "hits=3 superseded=0 rerank=cross_encoder:used 419ms",
                   "q='What is the income limit for MLTSS in New Jersey?'"]
ACCESS_LINE = '"POST /retrieve HTTP/1.1" 200'
EMF_BYTES = 497
EMF_ROWS = ['{"_aws": {"Timestamp": <EPOCH_MS>,',
            '  "CloudWatchMetrics": [{"Namespace": "CareOneX/Retrieve",',
            '    "Dimensions": [["RerankMode"]],',
            '    "Metrics": [{"Name": "SearchLatency", "Unit": "Milliseconds"},',
            '                {"Name": "RerankLatency", "Unit": "Milliseconds"},',
            '                {"Name": "RerankFallback", "Unit": "Count"},',
            '                {"Name": "Lookups", "Unit": "Count"}]}]},',
            ' "RerankMode": "cross_encoder",',
            ' "SearchLatency": 442, "RerankLatency": 419,',
            ' "RerankFallback": 0, "Lookups": 1,',
            ' "RerankStatus": "used", "RerankError": null, "Passages": 3}']
EMF_T2C = {**{m: CONT_C for m in METRICS}, "RerankMode": AWS_C, "_aws": AWS_C, "<EPOCH_MS>": QUESTION_C}
LOG_24H = {"lines": 14566, "lookups": 8}                                        # monitoring.md:231-232
STREAMS = {"logging": "standard error", "print": "standard output"}           # MEASURED library defaults

# ------------------------------------------------------------------ code (CareOneX b75a300, verbatim)
HEALTH_PY = '''@app.get("/health")
def health() -> dict:
    mode = configured_rerank_mode()
    if mode == "none":
        return {"ok": True, "mock": True} if config.mock_mode() else {"ok": True}
    body: dict = {"ok": True, "rerank_mode": mode}
    if mode == "cross_encoder":  # ok stays true without the model: lookups still answer, in Bedrock's order
        body["reranker"] = cross_encoder_reranker.process_reranker().health()
    return body'''                                                             # app.py:91-99
HEALTH_HIGHLIGHT = 6                                                           # 0-based line of app.py:96
RETRIEVER_TAIL = '''log.info("retrieve %dms (planning %dms) mode=%s ... q=%r",
         latency_ms, planning_latency_ms, mode, ..., query[:80])
telemetry.emit(result)
return result'''                                                               # retriever.py:636-639 (condensed)
EMIT_PY = '''def emit(result: Any) -> None:
    """Print the record on a line of its own when CAREONEX_EMF=1. print, not logging:
    a logger prefix such as 'INFO:...' stops CloudWatch from parsing the line."""
    if not enabled():
        return
    try:
        print(json.dumps(emf_record(result)), flush=True)
    except Exception as exc:  # monitoring must never break a lookup
        log.warning("EMF record not written: %s", exc)'''                    # telemetry.py:55-63
ENABLED_PY = '''def enabled() -> bool:
    return os.environ.get(ENV, "").strip() == "1"'''                          # telemetry.py:31-32
ALARM_DIM = "--dimensions Name=RerankMode,Value=cross_encoder"                 # alarms.sh:44
EMF_SWITCH_FILE = "deploy/retrieve/express-service.json:16-17"
NOT_COUNTED = [("failed lookup", "Bedrock raises → 502 upstream_unavailable"), ("POST /rerank", "no emit"),
               ("mock mode", "no emit"), ("just up (laptop)", "CAREONEX_EMF not set")]
TWIN_LINE = "METRIC val_ndcg5=0.937200"                                         # E7's PrintToGraph

# ------------------------------------------------------------------ dashboard (deploy/monitoring/dashboard.json)
DASH_TEXT = ["CareOneX retrieve: is each lookup answered, and answered well?",
             "A reranker fallback is not an error: the caller still gets Bedrock's order,",
             "so it shows here and not in the 5xx count."]
# (title, x, y, w, h, source, annotations) in grid units (24 columns)
DASH_PANELS = [("Lookups per 5 minutes", 0, 2, 6, 6, "EMF", []),
               ("Rerank latency (ms)", 6, 2, 6, 6, "EMF", [("p95 alarm", 800), ("fallback deadline", 1000)]),
               ("Reranker fallbacks (Bedrock order kept)", 12, 2, 6, 6, "EMF", [("alarm", 3)]),
               ("Search latency, Bedrock (ms)", 18, 2, 6, 6, "EMF", []),
               ("HTTP 5xx from the service", 0, 8, 8, 6, "AWS/ApplicationELB", [("alarm", 1)]),
               ("Response time at the load balancer, p95 (s)", 8, 8, 8, 6, "AWS/ApplicationELB", []),
               ("Container CPU and memory (%)", 16, 8, 8, 6, "AWS/ECS", []),
               ("Reranker training job: loss and validation NDCG@5", 0, 14, 24, 6,
                "/aws/sagemaker/TrainingJobs", [])]
DASH_ROWS = [("answered well?", 2), ("answered?", 8), ("trained well?", 14)]
DASH_PLACEHOLDERS = ["<LOAD_BALANCER>", "<TARGET_GROUP>", "<TRAINING_JOB>"]

# ------------------------------------------------------------------ percentiles (MEASURED arithmetic)
FAST_MS, SLOW_MS = 300, 3000
TEAM_SPLIT = (95, 5, 435)                                                       # monitoring.md:71-72
# (slow count, average ms, nearest-rank p95 ms): the walk back from 90/10 to 96/4
DOT_STEPS = [(10, 570, 3000), (9, 543, 3000), (8, 516, 3000), (7, 489, 3000), (6, 462, 3000), (4, 408, 300)]
BIN_0315 = [571, 590, 612]                                                      # p50 590, p95 612


def average_ms(slow: int, n: int = 100) -> float:
    return ((n - slow) * FAST_MS + slow * SLOW_MS) / n


def p95_nearest_rank(slow: int, n: int = 100) -> int:
    values = sorted([FAST_MS] * (n - slow) + [SLOW_MS] * slow)
    return values[int(np.ceil(0.95 * n)) - 1]


# ------------------------------------------------------------------ stopwatch ticks (TEAM NOTES)
DEADLINE_MS = 1000
STOPWATCH_TICKS = [(165, "MacBook median", S.WHITE), (559, "4 vCPU median", S.WHITE),
                   (800, "p95 alarm", AWS_C), (976, "2 vCPU median · 4 of 20 fell back", "#F59A8F"),
                   (1000, "deadline", ERR_C)]
WHICH_ALARM = [("slow model", "p95 first, then fallbacks"), ("missing model", "fallbacks only"),
               ("Bedrock failing", "5xx (502)"), ("task dead", "")]

# ------------------------------------------------------------------ money (TEAM NOTES + MEASURED arithmetic)
PRICES = [("about $50/month", "m3-request/README.md:49 (+2 files)"),
          ("$1.70/day", "2-deployment-ecs-express.md:220"),
          ("$2.50–3/day", "2-deployment-ecs-express.md:221"),
          ("$3 to $4 a day", "TEAM_SETUP.md:730"),
          ("$5.6–6.1/day · $170–185 / 30 days", "deploy/retrieve/README.md:69-72")]
# (tag index, size, receipt, arithmetic)
RECONCILE = [(1, "1 vCPU", "task + ALB", "× 30 = $51 ≈ $50/month"), (2, "2 vCPU", "task + ALB", "= $2.93/day"),
             (3, "2 vCPU", "task + ALB + IPv4", "runbook row: $3.3–3.8/day"),
             (4, "4 vCPU", "task + ALB + IPv4", "the one that ran")]
RECEIPT = [("Fargate 4 vCPU / 8 GB", "$0.197"), ("ALB", "$0.023"), ("public IPv4", "$0.015–0.035"),
           ("per hour", "$0.235–0.255"), ("per day", "$5.64–6.12")]
M3_TOTAL = "≈ $79–92"                                                           # INFERRED (dates × list prices)
TAXI_TIMELINE = [("11-11 23:04", "started, 2 vCPU"), ("23:23", "resized to 4"), ("23:32", "old task drained"),
                 ("11-26", "deleted (hour unknown)")]
NOVA = {"in": "$3 / M tokens", "out": "$12 / M tokens", "tok_per_s": 25, "listen_5min": "$0.0225",
        "talk_2min": "$0.036", "table": "$0.06–0.08 per 5-minute test"}
TRAINING = {"seconds": 319, "rate": "$0.736/h", "cost": "$0.065", "ghost_s": 1335, "ghost_cost": "≈ $0.52"}
IDLE_WEEK = "≈ $40"                                                              # $39.48–42.84, 605–657×
BUDGETS = [("AC215-Bedrock-Monthly", "$30", "09-29 · M1"), ("AC215-SageMaker-Monthly", "$40", "11-04 · M3"),
           ("(unnamed) all services", "$200", "?")]
BUDGET_TICKS = ["50 %", "80 %", "100 %", "100 % forecast"]
RENT = [("secret ac215/retrieve-api-key", "$0.40 / month, flat", "A16"),
        ("3 CloudWatch alarms", "≈ $0.10 each / month", "A11"),
        ("SageMaker log groups", "never expire", None), ("S3 bucket, versioned", "old copies kept", None)]
CENTS_OR_FREE = ["ECR images ≈ $0.05/month", "S3 Vectors: cents", "DVC snapshots", "dashboard", "cluster default",
                 "task-definition revisions", "IAM roles", "SNS topic", "budgets"]
IDLE_TOTAL = "≈ $1–2 a month"                                                   # INFERRED
CHECK_YOU = ["aws budgets describe-budget --account-id \"$ACCT\" \\\n  --budget-name AC215-Bedrock-Monthly --query …",
             "aws ecs list-services --cluster default",
             "aws sagemaker list-training-jobs --status-equals InProgress"]
CHECK_OWNER = ["Cost Explorer by service, 11-11 → 11-26", "the $200 budget",
               "AWS/Billing EstimatedCharges (includes production)"]
CHECK_NEVER = [("aws cloudwatch set-alarm-state", "e-mails the team"),
               ("aws cloudwatch delete-alarms", "removes the watchers"),
               ("aws secretsmanager get-secret-value", "prints a secret")]
AGENTS_RULE_3 = ("Ask before anything that costs money or creates, changes or deletes AWS resources. "
                 "Read-only describe, list and get calls are fine, except those that print secrets.")

# ------------------------------------------------------------------ trackers
TRACK_P1 = ["lookup", "two lines", "log group", "funnel", "four metrics", "dashboard / alarm", "inbox"]
TRACK_P2 = ["coin slot", "stopwatch", "taxi meter", "piggy bank", "budget", "who sees it"]


def tracker(stops: list[str], active: int | str | None = None, done_through: int | None = None,
            size: float = 18, lit_color: str = HOP_C) -> VGroup:
    """The journey strip for the top edge. `active` (index or label) is lit; stops up to `done_through` are
    GREY-filled (passed). Returns VGroup with .stops (chips) and .arrows."""
    if isinstance(active, str):
        active = stops.index(active)
    if done_through is None and active is not None:
        done_through = active - 1
    chips = []
    for i, name in enumerate(stops):
        on = i == active
        passed = done_through is not None and i <= done_through and not on
        chips.append(chip(name, lit_color if on else (S.GREY if passed else S.GREY_DARK), size=size,
                          mono_font=False, fill=0.35 if on else (0.18 if passed else 0.06)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.28)
    arrows = [Line(a.get_right() + RIGHT * 0.03, b.get_left() + LEFT * 0.03, color=S.GREY_DARK, stroke_width=2)
              for a, b in zip(chips, chips[1:])]
    g = VGroup(row, *arrows)
    if g.width > 12.6:
        g.scale_to_fit_width(12.6)
    g.to_edge(UP, buff=0.15)
    g.stops, g.arrows = chips, arrows
    return g


def p1_tracker(active: int | str | None = None, size: float = 18) -> VGroup:
    return tracker(TRACK_P1, active, size=size)


def p2_tracker(active: int | str | None = None, size: float = 18) -> VGroup:
    return tracker(TRACK_P2, active, size=size, lit_color=MONEY_C)


def label_strip(text: str, size: float = 20) -> VGroup:
    """A single GREY label in place of the tracker ("in the light / in the dark", "recap")."""
    return chip(text, S.GREY, size=size, mono_font=False, fill=0.06).to_edge(UP, buff=0.15)


# ------------------------------------------------------------------ cards and tags
def _card(body, color, width):
    if body.width > width - 0.4:
        body.scale_to_fit_width(width - 0.4)
    bg = RoundedRectangle(width=body.width + 0.4, height=body.height + 0.34, corner_radius=0.12,
                          stroke_color=color, stroke_width=2).set_fill(S.BG, 0.96)
    body.move_to(bg)
    g = VGroup(bg, body)
    g.bg, g.body = bg, body
    return g


def quick_check(question: str, width: float = 7.5, size: float = 26) -> VGroup:
    """A YELLOW quick-check card (no timer). Swap the answer in with answer_card()."""
    inner = VGroup(sans("QUICK CHECK", 20, QUESTION_C), serif(question, size)).arrange(DOWN, buff=0.14,
                                                                                      aligned_edge=LEFT)
    return _card(inner, QUESTION_C, width)


def answer_card(answer: str, width: float = 7.5, size: float = 26, color: str = OK_C) -> VGroup:
    """The answer to a quick check or ponder (GREEN outline; pass GUESS_C for an INFERRED answer)."""
    return _card(serif(answer, size), color, width)


def headline_card(text: str, width: float = 9.0, size: float = 32, color: str = S.WHITE) -> VGroup:
    """A centred statement card ("Every light is green. ...")."""
    return _card(serif(text, size, color), color, width)


EVIDENCE = {"code": "READ IN CODE", "notes": "TEAM NOTES", "measured": "MEASURED", "inferred": "INFERRED",
            "live": "CAPTURED LIVE", "illustration": "ILLUSTRATION", "illustrative": "ILLUSTRATIVE"}


def evidence_tag(kind: str, note: str | None = None, size: float = 20) -> VGroup:
    """Source tag; INFERRED is PURPLE and filled, the rest GREY outlines."""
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
    """GREY "Course version: AC215 L18 · alive vs ready" chip."""
    t = sans(f"Course version: {text}", size, S.GREY)
    if t.width > 6.0:
        t.scale_to_fit_width(6.0)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2).move_to(t)
    return VGroup(bg, t)


def see_chips(*eps: str, size: float = 20) -> VGroup:
    return VGroup(sans("see", size, S.GREY), *[chip(e, S.GREY, size=size) for e in eps]).arrange(RIGHT, buff=0.12)


def born_on(when: str, who: str, what: str, size: float = 20) -> VGroup:
    """Born-on chip, e.g. born_on("11-12 00:02 UTC", "Caroline", "9ff2c97")."""
    return chip(f"{when} · {who} · {what}", PEOPLE.get(who, S.GREY), size=size, mono_font=False, fill=0.12)


def stamp(label: str, color: str = ERR_C, size: float = 26, angle: float = 0.18) -> VGroup:
    """A rubber stamp ("deleted 11-26", "M3"): bold text in a double outline."""
    t = sans(label.upper(), size, color, weight="BOLD")
    r1 = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.06, stroke_color=color,
                          stroke_width=3.5).move_to(t)
    r2 = RoundedRectangle(width=t.width + 0.55, height=t.height + 0.45, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5).move_to(t)
    return VGroup(r2, r1, t).rotate(angle)


def deleted_stamp(size: float = 22) -> VGroup:
    return stamp("deleted 11-26", ERR_C, size=size)


def illustration_label(note: str = "illustration", size: float = 18) -> VGroup:
    return evidence_tag("illustration", None, size) if note == "illustration" else \
        VGroup(evidence_tag("illustration", None, size), serif(note, size + 2, S.GREY)).arrange(RIGHT, buff=0.15)


# ------------------------------------------------------------------ calendar ribbon (dates, UTC)
def date_ribbon(days: list[str], y: float = -3.25, x0: float = -6.0, x1: float = 6.0, size: float = 18,
                marks: dict[str, str] | None = None) -> VGroup:
    """A flat ribbon with evenly spaced day labels ("11-11", "11-12", ...). .x(day) gives a label's x;
    `marks` maps a day to a small caption above it (e.g. {"11-26": "deleted"})."""
    g = VGroup(Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=2.5))
    step = (x1 - x0) / max(1, len(days) - 1)
    xs = {d: x0 + i * step for i, d in enumerate(days)}
    for d, x in xs.items():
        g.add(Line([x, y - 0.08, 0], [x, y + 0.08, 0], color=S.GREY, stroke_width=2))
        g.add(mono(d, size, S.GREY).move_to([x, y - 0.3, 0]))
        if marks and d in marks:
            g.add(sans(marks[d], size, S.WHITE).move_to([x, y + 0.3, 0]))
    g.x = lambda d: xs[d]
    return g


# ------------------------------------------------------------------ our boxes
def svc(name: str, sub: str | None = None, width: float = 2.2, height: float | None = None, **kw) -> VGroup:
    """A BLUE CONTAINER card for one of our services."""
    kw.setdefault("name_size", 24)
    kw.setdefault("sub_size", 18)
    return container(name, sub, width=width, height=height, **kw)


def library_box(name: str = "reranker", sub: str | None = None, **kw) -> VGroup:
    """A lighter-BLUE box tagged LIBRARY, nested inside a container."""
    kw.setdefault("width", 2.0)
    kw.setdefault("name_size", 20)
    kw.setdefault("sub_size", 18)
    return tag_box("library", name, sub, LIB_C, **kw)


def aws_box(name: str, sub: str | None = None, **kw) -> VGroup:
    """ORANGE AWS box with tag AWS."""
    kw.setdefault("width", 2.4)
    kw.setdefault("name_size", 20)
    kw.setdefault("sub_size", 18)
    return tag_box("aws", name, sub, AWS_BOX_C, **kw)


def dashed_outline(mob, color: str = AWS_C, buff: float = 0.15, num_dashes: int = 50,
                   corner_radius: float = 0.15, stroke_width: float = 2.5) -> VGroup:
    r = RoundedRectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, corner_radius=corner_radius,
                         stroke_color=color, stroke_width=stroke_width).move_to(mob)
    return DashedVMobject(r, num_dashes=num_dashes)


def fargate_task(name: str = "retrieve", width: float = 2.4, height: float = 1.1, label: bool = True) -> VGroup:
    """BLUE container inside a dashed ORANGE microVM outline. .box, .outline, .label"""
    box = svc(name, None, width=width, height=height)
    out = dashed_outline(box, AWS_C, buff=0.22)
    lab = sans("FARGATE TASK", 18, AWS_C).next_to(out, UP, buff=0.06).align_to(out, LEFT)
    g = VGroup(out, box, lab) if label else VGroup(out, box)
    g.box, g.outline, g.label = box, out, lab
    return g


def health_lamp(ok: bool = True, size: float = 18) -> VGroup:
    """The little /health lamp on a box (green dot + label)."""
    d = Dot(radius=0.09, color=OK_C if ok else ERR_C)
    return VGroup(d, mono("/health", size, S.GREY).next_to(d, RIGHT, buff=0.08))


def passage_card(text: str, width: float = 2.6, size: float = 18, color: str = S.WHITE, pinned: bool = False) -> VGroup:
    """One returned passage as a small card; pinned=True adds a GREY pin glyph on its left. .pin"""
    t = serif(text, size, color)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    bg = RoundedRectangle(width=width, height=t.height + 0.24, corner_radius=0.06, stroke_color=S.GREY,
                          stroke_width=1.5).set_fill(S.GREY_DARKER, 1)
    t.move_to(bg)
    g = VGroup(bg, t)
    g.pin = None
    if pinned:
        head = Circle(radius=0.07, stroke_width=0).set_fill(S.GREY, 1)
        pin = VGroup(head, Line(head.get_bottom(), head.get_bottom() + DOWN * 0.14, color=S.GREY, stroke_width=2))
        pin.next_to(bg, LEFT, buff=0.06)
        g.add(pin)
        g.pin = pin
    return g


def status_badge(text: str = "200 OK", color: str = S.WHITE, size: float = 22) -> VGroup:
    return chip(text, color, size=size, fill=0.15)


# ------------------------------------------------------------------ logs and EMF
def log_strip(text: str | list[str], stream: str = "stderr", size: float = 18, width: float | None = None,
              t2c: dict[str, str] | None = None, emf: bool = False) -> VGroup:
    """A paper strip carrying a log line: GREY left edge for stderr, WHITE for stdout. emf=True outlines the
    strip's first row (the _aws block) ORANGE. .panel, .edge, .aws"""
    edge_c = STDERR_C if stream == "stderr" else STDOUT_C
    panel = text_panel(text if isinstance(text, list) else [text], size=size, width=width, t2c=t2c,
                       border=S.GREY_DARK)
    edge = Line(panel.bg.get_corner(UP + LEFT) + RIGHT * 0.04, panel.bg.get_corner(DOWN + LEFT) + RIGHT * 0.04,
                color=edge_c, stroke_width=7)
    g = VGroup(panel, edge)
    g.panel, g.edge, g.aws = panel, edge, None
    if emf:
        aws = RoundedRectangle(width=panel.rows[0].width + 0.16, height=panel.rows[0].height + 0.12,
                               corner_radius=0.05, stroke_color=EMF_C, stroke_width=2.5).move_to(panel.rows[0])
        g.add(aws)
        g.aws = aws
    return g


def emf_strip(size: float = 16, width: float | None = None, rows: list[str] | None = None) -> VGroup:
    """The EMF JSON as a WHITE-edged stdout strip with the _aws rows outlined ORANGE; metric names BLUE,
    RerankMode ORANGE, <EPOCH_MS> YELLOW. .panel.rows[i]"""
    rows = rows or EMF_ROWS
    g = log_strip(rows, "stdout", size=size, width=width, t2c=EMF_T2C)
    top = VGroup(*g.panel.rows[:7])
    aws = DashedVMobject(RoundedRectangle(width=top.width + 0.16, height=top.height + 0.14, corner_radius=0.06,
                                          stroke_color=EMF_C, stroke_width=2.5).move_to(top), num_dashes=40)
    g.add(aws)
    g.aws = aws
    return g


def door(number: int, label: str, size: float = 18) -> VGroup:
    """A numbered output door on a container's right edge: 1 stdout (WHITE), 2 stderr (GREY)."""
    c = STDOUT_C if number == 1 else STDERR_C
    r = RoundedRectangle(width=0.36, height=0.56, corner_radius=0.05, stroke_color=c, stroke_width=3).set_fill(c, 0.12)
    g = VGroup(r, mono(str(number), size, c).move_to(r), sans(label, size, c).next_to(r, RIGHT, buff=0.08))
    g.frame = r
    return g


def log_cylinder(label: str = "CloudWatch Logs", sub: str | None = "30 days", width: float = 2.2,
                 height: float = 1.5, size: float = 18) -> VGroup:
    """An ORANGE cylinder (a log group). .body, .top"""
    top = Ellipse(width=width, height=0.4, stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.12)
    bot = Ellipse(width=width, height=0.4, stroke_color=AWS_C, stroke_width=3).shift(DOWN * height)
    sides = VGroup(Line(top.get_left(), bot.get_left(), color=AWS_C, stroke_width=3),
                   Line(top.get_right(), bot.get_right(), color=AWS_C, stroke_width=3))
    body = VGroup(sides, bot, top)
    lab = VGroup(sans(label, size, AWS_C))
    if sub:
        lab.add(mono(sub, size - 2, S.GREY))
    lab.arrange(DOWN, buff=0.06).move_to(VGroup(top, bot)).shift(DOWN * 0.1)
    if lab.width > width - 0.2:
        lab.scale_to_fit_width(width - 0.2)
    g = VGroup(body, lab)
    g.body, g.top = body, top
    return g


def funnel(label: str = "EMF extractor (CloudWatch Logs)", width: float = 2.4, height: float = 2.0,
           size: float = 18) -> VGroup:
    """An ORANGE funnel, mouth up. .mouth (the lip line), .spout (bottom point)"""
    w, h = width, height
    shape = Polygon([-w / 2, h / 2, 0], [w / 2, h / 2, 0], [0.18, -h / 4, 0], [0.18, -h / 2, 0], [-0.18, -h / 2, 0],
                    [-0.18, -h / 4, 0], stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.08)
    mouth = Line([-w / 2, h / 2, 0], [w / 2, h / 2, 0], color=AWS_C, stroke_width=5)
    lab = sans(label, size, AWS_C).next_to(shape, UP, buff=0.12)
    g = VGroup(shape, mouth, lab)
    g.mouth, g.spout, g.label = mouth, shape.get_bottom(), lab
    return g


def gauge(name: str, value: str | None = None, dim: str | None = f"{DIMENSION}={DIM_VALUE}", radius: float = 0.42,
          size: float = 16, color: str = AWS_C, needle: float = 0.35) -> VGroup:
    """A small ORANGE metric gauge: half-dial with a needle (0..1), name under it, optional value and dimension tag.
    .dial, .needle"""
    dial = Arc(radius=radius, start_angle=0, angle=np.pi, color=color, stroke_width=3)
    ang = np.pi * (1 - needle)
    nd = Line([0, 0, 0], [radius * 0.85 * np.cos(ang), radius * 0.85 * np.sin(ang), 0], color=S.WHITE,
              stroke_width=3)
    base = Line([-radius, 0, 0], [radius, 0, 0], color=color, stroke_width=2)
    parts = [dial, base, nd]
    g = VGroup(*parts)
    lab = VGroup(mono(name, size, CONT_C))
    if value is not None:
        lab.add(mono(value, size, S.WHITE))
    if dim:
        lab.add(mono(dim, size - 2, AWS_C))
    lab.arrange(DOWN, buff=0.04).next_to(base, DOWN, buff=0.08)
    g.add(lab)
    g.dial, g.needle = dial, nd
    return g


def no_mark(size: float = 0.5, color: str = ERR_C, stroke: float = 8) -> VGroup:
    """A big RED ✗."""
    return VGroup(Line([-size / 2, -size / 2, 0], [size / 2, size / 2, 0], color=color, stroke_width=stroke),
                  Line([-size / 2, size / 2, 0], [size / 2, -size / 2, 0], color=color, stroke_width=stroke))


def speech_bubble(text: str, color: str = QUESTION_C, size: float = 20, width: float | None = None) -> VGroup:
    t = serif(text, size, color)
    if width and t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    bg = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.18, stroke_color=color,
                          stroke_width=2).set_fill(S.BG, 0.95).move_to(t)
    tail = Polygon(bg.get_bottom() + LEFT * 0.25, bg.get_bottom() + LEFT * 0.05, bg.get_bottom() + LEFT * 0.35 + DOWN * 0.25,
                   stroke_color=color, stroke_width=2).set_fill(S.BG, 0.95)
    return VGroup(tail, bg, t)


# ------------------------------------------------------------------ alarms and notification
def smoke_detector(label: str | None = None, state: str | None = "OK", size: float = 16, radius: float = 0.38,
                   color: str = AWS_C, lights: bool = True) -> VGroup:
    """An ORANGE ceiling smoke detector with three state lights (OK WHITE / ALARM RED / INSUFFICIENT_DATA GREY);
    `state` picks the lit one. Use set_state(det, "ALARM") for the Transform target. .disc, .lights, .label"""
    disc = Circle(radius=radius, stroke_color=color, stroke_width=3).set_fill(color, 0.12)
    ring = Circle(radius=radius * 0.55, stroke_color=color, stroke_width=1.5)
    g = VGroup(disc, ring)
    g.lights = VGroup()
    if lights:
        for i, st in enumerate(("OK", "ALARM", "INSUFFICIENT_DATA")):
            d = Dot(radius=0.06, color=STATE_C[st]).set_opacity(1.0 if st == state else 0.2)
            d.move_to(disc.get_center() + RIGHT * (i - 1) * radius * 0.45 + DOWN * radius * 0.25)
            g.lights.add(d)
        g.add(g.lights)
    g.label = None
    if label:
        g.label = mono(label, size, color).next_to(disc, DOWN, buff=0.1)
        g.add(g.label)
    g.disc = disc
    return g


def set_state(det: VGroup, state: str) -> VGroup:
    """A copy of det.lights with `state` lit (Transform det.lights into it)."""
    out = det.lights.copy()
    for d, st in zip(out, ("OK", "ALARM", "INSUFFICIENT_DATA")):
        d.set_opacity(1.0 if st == state else 0.2)
    return out


def state_word(state: str, size: float = 20) -> VGroup:
    return chip(state, STATE_C[state], size=size, fill=0.15)


def bucket(width: float = 0.6, height: float = 0.9, empty: bool = False, color: str = S.GREY) -> VGroup:
    """A 5-minute bucket on a metric chart: a solid box, or dashed when it holds no data (notBreaching)."""
    r = Rectangle(width=width, height=height, stroke_color=color, stroke_width=2)
    return DashedVMobject(r, num_dashes=16) if empty else VGroup(r)


def envelope(width: float = 0.7, height: float = 0.45, color: str = S.WHITE) -> VGroup:
    """A WHITE envelope (an SNS e-mail). Never GOLD."""
    r = Rectangle(width=width, height=height, stroke_color=color, stroke_width=2.5).set_fill(S.BG, 1)
    flap = VGroup(Line(r.get_corner(UP + LEFT), r.get_center() + DOWN * height * 0.1, color=color, stroke_width=2),
                  Line(r.get_corner(UP + RIGHT), r.get_center() + DOWN * height * 0.1, color=color, stroke_width=2))
    return VGroup(r, flap)


def mail_tray(label: str = SNS_TOPIC, width: float = 1.8, size: float = 18) -> VGroup:
    """The SNS mailing tray (ORANGE)."""
    tray = Polygon([-width / 2, 0.25, 0], [-width / 2 + 0.15, -0.25, 0], [width / 2 - 0.15, -0.25, 0],
                   [width / 2, 0.25, 0], stroke_color=AWS_C, stroke_width=3).set_fill(AWS_C, 0.1)
    g = VGroup(tray, VGroup(sans("SNS", size - 2, AWS_C), mono(label, size, AWS_C)).arrange(DOWN, buff=0.04)
               .next_to(tray, DOWN, buff=0.08))
    g.tray = tray
    return g


def person(name: str | None = None, size: float = 0.5, label_size: float = 18, color: str = PERSON_GLYPH_C) -> VGroup:
    """A WHITE person glyph (head + shoulders), optional name under it. .head"""
    head = Circle(radius=size * 0.22, stroke_color=color, stroke_width=2.5)
    body = Arc(radius=size * 0.38, start_angle=0, angle=np.pi, color=color, stroke_width=2.5)
    body.next_to(head, DOWN, buff=0.04)
    g = VGroup(head, body)
    g.head = head
    if name:
        g.add(sans(name, label_size, color).next_to(body, DOWN, buff=0.06))
    return g


def inbox(count: int | None = None, size: float = 0.5) -> VGroup:
    """A generic inbox: a person glyph with a small mailbox. No address is ever drawn."""
    p = person(None, size)
    box = Rectangle(width=size * 0.7, height=size * 0.45, stroke_color=S.WHITE, stroke_width=2).next_to(p, RIGHT, buff=0.1)
    g = VGroup(p, box)
    if count is not None:
        g.add(mono(str(count), 18, S.WHITE).move_to(box))
    return g


def key_glyph(size: float = 0.4, color: str = S.WHITE) -> VGroup:
    """A WHITE key (Conny's ViewBudget key; the owner's key to Cost Explorer)."""
    ring = Circle(radius=size * 0.25, stroke_color=color, stroke_width=3)
    shaft = Line(ring.get_right(), ring.get_right() + RIGHT * size, color=color, stroke_width=3)
    teeth = VGroup(*[Line(shaft.get_end() + LEFT * size * f, shaft.get_end() + LEFT * size * f + DOWN * size * 0.18,
                          color=color, stroke_width=3) for f in (0.05, 0.3)])
    return VGroup(ring, shaft, teeth)


def padlock(size: float = 0.45, color: str = S.WHITE) -> VGroup:
    body = RoundedRectangle(width=size, height=size * 0.75, corner_radius=0.05, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.1)
    shackle = Arc(radius=size * 0.3, start_angle=0, angle=np.pi, color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=0)
    return VGroup(body, shackle)


def scrim(mob, buff: float = 0.12, opacity: float = SCRIM_OPACITY) -> Rectangle:
    """The 60 % GREY "in the dark" scrim over a part of the map (never black)."""
    return Rectangle(width=mob.width + 2 * buff, height=mob.height + 2 * buff, stroke_width=0) \
        .set_fill(S.GREY_DARK, opacity).move_to(mob)


# ------------------------------------------------------------------ money (all GOLD)
def coin(radius: float = 0.14) -> VGroup:
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    return VGroup(c, sans("$", max(12, int(radius * 110)), S.BG).move_to(c))


def price_tag(price: str, source: str | None = None, size: float = 24, src_size: float = 16) -> VGroup:
    """A GOLD price tag (a pentagon label with a hole) and, optionally, its file path in GREY under it.
    .tag, .price, .source"""
    t = mono(price, size, MONEY_C)
    w, h = t.width + 0.55, t.height + 0.32
    shape = Polygon([-w / 2, h / 2, 0], [w / 2 - 0.2, h / 2, 0], [w / 2, 0, 0], [w / 2 - 0.2, -h / 2, 0],
                    [-w / 2, -h / 2, 0], stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.1)
    hole = Circle(radius=0.05, stroke_color=MONEY_C, stroke_width=1.5).move_to(shape.get_right() + LEFT * 0.17)
    t.move_to(shape).shift(LEFT * 0.12)
    g = VGroup(shape, hole, t)
    g.tag, g.price, g.source = shape, t, None
    if source:
        g.source = mono(source, src_size, S.GREY).next_to(shape, DOWN, buff=0.08)
        g.add(g.source)
    return g


def meter_frame(title: str, unit: str, width: float = 2.6, height: float = 2.4, size: float = 18) -> VGroup:
    """A dark GOLD-outlined instrument frame with title and unit ("coin slot" / "per call"). .frame"""
    frame = RoundedRectangle(width=width, height=height, corner_radius=0.15, stroke_color=MONEY_C,
                             stroke_width=2.5).set_fill(S.GREY_DARKER, 1)
    head = VGroup(sans(title.upper(), size, MONEY_C), serif(unit, size + 2, S.GREY)).arrange(DOWN, buff=0.04)
    head.next_to(frame.get_top(), DOWN, buff=0.12)
    g = VGroup(frame, head)
    g.frame = frame
    return g


def coin_slot(width: float = 1.2) -> VGroup:
    """A GOLD coin slot: a plate with a dark slit. .slit"""
    plate = RoundedRectangle(width=width, height=width * 0.7, corner_radius=0.1, stroke_color=MONEY_C,
                             stroke_width=3).set_fill(MONEY_C, 0.12)
    slit = RoundedRectangle(width=width * 0.12, height=width * 0.45, corner_radius=0.03, stroke_width=0) \
        .set_fill(S.BG, 1).move_to(plate)
    g = VGroup(plate, slit)
    g.slit = slit
    return g


def stopwatch(radius: float = 1.0, ticks: list[tuple[float, str, str]] | None = None, full_scale: float = 1000,
              size: float = 16, color: str = MONEY_C) -> VGroup:
    """A stopwatch dial (0 at the top, clockwise). `ticks` = [(value, label, colour)] at value/full_scale of a turn.
    .hand (rotate about .center), .angle(v) gives the hand angle for value v, .ticks"""
    face = Circle(radius=radius, stroke_color=color, stroke_width=3).set_fill(S.GREY_DARKER, 1)
    crown = Rectangle(width=0.22, height=0.16, stroke_color=color, stroke_width=2.5).next_to(face, UP, buff=0)
    center = face.get_center()

    def angle(v: float) -> float:
        return np.pi / 2 - 2 * np.pi * (v / full_scale)

    hand = Line(center, center + radius * 0.85 * np.array([np.cos(angle(0)), np.sin(angle(0)), 0]),
                color=S.WHITE, stroke_width=4)
    g = VGroup(face, crown, hand, Dot(center, radius=0.05, color=S.WHITE))
    g.ticks = VGroup()
    for v, lab, c in ticks or []:
        a = angle(v)
        d = np.array([np.cos(a), np.sin(a), 0])
        tk = Line(center + d * radius * 0.82, center + d * radius, color=c, stroke_width=4)
        tl = mono(str(lab), size, c).move_to(center + d * (radius + 0.35))
        g.ticks.add(VGroup(tk, tl))
    g.add(g.ticks)
    g.hand, g.center, g.angle, g.face = hand, center, angle, face
    return g


def taxi_meter(reading: str = "$0.00", sub: str = "per day", width: float = 2.8, size: float = 30,
               passengers: int | None = 0) -> VGroup:
    """E8's GOLD taxi meter (callback): dark display with a GOLD reading; optional "passengers: 0".
    Replace .reading with meter_reading(). .display, .reading"""
    disp = RoundedRectangle(width=width, height=0.8, corner_radius=0.1, stroke_color=MONEY_C,
                            stroke_width=3).set_fill(S.GREY_DARKER, 1)
    rd = mono(reading, size, MONEY_C).move_to(disp)
    if rd.width > width - 0.2:
        rd.scale_to_fit_width(width - 0.2)
    head = sans("METER", 18, MONEY_C).next_to(disp, UP, buff=0.08).align_to(disp, LEFT)
    g = VGroup(disp, rd, head, serif(sub, 20, S.GREY).next_to(disp, DOWN, buff=0.08))
    if passengers is not None:
        g.add(mono(f"passengers: {passengers}", 18, S.WHITE).next_to(disp, UP, buff=0.08).align_to(disp, RIGHT))
    g.display, g.reading = disp, rd
    return g


def meter_reading(meter: VGroup, text: str, size: float = 30):
    """The Text to Transform meter.reading into."""
    t = mono(text, size, MONEY_C).move_to(meter.display)
    if t.width > meter.display.width - 0.2:
        t.scale_to_fit_width(meter.display.width - 0.2)
    return t


def piggy_bank(width: float = 1.6, color: str = MONEY_C) -> VGroup:
    """A GOLD piggy bank (storage rent): body ellipse, ear, snout, two legs, a coin slit on top. .slit"""
    body = Ellipse(width=width, height=width * 0.68, stroke_color=color, stroke_width=3).set_fill(color, 0.12)
    snout = RoundedRectangle(width=width * 0.16, height=width * 0.22, corner_radius=0.04, stroke_color=color,
                             stroke_width=3).next_to(body, RIGHT, buff=-0.05)
    ear = Polygon(body.get_top() + RIGHT * width * 0.18, body.get_top() + RIGHT * width * 0.3 + UP * 0.18,
                  body.get_top() + RIGHT * width * 0.36 + DOWN * 0.02, stroke_color=color, stroke_width=3)
    legs = VGroup(*[Line(body.get_bottom() + RIGHT * dx + UP * 0.05, body.get_bottom() + RIGHT * dx + DOWN * 0.18,
                         color=color, stroke_width=5) for dx in (-width * 0.22, width * 0.22)])
    slit = Line(body.get_top() + LEFT * 0.15 + DOWN * 0.08, body.get_top() + RIGHT * 0.1 + DOWN * 0.08,
                color=S.BG, stroke_width=5)
    g = VGroup(body, snout, ear, legs, slit)
    g.slit, g.body = slit, body
    return g


def budget_detector(name: str, limit: str, ticks: list[str] | None = None, unknown: bool = False,
                    size: float = 16, radius: float = 0.42) -> VGroup:
    """A GOLD-rimmed smoke detector (an AWS Budget): name, limit, and its alert ticks; unknown=True draws the ticks
    dashed PURPLE with "?" (the $200 all-services budget). .disc, .ticks"""
    det = smoke_detector(None, None, lights=False, radius=radius, color=AWS_C)
    rim = Circle(radius=radius + 0.06, stroke_color=MONEY_C, stroke_width=3).move_to(det.disc)
    lab = VGroup(mono(name, size, S.WHITE), mono(limit, size + 4, MONEY_C)).arrange(DOWN, buff=0.04)
    lab.next_to(rim, DOWN, buff=0.1)
    tk = VGroup(*[chip(t if not unknown else "?", GUESS_C if unknown else MONEY_C, size=size - 2, fill=0.08)
                  for t in (ticks or BUDGET_TICKS[:3])]).arrange(RIGHT, buff=0.08)
    tk.next_to(lab, DOWN, buff=0.1)
    g = VGroup(rim, det, lab, tk)
    g.disc, g.ticks = det.disc, tk
    return g


def spend_bar(width: float = 3.0, height: float = 0.3, fraction: float = 0.0, color: str = MONEY_C) -> VGroup:
    """A horizontal spend bar; .fill is the filled part (stretch it with fraction)."""
    frame = Rectangle(width=width, height=height, stroke_color=color, stroke_width=2)
    fill = Rectangle(width=max(1e-3, width * fraction), height=height, stroke_width=0).set_fill(color, 0.6)
    fill.align_to(frame, LEFT)
    g = VGroup(frame, fill)
    g.frame, g.fill = frame, fill
    return g
