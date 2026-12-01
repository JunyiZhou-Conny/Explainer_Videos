# CareOneX S2 E2 · 21,154 lines: what every folder is for, and how it grew — script & visual plan (v1)

Series: *CareOneX*, season 2 (`videos/careonex-series/SEASON2.md`). The design is `BRIEF.md` (binding; every fact
below rests on its conflict table, its "Visual set pieces" and its SOURCES). Facts are the CareOneX repo, branch
`milestone4` @ `b75a300` (2026-11-28), re-checked for the brief on 2026-11-30.

Audience: Conny (Junyi) first: knows RAG deeply (chunks, embeddings, the Knowledge Base, top-k, RRF) and the AC215
lectures; new to the infrastructure. He has seen E0 (four layers, three places, the treemap teaser) and E1 (process,
port, request). Goal: after E2 he can read the inventory, sort the code into three jobs, say what the hot path is,
recognise a service folder's anatomy and its four exceptions, find everything outside `src/`, tell the timeline
(two root commits, one merge, the day 10-19), and read who-built-what gently.

**Two parts.** Part 1 · The map = S01–S07. Part 2 · The story = S08–S14.

**Scene numbering.** The brief's S04b ("Two more drawers") is S05 here, so every later brief scene moves up by one
(brief S05 → S06 … brief S13 → S14). `explainer.script` only reads `S<digits>` headers.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, over a quiet music bed) and shown as subtitles
(Chinese above, English below).

Conventions
- `SAY:` lines are spoken verbatim and become the subtitles. Plain spoken English: no backticks, no symbols, no
  parentheses. Numbers that matter are written as words; dates as words ("October nineteenth"); milestones as
  "Milestone two" (on screen: M2). Commit hashes are never read. "Nova 2.5" is said "Nova two point five". The word
  "CareOneX" is never spoken. `src/` is said "source"; `kb-sync` is said "K B sync".
- Every spoken sentence starts with a capital letter or a digit (the sentence splitter drives subtitle cues and the
  Chinese alignment).
- `SHOW:` lines describe what is on screen during the following `SAY:` line, and what moves.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Five in the video (the
  brief's P2, P3, P4, P5, P8).
- Tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE, filled) · TEAM NOTES (video).
- Colours (BRIEF "Colours"): answer-a-caller tiles BLUE (parts that do not run on a call at 35 % opacity) · build
  the library GREEN · measure and improve GREY-BLUE · other GREY · test strips WHITE hatched · AWS ORANGE · request
  path and switchboard PINK (default solid, experiments dashed) · the question and "$2,982" YELLOW · people on the
  ribbon: Nadir GOLD, Caroline PINK, Junyi `#9FB4FF`, Marco TEAL, Helen GREY, "Claude" WHITE dashed · stale RED ·
  plan-vs-git difference soft amber, never RED.
- Privacy (public repo): first names only; no per-person commit counts; no e-mail, handle, account id, hostname or
  KB id; never the `Claude-Session:` trailer; the old repo is `<owner>/careonex-agents`.
- Ribbon: Part 1's cursor stays at 11-30; Part 2's walks forward (S08 09-29 → 10-04; S09 10-04 → 10-19; S10 the 24
  hours of 10-19 in ET; S11 10-20 → 11-12; S12 11-19 → 11-28; S13 back to 11-30). Times on screen are ET with an
  "ET" suffix, except the validation runs (UTC).

---

## S01 · One in four — `s01_one_in_four.py` · `OneInFour`

SHOW: Title card "21,154 lines: what every folder is for, and how it grew" over the ribbon (cursor 11-30), stamp
"M1 → M4". Then the title shrinks away and an empty WHITE-outlined rectangle draws.
SAY: In episode zero, we said that about a quarter of our code is on the call path. Let's actually light it up.

SHOW: V-O2 step 1. Tiles drop in, largest first, each with its folder name and line count, all GREY: evaluation
5,912 first (a small YELLOW "!" pulse), voice 3,403, reranker 3,168, retrieve 3,155, chunk 1,414, docs 982, web
835, data 776, extract 681, validate 472, kb-sync 330, root 26. Total "21,154 lines of code". Footnote, small:
"Counted: .py .js .mjs .html .css tracked by git at b75a300; tests counted separately." Tag MEASURED.
SAY: Here is everything we wrote, drawn to scale. Each tile is one folder, and its area is its lines of code: about twenty-one thousand, with the tests counted separately. The first tile to land is not the voice agent, and not the search service. It is evaluation: nearly six thousand lines whose only job is to measure.

SHOW: A small browser icon at the left edge; the YELLOW token "What is the income limit for MLTSS in New Jersey?"
leaves it and enters `src/web`; the whole tile lights BLUE. `what_is("bridge", "src/web/server.py: turns the
browser's WebSocket into calls to the voice library")` card, then it fades.
SAY: Now follow one question through a real call. What is the income limit for MLTSS in New Jersey? The caller speaks into a browser page. The page hands the audio to web, a small bridge that turns the browser's connection into calls to the voice library. The whole tile lights up.

SHOW: The token enters `src/voice`: a sub-rectangle of ≈ 65 % lights BLUE; the dim remainder (BLUE 35 %) carries
labels sized by lines: "laptop client 92", "laptop mic/speaker (audio.py) 185", "smoke test 203", "OpenAI 208",
"ElevenLabs 182", "fake 83", "eval 100", "corpus loader 121" (= 1,174). `what_is("smoke test", "a one-call check
that the real Nova answers at all")`. The token leaves through the right edge to an ORANGE "Nova 2.5 Sonic" box and
back.
SAY: Next, the voice agent. Only about two thirds of this tile lights. The rest stays dark: providers we don't use today, a laptop client and its microphone code, a text evaluator, and a smoke test, a one-call check that the real Nova answers at all. The audio goes out to Nova two point five Sonic, and back.

SHOW: The token enters `src/retrieve`: only the production slice (55 %) lights; inside it three thin strips stay dim:
"cross-encoder 219: off in just up", "experiment branches ≈ 200", "mock 54: off in just up". The token leaves to an
ORANGE "Knowledge Base" box and returns with a GREEN passage card "$2,982 per month" (the number YELLOW).
SAY: When the agent needs a fact, it calls retrieve. Only retrieve's production slice lights, and even inside it, the cross encoder, mock mode and the experiment branches stay switched off. Out to the Knowledge Base, and back comes a passage: two thousand nine hundred eighty two dollars a month.

SHOW: Two counters in the corner. "on the call path: 5,971 / 21,154 ≈ 28 %" (MEASURED sum); a beat later, beneath it,
PURPLE INFERRED "actually runs in one call: ≈ 4,300 ≈ 20 %" with "835 + 2,229 + ≈ 1,260" small under it and a chip
"settled by exercise 6".
SAY: Count the lit tiles. The files on the call path add up to about six thousand lines, twenty-eight percent, so episode zero was right: about one line in four. But the lines that actually run on this call are fewer, closer to one in five. That second number is our own estimate, and exercise six measures it.

SHOW: V-O2 step 1b, the hop overlay (~15 s). Translucent process boxes over the tiles: the browser icon; one "web
container" box around both the `src/web` and `src/voice` tiles, voice tagged "LIBRARY"; a "retrieve container" box
around `src/retrieve`; the ORANGE AWS boxes. Three numbered arrows in E1's line styles: ① WebSocket `/ws/voice`;
② a two-way stream to Nova; ③ HTTP `POST /retrieve`, then on to the Knowledge Base. Caption: "the treemap is a map
of code, not of processes". Chip "every stage: E3, E4". Tag READ IN CODE.
SAY: One warning about this picture. The treemap is a map of code, not of processes. Draw the running programs on top: the browser talks to one web container over a WebSocket. Inside that container, the voice agent is a library, not a separate service. It streams audio both ways with Nova, and when it needs a fact, it sends one HTTP request to the retrieve container. Three conversations, each a different kind, as in episode one.

SHOW: The overlay fades; the lit treemap stays. The question types in YELLOW below it: "So what are the other three
quarters for, and why did we write them?" Two chips: "Part 1 · what for" and "Part 2 · when, why, who".
SAY: So what are the other three quarters for, and why did we write them? Part one answers what for. Part two answers when, why, and who.

---

## S02 · Three jobs of the code — `s02_three_jobs.py` · `ThreeRooms`

SHOW: Sepia flash of season 1's "two halves" picture (20 sources, 232 passages, Nova 2) with a small RED "then"
stamp; the third room slides in under it.
SAY: In season one, we said the project has two halves: building the library, and answering a caller. That was true then. Today the code needs a third room.

SHOW: V-J3. The GREEN room builds: five tiles in a row joined by GREEN arrows through S3 prefix labels, each with a
one-line "what for": `src/data` "find the 25 sources" (+ its second command `ingest`), `src/extract` "PDF/HTML →
Markdown", `src/chunk` "Markdown → passages", `src/validate` "check, warn, change nothing", `src/kb-sync` "build the
searchable index". Clock: "when someone types just run"; a small PURPLE INFERRED note "last snapshot committed
10-19". CODE(`justfile:37-46`): the comment "One step at a time, stopping at the first failure" and the six
`docker compose --profile pipeline run --rm --no-deps …` lines. Door: "3,118 lines · 15 %". Tag READ IN CODE.
SAY: The first room builds the library. Data, with its second command ingest, finds the twenty-five sources and puts them in the bucket. Extract turns PDFs and web pages into Markdown. Chunk cuts the Markdown into passages. Validate checks them, warns, and changes nothing. And K B sync builds the searchable index. This room has an unusual clock: it runs only when a teammate types just run, one step at a time, stopping at the first failure. About three thousand lines: fifteen percent.

SHOW: The BLUE room: `src/web` "the page and the bridge" → `src/voice` "the agent: prompt, tools, intake,
providers" → `src/retrieve` (production slice) "the librarian's front desk", the YELLOW token looping through. Clock:
"while someone waits: target 1 s per turn; one lookup already ~1.2 s" (READ IN CODE `retrieval.py:78-79`).
CODE(`docker-compose.yml:1-3`): "The app is the default: docker compose up (or just up) starts retrieve + web and
nothing else." Door: "5,971 · 28 %".
SAY: The second room answers a caller: the web page and its bridge, the voice agent with its prompt, tools, intake questions and providers, and retrieve's production slice, the librarian's front desk. Its clock is the hardest one: someone is waiting. The code's own comment sets a target of one second per turn, and admits that a single lookup already takes about one point two. This is the room that docker compose up, or just up, starts by default: retrieve and web, and nothing else. About six thousand lines: twenty-eight percent.

SHOW: The GREY-BLUE room: `evaluation/` "50 caller-style questions, retrieval benchmarks, reranker data" (biggest file
`retrieval_eval.py`, 1,841 lines), `src/reranker` "train a small model that re-orders passages", the retrieve
experiment and evaluation slices, the chunk experiment (the retrieve tile breaks into three, the chunk tile into two,
and the pieces fly to their rooms). Clock: "before a change goes live". Dashed arrows rise from this room into the
other two, labelled "chunker 6", "baseline, not feedback", "Nova 2.5", "the trained reranker (M3)". Door: "11,057 ·
52 %".
SAY: The third room is the biggest by far: measure and improve. Evaluation holds fifty caller-style questions, retrieval benchmarks, and the reranker's training data. The reranker folder trains a small model that re-orders passages. And retrieve and chunk carry their own experiments and evaluators. None of this runs on a call. Its clock is: before a change goes live. Look at the arrows rising out of it. This room is how the team chose chunker six, baseline search over feedback, Nova two point five, and in Milestone three, a trained reranker. About eleven thousand lines: fifty-two percent.

SHOW: A small GREY shelf at the bottom: "docs page 982, root config 26 · 5 %". The three doors' totals glow together:
15 % · 28 % · 52 % (+ 5 %). Tag MEASURED (sums) + INFERRED (which room).
SAY: Add a saved web page in docs and a little root config, five percent, and that is everything. Half the code measures. That is normal for a machine learning product: the part a user touches is small, and most of the work is building the data and proving that a change is better.
PONDER(8 s, "src/reranker trains a model.\nWhich room does it go in,\nand which room does its model go in?")

SHOW: The reranker tile stays in the GREY-BLUE room; a small model glyph detaches, flies into the retrieve tile in
the BLUE room and sits there dashed, with a label "only when CAREONEX_RETRIEVE_RERANK=cross_encoder (M3 cloud, just
serve-cross-encoder)". Chip "see E7".
SAY: The training code is measure and improve: it runs on a laptop or as a SageMaker job, never on a call. But the model it trains sits inside retrieve, and it can answer a caller when the rerank switch says cross encoder. That was the Milestone three cloud service, not just up. The code and its model live in different rooms.

---

## S03 · One folder per job — `s03_drawer.py` · `ServiceDrawer`

SHOW: V-D3. A filing cabinet of nine drawers labelled with the `src/` folders. The `chunk` drawer slides open; the
first card rises: CODE(`src/chunk/Dockerfile:1-14`) trimmed to the nine lines in the brief. Caption "a recipe for a
sealed box; E6 opens it". Course tag "AC215 L2, 05:09–14:34 (Dockerfile, step by step)".
SAY: Now open any folder under source. Take chunk, and six things come out. First, a Dockerfile: fourteen lines, a recipe for a sealed box that holds just this one step. Episode six opens it.

SHOW: Card 2: CODE(`src/chunk/pyproject.toml:1-11`): `name = "careonex-chunk"`, `dependencies = ["boto3>=1.35"]`,
`careonex-chunk = "careonex_chunk.cli:main"`. Caption "what it needs, and the command it installs". Card 3:
`uv.lock` as a long GREEN scroll, "841 lines: the exact version of each of ≈ 30 packages". Course tag "AC215 L1,
20:37–23:23 (uv sync: resolve, lock, install)".
SAY: Second, a project file: what this step needs, here only one library, boto three, and the command it installs. Third, a lock file, eight hundred forty-one lines long: the exact version of each of about thirty packages, so every machine installs the same thing.

SHOW: Cards 4–6: `README.md`; `tests/` (`test_chunker.py`, `test_writer.py`, `test_years.py`, `test_experiment.py`,
… + `fixtures/`, 521 lines); the package `careonex_chunk/` (11 files, 1,414 lines) with `experiment.py`,
`hierarchical.py`, `legacy_chunker.py` (555) shaded GREY-BLUE. Then CODE(`docs/milestone4/design.md:660-662`): "Every
service is a folder under src/ with its own Dockerfile, pyproject.toml and uv.lock, README.md, package
careonex_<name>/ and offline tests/." Tag TEAM NOTES + READ IN CODE.
SAY: Then a README, a tests folder, and the package itself: eleven files, three of them shaded, about five hundred fifty lines of chunk's own experiment. The design document makes this a rule for every service. Each step is its own little project: it can be tested alone, built into its own small box, and changed without breaking the others.

SHOW: All nine drawers open at once; the six card slots light per drawer; four drawers get sticky notes:
`reranker` no Dockerfile (CODE `README.md:11`: "…except src/reranker: its training runs in AWS's PyTorch image on
SageMaker (or on a laptop), and the model it trains ships inside the retrieve image."); `web` no package folder
(CODE `src/web/pyproject.toml:16` `careonex-voice = { path = "../voice", editable = true }` and
`docker-compose.yml:138` `context: ./src  # the bridge depends on the sibling voice package`); `data` "one image, two
Compose services: data, ingest"; `voice` "its image runs only the smoke test". Tag READ IN CODE.
SAY: Open all nine drawers, and four of them bend the rule, each for a reason. The reranker has no Dockerfile: its training runs in AWS's PyTorch image on SageMaker, and the model ships inside the retrieve image. Web has no package folder, just a server file and a static page, and it is built from the whole source folder so it can copy the voice library in. Data has one image but two Compose services, data and ingest. And voice's own image only runs the smoke test: the live agent is imported by web.

SHOW: The lock-size bar chart slides in from the right, one bar per folder, height = packages pinned: kb-sync 16 ·
voice 25 · chunk 30 · data 30 · validate 30 · extract 45 · web 47 · retrieve 68 · reranker 98 (labelled "≈", MEASURED).
The reranker bar gets a small "PyTorch" label.
SAY: Now compare the locks. K B sync pins sixteen packages, chunk about thirty, retrieve sixty-eight, and the reranker almost a hundred, because it carries PyTorch.
PONDER(8 s, "Why not one uv.lock\nfor the whole repo?")

SHOW: Two sketches side by side: one shared environment (every drawer carrying a PyTorch weight) vs nine separate
locks; a small third option "uv workspace: one lock, uv sync --package"; the `87b87f0` subject line small: "one
container per step, Dockerfile + uv pyproject + README + tests each" (READ IN CODE git). PURPLE INFERRED tag "why not
a workspace: ask Nadir". Chip "see E6".
SAY: With one shared environment, chunk would carry PyTorch, and every change to one step's needs would touch them all. A uv workspace could share one lock and still install each service on its own, but the team chose fully separate projects, matching the course template: one container per step. Why not a workspace is a question for Nadir.

SHOW: Four `what_is()` cards, one line each, stacked then cleared: image ("the frozen box a Dockerfile builds"),
container ("a running copy of an image"), Compose service ("a named slot in docker-compose.yml that says how to run
one"), profile ("a label that keeps a service out of plain docker compose up"). Then the funnel "9 folders → 8 images →
9 Compose services → 2 running by default", captioned "images built by Compose and CI", GREY note "+ the M3 cloud
image from deploy/retrieve (E8)". Tag MEASURED; READ IN CODE (`docker-compose.yml`, `ci.yml:184-192`).
SAY: An image is the frozen box a Dockerfile builds. A container is a running copy of an image. A Compose service is a named slot in the Compose file that says how to run one. And a profile is a label that keeps a service out of plain docker compose up. So nine folders make eight images, which fill nine Compose services, and on a normal day, two of them run.

SHOW: `what_is("microservice", "a separately running program with its own API")`; below it two BLUE boxes "retrieve"
and "web (+ voice library)", six small GREEN one-shot boxes and one GREY "smoke test". Chip "see E6".
SAY: And a folder is not a microservice either. A microservice is a program that runs on its own and answers requests through its own API. By that test we run two: retrieve, and web with the voice agent inside it. The rest are six one-shot pipeline jobs and a smoke test.

---

## S04 · Inside retrieve: 55 / 27 / 18 — `s04_switchboard.py` · `Switchboard`

SHOW: The retrieve tile zooms into a pie: production 1,733 (BLUE, 55 %), experiments 863 (GREY-BLUE, 27 %:
`feedback_expansion.py` 570, `query_expansion.py` 125, `parent_selection.py` 121, `parent_context.py` 47), evaluation
559 (lighter GREY-BLUE, 18 %: `batch_eval.py`, `evaluate.py`, `batch_compare.py`, `cross_encoder_latency.py`,
`ranking_eval.py`, `expansion_eval.py`). Tag MEASURED (`wc -l`), classification INFERRED.
SAY: Retrieve is the clearest case of a pattern that runs all through the repository: experiment code that ships, switched off. Of its three thousand lines, about fifty-five percent is production, twenty-seven percent is past experiments, and eighteen percent is evaluation.

SHOW: The pie flattens into V-S4, a railway switchboard. A PINK track enters from the left labelled `POST /retrieve`.
Three levers in sequence, default lit, other tracks dashed: (1) `search_mode`: `baseline` (lit) · `expanded` ·
`intent` ("asks Nova Lite to rewrite the question") · `feedback` ("up to 2 extra searches, merged with RRF");
(2) `CAREONEX_RETRIEVE_RERANK`: `none` (lit) · `lexical` · `titan` · `cross_encoder` ("the M3 model"); (3)
`include_parent_context`: `false` (lit) · `true` ("400 unless the staging KB"). CODE(`api/models.py:24-25`). Tag READ
IN CODE.
SAY: Picture every request as a train on a switchboard. It enters at post retrieve and passes three switches. The first is search mode: baseline; expanded; intent, which asks Nova Lite to rewrite the question; or feedback, which runs up to two extra searches and merges them with rank fusion. The default is baseline. The second is the reranker: none, lexical, Titan, or the cross encoder trained in Milestone three. The default is none. The third is parent context: off by default, and refused unless the request goes to the staging knowledge base.

SHOW: The YELLOW token rides the lit track only. CODE(`src/voice/careonex_voice/knowledge/retrieval.py:78-82`): "Default
is one Retrieve call per lookup (baseline): a single call already takes ~1.2 s against the 1 s turn target. … Switch
the default once the eval shows the accuracy is worth the latency." Then a RED then-vs-now pill: "10-10: voice
default feedback (season 1 E0, E6) → 10-16: baseline". Tag READ IN CODE; READ IN CODE git.
SAY: Our question rides the lit track only. The voice agent asks for baseline on purpose: its comment says one call already takes about one point two seconds against a one second target, so switch the default only once the evaluation shows the accuracy is worth the wait. It was not always so. On October tenth, feedback was the voice agent's default, and season one, episode six measured it. By October sixteenth, baseline had taken over: feedback lost on latency.

SHOW: The camera pulls back: the experiment modules become wagons coupled to the train (CODE `retriever.py:14-22`, the
imports); the evaluation modules sit on a siding off the main line; `batch_compare.py` on a short spur that
`cli.py` imports at start-up. Tag READ IN CODE. Chips "see S1 E6 · E4 · E7".
SAY: Now pull back. The experiment modules are wagons coupled to the train: the retriever imports them at the top, so they load every time the service starts. The evaluation scripts sit on a siding, never loaded by the app, except one, batch compare, on a short spur that the command line tool imports at start-up. Why keep the wagons at all? Because an experiment might win later, and the evaluation needs something to compare against.
PONDER(8 s, "Which files of retrieve could you\ndelete without changing\na single live call in just up?")

SHOW: The five siding files glow (≈ 460 lines: `batch_eval`, `evaluate`, `ranking_eval`, `expansion_eval`,
`cross_encoder_latency`); the wagons and the spur stay, each with a small "imported" padlock. PURPLE INFERRED tag
"settle: delete on a throwaway branch, run just test-retrieve and just demo".
SAY: None of the experiment paths run in just up. But deleting their files is harder: the experiments are imported at the top of the retriever, and batch compare by the tool that starts the server. So only the five evaluation scripts that nothing imports, about four hundred sixty lines, could go without touching other code. That is our reading of the imports. A throwaway branch, with just test retrieve and just demo, would settle it.

---

## S05 · Two more drawers: voice and evaluation — `s05_drawers.py` · `TwoDrawers`

SHOW: The `src/voice` tile (3,403) splits into five labelled bands (MEASURED sizes, INFERRED grouping), each with a
chip: "session and phone lines 1,307" (`voice_session.py` 309, `providers/`: `nova_sonic/` 446, table 79,
`openai_realtime.py` 208, `elevenlabs.py` 182, `fake.py` 83) E3 · "what it asks the caller 526" (`intake/`) E4 · "how
it looks things up 637" (`knowledge/` + `tools.py`) E4 · "what it says 276" (`prompt.py`, `language.py`,
`counties.py`) E3 · "laptop and checks 657", drawn dim.
SAY: Two more drawers deserve a look. Voice, the biggest folder on the call path, is five kinds of code. About thirteen hundred lines hold one call open with a model, through the session and the provider table. About five hundred decide what to ask the caller. About six hundred look facts up. About three hundred decide how to say them. And about six hundred fifty, dimmed here, are laptop tools and checks. Only the first four kinds can be live, and even the first carries providers we don't use today.

SHOW: The `evaluation/` tile (5,912) splits into six tiles, each with a dashed arrow to the default it informed:
retrieval benchmarks 2,587 → "baseline"; reranker dataset 2,173 → "the M3 reranker"; feedback grading 408 →
"feedback stays off"; `intent_parent_experiment.py` 356 → "parent context off"; `chunking_retrieval_benchmark.py` 152
→ "chunker 6"; `pipeline_validation.py` 236 → "Nova 2.5". Sum 5,912. Tag MEASURED (sizes) + INFERRED (links). Chips
"see E3 · E4 · E7".
SAY: Evaluation, the biggest folder of all, is six kinds of measuring, and each one points at a default you can find in the code today. The retrieval benchmarks point at baseline search. The reranker dataset points at the Milestone three reranker. Feedback grading keeps feedback off. A parent context experiment keeps parent context off. A chunking benchmark chose chunker six. And the pipeline validation chose Nova two point five. That is what half the code measures means in practice.

---

## S06 · Where tests, docs and deploy live — `s06_rest_of_tree.py` · `RestOfTree`

SHOW: The treemap returns in job colours; V-O2 step 3: a WHITE hatched strip grows beside each tile, length ∝ test
lines (evaluation 2,229, voice 2,582, reranker 1,795, retrieve 2,875, chunk 521, web 366, data 171, extract 479,
validate 117, kb-sync 618) plus a free-standing strip "tests/ 578". Total "12,331 lines of tests". Tag MEASURED.
SAY: Now add the tests. Beside each tile, a white strip grows: about twelve thousand lines of tests in all. Most of them live inside the folder they test.

SHOW: A vertical file tree in monospace, each entry lighting with a one-line role: `src/<service>/tests/` "unit";
`tests/integration/` "installs five services by path" (CODE `tests/integration/pyproject.toml:5-21` trimmed to the
five `careonex-*` names and `[tool.uv.sources]`); `tests/system/` "Playwright: a real browser against just demo";
`evaluation/tests/` "runs in retrieve's environment". Course tag "AC215 L9, 02:55–04:51 (Three kinds of test, and a
gate)". Card "counts and pyramid → E11".
SAY: Two folders hold tests that cross folders. Tests integration has its own project file that installs five services side by side, and checks that voice really reaches retrieve over HTTP. Tests system drives a real browser against just demo. And evaluation's own tests run in retrieve's environment. Unit, integration and system: the three sizes from lecture nine. Episode eleven counts them.

SHOW: `what_is("coverage", "the share of lines a test run executed; E11")`. The kb-sync strip pulses: it overshoots
its own tile (618 vs 330); a small label "41 % → 100 % coverage, 11-26". Tag TEAM NOTES (`docs/testing.md:200`).
SAY: One strip overshoots its own tile. K B sync has six hundred eighteen lines of tests for three hundred thirty lines of code. Its coverage, the share of lines a test run executes, went from forty-one percent to a hundred, with new tests written on November twenty-sixth.
PONDER(8 s, "kb-sync has more lines of tests\nthan lines of code. Why would\na small folder need so many?")

SHOW: A kb-sync run drawn as a meter: each real step (create data source, start ingestion job) drops a GOLD coin; the
same steps under a stubbed test show "Stubber: canned AWS replies, free". Chip "see E11".
SAY: Because every real run of K B sync creates billed AWS resources and starts an ingestion job. You cannot try it for free. Stubbed tests, which fake each AWS reply, are the only free rehearsal of every step.

SHOW: The tree outside `src/`, root first: `justfile` (186 lines, 39 recipes) · four Compose files
(`docker-compose.yml` 163, `.mock.yml` 28, `.cross-encoder.yml` 22, `.cloud.yml` 14) · `ruff.toml` 13 ·
`eslint.config.mjs` 26 (the only root "code") · `.git-blame-ignore-revs` · `snapshots.dvc` ("6 lines → 5,114 files,
152.8 MB in S3", course tag "AC215 L11, 24:15–26:16") · `.github/workflows/ci.yml` (261 lines, "replaced tests.yml,
36 lines, of 10-19", course tag "AC215 L21, 03:24–05:21"). Tag MEASURED.
SAY: At the root sit the switches that start things: one just file with thirty-nine recipes, four Compose files, the lint rules, a six-line pointer to the data snapshot, and the CI workflow.

SHOW: `deploy/`: `retrieve/` (`Dockerfile`, `Dockerfile.swap-model`, `express-service.json`, a 442-line runbook) and
`monitoring/` (`dashboard.json`, `alarms.sh`), stamped M3, with a small RED "service deleted 11-26" stamp and a GOLD
one-word reminder "to stop its hourly cost; see E8, E10" (TEAM NOTES `docs/testing.md:166`). Then `docs/`:
`milestone2/`, `milestone3/`, `milestone4/` (with `design.md`), `decisions/` (2), `validation/` (one 873-line report,
10-19), `testing.md`, `notes/`, `architecture.png/.svg`, "+ 9 more notes", and the saved JACC page (982 lines of
HTML), the one "code" file in `docs/`.
SAY: Deploy is Milestone three's memory of the cloud: the image recipe for retrieve, the service request, a long runbook, and the monitoring files. The service itself was deleted on November twenty-sixth. Docs keeps one folder of evidence per milestone, two decision records, one long validation report from October nineteenth, and a saved copy of a state web page: the only code-like file in docs.

SHOW: The tree folds into design.md §8's table, CODE(`docs/milestone4/design.md:664-671`), layer → folders (Frontend
/ Backend and APIs / Data science / Infrastructure / Tests / Docs); beside it the course-template table
(`README.md:41-52`, 4 rows: `src/api-service` → `src/retrieve`, `src/frontend-app` → `src/web` + `src/voice`,
`src/model-training` → `src/reranker`, `src/model-deploy` → `deploy/retrieve`). Tag TEAM NOTES + READ IN CODE.
Chips "see E8 · E11 · E12".
SAY: Here is why this map matters: the teaching fellow will read exactly this. Section eight of the design document lists each layer and its folders. And the README maps our names onto the course template: the API service is retrieve, the frontend app is web and voice, model training is the reranker, and model deploy is deploy retrieve.

---

## S07 · The pipeline at a glance — `s07_pipeline_strip.py` · `PipelineStrip`

SHOW: The GREEN room unrolls into a horizontal strip: six one-shot containers left to right above one ORANGE-outlined
bucket `ac215-program-kb-<TEAM_ACCOUNT_ID>` drawn as a row of prefix shelves: `data` (makes the bucket) → `ingest` →
`raw/` (25 sources) → `extract` → `text/` → `chunk` → `chunks/` (one object per passage, sidecar < 1 KB) → `validate`
→ a WHITE report card, no shelf ("warn only") → `kb-sync` → ORANGE "S3 Vectors index + Knowledge Base". Each container
blinks on, drops a GREEN box onto its shelf, and goes dark ("one-shot"). Course tag "AC215 L3, 01:19–03:12 (The
bucket is the message bus)". Tag READ IN CODE (`justfile:40-46`).
SAY: To close part one, unroll the first room. The library is built by six small jobs that never talk to each other directly: each one reads a shelf of one bucket and fills the next. Data makes the bucket. Ingest fills the raw shelf with twenty-five sources. Extract writes text. Chunk writes one object per passage, with a small sidecar of metadata. Validate writes only a report: it warns, and changes nothing. And K B sync builds the vector index and the Knowledge Base.

SHOW: A small GREEN `config/knowledge-base.json` drops onto its shelf; a PINK dotted arrow carries it to the BLUE
`retrieve` tile: "this file is how retrieve finds the library". Tag READ IN CODE
(`src/retrieve/careonex_retrieve/config.py:36-46`).
SAY: Its last act is to write one small file, config, knowledge base dot json. That file is how retrieve finds the library.

SHOW: CODE(`docker-compose.yml:1-3`) for "behind a profile"; a GREY note: "no schedule: runs when a teammate types
just run; data and kb-sync code unchanged since M2" (MEASURED). Chips "see S1 E2 · E6".
SAY: Each job is its own container: it starts, writes, and goes dark. They sit behind a Compose profile, so plain docker compose up never starts them. There is no schedule. The pipeline runs when a teammate types just run, and the code of data and K B sync has not changed since Milestone two. What a chunk is, you know from season one, episode two; the containers themselves are episode six.

SHOW: Closing frame of Part 1: the treemap in three job colours above, the pipeline strip below, the ribbon at the
bottom (cursor 11-30). Text: "Part 2 · How it grew".
SAY: So that is the map: three rooms, one anatomy, and a pipeline on its own clock. Part two asks how it grew.

---

## S08 · Before this history — `s08_before.py` · `BeforeHistory`

SHOW: Part 2 title card. The treemap shrinks backwards in time to an empty rectangle while the ribbon cursor rewinds
to 09-29; V-P2 (the swimlane ribbon) appears with only its pre-history strip lit. CODE(`TEAM_SETUP.md:5,7`): "Status
(2026-09-29): the account side is done. … one model, Amazon Nova 2 Sonic, in us-east-1." Tag TEAM NOTES.
SAY: Now run the clock backwards, until the treemap is empty. The account came first. By September twenty-ninth, the team setup notes say the account side was done, with one model switched on: Amazon Nova two Sonic.

SHOW: A GREY sepia card "<owner>/careonex-agents" with two hollow dot clusters: `main` "Sep 17–29: Junyi's Nova Sonic
foundation, Nadir's team AWS setup"; `feat/prompt-tuning` "Junyi, Sep 28–Oct 2". Tag TEAM NOTES (video, season 1 E1).
SAY: The voice code came next, in an older repository under an older name. Season one's notes record its main branch with commits from mid to late September: Nadir's team AWS setup, and the Nova Sonic foundation, which those notes say was yours, Conny.

SHOW: GIT(`git cat-file -e e26d20e^{commit}`) → `fatal: …` (the old main tip is not in this repository). Tag
MEASURED. PURPLE INFERRED tag: "the September commits were left out when the services line became main; settle:
capture G3".
SAY: Those September commits did not survive into today's history. Ask git for the old main's last commit, and it has never heard of it. Our guess is that they were left out when the services line became main.

SHOW: GIT(`git show --stat … c7aa75f | tail -1`) → "87 files changed, 7903 insertions(+)". The 87 files fly into the
empty rectangle as GREY confetti that settles into a small 3,222-line square. Three timestamps line up, identical:
"2026-10-04 04:59:39 −0400" (MEASURED; "one batch" INFERRED). A GREEN card: the root `nova_sonic/` folder
(`session.py` 247, `events.py` 142, `audio.py` 99) and its README's first line: a link to AWS's public Nova 2 Sonic
sample ("console-python"). Tag READ IN CODE git.
SAY: Today's history starts on October fourth, with a commit that already holds about eight thousand lines in eighty-seven files. Three commits share the very same second, so most likely they were recreated in one batch, not typed live. Only about three thousand of those lines are code. Among them is a little voice client, whose README opens with a link to AWS's own public Nova Sonic sample.

SHOW: A small PURPLE INFERRED card: "services: most likely Nadir's data-retrieval branch, Oct 3–10 (season 1 notes) ·
nova_sonic/: most likely September's main · settle: G3, G4, or ask Nadir". Chip "see E5".
SAY: Where did that batch come from? Most likely, the six services from Nadir's early October branch, and the voice client from September's main, but nothing in this repository records either. So the first commit is not the beginning. It is the earliest page that was kept.

---

## S09 · Two springs, one river — `s09_two_springs.py` · `TwoSprings`

SHOW: GIT(`git log --all --max-parents=0 --format='%h %ad %s' --date=short`) → two lines, `bd8d8ce 2026-10-19
Curated review …` and `c7aa75f 2026-10-04 Add Nova Sonic tool use: …` (subjects trimmed). Caption "a root commit has
no parent". V-G2 starts: two root dots with WHITE "no parent" rings, the upper spring at 10-04, the lower at 10-19.
Ribbon cursor walks 10-04 → 10-19. Tag MEASURED.
SAY: Most histories have one beginning. Ours has two. Ask git for root commits, the commits with no parent, and it prints two: one from October fourth, and one from October nineteenth.

SHOW: The upper line grows beads: `23cde75` "make → just" (10-10), then the `15fabb6` bead (TEAL, 10-16) gets 20–30 s:
CODE(`git log -1 --format=%b 15fabb6`, ≤ 8 lines): "Brings in Marco's RAG and voice work …: retrieve rerank, model-free
feedback expansion, RRF, parent context and evaluators; section-safe chunker v4 …; the … DoAS side-by-side table
extractor (extractor v5); voice intake confirmation, county normalisation, language switching and text evaluation;
the evaluation/ fixtures". As each phrase lights, the treemap sub-tiles it created glow TEAL-outlined (retrieve's
experiment slice, voice's intake band, the `evaluation/` tile). Caption "born 10-16: where the measure-and-improve
code and the voice intake first arrived". Tag READ IN CODE git.
SAY: Follow the first spring. On October tenth, the make file became a just file. On October sixteenth, Marco's branch was moved onto the services layout, and this one commit deserves a slow look. Its message lists what it brought in: retrieve's reranking, feedback expansion, rank fusion, parent context and evaluators; a section-safe chunker; a side-by-side table extractor; the voice agent's intake confirmation, county names, language switching and text evaluation; and the evaluation fixtures. Watch the tiles light up. This is where the measure and improve code, and the voice intake, first arrived.

SHOW: Two `#9FB4FF` beads: `f830a56` "provider registry" (10-18) and `7cc369a`/`dc049ad` "careonex_voice" (10-19
afternoon).
SAY: Then two beads of Conny's. On October eighteenth, the provider registry, the table that lets the voice agent swap models. And on the afternoon of the nineteenth, the voice code, renamed and split into its own package.

SHOW: The lower spring: `bd8d8ce` (10-19 00:11 ET) with "232 files, +48,629 lines: a whole repo in one commit"
(MEASURED), then its beads: `d21701a` "validation harness", `c3eb863` "validate step", a run of small beads "runs
1–13", `4c21749` "snapshot".
SAY: Now the second spring. Just after midnight on October nineteenth comes a commit with no parent at all: two hundred thirty-two files, almost forty-nine thousand lines, a whole repository in one snapshot. It became the new main, and the validation work grew on it: a test harness, a validate step, thirteen runs, and a data snapshot.

SHOW: The merge: GIT(`git log -1 --format='%h %p %an %ad' --date=iso 41d9ea5`) → `41d9ea5 4c21749 dc049ad Nadir
2026-10-19 20:13:19 -0400` (author rewritten to the first name). The two incoming edges flash; the dot is highlighted
"one commit, two parents"; label "Merge feat/voice-providers-rag-toggle", then the phrase "main's tool changes …
re-applied in knowledge/retrieval.py". Two water streams flow from the springs and join into one river. Tag READ IN
CODE git.
SAY: At thirteen minutes past eight that evening, Nadir made a merge commit. Its two parents are the tip of the new main and Conny's voice branch. It is the first commit with both springs in its past, and its message says that main's tool changes were re-applied in the voice agent's retrieval module. From here on, there is one river.

SHOW: A small callback card from the git-branch-pointer episode: "a parent is the commit you built on · a root has
none · a merge has two". Then a PURPLE INFERRED tag "why main was restarted: a clean start before DVC? ask Nadir".
The river flows on: `87b87f0` and four branch-tip flags appear far right, dimmed. Chip "see E12".
SAY: If the words feel slippery, here they are. A parent is the commit you built on. A root has no parent. A merge has two. Why was main restarted at all? Nothing in the repository says. Our guess is a clean start before data versioning, and Nadir can settle it. The river flows on, past four branch flags we will light one by one.

---

## S10 · 10-19, the day the repo got its shape — `s10_ten_nineteen.py` · `TenNineteen`

SHOW: The ribbon zooms into one day, 00:00 → 24:00 ET, a 24-hour clock face beside it. 57 dots rain onto the day in
person colours (no per-person numbers). A plain number: "57 commits (New York time)". Tag MEASURED.
SAY: If one day explains this repository, it is October nineteenth. In New York time, fifty-seven commits landed in twenty-four hours. Five of them are landmarks.

SHOW: Flags pop out at their times: (1) 00:11 `bd8d8ce` the new main + 00:13 `d21701a` "Pipeline validation harness";
(2) 00:52 `c3eb863` "Add the validate step between chunk and kb-sync" (the validate drawer lights); (3) 20:13 the merge.
Un-narrated side table at the right edge, readable on pause: 16:26 / 16:38 careonex_voice rename and split · 20:53
`9b258df` browser UI · 21:07 `57575f1` first CI + repo rename · 21:38 PR #2 · 22:02 `804cb13` the page becomes
`src/web`. Tag READ IN CODE git.
SAY: Just after midnight, the new main and a validation harness: a script that sends real caller-style questions through the whole chain and scores the answers. Forty minutes later, the validate step, between chunk and K B sync. At eight in the evening, the merge you just saw.

SHOW: (4) 20:51 `87b87f0`: "Milestone 2 layout: services/ becomes src/ as in the course template (one container per
step, Dockerfile + uv pyproject + README + tests each)". Every treemap label flips from `services/…` to `src/…` in one
animated rename; the S03 drawer anatomy is stamped "born 10-19".
SAY: About forty minutes later comes the landmark that gave the repository its shape. The services folder became source, as in the course template: one container per step, each with a Dockerfile, a uv project, a README and tests. The same evening brought the browser page, which became the web folder, and the first file that runs the tests on every push.

SHOW: (5) 22:13 Nova 2.5 the default; caption "the switch rides in the logo commit a86e1ec; see its message body".
CODE(`src/voice/careonex_voice/providers/nova_sonic/config.py:6-8`): "Nova 2.5 Sonic since 2026-10-20 (validation run
14: 45/50 against Nova 2's 42/50 …)" and `MODEL_ID = os.environ.get("NOVA_SONIC_MODEL_ID", "amazon.nova-2-5-sonic")`.
Small caption "the night of 10-19 ET = 10-20 UTC". Tag READ IN CODE.
SAY: And at a quarter past ten, Nova two point five became the default voice model. The switch rides inside a logo commit, so you have to read its message body to find it. The code comment says since October twentieth, because the deciding run was logged in UTC, where it was already the next day.

SHOW: The scoreboard (~30 s): a stepped bar chart, x = run number, y = share passed, bank size on each bar: 9/11, 10/11,
11/11, 14/14 ×6, then the bank jumps to 50 (bars rescale with a visible "the test got harder" jolt), 36, 39, 38 (RED
dip), 41, and, after midnight UTC, 45/50 (Nova 2.5) beside a ghost bar 42/50 (Nova 2 rescored). Run times labelled
UTC. Tag TEAM NOTES (`docs/validation/2026-10-19-pipeline-validation.md`).
SAY: Now the scoreboard behind that decision. Run one passed nine of eleven questions; run three, all eleven. The bank grew to fourteen and stayed perfect for six runs. Then it jumped to fifty, and the test got harder: thirty-six, thirty-nine, then thirty-eight, a step back, then forty-one. And after midnight, Nova two point five: forty-five of fifty, against forty-two for Nova two, rescored.

SHOW: The run 12 bar gets a note: "+2 fixed by curated content, −4 slipped on variance and exact-word checks" (TEAM
NOTES `:724-735`). Then the YELLOW "$2,982" on the left, "two thousand nine hundred eighty two dollars" on the right, a
`≠` between them that turns into `=`; CODE(`…pipeline-validation.md:843-847`). Tag TEAM NOTES.
SAY: Why the dip in run twelve? New curated content fixed two questions, and four slipped back on variance: the model words things differently each run, and some checks wanted exact words. And our running example is on this board. Nova two point five first scored only forty-two, because it spelled the numbers out, two thousand nine hundred eighty two dollars, in words, while the checks expected digits. Once the harness learned to read spelled numbers, it scored forty-five.

SHOW: The anatomy stamp "born 10-19" again, with three arrows out of it: "same six parts in every folder", "the TF finds
the API service where the template says", "Dockerfiles, Compose, CI all point at these paths". Then the `milestone2`
flag lights at `f2b9f1e` (10-20). Chips "see E3 · E6 · E11".
SAY: So why does a rename count as a milestone? Because the shape is a promise. Every folder now has the same six parts, a teaching fellow finds the API service where the template says it is, and every later file, from Dockerfiles to CI, points at these paths. The next evening, the Milestone two flag went up.
PONDER(8 s, "Nova 2.5 beat Nova 2\nby 3 points out of 50,\none run each.\nIs that enough to switch?")

SHOW: The run 12 dip pulses next to the 3-point gap; then a GREEN line from the report (TEAM NOTES `:854-856`): "not
one Nova 2.5 reply contained a forbidden phrase". PURPLE INFERRED note "repeat both runs to settle the 3 points".
SAY: Not by the score alone: run twelve just showed that one run wobbles by a few points. The stronger evidence is another line in the report: not one Nova two point five reply contained a forbidden phrase, while those slips had survived every Nova two run. Repeating both runs a few times would settle the three points.

---

## S11 · November, the cloud month — `s11_november.py` · `November`

SHOW: The swimlane ribbon walks 10-20 → 11-12; presence dots only. 11-04 one GOLD dot ("SageMaker for Milestone 3",
the permission staircase climbs one rung); 11-05/06 Helen's hollow dashed cluster ("not merged" → S13); 11-06 WHITE
dashed dots ("Claude": reranker trainer, evaluation toolkit). Tag READ IN CODE git.
SAY: November is when the team rented the cloud. On November fourth, the team's permissions gained SageMaker. On the fifth and sixth, Helen worked on two branches we will come back to. And on the sixth, the reranker trainer and an evaluation toolkit arrived.

SHOW: 11-11, a tall team-total bar: "38 commits (ET), all six names". Each landmark dot spawns a chip: M3 plan + cross-
encoder inside retrieve → E7 · deploy image + ECS Express request → E8 · API key, /rerank, JSON errors (PR #8) → E9 ·
EMF metrics (`what_is("EMF metrics", "metrics written as structured log lines that CloudWatch turns into graphs")`),
dashboard and alarms as files → E10 · Marco's SageMaker pipeline (PRs #5–#7) → E7 · permission set widened → E5. 11-12:
the `milestone3` flag at `3fbe08a`.
SAY: Then November eleventh, the busiest day of Milestone three: thirty-eight commits, from all six names on the ribbon. Each one opens a later episode. The Milestone three plan and the cross encoder inside retrieve: episode seven. A deployable image, and a request for the cloud service: episode eight. An API key, a rerank endpoint and clean errors: episode nine. Metrics written as log lines that CloudWatch turns into graphs, plus a dashboard and alarms kept as files: episode ten. Marco's SageMaker training pipeline: episode seven again. And wider permissions: episode five. The next day, the Milestone three flag went up.

SHOW: V-O3, the first two steps of the staircase: 12,155 (M2 tip) → 20,623 (M3 tip), "+8,468 code, nearly all
offline", the growth coloured by job: evaluation +4,593 and reranker +3,159 (GREY-BLUE), retrieve +687 (BLUE: serving
the model, the key, /rerank, metrics), voice +29. Tests WHITE hatched beside them (5,801 → 10,742). Tag MEASURED.
SAY: Here the point is the shape of the growth. In three weeks, the code grew from about twelve thousand lines to about twenty thousand six hundred, by two thirds. And almost none of it is on the call path. Evaluation grew by about forty-six hundred lines, and the reranker arrived with about thirty-two hundred: both measure and improve. Retrieve grew by about seven hundred, to serve a trained model behind a key and report its own timings. Voice grew by twenty-nine lines.

---

## S12 · The M4 week — `s12_m4_week.py` · `MFourWeek`

SHOW: The ribbon walks 11-19 → 11-28; the M4 band fills. 11-19: three WHITE dashed dots (the M4 plan, the guides) and
a merge. 11-23: the busiest M4 day, "23 commits, three people": lint (`ruff.toml`, auto-fix, hand fixes,
blame-ignore), the frontend page, compose and mock mode, the integration and browser tests. 11-26: "20 commits" (CI
and the design doc). 11-27: the page's follow-ups. 11-28: the tip `b75a300`. Tag READ IN CODE git.
SAY: Milestone four is the week the app became something a stranger can start and a robot can check. On November nineteenth came the plan and the guides. On the twenty-third, the busiest day of the milestone, three people landed their first pieces: lint rules and the new page, mock mode and the Compose files, and the integration and browser tests. On the twenty-sixth, twenty more commits, among them the CI workflow and the design document. The twenty-seventh polished the page, and the twenty-eighth is the tip.

SHOW: "You shipped this" beat. One `#9FB4FF` thread runs through Conny's lane from October to November.
CODE(`src/voice/careonex_voice/providers/__init__.py:53-63`): the `PROVIDERS` table, `nova`, `openai`, `elevenlabs`
(10-18), then the fourth entry `ProviderSpec("fake", "Scripted provider for mock mode: no model, one real
lookup_program_info call", …)` (11-23) slides into the socket the October table left open; from it, arrows to `just
demo`, to CI's `system` job, and to a TF's laptop. Tag READ IN CODE; MEASURED (`git log -L`).
SAY: And here is something you built twice without noticing. The provider table you wrote in October has three entries: Nova, OpenAI and ElevenLabs. On November twenty-third, a fourth slid into the same socket: fake, a scripted provider with no model and no credentials, which still makes one real lookup. That one line is what makes just demo work, what the browser tests in CI run against, and what lets a teaching fellow run a call on a laptop with no AWS.

SHOW: V-O3 third step: "+531 code, +1,589 tests"; a balance scale tips toward tests. Then, for two seconds, the five
M4 deliverable cards (typed questions over /api/ask · loading, error and empty states · data-testids · mock mode with
the fake provider · one-command start), chip "see E12". Tag MEASURED; TEAM NOTES.
SAY: The staircase's last step is small: about five hundred thirty lines of code, and about sixteen hundred lines of tests. Three lines of tests for every line of code. Little new code, then, but new things a grader can see: typed questions, a page with loading, error and empty states, test ids, mock mode, and one command to start it all.

SHOW: V-M2 `ThreeNames` for `.github/workflows/ci.yml` only: three rows fill one at a time: "who answers for it: the
plan" (TEAM NOTES `docs/milestone4/team-tasks/README.md:71-75`), "who wrote it: git author, one commit" (MEASURED),
"who pressed merge: GitHub" (MEASURED). Matching rows get a quiet WHITE tick; a differing row a soft amber outline,
never RED. Then a GREEN card: "What the team should say: the named owner can explain it, and the person who wrote it
can too." Chip "see E12".
SAY: One last idea, gently, with one file as the example. For the CI workflow, three sources give three names. The plan names who answers for it. Git names who wrote it. GitHub names who pressed merge. In our repository, those are not all the same person. That is not wrong. It is a thing to know before the teaching fellow asks: the named owner should be able to explain the file, and so should the person who wrote it. Episode twelve turns that into a to-do.

---

## S13 · Work that didn't ship, and one stale line — `s13_read_history.py` · `ReadHistory`

SHOW: V-G2's side branches light: `refusal_agent` (28) and `submissive_agent` (2), GREY dashed, ending in mid-air with
a small RED "not merged" tick; subjects trimmed: the receptionist prompt, the agent that speaks first, the phone-number
confirmation gate, the two-stage call. GIT(`git merge-base --is-ancestor 79dbabc origin/milestone4; echo $?`) → `1`;
GIT(`git rev-list --count ^origin/milestone4 origin/refusal_agent origin/submissive_agent`) → `29`. Pins: the tags
`refusal_agent-pre-intake-rework`, `submissive_agent-2026-11-05`. Tag MEASURED.
SAY: Not everything ships. Helen's two persona branches tried an agent that greets the caller first, a phone number check, and a two-stage call. Twenty-nine commits, kept as branches and tags, not merged. That is normal, and git keeps them safe.

SHOW: GIT(`git rev-list --count origin/main..origin/milestone4`) → `71`; the `main` flag slides along the line to
`b75a300`; `what_is("fast-forward", "catching a branch up by just moving its name forward, because nothing
diverged")`.
SAY: And main is not the latest code: it sits seventy-one commits behind Milestone four. Catching it up would be a fast-forward, just moving the name forward, because nothing diverged.

SHOW: GIT(`git blame -L 351,351 --date=short README.md`) → `4aac8dc (Claude 2026-11-12 351) … The service stays up
until Milestone 3 is graded.` beside a RED stamp "deleted 11-26" (TEAM NOTES `docs/testing.md:166`). Rule on screen:
"a line written before the event it describes may be stale". Two small cards: `docs/OPEN_ITEMS.md` (last touched
10-19) still lists the M2 screenshot as "to write"; `providers/__init__.py:56` still says "Amazon Nova 2 Sonic". Chip
"fix before 12-01: see E12". Tag READ IN CODE + MEASURED.
SAY: One habit is worth keeping before the deadline: when a document says something, check when that sentence was written. Git blame shows that the README line promising the service stays up until Milestone three is graded was written on November twelfth. The service was deleted on November twenty-sixth. A line written before the event it describes may be stale.

---

## S14 · Birth certificates and recap — `s14_recap.py` · `Recap`

SHOW: V-B `BirthCertificates` (~25 s): one row per folder (born date ET, milestone badge, commit small, one-line
"because"), filling top to bottom while the ribbon cursor runs 10-04 → 11-26 (rows from the BRIEF table: data,
extract, chunk, kb-sync, retrieve, voice 10-04 · evaluation 10-16 · validate, web, tests.yml 10-19 · reranker 11-06 ·
deploy 11-11 · fake.py, tests/integration, tests/system 11-23 · ci.yml 11-26). Tag MEASURED; READ IN CODE git.
SAY: Every folder has a birth certificate. Four of the library's five steps, retrieve and voice were born on October fourth, in the first surviving commit. Evaluation arrived on October sixteenth, with Marco's branch. Web was born on October nineteenth: a browser page instead of the laptop microphone. The reranker came on November sixth, because Milestone three asked for a trained model. And the CI workflow on November twenty-sixth, to lint, test and build on every push.

SHOW: The treemap in job colours with the lit call path; the ribbon with three stairs; the two springs as a thumbnail.
Recap lines tick in: 3 jobs (15 / 28 / 52 %) · ≈ 28 % on the path, ≈ 20 % runs · 1 anatomy, 4 exceptions · 2 springs,
1 river · 10-19 set the shape · M3 grew the measuring, M4 the proof · plan = owner, git = author, GitHub = merger.
SAY: To recap. The code has three jobs: build the library, answer a caller, and measure and improve, the biggest, about half. About a quarter is on the call path, and nearer a fifth runs. Every service folder has one anatomy, with four exceptions. Two springs became one river on October nineteenth, the day the repository got its shape. November grew the measuring; Milestone four grew the proof. And the plan names owners, git names authors, and GitHub names who pressed merge.

SHOW: "Test yourself": the six recap questions from the BRIEF, one at a time, ~4 s each; answers in `exercises.md`.
End card: `b75a300` small, "next: E3 · from your mouth to Nova".
SAY: Now test yourself. Pause on each question, and answer it out loud. The answers are in the exercises file.
