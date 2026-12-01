# CareOneX S2 E12 · Milestone 4 decoded — narration script & visual plan (v1)

Audience: Conny (knows RAG deeply, new to infrastructure), then any teammate before the M4 talk, then a
public viewer who knows Python and RAG. Goal (BRIEF "After E12"): say M4 in one sentence; map each
course deliverable to our artifact, its proof file and what was missing on 11-19; walk the design
document's 14 sections; answer ten TF questions in 30 seconds each; read any file with a four-step
routine; say how a submission is checked and what M5 inherits.

Source of truth: `BRIEF.md` (binding; every on-screen fact and its tag is in its SOURCES table). All
`path:line` refer to CareOneX `milestone4` @ `b75a300` (2026-11-28). Tags on screen: READ IN CODE ·
TEAM NOTES · MEASURED · INFERRED (PURPLE).

Conventions
- `SAY:` lines are spoken verbatim (Kokoro `af_heart`, 0.95×) and become the subtitles. Plain spoken
  English: no backticks, no symbols; paths said as words ("design dot m d"). Every sentence starts
  with a capital letter or a digit.
- `SHOW:` describes the picture during that SAY line. Keep it simple and clean: clear the stage
  between beats, fade everything out at the end of each scene.
- `PONDER(8 s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=8)`.
- Privacy (public repo): never the AWS account id, hostnames (write `<SERVICE_URL>`), KB ids, e-mail,
  GitHub handles (write `<owner>/AC215_CareOneX`), teammates' names in S05 (role labels only).
- Colours (BRIEF table): containers BLUE; AWS ORANGE (dashed = faked / not called / deleted); routes
  and ports PINK; the MLTSS question YELLOW; done cards WHITE with GREEN tick, open cards GREY (never
  RED); stale doc lines RED underline; plan-vs-git differences soft amber (YELLOW 60 %); Conny's own
  items `#9FB4FF`; M5 GREY dashed; INFERRED PURPLE; money GOLD.
- Parts: part 1 = S01–S06 (the stranger's path), part 2 = S07–S11 (the TF drill and what comes next).

---

## S01 · The graded first minutes — `s01_first_minutes.py` · `FirstMinutes`

SHOW: Pre-roll card "What a stranger needs installed": "Docker Desktop · Compose ≥ 2.24.4" and "`just`"
(small grey line: "or one raw `docker compose -f … -f … up --build --wait` line"). Tag READ IN CODE
(`README.md:80-81`). Then a GREY laptop frame with a terminal panel; three lines type themselves:
`git clone https://github.com/<owner>/AC215_CareOneX.git` · `cd AC215_CareOneX` · `just demo`.
SAY: A teaching fellow opens a terminal on a laptop with no AWS account. All they have installed is Docker Desktop and a small tool called just. They type the three lines our README prints: clone the repo, change into the folder, and just demo.

SHOW: Two stopwatches at the top: "cold, first run: minutes" (long GREY build bar, PURPLE tag INFERRED)
and "warm, every run after: ≈ 15 s" (tag TEAM NOTES). A three-beat timeline lights in order: `build` →
`two boxes healthy` (two BLUE boxes `web`, `retrieve` turn GREEN-edged) → `page`. The terminal prints
`Mock mode. UI: http://localhost:8765` (PINK).
SAY: The first time, Docker has to build two images, so the prompt comes back a few minutes later. Every run after that takes about fifteen seconds. Two boxes turn healthy, and the terminal prints one address: localhost, port eighty-seven sixty-five.

SHOW: A schematic browser page fades in (an illustration, not a screenshot). A microphone-permission
prompt pops up; "Allow" is clicked; the prompt goes. Top right of the page, the badge
"Mock mode · no AWS" fades in. A small sound meter fills to "0.5 s" and a caption: "the fake counts
bytes — it never listens" (`fake.py:19`).
SAY: They open it. The browser asks for the microphone, and the corner of the page says: Mock mode, no AWS. Even the fake needs half a second of sound. It counts bytes, and it never listens.

SHOW: Layout: page (left) → double PINK line "WebSocket /ws/voice" → BLUE box `web` (nested dashed box
"voice agent · FAKE") → one PINK arrow `POST /retrieve` → BLUE box `retrieve:8080`. At right a dashed
ORANGE box "AWS" with GREY label "not called". A YELLOW bubble "What is the income limit for MLTSS in
New Jersey?" travels page → web → retrieve; a reply dot travels back; a lookup spinner on the page; five
GREEN-edged source cards slide in, the top one reads "$2,982 per month in 2026". Two labels appear:
"real: page · web · retrieve" (BLUE) and "stand-ins: the voice · the library" (dashed).
SAY: Then a scripted caller asks: What is the income limit for MLTSS in New Jersey? A lookup indicator turns, one real request travels to our retrieve service, and five source cards slide in. The page and our two programs are real. The voice and the library are fakes.

SHOW: The whole picture shrinks; a caption "every one of these minutes is graded" and a thin `#9FB4FF`
thread with the chip "Conny · workstream 3 (see S05)".
SAY: Every one of those minutes is graded, and much of it is work you shipped yourself.

SHOW: Clear. A README panel scrolls to the heading "Call the API"; the PINK line
`https://<SERVICE_URL>` is pasted into a browser bar; a spinner; then a RED strike and "could not
connect". A dashed ORANGE box "ECS · retrieve (M3)" gets a RED stamp "deleted 11-26". Below, the
README line in quotes, RED-underlined: "The service stays up until Milestone 3 is graded." with the
small tag "README.md:351 · at b75a300 (11-28)".
SAY: Now the teaching fellow scrolls the README to Call the API, and pastes the base address it prints. Nothing answers. That service was deleted on November twenty-sixth. Yet in the snapshot of November twenty-eighth, the same section still promises: The service stays up until Milestone 3 is graded.

SHOW: Clear to a YELLOW question centred: "What else here is no longer true?" Under it four small grey
words fade in one by one: "what we hand in · what was missing · where the proof lives · how to read any
file".
SAY: So what else in our hand-in tells a story that is no longer true? By the end of this video you will know every piece of what we hand in, what was missing before, where its proof lives, and how to read any file a teaching fellow points at.

---

## S02 · Milestone 4 in one sentence — `s02_one_sentence.py` · `OneSentence`

SHOW: A calendar ribbon along the bottom (09-29 · 10-20 · 11-12 · 11-19 · 12-01). A layer cake builds
above it: "account" (09-29), "M2 · library and app", "M3 · cloud training and compute" (its right half
dashed with a RED stamp "deleted 11-26"). Then the M4 layer slides in from 11-19 with the label
"start it · use it · trust it · explain it".
SAY: First, Milestone 4 in one sentence. Milestone 2 made the app work. Milestone 3 put pieces of it in the cloud. Milestone 4 makes it something a stranger can start, use, and trust.

SHOW: The sentence writes itself in a WHITE box above the cake, four phrases, each with an icon that
drops onto the M4 layer: a terminal (`just demo`), a page (the badge), a robot (CI), a document
(`design.md`).
SAY: Here is the sentence, slowly. A stranger can start the app with one command, use it through a finished page, and trust it because a robot checks every change. All of it is explained in one design document and a fifteen-minute talk.

SHOW: A GREY chip "no new AI · no new cloud" pins to the layer. Six small labels pop around it: "typed
way in (POST /api/ask)", "visible states", "no-AWS mode", "one command", "a robot (CI)", "a document".
A GREY dashed sixth layer "M5: whole app in the cloud · deploy on merge" ghosts in above and fades.
Tag TEAM NOTES (`team-tasks/README.md:6-9`).
SAY: Said plainly: Milestone 4 added no new AI and no new cloud. It added what a stranger needs. A typed way in, visible states, a no-AWS mode, one command, a robot, and a document. The whole app in the cloud, deployed on every merge, waits for Milestone 5.

SHOW: Clear. Left panel "before 11-23 (3fa3d40^)": a GREY laptop with nine BLUE container boxes, all
lit: `data ingest extract chunk validate kb-sync retrieve voice web`. Under it the terminal line
`docker compose config --services` and its output
`chunk data extract ingest kb-sync retrieve validate voice web`. Tag MEASURED.
SAY: The best single picture of Milestone 4 is not a new box. It is boxes disappearing. Before November twenty-third, plain docker compose up started nine containers.

SHOW: A legend: GREY cloud = "touches S3 on start", GOLD coin = "starts billed AWS work on start". GREY
clouds land on `data ingest extract chunk validate`; GOLD coins on `kb-sync` ("KB ingestion job") and
`voice` ("Nova Sonic smoke call"). `retrieve` and `web` get nothing.
SAY: Five of them touched S3 the moment they started. Two started billed AWS work: kb-sync ran a Knowledge Base ingestion job, and the voice container made a Nova Sonic smoke call.

SHOW: Right panel "after 3fa3d40": only `retrieve` and `web` lit. Six pipeline boxes slide behind a
GREY curtain `profiles: [pipeline]`; the `voice` label morphs into `voice-smoke` as it slides behind a
second curtain `profiles: [smoke]`. Under the panel: `docker compose config --services` → `retrieve
web`. Tag MEASURED.
SAY: After the change, the same command starts two: retrieve and web. Six pipeline jobs sit behind a profile called pipeline. The voice container was renamed voice-smoke and sits behind a profile called smoke. A profile is a tag that keeps a container out of plain compose up until you ask for it. The two that remain touch AWS only when someone asks a question.

SHOW: A small GREY caption under the left panel: "`just ui` already started only `retrieve` + `web`
(M2, 804cb13) — but plain `docker compose up` started all nine". Tag READ IN CODE.
SAY: To be fair to October: a recipe called just ui already started only those two. But the most natural command started all nine.

SHOW: Both panels shrink. Ponder card.
SAY: Something to ponder. Milestone 2 already had containers. So is Milestone 4 containerized at all?
PONDER(8 s, "M2 already had containers.\nIs M4 'containerized' at all?")

SHOW: Four ticks appear one by one on the right panel: "profiles: up starts 2", "mock: no AWS needed",
"health check: --wait means usable", "retrieve on 127.0.0.1". Then fade everything out.
SAY: It is, but the containers are not new. Milestone 4 made plain compose up start only two, and made them run with no AWS. It made the wait flag mean usable, through a health check on web. And it closed retrieve to the laptop.

---

## S03 · Five asks, five answers I: the document and the page — `s03_cards_doc_page.py` · `CardsDocPage`

SHOW: Heading "What the course asks — and what we lacked on 11-19" (tag TEAM NOTES,
`team-tasks/README.md:15-27`). A row of seven small card outlines: "1 Design doc", "2a Frontend",
"2b One command", "3 CI", "4 Tests", "5 Test docs", "Talk". Each card has five slots: ASK · GAP ON
11-19 · OURS · PROOF · EPISODE.
SAY: The course asks for five things, plus a talk. On November nineteenth the team wrote down, for each ask, what we had and what was missing. Milestone 4 is closing those gaps. So we check each card the way a teaching fellow would: what was asked, what was missing, what we built, where the file is, and which episode explains it.

SHOW: Card 1 grows to centre. ASK (WHITE): "wireframes · flows · architecture · data flow · sequence
diagram · API contract · code organization". GAP ON 11-19 (GREY): "no design doc · no sequence diagram
· WebSocket messages undocumented".
SAY: Card one, the design document. The course asks for wireframes, user flows, architecture, data flow, a sequence diagram, an API contract, and the code layout. On the nineteenth, there was no design document and no sequence diagram, and the WebSocket messages were written down nowhere.

SHOW: The GAP text is struck through and turns GREEN. OURS: "777 lines · 14 sections · 4 Mermaid
diagrams · every /ws/voice message" (tag MEASURED). PROOF (mono): `docs/milestone4/design.md`,
`docs/milestone4/wireframes/`. EPISODE chip "E12 + all". GREEN tick. Card shrinks back into the row.
SAY: Now there is design dot m d, in the milestone 4 docs. Seven hundred seventy-seven lines, fourteen sections, four diagrams, and every message the page and the bridge exchange. It is the spine of the hand-in, and later in this video we walk it section by section.

SHOW: Card 2a grows. ASK: "frontend wired to the API · loading, error, empty states · a screenshot or
demo end to end". GAP ON 11-19: "no 'looking it up' indicator · no typed input (needs a mic + AWS) · no
M4 screenshot".
SAY: Card two a, the frontend wired to the API. The course asks for loading indicators, error and empty states, and a screenshot or demo of it working end to end. On the nineteenth, the page had no looking-it-up indicator and no typed input, so nobody could try it without a microphone and AWS.

SHOW: GAP struck through → GREEN. OURS: "voice call + live transcript · lookup indicator · source cards ·
Ask in writing (POST /api/ask) · loading / error / empty states · mock badge". PROOF: `src/web/`,
`docs/milestone4/demo/` "9 screenshots · 4 from a real Nova call". EPISODE chips "E3", "E4". GREEN tick.
SAY: Now the page has a voice call with a live transcript, a lookup indicator, source cards, an Ask in writing box, loading, error and empty states, and the mock badge. The proof is the web folder, and nine screenshots in the demo folder, four of them from a real Nova call.

SHOW: Inset: a schematic page with 18 small mono tags pinned on it (e.g. `start-call`, `transcript`,
`ask-input`, `source-item` …), counter "15 in index.html + 3 set by app.js = 18" (tag MEASURED).
SAY: Look at the little name tags pinned on the page. There are eighteen test I D labels. A robot test finds a button by its name, not by its look, so a redesign does not break the tests. Episode eleven shows the robot.

SHOW: Under card 2a, a line "the course's 'screenshot or demo': met by the screenshots" with a GREEN
tick. A GREY child card drops below it: "team's planned extra: 60–90 s recording (open)" with a "?"
glyph (never RED). Tag TEAM NOTES (`team-tasks/README.md:23, 232`; `design.md:774-777`).
SAY: One honest note. The course asks for a screenshot or demo, and the screenshots meet it. The team also planned a sixty to ninety second recording of a real call. That is an extra, and at the snapshot it was still open: it needs a person speaking, and a few cents of Nova.

SHOW: Quick-check line in YELLOW: "Which proof did the team plan but not commit yet?" — 2 s — the grey
child card pulses. Fade out.
SAY: Quick check. Which proof was planned but not committed yet? The recording. The course's own ask is already met.

---

## S04 · Five asks, five answers II: one command, a robot, three sizes of tests — `s04_cards_ci_tests.py` · `CardsCiTests`

SHOW: The card row returns with 1 and 2a ticked. Card 2b grows. GAP ON 11-19: "plain `docker compose
up` also starts 7 more · nothing runs without AWS, CI included" → struck, GREEN. OURS: "profiles · `just
up` (real) / `just demo` (no AWS) · health checks · retrieve on 127.0.0.1". PROOF:
`docker-compose.yml`, `docker-compose.mock.yml`, `justfile`. Chip "E6". A `#9FB4FF` corner flag
"Conny · workstream 3". GREEN tick.
SAY: Card two b: containerized, with one command. On the nineteenth, plain compose up started seven extra containers, and nothing ran without AWS, not even CI. Now there are profiles, health checks, and retrieve bound to the laptop only. Just up runs the real app, and just demo runs it with no AWS. This is your workstream, Conny, told in full in episode six.

SHOW: Card 3 grows. GAP: "no lint · no image builds · no coverage · no integration or system job" →
GREEN. OURS: "`ci.yml`: 14 checks · 3 min 20 s on the first run · no AWS credentials". PROOF:
`.github/workflows/ci.yml`, `docs/milestone4/ci/`. Chip "E11". GREEN tick.
SAY: Card three, continuous integration. On the nineteenth there was no lint, no image builds, no coverage, and no integration or system tests. Now one workflow file, ci dot yml, runs fourteen checks on every pull request, with no AWS credentials. The first recorded run took three minutes and twenty seconds.

SHOW: The arithmetic frame types under card 3: `1 lint + 9 unit + 1 coverage + 1 integration + 1 build +
1 system = 14`. A small line: "9 unit suites, 8 images: `reranker` (training package) has no image;
`ingest` reuses `data`'s". A GREY child card drops: "green on the final hash? required checks set?"
with "?".
SAY: The fourteen add up like this. One lint, nine unit suites, one coverage gate, one integration job, one build job, and one system job. Nine unit suites, but only eight images: reranker is the training package, so it has tests but no image, and ingest reuses the data image.

SHOW: Card 4 grows. GAP: "~560 unit · 0 labelled integration · 0 system · coverage never measured" →
GREEN. OURS: "653 collected / 654 reported unit · 10 integration · 11 system · coverage 66–100 % per
service, 86 % on retrieve". Floor line "≥ 50 % per service". PROOF: `src/*/tests/`,
`tests/integration/`, `tests/system/`. Chip "E11". Tags MEASURED (653), TEAM NOTES (654, coverage).
SAY: Card four, tests with at least fifty percent coverage. On the nineteenth there were about five hundred sixty unit tests, no integration or system tests, and coverage had never been measured. Now there are six hundred fifty-three unit tests collected, six hundred fifty-four reported by CI, ten integration tests, and eleven system tests where a real browser drives the mock app. Coverage is sixty-six to a hundred percent per service, and eighty-six on retrieve, our API.

SHOW: Two small honest-detail notes slide in beside card 4: "653 vs 654: one module skip counted by the
CI report" and "CI evidence on file = the first run, 7 system tests · today 11 · no newer run recorded".
SAY: Two honest details. Six fifty-three versus six fifty-four is one skipped module that the CI report counts. And the CI evidence in the repo is the first run, with seven system tests. Today there are eleven, and no newer run is on file.

SHOW: Card 5 grows. GAP: "no testing document" → GREEN. OURS: "the pyramid with counts · the fakes · how
to run each level · what is not covered". PROOF: `docs/testing.md` (240 lines). Chip "E11". GREEN tick.
Then the Talk card stays GREY: "15 min · anyone may be asked anything · slides not in repo · see S09".
Final row: six GREEN ticks, three GREY cards; caption "M4 = closing these gaps". Fade the row.
SAY: Card five, test documentation. There was none. Now testing dot m d has the pyramid with counts, the fakes, how to run each level, and what is not covered. The talk card stays grey: fifteen minutes, anyone may be asked anything, and the slides are not in the repo.

SHOW: Reality bands: four horizontal strips labelled "unit", "integration", "system", "`just demo`",
each with eight cells `mic · page · bridge · Nova · tool call · retrieve · Bedrock/S3 · back`. Cells
solid = real, dashed = fake; the fake boundary moves right as the level goes up; the "Nova" and
"Bedrock/S3" columns stay dashed ORANGE in every band (highlighted).
SAY: Now the most important sentence for the talk. Follow one question through eight hops: microphone, page, bridge, Nova, tool call, retrieve, Bedrock, and back. At every test level, and in just demo itself, Nova and Bedrock stay dashed. They are always faked.

SHOW: WHITE caption under the bands: "Mock mode proves the page, bridge, tool call and API work together.
It does not prove the AI answers well." Tag TEAM NOTES (`design.md:763-765`).
SAY: So mock mode proves that the page, the bridge, the tool call and the API work together. It does not prove the AI answers well. Nova's ears and Bedrock's ranking are checked elsewhere: in the validation runs, and in the real-call screenshots.

SHOW: Clear the bands. The "would it catch…?" grid: columns "unit · integration · system / just demo ·
just up (real) · 50-case validation"; rows (1) "typo in the /retrieve JSON shape" ✓ ✓ ✓ ✓ —; (2) "wrong
Nova model id / expired SSO login" ✗ ✗ ✗ ✓ —; (3) "KB ranks the wrong passage first" ✗ ✗ ✗ "maybe" ✓.
Rows fill one by one. Tag INFERRED (from what each level fakes).
SAY: Make it concrete. A typo in the retrieve JSON shape? Every level catches it. A wrong Nova model I D, or an expired login? No test level sees it. Only a real just up does, and it checks your login first. A Knowledge Base that ranks the wrong passage first? Only the fifty-case validation run catches that.

SHOW: Grid shrinks. Ponder card.
SAY: Your turn. Name one bug that just demo could never catch.
PONDER(8 s, "Name one bug `just demo`\ncould never catch.")

SHOW: Rows 2 and 3 of the grid pulse; caption "mock never calls AWS → it cannot see AWS being wrong".
Fade everything out.
SAY: An expired login, a wrong model I D, or a bad ranking. Mock mode never calls AWS, so it cannot see AWS being wrong.

---

## S05 · Who built what, and who can explain it — `s05_who_can_explain.py` · `WhoCanExplain`

SHOW: A small replay of S01's picture (page, web, retrieve). A thin `#9FB4FF` thread ties six labels to
the name "Conny": `just demo`, `docker-compose.mock.yml`, "web health check", "retrieve on
127.0.0.1:8080", "`fake` slot in the provider registry", "mock badge". No hashes. Tag READ IN CODE (git).
SAY: Now, who built what. Start with you, Conny. The just demo recipe, the mock override file, the web health check, retrieve's local-only port, the fake slot in the provider registry, and the mock badge. Those first minutes of the grader's path are commits you made.

SHOW: Clear. A table, anonymised: rows "design doc · frontend · one command · CI · tests · test docs";
columns "plan owner · README owner · git author of key files · can explain it?". Cells hold role labels
only ("owner A", "buddy", "another teammate"), GREY text. No names, no counts, no dates.
SAY: Then a general lesson, without names. On a real team, three questions can have three different answers. Who did the plan make responsible? Who does the README name as owner? Whose account committed the file? People pair, take over, merge for others, and use tools.

SHOW: A few cells get soft amber outlines (YELLOW at 60 %), never RED; matching cells a quiet WHITE tick.
The fourth column fills with "?". Caption: "anyone can be asked about any part of the repo"
(`team-tasks/README.md:3-4`, TEAM NOTES).
SAY: Where the columns differ, it is not a bug, so the outline is amber, never red. But a teaching fellow who reads the git log may notice, and the course rule is that anyone can be asked about any part of the repo.

SHOW: Side panel: "the rehearsal: everyone presents a workstream they did not build; its owner only
corrects" (`team-tasks/README.md:479-490`). The "?" cells turn to WHITE ticks. Final GREEN card: "The
named owner can explain it — and the person who wrote it can too." Fade out.
SAY: The plan already had the cure: a rehearsal where everyone presents a workstream they did not build, and its owner only corrects. So the goal is simple. The named owner can explain it, and the person who wrote it can too.

---

## S06 · The design document as a map of this season — `s06_doc_map.py` · `DocMap`

SHOW: Left: a tall GREY strip "design.md · 777 lines" with 14 tabs at their real line positions (§1 at
6, §2 24, §3 186, §4 271, §5 309, §6 391, §7 568, §8 658, §9 690, §10 707, §11 723, §12 741, §13 767,
§14 774). Right: a column of episode chips E0–E12. Three brackets appear: "what it is §1–3", "how it
works §4–8", "how we run, test and decide §9–14". Tag MEASURED (headings).
SAY: The design document is the teaching fellow's map, and it is also this season's table of contents. If you can say which episode explains each section, you can defend it. Its fourteen sections fall into three groups.

SHOW: Group 1 lights: §1 "what the app does" → E0, E3; §2 "users and flows" → E3, E4, E6; §3
"architecture" → E0, E2, E5, E8. Thin WHITE arrows to the chips. Each section's short label appears
beside its tab as it is spoken.
SAY: What it is: sections one to three. Section one says what the app does, and the difference between just demo and just up. Section two shows the users and their flows: the wireframes, the page, the voice, typed and mock flows, and the page states. Section three is the architecture: the boxes, what runs where, and the deleted cloud service.

SHOW: Group 1 dims; group 2 lights: §4 "technologies, patterns" → E2, E3, E6, E8, E9, E10; §5 "data
flow" → E2, E4, E6; §6 "sequence diagrams" → E3, E4, E6; §7 "API contract" → E1, E3, E4, E9; §8 "code
organization" → E2.
SAY: How it works: sections four to eight. Section four names the technologies and patterns: the provider registry, the adapter, the fallback, and one container per pipeline step. Section five is the data flow through the pipeline. Section six holds the sequence diagrams for voice, mock and typed questions, the nineteen stages of episodes three and four. Section seven is the API contract: every request, every message, every error body. Section eight is the folder layout from episode two.

SHOW: Group 2 dims; group 3 lights: §9 "running it" → E6; §10 "testing and CI" → E11; §11 "security
and privacy" → E1, E5, E9; §12 "decisions and known limits" → E4, E7, E11, E12; §13 "next: M5" → E12;
§14 "open questions" → E12.
SAY: How we run, test and decide: sections nine to fourteen. Running it, from episode six. Testing and CI, from episode eleven. Security and privacy, from episodes one, five and nine: the local-only ports, the origin check, the API key. Decisions and known limits, like what mock mode cannot prove. Then the Milestone 5 plan, and one open question: the recording.

SHOW: All three groups lit. §6 and §7 get a GREEN outline and the caption "§6–7: checked row by row
against the code ✓" (READ IN CODE). Then four small RED underlines appear on the strip at lines 297,
398, 614 and 626.
SAY: The document is unusually precise. Sections six and seven name the function behind every arrow, and checked row by row, they match the code. Except for four sentences. Know them before the teaching fellow does.

SHOW: Split panel 1. Left (doc, RED underline): "§4.2 · design.md:297 — `depends_on` keeps the order
(`service_completed_successfully` for the pipeline …)". Right (code): "justfile:41 — `docker compose
--profile pipeline run --rm --no-deps data`" and "+ 5 more lines like it". Fix line in GREEN: "the
justfile's line order is the pipeline order".
SAY: One. Section four point two says depends on keeps the pipeline in order. But just run passes the no deps flag to every step. The order is simply the line order in the justfile.

SHOW: Split panel 2. Left: "§6.1 · design.md:398-399 — The real app (`just up`) … with the reranker on
(as in the M3 deployment)". Right: "design.md:699 — Bedrock's order (reranker off locally)" and
"README.md:193 — The local stack keeps Bedrock's order". Fix: "reranker off locally; on only in the M3
deployment".
SAY: Two. Section six point one says the real app runs with the reranker on. Locally it is off. The reranker ran only in the Milestone 3 deployment, and the document itself says so, three hundred lines later.

SHOW: Split panel 3. Left: "§7.3 · design.md:614 — closed with code 1008". Right: "server.py:220-224 —
`ws.close(code=1008, …)` before `ws.accept()`" and a terminal line `HTTP/1.1 403 Forbidden` (tag
MEASURED). Fix: "refused at the handshake with HTTP 403".
SAY: Three. Section seven point three says a WebSocket from a foreign page is closed with code ten-oh-eight. In fact the server refuses before accepting, so the handshake fails with HTTP four-oh-three, and no WebSocket ever opens.

SHOW: Split panel 4. Left: "§7.3 · design.md:626 — holds frames back while more than 500,000 bytes are
unsent". Right: "app.js:129 — `if(…&&ws.bufferedAmount<500000){ws.send(e.data);}`". A small animation:
audio frames arrive, a gauge "unsent > 500 KB" goes red, frames fall into a bin "dropped" instead of
queuing. Fix: "drops frames".
SAY: Four. The same section says the page holds audio frames back while more than five hundred thousand bytes are unsent. The page drops them. A frame that fails the test is simply not sent, and never queued.

SHOW: The four fixes stack as a small checklist. Quick-check line in YELLOW: "Audio goes missing on a slow
connection — which section, what correction?" — 2 s — "§7.3 · drops, not holds" appears.
SAY: Each one is a one-line fix, or a one-line spoken correction. Quick check: the teaching fellow asks why audio sometimes goes missing on a slow connection. Which section do you open? Section seven point three, and you say: the page drops frames, it does not hold them.

SHOW: Clean frame for the part cut: the strip with every section lit and its episode chips; a WHITE line
"§6 and §7 match the code, row by row — except these four sentences." and below it the caption "Now the
TF starts asking." Hold 2 s, then fade out.
SAY: Sections six and seven match the code, row by row, except for these four sentences. Now the teaching fellow starts asking.

---

## S07 · Ten questions, 30 seconds each — I: how the app runs — `s07_tf_drill_1.py` · `TFDrillOne`

SHOW: Title card "The TF drill", subtitle "TF = teaching fellow · ten questions · thirty seconds each", and three rules: "one breath · one picture · one file". A GREY ring
timer "30 s".
SAY: The TF drill, TF as in teaching fellow. Ten questions, thirty seconds each. The rule: one breath, one picture, and one file you can point at. Try to say each answer before the card does.

SHOW: Card 1. YELLOW question "What runs on `just demo`?"; the ring timer runs (2× speed); three answer
lines write: "2 containers: retrieve + web · mock mode, no AWS" / "a scripted fake caller" / "1 real HTTP
lookup → 14 bundled passages". Thumbnail: two lit boxes, seven curtained. Chip E6. File:
`docker-compose.mock.yml`.
SAY: Question one. What runs on just demo? Two containers, retrieve and web, in mock mode with no AWS. A scripted fake caller makes one real HTTP lookup, against fourteen bundled passages.

SHOW: "If they push further" strip under the card: a cockpit glyph "real: page + 2 programs" and a cloud
glyph "scripted: Nova, Knowledge Base"; mono line `CAREONEX_MOCK=1` "only in docker-compose.mock.yml".
SAY: If they push further: mock mode is a flight simulator. The cockpit is real, our page and our two programs, but the weather and the other planes, Nova and the Knowledge Base, are played by a script. The switch is one environment variable, set only in the mock override file.

SHOW: Clear card. Card 2. "Where is the voice agent?" Answer: "a Python library inside `web` ·
server.py imports the voice package · never its own service, never on AWS". Thumbnail: BLUE `web` box
with a nested LIBRARY box. Chip E3. File: `design.md:257`. Push strip: "bridge = switchboard operator".
SAY: Question two. Where is the voice agent? It is a Python library inside the web container: the server imports the voice package. It was never its own service, and never ran on AWS. The bridge is the small web server in front of it, a switchboard operator between the page and the agent.

SHOW: Clear. Card 3. "How does the page talk to it?" Answer: "one WebSocket `/ws/voice` · 1,024-byte
audio frames up · audio + JSON notes (status, ready, transcript, tool, interrupt…) down · typed:
`POST /api/ask`". Thumbnail: a held double PINK line, small packets both ways. Chip E3.
SAY: Question three. How does the page talk to it? Over one WebSocket, slash w s slash voice. Audio frames of one thousand twenty-four bytes go up. Audio, plus small JSON notes like status, transcript and tool, come down. A typed question uses an ordinary POST to slash api slash ask.

SHOW: Push strip: a phone with a held line "WebSocket: both talk any time" vs an envelope "HTTP: a letter,
one reply".
SAY: A WebSocket is a phone line held open, so both sides can talk at any time. An ordinary request is a letter with one reply. Speech needs the phone line, and a typed question is a letter.

SHOW: Clear. Card 4 ★. "How does it get facts?" Answer: "Nova calls the `lookup_program_info` tool ·
POST /retrieve → retrieve:8080 · Bedrock: 10 candidates (+ curated search if a program is named) · our
rules → 5". Thumbnail: ten small cards narrowing to five. Chip E4.
SAY: Question four. How does it get facts? Nova asks for the lookup tool. Our code posts the question to retrieve, on port eighty-eighty. Retrieve asks Bedrock for ten candidates, plus a curated search when a program is named, applies our rules, and returns five.

SHOW: Push strip: two parallel search arrows "main" and "curated (hand-picked program pages)", two GOLD
coin tags "a fraction of a cent each"; rules list "drop table rows · withhold outdated figures · pin a
curated passage · cut to 5".
SAY: If they push further: the curated search is a second, narrower search inside our hand-picked program pages, run in parallel. So a named program costs two Bedrock searches, each a fraction of a cent. Our rules drop table rows, hold back outdated figures, pin a curated passage, and cut to five.

SHOW: Clear. Card 5 ★. "Why can't strangers use it?" Answer lines: "both ports on 127.0.0.1 (web since
M2: no sign-in · retrieve since M4: no API key locally)" / "foreign `Origin` → 403" / "M3 cloud retrieve
needed `x-api-key` (Secrets Manager)". Thumbnail: a café with a fence around the laptop. Chips E1, E9.
SAY: Question five. Why can't strangers use it? Both ports are published on the laptop's own address only. Web's since Milestone 2, because the bridge has no sign-in. Retrieve's since Milestone 4, because locally it has no API key, and anyone on café Wi-Fi could have spent our Bedrock money. The bridge also accepts only the two local origins, so a foreign page gets a four-oh-three. And the cloud retrieve in Milestone 3 required an API key from Secrets Manager.

SHOW: Push strip: a house with two doors: "127.0.0.1 = opens only from inside" and "0.0.0.0 = a door onto
the street"; an envelope with a return address "Origin".
SAY: If they push further: one twenty-seven dot zero dot zero dot one is a door that opens only from inside the house. Zero dot zero dot zero dot zero is a door onto the street. The origin is the return address the browser writes on every request, and a page cannot forge it.

SHOW: The five cards fan into a row; each card's file name glows: `docker-compose.mock.yml`,
`design.md:257`, `design.md §7.3`, `retriever.py`, `docker-compose.yml:101-104`. Fade out.
SAY: Notice that every answer names a file.

---

## S08 · Ten questions II: cloud, CI, the deployment that isn't, and "explain this file" — `s08_tf_drill_2.py` · `TFDrillTwo`

SHOW: Card 6. "What does CI prove?" Answer: "our code paths work together, AWS faked everywhere · lint ·
9 unit suites + coverage · real HTTP between services · 8 images build · real Chromium drives the mock
app" / "NOT: Nova hears, Bedrock ranks". Thumbnail: the reality bands. Chip E11. Push strip: "14 checks
= 1 + 9 + 1 + 1 + 1 + 1 · check run = one green-or-red light per job".
SAY: Question six. What does CI prove? That our code paths work together, with AWS faked everywhere: lint, unit suites with coverage, real HTTP between our services, eight images that build, and a real browser driving the mock app. It does not prove that Nova hears, or that Bedrock ranks well. Each of the fourteen jobs leaves one check run on the commit: one green or red light.

SHOW: Clear. Ponder card.
SAY: Before question seven, ponder this. With just up, which AWS services does one spoken question touch, and which one bills for every second of talk?
PONDER(8 s, "With `just up`: which AWS services does one\nspoken question touch? Which bills per second?")

SHOW: Two ORANGE boxes: "Nova Sonic (voice)" with a GOLD taxi-meter tag "bills by audio, silence
included", and "Bedrock Knowledge Base (lookup)" with "2 searches · a fraction of a cent". A GREY line:
"`just demo` touches none of them".
SAY: Nova Sonic for the voice, and the Bedrock Knowledge Base for the lookup, two searches for a fraction of a cent. Nova bills by the amount of audio, silence included, so it runs like a taxi meter. And just demo touches none of them.

SHOW: Clear. Card 7 ★. "Where is your cloud deployment?" Answer: "M3: retrieve on ECS Express Mode · 1
Fargate task, 4 vCPU / 8 GB · load balancer + HTTPS · image in ECR, model baked in" / "≈ $6 a day (GOLD)
· deleted 11-26 · M5 recreates it from the runbook". Thumbnail: dashed ORANGE box with RED stamp
"deleted 11-26". Chip E8. Tag TEAM NOTES (`deploy/retrieve/README.md:69-72`).
SAY: Question seven. Where is your cloud deployment? In Milestone 3, retrieve ran on ECS Express Mode: one Fargate task with four virtual CPUs and eight gigabytes, behind a load balancer with an HTTPS address, and its image in ECR with the model baked in. It cost about six dollars a day. It was deleted on November twenty-sixth, after grading, and Milestone 5 recreates it from the runbook.

SHOW: Push strip, four small glyphs with one line each: "ECR = a private shelf for images" · "Fargate =
a rented computer for one container" · "ECS Express = image in, HTTPS address out" · "load balancer = the
receptionist".
SAY: If they push further. ECR is a private shelf for our images. Fargate rents us a computer just big enough for one container. ECS Express Mode means: here is an image, give me an HTTPS address. And a load balancer is the receptionist who sends each visitor to a running copy.

SHOW: Clear. Card 8 ★. "Why no Kubernetes?" Answer: "one stateless service · no EKS permissions · ECS
Express was enough · 0 mentions of Kubernetes in the repo" (tag MEASURED). Thumbnail: a two-column
Rosetta stone "Deployment ↔ service · Pod ↔ task". Chip E8.
SAY: Question eight. Why no Kubernetes? One stateless service, and no permissions for EKS. ECS Express gave us what we needed without running Kubernetes, and Kubernetes appears nowhere in the repo.

SHOW: Push strip: "desired count = keep 1 copy running" (a box respawns) · "rolling deploy = new copy
healthy, then old one stops" (two boxes swap) · "control plane = the manager servers (with ECS: AWS's
problem)".
SAY: If they push further. Desired count means always keep one copy running. A rolling deploy starts the new copy, waits until it is healthy, then stops the old one, so the address never goes dark. And the control plane is the manager servers Kubernetes needs before any app starts. With ECS, that manager is AWS's problem.

SHOW: Clear. Card 9. "Is coverage 100 %?" Answer: "No · floor 50 % per service · we are at 66–100 %
(86 % on retrieve) · coverage = lines that ran, not behaviour checked". Thumbnail: nine small
`coverage.xml` icons merging into one table. A highlighter sweeps over code lines. Chip E11.
SAY: Question nine. Is coverage a hundred percent? No. The floor is fifty percent per service, and we are at sixty-six to a hundred, with eighty-six on retrieve. And coverage counts lines that ran, not behaviour that was checked. It is a highlighter over the code while the tests play.

SHOW: Clear. Card 10. "Is there CD?" Answer: "No · `build` builds 8 images, never pushes · 0 secrets in
ci.yml (MEASURED) · deploy-on-merge needs AWS credentials in CI = an IAM change → M5". Thumbnail: a
build box with a crossed-out push arrow. Chips E11, E12.
SAY: Question ten. Is there CD? No. The build job builds eight images and never pushes, and there are no secrets in ci dot yml. Deploy on merge needs AWS credentials in CI. That is an IAM change we don't make ourselves, so it waits for Milestone 5.

SHOW: Push strip: a GitHub runner shows a short-lived ID card to an ORANGE AWS gate, gets a role hat.
Tag INFERRED (PURPLE): "OIDC: the likely M5 mechanism".
SAY: If they push further: the likely mechanism is called OIDC. GitHub shows AWS a signed ID card that lasts minutes instead of a stored password, and AWS lends the runner a role. Creating that role is the IAM change.

SHOW: All ten cards fan into a 2 × 5 grid, "The answer sheet": each with question, one-line answer and
chip. Hold.
SAY: Here are all ten on one page. Print this frame: it is the Q and A of the talk.

SHOW: Grid shrinks. Ponder card.
SAY: One more to ponder. A teaching fellow points at the mock compose file and asks: what does volumes, reset, empty list do, and why?
PONDER(8 s, "docker-compose.mock.yml:\nwhat does `volumes: !reset []` do, and why?")

SHOW: Two stacked YAML snippets: base file `volumes: [~/.aws:/root/.aws:ro]` + override `volumes:
!reset []` → merged result `volumes: []`. A small `~/.aws` folder icon bounces off the mock container.
Caption "needs Compose ≥ 2.24.4". Tag READ IN CODE (`docker-compose.mock.yml:8-9, 15, 21`).
SAY: An override file normally adds to the base file's lists, so mock mode would inherit the mount of your AWS folder. The reset tag empties that list for retrieve and web, so no AWS credentials ever enter a mock container. It needs Compose two point twenty-four point four or newer.

SHOW: Clear. A WHITE card "Explain this file — four steps": "1 Which folder / service? · 2 Read its top
docstring · 3 Find its test · 4 Find its design-doc section".
SAY: The course rule is that anyone can be asked about any file. So the last skill is not an answer, but a method. Four questions, in this order, work on any file in the repo.

SHOW: Demo file `src/retrieve/careonex_retrieve/corpus.py`. Step 1 lights: path highlights `src/retrieve/`
→ a BLUE `retrieve` container. Step 2: a code panel with its docstring (`corpus.py:1-4`): "The extracted
document set, read straight from the knowledge bucket for GET /corpus …".
SAY: Try it on a file you did not write: corpus dot py. Step one: which folder is it in? The retrieve folder, so it runs in the retrieve container. Step two: read its top docstring. It says: the extracted document set, read straight from the knowledge bucket, for GET slash corpus.

SHOW: Step 3: mono line `src/retrieve/tests/test_corpus_endpoint.py`. Step 4: "design.md §7.1 · GET
/corpus — Reads text/ in S3 … 503 corpus_unavailable (always in mock mode)".
SAY: Step three: find its test, test corpus endpoint dot py. Step four: find its row in the design document. Section seven point one, GET slash corpus: it reads from S3, and in mock mode it always answers five-oh-three.

SHOW: A 20-second ring timer; the four answers collapse into one spoken summary card. Fade out.
SAY: Now say it in twenty seconds. It serves the whole document set for the agent's full-context mode. It reads S3, so in mock mode it answers five-oh-three on purpose. Its test is test corpus endpoint, and its contract is in section seven point one.

---

## S09 · How a submission is checked, and the talk — `s09_how_checked.py` · `HowChecked`

SHOW: A clock face for 12-01, 12:00 to 22:00 ET: arc 12:00–18:00 WHITE "work", a padlock at 18:00
"freeze", 18:00–22:00 GREY "verify and post". At 22:00 a GREY Canvas-shaped card receives a 40-character
mono hash placeholder `<final full hash>`. Tag TEAM NOTES (`team-tasks/README.md:471`).
SAY: How was the submission checked? Here is the habit, worth repeating at Milestone 5. On December first, work stopped at six in the evening: the freeze. After that, nobody pushed. Then the full forty-character commit hash went onto Canvas before ten.

SHOW: Panel 1 "the final hash, not the badge": a branch line with commits; the badge points at the newest
run, the Canvas hash points at a specific commit; a table "check runs on <final hash>" with 14 rows shown
as GREY "?" (unknown until checked — never shown as green here).
SAY: Two ideas matter. First, the final hash, not the badge. The badge shows the latest run on the branch, which may not be the commit you hand in. So you look up the check runs on that exact hash, and expect fourteen green rows.

SHOW: Panel 2 "why build must be a required check": boxes `build` → `system`. `build` turns RED; `system`
turns GREY "skipped"; a GitHub merge button reads "skipped = passing" and lights; a caption: "without
`build` on the required list, a broken Dockerfile could merge". Tag TEAM NOTES
(`4-ci-github-actions.md:780-781`).
SAY: Second, build must be a required check. The system job needs build. If build fails, system is skipped, and GitHub counts a skipped required check as passing. Without build on the list, a Dockerfile that doesn't build could merge.

SHOW: Clear. Talk ribbon: seven segments with minutes 1 · 3 · 3 · 2 · 2 · 2 · 2: "what changed since M3"
(S02) · "architecture, one call" (S06) · "live demo" (S01) · "containers + mock" (S02) · "CI run page"
(S04) · "pyramid + coverage" (S04) · "what's next" (S10). Tag TEAM NOTES (`team-tasks/README.md:492-500`).
SAY: Now the talk. The team's plan has seven segments in fifteen minutes. What changed since Milestone 3, one minute. Architecture and one call, three minutes. A live demo, three. Containers and mock mode, two. The CI run page, two. The test pyramid and coverage, two. And what comes next, two.

SHOW: Two tags drop: on segment 3 a GOLD tag "real question: `just up` + SSO login + a few cents of
Nova"; on segment 5 a GREY tag "private page: needs a screenshot (`ci-run.png` does not exist)".
SAY: Two segments hide prerequisites. The live demo of a real question needs just up, an SSO login, and a few cents of Nova. And the CI run page is private, so it needs a screenshot, which the repo does not have yet.

SHOW: Segment 3 also gets a GREY tag "error state: free". A schematic "Ask in writing" box: two spaces
typed, send pressed, an error box: "Type a question of 2 to 1000 characters." Tag READ IN CODE
(`tests/system/test_user_flows.py:113-121`). Fade out.
SAY: To show an error state on purpose, for free, type two spaces into Ask in writing and press send. The page sends nothing and says: Type a question of 2 to 1000 characters. A system test does exactly this.

---

## S10 · Milestone 5: the sixth layer — `s10_milestone5.py` · `MilestoneFive`

SHOW: The layer cake from S02, five layers solid (account, M2, M3 with dashed compute, M4). A GREY dashed
sixth layer "M5" slides in past 12-01.
SAY: Milestone 5 is where the Milestone 3 cloud and the Milestone 4 laptop meet. It is a sixth layer, still dashed.

SHOW: Three items land on it, each with a picture: (a) a GREY laptop's two BLUE boxes lift into a dashed
ORANGE account box "web + retrieve on ECS, with sign-in" (padlock on web); (b) a WHITE "GITHUB RUNNER"
box → dashed arrow "CD" → GREEN crate "ECR" → ORANGE "ECS"; (c) a small chip `ruff format`. Tag TEAM
NOTES (`design.md:767-772`).
SAY: Three things land on it. First, the whole app in the cloud, web and retrieve, with sign-in on the web app. Second, deploy on merge: the robot that today only checks will also ship. Third, enforcing ruff format, deferred because it would rewrite most files and conflict with every open branch.

SHOW: On the CD arrow, a WHITE hat "an IAM role for CI (OIDC) — needs the account owner", PURPLE tag
INFERRED.
SAY: That second arrow needs the one thing CI deliberately does not have: AWS credentials. Most likely that means an IAM role that GitHub borrows for minutes, and only the account owner can create it.

SHOW: Clear the picture; the inheritance list, five rows each with a GREY "?": "1 recreate retrieve from
the runbook → new URL (update cloud compose + README)" · "2 whole app with authentication" · "3
deploy-on-merge from CI" · "4 enforce `ruff format`" · "5 monitoring: re-arm or delete the alarms".
SAY: So Milestone 5 inherits five items. Recreate retrieve from the runbook, and expect a new address, so the cloud compose file and the README change too. Deploy the whole app with authentication. Today the bridge has none, which is why it lives only on the laptop. Deploy on merge from CI. Enforce ruff format. And decide about monitoring: re-arm the dashboard and alarms for the new service, or delete them.

SHOW: List shrinks. Ponder card.
SAY: Ponder this. Why couldn't we just add deploy on merge to ci dot yml?
PONDER(8 s, "Why couldn't we just add\ndeploy-on-merge to ci.yml?")

SHOW: A key icon labelled "AWS credentials in CI" → a lock "IAM change" → a person "account owner";
quote card "Never create or change IAM roles, policies or account settings" (`AGENTS.md:44`, TEAM
NOTES). Fade out.
SAY: It needs AWS credentials in CI, which means a new IAM user or role. The team rule forbids us to make IAM changes ourselves. Only the account owner can.

---

## S11 · Season recap: the whole thing lit — `s11_recap.py` · `Recap`

SHOW: A 19-stage journey strip in four lanes (browser · web · retrieve · AWS), stages as small numbered
boxes with short names. The YELLOW token walks it. Stamps land: "M2" on all 19; "M3" on 11 (the key) and
14 (the reranker, dashed: deployed only); "M4" on four stages with one label each: 1 "page states + mock
badge", 2 "Origin check → 403", 9 "lookup indicator", 16 "source cards with test ids". Dashed "FAKE-able"
outlines on 3, 6–8, 12–13, 17–19.
SAY: Let's light the whole thing. Follow the question one last time through all nineteen stages. Milestone 2 built every one of them. Milestone 3 added the API key on the cloud address, and the reranker, in the deployment only. Milestone 4 stamped four stages: the page states and mock badge, the origin check, the lookup indicator, and the source cards with their test I D tags. Every dashed outline is a stage that mock mode can fake.

SHOW: Clear. Three cards on the calendar ribbon, "The same kind of answer, three ways of asking": M2
(10-20) a terminal card `careonex-retrieve query "What is the income limit for the JACC program?"
--program JACC --top-k 3` → "3 passages · 1,193 ms"; M3 (11-12) a PINK envelope to
`https://<SERVICE_URL>` with `x-api-key`, `"rerank_status": "used"`; M4 (11-23 →) a PINK envelope to
`localhost:8080`, "mock · 14 bundled passages · rerank_status: not_requested". Tag TEAM NOTES / MEASURED.
SAY: The same kind of answer, three ways of asking. In October, a command line on a laptop: three passages in about twelve hundred milliseconds. In November, a cloud address with an API key, and the reranker used. Now, a laptop address in mock mode, with fourteen bundled passages.

SHOW: Clear. The layer cake fully lit, with the dashed M5 layer; episode chips land on their layers:
E5 on account; E2, E3, E4, E6 on M2; E7–E10 on M3; E6, E11 on M4; E12 across the top.
SAY: And the whole season, one layer at a time. The account and its badge, episode five. The library and the app, episodes two, three, four and six. The cloud that came and went, episodes seven to ten. The packaging and the robot, episodes six and eleven. And the stranger's path that ties them together, this episode.

SHOW: A small callback card "E0: which episode was which milestone?" with the answer "M4 = its own thing:
how a stranger starts, checks and understands it".
SAY: Remember the guess from the start of the season, about which episode was which milestone? Milestone 4 turned out to be its own thing. Not a new technology, but how a stranger starts, checks and understands the app.

SHOW: The S02 sentence returns above the cake. Beside it a "Test yourself" card: "1 Say M4 in one
sentence. · 2 Which two containers start on `just demo`; which two AWS pieces does mock replace? · 3
Which proof was planned but not committed? · 4 Which file shows the page talks over one WebSocket? · 5
One design.md sentence that doesn't match the code, and the fix? · 6 Where did the M3 service go, when,
why? · 7 What must be true of the hash on Canvas? · 8 What does M5 need that CI doesn't have?" A grey footer
line: "answers: exercises.md, in this episode's folder". Hold the final frame 4 s, then fade out.
SAY: So, one last time. A stranger can start it with one command, use it through a finished page, and trust it because a robot checks every change. All of it is explained in one document and one talk. Test yourself with the questions on screen, and take these answers into the room.
