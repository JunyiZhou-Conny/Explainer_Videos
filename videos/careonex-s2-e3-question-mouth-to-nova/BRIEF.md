# Brief · CareOneX S2 E3 — One question I: from your mouth to Nova. Where does the voice agent live, and what travels on the wire?

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E3"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates). Facts: the season digests
`app-web` §1–6, §8, §11 steps 1–8, §12–13; `app-voice` §1–4, §9; `containers-local` §1.3; `cloud-deploy-network` §12;
and the CareOneX repository at **`milestone4` @ `b75a300`** (2026-11-28, "Merge pull request #26"). Every on-screen
fact is in **SOURCES** below with its tag.

**Where the digests, the docs and a measurement disagree, the measurement wins; where a measurement and the code
disagree, say so on screen.** This brief adds offline measurements made on 2026-11-30 (tag MEASURED). `src/web`,
`src/voice` and `src/retrieve` were copied from `b75a300` into a scratch folder (never into the repository), installed
with the locked versions (`uv sync --frozen`: uvicorn 0.54.0, websockets 17.3), and run in **mock mode** with no AWS
and no Docker: retrieve with `CAREONEX_MOCK=1`, the bridge with `CAREONEX_MOCK=1 CAREONEX_VOICE_PROVIDER=fake`. A
46-line WebSocket client (`checks/ws_mock_call.py`, next to this brief) played the browser: it sent the page's
`Origin`, waited for `ready`, then streamed silent 1,024-byte frames every 32 ms and logged every message both ways.
A second script (`checks/nova_events.py`) printed the JSON events our code would send Nova, built by the real
builders, without opening any stream. The web unit tests ran too: **32 passed** in about 1 s. `git status` in the
repository was clean afterwards.

| topic | season plan / digests / team docs | what we measured or read (use this) |
| --- | --- | --- |
| Foreign `Origin` on `/ws/voice`: close 1008 or HTTP 403? | Code `ws.close(code=1008, …)` before `accept()` (`src/web/server.py:220-223`); `docs/milestone4/design.md:416, 614` "closed with code 1008"; SEASON2 errata C9 "probably 403 (INFERRED)" | **HTTP `403 Forbidden` at the handshake; no WebSocket ever opens.** curl's upgrade request with `Origin: https://evil.example` got `HTTP/1.1 403 Forbidden`, `Content-Length: 0`; the Python client got `server rejected WebSocket connection: HTTP 403`; uvicorn logged `"WebSocket /ws/voice" 403` and `connection rejected (403 Forbidden)`. Same result as E1's scratch run. MEASURED outside Docker; capture L7 confirms inside `just demo`. **Taught and stated in E1 only; E3 shows a 5-second "see E1" chip (S05)** |
| Order of messages in a mock call | `design.md` §7.3: `status`, then `ready`, "after `ready` the other messages come in any order" | Real order, twice: `101` → `status` → `ready` (same millisecond) → ~0.6 s later `transcript` (user) **and** `tool` `running` in the same poll → **six 3,200-byte binary frames (the beep) ~65 ms before** `transcript` (assistant) and `tool` `finished`. Audio beat the source cards because `stream_speech` sends at once while `stream_updates` waits for its next 0.12 s tick. MEASURED |
| `ready` contents in mock mode | `app-web` §4.2 | `{"type":"ready","message":"Connected. You can speak now.","provider":"fake","knowledge_mode":"rag","input_sample_rate":16000,"output_sample_rate":16000}`. Nova would say `"provider":"nova"` and `"output_sample_rate":24000` (READ IN CODE, `nova_sonic/config.py:13-14`). MEASURED / READ IN CODE |
| Size of one audio frame on the Nova stream | not in any doc | 1,024 bytes of PCM → 1,368 base64 characters → one `audioInput` event of **1,519 bytes** with real 36-character UUIDs. So ≈ 47 KB/s goes up to Nova for the browser's 32 KB/s (INFERRED arithmetic: 31.25 × 1,519). MEASURED (single event) |
| The system prompt Nova gets | `app-voice` §10 "one string" | `rag` mode: 4 tools in this order `lookup_program_info`, `intake_next_question`, `save_intake`, `set_conversation_language`; the prompt is **7,944 characters**. MEASURED (`call_setup_from_env()`) |
| "Backpressure holds frames back" | `design.md:626` "holds frames back while more than 500,000 bytes are unsent" | The page **drops** them: `if(… ws.bufferedAmount<500000){ws.send(e.data);}` and nothing else (`app.js:127-130`). Nothing is queued or re-sent. READ IN CODE. Kind erratum: `design.md` §7.3 is Conny's own doc (`5a64d68`, 11-26, "API contract … every /ws/voice message"; one of her design-doc series with `9595c9d`; `git blame -L 626,626`) |
| "Nova 2 Sonic" | docstrings and comments `providers/nova_sonic/session.py:1`, `nova_sonic/__init__.py:1`, `providers/__init__.py:56`, `careonex_voice/__init__.py:1`, `smoke.py:1`, `config.py:12`, `careonex_voice/language.py:11`, `docker-compose.yml:112`, `src/voice/pyproject.toml:4` | The default is **`amazon.nova-2-5-sonic`** (`nova_sonic/config.py:8`; `docker-compose.yml:149`; the page label `server.py:47`). Measured by grep (`grep -rn "Nova 2 Sonic" src docker-compose.yml \| grep -v /tests/`): **9 stale mentions in code and config**, plus `src/voice/README.md:110`. READ IN CODE / MEASURED |
| Who split the voice agent into brain and phone line | SEASON2 E3 outcome 7: "her own provider registry (`f830a56`, 10-18)" | **Two commits, both Conny's, both 10-18.** `f830a56` scaffolded the registry (`providers.py`, 77 lines), knowledge modes and corpus types. `191fb7e` created `class VoiceSession` (`voice_session.py`, born at 476 lines) and cut `session.py` from **635 to 263 lines** (+31 / −403), adding the OpenAI Realtime and ElevenLabs transports. MEASURED (`git show --numstat`) |
| The audio worklet's history | `app-web` §2 | `mic-worklet.js` is **byte-identical** to Marco's original of 10-19 (`git diff 9b258df:web/static/mic-worklet.js b75a300:src/web/static/mic-worklet.js` is empty). The 0.12 s poll, the two loops and the 1008 close were also in Marco's first `server.py` (`9b258df`, lines 89, 128, 160). MEASURED |
| What the M4 page work is, and whose | SEASON2 "Milestones" for E3 | `data-testid`s (`e4c7a50`, Marco, 11-23); tool lines on first update (`523571f`, Marco, 11-23); mock mode end to end and "provider errors reach the page" (`e1c28af`, **Conny**, 11-23); the fake provider (`eacd413`, **Conny**, 11-23); ask in writing, **mock badge**, error states (`9604b41`, **Conny**, 11-26); voice → `voice-smoke` rename (`07349cc`, **Conny**, 11-26); the 20 s ready timer (`fa6dae7`, Marco, 11-27). READ IN CODE (`git log`) |
| Nova 2.5 became default "on 10-20" | SEASON2 | Commit `a86e1ec` (Nadir) is dated 2026-10-19 22:13 −04:00, i.e. 10-20 UTC; `config.py:6` says "since 2026-10-20". Say "the night of 19 October". READ IN CODE |
| Season 1 E4 draft | `videos/careonex-e4-voice/script.md` S01–S04 | Skeleton still right (one stream, barge-in, echo gate, tool by `toolUseId`). Stale: "three tools" (now four), `nova_sonic` (now `careonex_voice`), Nova 2 (now 2.5), the laptop mic (now the browser via the bridge). Then-vs-now strip in S07 |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply (season 1 E2 and E6; AC215 L5). This episode never explains *what* retrieve finds; the tool call and
  retrieve are E4.
- From E1: process, port, `127.0.0.1` vs `0.0.0.0`, an HTTP request, DNS, the three kinds of conversation (REST,
  WebSocket, Nova stream), and the two fences (`127.0.0.1` and the `Origin` check). E3 uses these words without
  re-teaching them; a small "see E1" chip appears when they come up.
- From her AC215 videos: FastAPI and static files (L18), the browser as integrator (L10), tool calls and the agent
  loop (L6, L7). Linked, not re-taught.
- She has pressed **Start voice conversation** on `localhost:8765`, heard Nova, and seen source cards appear. She
  wrote large parts of this path herself (the provider split, the fake provider, mock mode, the mock badge), mostly
  with an agent, and has never followed one 32-millisecond slice of her voice through it.

What she finds murky (her words): "how does the voice agent communicate with the frontend, the backend, what are the
important stages in our voice app". Underneath that sit three unasked questions this episode answers: *where is the
voice agent*, *what exactly is on the wire*, and *who decides what* (the page, the bridge, the voice package, Nova —
S12's four-column card).

**The belief to break, gently:** "the voice agent is a service, somewhere, that the page calls". It is a **library**:
3,403 lines of Python imported *inside* the `web` container's one process. The page never talks to it directly; it
talks to the **bridge** (`server.py`, 343 lines), which hands bytes to a Python object and polls that object for news.
And Nova is not "our backend" either: it is a model on AWS at the far end of a second, much thicker line.

**The second belief to break:** "frontend = a big framework app". Our frontend is 87 + 317 + 37 hand-written lines of
plain HTML and JavaScript, no React, no build step, no `package.json` (MEASURED). Everything clever about it is
*timing*: sample rates, a 20-second timer, a 0.12-second poll, a 55-millisecond lead.

**After the video, Conny can:**
1. Draw the **three conversations** of one call: browser ⇄ bridge (WebSocket `/ws/voice`), bridge ⇄ Nova (one
   bidirectional stream to Bedrock), voice ⇄ retrieve (one REST `POST /retrieve` per lookup, the subject of E4).
2. Say what is **frontend** and **backend** in our repo: `index.html` (87 lines), `app.js` (317) and the audio
   worklet `mic-worklet.js` (37) run in the browser; `server.py` (343, FastAPI) and `src/voice` (3,403) are the
   backend the browser talks to (web-dev sense); Nova and Bedrock are services that backend calls. No React, no build
   step. And untangle the word: the team docs say "backend" for a voice *provider*; "the backend" in her question
   meant retrieve (E4).
3. Name the bridge's **three routes (counters) behind door 8765**: `GET /` plus `/static/*` (files), `GET /api/status` and `POST /api/ask` (one
   letter, one reply), and `/ws/voice` (a line held open for the whole call).
4. **Compute the audio numbers**: the mic at 48 kHz float → the worklet resamples to 16 kHz Int16 → 512 samples =
   1,024 bytes = 32 ms → 31.25 frames and 32,000 bytes a second up, silence included; Nova replies at 24 kHz
   (48,000 bytes a second while it speaks), played back-to-back with a 55 ms lead.
5. List **every WebSocket message** both ways and the page's reaction: up: binary audio and `stop`; down: `status`,
   `ready` (with both sample rates), binary audio, `transcript`, `tool`, `intake_state`, `interrupt`, `error`.
6. Read the **page's state machine** (Ready → Preparing → Connecting → Listening ⇄ Speaking / Muted → Ended, with
   seven error exits to "Unavailable", Marco's state from 10-19 whose messages M4 made specific) and explain the **20-second `ready` timer** and how CI tests it without waiting 20 s.
7. Explain the **brain vs phone line** design: one `VoiceSession` holds everything shared (transcripts, tool calls,
   intake rules, closing); each provider (Nova, OpenAI Realtime, ElevenLabs, fake) implements **five** transport
   methods; providers live in a registry and are imported lazily — her own commits `f830a56` and `191fb7e` (10-18).
8. Name **Nova's event brackets** in order: `sessionStart` (maxTokens 256, endpointing MEDIUM) → `promptStart` (4
   tools, voice `matthew`, 24 kHz out) → the SYSTEM text block → one open USER audio block filled by `audioInput`
   events → … → `contentEnd` / `promptEnd` / `sessionEnd`; and what comes back (`textOutput`, `audioOutput`,
   `toolUse`, the interrupted marker).
9. Explain the bridge's **two loops** (`stream_speech` waits up to 0.07 s per chunk; `stream_updates` polls every
   0.12 s) and the voice package's **Nova reader** that feeds them, the **write lock**, why the voice package knows
   nothing about WebSockets, **barge-in in four hops**, in one sentence why the laptop CLI has its own echo gate and
   the browser does not, how a call **ends** (the 4-second wait for tools)
   and what probably happens at Nova's **~8-minute cap** (INFERRED, with the check that settles it).

## The hook (S01)

**A puzzle, not a pitch.** Press **Start voice conversation**. Within a couple of seconds the pill says "Connected"
and the page says "I'm listening" (in mock mode it is instant, 0.023 s, MEASURED; with real Nova the code's own
comment says 1–3 s, `app.js:13`). Something is listening. Now open a terminal and ask Docker what is running:

```text
$ docker compose ps --format '{{.Service}}  {{.Status}}'
retrieve  Up 2 minutes (healthy)
web       Up 2 minutes (healthy)
```

Two services. Neither is called "voice". There *is* a voice service in the Compose file, `voice-smoke` — but it hides
behind a profile, and when you run it (`just smoke`), it plays one recorded question, writes a report and **exits**.
So the thing that is listening to you right now is not a container. **Where is the voice agent?**

The answer arrives at the end of S01, in one line of configuration: `web`'s `pyproject.toml` lists `careonex-voice`
as a dependency at `{ path = "../voice" }` — web installs the voice folder as a library, so it runs inside web's
Python. (Why `web` is therefore built from the whole `src/` folder is a container-build detail: a GREY "see E6" chip.)
The voice agent is a library, living inside `web`'s one Python process, next to the bridge that imports it. Card: *"Not a service. A
library inside one."* Then the promise: "In the next thirty minutes we follow your voice, thirty-two milliseconds at
a time, from your microphone to Nova and back out of your speaker — and we read every message on the wire."

(The `docker compose ps` output above is the *expected shape* — its two service names and the `(healthy)` status are
READ IN CODE from `justfile:15` and the two health checks — until Conny's capture L8 replaces it, tagged CAPTURED
LIVE. "Up 2 minutes" is illustrative and never read aloud.)

## Prerequisites and links

**Watch first (season 2):** E0 (the map; the milestone ribbon), **E1** (process, port, request, the three
conversations V-R, the `Origin` bouncer). E2 is helpful (the 21,154-line map) but not required.

**Watch next:** **E4** "One question II" picks up exactly where S08's `toolUse` event leaves the stream: the tool
call, the HTTP request to retrieve, the way back, intake, and the 19-stage journey strip.

**Season 1 reused:** E4 draft S01–S04 skeleton (`videos/careonex-e4-voice/script.md:10-41`), re-read at
`milestone4` with every name changed; E0 S05/S07 (the SSO profile and the `~/.aws` mount) as a one-sentence "still
true" callback in S08.

**The course versions (GREY "Course version" tags, linked not re-taught):**

| Idea | AC215 video, chapter | Used in |
| --- | --- | --- |
| A Python function becomes a URL; uvicorn holds the door, FastAPI is the app | L18 `ac215-l18-apis-frontend`, 03:04 "v1: a server, an app, a port", 05:42 "A Python function becomes a URL" | S02 |
| Files for the browser: the server sends files, the browser runs the JavaScript | L18, 07:19 "Files for the browser: the simple frontend" | S03 |
| Why a framework (React) — the road we did not take | L18, 17:46 "Why a framework: React with Vite" | S03 (one sentence) |
| The browser is the integrator; CORS is the browser's rule | L10 `ac215-l10-cloud-connect`, 22:22; L18, 27:55 | S05 (callback to E1) |
| The model writes the call, your code runs it | L6 `ac215-l06-agents-1`, 05:13 "A menu of two tools", 09:36 "Call 1", 11:21 "Call 2" | S08 (the `toolUse` event, handed to E4) |
| From two calls to a loop; the harness | L6, 13:29 "From two calls to a loop"; L7 `ac215-l07-agent-harness`, 07:42 "Act 1: wrap it in a harness" | S07 (the brain owns the rules) |
| Alive vs ready (health checks) | L18, 11:16 "Start the API: alive, then ready" | S03 (`/api/status` is web's health check) |

**Feeds:** E4 (the tool call and the way back; it completes S12's journey strip and calls back to S09's timeline), E6
(Compose, the build context, `just demo`), E11 (the Playwright system tests, `data-testid`s, the fake microphone, and
ESLint on `src/web/static` via `npx`), E12 (the 60–90 s recording and the TF questions "Where is the
voice agent?" and "How does the page talk to it?").

## Length and parts

~32 minutes final. Narration **~4,300 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm ≈ 24.7 narration minutes;
× 1.3 for diagrams, captures and ponder timers ≈ 32 min). Word budgets per scene are targets (±15 %).

- **Part 1 · The page and the bridge = S01–S06** (~2,100 words, ~15.7 min + timers ≈ 16 min): where the agent
  lives, the bridge's three counters behind door 8765, the page loading, the microphone becoming numbers, opening the line, the page's
  states. Everything here can be seen in the browser's DevTools.
- **Part 2 · The bridge and Nova = S07–S12** (~2,200 words, ~16.4 min + timers ≈ 16.5 min): the brain and the phone
  line, Nova's events, the two loops, barge-in, ending a call and the 8-minute wall, the recap. Everything here
  happens inside the `web` container and on the stream to AWS; DevTools cannot see it.

**The seam** is the bridge's front door. Part 1 ends on S06's last frame: the page state machine complete, the
WebSocket drawn as a double line that disappears into the `web` box, and the question: *"The page has done its part.
Every 32 ms a frame goes into `web`. What happens to it in there?"* Part 2 opens by zooming *through* that door (8765, counter 3) into
the bridge. Both parts end on a clean frame (the state machine; the full message table).

## Colours (season table, applied)

| Thing in this episode | Colour / shape |
| --- | --- |
| The `web` container (our code) | BLUE rounded box, tag CONTAINER, PINK door "8765" on its edge |
| The bridge `server.py` inside `web` | BLUE outline process box (uvicorn strip + FastAPI card with three counters; one PINK door 8765) |
| The voice agent `src/voice` | lighter BLUE box *nested inside* `web`, tag LIBRARY — never its own CONTAINER tag |
| `VoiceSession` (the brain) and the four transports (phone lines) | lighter BLUE class boxes; the brain on top, four thinner boxes below; the fake one dashed with tag FAKE |
| `retrieve` (present but asleep this episode) | BLUE container, dimmed, "see E4" chip |
| `voice-smoke` | BLUE container, dashed, tag "TEST RUNNER · exits" |
| The browser and the page | GREY window inside the GREY `laptop()` frame; the page's own parts (worklet, `app.js`) as small WHITE-outlined cards inside the window |
| The microphone and speaker | WHITE glyphs at the laptop's edge |
| Audio as numbers | GREEN sample dots and GREEN 1,024-byte crates (stored bytes, the season's "data" colour) on a conveyor |
| The WebSocket `/ws/voice` | PINK held-open double line (V-R style), with tiny GREEN crates (binary frames) and WHITE note cards (JSON messages) riding it |
| The Nova stream | PINK thick double line from `web` across the dashed ORANGE account boundary |
| Nova 2.5 Sonic on Bedrock | ORANGE box tagged AWS |
| Nova's JSON events | WHITE envelopes; the brackets (`session` ⊃ `prompt` ⊃ `content`) as nested ORANGE-outlined frames |
| Time: the 32 ms tick, the 0.12 s poll, the 0.07 s wait, the 55 ms lead, the 20 s timer, the ~8 min cap | WHITE clock faces and tick marks on a timeline |
| Money (Nova bills input for the whole session) | GOLD coin slot on the Nova line, ticking with the frames |
| The question | YELLOW speech bubble from the caller |
| Errors, refusals, drops (403, dropped frames, "Unavailable") | RED |
| INFERRED | PURPLE filled tag with its note |
| Milestone stamps / authors on the ribbon | Conny `#9FB4FF`, Marco TEAL, Nadir GOLD (ribbon only) |

Never TEAL for containers (Marco's lane). No console or browser screenshots on screen: DevTools views are redrawn as
schematic `illustration` panels with the captured text values. No logo.

## Running example

- **The call:** one mock call (`just demo`) for everything that must be exact and free, and one real Nova call (`just
  up`, a few cents) for what only Nova produces (24 kHz, the event names coming back, barge-in). Each panel says
  which ("mock" or "real", and its tag).
- **The question:** "What is the income limit for MLTSS in New Jersey?" (YELLOW). In mock mode it is the fake
  provider's scripted line (`providers/fake.py:20`); in a real call the caller says it. The answer's content is E4's
  business; here the reply is either the mock's 0.6-second 440 Hz beep or Nova's voice.
- **The laptop:** "your Mac", GREY, page at `http://localhost:8765`, prompt `you@mac:~/AC215_CareOneX$`. No real user
  name, host name or IP.
- **The microphone:** "48 kHz" as the running example (the common Mac default); "or 44.1 kHz" said once. INFERRED:
  the actual device rate depends on the hardware; DevTools capture L2 can show `AudioContext.sampleRate`.
- **Placeholders:** `<TEAM_ACCOUNT_ID>`, `<KB_ID>` only if a panel needs them (this episode should not); UUIDs in
  Nova's events are shown as `<prompt-uuid>`, `<audio-uuid>` (they are random per call anyway).
- **Two loud rules said once in S01:** "the exact numbers you'll see come from mock mode: free, no AWS"; "Nova's own
  side is read from our code; where we haven't watched it live, the tag says so".

## Visual set pieces (the 3Blue1Brown part)

Class names go in `scenes/common.py`; the shared ones go to `careonex_kit.py` in the season's toolkit PR.

- **V-A · `RequestTrace` (kit, from E1), E3 layout — browser → bridge → Nova. Scenes S01, S02, S05, S12.** The fixed
  season layout: GREY laptop on the left two thirds, dashed ORANGE AWS boundary on the right third. In the laptop:
  the GREY browser window (top left) with the page inside it; the BLUE `web` container (centre) with its PINK door
  8765, and *inside* `web` two nested boxes: the bridge (process box, uvicorn + FastAPI card) and the lighter-BLUE
  LIBRARY box `careonex_voice`; the dimmed BLUE `retrieve` container (bottom, "see E4"). On the ORANGE side: Nova 2.5
  Sonic. The three conversations of V-R are drawn as lines: browser ⇄ `web` (PINK double line), `web` ⇄ Nova (thick
  PINK double line through the boundary), voice → retrieve (thin arrow, ghosted). The journey tracker at the top
  lights the current hop.
  - S01: starts zoomed on the page, pulls back to show only *two* BLUE containers, then a dashed `voice-smoke` box
    appears below them, runs (a short spinner), prints "report written" and fades. A magnifier on `web` reveals the
    nested LIBRARY box.
  - S12: the whole call replayed in 20 seconds, every message type riding its line.

- **V-B · `AudioConveyor` — your voice becomes crates (S04 up; S05 and S10 down).** A horizontal conveyor belt from the
  microphone (left) to the WebSocket mouth (right), in four stations, each with its rate written above and its
  byte form written below:
  1. **Mic → browser**: a continuous WHITE sound wave enters; a sampling comb drops GREEN dots at 48,000 per second;
     label "Float32, −1.0…+1.0, 48 kHz" and "192 KB/s inside the browser" (4 bytes × 48,000, INFERRED arithmetic).
     The browser hands the dots over in trays of **128** (a "render quantum").
  2. **The worklet** (a small WHITE-outlined workshop labelled `mic-worklet.js · 37 lines · audio thread`), run
     **twice**. First at **48 kHz**: a stepping foot walks the tray **3 dots at a time** (`step = sampleRate / 16000`
     = 3) and every footfall lands exactly *on* a dot, so it simply keeps every third dot; the foot is labelled
     `frac = 1` and **no line is drawn** (READ IN CODE, `mic-worklet.js:8, 19-21`: `nextPosition` = 0, 3, 6, … always
     equals `inputPosition`, so `s = value`). Then the same belt at **44.1 kHz** (`step` = 2.756): the foot now lands
     *between* two dots, a straight line is drawn between them and the point is read off the line (linear
     interpolation, `0 < frac < 1`). PURPLE aside (INFERRED): there is no low-pass filter before the decimation, so
     sound above 8 kHz can fold back as aliasing; for speech this is minor (settle: feed a 10 kHz tone through the
     worklet in a test page). Each kept value is clamped to [−1, 1] and **stamped** into a 16-bit integer: ×32,768 if
     negative, ×32,767 if positive; a ruler shows −32,768 … 0 … 32,767.
  3. **Packing**: kept values drop into a crate with **512** slots. Counter: 12 trays of 128 in → 1 crate out (512 × 3
     = 1,536 = 12 × 128). The crate's label: "512 samples · 1,024 bytes · 32 ms". When full, the crate is *handed*
     (not copied) to the main thread: the workshop's hand lets go of it ("transferable", zero-copy).
  4. **The send gate**: `app.js` checks four lamps — call alive, `ready` received, socket open, fewer than 500,000
     bytes waiting — and only then pushes the crate onto the PINK line. If the waiting pile on the dock passes the
     500,000 mark, the next crate falls off the belt into a RED bin ("dropped, not held").
  - A frame meter at the right counts **31.25 crates a second = 32,000 bytes a second**; a ghost of silence crates
    (flat, empty dots) keeps flowing when nobody speaks (ponder P1).
  - **Mirrored belt underneath, right to left (S05, S10):** Nova's crates arrive base64-decoded as raw PCM at
    **24,000** samples a second; `queueReply()` turns each into an `AudioBuffer` "made at 24 kHz" and places it on a
    timeline ruler of the AudioContext clock: start at `max(playbackAt, now + 0.055)`, then the next one exactly at
    the end of the previous ("back to back"). A 55 ms gap marker sits in front of the first crate. In S10 the whole
    lower belt is tipped into a bin.

- **V-C · `EventBrackets` — Nova's Russian dolls (S08; reused in E4).** Time runs top to bottom like a protocol
  diagram, with two columns: "we send" (left) and "Nova sends" (right). Nested ORANGE-outlined frames build up as the
  events are sent: the outermost frame opens with `sessionStart` and closes with `sessionEnd`; inside it the
  `prompt` frame (`promptStart` … `promptEnd`); inside that, **content blocks**: one SYSTEM text block (opened,
  filled with a long WHITE scroll labelled "7,944 characters", closed at once), then one USER AUDIO block that
  **stays open** for the whole call while `audioInput` envelopes (each a GREEN crate in a WHITE envelope labelled
  "1,024 bytes → 1,368 base64 characters → 1,519-byte event") stream into it. On the right, Nova's own blocks open and
  close: `contentStart` (role USER, its transcript of you) → `textOutput`; `contentStart` (role ASSISTANT,
  `generationStage: SPECULATIVE`) → `textOutput` → `audioOutput` × N; a `toolUse` card flies out (hand-off to E4,
  drawn as a door marked "E4"); a TOOL block (`contentStart` TOOL → `toolResult` → `contentEnd`) is inserted back on
  the left, dashed, "E4". At the end the frames close from the inside out: `contentEnd` (audio), `promptEnd`,
  `sessionEnd`. Three UUID tags (`prompt`, `system`, `audio`) hang on the frames to show they tie the events together.

- **V-E3a · `ThreeCounters` — one door, three counters (S02).** The bridge as a building with **one** PINK door,
  8765 (a door is always a port, season rule; E1), and three service counters inside it:
  **Counter 1** "files" (`GET /`, `/static/*`): a clerk hands out sheets of paper (`index.html`, `app.js`,
  `mic-worklet.js`, `style.css`) and a sticker `Cache-Control: no-store` on `index.html`. **Counter 2** "letters"
  (`GET /api/status`, `POST /api/ask`): an envelope in, an envelope out, the window shuts. **Counter 3** "the phone line"
  (`/ws/voice`): a line is plugged in and stays plugged; a timer above it runs for the whole call. A WHITE bouncer
  stands at counters 2b (`/api/ask`) and 3, checking the `Origin` sticker (E1 callback chip); counters 1 and 2a are open.

- **V-E3b · `PageStateMachine` — what the TF will click (S06).** States as rounded WHITE boxes with the page's real
  pill and headline under each: **Ready** (pill "Ready", "Ready when you are") → **Preparing** ("Preparing your
  microphone…") → **Connecting** (amber pill "Connecting") → **Listening** (green pill "Connected", "I'm listening") ⇄
  **Speaking** (the orb pulses) and ⇄ **Muted** ("Microphone muted") → **Ended** ("Conversation ended"). RED exit
  arrows, each labelled with its trigger, all land on one RED box **Unavailable** (pill "Unavailable", error box):
  bridge down at Start; mic blocked / not found; no `ready` in 20 s (a WHITE stopwatch on the arrow); an `error`
  message; `ws.onerror` ("The local voice server is unavailable…", `app.js:217`); the line closes before `ready`; the
  line closes with a code other than 1000 after `ready` ("The call was interrupted"). Seven RED exits. A small note on
  the `onerror` arrow: it sets `sawError`, which silences both `onclose` branches (`app.js:33, 222-223`). Small `data-testid` name tags (in monospace) are pinned to the elements each state changes.

- **V-E3c · `BrainAndPhoneLines` — one brain, four phone lines (S07).** A class diagram drawn as a switchboard: on top
  the large lighter-BLUE box `VoiceSession` (the brain) listing what it owns: `transcripts`, `tool_calls`,
  `audio_queue`, `barge_in`, intake memory, language, `close()`. Below it four thinner boxes (phone lines): `NovaSonicSession`,
  `OpenAIRealtimeSession`, `ElevenLabsSession`, `FakeSession` (dashed, FAKE). Five plugs hang from the brain's bottom
  edge, labelled with the five abstract methods: `start`, `start_audio`, `send_audio`, `_send_tool_result`,
  `_close_transport`; each phone line has five matching sockets. To the right, the registry: a small phone book
  `PROVIDERS` with four rows `name → "module:ClassName"`; looking up a row *only then* pulls the module off a shelf
  (lazy import), so the OpenAI SDK is never loaded for a Nova call. Then-vs-now inset: the 10-18 commit `191fb7e` as
  two bars, `session.py` 635 → 263 lines and `voice_session.py` 0 → 476 ("the brain moved out of the phone line").

- **V-E3d · `TwoLoopsAndAPoll` — the bridge's two clocks (S09).** Inside the `web` box, a horizontal timeline 0 → 1.2
  s. Upper lane `stream_speech`: a worker who waits at most 0.07 s at the `audio_queue` hatch; whenever a crate drops
  in, it is carried straight out to the WebSocket. Lower lane `stream_updates`: a lighthouse that sweeps every 0.12 s
  (tick marks); at each sweep it reads three Python lists on a whiteboard (`transcripts`, `tool_calls`,
  `_intake_details`) and sends a note for anything new or changed. A **third lane** underneath, "Nova reader (voice
  package, started in `start()`)": an envelope arrives on the ORANGE line, is unwrapped (base64 → bytes) and dropped
  into the `audio_queue` hatch, or its text is written onto the whiteboard lists, or a `toolUse` starts a small tool
  task (a dashed "E4" mini-lane) — so crates no longer appear in the hatch from nowhere (`nova_sonic/session.py:98,
  109-151`). Caption: "four cooks, one kitchen: three are the bridge's, one belongs to the voice package". Between the
  bridge lanes a single turnstile labelled `asyncio.Lock`: one frame through the door at a time. The **polling window** beat: a lookup record appears on the
  whiteboard at t = 0.31 s (`running`) and gets its `output` at t = 0.33 s — both between the ticks at 0.24 and 0.36;
  the sweep at 0.36 sees only `finished` (ponder P4). The **real mock run** beat: the measured timestamps animate on
  this timeline (user transcript + `running` together at 0.63 s; six beep crates at 0.92 s; assistant transcript +
  `finished` at 0.99 s) — audio overtakes the note because it does not wait for the lighthouse.

- **V-E3e · `BargeInFourHops` — talking over each other (S10).** Four numbered PINK hops left to right: ① the caller
  speaks over Nova (YELLOW bubble on the USER audio line); ② Nova stops generating on the server and sends the
  WHITE card `{ "interrupted" : true }` (or a `contentEnd` with `stopReason: INTERRUPTED`); ③ in `web`, the brain sets
  a flag `barge_in = True`; `stream_speech` sees it, tips `audio_queue` into a bin (seconds of reply already generated,
  because Nova makes audio faster than real time), clears the flag and sends `{"type":"interrupt"}`; ④ in the
  browser `clearPlayback()` stops every scheduled buffer on the V-B lower belt. One small side card (no animation):
  "browser: `echoCancellation: true` · laptop CLI: its own `EchoGate` (exercise 9)".

- **V-R · `ThreeConversations` (kit, from E1), reused in S01 and S12** as the one-picture summary.

## Journey tracker (top strip)

The season's tracker, applied: `mic · worklet · app.js · /ws/voice · bridge · VoiceSession · Nova · (retrieve: E4)`.
Part 1 lights `mic` through `/ws/voice`; Part 2 lights `bridge`, `VoiceSession`, `Nova`. `(retrieve: E4)` is always
dashed. No tracker during S01's first 20 seconds and on S12's test-yourself card.

## Scene plan

Notation: **SHOW** = the picture; **SAY (intent)** = what the narration must achieve, in plain words (the script
writes the actual lines); **TOY** = the CareOneX example on screen, quoted; **TAG** = evidence tag on screen;
**≈ s** = approximate final seconds (narration ÷ 2.9 words/s × 1.3, plus ponder timers). `path:line` is at
`b75a300`; `voice/…` is short for `src/voice/careonex_voice/…`. MEASURED outputs are from the 2026-11-30 scratch run.

### Part 1 · The page and the bridge

**S01 · Where is the voice agent? (~250 words, ≈ 115 s) — `s01_where.py` · `WhereIsTheAgent`.**
- SHOW: cold open on a schematic browser (`illustration`): the Start button pressed, pill → "Connected", "I'm
  listening". Cut to a terminal: `docker compose ps` with two rows, `retrieve` and `web`, both `(healthy)`. A YELLOW
  "?" over the empty spot where "voice" would be. V-A pulls back: two BLUE containers. Then the Compose file panel:
  the `voice-smoke` service with its profile and its comment; a dashed box runs and exits. Then two lines light up:
  `careonex-voice = { path = "../voice", editable = true }` (with a five-word gloss on `editable`: "edits show up
  without reinstalling") and, small and GREY, `web`'s build context with a "see E6" chip. A magnifier on `web` reveals
  the nested LIBRARY box `careonex_voice`. Card: *"Not a service. A library inside one."* with a second line:
  *"Microservices at run time: two, `retrieve` and `web`. The voice agent is not one of them; the pipeline steps are
  one-shot containers (E6)."* Then a **"same library, three hosts"** card: `web` (browser calls, `just up`),
  `voice-smoke` (one WAV, exits, `just smoke`) and **the laptop CLI** (`uv run careonex-voice`: PyAudio mic and
  speakers in a terminal, no browser — the pre-M2 way the team called Nova; `pyproject.toml:18-20`,
  `src/voice/README.md:22, 34`). Calendar ribbon: voice agent born 10-04 (pre-M2), page and bridge 10-19 (M2),
  `voice` → `voice-smoke` 11-26 (M4, Conny).
- SAY (intent): the puzzle; the answer — `web` is one Python process that serves the page *and* runs the voice agent,
  because its `pyproject.toml` installs the voice folder as a library and the bridge imports `careonex_voice` like any
  other; use the word **microservice** once, in her own vocabulary: "we run two microservices, retrieve and web; the
  voice agent is not a third"; the build context is only a GREY "see E6" chip, not narrated; `voice-smoke` is a test
  runner for the same code, renamed in M4 precisely so nobody mistakes it for the live agent; the same library has a
  third host, the laptop CLI, which later scenes mention (S07, S10). The promise: follow your voice 32 ms at a
  time; every message on the wire; the numbers come from mock mode, free.
- TOY:
  ```yaml
  # docker-compose.yml:112-115
  # 7. Voice smoke test: WAV question -> Nova 2 Sonic -> tool call -> spoken reply. `just smoke`.
  #    A test runner that exits; the live voice agent runs inside `web` (8). Both use the code in src/voice.
  voice-smoke:
    profiles: [smoke]
  ```
  ```yaml
  # docker-compose.yml:136-139
  web:
    build:
      context: ./src          # the bridge depends on the sibling voice package
      dockerfile: web/Dockerfile
  ```
  ```toml
  # src/web/pyproject.toml:13-16
  # The bridge runs the same provider-neutral call as the voice service (prompt, tools, intake); it is a path
  # dependency so the two never drift. The Docker build context is src/ for the same reason.
  [tool.uv.sources]
  careonex-voice = { path = "../voice", editable = true }
  ```
  Plus `justfile:15` `docker compose up --build --wait retrieve web`; `src/web/Dockerfile:7-8` (`COPY voice ./voice`,
  `COPY web ./web`); `git log` line `07349cc 2026-11-26 Conny · Rename the voice compose service to voice-smoke`.
- TAG: READ IN CODE; the `ps` rows INFERRED shape until capture L8 (then CAPTURED LIVE). Errata card (small): the
  comment at `:112` still says "Nova 2 Sonic"; the default is 2.5 (`:149`).
- Quick check q1 (3 s): "If the `web` container stops, does the voice agent keep running?" — "No. It *is* inside
  `web`."

**S02 · Three counters behind one door (~350 words, ≈ 160 s) — `s02_counters.py` · `ThreeCounters`.**
- SHOW: V-E3a builds counter by counter behind the one door 8765. Each counter gets its code line from `server.py` beside it. Counter 1: `@app.get("/")`
  returns `index.html` with the `no-store` sticker; `app.mount("/static", …)` hands out the rest. Counter 2:
  `@app.get("/api/status")` and `@app.post("/api/ask", dependencies=[Depends(require_local_origin)])` — envelope in,
  envelope out. Counter 3: `@app.websocket("/ws/voice")` — the line plugs in and the timer above it starts. Then V-R
  (from E1) for one second: "letters vs a phone call". Course-version tag L18 05:42.
- SAY (intent): the bridge is a small FastAPI app run by uvicorn on door 8765 (E1 chip); FastAPI turns a decorated
  Python function into a URL (a route: a counter behind the door); two kinds of counter: a request/response counter
  answers once and closes its window; the WebSocket counter holds the line for the whole call, both sides may talk at any moment, and there are two kinds of thing on it —
  **text frames** (small JSON notes) and **binary frames** (raw sound). Why a call needs the third kind: audio flows
  both ways at once for minutes, plus surprise notes ("a tool started", "the caller interrupted"). The page never
  talks to retrieve or to Nova itself — only to these three counters, all behind door 8765. Born-on: Marco's page and bridge, 10-19 (`9b258df`,
  206 lines then, 343 now), moved into `src/web` by Nadir the same day "for the Milestone 2 layout" (`804cb13`).
- TOY: `server.py:30-31` (`app = FastAPI(title="CareOneX — Voice Care Request")`, the static mount), `:37-39`,
  `:51`, `:167`, `:216`; `src/web/README.md:9` "moved here from the repo root for the Milestone 2 layout".
- TAG: READ IN CODE; TEAM NOTES (README line).
- Quick check q2: "Which counter does the page visit first?" — "Counter 1, `GET /`: before anything else it needs the
  page itself."

**S03 · The page loads (~300 words, ≈ 135 s) — `s03_page_loads.py` · `PageLoads`.**
- SHOW: the GREY browser window filling in: `index.html` (87 lines) arrives; it asks for `style.css`, the brand
  images and `app.js` (`defer`). A side panel counts the frontend: `index.html 87 · app.js 317 · mic-worklet.js 37 ·
  style.css 51` and three crossed-out GREY chips "React", "build step", "package.json" (MEASURED), with one small
  WHITE chip beside them: "but CI still lints these files: `npx eslint@10.15.0 src/web/static` (E11)" (READ IN CODE,
  `eslint.config.mjs:1`, `ci.yml:37`). `app.js` runs top to
  bottom: wires the buttons, draws the empty states, then sends one envelope to counter 2: `GET /api/status`. The
  reply unfolds field by field (the real mock reply, MEASURED):
  ```json
  {"server_ready": true, "provider": "Scripted fake (mock mode)", "mock": true, "knowledge_mode": "rag",
   "region": "us-east-1", "retrieval_configured": true, "retrieval_running": true,
   "message": "Local bridge ready. AWS access is checked when the conversation begins."}
  ```
  Arrows from fields to the page: `mock` → the badge "Mock mode · no AWS" appears; `provider` + `knowledge_mode` →
  the provider line "Scripted fake (mock mode) · rag mode · no AWS"; `retrieval_running` → "Knowledge search
  connected". A small inset: how `retrieval_running` is decided — a raw TCP knock on `retrieve:8080` that must answer
  within 0.35 s. Split-screen "real `just up`": `"provider": "Amazon Nova 2.5 Sonic"`, `"mock": false`, no badge.
  The microphone icon stays grey: "not touched yet".
- SAY (intent): what "frontend" means here — files the server sends and the browser runs; plain HTML, CSS and
  JavaScript, no framework (L18's "why a framework" is the road not taken, one sentence, no judgement); no
  `package.json`, yet CI still lints these exact files with ESLint fetched by `npx`, from a repo-root
  `eslint.config.mjs` written for "plain scripts (no npm project)" (one clause, E11 chip); the word **backend** has
  three meanings, said once here with a three-row card: (1) web-dev sense, everything behind the browser (bridge,
  voice library, retrieve); (2) the team docs' sense, a voice *provider* such as Nova or OpenAI Realtime (`README.md:7`
  "three speech-to-speech backends", `design.md:285, 298`), which this episode calls a "phone line" (S07); (3) what
  Conny's question meant, the retrieve service (E4); `no-store` so a
  rebuilt page is never stale; the status probe is the page's first question, makes no AWS call, and is also `web`'s
  health check (Compose asks it every 5 s; CI uses it to refuse to run the browser tests outside mock mode); the badge
  is how a TF can tell mock from real at a glance — Conny's M4 commit `9604b41`; the comment "a configured URL is not
  evidence that the retrieval service is running" is the right instinct (probe, don't assume). The microphone is not
  asked for until Start.
- TOY: `server.py:37-39`, `:51-74` (comment `:53`, probe `:61`), `:47-48` (`PROVIDER_NAMES`); `app.js:258-272`
  (`checkRetrieval`, badge `:263`, provider line `:264`, `:265`); `index.html:23` (the badge's `title="Scripted voice
  and a small bundled corpus. No AWS calls."`), `:85` (`<script src="/static/app.js" defer>`);
  `docker-compose.yml:156-159` (web's health check calls `/api/status`); `.github/workflows/ci.yml:211` (the mock
  guard; E11 chip).
- TAG: READ IN CODE; the JSON MEASURED (scratch run); the line counts MEASURED (`wc -l`).
- Quick check q3: "Does loading the page cost anything on AWS?" — "No: `/api/status` only knocks on retrieve's door."

**S04 · Your microphone becomes numbers (~450 words, ≈ 200 s + 8 s ponder) — `s04_mic.py` · `MicToNumbers`.**
- SHOW: V-B upper belt, station by station, with the real lines in a code panel beside each station: the
  `getUserMedia` constraints; `addModule('/static/mic-worklet.js')`; the worklet's `step`, interpolation, stamping and
  `Int16Array(512)`; `postMessage(out.buffer, [out.buffer])`; the four-lamp send gate. The audio graph as a tiny
  pedal-board: mic → worklet → a gain knob turned to **0** → speakers. A running counter: 48,000 floats in → 16,000
  integers out → 31.25 crates → 32,000 bytes every second. Then the silence beat: the caller stops talking; the
  crates go flat but keep coming (ponder P1). A GOLD coin slot on the far end of the line (Nova, ghosted) ticks along
  with them.
- SAY (intent): sound is air pressure; a microphone measures it many thousand times a second (sample rate); the
  browser gives us those measurements as decimals between −1 and 1, usually 48,000 a second; Nova wants 16,000 a
  second, as whole numbers in 16 bits (PCM16, mono, little-endian); the **AudioWorklet** is a tiny program on the
  browser's audio thread (on-screen gloss: *"a thread is one worker inside a program; the browser gives sound its own
  worker so the page can't stutter it"*) that sees every sample — at 48 kHz ours simply keeps one value in three; on
  a 44.1 kHz mic the 16 kHz moments land between samples, so it draws a straight line between the two neighbours and
  reads the value off it (resampling); it stamps each into an integer, and packs 512 of them:
  1,024 bytes, 32 milliseconds of your voice. It hands the crate over without copying. `app.js` sends it as one
  binary frame, but only if the call is alive, `ready` has arrived, the socket is open, and less than 500 KB is
  waiting (about 15 seconds of audio); otherwise the crate is dropped, not saved. Why the gain-0 knob: the worklet only
  runs while connected toward the speakers, and gain 0 keeps you from hearing yourself (INFERRED). The browser's own
  `echoCancellation` is switched on (remember it for S10). The worklet is byte-for-byte Marco's original of 10-19.
- TOY:
  ```js
  // src/web/static/mic-worklet.js:8-10, 22, 28
  this.step = sampleRate / 16000;
  this.previous = 0;
  this.pending = new Int16Array(512);
  …
  this.pending[this.count++] = Math.round(s < 0 ? s * 32768 : s * 32767);
  …
  this.port.postMessage(out.buffer, [out.buffer]);
  ```
  ```js
  // src/web/static/app.js:117, 125-126, 129
  getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true},video:false})
  state.mutedSink=state.context.createGain();state.mutedSink.gain.value=0;
  if(state.alive&&state.ready&&ws?.readyState===WebSocket.OPEN&&ws.bufferedAmount<500000){ws.send(e.data);}
  ```
  Arithmetic card (MEASURED arithmetic): 512 / 16,000 = 0.032 s; 16,000 / 512 = 31.25 frames/s; 31.25 × 1,024 =
  32,000 B/s; 500,000 / 32,000 ≈ 15.6 s; at 48 kHz 512 × 3 = 1,536 = 12 render quanta of 128.
- TAG: READ IN CODE; arithmetic MEASURED; the gain-0 reason and "48 kHz on your Mac" INFERRED (PURPLE, with notes:
  "settle: Web Audio spec; `AudioContext.sampleRate` in DevTools, capture L2"); errata card: `design.md:626` says
  "holds frames back" — the code drops them.
- **Ponder P1** (8 s): "You stop talking. How many bytes a second leave your laptop now?" — "Still about 32 KB. Silence
  is streamed too; that is how Nova hears that you've stopped — and Nova bills input for the whole session."

**S05 · Opening the line (~400 words, ≈ 180 s + 8 s ponder) — `s05_open_line.py` · `OpeningTheLine`.**
- SHOW: a sequence diagram with three lanes — page, bridge, (Nova, ghosted ORANGE) — built step by step from
  `startCall()`. ① `fetch('/api/status')` "is anyone home?" (a RED branch: "The local server is not running…", *no*
  microphone prompt). ② `getMic()` (the browser's permission bubble, `illustration`). ③ amber pill "Connecting…";
  `new WebSocket('ws://localhost:8765/ws/voice')`, `binaryType = 'arraybuffer'`; a WHITE stopwatch set to 20 s
  starts. ④ The handshake: the browser writes `Origin: http://localhost:8765` on the request; the bouncer (E1 chip)
  checks it; `101 Switching Protocols`; the line is open. A 5-second E1 chip only: "a foreign page gets 403 at the
  handshake — see E1" (no re-animation, no erratum here). ⑤ The bridge builds the session, sends `status`, starts the
  provider (the ORANGE lane lights for Nova: "S08 opens this box"), sends `ready`. ⑥ The page stops the stopwatch,
  reads `output_sample_rate`, flips the four lamps of V-B, pill green: "I'm listening". Then the **contract beat**: the
  real `ready` from the mock run, and Nova's version underneath with `24000` highlighted. An audio demo: the same
  two-second Nova sentence played at 24 kHz (right) and at 16 kHz (slow and deep, 1.5× longer, about seven semitones
  lower) — tagged `illustration` (synthetic speech generated for the video, not a recorded Nova reply). Last beat,
  the **V-B lower belt** fills for the first time: each arriving binary frame becomes an `AudioBuffer` stamped
  "16 kHz" (mock) or "24 kHz" (Nova) and is laid on the AudioContext clock ruler, the first one 55 ms ahead of "now",
  each next one exactly where the previous ends; the orb starts pulsing ("Speaking") while the ruler has buffers on it.
- SAY (intent): the page checks the bridge before asking for your microphone ("so nobody grants the microphone to a
  server that isn't there"); the WebSocket starts life as an ordinary HTTP request asking to switch protocols (the
  `Origin` check and the 403 are E1's; one chip, no narration beyond "as in E1"); the `ready` message is a
  **contract**: it tells the page what sample rate the reply will be in, so the
  same page works with Nova (24 kHz), the fake (16 kHz) and OpenAI (24 kHz in, 24 kHz out); hard-code 24,000 and the
  mock beep would play too fast and high, the opposite of the demo; the 20-second stopwatch exists because a stuck
  provider used to leave the page on "Connecting…" forever (Marco, 11-27, `fa6dae7`); "Nova is ready in 1–3 s" is the
  code's own comment. **How a reply is played** (~60 words): each binary frame becomes an `AudioBuffer` made at
  `output_sample_rate`, scheduled exactly where the previous one ends, so there are no gaps or clicks between chunks;
  the first goes 55 ms in the future so it is never scheduled in the past (INFERRED reason; settle: set it to 0 in a
  scratch copy and listen for a click on the first chunk); the "Speaking" orb is driven by that schedule. This is the
  belt S10 later tips into a bin.
- TOY: `app.js:191-193` (comment + bridge check), `:197-203` (URL, `binaryType`, timer), `:13-15`
  (`READY_TIMEOUT_MS=20000` and its comment), `:210` (`state.playbackRate=Number(msg.output_sample_rate)||24000`);
  `server.py:34` (`ALLOWED_ORIGINS`), `:220-224`, `:239-246`; `app.js:133-146` (`queueReply`: `createBuffer(1, count,
  state.playbackRate)`, `:141-142` `state.playbackAt=Math.max(state.playbackAt,state.context.currentTime+.055);
  src.start(state.playbackAt);state.playbackAt+=count/state.playbackRate;`); the measured lines:
  ```text
   0.023s <- handshake ok (101)
   0.023s <- {"type": "status", "message": "Connecting to the voice agent…"}
   0.023s <- {"type": "ready", "message": "Connected. You can speak now.", "provider": "fake",
             "knowledge_mode": "rag", "input_sample_rate": 16000, "output_sample_rate": 16000}
  ```
- TAG: READ IN CODE; the exchange MEASURED (scratch run; capture L2 replaces it with the in-Docker one); the pitch
  arithmetic MEASURED (12 × log2(24/16) ≈ 7.0 semitones); the 55 ms reason INFERRED (PURPLE).
- **Ponder P2** (8 s): "The page hard-codes 24,000 and you run `just demo`. What does the beep sound like?" — "Faster
  and higher: the fake sends 16 kHz, so played at 24 kHz the 0.6 s, 440 Hz beep lasts 0.4 s at 660 Hz, about seven
  semitones up. That is why `ready` carries the rate." (READ IN CODE `fake.py:18`, the tone `tone_pcm(0.6, 440.0)` at `:25-28`;
  arithmetic MEASURED.)
- Quick check q4: "What does the page do with `knowledge_mode` from `ready`?" — "Nothing: the `ready` handler only
  uses the provider name and the output rate." (READ IN CODE: the `ready` handler, `app.js:210`, never reads
  `knowledge_mode` or `input_sample_rate`. The provider line does show `knowledge_mode`, but it takes it from
  `/api/status`, `app.js:264`, S03.)

**S06 · States the TF will click (~350 words, ≈ 160 s) — `s06_states.py` · `PageStates`.**
- SHOW: V-E3b builds state by state; each arrow lights when the narration names its trigger. The seven RED exits
  arrive one by one onto "Unavailable"; a calendar stamp on the "Unavailable" box reads "Marco, 10-19", and each exit's
  message text gets an "M4" stamp where M4 changed it. Then the robot's view: the same page with its 18 `data-testid` name tags
  appearing (15 in `index.html`, 3 stamped by `app.js` on things it creates). A Playwright "hand" clicks
  `start-call` and checks `connection-pill`, `tool-call[data-status=finished]`, two `transcript-message`s, five
  `source-item`s. Then the time-travel beat: the robot installs a fake clock, mocks a WebSocket that accepts and never
  speaks, presses Start, and **fast-forwards 21 seconds** in an instant — the error box appears. Final frame of Part 1:
  the state machine complete, the double line disappearing into `web`, the question for Part 2. Just before it, a
  ~20-second **M4 card** (deliverable 2a "Frontend wired to the API", SEASON2 "What we hand in"): states ✓,
  `data-testid`s ✓, mock badge ✓, ask in writing (E4) ✓, error states ✓, the 60–90 s real-voice recording ✗ (open,
  E12). Under it the two TF questions this episode answers, with their one-breath answers: *Where is the voice agent?*
  "A Python library inside the `web` container; never its own service, never on AWS." *How does the page talk to it?*
  "One WebSocket, `/ws/voice`: 1,024-byte audio frames up; audio plus JSON notes down." (TEAM NOTES, SEASON2 TF
  questions 2–3.)
- SAY (intent): a page is a small state machine — it is always in exactly one state, and every message or click moves
  it; the error state itself is Marco's, from his first page on 10-19 (`9b258df`); M4 made each exit say something
  specific instead of a generic failure or an endless "Connecting…" (Conny's `e1c28af` made provider errors reach the
  page, including an expired SSO login, which Python raises as `SystemExit`; her `9604b41` rewrote the error states;
  Marco's `fa6dae7` timer covers the silent case); when the bridge dies mid-call the browser may report an error
  first, and then the page says "The local voice server is unavailable…", not "The call was interrupted" (INFERRED:
  it depends on whether the close is clean; exercise 7 settles it); a close before `ready` usually means the provider
  never started (an expired SSO session can close with a normal code 1000, so the page can't tell from the code
  alone). `data-testid`s are name tags for robots: tests find "the Start button" by a name that does not change when
  the design does; the system tests drive a real Chromium with a fake microphone that plays a recorded WAV — E11
  shows them in full. The M4 card: this scene and S03 are deliverable 2a; everything is done except the 60–90 s
  real-voice recording (E12); these states are what the TF will click in the M4 demo.
- TOY: `app.js:23-32` (`setStatus` and the four pill texts), `:33` (`showError` sets `sawError`), `:185-228`
  (`startCall`), `:217` (`onerror`), `:219-226` (`onclose` and its comment), `:170-179` (mute); `server.py:314-320` (the `SystemExit` comment, the fixed error text); the 18 names
  (`mock-badge, connection-pill, voice-status, lookup-indicator, start-call, mute-call, end-call, ask-input,
  ask-submit, ask-loading, error-box, sources-tab, transcript, sources-list, intake-fields` + `transcript-message,
  tool-call, source-item`); `tests/system/test_user_flows.py:27-53` and `:152-163`:
  ```python
  page.clock.install()
  page.route_web_socket("**/ws/voice", lambda ws: None)  # accepted, then silent
  …
  page.clock.fast_forward("00:21")
  expect(page.get_by_test_id("error-box")).to_contain_text("Could not connect to the voice provider")
  ```
  `tests/system/conftest.py` (`--use-file-for-fake-audio-capture=` the fixture WAV).
- TAG: READ IN CODE; TEAM NOTES (`docs/milestone4/team-tasks/2-frontend.md:722-747`, the agreed 18 names; the M4
  card from SEASON2 "What we hand in" row 2a); the count 15 + 3 MEASURED (grep); "a dropped bridge lands on `onerror`"
  INFERRED (PURPLE, settle: exercise 7).
- Quick check q5: "Your SSO login expired an hour ago. You press Start. Which RED arrow do you take?" — "Usually the
  `error` message ('Could not connect to the voice provider…'), because the bridge now catches `SystemExit`; if the
  line closes first, the close-before-`ready` arrow says the same."

### Part 2 · The bridge and Nova

**S07 · Brain vs phone line (~400 words, ≈ 180 s + 8 s ponder) — `s07_brain.py` · `BrainAndPhoneLines`.**
- SHOW: zoom through counter 3 into `web`: the bridge hands each incoming crate to one Python object. V-E3c builds: the
  brain's contents listed; the five plugs; four phone lines slide in under it with their own wire protocols written
  on them; the registry phone book and the lazy shelf. Labels read "provider (the docs say *backend*)". A two-column
  table (Nova vs fake) fades in under the diagram, with one GREY line beneath: "two more lines exist for comparisons:
  OpenAI Realtime, ElevenLabs" (`design.md:285` "for comparison"). Then the
  ribbon jumps back to 10-18: Conny's two commits as lane marks, and the 635 → 263 / 0 → 476 bars. Then-vs-now strip
  (RED): season 1 E4 "three tools · `nova_sonic` · Nova 2 · laptop mic" → "four tools · `careonex_voice` · Nova 2.5 ·
  browser over the bridge".
- SAY (intent): the voice package's shape in one picture: **one brain, many phone lines**. The brain (`VoiceSession`)
  owns everything that must be the same whichever model answers: the transcript, the list of tool calls, the audio
  queue, the barge-in flag, the intake rules, the language preference, how to close safely. A phone line (a
  "transport") only knows how to talk to one company's model; it must provide five things: start, open the audio,
  send audio, send a tool result, hang up. Python's "abstract base class" is the template that refuses to build a
  phone line missing a socket. The registry is a phone book of providers, looked up by name from
  `CAREONEX_VOICE_PROVIDER` (default `nova`); the module is imported only when its row is chosen, so the OpenAI SDK is
  never needed for a Nova call. Preflight: the laptop CLI checks credentials before dialling; the bridge skips it on
  purpose because SSO users have `~/.aws/config` but no `~/.aws/credentials` — the real check happens when Nova
  starts. Why several lines: the same prompt and tools on every model, so a comparison changes only the model (two
  comparison lines, OpenAI and ElevenLabs, said in one breath); and — the point for M4 — a **fake** one: the registry
  is *why* CI and a TF with no AWS account can click through the whole page, because only the phone line is swapped
  and everything above it (bridge, brain, tools, the real HTTP lookup to retrieve) stays real (ponder P3). "You built
  this split on 18 October." The mock guard: `CAREONEX_MOCK=1` with any provider but `fake` refuses to start.
- TOY: `voice/voice_session.py:1-4` (docstring "A backend subclasses VoiceSession and implements only the
  transport"), `:47`, `:55-74`, `:76-94` (the five `@abstractmethod`s); `voice/providers/__init__.py:1-3`
  ("Adding a model = one module that subclasses VoiceSession + one row here"), `:16`, `:19-28` (lazy
  `importlib.import_module`), `:40-50` (Nova preflight), `:53-65` (the registry), `:68-74`; `server.py:198-213`
  (`build_browser_session`, its docstring on preflight, the mock guard `:210-211`). Provider table (`app-voice` §3,
  each row READ IN CODE):

  | | Nova (default) | fake (mock mode, CI) |
  | --- | --- | --- |
  | line to the model | Bedrock bidirectional stream (one connection, both sides talk at once) | none: scripted in-process |
  | in / out rate | 16 kHz / 24 kHz | 16 kHz / 16 kHz |
  | "please run a tool" | `toolUse` | scripted, but the lookup is a **real** HTTP call to retrieve |
  | barge-in signal | `{ "interrupted" : true }` | — |

  (The OpenAI Realtime and ElevenLabs rows — WebSocket lines, `response.function_call_arguments.done` /
  `client_tool_call`, `input_audio_buffer.speech_started` / `interruption` — stay in `exercises.md` and `app-voice` §3.)
- TAG: READ IN CODE; the commit sizes MEASURED (`git show --numstat 191fb7e`); authorship READ IN CODE (`git log`).
- **Ponder P3** (8 s): "CI has no AWS credentials. How can a robot still click through a whole voice call?" — "The
  registry swaps in the fake phone line. Everything above it — the bridge, the brain, the tools, the real HTTP lookup
  to retrieve — stays real." (READ IN CODE `providers/__init__.py:53-65`, `server.py:210-211`, `fake.py:51-71`.)
- Quick check q6: "The browser always sends 16 kHz. What does the bridge do for OpenAI, which wants 24 kHz?" — "It
  resamples each frame first (`server.py:305-307`); for Nova and the fake it doesn't need to."

**S08 · Russian dolls: Nova's events (~450 words, ≈ 200 s) — `s08_brackets.py` · `EventBrackets`.**
- SHOW: V-C builds from the top. Before the first event, Stage 0: a WHITE badge (the SSO session from `~/.aws`, E0/E5
  chip) is copied into three env-var sticky notes — `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`,
  `AWS_SESSION_TOKEN` — because the streaming SDK (`aws_sdk_bedrock_runtime`, pinned below 0.2) reads nothing else
  (values never shown). A small GREY side card: "boto3 (Knowledge Base, E4) ≠ `aws_sdk_bedrock_runtime` (Nova
  stream)". The ORANGE line opens to
  `https://bedrock-runtime.us-east-1.amazonaws.com`, model `amazon.nova-2-5-sonic`. Then the events, each a WHITE
  envelope, each opening the real JSON (from `checks/nova_events.py`, MEASURED). The audio block stays open and
  `audioInput` envelopes start streaming in at 31 a second. On the right, Nova's replies: the USER transcript block,
  the SPECULATIVE assistant block with text then `audioOutput` crates, and one `toolUse` card that walks off through a
  door marked "E4". The frames close inside-out at the end. A size inset for quick check q7: one GREEN 1,024-byte
  crate → 1,368 characters of base64 → a 1,519-byte envelope.
- SAY (intent): the line to Nova is one long-lived, two-way stream of small JSON messages ("events"), like a radio
  protocol where every message says which conversation and which part it belongs to; the events nest like Russian
  dolls — a session holds a prompt, a prompt holds content blocks; we open the session with its settings
  (`maxTokens` 256 keeps replies short; endpointing MEDIUM sets how long a pause counts as "you're done"), declare
  the prompt (text and audio out, 24 kHz, voice `matthew`, the four tools), send the 7,944-character system prompt as
  one closed SYSTEM block, then open **one** USER audio block and never close it until hang-up; every 32 ms frame
  becomes an `audioInput` event, its bytes written as base64 text so they fit in JSON; Nova answers on the same line —
  what it heard you say, what it is about to say (we record only the SPECULATIVE copy, so the bubble appears as the
  voice starts), the audio itself, and sometimes "please run a tool" (E4). Our code does not do speech recognition,
  reasoning or speech: Nova does all three; we move bytes and keep rules. Why a different AWS library: boto3, the
  usual AWS Python library Conny used for the Knowledge Base, sends a request and reads the reply (even a streamed
  one), but cannot keep *sending* while Nova talks back; Nova Sonic needs a line both sides talk on at once, so AWS
  ships a separate, still-experimental package (`aws_sdk_bedrock_runtime`, pinned `<0.2.0`, `pyproject.toml:8`;
  INFERRED about boto3's limits, settle: the Nova Sonic developer guide). Stage 0 quirk, said simply: the SDK only
  reads keys from environment variables, so a short credentials module (`credentials.py`, 83 lines) copies them there (env, then
  `~/.aws/credentials`, then the SSO profile; an expired SSO session raises "Run: aws sso login …").
- TOY (MEASURED output of the real builders):
  ```json
  {"event": {"sessionStart": {"inferenceConfiguration": {"maxTokens": 256, "topP": 0.9, "temperature": 0.7},
             "turnDetectionConfiguration": {"endpointingSensitivity": "MEDIUM"}}}}
  {"event": {"promptStart": {"promptName": "<prompt-uuid>", "textOutputConfiguration": {"mediaType": "text/plain"},
             "audioOutputConfiguration": {"mediaType": "audio/lpcm", "sampleRateHertz": 24000, "sampleSizeBits": 16,
               "channelCount": 1, "voiceId": "matthew", "encoding": "base64", "audioType": "SPEECH"},
             "toolUseOutputConfiguration": {"mediaType": "application/json"},
             "toolConfiguration": {"tools": ["<toolSpec lookup_program_info>", "<toolSpec intake_next_question>",
                                             "<toolSpec save_intake>", "<toolSpec set_conversation_language>"]}}}}
  {"event": {"contentStart": {"promptName": "<prompt-uuid>", "contentName": "<audio-uuid>", "type": "AUDIO",
             "interactive": true, "role": "USER", "audioInputConfiguration": {"mediaType": "audio/lpcm",
             "sampleRateHertz": 16000, "sampleSizeBits": 16, "channelCount": 1, "audioType": "SPEECH",
             "encoding": "base64"}}}}
  ```
  Code: `voice/providers/nova_sonic/events.py:15-31, 34-52, 112-133, 136-147, 150-168`; `session.py:61-67`
  (endpoint), `:79-98` (`start()`: the opening sequence), `:100-107` (`start_audio`, `send_audio` with
  `base64.b64encode`), `:109-156` (what comes back; SPECULATIVE `:120-127`), `:52-54` (three UUIDs);
  `nova_sonic/config.py:8, 10, 13-14, 17`; `credentials.py:1-3, 71-83`.
- TAG: READ IN CODE; the JSON and sizes MEASURED (no stream opened); Nova's reply event names READ IN CODE from what
  our reader handles — CAPTURED LIVE only after capture A9 (until then a small PURPLE note: "event names as our
  reader expects them; not yet watched live").
- Quick check q7: "1,024 bytes of your voice go into the WebSocket. How many bytes come out of `web` toward Nova?" —
  "About 1,519: base64 makes the bytes a third bigger, and the JSON wrapper adds the rest. About 47 KB a second
  instead of 32."
- Quick check q8: "Does Nova ever see our WebSocket, or our browser?" — "No. Nova sees one stream from the `web`
  container; the browser's line ends at the bridge."

**S09 · Two loops and a poll (~400 words, ≈ 180 s + 8 s ponder) — `s09_two_loops.py` · `TwoLoopsAndAPoll`.**
- SHOW: V-E3d. First the receive loop (the main lane): each incoming crate is checked — not empty, at most 65,536
  bytes, an even number of bytes — then handed to `session.send_audio`; a `stop` note ends the loop. Then the two
  background tasks appear above it. `stream_speech` carries crates from `audio_queue` the moment they drop in;
  `stream_updates` sweeps the whiteboard every 0.12 s. Then the Nova reader lane below, filling the hatch and the
  whiteboard. The turnstile (`asyncio.Lock`). The polling-window beat (ponder P4). Then the **real mock timeline** animates with the measured timestamps: ready 0.02 s; caller frames
  flowing; at 0.63 s one sweep carries the user transcript *and* `tool running`; at 0.92 s six beep crates go out; at
  0.99 s the next sweep carries the assistant transcript and `tool finished`. A label: "audio didn't wait for the
  lighthouse". Finally, the arrow that is *not* there: no line from the voice package to the WebSocket.
- SAY (intent): four tasks share one thread ("here, one worker juggles everything": asyncio, one cook watching several
  pots), plus a short-lived task per tool call. Three are the bridge's: it listens for your frames, it pushes Nova's
  audio out the moment it arrives (waiting at most 0.07 s each time, so it can also notice a barge-in), and it checks
  for news on a timer. The fourth is the voice package's own **Nova reader**, started in `start()`: it reads each
  event Nova sends, decodes `audioOutput` from base64 into the `audio_queue`, appends transcripts, and starts tool
  tasks. So the causal chain is: Nova sends `audioOutput` → the reader puts bytes on the queue → `stream_speech`
  forwards a crate. The voice package never calls the bridge — it only appends to Python lists (`transcripts`,
  `tool_calls`) and puts crates on a queue, and the bridge **polls** those lists; that is why the same voice code runs in the laptop CLI, the smoke test and the browser without knowing what
  a WebSocket is; a poll can miss the middle of a story (ponder P4), which is why the page creates a tool line on
  *whichever* update arrives first, and why the fake pauses 0.4 s inside its lookup (M4 fix `523571f`); the lock makes
  sure a JSON note and an audio frame are never written into the socket at the same moment; what `intake_state`
  carries (only four fields the brain has *validated*, never the phone number — E4 explains the rules). Born-on: the
  0.12 s poll and the two loops were in Marco's first bridge on 10-19.
- TOY: `server.py:225-235` (lock, `send`, `send_pcm`), `:248-259` (`stream_speech`, `timeout=0.07`), `:261-293`
  (`stream_updates`; `:266-269` transcripts, `:270-281` tool states, `:282-289` intake comment "model-proposed tool
  inputs are not verified user statements", `:290-292` the stopped-provider check, `:293` `await asyncio.sleep(0.12)`),
  `:295-311` (the receive loop; `:302` the frame rule); `app.js:58-74` (comment "a fast lookup can finish between two
  polls … the page only ever sees status 'finished'"); `voice/providers/fake.py:22` (`LOOKUP_PAUSE_S = 0.4  # the bridge
  polls every 0.12 s …`); `voice/voice_session.py:96-102, 121-130` (only appends); `nova_sonic/session.py:98`
  (`self._response_task = asyncio.create_task(self._process_responses())`), `:109-151` (the reader). The measured log:
  ```text
   0.626s <- {"type": "transcript", "role": "user", "text": "What is the income limit for MLTSS in New Jersey?"}
   0.626s <- {"type": "tool", "id": "fake-lookup-1", "name": "lookup_program_info", "status": "running", …}
   0.921s <- binary 3200 bytes (audio #1)   … six frames …
   0.986s <- {"type": "transcript", "role": "assistant", "text": "Mock mode: I found 5 passages. …"}
   0.986s <- {"type": "tool", …, "status": "finished", …, "result_sent": true}
  ```
- TAG: READ IN CODE; the timeline MEASURED (two runs, same order; capture L2 repeats it in the browser).
- **Ponder P4** (8 s): "A lookup starts and finishes between two polls. What does the page see?" — "Only `finished`.
  That's why a tool's line is created by whichever update arrives first."
- Quick check q9: "In a real Nova call, will the source cards beat the voice?" — "Often yes. In mock mode the fake
  plays its beep right after the lookup, with no model in between. A real Nova must first *receive* the tool result
  and then generate speech, so the bridge's next 0.12 s sweep usually shows the sources first — E4 opens on exactly
  that, calling back to this timeline." (INFERRED until capture A9; E4's hook references this S09 timeline.)

**S10 · Talking over each other (~350 words, ≈ 160 s + 8 s ponder) — `s10_barge_in.py` · `BargeIn`.**
- SHOW: V-E3e, hop by hop, over the V-B lower belt S05 already filled (several seconds of reply crates queued in
  `web` and scheduled in the browser's clock ruler); each hop gets its own beat and code line. Last beat, one small
  side-by-side card: the browser's `echoCancellation: true` vs the laptop CLI's own `EchoGate()` (built only in
  `DuplexAudio`); "the k = 0.03 story: exercises.md".
- SAY (intent): callers interrupt, and an interruption has to be handled at both ends; Nova notices you talking while
  it speaks and stops generating on its side, then says so on the stream; but audio it already made is ahead of you —
  generation is faster than real time, so seconds of reply sit in the queue in `web` and in the browser's schedule; so
  our side must throw them away in two places. Spend the time on the four hops: ① Nova's server-side detection (the
  USER audio block never closed, so Nova is always listening); ② the two signals it may send (the `{ "interrupted" :
  true }` text marker or a `contentEnd` with `stopReason: INTERRUPTED`) and the Nova reader turning either into
  `handle_barge_in()`; ③ the brain's flag, seen by `stream_speech` within its 0.07 s wait, which drains `audio_queue`
  and sends `{"type":"interrupt"}` under the lock; ④ `clearPlayback()` stopping every buffer already laid on the
  clock ruler and resetting `playbackAt`, so the next reply starts fresh with its 55 ms lead. One sentence only on the
  CLI: "the laptop CLI has no browser echo cancellation, so it has its own echo gate (exercises.md tells the k = 0.03
  story)". One unit test pins the queue drain.
- TOY: `voice/providers/nova_sonic/config.py:19-20` (`INTERRUPTED_MARKER = '{ "interrupted" : true }'`);
  `session.py:131-134, 143-146` (both signals → `handle_barge_in()`); `voice/voice_session.py:104-113`
  (`barge_in = True`, `drain_audio_queue`); `server.py:250-254`; `app.js:132, 214` (`clearPlayback`); `README.md:457`
  ("Sonic detects speech while generating and stops on the server … the client stops the speaker and drains the
  playback queue, because generation is faster than playback"); `voice/audio.py:162` (the only `EchoGate()`, in the
  CLI's `DuplexAudio`); test `src/voice/tests/test_barge_in.py:27` (`test_interrupted_text_clears_queued_playback`).
  The echo-gate details (`audio.py:25-30, 76-79, 101-102`; `test_echo_gate.py`) move to exercise 9.
- TAG: READ IN CODE; TEAM NOTES (README:457); "the browser doesn't need the gate" INFERRED (only `DuplexAudio` builds
  one; settle: a real call on laptop speakers, capture A9 option).
- **Ponder P5** (8 s): "On a barge-in, who stops the speech — Nova or us?" — "Both. Nova stops *making* it; we throw
  away what it already made: once in the bridge, once in the browser."
- Quick check q10: "You mute the mic. Does Nova still receive frames?" — "Probably yes: a muted track feeds the worklet
  silence, so zero-filled frames keep flowing (INFERRED; capture L2b counts them)."

**S11 · Ending a call, and the 8-minute wall (~300 words, ≈ 135 s) — `s11_ending.py` · `EndingACall`.**
- SHOW: the "End call" button pressed; the hang-up sequence as three lanes. Page: `{"type":"stop"}`, close the socket,
  stop the mic tracks, close the AudioContext, pill "Ready" / "Conversation ended". Bridge: leave the receive loop,
  cancel both loops, `await session.close()`. Brain: a WHITE clock with **4 s** — "any tool still running may finish"
  (an intake save in flight lands as a GREEN file just in time); then the phone line hangs up from the inside out:
  `contentEnd` (audio) → `promptEnd` → `sessionEnd` → close (the V-C frames closing). Then the wall: a timeline to 8
  minutes with a PURPLE dashed wall at "~8 min, TEAM NOTES". Before it, GOLD coins ticking at the input rate
  (silence billed). At the wall, the INFERRED path drawn dashed PURPLE: Bedrock ends the stream → our reader prints
  "Error reading Sonic stream" and stops → the next sweep of `stream_updates` sees the reader done → `error` "The voice
  service stopped. Check the server terminal." → the page's RED exit. A box: "No timer, no reconnect, no renewal in
  our code."
- SAY (intent): ending is a small protocol too, and its one subtle rule is kindness to data: if the caller hangs up a
  second after confirming their callback number, the save is still running, so `close()` waits up to four seconds for
  running tools before hanging up; then the brackets close in reverse order. The 8-minute wall: the team's notes say a
  Nova session lasts about eight minutes and that a forgotten open stream costs under 20 cents; nothing in our code
  handles the cap; what *probably* happens is the dashed path, which reuses the "voice service stopped" message; the
  check that settles it is one long, silent, real call (capture A9b, under $0.20). The closing tag of Part 2: every
  message is now accounted for.
- TOY: `app.js:164-169` (`endCall`), `:147-157` (`stopMedia`); `server.py:323-336` (the `finally`), `:290-292`;
  `voice/voice_session.py:288-309` (comment "A caller may press Enter immediately after confirming their number…",
  `timeout=4.0` at `:294`); `nova_sonic/session.py:155-156` (`print(f"Error reading Sonic stream: {exc}")`),
  `:164-174` (`_close_transport`); `README.md:457` "Sessions last up to about 8 minutes"; `TEAM_SETUP.md:659, 665`
  ("input is billed for the whole session, silence included"; "A forgotten stream (ends at the ~8-minute cap): under
  $0.20"); test `test_call_data_diagnostics.py::test_session_close_waits_for_started_save_tool`.
- TAG: READ IN CODE; TEAM NOTES (8 minutes, the cost); the behaviour at the wall INFERRED (PURPLE note: "settle: a
  real call left silent for 9 minutes; read the page and `docker compose logs web`"). The cost figures are written for
  "Nova 2 Sonic"; whether 2.5 is priced the same is not in the repo (INFERRED gap, said in one clause).
- Quick check q11: "You close the browser tab mid-call. Does the Nova stream stay open?" — "No: `beforeunload` closes
  the socket, the bridge's receive loop sees the disconnect, and the `finally` closes the session."

**S12 · Recap and test yourself (~300 words, ≈ 135 s) — `s12_recap.py` · `RecapTable`.**
- SHOW: V-A replays one whole mock call in 20 seconds with every message riding its line; then the **"who decides"
  card**, four columns (taken from S03–S11; ~60 words of narration):

  | the page | the bridge | the voice package | Nova |
  | --- | --- | --- | --- |
  | when to send a frame (the four lamps); when to give up (20 s); playback timing (55 ms lead, back to back); which state to show | who may connect (`Origin`, E1); which frames are valid; how often to look for news (0.12 s); what error text the browser sees | which provider; the prompt and the tools; the intake rules; waiting up to 4 s for tools on close | when you've finished speaking (endpointing); what to say; when to call a tool; when you interrupted |

  Then V-Q, E4's **journey strip**, with the stages this episode covered lit and the rest ghosted with an "E4" chip:
  lit 1–8 (Start and the mic → `/ws/voice` and `Origin` → session and Nova stream opened → `ready` → frames → base64
  `audioInput` → your transcript → `toolUse`), ghosted 9–17 (the tool, retrieve, Bedrock, the way back: E4), lit 18
  (Nova speaks → queue → binary frames → speaker; S05, S09) and 19 (end; S11). E4 then completes the same strip, so no
  new kit. Then the **message table**
  fills in row by row (below), each row with its arrow direction and the page's reaction icon; then V-R's three
  conversations as the final picture, with "E4: the thin arrow" lit. Test-yourself card (no narration beyond reading
  the first question). Clean final frame: the table.

  | direction | message | what it carries | page reaction |
  | --- | --- | --- | --- |
  | page → bridge | binary | 1,024 bytes = 512 samples of 16 kHz PCM16, ~31 a second, silence included | — |
  | page → bridge | `stop` | `{"type":"stop"}` | — (the page is hanging up) |
  | bridge → page | `status` | "Connecting to the voice agent…" | amber pill |
  | bridge → page | `ready` | `provider`, `knowledge_mode`, `input_sample_rate`, `output_sample_rate` | stop the 20 s timer; set the playback rate; "I'm listening" |
  | bridge → page | binary | Nova's reply, PCM16 at 24 kHz (fake: 16 kHz) | schedule back to back, 55 ms lead |
  | bridge → page | `transcript` | `role` (`user`/`assistant`), `text` | a chat bubble |
  | bridge → page | `tool` | `id`, `name`, `status` (`running`/`finished`), `input`, `result`, `result_sent` | a tool line, the lookup spinner, source cards (E4) |
  | bridge → page | `intake_state` | up to four *validated* fields | "What I've shared" |
  | bridge → page | `interrupt` | — | stop all scheduled audio |
  | bridge → page | `error` | a fixed sentence, never the exception | error box, end the call |

- SAY (intent): who decides what, one column at a time (the card); the stages so far, read off the strip; the
  journey in one breath — numbers from the mic, crates on a held line, a bridge that forwards and polls, a brain with
  interchangeable phone lines, Russian-doll events to Nova and back; the voice agent is a library in `web`; next
  episode, stages 9–17, the moment Nova says "let me check". (The who-decides card's ~60 words come out of the
  one-breath recap, so S12 stays at ~300.)
- TOY: `design.md` §7.3 message table (the team's version; agrees with the code except "holds back") and the code
  lines already cited.
- TAG: READ IN CODE; TEAM NOTES (design.md); the strip's stage list from the E4 brief S13 (`app-web` §11).

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 WhereIsTheAgent | 250 | S07 BrainAndPhoneLines | 400 |
| S02 ThreeCounters | 350 | S08 EventBrackets | 450 |
| S03 PageLoads | 300 | S09 TwoLoopsAndAPoll | 400 |
| S04 MicToNumbers | 450 | S10 BargeIn | 350 |
| S05 OpeningTheLine | 400 | S11 EndingACall | 300 |
| S06 PageStates | 350 | S12 RecapTable | 300 |
| **Part 1** | **2,100** | **Part 2** | **2,200** |

Total ≈ **4,300 words** ≈ 24.7 narration minutes at 174 wpm → ≈ 32 minutes final (diagrams, captures, five 8-second
ponder timers). Part 1 ≈ 16 min, Part 2 ≈ 16.5 min. If the script runs long, trim in this order: S03's "real
`just up`" split-screen (keep one line), S07's then-vs-now strip (move to exercises), S11's tab-close quick check,
S06's robot clicks (keep only the 20-second time travel). **Never trim** S04's conveyor, S05's `ready` contract, S08's
brackets or S09's polling window: they are the episode.

## Pause-and-ponder moments

Five timed ponders (8 s, YELLOW timer, quiz style; the AC215 density Conny confirmed, 3–5 per ~30 min) plus eleven
untimed quick checks (a question on screen ~3 s, answered in the next sentence), so a question arrives about every 2
minutes (`AGENTS.md` gate 3), the same 5 + quick-check pattern as E1.

| # | scene (≈ final time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| q1 | S01 (≈ 1:40) | quick | "If `web` stops, does the voice agent keep running?" | No. It is inside `web`. |
| q2 | S02 (≈ 4:20) | quick | "Which counter does the page visit first?" | `GET /`: it needs the page itself. |
| q3 | S03 (≈ 6:30) | quick | "Does loading the page cost anything on AWS?" | No: `/api/status` only knocks on retrieve's door. |
| **P1** | S04 (≈ 9:40) | timed | "You stop talking.\nHow many bytes a second leave your laptop?" | Still about 32 KB. Silence is streamed — that's how Nova hears you stopped — and input is billed for the whole session. |
| **P2** | S05 (≈ 12:00) | timed | "The page hard-codes 24,000 and you run `just demo`.\nWhat does the beep sound like?" | Faster and higher: 16 kHz audio played at 24 kHz, 0.4 s instead of 0.6 s, about seven semitones up. That's why `ready` carries the rate. |
| q4 | S05 (≈ 12:40) | quick | "What does the page do with `knowledge_mode` from `ready`?" | Nothing: the `ready` handler uses only the provider name and the output rate. |
| q5 | S06 (≈ 15:00) | quick | "Your SSO login expired. You press Start. Which RED arrow?" | The `error` message (the bridge catches `SystemExit`), or close-before-`ready`. |
| **P3** | S07 (≈ 18:20) | timed | "CI has no AWS credentials.\nHow can a robot still click through a whole voice call?" | The registry swaps in the fake phone line; the bridge, brain, tools and the real HTTP lookup stay real. |
| q6 | S07 (≈ 18:50) | quick | "The browser sends 16 kHz. What happens for OpenAI (24 kHz)?" | The bridge resamples each frame first. |
| q7 | S08 (≈ 21:30) | quick | "1,024 bytes go into the WebSocket. How many leave `web` for Nova?" | About 1,519: base64 adds a third, JSON the rest — ~47 KB/s instead of 32. |
| q8 | S08 (≈ 22:00) | quick | "Does Nova ever see our browser?" | No. One stream from `web`; the browser's line ends at the bridge. |
| **P4** | S09 (≈ 24:50) | timed | "A lookup starts and finishes between two polls.\nWhat does the page see?" | Only `finished` — so lines are created on the first update. |
| q9 | S09 (≈ 25:30) | quick | "In a real call, do source cards beat the voice?" | Usually: a real Nova must receive the tool result and then generate speech; the mock beep has no model in between (INFERRED until A9; E4's hook). |
| **P5** | S10 (≈ 27:40) | timed | "On a barge-in, who stops the speech —\nNova or us?" | Both: Nova stops making it; we throw away what's already made, in the bridge and in the browser. |
| q10 | S10 (≈ 28:10) | quick | "You mute. Does Nova still get frames?" | Probably yes, silent ones (INFERRED; capture L2b). |
| q11 | S11 (≈ 30:00) | quick | "You close the tab mid-call. Does the Nova stream stay open?" | No: the socket closes, the bridge's `finally` hangs up. |

(Ponders are numbered by order of appearance. Against the season plan's E3 list: P1, P4 (was 3) and P5 (was 4) are
the plan's; P2 replaces the plan's `Origin` ponder, which E1 already asks; P3 is new; the base64 size question is a
quick check. Open question 8 asks for the plan to follow.)

## Recap: "Test yourself" (S12; answers in `exercises.md`)

1. Where does the voice agent run during `just up`, and which two lines of configuration put it there?
2. Name the bridge's three counters (routes behind door 8765) and say which one stays open for the whole call.
3. Starting from a 48 kHz microphone, compute the size and duration of one frame, and the bytes per second sent up.
4. What does `ready` tell the page that it could not safely assume, and what would go wrong without it?
5. Write the order of Nova's events from `sessionStart` to the first `audioInput`. Which block stays open?
6. The voice package never sends a WebSocket message. How does the page learn about a new transcript line?
7. Barge-in: name the four hops, and the two places our code throws audio away.
8. Who decides when you've finished speaking, and who decides how often the page hears about a new transcript line?

## Exercises (for `exercises.md`; on her laptop, exact commands)

All free unless marked. Run from the repo root of a clone of `milestone4`. Use **mock mode** (`just demo`) unless an
exercise says otherwise: no AWS login, no cost. Stop everything with `just down`. The two helper scripts live next to
this brief in `checks/`; copy them into the running `web` container, which already has Python and the `websockets`
library (from `uvicorn[standard]`).

1. **Find the voice agent (free).**
   ```bash
   just demo
   docker compose ps --format '{{.Service}}  {{.Status}}'          # two rows: retrieve, web
   docker compose config --services                                 # the default services
   docker compose --profile smoke config --services                 # now voice-smoke appears too
   docker compose exec web python -c "import careonex_voice, server; print(careonex_voice.__file__)"
   grep -n 'careonex-voice' src/web/pyproject.toml
   ```
   Expect a path under `/app/voice/careonex_voice/`. Question: if you edit one line in `src/voice`, which image must
   be rebuilt for the browser call to see it?
2. **Count the frontend (free, offline, no Docker).**
   ```bash
   wc -l src/web/index.html src/web/static/app.js src/web/static/mic-worklet.js src/web/static/style.css src/web/server.py
   find src/voice/careonex_voice -name '*.py' | xargs cat | wc -l
   ls src/web; ls src/web/static
   grep -o 'data-testid="[^"]*"' src/web/index.html | sort -u | wc -l
   ```
   Expect 87, 317, 37, 51, 343; 3,403; no `package.json`; 15 (+3 made by `app.js`). Which of these files run in the
   browser and which in the container?
   In the open page's DevTools console, `document.querySelectorAll('[data-testid]').length` gives 15 on a fresh page
   (the team's own check, `docs/milestone4/team-tasks/2-frontend.md:746-747`); start a mock call and run it again.
3. **The audio arithmetic, by hand, then checked.** On paper: frame duration, frames per second, bytes per second up
   (16 kHz) and down (24 kHz), and how many seconds of audio 500,000 bytes is. Then:
   ```bash
   python3 -c "print(512/16000, 16000/512, 16000*2, 24000*2, 500000/(16000*2))"
   python3 -c "import math; print(12*math.log2(24000/16000))"   # semitones lower if 24 kHz is played at 16 kHz
   ```
4. **Watch the wire (free).** Open `http://localhost:8765`, DevTools → Network → filter "WS" → click `/ws/voice` →
   Messages. Press Start, wait for the beep, press End. Write down: the first two text messages; the length of the
   upward binary frames (expect 1,024); the length of the downward ones (expect 3,200: the fake's 0.1 s at 16 kHz);
   which arrived first, the beep or `tool` `finished`. Then the same from a script:
   ```bash
   docker compose cp <brief-folder>/checks/ws_mock_call.py web:/tmp/ws_mock_call.py
   docker compose exec web python /tmp/ws_mock_call.py
   ```
   Compare its timestamps with S09's timeline. (This is capture L2.)
5. **The bouncer at counter 3 (free; E1's exercise, repeated here for completeness).**
   ```bash
   curl -si -m 3 localhost:8765/ws/voice -H 'Connection: Upgrade' -H 'Upgrade: websocket' \
        -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==' \
        -H 'Origin: https://evil.example' | head -3
   docker compose exec web python /tmp/ws_mock_call.py https://evil.example 2>&1 | tail -1
   docker compose logs web | grep -E 'ws/voice|rejected' | tail -4
   ```
   Expect `HTTP/1.1 403 Forbidden` and "server rejected WebSocket connection: HTTP 403". The code says
   `close(code=1008)`: why does the wire say 403? (Hint: is there a WebSocket yet when the bridge refuses?) This is
   capture L7.
6. **Read Nova's brackets without calling Nova (free).**
   ```bash
   docker compose cp <brief-folder>/checks/nova_events.py web:/tmp/nova_events.py
   docker compose exec web python /tmp/nova_events.py
   ```
   It builds the events with the real code and prints them; it never opens a stream. Find `maxTokens`, the voice, the
   two sample rates, the four tool names and the size of one `audioInput` event. Which event is *missing* from the
   list compared with a real call? (`textInput` with the prompt — printed only as its length — and everything Nova
   sends back.)
7. **Make the page take a RED exit (free).** During a mock call: `docker compose stop web`. What does the page say,
   and which handler produced it: `onerror` (`app.js:217`, "The local voice server is unavailable…") or `onclose`
   (`app.js:219-226`, "The call was interrupted")? Then repeat with `docker compose kill web` (no graceful shutdown):
   same handler? (This settles S06's INFERRED note.) `docker compose start web`, reload, and try again
   with the microphone blocked in the site settings: which message now?
8. **(Optional, costs a few cents; needs `aws sso login --profile careonex-team`.)** One real call:
   ```bash
   just up
   # open http://localhost:8765, ask "What is the income limit for MLTSS in New Jersey?", then talk over the answer
   docker compose logs web | grep -E 'User:|Assistant:|Tool:|Barge-in' | tail -20
   just down
   ```
   In DevTools check `ready.output_sample_rate` is 24000 and look for an `interrupt` message when you talked over
   it. Use only synthetic content (never a real name or phone number). Nova bills input for the whole session, so
   end the call when done (five minutes ≈ $0.06–0.08, TEAM NOTES).
9. **The laptop CLI's echo gate (free, offline).** The browser has `echoCancellation: true`; the laptop
   CLI does not, so `voice/audio.py` builds its own gate. Read `src/voice/careonex_voice/audio.py:25-30` (the knobs:
   `1.8`, `250`, hold `10` chunks ≈ 320 ms), `:65-128` (the bar `max(250, 1.8 × k × loudest output in the last 0.3 s)`)
   and the comment at `:76-79` ("a live run drifted to k=0.03 and the assistant started hearing itself again"); then
   run `cd src/voice && uv run pytest -q tests/test_echo_gate.py`. Question: why did tracking a slowly fading peak
   fix the drift that an average caused?

## Needs a live capture (Conny runs these; local, free unless marked)

Raw output goes to `references-private/` (git-ignored); only redacted copies are committed, tagged CAPTURED LIVE with
the date. Every capture is optional: without it the scene uses the MEASURED scratch-run output or an `illustration`
panel. The browser's DevTools are never screenshotted for publication; the panes are redrawn with the copied values.

| Task | Scene | What to run | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **L8** (new) | S01 | exercise 1 | the two `ps` rows; the `config --services` lists with and without `--profile smoke`; the `careonex_voice.__file__` path | your shell prompt (user, host); nothing else expected |
| **L2** (season list; the most valuable) | S05, S09, S12 | exercise 4, both the DevTools Messages pane and the script | the message sequence with timestamps; binary sizes 1,024 up / 3,200 down; `AudioContext.sampleRate` (DevTools console: `new AudioContext().sampleRate`) to settle "48 kHz on your Mac" | none expected; crop browser extensions, bookmarks and other tabs from any redraw reference |
| **L2b** (new) | S10 (q9) | during a mock call press "Mute mic" for 5 s; count upward frames in the Messages pane before/during/after | whether frames keep flowing while muted (settles the INFERRED "silent frames") | none |
| **L7** (season list; E1's capture) | S05 chip only | exercise 5 | `403 Forbidden` vs `101`; the two `docker compose logs web` lines | none |
| **L9** (new) | S06 | `just test-system` against `just demo` (installs Chromium on first run) | the `-rs` summary line and the names of the 11 tests; time taken for the 20 s test | none |
| **A9** (season list, **a few cents**) | S08, S10 | exercise 8 | `ready` with `"provider":"nova"`, `"output_sample_rate":24000`; the `User:/Assistant:/Tool:` log lines; one `Barge-in: Sonic stopped speaking.` line; `interrupt` in DevTools | check for anything personal (should be none with synthetic questions); never paste `knowledge_base_id` from a tool result (E4's rule); crop the page's source-card URLs only if they reveal a bucket name |
| **A9b** (new, optional, **< $0.20**) | S11 | `just up`, start a call, say one sentence, mute, wait 9 minutes without ending; note the clock time of the page's message | what the page shows near 8 minutes; `docker compose logs web | grep -E 'Error reading Sonic stream|bridge failed'` | AWS exception text can contain ARNs with the account id: copy only the exception *class name* and the first clause, replace any 12-digit number with `<TEAM_ACCOUNT_ID>` |

**Never run for this episode:** `just ui-cloud`, `just smoke-cloud`, anything that reads a secret
(`get-secret-value`), or any `aws` command beyond the SSO login that `just up` itself needs.

## Glossary of new terms (one intuitive sentence each)

- **Frontend**: the part that runs in your browser — here `index.html`, `app.js` and the audio worklet; the shop counter.
- **Backend** (three meanings, S03): in web-dev talk, everything behind the browser — the bridge and the voice
  package in `web`, and behind them retrieve and AWS (the kitchen); in the team's docs, a voice *provider* (Nova,
  OpenAI Realtime, ElevenLabs), which this episode calls a phone line; in Conny's question, the retrieve service (E4).
- **Bridge (web bridge)**: our small FastAPI server whose job is to connect the browser to the voice agent; a
  switchboard operator plugging one line into another.
- **Library vs service (microservice)**: a library is code another program imports and runs inside itself; a service
  is its own running program you reach over the network. The voice agent is a library; retrieve and web are our two
  microservices.
- **The laptop CLI**: `uv run careonex-voice` — the voice library run straight from a terminal with the laptop's mic
  and speakers (PyAudio), no browser and no bridge; how the team called Nova before the page existed.
- **`editable = true`**: install the package as a link to its folder, so edits show up without reinstalling.
- **Path dependency**: "install this package from that folder next door" — how `web` gets `careonex-voice` without
  publishing it anywhere.
- **Build context**: the folder Docker may see while building an image; anything outside it doesn't exist for the build.
- **Static files**: files sent exactly as stored (HTML, JS, CSS, images), not computed per request.
- **`Cache-Control: no-store`**: a note to the browser: "never reuse an old copy of this page".
- **Text frame / binary frame**: the two kinds of WebSocket message; ours are JSON notes and raw sound.
- **Handshake (`101 Switching Protocols`)**: a WebSocket starts as an ordinary HTTP request asking to become a phone
  line; 101 means "yes", 403 means "no, and there will be no line".
- **Sample rate**: how many sound measurements per second (16 kHz up, 24 kHz down); frames per second for sound.
- **PCM16 (LPCM)**: raw sound stored as signed 16-bit whole numbers, −32,768 to 32,767; a spreadsheet of loudness.
- **Mono / little-endian**: one channel; and the agreed byte order (low byte first), like agreeing on DD/MM vs MM/DD.
- **Resampling**: re-measuring a sound at a different rate, like re-timing a flipbook.
- **Linear interpolation**: drawing a straight line between two known points and reading a value off it in between;
  our worklet needs it only when the mic rate is not a multiple of 16 kHz (44.1 kHz yes, 48 kHz no).
- **Thread**: one worker inside a program; the browser gives sound its own worker (the audio thread) so the page
  can't stutter it, while Python's asyncio has one worker juggling everything (S09).
- **AudioWorklet**: a tiny program running on the browser's audio thread that sees every sample; a worker on the belt.
- **Render quantum**: the browser's fixed tray of 128 samples handed to the worklet at a time.
- **Transferable (zero-copy)**: handing a block of memory to another thread instead of copying it; passing the crate,
  not a photocopy.
- **`bufferedAmount` / backpressure**: how many bytes are still waiting to leave the socket; what to do when the
  receiver can't keep up (we drop).
- **AudioBuffer / AudioContext clock**: a ready-to-play chunk of sound / the browser's audio timeline on which chunks
  are scheduled.
- **Contract (`ready`)**: a message whose fields both sides rely on, so nothing has to be assumed.
- **State machine**: code that is always in exactly one named state and moves only on defined events.
- **`data-testid`**: a name tag on a page element for test robots, stable when the design changes.
- **Playwright / fake microphone**: a tool that drives a real browser in tests; Chromium can "hear" a WAV file
  instead of a real mic.
- **Abstract base class**: a template that says "every subclass must provide these methods" and refuses to build one
  that doesn't.
- **Transport (phone line)**: the provider-specific code that talks to one company's model; `VoiceSession` is the brain.
- **Registry / lazy import**: a name → class phone book; the class's module is loaded only when its name is chosen.
- **Preflight**: a quick credentials check before dialling, so you get a clear message instead of a crash.
- **Speech-to-speech model**: one model that hears audio and answers in audio (Nova Sonic) — recognition, reasoning
  and voice in one.
- **Bidirectional stream**: one connection on which both sides send whenever they like, for the whole call.
- **HTTP/2**: the newer HTTP that lets many messages share one open connection, in both directions; what the Nova
  stream rides on (`app-web` §11 network map, INFERRED from the SDK).
- **`aws_sdk_bedrock_runtime`**: AWS's separate, still-experimental Python package for Bedrock's two-way streams; not
  boto3; reads credentials only from environment variables.
- **Event**: one small JSON message on that stream, like one sentence in a radio protocol.
- **session / prompt / content (brackets)**: Nova's nesting — a call holds a prompt, a prompt holds content blocks.
- **Base64**: writing bytes as plain text characters so they fit in JSON; costs a third more space.
- **Endpointing (turn detection)**: deciding from a pause that you've finished speaking (HIGH / MEDIUM / LOW).
- **`maxTokens`**: a cap on how much the model may say in one reply; 256 keeps answers short.
- **SPECULATIVE vs FINAL text**: Nova's "what I'm about to say" vs "what I said"; we record the first.
- **asyncio task**: a piece of work that runs alongside others on one thread; one cook, several pots.
- **Polling**: checking a shared object on a timer instead of being told.
- **Lock**: a turnstile that lets only one writer through at a time.
- **Barge-in**: the caller talking over the assistant; the assistant must stop at once.
- **Echo / echo gate**: the assistant's voice leaking from the speaker into the mic / a bouncer that passes mic audio
  only when it's clearly louder than the expected echo.
- **RMS**: the average loudness of a chunk of audio.
- **Session cap (~8 minutes)**: the longest one Nova stream lasts, per the team's notes.

## Misconceptions to address

- **"The voice agent is a microservice / runs on AWS."** It is a library inside the `web` container on your laptop
  (S01). Only Nova (Bedrock) is on AWS; the M3 cloud deployment was retrieve only. (`app-voice` confusions; SEASON2 TF
  question 2.)
- **"`voice-smoke` is the voice agent."** It is a test runner that plays one WAV and exits; same code, different job.
- **"The page talks to Nova" / "Nova calls our server."** The page talks only to the bridge; the bridge's process
  holds the Nova stream; Nova never opens a connection to us, it only sends events down the line we opened.
- **"Our code does speech recognition."** Nova does recognition, reasoning and speech; we move bytes, keep a transcript
  Nova gives us, and enforce rules.
- **"The frontend is a React app."** Plain HTML and JavaScript: 441 hand-written lines (87 + 317 + the 37-line worklet), plus 51 of CSS; no build step.
  (But not "no JavaScript tooling": CI lints them with ESLint via `npx`, E11.)
- **"The WebSocket sends base64."** No: binary frames carry raw bytes; base64 appears only inside Nova's JSON events.
- **"Silence costs nothing."** The mic streams continuously; silence is sent and Nova bills input for the whole session.
- **"Muting stops the stream."** Probably not: a muted track gives silent frames (INFERRED; L2b).
- **"The bridge refuses foreign origins with WebSocket code 1008."** On the wire it is an HTTP 403 at the handshake
  (E1's misconception; E3 only points to it).
- **"Backpressure queues audio."** The page drops frames past 500 KB waiting.
- **"Barge-in is Nova's job."** Nova stops generating; we must drop what is already queued, in two places.
- **"The voice package pushes updates to the page."** It only appends to lists; the bridge polls every 0.12 s.
- **"The 0.12 s poll is slow, so audio is delayed by it."** Audio has its own loop and is sent as soon as it arrives
  (S09's measured timeline: the beep overtakes the note).
- **"`ready` is just a courtesy."** It is a contract: the output sample rate differs per provider.
- **"`knowledge_mode` in `ready` drives the page."** The `ready` handler ignores it; the provider line reads it from
  `/api/status` instead.
- **"There is a session renewal at 8 minutes."** There is none in our code (INFERRED behaviour, S11).
- **"It's Nova 2 Sonic"** (docstrings, compose comment). The default is Nova 2.5 Sonic.

## SOURCES (every on-screen fact)

`b75a300` = CareOneX `milestone4`. "scratch run" = the 2026-11-30 offline measurement described in the preamble
(scripts in `checks/`). `voice/…` = `src/voice/careonex_voice/…`.

| # | On-screen fact | Source | Tag |
| --- | --- | --- | --- |
| 1 | `just up` starts exactly `retrieve web` | `justfile:13-18` (`:15`) | READ IN CODE |
| 2 | Compose default = app; everything else behind profiles | `docker-compose.yml:1-5` | READ IN CODE |
| 3 | `voice-smoke`: profile `smoke`, "a test runner that exits; the live voice agent runs inside `web`" | `docker-compose.yml:112-131` | READ IN CODE |
| 4 | `web` built with context `./src`, `dockerfile: web/Dockerfile` | `docker-compose.yml:136-140` | READ IN CODE |
| 5 | `careonex-voice = { path = "../voice", editable = true }` and its comment | `src/web/pyproject.toml:7-16` | READ IN CODE |
| 6 | Dockerfile copies `voice` and `web`, one `uv sync` | `src/web/Dockerfile:2, 7-10` | READ IN CODE |
| 7 | `server.py` also puts `../voice` on `sys.path` | `src/web/server.py:23-28` | READ IN CODE |
| 8 | `voice` → `voice-smoke` rename, Conny, 11-26 | `git log -1 07349cc` | READ IN CODE |
| 9 | Line counts: index.html 87, app.js 317, mic-worklet.js 37, style.css 51, server.py 343, `careonex_voice` 3,403 | `wc -l` at `b75a300` | MEASURED |
| 10 | No React, no build step, no `package.json` in `src/web` | `ls src/web`; `grep -ril 'react\|vite' src/web` → nothing | MEASURED |
| 11 | Three counters (routes) and their decorators | `server.py:30-31, 37, 51, 167, 216` | READ IN CODE |
| 12 | `index.html` sent with `Cache-Control: no-store` | `server.py:37-39` | READ IN CODE |
| 13 | Page and bridge born 10-19 (Marco, 206-line `server.py`, 227-line `app.js`); moved to `src/web` same day (Nadir) | `git show --stat 9b258df`; `git log -1 804cb13`; `src/web/README.md:9` | READ IN CODE; TEAM NOTES |
| 14 | `/api/status` fields; probe "A configured URL is not evidence…"; 0.35 s TCP knock | `server.py:51-74` | READ IN CODE |
| 15 | The mock `/api/status` reply (JSON on screen) | scratch run `curl localhost:8765/api/status` | MEASURED |
| 16 | `PROVIDER_NAMES` incl. "Amazon Nova 2.5 Sonic", "Scripted fake (mock mode)" | `server.py:47-48` | READ IN CODE |
| 17 | `checkRetrieval()`: badge, provider line, "Knowledge search connected" | `app.js:258-272` | READ IN CODE |
| 18 | Mock badge text and title | `index.html:23` | READ IN CODE |
| 19 | Mock badge, ask in writing, error states: Conny, 11-26 | `git log -1 9604b41` | READ IN CODE |
| 20 | `/api/status` is web's health check | `docker-compose.yml:156-163` | READ IN CODE |
| 21 | CI refuses system tests unless mock | `.github/workflows/ci.yml:211`; `tests/system/conftest.py` (`_not_ready` if `mock` is not true) | READ IN CODE |
| 22 | `getUserMedia` constraints incl. `echoCancellation:true` | `app.js:117` | READ IN CODE |
| 23 | Worklet added; graph mic → worklet → gain 0 → destination | `app.js:118-126` | READ IN CODE |
| 24 | Gain-0 sink keeps the worklet running and you from hearing yourself | Web Audio behaviour | INFERRED (settle: spec / disconnect test) |
| 25 | `step = sampleRate/16000`; `Int16Array(512)`; interpolation; scaling ×32768 / ×32767; transfer | `mic-worklet.js:8-10, 19-23, 22, 24-29` | READ IN CODE |
| 26 | Worklet unchanged since 10-19 | `git diff 9b258df:web/static/mic-worklet.js b75a300:src/web/static/mic-worklet.js` (empty) | MEASURED |
| 27 | Send only if alive, ready, open and `bufferedAmount < 500000`; otherwise dropped | `app.js:127-130` | READ IN CODE |
| 28 | "holds frames back" | `docs/milestone4/design.md:626` | TEAM NOTES (erratum) |
| 29 | 32 ms, 31.25 frames/s, 32,000 B/s, ≈15.6 s for 500 KB, 12 quanta per frame at 48 kHz, 48,000 B/s down | arithmetic from 25, 27 and `nova_sonic/config.py:13-14` | MEASURED (arithmetic) |
| 30 | Mic default 48 kHz on a Mac | hardware-dependent | INFERRED (settle: L2 `AudioContext.sampleRate`) |
| 31 | Silence streamed; input billed for the whole session | `TEAM_SETUP.md:659`; `app.js:129` (no voice-activity check) | TEAM NOTES; READ IN CODE |
| 32 | `startCall()` order: status check before mic; timer; URL; `binaryType` | `app.js:185-203` | READ IN CODE |
| 33 | `READY_TIMEOUT_MS=20000` and "Nova is ready in 1-3 s" | `app.js:13-15` | READ IN CODE |
| 34 | 20 s timer by Marco, 11-27 | `git log -1 fa6dae7` | READ IN CODE |
| 35 | `ALLOWED_ORIGINS`; origin check before `accept()`; `close(code=1008)` | `server.py:34, 216-224` | READ IN CODE |
| 36 | Foreign origin → `HTTP/1.1 403 Forbidden`; uvicorn log lines | scratch run (curl and Python client) | MEASURED |
| 37 | Design doc says close 1008 | `docs/milestone4/design.md:416, 614` | TEAM NOTES (erratum) |
| 38 | `status` then `ready` with five fields | `server.py:239-246` | READ IN CODE |
| 39 | The mock `ready` (16000/16000) and the 101 → status → ready timing | scratch run | MEASURED |
| 40 | Nova: 16 kHz in, 24 kHz out; voice `matthew`; model `amazon.nova-2-5-sonic` | `voice/providers/nova_sonic/config.py:8, 10, 13-14` | READ IN CODE |
| 41 | Page sets `playbackRate` from `output_sample_rate` (default 24000) | `app.js:10, 210` | READ IN CODE |
| 42 | The `ready` handler ignores `knowledge_mode` and `input_sample_rate`; the provider line's `knowledge_mode` comes from `/api/status` | `app.js:210` (reads only `output_sample_rate` and `provider`); `app.js:264` (inside `checkRetrieval`) | READ IN CODE |
| 43 | 24 kHz played at 16 kHz: 1.5× longer, ≈7 semitones lower | 12 × log2(1.5) | MEASURED (arithmetic); the audio demo is `illustration` |
| 44 | Pill texts and `setStatus` | `app.js:23-32` | READ IN CODE |
| 45 | `onclose` rules incl. "expired SSO session can end … with code 1000" | `app.js:219-226` | READ IN CODE |
| 46 | Mic error texts (blocked, not found) | `app.js:180-184` | READ IN CODE |
| 47 | Bridge catches `SystemExit`; fixed error text; exception only in the server log | `server.py:312-322` | READ IN CODE |
| 48 | "provider errors reach the page", Conny, 11-23 | `git log -1 e1c28af` | READ IN CODE |
| 49 | 15 static + 3 dynamic `data-testid`s | `grep` on `index.html`; `app.js:48, 70, 85` | MEASURED; READ IN CODE |
| 50 | The 18 names were agreed | `docs/milestone4/team-tasks/2-frontend.md:722-747` | TEAM NOTES |
| 51 | `data-testid`s added by Marco, 11-23 | `git log -1 e4c7a50` | READ IN CODE |
| 52 | System test of a whole call; the 20 s test with a fake clock | `tests/system/test_user_flows.py:27-53, 152-163` | READ IN CODE |
| 53 | Chromium's fake mic plays the fixture WAV | `tests/system/conftest.py` (`browser_type_launch_args`) | READ IN CODE |
| 54 | `VoiceSession` docstring; state it owns; five abstract methods | `voice/voice_session.py:1-4, 47, 55-74, 76-94` | READ IN CODE |
| 55 | Registry, default `nova`, lazy import, preflights, `resolve_provider` | `voice/providers/__init__.py:1-3, 16, 19-28, 40-50, 53-65, 68-74` | READ IN CODE |
| 56 | Bridge skips preflight (SSO profiles); mock guard | `server.py:198-213` | READ IN CODE |
| 57 | Provider table rows | `voice/providers/openai_realtime.py`, `elevenlabs.py`, `fake.py`, `nova_sonic/*` (`app-voice` §3) | READ IN CODE |
| 58 | Bridge resamples for providers not at 16 kHz | `server.py:300-308` | READ IN CODE |
| 59 | `f830a56` and `191fb7e`, Conny, 10-18; `session.py` 635 → 263, `voice_session.py` +476 | `git log`; `git show --numstat 191fb7e`; `git show 191fb7e^:…/session.py \| wc -l` | READ IN CODE; MEASURED |
| 60 | Season 1 E4 draft's "three tools", `nova_sonic`, Nova 2 | `videos/careonex-e4-voice/script.md:10-20` (video repo) | TEAM NOTES (video) |
| 61 | Credentials copied into env vars; order; SSO expiry message | `voice/providers/nova_sonic/credentials.py:1-3, 39-68, 71-83` | READ IN CODE |
| 62 | Endpoint `https://bedrock-runtime.<region>.amazonaws.com` | `nova_sonic/session.py:61-67` | READ IN CODE |
| 63 | Opening sequence `sessionStart` → `promptStart` → SYSTEM content → response task; then audio `contentStart` | `nova_sonic/session.py:79-101` | READ IN CODE |
| 64 | Event JSON (sessionStart, promptStart, audio contentStart) as printed | `checks/nova_events.py` on `events.py:15-52, 112-133` | MEASURED |
| 65 | 4 tools in `rag` mode, in order; system prompt 7,944 characters | `call_setup_from_env()` (scratch run); `voice/tools.py:128` | MEASURED; READ IN CODE |
| 66 | 1,024 bytes → 1,368 base64 chars → 1,519-byte `audioInput` event | scratch run | MEASURED |
| 67 | ≈47 KB/s to Nova | 31.25 × 1,519 | INFERRED (arithmetic; the SDK's own framing adds a little) |
| 68 | One USER audio block opened once, closed at hang-up; three UUIDs | `nova_sonic/session.py:52-54, 100-101, 164-166` | READ IN CODE |
| 69 | What our reader does with each incoming event; SPECULATIVE only | `nova_sonic/session.py:109-156` (`:120-127`) | READ IN CODE |
| 70 | Speculative text appears as the voice starts | Nova behaviour | INFERRED (settle: A9, compare bubble and audio) |
| 71 | Tool result as three events (handed to E4) | `nova_sonic/events.py:55-78`; `session.py:158-162` | READ IN CODE |
| 72 | Receive loop and frame rule (1..65,536 bytes, even) | `server.py:295-311` | READ IN CODE |
| 73 | `stream_speech` (0.07 s wait) and `stream_updates` (0.12 s poll); lock | `server.py:225-235, 248-293` | READ IN CODE |
| 74 | Two loops and the 0.12 s poll in Marco's first bridge | `git show 9b258df:server.py` lines 89, 128, 160, 162 | MEASURED |
| 75 | Voice package only appends to lists / queue | `voice/voice_session.py:96-102, 121-130`; `nova_sonic/session.py:148-151` | READ IN CODE |
| 76 | Tool line created on the first update; fake pauses 0.4 s | `app.js:58-74`; `voice/providers/fake.py:22, 73-75`; `git log -1 523571f` | READ IN CODE |
| 77 | `intake_state` shows only four validated fields | `server.py:282-289` | READ IN CODE |
| 78 | The mock call timeline (0.63 s, 0.92 s, 0.99 s; six 3,200-byte frames before `finished`) | scratch run, two runs | MEASURED |
| 79 | Fake: 16,000-byte trigger, scripted question, real lookup, 0.6 s 440 Hz tone in 3,200-byte chunks | `voice/providers/fake.py:18-28, 51-71` | READ IN CODE |
| 80 | Fake provider: Conny, 11-23 | `git log -1 eacd413` | READ IN CODE |
| 81 | Interrupted marker; both barge-in signals | `nova_sonic/config.py:19-20`; `session.py:131-134, 143-146` | READ IN CODE |
| 82 | `handle_barge_in` sets a flag; `drain_audio_queue` | `voice/voice_session.py:104-113` | READ IN CODE |
| 83 | Bridge drains + sends `interrupt`; page `clearPlayback()` | `server.py:250-254`; `app.js:132, 214` | READ IN CODE |
| 84 | "Sonic detects speech while generating and stops on the server…"; "Sessions last up to about 8 minutes" | `README.md:457` | TEAM NOTES |
| 85 | Echo gate knobs, bar formula, k from 0.25, the k = 0.03 story, decaying peak | `voice/audio.py:25-30, 65-128` (`:76-79, :101-102`) | READ IN CODE |
| 86 | `EchoGate()` built only in `DuplexAudio` (the laptop CLI) | `voice/audio.py:162` | READ IN CODE |
| 87 | Browser doesn't need the gate (its own echo cancellation) | 22 + 86 | INFERRED |
| 88 | Barge-in and echo-gate tests | `src/voice/tests/test_barge_in.py:27`; `test_echo_gate.py:25-70` | READ IN CODE |
| 89 | `endCall()` sends `stop`; `stopMedia()` | `app.js:147-169` | READ IN CODE |
| 90 | Bridge `finally`: cancel loops, `session.close()`, close socket | `server.py:323-336` | READ IN CODE |
| 91 | `close()` waits up to 4 s for tools; then closes the transport | `voice/voice_session.py:288-309` | READ IN CODE |
| 92 | Nova close trio `contentEnd` / `promptEnd` / `sessionEnd` | `nova_sonic/session.py:164-174`; `events.py:150-168` | READ IN CODE |
| 93 | "A forgotten stream (ends at the ~8-minute cap): under $0.20"; silence billed | `TEAM_SETUP.md:659, 665` | TEAM NOTES |
| 94 | No cap handling in our code | `nova_sonic/session.py` (no timer/renewal) | READ IN CODE |
| 95 | Behaviour at ~8 minutes (error → "The voice service stopped") | `session.py:155-156` + `server.py:290-292` | INFERRED (settle: A9b) |
| 96 | `beforeunload` closes the socket | `app.js:256` | READ IN CODE |
| 97 | "Nova 2 Sonic" in 9 places in code and config (+ `src/voice/README.md:110`); default 2.5 | grep (see conflict table); `config.py:8`; `docker-compose.yml:149` | MEASURED; READ IN CODE |
| 98 | Nova 2.5 default from the night of 10-19 (Nadir) | `git log -1 a86e1ec`; `config.py:6-7` | READ IN CODE |
| 99 | `design.md` §7.3 (incl. "holds frames back", "closed with code 1008") written by Conny, 11-26 | `git blame -L 614,614` and `-L 626,626 docs/milestone4/design.md` → `5a64d68` ("Design doc: API contract for retrieve and the web bridge, incl. every /ws/voice message") | READ IN CODE |
| 100 | Web unit tests: 32 passed, ~1 s, no network | scratch run `uv run --frozen pytest -q -p no:cacheprovider` | MEASURED |
| 101 | CI lints the browser files with ESLint via `npx`, no npm project | `eslint.config.mjs:1`; `.github/workflows/ci.yml:37`; `justfile:113` | READ IN CODE |
| 102 | "Backend" in the team docs = a voice provider | `README.md:7`; `docs/milestone4/design.md:258, 285, 298` | TEAM NOTES |
| 103 | The laptop CLI: `careonex-voice` entry point; "a live call from the laptop mic" | `src/voice/pyproject.toml:18-20`; `src/voice/README.md:22, 34`; PyAudio `voice/audio.py:134` | READ IN CODE; TEAM NOTES |
| 104 | Nova reader task started in `start()`; it decodes `audioOutput` into `audio_queue`, records transcripts, starts tool tasks | `nova_sonic/session.py:98, 109-151` | READ IN CODE |
| 105 | Playback: one `AudioBuffer` per frame at `playbackRate`, start at `max(playbackAt, now + 0.055)`, next one at the end of the previous; orb "speaking" while buffers play | `app.js:133-146` | READ IN CODE |
| 106 | The "Unavailable" error state existed in Marco's first page | `git log -S"Unavailable" -- src/web/static/app.js web/static/app.js` → earliest `9b258df` (10-19) | READ IN CODE |
| 107 | `ws.onerror` shows "The local voice server is unavailable…" and sets `sawError`, which silences both `onclose` branches | `app.js:33, 217, 222-223` | READ IN CODE |
| 108 | Nova streaming uses `aws_sdk_bedrock_runtime` (pinned `<0.2.0`), separate from boto3; "the experimental Bedrock streaming SDK only reads credentials from environment variables" | `src/voice/pyproject.toml:8`; `session.py:84`; `credentials.py:1, 13` | READ IN CODE |
| 109 | Compose default = `retrieve` + `web`; pipeline steps and the smoke test are profile services that run and exit | `docker-compose.yml:1-5` | READ IN CODE |

## Errata to state (kindly, with the fix)

1. **`design.md:626` "holds frames back while more than 500,000 bytes are unsent"** → the page drops those frames
   (`app.js:129`). Fix: "drops frames while…". It is Conny's own doc (`5a64d68`, 11-26): say "our design doc", not
   "the team's mistake". (S04)
2. *(Moved to E1, erratum 3: `design.md:416, 614` "closed with code 1008" vs the measured HTTP 403. Not stated in
   E3; S05 shows only the "see E1" chip.)
3. **"Nova 2 Sonic"** in nine docstrings, comments and config lines (including `language.py:11` and the voice package
   description), plus `src/voice/README.md:110` → the default is
   `amazon.nova-2-5-sonic` since the night of 10-19 (`config.py:6-8`). Fix: one grep-and-replace PR. (S01 card, S08)
4. **Season 1 E4 draft "three tools", `nova_sonic`, laptop mic, Nova 2** → four tools, `careonex_voice`, the browser
   over the bridge, Nova 2.5. Then-vs-now strip. (S07)
5. **SEASON2 E3 outcome 7 "her own provider registry (`f830a56`, 10-18)"** → the registry is `f830a56`; the brain/phone
   split (`VoiceSession`) and two of the four providers are `191fb7e`, same day, also hers. Fix the season plan's line
   to name both. (S07)
6. **Cost table written for "Nova 2 Sonic"** (`TEAM_SETUP.md:655-670`) → the default is 2.5; whether its price is the
   same is not stated in the repo. One clause in S11; not a correction, an open question.
7. **`test_prompt_start_lists_both_tools`** asserts four tool names (its name is from the two-tool days). Notes only;
   not on screen unless the test file is shown.

## Costs and teardown

Everything on screen that is measured runs in mock mode or in a scratch process with `CAREONEX_MOCK=1` and the fake
provider: no AWS, no cost (the bridge refuses a real provider in mock mode, `server.py:210-211`). GOLD appears as the
*idea* of cost in S04 (the coin slot: Nova bills input for the whole session) and S11 (the forgotten stream, under
$0.20, TEAM NOTES). The only paid steps are exercise 8 / capture A9 (a few cents for a short real call; five minutes ≈
$0.06–0.08, TEAM NOTES) and the optional A9b (under $0.20). Teardown card in S12's description and in `exercises.md`:
**end the call** (an open stream keeps billing), `just down`; nothing remains in AWS.

## Things never to do on screen

Season rules: no 12-digit account number, no SSO portal URL, no deployed hostname (`<SERVICE_URL>`), no KB or
data-source id, no key or secret value, no e-mail address (commit lines are shown as `%h %ad %an %s` with first names
only — "Conny", "Marco", "Nadir" — never the author e-mail), no console or browser screenshot (DevTools panes are
redrawn as `illustration`), no logo, no hand-typed output.

Episode-specific:
- Never show the env-var *values* in S08's credential beat: three sticky notes with names only.
- Never show a real SSO session name, profile path with a user name, or `~/.aws` file contents.
- Never present Nova's reply events (`textOutput`, `audioOutput`, `toolUse`, `{ "interrupted" : true }`) as captured
  until A9 exists; until then they are READ IN CODE "as our reader expects them".
- Never claim the 8-minute behaviour as fact; it stays PURPLE INFERRED.
- Never say the browser does "speech recognition" or that our code does; Nova does.
- Never say the page or Nova calls retrieve.
- Never call the WebSocket "encrypted": it is `ws://` on localhost (`wss://` only if the page were HTTPS).
- Never play a recorded real Nova reply containing a caller's personal data; the slow/deep demo uses synthetic speech
  marked `illustration`.
- Don't read UUIDs, timestamps beyond one decimal, PIDs or byte counts with more than four digits aloud except the
  episode's named numbers (1,024; 32,000; 500,000; 1,519; 7,944).
- Don't show full author names for commits by teammates whose display name in git is not their first name; say the
  first name.

## Notes for script and scene authors

- **Shared code:** V-A `RequestTrace` and V-R `ThreeConversations` come from the kit (E1). New kit pieces from this
  episode, reused in E4: **V-B `AudioConveyor`** (E4 reuses the lower belt for "the answer comes back") and **V-C
  `EventBrackets`** (E4 adds the TOOL block). Local to this episode: `ThreeCounters`, `PageStateMachine`,
  `BrainAndPhoneLines`, `TwoLoopsAndAPoll`, `BargeInFourHops`. Never reuse a scene class name.
- **Timing scenes:** S04, S05, S09 and S10 are about time; draw a timeline ruler with real units (ms, s) every time,
  and animate the measured timestamps at a slowed, stated rate ("shown 10× slower").
- **JSON on screen:** monospace, ≤ 12 lines per panel; long events wrap at commas; UUIDs as `<prompt-uuid>`. The
  `promptStart` tool list is shown by name only (the full tool specs are E4's).
- **Code panels:** `path:lines` header; `app.js` is minified-style (long lines) — reflow it for display and say so in
  a GREY "reformatted" tag; never change tokens.
- **Lexicon (TTS):** WebSocket ("web socket"), `/ws/voice` ("slash w s slash voice"), AudioWorklet ("audio worklet"),
  `getUserMedia` ("get user media"), PCM ("P C M"), LPCM ("L P C M"), kHz ("kilohertz"), Int16 ("int sixteen"),
  base64 ("base sixty-four"), JSON ("jay-son"), UUID ("U U I D"), FastAPI, uvicorn ("you-vee-corn"), asyncio ("A sync
  I O"), `stream_speech` ("stream speech"), `stream_updates` ("stream updates"), `VoiceSession` ("voice session"),
  Nova Sonic, Bedrock, `matthew` ("Matthew"), barge-in ("barge in"), RMS ("R M S"), `data-testid` ("data test I D"),
  Playwright, 1,024 ("one thousand twenty-four" / "one K" — pick one and keep it), 0.12 s ("a hundred and twenty
  milliseconds"), 0.07 s ("seventy milliseconds"), 55 ms, MLTSS ("M L T S S"), SSO ("S S O").
- **Chinese subtitles:** keep in English: WebSocket, frame, binary, JSON, PCM16, sample rate (or 采样率 once, then
  English), AudioWorklet, bridge (桥接 once), provider, transport, `VoiceSession`, event, stream, base64, barge-in,
  echo gate, polling, asyncio, Nova Sonic, Bedrock, `data-testid`, Playwright, mock mode. The team's Chinese doc
  `docs/retrieve-voice-request-path.md` may help with phrasing (not facts).
- **Milestone stamps:** S01 (pre-M2 10-04 voice agent; M2 10-19 page and bridge; M4 11-26 rename), S02 (M2 10-19),
  S03 (M4 11-26 badge), S04 (M2 10-19 worklet), S05 (M2 10-19 origin check; M4 11-27 timer), S06 (M4 11-23 → 11-27),
  S07 (M2 10-18 provider split; M4 11-23 fake), S08 (M2; Nova 2.5 10-19/20), S09 (M2 10-19; M4 11-23 first-update
  fix), S10 (pre-M2 10-04/05 barge-in and echo gate), S11 (pre-M2 close-waits; M2), S12 (all).
- **Tone for authorship:** "you built this split on 18 October" (`f830a56`, `191fb7e`), "your fake provider", "your
  mock badge", "your rename"; "Marco's page", "Marco's timer"; "the team" elsewhere. Commit authors are read from
  `git log`; the season's note on agent-assisted commits applies (INFERRED; settle with the PR author via `gh api`).
- **The scratch-run outputs** (MEASURED) are short and reproducible offline; keep them under the episode's
  `assets/terminal/` when produced (re-run `checks/ws_mock_call.py` and `checks/nova_events.py`; they need no AWS).
  Prefer Conny's in-Docker captures (L2, L7, L8) when they exist; only paths, timestamps and Python minor versions
  should differ.

## Open questions

1. **Ponder density:** five timed ponders plus ten quick checks (this brief, E1's pattern), or more timed ones?
2. **The slow-and-deep audio demo (S05):** synthetic speech generated for the video (`illustration`), or one short real
   Nova sentence from capture A9 (CAPTURED LIVE, no personal content)? The brief assumes synthetic.
3. **"48 kHz on your Mac":** keep it as the running example (INFERRED) or wait for L2's `AudioContext.sampleRate`?
   Either way the worklet's `step` adapts; only the "3" in the picture changes (44.1 kHz → 2.756).
4. **The ~8-minute wall:** run A9b (under $0.20) before the render, or keep the PURPLE INFERRED beat? The brief works
   either way; with A9b the beat becomes CAPTURED LIVE.
5. **Credentials lifetime in a long-running `web` container** (new, INFERRED): `credentials_resolver()` copies keys
   into the process's environment and does not overwrite them while `AWS_ACCESS_KEY_ID` is set
   (`credentials.py:74-82`). If the SSO role credentials expire while `web` stays up, later calls may keep using the
   stale keys until the container restarts. Not on screen; worth a team issue? Settle: a real call more than the role
   session length after `just up`, then `docker compose restart web`.
6. **Muted mic still streams** (INFERRED): settle with L2b before S10's quick check is narrated as fact.
7. **Speculative text in the transcript** (S08): show the INFERRED consequence (a bubble may contain words never
   spoken after a barge-in), or leave it to E4 where the phone readback depends on it? The brief leaves it to E4.
8. **Season plan fixes:** SEASON2 E3 outcome 7 (name both `f830a56` and `191fb7e`), errata C9 (now MEASURED: 403,
   stated in E1 only), the hook's "within a second" (true only in mock mode), and the "Ponders" list, which should
   become this brief's order: 1 Ch.4 silence, 2 Ch.5 the hard-coded 24,000 (replaces the `Origin` ponder, E1's), 3
   Ch.7 CI without AWS (new), 4 Ch.9 the polling window, 5 Ch.10 barge-in. Not edited from this brief; the plan's
   owner applies it.
