# Exercises · CareOneX S2 E3 — One question I: from your mouth to Nova

Companion to the video (`video.yaml`, `script.md`). The closing card of S12 says *"answers: exercises.md"*; this is
that file. Facts are those of `BRIEF.md` and `SOURCES.md` (CareOneX `milestone4` @ `b75a300`); measured numbers come
from the 2026-11-30 mock-mode scratch run (`checks/`), no AWS. Anything still INFERRED in the video is marked so here
too.

Contents: [1. Test yourself (the eight questions of S12, with answers)](#1-test-yourself-s12) ·
[2. The ponders and quick checks of the video, with answers](#2-the-ponders-and-quick-checks) ·
[3. Hands-on exercises](#3-hands-on-exercises-on-your-laptop) · [4. Teardown](#4-teardown)

---

## 1. Test yourself (S12)

**1. Where does the voice agent run during `just up`, and which line of configuration puts it there?**

Inside the `web` container, as a Python library in `web`'s one Python process, right next to the bridge
(`server.py`) that imports it. The line is in `src/web/pyproject.toml`:
`careonex-voice = { path = "../voice", editable = true }` — `web` installs the voice folder as a library.
(The second, supporting line is `web`'s build context `./src` in the Compose file, which is why `../voice` exists at
build time; the video keeps that as a grey "see E6" chip.) There are two microservices at run time, `retrieve` and
`web`; `voice-smoke` is a test runner behind the `smoke` profile that plays one recorded question and exits.

**2. Name the bridge's three counters (routes behind door 8765) and say which one stays open for the whole call.**

1. *Files*: `GET /` (the page, `index.html`, with `Cache-Control: no-store`) and `/static/…` (`app.js`,
   `mic-worklet.js`, `style.css`).
2. *Letters*: `GET /api/status` (is the bridge ready? also `web`'s health check) and `POST /api/ask` (a question
   typed in writing). One request in, one reply out.
3. *The phone line*: the WebSocket `/ws/voice`. It is the one that stays open for the whole call; text frames (JSON
   notes) and binary frames (sound) travel on it in both directions.

**3. Starting from a 48 kHz microphone, compute the size and duration of one frame, and the bytes per second sent up.**

The worklet keeps one sample in three (48,000 / 16,000 = 3), so 16,000 samples a second leave it, each stamped into a
16-bit integer (2 bytes). One frame = 512 samples = **1,024 bytes** = 512 / 16,000 s = **32 ms**.
Frames per second = 16,000 / 512 = **31.25**. Bytes per second up = 31.25 × 1,024 = **32,000 B/s** (≈ 32 KB/s).
The answer does not depend on the mic's rate: a 44.1 kHz mic is resampled to the same 16 kHz.

**4. What does `ready` tell the page that it could not safely assume, and what would go wrong without it?**

The rate of the reply audio, `output_sample_rate` (plus the provider's name): Nova 24,000, the fake 16,000, OpenAI
24,000. The page makes each reply buffer at that rate (`app.js:210`). If the page hard-coded 24,000 and you ran the
mock demo, the fake's 16 kHz beep would play 1.5× too fast: 0.6 s at 440 Hz would become 0.4 s at 660 Hz, about seven
semitones higher. Hard-coding 16,000 would make Nova sound slow and deep.

**5. Write the order of Nova's events from `sessionStart` to the first `audioInput`. Which block stays open?**

`sessionStart` (settings: `maxTokens` 256, `topP` 0.9, `temperature` 0.7, `endpointingSensitivity` MEDIUM) →
`promptStart` (text and audio out at 24 kHz, voice `matthew`, four tools) → the SYSTEM text block:
`contentStart` → `textInput` (the 7,944-character system prompt) → `contentEnd` → the USER AUDIO block:
`contentStart` (role USER, `interactive: true`, 16 kHz, base64) → the first `audioInput`.
The **USER audio block stays open** until hang-up; that is why Nova is always listening (and why barge-in works).
Session ⊃ prompt ⊃ content: the dolls close from the inside out at the end (`contentEnd`, `promptEnd`, `sessionEnd`).

**6. The voice package never sends a WebSocket message. How does the page learn about a new transcript line?**

The voice package only appends to Python lists (`transcripts`, `tool_calls`, intake details) and puts reply audio on
a queue. The bridge's `stream_updates` job is a lighthouse: every 0.12 s it reads those lists and sends a JSON note
(`transcript`, `tool`, `intake_state`) for anything new or changed. Reply audio goes out separately through
`stream_speech`, which waits at the `audio_queue` (at most 0.07 s at a time) and does not wait for the lighthouse.
That is why the same voice code runs in the laptop CLI, the smoke test and the browser.

**7. Barge-in: name the four hops, and the two places our code throws audio away.**

1. You speak over Nova; the USER audio block never closed, so Nova hears you and stops generating.
2. Nova says so on the stream (the `{ "interrupted" : true }` marker, or a `contentEnd` with
   `stopReason: INTERRUPTED`); the Nova reader turns either into `handle_barge_in()`.
3. In `web`, the brain sets `barge_in = True`; within 0.07 s `stream_speech` sees it, empties the whole
   `audio_queue`, clears the flag and sends the page `{"type":"interrupt"}`.
4. In the browser, `clearPlayback()` stops every buffer already scheduled on the AudioContext clock and resets
   `playbackAt`, so the next reply starts fresh with its 55 ms lead.

Audio is thrown away twice: in the bridge (`audio_queue`) and in the browser (the scheduled buffers). Both are
needed because Nova makes speech faster than real time, so seconds of reply are already queued when you cut in.

**8. Who decides when you've finished speaking, and who decides how often the page hears about a new transcript line?**

Nova decides when you have finished speaking (its endpointing; we only pass the setting
`endpointingSensitivity: MEDIUM`). The bridge decides how often the page hears news: its 0.12 s poll.

---

## 2. The ponders and quick checks

| # | Scene | Question | Answer |
| --- | --- | --- | --- |
| q1 | S01 | If `web` stops, does the voice agent keep running? | No. It is a library inside `web`. |
| q2 | S02 | Which counter does the page visit first? | Counter 1, `GET /`: before anything else it needs the page itself. |
| q3 | S03 | Does loading the page cost anything on AWS? | No. `/api/status` only knocks on `retrieve`'s port (at most 0.35 s); no AWS call. |
| P1 | S04 | You stop talking. How many bytes a second leave your laptop? | Still about 32,000. Silence is streamed (that is how Nova hears you stopped), and Nova bills input for the whole session (TEAM NOTES). |
| P2 | S05 | The page hard-codes 24,000 and you run `just demo`. What does the beep sound like? | Faster and higher: 0.4 s at 660 Hz instead of 0.6 s at 440 Hz, about seven semitones up. |
| q4 | S05 | What does the page do with `knowledge_mode` from `ready`? | Nothing: the `ready` handler reads only `provider` and `output_sample_rate`. The "rag mode" on the provider line came from `/api/status`. |
| q5 | S06 | Your SSO login expired. You press Start. Which RED arrow? | Usually the `error` message, "Could not connect to the voice provider…", because the bridge catches the `SystemExit`. |
| P3 | S07 | CI has no AWS credentials. How can a robot still click through a whole voice call? | The registry swaps in the fake phone line; the bridge, the brain, the tools and the real HTTP lookup to `retrieve` stay real. A guard stops mock mode from dialling a real provider. |
| q6 | S07 | The browser sends 16 kHz. What happens for OpenAI (24 kHz)? | The bridge resamples each frame first. For Nova and the fake it does not need to. |
| q7 | S08 | 1,024 bytes go into the WebSocket. How many leave `web` for Nova? | About 1,519: base64 makes 1,368 characters (a third bigger), the JSON wrapper adds the rest; ≈ 47 KB/s instead of 32 (arithmetic, 31.25 × 1,519). |
| q8 | S08 | Does Nova ever see our browser? | No. Nova sees one stream from the `web` container; the browser's line ends at the bridge. |
| P4 | S09 | A lookup starts and finishes between two polls. What does the page see? | Only `finished`. So the page creates a tool line from whichever update arrives first, and the fake pauses 0.4 s inside its lookup. |
| q9 | S09 | In a real Nova call, do source cards beat the voice? | Probably yes: Nova must receive the tool result and then generate speech, so the next sweep usually shows sources first. INFERRED until a real-call capture; episode 4 opens here. |
| P5 | S10 | On a barge-in, who stops the speech: Nova or us? | Both. Nova stops making it; we throw away what it already made, in the bridge and in the browser. |
| q10 | S10 | You mute. Does Nova still get frames? | Probably yes: a muted track feeds the worklet silence, so silent frames keep flowing. INFERRED until counted (exercise 4, with the mute button). |
| q11 | S11 | You close the tab mid-call. Does the Nova stream stay open? | No. The page closes the socket as it unloads; the bridge sees the disconnect and its cleanup (`finally`) hangs up. |

---

## 3. Hands-on exercises (on your laptop)

All free unless marked. Run from the repo root of a clone of CareOneX `milestone4`. Use **mock mode** (`just demo`)
unless an exercise says otherwise: no AWS login, no cost. Stop everything with `just down`. The two helper scripts
live in this folder's `checks/`; copy them into the running `web` container, which already has Python and the
`websockets` library (from `uvicorn[standard]`). Below, `<E3-folder>` is the path of this episode folder.

### Exercise 1 · Find the voice agent (free)

```bash
just demo
docker compose ps --format '{{.Service}}  {{.Status}}'          # two rows: retrieve, web
docker compose config --services                                 # the default services
docker compose --profile smoke config --services                 # now voice-smoke appears too
docker compose exec web python -c "import careonex_voice, server; print(careonex_voice.__file__)"
grep -n 'careonex-voice' src/web/pyproject.toml
```

Expect a path under `/app/voice/careonex_voice/`.
*Question:* if you edit one line in `src/voice`, which image must be rebuilt for the browser call to see it?
*Answer:* the **`web`** image. The voice library is installed into `web`'s image at build time (from the `./src`
build context), so a browser call only sees the change after `web` is rebuilt and restarted (for example
`docker compose up -d --build web`; check the `justfile` for whether `just up` / `just demo` build for you). `editable = true` makes edits show up without reinstalling *where the
folder itself is installed*, which is not the case for a copy baked into an image. The `retrieve` image is
untouched.

### Exercise 2 · Count the frontend (free, offline, no Docker)

```bash
wc -l src/web/index.html src/web/static/app.js src/web/static/mic-worklet.js src/web/static/style.css src/web/server.py
find src/voice/careonex_voice -name '*.py' | xargs cat | wc -l
ls src/web; ls src/web/static
grep -o 'data-testid="[^"]*"' src/web/index.html | sort -u | wc -l
```

Expect 87, 317, 37, 51, 343; 3,403; no `package.json`; 15 (+3 made by `app.js`: `transcript-message`, `tool-call`,
`source-item`). In the open page's DevTools console, `document.querySelectorAll('[data-testid]').length` gives 15 on
a fresh page; start a mock call and run it again (it grows as transcript lines, tool lines and sources appear).
*Question:* which files run in the browser and which in the container?
*Answer:* `index.html`, `app.js`, `mic-worklet.js` (on the browser's audio thread) and `style.css` run in the
**browser**; the container only serves them as files. `server.py` (the FastAPI bridge) and the 3,403 lines of
`src/voice` run in the **`web` container**, in one Python process.

### Exercise 3 · The audio arithmetic, by hand, then checked

On paper: frame duration, frames per second, bytes per second up (16 kHz) and down (24 kHz), and how many seconds of
audio 500,000 bytes is. Then:

```bash
python3 -c "print(512/16000, 16000/512, 16000*2, 24000*2, 500000/(16000*2))"
python3 -c "import math; print(12*math.log2(24000/16000))"   # semitones lower if 24 kHz is played at 16 kHz
```

*Answers:* 0.032 s (32 ms) · 31.25 frames/s · 32,000 B/s up · 48,000 B/s down for Nova's 24 kHz PCM16 (the fake's
16 kHz reply is 32,000 B/s) · 500,000 bytes ≈ 15.6 s of upward audio (the send gate's limit: beyond it frames are
*dropped*, not held) · ≈ 7.02 semitones (the same interval, up, when 16 kHz is played at 24 kHz as in P2).

### Exercise 4 · Watch the wire (free)

Open `http://localhost:8765`, DevTools → Network → filter "WS" → click `/ws/voice` → Messages. Press Start, wait for
the beep, press End. Write down: the first two text messages; the length of the upward binary frames; the length of
the downward ones; which arrived first, the beep or `tool` `finished`. Then the same from a script:

```bash
docker compose cp <E3-folder>/checks/ws_mock_call.py web:/tmp/ws_mock_call.py
docker compose exec web python /tmp/ws_mock_call.py
```

Compare its timestamps with S09's timeline.
*Expected:* `status` then `ready` (with `"provider": "fake"`, `"output_sample_rate": 16000`); upward frames 1,024
bytes; downward frames 3,200 bytes (the fake's 0.1 s at 16 kHz); the beep frames (≈ 0.92 s in the scratch run)
arrive **before** the `tool` `finished` note (≈ 0.99 s): the audio does not wait for the 0.12 s poll.
*Extension (settles q10):* during a call press "Mute mic" for 5 s and count upward frames before, during and after.

### Exercise 5 · The bouncer at counter 3 (free; E1's exercise, repeated)

```bash
curl -si -m 3 localhost:8765/ws/voice -H 'Connection: Upgrade' -H 'Upgrade: websocket' \
     -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==' \
     -H 'Origin: https://evil.example' | head -3
docker compose exec web python /tmp/ws_mock_call.py https://evil.example 2>&1 | tail -1
docker compose logs web | grep -E 'ws/voice|rejected' | tail -4
```

Expect `HTTP/1.1 403 Forbidden` and "server rejected WebSocket connection: HTTP 403".
*Question:* the code says `close(code=1008)`; why does the wire say 403?
*Answer:* the bridge refuses **before** it accepts the connection, so the handshake never completes and no WebSocket
exists yet. There is nothing to send a WebSocket close code on; the server answers the HTTP upgrade request itself,
with 403 Forbidden.

### Exercise 6 · Read Nova's brackets without calling Nova (free)

```bash
docker compose cp <E3-folder>/checks/nova_events.py web:/tmp/nova_events.py
docker compose exec web python /tmp/nova_events.py
```

It builds the events with the real code and prints them; it never opens a stream. Find `maxTokens`, the voice, the
two sample rates, the four tool names and the size of one `audioInput` event.
*Answers:* `maxTokens` 256; voice `matthew`; 16,000 in (the USER audio `contentStart`) and 24,000 out
(`promptStart`); tools `lookup_program_info`, `intake_next_question`, `save_intake`, `set_conversation_language`; one
`audioInput` event ≈ 1,519 bytes for a 1,024-byte frame.
*Question:* which event is *missing* compared with a real call?
*Answer:* `textInput` with the system prompt (printed only as its length, 7,944 characters), and everything Nova
sends back (`textOutput`, `audioOutput`, `toolUse`, …).

### Exercise 7 · Make the page take a RED exit (free)

During a mock call: `docker compose stop web`. What does the page say, and which handler produced it: `onerror`
(`app.js:217`, "The local voice server is unavailable…") or `onclose` (`app.js:219-226`, "The call was
interrupted")? Then repeat with `docker compose kill web` (no graceful shutdown): same handler?
`docker compose start web`, reload, and try again with the microphone blocked in the site settings: which message now?
*What we know:* `onerror` sets `sawError`, and then both `onclose` branches stay silent (`app.js:33, 222-223`), so
whichever fires first decides the sentence. *What is INFERRED (this exercise settles it):* a bridge that dies
mid-call probably lands on `onerror` ("unavailable") rather than "interrupted"; a graceful stop and a kill may
differ. Record what you see. With the microphone blocked, the page never opens the socket: it goes to Unavailable
from the microphone step (blocked or not found).

### Exercise 8 · One real call (optional, **costs a few cents**; needs an AWS SSO login)

```bash
aws sso login --profile <your-team-profile>
just up
# open http://localhost:8765, ask "What is the income limit for MLTSS in New Jersey?", then talk over the answer
docker compose logs web | grep -E 'User:|Assistant:|Tool:|Barge-in' | tail -20
just down
```

In DevTools check that `ready.output_sample_rate` is 24000 and look for an `interrupt` message when you talked over
it. Use only synthetic content (never a real name or phone number). Nova bills input for the whole session, so end the
call when done (five minutes ≈ $0.06–0.08, TEAM NOTES). This also settles q9 (do source cards beat the voice?).
Never paste a `knowledge_base_id` or other identifier from the logs into a public place.

### Exercise 9 · The laptop CLI's echo gate (free, offline)

The browser has `echoCancellation: true`; the laptop CLI does not, so `voice/audio.py` builds its own gate (only in
`DuplexAudio`, `audio.py:162`). Read `src/voice/careonex_voice/audio.py:25-30` (the knobs: `1.8`, `250`, hold `10`
chunks ≈ 320 ms), `:65-128` (the bar `max(250, 1.8 × k × loudest output in the last 0.3 s)`) and the comment at
`:76-79` ("a live run drifted to k=0.03 and the assistant started hearing itself again"); then run

```bash
cd src/voice && uv run pytest -q tests/test_echo_gate.py
```

*Question:* why did tracking a slowly fading peak fix the drift that an average caused?
*Answer (our reading of the code and its comment; check it against `:76-79, :101-102`):* speech is bursty, full of
short pauses. An average of the output loudness is pulled down by every quiet moment, so the estimate of how much of
the speaker's sound leaks into the mic (`k`) kept sinking, down to 0.03, and the bar fell below the real echo: the
assistant heard itself. A peak that fades only slowly remembers the loud parts through the pauses, so the bar stays
above the echo while the assistant is speaking, and still relaxes after it stops.

---

## 4. Teardown

**End the call** (an open Nova stream keeps billing input, silence included), then `just down`. Mock mode
(`just demo`) never touches AWS; only exercise 8 costs anything, and nothing remains in AWS afterwards.
