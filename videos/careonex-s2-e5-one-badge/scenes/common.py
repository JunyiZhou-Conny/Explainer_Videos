"""Shared helpers for CareOneX S2 E5 'One badge'.

The series kit (videos/careonex-series/careonex_kit.py, DO NOT EDIT) holds the boxes, colours, chips, panels,
laptop, terminal, sticky notes and tags. This file adds E5's colours (BRIEF "Colours"), the episode data (all
MEASURED, READ IN CODE or TEAM NOTES at milestone4 @ b75a300, see ../BRIEF.md SOURCES; placeholders only, never a
real id) and the small pieces every scene of this episode shares: journey trackers, quick-check / answer cards,
evidence tags, stamps, the calendar ribbon, the fenced building (V-E), the WHITE badge and hats, the four GOLD
meters, padlocks, blurred production stubs, gates, envelopes and atlas cards.

Scenes import with:  from common import *   (then SAY = NARRATION["S0n"]; one `with self.voiceover(SAY[i])`
per SAY line, in order). Narration lives only in ../script.md.

PRIVACY (public repo): never draw a 12-digit number, an e-mail, the portal URL, a role suffix, a KB id, a secret
value or a real production name. Use the constants below (ACCOUNT, PORTAL, KB_ID, ...) and blurred_stub().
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
                          container, mono, sans, serif, tag_box)
from explainer import style as S  # noqa: E402
from explainer.components import pause_and_ponder  # noqa: E402,F401
from explainer.script import load_narration  # noqa: E402

NARRATION = load_narration(PROJECT / "script.md")

# ------------------------------------------------------------------ E5 colours (BRIEF "Colours")
ACCOUNT_C = AWS_C          # the account = ORANGE dashed outline (the building)
GLASS_C = S.WHITE          # the glass wall: pale WHITE translucent panel
PROD_C = AWS_C             # production's side, drawn at PROD_OPACITY
PROD_OPACITY = 0.3
BADGE_C = S.WHITE          # a person's badge, a machine's hat, a padlock
LAPTOP_C = S.GREY          # laptop, ~/.aws, terminal
CONT_C = CODE_C            # our containers (BLUE). Never TEAL (Marco's lane colour).
LIB_C = "#9ADCEB"          # a library inside a container (lighter BLUE, tag LIBRARY)
STORE_C = DATA_C           # buckets, vector bucket, ECR images, the token-cache file (GREEN)
ROUTE_C = S.PINK           # signed requests, routes, the mount tunnel
ENVELOPE_C = QUERY_C       # the YELLOW envelope a request rides in
QUESTION_C = QUERY_C       # the season's question, quick-check and ponder cards (YELLOW)
MONEY_C = S.GOLD           # the meters, budgets
ERR_C = BAD_C              # AccessDenied, expired, stale doc lines, "deleted 11-26"
ALLOW_C = S.WHITE          # "Allow" in policy panels
DENY_C = BAD_C             # "Deny" in policy panels
PATTERN_C = DATA_C         # resource patterns in policy panels
PREFIX_C = QUERY_C         # the ac215- prefix underline
CONNY_C = PEOPLE["Junyi"]  # #9FB4FF
NADIR_C = PEOPLE["Nadir"]  # GOLD
WHO_C = {"Conny": CONNY_C, "Junyi": CONNY_C, "Nadir": NADIR_C, "Marco": PEOPLE["Marco"],
         "Caroline": PEOPLE["Caroline"], "Helen": PEOPLE["Helen"]}
TEAM = ["Caroline", "Helen", "Junyi", "Marco", "Nadir"]          # badge queue order (BRIEF V-E)

# ------------------------------------------------------------------ placeholders (never real values)
ACCOUNT = "<TEAM_ACCOUNT_ID>"
PORTAL = "<PORTAL_URL>"
KB_ID = "<KB_ID>"
SERVICE_URL = "<SERVICE_URL>"
YOU = "<you>"
PROFILE = "careonex-team"
REGION = "us-east-1"
PERMISSION_SET = "AC215"
ROLE = "AWSReservedSSO_AC215_<…>"
CALLER_ARN = f"arn:aws:sts::{ACCOUNT}:assumed-role/{ROLE}/{YOU}"
KB_BUCKET = f"ac215-program-kb-{ACCOUNT}"
ML_BUCKET = f"ac215-ml-{ACCOUNT}"
VECTOR_BUCKET = f"ac215-program-vectors-{ACCOUNT}"
ECR_URI = f"{ACCOUNT}.dkr.ecr.us-east-1.amazonaws.com/ac215-retrieve:<IMAGE_TAG>"
SECRET_NAME = "ac215/retrieve-api-key"
QUESTION = "What is the income limit for MLTSS in New Jersey?"
ANSWER = "$2,982 per month in 2026"

# ------------------------------------------------------------------ episode data (BRIEF; tags in SOURCES)
# Rulebook (MEASURED on docs/milestone3/iam/as-built/ac215-permission-set.json)
RULES = {"statements": 31, "deny": 2, "conditions": 4, "chars_applied": 8980, "chars_template": 9145,
         "limit": 10240, "placeholders": 33}
COUNTER_TEXT = "31 rules · 2 Deny · 4 with conditions · ≈ 8,980 / 10,240 characters"
# Policy simulation 2026-11-11 (TEAM NOTES; split MEASURED)
SIM = {"cases": 51, "allowed": 24, "refused": 27, "surprises": 0, "implicit": 25, "explicit": 2, "live_denied": 5}
SIM_TEXT = "51 simulated · 24 allowed ✓ · 27 refused ✓ · 0 surprises"
SIM_SPLIT = "25 implicit (no rule) · 2 explicit (the guards)"

# The ten stations (outcome 2; Part 1 tracker) and the doors (Part 2 tracker)
STATIONS = ["1 invite", "2 configure sso", "3 sso login", "4 token cache", "5 STS 8 h", "6 caller identity",
            "7 just up gate", "8 ~/.aws mount", "9 SDK signs", "10 ECS hat"]
DOORS = ["people", "data", "models", "compute", "operations"]

# `aws configure sso` dialogue (TEAM_SETUP.md:586-600, placeholders as committed)
CONFIGURE_SSO = ["$ aws configure sso", "SSO session name: careonex", f"SSO start URL: {PORTAL}",
                 f"SSO region: {REGION}", "(the only account offered)", "(the only role offered: AC215)",
                 f"Profile name: {PROFILE}"]
CONFIG_CARD = ["[profile careonex-team]", "sso_session = careonex", "sso_role_name = AC215",
               f"region = {REGION}", "", "[sso-session careonex]", f"sso_start_url = {PORTAL}"]

# Hook (S01). The voice CLI message, providers/__init__.py:45-49 (READ IN CODE)
VOICE_MESSAGE = ["Set AWS credentials first (this API does not accept Bedrock API keys):",
                 "  export AWS_ACCESS_KEY_ID=...", "  export AWS_SECRET_ACCESS_KEY=...",
                 "  export AWS_DEFAULT_REGION=us-east-1",
                 "or configure ~/.aws/credentials and optionally AWS_PROFILE."]

# just up's gate (justfile:13-15, READ IN CODE)
JUST_UP = ['@aws sts get-caller-identity --profile "${AWS_PROFILE:-careonex-team}" > /dev/null \\',
           '  || { echo "Sign in first: aws sso login --profile careonex-team"; exit 1; }',
           "docker compose up --build --wait retrieve web"]

# Compose excerpt (docker-compose.yml:8-10, 12-17, 19-22; READ IN CODE)
COMPOSE_EXCERPT = """# AWS credentials come from the host's ~/.aws (SSO profile). Run
#   aws sso login --profile careonex-team
# on the host first. Nothing is baked into images.
x-aws-env: &aws-env
  AWS_PROFILE: ${AWS_PROFILE:-careonex-team}
  AWS_DEFAULT_REGION: ${AWS_DEFAULT_REGION:-us-east-1}
  AWS_SDK_LOAD_CONFIG: "1"
x-mounts: &mounts
  volumes:
    # ... mounted read-write so botocore can refresh it.
    - ${HOME}/.aws:/home/app/.aws"""
STICKIES = [("AWS_PROFILE", "careonex-team"), ("AWS_DEFAULT_REGION", "us-east-1"), ("AWS_SDK_LOAD_CONFIG", "1")]
NOVA_ENV = ["AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN"]
MOCK_LINE = "volumes: !reset []"
POWERSHELL_LINE = "$env:HOME = $HOME"
BOTOCORE_LADDER = ["keys in env?", "profile in config (SSO)", "… shared credentials file …",
                   "on AWS: the container's role"]

# The preflight (providers/__init__.py:40-44) and the resolver order (credentials.py:1-3)
PREFLIGHT = '''def _nova_preflight() -> None:
    has_env = os.environ.get("AWS_ACCESS_KEY_ID") and \\
        os.environ.get("AWS_SECRET_ACCESS_KEY")
    has_file = os.path.exists(
        os.path.expanduser("~/.aws/credentials"))
    if not has_env and not has_file:
        raise SystemExit("Set AWS credentials first ...")'''
RESOLVER_LANES = ["env keys", "~/.aws/credentials", "SSO profile"]
WEB_BRIDGE_QUOTE = ("The CLI's Nova credential-file preflight is not used here,\n"
                    "because it rejects valid AWS SSO profiles…")

# The two statements read aloud (ac215-permission-set.json:61-88, :189-215; shortened with "…")
COURSE_BUCKETS = """{
  "Sid": "CourseBuckets",
  "Effect": "Allow",
  "Action": ["s3:CreateBucket", "s3:ListBucket",
             "s3:GetObject", "s3:PutObject", …,
             "s3:DeleteObject"],
  "Resource": ["arn:aws:s3:::ac215-*",
               "arn:aws:s3:::ac215-*/*"]
}"""
INSTANCE_GUARD = """{
  "Sid": "SageMakerInstanceGuard",
  "Effect": "Deny",
  "Action": ["sagemaker:CreateTrainingJob", …],
  "Resource": "*",
  "Condition": {"ForAnyValue:StringNotLike": {
    "sagemaker:InstanceTypes": ["ml.g5.xlarge", …]}}
}"""
PASS_ROLE = """{
  "Sid": "PassTeamRoles",
  "Effect": "Allow",
  "Action": "iam:PassRole",
  "Resource": "arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-*",
  "Condition": {"StringEquals": {
    "iam:PassedToService": [ …five services… ]}}
}"""
TRUST_CONDITION = """"Condition": {
  "StringEquals": {"aws:SourceAccount": "<TEAM_ACCOUNT_ID>"},
  "ArnLike": {"aws:SourceArn":
    "arn:aws:ecs:us-east-1:<TEAM_ACCOUNT_ID>:*"}
}"""
SAGEMAKER_SOURCE_ARN = "arn:aws:sagemaker:us-east-1:<TEAM_ACCOUNT_ID>:training-job/*"
POLICY_T2C = {'"Allow"': ALLOW_C, '"Deny"': DENY_C, "ac215-*": PATTERN_C, "AC215-*": PATTERN_C}

# Evaluator runs (S08)
RUNS = [("s3:PutObject", f"ac215-program-kb-<…>/chunks/x.json", "allow", "CourseBuckets"),
        ("sagemaker:CreateTrainingJob", "ac215-big · ml.p4d.24xlarge", "explicitDeny", "SageMakerInstanceGuard"),
        ("s3:GetObject", "careonex…/…", "implicitDeny", None)]

# The staircase (S09): (date, milestone, adds, commit or None, hats added)
STAIRS = [("09-29", "M1", "Nova Sonic only", None, 0),
          ("10-03", "M2", "+ S3, S3 Vectors, KB, Titan", None, 1),
          ("10-20", "M2", "+ benchmark models, model listing, Polly", "29cd412", 0),
          ("11-04", "M3", "+ SageMaker, ECR, Service Quotas, SageMaker budget", "e8863d1", 1),
          ("11-11", "M3", "+ ECS, logs, alarms, dashboards, secrets, SNS, schedules · 2 Deny", "8f742a8", 4)]
FULLACCESS_HARMS = ["delete the production stacks", "run your own container as the production API",
                    "read every production log", "change security groups, delete load balancers",
                    "delete or replace production images"]
PROD_ROOMS = ["a production cluster", "a production database", "a production load balancer",
              "a production bucket", "a production secret"]

# The six hats (S10): (name, worn by, crown)
HATS = [("AC215-KnowledgeBaseRole", "bedrock.amazonaws.com", "read the KB bucket · s3vectors on ac215-* · Titan v2"),
        ("AC215-SageMakerExecutionRole", "sagemaker.amazonaws.com", "training jobs on ac215-*"),
        ("AC215-EcsTaskExecutionRole", "ecs-tasks.amazonaws.com", "opened in E9"),
        ("AC215-EcsTaskRole", "ecs-tasks.amazonaws.com", "opened in E9"),
        ("AC215-EcsInfrastructureRoleForExpress", "ecs.amazonaws.com", "opened in E9"),
        ("AC215-SchedulerRole", "scheduler.amazonaws.com", "start ac215-* pipelines only")]

# The atlas (S12-S14). status: "billing" solid · "free" outline · "unused" dotted · "eval" flask · "never" grey.
# meter: "coin" per call · "stopwatch" per second · "taxi" per hour · "shelf" per GB-month · None
ATLAS = {
    "people": [("IAM Identity Center", "the reception desk", "M1", "free", None),
               ("IAM", "the rulebook", "M1", "free", None),
               ("STS", "the badge printer", "M1", "free", None),
               ("Access Analyzer", "the policy checker (51 tests)", "M3", "free", None)],
    "data": [("S3 knowledge bucket", "versioned · raw/ text/ chunks/ config/ dvc/ reranker/", "M2", "billing", "shelf"),
             ("S3 ML bucket", "SageMaker output", "M3", "billing", "shelf"),
             ("S3 Vectors", "cents/month vs ~$175 OpenSearch", "M2", "billing", "shelf"),
             ("Bedrock Knowledge Base", "charges per query", "M2", "billing", "coin"),
             ("ECR", "private shelf for images · ≈ $0.05/month", "M3", "billing", "shelf")],
    "models": [("Nova 2.5 Sonic", "per second of a call, silence included", "M2", "billing", "coin"),
               ("Titan Text Embeddings V2", "embeds chunks and questions", "M2", "billing", "coin"),
               ("Nova Pro", "answer generator", "M2", "eval", "coin"),
               ("Nova 2 Lite", "judge", "M2", "eval", "coin"),
               ("Cohere Rerank 3.5", "comparison", "M2", "eval", "coin"),
               ("Nova Lite", "eval + optional intent mode, off by default", "M2", "eval", "coin"),
               ("Nova Micro", "never called", "M2", "unused", None),
               ("Nova Multimodal Embeddings", "never called", "M2", "unused", None),
               ("Cohere Embed v4", "never called", "M2", "unused", None),
               ("Voxtral Mini / Small", "never called", "M2", "unused", None),
               ("Claude Sonnet / Haiku 5.5", "not enabled by AWS on 10-20", "M2", "unused", None),
               ("Polly", "never called", "M2", "unused", None)],
    "compute": [("SageMaker training", "a rented GPU, by the second · graded job ≈ $0.07", "M3", "billing", "stopwatch"),
                ("SageMaker Pipelines", "the definition is free", "M3", "free", None),
                ("ECS Express + Fargate", "4 vCPU / 8 GB · deleted 11-26", "M3", "deleted", "taxi"),
                ("Load balancer + public IPv4", "the receptionist (E9) · deleted 11-26", "M3", "deleted", "taxi"),
                ("VPC + security groups", "private street, door lists (E9)", "M3", "free", None),
                ("Application Auto Scaling", "pinned 1–1", "M3", "free", None)],
    "operations": [("CloudWatch Logs", "a folder of printed lines (E10)", "M3", "billing", "shelf"),
                   ("Metrics (EMF)", "nothing publishes now", "M3", "free", None),
                   ("Dashboard AC215-CareOneX", "first 3 free", "M3", "free", None),
                   ("3 alarms ac215-retrieve-*", "still there? (INFERRED)", "M3", "billing", "coin"),
                   ("SNS ac215-alerts", "alert topic", "M3", "free", None),
                   ("Secrets Manager", "ac215/retrieve-api-key · $0.40/month", "M3", "billing", "shelf"),
                   ("Budgets $30 / $40", "alerts the owner, stops nothing", "M3", "free", None),
                   ("Service Quotas", "per-account caps", "M3", "free", None),
                   ("EventBridge Scheduler", "a hat, no schedule", "M3", "unused", None)],
}
NEVER_USED = [("EKS / Kubernetes", "ECS played this part (E8)"), ("Lambda", ""), ("App Runner", "closed to new customers"),
              ("CloudFormation", "production's tool, not ours"), ("Step Functions", ""),
              ("Model Registry", "an S3 approved/ folder instead"), ("SageMaker endpoints / Studio / MLflow", ""),
              ("X-Ray", ""), ("Cost Explorer", "owner only")]
TRACE_LIT = ["Nova 2.5 Sonic", "Titan Text Embeddings V2", "Bedrock Knowledge Base", "S3 Vectors", "STS",
             "S3 knowledge bucket"]
STILL_RUNNING = ["ECR", "Secrets Manager", "CloudWatch Logs", "S3 knowledge bucket", "S3 ML bucket", "S3 Vectors"]

# What you can list vs read (S15)
CAN_LIST = [("log groups", ":362"), ("load balancers", ":292"), ("ECS services and clusters", ":278"),
            ("ECR repository names", ":241"), ("metric values", ":301")]
CANNOT_READ = ["production log lines", "a production secret", "a production bucket", "a production database",
               "the production stack"]
DESCRIBE_SECRET = ("aws secretsmanager describe-secret --secret-id ac215/retrieve-api-key "
                   "--query '{name:Name,created:CreatedDate}'")
SAFE_SECRET = "export CAREONEX_API_KEY=$(aws … --query SecretString --output text)"

# Born-on chips (READ IN CODE, git log -S)
BORN = {"gate": ("11-23", "Conny", "justfile:14 · 3fa3d40"),
        "mock": ("11-23", "Conny", "docker-compose.mock.yml:15,21 · e1c28af"),
        "preflight": ("10-18", "Conny", "moved into the provider registry · f830a56")}

# ------------------------------------------------------------------ journey trackers


def tracker(stops: list[str] = STATIONS, active: int | str | None = None, done_through: int | None = None,
            size: float = 18) -> VGroup:
    """The journey strip for the top edge. `active` (index or label) is lit PINK; stops up to `done_through` are
    drawn GREY-filled (already passed). Returns VGroup with .stops (list of chips) and .arrows."""
    if isinstance(active, str):
        active = stops.index(active)
    chips, arrows = [], []
    for i, name in enumerate(stops):
        on = i == active
        passed = done_through is not None and i <= done_through and not on
        chips.append(chip(name, ROUTE_C if on else (S.GREY if passed else S.GREY_DARK), size=size,
                          fill=0.35 if on else (0.18 if passed else 0.06)))
    row = VGroup(*chips).arrange(RIGHT, buff=0.2)
    for a, b in zip(chips, chips[1:]):
        arrows.append(Line(a.get_right() + RIGHT * 0.02, b.get_left() + LEFT * 0.02, color=S.GREY_DARK,
                           stroke_width=2))
    g = VGroup(row, *arrows)
    if g.width > 13.0:
        g.scale_to_fit_width(13.0)
    g.to_edge(UP, buff=0.15)
    g.stops, g.arrows = chips, arrows
    return g


def doors_tracker(active: int | str | None = None, size: float = 20) -> VGroup:
    """Part 2's strip: people · data · models · compute · operations."""
    return tracker(DOORS, active=active, size=size)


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


def card(text: str, color: str = QUESTION_C, width: float = 8.0, size: float = 28) -> VGroup:
    """A bordered prose card (the hook card, the Part 1 end card, one-sentence definitions)."""
    return answer_card(text, width=width, size=size, color=color)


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
    """GREY "Course version: AC215 L10, 13:19" chip for the top-right corner (.to_corner(UR, buff=0.35))."""
    t = sans(f"Course version: {text}", size, S.GREY)
    if t.width > 6.0:
        t.scale_to_fit_width(6.0)
    bg = RoundedRectangle(width=t.width + 0.3, height=t.height + 0.2, corner_radius=0.08, stroke_color=S.GREY,
                          stroke_width=1.2)
    bg.move_to(t)
    return VGroup(bg, t)


def see_chips(*eps: str, size: float = 20) -> VGroup:
    """GREY "see E6 · E9" chips; place with .to_corner(DR, buff=0.3)."""
    return VGroup(sans("see", size, S.GREY), *[chip(e, S.GREY, size=size) for e in eps]).arrange(RIGHT, buff=0.12)


def born_on(date: str, who: str, what: str, size: float = 20) -> VGroup:
    """Authorship / born-on chip: '11-23 · Conny · justfile:14 · 3fa3d40' in the person's ribbon colour.
    Shortcut: born_on(*BORN["gate"])."""
    return chip(f"{date} · {who} · {what}", WHO_C.get(who, S.GREY), size=size, mono_font=False, fill=0.12)


def still_true(size: float = 18) -> VGroup:
    """GREEN "still true · season 1" badge for reused season-1 frames."""
    return chip("still true · season 1", OK_C, size=size, mono_font=False, fill=0.12)


def stamp(label: str, color: str = ERR_C, size: float = 26, angle: float = 0.18) -> VGroup:
    """A rubber stamp ("deleted 11-26", "illustration", "M4"): bold text in a double outline, slightly rotated."""
    t = sans(label.upper(), size, color, weight="BOLD")
    r1 = RoundedRectangle(width=t.width + 0.4, height=t.height + 0.3, corner_radius=0.06, stroke_color=color,
                          stroke_width=3.5)
    r2 = RoundedRectangle(width=t.width + 0.55, height=t.height + 0.45, corner_radius=0.08, stroke_color=color,
                          stroke_width=1.5)
    r1.move_to(t)
    r2.move_to(t)
    return VGroup(r2, r1, t).rotate(angle)


def milestone_stamp(m: str, size: float = 20) -> VGroup:
    """A small upright WHITE-outline milestone chip ("M1", "M2", "M3", "M4")."""
    return chip(m, S.WHITE, size=size, fill=0.05)


def blurred_stub(prefix: str = "careonex…", size: float = 22, width: float = 2.6) -> VGroup:
    """A production name: the visible prefix (default `careonex…`) followed by a blurred GREY bar standing for the
    rest. Never pass a real full name."""
    t = mono(prefix, size, S.GREY)
    w = max(0.3, width - t.width - 0.12)
    bars = VGroup(*[RoundedRectangle(width=w * f, height=t.height * 0.7, corner_radius=0.06,
                                     stroke_width=0).set_fill(S.GREY, o)
                    for f, o in ((1.0, 0.18), (0.8, 0.22), (0.55, 0.28))])
    for b in bars:
        b.next_to(t, RIGHT, buff=0.12)          # stacked from the same left edge: a soft fade to the right
    return VGroup(t, bars)


def redacted(label: str = ACCOUNT, size: float = 22, color: str = S.GREY) -> VGroup:
    """A placeholder token on a dark chip (e.g. <TEAM_ACCOUNT_ID>), underlined YELLOW."""
    c = chip(label, color, size=size, fill=0.1)
    u = Line(c.get_corner(DOWN + LEFT) + DOWN * 0.04, c.get_corner(DOWN + RIGHT) + DOWN * 0.04, color=PREFIX_C,
             stroke_width=2.5)
    return VGroup(c, u)


# ------------------------------------------------------------------ the calendar ribbon (ET dates, 2026)
RIBBON_START = _dt.date(2026, 9, 25)
RIBBON_END = _dt.date(2026, 12, 1)
RIBBON_LABELS = ("09-29", "10-03", "10-20", "11-04", "11-11", "11-26")


def _d(mmdd: str) -> _dt.date:
    m, d = (int(x) for x in mmdd.split("-"))
    return _dt.date(2026, m, d)


def date_x(mmdd: str, x0: float = -6.2, x1: float = 6.2) -> float:
    span = (RIBBON_END - RIBBON_START).days
    return x0 + (x1 - x0) * (_d(mmdd) - RIBBON_START).days / span


def ribbon(y: float = -3.2, x0: float = -6.2, x1: float = 6.2, labels=RIBBON_LABELS, size: float = 18,
           cursor: str = "09-29") -> VGroup:
    """Simplified CalendarRibbon 09-25 → 12-01: a GREY line with date labels and a YELLOW cursor triangle
    (.cursor; move it to .cursor_at(mmdd)). .x(mmdd) gives a date's x; .flag(mmdd, label, color) returns a small
    flag to FadeIn."""
    g = VGroup()
    g.add(Line([x0, y, 0], [x1, y, 0], color=S.GREY, stroke_width=2.5))
    for lab in labels:
        g.add(mono(lab, size, S.GREY).move_to([date_x(lab, x0, x1), y - 0.28, 0]))
    cur = Polygon([0, 0, 0], [-0.11, -0.18, 0], [0.11, -0.18, 0], stroke_width=0).set_fill(QUESTION_C, 1)
    g.cursor_y = y - 0.02
    cur.move_to([date_x(cursor, x0, x1), g.cursor_y - 0.09, 0])
    g.cursor = cur
    g.add(cur)
    g.x = lambda mmdd: date_x(mmdd, x0, x1)
    g.cursor_at = lambda mmdd: [date_x(mmdd, x0, x1), g.cursor_y - 0.09, 0]

    def flag(mmdd: str, label: str, color: str = S.WHITE) -> VGroup:
        dot = Dot([date_x(mmdd, x0, x1), y, 0], radius=0.07, color=color)
        t = sans(label, size, color).next_to(dot, UP, buff=0.12)
        return VGroup(dot, t)

    g.flag = flag
    return g


# ------------------------------------------------------------------ V-E: the fenced building
def building(width: float = 12.0, height: float = 5.2, split: float = 0.4, label: bool = True,
             rooms: bool = True, size: float = 20) -> VGroup:
    """V-E FencedBuilding: ORANGE dashed account outline, a pale glass wall at `split` of the width, production's
    rooms (dimmed ORANGE, blurred stubs) on the left under a plaque. Returns VGroup with .outline, .glass,
    .prod (VGroup of rooms), .plaque, .label, .left_center, .right_center (points) and .door (the AC215 door,
    on the bottom edge of our side)."""
    r = RoundedRectangle(width=width, height=height, corner_radius=0.2, stroke_color=ACCOUNT_C, stroke_width=3)
    outline = DashedVMobject(r, num_dashes=90)
    x_glass = r.get_left()[0] + width * split
    glass = Rectangle(width=0.16, height=height - 0.3, stroke_color=GLASS_C, stroke_width=1.5,
                      stroke_opacity=0.6).set_fill(GLASS_C, 0.18).move_to([x_glass, r.get_center()[1], 0])
    g = VGroup(outline, glass)
    g.outline, g.glass = outline, glass
    left_w = width * split
    g.left_center = [r.get_left()[0] + left_w / 2, r.get_center()[1], 0]
    g.right_center = [x_glass + (width - left_w) / 2, r.get_center()[1], 0]
    if label:
        lab = sans("one AWS account · one bill · us-east-1", size, ACCOUNT_C).next_to(r, UP, buff=0.08)
        lab.align_to(r, LEFT)
        g.label = lab
        g.add(lab)
    plaque = chip("Nadir's business (careonex-*)", ACCOUNT_C, size=size, mono_font=False, fill=0.08)
    plaque.move_to([g.left_center[0], r.get_top()[1] - 0.4, 0])
    if plaque.width > left_w - 0.3:
        plaque.scale_to_fit_width(left_w - 0.3)
    g.plaque = plaque
    g.add(plaque)
    prod = VGroup()
    if rooms:
        for name in PROD_ROOMS:
            box = tag_box("prod", name.replace("a production ", ""), None, PROD_C, width=left_w - 0.6,
                          name_size=size, tag_size=16)
            stub = blurred_stub(size=16, width=1.8).scale_to_fit_width(min(1.8, left_w - 1.0))
            stub.next_to(box.frame.get_right(), LEFT, buff=0.12)
            room = VGroup(box, stub)
            room.set_opacity(PROD_OPACITY + 0.2)
            prod.add(room)
        prod.arrange(DOWN, buff=0.12)
        avail = height - 1.1
        if prod.height > avail:
            prod.scale_to_fit_height(avail)
        prod.move_to([g.left_center[0], plaque.get_bottom()[1] - 0.15 - prod.height / 2, 0])
    g.prod = prod
    g.add(prod)
    door = RoundedRectangle(width=0.9, height=0.5, corner_radius=0.06, stroke_color=BADGE_C, stroke_width=2.5)
    door.move_to([g.right_center[0], r.get_bottom()[1], 0])
    door_lab = mono("AC215", 18, BADGE_C).move_to(door)
    g.door = VGroup(door, door_lab)
    g.add(g.door)
    return g


# ------------------------------------------------------------------ badges, hats, locks
def badge(label: str = "AC215", hours: bool = True, slots: bool = True, scale: float = 1.0,
          grey: bool = False) -> VGroup:
    """The WHITE SSO badge: a card stamped `label`, three BLANK slots (access key · secret · session token —
    never values) and a small clock face "8 h". .slots, .clock, .stamp. grey=True draws the expired badge."""
    color = S.GREY if grey else BADGE_C
    frame = RoundedRectangle(width=2.2, height=1.4, corner_radius=0.14, stroke_color=color,
                             stroke_width=2.5).set_fill(color, 0.06)
    st = mono(label, 22, color).next_to(frame.get_top(), DOWN, buff=0.12).align_to(frame, LEFT).shift(RIGHT * 0.18)
    g = VGroup(frame, st)
    g.frame, g.stamp = frame, st
    g.slots = VGroup()
    if slots:
        for i, nm in enumerate(("access key", "secret", "session token")):
            s = RoundedRectangle(width=1.1, height=0.2, corner_radius=0.05, stroke_color=color, stroke_width=1.5)
            s.move_to(frame.get_left() + RIGHT * 0.73 + DOWN * (0.08 + 0.3 * i) + UP * 0.25)
            g.slots.add(s)
        g.add(g.slots)
    g.clock = VGroup()
    if hours:
        g.clock = clock_face(radius=0.32, label="8 h", color=color).move_to(frame.get_right() + LEFT * 0.48)
        g.add(g.clock)
    return g.scale(scale)


def clock_face(radius: float = 0.35, label: str | None = None, color: str = BADGE_C, hand_angle: float = 0.0
               ) -> VGroup:
    """A small clock: circle, one hand (.hand; rotate it about .center_point), optional label under it."""
    c = Circle(radius=radius, stroke_color=color, stroke_width=2.5)
    hand = Line(c.get_center(), c.get_center() + UP * radius * 0.8, color=color, stroke_width=3)
    hand.rotate(-hand_angle, about_point=c.get_center())
    g = VGroup(c, hand)
    g.hand, g.center_point = hand, c.get_center()
    if label:
        t = sans(label, 18, color).next_to(c, DOWN, buff=0.06)
        g.add(t)
    return g


def hat(name: str | None = None, color: str = BADGE_C, width: float = 1.2, size: float = 18) -> VGroup:
    """A WHITE hat (a role): brim + crown polygon, optional name label under it. .brim, .crown."""
    brim = RoundedRectangle(width=width, height=width * 0.12, corner_radius=width * 0.05, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.15)
    w2 = width * 0.55
    crown = Polygon([-w2 / 2, 0, 0], [-w2 / 2 * 0.85, width * 0.45, 0], [w2 / 2 * 0.85, width * 0.45, 0],
                    [w2 / 2, 0, 0], stroke_color=color, stroke_width=2.5).set_fill(color, 0.08)
    crown.next_to(brim, UP, buff=0)
    g = VGroup(brim, crown)
    g.brim, g.crown = brim, crown
    if name:
        lab = mono(name, size, color).next_to(brim, DOWN, buff=0.1)
        g.add(lab)
        g.label = lab
    return g


def hat_tags(worn_by: str, lets: str, size: float = 20, width: float = 5.6) -> VGroup:
    """The two tags of a hat: brim "may be worn by: …" (trust policy) over crown "lets the wearer: …"
    (permission policy). .trust, .perm."""
    t = chip(f"may be worn by: {worn_by}", BADGE_C, size=size, mono_font=False, fill=0.06)
    p = chip(f"lets the wearer: {lets}", BADGE_C, size=size, mono_font=False, fill=0.06)
    for c in (t, p):
        if c.width > width:
            c.scale_to_fit_width(width)
    cap_t = sans("trust policy", 16, S.GREY).next_to(t, RIGHT, buff=0.12)
    cap_p = sans("permission policy", 16, S.GREY).next_to(p, RIGHT, buff=0.12)
    g = VGroup(VGroup(p, cap_p), VGroup(t, cap_t)).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
    g.trust, g.perm = t, p
    return g


def padlock(color: str = BADGE_C, size: float = 0.5, open_: bool = False) -> VGroup:
    """A padlock glyph (a secret). open_=True lifts the shackle."""
    body = RoundedRectangle(width=size, height=size * 0.75, corner_radius=size * 0.1, stroke_color=color,
                            stroke_width=2.5).set_fill(color, 0.12)
    shackle = Arc(radius=size * 0.3, start_angle=0, angle=3.14159, stroke_color=color, stroke_width=3)
    shackle.next_to(body, UP, buff=0)
    if open_:
        shackle.shift(UP * size * 0.2 + RIGHT * size * 0.15)
    g = VGroup(body, shackle)
    g.body, g.shackle = body, shackle
    return g


def gate(label: str, sign: str | None = None, color: str = S.WHITE, height: float = 1.6, size: float = 20) -> VGroup:
    """A turnstile (S07 TwoGates): two posts and a bar, a label above, optional sign text below. .bar to rotate."""
    p1 = Line(UP * height / 2, DOWN * height / 2, color=color, stroke_width=4).shift(LEFT * 0.5)
    p2 = p1.copy().shift(RIGHT * 1.0)
    bar = Line(p1.get_center(), p2.get_center(), color=color, stroke_width=5)
    lab = sans(label, size, color).next_to(VGroup(p1, p2), UP, buff=0.12)
    g = VGroup(p1, p2, bar, lab)
    g.bar, g.label = bar, lab
    if sign:
        s = serif(sign, size, S.GREY).next_to(VGroup(p1, p2), DOWN, buff=0.12)
        g.add(s)
        g.sign = s
    return g


def envelope(width: float = 0.6, color: str = ENVELOPE_C) -> VGroup:
    """A YELLOW envelope (a signed request) to travel along PINK arrows."""
    body = Rectangle(width=width, height=width * 0.62, stroke_color=color, stroke_width=2).set_fill(color, 0.25)
    flap = Polygon(body.get_corner(UP + LEFT), body.get_center() + DOWN * width * 0.05, body.get_corner(UP + RIGHT),
                   stroke_color=color, stroke_width=2)
    return VGroup(body, flap)


# ------------------------------------------------------------------ meters (GOLD)
def coin(radius: float = 0.14) -> VGroup:
    """A GOLD coin (a billed call)."""
    c = Circle(radius=radius, stroke_color=MONEY_C, stroke_width=2.5).set_fill(MONEY_C, 0.35)
    return VGroup(c, sans("$", 16, S.BG).move_to(c))


def meter(kind: str, size: float = 0.36) -> VGroup:
    """One of the four GOLD meters: "coin" (coin slot, per call), "stopwatch" (per second while running),
    "taxi" (per hour while it exists), "shelf" (shelf rent per GB-month)."""
    if kind == "coin":
        slot = RoundedRectangle(width=size, height=size * 1.1, corner_radius=size * 0.12, stroke_color=MONEY_C,
                                stroke_width=2)
        bar = Line(UP * size * 0.25 + LEFT * size * 0.12, UP * size * 0.25 + RIGHT * size * 0.12, color=MONEY_C,
                   stroke_width=3).move_to(slot.get_center() + UP * size * 0.2)
        return VGroup(slot, bar, coin(size * 0.22).move_to(slot.get_center() + DOWN * size * 0.18))
    if kind == "stopwatch":
        c = clock_face(radius=size * 0.45, color=MONEY_C, hand_angle=1.0)
        knob = Line(c[0].get_top(), c[0].get_top() + UP * size * 0.12, color=MONEY_C, stroke_width=3)
        return VGroup(c, knob)
    if kind == "taxi":
        box = RoundedRectangle(width=size * 1.2, height=size * 0.75, corner_radius=size * 0.1, stroke_color=MONEY_C,
                               stroke_width=2)
        t = mono("$/h", 14, MONEY_C).move_to(box)
        return VGroup(box, t)
    if kind == "shelf":
        boards = VGroup(*[Line(LEFT * size * 0.6, RIGHT * size * 0.6, color=MONEY_C, stroke_width=2.5)
                          .shift(UP * size * (0.3 - 0.3 * i)) for i in range(3)])
        t = mono("GB·mo", 12, MONEY_C).next_to(boards, DOWN, buff=0.04)
        return VGroup(boards, t)
    raise ValueError(kind)


METER_LEGEND = [("coin", "per call"), ("stopwatch", "per second while running"),
                ("taxi", "per hour while it exists"), ("shelf", "shelf rent per GB-month")]


def meter_legend(size: float = 20) -> VGroup:
    rows = VGroup(*[VGroup(meter(k), serif(t, size, MONEY_C)).arrange(RIGHT, buff=0.15) for k, t in METER_LEGEND])
    return rows.arrange(RIGHT, buff=0.45)


# ------------------------------------------------------------------ atlas cards (V-S)
def atlas_card(name: str, sub: str | None = None, milestone: str | None = None, status: str = "billing",
               meter_kind: str | None = None, width: float = 2.4, size: float = 18) -> VGroup:
    """One service card. status: "billing" (solid ORANGE fill) · "free" (outline) · "unused" (dotted) ·
    "eval" (outline + flask tag EVAL) · "never" (grey) · "deleted" (dashed, RED stamp). .frame, .meter, .stamp."""
    color = S.GREY if status == "never" else AWS_C
    fill = 0.22 if status in ("billing", "deleted") else 0.04
    box = tag_box("aws", name, sub, color, width=width, name_size=size, sub_size=size - 2, tag_size=14, fill=fill)
    g = VGroup(box)
    g.frame = box.frame
    if status in ("unused", "deleted"):
        dashed = DashedVMobject(box.frame.copy().set_fill(opacity=0), num_dashes=36).set_stroke(color, 2.5)
        box.frame.set_stroke(opacity=0)
        g.add(dashed)
    if status == "eval":
        g.add(chip("EVAL", S.PURPLE, size=14, fill=0.15).next_to(box.frame.get_corner(UP + RIGHT), DOWN + LEFT,
                                                                buff=0.06))
    if milestone:
        g.add(mono(milestone, 14, S.GREY).next_to(box.frame.get_corner(DOWN + RIGHT), UP + LEFT, buff=0.06))
    g.meter = None
    if meter_kind:
        m = meter(meter_kind, 0.28).next_to(box.frame, RIGHT, buff=-0.38).align_to(box.frame, UP).shift(DOWN * 0.08)
        g.meter = m
        g.add(m)
    g.stamp = None
    if status == "deleted":
        st = stamp("deleted 11-26", ERR_C, size=14, angle=0.15).move_to(box.frame)
        g.stamp = st
        g.add(st)
    return g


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


def store_box(name: str, sub: str | None = None, tag: str = "S3", **kw) -> VGroup:
    """GREEN stored-data box (bucket, vector bucket, ECR shelf, token-cache file)."""
    kw.setdefault("width", 2.6)
    kw.setdefault("name_size", 18)
    kw.setdefault("sub_size", 16)
    return tag_box(tag, name, sub, STORE_C, **kw)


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


def tunnel(a, b, color: str = ROUTE_C, width: float = 0.32) -> VGroup:
    """The PINK bind-mount tunnel between two boxes (a laptop folder card and a container): two parallel lines
    with a translucent band. .band, .start, .end (points)."""
    sa = a.get_right()
    eb = b.get_left()
    up = UP * width / 2
    l1 = Line(sa + up, eb + up, color=color, stroke_width=2.5)
    l2 = Line(sa - up, eb - up, color=color, stroke_width=2.5)
    band = Polygon(sa + up, eb + up, eb - up, sa - up, stroke_width=0).set_fill(color, 0.15)
    g = VGroup(band, l1, l2)
    g.band, g.start, g.end = band, sa, eb
    return g


def brick_wall(height: float = 0.6, width: float = 0.4, color: str = ERR_C) -> VGroup:
    """Bricks that seal the tunnel in mock mode."""
    rows = VGroup()
    bh = height / 3
    for i in range(3):
        n = 2 if i % 2 == 0 else 3
        bw = width / n
        row = VGroup(*[Rectangle(width=bw, height=bh, stroke_color=color, stroke_width=1.5).set_fill(color, 0.25)
                       for _ in range(n)]).arrange(RIGHT, buff=0)
        rows.add(row)
    return rows.arrange(DOWN, buff=0)
