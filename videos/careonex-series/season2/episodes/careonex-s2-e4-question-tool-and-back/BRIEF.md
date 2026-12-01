# Brief · CareOneX S2 E4 — One question II: the tool call, retrieve and the way back. Who decides what you hear?

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E4"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates). Facts: the season digests
`app-voice` §4–7, §10; `app-retrieve-pipeline` §1–6, §10–11, §14; `app-web` §7–8, §11; `cicd-testing` §9.2; and the
CareOneX repository at **`milestone4` @ `b75a300`** (2026-11-28, "Merge pull request #26"). Every on-screen fact is in
**SOURCES** below with its tag.

**Where the digests, the docs and a measurement disagree, the measurement wins; where a measurement and the code
disagree, say so on screen.** This brief adds offline measurements made on 2026-11-30 (tag MEASURED). `src/retrieve`,
`src/voice`, `src/web` (and, for the integration project, `src/extract`, `src/chunk`, `src/validate`) plus
`tests/integration` were copied from `b75a300` into a scratch folder (never into the repository) and installed with the
locked versions (`uv sync --frozen`, Python 3.13). There, with **no AWS and no Docker**:

- the team's own integration suite ran: **10 passed** in 4.3 s;
- `checks/lookup_trace.py` (next to this brief) started the **real retrieve app** with uvicorn on a free localhost port,
  replaced only the Bedrock client with a counting fake (0.30 s per call), and ran the **real voice tool**
  `lookup_program_info` against it, printing the HTTP request as it arrived, every Bedrock call, each of retrieve's
  stops, the JSON answer, the INFO log line, the tool result the model gets, the three Nova events, six failure
  mappings, and the typed path `POST /api/ask` through the **real web bridge**. The fake returned passages *we chose*
  (texts from the team's `mock_corpus.json` and `API.md`, plus two marked `[toy]`); everything after "Bedrock
  answered" is the project's code;
- `checks/intake_gate.py` ran the **real `VoiceSession._run_tool`** with a do-nothing transport through a synthetic
  callback (fictional 555-01xx number, invented first name), writing to a temporary folder it then deleted;
- `checks/policies.py` ran `prefer_latest`, `speakable_passage`, `delivery_order` and mock mode on toy inputs.

`git status` in the repository was clean afterwards.

| topic | season plan / digests / team docs | what we measured or read (use this) |
| --- | --- | --- |
| Bedrock calls per `/retrieve` | `src/retrieve/API.md:57` "Each `/retrieve` makes one Bedrock knowledge-base query"; `src/voice/README.md:116` and the comment `retrieval.py:78` "one Retrieve call per lookup"; SEASON2 C3 "two whenever a program is named" | **Two, started in the same millisecond**, for the MLTSS example: the curated search (filter `source_id = careonex_curated`, `numberOfResults` 10) on a `ThreadPoolExecutor` thread and the main search (the `orAll` MLTSS filter, `numberOfResults` 10) on FastAPI's worker thread; with 0.30 s per fake call the voice tool's **wall time was 334 ms, not ~600**
(`lookup_trace.py` §5). The answer's `latency_ms` read 300, but it times the **main search only**: its timer stops
when the main search returns (`retriever.py:438, 530`), before the curated result is collected (`:555-557`), so it
would read 300 even if the curated search took 2 s. The typed path also made **two** for "What is the income limit for MLTSS in New Jersey?" (no `program` sent: the *question* names MLTSS). The trigger is a program named in `program` **or in the question text** (`retriever.py:269-277`). MEASURED. `design.md:479` already says it right; `evaluation/RETRIEVAL_EVAL.md:209` says "1-2 Retrieve calls (main search plus curated)". The voice tool's own comment (`retrieval.py:92-94`) says "One retrieval request per tool invocation" and that age-bearing lookups used to "double" the Bedrock queries: one HTTP request is right, one Bedrock query is not |
| "Two Bedrock calls visible in `docker compose logs retrieve`" | SEASON2 E4 "Live captures" and capture A8 | **Not visible.** The one INFO line per lookup reads `searches=1` because it counts `queries_used`, not Bedrock calls (`retriever.py:636-638`); the curated search logs nothing unless it fails (`:558-561`). MEASURED: `retrieve 300ms (planning 0ms) mode=baseline status=not_requested searches=1 k=5 filter=True hits=5 superseded=1 q='What is the income limit…'`. Capture A8 must count calls another way (task A8b below) |
| A surprise in the curated pin | not in any doc | The voice tool appends `(person aged 74; Monmouth County)` to the query; the word **"county"** is itself a curated alias (`retriever.py:248`), so `curated_section_groups("MLTSS", query)` = `(('MLTSS',), ('Older Americans Act', 'JACC'))` and the pin puts the **JACC** section second. With the bare question it is `(('MLTSS',),)`. MEASURED. Whether this is intended is an open question (INFERRED: a side effect of two features written a month apart, 10-19 and 11-06) |
| The order Nova hears | `app-voice` §6.9; `app-retrieve-pipeline` §14.11 | Re-run on the same five passages: retrieve's order `curated MLTSS, curated JACC, MLTSS Application Guidance (2026-04-10), County Offices on Aging (2026-08-11), JACC brochure (2026-03-12)` → the voice model's order `curated MLTSS, curated JACC, County Offices on Aging, MLTSS Application Guidance, JACC brochure`. **The page with the newest date jumped above the $2,982 passage** that the (fake) main search had ranked first in retrieve's order. MEASURED (the ranking itself is the fake's, chosen by us) |
| The request on the wire | `app-voice` hook 1 (INFERRED) | `POST /retrieve HTTP/1.1`, `content-type: application/json`, `content-length: 155`, `user-agent: Python-urllib/3.13` (3.12 in the container, see E1), body `{"query": "What is the income limit for MLTSS in New Jersey? (person aged 74; Monmouth County)", "top_k": 5, "search_mode": "baseline", "program": "MLTSS"}`; no `x-api-key` because none is set. MEASURED (with our chosen tool arguments) |
| Size of the answer to Nova | not in any doc | Re-measured 2026-12-01 with real-length ids (36-character uuid4 `promptName` and `contentName`, as `session.py:52, 159` make them) and `handle_tool`'s own serialisation (`json.dumps(…, ensure_ascii=False)`, `tools.py:148`): `contentStart(TOOL)` **≈ 350 bytes** · `toolResult` **8,121 bytes** (five passages + a **2,376-character** guidance note, JSON inside JSON) · `contentEnd` **136 bytes**. MEASURED; the `contentStart` size assumes a 36-character `toolUseId`, which is Nova's choice (INFERRED). The first run's 282 / 8,077 / 91 used short placeholder ids and must not be shown |
| Failure texts | `app-voice` §6.6 | 422 body is FastAPI's own `{"detail":[{"type":"string_too_short",…,"msg":"String should have at least 2 characters",…}]}`; 401 `{"error":"unauthorized","message":"Missing or wrong x-api-key header."}` with **0** Bedrock calls; 502 `{"error":"upstream_unavailable","message":"The knowledge base search failed."}`; the tool's `error` strings: `retrieve failed: HTTP Error 401: Unauthorized`, `retrieve failed: HTTP Error 502: Bad Gateway`, `retrieve failed: timed out`, `retrieve failed: <urlopen error [Errno 111] Connection refused>`, `no verified passages found`, `knowledge base unavailable`. **The retrieve server log does print the full AWS exception and traceback** (the fake's ARN appeared there): the fence is between the log and the caller, not inside the log. MEASURED |
| Mock mode's answer | `app-retrieve-pipeline` §14.8 | `knowledge_base_id: "mock"`, `filter: null`, `queries_used: []`, `superseded: []`, `rerank_status: "not_requested"`, `latency_ms: 0`; for the MLTSS question five curated passages, scores 0.733 / 0.6 / 0.533 / 0.533 / 0.467. No curated *search*, no `prefer_latest`: mock skips stops 3–9. MEASURED |
| Sources before speech | `design.md:491-492` "the sources often appear on the page before the caller hears anything"; E3 brief: in **mock** mode the beep arrived **~65 ms before** `tool finished` (MEASURED there) | Both true. In a real Nova call the cards win because Nova still has to *generate* speech after the result arrives (INFERRED; capture A9 settles it); in mock mode the fake has no model to wait for, so the beep can win. The ordering depends on who is slower, not on a guarantee. Say both on screen |
| The design doc's sequence | `design.md:396-398` "retrieve with the reranker on (as in the M3 deployment)" (SEASON2 C5) | `just up` runs rerank `none`: `rerank.py:25-29` default, no rerank variable in `docker-compose.yml:94-110`, and the mock file forces `none` (`docker-compose.mock.yml:14`). `design.md` step 28 ("ordered with the reviewed summary first", `:484`) omits the newest-first re-sort |
| Who fixed overlapping tools | SEASON2 "Caroline's fix" | `fbdeb53`, Caroline, 2026-10-08: added the `toolUseId` map and `test_overlapping_tool_calls_keep_their_own_outputs` (`src/voice/tests/test_tool_results.py:22`). What it fixed is **our call record**, not the reply to Nova: since Nadir's first tool commit (`c7aa75f`, 10-04) the result was written to the record first and the three events already carried the call's own `toolUseId`; but the output went to `tool_calls[-1]`, the newest record. With two overlapping calls the slow answer overwrote the fast call's record and the slow record never got an output, so the page and the smoke report were wrong. READ IN CODE (`git show c7aa75f`, `git show fbdeb53`) |
| Who made the two calls a visible number | SEASON2 ponder 2 "an integration test" | `tests/integration/test_bridge_to_retrieve.py:88-91`, `assert bedrock.calls == [fake.SCRIPTED_QUESTION] * 2`, commit `1384460`, **Conny**, 2026-11-26. READ IN CODE |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply (season 1 E2 and E6; AC215 L5): chunks, embeddings, top-k, filters, RRF. This episode never explains
  *why* vector search finds the $2,982 passage; it explains **what our code does around it**.
- From E1: process, port, an HTTP request line by line, status codes, our `{"error","message"}` body, DNS on the
  Compose network (`retrieve:8080`), the API key as a header.
- From E3: the open Nova stream, its brackets (V-C), the bridge's 0.12 s poll, the `tool` message on the WebSocket,
  and the moment E3 left hanging — a `toolUse` card flying out of the stream into a door marked "E4".
- From her AC215 videos: tool calls (L6), harness rules (L7), FastAPI (L18), filters (L5). Linked, not re-taught.
- She wrote part of this path: mock retrieve (`cabdaab`), the fake provider (`eacd413`), and the integration test
  that counts the two Bedrock calls (`1384460`). She has never followed one lookup through all of it.

What she finds murky (her words): "how does the voice agent communicate with … the backend, what are the important
stages in our voice app". The unasked questions underneath: *who makes the HTTP call — Nova or us?*, *what exactly
does retrieve do besides "search"?*, *why does Nova sometimes say "I could not verify"?*, and *who decides whether a
callback is saved — the model or the code?*

**The belief to break, gently:** "RAG = the model searches the library." In our app the model never touches the
network. It *asks* for a tool by name; **our** Python makes one HTTP request; **our** retrieve service asks Bedrock
twice, throws away and re-orders passages by **written rules**, and the voice side re-orders them again before Nova
reads a word. Between "let me check" and the answer there are about a dozen decisions, and Bedrock makes exactly one
of them (which chunks are near the question).

**The second belief to break:** "the model fills in the form." The model *proposes* intake fields. Code accepts three
of them (relationship, start time, name) only if they are in the caller's own words, holds the phone number until a
ten-digit readback gets an explicit "yes", refuses to save while a field is missing, and writes a file that can never
be overwritten. The other fields (county, kind of help, age, hours, payer, language, notes) are taken from the model as
given. Which question comes next is *advice* to the model; the save gate is a *rule*.

**The third thing to see:** one decision is not enforced by any code at all: **whether Nova looks anything up**, and
with which arguments. That is set only by the system prompt ("RAG ON DEMAND") and the tool's description. The
"could not verify" rules help only once a lookup has run.

**After the video, Conny can:**
1. Explain why a **tool call is not an HTTP request from Nova**: it is a `toolUse` event on the stream we opened; our
   process records it, starts its own asyncio task, runs the blocking HTTP call on a helper thread, and matches the
   answer by `toolUseId`. Nova always got the right ticket; Caroline's 10-08 fix made **our own call record** (what
   the page and the smoke report read) keep overlapping tools apart. And: whether Nova calls the tool at all is set
   by the prompt and the tool description only, not by code.
2. Write the **exact `/retrieve` request** the voice agent sends — `{"query": "<question> (person aged 74; Monmouth
   County)", "top_k": 5, "search_mode": "baseline", "program": "MLTSS"}`, `content-type: application/json`, 12 s
   timeout, `x-api-key` only when set — and say why "New Jersey" is never a county (`normalize_county` returns
   `None`, and the guidance tells Nova to ask), and why retrieve is a separate service reached over HTTP at all.
3. Walk **retrieve's nine stops**: key (401) → validation (422) → `build_filter` ("MLTSS" → two exact labels) → ask
   for 10 candidates **plus a parallel curated search (two Bedrock calls, not one)** → drop unverified table rows →
   `prefer_latest` (older figures to `superseded`) → rerank (off in `just up`) → curated pin → cut to 5.
4. Name retrieve's **five endpoints of ours** (`/`, `/health`, `/retrieve`, `/rerank`, `/corpus`; plus FastAPI's own `/docs`
   and `/openapi.json`, also keyless, see E1/E9), which need the key (all but
   `/` and `/health`), which call AWS (`/retrieve` → Bedrock; `/corpus` → S3, plus one STS call the first time to find
   the bucket name), and how retrieve **finds the KB**
   (`CAREONEX_KB_ID`, else `config/knowledge-base.json` that kb-sync wrote — so no id is in the code).
5. Read the **response JSON** and know the field that must always be blurred (`knowledge_base_id`) and the two
   latency fields (`latency_ms` = the **main** search only, its timer stopping before the parallel curated search is
   collected; `rerank_latency_ms` = rerank only).
6. Explain what the **voice side** does with the passages: drop blanks and duplicates, keep ≤ 6, make them speakable
   (table rows → sentences), **newest date first when rerank is off** (Bedrock's relevance order is replaced), the
   reviewed (`preferred`) summary first, plus a 2,376-character `guidance` note — and the six roads to "I could not
   verify" (the six common ones; a connection dropped mid-answer is not caught).
7. Explain the **three events back to Nova** (`contentStart(TOOL)` / `toolResult` / `contentEnd`, the result as JSON
   inside JSON) and why the source cards usually beat the voice in a real call.
8. Explain **which parts of intake code enforces and which it only suggests**: the next question from a six-step
   order is *advice* to Nova; enforced are the evidence checks on three fields ("my mom" never proves "daughter"), no
   save while a field is missing, the fail-closed phone gate (full ten-digit readback + "correct?" + an explicit yes
   in the very next turn), idempotent saves, and a local JSON file opened with mode `"x"`.
9. Compare the **typed path** (`POST /api/ask`: passages, not an answer; retrieve's order; no `program`, no facts) with
   the spoken path, and narrate the **19 stages of one spoken question** with a "where does this run, what does it
   cost" badge on each, and say who decides what at each stage (Nova, Bedrock, or our code).

## The hook (S01)

**A puzzle, not a pitch.** Slow motion, a real call (CAPTURED LIVE candidate, A9; until then an `illustration` built
from the code's own timings). You ask "What is the income limit for MLTSS in New Jersey?". The transcript shows your
line; a small spinner says **"Checking program information…"**; then — before Nova has said one word of the answer —
five **source cards** slide into the Helpful resources tab, in the order the page receives them (the voice order,
MEASURED in scratch): the first, pinned, reads *"Income limit 2026: $2,982 per month for a single applicant"*; the
second is visibly the **JACC** card, with a small RED "?" on it ("why JACC for an MLTSS question?" — S06 and S08
answer it). Only afterwards does the voice begin: "MLTSS's income limit in 2026 is…". **The page shows the evidence
before the speaker says it. Is the page reading the future?**

No. Three lines of `voice_session.py` explain it: the tool's answer is written into the call record **first**
(`record["output"] = result_json`, `:277`), and only **then** sent to Nova (`:279`). The bridge glances at that record
every 0.12 seconds and forwards anything new to the page; Nova, meanwhile, still has to *read* about eight kilobytes of
passages and *generate* speech. The page isn't early; Nova is busy. Card: *"Written down first, said out loud
second."* And the twist for E3 viewers: in mock mode the order can flip (E3 measured the beep ~65 ms ahead of the
cards), because the fake has no model to wait for. Same code, different winner.

Then the promise: "In this episode we follow the moment Nova says 'let me check' — out of the stream, across one HTTP
request, through nine stops in retrieve and two searches in AWS, and back. And we meet the rules our code refuses to
leave to the model. At the end, the whole journey of one spoken question fits on one strip: nineteen stages, and only
a few of them cost money."

(The real-call timing is INFERRED from the code path — record first, send second, poll every 0.12 s — and from
`design.md:491-492`; capture A9 replaces the illustration with DevTools timestamps.)

## Prerequisites and links

**Watch first (season 2):** **E3** (the open stream, V-C brackets, the bridge's poll, the `tool` message), **E1**
(HTTP request anatomy, status codes, `retrieve:8080`, the API key). E0's map helps.

**Watch next:** E5 (the AWS account: what Bedrock, the KB, S3 Vectors and Titan are, and who may call them), E9 (the
same `/retrieve` over HTTPS with the key from Secrets Manager, M3), E10 (what one lookup costs, watched in
CloudWatch), E11 (the integration tests in CI), E12 (the 19-stage strip again, as the TF's map).

**Season 1 (background, linked not re-taught):** E2 "Building the library" (how the chunks and their sidecars got
there; `figure_year` and `table_verified` come from it), E6 "Measuring search" (RRF, the `feedback` mode that is now
opt-in). Season 1's planned E5 "Keeping it honest" (grounding, guidance, the intake gate) is folded into this episode.

**The course versions (GREY "Course version" tags, linked not re-taught):**

| Idea | AC215 video, chapter | Used in |
| --- | --- | --- |
| The model writes the call, your code runs it | L6 `ac215-l06-agents-1`, 09:36 "Call 1: the model writes the call"; 11:21 "Call 2: your code ran it, the model answers" | S02 |
| A menu of tools; everything the model knows is in the envelope | L6, 03:49 and 05:13 | S02, S09 |
| Filters come first; rank and cut | L5 `ac215-l05-rag`, 21:27 "Filters come first"; 19:34 "Asking the database: rank and cut" | S05 |
| A Python function becomes a URL; FastAPI checks the request | L18 `ac215-l18-apis-frontend`, 05:42 | S04, S05 |
| Rails, not suggestions; approve this exact cart | L7 `ac215-l07-agent-harness`, 13:51 and 15:41 | S11 |
| Only a human says yes; success is a receipt | L6, 26:17 and 28:14 | S11 (the explicit yes), exercise 7 (`--expect-tool`) |
| Three kinds of test | L9 `ac215-l09-ci-testing`, 02:55 | S05 (the integration test that counts calls) |

**Feeds:** E10 (the coin-slot meters introduced in S13), E11 (integration tests: `test_voice_to_retrieve.py`,
`test_bridge_to_retrieve.py`), E12 (V-Q, and the TF question "How does it get facts?").

## Length and parts

~35 minutes final. Narration **~4,650 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm ≈ 26.7 narration minutes;
× 1.3 for diagrams, captures and ponder timers ≈ 35 min). Word budgets per scene are targets (±15 %). (Revised
2026-12-01: the review added the "who decides" thread, the five counters (endpoints), the curated summary's origin and the
microservice reason; Conny said length is not a concern as long as it stays intuitive.)

- **Part 1 · Out to the library = S01–S06** (~2,400 words, ≈ 18 min): sources before speech, the tool call as an
  event, building the question, the request on the wire, retrieve's nine stops, our rules over Bedrock's.
- **Part 2 · Back to the voice = S07–S13** (~2,250 words, ≈ 17 min): the answer JSON, speakable and sorted, three
  events back to Nova, failure, the callback gate, two paths, the 19-stage strip.

**The seam** is the moment retrieve's JSON leaves port 8080. Part 1 ends on S06's last frame: the `TenInFiveOut`
funnel with five cards at the bottom, the reranker drawn dashed, and the timed ponder **P3**: *"Five cards in
retrieve's order. Predict the order Nova hears: the same, reversed, or something else?"* (Something else — S08.)
Part 2 opens with the JSON envelope flying back up the PINK arrow into `web`. Both parts end on a clean frame (the funnel; the 19-stage strip).

## Colours (season table, applied)

| Thing in this episode | Colour / shape |
| --- | --- |
| The `web` container; the bridge inside it | BLUE rounded box, tag CONTAINER, PINK door 8765 |
| The voice agent `careonex_voice` inside `web` (the tool code, the intake gate) | lighter BLUE box *nested inside* `web`, tag LIBRARY |
| The `retrieve` container (lit this episode) | BLUE rounded box, tag CONTAINER, PINK door 8080; inside it nine numbered stop plates |
| The reranker inside retrieve | lighter BLUE nested box, tag LIBRARY, drawn **dashed** with the label "off in `just up`" |
| Bedrock Knowledge Base, S3 Vectors, Titan, Nova 2.5 Sonic, S3 (the KB config file), STS | ORANGE boxes tagged AWS, inside the dashed ORANGE account boundary |
| Mock retrieve's 14 passages | dashed ORANGE "Bedrock" box tagged FAKE, a GREEN JSON file inside |
| Passages / chunks / the intake JSON file | GREEN folded-corner cards; the curated summary's cards carry a WHITE pushpin (never GOLD: GOLD is money) |
| The HTTP request and response | YELLOW query token on a PINK numbered arrow; the envelope opens to show headers and body; status badge 2xx WHITE, 4xx/5xx RED |
| The Nova stream | PINK thick double line through the boundary (E3) |
| Nova's events | WHITE envelopes in ORANGE-outlined bracket frames (V-C) |
| `toolUseId` | WHITE claim ticket with a perforated edge |
| The caller's question | YELLOW speech bubble; the appended facts as smaller YELLOW tags glued on |
| The `guidance` note | WHITE sticky note (the kit's `sticky()`), clipped to the passage stack |
| Model guesses (intake arguments) | YELLOW-outlined dashed arrows that bounce off a WHITE gate; accepted facts turn solid |
| Errors, refusals, dropped passages, superseded figures | RED (dropped) / GREY tray labelled `superseded` (withheld, not deleted) |
| Money | GOLD coin slot (per call) on the retrieve→KB arrows; GOLD stopwatch on the Nova line |
| INFERRED | PURPLE filled tag with its note |
| Milestone stamps / authors on the ribbon | Nadir GOLD · Caroline PINK · Conny `#9FB4FF` · Marco TEAL · Helen GREY · "Claude" WHITE dashed (ribbon only) |

Never TEAL for containers. No console or browser screenshots: DevTools and terminal views are redrawn as schematic
`illustration` panels with captured text values. No logo.

## Running example

- **The question:** "What is the income limit for MLTSS in New Jersey?" (YELLOW), answered by the passage "If your
  income is higher than **$2,982 per month in 2026**, then you will need to establish a Qualified Income Trust (QIT)…"
  (`src/retrieve/API.md:223`, the deployed answer of 2026-11-11) and the curated summary's MLTSS section
  (`mock_corpus.json`, "Income limit 2026: $2,982 per month for a single applicant").
- **Nova's tool arguments:** `{"query": "What is the income limit for MLTSS in New Jersey?", "program": "MLTSS", "age":
  "74", "county": "Monmouth"}` — the season's example. Which arguments Nova really passes is Nova's choice
  (INFERRED; capture A9 shows a real one). The 74-year-old mother in Monmouth County is invented and stays the same
  in every scene.
- **Three runs, each labelled on screen:** *scratch* (MEASURED: real retrieve and voice code, fake Bedrock with chosen
  passages, free), *mock* (`just demo`, free), *real* (`just up`, fractions of a cent per lookup; CAPTURED LIVE only).
- **The callback:** a synthetic caller, "Ann" (invented), daughter of the mother, phone **201-555-0147** (a fictional
  555-01xx number). Never a real name or number, in a capture or on screen.
- **Placeholders:** `<KB_ID>` for `knowledge_base_id` in every real answer; `<TEAM_ACCOUNT_ID>` if a bucket name
  appears (`ac215-program-kb-<TEAM_ACCOUNT_ID>`); `<prompt-uuid>`, `<content-uuid>`, `<tool-use-id>` in Nova events.
- **One loud rule said once in S01:** "Exact numbers come from runs on a laptop with Bedrock faked; where we haven't
  watched the real thing, the tag says so."

## Visual set pieces (the 3Blue1Brown part)

Class names go in `scenes/common.py`; shared ones go to `careonex_kit.py` in the season's toolkit PR.

- **V-A · `RequestTrace` (kit, from E1), E4 layout — tool → retrieve → KB → S3 Vectors and back. Scenes S01, S04,
  S07, S13.** The fixed season layout: GREY laptop on the left two thirds, dashed ORANGE AWS boundary on the right
  third. In the laptop: the browser window (top left), the BLUE `web` container (centre-top) with the nested LIBRARY
  box `careonex_voice`, and the BLUE `retrieve` container (centre-bottom), now lit, with door 8080. On the ORANGE
  side: Nova 2.5 Sonic (top, the thick PINK double line from `web`), and below it a column **Bedrock Knowledge Base →
  Titan (embeds the question) → S3 Vectors index `program-kb`**, plus a small S3 box holding
  `config/knowledge-base.json`. The YELLOW token rides: `web` → (PINK arrow ①, label `http://retrieve:8080/retrieve`,
  "Compose DNS, see E1") → `retrieve` → (two parallel PINK arrows ②a ②b with GOLD coin slots) → KB → S3 Vectors →
  back. The journey tracker at the top lights the current hop.

- **V-E4a · `ClaimTickets` — "let me check" is an event (S02).** Top: the V-C stream frames from E3, with Nova's
  `toolUse` envelope arriving on the right column: `{"toolName": "lookup_program_info", "toolUseId": "<tool-use-id>",
  "content": "{\"query\": …}"}`. A clerk (`_start_tool`) tears a WHITE claim ticket off a roll, stamps it with the
  `toolUseId`, pins a record card on a board (`tool_calls`: `name`, `toolUseId`, `input`, `requested_at`,
  `result_sent: false`) and hands the job to a runner (an asyncio task) who walks to a side room (the thread executor)
  to make a phone call (the blocking HTTP request). Meanwhile the conveyor of 32 ms audio crates **keeps moving** — the
  stream never waits. Second beat: two tickets, "slow" and "fast", issued in that order; the fast runner returns
  first; each answer is clipped to *its own* record card, found by its ticket, never "the newest card". RED inset,
  "before 10-08": the answer was written to the newest record; the slow answer overwrote the fast call's card and the
  slow call's card showed no result. A WHITE note beside it: "Nova always got the right ticket — the bug was in our
  notebook (the page, the smoke report)". Caption: test name `test_overlapping_tool_calls_keep_their_own_outputs`.
  Opening panel (before the clerk): a **menu card** of the four tools Nova was given (`lookup_program_info`,
  `intake_next_question`, `save_intake`, `set_conversation_language`) with the prompt's "RAG ON DEMAND" line under it
  and a GREY tag "Nova's choice: prompt only, no code check".

- **V-E4b · `NineStops` — retrieve as a swimlane (S05, S06).** A horizontal swimlane inside the BLUE `retrieve` box,
  nine numbered stop plates left to right, each with its file and line range under it in monospace:
  ① key `api/auth.py:27-33` · ② validate `api/models.py:16-25` · ③ filter `retriever.py:185-199` · ④ ask for 10 +
  curated `retriever.py:433-440, 287-311` · ⑤ drop unverified table rows `:328-330, 532-533` · ⑥ `prefer_latest`
  `:119-138, 535-536` · ⑦ rerank (dashed) `:538-552` · ⑧ curated pin `:333-336, 553-562` · ⑨ cut to 5 (same function,
  `[:top_k]`). Above stop ② a small side door "where is the library?" leads to `config.py:36-46` and a dotted arrow
  out to the ORANGE S3 box (`config/knowledge-base.json`, "written by kb-sync"; "first lookup only, then cached").
  Stop ① and ② have RED exits that bounce the envelope back with 401 / 422 *before* any coin slot is touched. Between
  ③ and ④ the lane forks: two PINK arrows leave for the ORANGE side **at the same instant** (a WHITE stopwatch on each,
  both reading 0.30 s; the box under them is the **wall clock** of the whole lookup, 334 ms, not ~600; the
  `latency_ms` field is drawn as a small ruler on the main arrow only, ending where the main search returns, with the
  note "stops before the curated answer is collected"). The two arrows are labelled "helper 1" and "helper 2" (the
  thread names only in small GREY monospace). Five labelled counters (endpoints) behind the retrieve box's door 8080: `/`, `/health`
  ("I'm alive"), `/retrieve` (searches), `/rerank` (re-orders passages you hand it; 503 when reranking is off),
  `/corpus` (lists the documents in S3); lock icons on the last three (the key), GOLD coin slots on `/retrieve` and
  `/corpus`. Below the lane, the mock switch (`CAREONEX_MOCK=1`): when
  thrown, stops ③–⑨ grey out and a dashed FAKE box with 14 GREEN cards answers instead (`queries_used: []`).

- **V-D · `TenInFiveOut` — the funnel (S05, S06; reused in E7).** Ten GREEN cards fall from the main search into a
  funnel, in Bedrock's order (a small rank number on each); beside it, a second, narrower chute delivers the curated
  cards (WHITE pushpin). As the cards pass the stops: the side-by-side table row (`[toy]`, no `table_verified`) is
  struck RED and drops out; the 2025 MLTSS figure slides sideways into a GREY tray labelled `superseded` ("withheld,
  not deleted — still in the index") with the stamp "superseded by 2026"; the reranker's dashed gate stays open and
  does nothing ("off in `just up`"; in E7 the same gate reorders the cards with scores); two curated cards are pinned
  on top, the duplicate copy of the curated MLTSS card in the main stream fades (dedupe); the funnel's mouth lets
  exactly five through. Counters at the side, with the arithmetic shown: "main 10 → −1 unverified → −1 superseded =
  8 · curated chute: 7 returned → 2 kept (≤ 2, heading must name the group) · 2 pinned + (8 − 1 duplicate = 7) → cut
  to 5" (the scratch run's numbers; "7" is what our fake returns for the curated filter, the real count is whatever
  Bedrock finds in the curated document, ≤ 10, INFERRED until A8b). Corner sticker on the whole funnel: "toy cards to
  show the rules; in a real lookup these may not fire".

- **V-E4c · `SpeakableSorter` — the voice side's three moves (S08).** Five GREEN cards arrive at a workbench in `web`.
  Move 1, **clean**: blank or duplicate cards are binned (none here), the pile is capped at six. Move 2, **speakable**:
  one card is flipped to show its Markdown (a `##` heading, `**bold**`, a bullet, `<br>`, a link, a table) and is fed
  through a press that prints plain sentences; a table becomes one line per row with column labels ("JACC; Age: 60+;
  Income limit 2026: $4,855/mo."). Move 3, **sort**: the cards line up by a date ruler, newest left; the
  "County Offices on Aging · 2026-08-11" card jumps over "MLTSS Application Guidance · 2026-04-10"; then the two
  pushpinned curated cards are lifted to the front. A ghost row above shows retrieve's order for comparison. Finally a
  long WHITE sticky note (2,376 characters, scrolling) is clipped on top: the `guidance`.

- **V-C · `EventBrackets` (from E3) — the TOOL block, "a letter inside an envelope" (S09).** E3's dashed "E4" block is
  now drawn solid: `contentStart` (type TOOL, role TOOL, `toolResultInputConfiguration.toolUseId` = the claim ticket
  number) → `toolResult` → `contentEnd`, under a fresh content UUID. Zoom into `toolResult`: its `content` field is a
  *string* — the whole tool result as JSON, escaped (`"{\"passages\": [{\"text\": …`), a smaller letter folded inside
  the bigger envelope. Size labels: ≈ 350 · 8,121 · 136 bytes (real-length ids; the `toolUseId` length INFERRED).

- **V-E4d · `AllRoadsToUnverified` — failure (S10).** Six common roads converge on one WHITE sign "I could not verify
  that right now": retrieve not configured · connection refused · 12 s timeout · 401 (key) · 502 (Bedrock throttle) ·
  200 with zero passages. A seventh, dotted PURPLE road stops short of the sign: "connection dropped mid-answer — not
  caught, no tool result sent (INFERRED)". Each road carries its exact `error` string on a RED placard. A wall labelled "server log
  only" stands between the 502 road and the caller: the AWS exception (with an ARN drawn as `arn:aws:…:<TEAM_ACCOUNT_ID>:…`)
  stays behind it.

- **V-E4e · `IntakeFunnel` — rules, not suggestions (S11).** Six boxes in `INTAKE_ORDER` (kind of help → county →
  relationship → start time → name → phone) as a vertical funnel, the current one lit. Side doors: "Did you mean
  Monmouth County?" (a phonetic guess that must be confirmed), "a week has 168 hours", `repeat_field`. From the left,
  The six question boxes are drawn **dashed** (advice: Nova is free to ask in another order); the save gate at the
  bottom is drawn **solid** (a rule). Labels: "Suggested to Nova: the next question (`intake_next_question`)" /
  "Enforced by code: what counts as a fact, nothing saved until every field and the readback pass, one file, never
  overwritten". YELLOW dashed arrows labelled with the model's arguments (`relationship: "daughter"`, `timeline: "now"`,
  `caller_name: "Ann"`) hit a WHITE gate "did the caller say it?" and bounce off until the transcript (a scroll on the
  right) contains the matching line ("I'm her daughter."). At the bottom, the phone gate: a ten-slot digit display that
  fills only when the assistant's last turn reads all ten digits *and* asks "correct?", and a green lamp that lights
  only on a caller turn that is *exactly* a yes. Then a GREEN JSON file drops into `./data/intakes/` with a lock icon
  labelled `open(…, "x")`; a second identical save bounces ("already saved").

- **V-E4f · `TwoPaths` — one retrieve, two products (S12).** Split screen with the same `retrieve` box in the middle.
  Left: the spoken path (mic → WS → bridge → Nova → toolUse → voice tool → retrieve → … → speech + cards). Right: the
  typed path (form → `POST /api/ask` with `Origin` → bridge → retrieve → cards, **no model**). Differences as tags on
  each side: `program` and caller facts (left only); newest-first re-sort (left only); `guidance` (left only); cards'
  heading `document` vs `title`; "not an answer" banner (right only).

- **V-Q · `JourneyStrip` — one question, 19 stages (S13; reused in E12).** A long horizontal strip of 19 numbered
  cells, grouped under four lane headers (browser · `web` · `retrieve` · AWS). Each cell has a one-line label, a
  location badge (GREY laptop / BLUE container / ORANGE AWS), a cost badge (none, GOLD stopwatch, GOLD coin) and a
  small "who decides" chip (Nova / Bedrock / our code). The Nova stopwatch is one continuous GOLD bar under cells
  3–19; the coin slot sits on cell 13 only, labelled "pays for: embedding the question (Titan) + one vector query (S3
  Vectors) · price in E10" (INFERRED billing model; E10 settles it); cell 12 gets a GREY "negligible, once" badge.
  When the mock switch flips, the AWS cells (3, 6–8, 13, 17–18) turn dashed and are stamped FAKE. The YELLOW token walks the
  strip in ~25 seconds at the end; the episode ends on the full strip.

## Journey tracker (top strip)

`web (toolUse) · voice tool · /retrieve · retrieve · Bedrock KB · retrieve · voice tool · Nova · page`. Part 1 lights
the first five; Part 2 the rest. In S11 the tracker switches to the intake lane (`save_intake · gate · file`). No
tracker in S01's first 20 seconds and on S13 (the strip itself replaces it).

## Scene plan

Notation: **SHOW** = the picture; **SAY (intent)** = what the narration must achieve, in plain words (the script
writes the lines); **TOY** = the CareOneX example on screen, quoted; **TAG** = evidence tag on screen; **≈ s** =
approximate final seconds (narration ÷ 2.9 words/s × 1.3, plus ponder timers). `path:line` at `b75a300`; `voice/…` =
`src/voice/careonex_voice/…`; `retrieve/…` = `src/retrieve/careonex_retrieve/…`. "scratch" = the 2026-11-30 offline run.

### Part 1 · Out to the library

**S01 · Sources before speech (~250 words, ≈ 112 s) — `s01_sources_first.py` · `SourcesFirst`.**
- SHOW: the slow-motion call (schematic browser, `illustration` until A9): user bubble; spinner "Checking program
  information…"; five source cards slide in, in the scratch run's voice order (card 1 pinned, "$2,982 per month";
  card 2 the JACC card with a small RED "?" that stays until S06/S08); a beat; the CareOneX bubble and the first audio crates. A RED "?" over
  the gap. Then a timeline (time left to right) with three lanes — `voice_session.py`, the bridge's 0.12 s ticks,
  Nova — showing `record["output"] = …` (a GREEN stamp), the send (three WHITE envelopes), the next tick picking up
  the record (cards), and Nova's "thinking" bar before the first `audioOutput`. Inset (RED-free, WHITE): E3's measured
  mock timeline where the beep arrives ~65 ms before `finished`. Calendar ribbon: lookup tool born 10-04 (Nadir,
  `c7aa75f`), and "record first" since that same day (Nadir, `c7aa75f`); the record found by `toolUseId` (plus
  `result_sent` and timestamps) since 10-08 (Caroline, `fbdeb53`).
- SAY (intent): the puzzle; the two-line answer (record, then send); the bridge only *reads* the record on its next
  glance; Nova is a model and must generate speech, so the cards usually win; in mock mode the order can flip, which
  proves it is a race, not a promise; the promise of the episode and the one loud rule about evidence.
- TOY: `voice/voice_session.py:277-279`
  ```python
  record["output"] = result_json
  try:
      delivered = await self._send_tool_result(tool_use_id, result_json)
  ```
  `src/web/server.py:270-272` (`state = "finished" if "output" in call else "running"`) and `:293`
  (`await asyncio.sleep(0.12)`); `docs/milestone4/design.md:491-492` ("so the sources often appear on the page before
  the caller hears anything").
- TAG: READ IN CODE; TEAM NOTES (design.md); real-call ordering INFERRED (A9 settles); mock ordering MEASURED (E3).

**S02 · "Let me check" is an event (~430 words, ≈ 193 s + 8 s ponder) — `s02_claim_tickets.py` · `ClaimTickets`.**
- SHOW: V-E4a. Opens on the **menu card**: the four tools Nova was given, the prompt's "RAG ON DEMAND" line and the
  tool description's "Only use for a complete factual question…", tagged "Nova's choice: prompt only, no code
  check". **Ponder P1** over it (prediction, before the reveal). Then inside V-C (E3's brackets), the `toolUse`
  envelope arriving. The clerk, the ticket, the record
  card, the runner, the side room. A 5-second counterfactual first: the cook picks up the phone himself, the audio
  conveyor freezes for 1.2 s, a silence bar appears on Nova's side; rewind; the cook hands the phone to a runner and
  the conveyor keeps moving. Then the two-ticket race and the RED "before 10-08" inset.
  Last beat: the bridge's lighthouse (E3's `TwoLoopsAndAPoll`) sweeps the board, sees the record with no
  `output` and sends `tool … running`; the page's spinner appears.
- SAY (intent): first, what Nova was given: a menu of four tools, named in one line, and a prompt that says when to
  look things up; whether it does, and with which arguments, is Nova's choice — no code forces a lookup (that is why
  the smoke test has `--expect-tool`); then: Nova doesn't call anything; it *asks*, by name, on the line we opened,
  with its arguments as a JSON string; our session writes the request down and starts a separate job for it, so audio
  keeps flowing both ways while the lookup runs; the job hands the slow, blocking parts (an HTTP call, a disk write)
  to a helper thread — if the one cook from E3 made the phone call himself, the audio conveyor would stop for about
  a second and Nova would hear silence; the answer goes back to Nova stamped with its own ticket number (true since
  the first day); what Caroline fixed on 10-08 was our own notebook: the answer used to be written onto the newest
  record card, so with two overlapping lookups the slow answer overwrote the fast call's card and the slow call showed
  nothing on the page or in the smoke report; now each answer goes onto the card found by its ticket, pinned with a
  test; the bridge reads the board, and the page shows "Checking program information…".
- TOY: `voice/providers/nova_sonic/session.py:140-141` (`elif "toolUse" in event: self._start_tool(event["toolUse"])`);
  `voice/voice_session.py:121-130` (the record, `asyncio.create_task(self._run_tool(…))`), `:68-71` (the comment "a
  record is found by its toolUseId (never "the last one")"); `voice/tools.py:139`
  (`run_in_executor(None, lookup_program_info_sync, args)`); `src/voice/tests/test_tool_results.py:22-50`
  (`tu-slow`, `tu-fast`); `src/web/server.py:270-281`; `src/web/static/app.js:63` (the label);
  `voice/tools.py:128` (`TOOLS`, the four tools), `:22-30` (the lookup description); `voice/prompt.py:79-88` ("RAG ON
  DEMAND: Call lookup_program_info for a complete specific factual question … Do NOT call retrieval for greetings …");
  `git show c7aa75f` (10-04: output written to `tool_calls[-1]`, then the three events with the call's own
  `tool_use_id`) and `git show fbdeb53` (10-08: "store tool outputs by toolUseId instead of tool_calls[-1]").
- TAG: READ IN CODE; author/date READ IN CODE (`git log -S`, `git show`); "no code forces a lookup" READ IN CODE
  (no check exists on the voice path) and TEAM NOTES (`docs/retrieve-voice-request-path.md:144`).
- **Ponder P1** (8 s, a prediction asked over the `toolUse` envelope *before* the reveal): "Nova wants a fact. Who
  opens the network connection: Nova, AWS, or our `web` container?" — "Our `web` container. Nova only asks for a tool
  by name; it never learns there is a `retrieve`, a port, or an HTTP request."
- Quick check q1: "While the lookup runs, does your microphone audio still reach Nova?" — "Yes: the tool runs in its
  own task, the stream keeps flowing."

**S03 · Building the question (~300 words, ≈ 134 s) — `s03_building_the_question.py` · `BuildingTheQuestion`.**
- SHOW: Nova's arguments as four YELLOW tags (`query`, `program`, `age`, `county`) dropping onto a workbench.
  `build_lookup_query` glues `age` and `county` onto the question as a bracketed tail: *"…New Jersey? (person aged 74;
  Monmouth County)"*; `program` is set aside in its own slot ("becomes a filter, S05"). Second beat: a tag reading
  `county: "New Jersey"` hits `normalize_county` and comes out `None`; no county is glued on; instead a line is added
  to the guidance sticky note: *"'New Jersey' is not a New Jersey county, so no county was used; ask which county if it
  matters."* Third beat, the intake side: the caller says "mom mouth"; `possible_county` suggests Monmouth, but the
  answer is a *question* — "Did you mean Monmouth County?" — never an accepted county. Calendar: `normalize_county`
  10-08 (Caroline), the "mom mouth" hints 10-16 (ported by Marco from the `feat/sonic_with_rag` branch),
  `build_lookup_query` 11-06 (pulled out so evaluation sends the same query as the voice tool).
- SAY (intent): the model gives arguments; our code decides what reaches the search; facts are glued into the text
  rather than sent as filters (a 74-year-old is not a catalog label); only real counties count, because the model
  sometimes passes the state or a town — the tool description says so, and the code enforces it anyway; the fixture
  question in our smoke test literally says "My mother lives in New Jersey", which is why this matters; a phonetic
  guess is a suggestion the caller must confirm; the function is shared with the evaluation code so test queries are
  production queries.
- TOY: `voice/knowledge/retrieval.py:39-54`; `voice/tools.py:43-44` (the `program` "NEVER guess" and `county` "Never the
  state name 'New Jersey' and never a town" descriptions); `voice/counties.py:21-28` (`normalize_county`), `:33-37`
  (`"mom mouth": "Monmouth"`), `:40-53`; `voice/intake/questions.py:118-123`; scratch output:
  ```text
  build_lookup_query -> 'What is the income limit for MLTSS in New Jersey? (person aged 74; Monmouth County)'
  build_lookup_query(county='New Jersey') -> ('What is the income limit for MLTSS in New Jersey?', [], 'New Jersey')
  possible_county('mom mouth') -> Monmouth      possible_county("my mom's") -> None
  intake_next_question … county 'mom mouth' -> {'field': 'county', 'ask': 'Did you mean Monmouth County?', …}
  ```
  `voice/knowledge/retrieval.py:176` (the ignored-county sentence); `src/voice/tests/test_passage_format.py` (the
  `test_state_name_is_not_used_as_a_county` test); `voice/smoke.py:3-4` (the fixture question).
- TAG: READ IN CODE; outputs MEASURED; "Nova passes these arguments" INFERRED.
- Quick check q2: "Why is age glued into the text instead of sent as a filter?" — "There is no 'age' label on the
  shelves; S3 Vectors filters only exact labels. Text can still steer the search."

**S04 · The request, literally (~400 words, ≈ 179 s) — `s04_the_request.py` · `TheRequest`.**
- SHOW: V-A, the token leaving `web`. The envelope opens (E1's anatomy, "see E1" chip): request line, headers, blank
  line, body — the scratch capture verbatim. The PINK label `http://retrieve:8080/retrieve` with a tiny phone-book
  lookup ("`retrieve` → the retrieve container", Compose DNS). The `x-api-key` header drawn as an empty slot with a
  dashed outline ("only when `CAREONEX_RETRIEVE_API_KEY` is set: in M3, against the cloud; never in `just up`"). A
  WHITE stopwatch on the arrow: 12 s. A small "why a separate service?" card with a "see E6" chip: two callers on
  the same door (the voice tool here, the typed box in S12), retrieve's own AWS libraries and the reranker inside it,
  and in M3 the same request sent to a cloud address while the voice stayed on the laptop ("see E8, E9"). Calendar:
  `CAREONEX_RETRIEVE_URL=http://retrieve:8080` (M2 layout), the key header 11-11 (M3, Helen, `c2268a0`).
- SAY (intent): the tool is one function, `lookup_program_info_sync`, running on the helper thread; it builds a small
  JSON body — the glued question, five passages wanted, the search mode `baseline`, and the program if Nova named one
  — and makes one `POST` with Python's own `urllib`, no framework; the address is a Compose service name, the same
  one from E1; if the key variable is set, the key rides in a header; it waits at most 12 seconds; the comment in the
  code says a single lookup already takes about 1.2 s against a 1 s turn target, which is why the default is one
  search mode with no extras ("baseline"), and why `feedback` mode is opt-in; and why this is an HTTP request at
  all, when the voice agent itself is a library imported into `web` (E3): retrieve is its own service because more
  than one caller uses the same door — this voice tool and the typed box (S12) — it carries the AWS libraries and the
  reranker so `web` doesn't have to, and in M3 it alone moved to the cloud while the voice stayed on the laptop: same
  request, different address. (The evaluation scripts import the same retrieve code as a library instead.)
- TOY: scratch capture:
  ```http
  POST /retrieve HTTP/1.1
  host: 127.0.0.1:<port>            ← in Compose: retrieve:8080
  content-type: application/json
  content-length: 155
  user-agent: Python-urllib/3.13     ← 3.12 in the container (E1)

  {"query": "What is the income limit for MLTSS in New Jersey? (person aged 74; Monmouth County)", "top_k": 5, "search_mode": "baseline", "program": "MLTSS"}
  ```
  `voice/knowledge/retrieval.py:30-36` (`_post_json`, the `x-api-key` branch), `:77-91` (payload), `:78-81` (the 1.2 s
  comment), `:98`; `voice/config.py:9-10` (`RETRIEVE_URL`, `RETRIEVE_TIMEOUT_S = … "12"`); `docker-compose.yml:145-146`;
  the second caller `src/web/server.py:132-156` (`forward_to_retrieve`); evaluation imports the library
  (`evaluation/intent_parent_experiment.py:33`); M3 cloud address in `docker-compose.cloud.yml` (never shown: `<SERVICE_URL>`).
- TAG: MEASURED (scratch capture); READ IN CODE; "~1.2 s" TEAM NOTES (a code comment).
- Quick check q3: "Inside `web`, the URL says `retrieve`. What would `localhost:8080` reach?" — "`web` itself, where
  nothing listens on 8080 (E1)."

**S05 · Retrieve's nine stops (~660 words, ≈ 296 s + 8 s ponder) — `s05_nine_stops.py` · `NineStops`.**
- SHOW: V-E4b, stop by stop, with V-D starting at stop ④.
  1. **Five counters, then the key**: first the five labelled counters behind door 8080 (about 40 words; a GREY
     footnote chip: "+ FastAPI's own `/docs`, `/openapi.json`, keyless, see E1/E9"): `/` and
     `/health` say "I'm alive"; `/retrieve` searches; `/rerank` re-orders passages you hand it with the fine-tuned
     model (and answers 503 when reranking is off, as in `just up`); `/corpus` lists the documents in S3. Lock icons
     on the three that need the key, GOLD coin slots on `/retrieve` and `/corpus`. Then the bouncer at `/retrieve`;
     with no `CAREONEX_API_KEY` set (local), he waves everyone through and the startup log says so; with a key set, a
     wrong header gets 401 and the coin slots stay untouched (counter "Bedrock calls: 0").
  2. **Validation**: the body is held against a form (`query` 2–1000 characters, `top_k` 1–20, `search_mode` one of
     four words); `{"query": "x"}` bounces with FastAPI's own 422 body. Side door: "where is the library?" →
     `CAREONEX_KB_ID`, else read `config/knowledge-base.json` from the bucket (on the first lookup one STS call —
     chip: "STS: AWS's 'who am I?' desk; retrieve asks it once for the account number so it can name the team bucket
     (see E5)" — plus one S3 read, then remembered); if neither works, 503. In mock mode the envelope is diverted here
     to the FAKE box.
  3. **Filter**: "MLTSS" is looked up in a table of aliases and becomes **two** exact labels — the program itself and
     "All DoAS programs" (the shared program guide). The JSON appears in full.
  4. **Ask for more, twice**: `numberOfResults` is not 5 but **10** ("shortlist ten, keep five"). **Ponder P2** here,
     *before* the second arrow appears. Then a 20-second born-on card in GREEN: "CareOneX curated summary · source_id
     `careonex_curated` · written by the team (10-04, Nadir), figures reviewed 10-19 · its own search since 10-19",
     with one quoted line: "Income limit 2026: $2,982 per month for a single applicant". Then the second arrow leaves
     at the same instant as the first: a search restricted to that summary. Two coin slots click. The stopwatches
     show 0.30 s each ("helper 1", "helper 2"); the whole lookup's wall clock reads 334 ms, not ~600. One subtitle line
     only: "the log line still says `searches=1` (it counts query variants, not calls) → E10".
  Stops ⑤–⑨ are previewed as greyed plates ("next scene: our rules").
- SAY (intent): retrieve is a small FastAPI program whose real work is one function; FastAPI runs two checks before our
  code even starts (the key as a "dependency", the body as a typed form), and both refuse *before* anything costs
  money; retrieve finds the library by reading a note the pipeline left in the bucket, so no id lives in the code;
  S3 Vectors can only match labels exactly, so friendly names are mapped to catalog labels, and an unknown name means
  "no filter", never "no results"; we ask for ten because the next stops may remove some; and the hidden second
  search: the team's own reviewed summary of the 2026 program limits, a document written by the team and checked
  line by line, gets a search of its own, because similarity alone once ranked its JACC section below the JACC web
  page with a different figure ($1,156 against the reviewed "up to about $1,090"); whenever the program *or the
  question* names a program with a reviewed section, retrieve runs that curated search in parallel — two Bedrock
  calls for one lookup, though our API doc says one. Both run at once, so the lookup takes about as long as the
  slower of the two, not the sum (the wall clock, not `latency_ms`, which times only the main search). Conny's
  integration test is where this became a number: it asserts two calls.
- TOY: `retrieve/app.py:137-158` (whole endpoint, 22 lines), `:137` (`dependencies=[Depends(require_api_key)]`),
  `:140-141` (mock), `:143-146` (KB → 503), `:151`; `retrieve/api/auth.py:27-33`; `retrieve/api/models.py:16-25`;
  `retrieve/config.py:36-46`; `retrieve/retriever.py:143-161` (`"mltss": ["NJ FamilyCare / Medicaid MLTSS", "All
  DoAS programs"]`), `:185-199`, `:316-317` (`CANDIDATE_MULTIPLIER = 2`, `MIN_CANDIDATES = 10`), `:433`, `:439-440`,
  `:287-311` (`_curated_for`, the docstring "Similarity alone ranked the curated JACC section below the JACC web page…"),
  `:256` (`CURATED_MAX = 2`), `:438, 530, 555-557` (the `latency_ms` timer), `:636-638` (the log line);
  `retrieve/app.py:78-158` (the five endpoints), `:102-108` (`/corpus` → `config.bucket_name()`), `:114-117` (`/rerank`
  503 when off); `src/data/catalog/curated/nj_doas_2026_program_limits.md:43` (the quoted line); commits `821ea2b`
  (10-04, curated summary added), `bd8d8ce` (10-19, "Curated review"), `07712d6` (10-19, the curated search: "Similarity
  had ranked the JACC web page ($1,156) above the curated 'up to about $1,090'"). MEASURED JSON and calls:
  ```json
  build_filter("MLTSS") =
  {"orAll": [{"equals": {"key": "program", "value": "NJ FamilyCare / Medicaid MLTSS"}},
             {"equals": {"key": "program", "value": "All DoAS programs"}}]}
  ```
  ```text
  Bedrock call 1  t=73 ms  helper 1  numberOfResults 10  filter {"equals": {"key": "source_id", "value": "careonex_curated"}}
  Bedrock call 2  t=73 ms  helper 2  numberOfResults 10  filter {"orAll": [ …MLTSS… , …All DoAS programs… ]}
  wall time of the voice tool 334 ms   (latency_ms 300 = main search only)
  log: retrieve 300ms (planning 0ms) mode=baseline status=not_requested searches=1 k=5 filter=True hits=5 superseded=1 q='What is the income limit…'
  ```
  `tests/integration/test_bridge_to_retrieve.py:88-91` (Conny, 11-26); `src/retrieve/API.md:57` (the stale "one
  query"). Failure bounces: `422 {"detail":[{"type":"string_too_short",…}]}` and `401 {"error":"unauthorized",…}`
  with "Bedrock calls made: 0" (scratch). Calendar: filter and 10-candidate pool 10-04 (Nadir, `c7aa75f`, `d735834`),
  curated search 10-19 (Nadir, `07712d6`), key and error shape 11-11 (Helen, `5eba552`), mock branch 11-23 (Conny,
  `cabdaab`).
- TAG: READ IN CODE; MEASURED (JSON, calls, timing, log line); TEAM NOTES (API.md, stale). Course versions: L18
  05:42; L5 21:27 "Filters come first".
- **Ponder P2** (8 s, asked at stop ④ before the second arrow appears): "This lookup names MLTSS. How many Bedrock
  searches will it make?" — "Two. The curated search runs in parallel. The API doc says one; an integration test made
  the hidden cost a visible number."
- Quick check q4: "Which of retrieve's five endpoints call AWS?" — "`/retrieve` (Bedrock, plus one STS call and one S3
  read the first time, to find the KB) and `/corpus` (S3, plus one STS call the first time to find the bucket name).
  `/`, `/health` and `/rerank` don't (per request)."

**S06 · Our rules, not Bedrock's (~375 words, ≈ 168 s + 8 s ponder) — `s06_our_rules.py` · `OurRules`.**
- SHOW: V-D completes (corner sticker: "toy cards to show the rules; in a real lookup these may not fire"). ⑤ the
  `[toy]` side-by-side row without `table_verified` is struck RED (`dropped_unverified`), after a 10-second picture of
  what could go wrong: the state's side-by-side table lists three programs in one row, far from their figures; if a
  row's columns shift during extraction, "JACC" lines up with the MLTSS income figure, and Nova would quote the wrong
  program's limit. ⑥
  `prefer_latest`: the cards that state a dollar figure are grouped by program; within MLTSS the 2026 figure sets the
  bar and the `[toy]` 2025 figure slides into the GREY `superseded` tray; a card with no `$` stays whatever its date.
  Inset: the three toy JACC passages ($2,901 · 2025, $4,855 · 2026, "Apply at your county office on aging") → two
  kept. ⑦ the reranker gate, dashed, "off in `just up`"; a small sign "on in the M3 deployment and `just
  serve-cross-encoder`; see E7, E9". ⑧ the curated pin: the reviewed MLTSS and JACC sections go on top (WHITE
  pushpins); the duplicate curated card already in the pool fades. Here the hook's RED "?" is answered: "why JACC for
  an MLTSS question? Because the voice tool glued 'Monmouth County' onto the question, and 'county' is itself a
  curated alias" (`retriever.py:248`; MEASURED; whether that is intended is open question 1). ⑨ the cut: five through.
  Closing frame of the funnel (once A8 exists): the **real** `superseded` and `dropped_unverified` lists from capture
  A8, possibly empty — "in the real MLTSS lookup these rules removed: …" (an empty list is itself an honest beat).
  Part 1's last frame: five cards at the funnel's mouth and the timed **Ponder P3** (see the seam).
- SAY (intent): Bedrock decided one thing — which chunks sit near the question; everything else is the team's written
  policy (the source-precedence decision record): a table the extractor couldn't verify is never spoken; when a newer
  year's figure exists for the same program, the older one is withheld — not deleted, listed in `superseded`, so you
  can see what was hidden; only figure-bearing passages compete, so a dateless "apply here" line is never withheld;
  the reranker would re-order the survivors with the fine-tuned model, but on a laptop it is off; the team-reviewed
  summary always goes first, because similarity alone once ranked it below a web page with a different figure
  ($1,156 against the reviewed "up to about $1,090"); the surprise from the hook: the JACC section is pinned too,
  because the glued-on "Monmouth County" contains the curated alias "county"; then cut.
- TOY: `retrieve/retriever.py:105-116` (`figure_year`), `:119-138` (`prefer_latest`, docstring "a passage without
  figures … must not withhold the only published figure"), `:328-330`, `:532-536`, `:538-552`, `:333-336`, `:555-562`
  (`except …: # the main search already answered; the curated pin is a bonus`); `retrieve/rerank.py:25-29`;
  `docker-compose.mock.yml:14`; `docs/decisions/source-precedence.md` rules 2 and 5. Scratch output:
  ```text
  dropped_unverified: ['chunks/nj_doas/nj_doas_programs_side_by_side_2026.pdf/0007.md']
  superseded: [{"program": "NJ FamilyCare / Medicaid MLTSS", "year": 2025, "superseded_by_year": 2026, "title": "[toy] An older MLTSS page", …}]
  rerank_mode: none | rerank_status: not_requested
  curated pin: ['MLTSS (NJ FamilyCare / Medicaid Managed …', 'JACC (Jersey Assistance for Community Ca…']
  final: curated MLTSS · curated JACC · MLTSS Application Guidance 2026-04-10 · County Offices on Aging 2026-08-11 · JACC brochure 2026-03-12
  ```
  `checks/policies.py` JACC toy: kept `$4,855 … 2026` and `Apply at your county office on aging.`; superseded
  `{"program": "JACC", "year": 2025, "superseded_by_year": 2026, …}`. Calendar: `prefer_latest` 10-04 (Nadir,
  `d735834`), curated pin 10-19 (Nadir), table rule 11-06 ("Claude", `33ce79e`), cross-encoder 11-11 (M3).
  `retriever.py:239-240` (the side-by-side row "lists the three programs far from their figures"), `:326-328`
  (`unverified_side_by_side`), `:248` (`"county": ("Older Americans Act", "JACC")`); scratch §0
  (`curated_section_groups` with and without the glued tail).
- TAG: READ IN CODE; MEASURED (toy runs; the "county" side effect); its intent INFERRED; the table-shift picture is
  an `illustration` of the failure the rule prevents (INFERRED from the comment, not an observed misquote); TEAM
  NOTES (decision record). Errata card: `design.md` §6.1 "with the reranker on" → off in `just up` (C5).
- **Ponder P3** (8 s, the seam, answered in S08): "Five cards in retrieve's order. Predict the order Nova hears: the
  same, reversed, or something else?" — answered in S08.
- Quick check q5: "A 2025 figure is the only one the state has published. Is it withheld?" — "No. Only an older figure
  *for a program that also has a newer one* is withheld."

### Part 2 · Back to the voice

**S07 · The answer JSON (~250 words, ≈ 112 s) — `s07_answer_json.py` · `AnswerJSON`.**
- SHOW: the JSON envelope flies back up the PINK arrow to `web` (V-A, return leg, WHITE 200 badge). It unfolds as a
  tree, trimmed to two passages: `query`, **`knowledge_base_id`** (a blur bar slides over it, stamped `<KB_ID>`),
  `filter`, `top_k`, `latency_ms`, `passages[]` (each with `text`, `score`, `title`, `program`, `effective_date`,
  `s3_key`, `rerank_score`, `preferred`…), `superseded`, `search_mode`, `queries_used`, `rerank_mode`,
  `rerank_status`, `rerank_error`, `rerank_latency_ms`. Then two versions side by side: the **M3 deployed answer**
  from `API.md` (rerank used, `latency_ms` 412, `rerank_latency_ms` 545, `rerank_score` 3.90 on the $2,982 passage and
  `null` on the curated one) and the **mock** answer (`knowledge_base_id: "mock"`, `queries_used: []`, `latency_ms: 0`).
- SAY (intent): this is the whole answer, the same shape on every road; the fields the voice side relies on are listed
  in the API doc's "Compatibility" section; one field names our knowledge base and must never be shown — every real
  capture deletes it first; two latency numbers, because the search and the rerank are timed separately so a
  dashboard can tell which one is slow (E10) — and `latency_ms` times only the *main* search: its timer stops before
  the parallel curated search is collected, so it can understate the whole request (`retriever.py:438, 530,
  555-557`); the curated passage has no rerank score because it is pinned *after*
  the rerank; mock mode keeps the shape but skips the search, so a few diagnostics look different — `queries_used` is
  empty there.
- TOY: `retrieve/retriever.py:48-69` (`RetrievalResult`, `:51` `knowledge_base_id: str`); `src/retrieve/API.md:195-243`
  (the deployed example, KB id already hidden there; scores 0.818 / 0.796, `rerank_score` null / 3.90) and `:287-295`
  (Compatibility); `retrieve/mock.py:52-54`; scratch mock output (`'knowledge_base_id': 'mock', 'filter': None, …
  'queries_used': []`).
- TAG: READ IN CODE; TEAM NOTES (API.md example, deployed 2026-11-11); MEASURED (mock).
- Quick check q6: "Why is `rerank_score` null on the first passage?" — "It's the pinned curated summary, added after
  the rerank."

**S08 · Speakable, sorted, with a sticky note (~420 words, ≈ 188 s) — `s08_speakable.py` · `SpeakableSorter`.**
- SHOW: V-E4c, move by move, with the real Markdown → speech example and the table example; then the sort with the
  ghost row of retrieve's order above; the County Offices card jumping over the $2,982 card; the pins lifted to the
  front (this answers P3 and the hook's second card). A contrast card: "Retrieve's rule (`prefer_latest`): *which*
  figures are allowed — older ones removed. Voice rule (`delivery_order`): *in what order* the survivors are read —
  newest first." Both written on day one (10-04), before the reranker existed; since 11-11 (Helen, `c2268a0`) the
  voice side keeps the reranker's order when it ran. A PURPLE INFERRED tag: "with the reranker off, this can push the
  $2,982 passage below a county-office page; nobody has measured whether that hurts — try it in `evaluation/`". Then
  the sticky note unrolls; three phrases highlight as they are read: "one or two short sentences, ideally
  under 35 spoken words", "use the passage marked preferred … otherwise … the latest year, and say the year", "Never
  say 'not eligible' … say who decides … offer the callback". Last line of the note, appended by code: "Caller facts
  to check against: person aged 74; Monmouth County." Small chip: the shaped passage also carries `source_url` and
  `chunk_id` "never spoken; for traceability".
- SAY (intent): retrieve's JSON is written for programs, Nova reads aloud whatever it is given — so the voice side
  shapes it: duplicates and blanks out, at most six (one more than asked; harmless), Markdown stripped so Nova doesn't
  say "asterisk asterisk", a table turned into one sentence per row with each value labelled by its column, publisher
  names dropped from titles because Nova once announced the agency as the decider; then the surprise — with the
  reranker off, the voice side re-sorts by **effective date, newest first**, a rule from the very first day (10-04)
  meant to "prefer the latest"; Bedrock's relevance order is replaced, so a county-office page from August can be read
  before the passage that holds the figure; with the reranker on (M3), its order is kept; the reviewed summary is
  always first; why two "prefer the latest" rules in two services: retrieve's decides which figures survive, the
  voice side's decides the reading order, both from day one, before there was a reranker whose order was worth
  keeping; nobody has measured whether newest-first hurts answers when rerank is off (INFERRED gap; open question 4,
  and a job Conny could do in `evaluation/`). Then the sticky note: per-answer instructions that ride with the evidence, because the system prompt
  is far away and this note arrives exactly when the answer is composed.
- TOY: `voice/knowledge/retrieval.py:110-122` (dedupe, `[:6]`), `:123-139` (shape, `"never speak the URL"`), `:57-67`
  (`delivery_order`, "newest effective_date first, unless … reranked … preferred summary first"), `:145`, `:149-176`
  (guidance), `:189-198` (`_spoken_title`, docstring "was spoken as the office that decides"); `voice/knowledge/passages.py:57-82`,
  `:11` (`PASSAGE_MAX_CHARS = 2800`). Scratch outputs: the before/after of `test_passage_format.py`'s own inputs
  (`"JACC; Age: 60+; Income limit 2026: $4,855/mo."`); retrieve's order vs voice order (preamble table); `guidance chars:
  2376`; `delivery_order` toy `a,b,c,d(preferred)` → baseline not reranked `d, c, b, a`, reranked `d, a, b, c`. Tests:
  `src/voice/tests/test_retrieve_client.py:40, 45`; `tests/integration/test_voice_to_retrieve.py:43-53`. Calendar:
  newest-first 10-04 (Nadir, `d88d328`), speakable passages 10-08 (Caroline), reranker order kept 11-11 (Helen,
  `c2268a0`).
- TAG: READ IN CODE; MEASURED.
- P3 (asked at the end of S06) is answered here: "Something else: newest date first — not retrieve's relevance
  order — with the reviewed summary in front."
- Quick check q6b (end of S08, reasoning, untimed): "If the reranker were on, would the County Offices card still jump
  ahead? Why?" — "No. When `rerank_status` is `used`, `delivery_order` keeps the reranker's order and only lifts the
  reviewed summary to the front (`retrieval.py:57-67`)."

**S09 · Three events back to Nova (~175 words, ≈ 78 s) — `s09_three_events.py` · `LetterInEnvelope`.**
- SHOW: V-C's TOOL block, solid now; the claim ticket from S02 clipped to `toolResultInputConfiguration.toolUseId`;
  zoom into `toolResult.content`: the escaped JSON string, the smaller folded letter. Size labels ≈ 350 · 8,121 ·
  136 bytes. Then the `par` moment from `design.md` as two parallel arrows: record → bridge tick → page (cards), and
  record → three envelopes → Nova → (generation bar) → audio. A small box: `result_sent` — "we mark it delivered only
  if all three envelopes went out; a fluent answer is not proof".
- SAY (intent): the answer goes back on the same line, as a short bracket of its own — open a TOOL block naming the
  ticket, put the result inside, close it; the result is JSON written *as text inside* JSON, a letter inside an
  envelope; then Nova composes its spoken answer from it; and our session marks the call as delivered only if all three
  envelopes went out — because a stream can close mid-call, and a fluent answer is not proof the tool worked.
- TOY: `voice/providers/nova_sonic/events.py:55-78`; `voice/providers/nova_sonic/session.py:158-162` ("Delivered only if
  all three events … went out on an open stream"); `voice/voice_session.py:278-286`; `docs/milestone4/design.md:638` (moved to exercise 8); scratch (sizes re-measured 2026-12-01 with 36-character uuid4 ids and `ensure_ascii=False`; ids shown as
  placeholders, their length is what counts):
  ```text
  ≈350 bytes: {"event": {"contentStart": {"promptName": "<prompt-uuid>", "contentName": "<content-uuid>", "interactive": false, "type": "TOOL", "role": "TOOL", "toolResultInputConfiguration": {"toolUseId": "<tool-use-id>", "type": "TEXT", …
  8121 bytes: {"event": {"toolResult": {"promptName": "<prompt-uuid>", "contentName": "<content-uuid>", "content": "{\"passages\": [{\"text\": \"New Jersey home-care program limits for 2026 …
  136 bytes:  {"event": {"contentEnd": {"promptName": "<prompt-uuid>", "contentName": "<content-uuid>"}}}
  ```
  (`contentStart` ≈ 350 assumes a 36-character `toolUseId`, Nova's own id: INFERRED.)
  Tests `src/voice/tests/test_tools.py:19`, `test_tool_results.py:53`.
- TAG: READ IN CODE; MEASURED (sizes with real-length ids; `toolUseId` length INFERRED). Course version: L6 11:21.
  (The `result_sent`-on-the-page nuance — the bridge reports it once, at `finished`, so the page usually sees `false`,
  `design.md:638` — moves to exercise 8.)
- Quick check q7: "Why is the result a string and not a nested object?" — "That's Nova's event format: `content` is
  text; our JSON travels as text inside it."

**S10 · When things fail (~320 words, ≈ 143 s) — `s10_failures.py` · `AllRoadsToUnverified`.**
- SHOW: V-E4d. The six roads light one by one with their scratch `error` strings; each ends at the same WHITE sign. The
  `_UNVERIFIED_GUIDANCE` sticky note is read. On the page side: the source panel's two messages ("The knowledge search
  could not be reached, so CareOneX could not check this. Nothing here is verified." / "No supporting passages were
  found for this question."). Then the throttle story in four frames: Bedrock says "too many requests"
  (`ThrottlingException`), with an ARN in its message (chip: "ARN: AWS's full address for a resource; it contains the
  12-digit account number, drawn `<TEAM_ACCOUNT_ID>`") → retrieve's log gets the whole thing (behind the "server log only" wall) → the caller gets `502
  {"error":"upstream_unavailable","message":"The knowledge base search failed."}` → the voice tool says "retrieve
  failed: HTTP Error 502: Bad Gateway" → Nova says it could not verify. The call does not drop.
- SAY (intent): the six common failures all become the same honest sentence, never a figure from memory — no URL
  configured, retrieve down, too slow, a wrong key, AWS refusing, or simply nothing found; one honest exception in a
  single line: a connection that drops after retrieve started answering is not caught on the voice path, so no tool
  result is sent and the page's spinner stays on "running" (INFERRED from the code; open question 8); the model is told *not* to fill the gap
  and *not* to promise a follow-up unless a callback was really saved; and why our error messages are fixed text: AWS
  error messages can contain resource names with the account number in them, so they stay in the server log — which
  also means the log itself must be masked before anyone shares it.
- TOY: `voice/knowledge/retrieval.py:23-27` (the guidance text), `:71-75`, `:107-109`, `:121-122`;
  `retrieve/api/errors.py:1-4` docstring and `:14-26`; `retrieve/app.py:155-157`; `src/web/static/app.js:109-111`;
  the uncaught case: `retrieval.py:107` catches only `URLError`, `TimeoutError`, `JSONDecodeError` (urllib does not
  wrap errors raised by `getresponse()` or a short body read), and `voice_session.py:258-279` has no `try` around
  `_handle_tool`; the typed path catches `OSError` (`src/web/server.py:154`);
  scratch strings:
  ```text
  retrieve failed: HTTP Error 401: Unauthorized
  retrieve failed: HTTP Error 502: Bad Gateway
  retrieve failed: timed out
  retrieve failed: <urlopen error [Errno 111] Connection refused>
  no verified passages found
  knowledge base unavailable
  ```
  Tests: `tests/integration/test_voice_to_retrieve.py:56-62` and `test_bridge_to_retrieve.py:96-105` (the call
  survives; AWS text never reaches the page); `src/retrieve/tests/api/test_api_contract.py:116`.
- TAG: READ IN CODE; MEASURED; the uncaught mid-answer drop INFERRED (not run). (The parent-context `400 {"detail"}`
  shape is a request the voice tool never sends; it stays in the errata list below, not on screen.)
- Quick check q8: "Retrieve answers 200 with zero passages. Does Nova get to answer from memory?" — "No: 'no verified
  passages found' carries the same could-not-verify guidance."

**S11 · The callback gate (~470 words, ≈ 211 s + 8 s ponder) — `s11_callback_gate.py` · `IntakeFunnel`.**
- SHOW: the tracker switches to `save_intake · gate · file`. V-E4e: the funnel; `intake_next_question` returning one
  question at a time; the model's guessed arguments bouncing off the gate; the scroll of transcript lines (synthetic
  call) on the right; the early `save_intake` refused with `missing_field: relationship`; after the caller's real
  answers, the save refused again with `confirmation_required`; a last-four readback + "Yes." refused (the digit
  display shows only four slots lit); the full readback "two zero one, five five five, zero one four seven. Is that
  callback number correct?" + "Yes, that's correct." → the GREEN file drops into `./data/intakes/` named
  `<created_at>-<intake_id>.json`; a second identical save → `already_saved`; an attempt to open the same file again
  with mode `"x"` → `FileExistsError`. The page's line: "✓ Callback request saved locally · Reference …. No coordinator
  has been notified and no callback time is guaranteed." Inset: "What I've shared" shows only `caller_name`,
  `kind_of_help`, `county`, `timeline` as kept by the session — never phone or relationship (`county` and
  `kind_of_help` are the model's words, not checked against the transcript).
- SAY (intent): the same tool mechanism carries the intake, and here the stakes flip: a wrong figure can be corrected
  on a callback, a wrong phone number means nobody ever calls; so split the claim in two: *suggested* to Nova — the
  next question, from a fixed order, which Nova may or may not follow; *enforced* by code — what counts as a fact,
  nothing saved until every field and the readback pass, one file, never overwritten; three details (relationship,
  start time, name) count only if they are in the caller's own words ("my mom" tells us whose care it is, not who is
  calling; the model's arguments are not evidence); the phone number must survive the readback gate; the other
  fields (county, kind of help, age, hours, payer, language, notes) are taken from the model as given; the phone gate is fail-closed: the
  assistant's last turn must contain all ten digits in a row and ask whether it's correct, and the caller's very next
  turn must be a plain yes — an unrelated "yes" to an earlier question doesn't count; the record is saved once even if
  the model calls twice; the file is opened in a mode that refuses to overwrite; and it is just a local file —
  nothing is sent to staff, a database or AWS, which the tool tells the model to say. One honest caveat: the
  readback check reads the transcript of what Nova *planned* to say (speculative text), so after a barge-in it could
  credit a readback that wasn't fully heard (INFERRED; a live capture settles it).
- TOY: `voice/intake/questions.py:10-22` (`INTAKE_FIELDS`), `:26-33` (`INTAKE_ORDER`), `:131-136`;
  `voice/voice_session.py:156-177` (`_remember_intake_details`: transcript checks only for `relationship` `:169`,
  `timeline` `:171`, `caller_name` `:173`; every other field stored as given `:175`), `:208-242` (the `save_intake` branch, comment "The session, not the model, enforces
  readback + explicit affirmation and deduplicates saves"), `:243-258`; `voice/intake/evidence.py:11-52` (docstring "Do
  not store a role inferred from 'my mother' or 'my father'"), `:170-183`; `voice/intake/confirmation.py:1-7`
  (docstring "Fail-closed"), `:18-19` (the yes and no patterns), `:37-55`, `:85-95`, `:103-130`, `:127`;
  `voice/intake/store.py:41-56` (`open("x")`, "no staff dispatch is connected yet"); `voice/config.py:16-19`;
  `docker-compose.yml:19-24` (`./data:/data`); `.gitignore:38-39` ("Voice intake records (caller PII)",
  `data/intakes/`); `src/web/server.py:282-289`; `voice/providers/nova_sonic/session.py:127` (speculative). Scratch
  (`checks/intake_gate.py`):
  ```text
  intake_next_question with model guesses -> {'field': 'relationship', 'ask': 'What is your relationship to the person who needs care?', 'remaining': 4, …}
  validated details kept by the session: {'county': 'Monmouth', 'kind_of_help': 'help with bathing'}
  ```
  (The script's label says "validated"; on screen write "kept by the session": `county` and `kind_of_help` are stored
  as the model gave them, with no transcript check.)
  ```text
  early save_intake -> {'saved': False, 'missing_field': 'relationship', …}
  all answers, no readback yet -> {'saved': False, 'confirmation_required': True, 'callback_phone': '2015550147', …}
  after a last-four readback + yes -> {'saved': False, 'confirmation_required': True}
  after the full readback + "Yes, that's correct." -> {'saved': True, 'intake_id': '<12 hex>', …}
  same save again -> {'saved': True, 'already_saved': True, 'guidance': 'This exact intake was already saved. Do not save it twice.'}
  open(existing, 'x') -> FileExistsError
  ```
  Tests: `test_intake_relationship_start_time.py:34` (`test_my_mom_does_not_prove_daughter`),
  `test_callback_confirmation.py:108` (`test_unrelated_yes_does_not_confirm_old_phone`), `test_spoken_phone_readback.py:61`
  (`test_three_digit_readback_not_enough`) — 11 + 6 tests on the gate. Calendar: state machine 10-05 (Nadir,
  `795b4b9`), gate and `"x"` 10-16 (Marco's port, `15fabb6`; written earlier on a branch, INFERRED).
- TAG: READ IN CODE; MEASURED; speculative-text consequence INFERRED. Course versions: L7 13:51 "rails, not
  suggestions"; L6 26:17 "only a human says yes".
- **Ponder P4** (8 s): "The model passes `relationship: daughter`. Why is it dropped?" — "The caller never said it.
  'My mom' says whose care it is, not who's calling. The model's arguments are not evidence."

**S12 · Two paths, one retrieve (~200 words, ≈ 90 s) — `s12_two_paths.py` · `TwoPaths`.**
- SHOW: V-E4f. Right side, the typed request literally (`POST /api/ask`, `Origin: http://localhost:8765`, body
  `{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}`) → bridge (origin bouncer first, then
  a 2–1000 / 1–10 form) → `{"query": …, "top_k": 5}` to retrieve (no `program`, no facts, no `search_mode`) → the
  answer trimmed to `title, program, source_url, effective_date, heading_path, text, score, rerank_score, preferred`,
  plus `rerank_status` and a bridge-measured `latency_ms` → cards under "These are passages from the knowledge base,
  not an answer." Left side, the spoken path in miniature. Middle: the same retrieve, **two coin slots on both sides**
  (the typed question names MLTSS too). Two card stacks below: typed `curated · Guidance · County Offices · JACC
  brochure · PACE` vs spoken `curated MLTSS · curated JACC · County Offices · Guidance · JACC brochure`.
- SAY (intent): Marco's M4 typed box (11-23) asks the same retrieve with the same HTTP client but builds a different
  product: no model, so no answer — passages to read yourself; no re-sort; a smaller passage shape; errors mapped to
  the page's own sentences — retrieve's 401 becomes the bridge's 502, a timeout its 504; and the same two Bedrock
  calls when the question names a program. Same library, two front desks.
- TOY: `src/web/server.py:102-110`, `:132-156` (`forward_to_retrieve`, comment "Reusing it keeps the typed path and
  the voice path on one client"), `:167-184`; `src/web/static/app.js:284-292`; scratch: `200 keys: ['query',
  'passages', 'rerank_status', 'latency_ms']`, `body sent to retrieve: {"query": …, "top_k": 5}`, `Bedrock calls for
  this typed question: 2`, `foreign origin: 403 {'error': 'forbidden_origin', …}`;
  `tests/integration/test_bridge_to_retrieve.py:108-137`. Calendar: `/api/ask` 11-23 (Marco, `02e0efc`).
- TAG: READ IN CODE; MEASURED.
- Quick check q9: "Why do the two card stacks differ for the same question?" — "Different query (facts glued on vs
  not), different curated groups ('county'), and only the spoken path re-sorts by date."

**S13 · One question, 19 stages (~410 words, ≈ 184 s + 8 s ponder) — `s13_journey.py` · `JourneyStrip`.**
- SHOW: V-Q builds cell by cell (the table below), the YELLOW token walking it; badges appear as each cell lights.
  The GOLD Nova stopwatch bar runs under 3–19; the coin slot clicks on 13 only (cell 12: GREY "negligible, once").
  Then the title question closes on a three-column **scorecard**: *Nova decides* — look up or not, the arguments,
  the wording; *Bedrock decides* — which chunks are near; *our code decides* — everything else (stages 11, 14, 15,
  the intake gate). Footnote: "`just smoke --expect-tool` exists because a lookup is not guaranteed". Last beat: the
  mock switch flips and the AWS cells (3, 6–8, 13, 17–18) turn dashed and are stamped FAKE. Arithmetic card (TEAM NOTES rates, INFERRED
  arithmetic): an open line ≈ 1,500 input speech tokens a minute ≈ $0.0045; a minute of Nova speaking ≈ $0.018; a
  2-minute call with 30 s of answer ≈ 1–2 cents; each lookup's two Bedrock searches "a fraction of a cent". Final frame:
  the whole strip, the "Test yourself" card beside it.

  | # | Stage | Runs where | Code | Cost |
  | --- | --- | --- | --- | --- |
  | 1 | Press Start: page checks `/api/status`, gets the mic, loads the worklet | browser + `web` | `app.js:185-195` | free |
  | 2 | `/ws/voice` opens; `Origin` checked | browser → `web` | `server.py:216-223` | free |
  | 3 | Session built; Nova stream opened: `sessionStart`, `promptStart` (4 tools), system prompt, audio block | `web` → AWS | `nova_sonic/session.py:79-107` | stopwatch starts |
  | 4 | `ready` (16 kHz in, 24 kHz out) | `web` → browser | `server.py:240-246` | free |
  | 5 | You speak: 1,024-byte frames, ~31 a second | browser → `web` | `mic-worklet.js`; `app.js:127-130` | free |
  | 6 | Each frame → a base64 `audioInput` event | `web` → AWS | `session.py:103-107` | stopwatch (input, silence too) |
  | 7 | Nova hears you stop; your transcript reaches the page within 0.12 s | AWS → `web` → browser | `session.py:137-138`; `server.py:266-269` | in Nova's bill |
  | 8 | Nova sends `toolUse lookup_program_info` | AWS → `web` | `session.py:140-141` | in Nova's bill |
  | 9 | Record + task + helper thread; page: "Checking program information…" | `web` | `voice_session.py:121-130`; `tools.py:139` | free |
  | 10 | Question built; `POST /retrieve` to `retrieve:8080` | `web` → `retrieve` | `retrieval.py:39-98` | free |
  | 11 | Key, then the form (401 / 422 before any cost) | `retrieve` | `auth.py:27-33`; `models.py:16-25` | free |
  | 12 | Find the KB (first lookup: STS + one S3 read, then cached); build the filter | `retrieve` → AWS (once) | `config.py:27-46`; `retriever.py:185-199` | negligible, once (GREY) |
  | 13 | Two Bedrock searches in parallel (10 + curated): Titan embeds the question, S3 Vectors finds neighbours | `retrieve` → AWS | `retriever.py:403-412, 433-440, 510-511` | coin slot × 2 (pays for: embedding the question + one vector query, each; INFERRED, E10) |
  | 14 | Our rules: drop table rows, withhold old figures, (rerank off), pin, cut to 5 → JSON | `retrieve` | `retriever.py:532-562` | free |
  | 15 | Voice shaping: dedupe, ≤ 6, speakable, newest first, reviewed first, guidance | `web` | `retrieval.py:110-177` | free |
  | 16 | Output recorded → next poll → source cards | `web` → browser | `voice_session.py:277`; `server.py:270-281`; `app.js:106-108` | free |
  | 17 | Three events back to Nova | `web` → AWS | `session.py:158-162`; `events.py:55-78` | in Nova's bill (text, small) |
  | 18 | Nova speaks: 24 kHz `audioOutput` → queue → binary frames → speaker | AWS → `web` → browser | `session.py:148-151`; `server.py:248-259`; `app.js:133-146` | stopwatch (output) |
  | 19 | End: `stop` → `close()` waits ≤ 4 s for tools → `contentEnd` / `promptEnd` / `sessionEnd` | browser → `web` → AWS | `voice_session.py:288-309`; `session.py:164-174` | stopwatch stops |

- SAY (intent): the whole journey in one breath per stage; three conversations (the held WebSocket, the thick Nova
  line, one short HTTP letter) and four places (browser, `web`, `retrieve`, AWS); the money lives only where an arrow
  crosses the ORANGE boundary: one stopwatch for the Nova line that runs for the whole call, silence included, and
  coin slots on the searches; everything on the laptop is free; the stage most people picture as "the AI" (13) is
  one of nineteen, and the stages that decide what is *true* (11, 14, 15) are ours; the title question answered on
  the scorecard: Nova decides whether to look up, with which arguments, and the wording; Bedrock decides which chunks
  are near; our code decides everything else — and that is why the smoke test checks that a lookup happened at all.
  Close: Milestone 2 built this path, Milestone 3 put a key and a reranker on stops 11 and 14, Milestone 4 made the
  whole strip runnable without AWS — the browser, `web` and `retrieve` stages run for real, and the AWS cells (3, 6–8,
  13, 17–18) are played by fakes, drawn dashed FAKE on the strip — and testable by a robot (E11).
- TOY: the table; TEAM NOTES `TEAM_SETUP.md:659` ("25 tokens per second … $3 per million … $12 per million … input
  is billed for the whole session, silence included"), `:663` ("One 5-minute test session $0.06 to $0.08");
  `src/retrieve/API.md:57` ("a fraction of a cent"); `evaluation/RETRIEVAL_EVAL.md:209` (Titan query embeddings "well
  under $0.01" for ~950 questions × 1–2 calls).
- TAG: READ IN CODE; TEAM NOTES (rates, written for Nova 2 Sonic; the 2.5 price is not in the repo); arithmetic
  INFERRED.
- **Ponder P5** (8 s): "Which of the 19 stages cost money?" — "Only the arrows that cross into AWS: the Nova stream
  (one stopwatch for the whole call) and the two Bedrock searches (coin slots: embedding the question plus a vector
  query). Finding the KB on the first lookup is a negligible one-off. Everything on the laptop is free."
- Recap card ("Test yourself", 8 questions, below).

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 SourcesFirst | 250 | S07 AnswerJSON | 250 |
| S02 ClaimTickets | 430 | S08 SpeakableSorter | 420 |
| S03 BuildingTheQuestion | 300 | S09 LetterInEnvelope | 175 |
| S04 TheRequest | 400 | S10 AllRoadsToUnverified | 320 |
| S05 NineStops | 660 | S11 IntakeFunnel | 470 |
| S06 OurRules | 375 | S12 TwoPaths | 200 |
| | | S13 JourneyStrip | 410 |
| **Part 1** | **2,415** | **Part 2** | **2,245** |

Total ≈ **4,660 words** ≈ 26.8 narration minutes at 174 wpm → ≈ 35 minutes final (diagrams, captures, five 8-second
ponder timers). Part 1 ≈ 18.0 min, Part 2 ≈ 16.8 min. If the script runs long, trim in this order: S07's mock
side-by-side (one sentence), S03's "mom mouth" beat (move to S11), S12's card-stack comparison (exercise 6), S10's
six roads (show all, narrate three), S08's contrast card (one sentence). **Never trim** S02's claim tickets, S05's two parallel calls, S08's newest-first
surprise, S11's phone gate, S13's strip or the S02/S13 "who decides" pair (menu card, scorecard): they are the
episode.

## Pause-and-ponder moments

Five timed ponders (8 s, YELLOW timer, quiz style; the AC215 density Conny confirmed, 3–5 per ~30 min), three of
them **predictions asked before the reveal** (P1, P2, P3), plus ten untimed quick checks (question on screen ~3 s, answered in the next sentence), so a question arrives about every 2
minutes (`AGENTS.md` gate 3), the same pattern as E1 and E3.

| # | scene (≈ final time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| **P1** | S02 start (≈ 2:10) | timed, prediction | "Nova wants a fact. Who opens the network connection:\nNova, AWS, or our `web` container?" | Our `web` container. Nova only asks for a tool by name. |
| q1 | S02 (≈ 5:00) | quick | "While the lookup runs, does your audio still reach Nova?" | Yes: the tool has its own task. |
| q2 | S03 (≈ 7:20) | quick | "Why is age glued into the text, not sent as a filter?" | No 'age' label exists; filters match exact labels only. |
| q3 | S04 (≈ 10:10) | quick | "Inside `web`, what does `localhost:8080` reach?" | `web` itself (E1). |
| **P2** | S05 stop ④ (≈ 12:30) | timed, prediction | "This lookup names MLTSS.\nHow many Bedrock searches will it make?" | Two — the curated search runs in parallel. An integration test made the hidden cost a number. |
| q4 | S05 (≈ 14:50) | quick | "Which of retrieve's five endpoints call AWS?" | `/retrieve` and `/corpus` (plus one STS call the first time). |
| q5 | S06 (≈ 17:00) | quick | "The only published figure is from 2025. Withheld?" | No: only an older figure next to a newer one for the same program. |
| **P3** | end of S06, the seam (≈ 18:00) | timed, prediction | "Five cards in retrieve's order.\nPredict the order Nova hears:\nsame, reversed, or something else?" | Answered in S08: something else — newest date first, the reviewed summary in front. |
| q6 | S07 (≈ 20:00) | quick | "Why is `rerank_score` null on the first passage?" | It's the pinned summary, added after the rerank. |
| q6b | end of S08 (≈ 23:00) | quick, reasoning | "If the reranker were on, would the County Offices card still jump ahead? Why?" | No: with `rerank_status: used` the voice side keeps the reranker's order. |
| q7 | S09 (≈ 24:30) | quick | "Why is the result a string, not an object?" | Nova's `content` field is text: JSON inside JSON. |
| q8 | S10 (≈ 27:00) | quick | "200 with zero passages: can Nova answer from memory?" | No — same could-not-verify guidance. |
| **P4** | S11 (≈ 30:30) | timed | "The model passes `relationship: daughter`.\nWhy is it dropped?" | The caller never said it. The model's arguments are not evidence. |
| q9 | S12 (≈ 32:00) | quick | "Same question, two card stacks. Why different?" | Different query and groups; only the spoken path re-sorts. |
| **P5** | S13 (≈ 34:30) | timed | "Which of the 19 stages cost money?" | Only arrows that cross into AWS: the Nova line (a stopwatch) and the two searches (coin slots); finding the KB once is negligible. |

## Recap: "Test yourself" (S13; answers in `exercises.md`)

1. Nova "calls" `lookup_program_info`. Who opens the HTTP connection, from which container, to which address?
2. Two tools run at once and the second finishes first. What keeps their answers apart — in the replies to Nova, and
   in our own call records (the page, the smoke report)? What went wrong in the records before 10-08?
3. Write the body the voice agent sends for "income limit for MLTSS", age 74, Monmouth County. What changes if Nova
   passes `county: "New Jersey"`?
4. Name retrieve's nine stops in order. Which two can refuse before anything costs money?
5. Why does one MLTSS lookup make two Bedrock calls, and why does the log line say `searches=1`?
6. What does `superseded` contain, and is anything deleted from the index?
7. With `just up`, in what order does Nova read the passages? Which field would you blur in any capture?
8. List four conditions the phone gate needs before a file appears in `./data/intakes/`. Which intake fields are
   checked against the transcript, and which does the code only *suggest* to Nova?
9. Who decides whether Nova looks anything up at all, and what in our tooling checks that it did?

## Exercises (for `exercises.md`; on her laptop, exact commands)

All free unless marked. Run from the repo root of a clone of `milestone4`. The three helper scripts live next to this
brief in `checks/`; copy them somewhere outside the repo or run them by path. Stop containers with `just down`.

1. **Build the question and the filter (free, offline, no Docker).**
   ```bash
   uv run --directory src/voice python -c "
   from careonex_voice.knowledge.retrieval import build_lookup_query as b
   print(b('What is the income limit for MLTSS in New Jersey?', '74', None, 'Monmouth'))
   print(b('What is the income limit for MLTSS in New Jersey?', None, None, 'New Jersey'))"
   uv run --directory src/retrieve python -c "
   import json; from careonex_retrieve.retriever import build_filter, curated_section_groups as g
   print(json.dumps(build_filter('MLTSS'), indent=1)); print(build_filter('private pay'))
   print(g('MLTSS', 'What is the income limit for MLTSS in New Jersey? (person aged 74; Monmouth County)'))"
   ```
   Question: why does "private pay" give `None` and not the VA labels (hint: `retriever.py:170-171`)? Which word in
   the second query asks for the JACC section?
2. **Retrieve in mock mode by hand (free).**
   ```bash
   just demo
   curl -s localhost:8080/ | jq '.endpoints'
   curl -s localhost:8080/retrieve -H 'content-type: application/json' \
        -d '{"query": "What is the income limit for MLTSS in New Jersey?", "program": "MLTSS", "top_k": 5}' \
     | jq '{knowledge_base_id, filter, queries_used, rerank_status, latency_ms, titles: [.passages[].heading_path[-50:]]}'
   curl -s -w ' %{http_code}\n' localhost:8080/retrieve -H 'content-type: application/json' -d '{"query": "x"}'
   ```
   Expect `"mock"`, `null`, `[]`, `not_requested`, five curated sections, then a 422 with `string_too_short`. Which of
   the nine stops did mock mode skip? (This is capture L3.)
3. **Count the hidden search (free, offline).** `just test-integration` (expect 10 passed), then read
   `tests/integration/test_bridge_to_retrieve.py:88-91`. Then run this brief's full trace:
   ```bash
   uv run --directory tests/integration python /path/to/checks/lookup_trace.py
   ```
   Find the two Bedrock calls, their filters and start times, the wall time in section 5, `latency_ms`, and the log
   line. Why is the wall time ~330 ms and not ~600? Then read `retriever.py:438, 530, 555-557`: if the curated search
   took 2 s, what would `latency_ms` say, and what would the wall time say? Why does the log say `searches=1`?
4. **Re-order like the voice side (free, offline).**
   ```bash
   uv run --directory tests/integration python /path/to/checks/policies.py
   ```
   Predict the three `delivery_order` lines before you run it. Then change one effective date in the script and
   predict again.
5. **Break it six ways (free).** In `lookup_trace.py` section 7, add a seventh failure: set the server's
   `CAREONEX_API_KEY` *and* the client's `CAREONEX_RETRIEVE_API_KEY` to different values. Which string does the tool
   return, and how many Bedrock calls happen?
6. **Two paths, one retrieve (free).** With `just demo` running:
   ```bash
   curl -s localhost:8765/api/ask -H 'Origin: http://localhost:8765' -H 'content-type: application/json' \
        -d '{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}' | jq '{rerank_status, latency_ms, cards: [.passages[].title]}'
   curl -s -w ' %{http_code}\n' localhost:8765/api/ask -H 'Origin: https://evil.example' \
        -H 'content-type: application/json' -d '{"query": "hello there"}'
   ```
   Then press Start in the page and compare the call's source cards (DevTools → Network → WS → the `tool` message,
   `result.passages[].document`) with the typed ones. Which fields differ in name?
7. **The callback gate (free, offline, synthetic).** (Also note which details the script's "kept by the session"
   line shows without any transcript match: `county` and `kind_of_help` are stored as the model gave them.)
   ```bash
   uv run --directory tests/integration python /path/to/checks/intake_gate.py
   ```
   Then edit the script: make the caller answer "Yeah, but the last digit is 8." Predict, run, explain using
   `confirmation.py:19`.
8. **(Costs fractions of a cent to a few cents; needs `aws sso login --profile careonex-team`.)** One real lookup and
   one real smoke call:
   ```bash
   just up
   curl -s localhost:8080/retrieve -H 'content-type: application/json' \
        -d '{"query": "What is the income limit for MLTSS in New Jersey?", "program": "MLTSS", "top_k": 5}' \
     | jq 'del(.knowledge_base_id) | {latency_ms, rerank_status, superseded, cards: [.passages[] | {title, effective_date, preferred}]}'
   docker compose logs retrieve | grep 'retrieve ' | tail -1
   just smoke --expect-tool lookup_program_info
   jq '.expect_tool, (.tool_calls[] | {name, input, result_sent, seconds: (.result_sent_at - .requested_at)})' data/voice-smoke.json
   just down
   ```
   Always `del(.knowledge_base_id)` before saving or sharing. What county did Nova pass for "My mother lives in New
   Jersey…"? Did the guidance say it was ignored? Did Nova call the tool at all (`.expect_tool`)? And `result_sent`:
   the smoke report has it, but the page usually sees `false`, because the bridge reports the call once, at
   `finished`, before the send completes (`design.md:638`) — why is that harmless?

## Needs a live capture (Conny runs these; local, free unless marked)

Raw output goes to `references-private/` (git-ignored); only redacted copies are committed, tagged CAPTURED LIVE with
the date. Every capture is optional: without it the scene uses the MEASURED scratch output or an `illustration` panel.

| Task | Scene | What to run | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **L3** (season list) | S05, S07 | exercise 2 | the mock JSON (`"mock"`, `queries_used: []`), the 422 body, `/` endpoints | none expected |
| **L3b** (new) | S12 | exercise 6, plus DevTools → WS → the `tool` `finished` message of one mock call | typed vs spoken card titles; the `tool` message's `result` keys | crop other tabs/extensions from any redraw reference |
| **A8** (season list, **fractions of a cent**) | S05, S07 | exercise 8, first three commands | the trimmed JSON (real `latency_ms`, `superseded`, card order, `rerank_status: "not_requested"`); the one `retrieve …ms … searches=1` log line | **`knowledge_base_id`** (already deleted by `jq`); in the log line nothing secret is expected, but **never** paste a retrieve *error* log: AWS exceptions include ARNs with the account id → replace any 12-digit number with `<TEAM_ACCOUNT_ID>`; bucket names → `ac215-program-kb-<TEAM_ACCOUNT_ID>` |
| **A8b** (new, **fractions of a cent**; replaces "two calls visible in the logs") | S05 | with `just up` running: `docker compose exec -T retrieve python - <<'EOF'` / `from careonex_retrieve import app, config` / `from careonex_retrieve.retriever import retrieve, build_filter` / `rt = app.runtime(); calls = []; orig = rt.retrieve` / `def counting(**kw): calls.append(kw["retrievalConfiguration"]["vectorSearchConfiguration"].get("filter")); return orig(**kw)` / `rt.retrieve = counting` / `r = retrieve(rt, config.knowledge_base_id(), "What is the income limit for MLTSS in New Jersey?", 5, build_filter("MLTSS"), program_hint="MLTSS")` / `print(len(calls), "Bedrock Retrieve calls"); print(calls); print(r.latency_ms, [(p.title, p.preferred) for p in r.passages])` / `EOF` | "2 Bedrock Retrieve calls", the two filters, real `latency_ms`, the five titles | print nothing else; never print `r.knowledge_base_id` or the config file |
| **A9** (season list, **a few cents**) | S01, S03, S09 | exercise 8, last two commands; optionally one real browser call (`just up`, ask the MLTSS question with a synthetic persona) with DevTools → WS open | `.expect_tool`; the tool's `input` (what Nova really passed); `result_sent`; seconds from request to result; DevTools timestamps of `tool finished` vs the first binary frame (settles S01's ordering) | nothing personal should appear with synthetic content; `chunk_id` and `source_url` are public document paths (fine); check for any 12-digit number anyway |
| **A9c** (new, optional, **a few cents**) | S11 | one real `just up` call that completes a synthetic intake (fictional 555-01xx number), then `ls data/intakes/` and `jq 'keys' data/intakes/*.json` | that the file lands on the host under `./data/intakes/`; its keys; the page's saved line | the file itself is synthetic, but **delete it** afterwards; never commit anything from `data/intakes/` (git-ignored as "caller PII") |

**Never run for this episode:** `just ui-cloud`, `just smoke-cloud`, `aws secretsmanager get-secret-value`, any
`describe`/`list` of production `careonex-*` resources, or anything that prints the KB id
(`aws bedrock-agent list-knowledge-bases` belongs to E5/E6 and is masked there).

## Glossary of new terms (one intuitive sentence each)

- **Tool call (`toolUse`)**: the model asking our code to run a named function with JSON arguments, like a receptionist
  asking a colleague to check a file.
- **`toolUseId`**: the claim-ticket number that pairs each answer with the request it answers.
- **Tool result**: our answer to a tool call, sent back on the same stream as a TOOL block.
- **asyncio task**: a separate job inside one Python program that runs while others continue; one cook, several pots.
- **Thread executor**: a helper thread for slow blocking work (an HTTP call, a file write) so the one cook (the event
  loop) never stops stirring the other pots; on screen just "helper".
- **STS**: AWS's "who am I?" desk; retrieve asks it once for the account number so it can name the team bucket (E5).
- **ARN**: AWS's full address for a resource; it contains the 12-digit account number, which is why AWS error text
  never leaves the server log (and the log is masked before sharing).
- **Blocking call**: code that sits and waits (for a network reply, a disk) and lets nothing else in its thread run.
- **`urllib`**: Python's built-in HTTP client; the voice agent's whole "networking library".
- **Timeout**: the longest we wait for an answer (12 s here) before giving up and saying so.
- **Query augmentation (facts glued on)**: adding the caller's age and county to the question text so the search can
  use them.
- **Endpoint**: one counter behind a web service's door (port), a method plus a path such as `POST /retrieve`.
- **FastAPI dependency**: a check FastAPI runs before your endpoint function, like a bouncer at the door.
- **Pydantic model / 422**: a typed form the request must fit; if it doesn't, FastAPI answers 422 before our code runs.
- **Metadata filter**: "only search shelves with this exact label"; S3 Vectors supports exact matches only.
- **Alias table (`PROGRAM_LABELS`)**: a phrase book from what callers say ("MLTSS", "veteran") to the catalog's exact
  labels.
- **Candidate pool**: the bigger shortlist (10) we ask for so our rules can remove some and still leave five.
- **Curated summary / curated pin**: the team's own written and reviewed summary of the 2026 program limits
  (`source_id` `careonex_curated`, added 10-04, reviewed 10-19); it is searched separately and always placed first,
  like the teacher's answer sheet on top of the pile.
- **`prefer_latest` / `superseded`**: hide a program's older-year figure when a newer one exists, and list what was
  hidden so nothing disappears silently.
- **`table_verified`**: a label the pipeline puts on table rows it could check; unverified rows of one table are never
  delivered.
- **Rerank**: a second, smarter reader that re-orders the shortlist; ours is off on the laptop.
- **`knowledge_base_id`**: the name of our AWS library, returned in every answer, always blurred.
- **Latency field**: a measured duration carried in the answer (`latency_ms` for the main search only,
  `rerank_latency_ms` for the rerank); neither is the whole request's wall time.
- **Speakable passage**: a passage with the Markdown removed and tables turned into sentences, so the voice reads words
  not symbols.
- **Delivery order**: the order the voice side hands passages to the model (newest first when not reranked; the
  reviewed summary first always).
- **Guidance**: per-answer instructions attached to a tool result, a sticky note clipped to the evidence.
- **JSON inside JSON**: a JSON document written as a text string inside another JSON document; a letter inside an
  envelope.
- **Fail-closed**: when unsure, refuse (don't save) rather than guess.
- **Evidence check**: code that accepts a detail only if the caller's own words in the transcript contain it; ours
  covers three fields (relationship, start time, name).
- **Suggested vs enforced**: `intake_next_question` *suggests* the next question (Nova may ignore it); the save gate
  *enforces* (nothing saved until it passes).
- **Readback**: the assistant saying the whole phone number back so the caller can confirm it.
- **Idempotent**: doing it twice has the same effect as once — a repeated save doesn't make a second file.
- **Mode `"x"`**: Python's "create, and fail if the file already exists" — a file that can never be overwritten.
- **Speculative text**: Nova's transcript of what it is *about to* say; ours is recorded from that stage.
- **Typed path (`/api/ask`)**: the page's text box; it returns passages to read, not an answer.
- **Coin slot / stopwatch**: the season's two cost meters — pay per call, pay per second while open.

## Misconceptions to address

- **"Nova calls our retrieve service."** Nova sends an event on the stream; our process makes the HTTP call (S02).
- **"The tool call pauses the conversation."** It runs in its own task; audio keeps flowing (S02).
- **"Retrieve is the RAG model."** No language model runs in retrieve's default path; it finds, filters and orders
  passages. Nova reads them (S05).
- **"One lookup = one Bedrock search."** Often two: the curated search runs in parallel (S05). `API.md` and a code
  comment say one.
- **"The log shows every Bedrock call."** The INFO line counts query variants (`searches=1`), not calls (S05).
- **"`top_k: 5` means Bedrock returns 5."** We ask for 10 and keep 5 after our rules (S05–S06).
- **"Older figures are deleted."** They are withheld from this answer and listed in `superseded`; the index keeps them.
- **"The reranker runs in `just up`."** It is off locally; on only in the M3 deployment and `just serve-cross-encoder`
  (`design.md` §6.1 says otherwise; errata).
- **"Nova hears the passages in Bedrock's order."** With rerank off, newest date first, the reviewed summary in front.
- **"`latency_ms` is how long the lookup took."** It times the main search only; the parallel curated search is
  collected after its timer stops.
- **"Caroline's fix made Nova get the right answers."** Nova always got the right `toolUseId`; the fix was in our own
  call record, which the page and the smoke report read (S02).
- **"The model can't hallucinate because we use RAG."** RAG supplies evidence; the guidance and the six common
  "could not verify" roads are what stop answers from memory when evidence is missing (S10) — and only if Nova looked
  something up in the first place, which the prompt asks for and no code enforces (S02, S13).
- **"Code guarantees Nova never answers from memory."** Whether a lookup happens is Nova's choice, steered by the
  prompt; `just smoke --expect-tool` checks it after the fact (S02, S13).
- **"AWS error text is hidden everywhere."** It is hidden from the caller and the page; the server log has it in full
  (mask logs before sharing).
- **"The model fills in the intake form."** It proposes; code checks three fields (relationship, start time, name)
  against the transcript, holds the phone number until a readback and an explicit yes, and refuses to save while a
  field is missing; the other fields are taken as given (S11).
- **"Nova asks the intake questions in a fixed order."** The order is a suggestion returned by a tool; what is enforced
  is the save gate (S11).
- **"A saved intake notifies staff / goes to AWS."** It is a local JSON file under `./data/intakes/`; nothing is sent.
- **"Typing a question gets the same answer as asking it."** The typed path gets passages, not an answer, in
  retrieve's order, from a slightly different query (S12).
- **"Every step of the call costs money."** Only the hops that cross into AWS (S13).

## SOURCES (every on-screen fact)

`b75a300` = CareOneX `milestone4`. "scratch" = the 2026-11-30 offline run described in the preamble (scripts in
`checks/`). `voice/…` = `src/voice/careonex_voice/…`; `retrieve/…` = `src/retrieve/careonex_retrieve/…`.

| # | On-screen fact | Source | Tag |
| --- | --- | --- | --- |
| 1 | Output recorded before the result is sent (since 10-04, Nadir, `c7aa75f`; record keyed by `toolUseId` since 10-08, `fbdeb53`) | `voice/voice_session.py:277-279`; `git show c7aa75f`, `git show fbdeb53` | READ IN CODE |
| 2 | Bridge marks `finished` when `output` exists; polls every 0.12 s | `src/web/server.py:270-281, 293` | READ IN CODE |
| 3 | "sources often appear on the page before the caller hears anything" | `docs/milestone4/design.md:491-492` | TEAM NOTES |
| 4 | In mock mode the beep arrived ~65 ms before `finished` | E3 brief, scratch run 2026-11-30 | MEASURED (E3) |
| 5 | Real-call ordering cards-first | reasoning from 1–2; capture A9 | INFERRED |
| 6 | `toolUse` → `_start_tool` | `voice/providers/nova_sonic/session.py:140-141` | READ IN CODE |
| 7 | Record fields; `asyncio.create_task`; found by `toolUseId`, "never the last one" | `voice/voice_session.py:68-73, 121-130` | READ IN CODE |
| 8 | Lookup and save run in a thread executor | `voice/tools.py:139, 143` | READ IN CODE |
| 9 | Overlapping tools test; Caroline, 2026-10-08; the bug was in the record (`tool_calls[-1]`), never in the `toolUseId` sent to Nova | `src/voice/tests/test_tool_results.py:22-50`; `git log -S _tool_calls_by_id` → `fbdeb53`; `git show c7aa75f` (`_run_tool`) | READ IN CODE |
| 10 | Page label "Checking program information…" | `src/web/static/app.js:63` | READ IN CODE |
| 11 | The four tool arguments; `program` "NEVER guess"; county "never the state name … never a town" | `voice/tools.py:20-53` (`:43-44`) | READ IN CODE |
| 12 | `build_lookup_query` and its output | `voice/knowledge/retrieval.py:39-54`; scratch | READ IN CODE; MEASURED |
| 13 | `normalize_county("New Jersey")` → None; ignored-county guidance sentence | `voice/counties.py:21-28`; `retrieval.py:176`; scratch | READ IN CODE; MEASURED |
| 14 | "mom mouth" → "Did you mean Monmouth County?" | `voice/counties.py:33-53`; `intake/questions.py:118-123`; scratch | READ IN CODE; MEASURED |
| 15 | Fixture question says "My mother lives in New Jersey…" | `voice/smoke.py:3-4` | READ IN CODE |
| 16 | `build_lookup_query` born 11-06, shared with evaluation | `git log -S 'def build_lookup_query'` → `176c0fe`; docstring `retrieval.py:42-44` | READ IN CODE |
| 17 | The literal request (line, headers, 155-byte body) | scratch (`lookup_trace.py` §1) | MEASURED |
| 18 | `_post_json`: content-type, optional `x-api-key`, `urllib` | `voice/knowledge/retrieval.py:30-36` | READ IN CODE |
| 19 | Payload fields; baseline default; program only if given | `retrieval.py:77-91` | READ IN CODE |
| 20 | "a single call already takes ~1.2 s against the 1 s turn target" | `retrieval.py:78-81` | TEAM NOTES (code comment) |
| 21 | URL `http://retrieve:8080`; timeout 12 s | `docker-compose.yml:145-146`; `voice/config.py:9-10` | READ IN CODE |
| 22 | Key header in the voice client added 11-11 (Helen) | `git log` `c2268a0` | READ IN CODE |
| 23 | `/retrieve` endpoint, key dependency, mock branch, KB 503, 502 mapping | `retrieve/app.py:137-158` | READ IN CODE |
| 24 | Five endpoints, which need the key, which call AWS; `/corpus` → `config.bucket_name()` → STS once when `CAREONEX_KB_BUCKET` is unset (as in `just up`); `/rerank` 503 when reranking is off | `retrieve/app.py:78-158` (`:108`, `:116-117`); `retrieve/config.py:27-33`; `docker-compose.yml:17` | READ IN CODE |
| 25 | Key check, constant-time compare, off when unset | `retrieve/api/auth.py:21-33` | READ IN CODE |
| 26 | Request limits (query 2–1000, top_k 1–20, four modes) | `retrieve/api/models.py:16-25` | READ IN CODE |
| 27 | 422 body (`string_too_short`) and 401 body with 0 Bedrock calls | scratch §7; `tests/integration/test_voice_to_retrieve.py:33-40` | MEASURED; READ IN CODE |
| 28 | KB found from `CAREONEX_KB_ID` or `config/knowledge-base.json` (STS + S3, cached) | `retrieve/config.py:27-46` | READ IN CODE |
| 29 | `config/knowledge-base.json` written by kb-sync | `app-retrieve-pipeline` §7 (kb-sync); `src/kb-sync/README.md` | TEAM NOTES |
| 30 | Alias table; MLTSS → two labels | `retrieve/retriever.py:143-161` | READ IN CODE |
| 31 | `build_filter("MLTSS")` JSON | scratch §0 | MEASURED |
| 32 | Unknown program → no filter, word-boundary match | `retriever.py:164-176` | READ IN CODE |
| 33 | 10 candidates for top_k 5 | `retriever.py:316-317, 433` | READ IN CODE |
| 34 | Curated search, parallel, filter `source_id = careonex_curated`, ≤ 2 chunks | `retriever.py:232, 256, 287-314, 439-440` | READ IN CODE |
| 35 | Two Bedrock calls, same start time; voice-tool wall time 334 ms (not ~600); `latency_ms` 300 = main search only | scratch §2–3, §5; `retriever.py:438, 530, 555-557` | MEASURED; READ IN CODE |
| 36 | Integration test asserts two calls (Conny, 11-26) | `tests/integration/test_bridge_to_retrieve.py:88-91`; `git log` `1384460` | READ IN CODE |
| 37 | "Each `/retrieve` makes one Bedrock knowledge-base query" | `src/retrieve/API.md:57` | TEAM NOTES (stale) |
| 38 | "one Retrieve call per lookup"; "One retrieval request per tool invocation … silently doubled the number of Bedrock queries" | `src/voice/README.md:116`; `retrieval.py:78`, `:92-94` | TEAM NOTES (stale: one HTTP request, but two Bedrock queries) |
| 39 | design doc steps 20–21 describe the second search correctly | `docs/milestone4/design.md:479` | TEAM NOTES |
| 40 | Log line says `searches=1` | `retriever.py:636-638`; scratch §4 | READ IN CODE; MEASURED |
| 41 | "county" alias → JACC/Older Americans Act group; groups for the glued query | `retriever.py:248, 259-277`; scratch §0 | READ IN CODE; MEASURED |
| 42 | Unverified side-by-side rows dropped (rule born 11-06) | `retriever.py:328-330, 532-533`; `git log` `33ce79e` | READ IN CODE |
| 43 | `prefer_latest`, `figure_year`, figure-bearing passages only | `retriever.py:105-138, 535-536` | READ IN CODE |
| 44 | JACC toy: 2025 superseded, 2026 and the no-figure line kept | `checks/policies.py` | MEASURED |
| 45 | Rerank modes; default none; mock forces none | `retrieve/rerank.py:25-29`; `docker-compose.mock.yml:14` | READ IN CODE |
| 46 | Curated pin first, dedupe, cut; curated failure is non-fatal | `retriever.py:333-336, 553-562` | READ IN CODE |
| 47 | Scratch final five and their dates | scratch §3 | MEASURED |
| 48 | Source-precedence rules (older year never outranks; curated file) | `docs/decisions/source-precedence.md` rules 2, 5 | TEAM NOTES |
| 49 | `RetrievalResult` fields; `knowledge_base_id` in every answer | `retriever.py:48-69` (`:51`) | READ IN CODE |
| 50 | Deployed answer: scores 0.818 / 0.796, `rerank_score` null / 3.90, `latency_ms` 412, `rerank_latency_ms` 545, superseded 2025 side-by-side row | `src/retrieve/API.md:195-243` | TEAM NOTES (2026-11-11) |
| 51 | Compatibility list | `src/retrieve/API.md:287-295` | TEAM NOTES |
| 52 | Mock answer: `"mock"`, `filter: null`, `queries_used: []`, scores 0.733…0.467 | `retrieve/mock.py:32-54`; scratch (`policies.py`) | READ IN CODE; MEASURED |
| 53 | Dedupe, blanks, `[:6]`, "no verified passages found" | `voice/knowledge/retrieval.py:110-122` | READ IN CODE |
| 54 | Shaped passage fields; "never speak the URL"; `chunk_id` never spoken | `retrieval.py:123-139` | READ IN CODE |
| 55 | Publisher dropped from titles ("was spoken as the office that decides") | `retrieval.py:189-198` | READ IN CODE |
| 56 | `speakable_passage`, 2,800-char cap, table rows → sentences | `voice/knowledge/passages.py:11, 33-82`; `src/voice/tests/test_passage_format.py:8-28` | READ IN CODE |
| 57 | Before/after outputs | `checks/policies.py` | MEASURED |
| 58 | `delivery_order`: newest first unless reranked; preferred first | `retrieval.py:57-67, 101, 145`; tests `test_retrieve_client.py:40, 45`; `tests/integration/test_voice_to_retrieve.py:43-53` | READ IN CODE |
| 59 | Retrieve's order vs voice order for the scratch five | scratch §5 | MEASURED |
| 60 | Newest-first born 10-04 (Nadir) | `git log -S 'reverse=True)'` → `d88d328` | READ IN CODE |
| 61 | Guidance text; 2,376 characters with the facts line | `retrieval.py:149-176`; scratch §5 | READ IN CODE; MEASURED |
| 62 | Three events; JSON inside JSON | `voice/providers/nova_sonic/events.py:55-78` | READ IN CODE |
| 63 | Sizes ≈ 350 / 8,121 / 136 bytes with 36-character uuid4 ids and `ensure_ascii=False` (the first run's 282 / 8,077 / 91 used short placeholders) | scratch §6, re-run 2026-12-01; `nova_sonic/session.py:52, 159`; `tools.py:148` | MEASURED; `toolUseId` length INFERRED |
| 64 | Delivered only if all three events went out | `nova_sonic/session.py:158-162`; `voice_session.py:278-286`; tests `test_tools.py:19`, `test_tool_results.py:53` | READ IN CODE |
| 65 | `result_sent` "often false" on the page | `docs/milestone4/design.md:638` | TEAM NOTES |
| 66 | Unverified guidance text | `retrieval.py:23-27` | READ IN CODE |
| 67 | The six failure strings | scratch §7 | MEASURED |
| 68 | Fixed error text "AWS error messages can contain resource ARNs" | `retrieve/api/errors.py:1-4, 14-26`; `retrieve/app.py:155-157` | READ IN CODE |
| 69 | Server log prints the full AWS exception | scratch §7 (stderr) | MEASURED |
| 70 | Page messages for unreachable / nothing found | `src/web/static/app.js:109-111` | READ IN CODE |
| 71 | Call survives a Bedrock failure; no AWS text on the page | `tests/integration/test_bridge_to_retrieve.py:96-105` | READ IN CODE |
| 72 | Parent-context 400 uses `{"detail"}` | `retrieve/app.py:147-150` | READ IN CODE |
| 73 | Intake order (six questions) | `voice/intake/questions.py:26-33` | READ IN CODE |
| 74 | Evidence checks; "my mom" ≠ daughter | `voice/intake/evidence.py:11-52, 170-183`; `voice_session.py:156-177`; test `test_intake_relationship_start_time.py:34` | READ IN CODE |
| 75 | Save branch, missing field, confirmation, dedupe | `voice_session.py:208-242`; `intake/confirmation.py:66-150` | READ IN CODE |
| 76 | Readback rules: ten contiguous digits (digits or words), "correct/right/confirm/accurate", exact affirmative, no negative | `intake/confirmation.py:18-19, 30-55, 103-130` | READ IN CODE |
| 77 | Gate run: missing field → confirmation → last-four refused → full readback saved → already saved → `FileExistsError` | `checks/intake_gate.py` | MEASURED |
| 78 | File name, fields, mode `"x"`, "no staff dispatch is connected yet" | `voice/intake/store.py:41-56` | READ IN CODE |
| 79 | Intake folder `/data/intakes` → host `./data/intakes/`; git-ignored as caller PII | `voice/config.py:16-19`; `src/web/Dockerfile:14`; `docker-compose.yml:19-24`; `.gitignore:38-39` | READ IN CODE; host location INFERRED (A9c) |
| 80 | "What I've shared" shows only four fields kept by the session (two of them, `county` and `kind_of_help`, unchecked against the transcript) | `src/web/server.py:282-289`; `voice_session.py:156-177` | READ IN CODE |
| 81 | Speculative assistant text is what is recorded | `nova_sonic/session.py:123-136` (`:127`) | READ IN CODE; consequence INFERRED |
| 82 | Gate tests: 11 + 6 | `grep -c 'def test_'` on `test_callback_confirmation.py`, `test_spoken_phone_readback.py` | MEASURED |
| 83 | Intake state machine 10-05 (Nadir); gate and `"x"` arrive with Marco's 10-16 port | `git log` `795b4b9`; `git log -S` → `15fabb6` | READ IN CODE; original authorship INFERRED |
| 84 | `/api/ask`: origin first, form, forward with the voice client, error mapping, response shape | `src/web/server.py:79-184` | READ IN CODE |
| 85 | Typed path: body to retrieve, two Bedrock calls, response keys, 403 | scratch §8 | MEASURED |
| 86 | Typed results heading "not an answer" | `src/web/static/app.js:284-292` | READ IN CODE |
| 87 | `/api/ask` born 11-23 (Marco) | `git log` `02e0efc` | READ IN CODE |
| 88 | Integration suite: 10 passed | scratch (`uv run pytest -q` in `tests/integration`) | MEASURED |
| 89 | 19-stage code references | each row's `path:line` (S13 table) | READ IN CODE |
| 90 | Nova rates 25 tokens/s, $3 / $12 per M, silence billed; 5-minute session $0.06–0.08 | `TEAM_SETUP.md:659, 663` | TEAM NOTES (Nova 2 prices) |
| 91 | "a fraction of a cent" per lookup; Titan query embeddings "well under $0.01" for ~950 × 1–2 calls | `src/retrieve/API.md:57`; `evaluation/RETRIEVAL_EVAL.md:209` | TEAM NOTES |
| 92 | Per-minute and per-call arithmetic | from 90 | INFERRED |
| 93 | `just up` = `retrieve web`, after an STS sign-in check; `just demo` = mock override | `justfile:13-17, 25-28` | READ IN CODE |
| 94 | Mock retrieve born 11-23 (Conny); fake provider 11-23 (Conny) | `git log` `cabdaab`, `eacd413` | READ IN CODE |
| 95 | Prompt: "RAG ON DEMAND: Call lookup_program_info for a complete specific factual question …"; "Make at most one tool call per distinct question" | `voice/prompt.py:79-88` | READ IN CODE |
| 96 | Code does not force a tool call | no such check on the voice path; `docs/retrieve-voice-request-path.md:144` (Chinese) | READ IN CODE; TEAM NOTES |
| 97 | The four tools on Nova's menu; the lookup tool's description | `voice/tools.py:128` (`TOOLS`), `:22-30` | READ IN CODE |
| 98 | Three intake fields checked against the transcript; the others stored as given; the next question is only returned to the model | `voice/voice_session.py:156-177` (`:169, 171, 173, 175`), `:243-258`; `intake/questions.py:10-22` | READ IN CODE |
| 99 | Voice path does not catch a connection dropped mid-answer (no tool result sent) | `retrieval.py:107`; `voice_session.py:258-279`; contrast `src/web/server.py:154` | READ IN CODE; consequence INFERRED (not run) |
| 100 | Curated summary: added 10-04, reviewed 10-19, own search 10-19; the JACC web page's $1,156 vs the curated ~$1,090 | `git log` `821ea2b`, `bd8d8ce`, `07712d6`; `retriever.py:287-293`; `src/data/catalog/curated/nj_doas_2026_program_limits.md:43` | READ IN CODE |
| 101 | Curated pin keeps ≤ 2 chunks; "7" curated results is the fake's choice | `retriever.py:256, 293-311`; `checks/lookup_trace.py:87` | READ IN CODE |
| 102 | The side-by-side row "lists the three programs far from their figures" | `retriever.py:239-240`; `:326-328` | READ IN CODE |
| 103 | Retrieve as its own service: two HTTP callers, AWS libraries and reranker inside, moved to the cloud alone in M3 | `src/web/server.py:132-156`; `voice/knowledge/retrieval.py:98`; `evaluation/intent_parent_experiment.py:33` (library import); `docker-compose.cloud.yml` (address never shown) | READ IN CODE |

## Errata to state (kindly, with the fix)

1. **`src/retrieve/API.md:57`** "Each `/retrieve` makes one Bedrock knowledge-base query" → two whenever the program
   field or the question names a program with a curated section; `design.md:479` and `RETRIEVAL_EVAL.md:209` already
   say so. Same blind spot in `src/voice/README.md:116`, the comment at `retrieval.py:78` and the comment at
   `retrieval.py:92-94` ("One retrieval request per tool invocation … Previously every age-bearing lookup silently
   doubled the number of Bedrock queries": one HTTP request is right, one Bedrock query is not) (season C3).
2. **`src/retrieve/API.md:6-7`** "Status, 2026-11-11: draft on branch `m3/api` … **Pending**" → merged into
   `milestone4`; the M3 service it describes was deleted 2026-11-26.
3. **The season plan itself** (to be fixed in `SEASON2.md`, not in this brief): (a) E4 "Live captures" and capture A8:
   "two Bedrock calls visible in `docker compose logs retrieve`" → the log line says `searches=1`; count calls with
   A8b or the integration test. (b) E4 "After E4" item 7 and the S10 row: "401, 502, 504, timeout → could not verify"
   → "retrieve's 401/502, a timeout or connection refused → could not verify; the typed path maps them to 502/504"
   (504 is the typed bridge's, `src/web/server.py:150-151`; the voice tool sees urllib errors). (c) C3: "two whenever a
   program is named" → "two whenever the program field **or the question text** names a program with a curated
   section". (d) An earlier draft of this brief's hook put the "$2,982" card second; in the voice order the page
   receives, card 1 (curated MLTSS) carries $2,982 and card 2 is curated JACC — E12's reuse of the strip must not copy
   the old order. (e) "Milestone 4 made all 19 stages runnable with no AWS" → the AWS cells are played by fakes
   (consistent with SEASON2's "Milestone 4 in plain words").
4. **`design.md` §6.1** (`:396-398`) "retrieve with the reranker on" → off in `just up`; step 28 (`:484`) also omits
   the newest-first re-sort (season C5).
5. **Error shape**: `api/errors.py` and `API.md` call `{"error","message"}` "the one JSON shape of every error"; the
   parent-context refusal answers `400 {"detail": …}` (`app.py:147-150`) and validation keeps FastAPI's 422 body.
6. **Mock mode** returns `queries_used: []` where a real answer has `[query]` (`mock.py:52-54` vs
   `retriever.py:434`); harmless (the voice log falls back to `[query]`, `retrieval.py:106`).
7. **The transcript records speculative text** (`nova_sonic/session.py:127`), which the phone-readback check reads; the
   docs describe the transcript as what was said.
8. **Season 1 E3 plan / E4 draft**: "`feedback` is the default search mode" → `baseline` since 10-16
   (`retrieval.py:82`; `docker-compose.yml:146`).
9. **`latency_ms`** is described in `API.md` and this season's digests as the search time; it times the main search
   only (`retriever.py:438, 530`), not the parallel curated search collected at `:555-557`.

## Costs and teardown

| What | When | Cost (tag) |
| --- | --- | --- |
| Scratch runs, `just demo`, exercises 1–7 | any time | free — no AWS (MEASURED: fake Bedrock, mock mode) |
| One real `/retrieve` (exercise 8, A8, A8b) | `just up` | two Bedrock searches, "a fraction of a cent" (TEAM NOTES); first lookup also one STS call and one S3 read (negligible) |
| One `just smoke` (A9) | `just up` | a few cents: a ~10–60 s Nova session (TEAM NOTES rates) |
| One real browser call (A9, A9c) | `just up` | ~$0.0045 per open minute + ~$0.018 per speaking minute (INFERRED from TEAM NOTES); end the call when done |

Teardown: `just down`; delete any synthetic file in `data/intakes/`; nothing persists in AWS from this episode.

## Things never to do on screen

Season list (privacy hazards) plus:
- Never show a real `knowledge_base_id`, a KB or data-source id, or the `config/knowledge-base.json` contents:
  always `<KB_ID>`.
- Never show a retrieve **error** log unredacted (AWS exceptions carry ARNs with the account id); never show any
  12-digit number — including the fake one in `tests/integration/fakes.py:24`, which is shaped like a real account id.
- Never show a bucket name except as `ac215-program-kb-<TEAM_ACCOUNT_ID>`.
- Never use a real phone number or a real person's name in the intake scenes: 555-01xx numbers and invented first
  names only; never show anything from a real `data/intakes/` folder.
- Never show the deployed service hostname (it is committed in `API.md`, `deploy/retrieve/README.md`,
  `docker-compose.cloud.yml`); never run or show `just ui-cloud`.
- Never present the scratch run's chosen passages as Bedrock's real ranking: the panel says "FAKE Bedrock · passages
  chosen by us · everything after is our code"; `[toy]` passages keep their tag on screen.
- Don't read hashes or full commit ids aloud; show short hashes small, in the ribbon.
- Don't show the full Chinese-character author name of Helen's commits; say "Helen".
- No console or DevTools screenshots; redraw as `illustration`. No logo.

## Notes for script and scene authors

- **Reuse:** V-A from E1 (E4 layout adds the KB column), V-C from E3 (solid TOOL block), the bridge lighthouse from E3's
  `TwoLoopsAndAPoll` (S02, S09). New and shared via the kit: **V-D `TenInFiveOut`** (E7 reuses it with the reranker
  on) and **V-Q `JourneyStrip`** (E12 reuses it). Local: `ClaimTickets`, `NineStops`, `SpeakableSorter`,
  `AllRoadsToUnverified`, `IntakeFunnel`, `TwoPaths`.
- **Spoken forms:** "MLTSS" as letters ("M-L-T-S-S"); "JACC" as "jack"; `top_k` "top K"; `toolUseId` "tool use I-D";
  `x-api-key` "the x-API-key header"; "$2,982" as "two thousand nine hundred eighty-two dollars"; 201-555-0147 as
  digits ("two oh one, five five five, oh one four seven"). Paths read as words but spelled exactly on screen.
- **Do not re-teach RAG.** One sentence for "Bedrock embeds the question and finds the nearest chunks", with a
  "season 1 E2 / AC215 L5" chip; the time goes to our code.
- **The fake panel rule:** every scratch output panel carries "scratch · fake Bedrock · 2026-11-30" in its corner;
  every mock panel "mock · `just demo`"; real panels only from captures, with their date.
- **Author framing:** "you shipped this" for Conny's commits (`cabdaab`, `eacd413`, `1384460`); name teammates by
  first name; "Claude" commits as "an agent session" (season decision 5 pending).
- **Hand-offs:** S05's reranker sign → E7 ("how the model was trained") and E9 ("where it ran"); S13's meters → E10;
  S12's `Origin` bouncer is E1's; the integration tests → E11.
- `scenes/common.py` should hold the five scratch passages' titles and dates as constants so S05, S06, S08 and S12
  stay consistent.

## Open questions

1. **Is the "county" curated group on the voice path intended?** `build_lookup_query` (11-06) appends "Monmouth
   County", which triggers the 10-19 alias `"county"` → the JACC / Older Americans Act section is pinned for an MLTSS
   question (MEASURED). Plausibly useful (JACC is the non-Medicaid alternative) or an accident. Ask Nadir; or check an
   eval run's `curated_groups`. The episode states the fact and the question, not a verdict.
2. **Real-call ordering of cards vs voice** (S01): capture A9 with DevTools timestamps. If the voice often wins, S01
   becomes "a race" rather than "cards first", and the hook is re-cut.
3. **Which arguments does Nova really pass** for the fixture question (`county: "New Jersey"`? a `program`?). A9.
4. **Does newest-first hurt answers?** With rerank off, a later-dated but less relevant page can be read before the
   figure. Is that why the guidance says "use the passage marked preferred … otherwise the latest year"? No eval in the
   repo compares the two orders on the voice path (INFERRED gap); `evaluation/` could.
5. **Speculative text and the phone gate** (S11 caveat): a barge-in during the readback — could a never-heard
   readback be credited? A deliberate live test (synthetic number) settles it.
6. **Bedrock KB pricing for Nova 2.5 and S3 Vectors queries** is not in the repo; S13 uses TEAM NOTES rates written
   for Nova 2 and says so. E10 owns the real bill (capture A14).
7. **Who first wrote the phone gate and mode `"x"`?** They arrive in `milestone4` with Marco's 10-16 port of a branch;
   the original author is not visible in this history (INFERRED). Ask the team before naming anyone on screen.
8. **A connection dropped mid-answer on the voice path.** `lookup_program_info_sync` catches `URLError`,
   `TimeoutError` and `JSONDecodeError` only (`retrieval.py:107`); `http.client.RemoteDisconnected`,
   `ConnectionResetError` from `getresponse()` or `IncompleteRead` would escape `_run_tool`, so no tool result reaches
   Nova and the page's spinner stays "running" (INFERRED from the code; the typed path catches `OSError`). A unit test
   with a server that closes mid-response would settle it; worth a teammate issue.
