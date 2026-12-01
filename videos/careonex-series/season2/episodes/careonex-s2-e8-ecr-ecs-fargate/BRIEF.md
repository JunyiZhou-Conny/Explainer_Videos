# Brief · CareOneX S2 E8 — To the cloud I: one string changed, so what got built between the two ends of it?

*A shelf and a taxi — ECR, ECS Express, Fargate, and the Kubernetes we didn't use.*

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E8"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates), `docs/STYLE_GUIDE.md`.
Facts: the season digests `cloud-deploy-network` §1–6, §10–11, §13–14, `containers-local` §1.4 and §8, `ml-on-aws`
§9, `aws-account` §2 rows 15–18, and the CareOneX repository at **`milestone4` @ `b75a300`** (2026-11-28, "Merge pull
request #26"). Every on-screen fact is in **SOURCES** below with its tag. The offline measurements behind the
`MEASURED` tags are reproducible with `checks/e8_facts.sh` (read-only, no AWS, writes nothing; it masks the hostname
and any 12-digit number before printing).

**Privacy is the second subject of this episode.** The committed files already use `<TEAM_ACCOUNT_ID>`
(`express-service.json`, and `ac215-permission-set.json` 33 times, MEASURED); *live* outputs (image URIs, service ARNs,
the URL) carry the real id or the deleted hostname. The policy file still holds AWS's two DLC registry account
numbers, so it is shown by Sid only. On screen they are *always* `<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/…`,
`<SERVICE_URL>`, `<API_KEY_SECRET_ARN>`. The ECS and EC2 consoles are only ever schematic `illustration` panels.
`deploy/retrieve/README.md:12-16`, `docker-compose.cloud.yml:9,13`, `src/retrieve/API.md:14`, `README.md:335,344` and
`docs/milestone3/screenshots/deployed-service-curl.png` are **never** shown unredacted (they hold the hostname).

**Where the season plan, the team docs and the code disagree, the code (and a measurement) wins; say the difference
on screen, kindly.** Checks added for this brief on 2026-11-30 (tag MEASURED), all offline on a read-only checkout:
`git log`/`git show` over `deploy/retrieve`, `git grep` for Kubernetes, `docker compose config` with and without the
cloud override, timestamp and cost arithmetic.

| topic | season plan / digests / team docs | what the code or a measurement says (use this) |
| --- | --- | --- |
| The first size | SEASON2 ch.8: "2 → 4 vCPU" | The committed request was born at **`"cpu": "2048", "memory": "4096"`** (`dd459dd`, 11-11 19:37 UTC) and changed to `"4096"`/`"8192"` in **`c38c449`** (11-11 23:35 UTC): 16 minutes after the 2 vCPU numbers were committed (`02acec1`, 23:19), twelve minutes after the resize was sent (23:23:04) and three after it finished (23:32:05). The diff itself is the "born on" beat. MEASURED (`git show <c>:deploy/retrieve/express-service.json`) |
| ARM64 or X86_64 | M3 task file: "On a Mac it prints `linux/arm64` … **Use ARM64.**" (`docs/milestone3/team-tasks/2-deployment-ecs-express.md:134-139`) | Committed **`X86_64`** from the first commit (`express-service.json:29`), because the image was built "on an x86 machine (like the cloud machine this image was built on)" (`deploy/retrieve/README.md:111`). Not an error: a plan that changed with the build machine. Say both |
| What the 00:25 rollback undid | digests: "a deploy of `local-marco1-4e01387`" | Tag `4e01387` names the code commit **"retrieve: answer GET / with what this service is"** (11-12 00:03 UTC). The runbook does not record *why* the alarm fired. The warning "malformed test calls (422) or unknown paths (404) during a deploy can trip the alarm" entered the runbook in the same commit as the rollback note (`253bd9d`, 01:40). A plausible story (INFERRED, never stated as fact): a test of the new `/` page hit the *old* task, which had no `/`, and the 404s counted. MEASURED (`git show -s 4e01387`, `git log -S "rolled back a deployment"`) |
| Image sizes | SEASON2: "~2.1 GB laptop, 547 MB ECR, 88 MB swap" | **Four** figures, all in team docs: 226 MB light and **1.42 GB** with the reranker, "measured on Docker Desktop (arm64)" on an Apple M4 (`src/retrieve/README.md:102-104, 133`; `d7ce161` message; repeated in `2-deployment-ecs-express.md:60`), "about **2.1 GB** in all" for the deploy image built on an x86 cloud machine (`deploy/retrieve/README.md:99, 111`), "this **547 MB** image" in ECR (`:75`), 88 MB model (`:100`, `:323-324`). 547 vs ~2 GB = compressed vs unpacked (INFERRED, AWS documents that `describe-images` reports compressed size; settle with A6). 1.42 vs ~2.1 GB = an arm64 build on a Mac vs an amd64 build (+ the 88 MB model) on an x86 machine: different torch wheels and possibly a different way of counting (INFERRED; exercise 4 compares the two architectures) |
| "Fargate pulls the 2 GB image" | `deploy/retrieve/README.md:211-212` | It downloads compressed layers (≈ 547 MB) and unpacks them to ≈ 2 GB on the task's disk (INFERRED). Say "a 547 MB download that unpacks to about 2 GB" |
| Redeploy length | SEASON2: "~10-minute redeploys" | **9.0, 10.6, 10.5 and 9.8 minutes** for the four recorded updates; the first create **5.0 minutes** (302 s). MEASURED (arithmetic on `deploy/retrieve/README.md:216-221, 295-300, 329-335, 349-354, 366-371`) |
| Cost | SEASON2 C4: "$5.6–6.1/day at 4 vCPU" | MEASURED from the runbook's own per-hour rows (`:64-67`): **$5.64–6.12/day** at 4 vCPU, $3.29–3.77 at 2 vCPU. Running 11-11 23:04 → some hour on 11-26 = 14.0–15.0 days → **≈ $79–92** (INFERRED: teardown hour not recorded; the bill would settle it, A14). The total, the "$50/month" contradiction and the bill arithmetic are E10's (season "taught once"); E8 keeps the per-day meter |
| Kubernetes | SEASON2: "appears nowhere in the repo" | **0 files** mention Kubernetes or kubectl outside `snapshots/`; **0** `eks:` actions in the permission set. MEASURED (`git grep -c`, `grep -c '"eks:'`) |
| CD | SEASON2: "the build job never pushes" | `ci.yml` builds eight images with `docker buildx bake` (`:184-192`), has **no** push, no ECR, no deploy step, and never builds the *deploy* image (no `EXTRAS`, no model). MEASURED (`grep -n -i -E 'docker push|\becr\b|--push'` → none) |
| Local vs cloud wiring | SEASON2 hook | `docker compose config` resolves `web`'s `CAREONEX_RETRIEVE_URL` to `http://retrieve:8080`; with `-f docker-compose.cloud.yml` and a dummy key, to `https://<SERVICE_URL>` (masked). Without the key, Compose refuses: "export CAREONEX_RETRIEVE_API_KEY first". MEASURED |
| Who shipped it | SEASON2: "all `deploy/retrieve` commits authored Claude" | **8 commits** touch `deploy/retrieve`, all authored "Claude", 11-11 19:37 → 11-12 03:56 UTC; the plan's owner is Conny (`docs/milestone3/team-tasks/README.md:20`), and the M4 plan says "Conny did the M3 deployment" (`docs/milestone4/team-tasks/README.md:86`). The *local* mount-the-model file `docker-compose.cross-encoder.yml` was committed by Conny, co-authored with Claude (`d7ce161`, 11-11 12:36 ET; trailer `Co-Authored-By: Claude`). Framing: "the runbook written under your objective" |
| Teardown | SEASON2: "deleted 11-26 (M4 task A7)" | TEAM NOTES only (`docs/milestone4/design.md:248`, `docs/testing.md:166`); the hour is not recorded; A7 says "post in the team chat, wait for a yes" (`docs/milestone4/team-tasks/3-one-command-mock-mode.md:981-984`). Capture A7 confirms nothing is left running |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply. She knows what `/retrieve` *returns*; this episode is about where it *ran* in M3 and what was built
  around it.
- From **S2 E6**: images as stacks of layers, Dockerfiles line by line, the virtualization ladder up to "Docker
  Desktop's hidden VM", the nine Compose services, `just up`. From **S2 E7**: the fine-tuned cross-encoder, how it was
  trained, and the hand-off "the model goes into a Docker layer". From **S2 E5**: the account as a fenced building,
  roles as hats, PassRole.
- From the AC215 videos she produced: Docker push and `arm64` vs `amd64` (L2), Cloud Run and the 2×2 of deployment
  options (L14), pushing to ECR (L15), Kubernetes and the cheese app on GKE (L22), Pulumi (L20).

What she finds murky (her words: "aws setup with all the services … dockers, containers virtualization, kubernetes,
ecs, ecr, fargate, networking"): the names blur together. Which one stores, which one runs, which one is the machine,
and why there was a bill when nobody was calling. She has **never run the AWS transition herself**, although the M3
plan put the deployment under her name.

**The belief to break, gently:** "deploying to the cloud means uploading my code to AWS, and AWS runs it". What
actually happens: you upload a **sealed box** (an image) to a **shelf** (ECR); you file a **standing order** (an ECS
service) that says "always keep one of these running"; AWS **rents a tiny machine** (Fargate) to open the box on;
and one call (**Express Mode**) also builds the **receptionist, the address, the fire alarm and the diary** around
it. Each of those is a separate thing with a separate name and, mostly, a separate bill.

**The second belief to break:** "Kubernetes is what everyone uses, so we must have used something like it
underneath". ECS is AWS's own orchestrator; it makes the same promises Kubernetes makes, with a different vocabulary,
and Express Mode hides even that. We never ran Kubernetes, and there are good, checkable reasons.

**Framing for authorship ("you shipped this"):** M3 objective 2 is recorded under Conny's name
(`docs/milestone3/team-tasks/README.md:20`; `README.md:239`). All 8 `deploy/retrieve` commits are authored "Claude"
(MEASURED); say "the runbook written under your objective", and leave the question of who typed which command to
Conny (open question 7). The local, mount-the-model version that came first, `docker-compose.cross-encoder.yml`, was
committed by Conny, co-authored with Claude (`d7ce161`).

**After the video, Conny can:**
1. **Build the deploy image** in two steps — the base with `EXTRAS=cross-encoder`, then the three-line
   `deploy/retrieve/Dockerfile` whose **build context is the model folder** — and say why the model is **baked in**,
   not mounted or downloaded: "one image tag pins both the code and the model"; plus why `HF_HUB_OFFLINE=1` (the proxy
   CA as a **build secret**, never an `ARG`, is a 6-second beat plus exercise 4's note).
2. **Explain CPU architecture**: `linux/amd64` ↔ `cpuArchitecture: X86_64`; `linux/arm64` ↔ `ARM64`; what `exec format
   error` means; why `docker buildx build --platform linux/amd64` on an Apple-silicon Mac is slow (emulation); why the
   plan said ARM64 and the commit says X86_64.
3. **Name the four shelf words with our names**: registry `<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com`,
   repository `ac215-retrieve`, tag `ac215-rr-marco1-20261112-000941-0d0ce6f` (`<model run>-<code commit>`), digest
   `sha256:…`; what `get-login-password` does; what scan-on-push does; why a model swap uploads **88 MB** and not 2 GB;
   and how ~2 GB and 547 MB can both be true (the 226 MB / 1.42 GB arm64 figures are in the errata and exercise 4).
4. **Say what an orchestrator promises** — keep the desired count, replace a dead copy, roll out a new version
   without a gap — and map the ECS words onto our project: cluster `default`, service `ac215-retrieve`, task definition
   (made by Express from our JSON), task (the one running copy).
5. **Explain Fargate** as "a taxi, not a car": CPU and memory rented while the task exists (metered per second, stopped
   only by deleting it), no machine of ours, a
   vCPU is a hyperthread; why the team went from 2 to 4 vCPU (median rerank **976 ms with 4/20 fallbacks** vs **559 ms
   with 0**); and the price of that choice (≈ **$3.3–3.8 → $5.6–6.1 a day**, with nobody calling).
6. **Read `express-service.json` field by field** (34 lines: name, three role ARNs, `/health`, image, port 8080,
   `AWS_DEFAULT_REGION`, `CAREONEX_EMF=1`, `secrets`, 4096/8192, `X86_64`, scaling 1/1), list what Express **built**
   (load balancer, target group, security groups, HTTPS URL, autoscaling, log group, `RollbackAlarm`) and what we
   **left out on purpose** (`cluster` → `default`, `networkConfiguration` → the default VPC, `command`,
   `awsLogsConfiguration`, `taskDefinitionArn`, `tags`).
7. **Narrate a deploy's life**: the 5-minute birth (23:04:41 → 23:09:43) (the 30 s of HTML 503 after "steady" is
   a chip to E9), the ~10-minute redeploys (six deployments for five images), the 5 % canary, the real automatic rollback at 00:25 on 11-12, the teardown on 11-26, and
   what is still on the shelf (ECR images, cents a month).
8. **Hold up the Kubernetes ↔ ECS Rosetta stone** (Pod ↔ Task, Deployment ↔ Service, manifest ↔ task definition,
   Service/Ingress ↔ ALB + target group, Node ↔ hidden by Fargate, control plane ↔ ECS itself, probe ↔ `/health`,
   HPA ↔ `scalingTarget`) and say plainly **why we never used Kubernetes**: one stateless service, no EKS permissions,
   a control plane and nodes to run and pay for (INFERRED); App Runner closed to new customers; and the honest
   difference from the course's Cloud Run: **Cloud Run can scale to zero, ECS Express does not**.
9. **Answer "how many microservices did we run on AWS?"**: **one** container service (retrieve, with the reranker as
   a library inside it); everything else on AWS is a managed service we *call*; `web` and the voice agent never ran
   there; and in M4 nothing runs there at all.

---

## The hook (S01)

Two panels, the same voice code (TEAM NOTES / READ IN CODE / MEASURED):

- **Left, the laptop (M2, and M4 today):** `web` finds retrieve at `CAREONEX_RETRIEVE_URL: http://retrieve:8080`
  (`docker-compose.yml:145`).
- **Right, M3 (11-12 → 11-26):** the same variable reads `https://<SERVICE_URL>` (`docker-compose.cloud.yml:13`,
  value masked), plus one more: the API key (`:14`). Two variables per service, not new logic.

Card: *"For Milestone 3 the voice code learned one thing: to send a key header when one is set (two lines,
`c2268a0`, 11-12 03:33 UTC; see E9). Everything else was one string: `http://retrieve:8080` → `https://<SERVICE_URL>`.
Between those two ends, what got built?"* (READ IN CODE `src/voice/careonex_voice/knowledge/retrieval.py:32-33`;
MEASURED `git log -S CAREONEX_RETRIEVE_API_KEY -- src/voice`.) The right panel then fills, item by item, with GOLD coins on the ones that
bill, in two rows: **on the request's path** — a street sign (URL), a padlock (certificate), a receptionist (load
balancer), a fence, the rented microVM (the task); **behind the scenes, before and around it** — a shelf, an
orchestrator desk, three hats (IAM roles), a locker (secret), a diary (log group), a fire alarm — and a meter reading
**≈ $6 a day**.

Second card, the riddle: *"The same image is 'about 2.1 GB' on the build machine, '547 MB' on the shelf, and swapping only
the model uploads '88 MB'. How are all three true?"* (Answered in S06.)

---

## Prerequisites and links

| Before E8 | Why |
| --- | --- |
| **S2 E0** (the map) | the milestone ribbon; M3 is 11-04 → 11-12 |
| **S2 E5** (one badge) | the fenced building, `ac215-*` names, roles as hats, PassRole (used in S09, taught there) |
| **S2 E6** (one line of code) | images, layers, the cache (V-G `LayerStack`), the ladder (V-F `ApartmentBuilding`), Compose service names |
| **S2 E7** (one training run) | the fine-tuned model folder with `careonex_reranker.json`; the 1,000 ms deadline and the fallback |
| Optional: S2 E1 | "process, port, request, name" (S01 and S07 use them) |

**Course version (GREY tags; generic theory linked, not re-taught):**
- AC215 **L2** `ac215-l02-containers-1`: 01:22 "Image, layer, container, registry", 18:47 "The layer cache", 20:42 "Tag
  and push", **22:46 "Platforms: arm64 vs amd64"**.
- AC215 **L14** `ac215-l14-serverless-deployment`: **01:17 "One app, four ways to deploy it"** (the 2×2: what you hand
  over × who runs the machine), 12:44 "Deploy the same image", 15:13 "Who may call it, and who it runs as" (E9),
  28:53 "Clean up, and what serverless costs" (scale to zero).
- AC215 **L15** `ac215-l15-vertex-ml-workflows` (content is AWS): 01:10 "Where we are, in AWS words", **22:35 "Build and
  push: your own registry"** (ECR).
- AC215 **L22** `ac215-l22-kubernetes-cloud`: **00:00 "Who restarts it at 2 a.m.?"**, 03:05 "Inside a cluster: brain and
  workers", 08:47 "Two objects: a Deployment and a Service", 10:49 "Desired state: Pods that come back", 21:57 "The
  journey of one click", 26:00 "Logs, then scaling at two levels".
- AC215 **L20** `ac215-l20-deployment-pulumi`: 13:30 "Pulumi: desired state, not steps" (the road not taken: we have
  no infrastructure-as-code; one JSON file and the AWS CLI instead).
- Season 1 **E1 S06** ("SOW: GCP (Cloud Run, Vertex AI) vs built: AWS"): one beat in S16.

**Prepares:** E9 (the HTTPS request through the load balancer this episode builds; the three hats at task start;
the key in the locker), E10 (the log group and `RollbackAlarm` this episode creates; the meter), E11 (CI builds
images but never pushes: "the CD we don't have"), E12 (the TF question "where is your cloud deployment?").

---

## Length and parts

~30 minutes final. Narration **~4,060 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm) ≈ 23.3 narration minutes;
× 1.3 for terminals, diagrams and ponder timers ≈ 30–31 minutes. Word budgets per scene are targets (±15 %).

- **Part 1 = S01–S08, "From the laptop to a shelf"** (~2,030 words, ~15.2 min): the hook, the two builds and the
  baked model, CPU architecture, the shelf (ECR), layers on the wire and the size riddle, the dress rehearsal, and
  what an orchestrator promises.
- **Part 2 = S09–S17, "One call builds a building"** (~2,030 words, ~15.2 min): the three layers (Express → ECS → Fargate), the JSON field by field, what it built
  and the 5-minute birth, Fargate sizing, the meter, canary and rollback, teardown, the Kubernetes Rosetta stone, the
  roads not taken, and "how many microservices?".

The cut is the episode's own seam: Part 1 ends with **a box on a shelf and a promise not yet made** — the image is in
ECR, nothing is running, and the last frame is an empty dashed building labelled "standing order: keep 1 running"
with the parked question *"Who keeps that promise, and on what machine?"* Part 2 opens by filing that order.

---

## Colours (season table, applied)

| meaning here | colour / shape |
| --- | --- |
| our code: the `retrieve` container; `web` on the laptop | BLUE rounded box, "CONTAINER" tag |
| the reranker inside retrieve | lighter BLUE box *nested inside* retrieve, "LIBRARY" (never its own CONTAINER tag) |
| images (crates) and layers (slabs); the model folder; ECR's contents | GREEN: an image is a GREEN crate with its tag on a sticky note; layers are GREEN slabs; the 88 MB model slab is GREEN with a YELLOW outline |
| AWS managed pieces: ECR (the shelf), ECS (the orchestrator desk), the ALB (receptionist), target group, CloudWatch log group (diary), `RollbackAlarm` (fire alarm), Auto Scaling, Secrets Manager (locker) | ORANGE boxes, "AWS" tag; we call/configure these, we do not run them |
| our container running in AWS: the one Fargate task | BLUE box inside a **dashed ORANGE microVM outline**, "FARGATE TASK" |
| the AWS account boundary (callback to E5) | ORANGE dashed outline; the glass wall to production dimmed in the background |
| the laptop, the terminal | GREY (kit `laptop()`, `terminal()`) |
| network routes, ports, URLs: `retrieve:8080`, `<SERVICE_URL>`, port 8080, 443 | PINK arrows and labels |
| the $2,982 question (the 20 MLTSS lookups of the sizing test) | YELLOW token |
| IAM roles | WHITE hats (named only; taught in E5/E9) |
| money: per-hour meters, coins on "bills while it exists" | GOLD (taxi meter for Fargate/ALB/IPv4; coin for ECR storage and the secret) |
| failures: `exec format error`, HTML 503, fallbacks, the rollback | RED |
| INFERRED | PURPLE filled tag |
| deleted resources (service, task, ALB, URL, IPv4) | the thing's colour, dashed, RED stamp "deleted 11-26" |
| Kubernetes side of the Rosetta stone (L22's cheese app) | GREY, dashed — "the road not taken" (never BLUE: it is not our code) |
| people (calendar ribbon only) | Junyi `#9FB4FF`; "Claude" WHITE dashed lane for the 8 deploy commits; Marco TEAL (the model) |

Never TEAL for containers. Console views are `illustration` only. JSON panels use the kit's `code_panel()`:
keys WHITE, our names (`ac215-…`) GREEN-underlined, placeholders `<…>` YELLOW, numbers GOLD only when they are money.

---

## Running example

- **The box**: `ac215-retrieve:ac215-rr-marco1-20261112-000941-0d0ce6f` — the code of commit `0d0ce6f` plus the model of
  SageMaker job `ac215-rr-marco1-20261112-000941` (TEAM NOTES `deploy/retrieve/README.md:14`). The last of **five**
  tags pushed (S05's shelf shows all five). **The conveyor (S02–S07) follows the first box instead**,
  `ac215-retrieve:local-marco1-dd459dd`, the one that went live at 23:04: it carries the model Marco trained on his
  laptop (`local-marco1-20261111-001921`, which S07's `/health` shows). Say once: "the first two boxes carried a
  model Marco trained on his laptop; E7's SageMaker model arrived at 01:26" (S06's swap is the moment the box changes
  model).
- **The shelf**: `<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/ac215-retrieve` (never the number).
- **The order**: `deploy/retrieve/express-service.json` (34 lines, READ IN CODE), shown whole in S09.
- **The question that rides through**: the season's YELLOW token, "What is the income limit for MLTSS in New
  Jersey?" — the exact body of the runbook's 20-lookup sizing loop (`deploy/retrieve/README.md:229-232`), and of the
  dress rehearsal (`:145-147`). Its answer, "$2,982 per month in 2026", appears only as a callback to E4.
- **The clock**: the calendar ribbon zooms into **11-11 19:37 → 11-12 03:56 UTC** (eight hours, eight commits, five
  images, six deployments and one automatic rollback; MEASURED count from `deploy/retrieve/README.md:216-221, 295-300,
  388, 329-335, 349-354, 366-371`; the resize reused the `dd459dd` image), then jumps to **11-26** (teardown) and **M5** (recreate).
- **Placeholders**: `<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>`, `<IMAGE_TAG>`, `<API_KEY_SECRET_ARN>`. Digests are drawn as
  `sha256:9f3c…` with an `illustrative` tag (no real digest is in the repo).

---

## Visual set pieces (the 3Blue1Brown part)

Class names for `scenes/common.py`; shared ones go to `careonex_kit.py` in the season toolkit PR (V-H, V-J, V-T are
season set pieces; V-F and V-G are reused from E6).

- **V-H · `ImageConveyor` (S02–S07; reprised S10, S17).** A left-to-right conveyor across the frame, six stations,
  each with the command printed under it in mono: (1) **build** — two GREY workbenches inside the laptop: bench A takes
  the `src/retrieve` folder and the word `EXTRAS=cross-encoder` and outputs a tall GREEN crate tagged
  `careonex/retrieve:cross-encoder`; bench B takes that crate plus a small GREEN folder `model/` (with a visible file
  `careonex_reranker.json`) and outputs the same crate with **one new thin slab on top**, tagged
  `ac215-retrieve:local-marco1` (the laptop model, TEAL-outlined slab). (2) **inspect** — a socket-shaped badge stamped on the crate's side:
  `linux/amd64`. (3) **tag** — a YELLOW sticky note `local-marco1-dd459dd` slapped on, and the registry prefix
  `<TEAM_ACCOUNT_ID>.dkr.ecr…/` slides in front of the name. (4) **push** — the crate rides a PINK arrow out of the
  laptop into an ORANGE warehouse "ECR" with one shelf labelled `ac215-retrieve`; a WHITE fingerprint card
  `sha256:9f3c…` (illustrative) is pinned to the shelf slot. (5) **pull** — later, an ORANGE robot arm "ECS" (named in S08) takes the
  crate by its fingerprint. (6) **run** — the crate opens inside a dashed ORANGE outline "the machine AWS rents · 2 vCPU · 4 GB ·
  X86_64" (its name, "Fargate task", arrives in S08/S11; a chip: "a vCPU is one hyperthread, about half a physical
  core — more in S11"); a BLUE box `retrieve` appears with a lighter-BLUE "LIBRARY: reranker" inside, a PINK door `:8080`.
  **Mechanism beat (S04):** a second crate built on a GREY Apple-silicon laptop carries a socket badge `linux/arm64`;
  at station 6 its plug does not fit the X86_64 socket; RED spark `exec format error`; the task outline blinks RED and
  vanishes; the arm reaches for it again and it fails the same way (three blinks, PURPLE: "on a first create it keeps
  trying, INFERRED; on an update the deploy is rolled back, S13"). Two exits fork above the Mac: "rebuild with
  `buildx --platform linux/amd64`" (a slow-turning gear, "emulated") or "change the socket to `ARM64`" (a GOLD tag
  "about 20 % cheaper").
- **Layer dedup on push (S06) — `OnlyTheTopSlab`.** V-G's slab stack, re-labelled for the deploy image, bottom-up:
  `python:3.12-slim` · `uv` · `pyproject + uv.lock` · `uv sync` (**fat slab: torch + sentence-transformers**) · code ·
  `uv sync` (project) · `useradd app` · settings strip · **`/models/reranker` (88 MB, YELLOW outline)**. On the left
  the laptop's copy; on the right ECR's shelf already holding the same stack (from the previous push). The push is
  animated as a **checklist**: for each slab, a small "do you have `sha256:…`?" question flies right; ECR answers
  "already exists" (WHITE tick) for every slab but the new ones on top: one big model slab, whose byte counter climbs
  to **88 MB**, plus a tiny deletion slab beside it (PURPLE INFERRED until L-E8b is captured). Second beat: `Dockerfile.swap-model` — `RUN rm -rf /models/reranker` puts a thin
  "deletion sheet" slab on top of the old model slab (the old slab greys but **stays**), then the new model slab
  lands on top: "a new top layer hides; it doesn't shrink" (PURPLE INFERRED). Third beat: **the size riddle**, the hook's three numbers only — the
  same stack drawn twice, once as fluffy unpacked slabs on the build machine ("≈ 2 GB on disk") and once as
  vacuum-packed bricks on the shelf ("547 MB stored"), PURPLE until A6; and the 88 MB = the new top slab. The
  226 MB / 1.42 GB arm64 figures go to the errata strip and exercise 4.
- **`BakeOrMount` (S03).** Two retrieve boxes side by side. Left "laptop (`just serve-cross-encoder`)": a PINK tube
  from a GREY host folder `src/reranker/runs/<run>/model` into `/models/reranker:ro` (a bind mount). Right "cloud": no
  laptop exists — the tube dangles, RED "no laptop folder to mount" — so the folder is poured *into* the crate as a
  slab. Below, the team's four-row comparison table builds (size / startup / versioning / permissions; baked wins on
  "one tag pins code and model"). A third option ghosts in GREY dashed: "download from S3 at start" with a small S3
  bucket and a stopwatch on every start, plus an extra hat permission.
- **`SocketCheck` (S04).** Close-up of two wall sockets labelled `X86_64` and `ARM64` and two plugs `linux/amd64`,
  `linux/arm64` — the image's platform is a plug shape; the task's `cpuArchitecture` is the socket. Mismatch → spark.
  An inset shows *why*: a tiny instruction strip `48 89 e5 …` (x86 bytes, illustrative) fed to an ARM chip glyph,
  which returns "?". Emulation drawn as an interpreter figure translating instruction by instruction, slowly.
- **`OrchestratorDesk` (S08; reprised S13, S15).** An ORANGE desk "ECS" with a card file. Card 1: **task definition**
  (a form: image, port, CPU, memory, env, secrets, roles). Card 2: **service** (a standing order: "keep **1** copy of
  card 1 running, behind this address"). Below the desk, a dashed building "cluster `default`" (a named area, empty,
  free). A loop animates: *observe* (count running tasks: 1 ✓) → *compare* with desired (1) → *act* (nothing). Then a
  RED lightning strikes the task (crash) → observe 0 ≠ 1 → act: start a new task from card 1 → back to 1 ✓. Third run:
  a new card 1′ arrives (new image tag) → the desk starts a task from 1′ *next to* the old one, waits for its health
  check, then retires the old one (the rolling deploy), with a caption: "during a deploy ECS runs a second task for a few
  minutes; the 1/1 dial is the steady count, and the extra task bills too" (resize: both ran 23:24:42 → 23:32:05,
  TEAM NOTES `deploy/retrieve/README.md:295-300`). A dial on the service card: `min 1 · max 1` (pinned) with a
  ghost dial "default max 20" crossed out (each task bills).
- **`ExpressBuilds` (S09–S10) — "what one Express call builds".** The JSON in the centre as a `code_panel()`. Each key
  in turn lights and throws an arrow to the piece it causes, which assembles around it in a ring: `serviceName` → a
  name plate; `infrastructureRoleArn` → a WHITE hard-hat on an ORANGE builder figure that then **builds**: an ORANGE
  receptionist desk **ALB** with a PINK door `:443` and a padlock (certificate, PURPLE INFERRED), a clipboard **target
  group** ("task IP :8080"), two fence segments **security groups**, a PINK street sign **`https://<SERVICE_URL>`**, a
  dial **autoscaling 1–1**, a book **log group `/aws/ecs/default/ac215-retrieve-<suffix>`**, a smoke detector
  **`RollbackAlarm`**; `executionRoleArn` → a second hat on an ORANGE "stage hand" who will fetch the crate, the
  secret and open the diary (E9); `taskRoleArn` → a hat dropped on the BLUE retrieve box (E9); `healthCheckPath` → a
  stethoscope from the receptionist to the door `/health`; `image` → the crate from the shelf; `containerPort` → the
  door `:8080`; `environment` → two sticky notes; `secrets` → a padlocked locker with a pipe into the box (E9);
  `cpu`/`memory`/`cpuArchitecture` → the dashed microVM outline sizes itself; `scalingTarget` → the dial. Then two
  **left-out keys** appear as **dashed GREY boxes** at the ring's edge: `cluster` → "`default`" and
  `networkConfiguration` → "the account's ready-made private network (E9)". The other four (`awsLogsConfiguration`,
  `command`, `taskDefinitionArn`, `tags`) are in exercise 1.
  Final beat: everything except the crate and the JSON gets a small GOLD coin or a "free" tag (ALB coin, IPv4 coins,
  Fargate meter; target group/SGs/cluster "free").
- **`BirthTimeline` (S10).** A horizontal timeline 23:04:41 → 23:10:15 UTC with four ticks from the runbook (created ·
  task started 23:08:23 · registered 23:09:02 · steady 23:09:43), the segments labelled (INFERRED where marked):
  "building the ALB and URL; finding a microVM; pulling 547 MB" (3 min 42 s), "unpacking, starting, model load ~4.7 s,
  first `/health`" (39 s), "receptionist adds the worker" (41 s). After "steady", a thin RED stripe 30 s long
  with a chip "a 30-second HTML 503 from the receptionist, explained in E9", then GREEN `/health` 200 `"loaded": true,
  "threads": 2`.
- **V-J · `CostMeters` (S12; reused by E10).** Three GOLD meters on a dashboard: a **taxi meter** (Fargate task
  $0.197/h + ALB $0.023/h + IPv4 $0.015–0.035/h) ticking with **no passengers in the cab** (the request counter at 0);
  a **coin slot** (Bedrock: a coin drops only per lookup: "a fraction of a cent"); a **piggy bank** (ECR storage
  $0.10/GB-month, ≈ $0.05/month; the secret $0.40/month). The taxi meter's display rolls to **$5.64–6.12 / day**; a ghost
  second cab at 2 vCPU shows $3.29–3.77/day. E8 builds only the taxi meter (the other two are drawn dim with a "see E10"
  chip; the stopwatch was built in E7 and is not on this panel; season build order in SEASON2 "Shared set pieces"); E10 owns the 11-11 → 11-26 total, the $50/month contradiction and the full three-meter dashboard.
- **`SizeStopwatch` (S11).** Two Fargate outlines side by side: 2 vCPU / 4 GB and 4 vCPU / 8 GB. Inside each, one BLUE
  "scoring worker" (E7's one thread) holding two small lighter-BLUE torch-thread figures. At 2 vCPU the two torch
  threads sit on **one** physical core drawn as a single desk with two chairs ("vCPUs are hyperthreads"); at 4 vCPU
  each has its own desk. Above each, a 1,000 ms stopwatch and 20 YELLOW
  tokens passing through: at 2 vCPU the hand lands near 976 ms, and 4 tokens turn GREY "fallback: Bedrock's order";
  at 4 vCPU the hand stops at 559 ms, 0 fallbacks. Below, the price tags $3.3–3.8/day vs $5.6–6.1/day.
  A side chip: the dress rehearsal (S07, a 4-core x86 cloud machine) showed `threads: 4`.
- **`CanaryTimeline` (S13).** A 12-minute track from the 01:26 model swap: "update sent" → new task registered →
  **5 % slice** of a traffic pie goes to the new task (a thin YELLOW stream beside a fat one) for 3 min → 3 more minutes
  of watching → old task drained → steady (10.6 min, MEASURED). The `RollbackAlarm` smoke detector hangs over the
  track with its rule printed ("> 1 % failing in 2 of 3 one-minute windows; every 5xx; 4xx only from 5/min"). A
  branch below, dated **11-12 00:25**: the detector turns RED; the 5 % stream is cut; traffic snaps back to the old
  task; label "rolled back automatically"; a second branch at 00:33 "retry completed". A PURPLE note: "why it fired
  is not recorded".
- **V-T · `RosettaStone` (S15–S16).** A stone tablet split in two columns. Left, GREY dashed: **Kubernetes (L22's
  cheese app on GKE)**; right, ORANGE/BLUE: **ECS Express (our retrieve)**. Rows engrave one at a time, each with a
  tiny icon pair: Pod ↔ Task · Deployment ↔ Service · manifest YAML ↔ task definition (`express-service.json`) ·
  Service `LoadBalancer` / Ingress ↔ ALB + target group · Node (a VM you see) ↔ — (Fargate hides it) · control plane
  (Google runs it, you pay a fee) ↔ ECS itself (AWS runs it, no cluster fee) · liveness/readiness probe ↔ `/health` ·
  HPA ↔ `scalingTarget` 1/1 · Secret ↔ Secrets Manager + execution role · `kubectl apply` ↔ `aws ecs
  create-express-gateway-service`. A final row underneath, both columns: "desired state, kept by a loop" (the
  `OrchestratorDesk` loop icon on both sides). S16 adds a second, smaller tablet: the L14 2×2 with **Cloud Run** and
  **ECS Express** in the same cell ("container × serverless"), App Runner in that cell too with a RED "closed to new
  customers" stamp, and a single difference line between Cloud Run and ECS Express: "scales to zero" ✓ vs ✗.
- **V-F reprise · `LadderTop` (S17).** E6's ladder as a column: process → container → VM → Docker Desktop's VM →
  **Fargate task: one container in its own tiny VM** (dashed ORANGE, PURPLE INFERRED). Beside it the microservice
  count as three stacked trays: "on AWS: 1" (retrieve) · "on the laptop by default: 2" (retrieve, web) · "in Compose: 9
  services from 8 images".

## Journey tracker (top strip)

Part 1, the image's journey, seven hops, current one lit: **folder → base image → deploy image → `linux/amd64` →
tag → ECR shelf → dress rehearsal**. Part 2, the service's life, seven hops: **JSON → building → task → steady →
canary → rollback → teardown**. S15–S17 switch the strip to a single GREY label "the road not taken" and then
"recap".

---

## Scene plan

Each scene: **SHOW** (what is on screen, precise enough for a Manim author), **SAY (intent)** (the narration's plain
meaning; the script writes the words), **TOY** (the real code / config / JSON / command, quoted, `path:line` at
`b75a300`), **TAG**, and approximate seconds (words ÷ 174 × 60, plus animation). Milestone stamps and "born on"
beats are part of SHOW. Every terminal panel is `illustration` unless a capture replaces it.

### Part 1 · From the laptop to a shelf

**S01 · One variable, eight services (~250 words, ≈ 95 s) — `s01_hook.py` · `OneString`.**
- SHOW: calendar ribbon at the top, cursor on **11-12, M3** stamp. Split screen. Left, GREY laptop: Compose network
  box with `web` (BLUE, voice agent LIBRARY inside) and `retrieve` (BLUE); a short PINK arrow labelled
  `http://retrieve:8080`. Right: the same `web` box on a laptop, a long PINK arrow leaving the laptop into an empty
  ORANGE dashed account outline, labelled `https://<SERVICE_URL>`. Between the panels, a YELLOW diff strip: the two
  changed lines of `docker-compose.cloud.yml:13-14` only (URL masked, key by name), never the file's header comment;
  a small GREY chip under `web`: "+ two lines in the voice client: send the key if set (`c2268a0`, E9)". Then the right
  panel fills in **two rows**. Row 1, "on the request's path": street sign (URL) → padlock (certificate) →
  receptionist (ALB) → fence (security group) → the task (dashed microVM). Row 2, "behind the scenes, before and
  around it": crate on a shelf (ECR) → orchestrator desk (ECS) → three hats → locker → diary → smoke detector. A GOLD
  meter in the corner rolls to "≈ $6 / day". The icons then group under eight ORANGE service names, "eight services",
  each with a one-line job: **ECR stores the box · ECS keeps it running · Fargate is the machine · Elastic Load
  Balancing answers the door · the certificate locks it (PURPLE: managed by Express) · IAM roles say who may do what ·
  Secrets Manager holds the key · CloudWatch keeps the diary and the alarm** — "none of them existed on the laptop".
  A one-line cast card: "ECR = shelf · ECS = desk · Fargate = taxi · Express = the builder". Then the riddle card (see
  "The hook").
- SAY (intent): the voice agent learned one new trick for M3 — sending a key, two lines — and was pointed at a new
  address: two variables, not new logic. Today's episode is
  everything that string hides, built in one evening in November under your Milestone 3 objective — and switched off
  on 11-26, because it billed every hour even when nobody called. By the end you'll know what each piece is, which ones
  cost money, and why we never touched Kubernetes.
- TOY: `docker-compose.yml:145` `CAREONEX_RETRIEVE_URL: http://retrieve:8080`; `docker-compose.cloud.yml:13`
  `CAREONEX_RETRIEVE_URL: ${CAREONEX_RETRIEVE_CLOUD_URL:-https://<SERVICE_URL>}` (masked) and `:14` the required key;
  `justfile:66-67` `ui-cloud`; `src/voice/careonex_voice/knowledge/retrieval.py:32-33` (the key header, `c2268a0`,
  11-12 03:33 UTC, tests `src/voice/tests/test_retrieve_client.py:22-32`). MEASURED: `docker compose config` resolves
  the two values (masked); `git log -S CAREONEX_RETRIEVE_API_KEY -- src/voice`.
- TAG: READ IN CODE; MEASURED (compose config, git log -S). Cost figure TEAM NOTES `deploy/retrieve/README.md:69-72`.
- Born-on chip: `docker-compose.cloud.yml` born 11-12 03:48 UTC (`49e96d7`), eight minutes before the last deploy
  finished.

**S02 · Two builds (~240 words, ≈ 100 s) — `s02_two_builds.py` · `ImageConveyor` (stations 1–2).**
- SHOW: V-H station 1. Bench A: `src/retrieve/Dockerfile` as a `code_panel()`, lines 8 and 11–15 highlighted (`ARG
  EXTRAS=""`; the two `uv sync` lines with the `--extra` loop). The word `cross-encoder` drops into `EXTRAS`; the
  `uv sync` slab swells (torch, sentence-transformers, transformers: three GREEN labels from `pyproject.toml:17-21`).
  A small note: "CPU-only torch on Linux: no 2 GB of CUDA" (`pyproject.toml:33-41`). Out comes the tall crate
  `careonex/retrieve:cross-encoder`. Bench B: `deploy/retrieve/Dockerfile`, all six lines; line 3 `FROM
  careonex/retrieve:cross-encoder` draws a hook to crate A; line 4 `COPY --chown=app:app . /models/reranker` — a
  spotlight cone narrows from the repo onto **only the model folder** ("the build context is the model folder, so `.`
  means *that* folder"); lines 5–6 two sticky notes turn the reranker on. One thin GREEN slab lands on top of the
  crate. Born-on chip: `dd459dd`, 11-11 19:37 UTC, "Claude" lane, "under objective 2 (owner: Conny)".
- SAY (intent): the deploy image is two builds stacked. First the usual retrieve recipe from E6, with the extra
  libraries that can run a cross-encoder — that's the heavy part. Then a three-line recipe that starts *from* that
  image and adds one folder: Marco's fine-tuned model. The trick is the build context: we point Docker at the model
  folder itself, so "copy everything here" means "copy the model".
- TOY: `src/retrieve/Dockerfile:5-8, 11-15`; `src/retrieve/pyproject.toml:17-21, 33-41`; `deploy/retrieve/Dockerfile:1-6`;
  commands `deploy/retrieve/README.md:94-97`; "about 2.1 GB in all", "the 88 MB model folder" `:99-101`.
- TAG: READ IN CODE; sizes TEAM NOTES. Course version: AC215 L2, 18:47.

**S03 · Bake it in, and keep the secrets out (~200 words, ≈ 85 s + 3 s quick check) — `s03_bake.py` · `BakeOrMount`.**
- SHOW: `BakeOrMount`. Left box: `docker-compose.cross-encoder.yml:21-22` — the read-only mount of a host folder
  (Conny's own file, born `d7ce161`, 11-11 12:36 ET, `#9FB4FF` lane). Right box: "no laptop folder to mount" → bake.
  The team's four-row table builds (`2-deployment-ecs-express.md:95-102`), "one tag then says exactly what is
  running" lights. Then a sticky note on the base image: `HF_HUB_OFFLINE=1` with a RED-crossed cloud "never download a
  model at run time" (`src/retrieve/Dockerfile:18-19`), and the loader's rule: a folder without
  `careonex_reranker.json` is refused (`cross_encoder_reranker.py:112-124`). Last beat, 6 seconds: a GREY x86 cloud
  machine behind a proxy gate, a certificate handed through a slot (`--secret`) and taken back — "the build ran on an
  x86 cloud machine behind a TLS-intercepting proxy (INFERRED from `deploy/retrieve/README.md:111, 115-117`, which
  names Claude Code's cloud machines as such a sandbox): that one fact explains both the X86_64 socket (S04) and why a
  certificate had to be lent as a secret". The `ARG HTTPS_PROXY` vs `--secret` detail and the `docker history … grep
  -c` check move to the exercises (exercise 4's note).
- SAY (intent): on your laptop you *mounted* the model — a folder lent to the container. In the cloud there is no
  laptop, so the model has to travel inside the box. That's a feature: the tag on the box now names both the code and
  the model, so "what is running?" has one answer. Two guard rails come with it: the container may never fetch a model
  from the internet, and it refuses a model whose training run can't be traced. And one fact about where this box was
  built: on an x86 cloud machine behind a proxy, which explains the next scene.
- Quick check q1 (3 s): *"Where would a model downloaded at start-up come from, and what would the task role then need?"*
  — "S3, and read permission on the model path; plus a download on every start."
- TOY: `docker-compose.cross-encoder.yml:8-9, 21-22`; `docs/milestone3/team-tasks/2-deployment-ecs-express.md:74-75,
  93-102`; `deploy/retrieve/README.md:22-24`; `src/retrieve/Dockerfile:18-19`;
  `src/retrieve/careonex_retrieve/cross_encoder_reranker.py:112-124, 145-146` (`local_files_only=True`);
  `deploy/retrieve/README.md:115-130`.
- TAG: READ IN CODE; TEAM NOTES (the table, the proxy procedure).

**S04 · Plugs and sockets: amd64 (~300 words, ≈ 120 s + 8 s ponder) — `s04_arch.py` · `SocketCheck` + V-H stations 2 & 6.**
- SHOW: `SocketCheck`. First the command `docker image inspect ac215-retrieve:local-marco1 --format
  '{{.Os}}/{{.Architecture}}'` → `linux/amd64` (expected output, tagged `expected`). The JSON line `"cpuArchitecture":
  "X86_64"` (`express-service.json:29`) lights as the socket. Then the Apple-silicon crate `linux/arm64` rides the
  conveyor to station 6 → spark, `exec format error`, three blinks (PURPLE: "a new one starts and fails the same way;
  on a first create it keeps trying, INFERRED; on an update the deploy is rolled back, S13"). A chip: "that rented
  machine has a name, a Fargate task, in S08/S11". **Ponder P1** timer. Answer: the two exits (buildx emulated, slow; or `ARM64`, ~20 % cheaper but
  needs an arm64 image). Then the "plan vs commit" card: the M3 task file's "On a Mac it prints `linux/arm64` … Use
  ARM64" beside the commit's `X86_64` and the runbook's reason, "built on an x86 machine (like the cloud machine this
  image was built on)". Close with the L2 course-version tag.
- SAY (intent): an image isn't just files; its programs are machine code for one family of CPU. Intel/AMD chips speak
  x86-64 ("amd64"); Apple's M-series and AWS's Graviton speak ARM ("arm64"). One line in our order, `cpuArchitecture`,
  says which kind of machine AWS should rent for it. If the plug doesn't fit the socket, the first instruction is
  gibberish and Linux says "exec format error"; AWS starts another, and it fails the same way. You can make a Mac build for the other family, but it
  emulates every instruction, so it's slow. The plan you were given said "build on your Mac, ask for ARM". What
  shipped was built on an x86 cloud machine, so the request says X86_64. Both are right for their machine.
- TOY: `deploy/retrieve/README.md:103-113` (the inspect command; `X86_64`; `ARM64`; buildx "slow on a Mac because it
  is emulated"), `:76-77` ("Arm (Graviton) tasks are about 20% cheaper, but need an arm64 image"), `:436`
  (troubleshooting row); `deploy/retrieve/express-service.json:29`; `docs/milestone3/team-tasks/2-deployment-ecs-express.md:41,
  128-139`.
- TAG: READ IN CODE; TEAM NOTES (`:436`: "Task stops with `exec format error`"); the retry/rollback behaviour
  INFERRED (PURPLE); the instruction bytes `illustrative`. Course version: AC215 L2, 22:46.

**S05 · A warehouse shelf: ECR (~300 words, ≈ 125 s + 3 s quick check) — `s05_shelf.py` · `ImageConveyor` (stations 3–4).**
- SHOW: the four shelf words as a zoom: the ORANGE warehouse **ECR** labelled "registry:
  `<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com`" → one shelf "repository: `ac215-retrieve`" → a crate with a
  YELLOW sticky note "tag: `ac215-rr-marco1-20261112-000941-0d0ce6f`" → a WHITE fingerprint card "digest: `sha256:9f3c…`"
  (illustrative). The tag decodes itself in two colours: `ac215-rr-marco1-20261112-000941` (TEAL underline, Marco's
  SageMaker run, "the model") · `0d0ce6f` (GREY underline, "the code commit"). Then the runbook's five commands type
  out in a terminal, one per beat: `create-repository … scanOnPush=true` (a small scanner light sweeps the shelf),
  `get-login-password | docker login` (a 12-hour visitor pass handed to Docker, PURPLE INFERRED for the 12 h),
  `TAG=…$(git rev-parse --short HEAD)`, `docker tag`, `docker push`. Finally, the shelf's history fills left to right
  with **five crates** (the first two TEAL-labelled "laptop model", the last three "SageMaker model"), each with its
  tag and the time it went live: `local-marco1-dd459dd` (11-11 23:04) ·
  `local-marco1-4e01387` (rolled back 00:25, retried 00:33) · `ac215-rr-…-4e01387` (01:36, the SageMaker model) ·
  `…-7ba0d70` (03:18, metrics) · `…-0d0ce6f` (03:56, the key; the last one). A PINK "rollback = point at the previous
  sticky note" arrow. Privacy card: "`$ACCT` and `$REGISTRY` hold the account id: use them in commands, never paste
  their values." Policy card: our badge may do `ecr:*` only on `repository/ac215-*` (callback to E5).
- SAY (intent): ECR is a warehouse for images inside our account. The repository is one shelf, named like everything
  of ours, `ac215-`. The tag is a sticky note you choose — ours always says which model and which code commit are in
  the box, so a rollback is "use the previous sticky note". The digest is the box's fingerprint, computed from its
  contents; it never lies and never moves. Docker logs in with a short-lived password the AWS CLI fetches for you; the
  shelf scans every new box for known vulnerabilities. Five boxes went onto this shelf in one night.
- Quick check q2 (3 s): *"You push a new box with the same tag. What happens to the old box?"* — "The sticky note moves
  to the new one; the old box stays, reachable only by its digest" (INFERRED: ECR repositories are tag-mutable by
  default; A6-b settles ours).
- TOY: `deploy/retrieve/README.md:14` (the five tags), `:84-89` (`$ACCT`, `$REGISTRY`, "never paste their values"),
  `:167-176` (the five commands, scanOnPush, "write it down: the rollback needs it"), `:290` (rollback = previous
  tag); `express-service.json:8` (the image placeholder); `ac215-permission-set.json` Sids `CourseECR` (`:231-235`) and
  `EcrAccountLevel` (`:237-243`), **shown only as the Sid, action and `repository/ac215-*` suffix, the ARN prefix
  masked**; `TEAM_SETUP.md:290-300`. Times: `deploy/retrieve/README.md:13, 221, 335, 354, 371, 388`.
- TAG: READ IN CODE; TEAM NOTES. Course version: AC215 L15, 22:35; L2, 20:42.

**S06 · Only the top slab travels; the size riddle (~250 words, ≈ 105 s + 8 s ponder) — `s06_layers.py` · `OnlyTheTopSlab`.**
- SHOW: `OnlyTheTopSlab`, three beats (see set pieces). Beat 1, the model-only swap: `Dockerfile.swap-model` (6 lines)
  as a panel; `ARG BASE` / `FROM ${BASE}` fed by the runbook line `BASE=$(docker image inspect … '{{index .RepoDigests
  0}}')` — "pinned by **digest**, not tag: the exact box that is live". **Ponder P2** timer before the push animates.
  Answer: the per-slab "already exists" checklist; one big new layer (the 88 MB model) plus a tiny deletion layer
  travel (INFERRED until L-E8b). This is also the moment the box changes model: Marco's laptop model out, E7's
  SageMaker model in. Beat 2: the deletion sheet (PURPLE). Beat 3: the riddle, only the hook's three numbers: **88 MB**
  = the one new big layer, **547 MB** = vacuum-packed on the shelf, **≈ 2 GB** = unpacked on disk (PURPLE until A6).
  The 226 MB / 1.42 GB figures (arm64, on a Mac, `src/retrieve/README.md:102-104`) go to the errata strip and
  exercise 4. Born-on chip:
  `Dockerfile.swap-model` born `253bd9d`, 11-12 01:40 UTC, four minutes after the swap it records.
- SAY (intent): images travel as layers, and each layer has its own fingerprint. When you push, Docker first asks the
  shelf, layer by layer, "do you already have this one?" On the night of the model swap, the shelf already had every
  layer but the model — so the upload was the model, 88 MB, plus a tiny "delete the old one" note, not two gigabytes.
  And the riddle: the shelf stores layers *compressed*, like vacuum-packed clothes; the build machine counts them
  *unpacked*. Same box, two ways of weighing it.
- TOY: `deploy/retrieve/Dockerfile.swap-model:1-6`; `deploy/retrieve/README.md:305-324` (the swap commands; "ECR already
  holds the code layers, so the push uploads only the model (about 88 MB)"); `:317` (digest); sizes
  `deploy/retrieve/README.md:75, 99-101` (226 MB / 1.42 GB arm64: `src/retrieve/README.md:102-104`, errata only).
- TAG: READ IN CODE; TEAM NOTES; the compressed/unpacked explanation and the deletion-sheet beat INFERRED (AWS documents
  that `DescribeImages` sizes are compressed; Docker layer semantics), settled by A6 and exercise 4.

**S07 · Run it the way ECS will (~230 words, ≈ 95 s + 3 s quick check) — `s07_rehearsal.py` · `DressRehearsal`.**
- SHOW: a GREY laptop runs the deploy crate with the runbook's `docker run` line; a PINK tunnel `~/.aws →
  /home/app/.aws` (callback to E5's `MountTunnel`) with a WHITE hat-shaped hole labelled "on ECS: the task role
  instead". Two terminal panels: `curl -s localhost:8080/health | python3 -m json.tool` → a JSON panel with
  `"ok": true` in GREY and **`"reranker": {"loaded": true, "run_name": "local-marco1-20261111-001921", "threads": 4,
  …}`** in bright WHITE; then the `/retrieve` line with the MLTSS query → `used 418 ms rerank, 891 ms search` (the
  team's 2026-11-11 numbers, tag `recorded`). Then the twist beat: a second run where the model folder is broken —
  `/health` still answers **200** and `"ok": true`, but `"loaded": false, "error": "…"` in RED; the log line
  `cross-encoder reranker NOT loaded (…); lookups keep Bedrock's order`. A stamp: "200 ≠ working. Read the body."
  Side card with the measurements: ready ≈ 7 s, model load 4.7 s (`load_ms=4732`), 4 threads; footnote "recorded on a
  4-core x86 cloud machine, run the way a laptop would" (`deploy/retrieve/README.md:154`).
- SAY (intent): before renting anything, rehearse on your own machine exactly as ECS will run it: same image, same
  port, same environment. The only thing ECS gives that your laptop can't is the task role, so you lend the container
  your SSO login instead. Then check `/health` — and *read it*. A broken model doesn't crash the server; lookups just
  fall back to Bedrock's order, and the status code stays a cheerful 200. What matters is `"loaded": true`.
- Quick check q3 (3 s): *"Why doesn't a failed model load stop the server?"* — "So lookups keep answering, in Bedrock's
  order, instead of the whole service going dark."
- TOY: `deploy/retrieve/README.md:132-163` (the run line, the two curls, "Check `/health`, not only the HTTP status",
  the result table, threads); `src/retrieve/careonex_retrieve/app.py:47-49` (load before the first request), `:91-99`
  (the `/health` body), `:97` ("ok stays true without the model"); `cross_encoder_reranker.py:81-84` (health fields),
  `:195` (the NOT loaded log line).
- TAG: READ IN CODE; TEAM NOTES (the numbers, `recorded`).

**S08 · What an orchestrator promises (~260 words, ≈ 110 s + 3 s quick check) — `s08_orchestrator.py` · `OrchestratorDesk`.**
- SHOW: the L22 cold-open question as a card, GREY course-version tag: *"Who restarts it at 2 a.m.?"* Then
  `OrchestratorDesk`: the cluster `default` as an empty dashed area ("created 11-11, empty, free"); the desk's two
  cards (task definition, service); the observe–compare–act loop, three runs (steady, crash, new version). The
  service card shows `scalingTarget: {"minTaskCount": 1, "maxTaskCount": 1}` from the JSON, with the crossed-out
  ghost "default max 20". After the third run (new version), **quick check q3b** (3 s, demoted from a timed ponder to
  keep the season's 3–5 limit): *"Scaling is pinned at max 1, yet during every deploy two tasks run for about ten
  minutes. How?"* Answer: the deploy's temporary extra task is not the scaling target; it bills too. Final frame of Part 1: the crate on the shelf, the desk with
  a blank service card, and the dashed empty building — *"Who keeps that promise, and on what machine?"*
- SAY (intent): a container on your laptop dies when you close the lid, and nobody brings it back. An orchestrator is
  a program whose only job is to compare what you *asked for* with what *is*, and fix the difference, forever. In ECS
  words: a **task definition** is the form describing one copy; a **task** is one running copy; a **service** is the
  standing order "keep this many running, and roll in new versions without a gap"; a **cluster** is just the named
  area they live in — ours is called `default`, and it's free and was empty. Our standing order said: exactly one —
  as the steady count; for a few minutes during a deploy there are two (S13 shows what Express really does).
- TOY: `deploy/retrieve/express-service.json:30-33`; `deploy/retrieve/README.md:45` ("The default maximum is 20, and
  each task bills"), `:49` (`cluster` → `default`), `:289` ("ECS starts the new task, waits until `/health` passes,
  then stops the old one"), `:295-300` (both tasks ran 23:24:42 → 23:32:05); `docs/milestone3/iam/as-built/README.md:44` (cluster `default` created, empty, no cost);
  `TEAM_SETUP.md:716-718` (names; the suffix on the service ARN).
- TAG: READ IN CODE; TEAM NOTES. Course version: AC215 L22, 00:00 and 10:49.

### Part 2 · One call builds a building

**S09 · One JSON file builds a building (~280 words, ≈ 120 s + 3 s quick check) — `s09_json.py` · `ExpressBuilds` (keys).**
- SHOW: Part 2 title card; ribbon on 11-11 23:04. First, a 20-second **three-layer card**: **Express Mode** (one call
  that also builds the receptionist, address, alarm and diary) → **ECS** (the orchestrator: task definition, service,
  the keep-1-running loop) → **Fargate** (the rented machine the task runs on). Beside it, a GREY "classic ECS by hand"
  checklist — register a task definition, create the load balancer, a listener, a target group, security groups, the
  service, autoscaling — that collapses into the single `create-express-gateway-service` line (the by-hand list is
  INFERRED general knowledge; ours never ran it). Then a deployment-vs-image beat: "the 23:23 resize shipped no new box,
  only a new order (same crate, bigger socket): a deployment is a new order, not necessarily a new image" — five
  images, six deployments. The whole `express-service.json` (34 lines) in a `code_panel()`,
  then `ExpressBuilds`: each key lights and throws its arrow (see set pieces). The three ARN lines show only
  `arn:aws:iam::<TEAM_ACCOUNT_ID>:role/` + the role name; the role names get WHITE hats with one-line jobs and a chip
  "see E9". `"cpu": "4096"` gets a footnote "strings: CPU units (1024 = 1 vCPU, one hyperthread) and MiB". A small born-on diff
  beside `cpu`/`memory`: `- "2048" / "4096"` (dd459dd, 19:37) `+ "4096" / "8192"` (c38c449, 23:35). The command that
  sends it: the runbook's `sed … > "$REQ"` then `aws ecs create-express-gateway-service --cli-input-json
  "file://$REQ"`, with a YELLOW note "the committed file keeps the placeholders; `sed` fills a temporary copy".
- SAY (intent): this file is the whole order. Name; three hats — one for the builder, one for the stage hand who sets up
  each start, one for our own code; where the receptionist should knock (`/health`); which box from the shelf; which
  door it listens on; two settings — the region, and "print one metric line per lookup"; one secret, by reference
  only; the size of the rented machine; the CPU family; and "exactly one copy". Notice what *isn't* there: no machine,
  no network, no load balancer. Those are the things Express builds for you.
- Quick check q4 (3 s): *"Where in this file is the word 'Fargate'?"* — "Nowhere. Express always runs on Fargate; you
  only say CPU, memory and architecture."
- TOY: `deploy/retrieve/express-service.json:1-34`; field reasons `deploy/retrieve/README.md:31-45`; the create step
  `:182-191`; the resize "with the same image" `:292`; MEASURED cpu/memory history (`git show dd459dd:…`, `c38c449:…`).
- TAG: READ IN CODE; TEAM NOTES; MEASURED (the diff).

**S10 · What it built, why a receptionist, and a five-minute birth (~220 words, ≈ 100 s) — `s10_birth.py` · `ExpressBuilds` (ring) + `BirthTimeline`.**
- SHOW: the ring finishes: ALB, target group, security groups, URL, autoscaling, log group, `RollbackAlarm` — each
  ORANGE, each with a "built by the infrastructure hat" tag. Only two dashed GREY "left out on purpose" boxes appear:
  `cluster` → "`default`" and `networkConfiguration` → "the account's ready-made private network (E9 walks through
  it)"; the other four left-out keys go to exercise 1. A callout on the security groups and the ALB: "you can *look*
  at these; only Express may change them" (callback to E5's doors). **Why a receptionist for one copy:** the task box
  restarts and its PINK IP label changes (`10.x.x.7` → `10.x.x.42`, illustrative) while the street sign stays put;
  caption "the receptionist is the address that doesn't move; it also decides who is healthy (S07's `/health`), splits
  the 5 % in S13, and holds the padlock (E9)" (INFERRED: general ALB behaviour; our task IP is not recorded). Then
  `BirthTimeline`, 23:04:41 → 23:09:43 + the thin 30 s 503 stripe with its "see E9" chip → GREEN 200 with
  `"threads": 2`. Count-up: **302 s** (MEASURED). The calendar lane "Claude" gets a dot at 23:19 ("record the
  first deployment", `02acec1`).
- SAY (intent): one call, and in about five minutes AWS built a load balancer with a public HTTPS address, the
  firewall rules around it, a rule for how many copies to run, a diary for everything the container prints, and an
  alarm it would use to undo bad deploys. We left the network and the cluster out on purpose, so it used the
  account's ready-made ones. Why a receptionist for a single copy? Because the copy's own address changes every time it
  restarts or redeploys; the receptionist is the address that stays, and it only sends visitors to a copy whose
  `/health` answers. (For thirty seconds after "steady" it answered with its own error page; E9 explains.)
- TOY: `docs/milestone3/iam/as-built/README.md:40` (what the infrastructure role builds), `:44-47` (cluster, default VPC; the
  subnet count stays off screen, E9); `TEAM_SETUP.md:711-714, 724-726`; `deploy/retrieve/README.md:47-55` (left out), `:18` (the
  log group's name), `:214-224` (timeline; the HTML 503), `:384` (`default/ac215-retrieve/RollbackAlarm`), `:437`
  (troubleshooting row).
- TAG: TEAM NOTES; MEASURED (302 s); the certificate, the segment labels of the timeline and the ALB's "why"
  INFERRED.

**S11 · A taxi, not a car: Fargate (~260 words, ≈ 110 s + 8 s ponder) — `s11_fargate.py` · `SizeStopwatch`.**
- SHOW: first, the word: a car you own (an EC2 instance glyph with your name on it, an oil can, a calendar of
  patches) vs a taxi (a dashed ORANGE cab: "say how big, ride, pay while it exists, never see the engine"). Then
  `SizeStopwatch` with the runbook's table built row by row (threads, median rerank, slowest, fallbacks, Bedrock
  median, whole request). **Ponder P4** once the 2 vCPU row is built, over a card "no lookup failed: all 20 returned
  passages" (INFERRED from the recorded medians and fallbacks; the runbook records only `rerank_status` and latency).
  Answer beat: 4 of 20 tokens turn GREY "fallback". Then the hyperthread close-up: one BLUE scoring worker holding two
  torch threads — "one worker scores one lookup at a time (E7); inside it torch splits the maths over one thread per
  physical core: 4 on the 4-core rehearsal machine (S07), 2 on Fargate at both sizes; at 2 vCPU they likely shared one physical
  core". Optional caption: "one worker, one task: two callers at once queue". The two untried alternatives as GREY dashed cards: "`CAREONEX_RERANKER_THREADS=4` (untested)"
  and "raise the deadline (every lookup would still wait ~1 s)".
- SAY (intent): Fargate is the "serverless" part — not because there's no server, but because it isn't yours. You say
  "four virtual CPUs and eight gigabytes", AWS finds room on some machine, and you pay while the task exists. Here,
  size is speed, and speed is money. At two vCPUs no lookup failed — all twenty came back with passages. But the
  reranker sat at its one-second deadline: one lookup in five quietly gave up and used Bedrock's order. Our one
  scoring worker splits its maths over one torch thread per physical core: four at the rehearsal, two on Fargate. A
  vCPU on Fargate is a hyperthread, half a physical core, so at two vCPUs those two torch threads were probably sharing
  one core. Doubling the size gave each its own: 559 milliseconds, no fallbacks.
- TOY: `deploy/retrieve/README.md:239-255` (deadline, the table at `:241-244`, the decision `:246-248`, hyperthreads
  `:250-253`); `express-service.json:27-28`; `src/retrieve/careonex_retrieve/cross_encoder_reranker.py:33`
  (`DEFAULT_TIMEOUT_MS = 1000`), `:9-10, 56-57` (one worker thread), `:143-144` (`torch.set_num_threads`);
  `deploy/retrieve/README.md:162` (4 threads on the laptop, 2 on Fargate); commit `c38c449` message.
- TAG: TEAM NOTES (measurements); READ IN CODE (deadline, JSON). "Two threads shared one core" is the team's "likely"
  (TEAM NOTES, keep the hedge).

**S12 · The meter that runs with nobody in the cab (~160 words, ≈ 70 s + 3 s quick check) — `s12_meter.py` · `CostMeters`.**
- SHOW: V-J, taxi meter only (coin slot and piggy bank dim, "see E10"). The per-hour rows from the runbook appear as
  meter inputs; the meter rolls to ≈ $6/day at 4 vCPU vs ≈ $3.5 at 2 (a ghost cab). The request counter beside the
  cab stays at 0 through a whole night. A "see E10" chip: "the 11-11 → 11-26 total, the $50/month plan figure and the
  list-price breakdown".
- SAY (intent): here's the part nobody shows you on day one. The service bills while it *exists*, not while it's
  used — metered by the second, like SageMaker, but SageMaker's job stops itself, and this only stops when deleted. Midnight, no callers, the meter still runs: about six dollars a day at four vCPUs. That's why the
  plan was always "deploy shortly before grading, delete right after".
- Quick check q5 (3 s): *"Which of these bills while nobody calls: Fargate, the load balancer, Bedrock, ECR?"* —
  "Fargate, the load balancer and its addresses per hour; ECR per month, in cents; Bedrock only per lookup."
- TOY: `deploy/retrieve/README.md:57-77`; `TEAM_SETUP.md:729-731` ("No budget covers Fargate or load balancers").
  (The $50/month sources, `docs/milestone3/team-tasks/README.md:190`, `docs/milestone4/team-tasks/README.md:306`,
  `3-one-command-mock-mode.md:966-968`, are E10's.)
- TAG: TEAM NOTES; MEASURED (per-day arithmetic, `checks/e8_facts.sh`).

**S13 · Canary and the rollback nobody pressed (~230 words, ≈ 100 s + 8 s ponder) — `s13_canary.py` · `CanaryTimeline`.**
- SHOW: opens with a card "S08 simplified; this is what Express really does". `CanaryTimeline` on the 01:26 model
  swap, then the redeploy recipe as two lines: "same JSON minus `serviceName`
  and `infrastructureRoleArn`, plus `serviceArn`" → `update-express-gateway-service`. A row of five duration bars:
  9.0 / 10.6 / 10.5 / 9.8 min (MEASURED), labelled resize, model swap, metrics, key, plus a GREY bar for the
  `4e01387` deploy (00:25 rollback, 00:33 retry) marked "duration not recorded". Then the 00:25 branch. **Ponder
  P5** when the smoke detector turns RED (timer frozen over the branch): *"Nobody pressed anything. Who undid the
  deploy, and why might a good image be undone?"* Answer: the canary's `RollbackAlarm`; malformed (422) or unknown-path
  (404) test calls during a deploy count as failures. A PURPLE card: "what tripped it on 11-12 is not recorded"; a GREY
  card: "the warning was written into the runbook the same night (`253bd9d`, 01:40)". Last beat: a GREY dashed box
  around tag → push → update → wait: "this box is what 'CD' means. In M3 a person ran it six times by hand from the
  runbook; in M5 a GitHub job would run it on merge, after CI gets AWS credentials (E11, E12)". (`ci.yml` has no push
  or deploy step, MEASURED.)
- SAY (intent): when you ship a new box, ECS doesn't swap it in all at once. It starts the new task next to the old
  one, sends it a small taste of traffic — five percent, for three minutes — and watches a smoke detector. If more than
  one percent of requests fail, it puts everything back the way it was. That happened to us, for real, at 00:25 on
  November 12th. Nobody pressed a button. Eight minutes later the same deploy went through. So the runbook's line "a
  bad image never takes traffic" is not quite right: a bad image that still passes `/health` does get its five
  percent, which is exactly why the alarm exists.
- TOY: `deploy/retrieve/README.md:269-290` (redeploy and rollback), `:326-335` (the swap timeline), `:381-390` (canary,
  the alarm rule, the 00:25 rollback and the 00:33 retry, the 422/404 warning) vs `:289-290` ("A bad image never takes
  traffic"); commit `4e01387` subject (MEASURED); `.github/workflows/ci.yml` (no push, MEASURED).
- TAG: TEAM NOTES; MEASURED (durations, commit subject); the cause INFERRED and labelled "not recorded".

**S14 · Teardown: what goes, what stays (~140 words, ≈ 65 s) — `s14_teardown.py` · `Teardown`.**
- SHOW: the ribbon jumps to **11-26**. One command types: `aws ecs delete-express-gateway-service --service-arn "$SVC"`.
  The building dissolves piece by piece, each getting the RED "deleted 11-26" stamp: task, ALB, URL, IPv4 coins,
  target group, security groups (INFERRED that Express removes what it built), and the taxi meter stops. What stays
  lit: the ECR shelf with five crates (piggy-bank coin), the secret's locker (coin, E9), the diary (30-day retention,
  TEAM NOTES `README.md:361`, `docs/milestone3/monitoring.md:22`; that it survived the teardown is PURPLE), Caroline's
  three alarms (PURPLE, E10). Then the laptop: `just ui-cloud` → "fails to connect" (RED); the README's own sentence
  about it. A last GREY card: "M5 recreates it from the runbook" with a PURPLE
  checklist chip "fix the stale bits first (S17 and E9)".
- SAY (intent): on November 26th, after Milestone 3 was graded, one command switched the meter off. The building came
  down; the shelf stayed, because boxes cost cents a month and Milestone 5 will need them. The compose file's header
  comment says how a teammate fetched the key; with the service deleted there is nothing to call, so don't (E9).
- TOY: `deploy/retrieve/README.md:419-430`; `docs/milestone4/design.md:245-250`; `docs/testing.md:166`;
  `README.md:186-189` ("from then on they fail to connect"); `docs/milestone4/team-tasks/3-one-command-mock-mode.md:964-984`
  (A7: decide, post in the chat, wait for a yes).
- TAG: TEAM NOTES; INFERRED (which resources survive); settled by A6, A7 (and A10/A11 in E9/E10).

**S15 · The Kubernetes we didn't use (~300 words, ≈ 125 s + 8 s ponder) — `s15_rosetta.py` · `RosettaStone`.**
- SHOW: L22's cheese-app cluster drawn small and GREY on the left (control plane box "run by Google", two worker
  nodes, Pods, a Deployment card, a Service, an NGINX Ingress), our ECS picture small on the right (desk, service card,
  one dashed microVM, ALB). Then V-T engraves row by row. Each row flashes both sides of the picture so the mapping is
  physical, not just a table. **Ponder P6** at the end: *"M5 wants web, retrieve and the voice agent all in the cloud, with
  deploy-on-merge. Name one thing that would make Kubernetes start to pay off, and one that still argues for ECS
  Express."* Answer card (examples): pays off — several services sharing one cluster's nodes, one manifest style for
  all, portability to GKE; still ECS — no control plane to run, patch and pay for (PURPLE: EKS's control-plane fee is
  about $0.10/h ≈ $2.40/day before a single node, AWS list price, not in the repo), no `eks:` permission, and the
  runbook already works. Closing line, folding in the old S16 cards: "one stateless service, no `eks:` in our badge
  (MEASURED 0), and a control plane we'd pay for: that's why not Kubernetes".
- SAY (intent): said once, first: "Kubernetes does not apply to our project; nothing in the repo uses it. Here is
  what stood in for it." Kubernetes is the open-source orchestrator: the same promise as ECS — keep what I declared running —
  with its own words and a lot more knobs. In L22 you watched Google run the brain and you ran the workers. Line them up
  and our project translates almost word for word: a Pod is a task, a Deployment is our service, the YAML manifest is
  our JSON, the Ingress is the load balancer Express built, a probe is our `/health`, the autoscaler is our pinned 1-to-1.
  The big difference is the bottom row: in Kubernetes you can see the nodes; with Fargate there are none to see.
- TOY: our column: `express-service.json:2, 6, 8, 9, 27-33`; `deploy/retrieve/README.md:36-45, 289`. The left
  column comes from the L22 video and brief (TEAM NOTES (video) `videos/ac215-l22-kubernetes-cloud/BRIEF.md:11, 41, 70,
  82, 285-286`). MEASURED: 0 Kubernetes/kubectl mentions in the repo.
- TAG: the mapping INFERRED (general knowledge; both columns are documented, the equivalence is our reading); course
  version AC215 L22, 03:05, 08:47, 21:57, 26:00.

**S16 · Roads not taken: App Runner, Cloud Run, IaC (~200 words, ≈ 85 s) — `s16_roads.py` · `RosettaStone` (2×2).**
- SHOW: season 1 E1 S06's card returns for two seconds: "SOW: GCP (Cloud Run, Vertex AI) · built: AWS". Then the L14
  2×2 (what you hand over: file / container × who runs the machine: you / the platform); Cloud Run and ECS Express land
  in the same cell. App Runner lands there too and gets the RED stamp "closed to new customers". The one difference
  line: "scale to zero: Cloud Run ✓ · ECS Express ✗ ($6/day idle)", and its payoff on our calendar: the 15 idle days
  between M3 grading and teardown drawn as a bar, "had it been Cloud Run: ≈ $0 for idle; ECS Express: ≈ $79–92 for
  the whole 11-11 → 11-26 run" (PURPLE INFERRED: grading-day traffic unknown, teardown hour unknown; E10 owns the
  total). The badge line "`ecs:*` on `default` and `ac215-*`, no `eks:`" stays as a small strip (MEASURED 0). A last GREY dashed card: L20's Pulumi —
  "infrastructure-as-code: the road not taken; we have one JSON file and the AWS CLI".
- SAY (intent): the course taught Cloud Run. The nearest AWS match, App Runner, no longer takes new customers, and AWS
  points people to ECS Express — so that's what we used. It behaves like Cloud Run in the way that matters (hand over
  an image, get an HTTPS address) and differs in the way that cost us: it never scales to zero. Those idle days would
  have been nearly free on Cloud Run.
- TOY: `docs/milestone3/iam/m3-request/README.md:18-20`; `TEAM_SETUP.md:711-714`; `docs/milestone4/design.md:290`;
  `README.md:239`; `docs/milestone3/iam/as-built/README.md:58, 64`; `ac215-permission-set.json` Sids `CourseEcs`
  (`:260-273`), `EcsAccountLevel` (`:275-281`) — **Sid and resource suffixes only, ARN prefixes masked**;
  `deploy/retrieve/README.md:59`.
- TAG: TEAM NOTES; MEASURED (no `eks:`); INFERRED (Cloud Run's scale-to-zero from L14; the EKS fee). Course version:
  AC215 L14, 01:17 and 28:53; L20, 13:30.

**S17 · How many microservices? and recap (~240 words, ≈ 110 s incl. the recap card) — `s17_recap.py` · `LadderTop`.**
- SHOW: `LadderTop`: E6's ladder gets its last rung, the Fargate microVM (PURPLE, with a footnote "AWS's open-source
  Firecracker microVM is what AWS has said runs Fargate tasks; not checked for ours"). Then the three trays: on AWS 1,
  on the laptop by default 2, in Compose 9 services from 8 images. A ring of ORANGE "services we call, not run" around
  the AWS tray (Bedrock KB, Nova Sonic, S3, S3 Vectors, ECR, Secrets Manager, CloudWatch, SageMaker). M4 stamp: the AWS
  tray empties ("deleted 11-26; M4 adds no AWS"). M5 stamp: a dashed outline "recreate". The errata strip scrolls once
  (see "Errata"). Then a 15-second **"If the TF asks"** card (M4 is due 12-01): *#7 Where is your cloud deployment?* "M3: one container
  (retrieve + reranker) on ECS Express / Fargate, 4 vCPU / 8 GB, ≈ $6/day; deleted 11-26 because M4's grader runs
  everything locally with `just demo`; M5 recreates it from the runbook." *#8 Why no Kubernetes?* "One stateless
  service, no EKS permissions; ECS gave us a desired count, rolling/canary deploys and a load balancer without a
  control plane to run." Then the "Test yourself" card; chips "see E9" (the request through the receptionist, the three
  hats, the locker), "see E10" (the diary and the alarm, the bill), "see E11" (CI builds, never pushes).
- SAY (intent): so — how many microservices did we run in the cloud? One. Retrieve, with the reranker inside it as a
  library. Everything else on AWS is a service we *call*. The voice agent and the web page never ran there. And since
  November 26th, nothing does. You now know the shelf, the standing order, the taxi and the building; next episode we
  send one real request through it.
- TOY: `deploy/retrieve/README.md:3-8` ("The model is not a separate service"); `docs/milestone4/design.md:206, 245-250`;
  the TF answers from SEASON2 "Ten likely TF questions" #7, #8;
  E6's service count (MEASURED there: `docker compose config --services` with profiles).
- TAG: TEAM NOTES; INFERRED (microVM / Firecracker). Course version: AC215 L1 (VMs), L2.

---

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 OneString | 250 | S09 ExpressBuilds (keys) | 280 |
| S02 Two builds | 240 | S10 Birth | 220 |
| S03 BakeOrMount | 200 | S11 SizeStopwatch | 260 |
| S04 SocketCheck | 300 | S12 CostMeters | 160 |
| S05 Shelf | 300 | S13 CanaryTimeline | 230 |
| S06 OnlyTheTopSlab | 250 | S14 Teardown | 140 |
| S07 DressRehearsal | 230 | S15 RosettaStone | 300 |
| S08 OrchestratorDesk | 260 | S16 Roads not taken | 200 |
| | | S17 LadderTop + recap | 240 |
| **Part 1** | **2,030** | **Part 2** | **2,030** |

Season-plan chapters → scenes: ch.1 (250) = S01; ch.2 (400) = S02 + S03 (440); ch.3 (300) = S04; ch.4 (500) = S05 + S06
(550); ch.5 (250) = S07 (230); ch.6 (300) = S08 (260); ch.7 (450) = S09 + S10 (500); ch.8 (400) = S11 + S12 (420);
ch.9 (350) = S13 + S14 (370); ch.10 (500) = S15 + S16; ch.11 (300) = S17 (240).

Total ≈ **4,060 words** ≈ 23.3 narration minutes at 174 wpm → ≈ 30–31 minutes final (five 8-second ponder timers, six
3-second quick checks, terminal typing, three set-piece builds). Part 1 ≈ 15.2 min, Part 2 ≈ 15.2 min. **If the
script runs long, trim in this order:** S03's 6-second proxy beat (keep only the X86_64 link), S05's policy card (keep the
`ac215-*` line), S10's "left out" defaults (keep `cluster` and `networkConfiguration`), S16's L20 card. **Never trim**
S06's only-the-top-slab push, S08's loop, S11's stopwatch or S15's Rosetta stone: they are the episode.

---

## Pause-and-ponder moments

Five timed ponders (8 s, YELLOW timer; the season's 3–5 limit) and six untimed quick checks (a card for ~3 s,
answered in the next sentence): a question about every 2–3 minutes (`AGENTS.md` gate 3). Deviation from SEASON2's E8
list (four ponders): five, because the episode is two near-independent halves; the old timed P3 is now quick check
q3b. Times are approximate final times within each part.

| # | scene (≈ time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| q1 | S03 (P1 ≈ 4:10) | quick | "If the model were downloaded at start-up instead: from where, and what would the task need?" | From S3; read permission on the model path, and a download on every start. |
| **P1** | S04 (P1 ≈ 6:00) | timed | "Your Mac builds the image and pushes it.\nThe task never starts: `exec format error`. Why?" | The image is `linux/arm64`; the task asked for an `X86_64` machine. Rebuild for amd64 (slow, emulated) or ask for `ARM64`. |
| q2 | S05 (P1 ≈ 8:20) | quick | "You push a new box under the same tag. What happens to the old box?" | The sticky note moves; the old box stays, reachable by its digest. |
| **P2** | S06 (P1 ≈ 9:40) | timed | "Swapping only the model uploads 88 MB, not 2 GB.\nWhy?" | The shelf already holds every lower layer; only the model's layer is new. |
| q3 | S07 (P1 ≈ 11:50) | quick | "Why doesn't a failed model load stop the server?" | Lookups keep answering in Bedrock's order; `/health` says `loaded: false`. |
| q3b | S08 (P1 ≈ 13:40) | quick | "Scaling is pinned at max 1, yet during every deploy two tasks run for about ten minutes. How?" | The deploy's temporary extra task is not the scaling target; it bills too. |
| q4 | S09 (P2 ≈ 1:40) | quick | "Where in `express-service.json` is the word 'Fargate'?" | Nowhere: Express always uses Fargate; you give CPU, memory and architecture. |
| **P4** | S11 (P2 ≈ 6:00) | timed | "At 2 vCPU no lookup failed.\nWhy did the team double the size?" | 4 of 20 lookups silently fell back to Bedrock's order at the 1-second deadline. |
| q5 | S12 (P2 ≈ 6:20) | quick | "Fargate, the load balancer, Bedrock, ECR: which bill with nobody calling?" | Fargate, the ALB and its IPv4 by the hour; ECR by the month (cents); Bedrock only per lookup. |
| **P5** | S13 (P2 ≈ 8:00) | timed | "Nobody pressed anything.\nWho undid the 00:25 deploy?" | The canary's `RollbackAlarm`; a 404/422 test call during a deploy can trip it. |
| **P6** | S15 (P2 ≈ 11:30) | timed | "M5 wants web, retrieve and the voice agent in the cloud, deploy-on-merge.\nOne thing that would make Kubernetes pay off — and one that still argues for ECS Express." | E.g. several services sharing nodes and one manifest style; vs no control plane to run, patch and pay for, no `eks:` permission, a runbook that works. |

## Recap: "Test yourself" (S17; answers in `exercises.md`)

1. Name the two builds of the deploy image and what the build context of the second one is. Why is the model baked
   in rather than mounted or downloaded?
2. Your Mac prints `linux/arm64`. List the two ways to make the M3 service start, and the cost of each.
3. Decode `<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/ac215-retrieve:ac215-rr-marco1-20261112-000941-0d0ce6f`
   into registry, repository and tag; what part of it would a digest replace, and why is a digest safer for `BASE`?
4. ~2.1 GB, 547 MB, 88 MB: say what each one weighs. (Bonus: why are 226 MB and 1.42 GB arm64 numbers?)
5. In ECS words, what are the cluster, the service, the task definition and the task of our M3 deployment?
6. Read three fields of `express-service.json` aloud and say what each built or chose. Name two keys we left out and
   what AWS used instead.
7. Why 4 vCPU and not 2? What did it cost per day, and why did it cost that with nobody calling?
8. Give four rows of the Kubernetes ↔ ECS Rosetta stone, and two reasons we never ran Kubernetes.
9. How many microservices ran on AWS in M3, and how many run there in M4?

---

## Exercises (for `exercises.md`; on her laptop, exact commands)

Run from the root of a clone of `milestone4`. **Exercises 1–6 need no AWS and are free** (some download public base
images: say how big). **Exercise 7 is read-only AWS and free.** None creates, changes or
deletes anything in AWS. **Before exercise 7:** `aws sso login --profile careonex-team && export
AWS_PROFILE=careonex-team AWS_DEFAULT_REGION=us-east-1`. **Never paste raw AWS output anywhere**: the commands below
already mask the account id. (Exercise 8 moved to E10.)

1. **Read the order (offline, free).**
   ```bash
   F=deploy/retrieve/express-service.json
   jq -r 'paths(scalars) | map(tostring) | join(".")' "$F"          # every field, one per line
   jq '{cpu, memory, cpuArchitecture, scalingTarget, health: .healthCheckPath, port: .primaryContainer.containerPort}' "$F"
   for k in cluster networkConfiguration awsLogsConfiguration taskDefinitionArn tags; do
     printf '%-22s %s\n' "$k" "$(jq "has(\"$k\")" "$F")"; done                   # all false: left out on purpose
   git log --format='%h %ad %s' --date=iso -- "$F"                                # its three changes (born, resized, secret added)
   git diff dd459dd c38c449 -- "$F"                                               # 2 vCPU → 4 vCPU
   ```
   The four left-out keys S10 skips (`awsLogsConfiguration`, `taskDefinitionArn`, `tags`, `command`) are here: say what
   AWS used instead of each (`deploy/retrieve/README.md:47-55`). Then: which line would you change to run on Graviton,
   and what else would have to change?
2. **The two addresses (offline, Docker only, starts nothing).**
   ```bash
   docker compose config | grep CAREONEX_RETRIEVE_URL | sort -u
   CAREONEX_RETRIEVE_API_KEY=dummy docker compose -f docker-compose.yml -f docker-compose.cloud.yml config \
     | grep CAREONEX_RETRIEVE_URL | sort -u | sed -E 's#https://[^ ]+#https://<SERVICE_URL>#'
   docker compose -f docker-compose.yml -f docker-compose.cloud.yml config 2>&1 | tail -1   # the :? guard
   ```
   Explain why the third command refuses, and why that is a good thing.
3. **Which socket is your laptop? (local, free.)**
   ```bash
   uname -m                                            # arm64 on Apple silicon, x86_64 on Intel/AMD
   docker version --format '{{.Server.Os}}/{{.Server.Arch}}'
   docker build -t careonex/retrieve:local src/retrieve                       # the light image (no torch)
   docker image inspect careonex/retrieve:local --format '{{.Os}}/{{.Architecture}}'
   time docker buildx build --platform linux/amd64 --load -t careonex/retrieve:amd64 src/retrieve   # on a Mac: emulated
   docker image inspect careonex/retrieve:amd64 --format '{{.Os}}/{{.Architecture}}'
   ```
   Downloads `python:3.12-slim` (~50 MB) and the light dependencies; the emulated build takes noticeably longer on
   Apple silicon. Which of the two images would start on `cpuArchitecture: X86_64`?
4. **Weigh one image two ways (local, free; settles the riddle's mechanism).**
   ```bash
   docker image ls careonex/retrieve:local                           # what Docker shows
   docker image inspect careonex/retrieve:local --format '{{.Size}}' # bytes, unpacked
   docker save careonex/retrieve:local | gzip -c | wc -c             # roughly what a registry stores
   docker history careonex/retrieve:local                            # the slabs, newest on top
   ```
   Optional, heavy (~1–2 GB download of CPU torch, 5–15 min): repeat with
   `docker build --build-arg EXTRAS=cross-encoder -t careonex/retrieve:cross-encoder src/retrieve` and compare with the
   team's 1.42 GB (arm64, Docker Desktop on an M4, `src/retrieve/README.md:102-104`) and "about 2.1 GB" (amd64 deploy
   image on an x86 machine). On a Mac, also build `--platform linux/amd64` and compare the two architectures; record
   which tool printed which number (open question 2). Note on proxies (from S03): if your build ever needs a proxy CA,
   pass it as `--secret`, never declare `ARG HTTPS_PROXY`, and check `docker history --no-trunc <image> | grep -c
   "$HTTPS_PROXY"` prints 0 (`deploy/retrieve/README.md:115-130`).
5. **Your own ECR on the laptop: watch only the top slab travel (local, free; ECR's stand-in is Docker's `registry`
   image).**
   ```bash
   docker run -d --rm -p 127.0.0.1:5000:5000 --name shelf registry:2
   docker tag careonex/retrieve:local localhost:5000/ac215-retrieve:v1
   docker push localhost:5000/ac215-retrieve:v1                       # every layer "Pushed"
   M=$(mktemp -d) && echo '{"run_name":"toy"}' > "$M/careonex_reranker.json" && head -c 30000000 /dev/urandom > "$M/weights.bin"
   BASE=$(docker image inspect localhost:5000/ac215-retrieve:v1 --format '{{index .RepoDigests 0}}')   # pinned by digest
   docker build -f deploy/retrieve/Dockerfile.swap-model --build-arg BASE="$BASE" -t localhost:5000/ac215-retrieve:v2 "$M"
   docker push localhost:5000/ac215-retrieve:v2                       # watch: "Layer already exists" … one big new layer (the model) plus a tiny deletion layer
   docker history localhost:5000/ac215-retrieve:v2 | head -4          # the rm layer and the new folder layer
   docker stop shelf && rm -rf "$M"                                   # clean up (the registry container removes itself)
   ```
   The fake 30 MB "model" is random bytes (it would not load; we never run it). Explain every "Layer already exists"
   line, and why `BASE` uses a digest.
6. **The dress rehearsal, and the 200 that lies (local, free, no AWS: mock mode).**
   ```bash
   docker run --rm -d -p 127.0.0.1:8080:8080 -e CAREONEX_MOCK=1 --name rehearsal careonex/retrieve:local
   sleep 3 && curl -s localhost:8080/health && echo
   curl -s localhost:8080/retrieve -H 'content-type: application/json' \
     -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}' | jq '.rerank_status, .passages[0].title'
   docker stop rehearsal
   ```
   Optional, needs the heavy image from exercise 4: run `careonex/retrieve:cross-encoder` with
   `-e CAREONEX_MOCK=1 -e CAREONEX_RETRIEVE_RERANK=cross_encoder -e CAREONEX_RERANKER_MODEL_DIR=/models/reranker
   -v "$M2:/models/reranker:ro"`, where `M2=$(mktemp -d) && echo '{"run_name":"toy"}' > "$M2/careonex_reranker.json"`
   (a folder with only the metadata file, no weights), and read `/health`: expected `"ok": true`
   with `"reranker": {"loaded": false, "error": …}` (READ IN CODE `app.py:47-49, 96-98`; the exact error text is
   whatever the loader prints). Why is that 200 not good news?
7. **What is left in the cloud? (AWS, read-only, free.)**
   ```bash
   aws ecs list-services --cluster default --query "length(serviceArns[?contains(@, 'ac215-retrieve')])"   # expect 0
   aws ecr describe-images --repository-name ac215-retrieve \
     --query 'sort_by(imageDetails,&imagePushedAt)[].[imageTags[0],imageSizeInBytes,imagePushedAt]' --output table \
     | sed -E 's/[0-9]{12}/<TEAM_ACCOUNT_ID>/g'
   ```
   Convert `imageSizeInBytes` to MB. Is it nearer 547 MB or 2 GB? How much does the whole shelf cost per month at
   $0.10/GB-month?
8. **Price the taxi: moved to E10** (the bill arithmetic is E10's home; season "taught once" rule). E8's own cost
   check is quick check q5.
9. **Rehearse the M5 recreate on paper (offline, free, runs nothing).** Conny has never run the AWS transition; this is
   the read-only rehearsal. Open `deploy/retrieve/README.md` and walk "Before you start" and steps 1–10 in order
   (`grep -n '^## ' deploy/retrieve/README.md` lists them). For each step write three things in a table:
   (a) **does it bill?** (expected: steps 1–2 no, laptop only; step 3 yes, ECR storage ≈ $0.05/month; step 4 yes,
   the taxi meter starts, "From here the service bills until step 10" (`:180`); step 6 yes, coins per Bedrock call;
   step 9 yes, Secrets Manager per secret per month; step 10 stops the taxi);
   (b) **which hat?** (every CLI line is Conny's SSO badge (E5); once step 4 runs, ECS itself wears the three roles named
   in `express-service.json:3-5`: infrastructure role to build the building, execution role to pull and inject, task
   role for the running code (E9));
   (c) **where would a fresh shell break?** Find it: `grep -n 'SECRET_ARN' deploy/retrieve/README.md`. Step 4's `sed`
   (`:184`) uses `${SECRET_ARN}`, which only steps 8 and 9 define (`:277`, `:397`): in a fresh terminal the
   placeholder is replaced by an empty string (READ IN CODE; E12 S10 errata 8). Write the one line you would run
   before step 4. This table is the M5 checklist; E12 S10 links here.

---

## Needs a live capture (Conny runs these; read-only; raw output to `references-private/`, only redacted copies committed, tag CAPTURED LIVE + date)

All optional: every scene works without them, using `illustration` panels and TEAM NOTES. All free.

| Task | Scene | Command (read-only, `AWS_PROFILE=careonex-team`, `AWS_DEFAULT_REGION=us-east-1`) | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **A6** | S05, S06, S14 | `aws ecr describe-images --repository-name ac215-retrieve --query 'sort_by(imageDetails,&imagePushedAt)[].[imageTags[0],imageSizeInBytes,imagePushedAt]' --output table` | every tag still on the shelf, its size in bytes and push time; replaces the PURPLE on "547 MB is compressed" and on "the shelf stayed" | the query selects no ARN or URI; still pipe through `sed -E 's/[0-9]{12}/<TEAM_ACCOUNT_ID>/g'`. Never add `registryId` or `imageDigest` to the query for the public copy (digests are harmless but not needed; keep `illustrative`) |
| **A6-b** | S05 | `aws ecr describe-repositories --repository-names ac215-retrieve --query 'repositories[0].{scanOnPush:imageScanningConfiguration.scanOnPush,mutability:imageTagMutability,created:createdAt}'` | `scanOnPush: true`, tag mutability (settles q2), creation date | no URI or ARN selected |
| **A6-c** | S05 | `aws ecr describe-image-scan-findings --repository-name ac215-retrieve --image-id imageTag=ac215-rr-marco1-20261112-000941-0d0ce6f --query 'imageScanFindings.findingSeverityCounts'` | the count of findings by severity (an optional "scan on push did something" beat) | nothing expected |
| **A7** | S14 | `aws ecs list-services --cluster default --query "length(serviceArns[?contains(@, 'ac215-retrieve')])"` | `0` (the service is gone) | prints a number only |
| **A7-b** | S09, S15 | `aws ecs list-task-definitions --family-prefix ac215 --query 'length(taskDefinitionArns)'`; if > 0, take the newest `family:revision` with `--sort DESC --max-items 1 --query 'taskDefinitionArns[0]' --output text \| sed -E 's#.*task-definition/##'`, then `aws ecs describe-task-definition --task-definition <family:rev> --query 'taskDefinition.{cpu:cpu,memory:memory,compat:requiresCompatibilities,net:networkMode,arch:runtimePlatform.cpuArchitecture,port:containerDefinitions[0].portMappings[0].containerPort,secretNames:containerDefinitions[0].secrets[].name,envNames:containerDefinitions[0].environment[].name,health:containerDefinitions[0].healthCheck}'` | a real task definition that Express wrote from our JSON: `FARGATE`, `awsvpc`, 4096/8192, `X86_64`, secret *names* only | never select `image`, `executionRoleArn`, `taskRoleArn`, `taskDefinitionArn` (all carry the account id). **If the prefix `ac215` returns 0, stop**: record "Express's family name is not `ac215-…`" (open question 3). **Never** run `list-task-definition-families` without a prefix (it prints production names) |
| **L-E8a** | S06 | exercise 4 (light image) on Conny's laptop | `docker image inspect --format '{{.Size}}'` vs `docker save \| gzip \| wc -c` for the light image | nothing private |
| **L-E8b** | S06 | exercise 5 (the local registry) | the `docker push` output of `v2` showing "Layer already exists" lines and one pushed layer | nothing private |
| **L-E8c** | S04 | exercise 3 on a Mac | `uname -m`, the two `inspect` outputs and the `time` of the emulated build | nothing private |

**Never for this episode:** `aws ecs describe-express-gateway-service` on anything (none exists; on a live service at
M5 its output carries the URL and ARNs), `elbv2 describe-load-balancers` without a name filter (prints production
names), `ecs list-clusters` (production's cluster name), `list-task-definition-families` without a prefix,
`get-secret-value`, any console screenshot.

---

## Glossary of new terms (one intuitive sentence each)

- **Base image / deploy image**: the general retrieve box with the reranker's libraries / the same box with one
  specific model folder poured in on top.
- **Build context**: the one folder Docker is allowed to copy from during a build; for our deploy image it is the
  model folder, so `COPY .` means "copy the model".
- **Baking (a model into an image)**: putting the model's files inside the image, so the image's tag names code and
  model at once.
- **`HF_HUB_OFFLINE=1`**: a switch that forbids the Hugging Face libraries from downloading anything while serving.
- **Build secret vs build argument**: a secret is lent to one step and taken back; an argument is written into the
  image's history for anyone to read.
- **CPU architecture**: the instruction "language" a chip speaks; programs are compiled for one of them.
- **amd64 / x86_64 / X86_64**: three spellings of the Intel/AMD family — Docker says `amd64`, Linux says `x86_64`, ECS
  says `X86_64`.
- **arm64 / ARM64 / Graviton**: the ARM family — Apple's M chips and AWS's own Graviton chips (about 20 % cheaper on
  Fargate).
- **`exec format error`**: Linux's message when asked to run machine code written for a different chip family.
- **Emulation (QEMU)**: a translator that runs another chip's instructions one by one, correctly but slowly.
- **`docker buildx build --platform`**: build an image for a chip family other than your own (emulated if needed).
- **Registry (ECR)**: a warehouse for images inside your AWS account; its address contains the account id.
- **Repository**: one shelf in the warehouse for one kind of box (`ac215-retrieve`).
- **Tag**: a sticky note with a human name on a box; you can move it to another box.
- **Digest**: a fingerprint computed from the box's contents (`sha256:…`); it can't be moved or forged.
- **`get-login-password`**: the AWS CLI fetching a short-lived password so Docker may push to and pull from ECR.
- **Scan on push**: ECR checks each new image against a list of known vulnerabilities.
- **Compressed vs unpacked size**: the same layers vacuum-packed for storage and transfer vs spread out on disk.
- **Orchestrator**: a program that keeps comparing what you asked to have running with what is running, and fixes the
  difference.
- **Desired state**: what you declared ("one copy of this image, healthy"), as opposed to the steps to get there.
- **ECS (Elastic Container Service)**: AWS's own orchestrator for containers.
- **Cluster**: the named area in ECS where services and tasks live; ours is `default`, free and otherwise empty.
- **Task definition**: the form describing one copy — image, port, CPU, memory, settings, secret names, roles.
- **Task**: one running copy made from a task definition.
- **Service (ECS)**: the standing order "keep N tasks of this definition running, behind this address, and roll in new
  versions safely".
- **Fargate**: AWS renting you CPU and memory for a task without giving you a machine to manage — a taxi, not a car.
  Metered per second while the task exists; only deleting the service stops it.
- **vCPU**: a virtual CPU; on Fargate one vCPU is one hyperthread, about half a physical core.
- **Hyperthread**: one of two "lanes" a physical core offers; two busy threads on one core share its engine.
- **microVM**: a tiny, fast-starting virtual machine; Fargate is described as giving each task its own (INFERRED).
- **ECS Express Mode**: one API call that creates the ECS service *and* the load balancer, address, scaling, alarm
  and log group around it.
- **Infrastructure role**: the hat Express wears to build the load balancer and its friends (E9 explains all three
  hats).
- **Application Load Balancer (ALB)**: the receptionist at the public address who forwards each visitor to a healthy
  worker; the address that doesn't move when the task's own IP does.
- **Target group**: the receptionist's list of workers (task IP and port 8080) and how to check their health.
- **Security group**: a list of who may knock on which door of a load balancer or task.
- **Health check path**: the page the receptionist knocks on (`/health`) to decide whether a worker gets visitors.
- **Scaling target**: the minimum and maximum number of tasks; ours is 1 and 1.
- **Log group**: the diary where everything a container prints is kept (ours, 30 days: TEAM NOTES `README.md:361`,
  `docs/milestone3/monitoring.md:22`).
- **`RollbackAlarm`**: the smoke detector Express watches during a deploy; if it goes off, the deploy is undone.
- **Canary deploy**: give a new version a small slice of traffic first (5 % for 3 minutes) and watch before switching.
- **Rollback**: go back to the previous version — for us, the previous tag.
- **Steady state**: ECS's word for "what is running now matches what was asked for".
- **Drain**: let a task finish its current requests before it is stopped.
- **Teardown**: deleting what bills; for us, one `delete-express-gateway-service` call on 11-26.
- **Kubernetes (K8s)**: the open-source orchestrator; same promise as ECS, with its own words and many more knobs.
- **Pod**: Kubernetes' smallest running unit, one or more containers together (≈ an ECS task).
- **Deployment (K8s)**: "keep N Pods of this spec and roll updates" (≈ an ECS service).
- **Manifest**: a YAML file declaring Kubernetes objects (≈ our `express-service.json`).
- **Ingress / Service type LoadBalancer**: Kubernetes' ways to put Pods behind an address (≈ the ALB and target group).
- **Node**: a machine that runs Pods; on Fargate you never see one.
- **Control plane**: Kubernetes' brain (API server, scheduler, etcd); in ECS, AWS runs the equivalent invisibly.
- **Probe (liveness/readiness)**: Kubernetes knocking on a container to see if it is alive and ready (≈ `/health`).
- **HPA (Horizontal Pod Autoscaler)**: Kubernetes adding Pods under load (≈ our scaling target, pinned at 1).
- **EKS / GKE**: Kubernetes run for you by AWS / Google (each still charges for the control plane).
- **Cloud Run**: Google's "give us a container, get a URL" service; it can scale to zero.
- **App Runner**: AWS's nearest Cloud Run match; closed to new customers, so we used ECS Express.
- **Scale to zero**: no copies running, and no bill, while nobody calls.
- **Infrastructure-as-code (IaC)**: writing the cloud you want in code (Pulumi, Terraform); we have one JSON file and
  CLI commands instead.

---

## Misconceptions to address

| Misconception | What is true (scene) |
| --- | --- |
| "Deploying means uploading my code to AWS." | You upload a sealed image; ECS runs a copy of it on rented compute; the code is never "on AWS" as files you edit (S01, S05). |
| "ECR runs the container." | ECR is only the shelf. ECS decides, Fargate provides the machine (S05, S08). |
| "ECS and Fargate are the same thing." | ECS is the orchestrator (the standing order); Fargate is the kind of machine it rents; Express wraps both and builds the receptionist (S09's three-layer card; S08, S11). |
| "Serverless means it costs nothing when idle." | ECS Express on Fargate bills while it exists: ≈ $6/day with zero calls. Cloud Run can scale to zero; this cannot (S12, S16). |
| "A 2 GB image means 2 GB on every push." | Layers already on the shelf are never sent again; the model swap sent 88 MB (S06). |
| "`RUN rm -rf` in a new layer makes the image smaller." | It hides the files; the old layer and its bytes stay (S06, INFERRED, exercise 5). |
| "A tag pins exactly one image." | A tag can be moved to another image; only a digest pins. That is why `BASE` uses a digest (S05, S06). |
| "If `/health` answers 200, the model works." | `ok` stays true without the model; read `reranker.loaded` (S07). |
| "My Mac's image runs anywhere Docker runs." | Only on the same CPU family, or slowly under emulation; Fargate needs the matching `cpuArchitecture` (S04). |
| "More vCPUs means more threads automatically." | torch started 2 threads at both sizes (inside the one scoring worker); the gain at 4 vCPU came from each thread getting its own core (S11). |
| "The voice agent didn't change for the cloud." | It learned to send the key header (`c2268a0`, two lines); the rest was two variables (S01; E9). |
| "One deployment = one new image." | The 23:23 resize shipped no new image; five images, six deployments (S09). |
| "Pinned at max 1 means never two tasks." | During a deploy a second task runs for minutes, and bills (S08, S13). |
| "Pinned at 1/1 means no restarts." | 1/1 caps the count; ECS still replaces a dead task (S08). |
| "Express built a load balancer, so we configured a load balancer." | Express built it under its own hat; teammates may only *describe* load balancers (S10; E5). |
| "ECS Express is Kubernetes underneath." | Nothing in our docs says so; ECS is AWS's own orchestrator. Same promise, different system (S15). |
| "We have lots of microservices in the cloud." | One container service, retrieve; the reranker is a library inside it; everything else on AWS is a managed service we call (S17). |
| "CI deployed it." | CI has no AWS credentials, builds eight images and pushes none; every M3 deploy was by hand from the runbook (S13's CD box; E11). |
| "Deleting the service deleted everything." | The shelf (ECR) stays by design; the secret, the log group and Caroline's alarms may remain (S14, INFERRED, A6/A7). |
| "Closing my laptop stops the cloud bill." | The service runs on AWS's machines; only deleting it stops the meter (S12, S14). |

---

## SOURCES (every on-screen fact)

All paths at `milestone4` @ `b75a300` unless stated. "(video)" = the Explainer_Videos repository. `checks/` = this
episode's offline script.

| On-screen fact | Source | Tag |
| --- | --- | --- |
| Local `CAREONEX_RETRIEVE_URL: http://retrieve:8080` | `docker-compose.yml:122` (voice-smoke), `:145` (web) | READ IN CODE |
| Cloud override sets the URL to the deployed host (masked) and requires the key | `docker-compose.cloud.yml:7-14` (values at `:9,13` never shown; header `:4-5` never shown) | READ IN CODE |
| Voice client sends `x-api-key` when `CAREONEX_RETRIEVE_API_KEY` is set; added `c2268a0` 11-12 03:33 UTC | `src/voice/careonex_voice/knowledge/retrieval.py:32-33`; `src/voice/tests/test_retrieve_client.py:22-32`; `git log -S CAREONEX_RETRIEVE_API_KEY -- src/voice` | READ IN CODE / MEASURED |
| Five images, six completed deployments, one automatic rollback; the resize reused `dd459dd` | `deploy/retrieve/README.md:216-221, 292, 295-300, 329-335, 349-354, 366-371, 388` | TEAM NOTES / MEASURED (count) |
| Two tasks ran during the resize (23:24:42 → 23:32:05) | `deploy/retrieve/README.md:295-300` | TEAM NOTES |
| One scoring worker thread; torch intra-op threads = physical cores (4 at the rehearsal, 2 on Fargate) | `cross_encoder_reranker.py:9-10, 56-57, 143-144`; `deploy/retrieve/README.md:162` | READ IN CODE / TEAM NOTES |
| Log group kept 30 days | `README.md:361`; `docs/milestone3/monitoring.md:22` | TEAM NOTES |
| Proxy sandbox = "Claude Code's cloud machines"; image built on an x86 cloud machine | `deploy/retrieve/README.md:111, 115-117` | TEAM NOTES (the link between them INFERRED) |
| ALB as the stable address, health gate and canary splitter | general ALB behaviour | INFERRED |
| Compose resolves the two values; refuses without the key | `docker compose config` with/without `-f docker-compose.cloud.yml`; `checks/e8_facts.sh` | MEASURED |
| `just ui-cloud`, `just smoke-cloud` | `justfile:65-71` | READ IN CODE |
| `docker-compose.cloud.yml` born 11-12 03:48 UTC | `git log --diff-filter=A` → `49e96d7` | MEASURED |
| "≈ $6 a day", the per-hour rows, $170–185 per 30 days | `deploy/retrieve/README.md:57-77` | TEAM NOTES |
| $5.64–6.12/day, $3.29–3.77/day; $79–92 for 11-11 → 11-26 | arithmetic on `:64-67`; `checks/e8_facts.sh` (teardown hour unknown → INFERRED total) | MEASURED / INFERRED |
| Fargate list prices $0.04048/vCPU-h, $0.004445/GB-h | AWS pricing (not in repo); matches the runbook's $0.099 and $0.197 | INFERRED |
| "about $50/month" (E10's scene; E8 chip only) | `docs/milestone3/team-tasks/README.md:190`; `docs/milestone4/team-tasks/README.md:306`; flagged at `docs/milestone4/team-tasks/3-one-command-mock-mode.md:966-968` | TEAM NOTES |
| "$3 to $4 a day at 2 vCPU"; "No budget covers Fargate or load balancers" | `TEAM_SETUP.md:729-731` | TEAM NOTES |
| TF answers #7, #8 | `SEASON2.md` "Ten likely TF questions" | (season plan) |
| `EXTRAS` arg and the two `uv sync` lines | `src/retrieve/Dockerfile:5-8, 11-15` | READ IN CODE |
| cross-encoder extra = sentence-transformers, transformers, torch 2.14.0; CPU wheels on Linux | `src/retrieve/pyproject.toml:17-21, 33-41` | READ IN CODE |
| Non-root `app` uid 1000; `PORT=8080`; `HF_HUB_OFFLINE=1`; `ENTRYPOINT`/`CMD` | `src/retrieve/Dockerfile:16-22` | READ IN CODE |
| The deploy Dockerfile (3 instructions, build context = model folder) | `deploy/retrieve/Dockerfile:1-6` | READ IN CODE |
| The two build commands; "about 2.1 GB in all"; the 88 MB model folder | `deploy/retrieve/README.md:94-101` | TEAM NOTES |
| Deploy files born 11-11 19:37 UTC in `dd459dd`; 8 commits on `deploy/retrieve`, all "Claude"; `express-service.json` has 3 commits (`dd459dd`, `c38c449`, `0d0ce6f`) | `git log -- deploy/retrieve`; `checks/e8_facts.sh` | MEASURED |
| Owner of objective 2: Conny | `docs/milestone3/team-tasks/README.md:20`; `docs/milestone3/team-tasks/2-deployment-ecs-express.md:3`; `README.md:239`; `docs/milestone4/team-tasks/README.md:86` | TEAM NOTES |
| Local mount file committed by Conny, co-authored with Claude, `d7ce161`; "never baked into the image" | `docker-compose.cross-encoder.yml:1-22`; `git log --diff-filter=A` | READ IN CODE / MEASURED |
| "A cloud service has no laptop folder to mount"; the bake/download table; "one tag then says exactly what is running" | `docs/milestone3/team-tasks/2-deployment-ecs-express.md:74-75, 93-102` | TEAM NOTES |
| "One image tag pins both the code and the model" | `deploy/retrieve/README.md:22-24` | TEAM NOTES |
| Folder without `careonex_reranker.json` refused; `local_files_only=True` | `src/retrieve/careonex_retrieve/cross_encoder_reranker.py:112-124, 145-146` | READ IN CODE |
| Build secret, no `ARG HTTPS_PROXY`, `docker history … grep -c` must print 0 | `deploy/retrieve/README.md:115-130` | TEAM NOTES |
| `docker image inspect … {{.Os}}/{{.Architecture}}`; `X86_64` vs `ARM64`; buildx emulated; `exec format error` | `deploy/retrieve/README.md:103-113, 436` | TEAM NOTES |
| `"cpuArchitecture": "X86_64"` | `deploy/retrieve/express-service.json:29` | READ IN CODE |
| "Arm (Graviton) tasks are about 20% cheaper" | `deploy/retrieve/README.md:76-77` | TEAM NOTES |
| Plan said "Use ARM64" | `docs/milestone3/team-tasks/2-deployment-ecs-express.md:41, 128-139` | TEAM NOTES |
| Registry/repository/tag commands; `scanOnPush`; "write it down: the rollback needs it" | `deploy/retrieve/README.md:165-176` | TEAM NOTES |
| `$ACCT`/`$REGISTRY` "never paste their values" | `deploy/retrieve/README.md:84-89` | TEAM NOTES |
| The five tags and the live one | `deploy/retrieve/README.md:14` | TEAM NOTES |
| Tag commits: `4e01387` = "retrieve: answer GET / …" (11-12 00:03); `7ba0d70` = merge of `m3/pipeline` (Marco); `0d0ce6f` = "pass the API key secret" | `git show -s`; `checks/e8_facts.sh` | MEASURED |
| `ecr:*` only on `repository/ac215-*`; `GetAuthorizationToken`, `DescribeRepositories` account-wide | `docs/milestone3/iam/as-built/ac215-permission-set.json:231-243` (ARN prefixes masked); `TEAM_SETUP.md:290-300` | READ IN CODE / TEAM NOTES |
| ECR login password valid 12 h | AWS documentation (not in repo) | INFERRED |
| Tags mutable by default | AWS default (not in repo); A6-b | INFERRED |
| `Dockerfile.swap-model` (ARG BASE, FROM, rm, COPY); born `253bd9d` 11-12 01:40 | `deploy/retrieve/Dockerfile.swap-model:1-6`; `git log --diff-filter=A` | READ IN CODE / MEASURED |
| `BASE` pinned by digest; swap pushes only ~88 MB | `deploy/retrieve/README.md:305-324` (`:317`, `:323-324`) | TEAM NOTES |
| 226 MB and 1.42 GB, measured on Docker Desktop (arm64), Apple M4 | `src/retrieve/README.md:102-104, 133`; `d7ce161` message; repeated `docs/milestone3/team-tasks/2-deployment-ecs-express.md:60` | TEAM NOTES |
| 1.42 GB (arm64) vs ~2.1 GB (amd64 + model) differ by architecture, wheels and counting | — | INFERRED |
| "this 547 MB image"; $0.10/GB-month ≈ $0.05/month | `deploy/retrieve/README.md:75` | TEAM NOTES |
| 547 MB is compressed, ~2 GB unpacked; Fargate downloads the compressed layers | AWS `DescribeImages` documentation; Docker layer semantics; A6 | INFERRED |
| `rm` in a new layer doesn't shrink | Docker layer semantics; exercise 5 | INFERRED |
| The dress-rehearsal run line and curls; "Check `/health`, not only the HTTP status" | `deploy/retrieve/README.md:132-152` | TEAM NOTES |
| Ready ≈ 7 s, load 4.7 s, `threads: 4`, rerank 418 ms + Bedrock 891 ms (11-11, 4-core x86) | `deploy/retrieve/README.md:154-163` | TEAM NOTES (`recorded`) |
| Reranker loaded before the first request; failed load keeps the service up | `src/retrieve/careonex_retrieve/app.py:45-49` | READ IN CODE |
| `/health` body; "ok stays true without the model" | `app.py:91-99` (`:97`) | READ IN CODE |
| Health fields `loaded`, `run_name`, `threads`, `load_ms`, `error` | `cross_encoder_reranker.py:81-84` | READ IN CODE |
| "cross-encoder reranker NOT loaded … lookups keep Bedrock's order" | `cross_encoder_reranker.py:195` | READ IN CODE |
| `DEFAULT_TIMEOUT_MS = 1000` | `cross_encoder_reranker.py:33` | READ IN CODE |
| `scalingTarget` 1/1; "default maximum is 20, and each task bills" | `express-service.json:30-33`; `deploy/retrieve/README.md:45` | READ IN CODE / TEAM NOTES |
| Cluster `default` created 11-11, empty, free | `docs/milestone3/iam/as-built/README.md:44`; `TEAM_SETUP.md:716-718` | TEAM NOTES |
| "Who restarts it at 2 a.m.?" | (video) `videos/ac215-l22-kubernetes-cloud/output/chapters.txt` 00:00 | TEAM NOTES (video) |
| The whole JSON (34 lines) and each field | `deploy/retrieve/express-service.json:1-34` | READ IN CODE |
| Why each field; the left-out keys; "absent rather than blank" | `deploy/retrieve/README.md:31-55` | TEAM NOTES |
| `cpu` 2048 → 4096 in `c38c449` (11-11 23:35) | `git show dd459dd:… / c38c449:…`; `checks/e8_facts.sh` | MEASURED |
| `sed` fills a temporary copy; `create-express-gateway-service` | `deploy/retrieve/README.md:182-191` | TEAM NOTES |
| What Express builds under the infrastructure role | `docs/milestone3/iam/as-built/README.md:40`; `TEAM_SETUP.md:711-714` | TEAM NOTES |
| Default VPC, six public subnets (off screen in E8; E9) | `docs/milestone3/iam/as-built/README.md:46-47`; `TEAM_SETUP.md:724-726` | TEAM NOTES |
| Teammates only describe ELB/EC2/autoscaling | `docs/milestone3/iam/as-built/README.md:58` | TEAM NOTES |
| Log group `/aws/ecs/default/ac215-retrieve-<suffix>` | `deploy/retrieve/README.md:18, 267` | TEAM NOTES |
| Certificate managed by Express for the AWS-owned domain | no certificate step or `acm:` action in the repo (E9) | INFERRED |
| Birth timeline 23:04:41 → 23:09:43; 30 s HTML 503 (chip only; E9 explains); `threads: 2` | `deploy/retrieve/README.md:214-224` | TEAM NOTES |
| 302 s; 541, 634, 632, 585 s redeploys | arithmetic on the runbook's timestamps; `checks/e8_facts.sh` | MEASURED |
| 2 vs 4 vCPU table (976/1020 ms, 4 of 20, 378 ms, ≈1500 ms; 559/639 ms, 0, 354 ms, ≈1060 ms) | `deploy/retrieve/README.md:241-244` | TEAM NOTES |
| "one lookup in five fell back"; move to 4 vCPU | `deploy/retrieve/README.md:246-248` | TEAM NOTES |
| Hyperthreads; 2 threads at both sizes; untested `THREADS=4`; raising the deadline | `deploy/retrieve/README.md:250-255`, `:162-163` | TEAM NOTES |
| Redeploy = same JSON minus two keys plus `serviceArn`; new task, `/health`, then old stops; rollback = previous tag | `deploy/retrieve/README.md:269-290` | TEAM NOTES |
| `exec format error` → "Task stops"; retry on create vs rollback on update | `deploy/retrieve/README.md:436`, `:381-388` | TEAM NOTES / INFERRED |
| Model-swap timeline 01:25:53 → 01:36:42; canary took 5 % | `deploy/retrieve/README.md:326-338` | TEAM NOTES |
| Canary 5 % / 3 min + 3 min; `RollbackAlarm` rule; 00:25 rollback, 00:33 retry; 422/404 warning | `deploy/retrieve/README.md:381-390` | TEAM NOTES |
| Rollback note and warning written in `253bd9d` (01:40) | `git log -S "rolled back a deployment"` | MEASURED |
| Teardown command; ECR stays; `delete-repository --force` later | `deploy/retrieve/README.md:419-430` | TEAM NOTES |
| Torn down 2026-11-26 after M3 grading; M5 recreates it | `docs/milestone4/design.md:245-250`; `docs/testing.md:166` | TEAM NOTES |
| `just ui-cloud` "fail[s] to connect" after deletion | `README.md:186-189` | TEAM NOTES |
| A7: decide, post in chat, wait for a yes | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:964-984` | TEAM NOTES |
| No Kubernetes/kubectl anywhere; no `eks:` action | `git grep`, `grep -c '"eks:'`; `checks/e8_facts.sh` | MEASURED |
| `ecs:*` on cluster `default`/`ac215-*` resources; `ecs:List*`, `RegisterTaskDefinition` account-wide | `ac215-permission-set.json:260-281` (prefixes masked) | READ IN CODE |
| K8s ↔ ECS mapping | general knowledge; L22 brief for the left column | INFERRED |
| L22: control plane run by Google; kind stand-in; Ingress; node autoscaler 1–2 | (video) `videos/ac215-l22-kubernetes-cloud/BRIEF.md:11, 41, 70, 82, 285-286` | TEAM NOTES (video) |
| EKS control-plane fee ≈ $0.10/h | AWS pricing (not in repo) | INFERRED |
| App Runner closed to new customers; AWS points to ECS Express | `docs/milestone3/iam/m3-request/README.md:18-20`; `TEAM_SETUP.md:713-714`; `docs/milestone4/design.md:290` | TEAM NOTES |
| "Cloud Run or Cloud Functions" (course) vs "ECS Express Mode" (ours) | `README.md:239`; `2-deployment-ecs-express.md:14-26` | TEAM NOTES |
| Cloud Run scales to zero | (video) `videos/ac215-l14-serverless-deployment/BRIEF.md:164-171`; L14 28:53 | TEAM NOTES (video) / INFERRED |
| "doesn't scale to zero" | `deploy/retrieve/README.md:59` | TEAM NOTES |
| Season 1 E1 S06 "SOW: GCP vs built: AWS" | (video) `videos/careonex-e1-big-picture/script.md:69-73` | TEAM NOTES (video) |
| "The model is not a separate service … same process" | `deploy/retrieve/README.md:6-8` | TEAM NOTES |
| ECS service box "M3, torn down 2026-11-26" | `docs/milestone4/design.md:206` | TEAM NOTES |
| CI builds eight images with `buildx bake`, pushes none, no AWS credentials | `.github/workflows/ci.yml:1-3, 175-192`; grep → none | READ IN CODE / MEASURED |
| Fargate task = its own microVM (Firecracker) | AWS public statements; not checked for our task | INFERRED |
| Nine Compose services, eight images, two by default | S2 E6 brief (MEASURED there) | MEASURED (E6) |

---

## Errata and M5 warnings (kindly, with the fix)

1. **"Deployed" in the present tense.** `deploy/retrieve/README.md:12-13` still shows a live URL and "Deployed …";
   `README.md:7` says "Since Milestone 3 the retrieve API runs on AWS"; `README.md:262-263` "runs on ECS Express
   Mode". The service was deleted on 11-26. *Fix:* "ran from 11-11 to 11-26; M5 recreates it" (and never show the
   URL lines).
2. **"Fills the two placeholders"** (`deploy/retrieve/README.md:188`): there are **three** — `<TEAM_ACCOUNT_ID>`,
   `<IMAGE_TAG>`, `<API_KEY_SECRET_ARN>` (`:184`).
3. **"Left out on purpose: `secrets` … added with the API key"** (`:52`): the committed JSON now *has* `secrets`
   (`express-service.json:20-25`, added in `0d0ce6f`). *Fix:* delete the bullet.
4. **"`CAREONEX_EMF` … does nothing until that code ships"** (`:42`): it shipped on 11-12 (`:340-358`). *Fix:* "turns on
   one EMF metrics line per lookup".
5. **Step 4 uses `SECRET_ARN` before any step defines it** (`:184` vs `:277`, `:397`). In a fresh shell the `sed` writes
   an empty `valueFrom`. *M5 fix:* run step 8's `describe-secret` line before step 4. (Taught in E9; one line here.)
6. **`docker-compose.cloud.yml:9,13` default to the deleted host**, so `just ui-cloud`/`smoke-cloud` "fail to connect"
   (the README says so honestly, `README.md:186-189`). *M5 fix:* set `CAREONEX_RETRIEVE_CLOUD_URL` or remove the
   default (a recreate gets a new hostname, INFERRED).
7. **The log-group recipe** (`TEAM_SETUP.md:721-723`, `as-built/README.md:75-77`: "create `/ac215/retrieve` and name it in
   `awsLogsConfiguration`") contradicts what was done: the runbook leaves `awsLogsConfiguration` out (`:51`) and Express
   created `/aws/ecs/default/ac215-retrieve-<suffix>` (`:18`), which works because `/aws/ecs/default/*` is in the policy.
8. **Cost three ways**: "$50/month" (team plans) and "$3 to $4 a day at 2 vCPU" (`TEAM_SETUP.md:729-730`) vs $5.6–6.1/day
   at the 4 vCPU that actually ran (`deploy/retrieve/README.md:72`). The M4 task file already flags it.
9. **Image size four ways** (226 MB, 1.42 GB, ~2.1 GB, 547 MB) — none lying. 226 MB and 1.42 GB are arm64 builds on
   Docker Desktop on an M4 (`src/retrieve/README.md:102-104`); ~2.1 GB is the amd64 deploy image on an x86 machine;
   547 MB is ECR's figure. *Fix:* label each ("arm64, light" / "arm64, with torch" / "amd64 + model, unpacked" /
   "compressed, in ECR").
10. **"Fargate pulls the 2 GB image"** (`:211-212`): it downloads ≈ 547 MB compressed and unpacks to ≈ 2 GB (INFERRED).
11. **Not an error, a changed plan:** the M3 task file says "Use ARM64" (`2-deployment-ecs-express.md:139`); the commit
    says `X86_64` because the build machine was x86 (`deploy/retrieve/README.md:111`). Say both; M5 decides.
12. **A comment that is only half true now**: `src/retrieve/Dockerfile:18` says "the reranker model is a mounted folder";
    in the deploy image it is baked. *Fix:* "a mounted folder locally, a baked folder in `deploy/retrieve`".
13. **"A bad image never takes traffic"** (`deploy/retrieve/README.md:289-290`) vs the canary (`:383-386`): an image that
    passes `/health` but fails requests does take 5 % for up to 3 minutes; that is what `RollbackAlarm` is for. *Fix:*
    "a bad image takes at most the canary's 5 % before it is rolled back".
14. **The header comment of `docker-compose.cloud.yml:4-5`** tells the reader to run `aws secretsmanager
    get-secret-value` (a season never-run). Never shown on screen; M5 item, treated in E9.

---

## Costs and teardown

| Item | Price (source) | Bills while | Status at `b75a300` / 11-30 |
| --- | --- | --- | --- |
| Fargate task, 4 vCPU / 8 GB, x86 | ≈ $0.197/h (`deploy/retrieve/README.md:65`) | the service exists | deleted 11-26 (TEAM NOTES) |
| (2 vCPU / 4 GB, 23:04–23:32 on 11-11) | ≈ $0.099/h (`:64`) | — | replaced after 28 min |
| Application Load Balancer | ≈ $0.023/h + traffic (`:66`) | it exists | deleted with the service (INFERRED) |
| Public IPv4 (3–7 addresses) | $0.005/h each (`:67`) | they exist | deleted with the service (INFERRED) |
| ECR storage, `ac215-retrieve` | $0.10/GB-month, ≈ $0.05/month per image (`:75`) | images exist | **kept**; five images ≈ cents/month (INFERRED; A6) |
| Secrets Manager `ac215/retrieve-api-key` | ≈ $0.40/month (`:414`) | it exists | E9 (likely kept) |
| Log group (30 days, TEAM NOTES `README.md:361`), alarms | E10 | — | E10 |
| Bedrock KB query per lookup | "a fraction of a cent" (`src/retrieve/API.md:57`); "20 of them cost a few cents at most" (`deploy/retrieve/README.md:236`) | per call only | — |
| **The M3 service, total** | ≈ $79–92 for 11-11 → 11-26 (MEASURED arithmetic, INFERRED hours); **taught in E10**, E8 only mentions it in S16's Cloud Run bar | | Nadir's Cost Explorer would settle it (A14) |

Nothing in this episode's exercises costs money: exercises 1–6 are local (downloads only), 7 is a free read (8 moved
to E10). **Never** recreate the service for this video; the M5 recreate is the team's decision, and every scene is
drawn from TEAM NOTES.

---

## Things never to do (on screen)

Series rules (`SEASON2.md` "Never on screen"), plus for E8:
- Never show the deployed hostname in any form, including in `deploy/retrieve/README.md:12-16`,
  `docker-compose.cloud.yml:9,13`, `src/retrieve/API.md:14`, `README.md:335,344`, or
  `docs/milestone3/screenshots/deployed-service-curl.png`. It is `<SERVICE_URL>` everywhere.
- Never show a real registry URI, ARN, `taskDefinitionArn`, `imageDigest` from a capture (live outputs carry the
  real account id), or the raw `ac215-permission-set.json` (the committed file uses `<TEAM_ACCOUNT_ID>`, but still holds
  AWS's two DLC registry account numbers): show Sids, actions and the masked suffix only.
- Never show the header comment of `docker-compose.cloud.yml` (`:1-5`, the `get-secret-value` recipe); S01 shows
  only `:13-14`.
- Never echo `$ACCT`, `$REGISTRY`, `$SVC`, `$SECRET_ARN`, `$URL` in a terminal panel; draw the variable name, not the value.
- Never show `README.md:276, 372` (a W&B URL with a personal account name, twice) — the training section is E7's, and even there
  it is masked.
- No console screenshots (ECS, ECR, EC2, CloudWatch): schematic `illustration` panels only. No AWS, Google or
  Kubernetes logos; no CareOneX logo.
- Never present the cause of the 00:25 rollback as known.
- Never say "Firecracker" without the PURPLE tag; never say "Kubernetes runs underneath ECS".
- Never imply a teammate typed the deploy commands; say "the runbook written under your objective" (open question 7).
- Never show real digests; `sha256:9f3c…` is `illustrative`.

---

## Notes for script and scene authors

- **Two metaphors, used consistently.** The building (Express: receptionist = ALB, street sign = URL, fence = security
  group, diary = log group, smoke detector = `RollbackAlarm`, builder's hard-hat = infrastructure role) and the taxi
  (Fargate: size, meter, no engine to see). Do not mix in a third (no "kitchen", no "restaurant") — E7 used the
  hotel-room drawers and E5 the badge; those stay in their episodes.
- **Spoken forms:** "E-C-R", "E-C-S", "Fargate" (FAR-gate), "vee-CPU", "A-L-B", "x86 sixty-four", "arm sixty-four",
  "sha two-five-six". Tags are not read in full: say "the tag that ends in zero-d-zero-c-six-f" once, then "the last
  tag". Never read the hostname, ARNs or the account id; there are none on screen to read.
- **Numbers in speech:** "about five minutes", "five hundred fifty-nine milliseconds", "four in twenty", "about six
  dollars a day". On screen keep digits.
- **Timezones:** every time on screen is UTC with a small "UTC" label; the ribbon says "the night of Nov 11 (evening in
  Boston)" once.
- **Reuse:** V-G (E6) for slabs, V-F (E6) for the ladder, E5's `FencedBuilding` dimmed behind S10 so the ALB visibly sits
  on *our* side of the glass, E7's handoff conveyor (`model folder → layer`) as S02's first frame.
- **Captures change scenes:** if A6 lands, S06's PURPLE on "547 MB compressed" becomes CAPTURED LIVE with the date and
  the real byte count; if A7-b lands, S09 gains a GREY "what Express wrote" panel next to the JSON (fields only).
- **Translation:** keep each SAY sentence one idea (bilingual subtitles); avoid idioms that don't translate ("ate our
  lunch"); "taxi" and "receptionist" translate cleanly (出租车, 前台).
- `live:` block for the final render: is the ECR repository still there (A6)? Has M5 recreated the service (then S14
  gains a "recreated on …" chip and the errata 1, 6 may be fixed)? Were errata 2–4 fixed before the 12-01 freeze?

---

## Open questions

1. **Was ARM64 ever tried?** The task file says "Use ARM64"; the first commit already says `X86_64` "built on an x86
   machine". A cross-encoder image *was* built as arm64 on a Mac (the 1.42 GB measurement, `src/retrieve/README.md:102-104`),
   but nothing says it was pushed or deployed. If Conny ever pushed it and hit `exec format error`, that is a better
   S04 than the drawn one. Ask her.
2. **How much of 1.42 GB vs "about 2.1 GB" is architecture, and how much is counting?** 1.42 GB is arm64 on Docker
   Desktop (M4); ~2.1 GB is the amd64 deploy image (+ 88 MB model) on an x86 machine. The remaining gap may be the
   amd64 wheels or how each tool counts (containerd content size vs disk usage) (INFERRED); exercise 4 builds both
   architectures on her Mac.
3. **The task-definition family name Express used.** The policy allows `task-definition/ac215-*`; if A7-b's prefix
   `ac215` returns 0, the family is named differently and S09's "what Express wrote" panel is dropped.
4. **What tripped the 00:25 rollback?** Not recorded. Express's `RollbackAlarm` was presumably deleted with the service,
   so `describe-alarm-history` cannot answer now. Keep it PURPLE; ask whoever was watching that night.
5. **What survived the teardown?** ECR (likely), the secret (likely), the log group (30-day retention is TEAM NOTES,
   `README.md:361`, `monitoring.md:22`; that it survived, and would empty around 12-26, is INFERRED), Caroline's three alarms (E10), old task-definition revisions (teammates
   cannot deregister them, `TEAM_SETUP.md:732-734`). A6, A7, A10, A11 settle it.
6. **Firecracker wording.** Decided here: say "its own tiny VM" in narration; name Firecracker once, on screen, in a
   PURPLE footnote. Conny may veto naming it at all.
7. **Who typed the commands?** All 8 commits are authored "Claude"; the plan's owner is Conny. The episode never claims
   either way; Conny decides the on-camera phrasing (season decision 5).
8. **The actual M3 bill.** Teammates lack `ce:GetCostAndUsage`; only Nadir can show 11-11 → 11-26 for ECS, ELB and IPv4
   (season capture A14). Until then the total stays "≈ $79–92, INFERRED".
9. **Why 2 torch threads at 4 vCPU?** The runbook says torch starts one thread per *physical* core and reported 2 at both
   sizes; how Fargate presents 4 vCPU as 2 cores is the team's reading, not measured. Keep the runbook's "likely".
10. **Will M5 recreate from this exact JSON?** If the team moves to arm64, IaC, or deploy-on-merge, S16's "road not
    taken" card becomes "the road M5 takes" — refresh before the final render.
