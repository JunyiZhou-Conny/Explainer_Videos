# Exercises · CareOneX S2 E5 · One badge

Companion to the episode. Part A answers the seven "Test yourself" questions on the closing card (S16), plus the
pause-and-ponder questions and quick checks along the way. Part B holds hands-on exercises for your own laptop.

Every answer rests on the episode's `BRIEF.md` and `SOURCES.md`. Tags follow the episode: **MEASURED** means
counted offline on the `milestone4` checkout (b75a300). **TEAM NOTES** means the team's own docs say so.
**INFERRED** means our reading of AWS behaviour, not yet tested live. The account number appears only as
`<TEAM_ACCOUNT_ID>`.

---

## Part A · Test yourself (the closing card), with answers

**1. Caller ARN: account, role, session. Where is the permission set?**

`arn:aws:sts::<TEAM_ACCOUNT_ID>:assumed-role/AWSReservedSSO_AC215_<…>/<you>`

- **Account:** `<TEAM_ACCOUNT_ID>` is the building. It is Nadir's production account, and we never show the number.
- **Role:** `AWSReservedSSO_AC215_<…>` is the role your badge is made from.
- **Session:** `<you>` is the session name for this sign-in.

The **permission set** `AC215` is not a fourth part of the ARN. It is the *template* that Nadir edits once in IAM
Identity Center, and Identity Center turns it into that role inside the account. That is why `AC215` shows up
*inside* the role's name. The **profile** `careonex-team` is in the ARN nowhere. It is only your laptop's nickname
for "this account plus this role" in `~/.aws/config`, and it holds no keys. (The role-name shape is INFERRED until
capture A1.)

**2. Order the sign-in steps. Which one has a clock?**

1. `aws configure sso` runs once. It writes the profile and the `sso-session` into `~/.aws/config`: names and an
   address, no keys.
2. `aws sso login` opens a browser.
3. You prove who you are with your password and **MFA**, a second factor on your phone. This is the only step that
   checks a person.
4. Identity Center remembers that sign-in as a token in `~/.aws/sso/cache`.
5. Whenever a tool needs to act, it takes that token to **STS**, which prints temporary keys: an access key, a
   secret and a session token.
6. `aws sts get-caller-identity` holds the badge up to a mirror.

**The clock:** the keys STS prints carry the 8-hour clock, the session length of the `AC215` permission set (TEAM
NOTES). The cached sign-in (step 4) has a second clock. While it is alive, the CLI quietly prints fresh keys. Once
it runs out, nothing can print new ones until you run `aws sso login` again. How long that second clock runs is an
Identity Center setting that only Nadir can see (INFERRED, two clocks).

**3. `just up` says "Sign in first". Who printed it, and why check before Docker?**

The `up` recipe in the `justfile` printed it. Its first line is
`aws sts get-caller-identity --profile "${AWS_PROFILE:-careonex-team}" > /dev/null || { echo "Sign in first: aws sso login --profile careonex-team"; exit 1; }`,
and `docker compose up` comes after it. Without a badge, that line stops before Docker builds a single container.
The check runs this early because a container that starts without a badge fails much later, deep inside a voice
call, with a far less helpful message. (Conny added the gate on 2026-11-23.)

*Follow-up from the brief:* after `aws sso login`, `retrieve` recovers by itself. botocore reads the refreshed
cache through the read-write `~/.aws` mount and prints new keys. `web` probably does not recover. Its voice
library copied the three key slots into environment variables on first use and never looks again. If a call still
fails, run `just down && just up`. (INFERRED: nobody has tested this past an expiry yet.)

**4. Why does an empty `~/.aws/credentials` calm the voice CLI?**

The voice client has two gates in front of the Nova stream.

- **Gate A, the preflight** (`providers/__init__.py:40-50`), only asks: are there keys in the environment, or does
  `~/.aws/credentials` *exist*? SSO never creates that file, so an SSO-only laptop is turned away with "Set AWS
  credentials first …".
- `touch ~/.aws/credentials` creates the file empty, so gate A sees that it exists and opens.
- **Gate B, the resolver** (`credentials.py`), tries keys in the environment first, then the credentials file,
  then your SSO profile. It finds no section for your profile in the empty file, skips it, and still uses the SSO
  lane.

The browser page does not need the file. The web bridge skips the preflight on purpose, because the preflight
rejects valid SSO profiles (`src/web/server.py:201-203`). Only the command-line client and `just smoke` trip on it.

**5. One Allow plus one Deny; a request matching nothing. What happens?**

AWS reads the rulebook the same way for every request. Does any Deny match? Then the answer is no. Otherwise, does
any Allow match? Then the answer is yes. Otherwise, the answer is no.

- A request that matches **one Allow and one Deny** is refused with an **explicit deny**, because a Deny wins over
  any Allow. An example is a training job on a GPU type outside the list of seven.
- A request that **matches nothing** is refused with an **implicit deny**: no rule says yes, and silence means no.
  An example is `s3:GetObject` on an object in a production bucket.

**The implicit deny protects production.** Of the 27 refusals in the 51-case policy simulation, 25 are
`implicitDeny` and only 2 are `explicitDeny` (MEASURED). The two explicit ones are the SageMaker money guards. No
Deny anywhere mentions production.

**6. Who wears the SageMaker hat? Why not hand the ECS hat to Lambda?**

- `AC215-SageMakerExecutionRole` is worn by **SageMaker training jobs**, the training bench, since 2026-11-04. Its
  trust policy names the service `sagemaker.amazonaws.com`. It also names our account inside the address of the
  jobs allowed to wear it (`aws:SourceArn` …`:training-job/*`). The applied trust is INFERRED to match the proposal
  document; capture E5-d would settle it.
- Your own badge is a role too: `AWSReservedSSO_AC215_…`, worn by people who passed SSO and a second factor. STS
  prints the same three-slot card for a person and for a machine.
- Our `iam:PassRole` rule names both sides. It lets you hand only hats named `ac215-*`, and only to a list of five
  services. Lambda is not on that list, so handing `AC215-EcsTaskRole` to Lambda is an implicit deny (simulation,
  line 49). Handing it to ECS is allowed, and the team proved it live with a test task.

**7. One door each: billing, free, allowed-unused, eval-only, never used.**

Any one per group is right:

| Group | Examples |
| --- | --- |
| Bills now, with nobody using anything (shelf rent) | the two S3 buckets, S3 Vectors, the ECR images, the secret `ac215/retrieve-api-key` (about $0.40/month), CloudWatch logs; maybe the 3 alarms. The bill is about $1–2/month in all (INFERRED; E10 does the bill) |
| Used, billed per use, idle costs nothing | Nova 2.5 Sonic, Titan Text Embeddings V2, the Bedrock Knowledge Base, SageMaker training jobs |
| Used and free | IAM Identity Center, IAM, STS, the policy simulator / Access Analyzer, SageMaker pipelines (a definition), the default VPC and security groups, the dashboard (first 3 free), SNS |
| Allowed but unused | Nova Micro, Nova Multimodal Embeddings, Cohere Embed v4, Voxtral, Polly, two Claude models |
| Evaluation only | Nova Pro (writes answers), Nova 2 Lite (judges them), Cohere Rerank 3.5 (the comparison); Nova Lite plans extra searches in an optional `retrieve` mode, off by default |
| Never used (the grey shelf) | EKS/Kubernetes, Lambda, App Runner, Step Functions, CloudFormation (production's tool), a model registry, SageMaker endpoints; Cost Explorer is closed to teammates |

The ECS service, its Fargate task, the load balancer and the public IPv4 billed by the hour. They were deleted on
2026-11-26, so they belong to none of the "now" groups.

---

## Part A2 · The pause-and-ponder questions and quick checks

| Scene | Question | Answer |
| --- | --- | --- |
| S02 | A new bucket is called `careonex-test`. Can your badge touch it? | No. The rulebook only names `ac215-*`, and silence means no. |
| S05 | Why is `~/.aws` mounted read-write? | botocore rewrites the SSO token cache when it refreshes. With a read-only mount, `retrieve` could not refresh its keys. |
| S05 | You log in again at 5:31. Does the browser call work without restarting anything? | Search does: `retrieve` prints fresh keys. Voice probably does not, because `web` keeps the morning's keys in environment variables. Restart it if a call fails. (INFERRED) |
| S07 | Does the browser page need the empty `credentials` file? | No. The web bridge never calls the preflight. |
| S08 | `arn:aws:s3:::ac215-*` has no region and no account. How does AWS know whose bucket it is? | S3 bucket names are global, so the name alone is unique. That is why ours ends in the account number. |
| S08 | Reading an object from a production bucket: Deny, Allow, or neither? | Neither, so it is an implicit deny. |
| S09 | FullAccess would have been easier. What could a teammate have broken? | Production's stacks, its API service, its logs, its network and its images. The naming fence would be gone. |
| S10 | Who may wear the knowledge base hat? | Only Bedrock, and only for our account. Not you, and not a container. |
| S11 | Our hats say "ECS, only for our account". Why isn't "ECS" enough? | ECS serves every AWS customer. The account condition stops another customer's job from borrowing our hat (the confused deputy). |
| S13 | Which model bills while nobody speaks? | Nova Sonic. The microphone streams the whole session, so silence is billed as input too. |
| S14 | Which meters still run with nobody using anything? | Only shelf rent, plus maybe the 3 alarms. |
| S15 | Your badge may read `ac215/*` secret values. Why don't we? | The value would print into your terminal, its history and any recording. Capture it in a variable, or don't run it. |
| S16 | What did Milestone 4 add to AWS? | Nothing. It deleted the one thing that billed by the hour. |

---

## Part B · Exercises on your laptop

Run these from the root of a clone of `milestone4`. **Exercises 1–4 need no AWS and are free.** Exercises 5–8 are
read-only AWS calls with your SSO login. They are free at this volume (INFERRED from AWS pricing), and none of them
creates, changes or deletes anything.

**Before any AWS exercise:**

```bash
aws sso login --profile careonex-team && export AWS_PROFILE=careonex-team AWS_DEFAULT_REGION=us-east-1
```

**Never paste raw output anywhere.** Every command below already masks the account number.

### 1. Measure the rulebook (offline)

```bash
F=docs/milestone3/iam/as-built/ac215-permission-set.json
grep -c '"Sid"' "$F"                                   # statements → 31
tr -d ' \n\t\r' < "$F" | wc -c                         # the committed template → 9145
grep -o '<TEAM_ACCOUNT_ID>' "$F" | wc -l               # placeholders → 33
sed 's/<TEAM_ACCOUNT_ID>/XXXXXXXXXXXX/g' "$F" | tr -d ' \n\t\r' | wc -c   # as applied (dummy id) → 8980 (limit 10240)
jq -r '.Statement[] | select(.Effect=="Deny") | .Sid' "$F"        # the two guard rails
jq -r '.Statement[] | select(.Condition) | .Sid' "$F"             # the four "only if" rules
```

*Answer:* the template overstates the real size because the placeholder `<TEAM_ACCOUNT_ID>` is 17 characters,
while the real account number is 12. That is 5 extra characters × 33 placeholders = 165, and 9145 − 165 = 8980.
As applied, 10240 − 8980 ≈ 1,260 characters are left. That is room for about four more 300-character statements,
or one real widening, so ask Nadir early.

### 2. Two kinds of "no" (offline)

In `docs/milestone3/iam/as-built/policy-simulation-2026-11-11.md`:

```bash
grep -c '^PASS  implicitDeny' docs/milestone3/iam/as-built/policy-simulation-2026-11-11.md   # → 25
grep -c '^PASS  explicitDeny' docs/milestone3/iam/as-built/policy-simulation-2026-11-11.md   # → 2
```

The `^PASS  ` anchor matters. Line 5 is a legend that contains both words, so a bare `grep -c implicitDeny` prints
26.

*Answer:* the two explicit refusals are the SageMaker money guards. One catches a machine type outside the list of
seven, and the other a `MaxRuntimeInSeconds` above 14,400. Neither is about production. Two implicit refusals that
are not about production either are PassRole of an `ac215-*` hat to Lambda and `iam:CreateRole`.

### 3. Watch the badge's tunnel (offline, Docker only, no containers started)

```bash
docker compose config | grep -B1 -A2 'target: /home/app/.aws'                       # the bind, no read_only
docker compose --profile pipeline --profile smoke config | grep -c 'target: /home/app/.aws'   # → 9
docker compose -f docker-compose.yml -f docker-compose.mock.yml config | grep -c 'target: /home/app/.aws'  # → 0 (the app)
docker compose -f docker-compose.yml -f docker-compose.mock.yml --profile pipeline --profile smoke config \
  | grep -c 'target: /home/app/.aws'                                                # → 6 (pipeline jobs are not mock mode)
env -u HOME docker compose config 2>&1 | grep -m1 'source: /.aws'                 # the Windows trap
```

*What to see:* the bind has no `read_only`, because botocore must be able to refresh the cache. Mock mode mounts
nothing into the app. With `HOME` blank, the source becomes `/.aws`, an empty folder at the root of the disk.

### 4. Meet the voice quirk without spending a cent (offline)

Use an empty fake home, so no real keys are found. Run `uv sync` once first, then call the virtual environment's
Python directly, because `uv` itself looks for its cache under `HOME`:

```bash
cd src/voice && uv sync
T=$(mktemp -d)
CHECK='from careonex_voice.providers import _nova_preflight; _nova_preflight(); print("preflight passed")'
HOME=$T env -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY .venv/bin/python -c "$CHECK"   # → "Set AWS credentials first …"
mkdir -p "$T/.aws" && touch "$T/.aws/credentials"                                        # an EMPTY file
HOME=$T env -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY .venv/bin/python -c "$CHECK"   # → "preflight passed"
```

*Answer:* the resolver will still use your SSO profile after the `touch`. It finds no section for your profile in
the empty file, skips that lane and falls through to SSO. Do **not** test this with `uv run careonex-voice` and
real credentials: that opens a billed Nova session.

### 5. Hold your badge up to the mirror (AWS, free, read-only)

```bash
aws sts get-caller-identity --query Arn --output text \
  | sed -E 's/[0-9]{12}/<TEAM_ACCOUNT_ID>/g; s#(AWSReservedSSO_AC215)_[^/]+#\1_<suffix>#; s#/[^/]+$#/<you>#'
```

*What to see:* `AWSReservedSSO_AC215_<suffix>`. The `AC215` inside the role's name is the permission set's trace.
The same check from *inside* a container builds the `data` image once and is free. The JSON it prints also holds
the account number, hence the mask:

```bash
just whoami | sed -E 's/[0-9]{12}/<TEAM_ACCOUNT_ID>/g; s#(AWSReservedSSO_AC215)_[^/]+#\1_<suffix>#; s#/[^/"]+"#/<you>"#'
```

### 6. Read your badge's clocks (local, free; never prints a token)

```bash
jq -r 'input_filename + "  " + (.expiresAt // "")' ~/.aws/sso/cache/*.json 2>/dev/null
```

*What to see:* more than one file. One is the client registration, with its own long `expiresAt`. One is your
sign-in token. The token's `expiresAt` moves every time it refreshes, so it does not tell you how long your sign-in
lasts. That length is an Identity Center setting that only Nadir can see. Only ever select `expiresAt`: the same
files hold access tokens.

### 7. No rule = no (AWS, free, read-only)

```bash
aws s3 ls                                   # every bucket in the account → AccessDenied (INFERRED)
aws s3 ls "s3://ac215-program-kb-$(aws sts get-caller-identity --query Account --output text)/config/" | wc -l
```

*Answer:* `aws s3 ls` without a bucket name needs `s3:ListAllMyBuckets`, and no statement allows it (MEASURED: it
is not in the policy). The result is an implicit deny. The second command names an `ac215-*` bucket, which the
course-buckets statement allows. It prints only a count, so the bucket name, and with it the account number, never
appears.

### 8. Your view of money (AWS, free, read-only)

```bash
ACCT=$(aws sts get-caller-identity --query Account --output text)   # never echo it
aws budgets describe-budget --account-id "$ACCT" --budget-name AC215-Bedrock-Monthly \
  --query 'Budget.{limit:BudgetLimit.Amount,actual:CalculatedSpend.ActualSpend.Amount,forecast:CalculatedSpend.ForecastedSpend.Amount}'
aws budgets describe-budgets --account-id "$ACCT" --query 'Budgets[].BudgetName' 2>&1 | sed -E 's/[0-9]{12}/<TEAM_ACCOUNT_ID>/g'
```

*Answer:* the first command works, because `budgets:ViewBudget` is allowed only on `budget/AC215-*`. The second is
expected to fail with `AccessDeniedException` (INFERRED; capture A3). Your badge's view of money ends at the two
course budgets, Bedrock $30 and SageMaker $40. The account's overall budget and Cost Explorer belong to the owner.

---

**Never for this episode:** `get-secret-value`; anything that names a `careonex*` resource; `aws elbv2
describe-load-balancers` or `aws logs describe-log-groups` without an `ac215` prefix filter, because they print
production's names; `uv run careonex-voice` or `just smoke` against real Nova (billed per second); `just run`
(starts billed ingestion).
