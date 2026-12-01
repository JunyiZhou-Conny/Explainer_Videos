# CareOneX S2 E8 · To the cloud I: a shelf and a taxi — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`, section "E8"). Watch after E5, E6 and E7.
Next: E9 (one HTTPS request through the building this episode builds). Plan and every fact: `BRIEF.md` (this
folder; binding, including its conflict table, "Things never to do" and the privacy rules). Evidence per on-screen
fact: `SOURCES.md`.

Audience: Conny first (knows RAG deeply; has never run the AWS deployment herself, although the M3 plan put it under
her objective; new to infra), then any teammate who knows Python and RAG. Goal: after E8 she can build the deploy
image in two steps and say why the model is baked in; explain `linux/amd64` ↔ `X86_64` and `exec format error`; name
registry, repository, tag and digest with our names; say what an orchestrator promises and map cluster / service /
task definition / task; explain Fargate as a taxi and the 2 → 4 vCPU decision and its price; read
`express-service.json` field by field and list what Express built; narrate a deploy's life (birth, canary, the
00:25 rollback, teardown); hold up the Kubernetes ↔ ECS Rosetta stone; and answer "how many microservices ran on
AWS?" (one).

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as subtitles (Chinese
above, English below). Repo facts at CareOneX `milestone4` @ `b75a300` (2026-11-28). MEASURED = offline git and
arithmetic (`checks/e8_facts.sh`), no AWS. The service was deleted on 11-26: every console view is a schematic
`illustration` panel.

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE).
Colours (BRIEF "Colours"): our code (`retrieve`, `web`) BLUE, tag CONTAINER · the reranker lighter BLUE nested
inside retrieve, tag LIBRARY · images (crates), layers (slabs), the model folder GREEN (the 88 MB model slab GREEN
with a YELLOW outline) · AWS managed pieces ORANGE, tag AWS · the Fargate task = BLUE box in a dashed ORANGE microVM
outline · laptop / terminal GREY · routes, ports, URLs PINK · the MLTSS question YELLOW · IAM roles WHITE hats ·
money GOLD (taxi meter, coins) · failures RED · INFERRED PURPLE · deleted things dashed with a RED "deleted 11-26"
stamp · the Kubernetes column GREY dashed · Conny `#9FB4FF`, the "Claude" commit lane WHITE dashed, Marco TEAL
(ribbon only). Never TEAL for containers.

Conventions (as in S2 E3 / E6):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps, subtitle cues and the
  Chinese alignment). No backticks, symbols or parentheses in SAY.
- Spoken forms: "vee CPU" for vCPU; "x eighty-six" for x86 / X86_64; "amd sixty-four", "arm sixty-four"; "shah two
  fifty-six"; "eighty eighty" for port 8080 (lexicon); "ac215 retrieve" (lexicon reads ac215); "slash health";
  "H F hub offline"; "E M F"; "C I", "C D". Times of day in words ("just after eleven at night, UTC"). Commit
  hashes are never read except once ("ends in zero d zero c six f"); they appear on the ribbon and chips.
- Privacy (BRIEF): never on screen or in SAY — the account id (`<TEAM_ACCOUNT_ID>`), the service hostname
  (`<SERVICE_URL>`), real ARNs or digests (`sha256:9f3c…` is tagged `illustrative`), the header comment of
  `docker-compose.cloud.yml`, the values of `$ACCT` `$REGISTRY` `$SVC` `$SECRET_ARN` `$URL`. The permission set is
  shown by Sid, action and masked suffix only.
- Authorship: "the runbook written under your objective"; never claim who typed the deploy commands. The eight
  `deploy/retrieve` commits sit on a WHITE dashed "Claude" lane; `docker-compose.cross-encoder.yml` on Conny's lane.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Five in the video.
- Quick checks: the question card appears with the SAY that asks it ("Quick check: …"); the answer card replaces it
  at the first word of the answer. No timer. Six in the video.
- Journey tracker at the top. Part 1, the image's journey: `folder · base image · deploy image · linux/amd64 · tag ·
  ECR shelf · dress rehearsal`. Part 2, the service's life: `JSON · building · task · steady · canary · rollback ·
  teardown`. S15–S16 show a single GREY label "the road not taken"; S17 "recap". Not on ponder cards.
- Two metaphors only (BRIEF "Notes"): the building (Express: receptionist = ALB, street sign = URL, fence = security
  group, diary = log group, smoke detector = `RollbackAlarm`, hard-hat = infrastructure role) and the taxi (Fargate).
  Plus the shelf (ECR) and the desk (ECS).
- Every time on screen is UTC with a small "UTC" label; the ribbon says once "the night of Nov 11 (evening in Boston)".

Parts: **Part 1 · From the laptop to a shelf** = S01–S08 (ends on an empty dashed building, "standing order: keep 1
running", and the question "Who keeps that promise, and on what machine?"); **Part 2 · One call builds a building**
= S09–S17.

Trims taken against the brief (word budget): S03's proxy beat is one sentence (the `--secret` detail is exercise
4's); S05's policy card keeps only the `ac215-*` line; S10 names only the two left-out keys `cluster` and
`networkConfiguration`; S16's Pulumi card is one sentence. Never trimmed: S06's push checklist, S08's loop, S11's
stopwatch, S15's Rosetta stone.

---

## S01 · One variable, eight services — `s01_hook.py` · `OneString`

SHOW: Calendar ribbon at the bottom, cursor on 11-12 with an "M3" stamp. Split screen. Left, GREY laptop: a Compose
network box with `web` (BLUE, a lighter-BLUE LIBRARY "voice agent" inside) and `retrieve` (BLUE); a short PINK arrow
labelled `http://retrieve:8080` (`docker-compose.yml:145`). Right: the same `web` box on a laptop, a long PINK arrow
leaving the laptop into an empty dashed ORANGE account outline, labelled `https://<SERVICE_URL>`. Between the panels
a YELLOW diff strip with only `docker-compose.cloud.yml:13-14` (`CAREONEX_RETRIEVE_URL: …<SERVICE_URL>` masked, and
the required `CAREONEX_RETRIEVE_API_KEY` by name; never the header comment). Tag READ IN CODE + MEASURED (`docker
compose config`).
SAY: On your laptop, the web container finds retrieve at one short address: retrieve, port eighty eighty. For Milestone 3, that one string changed. The same setting pointed at an HTTPS address on AWS, and a second setting carried a key.

SHOW: A small GREY chip under the right `web`: "+ two lines in the voice client: send the key if set (`c2268a0`,
11-12 03:33 UTC, see E9)" (`src/voice/careonex_voice/knowledge/retrieval.py:32-33`). Born-on chip
"`docker-compose.cloud.yml` · 11-12 03:48 UTC". Then a card: *"Between those two ends, what got built?"*
SAY: The voice code learned exactly one new trick: send the key in a header when one is set. Two lines. Everything else was a new address, not new logic. So between the two ends of that string, what got built?

SHOW: The right panel fills, item by item, in two labelled rows. Row 1 "on the request's path": PINK street sign
(URL) → padlock (certificate, PURPLE "managed by Express") → ORANGE receptionist (load balancer) → fence (security
group) → dashed ORANGE microVM with the BLUE `retrieve` inside (the task). Row 2 "behind the scenes, before and
around it": GREEN crate on an ORANGE shelf (ECR) → ORANGE desk (ECS) → three WHITE hats → a locker (secret) → a
diary (log group) → a smoke detector (alarm). GOLD coins drop on the ones that bill; a GOLD meter in the corner rolls
to "≈ $6 / day". Tag TEAM NOTES (`deploy/retrieve/README.md:69-72`).
SAY: Quite a lot. On the request's path: a street sign, which is the address. A padlock, the certificate. A receptionist, the load balancer. A fence. And a tiny rented machine, running our container. Behind the scenes: a shelf for the box, a desk that keeps it running, three hats, a locker for the key, a diary, and a fire alarm. And in the corner, a meter, rolling to about six dollars a day.

SHOW: The icons group under eight ORANGE service names, each with its one-line job: ECR stores the box · ECS keeps it
running · Fargate is the machine · Elastic Load Balancing answers the door · the certificate locks it (PURPLE:
managed by Express) · IAM roles say who may do what · Secrets Manager holds the key · CloudWatch keeps the diary and
the alarm. Footer: "none of them existed on the laptop". A one-line cast card: "ECR = shelf · ECS = desk · Fargate =
taxi · Express = the builder".
SAY: Those icons are eight AWS services. ECR stores the box. ECS keeps it running. Fargate is the machine. Elastic Load Balancing answers the door. A certificate locks it. IAM roles say who may do what. Secrets Manager holds the key. And CloudWatch keeps the diary and the alarm. None of them existed on your laptop.

SHOW: The ribbon zooms into 11-11 19:37 → 11-12 03:56 UTC: a WHITE dashed "Claude" lane with eight dots ("8 commits
to `deploy/retrieve`", MEASURED), a chip "objective 2 · owner: Conny" (`docs/milestone3/team-tasks/README.md:20`).
Then a jump to 11-26: the whole right panel gets a RED stamp "deleted 11-26".
SAY: All of it was built in one November evening, from the runbook written under your Milestone 3 objective. And all of it was switched off on November 26th, because it billed every hour, even when nobody called. By the end of this video you'll know what each piece is, which ones cost money, and why we never touched Kubernetes.

SHOW: The riddle card (YELLOW): *"The same image is 'about 2.1 GB' on the build machine, '547 MB' on the shelf, and
swapping only the model uploads '88 MB'. How are all three true?"* Chip "answered in S06". Fade all.
SAY: One riddle to carry with you. The same image is about two gigabytes on the machine that built it, and 547 megabytes on the shelf. And swapping only the model uploaded just 88 megabytes. How can all three be true?

---

## S02 · Two builds — `s02_two_builds.py` · `TwoBuilds`

SHOW: Journey tracker (Part 1) slides in, `folder` lit. E7's hand-off for one second: a GREEN model folder "→ layer".
V-H `ImageConveyor`, station 1: inside a GREY laptop outline, two GREY workbenches A and B. Bench A: `code_panel()`
of `src/retrieve/Dockerfile` lines 8 and 11–15 (`ARG EXTRAS=""` and the two `uv sync … --extra` lines). Tag READ IN
CODE. Course-version chip "AC215 L2 · 18:47 The layer cache".
SAY: Let's follow the first box that went live, from the laptop to the shelf. The deploy image is two builds, stacked.

SHOW: The word `cross-encoder` drops into `EXTRAS`; the `uv sync` slab swells; three GREEN labels pop out of it:
torch · sentence-transformers · transformers (`src/retrieve/pyproject.toml:17-21`). A small note: "CPU-only torch on
Linux: no GPU libraries" (`pyproject.toml:33-41`). Out of bench A rolls a tall GREEN crate tagged
`careonex/retrieve:cross-encoder`. Tracker lights `base image`. Command under the station:
`docker build --build-arg EXTRAS=cross-encoder -t careonex/retrieve:cross-encoder src/retrieve`.
SAY: Build one is the retrieve recipe you met in episode six, with one switch. A build argument called extras is empty by default. Set it to cross encoder, and both uv sync lines also install torch and the sentence transformers libraries: everything needed to run a cross encoder. That's the heavy part. On Linux the project asks for the CPU-only build of torch, so the box carries no GPU libraries it would never use.

SHOW: Bench B: `deploy/retrieve/Dockerfile`, all six lines (two comments + four). Line 3 `FROM
careonex/retrieve:cross-encoder` draws a hook to crate A. Line 4 `COPY --chown=app:app . /models/reranker`: a
spotlight cone narrows from the whole repo onto only the model folder (a small GREEN folder showing the file
`careonex_reranker.json`); caption "build context = the model folder, so `.` means that folder". Lines 5–6: two
WHITE sticky notes turn the reranker on (`CAREONEX_RETRIEVE_RERANK=cross_encoder`,
`CAREONEX_RERANKER_MODEL_DIR=/models/reranker`). Command: `docker build -f deploy/retrieve/Dockerfile -t
ac215-retrieve:local-marco1 "$MODEL"`.
SAY: Build two is a recipe of just three instructions. It starts from that crate. It copies one folder into slash models slash reranker. And it sets two settings that switch the reranker on. The trick is the build context. This build points Docker at the model folder itself, the one that holds the model's label file. So copy dot, copy everything here, means: copy the model. Nothing else from the repo can sneak in.

SHOW: One thin GREEN slab with a TEAL outline ("laptop model") lands on top of the crate; the crate is re-tagged
`ac215-retrieve:local-marco1`; a size chip "88 MB model folder" (TEAM NOTES `deploy/retrieve/README.md:100`). Tracker
lights `deploy image`. Born-on chip: "`dd459dd` · 11-11 19:37 UTC · Claude lane · under objective 2 (owner: Conny)".
Chip: "E7's SageMaker model arrives at 01:26 (S06)".
SAY: One thin slab lands on top: the fine-tuned model, 88 megabytes. The first boxes carried a model Marco trained on his laptop. The SageMaker model from episode seven arrived later that night.

---

## S03 · Bake it in — `s03_bake.py` · `BakeOrMount`

SHOW: `BakeOrMount`. Left box "laptop (`just serve-cross-encoder`)": `docker-compose.cross-encoder.yml:21-22` panel
(the read-only mount); a PINK tube from a GREY host folder `src/reranker/runs/<run>/model` into
`/models/reranker:ro`. Born-on chip on Conny's lane: "`d7ce161` · 11-11 · Conny (co-authored with Claude)".
SAY: On your laptop, the model wasn't baked in. Your cross encoder compose file lends the container a folder. The model stays on the laptop, and a read-only tube reaches into the box.

SHOW: Right box "cloud": the laptop vanishes; the tube dangles; RED "no laptop folder to mount". The folder pours
into the crate as a GREEN slab.
SAY: In the cloud there is no laptop. The tube has nothing to connect to. So the model has to travel inside the box.

SHOW: The team's four-row table builds (`docs/milestone3/team-tasks/2-deployment-ecs-express.md:95-102`): size ·
startup · versioning · permissions; columns baked / mounted / downloaded. The row "one tag says exactly what is
running" lights GREEN. Tag TEAM NOTES. A third option ghosts in GREY dashed: "download from S3 at start" with a
small S3 bucket, a stopwatch on every start and an extra hat permission. Quick check q1 card (YELLOW): "If the model
were downloaded at start-up instead: from where, and what would the task need?"
SAY: That turns out to be a feature. The team compared size, start-up time, versioning and permissions. Baking wins where it matters most: the tag on the box now names both the code and the model. What is running? One answer. Quick check: if the model were downloaded at start-up instead, from where, and what would the task need? From S3, with read permission on the model's path. And a download on every single start.

SHOW: A WHITE sticky note on the base image: `HF_HUB_OFFLINE=1` with a RED-crossed cloud "never download a model at
run time" (`src/retrieve/Dockerfile:19`). Then the loader's rule as a gate: a folder without `careonex_reranker.json`
bounces off, RED "refused" (`cross_encoder_reranker.py:112-124`). Tag READ IN CODE.
SAY: Two guard rails come with the baked model. The base image sets H F hub offline, so the Hugging Face libraries may never download a model while serving. And the loader refuses any model folder without its label file, so every model in a box traces back to a training run.

SHOW: Six seconds: a GREY x86 cloud machine behind a proxy gate (PURPLE INFERRED, from `deploy/retrieve/README.md:111,
115-117`); chip "x86 → S04". The `--secret` detail is exercise 4's (not drawn).
SAY: One last fact, about where this box was built: on an x eighty-six cloud machine. Hold on to that. It explains the next scene.

---

## S04 · Plugs and sockets — `s04_arch.py` · `SocketCheck`

SHOW: Tracker lights `linux/amd64`. A terminal (`illustration`, output tagged `expected`):
`docker image inspect ac215-retrieve:local-marco1 --format '{{.Os}}/{{.Architecture}}'` → `linux/amd64`. A socket
badge `linux/amd64` stamps onto the crate's side (V-H station 2). Course-version chip "AC215 L2 · 22:46 Platforms:
arm64 vs amd64".
SAY: An image isn't just files. Its programs are machine code, written for one family of chips. Ask Docker which family, and our deploy image answers: linux, amd sixty-four.

SHOW: Two families side by side: "x86-64 — Intel, AMD" with three spellings `amd64` (Docker) · `x86_64` (Linux) ·
`X86_64` (ECS); "ARM — Apple M chips, AWS Graviton" with `arm64` · `ARM64`.
SAY: Intel and AMD chips speak x eighty-six, which Docker calls amd sixty-four. Apple's M chips, and AWS's own Graviton chips, speak Arm, which Docker calls arm sixty-four. Different spellings, two families.

SHOW: `SocketCheck` close-up: the JSON line `"cpuArchitecture": "X86_64"` (`express-service.json:29`) lights and
becomes a wall socket labelled `X86_64`; the crate's badge becomes a plug `linux/amd64`; it fits, GREEN tick.
SAY: Our order to AWS has one line for this: CPU architecture, set to x eighty-six. That line is the socket. The image's platform is the plug. When they match, the box runs.

SHOW: A second crate built on a GREY Apple-silicon laptop, badge `linux/arm64`, rides the conveyor to station 6; its
plug does not fit the `X86_64` socket; RED spark `exec format error`; the dashed task outline blinks RED and vanishes;
a new one appears and fails the same way (three blinks). Then freeze.
SAY: Now a puzzle. Suppose your Mac builds this image and pushes it to the shelf, unchanged. AWS rents the machine, and the task never starts. Its last words: exec format error.
PONDER(8 s, "Your Mac builds the image and pushes it.\nThe task never starts: exec format error. Why?")

SHOW: Answer: the plug `linux/arm64` against the socket `X86_64`; inset: a tiny instruction strip `48 89 e5 …`
(x86 bytes, tag `illustrative`) fed to a chip glyph of the other family, which returns "?". PURPLE note: "a new task
starts and fails the same way; on a first create it keeps trying (INFERRED); on an update the deploy is rolled back
(S13)". Tag TEAM NOTES (`deploy/retrieve/README.md:109-110, 436`).
SAY: The image is arm sixty-four, but the order asked for an x eighty-six machine. The very first instruction means nothing to that chip, so Linux refuses to run it. AWS starts another copy, and it fails the same way.

SHOW: Two exits fork above the Mac: "rebuild: `docker buildx build --platform linux/amd64 …`" with a slow-turning gear
"emulated · slow" (an interpreter figure translating one instruction at a time), or "change the socket:
`cpuArchitecture: ARM64`" with a GOLD tag "about 20 % cheaper · needs an arm64 image" (`README.md:76-77, 112-113`).
SAY: There are two ways out. Rebuild for amd sixty-four with docker build x and a platform flag. On a Mac that emulates every instruction, one at a time, so it's slow. Or change the socket to Arm. Those tasks are about twenty percent cheaper, but they need an arm sixty-four image.

SHOW: "Plan vs commit" card. Left: the M3 task file, "On a Mac it prints `linux/arm64` … Use ARM64."
(`docs/milestone3/team-tasks/2-deployment-ecs-express.md:134-139`). Right: the commit's `X86_64` and the runbook's
reason, "built on an x86 machine (like the cloud machine this image was built on)" (`deploy/retrieve/README.md:111`).
Footer: "not an error: a plan that changed with the build machine · M5 decides".
SAY: Here's a small twist. The plan you were given said: on a Mac this prints arm sixty-four, so ask for Arm. The file that shipped says x eighty-six, because the image was built on an x eighty-six cloud machine. Both are right for their machine. Milestone 5 gets to choose.

---

## S05 · A warehouse shelf: ECR — `s05_shelf.py` · `Shelf`

SHOW: Tracker lights `tag`. The four shelf words as a zoom: an ORANGE warehouse "ECR", label "registry:
`<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com`" (placeholder YELLOW) → one shelf "repository: `ac215-retrieve`".
Course-version chip "AC215 L15 · 22:35 Build and push: your own registry".
SAY: Now the shelf. ECR, the Elastic Container Registry, is a warehouse for images inside our own AWS account. Its address starts with the account number, so on screen you'll only ever see a placeholder. Inside the warehouse, a repository is one shelf for one kind of box. Ours is called ac215 retrieve.

SHOW: A crate with a YELLOW sticky note "tag: `ac215-rr-marco1-20261112-000941-0d0ce6f`"; the tag decodes in two
colours: `ac215-rr-marco1-20261112-000941` (TEAL underline: "Marco's SageMaker run = the model") ·
`0d0ce6f` (GREY underline: "the code commit"). Then a WHITE fingerprint card "digest: `sha256:9f3c…`" pinned to the
crate (tag `illustrative`).
SAY: On each box is a tag: a sticky note with a name you choose. Ours always says two things: which model run is inside, and which code commit. The last tag of the night ends in the commit zero d zero c six f, with Marco's SageMaker run in front of it. Under the tag is the digest: a fingerprint, shah two fifty-six, computed from the box's contents. A sticky note can be moved to another box. A fingerprint can't.

SHOW: A terminal types the runbook's five commands, one per beat (`deploy/retrieve/README.md:167-173`), variables
drawn by name only: `aws ecr create-repository … scanOnPush=true` (a scanner light sweeps the shelf) · `aws ecr
get-login-password | docker login … "$REGISTRY"` (a visitor pass handed to Docker; PURPLE "short-lived, 12 h") ·
`TAG=local-marco1-$(git rev-parse --short HEAD)` · `docker tag …` · `docker push …` (the crate rides a PINK arrow out
of the laptop onto the shelf; V-H station 4).
SAY: Five commands put a box on the shelf. Create the repository once, with scan on push: every new box is checked against a list of known vulnerabilities. Get login password hands Docker a short-lived pass for the warehouse. Then build the tag from the model's name and the current commit, tag the box, and push it.

SHOW: The shelf's history fills left to right with five crates, each with its tag and when it went live (UTC):
`local-marco1-dd459dd` (11-11 23:04) · `local-marco1-4e01387` (rolled back 00:25, retried 00:33) ·
`ac215-rr-…-4e01387` (01:36, SageMaker model) · `…-7ba0d70` (03:18, metrics) · `…-0d0ce6f` (03:56, the key; the last
one). The first two TEAL-labelled "laptop model", the last three "SageMaker model". A PINK arrow "rollback = point at
the previous sticky note" (`README.md:290`). Tag TEAM NOTES.
SAY: Five boxes went onto this shelf in one night. Two carried Marco's laptop model, and three the SageMaker model. Because every tag names its contents, a rollback is simple: point the service at the previous sticky note.

SHOW: Two small cards. Privacy: "`$ACCT` and `$REGISTRY` hold the account id: use the names, never paste the values"
(`README.md:84-89`). Policy (callback to E5's fence): Sid `CourseECR` · `ecr:*` · `…:repository/ac215-*` (ARN prefix
masked).
SAY: Two habits from the runbook. The commands keep the account number inside variables: use their names, never paste their values. And our team badge may only touch repositories whose names start with ac215, the fence from episode five.

SHOW: Quick check q2 card: "You push a new box under the same tag. What happens to the old box?" → answer card at
"The": the sticky note slides to the new crate; the old crate stays, holding only its fingerprint. PURPLE INFERRED
("ECR tags are mutable by default; ours not checked").
SAY: Quick check: you push a new box under a tag that's already used. What happens to the old box? The sticky note moves to the new box. The old one stays on the shelf, reachable only by its digest.

---

## S06 · Only the top slab travels — `s06_layers.py` · `OnlyTheTopSlab`

SHOW: Tracker stays on `ECR shelf`. Ribbon chip "11-12 01:26 UTC". Panel `deploy/retrieve/Dockerfile.swap-model`
(6 lines): `ARG BASE` / `FROM ${BASE}` fed by the runbook line `BASE=$(docker image inspect … '{{index .RepoDigests
0}}')` — caption "pinned by digest, not tag: the exact box that is live". `RUN rm -rf /models/reranker` and `COPY
--chown=app:app . /models/reranker` light in turn. Born-on chip "`253bd9d` · 11-12 01:40 UTC". Tag READ IN CODE.
SAY: In the small hours of November 12th, UTC, the team swapped only the model: Marco's laptop model out, the SageMaker model in. The recipe starts from the box that is live, pinned by its digest, not its tag, so it is exactly that box. It deletes the old model folder, and copies in the new one.

SHOW: `OnlyTheTopSlab`: the deploy image's slab stack, bottom-up: `python:3.12-slim` · `uv` · `pyproject + uv.lock` ·
`uv sync` (fat slab: torch + sentence-transformers) · code · `uv sync` (project) · `useradd app` · settings strip ·
`/models/reranker` (YELLOW outline). Left: the laptop's copy with two new slabs on top; right: ECR's shelf holding
the old stack. Two numbers: "image ≈ 2 GB" and "push ≈ 88 MB" (TEAM NOTES `README.md:99, 323-324`). Freeze.
SAY: The image is about two gigabytes. But the push uploaded only about 88 megabytes.
PONDER(8 s, "Swapping only the model uploads 88 MB, not 2 GB.\nWhy?")

SHOW: The push as a checklist: for each slab a small card "do you have `sha256:…`?" flies right; ECR answers "already
exists" (WHITE tick) for every slab but the two new ones on top; the big model slab's byte counter climbs to 88 MB,
a tiny deletion slab beside it (PURPLE INFERRED until capture). The model slab's outline turns from TEAL to GREEN
("SageMaker model").
SAY: Images travel as layers, and each layer has its own fingerprint. Before uploading, Docker asks the shelf, layer by layer: do you already have this one? Python, uv, torch, our code: already there, already there. Only the new top layer, the model, actually travels, plus a tiny layer that records the deletion.

SHOW: Close-up: the `RUN rm -rf` layer drawn as a thin translucent "deletion sheet" laid over the old model slab; the
old slab greys but stays; the new model slab lands on top. Caption "a new top layer hides; it doesn't shrink"
(PURPLE INFERRED, exercise 5).
SAY: That deletion is worth a closer look. Removing a folder in a new layer doesn't shrink the image. It lays a sheet over the old layer, which stays underneath, bytes and all.

SHOW: The riddle card returns. The same stack drawn twice: fluffy unpacked slabs on the build machine "≈ 2 GB on
disk", vacuum-packed bricks on the shelf "547 MB stored" (PURPLE INFERRED until capture A6); the top slab glows
"88 MB = the one new layer". Small errata chip: "226 MB / 1.42 GB = arm64 builds on a Mac (exercise 4)".
SAY: And now the riddle. 88 megabytes is that one new layer. 547 megabytes is what the shelf stores: layers compressed, like vacuum-packed clothes. About two gigabytes is the same layers unpacked on the build machine's disk. Same box, weighed two ways.

---

## S07 · Run it the way ECS will — `s07_rehearsal.py` · `DressRehearsal`

SHOW: Tracker lights `dress rehearsal`. A GREY laptop runs the deploy crate with the runbook's `docker run` line
(`deploy/retrieve/README.md:137-138`: `-p 8080:8080 -e AWS_PROFILE=careonex-team … -v "$HOME/.aws:/home/app/.aws"`).
A PINK tunnel `~/.aws → /home/app/.aws` (E5's mount tunnel) with a WHITE hat-shaped hole beside it labelled "on ECS:
the task role instead".
SAY: Before renting anything, rehearse on your own machine, exactly the way ECS will run it: same image, same port, same settings. One thing is missing on a laptop. On ECS, the container gets its credentials from the task role. Here, you lend it your own sign-in folder instead.

SHOW: Terminal `curl -s localhost:8080/health | python3 -m json.tool` → JSON panel: `"ok": true` in GREY and, bright
WHITE, `"reranker": {"loaded": true, "run_name": "local-marco1-20261111-001921", "threads": 4, …}`. Then the
`/retrieve` line with the YELLOW MLTSS question → `used 418 ms rerank, 891 ms search` (tag `recorded`, 2026-11-11).
Side card: "ready ≈ 7 s · model load 4.7 s (`load_ms=4732`) · 4 threads" and footnote "recorded on a 4-core x86 cloud
machine, run the way a laptop would" (`README.md:154-160`).
SAY: Then ask for health, and read the answer, not just the status code. The ok field says true. Inside, the reranker block says loaded, true, with the laptop model's run name, and four threads. One real lookup, the MLTSS income question, reranked in 418 milliseconds, after 891 milliseconds of Bedrock search.

SHOW: Second run, model folder broken: the server still starts; `/health` answers 200 and `"ok": true`, but
`"loaded": false, "error": "…"` in RED; a log line `cross-encoder reranker NOT loaded (…); lookups keep Bedrock's
order` (`cross_encoder_reranker.py:195`). A RED stamp: "200 ≠ working. Read the body." Tag READ IN CODE
(`src/retrieve/careonex_retrieve/app.py:91-99`).
SAY: Now the twist. Break the model folder and run it again. The server still starts. Health still answers 200, and ok is still true. Only the reranker block says loaded, false, and the log says lookups keep Bedrock's order. A 200 is not the same as working. Read the body.

SHOW: Quick check q3 card: "Why doesn't a failed model load stop the server?" → answer card at "So": "So lookups
keep answering, in Bedrock's order, instead of the whole service going dark."
SAY: Quick check: why doesn't a failed model load stop the server? So that lookups keep answering, in Bedrock's order, instead of the whole service going dark.

---

## S08 · What an orchestrator promises — `s08_orchestrator.py` · `OrchestratorDesk`

SHOW: The crate on the shelf; nothing running. The L22 cold-open question as a card with a GREY course-version tag:
*"Who restarts it at 2 a.m.?"* (AC215 L22 · 00:00). A GREY laptop with a container; the lid closes; the container
blinks out.
SAY: The box is on the shelf, and nothing is running yet. A container on your laptop has one big weakness: close the lid, or let it crash, and nobody brings it back. Who restarts it at two in the morning?

SHOW: `OrchestratorDesk`: an ORANGE desk "ECS" with a card file. Below it, a dashed building "cluster `default`"
(chip "created 11-11 · empty · free", TEAM NOTES `docs/milestone3/iam/as-built/README.md:44`). Card 1 "task
definition" (a form: image · port · CPU · memory · settings · secrets · roles). A task appears from it (BLUE box in a
dashed outline). Card 2 "service" (a standing order: "keep 1 copy of card 1 running, behind this address").
SAY: An orchestrator does. It's a program with one job: compare what you asked for with what is actually running, and fix the difference, forever. In ECS words, a task definition is the form that describes one copy: image, port, CPU, memory, settings and roles. A task is one running copy. A service is the standing order: keep this many running, behind this address, and roll in new versions without a gap. And a cluster is just the named area where they live. Ours is called default. It's free, and it was empty.

SHOW: The loop as three arrows around the desk: observe → compare → act. Run 1: count 1 ✓ vs desired 1 → act:
nothing. Run 2: RED lightning strikes the task; observe 0 ≠ 1; act: a new task from card 1; back to 1 ✓.
SAY: Watch the loop. Observe: one task running. Compare: one was asked for. Act: nothing. Now the task crashes. Observe: zero. Zero is not one. Act: start a new task from the form. Back to one.

SHOW: Run 3: a new card 1′ arrives (new image tag); the desk starts a task from 1′ next to the old one, a WHITE
health tick appears on it, then the old task fades (rolling deploy). Caption "both ran 23:24:42 → 23:32:05 during the
resize; the extra task bills too" (`deploy/retrieve/README.md:295-300`). The service card gains a dial `min 1 · max
1` from `scalingTarget` (`express-service.json:30-33`), with a ghost dial "default max 20" crossed out ("each task
bills", `README.md:45`). Course-version chip "AC215 L22 · 10:49 Desired state".
SAY: A new version is just a new form. The service starts a task from it next to the old one, waits until its health check passes, and only then retires the old task. Our standing order said: exactly one. Minimum one, maximum one. The default maximum is twenty, and every task bills.

SHOW: Quick check q3b card: "Scaling is pinned at max 1, yet during every deploy two tasks run for several minutes.
How?" → answer card at "The": "The deploy's temporary extra task isn't the scaling target. It bills too."
SAY: Quick check: scaling is pinned at a maximum of one, yet during every deploy, two tasks ran for several minutes. How? The deploy's extra task isn't counted by the scaling target. It's temporary, and it bills too.

SHOW: Final frame of Part 1: the crate on the shelf (left), the desk with a blank service card (centre), and a dashed
empty building labelled "standing order: keep 1 running" (right). Card: *"Who keeps that promise, and on what
machine?"* "Part 2 →".
SAY: So, the end of part one: a box on a shelf, and a standing order not yet filed. Who keeps that promise, and on what machine?

---

## S09 · One JSON file builds a building — `s09_json.py` · `ExpressJson`

SHOW: Part 2 title card "One call builds a building". Tracker (Part 2) slides in, `JSON` lit; ribbon cursor on 11-11
23:04 UTC. The three-layer card, stacked: **Express Mode** (one call; also builds the receptionist, address, alarm,
diary) → **ECS** (the orchestrator: task definition, service, the keep-1-running loop) → **Fargate** (the rented
machine the task runs on).
SAY: Part two. Just after eleven at night, UTC, on November 11th, one call to AWS filed the order. Three layers answered it. Express Mode is the builder: one call that also puts up the receptionist, the address, the alarm and the diary. ECS is the orchestrator from part one. And Fargate is the rented machine the task runs on.

SHOW: Beside it a GREY "classic ECS by hand" checklist (PURPLE INFERRED: general knowledge, ours never ran it):
register a task definition · create a load balancer · a listener · a target group · security groups · the service ·
autoscaling. It collapses into one line: `aws ecs create-express-gateway-service`.
SAY: Without Express, you would do it all by hand: register a task definition, create a load balancer, a listener, a target group, security groups, the service, and the autoscaling. Express folds all of that into one command.

SHOW: The whole `express-service.json` (34 lines) as a `code_panel()` (keys WHITE, `ac215-…` names GREEN-underlined,
placeholders YELLOW; the three ARN lines show only `arn:aws:iam::<TEAM_ACCOUNT_ID>:role/` + the role name). Each key
lights in turn with a small icon: `serviceName` → name plate; the three role ARNs → three WHITE hats ("builder",
"stage hand", "our code", chip "see E9"); `healthCheckPath` → a stethoscope `/health`; `image` → the crate from the
shelf; `containerPort` → PINK door `8080`. Tag READ IN CODE.
SAY: Here is the whole order, thirty-four lines. A name: ac215 retrieve. Three hats: one for the builder, one for the stage hand who sets up each start, and one for our own code. Where the receptionist should knock: slash health. Which box to take from the shelf. And which door it listens on: eighty eighty.

SHOW: Continue: `environment` → two sticky notes (`AWS_DEFAULT_REGION=us-east-1`, `CAREONEX_EMF=1` "one metric line
per lookup"); `secrets` → a padlocked locker with a pipe into the box ("by reference only", E9); `"cpu": "4096"`,
`"memory": "8192"` → the dashed microVM outline sizes itself (footnote "strings: CPU units, 1024 = 1 vCPU, and MiB");
`cpuArchitecture` → the socket `X86_64`; `scalingTarget` → the dial 1–1. A born-on diff beside cpu/memory:
`- "2048" / "4096"` (`dd459dd`, 19:37) `+ "4096" / "8192"` (`c38c449`, 23:35). Tag MEASURED (git show).
SAY: Two settings: the region, and E M F, which prints one metric line per lookup. One secret, by reference only: the key itself is never in this file. The size of the rented machine: four vee CPUs and eight gigabytes. The chip family. And scaling: exactly one copy. The size has a history. The file was born asking for two vee CPUs and four gigabytes, and changed to four and eight later that night. Scene eleven shows why.

SHOW: Deployment vs image chip: "the 23:23 resize shipped no new box, only a new order: five images, six deployments"
(MEASURED). The send step: `sed "s/<TEAM_ACCOUNT_ID>/${ACCT}/g; …" deploy/retrieve/express-service.json > "$REQ"` then
`aws ecs create-express-gateway-service --cli-input-json "file://$REQ"`, with a YELLOW note "the committed file keeps
the placeholders; `sed` fills a temporary copy". Errata chip "the runbook says two placeholders: there are three".
SAY: That resize sent a new order with the same box, so a deployment is not always a new image: that night saw five images and six deployments. The committed file keeps placeholders for the account, the tag and the secret. At deploy time, a one-line edit fills them into a temporary copy, and one command sends it.

SHOW: Three empty GREY slots fade in beside the JSON: "machine?", "network?", "load balancer?", each with "built by
Express". Quick check q4 card: "Where in this file is the word 'Fargate'?" → answer card at "Nowhere": "Nowhere.
Express always runs on Fargate; you give CPU, memory and architecture."
SAY: Notice what isn't in the file: no machine, no network, no load balancer. Those are what Express builds for you. Quick check: where in this file is the word Fargate? Nowhere. Express always runs on Fargate. You only say CPU, memory and chip family.

---

## S10 · What it built, and a five-minute birth — `s10_birth.py` · `BirthOfAService`

SHOW: Tracker lights `building`. `ExpressBuilds` ring around the JSON: an ORANGE builder in a WHITE hard-hat builds,
one by one: the ALB receptionist desk with a PINK door `:443` and a padlock (PURPLE INFERRED: certificate), a
clipboard "target group: task IP :8080", two fence segments "security groups", a PINK street sign
`https://<SERVICE_URL>`, a dial "autoscaling 1–1", a book "log group `/aws/ecs/default/ac215-retrieve-<suffix>`", a
smoke detector `RollbackAlarm`. Each gets a tag "built by the infrastructure hat". E5's fenced building dimmed behind.
Tag TEAM NOTES (`docs/milestone3/iam/as-built/README.md:40`; `README.md:18, 384`).
SAY: One call, and in about five minutes, AWS built all of this. A load balancer with a public HTTPS address. A target group: its list of workers. Security groups: the fences around it. A scaling rule. A log group: the diary for everything the container prints. And a rollback alarm: the smoke detector. Each one was built under the builder's hat.

SHOW: Two dashed GREY "left out on purpose" boxes at the ring's edge: `cluster` → "`default`" and
`networkConfiguration` → "the account's default network (E9)". A callout on the security groups and the
ALB: "you can look; only Express may change them" (E5's doors).
SAY: Two keys were left out on purpose. No cluster, so it used the one called default. No network, so it used the default network that every AWS account comes with; episode nine walks through it. And a detail from episode five: you can look at all of these, but only Express may change them.

SHOW: Why a receptionist for one copy: the task box restarts and its PINK IP label changes (`10.x.x.7` →
`10.x.x.42`, `illustrative`) while the street sign stays put; the receptionist's stethoscope taps `/health` before
sending a visitor. PURPLE INFERRED (general ALB behaviour; our task IP is not recorded).
SAY: Why a receptionist for a single copy? Because the copy's own address changes every time it restarts or redeploys. The receptionist is the address that stays. And it only sends visitors to a copy whose health check answers.

SHOW: Tracker lights `task`, then `steady`. `BirthTimeline` 23:04:41 → 23:10:15 UTC with four ticks (TEAM NOTES
`deploy/retrieve/README.md:214-224`): created 23:04:41 · task started 23:08:23 · registered 23:09:02 · steady
23:09:43. Segments (PURPLE INFERRED labels): "building the ALB and URL · finding a microVM · pulling 547 MB" (3 min
42 s) · "unpacking to ≈ 2 GB, starting, model load, first `/health`" (39 s) · "receptionist adds the worker" (41 s).
Count-up "302 s" (MEASURED).
SAY: Here is the birth, from the runbook. The service was created. Three minutes and forty-two seconds later, a task started: time to build the load balancer, find a machine, and download the box, 547 megabytes that unpack to about two gigabytes. Thirty-nine seconds later, the receptionist registered it. Forty-one seconds after that: steady. About five minutes in all.

SHOW: After "steady", a thin RED stripe 30 s long with a chip "HTML 503 from the receptionist: see E9", then GREEN
`/health` 200 `"loaded": true, "threads": 2`. The "Claude" lane gets a dot at 23:19 ("record the first deployment",
`02acec1`).
SAY: For about thirty more seconds, the address answered with an error page of its own; episode nine explains why. Then health came back 200: model loaded, two threads.

---

## S11 · A taxi, not a car: Fargate — `s11_fargate.py` · `SizeStopwatch`

SHOW: A car you own (a GREY machine glyph "EC2 instance" with a name plate, an oil can, a calendar of patches) vs a
dashed ORANGE taxi: "say how big · ride · pay while it exists · never see the engine".
SAY: Fargate is the serverless part. Not because there is no server, but because it isn't yours. Owning a machine is like owning a car: you pick it, patch it and park it. Fargate is a taxi. You say how big, you ride, and you pay while the task exists. You never see the engine.

SHOW: `SizeStopwatch`: two Fargate outlines side by side, "2 vCPU / 4 GB" and "4 vCPU / 8 GB". Above each a 1,000 ms
stopwatch; 20 YELLOW tokens (the MLTSS question) pass through. The runbook's table builds row by row
(`deploy/retrieve/README.md:241-244`): threads 2 | 2 · median rerank 976 ms | 559 ms · slowest 1020 | 639 · Bedrock
median 378 | 354 · whole request ≈ 1500 | ≈ 1060; the fallbacks row stays hidden. Tag TEAM NOTES.
SAY: Here, size is speed. The team sent the same lookup twenty times at each size: the MLTSS question again. At two vee CPUs, the median rerank took 976 milliseconds. At four, 559.

SHOW: A card over the 2 vCPU side: "no lookup failed: all 20 returned passages" (PURPLE INFERRED from the recorded
medians and fallbacks). Freeze.
SAY: And at two vee CPUs, no lookup failed. All twenty came back with passages. So why double the size, and the bill?
PONDER(8 s, "At 2 vCPU no lookup failed.\nWhy did the team double the size?")

SHOW: Answer: the 2 vCPU stopwatch hand hovers at the 1,000 ms mark; 4 of the 20 tokens turn GREY "fallback:
Bedrock's order"; the fallbacks row appears: "4 of 20 | 0 of 20". The 4 vCPU hand stops at 559 ms. Tag READ IN CODE
(`cross_encoder_reranker.py:33`, `DEFAULT_TIMEOUT_MS = 1000`).
SAY: Because the reranker has a one-second deadline, and at two vee CPUs it sat right on it. Four lookups in twenty quietly gave up and kept Bedrock's order. Nothing failed, but the fine-tuned model didn't do its job. At four vee CPUs: no fallbacks at all.

SHOW: Hyperthread close-up: one BLUE "scoring worker" (E7's one thread) holding two lighter-BLUE torch-thread figures.
At 2 vCPU they sit at one physical core drawn as a single desk with two chairs ("a vCPU is a hyperthread, about half
a physical core"); at 4 vCPU each has its own desk. Chips: "4 threads at the rehearsal (S07) · 2 on Fargate at both
sizes" (`README.md:162`); "likely" in PURPLE on the shared desk (TEAM NOTES keeps the hedge).
SAY: Why did doubling help so much? Our one scoring worker splits its maths over one torch thread per physical core: four at the rehearsal, but two on Fargate, at both sizes. A vee CPU on Fargate is a hyperthread, about half a physical core. So at two vee CPUs, those two threads were probably sharing one core. At four, each had its own.

SHOW: Two untried alternatives as GREY dashed cards: "`CAREONEX_RERANKER_THREADS=4` (untested)" and "raise the
deadline (every lookup would still wait ≈ 1 s)". Below the two outlines, price tags "$3.3–3.8 / day" and
"$5.6–6.1 / day" (GOLD).
SAY: Two other fixes were possible, and left untried: ask torch for four threads, or raise the deadline. The second would stop the fallbacks, but every lookup would still wait about a second.

---

## S12 · The meter that runs with nobody in the cab — `s12_meter.py` · `CostMeter`

SHOW: V-J `CostMeters`, taxi meter only; the coin slot (Bedrock) and piggy bank (ECR, secret) drawn dim with a "see
E10" chip. Meter inputs from the runbook (`deploy/retrieve/README.md:64-67`): Fargate task 4 vCPU ≈ $0.197/h · ALB
≈ $0.023/h · public IPv4 ≈ $0.015–0.035/h. Tag TEAM NOTES.
SAY: Here's the part nobody shows you on day one. The service bills while it exists, not while it's used. The task, the load balancer and its public addresses are all on the meter. That's like the SageMaker training job in episode seven, with one difference: a training job stops by itself. This stops only when you delete it.

SHOW: A clock runs through a whole night; the request counter beside the cab stays at 0; the meter rolls to
"$5.64–6.12 / day" at 4 vCPU (MEASURED arithmetic, `checks/e8_facts.sh`); a ghost second cab at 2 vCPU shows
"$3.29–3.77 / day". A GREY chip "see E10: the 11-11 → 11-26 total and the $50/month plan figure".
SAY: Midnight. No callers. The request counter sits at zero, and the meter keeps running: about six dollars a day at four vee CPUs, about three and a half at two. That's why the plan was always: deploy shortly before grading, and delete right after. Episode ten adds up the whole bill.

SHOW: Quick check q5 card: "Fargate, the load balancer, Bedrock, ECR: which bill with nobody calling?" → answer card
at "Fargate": "Fargate, the ALB and its IPv4 by the hour · ECR by the month (cents) · Bedrock only per lookup".
SAY: Quick check: Fargate, the load balancer, Bedrock, ECR. Which ones bill while nobody calls? Fargate, the load balancer and its addresses, by the hour. ECR by the month, in cents. Bedrock only per lookup.

---

## S13 · Canary, and the rollback nobody pressed — `s13_canary.py` · `CanaryRollback`

SHOW: Tracker lights `canary`. A card "S08 simplified; this is what Express really does". `CanaryTimeline` on the
11-12 model swap (TEAM NOTES `README.md:329-335, 383-385`): update sent 01:26:08 → new task registered 01:27:56 → a
traffic pie: a thin YELLOW 5 % stream to the new task beside a fat one to the old, for 3 min → all traffic shifts to
the new task (pie 100 %), the old task stands by for 3 more minutes of watching → old task drained 01:35:40 → steady
01:36:42 (10.6 min, MEASURED). The `RollbackAlarm` smoke detector hangs over the track. (The 100 % shift after the
canary bake is AWS's documented Express update behaviour; the team notes only say "waits 3 more minutes".)
SAY: In part one, the new task simply replaced the old one. Express is more careful. It starts the new task next to the old one, and sends it a small taste of traffic: five percent, for three minutes, while it watches a smoke detector. Then it moves all the traffic to the new task, and keeps watching for three more minutes, with the old task still standing by. Only then does it retire the old task. That first small taste is called a canary deploy.

SHOW: The redeploy recipe in two lines: "same JSON minus `serviceName` and `infrastructureRoleArn`, plus `serviceArn`"
→ `aws ecs update-express-gateway-service` (`README.md:276-288`). A row of five duration bars: resize 9.0 · model swap
10.6 · metrics 10.5 · key 9.8 min (MEASURED), plus a GREY bar for the `4e01387` deploy "duration not recorded".
SAY: A redeploy reuses the same file. Drop the two fields that can't change, the name and the builder's hat, add the service's ID, and send an update. Each of the four recorded updates took between nine and eleven minutes.

SHOW: A branch below the track, dated 11-12 00:25 UTC: the deploy of `local-marco1-4e01387` (chip: the commit
"retrieve: answer GET / with what this service is", MEASURED); the detector turns RED; the 5 % stream is cut; traffic
snaps back to the old task; label "rolled back automatically". Freeze.
SAY: Now look at twenty-five past midnight, UTC, on November 12th. A deploy was undone. Nobody pressed a button.
PONDER(8 s, "Nobody pressed anything.\nWho undid the 00:25 deploy?")

SHOW: The rule printed under the detector: "> 1 % failing in 2 of 3 one-minute windows · every 5xx · 4xx only from
5 a minute" (`README.md:386-387`). A second branch at 00:33: "retry completed". A PURPLE card: "what tripped it on
11-12 is not recorded". A GREY card: "the warning was written into the runbook the same night (`253bd9d`, 01:40):
malformed (422) or unknown-path (404) test calls during a deploy can trip the alarm".
SAY: The smoke detector did. It's the rollback alarm, and it goes off when more than one percent of requests fail in two of three one-minute windows. Server errors always count; client errors only from five a minute. Eight minutes later, a retry of the same deploy went through. Why it fired that night is not recorded. But the same night, the runbook gained a warning: during a deploy, test calls with a broken body or a wrong path can trip the alarm.

SHOW: Errata card (kind): the runbook's "A bad image never takes traffic" (`README.md:289`) with the fix "a bad image
that passes `/health` takes 5 % for 3 min, then 100 % for 3 min; it is rolled back only if requests fail while the
alarm watches". A mini track: YELLOW "5 % · 3 min", ORANGE "100 % · 3 min" under the detector, then GREY dashed
"after: roll back by hand". (Replaces the brief's errata 13 wording "at most the canary's 5 %", which overpromised:
Codex review, 2026-12-01.)
SAY: So the runbook's line, a bad image never takes traffic, is not quite right. A bad image that passes its health check gets five percent of the traffic for three minutes, and then all of it for three more. The alarm rolls it back only if enough requests fail in that time. Wrong answers sent with a success code never trip it, and after those six minutes, rolling back is up to you.

SHOW: A GREY dashed box around tag → push → update → wait: "this box is what 'CD' means". "M3: run 6 times by hand
from the runbook · M5: a GitHub job on merge, once CI has AWS credentials (E11, E12)". Chip "`ci.yml`: builds 8
images, pushes none" (MEASURED).
SAY: Tag, push, update, wait. That loop is what people call C D, continuous deployment. In Milestone 3 it ran six times, by hand, from the runbook. Our C I builds images, but never pushes them. Episode eleven picks that up.

---

## S14 · Teardown: what goes, what stays — `s14_teardown.py` · `Teardown`

SHOW: Tracker lights `teardown`. The ribbon jumps to 11-26. A terminal types `aws ecs delete-express-gateway-service
--service-arn "$SVC"` (`README.md:422`; `$SVC` drawn as a name). TEAM NOTES (`docs/milestone4/design.md:248`).
SAY: November 26th. Milestone 3 had been graded, and one command switched the meter off: delete express gateway service.

SHOW: The building dissolves piece by piece, each getting the RED "deleted 11-26" stamp: the task, the ALB, the URL,
the IPv4 coins, the target group, the security groups (PURPLE INFERRED: Express removes what it built). The taxi meter
stops.
SAY: The building came down: the task, the load balancer, the address and its public IPs. And the taxi meter stopped.

SHOW: What stays lit: the ECR shelf with five crates (a GOLD piggy-bank coin "cents a month"), the secret's locker
(coin, "E9"), the diary (chip "30-day retention"; PURPLE "survived?"), three team alarms (PURPLE, "E10").
SAY: Some things stayed. The shelf, with its five boxes, because they cost cents a month and Milestone 5 will need them. Probably the key's locker and the diary too; episodes nine and ten check.

SHOW: The laptop: `just ui-cloud` → RED "fails to connect" (`README.md:186-189`). A last GREY card: "M5 recreates it
from the runbook" with a PURPLE checklist chip "fix the stale lines first (E9)".
SAY: On your laptop, just u i cloud now fails to connect: the address it points to is gone. Milestone 5 can recreate the service from the runbook, after fixing a few stale lines.

---

## S15 · The Kubernetes we didn't use — `s15_rosetta.py` · `RosettaStone`

SHOW: Tracker replaced by a single GREY label "the road not taken". A card: "Kubernetes: 0 files in our repository ·
0 `eks:` permissions" (MEASURED `git grep -c`, `grep -c '"eks:'`).
SAY: Now, the Kubernetes we didn't use. Said plainly first: nothing in our repository uses Kubernetes. Here is what stood in for it.

SHOW: Left, small and GREY dashed: L22's cheese-app cluster (control plane box "run by Google", two worker nodes,
Pods, a Deployment card, a Service, an Ingress). Right, small: our ECS picture (desk, service card, one dashed
microVM, ALB). Course-version chip "AC215 L22 · 03:05 Inside a cluster".
SAY: Kubernetes is the open-source orchestrator. It makes the same promise as ECS: keep what I declared running. It just has its own words, and many more knobs. In lecture twenty-two, you watched Google run the brain, called the control plane, while your cluster's worker nodes ran the pods.

SHOW: V-T `RosettaStone`: a stone tablet in two columns, "Kubernetes (L22 on GKE)" GREY dashed and "ECS Express (our
retrieve)" ORANGE/BLUE. Rows engrave one at a time, each flashing the matching parts of both pictures: Pod ↔ Task ·
Deployment ↔ Service · manifest YAML ↔ task definition (`express-service.json`) · Service `LoadBalancer` / Ingress ↔
ALB + target group. PURPLE INFERRED tag on the tablet ("the mapping is our reading").
SAY: Line the two up, and our project translates almost word for word. A pod is a task. A deployment is our service. The YAML manifest is our JSON file. And the ingress is the load balancer Express built.

SHOW: More rows: liveness / readiness probe ↔ `/health` · HPA ↔ `scalingTarget` 1/1 · Secret ↔ Secrets Manager +
execution role · `kubectl apply` ↔ `aws ecs create-express-gateway-service`.
SAY: A health probe is our slash health. The horizontal pod autoscaler is our scaling target, pinned at one. A Kubernetes secret is Secrets Manager plus the stage hand's hat. And kubectl apply is our one create command.

SHOW: The last two rows, emphasised: Node (a VM you see) ↔ — (Fargate hides it) · control plane (Google runs it, you
pay a fee) ↔ ECS itself (AWS runs it, no cluster fee). A final row across both columns: "desired state, kept by a
loop" with the `OrchestratorDesk` loop icon on each side.
SAY: The big difference is at the bottom. In Kubernetes you can see the nodes, the machines your pods run on. With Fargate there are none to see. And the brain: a managed Kubernetes charges a fee for its control plane, while ECS runs its brain with no cluster fee. Underneath, both share one idea: desired state, kept by a loop.

SHOW: Ponder setup card: "M5: web, retrieve and the voice agent in the cloud, deploy-on-merge".
SAY: So here's a question for Milestone 5, which wants web, retrieve and the voice agent all in the cloud, deployed on every merge.
PONDER(8 s, "M5 wants web, retrieve and the voice agent in the cloud, deploy-on-merge.\nOne thing that would make Kubernetes pay off,\nand one that still argues for ECS Express?")

SHOW: Answer card, two columns. "Kubernetes pays off": several services sharing one cluster's nodes · one manifest
style for all · portable to GKE. "Still ECS Express": no control plane to run, patch and pay for (PURPLE: EKS ≈
$0.10/h ≈ $2.40/day before a single node, AWS list price, not in the repo) · no `eks:` in our badge (MEASURED 0) · the
runbook already works. Closing strip: "one stateless service · no `eks:` · a control plane we'd pay for".
SAY: Kubernetes starts to pay off when several services share one cluster's machines, with one manifest style for all of them, portable to another cloud. ECS Express still wins on what you don't have to run: no control plane to patch and pay for, about two dollars forty a day on AWS's Kubernetes before a single machine. Our team badge has no Kubernetes permissions at all, and the runbook already works. One stateless service, no permissions, and a brain we'd pay for: that's why not Kubernetes.

---

## S16 · Roads not taken — `s16_roads.py` · `RoadsNotTaken`

SHOW: Season 1 E1 S06's card for two seconds: "SOW: GCP (Cloud Run, Vertex AI) · built: AWS". Then the L14 2×2 (what
you hand over: file / container × who runs the machine: you / the platform). Course-version chip "AC215 L14 · 01:17
One app, four ways to deploy it".
SAY: The project's first plan named Google Cloud: Cloud Run and Vertex AI. What we built is on AWS. Lecture fourteen sorted deployment options in a two-by-two: what you hand over, and who runs the machine. Cloud Run sits in the cell where you hand over a container, and the platform runs it. ECS Express lands in the same cell.

SHOW: App Runner lands in that cell too and gets a RED stamp "closed to new customers" (TEAM NOTES
`docs/milestone3/iam/m3-request/README.md:18-20`). One difference line under the cell: "scale to zero: Cloud Run ✓ ·
ECS Express ✗ (≈ $6/day idle)".
SAY: AWS's closest match to Cloud Run was App Runner. It no longer takes new customers, and AWS points people to ECS Express instead, so that's what we used. It behaves like Cloud Run where it matters: hand over an image, get an HTTPS address. And it differs where it cost us. Cloud Run can scale to zero. ECS Express can't.

SHOW: The calendar: 11-11 → 11-26 drawn as a bar, the idle days after grading shaded. "Cloud Run: ≈ $0 for idle ·
ECS Express: ≈ $79–92 for the whole run" (PURPLE INFERRED: teardown hour and grading-day traffic unknown; E10 owns the
total). A small strip: "our badge: `ecs:*` on `default` and `ac215-*` · no `eks:`" (Sids `CourseEcs`,
`EcsAccountLevel`, suffixes only; MEASURED 0).
SAY: The service ran from November 11th to the 26th, mostly idle after grading. On Cloud Run, those idle days would have cost almost nothing. On ECS Express, the whole run came to roughly eighty to ninety dollars, by our arithmetic. Episode ten checks it against the bill.

SHOW: A last GREY dashed card: L20's Pulumi, "infrastructure-as-code: the road not taken; we have one JSON file and
the AWS CLI" (course-version chip "AC215 L20 · 13:30").
SAY: One more road not taken: infrastructure as code, like Pulumi in lecture twenty. We have one JSON file and the AWS command line instead.

---

## S17 · How many microservices? and recap — `s17_recap.py` · `LadderTopRecap`

SHOW: Tracker label "recap". `LadderTop`: E6's ladder as a column: process → container → VM → Docker Desktop's VM →
**Fargate task: one container in its own tiny VM** (dashed ORANGE, PURPLE INFERRED; footnote "AWS has said Fargate
tasks run in Firecracker microVMs; not checked for ours").
SAY: Back to episode six's ladder: a process, a container, a virtual machine, and Docker Desktop's hidden one. Fargate adds the last rung: one container in its own tiny virtual machine.

SHOW: Three stacked trays: "on AWS: 1" (retrieve, with the LIBRARY reranker inside) · "on the laptop by default: 2"
(retrieve, web) · "in Compose: 9 services from 8 images". A ring of ORANGE "services we call, not run" around the
AWS tray: Bedrock KB · Nova Sonic · S3 · ECR · Secrets Manager · CloudWatch · SageMaker. M4 stamp: the AWS tray
empties ("deleted 11-26; M4 adds no AWS"). M5 stamp: a dashed outline "recreate".
SAY: So, how many microservices did we run in the cloud? One. Retrieve, with the reranker inside it as a library. Everything else on AWS is a service we call, not one we run. The voice agent and the web page never ran there. And since November 26th, nothing does.

SHOW: The errata strip scrolls once (BRIEF "Errata", items 1–4, 6, 9, 13 as short chips). Then a 15-second "If the TF
asks" card (M4 due 12-01): #7 "Where is your cloud deployment?" → "M3: one container (retrieve + reranker) on ECS
Express / Fargate, 4 vCPU / 8 GB, ≈ $6/day; deleted 11-26 because M4 runs everything locally with `just demo`; M5
recreates it from the runbook." #8 "Why no Kubernetes?" → "One stateless service, no EKS permissions; ECS gave us a
desired count, canary deploys and a load balancer without a control plane to run."
SAY: If a teaching fellow asks where your cloud deployment is: in Milestone 3, one container, retrieve with the reranker, ran on ECS Express and Fargate, at four vee CPUs and eight gigabytes, for about six dollars a day. It was deleted on November 26th, because Milestone 4 runs everything locally, and Milestone 5 recreates it from the runbook. And if they ask why not Kubernetes: one stateless service, and no permissions for it. ECS gave us a desired count, canary deploys and a load balancer, with no control plane to run.

SHOW: The "Test yourself" card (BRIEF "Recap", nine questions; a line under it "answers and hands-on exercises:
exercises.md, in this episode's folder"); chips "see E9" (the
request through the receptionist, the three hats, the locker), "see E10" (the diary, the alarm, the bill), "see E11"
(CI builds, never pushes). Fade all.
SAY: Before the next episode, pause and test yourself with the questions on screen. You now know the shelf, the standing order, the taxi and the building. Next time, we send one real request through it.
