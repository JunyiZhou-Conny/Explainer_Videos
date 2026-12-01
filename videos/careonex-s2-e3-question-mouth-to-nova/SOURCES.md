# SOURCES · CareOneX S2 E3 — One question I: from your mouth to Nova

Every on-screen fact in this episode rests on one of the rows below (condensed from `BRIEF.md` § SOURCES, which
was fact-checked before the script was written). Evidence tags as shown on screen:

- **READ IN CODE** — read in the CareOneX repo at `milestone4` @ `b75a300` (2026-11-28), file:line given.
- **MEASURED** — the 2026-11-30 offline scratch run in mock mode (`CAREONEX_MOCK=1`, fake provider, no AWS, no cost);
  the scripts are in `checks/` (`ws_mock_call.py`, `nova_events.py`), or plain arithmetic on read-in-code numbers.
- **TEAM NOTES** — the team's own docs (`README.md`, `TEAM_SETUP.md`, `docs/milestone4/design.md`, team-tasks).
- **INFERRED** — reasoned, not measured; shown with a purple INFERRED tag and said as inference in the narration,
  with the check that would settle it.

`voice/…` = `src/voice/careonex_voice/…`. Hostnames, account ids and resource ids are never shown
(`<name>.ecs.us-east-1.on.aws`, `<TEAM_ACCOUNT_ID>` placeholders only).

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

## Errata stated in the episode (kindly, with the fix)

1. `design.md:626` "holds frames back while more than 500,000 bytes are unsent" → the page *drops* those frames
   (`app.js:129`). Shown in S04.
2. "Nova 2 Sonic" in nine docstrings/comments/config lines → the default is `amazon.nova-2-5-sonic` since 10-19
   (`config.py:6-8`). Shown in S01 (errata line) and S08.
3. Season 1 E4 draft ("three tools", `nova_sonic`, Nova 2) → four tools, `careonex_voice`, Nova 2.5. Said in S07
   (the then-vs-now strip itself was trimmed at script stage).
4. Registry vs brain/phone split: `f830a56` and `191fb7e`, both 10-18, both Conny's. Shown in S07.
5. Cost table written for "Nova 2 Sonic"; whether 2.5 is priced the same is an open question. One clause in S11.
