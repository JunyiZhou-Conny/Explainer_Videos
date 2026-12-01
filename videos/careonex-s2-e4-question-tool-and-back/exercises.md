# Exercises · CareOneX S2 E4 · The tool call, retrieve and the way back

The episode ends with "Test yourself" and promises the answers plus eight more questions here. Part A is
that recap (nine questions, answers folded under each). Part B is hands-on work on a laptop, mostly free.
Every answer rests on the episode's evidence (`BRIEF.md`, `SOURCES.md`); the tag in brackets says how we know.
Code references are to the CareOneX `milestone4` branch at `b75a300` (2026-11-28).

## Part A · Test yourself (with answers)

**1. Nova "calls" `lookup_program_info`. Who opens the HTTP connection, from which container, to which address?**

<details><summary>Answer</summary>

Our code does, not Nova. Nova only sends a `toolUse` event (tool name, `toolUseId`, arguments as a JSON string)
on the stream our session opened. Inside the **`web` container**, the voice library (`careonex_voice`) records the
call, starts an asyncio task, and runs `lookup_program_info_sync` on a helper thread. That function makes one
`POST` with Python's built-in `urllib` to **`http://retrieve:8080/retrieve`**: `retrieve` is the Compose service
name, which Compose's DNS turns into the `retrieve` container (`CAREONEX_RETRIEVE_URL=http://retrieve:8080`).
`localhost:8080` would reach `web` itself, where nothing listens on 8080. [READ IN CODE; MEASURED in the scratch run]
</details>

**2. Two tools run at once and the second finishes first. What keeps their answers apart, in the replies to Nova
and in our own call records (the page, the smoke report)? What went wrong in the records before 10-08?**

<details><summary>Answer</summary>

The `toolUseId`, the "claim ticket". Each result goes back to Nova in its own `contentStart` / `toolResult` /
`contentEnd` bracket carrying that call's `toolUseId`, and that was already true from the first tool commit
(10-04). Our own record is the `tool_calls` list. Before Caroline's fix of 10-08 the output was written to
`tool_calls[-1]`, the newest record: with two overlapping calls the slow answer overwrote the fast call's record
and the slow call's record never got an output, so the page and the smoke report were wrong. Since 10-08 the
record is found by its `toolUseId`, pinned by `test_overlapping_tool_calls_keep_their_own_outputs`. [READ IN CODE]
</details>

**3. Write the body the voice agent sends for "income limit for MLTSS", age 74, Monmouth County. What changes if
Nova passes `county: "New Jersey"`?**

<details><summary>Answer</summary>

```json
{"query": "What is the income limit for MLTSS in New Jersey? (person aged 74; Monmouth County)",
 "top_k": 5, "search_mode": "baseline", "program": "MLTSS"}
```

155 bytes, `content-type: application/json`, a 12 s timeout, and an `x-api-key` header only when a key variable
is set (never in `just up`). Age and county are glued onto the text by `build_lookup_query` because there is no
age or county label to filter on; the program goes in its own field and becomes a filter in retrieve.

With `county: "New Jersey"`, `normalize_county` returns `None` (the state is not a county), so no county is glued
on, and the guidance for this answer gains one line: "New Jersey" is not a county, so no county was used; ask
which county if it matters. (Side effect: the word "County" no longer appears in the query, and that word is
what asked for the curated JACC section in the episode's example.) [MEASURED; READ IN CODE]
</details>

**4. Name retrieve's nine stops in order. Which two can refuse before anything costs money?**

<details><summary>Answer</summary>

1 key (a FastAPI dependency; wrong key → 401) · 2 validation (query 2–1,000 characters, `top_k` 1–20, one of four
search modes; else FastAPI's 422) · 3 filter (`build_filter`: "MLTSS" → two exact labels, the program and the
shared "All DoAS programs" guide; unknown name → no filter) · 4 ask Bedrock for 10 candidates, plus a parallel
curated search · 5 drop table rows that could not be verified · 6 prefer the latest (older figures to
`superseded`) · 7 rerank (off in `just up`) · 8 pin the reviewed curated sections · 9 cut to 5.

Stops 1 and 2 refuse before any AWS call. (Between 2 and 3 sits the "side door" that finds the knowledge base:
an environment variable, or a note in the team's S3 bucket found after one STS call, once; if neither works, 503.
In mock mode the request is diverted there and stops 3–9 are skipped.) [READ IN CODE]
</details>

**5. Why does one MLTSS lookup make two Bedrock calls, and why does the log line say `searches=1`?**

<details><summary>Answer</summary>

Because the program (or the question) names a program with a reviewed section in the curated summary, retrieve
runs a second, curated search in parallel with the main one (added 10-19, after similarity alone once ranked the
JACC web page's $1,156 above the reviewed "up to about $1,090"). The integration test from 11-26 asserts exactly
two Bedrock calls. The log line counts query variants (`queries_used`), not Bedrock calls, and the curated search
logs nothing unless it fails. Likewise `latency_ms` times only the main search. In the scratch run each fake
search took 300 ms and the whole tool 334 ms: parallel, so about the slower search, not the sum. [MEASURED]
</details>

**6. What does `superseded` contain, and is anything deleted from the index?**

<details><summary>Answer</summary>

Passages that state a dollar figure for a program that also has a newer-year figure in the same result: the
older one is withheld and listed in `superseded` (program, year, superseded-by year, title…), so you can see what
was hidden. Nothing is deleted from the index. Passages without a figure never compete, and a 2025 figure is kept
if it is the only one published for that program. [READ IN CODE; MEASURED with `checks/policies.py`]
</details>

**7. With `just up`, in what order does Nova read the passages? Which field would you blur in any capture?**

<details><summary>Answer</summary>

Not retrieve's order. With the reranker off, the voice side re-sorts the cards by effective date, newest first,
and then lifts the pinned, reviewed (preferred) curated cards to the front. In the episode's example the County
Offices on Aging page (August) jumps over the MLTSS guidance (April). When the reranker has run
(`rerank_status: "used"`), its order is kept and only the reviewed summary is lifted. Blur, or better delete,
`knowledge_base_id` (`jq 'del(.knowledge_base_id)'`); and mask any 12-digit number (the account id inside AWS
error ARNs) in logs. [MEASURED; READ IN CODE]
</details>

**8. List four conditions the phone gate needs before a file appears in `./data/intakes/`. Which intake fields are
checked against the transcript, and which does the code only *suggest* to Nova?**

<details><summary>Answer</summary>

(1) Every required field is present (otherwise `missing_field`); (2) the assistant's last turn contains all ten
digits in a row (a last-four readback is not enough); (3) that turn asks whether the number is correct;
(4) the caller's very next turn is a plain yes (an earlier, unrelated yes, or "yeah, but…", does not count).
Then the record is written once, to a file opened in mode `"x"` (a second save returns `already_saved`, and the
file can never be overwritten). Nothing goes to staff, a database or AWS.

Checked against the caller's own words in the transcript: relationship, start time (timeline) and name. County,
kind of help, age, hours, payer, language and notes are stored as the model gave them. Only *suggested*: which
question comes next, from a fixed order of six (kind of help, county, relationship, start time, name, phone) via
`intake_next_question`; Nova may follow it or not. [MEASURED with `checks/intake_gate.py`; READ IN CODE]
</details>

**9. Who decides whether Nova looks anything up at all, and what in our tooling checks that it did?**

<details><summary>Answer</summary>

Nova does, steered only by the system prompt's "RAG ON DEMAND" rule and the tool's description; no line of our
code forces a lookup. The smoke test checks it afterwards: `just smoke --expect-tool lookup_program_info`, then
`.expect_tool` in `data/voice-smoke.json`. [READ IN CODE]
</details>

## Part B · Hands-on (from the brief)

All free unless marked. Run from the repo root of a clone of `milestone4`. The three helper scripts live in this
episode's `checks/` folder; copy them somewhere outside the repo or run them by path. Stop containers with
`just down`.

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
   Question: why does "private pay" give `None` and not the VA labels (hint: `retriever.py:170-171`)? Which word
   in the second query asks for the JACC section? *(Answer to the second part: "County", a curated alias.)*
2. **Retrieve in mock mode by hand (free).**
   ```bash
   just demo
   curl -s localhost:8080/ | jq '.endpoints'
   curl -s localhost:8080/retrieve -H 'content-type: application/json' \
        -d '{"query": "What is the income limit for MLTSS in New Jersey?", "program": "MLTSS", "top_k": 5}' \
     | jq '{knowledge_base_id, filter, queries_used, rerank_status, latency_ms, titles: [.passages[].heading_path[-50:]]}'
   curl -s -w ' %{http_code}\n' localhost:8080/retrieve -H 'content-type: application/json' -d '{"query": "x"}'
   ```
   Expect `"mock"`, `null`, `[]`, `not_requested`, five curated sections, then a 422 with `string_too_short`.
   Which of the nine stops did mock mode skip? *(Stops 3–9.)*
3. **Count the hidden search (free, offline).** `just test-integration` (expect 10 passed), then read
   `tests/integration/test_bridge_to_retrieve.py:88-91`. Then run the episode's full trace:
   ```bash
   uv run --directory tests/integration python /path/to/checks/lookup_trace.py
   ```
   Find the two Bedrock calls, their filters and start times, the wall time in section 5, `latency_ms`, and the
   log line. Why is the wall time ~330 ms and not ~600? Then read `retriever.py:438, 530, 555-557`: if the curated
   search took 2 s, what would `latency_ms` say, and what would the wall time say? Why does the log say
   `searches=1`?
4. **Re-order like the voice side (free, offline).**
   ```bash
   uv run --directory tests/integration python /path/to/checks/policies.py
   ```
   Predict the three `delivery_order` lines before you run it. Then change one effective date in the script and
   predict again. (The JACC figures in this script, $2,901 and $4,855, are toy test inputs, not real limits.)
5. **Break it six ways (free).** In `lookup_trace.py` section 7, add a seventh failure: set the server's
   `CAREONEX_API_KEY` *and* the client's `CAREONEX_RETRIEVE_API_KEY` to different values. Which string does the
   tool return, and how many Bedrock calls happen?
6. **Two paths, one retrieve (free).** With `just demo` running:
   ```bash
   curl -s localhost:8765/api/ask -H 'Origin: http://localhost:8765' -H 'content-type: application/json' \
        -d '{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}' | jq '{rerank_status, latency_ms, cards: [.passages[].title]}'
   curl -s -w ' %{http_code}\n' localhost:8765/api/ask -H 'Origin: https://evil.example' \
        -H 'content-type: application/json' -d '{"query": "hello there"}'
   ```
   Then press Start in the page and compare the call's source cards (DevTools → Network → WS → the `tool`
   message, `result.passages[].document`) with the typed ones. Which fields differ in name?
7. **The callback gate (free, offline, synthetic).** Also note which details the script's "kept by the session"
   line shows without any transcript match (`county` and `kind_of_help` are stored as the model gave them).
   ```bash
   uv run --directory tests/integration python /path/to/checks/intake_gate.py
   ```
   Then edit the script: make the caller answer "Yeah, but the last digit is 8." Predict, run, explain using
   `confirmation.py:19`.
8. **(Costs fractions of a cent to a few cents; needs an AWS SSO login to the team profile.)** One real lookup and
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
   Always `del(.knowledge_base_id)` before saving or sharing, and never paste a retrieve *error* log unmasked
   (AWS ARNs carry the account id). What county did Nova pass for "My mother lives in New Jersey…"? Did the
   guidance say it was ignored? Did Nova call the tool at all (`.expect_tool`)? And `result_sent`: the smoke
   report has it, but the page usually sees `false`, because the bridge reports the call once, at `finished`,
   before the send completes. Why is that harmless?
