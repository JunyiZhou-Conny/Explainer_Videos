"""Shared helpers for CareOneX S2 E9 'To the cloud II: one HTTPS request. Who said no?'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips, panels, laptop,
terminal, sticky notes and tags. This file adds E9's colours (BRIEF "Colours"), the episode data (READ IN CODE / TEAM
NOTES / MEASURED at CareOneX milestone4 @ b75a300, see ../BRIEF.md SOURCES) and the pieces every scene of this
episode shares: the twelve-stop journey tracker (+ the Part-2 hat row), quick-check / answer cards, evidence and
course tags, stamps, born-on chips, the UTC night ribbon, PINK doors and street signs, the WHITE key glyph, padlock
(closed / broken), the YELLOW letter and its envelope, door lists (security groups), the clipboard (target group),
address cards with TTL clocks, the locker and its claim ticket, GOLD coins, WHITE hats, ORANGE AWS boxes, the Fargate
task (dashed ORANGE microVM) and code / JSON panels.

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"]; one `with self.voiceover(SAY[i])` per SAY
line, in order; PONDER after its SAY block with pause_and_ponder). Narration lives only in ../script.md.

PRIVACY (BRIEF "Things never to do"): never put the account id, the service hostname, real ARNs, key values, public
IPs, security-group / ENI ids or log-stream names on screen. Use the placeholders below. Private addresses only as
172.31.x.x. The key is always KEY_DOTS (or the practice value PRACTICE_KEY in a "re-enacted locally" terminal).
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UL, UP, UR, Arc, Circle, DashedVMobject, Dot, Line,  # noqa: E402,F401
                   Polygon, Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import (AWS_C, BAD_C, CODE_C, DATA_C, GUESS_C, OK_C, PEOPLE, QUERY_C, chip,  # noqa: E402,F401
                          container, mono, sans, serif, tag_box, text_panel)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E9 colours (BRIEF "Colours")
CONT_C = CODE_C            # our containers: the task's retrieve, web on the laptop (BLUE). Never TEAL.
LIB_C = "#9ADCEB"          # lighter BLUE: the reranker LIBRARY inside retrieve
LAYER_C = DATA_C           # image slabs on the ECR shelf (S08 beat 2) GREEN
AWS_BOX_C = AWS_C          # phone-book desks, ALB, Secrets Manager, ECR, Bedrock, STS, S3, CloudWatch (ORANGE)
STREET_C = "#F2C49B"       # pale ORANGE subnet strips (S07)
PORT_C = S.PINK            # hops, ports (numbered doors), URLs, hostnames
QUESTION_C = QUERY_C       # the request token / letter, quick-check and ponder cards (YELLOW)
HAT_C = S.WHITE            # IAM roles as WHITE hats; the locker padlock; a person's badge
TLS_C = S.WHITE            # the padlock seal
KEY_C = S.WHITE            # the key glyph (never characters)
MONEY_C = S.GOLD           # public-IPv4 coins, meters
ERR_C = BAD_C              # 401, HTML 503, stale lines, the empty valueFrom (RED)
DRAIN_C = "#F5A623"        # amber: a draining clipboard row
LAPTOP_C = S.GREY          # laptop, terminals
CONNY_C = PEOPLE["Junyi"]  # #9FB4FF
CLAUDE_C = S.WHITE         # the WHITE dashed "Claude" lane for deploy commits
WHO_C = {"Conny": CONNY_C, "Junyi": CONNY_C, "Claude": CLAUDE_C, "Helen": S.GREY}
STATUS_C = {200: S.WHITE, 401: ERR_C, 422: ERR_C, 503: ERR_C}

# ------------------------------------------------------------------ placeholders (never real values)
ACCOUNT = "<TEAM_ACCOUNT_ID>"
SERVICE_URL = "<SERVICE_URL>"
GENERIC_HOST = "<name>.ecs.us-east-1.on.aws"             # 2-deployment-ecs-express.md:25 (safe to show)
CERT_NAME = "*.ecs.us-east-1.on.aws"                     # INFERRED (PURPLE) wherever shown
SECRET_ARN = "<API_KEY_SECRET_ARN>"
SECRET_NAME = "ac215/retrieve-api-key"
SECRET_ARN_SHAPE = f"arn:aws:secretsmanager:us-east-1:{ACCOUNT}:secret:{SECRET_NAME}-<6 random>"
KB_ID = "<KB_ID>"
PRIVATE_IP = "172.31.x.x"
KEY_DOTS = "••••"
PRACTICE_KEY = "practice-not-real"                        # MEASURED re-enactments only
QUESTION = "What is the income limit for MLTSS in New Jersey?"
SERVER_KEY_VAR = "CAREONEX_API_KEY"                       # api/auth.py:18 (compared)
CLIENT_KEY_VAR = "CAREONEX_RETRIEVE_API_KEY"              # retrieval.py:30-33 (sent)

# ------------------------------------------------------------------ the request (retrieval.py:31-34, 77, 86; E1 wire)
REQUEST_LINES = ["POST /retrieve HTTP/1.1",
                 f"Host: {SERVICE_URL}",
                 "Content-Type: application/json",
                 f"X-Api-Key: {KEY_DOTS}",
                 "Connection: close",
                 "",
                 '{"query": "What is the income limit for MLTSS',
                 '  in New Jersey?", "top_k": 5, "search_mode": "baseline"}']

# ------------------------------------------------------------------ S01 hook (README.md:366-374; monitoring.md:237)
HOOK_CALLS = [("GET", "/health", "", 200, '{"ok": true, … "loaded": true}'),
              ("POST", "/retrieve", "(no key)", 401, "unauthorized"),
              ("POST", "/retrieve", f"x-api-key: {KEY_DOTS}", 200, 'rerank_status "used" · reranked in 367 ms')]
RERANK_MS_HOOK = (367, 388)                                # the same two lookups, client and server log
WHOLE_TRIP_MS = 1060
KEY_DEPLOY = [("03:46:32", "update sent"), ("03:47:01", "new task started (secret via execution role)"),
              ("03:55:26", "old task drained"), ("03:56:17", "steady state")]   # README.md:366-371, UTC 11-12
BIRTH = [("23:04:41", "service created"), ("23:08:23", "task started"),
         ("23:09:02", "registered with the load balancer"), ("23:09:43", "steady state")]  # README.md:214-221, 11-11

# ------------------------------------------------------------------ journey tracker (BRIEF "Journey tracker")
STOPS = ["web", "phone book", "door list A", "door 443", "seal", "receptionist", "clipboard", "door list B",
         "door 8080", "key reader", "Bedrock + reranker", "back"]
HATS = [("infrastructure", "AC215-EcsInfrastructureRoleForExpress", "ecs.amazonaws.com"),
        ("execution", "AC215-EcsTaskExecutionRole", "ecs-tasks.amazonaws.com"),
        ("task", "AC215-EcsTaskRole", "ecs-tasks.amazonaws.com")]
EXEC_SIDS = ["EcrLogin", "PullCourseImages", "InjectCourseSecrets", "ContainerLogs"]   # policy.json:5-43
TASK_CALLS = [("STS", "GetCallerIdentity", "whose account?"),
              ("S3", "GetObject config/knowledge-base.json", "ReadCourseBuckets"),
              ("Bedrock", "Retrieve", "KnowledgeBaseRetrieve")]
TRUST_CONDITION = f"only from account {ACCOUNT} · only from ECS in us-east-1"
LOCKER_OPENERS = ["execution hat", "task hat", "SageMaker's hat", "every teammate's SSO badge"]

# ------------------------------------------------------------------ S06 numbers
LOG_LINES, LOOKUPS, SERVICE_MIN = 14566, 8, 1087            # monitoring.md:231-232; README.md:218-219
LINES_PER_MIN = round(LOG_LINES / SERVICE_MIN, 1)           # 13.4 (MEASURED arithmetic)
HEALTH_LOG = f'INFO:     {PRIVATE_IP}:<port> - "GET /health HTTP/1.1" 200 OK'   # uvicorn 0.54.0 format
HTML_503 = "503 Service Temporarily Unavailable"            # README.md:437
JSON_503 = '{"error": "knowledge_base_unavailable", "message": "The knowledge base is not available."}'
JSON_401 = '{"error":"unauthorized","message":"Missing or wrong x-api-key header."}'   # api/auth.py:33

# ------------------------------------------------------------------ S07 numbers (README.md:67; MEASURED arithmetic)
IPV4_HOURLY = 0.005
IPV4_RANGE = (0.015, 0.035)                                 # → 3 to 7 addresses = 2–6 desk nodes + 1 task
AZ_LETTERS = list("abcdef")                                 # street labels us-east-1a … f (INFERRED)
DOOR_LIST_A = "443 ← anyone"                                 # INFERRED (PURPLE)
DOOR_LIST_B = "8080 ← only the desk's group"                 # INFERRED (PURPLE)

# ------------------------------------------------------------------ S11 latency (README.md:239-251, medians of 20)
BUDGET = {"4": {"bedrock": 354, "rerank": 559, "total": 1060, "rest": 147, "fallbacks": "0 of 20"},
          "2": {"bedrock": 378, "rerank": 976, "total": 1500, "rest": 146, "fallbacks": "4 of 20"}}
DEADLINE_MS = 1000                                          # CAREONEX_RERANKER_TIMEOUT_MS
CLIENT_TIMEOUT_MS = 12000                                   # careonex_voice/config.py:10
TURN_NOTE = "# a single call already takes ~1.2 s against the 1 s turn target"   # retrieval.py:78-79

# ------------------------------------------------------------------ code on screen (b75a300, verbatim or trimmed)
CLI_RUN = 'uvicorn.run("careonex_retrieve.app:app", host="0.0.0.0", port=args.port, log_level="info")'  # cli.py:27
TEAM_SKETCH = "voice agent (laptop) --HTTPS--> load balancer --> Fargate task"   # 2-deployment-ecs-express.md:32
AUTH_PY = '''def require_api_key(x_api_key: str | None = Header(default=None)) -> None:
    """FastAPI dependency: answers 401 unless the x-api-key header matches CAREONEX_API_KEY."""
    expected = os.environ.get(API_KEY_ENV)
    if not expected:
        return
    if x_api_key is None or not secrets.compare_digest(x_api_key.encode(), expected.encode()):
        raise ApiError(401, "unauthorized", "Missing or wrong x-api-key header.")'''   # api/auth.py:27-33 verbatim
AUTH_COMPARE_LINE = 5                                       # AUTH_PY line index of compare_digest (auth.py:32)
HEALTH_PY = '''@app.get("/health")
def health() -> dict:
    mode = configured_rerank_mode()
    if mode == "none":
        return {"ok": True, "mock": True} if config.mock_mode() else {"ok": True}
    body: dict = {"ok": True, "rerank_mode": mode}
    if mode == "cross_encoder":  # ok stays true without the model: lookups still answer, in Bedrock's order
        body["reranker"] = cross_encoder_reranker.process_reranker().health()
    return body'''                                              # app.py:91-99 verbatim
CLIENT_PY = '''headers = {"content-type": "application/json"}
if os.environ.get("CAREONEX_RETRIEVE_API_KEY"):
    headers["x-api-key"] = os.environ["CAREONEX_RETRIEVE_API_KEY"]
req = urllib.request.Request(url, data=…, headers=headers, method="POST")
with urllib.request.urlopen(req, timeout=timeout) as resp:'''   # retrieval.py:30-35 (comments trimmed)
BOTO_PY = '''def session() -> boto3.Session:
    if mock_mode():
        raise RuntimeError("CAREONEX_MOCK=1: mock mode must not create an AWS session")
    return boto3.Session(region_name=REGION)'''                 # config.py:21-24 verbatim (no profile, no key)
STEP9_CMD = ['SECRET_ARN=$(aws secretsmanager create-secret \\',
             '    --name ac215/retrieve-api-key \\',
             '    --secret-string "$(openssl rand -hex 24)" \\',
             '    --query ARN --output text)']                                    # README.md:397-398
STEP4_SED = ('sed "s/<TEAM_ACCOUNT_ID>/${ACCT}/g; s/<IMAGE_TAG>/${TAG}/g; '
             's#<API_KEY_SECRET_ARN>#${SECRET_ARN}#g" express-service.json')     # README.md:184
STEP4_OUT = '"valueFrom": ""'                                                     # MEASURED, fresh shell
STEP8_LOOKUP = "SECRET_ARN=$(aws secretsmanager describe-secret --secret-id ac215/retrieve-api-key --query ARN --output text)"
SHELL_VARS = ["ACCT", "REGISTRY", "TAG", "SVC", "SECRET_ARN"]
M5_TODO = ["define SECRET_ARN (the describe-secret line) before step 4",
           'add -H "x-api-key: $CAREONEX_API_KEY" to step 6\'s loop',
           "/api/status: use 443 for https, not port 80 (server.py:61)",
           "settle the PURPLE tags: curl -sv · describe-listeners · describe-rules · describe-security-groups · dig"]
COMPOSE_CLOUD = ["CAREONEX_RETRIEVE_URL: ${CAREONEX_RETRIEVE_CLOUD_URL:-https://<SERVICE_URL>}",
                 "CAREONEX_RETRIEVE_API_KEY: ${CAREONEX_RETRIEVE_API_KEY:?export … first}"]   # cloud.yml:9-14, masked
COMPOSE_REFUSES = "required variable CAREONEX_RETRIEVE_API_KEY is missing a value"            # MEASURED
KEY_GATE = [("GET /health", "no key", 200), ("POST /retrieve", "no key", 401), ("POST /retrieve", "no key + bad body", 401),
            ("POST /retrieve", "key + bad body", 422)]                         # checks/key_gate.py (MEASURED)
KEYLESS_ROUTES = ["/health", "/", "/docs", "/openapi.json"]
GUARDED_ROUTES = ["/retrieve", "/rerank", "/corpus"]

# ------------------------------------------------------------------ code on screen (b75a300, verbatim)
EXPRESS_JSON = """{
    "serviceName": "ac215-retrieve",
    "infrastructureRoleArn": "arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-EcsInfrastructureRoleForExpress",
    "executionRoleArn": "arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-EcsTaskExecutionRole",
    "taskRoleArn": "arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-EcsTaskRole",
    "healthCheckPath": "/health",
    "primaryContainer": {
        "image": "<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/ac215-retrieve:<IMAGE_TAG>",
        "containerPort": 8080,
        "environment": [
            {
                "name": "AWS_DEFAULT_REGION",
                "value": "us-east-1"
            },
            {
                "name": "CAREONEX_EMF",
                "value": "1"
            }
        ],
        "secrets": [
            {
                "name": "CAREONEX_API_KEY",
                "valueFrom": "<API_KEY_SECRET_ARN>"
            }
        ]
    },
    "cpu": "4096",
    "memory": "8192",
    "cpuArchitecture": "X86_64",
    "scalingTarget": {
        "minTaskCount": 1,
        "maxTaskCount": 1
    }
}"""
JSON_LINES = EXPRESS_JSON.split("\n")                    # JSON_LINES[n - 1] is line n
assert len(JSON_LINES) == 34
# A compact 20-line view for the screen (≤ 12-line panels: show JSON_COMPACT in two halves, or scale it).
JSON_COMPACT = ['{',
                '  "serviceName": "ac215-retrieve",',
                '  "infrastructureRoleArn": "arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-EcsInfrastructureRoleForExpress",',
                '  "executionRoleArn": "…:role/AC215-EcsTaskExecutionRole",',
                '  "taskRoleArn": "…:role/AC215-EcsTaskRole",',
                '  "healthCheckPath": "/health",',
                '  "primaryContainer": {',
                '    "image": "<TEAM_ACCOUNT_ID>.dkr.ecr…/ac215-retrieve:<IMAGE_TAG>",',
                '    "containerPort": 8080,',
                '    "environment": [AWS_DEFAULT_REGION=us-east-1, CAREONEX_EMF=1],',
                '    "secrets": [{"name": "CAREONEX_API_KEY", "valueFrom": "<API_KEY_SECRET_ARN>"}]',
                '  },',
                '  "cpu": "4096",',
                '  "memory": "8192",',
                '  "cpuArchitecture": "X86_64",',
                '  "scalingTarget": {"minTaskCount": 1, "maxTaskCount": 1}',
                '}']


# ------------------------------------------------------------------ journey tracker, cards, tags, ribbon, boxes (as E8)

def tracker(stops: list[str], active: int | str | None = None, done_through: int | None = None,
            size: float = 18) -> VGroup:
    """The journey strip for the top edge. `active` (index or label) is lit PINK; stops up to `done_through` are
    GREY-filled (passed). Returns VGroup with .stops (chips) and .arrows."""
    if isinstance(active, str):
        active = stops.index(active)
    if done_through is None and active is not None:
        done_through = active - 1
    chips = []
    for i, name in enumerate(stops):
        on = i == active
        passed = done_through is not None and i <= done_through and not on
        chips.append(chip(name, PORT_C if on else (S.GREY if passed else S.GREY_DARK), size=size,
                          fill=0.35 if on else (0.18 if passed else 0.06)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.28)
    arrows = [Line(a.get_right() + RIGHT * 0.03, b.get_left() + LEFT * 0.03, color=S.GREY_DARK, stroke_width=2)
              for a, b in zip(chips, chips[1:])]
    g = VGroup(row, *arrows)
    if g.width > 12.6:
        g.scale_to_fit_width(12.6)
    g.to_edge(UP, buff=0.15)
    g.stops, g.arrows = chips, arrows
    return g


def road_label(text: str = "the road not taken", size: float = 20) -> VGroup:
    """The single GREY label that replaces the tracker in S15–S17 ("the road not taken", "recap")."""
    return chip(text, S.GREY, size=size, mono_font=False, fill=0.06).to_edge(UP, buff=0.15)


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
            "live": "CAPTURED LIVE", "illustration": "ILLUSTRATION", "illustrative": "ILLUSTRATIVE",
            "expected": "EXPECTED OUTPUT", "recorded": "RECORDED 2026-11-11"}


def evidence_tag(kind: str, note: str | None = None, size: float = 20) -> VGroup:
    """Like the kit's source_tag, plus live / illustration / illustrative / expected / recorded.
    INFERRED is PURPLE and filled."""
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
    """GREY "Course version: AC215 L2 · 22:46" chip for a corner (.to_corner(UR, buff=0.35))."""
    t = sans(f"Course version: {text}", size, S.GREY)
    if t.width > 6.0:
        t.scale_to_fit_width(6.0)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2)
    bg.move_to(t)
    return VGroup(bg, t)


def see_chips(*eps: str, size: float = 20) -> VGroup:
    """GREY "see E9 · E10" chips; place with .to_corner(DR, buff=0.3)."""
    return VGroup(sans("see", size, S.GREY), *[chip(e, S.GREY, size=size) for e in eps]).arrange(RIGHT, buff=0.12)


def born_on(when: str, who: str, what: str, size: float = 20) -> VGroup:
    """Authorship / born-on chip, e.g. born_on("11-11 19:37 UTC", "Claude", "dd459dd"). Claude's lane is WHITE."""
    return chip(f"{when} · {who} · {what}", WHO_C.get(who, S.GREY), size=size, mono_font=False, fill=0.12)


def stamp(label: str, color: str = ERR_C, size: float = 26, angle: float = 0.18) -> VGroup:
    """A rubber stamp ("deleted 11-26", "closed to new customers", "M3"): bold text in a double outline."""
    t = sans(label.upper(), size, color, weight="BOLD")
    r1 = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.06, stroke_color=color,
                          stroke_width=3.5)
    r2 = RoundedRectangle(width=t.width + 0.55, height=t.height + 0.45, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5)
    r1.move_to(t)
    r2.move_to(t)
    return VGroup(r2, r1, t).rotate(angle)


def deleted_stamp(size: float = 22) -> VGroup:
    return stamp("deleted 11-26", ERR_C, size=size)


def coin(radius: float = 0.14) -> VGroup:
    """A GOLD coin (bills while it exists)."""
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    return VGroup(c, sans("$", 16, S.BG).move_to(c))


def free_tag(size: float = 18) -> VGroup:
    return chip("free", S.GREY, size=size, mono_font=False, fill=0.05)


# ------------------------------------------------------------------ the night ribbon (UTC)
def night_ribbon(y: float = -3.2, x0: float = -6.2, x1: float = 6.2, size: float = 18,
                 start: float = 19.5, end: float = 28.0) -> VGroup:
    """The calendar ribbon zoomed into the night 11-11 19:37 → 11-12 03:56 UTC. Hours past midnight are > 24
    (01:26 = 25.43). .x(h) gives an hour's x; .at(hhmm) parses "23:04" or "01:26" (< 12 → next day).
    .lane is the WHITE dashed "Claude" lane; .dot(hhmm, label) returns a lane dot + label to FadeIn."""
    g = VGroup()
    base = Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=2.5)
    g.add(base)

    def x(h: float) -> float:
        return x0 + (x1 - x0) * (h - start) / (end - start)

    def at(hhmm: str) -> float:
        hh, mm = (int(v) for v in hhmm.split(":")[:2])
        h = hh + mm / 60
        return h + 24 if h < 12 else h

    for lab in ("20:00", "22:00", "00:00", "02:00", "04:00"):
        g.add(mono(lab, size, S.GREY).move_to([x(at(lab)), y - 0.28, 0]))
    g.add(sans("UTC · the night of Nov 11 (evening in Boston)", size, S.GREY).move_to([0, y - 0.6, 0]))
    lane = DashedVMobject(Line([x0, y + 0.25, 0], [x1, y + 0.25, 0]), num_dashes=60).set_stroke(CLAUDE_C, 1.5, 0.6)
    g.add(lane)
    g.lane, g.x, g.at = lane, x, at

    def dot(hhmm: str, label: str | None = None) -> VGroup:
        d = Dot([x(at(hhmm)), y + 0.25, 0], radius=0.07, color=CLAUDE_C)
        out = VGroup(d)
        if label:
            out.add(mono(label, size, S.WHITE).next_to(d, UP, buff=0.08))
        return out

    g.dot = dot
    return g


# ------------------------------------------------------------------ ports, boxes, AWS pieces
def door(label: str = "8080", height: float = 0.6, size: float = 20) -> VGroup:
    """A PINK door (a port) with its number below."""
    r = RoundedRectangle(width=0.38, height=height, corner_radius=0.05, stroke_color=PORT_C,
                         stroke_width=3).set_fill(PORT_C, 0.25)
    g = VGroup(r, mono(label, size, PORT_C).next_to(r, DOWN, buff=0.06))
    g.frame = r
    return g


def street_sign(label: str = f"https://{SERVICE_URL}", size: float = 20) -> VGroup:
    """A PINK street sign on a post (the URL)."""
    t = mono(label, size, S.WHITE)
    plate = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.24, corner_radius=0.06, stroke_color=PORT_C,
                             stroke_width=2.5).set_fill(PORT_C, 0.25)
    t.move_to(plate)
    post = Line(plate.get_bottom(), plate.get_bottom() + DOWN * 0.45, color=PORT_C, stroke_width=4)
    g = VGroup(post, plate, t)
    g.plate, g.label = plate, t
    return g


def svc(name: str, sub: str | None = None, width: float = 2.2, height: float | None = None, **kw) -> VGroup:
    """A BLUE CONTAINER card for one of our services."""
    kw.setdefault("name_size", 24)
    kw.setdefault("sub_size", 18)
    return container(name, sub, width=width, height=height, **kw)


def library_box(name: str = "reranker", sub: str | None = None, **kw) -> VGroup:
    """A lighter-BLUE box tagged LIBRARY, to nest inside a container (never its own CONTAINER tag)."""
    kw.setdefault("width", 2.0)
    kw.setdefault("name_size", 20)
    kw.setdefault("sub_size", 18)
    return tag_box("library", name, sub, LIB_C, **kw)


def retrieve_with_reranker(width: float = 2.8) -> VGroup:
    """BLUE retrieve CONTAINER with the lighter-BLUE LIBRARY reranker nested inside. .box, .lib"""
    lib = library_box("reranker", width=width - 0.5)
    box = svc("retrieve", None, width=width, height=lib.height + 1.0)
    lib.move_to(box.frame).align_to(box.frame, DOWN).shift(UP * 0.15)
    g = VGroup(box, lib)
    g.box, g.lib = box, lib
    return g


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


def fargate_task(name: str = "retrieve", width: float = 2.4, height: float = 1.1, size_label: str | None = None,
                 named: bool = True) -> VGroup:
    """BLUE container inside a dashed ORANGE microVM outline. named=False (S02–S07) labels it "the machine AWS
    rents" instead of "FARGATE TASK". `size_label` e.g. "4 vCPU · 8 GB · X86_64". .box, .outline, .label"""
    box = svc(name, None, width=width, height=height)
    out = dashed_outline(box, AWS_C, buff=0.22)
    lab = sans("FARGATE TASK" if named else "the machine AWS rents", 18, AWS_C)
    if size_label:
        lab = VGroup(lab, mono(size_label, 18, AWS_C)).arrange(RIGHT, buff=0.15)
    lab.next_to(out, UP, buff=0.06).align_to(out, LEFT)
    g = VGroup(out, box, lab)
    g.box, g.outline, g.label = box, out, lab
    return g


def hat(label: str | None = None, size: float = 0.5, label_size: float = 18) -> VGroup:
    """A WHITE hat (an IAM role): brim + crown, optional mono label under it. .label"""
    brim = Line([-size * 0.6, 0, 0], [size * 0.6, 0, 0], color=HAT_C, stroke_width=4)
    crown = Arc(radius=size * 0.38, start_angle=0, angle=3.14159, color=HAT_C, stroke_width=3).shift(UP * 0.0)
    g = VGroup(brim, crown)
    g.label = None
    if label:
        g.label = mono(label, label_size, HAT_C).next_to(brim, DOWN, buff=0.08)
        g.add(g.label)
    return g


def smoke_detector(label: str = "RollbackAlarm", on: bool = False, size: float = 18) -> VGroup:
    """A round ceiling smoke detector (the RollbackAlarm). on=True draws it RED. .disc, .led"""
    color = ERR_C if on else AWS_C
    disc = Circle(radius=0.32, stroke_color=color, stroke_width=3).set_fill(color, 0.15)
    ring = Circle(radius=0.18, stroke_color=color, stroke_width=1.5)
    led = Dot(radius=0.05, color=ERR_C if on else S.GREY).move_to(disc)
    lab = mono(label, size, color).next_to(disc, DOWN, buff=0.08)
    g = VGroup(disc, ring, led, lab)
    g.disc, g.led = disc, led
    return g




def tag_note(text: str, size: float = 18) -> VGroup:
    """A YELLOW sticky note with a tag on it (dark text)."""
    t = mono(text, size, S.BG)
    bg = Rectangle(width=t.width + 0.3, height=t.height + 0.24, stroke_width=0).set_fill(QUESTION_C, 0.92)
    t.move_to(bg)
    g = VGroup(bg, t)
    g.bg, g.label = bg, t
    return g




# ------------------------------------------------------------------ money
def taxi_meter(reading: str = "$0.00", sub: str = "per day", width: float = 2.8, size: float = 30) -> VGroup:
    """A GOLD taxi meter: a dark display with a GOLD reading. Replace .reading (Transform) to roll it.
    .display, .reading"""
    disp = RoundedRectangle(width=width, height=0.8, corner_radius=0.1, stroke_color=MONEY_C,
                            stroke_width=3).set_fill(S.GREY_DARKER, 1)
    rd = mono(reading, size, MONEY_C).move_to(disp)
    head = sans("METER", 18, MONEY_C).next_to(disp, UP, buff=0.08).align_to(disp, LEFT)
    sb = serif(sub, 20, S.GREY).next_to(disp, DOWN, buff=0.08)
    g = VGroup(disp, rd, head, sb)
    g.display, g.reading = disp, rd
    return g


def meter_reading(meter: VGroup, text: str, size: float = 30):
    """The Text to Transform meter.reading into."""
    t = mono(text, size, MONEY_C).move_to(meter.display)
    if t.width > meter.display.width - 0.2:
        t.scale_to_fit_width(meter.display.width - 0.2)
    return t


# ------------------------------------------------------------------ JSON
JSON_T2C = {"ac215-retrieve": LAYER_C, "<TEAM_ACCOUNT_ID>": QUESTION_C, "<IMAGE_TAG>": QUESTION_C,
            "<API_KEY_SECRET_ARN>": QUESTION_C, "/health": PORT_C, "8080": PORT_C, "X86_64": AWS_C}


def json_panel(lines: list[str] | None = None, size: float = 18, width: float | None = None) -> VGroup:
    """`express-service.json` as a text_panel: keys WHITE, our names GREEN, placeholders YELLOW, ports PINK.
    Default = JSON_COMPACT (17 lines); pass JSON_LINES[a:b] for a slice. .rows[i]"""
    return text_panel(lines or JSON_COMPACT, size=size, width=width, t2c=JSON_T2C)


def json_row(panel: VGroup, key: str):
    """The row of a json_panel whose text contains `"key"` (first match), for highlighting."""
    lines = panel.rows
    for r in lines:
        if f'"{key}"' in r.text.replace(" ", " "):
            return r
    raise KeyError(key)


def highlight(row, color: str = QUESTION_C, buff: float = 0.06) -> RoundedRectangle:
    """A translucent bar behind one panel row (FadeIn it, FadeOut before the next)."""
    return RoundedRectangle(width=row.width + 2 * buff, height=row.height + 2 * buff, corner_radius=0.05,
                            stroke_width=0).set_fill(color, 0.22).move_to(row)


# ------------------------------------------------------------------ E9 pieces
def e9_tracker(active: int | str | None = None, done_through: int | None = None, size: float = 16) -> VGroup:
    """The twelve-stop journey strip (STOPS) at the top edge, scaled to the safe width."""
    return tracker(STOPS, active=active, done_through=done_through, size=size)


def hat_row(lit: int | None = None, size: float = 0.32) -> VGroup:
    """Part 2's second tracker row: three small hats (infrastructure, execution, task); `lit` index is PINK-backed.
    Place under the tracker: hat_row(1).next_to(e9_tracker(...), DOWN, buff=0.1)."""
    items = []
    for i, (short, _, _) in enumerate(HATS):
        h = hat(None, size=size)
        lab = sans(short, 16, HAT_C if lit == i else S.GREY)
        g = VGroup(h, lab).arrange(DOWN, buff=0.05)
        if lit == i:
            bg = RoundedRectangle(width=g.width + 0.2, height=g.height + 0.12, corner_radius=0.06,
                                  stroke_width=0).set_fill(PORT_C, 0.25).move_to(g)
            g = VGroup(bg, g)
        items.append(g)
    return VGroup(*items).arrange(RIGHT, buff=0.4)


def key_glyph(size: float = 0.5, color: str = KEY_C, dots: bool = True) -> VGroup:
    """A WHITE key (ring + shaft + two teeth), optionally with '••••' beside it. Never the characters of a key."""
    ring = Circle(radius=size * 0.22, stroke_color=color, stroke_width=3)
    shaft = Line(ring.get_right(), ring.get_right() + RIGHT * size * 0.7, color=color, stroke_width=3)
    t1 = Line(shaft.get_end(), shaft.get_end() + DOWN * size * 0.18, color=color, stroke_width=3)
    t2 = Line(shaft.get_end() + LEFT * size * 0.2, shaft.get_end() + LEFT * size * 0.2 + DOWN * size * 0.14,
              color=color, stroke_width=3)
    g = VGroup(ring, shaft, t1, t2)
    if dots:
        g.add(mono(KEY_DOTS, 20, color).next_to(shaft, RIGHT, buff=0.12))
    return g


def padlock(size: float = 0.5, color: str = TLS_C, broken: bool = False) -> VGroup:
    """The TLS seal. broken=True: the two halves pulled apart (the shackle lifted off, body split). .body, .shackle"""
    body = RoundedRectangle(width=size, height=size * 0.75, corner_radius=0.05, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.2)
    shackle = Arc(radius=size * 0.3, start_angle=0, angle=3.14159, color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=0)
    hole = Dot(body.get_center(), radius=size * 0.06, color=S.BG)
    g = VGroup(body, shackle, hole)
    if broken:
        shackle.shift(UP * size * 0.25 + LEFT * size * 0.2).rotate(0.5)
        left = body.copy().stretch(0.5, 0).align_to(body, LEFT).shift(LEFT * size * 0.15 + DOWN * size * 0.1)
        right = body.copy().stretch(0.5, 0).align_to(body, RIGHT).shift(RIGHT * size * 0.15 + DOWN * size * 0.1)
        g = VGroup(left, right, shackle)
    g.body, g.shackle = body, shackle
    return g


def letter(lines: list[str] | None = None, size: float = 18, width: float | None = None) -> VGroup:
    """The YELLOW-framed HTTP letter (the request). Default: REQUEST_LINES. .rows"""
    p = text_panel(lines or REQUEST_LINES, size=size, width=width)
    frame = RoundedRectangle(width=p.width + 0.1, height=p.height + 0.1, corner_radius=0.08,
                             stroke_color=QUESTION_C, stroke_width=2.5).move_to(p)
    g = VGroup(p, frame)
    g.rows = getattr(p, "rows", None)
    return g


def envelope(width: float = 1.2, height: float = 0.75, sealed: bool = False, label: str | None = None,
             size: float = 18) -> VGroup:
    """A YELLOW envelope; sealed=True adds a WHITE padlock on the flap. label is written on the outside (PINK,
    e.g. "to: <SERVICE_URL> · about 200 bytes"). .body, .flap, .lock"""
    body = Rectangle(width=width, height=height, stroke_color=QUESTION_C, stroke_width=2.5).set_fill(QUESTION_C, 0.15)
    flap = Polygon(body.get_corner(UL), body.get_center() + DOWN * height * 0.1, body.get_corner(UR),
                   stroke_color=QUESTION_C, stroke_width=2)
    g = VGroup(body, flap)
    g.lock = None
    if sealed:
        g.lock = padlock(size=min(width, height) * 0.42).move_to(body.get_center() + DOWN * height * 0.12)
        g.add(g.lock)
    if label:
        g.add(mono(label, size, PORT_C).next_to(body, DOWN, buff=0.08))
    g.body, g.flap = body, flap
    return g


def status_badge(code: int, note: str | None = None, size: float = 22) -> VGroup:
    """A status badge: 200 WHITE, 401 / 422 / 503 RED; optional note to the right."""
    c = STATUS_C.get(code, S.GREY)
    g = chip(str(code), c, size=size, fill=0.2)
    if note:
        g = VGroup(g, mono(note, size - 4, c).next_to(g, RIGHT, buff=0.12))
    return g


def door_list(rule: str, label: str = "door list", size: float = 18, inferred_tag: bool = True) -> VGroup:
    """A security group drawn as a clipped door list: a WHITE card with a clip, a title and one rule line,
    optionally with a PURPLE INFERRED tag under it. .card"""
    head = sans(label, size, S.GREY)
    body = mono(rule, size, S.WHITE)
    inner = VGroup(head, body).arrange(DOWN, buff=0.08, aligned_edge=LEFT)
    card = RoundedRectangle(width=inner.width + 0.3, height=inner.height + 0.26, corner_radius=0.06,
                            stroke_color=S.WHITE, stroke_width=2).set_fill(S.BG, 0.95)
    inner.move_to(card)
    clip = RoundedRectangle(width=0.4, height=0.12, corner_radius=0.03, stroke_width=0).set_fill(S.GREY, 1)
    clip.next_to(card, UP, buff=-0.06)
    g = VGroup(card, inner, clip)
    if inferred_tag:
        g.add(inferred(size=16).next_to(card, DOWN, buff=0.08))
    g.card = card
    return g


def clipboard(rows: list[tuple[str, str]], width: float = 3.6, size: float = 18) -> VGroup:
    """The target group: an ORANGE clipboard with rows (label, state). state in {"initial", "healthy",
    "draining"} → GREY / GREEN / amber light. .rows (each VGroup(light, text)), .board"""
    colors = {"initial": S.GREY, "healthy": OK_C, "draining": DRAIN_C, "unhealthy": ERR_C}
    lines = []
    for lab, state in rows:
        light = Dot(radius=0.08, color=colors.get(state, S.GREY))
        lines.append(VGroup(light, mono(lab, size, S.WHITE)).arrange(RIGHT, buff=0.15))
    body = VGroup(sans("target group", size, AWS_BOX_C), *lines).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
    board = RoundedRectangle(width=max(width, body.width + 0.4), height=body.height + 0.4, corner_radius=0.08,
                             stroke_color=AWS_BOX_C, stroke_width=2.5).set_fill(AWS_BOX_C, 0.06)
    body.move_to(board)
    clip = RoundedRectangle(width=0.7, height=0.16, corner_radius=0.04, stroke_width=0).set_fill(AWS_BOX_C, 1)
    clip.next_to(board, UP, buff=-0.08)
    g = VGroup(board, body, clip)
    g.rows, g.board = lines, board
    return g


def address_card(width: float = 1.1, size: float = 18, ttl: bool = True) -> VGroup:
    """A blank address card ('x.x.x.x', never digits) with a small TTL clock. .clock"""
    t = mono("x.x.x.x", size, PORT_C)
    r = RoundedRectangle(width=width, height=t.height + 0.24, corner_radius=0.05, stroke_color=PORT_C,
                         stroke_width=2).set_fill(PORT_C, 0.08)
    t.move_to(r)
    g = VGroup(r, t)
    g.clock = None
    if ttl:
        face = Circle(radius=0.12, stroke_color=S.GREY, stroke_width=1.5).next_to(r, RIGHT, buff=0.08)
        hand = Line(face.get_center(), face.get_center() + UP * 0.09, color=S.GREY, stroke_width=1.5)
        g.clock = VGroup(face, hand)
        g.add(g.clock)
    return g


def locker(label: str = SECRET_NAME, width: float = 2.6, height: float = 1.4, size: float = 18) -> VGroup:
    """Secrets Manager's locker: an ORANGE box with a WHITE padlock and the secret's name. .box, .lock"""
    box = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=AWS_BOX_C,
                           stroke_width=3).set_fill(AWS_BOX_C, 0.08)
    lock = padlock(size=0.4).move_to(box.get_center() + UP * 0.15)
    lab = mono(label, size, S.WHITE).next_to(lock, DOWN, buff=0.12)
    if lab.width > width - 0.2:
        lab.scale_to_fit_width(width - 0.2)
    tag = sans("Secrets Manager", 16, AWS_BOX_C).next_to(box, UP, buff=0.06).align_to(box, LEFT)
    g = VGroup(box, lock, lab, tag)
    g.box, g.lock = box, lock
    return g


def claim_ticket(text: str = SECRET_ARN, size: float = 18) -> VGroup:
    """The secret's ARN as a claim ticket: a notched WHITE-outlined strip with the (placeholder) ARN."""
    t = mono(text, size, QUESTION_C)
    r = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.3, corner_radius=0.04, stroke_color=S.WHITE,
                         stroke_width=2)
    t.move_to(r)
    notches = VGroup(*[Circle(radius=0.07, stroke_width=0).set_fill(S.BG, 1).move_to(r.get_left() + RIGHT * 0.0),
                       Circle(radius=0.07, stroke_width=0).set_fill(S.BG, 1).move_to(r.get_right())])
    g = VGroup(r, notches, t)
    if g.width > 12.6:
        g.scale_to_fit_width(12.6)
    return g


def budget_block(label: str, ms: float, scale: float, color: str, height: float = 0.5, size: float = 18,
                 fuzzy: bool = False) -> VGroup:
    """One block of the latency bar: width = ms * scale (scene units per ms). fuzzy=True draws the 'everything
    else' block hatched with soft (lower-opacity) edges. .rect, .label"""
    w = max(ms * scale, 0.05)
    rect = Rectangle(width=w, height=height, stroke_color=color, stroke_width=0 if fuzzy else 2)
    rect.set_fill(color, 0.35 if fuzzy else 0.55)
    g = VGroup(rect)
    if fuzzy:
        hatch = VGroup(*[Line(rect.get_corner(DOWN + LEFT) + RIGHT * x, rect.get_corner(DOWN + LEFT) + RIGHT * x
                              + UP * height + RIGHT * height * 0.5, color=color, stroke_width=1.2,
                              stroke_opacity=0.7) for x in [i * 0.18 for i in range(int(w / 0.18) + 1)]
                         if x + height * 0.5 <= w])
        g.add(hatch)
    lab = sans(label, size, S.WHITE)
    if lab.width < w - 0.1:
        lab.move_to(rect)
    else:
        lab.next_to(rect, UP, buff=0.06)
    g.add(lab)
    g.rect, g.label = rect, lab
    return g


def rerun_label(size: float = 18) -> VGroup:
    """GREY chip for MEASURED terminals: 're-enacted locally, 2026-11-30 · mock mode · practice key'."""
    return chip("re-enacted locally, 2026-11-30 · mock mode · practice key", S.GREY, size=size, mono_font=False,
                fill=0.06)


def illustration_label(note: str = "illustration of the team's notes", size: float = 18) -> VGroup:
    return chip(note, S.GREY, size=size, mono_font=False, fill=0.06)
