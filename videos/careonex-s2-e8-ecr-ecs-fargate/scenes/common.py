"""Shared helpers for CareOneX S2 E8 'To the cloud I: a shelf and a taxi'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips, panels,
laptop, terminal, sticky notes and tags. This file adds E8's colours (BRIEF "Colours"), the episode data (READ IN
CODE / TEAM NOTES / MEASURED at CareOneX milestone4 @ b75a300, see ../BRIEF.md SOURCES) and the small pieces every
scene of this episode shares: the two journey trackers, quick-check / answer cards, evidence and course tags, stamps,
born-on chips, the UTC night ribbon, GOLD coins and the taxi meter, PINK doors, GREEN crates / slabs / layer stacks,
WHITE hats, ORANGE AWS boxes (shelf, desk, receptionist, smoke detector), the Fargate task (dashed ORANGE microVM)
and a JSON panel that colours our names, placeholders and money.

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"]; one `with self.voiceover(SAY[i])`
per SAY line, in order). Narration lives only in ../script.md.

PRIVACY (BRIEF): never put the account id, the service hostname, real ARNs or digests on screen. Use the
placeholders below (ACCOUNT, SERVICE_URL, SECRET_ARN, DIGEST is tagged `illustrative`).
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SERIES = PROJECT.parent / "careonex-series"
sys.path.insert(0, str(SERIES))

from manim import (DOWN, LEFT, RIGHT, UL, UP, UR, Arc, Circle, DashedVMobject, Dot, Line,  # noqa: E402
                   Polygon, Rectangle, RoundedRectangle, VGroup)

from careonex_kit import *  # noqa: E402,F401,F403
from careonex_kit import (AWS_C, BAD_C, CODE_C, DATA_C, GUESS_C, OK_C, PEOPLE, QUERY_C, chip,  # noqa: E402
                          container, mono, sans, serif, tag_box, text_panel)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E8 colours (BRIEF "Colours")
CONT_C = CODE_C            # our containers: retrieve, web (BLUE, tag CONTAINER). Never TEAL.
LIB_C = "#9ADCEB"          # lighter BLUE: the reranker LIBRARY inside retrieve, the voice agent inside web
LAYER_C = DATA_C           # images (crates), layers (slabs), the model folder, ECR's contents (GREEN)
MODEL_OUTLINE = S.YELLOW   # the 88 MB model slab: GREEN with a YELLOW outline
LAPTOP_MODEL_C = S.TEAL    # Marco's laptop model (TEAL outline / underline: Marco's lane colour)
AWS_BOX_C = AWS_C          # ECR shelf, ECS desk, ALB, target group, log group, alarm, Secrets Manager (ORANGE)
PORT_C = S.PINK            # routes, ports, URLs: retrieve:8080, <SERVICE_URL>, :443
QUESTION_C = QUERY_C       # the MLTSS question token, quick-check and ponder cards (YELLOW)
HAT_C = S.WHITE            # IAM roles as WHITE hats
MONEY_C = S.GOLD           # meters and coins
ERR_C = BAD_C              # exec format error, HTML 503, fallbacks, the rollback (RED)
K8S_C = S.GREY             # the Kubernetes column: GREY, dashed ("the road not taken")
LAPTOP_C = S.GREY          # the laptop, terminals
CONNY_C = PEOPLE["Junyi"]  # #9FB4FF
MARCO_C = PEOPLE["Marco"]  # TEAL (ribbon only)
CLAUDE_C = S.WHITE         # the WHITE dashed "Claude" lane for the 8 deploy/retrieve commits
WHO_C = {"Conny": CONNY_C, "Junyi": CONNY_C, "Marco": MARCO_C, "Claude": CLAUDE_C, "Nadir": PEOPLE["Nadir"],
         "Caroline": PEOPLE["Caroline"]}

# ------------------------------------------------------------------ placeholders (never real values)
ACCOUNT = "<TEAM_ACCOUNT_ID>"
REGISTRY = f"{ACCOUNT}.dkr.ecr.us-east-1.amazonaws.com"
REPO = "ac215-retrieve"
SERVICE_URL = "<SERVICE_URL>"
SECRET_ARN = "<API_KEY_SECRET_ARN>"
IMAGE_TAG = "<IMAGE_TAG>"
DIGEST = "sha256:9f3c…"                                  # tag it `illustrative` wherever it appears
LOG_GROUP = "/aws/ecs/default/ac215-retrieve-<suffix>"
QUESTION = "What is the income limit for MLTSS in New Jersey?"

# ------------------------------------------------------------------ the five boxes on the shelf (TEAM NOTES README.md:14)
LAST_TAG = "ac215-rr-marco1-20261112-000941-0d0ce6f"
MODEL_RUN = "ac215-rr-marco1-20261112-000941"            # Marco's SageMaker job (E7) = the model
LAPTOP_RUN = "local-marco1-20261111-001921"              # the laptop model (S07's /health run_name)
# (tag, live at UTC, note, model kind: "laptop" | "sagemaker")
SHELF = [("local-marco1-dd459dd", "11-11 23:04", "first live", "laptop"),
         ("local-marco1-4e01387", "11-12 00:33", "rolled back 00:25 · retried 00:33", "laptop"),
         ("ac215-rr-…-4e01387", "11-12 01:36", "SageMaker model", "sagemaker"),
         ("ac215-rr-…-7ba0d70", "11-12 03:18", "metrics", "sagemaker"),
         ("ac215-rr-…-0d0ce6f", "11-12 03:56", "the key · last", "sagemaker")]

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
# key -> (what it built or chose, one line) for ExpressBuilds (S09/S10); TEAM NOTES README.md:31-45
JSON_KEYS = {
    "serviceName": "name plate · ac215-* names only",
    "infrastructureRoleArn": "the builder's hat: ALB, URL, scaling, log group",
    "executionRoleArn": "the stage hand's hat: pull the image, write logs, read the secret",
    "taskRoleArn": "our code's hat: calls Bedrock",
    "healthCheckPath": "where the receptionist knocks (default /ping doesn't exist)",
    "image": "which box from the shelf",
    "containerPort": "the door retrieve listens on",
    "environment": "region · one EMF metric line per lookup",
    "secrets": "the key, by reference only (E9)",
    "cpu": "4 vCPU (CPU units, 1024 = 1 vCPU)",
    "memory": "8 GB (MiB)",
    "cpuArchitecture": "the socket: must match the image",
    "scalingTarget": "exactly one task (default max 20; each bills)",
}
LEFT_OUT = [("cluster", "default"), ("networkConfiguration", "the account's ready-made private network (E9)")]
LEFT_OUT_MORE = ["awsLogsConfiguration", "command", "taskDefinitionArn", "tags"]   # exercise 1 only
CPU_HISTORY = [('- "cpu": "2048", "memory": "4096"', "dd459dd · 11-11 19:37 UTC"),
               ('+ "cpu": "4096", "memory": "8192"', "c38c449 · 11-11 23:35 UTC")]     # MEASURED (git show)

DEPLOY_DOCKERFILE = """# Deployable retrieve image: the cross-encoder build plus one fine-tuned model folder.
# Build context = the model folder (the one that holds careonex_reranker.json).
FROM careonex/retrieve:cross-encoder
COPY --chown=app:app . /models/reranker
ENV CAREONEX_RETRIEVE_RERANK=cross_encoder \\
    CAREONEX_RERANKER_MODEL_DIR=/models/reranker"""
SWAP_DOCKERFILE = """# Replace only the reranker model in a deployed retrieve image: same code, same packages, same settings.
# BASE = the deployed image in ECR, pinned by digest. Build context = the new model folder (holds careonex_reranker.json).
ARG BASE
FROM ${BASE}
RUN rm -rf /models/reranker
COPY --chown=app:app . /models/reranker"""
# src/retrieve/Dockerfile:8, 11-15 (the EXTRAS switch), condensed for the screen
BASE_EXTRAS = ['ARG EXTRAS=""',
               "COPY pyproject.toml uv.lock README.md ./",
               "RUN … uv sync --frozen --no-dev --no-install-project $(… --extra $e …)",
               "COPY careonex_retrieve ./careonex_retrieve",
               "RUN … uv sync --frozen --no-dev $(… --extra $e …)"]
HF_OFFLINE = "ENV … HF_HUB_OFFLINE=1"                    # src/retrieve/Dockerfile:19
BUILD_CMDS = ["docker build --build-arg EXTRAS=cross-encoder -t careonex/retrieve:cross-encoder src/retrieve",
              'docker build -f deploy/retrieve/Dockerfile -t ac215-retrieve:local-marco1 "$MODEL"']
INSPECT_CMD = "docker image inspect ac215-retrieve:local-marco1 --format '{{.Os}}/{{.Architecture}}'"
PUSH_CMDS = ["aws ecr create-repository --repository-name ac215-retrieve \\",
             "    --image-scanning-configuration scanOnPush=true",
             'aws ecr get-login-password | docker login --username AWS --password-stdin "$REGISTRY"',
             "TAG=local-marco1-$(git rev-parse --short HEAD)",
             'docker tag ac215-retrieve:local-marco1 "$REGISTRY/ac215-retrieve:$TAG"',
             'docker push "$REGISTRY/ac215-retrieve:$TAG"']                     # README.md:167-173
BASE_CMD = "BASE=$(docker image inspect \"$REGISTRY/ac215-retrieve:$LIVE\" --format '{{index .RepoDigests 0}}')"
RUN_CMD = ["docker run --rm -p 8080:8080 -e AWS_PROFILE=careonex-team \\",
           "  -e AWS_DEFAULT_REGION=us-east-1 -e AWS_SDK_LOAD_CONFIG=1 \\",
           '  -v "$HOME/.aws:/home/app/.aws" ac215-retrieve:local-marco1']           # README.md:137-138
HEALTH_CMD = "curl -s localhost:8080/health | python3 -m json.tool"
HEALTH_OK = ['{', '  "ok": true,', '  "reranker": {', '    "loaded": true,',
             f'    "run_name": "{LAPTOP_RUN}",', '    "threads": 4, …', '  }', '}']
HEALTH_BROKEN = ['{', '  "ok": true,', '  "reranker": {', '    "loaded": false,', '    "error": "…"', '  }', '}']
NOT_LOADED_LOG = "cross-encoder reranker NOT loaded (…); lookups keep Bedrock's order"
CREATE_CMDS = ['sed "s/<TEAM_ACCOUNT_ID>/${ACCT}/g; s/<IMAGE_TAG>/${TAG}/g; …" \\',
               '    deploy/retrieve/express-service.json > "$REQ"',
               'SVC=$(aws ecs create-express-gateway-service --cli-input-json "file://$REQ" …)']
UPDATE_CMD = 'aws ecs update-express-gateway-service --cli-input-json "file://$REQ" …'
DELETE_CMD = 'aws ecs delete-express-gateway-service --service-arn "$SVC"'
COMPOSE_LOCAL = "CAREONEX_RETRIEVE_URL: http://retrieve:8080"                          # docker-compose.yml:145
COMPOSE_CLOUD = ["CAREONEX_RETRIEVE_URL: ${CAREONEX_RETRIEVE_CLOUD_URL:-https://<SERVICE_URL>}",
                 "CAREONEX_RETRIEVE_API_KEY: ${CAREONEX_RETRIEVE_API_KEY:?…}"]         # docker-compose.cloud.yml:13-14 (masked)

# Slab stack of the deploy image, bottom-up (V-G labels): (label, "slab"|"strip").
DEPLOY_STACK = [("python:3.12-slim", "slab"), ("uv", "slab"), ("pyproject + uv.lock", "slab"),
                ("uv sync: torch + sentence-transformers", "slab"), ("careonex_retrieve (code)", "slab"),
                ("uv sync (project)", "slab"), ("useradd app", "slab"), ("USER / ENV / ENTRYPOINT / CMD", "strip"),
                ("/models/reranker · 88 MB", "slab")]
STACK_THICK = 3          # the fat torch slab
STACK_MODEL = 8          # the model slab (YELLOW outline)

# ------------------------------------------------------------------ numbers (TEAM NOTES / MEASURED)
SIZES = {"unpacked_gb": 2.1, "ecr_mb": 547, "model_mb": 88, "arm_light_mb": 226, "arm_torch_gb": 1.42}
# the create, 2026-11-11 UTC (README.md:216-221); MEASURED 302 s
BIRTH = [("23:04:41", "service created"), ("23:08:23", "started 1 task"),
         ("23:09:02", "registered with the load balancer"), ("23:09:43", "steady state")]
BIRTH_SEGMENTS = [("building the ALB and URL · finding a microVM · pulling 547 MB", "3 min 42 s"),
                  ("unpacking, starting, model load, first /health", "39 s"),
                  ("receptionist adds the worker", "41 s")]                     # labels INFERRED (PURPLE)
BIRTH_SECONDS = 302
REDEPLOY_MIN = [("resize", 9.0), ("model swap", 10.6), ("metrics", 10.5), ("key", 9.8)]   # MEASURED
CANARY = [("01:26:08", "update sent"), ("01:27:56", "new task registered · canary 5 %"),
          ("01:35:40", "old task drained"), ("01:36:42", "steady")]               # README.md:329-335
ALARM_RULE = "> 1 % failing in 2 of 3 one-minute windows · every 5xx · 4xx only from 5 a minute"
ROLLBACK = ("00:25", "rolled back automatically"), ("00:33", "retry completed")
# Sizing test, 20 lookups each (README.md:241-244)
SIZING_COLS = ["", "2 vCPU / 4 GB", "4 vCPU / 8 GB"]
SIZING_ROWS = [("threads", "2", "2"), ("median rerank", "976 ms", "559 ms"), ("slowest", "1020 ms", "639 ms"),
               ("fallbacks", "4 of 20", "0 of 20"), ("Bedrock search, median", "378 ms", "354 ms"),
               ("whole request, median", "≈ 1500 ms", "≈ 1060 ms")]
DEADLINE_MS = 1000
REHEARSAL = {"ready_s": 7, "load_ms": 4732, "threads": 4, "rerank_ms": 418, "search_ms": 891}
# Cost (README.md:64-72; per-day MEASURED arithmetic)
PER_HOUR = [("Fargate task, 4 vCPU / 8 GB", "≈ $0.197"), ("Application Load Balancer", "≈ $0.023"),
            ("public IPv4 (3–7 × $0.005)", "≈ $0.015–0.035")]
PER_DAY = {"4vcpu": "$5.64–6.12", "2vcpu": "$3.29–3.77"}
WHOLE_RUN = "≈ $79–92"                                   # INFERRED (teardown hour unknown); E10 owns the total
EKS_FEE = "≈ $0.10/h ≈ $2.40/day"                        # AWS list price, not in the repo (PURPLE)

# The eight services of S01 (name, one-line job)
EIGHT = [("ECR", "stores the box"), ("ECS", "keeps it running"), ("Fargate", "is the machine"),
         ("Elastic Load Balancing", "answers the door"), ("certificate", "locks it (managed by Express)"),
         ("IAM roles", "say who may do what"), ("Secrets Manager", "holds the key"),
         ("CloudWatch", "keeps the diary and the alarm")]
CALLED_NOT_RUN = ["Bedrock KB", "Nova Sonic", "S3", "S3 Vectors", "ECR", "Secrets Manager", "CloudWatch", "SageMaker"]
# Rosetta stone rows (Kubernetes, ECS Express); mapping INFERRED (our reading)
ROSETTA = [("Pod", "Task"), ("Deployment", "Service"), ("manifest YAML", "task definition (express-service.json)"),
           ("Service LoadBalancer / Ingress", "ALB + target group"), ("liveness / readiness probe", "/health"),
           ("HPA", "scalingTarget 1/1"), ("Secret", "Secrets Manager + execution role"),
           ("kubectl apply", "aws ecs create-express-gateway-service"),
           ("Node (a VM you see)", "— (Fargate hides it)"),
           ("control plane (Google runs it, fee)", "ECS itself (AWS runs it, no cluster fee)")]

# ------------------------------------------------------------------ journey trackers (BRIEF "Journey tracker")
TRACK_P1 = ["folder", "base image", "deploy image", "linux/amd64", "tag", "ECR shelf", "dress rehearsal"]
TRACK_P2 = ["JSON", "building", "task", "steady", "canary", "rollback", "teardown"]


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


def socket(label: str = "X86_64", color: str = S.WHITE, size: float = 20) -> VGroup:
    """A wall socket (the task's cpuArchitecture): plate with two slots, label below. .plate"""
    plate = RoundedRectangle(width=0.9, height=0.9, corner_radius=0.12, stroke_color=color, stroke_width=3)
    slots = VGroup(*[Rectangle(width=0.08, height=0.26, stroke_width=0).set_fill(color, 0.9)
                     .move_to(plate.get_center() + RIGHT * dx) for dx in (-0.17, 0.17)])
    g = VGroup(plate, slots, mono(label, size, color).next_to(plate, DOWN, buff=0.1))
    g.plate = plate
    return g


def plug(label: str = "linux/amd64", color: str = LAYER_C, size: float = 20) -> VGroup:
    """A plug (the image's platform): body with two prongs pointing right. .body"""
    body = RoundedRectangle(width=0.7, height=0.6, corner_radius=0.1, stroke_color=color,
                            stroke_width=3).set_fill(color, 0.2)
    prongs = VGroup(*[Rectangle(width=0.26, height=0.07, stroke_width=0).set_fill(color, 0.9)
                      .next_to(body, RIGHT, buff=0).shift(UP * dy) for dy in (-0.12, 0.12)])
    g = VGroup(body, prongs, mono(label, size, color).next_to(body, DOWN, buff=0.1))
    g.body = body
    return g


# ------------------------------------------------------------------ crates and slabs (GREEN)
def crate(name: str, width: float = 2.0, height: float = 0.9, size: float = 18, glow: bool = False) -> VGroup:
    """A GREEN image crate with its name inside. .frame, .label"""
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


def tag_note(text: str, size: float = 18) -> VGroup:
    """A YELLOW sticky note with a tag on it (dark text)."""
    t = mono(text, size, S.BG)
    bg = Rectangle(width=t.width + 0.3, height=t.height + 0.24, stroke_width=0).set_fill(QUESTION_C, 0.92)
    t.move_to(bg)
    g = VGroup(bg, t)
    g.bg, g.label = bg, t
    return g


def fingerprint(text: str = DIGEST, size: float = 18) -> VGroup:
    """A WHITE digest card (always pair with evidence_tag('illustrative'))."""
    t = mono(text, size, S.WHITE)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.24, corner_radius=0.06, stroke_color=S.WHITE,
                          stroke_width=2)
    t.move_to(bg)
    return VGroup(bg, t)


def slab(label: str, width: float = 5.0, height: float = 0.42, size: float = 20, thick: bool = False,
         outline: str | None = None) -> VGroup:
    """A GREEN layer slab. thick=True for the torch install; outline=MODEL_OUTLINE for the model. .frame, .label"""
    h = height * (1.8 if thick else 1.0)
    r = RoundedRectangle(width=width, height=h, corner_radius=0.05, stroke_color=outline or LAYER_C,
                         stroke_width=3 if outline else 2).set_fill(LAYER_C, 0.45)
    t = mono(label, size, S.WHITE)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame, g.label, g.kind = r, t, "slab"
    return g


def strip(label: str, width: float = 5.0, height: float = 0.26, size: float = 18) -> VGroup:
    """A thin WHITE settings strip (ENV / USER / ENTRYPOINT: metadata, not files)."""
    r = Rectangle(width=width, height=height, stroke_color=S.WHITE, stroke_width=1.5).set_fill(S.WHITE, 0.15)
    t = mono(label, size, S.WHITE)
    if t.height > height - 0.04:
        t.scale_to_fit_height(height - 0.04)
    if t.width > width - 0.3:
        t.scale_to_fit_width(width - 0.3)
    t.move_to(r)
    g = VGroup(r, t)
    g.frame, g.label, g.kind = r, t, "strip"
    return g


def layer_stack(spec=DEPLOY_STACK, width: float = 4.6, thick: int | None = STACK_THICK,
                model: int | None = STACK_MODEL, size: float = 18, buff: float = 0.05) -> VGroup:
    """Build a stack BOTTOM-UP from [(label, "slab"|"strip"), …]. .layers[0] is the bottom."""
    layers = []
    for i, (lab, kind) in enumerate(spec):
        if kind == "slab":
            m = slab(lab, width=width, size=size, thick=(i == thick), outline=MODEL_OUTLINE if i == model else None)
        else:
            m = strip(lab, width=width, size=size - 2)
        layers.append(m)
    g = VGroup(*reversed(layers)).arrange(DOWN, buff=buff)
    g.layers = layers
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
