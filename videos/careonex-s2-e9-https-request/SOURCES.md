# SOURCES · CareOneX S2 E9 · To the cloud II: one HTTPS request

Every on-screen fact rests on one of the lines below. Paths are relative to the CareOneX repo at
`milestone4` @ `b75a300` (2026-11-28) unless marked. Tags as on screen:

- **TEAM NOTES**: the team's own runbook, docs or monitoring notes.
- **READ IN CODE**: read in source, config or git history.
- **MEASURED**: re-run offline on 2026-11-30 (`checks/key_gate.py`, `docker compose config`, practice key, no AWS).
- **INFERRED**: reasoned, not observed. Shown with a PURPLE tag and the M5 capture that settles it.

The service was deleted on 2026-11-26, so every cloud frame is an illustration. The deployed hostname is
always masked as `<SERVICE_URL>` or `<name>.ecs.us-east-1.on.aws`, the account id as `<TEAM_ACCOUNT_ID>`,
and keys as dots or `practice-not-real`. Lines that contain the real hostname (`deploy/retrieve/README.md:12`,
`docker-compose.cloud.yml:9, 13`, `src/retrieve/API.md:14`, `README.md:335, 344`) are cited but never shown.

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

## Errata stated in the episode (with the fix)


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

