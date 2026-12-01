# Brief · CareOneX S2 E12 — Milestone 4 decoded: what does a stranger see between `git clone` and a working page, and can every one of us defend each second of it?

The design of this video, written before the script (revised 2026-12-01 after review), and **written first, on 2026-11-30, as Conny's study sheet
for the Milestone 4 hand-in and talk**. The video itself is produced last in the season, after E0 to E11 exist.
Series rules: `videos/careonex-series/SEASON2.md` (season plan, sections "Start here", "Milestone 4 in plain words"
and "E12"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates), `docs/STYLE_GUIDE.md`.
Facts: the season digests `history` §3–5 and §8, `cicd-testing` §1 and §10–13 and §19, `containers-local` §5–6,
`app-web` §2, §8 and §12, `aws-account` §9, `cloud-deploy-network` "Surprises", `monitoring` §15, and the CareOneX
repository at **`milestone4` @ `b75a300`** (2026-11-28, "Merge pull request #26"; full hash
`b75a3002cbccbb4cdbf5f4a52b3ab3ed7bdc7922`). Every on-screen fact is in **SOURCES** below with its tag.

**If you read only one part tonight:** read "Audience and goal" → "The hook" → the scene plan's S03–S04 (the
deliverable cards, with their "gap on 11-19" slot) → S07–S08 (the ten TF questions, each with its "if they push
further" note) → "Tonight's checklist (study sheet only)" right after the scene plan. That is the whole hand-in in
about twenty minutes of reading.

**This episode is about Conny's own graded work.** Workstream 3 (one command, profiles, mock mode, health checks,
retrieve's `127.0.0.1` bind — web's dates from M2, `804cb13` — and the README) is hers in the plan and in git. The
framing everywhere is **"you shipped this; here is what it does, and here is how to say it to a TF"**.

**Privacy rule for this public file (revised 12-01).** This brief and the video live in a public repository. The
plan-vs-git comparison *with names* (who the plan named, whose account committed which file, teammates' last-commit
dates) and any claim about which commits were AI-agent sessions are **not** written here or shown on screen: they are
a contribution audit of classmates in a graded course. Conny reproduces them locally with exercise 4 and keeps the
result in `references-private/` (never committed). On screen, S05 uses role labels only ("plan owner", "README
owner", "git author"). Open question 9 (a new season decision item) asks Conny and the team before any public
authorship or AI-agent claim.

**Where the season plan, the digests, the team docs and the code disagree, the code (and a measurement) wins; say the
difference on screen, kindly.** Measurements for this brief (tag MEASURED) were made on 2026-11-30, offline, on the
read-only checkout, with Docker Compose v5.7.1, no Docker daemon, no AWS, no network: script
`checks/e12_facts.sh` (compose services before and after `3fa3d40`, the `CAREONEX_MOCK` grep, design-doc sections and
Mermaid blocks, `data-testid` counts, git authors of the M4 key files, the Kubernetes/IaC grep, `ci.yml`'s
secrets/push grep, the stale-hostname finder that prints only `file:line`, the missing decision record, and
`origin/main` vs `milestone4`). Test counts and coverage come from the `cicd-testing` digest's MEASURED run of the
same day and were not re-run here.

| topic | season plan / digests / team docs | what the code or a measurement says (use this) |
| --- | --- | --- |
| "Nine lit vs two lit" in `docker compose up` | SEASON2 E12 ch.2; `history` §7 hook 5 cites TEAM NOTES only | **MEASURED** both sides: `git show 3fa3d40^:docker-compose.yml` rendered with `--project-directory .` lists **9** default services (`chunk data extract ingest kb-sync retrieve validate voice web`); today `docker compose config --services` lists **2** (`retrieve web`); `--profile '*'` lists 9. Use the measurement, not the plan's sentence |
| How a foreign origin is refused | `design.md:416, 614` "closed with code 1008" | The bridge calls `ws.close(1008, …)` **before** `accept()` (`src/web/server.py:220-224`), so the handshake is refused with **HTTP 403**; no WebSocket ever opens. MEASURED in E3's scratch run (`episodes/careonex-s2-e3-…/checks/ws_mock_call.py`); capture L7 confirms inside Docker. Season errata C9 |
| "holds frames back" | `design.md:626` "holds frames back while more than 500,000 bytes are unsent" | The page **drops** those frames (`app.js:129`: it sends only if `ws.bufferedAmount<500000`; nothing is queued or re-sent). READ IN CODE. Season errata C9 |
| "reranker on" | `design.md:398-399` "The real app (`just up`) … with the reranker on (as in the M3 deployment)" | `just up` runs retrieve with rerank **off**; the reranker ran only in the M3 deployment and with `just serve-cross-encoder` (`README.md:191-206`; `design.md:699` itself says "reranker off locally"). The doc marks the step as an `opt` block, so this is framing, not a wrong step. Season errata C5 |
| Pipeline order | `design.md:297` "`depends_on` keeps the order (`service_completed_successfully` for the pipeline …)" | `just run` passes `--no-deps` to every step, so the **justfile's line order** is the pipeline's order (`justfile:36-46`, comment `:37-39`). Season errata C6 |
| Owners of M4 | `README.md:222-226` and `docs/milestone4/team-tasks/README.md:71-75` (the owner column and the plan) | For some deliverables the git authors of the key files differ from the named owner (MEASURED, `e12_facts.sh` §5). **Which rows and which names: private** (exercise 4, `references-private/`), never in this public file or on screen. S05 teaches the general lesson with role labels |
| The M3 service | `README.md:186-188` "the team deletes it after Milestone 3 is graded"; `README.md:335, 344` print the URL; `README.md:351` "The service stays up until Milestone 3 is graded" | Deleted on **2026-11-26** (`design.md:244-250`; `docs/testing.md:166`). The README was not updated. On screen the URL is always `<SERVICE_URL>` |
| ECS cost | `docs/milestone4/team-tasks/README.md:306` "about $50/month" | The runbook's own table: ≈ **$5.6–6.1 a day**, ≈ $170–185 per 30 days at 4 vCPU / 8 GB (`deploy/retrieve/README.md:69-72`). Show $50 only as the contradiction. Season errata C4 |
| Unit-test count | `README.md:226`, `docs/testing.md:43` "654" | **653 collected** by `pytest --collect-only`, 654 reported by CI (reranker 131 vs 132; one module skip counted by junit). Say both. MEASURED (`cicd-testing` §5). Season errata C2 |
| "8 slow training tests skipped" | `docs/milestone4/ci/README.md:20`; `docs/testing.md:48-49` | 7 SageMaker-SDK skips + 1 module skip. MEASURED (`cicd-testing` §19.1) |
| CI evidence | `docs/milestone4/ci/README.md:3-24`: the first run, 7 system tests | Today's suite has **11** system tests; no newer run is recorded in the repo; `ci-run.png` and `coverage-summary.png` (planned) do not exist (MEASURED `ls docs/milestone4/ci`) |
| "Same request, three milestones" (S11) | SEASON2 E0: "the same `/retrieve` body … on a laptop in October (3 passages, 1,193 ms)" | The M2 sample run asked the **JACC** question, not MLTSS: `careonex-retrieve query "What is the income limit for the JACC program?" --program JACC --top-k 3` → 3 passages, 1,193 ms (`docs/milestone2/sample-run/README.md:13`). M3 and M4 used the MLTSS body (`src/retrieve/API.md:200-243`; `fake.py:20`). On screen: "the same *kind* of request", with the M2 card showing its real question |
| `main` | — | `origin/main` stops at `71f2ec0` (2026-11-23); 71 commits on `milestone4` are not on `main` (MEASURED, `e12_facts.sh` §10). Grading uses `milestone4`; merge to `main` after |
| Kubernetes | Conny's topic list | **0** mentions of kubernetes / k8s / EKS / helm / terraform / pulumi in `*.md`, `*.yml`, `*.py`, `justfile` (MEASURED, `e12_facts.sh` §6) |
| CD | course language "CI/CD" | `ci.yml` has **0** `secrets.` references, no `docker push`, no `aws` command (MEASURED, `e12_facts.sh` §7); `build` builds 8 images and never pushes (`ci.yml:175-192`). There is no CD |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate before the M4 talk, then a public viewer who knows Python and RAG and
wants to see what an MLOps "milestone 4" looks like on a real project.

What she already has:
- RAG, deeply (season 1 E2 and E6; AC215 L5). She can explain chunking, embeddings and the Knowledge Base without
  help. This episode never re-teaches it.
- She produced the AC215 lecture videos L1–L23, so she has *seen* the generic theory of CI (L9, L21), APIs and a
  frontend (L18), Compose and ports (L4), CD on AWS (L23), Kubernetes (L22).
- If she watched the season in order, every piece below has a home episode; E12 only **assembles** them and calls
  back with a small "see E*n*" chip.

What she finds murky, in her words: "for Milestone 4 where we will be submitting a lot of stuff, I don't fully
understand what we are doing actually", and "episode 1 seems to be about Milestone 3, episode 2 about Milestone 2,
but I am not sure".

**The belief to break, gently:** "Milestone 4 is a new technology I missed." **M4 added no new AI and no new cloud.
It added what a stranger needs:** a typed way in (`POST /api/ask`), visible states (a lookup indicator, loading,
error and empty states), a no-AWS mode, one command, a robot that checks every change, and a document that explains
it all (+531 lines of code, +1,589 lines of tests, MEASURED in E2's brief). Much of that is her own work.

**The second belief to break:** "If CI is green and the demo runs, we are done." Green CI proves our code paths work
together *with AWS faked*; it says nothing about Nova's ears or Bedrock's ranking, and nothing about what our README
still claims. A TF will also read the README, the owner column and the dates.

**After E12, Conny can:**
1. **State M4 in one sentence:** a stranger can start the app with one command, use it through a finished page, and
   trust it because a robot checks every change — all explained in one design document and a 15-minute talk; no new
   AWS; the whole app in the cloud with deploy-on-merge waits for M5.
2. **Map each course deliverable** to our artifact, its proof file, its status and its explaining episode (the
   deliverable table in S03–S04), and say for each **what was missing on 11-19** (the team's gap table): design doc
   777 lines / 14 sections → E12 + all; frontend with 18 `data-testid`s and 9 screenshots (the course's "screenshot
   or demo" is met; the team's planned 60–90 s recording is an extra, still open) → E3/E4; one command `just up` / `just demo` → E6; CI 14 checks → E11;
   tests 653/654 unit + 10 integration + 11 system, coverage ≥ 50 % → E11; `docs/testing.md` → E11.
3. **Walk `docs/milestone4/design.md`'s 14 sections** and say which episode explains each, where the doc matches the
   code (§6–7, checked row by row in `app-web` §12) and the four places it does not (the reranker framing, "holds
   back", 1008, `depends_on`).
4. **Answer the ten likely TF questions in 30 seconds each** (S07–S08), and **read any unfamiliar file with a
   four-step routine** (S08's "explain this file" beat).
5. **Name the stale lines a TF would trip on:** the README's cloud URL and "stays up until M3 is graded", the owner
   column vs who can explain each file, `docs/OPEN_ITEMS.md`, a decision record that was never written.
6. **Say how a submission is checked** (S09, retrospective and reusable for M5): the final hash, not the badge; why
   `build` must be a required check. (Tonight's to-do list is a study-sheet section outside the video.)
7. **Say what M5 inherits:** recreate retrieve from the runbook (expect a new URL), deploy the whole app with
   authentication, deploy-on-merge from CI (AWS credentials in CI — an IAM change), enforce `ruff format`, decide
   whether to re-arm monitoring.

---

## The hook (S01)

**The graded first minutes.** A TF opens a terminal on a laptop with no AWS account. What they need installed is
Docker Desktop with Compose 2.24.4 or newer, and `just` (`README.md:80-81`; without `just`, the one raw
`docker compose -f docker-compose.yml -f docker-compose.mock.yml up --build --wait` line, `README.md:96-100`). They
type the three lines the README prints (`README.md:84-86`):

```bash
git clone https://github.com/<owner>/AC215_CareOneX.git
cd AC215_CareOneX
just demo
```

On a fresh clone the first `just demo` has to build two images, so the prompt comes back **a few minutes later**
(cold: INFERRED until capture L6 times it); on every later run it is **about fifteen seconds** (warm: TEAM NOTES,
commit message of `e1c28af`: "Checked with no AWS profile and an empty HOME: `just demo` healthy in 15 s"; an empty
HOME does not empty Docker's image cache, so that is a warm number). The prompt comes back and **prints the URL**
(`justfile:27`, "Mock mode. UI: http://localhost:8765 …"); the recipe opens nothing. The TF clicks it, and the
top-right corner of the page says **"Mock mode · no AWS"** (`src/web/index.html:23`). The TF presses "Start voice
conversation", and the browser asks for the microphone (`README.md:89-90`: "allow the microphone"). Even the fake
needs half a second of your sound: it **counts bytes and never listens** (`fake.py:19`, `TRIGGER_BYTES`: half a
second of 16-bit mono audio). Then a scripted caller asks "What is the income limit for MLTSS in New Jersey?"
(`fake.py:20`); a lookup indicator turns; five source cards slide in.

**Every one of those minutes is graded, and many of them are commits under your name** (named in S05, where
authorship is the topic).

Then the TF scrolls the README to "Call the API" and pastes the base URL it prints (`README.md:335`, shown as
`https://<SERVICE_URL>`) — and nothing answers: the service was deleted on 11-26 (`design.md:244-250`). At the end of
the same section the README still promises "The service stays up until Milestone 3 is graded" (`README.md:351`).
**What else in our submission tells a story that is no longer true?**

`live:` this second beat is pinned to **`b75a300` (11-28)**. If the final graded hash fixes those README lines (the
study-sheet checklist asks for it), the rendered beat says on screen "at `b75a300` (11-28) the README still
promised…", then shows the before/after README lines and "the one-PR fix we made". If the final hash does not fix
them, the beat plays as written. Decide when G1 records the final hash.

---

## Prerequisites and links

**Earlier episodes (E12 calls back to each with a chip; none is required, all help):**

| Episode | What E12 borrows from it | Used in |
| --- | --- | --- |
| E0 Which milestone is which? | the layer cake (V-P), the calendar ribbon, "three places code runs", the graded guess | S02, S10, S11 |
| E1 One program, three addresses | ports, `127.0.0.1` vs `0.0.0.0`, the café fence, `Origin`, status codes | Q5 (S07) |
| E2 21,154 lines | the `PlanVsGit` matrix (V-M2), "+531 code / +1,589 tests" for M4 | S05 |
| E3 One question I | the page, the WebSocket `/ws/voice`, the provider registry, page states, `data-testid`s | S03, Q2–Q3 |
| E4 One question II | the tool call, `POST /retrieve`, 10 candidates → 5, two Bedrock calls; V-Q `JourneyStrip` | Q4, S11 |
| E5 One badge | SSO, the `AC215` permission set, "no IAM changes by us" | Q5, S10 |
| E6 One line of code | profiles, `just up` / `just demo`, mock override, health checks, `up --wait` | S01–S04, Q1 |
| E7 One training run | the model that the M3 image baked in | Q7 (in passing) |
| E8 ECR, ECS, Fargate | the M3 deployment, ≈ $6/day, the teardown; why no Kubernetes | Q7, Q8, S10 |
| E9 One HTTPS request | the API key from Secrets Manager; TLS at the load balancer | Q5, S10 |
| E10 Watched and billed | CloudWatch, the alarms left behind, the bill | S10 (re-arm monitoring?) |
| E11 One push | `ci.yml`, 14 checks, the pyramid, coverage, V-M `RealityBands`, no CD, branch protection | S04, Q6, Q9, Q10, S09 |

**AC215 lecture videos for the generic version (GREY tag "Course version: AC215 Ln", linked, not re-taught):**
- L21 `ac215-l21-cicd-github-actions` (28:54): event → workflow → jobs → steps; gates as exit codes; branch protection.
  Our `ci.yml` is the same shape. Used in S04, Q6, S09.
- L9 `ac215-l09-ci-testing` (30:22; test levels, pytest markers, uv + just at 02:55–27:01): exactly our toolchain.
  Used in S04, Q9.
- L18 `ac215-l18-apis-frontend` (32:11): "a Python function becomes a URL"; alive vs ready. Used in S03, Q3.
- L4 `ac215-l04-flexible-workflow-ports` (Compose at 18:40–29:59): profiles, ports, health checks. Used in S02.
- L23 `ac215-l23-final-cicd` (30:10): CD on AWS — the preview of what M5 adds. Used in S10.
- L22 `ac215-l22-kubernetes-cloud` (30:26): what we did *not* use, and why (Q8).
- L14 `ac215-l14-serverless-deployment` (30:57; "who may call vs who it runs as" at 15:13): the Cloud Run idea that
  ECS Express Mode is the AWS version of. Used in Q7.

Timestamps other than those above are not pinned yet (open question 6).

**Supersedes** season 1's planned E7 ("Where we are and what next").

---

## Length and parts

**2 parts, ~3,830 narrated words, ~22 narration minutes at ~174 wpm (Kokoro `af_heart`, speed 0.9), ~29–30 minutes
final** (narration × 1.3 for pauses, ponder timers, music in and out). Conny said length is not a concern as long as
it stays intuitive, so the revision (12-01) spends the extra minutes on the design-doc walk (S06), the "if they push
further" notes (S07–S08) and the "explain this file" routine, and pays for part of it by shrinking S05 and moving the
runbook detail out of S10.

- **Part 1 · The stranger's path = S01–S06** (~1,900 words, ~10.9 narration min, ~14.5 min final). From `git clone`
  to the design document: what M4 asks, what was missing on 11-19, what we built, where the proof lives, who can
  explain it, and how the design doc maps onto the season.
- **Part 2 · The TF drill and what comes next = S07–S11** (~1,930 words, ~11.1 narration min, ~15 min final). Ten
  questions in 30 seconds each with "push further" notes, the four-step file routine, how a submission is checked and
  the talk's shape, Milestone 5, the season recap.

**The cut** falls after S06 on a clean frame: the design-doc map fully lit, every section with its episode chip, and
one line "Now the TF starts asking." Part 2 opens on the TF-drill title card.

---

## Colours (season table, applied)

| Thing in this episode | Colour | Shape |
| --- | --- | --- |
| Our containers `retrieve`, `web` (and the seven behind the profile curtain) | BLUE | rounded box, "CONTAINER" tag; curtained ones at 30 % opacity |
| The voice agent inside `web`; the fake provider | BLUE lighter, nested; the fake one dashed | "LIBRARY" tag; "FAKE" tag |
| Bedrock, S3, ECS, ECR, Secrets Manager, CloudWatch | ORANGE | "AWS" tag; in mock mode a dashed ORANGE "Bedrock" that is really 14 passages in a JSON file |
| The deleted M3 service | ORANGE dashed | RED stamp "deleted 11-26" |
| The laptop (the TF's and ours) | GREY | the kit's `laptop()` frame |
| A GitHub runner | WHITE outline | "GITHUB RUNNER" |
| Ports, URLs, the dead link | PINK | `localhost:8765`, `<SERVICE_URL>` (the dead one with a RED strike) |
| The scripted MLTSS question | YELLOW | token / speech bubble |
| Deliverable cards: done / open / unknown | WHITE card with a GREEN tick / GREY card / GREY card with a "?" | never RED for "open": open is a to-do, not a failure |
| Stale lines in our docs | RED underline + the kit's errata card | "stale since 11-26" |
| Plan-vs-git differences | soft amber outline (kit YELLOW at 60 %) | never RED (authorship is not a bug) |
| Conny's own items (S05 thread) | Junyi `#9FB4FF` | a thin thread only; the anonymised matrix uses role labels in GREY, no person colours, no "Claude" lane |
| Milestone 5 | GREY dashed | the sixth cake layer above 12-01 |
| INFERRED | PURPLE, filled | tag with a note |
| Money (≈ $6/day, cents of Nova) | GOLD | coin / taxi-meter tags |

GOLD and PINK are never used as person colours in E12 (the matrix is anonymised), so they always mean money and
routes.

---

## Running example

The **grader's path**, followed literally: `git clone` → `just demo` → the page → the README's deliverables table →
`docs/milestone4/design.md` → the CI badge → `docs/testing.md` → the TF's "explain this file". The **YELLOW MLTSS
question** ("What is the income limit for MLTSS in New Jersey?") is the token that rides every diagram, as in every
season-2 episode; its passage "$2,982 per month in 2026" appears once, on a source card in S01.

**What is real and what is a stand-in in the running example** (say it in S01 and again in S04):
- Real in `just demo`: the two containers, the page's JavaScript, the WebSocket `/ws/voice`, the bridge, the voice
  agent's tool dispatch, one real HTTP `POST /retrieve` from `web` to `retrieve:8080`, retrieve's request checks and
  its JSON reply.
- Stand-ins: the fake voice provider (counts bytes, then "asks" its scripted question; never decodes audio;
  `fake.py:19-20, 51-62`), and `mock.search()` over 14 bundled passages instead of the Knowledge Base
  (`mock.py:30-57`; `mock_corpus.json` has 14 passages, MEASURED).

---

## Visual set pieces (the 3Blue1Brown part)

Shared pieces come from the season kit (`careonex_kit.py`, the toolkit PR); local pieces live in this episode's
`scenes/`.

- **V-A · `RequestTrace`, mock form (S01; shared, from E1).** The kit's fixed layout: GREY laptop frame; inside it a
  browser panel at left, two BLUE containers `web` (with a dashed LIBRARY "fake" nested) and `retrieve`; the ORANGE
  AWS boundary at right **dashed and empty** with a GREY label "not called". **Two stopwatches** at top: *cold, first
  run* (a long GREY build bar, "minutes", PURPLE INFERRED tag until L6) and *warm, every run after* ("≈ 15 s", TEAM
  NOTES). The terminal panel (left) prints the real `just demo` lines from `justfile:25-28`, ending on the printed
  URL. **Only three timeline beats** in S01: `build` → `two boxes healthy` → `page`. (The full Compose event list —
  `depends_on: service_healthy`, the health probe every 5 s, `--wait` — belongs to E6 and is not drawn here.) Then the
  cursor clicks the printed URL; the page loads; a browser **microphone-permission prompt** appears and is allowed;
  badge "Mock mode · no AWS" fades in (PINK route `localhost:8765`). Then the YELLOW token: page → held WebSocket
  (double PINK line) → `web` → fake asks → one PINK arrow `POST /retrieve` to `retrieve:8080` → reply → five
  GREEN-edged source cards. The cold duration stays INFERRED and the warm one TEAM NOTES until capture L6 replaces
  both with measured marks (open question 1).
- **V-C1 · `ComposeCurtain` (S02; local, reuses E6's drawing if E6 is rendered first).** Two panels side by side, each
  a GREY laptop holding nine BLUE container boxes named exactly as Compose names them. **Left, "before 11-23
  (`3fa3d40^`)":** all nine lit (`data ingest extract chunk validate kb-sync retrieve voice web`). Two marks, defined
  once in a legend: **GOLD coin = "starts a billed AWS job on start"** on exactly **two** boxes, `kb-sync` (it runs a
  Knowledge Base ingestion job, which embeds every chunk) and `voice` (its default command is a Nova Sonic smoke call,
  `CAREONEX_VOICE_PROVIDER:-nova`); **GREY cloud = "touches AWS (S3) on start"** on exactly **five** boxes, `data`
  (`ensure-buckets`), `ingest`, `extract`, `chunk`, `validate` (each reads or writes the knowledge bucket). `retrieve`
  and `web` carry neither: they call AWS only when someone asks a question. **Right, "after `3fa3d40`":** `retrieve`
  and `web` lit; the six pipeline boxes slide behind a GREY curtain labelled `profiles: [pipeline]` (6); the `voice`
  box's label **morphs into `voice-smoke`** as it slides behind a second curtain `profiles: [smoke]` (1) — it was a
  smoke test that should never start by default, so it was renamed and curtained. Under each panel, the terminal line
  `docker compose config --services` and its real output (MEASURED). Tag MEASURED (service lists); READ IN CODE (what
  each command does, `3fa3d40^:docker-compose.yml`).
- **V-DC · `DeliverableCards` (S03–S04; local; renamed from "V-D" because the season registry gives V-D to
  `TenInFiveOut`).** A row of seven cards (five course deliverables, split 2a/2b, plus the talk). Each card has
  **five** slots, filled in order with a small sound: **ASK** (the course's words, WHITE), **GAP ON 11-19** (what was
  missing when the plan was written, `docs/milestone4/team-tasks/README.md:15-27`; GREY strikethrough text that turns
  GREEN when filled), **OURS** (what we built, one line), **PROOF** (a path in mono, PINK-free GREY), **EPISODE** (a
  chip "E11"). Each card then reads as a before→after story. When PROOF lands the card turns its tick GREEN. Two
  **GREY child cards** hang under their parents: "team's planned extra: 60–90 s recording (open)" under 2a, and "CI
  green on the final hash? required checks?" under 3, each with a "?" glyph. The talk card is GREY with "slides not
  in repo" and points at S09's talk ribbon. Final frame: six green ticks (1, 2a, 2b, 3, 4, 5), three grey cards (the talk and two children); caption "M4 = closing
  these gaps".
- **V-M · `RealityBands` (S04; shared, from E11; collapsed for E12).** Horizontal bands, one per test level (unit,
  integration, system, `just demo`), each a strip of **eight named hops** (not E4's 19 numbered stages, which E12
  never lists): `mic → page → bridge → Nova → tool call → retrieve → Bedrock/S3 → back`. Each cell is labelled *real*
  (solid) or *fake* (dashed) for that band. The fake boundary moves right as the level goes up; **Nova and
  Bedrock/S3 stay dashed in every band**. A WHITE caption below: "Mock mode proves the page, bridge, tool call and API
  work together. It does not prove the AI answers well." Under the bands, the **"would it catch…?" grid** (S04).
- **V-M2 · `PlanVsGit` (S05; shared, from E2; anonymised in E12).** Rows are deliverables, columns are *plan owner*,
  *README owner*, *git author of the key files*, *can explain it?*. Cells hold **role labels, never names** ("owner A",
  "buddy", "another teammate"). Matching cells get a quiet WHITE tick; differing cells a soft amber outline; never RED.
  Ends on a GREEN card: "The named owner can explain it, and the person who wrote it can too." The named version is
  private (exercise 4).
- **V-D · `TenInFiveOut` (shared, from E4/E7; thumbnail only, Q4)** and **V-T · Kubernetes ↔ ECS Rosetta stone
  (shared, from E8; thumbnail only, Q8).** Pulled from the kit, not redrawn.
- **V-DM · `DesignDocMap` (S06; local).** Left: a tall GREY "document" strip, 777 lines tall, with 14 section tabs at
  their real line positions (§1 at line 6 … §14 at line 774; MEASURED headings). Right: the season's 12 episode chips
  in a column (E0–E11) plus E12. The 14 tabs are bracketed into **three groups** that light one after another: "what
  it is: §1–3" · "how it works: §4–8" · "how we run, test and decide: §9–14". Arrows (thin WHITE) connect each
  section to its episodes (mapping in S06). Then four RED-underlined call-outs pop from the strip at their lines
  (§4.2 line 297, §6.1 lines 398-399 under the heading at 396, §7.3 lines 614 and 626),
  each opening a split panel: doc line on the left, code line on the right (quoted in S06).
- **V-TF · `TFDrill` (S07–S08; local).** A card deck. Each card: the question in YELLOW on top, a 30-second ring timer
  (GREY) that runs at 2× speed on screen, a three-line answer that writes itself, a mini-diagram reused from the home
  episode (thumbnail size), and the episode chip. After the tenth card the deck fans out into a 2 × 5 grid: the
  "one-page answer sheet" frame (screenshot-able for the talk).
- **V-FC · `FreezeClock` (S09; local; retrospective).** A clock face for 12-01 from 12:00 to 22:00 ET; the arc
  12:00–18:00 is WHITE "work", 18:00 a padlock "freeze", 18:00–22:00 GREY "verify and post". Narrated in the past
  tense, as "how a submission is checked" (reusable for M5), not as a to-do list. At 22:00 a Canvas-shaped GREY card
  receives a 40-character hash written in mono (`<final full hash>` until G1 records it; then the real hash, which is
  not secret). Beside it, the G1 result: the check-runs table and the protection answer, filled in from the capture.
- **V-TR · `TalkRibbon` (S09; local).** The suggested 15-minute talk (`docs/milestone4/team-tasks/README.md:492-500`)
  as a ribbon of seven segments with their minutes (1 · 3 · 3 · 2 · 2 · 2 · 2). Each segment carries the scene and
  episode chip that explains it and, where one exists, a small GOLD/GREY prerequisite tag: segment 3 "live demo"
  → "`just up` + SSO login + a few cents of Nova" for the real question, "free" for the error state; segment 5 "CI
  run page" → "private page: screenshot needed (`ci-run.png` does not exist)".
- **V-P · `LayerCake` + `CalendarRibbon`, completed (S02, S10, S11; shared, from E0).** The four layers as in E0's
  brief (account 09-29 → · library and app M2 · cloud training and compute M3, its compute half dashed with "deleted
  11-26" · packaging/CI/tests/design doc M4), plus **the GREY dashed sixth layer "M5"** sliding in past 12-01 in S10
  with three items: "whole app in the cloud, with sign-in", "deploy on merge (CD)", "`ruff format`". A dashed PINK
  arrow from the GREY laptop up to an ORANGE "ECS" box, and a WHITE "GITHUB RUNNER" box with an arrow labelled "CD"
  into ECR → ECS, drawn dashed (future).
- **V-Q · `JourneyStrip` (S11; shared, from E4).** The 19-stage strip exactly as E4's brief defines it (browser ·
  `web` · `retrieve` · AWS lanes, location and cost badges), now **fully lit** with milestone stamps on each stage:
  M2 on all 19, M3 on 11 (the key) and 14 (the reranker, dashed: deployed only), and **M4 on exactly four stages,
  one label each**: 1 "page states + mock badge (`/api/status`)", 2 "`Origin` check → 403", 9 "lookup indicator
  'Checking program information…'", 16 "source cards with `data-testid`s"; plus a "FAKE-able" dashed outline on 3,
  6–8, 12–13, 17–19. Each stamped stage shows its short name from E4's table, not just its number.

---

## Journey tracker (top strip)

`clone · demo · page · deliverables · design doc · CI badge · test docs · "explain this file"`. Part 1 lights the first
six; Part 2 lights "explain this file" for S07–S08 and then switches to `12-01 · M5 · recap`. No tracker in S01's first
20 seconds or on S11's final frame.

---

## Scene plan

Notation: **SHOW** = the picture (precise enough for a Manim author); **SAY (intent)** = what the narration must
achieve, in plain words (the script writes the lines); **TOY** = the CareOneX example on screen, quoted, `path:line` at
`b75a300`; **TAG** = the evidence tag on screen; **≈ s** = approximate final seconds (narration ÷ 2.9 words/s × 1.3,
plus ponder timers). `voice/…` = `src/voice/careonex_voice/…`; `retrieve/…` = `src/retrieve/careonex_retrieve/…`.

### Part 1 · The stranger's path

**S01 · The graded first minutes (~250 words, ≈ 112 s) — `s01_first_minutes.py` · `FirstMinutes`.**
- SHOW: a 10-second pre-roll card "What a stranger needs installed": Docker Desktop with Compose ≥ 2.24.4 (for
  `!reset`, which keeps your `~/.aws` out of mock mode) and `just` — or the one raw `docker compose -f … -f … up
  --build --wait` line. Then a GREY laptop and a terminal. The three README lines type themselves. V-A
  `RequestTrace` (mock form) runs with its two stopwatches (cold: minutes, INFERRED; warm: ≈ 15 s, TEAM NOTES) and
  only three beats: build → two boxes healthy → page. The terminal prints the URL; the cursor clicks it; the browser's
  microphone prompt is allowed; the page appears with the badge "Mock mode · no AWS" (drawn as an `illustration` of
  the page until capture L6 supplies the real screenshot; `docs/milestone4/demo/01-idle.png` is the fallback, checked
  by eye for personal data). The YELLOW question travels; five cards slide in; the top card shows "$2,982 per month
  in 2026". (The authorship thread that used to sit here moves to S05, without hashes.) Then the second beat
  (`live:` see the hook — pinned to `b75a300`): the README scrolls to "Call the API"; the PINK label
  `https://<SERVICE_URL>` is pasted into a browser bar; a spinner; a RED strike and "could not connect"; the RED stamp
  "deleted 11-26" lands on a dashed ORANGE ECS box; `README.md:351` underlined in RED: "The service stays up until
  Milestone 3 is graded." End on the question in YELLOW: "What else here is no longer true?"
- SAY (intent): this is what the TF will literally do; the first time it takes a few minutes (two image builds),
  after that about fifteen seconds, and every one of those minutes is graded. The fake still needs half a second of
  your sound: it counts bytes and never listens. Real and stand-in in plain words, one sentence each: "the page and
  our two programs are real; the voice and the library are fakes." "You built much of this" (details in S05). Then
  the dead link, and the promise: by the end you will know every part of what we hand in, what was missing before,
  where its proof lives, and how to read any file the TF points at.
- TOY: `README.md:80-81` (prerequisites), `:84-86` (the three lines), `:89-90` (open the URL, allow the microphone),
  `:96-100` (the no-`just` line); `justfile:25-28` (`demo:` →
  `docker compose -f docker-compose.yml -f docker-compose.mock.yml up --build --wait`, then it echoes the URL);
  `docker-compose.mock.yml:8-9` (`!reset` needs Compose 2.24.4); `src/web/index.html:23` (`Mock mode · no AWS`);
  `voice/providers/fake.py:19` (`TRIGGER_BYTES`, half a second), `:20` (`SCRIPTED_QUESTION = "What is the income
  limit for MLTSS in New Jersey?"`); `README.md:335` (as `https://<SERVICE_URL>`), `README.md:351`;
  `design.md:244-250` (deleted 11-26).
- TAG: READ IN CODE; warm "≈ 15 s" TEAM NOTES (`e1c28af` message) and cold "minutes" INFERRED, until L6 makes both
  MEASURED.

**S02 · M4 in one sentence (~250 words, ≈ 112 s + 8 s ponder) — `s02_one_sentence.py` · `ComposeCurtain`, `LayerCake`.**
- SHOW: V-P `LayerCake` on the ribbon, three layers built (account, M2, M3 with its compute half dashed "deleted
  11-26"). The M4 layer slides in from 11-19 and **its label is a sentence, not a technology**: "start it · use it ·
  trust it · explain it". Four icons drop onto it: a terminal (`just demo`), a page (the badge), a robot (CI), a
  document (`design.md`). Then a GREY chip "no new AI · no new cloud" pins to the layer. Cut to V-C1
  `ComposeCurtain`: left panel nine lit (two GOLD coins, five GREY clouds), right panel two lit, seven behind the
  curtains, `voice` morphing into `voice-smoke`; the real `config --services` lines under each. A small GREY caption
  on the left panel: "`just ui` already started just `retrieve` + `web` (M2, `804cb13`) — but plain
  `docker compose up` started all nine". Ponder P1 card.
- SAY (intent): Milestone 2 made the app work, Milestone 3 put pieces in the cloud, **Milestone 4 makes it something a
  stranger can start, use and trust**; say the one sentence (outcome 1) slowly, then again in plain words: **M4 added
  no new AI and no new cloud; it added what a stranger needs — a typed way in, visible states, a no-AWS mode, one
  command, a robot and a document.** The best single picture of M4 is not a new box but a box *disappearing*. The app
  was already two containers in M2 (`just ui`), but the most natural command, plain `docker compose up`, started nine,
  including six pipeline jobs and a billed Nova call; after 11-23 it starts two, and neither touches AWS until someone
  asks a question.
- TOY: `docs/milestone4/team-tasks/README.md:6-9` ("Milestone 4 is about the **whole application on a laptop** … Cloud
  deployment of the whole app and deploy-on-merge wait for Milestone 5"); `design.md:244-250` ("The whole M4
  application runs on a laptop … two containers, `retrieve` and `web` … everything else is behind a Compose
  profile"); MEASURED output (`e12_facts.sh` §1):
  ```
  before (3fa3d40^): chunk data extract ingest kb-sync retrieve validate voice web
  after  (b75a300):  retrieve web
  ```
  and the team's own gap row (`docs/milestone4/team-tasks/README.md:24`): "`just ui` builds and starts `retrieve`
  and `web` | Plain `docker compose up` also starts the six pipeline jobs and the voice smoke test … Nothing runs
  without an AWS sign-in, including CI"; `git show 3fa3d40^:docker-compose.yml` (retrieve `"8080:8080"`, web
  `"127.0.0.1:8765:8765"`; `voice` with `CAREONEX_VOICE_PROVIDER:-nova`).
- TAG: TEAM NOTES (plan, design doc); MEASURED (compose); READ IN CODE (old compose, `804cb13`).
- Ponder **P1** (after the curtain, 8 s): "M2 already had containers. Is M4 'containerized' at all?" — Answer: M2
  already had the app in two containers (`just ui`, `804cb13`, 10-19). M4 made plain `docker compose up` start only
  those two (profiles), made them run with no AWS (mock), made `--wait` mean "usable" (the web health check), and
  closed retrieve to the laptop (`127.0.0.1`).

**S03 · Five asks, five answers I: the document and the page (~320 words, ≈ 143 s) — `s03_cards_doc_page.py` · `DeliverableCards`.**
- SHOW: V-DC. A heading "What the course asks — and what we lacked on 11-19" with the five asks listed small (TEAM
  NOTES `docs/milestone4/team-tasks/README.md:15-27`, the "Where we stand (measured 2026-11-19)" table, columns
  "What the course asks | What we have | Gap"). Card **1 · Design document** fills: ASK "wireframes, flows,
  architecture, data flow, sequence diagram, API contract, code organization"; GAP ON 11-19 "no design doc · no
  sequence diagram · WebSocket messages undocumented" (struck through, turns GREEN); OURS "777 lines · 14 sections ·
  4 Mermaid diagrams · every `/ws/voice` message"; PROOF `docs/milestone4/design.md`, `docs/milestone4/wireframes/`;
  EPISODE "E12 + all". GREEN tick. Card **2a · Frontend wired to the API** fills: ASK "a frontend wired to the API;
  loading indicators, error and empty states; a screenshot or demo of it working end to end"; GAP ON 11-19 "no
  'looking it up' indicator · no typed input, so nobody can try it without a microphone and AWS · no M4 screenshot";
  OURS "voice call with live transcript · lookup indicator · source cards · Ask in writing (`POST /api/ask`) ·
  loading / error / empty states · mock badge · 18 `data-testid`s"; PROOF `src/web/`, `docs/milestone4/demo/` (9
  screenshots, 4 of a real Nova call: the `*-real.png` files); EPISODE "E3, E4". GREEN tick, and an on-screen line
  "the course's 'screenshot or demo' ask: met by the screenshots". Its GREY child card "team's planned extra: 60–90 s
  recording (open)" drops below with a "?". Inset: the 18 `data-testid` names as small mono labels (15 from
  `index.html` + 3 set by `app.js`), arranged as a strip of tags pinned on a schematic page.
- SAY (intent): the course asks for five things plus a talk; M4 is **closing the gaps the team listed on 11-19**, so
  we check each one the way a TF would: what was asked, what was missing, what we built, where the file is, which
  episode explains it. The design document is the spine. The page: what the TF can click; why `data-testid`s exist
  (robots find buttons by name, not by look — E11). The course's proof ask is already met by the screenshots; the
  team also planned a 60–90 s recording (a person speaking, a few cents of Nova), which is an extra, still open.
- TOY: `docs/milestone4/team-tasks/README.md:22-23` (gap rows 1 and 2), `:23` (course ask "a screenshot or demo of
  it working end to end"), `:232` (the team's plan: "a 60–90 second screen recording …"); `grep -n '^## '
  docs/milestone4/design.md` → 14 headings (MEASURED); `grep -c '```mermaid'` → 4 (MEASURED); `src/web/index.html` 15
  distinct `data-testid` + `app.js:48, 70, 85` (`transcript-message`, `tool-call`, `source-item`) = 18 (MEASURED);
  `ls docs/milestone4/demo` (9 PNGs + README, MEASURED); `design.md:774-777` ("A screen recording … still to be made
  by hand (it needs a person speaking, and a few cents of Nova)").
- TAG: MEASURED; TEAM NOTES (the course asks and the 11-19 gaps, via the plan; the recording is the team's choice).
- Quick check (3 s beat, no timer card): "Which proof did the team plan but not commit yet?" — the 60–90 s
  recording (the course's own ask is met by the screenshots).

**S04 · Five asks, five answers II: one command, a robot, three sizes of tests (~380 words, ≈ 170 s + 8 s ponder) — `s04_cards_ci_tests.py` · `DeliverableCards`, `RealityBands`.**
- SHOW: V-DC continues. Card **2b · Containerized, one command** — GAP ON 11-19 "plain `docker compose up` also
  starts 7 more · nothing runs without AWS, CI included"; OURS "profiles · `just up` (real) / `just demo` (no AWS) ·
  health checks · retrieve's `127.0.0.1` bind (web's dates from M2, `804cb13`)"; PROOF `docker-compose.yml`,
  `docker-compose.mock.yml`, `justfile`; EPISODE "E6"; a `#9FB4FF` corner flag "Conny, workstream 3". GREEN. Card
  **3 · CI** — GAP ON 11-19 "no lint · no image builds · no coverage · no integration or system job"; OURS "`ci.yml`:
  14 checks · 3 min 20 s on the first run · no AWS credentials"; under it the **arithmetic frame**:
  `1 lint + 9 unit + 1 coverage + 1 integration + 1 build + 1 system = 14`, and one line "9 unit suites but 8 images:
  `reranker` is the training package (it fine-tunes the model on SageMaker, `src/reranker/README.md:1`), so it has
  tests but no Dockerfile and no Compose service; and `ingest` has no image of its own (it reuses `data`'s)"; PROOF `.github/workflows/ci.yml`, `docs/milestone4/ci/`; EPISODE
  "E11". GREEN; its GREY child "green on the *final* hash? required checks set?" drops with "?". Card **4 · Tests,
  coverage ≥ 50 %** — GAP ON 11-19 "~560 unit · 0 labelled integration · 0 system · coverage never measured"; OURS
  "653 collected / 654 reported unit (+116 evaluation) · 10 integration · 11 system · 66–100 % per service, 86 % on
  retrieve (our API)"; PROOF `src/*/tests/`, `tests/integration/`, `tests/system/`; EPISODE "E11". GREEN. Card **5 ·
  Test documentation** — GAP ON 11-19 "no testing document"; OURS "the pyramid with counts · the fakes · how to run
  each level · what is not covered"; PROOF `docs/testing.md` (240 lines); EPISODE "E11". GREEN. Card **Talk** — GREY
  "15 min · anyone may be asked anything · slides not in repo · see S09". Then V-M `RealityBands` (eight named hops)
  takes the screen for ~30 s, followed by the **"would it catch…?" grid** (three rows, a tick or a cross per band):

  | A bug like this | unit | integration | system / `just demo` | `just up` or the real recording | 50-case validation run |
  | --- | --- | --- | --- | --- | --- |
  | A typo in the `/retrieve` JSON shape | ✓ | ✓ | ✓ | ✓ | — |
  | A wrong Nova model id, or an expired SSO login | ✗ | ✗ | ✗ (mock never calls AWS) | ✓ (`just up` checks the login first, `justfile:14`) | — |
  | The Knowledge Base ranking the wrong passage first | ✗ | ✗ | ✗ (mock always returns the same 14-passage answer) | maybe, by eye | ✓ |

  Then ponder P2.
- SAY (intent): the other three asks in one breath each, each as before→after (from "no lint, no builds, no coverage"
  to 14 checks; from about 560 unit tests and no browser tests to 653 + 10 + 11); the honest detail on each (653 vs
  654; the first CI run had 7 browser tests, today there are 11 and no newer run is on file); then the most important
  sentence of the episode for the talk: **what mock mode proves, and what it does not** — the page, the bridge, the
  tool call and the API work together; Nova's ears and Bedrock's ranking are checked elsewhere (the validation runs
  and the real-call screenshots). Make it concrete with the grid: a wrong model id or an expired login only shows up
  on a real call; a bad ranking only shows up in the validation runs.
- TOY: `docs/milestone4/team-tasks/README.md:24-27` (gap rows 2b, 3, 4, 5); `justfile:13-18` (`up:` with the `aws sts
  get-caller-identity` check at `:14`) and `:25-28` (`demo:`); `docker-compose.yml:101-104` (comment +
  `"127.0.0.1:8080:8080"`); `.github/workflows/ci.yml:7-11` (triggers: `pull_request`, `push` to `[main,
  milestone4]`, `workflow_dispatch`), `:51-61` (the nine-entry unit matrix), `:187` (the eight build targets `data
  extract chunk validate kb-sync retrieve voice-smoke web`); `docker-compose.yml:31, 39` (`ingest` reuses
  `careonex/data:local`); `docs/milestone4/ci/README.md:3-24` (the first run's table, 3 min 20 s), `:30` ("retrieve
  (the API) | 1,861 | 86%"); `docs/testing.md:39-45` (the pyramid); `design.md:763-765` (known limit: "The system
  tests run in mock mode, so they prove the page, the bridge, the tool call and the API work together, not Nova's
  speech or Bedrock's ranking"); season errata C8 (model-id wording) for the grid's row 2.
- TAG: READ IN CODE; TEAM NOTES (CI run, counts in docs, 11-19 gaps); MEASURED (653, from `cicd-testing` §5); the
  grid is INFERRED from what each level fakes (READ IN CODE), not from a bug we actually hit, except the
  expired-login check, which is in `justfile:14`.
- Ponder **P2** (8 s): "Name one bug `just demo` could never catch." — Any of: an expired SSO login, a wrong Nova
  model id, the Knowledge Base ranking the wrong passage first. Mock mode never calls AWS, so it cannot see AWS being
  wrong.

**S05 · Who built what, and who can explain it (~200 words, ≈ 90 s) — `s05_who_can_explain.py` · `PlanVsGit`.**
- SHOW: first, the authorship thread moved here from S01, **without hashes on screen**: a thin `#9FB4FF` thread ties
  six labels on a small replay of S01's picture to Conny's name — `just demo`, `docker-compose.mock.yml`, the `web`
  health check, retrieve's `127.0.0.1:8080`, the `fake` slot in the provider registry (the registry itself is hers
  from October), the mock badge. (Hashes for the record, not for the screen: `e1c28af`, `cabdaab`/`e1c28af`,
  `49d9253`, `49d9253`, `eacd413` with the registry `f830a56`, `9604b41`; READ IN CODE, git.) Then V-M2 `PlanVsGit`,
  **anonymised**: rows are deliverables, columns *plan owner*, *README owner*, *git author of the key files*, *can
  explain it?*, cells hold role labels ("owner A", "buddy", "another teammate"), amber outlines where cells differ,
  never RED, never names, no commit counts, no dates. A second panel shows the plan's idea in general form: "the
  rehearsal: everyone presents a workstream they did not build, and its owner only corrects"
  (`team-tasks/README.md:479-490`, quoted without the names). Final GREEN card: "Make sure the named owner can
  explain it — and the person who wrote it can too."
- SAY (intent): first, plainly, "you built much of the first minutes" — her own items, by name of the file, not by
  hash. Then the general lesson: three different questions — who the plan made responsible, who the README names,
  whose account committed the file — can have three different answers on a real team (people pair, take over, merge
  for others, use tools). A TF who reads `git log` may notice, and anyone can be asked about any file; so what matters
  is that both the named owner and the author can explain it. The plan already had the cure: the rotated rehearsal.
- TOY: `README.md:222-226` (owner column, as a shape, not names); `docs/milestone4/team-tasks/README.md:3-4` ("anyone
  can be asked about any part of the repo"), `:479-490` (the rehearsal idea).
- TAG: TEAM NOTES; READ IN CODE (git, for Conny's own items only).
- **Private, not in this file:** the named matrix, commit counts per person, teammates' last-commit dates and any
  claim about AI-agent sessions. Conny builds it with exercise 4 into `references-private/` (never committed). Before
  any public authorship or AI-agent statement, ask Conny and the team (open question 9, a new season decision item).

**S06 · The design document as a map of this season (~500 words, ≈ 224 s) — `s06_doc_map.py` · `DesignDocMap`.**
- SHOW: V-DM. The 777-line strip with 14 tabs, walked in **three groups**, one sentence per section (table below):
  "**what it is**: §1–3" → "**how it works**: §4–8" → "**how we run, test and decide**: §9–14". Each group lights its
  tabs and their arrows to the episode chips together, then holds while the narration gives each section its one
  sentence. Then all four RED-underlined call-outs open one at a time as split panels (doc line left, code line
  right), **all four spoken**:
  1. §4.2 (`design.md:297`) "`depends_on` keeps the order (`service_completed_successfully` for the pipeline …)" ↔
     `justfile:41` `docker compose --profile pipeline run --rm --no-deps data` (and five more lines like it).
  2. §6.1 (`design.md:398-399`) "The real app (`just up`) … with the reranker on (as in the M3 deployment)" ↔
     `design.md:699` "Bedrock's order (reranker off locally)" and `README.md:193` "The local stack keeps Bedrock's
     order".
  3. §7.3 (`design.md:614`, also the diagram at `:416`) "closed with code 1008" ↔ `src/web/server.py:220-224`
     (`ws.close(code=1008, …)` before `ws.accept()`) and the MEASURED result `HTTP/1.1 403 Forbidden`.
  4. §7.3 (`design.md:626`) "holds frames back while more than 500,000 bytes are unsent" ↔ `app.js:129`
     `if(…&&ws.bufferedAmount<500000){ws.send(e.data);}` — a frame that fails the test is simply not sent.
  End on the clean frame for the part cut: every section lit, a WHITE line "§6 and §7 match the code, row by row —
  except these four sentences." and the caption "Now the TF starts asking."

  | § | Section (line) | What it covers | Explained in |
  | --- | --- | --- | --- |
  | 1 | What the application does (6) | the product; `just demo` vs `just up` | E0, E3 |
  | 2 | Users and primary flows (24): wireframes, the page, voice / intake / typed / mock flows, states | the page | E3, E4, E6 |
  | 3 | Solution architecture (186) | the boxes; what runs where in M4; the deleted ECS service | E0, E2, E5, E8 |
  | 4 | Technical architecture (271): technologies, design patterns | registry, adapter, fallback, one container per step | E2, E3, E6, E8, E9, E10 |
  | 5 | Data flow (309) | pipeline prefixes, `prefer_latest`, intakes | E2, E4, E6 |
  | 6 | Sequence diagrams (391): voice, mock, typed | the 19 stages | E3, E4, E6 |
  | 7 | API contract (568): retrieve, bridge HTTP, `/ws/voice`, error bodies | every message | E1, E3, E4, E9 |
  | 8 | Code organization (658) | the folders | E2 |
  | 9 | Running it (690) | `just demo` vs `just up` | E6 |
  | 10 | Testing and CI (707) | the pyramid; `ci.yml` | E11 |
  | 11 | Security and privacy (723) | `127.0.0.1`, origins, the key, no AWS text to clients | E1, E5, E9 |
  | 12 | Decisions and known limits (741) | what mock mode can't prove; `ruff format` deferred | E4, E7, E11, E12 |
  | 13 | Next: Milestone 5 (767) | the M5 list | E12 (S10) |
  | 14 | Open questions (774) | the recording | E12 (S03, S09) |

- SAY (intent): the design document is the TF's map, and it is also this season's table of contents; if you can say
  which episode explains each section, you can defend it. Walk it in the three groups, one plain sentence per section
  (the "What it covers" column, said in words, with the episode that explains it), so the viewer leaves with a
  three-part shape rather than fourteen flashes. It is unusually precise — sections 6 and 7 name the function behind
  every arrow, and they check out — and there are four sentences where the words and the code disagree. Speak all
  four. Know them before the TF does; each is a one-line fix or a one-line spoken correction ("the page drops frames,
  it doesn't queue them").
- TOY: as listed; headings MEASURED; `app-web` §12 (sections 6–7 checked row by row, READ IN CODE).
- TAG: READ IN CODE; MEASURED (403, E3 scratch run; headings).
- Quick check (3 s beat): "The TF asks why the page sometimes loses audio under a slow connection. Which section do
  you open, and what do you correct?" — §7.3; the page drops frames over 500 KB unsent, it does not hold them.

### Part 2 · The TF drill, and what comes next

**S07 · Ten questions, 30 seconds each — I: how the app runs (~450 words, ≈ 200 s) — `s07_tf_drill_1.py` · `TFDrill`.**
- SHOW: V-TF title card "The TF drill"; a GREY ring timer; five cards, each: question (YELLOW) → 2-s pause with the ring
  ("say it before the card does") → three-line answer → thumbnail from the home episode → chip → **an "if they push
  further" strip** under the card (two plain lines, one analogy; the brief's study-sheet version of each is below the
  card, and the narration reads it for the cards marked ★).
  1. **"What runs on `just demo`?"** — Two containers, `retrieve` and `web`, in mock mode with no AWS. A scripted fake
     caller makes one real HTTP lookup against 14 bundled passages. Thumbnail: V-C1 right panel. Chip E6.
     *If they push further:* "mock mode" = a flight simulator: the real cockpit (our page and our two programs), with
     the weather and the other planes (Nova, the Knowledge Base) played by a script. The switch is one environment
     variable, `CAREONEX_MOCK=1`, set only in `docker-compose.mock.yml`.
  2. **"Where is the voice agent?"** — A Python library inside the `web` container (`server.py` imports the voice
     package). Never its own service, never on AWS. Thumbnail: the nested LIBRARY box. Chip E3.
     *If they push further:* the **bridge** is the small web server in `web` that relays between the page and the
     voice agent: like a switchboard operator who passes your voice to the agent and the agent's notes back to you.
  3. **"How does the page talk to it?"** — One WebSocket, `/ws/voice`: 1,024-byte audio frames up; audio plus small
     JSON notes (`status`, `ready`, `transcript`, `tool`, `interrupt` …) down. Typed questions use `POST /api/ask`.
     Thumbnail: the held double PINK line. Chip E3.
     *If they push further:* a **WebSocket** is one phone line held open, so both sides can talk whenever they like;
     an ordinary HTTP request is a letter with one reply. Speech needs the phone line; a typed question is a letter.
  4. **"How does it get facts?"** — Nova asks for the `lookup_program_info` tool; our code POSTs `/retrieve` to
     `retrieve:8080`; retrieve asks Bedrock for 10 candidates (plus a curated search when a program is named), applies
     our rules, and returns 5. Thumbnail: V-D `TenInFiveOut` (shared, E4). Chip E4. ★
     *If they push further:* a **curated search** is a second, narrower search inside our hand-picked program pages,
     run in parallel with the main one; so a named program costs two Bedrock searches, each a fraction of a cent.
     "Our rules" = drop table rows, withhold outdated figures, pin a curated passage, cut to 5.
  5. **"Why can't strangers use it?"** — Both ports are published on `127.0.0.1` only (web's since M2, because the
     bridge has no sign-in; retrieve's since M4, because locally it has no API key and anyone on the café Wi-Fi could
     have spent our Bedrock money); the bridge accepts `/ws/voice` and `/api/ask` only from the two local origins (a
     foreign `Origin` gets 403); and the M3 cloud retrieve required an `x-api-key` from Secrets Manager. Thumbnail:
     the café fence. Chips E1, E9. ★
     *If they push further:* `127.0.0.1` = a door that opens only from inside the house; `0.0.0.0` = a door onto the
     street. `Origin` = the return address the browser writes on every request, which a page cannot forge.
- SAY (intent): the rule of the drill — one breath, one picture, one file you can point at; the narration speaks each
  answer at talk speed, so the viewer hears what 30 seconds sounds like; for ★ cards it also reads the "push further"
  lines. After card 5, one line: "Notice that every answer names a file."
- TOY: `design.md:257` (boxes table: `web` "The live voice agent runs inside this container: `server.py` imports
  the voice package"); `design.md:611-645` (§7.3 message table); `voice/providers/fake.py:20, 59-62`;
  `retrieve/mock_corpus.json` (14 passages, MEASURED); `docker-compose.yml:101-104` (retrieve's bind and its reason),
  `:155` (web's bind); `git show 3fa3d40^:docker-compose.yml` (retrieve `"8080:8080"` before, web already
  `127.0.0.1`); `src/web/server.py:216-224`; `design.md:725-731` (§11 security); `docker-compose.mock.yml:7, 13, 18`.
- TAG: READ IN CODE; MEASURED (14; 403).

**S08 · Ten questions — II: cloud, CI and the deployment that isn't, then "explain this file" (~550 words, ≈ 246 s + 16 s ponders) — `s08_tf_drill_2.py` · `TFDrill`.**
- SHOW: five more cards (same layout, each with its "if they push further" strip); ponder P3 sits between cards 6
  and 7, ponder P4 after card 10; then the deck fans into the 2 × 5 "answer sheet" grid (hold 4 s); then the
  **four-step routine** beat.
  6. **"What does CI prove?"** — That our code paths work together with AWS faked everywhere: lint, 9 unit suites
     with coverage, real HTTP between our services, 8 images build, a real Chromium drives the mock app. Not that Nova
     hears or Bedrock ranks well; validation runs and real-call screenshots cover that. Thumbnail: V-M. Chip E11.
     *If they push further:* 14 checks = 1 lint + 9 unit + 1 coverage + 1 integration + 1 build + 1 system. A
     **check run** is one green-or-red light per job on the commit.
  7. **"Where is your cloud deployment?"** — Milestone 3: retrieve on ECS Express Mode, one Fargate task (4 vCPU /
     8 GB) behind a load balancer with an HTTPS URL, image in ECR with the model baked in; ≈ $6 a day while it exists;
     deleted 11-26 after grading; M5 recreates it from the runbook. Thumbnail: the dashed ORANGE box with the RED stamp.
     Chip E8. ★
     *If they push further:* **ECR** = a private shelf for our container images. **Fargate** = AWS rents us a
     computer just big enough for one container, and we never see the machine. **ECS Express Mode** = "here is an
     image, give me an HTTPS address": AWS creates the service, the load balancer and the certificate in one step.
     A **load balancer** = the receptionist at the front door who forwards each visitor to a running copy.
  8. **"Why no Kubernetes?"** — One stateless service and no EKS permissions; ECS Express gave us what we needed
     without running Kubernetes. Kubernetes appears nowhere in the repo. Thumbnail: V-T Rosetta stone (shared, E8;
     Deployment ↔ service, Pod ↔ task). Chip E8. ★
     *If they push further:* **desired count** = "always keep 1 copy running"; ECS restarts it if it dies.
     **Rolling deploy** = start the new copy, wait until it is healthy, then stop the old one, so the address never
     goes dark. **Control plane** = the manager servers Kubernetes needs you to run (and, on EKS, pay for by the hour)
     before a single app container starts; ECS's manager is AWS's problem and free.
  9. **"Is coverage 100 %?"** — No. The floor is 50 % per service, we are at 66–100 % (86 % on retrieve, our API), and
     coverage counts lines that *ran*, not behaviour that was *checked*. Thumbnail: nine `coverage.xml` → one table.
     Chip E11.
     *If they push further:* coverage is a highlighter run over the code while the tests play: it shows which lines
     were read aloud, not whether anyone checked they were right.
  10. **"Is there CD?"** — No. The `build` job builds 8 images and never pushes; there are no secrets in `ci.yml`.
      Deploy-on-merge needs AWS credentials in CI — an IAM change we don't make ourselves — and is Milestone 5.
      Thumbnail: the build job with no push arrow. Chips E11, E12.
      *If they push further:* `buildx bake` = build several images in one command from the Compose file, sharing a
      cache. **OIDC** = GitHub shows AWS a signed, minutes-long ID card instead of a stored password; AWS then lends
      the runner a role. That role is the IAM change (INFERRED as the M5 mechanism).
  **Explain this file — a four-step routine (≈ 75 s).** A WHITE card with four numbered steps, then a live
  demonstration on one file Conny did not write, `src/retrieve/careonex_retrieve/corpus.py`:
  1. *Which folder or service is it in?* `src/retrieve/` → the retrieve container (E2's map).
  2. *Read its top comment or docstring.* CareOneX files usually start with one (`docker-compose.yml:1-6` is
     another example): `corpus.py:1-4` "The extracted document set, read straight from the knowledge bucket for
     GET /corpus … The voice agent's full_context mode reads this set whole."
  3. *Find its test.* `src/retrieve/tests/test_corpus_endpoint.py` (in CareOneX, tests live in
     `src/<service>/tests/`, named after the module or the endpoint).
  4. *Find its design-doc section.* §7.1, the `GET /corpus` row (`design.md:586`): "Reads `text/` in S3 … 503
     `corpus_unavailable` (always in mock mode)".
  Spoken result, in 20 seconds: "It serves the whole document set for the agent's full-context mode; it reads S3, so
  in mock mode it answers 503 on purpose; its test is `test_corpus_endpoint.py`; the contract is in §7.1."
- SAY (intent): same rhythm; for 7 and 10, the money and the permission are the real reasons, say them plainly. After
  the grid: "Print this frame. It is the talk's Q&A." Then the routine: the course rule is that anyone can be asked
  about any file, so the last skill is not an answer but a method; four questions, in this order, work on any file in
  the repo.
- TOY: `deploy/retrieve/README.md:69-72` (cost table, 4 vCPU ≈ $5.6–6.1/day); `design.md:244-250`; `.github/workflows/ci.yml:175-192`
  (`build`: `docker buildx bake … $targets`, no login, no push); MEASURED `e12_facts.sh` §6 (0 Kubernetes mentions)
  and §7 (0 secrets / push / aws in `ci.yml`); `AGENTS.md:44` ("Never create or change IAM roles, policies or
  account settings"); `design.md:767-772` (M5 list); `docs/milestone4/ci/README.md:30` ("retrieve (the API) | 1,861 |
  86%", TEAM NOTES); `docs/milestone4/team-tasks/README.md:3-4` ("anyone can be asked about any part of the repo");
  `src/retrieve/careonex_retrieve/corpus.py:1-4`; `src/retrieve/tests/test_corpus_endpoint.py`; `design.md:574`
  (§7.1 heading), `:586` (`GET /corpus` row).
- TAG: READ IN CODE; TEAM NOTES (cost, coverage per service); MEASURED (greps); INFERRED (OIDC).
- Ponder **P3** (8 s, before card 7): "With `just up`, which AWS services does one spoken question touch, and which one
  bills for every second of talk?" — Nova Sonic (the voice), and the Bedrock Knowledge Base for the lookup (whose index
  lives in S3 Vectors; two searches, a fraction of a cent). Nova bills by the amount of audio, silence included, so
  it is the one that runs like a taxi meter. (`just demo` touches none of them.)
- Ponder **P4** (8 s, after card 10): "A TF points at `docker-compose.mock.yml`. In 30 seconds: what does
  `volumes: !reset []` do, and why?" — An override file normally *adds* to the base file's lists, so mock mode would
  inherit the base file's `~/.aws` mount; `!reset []` empties that list for `retrieve` and `web`, so no AWS
  credentials ever enter a mock container. It needs Compose 2.24.4 or newer (`docker-compose.mock.yml:8-9, 15, 21`).

**S09 · How a submission is checked, and the talk (~300 words, ≈ 134 s) — `s09_how_checked.py` · `FreezeClock`, `TalkRibbon`.**
- The video is produced after 12-01, so this scene is **retrospective and reusable for M5**, in the past tense. The
  to-do list for the night of 12-01 is the study-sheet section "Tonight's checklist" below, outside the video.
- SHOW: V-FC, narrated as "how we checked it": the freeze at 18:00, the final hash onto the Canvas card, and the G1
  result filled in from the capture (the check-runs table and the protection answer; GREY "?" until G1 runs). Two
  ideas get a panel each: (1) **the final hash, not the badge** — the badge shows the latest run on the branch, which
  may not be the commit you hand in; (2) **why `build` must be a required check** — `system` needs `build`; if `build`
  fails, `system` is skipped, and GitHub counts a skipped required check as passing, so without `build` on the list a
  Dockerfile that doesn't build could merge. Then V-TR `TalkRibbon`: the seven segments of the suggested talk with
  their minutes, each with its scene/episode chip and prerequisite tag:
  1. What changed since M3 (1 min) — S02, E12. 2. Architecture, data flow, one call (3 min) — S06, E3/E4.
  3. Live demo: one command, the page, a real question with sources, an error state (3 min) — S01, E6; GOLD tag
     "real question: `just up` + SSO login + a few cents of Nova"; GREY tag "error state: free". 4. Containers and
  mock mode (2 min) — S02, E6. 5. CI run page (2 min) — S04, E11; GREY tag "private page: needs a screenshot
  (`ci-run.png` does not exist)". 6. The test pyramid and coverage (2 min) — S04, E11. 7. What's next for M5
  (2 min) — S10.
  **A safe error state to demo** (free, no AWS, READ IN CODE): type two spaces into "Ask in writing" and press send;
  the page sends nothing and the error box says "Type a question of 2 to 1000 characters." (a system test does exactly
  this, `tests/system/test_user_flows.py:113-121`). A second option, closer to a real failure:
  `docker compose stop retrieve`, then a typed question — the bridge answers 502 `retrieve_unavailable`
  (`src/web/server.py:149-153`) and the page shows "The knowledge search is not reachable right now. Try again in a
  minute." (`app.js:275`); the system test fakes the same reply at `test_user_flows.py:90-102`. The stop-retrieve
  path is READ IN CODE, not yet run on a live stack (L6 can confirm). The foreign-Origin 403 (L7) is a third, for a
  terminal rather than the page.
- SAY (intent): how a submission is checked, as a habit for M5: freeze, final hash, check runs on *that* hash,
  required checks including `build`. Then the talk's shape, so a viewer sees which scene prepares which minute, and
  which minutes have hidden prerequisites (a login and cents for the real question; a screenshot for the private CI
  page); and how to show an error state on purpose without breaking anything.
- TOY: `docs/milestone4/team-tasks/README.md:471` ("Freeze by 6 PM; Conny posts the commit hash; submit on Canvas
  before 10 PM ET"), `:3-4`, `:492-500` (the suggested talk); `docs/milestone4/team-tasks/4-ci-github-actions.md:764-790`
  (A5, required checks; `build` must be listed because a skipped required check counts as passing, `:780-781`);
  `tests/system/test_user_flows.py:90-102, 113-121`; `src/web/server.py:149-153`; `src/web/static/app.js:274-278`.
- TAG: TEAM NOTES; READ IN CODE; "unknown until G1 runs" GREY "?"; the stop-retrieve demo INFERRED until run.

**S10 · Milestone 5: the sixth layer (~280 words, ≈ 125 s + 8 s ponder) — `s10_milestone5.py` · `LayerCake`.**
- SHOW: V-P cake, five layers solid; the GREY dashed sixth layer slides in past 12-01. Three items land on it, each
  with a dashed arrow in the main picture: (a) the GREY laptop's two containers lift into a dashed ORANGE account box as
  "web + retrieve on ECS, with sign-in" (a padlock badge on `web`); (b) a WHITE "GITHUB RUNNER" box gets a dashed
  arrow "CD" → GREEN crate in ECR → ORANGE ECS box; on that arrow a WHITE hat labelled "an IAM role for CI (OIDC) —
  needs the account owner" (INFERRED); (c) a small `ruff format` chip. Then the **inheritance list**, five rows with a
  GREY "?" until decided:
  1. Recreate retrieve from `deploy/retrieve/README.md`. Expect a **new URL**, so `docker-compose.cloud.yml` and the
     README must change too. (The runbook's one ordering bug is told in E8 and exercise 9, not here. For a full read-only rehearsal of
     this recreate, step by step with what bills and which hat, see E8 exercise 9, "Rehearse the M5 recreate on paper".)
  2. Deploy the whole app with authentication (today the bridge has none, which is why it lives on `127.0.0.1`).
  3. Deploy-on-merge from CI.
  4. Enforce `ruff format` (deferred: it "would rewrite most files and conflict with every open branch").
  5. Monitoring: the dashboard and alarms may still exist with nothing to watch — re-arm them for the recreated service,
     or delete them (capture A11 settles what is left).
  Then ponder P5.
- SAY (intent): M5 is where the M3 cloud and the M4 laptop meet: the whole app in the cloud, and the robot that today
  only *checks* also *ships*. That one arrow needs the one thing CI deliberately does not have: AWS credentials. Then
  the inheritance list in one breath.
- TOY: `design.md:767-772` (§13 "Deploy the whole application to the cloud, with authentication on the web app;
  recreate the retrieve service from `deploy/retrieve/README.md`. Deploy on merge, from CI. Retire the laptop-only
  pieces, and enforce `ruff format`."); `design.md:749` (`ruff format` decision); `ruff.toml:3` ("formatting is not
  enforced until M5"); `design.md:752` ("The bridge is single-user and unauthenticated, so it runs only on
  127.0.0.1"); `monitoring` §15.
- TAG: TEAM NOTES; INFERRED (OIDC role as the mechanism; settle: ask the account owner / course staff).
- Ponder **P5** (8 s): "Why couldn't we just add deploy-on-merge to `ci.yml`?" — It needs AWS credentials in CI,
  which means a new IAM user or role: an IAM change the team rule forbids us to make ourselves (`AGENTS.md:44`); only
  the account owner can.

**S11 · Season recap: the whole thing lit (~350 words, ≈ 157 s) — `s11_recap.py` · `JourneyStrip`, `LayerCake`.**
- SHOW: three beats.
  1. V-Q `JourneyStrip`, 19 stages, the YELLOW token walking it in ~25 s; each stage gets its milestone stamp (M2
     everywhere; M3 on 11 and 14, dashed on 14; M4 on four stages, one label each: 1 "page states + mock badge",
     2 "`Origin` check → 403", 9 "lookup indicator", 16 "source cards with `data-testid`s") and the FAKE-able
     outlines show which stages mock mode replaces.
  2. "The same kind of answer, three ways of asking", on the ribbon (wording matches E0's brief). **M2 (10-20)**: a
     **terminal (CLI) card**, not a PINK HTTP envelope — `careonex-retrieve query "What is the income limit for the
     JACC program?" --program JACC --top-k 3`, labelled "CLI, same JSON envelope, no rerank fields"; 3 passages,
     1,193 ms (`docs/milestone2/sample-run/README.md:13`). **M3 (11-12)**: a PINK HTTP envelope to
     `https://<SERVICE_URL>` with `x-api-key`, the MLTSS body, `"rerank_status": "used"`, `"rerank_latency_ms": 545`
     (`src/retrieve/API.md:200-243`; `knowledge_base_id` drawn as `<KB_ID>`, never the value at `API.md:206`).
     **M4 (11-23 →)**: a PINK HTTP envelope to `localhost:8080`, mock mode, 14 bundled passages, `rerank_mode` `none`
     and `rerank_status` left at its default `not_requested` (`retriever.py:64`; E6/E4 measured the mock reply).
  3. V-P cake fully lit with the dashed sixth layer; the episode chips E0–E12 sit on their layers. "Test yourself" card
     beside it (questions below). Hold the final frame 4 s.
- SAY (intent): the whole season in one breath per layer — the account (E5), the library and the app (E2–E4, E6), the
  cloud that came and went (E7–E10), the packaging and the robot (E6, E11), and the stranger's path that ties them
  (this episode). "The same kind of answer, three ways of asking": a command line in October, a cloud address in
  November, a laptop address now. Return to Conny's guess one last time: episode "2" was mostly M2 with M3/M4 stamps;
  episode "1" was M1–M3; and M4 was its own thing — how a stranger starts, checks and understands it. Close on the
  sentence from S02.
- TOY: as listed; `episodes/careonex-s2-e0-map/BRIEF.md:17` (the M2 sample was the CLI, not HTTP).
- TAG: READ IN CODE; TEAM NOTES (sample run, API.md example); MEASURED (E6/E4 mock reply).

---

## Tonight's checklist (study sheet only — not in the video)

For Conny on 12-01, before the freeze. The video's S09 is the retrospective version.

1. **The team's planned recording** (60–90 s, real voice, sources visible; an extra — the course's "screenshot or
   demo" ask is already met by the 9 screenshots): `just up` after `aws sso login --profile careonex-team`,
   screen-record one question; commit it or link it from `docs/milestone4/demo/README.md`. A few cents of Nova.
2. **README stale lines**: `README.md:186-188`, `:335`, `:344`, `:350-351` (the deleted service); optional:
   `docs/OPEN_ITEMS.md:39-44`, `AGENTS.md:12` ("Milestone 3 work"). If fixed, update the hook's `live:` note.
3. **Owner column** `README.md:222-226`: decided by the team, and every named owner can explain the file.
4. **CI green on the final commit + branch protection** (GitHub API, free):
   ```bash
   H=$(git rev-parse origin/milestone4)
   gh api repos/<owner>/AC215_CareOneX/commits/$H/check-runs --jq '.check_runs[] | [.name,.conclusion] | @tsv'
   gh api repos/<owner>/AC215_CareOneX/branches/milestone4/protection   # 404 = not protected
   ```
   Expect 14 rows, all `success`; a 404 on the second means no required checks — then the team rule "never merge a
   red PR" is the only guard.
5. **Freeze by 18:00, post the full 40-character hash, submit on Canvas before 22:00 ET**
   (`docs/milestone4/team-tasks/README.md:471`).
6. **The talk:** rehearse the seven segments of S09's ribbon; for segment 5, take the CI run-page screenshot now (it
   is private); for segment 3, practise the safe error state (two spaces in "Ask in writing").
---

## Word budget

| Scene | Words | ≈ final s |
| --- | --- | --- |
| S01 The graded first minutes | 250 | 112 |
| S02 M4 in one sentence (+P1) | 250 | 120 |
| S03 Five asks I | 320 | 143 |
| S04 Five asks II (+P2) | 380 | 178 |
| S05 Who built what, who can explain it | 200 | 90 |
| S06 The design doc as a map | 500 | 224 |
| **Part 1** | **1,900** | **≈ 867 s ≈ 14.5 min** |
| S07 TF drill I | 450 | 200 |
| S08 TF drill II + "explain this file" (+P3, P4) | 550 | 262 |
| S09 How a submission is checked; the talk | 300 | 134 |
| S10 Milestone 5 (+P5) | 280 | 133 |
| S11 Season recap | 350 | 157 |
| **Part 2** | **1,930** | **≈ 886 s ≈ 14.8 min** |
| **Total** | **3,830** | **≈ 29–30 min** (length is not the constraint; if a cut is ever needed, trim S11 beat 2 and the non-★ "push further" lines first, never S06's four call-outs) |

---

## Pause-and-ponder moments

Five timed ponders (8 s timer each) plus seven 3-second "say it before the card does" beats (S03, S06 and the ten
drill cards count as one rolling ponder per card): about one prompt every 2 minutes, while keeping the AC215 density
of 3–5 *timed* ponders that Conny confirmed.

| # | Scene (≈ s into the part) | Question | Answer said after the timer |
| --- | --- | --- | --- |
| P1 | S02 (≈ 230 s) | M2 already had containers. Is M4 "containerized" at all? | M2 already had the app in two containers (`just ui`). M4 made plain `docker compose up` start only those two, made them run with no AWS (mock), made `--wait` mean "usable" (web health check), and closed retrieve to the laptop (`127.0.0.1`). |
| P2 | S04 (≈ 560 s) | Name one bug `just demo` could never catch. | An expired SSO login, a wrong Nova model id, or the Knowledge Base ranking the wrong passage first: mock mode never calls AWS, so it cannot see AWS being wrong. |
| P3 | S08 (≈ 300 s) | With `just up`, which AWS services does one spoken question touch, and which one bills for every second of talk? | Nova Sonic, and the Bedrock Knowledge Base (index in S3 Vectors; two searches, a fraction of a cent). Nova bills by the amount of audio, silence included. |
| P4 | S08 (≈ 420 s) | A TF points at `docker-compose.mock.yml`. In 30 s: what does `volumes: !reset []` do, and why? | It empties the volume list the base file would otherwise merge in, so `~/.aws` is never mounted into a mock container; needs Compose ≥ 2.24.4. |
| P5 | S10 (≈ 690 s) | Why couldn't we just add deploy-on-merge to `ci.yml`? | It needs AWS credentials in CI: an IAM change only the account owner can make. |

---

## Recap: "Test yourself" (S11; answers in `exercises.md`)

1. Say Milestone 4 in one sentence.
2. Which two containers start on `just demo`, and which two AWS pieces does mock mode replace?
3. Which proof did the team plan but not commit by 11-28, which course ask does the existing proof already meet, and
   what two things about CI cannot be seen offline?
4. Which file would you open to show a TF that the page talks to the voice agent over one WebSocket?
5. Give one sentence of `design.md` that does not match the code, and the correction.
6. Where did the M3 cloud service go, when, and why?
7. What must be true of the hash you post on Canvas?
8. What does M5 need that CI deliberately does not have?

---

## Exercises (for `exercises.md`; on her laptop, exact commands)

All free and AWS-free unless marked. Run from a clone of `<owner>/AC215_CareOneX` (the repo is private: she needs
her GitHub access, e.g. `gh auth login`). Nothing here changes the repo except where she chooses to commit.

1. **Be the TF (free, no AWS).** In a fresh folder, time the stranger's path:
   ```bash
   cd "$(mktemp -d)"
   git clone --branch milestone4 https://github.com/<owner>/AC215_CareOneX.git && cd AC215_CareOneX
   time just demo
   curl -s localhost:8080/health; echo
   curl -s localhost:8765/api/status | python3 -m json.tool | grep -E '"mock"|"provider"'
   ```
   You need Docker Desktop with Compose 2.24.4 or newer and `just` (`README.md:80-81`). `just demo` does not open a
   browser; it prints the URL. Open http://localhost:8765, find the badge, start a call, allow the microphone, say
   anything for half a second, watch the lookup. Then try the safe error state: type two spaces into "Ask in
   writing" and send. Then `just down`. Expect: `"mock": true` and `"provider": "Scripted fake (mock mode)"` (the
   display name from `PROVIDER_NAMES`, `src/web/server.py:47-48, 67`, not the key `fake`). (The first run builds two
   images: minutes, not seconds; run it twice and compare cold and warm.)
2. **The curtain, before and after (offline).**
   ```bash
   docker compose config --services
   git show 3fa3d40^:docker-compose.yml > /tmp/old-compose.yml
   docker compose --project-directory . -f /tmp/old-compose.yml config --services
   docker compose --profile '*' config --services | wc -l
   ```
   Expect 2, then 9, then 9. Explain in one sentence which seven moved behind a curtain and why that matters for cost.
3. **Read the design doc like a TF (offline).**
   ```bash
   grep -n '^## ' docs/milestone4/design.md
   sed -n 626p docs/milestone4/design.md
   sed -n 127,130p src/web/static/app.js
   ```
   Say aloud the correction ("drops, not holds"). Do the same for `design.md:297` vs `justfile:36-46`.
4. **Plan vs git (offline).**
   ```bash
   sed -n 222,226p README.md
   for f in docs/milestone4/design.md .github/workflows/ci.yml ruff.toml docker-compose.mock.yml; do
     echo "$f"; git log --no-merges --format='  %an' -- "$f" | sort | uniq -c; done
   ```
   Write down, for each row, who you would send to answer the TF, and what they should read. **Keep the output and
   your notes in `references-private/` (never committed): names and per-person counts never go into a public file
   or on screen.**
5. **Hunt the stale lines (offline; prints file and line only, never the hostname).**
   ```bash
   grep -rn 'on\.aws' --include='*.md' --include='*.yml' . | cut -d: -f1,2
   grep -n 'Milestone 3 is graded' README.md | cut -d: -f1
   ls docs/decisions
   ```
   Expect 8 hits in 6 files, lines 187 and 351, and no `rag-versus-prompt-only.md`. Draft the README fix (one PR,
   before 18:00).
6. **The 12-01 check (GitHub API, free, no AWS).**
   ```bash
   H=$(git rev-parse origin/milestone4)
   gh api repos/<owner>/AC215_CareOneX/commits/$H/check-runs --jq '.check_runs[] | [.name,.conclusion] | @tsv'
   gh api repos/<owner>/AC215_CareOneX/branches/milestone4/protection --jq '.required_status_checks.contexts' \
     || echo "no protection (404) or no admin rights"
   ```
   Expect 14 lines of `success` on the final hash.
7. **The 30-second drill (free).** Set a phone timer to 30 s and answer the ten questions of S07–S08 out loud,
   pointing at one file each. Record yourself; replay; cut any answer that runs over.
8. **(Optional, AWS read-only, free; needs `aws sso login --profile careonex-team`.)** Confirm the M3 service is gone:
   ```bash
   aws ecs list-services --cluster default --profile careonex-team --region us-east-1 --query 'length(serviceArns)'
   ```
   Expect `0`. Print only the count, never the ARNs (they contain the account id). **(Optional, costs a few cents of
   Nova Sonic, AWS):** the real recording — `just up`, one spoken question, screen-record 60–90 s, `just down`.
9. **The runbook's ordering bug (offline; moved here from S10; E8 tells it in full).**
   ```bash
   grep -n 'SECRET_ARN' deploy/retrieve/README.md | cut -c1-60
   sed -n 188p deploy/retrieve/README.md | cut -c1-60
   ```
   Step 4's `sed` (line 184) uses `${SECRET_ARN}` before steps 8/9 define it (lines 277, 397): in a fresh shell it
   fills an empty string. Fix for whoever recreates the service in M5: run the `describe-secret` line first. Line
   188 also says "two placeholders" where the `sed` fills three. Never run the runbook as an exercise; reading it is
   enough.
10. **Explain a file you did not write (offline, the S08 routine).** Pick any file, e.g.
   `src/retrieve/careonex_retrieve/corpus.py`, and answer the four questions out loud in 20 seconds:
   ```bash
   head -5 src/retrieve/careonex_retrieve/corpus.py          # 2. its top docstring
   ls src/retrieve/tests | grep -i corpus                    # 3. its test
   grep -n 'GET /corpus' docs/milestone4/design.md           # 4. its design-doc row
   ```
   (Step 1 is the folder name itself.) Repeat for one file from each of the other workstreams.

---

## Needs a live capture (Conny runs these; raw output to `references-private/`, only redacted copies committed)

| Task | What to run | Capture exactly | Cost | Mask before commit | Tag |
| --- | --- | --- | --- | --- | --- |
| **L6** | Exercise 1 on a fresh folder, with a screen recorder on the terminal and the browser. Run twice: once cold (no images cached), once warm | the terminal from `time just demo` to the prompt (`real` time), the page at idle with the badge, one mock call with the lookup and cards; DevTools → Network → WS row (optional) | free | your username and home path in the prompt (set `PS1='$ '`); browser tabs and bookmarks bar; any OS notification | MEASURED (local) |
| **G1** | Exercise 6 on the **final** hash, after the freeze | the `check-runs` table (14 rows) and the protection result; a screenshot of the run page's job graph (fills the missing `ci-run.png`) | free | nothing secret expected; crop the GitHub header (avatar, account menu) | CAPTURED LIVE (GitHub) + date |
| **G2** (optional, private) | `gh api repos/<owner>/AC215_CareOneX/pulls/3 --jq .user.login` | one login name, kept in `references-private/` | free | not for the public files at all: authorship and AI-agent claims stay private unless the team agrees (open question 9) | CAPTURED LIVE (private) |
| **A7-lite** (optional) | Exercise 8's `list-services` count | the single number | free | never print ARNs | CAPTURED LIVE + date |
| **REC** (optional; the team's planned extra proof, not a course requirement) | `just up`, one real spoken question with sources, 60–90 s | the page during a real Nova call | a few cents of Nova Sonic | the account id never appears on the page; check the provider line, the transcript and any error box; crop browser chrome | CAPTURED LIVE + date |
| **L7** (shared with E3) | the foreign-origin handshake: `curl -i -N -H 'Connection: Upgrade' -H 'Upgrade: websocket' -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: SGVsbG8sIHdvcmxkIQ==' -H 'Origin: https://evil.example' http://localhost:8765/ws/voice` against `just demo` | the status line (`HTTP/1.1 403 Forbidden`) | free | none | MEASURED |

---

## Glossary of new terms (one intuitive sentence each)

| Term | One sentence |
| --- | --- |
| Milestone / deliverable | A graded checkpoint, and the list of things it asks you to hand in (a chapter deadline and its checklist). |
| Proof file | The one file a grader can open to see that a deliverable exists; every M4 card has one. |
| TF | The teaching fellow who grades the milestone and may ask any of us about any file during the 15-minute talk. |
| Canvas hash | The full 40-character commit id of `milestone4` we post on Canvas; it freezes exactly which version is graded (a receipt number). |
| Freeze | The moment (18:00 on 12-01) after which nobody pushes, so the hash we post is the one CI checked. |
| One-command start | `just up` or `just demo`: everything a stranger needs, in one line, with nothing to configure. |
| Compose profile | A tag that keeps a container out of plain `docker compose up` until someone asks for it (the "advanced settings" drawer). |
| Health check | A tiny request Docker sends every 5 s to ask "are you listening?"; `--wait` returns only when both say yes. |
| Mock mode | The whole app with two stand-ins for AWS — a scripted caller and 14 bundled passages — so it runs with no account (a flight simulator). |
| Mock badge | The "Mock mode · no AWS" label that tells anyone looking at the page which world they are in. |
| `data-testid` | A name tag on a button or panel that robots use to find it, so tests don't break when the design changes. |
| Design document | One file that explains the app to a stranger: flows, architecture, data flow, sequences, API contract, code layout. |
| Sequence diagram | A picture of who talks to whom, in time order, top to bottom (a comic strip of one request). |
| API contract | The exact shape of every request and reply between two parts, written down so both sides agree. |
| CI | A robot that rebuilds and checks every change on a fresh GitHub machine (a spell-checker that also runs the experiments). |
| Check run | One of CI's 14 results on a commit, each green or red. |
| Required check / branch protection | A GitHub setting that refuses to merge a PR until named checks are green; whether ours is on is unknown until G1. |
| Coverage floor | The rule that each service's tests must run at least 50 % of its lines, or CI turns red. |
| CD | Continuous deployment: after CI is green, the robot also ships the new version to the cloud; we have none yet. |
| Deploy-on-merge | CD triggered by merging a PR; the M5 plan. |
| OIDC role | A way for a GitHub runner to borrow an AWS role for minutes without a stored password; the likely M5 mechanism (INFERRED). |
| Runbook | A step-by-step recipe a person follows by hand (ours recreates the M3 service). |
| Teardown | Deleting cloud resources after use so they stop billing (returning the rental car). |
| Stale doc | A line in our own docs that was true once and is not anymore. |
| Owner / review buddy | The person who answers for a deliverable, and the teammate who must be able to explain it too. |
| Bridge | The small web server inside `web` that relays between the page and the voice agent (a switchboard operator). |
| WebSocket | One phone line held open between the page and the bridge, so both can talk at any moment; an ordinary HTTP request is a letter with one reply. |
| Curated search | A second, narrower search inside our hand-picked program pages, run in parallel with the main search when a program is named. |
| ECR | A private shelf in AWS for our container images. |
| Fargate | AWS rents a computer just big enough for one container; you never see or patch the machine. |
| ECS Express Mode | "Here is an image, give me an HTTPS address": ECS creates the service, load balancer and certificate in one step. |
| Load balancer | The receptionist at the front door who forwards each visitor to a running copy of the service. |
| Desired count | "Always keep N copies running"; ECS restarts a copy that dies. Ours was 1. |
| Rolling deploy | Start the new copy, wait until it is healthy, then stop the old one, so the address never goes dark. |
| Control plane | The manager servers Kubernetes needs you to run (and on EKS pay for) before any app container starts; with ECS, AWS runs the manager. |
| `buildx bake` | One Docker command that builds several images from the Compose file at once, sharing a cache. |
| `!reset` | A Compose ≥ 2.24.4 tag that empties a list instead of merging it; the mock override uses it so `~/.aws` is never mounted. |

---

## Misconceptions to address

| Belief | Correction | Where |
| --- | --- | --- |
| "M4 added new AWS." | No new AWS at all; the only cloud compute (M3's ECS service) was deleted on 11-26. | S02, P3 |
| "M4 is deployed." | It runs on the laptop; cloud deployment of the whole app is M5. | P3, S10 |
| "Containerized means M4 invented containers." | M2 already had one container per pipeline step *and* the app in two containers (`just ui`, `804cb13`); M4 changed which start by default, when they count as ready, who can reach them, and whether AWS is needed. | S02, P1 |
| "M4 changed nothing a user can see." | No new AI and no new cloud, but new user-facing pieces: typed questions, the lookup indicator, loading/error/empty states, the mock badge. | S02, S03 |
| "Mock mode proves the AI is good." | It proves the plumbing; the validation runs and real-call screenshots prove the AI. | S04, P2 |
| "A green badge means our submission is green." | The badge shows the latest run on the branch; check the *final hash* (G1). | S09 |
| "CI/CD" means we have CD. | CI only; the build job never pushes; CD is M5. | Q10 |
| "86 % coverage means 86 % correct." | It means 86 % of lines ran during tests. | Q9 |
| "The owner column says who wrote it." | It says who answers for it; git says whose account committed it; on a real team they can differ, so both must be able to explain the file. | S05 |
| "The README is current." | Four README lines still describe the deleted M3 service. | S01, S09 |
| "The design doc is the code." | It matches §6–7 row by row, with four sentences that don't. | S06 |
| "The voice agent is a microservice on AWS." | It is a library inside `web`, and never ran on AWS. | Q2 |
| "We used Kubernetes." | Zero mentions in the repo; ECS Express played that role in M3. | Q8 |
| "`just up` needs no AWS." | `just up` needs an SSO login and calls Bedrock and S3; only `just demo` needs nothing. | S04, P3 |

---

## SOURCES (every on-screen fact)

All `path:line` at `milestone4` @ `b75a300`. MEASURED = 2026-11-30, offline (`checks/e12_facts.sh` unless noted).

| On-screen fact | Source | Tag |
| --- | --- | --- |
| The three README lines a stranger types | `README.md:84-86` | READ IN CODE |
| `just demo` = `docker compose -f docker-compose.yml -f docker-compose.mock.yml up --build --wait`, then it prints the URL (opens nothing) | `justfile:25-28`; `README.md:99` | READ IN CODE |
| Prerequisites: Docker Desktop with Compose ≥ 2.24.4, and `just`; the no-`just` line | `README.md:80-81, 96-100`; `docker-compose.mock.yml:8-9` | READ IN CODE |
| Open the URL, allow the microphone; half a second of speech starts the scripted turn | `README.md:89-90`; `fake.py:19` (`TRIGGER_BYTES`) | READ IN CODE |
| `/api/status` returns the provider's display name ("Scripted fake (mock mode)") | `src/web/server.py:47-48, 67` | READ IN CODE |
| `just up` checks the SSO sign-in, then starts `retrieve web` | `justfile:13-18` | READ IN CODE |
| "healthy in 15 s" with no AWS profile and an empty HOME (a warm-cache number) | commit `e1c28af` message | TEAM NOTES |
| Cold first run: minutes (two image builds) | reasoning: a fresh clone has no cached images | INFERRED (settle: L6) |
| Badge text "Mock mode · no AWS" | `src/web/index.html:23`; shown when `/api/status` says `mock` (`app.js:263-264`) | READ IN CODE |
| Scripted question | `src/voice/careonex_voice/providers/fake.py:20` | READ IN CODE |
| One real lookup call from the fake provider | `fake.py:59-62`; `docker-compose.mock.yml:4-5` | READ IN CODE |
| 14 bundled passages | `src/retrieve/careonex_retrieve/mock_corpus.json` (`passages`: 14) | MEASURED |
| `CAREONEX_MOCK=1` set only in the mock override | `docker-compose.mock.yml:7, 13, 18, 25` | READ IN CODE + MEASURED |
| `volumes: !reset []` keeps `~/.aws` out | `docker-compose.mock.yml:8-9, 15, 21` | READ IN CODE |
| Before `3fa3d40`: 9 default services; after: 2; all profiles: 9 | `git show 3fa3d40^:docker-compose.yml`; `docker compose config --services` | MEASURED |
| Old compose: `kb-sync` runs an ingestion job, `voice` defaults to a Nova smoke call; `data ingest extract chunk validate` touch S3; `voice` became `voice-smoke` in profile `smoke` | `3fa3d40^:docker-compose.yml` (`voice` `CAREONEX_VOICE_PROVIDER:-nova`); `src/kb-sync/careonex_kb/provision.py:147`; `docker-compose.yml:4, 114-115` | READ IN CODE |
| `just ui` already started `retrieve` + `web` in M2; web on `127.0.0.1` since then; retrieve on `"8080:8080"` until `49d9253` | commit `804cb13` (10-19); `docs/milestone4/team-tasks/README.md:24`; `3fa3d40^:docker-compose.yml` | READ IN CODE / TEAM NOTES |
| Retrieve published on `127.0.0.1:8080`, and why | `docker-compose.yml:101-104` | READ IN CODE |
| `web` on `127.0.0.1:8765`; health check on `/api/status` every 5 s | `docker-compose.yml:155, 158-162` | READ IN CODE |
| The M3 service deleted 2026-11-26 | `docs/milestone4/design.md:244-250`; `docs/testing.md:166` | TEAM NOTES |
| README still prints the URL and "stays up until M3 is graded" | `README.md:186-188, 335, 344, 350-351` (URL shown as `<SERVICE_URL>`) | READ IN CODE |
| Hostname committed in 8 places in 6 files | `e12_facts.sh` §8 (file:line only) | MEASURED |
| M4's purpose; due date; talk | `docs/milestone4/team-tasks/README.md:3-9` | TEAM NOTES |
| The course's five asks and the gaps on 11-19 (the GAP slot) | `docs/milestone4/team-tasks/README.md:15-27` | TEAM NOTES |
| The course's proof ask for the frontend is "a screenshot or demo"; the 60–90 s recording is the team's plan | `docs/milestone4/team-tasks/README.md:23, 232` | TEAM NOTES |
| Design doc: 777 lines, 14 sections, 4 Mermaid blocks | `docs/milestone4/design.md` | MEASURED |
| Recording still to be made | `design.md:774-777` | TEAM NOTES |
| 18 `data-testid`s (15 + 3) | `src/web/index.html`; `app.js:48, 70, 85` | MEASURED |
| `docs/milestone4/demo/` has 9 screenshots, 4 of a real Nova call | `ls` | MEASURED |
| CI triggers and permissions | `.github/workflows/ci.yml:7-14` | READ IN CODE |
| First CI run: all 14 green, 3 min 20 s, 7 system tests; per-job times | `docs/milestone4/ci/README.md:3-24` | TEAM NOTES |
| `ci-run.png`, `coverage-summary.png` missing | `ls docs/milestone4/ci` | MEASURED (`cicd-testing` §13) |
| `build` builds 8 images with `buildx bake`, never pushes | `.github/workflows/ci.yml:175-192` (targets at `:187`) | READ IN CODE |
| 14 checks = 1 lint + 9 unit + 1 coverage + 1 integration + 1 build + 1 system | `.github/workflows/ci.yml:21, 44-61, 116, 136, 175, 194` | READ IN CODE |
| 9 unit suites, 8 images: `reranker` (the SageMaker training package) has no Dockerfile; `ingest` reuses the `data` image | `ci.yml:53-61, 187`; `src/reranker/README.md:1`; `docker-compose.yml:31, 39` | READ IN CODE |
| No `secrets.`, `docker push` or `aws` in `ci.yml` | `e12_facts.sh` §7 | MEASURED |
| 653 collected / 654 reported unit; +116 evaluation; 10 integration; 11 system | `cicd-testing` §5; `docs/testing.md:43` (654), `:39-45` (the pyramid) | MEASURED / TEAM NOTES |
| Coverage 66–100 %, 86 % on retrieve (our API); 50 % floor | `docs/milestone4/ci/README.md:30` ("retrieve (the API) \| 1,861 \| 86%"); `ci.yml:81` | TEAM NOTES / READ IN CODE |
| "Would it catch…?" grid | what each level fakes (`design.md:763-765`; `justfile:14`); season errata C8 | INFERRED from READ IN CODE |
| What mock-mode system tests prove and don't | `design.md:763-765` | TEAM NOTES |
| Owner column | `README.md:222-226` | READ IN CODE |
| Plan owners and buddies (as role labels on screen, never names) | `docs/milestone4/team-tasks/README.md:71-75` | TEAM NOTES |
| Rehearsal idea; suggested talk (seven segments) | `docs/milestone4/team-tasks/README.md:470, 479-490, 492-500` | TEAM NOTES |
| Conny's own M4 items (`just demo`, mock override, web health check, retrieve's bind, the `fake` slot, the mock badge) | git: `e1c28af`, `cabdaab`, `49d9253`, `eacd413`, `f830a56`, `9604b41` | READ IN CODE (git) |
| Safe error states: two spaces → "Type a question of 2 to 1000 characters."; retrieve stopped → 502 `retrieve_unavailable` → "The knowledge search is not reachable right now…" | `tests/system/test_user_flows.py:90-102, 113-121`; `src/web/server.py:149-153`; `app.js:274-278` | READ IN CODE (stop-retrieve path INFERRED until run) |
| Four-step routine demo on `corpus.py` | `src/retrieve/careonex_retrieve/corpus.py:1-4`; `src/retrieve/tests/test_corpus_endpoint.py`; `design.md:574, 586` | READ IN CODE |
| Design-doc section lines | `grep -n '^## ' docs/milestone4/design.md` | MEASURED |
| §6–7 match the code row by row | `app-web` §12 | READ IN CODE (digest) |
| `depends_on` sentence vs `--no-deps` | `design.md:297`; `justfile:36-46` | READ IN CODE |
| "reranker on" framing vs reranker off locally | `design.md:398-399, 699`; `README.md:191-193` | READ IN CODE |
| "closed with code 1008" vs `close()` before `accept()` → 403 | `design.md:416, 614`; `src/web/server.py:220-224`; E3 `checks/ws_mock_call.py` | READ IN CODE + MEASURED |
| "holds frames back" vs dropped | `design.md:626`; `src/web/static/app.js:127-130` | READ IN CODE |
| Voice agent lives inside `web` | `design.md:257` (boxes table) | TEAM NOTES + READ IN CODE |
| `/ws/voice` messages | `design.md:611-645` | TEAM NOTES (checked in `app-web` §4, §12) |
| 10 candidates → 5; two Bedrock calls when a program is named | E4 brief; `cicd-testing` §9.2 (`bedrock.calls == [question] * 2`) | READ IN CODE / MEASURED (E4) |
| Foreign origin refused | `src/web/server.py:216-224`; `design.md:725-727` | READ IN CODE |
| M3: ECS Express, 1 Fargate task, 4 vCPU / 8 GB | `deploy/retrieve/README.md:12-17` (URL masked) | TEAM NOTES |
| ≈ $5.6–6.1/day; ≈ $170–185 / 30 days | `deploy/retrieve/README.md:57-72` | TEAM NOTES |
| "$50/month" (the contradiction) | `docs/milestone4/team-tasks/README.md:306` | TEAM NOTES |
| No Kubernetes / IaC anywhere | `e12_facts.sh` §6 | MEASURED |
| No IAM changes by the team | `AGENTS.md:44` | TEAM NOTES |
| M5 list | `design.md:767-772` | TEAM NOTES |
| `ruff format` deferred | `design.md:749`; `ruff.toml:3` | TEAM NOTES / READ IN CODE |
| Bridge unauthenticated → `127.0.0.1` only | `design.md:752` | TEAM NOTES |
| Runbook uses `SECRET_ARN` before defining it | `deploy/retrieve/README.md:184` vs `:277, 397` | READ IN CODE |
| Freeze 18:00, hash, Canvas by 22:00 ET | `docs/milestone4/team-tasks/README.md:3-4, 471` | TEAM NOTES |
| Required checks: request, `build` must be listed | `docs/milestone4/team-tasks/4-ci-github-actions.md:764-790` | TEAM NOTES |
| Whether protection is on | not recorded anywhere (`cicd-testing` §12) | unknown → G1 |
| `OPEN_ITEMS.md` dated 10-20, lists done items and a missing decision record | `docs/OPEN_ITEMS.md:1, 39-44`; `ls docs/decisions` | READ IN CODE + MEASURED |
| `AGENTS.md` still "Milestone 3 work" | `AGENTS.md:12` | READ IN CODE |
| `origin/main` at `71f2ec0` (11-23), 71 commits behind | `e12_facts.sh` §10 | MEASURED |
| M2 sample: JACC question via the CLI (not HTTP), 3 passages, 1,193 ms, no `rerank_*` fields | `docs/milestone2/sample-run/README.md:13`; E0 brief:17 | TEAM NOTES |
| M3 example: MLTSS body, `rerank_status` used, 545 ms | `src/retrieve/API.md:200-243` | TEAM NOTES |
| M4 mock reply: `rerank_status` default `not_requested` | `retriever.py:64`; E6/E4 measured reply | READ IN CODE / MEASURED (E6) |
| M4 added +531 code / +1,589 test lines | E2 brief (V-O3) | MEASURED (E2) |

---

## Errata to state (kindly, with the fix)

1. **README, deleted service** (`README.md:186-188, 335, 344, 350-351`): still points at the M3 URL and promises it
   stays up. Fix: one sentence "deleted 2026-11-26 after grading; `just up` is the real app; M5 recreates it", and
   remove the URL. (Before 18:00 on 12-01.)
2. **Owner column** (`README.md:222-226`): not an error in itself; the team decides what it claims (details private).
3. **`design.md` four sentences**: §4.2 `depends_on` (fix: "the justfile runs the steps in order with `--no-deps`");
   §6.1 "reranker on" (fix: "reranker off locally; on only in the M3 deployment"); §7.3 "closed with code 1008"
   (fix: "refused at the handshake with HTTP 403"); §7.3 "holds frames back" (fix: "drops frames").
4. **Test counts**: 653 collected vs 654 reported; "8 slow training tests" = 7 SDK skips + 1 module skip.
5. **CI evidence** shows the first run (7 system tests); today 11; `ci-run.png` and `coverage-summary.png` missing (G1
   fills one).
6. **Cost**: "$50/month" vs the runbook's ≈ $170–185 per 30 days.
7. **`docs/OPEN_ITEMS.md`**: dated 2026-10-20; lists the M2 screenshot and M1 wireframes as still to write (both done)
   and `docs/decisions/rag-versus-prompt-only.md`, which was never written; it also cites a `CLAUDE.md` that is not in
   the repo.
8. **Runbook** (`deploy/retrieve/README.md:184`): `SECRET_ARN` used before it is defined; also says "two placeholders"
   where there are three (`:188`). Told in E8 and exercise 9, not in this episode's narration.
9. **Season 0 framing**: E0's "same `/retrieve` body in three milestones" — the M2 sample asked about JACC, not MLTSS.

---

## Costs and teardown

| Item | Cost | When |
| --- | --- | --- |
| `just demo`, the exercises 1–7, 9, 10, captures L6, G1, G2, L7 | free (no AWS) | any time |
| Exercise 8 / A7-lite (`list-services`) | free (a read-only API call) | optional |
| The real recording (`just up`, one spoken question) | a few cents of Nova Sonic, plus fractions of a cent per lookup (two Bedrock searches) | 12-01, before 18:00; `just down` right after |
| The M3 ECS service (for reference only) | ≈ $6/day while it exists | deleted 11-26; nothing to tear down |
| GitHub Actions minutes | count against the owner's account (team guess ~20 runner-minutes per run, not measured) | every push to a PR |

After the recording: `just down`. Nothing else remains running. Nothing in this episode creates an AWS resource.

---

## Things never to do (on screen)

- Never show the deployed hostname (write `<SERVICE_URL>`), the account id (`<TEAM_ACCOUNT_ID>`), a Knowledge Base or
  data-source id (`<KB_ID>`), an ARN, the SSO portal URL, a key or secret value, an e-mail address, or a GitHub
  avatar/account menu.
- Never show these unmasked (the deployed hostname): `README.md:335, 344`, `deploy/retrieve/README.md:12`,
  `src/retrieve/API.md:14`, `docker-compose.cloud.yml:9, 13`, `docs/milestone3/team-tasks/2-deployment-ecs-express.md:25`,
  `docs/milestone3/iam/m3-request/README.md:20`, and the diagram `docs/milestone3/reranker-inside-retrieve.excalidraw`
  (the hostname is inside it). **Any screenshot or render of a `docs/milestone3/` diagram must be checked for the
  hostname before it is used.** Never show `docs/milestone3/screenshots/deployed-service-curl.png` unredacted.
- Never show a real Knowledge Base id: `src/retrieve/API.md:206` (inside the example S11 quotes at 200-243 — draw
  `<KB_ID>`), `docs/milestone2/sample-run/retrieve-output.json:3`, and line 3 of the `evaluation/` example JSON files
  (`evaluation/retrieval-example.json`, `evaluation/gold/qa_v2.json`, `evaluation/graded_examples/…`,
  `evaluation/prior_graded/…`). Rule of thumb: any `"knowledge_base_id"` value is masked.
- Never show a named plan-vs-git matrix, per-person commit counts, teammates' last-commit dates or an AI-agent
  authorship claim (S05 is anonymised; the named version is private).
- Never print git author names other than the five first names (the git log contains one author name in Chinese
  characters; on screen it is "Helen").
- Never use RED for "open" deliverables or for authorship differences; RED is for stale lines and failures only.
- Never claim CI is green on the final hash, or that branch protection is on, until G1 shows it.
- Never claim the recording exists until it is committed or linked.
- Never present a CI run URL (the repo is private) or a console screenshot (draw an `illustration`).
- No CareOneX logo unless the team agrees. No fake terminal output: every terminal panel is MEASURED or a capture.

---

## Notes for script and scene authors

- **Speak the answers at talk speed** in S07–S08: each answer ≈ 60–75 words ≈ 25 s; the ring timer gives the viewer
  the sensation of 30 seconds.
- Numbers in words when spoken ("six fifty-three collected, six fifty-four reported"); hashes never read aloud; paths
  read as words ("design dot m d") but spelled exactly on screen.
- The authorship beat (S05) is the most delicate scene in the season: "you shipped this" framing for Conny's own
  items, role labels (never names) for everyone else, no blame, amber not RED, and end on the GREEN card. If Conny
  prefers another phrasing (season decision 5), use hers; whether any of it is public at all is open question 9.
- S01 shows only three timeline beats and two stopwatches (cold INFERRED, warm TEAM NOTES) until L6; label them
  "about".
- S09 and S10 are written in the past tense: the video is rendered after 12-01. Nothing in the video says "tonight".
- The "would it catch…?" grid (S04) and the "if they push further" notes (S07–S08) are the comprehension payload;
  they are not trimmed for time.
- S11 reuses V-Q and V-P verbatim from E4 and E0; do not redraw. If E4 is not rendered yet, render V-Q from E4's
  brief table (stages 1–19) without changes.
- The "answer sheet" frame at the end of S08 should be exported as a still (`exports/tf-answer-sheet.png`) for the
  talk slides.
- Every "see E*n*" chip links in the YouTube/Bilibili description to that episode; until an episode exists, the chip
  is GREY with "coming".

---

## Open questions

1. **L6 timing**: the brief now assumes "≈ 15 s" is the warm-cache number and a cold first run takes minutes (two
   image builds), and draws both stopwatches. L6 measures both; until then cold is INFERRED and warm TEAM NOTES.
2. **Required checks**: is branch protection on `milestone4` (and `main`)? Only G1 (or Nadir) can say.
3. **Final hash**: `b75a300` or a later commit with the README fixes and the recording? The brief uses
   `<final full hash>` until G1 records it. It also decides the hook's `live:` note (dead-link beat as written, or
   "at `b75a300` the README still promised…" plus the before/after fix).
4. **Owner column**: will the team change it, add a "built with" column, or keep it and prepare the named owners?
   S05's narration depends on the answer.
5. **AI-agent authorship**: no claim about which commits were agent sessions appears on screen or in this public
   file. G2 is a private check only, and any public statement waits for open question 9.
6. **AC215 timestamps** for L18, L21, L23 (only L4, L9, L10, L14, L15 are pinned in the season digest).
7. **Monitoring after teardown**: do the dashboard and alarms still exist (capture A11 in E10)? S10's item 5 wording
   depends on it.
8. **The talk**: are the slides and the rehearsal (11-29, 11-30) done? Not in the repo; if the slides exist, S04's
   "Talk" card and S09's ribbon can point at them.
9. **New season decision item: public authorship.** Before any public statement about who built which deliverable
   (beyond Conny's own items), and before any claim that commits were AI-agent sessions, ask Conny and the team
   explicitly. Until they agree, S05 stays anonymised and the named matrix stays in `references-private/`. Add this
   to SEASON2.md's "Decisions for Conny" when the season plan is next revised.
