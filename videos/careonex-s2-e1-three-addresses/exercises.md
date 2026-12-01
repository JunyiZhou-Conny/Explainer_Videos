# Exercises · CareOneX S2 E1 · One program, three addresses

The handout that the video points to: the S06 footer ("full table: exercises.md") and the S11
"Test yourself" card ("answers + commands: exercises.md"). It contains:

1. the answers to the eight **Test yourself** questions from S11;
2. the answers to the quick checks and pause-and-ponder cards shown during the episode;
3. S06's **full status-code table** with source line references;
4. eight **hands-on exercises** with exact commands.

Repo facts refer to the CareOneX `milestone4` branch at `b75a300` (2026-11-28). Tags as in the video:
**READ IN CODE**, **MEASURED** (the 2026-11-30 mock-mode scratch run, see `checks/`), **TEAM NOTES**,
**INFERRED** (not yet confirmed by a live capture; the exercise that settles it is named).

**Cost.** Everything below is free unless it is marked otherwise. Use **mock mode** (`just demo`): it needs no
AWS login and costs nothing. Only exercise 8 calls AWS, and it costs a small amount per lookup.
**Teardown:** `just down`, and press Ctrl-C on any `uv run … serve` you started in exercise 6. Nothing is left
running in AWS.

---

## 1 · Test yourself: answers

The card groups the questions under the **five words** (process, port, request, name, connection) and the
**two guards** (fences, seal).

**1. (process) Which process is behind door 8080, and what starts it? Why can a health check call `/health` every
5 seconds for free?**
The process is `careonex-retrieve serve`, which runs uvicorn with our FastAPI app inside. The container image starts
it: `ENTRYPOINT ["careonex-retrieve"]` plus `CMD ["serve"]` (`src/retrieve/Dockerfile:19-22`). `serve` calls
`uvicorn.run("careonex_retrieve.app:app", host="0.0.0.0", port=args.port)` (`cli.py:24-28`), and the port is 8080
(`ENV PORT=8080`). You start the container with `just demo` (mock) or `just up`.
`/health` is free because start-up makes no AWS call. The Bedrock client is created only on the first lookup
(`app.py:58-62`), and `/health` returns `{"ok": true, "mock": …}` without touching AWS (`app.py:91-99`).

**2. (port) Read `"127.0.0.1:8080:8080"` token by token. What would `"8080:8080"` change, and for whom?**
The shape is `host_ip:host_port:container_port`. `127.0.0.1` means the laptop's loopback wall, so only programs on
this laptop can connect. The first `8080` is the laptop's door. The second `8080` is the container's door, where
uvicorn listens. `docker compose config` shows `host_ip: 127.0.0.1`, `published: "8080"`, `target: 8080` (MEASURED).
With `"8080:8080"` (the Milestone 2 rule), Docker publishes on **all** interfaces, so the door also appears in the
laptop's Wi-Fi wall. The change matters to **other machines on your network**, like the café stranger: they could
call `POST /retrieve`. Locally retrieve has no API key, and outside mock mode every lookup is a Bedrock search the
team pays for. Nothing changes for you on the Mac (`localhost:8080` works either way). Nothing changes for `web`
either, because it reaches retrieve as `retrieve:8080` on the Compose network, not through the laptop's door.
Your commit `49d9253` (2026-11-23) made this exact change.

**3. (request) Write the first line, two headers and the body of the request the voice tool sends to retrieve.**
These are the bytes measured with a socket listener in the scratch run:

```
POST /retrieve HTTP/1.1
Content-Type: application/json
Content-Length: 101
Host: 127.0.0.1:18080          <- in Compose this would be retrieve:8080 (INFERRED)
User-Agent: Python-urllib/3.13 <- 3.12 inside the web container (INFERRED)
Accept-Encoding: identity
Connection: close

{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5, "search_mode": "baseline"}
```

Any two headers count; `Content-Type: application/json` is the one that says the body is JSON. The code that writes
this request is `src/voice/careonex_voice/knowledge/retrieval.py:30-36` and `:98`. In a real call the body also
carries the caller's age, county and program; E4 opens that fuller letter.

**4. (request) You get `422`, `401`, `403`, `502` and an HTML `503`. For each: who answered, and whose mistake is it?**

| Code | Who answered | Whose mistake |
| --- | --- | --- |
| 422 | FastAPI's form check on retrieve (`{"detail":[…]}`), or the bridge's own check on `/api/ask` (`{"error":"invalid_request",…}`) | the caller's: the body breaks the form |
| 401 | retrieve's key guard, `api/auth.py` (only when `CAREONEX_API_KEY` is set) | the caller's: the `x-api-key` header is missing or wrong |
| 403 | the bridge's Origin check (`forbidden_origin`) | the caller's: a page from another website |
| 502 | our code, saying "the service I depend on failed" (`upstream_unavailable` from retrieve when Bedrock failed, `retrieve_unavailable` from the bridge) | ours, or a service behind us |
| 503 as HTML | the AWS load balancer, not our code (ours are always JSON) | nobody's: about 30 s after a deploy there was no healthy copy of retrieve yet; wait and retry |

The first digit tells the story: 2 means it worked, 4 means you sent something wrong, and 5 means we (or someone
behind us) failed.

**5. (name) Why does `http://retrieve:8080` work inside `web` and fail in your Mac's terminal?**
`retrieve` is a **name**, not a place. Compose builds a private network for the project (`<your-folder>_default`)
with its own DNS phone book, which has one page per service. `web` is on that network, so it looks up `retrieve`,
gets a private address, and dials door 8080 directly, without using any laptop door. Your Mac reads a different
phone book that has no page for `retrieve`, so curl fails with `Could not resolve host: retrieve` (INFERRED;
exercise 4 settles it).

**6. (connection) Which of the three connections opens first, which lives longest, and which happens once per
lookup?**
The **WebSocket** from the page to `web` (`/ws/voice`) opens first, when you press Start. It lives for the whole call
and closes when you end the call. Right after it, the voice agent opens the **bidirectional stream** to Nova Sonic,
which also lasts the whole call (it is fake in mock mode). The **REST** request `POST /retrieve` happens once per
lookup and lasts about a second.

**7. (fences) Two fences guard the bridge. Which stranger does each one stop?**
Fence one is the door sign: `web` is published on `127.0.0.1` only (`"127.0.0.1:8765:8765"`). It stops **other
machines on the network**, such as the café stranger. Fence two is the **Origin check** (`ALLOWED_ORIGINS`,
`src/web/server.py:33-34`) on `/ws/voice` and `/api/ask`. It stops **other websites open in your own browser**, such
as a malicious tab whose JavaScript can reach `localhost`.

**8. Which box is the frontend, which the backend, and which the backend's backend?**
The **frontend** is the browser running `index.html` and `app.js`, which `web` serves from `src/web/static/`. The
**backend** is `web`: the bridge (`server.py`) plus the voice-agent library inside it. The **backend's backend** is
`retrieve`. Nova Sonic on Bedrock is an **external** service.

(The seal, S10: HTTPS is HTTP inside TLS. In Milestone 3 the load balancer opened the envelope (INFERRED; E9
settles it). Our Python never does that as a server, but as a client the AWS SDK seals our calls to Bedrock.)

---

## 2 · Quick checks and pause-and-ponder cards in the video

| Scene | Question | Answer |
| --- | --- | --- |
| S02 | If retrieve's process stops, what happens to door 8080? | It goes dark: no process, no door. |
| S03 | Why does the cloud URL have no `:443` in it? | 443 is the default door for HTTPS, so curl and browsers fill it in. |
| S04 (ponder) | uvicorn listens on `0.0.0.0` inside the container. Can the stranger at the café reach it? | No. `0.0.0.0` inside the container means the container's own walls. The laptop's Wi-Fi wall gets a door only if the publish rule says so, and `127.0.0.1:8080:8080` says loopback only. |
| S05 | Which line tells retrieve the body is JSON? | `Content-Type: application/json`. |
| S05 | Locally, why is there no 401? | Compose never sets `CAREONEX_API_KEY`, so the key check is off (`api/auth.py:30-31`). Locally the guard is the door sign. |
| S06 (ponder) | A reply says 503 and its body is an HTML page. Who sent it? | Not retrieve: our 503s are JSON with an error code. It was the load balancer, about 30 s after a deploy, when it had no healthy copy of retrieve yet. |
| S07 (ponder) | retrieve's health check calls `127.0.0.1:8080` from inside retrieve and it works. `localhost:8080` from inside `web` fails. Why? | `localhost` is whoever asks. Inside retrieve that is retrieve, which holds door 8080. Inside `web` it is `web`, which only holds 8765, so the request gets `Connection refused`. From `web` the right address is `retrieve:8080`. |
| S08 | Which box is the frontend, and where does its code come from? | The browser. `web` serves its files from `src/web/static/`. |
| S08 | Does Nova ever send an HTTP request to retrieve? | No. Nova asks for a tool by name inside its stream, and our own process writes the HTTP request. |
| S08 (ponder) | Why not send your voice as a REST request every 32 ms? | Each request waits for its own reply, and the server could never push "you interrupted" or Nova's audio to the page unasked. A WebSocket is one connection that stays open both ways. |
| S09 | A malicious tab can reach `localhost`. Which fence stops it? | Fence two, the Origin check, not the `127.0.0.1` bind. |
| S09 | Why must `/health` stay keyless? | Its callers are machines without a key (Compose's health check every 5 s, and the load balancer in the cloud), and it touches no AWS. |
| S09 (ponder) | curl can forge any Origin. Is the Origin check pointless? | No. It stops other browser tabs, whose Origin the browser writes. Someone running curl is already running a program on your laptop, and fence one already limits who that can be. |
| S10 | Does our Python ever open an HTTPS envelope? | Not as a server: the load balancer did that (INFERRED). As a client calling Bedrock, the AWS SDK seals our requests. |

---

## 3 · S06's full status-code table

The video shows five rows. This is the full table, with line references in CareOneX `milestone4` @ `b75a300`.

| Code | Our name for it | Who answers | Where |
| --- | --- | --- | --- |
| 200 | OK (also when the reranker fell back) | our code | `src/retrieve/careonex_retrieve/app.py:137-158` |
| 401 | `unauthorized` (key missing or wrong) | our code (key guard) | `src/retrieve/careonex_retrieve/api/auth.py:33` |
| 403 | `forbidden_origin` (another website) | the bridge | `src/web/server.py:102-105` |
| 404 / 405 | no such path / wrong method | FastAPI, `{"detail": …}` | MEASURED |
| 422 | the body breaks the form | FastAPI `{"detail":[…]}` (retrieve); `{"error":"invalid_request",…}` (bridge `/api/ask`) | `api/models.py:3`; `src/web/server.py:93-99` |
| 502 | `upstream_unavailable` (Bedrock failed) / `retrieve_unavailable` (the bridge can't reach retrieve) | our code | `app.py:155-157`; `server.py:149-156` |
| 503 | `knowledge_base_unavailable`, `corpus_unavailable`, `model_unavailable` | our code | `app.py:146, 111, 117, 120` |
| 503 (HTML) | the load balancer's own page, about 30 s after a deploy | AWS, not us | `deploy/retrieve/README.md:223-224` (TEAM NOTES) |
| 504 | `model_timeout` (`/rerank`) / `retrieve_timeout` (bridge, 12 s) | our code | `app.py:124-125`; `server.py:147-151` |

Our own errors always have two fields: a stable `error` code that a program can switch on, and a fixed `message` that
a person can read. We never forward AWS's error text, because it can contain ARNs, and an ARN contains the team's
account number (`api/errors.py:3-4`). FastAPI's own answers (404, 405, and retrieve's 422) keep FastAPI's `detail`
shape.

---

## 4 · Hands-on exercises

Run these from the repo root of a clone of `milestone4`. `<LAN_IP>` stands for your Wi-Fi address: never commit it
or paste it anywhere public.

### Exercise 1 · Meet the process and its door (free)

```bash
just demo
docker compose ps                    # read the PORTS column: 127.0.0.1:8080->8080/tcp, 127.0.0.1:8765->8765/tcp
docker compose logs retrieve | head  # "Started server process", "Uvicorn running on http://0.0.0.0:8080"
curl -v localhost:8080/health        # read every > and < line; expect {"ok":true,"mock":true}
curl -s localhost:8080/ | python3 -m json.tool   # the endpoint list
```

Questions: which lines did curl write, and which did uvicorn write? What does `server: uvicorn` tell you?
*Answer:* lines starting with `*` are curl's own notes (connecting, `Trying …`), `>` lines are the request curl
sent, and `<` lines are the reply. Uvicorn wrote the reply: the status line, its headers and the body.
`server: uvicorn` names the web server that holds the door. FastAPI sits behind it.

### Exercise 2 · Break the form on purpose (free)

```bash
curl -si -X POST localhost:8080/retrieve -H 'content-type: application/json' -d '{"query":"x"}'
curl -si -X POST localhost:8080/retrieve -H 'content-type: application/json' -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":50}'
curl -si localhost:8080/retrieve        # GET instead of POST
curl -si localhost:8080/nope
curl -s  -X POST localhost:8080/retrieve -H 'content-type: application/json' -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}' | python3 -m json.tool | head -40
```

Expect 422 (`string_too_short`), 422 (`less_than_equal`), 405, 404, then 200 with five mock passages and
`"knowledge_base_id": "mock"`. Which bodies have `error`/`message`, and which have `detail`? Why?
*Answer:* all four errors here come from FastAPI itself, before our function runs, so they have `detail`. Only
errors that our code raises carry `error` and `message`. Then find each row of the table in section 3 in the source.
Bonus: retrieve's 401 reaches the bridge as what? *Answer:* 502 `retrieve_unavailable`, because status codes are
per hop. E4 tells that story.

### Exercise 3 · The café test (free; do it on your home network, not a public one)

```bash
ipconfig getifaddr en0                       # macOS: your Wi-Fi address (call it <LAN_IP>; never commit it)
curl -m 3 http://<LAN_IP>:8080/health        # expect: Connection refused (no door in the Wi-Fi wall)
curl -m 3 http://127.0.0.1:8080/health       # expect: 200
lsof -nP -iTCP:8080 -sTCP:LISTEN             # who holds the laptop's door 8080 (Docker's process)
```

Then read `git show 49d9253 -- docker-compose.yml` and say, in one sentence, what your commit changed for the
`<LAN_IP>` line. *Answer:* before it, `"8080:8080"` put retrieve's door in every laptop wall, so the `<LAN_IP>` curl
would have got a 200. After it, `"127.0.0.1:8080:8080"` puts the door in the loopback wall only, so the `<LAN_IP>`
curl is refused.

### Exercise 4 · Two phone books (free)

```bash
curl -m 3 http://retrieve:8080/health        # on the Mac: Could not resolve host
docker compose exec web python -c "import socket; print(socket.gethostbyname('retrieve'))"
docker compose exec web python -c "import urllib.request as u; print(u.urlopen('http://retrieve:8080/health').read())"
docker compose exec web python -c "import urllib.request as u; print(u.urlopen('http://localhost:8080/health').read())"
docker network ls | grep _default
```

Expect a private IP, then `b'{"ok":true,"mock":true}'`, then a traceback whose last line is
`urllib.error.URLError: <urlopen error [Errno 111] Connection refused>`, then `<your-folder>_default`.
Explain the third result in one sentence. *Answer:* inside `web`, `localhost` is `web` itself, which listens only on
8765, so nobody is listening on door 8080 and the connection is refused. (This is capture L1b; it turns the INFERRED
tags in S01 and S07 into CAPTURED LIVE.)

### Exercise 5 · The bouncer (free)

```bash
curl -si -X POST localhost:8765/api/ask -H 'content-type: application/json' \
     -H 'origin: https://evil.example' -d '{"query":"Does JACC have an income limit?"}'
curl -si -X POST localhost:8765/api/ask -H 'content-type: application/json' \
     -H 'origin: http://localhost:8765' -d '{"query":"Does JACC have an income limit?"}' | head -c 400
curl -si -m 3 localhost:8765/ws/voice -H 'Connection: Upgrade' -H 'Upgrade: websocket' \
     -H 'Sec-WebSocket-Version: 13' -H 'Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==' \
     -H 'Origin: https://evil.example' | head -3
```

Expect 403 `forbidden_origin`, 200 with passages, then `HTTP/1.1 403 Forbidden`. Change the last `Origin` to
`http://localhost:8765` and you get `101 Switching Protocols` and the first two messages (capture L7).
Why does the forged `Origin` from curl work, and why is that acceptable here? *Answer:* curl is not a browser, so it
can write any header it likes. The Origin check exists to stop other websites in your browser, whose Origin the
browser writes and their JavaScript cannot change. Anyone running curl against `localhost` is already running a
program on your laptop, and fence one (`127.0.0.1`) limits who that can be.

### Exercise 6 · Turn the key on, in mock mode (free; no AWS)

Retrieve checks a key only when `CAREONEX_API_KEY` is set, and Compose never sets it. Run a second retrieve outside
Docker on another door:

```bash
cd src/retrieve
CAREONEX_MOCK=1 CAREONEX_API_KEY=practice-key uv run careonex-retrieve serve --port 8081
# in a second terminal:
curl -si localhost:8081/health
curl -si -X POST localhost:8081/retrieve -H 'content-type: application/json' -d '{"query":"What is the income limit for MLTSS in New Jersey?"}'
curl -si -X POST localhost:8081/retrieve -H 'content-type: application/json' -H 'x-api-key: practice-key' -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":1}' | head -c 300
```

Expect 200 (`/health` is keyless), 401 `unauthorized` (`api/auth.py:33` raises it), 200 (the key matches, compared
with `secrets.compare_digest`). The bare process prints `Uvicorn running on http://0.0.0.0:8081`: outside Docker,
`0.0.0.0` really does open the door in your Wi-Fi wall. Before you stop it, try exercise 3's `<LAN_IP>` curl against
8081 (home network only) and see the difference a publish rule makes. Then stop it with Ctrl-C.
Then the same idea for `web`: `server.py:339-343` listens on `127.0.0.1` when run bare and on `0.0.0.0` in its
container, because `src/web/Dockerfile:13-14` sets `CAREONEX_WEB_HOST=0.0.0.0`. Why must the container version be
`0.0.0.0`? *Answer:* Docker's porter delivers traffic to the container's network card, not to its loopback, so a
loopback-only door inside the container would be out of its reach. Compose's `127.0.0.1:8765:8765` rule still keeps
the laptop's side loopback-only.
Last, run `curl -v localhost:8080/health` and read the first `Trying` lines: does your Mac try IPv6 `::1` before
`127.0.0.1`? (`localhost` is a name; on Linux the scratch run tried `::1` first and then `127.0.0.1`.)

### Exercise 7 · Watch the three conversations in the browser (free)

With `just demo` running, open `http://localhost:8765`, then DevTools → Network.
(a) Type a question in "Ask in writing" and click the `/api/ask` row: Headers (`Request Method: POST`,
`Status Code: 200`, request header `Origin: http://localhost:8765`), Payload (`{"query":…,"top_k":5}`), Response.
(b) Start a voice call and click the `ws` row `/ws/voice`: status 101, and the Messages tab with `status`, `ready`,
then binary frames and the `tool` notes.
Which of the three conversations from S08 can you *not* see in DevTools, and why? *Answer:* the Nova stream. The
voice agent opens it from the `web` container, not from your browser, and in mock mode it does not exist at all.

### Exercise 8 · The same request against real Bedrock (optional; costs a small amount per lookup)

This is one Knowledge Base Retrieve call plus one embedding call per lookup. The price is INFERRED: no team document
prices it. To settle it, check the AWS pricing pages for Bedrock Knowledge Bases, S3 Vectors and Titan embeddings, or
look at Cost Explorer for the team's November bill. It needs an AWS login first:
`aws sso login --profile <your-profile>`.

```bash
just up
curl -s -X POST localhost:8080/retrieve -H 'content-type: application/json' \
     -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}' | jq 'del(.knowledge_base_id) | {top_k, latency_ms, n: (.passages|length)}'
just down
```

Always delete `knowledge_base_id` before you save or share the output. This is the season's capture A8; E4 is
its home.

---

**Teardown:** `just down`; Ctrl-C any `uv run … serve` from exercise 6. Nothing remains in AWS.
**Never run for this episode:** anything under `docker-compose.cloud.yml` (`just ui-cloud`, `just smoke-cloud`). That
service was deleted on 2026-11-26.
