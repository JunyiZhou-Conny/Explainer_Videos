# CareOneX S2 E0 · Which milestone is which? The map of CareOneX — script & visual plan (v1)

Series: *CareOneX*, season 2 (`videos/careonex-series/SEASON2.md`). The design is `BRIEF.md` (binding; every
fact below rests on its conflict table and SOURCES). Facts are the CareOneX repo, branch `milestone4` @ `b75a300`
(2026-11-28), re-checked for the brief on 2026-11-30.

Audience: Conny (Junyi) first: knows RAG deeply (chunking, embeddings, the Bedrock Knowledge Base, top-k) and the
AC215 lectures; the infrastructure, the AWS side and "frontend vs backend" are murky. Then any teammate or public
viewer who knows Python and RAG. Goal: after E0 she can name the four layers and their dates, say where code runs in
Milestone 4, read the code treemap, give the graded answer to her own hypothesis, name what M4 hands in, and pick the
right episode for any question. **A map, not a lesson**: each scene ends with GREY "see E*n*" chips.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, over a quiet music bed) and shown as subtitles
(Chinese above, English below).

Conventions
- `SAY:` lines are spoken verbatim and become the subtitles. Plain spoken English: no backticks, no symbols, no
  parentheses, no abbreviations with dots. Numbers that matter are written as words; dates as words ("November
  eleventh"); milestones as "Milestone two" (on screen: M2). Commit hashes are never read. "Nova 2.5" is said "Nova
  two point five" (a spoken decimal splits the phonemizer). The word "CareOneX" is never spoken (not in the lexicon);
  "program" always means MLTSS, JACC and the other NJ programs.
- Every spoken sentence starts with a capital letter or a digit (`explainer.voice.split_sentences` splits only
  there; the same split drives subtitle cues and the Chinese alignment).
- `SHOW:` lines describe what is on screen during the following `SAY:` line, and what moves.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Five in the video.
- Tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE) · CAPTURED LIVE (none captured yet for this cut).
- Placeholders, never real values: `<SERVICE_URL>`, `<KB_ID>`, `<TEAM_ACCOUNT_ID>`. The running question, always the
  same characters on screen: `{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}`.
- Colours (BRIEF "Colours"): our containers BLUE · library inside a container lighter BLUE · stored data GREEN · AWS
  ORANGE · URLs/ports/request arrows PINK · the question YELLOW · money GOLD · fakes dashed with tag FAKE · stale /
  deleted RED · INFERRED PURPLE · GitHub runner WHITE outline · laptop GREY.
- Ribbon (`CalendarRibbon`, ET dates 09-29 → 12-01) at the bottom whenever a date matters; its cursor ends each scene
  where the scene's story is (S01 11-30; S02 10-20 / 11-11 / 11-23; S04 sweeps 09-29 → 12-01; S05 flashback 11-15).

---

## S01 · The dead link — `s01_dead_link.py` · `DeadLink`

SHOW: Cold open, no ribbon. A GREY terminal-style panel headed `README.md · lines 333–351` draws; the "Call the API"
table, trimmed to `| Base URL | https://<SERVICE_URL> |` and the line "The service stays up until Milestone 3 is
graded." The PINK URL label lifts off the table and floats right to an empty dashed ORANGE outline (where a server
was). Tag READ IN CODE. GREY course tag top right: "Course version: AC215 L1, 03:34–05:57 (Renting a computer: the VM)".
SAY: Our team's README still tells a teaching fellow how to call our API in the cloud. It gives a base address, hidden here as service URL, and one promise: the service stays up until Milestone three is graded. Follow that address, and you find an empty space where a server used to be.

SHOW: Terminal: `conny@laptop:~/AC215_CareOneX$ just ui-cloud`; output line (`docker-compose.cloud.yml:10`):
`… export CAREONEX_RETRIEVE_API_KEY first (see docker-compose.cloud.yml)`. RED stamp "stopped". Then a quote card
`README.md · 186–188`: "…the team deletes it after Milestone 3 is graded, to stop its hourly cost … and from then on
they fail to connect." Tag READ IN CODE.
SAY: Try the recipe that points our page at that service: just U I cloud. It stops before it starts, because the API key is not in the shell. And even with the key, the README itself says what comes next: the team deletes the service after Milestone three, and from then on, requests fail to connect.

SHOW: A GOLD taxi meter on the dashed outline runs fast-forward from 11-11 to 11-26, then stops: "≈ $6 / day" (TEAM
NOTES, `deploy/retrieve/README.md:69-72`). RED stamp "deleted 11-26" (TEAM NOTES). The L1 course tag stays.
SAY: The cloud is simply someone else's computer, rented by the hour. We rented one from November eleventh to November twenty-sixth, at about six dollars a day, to run one of our services, called retrieve. Then we gave it back, so the link goes nowhere.

SHOW: Split screen, right half: a second terminal, `git clone …` then `just demo`; two BLUE boxes `retrieve` and `web`
fill and turn "healthy". A GREY browser drawing opens `localhost:8765` with the badge "Mock mode · no AWS"
(`src/web/index.html:23`). Tag READ IN CODE; small PURPLE INFERRED tag: "a few minutes the first time, seconds after"
(no measured time on screen).
SAY: And yet, on a laptop that has never seen AWS, clone the repository and type just demo. Two containers, retrieve and web, report healthy, and a browser page opens with a working voice agent and a small badge: Mock mode, no AWS. The first run takes a few minutes to build; after that, seconds.

SHOW: The 10 s legend card: five tags in a row, READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE) ·
CAPTURED LIVE (date, redacted). One line beneath: "this repository is public: the old host, the knowledge base and
the account stay placeholders: `<SERVICE_URL>`, `<KB_ID>`, `<TEAM_ACCOUNT_ID>`."
SAY: One note before we go on: the labels on every claim. Read in code, team notes, measured, inferred for our own guesses, and captured live for real outputs with the ids masked. The repository is public, so the old address, the knowledge base and the account number always appear as placeholders.

SHOW: Both halves shrink side by side (dead outline left, healthy laptop right). The question types in YELLOW:
"So what, exactly, is 'the app', and where does it run?" Chips bottom right: see E8 · E6 · E12.
SAY: So the thing we call the app cannot simply be the thing in the cloud. What exactly is the app, and where does it run? In this episode, we draw the map.
PONDER(8 s, "just demo works with no AWS account.\nSo what did it replace?")

SHOW: The healthy laptop again: two DASHED twins with tag FAKE appear behind the same PINK doors: "scripted caller"
(beside `web`) and "14 bundled passages" (beside `retrieve`); the real page and containers stay solid.
SAY: It replaces the two pieces of Amazon we call: the voice model, and the search over our library. A scripted caller and fourteen bundled passages stand in for them, behind the same doors. The page and the two containers are the real ones.

---

## S02 · One request, three milestones — `s02_envelopes.py` · `ThreeEnvelopes`

SHOW: The ribbon draws (first time) with three envelope pins: 10-20 (M2), 11-11 (M3), 11-23 → today (M4).
SAY: Here is a puzzle. The same kind of question has been answered by three different apps, at three points in time. Each answer came back in the same kind of envelope: a small piece of JSON.

SHOW: Ribbon cursor 10-20. The M2 envelope opens. Header: `careonex-retrieve query "What is the income limit for the
JACC program?" --program JACC --top-k 3`. JSON (re-typed, trimmed, ≤ 12 lines): `"query": "What is the income limit
for the JACC program?"`, `"knowledge_base_id": "<KB_ID>"`, `"filter": {"orAll": [ … "JACC" … ]}`, `"top_k": 3`,
`"latency_ms": 1193`, `"passages": [ …3… ]`, `"search_mode": "baseline"`; dimmed with "retired later":
`planning_latency_ms`, `parent_fetch_latency_ms`, `expansion_status`; a dotted empty slot "rerank_* · not born yet".
Writer below: GREY laptop with a CLI prompt. Tags TEAM NOTES + MEASURED.
SAY: October twentieth, the evening Milestone two was handed in. A laptop asked the real library directly, through a command line tool: no server, no HTTP. To be honest, that day's test asked about the JACC program, not MLTSS. It got three passages back in about twelve hundred milliseconds. Notice what is missing: there are no rerank fields at all, because nobody had built the reranker yet. And three of these October fields will later be retired.

SHOW: Cursor 11-11. The M3 envelope: a padlock and the PINK `x-api-key` header on its flap. Header: `curl -s
"$URL/retrieve" -H "x-api-key: …" -d '{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}'`.
JSON: `"knowledge_base_id": "<KB_ID>"`, `"latency_ms": 412`, a passage `"rerank_score": 3.90…` with "…higher than
$2,982 per month in 2026…", `"rerank_mode": "cross_encoder"`, `"rerank_status": "used"`, `"rerank_latency_ms": 545`;
the three rerank fields glow. Writer: BLUE `retrieve` in a dashed ORANGE FARGATE TASK behind a padlock. The YELLOW
question token appears for the first time. Tag TEAM NOTES (`src/retrieve/API.md:197-243`).
SAY: November eleventh, Milestone three. Now the question is the one this episode follows: what is the income limit for MLTSS in New Jersey? It travels over HTTPS to a rented machine in AWS, with a secret key in the header. The answer carries new fields: rerank status, used, and five hundred and forty-five milliseconds of reranking. A small model we trained has re-ordered the passages.

SHOW: Cursor 11-23 → 11-30. The M4 envelope: the same body to `http://localhost:8080/retrieve` after `just demo`.
JSON: `"knowledge_base_id": "mock"`, `"latency_ms": 0`, `"rerank_mode": "none"`, `"rerank_status": "not_requested"`,
five passages, top "NJ home-care program limits 2026 (curated summary)", score 0.733, "…Income limit 2026: $2,982 per
month for a single applicant…" ($2,982 in YELLOW). Under it a GREEN file `mock_corpus.json` with a "14" badge.
Quote card `mock.py · 1–4`: "…a real RetrievalResult … exactly the fields of a Bedrock-backed answer; only the
ranking differs (keyword overlap instead of vector search)." Writer: dashed FAKE `retrieve` on a GREY laptop. Tags
READ IN CODE + MEASURED.
SAY: Today, Milestone four. After just demo, the same body goes to retrieve on the laptop. The knowledge base id reads mock, and the answer comes from fourteen passages in one JSON file. The top passage still says two thousand, nine hundred and eighty-two dollars a month for a single applicant. The code explains why this is fair: the response is a real retrieval result, with exactly the fields of a Bedrock answer; only the ranking differs.

SHOW: The three `latency_ms` values grey out together; footnote: "`latency_ms` = the search only; the M3 rerank added
545 ms on top; mock's 0 means no network at all. Not a speed race." READ IN CODE `retriever.py:66`.
SAY: Do not read the three latency numbers as a race. They time the search alone, reranking is counted separately, and the mock's zero means no network at all.

SHOW: The three envelopes slide together; the common keys (`query`, `top_k`, `latency_ms`, `passages`) align in one
WHITE band labelled "the contract". Then one BLUE box `RetrievalResult.as_dict()` with three PINK ways in: CLI (M2) ·
`POST /retrieve` over HTTPS (M3) · mock (M4). Caption: "the contract is this dictionary; HTTP is just one way in
(E1)." Chips: see E4 · E9 · E6 · E1.
SAY: Line the three envelopes up, and the shared fields form a band: query, top k, latency, passages. That band is the contract. All three writers hand back the same kind of Python result, turned into a dictionary. The command line, the HTTPS route and the mock are just three ways in. What changed most is not the envelope, but who writes it, and where.
PONDER(8 s, "Cover the date. Which fields tell you\nwhether the trained reranker ran,\nand whether AWS was involved at all?")

SHOW: The three envelopes again; `rerank_status` highlighted across them (absent → "used" → "not_requested"), then
`knowledge_base_id` ("<KB_ID>" · "<KB_ID>" · "mock"), then `latency_ms: 0` with a small "bonus" label.
SAY: Two fields give it away. Rerank status goes from missing, to used, to not requested. And the knowledge base id is either the real one, hidden here, or the word mock. A latency of zero is a bonus clue.

---

## S03 · Two halves, then a third — `s03_halves.py` · `TwoHalves`

SHOW: A WHITE family figure, a clock at 9 pm, a speech bubble "Mom needs help at home"; a phone with "offices open
at 9 am" that fades. Then a BLUE agent answering, with a GREEN "approved documents" stack and a "callback request"
note. TEAM NOTES (`docs/milestone4/design.md:7-13`).
SAY: Why does any of this exist? It is nine in the evening, and a family realises that Mom needs help at home. The offices are closed until morning. Our agent answers that call now, from approved documents only, and takes a request for a call back.

SHOW: The kit's `system_map()` builds in two halves, numbers updated: top "1 · build the library" (six BLUE pipeline
containers passing GREEN files through S3 prefixes → Knowledge Base; source list "25 public docs", MEASURED); bottom
"2 · answer a caller" (browser → `web` with the nested LIBRARY "voice agent" → Nova 2.5 Sonic → tool
`lookup_program_info` → `retrieve` → KB). Tag READ IN CODE on the labels.
SAY: Season one drew the system in two halves. One builds the library: six pipeline steps turn a list of twenty-five public documents into a searchable knowledge base. The other answers a caller: the browser, the voice agent, Amazon's Nova voice model, and a lookup in retrieve.

SHOW: A third band slides in beneath: "3 · measure and improve" (GREY-BLUE: evaluation sets, the reranker, the
validation runs). Then a small GREY card: "two things called 'pipeline': the data pipeline (six containers that build
the library, laptop → S3, M2) and SageMaker Pipelines (the training recipe, on AWS, M3)." Chips: see E2 · E7.
SAY: Later, a third half grew beneath them: measure and improve, with the evaluation sets and the reranker. One warning about a word. The data pipeline is those six containers that build the library. SageMaker Pipelines, in Milestone three, is something else: a training recipe on AWS. Now let us stack all of this in time.

---

## S04 · A cake in four layers — `s04_cake.py` · `LayerCake`

SHOW: A dashed ORANGE building "one AWS account" with a vertical glass wall: left `ac215-*` (ours, bright), right
"production" (greyed, no other label). One line: "permission set `AC215`: one rulebook saying what our logins may
touch." TEAM NOTES.
SAY: Start with the account. One AWS account holds two tenants behind a glass wall: Nadir's real production on one side, and on the other our course project, whose names start with ac215. One rulebook, the permission set, says what our logins may touch.

SHOW: The building shrinks to the left edge as the staircase's wall; the ribbon draws along the bottom (ticks at
Mondays, flags 09-29 · 10-04 · 10-19 · 11-11 · 11-26; bands M2 → tip 10-20, M3 11-04 → 11-12, M4 11-19 → 12-01).
Layer 1 (ORANGE outline, "The account") slides in from 09-29 to the right edge: Identity Center "our team's sign-in
door" · `AC215` permission set "one rulebook for our logins" · Nova 2 Sonic "the voice that listens and speaks" ·
"Bedrock budget $30/month". Rung 1 "09-29 · Nova only". Quote `TEAM_SETUP.md:5,7`. TEAM NOTES.
SAY: Layer one, September twenty-ninth: the account side is done. Our sign-in door, the rulebook, and permission to call exactly one model, Nova two Sonic. This layer is still there today.

SHOW: Layer 2 (BLUE + GREEN, "The library and the app") slides in from 10-03 to the right edge: S3 "folders for our
documents", S3 Vectors + Titan "the library's index", Knowledge Base "search desk over the library"; six pipeline
containers, `retrieve`, the voice agent, the page `web`. Rung 2 "10-03 · + ac215-* S3, S3 Vectors, KB". Flag 10-04
first commit; burst flag 10-19 ("src/ layout · src/web · first CI file"). Rung 3 "10-20 · benchmark models by ARN".
Stamp M2. Small PURPLE INFERRED tag at the layer's left edge: "code existed before git: the first commit added 7,903
lines at once". Chips: see E2.
SAY: Layer two is the library and the app, built in October for Milestone two. On October third, the rulebook widened to S3, S3 Vectors and the knowledge base. The first commit lands on October fourth, and on October nineteenth the repository gets its shape: the source folder, the browser page, and a first CI file. Milestone two is a layer of code.

SHOW: Layer 3 ("Cloud training and compute", ORANGE + BLUE-in-dashed-ORANGE) slides in over 11-04 → 11-12:
SageMaker "rented GPU for training", SageMaker Pipelines "the training recipe, step by step", ECR "shelf for our
images", ECS Express on Fargate "rented computer that ran retrieve", load balancer + HTTPS "receptionist with a
padlocked address", Secrets Manager "locker for the API key", CloudWatch + SNS "diary, alarm, e-mail". Rung 4 "11-04
· + SageMaker, ECR"; rung 5 "11-11 · + ECS, logs, alarms, dashboards, secrets, SNS, schedules". A sixth rung "4 ×
FullAccess (account-wide)" draws and is struck through in RED: "declined: would reach production" (quote
`TEAM_SETUP.md:54-56`). Stamp M3. PURPLE INFERRED tag: "deploy runbook written in agent sessions". GREY course tag:
"Course version: AC215 L1 (the VM)". TEAM NOTES.
SAY: Layer three is cloud training and compute, for Milestone three, in November. Each new kind of AWS thing needed a new permission, so the rulebook climbs like a staircase: SageMaker and the image shelf on November fourth, then the service, logs, alarms and secrets on November eleventh. Once, a much wider permission was asked for and declined, because it would have reached production next door. Milestone three is a layer of rented machines, planned under your objective; as far as we can tell, its deploy runbook was written in agent sessions.

SHOW: Cursor jumps to 11-26: only the ECS Express service, its Fargate task and the load balancer turn dashed with a
RED stamp "deleted 11-26"; ECR, Secrets Manager and CloudWatch/SNS stay solid but grey, with a GOLD tag "still here,
≈ $1–2/month (INFERRED) → E10"; the training half stays solid. Chips: see E7 · E8 · E10.
SAY: On November twenty-sixth, its serving part was given back. The shelf, the locker and the alarms are still there, for a dollar or two a month.

SHOW: Layer 4 (BLUE + WHITE, "Packaging and proof") slides in over 11-19 → 11-28: Compose profiles · `just up` /
`just demo` · mock mode · the finished page · `ci.yml` · three test levels · `design.md`. Stamp M4. Under the layer, a
one-line terminal: `git log --format='%h %an %s'` for `3fa3d40`, `49d9253`, `cabdaab`, `efe1057`, the author column
mapped to "Junyi (Conny)" (MEASURED). No new ORANGE box in this layer.
SAY: Layer four, Milestone four, is packaging and proof. Compose profiles, one command to start, mock mode, continuous integration, three levels of tests, and a design document, with no new AWS at all. Now look at whose name git records on the profiles, the local-only ports, mock mode and the CI file. You shipped this, and this is the map of it.

SHOW: A ghost layer 5, GREY dashed, above the cake past 12-01: "M5: the whole app in the cloud, deploy-on-merge"
(TEAM NOTES `design.md:767-772`). Cursor at 11-30. Chips: see E5 · E12.
SAY: Above it waits a ghost layer: Milestone five, the whole app in the cloud, deployed on every merge.

---

## S05 · Three places code runs — `s05_places.py` · `ThreePlaces`

SHOW: The fixed layout builds: GREY laptop left, dashed ORANGE account building right (glass wall), WHITE GitHub
runner outline bottom centre (empty for now). Inside the laptop: a browser window, BLUE `web` with a nested lighter
BLUE LIBRARY "voice agent", BLUE `retrieve`; two PINK doors on the laptop's edge `127.0.0.1:8765` and
`127.0.0.1:8080`. Quote `docker-compose.yml:101-104, 155`. Tag READ IN CODE; MEASURED chip "`docker compose config
--services` → retrieve, web".
SAY: So where does code run in Milestone four? In three places. First, the laptop. Our own code runs there as two containers, retrieve and web, each behind a door that only the laptop itself can reach: port eighty-seven sixty-five for the page, port eighty eighty for retrieve. The voice agent is not a separate service. It is a library inside web.

SHOW: Two inner PINK arrows: browser ⇄ `web` as a held-open double line `/ws/voice` ("WebSocket: audio up, audio and
notes down"); `web` (voice agent) → `retrieve` as one out-and-back arrow `POST /retrieve · http://retrieve:8080`, the
YELLOW question riding it. Caption: "frontend = the page in your browser (`index.html`, `app.js`); backend = `web`'s
`server.py` plus the voice library, and `retrieve`." Chips: see E1 · E3 · E4.
SAY: Two arrows join them. The browser keeps a WebSocket open to web, a phone line where audio goes up, and audio and notes come down. When the caller asks about a program, the voice agent sends a plain HTTP request to retrieve, inside the laptop. The page in your browser is the frontend. Web, with the voice library inside, and retrieve, are the backend.

SHOW: A WHITE card: "Our 'microservices': 2 long-running services (retrieve, web) · 6 one-shot pipeline jobs · 1
smoke test = 9 Compose services from 8 images; `just up` starts 2; 1 ever ran on AWS." MEASURED / TEAM NOTES. A dimmed
drawer at the laptop's bottom: "pipeline profile: 6 one-shot jobs, run by hand → S3 → KB ingestion". GREY course
tag: "Course version: AC215 L2, 01:22–03:16 (Image, layer, container, registry)". Chips: see E6 · E8.
SAY: Those two are our microservices. Six more containers, the pipeline jobs, run once, by hand, to build the library, and a smoke test makes nine in all. A container is a sealed lunch box of a program; episode six opens it.

SHOW: PINK arrows outward, each labelled with the file that makes the call: `web → Nova 2.5 Sonic` (thick double line,
"a phone line", `session.py:63`); `retrieve → Knowledge Base` (`app.py:61`); `retrieve → S3` thin ("which KB",
`config.py:37-46`); `→ STS` twice (`justfile:14`; `config.py:26-28`). Each ORANGE box keeps its subtitle: Nova "the
voice that listens and speaks", Knowledge Base "search desk over the library", S3 "folders for our documents", STS
"the who-am-I desk". READ IN CODE.
SAY: Second place: AWS. Here runs Amazon's code, not ours, and we pay per call. Web holds a phone line to Nova two point five Sonic, the voice that listens and speaks. Retrieve asks the knowledge base to search, and reads from S3 which knowledge base to use. And STS, the who am I desk, checks who we are.
PONDER(8 s, "The cloud service is gone.\nIn the normal start, just up,\nwhich AWS services are still called?")

SHOW: The four ORANGE boxes pulse in turn as named: Nova + Knowledge Base under one "Bedrock" bracket (Titan inside
the KB), S3, STS. A small line: "`just demo` calls none of them."
SAY: You have already met all four. Bedrock, for the Nova voice and for the knowledge base search, which embeds the question with Titan. S3, for the name of the knowledge base. And STS, for who am I. Just demo calls none of them.

SHOW: Toggle 1, `just demo`: every outward arrow fades; `retrieve` and `web` get dashed FAKE twins ("14-passage JSON",
"scripted caller"); the account building dims entirely. Badge "Mock mode · no AWS".
SAY: Switch to just demo, and every arrow out of the laptop goes dark. Fakes take the place of Nova and the knowledge base, behind the same doors, so a stranger or a robot can run the app with no account.

SHOW: Toggle 2, the M3 flashback: GREY sepia tint, ribbon cursor jumps to 11-15. A BLUE `retrieve` in a dashed
ORANGE FARGATE TASK appears inside the account behind an ORANGE load balancer with a padlock and the PINK label
`https://<SERVICE_URL>`; the laptop's `retrieve` dims and `web`'s arrow re-routes to the cloud. Quote
`express-service.json`: `"healthCheckPath": "/health"`, `"image": "<TEAM_ACCOUNT_ID>.dkr.ecr…/ac215-retrieve:<IMAGE_TAG>"`,
`"cpu": "4096"`, `"memory": "8192"`, `"minTaskCount": 1, "maxTaskCount": 1`. A small GPU icon blinks inside the
account: "training job, 319 s, ≈ $0.07 · 3 SageMaker Pipelines runs on 11-11" (TEAM NOTES). Then the RED stamp
"deleted 11-26"; the task fades to a dashed outline; cursor back to 11-30. Chips: see E8 · E9.
SAY: Now rewind to mid November. For fifteen days, retrieve also ran inside AWS: one copy, on a rented computer with four virtual CPUs, behind a padlocked address. That is the only service of ours that ever lived there; the voice agent never left the web container. Our training code visited a handful of times, for minutes each, and one graded training job cost about seven cents. Then, on November twenty-sixth, the service was deleted.

SHOW: Toggle 3, a push: a commit dot flies from the laptop to the runner; the runner box draws itself with a RED bar
"no AWS credentials" along its top edge (quote `ci.yml:1-3`); six job chips run with one-line captions, each a WHITE
tick: lint "style rules, ruff + ESLint" · unit "one function, e.g. build_filter" · coverage "how much code the unit
tests touched" · integration "real retrieve over HTTP, fake Bedrock" · build "all 8 images build" · system "a real
browser clicks the mock page". Note "14 checks, 3 min 20 s, first run 11-26" (TEAM NOTES). The runner is thrown away;
no arrow ever reaches the account. GREY course tag "Course version: AC215 L21, 03:24–05:21 (The CI loop and the
workflow file)". Chips: see E11.
SAY: Third place: GitHub's machines. Every push borrows a fresh computer that checks the style, runs the unit tests, measures coverage, tests retrieve over real HTTP with a fake Bedrock, builds all eight images, and clicks through the mock page in a real browser. No job has AWS credentials. When it finishes, the machine is thrown away.

SHOW: The three places side by side with one caption each: laptop "our code, for real" · AWS "Amazon's code, per
call" · GitHub "our code, only to check it". Ribbon cursor 11-30.
SAY: So our code runs for real on the laptop, Amazon's code runs per call in AWS, and our code runs again on GitHub, only to check it. So the containers, which your guess filed under the cloud episode, are partly Milestone four.

---

## S06 · 21,154 lines at a glance — `s06_treemap.py` · `CodeTreemap`

SHOW: A fixed rectangle; tiles fall into place, area ∝ code lines, numbers in monospace: evaluation 5,912 · voice
3,403 · reranker 3,168 · retrieve 3,155 · chunk 1,414 · docs 982 · web 835 · data 776 · extract 681 · validate 472 ·
kb-sync 330 · root 26. Total **21,154**. Footnote: "`.py .js .mjs .html .css` in `git ls-files`; tests = `test/`,
`tests/`, `test_*.py`, `conftest.py`". Tag MEASURED.
SAY: How much code is all this? Count every Python, JavaScript, HTML and CSS file in the repository, with the tests set aside: twenty-one thousand, one hundred and fifty-four lines. Each tile here is one folder, sized by its lines.

SHOW: Tiles colour by job: live call BLUE (web, voice, retrieve, the last split 55 / 27 / 18 % production /
experiments / evaluation, the last two dimmed); build the library GREEN (chunk, data, extract, validate, kb-sync);
measure and improve GREY-BLUE (evaluation, reranker); GREY docs ("one saved web page") and root.
SAY: Now colour them by job. Blue tiles run during a call: the page, the voice agent and retrieve. Green tiles build the library. Grey blue tiles measure and improve it: evaluation, the biggest folder of all, and the reranker's training folder. Two small grey tiles are a saved web page and some config.

SHOW: The YELLOW token traces the live path: `src/web/static/app.js` → `/ws/voice` in `src/web/server.py` →
`src/voice` → out to Nova and back → `knowledge/retrieval.py` → `src/retrieve` production. A counter climbs to
"≈ 6,000 / 21,154 ≈ 28 %" (835 + 3,403 + 1,733 = 5,971) with a PURPLE INFERRED tag "an upper bound: not every voice
line runs on a call". Chips: see E3 · E4.
SAY: Follow one question through the code: from the page, over the WebSocket into web, through the voice agent, out to Nova and back, then into retrieve. Add up those tiles and you get about six thousand lines, roughly twenty-eight percent. That is an upper bound, and our own estimate: not every line in the voice folder runs on a call.

SHOW: The hatched test strips beside each tile light up together: "12,331 lines of tests"; the thin `tests/` strip
(integration + system, 578) highlighted as part of that total, not added to it. A small card on kb-sync: "618 test
lines · 330 code lines". MEASURED. Chips: see E11.
SAY: Beside each tile, the hatched strip is its tests. There are twelve thousand, three hundred and thirty-one lines of them, more than half as much as the code. The small sync step even has more test lines than code.

SHOW: A teaser card: "When, why, by whom? → E2" with the 10-19 burst flag. Chips: see E2 · E7.
SAY: So most of our code never talks to a caller. It builds the library once, or it measures and improves it. That is normal for a machine learning system. Whenever a later episode opens a file, place it on this map first; episode two walks every folder.

---

## S07 · Then vs now — `s07_then_now.py` · `ThenVsNow`

SHOW: Left half: a GREY sepia redraw of season 1 E0's two-terminal picture, dated 10-10. Right half: today's
`ThreePlaces` laptop in miniature.
SAY: Season one described this project on October tenth, and it was right about its day. Since then, three facts have changed how the app runs, and each one is a single commit.

SHOW: RED pill 1 slides in with its date, 10-19: "laptop microphone, `uv run … --extra mic` → browser microphone over
`web`" (READ IN CODE git: "host launch scripts dropped (everything runs in the container)").
SAY: On October nineteenth, the laptop microphone gave way to the browser's, with everything running in containers.

SHOW: RED pill 2, 10-20: "Nova 2 Sonic → Nova 2.5 Sonic" (`config.py:6-8`, READ IN CODE).
SAY: On October twentieth, the default voice model moved from Nova two Sonic to Nova two point five.

SHOW: RED pill 3, 11-23: `"8080:8080"` → `"127.0.0.1:8080:8080"` (READ IN CODE). Then, beside it, a masked ARN
`arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-EcsTaskRole` with a small "placeholder: public repo" note. Chips: see E3 ·
E1.
SAY: And on November twenty-third, retrieve stopped listening on every network, and now answers only the laptop itself. When you see a placeholder like team account id, that is deliberate, because the repository is public.
PONDER(8 s, "Season 1 ran the voice agent with\nuv run … --extra mic on the laptop.\nWhere does it run now?")

SHOW: The right-hand laptop: the voice agent glows inside `web`; a PINK double line from the browser's microphone to
`web`. "Still on the laptop · never on AWS".
SAY: Inside the web container, as a library. The microphone is the browser's, and the sound travels over a WebSocket. It is still on the laptop, and never on AWS.

---

## S08 · Your guess, graded — `s08_graded.py` · `HypothesisTable`

SHOW: Conny's sentence types at the top in her lane colour (#9FB4FF): "Episode 1 (cloud infra) seems to be
Milestone 3; episode 2 (how the app runs) seems to be Milestone 2."
SAY: Now your own guess: episode one, the cloud infrastructure, seems to be Milestone three, and episode two, how the app runs, seems to be Milestone two. Let us grade it, topic by topic.

SHOW: The table, one row per topic; each verdict flips from a grey "?" to GREEN "right", amber "partly" or RED "no
milestone", with milestone chips: ECR, ECS, Fargate, load balancer, HTTPS, secrets, CloudWatch, SageMaker → right
(M3; service deleted 11-26) · pipeline, retrieve, voice agent, page, WebSocket bridge → right (M2) · AWS account,
sign-in, permission set → partly (09-29, widened 4×) · S3, S3 Vectors, KB, Titan, Nova → partly (before/during M2) ·
Docker, containers, Compose → partly (M2, reworked M4) · CI/CD → partly (CI M2 tiny, M4 real; no CD) · tests →
partly (M4) · Kubernetes → no milestone · API key, reranker in retrieve → "M3 stamp on M2 code" · typed questions,
mock mode, one command → "M4 stamp on M2 code".
SAY: The rented machinery, the image shelf, the service, the load balancer, the secrets and SageMaker: right, all Milestone three. The pipeline, retrieve, the voice agent and the page: right, Milestone two. The account and the Bedrock pieces: partly, because they are older than Milestone two. Docker, continuous integration and the tests: partly, because they were born early but finished in Milestone four. And Kubernetes: no milestone at all.

SHOW: Verdict banner "mostly right". Four WHITE cards flip over one by one: (1) only the cloud *compute* is M3; the
AWS foundations are older than M2 · (2) CI and testing are M4, and not cloud: GitHub's machines, no AWS keys, no CD ·
(3) "how the app runs" = M2 at the core, with M3 and M4 stamps · (4) some topics belong to no milestone.
SAY: So you were mostly right, with four corrections. One: only the cloud compute is Milestone three; the AWS foundations came first. Two: CI and testing are Milestone four, and they are not cloud, because they run on GitHub's machines with no AWS keys. Three: how the app runs is Milestone two at its core, with stamps from three and four. Four: some of your topics belong to no milestone at all.

SHOW: Card 4 expands: "No Kubernetes: `git grep -I -i -c -E 'kubernetes|kubectl|\beks\b|\bhelm\b'` → no output
(MEASURED). In M3, ECS Express kept one copy running instead. E8." Below: "No infrastructure-as-code: AWS CLI + one
JSON file" · "No CD: deploy-on-merge is M5". GREY course tag "Course version: AC215 L22, 01:29–03:05 (From one box to
a fleet)".
SAY: A search for Kubernetes across the whole repository finds nothing. In Milestone three, ECS Express kept one copy running instead. We wrote no infrastructure as code: the deploy was the AWS command line and one JSON file. And there is no continuous deployment.

SHOW: The missing piece: quote card `docs/milestone4/team-tasks/README.md · 6–9`: "Milestone 4 is about the whole
application on a laptop: a user-facing frontend wired to the API, started with one command, checked by CI on every
push, with unit, integration and system tests, a coverage report, and a design document that explains it. Cloud
deployment of the whole app and deploy-on-merge wait for Milestone 5." TEAM NOTES.
SAY: What your two episodes left out is Milestone four itself. It changes how the app is started, checked and explained, not what it does: the whole application on a laptop, started with one command, checked by CI on every push, with tests and a design document.

SHOW: Five WHITE deliverable cards, each with folder and a GREEN "done": 1 design document → `docs/milestone4/
design.md`, `wireframes/` · 2 frontend + one command → `src/web`, `docker-compose*.yml`, `justfile` · 3 CI →
`.github/workflows/ci.yml` · 4 tests, coverage ≥ 50 % → `src/*/tests`, `tests/` · 5 test docs → `docs/testing.md`.
A GREY card "team extra: recording (60–90 s real voice, open)" with a note "course asks for 'a screenshot or demo':
9 screenshots committed". Due "12-01 · 22:00 ET". Chips: see E11 · E12.
SAY: It hands in five things. The design document. The frontend wired to the API, with one command to start it. CI. Tests, with at least half the code covered. And the test documentation. One team extra is still open: a short recording of a real voice call. Much of this layer carries your name.
PONDER(8 s, "Your list said 'CI/CD'.\nWhich half do we have?")

SHOW: The CI card: a GREEN tick on "CI"; a GREY dashed "CD" with the `build` job's arrow stopping at a wall "images
built, never pushed"; a ghost M5 chip "deploy-on-merge".
SAY: Only CI. The build job builds the images but never pushes them, and nothing deploys on merge. That would need AWS credentials in CI, and it is planned for Milestone five.

---

## S09 · The route — `s09_route.py` · `RouteMap`

SHOW: The table collapses into a metro map; E0 is the shared start station. Arc A lights (BLUE line): E1 ports and
requests · E2 the 21,154 lines · E3 / E4 one spoken question in two parts; label "how the app runs · M2 + M3/M4
stamps". Each station carries its milestone chip and a one-word icon.
SAY: Here is where your two episodes went. Your episode two became arc A, how the app runs: the addresses and requests, a map of every folder, and one spoken question followed in two parts.

SHOW: Arc B lights (ORANGE line): E5 the badge · E6 one line of code into a container · E7 the training run · E8
ECR/ECS/Fargate and the Kubernetes we didn't use · E9 HTTPS and the key · E10 watched and billed; label "M1–M3
(+M2/M4 in E6)".
SAY: Your episode one became arc B, the cloud and the machinery: the sign-in badge, one line of code into a container, the training run, the shelf and the rented computer, HTTPS and the key, and finally what was watched and what was billed.

SHOW: Arc C peels off (WHITE line): E11 one push · E12 Milestone 4 decoded. E6 Part 2 is drawn as an interchange on
arcs B and C with an M4 chip.
SAY: Its testing half peeled off into arc C, for Milestone four: one push through CI, and Milestone four decoded. The second part of episode six, about running the containers, sits on both lines.

SHOW: Three dashed express lines draw on top with their lengths: M4 fast track (E0 → E6 Part 2 → E3 → E11 → E12,
≈ 2 h 10 min); "how the app runs" (E0 → E1 → E2 → E3 → E4); "the cloud" (E0 → E1 → E5 → E6 → E7 → E8 → E9 → E10).
The YELLOW token rides the M4 fast track once. Small card: "Milestone 4 is due 12-01, 22:00 ET" (TEAM NOTES).
SAY: Pick a track by the question you have right now. For Milestone four, take the fast track: this episode, then episode six part two, three, eleven and twelve, a little over two hours. To understand how the app runs, ride arc A. To understand the cloud, ride arc B.

---

## S10 · Recap — `s10_recap.py` · `Recap`

SHOW: The cake shrinks to the title-card ribbon it will be in every later episode; beside it the three-places map in
miniature, and the treemap as a thumbnail (lit on "≤ 28 %": web, voice and only the production slice of retrieve, as in
S06; retrieve's experiment and evaluation slices stay dim). Six short lines tick in: 4 layers · 3 places · ≤ 28 % on the call · 4
corrections · 5 hand-ins · 3 arcs.
SAY: To recap. Four layers: the account, the library and the app, cloud training and compute, then packaging and proof. Three places code runs: the laptop, AWS, and GitHub's machines. At most about twenty-eight percent of the code runs on a call, and probably less. Your guess, with four corrections. Five things to hand in, and three arcs to choose from.

SHOW: "Test yourself": the five recap questions from the BRIEF, one at a time, ~4 s each: (1) the four layers, their
milestones, one thing in each; (2) in M4, what runs on the laptop, on AWS, on GitHub, and whose code it is; (3) the
same body, three answers: what changed, what stayed; (4) what fraction runs while a caller waits, and the biggest
folder that never does; (5) one thing your hypothesis got right, two corrections, the five M4 hand-ins. End card:
`b75a300` small, "next: E1 · three addresses".
SAY: Before the next episode, test yourself. Pause on each question, and answer it out loud. If one of them stops you, the route map tells you which episode answers it.
