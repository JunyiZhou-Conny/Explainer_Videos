# SOURCES · CareOneX S2 E1 · One program, three addresses

What every on-screen fact rests on. Copied from the fact-checked plan (`BRIEF.md` § SOURCES), which
cites the CareOneX `milestone4` branch at `b75a300` (2026-11-28). "Scratch run" means the offline
mock-mode measurement of 2026-11-30 (`checks/wire_capture.py`, `checks/retrieve_status_codes.py`):
no AWS, no Docker.

Tags: **READ IN CODE** (file:line in the CareOneX repo), **MEASURED** (scratch run output),
**TEAM NOTES** (team docs), **INFERRED** (shown on screen with a PURPLE INFERRED tag and the live
capture that would settle it).

Privacy: the cloud hostname is shown only as `<SERVICE_URL>` / `<name>.ecs.us-east-1.on.aws`, the
account id as `<TEAM_ACCOUNT_ID>`, keys as `<API_KEY>`; the knowledge base id appears only as the
mock's literal `"mock"`.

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

## Errata stated in the episode

- S04: only retrieve's `127.0.0.1` bind was Conny's change (`49d9253`); `web` had it since `804cb13`.
  Season 1 E0's `"8080:8080"` is shown as a then-vs-now strip.
- S06: our own errors use `{"error","message"}`; FastAPI's 404/405/422 (and the parent-context 400)
  keep `{"detail": …}`.
- S09: a foreign `Origin` on the WebSocket gets an HTTP `403` at the handshake, not a close 1008.
