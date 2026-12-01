# SOURCES · CareOneX S2 E4 · The tool call, retrieve and the way back

Every on-screen fact in this episode rests on one row below. The table is condensed from `BRIEF.md`
(§ SOURCES), which was fact-checked against CareOneX `milestone4` @ `b75a300` (2026-11-28) and the
2026-11-30 offline scratch run (`checks/lookup_trace.py`, `checks/intake_gate.py`, `checks/policies.py`:
real retrieve and voice code, fake Bedrock, no AWS). Tags shown on screen use the same words:

- **READ IN CODE**: read in the repository at `b75a300`.
- **MEASURED**: produced by the scratch run (or the E3 run where noted).
- **TEAM NOTES**: written by the team in docs/READMEs/comments (some marked stale).
- **INFERRED**: reasoning, not observed; settled only by a live capture (BRIEF § "Needs a live capture").

Privacy: the account id is drawn `<TEAM_ACCOUNT_ID>`, the Knowledge Base id `<KB_ID>`, ARNs
`arn:aws:…:<TEAM_ACCOUNT_ID>:…`, the cloud hostname is never shown. The caller "Ann" and the phone
201-555-0147 are synthetic (555-01xx is the reserved fictional range).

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

