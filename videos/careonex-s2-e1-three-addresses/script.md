# CareOneX S2 E1 · One program, three addresses — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`). Watch after S2 E0. Next: E3, E4.
Plan and every fact: `BRIEF.md` (this folder). Evidence per on-screen fact: `SOURCES.md`.

Audience: Conny first (knows RAG deeply, typed `just up` and `just demo`, new to infra), then any
teammate who knows Python and RAG. Goal: after E1 the viewer has **five words** (process, port,
request, name, connection) and **two guards** (fences, seal), each pinned to our own two containers,
and can explain why `localhost:8080` works on the Mac and fails inside `web`.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as
subtitles (Chinese above, English below). Repo facts at CareOneX `milestone4` @ `b75a300`.
Measured outputs come from the 2026-11-30 mock-mode scratch run (no AWS, no Docker; `checks/`).

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE) · CAPTURED LIVE (only after
Conny's captures L1/L1b/L7; until then the INFERRED or MEASURED tag stays).
Colours: containers and our code BLUE (voice agent lighter BLUE, tag LIBRARY) · doors/ports, URLs,
names and connection lines PINK · the laptop GREY · the question token YELLOW · envelopes WHITE ·
errors RED · AWS ORANGE (account boundary dashed) · money GOLD · INFERRED PURPLE · Conny `#9FB4FF`,
Nadir GOLD, Marco TEAL, Helen GREY on the ribbon only. Never TEAL for containers.

Conventions (as in S2 E3):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps,
  subtitle cues and the Chinese alignment). No abbreviations with full stops inside a SAY line.
- Spoken forms: ports and addresses in words ("port eighty-eighty", "eighty-seven sixty-five",
  "four forty-three", "zero dot zero dot zero dot zero", "one two seven dot zero dot zero dot one");
  status codes in words ("four twenty-two", "four oh one"); paths as words ("slash retrieve",
  "slash W S slash voice", "server dot py"). The screen keeps the exact spelling. PIDs, IPs and
  container ids are never read aloud.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)`
  (silent timer); the card is removed at the start of the next block. Five in the video.
- Quick checks: the question card appears with the SAY that asks it; the answer card replaces it
  at the anchor word of the answer ("It goes dark.", "No.", …). No timer.
- Journey tracker at the top (`terminal · laptop door · web · phone book · retrieve · (AWS)`):
  Part 1 lights terminal, laptop door, retrieve; Part 2 lights web and phone book; S10 lights
  `(AWS)` dashed ORANGE "M3 only". Not in S01's first blocks, not on S11's test-yourself card.
- Placeholders on screen: `<SERVICE_URL>`, `<API_KEY>`, `<TEAM_ACCOUNT_ID>`, `<LAN_IP>`, prompt
  `you@mac:~/AC215_CareOneX$`.

Parts: **Part 1 · One machine** = S01–S06; **Part 2 · Many machines** = S07–S11.

---

## S01 · Three addresses, one request — `s01_hook.py` · `ThreeAddresses`

SHOW: Cold open, no tracker. The JSON body, YELLOW, centre:
`{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}` (wraps before `"top_k"`).
SAY: Here is one small letter, the question this whole season follows. What is the income limit for MLTSS in New Jersey? Send me the top five passages.

SHOW: The body shrinks to a YELLOW token with an envelope, top left. V-A layout fades in: GREY laptop
(terminal top left, BLUE `web` with LIBRARY "voice agent" bottom left, BLUE `retrieve` centre with a
PINK door 8080), dashed ORANGE AWS area on the right third. PINK label 1 `http://localhost:8080/retrieve`
slides in; the token runs terminal → retrieve (no porter drawn yet). Stamp "M2 · 10-04". Tag READ IN
CODE `README.md:117`.
SAY: From a terminal on your Mac, it goes to localhost, port eighty-eighty, slash retrieve. The retrieve program answers.

SHOW: PINK label 2 `http://retrieve:8080/retrieve`; the token runs from `web`'s voice agent to
retrieve, with a small "?" where the phone book will be (S07). Code chip `docker-compose.yml:145`
`CAREONEX_RETRIEVE_URL: http://retrieve:8080`. GREY history chip: "`retrieve:8080` since 10-04 (voice
container) · from `web` since 10-19".
SAY: From inside the web container, the voice agent sends the very same letter to a different address: retrieve, port eighty-eighty. The same program answers.

SHOW: PINK label 3 `https://<SERVICE_URL>/retrieve` with a sticker `x-api-key: <API_KEY>`; the token
leaves the terminal, crosses into the ORANGE area and reaches a BLUE retrieve box inside a dashed
ORANGE FARGATE TASK outline (no load balancer or padlock yet). Stamp "M3 · 11-11 → 11-26" dashed; a RED
"deleted 11-26" stamp lands on the task. Chip "`<SERVICE_URL>` = placeholder".
SAY: And in Milestone 3, from the same terminal, the deploy guide sent it to an https address in the cloud, with a key in a header. Again retrieve answered, but a different running copy of it, on Amazon's machines. That service was deleted on November twenty-sixth, so its address here is a placeholder.

SHOW: Line 4, RED-outlined label `http://localhost:8080/retrieve` *from inside `web`*: the token
leaves the voice agent, makes a tiny U-turn inside `web`, knocks on a door that is not there and
bounces RED: "connection refused". Tag INFERRED (until capture L1b).
SAY: Now the strange one. Send the first address, localhost port eighty-eighty, from inside web. Connection refused. Same words, same program, and nobody answers.

SHOW: Card (serif, YELLOW): *"Same body. Same program. Three addresses work, one fails. Why?"* The
four labels stay small on the left, line 4 RED.
SAY: Same body, same program. Three addresses work, and one fails. Why? By the end of this episode you will name every hop on all four lines.

SHOW: Card "five words · two guards": five PINK chips `process` `port` `request` `name`
`connection`; two WHITE chips `fences` `seal`. Under them two rule chips: "everything today: laptop ·
mock mode · no AWS · free" and "cloud address = placeholder · service deleted 11-26". The journey
tracker slides in at the top.
SAY: To get there, we need five words: process, port, request, name and connection. And two guards: fences, and a seal. This is the dictionary episode, and later episodes use these words without explaining them again. Everything you see today runs on a laptop in mock mode, with no AWS and no cost.

---

## S02 · A program is a process — `s02_process.py` · `ProgramIsProcess`

SHOW: Tracker lights `retrieve`. Left: a GREY recipe card "program = a recipe on disk"
(`src/retrieve/`). Right: a pot on a flame "process = the recipe being cooked now", with a ticket
"PID". Glossary chip "PID: the ticket number the OS hands a running process".
SAY: Word one: process. A program on disk is a recipe. A process is that recipe being cooked, right now. The operating system gives each process a number, its P I D, like a ticket.

SHOW: V-E1a builds: BLUE `retrieve` container; inside it a BLUE-outline process box with PID badge
`[1]` (PURPLE INFERRED tag "PID 1: ENTRYPOINT's process · until capture L1" + GREY "see E6" chip),
label `careonex-retrieve serve`; inside it a uvicorn strip and a FastAPI card listing `GET /`,
`GET /health`, `POST /retrieve`, `POST /rerank`, `GET /corpus`, `GET /docs`. Code panel
`src/retrieve/Dockerfile:19-22` (`ENV PORT=8080`, `EXPOSE 8080`, `ENTRYPOINT ["careonex-retrieve"]`,
`CMD ["serve"]`) and `cli.py:24-28` (`uvicorn.run("careonex_retrieve.app:app", host="0.0.0.0",
port=args.port, …)`).
SAY: Retrieve's recipe is one command: careonex retrieve serve. In its container it is the first process, so its number should be one. It starts uvicorn, the web server that holds the door and speaks HTTP. Inside uvicorn sits FastAPI, which turns our Python functions into routes, like slash health and slash retrieve.

SHOW: A separate GREY terminal titled **"bare run on the laptop, no Docker"** (MEASURED) scrolls:
`INFO:     Started server process [8086]` · `CAREONEX_API_KEY is not set: the API key check is off` ·
`CAREONEX_MOCK=1: /retrieve answers from mock_corpus.json; no AWS calls` · `INFO:     Uvicorn running
on http://0.0.0.0:8080 (Press CTRL+C to quit)`. On the last line the PINK door 8080 on the container
edge lights up.
SAY: Here is a bare run on a laptop, without Docker, in mock mode. It prints its process number, says the key check is off, says lookups come from the mock file, and ends with: Uvicorn running on zero dot zero dot zero dot zero, port eighty-eighty. We decode that odd address in a few minutes. To serve means to sit by that door and wait for knocks, forever.

SHOW: Code panel `app.py:58-62` (the Bedrock client created on first use) and `app.py:91-99`
(`@app.get("/health")` → `{"ok": true, "mock": …}`); a GREEN "no AWS" check beside `/health`; a small
heart-beat glyph knocking every 5 s. Stamp "c7aa75f · 10-04 · /health born with the first tool call".
SAY: Notice what start-up does not do: it makes no AWS call. The Bedrock client is created only on the first lookup, and slash health never touches AWS. That is why a health check can knock every five seconds for free.

SHOW: A second BLUE container `web`: process `python server.py` (PID 1 in its container too, same
INFERRED tag), door 8765; "listening on `0.0.0.0:8765` inside the container" (INFERRED from
`src/web/Dockerfile:13-14` until L1). A dashed ORANGE ghost door "443" floats on the right.
SAY: The web container has its own process, python server dot py, the bridge, behind door eighty-seven sixty-five.

SHOW: Two kitchens: the laptop's retrieve container and, on the ORANGE side, a FARGATE TASK with the
same recipe card and its own process (RED "deleted 11-26"). Caption: "one program · two processes".
SAY: One recipe can be cooked in two kitchens at once. The retrieve on your laptop and the retrieve that ran in the cloud in Milestone 3 were the same program, but two different processes. That is the third address from the opening.

SHOW: Quick check q1: "If retrieve's process stops, what happens to door 8080?" → at "It goes dark.":
the process box fades, door 8080 goes dark; answer card "No process, no door."
SAY: Quick check: if retrieve's process stops, what happens to door eighty-eighty? It goes dark. No process, no door.

---

## S03 · Ports are numbered doors — `s03_ports.py` · `NumberedDoors`

SHOW: One machine (GREY box) with a street label "IP address = which machine"; along its wall a row
of door slots, caption "doors 1 … 65,535" (no pan). Glossary chip "port: a numbered door; one door,
one listening process".
SAY: Word two: port. An IP address finds a machine, the way a street address finds a building. A port picks one door on it. There are about sixty-five thousand numbered doors, and behind each open one stands exactly one listening process.

SHOW: Three doors light: 8080 (retrieve), 8765 (`web`, the bridge, serves the page) and, on the
ORANGE side, ghost door 443 tagged "HTTPS". Code chips `docker-compose.yml:104`
`- "127.0.0.1:8080:8080"`, `:155` `- "127.0.0.1:8765:8765"`, `deploy/retrieve/express-service.json:9`
`"containerPort": 8080`.
SAY: We use three. Eighty-eighty is retrieve. Eighty-seven sixty-five is the bridge in web, which also serves the page. And four forty-three, on the cloud side, is the standard door for HTTPS.

SHOW: A small ORANGE receptionist glyph "load balancer" appears at door 443; an envelope arrives, the
receptionist forwards it along an arrow to a BLUE retrieve door 8080 inside the FARGATE TASK outline.
GREY "see E9" chip.
SAY: In Milestone 3, none of our code stood at door four forty-three. A receptionist did: the load balancer. It took each letter and forwarded it to retrieve's door eighty-eighty. Episode nine shows it in detail.

SHOW: Quick check q2: "Why does the cloud URL have no `:443` in it?" → at "Because": answer card
"443 is HTTPS's default door; curl and browsers fill it in."
SAY: Quick check: why did the cloud address have no four forty-three in it? Because it is the default door for HTTPS, so curl and browsers fill it in for you.

SHOW: Season 1 E0 S09's door picture in a small frame with a GREEN "still true" badge. A second
process glyph tries door 8080 while retrieve holds it: RED terminal line
`Bind for 127.0.0.1:8080 failed: port is already allocated`; under it a GREY TEAM NOTES chip with
the fix `lsof -nP -iTCP:8080 -sTCP:LISTEN`.
SAY: Season one called a port a numbered door, and that is still true. It also explains a common error. Start a second container on eighty-eighty while retrieve holds it, and Docker says: port is already allocated. One door, one listener.

SHOW: Two doors (the terminal's side and retrieve's 8080) joined by a PINK phone line labelled
"connection (TCP)"; small WHITE envelopes ride along it. Glossary chip "connection: a phone call between
two doors". Preview chips: "`Connection: close` → S05" and "WebSocket → S08".
SAY: The fifth word lives between two doors, so it belongs here too. Before any letter moves, the two sides open a connection: a phone call between two doors, called TCP. HTTP letters travel on that call. A request can ask to hang up after one reply, and a WebSocket, later, is a call that stays open.

---

## S04 · Loopback vs every interface — `s04_loopback.py` · `LoopbackAndCafe`

SHOW: V-E1b. One machine drawn with two walls: inner wall `127.0.0.1` ("loopback · this machine
only"), outer wall "Wi-Fi card · `<LAN_IP>`". Glossary chip "localhost = the name of 127.0.0.1".
SAY: Zoom into one machine. Each of its network cards is a wall with its own address. The inner wall is loopback: one two seven dot zero dot zero dot one, also called localhost. Only programs on this same machine can reach a door in that wall. The outer wall is the Wi-Fi card, with the address the network gave you.

SHOW: A server listening on `127.0.0.1` puts its PINK door only in the inner wall; switch to
`0.0.0.0` and the same door appears in every wall. Labels "listen 127.0.0.1 → inner wall only",
"listen 0.0.0.0 → every wall".
SAY: When a server starts, it chooses which walls get its door. Listening on loopback puts the door in the inner wall only. Listening on zero dot zero dot zero dot zero means: put my door in every wall I have.

SHOW: Nest: the GREY laptop with its two walls; inside it the BLUE retrieve container gets its own
network room with its own two walls, labelled "network namespace (own walls), same kernel"; GREY
"see E6" chip. uvicorn's door appears in the container's outer wall ("listen 0.0.0.0, inside the
container"). PURPLE INFERRED tag on the porter's arrival: "porter arrives on the container's network
card · settle: `/proc/net/tcp` check, team doc :40".
SAY: A container gets its own network room inside the laptop, with its own walls: its own loopback and its own network card. It is not a separate computer; episode six shows what it shares. Uvicorn listens on all interfaces inside the container, and it must. Docker's porter, the helper that carries knocks in from the laptop, arrives at the container's network card, not at its loopback, so a loopback-only door would be out of its reach.

SHOW: Trip A, hops ① and ②: the YELLOW token leaves the terminal, hits the laptop's door 8080 on the
inner wall ("connection A"); a small GREY porter at the door picks up and opens a second PINK line to
the container's door 8080 ("connection B"); the envelope is passed across, never opened. Caption:
"Docker moves bytes, it does not read HTTP". TEAM NOTES chip `docs/retrieve-voice-request-path.md:45-71`.
SAY: Here is the porter at work. Your curl calls the laptop's door eighty-eighty. The porter picks up, opens a second connection to the container's door eighty-eighty, and moves the bytes across, without opening the envelope. Docker moves bytes; it does not read HTTP.

SHOW: The publish rule `"127.0.0.1:8080:8080"` as a PINK label splits into three tokens:
`127.0.0.1` → "which laptop wall" · `8080` → "laptop's door" · `8080` → "container's door". Header
`host_ip:host_port:container_port`. MEASURED chip: `docker compose config` → `host_ip: 127.0.0.1`,
`published: "8080"`, `target: 8080`.
SAY: The publish rule in the Compose file decides which laptop wall gets that door. Read it in three parts. First, one two seven dot zero dot zero dot one: the laptop's loopback wall. Then eighty-eighty, the laptop's door. Then eighty-eighty again, the container's door.

SHOW: V-E1c, the café. RED then-vs-now strip: M2 rule `- "8080:8080"`; the team's snapshot line
(TEAM NOTES, `docs/milestone2/running-instances.md`):
`retrieve   careonex/retrieve:local   Up 6 minutes (healthy)   0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp`
and `web … 127.0.0.1:8765->8765/tcp`. The first token swaps to `0.0.0.0` and a door 8080 appears in
the laptop's Wi-Fi wall. A WHITE stranger glyph at the next table, same Wi-Fi; its PINK arrow walks
through the Wi-Fi door into retrieve, which calls an ORANGE Bedrock box; a GOLD coin drops per lookup.
SAY: In Milestone 2, retrieve's rule had no address in front: just eighty-eighty to eighty-eighty. Docker reads that as all interfaces, so the door was in the Wi-Fi wall too. Picture a café. A stranger at the next table, on the same Wi-Fi, could send lookups to your retrieve. Locally, retrieve has no key, and each real lookup is a Bedrock search the team pays for.

SHOW: The diff of `49d9253` (two lines): `-      - "8080:8080"` RED, `+      - "127.0.0.1:8080:8080"`
GREEN; above it the comment from `docker-compose.yml:101-102`, verbatim: "127.0.0.1 only: locally
retrieve has no API key, so on all interfaces anyone on the same network could call POST /retrieve and
spend Bedrock money. web and voice still reach it as http://retrieve:8080." A small "residents only"
sign hangs on door 8080; the Wi-Fi-wall door vanishes; the stranger's arrow bounces RED "connection
refused". Ribbon stamp `49d9253 · 11-23 · Conny` (`#9FB4FF`).
SAY: On November twenty-third, your commit changed that one line. Retrieve's door now carries a sign: residents only, one two seven dot zero dot zero dot one. The comment above it says why: locally there is no API key, and anyone on the same network could call retrieve. The stranger's knock now bounces: connection refused.

SHOW: Door 8765 on the laptop already wears the sign; ribbon stamp `804cb13 · 10-19 · Nadir` (GOLD)
"closed from day one". Code chip `src/web/Dockerfile:13-14` comment "Compose publishes the port on
127.0.0.1 only (the bridge has no authentication)".
SAY: Web's door had that sign from its first day, in October, because the bridge has no login at all. You closed the second door; the first was closed on day one.

PONDER(8 s, "uvicorn listens on 0.0.0.0 inside the retrieve container.\nCan the stranger at the café reach it?")

SHOW: Answer: the container's walls light (doors in them), the laptop's Wi-Fi wall stays blank;
the rule `"127.0.0.1:8080:8080"` glows. Course-version GREY tag "AC215 L4 · 22:56 Who can reach whom".
SAY: No. All interfaces inside the container means the container's own walls. The laptop's Wi-Fi wall gets a door only if the publish rule says so, and this rule says loopback only.

---

## S05 · Anatomy of an HTTP request — `s05_http.py` · `HttpEnvelopeScene`

SHOW: V-E1d. A WHITE envelope. Caption "the bytes the voice tool sends · simplest case: no caller
details yet, no program named" and MEASURED tag "scratch run, socket listener". Tracker lights
`retrieve`.
SAY: Word three: request. HTTP is a letter format, and these are the real bytes our voice tool sends to retrieve, caught by a small listener. This is the simplest case, with no caller details yet.

SHOW: The request line writes itself: `POST` (PINK) `/retrieve` (PINK) `HTTP/1.1` (GREY). Side glosses:
"POST = here is something to process", "GET = give me".
SAY: The first line is the request line. The method, POST, means: here is something for you to process. GET would mean: give me something. Then the path, slash retrieve, which picks the function behind the door. Then the protocol version.

SHOW: Header stickers, exactly as captured, one by one:
`Accept-Encoding: identity` (GREY) · `Content-Length: 101` · `Host: 127.0.0.1:18080` with a PINK arrow
"in Compose: `retrieve:8080`" (PURPLE INFERRED) · `User-Agent: Python-urllib/3.13` with an arrow "in
the container: 3.12" (INFERRED) · `Content-Type: application/json` · `Connection: close` (GREY).
SAY: Next come the headers, labels on the outside of the envelope. Host names the address the sender dialled; inside Compose, that would be retrieve, port eighty-eighty. Content type says the body is JSON. Content length says how many bytes to expect. User agent names the sender: Python's own URL library. And connection close means: hang up after one reply.

SHOW: A fold (the blank line); inside the envelope the JSON body:
`{"query": "What is the income limit for MLTSS in New Jersey?",` / `"top_k": 5, "search_mode": "baseline"}`
with the query string YELLOW.
SAY: Then one blank line, and the body: the JSON with the question, top k of five, and a search mode.

SHOW: Code panel `src/voice/careonex_voice/knowledge/retrieval.py:30-36` (reformatted, ≤ 8 lines):
`headers = {"content-type": "application/json"}` · `if os.environ.get("CAREONEX_RETRIEVE_API_KEY"):` ·
`    headers["x-api-key"] = …` · `req = urllib.request.Request(url, data=…, headers=headers, method="POST")`;
and `:98` `_post_json(f"{RETRIEVE_URL}/retrieve", payload, RETRIEVE_TIMEOUT_S)`. Arrows from each
line to its sticker. GREY "see E4" chip "the fuller letter: age, county, program".
SAY: Our code wrote all of this in a few lines. It sets the content type, adds a key header only if one is configured, and posts the JSON to the retrieve address, once per lookup. In a real call it also adds the caller's age, county and program; episode four opens that fuller letter.

SHOW: Quick check q3: "Which line tells retrieve the body is JSON?" → at "Content type": the sticker
`Content-Type: application/json` glows.
SAY: Quick check: which line tells retrieve that the body is JSON? Content type: application slash JSON.

SHOW: The reply envelope from `curl -v localhost:8080/health` (MEASURED): status badge `HTTP/1.1 200 OK`
(WHITE), stickers `server: uvicorn`, `content-length: 23`, `content-type: application/json`, body
`{"ok":true,"mock":true}`.
SAY: The reply is a letter too. Ask retrieve for slash health, and it answers with a status line: two hundred, OK. Then its own headers: the server is uvicorn, and the content is JSON. Then a body: ok true, mock true.

SHOW: Code panel `api/models.py:16-25` (`query: str = Field(min_length=2, max_length=1000)`,
`top_k: int = Field(default=…, ge=1, le=20)`). Exchange: `{"query":"x"}` → RED badge `422` with
`"msg":"String should have at least 2 characters"` (MEASURED). Label "FastAPI answers; our function
never runs".
SAY: Before our function ever runs, FastAPI checks the body against a form. The query must be two to a thousand characters, and top k between one and twenty. Send a one-letter query, and FastAPI answers four twenty-two for us: string should have at least two characters.

SHOW: Dashed ORANGE "M3 variant" frame: retrieve run with a practice key (MEASURED, mock mode). Same
body without `x-api-key` → RED `401 {"error":"unauthorized","message":"Missing or wrong x-api-key
header."}`; add the sticker `X-Api-Key: <API_KEY>` → WHITE `200`. Code chip `api/auth.py:27-33`
(`secrets.compare_digest`). Ribbon stamp `5eba552 · 11-11 · Helen` (GREY).
SAY: In the cloud there was one more check. When retrieve has a key set and the letter doesn't carry the X API key header, a guard at the door answers four oh one, unauthorized, before any search runs. With the right key, two hundred. Helen added that guard in Milestone 3.

SHOW: Quick check q4: "Locally, why is there no 401?" → at "Because": answer card "Compose never sets
`CAREONEX_API_KEY` → the check is off (`api/auth.py:30-31`); the door sign is the guard."
SAY: Quick check: why do you never see that four oh one locally? Because Compose never sets the key, so the check is off. Locally, the guard is the door sign from the last scene.

---

## S06 · Status codes as a vocabulary — `s06_status.py` · `StatusVocabulary`

SHOW: Three big digits: `2` WHITE "it worked" · `4` RED "you sent something wrong" · `5` RED "we, or
someone behind us, failed".
SAY: The number on a reply is its status code, and the first digit tells the whole story. Two: it worked. Four: you sent something wrong. Five: we, or someone behind us, failed.

SHOW: The "who answered" picture, five rows, each a stamped reply envelope with the answerer's glyph:
`200` (BLUE our code) · `401 / 403` (our guards: key reader, bouncer) · `422` (FastAPI's form) ·
`502` (our code: "the one I depend on failed") · `503 · HTML` (ORANGE load balancer, "not us"). No line
numbers on screen; footer "full table: exercises.md".
SAY: Two hundred comes from our code. Four oh one and four oh three come from our guards: retrieve's key reader, and the bridge's origin check, which part two explains. Four twenty-two comes from FastAPI's form. And five oh two is our code saying: the service I depend on failed.

SHOW: V-E1d's tear-off: behind retrieve an ORANGE AWS box throws a long error scroll with a line
`arn:aws:…:<TEAM_ACCOUNT_ID>:…`; our code tears it off; the scroll slides into a GREY "server log"
box; the caller gets a short card `{"error": "upstream_unavailable", "message": "The knowledge base
search failed."}`. Code chip `api/errors.py:3-4` docstring.
SAY: Our own errors always carry two fields: a stable code a program can switch on, and a fixed sentence a person can read. We never forward Amazon's error text. It can contain resource names, called A R Ns, and an A R N contains the team's account number. The full error stays in the server log.

SHOW: Footnote panel (MEASURED): `404 {"detail":"Not Found"}`, `405 {"detail":"Method Not Allowed"}`,
`422 {"detail":[…]}` vs the bridge's `422 {"error":"invalid_request",…}`. RED errata chip "not
'always error + message': only for errors our code raises".
SAY: One honest footnote. FastAPI's own answers, like four twenty-two, four oh four and four oh five, keep FastAPI's detail shape. Only the bridge rewrites its four twenty-two.

SHOW: Small inset: a failed lookup → the voice agent's note to Nova "could not verify" (code chip
`retrieval.py:23-27`); a RED cross over "a figure from memory". GREY "see E4" chip.
SAY: And whatever fails, the voice agent tells Nova it could not verify, never a figure from memory. Episode four tells that story.

PONDER(8 s, "A reply says 503 and its body is an HTML page.\nWho sent it?")

SHOW: Answer: the `503 · HTML` row glows; the ORANGE receptionist from S03 holds the page; caption
"~30 s after a deploy · no healthy target yet" (TEAM NOTES `deploy/retrieve/README.md:223-224`).
SAY: Not retrieve. Our five oh threes are always JSON with an error code. In Milestone 3, for about thirty seconds after a deploy, the load balancer answered with its own HTML page, because it had no healthy copy of retrieve to send you to yet.

SHOW: End of Part 1, clean frame: the five-row picture small on the left; the hook's fourth line,
still RED, in the corner. The `web` box grows its own walls; GREY "see E6" chip. Text: "Everything so
far: one network room."
SAY: Everything so far happened in one network room. But web has its own room: its own walls, its own localhost, its own address. That is where the fourth line fails, and where part two begins.

---

## S07 · Names: DNS — `s07_dns.py` · `NamesNotPlaces`

SHOW: Part 2 title card "Many machines" with the milestone ribbon. V-A zooms into `web`: its own
walls, its own loopback, a PINK label `localhost` inside it. Tracker lights `web`.
SAY: Part two: many machines. Zoom into the web container. It has its own walls, its own loopback, and its own localhost.

SHOW: Glossary chip "DNS: the phone book from names to numbers". A name `retrieve` → a phone book →
a number (drawn as "a private address", no digits read). Tracker lights `phone book`.
SAY: Word four: name. Computers dial numbers, but people and programs remember names. DNS is the phone book that turns a name into a number.

SHOW: V-E1e. The Compose network cable labelled `<project>_default` (MEASURED chip: `docker compose
config` → `networks: default: name: m4_default` in a folder named `m4`; "yours: `<your-folder>_default`").
A PINK phone book on the cable: `retrieve → 172.x.x.x`, `web → 172.x.x.x`. Trip B, hops ① and ②: the
voice agent asks "retrieve?", gets a number, and the token crosses the cable straight to retrieve's
door 8080. Caption "no laptop door involved". Code chip `docker-compose.yml:145`.
SAY: When Compose starts our services, it builds one private network for the project, named after your folder, underscore default. That network has its own phone book, with one page per service: retrieve, and web. So inside the network, retrieve is a hostname. The voice agent looks it up, gets a private address, and dials door eighty-eighty directly. No laptop door is involved.

SHOW: On the laptop, a different phone book (the Mac's): pages `localhost → 127.0.0.1` and "the
internet's names"; no page for `retrieve`. Terminal `you@mac:~/AC215_CareOneX$ curl http://retrieve:8080/health`
→ RED `curl: (6) Could not resolve host: retrieve` (INFERRED until capture L1b).
SAY: Your Mac reads a different phone book. It knows localhost and the internet's names, but it has no page for retrieve. Ask for retrieve, port eighty-eighty, from the Mac, and curl fails: could not resolve host.

SHOW: Card: *"A name is not a place. It is a page in a phone book, and every machine reads its own."*
Three small phone books (Mac, `web`, `retrieve`), each opened to page one: `localhost → me`.
Course-version tag "AC215 L10 · 17:46 A name is not localhost".
SAY: So a name is not a place. It is a page in a phone book, and every machine reads its own book. And the first page of every book says the same thing: localhost means me.

SHOW: Ponder set-up, side by side: left, inside retrieve, its health check
`urlopen('http://127.0.0.1:8080/health', …)` every 5 s, GREEN tick (`docker-compose.yml:105`); right,
inside `web`, the voice agent calling `localhost:8080`, RED. The hook's fourth line pulses RED.
SAY: Now you can answer the opening puzzle. Retrieve's health check calls one two seven dot zero dot zero dot one, port eighty-eighty, from inside retrieve, every five seconds, and it works. The voice agent calling localhost, port eighty-eighty, from inside web fails. Why?

PONDER(8 s, "retrieve's health check calls 127.0.0.1:8080 from inside retrieve: it works.\nlocalhost:8080 from inside web fails. Why?")

SHOW: Answer: in `web`, the token U-turns inside its own walls, knocks on an empty slot "8080" (only
"8765" is lit) and bounces. Terminal line (capture L1b, INFERRED until then):
`urllib.error.URLError: <urlopen error [Errno 111] Connection refused>`. Then the right address
`http://retrieve:8080` glows; code quote cropped to `src/web/server.py:59`: "inside Compose the retrieve
service is a hostname, not localhost". The hook's fourth line turns from RED to WHITE "explained".
SAY: Localhost is whoever is asking. Inside retrieve, that is retrieve, and it holds door eighty-eighty. Inside web, it is web, which only holds eighty-seven sixty-five. The letter makes a U-turn, knocks on an empty door, and Python reports: connection refused. The right address from web is retrieve, port eighty-eighty. The team wrote the same idea into a code comment: inside Compose, the retrieve service is a hostname, not localhost.

SHOW: Two footnotes: the Mac's `localhost:8080` arrow passes the porter ("works only because of the
publish rule, S04"); the ORANGE side shows a "public phone book" turning `<SERVICE_URL>` into the load
balancer's addresses (GREY "see E9").
SAY: On the Mac, localhost eighty-eighty works only because of the publish rule. And in Milestone 3, a public phone book turned the service's name into the load balancer's addresses.

SHOW: Code chips `src/voice/careonex_voice/config.py:9` (`RETRIEVE_URL = os.environ.get("CAREONEX_RETRIEVE_URL", "")…`)
and `docker-compose.cloud.yml:11-14` with `CAREONEX_RETRIEVE_URL: https://<SERVICE_URL>` and
`CAREONEX_RETRIEVE_API_KEY: <API_KEY>` (hostname masked). A switch flips the voice agent's arrow
from `retrieve:8080` to the ORANGE side. Chip "`just ui-cloud` · M3 · never run in this season".
SAY: One switch decides where the voice agent looks: the environment variable careonex retrieve URL. The cloud Compose file changed only that line for web, plus the key, to point the same agent at the cloud.

---

## S08 · Three ways to talk — `s08_conversations.py` · `ThreeWaysToTalk`

SHOW: A schematic GREY browser window at `localhost:8765`. Its first envelope `GET /` goes to `web`'s
door 8765; back come sheets `index.html`, then `app.js` (`GET /static/…`). The sheets fly into the
browser and light up. Label "frontend = these files, running in your browser".
SAY: Before we return to word five, three boxes need names. Open localhost, port eighty-seven sixty-five. The browser's first letter is a GET for slash. Web answers with index dot HTML, and then app dot J S. Those files, running in your browser, are the frontend.

SHOW: V-R's four boxes, labels that stay for the season: **frontend** (browser) · **backend** (`web`:
bridge + voice-agent LIBRARY) · **backend's backend** (`retrieve`) · **external** (ORANGE Nova Sonic).
SAY: The backend is web: the bridge in server dot py, plus the voice agent library inside it. Behind it sits the backend's backend, retrieve. And outside, in Amazon's cloud, is Nova Sonic.

SHOW: Quick check q8: "Which box is the frontend, and where does its code come from?" → at "The
browser.": answer card "The browser; `web` serves its files from `src/web/static/`."
SAY: Quick check: which box is the frontend, and where does its code come from? The browser. Its files are served by web, from the static folder.

SHOW: V-R timeline (time runs left to right, a 40-second call). Style 1, REST: the S05 envelope as a
thin PINK arrow voice agent → retrieve, out and back in about a second, then gone; it reappears once
per tool call. Column caption builds: who opens it "the voice agent (or curl)" · how long it lives
"one exchange" · what flows "one JSON letter each way".
SAY: Now, word five again: a connection comes in three styles. The first is REST: a letter. You write, you wait, one reply comes back, and the connection may close. That is our slash retrieve request: out and back in about a second, once per lookup. For a lookup, a letter is enough.

SHOW: A row of tiny audio crates trying to travel as separate letters, each waiting for a reply; a
note "you interrupted" stuck on the server side with nowhere to go (RED "?").
SAY: A voice call can't be letters. Your voice has to keep flowing up while Nova's keeps flowing down. And the bridge must be able to push news you didn't ask for: a lookup started, or you interrupted.

SHOW: Style 2, WebSocket. Code chip `app.js:198` `new WebSocket(`${scheme}://${location.host}/ws/voice`)`.
Handshake panel (MEASURED, curl): request `GET /ws/voice HTTP/1.1` · `Connection: Upgrade` ·
`Upgrade: websocket` · `Origin: http://localhost:8765` → `HTTP/1.1 101 Switching Protocols`; then on
the same line `{"type":"status","message":"Connecting to the voice agent…"}` and
`{"type":"ready","message":"Connected. You can speak now.","provider":"fake",…}`. The line becomes a
held-open PINK double line from "Start" to "End call", tiny binary frames and JSON notes flowing both
ways. Captions: "the page" · "the whole call" · "audio frames + JSON notes".
SAY: So the page opens a WebSocket to slash W S slash voice. It starts life as one ordinary HTTP request on door eighty-seven sixty-five, asking to upgrade. The server answers one oh one: switching protocols. From then on, the same connection is a two-way pipe for the whole call. The first two messages arrive right away: a status note, then ready.

SHOW: Style 3, the bidirectional stream: an ORANGE thick double line from the voice agent (inside
`web`) to `https://bedrock-runtime.us-east-1.amazonaws.com`, code chip `session.py:84`
`invoke_model_with_bidirectional_stream`; labels "audio up 16 kHz", "audio down 24 kHz", "events both
ways". Then the line turns dashed with tag FAKE: "mock mode: the scripted caller never leaves the
laptop". Captions: "the voice agent" · "the whole call" · "audio + JSON events". Small PURPLE INFERRED
footnote "runs over HTTP/2 (AWS SDK)".
SAY: The third style is the bidirectional stream. When the call starts, the voice agent inside web opens a long line to Nova Sonic on Bedrock, where both sides talk at once. Your audio goes up at sixteen kilohertz, Nova's comes down at twenty-four, and events flow both ways. In mock mode this line is fake: the scripted caller never leaves the laptop.

SHOW: All three lines on one timeline, thickness ∝ lifetime: WebSocket opens first, Nova stream right
after, a thin REST arrow blinks once mid-call when Nova asks for `lookup_program_info`.
SAY: So one spoken question uses all three. The page holds a WebSocket to web. The voice agent holds a stream to Nova. And when Nova asks for the lookup tool, our code writes one REST letter to retrieve.

SHOW: Quick check q5: "Does Nova ever send an HTTP request to retrieve?" → at "No.": a ghost arrow
Nova → retrieve is struck RED; answer card "No. Nova asks for a tool by name; our process writes the
letter." TEAM NOTES chip `docs/retrieve-voice-request-path.md:159`.
SAY: Quick check: does Nova ever send an HTTP request to retrieve? No. Nova asks for a tool by name, inside its stream. Our own process writes the letter.

SHOW: Typed-path variant: a thin arrow page → `web` `POST /api/ask` (code chip `app.js:302-303`), then
`web` → retrieve `POST /retrieve`. The three-column table completes. GREY chips "WebSocket messages:
E3" · "the tool call: E4".
SAY: The typed path is simpler. Ask in writing sends one REST letter from the page to web's slash API slash ask, and web writes another letter to retrieve. Who opens each line, how long it lives, and what flows: that is the table to remember. Episode three opens every WebSocket message, and episode four follows the tool call.

PONDER(8 s, "Why not send your voice as a REST letter every 32 ms?")

SHOW: Answer: the letters-only row from earlier fades; the double line glows with frames going both
ways and a pushed note "you interrupted" arriving at the page. Code chip `server.py:233-235`
`send_bytes`.
SAY: Each letter waits for its own reply, and the server could never push you interrupted, or Nova's audio, to the page unasked. A WebSocket is one call that stays open both ways.

---

## S09 · Who may knock — `s09_knock.py` · `WhoMayKnock`

SHOW: V-E1f. The BLUE `web` box with two guarded doors (`/ws/voice`, `/api/ask`) and one open door
(`/`, `/static`, `/api/status`). Chip "no login" RED. Under `/ws/voice` a GOLD coin "starts a Nova
session on your AWS login"; under `/api/ask` "reaches retrieve". Code chip `server.py:1-5` docstring.
SAY: Now the two guards, starting with the fences. The bridge has no login. Anyone who reaches door eighty-seven sixty-five could start a Nova session on your AWS login, or send questions to retrieve. Two fences make that acceptable for a laptop demo.

SHOW: Ring 1, the laptop wall with the `127.0.0.1` sign (from S04): the café stranger's arrow bounces
RED.
SAY: Fence one is the door sign, one two seven dot zero dot zero dot one. Only programs on this laptop can connect, so the café stranger bounces.

SHOW: Inside the laptop, the same browser: our page's tab and a second tab `https://evil.example`
(WHITE tab glyph, RED). The evil tab's arrow passes ring 1 unhindered ("its JavaScript runs on your
laptop").
SAY: But programs on this laptop include every website open in your browser. Their JavaScript runs on your machine, and it can reach localhost. Fence one lets them through.

SHOW: Quick check q6: "A malicious tab can reach localhost. Which fence stops it?" → at "Fence two":
answer card "Fence two: the `Origin` check, not the `127.0.0.1` bind."
SAY: Quick check: a malicious tab can reach localhost. Which fence stops it? Fence two, the origin check.

SHOW: Ring 2: a WHITE bouncer at the two guarded doors reads one sticker, `Origin`. The browser itself
writes it on every POST and WebSocket opening (a browser hand stamps it; the page's JavaScript reaches for it and
cannot peel it off; PURPLE INFERRED "standard browser behaviour · MDN Origin"). Code chip
`server.py:33-34` `ALLOWED_ORIGINS = frozenset({"http://127.0.0.1:8765", "http://localhost:8765"})`.
Our page's envelope `Origin: http://localhost:8765` walks in.
SAY: Browsers write an Origin header on a page's POST requests and WebSocket openings, naming the site that made them, and the page's own code cannot change it. The bridge accepts exactly two origins: its own page at localhost, and at one two seven dot zero dot zero dot one, port eighty-seven sixty-five. It checks them on the two doors that cost money: slash W S slash voice, and slash API slash ask.

SHOW: Two MEASURED exchanges side by side: `POST /api/ask` with `Origin: https://evil.example` →
`HTTP/1.1 403 Forbidden` `{"error":"forbidden_origin","message":"Open the application at
http://localhost:8765."}`; the WebSocket handshake with the same origin → `HTTP/1.1 403 Forbidden`, no
`101` (uvicorn log `"WebSocket /ws/voice" 403`). Code chip `server.py:222` `ws.close(code=1008, …)` with
a RED errata note "on the wire: HTTP 403 at the handshake (MEASURED outside Docker; capture L7)".
SAY: Here is what a foreign origin gets. A typed question from evil dot example: four oh three, forbidden origin. A WebSocket from the same site: four oh three at the handshake, and no WebSocket ever opens. The code asks to close with code ten oh eight, but before the line is accepted, uvicorn turns that into a plain four oh three.

SHOW: GREY panel "no CORS middleware anywhere in `src/`" (MEASURED, grep). A small diagram: CORS
guards the *reading* of a reply in the browser, the request itself already arrived; a WebSocket
arrow bypasses the CORS gate entirely (PURPLE INFERRED "MDN CORS"). Ribbon stamps `9b258df · 10-19 ·
Marco` (WebSocket check) and `02e0efc · 11-23 · Marco` (`/api/ask`). Course-version tag "AC215 L18 ·
27:55 CORS and the preflight".
SAY: Why not CORS? CORS is the browser's rule about whether a page may read another site's reply. It doesn't stop the request from arriving, and it doesn't cover WebSockets at all. There is no CORS setup anywhere in our code. The team checks Origin itself, on purpose. Marco added the WebSocket check with the page in October, and the same rule on typed questions in November.

SHOW: Jump to M3 (dashed ORANGE frame): retrieve's door with a different guard, a key reader
`x-api-key`; beside it an open door `/health` with the load balancer knocking. Code chip
`src/retrieve/API.md:20-24` (keyless: `GET /`, `GET /health`, `/docs`).
SAY: Retrieve has no origin check, because its callers are programs, not pages. In the cloud, its guard was the API key. One door stayed open beside it: slash health.

SHOW: Quick check q9: "Why must `/health` stay keyless?" → at "Its callers": answer card "Callers
without a key (Compose every 5 s; the M3 load balancer) · touches no AWS." Chips
`docker-compose.yml:105-109`, `express-service.json:6`. Course-version tag "AC215 L18 · 11:16 alive
vs ready".
SAY: Quick check: why must slash health stay keyless? Its callers are machines without a key: Compose's health check every five seconds, and in the cloud, the load balancer. And it touches no AWS.

SHOW: A terminal: `curl -H 'Origin: http://localhost:8765' …` with the forged sticker highlighted.
SAY: One last question about fences. Curl can write any origin it likes.

PONDER(8 s, "curl can forge any Origin.\nIs the Origin check pointless?")

SHOW: Answer: both rings glow; the evil tab bounces at ring 2; the curl user stands *inside* ring 1.
SAY: No. It stops other browser tabs, whose origin the browser writes. Someone running curl is already running a program on your laptop, and fence one already limits who that can be.

---

## S10 · A sealed envelope — `s10_tls.py` · `SealedEnvelopeTeaser`

SHOW: Tracker lights `(AWS)` dashed ORANGE "M3 only". Glossary chip "HTTPS = HTTP inside TLS". A WHITE
envelope travels past strangers' machines (GREY glyphs) on the internet; a WHITE padlock seal snaps on
it.
SAY: The second guard is the seal. Over the internet, letters pass through strangers' machines, so they travel in a sealed envelope. HTTPS is HTTP inside TLS. Only the two ends can open it, and the receiving end proves its name with a certificate.

SHOW: V-E1g on Trip C: the S05 envelope with stickers `Host: <SERVICE_URL>` and `X-Api-Key: <API_KEY>`
gets the padlock on the laptop (terminal); public phone book → ORANGE load balancer at door 443; the
seal breaks; the plain envelope walks the last hop to door 8080 inside the FARGATE TASK; RED "deleted
11-26" stamp. PURPLE INFERRED tag at the break point: "TLS ends at the load balancer · our app has no
TLS code · settled in E9".
SAY: Follow the third address. The envelope, now with a key label, is sealed on your laptop. A public phone book gives the load balancer's address. At door four forty-three the seal breaks, and a plain letter walks the last hop to retrieve's door eighty-eighty, inside Amazon's private network.

SHOW: Inset 1: `cli.py:27` circled: `uvicorn.run(…, host="0.0.0.0", port=args.port, …)`; MEASURED
chip "grep `ssl_certfile|certfile` in `src/` → nothing". `express-service.json:6, 9` (`/health`, port
8080, no TLS field).
SAY: Our code never seals or opens an envelope itself. Uvicorn is started without any certificate, and a search of our source finds none. So we infer that the load balancer opened the envelopes, and episode nine settles it.

SHOW: Inset 2: the laptop alone, every hop inside it, no padlock anywhere. Inset 3: the browser's
microphone prompt at `http://localhost:8765` allowed (PURPLE INFERRED "browsers treat localhost as a
secure context · MDN"); chip `README.md:144` "Open the page as http://localhost:8765 or
http://127.0.0.1:8765, not by a LAN IP".
SAY: Locally there is no envelope at all; every hop stays inside one laptop. Browsers still let the page use your microphone, because they trust localhost. That is why the README says to open the page by localhost, not by a Wi-Fi address.

SHOW: Quick check q7: "Does our Python ever open an HTTPS envelope?" → at "Not as a server": answer
card "Not as a server: the load balancer did (INFERRED). As a client, the AWS SDK seals our calls."
Inset: the voice agent's call to `https://bedrock-runtime.us-east-1.amazonaws.com` with a padlock
labelled "AWS SDK".
SAY: Quick check: does our Python ever open an HTTPS envelope? Not as a server; the load balancer did that. As a client, calling Bedrock, the AWS library seals our envelopes for us.

---

## S11 · Recap: three addresses, one request — `s11_recap.py` · `RecapAndTest`

SHOW: V-A replayed at full size, all four lines; each hop now has its icon (porter, phone book,
padlock, load balancer) and label.
SAY: Back to the opening puzzle, with every hop named.

SHOW: Trip A replays: terminal → laptop loopback door 8080 → porter → retrieve's door 8080 → process
badge glows. Label "answered by: the retrieve process on your laptop".
SAY: Localhost, port eighty-eighty, from your Mac: through the laptop's loopback door, which the publish rule connects to retrieve's door. Docker's porter moves the bytes, and the retrieve process in the laptop's container answers.

SHOW: Trip B replays: voice agent → phone book → retrieve's door 8080. Same process badge glows.
SAY: Retrieve, port eighty-eighty, from web: a page in the Compose phone book, straight to retrieve's own door. The same process answers.

SHOW: Trip C replays: padlock → public phone book → load balancer 443 → seal breaks → key reader →
FARGATE retrieve; a *different* process badge glows; RED "deleted 11-26".
SAY: The cloud address: a public name, a sealed envelope opened by the load balancer, and a key at the door. A different process answered there: the same recipe, cooked on a Fargate task in Amazon's cloud.

SHOW: Line 4 replays: the U-turn inside `web`, the empty door, WHITE label "localhost = web itself".
SAY: And localhost, port eighty-eighty, from inside web: that is web itself. Nobody is home.

SHOW: Card "five words and two guards": process (PID badge) · port (door, with the loopback sign and
the publish rule under it) · request (envelope) · name (phone book) · connection (three line styles)
light up in a row; below them fences (door sign, bouncer, key reader) and seal (padlock).
SAY: Five words: process, port, request, name and connection. Two guards: the fences, and the seal. Later episodes point back here whenever they use one of them.

SHOW: "Test yourself" card (no tracker), the brief's eight questions grouped under the five words and
two guards; footer "answers + commands: exercises.md · all free in mock mode · stop with `just down`".
SAY: Pause here and test yourself with these eight questions. The answers, and commands to try each one on your own laptop for free, are in the exercises.

SHOW: "See you in" chips: E3 (the WebSocket's messages) · E4 (the request inside retrieve) · E6 (how
Compose builds this network) · E9 (the sealed envelope hop by hop). Last beat: the ribbon stamp
`49d9253 · 11-23 · Conny` glows on door 8080; fade out.
SAY: Next, episode three opens the WebSocket, episode four follows the request inside retrieve, episode six shows how Compose builds this network, and episode nine walks the sealed envelope hop by hop. And remember: you closed one of these doors yourself, on November twenty-third.
