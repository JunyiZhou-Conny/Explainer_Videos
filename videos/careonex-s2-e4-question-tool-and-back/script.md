# CareOneX S2 E4 · One question II: the tool call, retrieve and the way back — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`). Watch after E1 and E3. Next: E5.
Plan and every fact: `BRIEF.md` (this folder). Evidence per on-screen fact: `SOURCES.md`.

Audience: Conny first (knows RAG deeply; has watched E1 and E3; wrote mock retrieve, the fake provider
and the integration test that counts two Bedrock calls; new to infra), then any teammate who knows
Python and RAG. Goal: after E4 the viewer can say who makes the HTTP call (our `web` container, not
Nova), write the exact `/retrieve` request, walk retrieve's nine stops (two Bedrock calls, not one),
read the answer JSON, say what the voice side does to the passages (newest first when rerank is off),
name the three events back to Nova, the six roads to "I could not verify", which intake rules code
enforces, and narrate the 19-stage strip with who decides and what costs money.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as
subtitles (Chinese above, English below). Repo facts at CareOneX `milestone4` @ `b75a300`.
Measured numbers come from the 2026-11-30 scratch run (`checks/`: real retrieve and voice code,
**fake Bedrock with passages we chose**), no AWS.

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE).
Colours (BRIEF "Colours"): `web`, `retrieve` and our code BLUE (voice library and reranker lighter
BLUE, tag LIBRARY; reranker dashed) · doors/ports, HTTP arrows and the Nova stream PINK · passages
GREEN folded cards (curated ones with a WHITE pushpin) · AWS ORANGE (dashed boundary) · the question
YELLOW · errors / dropped RED · `superseded` GREY tray · money GOLD (coin slot per call, stopwatch on
the Nova line) · `toolUseId` WHITE claim ticket · INFERRED PURPLE · ribbon: Nadir GOLD, Caroline
PINK, Conny `#9FB4FF`, Marco TEAL, Helen GREY.

Conventions (as in E3):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps,
  subtitle cues and the Chinese alignment).
- Spoken forms: "MLTSS" (letters), "JACC", "tool use I D" for `toolUseId`, "top K", "the x API key"
  for `x-api-key`, "U R L lib" for `urllib`, "Fast API", "slash retrieve" for `/retrieve`, money as
  "2,982 dollars". The screen keeps the exact spelling.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)`
  (silent timer); the card is removed at the start of the next block. Five in the video.
- Quick checks: the question card appears with the SAY that asks it; the answer card replaces it at
  the anchor word of the answer ("Yes.", "No.", "Web itself", …). No timer.
- Fake-panel rule: every scratch panel carries "scratch · fake Bedrock · 2026-11-30" in its corner;
  every mock panel "mock · `just demo`". `knowledge_base_id` is always drawn `<KB_ID>`.
- Journey tracker at the top: `web (toolUse) · voice tool · /retrieve · retrieve · Bedrock KB ·
  retrieve · voice tool · Nova · page`. Part 1 lights the first five, Part 2 the rest; in S11 it
  switches to `save_intake · gate · file`. No tracker in S01's first two blocks or on S13.

Parts: **Part 1 · Out to the library** = S01–S06; **Part 2 · Back to the voice** = S07–S13.
The seam: retrieve's JSON leaving port 8080 (S06 ends on the funnel and ponder P3).

---

## S01 · Sources before speech — `s01_sources_first.py` · `SourcesFirst`

SHOW: Cold open, no tracker. A schematic GREY browser window (tag `illustration` · INFERRED timing,
"capture A9 settles it"): the YELLOW user bubble "What is the income limit for MLTSS in New Jersey?";
a spinner "Checking program information…"; five GREEN source cards slide into "Helpful resources" in
the voice order: card 1 pinned "Income limit 2026: $2,982 per month for a single applicant", card 2
the curated JACC card with a small RED "?" (it stays until S06); then, a beat later, the CareOneX
bubble "MLTSS's income limit in 2026 is…" and the first audio crates.
SAY: You ask: What is the income limit for MLTSS in New Jersey? A small spinner says: Checking program information. Then five source cards slide into the page. The first one reads: income limit 2026, 2,982 dollars per month. The second one is about a different program, JACC. Hold on to that. Only after the cards are in place does the voice begin.

SHOW: A big RED "?" over the gap between the cards and the first audio crate.
SAY: The page shows the evidence before the speaker says it. Is the page reading the future?

SHOW: A timeline, time left to right, three lanes: `voice_session.py` (a GREEN stamp
`record["output"] = result_json`, then three WHITE envelopes "send to Nova"), the bridge (tick marks
every 0.12 s; the next tick picks up the record → cards to the page), Nova (a long "reading 8 KB ·
generating" bar before the first `audioOutput`). Code panel `voice/voice_session.py:277-279` and
`src/web/server.py:270-272, 293`. Tags READ IN CODE; "cards usually first" INFERRED.
SAY: No. Three lines of the voice session explain it. When the tool's answer comes back, our code first writes it into the call record. Only then does it send it to Nova. The bridge glances at that record every 120 milliseconds, and forwards anything new to the page. Nova, meanwhile, still has to read about eight kilobytes of passages and generate speech. The page isn't early. Nova is busy.

SHOW: Card "Written down first, said out loud second." Inset (WHITE): E3's measured mock timeline,
the beep crates ~65 ms before `tool finished` (MEASURED, E3), label "mock · `just demo`". Calendar
ribbon: 10-04 · Nadir · lookup tool, record first (`c7aa75f`); 10-08 · Caroline · record found by
`toolUseId` (`fbdeb53`). Quote chip `design.md:491-492` "the sources often appear on the page before
the caller hears anything" (TEAM NOTES).
SAY: Written down first, said out loud second. And here is the proof that this is a race, not a promise. In mock mode, episode 3 measured the fake voice's beep arriving about 65 milliseconds before the cards, because the fake has no model to wait for. Same code, different winner.

SHOW: V-A, the E4 layout: GREY laptop (browser, BLUE `web` with the LIBRARY box `careonex_voice`,
BLUE `retrieve` with PINK door 8080, now lit) and the dashed ORANGE AWS side (Nova 2.5 Sonic on the
thick PINK double line; Bedrock Knowledge Base → Titan → S3 Vectors `program-kb`; a small S3 box).
The YELLOW token runs `web` → ① → `retrieve` → ②a ②b (GOLD coin slots) → KB → back. A ghost of the
19-cell strip flashes at the bottom.
SAY: In this episode we follow the moment Nova says: let me check. Out of the stream, across one HTTP request, through nine stops in retrieve and two searches in AWS, and back. Along the way we meet the rules our code refuses to leave to the model. At the end, the whole journey fits on one strip of nineteen stages, and only a few of them cost money.

SHOW: The tracker slides in. Two rule chips: "exact numbers: scratch runs · fake Bedrock · free
(MEASURED)" and "not watched live = tagged INFERRED".
SAY: One rule for the whole episode. Exact numbers come from runs on a laptop with Bedrock faked. Where we haven't watched the real thing, the tag says so.

---

## S02 · "Let me check" is an event — `s02_claim_tickets.py` · `ClaimTickets`

SHOW: The menu card: four tool names in monospace (`lookup_program_info`, `intake_next_question`,
`save_intake`, `set_conversation_language`, `voice/tools.py:128`); under it the prompt's line "RAG ON
DEMAND: Call lookup_program_info for a complete specific factual question … Do NOT call retrieval
for greetings …" (`voice/prompt.py:79-88`) and the tool description's "Only use for a complete
factual question…" (`tools.py:22-30`). Tracker lights `web (toolUse)`.
SAY: First, what Nova was given. When the line opens, our code hands Nova a menu of four tools: lookup program info, intake next question, save intake, and set conversation language. The system prompt adds a rule called RAG on demand: call the lookup for a complete, specific factual question, and not for greetings.

SHOW: A GREY tag over the menu: "Nova's choice: prompt only, no code check". A chip
`just smoke --expect-tool` with a small "checks afterwards" arrow. Tags READ IN CODE; TEAM NOTES
(`docs/retrieve-voice-request-path.md:144`).
SAY: Notice what is missing. No line of our code forces a lookup. Whether Nova looks something up, and with which arguments, is Nova's choice, steered only by the prompt and the tool's description. That is why the smoke test has a flag called expect tool: it checks afterwards that a lookup really happened.

SHOW: V-C brackets from E3. On Nova's column a WHITE `toolUse` envelope arrives: `{"toolName":
"lookup_program_info", "toolUseId": "<tool-use-id>", "content": "{\"query\": …}"}`. Nothing is
revealed yet.
SAY: Now Nova wants a fact. Predict before we look: who opens the network connection? Nova, AWS, or our web container?
PONDER(8 s, "Nova wants a fact. Who opens the network connection:\nNova, AWS, or our web container?")

SHOW: Answer card "Our `web` container." The envelope is unfolded: `toolName`, the `toolUseId`
drawn as a WHITE claim ticket with a perforated edge, `content` as a JSON string. Code
`nova_sonic/session.py:140-141` (`elif "toolUse" in event: self._start_tool(event["toolUse"])`).
Course chip GREY "AC215 L6 09:36 · the model writes the call".
SAY: Our web container. Nova doesn't call anything. It asks, by name, on the line we opened: a tool use event with the tool's name, a ticket number called the tool use I D, and its arguments as a JSON string. Nova never learns that there is a retrieve service, a port, or an HTTP request.

SHOW: The clerk (`_start_tool`) tears a WHITE ticket off a roll, stamps it, pins a record card on a
board `tool_calls` (`name`, `toolUseId`, `input`, `requested_at`, `result_sent: false`) and hands the
job to a runner labelled "asyncio task" (`voice_session.py:121-130`,
`asyncio.create_task(self._run_tool(…))`). Meanwhile the conveyor of 32 ms GREEN audio crates keeps
moving along the PINK line.
SAY: Our session writes the request down. A record card goes on a board: the tool's name, the ticket, the input, the time, and result sent, false. Then it starts a separate asyncio task for the job, so audio keeps flowing both ways while the lookup runs.

SHOW: Counterfactual, 5 s, RED frame "what if": the cook (event loop) picks up the phone himself;
the crate conveyor freezes, a 1.2 s silence bar grows on Nova's side. Rewind. The runner walks to a
side room "helper thread" and makes the phone call there (`tools.py:139`,
`run_in_executor(None, lookup_program_info_sync, args)`); the conveyor keeps moving.
SAY: The task hands the slow, blocking part, the HTTP call, to a helper thread. Why bother? Remember the one cook from episode 3. If he made the phone call himself, the audio conveyor would stop for about a second, and Nova would hear silence. So the cook hands the phone to a runner, and keeps stirring.

SHOW: Quick check q1 card: "While the lookup runs, does your audio still reach Nova?" → answer card at
"Yes.": "Yes: the tool has its own task."
SAY: Quick check: while the lookup runs, does your microphone audio still reach Nova? Yes. The tool has its own task, and the stream never waits.

SHOW: Two tickets issued in order, `tu-slow` then `tu-fast`; two runners; the fast one returns first.
Each answer is clipped to its own record card, found by its ticket; three envelopes leave for Nova
with the matching ticket number each. WHITE note "Nova always got the right ticket (since 10-04)".
SAY: Now two lookups at once: a slow one, then a fast one. The fast runner comes back first. Each answer goes back to Nova stamped with its own ticket number, and that has been true since the very first day.

SHOW: RED inset "before 10-08": the answer is written to "the newest card" (`tool_calls[-1]`); the
slow answer overwrites the fast call's card; the slow call's card stays empty; the page and the smoke
report show the wrong thing. Then the fix: lookup by ticket (`voice_session.py:68-71`, "a record is
found by its toolUseId (never "the last one")"). Stamp "10-08 · Caroline · `fbdeb53`". Caption: test
`test_overlapping_tool_calls_keep_their_own_outputs` (`src/voice/tests/test_tool_results.py:22`).
SAY: What Caroline fixed on October 8 was our own notebook. Before that, each answer was written onto the newest record card. With two overlapping lookups, the slow answer overwrote the fast call's card, and the slow call showed nothing, on the page or in the smoke report. Now each answer goes onto the card found by its ticket, and a test pins it: overlapping tool calls keep their own outputs.

SHOW: The bridge's lighthouse from E3 sweeps the board (`server.py:270-281`), sees a record with no
`output` and sends a WHITE note `{"type": "tool", "state": "running"}`; the schematic page shows the
spinner "Checking program information…" (`app.js:63`). Tracker lights `voice tool`.
SAY: Last, the bridge's lighthouse sweeps the board. It sees a record with no output yet, and sends: tool, running. The page shows the spinner: Checking program information.

---

## S03 · Building the question — `s03_building_the_question.py` · `BuildingTheQuestion`

SHOW: Nova's arguments as four YELLOW tags dropping onto a workbench: `query: "What is the income
limit for MLTSS in New Jersey?"`, `program: "MLTSS"`, `age: "74"`, `county: "Monmouth"`. PURPLE tag
"which arguments Nova really passes: INFERRED (A9)".
SAY: Nova's arguments arrive as four values: the question, the program, MLTSS, the age, 74, and the county, Monmouth. The model gives arguments. Our code decides what actually reaches the search.

SHOW: `build_lookup_query` (`voice/knowledge/retrieval.py:39-54`) glues `age` and `county` onto the
YELLOW bubble as smaller YELLOW tags: *"…New Jersey? (person aged 74; Monmouth County)"*; `program`
slides into its own slot labelled "→ a filter (stop ③)". Scratch output line
`build_lookup_query -> 'What is the income limit for MLTSS in New Jersey? (person aged 74; Monmouth County)'`.
SAY: A function called build lookup query glues the age and the county onto the question, as a short tail in brackets: person aged 74, Monmouth County. The program goes into its own slot. It will become a filter in retrieve.

SHOW: Quick check q2: "Why is age glued into the text, not sent as a filter?" → at "Because":
"No 'age' label on the shelves; filters match exact labels only."
SAY: Quick check: why is the age glued into the text, instead of sent as a filter? Because there is no age label on the shelves. S3 Vectors filters only match exact labels, but text can still steer the search.

SHOW: A tag `county: "New Jersey"` hits a gate `normalize_county` (`voice/counties.py:21-28`) and comes
out `None`; nothing is glued on. A WHITE sticky note gets a new line: *"'New Jersey' is not a New
Jersey county, so no county was used; ask which county if it matters."* (`retrieval.py:176`). Beside
it the tool description (`tools.py:43-44`): "Never the state name 'New Jersey' and never a town".
Stamp "10-08 · Caroline · `normalize_county`".
SAY: Now the trap. Sometimes the model passes the state as the county: New Jersey. The tool's description says never do that, and the code enforces it anyway. A function called normalize county accepts only real county names, and for New Jersey it returns nothing. So no county is glued on. Instead, one line is added to the guidance note: New Jersey is not a county, so ask which county, if it matters.

SHOW: Code panel `voice/smoke.py:3-4`, the fixture question "My mother lives in New Jersey…"
highlighted.
SAY: This is not a rare case. The fixture question in our own smoke test literally says: My mother lives in New Jersey.

SHOW: The intake side: a speech bubble "mom mouth" → `possible_county` → "Monmouth?" → the tool returns
`{'field': 'county', 'ask': 'Did you mean Monmouth County?', …}` (scratch). The suggestion is drawn
dashed until a caller bubble "Yes, Monmouth." makes it solid. Stamp "10-16 · Marco · ported
county hints".
SAY: Counties also turn up on the intake side, misheard. The caller says something that sounds like mom mouth. A helper suggests Monmouth, but the answer is a question: Did you mean Monmouth County? A phonetic guess is never an accepted county until the caller confirms it.

SHOW: Two arrows into one box `build_lookup_query`: "voice tool" and "evaluation/". Stamp "11-06 ·
pulled out so evaluation sends the same query" (`retrieval.py:42-44`). Card: "test queries =
production queries".
SAY: One more detail. Build lookup query was pulled out into its own function on November 6, so that the evaluation code sends exactly the same query as the voice tool. Test queries are production queries.

---

## S04 · The request, literally — `s04_the_request.py` · `TheRequest`

SHOW: V-A. The YELLOW token leaves the LIBRARY box inside `web`; label `lookup_program_info_sync` on the
helper thread. A small JSON body assembles beside it (`retrieval.py:77-91`): `query` (the glued
question), `top_k: 5`, `search_mode: "baseline"`, `program: "MLTSS"`. Tracker lights `/retrieve`.
SAY: The tool itself is one function, lookup program info sync, running on that helper thread. It builds a small JSON body: the glued question, five passages wanted, the search mode, baseline, and the program, if Nova named one.

SHOW: The envelope opens (E1's anatomy, chip "see E1"), the scratch capture verbatim (MEASURED,
scratch corner): `POST /retrieve HTTP/1.1` · `host: 127.0.0.1:<port>  ← in Compose: retrieve:8080` ·
`content-type: application/json` · `content-length: 155` · `user-agent: Python-urllib/3.13  ← 3.12
in the container` · blank line · the body. Code `retrieval.py:30-36` (`_post_json`).
SAY: Then it makes one POST with U R L lib, Python's own built in HTTP client. No framework. Here is the request as it arrived in our scratch run. The request line: POST slash retrieve. A content type of JSON. A body of 155 bytes. And a user agent that simply says Python U R L lib.

SHOW: The PINK arrow ① labelled `http://retrieve:8080/retrieve`; a tiny phone book "retrieve → the
retrieve container (Compose DNS)" (`docker-compose.yml:145-146`).
SAY: The address is retrieve, port 8080. Retrieve is a Compose service name, the same name lookup you met in episode 1. Inside the web container, Compose turns that name into the retrieve container.

SHOW: Quick check q3: "Inside `web`, what does `localhost:8080` reach?" → at "Web itself": "`web`
itself: nothing listens on 8080 there (E1)."
SAY: Quick check: inside web, what would localhost 8080 reach? Web itself, where nothing listens on 8080.

SHOW: An empty header slot with a dashed outline: `x-api-key: …` "only when
`CAREONEX_RETRIEVE_API_KEY` is set: M3, against the cloud · never in `just up`". Stamp "11-11 ·
Helen · key header (`c2268a0`)".
SAY: There is an empty slot for one more header: the x API key. The voice tool adds it only when a key variable is set. Helen added that on November 11, for Milestone 3, when retrieve ran in the cloud. In just up, it is never set.

SHOW: A WHITE stopwatch on arrow ①: "12 s" (`voice/config.py:9-10`, `RETRIEVE_TIMEOUT_S`). Code
comment panel `retrieval.py:78-81` (~1.2 s per lookup vs a 1 s turn target; TEAM NOTES).
SAY: A stopwatch rides on the arrow: twelve seconds. That is the longest the tool waits before it gives up and says so. Why only one search mode, with no extras? A comment in the code says a single lookup already takes about 1.2 seconds, against a target of one second per turn. So the default is baseline, and the slower feedback mode is opt in.

SHOW: Card "why a separate service?" (chips "see E6", "see E8, E9"): three reasons appear one by one —
two callers at the same door (the voice tool; the typed box, S12, `server.py:132-156`) · the AWS
libraries and the reranker live inside `retrieve` · M3: `retrieve` alone moved to the cloud
(`<SERVICE_URL>`), the voice stayed on the laptop. A side note: `evaluation/` imports the library
(`evaluation/intent_parent_experiment.py:33`).
SAY: Now a fair question. In episode 3, the voice agent turned out to be a library inside web. So why is retrieve a separate service, reached over HTTP? Three reasons. First, more than one caller uses the same door: this voice tool, and the typed question box we'll meet later. Second, retrieve carries the AWS libraries and the reranker, so web doesn't have to. Third, in Milestone 3, retrieve alone moved to the cloud, while the voice stayed on the laptop. Same request, different address.

SHOW: The evaluation box imports `careonex_retrieve` directly (dotted arrow, no door).
SAY: The evaluation scripts don't even use the door. They import the same retrieve code as a library.

---

## S05 · Retrieve's nine stops — `s05_nine_stops.py` · `NineStops`

SHOW: The BLUE `retrieve` box fills the screen; behind door 8080 five labelled counters: `/`,
`/health` ("I'm alive"), `/retrieve` (searches), `/rerank` (re-orders; 503 when off), `/corpus`
(lists documents in S3). GREY footnote chip "+ FastAPI's own `/docs`, `/openapi.json`, keyless, see
E1/E9". Code `retrieve/app.py:78-158`. Tracker lights `retrieve`.
SAY: Behind door 8080, retrieve is a small Fast API program, and its real work is one function. First, the counters behind the door. Slash, and slash health, just say: I'm alive. Slash retrieve searches. Slash rerank re-orders passages you hand it, and answers 503 when reranking is off, as it is in just up. Slash corpus lists the documents in S3.

SHOW: Lock icons appear on `/retrieve`, `/rerank`, `/corpus`; GOLD coin slots on `/retrieve`
(Bedrock) and `/corpus` (S3).
SAY: Three of them need the key: retrieve, rerank and corpus. Two of them can cost money, because they call AWS: retrieve asks Bedrock, and corpus reads S3.

SHOW: V-E4b: a swimlane of nine numbered stop plates inside `retrieve`, each with its file and lines in
small monospace (① key `api/auth.py:27-33` · ② validate `api/models.py:16-25` · ③ filter
`retriever.py:185-199` · ④ ask for 10 + curated · ⑤ table rows · ⑥ `prefer_latest` · ⑦ rerank
(dashed) · ⑧ curated pin · ⑨ cut to 5). Stop ① lights: a bouncer (`dependencies=[Depends(
require_api_key)]`, `app.py:137`). Two runs: no key set → waved through, startup log line "API key
check is off"; key set + wrong header → RED exit `401 {"error":"unauthorized","message":"Missing or
wrong x-api-key header."}`, counter "Bedrock calls: 0" (MEASURED). Stamp "11-11 · Helen · key and
error shape". Course chip "AC215 L18 05:42".
SAY: Now follow our request through nine stops. Fast API runs two checks before our code even starts. Stop one is the key, written as a Fast API dependency: a bouncer at the door. With no key set, as on your laptop, he waves everyone through, and the startup log says so. With a key set, a wrong header gets a 401, and the Bedrock counter stays at zero.

SHOW: Stop ② lights: the body is held against a form (`query` 2–1000 characters, `top_k` 1–20,
`search_mode` one of four). `{"query": "x"}` bounces with a RED exit: `422 {"detail":[{"type":
"string_too_short", … "msg": "String should have at least 2 characters"}]}` (MEASURED).
SAY: Stop two is the form. The body must fit a typed model: a query of 2 to 1,000 characters, top K from 1 to 20, and one of four search modes. A query of one letter bounces with Fast API's own 422. Both refusals happen before anything costs money.

SHOW: Above stop ②, a side door "where is the library?" → `config.py:36-46`: `CAREONEX_KB_ID`, else a
dotted arrow out to the ORANGE S3 box `config/knowledge-base.json` ("written by kb-sync"); before it a
small ORANGE STS desk ("who am I? → account number → bucket name
`ac215-program-kb-<TEAM_ACCOUNT_ID>`"); chip "first lookup only, then cached"; failing both → 503.
SAY: Above stop two there is a side door: where is the library? Retrieve reads the knowledge base I D from an environment variable. If that isn't set, it reads a small note in the team's S3 bucket, which the sync pipeline wrote. To name that bucket, it first asks STS, AWS's who am I desk, for the account number. That happens once, on the first lookup, and then it is remembered. So no I D lives in the code. If neither works, retrieve answers 503.

SHOW: The mock switch `CAREONEX_MOCK=1` below the lane: thrown, stops ③–⑨ grey out and a dashed
ORANGE FAKE box with 14 GREEN cards answers (`app.py:140-141`; `queries_used: []`). Stamp "11-23 ·
Conny · mock branch (`cabdaab`)". Switch back.
SAY: In mock mode, this is where the request is diverted. You shipped that switch in November: a fake box with fourteen passages answers, and every stop after this one is skipped.

SHOW: Stop ③ lights: "MLTSS" goes into an alias table (`retriever.py:143-161`) and comes out as two
exact labels; the JSON appears in full (MEASURED):
`{"orAll": [{"equals": {"key": "program", "value": "NJ FamilyCare / Medicaid MLTSS"}}, {"equals":
{"key": "program", "value": "All DoAS programs"}}]}`. A side card: "unknown name → no filter, not no
results" (`:164-176`). Course chip "AC215 L5 21:27 · Filters come first".
SAY: Stop three is the filter. S3 Vectors can only match labels exactly, so friendly names go through an alias table. MLTSS becomes two exact labels: the program itself, and All DoAS programs, the shared program guide. An unknown name means no filter, never no results.

SHOW: Stop ④ lights: one PINK arrow to the ORANGE KB with `numberOfResults: 10` (`retriever.py:316-317,
433`, "shortlist ten, keep five"); GREY chip "embed + nearest chunks · season 1 E2 / AC215 L5".
The second arrow is not drawn yet.
SAY: Stop four asks Bedrock. Not for five passages, but for ten. Shortlist ten, keep five, because the next stops may remove some. Bedrock embeds the question and finds the nearest chunks. You know that part from season 1, so we won't teach it again.

SHOW: The single arrow pulses; a YELLOW "?" counter "Bedrock searches: ?".
SAY: Pause and predict. This lookup names MLTSS. How many Bedrock searches will it make?
PONDER(8 s, "This lookup names MLTSS.\nHow many Bedrock searches will it make?")

SHOW: Answer "Two." A GREEN born-on card with a WHITE pushpin: "CareOneX curated summary · source_id
`careonex_curated` · written by the team (10-04, Nadir) · figures reviewed 10-19 · its own search
since 10-19", quoted line "Income limit 2026: $2,982 per month for a single applicant"
(`nj_doas_2026_program_limits.md:43`).
SAY: Two. Meet the curated summary: a document the team wrote itself, the 2026 program limits, checked line by line. Nadir added it on October 4, and its figures were reviewed on October 19. Its MLTSS line reads: income limit 2026, 2,982 dollars per month for a single applicant.

SHOW: Two cards side by side: "JACC web page · $1,156" ranked above "curated · up to about $1,090"
(the docstring `retriever.py:287-293`; commit `07712d6`, 10-19). Then the trigger rule: "program
field **or the question text** names a program with a reviewed section" (`:269-277`).
SAY: Since October 19 it gets a search of its own. Similarity alone had once ranked its JACC section below the JACC web page, which carried a different figure: 1,156 dollars, against the reviewed figure of up to about 1,090. So whenever the program, or the question itself, names a program with a reviewed section, retrieve runs a curated search in parallel.

SHOW: The second PINK arrow leaves at the same instant as the first: "helper 1" (curated, filter
`source_id = careonex_curated`, 10) and "helper 2" (main, `orAll` MLTSS filter, 10); both start at
t = 73 ms (MEASURED). Two GOLD coin slots click. WHITE stopwatches on each: 0.30 s. Below them the wall
clock of the whole voice tool: 334 ms, with a struck-through "~600".
SAY: Watch the two arrows leave at the same instant. In our scratch run, each fake search took 300 milliseconds, and the whole voice tool took 334 milliseconds, not 600. Both run at once, so a lookup takes about as long as the slower search, not the sum.

SHOW: Three panels: `API.md:57` "Each /retrieve makes one Bedrock knowledge-base query" (TEAM NOTES,
stale, RED stamp "two"); the `latency_ms` field as a small ruler on the main arrow only, ending where
the main search returns, "stops before the curated answer is collected" (`retriever.py:438, 530,
555-557`); the log line `retrieve 300ms (planning 0ms) mode=baseline status=not_requested
searches=1 k=5 filter=True hits=5 superseded=1 q='What is the income limit…'` (MEASURED) with
`searches=1` circled: "counts query variants, not calls → E10".
SAY: Two Bedrock calls for one lookup, though our API doc says one. And two traps hide the second one. The answer's latency field reads 300, because it times only the main search. And the log line says searches equals 1, because it counts query variants, not calls.

SHOW: Code panel `tests/integration/test_bridge_to_retrieve.py:88-91`, `assert bedrock.calls ==
[fake.SCRIPTED_QUESTION] * 2`; stamp "11-26 · Conny · `1384460`". Course chip "AC215 L9 · three
kinds of test".
SAY: The place where this hidden cost became a visible number is your integration test, from November 26. It asserts exactly two Bedrock calls.

SHOW: Quick check q4 card: "Which of retrieve's five endpoints call AWS?" → at "Slash retrieve":
"`/retrieve` (Bedrock; first time also STS + one S3 read) and `/corpus` (S3; first time STS)."
Stops ⑤–⑨ glow as greyed plates: "next: our rules".
SAY: Quick check: which of the five counters call AWS? Slash retrieve and slash corpus. The first time, each also asks STS who we are, to find the team's bucket. The other three never do. And stops five to nine are ours alone.

---

## S06 · Our rules, not Bedrock's — `s06_our_rules.py` · `OurRules`

SHOW: V-D `TenInFiveOut`: ten GREEN cards fall from the main search into a funnel, rank numbers on
each; a narrower chute beside it delivers the curated cards (WHITE pushpins). Corner sticker "toy
cards to show the rules; in a real lookup these may not fire". Scratch corner. Card "Bedrock decided:
which chunks are near. Everything after: the team's written policy (`docs/decisions/source-precedence.md`)".
SAY: Bedrock decided one thing: which chunks sit near the question. Everything after that is the team's written policy. These cards are toys, chosen to show each rule firing. In a real lookup, some rules may not fire at all.

SHOW: Stop ⑤: a 10-second `illustration`: the state's side-by-side table, three programs in one row,
far from their figures; a column shifts and "JACC" lines up with the MLTSS income figure; a speech
bubble quotes the wrong limit, RED ✗ (INFERRED from the comment `retriever.py:239-240`). Then the
`[toy]` row without `table_verified` is struck RED and drops out (`dropped_unverified`). Stamp
"11-06 · an agent session · table rule (`33ce79e`)".
SAY: Stop five: tables. The state publishes a side by side table that lists three programs in one row, far from their figures. If the columns shift during extraction, JACC can line up with the MLTSS income figure, and Nova would quote the wrong program's limit. So a table row the pipeline could not verify is never delivered. Our toy row is struck out.

SHOW: Stop ⑥ `prefer_latest` (`retriever.py:119-138`): figure cards grouped by program; within MLTSS
the 2026 card sets the bar; the `[toy] An older MLTSS page` (2025) slides sideways into a GREY tray
`superseded`, stamp "superseded by 2026", label "withheld, not deleted — still in the index".
Scratch JSON line `superseded: [{"program": "NJ FamilyCare / Medicaid MLTSS", "year": 2025,
"superseded_by_year": 2026, …}]`. Stamp "10-04 · Nadir · `d735834`".
SAY: Stop six: prefer the latest. Cards that state a dollar figure are grouped by program. Within MLTSS, the 2026 figure sets the bar, and the 2025 figure slides into a tray called superseded. Withheld, not deleted: it is still in the index, and the answer lists it, so you can see what was hidden.

SHOW: Inset, the JACC toy (`checks/policies.py`, MEASURED): "$2,901 · 2025" → tray; "$4,855 · 2026"
kept; "Apply at your county office on aging." (no `$`) kept.
SAY: Only cards with figures compete. A line like apply at your county office on aging has no dollar sign, so it is never withheld, whatever its date.

SHOW: Quick check q5: "The only published figure is from 2025. Withheld?" → at "No.": "No: only an
older figure next to a newer one for the same program."
SAY: Quick check: the only figure the state has published is from 2025. Is it withheld? No. Only an older figure, for a program that also has a newer one.

SHOW: Stop ⑦: the reranker gate, lighter BLUE LIBRARY box drawn dashed, "off in `just up`"
(`rerank.py:25-29`; `docker-compose.mock.yml:14`); the cards pass through untouched. A sign "on in the
M3 deployment and `just serve-cross-encoder` · see E7, E9". Errata chip: `design.md:396-398` "with
the reranker on" → off in `just up`.
SAY: Stop seven is the reranker, a fine-tuned model that would re-order the survivors. On your laptop it is off, although the design doc says otherwise. It ran in the Milestone 3 deployment, and episodes 7 and 9 show where.

SHOW: Stop ⑧: the curated pin (`retriever.py:333-336, 553-562`): the reviewed MLTSS and JACC sections
go on top with WHITE pushpins; the duplicate curated MLTSS card in the main pool fades (dedupe). The
hook's RED "?" flies in from S01 onto the JACC card and is answered: the glued tail "(… Monmouth
County)" with the word "county" circled, and `retriever.py:248` `"county": ("Older Americans Act",
"JACC")`. MEASURED: `curated_section_groups("MLTSS", query)` = `(('MLTSS',), ('Older Americans Act',
'JACC'))`; bare question → `(('MLTSS',),)`. PURPLE "intended? open question".
SAY: Stop eight: the pin. The reviewed sections from the curated search go on top, and the duplicate copy already in the pool fades. And here is the answer to the second card in our hook. Why JACC, for an MLTSS question? Because the voice tool glued Monmouth County onto the question, and the word county is itself a curated alias. So the JACC section is pinned too. Whether that is intended is an open question for the team.

SHOW: Stop ⑨: the funnel's mouth lets exactly five through. Counter with the arithmetic: "main 10 → −1
unverified → −1 superseded = 8 · curated chute: 7 returned → 2 kept · 2 pinned + (8 − 1 duplicate = 7)
→ cut to 5". Final five (scratch): curated MLTSS · curated JACC · MLTSS Application Guidance
2026-04-10 · County Offices on Aging 2026-08-11 · JACC brochure 2026-03-12.
SAY: Stop nine: the cut. Exactly five go through.

SHOW: Part 1's last frame: the five cards at the funnel's mouth, numbered in retrieve's order; the
reranker dashed. YELLOW ponder card.
SAY: That is the end of part one. Five cards leave retrieve in this order. Predict the order Nova hears: the same, reversed, or something else?
PONDER(8 s, "Five cards in retrieve's order.\nPredict the order Nova hears:\nsame, reversed, or something else?")

---

## S07 · The answer JSON — `s07_answer_json.py` · `AnswerJSON`

SHOW: V-A return leg: the JSON envelope flies back up the PINK arrow to `web` with a WHITE "200"
badge. Tracker lights `retrieve` → `voice tool`. It unfolds as a tree, trimmed to two passages:
`query`, `knowledge_base_id`, `filter`, `top_k`, `latency_ms`, `passages[]` (`text`, `score`,
`title`, `program`, `effective_date`, `s3_key`, `rerank_score`, `preferred` …), `superseded`,
`search_mode`, `queries_used`, `rerank_mode`, `rerank_status`, `rerank_error`, `rerank_latency_ms`
(`retriever.py:48-69`). Chip "API.md · Compatibility (`:287-295`)".
SAY: Part two. Retrieve's answer flies back up to web, with a 200. Unfold it, and this is the whole answer, the same shape on every road. The query, the filter, top K, the passages, each with its text, score, title, program and date, and a few diagnostics at the end. The API doc's compatibility section lists the fields the voice side relies on.

SHOW: A blur bar slides over `knowledge_base_id`, stamped `<KB_ID>`.
SAY: One field names our knowledge base. It must never be shown, so every real capture deletes it first.

SHOW: Two rulers: `latency_ms` (main search only, ending before the curated collection,
`retriever.py:438, 530, 555-557`) and `rerank_latency_ms` (rerank only); chip "dashboards: E10".
SAY: There are two latency numbers, because the search and the rerank are timed separately, so a dashboard can tell which one is slow. That's episode 10. And remember: the first one times only the main search. Its timer stops before the curated search is collected, so it can understate the whole request.

SHOW: The M3 deployed answer (`API.md:195-243`, TEAM NOTES, 2026-11-11; KB id already hidden):
curated passage score 0.818, `rerank_score: null`; the $2,982 passage score 0.796, `rerank_score:
3.90`; `latency_ms: 412`, `rerank_latency_ms: 545`.
SAY: Here is an answer the deployed service gave in Milestone 3. The reranker ran: the 2,982 dollar passage has a rerank score of 3.9. The curated passage above it has none.

SHOW: Quick check q6: "Why is `rerank_score` null on the first passage?" → at "Because": "It's the
pinned summary, added after the rerank."
SAY: Quick check: why is the rerank score empty on the first passage? Because it is the pinned curated summary, added after the rerank.

SHOW: Side by side, the mock answer (`mock.py:52-54`, "mock · `just demo`", MEASURED):
`knowledge_base_id: "mock"`, `filter: null`, `queries_used: []`, `latency_ms: 0`, `rerank_status:
"not_requested"`, scores 0.733 … 0.467.
SAY: In mock mode the shape stays, but the search is skipped, so a few diagnostics look different. The knowledge base is called mock, the latency is zero, and the list of queries used is empty.

---

## S08 · Speakable, sorted, with a sticky note — `s08_speakable.py` · `SpeakableSorter`

SHOW: V-E4c: five GREEN cards arrive at a workbench inside `web` (the LIBRARY box). A ghost row above
keeps retrieve's order. Tracker lights `voice tool`.
SAY: Retrieve's JSON is written for programs. Nova reads aloud whatever it is given. So the voice side shapes the passages first, in three moves.

SHOW: Move 1 "clean" (`retrieval.py:110-122`): a bin for blanks and duplicates (none here); a gauge
"≤ 6".
SAY: Move one: clean. Blank cards and duplicates are binned, and at most six are kept. That's one more than we asked for, and harmless.

SHOW: Move 2 "speakable" (`voice/knowledge/passages.py:57-82`): one card flips to its Markdown (`##`
heading, `**bold**`, a bullet, `<br>`, a link, a table) and goes through a press; out come plain
sentences; the unit test's toy table row becomes "JACC; Age: 60+; Income limit 2026: $4,855/mo." (MEASURED; a test input, not the real JACC limit). A
title loses its publisher ("was spoken as the office that decides", `retrieval.py:189-198`). Stamp
"10-08 · Caroline · speakable passages".
SAY: Move two: make it speakable. Markdown is stripped, so Nova doesn't say asterisk asterisk. A table becomes one sentence per row, with each value labelled by its column, as in this toy row from a unit test: JACC, age 60 plus, income limit 2026, 4,855 dollars a month. And publisher names are dropped from titles, because Nova once announced the agency as the one who decides.

SHOW: Move 3 "sort" (`retrieval.py:57-67`): a date ruler, newest on the left. "County Offices on Aging
· 2026-08-11" jumps over "MLTSS Application Guidance · 2026-04-10" (the $2,982 passage). Ghost row
above: retrieve's order.
SAY: Move three is the surprise: sort. With the reranker off, the voice side re-sorts the cards by effective date, newest first. Bedrock's relevance order is replaced. Watch: the County Offices on Aging page, dated August, jumps over the MLTSS guidance from April, the passage that holds the 2,982 dollar figure.

SHOW: The two pushpinned curated cards are lifted to the front. Final voice order (MEASURED): curated
MLTSS · curated JACC · County Offices on Aging · MLTSS Application Guidance · JACC brochure. P3's
answer card: "Something else: newest date first, the reviewed summary in front."
SAY: Then the two pinned, reviewed cards are lifted to the front. So, the answer to the puzzle from part one: something else. Newest date first, with the reviewed summary in front.

SHOW: Stamps: "10-04 · Nadir · newest first (`d88d328`)", "11-11 · Helen · keep the reranker's order
when it ran (`c2268a0`)". Toy panel (MEASURED): `a, b, c, d(preferred)` → not reranked `d, c, b, a` ·
reranked `d, a, b, c`.
SAY: This rule dates from the very first day, October 4, meant to prefer the latest. Since November 11, when the reranker has run, its order is kept instead.

SHOW: Contrast card: "Retrieve's rule (`prefer_latest`): *which* figures are allowed — older ones
withheld. Voice rule (`delivery_order`): *in what order* the survivors are read — newest first."
PURPLE INFERRED tag: "with rerank off, this can push the $2,982 passage below a county-office page;
nobody has measured whether that hurts — try it in `evaluation/`".
SAY: Why two prefer the latest rules, in two services? They answer different questions. Retrieve's rule decides which figures survive. The voice rule decides the reading order. Both were written before there was a reranker whose order was worth keeping. Does newest first hurt answers when the reranker is off? Nobody has measured it. That's a job for the evaluation folder, and maybe for you.

SHOW: A long WHITE sticky note unrolls on top of the stack (`retrieval.py:149-176`), label "guidance ·
2,376 characters" (MEASURED); three phrases highlight as they are read: "one or two short sentences,
ideally under 35 spoken words" · "use the passage marked preferred … otherwise … the latest year, and
say the year" · "Never say 'not eligible' … say who decides … offer the callback".
SAY: Last, a sticky note is clipped on top: the guidance, about 2,400 characters. It carries instructions for this one answer. Keep it to one or two short sentences. Use the passage marked preferred, otherwise the latest year, and say the year. Never say not eligible: say who decides, and offer the callback.

SHOW: The note's last line, appended by code: "Caller facts to check against: person aged 74;
Monmouth County." Chip: `source_url`, `chunk_id` "never spoken; for traceability".
SAY: The note rides with the evidence, because the system prompt is far away, and this note arrives exactly when the answer is composed. Its last line is added by code: caller facts to check against, person aged 74, Monmouth County.

SHOW: Quick check q6b: "If the reranker were on, would the County Offices card still jump ahead?" →
at "No.": "No: with `rerank_status: used` the voice side keeps the reranker's order."
SAY: Quick check: if the reranker were on, would the County Offices card still jump ahead? No. When the rerank was used, the voice side keeps its order, and only lifts the reviewed summary to the front.

---

## S09 · Three events back to Nova — `s09_three_events.py` · `LetterInEnvelope`

SHOW: V-C's TOOL block, now solid (E3 drew it dashed "E4"): `contentStart` (type TOOL, role TOOL,
`toolResultInputConfiguration.toolUseId` with the WHITE claim ticket from S02 clipped to it) →
`toolResult` → `contentEnd`, under a fresh content UUID (`events.py:55-78`). Tracker lights `Nova`.
SAY: Now the answer goes back to Nova, on the same line, as a short bracket of its own. Three events. Content start opens a tool block and names the ticket: the same tool use I D from the claim ticket. Tool result carries the answer. Content end closes it.

SHOW: Zoom into `toolResult.content`: an escaped string `"{\"passages\": [{\"text\": …`, drawn as a
smaller folded letter inside the envelope. Size labels "≈ 350 · 8,121 · 136 bytes" (MEASURED with
real-length ids; `toolUseId` length INFERRED). Course chip "AC215 L6 11:21".
SAY: Zoom into the tool result. Its content field is a string: the whole result, written as JSON, inside JSON. A letter folded inside an envelope. With real length I Ds, the three events weigh about 350 bytes, about 8,100, and 136.

SHOW: Quick check q7: "Why is the result a string, not an object?" → at "Because": "Nova's `content`
field is text: JSON inside JSON."
SAY: Quick check: why is the result a string, and not a nested object? Because in Nova's event format, content is text. Our JSON travels as text inside it.

SHOW: Two parallel arrows from the record: record → bridge tick → page (cards), and record → three
envelopes → Nova → GOLD "generating" bar → audio crates. Label "the hook, from the inside".
SAY: Then two things happen in parallel. The bridge's next tick carries the record to the page, as source cards. And Nova reads eight kilobytes and starts composing speech. That's the hook, seen from the inside.

SHOW: A small box `result_sent` (`nova_sonic/session.py:158-162`; `voice_session.py:278-286`): "we mark
it delivered only if all three envelopes went out on an open stream · a fluent answer is not proof".
SAY: One more flag: result sent. Our session marks the call delivered only if all three events went out on an open stream. A stream can close mid call, and a fluent answer is not proof that the tool worked.

---

## S10 · When things fail — `s10_failures.py` · `AllRoadsToUnverified`

SHOW: V-E4d: one WHITE sign "I could not verify that right now". Tracker lights `voice tool`.
SAY: What if something breaks? Six common failures all lead to the same honest sentence: I could not verify that right now. Never a figure from memory.

SHOW: Six roads light one by one, each with its RED placard (MEASURED): retrieve not configured →
`knowledge base unavailable` · connection refused → `retrieve failed: <urlopen error [Errno 111]
Connection refused>` · 12 s timeout → `retrieve failed: timed out` · 401 → `retrieve failed: HTTP
Error 401: Unauthorized` · 502 → `retrieve failed: HTTP Error 502: Bad Gateway` · 200 with zero
passages → `no verified passages found`.
SAY: No retrieve address configured. Retrieve not running, so the connection is refused. Too slow, so it times out after twelve seconds. A wrong key, a 401. AWS refusing, a 502. Or simply nothing found: a 200 with zero passages.

SHOW: The `_UNVERIFIED_GUIDANCE` sticky note (`retrieval.py:23-27`) is clipped to the sign; on the
page's side the source panel's two messages (`app.js:109-111`): "The knowledge search could not be
reached, so CareOneX could not check this. Nothing here is verified." / "No supporting passages were
found for this question."
SAY: Each road carries its own error string, but the model gets the same guidance: say you could not verify it, don't fill the gap, and don't promise a follow up unless a callback was really saved. The page says it plainly too: nothing here is verified.

SHOW: Quick check q8: "200 with zero passages: can Nova answer from memory?" → at "No.": "No — same
could-not-verify guidance."
SAY: Quick check: retrieve answers 200, with zero passages. Can Nova answer from memory? No. The empty answer carries the same could not verify guidance.

SHOW: A seventh, dotted PURPLE road stops short of the sign: "connection dropped mid-answer — not
caught, no tool result sent, spinner stays 'running' (INFERRED, not run)" (`retrieval.py:107` catches
`URLError`, `TimeoutError`, `JSONDecodeError` only; contrast `src/web/server.py:154`).
SAY: One honest exception. If the connection drops after retrieve has started answering, the voice path doesn't catch it. No tool result is sent, and the page's spinner stays on running. We read that in the code but haven't run it, so it is tagged inferred.

SHOW: The throttle story in four frames. 1: Bedrock says "too many requests" (`ThrottlingException`)
with an ARN in its message, drawn `arn:aws:…:<TEAM_ACCOUNT_ID>:…`; chip "ARN: AWS's full address
for a resource; contains the 12-digit account number".
SAY: Now follow one failure all the way. Bedrock says: too many requests. Its error message contains an ARN, AWS's full address for a resource, and that address contains our twelve digit account number.

SHOW: 2: retrieve's server log gets the whole exception (behind a wall labelled "server log only",
MEASURED). 3: the caller gets `502 {"error":"upstream_unavailable","message":"The knowledge base
search failed."}` (`retrieve/api/errors.py:14-26`, `app.py:155-157`). 4: the voice tool's
`retrieve failed: HTTP Error 502: Bad Gateway` → Nova "I could not verify…"; the call stays up
(`test_bridge_to_retrieve.py:96-105`).
SAY: Retrieve's server log gets the whole exception. The caller gets a fixed sentence: a 502, the knowledge base search failed. The voice tool reports a bad gateway. Nova says it could not verify. And the call does not drop.

SHOW: Card "fixed error text: AWS's words stay behind the wall · mask the server log before sharing".
SAY: That's why our error messages are fixed text: AWS's words stay behind the wall. But it also means the server log itself must be masked before anyone shares it.

---

## S11 · The callback gate — `s11_callback_gate.py` · `IntakeFunnel`

SHOW: The tracker switches to `save_intake · gate · file`. A scale: "wrong figure → corrected on a
callback" vs "wrong phone number → nobody ever calls".
SAY: The same tool mechanism carries one more job: the callback request. And here the stakes flip. A wrong figure can be corrected on a callback. A wrong phone number means nobody ever calls.

SHOW: V-E4e: six DASHED boxes in `INTAKE_ORDER` (kind of help → county → relationship → start time →
name → phone, `intake/questions.py:26-33`), label "Suggested to Nova: the next question
(`intake_next_question`)"; at the bottom a SOLID save gate, label "Enforced by code: what counts as a
fact · nothing saved until every field and the readback pass · one file, never overwritten". Course
chip "AC215 L7 13:51 · rails, not suggestions".
SAY: So split the claim in two. Suggested to Nova: the next question, from a fixed order of six. Kind of help, county, relationship, start time, name, and phone. Nova may follow that order, or not. Enforced by code: what counts as a fact, nothing saved until every field and the readback pass, and one file, never overwritten.

SHOW: A transcript scroll on the right (synthetic call, "Ann" invented). The caller line "It's for my
mom." YELLOW dashed arrows with the model's arguments (`relationship: "daughter"`, `timeline: "now"`,
`caller_name: "Ann"`) fly at a WHITE gate "did the caller say it?" (`evidence.py:11-52`).
SAY: Three details count only if they are in the caller's own words: relationship, start time, and name. Watch the model pass relationship, daughter, when the caller has only said: my mom.

SHOW: The `relationship: "daughter"` arrow bounces off the gate. YELLOW ponder card.
SAY: Pause and think. Why is it dropped?
PONDER(8 s, "The model passes relationship: daughter.\nWhy is it dropped?")

SHOW: Answer card; the docstring "Do not store a role inferred from 'my mother' or 'my father'"; test
`test_my_mom_does_not_prove_daughter`. Then the scroll gains "I'm her daughter." and the arrow turns
solid and passes.
SAY: The caller never said it. My mom tells us whose care it is, not who is calling. The model's arguments are not evidence. Only when the transcript holds the line, I'm her daughter, does the gate accept it.

SHOW: The other fields drift in as given, drawn solid without a gate: county, kind of help, age,
hours, payer, language, notes (`voice_session.py:175`). GREY note "taken as given".
SAY: The other fields, county, kind of help, age, hours, payer, language and notes, are taken from the model as given.

SHOW: `save_intake` too early → RED `{'saved': False, 'missing_field': 'relationship'}`; with all
answers → `{'saved': False, 'confirmation_required': True, 'callback_phone': '2015550147'}` (MEASURED,
`checks/intake_gate.py`).
SAY: Now the save. Called too early, it is refused: missing field, relationship. With every answer in, it is refused again: confirmation required.

SHOW: The phone gate (`intake/confirmation.py`, docstring "Fail-closed"): a ten-slot digit display.
A last-four readback + "Yes." lights only four slots → refused. An earlier unrelated "yes" → refused
(`test_unrelated_yes_does_not_confirm_old_phone`). Chip "11 + 6 tests on the gate".
SAY: The phone gate is fail closed: when in doubt, it stays shut. The assistant's last turn must contain all ten digits in a row, and ask whether they're correct. The caller's very next turn must be a plain yes. A readback of the last four digits isn't enough. And an unrelated yes to an earlier question doesn't count.

SHOW: The full readback in the scroll: "two zero one, five five five, zero one four seven. Is that
callback number correct?" → "Yes, that's correct." All ten slots fill, the green lamp lights. Course
chip "AC215 L6 26:17 · only a human says yes".
SAY: Two oh one, five five five, oh one four seven. Is that callback number correct? Yes, that's correct. Now the gate opens.

SHOW: A GREEN JSON file drops into `./data/intakes/` named `<created_at>-<intake_id>.json`, a lock
icon `open(…, "x")` (`intake/store.py:41-56`). A second identical save bounces: `already_saved`;
`open(existing, 'x') → FileExistsError` (MEASURED). Stamp "10-16 · Marco's port · gate and "x"".
SAY: A JSON file drops into the data intakes folder. It is opened in mode x, which means: create, and fail if the file already exists. If the model calls save twice, the second call gets already saved, and there is no second file.

SHOW: The page's line "✓ Callback request saved locally · Reference …. No coordinator has been
notified and no callback time is guaranteed." Inset "What I've shared": `caller_name`,
`kind_of_help`, `county`, `timeline` — never phone or relationship. Chip `.gitignore`: "Voice intake
records (caller PII)".
SAY: And it is just a local file. Nothing goes to staff, a database or AWS, and the tool tells the model to say so: no coordinator has been notified, and no callback time is guaranteed.

SHOW: PURPLE INFERRED caveat: "the readback check reads speculative text (what Nova planned to say,
`nova_sonic/session.py:127`); after a barge-in it could credit a readback never fully heard · a live
test settles it".
SAY: One honest caveat. The readback check reads the transcript of what Nova planned to say. After an interruption, it could credit a readback the caller never fully heard. That's inferred, and a live test would settle it.

---

## S12 · Two paths, one retrieve — `s12_two_paths.py` · `TwoPaths`

SHOW: V-E4f split screen, the same `retrieve` box in the middle. Right: the typed path, literally:
`POST /api/ask`, `Origin: http://localhost:8765`, body `{"query": "What is the income limit for MLTSS
in New Jersey?", "top_k": 5}`. Stamp "11-23 · Marco · `/api/ask` (`02e0efc`)".
SAY: Retrieve has a second customer. Marco's typed question box, added on November 23, sends the same question with a POST to slash api slash ask.

SHOW: The bridge: origin bouncer first (a foreign origin → `403 forbidden_origin`), then a form (2–1000,
1–10), then `forward_to_retrieve` (`server.py:132-156`, "Reusing it keeps the typed path and the voice
path on one client") → `{"query": …, "top_k": 5}` to retrieve (MEASURED). Left: the spoken path in
miniature with `program`, the glued facts and `search_mode`.
SAY: The bridge checks the origin first, the web page the request came from, then a small form, and forwards with the very same HTTP client as the voice tool. But the body is plain: the question, and top K five. No program, no caller facts.

SHOW: The typed answer, trimmed (`title, program, source_url, effective_date, heading_path, text,
score, rerank_score, preferred` + `rerank_status` + a bridge-measured `latency_ms`) → cards under the
banner "These are passages from the knowledge base, not an answer." (`app.js:284-292`). Error map chips:
retrieve 401 → bridge 502 · timeout → 504.
SAY: And it builds a different product. There is no model, so there is no answer. The page shows passages to read yourself, under a banner: these are passages from the knowledge base, not an answer. There is no re-sort, the passage shape is smaller, and errors become the page's own sentences: retrieve's 401 becomes the bridge's 502, and a timeout its 504.

SHOW: Two card stacks below (MEASURED): typed `curated · Guidance · County Offices · JACC brochure ·
PACE` vs spoken `curated MLTSS · curated JACC · County Offices · Guidance · JACC brochure`. Quick check
q9 card "Same question, two card stacks. Why different?" → at "Different query": answer card.
SAY: Quick check: same question, two card stacks. Why are they different? Different query, with facts glued on or not. Different curated groups, because only one of them says county. And only the spoken path re-sorts by date.

SHOW: Two GOLD coin slots light on both sides of the middle `retrieve` ("Bedrock calls for this typed
question: 2", MEASURED). Card "Same library, two front desks."
SAY: What stays the same: two Bedrock calls, because the question itself names MLTSS. Same library, two front desks.

---

## S13 · One question, 19 stages — `s13_journey.py` · `JourneyStrip`

SHOW: No tracker. V-Q builds: a long strip of 19 numbered cells under four lane headers (browser ·
`web` · `retrieve` · AWS). Each cell gets a one-line label, a location badge (GREY laptop / BLUE
container / ORANGE AWS), a cost badge and a "who decides" chip as it lights. The YELLOW token walks
the strip.
SAY: Now the whole journey of one spoken question, in nineteen stages, across four places: the browser, web, retrieve, and AWS.

SHOW: Cells 1–6 light: 1 Press Start (`/api/status`, mic, worklet) · 2 `/ws/voice` opens, `Origin`
checked · 3 session built, Nova stream opened (`sessionStart`, `promptStart` with 4 tools, system
prompt) — the GOLD stopwatch bar starts under cell 3 · 4 `ready` · 5 you speak: 1,024-byte frames,
~31 a second · 6 each frame → base64 `audioInput`.
SAY: One: you press Start, and the page checks the server and gets the microphone. Two: the WebSocket opens, and its origin is checked. Three: the session opens Nova's stream, with four tools and the system prompt. Four: ready. Five: you speak, about thirty one frames a second. Six: each frame goes to Nova as base 64.

SHOW: Cells 7–12 light: 7 Nova hears you stop; transcript to the page · 8 `toolUse
lookup_program_info` · 9 record + task + helper thread; spinner · 10 question built; `POST /retrieve`
· 11 key, then the form (401 / 422 before any cost) · 12 find the KB (first lookup: STS + one S3 read,
then cached; GREY "negligible, once") and build the filter.
SAY: Seven: Nova hears you stop, and your transcript reaches the page. Eight: Nova sends a tool use. Nine: a record, a task, a helper thread, and the spinner. Ten: the question is built and posted to retrieve. Eleven: the key, and the form. Twelve: find the knowledge base, once, and build the filter.

SHOW: Cells 13–19 light: 13 two Bedrock searches in parallel (Titan embeds, S3 Vectors finds
neighbours) — GOLD coin slot ×2 · 14 our rules: table rows, `prefer_latest`, (rerank off), pin, cut
to 5 · 15 voice shaping: dedupe, ≤ 6, speakable, newest first, reviewed first, guidance · 16 output
recorded → next poll → source cards · 17 three events back to Nova · 18 Nova speaks: 24 kHz
`audioOutput` → queue → frames → speaker · 19 `stop` → `close()` waits ≤ 4 s for tools →
`contentEnd` / `promptEnd` / `sessionEnd`; the stopwatch bar ends.
SAY: Thirteen: two Bedrock searches in parallel. Fourteen: our rules, the pin, and the cut to five. Fifteen: voice shaping, and the guidance note. Sixteen: the output is recorded, and the next poll shows the cards. Seventeen: three events back to Nova. Eighteen: Nova speaks. Nineteen: stop, wait up to four seconds for tools, and close the stream.

SHOW: Three conversations highlighted on the strip: the held WebSocket (PINK), the thick Nova line
(PINK double), one short HTTP letter (thin PINK arrow, cells 10–14). The ORANGE boundary glows where
arrows cross it.
SAY: Three conversations: a held WebSocket, the thick Nova line, and one short HTTP letter. And the money lives only where an arrow crosses into AWS.

SHOW: YELLOW ponder card over the strip.
SAY: Pause and think. Which of the nineteen stages cost money?
PONDER(8 s, "Which of the 19 stages cost money?")

SHOW: Answer: the GOLD stopwatch bar under cells 3–19 ("the Nova line, the whole call, silence
included"); the coin slot on cell 13 only ("pays for: embedding the question (Titan) + one vector
query (S3 Vectors), each · price in E10", INFERRED billing model); cell 12 GREY "negligible, once";
all GREY-laptop and BLUE cells stamped "free".
SAY: Only the arrows into AWS. One stopwatch for the Nova line, running for the whole call, silence included. And coin slots on the two searches of stage thirteen: embedding the question, plus a vector query. Finding the knowledge base on the first lookup is a negligible one off. Everything on the laptop is free.

SHOW: Arithmetic card (TEAM NOTES rates `TEAM_SETUP.md:659, 663`, written for Nova 2 Sonic; arithmetic
INFERRED): open line ≈ 1,500 input speech tokens a minute ≈ $0.0045 · a minute of Nova speaking ≈
$0.018 · a 2-minute call with 30 s of answer ≈ 1–2 cents · each lookup's two searches "a fraction of a
cent" (`API.md:57`). Chip "the real bill: E10".
SAY: Some rough numbers, from the team's notes, written for the previous Nova. An open line costs about half a cent a minute, and a minute of Nova speaking about two cents. So a two minute call costs one or two cents. Each lookup's two searches, a fraction of a cent. Episode 10 checks the real bill.

SHOW: The three-column scorecard: *Nova decides* — look up or not, the arguments, the wording ·
*Bedrock decides* — which chunks are near · *our code decides* — everything else (stages 12, 14, 15: filter, rules, voice shaping;
the intake gate). Footnote "`just smoke --expect-tool` exists because a lookup is not guaranteed".
SAY: So, who decides what you hear? Nova decides whether to look anything up, with which arguments, and the wording. Bedrock decides which chunks are near. Our code decides everything else: the stages that decide what is true, twelve, fourteen and fifteen, and the callback gate. And because a lookup is not guaranteed, the smoke test checks that one happened.

SHOW: Milestone ribbon under the strip: M2 "built this path" · M3 "a key and a reranker on stops 11 and
14" · M4 "runnable without AWS". The mock switch flips: the AWS cells (3, 6–8, 13, 17–18) turn dashed
and are stamped FAKE; chip "testable by a robot → E11".
SAY: Milestone 2 built this path. Milestone 3 put a key and a reranker on it. Milestone 4 made the whole strip runnable without AWS: the AWS stages are played by fakes, so a robot can test it. That's episode 11.

SHOW: Final frame: the whole strip, the "Test yourself" card beside it (the nine questions of the brief;
the first highlighted: "Nova 'calls' `lookup_program_info`. Who opens the HTTP connection, from which
container, to which address?").
SAY: Test yourself. Nova calls the lookup tool: who opens the HTTP connection, from which container, to which address? The answers, and eight more questions, are in the exercises. Next time, episode 5: the AWS account behind all of this.
