# Brief · CareOneX S2 E1 — One program, three addresses: why does `localhost:8080` work on your Mac and fail inside `web`?

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E1"), `docs/AC215_SERIES.md` (the long-form format), `AGENTS.md` (the six content gates). Facts: the season
digests `cloud-deploy-network` §12 and glossary, `containers-local` §3.5–3.6, `app-web` §3, §7, §9,
`app-retrieve-pipeline` §3.1–3.2, and the CareOneX repository at **`milestone4` @ `b75a300`** (2026-11-28, "Merge
pull request #26"). Every on-screen fact is in **SOURCES** below with its tag.

**Where the digests, the docs and a measurement disagree, the measurement wins; where a measurement and the code
disagree, say so on screen.** This brief adds offline measurements made on 2026-11-30 (tag MEASURED): retrieve and
the web bridge were started from a scratch copy of `src/` at `b75a300`, with the locked dependency versions
(`uv sync --frozen`: uvicorn 0.54.0, FastAPI 0.142.2 in retrieve and 0.150.0 in web, websockets 17.3), in mock mode,
with no AWS and no Docker, and probed with `curl` and a 20-line socket listener. Nothing was written into the
repository.

| topic | season plan / digests / team docs | what we measured or read (use this) |
| --- | --- | --- |
| Who made the `127.0.0.1` binds | SEASON2 E1 outcome 6: "both ports are published on `127.0.0.1` only … her own M4 change (commit `49d9253`)" | **Only retrieve's bind is Conny's.** `49d9253` (Conny, 2026-11-23) changed `"8080:8080"` to `"127.0.0.1:8080:8080"` and added web's health check. `web` was already `127.0.0.1:8765` from its birth, `804cb13` (Nadir, 2026-10-19). The workstream doc says it plainly: "publish `retrieve` on 127.0.0.1 only, like `web`" (`docs/milestone4/team-tasks/3-one-command-mock-mode.md:823`). Say: "you closed the second door; the first was closed on day one". READ IN CODE (`git show 49d9253`, `git log -S '127.0.0.1:8765'`) |
| "Our error body is always `{"error","message"}`" | SEASON2 E1 outcome 3; `cloud-deploy-network` §12 | **Always for errors our code raises** (`ApiError`, `AskError`). **Not** for FastAPI's own answers: a bad body gives `422 {"detail":[…]}`, an unknown path `404 {"detail":"Not Found"}`, a wrong method `405 {"detail":"Method Not Allowed"}`, the parent-context rule `400 {"detail":…}`. Only the bridge's `/api/ask` reshapes its 422 to `{"error":"invalid_request",…}` (`src/web/server.py:93-99`). MEASURED |
| Foreign origin on the WebSocket: 1008 or 403? | Code `ws.close(code=1008, …)` (`src/web/server.py:222`); `design.md:416` "close 1008"; season errata C9 "probably a 403 (INFERRED)" | **HTTP `403 Forbidden` at the handshake, no WebSocket is ever opened** (uvicorn 0.54.0 + websockets 17.3; uvicorn logs `"WebSocket /ws/voice" 403` and `connection rejected (403 Forbidden)`). The page's own origin gets `101 Switching Protocols`, then `status` and `ready`. MEASURED outside Docker; confirm once inside `just demo` (live capture L7) |
| Which endpoints are keyless | `api/auth.py:3`: "Every endpoint except GET /health requires the `x-api-key` header" | `GET /`, `GET /health`, `/docs` (and `/openapi.json`) are keyless; `POST /retrieve`, `POST /rerank`, `GET /corpus` need the key when one is set (`src/retrieve/API.md:20-24`; `app.py:78,91,102,114,137`). With the key set, `/health` without a key → 200 and `/retrieve` without a key → 401. MEASURED |
| The `x-api-key` header as sent | `cloud-deploy-network` §12: "urllib stores it as `X-api-key`" | On the wire (Python 3.13, scratch run) the voice client sent `X-Api-Key`, `Content-Type`, `Host`, `User-Agent: Python-urllib/3.13`, `Accept-Encoding: identity`, `Connection: close`. In the container the Python is 3.12 (`src/web/Dockerfile:3`), so the agent string reads `Python-urllib/3.12` there (INFERRED). Header names are case-insensitive; the spelling is trivia. MEASURED |
| The Compose network's name | `containers-local` §3.6: `m4_default` (a clone in a folder named `m4`) | The name is `<folder>_default`. For a normal clone in `AC215_CareOneX/` it is `ac215_careonex_default` (INFERRED from Compose's naming rule; settle with `docker network ls` in live capture L1). Say "`<project>_default`" on screen |
| The request-path doc | `docs/retrieve-voice-request-path.md` (Chinese, team-written) | Its two-TCP-connection model for a published port (`:45-71`) and its `/proc/net/tcp` check (`:40`) are still right. Its line references, the container name `careonex-agents-retrieve-1`, "Nova 2 Sonic" and "`/health` only returns `{"ok": true}`" are stale (`cloud-deploy-network` "Surprises" 8). Use its picture, not its line numbers |
| Season 1 E0 S09 | "retrieve listens on port 8080, a numbered door. The Docker file connects that door to the same door on the laptop" (`videos/careonex-e0-commands/script.md:180`), with `"8080:8080"` | Still the right metaphor; the rule changed: since 2026-11-23 the laptop door has a sign "residents only" (`127.0.0.1`). Then-vs-now strip, RED |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply: chunking, embeddings, the Knowledge Base, top-k, reranking (season 1 E2 and E6; AC215 L5). So this
  episode never explains *what* retrieve finds, only *how a question reaches it*.
- She produced the AC215 lecture videos, so she has *seen* the generic versions: ports and Compose (L4), Docker
  networks and "a name is not localhost" (L10), FastAPI and CORS (L18). What she lacks is the link from those
  lectures to **our** two containers.
- She typed `just up` and `just demo` and saw a page at `localhost:8765`. She has never followed one request through
  it, never read raw HTTP, and has never seen why the same URL works from one place and fails from another.

What she finds murky (her words: "the infrastructure, the AWS cloud stuff and the frontend backend is still murky"):
the words *port*, *localhost*, *0.0.0.0*, *request*, *header*, *DNS*, *WebSocket*, *HTTPS* are used in every team doc,
and she cannot yet picture any of them. This episode groups those eight terms under **five words and two guards**:
the five words are **process, port, request, name, connection** (*port*, *localhost* and *0.0.0.0* live under "port";
*header* under "request"; *DNS* under "name"; *WebSocket* under "connection"); the two guards are the **fences** (the
`127.0.0.1` door sign and the `Origin` check, plus the cloud's API key) and the **seal** (*HTTPS*). Every later episode
(E3, E4, E6, E8, E9) uses these five words and two guards without explaining them again, and its "see E1" chips point
at exactly one of them. This episode is the dictionary, taught on one program.

**The belief to break, gently:** "an address is a place". An address is *a place as seen from where you stand*.
`localhost` from her Mac and `localhost` inside the `web` container are two different machines. The same retrieve
has three addresses because it is seen from three places.

**The second belief to break:** "networking is cloud stuff, it belongs to Milestone 3". The local request path is
**Milestone 2** (born 2026-10-04); the API key and HTTPS are **Milestone 3**; the `127.0.0.1` door sign on retrieve
and the origin check on `/api/ask` are **Milestone 4**, and the first of those is her own commit.

**After the video, Conny can** (grouped as five words — process 1, port 2–3, request 4–5, name 6, connection 7 —
and two guards — fences 8, seal 9):
1. Say what a **process** is and point to ours: `careonex-retrieve serve` is one Python process running uvicorn,
   listening on port 8080; `python server.py` is another, on 8765.
2. Explain a **port** as a numbered door on a machine, and name our three: 8080 (retrieve), 8765 (the web bridge),
   443 (HTTPS in the cloud).
3. Tell **`127.0.0.1`** (loopback, "this machine only") from **`0.0.0.0`** ("answer on every network card") and read
   a publish rule `host_ip:host_port:container_port`, e.g. `"127.0.0.1:8080:8080"`.
4. Read a raw **HTTP request** line by line (method, path, `Host`, `Content-Type`, `X-Api-Key`, `Origin`, JSON body)
   and its **response** (status line, `content-type`, body), using the real bytes our voice tool sends.
5. Use our **status-code vocabulary** — 200, 401, 403, 404/405, 422, 502, 503, 504, and the load balancer's own HTML
   503 — and say which code comes from FastAPI, which from our code, and why our own error text is fixed and never
   AWS's (ARNs carry the account id).
6. Explain **DNS** as a phone book, Docker's built-in phone book on the Compose network (`retrieve` → the retrieve
   container), and why `localhost` inside `web` means `web`.
7. Say which box is the **frontend** (the browser running `index.html` and `app.js`, which `web` serves), which the
   **backend** (`web`: the bridge plus the voice-agent library) and which the backend's backend (retrieve).
   Then tell apart the **three conversations** in one voice call: REST (`POST /retrieve`, one letter, one reply), a
   WebSocket (`/ws/voice`, a line held open for the whole call), and the bidirectional stream to Nova (a phone line
   to AWS) — who opens each, how long it lives, what flows.
8. Explain the **two fences** around the bridge and retrieve: the network fence (`127.0.0.1`, against the café-Wi-Fi
   stranger who would spend the team's Bedrock money) and the browser fence (the `Origin` check, against a
   malicious tab), plus the **API key** that guarded retrieve in the cloud.
9. Picture **HTTPS** as a sealed envelope, know that none of our code seals or opens one, and that in Milestone 3 the
   load balancer opened it (INFERRED; settled in E9).

## The hook (S01)

**A puzzle, not a pitch.** One JSON body, the running example of the whole season:

```json
{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}
```

It reaches **the same program**, retrieve, at three addresses (and in the third, a different running copy of it,
in the cloud):

1. `http://localhost:8080/retrieve` — typed in a terminal on your Mac (README "The retrieve API |
   http://localhost:8080", `README.md:117`);
2. `http://retrieve:8080/retrieve` — sent by the voice agent from *inside* the `web` container
   (`docker-compose.yml:145`);
3. `https://<SERVICE_URL>/retrieve` — Milestone 3, from 2026-11-11 to 2026-11-26, with a key in a header. Two
   callers used it: `curl` from a Mac terminal (`deploy/retrieve/README.md` §5–6, `curl -s "$URL/retrieve" …`), and the
   voice agent inside `web` when started with `just ui-cloud` (`docker-compose.cloud.yml:11-14`, `justfile:66-67`;
   hostname never shown). Trip C in this episode is the **Mac-terminal** trip (the deploy README's curl), so it starts
   from the same box as Trip A.

And a fourth line that fails: the *same* `http://localhost:8080` typed **inside** `web` gets "connection refused".
Same words, same program, nothing there. **Why?** The question stays on screen until S07 answers it, and S11
replays it with every hop named.

## Prerequisites and links

**Watch first (season 2):** E0 "Which milestone is which?" (the map; the milestone ribbon used on every title card).
E1 needs nothing else. Season 1 is optional.

**Season 1 reused:** E0 S09 (the "numbered door" and the lunch-box image of a container,
`videos/careonex-e0-commands/script.md:166-180`) — reused with a "still true" badge for the door, and a RED
then-vs-now beat for the `"8080:8080"` rule. E0 S10's line "127.0.0.1 always means this same computer" (script:189)
is still true and is quoted.

**The course versions (GREY "Course version" tags, linked not re-taught):**

| Idea | AC215 video, chapter | Used in |
| --- | --- | --- |
| Two containers, one network; ports on the wire; who can reach whom; Compose | L4 `ac215-l04-flexible-workflow-ports`, 18:40 "Two little computers, one network", 21:43 "Send a message: ports on the wire", 22:56 "Who can reach whom", 27:44 "Compose: the same app, declared" | S03, S04, S07 |
| "A name is not localhost"; one server, two addresses; the browser is the integrator | L10 `ac215-l10-cloud-connect`, 17:46, 19:52, 22:22 | S07, S09 |
| A Python function becomes a URL; uvicorn vs FastAPI; `--host 0.0.0.0`; 422 | L18 `ac215-l18-apis-frontend`, 03:04 "v1: a server, an app, a port", 05:42 "A Python function becomes a URL" | S02, S05 |
| CORS and the preflight (the browser's rule, not the server's) | L18, 27:55 "Last year's pages: CORS and the preflight" | S09 |
| Alive vs ready probes (`/healthz` vs `/readyz`) | L18, 11:16 "Start the API: alive, then ready" | S08 (ponder 3) |
| "Who may call it, and who it runs as" | L14 `ac215-l14-serverless-deployment`, 15:13 | S09 (one sentence; the home is E9) |

**Feeds:** E3 (the WebSocket in detail: every message, the audio frames), E4 (the `/retrieve` request in the voice
path and retrieve's nine stops), E6 (Compose networks, health checks, `just up` / `just demo`), E9 (HTTPS hop by hop,
the load balancer, the API key's journey from Secrets Manager).

## Length and parts

~27 minutes final. Narration **~3,580 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm ≈ 20.6 narration minutes;
× 1.3 for terminals, diagrams and ponder timers ≈ 27 min). Word budgets per scene are targets (±15 %).

- **Part 1 · One machine = S01–S06** (~1,720 words, ~13 min): the hook, a process, ports, loopback vs every
  interface, the anatomy of an HTTP request, status codes. Everything happens on one laptop.
- **Part 2 · Many machines = S07–S11** (~1,860 words, ~14 min): names (DNS), three ways to talk, who may knock, the
  sealed envelope, recap.

**The seam** is the moment the second network room appears. Part 1 ends on S06's last frame: the status-code picture
complete, and the hook's fourth line still RED: "`localhost:8080` inside `web`: connection refused. Everything in
Part 1 happened in one network room. But `web` has its own room: its own walls, its own `localhost`, its own address.
It is not a separate computer; E6 shows what it shares." Part 2 opens on V-A zooming *into* the `web`
container. Both parts end on a clean frame (the table; the replayed three-address diagram).

## Colours (season table, applied)

| Thing in this episode | Colour / shape |
| --- | --- |
| The `retrieve` and `web` containers (our code) | BLUE rounded boxes, tag CONTAINER |
| The voice agent inside `web` | lighter BLUE box *nested inside* `web`, tag LIBRARY (it is never its own container) |
| A process (uvicorn) inside a container | BLUE outline with a small PID badge; the FastAPI app is a card inside it |
| The laptop (her Mac) | GREY `laptop()` frame; everything `just demo` starts sits inside it |
| Ports (8080, 8765, 443) | PINK numbered doors on a box's edge; `127.0.0.1` doors carry a small "residents only" sign |
| URLs, hostnames, DNS names (`localhost`, `retrieve`, `<SERVICE_URL>`) | PINK labels |
| The request in flight | YELLOW query token on a PINK numbered arrow, carrying a tiny envelope |
| The HTTP envelope | WHITE paper; headers written on the outside, JSON body inside; the reply carries a status badge (2xx WHITE, 4xx/5xx RED) |
| Three conversations | PINK by line style: REST = one thin arrow out and back; WebSocket = a held-open double line; Nova stream = a thick double line; thickness ∝ how long it stays open |
| TLS | the envelope gets a WHITE padlock seal; it breaks at the load balancer |
| AWS (Bedrock Nova Sonic, Bedrock KB, the M3 load balancer) | ORANGE boxes tagged AWS; the account boundary dashed ORANGE |
| The M3 Fargate task | BLUE box inside a dashed ORANGE outline, tag FARGATE TASK, RED stamp "deleted 11-26" |
| Mock mode pieces (`mock_corpus.json`, the fake caller) | the real thing's colour, dashed, tag FAKE |
| The café stranger, a malicious tab | WHITE person glyph / browser tab with a RED arrow that bounces |
| Money (a Bedrock call someone else triggers) | GOLD coin tag |
| The question | YELLOW |
| Errors (connection refused, 401, 403, 422, 5xx) | RED |
| INFERRED | PURPLE filled tag with its note |
| Conny's commit on the calendar ribbon | lane colour `#9FB4FF`; Nadir GOLD, Marco TEAL, Helen GREY (ribbon only) |

Never TEAL for containers (Marco's lane). No console screenshots, no logo.

## Running example

- **The program:** retrieve (`src/retrieve`), the one program every other part calls. One process, one port, five
  endpoints. In mock mode it answers from 14 bundled passages (`just demo`), so everything shown in this episode is
  free and needs no AWS login.
- **The question:** "What is the income limit for MLTSS in New Jersey?" (YELLOW). Its answer, the curated passage
  "Income limit 2026: $2,982 per month for a single applicant" (mock corpus, MEASURED), appears only as the payload
  the envelope carries back; this episode never explains *how* it was found (that is E4).
- **The laptop:** "your Mac", GREY, prompt `you@mac:~/AC215_CareOneX$` (never a real user or host name). The page is
  `http://localhost:8765`.
- **The places a request starts from:** the Mac's terminal (curl), the `web` container (the voice agent's
  `_post_json`), and — Milestone 3 only — the Mac's terminal again, aiming at `https://<SERVICE_URL>` (the deploy
  README's curl, `deploy/retrieve/README.md` §5–6). The same cloud address was also used from inside `web` by
  `just ui-cloud` (`docker-compose.cloud.yml:11-14`); say that once in S07, where the environment variable is the
  switch, and never draw it as Trip C.
- **Placeholders:** `<SERVICE_URL>` for the deleted ECS hostname, `<API_KEY>` for any key, `<TEAM_ACCOUNT_ID>`,
  `<KB_ID>` (in a real `/retrieve` answer `knowledge_base_id` is blurred; in mock mode it is literally `"mock"`),
  `<LAN_IP>` for the laptop's Wi-Fi address.
- **Two loud rules said once in S01:** "everything you see today runs on a laptop in mock mode: no AWS, no cost";
  "the cloud address in this episode is a placeholder; the service was deleted on 26 November".

## Visual set pieces (the 3Blue1Brown part)

Class names go in `scenes/common.py`; the shared ones go to `careonex_kit.py` in the season's toolkit PR.

- **V-A · `RequestTrace` — three addresses, one request (introduced here; reused in E3, E4, E6, E8, E9, E12). Scenes
  S01, S04, S07, S10, S11.** One fixed layout for the whole season: the GREY laptop on the left two thirds, a dashed
  ORANGE AWS boundary on the right third. Inside the laptop: a terminal window (top left), the BLUE `web` container
  (bottom left) with its LIBRARY box "voice agent", the BLUE `retrieve` container (centre) with a PINK door "8080" on
  its edge, and the laptop's own outer wall with PINK doors "8080" and "8765". A YELLOW token with an envelope travels
  along PINK numbered arrows. Three trips, drawn one after the other, each leaving a faint trace:
  1. **Trip A (terminal → `localhost:8080`)**: hop ① terminal → the laptop's door 8080 (label `localhost:8080`);
     hop ② Docker's porter (a small GREY figure at the door) opens a *second* connection to retrieve's door 8080
     (label "connection B"); hop ③ uvicorn → FastAPI card → the reply returns along both connections. The porter
     never opens the envelope (caption: "Docker moves bytes, it does not read HTTP").
  2. **Trip B (`web` → `retrieve:8080`)**: hop ① the voice agent asks a PINK phone book "retrieve?" (appears fully
     only in S07; in S01 it is a "?"); hop ② straight across the GREEN-free Compose network cable to retrieve's door
     8080. No laptop door involved. History chip (small, GREY): "`retrieve:8080` since 10-04, first called by the
     `voice` container (now `voice-smoke`); from `web` since 10-19" (`git show 56d9958:docker-compose.yml`, service
     `voice`; `web` born in `804cb13`).
  3. **Trip C (`https://<SERVICE_URL>`)**: the token starts in the **terminal** (the deploy README's curl, as in
     Trip A), leaves the laptop through the wall, crosses into the ORANGE
     area: hop ① public phone book; hop ② a padlocked envelope to an ORANGE "load balancer" box at door 443; hop ③
     the padlock breaks, plain envelope to a BLUE retrieve box inside a dashed ORANGE FARGATE TASK outline at door
     8080. A RED "deleted 11-26" stamp lands on the task when the trip ends.
  4. **The failing fourth line**: a token leaves `web` aimed at "localhost:8080", makes a U-turn *inside* `web`
     (a tiny loop arrow), knocks on a door that is not there and bounces RED: "connection refused".
  Ordinal numbers in YELLOW circles; the hop being explained glows; the season's journey tracker strip at the top
  shows `terminal · web · retrieve · AWS` with the current hop lit.

- **V-E1a · `ProcessAndDoors` — a process holds a door (S02, S03).** A BLUE container; inside it a BLUE-outline
  process box with a PID badge **`[1]`** (inside its container uvicorn is the ENTRYPOINT's process, so it is PID 1;
  INFERRED from `src/retrieve/Dockerfile:21-22` until capture L1 shows `Started server process [1]`; a small GREY "see
  E6" chip for why) and the label `careonex-retrieve serve`; inside the process a uvicorn strip and a FastAPI card with a route list
  (`GET /`, `GET /health`, `POST /retrieve`, `POST /rerank`, `GET /corpus`, `GET /docs`). A PINK door "8080" on the
  container edge lights when uvicorn prints `Uvicorn running on http://0.0.0.0:8080`. Second container `web` with its
  own process `python server.py` (PID 1 in its container too), door 8765, listening on `0.0.0.0:8765` inside the
  container. A third ghost door "443" floats on the ORANGE side, dashed. When the
  process stops, its door goes dark: "no process, no door".

- **V-E1b · `TwoWalls` — loopback vs every interface (S04).** Zoom into one machine: it has two network cards drawn as
  two walls: an inner wall marked `127.0.0.1` (loopback: only things *inside* this machine can reach it) and an outer
  wall marked "Wi-Fi card · `<LAN_IP>`". A server listening on `127.0.0.1` puts its door only in the inner wall; on
  `0.0.0.0` it puts the same door in every wall. Then nest: the container gets its own **network room** inside the laptop, with its own two walls, labelled
  "network namespace (own walls), same kernel" — it is not a separate computer (GREY "see E6" chip: what it shares,
  and the hidden Linux VM Docker Desktop runs on a Mac). uvicorn listens on `0.0.0.0` *inside* the container (door in the container's outer wall, so
  Docker's porter can reach it). The **publish rule** `"127.0.0.1:8080:8080"` is a PINK label that splits into three
  tokens: `127.0.0.1` (which laptop wall gets the door) · `8080` (the laptop's door number) · `8080` (the container's
  door number). Swap the first token to `0.0.0.0` and a door appears in the laptop's Wi-Fi wall too: that is the M2
  picture.

- **V-E1c · `CafeFence` — the stranger and the bill (S04).** A café: the laptop on a table, a WHITE stranger glyph at
  the next table on the same Wi-Fi. M2 version (`0.0.0.0:8080->8080`, from the team's 2026-10-20 snapshot): the
  stranger's PINK arrow walks through the Wi-Fi wall into retrieve, which (no key locally) calls Bedrock: a GOLD coin
  drops from the team's purse per lookup. M4 version (`127.0.0.1:8080->8080`): the Wi-Fi wall has no door 8080; the
  stranger's arrow bounces RED ("connection refused"). The calendar ribbon stamps `49d9253 · 11-23 · Conny` for
  retrieve; for `web` the stamp reads `804cb13 · 10-19 · Nadir` ("closed from day one").

- **V-E1d · `HttpEnvelope` — a request unfolds (S05, S06).** A WHITE envelope. On the outside, line by line as the
  narrator reads them: the request line `POST /retrieve HTTP/1.1` (method in PINK, path in PINK, version GREY), then
  the headers as address-label stickers: `Host`, `Content-Type: application/json`, `Content-Length: 101`,
  `User-Agent`, `Connection: close`, and in the cloud variant `X-Api-Key: <API_KEY>`. An empty line (drawn as a fold).
  Inside: the JSON body, with the YELLOW query string. The reply comes back as a second envelope with a status badge
  stamped on it (`200 OK` WHITE; `422`, `401`, `403`, `5xx` RED) and its own header stickers (`server: uvicorn`,
  `content-type: application/json`). In S06 the badge stamps cycle through the table; for 5xx a small ORANGE AWS box
  behind retrieve throws a long error scroll with an ARN on it, which **our code tears off** and replaces with a
  short fixed card `{"error": "upstream_unavailable", "message": "The knowledge base search failed."}`; the scroll goes
  to a GREY "server log" box, never to the caller.

- **V-E1e · `PhoneBook` — names (S07).** A PINK phone book on the Compose network cable labelled `<project>_default`:
  entries `retrieve → (an IP on this network)`, `web → (another)`. The voice agent looks up "retrieve", gets a number,
  dials it. On the laptop, a *different* phone book (the Mac's): it has `localhost → 127.0.0.1` and the internet's
  names, but no page for `retrieve` (a RED "not found" when the terminal tries `curl http://retrieve:8080`). Inside
  every container, the first page of every phone book says `localhost → me`.

- **V-R · `ThreeConversations` — three ways to talk in one call (S08; reused in E3).** Three PINK lines between four
  boxes on one timeline (time runs left to right for a 40-second call): browser ⇄ `web` (`/ws/voice`, a double line
  open from "Start" to "End call", with tiny binary frames and JSON notes flowing both ways); `web` ⇄ Nova
  (ORANGE, a thick double line, opened right after the WebSocket and closed with it); voice agent → retrieve
  (`POST /retrieve`, a thin arrow that appears for about a second, once per tool call, out and back). A fourth thin
  arrow, page → `web` `POST /api/ask`, appears in the typed-question variant. Captions in three columns: *who opens it*
  · *how long it lives* · *what flows*.

- **V-E1f · `Bouncer` — who may knock (S09).** The `web` box with two guarded doors (`/ws/voice`, `/api/ask`) and an
  open door (`/`, `/static`, `/api/status`). A WHITE bouncer at the guarded doors reads one sticker on every envelope:
  `Origin`. Our page's envelope (`Origin: http://localhost:8765`) walks in. A tab from `https://evil.example`, open in
  the *same* browser, sends an envelope; the browser itself writes the true `Origin` sticker on it (the page's
  JavaScript cannot peel it off): RED `403 forbidden_origin`. Then retrieve's door in the M3 cloud: a different guard,
  a key reader (`x-api-key`), next to a door that stays open (`/health`) for the load balancer's knock.

- **V-E1g · `SealedEnvelope` — the TLS teaser (S10).** The Trip-C envelope gets a WHITE padlock seal on the laptop;
  public phone book → load balancer (ORANGE, door 443); the seal breaks there; the plain envelope walks the last hop to
  door 8080 inside AWS. A PURPLE INFERRED tag on the break point: "TLS ends at the load balancer — our app has no TLS
  code; settled in E9". A small inset: the voice agent's own outgoing calls to `https://bedrock-runtime…` are sealed
  too, by the AWS SDK, not by our code.

## Journey tracker (top strip)

The season's tracker, applied: `terminal · laptop door · web · phone book · retrieve · (AWS)`. Part 1 lights only the
first, second and fifth stops; Part 2 lights `web` and `phone book`; S10 lights `(AWS)` in dashed ORANGE with "M3 only".
No tracker in S01's first 20 seconds and in S11's test-yourself card.

## Scene plan

Notation: **SHOW** = the picture; **SAY (intent)** = what the narration must achieve, in plain words (the script
writes the actual lines); **TOY** = the CareOneX example on screen, quoted; **TAG** = evidence tag on screen;
**≈ s** = approximate final seconds (narration ÷ 2.9 words/s × 1.3). `path:line` is at `b75a300`. MEASURED outputs
are from the 2026-11-30 scratch run (or, where marked "capture L…", must be re-recorded by Conny inside `just demo`
before the final render, because the scratch run was outside Docker).

### Part 1 · One machine

**S01 · Three addresses, one request (~200 words, ≈ 90 s) — `s01_hook.py` · `ThreeAddresses`.**
- SHOW: cold open on the JSON body, YELLOW. Three PINK address labels slide in beside it one by one; for each, the
  token simply reaches a BLUE retrieve box (for the third, the separate FARGATE copy on the ORANGE side). **No porter,
  phone book, padlock or load balancer yet**: each hop's icon is revealed in the scene that teaches it (S04 the porter,
  S07 the phone book, S10 the padlock and the load balancer). Then the fourth line: `localhost:8080` from inside
  `web`, the U-turn, RED "connection refused". Card: *"Same body. Same program. Three addresses work, one fails.
  Why?"* Milestone ribbon: Trip A stamped M2 (10-04); Trip B stamped "`retrieve:8080` since 10-04 (voice container);
  web since 10-19"; Trip C stamped M3 (11-11 → 11-26, dashed, "deleted").
- SAY (intent): the puzzle; "by the end you will name every hop"; the third address is the same program but a
  different running copy of it, in the cloud (S02 makes that distinction precise); this is the dictionary episode —
  five words (process, port, request, name, connection) and two guards (fences, seal) on one program; everything
  today runs in mock mode, free.
- TOY: `docker-compose.yml:145` `CAREONEX_RETRIEVE_URL: http://retrieve:8080`; `README.md:117` "The retrieve API |
  http://localhost:8080"; for the third address, the deploy README's Mac-side curl (`deploy/retrieve/README.md` §6,
  `curl -s "$URL/retrieve" …`, with `$URL` drawn as `https://<SERVICE_URL>`).
- TAG: READ IN CODE (three addresses); the fourth line INFERRED until capture L1b, then CAPTURED LIVE.

**S02 · A program is a process (~220 words, ≈ 100 s) — `s02_process.py` · `ProgramIsProcess`.**
- SHOW: a terminal types `careonex-retrieve serve`; V-E1a builds: the process box appears with its PID badge, uvicorn
  inside, the FastAPI card with its route list. The start-up lines scroll in a terminal panel. **Two kinds of panel,
  never mixed:** a panel drawn inside the BLUE container uses capture L1 (`docker compose logs retrieve`: `Started
  server process [1]` …); until L1 exists, the scratch-run lines go in a separate terminal titled **"bare run on the
  laptop, no Docker"**: `INFO: Started server process [8086]` … `CAREONEX_API_KEY is not set: the API key check is
  off` … `CAREONEX_MOCK=1: /retrieve answers from mock_corpus.json; no AWS calls` … `Uvicorn running on
  http://0.0.0.0:8080 (Press CTRL+C to quit)`. Then a second process for `web`: `python server.py`, in the container
  `Uvicorn running on http://0.0.0.0:8765` (INFERRED from `src/web/Dockerfile:13-14` until L1); the scratch run's
  `Uvicorn running on http://127.0.0.1:8765` appears only in the "bare run" terminal.
- SAY (intent): a program on disk is a recipe; a **process** is the recipe being cooked right now, with a number
  (PID) the operating system gives it. One recipe can be cooked in two kitchens at once: the retrieve on the laptop
  and the retrieve that ran in the cloud in M3 were the same program, two processes (callback for the hook). Ours: retrieve's command starts **uvicorn**, the web server, which hosts
  **FastAPI**, our routes; it "serves" = it waits for knocks forever. Startup makes **no AWS call**: the Bedrock client
  is created lazily on the first lookup, and `/health` never touches AWS — which is why a health check can call it
  every 5 seconds for free. Born-on beat: `/health` appeared with the first tool call on 2026-10-04 (`c7aa75f`).
- TOY: `src/retrieve/careonex_retrieve/cli.py:24-28` (`uvicorn.run("careonex_retrieve.app:app", host="0.0.0.0",
  port=args.port, …)`); `src/retrieve/Dockerfile:19-22` (`PORT=8080`, `EXPOSE 8080`, `ENTRYPOINT
  ["careonex-retrieve"]`, `CMD ["serve"]`); `app.py:58-62` (lazy Bedrock client); `app.py:91-99` (`/health`).
- TAG: READ IN CODE; the bare-run start-up lines MEASURED (scratch run, outside Docker; PID never read aloud); PID 1
  in the container INFERRED until capture L1, then CAPTURED LIVE.
- Quick check (untimed, 3 s): "Two processes, two doors. If retrieve's process dies, what happens to door 8080?" —
  "It goes dark: no process, no door."

**S03 · Ports are numbered doors (~270 words, ≈ 120 s) — `s03_ports.py` · `NumberedDoors`.**
- SHOW: V-E1a widened: one machine with a row of door slots along its wall (a caption "up to 65,535", no pan),
  three lit: 8080, 8765 and, ghosted on the ORANGE side, 443 with a small ORANGE receptionist glyph ("load balancer")
  beside it. Last beat: two doors joined by a PINK phone line, label "connection (TCP)". Season 1 E0 S09's door picture in a "still true" badge. A second process tries
  to open door 8080 while retrieve holds it: RED `Bind for 127.0.0.1:8080 failed: port is already allocated` (the
  team's troubleshooting row).
- SAY (intent): an IP address finds the *machine*; a **port** picks the *door* on it; one door, one listening process.
  Our three numbers and who stands behind each. 443 is the standard door for HTTPS, which is why the cloud URL had no
  number in it; in the cloud a receptionist, the **load balancer**, stood at door 443 and forwarded each letter to
  retrieve (one sentence; S10 draws it, E9 owns it). Why two of our programs can't share 8080. Close with the fifth
  word (~60 words): before any letter, the two sides open a **connection** — a phone call between two doors (TCP).
  HTTP letters travel on it. `Connection: close` (S05) means "hang up after one reply"; a WebSocket (S08) is a call that
  stays open.
- TOY: `docker-compose.yml:104` `- "127.0.0.1:8080:8080"`, `:155` `- "127.0.0.1:8765:8765"`;
  `deploy/retrieve/express-service.json:9` `"containerPort": 8080`; `docs/milestone4/team-tasks/3-one-command-mock-mode.md:940`
  (the "port is already allocated" row and its fix `lsof -nP -iTCP:8080 -sTCP:LISTEN`).
- TAG: READ IN CODE; TEAM NOTES (troubleshooting row). Course version: AC215 L4, 21:43.

**S04 · Loopback vs every interface (~400 words, ≈ 180 s + 8 s ponder) — `s04_loopback.py` · `LoopbackAndCafe`.**
- SHOW: V-E1b. First the two walls of one machine; `127.0.0.1` door vs `0.0.0.0` doors. Then the nested container;
  uvicorn on `0.0.0.0` inside it; the publish rule splitting into three tokens. Then V-E1c, the café: M2 snapshot
  line from the team's own capture,
  `retrieve   careonex/retrieve:local   Up 6 minutes (healthy)   0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp`
  and `web … 127.0.0.1:8765->8765/tcp`, then the M4 rendered config (`host_ip: 127.0.0.1`, `published: "8080"`,
  `target: 8080`). The stranger bounces. The diff of `49d9253` (two lines) and its comment. Ribbon stamps for both
  doors.
- SAY (intent): `127.0.0.1` (and its name `localhost`) = "this machine only"; `0.0.0.0` as a *listen* address =
  "answer on every network card I have". Inside a container the server *must* listen on `0.0.0.0`, or Docker's porter
  (which arrives on the container's network card, not its loopback) can't reach it. The **publish rule** decides what
  the outside world sees: `host_ip:host_port:container_port`. In Milestone 2 retrieve's laptop door was open to the
  Wi-Fi; locally retrieve has no key, so anyone at the café could have sent lookups — and each lookup is a paid Bedrock
  search. On 2026-11-23 Conny's commit put a "residents only" sign on that door; `web`'s door had had one since its
  first day, because the bridge has no login at all. (`web`'s own listen-address switch, `127.0.0.1` bare vs `0.0.0.0`
  in its container, is exercise 6, not narration.)
- TOY: `docker-compose.yml:101-104` (quote the comment verbatim: "127.0.0.1 only: locally retrieve has no API key,
  so on all interfaces anyone on the same network could call POST /retrieve and spend Bedrock money. web and voice
  still reach it as http://retrieve:8080."); `docs/milestone2/running-instances.md:1,6-7` (captured 2026-10-20 02:25
  UTC); `git show 49d9253 -- docker-compose.yml` (`-      - "8080:8080"` / `+      - "127.0.0.1:8080:8080"`);
  `src/web/Dockerfile:13-14` (`CAREONEX_WEB_HOST=0.0.0.0`, comment "Compose publishes the port on 127.0.0.1 only (the
  bridge has no authentication)"); `src/web/server.py:339-343` (bare default `127.0.0.1`); `api/auth.py:30-31` (no key
  set → no check). Rendered config: `docker compose config` → `host_ip: 127.0.0.1` for both ports (MEASURED).
- TAG: READ IN CODE; TEAM NOTES (M2 snapshot, commit message); MEASURED (rendered config). INFERRED (PURPLE) on "the
  porter arrives on the container's network card": the reason, from Docker's networking; settled by exercise 7's
  variant or the team doc's `/proc/net/tcp` check (`docs/retrieve-voice-request-path.md:40`, TEAM NOTES).
- **PONDER 1** (8 s): "uvicorn listens on `0.0.0.0` inside the retrieve container. Can the stranger at the café reach
  it?" → No. `0.0.0.0` opens doors in the *container's* walls; the laptop's Wi-Fi wall only gets a door if the publish
  rule says so, and `127.0.0.1:8080:8080` says "loopback only".
- Course version: AC215 L4, 22:56 "Who can reach whom".

**S05 · Anatomy of an HTTP request (~420 words, ≈ 190 s) — `s05_http.py` · `HttpEnvelopeScene`.**
- SHOW: V-E1d with the bytes the voice tool sends **in the simplest case: no caller details yet, no program named**
  (caption on screen), captured by a socket listener (MEASURED):
  ```
  POST /retrieve HTTP/1.1
  Accept-Encoding: identity
  Content-Length: 101
  Host: retrieve:8080            ← in the scratch run: 127.0.0.1:18080
  User-Agent: Python-urllib/3.12 ← scratch run: 3.13
  Content-Type: application/json
  Connection: close

  {"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5, "search_mode": "baseline"}
  ```
  (Script authors: show the captured lines exactly, with the two scratch-run values; the arrows are the narrator's
  translation to the in-Compose case, and the `Host` arrow stays INFERRED. Capture L1c can replace the User-Agent
  value only; see its row. `Accept-Encoding` and `Connection` are drawn GREY: `Connection: close` is narrated with
  S03's phone-call line, `Accept-Encoding` is not narrated.) Then the code that wrote
  it, side by side: `retrieval.py:30-36`. Then the reply envelope from `curl -v localhost:8080/health` (MEASURED):
  `HTTP/1.1 200 OK`, `server: uvicorn`, `content-length: 23`, `content-type: application/json`, body
  `{"ok":true,"mock":true}`. Then two short exchanges as stamped envelopes:
  `{"query":"x"}` → `422` with `"msg":"String should have at least 2 characters"`; and the M3 key variant: retrieve
  run with a key set, the same body without `x-api-key` → `401 {"error":"unauthorized","message":"Missing or wrong
  x-api-key header."}`; with the header → 200.
- SAY (intent): HTTP is a letter format. The **request line**: method (`POST` = "here is something for you to
  process"; `GET` = "give me"), the **path** (`/retrieve` = which function behind the door), the protocol. The
  **headers**: labels on the envelope that the post office and the receiver read — `Host` (which name I dialled),
  `Content-Type` (the body is JSON), `Content-Length`, and in the cloud `X-Api-Key`. A blank line. The **body**: the
  JSON, which FastAPI checks against a form (`RetrieveRequest`: query 2 to 1,000 characters, `top_k` 1 to 20) before
  our function ever runs — break the form and FastAPI answers 422 for us. The **response**: a status line with a
  number, its own headers, a JSON body. One sentence: in a real call our code also adds the caller's age, county and
  program to the letter; E4 opens that fuller letter. The 401: when the server has a key (`CAREONEX_API_KEY`) and the letter doesn't
  carry it, the guard at the door answers before any search runs. Locally Compose never sets the key; that is exactly
  why S04's door sign matters. Born-on beat: the key check and our short error shape came with Helen's commit
  `5eba552` on 2026-11-11 (M3 objective 5).
- TOY: `src/voice/careonex_voice/knowledge/retrieval.py:30-36` (`headers = {"content-type": "application/json"}`;
  `if os.environ.get("CAREONEX_RETRIEVE_API_KEY"): headers["x-api-key"] = …`; `urllib.request.Request(url, data=…,
  headers=headers, method="POST")`), `:77` (`payload = {"query": text, "top_k": 5}`), `:86` (`payload["search_mode"] =
  mode`), `:98` (`_post_json(f"{RETRIEVE_URL}/retrieve", payload, RETRIEVE_TIMEOUT_S)`);
  `src/retrieve/careonex_retrieve/api/models.py:16-25` (`query: str = Field(min_length=2, max_length=1000)`, `top_k:
  int = Field(default=…, ge=1, le=20)`); `api/auth.py:27-33` (`require_api_key`, `secrets.compare_digest`, `raise
  ApiError(401, "unauthorized", "Missing or wrong x-api-key header.")`).
- TAG: MEASURED (wire bytes, `/health` exchange, 422, 401 with a practice key in mock mode); READ IN CODE (the code).
  Course version: AC215 L18, 05:42.
- Quick check (untimed): "Which line tells retrieve the body is JSON?" — `Content-Type: application/json`.

**S06 · Status codes as a vocabulary (~220 words, ≈ 100 s + 8 s ponder) — `s06_status.py` · `StatusVocabulary`.**
- SHOW: a "who answered" picture with **five rows on screen**: 200 (our code), 401/403 (our guards: retrieve's key
  reader, the bridge's bouncer), 422 (FastAPI's form check), 502 (our code: the one we depend on failed), 503-HTML (the
  load balancer, not us). Each row is a stamped reply envelope (2xx WHITE, 4xx/5xx RED) with the answerer's glyph; no
  line numbers on screen. The full table below, with its line refs, goes to `exercises.md` (and is the script
  author's source):

  | Code | Our name for it | Who answers | Where |
  | --- | --- | --- | --- |
  | 200 | OK (also when the reranker fell back) | our code | `app.py:137-158` |
  | 401 | `unauthorized` (key missing or wrong) | our code (key guard) | `api/auth.py:33` |
  | 403 | `forbidden_origin` (another website) | the bridge | `src/web/server.py:102-105` |
  | 404 / 405 | no such path / wrong method | FastAPI, `{"detail": …}` | MEASURED |
  | 422 | the body breaks the form | FastAPI `{"detail":[…]}` (retrieve); `{"error":"invalid_request",…}` (bridge `/api/ask`) | `api/models.py:3`; `server.py:93-99` |
  | 502 | `upstream_unavailable` (Bedrock failed) / `retrieve_unavailable` (bridge can't reach retrieve) | our code | `app.py:155-157`; `server.py:149-156` |
  | 503 | `knowledge_base_unavailable`, `corpus_unavailable`, `model_unavailable` | our code | `app.py:146, 111, 117, 120` |
  | 503 (HTML) | the load balancer's own page, ~30 s after a deploy | AWS, not us | `deploy/retrieve/README.md:223-224` |
  | 504 | `model_timeout` (`/rerank`) / `retrieve_timeout` (bridge, 12 s) | our code | `app.py:124-125`; `server.py:147-151` |

  Then V-E1d's tear-off: an AWS error scroll with an ARN line (drawn as `arn:aws:…:<TEAM_ACCOUNT_ID>:…`) is torn off,
  goes to the server log; the caller gets the short card. (The bridge's twist — retrieve's 401 leaves the bridge as
  502 `retrieve_unavailable` — moves to E4 by default; see the trim order.)
- SAY (intent): the first digit is the whole story: 2 = it worked, 4 = **you** sent something wrong, 5 = **we** (or
  someone behind us) failed. Our code always answers its own errors with two fields — a stable code a program can
  switch on, and a fixed sentence a person can read — and never forwards AWS's message, because AWS messages can
  contain resource ARNs and an ARN contains the account number. Honest footnote: FastAPI's own answers (422, 404,
  405) keep FastAPI's `detail` shape; only the bridge rewrites its 422. And one 503 isn't ours at all: right after a
  cloud deploy the load balancer answered with an HTML page for about 30 seconds — if a 503 arrives as HTML, the
  receptionist answered, not our program. What the *voice agent* does with any failure: it tells Nova "could not
  verify", never a figure from memory (E4 tells that story).
- TOY: `api/errors.py:3-4` (docstring: "The message is fixed text written in the code, never an exception's own
  text: AWS error messages can contain resource ARNs, and with them the account id."), `:24-26` (the handler);
  `app.py:155-157` (`log.exception(...)  # the full AWS error stays in the server log` / `raise ApiError(502,
  "upstream_unavailable", "The knowledge base search failed.")`); `src/web/server.py:79-81` (AskError docstring);
  `retrieval.py:23-27, 107-109` (the "could not verify" guidance, one line only).
- TAG: READ IN CODE; MEASURED (404, 405, 422 bodies); TEAM NOTES (the HTML 503 and its 30 s).
- **PONDER 2** (8 s): "A reply says `503` and its body is an HTML page. Who sent it?" → Not retrieve: our 503s are
  always JSON with an `error` code. In M3 it was the load balancer, which had no healthy copy of retrieve to send you
  to yet.
- **End of Part 1** (clean frame): the table, and the hook's fourth line still RED in the corner: "Everything so far
  happened in one network room. But `web` has its own network room: its own walls, its own `localhost`, its own
  address. It is not a separate computer; E6 shows what it shares." (GREY "see E6" chip.)

### Part 2 · Many machines

**S07 · Names: DNS (~400 words, ≈ 180 s + 8 s ponder) — `s07_dns.py` · `NamesNotPlaces`.**
- SHOW: Part 2 title card with the ribbon. V-A zooms into `web`: it has its own walls, its own loopback, its own
  `localhost`. V-E1e: the Mac's phone book vs the Compose network's phone book. The terminal tries
  `curl http://retrieve:8080/health` on the Mac: RED "Could not resolve host" (capture L1b). Inside `web`: the lookup
  `retrieve → 172.x.x.x` (capture L1b, number shown as captured, it is a private address), the request succeeds; the
  same from `web` to `localhost:8080` U-turns: last line `urllib.error.URLError: <urlopen error [Errno 111] Connection
  refused>` (a `ConnectionRefusedError` underneath, in the chained traceback; capture L1b). **PONDER 3 runs here,
  before the reveal** (see below). Only after its answer does the hook's fourth line turn from RED to explained
  (WHITE).
- SAY (intent): computers dial numbers; people (and programs) remember names. **DNS** is the phone book from names to
  numbers. Compose creates one private network per project, named after the folder (`<project>_default`), and gives it
  its own phone book with one entry per service — that is why `retrieve` is a hostname inside the network, and only
  there. "A name is not a place; it's a page in a phone book, and every machine reads its own book." First page of
  every book: `localhost` = me. So inside `web`, `localhost:8080` asks `web` itself for door 8080, and nobody in `web`
  holds that door. The team wrote the same idea into a code comment. On the Mac, `localhost:8080` works only because
  of S04's publish rule; in M3, a public phone book turned `<SERVICE_URL>` into the load balancer's numbers (E9).
  One switch changes where the voice agent looks: the environment variable `CAREONEX_RETRIEVE_URL`, the only line
  `docker-compose.cloud.yml` changed for `web` (plus the key).
- TOY: `docker-compose.yml:122, 145` (`CAREONEX_RETRIEVE_URL: http://retrieve:8080`); `docker-compose.yml:105`
  (retrieve's own health check, `urlopen('http://127.0.0.1:8080/health', …)`, every 5 s, for PONDER 3);
  `src/web/server.py:59` (comment "inside Compose the retrieve service is a hostname, not localhost"; **crop the quote
  to this one line**, so `:61`'s port-80 guess never appears on screen); `docker compose
  config` → `networks: default: name: m4_default` (MEASURED in a folder named `m4`; yours is named after your folder);
  `src/voice/careonex_voice/config.py:9` (`RETRIEVE_URL = os.environ.get("CAREONEX_RETRIEVE_URL", "")…`);
  `docker-compose.cloud.yml:11-14` (web's two environment lines, hostname as `<SERVICE_URL>`: the same switch pointed
  `web`'s voice agent at the cloud in `just ui-cloud`).
- TAG: READ IN CODE; MEASURED (network name); CAPTURED LIVE (L1b, after Conny runs it; INFERRED until then).
  Course version: AC215 L10, 17:46 "A name is not localhost"; L10, 19:52 "One server, two addresses".
- **PONDER 3** (8 s, asked *before* the fourth line's reveal): "retrieve's health check calls
  `http://127.0.0.1:8080/health` from inside retrieve, every 5 seconds, and it works. The voice agent calling
  `localhost:8080` from inside `web` fails. Why?" → `localhost` is whoever is asking. Inside retrieve that is
  retrieve, which holds door 8080; inside `web` it is `web`, which only holds 8765. The right address from `web` is
  `http://retrieve:8080`. (`docker-compose.yml:105-106` vs `:158-159`, web's own check on `127.0.0.1:8765`.)

**S08 · Three ways to talk (~560 words, ≈ 250 s + 8 s ponder) — `s08_conversations.py` · `ThreeWaysToTalk`.**
- SHOW: opening beat (~80 words of narration), *frontend and backend*: the browser's very first letter is
  `GET /`; `web` answers with `index.html`, then `app.js` (GET `/static/…`). Those files, running in the browser, are
  the **frontend**. The **backend** is `server.py` (the bridge) plus the voice-agent library inside `web`, and behind
  it retrieve. V-R's four boxes get labels that stay for the season: **frontend** (browser) · **backend** (`web`:
  bridge + voice-agent library) · **backend's backend** (retrieve) · **external** (Nova, ORANGE). Quick check (untimed):
  "Which box is the frontend, and where does its code come from?" → the browser; its files are served by `web` from
  `src/web/static/`.
  Then V-R on a 40-second call timeline. Each line appears with its opening handshake in a small panel:
  1. **REST**: the S05 envelope, out and back in about a second, once per tool call (thin PINK arrow, born and gone).
  2. **WebSocket**: the browser's `new WebSocket(\`${scheme}://${location.host}/ws/voice\`)` (`app.js:198`); the
     handshake (MEASURED, curl): request with `Connection: Upgrade`, `Upgrade: websocket`, `Origin:
     http://localhost:8765` → `HTTP/1.1 101 Switching Protocols`, then the first two messages arrive on the same
     connection: `{"type":"status","message":"Connecting to the voice agent…"}` and `{"type":"ready","message":
     "Connected. You can speak now.","provider":"fake","knowledge_mode":"rag","input_sample_rate":16000,…}`. The line
     becomes a held-open double line; tiny binary frames (audio) and JSON notes flow both ways.
  3. **Bidirectional stream to Nova**: ORANGE thick double line from the voice agent (inside `web`) to
     `https://bedrock-runtime.us-east-1.amazonaws.com`, opened by `invoke_model_with_bidirectional_stream`; audio
     up at 16 kHz, audio down at 24 kHz, events both ways. In mock mode this line is dashed, tag FAKE: the scripted
     caller never leaves the laptop.
  Three-column caption builds: who opens it (curl / the voice agent · the page · the voice agent) · how long it lives
  (one exchange · the whole call · the whole call) · what flows (one JSON letter each way · audio frames + JSON notes
  · audio + JSON events).
- SAY (intent): REST is a **letter**: you write, you wait, one reply, the connection may close. That's enough for a
  lookup. A voice call can't be letters: your voice has to keep flowing up while Nova's keeps flowing down, and the
  bridge must also be able to *push* news you didn't ask for ("a lookup started", "you interrupted"). A **WebSocket**
  starts life as one ordinary HTTP request that asks to "upgrade"; the server answers `101 Switching Protocols`, and
  from then on the same connection is a two-way pipe for the whole call. The bridge then opens a second long line, to
  AWS: Nova Sonic's **bidirectional stream**, where both sides talk at once. So one spoken question uses all three:
  the page holds a WebSocket to `web`, the voice agent inside `web` holds a stream to Nova, and when Nova asks for the
  lookup tool, our code writes one REST letter to retrieve. Nova never sends HTTP to retrieve; only our process does.
  The typed path ("Ask in writing") is simpler: one REST letter from the page to `web`'s `/api/ask`, which writes
  another to retrieve. Details of the WebSocket messages are E3; the tool call is E4.
- TOY: `src/web/static/index.html`, `app.js` (served by `web`, the frontend); `src/web/static/app.js:198-199`;
  `src/web/server.py:216-224` (`@app.websocket("/ws/voice")` … `await
  ws.accept()`), `:243-246` (the `ready` message), `:233-235` (`send_bytes` for audio); `src/voice/careonex_voice/
  providers/nova_sonic/session.py:63` (`endpoint_uri=f"https://bedrock-runtime.{self.region}.amazonaws.com"`), `:84`
  (`invoke_model_with_bidirectional_stream`); `providers/nova_sonic/config.py:13-14` (16000 / 24000);
  `retrieval.py:98` (one POST per tool call); `providers/fake.py:61-62` (the fake caller's real tool call through the
  normal path); `app.js:302-303` (the typed path's `fetch('/api/ask', {method:'POST', …})`).
- TAG: READ IN CODE; MEASURED (the 101 handshake and the first two messages, scratch run; re-record in DevTools as
  capture L2-lite). INFERRED (PURPLE, small): "Nova's stream runs over HTTP/2" — not visible in our code; settled by
  the AWS SDK's documentation; say it only as a footnote, or not at all.
- **PONDER 4** (8 s): "Why not send your voice as a REST letter every 32 ms?" → Each letter waits for its own
  reply, and the server could never push "you interrupted" or Nova's audio to the page unasked; a WebSocket is one
  call that stays open both ways. (`app.js:198-199`; `server.py:233-235` `send_bytes`.) (The `/health`-keyless
  question moved to S09 as an untimed quick check; E9 owns it as a timed ponder.)

**S09 · Who may knock (~400 words, ≈ 180 s + 8 s ponder) — `s09_knock.py` · `WhoMayKnock`.**
- SHOW: V-E1f. Concentric fences around `web`: ring 1 the laptop wall (`127.0.0.1`, from S04) stops the café
  stranger; ring 2 the bouncer reads `Origin`. A malicious tab in the same browser: its JavaScript can reach
  `localhost` (it runs on your laptop!) — ring 1 lets it through — but its envelopes carry `Origin:
  https://evil.example`, stamped by the browser. Two MEASURED exchanges side by side:
  `POST /api/ask` with `Origin: https://evil.example` → `HTTP/1.1 403 Forbidden` `{"error":"forbidden_origin",
  "message":"Open the application at http://localhost:8765."}`; the WebSocket handshake with the same origin →
  `HTTP/1.1 403 Forbidden`, no 101 (uvicorn log: `"WebSocket /ws/voice" 403`). With no `Origin` at all (plain curl):
  403 too. Then a GREY panel "no CORS middleware anywhere in `src/`" (MEASURED, grep). Then a jump to M3 (dashed
  ORANGE): retrieve's own door had a different guard, the key reader; `/health` open beside it.
- SAY (intent): the bridge has **no login**. Two fences make that acceptable for a laptop demo. Fence one is S04's
  door sign: only programs on this laptop can connect. But "programs on this laptop" includes every website open in
  your browser: their JavaScript runs on your machine and *can* reach `localhost`. Fence two: browsers write an
  `Origin` header on every request a page makes, naming the site that made it, and the page's own code cannot change
  it. The bridge accepts exactly two origins, its own page at `localhost:8765` and `127.0.0.1:8765`, on the two doors
  that cost money (`/ws/voice` starts a Nova session on your AWS login; `/api/ask` reaches retrieve). Why not CORS?
  CORS is the browser's rule about whether a page may *read* another site's reply — it does not stop the request from
  arriving, and WebSockets aren't covered by it at all. So the team checks `Origin` itself, on purpose; and `curl` can
  forge any `Origin`, which is why fence one still matters. Retrieve has no origin check: its callers are programs; in
  the cloud its guard was the API key. Born-on beats: WebSocket origin check with the page (Marco, 10-19, `9b258df`);
  the same rule on `/api/ask` with typed questions (Marco, 11-23, `02e0efc`); the key (Helen, 11-11).
- TOY: `src/web/server.py:33-34` (`ALLOWED_ORIGINS = frozenset({"http://127.0.0.1:8765", "http://localhost:8765"})`),
  `:102-105` (`require_local_origin` → `AskError(403, "forbidden_origin", …)`), `:167`
  (`@app.post("/api/ask", dependencies=[Depends(require_local_origin)])`), `:218-223` (the WebSocket check and its
  comment "This is NOT suitable as a public web service; anyone with host access may use AWS."), `:1-5` (module
  docstring); tests that prove it: `src/web/tests/test_ask.py:54-58` (three bad origins, retrieve never called),
  `tests/system/test_user_flows.py:105-110` (`test_the_bridge_refuses_other_websites`, a real Chromium in CI).
- TAG: READ IN CODE; MEASURED (the two 403s, grep for CORS); INFERRED (PURPLE) for "a page cannot fake `Origin`"
  and "WebSockets are outside CORS" — standard browser behaviour, settled by MDN "Origin" and "Cross-Origin Resource
  Sharing"; and for "1008 in the code, 403 on the wire" — the close-before-accept becomes an HTTP 403 in this uvicorn
  version (MEASURED outside Docker; L7 confirms inside).
- Quick check (untimed, next to the key reader): "Why must `/health` stay keyless?" → its callers are machines with
  no key (Compose's health check every 5 s; in M3 the load balancer), and it touches no AWS. (`docker-compose.yml:105-109`;
  `src/retrieve/API.md:24`; `deploy/retrieve/express-service.json:6`.) E9 owns this as a timed ponder. Course version:
  AC215 L18, 11:16 (alive vs ready).
- **PONDER 5** (8 s): "`curl` can forge any `Origin`. Is the Origin check pointless?" → No. It stops other *browser
  tabs*, whose `Origin` the browser writes and the page cannot change. A `curl` user must already be running a program
  on your laptop, and fence one (`127.0.0.1`) already limits who that can be.
- **Ownership:** E1 owns the three-conversation contrast (S08) and the Origin fence (S09). E3's season-plan ponder 2
  ("The bridge only listens on your laptop. Why does it still check `Origin`?") repeats q6 and should become a "see E1
  S09" callback chip (see open question 9).
- Course version: AC215 L10, 22:22 "The browser is the integrator"; L18, 27:55 (CORS and the preflight).

**S10 · A sealed envelope (~250 words, ≈ 110 s) — `s10_tls.py` · `SealedEnvelopeTeaser`.**
- SHOW: V-E1g on Trip C. The envelope from S05, now with `Host: <SERVICE_URL>` and `X-Api-Key: <API_KEY>` stickers,
  gets a WHITE padlock seal on the laptop. Public phone book → the load balancer's door 443 → seal breaks → plain
  envelope to door 8080 in the FARGATE TASK (RED "deleted 11-26" stamp). Inset 1: `cli.py:27` circled: `uvicorn.run(…,
  host="0.0.0.0", port=args.port, …)` — no certificate argument anywhere (MEASURED: grep for `ssl_certfile`,
  `certfile` in `src/` finds nothing). Inset 2: the voice agent's own sealed calls to
  `https://bedrock-runtime.us-east-1.amazonaws.com`, sealed by the AWS SDK. Inset 3 (one beat): the browser lets the
  page use the microphone at `http://localhost:8765` without a seal, because browsers treat `localhost` as a
  trustworthy place; that's why the README says to open the page by `localhost`, not by a Wi-Fi address.
- SAY (intent): over the internet, letters travel through strangers' machines, so they go in a sealed envelope:
  **HTTPS** = HTTP inside **TLS**. Only the two ends can open it, and the receiving end proves its name with a
  certificate. Our code never seals or opens an envelope itself: when we are the *client* (calls to AWS), the AWS SDK
  seals them; when we were the *server* in Milestone 3, the load balancer opened them and passed a plain letter to
  door 8080, inside AWS's private network. That last part is our best inference from the code (no certificate is ever
  given to uvicorn), and episode 9 settles it. Locally there is no envelope at all — every hop stays inside one laptop.
- TOY: `src/retrieve/careonex_retrieve/cli.py:27`; `deploy/retrieve/express-service.json:6, 9` (`/health`, port
  8080; no TLS field); `providers/nova_sonic/session.py:63`; `README.md:144` ("Open the page as http://localhost:8765
  or http://127.0.0.1:8765, not by a LAN IP or another host name: the bridge accepts only those two origins").
- TAG: READ IN CODE; MEASURED (grep); INFERRED (PURPLE, filled) "TLS ends at the load balancer; the ALB→task hop is
  plain HTTP inside the VPC" — reason: no TLS code, container port 8080; settle: at the M5 recreate, `curl -sv
  https://<SERVICE_URL>/health` shows the certificate, and `aws elbv2 describe-listeners` shows 443/HTTPS (E9).
  INFERRED (small) "browsers treat localhost as a secure context for the microphone" — settle: MDN "Secure contexts".

**S11 · Recap: three addresses, one request (~220 words, ≈ 100 s) — `s11_recap.py` · `RecapAndTest`.**
- SHOW: V-A replayed at full size, all four lines, each hop now revealed with its icon and labelled. The card is
  **"five words and two guards"**: the five words — process (PID badge), port (door, with the loopback / publish-rule
  sign under it), request (envelope), name (phone book), connection (line style) — light up in a row; below them the
  two guards — fences (door sign, bouncer, key reader) and seal (padlock). Then the "Test yourself" card (below).
  Then the "see you in" chips: E3 (the WebSocket's messages), E4 (the request's journey inside retrieve), E6 (how
  Compose builds this network), E9 (the sealed envelope hop by hop).
- SAY (intent): the answer to the hook in one breath per address, each saying **which process answered**:
  `localhost:8080` from the Mac = through the laptop's loopback door, which the publish rule connects to retrieve —
  answered by the retrieve process in the laptop's container; `retrieve:8080` from `web` = a name in the Compose phone
  book, straight to retrieve's own door — the same laptop process; `https://<SERVICE_URL>` = a public name, a sealed
  envelope opened by the load balancer, a key at the door — answered by a *different* process, the same recipe cooked
  in a Fargate task (S02); `localhost:8080` inside `web` = `web` itself, nobody home. Then: "you closed one of these
  doors yourself on 23 November".
- TAG: none new.

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 ThreeAddresses | 200 | S07 NamesNotPlaces | 400 |
| S02 ProgramIsProcess | 230 | S08 ThreeWaysToTalk | 560 |
| S03 NumberedDoors | 270 | S09 WhoMayKnock | 420 |
| S04 LoopbackAndCafe | 380 | S10 SealedEnvelopeTeaser | 250 |
| S05 HttpEnvelopeScene | 420 | S11 RecapAndTest | 230 |
| S06 StatusVocabulary | 220 | | |
| **Part 1** | **1,720** | **Part 2** | **1,860** |

Total ≈ **3,580 words** ≈ 20.6 narration minutes at 174 wpm → ≈ 26–27 minutes final (terminals, envelope animations,
five 8-second ponder timers). Part 1 ≈ 13.3 min, Part 2 ≈ 13.1 min. S06's bridge-twist beat is already moved to E4 (and
exercise 2's bonus). If the script still runs long, trim in this order: S03's "port already allocated" beat (move to
exercises), S10's microphone inset (move to E3). Never trim S04's café or S07's phone book: they are the episode.

## Pause-and-ponder moments

Five timed ponders (8 s, YELLOW timer, quiz style), the AC215 density Conny confirmed (3–5 per ~30 min,
`videos/ac215-l18-apis-frontend/BRIEF.md:606-609`), plus nine untimed **quick checks** (a question on screen for
~3 s, answered in the next sentence) so a question arrives roughly every 2 minutes, as the house rule asks
(`AGENTS.md` gate 3). Which density to use is open question 1.

| # | scene (≈ final time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| q1 | S02 (≈ 2:40) | quick | "If retrieve's process stops, what happens to door 8080?" | It goes dark: no process, no door. |
| q2 | S03 (≈ 4:00) | quick | "Why does the cloud URL have no `:443` in it?" | 443 is HTTPS's default door; browsers and curl fill it in. |
| **P1** | S04 (≈ 6:50) | timed | "uvicorn listens on `0.0.0.0` inside the container.\nIs it exposed to the café Wi-Fi?" | No. The publish rule decides: `127.0.0.1:8080:8080` = loopback only. |
| q3 | S05 (≈ 9:30) | quick | "Which line tells retrieve the body is JSON?" | `Content-Type: application/json`. |
| q4 | S05 (≈ 10:00) | quick | "Locally, why is there no 401?" | Compose never sets `CAREONEX_API_KEY`, so the check is off; the door sign is the guard. |
| **P2** | S06 (≈ 12:50) | timed | "A `503` arrives as an HTML page.\nWho sent it?" | Not retrieve (our errors are JSON). The load balancer (S03's receptionist), with no healthy target yet. |
| **P3** | S07 (≈ 16:20, before the reveal) | timed | "retrieve's health check calls `127.0.0.1:8080` from inside retrieve and works.\n`localhost:8080` from inside `web` fails. Why?" | `localhost` is whoever asks: retrieve holds 8080; `web` only holds 8765. |
| q8 | S08 (≈ 17:30) | quick | "Which box is the frontend, and where does its code come from?" | The browser; `web` serves its files from `src/web/static/`. |
| q5 | S08 (≈ 18:30) | quick | "Does Nova ever send an HTTP request to retrieve?" | No. Nova asks for a tool by name; our process writes the letter. |
| **P4** | S08 (≈ 20:20) | timed | "Why not send your voice as a REST letter every 32 ms?" | Each letter waits for a reply; the server could never push "you interrupted" or Nova's audio unasked. |
| q6 | S09 (≈ 21:30) | quick | "A malicious tab can reach `localhost`. Which fence stops it?" | The `Origin` check (fence two), not the `127.0.0.1` bind. |
| q9 | S09 (≈ 22:30) | quick | "Why must `/health` stay keyless?" | Its callers are machines with no key (Compose, the load balancer), and it touches no AWS. (E9 owns the timed version.) |
| **P5** | S09 (≈ 23:10) | timed | "`curl` can forge any `Origin`.\nIs the Origin check pointless?" | No: it stops other browser tabs; a curl user is already on your laptop, and fence one covers that. |
| q7 | S10 (≈ 24:30) | quick | "Does our Python ever open an HTTPS envelope?" | Not as a server: the load balancer did (INFERRED). As a client, the AWS SDK seals our calls. |

## Recap: "Test yourself" (S11; answers in `exercises.md`)

1. Name the process behind door 8080 and the command that starts it. Why can a health check call `/health` every 5
   seconds for free?
2. Read `"127.0.0.1:8080:8080"` token by token. What would `"8080:8080"` change, and for whom?
3. Write the first line, two headers and the body of the request the voice tool sends to retrieve.
4. You get `422`, `401`, `403`, `502`, and an HTML `503`. For each: who answered, and whose mistake is it?
5. Why does `http://retrieve:8080` work inside `web` and fail in your Mac's terminal?
6. In one spoken question, which of the three connections opens first, which lives longest, and which happens once per
   lookup?
7. Two fences guard the bridge. Which stranger does each one stop?
8. Which box in V-R is the frontend, which the backend, and which the backend's backend?

The card groups these under **five words** (process 1, port 2, request 3–4, name 5, connection 6) and **two
guards** (fences 7; the seal is S10's quick check), so later "see E1" chips point at one of them.

## Exercises (for `exercises.md`; on her laptop, exact commands)

All free unless marked. Run from the repo root of a clone of `milestone4`. Use **mock mode** (`just demo`) unless an
exercise says otherwise: it needs no AWS login and costs nothing. Stop everything with `just down`.

1. **Meet the process and its door (free).**
   ```bash
   just demo
   docker compose ps                    # read the PORTS column: 127.0.0.1:8080->8080/tcp, 127.0.0.1:8765->8765/tcp
   docker compose logs retrieve | head  # "Started server process", "Uvicorn running on http://0.0.0.0:8080"
   curl -v localhost:8080/health        # read every > and < line; expect {"ok":true,"mock":true}
   curl -s localhost:8080/ | python3 -m json.tool   # the endpoint list
   ```
   Questions: which lines did curl write, which did uvicorn write? What does `server: uvicorn` tell you?
2. **Break the form on purpose (free).**
   ```bash
   curl -si -X POST localhost:8080/retrieve -H 'content-type: application/json' -d '{"query":"x"}'
   curl -si -X POST localhost:8080/retrieve -H 'content-type: application/json' -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":50}'
   curl -si localhost:8080/retrieve        # GET instead of POST
   curl -si localhost:8080/nope
   curl -s  -X POST localhost:8080/retrieve -H 'content-type: application/json' -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}' | python3 -m json.tool | head -40
   ```
   Expect 422 (`string_too_short`), 422 (`less_than_equal`), 405, 404, then 200 with five mock passages and
   `"knowledge_base_id": "mock"`. Which of these bodies have `error`/`message`, and which have `detail`? Why?
   Then read S06's **full status table** (all nine rows with their `app.py` / `server.py` line refs; it lives here,
   not on screen) and find each code in the source. Bonus: retrieve's 401 reaches the bridge as what? (502
   `retrieve_unavailable`: status codes are per hop; E4 tells it.)
3. **The café test (free; do it on your home network, not a public one).**
   ```bash
   ipconfig getifaddr en0                       # macOS: your Wi-Fi address (call it <LAN_IP>; never commit it)
   curl -m 3 http://<LAN_IP>:8080/health        # expect: Connection refused (no door in the Wi-Fi wall)
   curl -m 3 http://127.0.0.1:8080/health       # expect: 200
   lsof -nP -iTCP:8080 -sTCP:LISTEN             # who holds the laptop's door 8080 (Docker's process)
   ```
   Then read `git show 49d9253 -- docker-compose.yml` and say, in one sentence, what your commit changed for the
   `<LAN_IP>` line.
4. **Two phone books (free).**
   ```bash
   curl -m 3 http://retrieve:8080/health        # on the Mac: Could not resolve host
   docker compose exec web python -c "import socket; print(socket.gethostbyname('retrieve'))"
   docker compose exec web python -c "import urllib.request as u; print(u.urlopen('http://retrieve:8080/health').read())"
   docker compose exec web python -c "import urllib.request as u; print(u.urlopen('http://localhost:8080/health').read())"
   docker network ls | grep _default
   ```
   Expect a private IP, then `b'{"ok":true,"mock":true}'`, then a traceback whose last line is
   `urllib.error.URLError: <urlopen error [Errno 111] Connection refused>` (a `ConnectionRefusedError` underneath,
   earlier in the chained traceback; MEASURED outside Docker with a closed port), then `<your-folder>_default`.
   Explain the third result in one sentence.
5. **The bouncer (free).**
   ```bash
   curl -si -X POST localhost:8765/api/ask -H 'content-type: application/json' \
        -H 'origin: https://evil.example' -d '{"query":"Does JACC have an income limit?"}'
   curl -si -X POST localhost:8765/api/ask -H 'content-type: application/json' \
        -H 'origin: http://localhost:8765' -d '{"query":"Does JACC have an income limit?"}' | head -c 400
   curl -si -m 3 localhost:8765/ws/voice -H 'Connection: Upgrade' -H 'Upgrade: websocket' \
        -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==' \
        -H 'Origin: https://evil.example' | head -3
   ```
   Expect 403 `forbidden_origin`, 200 with passages, `HTTP/1.1 403 Forbidden`. Change the last `Origin` to
   `http://localhost:8765` and you get `101 Switching Protocols` and the first two messages. (This is capture L7.)
   Why does the forged `Origin` from curl work, and why is that acceptable here?
6. **Turn the key on, in mock mode (free; no AWS).** Retrieve checks a key only when `CAREONEX_API_KEY` is set, and
   Compose never sets it. Run a second retrieve outside Docker on another door:
   ```bash
   cd src/retrieve
   CAREONEX_MOCK=1 CAREONEX_API_KEY=practice-key uv run careonex-retrieve serve --port 8081
   # in a second terminal:
   curl -si localhost:8081/health
   curl -si -X POST localhost:8081/retrieve -H 'content-type: application/json' -d '{"query":"What is the income limit for MLTSS in New Jersey?"}'
   curl -si -X POST localhost:8081/retrieve -H 'content-type: application/json' -H 'x-api-key: practice-key' -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":1}' | head -c 300
   ```
   Expect 200, 401 `unauthorized`, 200. Which line of `api/auth.py` produced each? Note the bare process prints
   `Uvicorn running on http://0.0.0.0:8081`: outside Docker, `0.0.0.0` really does open the door on your Wi-Fi card.
   Stop it with Ctrl-C when done, and try exercise 3's `<LAN_IP>` curl against 8081 *before* you stop it, on your
   home network only, to see the difference a publish rule makes. Then the same idea for `web`: `server.py:339-343`
   listens on `127.0.0.1` when run bare and on `0.0.0.0` in its container because `src/web/Dockerfile:13-14` sets
   `CAREONEX_WEB_HOST=0.0.0.0`; why must the container version be `0.0.0.0`? Last, `curl -v localhost:8080/health`
   and read the first `Trying` lines: does your Mac try IPv6 `::1` before `127.0.0.1`? (misconception 14)
7. **Watch the three conversations in the browser (free).** With `just demo` running, open
   `http://localhost:8765`, DevTools → Network. (a) Type a question in "Ask in writing" → click the `/api/ask` row:
   Headers (`Request Method: POST`, `Status Code: 200`, request header `Origin: http://localhost:8765`), Payload
   (`{"query":…,"top_k":5}`), Response. (b) Start a voice call → the `ws` row `/ws/voice`: status 101, Messages tab
   with `status`, `ready`, then binary frames and the `tool` notes. Which of the three conversations from S08 can you
   *not* see in DevTools, and why? (The Nova stream: it runs from the `web` container, not from your browser; in mock
   mode it doesn't exist.)
8. **(Optional, costs a small amount per lookup — one KB Retrieve call plus one embedding call (INFERRED; no team doc
   prices it; settle with the AWS pricing pages for Bedrock Knowledge Bases, S3 Vectors and Titan embeddings, or Cost
   Explorer for the team's November bill); needs `aws sso login --profile careonex-team`.)** The
   same request against real Bedrock:
   ```bash
   just up
   curl -s -X POST localhost:8080/retrieve -H 'content-type: application/json' \
        -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}' | jq 'del(.knowledge_base_id) | {top_k, latency_ms, n: (.passages|length)}'
   just down
   ```
   Always delete `knowledge_base_id` before you save or share the output. This is the season's capture A8 (E4's home).

## Needs a live capture (Conny runs these; all local, free, no AWS unless marked)

Raw output goes to `references-private/` (git-ignored); only redacted copies are committed, tagged CAPTURED LIVE with
the date. Every capture is optional: without it the scene uses the MEASURED scratch-run output above or an
`illustration` panel.

| Task | Scene | What to run | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **L1** (season list) | S02, S05 | `just demo`, then `curl -v localhost:8080/health` | the full `-v` exchange; `docker compose logs retrieve \| head -8` (start-up lines) | the date header is fine; the PID is fine but never read aloud; your shell prompt (user and host name) |
| **L1b** (new) | S01, S07 | exercise 4's five commands | the `Could not resolve host` line; the private IP of `retrieve`; the traceback's last line, `urllib.error.URLError: <urlopen error [Errno 111] Connection refused>`; the network name | nothing secret (private `172.x` IPs are fine); crop your folder path if it contains your name |
| **L1c** (new, optional) | S05 | `docker compose cp <episode>/checks/wire_capture.py web:/tmp/wire_capture.py && docker compose exec web python /tmp/wire_capture.py` (a socket listener on 127.0.0.1:18080 inside `web` plays retrieve and prints the bytes `lookup_program_info` sends; `checks/` sits next to this brief) | the request bytes as sent from inside `web`: **`User-Agent: Python-urllib/3.12`** changes; **`Host` stays `127.0.0.1:18080`**, because the script points the client at its own listener (`wire_capture.py:5,15`). A real `Host: retrieve:8080` capture would need a listener on the Compose network (e.g. a socket listener on `0.0.0.0:18080` in a container on `<project>_default`, with `CAREONEX_RETRIEVE_URL=http://<that-service>:18080`); without it, keep the S05 arrow "in Compose: `retrieve:8080`" as INFERRED. (`docker compose logs retrieve` is no substitute: it prints only `"POST /retrieve HTTP/1.1" 200 OK`, no headers or body, and `/api/ask` sends `{query, top_k}` without `search_mode`, `server.py:145`.) | none |
| **L1d** (new) | S04 | exercise 3 (`<LAN_IP>` refused, loopback 200) and `docker compose ps` | the two curl results and the PORTS column | **replace your Wi-Fi IP with `<LAN_IP>`**; your shell prompt |
| **L1 DevTools** (season list) | S05, S08, S09 | exercise 7 (a) | an `illustration` redraw of the Headers / Payload / Response panes, plus the text values copied out (no screenshot is published) | none expected; check no extension or bookmark names show |
| **L2-lite** | S08 | exercise 7 (b), first five messages only | `101`, `status`, `ready` (with sample rates), the first `tool` note | none |
| **L7** (season list) | S09 | exercise 5's WebSocket curl, foreign and own origin | `403 Forbidden` vs `101 Switching Protocols`; `docker compose logs web` lines `"WebSocket /ws/voice" 403` and `connection rejected (403 Forbidden)` | none |
| A8 (season list, optional, **costs a small amount per lookup**, INFERRED, see exercise 8) | S05 alt | exercise 8 | `top_k`, `latency_ms`, passage count; one passage's `title` and `effective_date` | **`knowledge_base_id` (delete it with jq)**, bucket names in any `s3_key`/`source_url` |

**Never run for this episode:** anything under `docker-compose.cloud.yml` (`just ui-cloud`, `just smoke-cloud`) — the
service is deleted and its comment tells you to read the secret with `get-secret-value`, which this season never runs.

## Glossary of new terms (one intuitive sentence each)

- **Program / process**: a program is a recipe on disk; a process is that recipe being cooked right now, with a number
  (PID) the operating system hands it.
- **PID**: the ticket number the operating system gives each running process.
- **uvicorn**: the web server process that holds the door and speaks HTTP, so our Python only has to handle requests.
- **FastAPI**: the library that turns our Python functions into routes (`POST /retrieve` → `post_retrieve`) and checks
  each request body against a form.
- **Route / endpoint / path**: the part after the host (`/retrieve`, `/health`) that picks which function answers.
- **Serving**: a process sitting by its door, waiting for knocks, forever.
- **IP address**: the street address of a machine on a network.
- **Port**: a numbered door on that machine; one door, one listening process.
- **Network interface (card)**: one of a machine's walls to the outside world — the Wi-Fi card, the loopback, a
  container's virtual card.
- **Loopback, `127.0.0.1`, `localhost`**: the inner wall every machine has to itself; `localhost` is its name, and it
  always means "me", wherever you stand.
- **`0.0.0.0` (as a listen address)**: "put my door in every wall I have".
- **Publish rule (`host_ip:host_port:container_port`)**: Docker's sign on the laptop's door saying which wall it is in
  and which container door it leads to.
- **Docker's port forwarding**: a porter at the laptop's door who opens a second connection to the container and moves
  bytes without reading them.
- **HTTP**: the letter format programs use: a request line, header labels, a blank line, a body; a reply with a status.
- **Method (`GET`, `POST`)**: the verb on the envelope — "give me" vs "here is something to process".
- **Header**: a label on the envelope (`Host`, `Content-Type`, `X-Api-Key`, `Origin`) read before the body.
- **Body / JSON**: the letter inside; JSON is the agreed handwriting.
- **Status code**: the number stamped on the reply; first digit 2 = done, 4 = your mistake, 5 = ours or someone behind us.
- **422**: "your letter doesn't fit the form" — FastAPI's automatic check against `RetrieveRequest`.
- **401 / 403**: "who are you?" (no or wrong key) vs "I know who you are, and no" (wrong origin).
- **502 / 503 / 504**: "the one I depend on failed" / "I can't serve right now" / "the one I depend on was too slow".
- **ARN**: AWS's full name for a resource, which includes the account number — why AWS error text never reaches a caller.
- **DNS**: the phone book that turns names into IP addresses; every machine reads its own.
- **Compose network / service DNS**: the private network Compose builds per project, with its own phone book listing
  each service by name (`retrieve`, `web`).
- **REST request**: one letter, one reply (`POST /retrieve`).
- **WebSocket**: an HTTP request that asks to "upgrade" and then stays open as a two-way pipe for the whole call
  (`/ws/voice`).
- **101 Switching Protocols**: the reply that says "yes, from now on this connection is a WebSocket".
- **Bidirectional stream**: a long connection where both sides talk at the same time (the voice agent ⇄ Nova Sonic).
- **Origin**: the header the browser writes on every request a page makes, naming the site that made it.
- **CORS**: the browser's rule about whether a page may *read* a reply from another site; it does not stop the request
  and does not cover WebSockets.
- **API key (`x-api-key`)**: a shared password carried in a header; the M3 retrieve compared it with
  `CAREONEX_API_KEY`.
- **Health check**: a machine knocking on `/health` every few seconds to ask "are you alive?".
- **HTTPS / TLS**: HTTP inside a sealed envelope that only the two ends can open; the server proves its name with a
  certificate.
- **TLS termination**: the place where the envelope is opened — in M3, the load balancer (INFERRED).
- **Load balancer**: the receptionist at the cloud's public address who forwards each visitor to a healthy copy of
  retrieve (E9 in depth).

## Misconceptions to address

1. **"`localhost` is one place."** It is "me" from wherever you stand: your Mac, the `web` container and the `retrieve`
   container each have their own. (S07)
2. **"`0.0.0.0` means anyone can reach it."** Inside a container it only opens the container's own walls; the publish
   rule decides what the laptop exposes. Outside Docker (a bare `uv run … serve`) it really does open the Wi-Fi wall.
   (S04, exercise 6)
3. **"The `127.0.0.1` bind is about security against hackers in general."** It's about money and a missing password:
   locally retrieve has no key and the bridge has no login, and every lookup or Nova session is billed to the team. (S04)
4. **"Docker reads my request."** Docker's port forwarding moves bytes between two connections; it never reads HTTP.
   The cloud load balancer *does* read it. (S04, S10)
5. **"Nova calls retrieve."** Nova asks for a tool by name inside its stream; our Python process writes the HTTP letter.
   (S08)
6. **"The voice agent is a separate service the page talks to."** It's a library inside `web`; the page only talks to
   the bridge, over one WebSocket (and `/api/ask`). (S08; home in E3)
7. **"A WebSocket is a different network."** It begins as an ordinary HTTP request on the same door (8765) and is
   upgraded in place (`101`). (S08)
8. **"CORS protects our server."** CORS is enforced by browsers on *reading* replies; it doesn't stop requests, doesn't
   cover WebSockets, and we have no CORS middleware at all. The `Origin` check is our own code. (S09)
9. **"Every error we return has `error` and `message`."** Ours do; FastAPI's own 404/405/422 keep `{"detail": …}`. (S06)
10. **"A 503 means retrieve is broken."** If it is HTML, the load balancer sent it (no healthy target yet). (S06)
11. **"We wrote HTTPS code in Milestone 3."** No TLS code exists in `src/`; the load balancer and the AWS SDK do the
    sealing. (S10)
12. **"Networking is a Milestone 3 cloud topic."** The local request path is M2 (10-04, first called from the `voice`
    container; `web` joined on 10-19); the key and HTTPS are M3; the door sign on retrieve and the origin check on
    `/api/ask` are M4. (S01, S11)
13. **"`/health` being open is a hole."** It is open on purpose: machines without keys call it, it touches no AWS and
    returns nothing secret. (Ponder 4)
14. **(small; exercises only, not narrated) "`localhost` and `127.0.0.1` are identical everywhere."** `localhost` is a
    *name*; curl may try IPv6 `::1` first and fall back to `127.0.0.1` (MEASURED on Linux in the scratch run: `IPv6:
    ::1`, then `Trying 127.0.0.1:8080`; on a Mac INFERRED — settle with `curl -v localhost:8080/health` on her laptop,
    capture L1). The bridge accepts both spellings as origins (`server.py:34`).

## SOURCES (every on-screen fact)

`b75a300` = CareOneX `milestone4`. "scratch run" = 2026-11-30 offline measurement described in the preamble.

| # | On-screen fact | Source | Tag |
| --- | --- | --- | --- |
| 1 | `web` reaches retrieve at `http://retrieve:8080` | `docker-compose.yml:145` (also `:122` voice-smoke) | READ IN CODE |
| 2 | Mac reaches it at `http://localhost:8080` | `README.md:117`; `justfile:17` | READ IN CODE |
| 3 | M3 address `https://<SERVICE_URL>` via `CAREONEX_RETRIEVE_URL`, with `CAREONEX_RETRIEVE_API_KEY` | `docker-compose.cloud.yml:9-14` (hostname masked) | READ IN CODE |
| 4 | Cloud service deleted 2026-11-26 | SEASON2 "Start here" §4; `docs/milestone4/design.md:248` | TEAM NOTES |
| 5 | `careonex-retrieve serve` → `uvicorn.run(…, host="0.0.0.0", port=args.port)` | `src/retrieve/careonex_retrieve/cli.py:24-28`, `:157` | READ IN CODE |
| 6 | `PORT=8080`, `EXPOSE 8080`, `ENTRYPOINT`/`CMD serve` | `src/retrieve/Dockerfile:19-22`; `config.py:13` | READ IN CODE |
| 7 | Start-up log lines incl. `Uvicorn running on http://0.0.0.0:8080` | scratch run of `careonex-retrieve serve` in mock mode | MEASURED |
| 8 | Bedrock client created lazily; `/health` makes no AWS call | `app.py:58-62`, `:91-99` | READ IN CODE |
| 9 | `/health` and the first tool call born 2026-10-04 | `git log -S '/health'` → `c7aa75f` | READ IN CODE |
| 10 | Ports 8080 / 8765 published on `127.0.0.1` | `docker-compose.yml:104, 155`; `docker compose config` (`host_ip: 127.0.0.1`) | READ IN CODE; MEASURED |
| 11 | Container port 8080 in the cloud config | `deploy/retrieve/express-service.json:9` | READ IN CODE |
| 12 | "port is already allocated" row and `lsof` fix | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:940` | TEAM NOTES |
| 13 | The 127.0.0.1 comment (quoted verbatim) | `docker-compose.yml:101-102` | READ IN CODE |
| 14 | M2 snapshot `0.0.0.0:8080->8080/tcp`, web `127.0.0.1:8765->8765/tcp`, no `(healthy)` on web | `docs/milestone2/running-instances.md:1, 6-7` | TEAM NOTES |
| 15 | `"8080:8080"` from 2026-10-04 | `git log -S '"8080:8080"'` → `56d9958` | READ IN CODE |
| 16 | Conny's commit changed retrieve's bind and added web's health check, 2026-11-23 | `git show 49d9253` | READ IN CODE |
| 17 | `web` on `127.0.0.1:8765` since 2026-10-19 (Nadir) | `git log -S '127.0.0.1:8765'` → `804cb13` | READ IN CODE |
| 18 | Workstream note "publish retrieve on 127.0.0.1 only, like web"; owner Conny | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:3, 823-828` | TEAM NOTES |
| 19 | web listens on `0.0.0.0` in the container, `127.0.0.1` bare | `src/web/Dockerfile:13-14`; `src/web/server.py:339-343`; scratch run log `Uvicorn running on http://127.0.0.1:8765` | READ IN CODE; MEASURED |
| 20 | No key set → no check; Compose never sets it | `api/auth.py:21-31`; `docker-compose.yml:97-99` (no `CAREONEX_API_KEY`) | READ IN CODE |
| 21 | Docker forwarding = two TCP connections, bytes only; `0.0.0.0:8080` in `/proc/net/tcp` | `docs/retrieve-voice-request-path.md:40, 45-71` | TEAM NOTES |
| 22 | The exact request bytes the voice tool sends | scratch run: socket listener + `lookup_program_info_sync` | MEASURED |
| 23 | The code that builds them | `src/voice/careonex_voice/knowledge/retrieval.py:30-36, 77, 82-88, 98` | READ IN CODE |
| 24 | Container Python 3.12 → `Python-urllib/3.12`; `Host: retrieve:8080` in Compose | `src/web/Dockerfile:3`; `docker-compose.yml:145` | INFERRED (User-Agent settled by L1c; `Host` stays INFERRED, L1c's listener is on 127.0.0.1) |
| 25 | `curl -v localhost:8080/health` exchange (`server: uvicorn`, `{"ok":true,"mock":true}`) | scratch run | MEASURED |
| 26 | `RetrieveRequest` limits (query 2–1000, top_k 1–20, search_mode list) | `api/models.py:16-25`; docstring `:3` | READ IN CODE |
| 27 | `{"query":"x"}` → 422 `string_too_short` "String should have at least 2 characters"; `top_k` 50 → 422; GET → 405; unknown → 404 | scratch run (TestClient and curl) | MEASURED |
| 28 | Key set, no header → 401 `{"error":"unauthorized","message":"Missing or wrong x-api-key header."}`; `/health` still 200; right key → 200 | scratch run with a practice key; `api/auth.py:27-33` | MEASURED; READ IN CODE |
| 29 | Key and short error shape born 2026-11-11 (Helen) | `git log --diff-filter=A -- …/api/auth.py` → `5eba552`; SEASON2 E9 "Helen's key" | READ IN CODE; TEAM NOTES (name) |
| 30 | Error-code table (401, 502, 503 ×3, 504) | `app.py:105, 111, 117, 120, 125, 146, 157`; `api/auth.py:33` | READ IN CODE |
| 31 | The 400 `{"detail": …}` for parent context | `app.py:147-150` | READ IN CODE |
| 32 | Bridge 403/422/502/504 shapes | `src/web/server.py:79-105, 140-156` | READ IN CODE |
| 33 | "never AWS text: ARNs carry the account id" | `api/errors.py:3-4`; `app.py:155-157` | READ IN CODE |
| 34 | HTML 503 for ~30 s after steady state | `deploy/retrieve/README.md:223-224` | TEAM NOTES |
| 35 | Failure → "could not verify" guidance | `retrieval.py:23-27, 107-109` | READ IN CODE |
| 36 | Compose network named `<folder>_default` (`m4_default` here) | `docker compose config` | MEASURED |
| 37 | `ac215_careonex_default` for a normal clone | Compose naming rule | INFERRED (settle: `docker network ls`, L1b) |
| 38 | "inside Compose the retrieve service is a hostname, not localhost"; `/api/status` probe | `src/web/server.py:51-74` (comment `:59`, probe `:61`) | READ IN CODE |
| 39 | `retrieve` resolves inside `web`; fails on the Mac; `localhost:8080` refused inside `web` | Docker service DNS | INFERRED until L1b, then CAPTURED LIVE |
| 40 | `RETRIEVE_URL` read from the environment; 12 s timeout | `src/voice/careonex_voice/config.py:9-10` | READ IN CODE |
| 41 | The page opens `ws(s)://<host>/ws/voice` | `src/web/static/app.js:198-199` | READ IN CODE |
| 42 | Handshake `101 Switching Protocols`, then `status` and `ready` messages | scratch run (curl with `Upgrade` headers) | MEASURED |
| 43 | `ready` message fields | `src/web/server.py:243-246` | READ IN CODE |
| 44 | Nova endpoint `https://bedrock-runtime.<region>.amazonaws.com`, `invoke_model_with_bidirectional_stream` | `providers/nova_sonic/session.py:63, 84` | READ IN CODE |
| 45 | 16 kHz up, 24 kHz down | `providers/nova_sonic/config.py:13-14` | READ IN CODE |
| 46 | One POST per tool call; the fake caller makes a real one | `retrieval.py:92-98`; `providers/fake.py:61-62` | READ IN CODE |
| 47 | Typed path `fetch('/api/ask', {method:'POST', …})` | `src/web/static/app.js:302-303` | READ IN CODE |
| 48 | Nova never sends HTTP; "all HTTP is sent by voice" | `docs/retrieve-voice-request-path.md:159` | TEAM NOTES |
| 49 | `/health` keyless because the load balancer calls it; health check path | `src/retrieve/API.md:20-24`; `deploy/retrieve/express-service.json:6`; `docker-compose.yml:105-109` | TEAM NOTES; READ IN CODE |
| 50 | `ALLOWED_ORIGINS` and the two checks | `src/web/server.py:33-34, 102-105, 167, 216-223` | READ IN CODE |
| 51 | Foreign `Origin` → 403 `forbidden_origin` on `/api/ask`; no `Origin` → 403 | scratch run (curl); `src/web/tests/test_ask.py:54-58` | MEASURED; READ IN CODE |
| 52 | Foreign `Origin` on the WebSocket → HTTP 403 at handshake (code says close 1008) | scratch run; `server.py:222`; `design.md:416` | MEASURED (outside Docker); L7 |
| 53 | CI's real browser checks the bouncer | `tests/system/test_user_flows.py:105-110` | READ IN CODE |
| 54 | No CORS middleware in `src/` | `grep -rli cors src --include=*.py` → nothing | MEASURED |
| 55 | Origin check born 10-19 (WebSocket, Marco) and 11-23 (`/api/ask`, Marco) | `git log -S 'origin'` → `9b258df`; `git log -S ALLOWED_ORIGINS` → `4ece102`, `02e0efc` | READ IN CODE |
| 56 | "a page cannot fake `Origin`"; WebSockets outside CORS | browser behaviour | INFERRED (settle: MDN "Origin", "CORS") |
| 57 | No TLS code: no certificate argument to uvicorn anywhere | `cli.py:27`; `grep -rn 'ssl_certfile\|certfile' src` → nothing | READ IN CODE; MEASURED |
| 58 | TLS ends at the load balancer; plain HTTP to 8080 inside the VPC | `cloud-deploy-network` §12 | INFERRED (settle in E9 / M5 recreate) |
| 59 | Open the page by `localhost`, not a LAN IP | `README.md:144` | TEAM NOTES |
| 60 | Microphone allowed on `http://localhost` (secure context) | browser behaviour | INFERRED (settle: MDN "Secure contexts") |
| 61 | Season 1 E0 S09 door metaphor and `"8080:8080"` | `videos/careonex-e0-commands/script.md:166-189` (video repo) | TEAM NOTES (video) |
| 62 | `just demo` / `just up` commands and printed URLs | `justfile:13-18, 25-28` | READ IN CODE |
| 63 | Mock answer: curated passage, `$2,982 per month`, `knowledge_base_id: "mock"`, `rerank_status: not_requested` | scratch run `POST /retrieve` in mock mode | MEASURED |

## Errata to state (kindly, with the fix)

1. **Season plan, "both ports were your change"** → only retrieve's (`49d9253`); `web` had `127.0.0.1` from
   `804cb13`. Fix SEASON2 E1 outcome 6 and the "Start here" phrasing "the 127.0.0.1 binds" (plural) to "retrieve's
   127.0.0.1 bind". (S04)
2. **"Our error body is always `{"error","message"}`"** (SEASON2, `cloud-deploy-network` §12) → always for our own
   errors; FastAPI's 404/405/422 (and the parent-context 400) keep `{"detail": …}`. (S06)
3. **`server.py:222` closes with 1008; `design.md:416` says "close 1008"** → on the wire a foreign origin gets an HTTP
   `403` at the handshake and never a WebSocket (uvicorn rejects a close-before-accept with 403). The behaviour is
   right; the doc's wording is not. Fix: `design.md` "rejected with HTTP 403 at the handshake". (S09)
4. **`api/auth.py:3` "Every endpoint except GET /health requires the key"** → also `GET /`, `/docs`, `/openapi.json`
   are open (`API.md:20-21` says it right). (S05 footnote, or exercises)
5. **`docs/retrieve-voice-request-path.md`** → its picture is right, its line numbers and names are stale (see the
   conflict table); don't follow its line references. (Notes only)
6. **Season 1 E0 S09 `"8080:8080"`** → then-vs-now strip: `127.0.0.1:8080:8080` since 2026-11-23. (S04)
7. **`docker-compose.yml:112` comment "Nova 2 Sonic"** → the default is Nova 2.5 (`:149`). Not shown in this episode;
   say nothing unless the line is on screen.
8. **`/api/status` probes port 80 for an `https://` URL** (`server.py:61`, `parsed.port or 80`) → INFERRED bug in
   `just ui-cloud` mode. Not shown: S07's quote is cropped to `server.py:59`. Notes only; E9 may come back to it.

## Costs and teardown

Nothing in this episode creates or calls a billable resource: every on-screen run is mock mode (`just demo`) or a
scratch process with `CAREONEX_MOCK=1`, and `config.session()` raises if mock code ever tries to reach AWS
(`src/retrieve/careonex_retrieve/config.py:21-24`). GOLD appears only as the *idea* of cost in S04 (the café
stranger's coins: each real lookup is a Bedrock search) and S08 (the Nova line). Exercise 8 is the only paid step,
marked: a small amount per lookup (INFERRED, see exercise 8 for how to settle it). Teardown card in S11's description and in `exercises.md`: `just down`; Ctrl-C any
`uv run … serve` from exercise 6; nothing remains in AWS.

## Things never to do on screen

Season rules: no 12-digit account number (ARNs are drawn `arn:aws:…:<TEAM_ACCOUNT_ID>:…`), no SSO portal URL, no
deployed hostname (`<SERVICE_URL>` only). **Rule: `grep -n 'on.aws'` any file before quoting it on screen.** At
`b75a300` it appears in `docker-compose.cloud.yml:9,13`, `src/retrieve/API.md:14`, `deploy/retrieve/README.md:12`,
`README.md` (~335/344), `docs/milestone3/team-tasks/2-deployment-ecs-express.md`,
`docs/milestone3/iam/m3-request/README.md` and `docs/milestone3/reranker-inside-retrieve.excalidraw` — crop or mask
any panel quoting them, no KB or
data-source id (`knowledge_base_id` from a real run is deleted; the mock's `"mock"` is fine), no key or secret value
(`<API_KEY>`; the practice key `practice-key` is obviously fake and may be shown), no e-mail address (commit author
lines are never shown with their e-mail; `git log --format='%h %an %s'` only), no console screenshot, no logo, no
hand-typed output.

Episode-specific:
- Never show the laptop's real Wi-Fi address, user name, host name or home path: `<LAN_IP>`, `you@mac`.
- Don't say the café stranger could "hack" the laptop: say "send lookups the team pays for".
- Don't say `0.0.0.0` is "dangerous" without the context: it is required inside the container.
- Don't call CORS a server-side security feature or say we "enabled CORS"; we have none.
- Don't say Nova calls retrieve, or that the page calls retrieve directly.
- Don't present "TLS ends at the load balancer" without its PURPLE INFERRED tag.
- Don't run or show `just ui-cloud`, `just smoke-cloud`, or `aws secretsmanager get-secret-value`.
- Don't read PIDs, dates, container ids or IPs aloud ("a number", "a private address").
- Don't show the full author name of commit `5eba552`; say "Helen".

## Notes for script and scene authors

- **Shared code:** V-A `RequestTrace` belongs in `careonex_kit.py` (season toolkit PR) with: fixed layout, `trip(name,
  hops)`, `fail_trip()` (the U-turn), a swappable cloud side (ALB + FARGATE TASK + "deleted" stamp), and the journey
  tracker. Local to this episode: `ProcessAndDoors`, `TwoWalls`, `CafeFence`, `HttpEnvelope`, `PhoneBook`, `Bouncer`,
  `SealedEnvelope`; V-R `ThreeConversations` goes to the kit (E3 reuses it). Never reuse a scene class name.
- **Envelope text:** monospace (DejaVu Sans Mono), ≤ 10 lines on the outside; the body wraps at the comma before
  `"top_k"`. Header names exactly as captured.
- **Lexicon (TTS):** uvicorn ("you-vee-corn"), FastAPI, `localhost` ("local host"), `127.0.0.1` ("one-two-seven dot
  zero dot zero dot one", say it once fully, then "loopback"), `0.0.0.0` ("zero dot zero dot zero dot zero", then
  "all interfaces"), ports ("eighty-eighty", "eighty-seven sixty-five", "four forty-three"), `/ws/voice` ("slash w s
  slash voice"), WebSocket, `x-api-key` ("x A P I key"), JSON ("jay-son"), DNS, TLS, HTTPS, CORS ("cores"), 401/403/422
  ("four-oh-one", "four-oh-three", "four twenty-two"), `101` ("one-oh-one"), PID ("P I D"), MLTSS ("M L T S S"),
  Bedrock, Nova Sonic, Fargate, ARN ("A R N").
- **Chinese subtitles:** keep in English: process (or 进程 once, then English), port, localhost, loopback, request,
  response, header, body, JSON, status code, DNS, Docker, Compose, container, WebSocket, REST, stream, Origin, CORS,
  API key, HTTPS, TLS, load balancer, uvicorn, FastAPI. Reuse `videos/ac215-l16-exam/i18n/zh/glossary.yaml` where it
  agrees. The team's Chinese doc `docs/retrieve-voice-request-path.md` may help the translator with phrasing (not
  facts).
- **The scratch-run outputs** (MEASURED) are short; keep them as files under the episode's `assets/terminal/` when the
  episode is produced (re-run the same commands; they need no AWS). Prefer Conny's in-Docker captures (L1, L1b, L7)
  when they exist; the brief's numbers will not change. L1c changes only the User-Agent's Python minor version
  (`Host` stays `127.0.0.1:18080` there); L1 changes the PID shown in the container panel to 1.
- **Milestone stamps:** S01 (M2 10-04; Trip B "voice container 10-04, web 10-19"; M3 11-11→11-26), S04 (M2 10-20 snapshot, M4 11-23), S05 (M3 11-11 key), S09
  (M2 10-19, M4 11-23), S10 (M3), S11 (all).
- **Tone for authorship:** "you closed this door" for `49d9253` (her name is on the commit); "the team" elsewhere.

## Open questions

1. **Ponder density:** five timed ponders (Conny's AC215 decision) plus nine untimed quick checks, or more timed
   ones (the generic "one per 2 minutes")? The brief assumes 5 + 9.
2. **The café wording:** "spend the team's Bedrock money" is the code comment's own phrase. Is Conny comfortable
   showing that in a public video (it implies the team pays per call)? Alternative: "run lookups on the team's
   account".
3. **Does `just demo` show the foreign-origin 403 the same way inside Docker** (same locked uvicorn/websockets, so
   expected yes)? Capture L7 settles it; until then S09 shows the scratch-run output tagged MEASURED with "outside
   Docker".
4. **Authorship of `49d9253`:** the commit is hers (author line) and co-authored by an agent. Phrase on camera "your
   commit" (recommended) or "your workstream"?
5. **S06's bridge twist (retrieve's 401 becomes the bridge's 502)** is moved to E4 by default (and kept as exercise
   2's bonus). Bring it back only if Conny wants "status codes are per hop" in E1.
6. **The `/api/status` port-80 probe** (INFERRED bug): file a team issue before M5? Out of scope for the video; noted
   for E9.
7. **IPv6 footnote** (`localhost` → `::1` first on a Mac): one sentence in S07, or exercises only? The brief keeps it
   for exercises.
8. **Season plan fixes:** SEASON2 E1 outcomes 3 and 6, the "Start here" line 24 and the M4 table row 2b are corrected
   in the plan itself (errata 1–2, applied 2026-11-30). The E6 and E12 briefs, already written, should be checked for
   "127.0.0.1 ports (Conny)" and "always {error, message}".
9. **Cross-episode duplication (for the E3 and E6 brief owners):** E1 owns the three-conversation contrast and the
   Origin fence; E3's ponder 2 and outcome 1 / ch.2 should become "see E1 S08/S09" callbacks. E1 S04 owns the café
   fence (`0.0.0.0:8080` → `127.0.0.1:8080`); E6's hook should open on the other near-miss only (plain `docker compose
   up` starting six pipeline jobs and a billed ingestion, `3fa3d40`), with the port fix in one sentence and a "see E1"
   chip.
