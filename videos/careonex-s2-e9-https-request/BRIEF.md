# Brief · CareOneX S2 E9 — To the cloud II: one URL said 200, then 401, then "reranked in 367 ms". Who said no?

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E9"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates), `docs/STYLE_GUIDE.md`.
Facts: the season digests `cloud-deploy-network` §7–9, §12–13 and its "Surprises", `aws-account` §2 rows 16–19 and
25, §3, `app-retrieve-pipeline` §3.1–3.2 and §4.4, and the CareOneX repository at **`milestone4` @ `b75a300`**
(2026-11-28, "Merge pull request #26"). Every on-screen fact is in **SOURCES** below with its tag.

**This episode is about a deleted service.** The ECS Express service ran from 2026-11-11 23:04 UTC to 2026-11-26.
Nothing in it can be re-run for the camera, and **nobody creates a service to film it** (≈ $6 a day). So every cloud
frame is an `illustration` built from the team's written timelines (TEAM NOTES), the code (READ IN CODE), offline
re-enactments of the parts that run on a laptop (MEASURED), and, where Conny chooses, one read-only look at what
survived (CAPTURED LIVE). Where the network's inner workings are not written anywhere in the repo, the episode says
INFERRED in PURPLE, gives the reason, and names the command that settles it at the Milestone 5 recreate.

**Where the season plan, the team docs and the code disagree, the code (and a measurement) wins; say the difference
on screen, kindly.** Measurements added for this brief on 2026-11-30 (tag MEASURED), all offline, no AWS, nothing
written into the repository: retrieve at `b75a300` in mock mode with a **practice key** (FastAPI TestClient, script
`checks/key_gate.py`, and a real uvicorn on `127.0.0.1:8081` probed with `curl`); `docker compose config` of the
cloud override with a placeholder URL; the runbook's step-4 `sed` in an empty shell; `pytest` on the five auth unit
tests; arithmetic on the team's own numbers.

| topic | season plan / digests / team docs | what the code or a measurement says (use this) |
| --- | --- | --- |
| "Reranked in 367 ms" | SEASON2 hook: "`/retrieve` with the key → reranked in 367 ms" | True, and it is the **reranker's** time (`rerank_latency_ms`), not the whole trip. The runbook's test loop prints exactly `rerank_status` and `rerank_latency_ms` (`deploy/retrieve/README.md:232`). The server's own log saw **the same two lookups**: CloudWatch Logs Insights' 03:45 UTC bin on 11-12 holds 2 lookups reranked in **367** and **388** ms (`docs/milestone3/monitoring.md:237`; with n = 2 its "p50/p95" columns are simply those two numbers). That is corroboration of the same calls seen from inside, not a second measurement. The whole request at 4 vCPU was ≈ 1,060 ms (`README.md:244`). Say "reranked in 367 ms", never "answered in 367 ms" |
| Who said no | — | **Our code**, not AWS. The load balancer does no authentication; the 401 body is ours: `{"error":"unauthorized","message":"Missing or wrong x-api-key header."}` (`api/auth.py:33`, `api/errors.py:24-26`). MEASURED with a practice key |
| Order of the gates | `app.py:139` comment: "FastAPI has already validated req (422) and checked the API key" | **The key is checked before the body.** No key + a bad body → **401**, not 422; the right key + a bad body → 422. MEASURED (`checks/key_gate.py`, FastAPI 0.142.2 from the lock). So without the key a stranger gets **no validation feedback on their body**. The schema itself is public: `GET /docs` and `GET /openapi.json` answer without a key (next row) and publish every field, `min_length` and the `top_k` bounds (MEASURED, `checks/key_gate.py`) |
| Which endpoints are keyless | `api/auth.py:3`: "Every endpoint except GET /health requires the `x-api-key` header"; runbook `:12`: "every endpoint but `/health` and `/`" | **Four** answer without a key: `GET /health`, `GET /`, `GET /docs`, `GET /openapi.json`. `POST /retrieve`, `POST /rerank`, `GET /corpus` → 401. MEASURED. None of the four touches AWS (`app.py:78-99`). Errata card for the docstring (season E1 already made this measurement) |
| "One environment variable" switches laptop ↔ cloud | SEASON2 outcome 8; E8 hook | **One address variable changes and one key variable appears.** Local `web`: `CAREONEX_RETRIEVE_URL: http://retrieve:8080` only. With the override: `CAREONEX_RETRIEVE_URL: https://…` **plus** `CAREONEX_RETRIEVE_API_KEY`. MEASURED (`docker compose config`, URL set to a placeholder). The voice *code* does not change at all. Say "one address, plus the key" |
| The key's names | SEASON2: "two names, one key" | **Three** names for one value: `CAREONEX_API_KEY` (the server compares it), `CAREONEX_RETRIEVE_API_KEY` (the voice client sends it), and the live test's `CAREONEX_API_KEY` again, used *as a client* (`src/retrieve/tests/api/test_live_api.py:15-16`; `docs/testing.md:154-155`). The episode says "two names, one key" and puts the third in a footnote card |
| Which hat reads the secret | `deploy/retrieve/README.md:37, 405`: the execution role | **Both hats are allowed to; only one does.** The execution role injects it at start-up (`InjectCourseSecrets`, `roles/AC215-EcsTaskExecutionRole.policy.json:36-43`). The task role *also* holds `secretsmanager:GetSecretValue` on `ac215/*` (`AppSecrets`, `roles/AC215-EcsTaskRole.policy.json:63-68`), but our Python never calls Secrets Manager (MEASURED: `grep -rn secretsmanager src/retrieve` finds nothing). Answer the ponder with "the execution role does it", and show the spare key on the task hat as a footnote |
| TLS ends at the load balancer | `cloud-deploy-network` §12: INFERRED | Still INFERRED, with three supports: no certificate is ever handed to uvicorn (`cli.py:27`; MEASURED: no `ssl_certfile`/`certfile` in `src/`); the container port is 8080 (`express-service.json:9`); the team's own diagram labels only the first hop `--HTTPS-->` (`docs/milestone3/team-tasks/2-deployment-ecs-express.md:32`). Settle at the M5 recreate (live capture M5-a, M5-b) |
| "Express-managed certificate" | SEASON2 ch.3 | INFERRED. Reason: no certificate step in our runbook and no certificate field in `express-service.json`. (Our permission set and role policies having no `acm:` action is *not* evidence either way: a certificate permission would live in the infrastructure role's AWS-managed policy, `AC215-EcsInfrastructureRoleForExpress.managed-policies.txt:1`, whose contents are not in the repo and we have not read.) Settle with `curl -sv`'s issuer line at M5 (M5-a) |
| Health-check traffic | runbook: "the load balancer's check" | Every request uvicorn answers becomes one access-log line, e.g. `INFO: 127.0.0.1:41718 - "GET /health HTTP/1.1" 200 OK` (MEASURED locally, same uvicorn 0.54.0). CloudWatch scanned **14,566 log records** in the 24 h before 17:15 UTC that held only **8 lookups** (`monitoring.md:231-232`). But the service only existed from 23:04 UTC on 11-11 (first task 23:08:23, `README.md:218-219`), so the records cover ≈ **18 hours**: 14,566 / 1,087 min ≈ **13 lines a minute** (MEASURED arithmetic; several deploys in that window also ran two tasks side by side). INFERRED: nearly all of them are the receptionist's knocks on `/health`; and since each load-balancer node (one per building, S02/S07) knocks on its own, rate × interval hints at the node count. Settle with M5-b's `HealthCheckIntervalSeconds` and M5-c's address count; the count today is capture A10-b (= E10's A15) |
| The `/api/status` probe | `cloud-deploy-network` "Surprises" 4: INFERRED bug | The arithmetic is MEASURED: `urlparse("https://name.ecs.us-east-1.on.aws").port` is `None`, so `parsed.port or 80` probes **TCP 80** (`src/web/server.py:61`). Whether the load balancer had a port-80 door is unknown → whether the page said "Knowledge search offline" in `just ui-cloud` is INFERRED. Born `9b258df` (2026-10-20 00:53 UTC), long before any HTTPS URL existed: a local-only assumption that met the cloud |
| The runbook in a fresh shell | `cloud-deploy-network` "Surprises" 1 | MEASURED: step 4's `sed` with `SECRET_ARN` unset writes `"valueFrom": ""` (line 23 of the filled request). Born in `0d0ce6f` (2026-11-12 03:45:22 UTC), which added the `${SECRET_ARN}` substitution to step 4 while the `describe-secret` line went into step 8 only. **It is a latent bug, never exercised**: the only create ran at 23:04:41 on 11-11 (`README.md:218`), 4.5 hours before the edit; every later deploy, including the key deploy at 03:46:32, was an *update* through step 8 (`:297, 332, 351, 368`), and step 8 defines `SECRET_ARN` itself with `describe-secret` (`:277`). Nobody has run step 4 since the edit; the first person to recreate at M5 in a fresh shell hits it (READ IN CODE + git). **New in this brief:** step 6's test loop sends **no key** (`README.md:229-233`): after the key exists, every call is a 401 and the one-liner's `r["rerank_status"]` raises `KeyError`. Both go on the M5 list |
| Latency "everything else" | — | MEASURED arithmetic on TEAM NOTES: 4 vCPU 1,060 − (354 + 559) = **147 ms**; 2 vCPU 1,500 − (378 + 976) = **146 ms**. The non-model part of the trip stayed the same while the CPU size changed; only the reranker moved. The *split* of those ~147 ms (DNS, TCP, TLS, load balancer, JSON) is INFERRED |
| Public IPv4 count | runbook `:67`: "one per load balancer zone, one for the task", ≈ $0.015–0.035/h | MEASURED arithmetic: $0.015 / $0.005 = 3 addresses, $0.035 / $0.005 = 7, i.e. **2 to 6 load-balancer zones plus the task**. That the task had a public address is INFERRED from the same line and the public subnets; settle at M5 (M5-d) |
| `docs/retrieve-voice-request-path.md` | Chinese study notes on the request path | Covers only the **local** path; never ECS (`cloud-deploy-network` "Surprises" 8). Its two-connections picture still holds locally. E9 is the missing cloud chapter |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply (season 1 E2, E6; AC215 L5). She knows what `/retrieve` *returns*; this episode is about the road a
  request travels to get there, and the people who check it on the way.
- From this season: E1's five network words (process, port, request, name, connection), the HTTP envelope and the
  status-code vocabulary, DNS inside Compose, and the "sealed envelope" teaser; E5's hats (trust policy vs permission
  policy, PassRole, the confused-deputy guard); E8's `express-service.json`, the 5-minute birth, Fargate sizes and
  the bill. E9 is where those three threads tie together.
- She produced the AC215 lecture videos, so she has *seen* the generic ideas: private subnets and NAT (L16), "who may
  call vs who it runs as" (L14), alive vs ready (L18), the journey of one click through an Ingress (L22), secrets and
  the runner (L23). What she lacks is the map onto **our** one request.

What she finds murky (her words): "the infrastructure, the aws cloud stuff built … is still murky", and in particular
networking, HTTPS requests and how the pieces talk. She has **never run the AWS transition herself**, yet M3
objective 2 (deployment) is recorded under her name (`docs/milestone3/team-tasks/README.md:20`), the runbook
commits are authored "Claude" (INFERRED: her agent sessions), and the plan that asked for `secrets.compare_digest` and
a keyless `/health` is her own commit (`87fd0ac`, 2026-11-11, `5-api-docs-tests.md:107-111`). Framing: **"you
specified this and shipped it; here is what each hop actually did."** Never imply she typed commands she can't
recall; the episode says INFERRED and lets her settle it.

**The belief to break, gently:** "HTTPS means our program is encrypted and safe all the way through, and AWS checks
who is allowed in." The padlock ends at the load balancer (INFERRED), the load balancer lets *everyone* in, and the
only "no" in the whole trip is **a seven-line function of our own Python** (`require_api_key`, `api/auth.py:27-33`).

**The second belief to break:** "the cloud is one box". One request crosses about ten distinct pieces, each with a
name and a job — and three different identities (hats) are involved before our code answers its first lookup.

**After the video, Conny can:**
1. **Trace one request** hop by hop, naming each: DNS name → load-balancer addresses → TCP to port 443 → TLS handshake
   → the load balancer opens the envelope (INFERRED) → listener → target group → task address : 8080 in plain HTTP →
   uvicorn → FastAPI's key dependency → the `/retrieve` handler → boto3 wearing the task role → Bedrock → the
   reranker → 200 JSON, and back the same way.
2. **Tell two 503s apart**: the load balancer's HTML page "503 Service Temporarily Unavailable" (the ~30 s after
   "steady state" while, in the team's words, "its routing for the new host settled") vs our JSON `{"error": "knowledge_base_unavailable", …}`.
3. **Explain the neighbourhood**: the region, its Availability Zones (buildings) and the default VPC's six public
   subnets (one street per building), the internet gateway, the task's own network card (ENI), the two security groups
   (door lists: one checked at the connect to 443, one at 8080), public IPv4 addresses at $0.005 an hour each, and why a plain-HTTP hop inside the VPC is acceptable
   for us (INFERRED); contrast with L16's private subnets and a NAT gateway.
4. **Put the three hats on a timeline**: the infrastructure role (worn by `ecs.amazonaws.com`) builds the load
   balancer; the execution role (worn by `ecs-tasks.amazonaws.com`) pulls the image, fetches the secret and ships the
   logs *before our code runs*; the task role (also `ecs-tasks.amazonaws.com`) is what our Python calls STS, S3 and
   Bedrock as.
5. **Follow the key**: `openssl rand -hex 24` → Secrets Manager `ac215/retrieve-api-key` → its ARN in `secrets` →
   the execution role at task start → environment variable `CAREONEX_API_KEY` → `secrets.compare_digest` on every
   request; and the client's different name, `CAREONEX_RETRIEVE_API_KEY` → header `x-api-key`; and the live test's `CAREONEX_API_KEY` again, used as a client ("three names, one key").
6. **Explain why `/health` must stay keyless and cheap**: the load balancer's nodes knock without a key, together
   about 13 times a minute, and a knock must never trigger a Bedrock bill.
7. **Do the latency budget** at 4 vCPU: Bedrock ≈ 354 ms + rerank ≈ 559 ms + "everything else" ≈ 147 ms ≈ 1,060 ms,
   against a 12-second client timeout and a 1,000 ms rerank deadline; and say why 2 vCPU was too slow.
8. **Explain the laptop end**: `docker-compose.cloud.yml` changes one address and adds one key; `just ui-cloud` and
   `just smoke-cloud` used it, and since 2026-11-26 they fail to connect.
9. **List what M5 must fix before recreating the service**: `SECRET_ARN` used in step 4 before it is defined; step 6's
   keyless test loop; the deleted hostname as a default in `docker-compose.cloud.yml` (and in `API.md`, the deploy
   README, the main README); the possible port-80 probe in `/api/status` (INFERRED).

---

## The hook (S01)

Right after the API-key deploy reached steady state on **2026-11-12 at 03:56:17 UTC**, three calls went to **the same
URL** (TEAM NOTES `deploy/retrieve/README.md:366-374`; the URL is always drawn as `<SERVICE_URL>`):

```text
GET  https://<SERVICE_URL>/health                       → 200  {"ok": true, … "loaded": true}
POST https://<SERVICE_URL>/retrieve      (no key)        → 401
POST https://<SERVICE_URL>/retrieve      x-api-key: ••••  → 200  rerank_status "used", reranked in 367 ms
```

Card: *"Same address. Minutes after the deploy. Three answers. Who said no — and how did a computer we never logged
into learn the password?"* (The team notes say only "Afterwards", no times; never say "same minute".) And why
*after* 03:56:17? From 03:47:01 to 03:55:26 the clipboard held two workers, one of them keyless (S05). Two questions held open all episode: the first is answered in Part 1's last frame ("not anyone in AWS"),
the second in S09.

---

## Prerequisites and links

| Before E9 | Why |
| --- | --- |
| **S2 E1** (three addresses) | the HTTP envelope (S05), status codes and the HTML-503 ponder (S06), DNS in Compose (S07), the sealed-envelope teaser (S10): E9 *finishes* S10 |
| **S2 E5** (one badge) | hats, trust vs permission policy, PassRole, the confused-deputy condition: E9 only *uses* them |
| **S2 E8** (to the cloud I) | the image on the shelf, `express-service.json`, Fargate, the 5-minute birth, the canary: E9 walks *into* the building E8 built |
| Optional: S2 **E4** | the tool call that sends this request in the first place (`lookup_program_info`) |

**Course versions (GREY tags; generic theory linked, not re-taught):**

| Idea | AC215 video, chapter | Used in |
| --- | --- | --- |
| From localhost to a front door; private subnets, route tables and NAT; the browser lives outside the VPC | L16 `ac215-l16-exam`, 01:08, 03:45, 06:56 | S07 |
| "Who may call it, and who it runs as" | L14 `ac215-l14-serverless-deployment`, 15:13 | S08, S10 |
| Deploy the same image; what serverless costs | L14, 12:44, 28:53 | S01, S07 |
| Alive, then ready (`/healthz` vs `/readyz`) | L18 `ac215-l18-apis-frontend`, 11:16 | S06 |
| CORS and the preflight (the browser's rule) vs a key (the server's rule) | L18, 27:55 | S10 (one sentence) |
| An identity for code; IAM "may this identity do this, here?" | L10 `ac215-l10-cloud-connect`, 03:05, 13:19 | S08 |
| nginx: one public door | L20 `ac215-l20-deployment-pulumi`, 09:44 | S05 (the receptionist, self-hosted) |
| The journey of one click (Ingress → Service → Pod) | L22 `ac215-l22-kubernetes-cloud`, 21:57 | S11 (the same journey in Kubernetes words) |
| Secrets and the runner | L23 `ac215-l23-final-cicd`, 21:53 | S09 (secrets reach a machine without being written down) |

**Prepares:** E10 (the log lines and EMF this task printed; what the secret and log group still cost), E11 (the
integration test that wires both key names together), E12 (TF question 5, "why can't strangers use it?", and 7,
"where is your cloud deployment?").

---

## Length and parts

~27–28 minutes final. Narration **~3,650 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm) ≈ 21.0 narration minutes;
× 1.3 for terminals, diagrams and ponder timers ≈ 27–28 minutes. Word budgets per scene are targets (±15 %).

- **Part 1 = S01–S07, "Getting there"** (~1,810 words, ~13.5 min): the hook, the phone book, the sealed envelope and
  where it breaks, the receptionist and its knock on `/health`, the neighbourhood.
- **Part 2 = S08–S14, "Who is allowed, and as whom"** (~1,840 words, ~14.5 min): three hats, the key's journey, the
  key reader, the whole trip timed, the laptop end and the M5 to-do list, recap.

**The seam** is the episode's own: Part 1 is about **where** the request goes (addresses, doors, streets); Part 2 is
about **who** (identities and keys). Part 1 ends on a clean frame: the whole route drawn from the laptop to door 8080,
every hop WHITE, and the hook's 401 still RED on the last door: *"Everything so far let the request through. The
receptionist let it through. The door list let it through. The 'no' came from inside the box — and so did a key
nobody typed."* Part 2 opens on V-I `ThreeHats`.

---

## Colours (season table, applied)

| meaning here | colour / shape |
| --- | --- |
| the AWS account (dashed building), the default VPC drawn inside it as a walled town, subnets as six streets | ORANGE dashed outline; the VPC a thinner ORANGE dashed outline; streets pale ORANGE strips labelled `us-east-1a` … `f` (labels INFERRED as AZ letters; only "six public subnets" is TEAM NOTES) |
| AWS managed pieces: Route-53-style public DNS ("the phone book"), the ALB, Secrets Manager, ECR, Bedrock, STS, S3, CloudWatch Logs | ORANGE boxes with an "AWS" tag |
| our container in AWS (the one task) | BLUE box inside a dashed ORANGE microVM outline, "FARGATE TASK", RED stamp "deleted 11-26" whenever shown at rest |
| the reranker inside retrieve | lighter BLUE "LIBRARY" box nested in the task |
| the laptop, its terminal, the `web` container on it | GREY laptop frame; `web` BLUE inside it |
| network hops, ports (numbered doors), URLs and hostnames | PINK; ports as numbered doors on box edges: **443** on the load balancer, **8080** on the task, **80** dotted (unknown) |
| the request in flight | YELLOW token on a PINK arrow, carrying the envelope; responses return with a status badge (200 WHITE, 401/503 RED) |
| TLS | WHITE padlock seal on the envelope; it **breaks** (two halves fall away) at the load balancer |
| the three hats, the secret (padlock), a person's badge (8-hour clock) | WHITE |
| the API key value | never drawn as characters: a WHITE key glyph with dots `••••` |
| money: public IPv4 coins, the ALB base fee, the taxi meter | GOLD coins and the V-J meter |
| the 401, the HTML 503, stale doc lines, the empty `valueFrom` | RED |
| INFERRED | PURPLE filled tag |
| the $2,982 question | YELLOW token / query strip |

Never TEAL (Marco's lane colour). The load balancer, DNS and the VPC are **schematic illustrations**, never console
screenshots. Code panels use the kit's `code_panel()`; secret names (`ac215/retrieve-api-key`) are shown, values never.

---

## Running example

- **The request**: the season's YELLOW question as the voice tool sends it (`retrieval.py:31-34, 77, 86`):

  ```text
  POST /retrieve HTTP/1.1
  Host: <SERVICE_URL>
  Content-Type: application/json
  X-Api-Key: ••••
  Connection: close

  {"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5, "search_mode": "baseline"}
  ```

  (Header spelling as E1 measured it on the wire; `Connection: close` matters in S11: every lookup builds a new
  connection and a new TLS handshake.)
- **The moment**: 2026-11-12, 03:46–03:56 UTC, the API-key deploy (`README.md:366-374`), with the earlier birth on
  2026-11-11 23:04–23:09 UTC (`:214-224`) as the backstory for the load balancer.
- **The answer**: 200 JSON, `rerank_status: "used"`, the curated MLTSS summary first, then the income-trust passage
  "$2,982 per month in 2026" (`src/retrieve/API.md`, POST /retrieve example, `knowledge_base_id` drawn as `<KB_ID>`).
- **The key**: a WHITE key glyph, never characters. In every re-enactment on screen the value is the practice string
  `practice-not-real` (MEASURED runs) — never anything that looks like a real key.
- **Placeholders**: `<SERVICE_URL>`, `<TEAM_ACCOUNT_ID>`, `<KB_ID>`, `<API_KEY_SECRET_ARN>` (the repo's own
  placeholder, `express-service.json:23`), private addresses drawn `172.31.x.x` (INFERRED default-VPC range; never a
  real address).

---

## Visual set pieces (the 3Blue1Brown part)

Class names for `scenes/common.py`; shared ones go to `careonex_kit.py` in the season toolkit PR.

- **V-A · `RequestTrace`, cloud form (S01, S04, S11; season set piece from E1).** Seven vertical swim lanes, left to
  right: **laptop `web`** (GREY frame, BLUE box) · **DNS** (ORANGE book) · **load balancer** (ORANGE desk, door 443)
  · **task / uvicorn** (BLUE in dashed ORANGE, door 8080) · **FastAPI key dependency** (the key reader: a small WHITE
  gate inside the task lane) · **Bedrock** (ORANGE) · **reranker** (light-BLUE LIBRARY inside the task lane, drawn as a sub-lane).
  Time flows downward. Arrows are PINK; the YELLOW token rides them. Two small door-list ticks sit on the route:
  **door list A** on the load-balancer lane where the connect to 443 arrives (before any TLS), **door list B** on the
  task lane just before 8080 (after the receptionist). In S01 only three short traces (200, 401, 200)
  are drawn, ending at different lanes (the 401 trace stops at the WHITE gate, the `/health` trace never reaches the
  gate). In S11 the full trace is drawn with a ms ruler on the left edge and the budget blocks of `LatencyBudget`.
- **`PhoneBook` (S02).** A PINK name label `<SERVICE_URL>` on the left. The laptop's resolver (GREY card "ask the
  resolver") passes the question along three ORANGE desks, right to left in the name: `.aws` → `on.aws` →
  `ecs.us-east-1.on.aws` ("who knows this name?" — each desk points to the next). The last desk returns **several
  IP addresses** (2–6 cards, drawn `3.x.x.x`/`52.x.x.x`-style blanks with no digits), each with a small TTL clock that
  starts ticking. Mechanism beat: one card is chosen; a second lookup an hour later returns a *shuffled* list
  (INFERRED: standard ALB DNS behaviour). Cache beat: the resolver keeps the answer until the TTL clock runs out, so
  most lookups visit no desk at all ("answered from memory"). Side inset: E1's Compose phone book (`retrieve → 172.x`) shrinks to a
  thumbnail, "same idea, different book".
- **`SealedEnvelope` (S03–S04).** Four beats between the laptop (left) and the load balancer's door 443 (right):
  (1) **hello**: a postcard flies right with the name written on the *outside* (SNI, "which site do you want?") and a
  list of cipher options; (2) **certificate**: a WHITE card comes back, "issued to: `*.ecs.us-east-1.on.aws`
  (INFERRED)", stamped by an issuer seal; the laptop holds it against a small shelf of trusted stamps (the CA store)
  — match → green tick; (3) **shared secret**: two paint pots mix into the same colour on both sides without the
  colour ever travelling (the key-exchange metaphor; never named beyond "key exchange"); (4) **seal**: the HTTP
  letter goes into an envelope with a WHITE padlock. Then S04: the sealed envelope crosses the internet (PINK cloud of
  strangers' routers that can see only the outside); at the load balancer the padlock **breaks into two halves**, the
  letter is read, and a plain letter continues through a short tunnel labelled "inside the VPC" to door 8080. PURPLE
  INFERRED tag on the break point.
- **`Receptionist` (S05–S06).** An ORANGE desk "Application Load Balancer" with one big door **443** (and a dotted
  door **80** with a "?" — unknown, S13). Behind the desk, a **listener** card ("port 443, HTTPS") with one rule card
  ("if Host is `<SERVICE_URL>` → target group", INFERRED from "routing for the new host", `README.md:223`), pointing
  to a **target group** clipboard: one row "task `172.31.x.x:8080`" with a state light (`initial` grey → `healthy`
  green → `draining` amber). A small robot arm on the desk **knocks** on the task's `/health` door on a metronome;
  each knock drops a GREY line into a log tray ("`"GET /health HTTP/1.1" 200 OK`"). Timeline strip under the desk:
  23:04:41 desk built · 23:08:23 task started · 23:09:02 task added to the clipboard · 23:09:43 "steady state" ·
  then a RED 30-second band "HTML 503: routing for our host name still settling" (TEAM NOTES wording) before the
  first JSON answer. During the band the clipboard row stays **GREEN** (ECS reports steady state only after the target
  is healthy); a PURPLE tag on the rule card, not on the row: "probably the listener rule or DNS propagating
  (INFERRED)". **Two-row canary** (the 11-12 key deploy): from 03:47:01 the clipboard holds two rows, "old task — no
  key check" and "new task — key check"; the receptionist sends 5 % of visitors to the new row for 3 minutes (E8's
  canary); at 03:55:26 the old row turns **amber** (draining) and is removed.
- **`Neighbourhood` (S07).** A top-down map inside the dashed account: the VPC as a walled town; six street strips
  (public subnets); one **internet gateway** at the town wall (the only road out); the load balancer's nodes standing
  in 2+ streets (dots); the one task in one street. Each street sits in its own **building** (Availability Zone,
  separate power) of the region `us-east-1`. Fargate plugs a **network card** (ENI) into the task's street; the card
  carries the private address the clipboard lists (`172.31.x.x`), the public address (a coin) and the door list. Inset:
  E1's Docker porter forwarding `127.0.0.1:8080` on the laptop vs "here the task has its own card". Each public address gets a GOLD coin that drips `$0.005/h`; a
  coin counter totals 3–7 coins. Two **security groups** as door lists clipped to doors: on the load balancer "443 ←
  anyone" (INFERRED); on the task "8080 ← only from the load balancer's group" (INFERRED). A stranger's arrow aimed
  straight at the task's public address bounces off the task's door list (S07 ponder). Toggle (L16): the task slides
  into a new **private** street with no public coin; its road out goes through a **NAT gateway** booth (with its own
  GOLD hourly coin, INFERRED price) — "safer, and another meter".
- **V-I · `ThreeHats` (S08; reused E10).** A horizontal timeline with two rows of time (11-11 23:04 and 11-12 03:46 →
  03:56) and three hats on pegs above it. Each hat has a **trust padlock** on its brim naming who may wear it:
  `ecs.amazonaws.com` (infrastructure), `ecs-tasks.amazonaws.com` (execution and task), and a small condition tag
  "only from account `<TEAM_ACCOUNT_ID>`, only from ECS in `us-east-1`" (callback E5). Beat 1 (23:04:41): the
  infrastructure hat drops on an ORANGE "ECS" robot, which builds the desk, the clipboard, the door lists, the
  scaling dial (1/1), the alarm, the log book. Beat 2 (03:47:01): the execution hat drops on the "ECS agent" robot,
  which (a) shows an ECR login slip and pulls GREEN layer slabs from the shelf `ac215-retrieve`, (b) walks to the
  Secrets Manager locker and returns with a sealed WHITE key glyph which it hangs on the container's wall as
  `CAREONEX_API_KEY`, (c) opens a log stream and plugs the container's stdout pipe into it. Only then does the BLUE
  container light up. Beat 3 (after start-up): the task hat settles on the container; three PINK calls leave it with
  the hat visible on each envelope: STS ("whose account?"), S3 (`config/knowledge-base.json`), Bedrock `Retrieve`.
  Footnote card: the task hat's crown also lists `secretsmanager:GetSecretValue` (a spare key never used) and the
  Nova Sonic stream (INFERRED: room left for the voice agent to move to AWS one day).
- **`SecretJourney` (S09).** Two lanes that meet at the key reader. **Server lane** (top): `openssl rand -hex 24` → 48
  characters fall into a padlocked locker labelled `ac215/retrieve-api-key` (02:02 UTC) → the locker hands out only a
  **claim ticket** (the ARN, drawn `arn:aws:secretsmanager:us-east-1:<TEAM_ACCOUNT_ID>:secret:ac215/retrieve-api-key-<6 random>`)
  → the ticket is glued into `express-service.json`'s `secrets` block → the task definition holds the ticket, not the
  key (a magnifier over it shows no value) → the execution hat (V-I) redeems it at 03:47:01 → the key hangs on the
  container wall as an environment variable. At the locker, the identities allowed to open `ac215/*` lockers stand in
  a row: the two ECS hats, SageMaker's hat, and a WHITE **badge** glyph ("every teammate's SSO badge, E5"). **Client
  lane** (bottom): it starts from the *quoted comment* in `docker-compose.cloud.yml:4-5`, shown as text in a
  `code_panel()` — no terminal, no prompt, nothing runs — labelled "whoever ran `just ui-cloud` (INFERRED: Conny or
  her agent session)"; the value box stays closed → Compose copies it into `web` → `_post_json` writes it on the
  envelope as `x-api-key` → sealed (TLS) → opened at the load balancer → plain inside the VPC → the key reader. Two name tags hang at the meeting point:
  `CAREONEX_API_KEY` (compared) and `CAREONEX_RETRIEVE_API_KEY` (sent).
- **`KeyReader` (S10; E1 named it, see E1 chip).** The task's inside: behind its one door 8080, counters in a row with signs (routes; "door" stays reserved for ports). `/health`,
  `/`, `/docs` have **no key reader**; `/retrieve`, `/rerank`, `/corpus` share one WHITE key-reader figure
  (`Depends(require_api_key)`). (E1's *bouncer* is a different guard: the `Origin` check on `web`.) The key reader
  compares two key glyphs. Mechanism beat for `compare_digest`: a naive comparer reads character by character
  and stops at the first mismatch; a stopwatch above it shows a *longer* time when more leading characters were right
  (RED "leaks how close you are"); `compare_digest` reads every character regardless — the stopwatch shows the same
  time each try. Order beat: an envelope with no key *and* a malformed body is stopped by the key reader (401) before the
  form-checker behind it (422) ever looks.
- **`LatencyBudget` (S11).** A horizontal bar 0 → 12,000 ms (the client timeout) on which the request occupies a
  thin sliver; zoom ×10 to 0 → 1,200 ms: stacked blocks **"everything else" ≈ 150 ms** (PINK, hatched, **fuzzy edges**,
  label "about 150 ms — arithmetic on medians, a rough budget"; INFERRED split inside it: connect, TLS, desk, the
  second parallel Bedrock search's extra wait, handler, JSON; the phone book only when its memory expired), **Bedrock ≈ 354 ms** (ORANGE), **rerank ≈ 559 ms** (light BLUE); total tick
  at 1,060. A RED dashed line at 1,000 ms above the rerank block = the rerank deadline. Second bar under it, 2 vCPU:
  ~150 + 378 + 976 ≈ 1,500, the rerank block brushing the deadline line, with "4 of 20 fell back" chips. The **rerank
  blocks** carry the point (976 → 559 ms, 4/20 → 0/20 fallbacks); the fuzzy PINK blocks are "about the same" in both
  bars, never presented as an exact match.
- **`OneSwitch` (S12; callback to E8's two panels, not a rebuild).** E8's two panels appear already built, 2 s; the
  second variable card `CAREONEX_RETRIEVE_API_KEY = ••••` gets a chip "E8's diff strip had two lines: here is why the
  second had to exist". Then the **three-arrow frame**, in the season's three line styles: the browser's double line
  (WebSocket `/ws/voice`) ends at `web` on the laptop; a thick PINK "phone line" from the voice agent to Bedrock runtime
  (Nova Sonic stream, sealed, unchanged since M2); and a thin REST arrow that now leaves the laptop through the load
  balancer, a new sealed connection for each lookup. Caption: "M3 moved one arrow out of three". Then the right panel's far end (the AWS building) fades to dashed with the RED "deleted
  11-26" stamp; the PINK arrow hangs in the air; RED "fail to connect".
- **`RunbookFreshShell` (S13).** A GREY terminal and, to its right, a **shelf of shell variables** (`ACCT`,
  `REGISTRY`, `TAG`, `SVC`, `SECRET_ARN`) that fill as steps run top to bottom. At step 4 the `sed` line pulls
  `${SECRET_ARN}` from an **empty** slot; the output JSON line `"valueFrom": ""` turns RED. Then a small UTC strip
  shows why nobody noticed: 11-11 23:04:41 the only create (step 4, before the edit) · 11-12 03:45:22 `0d0ce6f` edits
  step 4 · 03:46:32 the key deploy goes through **step 8**, which looks up `SECRET_ARN` itself. Step 4 has not run
  since the edit: a latent bug waiting for M5. Then step 6's loop: arrows to the URL with no key → four RED 401s →
  `KeyError: 'rerank_status'`.

## Journey tracker (top strip)

Twelve hops, the current one lit: **`web` → phone book → door list A → door 443 → seal (TLS) → receptionist →
clipboard (target group) → door list B → door 8080 → key reader → Bedrock + reranker → back**. Season names (E1,
E8): URL = street sign, DNS = the phone book that looks it up, ALB = receptionist, security group = door list (E8 drew
each as a fence segment), `Origin` check on `web` = bouncer (E1), API-key check on retrieve = key reader. In Part 2 the strip adds a second row of three hat icons that
light during S08–S09.

---

## Scene plan

Each scene: **SHOW** (what is on screen, precise enough for a Manim author), **SAY (intent)** (the narration's plain
meaning; the script writes the words), **TOY** (the real code / config / JSON / command, quoted, `path:line` at
`b75a300`), **TAG**, and approximate seconds (words ÷ 174 × 60, plus animation). Born-on beats and milestone stamps
are part of SHOW. Every terminal shown is a MEASURED re-enactment (mock mode, practice key) or an `illustration` of a
TEAM NOTES timeline; the real deployed URL never appears.

### Part 1 · Getting there

**S01 · Three calls, one URL (~250 words, ≈ 95 s) — `s01_hook.py` · `ThreeCallsOneURL`.**
- SHOW: Title card with the calendar ribbon (cursor on 11-12, "M3", badge "deleted 11-26" faint at the right end).
  A GREY terminal types the three calls of "The hook", URL always `<SERVICE_URL>`; each answer stamps a badge (200
  WHITE, 401 RED, 200 WHITE with "reranked in 367 ms"). Then V-A in its short form: three traces drop down the lanes;
  the `/health` trace stops at uvicorn without passing the WHITE gate; the 401 trace bounces off the gate; the third
  passes, visits Bedrock and the reranker, returns. A small chip slides in under the 367: "the same two lookups, seen again from inside:
  the server's own log agrees (367, 388)" (`monitoring.md:237`; no p50/p95 for n = 2): the client and the server
  measured the same thing. Card with the two questions.
- SAY (intent): set the scene — Milestone 3, the night of 11-11 to 11-12, our retrieve API ran in AWS with a public
  HTTPS address, and a few minutes before 4 a.m. UTC the team shipped a key. Three calls to the same address, minutes
  after the deploy finished: yes, no, yes. Precision beat: 367 ms is how long the *reranker* took; the whole trip was about a second, and by the
  end you'll be able to account for every millisecond. Promise: we'll follow one request out of the laptop, across the
  internet, past a receptionist and a door list, to the one line of our Python that said no — and we'll see how a
  password reached a computer nobody ever logged into, without anyone typing it.
- TOY: `deploy/retrieve/README.md:366-374` (the 03:46:32 → 03:56:17 timeline and the three results); `:232` (the loop
  prints `rerank_status`, `rerank_latency_ms`); `docs/milestone3/monitoring.md:234-237`.
- TAG: TEAM NOTES (timeline, results; the CloudWatch bin is the same two lookups from the server side); the traces
  are an `illustration`.
- Quick check q1 (3 s): *"Which of the three calls never touched Bedrock?"* — "Two of them: `/health` never calls AWS,
  and the 401 stopped before any search."

**S02 · The phone book (~300 words, ≈ 115 s) — `s02_dns.py` · `PhoneBook`.**
- SHOW: Journey tracker lights "phone book". `PhoneBook` set piece. First the callback: E1's Compose phone book
  (`retrieve → 172.x.x.x`) as a thumbnail, "same idea". Then the public version: the name `<SERVICE_URL>` drawn as
  PINK `<name>.ecs.us-east-1.on.aws` (the `<name>` part a grey box), read right to left by three desks; the answer is a
  short stack of address cards with TTL clocks. A note card: "AWS owns `on.aws`; Express gave our service a name
  under it — we never registered a domain" (TEAM NOTES: no Route 53, `aws-account` §2 row 31). Born-on beat: the name
  appeared at 23:04:41 on 11-11 ("Express sets up the load balancer and the URL") and was printed by step 5's
  `ingressPaths[0].endpoint` query. Ribbon: on 11-26 the name stops resolving (RED stamp on the phone-book page;
  INFERRED).
- SAY (intent): the voice tool knows a *name*; computers connect to *numbers*. Before a single byte of our request
  leaves the laptop, the operating system asks the phone book: who is this? The public phone book is a chain of desks,
  each knowing only the next one; the last desk, run by AWS for the `on.aws` names, answers with a handful of
  addresses — one per load-balancer node, in several buildings of the region (S07 shows them; INFERRED count, 2 to
  6). The answer has a short shelf life (TTL): once the resolver knows, it answers from memory until the TTL runs
  out, so most lookups visit no desk at all. We never bought a domain: Express Mode handed us a name
  under AWS's own. Inside Compose, Docker's phone book had one entry per container; out here the book is the
  internet's. And notice what the phone book does *not* return: the task. It returns the receptionist's numbers.
  Our container's own address is never published.
- TOY: `deploy/retrieve/README.md:205-207` (`URL=$(aws ecs describe-express-gateway-service … --query
  'service.activeConfigurations[0].ingressPaths[0].endpoint' …)`; `case "$URL" in http*) ;; *) URL="https://$URL"
  ;; esac`); `:218` ("service created; Express sets up the load balancer and the URL"); the pattern
  `https://<name>.ecs.us-east-1.on.aws/` (`docs/milestone3/team-tasks/2-deployment-ecs-express.md:25`, the generic
  form, safe to show).
- TAG: TEAM NOTES; INFERRED (PURPLE) "several addresses, one per load-balancer zone; DNS returns the load balancer, not
  the task" — reason: the runbook's IPv4 line (`:67`) and standard ALB behaviour; settle (on screen, the plain
  command): `dig +short <SERVICE_URL>` at the M5 recreate (brief id M5-c). Course version: AC215 L10, 17:46 "A name is not localhost".
- Quick check q2 (3 s): *"Does the phone book give out our container's address?"* — "No. It gives the
  receptionist's. The container stays behind the desk."

**S03 · The sealed envelope (~250 words, ≈ 100 s) — `s03_tls.py` · `SealedEnvelope` (beats 1–4).**
- SHOW: Tracker lights "door 443 → seal". A TCP "phone line" opens to door 443 (two short PINK handshake ticks, called
  "connect", no SYN/ACK jargon on screen). Then the four TLS beats: hello postcard with the name on the outside;
  certificate card held against the trusted-stamps shelf; paint pots mixing; the padlock closes on the YELLOW
  envelope. A small inset (MEASURED) shows the same thing locally *not* happening: `curl -w` against the practice
  retrieve on `http://127.0.0.1:8081` prints `tls 0.000000` — "no envelope at home".
- SAY (intent): between the laptop and AWS the letter passes through machines we don't own — the café Wi-Fi, the
  internet provider, routers in between. So it travels sealed: HTTPS is HTTP inside TLS. Four steps, in plain words.
  The laptop says hello and names the site it wants, on the outside of the envelope. The server shows a certificate:
  a card saying "I really am `*.ecs.us-east-1.on.aws`", stamped by an authority the laptop already trusts. The two
  sides then agree on a secret without ever sending it, like mixing the same paint colour from different ingredients.
  From then on, everything — the path, the headers, our key, the question — is sealed. Strangers can see that a
  letter went to that address, and how big it was; not what it says. This happens again for every lookup, because
  our client closes the line after each answer (`Connection: close`, measured in E1).
- TOY: `deploy/retrieve/express-service.json` (no certificate field anywhere — the whole file on screen, 34 lines);
  `src/voice/careonex_voice/knowledge/retrieval.py:34-35` (`urllib.request.Request(url, …)`; `urlopen(req,
  timeout=timeout)` — the standard library does the whole handshake); E1's measured header list (`Connection:
  close`); exercise 4's `curl -w` output.
- TAG: READ IN CODE; MEASURED (local `tls 0.000000`); INFERRED (PURPLE) "the certificate is issued for
  `*.ecs.us-east-1.on.aws` and managed by AWS" — reason: no certificate step in our runbook and none in
  `express-service.json`; a certificate permission would live in the infrastructure role's AWS-managed policy, whose
  contents we haven't read; settle: `curl -sv https://<SERVICE_URL>/health -o /dev/null 2>&1 | grep -E 'subject:|issuer:'` at M5 (M5-a).

**S04 · Where the seal breaks (~150 words, ≈ 60 s + 8 s ponder) — `s04_tls_end.py` · `SealedEnvelope` (break).**
- SHOW: The sealed envelope crosses a PINK cloud of strangers' routers (each sees only the outside: "to: `<SERVICE_URL>`,
  size: ~200 bytes"). At the load balancer's desk the padlock breaks into two halves (PURPLE INFERRED tag on the
  break). The plain letter walks a short tunnel "inside the VPC" to door 8080. Zoom into the task: `cli.py:27` in a
  `code_panel()`, circled: `uvicorn.run("careonex_retrieve.app:app", host="0.0.0.0", port=args.port,
  log_level="info")` — no certificate argument. Team diagram chip: `voice agent (laptop) --HTTPS--> load balancer -->
  Fargate task` (the label only on the first hop). **P1** timer.
- SAY (intent): so where does the envelope get opened? Not in our code. Our server is started with a port and nothing
  else: no certificate, no key file, no TLS at all. The best explanation — and the team's own sketch draws it that
  way — is that the load balancer opens the envelope, reads the letter, and hands it on, unsealed, inside AWS's
  private network to door 8080. Which means the load balancer can read everything in it, our key included. We'll
  see in S07 why that is acceptable here, and in S13 how M5 can prove it.
- TOY: `src/retrieve/careonex_retrieve/cli.py:27`; `src/retrieve/careonex_retrieve/config.py:13` (`PORT =
  int(os.environ.get("PORT", "8080"))`); `deploy/retrieve/express-service.json:9` (`"containerPort": 8080`);
  `docs/milestone3/team-tasks/2-deployment-ecs-express.md:32`.
- TAG: READ IN CODE; MEASURED (`grep -rn "ssl_certfile\|certfile" src/` → nothing); TEAM NOTES (diagram); INFERRED
  (PURPLE) "TLS ends at the load balancer; ALB → task is plain HTTP" — settle: `aws elbv2 describe-listeners` (443
  HTTPS) and `describe-target-groups --query 'TargetGroups[].[Protocol,Port]'` (HTTP 8080) at M5 (M5-b).
- **PONDER 1** (8 s): *"The load balancer can read our key. Why is that acceptable here — and what would you change
  if it weren't?"* → It is AWS's own machine, the plain hop never leaves our VPC, and door list B admits only the load
  balancer to 8080 (INFERRED, S07). If that weren't enough: an HTTPS target group with a certificate in the container
  (end-to-end TLS), at the cost of managing that certificate. (E1's q7 already asked whether our Python opens an
  HTTPS envelope; this asks what that means.)

**S05 · Through the receptionist (~170 words, ≈ 75 s) — `s05_alb.py` · `Receptionist`.**
- SHOW: Tracker lights "receptionist → clipboard". 10-second callback: E8's desk and clipboard appear *already built*
  (chip "E8 built this desk; now we walk through it"; the infrastructure hat only as a silhouette, taught in S08).
  New only: the **listener** card behind door 443 and its one **rule** card ("if Host is `<SERVICE_URL>` → target
  group", PURPLE). The letter arrives; the receptionist reads the `Host` line, matches the rule, looks at the
  clipboard, forwards. Then the **two-row canary** of the key deploy (UTC strip 03:46:32 update sent · 03:47:01 new
  task · 03:55:26 old drained · 03:56:17 steady): two rows, "old — no key check" and "new — key check"; 5 % of
  visitors go to the new row for 3 minutes (E8's canary chip); the old row turns amber at 03:55:26 and is removed.
  Quick check q3 card.
- SAY (intent): E8 built this desk; now we walk through it. Behind door 443 sits a **listener** — the rule book for
  that door — and the rule we infer is: letters addressed to our name go to our clipboard. The receptionist checks
  *where* a letter goes, never *who* sent it. And the clipboard isn't fixed: during the key deploy it held two workers
  for about eight minutes — the new one checks the key, the old one was built from code with no key check at all. A
  keyless lookup in that window could get a yes or a no depending on which row it landed on. That is why the team
  tested only after steady state, and why "one URL, three answers" depends on the moment.
- TOY: `deploy/retrieve/README.md:223` ("routing for the new host"), `:366-371` (the 03:46:32 → 03:56:17 timeline),
  `:375-376` (rollback "since that code does not check the key"), `:383` ("5% of traffic goes to the new task for 3
  minutes"); `docs/milestone3/iam/as-built/README.md:58`.
- TAG: TEAM NOTES (timeline, canary, rollback note); INFERRED (PURPLE) "one listener rule matches our host name" —
  on screen "settle at M5: `aws elbv2 describe-rules`"; INFERRED "any specific keyless call in the window hit the old
  worker" (the timeline itself is TEAM NOTES). Course version: AC215 L20, 09:44 "nginx: one public door" (one GREY
  tag, no panel).
- Quick check q3 (3 s): *"At 03:50 a keyless `/retrieve` came back 200. Bug?"* — "No: the receptionist picked the
  old worker, whose code had no key check (INFERRED for any one call)."

**S06 · The knock on `/health` (~170 words, ≈ 70 s + 8 s ponder) — `s06_health.py` · `Receptionist` (knocks).**
- SHOW: The robot arm knocks on the task's `/health` door on a metronome; each knock drops a GREY log line into a tray
  — the real uvicorn format (MEASURED): `INFO:     172.31.x.x:<port> - "GET /health HTTP/1.1" 200 OK`. The tray fills
  fast; a counter reads "14,566 lines · 8 lookups · ~18 hours of service" (`monitoring.md:231-232`; the 24-hour window
  began before the service existed) → "≈ 13 a minute" (PURPLE: "mostly knocks"). PURPLE beat: several arms, one per
  load-balancer node (one per building, S02/S07), each knocking on its own; "rate × interval ≈ number of nodes" (on
  screen: "settle at M5: describe-target-groups (health-check interval) and dig"). Then the 30-second band, recalled
  from E8's stripe: right after "steady state" the clipboard row is **GREEN**, yet a visitor gets the receptionist's
  own HTML page `503 Service Temporarily Unavailable` (RED) "while its routing for the new host settled" (TEAM NOTES);
  PURPLE on the rule card: "probably the listener rule or DNS propagating"; 30 s later the same visitor gets our JSON.
  Side by side: the HTML 503 vs our JSON 503 `{"error":"knowledge_base_unavailable","message":"The knowledge base is
  not available."}`. `app.py:91-99` in a `code_panel()`, `# ok stays true without the model` highlighted. **P2** timer.
- SAY (intent): how does the receptionist know a worker is healthy? It knocks — on the path we gave it, `/health` —
  and each node of it knocks on its own. Each knock is one log line: over the eighteen hours the box existed, about
  thirteen a minute, against eight real lookups. Right after a deploy, the team saw thirty seconds of the desk's own
  HTML 503 while the routing for our name was still settling — the worker was fine; the desk's road to it wasn't
  ready. Rule of thumb from E1: an HTML 503 comes from the desk; a JSON 503 comes from us. And our `/health` is
  deliberately humble: it never calls AWS, and stays "ok" even without the model; `reranker.loaded` tells the
  difference.
- TOY: `src/retrieve/careonex_retrieve/app.py:91-99`; `deploy/retrieve/README.md:218-224` (birth timeline; 30 s of
  HTML 503 "while its routing for the new host settled", then `"loaded": true`, `"threads": 2`), `:437` (the exact
  HTML title); `src/retrieve/API.md:24`; `docs/milestone3/team-tasks/5-api-docs-tests.md:58-59` (Conny's plan,
  `87fd0ac`).
- TAG: READ IN CODE; TEAM NOTES (the 503 and its stated cause); MEASURED (log-line format, uvicorn 0.54.0, local;
  arithmetic 14,566 / 1,087 min ≈ 13.4); INFERRED (PURPLE) "most of the 14,566 records are health checks", "one
  knocker per node", "the settling was the listener rule or DNS, not an unhealthy target" — settle with A10-b (= E10's
  A15), and at M5 with M5-b's `describe-rules` plus a timed `curl` loop started right after steady state. Course
  version: AC215 L18, 11:16 "alive, then ready".
- **PONDER 2** (8 s): *"Suppose `/health` checked Bedrock. What happens to the bill — and to the service when Bedrock
  has a bad minute?"* → About 13 knocks a minute would bill Bedrock all day, lookups or not; and a slow or failing
  Bedrock makes the knocks fail, the load balancer marks a perfectly good task unhealthy, visitors get the HTML 503,
  and ECS replaces a healthy box. A health check should test *this* box, not its dependencies.

**S07 · The neighbourhood (~520 words, ≈ 205 s + 8 s ponder) — `s07_vpc.py` · `Neighbourhood`.**
- SHOW: Zoom out from the desk to `Neighbourhood`: E5's fenced account building fades in around a walled town (the
  default VPC). **Region and buildings** beat: the region `us-east-1` as a city, its Availability Zones as six
  buildings with separate power, one public street (subnet) per building (street labels `us-east-1a` … `f`, INFERRED
  as AZ letters). The internet gateway at the wall; the desk's nodes in 2+ streets (one per building it uses); the task
  in one street. **Network-card** beat: Fargate plugs a card (ENI) into the task's street; three things hang on it —
  the private address `172.31.x.x` (the one the clipboard lists), a public address (GOLD coin), and door list B. Inset:
  E1's Docker porter on the laptop forwarding `127.0.0.1:8080` → "here no porter: the task has its own card". GOLD
  coins on each public address; the counter animates `$0.015–0.035/h ÷ $0.005 = 3–7 addresses` → "2–6 desk nodes + 1
  task". **Two door lists on the route**: door list A on the desk's card, checked when the connection to 443 is
  dialled, *before* any TLS ("443 ← anyone", PURPLE); door list B on the task's card, checked at 8080 after the
  receptionist ("8080 ← only the desk's group", PURPLE). A RED stranger arrow aims at the task's public address on
  door 8080 and bounces off list B before any handshake. Field note card: "`networkConfiguration` left out on purpose
  → the default VPC's public subnets" (`README.md:50`). Then the L16 toggle: the task slides into a private street;
  its coin disappears; the road out passes a NAT booth with its own GOLD meter (PURPLE price). Finally the "why plain
  HTTP is fine here" card (two reasons, INFERRED). **P3** timer. Part-1 end frame replays the route with both door-list
  ticks WHITE.
- SAY (intent): where do the desk and the task actually live? AWS's region `us-east-1` is a city of separate
  buildings — **Availability Zones**, each with its own power — and every account gets a **default VPC** there, a
  private town with one **public subnet** per building: six streets. "Public" means a street with a road to the
  internet gateway. The team left the network section out of the request on purpose, so Express used exactly this.
  The load balancer stands in several buildings at once — that's the handful of addresses the phone book returned.
  The task is different: on the laptop, Docker's porter forwarded a port to the container; here Fargate plugs a
  **network card** for the task into one street. That card holds the private address the clipboard lists, a public
  address, and a **security group** — a door list. There are two lists on our route. The load balancer's list is
  checked the moment you dial 443, before any envelope is sealed: anyone may. The task's list is checked at 8080: only
  the load balancer may. So a stranger who finds the task's public address is turned away before a handshake even
  starts. Every public address costs half a cent an hour — three to seven of them. The course's L16 shows the
  stricter layout: the task in a private street, its road out through a NAT gateway — safer, and one more hourly
  meter. For one course service with a key at the door, public streets were the pragmatic choice.
- TOY: `deploy/retrieve/README.md:17` ("the account's default VPC"), `:50` (`networkConfiguration`: the default VPC's
  public subnets), `:67` (public IPv4); `docs/milestone3/iam/as-built/README.md:44-47` ("the default VPC in us-east-1
  already existed with six public subnets"); `TEAM_SETUP.md:724-726` ("Teammates can describe VPCs, subnets, security
  groups, network interfaces and load balancers; they cannot change them"); `docker-compose.yml:101-104` (the laptop's
  `127.0.0.1:8080:8080` and its comment, callback E1).
- TAG: TEAM NOTES; MEASURED (arithmetic); INFERRED (PURPLE) ×4: "one subnet per Availability Zone", "the task had a
  public address on its own network card", "the door lists are 443 ← anyone and 8080 ← desk only", "a NAT gateway is
  roughly a dollar a day plus data at list price" — reasons: the IPv4 line, six public subnets in a region with six
  AZs, Fargate's task networking (each task its own ENI), Express's standard layout, AWS's pricing page; on screen
  "settle at M5: describe-tasks + describe-network-interfaces; describe-security-groups" (brief ids M5-d, M5-e).
  Course version: AC215 L16, 01:08 "From localhost to a front door", 03:45 "Private subnets, route tables and NAT".
- **PONDER 3** (8 s): *"The task had a public address. Could a stranger skip the receptionist and knock on 8080
  directly?"* → Not if the task's door list admits only the load balancer's group (INFERRED: Express's standard
  layout; M5-e settles it). And even then, `/retrieve` would still want the key.
- **End of Part 1** (clean frame): the whole route WHITE from `web` to door 8080, both door-list ticks included, with
  the hook's 401 RED on the last door and the line about "the 'no' came from inside the box — and so did a key nobody
  typed".

### Part 2 · Who is allowed, and as whom

**S08 · Three hats, one start-up (~420 words, ≈ 170 s + 8 s ponder) — `s08_hats.py` · `ThreeHats`.**
- SHOW: Part 2 title card. V-I `ThreeHats`, beat by beat on the 11-11/11-12 timeline. Beat 1 at 23:04:41: the
  infrastructure hat (`AC215-EcsInfrastructureRoleForExpress`, padlock `ecs.amazonaws.com`, crown: AWS managed policy
  `AmazonECSInfrastructureRoleforExpressGatewayServices`) builds the desk, clipboard, door lists, scaling dial 1/1,
  RollbackAlarm, log book. Beat 2 at 03:47:01: the execution hat (`AC215-EcsTaskExecutionRole`, padlock
  `ecs-tasks.amazonaws.com`) — its four crown lines appear as it works: `EcrLogin` → `PullCourseImages` (layers slide
  off the `ac215-retrieve` shelf) → `InjectCourseSecrets` (the locker, the key on the wall) → `ContainerLogs` (stdout
  pipe plugged into the log book). Then the container lights up: lifespan logs "cross-encoder reranker loaded …
  load_ms=4452" (the 11-11 figure). Beat 3: the task hat (`AC215-EcsTaskRole`, padlock `ecs-tasks.amazonaws.com`)
  settles on the container; on the first lookup three envelopes leave wearing it: STS `GetCallerIdentity`, S3
  `GetObject config/knowledge-base.json` (`ReadCourseBuckets`), Bedrock `Retrieve` (`KnowledgeBaseRetrieve`); later
  lookups only the Bedrock one (a cache sticker on the first two). Code inset: `config.py:21-24`
  (`boto3.Session(region_name=REGION)` — no profile, no key) with a PURPLE note "boto3 finds the hat's keys through
  the container's credentials address". Footnote card on the task hat: "also allowed: reading `ac215/*` secrets, the
  Nova Sonic stream — never used by retrieve". Callback chip: "who may *hand* these hats to ECS? You — PassRole, E5".
  **P4** timer.
- SAY (intent): our `express-service.json` names three roles, and now we can see why there are three. Each is a hat
  that a machine — not a person — puts on, and each is worn by a different machine at a different moment. The
  **infrastructure** hat is worn by ECS itself when the service is created or changed: it built the load balancer,
  the target group, the door lists, the scaling rule and the alarm. The **execution** hat is worn by the ECS agent
  that starts our box: with it the agent logs into ECR and pulls our image, fetches the secret, and opens the log
  stream our prints flow into. All of that happens *before our code runs*. The **task** hat is worn by our running
  Python: whenever retrieve calls AWS — asking STS which account this is, reading the knowledge-base pointer from S3,
  searching Bedrock — the call is signed with this hat's temporary keys. On the laptop, that same code used your SSO
  badge through the mounted `~/.aws`; in AWS there is no laptop, no profile, and the code doesn't change, because
  boto3 looks for keys in a fixed order and finds the hat. Notice the two trust names: the builder hat trusts
  `ecs.amazonaws.com`; the two others trust `ecs-tasks.amazonaws.com`, the part of ECS that runs tasks. And every
  trust names our account, so nobody else's ECS can put on our hats. That is L14's "who may call it vs who it runs
  as", in AWS words: the key decides who may *call*; the task hat decides what the service may *do*.
- TOY: `deploy/retrieve/express-service.json:3-5`; `deploy/retrieve/README.md:36-38`, `:369` ("03:47:01 new task
  started (it read the secret through the task execution role)"), `:265-266` (the "reranker loaded" line);
  `docs/milestone3/iam/as-built/roles/AC215-EcsTaskExecutionRole.policy.json:5-43` (four Sids, resources shown with
  `<TEAM_ACCOUNT_ID>`); `…/AC215-EcsTaskExecutionRole.trust.json:6-17` and `…/AC215-EcsInfrastructureRoleForExpress.trust.json:6-17`
  (the two principals, the two conditions); `…/AC215-EcsInfrastructureRoleForExpress.managed-policies.txt:1`;
  `…/AC215-EcsTaskRole.policy.json:5-11, 50-61, 63-68`; `src/retrieve/careonex_retrieve/config.py:21-24, 27-29,
  36-46`.
- TAG: READ IN CODE (policies, trust, config); TEAM NOTES (timeline, log line); INFERRED (PURPLE) "boto3 reads the
  task hat's keys from the ECS credentials endpoint (`AWS_CONTAINER_CREDENTIALS_RELATIVE_URI`)" — standard AWS
  behaviour, no code in the repo names it; settle: AWS's ECS task-role documentation. INFERRED "STS
  `GetCallerIdentity` needs no permission" — standard AWS behaviour. Course version: AC215 L14, 15:13; L10, 03:05.
- **PONDER 4** (8 s): *"Remove `InjectCourseSecrets` from the execution role and redeploy. At which moment does it
  fail, and what does a caller see?"* → At task start, before our code runs: the agent can't redeem the ticket, so the
  new task never starts; no new healthy target, so the canary has nothing to send traffic to and ECS gives up and
  keeps (or rolls back to) the old task (E8). If there were no old task, callers would get the desk's HTML 503
  (INFERRED: ECS's standard behaviour when a secret can't be fetched; settle with ECS's "stopped reason" documentation).
  Our Python never sees it — the failure belongs to the execution hat.

**S09 · A key in a locker (~250 words, ≈ 100 s) — `s09_secret.py` · `SecretJourney`.**
- SHOW: `SecretJourney`, server lane first. A terminal types step 9: `SECRET_ARN=$(aws secretsmanager create-secret
  --name ac215/retrieve-api-key --secret-string "$(openssl rand -hex 24)" --query ARN --output text)`; the inner
  `$(…)` is a closed box; 48 characters (count MEASURED, never shown) fall into the locker; the ARN claim ticket comes
  out with a random six-character tail. Then `express-service.json:20-25` in a `code_panel()`; the ticket glues into
  `valueFrom`. The task definition under a magnifier: name + ticket, no value. Execution hat redeems it at 03:47:01.
  Born-on chips, in UTC order: secret created 2026-11-12 02:02 → key check `5eba552` 03:33 (objective 5) →
  `secrets` block `0d0ce6f` 03:45 → deploy 03:46:32. Cost chip GOLD "$0.40 / month while it exists".
- SAY (intent): the key was never typed, pasted or committed. A one-line command rolled 24 random bytes and wrote them
  straight into Secrets Manager — a locker AWS keeps — inside a `$(…)`, so the value never even reached the screen.
  What came back was a claim ticket: the secret's ARN. The ticket, not the key, went into our JSON; so the service's
  recipe, its task definition, holds a ticket too. Only at the moment a task starts does the execution hat walk to the
  locker, redeem the ticket and hang the key inside the box as an environment variable, `CAREONEX_API_KEY`. Anyone
  reading our repository, our image or the task definition finds only a ticket. Redeeming it takes an identity in our
  account that is allowed to open `ac215/*` lockers: the two ECS hats, SageMaker's hat, and every teammate's badge —
  including yours (E5, which is why E5 says never to print it). One consequence (INFERRED): change the secret, and nothing happens until a *new* task starts.
- TOY: `deploy/retrieve/README.md:394-405` (create, placeholder, "Secrets Manager adds a random suffix to the ARN",
  "the key never appears in the task definition"), `:414` ($0.40/month); `deploy/retrieve/express-service.json:20-25`;
  `api/auth.py:18` (`API_KEY_ENV = "CAREONEX_API_KEY"`); who may open the locker: `TEAM_SETUP.md:431-434`
  (`CourseSecrets`, `secretsmanager:*` on `ac215/*`), `docs/milestone3/iam/as-built/AC215-SageMakerExecutionRole.policy.json:133-136`,
  `…/AC215-EcsTaskExecutionRole.policy.json:36-43`, `…/AC215-EcsTaskRole.policy.json:63-68`.
- TAG: TEAM NOTES; READ IN CODE; MEASURED (`openssl rand -hex 24 | tr -d '\n' | wc -c` → 48); INFERRED (PURPLE)
  "a rotated secret reaches only new tasks" — AWS injects secrets at container start; settle: ECS documentation.
  Course version: AC215 L23, 21:53 "Secrets and the runner".

**S10 · The key reader (~260 words, ≈ 105 s + 8 s ponder) — `s10_key_reader.py` · `KeyReader`.**
- SHOW: The `KeyReader` set piece, with a "see E1" chip (E1 named it; E1's bouncer is the `Origin` check on `web`). `api/auth.py:27-33` in a `code_panel()`, line 32 highlighted. The three keyless
  doors and the three guarded ones; `app.py:102, 114, 137` (`dependencies=[Depends(require_api_key)]`) flash on each
  guarded door. The stopwatch beat (naive compare vs `compare_digest`). The order beat. Then a MEASURED terminal (mock
  mode, practice key, `127.0.0.1:8081`): `/health` → 200; `/retrieve` no key → 401 and the JSON body; no key + bad
  body → **401**; key + bad body → 422. Then the client lane of `SecretJourney`: `docker-compose.cloud.yml:4-5` as quoted text in a
  `code_panel()` (no terminal, nothing runs; label "whoever ran `just ui-cloud`, INFERRED: Conny or her agent
  session") and `retrieval.py:30-33` (`if os.environ.get("CAREONEX_RETRIEVE_API_KEY"): headers["x-api-key"]
  = …`). The two name tags swing at the meeting point; a third tag ("the live test borrows the server's name") hangs
  smaller. **P5** timer (before the narration names the integration test). Then the E11 chip:
  `tests/integration/test_voice_to_retrieve.py:33-40`.
- SAY (intent): here is the "no" from the hook — a seven-line function of our Python, `require_api_key`. FastAPI lets us hang a check on any door:
  `/retrieve`, `/rerank` and `/corpus` each have one; `/health` and the two information pages don't. The check reads
  the header, reads the environment variable, and compares them with `compare_digest`. Why not `==`? A plain
  comparison stops at the first wrong character, so it answers slightly faster the more wrong you are — over many
  tries that leaks how close a guess is. `compare_digest` always reads to the end. And the key reader stands before
  the form-checker: no key, and you get no feedback on your body (the form itself is public at `/docs`). On the other side, the client reads a
  *different* variable name and writes it on the envelope. One is compared, one is sent; the same value must sit in
  both. [**P5** timer here.] Each side's unit tests fake the other side, so only a test that runs both for real —
  E11's integration test — would notice if one name drifted. One more honest beat: with no key configured, the check is simply off, which is
  how `just up` runs on your laptop — and why its port is fenced to `127.0.0.1`.
- TOY: `src/retrieve/careonex_retrieve/api/auth.py:18-33`; `src/retrieve/careonex_retrieve/app.py:102, 114, 137`;
  `checks/key_gate.py` output (this brief's folder); `docker-compose.cloud.yml:4-5`; `src/voice/careonex_voice/knowledge/retrieval.py:30-33`;
  `src/retrieve/tests/api/test_auth.py:11-34` (5 tests, MEASURED: 5 passed); `src/voice/tests/test_retrieve_client.py:21-32`;
  `tests/integration/test_voice_to_retrieve.py:33-40` (`monkeypatch.setenv("CAREONEX_API_KEY", …)  # the server
  requires it` / `monkeypatch.setenv("CAREONEX_RETRIEVE_API_KEY", …)  # the client sends it`); born-on: the plan line
  asking for `compare_digest` and an open `/health`, `docs/milestone3/team-tasks/5-api-docs-tests.md:107-111`
  (Conny, `87fd0ac`, 11-11); the implementation `5eba552` (2026-11-12 03:33 UTC, objective 5); the integration test
  `78f1e25` (11-23, M4).
- TAG: READ IN CODE; MEASURED (status codes and the 401-before-422 order, FastAPI 0.142.2; 5 unit tests pass).
  Course version: AC215 L18, 27:55 (CORS is the *browser's* rule about pages; a key is the *server's* rule about
  callers — retrieve's callers are programs, so it needs the key, not CORS; one sentence).
- **PONDER 5** (8 s): *"Why does the server's variable name differ from the client's?"* → One is the value to
  compare, the other is the value to send; they live in different programs on different machines. Nothing forces them
  to match — each side's unit test checks its own copy; only a test that runs both ends together checks the copies
  against each other (see E11).

**S11 · The whole trip, timed (~370 words, ≈ 150 s) — `s11_trip.py` · `RequestTrace` + `LatencyBudget`.**
- SHOW: V-A in full, top to bottom, with a ms ruler: `web` sends → phone book (tiny, "usually from memory") → door
  list A (✓) → connect + seal (small, "every lookup") → desk → clipboard → door list B (✓) → door 8080 → key reader (✓)
  → handler → Bedrock lane: **two** parallel ORANGE arrows (main search + the curated summary search, E4) → reranker sub-lane: 10 candidates in, 5 out → JSON back up the lanes. Then
  `LatencyBudget`: the 12,000 ms bar, the zoom, the three stacked blocks, the 1,000 ms deadline line; the 2 vCPU bar
  slides in beneath; the fuzzy PINK "everything else" blocks read "about 150 ms both times"; the rerank blocks
  (976 → 559) are the ones that visibly shrink. A side card from the voice code:
  `# a single call already takes ~1.2 s against the 1 s turn target` (`retrieval.py:78-79`). Final chip: "first
  lookup after a start: + STS + S3 (cached afterwards)". A one-line Kubernetes translation strip (L22): "Ingress →
  Service → Pod" over "ALB → target group → task".
- SAY (intent): now the whole trip, with numbers from the team's own measurements at four vCPUs. The search in
  Bedrock took about 354 milliseconds — and for our MLTSS question that is two searches at once, the main one and the
  curated summary. The reranker took about 559. Together, about 913; the client measured about 1,060 from end to end.
  So everything we've drawn in Part 1 — the phone book, the connection, the seal, the receptionist, the trip back —
  costs roughly 150 milliseconds — a rough budget, since it is arithmetic on medians, and it also holds the second
  Bedrock search's extra wait, the handler and the JSON. Per lookup we pay connect and seal again (`Connection:
  close`), rarely the phone book. At two vCPUs the leftover was about the same. What clearly changed is the rerank
  column: 976 milliseconds down to 559, fallbacks from four in twenty to none. CPU was the lever. That's why the team
  doubled the task size instead of hunting network savings: at two vCPUs the reranker sat right on its one-second deadline and one lookup in five fell back. The voice
  tool would wait up to twelve seconds before giving up — eleven times the actual trip — but a phone conversation
  can't: the code itself notes a single lookup already overshoots the one-second turn target.
- TOY: `deploy/retrieve/README.md:241-251` (the 2 vs 4 vCPU table and the hyperthread note), `:239-240` (deadline
  `CAREONEX_RERANKER_TIMEOUT_MS` 1000 ms → fallback); `src/voice/careonex_voice/config.py:10` (`RETRIEVE_TIMEOUT_S =
  float(os.environ.get("CAREONEX_RETRIEVE_TIMEOUT_S", "12"))`); `retrieval.py:78-79, 98`; `src/retrieve/careonex_retrieve/config.py:27-29,
  36-46` (`lru_cache`: STS and S3 once per process).
- TAG: TEAM NOTES (latencies, all medians of 20; the whole-request figure "≈" and "from the client"); READ IN CODE
  (timeout, deadline, cache); MEASURED arithmetic 147/146, tagged on screen "arithmetic on medians: a rough budget, not
  a measurement" (the median of a sum is not the sum of medians); INFERRED (PURPLE) "the split inside the ~150 ms
  (connect, TLS, desk, second search's wait, handler, JSON)" and "the client in that measurement was the
  team's cloud machine, not a laptop" — settle: exercise 4 shows the split for a public site; at M5, `curl -w` against
  the recreated service. Course version: AC215 L22, 21:57 "The journey of one click".

**S12 · The laptop end (~150 words, ≈ 75 s) — `s12_switch.py` · `OneSwitch`.**
- SHOW: `OneSwitch` (callback to E8's two panels, already built). `docker-compose.cloud.yml:9-14` in a `code_panel()`
  with the URL **masked** (`https://<SERVICE_URL>`), lines 10 and 14 (`${CAREONEX_RETRIEVE_API_KEY:?export … first}`)
  highlighted, chip "E8's diff strip had two lines: here is why the second had to exist". A MEASURED terminal: without
  the key, Compose refuses to start ("required variable CAREONEX_RETRIEVE_API_KEY is missing a value"). Then the
  **three-arrow frame** (20 s): browser ↔ `web` WebSocket double line, on the laptop; voice agent ↔ Bedrock runtime,
  thick PINK sealed "phone line" (Nova Sonic, unchanged since M2); `web` → retrieve, a thin REST arrow that now leaves
  the laptop through the load balancer, a new sealed connection per lookup. Caption "M3 moved one arrow out of three".
  Then the far end fades with "deleted 11-26"; README's "from then on they fail to connect" (RED).
- SAY (intent): back on the laptop, Milestone 3 changed one address and added the key — E8 showed the two lines; the
  key is the second because our key reader now wants it, and Compose refuses to start without it. A real call in
  `just ui-cloud` has three conversations at once: the browser talks to `web` over a WebSocket on your laptop; the
  voice agent talks to Nova over a sealed stream to AWS, exactly as in M2; and each lookup now leaves the laptop as
  its own sealed request to the load balancer. M3 moved one arrow out of three. The service was deleted on 26
  November, so `just ui-cloud` now calls a name that no longer answers.
- TOY: `docker-compose.cloud.yml:9-14` (hostname masked); `justfile:65-71`; `docker-compose.yml:145`;
  `src/voice/careonex_voice/knowledge/retrieval.py:34-35` (`urlopen` per lookup, `Connection: close`);
  `README.md:186-189`; `docs/milestone4/design.md:245-250`. Born-on chip: `49e96d7` (2026-11-12 03:48 UTC).
- TAG: READ IN CODE; MEASURED (`docker compose config` with and without the key, Compose v5.7.1); TEAM NOTES
  (teardown); the three-arrow frame is an `illustration` of E1's and E3's MEASURED connections.

**S13 · A to-do list for M5 (~170 words, ≈ 80 s) — `s13_m5.py` · `RunbookFreshShell`.**
- SHOW: `RunbookFreshShell`: the fresh shell, step 4's `sed` (`README.md:184`) reading an empty `SECRET_ARN` → the
  MEASURED output line `"valueFrom": ""` RED; the UTC strip showing step 4 has not run since `0d0ce6f` edited it.
  Step 6's keyless loop → 401s → `KeyError`. Then a checklist card with only E9's items (each an Errata card in
  miniature), plus one chip "the stale host defaults and 'two placeholders': see E8's errata":
  1. define `SECRET_ARN` (the `describe-secret` line) **before** step 4;
  2. add `-H "x-api-key: $CAREONEX_API_KEY"` to step 6's loop;
  3. `/api/status` probes port 80 for an `https` URL (`server.py:61`): use 443 for `https` (INFERRED bug);
  4. while it exists, settle the PURPLE tags (on screen as plain commands: `curl -sv`, `describe-listeners`,
     `describe-rules`, `describe-security-groups`, `dig`).
- SAY (intent): Milestone 5 plans to rebuild this service from the runbook. Step 4 was edited after the only create,
  and every later deploy went through step 8, which looks the ticket up itself, so nobody has run step 4 since. The
  first person to recreate in a fresh terminal gets a secret ticket filled with nothing. Step 6 tests without the key
  it just installed. And the page's status light knocks on port 80 for an HTTPS address — which may or may not exist
  on the desk. None of these is hard; all are cheaper to fix before the meter starts.
- TOY: `deploy/retrieve/README.md:184` (step 4 `sed` with `${SECRET_ARN}`), `:218` (the only "service created"),
  `:229-233` (step 6 loop, no key), `:277` (`SECRET_ARN=$(… describe-secret …)` in step 8), `:297, 332, 351, 368`
  (every later deploy an "update sent"), `:397-398` (step 9); `git show 0d0ce6f` (2026-11-12 03:45:22 UTC);
  `src/web/server.py:58-62`; `src/web/static/app.js:265`.
- TAG: READ IN CODE (+ git); MEASURED (fresh-shell `sed` → `"valueFrom": ""`; `urlparse(...).port or 80` → 80);
  INFERRED (PURPLE) "port 80 may not be open on the desk" — on screen "settle at M5: describe-listeners".

**S14 · Recap: one request, three hats, one key (~220 words, ≈ 100 s) — `s14_recap.py` · `RecapAndTest`.**
- SHOW: V-A replayed at 4× speed with every hop labelled by its season name (phone book, door list A, sealed
  envelope, receptionist, clipboard, door list B, key reader, hats); the three hats hover over the moments they act;
  the key glyph travels its two lanes. Then a 15-second **"If the TF asks"** card with two answers in E9's words:
  *"Strangers: the load balancer lets everyone in; our key check at `/retrieve` stops them; the key came from Secrets
  Manager at task start."* and *"Cloud deployment: one ECS Express task behind an ALB in M3, deleted 11-26, recreated
  in M5."* Chip: "the README lines still advertising the deleted URL are an M4 fix today, not only M5"
  (SEASON2 "Open before 22:00 ET on 12-01"). Then the "Test yourself" card (8 questions, below), and the milestone
  ribbon: 11-11 built · 11-12 key · 11-26 deleted · 12-01 M4 due (laptop only) · M5 rebuild. Next-episode chip: E10
  "Watched and billed".
- SAY (intent): the answer to the hook in one breath: the "no" came from a seven-line function of our own Python,
  behind a receptionist who lets everyone in and a door list that admits only the receptionist; the key reached the
  box because the execution hat redeemed a ticket at start-up, never because anyone typed it. If a TF asks today:
  those two sentences. Milestone 4 runs on the laptop, and the README's lines that still advertise the deleted URL
  are worth fixing before tonight. Next time: the log lines this box printed, and the dollars it cost.
- TOY: SEASON2 "Ten likely TF questions" 5 and 7; `README.md:335, 344` (cited, never shown).
- TAG: TEAM NOTES (season plan).

---

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 ThreeCallsOneURL | 250 | S08 ThreeHats | 420 |
| S02 PhoneBook | 300 | S09 SecretJourney | 250 |
| S03 SealedEnvelope | 250 | S10 KeyReader | 260 |
| S04 Where the seal breaks | 150 | S11 RequestTrace + LatencyBudget | 370 |
| S05 Receptionist (callback + canary) | 170 | S12 OneSwitch (+ three arrows) | 150 |
| S06 The knock on `/health` | 170 | S13 RunbookFreshShell | 170 |
| S07 Neighbourhood (+ AZ, ENI, two door lists) | 520 | S14 Recap (+ TF card) | 220 |
| **Part 1** | **1,810** | **Part 2** | **1,840** |

Season-plan chapters → scenes: ch.1 (250) = S01; ch.2 (300) = S02; ch.3 (400) = S03 + S04; ch.4 (450) = S05 + S06
(340: E8 already built the desk, so only the listener rule, the canary and the knocks are new); ch.5 (400) = S07 (520,
takes the freed words: AZs, the task's network card, the two door lists on the route); ch.6 (450) = S08 (420); ch.7
(400) = S09 + S10 (510, absorbs the "two names" beat and the order finding); ch.8 (400) = S11 (370); ch.9 (450) = S12 +
S13 (320: E8's errata are pointed to, not repeated); ch.10 (200) = S14 (220, with the TF card).

Total ≈ **3,650 words** ≈ 21.0 narration minutes at 174 wpm → ≈ 27–28 minutes final (four terminal
re-enactments, seven set-piece builds, five 8-second ponder timers). Part 1 ≈ 13.5 min, Part 2 ≈ 14.5 min.
**If the script runs long, trim in this order:** S07's NAT toggle (keep one sentence and the course tag), S11's
Kubernetes strip, S02's TTL shuffle beat, S12's Compose-refuses beat (move to exercise 5). **Never trim** S04's break
point, S05's two-row canary, S06's two 503s, S07's two door lists, S08's timeline, S10's 401-before-422, S11's
rerank column (976 → 559, 4/20 → 0/20): they are the episode.

---

## Pause-and-ponder moments

Five timed ponders (8 s, YELLOW timer; the AC215 density Conny confirmed, 3–5 per ~30 min) plus six untimed quick
checks (a card for ~3 s, answered in the next sentence), so a question arrives about every 2 minutes (`AGENTS.md`
gate 3). Times are approximate final times within each part.

| # | scene (≈ time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| q1 | S01 (P1 ≈ 1:30) | quick | "Which of the three calls never touched Bedrock?" | `/health` and the 401: one never calls AWS, the other stopped at the door. |
| q2 | S02 (P1 ≈ 3:20) | quick | "Does the phone book give out our container's address?" | No, the receptionist's. |
| **P1** | S04 (P1 ≈ 6:10) | timed | "The load balancer can read our key.\nWhy is that acceptable here, and what\nwould you change if it weren't?" | AWS's machine, plain hop inside our VPC, door list B admits only the desk (INFERRED); otherwise an HTTPS target group / end-to-end TLS. |
| **P2** | S06 (P1 ≈ 9:00) | timed | "Suppose `/health` checked Bedrock.\nWhat happens to the bill, and to the\nservice when Bedrock has a bad minute?" | ~13 knocks a minute bill all day; failing knocks mark a good task unhealthy → HTML 503 → ECS replaces a healthy box. |
| **P3** | S07 (P1 ≈ 12:50) | timed | "The task had a public address.\nCould a stranger skip the receptionist?" | Not past a door list that admits only the load balancer (INFERRED); and `/retrieve` still wants the key. |
| q3 | S05 (P1 ≈ 7:30) | quick | "At 03:50 a keyless `/retrieve` came back 200. Bug?" | No: the receptionist picked the old, keyless worker (INFERRED for any one call; timeline TEAM NOTES). |
| **P4** | S08 (P2 ≈ 3:00) | timed | "Remove `InjectCourseSecrets` from the execution role\nand redeploy. When does it fail, and\nwhat does a caller see?" | At task start, before our code: the new task never starts; the canary keeps the old task (E8); with no old task, the desk's HTML 503 (INFERRED). |
| q4 | S09 (P2 ≈ 4:40) | quick | "Where is the key written in our repository?" | Nowhere: only a placeholder for the secret's ARN, a claim ticket. |
| **P5** | S10 (P2 ≈ 6:40) | timed (timer runs *before* the narration names the integration test) | "Why does the server's variable name\ndiffer from the client's?" | One is compared, one is sent; each side's unit test checks its own copy; only a test that runs both ends together checks the copies against each other (see E11). |
| q5 | S11 (P2 ≈ 8:40) | quick | "Network or CPU: which made 2 vCPU too slow?" | CPU: the rerank time halved (976 → 559 ms) while the rest stayed about the same. |
| q6 | S13 (P2 ≈ 12:00) | quick | "Why did nobody notice step 4's empty ticket?" | Step 4 had not run since the edit: the key deploy went through step 8, which looks `SECRET_ARN` up itself. |

## Recap: "Test yourself" (S14; answers in `exercises.md`)

1. Put these in the order a request meets them, and give each its nickname: target group, DNS, the load balancer's
   security group, the task's security group, TLS handshake, listener, `require_api_key`, door 443, door 8080.
2. A reply says `503` and its body is an HTML page; another says `503` with `{"error": "knowledge_base_unavailable"}`.
   Who sent each, and what would you check next?
3. Where does the padlock break, and what is our evidence that it isn't inside our container?
4. Name the three hats, who may wear each (trust), and one thing each did on 2026-11-12.
5. Follow the key from `openssl rand` to `compare_digest` in six steps. Where is it a ticket, and where is it a value?
6. Why is `/health` keyless and why must it never call Bedrock?
7. Do the budget: 354 + 559 + ? = 1,060. What is in the "?", and why did the team buy CPU rather than network?
8. Name three things M5 must fix before running the runbook again.

---

## Exercises (for `exercises.md`; on her laptop, exact commands)

All from the repository root of a clean clone at `milestone4`. **Exercises 1–6 need no AWS and cost nothing.**
Exercise 7 calls AWS read-only and is free. Exercise 8 is a thought experiment (no command touches AWS). **Never** run
the deploy runbook to "see it work": a live service bills ≈ $6 a day from the minute it exists.

1. **Be the key reader's victim (offline, mock mode, a practice key).** Start retrieve on loopback only — not with
   `careonex-retrieve serve`, which listens on `0.0.0.0`, i.e. on your Wi-Fi too (E1):
   ```bash
   CAREONEX_MOCK=1 CAREONEX_API_KEY=practice-not-real \
     uv run --directory src/retrieve uvicorn careonex_retrieve.app:app --host 127.0.0.1 --port 8081
   ```
   In a second terminal:
   ```bash
   B='{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}'
   curl -s -w ' -> %{http_code}\n' http://127.0.0.1:8081/health
   curl -s -w ' -> %{http_code}\n' -H 'content-type: application/json' -d "$B" http://127.0.0.1:8081/retrieve
   curl -s -o /dev/null -w '%{http_code}\n' -H 'content-type: application/json' -H 'x-api-key: practice-not-real' -d "$B" http://127.0.0.1:8081/retrieve
   curl -s -w ' -> %{http_code}\n' -H 'content-type: application/json' -d '{"query":"x"}' http://127.0.0.1:8081/retrieve
   ```
   Expected (MEASURED): `{"ok":true,"mock":true} -> 200`; the `unauthorized` body `-> 401`; `200`; and **401** for the
   bad body. Then look at the first terminal: one access-log line per call — the same kind of line the load balancer's
   knocks left in CloudWatch. Question: why is the fourth answer 401 and not 422?
2. **Two names, one key (offline).** Run the unit tests of each side, then the test that wires them together:
   ```bash
   uv run --directory src/retrieve pytest -q tests/api/test_auth.py          # 5 passed (MEASURED)
   uv run --directory src/voice pytest -q tests/test_retrieve_client.py
   just test-integration -k api_key
   ```
   Then open `tests/integration/test_voice_to_retrieve.py:33-40` and explain why neither unit-test file alone would
   catch a renamed variable on one side.
3. **The laptop end (offline, Docker only, nothing started).**
   ```bash
   docker compose config --format json | jq '.services.web.environment | with_entries(select(.key|test("RETRIEVE")))'
   env -u CAREONEX_RETRIEVE_API_KEY docker compose -f docker-compose.yml -f docker-compose.cloud.yml config 2>&1 | tail -1
   CAREONEX_RETRIEVE_API_KEY=practice-not-real CAREONEX_RETRIEVE_CLOUD_URL=https://cloud.example.invalid \
     docker compose -f docker-compose.yml -f docker-compose.cloud.yml config --format json \
     | jq '.services.web.environment | with_entries(select(.key|test("RETRIEVE")))'
   ```
   Count what changes between the first and the third. (Always set `CAREONEX_RETRIEVE_CLOUD_URL` so the committed
   default host never prints in your terminal or a recording.)
4. **Time a trip and read a certificate (internet, no AWS, free).** Any public HTTPS site shows every Part 1 hop:
   ```bash
   curl -so /dev/null -w 'dns %{time_namelookup}  connect %{time_connect}  tls %{time_appconnect}  first byte %{time_starttransfer}  total %{time_total}\n' https://example.com/
   openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates
   dig +short example.com
   ```
   Compare with exercise 1's local call (`tls 0.000000`). Which numbers would a voice lookup pay on *every* call, given
   `Connection: close`?
5. **Run the runbook's step 4 in a fresh shell, safely (offline).** No AWS command runs; only the `sed`:
   ```bash
   env -i PATH="$PATH" bash -c 'ACCT=TEAMACCOUNT; TAG=example-tag; sed "s/<TEAM_ACCOUNT_ID>/${ACCT}/g; s/<IMAGE_TAG>/${TAG}/g; s#<API_KEY_SECRET_ARN>#${SECRET_ARN}#g" deploy/retrieve/express-service.json' | grep valueFrom
   ```
   Expected (MEASURED): `"valueFrom": ""`. Write the one-line fix for the runbook (which line moves where?).
6. **The port the status light knocks on (offline).**
   ```bash
   python3 -c "from urllib.parse import urlparse; p=urlparse('https://name.ecs.us-east-1.on.aws'); print(p.port, p.port or 80)"
   ```
   Expected: `None 80`. Read `src/web/server.py:51-74` and propose a two-line fix that uses 443 for `https`.
7. **Look for the box's last words (AWS, read-only, free; Conny's login).** Only if the log group survived the
   teardown (its 30-day retention deletes *events* as they age, so the 11-11 lines expire around 2026-12-11; the
   group itself stays unless the service deletion removed it):
   ```bash
   aws sso login --profile careonex-team && export AWS_PROFILE=careonex-team AWS_DEFAULT_REGION=us-east-1
   LG=$(aws logs describe-log-groups --log-group-name-prefix /aws/ecs/default/ac215-retrieve --query 'logGroups[0].logGroupName' --output text)
   aws logs filter-log-events --log-group-name "$LG" --filter-pattern '"reranker loaded"' --max-items 3 --query 'events[].message' --output text | cut -c1-160
   ```
   What does `threads=2` tell you about the task's CPU (S11)? Do not paste the output anywhere unredacted (see "Needs a
   live capture").
8. **Thought experiment (no commands).** The secret is rotated while the service runs. Draw who still holds the old
   value — the running task, the laptop's `web`, both? — and what the voice agent says to a caller until both sides
   agree (hint: `retrieval.py:23-27, 107-109`).

---

## Needs a live capture (Conny runs these; read-only; raw output to `references-private/`, only redacted copies committed, tag CAPTURED LIVE + date)

All optional: every scene works without them, using `illustration` panels and TEAM NOTES. **Today's captures are
free. The M5 captures exist only while a recreated service runs (≈ $6/day) and must never be the reason it runs.**

| Task | Scene | Command (read-only, `AWS_PROFILE=careonex-team`) | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **A10-a** | S08 | exercise 7 (`filter-log-events … '"reranker loaded"'`) — **before ~2026-12-10** | the startup line(s) with `threads=… timeout_ms=… load_ms=…` and their timestamps (settles "the log group survived the teardown") | ARNs, log-stream names (they contain task ids): select `events[].message` only; cut lines to 160 characters |
| **A10-b** | S06 | `aws logs filter-log-events --log-group-name "$LG" --filter-pattern '"GET /health"' --start-time <ms for 2026-11-12T04:00Z> --end-time <+10 min> --query 'length(events)'` and the same with `--max-items 2 --query 'events[].message'` | the count of health-check lines in 10 minutes (settles "≈ 13 a minute, mostly knocks"; same capture as E10's **A15**, run once for both episodes) and two example lines | the client address in each line: keep `172.31.` and mask the rest as `x.x`; drop the port |
| **A10-c** | S01, S10 | the same with `--filter-pattern '"POST /retrieve" 401'` around 2026-11-12 03:56 UTC, `--max-items 2` | the real 401 access-log line(s) of the hook | as A10-b |
| **E5-a** (from E5) | S09 | `aws secretsmanager describe-secret --secret-id ac215/retrieve-api-key --query '{name:Name,created:CreatedDate}'` | name + created date (expect 2026-11-12 02:02 UTC; proves the locker still exists and bills $0.40/month) | nothing expected. **Never** `get-secret-value` for this episode |
| **A-lb** | S07 (optional) | `aws elbv2 describe-load-balancers --query "length(LoadBalancers)"` | a single number only, before vs (at M5) after; never the names | the command prints no names by design; production's load balancers are in the same list |
| **M5-a** | S03 | at the M5 recreate: `curl -sv "$URL/health" -o /dev/null 2>&1 \| grep -E 'subject:\|issuer:\|SSL connection\|HTTP/'` | certificate subject pattern, issuer, TLS version (settles the "AWS-managed `*.ecs.us-east-1.on.aws`" INFERRED) | replace our hostname with `<SERVICE_URL>`; keep the wildcard pattern |
| **M5-b** | S04, S05, S13 | at M5: `aws elbv2 describe-listeners --load-balancer-arn "$LB" --query 'Listeners[].[Port,Protocol]'`; `describe-target-groups --load-balancer-arn "$LB" --query 'TargetGroups[].[Protocol,Port,HealthCheckPath,HealthCheckIntervalSeconds,HealthyThresholdCount]'`; `describe-rules --listener-arn "$L" --query 'Rules[].Conditions'` | 443/HTTPS (and whether 80 exists), HTTP/8080 targets, the health-check interval and threshold, the host rule; plus, right after steady state, a timed `curl -s -o /dev/null -w '%{http_code}\n'` loop on `/health` every 2 s (settles what the 30 s of HTML 503 was) | ARNs (keep in variables, never print); host values → `<SERVICE_URL>` |
| **M5-c** | S02 | at M5: `dig +short <SERVICE_URL>` (run with the real name, commit the count only) | how many addresses come back | commit only the count, never the addresses |
| **M5-d** | S07 | at M5: `aws ecs describe-tasks --cluster default --tasks "$TASK" --query 'tasks[].attachments[].details[?name==\`networkInterfaceId\`].value' --output text` then `aws ec2 describe-network-interfaces --network-interface-ids "$ENI" --query 'NetworkInterfaces[].[Association.PublicIp!=null,PrivateIpAddress]'` | whether the task had a public address; the private address's first two octets | the private address → `172.31.x.x`; the public one never |
| **M5-e** | S07 | at M5: `aws ec2 describe-network-interfaces --network-interface-ids "$ENI" --query 'NetworkInterfaces[].Groups[].GroupId'` then `aws ec2 describe-security-groups --group-ids <ids> --query 'SecurityGroups[].IpPermissions[].[FromPort,ToPort,IpRanges[].CidrIp,UserIdGroupPairs[].GroupId]'` | the two door lists (settles "443 ← anyone, 8080 ← desk only") | group ids → `sg-<a>`, `sg-<b>` |

**Local captures (no AWS):** L-E9a exercise 1's two terminals (practice key) for S10; L-E9b exercise 3's three
outputs for S12; L-E9c exercise 5's `"valueFrom": ""` for S13; L-E9d exercise 4 against `example.com` for S03/S11.
These are already MEASURED for this brief; re-capture on Conny's laptop for the final render.

**Never for this episode:** `get-secret-value` (even inside `$(…)`, it is not needed); `describe-load-balancers` or
`describe-log-groups` without a query that hides names; anything naming a `careonex*` resource;
`docs/milestone3/screenshots/deployed-service-curl.png` unredacted; creating, updating or deleting any resource.

---

## Glossary of new terms (one intuitive sentence each)

- **DNS (the phone book)**: the internet's directory that turns a name like `<SERVICE_URL>` into numbers a computer
  can connect to.
- **Resolver**: the helper your laptop asks first; it walks the chain of phone-book desks for you and remembers the
  answer for a while.
- **TTL**: how long an answer from the phone book may be remembered before asking again.
- **IP address (public / private)**: a building's street number on the internet / inside a private network such as
  our VPC (`172.31.x.x`).
- **TCP connection**: the reliable phone line that has to be dialled before any letter can be sent.
- **Port 443**: the standard door for HTTPS; 8080 is the door our retrieve program listens on.
- **TLS / HTTPS**: the sealed envelope; HTTPS is ordinary HTTP travelling inside it.
- **TLS handshake**: the four-step greeting — hello, certificate, agree a secret, seal — before the first letter.
- **Certificate**: a card that proves "I really am this name", stamped by an authority your computer already trusts.
- **Certificate authority (CA)**: an organisation whose stamp browsers and operating systems trust by default.
- **SNI**: the name of the site you want, written on the outside of the envelope so one server can host many names.
- **TLS termination**: opening the envelope at the front desk and passing the letter on unsealed behind it.
- **Application Load Balancer (the receptionist)**: AWS's front desk that receives every visitor at one public address
  and forwards each to a healthy worker.
- **Listener**: the receptionist's rule book for one door, e.g. "door 443, HTTPS".
- **Listener rule**: one line in that book, e.g. "letters for this host name go to that clipboard".
- **Target group (the clipboard)**: the list of workers (address + port) the receptionist may send visitors to.
- **Health check**: the receptionist knocking on `/health` every few seconds; no good answer, no visitors.
- **HTML 503 from the load balancer**: the receptionist answering in its own words because it can't hand you to one
  of our workers — no healthy target, or (our 30 seconds) its routing for our name still settling.
- **Region**: one AWS city of data centres, ours `us-east-1`.
- **Availability Zone (AZ)**: one building of that city, with its own power and network; a failure in one shouldn't
  take down another.
- **VPC**: a private network AWS gives your account, like a walled town; ours is the default one.
- **Subnet (public / private)**: a street in that town; a public street has a road to the internet gateway, a private
  one doesn't.
- **Internet gateway**: the town gate that connects public streets to the internet.
- **NAT gateway**: a paid booth that lets things on private streets call out without anyone being able to call in.
- **Task network card (ENI)**: the network card Fargate plugs into a street for each task (awsvpc mode); it holds the
  task's private address, its public address if any, and its door list. On the laptop, Docker's porter forwarded
  ports instead.
- **Security group (door list; E8's fence)**: a list stuck to a network card saying who may knock on which door. Ours
  has two on the route: A on the load balancer (checked when 443 is dialled, before TLS), B on the task (at 8080).
- **Public IPv4 charge**: AWS rents each public address at $0.005 an hour, used or not.
- **Infrastructure role**: the hat ECS wears to build the plumbing (load balancer, door lists, scaling, alarm).
- **Task execution role**: the hat the ECS agent wears to set the table before our code runs (pull, secret, logs).
- **Task role**: the hat our running Python wears when it calls AWS.
- **Trust principal**: the machine named on a hat's brim as allowed to wear it (`ecs.amazonaws.com`,
  `ecs-tasks.amazonaws.com`).
- **Credentials endpoint**: a private address inside the task where boto3 picks up the task hat's temporary keys.
- **Secrets Manager (the locker)**: AWS's safe for passwords, opened only by identities allowed to.
- **Secret ARN (the claim ticket)**: the secret's full address; it can be written anywhere because it is not the
  secret.
- **`valueFrom`**: the field in a task definition that says "fill this environment variable from that locker".
- **API key / `x-api-key`**: a shared password written on each request as a header.
- **FastAPI dependency (the key reader)**: a function FastAPI runs before a handler; if it raises, the handler never
  runs. (E1's *bouncer* is the other guard, the `Origin` check on `web`.)
- **Constant-time comparison (`compare_digest`)**: comparing two secrets in a way that takes the same time whether the
  guess is close or far.
- **Timing attack**: guessing a secret by measuring how long wrong answers take.
- **401 vs 403**: "I don't know who you are" vs "I know who you are, and no".
- **Latency budget**: splitting one request's total time into the pieces that spend it.
- **Deadline / fallback**: the reranker's one-second limit, after which retrieve keeps Bedrock's order instead.
- **`Connection: close`**: "hang up after this answer" — so the next request dials, and seals, again.
- **Override file**: a second Compose file that changes a few settings of the first (`docker-compose.cloud.yml`).
- **`${VAR:?message}`**: Compose's "refuse to start unless this variable is set".
- **Runbook**: a step-by-step recipe meant to be followed top to bottom by someone else, later.
- **Fresh shell**: a new terminal that remembers none of the variables an earlier session set.

## Misconceptions to address

1. **"HTTPS means it's encrypted all the way into our code."** The seal ends at the load balancer (INFERRED); the
   last hop is plain HTTP inside the VPC (S04).
2. **"AWS checked the key."** The load balancer checks *where*, never *who*; the 401 is our FastAPI dependency (S05, S10).
2b. **"One URL always gives the same answer."** During a deploy the clipboard holds two workers; from 03:47:01 to
   03:55:26 one of them had no key check (S05).
3. **"A 503 means our program crashed."** An HTML 503 is the receptionist answering itself (our 30 s: routing still
   settling, worker fine); ours is JSON (S06).
4. **"`/health` should be protected like everything else."** Then the receptionist could never see a healthy worker
   (S06).
5. **"`/health` OK means the model works."** It stays OK without the model; read `reranker.loaded` (S06).
6. **"The phone book gives out our container's address."** It gives the receptionist's (S02).
7. **"Our service sat in a private network."** Default VPC, public streets, a public address on the task (INFERRED);
   the door list, not the street, kept strangers off 8080 (S07).
8. **"One role does everything."** Three hats, three wearers, three moments (S08).
9. **"The task role fetched the key."** The execution role injected it before our code ran; the task role is merely
   allowed to (S08).
10. **"The key lives in the image / the JSON / the task definition."** Only a claim ticket does; redeeming it takes
    an identity allowed to open `ac215/*` lockers — the ECS hats, SageMaker's hat, and every teammate's badge (S09).
11. **"Changing the secret updates the running service."** Only new tasks get the new value (INFERRED, S09).
12. **"`==` is fine for comparing keys."** It leaks how close a guess is; `compare_digest` doesn't (S10).
13. **"A wrong body gets a 422 even without a key."** The key reader stands first: 401 (MEASURED, S10). The schema
    itself is still public at `/docs`.
14. **"367 ms was the whole request."** It was the reranker; the trip was ≈ 1,060 ms (S01, S11).
15. **"The cloud is slow because of the network."** The rerank time halved with twice the CPU while the rest stayed
    roughly 150 ms (arithmetic on medians, a rough budget); CPU was the lever (S11).
16. **"Going to the cloud meant rewriting the voice agent."** One address variable and a key (S12).
17. **"`just ui-cloud` still works."** Its far end was deleted on 2026-11-26 (S12).
18. **"A runbook that worked once works for the next person."** Steps edited after their last run have never been
    tested: step 4 has not run since `0d0ce6f` (S13).

---

## SOURCES (every on-screen fact)

Paths relative to the CareOneX repo at `milestone4` @ `b75a300` unless marked (video repo / this brief's folder).
Lines that contain the deployed hostname (`deploy/retrieve/README.md:12`, `docker-compose.cloud.yml:9, 13`,
`src/retrieve/API.md:14`, `README.md:335, 344`) are cited but **always shown masked**.

| On-screen fact | Source | Tag |
| --- | --- | --- |
| API-key deploy timeline 03:46:32 → 03:56:17 UTC; 03:47:01 "read the secret through the task execution role" | `deploy/retrieve/README.md:366-371` | TEAM NOTES |
| `/health` 200 without key; `/retrieve` 401 without; with key reranked 367 and 388 ms; `/rerank` OK | `deploy/retrieve/README.md:373-374` | TEAM NOTES |
| CloudWatch 03:45 bin: the same 2 lookups, 367 and 388 ms, seen from the server's log | `docs/milestone3/monitoring.md:234-237` | TEAM NOTES |
| Test loop prints `rerank_status`, `rerank_latency_ms`; sends no key | `deploy/retrieve/README.md:229-233` | READ IN CODE |
| URL obtained from `ingressPaths[0].endpoint`; `https://` prefix added | `deploy/retrieve/README.md:205-207` | READ IN CODE |
| "service created; Express sets up the load balancer and the URL" 23:04:41; task 23:08:23; registered 23:09:02; steady 23:09:43 | `deploy/retrieve/README.md:214-221` | TEAM NOTES |
| ~30 s of HTML 503 after steady state "while its routing for the new host settled"; then `"loaded": true`, `"threads": 2` | `deploy/retrieve/README.md:223-224` | TEAM NOTES (mechanism INFERRED) |
| Two tasks on the clipboard 03:47:01 → 03:55:26; old code has no key check; 5 % canary for 3 min | `deploy/retrieve/README.md:366-371, 375-376, 383` | TEAM NOTES |
| Exact title "503 Service Temporarily Unavailable" | `deploy/retrieve/README.md:437` | TEAM NOTES |
| Generic URL form `https://<name>.ecs.us-east-1.on.aws/` | `docs/milestone3/team-tasks/2-deployment-ecs-express.md:25` | TEAM NOTES |
| Team diagram: `voice agent (laptop) --HTTPS--> load balancer --> Fargate task` | `docs/milestone3/team-tasks/2-deployment-ecs-express.md:32` | TEAM NOTES |
| uvicorn started with host `0.0.0.0`, a port, no certificate | `src/retrieve/careonex_retrieve/cli.py:27` | READ IN CODE |
| No `ssl_certfile`/`certfile` anywhere in `src/` | `grep -rn` at `b75a300` | MEASURED |
| `PORT` default 8080 | `src/retrieve/careonex_retrieve/config.py:13` | READ IN CODE |
| `healthCheckPath /health`, `containerPort 8080`, three role ARNs, `secrets`, 4096/8192, `X86_64`, 1/1 | `deploy/retrieve/express-service.json:3-9, 20-33` | READ IN CODE |
| `/health` default `/ping` doesn't exist in our API | `deploy/retrieve/README.md:39` | TEAM NOTES |
| ALB ≈ $0.023/h; public IPv4 $0.005 each, one per LB zone + one for the task, ≈ $0.015–0.035/h | `deploy/retrieve/README.md:66-67` | TEAM NOTES |
| 3–7 addresses = 2–6 zones + task | arithmetic on `:67` | MEASURED |
| Default VPC, `networkConfiguration` left out → public subnets | `deploy/retrieve/README.md:17, 50` | TEAM NOTES |
| Default VPC with six public subnets existed; cluster `default` created 11-11 | `docs/milestone3/iam/as-built/README.md:44-47` | TEAM NOTES |
| Teammates can describe VPCs, subnets, SGs, ENIs, LBs but not change them | `TEAM_SETUP.md:724-726` | TEAM NOTES |
| Express builds LB, SGs, scaling, alarms itself under the infrastructure role | `docs/milestone3/iam/as-built/README.md:40, 58` | TEAM NOTES |
| Infrastructure role trust `ecs.amazonaws.com` + `aws:SourceAccount` + `aws:SourceArn` | `docs/milestone3/iam/as-built/roles/AC215-EcsInfrastructureRoleForExpress.trust.json:6-17` | READ IN CODE |
| Infrastructure role's AWS managed policy | `…/AC215-EcsInfrastructureRoleForExpress.managed-policies.txt:1` | READ IN CODE |
| Execution role: `EcrLogin`, `PullCourseImages` (`repository/ac215-*`), `ContainerLogs`, `InjectCourseSecrets` (`secret:ac215/*`) | `…/AC215-EcsTaskExecutionRole.policy.json:5-43` | READ IN CODE |
| Execution and task roles: identical trust, `ecs-tasks.amazonaws.com` + conditions | `…/AC215-EcsTaskExecutionRole.trust.json:6-17`; `diff` with `…/AC215-EcsTaskRole.trust.json` → identical | READ IN CODE; MEASURED |
| Task role: KB `Retrieve`/`GetKnowledgeBase`, approved models incl. Nova Sonic stream, `Rerank`, S3 read `ac215-*`, `AppSecrets`, `PutMetricData` in `CareOneX/*` | `…/AC215-EcsTaskRole.policy.json:5-79` | READ IN CODE |
| Role jobs in the team's words | `deploy/retrieve/README.md:36-38`; `as-built/README.md:38-40` | TEAM NOTES |
| retrieve never calls Secrets Manager itself | `grep -rn secretsmanager src/retrieve` → nothing | MEASURED |
| `boto3.Session(region_name=REGION)`, no profile; STS → account; S3 `config/knowledge-base.json` → KB id; cached | `src/retrieve/careonex_retrieve/config.py:21-24, 27-29, 32-33, 36-46` | READ IN CODE |
| boto3 finds task-role keys via the ECS credentials endpoint | AWS SDK behaviour | INFERRED |
| Startup line `cross-encoder reranker loaded … threads=2 timeout_ms=1000 load_ms=4452` | `deploy/retrieve/README.md:265-266` | TEAM NOTES |
| Model loads before the first request (lifespan) | `src/retrieve/careonex_retrieve/app.py:41-50` | READ IN CODE |
| `/health` body; "ok stays true without the model" | `src/retrieve/careonex_retrieve/app.py:91-99` | READ IN CODE |
| `/`, `/health` without dependency; `/corpus`, `/rerank`, `/retrieve` with `Depends(require_api_key)` | `src/retrieve/careonex_retrieve/app.py:78, 91, 102, 114, 137` | READ IN CODE |
| Keyless: `/health`, `/`, `/docs`, `/openapi.json`; guarded: `/retrieve`, `/rerank`, `/corpus` → 401 | `checks/key_gate.py` (this brief), FastAPI 0.142.2 | MEASURED |
| No key + bad body → 401; key + bad body → 422 | `checks/key_gate.py`; exercise 1 | MEASURED |
| `require_api_key`, `compare_digest`, the 401 body; key check off when unset; startup warning | `src/retrieve/careonex_retrieve/api/auth.py:18-33` | READ IN CODE |
| Docstring "Every endpoint except GET /health" | `src/retrieve/careonex_retrieve/api/auth.py:3` | READ IN CODE (errata) |
| Error body `{"error","message"}`, fixed text, never AWS's | `src/retrieve/careonex_retrieve/api/errors.py:3-4, 24-26` | READ IN CODE |
| JSON 503 `knowledge_base_unavailable` | `src/retrieve/careonex_retrieve/app.py:142-146` | READ IN CODE |
| uvicorn access-log line format `IP:port - "GET /health HTTP/1.1" 200 OK` | local uvicorn 0.54.0 run, 2026-11-30 | MEASURED |
| 14,566 log records scanned, 8 lookups, 24 h | `docs/milestone3/monitoring.md:231-232` | TEAM NOTES |
| ≈ 13 lines a minute over the ≈ 18 h the service existed (14,566 / 1,087 min) | `monitoring.md:231-232` + `deploy/retrieve/README.md:218-219` | MEASURED (arithmetic) |
| "Mostly health checks"; one knocker per load-balancer node | arithmetic + access-log format | INFERRED (A10-b = E10 A15; M5-b, M5-c) |
| Log group retention 30 days | `docs/milestone3/monitoring.md:216` | TEAM NOTES |
| "`/health` stays open because the load balancer calls it without a key" | `src/retrieve/API.md:24` | TEAM NOTES |
| Plan: `compare_digest`, 401, open `/health`; "/health every few seconds, so it must stay cheap" | `docs/milestone3/team-tasks/5-api-docs-tests.md:58-59, 107-111`; commit `87fd0ac` (Conny, 2026-11-11) | TEAM NOTES; READ IN CODE (git) |
| Key check implemented | commit `5eba552` (2026-11-12 03:33:27 UTC; author's local date 11-11; objective 5) | READ IN CODE (git) |
| Who may open `ac215/*` lockers: teammates' SSO permission set, SageMaker role, both ECS roles | `TEAM_SETUP.md:431-434`; `docs/milestone3/iam/as-built/AC215-SageMakerExecutionRole.policy.json:133-136`; `…/roles/AC215-EcsTaskExecutionRole.policy.json:36-43`; `…/roles/AC215-EcsTaskRole.policy.json:63-68` | READ IN CODE |
| `/docs`, `/openapi.json` publish the full request schema without a key | `checks/key_gate.py`, FastAPI 0.142.2 | MEASURED |
| Secret created with `openssl rand -hex 24` inside `$(…)`; ARN suffix; placeholder; "never appears in the task definition"; 02:02 UTC; $0.40/month | `deploy/retrieve/README.md:394-405, 414` | TEAM NOTES |
| `openssl rand -hex 24` = 48 characters | `openssl rand -hex 24 \| tr -d '\n' \| wc -c` | MEASURED |
| `secrets` block added; runbook step 4 gains `${SECRET_ARN}` | commit `0d0ce6f` (2026-11-12 03:45:22 UTC, "Claude") | READ IN CODE (git) |
| Only create 11-11 23:04:41; every later deploy an update through step 8 → step 4 never run since the edit | `deploy/retrieve/README.md:218, 277, 297, 332, 351, 368` | READ IN CODE |
| Step 4 `sed` with `${SECRET_ARN}`; "fills the two placeholders"; step 8 defines `SECRET_ARN`; step 9 creates it | `deploy/retrieve/README.md:184, 188, 277, 397-398` | READ IN CODE |
| Fresh shell → `"valueFrom": ""` | exercise 5 | MEASURED |
| Client sends `x-api-key` from `CAREONEX_RETRIEVE_API_KEY`; `urllib` request | `src/voice/careonex_voice/knowledge/retrieval.py:30-36` | READ IN CODE |
| Request body `query`, `top_k`, `search_mode`, optional `program` | `retrieval.py:77, 86-88` | READ IN CODE |
| "~1.2 s against the 1 s turn target" | `retrieval.py:78-79` | READ IN CODE |
| Any `URLError`/timeout → "could not verify" guidance | `retrieval.py:23-27, 107-109` | READ IN CODE |
| `RETRIEVE_URL` from `CAREONEX_RETRIEVE_URL`; timeout 12 s | `src/voice/careonex_voice/config.py:9-10` | READ IN CODE |
| Header spelling on the wire incl. `Connection: close` | S2 E1 brief (MEASURED there, Python 3.13 urllib) | MEASURED (E1) |
| Live test uses `CAREONEX_API_URL` + `CAREONEX_API_KEY` as a client | `src/retrieve/tests/api/test_live_api.py:14-16`; `docs/testing.md:150-155` | READ IN CODE; TEAM NOTES |
| Five auth unit tests | `src/retrieve/tests/api/test_auth.py:11-34`; `pytest -q` → 5 passed | READ IN CODE; MEASURED |
| Client header tests | `src/voice/tests/test_retrieve_client.py:21-32` | READ IN CODE |
| Integration test wires both names; real uvicorn on a free `127.0.0.1` port; fake Bedrock | `tests/integration/test_voice_to_retrieve.py:33-40`; `tests/integration/conftest.py:10-13, 28-44`; commit `78f1e25` (2026-11-23) | READ IN CODE |
| Two Bedrock searches for a question that names MLTSS (curated search in parallel) | `app-retrieve-pipeline` §4.4 (`retriever.py:287-314, 439-440`); `docs/testing.md:148-149` | READ IN CODE; TEAM NOTES |
| 2 vs 4 vCPU table: 976/1020 ms, 4 of 20, 378 ms, ≈ 1500; 559/639 ms, 0 of 20, 354 ms, ≈ 1060; hyperthreads | `deploy/retrieve/README.md:241-251` | TEAM NOTES |
| "Everything else" 147 ms (4 vCPU), 146 ms (2 vCPU) | arithmetic on `:243-244` | MEASURED |
| Rerank deadline 1000 ms → fallback | `deploy/retrieve/README.md:239-240` | TEAM NOTES |
| Local `web` env: `CAREONEX_RETRIEVE_URL: http://retrieve:8080` | `docker-compose.yml:145`; `docker compose config` | READ IN CODE; MEASURED |
| Cloud override: URL default (masked) + required key; header comment with the `$(…)` export | `docker-compose.cloud.yml:1-14` | READ IN CODE |
| Compose refuses without the key; with key + placeholder URL, `web` gets two variables | `docker compose … config` (Compose v5.7.1), 2026-11-30 | MEASURED |
| Override born | commit `49e96d7` (2026-11-12 03:48 UTC, "Claude") | READ IN CODE (git) |
| `ui-cloud`, `smoke-cloud` recipes (`--no-deps`) | `justfile:65-71` | READ IN CODE |
| Teardown 2026-11-26; M5 recreates; "fail to connect" | `docs/milestone4/design.md:245-250`; `README.md:186-189`; `docs/testing.md:166` | TEAM NOTES |
| `/api/status` probes `parsed.port or 80`; page text "Knowledge search offline" | `src/web/server.py:51-74`; `src/web/static/app.js:265`; born `9b258df` (2026-10-20 00:53 UTC) | READ IN CODE |
| `urlparse('https://…').port` is `None` → 80 | exercise 6 | MEASURED |
| `API.md` still "draft on branch m3/api" and live AWS test "Pending" | `src/retrieve/API.md:6-7, 318` | READ IN CODE |
| Laptop fence `127.0.0.1:8080:8080` and its comment | `docker-compose.yml:101-104`; commit `49d9253` (Conny, 2026-11-23) | READ IN CODE |
| M3 objective 2 owner Conny; objective 5 owner Helen | `docs/milestone3/team-tasks/README.md:20, 23` | TEAM NOTES |
| Course chapters L10 03:05/13:19/17:46; L14 12:44/15:13/28:53; L16 01:08/03:45/06:56; L18 11:16/27:55; L20 09:44; L22 21:57; L23 21:53 | video repo `videos/ac215-l1{0,4,6,8}-*/output/chapters.txt`, `videos/ac215-l2{0,2,3}-*/output/chapters.txt` | TEAM NOTES (video) |

---

## Errata to state (kindly, with the fix)

1. **Runbook step 4 uses `SECRET_ARN` before it is defined** (`deploy/retrieve/README.md:184` vs `:277`, `:397`). In a
   fresh shell the request gets `"valueFrom": ""` (MEASURED). Latent, never exercised: step 4 has not run since
   `0d0ce6f` added the substitution (the only create was 4.5 h earlier; later deploys went through step 8). Fix: add `SECRET_ARN=$(aws secretsmanager
   describe-secret --secret-id ac215/retrieve-api-key --query ARN --output text)` to "Before you start" or to step 4.
2. **Runbook step 6 tests without the key** (`:229-233`). After step 9 every call is a 401 and the one-liner raises
   `KeyError: 'rerank_status'`. Fix: add `-H "x-api-key: $CAREONEX_API_KEY"` (loaded as in `:409`).
3. **"fills the two placeholders"** (`:188`): there are three (`<TEAM_ACCOUNT_ID>`, `<IMAGE_TAG>`,
   `<API_KEY_SECRET_ARN>`). And `:52` still lists `secrets` under "Left out on purpose" though `express-service.json:20-25`
   has it. Fix: update both lines.
4. **The deleted host as a default** in `docker-compose.cloud.yml:9, 13`, and as text in `src/retrieve/API.md:14`,
   `deploy/retrieve/README.md:12` and `README.md:335, 344` (never shown). Fix for M5: no default
   (`${CAREONEX_RETRIEVE_CLOUD_URL:?…}`), and the URL in the team chat, not the repository.
5. **`/api/status` probes port 80 for an `https` URL** (`src/web/server.py:61`; INFERRED bug). Fix: `parsed.port or
   (443 if parsed.scheme == "https" else 80)`.
6. **`api/auth.py:3`** says "every endpoint except GET /health"; `/`, `/docs` and `/openapi.json` are keyless too
   (MEASURED; harmless, none calls AWS — but note `/docs` and `/openapi.json` publish the full request schema, so the
   401-before-422 order hides only validation feedback, not the format). Fix: "every endpoint that reads data".
7. **`src/retrieve/API.md:6-7, 318`**: still a "draft on branch m3/api", and the AWS live test "Pending … once Conny
   redeploys" — never closed before the teardown. Fix: mark "not run against AWS; M5".
8. **`app.py:139`'s comment** lists the 422 before the key check; the key is checked first (MEASURED). Fix: "checked
   the API key (401) and validated req (422)".

## Costs and teardown

| Thing in this episode | Bills | Status (2026-11-30) |
| --- | --- | --- |
| Load balancer (≈ $0.023/h) + public IPv4 (3–7 × $0.005/h) + Fargate 4 vCPU/8 GB (≈ $0.197/h) | by the hour while it exists, idle included | deleted 2026-11-26 (TEAM NOTES) |
| Secret `ac215/retrieve-api-key` | ≈ $0.40/month | INFERRED still exists (the teardown step does not delete it); E5-a settles; E10 counts it |
| Log group (30-day retention) | storage per GB, tiny | its events expire 30 days after they were written (the last ones around 2026-12-26); the group itself stays, empty, unless the service deletion removed it (INFERRED; A10-a settles) |
| ECR images | ≈ $0.05/month (`deploy/retrieve/README.md:75`) | kept on purpose (`README.md:425-426`); E8 |
| Exercises 1–6 | free | no AWS |
| Exercise 7, A10, E5-a | free | read-only |
| M5-a … M5-e | free themselves, but only while a ≈ $6/day service exists | at the M5 recreate only |

## Things never to do (on screen)

Series list (season plan "Never on screen") plus, for this episode:
- The deployed hostname, in any form: not in a terminal, a JSON body, a code panel, a `dig` answer or a certificate
  subject. Always `<SERVICE_URL>`; the generic pattern `<name>.ecs.us-east-1.on.aws` is fine.
- Any key value, even a fake that looks real. Key glyph with dots; re-enactments use `practice-not-real`.
- A secret ARN, a role ARN, a load-balancer or target-group ARN with digits: always `<TEAM_ACCOUNT_ID>` and the
  repo's own placeholders.
- Public IP addresses, real or made-up-but-plausible; private ones only as `172.31.x.x`.
- Log-stream names (task ids), security-group ids, ENI ids.
- `get-secret-value` run on screen, even inside `$(…)`, and no terminal or prompt that implies someone typed it; the
  runbook's `:409` line and `docker-compose.cloud.yml:4-5`'s comment may be quoted as text in a `code_panel()`, never run.
- A console screenshot of ECS, ELB, VPC or Secrets Manager: always schematic illustrations.
- "Reranked in 367 ms" said as if it were the whole request.
- The PURPLE tags dropped for a cleaner frame: TLS termination, the door lists, the public task address and the
  certificate stay INFERRED until M5 captures replace them.

## Notes for script and scene authors

- **Order of reveal matters.** Don't name the hats in Part 1: the receptionist and the door lists "were built by
  Express" (a silhouette) until S08 shows the infrastructure hat doing it.
- **Callbacks, not re-teaching.** E1 owns the HTTP envelope, status codes and the HTML-503 rule of thumb; E5 owns
  PassRole and the confused deputy; E8 owns `express-service.json`, the birth, the canary and Fargate sizes. One
  sentence and a "see E*n*" chip each.
- **Numbers spoken in words**, digits on screen; never read a hash or an ARN aloud; say "x-api-key" as "the x API key
  header".
- **The 401 terminal** in S10 is a re-enactment on Conny's laptop (mock mode, practice key); label it "re-enacted
  locally, 2026-11-30" so nobody mistakes it for the deployed service.
- **Authorship**: the deploy commits are "Claude"; the plan lines are Conny's (`87fd0ac`); the key check is the
  objective-5 commit (`5eba552`, 2026-11-12 03:33 UTC, owner Helen per `docs/milestone3/team-tasks/README.md:23`; the git author name is
  not shown). Say "the plan you wrote asked for it; the objective-5 commit built it".
- **All times are UTC**, commit dates included (`TZ=UTC git log`); authors' local dates differ (`5eba552` is 11-11
  in its author's zone, 11-12 03:33 UTC).
- **On-screen labels are plain words.** Capture ids (A10-b, M5-a … M5-e), the digests' section codes and other
  episodes' visual ids stay in these tables; a PURPLE tag on screen shows the settling *command* ("settle at M5:
  describe-listeners"), and cross-references say "E4", "E5", "E8".
- **Season names** (to be confirmed in SEASON2's "Season-wide devices"): URL = street sign, DNS = phone book, ALB =
  receptionist, security group = door list (E8's fence), `Origin` check on `web` = bouncer (E1), API-key check on
  retrieve = key reader (E1, E4, E9).
- **The milestone ribbon** stays on 11-11/11-12 (M3) through S11, jumps to 11-26 (teardown) in S12, and to "M5" in S13.

## Open questions

1. **Does TLS really end at the load balancer, and with which certificate?** Settle at the M5 recreate: M5-a, M5-b.
2. **Is there a door 80 on the load balancer** (a redirect, or nothing)? Decides whether `/api/status` was really wrong
   in `just ui-cloud`. M5-b.
3. **What exactly are the two door lists?** M5-e. If the task's list allows 8080 from anywhere, S07's ponder answer
   changes to "only the key protected it" — re-check before the final render.
4. **Did the task have a public address?** M5-d.
5. **How often does the receptionist knock, and how many knocks make "healthy"?** M5-b's health-check fields; A10-b's
   count gives the rate today.
6. **Did deleting the Express service keep the log group?** A10-a. If it is gone, S06 and exercise 7 use TEAM NOTES
   only.
7. **Is a shared load balancer behind Express** (several services routed by host name)? The runbook's "routing for
   the new host" hints at host rules; M5-b's `describe-rules` settles it.
8. **Who typed the deploy commands** (Conny or her agent session)? Only Conny can say; it changes the "whoever ran
   `just ui-cloud`" label in S09/S10 (S13 no longer depends on it: step 4's bug is latent either way).
9. **Was the live test ever run against AWS?** `API.md:318` says pending; ask the team before the final render.
10. **Rotation**: if the key is rotated at M5, does the team want the episode to show "new task needed" as fact? Check
    AWS's ECS secrets documentation and change the INFERRED tag if confirmed.
