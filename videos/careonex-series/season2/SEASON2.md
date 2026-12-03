# CareOneX, season 2: how it really works — an explainer series

**Status (2026-12-01):** briefed 2026-11-30/12-01; 13 briefs under `episodes/`. Written against `<owner>/AC215_CareOneX`, branch
`milestone4` @ `b75a300` (2026-11-28, "Merge pull request #26"), from eleven fact digests (`season2/digests/`) and
three competing season proposals (`season2/design/proposal-*.md`), judged and merged at the end of this file. Season 1
(`videos/careonex-series/SERIES.md`, written 2026-10-10 against the old repo name `<owner>/careonex-agents`) stays
as it is; section "Season 1 and season 2" says which of its episodes to keep, refresh or retire.

**Timing, said once and plainly.** Milestone 4 is due **2026-12-01, 22:00 ET** (freeze 18:00, full hash on Canvas),
followed by a 15-minute presentation where the TF may ask anyone about any file. No episode below can be briefed,
reviewed and rendered by then. So the section **"Start here"** is written to be read tonight as a study sheet; the
videos come after, for the M4 Q&A if it falls later and for Milestone 5 in any case.

## Who it is for, and how we know things

**Audience: Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.
She understands RAG well (season 1 E2 and E6; AC215 L5). She finds murky: the AWS account and what lives in it,
containers and networking, the frontend and backend, how the voice agent talks to both, cost, and what Milestone 4
actually submits. She has never run the AWS transition herself and never looked at the bill. She has watched (and
produced) the AC215 lecture videos L1–L23, so generic theory is **linked, not re-taught**: a GREY tag "Course
version: AC215 Ln, mm:ss" points to it.

**A belief to break, gently.** A lot of the "murky" work is recorded under her own name: M4 workstream 3 (one
command, profiles, mock mode, health checks, retrieve's 127.0.0.1 bind — web's was there from `804cb13`), the provider registry in the voice agent, the
CI/test/design-doc commits of 11-26, and M3 objectives 1 (training) and 2 (deployment) in the team plan. The
deploy commits are authored "Claude", INFERRED to be her agent sessions. The season's framing everywhere is
**"you shipped this; here is what it does"**. Where authorship is uncertain the episode says INFERRED and shows the
command that settles it (`git log --format='%h %an %s' -1 <hash>`, or the PR author via `gh api`).

**We now have read-only access.** Season 1 said "we have no access to the team's AWS account". That premise is
retired with an on-screen note: Conny has SSO access, so a fifth kind of evidence is possible. Every claim on screen
carries a tag:

| Tag | Meaning | On screen |
| --- | --- | --- |
| `READ IN CODE` | read in the repository at `milestone4` @ `b75a300`, with `path:line` in the brief | GREY outline |
| `TEAM NOTES` | the team wrote it down (TEAM_SETUP, runbooks, design doc, milestone notes); not re-checked live | GREY outline |
| `MEASURED` | we ran it ourselves, offline, with no AWS (grep, `wc`, `pytest --collect-only`, `docker compose config`) | GREY outline |
| `INFERRED` | our best guess, with the reason and the check that would settle it | PURPLE, filled |
| `CAPTURED LIVE` *(new)* | read-only AWS or GitHub output that Conny ran herself on a stated date, redacted before commit | GREY outline + date |

**Privacy (this repository is public).** Never on screen: any 12-digit account number, the SSO portal URL, the
deployed service hostname, Knowledge Base or data-source ids, keys or secret values, e-mail addresses. We write
`<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>`, `<KB_ID>`. Secret *names* (`ac215/retrieve-api-key`) and teammates' first names
are fine. The full hazard list is in "Production".

## Why these episodes

Conny asked for two things: (1) the AWS setup and every service, containers, Kubernetes/ECS/ECR/Fargate,
networking, HTTPS, CI/CD and testing, each as it applies to *our* project; (2) how the thousands of lines actually
run: what each part is for, when and why it appeared, how the voice agent talks to the frontend and the backend, and
the stages of a call. And underneath both: what Milestone 4 is.

Taught as a list of topics (Docker, then ECS, then IAM …), this becomes the glossary she already finds murky. So the
season **follows real things through the system** and teaches each concept at the moment the thing needs it:

- **one spoken question**, from mouth to speaker (E3, E4);
- **one login badge**, from a browser sign-in to a signed AWS call (E5);
- **one line of code**, from the editor to a container (E6), to an image on a shelf and a rented task (E8), and to a
  padlocked HTTPS URL (E9);
- **one training run**, from labelled pairs to a model inside a live lookup (E7);
- **one lookup and one dollar**, watched and billed (E10);
- **one push**, from `git push` to fourteen green checks (E11);
- **one stranger**, from `git clone` to a working demo: Milestone 4 itself (E12).

Two short foundation episodes come first, because both requests lean on them: **E1** gives the five network words
every later episode uses (process, port, request, name, connection), and **E2** is the map of the 21,154 lines and the
story of how they appeared.

**The running example.** One question travels through every episode: **"What is the income limit for MLTSS in New
Jersey?"**, answered by the passage "$2,982 per month in 2026". The code itself uses it everywhere: the fake voice
provider's scripted question, the mock retrieve's top answer, the M3 deploy runbook's curl, the integration test that
counts two Bedrock calls, the reranker showcase (`rerank_score` 3.90). On screen it is the YELLOW query token.

## Start here: your M2/M3 guess, graded

> "Episode 1 (cloud infra) seems to be Milestone 3; episode 2 (how the app runs) seems to be Milestone 2."

**Mostly right. Four corrections.**

1. **Only the cloud *compute* is M3.** Built 11-04 → 11-12: ECR, ECS Express Mode on Fargate, the load balancer and
   HTTPS URL, Secrets Manager, CloudWatch with SNS, SageMaker training and pipelines. The AWS *foundations* are older
   than M2: SSO and the `AC215` permission set on 09-29; S3, S3 Vectors, the Bedrock Knowledge Base, Titan and Nova
   Sonic by 10-03/10-05 (TEAM NOTES; `aws-account` §9, `history` §4).
2. **CI/CD and testing are M4, and they are not cloud.** They run on GitHub's machines with no AWS credentials, by
   design. A tiny `tests.yml` existed from 10-19 (M2); lint, coverage, integration, system tests and image builds
   arrived 11-23 → 11-28. **There is no CD**; deploy-on-merge is planned for M5 (`cicd-testing` §1).
3. **"How the app runs" is M2 at the core, with M3 and M4 layers.** M2 (10-04 → 10-20): the pipeline, retrieve, the
   voice agent and its tools, the browser page and bridge. M3 added the API key, `/rerank`, the in-process reranker
   and EMF metrics. M4 added most of what the *page* is graded on: typed questions, loading/error/empty states,
   `data-testid`s, mock mode, the fake provider and one-command start (`app-web` §2).
4. **Some of your topics belong to no milestone.** Kubernetes appears nowhere in the repo (MEASURED by grep): ECS
   Express played that role, in M3 only. There is no infrastructure-as-code either. And M4 adds **no AWS at all**: the
   M3 service was deleted on 2026-11-26 (≈ $6/day idle).

**Where your two episodes went.** Your "episode 2" became arc A (E1–E4): M2 core with M3/M4 stamps. Your "episode
1" became arc B (E5–E10): M1–M3. Its CI and testing half moved to arc C (E11), which is M4. Milestone 4 gets its
own episode (E12), because M4 changes *how the app is started, checked and explained*, not what it does. That was
the missing piece in the two-episode framing.

## Milestone 4 in plain words

Milestone 2 made the app work and Milestone 3 put pieces of it in the cloud; **Milestone 4 makes it something a
stranger can trust**. A TF with no AWS account types `git clone … && just demo`, and a few minutes later the first time (two
image builds; seconds after that, INFERRED until capture L6) two
containers (`retrieve` and `web`) are healthy and a finished voice page says "Mock mode · no AWS": the page, the
WebSocket, the bridge, the tool call and the HTTP lookup are all real, only Nova and Bedrock are replaced by fakes.
With an SSO login, `just up` runs the same two containers against real Bedrock. A robot (GitHub Actions) lints,
unit-tests nine services, runs integration tests over real HTTP, builds eight images and drives a real Chromium
through the mock app on every pull request — 14 checks in about 3 minutes 20 seconds — and one 777-line design
document explains it all. **No new AWS was added, the M3 cloud service was deleted, and putting the whole app in the
cloud with deploy-on-merge is Milestone 5.**

**What we hand in** (TEAM NOTES `docs/milestone4/team-tasks/README.md`; status at `b75a300` from the `history` and
`cicd-testing` digests):

| Course deliverable | What we built | Where it lives | Status | Explained in |
| --- | --- | --- | --- | --- |
| 1 Design document | 777 lines, 14 sections, Mermaid diagrams, every `/ws/voice` message | `docs/milestone4/design.md`, `wireframes/` | done | E12 (+ all) |
| 2a Frontend wired to the API | voice call, lookup indicator, sources, "Ask in writing" (`/api/ask`), states, mock badge, 18 `data-testid`s | `src/web`, `docs/milestone4/demo/` | done (9 screenshots in `docs/milestone4/demo/` meet the course ask, "a screenshot or demo", `team-tasks/README.md:23`; the team's 60–90 s recording is an optional extra, open) | E3, E4 |
| 2b Containerized, one command | profiles, `just up` / `just demo`, health checks, retrieve's `127.0.0.1` port (Conny, workstream 3; web's since `804cb13`) | `docker-compose*.yml`, `justfile` | done | E6 |
| 3 CI | `ci.yml`: lint → unit ×9 → coverage; integration; build (8 images) → system | `.github/workflows/ci.yml`, `docs/milestone4/ci/` | done; *green on the final hash* and *required checks* unverified | E11 |
| 4 Tests, coverage ≥ 50 % | 653 collected / 654 reported unit (+116 evaluation), 10 integration, 11 system; 66–100 % per service | `src/*/tests`, `tests/` | done | E11 |
| 5 Test documentation | pyramid, fakes, how to run, what is not covered | `docs/testing.md` | done | E11 |
| Talk | 15 min, anyone may be asked anything | not in repo | — | E12 |

**Open before 22:00 ET on 12-01:** the real-voice recording (optional: a team extra, not a course requirement); the README lines that still advertise the deleted cloud
URL; the owner column vs git authorship; CI green on the final commit and branch protection; freeze by 18:00 and post
the full hash.

**Ten likely TF questions, one breath each** (each answer is taught in the episode named):

1. *What runs on `just demo`?* Two containers, mock mode, no AWS; a scripted fake caller makes one real HTTP lookup
   against 14 bundled passages. (E6)
2. *Where is the voice agent?* A Python library inside the `web` container; never its own service, never on AWS. (E3)
3. *How does the page talk to it?* One WebSocket, `/ws/voice`: 1,024-byte audio frames up; audio plus JSON notes
   (`transcript`, `tool`, `interrupt` …) down. (E3)
4. *How does it get facts?* Nova asks for the `lookup_program_info` tool; our code POSTs `/retrieve`; retrieve asks
   Bedrock for 10 candidates (plus a curated search) and returns 5. (E4)
5. *Why can't strangers use it?* Ports bind to 127.0.0.1, the bridge checks `Origin`, and the cloud retrieve needed
   `x-api-key` from Secrets Manager. (E1, E9)
6. *What does CI prove?* That our code paths work together with AWS faked everywhere — not that Nova hears or Bedrock
   ranks well; validation runs and real-call screenshots cover that. (E11)
7. *Where is your cloud deployment?* M3: ECS Express on Fargate, 4 vCPU / 8 GB, ≈ $6/day; deleted 11-26; M5
   recreates it from the runbook. (E8)
8. *Why no Kubernetes?* One stateless service and no EKS permissions; ECS Express gave a desired count, rolling
   deploys and a load balancer without a control plane. (E8)
9. *Is coverage 100 %?* No; the floor is 50 %, we are at 66–100 %, and coverage counts lines run, not behaviour
   checked. (E11)
10. *Is there CD?* No. The build job never pushes; deploy-on-merge needs AWS credentials in CI, an IAM change, and
    is M5. (E11, E12)

## Format

- 3Blue1Brown style (Manim), the house toolkit in `explainer/`, shared kit `videos/careonex-series/careonex_kit.py`.
- **The AC215 long form.** Each episode 25–35 minutes (`docs/AC215_SERIES.md` item 7) in **two parts** of 12–18 minutes cut at a natural seam (E0 is
  a single 19-minute part). A real `BRIEF.md` per episode in the AC215 skeleton (source-conflict table, 12–16 scenes,
  word budget, ponder and recap tables, errata, captures, things never to do) before any script.
- **Narrated, with music.** Kokoro `af_heart` at speed **0.9** (≈ 174 wpm, the AC215 standard; season 1 used 0.95),
  ducked music bed, bilingual subtitles burned in (Chinese above, English below).
- Word budget: narrated words ≈ final minutes × 134 (narration minutes × 1.3 = final length). An episode whose script
  passes ~4,700 words splits into two episodes at its part seam, never into three parts.
- 3–5 timed pause-and-ponder questions per episode, a "Test yourself" recap and `exercises.md`.
- Every claim checked against `b75a300`; the commit is printed in each episode README.

**Season-wide devices** (built once in one toolkit PR, reused everywhere):

| Device | What it is |
| --- | --- |
| **Milestone stamp + calendar ribbon** | A thin timeline 09-29 → 12-01 on every title card with a cursor at "today in the story"; a small M1/M2/M3/M4 badge with the commit date whenever a file or AWS resource enters. Answers "which milestone is this?" continuously. |
| **"Born on" beat** | Each new file or resource gets one sentence: when it appeared, in which commit, to solve what. This is how request (2)'s "when, why and how did it show up" is answered in every episode, not only E2. |
| **Journey tracker** | A strip at the top of the frame with the hops of the current journey; the current hop is lit. |
| **The $2,982 question** | The YELLOW token that rides every diagram. |
| **Then-vs-now strip** | A RED beat for facts that changed since season 1 (`services/`→`src/`, `nova_sonic`→`careonex_voice`, Nova 2 → 2.5, `feedback`→`baseline`, laptop mic → browser mic, `0.0.0.0`→`127.0.0.1`, 20 → 25 sources). |
| **Errata card** | A stale doc and its fix, stated kindly (the season-wide list is in "Production"). |
| **Course-version tag** | GREY "Course version: AC215 Ln, mm:ss–mm:ss" instead of re-teaching generic theory. |
| **Taught once, applied later** | Each concept has one home episode (● in the coverage matrix); later episodes call back in one sentence with a small "see E*n*" chip rather than re-explaining. |

## Fixed visual language (all episodes)

Season 1's table stands unchanged; season 2 adds the cloud and network rows (from the unused AC215 hues, so nothing
a season 1 viewer learned changes meaning). One toolkit PR to `careonex_kit.py` adds the route, cost, hat and
boundary helpers.

| Thing | Colour | Shape |
| --- | --- | --- |
| Our own code, one container per service | BLUE | rounded box, small "CONTAINER" tag |
| A library inside a container (the voice agent in `web`, the reranker in `retrieve`) | BLUE, lighter | box *nested inside* the container box, tag "LIBRARY" (never its own CONTAINER tag) |
| Stored data: S3 prefixes, files, chunks, passages, images on a shelf | GREEN | folded-corner box / prefix label `raw/`, `text/` …; an ECR image is a GREEN crate with its tag on a sticky note |
| AWS managed pieces: Bedrock models, KB, S3 Vectors, ECR, ECS, ALB, Secrets Manager, CloudWatch, SageMaker | ORANGE | box with an "AWS" tag and the service name; we *call* these, we do not run them |
| Our container running in AWS (the one ECS task) | BLUE inside a dashed ORANGE microVM outline | "FARGATE TASK" tag; the dashed outline = "AWS runs the machine" |
| **The AWS account boundary** *(new)* | ORANGE, dashed outline | a building; a glass wall inside it splits production `careonex-*` from course `ac215-*` |
| **The laptop** *(new)* | GREY | the kit's `laptop()` frame; everything `just up` starts sits inside it |
| **A GitHub runner** *(new)* | WHITE outline | box tagged "GITHUB RUNNER", drawn and then thrown away |
| **Network hops, routes, ports, URLs, DNS names** *(new)* | PINK | numbered arrows; a port is a numbered door on a box's edge; a URL or hostname is a PINK label (`retrieve:8080`, `<SERVICE_URL>`) |
| **A request in flight** *(new)* | YELLOW token on a PINK arrow | the token carries a tiny envelope; the response returns with a status badge (2xx WHITE, 4xx/5xx RED) |
| **Encryption (TLS)** *(new)* | WHITE | the envelope gets a padlock seal; the seal breaks where TLS ends |
| **Three kinds of conversation** *(new)* | PINK, by line style | REST = one arrow out and back; WebSocket = a held-open double line; Nova stream = a thick double line ("phone line"); thickness ∝ how long it stays open |
| **Identity: badges and hats** *(new)* | WHITE | a badge for a person's SSO session (8-hour clock on it); a hat for an IAM role worn by a machine; a padlock for a secret |
| **Money and cost** *(new)* | GOLD | coin tags and three meters: coin slot (per call), stopwatch (bills while a job runs, stops itself), taxi meter (bills while it exists, stops only when deleted) |
| **Fakes and mocks** *(new)* | the real thing's colour, dashed | tag "FAKE" (the AC215 `stand-in` panel); e.g. a dashed ORANGE "Bedrock" that is really 14 passages in a JSON file |
| **Deleted resources** *(new)* | the thing's colour, dashed | RED stamp "deleted 11-26" |
| A person: the family caller, a teammate | WHITE | person glyph |
| The caller's question, a search query | YELLOW | speech bubble / query strip |
| Failure modes, bugs, things that went wrong | RED | strike / warning tag |
| INFERRED | PURPLE | filled tag with a note |
| Branches and lanes by person | Nadir GOLD · Caroline PINK · Junyi `#9FB4FF` · Marco TEAL · Helen GREY · "Claude" WHITE dashed | lanes on the calendar ribbon only (GOLD and PINK appear there only as person colours, never next to cost or routes) |

Never use TEAL for containers (it is Marco's lane colour). AWS console views are always schematic `illustration`
drawings, never screenshots. No CareOneX logo unless the team agrees.

## Episodes

| # | Title | Arc / journey | Milestones | Parts | Words | Final |
| --- | --- | --- | --- | --- | --- | --- |
| E0 | **Which milestone is which?** The map of CareOneX | the map | M1–M5 | 1 | 2,500 | ~19 min |
| E1 | **One program, three addresses**: processes, ports, requests, names | A · how the app runs | M2 (+M3, M4) | 2 | 3,580 | ~27 min |
| E2 | **21,154 lines**: what every folder is for, and how it grew | A | M1–M4 | 2 | 3,870 | ~30–31 min |
| E3 | **One question I**: from your mouth to Nova | A · spoken question (in) | M2 (+M4) | 2 | 4,300 | ~32 min |
| E4 | **One question II**: the tool call, retrieve and the way back | A · spoken question (tool + out) | M2 (+M3, M4) | 2 | 4,650 | ~35 min |
| E5 | **One badge**: the AWS account, IAM and every service we touch | B · cloud and machinery | M1–M3 | 2 | 3,840 | ~28–29 min |
| E6 | **One line of code**: from the editor to a container, and to one command | B | M2 + M4 | 2 | 4,620 | ~34–35 min |
| E7 | **One training run**: renting a GPU, a gate that says no, a model in a layer | B | M3 | 2 | 4,260 | ~31–32 min |
| E8 | **To the cloud I**: a shelf and a taxi — ECR, ECS Express, Fargate, and the Kubernetes we didn't use | B | M3 | 2 | 4,060 | ~30–31 min |
| E9 | **To the cloud II**: one HTTPS request, three hats and a key in a locker | B | M3 | 2 | 3,650 | ~27–28 min |
| E10 | **Watched and billed**: one lookup in CloudWatch, one dollar to the bill | B | M3 (+ cost throughout) | 2 | 4,060 | ~30 min |
| E11 | **One push**: CI, lint and three sizes of tests (and the CD we don't have) | C · Milestone 4 | M4 | 2 | 4,300 | ~31–33 min |
| E12 | **Milestone 4 decoded**: a stranger's path from clone to demo, and how to defend it | C | M4 → M5 | 2 | 3,830 | ~29–30 min |
| | **Season** | | | **25 parts** | **≈ 51,500** | **≈ 6 h 28 min** |

**Viewing order.** Default: E0 → E12 in order. Dependencies: E0 first always; E1 before E3, E4, E9; E3 → E4; E5
before E7–E10 (roles, PassRole, the fence); E6 before E8 and E11 (images, Compose, mock mode); E7 before E8 (the model
that gets baked in); E8 → E9 → E10; E12 last.

Three shortcut tracks:
- **M4 fast track** (≈ 2 h 10 min): E0 → E6 Part 2 → E3 → E11 → E12. Answers "what do we hand in, how does it
  start, how does the page work, how is it checked". E3 comes before E11 because E11 tests E3's page, its
  `data-testid`s and the `/ws/voice` messages (E11 brief, "Order note"); E11 S14's one-line definitions stay as a
  safety net.
- **"How the app runs" (request 2)**: E0 → E1 → E2 → E3 → E4.
- **"The cloud" (request 1)**: E0 → E1 → E5 → E6 → E7 → E8 → E9 → E10.

**Production order** front-loads Milestone 4: E12 brief first (tonight, as the study sheet above, extended), then
E0, E6, E11, E3, E4, E1, E2, E5, E8, E9, E7, E10, E12 video last.

---

### E0 · Which milestone is which? The map of CareOneX (1 part, ~19 min, ~2,500 words)

**Promise.** In 19 minutes: what CareOneX is made of, where each piece runs, which milestone built it, which episode
explains it — and the answer to your own M2/M3 guess.

**Hook (a broken thing from our project).** The README still prints the cloud API's address (shown as
`<SERVICE_URL>`), and `just ui-cloud` points at it and fails to connect. Yet `git clone && just demo` gives a
working voice page on a laptop with no AWS account (a few minutes the first time, seconds after that; INFERRED until
capture L6). Then a second puzzle: the same *kind* of question, in the same JSON envelope, got three different answers in
three milestones — through the CLI on a laptop in October (a JACC question, `--top-k 3`: 3 passages, 1,193 ms, no
rerank fields yet), from an HTTPS URL in November with the MLTSS body
`{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}` (`rerank_status:
"used"`, 545 ms of reranking), and from 14 bundled passages with no AWS on 11-23. **What, then, is "the app", and
where does it run?**

**After E0 Conny can:**
1. Name the four layers and their dates: the account (09-29 →), the library, voice agent and page (October, M2), cloud
   training and compute (11-04 → 11-12, M3), packaging, CI, tests and the design doc (11-19 → 11-28, M4).
2. Say where code runs in M4: the laptop (two containers, `retrieve` and `web`), AWS (Bedrock: Nova 2.5 Sonic, the
   KB on S3 Vectors, Titan; S3) and GitHub's runners (CI). The voice agent never ran on AWS; only retrieve did, from
   11-11 to 11-26.
3. Read the code treemap at a glance: 21,154 lines of code and 12,331 lines of tests; about a quarter on the live-call
   path (INFERRED).
4. Give the graded answer to her hypothesis (the "Start here" section, animated).
5. Know that there is no Kubernetes, no infrastructure-as-code and no CD in the project.
6. Read the evidence tags, including CAPTURED LIVE, and know why `<SERVICE_URL>` and `<KB_ID>` appear.
7. Pick the right episode, or track, for any question she has.

**Chapters**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | The dead link (300) | "The cloud is someone's rented computer, and we gave it back" | README URL → `just ui-cloud` fails → `just demo` healthy; ≈ $6/day, deleted 11-26 |
| 2 | One request, three milestones (350) | The same contract served three ways | Three JSON envelopes side by side, `knowledge_base_id` as `<KB_ID>` |
| 3 | A cake in four layers (400) | Layer cake by milestone; the permission staircase as its spine | 09-29 Nova only → 10-03 S3/S3 Vectors/KB → 10-20 benchmark models → 11-04 SageMaker/ECR → 11-11 ECS/logs/alarms/secrets/SNS; the declined FullAccess request crossed out |
| 4 | Three places code runs (300) | Laptop vs AWS vs GitHub runner | "The voice agent never ran on AWS" (TEAM NOTES README) |
| 5 | 21,154 lines at a glance (300) | Hot path vs offline; teaser for E2 | Treemap: evaluation 5,912 · voice 3,403 · reranker 3,168 · retrieve 3,155 · … |
| 6 | Then vs now (300) | What season 1 said that is no longer true | The RED strip |
| 7 | Your guess, graded, and the route (450) | The four corrections; three arcs; three tracks | The hypothesis table turning green and amber; the route map |
| 8 | Recap (100) | | |

**Diagrams.** Layer cake on the calendar ribbon (M3 layer dashed with "deleted 11-26"); three-places map (laptop GREY,
dashed ORANGE account, WHITE runner); treemap teaser; then-vs-now strip; route map of arcs A/B/C.

**Ponders.**
1. After ch.1: "If the cloud service is gone, which AWS services does `just up` still call?" — Bedrock (Nova Sonic,
   and the KB through retrieve), S3, and STS for the sign-in check.
2. After ch.4: "In which milestone did we use Kubernetes?" — None (MEASURED, grep).
3. After ch.6: "Season 1's E0 ran the voice with `uv run` on the laptop. Where does it run now?" — Inside the `web`
   container, behind the browser.

**Length / parts.** 1 part, ~2,500 words, ~14.4 narration minutes, ~19 minutes final.

**Builds on / links.** Season 1 E0 (its stale scenes flagged, not re-rendered); E1 draft S01–S03 (the family gap, "two
halves") reused as the cold open of ch.3. AC215 L1 ("rent a VM") as the first rung. Every later episode.

**Milestones.** All of them (the map).

**Rests on.** `history` §1–5, §7 hooks 3/9; `app-retrieve-pipeline` §8 (inventory, MEASURED); `aws-account` §9;
`video-conventions` §c.1.

---

### E1 · One program, three addresses: processes, ports, requests, names (2 parts, ~27 min, ~3,580 words)

**Promise.** Before we follow a question through the app, learn the five words every later episode uses — process,
port, request, name, connection — on the one program everything else calls: retrieve.

**Hook (a puzzle).** The *same* JSON body reaches the *same* program at three addresses: `http://localhost:8080` from
your Mac, `http://retrieve:8080` from inside the `web` container, and `https://<SERVICE_URL>` in Milestone 3. And
`localhost:8080` typed *inside* `web` reaches nothing at all. Why?

**After E1 Conny can:**
1. Define process, port, IP address, loopback (`127.0.0.1`), "listen on `0.0.0.0`", and read a publish rule
   `host_ip:host_port:container_port`.
2. Read an HTTP request and response line by line: method, path, headers (`content-type`, `x-api-key`, `Origin`), JSON
   body, status code.
3. Use our status-code vocabulary — 200, 401, 403, 422, 502, 503, 504, plus the load balancer's own HTML 503 — and
   explain why our own errors are always `{"error","message"}` (FastAPI's own 404/405/422 keep `{"detail"}`) and
   never AWS's text (ARNs carry the account id).
4. Explain DNS as a phone book: Docker's service DNS resolves `retrieve`; "a name is not localhost".
5. Tell apart the three conversation styles in one call: REST (`POST /retrieve`), a WebSocket (`/ws/voice`) and a
   bidirectional stream to Nova.
6. Explain why both ports are published on `127.0.0.1` only — the café-Wi-Fi stranger who could spend the team's
   Bedrock money — and that retrieve's `127.0.0.1` bind was her own M4 change (commit `49d9253`); web's was there
   from `804cb13` (Nadir, 10-19).
7. Picture HTTPS as a sealed envelope that is opened at the load balancer (the full hop-by-hop is E9).

**Part 1: one machine (~1,750 words, ~13 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | A program is a process (250) | Process, PID, "serving" | `careonex-retrieve serve` starts uvicorn on 8080; `/health` makes no AWS call |
| 2 | Ports are numbered doors (250) | Port numbers as doors | 8080 retrieve, 8765 web, 443 HTTPS; reuses season 1 E0 S09's "numbered door" |
| 3 | Loopback vs every interface (400) | `127.0.0.1` vs `0.0.0.0`; publish rules | `docker-compose.yml:101-104` and its comment; M2's `0.0.0.0:8080->8080` vs M4's `127.0.0.1:8080->8080` |
| 4 | Anatomy of an HTTP request (500) | Method, path, headers, body, status | The literal `POST /retrieve` with the MLTSS body; `{"query":"x"}` → 422 "at least 2 characters" (MEASURED); with a key configured (as in M3) no key → 401 |
| 5 | Status codes as a vocabulary (350) | 2xx/4xx/5xx; our fixed error body | The status table (`cloud-deploy-network` §12) |

**Part 2: many machines (~1,750 words, ~13 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 6 | Names: DNS (400) | Phone book; service DNS on the Compose network | `retrieve` resolves inside `<project>_default`; inside `web`, `localhost` means `web`. Course version: AC215 L10, 17:46 |
| 7 | Three ways to talk (500) | REST vs WebSocket vs bidirectional stream: who opens, how long, what flows | `/retrieve` (one letter, one reply), `/ws/voice` (a held line), Nova (a phone line); line thickness ∝ duration |
| 8 | Who may knock (400) | Origin header, CORS, why WebSockets need their own check; API key | `Origin: https://evil.example` → 403 `forbidden_origin` at the bridge; no CORS middleware anywhere |
| 9 | A sealed envelope (250) | HTTPS/TLS as a preview | Our app has no TLS code at all; TLS ends at the load balancer (INFERRED, settled in E9) |
| 10 | Recap (200) | "Three addresses, one request" replayed | |

**Diagrams.** V-A `RequestTrace` (introduced here: three addresses, one request); the HTTP envelope unfolding
(headers outside, body inside, status badge back); the café fence (a stranger's arrow bouncing off `127.0.0.1`); the
three conversations; the TLS envelope teaser.

**Ponders.**
1. Ch.3: "The server listens on `0.0.0.0` inside the container. Is it exposed to the café Wi-Fi?" — No. The publish
   rule `127.0.0.1:8080` decides.
2. Ch.6: "Inside the `web` container, what does `http://localhost:8080` reach?" — `web` itself, where nothing listens
   on 8080.
3. Ch.7: "Why is `/health` keyless?" — The health checks (Compose locally, the load balancer in the cloud) call it
   without a key, and it touches no AWS.
4. Ch.8: "Which header can a web page not fake?" — `Origin`.

**Live captures (local, free).** `just demo`, then `curl -v localhost:8080/health`; DevTools → Network on one
`/api/ask` (task L1 below).

**Length / parts.** 2 parts, ~3,580 words, ~20.6 narration minutes, ~27 minutes final (as briefed).

**Builds on / links.** Season 1 E0 S09 (door metaphor). AC215 L4 (ports and Compose, 18:40–29:59), L10 (Docker
networks, the browser as integrator, CORS), L18 ("a Python function becomes a URL"). Feeds E3 (WebSocket details), E4
(the request in the voice path), E6 (Compose networks), E9 (HTTPS hop by hop).

**Milestones.** M2 (the local request path since 10-04), M3 (HTTPS and the API key), M4 (127.0.0.1 binds, origin check
on `/api/ask`).

**Rests on.** `cloud-deploy-network` §12 and glossary; `containers-local` §3.5–3.6; `app-web` §3, §9;
`app-retrieve-pipeline` §3.1–3.2.

---

### E2 · 21,154 lines: what every folder is for, and how it grew (2 parts, ~30–31 min, ~3,870 words)

**Promise.** Know what each of the nine `src/` folders, `evaluation/` and the tests are for; which quarter of the code
runs while a caller waits; and the day, the reason and the person behind each part.

**Hook (a number).** "Only about one line in four of our code runs while someone is on a call." So what is the other
72 % for? (The answer-a-caller files are 5,971 of 21,154 lines ≈ 28 %; E2 brief.)

**After E2 Conny can:**
1. Read the inventory (MEASURED in the digest): evaluation 5,912 · voice 3,403 · reranker 3,168 · retrieve 3,155 ·
   chunk 1,414 · web 835 · data 776 · extract 681 · validate 472 · kb-sync 330 — plus 12,331 lines of tests.
2. Sort the code into three jobs: **build the library** (data, ingest, extract, chunk, validate, kb-sync — offline,
   one-shot), **answer a caller** (web, voice, retrieve — live), **measure and improve** (evaluation, reranker,
   experiments).
3. Say what the hot path is (voice + web + retrieve production ≈ 5,970 lines, ~28 %, an upper bound; INFERRED) and what "experiment
   code ships behind a flag" means: retrieve is 55 % production, 27 % experiments, 18 % evaluation.
4. Recognise the same anatomy in every service folder: `Dockerfile`, `pyproject.toml`, `uv.lock`, README, `tests/`.
5. Tell the timeline: September, before this history (account, voice prototype; season 1 recorded those commits in the old repo); 10-04 the first commit (+7.9k lines, an import);
   10-10 `make` → `just`; 10-18 the provider registry (Conny); **10-19, the day the repo got its shape** (`services/`
   → `src/` "Milestone 2 layout", validate, the web UI, the first `tests.yml`, the repo rename; Nova 2.5 becomes the
   default on 10-20 after the validation runs); 11-04/11-11 M3; 11-19 → 11-28 M4.
6. Explain the two root commits and the merge that joins them (`c7aa75f` + `bd8d8ce` → `41d9ea5`).
7. Read the who-built-what table and the plan-vs-git mismatch for M4, gently: the team plan names an owner, git names
   whoever committed; "Claude" commits are INFERRED to be agent sessions.
8. Read history herself: `git log --since … --until`, `--follow`, `git merge-base --is-ancestor`; and spot stale docs
   as a skill.

**Part 1: the map (~1,800 words, ~14 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | One in four (250) | The hook | The treemap, hot path lit BLUE, offline GREY |
| 2 | Three jobs of the code (400) | Build / answer / improve | Season 1 E1 draft S03 "two halves", now with a third |
| 3 | One folder per job (350) | The shared anatomy of a service; why each has its own lock | `src/chunk/` opened like a drawer; forward pointer to E6 for "why one container per step" |
| 4 | Inside retrieve: 55 / 27 / 18 (300) | Production vs experiments vs evaluation in one package | Pie chart; the `feedback` and `intent` modes as experiment code that still ships (link season 1 E6) |
| 5 | Where tests, docs and deploy live (300) | The rest of the tree | `src/*/tests`, `tests/integration`, `tests/system`, `evaluation/tests`; `justfile`, four compose files, `deploy/`, `docs/milestone2–4`, `docs/decisions/` |
| 6 | The pipeline at a glance (200) | Six one-shot steps passing files through S3 prefixes | `raw/ → text/ → chunks/ → vectors`; the RAG mechanics are season 1 E2, the engineering is E6 |

**Part 2: the story (~1,900 words, ~14 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 7 | Before git (200) | What existed before the first commit | The account (09-29) and the voice prototype |
| 8 | Two springs, one river (300) | Root commits, merges | The two-root git graph |
| 9 | 10-19, the day the repo got its shape (400) | Why a layout change is a milestone | The commit burst on the calendar ribbon; validation runs 9/11 → … → 45/50 |
| 10 | November, the cloud month (300) | The staircase climbs | 11-04 and 11-11 widenings; reranker, deploy, monitoring, API key (each a "see E7–E10" chip) |
| 11 | The M4 week (350) | Workstreams and owners | Her commits — provider registry, workstream 3, CI/test/design-doc commits of 11-26 — framed "you shipped this"; the plan-vs-git matrix |
| 12 | Work that didn't ship, and reading history yourself (250) | Branches not merged; git commands | Helen's persona branches (agent speaks first); `main` behind `milestone4`; the three commands |
| 13 | Recap (100) | | |

**Diagrams.** V-O treemap (hot path BLUE, offline GREY); swimlane timeline per person (kit colours, Junyi `#9FB4FF`, a
dashed "Claude" lane) with milestone bands; the two-root git graph with branch tips as flags; the plan-vs-git matrix
(gently framed).

**Ponders.**
1. Ch.1: "Which part of retrieve could you delete without changing a single live call in `just up`?" — The
   experiment and evaluation modules behind flags that are off by default (INFERRED; settle by grepping the flag
   defaults).
2. Ch.8: "Why does the very first commit already have 7,903 lines?" — It imported work that existed before git.
3. Ch.11: "A TF asks who wrote `ci.yml`. What does git say, and what should the team say?" — Git names Conny's
   account; the plan names Caroline; make sure whoever is named can explain it.

**Live captures (local git, free).** `TZ=America/New_York git log --all --oneline --since '2026-10-19 00:00' --until
'2026-10-20 00:00' | wc -l` → 57 (pinned to the team's time zone with explicit midnights; the unpinned form gives
different answers on different machines, E2 brief); `git log
--graph --oneline --all | head`; `gh api …/pulls/3 --jq .user.login` to settle the "Claude" authorship (task G2).

**Length / parts.** 2 parts, ~3,870 words, ~22.2 narration minutes, ~30–31 minutes final (as briefed).

**Builds on / links.** Season 1 E1 draft S03–S05 (seven containers, branch map — historical, superseded here); the
`git-branch-pointer` reference episode for git basics; AC215 L9 (uv + just, our exact toolchain).

**Milestones.** M1 → M4, the whole timeline.

**Rests on.** `history` (all); `app-retrieve-pipeline` §2, §8; `app-voice` §1; `app-web` §2; `containers-local` §9;
`video-conventions` §c.1.

---

### E3 · One question I: from your mouth to Nova (2 parts, ~32 min, ~4,300 words)

**Promise.** Follow your voice, 32 milliseconds at a time, from the microphone through the page, a WebSocket and the
bridge into Nova Sonic, and back out of your speaker. Learn every message on that wire and where the voice agent
actually lives.

**Hook.** Press Start; within a second Nova is listening. Yet `docker compose ps` lists no voice container — only
`retrieve` and `web` — and the `voice-smoke` container just exits. **Where is the voice agent?** It is a library
imported inside `web` (`web` builds from `src/` because its `pyproject.toml` depends on `{path = "../voice"}`).

**After E3 Conny can:**
1. Draw the three conversations of one call: browser ↔ bridge (WebSocket), bridge ↔ Nova (bidirectional stream),
   voice ↔ retrieve (REST, in E4).
2. Say what is frontend and what is backend in our repo: `index.html` (87 lines) and `app.js` (317) plus a 37-line
   audio worklet run in the browser — no React, no build step (MEASURED); `server.py` (343 lines, FastAPI) and
   `src/voice` (3,403) are the backend the browser talks to.
3. Name the bridge's three routes (counters) behind door 8765: `GET /` and static files, `GET /api/status` and `POST /api/ask`, and `/ws/voice`.
4. Compute the audio numbers: the mic at 48 kHz float → the worklet resamples to 16 kHz Int16 → 512 samples = 1,024
   bytes = 32 ms → about 31 frames and 32 KB a second up; Nova replies at 24 kHz, played with a 55 ms lead.
5. List every WebSocket message both ways and the page's reaction: `status`, `ready` (with sample rates), binary
   audio, `transcript`, `tool`, `intake_state`, `interrupt`, `error`, `stop`.
6. Read the page's state machine (Ready → Preparing → Connecting → Listening/Speaking/Muted → Ended, with error exits)
   and the 20-second `ready` timer.
7. Explain the "brain vs phone line" design: one `VoiceSession` holds everything shared; each provider (Nova, OpenAI
   Realtime, ElevenLabs, fake) implements five transport methods — her own provider registry (`f830a56`, 10-18).
8. Name Nova's event brackets in order: `sessionStart` (maxTokens 256, endpointing MEDIUM) → `promptStart` (4 tools,
   voice `matthew`, 24 kHz) → SYSTEM text → one open USER audio block → … → `contentEnd` / `promptEnd` / `sessionEnd`.
9. Explain the bridge's two loops (`stream_speech`, `stream_updates` polling every 0.12 s), why the voice package knows
   nothing about WebSockets, and barge-in in four hops; why the laptop CLI needs an echo gate and the browser does not.

**Part 1: the page and the bridge (~2,100 words, ~16 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | Where is the voice agent? (250) | Library vs service | `docker compose ps` shows 2 services; the path dependency; renamed `voice` → `voice-smoke` (`07349cc`) |
| 2 | Three counters behind one door (350) | FastAPI routes; request/response vs a held line | `GET /`, `/api/status`, `/api/ask`, `/ws/voice`. Course version: AC215 L18 |
| 3 | The page loads (300) | Static files, `no-store`, the status probe, the mock badge | The `/api/status` fields; "Knowledge search connected" |
| 4 | Your microphone becomes numbers (450) | Sample rate, PCM16, AudioWorklet, resampling | V-B `AudioConveyor`: 48 kHz float → Int16 → 1,024-byte frame |
| 5 | Opening the line (400) | The handshake, the origin check (callback to E1), the `ready` contract, the 20 s timer | Playing 24 kHz audio at 16 kHz sounds slow and deep |
| 6 | States the TF will click (350) | The page state machine; `data-testid`s (M4) | The 18 test ids; mock badge vs real |

**Part 2: the bridge and Nova (~2,200 words, ~16 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 7 | Brain vs phone line (400) | Abstract base class, provider registry, lazy imports, preflight | Her commits `f830a56`, `191fb7e`; the four-provider table |
| 8 | Russian dolls: Nova's events (450) | A bidirectional stream of JSON events; base64 audio; endpointing | V-C `EventBrackets` with the real `sessionStart` values; the credential quirk (the SDK reads only env vars, so the resolver copies them in) |
| 9 | Two loops and a poll (400) | asyncio tasks; polling; a write lock | `stream_speech` / `stream_updates`; the polling-window diagram |
| 10 | Talking over each other (350) | Barge-in in four hops; queue drain; the CLI echo gate | Conveyor belt dumped into a bin; the 1.8× echo bouncer; coupling drifting to k = 0.03 |
| 11 | Ending a call, and the 8-minute wall (300) | `close()` waits 4 s for tools; the unhandled session cap | INFERRED behaviour near 8 minutes, and the check that would settle it |
| 12 | Recap and test yourself (300) | Every message, both ways, on one table | |

**Diagrams.** V-A `RequestTrace` (browser → bridge → Nova); V-B `AudioConveyor` (both directions, rates and byte
sizes); V-C `EventBrackets`; the polling window (a lookup that finishes between ticks); the page state machine;
"brain vs phone line" class boxes.

**Ponders.**
1. Ch.4: "How many bytes a second leave your laptop while you are silent?" — Still about 32 KB/s. Silence is
   streamed, and Nova bills input for the whole session.
2. Ch.5: "The bridge only listens on your laptop. Why does it still check `Origin`?" — Any website open in your
   browser can reach localhost.
3. Ch.9: "A lookup starts and finishes between two polls. What does the page see?" — Only `finished`; that is why
   lines are created on the first update.
4. Ch.10: "Who stops the speech on a barge-in, Nova or us?" — Both: Nova stops generating, we drop the audio already
   queued.

**Errata to state.** The design doc says the page "holds frames back" past 500 KB; the code drops them. The code closes a
foreign origin with 1008 before `accept()` (`src/web/server.py:220-221`), but the client sees **HTTP 403 Forbidden at the
handshake; no WebSocket ever opens** (MEASURED in E1 and E3). Several docstrings
still say "Nova 2 Sonic"; the default is 2.5.

**Live captures.** DevTools → Network → WS → Messages for one `just demo` call (free, task L2); optionally one real
`just up` call with `docker compose logs web` (a few cents, task A9).

**Length / parts.** 2 parts, ~4,300 words, ~24.7 narration minutes, ~32 minutes final (as briefed).

**Builds on / links.** E1 (WebSocket, origin). Season 1 E4 draft (S01–S04 skeleton, re-read at `milestone4` with
every module renamed). AC215 L18 (FastAPI, static frontend), L10 (the browser as integrator), L6 (tool calls), L7
(the agent loop).

**Milestones.** Voice agent from 10-04 (pre-M2/M2); page and bridge born 10-19 (Marco's page, moved into `src/web` by
Nadir "for the Milestone 2 layout"); providers 10-18; Nova 2.5 on 10-20. M4: `data-testid`s, states, the ready
timer, the mock badge, the fake provider.

**Rests on.** `app-web` §1–6, §8, §11 steps 1–8, §12–13; `app-voice` §1–4, §9; `containers-local` §1.3;
`cloud-deploy-network` §12.

---

### E4 · One question II: the tool call, retrieve and the way back (2 parts, ~35 min, ~4,650 words)

**Promise.** Follow the moment Nova says "let me check": a tool call, an HTTP request, retrieve's nine stops, two
Bedrock searches and back, through the rules our code refuses to leave to the model. End with the whole journey of
one spoken question on one strip.

**Hook.** In slow motion, the source cards appear on screen **before** you hear the answer. Is the page reading the
future? No: `record["output"]` is set before the tool result is sent to Nova, and the bridge's next poll shows it.

**After E4 Conny can:**
1. Explain why a tool call is not an HTTP request from Nova: it is a `toolUse` event on the open stream; *our* process
   makes the HTTP call, in its own asyncio task, matched by `toolUseId`.
2. Write the exact `/retrieve` request the voice agent sends: `{"query": "<question> (person aged 74; Monmouth
   County)", "top_k": 5, "search_mode": "baseline", "program": "MLTSS"}`, 12 s timeout; and why "New Jersey" is never a
   county.
3. Walk retrieve's nine stops: key → validation (422) → `build_filter` ("MLTSS" → two exact labels, MEASURED) → ask for
   10 candidates **plus a parallel curated search (2 Bedrock calls, not 1 as `API.md` says)** → drop unverified table
   rows → `prefer_latest` (older figures to `superseded`) → rerank (off in `just up`) → curated pin → cut to 5.
4. Name retrieve's five endpoints, which need the key, which call AWS, and how retrieve *finds* the KB
   (`config/knowledge-base.json`, written by kb-sync, so no id in code).
5. Read the response JSON and know which field must always be blurred (`knowledge_base_id`).
6. Explain what the voice side does with the passages: dedupe, keep ≤ 6, speakable text (table rows → sentences),
   `preferred` first, then **newest date first when rerank is off** — Bedrock's relevance order is replaced — plus the
   long `guidance` note; and when the agent says "I could not verify".
7. Explain the three events back to Nova (`contentStart(TOOL)` / `toolResult` / `contentEnd`; JSON inside JSON) and our
   error mapping (401, 502, 504, timeout → "could not verify", never AWS text).
8. Explain why intake is enforced by code: the six-question state machine, evidence checks ("my mom" never proves
   "daughter"), the fail-closed phone gate (full 10-digit readback + "correct?" + an explicit yes), a local JSON file
   opened with mode `x`.
9. Compare the typed path (`POST /api/ask`: passages, not an answer) with the spoken path, and narrate the **19 stages
   of one spoken question** with a "where does this run, what does it cost" badge on each.

**Part 1: out to the library (~2,200 words, ~16 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | Sources before speech (250) | The hook; ordering of events | Slow-motion capture of a real call (CAPTURED LIVE candidate) |
| 2 | "Let me check" is an event (350) | `toolUse`, claim tickets by `toolUseId`, task + thread executor | Overlapping tools keep their own outputs (Caroline's fix; the test name on screen) |
| 3 | Building the question (300) | `build_lookup_query`; county normalisation | `normalize_county("New Jersey")` is None; "mom mouth" → "Did you mean Monmouth County?" |
| 4 | The request, literally (350) | Method, path, headers, body over Compose DNS (callback to E1) | The request text on screen, then V-A to `retrieve:8080` |
| 5 | Retrieve's nine stops (650) | FastAPI dependency (key), pydantic (422), exact-match filters, candidate pool, parallel curated search | `build_filter("MLTSS")` JSON (MEASURED); V-D `TenInFiveOut` |
| 6 | Our rules, not Bedrock's (300) | Latest-year policy; curated pin; the reranker drawn dashed "off in `just up`" | JACC 2025 vs 2026 toy passages (MEASURED) |

**Part 2: back to the voice (~2,100 words, ~16 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 7 | The answer JSON (250) | Response fields; latency fields; what to blur | The trimmed answer with the $2,982 passage, `rerank_status`, `<KB_ID>` |
| 8 | Speakable, sorted, with a sticky note (350) | Markdown → speech; the newest-first surprise; guidance | One passage before and after `speakable_passage` |
| 9 | Three events back to Nova (200) | The TOOL content block | "A letter inside an envelope" |
| 10 | When things fail (300) | 401/502/504/timeout → "could not verify"; page states | A Bedrock throttle → 502 → "could not verify", no AWS text anywhere |
| 11 | The callback gate (450) | State machine; evidence checks; fail-closed; idempotent | "My mom" ≠ daughter; the readback sequence; the file landing in `./data/intakes/` |
| 12 | Two paths, one retrieve (200) | `/api/ask` vs the spoken path | The exact `/api/ask` request and response |
| 13 | One question, 19 stages (350) | The whole journey on one strip; which hops cost money | V-Q, reused in E12 |

**Diagrams.** V-A continued (tool → retrieve → Bedrock KB → S3 Vectors); V-D `TenInFiveOut`; the "nine stops"
swimlane with `retriever.py` line ranges; the intake funnel with "model guess" arrows bouncing off; "two paths, one
retrieve"; **V-Q the 19-stage journey strip**, the season's capstone diagram.

**Ponders.**
1. Ch.2: "Does Nova ever see our network?" — No. It only asks for a tool by name.
2. Ch.5: "One spoken question about MLTSS: how many Bedrock searches?" — Two; the curated search runs in parallel. An
   integration test made this hidden cost a visible number.
3. Ch.8: "With rerank off, whose order does Nova hear?" — Newest date first, not Bedrock's relevance.
4. Ch.11: "The model passes `relationship: daughter`. Why is it dropped?" — The caller never said it. The model's
   arguments are not evidence.
5. Ch.13: "Which of the 19 stages cost money?" — Only the arrows that cross into AWS: the Nova stream and the Bedrock
   searches.

**Errata to state.** `API.md` "one Bedrock query per `/retrieve`" (often two) and "draft, Pending"; the parent-context
400 uses a different error shape (`{"detail"}`); mock mode returns `queries_used: []`; speculative text is what gets
recorded in the transcript.

**Live captures.** `just demo` + `curl … /retrieve` (free, L3); `just up` + the same curl piped through
`jq 'del(.knowledge_base_id)'` (fractions of a cent, A8); the two Bedrock calls are shown by the integration test
(`tests/integration/test_bridge_to_retrieve.py:88-91`), not by the log, whose one INFO line prints `searches=1`
because it counts `queries_used` (`retriever.py:636-638`); `just smoke --expect-tool lookup_program_info` then `jq` on `data/voice-smoke.json` (cents, A9).

**Length / parts.** 2 parts, ~4,650 words, ~26.7 narration minutes, ~35 minutes final (as briefed). **Split watch:**
at 4,650 words E4 is 50 words under the 4,700-word split rule; any growth in the script triggers the split at the
S06/S07 seam (retrieve's JSON leaving port 8080), giving two episodes of ≈ 18 and ≈ 17 minutes.

**Builds on / links.** E3 (the open stream), E1 (HTTP). Season 1 E2 (the library) and E6 (measuring search, RRF) as
background, linked not re-taught; season 1 E5's plan (grounding, intake) is folded in here. AC215 L5 (RAG), L6
(function calling), L18 (FastAPI and pydantic).

**Milestones.** M2: retrieve from the first commit (10-04), voice tools and intake (10-04 → 10-19). M3: the API key,
`/rerank`, reranker order kept by the voice client, error format, EMF (11-11). M4: `/api/ask`, mock retrieve.

**Rests on.** `app-voice` §4–7, §10; `app-retrieve-pipeline` §1–6, §10–11, §14; `app-web` §7–8, §11;
`cicd-testing` §9.2.

---

### E5 · One badge: the AWS account, IAM and every service we touch (2 parts, ~28–29 min, ~3,840 words)

**Promise.** Follow your own login from the SSO page to an 8-hour key in `~/.aws`, into a container and onto a
Bedrock call. On the way, walk through every AWS service the project touches, as doors the badge opens or keeps
shut.

**Hook.** `aws sts get-caller-identity` works. You can list the *names* of production load balancers and log groups
starting `careonex-…`, yet you cannot read one line of them, and the voice CLI says "Set AWS credentials first".
**You share a building with a real business** — the same account hosts Nadir's production CareOneX system.

**After E5 Conny can:**
1. Explain account, region (`us-east-1`) and IAM with our account, and the naming fence: production `careonex-*`,
   course `ac215-*`.
2. Walk the SSO login in ten steps: invite → `aws configure sso` → `aws sso login` → token cache → STS keys valid 8 h
   → `sts get-caller-identity` → `~/.aws` mounted **read-write** into containers (botocore rewrites the token cache) →
   on ECS no profile at all (the task role, E9).
3. Tell apart permission set (template `AC215`), role (`AWSReservedSSO_AC215_…`) and profile (`careonex-team`).
4. Read one Allow statement and one Deny guard rail, and why Deny beats Allow; the rulebook size: 31 statements,
   ≈ 8,980 of 10,240 characters as applied (9,145 in the committed template, whose 33 `<TEAM_ACCOUNT_ID>`
   placeholders are 5 characters longer than an account number; MEASURED), "about one more widening fits".
5. Explain why the four FullAccess policies were declined (each covers the whole account, production included) and
   what proves the fence works (51 simulated cases plus live AccessDenied).
6. Explain roles as hats: trust policy vs permission policy, PassRole, the confused-deputy guard; name the six
   `AC215-*` service roles.
7. **The service atlas.** Sort every service into: *used and billing* (Bedrock: Nova 2.5 Sonic, Titan v2, the KB on S3
   Vectors; S3; in M3 ECR, ECS/Fargate/ALB, Secrets Manager, CloudWatch, SageMaker), *used and free* (IAM Identity
   Center, IAM, STS, SNS, Budgets, Service Quotas, Access Analyzer), *allowed but unused* (Polly, Claude, Voxtral,
   Cohere Embed, Nova Multimodal), *evaluation only* (Nova Lite/Pro/2 Lite, Cohere Rerank), and *never used* (EKS /
   Kubernetes, Lambda, App Runner, CloudFormation, Model Registry, Cost Explorer for teammates; EventBridge has a role
   but no schedule). Each with one sentence and its milestone.
8. Explain the voice quirk (`touch ~/.aws/credentials`) and why the bucket name must never be shown (S3 names are
   global, so ours carries the account id).

**Part 1: the badge (~1,900 words, ~14 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | Two businesses, one building (300) | Account, region, a production neighbour | V-E `FencedBuilding`; production names seen through the glass |
| 2 | From face to badge (500) | Identity Center, MFA, token cache, STS, 8-hour expiry | `ExpiredToken` after lunch; `just up` refusing to start without `sts` (`justfile:14`). Reuses season 1 E0 S05 |
| 3 | The badge enters a container (350) | The read-write mount; the credential chain; `$env:HOME` on Windows | `docker-compose.yml:19-22`; reuses E0 S07. Course version: AC215 L10 (ADC ↔ the AWS chain) |
| 4 | The voice quirk (250) | A preflight stricter than the resolver | `providers/__init__.py:41-50` vs the resolver |
| 5 | The rulebook and the staircase (500) | Statements, conditions, Deny beats Allow; size limit; declined FullAccess; simulation | `ac215-smoke` allowed vs `careonex-smoke` refused; the five widening steps |

**Part 2: the doors (~1,900 words, ~14 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 6 | Hats for machines (450) | Roles, trust, PassRole, confused deputy | Six hats handed only to their own service; passing `AC215-EcsTaskRole` to Lambda is denied |
| 7 | The service atlas (900) | Every service: what it is, what we use it for, its milestone, whether it bills while idle | V-S atlas grid in five groups: people · data · models · compute · operations, plus a greyed "never used" shelf |
| 8 | What you can and can't see (300) | Read vs write; why list actions leak names; never `get-secret-value` | `describe-secret` vs `get-secret-value` |
| 9 | Recap (250) | | |

**Diagrams.** V-E `FencedBuilding`; the SSO handshake sequence (portal → MFA → token cache → STS → 8 h keys → boto3 →
containers); hats and PassRole; V-S the service atlas, coloured by status, GOLD coin tag on "bills while idle"; the
policy evaluator (no rule = no; Allow; Deny wins).

**Ponders.**
1. Ch.2: "Your terminal works at 9 am and fails at 5:30 pm. What expired?" — The 8-hour session.
2. Ch.3: "Why is `~/.aws` mounted read-write?" — botocore rewrites the SSO token cache.
3. Ch.5: "FullAccess would have been easier. What could a teammate have broken?" — Production stacks, the production
   API, production logs.
4. Ch.7: "Which doors cost money right now with nobody using them?" — ECR images, the secret, possibly 3 alarms,
   logs, S3 and S3 Vectors: about $1–2 a month (INFERRED; E10 does the bill).

**Errata to state.** TEAM_SETUP's stale lines ("SageMaker not yet in this policy", "only Nova 2 Sonic"); README:461
sends readers to Cost Explorer, which teammates cannot open; the **two SageMaker fences** (account policy: 7 instance
types, 14,400 s; our launcher: 2 types, 7,200 s — see C1) previewed here, taught in E7.

**Privacy.** The highest-risk episode. Every `sts` output and ARN redacted; the portal URL never shown; the console
drawn as an `illustration`; bucket names written `ac215-program-kb-<TEAM_ACCOUNT_ID>`.

**Live captures (Conny's login, read-only).** A1 (`sts get-caller-identity`, masked), A2 (the two `AC215-*` budgets),
A3 (does `describe-budgets` list more? the expected AccessDenied is itself a teaching fact).

**Length / parts.** 2 parts, ~3,840 words, ~22.1 narration minutes, ~28–29 minutes final (as briefed).

**Builds on / links.** Season 1 E0 S05–S07 (sign-in, region, the mount), reused with a "still true" badge. AC215 L10
(identity, principal/role/resource), L15 (IAM on AWS). Prepares E7, E8, E9, E10.

**Milestones.** M1 (09-29), M2 (10-03 S3/KB widening), M3 (11-04 and 11-11 widenings, six roles, budgets).

**Rests on.** `aws-account` §1–7, §10, §12, §15; `history` §1.0, §7 hook 9; `ml-on-aws` §7.

---

### E6 · One line of code: from the editor to a container, and to one command (2 parts, ~34–35 min, ~4,620 words)

**Promise.** Change one line of `src/chunk` or `src/retrieve` and follow it into an image layer, a container, a
Compose network and a port on your laptop. Leave knowing what Docker actually is, what our "microservices" are, and
why your own M4 commits made `just up` and `just demo` safe for a stranger.

**Hook.** Two near-misses, both fixed in M4. Until 11-23, the first command a grader typed, plain `docker compose
up`, would have started all nine services: the six pipeline jobs (which write to S3 and start a billed Bedrock
ingestion), retrieve, web and the voice smoke test (before `3fa3d40` no service had a profile; MEASURED 9 lit vs 2 in E12). And M2's `docker
compose ps` showed `0.0.0.0:8080->8080`, while M4's shows `127.0.0.1:8080->8080`: **one number decides whether a
stranger on the café Wi-Fi can spend the team's Bedrock money.** Both fixes are Conny's (`3fa3d40`, `49d9253`).

**After E6 Conny can:**
1. Climb the virtualization ladder: process → container (namespaces as walls, cgroups as meters, a shared kernel) →
   VM (own kernel) → the hidden Linux VM under Docker Desktop on a Mac (why "give Docker 4 GB") → the Fargate microVM
   (INFERRED, finished in E8). Answer "is a container a small VM?" correctly.
2. Read any of our Dockerfiles line by line — `python:3.12-slim`, the copied `uv` binary, dependencies before code,
   non-root `app` uid 1000, ENTRYPOINT vs CMD — and predict which layers rebuild after an edit (and why `web` is the
   exception: no dependency-only layer).
3. Tell the wish list (`pyproject.toml`) from the receipt (`uv.lock`; 11 lockfiles, 12,458 lines, MEASURED) and what
   `--frozen` guarantees.
4. Explain build context and `.dockerignore`: why `web` builds from `src/`, and why `question.wav` is in the
   `voice-smoke` image but not in `web`'s. (The causality runs the other way from what a first draft said: the mock
   caller reads a script because nothing transcribes audio without Nova, not because the WAV is missing.)
5. **Answer "what microservices do we have?"** Six one-shot batch jobs (the pipeline), two long-running services
   (`retrieve`, and `web`, which hosts the voice agent as a library), one smoke test; 9 Compose services from 8 images
   (`ingest` reuses `data`'s image); 2 run by default; the reranker is a library inside retrieve; only retrieve ever
   ran on AWS.
6. Explain the pipeline as six runners passing a baton through S3 prefixes, and why `just run` uses `--no-deps`.
7. Read `docker-compose.yml`: anchors, `${VAR:-default}`, profiles (2 / 8 / 3 / 9 services for none / pipeline / smoke
   / `*`, MEASURED), `depends_on` conditions, health checks, service DNS, volumes (`~/.aws` read-write; `./data` →
   intakes).
8. Narrate `just up` second by second (host `sts` check → build → network → retrieve healthy → `web` starts → `--wait`
   returns, ≈ 16 s) and say why "healthy" does not mean "AWS works".
9. Explain `just demo`: the mock override file, `CAREONEX_MOCK=1` set in exactly one place, two locks on the no-AWS
   door (`volumes: !reset []` and `config.session()` raising), what stays real and what is fake; and how override
   files stack (mock, cloud, cross-encoder).

**Part 1: from a file to a box (~2,200 words, ~17 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | One number changed (250) | The hook | M2 vs M4 `docker compose ps` lines |
| 2 | Houses, apartments and a hidden VM (500) | The virtualization ladder | V-F `ApartmentBuilding`; retrieve's process inside its own walls (`careonex-retrieve serve` is PID 1; `docker compose exec` starts a sibling with its own PID), uid 1000. Course versions: AC215 L1, L2 |
| 3 | A Dockerfile, line by line (500) | The shared pattern | `src/data/Dockerfile:1-36` (the commented one) |
| 4 | Layers and the cache (350) | What an edit rebuilds | V-G `LayerStack`: edit `chunker.py`, then `uv.lock` |
| 5 | Wish list and receipt (300) | `pyproject` vs `uv.lock`; extras; one lock per service | Only extract needs PDF parsers; only the deploy image needs torch |
| 6 | Same files, two images (300) | Build context and `.dockerignore` | `question.wav` in `voice-smoke`, not in `web` |

**Part 2: from boxes to one command (~2,300 words, ~17 min) — stamped M4, watchable on its own**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 7 | What are our microservices? (350) | Service vs library vs job; why one container per step | The nine-row service table; the voice agent drawn nested in `web` |
| 8 | Six runners and a baton (300) | One-shot containers; the bucket as message bus; `--no-deps` | `raw/ → text/ → chunks/ → vectors`. Course version: AC215 L3 ("the bucket is the message bus") |
| 9 | The seating chart and its light switches (400) | Compose services, anchors, profiles | `config --services` four times: 2 → 8 → 3 → 9 |
| 10 | Doors, names and lent folders (300) | Ports and service DNS (callback to E1); bind mounts | `localhost:8080` vs `retrieve:8080`; the intake file appearing on the host |
| 11 | `just up`, second by second (400) | Health checks, `depends_on: service_healthy`, `--wait` | V-A on the laptop plus the 0–16 s timeline (starting → healthy; first probe at 5 s, most likely already green, INFERRED until capture L4-e) |
| 12 | `just demo`: a dress rehearsal with two locks (450) | Override files; what is real vs fake | `just demo` vs `just up` side by side; the 14-passage mock answer (scores 0.733 → 0.467, MEASURED) |
| 13 | Recap (100) | | |

**Diagrams.** V-F `ApartmentBuilding`; V-G `LayerStack`; build-context spotlight cones (`src/retrieve` narrow, `src/`
wide with `*.wav` greyed); the pipeline relay; profiles as light switches on nine service cards; the laptop at `just
up` (Compose network box, `127.0.0.1` doors, `~/.aws` arrows "rw: token refresh"); the `up --wait` timeline; override
files as transparent sheets.

**Ponders.**
1. Ch.2: "On a Mac, how many Linux kernels run when `just up` is up?" — One, inside Docker Desktop's VM.
2. Ch.4: "You edit `server.py`. Why does `uv sync` re-run for `web` but not for `chunk`?" — `web`'s Dockerfile has no
   dependency-only layer.
3. Ch.8: "Why might `docker compose run kb-sync status` re-run the whole pipeline?" — `depends_on` walks the chain back
   to `data`; hence `--no-deps`.
4. Ch.11: "`just up` says healthy; your first call fails with 'Token has expired'. Contradiction?" — No. Health checks
   never call AWS.
5. Ch.12: "Why is `CAREONEX_MOCK=1` set in exactly one file?" — So a stray value in someone's `.env` never changes
   `just up`.

**Errata to state.** `design.md:297` credits `depends_on` for the pipeline order (the justfile does it); the README
calls `python:3.12-slim` "pinned" (a floating tag, not a digest); "eight containers" vs nine services; a compose
comment still says "Nova 2 Sonic"; in mock mode the reply says `baseline` whatever was asked; mock intakes vanish at
`just down` (INFERRED); the ready-timeout text mentions SSO even in mock mode.

**Live captures (local, free).** L4: `docker compose config --services` with each profile; `docker compose ps`
showing `(healthy)`; `docker compose exec retrieve sh -c 'tr "\0" " " < /proc/1/cmdline; echo; id'` (PID 1 is the
server; `exec` itself runs as a sibling process); a timed
rebuild before and after touching one `.py` file.

**Length / parts.** 2 parts, ~4,620 words, ~26.6 narration minutes, ~34–35 minutes final (as briefed). Split point pre-agreed: if the
script passes 4,700 words, Part 2 becomes its own episode ("One command for a stranger").

**Builds on / links.** E1 (ports, names), E5 (the badge in the mount). Season 1 E0 S04, S07, S09 (env-var sticky
notes, the mount, "frozen lunch box"), reused; season 1 E2 (pipeline RAG mechanics) linked. AC215 L1, L2, L3, L4, L9.

**Milestones.** M2: the containerized pipeline, the `src/` layout, Compose (from 10-04; layout 10-19). M4: profiles,
health checks, 127.0.0.1, mock mode, `just up` / `just demo` — workstream 3, deliverable 2b, Conny's.

**Rests on.** `containers-local` (all); `app-retrieve-pipeline` §6–7; `cicd-testing` §8; `app-web` §10; `history` §1.3,
§5.1 row 2b.

---

### E7 · One training run: renting a GPU, a gate that says no, a model in a layer (2 parts, ~31–32 min, ~4,260 words)

**Promise.** Follow Marco's 2,611 labelled pairs through one `CreateTrainingJob` request, a rented T4 GPU, the
`/opt/ml` drawers, a model in S3, a pipeline with a gate that once said "no", and into a Docker layer that answers a
live `/retrieve` within a 1,000 ms deadline.

**Hook.** We paid for **319 seconds** of GPU (about $0.065). The model learned for **44** of them. What were we paying
for? Machine boot and a 9.9 GB image pull.

**After E7 Conny can:**
1. Say why we trained anything: on 30 human questions the right passage was in the top 5 for 27 but at rank 1 for
   only 5 — "ranking is the gap"; and why a cross-encoder (reads question and passage together) beats re-scoring with
   Titan (the index already reads that way, so nothing changed).
2. Describe the data: 2,611 train pairs (889 positive), 371 validation pairs from 38 questions, an unlabelled test
   channel; leakage rules; why test labels never reach AWS.
3. Read the one request body field by field: role, AWS's PyTorch DLC image, script mode (our ~20 KB tarball, no
   Dockerfile of ours), 14 `MetricDefinitions`, channels, instance, `MaxRuntimeInSeconds`, tags.
4. Draw the `/opt/ml` drawers and the billed lifecycle: Pending (free) → Starting/Downloading → Training → Uploading;
   per-second billing, 319 s × $0.736/h = $0.065.
5. Explain "print a line, the platform makes a graph": `METRIC val_ndcg5=…` plus a regex — the twin of EMF in E10.
6. Explain W&B offline-then-sync and the leak that forced Job 2 (the bucket name, which carries the account id,
   reached W&B; commit `aa55e98`), and why no key ever goes into a job (`DescribeTrainingJob` shows the environment in
   clear text).
7. Explain the guard rails as **two fences** (MEASURED): our launcher allows 2 instance types and 7,200 s
   (`launch.py:60`), inside the account policy's 7 types and 14,400 s (`ac215-permission-set.json:204-226`); dry run
   unless `--confirm`.
8. Read the pipeline DAG (Preprocess → Train → Evaluate → Decide → Approve/Fail), property references, the gate
   (`wiring-check` rejected 0.8832 < 0.8848; `full-gpu` approved at 0.9372), caching (the 2 min 40 s rerun with no GPU),
   and "approved is not registered" (no Model Registry, an S3 `approved/` copy).
9. Follow the model into a live call: baked into the retrieve image, `HF_HUB_OFFLINE=1`, `careonex_reranker.json`
   traceability, one scoring thread, the 1,000 ms deadline and fallback; and know that the deployed model is the
   launcher job's, not the pipeline-approved one, and that `just up` does not rerank.

**Part 1: the job (~2,000 words, ~15 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | 319 seconds, 44 of them learning (250) | The hook | V-N `TrainingTimeline` with the GOLD $0.065 meter |
| 2 | A second reader (300) | Bi-encoder vs cross-encoder | The Sussex County hard negative (right county, wrong office, label 0) |
| 3 | The data, and keeping the exam clean (350) | Pairs, labels, `pos_weight` 1.94, splits, leakage | The 12-field row, of which 3 reach the loss |
| 4 | One request rents a kitchen (450) | `CreateTrainingJob`, DLC, script mode, PassRole (callback to E5), tags | The request body; the 20 KB tarball vs the 9.9 GB image. Course versions: AC215 L13, L15 |
| 5 | The drawers (300) | `/opt/ml` input/model/output/failure; `model.tar.gz` | The hotel-room drawers |
| 6 | A print becomes a graph; a key that never travels (350) | `MetricDefinitions`; W&B offline + sync | Job 1 vs Job 2 |

**Part 2: the gate and the way into a call (~2,000 words, ~15 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 7 | Two fences around a GPU (300) | IAM conditions vs launcher checks; Deny beats Allow | 14,400 s / 7 types vs 7,200 s / 2 types; worst case per g4dn job $2.94 vs $1.47 (MEASURED arithmetic) |
| 8 | A recipe with a gate (500) | SageMaker Pipelines; parameters; property references; ConditionStep; FailStep | The gate scoreboard |
| 9 | The rerun that rented nothing (250) | Caching keyed on arguments | 11.5 min → 2 min 40 s |
| 10 | Approved is not registered (200) | Model Registry vs an S3 folder | `approval.json` |
| 11 | From S3 to a Docker layer to a lookup (450) | Baking the model; traceability; deadline and fallback | `/rerank` toy (−9.19 vs +5.11, 23 ms); 3.90 on the $2,982 passage; handoff to E8 |
| 12 | Honest caveats and recap (300) | LLM-generated validation; 15 → 18 of 30 is a direction, not significance; no recorded test-set result for the graded model | |

**Diagrams.** Bi-encoder vs cross-encoder; V-N `TrainingTimeline`; the `/opt/ml` drawers; the W&B detour (RED X on "key
into the job"); the pipeline DAG with cache badges; the gate scoreboard; the two fences as concentric rings; the
model-to-live-call conveyor (handoff to V-H in E8).

**Ponders.**
1. Ch.2: "Why does re-scoring with Titan embeddings change nothing?" — The index already uses Titan; a reranker must
   read differently.
2. Ch.4: "Why is the W&B key never put in the job?" — Anyone with describe access could read it.
3. Ch.8: "The wiring-check run failed. Bug or good news?" — Good news: the gate works.
4. Ch.11: "GPU to train, CPU to serve. Why?" — Thousands of pair passes to train vs ten per lookup; an always-on GPU
   is expensive.

**Errata to state.** The "4-hour cap" / "7,200 is the IAM cap" confusion (`src/reranker/README.md:217`,
`SAGEMAKER_SETUP.md`, `.env.example:83`); slide 10's "waits on IAM, about 14 min"; the estimator's 40 pairs/s vs about
178 observed; the deployed model ≠ the pipeline-approved model.

**Live captures (Conny's login, read-only).** A4 (`describe-training-job --query` with safe fields only — **never
without `--query`**: older jobs hold a key in their environment), A5 (`list-pipeline-executions`). Never show
`docs/milestone3/training-run.md:24` (a W&B URL with a personal account name).

**Length / parts.** 2 parts, ~4,260 words, ~24.5 narration minutes, ~31–32 minutes final (as briefed).

**Builds on / links.** E5 (roles, PassRole, the fence), E6 (images). Season 1 E6 (the "fourth dial" it only hinted
at). AC215 L8 (fine-tuning), L13 (W&B, renting a training machine), L15 (SageMaker on AWS).

**Milestones.** M3 objective 1 (training; plan owner Conny, commits "Claude" and Conny) and objective 3 (pipeline,
Marco), 11-04 → 11-12.

**Rests on.** `ml-on-aws` (all); `aws-account` §2 rows 13–14, §4; `monitoring` §4–5.

---

### E8 · To the cloud I: a shelf and a taxi — ECR, ECS Express, Fargate, and the Kubernetes we didn't use (2 parts, ~30–31 min, ~4,060 words)

**Promise.** Take the retrieve image with the fine-tuned model baked in, build it for the right CPU, put it on AWS's
shelf, and make one API call that builds a small building around it: a rented machine, a receptionist, an address, a
fire alarm and a diary. Then put the Kubernetes words you have heard next to the ECS words we actually used.

**Hook.** For M3 the voice code learned one thing, to send a key header when one is set (two lines,
`retrieval.py:32-33`, `c2268a0`, 11-12 03:33 UTC; E9); everything else was one string: `http://retrieve:8080` became
`https://<SERVICE_URL>` (`docker-compose.cloud.yml`, two variables per service: the URL and the key). Between those two strings sit a registry, an orchestrator, a
rented microVM, a load balancer, a certificate, three IAM roles, a secret and a bill of about $6 a day. And a riddle:
the deploy image is "about 2.1 GB" on the laptop, "547 MB" in ECR, and a model swap uploads "88 MB". How are all three
true?

**After E8 Conny can:**
1. Build the deploy image: a base image plus a three-line deploy Dockerfile whose build context is the model folder;
   say why baking beats downloading at start ("one tag pins code and model").
2. Explain CPU architectures: `linux/amd64` to match `cpuArchitecture: X86_64`; `exec format error`; `buildx
   --platform` on Apple silicon.
3. Explain registry, repository, tag and digest with our names: `ac215-retrieve`; the tag convention `<model
   run>-<git commit>` (e.g. `ac215-rr-marco1-20261112-000941-0d0ce6f`); URIs always written
   `<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/…`; `get-login-password`; layer sharing (the 88 MB model swap) and
   compressed vs unpacked size (INFERRED; settled by A6).
4. Explain what an orchestrator promises (desired count, replace a dead task, roll out a new tag) and the ECS
   vocabulary in our project: cluster `default`, service, task definition, task.
5. Explain Fargate: CPU and memory rented while the task exists (billed per second, stopped only by deleting it), no machine of ours, a vCPU is a hyperthread; why 2 → 4 vCPU
   (median rerank 976 ms with 4/20 fallbacks vs 559 ms with 0), and the price (≈ $3.3 → ≈ $5.6–6.1/day, even idle).
6. Read `express-service.json` field by field (three role ARNs, `healthCheckPath /health`, image, port 8080,
   `CAREONEX_EMF=1`, `secrets`, 4096/8192, `X86_64`, scaling 1/1) and list what Express built: ALB, target group,
   security groups, HTTPS URL, autoscaling, log group, RollbackAlarm — and what was left out on purpose (the default
   VPC and cluster).
7. Narrate a deploy's life: the 5-minute birth (23:04:41 → 23:09:43), 30 s of HTML 503 after "steady", ~10-minute
   redeploys, a 5 % canary, the real automatic rollback at 00:25 on 11-12, teardown on 11-26, and what stays (ECR).
8. Map Kubernetes to ECS (Pod ↔ Task, Deployment ↔ Service, manifest ↔ task definition, Ingress/LoadBalancer ↔ ALB,
   Node ↔ hidden, probe ↔ `/health`, HPA ↔ scaling target) and say plainly **why we never used Kubernetes**: one
   stateless service, no EKS permissions, a control plane we would pay for (INFERRED); App Runner closed to new
   customers; Cloud Run scales to zero, ECS Express does not.
9. Answer "how many microservices on AWS?": **one** container service (retrieve, reranker in-process); everything else
   on AWS is a managed service we call; the bridge and the voice agent never ran there.

**Part 1: from the laptop to a shelf (~2,000 words, ~15 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | One variable, eight machines (250) | Local vs cloud wiring | Two panels, the same voice code |
| 2 | Two builds and a baked model (400) | Base + deploy Dockerfile; build context = model folder; `HF_HUB_OFFLINE=1`; build secrets vs `ARG` | `deploy/retrieve/Dockerfile` (3 lines) |
| 3 | Plugs and sockets: amd64 (300) | CPU architecture; emulation | A RED arm64 image bouncing off the X86_64 check (V-H) |
| 4 | A warehouse shelf: ECR (500) | Registry, repository, tag, digest; login; push; scan on push; layer sharing | The tag history; the 88 MB swap (`Dockerfile.swap-model`, pinned by digest); the size riddle |
| 5 | Run it the way ECS will (250) | `docker run` with the profile mounted; check `/health` `reranker.loaded`, not only 200 | Model load 4.7 s; rerank 418 ms + Bedrock 891 ms on a 4-core laptop |
| 6 | What an orchestrator promises (300) | Desired state; restart; roll out | `scalingTarget` 1/1 |

**Part 2: one call builds a building (~2,000 words, ~15 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 7 | One JSON file builds a building (450) | `express-service.json` field by field; what Express built and what we left out | "What one Express call builds"; the 5-minute birth timeline |
| 8 | A taxi, not a car: Fargate (400) | Serverless in the ECS sense; size is latency is money | The 2 → 4 vCPU table with the 1,000 ms stopwatch; V-J `CostMeters` taxi meter |
| 9 | Canary, rollback, teardown (350) | 5 % for 3 minutes; RollbackAlarm; delete; what stays | The canary that undid a deploy at 00:25; the switch-off on 11-26 |
| 10 | The Kubernetes we didn't use (500) | The orchestrator Rosetta stone; Cloud Run, App Runner | L22's cheese app on the left, our retrieve on the right. Course versions: AC215 L22, L14 |
| 11 | How many microservices? Recap (300) | One on AWS; two on the laptop; the virtualization ladder's last rung | The ladder from E6 completed with the Fargate microVM (INFERRED) |

**Diagrams.** V-H `ImageConveyor` (build → tag → push → ECR shelf → ECS pull → Fargate task; RED arm64 bounce); layer
dedup on push (only the top slab travels); "what one Express call builds" (JSON in the centre, arrows to each built
piece, dashed boxes for omitted keys); the canary timeline with the rollback branch; V-T the Kubernetes ↔ ECS Rosetta
stone; V-J the taxi meter running with no passengers.

**Ponders.**
1. Ch.4: "Why does swapping only the model upload 88 MB instead of 2 GB?" — ECR already holds the lower layers.
2. Ch.6: "Scaling is pinned at 1/1 and the task crashes. What does ECS do?" — Starts a new one; that is its promise.
3. Ch.8: "At 2 vCPU no lookup failed, yet the team doubled the size. Why?" — 4 of 20 silently fell back to Bedrock's
   order.
4. Ch.10: "Name one thing Kubernetes would have given us that ECS Express also gave us, and one thing it would have
   cost." — Both give a desired count, rolling deploys and a load balancer; Kubernetes adds a control plane and nodes to
   run and pay for.

**Errata and M5 warnings.** The deploy README still says "Deployed", says "two placeholders" (there are three), and
lists `secrets` and EMF as "not yet"; `docker-compose.cloud.yml` defaults to the deleted host; the log-group recipe
contradicts what Express actually did. The image sizes quoted four ways (226 MB, 1.42 GB, ~2.1 GB, 547 MB) — none
lying.

**Live captures (Conny's login, read-only).** A6 (`ecr describe-images` sizes and push dates), A7 (`ecs list-services
--cluster default`, expect none; `list-task-definitions --family-prefix ac215` then `describe-task-definition --query`
fields only). Never show `deploy/retrieve/README.md:12-16`, `docker-compose.cloud.yml:9,13`, `src/retrieve/API.md:14`
or `deployed-service-curl.png` unredacted.

**Length / parts.** 2 parts, ~4,060 words, ~23.3 narration minutes, ~30–31 minutes final (as briefed).

**Builds on / links.** E6 (images, layers, the ladder), E7 (the model being baked), E5 (roles). Season 1 E1 S06 ("SOW:
GCP vs built: AWS") as a hook beat. AC215 L2 (arm64/amd64, 22:46), L14 (Cloud Run; the file-vs-container ×
VM-vs-serverless 2×2), L15 (ECR push, 22:35), L22 (Kubernetes), L20 (IaC, the road not taken: we have none).

**Milestones.** M3 objective 2, serverless deployment (plan owner Conny; all `deploy/retrieve` commits authored
"Claude", framed "the runbook written under your objective"); deleted 11-26 (M4 task A7); M5 recreates it.

**Rests on.** `cloud-deploy-network` §1–6, §10–11, §13–14; `containers-local` §1.4, §8; `ml-on-aws` §9; `aws-account`
§2 rows 15–18.

---

### E9 · To the cloud II: one HTTPS request, three hats and a key in a locker (2 parts, ~27–28 min, ~3,650 words)

**Promise.** Follow one HTTPS request from your laptop to the container in AWS and back. Every hop gets a name —
phone book, sealed envelope, receptionist, door list, bouncer — and you see how a secret reaches a container without
ever being written down.

**Hook.** Right after the API-key deploy on 2026-11-12, three calls went to **the same URL**: `/health` without a key
→ 200; `/retrieve` without a key → 401; `/retrieve` with the key → reranked in 367 ms. Who said no, and how did the
container learn the key?

**After E9 Conny can:**
1. Trace a request: DNS name → load-balancer IPs → TCP 443 → TLS handshake → the ALB ends TLS (INFERRED) → listener →
   target group → task IP :8080 in plain HTTP → uvicorn → FastAPI key dependency → handler → boto3 (task role) →
   Bedrock → rerank → 200.
2. Tell an ALB-generated HTML 503 (the team's reading: routing for the new host still settling, INFERRED) from our JSON 503.
3. Explain the neighbourhood: the default VPC with public subnets, security groups as door lists, public IPv4 at
   $0.005/h each, and why the plain-HTTP hop is acceptable inside the VPC (INFERRED). Contrast with private subnets
   and NAT.
4. Explain the three hats on a task-start timeline: the **infrastructure role** builds the load balancer; the
   **execution role** pulls the image, reads the secret and opens the logs; the **task role** is what our Python calls
   Bedrock and S3 as — with different trust principals (`ecs.amazonaws.com` vs `ecs-tasks.amazonaws.com`).
5. Follow the key: `openssl rand` → Secrets Manager `ac215/retrieve-api-key` → its ARN in `secrets` → the execution
   role at task start → env `CAREONEX_API_KEY` → `secrets.compare_digest`; the client's different name,
   `CAREONEX_RETRIEVE_API_KEY`; and the live test's `CAREONEX_API_KEY` again, used as a client ("three names: server,
   client, live test; one key").
6. Explain why `/health` must stay keyless (the load balancer calls it).
7. Do the latency budget at 4 vCPU: Bedrock ≈ 354 ms + rerank ≈ 559 ms ≈ 1,060 ms per request, against a 12 s client
   timeout.
8. Explain the laptop end: `docker-compose.cloud.yml` changes one address variable
   (`CAREONEX_RETRIEVE_URL`) and adds one key variable (`CAREONEX_RETRIEVE_API_KEY`, required by `:?`); `just ui-cloud` and `just
   smoke-cloud` used it and now fail.
9. List what M5 must fix before recreating the service: the runbook's `SECRET_ARN` used before it is defined, the stale
   hostname defaults, the possible port-80 probe in `/api/status` (INFERRED).

**Part 1: getting there (~1,800 words, ~14 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | Three calls, one URL (250) | The hook | 200 / 401 / 367 ms |
| 2 | The phone book (300) | Public DNS; a name → load-balancer IPs | `<SERVICE_URL>` resolving (drawn, never shown) |
| 3 | The sealed envelope (400) | TLS handshake, certificates, where encryption ends | Our app has no TLS code; the padlock breaks at the ALB; the certificate is Express-managed (INFERRED; settle with `curl -v` at the M5 recreate) |
| 4 | The receptionist (450) | ALB, listener, target group, health check | 30 s of HTML 503 after "steady state" |
| 5 | The neighbourhood (400) | VPC, subnets, security groups, IPv4 cost | Default VPC, public subnets; contrast L16's private subnets + NAT |

**Part 2: who is allowed, and as whom (~1,900 words, ~14 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 6 | Three hats, one start-up (450) | Infrastructure / execution / task roles | V-I `ThreeHats` with the real 03:47:01 "read the secret through the task execution role" line |
| 7 | A key in a locker (400) | Secrets Manager → env var; constant-time compare | 401 without the key, 367 ms with it, `/health` keyless; "three names, one key" (each side's unit test checks its own copy; only a test that runs both ends together checks the copies against each other (see E11)) |
| 8 | The whole trip, timed (400) | The request in sequence lanes with timings | V-A cloud form: ≈ 1,060 ms at 4 vCPU |
| 9 | The laptop end, and a to-do list for M5 (450) | One env var switches local ↔ cloud; the dead link; the runbook bug | Run the runbook top to bottom in a fresh shell: step 4 sends an empty ARN |
| 10 | Recap (200) | | |

**Diagrams.** HTTPS sequence lanes (client, DNS, ALB, task/uvicorn, FastAPI dependency, Bedrock, reranker) with real
timings; the TLS envelope sealing and breaking; the network neighbourhood (VPC box, subnets, security-group door lists,
GOLD IPv4 coins); V-I `ThreeHats` with trust padlocks; the secret's journey; local vs cloud wiring (one env var).

**Ponders.**
1. Ch.3: "Does our container ever see HTTPS?" — No (INFERRED): the ALB ends TLS and forwards plain HTTP to 8080.
2. Ch.4: "Why must `/health` not need a key?" — The load balancer calls it without one.
3. Ch.6: "Which hat reads the secret, and which hat calls Bedrock?" — Execution role, before our code starts; task
   role, from our code.
4. Ch.7: "Why does the server's variable name differ from the client's?" — One is compared, one is sent; each side's unit test checks its own copy; only a test that runs both ends together checks the copies against each other (see E11).

**Errata.** The runbook's `SECRET_ARN` ordering; `docker-compose.cloud.yml` and `API.md` pointing at the deleted host
(never shown); the header comment of `docker-compose.cloud.yml:4-5` tells the reader to run `get-secret-value`
(a season never-run; M5 item: point to a safer recipe); the `/api/status` port-80 probe for an HTTPS URL (INFERRED bug).

**Live captures (Conny's login, read-only).** A10 (`logs filter-log-events` for `"reranker loaded"` in the retained log
group, if it still exists; redact ARNs). `elbv2 describe-load-balancers` only if production names are never recorded.

**Length / parts.** 2 parts, ~3,650 words, ~21.0 narration minutes, ~27–28 minutes final (as briefed).

**Builds on / links.** E1 (the envelope, status codes), E5 (roles, PassRole), E8 (the service). AC215 L10 (identity
for code), L14 ("who may call vs who it runs as", 15:13), L16-exam (VPC, NAT), L18 (health checks; CORS vs a key).

**Milestones.** M3 objective 2 (deployment) and objective 5 (working API: Helen's key, `/rerank`, error shape, live
test), 11-11 → 11-12.

**Rests on.** `cloud-deploy-network` §7–9, §12–13; `aws-account` §3, §2 rows 18–19, 25; `app-retrieve-pipeline`
§3.1–3.2.

---

### E10 · Watched and billed: one lookup in CloudWatch, one dollar to the bill (2 parts, ~30 min, ~4,060 words)

**Promise.** Part 1 follows one lookup's printed line into CloudWatch, where it becomes four metrics, a dashboard
graph, an alarm and an e-mail. Part 2 follows one dollar: what costs money per call, per second and per hour; what M3
really cost; what still bills today; and exactly what you can and cannot see of the bill.

**Hook.**
- Part 1: "A 200 OK can be a failure." When the reranker is late it silently falls back to Bedrock's order; every
  health check stays green while callers get worse answers. Only one number notices.
- Part 2: the team docs price the same ECS service five ways, among them "$50 a month", "$1.70 a day" and "$170–185 per
  30 days". Which
  is real — and why can only one person on the team check?

**After E10 Conny can:**
1. Tell apart log, metric, alarm, notification and dashboard, each with our object.
2. Explain EMF: one pure-JSON `print` after each successful lookup becomes 4 metrics in `CareOneX/Retrieve` with
   dimension `RerankMode`, with no SDK call and no permission; why `print`, not `logging`.
3. Say what is and is not counted: failed lookups emit nothing; `/rerank` and mock mode emit nothing; the question is
   never a metric dimension (personal data, and every distinct value would be a new paid metric), but its first 80
   characters are in the human log line, kept 30 days.
4. Read the 8-panel dashboard and explain p95 vs average (95 × 300 ms + 5 × 3 s averages 435 ms).
5. Read the three alarms (5xx ≥ 1; fallbacks ≥ 3 in 5 min; p95 > 800 ms for 15 min), `notBreaching`, why 800, and the
   chain to the SNS e-mail (the test alarm at 03:00:22, OK at 03:01:33); Express's RollbackAlarm as a fourth.
6. Name what is in the dark: the voice agent and bridge, speech quality, 4xx, ALB-generated 5xx (INFERRED), cost, and
   everything since 11-26.
7. Sort our costs into three meters with real numbers: per call (Nova ≈ $0.06–0.08 per 5-minute test, silence billed;
   two Bedrock searches per lookup), bills while a job runs and stops itself (SageMaker $0.065 for the graded job), bills
   while it exists and stops only when deleted (ECS ≈ $0.24/h ≈ $5.6–6.1/day with zero callers), plus storage per
   GB-month. Both of the last two are metered per second; the difference is what stops the meter.
8. Reconcile the five prices ($50 predates the 4-vCPU resize; ≈ 14–15 days ≈ $79–92, MEASURED arithmetic on INFERRED hours; E8's `checks/e8_facts.sh`) and explain why budgets
   are smoke alarms, not sprinklers ($30 Bedrock, $40 SageMaker, $200 all services; alerts go to Nadir; nothing stops).
9. Run her own read-only cost checklist (the two `AC215-*` budgets she can view, "is anything hourly running?", what
   bills while idle ≈ $1–2/month, INFERRED), know what needs Nadir (Cost Explorer, the $200 budget, billing metrics —
   which include production, so ask first), and the commands never to run (`set-alarm-state` e-mails the team;
   `put-dashboard`, `delete-alarms`).

**Part 1: one lookup, watched (~2,000 words, ~15 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | 200 OK, worse answer (250) | "Up" is not "good"; answered? answered well? trained well? | A fallback record: `RerankLatency` 1003, `RerankError` "timeout: over 1000 ms" |
| 2 | Diary, thermometer, smoke detector (300) | Logs vs metrics vs alarms | Our three objects |
| 3 | One lookup, two lines (450) | EMF; stdout vs stderr; the privacy rule | The real 11-12 lookup turned into its EMF JSON (MEASURED offline); V-K `EMFFunnel` |
| 4 | The dashboard and the average that lies (350) | Namespaces, dimensions, statistics, percentiles | The 8-panel map; 100 dots |
| 5 | Three tripwires and an e-mail (400) | Alarm rules, periods, `notBreaching`, SNS | The test alarm and its e-mail; the fallback stopwatch 165 / 559 / 800 / 976 / 1000 ms |
| 6 | In the light and in the dark (250) | What is not monitored | The system map with the dark parts shaded and the "deleted 11-26" stamp |

**Part 2: one dollar, followed (~2,000 words, ~15 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 7 | Three meters (450) | Per call / per second / per hour (+ per GB-month) | V-J `CostMeters`: a 5-minute Nova test, the 319 s job, the ECS taxi meter |
| 8 | Five prices for one service (400) | Reading a cost table | The five-row contradiction table; the runbook's hourly breakdown ($0.197 task + $0.023 ALB + IPv4) |
| 9 | Smoke alarms, not sprinklers (300) | AWS Budgets; who gets the e-mail | The three budgets |
| 10 | What still bills today (350) | Idle costs | ECR images, $0.40 per secret, alarms, logs (SageMaker groups never expire), versioned S3, S3 Vectors |
| 11 | Your cost checklist (350) | Read-only commands she can run; what needs Nadir; what never to run | A2/A11 captures, redacted |
| 12 | Recap (150) | | |

**Diagrams.** V-K `EMFFunnel` (stderr human line + stdout EMF → log group → funnel → four gauges; RED X on "question
text"); the dashboard grid to scale; the alarm chain (buckets → OK → ALARM → SNS → inbox); percentile vs average dots;
V-J `CostMeters` (coin slot, stopwatch, taxi meter, shelf rent; the taxi meter switched off on 11-26); the "light and
dark" map; a "who sees the bill" diagram (Conny: `ViewBudget` on two budgets; Nadir: Cost Explorer).

**Ponders.**
1. Ch.3: "Which line carries the caller's question to CloudWatch, the metric line or the diary line?" — The diary
   line (80 characters).
2. Ch.5: "The task died and the load balancer answers 503 itself. Which of our alarms fires?" — None (INFERRED): target 5xx
   sees nothing, and `notBreaching` keeps the rest OK.
3. Ch.7: "Which cost more: the whole training run, or one week of the idle service?" — The service, by roughly 600× ($0.07
   vs ≈ $40).
4. Ch.9: "A budget hits 100 %. What stops?" — Nothing. It sends an e-mail to the owner.

**Errata to state.** README:361 and `monitoring.md:3` speak of the monitoring in the present tense; the bare
`RerankError` words in the doc (the real strings carry suffixes); a macOS-only `date -v` in a recipe; an unused
`PutMetricData` permission; the $50/month figure.

**Live-capture caution.** Her role can `set-alarm-state` (e-mails the team) and delete alarms and dashboards: the
episode shows only read-only listings (A11, A12). Never show `sns list-subscriptions-by-topic` output (e-mail
addresses).

**Length / parts.** 2 parts, ~4,060 words, ~23 narration minutes, ~30 minutes final (as briefed).

**Builds on / links.** E8 (what is billed by the hour), E9 (the requests being watched), E7 (the METRIC twin), E4 (two
Bedrock calls per lookup). Season 1 E2's S3 Vectors vs OpenSearch cost beat. AC215 L18 (alive vs ready), L14 (scale
to zero, the contrast), L23 (running servers on AWS). No AC215 lecture covers CloudWatch, so this episode carries its
own definitions.

**Milestones.** M3 objective 4 (monitoring, Caroline; 11-11 → 11-12). Cost is cross-cutting: the M1 Bedrock budget,
the M3 SageMaker and ECS spend, the M4 teardown (task A7, Conny), and M4's "no new AWS".

**Rests on.** `monitoring` (all); `aws-account` §2 rows 20–27, §8; `cloud-deploy-network` §11; `app-voice` §12.

---

### E11 · One push: CI, lint and three sizes of tests (and the CD we don't have) (2 parts, ~31–33 min, ~4,300 words)

**Promise.** Every push to a pull request rents a clean computer from GitHub, rebuilds our world on it, and drives the
whole app in a real browser with a fake microphone — with no AWS anywhere. Learn exactly what "14 green checks"
proves, what it cannot, and why there is no CD yet.

**Hook.** In the system test, Chromium's fake microphone plays a person asking whether Medicaid pays for in-home help.
The transcript on screen says **"What is the income limit for MLTSS in New Jersey?"**, and the test passes. Is that a
bug? No: the fake provider counts 16,000 bytes and then reads its script. This episode is about exactly where "real"
stops.

**After E11 Conny can:**
1. Read `ci.yml` with the CI vocabulary: triggers (every PR, pushes to `main`/`milestone4`, a manual button), runner,
   job, step, action, matrix, `needs`, cache, artifact, summary, per-PR concurrency, `permissions: contents: read`, no
   `paths:` filter on purpose.
2. Draw the job graph with real timings: `lint` → `unit` ×9 → `coverage`; `integration`; `build` (8 images) →
   `system`. 1 + 9 + 1 + 1 + 1 + 1 = 14 checks, 3 min 20 s on the first run.
3. Tell lint, format and type-check apart: ruff E/F/I and ESLint bug rules; formatting deferred to M5; no type check;
   `.git-blame-ignore-revs`.
4. Place our numbers on the pyramid: 653 unit tests collected / 654 reported (+116 evaluation), 10 integration (the
   real retrieve app on uvicorn with `FakeBedrock`), 11 system (Playwright, `data-testid`s, a fake mic, a faked clock),
   5 live (skipped).
5. Name the test doubles and where each is used: fakes (moto's mini-S3, `FakeBedrock`, the fake voice provider), stubs
   (botocore `Stubber`), monkeypatch, and mock mode as a whole-app switch. The rule: "fake AWS, run everything else".
6. Read coverage honestly: line, not branch; executed, not checked; 50 % floor; retrieve 86 %; kb-sync 41 % → 100 % with
   `Stubber`; the coverage job that has no checkout and only downloads nine `coverage.xml` files.
7. Explain one integration test (the key is sent and enforced; a 401 before any billable search, `bedrock.calls ==
   []`) and the test that counts two Bedrock calls per MLTSS question.
8. Explain the red-on-purpose guards: `"mock": true` checked first; system tests fail rather than skip when `CI=true`;
   `pytest -m integration` with zero matches exits 5.
9. Say what green cannot prove (Nova's ears, Bedrock's ranking, real IAM and keys) and what covers it instead
   (validation runs, real-Nova screenshots, the manual live test); why CI has no AWS credentials by design; what CD
   would need (an OIDC role: an IAM change) and that it is M5; and that whether required checks are set is unknown
   (one `gh api` call settles it).

**Part 1: from push to unit tests (~2,100 words, ~16 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | The microphone that hears one thing (250) | The hook | Chromium WAV vs the scripted transcript |
| 2 | From `tests.yml` to `ci.yml` (200) | The born-on beat | 10-19 (M2 seed) → 11-26 |
| 3 | A robot with a clean room (350) | Triggers; a fresh runner; token permissions; concurrency | A runner's life; why a push to a feature branch alone runs nothing |
| 4 | The job graph (300) | `needs`, matrix, `fail-fast: false`, timeouts | V-L `JobDAG`: lint 21 s … build 87 s, system 84 s. Course version: AC215 L21 |
| 5 | Spell-checkers for code (300) | ruff, ESLint, the lock check, `compose config` | The 23 hand fixes; ESLint's first finding (`args` unused) |
| 6 | Unit tests and their doubles (450) | pytest, markers, `--strict-markers`; moto vs Stubber vs monkeypatch | `test_auth.py`; kb-sync 41 % → 100 %. Course version: AC215 L9 |
| 7 | Coverage, and what it can't say (250) | Line coverage; the floor | Nine `coverage.xml` files becoming one table |

**Part 2: from real HTTP to a real browser (~2,200 words, ~16 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 8 | Integration: real pieces, fake cloud (450) | Starting the real app in a thread; `FakeBedrock`; wiring both ends | `test_the_api_key_is_sent_and_enforced`; "three names, one key" (closes E9's ponder); `bedrock.calls == [question] * 2` (closes E4's) |
| 9 | Eight images, no shelf (250) | `buildx bake`; GHA cache scopes; CI builds but never pushes | The build job has no login and no push step |
| 10 | Mock mode, the dress rehearsal again (300) | Where reality ends per test level | V-M `RealityBands`: the fake boundary moving right as the level goes up; Nova and Bedrock outside every band |
| 11 | A robot hand on the mouse (450) | Playwright; `data-testid`; fake media flags; `page.route`; `clock.fast_forward` | 20 seconds in zero seconds; `evil.example` → 403 |
| 12 | What green can't prove, and where CD would go (450) | The limits table; no CD; the M5 list; branch protection | `design.md`'s M5 list; the `gh api …/protection` check |
| 13 | Recap (150) | | |

**Diagrams.** V-L `JobDAG` with timings; a runner's life (only caches and artifacts survive); the test pyramid with
our numbers and "real | faked" strips; V-M `RealityBands`; `Stubber` queue vs moto mini-S3; concurrency lanes (a PR
cancels its stale run; `milestone4` never cancelled).

**Ponders.**
1. Ch.3: "You pushed to `m4/foo` and nothing ran. Why?" — Pushes trigger CI only on `main` and `milestone4`; open a
   draft PR.
2. Ch.6: "Why use both moto and `Stubber`?" — moto lacks data sources and ingestion jobs, and `Stubber` asserts the
   parameters.
3. Ch.8: "Both unit suites pass, yet the key isn't sent. Which test catches it?" — The integration test.
4. Ch.11: "Locally the system tests skip without a mock app; in CI they fail. Why?" — A skip in CI would look green
   while proving nothing.
5. Ch.12: "Coverage is 86 %. Is retrieve 86 % correct?" — No. Coverage counts lines run, not behaviour checked.

**Errata to state.** The "8 slow training tests skipped" label (really 7 SDK skips + 1 module skip, MEASURED); 653
collected vs 654 reported; the CI evidence folder shows 7 system tests (now 11); `ci-run.png` and
`coverage-summary.png` are missing; "no sleeps" vs one deliberate 500 ms wait.

**Live captures (GitHub, read-only; no AWS).** G1: `gh api repos/<owner>/AC215_CareOneX/commits/<final hash>/check-runs`
and `…/branches/milestone4/protection` (a 404 means not protected) — useful for M4 itself; a screenshot of the latest
run page fills the missing `ci-run.png`. L5: `just demo` then `just test-system` locally.

**Length / parts.** 2 parts, ~4,300 words, ~24.7 narration minutes, ~31–33 minutes final (as briefed).

**Builds on / links.** E6 (images, mock mode), E3 (`data-testid`s, page states), E4 and E9 (the tests that close their
ponders). AC215 L9 (test levels, pytest, markers, uv + just — exactly our toolchain), L21 (`ci.yml` anatomy, gates as
exit codes, branch protection), L23 (CD on AWS, "what M5 adds").

**Milestones.** M4 deliverables 3 (CI), 4 (tests and coverage), 5 (test docs), 11-23 → 11-28 (workstreams 4 and 5,
Caroline and Helen in the plan; the CI/test/doc commits of 11-26 under Conny's account). A first `tests.yml` from 10-19
(M2). CD is M5.

**Rests on.** `cicd-testing` (all); `containers-local` §6; `app-web` §8; `history` §1.3, §5.1 rows 3–5.

---

### E12 · Milestone 4 decoded: a stranger's path from clone to demo, and how to defend it (2 parts, ~29–30 min, ~3,830 words)

**Promise.** Follow the grader's path — `git clone`, `just demo`, the page, the design document, the CI badge, the
test docs, the TF's "explain this file" — and come out knowing what M4 asks, what we built for each ask, where the
proof lives, what is still open, which episode explains each piece, and what Milestone 5 changes.

**Hook.** A TF types `git clone … && just demo` on a laptop with no AWS account. A few minutes later the first time (two image
builds; seconds after that, INFERRED until capture L6) the page says "Mock mode · no AWS". **Every one of those
minutes is graded, and many of them are commits under your name.** Then the
TF pastes the cloud URL the README still prints — a dead link. What else in our submission tells a story that is no
longer true?

**After E12 Conny can:**
1. State M4 in one sentence: a stranger can start the app with one command, use it through a finished page, and trust
   it because a robot checks every change — all explained in one design document and a 15-minute talk; no new AWS;
   the whole app in the cloud with deploy-on-merge waits for M5.
2. Map each course deliverable to our artifact, its proof file, its status and its explaining episode (the table in
   "Start here").
3. Walk `docs/milestone4/design.md`'s 14 sections and say which episode explains each, where the doc matches the code
   (§6–7) and where it does not (the reranker framing, "holds back", 1008, `depends_on`).
4. Answer the ten likely TF questions in 30 seconds each (the list in "Start here").
5. Know the stale lines a TF would trip on: the README's cloud URL and "stays up until M3 is graded", the owner column
   vs git authorship, `OPEN_ITEMS.md`, a decision record that was never written.
6. Recite the 12-01 checklist: CI green on the final commit; branch protection checked; the recording; README stale
   lines; freeze by 18:00, full hash on Canvas by 22:00 ET.
7. Say what M5 inherits: recreate retrieve from the runbook (fix `SECRET_ARN` first, new URL), deploy the whole app
   with authentication, deploy-on-merge from CI (AWS credentials in CI — an IAM change), enforce `ruff format`, decide
   whether to re-arm monitoring.

**Part 1: the stranger's path (~1,700 words, ~13 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 1 | The graded first minute (250) | The hook | The `just demo` timeline (V-A, mock form) |
| 2 | M4 in one sentence (250) | M4 changes how you start and check the app, not what it does | What `docker compose up` starts before and after M4: 9 lit vs 2 lit |
| 3 | Five asks, five answers (600) | The deliverable checklist with proof files | Five cards turning green; a grey "recording" card and a grey "required checks?" card |
| 4 | Who built what, honestly (300) | Plan vs git; why every teammate must be able to explain every part | The plan-vs-git matrix, framed "make sure the named owner can explain it" |
| 5 | The design doc as a map of this season (300) | Its 14 sections → episodes | Side-by-side doc lines and code lines |

**Part 2: the TF drill and what comes next (~1,700 words, ~13 min)**

| # | Chapter (~words) | Teaches | CareOneX toy example |
| --- | --- | --- | --- |
| 6 | Ten questions, 30 seconds each (800) | Rapid answers built from E1–E11 | One card per question, each with its episode chip |
| 7 | What's left before 12-01 (250) | The checklist, with the `gh api` commands to verify | Freeze, hash, Canvas |
| 8 | Milestone 5 (300) | The layer cake gets a dashed sixth layer | Laptop → ECS + CD arrow |
| 9 | Season recap (350) | The 19-stage strip and the layer cake, both fully lit; the same request in three milestones | V-Q and the cake |

**Diagrams.** The deliverable cards; the plan-vs-git matrix; the design-doc-section → episode map; V-M `RealityBands`
(what mock mode proves); the before/after of `docker compose up`; the completed layer cake with the dashed M5 layer;
V-Q the 19-stage strip.

**Ponders.**
1. Ch.2: "Is M4 'containerized' if M2 already had containers?" — M2 containerized the pipeline; M4 made the app start
   with one command, healthy, and kept the pipeline out of the default start.
2. Ch.3: "Does mock mode prove the AI answers well?" — No. It proves the page, bridge, tool call and API work together.
3. Ch.6: "Is Milestone 4 deployed on AWS?" — No. It runs on the laptop and still calls Bedrock and S3 (or nothing, in
   mock mode).
4. Ch.6: "The TF asks Nadir about `ci.yml`; git says Conny's account wrote it. What should the team do tonight?" —
   Decide what the owner column claims, and make sure that person can explain the file.

**Live captures.** L6: a clean-clone `just demo` on a fresh directory, timed (what a TF will do). G1 (CI on the final
hash, branch protection).

**Length / parts.** 2 parts, ~3,830 words, ~22 narration minutes, ~29–30 minutes final (as briefed).

**Builds on / links.** Every earlier episode; AC215 L21 (CI), L18 (frontend), L23 (CD, as the M5 preview). Supersedes
season 1's planned E7 ("Where we are and what next").

**Milestones.** M4, mapped back to M2 and M3, with M5 ahead.

**Rests on.** `history` §3–5, §8; `cicd-testing` §1, §10–13, §19; `containers-local` §5–6; `app-web` §2, §8, §12;
`aws-account` §9; `cloud-deploy-network` surprises (M5 list); `monitoring` §15.

**Timing.** The E12 *brief* is written first, tonight, as the study sheet ("Start here" above is its seed). The video
comes last in production.

---

## Coverage matrix

● = the topic's home (taught in depth, a chapter or more) · ○ = applied or revisited · blank = absent. Every row has
at least one ●.

| Topic Conny named | E0 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | E9 | E10 | E11 | E12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AWS setup and all services we use | ○ | | ○ | ○ | ○ | ● | ○ | ● | ● | ● | ● | ○ | ○ |
| Microservices (what we have, how used) | ○ | ○ | ● | ● | ○ | | ● | | ● | | | ○ | ○ |
| Docker (Dockerfiles, images, layers, Compose) | | ○ | ○ | ○ | | ○ | ● | ○ | ● | | | ● | ○ |
| Containers | ○ | ○ | ○ | ○ | ○ | ○ | ● | ○ | ● | ○ | | ○ | ○ |
| Virtualization (process → container → VM → Fargate) | | | | | | | ● | | ● | | | ○ | |
| Kubernetes (and why not) | ○ | | | | | ○ | | | ● | | | | ○ |
| ECS | ○ | | | | | ○ | | | ● | ● | ○ | | ○ |
| ECR | | | | | | ○ | ○ | ○ | ● | | ○ | ○ | |
| Fargate | ○ | | | | | ○ | ○ | | ● | ○ | ○ | | |
| Networking (ports, 127.0.0.1/0.0.0.0, DNS, WebSocket, VPC, origins) | | ● | | ● | ○ | | ● | | ○ | ● | | ○ | |
| HTTPS requests (and HTTP, status codes, API key) | | ● | | ○ | ● | | | | ○ | ● | ○ | ○ | ○ |
| CI/CD | ○ | | ○ | | | | ○ | | ○ | | | ● | ● |
| Unit testing (and integration / system) | | | ○ | ○ | ○ | | ○ | ○ | | ○ | | ● | ● |
| Codebase inventory (what each part is for) | ○ | | ● | ● | ● | | ● | ○ | | | | ○ | |
| When / why / how the code appeared | ● | | ● | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ |
| Voice ↔ frontend ↔ backend communication | ○ | ● | | ● | ● | | | | | | | ○ | ○ |
| Stages of the voice app | | | | ● | ● | | | | | | | ○ | ○ |
| Milestone 4 understanding | ● | | ○ | ○ | ○ | | ● | | | | | ● | ● |
| Cost monitoring | ○ | | | ○ | ○ | ○ | | ○ | ○ | ○ | ● | | |
| *(extra)* Which milestone is which | ● | ○ | ● | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ○ | ● |
| *(extra)* IAM, roles and secrets | | | | | | ● | ○ | ○ | ○ | ● | ○ | | |
| *(extra)* The data pipeline as containers | ○ | | ○ | | | | ● | | | | | ○ | |

**Every AWS service, and its home episode:** IAM Identity Center, IAM, STS, Service Quotas, Access Analyzer, Budgets
→ E5 (Budgets again in E10). S3, S3 Vectors, the Bedrock KB, Titan → E5 atlas, E4 (the search), E6 (the pipeline
writing them). Nova 2.5 Sonic → E3; the evaluation models and the allowed-but-unused ones → E5. SageMaker training,
Pipelines, Experiments and Model Registry (not used) → E7. ECR, ECS Express, Fargate, Auto Scaling → E8. ALB, VPC,
security groups, public IPv4, the managed certificate, Secrets Manager → E9. CloudWatch Logs, EMF metrics, dashboard,
alarms, SNS → E10. EventBridge Scheduler (a role, no schedule) → E5 and E6. Never used (EKS/Kubernetes, Lambda, App
Runner, CloudFormation, Step Functions) → E5 shelf and E8.

## Season 1 and season 2

| Season 1 | State | Decision |
| --- | --- | --- |
| **E0** Decoding the start-up commands | published | **Keep, annotate.** S04 (env vars), S05 (SSO), S06 (region), S07 (the `~/.aws` mount) and S09's metaphors are still true and are reused in S2 E1/E5/E6 with a "still true" badge. S02, S03, S08, S10, S11, S12 are stale (two terminals, `services/`, staging KB by hand, `0.0.0.0`, `feedback`, `uv run … nova_sonic`, no browser): add a pinned comment / description note pointing to S2 E0 and E6, do not re-render. Its visible staging-KB-id prefix is not repeated; S2 uses `<KB_ID>` with no prefix. |
| **E1** The big picture (draft) | unrendered | **Superseded** by S2 E0 + E2. S01–S03 (the family gap, Milestone 1 targets, "two halves") reused as cold opens; S04–S05 (seven containers, make vs just, branch map) are history only; S06 ("SOW: GCP vs built: AWS") becomes a beat in S2 E8. |
| **E2** Building the library | published | **Keep** as the RAG background Conny already knows; linked from S2 E2, E4, E6, not redone. Its numbers (20 sources, 232 vectors, chunker v4) get a then-vs-now strip in S2 E6; the current vector count waits for capture A13. |
| **E3** Finding the right passage (plan) | plan | **Retired.** Cosine/top-k theory is known; the code facts (filters, latest-year policy, API contract, modes) are taught in S2 E4. |
| **E4** The voice loop (draft) | unrendered | **Superseded** by S2 E3 (+ E4). Its S01–S04 and S06 skeleton is reused, re-read at `milestone4` (laptop mic → browser over the bridge; `nova_sonic` → `careonex_voice`; Nova 2 → 2.5; `feedback` → `baseline`). |
| **E5** Keeping it honest (plan) | plan | **Folded into S2 E4** (grounding, guidance note, the intake gate) and S2 E11 (`--expect-tool` smoke). |
| **E6** Measuring search | published | **Keep.** Background for S2 E2 (experiment code), E4 (RRF, modes) and E7 (the reranker is the "fourth dial" it hinted at). Its privacy finding is the precedent for this season's rules. |
| **E7** Where we are and what next (plan) | plan | **Superseded** by S2 E12. |

`videos/careonex-series/README.md` is itself stale and should be updated in the same PR that adds this plan.

## Production

**Measurement hygiene (the read-only checkout).** MEASURED runs must leave no file in the milestone4 checkout. Any
command that imports repo code runs with `python3 -B` (or `PYTHONDONTWRITEBYTECODE=1`) and, where it runs a project's
venv, from a scratch copy, as the E1, E3 and E4 checks already do. One earlier run broke this: `git status
--porcelain --ignored` shows `!! src/retrieve/careonex_retrieve/__pycache__/` (7 `.pyc` files, cpython-313, written
2026-12-01 00:21–00:31 UTC, after `b75a300`). Whoever owns that checkout should delete the folder; it is ignored by
git and changes no count in any brief, but the checkout is no longer pristine until then.

```
videos/careonex-series/            SERIES.md (season 1), SEASON2.md (this plan), careonex_kit.py, glossary
videos/careonex-s2-e0-map/  …      one video project per episode (BRIEF.md, video.yaml, script.md, scenes/, i18n/zh/, exercises.md)
```

Build one episode (narrated, music, bilingual subtitles burned in; `video.yaml` sets all three, `parts:` sets the
two parts):

```bash
python -m explainer.build videos/careonex-s2-e6-one-line-of-code    # → output/careonex-s2-e6-one-line-of-code.zh-en.mp4
```

**Order of work.**
1. Tonight: the E12 brief as a study sheet (the "Start here" section, extended).
2. One toolkit PR to `careonex_kit.py` before any scene: the new colours and helpers (route arrow, door, cost meter,
   hat, badge, padlock, dashed account boundary, FAKE and "deleted" stamps, milestone stamp, calendar ribbon) and the
   shared set pieces V-A `RequestTrace`, V-E `FencedBuilding`, V-G `LayerStack`, V-J `CostMeters`. Every later
   episode reuses at least two.
3. Briefs, then scripts, in the production order above. Each brief carries a source-conflict table seeded from the
   season errata below and a `live:` block for facts that may change before the final render (do the dashboard and
   alarms still exist; ECR contents; CI on the final hash; the M5 recreate).

**`CostMeters` build order (one rule for every brief).** E5 shows the meters only as small icons on the service
atlas; **E7 builds the stopwatch** (the 319 s training job); **E8 builds the taxi meter** (the ECS service), with the
coin slot and piggy bank drawn dim and a "see E10" chip; **E10 completes the panel**: it builds the coin slot and the
piggy bank, and calls back the stopwatch (E7) and the taxi meter (E8) without rebuilding them. (E0's small taxi meter
on the map is a thumbnail, not the set piece.)

**Shared set pieces.** V-A `RequestTrace` (E1 → E3, E4, E6, E8, E9, E12) · V-B `AudioConveyor` (E3) · V-C
`EventBrackets` (E3, E4) · V-D `TenInFiveOut` (E4, E7) · V-E `FencedBuilding` (E5 → E7, E8, E9, E10) · V-F
`ApartmentBuilding` (E6 → E8) · V-G `LayerStack` (E6 → E8) · V-H `ImageConveyor` (E8, from E7's handoff) · V-I
`ThreeHats` (E9, E10) · V-J `CostMeters` (E5, E7, E8, E10; order below) · V-K `EMFFunnel` (E10) · V-L `JobDAG` (E11) · V-M
`RealityBands` (E11, E12) · V-N `TrainingTimeline` (E7) · V-O treemap (E0, E2) · V-P layer cake + calendar ribbon (E0
→ every title card, E12) · V-Q 19-stage journey strip (E4, E12) · V-R three conversations (E1, E3) · V-S service atlas
(E5) · V-T Kubernetes ↔ ECS Rosetta stone (E8).

### Captures that need Conny's AWS login (local tasks)

All read-only, run by Conny on her own laptop with `--profile careonex-team`. Nobody else (and no agent) calls AWS for
this season. Raw output goes to `references-private/` (git-ignored); only redacted copies are committed, tagged
CAPTURED LIVE with the date. Every capture is optional: each episode works without it, using `illustration` panels and
TEAM NOTES figures.

| Task | Episode | What to run (read-only) | Cost | Redact before commit |
| --- | --- | --- | --- | --- |
| A1 | E5 | `aws sts get-caller-identity --query Arn` | free | the 12-digit account id; any e-mail-shaped session name |
| A2 | E5, E10 | `aws budgets describe-budget` for the two `AC215-*` budgets | free | account id |
| A3 | E5 | `aws budgets describe-budgets` (records the expected AccessDenied as a fact) | free | account id |
| A4 | E7 | `aws sagemaker describe-training-job --training-job-name ac215-rr-marco1-20261112-000941 --query '{…safe fields…}'` — **always with `--query`** (older jobs hold a key in their environment) | free | role ARN, bucket names, image URI |
| A5 | E7 | `aws sagemaker list-pipeline-executions --pipeline-name ac215-reranker-pipeline` | free | ARNs |
| A6 | E8 | `aws ecr describe-images --repository-name ac215-retrieve --query 'imageDetails[].[imageTags[0],imageSizeInBytes,imagePushedAt]'` (settles 547 MB vs 2.1 GB, and what still bills) | free | registry URI |
| A7 | E8 | `aws ecs list-services --cluster default` (expect none); `aws ecs list-task-definitions --family-prefix ac215`; `describe-task-definition --query` with fields only | free | ARNs, image URI |
| A8 | E4 | `just up`, one `curl … /retrieve` with the MLTSS body piped through `jq 'del(.knowledge_base_id)'`; the two Bedrock calls are shown by the integration test (`test_bridge_to_retrieve.py:88-91`), not by `docker compose logs retrieve`, which prints `searches=1` | fractions of a cent | `knowledge_base_id`, bucket names |
| A9 | E3, E4 | `just smoke --expect-tool lookup_program_info`, then `jq '.transcripts, .tool_calls' data/voice-smoke.json`; optionally one real browser call with `docker compose logs web` | a few cents | nothing personal should appear; check anyway |
| A10 | E9 | `aws logs filter-log-events` on the retained retrieve log group for `"reranker loaded"` | free | log-group ARN, task ids |
| A11 | E10 | `aws cloudwatch list-dashboards --dashboard-name-prefix AC215`; `describe-alarms --alarm-name-prefix ac215-`; `describe-alarm-history --alarm-name ac215-retrieve-5xx`; `aws logs describe-log-groups` — what survived the teardown | free | ARNs; **never** `sns list-subscriptions-by-topic` (e-mails) |
| A12 | E10 | `aws cloudwatch get-metric-widget-image` for 30 days of rerank p95 (an `illustration` alternative to a console screenshot) | free | none expected |
| A13 | E6 | `aws bedrock-agent list-ingestion-jobs … --query '[].[startedAt,status,statistics]'` (today's chunk count, replacing season 1's "232") | free | KB and data-source ids |
| A14 | E10 | **Ask Nadir first:** a Cost Explorer view of 11-11 → 11-26, or permission to read `AWS/Billing` metrics (they include production spend) | free | production figures |

**Never run, even read-only-looking:** `get-secret-value`, `set-alarm-state`, `put-dashboard`, `delete-*`,
`describe-training-job` without `--query`, and anything under `careonex-*`.

**Captures that need no AWS (local or GitHub).** L1 `just demo` + `curl -v localhost:8080/health` and DevTools on
`/api/ask` (E1) · L2 DevTools → WS → Messages for one `just demo` call — the single most valuable capture of the
season (E3) · L3 `just demo` + `curl … /retrieve` (E4) · L4 `docker compose config --services` per profile, `ps`
healthy, PID/uid inside retrieve, a timed rebuild (E6) · L5 `just test-system` against `just demo` (E11) · L6 a timed
clean-clone `just demo` (E12) · L7 the foreign-origin handshake `curl` with `Origin: https://evil.example` (**done
offline**: 403, MEASURED in E1/E3, `checks/ws_mock_call.py`; optional re-run inside `just demo`) · G1 `gh api` check-runs on the final hash and branch protection (E11, E12; also useful for the M4
hand-in) · G2 `gh api …/pulls/3 --jq .user.login` (settles "Claude" authorship; E2).

### Season errata and source conflicts (seed every brief's conflict table)

- **C1 · The SageMaker cap has two fences** (MEASURED by grep at `b75a300`). The account policy denies runs over
  14,400 s and allows 7 instance types (`docs/milestone3/iam/as-built/ac215-permission-set.json:204-226`; also
  `TEAM_SETUP.md:285, 702`). Our launcher caps at 7,200 s and 2 types (`src/reranker/careonex_reranker/launch.py:60`,
  `POLICY_MAX_RUNTIME_S = 7200`). `src/reranker/README.md:217`, `SAGEMAKER_SETUP.md` and `.env.example:83` wrongly call
  7,200 s the IAM cap. One digest said nothing in the repo mentions 4 hours; that is wrong. Taught in E5 (preview) and
  E7.
- **C2 · Test counts.** 653 unit tests collected vs 654 reported in CI (reranker 131 vs 132); "8 slow training tests
  skipped" is 7 SDK skips + 1 module skip. Always say both numbers.
- **C3 · One or two Bedrock calls per lookup.** Two whenever a program is named (the parallel curated search);
  `API.md` and a voice comment say one.
- **C4 · The ECS cost, five ways.** Use the runbook's $5.6–6.1/day at 4 vCPU (TEAM NOTES) and ≈ $79–92 total
  (MEASURED arithmetic, INFERRED teardown hour; E8 `checks/e8_facts.sh`); show $50/month only as the contradiction.
- **C5 · "Reranker on" in `design.md` §6.1.** `just up` runs with rerank `none`; the reranker ran only in the M3
  deployment and with `just serve-cross-encoder`.
- **C6 · `depends_on` vs `--no-deps`.** `design.md:297` credits `depends_on`; `just run` bypasses it.
- **C7 · How many containers.** README "eight containers"; Compose has nine services from eight images; two run by
  default; one ever ran on AWS.
- **C8 · "Nova 2 Sonic"** in several docstrings and a compose comment; the default is `amazon.nova-2-5-sonic`.
- **C9 · Frames "held" vs dropped** past 500 KB (design doc vs code); **1008 vs 403** for a foreign origin:
  1008 in code and `design.md`; the client sees HTTP 403 at the handshake (MEASURED, E1/E3).
- **C10 · Stale deploy docs.** The deploy README "Deployed"; the runbook's `SECRET_ARN` used before it is defined;
  `docker-compose.cloud.yml` defaulting to the deleted host; README:461 pointing teammates at Cost Explorer.

### Never on screen (privacy hazards inside the team repo)

The deployed hostname, committed in `docker-compose.cloud.yml:9,13`, `src/retrieve/API.md:14`,
`deploy/retrieve/README.md:12,16` and `README.md` (around lines 335 and 344) · `docs/milestone3/screenshots/deployed-service-curl.png`
unless redacted · the KB id in `docs/milestone2/sample-run/retrieve-output.json:3` · `knowledge_base_id` in every real
`/retrieve` response · `docs/milestone3/training-run.md:24` (a W&B URL with a personal account name) · bucket names
(always `ac215-program-kb-<TEAM_ACCOUNT_ID>`) · ECR URIs (always `<TEAM_ACCOUNT_ID>.dkr.ecr…`) · `describe-training-job`
output without `--query` · SSO session names that look like e-mail addresses · SNS subscriptions · production resource
names from list/describe output · the Express-generated suffixes of live resource names (the log group is always
`/aws/ecs/default/ac215-retrieve-<suffix>`; the real suffix is in `README.md:361-362` and `deploy/retrieve/README.md:18`)
· task ids and load-balancer / target-group ids · the SSO portal URL · any console screenshot (draw an `illustration`) · the CareOneX
logo, until the team agrees.
· GitHub handles, including the repo owner's: always `<owner>/AC215_CareOneX` in commands, clone URLs and captions · git
author strings that are handles or full names (every `%an` capture is mapped to the five first names: Nadir, Helen,
Marco, Conny/Junyi, Caroline, plus "Claude") · surnames in any form.

### Decisions for Conny (asked once, together, in the E0 brief)

1. Approve this 13-episode season (≈ 6 h 28 min), or start with the M4 fast track.
2. The colour additions (PINK routes, GOLD money, GREY laptop, dashed account boundary) and narration speed 0.9.
3. The CAPTURED LIVE tag, and which of A1–A14 she is willing to run (all free except A8/A9, which cost cents).
4. Whether to ask Nadir for the Cost Explorer view (A14).
5. How to phrase authorship on camera ("you shipped this" / "the runbook written under your objective").
6. Annotate season 1's stale scenes (recommended) or re-render; logo yes or no.

## Scorecard: the three proposals, and what this plan took from each

Scores 1–10 on: (a) covers every topic Conny named · (b) intuitive for her (knows RAG, murky on infra and app) ·
(c) uses our project as the toy example throughout · (d) insight per minute · (e) clear answer to "what is M4 and what
are we submitting" · (f) feasible in the house style (Manim, narrated, bilingual, real captures).

| Proposal | (a) | (b) | (c) | (d) | (e) | (f) | Total | One-line verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Follow the request** (10 eps, ~5 h) | 9 | 9 | 10 | 9 | 8 | 8 | **53** | Best backbone: every concept arrives when a real thing needs it; densest per minute. Thin on a networking primer and on the codebase map; E5 (36 min) overloaded; no one-page M4 sheet in the file itself. |
| **Concept ladder** (16 eps, ~7 h 49 min) | 10 | 6 | 8 | 6 | 10 | 5 | **45** | Most complete and the best M4 crash sheet, but she would wait twelve episodes for request (2); several thin or repeated rungs (registries alone, networking twice); heaviest to produce. |
| **How it grew** (13 eps, ~6 h 15 min) | 9 | 8 | 10 | 8 | 8 | 7 | **50** | Best at "when, why and how did it show up", the best conflict list and per-episode capture slots; but strict date order puts HTTPS after the app and spreads M4 over three episodes. |

**The structure taken: follow the request**, re-ordered into three arcs that mirror her two requests and Milestone 4,
with E5 (deploy) split in two at its seam (now E8 and E9) and training moved before deployment, because the model has
to exist before it can be baked into the image.

**Grafted from the concept ladder:** the networking primer as its own short episode (E1, "three addresses, one
request"); the dedicated codebase-map episode (E2); the "what microservices do we have?" inventory chapter (E6 ch.7);
the service atlas sorted into used / free / allowed-but-unused / never-used (E5 ch.7); the page state machine (E3);
the 19-stage journey strip as the season's capstone diagram (E4, E12); the one-page M4 crash sheet with deliverables
table and ten TF questions ("Start here"); the M4 fast track; the "worst case per g4dn job" arithmetic ponder (E7).

**Grafted from how it grew:** the calendar ribbon and the "born on" beat in every episode (so request (2)'s "when, why,
how" is answered everywhere, not once); E0's "one request, three milestones" envelopes; "M4 is packaging, proof and
explanation of M2 + M3, not a third kind of technology"; the stand-alone HTTPS/three-hats/secret episode (E9); the
"one command for a stranger" material as E6 Part 2 stamped M4; the season errata C1–C10 (including its correction of
a digest on the 4-hour cap); the per-episode capture slots, turned into the A/L/G task list; the privacy hazard list
by file.

**Grafted from follow the request itself:** the journeys and journey tracker, the 14 set pieces, the then-vs-now and
errata devices, the gentle authorship framing, the hypothesis answer with "where your two episodes went", and the
recommendation to write the M4 brief tonight as a study sheet.
