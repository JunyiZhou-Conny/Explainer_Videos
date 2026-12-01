# Brief · CareOneX S2 E6 — One line of code: how does an edit in `src/` end up as a box on your laptop, and why does one command now start only two of nine?

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E6"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates), `docs/STYLE_GUIDE.md`.
Facts: the season digests `containers-local` (all), `app-retrieve-pipeline` §6–7, `cicd-testing` §8, `app-web` §10,
`history` §1.3 and §5.1 row 2b, and the CareOneX repository at **`milestone4` @ `b75a300`** (2026-11-28, "Merge pull
request #26"). Every on-screen fact is in **SOURCES** below with its tag.

**This episode explains Conny's own graded work.** Milestone 4 deliverable 2b ("containerized, one command, no
configuration") is workstream 3, owner Conny (`docs/milestone4/team-tasks/3-one-command-mock-mode.md:3`;
`README.md:224`), and the four commits that built it are authored by Conny's account (`3fa3d40`, `49d9253`,
`e1c28af` on 11-23; `07349cc` on 11-26). The framing everywhere is **"you shipped this; here is what it does"**. The
older half (the Dockerfiles, Compose, the pipeline containers, `just run`'s `--no-deps`) is Nadir's work from
October; say so plainly.

**Where the season plan, the digests, the team docs and the code disagree, the code (and a measurement) wins; say the
difference on screen, kindly.** Measurements added for this brief on 2026-11-30 (tag MEASURED), all offline on a
read-only checkout with Docker Compose v5.7.1 and no Docker daemon, no AWS: `docker compose config` per profile and
for the mock override (script `checks/compose_facts.sh`), the depends-on chain and image list from the rendered JSON,
lockfile line counts (`wc -l`), the mock answer's scores (script `checks/mock_scores.py`, which re-computes
`mock.search`'s formula), and greps.

| topic | season plan / digests / team docs | what the code or a measurement says (use this) |
| --- | --- | --- |
| The hook's near-miss | SEASON2: "plain `docker compose up` would have started **six pipeline jobs**" | Worse: before `3fa3d40` **all nine** services had no profile, so plain `up` started the six jobs **and** the `voice` smoke test, which sends a recorded question to Nova Sonic (billed). READ IN CODE `git show 3fa3d40^:docker-compose.yml` (no `profiles:` anywhere; `voice:` at line 102, ENTRYPOINT `careonex-voice-smoke`). The workstream guide names only the pipeline (`3-one-command-mock-mode.md:26`). Say "six jobs and a Nova call". **Whose money?** Credentials come only from the host's `~/.aws` mount (`docker-compose.yml:7-9, 19-24`: "Nothing is baked into images"), so for a **grader** with no AWS sign-in those seven containers simply fail at their first AWS call (a bad first impression, no bill); only a **signed-in teammate's** laptop would have written to S3 and paid for an ingestion and a Nova call. READ IN CODE |
| Who built what | SEASON2: "Both fixes are Conny's" | True for profiles, the `web` health check and `127.0.0.1` on retrieve (`3fa3d40`, `49d9253`). **Not** for `just run`'s `--no-deps` and its "raced" comment: those are Nadir's, since 10-19 (`bd8d8ce`, a root commit merged into `milestone4`; the validate step `c3eb863`, same day). Before that, `run` used `docker compose up --abort-on-container-exit` (10-04 `c7aa75f` Makefile, 10-10 `23cde75` justfile), the very approach the comment says "raced". Conny's `3fa3d40` added `--no-deps` to `status`, `whoami`, `snapshot` and `--profile` everywhere. The retrieve health check and `depends_on` are Nadir's too: health check and `service_healthy` (for the old `voice` service) 10-04 (`56d9958`); web's `service_healthy` 10-19 (`804cb13`). READ IN CODE (`git log --all -S`) |
| `web` was already safe | hook: "M2 `0.0.0.0:8080` → M4 `127.0.0.1:8080`" | Only **retrieve** changed. `web` was on `127.0.0.1:8765` since 10-19 (`804cb13`); the M2 snapshot shows both facts (`docs/milestone2/running-instances.md:6-7`). The M2 snapshot also shows retrieve already `(healthy)` and `web` **without** `(healthy)`: that second difference is `49d9253`. TEAM NOTES + READ IN CODE |
| "red, red, green" on the `up --wait` timeline | SEASON2 diagram list | Docker's first health probe runs one `interval` (5 s) after the container starts; uvicorn is listening within about a second, so the first probe is **most likely already green** for both services (INFERRED from the 5 s interval and the lazy AWS client). `start_period: 10s` on `web` is a grace period (failures don't count), not a delay. Draw the probes, colour them from capture L4-e (`docker inspect … .State.Health.Log`); draft = green on the first probe. The ≈ 16 s total is TEAM NOTES (`49d9253` message) |
| "retrieve as PID 1" | SEASON2 capture: `docker compose exec retrieve python -c "import os;print(os.getpid(), os.getuid())"` | `exec` starts a **new** process beside PID 1, so `getpid()` prints a small number that is not 1 (INFERRED from how `exec` works). Show PID 1 with `docker compose exec retrieve sh -c 'tr "\0" " " < /proc/1/cmdline'` and contrast with `docker compose top retrieve` (the same process under a large host-side PID). `getuid()` → 1000 stays right (`USER app`, `src/retrieve/Dockerfile:16-17`) |
| "a timed rebuild before and after touching one `.py` file" | SEASON2 live capture | BuildKit decides "changed?" by **file content**, not timestamps, so `touch` alone should rebuild nothing (INFERRED from BuildKit's content checksums; exercise 4 settles it). The capture must make a **real one-line edit** (the running example) and then `git checkout --` it |
| Pipeline order | `design.md:297`: "`depends_on` keeps the order (`service_completed_successfully` for the pipeline …)" | `just run` passes `--no-deps` on every step, so the **justfile's line order** orders the pipeline (`justfile:40-46`, comment `:37-39`). `depends_on` orders only `docker compose --profile pipeline up` and a `run` without `--no-deps`. Season errata C6 |
| How many containers | `README.md:59` "The eight containers"; digests "9 services" | **9 Compose services from 8 images** (`ingest` has no `build:` and reuses `careonex/data:local`); **2 start by default** (`retrieve`, `web`); `just smoke` adds a third (`voice-smoke`, which exits); **one of our services ever ran on AWS**: retrieve, as the heavier deploy image (`deploy/retrieve/Dockerfile`: `FROM careonex/retrieve:cross-encoder` plus a baked model; E8), not `careonex/retrieve:local`. Our reranker *training script* also ran on AWS, inside AWS's own PyTorch container (E7). MEASURED (`checks/compose_facts.sh`: "distinct images: 8"). Season errata C7 |
| "pinned" base image | `README.md:69` "pinned python:3.12-slim" | A **tag** (`FROM python:3.12-slim`), pinned to the 3.12 line, not to one exact image (a digest `@sha256:…`); `uv:0.12` likewise. INFERRED from the tag form; settle with `docker image inspect python:3.12-slim --format '{{index .RepoDigests 0}}'` on two dates |
| The fixture WAV | SEASON2: "which is why the fake caller *reads a script*" | **The causal chain is the other way round.** The fake follows a script because without Nova nothing turns audio into words: it never decodes audio, it counts bytes and, after half a second of *any* sound, reads its script (`fake.py:1-6, 19-20, 51-54`). In `just demo` the audio comes from the browser mic, not a WAV, so the WAV could not help even if it were in the image. That `question.wav` is *not* in web's image is a **build-context** lesson (`src/.dockerignore`), not the reason for the script. (The WAV also holds a different question, `smoke.py:3-4`; keep that for E11's hook, don't say it here.) READ IN CODE |
| Where `CAREONEX_MOCK` appears | "set in exactly one place" | `grep` finds it in three files: `docker-compose.mock.yml:13, 18, 25` (sets it), `.env.example:63` (a comment saying it is **not** set there) and `ci.yml:3` (a comment). Set in exactly one: true. MEASURED |
| "Nova 2 Sonic" | `docker-compose.yml:112` comment | Default is Nova 2.5 Sonic: `NOVA_SONIC_MODEL_ID` default `amazon.nova-2-5-sonic` (`docker-compose.yml:149`). Also two services numbered "7" (`:93`, `:112`). Season errata C8 |
| Mock reply's `search_mode` | — | In mock mode the reply always says `"baseline"` and `"rerank_mode": "none"`, whatever the request asked: `app.py:141` passes only `query, top_k, program`; the defaults are `retriever.py:57, 63`. READ IN CODE |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply (season 1 E2 and E6; AC215 L5). She knows *what* chunk and kb-sync do to a document. This episode is
  about the **boxes** they run in, never about chunking itself.
- She has typed `just up` and `just demo` and seen "healthy". She produced the AC215 videos, so she has *seen* the
  generic theory: a rented VM and `uv sync` (L1), a Dockerfile line by line, image / layer / container / registry and
  the layer cache (L2), "the bucket is the message bus" (L3), ports and Compose (L4), `uv` + `just` (L9). What she
  lacks is the map from those words to **our** files.
- From earlier season-2 episodes (if watched): E1's five network words and the café fence; E2's "one folder per
  service"; E5's `~/.aws` mount tunnel.

What she finds murky (her words: "dockers, containers virtualization … ecs, ecr, fargate, networking … I don't fully
understand what we are doing actually" for Milestone 4): what a container *is* compared to a VM; what our
"microservices" are; why there are nine of something and two of something else; what `just up` and `just demo`
actually do between pressing Enter and "healthy".

**The belief to break, gently:** "a container is a small virtual machine, and our app is nine microservices
talking to each other". A container is **an ordinary process behind walls**, sharing one Linux kernel; our app is
**two long-running services** (one of which hosts the voice agent as a library), **six one-shot jobs** that never talk
to each other except through an S3 bucket, and **one test**.

**The second belief to break:** "Milestone 4 is a new technology". M4 changed no Dockerfile pattern; it changed
**which containers start, when they count as ready, who can reach them, and whether AWS is needed at all**. That is
her workstream, and it is the reason a stranger with no AWS account can see a working page in about 15 seconds.

**After the video, Conny can:**
1. **Climb the virtualization ladder**: process → container (namespaces as walls, cgroups as meters, one shared
   kernel) → VM (its own kernel) → the hidden Linux VM under Docker Desktop on a Mac (why "give Docker Desktop at least
   4 GB") → the Fargate microVM (INFERRED; finished in E8). Answer "is a container a small VM?" correctly: no — but on
   a Mac all our containers live inside one small VM.
2. **Read any of our Dockerfiles line by line** — `python:3.12-slim`, the borrowed `uv` binary, dependencies before
   code, the two `uv sync` lines, the non-root `app` user (uid 1000), ENTRYPOINT vs CMD — and **predict which layers
   rebuild** after an edit, including why `web` is the exception (no dependency-only layer).
3. Tell the **wish list** (`pyproject.toml`) from the **receipt** (`uv.lock`; 11 lockfiles, 12,458 lines, MEASURED),
   say what `--frozen` guarantees and what CI's `uv lock --check` catches, and say why each service has its own.
4. Explain **build context** and `.dockerignore`: why `web` builds from `src/`, and why `question.wav` is in the
   `voice-smoke` image but not in `web`'s. (Separately: mock mode's fake caller follows a script because without Nova
   nothing turns speech into words; it waits for half a second of any sound.)
5. **Answer "what microservices do we have?"** in one breath: six one-shot batch jobs (the pipeline), two
   long-running services (`retrieve`, and `web`, which carries the voice agent as a library), one smoke test; 9
   Compose services from 8 images; 2 run by default; the reranker is a library inside retrieve; one of our services
   ever ran on AWS (retrieve, as a heavier deploy image, E8), and our training script ran there inside AWS's own
   container (E7). Give the textbook meaning first: two long-running services that talk over HTTP, plus a
   containerized batch pipeline.
6. Explain the pipeline as **six runners passing a baton through S3 prefixes**, and why `just run` uses
   `--no-deps`.
7. **Read `docker-compose.yml`**: anchors (`&`, `*`, `<<:`), `${VAR:-default}`, profiles (2 / 8 / 3 / 9 services for
   none / pipeline / smoke / `*`, MEASURED), `depends_on` conditions, health checks, service DNS, the publish rule,
   volumes (`~/.aws` read-write; `./data` → intakes).
8. Say why **every `${…}` in the base and mock files has a `:-` fallback**: that is what "no configuration" in
   deliverable 2b means (`:?` appears only in the optional cloud and cross-encoder sheets).
9. **Narrate `just up` second by second** (host `sts` check → build → network → retrieve healthy → `web` starts →
   `web` healthy → `--wait` returns, ≈ 16 s) and say why "healthy" does not mean "AWS works".
10. **Explain `just demo`**: the mock override file, `CAREONEX_MOCK=1` set in exactly one place, two locks on the
   no-AWS door (`volumes: !reset []` and `config.session()` raising), what stays real and what is fake; and that
   override files stack (later wins; the cloud and cross-encoder sheets are named only, E8/E7 own them).

---

## The hook (S01)

Two near-misses, both closed on **2026-11-23** in commits authored by Conny (the M2 snapshot and the old compose
file are TEAM NOTES / READ IN CODE; today's rule is MEASURED in the rendered config). The hook **leads with the
profiles near-miss**; E1 ch.3 already told the `0.0.0.0` story with the same two `ps` lines, so here it is a short
"who changed it" chip, not a re-teach.

1. **The first command.** A grader clones the repo and types the most natural thing in the world: `docker compose up`.
   Until `3fa3d40`, that started **all nine services**. What happened next depends on **whose laptop** it is,
   because AWS credentials come only from the host's `~/.aws` mount (`docker-compose.yml:7-9, 19-24`: "Nothing is
   baked into images"):
   - **A grader** (no AWS sign-in): nine containers start, the six jobs and the `voice` smoke test fail at their first
     AWS call with credential errors. No bill, but a bad first impression.
   - **A signed-in teammate**: `data` creates or checks a bucket, `ingest` downloads 25 sources into S3, `extract`,
     `chunk`, `validate`, then `kb-sync` starts a **billed Bedrock ingestion job** (Titan embeddings) — and the
     `voice` smoke test sends a recorded question to **Nova Sonic** (billed).

   Today the same command starts two services, and neither calls AWS until someone asks a question.
2. **One number (a ~5-second chip: "E1 told you why; here is who changed it").** Two lines of `docker compose ps`, a
   month apart:

   ```
   M2, 2026-10-20 (captured):         retrieve  careonex/retrieve:local  Up 6 minutes (healthy)  0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp
                                      web       careonex/web:local       Up 6 minutes            127.0.0.1:8765->8765/tcp
   M4 (illustration until L4-b):      retrieve  …  (healthy)  127.0.0.1:8080->8080/tcp
                                      web       …  (healthy)  127.0.0.1:8765->8765/tcp
   ```

   The M4 rows are labelled `illustration` on screen: the ports are MEASURED from the rendered config; "(healthy)" is
   TEAM NOTES (`49d9253` message: "both services (healthy) on 127.0.0.1"); capture L4-b replaces them with a real
   capture. `0.0.0.0` → `127.0.0.1` on retrieve (`49d9253`), and `web` gained `(healthy)`.

Card: *"Same code. Same Dockerfiles. One file changed. Why did `docker compose up` stop failing for graders and
spending for us?"* Then the promise: follow **one line of code** from your editor into a layer, an image, a
container, a network and a door on your laptop; and leave able to answer the TF's question "what are your
microservices?" without hesitating.

---

## Prerequisites and links

| Before E6 | Why |
| --- | --- |
| **S2 E0** (the map) | the milestone ribbon; "two containers on the laptop, only retrieve ever on AWS" (E6 makes it precise: one *service* ever on AWS, as a heavier deploy image; the training script also ran there, E7) |
| **S2 E1** (three addresses) | process, port, `127.0.0.1` vs `0.0.0.0`, the publish rule, "a name is not localhost", the café fence. Ch.10 here is a callback, not a re-teach |
| **S2 E2** (21,154 lines) | "one folder per service" (`Dockerfile`, `pyproject.toml`, `uv.lock`, README, `tests/`); E2 forward-pointed "why one container per step" here |
| Optional: **S2 E5** (one badge) | the `~/.aws` mount tunnel and why it is read-write; here it is one sentence |
| Season 1 **E0 S04, S07, S09** (published) | env vars as sticky notes; `$env:HOME` and the `~/.aws` mount; the "frozen lunch box" and "numbered door". Reused with a "still true" badge; S09's `"8080:8080"` gets the then-vs-now strip |
| Season 1 **E2** (published) | the RAG mechanics of the pipeline steps; linked from ch.8, not redone |

**Course version (GREY tags; the generic theory is linked, not re-taught):**
- AC215 **L1** `ac215-l01-vms-venvs`: 03:34 "Renting a computer: the VM" (the ladder's VM rung); 20:37 "uv sync:
  resolve, lock, install" (wish list vs receipt).
- AC215 **L2** `ac215-l02-containers-1`: 01:22 "Image, layer, container, registry"; 05:09–12:30 the Dockerfile steps
  (FROM, ENTRYPOINT, uv, CMD); 18:47 "The layer cache"; 22:46 "Platforms: arm64 vs amd64" (one sentence here, E8 owns
  it).
- AC215 **L3** `ac215-l03-mega-pipeline`: 01:19 "The bucket is the message bus" (our pipeline is mega-pipeline with
  six steps); 11:29 "Run: a window into your laptop" (bind mounts); 27:12 "Keep the key out of the image".
- AC215 **L4** `ac215-l04-flexible-workflow-ports`: 18:40 "Two little computers, one network"; 21:43 "Send a message:
  ports on the wire"; 22:56 "Who can reach whom"; 27:44 "Compose: the same app, declared".
- AC215 **L9** `ac215-l09-ci-testing`: 18:11 "Guest lecture: uv, just, and two failing tests" (our toolchain).
- AC215 **L10** `ac215-l10-cloud-connect`: 17:46 "a name is not localhost".

**Prepares:** E8 (the image goes on a shelf, ECR, and into a rented microVM, Fargate; V-F and V-G are reused), E11
(CI builds the same 8 images with `buildx bake` and drives `just demo` in a browser), E12 (`git clone && just demo`
for a stranger).

---

## Length and parts

~35 minutes final. Narration **~4,620 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm) ≈ 26.6 narration minutes;
× 1.3 for terminals, set-piece builds and ponder timers ≈ 34–35 minutes. Word budgets per scene are targets (±15 %).

- **Part 1 = S01–S08, "From a file to a box"** (~2,230 words, ~17 min): the hook, the virtualization ladder, a
  Dockerfile line by line, layers and the cache, wish list and receipt, build context.
- **Part 2 = S09–S16, "From boxes to one command"** (~2,390 words, ~18 min), **stamped M4 and watchable on its own**
  (it is in the M4 fast track: E0 → E6 Part 2 → E3 → E11 → E12, ≈ 2 h 10 min, which skips E1 and Part 1): our microservices, the pipeline relay, the compose
  file, profiles, ports/names/mounts, `just up` second by second, `just demo`, recap.

The cut is the episode's own seam: Part 1 ends when **one image** exists; Part 2 starts when **many boxes** must be
started together. Part 1 ends on a clean frame: eight GREEN crates on a shelf labelled `careonex/*:local`, one of them
glowing (the running example's `retrieve`), and the parked question *"Eight images. Nine services. Which two start
when a stranger types one command?"* Part 2 opens with a **~40-second "previously" of four cards**, because the fast
track skips both E1 and Part 1 and Part 2 leans on all four: (1) a container is a walled process; (2) an image is a
stack of layers, and your code is baked in (edit → rebuild → new container); (3) ENTRYPOINT + Compose's `command:` =
one image, two services (`data` / `ingest`); (4) the publish rule `127.0.0.1:8080:8080` with the café fence.

**Split rule (pre-agreed in the season plan):** if the script passes 4,700 words, Part 2 becomes its own episode
("One command for a stranger") and Part 1 is trimmed to ~2,000 words with S08's two-image demo kept.

---

## Colours (season table, applied)

| meaning here | colour / shape |
| --- | --- |
| our containers (`retrieve`, `web`, the six jobs, `voice-smoke`) | BLUE rounded box, tag "CONTAINER" |
| a library inside a container: the voice agent in `web`, the reranker in `retrieve` | lighter BLUE box *nested inside*, tag "LIBRARY" (never its own CONTAINER tag) |
| the walls of a container (namespaces) / its meter (cgroups) | BLUE outline thickening into a wall; a small GOLD-free WHITE meter dial (cgroups are not money) |
| the kernel (the shared foundation) | WHITE slab under the building, labelled "Linux kernel" |
| a VM (own kernel) | GREY house with its own WHITE foundation; Docker Desktop's VM = a dashed GREY outline around the building, on a "macOS" ground |
| the Fargate microVM (preview only) | dashed ORANGE outline around one BLUE box, "FARGATE TASK", PURPLE INFERRED tag |
| images, layers, lockfiles, the S3 prefixes, `mock_corpus.json`, `./data` | GREEN: a layer is a GREEN slab; an image a GREEN crate with a tag sticky note; prefixes `raw/ text/ chunks/` as GREEN labels |
| AWS managed pieces (S3, Bedrock KB, Titan, Nova Sonic, STS) | ORANGE boxes with an "AWS" tag; faked ones dashed ORANGE with "FAKE" |
| the laptop, the terminal, the host's `~/.aws` | GREY (kit `laptop()`, `terminal()`) |
| ports, the publish rule, service DNS names, the Compose network | PINK: a port is a numbered door on a box's edge; `127.0.0.1` is the laptop's inside door; `retrieve:8080` a PINK name tag |
| the request in flight (the season's question) | YELLOW token on a PINK arrow |
| health probes | small WHITE heartbeat ticks; a failed probe RED, a passed one WHITE with a ✓ |
| profiles | WHITE light switches; a card lit = will start |
| override files | transparent sheets (the overridden service's colour at 30 %), stacked left to right |
| money (billed calls the old `docker compose up` would have made) | GOLD coins on the ORANGE boxes |
| errors, near-misses, stale doc lines | RED |
| INFERRED | PURPLE filled tag with a note |
| people (Conny, Nadir; the café stranger) | WHITE glyphs; on the calendar ribbon only: Nadir GOLD, Junyi `#9FB4FF` |

Never TEAL for containers (Marco's lane colour). Code panels use the kit's `code_panel()`; the highlighted line of a
Dockerfile is YELLOW-underlined.

---

## Running example

- **The one line.** In `src/retrieve/careonex_retrieve/app.py:84`, the `"about"` text that `GET /` returns
  ("Retrieval API of the CareOneX voice agent: …"). Editing it is harmless, visible with one free `curl`, and changes
  the content of exactly one layer (`COPY careonex_retrieve`); that layer and the two above it (the project `uv sync`,
  `useradd … chown`; `src/retrieve/Dockerfile:13-16`) rebuild, the dependency install stays CACHED. Part 1 follows it: editor → build context → `COPY careonex_retrieve` layer → the
  `careonex/retrieve:local` image → a container → `127.0.0.1:8080` → `curl localhost:8080/`.
- **The layer contrast.** For the cache lesson (S06), the same edit is replayed on `src/chunk/careonex_chunk/chunker.py`
  (the real line `CHUNKER_VERSION = "6"`, `chunker.py:19`; the team bumped this line from 4 to 6 during M2), then on
  `src/chunk/uv.lock`, then on `src/web/static/app.js` (the exception).
- **The season's question** (YELLOW token): *"What is the income limit for MLTSS in New Jersey?"*, carried in Part 2 by
  the fake caller in `just demo` as one real HTTP call from `web` to `http://retrieve:8080/retrieve`; the mock answer's
  first passage is the curated "New Jersey home-care program limits for 2026" summary, "Income limit 2026: $2,982 per
  month for a single applicant" (MEASURED from `mock_corpus.json`).
- **The stranger**: a TF with Docker and no AWS account (Part 2's `just demo`), and the café stranger from E1 (the
  hook).
- **Placeholders**: `<TEAM_ACCOUNT_ID>` (the bucket is always `ac215-program-kb-<TEAM_ACCOUNT_ID>`), `<SERVICE_URL>`
  (the deleted cloud retrieve, in `docker-compose.cloud.yml`), `<KB_ID>`, `<project>_default` for the Compose network.

---

## Visual set pieces (the 3Blue1Brown part)

Class names for `scenes/common.py`; shared ones go to `careonex_kit.py` in the season toolkit PR (V-F, V-G and V-A are
season set pieces).

- **V-F · `ApartmentBuilding` (S02–S03; reused by E8).** Three panels that morph into each other, left to right.
  (1) **A process**: on a GREY laptop, a WHITE kernel slab; on it, loose BLUE dots (processes) all sharing one open
  floor: one file tree, one process list, one network card, one user. One dot is labelled `uvicorn … careonex_retrieve`.
  (2) **Containers**: walls rise around groups of dots, turning the floor into an apartment building on the *same*
  slab. Each apartment is a BLUE box `retrieve`, `web`, `chunk`. Inside `retrieve`, the dot is relabelled
  **PID 1**, a nameplate on the door says `app (uid 1000)`, the window shows its own file tree (`/app`, `/opt/venv`,
  `/data`) and its own network card with its own IP. Labels on the walls: "namespaces = walls (what you can see)";
  a small meter on each door: "cgroups = meter and breaker (how much CPU and memory)". Mechanism beat: zoom out of
  `retrieve` to the host's view — the *same* dot now has a large PID (e.g. `48213`, illustrative) on the open floor:
  "one process, two names" (capture L4-c makes the numbers real). (3) **VMs**: beside the building, three GREY houses,
  each with its own WHITE foundation "kernel", on a "hypervisor" ground. Then the twist: the camera pulls back from the
  building — it sits inside a dashed GREY house labelled **"Docker Desktop's Linux VM (4 GB)"** on a "macOS" ground.
  A memory bar on that house fills as containers start; at "4 GB" a RED "exit 137" flashes (README's
  troubleshooting row). Final beat (preview): one apartment is lifted out and set alone inside a dashed ORANGE outline
  "FARGATE TASK (microVM)", PURPLE INFERRED tag, chip "see E8".
- **`DockerfileReader` (S04–S05).** `src/data/Dockerfile` (36 lines) as a `code_panel()` on the left; on the right, an
  empty GREEN crate. Each instruction lights in turn and drops a GREEN slab into the crate (one slab per filesystem-
  changing instruction; ENV/USER/WORKDIR/ENTRYPOINT/CMD drop a thin WHITE "settings" strip instead — metadata, not
  files). Margin notes appear beside lines: line 2 "a tag, not a digest"; line 5 "borrow one file from another image";
  lines 14-17 "wish list in, receipt in, install the libraries only"; line 19 "now the code"; lines 25-28 "a person
  with no keys"; lines 35-36 "the program / its default argument". Then a second panel slides beside it: the chunk
  Dockerfile (14 lines), the same shape compressed, "six of the other seven follow this pattern; `web` is the
  exception (S06)".
- **V-G · `LayerStack` (S06; reused by E8).** The chunk image from its real 14 lines (`src/chunk/Dockerfile:1-14`),
  using the `DockerfileReader` convention (filesystem changes = GREEN slabs; ENV/WORKDIR/USER/ENTRYPOINT/CMD = thin
  WHITE settings strips). Bottom-up: slab `python:3.12-slim` · slab `COPY uv` · strip `ENV … / WORKDIR /app`
  (lines 4-5) · slab `COPY pyproject.toml uv.lock README.md` · slab `uv sync --no-install-project` (thickest,
  "≈ 30 packages") · slab `COPY careonex_chunk` · slab `uv sync` (installs the project) · slab `useradd app … chown`
  · strip `USER / ENV / ENTRYPOINT / CMD` (lines 11-14). Seven slabs, two strips. A YELLOW pencil edits
  `chunker.py:19`: a scanning line rises from the bottom; each slab it passes unchanged turns WHITE "CACHED"; at
  `COPY careonex_chunk` the slab turns RED-outlined "changed", and **every slab above it** rebuilds (ORANGE shimmer, a
  small clock per slab). Count on screen: **4 slabs + the lower strip CACHED; 3 slabs rebuilt** (`COPY careonex_chunk`,
  project `uv sync`, `useradd … chown`); the top strip re-applied. Second run: the pencil edits `uv.lock`; the break moves down to `COPY pyproject…`,
  so the thick `uv sync` slab rebuilds too (bigger clock). Third run, side by side: the **web** stack (`COPY voice`,
  `COPY web`, one `uv sync`): editing `src/web/static/app.js` breaks at `COPY web`, and the single `uv sync` slab is
  above it — it always reruns. A small tag on the uv cache mount: "re-runs, but doesn't re-download". A footnote card
  for `touch`: the pencil touches a file without changing it; the scan line passes; everything stays CACHED ("content,
  not timestamps"; PURPLE until exercise 4 confirms).
- **`ContextSpotlight` (S08).** The `src/` tree as a GREY file tree (folders `chunk/ data/ extract/ kb-sync/ reranker/
  retrieve/ validate/ voice/ web/`). Two spotlights from above: a **narrow** cone for `retrieve` (context
  `./src/retrieve`) and a **wide** cone for `web` (context `./src`). Inside the wide cone, `src/.dockerignore` acts as
  a stencil: every `tests/`, every `data/` folder (including the whole `src/data/` service) and every `*.wav` greys
  out. A third, narrow cone for `voice-smoke` (context `./src/voice`, its own `.dockerignore` without `*.wav`) lights
  `fixtures/question.wav`. The file `question.wav` is drawn twice: GREEN in the voice-smoke crate, a RED dashed outline
  "not here" in the web crate. Last beat is about the build context only: "same files, two images". (Why the fake
  caller follows a script is a separate point, said in S08: without Nova nothing turns speech into words.)
- **`ServiceTable` (S09).** Nine BLUE cards in three rows, by **kind**: row 1 "one-shot jobs (exit when done)" — `data`,
  `ingest`, `extract`, `chunk`, `validate`, `kb-sync`; row 2 "long-running services (wait for requests)" — `retrieve`
  (with a lighter-BLUE LIBRARY box inside: "reranker, off locally") and `web` (with LIBRARY "voice agent
  (`src/voice`)"); row 3 "test (runs, reports, exits)" — `voice-smoke`. Each card's corner: its image crate; `ingest`'s
  crate is a ghost of `data`'s with a link line ("same image, different `command`"). Counters animate: "9 services ·
  8 images · 2 by default · 1 service ever on AWS". The AWS one: `retrieve` gets a dashed ORANGE halo "M3, 11-11 →
  11-26, deleted · as a heavier deploy image" with a chip "see E7, E8" (E7: our training script also ran on AWS, in
  AWS's own container).
- **`PipelineRelay` (S10; season 1 E2's bucket reused).** A GREEN bucket `ac215-program-kb-<TEAM_ACCOUNT_ID>` along the
  bottom with five prefix trays: `raw/`, `text/`, `chunks/`, `config/`, and an ORANGE `vectors` box (S3 Vectors + KB)
  to the right. Six BLUE runners on a track above, in justfile order. Each runner wakes, reaches down to read a tray,
  writes the next tray, and **disappears** (exit 0, `--rm`). Runners never touch each other: no arrow between runners,
  only runner ↔ bucket ("the bucket is the message bus", AC215 L3 tag). `validate` writes only a GREY report card to
  `./data/<date>/` and touches no tray (warn-only). `kb-sync` hands `chunks/` to the ORANGE box, which embeds with
  Titan (GOLD coin) and writes `config/knowledge-base.json` back (the file retrieve later reads). Mechanism beat for
  the ponder: `docker compose run kb-sync status` *without* `--no-deps` — the depends-on chain lights backward
  (`validate` → `chunk` → `extract` → `ingest` → `data`), five ghost runners stand up and start running toward the
  bucket with GOLD coins; then `--no-deps` is typed and the ghosts fade, only `kb-sync status` reads one file.
- **`ProfileSwitchboard` (S12).** The nine `ServiceTable` cards on a dark board; four WHITE switches at the bottom:
  "no profile", `pipeline`, `smoke`, `*`. Each switch flips in turn; lit cards = `config --services` output (2 → 8 → 3 →
  9), with the real terminal line typed beside it. Before/after toggle: the board as it was on 11-22 (no switches at
  all; all nine cards lit; GOLD coins on `data`…`kb-sync` and `voice`), then 11-23 (`3fa3d40`, Conny's lane on the
  ribbon) — the switches appear and seven cards go dark.
- **V-A · `RequestTrace`, the laptop variant `LaptopAtUp` (S13–S14).** GREY laptop frame. Inside: the PINK-bordered
  box "Compose network `<project>_default`" with `retrieve` (door 8080) and `web` (door 8765), and around it the
  dashed GREY outline from S03, "Docker Desktop's Linux VM". The laptop's own edge (macOS) has two PINK doors:
  `127.0.0.1:8080` and `127.0.0.1:8765`; each is carried across the VM outline by a small PINK "Docker Desktop port
  forwarder" on the macOS side, then to the container doors (publish rules). PURPLE INFERRED tag on the forwarder
  (settle: `lsof -iTCP:8080 -sTCP:LISTEN` on the Mac shows a Docker process, not python). The two folders cross the
  same outline through a GREY "file sharing" band. Browser tab
  (WHITE) → `127.0.0.1:8765` → `web`; inside, `web` → PINK name-tag lookup "retrieve → 172.x.x.x (Docker DNS)" →
  `retrieve:8080`; a ghost arrow from `web` to `localhost:8080` loops back into `web` itself and ends at a closed door.
  The café stranger outside the laptop: an arrow bounces off the laptop wall. Two GREY folders at the laptop's edge,
  `~/.aws` and `./data`, with tunnels into both containers: `~/.aws` labelled "rw: token refresh", `./data` labelled
  "/data: intakes, reports". Outside the laptop, ORANGE boxes "Bedrock KB", "Nova Sonic", "STS" — connected by dashed
  lines that stay **dark** until "first call" (S14's point).
- **`UpWaitTimeline` (S14).** A horizontal time axis 0 → 16 s under `LaptopAtUp`. Bars: "host: `aws sts
  get-caller-identity`" (≈ 1 s; a WHITE badge ✓) · "build: CACHED ×2" · "network created" · "retrieve: start → uvicorn
  listening" · probe ticks every 5 s on retrieve's lane (WHITE ✓ when 200) · "web: waiting for `service_healthy`" (a
  GREY hold bar that releases at retrieve's first ✓) · "web: start" · a translucent `start_period 10s` band (labelled
  "grace, not delay") · web probe ticks · "`--wait` returns" with the three echo lines. A separate lane, dark until the
  end: "first AWS call" — lit only when someone asks a question. Probe colours from capture L4-e (draft: ✓ on first
  probe; see conflict table).
- **`OverlaySheets` (S15).** `docker-compose.yml` as an opaque card; one transparent sheet slides over it from the
  right: `docker-compose.mock.yml` (sets `CAREONEX_MOCK`, `fake`, `rerank none`, and a RED eraser over the `volumes:`
  lines — `!reset []`). "Later files win" shown by a key highlighted on the top sheet replacing the one below. Two
  more sheets appear only as small dashed cards at the edge, unexplained: "cloud sheet — deleted 11-26, see E8" and
  "cross-encoder sheet — see E7/E8" (their content is those episodes' hooks). Then a split screen
  `just up` | `just demo`: the same two BLUE boxes; on the demo side the ORANGE boxes turn dashed "FAKE"
  (`mock_corpus.json`, 14 passages; a scripted caller), the `~/.aws` tunnel is bricked up (lock 1), and inside
  `retrieve` a tripwire across the door to AWS: `config.session()` → RED `RuntimeError` (lock 2).

## Journey tracker (top strip)

Part 1, the line's journey (current hop lit): **editor → build context → layer → image → container → network → door →
`curl`**. Part 2, the command's journey: **`just up` → sign-in check → build → network → retrieve healthy → web
healthy → page**. In S15 the strip swaps "sign-in check" for "mock sheet".

---

## Scene plan

Each scene: **SHOW** (what is on screen, precise enough for a Manim author), **SAY (intent)** (the narration's plain
meaning; the script writes the words), **TOY** (the real code / config / JSON / command, quoted, `path:line` at
`b75a300`), **TAG**, and approximate seconds (words ÷ 174 × 60, plus animation and timers). Born-on beats and
milestone stamps are part of SHOW.

### Part 1 · From a file to a box

**S01 · One number, one command (~250 words, ≈ 110 s) — `s01_hook.py` · `OneNumber`.**
- SHOW: calendar ribbon at the top, cursor at 11-22. A GREY terminal types `docker compose up`; a `ProfileSwitchboard`
  miniature (no switches) lights all nine cards. Split in two laptops: on the **grader's** (no `~/.aws`) seven cards
  flash RED "credential error" one after another; on the **signed-in teammate's**, GOLD coins drop onto ORANGE "S3",
  "Bedrock ingestion" and "Nova Sonic" boxes (coins **only** on this laptop). RED stamp "11-22". Cursor moves to 11-23,
  Conny's lane (`#9FB4FF`) blinks with `3fa3d40`: seven cards go dark on both laptops; two stay lit; the coins and the
  RED flashes vanish. Then a ~5-second chip "E1 told you why; here is who changed it": the two `docker compose ps`
  lines of "The hook" stacked, the M4 rows stamped `illustration`; `0.0.0.0` morphs into `127.0.0.1` (Conny's lane
  blinks `49d9253`); under `web`, "(healthy)" fades in. Card: *"Same code. Same Dockerfiles. One file changed. Why did
  `docker compose up` stop failing for graders and spending for us?"*
- SAY (intent): the puzzle and the promise. "By the end you'll know what a container really is, what our nine
  services are, which two start and why, and what happens in the sixteen seconds between typing `just up` and the
  page working. Most of what you'll see in Part 2, you built." Then-vs-now strip (RED): season 1 E0 S09's
  `"8080:8080"` → `127.0.0.1:8080:8080`.
- TOY: `git show 3fa3d40^:docker-compose.yml` (no `profiles:`; `voice:` line 102); `docs/milestone2/running-instances.md:6-7`
  (captured 2026-10-20); `docker-compose.yml:1-5` (the header comment today); `:101-104` (the publish rule and its
  comment); commit messages `3fa3d40`, `49d9253`; `TEAM_SETUP.md:9-10` ("starts billed Knowledge Base ingestion jobs": the
  "Bedrock ingestion" coin, the pre-M4 near miss; see E10 S11).
- TAG: TEAM NOTES (the M2 snapshot, the commit messages); READ IN CODE (both compose versions; credentials only from
  the `~/.aws` mount, `docker-compose.yml:7-9, 19-24`); MEASURED (today's `host_ip: 127.0.0.1` in the rendered
  config). The M4 `ps` rows are an `illustration`: ports MEASURED from the rendered config, "(healthy)" TEAM NOTES
  (`49d9253` message), until capture L4-b replaces them.

**S02 · Houses and apartments (~280 words, ≈ 125 s) — `s02_ladder.py` · `ApartmentBuilding` (panels 1–2).**
- SHOW: V-F panels 1 → 2. First the loose process `uvicorn` on the open floor, sharing everything; a second loose
  process — a second copy of retrieve (`uv run careonex-retrieve serve` started twice) — asks for the same port 8080:
  a RED spark "address already in use", the joke of two programs on one floor. (Not the `web` bridge: it listens on
  8765, `src/web/Dockerfile:14`.) Then the walls rise: `retrieve`, `web`, `chunk` apartments; inside `retrieve`, PID 1,
  the `app (uid 1000)` nameplate, its own `/app` and `/opt/venv`, its own network card. The zoom-out beat: the same
  process seen from the host with a large PID — on a Mac, "the host" here is Docker Desktop's VM (small caption: "macOS's
  own `ps` doesn't list uvicorn at all"). Labels "namespaces = walls", "cgroups = meter and breaker". The kernel
  slab glows: "one kernel for all".
- SAY (intent): a container is not a small computer. It is an ordinary program — the same `uvicorn` you could start
  with `uv run` — that the Linux kernel puts behind walls: it sees its own files (from the image), its own list of
  processes (where it is number 1), its own network card and its own users, and the kernel can cap how much CPU and
  memory it gets. All the apartments share the building's foundation: one kernel. That is why a container starts in
  about a second, and why an image carries no kernel and no operating-system boot: a slim one is a few hundred MB
  (ours were about 320 to 740 MB in the M2 snapshot); gigabytes only when we add torch and a model, as E8 will show.
  A VM is a separate house with its own foundation. On a Mac, "the host's view" is the hidden VM's view (next scene).
- TOY: `src/retrieve/Dockerfile:16-17, 21-22` (`useradd --uid 1000 app`, `USER app`, `ENTRYPOINT
  ["careonex-retrieve"]`, `CMD ["serve"]`); `src/retrieve/careonex_retrieve/cli.py:27` (`uvicorn.run(…, host="0.0.0.0",
  port=…)`). The PID/uid numbers come from capture L4-c; until then the host PID is an `illustration` value.
- TAG: READ IN CODE (the Dockerfile, the CLI); INFERRED (namespaces/cgroups is standard Linux container behaviour, not
  something our repo states; settled visibly by L4-c). Course version: AC215 L1 03:34, L2 01:22.
- Quick check q1 (3 s): *"Two containers both listen on port 8080 inside. Clash?"* — "No: each apartment has its own
  network card. Only the doors on the *laptop* must differ."

**S03 · The hidden VM, and the one in the cloud (~220 words, ≈ 100 s + 8 s ponder) — `s03_hidden_vm.py` · `ApartmentBuilding` (panel 3).**
- SHOW: V-F panel 3: the houses (VMs) with their own kernels; then the camera pulls back from our building to reveal
  the dashed GREY house "Docker Desktop's Linux VM" on "macOS". The memory bar fills; README's row "Give Docker
  Desktop at least 4 GB" appears; an "exit 137" flash. A side beat: the crate stamp `linux/arm64` vs `linux/amd64`
  ("an Intel image on an Apple-silicon Mac runs emulated — slowly"; E8 owns the rest). Final beat: one apartment
  lifted into the dashed ORANGE "FARGATE TASK (microVM)" outline, PURPLE INFERRED, chip "see E8". The ladder as a
  summary column on the right: process → container → VM → Docker Desktop's VM → Fargate microVM.
- SAY (intent): on a Mac there is no Linux kernel, so Docker Desktop quietly runs one small Linux VM, and every
  CareOneX container lives inside it. The memory you give "Docker" is that VM's memory. In Milestone 3, AWS ran our
  retrieve image on Fargate, where (as far as public descriptions go) each task gets its own tiny VM: there, the
  container *does* sit inside a VM — but one AWS runs, not you.
- TOY: `README.md:145` ("Give Docker Desktop at least 4 GB of memory (Settings, Resources)", exit 137 row);
  `deploy/retrieve/README.md:104-113` (`linux/amd64` vs `linux/arm64`, `exec format error`, "slow on a Mac because it
  is emulated") — **crop to lines 104-113 only**: the same file's "Service URL" row near the top (line 12) holds the
  deployed hostname; `deploy/retrieve/express-service.json` `cpuArchitecture: X86_64` (E8).
- TAG: TEAM NOTES (README rows); INFERRED (Docker Desktop's VM: general Docker Desktop design; settle with exercise 3's
  `docker info` showing a Linux kernel version while `uname -sr` on the Mac shows Darwin); INFERRED (Fargate microVM;
  E8). Course version: AC215 L2 22:46.
- **PONDER P1** (8 s): *"On a Mac, how many **Linux** kernels are running while `just up` is up?"* — One, inside
  Docker Desktop's VM, shared by both containers (macOS's own kernel is not Linux).

**S04 · A Dockerfile, line by line (~320 words, ≈ 140 s) — `s04_dockerfile.py` · `DockerfileReader`.**
- SHOW: `DockerfileReader` on `src/data/Dockerfile:1-36` — the one with comments. Lines light one by one, slabs drop
  into the crate, margin notes appear (list in Set pieces). Beats: line 1 `# syntax=docker/dockerfile:1.7` ("asks
  BuildKit for the dialect that allows cache mounts"); line 2 `FROM python:3.12-slim AS runtime` (a GREEN base crate
  arrives from a "Docker Hub" shelf; sticky note "3.12-slim — a tag"); line 5 `COPY --from=ghcr.io/astral-sh/uv:0.12
  /uv /bin/uv` (a hand reaches into another crate and takes one file); lines 7-10 the four `ENV` settings as sticky
  notes (season 1 E0 S04 callback); lines 14-17 dependencies first; lines 19-22 the code, then the second `uv sync`;
  line 20 `COPY catalog ./catalog` — "the 25-source list is baked in, so editing it needs a rebuild (`justfile:34-35`)".
  Born-on chip: "first Dockerfiles 10-04 (Nadir); `src/` layout 10-19".
- SAY (intent): a Dockerfile is a recipe read top to bottom; each line that changes files becomes one saved layer.
  Start from someone else's box with Python 3.12 already in it; borrow the `uv` tool from another box; copy the wish
  list and the receipt and install exactly the receipt — libraries only; then copy our own code and install it, so
  the command `careonex-data` exists. Why two installs? Hold that thought for two scenes.
- TOY: `src/data/Dockerfile:1-22` quoted line by line, e.g.
  ```dockerfile
  # Dependencies first so they cache independently of source changes
  COPY pyproject.toml uv.lock README.md ./
  RUN --mount=type=cache,target=/root/.cache/uv \
      uv sync --frozen --no-dev --no-install-project
  COPY careonex_data ./careonex_data
  COPY catalog ./catalog
  RUN --mount=type=cache,target=/root/.cache/uv \
      uv sync --frozen --no-dev
  ```
  (`src/data/Dockerfile:14-22`); `src/chunk/Dockerfile:1-14` as the compressed sibling.
- TAG: READ IN CODE. Course version: AC215 L2 05:09–12:30.
- Quick check q2 (3 s): *"Why copy `pyproject.toml` and `uv.lock` **before** the code, in a separate step?"* —
  "Hold that thought: S06." (It sets up the cache lesson.)

**S05 · Who runs, as whom (~180 words, ≈ 80 s) — `s05_entrypoint.py` · `DockerfileReader` (tail).**
- SHOW: lines 24-36 of the data Dockerfile. `useradd --create-home --uid 1000 app` → a WHITE person glyph "app" with
  an empty keyring ("no keys in the image"); `USER app` → the crown "root" is set down. `ENTRYPOINT ["careonex-data"]`
  becomes the **verb** on a sentence strip, `CMD ["status"]` the default **object**. Then compose's `command:
  ["ensure-buckets"]` (for `data`) and `["ingest"]` (for `ingest`) slide in and replace only the object: "careonex-data
  ensure-buckets", "careonex-data ingest". A footnote strip: `src/web/Dockerfile:16` has no ENTRYPOINT, only `CMD
  ["python", "server.py"]` — "so `docker run careonex/web:local ls` runs `ls` instead" (used in exercise 5).
- SAY (intent): the box runs as an ordinary user called `app`, number 1000, never as the all-powerful root; if a bug
  ever let someone run commands inside, they would not be root. Its home folder is `/home/app` — exactly where Compose
  later lends your `~/.aws` (E5). ENTRYPOINT is the program; CMD is its default argument; Compose's `command:`
  replaces only the argument. That is how one image becomes two services.
- TOY: `src/data/Dockerfile:24-36`; `docker-compose.yml:34` (`command: ["ensure-buckets"]`), `:39, 44` (`ingest`:
  same image, `command: ["ingest"]`); `:22` (`${HOME}/.aws:/home/app/.aws`); `src/web/Dockerfile:16`.
- TAG: READ IN CODE.
- Quick check q3 (3 s): *"`ingest` has no Dockerfile. What does it run?"* — "`careonex-data ingest`: data's image,
  a different CMD."

**S06 · Layers and the cache (~350 words, ≈ 150 s + 8 s ponder) — `s06_layers.py` · `LayerStack`.**
- SHOW: V-G. Run 1: edit `chunker.py:19` (`CHUNKER_VERSION = "6"` → `"7"`); the scan line; 4 slabs + the lower
  settings strip CACHED, 3 slabs rebuilt (`COPY careonex_chunk`, the project `uv sync`, `useradd … chown`), top strip
  re-applied. A clock per rebuilt slab: seconds. Run 2: edit `src/chunk/uv.lock`; the break moves down; the thick
  `uv sync --no-install-project` slab rebuilds (bigger clock; the uv cache-mount tag "re-runs, no re-download if
  already cached"). **Then PONDER P2 (before run 3)**: `src/web/Dockerfile:7-10` appears alone (COPY voice, COPY web,
  one `uv sync`). After the timer, run 3 plays as the answer, side by side: web's short stack; edit
  `src/web/static/app.js`; the break at `COPY web`; the single `uv sync` rebuilds every time. A note on `useradd`:
  "after the code because the same line also hands `/app` to the app user (`chown -R app:app /app /data`); moving it
  up would need `COPY --chown` on each copy — a small M5 tidy-up" (PURPLE). The `touch` footnote card. Real timings
  from capture L4-d replace the clocks when available.
- SAY (intent): Docker keeps every layer it ever built and reuses it while the instruction and its inputs are
  unchanged. The first layer whose inputs changed, and everything above it, is rebuilt. That is why our Dockerfiles
  copy the dependency files first and the code second: editing code — the common case — skips the slow install.
  Editing the receipt does not. (The `web` exception is *not* said here: P2 asks it first, run 3 answers it.)
- TOY: `src/chunk/Dockerfile:6-10`; `src/web/Dockerfile:7-10`; `src/chunk/careonex_chunk/chunker.py:19`.
- TAG: READ IN CODE (the order); INFERRED (rebuild predictions and the `touch` behaviour; settled by exercise 4 and
  capture L4-d). Course version: AC215 L2 18:47.
- Quick check q4 (3 s): *"You `touch chunker.py` without changing it. What rebuilds?"* — "Probably nothing: BuildKit
  compares contents, not timestamps" (PURPLE until exercise 4).
- **PONDER P2** (8 s, before run 3, with only `src/web/Dockerfile:7-10` on screen): *"You add a comment to `app.js`.
  Predict which slab breaks, and whether `uv sync` re-runs."* — `COPY web` breaks; yes, `uv sync` re-runs, because
  `web`'s Dockerfile has no dependency-only layer: the one install sits above the code copy. Run 3 then plays.

**S07 · Wish list and receipt (~300 words, ≈ 130 s) — `s07_locks.py` · `WishListReceipt`.**
- SHOW: two GREEN cards side by side. Left "wish list" = `src/extract/pyproject.toml:7-12` (`boto3>=1.35`,
  `pymupdf4llm>=0.0.17`, `beautifulsoup4>=4.12`, `lxml>=5.0`, `markdownify>=0.13`). Right "receipt" = a long scrolling
  strip, `src/extract/uv.lock`, 1,231 lines, every package pinned with a hash. `--frozen` drawn as a padlock on the
  receipt: "install exactly this; never re-shop". Then a bar chart of the eleven lockfiles (MEASURED `wc -l`): kb-sync
  291 · voice 595 · chunk 841 · data 845 · validate 845 · web 1,159 · extract 1,231 · retrieve 1,467 · integration tests
  2,162 · reranker 2,822 · system tests 200 = 12,458. The bars in three colours (plus one): "7 service folders with
  their own image" (data, extract, chunk, validate, kb-sync, retrieve, voice) · "web (shares one image with voice's
  code, two locks)" · "reranker (no container: runs on your laptop or SageMaker)" · "2 test folders". One caption:
  "11 receipts = 9 code folders + 2 test folders; not the same 9 as the services" (`ingest` has no lock; `reranker`
  has no service). Highlights: extract alone has PDF/HTML parsers; retrieve alone has a web server; **of the images**,
  only retrieve can carry torch (`torch==2.14.0`), and only when built with the opt-in `cross-encoder` extra (the
  cross-encoder sheet locally, the M3 deploy image); the reranker trainer and the integration tests also lock it. A CI badge: `uv lock --check` in every folder (`ci.yml:32`) — "the wish list and the
  receipt still agree". Born-on chip: "one lock per service since the M2 layout, 10-19".
- SAY (intent): `pyproject.toml` says what we want ("boto3, at least 1.35"); `uv.lock` records exactly what we got,
  down to the fingerprint, so a build next month installs the same bytes. One wish list and one receipt per code folder
  is what "one container per step" buys: the chunk container carries about 30 packages, not retrieve's 68 or web's 47. The price: eleven
  receipts to keep honest, which CI checks on every pull request.
- TOY: the pyproject lines above; `src/retrieve/pyproject.toml:17-20` (the extra) and `:33-41` (CPU-only torch on
  Linux); `src/retrieve/Dockerfile:5-15` (`ARG EXTRAS`, "uv sync removes what the request does not name");
  `.github/workflows/ci.yml:32`, `:77` (`uv sync --frozen`).
- TAG: READ IN CODE; MEASURED (line counts; package counts from the `containers-local` digest, MEASURED there).
  Course version: AC215 L1 20:37.
- Quick check q5 (3 s): *"Someone adds a library to `chunk/pyproject.toml` and forgets `uv lock`. Who notices?"* —
  "CI's `uv lock --check`, before any image is built."

**S08 · Same files, two images (~330 words, ≈ 140 s) — `s08_context.py` · `ContextSpotlight`.**
- SHOW: `ContextSpotlight`, beat by beat (Set pieces). Then the end-of-part frame: eight GREEN crates
  `careonex/{data,extract,chunk,validate,kb-sync,retrieve,voice-smoke,web}:local` on a shelf; the running example's
  retrieve crate glows; the one-line edit travels in: editor → narrow cone → `COPY careonex_retrieve` slab → crate →
  a container → `127.0.0.1:8080` → `curl -s localhost:8080/` printing the edited `"about"`. One extra beat on the way:
  the **old** container is crossed out and a new one comes from the new crate ("recreated"); a RED ghost of the old
  container, labelled "skip `--build`", keeps serving the old text. Parked question card.
- SAY (intent): a build can only see the folder you hand it, the **build context**. Seven services hand over their own
  folder. `web` needs its sibling `voice` package, because the live voice agent is a library `web` imports, so it
  hands over all of `src/`; `src/.dockerignore` then keeps tests, data folders and recordings out. That is how the
  same file, `question.wav`, ends up inside the smoke-test image and not inside `web`. (A separate point, one
  sentence: in mock mode the fake caller can't understand speech — only Nova can — so it waits for half a second of
  any sound and then reads its script; the WAV couldn't help anyway.) And your code is **baked in, not lent**: `src/`
  is not mounted, so an edit changes nothing until a build makes a new image and Compose recreates the container;
  `just up` and `just demo` pass `--build` every time (`justfile:15, 26`).
- TOY: `docker-compose.yml:116` (`build: ./src/voice`), `:137-139` (`context: ./src`, `dockerfile: web/Dockerfile`,
  "the bridge depends on the sibling voice package"); `src/web/pyproject.toml:10, 13-16` (path dependency
  `careonex-voice = { path = "../voice", editable = true }`, "The Docker build context is src/ for the same reason");
  `src/.dockerignore:1-8`; `src/voice/.dockerignore` (no `*.wav`); `src/voice/careonex_voice/fixtures/question.wav`;
  `smoke.py:35`; `fake.py:1-6, 19-20, 51-54` (counts bytes, then the scripted question), `:26` ("Generated, so no WAV
  file has to be in the image"); TEAM NOTES `3-one-command-mock-mode.md:66-68` ("The fake provider can't read it.");
  `justfile:15, 26` (`up --build --wait`); `docker-compose.yml:19-24` (only `~/.aws` and `./data` are mounted, not
  `src/`).
- TAG: READ IN CODE; TEAM NOTES. Born-on: `src/web` and `src/.dockerignore` 10-19 (`804cb13`, Nadir moving Marco's
  bridge into the layout).
- Quick check q6 (3 s): *"Why can't the fake caller just play `question.wav`?"* — "There is no speech recogniser without
  Nova: the fake only counts bytes, so a recording would mean nothing to it. And the WAV isn't in the web image
  anyway (`src/.dockerignore`)."

### Part 2 · From boxes to one command (stamped M4)

**S09 · What are our microservices? (~420 words incl. the ~40 s "previously", ≈ 185 s) — `s09_services.py` · `ServiceTable`.**
- SHOW: ~40-second "previously", four cards (Length and parts): V-F apartment ("walled process"); V-G stack and the
  shelf of eight crates ("layers; code baked in, so edit → rebuild → new container"); the `ENTRYPOINT` + `command:`
  sentence strip ("one image, two services"); the publish rule `127.0.0.1:8080:8080` with the café fence. Then three
  `what_is()` cards for words Part 2 uses: **bridge** (`src/web/server.py`: serves the page and relays the browser's
  microphone over a WebSocket to the voice agent; E3), **uvicorn** (the web server that runs our FastAPI apps),
  **intake** (the callback form the voice agent saves as JSON when a caller wants a person to call back; E4). Then
  `ServiceTable` builds row by row; counters "9 services · 8 images · 2 by default · 1 service ever on AWS". The voice agent appears *inside* `web` as a
  LIBRARY box; a RED-crossed ghost card "`voice` (a container for the live call)" fades: "never existed — renamed
  `voice-smoke` on 11-26 (`07349cc`, Conny) so the name says what it does". The reranker appears inside `retrieve` as
  LIBRARY "off locally (`rerank_mode: none`)". A side strip, three columns: **service** (waits for requests, has a
  port, health check) · **job** (does one thing, exits 0) · **library** (code inside someone else's box, no port of
  its own). Then the "why one container per step" card, four reasons with icons: different libraries (S07) · fail and
  rerun one step (`just validate`) · one *folder* per step with its own tests, run with `just test-chunk` straight on
  your laptop, no container · small boxes. And its price: eight images (≈ 3 GB listed in the M2 snapshot, less on disk
  because base layers are shared — INFERRED) and eleven receipts. A strip under it: "Not everything runs in a box.
  Tests, evaluation (`just reval`) and the SageMaker launcher (`just rerank`) run on the laptop with uv; only the app,
  the pipeline and the smoke test run in containers." (`justfile:131-132, 173-178`; CI's unit jobs also run `uv sync
  --frozen` on the runner, `ci.yml:77`.)
- SAY (intent): when a TF asks "what are your microservices?", give the textbook answer first, then ours. In the
  usual sense — independently deployable services that talk over the network — we have **two**: `web` calls
  `retrieve` over HTTP. Beside them sits a pipeline of **six containerized batch jobs** that talk only through S3, and
  **one test**. The managed AWS pieces (Bedrock KB, Nova, S3) are services we call, not ours (E5). `retrieve` is the
  search API; `web` serves the page and runs the voice agent inside itself. The jobs are split into separate boxes not
  because they chat — they don't — but because each needs different libraries and fails and reruns on its own: "one
  job, one box" is the *reason* for the split, not the definition of a microservice. And one of our services ever ran
  on AWS: retrieve, as a heavier deploy image (E8); our training script also ran there, inside AWS's own container
  (E7).
- TOY: `docker-compose.yml:1-6` (header comment: "The app is the default … Everything else sits behind a profile …
  Each service is its own container"); `:112-113` ("A test runner that exits; the live voice agent runs inside
  `web`"); `src/web/server.py:23-28` (puts `../voice` on `sys.path`), `:205-206` (`from careonex_voice.knowledge.modes import
  call_setup_from_env`, `from careonex_voice.providers import resolve_provider`); the `07349cc` message;
  `AGENTS.md:9`; `87b87f0` message ("one container per step, Dockerfile + uv pyproject + README + tests each");
  `docs/milestone2/running-instances.md` (image sizes, 2026-10-20).
- TAG: READ IN CODE; MEASURED ("distinct images: 8", `checks/compose_facts.sh`); TEAM NOTES (sizes).
- Quick check q7 (3 s): *"During a voice call under `just up`, how many containers are running?"* — "Two. The voice
  agent is inside `web`."

**S10 · Six runners and a baton (~300 words, ≈ 130 s + 8 s ponder) — `s10_relay.py` · `PipelineRelay`.**
- SHOW: `PipelineRelay`. The `just run` recipe as a `code_panel()` beside the track: six lines
  `docker compose --profile pipeline run --rm --no-deps <step>`; each line lights as its runner runs. Two margin
  chips on the panel: "`--profile pipeline` = flip the pipeline light switch (two scenes from now)" and "`--rm` = throw
  the box away when it exits". The comment
  `justfile:37-39` ("`docker compose up --abort-on-container-exit` raced …") as a RED near-miss card. Then the ponder
  beat (ghost runners) and the fix. Born-on chips: `--no-deps` in `run` and the "raced" comment since 10-19 (Nadir,
  `bd8d8ce`; validate step `c3eb863`; before that `run` used `up --abort-on-container-exit`, 10-04 `c7aa75f`, 10-10
  `23cde75`); in `status`,
  `whoami`, `snapshot` since 11-23 (Conny, `3fa3d40`: "`just status` re-ran the pipeline first"). Season 1 E2 link
  chip for what each step does to a document.
- SAY (intent): the six jobs never call each other. Each one wakes up, reads one folder of the bucket, writes the next
  folder, and exits; the bucket is the message bus. `just run` starts them one at a time, in order, and stops at the
  first failure. Compose *also* knows an order — each job "depends on" the previous one finishing successfully — but
  `just run` switches that off with `--no-deps`, because it already runs them in order, and because that chain has a
  nasty side effect you are about to predict.
- TOY: `justfile:34-46`; `docker-compose.yml:40-41, 51-52, 62-63, 74-75, 85-86`
  (`depends_on: { condition: service_completed_successfully }`); the chain MEASURED from the rendered JSON
  (`kb-sync` → `validate` → `chunk` → `extract` → `ingest` → `data`); `src/kb-sync/careonex_kb/provision.py:147`
  (`start_ingestion_job`); `justfile:74-76` (`status`, both lines `--no-deps`). Then-vs-now (RED): season 1 E2's
  "20 sources → 232 vectors" → 25 sources (MEASURED) and "vector count: capture A13".
- TAG: READ IN CODE; MEASURED (the chain); TEAM NOTES (`3fa3d40` message). Course version: AC215 L3 01:19.
- **PONDER P3** (8 s): *"Why might `docker compose run kb-sync status` — just a status check — re-run the whole
  pipeline?"* — `depends_on` walks the chain back to `data`, and Compose starts every dependency first; hence
  `--no-deps`.

**S11 · The seating chart (~200 words, ≈ 90 s) — `s11_compose.py` · `SeatingChart`.**
- SHOW: `docker-compose.yml` as a long scroll on the left (163 lines), with a minimap. Three highlights. (1) The
  anchors, **one line only**: `x-aws-env: &aws-env` (lines 12-17) as a stamp; `environment: *aws-env` stamps it onto
  five cards (data, ingest, extract, chunk, validate; lines 32, 42, 53, 64, 76); `<<: *aws-env` plus extra lines on the
  other four (kb-sync, retrieve, voice-smoke, web; lines 88, 98, 121, 144) as "stamp, then add". (2) `${AWS_PROFILE:-careonex-team}`
  drawn as a sticky note with a fallback underneath ("your `.env` or shell, else this"); `${VAR:?message}` in the cloud
  and cross-encoder overrides as a sticky note that refuses to stick ("Compose won't start until you set it").
  (3) One service card fully expanded: `retrieve` (lines 94-110) — build, image, environment, mounts, ports,
  healthcheck, command — each key flying to its place on a BLUE box diagram. (4) End card, **deliverable 2b**: "No
  configuration = every `${…}` in the base and mock files has a `:-` fallback (or is `${HOME}`); `:?` appears only in
  the optional cloud and cross-encoder sheets." So a stranger needs no `.env`.
- SAY (intent): the compose file is a seating chart for boxes: which ones exist, which image each uses, which settings
  and folders each gets, which doors it opens, and who waits for whom. The `x-` blocks are copy-paste stamps so nine
  services share one set of AWS settings and one set of mounts. Then the 2b link: "no configuration" is literally the
  `:-` after every variable — your workstream's requirement, written in one character pair.
- TOY: `docker-compose.yml:12-24, 81-91, 94-110`; `docker-compose.cloud.yml:10, 14` and
  `docker-compose.cross-encoder.yml:22` (the `:?` form; the cloud URL shown only as `<SERVICE_URL>`);
  `3-one-command-mock-mode.md:17, 63-64` ("no manual configuration"; "Mock mode must have none of those"). MEASURED:
  `grep -n '\${' docker-compose.yml docker-compose.mock.yml | grep -v ':-'` → only `${HOME}` (line 22).
- TAG: READ IN CODE. Course version: AC215 L4 27:44.
- Quick check q8 (3 s): *"What does `<<: *aws-env` do on `kb-sync`?"* — "Pastes the shared AWS settings, then adds
  `CAREONEX_KB_ROLE_ARN`."

**S12 · Light switches (~220 words, ≈ 100 s) — `s12_profiles.py` · `ProfileSwitchboard`.**
- SHOW: `ProfileSwitchboard`: four switch flips with the four real terminal outputs (MEASURED), then the mock override
  line (`-f … -f docker-compose.mock.yml config --services` → `retrieve web`). The 11-22 → 11-23 before/after. The
  rule from the compose header as a card: "a service with `profiles:` starts only when its profile is on — or when you
  name it on the command line". Then `just build` (`justfile:9-10`): "builds with both profiles on, so `just run` never
  uses a stale image" (`3fa3d40`). Then `just clean` (`justfile:185-186`, `--profile "*" down`). Born-on: profiles
  11-23, `3fa3d40` (Conny), the workstream guide's row "A grader's first command must start only the app".
- SAY (intent): profiles are light switches. With none on, Compose sees two services; that is the whole app. The
  pipeline and the smoke test exist, build and run when asked by name, but never start by accident.
- TOY:
  ```
  $ docker compose config --services                    → retrieve web
  $ docker compose --profile pipeline config --services → data ingest extract chunk validate kb-sync retrieve web
  $ docker compose --profile smoke config --services    → retrieve voice-smoke web
  $ docker compose --profile '*' config --services      → all nine
  ```
  (MEASURED 2026-11-30, Compose v5.7.1; order as printed may vary — sort on screen); `docker-compose.yml:1-5, 29, 115`;
  `3-one-command-mock-mode.md:26`.
- TAG: MEASURED; READ IN CODE; TEAM NOTES.
- Quick check q9 (3 s): *"`docker compose run --rm --no-deps data whoami` — no `--profile`. Does `data` start?"* —
  "Yes: naming a service on the command line starts it, whatever its profile." (Footnote: `just whoami` passes
  `--profile pipeline` anyway, `justfile:83-84`; harmless belt and braces, consistent with `just run`; INFERRED.)

**S13 · Doors, names and lent folders (~330 words, ≈ 140 s) — `s13_doors.py` · `LaptopAtUp` (static).**
- SHOW: `LaptopAtUp` builds. The publish rule `"127.0.0.1:8080:8080"` splits into three PINK tokens (host IP · host
  door · container door), E1 chip. The dashed GREY VM outline from S03 surrounds the Compose network; the PINK
  "Docker Desktop port forwarder" carries `127.0.0.1:8080` from macOS into the VM (PURPLE INFERRED). Inside each container, the server listens on `0.0.0.0` ("every network card *of
  this apartment*"). The browser's arrow, the `web → retrieve:8080` arrow with the Docker DNS name tag, the ghost
  `localhost:8080` arrow looping back into `web`. The two lent folders: `~/.aws` (rw, "botocore rewrites the token
  cache" — E5 chip) and `./data` → `/data`; a GREEN intake JSON file appears in `/data/intakes` inside `web` and, at the
  same instant, in `./data/intakes/` on the laptop ("one folder, two names"); a git-ignore stamp on it. Both folders
  cross the VM outline through Docker Desktop's file sharing (GREY band).
- SAY (intent): callbacks, quickly. First the Mac step the earlier scenes skipped: the containers live inside Docker
  Desktop's hidden VM, so a request to `127.0.0.1:8080` on macOS is picked up by a Docker Desktop forwarder and carried
  into the VM, then through the publish rule to the container; the lent folders cross the same wall by file sharing
  (INFERRED, general Docker Desktop design). Ports: inside, the servers listen on every card of their own apartment; the
  publish rule decides who outside can knock, and ours says "only this laptop". Names: inside the Compose network,
  `retrieve` is a hostname, so `web` calls `http://retrieve:8080`; `localhost` inside `web` means `web` itself. Mounts:
  two laptop folders are lent to the boxes — your AWS sign-in, read-write so the token can refresh, never baked into
  an image; and `./data`, where callback requests the agent saves land on your disk.
- TOY: `docker-compose.yml:101-104, 122, 145, 154-155, 19-24`; `src/web/Dockerfile:13-14` (`CAREONEX_WEB_HOST=0.0.0.0`,
  "Compose publishes the port on 127.0.0.1 only (the bridge has no authentication)"); `src/web/server.py:59`
  ("inside Compose the retrieve service is a hostname, not localhost"); `src/voice/careonex_voice/config.py:16-19`
  (`$CAREONEX_DATA_DIR/intakes`); `.gitignore:36, 39`; MEASURED rendered config (`host_ip: 127.0.0.1` on both ports,
  network `<project>_default`).
- TAG: READ IN CODE; MEASURED; INFERRED (the Docker Desktop port forwarder and file sharing; settle with
  `lsof -iTCP:8080 -sTCP:LISTEN` on the Mac, which should show a Docker process, not python). Course version: AC215
  L4 21:43, 22:56; L10 17:46; L3 11:29.
- Quick check q10 (3 s, a pair; it replaces E1 ponder 2, which already asked the single version): *"Inside `web`,
  `localhost:8080` → refused. Inside `retrieve`, the health check's `127.0.0.1:8080` → works. Why both?"* — "`localhost`
  / `127.0.0.1` always means *this* container. Nothing listens on 8080 inside `web`; retrieve's own server does listen
  on 8080 inside `retrieve`." (Answered fully in S14, station 5.)

**S14 · `just up`, second by second (~420 words, ≈ 180 s + 8 s ponder) — `s14_up.py` · `UpWaitTimeline` over `LaptopAtUp`.**
- SHOW: the recipe `justfile:12-18` as a `code_panel()`; each line lights as the timeline advances. `UpWaitTimeline`
  runs 0 → ≈ 16 s (bars and probes as in Set pieces). Station callouts: (1) host `aws sts get-caller-identity` — the
  badge check *on the laptop*, before Docker; failure prints "Sign in first: aws sso login --profile careonex-team";
  (2) `--build`: two images, CACHED; (3) network `<project>_default`; (4) retrieve starts as `app`, mounts attached,
  `careonex-retrieve serve` → uvicorn on `0.0.0.0:8080`; the startup log line; "no AWS call yet: the Bedrock client is
  made on the first lookup"; (5) probe: a one-line Python `urllib` GET of `http://127.0.0.1:8080/health` (no curl in a
  slim image) → 200 → `healthy`. The probe is drawn as a small loop **inside** the BLUE box that never crosses the
  laptop door, with a PINK label on the URL: "127.0.0.1 here = inside retrieve's own apartment; the probe runs inside
  the container" (`docker-compose.yml:106`; the publish rule two lines above it refers to the *laptop's* 127.0.0.1);
  (6) `web` was holding on `service_healthy`; it starts; (7) web's probe: `/api/status` → **always 200** once the
  bridge listens. Inside it, a 0.35 s TCP check of retrieve only sets a field: if retrieve died later, `web` would stay
  `(healthy)` and its JSON would say `"retrieval_running": false` (visual: retrieve greys out, web's heart keeps
  ticking WHITE ✓, the JSON field flips). Web waits for retrieve only **once**, at start, through `depends_on:
  service_healthy`; no AWS either way; (8) `--wait` returns, prints `UI: http://localhost:8765`, `API:
  http://localhost:8080/docs`. The dark "first AWS call" lane stays dark through all of it; it lights only when a
  question is asked (Bedrock KB) or the call button is pressed (Nova). Born-on chips: retrieve's probe 10-04 (Nadir,
  `56d9958`); web's `service_healthy` 10-19 (`804cb13`); web's probe and the 127.0.0.1 retrieve door 11-23 (Conny, `49d9253`: "Without it, --wait
  returned as soon as the container started and CI or the browser tests could race a server that isn't listening
  yet").
- SAY (intent): narrate the sixteen seconds. The key idea: a health check is a tiny question Docker asks the box every
  five seconds — "are you listening?" — and `--wait` means "don't give me my terminal back until every box says yes".
  Healthy means **listening**. It does not mean your AWS sign-in is still valid, that the knowledge base exists, or
  that Nova will answer; those are checked at the first lookup and the first call, by design, so a health check never
  costs money and never fails because of a network blip to AWS.
- TOY: `justfile:12-18`; `docker-compose.yml:101-109` (publish rule, then the probe on the container's own 127.0.0.1) (retrieve probe: `interval: 5s`, `timeout: 3s`, `retries: 10`),
  `:141-142`, `:156-163` (web probe, `start_period: 10s`, and the comment "no AWS call; a 0.35 s TCP check of
  retrieve"); `src/retrieve/careonex_retrieve/app.py:41-50` (lifespan: logs only), `:58-62` (`runtime()` makes the
  Bedrock client lazily), `:91-99` (`/health` → `{"ok": true}`); `src/web/server.py:51-74` (`/api/status`: `rag_running=False` on `OSError`, but the dict, and so a 200, is
  returned either way; message "Local bridge ready. AWS access is checked when the conversation begins."); `49d9253` message ("exits 0 in 16 s").
- TAG: READ IN CODE; TEAM NOTES (16 s); INFERRED (the per-second composition of the 16 s; settled by L4-e).
  Course version: AC215 L18 (alive vs ready) as a one-line tag.
- **PONDER P4** (8 s): *"`just up` says healthy. Your first question fails with 'Token has expired'. Contradiction?"*
  — No. Health checks never call AWS; the sign-in was checked once on the host, and an 8-hour session can run out
  between two commands (E5). Run `aws sso login --profile careonex-team`.

**S15 · `just demo`: a dress rehearsal with two locks (~350 words, ≈ 150 s + 8 s ponder) — `s15_demo.py` · `OverlaySheets`.**
- SHOW: `OverlaySheets` (the mock sheet only; cloud and cross-encoder as two dashed edge cards, unexplained), then
  the split screen `just up` | `just demo`. The recipe `justfile:24-28`: no `sts` check,
  no service names (the default two). The mock sheet's five keys light one by one (`docker-compose.mock.yml:11-21`).
  Lock 1: the `~/.aws` tunnel bricked up (`volumes: !reset []`; "an override file would otherwise *merge* lists — reset
  clears them"; needs Compose 2.24.4+). Lock 2: the tripwire in `config.session()`. Then the rehearsal plays in the
  demo half: the page's mic sends half a second of audio (16,000 bytes counter); the fake records the scripted YELLOW
  question; **one real** POST travels `web → retrieve:8080/retrieve` with the JSON body; retrieve's mock search scores
  14 passages by word overlap; the top five slide back with scores `0.733, 0.6, 0.533, 0.533, 0.467`; the fake says
  "Mock mode: I found 5 passages…" and plays a 0.6 s tone. A two-column card "real | fake": real = browser, page,
  WebSocket and every message type, the bridge, the tool call record, the HTTP request, retrieve's validation (422)
  and response shape, both health checks, Docker; fake = Nova (scripted turn, a tone), Bedrock KB (14 bundled
  passages, keyword overlap), no `~/.aws`, no AWS anywhere. CI badge: the system job runs the same two files
  (`COMPOSE_FILE: docker-compose.yml:docker-compose.mock.yml`) and refuses to test unless `/api/status` says `mock:
  true`. Born-on chip: 11-23, `cabdaab` (mock retrieve), `eacd413` (fake provider), `e1c28af` (the file and `just
  demo`), all Conny; "checked with no AWS profile and an empty HOME: healthy in 15 s".
- SAY (intent): a dress rehearsal: the real stage, real lights, real actors — and two stand-ins for the stars who cost
  money. Mock mode is switched on in exactly one file. The file does three things: sets the switch, picks the fake
  voice provider, and empties the mount list so your AWS sign-in never even enters the box. And retrieve carries its
  own tripwire: in mock mode, any attempt to create an AWS session raises an error instead. Two locks, either enough.
  Then the override idea in one sentence: sheets stack, later wins; two more sheets exist, and E7/E8 open them.
- TOY:
  ```yaml
  # CAREONEX_MOCK=1 is set here and nowhere else, so a stray value in someone's .env never changes `just up`.
  # `!reset []` clears the volumes the base file adds (an override file would otherwise merge them), so ~/.aws is
  # never mounted into a mock container. …
  services:
    retrieve:
      environment:
        CAREONEX_MOCK: "1"
        CAREONEX_RETRIEVE_RERANK: none
      volumes: !reset []
    web:
      environment:
        CAREONEX_MOCK: "1"
        CAREONEX_VOICE_PROVIDER: fake
        CAREONEX_KNOWLEDGE_MODE: rag
      volumes: !reset []
  ```
  (`docker-compose.mock.yml:7-21`); `src/retrieve/careonex_retrieve/config.py:16-24`
  (`raise RuntimeError("CAREONEX_MOCK=1: mock mode must not create an AWS session")`); `app.py:137-141` (validated,
  key-checked, then `mock.search`); `mock.py:32-45` (the scoring rule); `fake.py:19-20, 56-71`; `src/web/server.py:211`
  (`CAREONEX_MOCK=1 needs CAREONEX_VOICE_PROVIDER=fake`); `.github/workflows/ci.yml:199, 209-211`. The request body
  on screen:
  ```json
  {"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5, "search_mode": "baseline", "program": "MLTSS"}
  ```
  and the reply's head: `"knowledge_base_id": "mock"`, `"search_mode": "baseline"`, `"rerank_mode": "none"`, first
  passage heading "New Jersey home-care program limits for 2026 (curated summary) > MLTSS …", `"preferred": true`.
- TAG: READ IN CODE; MEASURED (14 passages; the five scores via `checks/mock_scores.py`; 0 `~/.aws` mounts in the
  rendered mock config); TEAM NOTES (`e1c28af` message: 15 s, no AWS traces). The request body: READ IN CODE
  (`containers-local` digest hook 1, from `retrieval.py:30-36, 77-98`).
- Errata card (kindly, one line): mock intakes are not kept (no `/data` mount; INFERRED). The other two (reply says
  `baseline` whatever was asked; the ready-timeout message suggests `aws sso login` in mock mode) move to
  `exercises.md` (exercise 7) and the Errata list.
- **PONDER P5** (8 s): *"Either lock alone keeps AWS out. Why build two?"* — Defence in depth. Lock 1 keeps the
  credentials out of the box; lock 2 catches code that would find credentials another way (environment variables, a
  future mount) or a sheet someone edits later. (Show the YAML **without** its header comment until after the timer;
  the "set here and nowhere else" comment then appears as the bonus answer to "why not in `.env`?".)

**S16 · Recap and "Test yourself" (~100 words + questions on screen, ≈ 70 s) — `s16_recap.py` · `Recap`.**
- SHOW: the Part 1 tracker and the Part 2 tracker light end to end in 15 seconds while the set pieces replay as
  thumbnails (apartment → layer stack → spotlight → service table → relay → switchboard → laptop → timeline → sheets).
  Then the "Test yourself" card (questions below), and chips "see E8" (the shelf and the taxi), "see E11" (CI builds the
  same 8 images and rehearses `just demo` in a browser), "see E12" (a stranger's clone). Last frame: the M4 deliverable
  row 2b with Conny's name.
- SAY (intent): one line of code changes one layer, then one image, one container behind walls, a door on your laptop.
  Nine services, eight images, two by default, one service ever on AWS: retrieve, as a heavier deploy image (E8); our
  training script also ran there, inside AWS's own container (E7). Two start; neither costs a cent until someone asks a question; and with one extra sheet, nothing at all
  touches AWS. That is deliverable 2b, and it is yours.
- TAG: —.

---

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 OneNumber | 250 | S09 ServiceTable | 420 |
| S02 ApartmentBuilding (1–2) | 280 | S10 PipelineRelay | 300 |
| S03 ApartmentBuilding (3) | 220 | S11 SeatingChart | 200 |
| S04 DockerfileReader | 320 | S12 ProfileSwitchboard | 220 |
| S05 Entrypoint | 180 | S13 LaptopAtUp | 330 |
| S06 LayerStack | 350 | S14 UpWaitTimeline | 420 |
| S07 WishListReceipt | 300 | S15 OverlaySheets | 350 |
| S08 ContextSpotlight | 330 | S16 Recap | 120 |
| **Part 1** | **2,230** | **Part 2** | **2,390** |

Season-plan chapters → scenes: ch.1 (250) = S01; ch.2 (500) = S02 + S03; ch.3 (500) = S04 + S05; ch.4 (350) = S06;
ch.5 (300) = S07; ch.6 (300) = S08; ch.7 (350) = S09; ch.8 (300) = S10; ch.9 (400) = S11 + S12; ch.10 (300) = S13;
ch.11 (400) = S14; ch.12 (450) = S15; ch.13 (100) = S16.

Total ≈ **4,620 words** (revised 2026-12-01: S15 cut by ~100 words — cloud and cross-encoder sheets reduced to
named cards, two errata cards moved to exercises, S11's anchors to one line — and the freed words spent on the
Docker Desktop port-forwarding beat, the "code is baked in, so rebuild" beat, the 2b "no configuration" card and the
longer "previously"; still under the 4,700 split threshold) ≈ 26.6 narration minutes at 174 wpm → ≈ 34–35 minutes final (terminal typing, nine set-piece
builds, five 8-second timers, ten 3-second quick checks). Part 1 ≈ 17 min, Part 2 ≈ 18 min. (Chapter targets above are the season plan's; the scene numbers here supersede them.)
**If the script runs long, trim in this order:** S05's web-has-no-ENTRYPOINT footnote (move to exercise 5), S07's
eleven-bar chart (keep the three-colour grouping and its one-sentence caption), S11's `:?` sticky note (but keep
the 2b card), S03's arm64 beat (E8 owns it), S12's `just clean` line.
**Never trim** S02's "one process, two names" beat, S06's moving break line, S10's ghost runners, S14's dark AWS lane,
or S15's two locks: they are the episode. Past 4,700 words, apply the split rule (Length and parts).

---

## Pause-and-ponder moments

Five timed ponders (8 s, YELLOW timer; the AC215 density Conny confirmed, 3–5 per ~30 min) plus ten untimed quick
checks (a card for ~3 s, answered in the next sentence), so a question arrives about every 2 minutes (`AGENTS.md`
gate 3). Times are approximate final times within each part.

| # | scene (≈ time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| q1 | S02 (P1 ≈ 3:40) | quick | "Two containers both listen on 8080 inside. Clash?" | No: each has its own network card; only laptop doors must differ. |
| **P1** | S03 (P1 ≈ 5:50) | timed | "On a Mac, how many **Linux** kernels\nrun while `just up` is up?" | One, inside Docker Desktop's VM, shared by both containers. |
| q2 | S04 (P1 ≈ 7:10) | quick | "Why copy `pyproject.toml` and `uv.lock` *before* the code, in a separate step?" | Hold that thought: S06. |
| q3 | S05 (P1 ≈ 9:10) | quick | "`ingest` has no Dockerfile. What does it run?" | `careonex-data ingest`: data's image, another CMD. |
| q4 | S06 (P1 ≈ 10:40) | quick | "You `touch` `chunker.py` without changing it. What rebuilds?" | Probably nothing: contents, not timestamps (exercise 4). |
| **P2** | S06 (P1 ≈ 11:30, before run 3) | timed | "You add a comment to `app.js`. Predict which\nslab breaks, and whether `uv sync` re-runs." | `COPY web`; yes: `web`'s Dockerfile has no dependency-only layer. |
| q5 | S07 (P1 ≈ 13:50) | quick | "A library added, `uv lock` forgotten. Who notices?" | CI's `uv lock --check`, before any build. |
| q6 | S08 (P1 ≈ 16:00) | quick | "Why can't the fake caller just play `question.wav`?" | No speech recogniser without Nova (the fake counts bytes); and it isn't in the web image (`**/*.wav`). |
| q7 | S09 (P2 ≈ 2:50) | quick | "During a voice call under `just up`, how many containers run?" | Two; the voice agent is a library inside `web`. |
| **P3** | S10 (P2 ≈ 5:20) | timed | "Why might `docker compose run kb-sync status`\nre-run the whole pipeline?" | `depends_on` walks the chain back to `data`; hence `--no-deps`. |
| q8 | S11 (P2 ≈ 6:40) | quick | "What does `<<: *aws-env` do on `kb-sync`?" | Pastes the shared settings, then adds one. |
| q9 | S12 (P2 ≈ 8:40) | quick | "`docker compose run --rm --no-deps data whoami`, no `--profile`. Does `data` start?" | Yes: naming a service starts it. |
| q10 | S13 (P2 ≈ 10:50) | quick | "Inside `web`, `localhost:8080` → refused. Inside `retrieve`, the probe's `127.0.0.1:8080` → works. Why both?" | `127.0.0.1` is always *this* container; only retrieve listens on 8080. |
| **P4** | S14 (P2 ≈ 13:10) | timed | "`just up` says healthy. Your first question fails:\n'Token has expired'. Contradiction?" | No. Health checks never call AWS. |
| **P5** | S15 (P2 ≈ 16:30) | timed | "Either lock alone keeps AWS out.\nWhy build two?" | Defence in depth: lock 1 keeps credentials out; lock 2 catches any other route. |

## Recap: "Test yourself" (S16; answers in `exercises.md`)

1. Is a container a small VM? Answer for Linux, for a Mac with Docker Desktop, and for Fargate.
2. In `src/chunk/Dockerfile`, which layers rebuild when you edit `chunker.py`? When you edit `uv.lock`? Why is `web`
   different?
3. What is the difference between `pyproject.toml` and `uv.lock`, and what does `--frozen` promise?
4. Why does `web` build from `src/` and not from `src/web/`? Name one file that is therefore *not* in its image.
5. "What are your microservices?" — the textbook answer (two services over HTTP, plus a batch pipeline and a test),
   then ours, with the numbers 9, 8, 2 and 1 (and which "1": a service, in a heavier deploy image).
6. Why does `just run` pass `--no-deps`, if Compose already knows the order?
7. What do profiles change, and which command did Conny's `3fa3d40` make safe?
8. List what is real and what is fake in `just demo`, and name the two locks on the no-AWS door.
9. Which syntax would break deliverable 2b ("no configuration") if it appeared in `docker-compose.mock.yml`?
   (`${VAR:?message}`: Compose would refuse to start until a stranger set it.)

---

## Exercises (for `exercises.md`; on her laptop, exact commands)

Run from the root of a clone of `milestone4` with Docker Desktop running. **All eight exercises are free and make no
AWS call.** Exercises 1–2 need no Docker daemon; 3–8 build images (the first build downloads `python:3.12-slim`, the
`uv` image and every service's packages: a few hundred MB, once) and start containers. Stop everything at the end
with `just down`. Never commit an edit made here: each exercise that edits a file ends with `git checkout --`.

1. **Light switches (offline).**
   ```bash
   docker compose config --services
   docker compose --profile pipeline config --services
   docker compose --profile smoke config --services
   docker compose --profile '*' config --services          # quote the star, or your shell expands it
   docker compose -f docker-compose.yml -f docker-compose.mock.yml config --services
   ```
   Expect 2 / 8 / 3 / 9 / 2 names. Which service appears in no profile at all? (Two do.)
2. **Read the rendered seating chart (offline).**
   ```bash
   docker compose config | grep -B2 -A4 'host_ip'                                      # the two publish rules
   docker compose config | grep -c 'target: /home/app/.aws'                            # → 2
   docker compose -f docker-compose.yml -f docker-compose.mock.yml config | grep -c 'target: /home/app/.aws'   # → 0
   grep -rn 'CAREONEX_MOCK' docker-compose*.yml .env.example .github/workflows/ci.yml  # where it is *set* vs mentioned
   docker compose --profile pipeline config --format json \
     | python3 -c 'import json,sys; s=json.load(sys.stdin)["services"]; n="kb-sync"
   while n: print(n); n=next(iter(s[n].get("depends_on") or {}), None)'
   ```
   The last command prints the chain `kb-sync → validate → chunk → extract → ingest → data`: that is what
   `docker compose run kb-sync status` without `--no-deps` would start first. **Do not run that command itself**: it
   writes to S3 and starts a billed ingestion.
3. **Walls and a hidden kernel (free).**
   ```bash
   just demo
   docker compose top retrieve                                        # the host's view: large PIDs, user 1000 (on a Mac, the hidden VM's view)
   ps aux | grep -c '[u]vicorn\|[c]areonex-retrieve'                   # on a Mac: 0 — macOS's own ps doesn't list it
   lsof -iTCP:8080 -sTCP:LISTEN                                       # on a Mac: a Docker process holds the door, not python
   docker compose exec retrieve sh -c 'tr "\0" " " < /proc/1/cmdline; echo; id'   # inside: PID 1 is careonex-retrieve serve
   docker compose exec retrieve python -c "import os; print(os.getpid(), os.getuid())"   # a new process: small PID, uid 1000
   uname -sr                                                          # your Mac: Darwin
   docker info --format '{{.OperatingSystem}} · kernel {{.KernelVersion}} · {{.NCPU}} CPUs · {{.MemTotal}} bytes'
   ```
   Explain why the same process has two PIDs, why the kernel version is Linux on a Mac, and who holds port 8080 on
   macOS (settles the INFERRED port-forwarder beat in S13).
4. **One line of code, one changed layer (free).** With `just demo` running:
   ```bash
   curl -s localhost:8080/ | python3 -m json.tool | grep about
   touch src/retrieve/careonex_retrieve/app.py
   time docker compose -f docker-compose.yml -f docker-compose.mock.yml build --progress=plain retrieve 2>&1 | grep -cE ' CACHED$'
   sed -i.bak 's/Retrieval API of the CareOneX voice agent/Retrieval API (edited by me)/' src/retrieve/careonex_retrieve/app.py
   time docker compose -f docker-compose.yml -f docker-compose.mock.yml build --progress=plain retrieve 2>&1 | grep -E 'CACHED|COPY careonex_retrieve|uv sync'
   just demo && curl -s localhost:8080/ | python3 -m json.tool | grep about
   git checkout -- src/retrieve/careonex_retrieve/app.py && rm -f src/retrieve/careonex_retrieve/app.py.bak
   ```
   Did `touch` rebuild anything? Which step was the first not CACHED after the real edit? Then repeat with a comment
   added to `src/web/static/app.js` and `docker compose … build --progress=plain web`: does `uv sync` re-run?
5. **Same file, two images (free).**
   ```bash
   docker compose --profile smoke build voice-smoke
   docker run --rm --entrypoint ls careonex/voice-smoke:local -la /app/careonex_voice/fixtures
   docker run --rm careonex/web:local ls -la /app/voice/careonex_voice/fixtures
   ```
   The first lists `question.wav`; the second shows an empty folder or "No such file". Why does the `web` command
   need no `--entrypoint`?
6. **A name is not localhost (free).** With `just demo` running:
   ```bash
   docker compose exec web python -c "import socket; print(socket.gethostbyname('retrieve'))"
   docker compose exec web python -c "import urllib.request as u; print(u.urlopen('http://retrieve:8080/health').read())"
   docker compose exec web python -c "import urllib.request as u; u.urlopen('http://localhost:8080/health')"   # → Connection refused
   curl -s localhost:8080/health                                       # from the laptop: {"ok":true,"mock":true}
   docker network ls | grep _default
   ```
7. **Two locks (free).** With `just demo` running:
   ```bash
   docker compose exec web ls -la /home/app/.aws                       # lock 1: no such folder
   docker compose exec retrieve python -c "from careonex_retrieve import config; config.session()"   # lock 2: RuntimeError
   curl -s -X POST localhost:8080/retrieve -H 'content-type: application/json' \
     -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5,"program":"MLTSS","search_mode":"feedback"}' \
     | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["knowledge_base_id"], d["search_mode"], [p["score"] for p in d["passages"]])'
   ```
   Expect `mock baseline [0.733, 0.6, 0.533, 0.533, 0.467]`. Why does it say `baseline` when you asked for `feedback`?
   (Errata 5, moved here from the video.) And if the page's ready indicator ever times out in mock mode, notice that
   its message still suggests `aws sso login` (`app.js:202, 223`; errata 7).
   Then open `http://localhost:8765`, press the call button, say anything for a second, and watch the lookup indicator.
8. **Healthy is not "AWS works" (free: no request reaches AWS).** Stop the demo, then start the *real* stack with a
   profile that does not exist, skipping `just up`'s sign-in check on purpose:
   ```bash
   just down
   AWS_PROFILE=nobody docker compose up --build --wait retrieve web && docker compose ps     # both (healthy)
   curl -s -X POST localhost:8080/retrieve -H 'content-type: application/json' -d '{"query":"income limit MLTSS","top_k":5}'
   docker compose logs retrieve | tail -5
   just down
   ```
   Expect both services healthy and the lookup answering `503 knowledge_base_unavailable` (INFERRED: boto3 fails on
   the unknown profile before any network call; the log shows why). This is P4 made real, for free.

A real lookup against Bedrock (`just up` + one `curl`) costs fractions of a cent; it belongs to E4 (capture A8).

---

## Needs a live capture (Conny runs these; local Docker, free; raw output to `references-private/`, only checked copies committed, tag MEASURED for local captures, CAPTURED LIVE + date for the one AWS read)

All optional: every scene works without them, using the rendered config (MEASURED) and TEAM NOTES. Local captures
show no ids, but check every frame for the laptop's user name in paths (`/Users/<you>/…`) and blur it.

| Task | Scene | Command | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **L4-a** | S12 | the five `config --services` lines of exercise 1 | the terminal, for the switchboard's typed lines | nothing (no ids); crop the prompt if it shows a user name |
| **L4-b** | S01, S14 | `just demo` then `docker compose ps` (and once with `just up`, signed in) | the real `127.0.0.1:8080->8080/tcp` and `(healthy)` lines, to replace the "rendered" line in the hook | `just up`'s output has no ids; check anyway |
| **L4-c** | S02 | exercise 3's `top`, `/proc/1/cmdline`, `id`, `getpid` lines, plus `docker info` | the two PIDs of one process; uid 1000; the Linux kernel version on a Mac | host user name in `top`'s output if any |
| **L4-d** | S06 | exercise 4: `time` for an unchanged rebuild, after `touch`, after the one-line edit; and for `web` after a JS comment | three to four timings and the first non-CACHED step each time (settles the `touch` INFERRED and the clocks on V-G) | paths with the user name |
| **L4-e** | S14 | `time just up` (signed in) or `time just demo`; then `docker inspect --format '{{json .State.Health}}' "$(docker compose ps -q retrieve)"` and the same for `web` | the total seconds and each probe's start time and exit code (settles "red, red, green" vs green on the first probe) | none expected |
| **L4-f** | S09 | `docker image ls 'careonex/*'` and `docker system df -v \| head -30` | today's eight image sizes and the shared-layer saving (replaces the 2026-10-20 sizes) | none expected |
| **L4-g** | S15 | DevTools → Network → WS on one `just demo` call (the season's L2), or `docker compose logs web retrieve` around the call | the one real `POST /retrieve` from `web` during the scripted turn | none expected |
| **A13** (optional, AWS read, free) | S10 | after `aws sso login --profile careonex-team`: `ACCT=$(aws sts get-caller-identity --query Account --output text); CFG=$(aws s3 cp "s3://ac215-program-kb-$ACCT/config/knowledge-base.json" -); KB=$(echo "$CFG" \| jq -r .knowledge_base_id); DS=$(echo "$CFG" \| jq -r .data_source_id); aws bedrock-agent list-ingestion-jobs --knowledge-base-id "$KB" --data-source-id "$DS" --max-results 1 --sort-by attribute=STARTED_AT,order=DESCENDING --query 'ingestionJobSummaries[0].[startedAt,status,statistics]'` | the date and document counts of the last ingestion (replaces season 1's "232") | never echo `$ACCT`, `$CFG`, `$KB` or `$DS`; the query prints none of them; tag CAPTURED LIVE + date |

**Never for this episode:** `docker compose run` of any pipeline step without `--no-deps` (it writes to S3 and bills
an ingestion); `just run`; `just smoke` (calls Nova); `just ui-cloud` / `just smoke-cloud` (need a secret value and
the service is deleted); anything printing `docker compose config` *without* checking it for a real `HOME` path and,
for the cloud file, the deployed hostname (`docker-compose.cloud.yml:9,13` holds it in plain text — never film it;
the full list of files holding it is under "Things never to do").

---

## Glossary of new terms (one intuitive sentence each)

- **Virtualization**: making one physical computer look like several.
- **Process**: one running program, with a number (PID) on the computer's process list.
- **Kernel**: the core of the operating system that talks to the hardware; the building's foundation.
- **Container**: an ordinary process that the kernel puts behind walls (its own files, process list, network, users)
  and on a meter; an apartment.
- **Namespace**: a kernel feature that gives a process its own private view of one thing (files, PIDs, network); one
  wall of the apartment.
- **cgroup**: a kernel feature that counts and caps CPU and memory; the apartment's meter and breaker.
- **PID 1**: the first process inside a container's walls — for us, the program the image starts.
- **VM (virtual machine)**: a whole computer in software, with its own kernel; a separate house.
- **Hypervisor**: the software that runs VMs; the landlord who splits the land into plots.
- **Docker Desktop's VM**: the small Linux VM that Docker Desktop hides on a Mac or Windows PC, inside which all
  containers run.
- **microVM (Fargate)**: a very small, fast-starting VM; AWS gives each Fargate task one (INFERRED; E8).
- **Docker**: the tool that builds images and runs containers.
- **Dockerfile**: the recipe that builds an image, one instruction per line.
- **Image**: the frozen, read-only result of a Dockerfile: a stack of layers plus settings; a sealed meal kit.
- **Layer**: one saved step of an image; reused while its instruction and inputs are unchanged.
- **Build cache**: Docker's memory of every layer it has built.
- **Cache mount** (`RUN --mount=type=cache`): a folder kept between builds (uv's download cache) that never ends up in
  the image.
- **BuildKit**: Docker's modern builder, the one that reads `# syntax=` and cache mounts.
- **Base image**: the image a Dockerfile starts `FROM` (`python:3.12-slim`).
- **Tag**: a movable name for an image (`careonex/retrieve:local`, `python:3.12-slim`); a sticky note.
- **Digest**: the exact fingerprint of an image (`sha256:…`); it never moves.
- **Build context**: the folder a build is allowed to read; `src/<name>/` for seven services, `src/` for `web`.
- **`.dockerignore`**: the "don't pack these" list for a build context.
- **ENTRYPOINT / CMD**: the program a container runs / its default argument, which Compose's `command:` replaces.
- **EXPOSE**: a note in the image saying which port the program listens on; it opens nothing by itself.
- **Non-root user**: running as an ordinary user (`app`, uid 1000) instead of the all-powerful root.
- **uv**: a fast Python package manager that installs exactly what a lockfile says.
- **`pyproject.toml`**: a service's wish list of libraries, plus its name and commands.
- **`uv.lock`**: the receipt: every package, exact version and fingerprint.
- **`--frozen`**: "install the receipt exactly; never re-shop."
- **`uv lock --check`**: "does the receipt still match the wish list?" — CI asks it in every folder.
- **Optional extra**: an add-on group of libraries installed only when asked for (`cross-encoder`, `mic`).
- **Path dependency**: `web` uses the `voice` package straight from the sibling folder, not from the internet.
- **Library (vs service)**: code that runs inside another program's box and has no port of its own.
- **Microservice (textbook)**: an independently deployable service that talks to others over the network; we have
  two (`web` → `retrieve` over HTTP). "One job, one box" is our *reason* for splitting the pipeline, not the
  definition.
- **Bridge**: `src/web/server.py`, the program that serves the page and relays the browser's microphone (a WebSocket)
  to the voice agent; see E3.
- **uvicorn / FastAPI**: uvicorn is the web server that runs our FastAPI apps (retrieve and the bridge); FastAPI is the
  Python framework the apps are written in.
- **Intake**: the callback form the voice agent saves as JSON when a caller wants a person to call back; see E4.
- **Docker Desktop port forwarder**: the piece that carries `127.0.0.1:<port>` on macOS into the hidden VM (INFERRED).
- **One-shot job**: a container that does one thing and exits (the six pipeline steps).
- **Long-running service**: a container that waits for requests until stopped (`retrieve`, `web`).
- **Smoke test**: a quick "does it switch on without smoking" run (`voice-smoke`).
- **Docker Compose**: a YAML file plus a command that starts several containers together; the seating chart.
- **Compose service**: one named entry in that file; one or more containers from one image.
- **YAML anchor / alias / merge (`&`, `*`, `<<:`)**: define a block once, reuse it, or paste it and add to it.
- **`${VAR:-default}` / `${VAR:?message}`**: "use your value, else this one" / "refuse to start without a value".
- **`.env`**: a git-ignored file Compose reads for those `${…}` values.
- **Profile**: a label that keeps a service switched off unless its profile is on or it is named.
- **`depends_on`**: "start me after X" — after X exited OK, or after X is healthy.
- **`--no-deps`**: "start only this service, not what it depends on."
- **Health check**: a tiny command Docker runs every few seconds inside a container to ask "are you listening?"
- **`start_period`**: a grace time during which failed health checks don't count.
- **`up --wait`**: start in the background and return only when every service is healthy.
- **Publish rule** (`127.0.0.1:8080:8080`): which laptop door leads to which container door, and who may use it.
- **Compose network**: a private network per project, where service names work as hostnames.
- **Service DNS**: Docker's phone book that turns `retrieve` into the container's address.
- **Bind mount**: lending a laptop folder to a container (`~/.aws`, `./data`).
- **Writable layer**: the thin scratch layer on top of a running container; it disappears with the container.
- **Override file**: a second compose file stacked with `-f` that changes a few keys; later files win.
- **`!reset` / `!override`**: Compose tags that clear or replace a list instead of merging it (2.24.4+).
- **Mock mode**: the whole app with fakes in place of AWS (`just demo`).
- **Fake**: a stand-in with the real interface that does no real work (the scripted voice provider, the 14-passage
  retrieve).
- **Tripwire**: code that fails loudly if a forbidden thing is attempted (`config.session()` in mock mode).
- **`just` recipe**: a named shortcut for a few shell lines (`just up`).
- **`buildx bake`**: build many images from one file in one go (CI's build job).
- **Emulation**: running code built for another CPU type, slowly (amd64 on Apple silicon).

## Misconceptions to address

1. **"A container is a small VM."** It's a walled process on a shared kernel; on a Mac they all live in one hidden
   VM; on Fargate each task gets a microVM (S02–S03).
2. **"Our app is nine microservices calling each other."** Two services, six jobs, one test; the jobs talk only
   through the bucket; the voice agent is a library in `web` (S09–S10).
3. **"There is a voice container."** There never was one for the live call; `voice-smoke` is a test (S09).
4. **"Every edit rebuilds the whole image."** Only from the first changed layer up; code edits skip the install —
   except in `web` (S06).
5. **"`touch` forces a rebuild."** Contents decide, not timestamps (S06, exercise 4; INFERRED until run).
6. **"`pyproject.toml` pins our versions."** It states ranges; `uv.lock` pins (S07).
7. **"`python:3.12-slim` is pinned."** It's a moving tag on the 3.12 line (Errata).
8. **"`depends_on` runs our pipeline in order."** The justfile does, with `--no-deps` (S10).
9. **"`0.0.0.0` inside the container means exposed to the café."** The publish rule decides (S13, E1).
10. **"`localhost` works between containers."** Inside `web`, localhost is `web` (S13).
11. **"Healthy means AWS works."** Healthy means listening; AWS is checked at the first call (S14). And web's
    `(healthy)` does not even mean retrieve is up: `/api/status` returns 200 either way, with `retrieval_running`
    true or false; web waits for retrieve only once, at start (S14, station 7).
12. **"`start_period` delays the health check."** It's a grace period for failures (S14).
13. **"Mock mode is just a different `.env`."** It's a separate file, with two locks, set nowhere else (S15).
14. **"Mock mode tests nothing real."** Everything but Nova and Bedrock is real, including the HTTP call (S15).
15. **"Our AWS keys are in the images."** Nothing secret is baked in; `~/.aws` is lent at run time, and not at all in
    mock mode (S05, S13, S15).
16. **"M4 is when we containerized."** Containers date from 10-04 (M2); M4 decided which start, when they're ready,
    who can reach them, and whether AWS is needed (S01, S12, S14, S15).
17. **"I edited `app.py`; `localhost` should show it."** Code is baked in, not mounted: nothing changes until a
    build makes a new image and Compose recreates the container (`just up` / `just demo` pass `--build`) (S08).
18. **"Everything runs in a container."** Tests, evaluation and the SageMaker launcher run on the laptop with uv (S09).

---

## SOURCES (every on-screen fact)

Paths relative to the CareOneX repo at `milestone4` @ `b75a300` unless marked. "Rendered" = `docker compose config`,
Compose v5.7.1, offline, 2026-11-30.

| On-screen fact | Source | Tag |
| --- | --- | --- |
| Before 11-23 no service had a profile; nine services incl. `voice` (smoke test, `careonex-voice-smoke`) | `git show 3fa3d40^:docker-compose.yml` (whole file; `voice:` line 102); `git show 3fa3d40^:src/voice/Dockerfile:14` | READ IN CODE |
| "Today plain `docker compose up` also starts the pipeline, which writes to S3 and runs Bedrock ingestion" | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:26` | TEAM NOTES |
| kb-sync starts an ingestion job | `src/kb-sync/careonex_kb/provision.py:147` | READ IN CODE |
| Profiles added; "`just status` re-ran the pipeline first" | commit `3fa3d40` (2026-11-23, Conny's account) message | TEAM NOTES |
| M2 `docker compose ps`: retrieve `0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp` (healthy); web `127.0.0.1:8765` without (healthy) | `docs/milestone2/running-instances.md:1, 6-7` (captured 2026-10-20 02:25 UTC) | TEAM NOTES |
| Retrieve published on 127.0.0.1; web health check; "exits 0 in 16 s" | commit `49d9253` message; `docker-compose.yml:101-104, 156-163` | TEAM NOTES; READ IN CODE |
| Both ports `host_ip: 127.0.0.1`; network `<project>_default` | rendered config | MEASURED |
| Owner of workstream 3 is Conny; M4 deliverable row "Containerized, one command, no configuration … Conny" | `3-one-command-mock-mode.md:3`; `README.md:224` | TEAM NOTES |
| `uvicorn.run(…, host="0.0.0.0", …)` | `src/retrieve/careonex_retrieve/cli.py:27` | READ IN CODE |
| `useradd --uid 1000 app`, `USER app`, ENTRYPOINT/CMD of retrieve | `src/retrieve/Dockerfile:16-17, 21-22` | READ IN CODE |
| Namespaces / cgroups / shared kernel | general Linux; settled visibly by capture L4-c | INFERRED |
| "Give Docker Desktop at least 4 GB of memory"; exit 137 | `README.md:145` | TEAM NOTES |
| Docker Desktop runs containers inside one Linux VM | general Docker Desktop design; exercise 3 | INFERRED |
| amd64 vs arm64, `exec format error`, emulated build slow | `deploy/retrieve/README.md:104-113` | TEAM NOTES |
| Fargate task = microVM | AWS public descriptions; E8 | INFERRED |
| The data Dockerfile, all 36 lines | `src/data/Dockerfile:1-36` | READ IN CODE |
| Six of the other seven follow the pattern (chunk shown); `web` is the exception | `src/{extract,chunk,validate,kb-sync,retrieve,voice}/Dockerfile`, `src/chunk/Dockerfile:1-14`; `src/web/Dockerfile:7-10, 16` | READ IN CODE |
| V-G slab count: 7 slabs + 2 settings strips; chunker edit → 4 slabs + lower strip cached, 3 rebuilt | `src/chunk/Dockerfile:1-14` | READ IN CODE (count); INFERRED (cache behaviour) |
| `useradd` line also runs `chown -R app:app /app /data` (why it sits after the code) | `src/chunk/Dockerfile:10`; `src/retrieve/Dockerfile:16` | READ IN CODE |
| Retrieve edit: `COPY careonex_retrieve`, then project `uv sync`, then `useradd … chown` | `src/retrieve/Dockerfile:13-16` | READ IN CODE |
| Images carry no kernel; ours 317–740 MB on 2026-10-20 | `docs/milestone2/running-instances.md` | TEAM NOTES |
| Catalog baked into the data image; edit needs a rebuild | `src/data/Dockerfile:20, 31`; `justfile:34-35` | READ IN CODE |
| Compose `command:` for data and ingest; ingest has no `build:` | `docker-compose.yml:34, 37-44` | READ IN CODE |
| `~/.aws` lent at `/home/app/.aws`, read-write "so botocore can refresh it" | `docker-compose.yml:19-24` | READ IN CODE |
| `web` has no ENTRYPOINT, `CMD ["python", "server.py"]` | `src/web/Dockerfile:16` | READ IN CODE |
| Chunk layer order; web layer order (no dependency-only layer) | `src/chunk/Dockerfile:6-10`; `src/web/Dockerfile:7-10` | READ IN CODE |
| `CHUNKER_VERSION = "6"` | `src/chunk/careonex_chunk/chunker.py:19` | READ IN CODE |
| What rebuilds after each edit; `touch` rebuilds nothing | BuildKit cache rules; capture L4-d, exercise 4 | INFERRED |
| extract's direct dependencies | `src/extract/pyproject.toml:7-12` | READ IN CODE |
| retrieve's `cross-encoder` extra (`torch==2.14.0`); CPU-only torch on Linux | `src/retrieve/pyproject.toml:17-20, 33-41` | READ IN CODE |
| `ARG EXTRAS`, "uv sync removes what the request does not name" | `src/retrieve/Dockerfile:5-15` | READ IN CODE |
| 11 lockfiles, 12,458 lines (per-file counts) | `wc -l` on every `uv.lock` | MEASURED |
| Package counts (chunk 30, extract 45, web 47, retrieve 68, reranker 98) | `grep -c '^\[\[package\]\]' src/*/uv.lock` (2026-12-01) | MEASURED |
| torch is locked by retrieve (opt-in extra), the reranker trainer and the integration tests | `grep -l 'name = "torch"' */uv.lock` → `src/reranker`, `src/retrieve`, `tests/integration`; `docker-compose.cross-encoder.yml:12-15` (`EXTRAS: cross-encoder`); `deploy/retrieve/Dockerfile:3` | MEASURED; READ IN CODE |
| 11 lockfiles = 9 code folders + 2 test folders; `ingest` has no lock, `reranker` no service | `git ls-files '*uv.lock'`; rendered config | MEASURED |
| `reranker` has no Dockerfile | `ls src/reranker` | MEASURED |
| `uv lock --check` in every folder; `uv sync --frozen` in CI | `.github/workflows/ci.yml:32, 77` | READ IN CODE |
| web context `./src`, "the bridge depends on the sibling voice package" | `docker-compose.yml:137-139` | READ IN CODE |
| voice-smoke context `./src/voice` | `docker-compose.yml:116` | READ IN CODE |
| Path dependency on `../voice`; "The Docker build context is src/ for the same reason" | `src/web/pyproject.toml:10, 13-16` | READ IN CODE |
| `src/.dockerignore` contents (`**/tests`, `**/data`, `**/*.wav` …) | `src/.dockerignore:1-8` | READ IN CODE |
| Per-service `.dockerignore` (no `*.wav`) | `src/voice/.dockerignore` (and six siblings) | READ IN CODE |
| `question.wav` exists; smoke test reads it; its question | `src/voice/careonex_voice/fixtures/question.wav`; `smoke.py:3-4, 35` | READ IN CODE |
| "The fake provider can't read it." | `3-one-command-mock-mode.md:66-68` (the quote is on line 68) | TEAM NOTES |
| The fake never decodes audio; counts bytes, then reads its script | `src/voice/careonex_voice/providers/fake.py:1-6, 19-20, 51-54` | READ IN CODE |
| Code is not mounted; `just up`/`just demo` rebuild with `--build` | `docker-compose.yml:19-24` (only `~/.aws`, `./data`); `justfile:15, 26` | READ IN CODE |
| Fake: 16,000-byte trigger, scripted MLTSS question, generated tone | `src/voice/careonex_voice/providers/fake.py:18-28, 51-71` | READ IN CODE |
| 9 services, 8 images, `ingest` reuses data's image, 2 default | rendered config; `checks/compose_facts.sh` | MEASURED |
| "the live voice agent runs inside `web`" | `docker-compose.yml:112-113`; `src/web/server.py:23-28` (sibling on `sys.path`), `:205-206` (`careonex_voice` imports); commit `07349cc` | READ IN CODE; TEAM NOTES |
| Tests, evaluation and the SageMaker launcher run on the laptop with uv | `justfile:131-132` (`test-chunk`), `:173-178` (`reval`, `rerank`); `.github/workflows/ci.yml:77` | READ IN CODE |
| One container per step (course template) | commit `87b87f0` message (2026-10-19); `AGENTS.md:9` | TEAM NOTES |
| Image sizes on 2026-10-20 | `docs/milestone2/running-instances.md` | TEAM NOTES |
| One of our services ever ran on AWS: retrieve (11-11 → 11-26, deleted), as the deploy image `FROM careonex/retrieve:cross-encoder` + a model; the training script also ran on AWS in AWS's PyTorch container | season plan "Start here" and E7; `history` digest §1.3; `deploy/retrieve/Dockerfile:3-4`; `src/reranker/careonex_reranker/launch.py` | TEAM NOTES; READ IN CODE |
| `just run`: six `--no-deps` lines; "raced" comment | `justfile:34-46` | READ IN CODE |
| `depends_on: service_completed_successfully` chain | `docker-compose.yml:40-41, 51-52, 62-63, 74-75, 85-86`; rendered JSON | READ IN CODE; MEASURED |
| `--no-deps` in `run` and the "raced" comment since 10-19 (Nadir, `bd8d8ce`; validate step `c3eb863`); before that `run` was `up --abort-on-container-exit` (10-04 `c7aa75f`, 10-10 `23cde75`); added to status/whoami/snapshot 11-23 (Conny, `3fa3d40`) | `git log --all -S'raced'`; `git log --all -S'--no-deps' -- justfile Makefile`; `git show c7aa75f:Makefile`, `git show 23cde75:justfile` | READ IN CODE |
| `environment: *aws-env` on five services; `<<: *aws-env` + extras on four | `docker-compose.yml:32, 42, 53, 64, 76`; `:88, 98, 121, 144` | READ IN CODE |
| Every `${…}` in the base and mock files has a `:-` fallback (except `${HOME}`); `:?` only in cloud/cross-encoder sheets; "no manual configuration" | `grep -n '\${' docker-compose.yml docker-compose.mock.yml \| grep -v ':-'` → line 22 only; `3-one-command-mock-mode.md:17, 63-64` | MEASURED; TEAM NOTES |
| `just whoami` passes `--profile pipeline` | `justfile:83-84` | READ IN CODE |
| 25 catalog sources | `src/data/catalog/ragfile_list.csv` (25 data rows) | MEASURED (digest) |
| Anchors, `${VAR:-default}` | `docker-compose.yml:12-24, 81-91` | READ IN CODE |
| `${VAR:?message}` | `docker-compose.cloud.yml:10, 14`; `docker-compose.cross-encoder.yml:22` | READ IN CODE |
| Profile rule ("a service named on the command line … starts whatever its profile") | `docker-compose.yml:1-5` | READ IN CODE |
| 2 / 8 / 3 / 9 services; mock override 2 | `docker compose config --services` ×5 | MEASURED |
| `just build` with both profiles; `just clean` with `"*"` | `justfile:9-10, 185-186` | READ IN CODE |
| web listens on 0.0.0.0 in the container, published on 127.0.0.1 | `src/web/Dockerfile:13-14`; `docker-compose.yml:154-155` | READ IN CODE |
| `CAREONEX_RETRIEVE_URL: http://retrieve:8080` | `docker-compose.yml:122, 145` | READ IN CODE |
| "inside Compose the retrieve service is a hostname, not localhost" | `src/web/server.py:59` | READ IN CODE |
| Intakes in `$CAREONEX_DATA_DIR/intakes` → `./data/intakes/` on the host; git-ignored | `src/voice/careonex_voice/config.py:16-19`; `.gitignore:36, 39` | READ IN CODE |
| `just up` recipe and its three echo lines | `justfile:12-18` | READ IN CODE |
| retrieve probe (urllib GET `/health`, 5 s / 3 s / 10 retries) | `docker-compose.yml:105-109` | READ IN CODE |
| "Python, not curl, because the slim image has no curl" | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:820` | TEAM NOTES |
| web probe `/api/status`, `start_period: 10s`, comment | `docker-compose.yml:156-163` | READ IN CODE |
| `web` and `voice-smoke` wait for `service_healthy` | `docker-compose.yml:118-119, 141-142` | READ IN CODE |
| lifespan makes no AWS call; Bedrock client made lazily | `src/retrieve/careonex_retrieve/app.py:41-50, 58-62` | READ IN CODE |
| `/health` → `{"ok": true}` (`"mock": true` in mock mode) | `app.py:91-99` | READ IN CODE |
| `/api/status` fields, 0.35 s TCP check, "AWS access is checked when the conversation begins"; returns 200 whether or not retrieve answers (`retrieval_running` false) | `src/web/server.py:51-74` | READ IN CODE |
| The health probes call the container's own `127.0.0.1` | `docker-compose.yml:106, 160` | READ IN CODE |
| Docker Desktop forwards `127.0.0.1:<port>` on macOS into its VM; file sharing for mounts | general Docker Desktop design; exercise 3's `lsof` | INFERRED |
| Health check and `service_healthy` (for the old `voice`) born 10-04 (`56d9958`); web's `service_healthy` 10-19 (`804cb13`); web probe 11-23 (`49d9253`) | `git log --all -S'service_healthy' -- docker-compose.yml`; `git show 56d9958:docker-compose.yml:93-94` | READ IN CODE |
| The per-second composition of the ≈ 16 s | 5 s interval, lazy client; capture L4-e | INFERRED |
| Sessions last 8 hours; "Token has expired" → `aws sso login` | `README.md:142, 212` | TEAM NOTES |
| `just demo` recipe | `justfile:24-28` | READ IN CODE |
| The mock override file, its comments and keys | `docker-compose.mock.yml:1-28` | READ IN CODE |
| 0 `~/.aws` mounts in the rendered mock config (2 in the base) | rendered config | MEASURED |
| `CAREONEX_MOCK` set only in the mock file; mentioned in `.env.example:63`, `ci.yml:3` | `grep -rn` | MEASURED |
| `config.session()` raises in mock mode | `src/retrieve/careonex_retrieve/config.py:16-24` | READ IN CODE |
| `/retrieve` validated and key-checked, then `mock.search` | `app.py:137-141` | READ IN CODE |
| Mock scoring rule; 14 passages; top five 0.733, 0.6, 0.533, 0.533, 0.467, all the curated NJ summary; first passage text "$2,982 per month" | `mock.py:19-54`; `mock_corpus.json`; `checks/mock_scores.py` | READ IN CODE; MEASURED |
| Reply says `baseline` / `rerank_mode: none` regardless | `app.py:141`; `retriever.py:57, 63` | READ IN CODE |
| The request body the fake sends | `containers-local` digest §11 hook 1 (`retrieval.py:30-36, 77-98`; `fake.py:60`) | READ IN CODE |
| Bridge refuses a real provider in mock mode | `src/web/server.py:211` | READ IN CODE |
| Mock commits: `cabdaab`, `eacd413`, `e1c28af` (11-23, Conny); "healthy in 15 s … no AWS traces" | `git log --diff-filter=A`; `e1c28af` message | READ IN CODE; TEAM NOTES |
| CI runs the mock stack and refuses non-mock | `.github/workflows/ci.yml:199, 209-211` | READ IN CODE |
| Cloud override re-points web to `<SERVICE_URL>` with a key; service deleted | `docker-compose.cloud.yml:1-14` (host masked); `README.md:186-189` | READ IN CODE; TEAM NOTES |
| Cross-encoder override: EXTRAS, own tag, read-only model mount | `docker-compose.cross-encoder.yml:12-22` | READ IN CODE |
| Ready-timeout text mentions SSO | `src/web/static/app.js:202, 223` | READ IN CODE |
| Mock intakes not kept after `just down` | no `/data` mount in mock mode | INFERRED |
| No Kubernetes anywhere | `grep -rIilwE 'kubernetes\|kubectl\|k8s' --exclude-dir=.git .` → nothing (2026-12-01). (Without `-I -w`, "k8s" matches by chance inside base64/binary data: three brand SVGs, an excalidraw file, a PNG) | MEASURED |
| AC215 lecture chapter times | video repo `videos/ac215-l0{1,2,3,4,9}-*/output/chapters.txt` | TEAM NOTES (video) |

## Errata to state (kindly, with the fix)

1. **`design.md:297`** says "`depends_on` keeps the order (`service_completed_successfully` for the pipeline …)".
   The team's `just run` bypasses it with `--no-deps`; the justfile's line order is the real order. Fix: "the justfile
   runs them in order; `depends_on` is the backup for a plain `docker compose --profile pipeline up`." (S10)
2. **`README.md:69`** calls the base image "pinned python:3.12-slim". It is a moving tag on 3.12 (and `uv:0.12` too).
   Fix: "pinned to Python 3.12" — or pin a digest. (S04)
3. **`README.md:59`** "The eight containers". Eight images, nine services, two by default. Fix the alt text. (S09)
4. **`docker-compose.yml:112`** comment "Nova 2 Sonic"; default is Nova 2.5 (`:149`). Also two services numbered "7"
   (`:93`, `:112`). (S09)
5. **Mock reply's `search_mode`** always says `"baseline"` (and `rerank_mode: "none"`) whatever the request asked
   (`app.py:141`). Harmless; the JSON can mislead. (exercise 7; no longer a video card)
6. **Mock intakes vanish** at `just down`: no `/data` mount in mock mode, so a demo's saved callback stays in the
   container's writable layer (INFERRED; settle: save one in `just demo`, `ls data/intakes`, `just down`). (S15)
7. **The page's ready-timeout message** suggests `aws sso login` even in mock mode (`app.js:202, 223`). (exercise 7;
   no longer a video card)
8. **Season-plan wording, corrected here:** the old `docker compose up` started the six jobs *and* a Nova smoke call;
   `exec … getpid()` is not PID 1; `touch` does not rebuild; the `up --wait` probes are most likely green on the first
   try; the fake caller follows a script because nothing turns speech into words without Nova, not because the WAV
   is missing from the image (see the conflict table). (S01, S02, S06, S08, S14)

## Costs and teardown

- **Free in this episode:** every scene and every exercise. `just demo` makes no AWS call (two locks); `just up` makes
  one free STS call before starting and **no** AWS call until a question is asked.
- **What would cost money (shown, never run):** a plain `docker compose up` before 11-23 on a **signed-in
  teammate's** laptop (a grader without AWS sign-in would only see credential errors) (S3 writes, a Bedrock
  ingestion with Titan embeddings, a Nova Sonic smoke call — GOLD coins in S01); `just run` (the same pipeline); `just
  smoke` (Nova); a real lookup under `just up` (fractions of a cent; E4).
- **Disk, not money:** eight images (≈ 3 GB listed in the M2 snapshot, less on disk thanks to shared base layers;
  capture L4-f). `docker image rm 'careonex/…'` or `docker system prune` reclaims it.
- **Teardown:** `just down` (the app); `just clean` (every profile, `--remove-orphans`).

## Things never to do (on screen)

- Series list: no account ids, no SSO portal URL, no KB or data-source ids, no secret values, no e-mail addresses, no
  console screenshots (draw an `illustration`), no CareOneX logo until the team agrees, no hand-typed output passed off
  as captured.
- **Never film these unblurred; they hold the deployed hostname in plain text** (`grep -rln` for the ECS hostname
  suffix, 2026-12-01): `docker-compose.cloud.yml:9, 13`; `src/retrieve/API.md:14`; `README.md` around lines 335/344;
  `deploy/retrieve/README.md` (the "Service URL" row near the top, line 12 — S03 crops this file to lines 104-113
  only); `docs/milestone3/team-tasks/2-deployment-ecs-express.md`; `docs/milestone3/iam/m3-request/README.md`. On
  screen it is always `<SERVICE_URL>`.
- Never show a rendered `docker compose config` without replacing the real `HOME` path (`/Users/<you>/.aws`) — it
  contains the user name.
- Never show the bucket name with the real account: always `ac215-program-kb-<TEAM_ACCOUNT_ID>`.
- Never run, even to film the error: `docker compose run <pipeline step>` without `--no-deps`, `just run`, `just
  smoke`, `get-secret-value`.
- Never draw the voice agent as its own container, or the reranker as a service; never use TEAL for containers.
- Never say "the M4 containers" as if containers were new in M4; stamp M2 (10-04 / 10-19) on the Dockerfiles.

## Notes for script and scene authors

- **Authorship, gently:** say "you" for `3fa3d40`, `49d9253`, `e1c28af`, `07349cc`, the mock retrieve and the fake
  provider; say "Nadir" for the Dockerfiles, Compose, the pipeline containers and `just run`'s `--no-deps` (10-19); say
  "Marco's bridge" for `src/web`'s origin. The `--no-deps` on `status`/`whoami`/`snapshot` is hers.
- **Numbers for the ear:** "nine services, eight images, two by default, one service ever on AWS: retrieve, as a
  heavier deploy image (E8); our training script also ran there, inside AWS's own container (E7)" is the episode's
  refrain; say it in S09 and S16 word for word.
- **Paths:** read as words ("source slash retrieve"), spelled exactly on screen. Never read hashes aloud; show them on
  the ribbon.
- **Spoken flags:** "dash dash no deps", "dash dash wait", "dash dash frozen"; "uv" as "you-vee"; "cgroups" as
  "see-groups"; `!reset` as "reset tag".
- **Part 2 must stand alone:** the M4 fast track skips E1 and Part 1, so its ~40-second "previously" carries the four
  ideas it needs (walled process; layered image with code baked in; ENTRYPOINT + `command:`; the publish rule and the
  café fence), and S09 defines bridge, uvicorn and intake.
  Don't reference Part 1 scene numbers in Part 2 narration.
- **Kit reuse:** `laptop()`, `terminal()`, `sticky()` (env vars, S04/S11), `code_panel()`, `container()`, `store()`,
  `bucket_frame()` (S10), `what_is()` cards for the glossary terms in S02 and S09.
- **Live block (`live:` in `video.yaml`)**, refresh before the final render: today's image sizes (L4-f); the `up`
  timings (L4-e); whether the team fixed errata 1–4 before the freeze; whether the deleted cloud service is recreated
  for M5 (it would change the cloud sheet's stamp).
- **Don't spoil later hooks:** never explain the cloud sheet's re-pointed URL (E8's hook) or that the WAV/fake mic
  asks a different question from the transcript (E11's hook).
- **Left for `exercises.md`, not the video:** the uid-on-Linux-hosts caveat (files in `./data` owned by 1000); Windows'
  `$env:HOME = $HOME`; `Dockerfile.swap-model` as "a new top layer hides, it doesn't shrink" (E8 uses it); the
  `web/server.py:61` port-80 probe quirk for HTTPS URLs.

## Open questions

1. **Probe colours and the 16 s breakdown**: green on the first probe, or red first? Settled by capture L4-e; until
   then S14's timeline is drafted green-first and tagged INFERRED.
2. **`touch` vs a real edit** for BuildKit's cache: settled by exercise 4 / L4-d; the V-G footnote stays PURPLE until
   then.
3. **Today's image sizes** vs the 2026-10-20 snapshot (L4-f), and how much the shared base layers save.
4. **The vector count today** (A13, optional AWS read) to replace season 1's "232" on the then-vs-now strip in S10; if
   Conny prefers not to run it, S10 says "rebuilt from `chunks/`; count not re-measured".
5. **Will errata 1–4 be fixed before the 12-01 freeze?** If so, show them as "fixed on …" instead of errata cards.
6. **Exercise 8's expected 503**: INFERRED from `app.py:142-146` catching the profile error; confirm once, and if
   boto3 behaves differently (e.g. 500), change the expected output rather than the lesson.
7. **Should Part 2 ship first** (as part of the M4 fast track) before Part 1 is animated? It is written to stand
   alone; decision for Conny.
8. **Fargate microVM wording**: E8 settles whether we say "Firecracker" by name; here it stays "a tiny VM per task",
   PURPLE.
