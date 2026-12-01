# CareOneX S2 E3 · One question I: from your mouth to Nova — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`). Watch after E0 and E1. Next: E4.
Plan and every fact: `BRIEF.md` (this folder). Evidence per on-screen fact: `SOURCES.md`.

Audience: Conny first (knows RAG deeply, has pressed Start voice conversation, wrote large parts of
this path; new to infra), then any teammate who knows Python and RAG. Goal: after E3 the viewer can
say where the voice agent lives (a library inside `web`), list every message on `/ws/voice`, do the
audio arithmetic (32 ms, 1,024 bytes, 32,000 B/s), read the page's states, explain brain vs phone
line, Nova's event brackets, the bridge's two loops and poll, barge-in in four hops, and how a call ends.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as
subtitles (Chinese above, English below). Repo facts at CareOneX `milestone4` @ `b75a300`.
Measured numbers come from the 2026-11-30 mock-mode scratch run (`checks/`), no AWS.

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE).
Colours: `web` and our code BLUE (voice library lighter BLUE, tag LIBRARY) · doors/ports and live
lines PINK · audio bytes GREEN crates · AWS / Nova ORANGE · the question YELLOW · errors / drops RED ·
cost GOLD · INFERRED PURPLE · Conny `#9FB4FF`, Marco TEAL, Nadir GOLD on the ribbon only.

Conventions (as in AC215 L09):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps,
  subtitle cues and the Chinese alignment).
- Spoken forms: "slash W S slash voice" for `/ws/voice`, "app dot J S" for `app.js`, "base 64",
  "Fast API", "async I O", kHz as "kilohertz", 0.12 s as "120 milliseconds". The screen keeps the
  exact spelling.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)`
  (silent timer); the card is removed at the start of the next block. Five in the video.
- Quick checks: the question card appears with the SAY that asks it; the answer card replaces it
  at the anchor word of the answer ("No.", "Counter one.", …). No timer.
- Journey tracker at the top (`mic · worklet · app.js · /ws/voice · bridge · VoiceSession · Nova ·
  (retrieve: E4)` dashed): Part 1 lights mic → /ws/voice, Part 2 bridge → Nova. Not in S01's first
  two blocks, not on S12's test-yourself card.

Parts: **Part 1 · The page and the bridge** = S01–S06; **Part 2 · The bridge and Nova** = S07–S12.

---

## S01 · Where is the voice agent? — `s01_where.py` · `WhereIsTheAgent`

SHOW: Cold open, no tracker. A schematic GREY browser window (tag `illustration · mock mode`) at
`localhost:8765`: the button "Start voice conversation" is pressed; the pill turns green "Connected";
the headline reads "I'm listening".
SAY: Press Start voice conversation. A moment later the pill turns green: Connected. The page says: I'm listening. Something is listening to you. So where is it?

SHOW: A terminal: `$ docker compose ps --format '{{.Service}}  {{.Status}}'` → `retrieve  Up 2 minutes
(healthy)`, `web  Up 2 minutes (healthy)`. A YELLOW "?" floats over an empty third row "voice?".
Tag INFERRED (shape until capture L8). V-A pulls back: the laptop with two BLUE containers.
SAY: Ask Docker what is running. Two services: retrieve and web. Neither one is called voice.

SHOW: Panel `docker-compose.yml:112-115` (the `voice-smoke` service, `profiles: [smoke]`, its comment
"A test runner that exits; the live voice agent runs inside `web`"). A dashed BLUE box `voice-smoke`
(tag "TEST RUNNER · exits") appears under the two containers, spins, prints "report written", fades.
Small RED errata chip: the comment says "Nova 2 Sonic"; the default is 2.5 (`:149`). Stamp
"11-26 · Conny · rename voice → voice-smoke".
SAY: There is a voice service in the Compose file, called voice smoke. But it hides behind a profile. When you run it, it plays one recorded question, writes a report, and exits. You renamed it in Milestone 4 so that nobody mistakes it for the live agent.

SHOW: Panel `src/web/pyproject.toml:13-16`; the line `careonex-voice = { path = "../voice", editable = true }`
lights up; gloss under `editable`: "edits show up without reinstalling". Small GREY chip
"build context ./src · see E6" (not narrated). A magnifier on `web` reveals two nested boxes: the
bridge (process box) and the lighter-BLUE LIBRARY box `careonex_voice`.
SAY: The answer is one line in web's pyproject.toml. It installs the voice folder as a library. So the voice agent runs inside web's one Python process, right next to the bridge that imports it.

SHOW: Card: *"Not a service. A library inside one."* Second line: "Microservices at run time: two,
`retrieve` and `web`."
SAY: Not a service, but a library inside one. We run two microservices, retrieve and web. The voice agent is not a third.

SHOW: Card "same library, three hosts": `web` (browser calls · `just up`) · `voice-smoke` (one WAV,
exits · `just smoke`) · the laptop CLI (`uv run careonex-voice` · PyAudio mic and speakers, no
browser). Calendar ribbon: 10-04 voice agent (pre-M2) · 10-19 page and bridge (M2, Marco) ·
11-26 rename (M4, Conny).
SAY: The same library has three hosts. Web, for calls from the browser. Voice smoke, for one test question. And the laptop command line, the way the team called Nova before the page existed.

SHOW: Quick check q1 card: "If `web` stops, does the voice agent keep running?" → answer card at
"No.": "No. It is inside `web`."
SAY: Quick check: if the web container stops, does the voice agent keep running? No. It is inside web.

SHOW: The journey tracker slides in at the top. Two rule chips: "exact numbers: mock mode · free ·
no AWS (MEASURED)" and "Nova's side: READ IN CODE · not watched live = tagged". A tiny GREEN crate
labelled "32 ms" runs along the tracker from `mic` to `Nova` and back.
SAY: In this episode we follow your voice, 32 milliseconds at a time, from your microphone to Nova and back out of your speaker. And we read every message on the wire. The exact numbers come from mock mode: free, with no AWS. Nova's own side is read from our code, and where we haven't watched it live, the tag says so.

---

## S02 · Three counters behind one door — `s02_counters.py` · `ThreeCounters`

SHOW: The BLUE `web` box with its PINK door `8765` (E1 chip "port"). Inside: a uvicorn strip and a
FastAPI card. Code line `server.py:30` `app = FastAPI(title="CareOneX — Voice Care Request")`.
Course-version tag "L18 · 05:42 A Python function becomes a URL". Tracker lights `/ws/voice`.
SAY: Step through door 8765 into web. Behind it is the bridge: a small Fast API app of 343 lines. Fast API turns a decorated Python function into a web address, called a route. Think of each route as a counter behind the door.

SHOW: Counter 1 "files" builds: `@app.get("/")` → a sheet `index.html` with the sticker
`Cache-Control: no-store`; `app.mount("/static", …)` → sheets `app.js`, `mic-worklet.js`, `style.css`.
SAY: Counter one hands out files. A get request for slash returns the page itself, index dot HTML, with a note on it: no store, never reuse an old copy. Everything else, the script, the audio worklet and the style sheet, comes from slash static.

SHOW: Counter 2 "letters": `@app.get("/api/status")` and
`@app.post("/api/ask", dependencies=[Depends(require_local_origin)])`. An envelope goes in, an envelope
comes out, the window shuts. A small WHITE bouncer stands at `/api/ask` (E1 chip "Origin").
SAY: Counter two answers letters. API status tells the page whether the bridge is ready. API ask takes a question typed in writing. One letter in, one reply out, and the window shuts.

SHOW: Counter 3 "the phone line": `@app.websocket("/ws/voice")`. A PINK double line plugs in and
stays; a WHITE timer above it starts running. The bouncer checks the `Origin` sticker. Two kinds of
rider appear on the line: WHITE note cards "text frame · JSON" and GREEN crates "binary frame · sound".
SAY: Counter three is different. The WebSocket at slash W S slash voice is a phone line. It plugs in when the call starts and stays plugged in for the whole call. Either side may talk at any moment. Two kinds of thing travel on it: text frames, which are small JSON notes, and binary frames, which are raw sound.

SHOW: V-R (from E1) for a moment: "letters vs a phone call". Two surprise notes pop onto the line
mid-call: "a tool started", "the caller interrupted".
SAY: Why does a call need a phone line, and not letters? Because sound flows both ways at once, for minutes, and surprises arrive in the middle: a tool started, or the caller interrupted.

SHOW: The page's only arrow goes to door 8765; ghosted arrows page → retrieve and page → Nova are
struck RED. Born-on stamp: "10-19 · Marco · page + bridge (206 lines then, 343 now)"; "moved into
`src/web` the same day (Nadir)".
SAY: The page never talks to retrieve or to Nova itself. It only visits these three counters, all behind one door. Marco built this page and its bridge on 19 October: 206 lines then, 343 now.

SHOW: Quick check q2: "Which counter does the page visit first?" → at "Counter one.": "Counter 1,
`GET /`".
SAY: Quick check: which counter does the page visit first? Counter one. Before anything else, it needs the page itself.

---

## S03 · The page loads — `s03_page_loads.py` · `PageLoads`

SHOW: The GREY browser window fills: `index.html` arrives, asks for `style.css`, the images and
`app.js` (`defer`). Side panel (MEASURED `wc -l`): `index.html 87 · app.js 317 · mic-worklet.js 37 ·
style.css 51`. Three GREY chips struck through: "React", "build step", "package.json". One WHITE chip:
"CI still lints these files: `npx eslint@10.15.0 src/web/static` (E11)". Course tag "L18 · 17:46
Why a framework".
SAY: Here is the whole frontend. An 87-line HTML page, a 317-line script, a 37-line audio worklet, and 51 lines of style. Plain HTML and JavaScript, with no React, no build step, and not even a package file. A framework is a road we did not take. Still, CI lints these exact files with ESLint, fetched on the fly.

SHOW: Three-row card "backend = ?": (1) web dev: everything behind the browser — bridge, voice
library, retrieve; (2) team docs: a voice *provider* (Nova, OpenAI Realtime) → in this episode "a
phone line" (S07); (3) your question: the retrieve service → E4. Tag TEAM NOTES (`README.md:7`).
SAY: And the backend? The word has three meanings here. In web development, it is everything behind the browser: the bridge, the voice library, and retrieve. In the team's docs, a backend is a voice provider, like Nova, and we'll call that a phone line. And in your question, the backend meant retrieve, which is episode 4.

SHOW: `app.js` runs top to bottom: buttons wired, empty states drawn, then one envelope to counter 2:
`GET /api/status`. The reply unfolds field by field (MEASURED, mock):
`{"server_ready": true, "provider": "Scripted fake (mock mode)", "mock": true, "knowledge_mode": "rag",
"retrieval_running": true, …}`. Arrows: `mock` → badge "Mock mode · no AWS"; `provider` +
`knowledge_mode` → provider line "Scripted fake (mock mode) · rag mode · no AWS"; `retrieval_running`
→ "Knowledge search connected".
SAY: The script runs top to bottom. It wires up the buttons, then sends one letter to counter two: API status. In mock mode the reply says the provider is the scripted fake, mock is true, and the knowledge mode is rag. The page turns those fields into what you see: the mock badge, the provider line, and Knowledge search connected.

SHOW: Inset: a knock on `retrieve:8080` with a stopwatch "≤ 0.35 s"; the comment `server.py:53`
"A configured URL is not evidence that the retrieval service is running". One split line, "real
`just up`": `"provider": "Amazon Nova 2.5 Sonic"`, `"mock": false`, no badge. Stamp "11-26 · Conny ·
mock badge (9604b41)".
SAY: How does the bridge know retrieve is running? It knocks on retrieve's port and waits at most 350 milliseconds. Its comment says it well: a configured address is not evidence that the service is running. With real Nova, the reply names Amazon Nova 2.5 Sonic, and the badge stays hidden. That badge is yours, from Milestone 4: a TF can tell mock from real at a glance.

SHOW: Chips: "web's health check: Compose asks `/api/status` every 5 s"; "CI runs the browser tests
only in mock mode (E11)". The microphone icon at the laptop's edge stays GREY: "not touched yet".
SAY: This same status letter is web's health check: Compose asks it every five seconds. It makes no AWS call. And notice the microphone: it hasn't been touched yet.

SHOW: Quick check q3: "Does loading the page cost anything on AWS?" → at "No.": "No: `/api/status`
only knocks on retrieve's door."
SAY: Quick check: does loading the page cost anything on AWS? No. The status check only knocks on retrieve's door.

---

## S04 · Your microphone becomes numbers — `s04_mic.py` · `MicToNumbers`

SHOW: V-B upper belt, station 1. Tracker lights `mic`. A WHITE sound wave enters the mic glyph; a
sampling comb drops GREEN dots; labels above "48 kHz" and below "Float32, −1.0 … +1.0". PURPLE tag
"48 kHz on your Mac: INFERRED (settle: AudioContext.sampleRate, capture L2)".
SAY: Now press Start. Sound is moving air pressure. A microphone measures it tens of thousands of times a second, and that is the sample rate. The browser hands us those measurements as decimals between minus one and one, usually 48,000 a second.

SHOW: Code panel `app.js:117` (reformatted, GREY tag):
`getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true},video:false})`.
A target card on the right, ORANGE outline: "Nova wants: 16 kHz · PCM16 · mono · little-endian".
SAY: Nova wants something else: 16,000 a second, as whole numbers in 16 bits, on one channel. Someone has to convert, every moment of the call.

SHOW: Station 2: the WHITE-outlined workshop `mic-worklet.js · 37 lines · audio thread`. Gloss card:
"a thread is one worker inside a program; the browser gives sound its own worker so the page can't
stutter it". Dots arrive in trays of 128 ("render quantum"). Tracker lights `worklet`.
SAY: That someone is the audio worklet: a tiny program on the browser's audio thread. A thread is one worker inside a program, and the browser gives sound its own worker, so the page can't make it stutter. The worklet receives the samples in trays of 128.

SHOW: The stepping foot at 48 kHz: `step = sampleRate / 16000 = 3`; each footfall lands exactly on a
dot (label `frac = 1`, no line); every third dot is kept. Then the same belt at 44.1 kHz:
`step = 2.756`; the foot lands between two dots, a straight line is drawn between them and the value
is read off it. PURPLE aside: "no low-pass filter before decimation: >8 kHz can alias; minor for
speech (INFERRED)".
SAY: At 48 kilohertz, the step is exactly three, so it simply keeps one value in three. On a 44.1 kilohertz mic, the moments it wants fall between two samples. So it draws a straight line between the two neighbours and reads the value off the line. That is resampling.

SHOW: Stamping: the value clamped to [−1, 1], then `×32768` if negative, `×32767` if positive; a
ruler −32,768 … 0 … 32,767. Station 3: kept values drop into a crate with 512 slots; counter
"12 trays of 128 in → 1 crate out". Crate label "512 samples · 1,024 bytes · 32 ms". The workshop's
hand lets go of the crate: `postMessage(out.buffer, [out.buffer])` — "transferable: handed, not
copied". Code `mic-worklet.js:8-10, 22, 28`.
SAY: Each kept value is stamped into a 16-bit whole number, from about minus 32,000 to plus 32,000. Then 512 of them fill one crate: 1,024 bytes, or 32 milliseconds of your voice. The worklet hands the crate to the page without copying it.

SHOW: Station 4: the send gate with four lamps: "call alive", "`ready` received", "socket open",
"`bufferedAmount < 500000`". Code `app.js:129` (reformatted). The waiting pile on the dock passes the
500,000 mark; the next crate falls into a RED bin "dropped, not held". RED errata card:
"`design.md:626` says *holds frames back* → the code drops them". Tracker lights `app.js`.
SAY: Then app dot J S sends it as one binary frame, but only if four lamps are lit. The call is alive, ready has arrived, the socket is open, and less than 500,000 bytes are still waiting, about 15 seconds of audio. Otherwise the crate is dropped, not saved. Our design doc says frames are held back, but the code drops them.

SHOW: The audio graph as a pedal-board: mic → worklet → a gain knob turned to **0** → speakers.
PURPLE tag on the knob: "why gain 0: INFERRED (settle: Web Audio spec)". `echoCancellation:true`
highlighted with a note "remember for S10". Stamp "10-19 · Marco · worklet unchanged since
(git diff empty)".
SAY: One odd part of the audio graph: the worklet feeds a volume knob turned to zero, and then the speakers. The worklet only runs while it is connected toward an output, and zero volume keeps you from hearing yourself. That reason is our inference. Also note that the browser's echo cancellation is switched on: remember it for barge-in. And the worklet is still, byte for byte, Marco's original from 19 October.

SHOW: The frame meter at the right, with the arithmetic card (MEASURED arithmetic):
"48,000 floats in → 16,000 integers out · 16,000 / 512 = 31.25 crates/s · 31.25 × 1,024 = 32,000 B/s ·
500,000 / 32,000 ≈ 15.6 s". Crates ride the PINK line toward `/ws/voice`; tracker lights `/ws/voice`.
SAY: Now read the meter. Sixteen thousand samples a second at 512 per crate makes 31.25 crates a second. That is 32,000 bytes a second, going up the line.

SHOW: The caller stops talking: the wave goes flat, the crates go flat (empty dots) but keep coming.
Far right, a ghosted ORANGE Nova with a GOLD coin slot that ticks with every crate.
SAY: Pause and think. You stop talking. How many bytes a second leave your laptop now?
PONDER(8 s, "You stop talking.\nHow many bytes a second leave your laptop?")

SHOW: Answer card: "Still ≈ 32 KB/s. Silence is streamed. Nova bills input for the whole session."
Tag TEAM NOTES (`TEAM_SETUP.md:659`). The GOLD slot keeps ticking.
SAY: Still about 32,000. Silence is streamed too, and that is how Nova hears that you have stopped. And Nova bills input for the whole session, silence included.

---

## S05 · Opening the line — `s05_open_line.py` · `OpeningTheLine`

SHOW: A sequence diagram with three lanes: page, bridge, Nova (ghosted ORANGE). Step ①
`fetch('/api/status')` "is anyone home?"; a RED branch "The local server is not running…" with a
crossed-out microphone prompt. Step ② `getMic()`: a schematic permission bubble (`illustration`).
Code `app.js:191-193`.
SAY: Here is what Start does, step by step. First, the page asks the bridge: is anyone home? If not, it stops right there, with an error and no microphone prompt, so nobody grants the microphone to a server that isn't there. Only then does it ask for your mic.

SHOW: Step ③: amber pill "Connecting"; `new WebSocket('ws://localhost:8765/ws/voice')`,
`binaryType = 'arraybuffer'`; a WHITE stopwatch set to 20 s starts. Code `app.js:197-203`.
SAY: Next, the pill turns amber, Connecting, and the page opens the WebSocket to slash W S slash voice. At the same moment, it starts a 20-second stopwatch.

SHOW: Step ④ the handshake: an HTTP request carrying `Origin: http://localhost:8765`; the WHITE
bouncer checks it; `101 Switching Protocols`; the PINK double line opens. A 5-second chip only:
"a foreign page gets 403 at the handshake · see E1".
SAY: A WebSocket starts life as an ordinary HTTP request that asks to switch protocols. The bouncer checks the Origin, as in episode 1, and the answer is 101, switching protocols: the line is open.

SHOW: Step ⑤: the bridge builds the session, sends `status` ("Connecting to the voice agent…"),
starts the provider (the Nova lane lights: chip "S08 opens this box"), then sends `ready`. Step ⑥:
the stopwatch stops; the fourth lamp of V-B lights; pill green "Connected", "I'm listening".
SAY: Then the bridge builds the voice session, sends a status note, and starts the provider. When the provider is up, it sends ready. The page stops the stopwatch, lights the last lamp, and says I'm listening.

SHOW: The measured exchange (MEASURED, mock scratch run):
`0.023s <- handshake ok (101)` · `0.023s <- {"type": "status", …}` · `0.023s <- {"type": "ready",
"provider": "fake", "knowledge_mode": "rag", "input_sample_rate": 16000, "output_sample_rate": 16000}`.
Underneath, Nova's version (READ IN CODE, `config.py:13-14`): `"provider": "nova"`,
`"output_sample_rate": 24000` highlighted. Chip "Nova: 1–3 s (`app.js:13` comment)".
SAY: In mock mode, all of this takes 23 milliseconds. With Nova, the code's own comment says one to three seconds. Now look at ready closely. It carries the provider and two sample rates. The fake says its output is 16,000 a second. Nova would say 24,000.

SHOW: Card "`ready` is a contract": Nova 24 kHz · fake 16 kHz · OpenAI 24 kHz. Code `app.js:210`
`state.playbackRate=Number(msg.output_sample_rate)||24000`.
SAY: So ready is a contract. It tells the page the one thing it must not assume: the rate of the reply. The same page plays Nova, the fake, or OpenAI correctly, because it reads that number.

SHOW: The stopwatch, with `READY_TIMEOUT_MS=20000` (`app.js:13-15`) and a stamp "11-27 · Marco ·
fa6dae7". A ghost page stuck on "Connecting…" with a clock spinning, struck RED.
SAY: And the stopwatch? A stuck provider used to leave the page on Connecting forever. Marco's 20-second timer, from late November, turns that silence into a clear error.

SHOW: The V-B lower belt fills for the first time, right to left: each arriving binary frame becomes
an `AudioBuffer` stamped "16 kHz (mock)" / "24 kHz (Nova)" and is laid on a ruler "AudioContext
clock": the first one 55 ms ahead of "now" (gap marker), each next one exactly where the previous
ends. Code `app.js:141-142`. PURPLE tag "why 55 ms: INFERRED". The orb pulses: "Speaking".
SAY: How is a reply played? Each binary frame becomes a small audio buffer made at the output rate. It is scheduled exactly where the previous one ends: back to back, with no gaps and no clicks. The first one goes 55 milliseconds into the future, so it is never scheduled in the past, and that reason is our inference. While buffers sit on the clock, the orb pulses: Speaking.

SHOW: Ponder card over the belt.
SAY: Pause and think. Suppose the page hard-coded 24,000, and you run the mock demo. What does its beep sound like?
PONDER(8 s, "The page hard-codes 24,000 and you run just demo.\nWhat does the beep sound like?")

SHOW: Answer card (READ IN CODE `fake.py:18, 25-28`; arithmetic MEASURED): "16 kHz audio played at
24 kHz: 0.6 s at 440 Hz → 0.4 s at 660 Hz · ≈ 7 semitones up". Two waveform bars, one squeezed.
SAY: Faster and higher. The fake sends 16,000 samples a second. Played at 24,000, its beep of 0.6 seconds at 440 hertz lasts 0.4 seconds at 660 hertz, about seven semitones up. That is why ready carries the rate.

SHOW: Quick check q4: "What does the page do with `knowledge_mode` from `ready`?" → at "Nothing.":
"Nothing: the `ready` handler reads only `provider` and `output_sample_rate` (`app.js:210`)."
SAY: Quick check: what does the page do with knowledge mode from ready? Nothing. The ready handler only uses the provider name and the output rate. The rag mode on the provider line came from the status letter.

---

## S06 · States the TF will click — `s06_states.py` · `PageStates`

SHOW: V-E3b builds state by state, each a rounded WHITE box with its pill and headline: Ready
("Ready when you are") → Preparing ("Preparing your microphone…") → Connecting (amber) → Listening
(green "Connected", "I'm listening") ⇄ Speaking (orb pulses) and ⇄ Muted ("Microphone muted") →
Ended ("Conversation ended"). Each arrow lights as it is named.
SAY: All of this shows up as states. The page is a small state machine: it is always in exactly one state, and every click or message moves it. Ready. Preparing your microphone. Connecting. Listening, which flips to Speaking while a reply plays, or to Muted. And finally, Conversation ended.

SHOW: Seven RED exit arrows arrive one by one on a RED box "Unavailable" (pill "Unavailable", error
box): bridge down at Start · mic blocked / not found · no `ready` in 20 s (WHITE stopwatch) · an
`error` message · `ws.onerror` · line closes before `ready` · close ≠ 1000 after `ready` ("The call
was interrupted"). Stamp "10-19 · Marco" on the box; small "M4" stamps on the messages.
SAY: Seven red arrows lead to one box: Unavailable. The bridge is down at Start. The microphone is blocked or missing. No ready within 20 seconds. An error message from the bridge. A socket error. The line closes before ready. Or it closes abnormally after ready. The Unavailable state is Marco's, from his first page, and Milestone 4 made every exit say something specific.

SHOW: Stamp "11-23 · Conny · provider errors reach the page (e1c28af)", with `server.py:314-320`
(catches `SystemExit`; fixed error text, the exception only in the server log). A small note on the
`onerror` arrow: "sets `sawError` → both `onclose` branches stay silent (`app.js:33, 222-223`)".
PURPLE tag "a dropped bridge lands on onerror: INFERRED (settle: exercise 7)".
SAY: Your commit made provider errors reach the page, including an expired SSO login, which Python raises as a system exit. One subtlety: if the bridge dies mid-call, the browser may report a socket error first. Then the page says the local voice server is unavailable, not that the call was interrupted. That depends on how the line closes, and exercise 7 settles it.

SHOW: The robot's view: the same page with 18 `data-testid` name tags appearing (monospace): 15 from
`index.html`, 3 stamped by `app.js` (`transcript-message`, `tool-call`, `source-item`). A
Playwright "hand" clicks `start-call` and checks `connection-pill`,
`tool-call[data-status=finished]`, `transcript-message` × 2, `source-item` × 5. Stamp "11-23 · Marco ·
e4c7a50". Chip "fake microphone: Chromium plays a WAV (E11)".
SAY: Now the robot's view. Eighteen elements wear name tags called data test I Ds. A test finds the Start button by its tag, a name that doesn't change when the design does. The system tests drive a real Chromium with a fake microphone that plays a recorded file, and episode 11 shows them in full.

SHOW: The time-travel beat, code panel `tests/system/test_user_flows.py:152-163`:
`page.clock.install()` · `page.route_web_socket("**/ws/voice", lambda ws: None)  # accepted, then
silent` · `page.clock.fast_forward("00:21")` · `expect(page.get_by_test_id("error-box"))
.to_contain_text("Could not connect to the voice provider")`. A clock dial spins 21 s in an instant;
the error box appears.
SAY: One test is lovely. It installs a fake clock, fakes a WebSocket that accepts and never speaks, presses Start, and fast-forwards 21 seconds in an instant. The error box appears. That is how CI tests a 20-second timer without waiting 20 seconds.

SHOW: M4 card "deliverable 2a · Frontend wired to the API": states ✓ · `data-testid`s ✓ · mock badge ✓
· ask in writing (E4) ✓ · error states ✓ · 60–90 s real-voice recording ✗ (open, E12). Under it the
two TF questions with one-breath answers: *Where is the voice agent?* "A Python library inside the
`web` container." *How does the page talk to it?* "One WebSocket, `/ws/voice`: 1,024-byte audio
frames up; audio plus JSON notes down." Tag TEAM NOTES.
SAY: This is Milestone 4's frontend deliverable, and everything is done except the short real-voice recording. Here are two questions the TF may ask. Where is the voice agent? A Python library inside the web container. How does the page talk to it? One WebSocket: audio frames up, audio and JSON notes down.

SHOW: Quick check q5: "Your SSO login expired. You press Start. Which RED arrow?" → at "Usually":
"The `error` message: 'Could not connect to the voice provider…' (the bridge catches `SystemExit`)."
SAY: Quick check: your SSO login expired an hour ago, and you press Start. Which red arrow do you take? Usually the error message, Could not connect to the voice provider, because the bridge now catches that exit.

SHOW: Final frame of Part 1: the complete state machine on the left; on the right the PINK double
line disappearing into the BLUE `web` box; the question in YELLOW: "Every 32 ms a frame goes into
`web`. What happens to it in there?"
SAY: The page has done its part. Every 32 milliseconds, a frame goes into web. What happens to it in there?

---

## S07 · Brain vs phone line — `s07_brain.py` · `BrainAndPhoneLines`

SHOW: Part 2 opens: zoom through door 8765, counter 3, into `web`. Tracker lights `bridge`, then
`VoiceSession`. The bridge hands each incoming crate to one object. V-E3c builds: the large
lighter-BLUE box `VoiceSession` (the brain) listing `transcripts`, `tool_calls`, `audio_queue`,
`barge_in`, intake memory, language, `close()`. Code `voice_session.py:1-4` (docstring).
SAY: Through door 8765, counter three. The bridge hands every frame to one Python object, and that object is shaped like this: one brain, many phone lines. The brain is Voice Session. It owns everything that must be the same whichever model answers: the transcript, the list of tool calls, the audio queue, the barge-in flag, the intake rules, the language, and how to close safely.

SHOW: Four thinner boxes slide in below: `NovaSonicSession`, `OpenAIRealtimeSession`,
`ElevenLabsSession`, `FakeSession` (dashed, tag FAKE), label "provider (the docs say *backend*)".
Five plugs hang from the brain: `start`, `start_audio`, `send_audio`, `_send_tool_result`,
`_close_transport`; each line has five sockets. Code `voice_session.py:76-94` (`@abstractmethod` × 5).
SAY: A phone line, or transport, only knows how to talk to one company's model. It must provide five things: start, open the audio, send audio, send a tool result, and hang up. Python's abstract base class is the template that refuses to build a phone line with a missing socket.

SHOW: To the right, a phone book `PROVIDERS` with four rows `name → "module:ClassName"`; the variable
`CAREONEX_VOICE_PROVIDER` (default `nova`) picks a row; only then a module is pulled off a shelf
(lazy `importlib.import_module`, `providers/__init__.py:19-28`). The OpenAI module stays on the shelf.
SAY: The lines live in a registry: a phone book, looked up by name from an environment variable, and the default is Nova. A module is imported only when its row is chosen, so the OpenAI library is never loaded for a Nova call.

SHOW: Table under the diagram, Nova (default) vs fake: line to the model "Bedrock bidirectional
stream" / "none: scripted in-process"; in/out rate "16 / 24 kHz" / "16 / 16 kHz"; "please run a tool"
`toolUse` / "scripted, but the lookup is a **real** HTTP call to retrieve"; barge-in signal
`{ "interrupted" : true }` / "—". GREY line: "two more lines for comparisons: OpenAI Realtime,
ElevenLabs". Stamp "11-23 · Conny · fake provider (eacd413)".
SAY: Why several lines? OpenAI and Eleven Labs are there for comparisons: the same prompt and the same tools, and only the model changes. But the line that matters for Milestone 4 is your fake one. It has no model at all, and its question and its beep are scripted. Yet its lookup is a real HTTP call to retrieve.

SHOW: Ponder card beside the switchboard.
SAY: Pause and think. CI has no AWS credentials. How can a robot still click through a whole voice call?
PONDER(8 s, "CI has no AWS credentials.\nHow can a robot still click through a whole voice call?")

SHOW: Answer: the FAKE line plugs into the brain's five sockets; everything above it (bridge, brain,
tools, the real HTTP lookup) glows "real". Code `server.py:210-211`: the mock guard
(`CAREONEX_MOCK=1` with any provider but `fake` refuses to start).
SAY: The registry swaps in the fake phone line. Everything above it, the bridge, the brain, the tools and the real lookup, stays real. And a guard makes sure that mock mode can never dial a real provider.

SHOW: Preflight beat: two hosts side by side. Laptop CLI: "check credentials, then dial". Bridge:
"skip preflight" with the reason (`server.py:198-213` docstring): SSO users have `~/.aws/config` but no
`~/.aws/credentials`; "the real check happens when Nova starts (S08)".
SAY: One difference between hosts. The laptop command line checks credentials before dialling. The bridge skips that on purpose, because SSO users have an AWS config file but no credentials file. The real check happens when Nova starts.

SHOW: The ribbon jumps back to 10-18: two Conny lane marks, `f830a56` "registry" and `191fb7e`
"VoiceSession". Bars: `session.py` 635 → 263 lines, `voice_session.py` 0 → 476 ("the brain moved
out of the phone line"). Tag MEASURED (`git show --numstat`).
SAY: You built this split on 18 October, in two commits. The first made the registry. The second pulled the brain out of the Nova phone line: the Nova file shrank from 635 lines to 263, and the new Voice Session file was born at 476.

SHOW: Quick check q6: "The browser sends 16 kHz. What happens for OpenAI (24 kHz)?" → at "It
resamples": "The bridge resamples each frame first (`server.py:305-307`)."
SAY: Quick check: the browser always sends 16 kilohertz. What does the bridge do for OpenAI, which wants 24? It resamples each frame first. For Nova and the fake, it doesn't need to.

---

## S08 · Russian dolls: Nova's events — `s08_brackets.py` · `EventBrackets`

SHOW: Stage 0. A WHITE badge "SSO session (~/.aws)" (E0 chip) is copied into three sticky notes,
names only: `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_SESSION_TOKEN` (values never shown).
GREY side card: "boto3 (Knowledge Base, E4) ≠ `aws_sdk_bedrock_runtime` (Nova stream, pinned
`<0.2.0`)". PURPLE tag "boto3 can't keep sending while Nova talks: INFERRED". Code
`credentials.py:1-3`.
SAY: Before the first event come the credentials. The usual AWS library, boto 3, sends a request and reads a reply. Nova Sonic needs a line that both sides talk on at once, so AWS ships a separate, still experimental package for it. That package only reads keys from environment variables, so a short credentials module copies your SSO session's keys there. If your session has expired, it tells you to log in again.

SHOW: The thick PINK double line opens from `web` across the dashed ORANGE boundary to the ORANGE
box "Nova 2.5 Sonic · AWS": `https://bedrock-runtime.us-east-1.amazonaws.com`, model
`amazon.nova-2-5-sonic`. Tracker lights `Nova`. Small envelopes start to ride it.
SAY: Then the line opens: one long-lived, two-way stream from web to Bedrock, model Nova 2.5 Sonic. On it travel small JSON messages called events. Like a radio protocol, every event says which conversation and which part it belongs to.

SHOW: V-C, two columns "we send" / "Nova sends", time running down. The outermost ORANGE frame opens
with the envelope `sessionStart` (MEASURED JSON): `"maxTokens": 256, "topP": 0.9, "temperature": 0.7`,
`"endpointingSensitivity": "MEDIUM"`. Label "session ⊃ prompt ⊃ content".
SAY: The events nest like Russian dolls. A session holds a prompt, and a prompt holds content blocks. We open the session with its settings: max tokens of 256 keeps replies short, and endpointing medium sets how long a pause counts as you're done.

SHOW: The `prompt` frame opens inside it with `promptStart` (MEASURED JSON, trimmed):
`"sampleRateHertz": 24000`, `"voiceId": "matthew"`, `"tools": [lookup_program_info,
intake_next_question, save_intake, set_conversation_language]`. A UUID tag `<prompt-uuid>` hangs on
the frame.
SAY: Next we declare the prompt: text and audio out, at 24 kilohertz, in the voice called Matthew, with four tools that Nova may call.

SHOW: A SYSTEM text block opens, fills with a long WHITE scroll "7,944 characters", and closes at once.
Tag `<system-uuid>`.
SAY: Then the system prompt goes in as one closed block: 7,944 characters of instructions.

SHOW: A USER AUDIO block opens (`contentStart`, role USER, `"interactive": true`, 16000, base64) and
stays open; tag `<audio-uuid>`. `audioInput` envelopes stream into it at 31 a second, each a GREEN
crate in a WHITE envelope. Code `session.py:100-107` (`base64.b64encode`).
SAY: Then we open one user audio block, and we never close it until hang-up. Every 32-millisecond frame becomes an audio input event. JSON can't carry raw bytes, so they are written out as base 64 text.

SHOW: Quick check q7 with the size inset (MEASURED): one GREEN crate "1,024 bytes" → "1,368 base64
characters" → a WHITE envelope "1,519-byte event". Meter: "≈ 47 KB/s to Nova vs 32 KB/s from the
browser" (INFERRED arithmetic, 31.25 × 1,519).
SAY: Quick check: 1,024 bytes of your voice go into the WebSocket. How many bytes leave web toward Nova? About 1,519. Base 64 makes the bytes a third bigger, and the JSON wrapper adds the rest. That is about 47 kilobytes a second, instead of 32.

SHOW: Right column, Nova's blocks (PURPLE note "event names as our reader expects them; not yet
watched live"): `contentStart` USER → `textOutput` "What is the income limit for MLTSS in New
Jersey?" (YELLOW); `contentStart` ASSISTANT `generationStage: SPECULATIVE` → `textOutput` →
`audioOutput` × N (GREEN crates); a `toolUse` card walks off through a door marked "E4".
SAY: Nova answers on the same line. First, what it heard you say. Then what it is about to say: we record that speculative copy, so the bubble appears as the voice starts. Then the audio itself. And sometimes, a request to run a tool, and that door leads to episode 4.

SHOW: Card: "Our code: no speech recognition · no reasoning · no speech. Nova: all three. We move
bytes and keep rules."
SAY: Notice what our code does not do. There is no speech recognition, no reasoning, and no voice in it. Nova does all three. We move bytes, and we keep rules.

SHOW: The frames close from the inside out: `contentEnd` (audio) → `promptEnd` → `sessionEnd`
(preview, chip "S11").
SAY: At hang-up, the dolls close from the inside out: the audio block, then the prompt, then the session.

SHOW: Quick check q8: "Does Nova ever see our browser?" → at "No.": "No. One stream from `web`; the
browser's line ends at the bridge."
SAY: Quick check: does Nova ever see our browser? No. Nova sees one stream from the web container. The browser's line ends at the bridge.

---

## S09 · Two loops and a poll — `s09_two_loops.py` · `TwoLoopsAndAPoll`

SHOW: Inside the `web` box, a horizontal timeline 0 → 1.2 s. The main lane, the receive loop: each
incoming crate passes three checks ("not empty", "≤ 65,536 bytes", "even number of bytes") and goes
to `session.send_audio`; a WHITE `stop` note ends the lane. Code `server.py:295-311`. Tracker lights
`bridge`.
SAY: Back inside web, the bridge runs a few jobs at once. The main one receives your frames. Each frame is checked: not empty, not too big, and an even number of bytes, because every sample takes two. Then it goes to the session's send audio. A stop note ends the loop.

SHOW: Gloss card "asyncio: one worker juggles everything · one cook, several pots". Upper lane
`stream_speech`: a worker waits at the `audio_queue` hatch with a dial "≤ 0.07 s"; whenever a crate
drops in, it is carried straight out to the PINK line. Code `server.py:248-259`.
SAY: All of these jobs share one worker. That is async I O: one cook watching several pots. The second job is stream speech. It waits at the audio queue, at most 70 milliseconds at a time, and the moment a crate of reply drops in, it carries it straight out to the WebSocket.

SHOW: Lower lane `stream_updates`: a lighthouse sweeping every 0.12 s (tick marks at 0.12, 0.24,
0.36 …); at each sweep it reads a whiteboard with three lists, `transcripts`, `tool_calls`,
`_intake_details`, and sends a WHITE note for anything new. Code `server.py:261-293` (`await
asyncio.sleep(0.12)`).
SAY: The third job is stream updates: a lighthouse that sweeps every 120 milliseconds. Each sweep reads three Python lists, the transcripts, the tool calls and the intake details, and sends a note for anything new or changed.

SHOW: A third lane underneath, "Nova reader (voice package, started in `start()`)": an envelope
arrives on the ORANGE line, is unwrapped (base64 → bytes) and dropped into the `audio_queue` hatch;
a text envelope is written onto the whiteboard; a `toolUse` starts a dashed "E4" mini-lane. Caption:
"four cooks, one kitchen: three are the bridge's, one belongs to the voice package". Code
`nova_sonic/session.py:98, 109-151`.
SAY: The fourth job belongs to the voice package: the Nova reader, started when the session starts. It reads every event Nova sends. Audio is decoded from base 64 and dropped into the queue. Text is appended to the transcript list. A tool request starts a small tool task. Four cooks, one kitchen.

SHOW: The arrow that is not there: a dashed RED "✗" where a line from the voice package to the
WebSocket would be. The voice package only appends to lists and puts crates on a queue; the bridge's
lanes read them. Three hosts (CLI, smoke, browser) light under the voice package. Stamp "10-19 ·
Marco · two loops and the 0.12 s poll in the first bridge".
SAY: Now the important absence. The voice package never calls the bridge. It only appends to lists and puts crates on a queue, and the bridge polls. That is why the same voice code runs in the laptop command line, the smoke test and the browser, without ever knowing what a WebSocket is.

SHOW: A turnstile labelled `asyncio.Lock` between the two bridge lanes and the line: one frame through
at a time. Code `server.py:225-235`.
SAY: Two jobs write to one socket, so a lock acts as a turnstile. A JSON note and an audio frame are never written at the same moment.

SHOW: The polling-window beat: on the timeline a lookup record appears on the whiteboard at 0.31 s
(`running`) and gets its output at 0.33 s, both between the ticks at 0.24 and 0.36.
SAY: Pause and think. A lookup starts and finishes between two sweeps. What does the page see?
PONDER(8 s, "A lookup starts and finishes between two polls.\nWhat does the page see?")

SHOW: The sweep at 0.36 sees only `finished`. Code `app.js:58-74` comment ("a fast lookup can finish
between two polls"); `fake.py:22` `LOOKUP_PAUSE_S = 0.4`; stamp "11-23 · Marco · tool line on first
update (523571f)".
SAY: Only finished. A poll can miss the middle of a story. That is why the page creates a tool line from whichever update arrives first, and why the fake pauses 0.4 seconds inside its lookup.

SHOW: The real mock call on the timeline, label "shown 10× slower" (MEASURED, two runs, same order):
`ready` 0.02 s; caller frames flowing; at 0.63 s one sweep carries the user transcript and `tool
running`; at 0.92 s six 3,200-byte beep crates go out; at 0.99 s the next sweep carries the assistant
transcript and `tool finished`. Label "audio didn't wait for the lighthouse".
SAY: Here is the real mock call, slowed down. At 0.63 seconds, one sweep carries your transcript and the tool running. At 0.92, six crates of beep go out. Only at 0.99 does the next sweep carry the answer text and tool finished. The audio overtook the note, because it doesn't wait for the lighthouse.

SHOW: Quick check q9: "In a real Nova call, do source cards beat the voice?" → at "Probably yes.":
"Usually: Nova must receive the tool result, then generate speech." PURPLE tag "INFERRED until
capture A9 · E4 opens here".
SAY: Quick check: in a real Nova call, will the source cards beat the voice? Probably yes. Nova must first receive the tool result and then generate speech, so the next sweep usually shows the sources first. That is our inference, and episode 4 opens right there.

---

## S10 · Talking over each other — `s10_barge_in.py` · `BargeIn`

SHOW: The V-B lower belt from S05, now full: several seconds of reply crates queued in `web`'s
`audio_queue` and scheduled on the browser's clock ruler. Nova's ORANGE box shows a "generating"
bar running ahead of the "playing" bar ("faster than real time").
SAY: Callers interrupt. An interruption has to be handled at both ends, because Nova makes speech faster than real time. By the time you cut in, seconds of reply may already sit in the queue in web and on the browser's clock.

SHOW: Hop ① (PINK numbered circle): a YELLOW bubble on the still-open USER audio line; Nova's
"generating" bar stops.
SAY: Hop one. You speak over Nova. Remember that the user audio block never closed, so Nova is always listening. It notices you, and stops generating on its side.

SHOW: Hop ②: a WHITE card `{ "interrupted" : true }` (`config.py:19-20`) or a `contentEnd` with
`stopReason: INTERRUPTED` rides back; the Nova reader turns either into `handle_barge_in()`
(`session.py:131-134, 143-146`).
SAY: Hop two. Nova says so on the stream, with an interrupted marker, or with a content end whose stop reason is interrupted. The Nova reader turns either one into a call to handle barge in.

SHOW: Hop ③: in `web`, the brain's flag `barge_in = True` (`voice_session.py:104-113`);
`stream_speech` sees it within its 0.07 s wait, tips `audio_queue` into a RED bin, clears the flag,
and sends `{"type":"interrupt"}` through the lock (`server.py:250-254`).
SAY: Hop three. The brain sets a flag. Within 70 milliseconds, stream speech sees it, tips the whole audio queue into the bin, clears the flag, and sends the page an interrupt note.

SHOW: Hop ④: in the browser, `clearPlayback()` (`app.js:132, 214`) stops every buffer on the clock
ruler; the lower belt tips into a RED bin; `playbackAt` resets; the orb stops.
SAY: Hop four. In the browser, clear playback stops every buffer already laid on the clock, and resets it, so the next reply starts fresh with its 55-millisecond lead.

SHOW: Ponder card over the four hops.
SAY: Pause and think. On a barge-in, who stops the speech: Nova, or us?
PONDER(8 s, "On a barge-in, who stops the speech —\nNova or us?")

SHOW: Answer: "Both." Nova's bar stopped; two RED bins (bridge, browser). Test chip
`test_barge_in.py::test_interrupted_text_clears_queued_playback`.
SAY: Both. Nova stops making it, and we throw away what it already made: once in the bridge, and once in the browser. A unit test pins the queue drain.

SHOW: Side card, no animation: "browser: `echoCancellation: true`" vs "laptop CLI: its own
`EchoGate()` (built only in `DuplexAudio`) · the k = 0.03 story: exercise 9". PURPLE tag "browser
needs no gate: INFERRED".
SAY: One more thing. Why doesn't the assistant hear itself through your speakers? In the browser, echo cancellation is on. The laptop command line has no browser, so it has its own echo gate, and the exercises tell that story.

SHOW: Quick check q10: "You mute. Does Nova still get frames?" → at "Probably yes.": "Probably: silent
frames keep flowing." PURPLE tag "INFERRED · capture L2b counts them".
SAY: Quick check: you mute the microphone. Does Nova still receive frames? Probably yes. A muted track feeds the worklet silence, so silent frames keep flowing. That one is our inference, until we count them.

---

## S11 · Ending a call, and the 8-minute wall — `s11_ending.py` · `EndingACall`

SHOW: The "End call" button pressed. Three lanes. Page lane: `{"type":"stop"}` → close the socket →
stop the mic tracks → close the AudioContext → pill "Ready", headline "Conversation ended". Code
`app.js:147-169`.
SAY: Ending is a small protocol too. You press End call. The page sends a stop note, closes the socket, releases the microphone, closes its audio clock, and says Conversation ended.

SHOW: Bridge lane: leave the receive loop → cancel both loops → `await session.close()`
(`server.py:323-336`). Brain lane: a WHITE clock "4 s": "any tool still running may finish"; an
intake save in flight lands as a GREEN file just in time. Code `voice_session.py:288-309`
(`timeout=4.0`) and its comment "A caller may press Enter immediately after confirming their number…".
SAY: The bridge leaves its receive loop, cancels its two jobs, and asks the session to close. Here is the one subtle rule, and it is kindness to data. If a caller hangs up a second after confirming their callback number, the save may still be running. So close waits up to four seconds for running tools.

SHOW: The V-C frames close from the inside out: `contentEnd` (audio) → `promptEnd` → `sessionEnd` →
close (`session.py:164-174`).
SAY: Then the phone line hangs up, and the dolls close from the inside out.

SHOW: A timeline to 9 minutes with a PURPLE dashed wall at "~8 min (TEAM NOTES, README:457)". GOLD
coins tick along at the input rate ("silence billed"). Chip "forgotten stream: under $0.20 (TEAM
NOTES) · written for Nova 2 Sonic; 2.5 price not in the repo".
SAY: Now the wall. The team's notes say a Nova session lasts about eight minutes, and that a forgotten open stream costs under 20 cents. Those notes were written for the older Nova 2 Sonic, and whether 2.5 costs the same isn't in the repo.

SHOW: At the wall, the INFERRED path drawn dashed PURPLE: Bedrock ends the stream → reader prints
"Error reading Sonic stream" and stops → the next sweep of `stream_updates` sees the reader done →
`error` "The voice service stopped. Check the server terminal." → the page's RED exit. Box: "No
timer, no reconnect, no renewal in our code." PURPLE note "settle: one silent real call for 9 min
(capture A9b)".
SAY: Nothing in our code handles the cap. There is no timer, no reconnect, and no renewal. What probably happens is this: Bedrock ends the stream, our reader logs an error and stops, the next sweep notices, and the page says the voice service stopped. That is our inference. One long, silent, real call would settle it, for under 20 cents.

SHOW: Quick check q11: "You close the tab mid-call. Does the Nova stream stay open?" → at "No.": "No:
`beforeunload` closes the socket; the bridge's `finally` hangs up." Code `app.js:256`.
SAY: Quick check: you close the tab mid-call. Does the Nova stream stay open? No. The page closes the socket as it unloads, the bridge sees the disconnect, and its cleanup hangs up.

---

## S12 · Recap and test yourself — `s12_recap.py` · `RecapTable`

SHOW: V-A replays one whole mock call in 20 seconds: GREEN crates up the PINK line, envelopes across
the ORANGE boundary, notes and crates back down; the tracker lights hop by hop.
SAY: Here is the whole call again, in twenty seconds. Numbers from the microphone. Crates on a held line. A bridge that forwards and polls. A brain with interchangeable phone lines. And Russian-doll events to Nova, and back.

SHOW: The "who decides" card, four columns filling one at a time: the page (when to send a frame:
the four lamps · when to give up: 20 s · playback timing: 55 ms lead, back to back · which state to
show) | the bridge (who may connect: `Origin` · which frames are valid · how often to look for news:
0.12 s · what error text the browser sees) | the voice package (which provider · the prompt and the
tools · the intake rules · waiting up to 4 s for tools on close) | Nova (when you've finished
speaking · what to say · when to call a tool · when you interrupted).
SAY: Who decides what? The page decides when to send a frame, when to give up, and when to play each chunk. The bridge decides who may connect, which frames are valid, and how often to look for news. The voice package decides the provider, the prompt and the tools, and the rules. Nova decides when you've finished speaking, what to say, when to call a tool, and when you interrupted.

SHOW: The journey strip (19 stages): 1–8 lit (Start and the mic → `/ws/voice` and `Origin` → session
and Nova stream → `ready` → frames → base64 `audioInput` → your transcript → `toolUse`), 9–17 ghosted
with an "E4" chip, 18 (Nova speaks → queue → binary frames → speaker) and 19 (end) lit.
SAY: On the journey strip, we have lit the first eight stages, from Start to Nova's tool request, and the last two: the spoken reply and the hang-up. The middle, from the tool call to retrieve and back, is episode 4.

SHOW: The message table fills row by row, each row with its arrow and the page's reaction icon:
up: binary (1,024 bytes, ~31/s, silence included) · `stop`; down: `status` (amber pill) · `ready`
(stop the 20 s timer, set the rate) · binary (schedule back to back, 55 ms lead) · `transcript` (a
chat bubble) · `tool` (a tool line, sources: E4) · `intake_state` (up to four validated fields) ·
`interrupt` (stop all scheduled audio) · `error` (a fixed sentence → error box).
SAY: And here is every message on the wire. Going up: binary audio, and stop. Coming down: status, ready, binary audio, transcripts, tool updates, intake state, interrupt, and error. Each one has a job on the page.

SHOW: V-R's three conversations as the final picture: browser ⇄ bridge (PINK, WebSocket), bridge ⇄
Nova (thick PINK, one stream), voice → retrieve (thin arrow, lit, chip "E4").
SAY: Three conversations make one call. The browser and the bridge talk on a WebSocket. The bridge and Nova talk on one two-way stream. And the voice package calls retrieve with one HTTP request per lookup. That thin arrow is next time.

SHOW: Test-yourself card, no tracker: the eight questions of the brief (`exercises.md` has the
answers), the first one highlighted. Then the clean final frame: the message table.
SAY: Test yourself. Where does the voice agent run, and which line of configuration puts it there? The answers, and seven more questions, are in the exercises. The voice agent is a library inside web. See you in episode 4, at the moment Nova says: let me check.
