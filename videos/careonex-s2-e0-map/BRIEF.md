# Brief · CareOneX S2 E0: Which milestone is which? The map of CareOneX

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season
plan, its "Fixed visual language" and "Production" sections), `docs/AC215_SERIES.md` (the long-form skeleton),
`docs/STYLE_GUIDE.md`, `AGENTS.md` (the six content gates). Facts: the season digests `history` (§1–5, §7 hooks 3
and 9), `app-retrieve-pipeline` (§8, the inventory), `aws-account` (§1, §8.4–8.5, §9) and `video-conventions` (§c.1),
**each re-checked for this brief against the CareOneX repo, branch `milestone4` @ `b75a300`** (2026-11-28, "Merge
pull request #26"). Paths below without a prefix are in that repo; `explainer_videos/…` paths are in the video repo.

Slug (when it moves into the video repo): `videos/careonex-s2-e0-map/`. One part. Narration ≈ 2,500 words.

**Where the season plan, the digests and the code disagree, the code (and anything MEASURED today) wins.** Checked on
2026-11-30 for this brief:

| Topic | Season plan / digests | What the code and docs say (use this) |
| --- | --- | --- |
| The October envelope (hook, S02) | "the same `/retrieve` body … on a laptop in October (3 passages, 1,193 ms)" | **Not the same question and not over HTTP.** The M2 sample run asked *"What is the income limit for the JACC program?"*, `--program JACC --top-k 3`, through the CLI `careonex-retrieve query`, recorded 2026-10-21 01:50 UTC (21:50 ET on 10-20, the evening Milestone 2 was handed in) at `57ec684` (`docs/milestone2/sample-run/README.md:3-4, 13`). Its JSON has the same envelope shape and `latency_ms: 1193`, 3 passages, a `program` filter, and **no `rerank_*` fields at all** (MEASURED: keys of `retrieve-output.json`, KB id not printed). So S02 says "the same *kind* of question, the same *envelope*", shows the JACC question honestly, and turns the missing fields into the point: the envelope changed. It did not only grow: three October keys (`planning_latency_ms`, `parent_fetch_latency_ms`, `expansion_status`) are gone from today's mock answer (MEASURED key lists). |
| The M4 envelope (S02) | "from 14 bundled passages with no AWS on 11-23" | Confirmed and sharpened, MEASURED today: `mock.search("What is the income limit for MLTSS in New Jersey?", 5)` (the function `app.py:140-141` calls in mock mode) returns `knowledge_base_id: "mock"`, `rerank_mode: "none"`, `rerank_status: "not_requested"`, `latency_ms: 0`, five passages, all from the curated summary, top = the MLTSS section with "$2,982 per month for a single applicant" (score 0.733). Mock mode was born in `cabdaab`, 2026-11-23 (Conny). |
| "`git clone && just demo` … in about 15 seconds" (hook) | season plan, "Milestone 4 in plain words" | **No source in the repo.** The only "about 15 s" is the unit-test time (`docs/testing.md:43`). The first `just demo` on a clean clone also builds two images, which takes longer. Say "in under a minute once the images are built" only after capture **L6** times it; until then the narration says "a few minutes the first time, seconds after that" tagged INFERRED. |
| "`just ui-cloud` … fails to connect" | season plan hook | Two failure layers. Without the key in the shell, Compose refuses before starting: `${CAREONEX_RETRIEVE_API_KEY:?export CAREONEX_RETRIEVE_API_KEY first …}` (`docker-compose.cloud.yml:10,14`). With a key, `web` starts and every lookup goes to an address that no longer answers: the README's own words are "from then on they fail to connect" (`README.md:186-188`). The hook shows the first (free, capture **L-H1**) and quotes the second. We never fetch the key for this video (`get-secret-value` is on the season's never-run list). |
| "The voice agent never ran on AWS; only retrieve did, from 11-11 to 11-26" | season plan outcome 2 | True for **serving**: `deploy/` holds only `retrieve/` and `monitoring/` (MEASURED `ls deploy`), and the voice agent lives inside `web` (`README.md:126-127`). But **our training code also ran on AWS**, for minutes: SageMaker job `ac215-rr-marco1-20261112-000941`, 319 billable seconds, ≈ $0.07 (`docs/milestone3/training-run.md:13-17`), plus three SageMaker Pipelines executions on 11-11, the longest 11.5 min, one a 2 min 40 s cached rerun (`docs/milestone3/pipeline.md:255-262`, TEAM NOTES). S05 says "the only *service* we ever ran on AWS was retrieve; our training code visited a handful of times, for minutes each". |
| The 09-29 model | "09-29 Nova only" | It was **Nova 2 Sonic** on 09-29 (`TEAM_SETUP.md:7`); Nova 2.5 Sonic became the default on 10-20 (TEAM NOTES date, `src/voice/careonex_voice/providers/nova_sonic/config.py:6-8`; the commit `a86e1ec` was authored the evening of 10-19 Boston time, 10-20 UTC, MEASURED `git log -1`). The cake's base layer says "Nova 2 Sonic", the M2 layer adds "→ 2.5". |
| "No infrastructure-as-code" | season plan outcome 5 | True for **our** project (MEASURED: no Terraform, Pulumi, CDK app or CloudFormation template in the repo; deploy is AWS CLI + `deploy/retrieve/express-service.json`). The word CloudFormation does appear, but only as *production's* stacks that the `AC215` policy must not touch (`docs/milestone3/iam/as-built/README.md:20`). Say "we wrote none"; never name production stacks on screen. |
| ECS cost | four different numbers in the docs (season errata C4) | Use the runbook: 4 vCPU / 8 GB ≈ $5.6–6.1 per day, ≈ $170–185 per 30 days (`deploy/retrieve/README.md:59-73`). "≈ $6/day" on screen. Total for 11-11 → 11-26 ≈ $79–92 (say "about $80–90"), MEASURED arithmetic on INFERRED hours: 14.0–15.0 days (11-11 23:04 UTC → an unrecorded hour on 11-26) × $5.64–6.12/day, as in SEASON2 C4, E8 and E10 (E8 `checks/e8_facts.sh`); the first ≈ 19 min at 2 vCPU (`deploy/retrieve/README.md:16`) change nothing visible. What would settle it: Cost Explorer for ECS, ELB and VPC, 11-11 → 11-26. The $50/month figure is not shown in E0 (it is E10's contradiction). |
| Line counts | `app-retrieve-pipeline` §8 | Re-MEASURED today with the same rule: 21,154 code lines, 12,331 test lines (the 12,331 already includes the 578 lines of `tests/`, integration + system); every folder matches. New detail: 982 of the "code" lines are one saved HTML page in `docs/` and 26 are root config (`eslint.config.mjs`). The treemap shows both honestly, in GREY. |
| Kubernetes | "no match" | Re-MEASURED with `git grep -I -i -c -E 'kubernetes|kubectl|\beks\b|\bhelm\b'`: **zero hits** (no output, exit status 1). Only a binary-inclusive search (no `-I`, no `\b`) matches, and then only by chance letters inside binary files (PNG screenshots, a `.pptx`) and long generated text (e.g. `evaluation/chunk_abc_prior_graded.json`). Zero real mentions. |
| Milestone due dates | `history` §1 | M3 "due Wednesday 2026-11-12" (`docs/milestone3/team-tasks/README.md:3`); M4 "due Tuesday 2026-12-01, 10:00 PM ET" (`docs/milestone4/team-tasks/README.md:3`). M2's due date is not written in the repo: the `milestone2` branch tip is `f2b9f1e`, 2026-10-20 (MEASURED). The ribbon marks M2 as "tip 10-20", not "due". |

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and RAG. What she already has:
- RAG, deeply: chunking, embeddings, the Bedrock Knowledge Base, top-k (season 1 E2 and E6; AC215 L5).
- The AC215 lectures L1–L23, which she produced as videos: VMs (L1), Dockerfiles and images (L2), Compose and ports
  (L4), CI (L9, L21), serverless (L14), Kubernetes (L22). The generic theory is **linked, never re-taught**.
- Her own commits (authored by Conny's account): the provider registry (10-18), the reranker inside retrieve
  (11-11), the M3 plan, and most of M4 (profiles `3fa3d40`, `127.0.0.1` + health `49d9253`, mock mode `cabdaab`, CI
  `efe1057`, the design doc, PRs #15–#24). She did **not** run the M3 cloud deploy herself.

What is murky for her (her words: "the infrastructure, the aws cloud stuff built and the frontend backend is still
murky"): which pieces exist, where each runs, which milestone made each, and what Milestone 4 hands in. Her own
hypothesis: "episode 1 (cloud) is Milestone 3, episode 2 (how the app runs) is Milestone 2, but I am not sure".

**The belief to break, gently:** "the app" is one thing that lives "in the cloud". It is not. It is two containers
on a laptop that *call* rented AWS models, checked by a robot on GitHub's machines; the one piece that ever lived in
AWS was switched off four days before this episode was written. And much of the M4 layer was shipped under her own
name: for **M4 layer-4 commits that git attributes to her by name, and only those**, the framing is **"you shipped
this; here is the map of it"**, with the `git log --format='%h %an %s'` line on screen as evidence. For M3 the
wording is "planned under your objective; the deploy runbook was written in agent sessions (INFERRED, G2 settles
it)": she never ran the AWS transition herself.

**This episode is a map, not a lesson.** It teaches no mechanism in depth. Its job is that every later episode lands
on a spot she can already point to. Each scene ends with a GREY "see E*n*" chip.

After E0 Conny can:
1. Name the **four layers** of CareOneX and their dates: the AWS account (09-29 →); the library, the voice agent and
   the page (October, Milestone 2); cloud training and cloud compute (11-04 → 11-12, Milestone 3); packaging, CI,
   tests and the design document (11-19 → 11-28, Milestone 4).
2. Say **where code runs in M4**, and what our "microservices" are: on the laptop (two long-running containers,
   `retrieve` and `web`, the browser page as the frontend and `web` + `retrieve` as the backend, joined by `/ws/voice`
   and `POST /retrieve`; plus six one-shot pipeline jobs run by hand); on AWS, only *Amazon's* code
   that we call (Bedrock: Nova 2.5 Sonic, the Knowledge Base on S3 Vectors with Titan embeddings; S3; STS); on
   GitHub's runners (CI, with no AWS credentials). The voice agent was never deployed to AWS; the only service we
   ever ran there was `retrieve`, 11-11 → 11-26 (training code visited for minutes at a time).
3. Read the **code treemap** at a glance: 21,154 lines of code and 12,331 lines of tests; about one line in four is
   on the live-call path (INFERRED, ≈ 28 %, an upper bound).
4. Give the **graded answer to her own hypothesis**: mostly right, four corrections.
5. Say plainly that the project has **no Kubernetes, no infrastructure-as-code and no CD**, and what stood in for
   each (ECS Express in M3; AWS CLI + one JSON file; CI only, deploy-on-merge is M5).
6. Read the five **evidence tags** (a 10 s legend card in S01), including the new CAPTURED LIVE, and say why `<SERVICE_URL>`, `<KB_ID>` and
   `<TEAM_ACCOUNT_ID>` appear instead of real values.
7. Pick the **right episode or track** for any question she has (route map: arcs A, B, C; the M4 fast track).
8. Name the **five things Milestone 4 hands in** (design doc, frontend + one command, CI, tests ≥ 50 % coverage, test
   docs), the folder for each, and the one team extra still open (the 60–90 s voice recording; the course asks only for
   "a screenshot or demo", which the 9 committed screenshots meet, `docs/milestone4/team-tasks/README.md:23`).

## The hook

**A broken thing, then a puzzle (S01–S02).**

1. The team README still tells a teaching fellow how to call the cloud API: a base URL (on screen: `<SERVICE_URL>`)
   and "The service stays up until Milestone 3 is graded" (`README.md:335, 351`). Run `just ui-cloud`, the recipe
   that points the page at that service, and it stops before it starts (no key), and even with a key it would talk
   to an address where nobody answers any more (`README.md:186-188`).
2. Yet `git clone` then `just demo`, on a laptop that has never seen AWS, gives two healthy containers and a working
   voice page with a badge "Mock mode · no AWS" (`src/web/index.html:23`).
3. Then the puzzle: the same kind of question has been answered three times by three different "apps". On the
   evening of 10-20 a laptop CLI answered a JACC question with 3 passages in 1,193 ms and no reranking at all. On 11-11 an HTTPS address
   answered *"What is the income limit for MLTSS in New Jersey?"* with `rerank_status: "used"` and 545 ms of
   reranking. Today, `just demo` answers the same MLTSS question from 14 passages in a JSON file, with
   `knowledge_base_id: "mock"`.

**The question left on screen:** *"So what, exactly, is 'the app', and where does it run?"*

## Prerequisites and links

- **Earlier episodes (season 1, keep as background):** E0 "Decoding the start-up commands" (its S04–S07 still true;
  S02, S03, S08, S10, S11, S12 stale, flagged in this video's description, not re-rendered); E2 "Building the library" (the RAG
  mechanics she knows); E6 "Measuring search". Season 1 E1 draft S01–S03 (the family gap, "two halves") are reused,
  rewritten, as S03's cold open.
- **Course versions (GREY tag, top right, only while the idea is on screen):**
  - "Course version: AC215 L1, 03:34–05:57 (Renting a computer: the VM)" in S01 ("the cloud is someone's rented
    computer") and in the cake's M3 layer.
  - "Course version: AC215 L2, 01:22–03:16 (Image, layer, container, registry)" in S05 (one sentence: "a container
    is a sealed lunch box of a program; E6 opens it").
  - "Course version: AC215 L14, 01:17–02:42 (One app, four ways to deploy it)" in S04's M3 layer.
  - "Course version: AC215 L21, 03:24–05:21 (The CI loop and the workflow file)" in S05's runner box.
  - "Course version: AC215 L22, 01:29–03:05 (From one box to a fleet)" on S08's "no Kubernetes" card.
- **Later episodes:** all of them; S09 is the route map. Most-used "see E*n*" chips: E1 (ports and requests), E2 (the
  21,154 lines in depth), E3/E4 (one spoken question), E5 (the account), E6 (containers, `just demo`), E8 (ECS,
  Fargate, the Kubernetes we didn't use), E11 (CI), E12 (Milestone 4).

## Length and parts

**One part**, ~19 minutes. Narration ≈ **2,500 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm) ≈ 14.4 narration
minutes; × 1.3 for diagrams, the three JSON envelopes, the treemap build and five ponder timers ≈ 19 minutes final.
Word budgets per scene are targets (± 15 %). No part seam: E0 is the season's single-part episode. If the script runs
past ~2,900 words, trim S06's hover-cards first, then S03; never trim S05's inner arrows, S08 (her hypothesis and the
M4 deliverables) or the ponders.

## Colours (series table, applied)

The season table (`SEASON2.md` "Fixed visual language") applied to this episode's objects:

| Meaning in E0 | Colour / shape |
| --- | --- |
| Our containers `retrieve`, `web`, `voice-smoke`, the six pipeline steps | BLUE rounded box, tag CONTAINER |
| The voice agent inside `web`; the reranker inside `retrieve` | lighter BLUE box *nested* in the container, tag LIBRARY |
| The S3 bucket, `mock_corpus.json` (14 passages), the treemap's offline folders' data | GREEN folded-corner box |
| Bedrock (Nova 2.5 Sonic, Knowledge Base, Titan), S3 Vectors, SageMaker, ECR, ECS Express, CloudWatch, Secrets Manager, STS | ORANGE box tagged AWS |
| The one ECS task (M3 only) | BLUE inside a dashed ORANGE outline, tag FARGATE TASK, RED stamp "deleted 11-26" |
| The AWS account | ORANGE dashed building; a glass wall inside it: left `ac215-*` (ours), right `careonex-*` (production, greyed, unlabelled beyond the word "production") |
| The laptop | GREY `laptop()` frame |
| A GitHub runner | WHITE outline box tagged GITHUB RUNNER, drawn then thrown away |
| URLs, ports, hostnames (`localhost:8765`, `<SERVICE_URL>`) and request arrows | PINK |
| The MLTSS question / the $2,982 token | YELLOW |
| Money (≈ $6/day, $0.07) | GOLD coin tag |
| Fakes (mock retrieve, fake voice provider) | the real thing's colour, dashed, tag FAKE |
| Stale facts, the dead link, deleted things | RED |
| INFERRED | PURPLE filled tag with a note |
| The calendar ribbon's person lanes (S04 only) | Nadir GOLD · Caroline PINK · Junyi `#9FB4FF` · Marco TEAL · Helen GREY · "Claude" WHITE dashed |
| Milestone badges M1 · M2 · M3 · M4 · M5 | WHITE outline chips with the date; the *current* milestone filled |
| The hypothesis table's grades | GREEN tick (right) / amber "half" (use the kit's YELLOW at 60 % opacity, labelled "partly") / RED cross |

Never TEAL for a container. No AWS console screenshots (drawn `illustration` panels only). No CareOneX logo (pending
the team's OK).

## Running example

- **The question:** *"What is the income limit for MLTSS in New Jersey?"*, the YELLOW token, and its answer "$2,982
  per month for a single applicant" (2026). Shown in S02 (all three envelopes), S05 (which boxes it touches today),
  S09 (riding the route map). The October capture asks about JACC instead (see the conflict table); the narration
  says so in one sentence.
- **The request body**, always the same characters on screen:
  `{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}`.
- **Placeholders, never real values:** `<SERVICE_URL>` for the deployed host, `<KB_ID>` for the Knowledge Base id,
  `<TEAM_ACCOUNT_ID>` inside any ARN, bucket name or image URI. In mock mode the real field value is the word
  `"mock"`, which is safe and shown as is.
- **The laptop:** prompt `conny@laptop:~/AC215_CareOneX$` (drawn, not a capture of her machine). The ribbon's cursor
  sits at **2026-11-30** ("today in the story").
- **The commit:** `b75a300` printed small in the title card and the end card; never read aloud.

## Visual set pieces (the 3Blue1Brown part)

Shared pieces come from the one toolkit PR to `careonex_kit.py` (season plan, "Production", step 2). E0 introduces
three of them (V-O, V-P, and the route map) and uses V-A's fixed layout once.

- **V-P · `LayerCake` on the `CalendarRibbon` — the season's spine (S04, S08, S10; every later title card).**
  A horizontal ribbon at the bottom, 09-29 → 12-01, ticks at each Monday, five event flags (09-29, 10-04 first
  commit, 10-19 "the day the repo got its shape", 11-11, 11-26 teardown), milestone bands M2 (→ tip 10-20), M3
  (11-04 → 11-12), M4 (11-19 → 12-01). Above it, a cake grows *left-to-right in time and bottom-to-top in layers*:
  each layer slides in from the date it began and is as wide as its active period.
  - Layer 1 (bottom, ORANGE outline, "The account"): Identity Center, `AC215` permission set, Nova 2 Sonic, Bedrock
    budget $30/month. Starts 09-29, runs to the right edge (still there).
  - Layer 2 ("The library and the app", BLUE + GREEN): S3, S3 Vectors, Knowledge Base, Titan (10-03/10-05); six
    pipeline containers, `retrieve`, the voice agent, the page `web` (10-04 → 10-19). Stamp M2.
  - Layer 3 ("Cloud training and compute", ORANGE + BLUE-in-dashed-ORANGE): SageMaker training and Pipelines,
    ECR, ECS Express on Fargate, load balancer and HTTPS, Secrets Manager, CloudWatch + SNS (11-04 → 11-12). Stamp M3.
    **At 11-26 only the ECS Express service, its Fargate task and the load balancer turn dashed and get the RED
    stamp "deleted 11-26". ECR, Secrets Manager and CloudWatch/SNS stay solid but greyed, with a small GOLD tag
    "still here, ≈ $1–2/month (INFERRED) → E10"; the training half stays solid (its model lives on as a file).**
  - **Every ORANGE box gets a 3–6-word "our use" subtitle as it slides in** (the same lines are in the glossary):
    Identity Center "our team's sign-in door"; `AC215` permission set "one rulebook for our logins"; Bedrock "Amazon's
    models, rented per call"; Nova 2(.5) Sonic "the voice that listens and speaks"; S3 "folders for our documents";
    Knowledge Base "search desk over the library"; S3 Vectors + Titan "the library's index"; SageMaker "rented GPU
    for training"; SageMaker Pipelines "the training recipe, step by step"; ECR "shelf for our images"; ECS Express on
    Fargate "rented computer that ran retrieve"; load balancer + HTTPS "receptionist with a padlocked address";
    Secrets Manager "locker for the API key"; CloudWatch + SNS "diary, alarm, e-mail"; STS "the who-am-I desk".
  - Layer 4 (top, BLUE + WHITE): Compose profiles, `just up` / `just demo`, mock mode, the finished page, `ci.yml`,
    three test levels, `design.md` (11-19 → 11-28). Stamp M4.
  - A ghost layer 5 (GREY dashed, above the cake, past 12-01): "M5: the whole app in the cloud, deploy-on-merge"
    (`docs/milestone4/design.md:767-772`).
  - **The permission staircase runs up the cake's left edge** like a ladder: five rungs, each a WHITE step with its
    date and the services it unlocked (09-29 Nova only · 10-03 + `ac215-*` S3, S3 Vectors, KB · 10-20 benchmark
    models by ARN (TEAM NOTES date, `TEAM_SETUP.md:28`) · 11-04 + SageMaker, ECR · 11-11 + ECS, logs, alarms, dashboards, secrets, SNS, schedules). A sixth
    rung, "4 × FullAccess (account-wide)", is drawn and then crossed out in RED ("declined: would reach production").
- **V-O · `CodeTreemap` (S06; reused and deepened in E2).** A rectangle of fixed size; each folder a tile with area ∝
  code lines; a thin hatched strip on each tile ∝ its test lines (drawn beside it, not inside, so areas stay true).
  Tiles in three colours by job: **live call** (BLUE, bright): `src/voice` 3,403, `src/web` 835, `src/retrieve`
  3,155 (with an inner split 55 / 27 / 18 % production / experiments / evaluation, dimming the last two);
  **build the library** (GREEN): `src/chunk` 1,414, `src/data` 776, `src/extract` 681, `src/validate` 472,
  `src/kb-sync` 330; **measure and improve** (GREY-BLUE): `evaluation/` 5,912, `src/reranker` 3,168. Plus two small
  GREY tiles: `docs/` 982 ("one saved web page") and root 26. Animation: all tiles fall into place → the live-call
  path lights as a YELLOW token traces `web → voice → retrieve` → a counter "≈ 6,000 of 21,154 ≈ 28 %" (exactly
  835 + 3,403 + 1,733 retrieve production = 5,971, the same number E2 uses) with a PURPLE INFERRED tag ("an upper
  bound: not every voice line runs, e.g. the OpenAI and ElevenLabs providers sleep; a coverage run of one call would
  settle it") → the test strips light up together: "12,331 lines of tests", of which the thin `tests/` strip
  (integration + system, 578) is part, not an addition.
- **`ThreePlaces` (S05; the season's V-A `RequestTrace` layout in its simplest form).** Fixed layout: GREY laptop
  left; dashed ORANGE account building right (glass wall inside); WHITE GitHub runner bottom centre. Inside the
  laptop: browser window, `web` (BLUE, with nested LIBRARY "voice agent"), `retrieve` (BLUE), two PINK doors on the
  laptop's edge labelled `127.0.0.1:8765` and `127.0.0.1:8080`. Inside the account, left of the glass: ORANGE boxes
  Nova 2.5 Sonic, Knowledge Base → S3 Vectors (Titan inside), S3 bucket, STS. **Two inner PINK arrows first**, in the
  season's line styles: browser ⇄ `web` as a held-open double line labelled `/ws/voice` ("WebSocket: audio up, audio
  and notes down"), and `web` (voice agent) → `retrieve` as a single out-and-back arrow labelled
  `POST /retrieve · http://retrieve:8080`. One caption: "frontend = the page in your browser (`index.html`,
  `app.js`); backend = `web`'s `server.py` plus the voice library, and `retrieve`." Then the PINK arrows *outward*
  from the laptop: `web → Nova` (thick double line, "a phone line"), `retrieve → KB`, `retrieve → S3` (thin),
  `laptop → STS` (from the `just up` sign-in check). A dimmed drawer at the bottom of the laptop: "pipeline profile:
  6 one-shot jobs, run by hand, write to S3 → KB ingestion", with thin GREEN arrows to S3 and the KB. Then three
  toggles, one per beat:
  1. **`just demo`**: every outward arrow fades; `retrieve` and `web` get dashed FAKE twins (14-passage JSON,
     scripted caller); the account building dims entirely. Badge "Mock mode · no AWS".
  2. **M3 flashback** (GREY sepia tint, ribbon cursor jumps to 11-15): a BLUE-in-dashed-ORANGE FARGATE TASK
     `retrieve` appears inside the account behind an ORANGE load balancer with a padlock and the PINK label
     `https://<SERVICE_URL>`; the laptop's `retrieve` dims and `web`'s arrow re-routes to the cloud URL. Then the
     RED stamp "deleted 11-26" and the task fades to a dashed outline; cursor jumps back to 11-30.
  3. **A push**: a git commit dot flies from the laptop to the runner; the runner box draws itself, runs six small
     job chips, each with a one-line caption from our project (lint "style rules, ruff + ESLint"; unit "one function,
     e.g. `build_filter`"; coverage "how much code the unit tests touched"; integration "real retrieve over HTTP, fake
     Bedrock"; build "all 8 images build"; system "a real browser clicks the mock page"), each a WHITE tick, and is
     then thrown away. A RED
     "no AWS credentials" bar along the runner's top edge; no arrow ever reaches the account.
- **`ThreeEnvelopes` (S02).** Three paper envelopes in a row on the ribbon at 10-20 (the ribbon is in ET), 11-11 and
  11-23, each opening to
  the JSON it carried (≤ 12 lines each, monospace, trimmed with `…`). Common fields (`query`, `top_k`, `latency_ms`,
  `passages`) align horizontally across the three; fields unique to one envelope glow. The M2 envelope's empty
  space where `rerank_*` would be is drawn as a faint dotted outline ("not born yet"), and its October-only keys
  (`planning_latency_ms`, `parent_fetch_latency_ms`, `expansion_status`) are shown dimmed ("retired later").
  `latency_ms` is greyed in all three with one footnote: "`latency_ms` = the search only; the M3 rerank added 545 ms
  on top (≈ 957 ms total); mock's 0 means no network at all. Not a speed race." (READ IN CODE
  `src/retrieve/careonex_retrieve/retriever.py:66`). `knowledge_base_id` reads `"<KB_ID>"` (M2, M3) and `"mock"`
  (M4). Below each envelope, the *writer* that produced it: a GREY laptop CLI (M2), a BLUE-in-dashed-ORANGE Fargate
  task behind a padlock (M3), a dashed FAKE retrieve on a laptop (M4). Then one beat: a single BLUE box
  `retrieve()` → `as_dict()` with three ways in (season rule: "door" means a port): CLI (M2, `cli.py:34-36`), `POST /retrieve` behind HTTPS (M3,
  `app.py:153-158`), mock (M4, `app.py:141`, `mock.py:1-4` "a real RetrievalResult"). Caption: "the contract is this
  dictionary; HTTP is just one way in (E1)."
- **`ThenVsNow` strip (S07, short).** Left half: a GREY sepia thumbnail of season 1 E0's two-terminal picture
  (redrawn, not a frame grab). Right half: today's `ThreePlaces` laptop. Between them, three RED arrows, one per fact
  that changed how the app runs, each a pill "then → now" that slides in with its date.
- **`HypothesisTable` (S08).** Conny's sentence typed at the top in her lane colour. Below, a two-column table, one
  row per topic in her request; each row's verdict flips from a grey "?" to GREEN "right", amber "partly", or RED
  "no milestone"; the milestone chip(s) appear beside each. Then five WHITE deliverable cards (the M4 hand-in) and
  one grey "team extra: recording (open)" card. Then the two columns collapse into the route map.
- **`RouteMap` (S09).** A metro map: three coloured lines (arc A "how the app runs", arc B "the cloud and the
  machinery", arc C "Milestone 4") with E0 as the shared start station and the 12 episode stations; E6 Part 2 is
  drawn as an interchange station on both arc B and arc C, with an M4 chip; each station
  carries its milestone chip and a one-word icon (port, folder, mic, wrench, badge, box, GPU, shelf, padlock, coin,
  robot, flag). The three shortcut tracks draw as dashed express lines on top. The YELLOW token rides the M4 fast
  track once.

## Scene plan

Notation: CODE(`path:a-b`) = a code panel quoting the repo at `b75a300`, ≤ 12 lines, path and line numbers in the
panel's header; masked values exactly as in "Running example". "Tag" = the evidence tag shown with the claim.
Seconds = final on-screen time (narration × ~1.3, ponders included). "See E*n*" chips bottom right.

**S01 · The dead link (~300 words, ~135 s) — `s01_dead_link.py` · `DeadLink`.** Cold open, no ribbon.
- *On screen.* A GREY terminal draws; the README's "Call the API" table scrolls in: CODE(`README.md:333-351`)
  trimmed to `| Base URL | \`https://<SERVICE_URL>\` |` and the last line "The service stays up until Milestone 3
  is graded." A PINK URL label lifts off the table and floats right toward an empty dashed ORANGE outline (where a
  server *was*). Tag READ IN CODE.
- Typed: `just ui-cloud`. Output (capture **L-H1**, or until captured, the line Compose prints from
  `docker-compose.cloud.yml:10`): `… export CAREONEX_RETRIEVE_API_KEY first (see docker-compose.cloud.yml)`. A RED
  stamp on the terminal. Then CODE(`README.md:186-188`): "…the team deletes it after Milestone 3 is graded, to stop
  its hourly cost … and from then on they fail to connect." Tag READ IN CODE.
- A GOLD taxi meter on the dashed outline runs fast-forward from 11-11 to 11-26, then stops: "≈ $6 / day"
  (`deploy/retrieve/README.md:69-72`, TEAM NOTES) and a RED stamp "deleted 11-26" (`docs/testing.md:166`,
  `docs/milestone4/design.md:247-248`, TEAM NOTES).
- Split screen: a second terminal, `git clone …` then `just demo`; two BLUE boxes `retrieve` and `web` turn
  "healthy" (`justfile:25-29`: `docker compose -f docker-compose.yml -f docker-compose.mock.yml up --build --wait`);
  a GREY browser drawing opens `localhost:8765` with the badge **"Mock mode · no AWS"** (`src/web/index.html:23`).
  Tag READ IN CODE; the time to healthy waits for capture L6 (until then: no number on screen).
- A 10 s legend card (moved here from S07), the first time a tag appears: the five evidence tags READ IN CODE, TEAM
  NOTES, MEASURED, INFERRED, **CAPTURED LIVE (date, redacted)**, and one line: "this repository is public; anything
  that names the account, the old host or the library stays a placeholder (`<SERVICE_URL>`, `<KB_ID>`,
  `<TEAM_ACCOUNT_ID>`)."
- *Narration intent.* The cloud is just someone else's computer that we rented by the hour (course version L1). We
  rented one for fifteen days to run one of our services, retrieve, and then gave it back. So the README's link goes
  nowhere. And yet the whole app works on a laptop with no AWS at all. So the thing called "the app" can't simply be
  "the thing in the cloud". End on the question: "what is the app, and where does it run?" Promise: in 19 minutes,
  the map. (Keep the word "program" for MLTSS, JACC and the other NJ programs, all season.)
- *Ponder P1* after the `just demo` badge (see table).
- See E8 (the taxi), E6 (`just demo`), E12 (the stale README as an M4 to-do).

**S02 · One request, three milestones (~370 words, ~170 s) — `s02_envelopes.py` · `ThreeEnvelopes`.**
- *On screen.* The ribbon appears (first time) with three envelope pins. Each envelope opens in turn:
  - **10-20 (evening, ET) · M2 · a laptop CLI.** CODE(`docs/milestone2/sample-run/README.md:13`): the command
    `careonex-retrieve query "What is the income limit for the JACC program?" --program JACC --top-k 3`; the JSON
    (from `docs/milestone2/sample-run/retrieve-output.json`, re-typed and trimmed): `"query": "What is the income
    limit for the JACC program?"`, `"knowledge_base_id": "<KB_ID>"`, `"filter": {"orAll": [{"equals": {"key":
    "program", "value": "JACC"}}, …]}`, `"top_k": 3`, `"latency_ms": 1193`, `"passages": [ …3… ]`, `"search_mode":
    "baseline"`, and dimmed, "retired later": `planning_latency_ms`, `parent_fetch_latency_ms`, `expansion_status`.
    No rerank fields: a dotted empty slot labelled "not born yet". Tag TEAM NOTES (the recorded sample run) +
    MEASURED (the key list, read today with the KB id hidden). The narration says "recorded the evening Milestone 2
    was handed in".
  - **11-11 · M3 · an HTTPS address.** CODE(`src/retrieve/API.md:199-201`): `curl -s "$URL/retrieve" -H "x-api-key:
    $CAREONEX_API_KEY" -H 'content-type: application/json' -d '{"query": "What is the income limit for MLTSS in New
    Jersey?", "top_k": 5}'`. JSON (`src/retrieve/API.md:204-243`, trimmed): `"knowledge_base_id": "<KB_ID>"`,
    `"latency_ms": 412`, passage 2 `"rerank_score": 3.90…` (trimmed on screen) with the text "…higher than $2,982 per
    month in 2026…", `"rerank_mode": "cross_encoder"`, `"rerank_status": "used"`, `"rerank_latency_ms": 545`. Tag
    TEAM NOTES (the API doc's recorded example; `API.md` already hides the KB id). New fields glow; a padlock and
    the PINK `x-api-key` header sit on the envelope's flap.
  - **11-23 → today · M4 · a fake on a laptop.** The same body to `http://localhost:8080/retrieve` after `just
    demo`. JSON (MEASURED today by calling `mock.search`, the function `src/retrieve/careonex_retrieve/app.py:140-141`
    uses in mock mode): `"knowledge_base_id": "mock"`, `"latency_ms": 0`, `"rerank_mode": "none"`,
    `"rerank_status": "not_requested"`, five passages, top one "NJ home-care program limits 2026 (curated summary)",
    score 0.733, text "…Income limit 2026: $2,982 per month for a single applicant…". A GREEN JSON file
    `mock_corpus.json` with a "14" badge sits under the envelope (MEASURED: 14 items in `passages`). CODE
    (`src/retrieve/careonex_retrieve/mock.py:1-4`): "…The response is a real RetrievalResult, so its JSON has exactly
    the fields of a Bedrock-backed answer; only the ranking differs (keyword overlap instead of vector search)."
    Tag READ IN CODE + MEASURED.
- The `latency_ms` footnote (see V `ThreeEnvelopes`): the three numbers are greyed, "not a speed race". READ IN CODE
  `src/retrieve/careonex_retrieve/retriever.py:66`.
- The three envelopes slide together; the common fields align in one WHITE band: "the contract". Below each, its
  *writer*. Then the one-box beat: `retrieve()` → `as_dict()` with three ways in (CLI M2 · `POST /retrieve` over HTTPS
  M3 · mock M4). READ IN CODE `cli.py:34-36`, `app.py:141, 153-158`, `retriever.py:68-69`.
- *Narration intent.* Same contract, three writers. In October the laptop asked the real library directly through a
  command-line tool, with no server and no HTTP (honestly: that day's test asked about JACC, not MLTSS) and nobody had
  invented reranking yet. In November a rented machine behind a padlocked address answered, and a small model we
  trained re-ordered the passages. Today the default demo answers from a tiny bundled file, on purpose, so that a
  stranger or a robot can run it with no account. All three hand back the same Python object turned into a
  dictionary: the contract *is* that dictionary, and HTTP is only one door to it. The envelope changed a little
  (rerank fields arrived, three October fields were retired); what changed most is who writes it and where.
- *Ponder P2* (see table).
- See E4 (the lookup in full), E9 (HTTPS and the key), E6 (mock mode), E1 (the HTTP door).

**S03 · Two halves, then a third (~150 words, ~70 s) — `s03_halves.py` · `TwoHalves`.** Cold open of the cake,
reusing season 1 E1 S01–S03, rewritten.
- *On screen.* A WHITE family figure at 9 pm, "Mom needs help at home"; a call that waits until morning (season 1 E1
  S01's picture, redrawn). Then the kit's `system_map()` in two halves: **build the library** (the six pipeline
  containers passing GREEN files through S3 prefixes → Knowledge Base) and **answer a caller** (browser → `web` with
  the voice agent → Nova → tool `lookup_program_info` → `retrieve` → KB). Then a third half slides in beneath:
  **measure and improve** (evaluation, the reranker, the validation runs). Numbers updated from season 1: 25 catalog
  rows (MEASURED `wc -l src/data/catalog/ragfile_list.csv` − 1), Nova 2.5 Sonic, a browser instead of a laptop mic.
  Tag READ IN CODE for each label; `docs/milestone4/design.md:7-13` (what the app does) as TEAM NOTES.
- One small GREY card, because the word comes back in S04: "two things called 'pipeline': the **data pipeline** (six
  containers that build the library, laptop → S3, M2) and **SageMaker Pipelines** (the training recipe, on AWS, M3)."
- *Narration intent.* Thirty seconds of *why*: a family needs a call back now; the agent answers from approved
  documents only and takes a callback request. Two halves did that work in season 1; a third, measuring, grew
  later. Now stack them in time.
- See E2, E7 (SageMaker Pipelines).

**S04 · A cake in four layers (~270 words, ~125 s) — `s04_cake.py` · `LayerCake`.**
- *On screen.* First, before any layer: the dashed ORANGE account building with its glass wall, captioned "one AWS
  account, two tenants: Nadir's real production `careonex-*` (right, greyed, the word "production" only) and our
  course `ac215-*` (left)". One line for the permission set: "one rulebook saying what our logins may touch." The
  staircase then climbs the building's left wall. V-P builds layer by layer on the ribbon, one rung per layer; every
  ORANGE box carries its "our use" subtitle (see V-P):
  - 09-29: layer 1 and rung 1. CODE(`TEAM_SETUP.md:5`): "Status (2026-09-29): the account side is done." and
    `TEAM_SETUP.md:7` "The app only needs permission to call one model, Amazon Nova 2 Sonic, in us-east-1." TEAM NOTES.
  - 10-03 / 10-04: rung 2 (`TEAM_SETUP.md:44-46`, TEAM NOTES); layer 2 begins at the first commit `c7aa75f`
    (10-04, "Add Nova Sonic tool use: lookup_program_info calls the retrieve service…", READ IN CODE git). A burst
    flag on 10-19: `87b87f0` "Milestone 2 layout: services/ becomes src/…", `804cb13` the browser UI as `src/web`,
    `57575f1` the first CI file `tests.yml`. Rung 3, 10-20: benchmark models by ARN (TEAM NOTES date,
    `TEAM_SETUP.md:28`; the commit `29cd412` was authored the evening of 10-19 Boston time, 10-20 UTC).
  - 11-04: rung 4 (`e8863d1`, `TEAM_SETUP.md:47-49`); layer 3 begins (SageMaker, ECR). 11-11: rung 5 (`8f742a8`,
    `TEAM_SETUP.md:49-54`): ECS, logs, alarms, dashboards, secrets, SNS, schedules. The sixth rung "4 × FullAccess"
    appears and is struck through: CODE(`TEAM_SETUP.md:54-56`) "…declined because each is account-wide and would
    reach the production deployment". TEAM NOTES.
  - 11-26: only the ECS Express service, its Fargate task and the load balancer turn dashed, "deleted 11-26"; ECR,
    Secrets Manager and CloudWatch/SNS grey out with the GOLD "still here, ≈ $1–2/month (INFERRED) → E10" tag.
  - 11-19 → 11-28: layer 4 (`ruff.toml` 11-23; profiles `3fa3d40`, `127.0.0.1` + health `49d9253` and mock mode
    `cabdaab` 11-23; `ci.yml` `efe1057` 11-26; `design.md` 11-26; tip `b75a300` 11-28). READ IN CODE git. A one-line
    terminal under the layer: `git log --format='%h %an %s'` for `3fa3d40`, `49d9253`, `cabdaab`, `efe1057`, piped
    through E2's author-to-first-name map (a `sed` on `%an`) so the screen shows "Junyi (Conny)", never a surname or handle; all four are
    Conny's account (MEASURED). This is the first of the two "you shipped this" moments, and it is limited to
    these commits.
  - The ghost layer 5 above, GREY dashed: M5 (`docs/milestone4/design.md:767-772`). TEAM NOTES.
- Small INFERRED tag on layer 2's left edge: "code existed before git: the first commit added 7,903 lines at once"
  (`c7aa75f`, MEASURED by `git show --stat`; settle by asking Nadir).
- *Narration intent.* One account, two tenants, one rulebook for us. Each layer needed a new key, so the permission
  staircase is the cake's spine: every time the team needed a new kind of AWS thing, Nadir widened the rulebook, by
  name prefix (`ac215-*`), and once said no to a bigger key that would have opened production next door too.
  Milestone 2 is a layer *of code*; Milestone 3 is a layer *of rented machines*, whose serving part has been given
  back (the shelf, the locker and the alarms are still there); Milestone 4 is a layer *of packaging and proof*, with
  no new AWS at all, and those commits carry Conny's name. For M3, say "planned under your objective; the deploy
  runbook was written in agent sessions (INFERRED)".
- No ponder here (P3 dropped; the declined FullAccess is narrated, and E5 asks about it).
- See E5 (the badge and the staircase), E7 (training), E8 (ECS), E10 (what still bills).

**S05 · Three places code runs (~380 words, ~175 s) — `s05_places.py` · `ThreePlaces`.**
- *On screen.* The `ThreePlaces` layout builds, inner arrows first, then the outward arrows, then its three toggles
  (see set pieces).
  - The laptop: CODE(`docker-compose.yml:101-104`) `- "127.0.0.1:8080:8080"` with its comment "127.0.0.1 only:
    locally retrieve has no API key…", and `docker-compose.yml:155` `- "127.0.0.1:8765:8765"`. MEASURED: `docker
    compose config --services` prints exactly `retrieve` and `web`. CODE(`README.md:126-127`): "The live voice agent
    runs **inside `web`**: `src/web/server.py` imports the call code in `src/voice`." READ IN CODE.
  - The inner arrows: browser ⇄ `web` over `/ws/voice` (WebSocket; `src/web/server.py`, `src/web/static/app.js`) and
    `web` → `retrieve` as `POST /retrieve` to `http://retrieve:8080`; the frontend/backend caption. READ IN CODE.
    Chips: see E1, E3, E4.
  - The "microservices" card (WHITE): "Our 'microservices': 2 long-running services (`retrieve`, and `web` with the
    voice agent inside), 6 one-shot pipeline jobs, 1 smoke test = 9 Compose services from 8 images; `just up` starts
    2 (`justfile:15`); 1 ever ran on AWS. See E6, E8." MEASURED (`docker compose --profile pipeline --profile smoke
    config --services` lists 9; 8 images per `docs/milestone4/ci/README.md:23`, TEAM NOTES). The dimmed pipeline drawer
    on the laptop answers "where does the build-the-library half run?": by hand, on a laptop, writing to S3, then KB
    ingestion.
  - The arrows out, each labelled with the file that makes the call: `web → Nova 2.5 Sonic`
    (`src/voice/careonex_voice/providers/nova_sonic/session.py:63`, `bedrock-runtime`); `retrieve → Knowledge Base`
    (`src/retrieve/careonex_retrieve/app.py:61`, `bedrock-agent-runtime`); `retrieve → S3` (finding the KB id,
    `src/retrieve/careonex_retrieve/config.py:37-46`); `→ STS` twice (the `just up` sign-in check on the laptop,
    `justfile:14`; the account id for the bucket name inside retrieve, `config.py:26-28`). READ IN CODE. Each ORANGE
    box keeps its "our use" subtitle from S04.
  - The runner: CODE(`.github/workflows/ci.yml:1-3`) trimmed to its first two clauses: "…No job has AWS credentials
    … the system job runs the app in mock mode…". READ IN CODE. The six job chips carry their one-line captions (see
    set pieces). "14 checks, 3 min 20 s, first run 11-26" (`docs/milestone4/ci/README.md:3-24`, TEAM NOTES), with no
    per-job test counts on screen (the first run had 7 system tests; `b75a300` has 11 from 10 functions, added after
    #25, `2ca6cd4`; E11 explains).
  - The M3 flashback: CODE(`deploy/retrieve/express-service.json:5-9, 27-33`) `"healthCheckPath": "/health"`,
    `"image": "<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/ac215-retrieve:<IMAGE_TAG>"`, `"containerPort":
    8080`, `"cpu": "4096"`, `"memory": "8192"`, `"minTaskCount": 1, "maxTaskCount": 1`. READ IN CODE. And one line:
    "our training code also visited AWS a handful of times, for minutes each: one graded training job (319 s,
    ≈ $0.07) and three SageMaker Pipelines runs on 11-11" (`docs/milestone3/training-run.md:16-17`,
    `docs/milestone3/pipeline.md:255-262`, TEAM NOTES), a small GPU icon that blinks for a moment inside the account.
- *Narration intent.* Three places, three different reasons. On the laptop runs *our* code: two containers. The page
  in the browser is the frontend; `web` (with the voice agent inside) and `retrieve` are the backend; the browser and
  `web` keep a WebSocket open for the sound, and the voice agent asks `retrieve` over plain HTTP inside the laptop.
  The six pipeline jobs are containers too, but they run once, by hand, to build the library. In AWS runs *Amazon's*
  code that we pay per call: the voice model, the search, storage. On GitHub's machines runs our code again, but
  only to check it, with fakes, and then the machine is thrown away. The only *service* of ours that ever lived
  inside AWS was retrieve, for fifteen days; the voice agent never left the `web` container. One sentence on
  containers ("a sealed lunch box", course version L2; E6 opens it). Say once: "the container half of your episode 1
  is partly Milestone 4."
- *Ponder P3* (moved here from S01: which AWS services `just up` still calls), after the outward arrows are labelled
  and before the `just demo` toggle.
- See E1 (doors and addresses), E3/E4 (the arrows), E6 (the containers), E8/E9 (the flashback), E11 (the runner).

**S06 · 21,154 lines at a glance (~280 words, ~125 s) — `s06_treemap.py` · `CodeTreemap`.**
- *On screen.* V-O, built tile by tile, numbers in monospace on each tile: evaluation 5,912 · voice 3,403 · reranker
  3,168 · retrieve 3,155 · chunk 1,414 · docs 982 (GREY, "a saved web page") · web 835 · data 776 · extract 681 ·
  validate 472 · kb-sync 330 · root 26; total **21,154**; test strips **12,331**, of which the thin `tests/` strip
  (integration + system) is 578 (drawn as part of the total, not added to it). Tag MEASURED (the counting rule as a
  footnote: "`.py .js .mjs .html .css` in `git ls-files`; tests = `test/`, `tests/`, `test_*.py`, `conftest.py`").
  - The three jobs colour the tiles (live call / build the library / measure and improve).
  - The YELLOW token traces the live path: `src/web/static/app.js` → `/ws/voice` in `src/web/server.py` →
    `src/voice` → (out to Nova and back) → `src/voice/careonex_voice/knowledge/retrieval.py` → `src/retrieve`
    production. Counter "≈ 6,000 / 21,154 ≈ 28 %" (835 + 3,403 + 1,733 = 5,971) with PURPLE INFERRED ("an upper
    bound").
  - Two small facts on hover-cards: `kb-sync` has more test lines (618) than code (330); `evaluation/` is the biggest
    folder, and none of it runs during a call.
  - A teaser card: "When, why, by whom? → E2" with the 10-19 burst flag.
- *Narration intent.* Most of the code never talks to a caller. It builds the library once, or measures and improves
  it. At most about a quarter is on the call itself. That is normal for ML systems, and it is why the tests weigh more
  than half as much as the code. When she reads a file in later episodes, she can place it on this map first.
- See E2 (every folder), E3/E4 (the BLUE tiles), E7 (reranker), E11 (the test strips).

**S07 · Then vs now (~120 words, ~55 s) — `s07_then_now.py` · `ThenVsNow`.**
- *On screen.* The strip, three RED pills, only the facts that change how the app runs:
  1. Laptop microphone + `uv run … --extra mic` → browser microphone over `web`, 10-19 (`804cb13`: "host launch
     scripts dropped (everything runs in the container)"). READ IN CODE git.
  2. retrieve published on every interface (`"8080:8080"`) → `127.0.0.1:8080:8080`, 11-23 (`49d9253`, Conny). READ
     IN CODE.
  3. Nova 2 Sonic → Nova 2.5 Sonic, 10-20 (`config.py:6-8`; TEAM NOTES date). READ IN CODE.
- One sentence on the placeholders beside a masked ARN `arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-EcsTaskRole`
  (from `deploy/retrieve/express-service.json:5`, already masked in the repo).
- Season 1 E0's stale scenes and the other drift (repo rename, `services/` → `src/`, module renames, 20 → 25 catalog
  rows, the retired "we cannot log in" premise) go in the video description and SOURCES, not on screen.
- *Narration intent.* Season 1 described the project on 10-10; it was right about its day. Three things since then
  change how the app runs, and each is one commit.
- *Ponder P4* (where the voice runs now).
- See E3 (browser mic), E1 (127.0.0.1).

**S08 · Your guess, graded (~330 words, ~150 s) — `s08_graded.py` · `HypothesisTable`.**
- *On screen.* Conny's sentence typed in her lane colour: "Episode 1 (cloud infra) seems to be Milestone 3; episode 2
  (how the app runs) seems to be Milestone 2." Then the table, row by row (verdict · milestone chips · evidence):

  | Topic in her request | Verdict | Milestone(s) | Evidence (tag) |
  | --- | --- | --- | --- |
  | AWS account, sign-in, permission set, budgets | partly | M1 era (09-29), widened 10-03, 10-20, 11-04, 11-11 | `TEAM_SETUP.md:5,24,29,44-54` (TEAM NOTES) |
  | S3, S3 Vectors, Knowledge Base, Titan, Nova Sonic | partly | before and during M2 | `TEAM_SETUP.md:7,44-46` (TEAM NOTES) |
  | ECR, ECS, Fargate, load balancer, HTTPS, secrets, CloudWatch, SageMaker | right | M3 (11-04 → 11-12); ECS service + load balancer deleted 11-26 | `deploy/retrieve/README.md:11-17`; `docs/testing.md:166` (TEAM NOTES) |
  | Docker, containers, Compose | partly | M2 (10-04, 10-19), reworked in M4 (profiles, mock, health) | `87b87f0`, `3fa3d40`, `49d9253`, `cabdaab` (READ IN CODE git) |
  | Kubernetes | no milestone | none | MEASURED grep (zero hits) |
  | CI/CD | partly | CI: a tiny file in M2 (10-19), the real one in M4 (11-26); **no CD** | `57575f1`, `efe1057`; `ci.yml:1-3`; `design.md:767-772` |
  | Unit / integration / system tests | partly | unit since the first commit; counted, covered and joined by integration + system in M4 | `docs/testing.md:40-44` (TEAM NOTES) |
  | Pipeline, retrieve, voice agent, page, WebSocket bridge | right | M2 (10-04 → 10-19) | `c7aa75f`, `804cb13` (READ IN CODE git) |
  | API key, `/rerank`, reranker in retrieve | M3 stamp on M2 code | M3 (11-11) | `5eba552`, `d7ce161` (READ IN CODE git) |
  | Typed questions, page states, mock mode, one command | M4 stamp on M2 code | M4 (11-23 → 11-27) | `e4c7a50`, `cabdaab`, `9604b41` (READ IN CODE git) |

- The verdict, four corrections, each a WHITE card that flips over: (1) only the cloud *compute* is M3; the AWS
  foundations are older than M2; (2) CI/CD and testing are M4 and they are not cloud: CI runs on GitHub's machines
  with no AWS keys, and there is no CD; (3) "how the app runs" is M2 at the core with M3 and M4 stamps, and the
  container half of "episode 1" is partly M4; (4) some of her topics belong to no milestone: no Kubernetes, no
  infrastructure-as-code, and M4 added no AWS at all. Correction 4 includes a plain one-line card: "No Kubernetes:
  `git grep -I -i -c -E 'kubernetes|kubectl|\beks\b|\bhelm\b'` → no output (MEASURED). In M3, ECS Express kept one
  copy running instead. E8." Course version tag AC215 L22 while it is on screen.
- The missing piece, in one line: Milestone 4 changes *how the app is started, checked and explained*, not *what it
  does*. CODE(`docs/milestone4/team-tasks/README.md:6-9`): "Milestone 4 is about the whole application on a laptop:
  a user-facing frontend wired to the API, started with one command, checked by CI on every push, with unit,
  integration and system tests, a coverage report, and a design document that explains it. Cloud deployment of the
  whole app and deploy-on-merge wait for Milestone 5." TEAM NOTES.
- **What we hand in (~25 s).** Five WHITE deliverable cards, each with its folder and status, plus one grey card
  (TEAM NOTES `docs/milestone4/team-tasks/README.md:20-27` for the asks; status from the season plan's "What we hand
  in" table):
  1. Design document → `docs/milestone4/design.md`, `wireframes/` · done.
  2. Frontend wired to the API + one command → `src/web`, `docker-compose*.yml`, `justfile` (`just up`, `just demo`) ·
     done.
  3. CI → `.github/workflows/ci.yml`, `docs/milestone4/ci/` · done (green on the final hash: capture G1).
  4. Tests, coverage ≥ 50 % → `src/*/tests`, `tests/` · done.
  5. Test documentation → `docs/testing.md` · done.
  - Grey: "team extra: recording (60–90 s real voice, open)"; the course ask, "a screenshot or demo", is already met by
    the 9 screenshots in `docs/milestone4/demo/` (`docs/milestone4/team-tasks/README.md:23`); due 12-01, 22:00 ET (`docs/milestone4/team-tasks/README.md:3`).
- *Narration intent.* She was mostly right: give her that first, plainly. Then the four corrections, and the gap her
  two-episode framing left: Milestone 4 itself, its five hand-ins, and the M4 commits that git attributes to her by
  name (the second and last "you shipped this").
- *Ponder P5* (CI/CD: which half exists).
- See E11, E12.

**S09 · The route (~200 words, ~90 s) — `s09_route.py` · `RouteMap`.**
- *On screen.* The table collapses into the metro map. Her "episode 2" lights as **arc A** (E1–E4: ports and
  requests, the 21,154 lines, one spoken question in two parts; M2 + M3/M4 stamps). Her "episode 1" lights as **arc
  B** (E5–E10: the badge, one line of code into a container, the training run, ECR/ECS/Fargate and the Kubernetes we
  didn't use, HTTPS and the key, watched and billed; label "M1–M3 (+M2/M4 in E6)"). E6 Part 2 is an interchange
  station on arcs B and C with an M4 chip. Its CI and testing half peels off into **arc C** (E11 one push; E12
  Milestone 4 decoded). Then the three shortcut tracks as dashed express lines with their lengths: M4 fast track (E0 →
  E6 Part 2 → E3 → E11 → E12, ≈ 2 h 10 min); "how the app runs" (E0 → E1 → E2 → E3 → E4); "the cloud" (E0 → E1 → E5 →
  E6 → E7 → E8 → E9 → E10). TEAM NOTES (the season plan).
- A small card: "Milestone 4 is due 12-01, 22:00 ET; the full study sheet is the season plan's 'Start here' section"
  (TEAM NOTES `docs/milestone4/team-tasks/README.md:3`).
- *Narration intent.* Where each of her two episodes went, and why Milestone 4 got its own. How to choose a track by
  the question she has right now.

**S10 · Recap (~100 words + "Test yourself", ~70 s) — `s10_recap.py` · `Recap`.**
- *On screen.* The cake shrinks to the title-card ribbon it will be in every later episode; the three places map
  appears beside it in miniature; the treemap as a thumbnail. Then "Test yourself": the five recap questions, each
  on screen for ~4 s, answers in `exercises.md`.
- *Narration intent.* Four layers, three places, at most a quarter on the call, four corrections, five hand-ins,
  three arcs.

## Word budget

| Scene | Words | Final (≈ s) |
| --- | --- | --- |
| S01 The dead link (+ tag legend card) | 300 | 135 |
| S02 One request, three milestones | 370 | 170 |
| S03 Two halves, then a third | 150 | 70 |
| S04 A cake in four layers | 270 | 125 |
| S05 Three places code runs | 380 | 175 |
| S06 21,154 lines at a glance | 280 | 125 |
| S07 Then vs now (short) | 120 | 55 |
| S08 Your guess, graded (+ M4 hand-ins) | 330 | 150 |
| S09 The route | 200 | 90 |
| S10 Recap + Test yourself | 100 | 70 |
| **Total** | **2,500** | **≈ 1,165 s ≈ 19 min 25 s** |

2,500 words at 174 wpm ≈ 14.4 narration minutes; × 1.3 ≈ 18.7–19.4 min with five ponder timers (8 s each),
envelope reading pauses and the treemap build. Trim order if long: S06 hover-cards → S03 → S07's third pill.

## Ponder questions

Five timed ponders, about one every 4 minutes, within the season's "3–5 per episode" rule (`SEASON2.md` Format)
and Conny's AC215 density of 3–5 per 30 minutes. Each is answerable from what was just shown; the answer is said
right after the YELLOW timer, which is 8 s for all five.

| # | Scene (timer) | Question (as on the card) | Answer said after the timer |
| --- | --- | --- | --- |
| P1 | end of S01 (8 s) | "`just demo` works with no AWS account.\nSo what did it replace?" | Nova and the Knowledge Base: fakes (a scripted caller, 14 bundled passages) stand behind the same doors, and the badge says "Mock mode · no AWS". The page and the two containers are the real ones. |
| P2 | end of S02 (8 s) | "Cover the date. Which fields tell you\nwhether the trained reranker ran,\nand whether AWS was involved at all?" | `rerank_status` (absent → `"used"` → `"not_requested"`) and `knowledge_base_id` (`<KB_ID>` vs `"mock"`), with `latency_ms: 0` as a bonus tell (no network at all). |
| P3 | S05, after the outward arrows (8 s) | "The cloud service is gone.\nWhich AWS services does `just up`\nstill call?" | Bedrock: Nova 2.5 Sonic from `web`, and the Knowledge Base search from `retrieve` (which embeds the question with Titan inside the KB); S3, where retrieve reads which Knowledge Base to use; and STS, the "who am I" check, both in `just up`'s sign-in test and inside retrieve. (`just demo` calls none of them.) Every one was just labelled on screen. |
| P4 | end of S07 (8 s) | "Season 1 ran the voice agent with\n`uv run … --extra mic` on the laptop.\nWhere does it run now?" | Inside the `web` container, as a library; the microphone is the browser's, and the sound travels over a WebSocket to `web`. Still on the laptop, never on AWS. E3. |
| P5 | end of S08 (8 s) | "Your list said 'CI/CD'.\nWhich half do we have?" | CI only. The `build` job builds images and never pushes them; nothing deploys on merge. Deploy-on-merge needs AWS credentials in CI, which no job has, and is planned for M5. E11. |

Dropped in this revision: the declined-FullAccess ponder (its answer was narrated just before it; E5 asks it) and the
Kubernetes ponder (a recall question whose answer was not on screen; now a plain card in S08). If a fifth timer is
wanted, the alternative for S05 is: "In the M3 flashback, `web`'s arrow to retrieve left the laptop. What did it need
that `http://retrieve:8080` never needs?" (an HTTPS address and the `x-api-key`; E9).

## Recap questions (S10 "Test yourself"; answers in exercises.md)

1. Name the four layers of CareOneX, the milestone of each, and one thing in each.
2. In M4, which code runs on the laptop, which on AWS, and which on GitHub's machines? Whose code is it in each case?
3. The same request body got three different answers. What changed between October, 11-11 and today, and what
   stayed the same?
4. About what fraction of the 21,154 lines runs while a caller waits, and what is the biggest folder that never does?
5. Your hypothesis: give one thing it got right and two of the four corrections. Then name the five things
   Milestone 4 hands in.

## Exercises (for `exercises.md`; on Conny's laptop, in a clone of `milestone4`)

All free and AWS-free unless marked. Run from the repo root. None writes outside the clone except Docker's images.

1. **The day the repo got its shape.** `git log --oneline --since 2026-10-19 --until 2026-10-20 | wc -l`, then
   `git log --format='%h %ad %an %s' --date=short --since 2026-10-19 --until 2026-10-20 | head -20`. Find the commits
   that created `src/`, `src/web` and the first CI file. (Free. Dates are author dates.)
2. **What does `docker compose up` start?** `docker compose config --services`, then
   `docker compose --profile pipeline --profile smoke config --services`. Explain the difference in one sentence.
   (Free; reads files only.)
3. **The M4 envelope, yourself.** `just demo`, then
   `curl -s localhost:8080/retrieve -H 'content-type: application/json' -d '{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}' | jq '{knowledge_base_id, rerank_status, latency_ms, n: (.passages|length), top: .passages[0].title}'`.
   Then `curl -s localhost:8765/api/status | jq` and find the field that says mock. `just down` at the end. (Free,
   no AWS: the mock override clears the `~/.aws` mount, `docker-compose.mock.yml:15,21`.)
4. **The dead link, safely.** `just ui-cloud` with no key exported. Read the message, then `README.md:186-188`.
   Do not fetch the key. (Free; Compose refuses before any network call.)
5. **Count the lines.** Re-run the treemap count:
   `git ls-files | grep -E '\.(py|js|mjs|html|css)$' | grep -v -E '(^|/)tests?/|(^|/)test_[^/]*\.py$|conftest\.py$' | xargs wc -l | tail -1`
   (≈ 21,154) and the same with `grep -E` instead of `grep -v -E` for the tests (≈ 12,331). (Free.)
6. **Prove a negative.** `git grep -I -i -n -E 'kubernetes|kubectl|\beks\b|\bhelm\b'`: expect no output (exit
   status 1). Then drop `-I` and the `\b`s (`git grep -i -l -E 'kubernetes|kubectl|eks|helm'`) and explain why
   binary files (PNG screenshots, a `.pptx`) and long generated text now match: four letters like "helm" or "eks"
   turn up by chance in compressed bytes. Also `git grep -I -i -l -E 'terraform|pulumi'`. (Free.)
7. **Read the staircase.** `sed -n 44,56p TEAM_SETUP.md`; list the five dates and what each added; find the sentence
   about the declined FullAccess request. (Free.)
8. **(AWS, read-only, ≈ $0.00) Is the M3 service really gone?** After `aws sso login --profile careonex-team`:
   `aws ecs list-services --cluster default --profile careonex-team --region us-east-1 --output text`.
   Expect no `ac215-retrieve` line. (Free API call; the output contains ARNs with the account id: never paste it
   anywhere public.) **Optional, costs fractions of a cent:** `just up`, then exercise 3's `curl` piped through
   `jq 'del(.knowledge_base_id)'`: the fourth envelope, real Bedrock, today. `just down` afterwards.

## Errata to state (kindly, with the fix)

1. **The README advertises a service that no longer exists** (`README.md:335, 344, 351`; also
   `docker-compose.cloud.yml:9,13`, `src/retrieve/API.md:14`, `deploy/retrieve/README.md:12-13`, whose URL row and
   "Deployed" row are stale).
   Fix (for the team, before 12-01): mark the M3 URL as "deleted 2026-11-26; recreate with the runbook", as
   `docs/testing.md:166` and `design.md:247-248` already do. S01 shows this; S08 lists it as an M4 to-do.
2. **Season 1's E0 premise** "we cannot log into the team's AWS account" is retired: Conny has read-only SSO access.
   Fix: the CAPTURED LIVE tag (S01's legend card; the premise itself is a line in the video description).
3. **"Nova 2 Sonic" docstrings** (`src/voice/careonex_voice/smoke.py:1`, `providers/__init__.py:56`,
   `providers/nova_sonic/session.py:1`, a `docker-compose.yml` comment) while the default is Nova 2.5
   (`config.py:8`). E0 says "2.5" and leaves the docstring story to E3.
4. **The season plan's "same body in October"** was a JACC question through the CLI (conflict table). The brief's
   fix is in S02; the season plan's hook text should be updated to match.
5. **"Only retrieve ran on AWS"** is true for services; training code ran there too, a handful of times for minutes
   each: one training job and three SageMaker Pipelines executions (S05).
6. **"About 15 seconds" for `just demo`** had no source; the season plan's M4 study sheet, E0 hook and E12 hook were
   corrected on 2026-11-30 to "a few minutes the first time, seconds after that (INFERRED until L6)", and E12 ch. 1
   is now "The graded first minute".

## Costs and teardown

| Thing in this episode | Cost (GOLD tag) | State on 2026-11-30 |
| --- | --- | --- |
| ECS Express service `ac215-retrieve` (Fargate 4 vCPU / 8 GB + load balancer + public IPv4) | ≈ $5.6–6.1/day while it existed (`deploy/retrieve/README.md:69-72`); ≈ $79–92 (say "about $80–90") for 11-11 → 11-26 (INFERRED hours: 14.0–15.0 days × the runbook rate, E8 `checks/e8_facts.sh`; settle with Cost Explorer for ECS/ELB/VPC 11-11 → 11-26) | deleted 11-26 (TEAM NOTES); confirm with exercise 8 / capture A7 |
| One SageMaker training job | ≈ $0.07 (319 s on `ml.g4dn.xlarge`, `docs/milestone3/training-run.md:16-17`) | finished 11-12 |
| `just up` (Nova minutes, KB searches) | cents per call session | only while running |
| `just demo`, CI | $0 AWS | — |
| Leftovers that still bill a little | ECR images ≈ $0.05/month, secrets $0.40/month each, alarms ≈ $0.30/month (`aws-account` §8.4, INFERRED totals ≈ $1–2/month) | E10 covers them; E0 shows only "≈ $1–2/month left" as an INFERRED tag |

## Needs a live capture

All optional: E0 works without any, using `illustration` panels and TEAM NOTES. Raw output to
`references-private/` (git-ignored); only redacted copies enter the episode's `assets/`, tagged CAPTURED LIVE with
the date (AWS) or MEASURED (local). **Never run:** `get-secret-value`, anything under `careonex-*`,
`sns list-subscriptions-by-topic`.

| Id | Where used | Command (read-only) | Exactly what to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| L-H1 | S01 | `just ui-cloud` (no key exported) | the one error line Compose prints, and the exit status | nothing expected; check for the home path (replace the user name with `conny`) |
| L6 | S01, S05 | on a clean clone: `time (git clone <repo> && cd AC215_CareOneX && just demo)`, then again after `just down` (warm) | wall-clock time cold and warm; the two "Healthy" lines; `docker compose ps` | the clone URL is fine (repo name only); the user name in paths |
| L3 | S02 | `just demo`; exercise 3's `curl … | jq` and `curl -s localhost:8765/api/status` | the five fields of the M4 envelope as the HTTP route returns them (today's evidence is the function call); `/api/status`'s `provider` and `mock` | nothing (`knowledge_base_id` is `"mock"`) |
| L2 | S01 (optional) | the page in mock mode, one scripted call | redraw as `illustration`: the badge text, the lookup indicator, one source card | none; never a screenshot with a browser profile visible |
| A1 | S01 (the tag legend) | `aws sts get-caller-identity --profile careonex-team --query Arn --output text` | that the role is `AC215` (the permission set's role name) | the 12-digit account id → `<TEAM_ACCOUNT_ID>`; the session name (it looks like an e-mail) → `<SESSION>` |
| A7 | S01, S04 | `aws ecs list-services --cluster default --profile careonex-team --region us-east-1 --output text` | whether any `ac215-retrieve` ARN remains (expect none): the "deleted 11-26" stamp becomes CAPTURED LIVE | every ARN: keep only the last path segment, or just the count of lines |
| A8 | S02 (optional fourth envelope) | `just up`; the MLTSS `curl` piped through `jq 'del(.knowledge_base_id) | {latency_ms, rerank_status, n: (.passages|length), top: .passages[0].title}'` | today's real latency and top passage title | `knowledge_base_id` (removed by `jq`); check passages for bucket names (`ac215-program-kb-<TEAM_ACCOUNT_ID>`) |
| G1 | S05 | `gh api repos/<owner>/AC215_CareOneX/commits/<final hash>/check-runs --jq '.check_runs[] | [.name,.conclusion] | @tsv'` | that the final M4 commit has 14 green checks (S05's "14 checks" then becomes CAPTURED LIVE) | the run URL is private-repo only; do not show it |

## SOURCES (every on-screen fact)

| On-screen fact | Source (`b75a300` unless stated) | Tag |
| --- | --- | --- |
| README prints a base URL and "stays up until Milestone 3 is graded" | `README.md:335, 344, 351` (shown as `<SERVICE_URL>`) | READ IN CODE |
| `just ui-cloud` = `web` against the cloud URL, no local retrieve | `justfile:65-67`; `docker-compose.cloud.yml:1-14` | READ IN CODE |
| Without the key, Compose refuses ("export CAREONEX_RETRIEVE_API_KEY first") | `docker-compose.cloud.yml:10,14` | READ IN CODE (L-H1 → MEASURED) |
| "from then on they fail to connect" | `README.md:186-188` | READ IN CODE |
| ECS service deleted 2026-11-26 | `docs/testing.md:166`; `docs/milestone4/design.md:247-248` | TEAM NOTES (A7 → CAPTURED LIVE) |
| Deployed 2026-11-11 23:04 UTC; 4 vCPU, 8 GB, X86_64, one task | `deploy/retrieve/README.md:13, 16`; `deploy/retrieve/express-service.json:27-33` | TEAM NOTES; READ IN CODE |
| ≈ $5.6–6.1 per day at 4 vCPU | `deploy/retrieve/README.md:69-72` | TEAM NOTES |
| ≈ $79–92 ("about $80–90") total for 11-11 → 11-26 | 14.0–15.0 days × $5.64–6.12 (`deploy/retrieve/README.md:64-72`; E8 `checks/e8_facts.sh`), first ≈ 19 min at 2 vCPU (`:16`) | MEASURED arithmetic, INFERRED hours (settle: Cost Explorer) |
| `just demo` command | `justfile:25-29` | READ IN CODE |
| Badge "Mock mode · no AWS" | `src/web/index.html:23` | READ IN CODE |
| Mock override clears `~/.aws` mounts; `CAREONEX_MOCK=1`; fake voice provider | `docker-compose.mock.yml:1-21` | READ IN CODE |
| Time from `just demo` to healthy | capture L6 | (pending) |
| October: JACC question via CLI, `--top-k 3`, 3 passages, 1,193 ms, recorded 10-21 01:50 UTC (on screen: 10-20 evening, ET) at `57ec684` | `docs/milestone2/sample-run/README.md:3-4, 13` | TEAM NOTES |
| October envelope has no `rerank_*` keys; has `planning_latency_ms`, `parent_fetch_latency_ms`, `expansion_status` (absent from today's mock answer) | `docs/milestone2/sample-run/retrieve-output.json` (key list read with the KB id suppressed); `mock.search(...)` keys | MEASURED |
| `latency_ms` is the search only; rerank time is separate | `src/retrieve/careonex_retrieve/retriever.py:66` | READ IN CODE |
| CLI, HTTP route and mock all return `RetrievalResult.as_dict()` | `src/retrieve/careonex_retrieve/cli.py:34-36`; `app.py:141, 153-158`; `retriever.py:68-69`; `mock.py:1-4` | READ IN CODE |
| 11-11: MLTSS body, `x-api-key`, `latency_ms` 412, `rerank_score` 3.90, `rerank_status` "used", `rerank_latency_ms` 545 | `src/retrieve/API.md:197-243` | TEAM NOTES |
| Mock: `knowledge_base_id` "mock", `rerank_status` "not_requested", 5 passages, top = MLTSS curated summary with $2,982, score 0.733 | `mock.search(...)` run offline (`src/retrieve/careonex_retrieve/mock.py:32-54`; routed by `app.py:140-141`) | MEASURED |
| 14 bundled passages | `src/retrieve/careonex_retrieve/mock_corpus.json` (`passages` length) | MEASURED |
| "a real RetrievalResult … only the ranking differs" | `src/retrieve/careonex_retrieve/mock.py:1-4` | READ IN CODE |
| Mock mode born 11-23 (Conny) | `git cabdaab` | READ IN CODE |
| What the app does (family, approved documents, callback request) | `docs/milestone4/design.md:7-13` | TEAM NOTES |
| 25 catalog rows | `wc -l src/data/catalog/ragfile_list.csv` − 1 | MEASURED |
| Account side done 09-29; Nova 2 Sonic only | `TEAM_SETUP.md:5, 7` | TEAM NOTES |
| Staircase 10-03, 10-20, 11-04, 11-11 and the declined FullAccess | `TEAM_SETUP.md:24, 28, 44-56`; `git 29cd412` (authored 2026-10-19 21:36 −0400, i.e. 10-20 UTC), `e8863d1`, `8f742a8` | TEAM NOTES; READ IN CODE git |
| First commit 10-04, 7,903 lines added at once | `git c7aa75f` (`git show --stat`) | READ IN CODE; "written before git" INFERRED |
| 10-19 burst: `src/` layout, `src/web`, first CI, repo rename | `git 87b87f0`, `804cb13`, `57575f1` | READ IN CODE git |
| Nova 2.5 default since 10-20 | `src/voice/careonex_voice/providers/nova_sonic/config.py:6-8` (the 10-20 date); `git a86e1ec` (authored 2026-10-19 22:13 −0400) | READ IN CODE |
| M4 layer dates (`ruff.toml`, profiles, `127.0.0.1`, mock, `ci.yml`, `design.md`, tip) | `git db41fc8`, `3fa3d40`, `49d9253`, `cabdaab`, `efe1057`, `5e3e77e`…`1a8b59b`, `b75a300` | READ IN CODE git |
| `3fa3d40`, `49d9253`, `cabdaab`, `efe1057` authored by Conny's account | `git log -1 --format='%h %an %s'` on each | MEASURED |
| Inner arrows: browser ⇄ `web` over `/ws/voice`; `web` → `retrieve` `POST /retrieve` at `http://retrieve:8080` | `src/web/server.py`, `src/web/static/app.js`; `src/voice/careonex_voice/knowledge/retrieval.py`; `docker-compose.yml` (`web` environment) | READ IN CODE |
| 9 Compose services (2 app, 6 pipeline jobs, 1 smoke), 8 images, `just up` starts 2 | `docker compose --profile pipeline --profile smoke config --services`; `docs/milestone4/ci/README.md:23`; `justfile:15` | MEASURED; TEAM NOTES; READ IN CODE |
| Three SageMaker Pipelines executions on 11-11 (11.5 min; 2 min 40 s cached rerun) | `docs/milestone3/pipeline.md:255-262` | TEAM NOTES |
| M4 deliverables (five asks) and status | `docs/milestone4/team-tasks/README.md:20-27`; `SEASON2.md` "What we hand in" | TEAM NOTES |
| First CI run: 7 system tests; at `b75a300`: 11 (10 functions) | `docs/milestone4/ci/README.md:24`; `docs/testing.md:44`; `git 2ca6cd4` | TEAM NOTES; READ IN CODE git |
| M5: whole app in the cloud, deploy on merge | `docs/milestone4/design.md:767-772` | TEAM NOTES |
| Two ports on 127.0.0.1 | `docker-compose.yml:101-104, 155` | READ IN CODE |
| Plain `docker compose up` = `retrieve`, `web` | `docker compose config --services` | MEASURED |
| Voice agent inside `web` | `README.md:126-127` | READ IN CODE |
| `web → Nova` (bedrock-runtime) | `src/voice/careonex_voice/providers/nova_sonic/session.py:63` | READ IN CODE |
| `retrieve → KB` (bedrock-agent-runtime), `→ S3` (KB id), `→ STS` (account id) | `src/retrieve/careonex_retrieve/app.py:61, 66`; `config.py:26-46` | READ IN CODE |
| `just up` checks the sign-in with STS | `justfile:13-15` | READ IN CODE |
| Masked ARN `…:role/AC215-EcsTaskRole` | `deploy/retrieve/express-service.json:5` | READ IN CODE |
| CI: no job has AWS credentials | `.github/workflows/ci.yml:1-3` | READ IN CODE |
| 14 checks, 3 min 20 s, first run 11-26 | `docs/milestone4/ci/README.md:3-24` | TEAM NOTES (G1 → CAPTURED LIVE) |
| `deploy/` holds only `retrieve/` and `monitoring/` | `ls deploy` | MEASURED |
| SageMaker job: 319 billable s, ≈ $0.07 | `docs/milestone3/training-run.md:13-17` | TEAM NOTES |
| 21,154 code lines, 12,331 test lines (incl. `tests/` 578), per-folder numbers | `git ls-files` count (rule in S06) | MEASURED |
| ≈ 6,000 lines (5,971) / ≈ 28 % on the live path, an upper bound | 835 + 3,403 + 1,733 (retrieve production, `app-retrieve-pipeline` §2); same number as E2 and `SEASON2.md` | MEASURED (sum) / INFERRED (assignment) |
| retrieve 55 / 27 / 18 % | `app-retrieve-pipeline` §2 | MEASURED (digest) |
| No Kubernetes, no Terraform/Pulumi | `git grep -I -i -c -E 'kubernetes|kubectl|\beks\b|\bhelm\b'` → no output, exit 1 | MEASURED |
| Then-vs-now pills 1–3 (on screen) | `git 804cb13`, `49d9253`; `config.py:6-8` | READ IN CODE |
| Other drift (description only): repo rename, `services/` → `src/`, module renames, `feedback` → `baseline`, 20 → 25 catalog rows | `git 57575f1`, `87b87f0`, `f830a56`, `7cc369a`; `retrieval.py:78-82`; catalog count | READ IN CODE / MEASURED |
| Season 1 E0 stale scenes | `explainer_videos/videos/careonex-e0-commands/script.md` (S02, S11) and `video-conventions` §c.2 | TEAM NOTES (video) |
| M3 due 11-12; M4 due 12-01 22:00 ET | `docs/milestone3/team-tasks/README.md:3`; `docs/milestone4/team-tasks/README.md:3` | TEAM NOTES |
| "Milestone 4 is about the whole application on a laptop…" | `docs/milestone4/team-tasks/README.md:6-9` | TEAM NOTES |
| Arcs, tracks and their lengths | `SEASON2.md` "Episodes" | TEAM NOTES (video) |

## Glossary (new terms, one intuitive sentence each)

- **Milestone**: a graded checkpoint of the course; a chapter deadline for the book we are writing.
- **Layer (of the cake)**: everything one stretch of weeks added, sitting on top of what came before.
- **Permission set**: one rulebook saying what our logins may touch; a key ring, widened one key at a time.
- **Microservice / service vs job vs library**: a *service* is a container that stays up and answers requests
  (`retrieve`, `web`); a *job* runs once and exits (the six pipeline steps); a *library* is code imported inside a
  service (the voice agent inside `web`, the reranker inside `retrieve`). Our "microservices" are the two services.
- **Frontend / backend**: the frontend is the page in your browser (`index.html`, `app.js`); the backend is `web`'s
  `server.py` with the voice library inside, plus `retrieve`.
- **WebSocket (`/ws/voice`)**: a phone line the browser keeps open to `web`, so sound can flow both ways at once.
- **Two "pipelines"**: the data pipeline (six containers that build the library, laptop → S3) and SageMaker
  Pipelines (the training recipe, on AWS, M3).
- **Our AWS services, one line each** (the cake's subtitles): Identity Center, our team's sign-in door; Bedrock,
  Amazon's models rented per call; Nova 2.5 Sonic, the voice that listens and speaks; S3, folders for our documents;
  Knowledge Base, the search desk over the library; S3 Vectors + Titan, the library's index; SageMaker, a rented GPU
  for training; ECR, the shelf for our images; ECS Express on Fargate, the rented computer that ran retrieve; load
  balancer + HTTPS, a receptionist with a padlocked address; Secrets Manager, the locker for the API key; CloudWatch +
  SNS, diary, alarm, e-mail; STS, the who-am-I desk.
- **The cloud**: computers someone else owns that we rent by the hour or by the call.
- **Managed service**: a program AWS runs for us that we only call (Nova, the Knowledge Base); a restaurant, not a
  kitchen.
- **Container**: our program sealed with everything it needs, so it runs the same anywhere; a lunch box (E6).
- **Mock mode / fake**: the same app with stand-ins for AWS behind the same doors; a flight simulator.
- **Contract (API)**: the agreed shape of a question and its answer, so either side can change its insides.
- **Envelope**: our picture for one JSON response; what is written on it stays the same, who writes it changes.
- **Hot path**: the code that runs while a caller waits.
- **GitHub runner**: a fresh machine GitHub lends for one CI run, then wipes.
- **CI / CD**: CI checks every change automatically; CD would also ship it automatically. We have CI only.
- **Teardown**: deleting cloud things so they stop billing; returning the rental car.
- **Kubernetes**, **infrastructure-as-code**: not used in this project; one line on S08's card, the rest in E8.
- **Evidence tag**: the label that says how a claim is known.
- **CAPTURED LIVE**: a read-only AWS or GitHub output Conny ran herself on a stated date, with ids masked.
- **Placeholder (`<SERVICE_URL>`, `<KB_ID>`, `<TEAM_ACCOUNT_ID>`)**: a stand-in for a value that must not appear in
  a public video.
- **Track / arc**: a suggested order through the season for one kind of question.

## Misconceptions to address

1. *"The app runs in the cloud."* In M4 it runs on a laptop; it *calls* AWS models (S05).
2. *"The ECS service is deleted, so the app is broken."* Only `just ui-cloud` and `just smoke-cloud` break; `just up`
   and `just demo` are what M4 is graded on (S01, S05).
3. *"The voice agent is a microservice on AWS."* It is a library inside the `web` container, on the laptop (S05).
4. *"Mock mode is a toy version of the app."* The page, WebSocket, bridge, tool call and HTTP lookup are real; only
   Nova and Bedrock are replaced (S02, S05). It does not prove that Nova hears well or Bedrock ranks well.
5. *"AWS came in Milestone 3."* The account, S3, S3 Vectors, the Knowledge Base and Nova were there before M2 (S04).
6. *"CI/CD is cloud infrastructure."* CI runs on GitHub's machines with no AWS keys, and there is no CD (S05, S08).
7. *"We must have used Kubernetes, since we used containers."* Containers do not need Kubernetes; we used none (S08's card; E8).
8. *"Most of the code is the app."* About a quarter runs on a call; the rest builds the library or measures it (S06).
9. *"Season 1 was wrong."* It was right on 10-10; facts moved since, three of them about how the app runs (S07).
10. *"`<SERVICE_URL>` is a bug in the video."* It is a deliberate mask: the repo is public (S01 legend, S07).
11. *"I built the cloud deploy."* Git puts her name on the M4 packaging, mock mode and CI; the M3 deploy was
   planned under her objective and run in agent sessions (INFERRED), never by her by hand (S04).

## Things never to do (on screen)

Series rules (season plan "Never on screen"): no 12-digit account number, SSO portal URL, deployed hostname, KB or
data-source id, key or secret value, e-mail address, bucket name with the real account id, ECR URI with the real
account id, SNS subscription, production resource name, console screenshot, or CareOneX logo (until the team agrees).
No hand-typed output: every terminal line is a capture or a quoted repo file. No commit hash read aloud.

Episode-specific:
- Never show `docs/milestone2/sample-run/retrieve-output.json` raw: its line 3 carries a real KB id. Re-type the
  trimmed envelope from it with `"<KB_ID>"`, and say so in SOURCES.
- Never show the M3 screenshot `docs/milestone3/screenshots/deployed-service-curl.png` (the hostname).
- Never fetch the API key (no `get-secret-value`), even to make `just ui-cloud` "fail properly".
- Never show production names from `docs/milestone3/iam/as-built/policy-simulation-2026-11-11.md`; the glass wall's
  right side says only "production".
- Don't say "the same question in October" (it was JACC), "15 seconds" (until L6), "Kubernetes in M3", "only
  retrieve ever ran on AWS" without "as a service", "serve one program" ("program" means MLTSS, JACC, …), or that
  the October CLI was a "server".
- Don't show the CI run page URL from `docs/milestone4/ci/README.md:5` (private repo link).
- Don't show per-job CI test counts from the first run next to today's counts (7 vs 11 system tests); E11 explains.
- Don't attribute M4 work by the README's owner column alone; where the episode mentions authors, use git authorship
  and say so (`history` §2).

## Notes for script and scene authors

- Every scene ends with the ribbon cursor where the scene's story is (S01 11-26 → 11-30; S02 jumps 10-20, 11-11,
  11-23; S04 sweeps 09-29 → 12-01; S05 flashback 11-15). The ribbon is in ET; UTC times stay in SOURCES. This is how the viewer always knows "which
  milestone".
- Say "M two" etc. in narration; on screen "M2". Numbers as words in SAY lines ("twenty-one thousand one hundred
  fifty-four" only once; afterwards "about twenty-one thousand").
- The authorship framing ("you shipped this") appears exactly twice: S04 (the layer-4 commits git attributes to her,
  with the `git log --format='%h %an %s'` line on screen) and S08 (Milestone 4 itself). Never for M3. Phrasing is
  Conny's decision (open question 4).
- The JSON envelopes: monospace, ≤ 12 lines each, `…` for trimmed text; align common keys across the three.
- Course-version tags appear only while the idea is on screen, GREY, top right.
- Reuse kit helpers: `laptop()`, `system_map()`, `terminal()`, `source_tag()`, `what_is()` (for the glossary cards in
  S03, S05 and S08). New helpers come from the season toolkit PR only.

## Open questions (for Conny, asked once, together)

1. **Ponder density.** Now five timed ponders (one per ~4 min), within the season's "3–5 per episode" rule; the
   earlier draft had six. A sixth (the M3 `x-api-key` question) is written up under the ponder table if she wants it.
2. **Season decisions** from the season plan, all needed before E0's script: approve the 13-episode season or start
   with the M4 fast track; the colour additions and speed 0.9; the CAPTURED LIVE tag and which captures she will run
   (for E0: L-H1, L6, L3 free; A1, A7 free and read-only; A8 fractions of a cent); whether to ask Nadir for a Cost
   Explorer view (not needed for E0).
3. **The October envelope.** Show the JACC envelope as is (recommended, honest), or run a new M2-era MLTSS query
   (impossible without checking out `f2b9f1e` and calling Bedrock; also no longer "October").
4. **Authorship on camera.** "You shipped this" vs "the work recorded under your objectives". The "Claude" commits
   (33 on `milestone4`, 34 across all branches, MEASURED `git shortlog -sn b75a300`: 7 on 11-06, 7 on 11-11, 16 on
   11-12, 3 on 11-19 (the M4 plan docs); none 11-20 → 11-28, so none in the M4 coding window) are INFERRED to be her
   agent sessions; capture G2 (`gh api …/pulls/3 --jq .user.login`)
   settles it. E0 can avoid names entirely if she prefers.
5. **Season 1 E0**: annotate its stale scenes with a pinned comment and description note (recommended), or re-render.
6. **The CareOneX logo**: keep out (default) or ask the team.
7. **Release timing**: E0 cannot be rendered before the M4 deadline (12-01 22:00 ET); should its script wait for the
   M4 hand-in so that S01's "dead link" can be updated if the team fixes the README (the hook would then become "the
   README *used* to…")? Recommendation: keep the hook; it is history either way, and add a `live:` note.

`live:` (refresh before the final render): README lines 335/344/351 still stale? (hook wording) · ECS service still
absent (A7) · CI green on the final M4 hash (G1) · `just demo` cold/warm time (L6) · any M5 recreation of the
service (would change S05's flashback into "came back on …").
