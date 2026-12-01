# SOURCES · CareOneX S2 E0 (the map of CareOneX)

Every on-screen fact and what it rests on, condensed from BRIEF.md ("SOURCES" and "Costs and teardown").
Repository: `<owner>/AC215_CareOneX`, `milestone4` at `b75a300` (2026-11-28) unless stated. Evidence tags as shown
on screen: READ IN CODE, TEAM NOTES, MEASURED, INFERRED, CAPTURED LIVE.

No live capture (brief's "Needs a live capture" table: L-H1, L6, L3, L2, A1, A7, A8, G1) was run for this cut, so
nothing in the video carries the CAPTURED LIVE tag except the legend card that explains it. The `just demo`
timing is said as "a few minutes the first time, after that, seconds" and tagged INFERRED (capture L6 pending).

Privacy: the account id, the old service hostname (`<SERVICE_URL>`, `<name>.ecs.us-east-1.on.aws`), Knowledge Base
and data source ids, keys and e-mail addresses appear nowhere; placeholders are used instead.

## On-screen facts

| On-screen fact | Source (`b75a300` unless stated) | Tag |
| --- | --- | --- |
| README prints a base URL and "stays up until Milestone 3 is graded" | `README.md:335, 344, 351` (shown as `<SERVICE_URL>`) | READ IN CODE |
| `just ui-cloud` = `web` against the cloud URL, no local retrieve | `justfile:65-67`; `docker-compose.cloud.yml:1-14` | READ IN CODE |
| Without the key, Compose refuses ("export CAREONEX_RETRIEVE_API_KEY first") | `docker-compose.cloud.yml:10,14` | READ IN CODE (L-H1 → MEASURED) |
| "from then on they fail to connect" | `README.md:186-188` | READ IN CODE |
| ECS service deleted 2026-11-26 | `docs/testing.md:166`; `docs/milestone4/design.md:247-248` | TEAM NOTES (A7 → CAPTURED LIVE) |
| Deployed 2026-11-11 23:04 UTC; 4 vCPU, 8 GB, X86_64, one task | `deploy/retrieve/README.md:13, 16`; `deploy/retrieve/express-service.json:27-33` | TEAM NOTES; READ IN CODE |
| ≈ $5.6–6.1 per day at 4 vCPU | `deploy/retrieve/README.md:69-72` | TEAM NOTES |
| ≈ $79–92 ("about $80–90") total for 11-11 → 11-26 | 14.0–15.0 days × $5.64–6.12 (`deploy/retrieve/README.md:64-72`; E8 `checks/e8_facts.sh`), first ≈ 19 min at 2 vCPU (`:16`) | MEASURED arithmetic, INFERRED hours (settle: Cost Explorer) |
| `just demo` command | `justfile:25-29` | READ IN CODE |
| Badge "Mock mode · no AWS" | `src/web/index.html:23` | READ IN CODE |
| Mock override clears `~/.aws` mounts; `CAREONEX_MOCK=1`; fake voice provider | `docker-compose.mock.yml:1-21` | READ IN CODE |
| Time from `just demo` to healthy | capture L6 | (pending) |
| October: JACC question via CLI, `--top-k 3`, 3 passages, 1,193 ms, recorded 10-21 01:50 UTC (on screen: 10-20 evening, ET) at `57ec684` | `docs/milestone2/sample-run/README.md:3-4, 13` | TEAM NOTES |
| October envelope has no `rerank_*` keys; has `planning_latency_ms`, `parent_fetch_latency_ms`, `expansion_status` (absent from today's mock answer) | `docs/milestone2/sample-run/retrieve-output.json` (key list read with the KB id suppressed); `mock.search(...)` keys | MEASURED |
| `latency_ms` is the search only; rerank time is separate | `src/retrieve/careonex_retrieve/retriever.py:66` | READ IN CODE |
| CLI, HTTP route and mock all return `RetrievalResult.as_dict()` | `src/retrieve/careonex_retrieve/cli.py:34-36`; `app.py:141, 153-158`; `retriever.py:68-69`; `mock.py:1-4` | READ IN CODE |
| 11-11: MLTSS body, `x-api-key`, `latency_ms` 412, `rerank_score` 3.90, `rerank_status` "used", `rerank_latency_ms` 545 | `src/retrieve/API.md:197-243` | TEAM NOTES |
| Mock: `knowledge_base_id` "mock", `rerank_status` "not_requested", 5 passages, top = MLTSS curated summary with $2,982, score 0.733 | `mock.search(...)` run offline (`src/retrieve/careonex_retrieve/mock.py:32-54`; routed by `app.py:140-141`) | MEASURED |
| 14 bundled passages | `src/retrieve/careonex_retrieve/mock_corpus.json` (`passages` length) | MEASURED |
| "a real RetrievalResult … only the ranking differs" | `src/retrieve/careonex_retrieve/mock.py:1-4` | READ IN CODE |
| Mock mode born 11-23 (Conny) | `git cabdaab` | READ IN CODE |
| What the app does (family, approved documents, callback request) | `docs/milestone4/design.md:7-13` | TEAM NOTES |
| 25 catalog rows | `wc -l src/data/catalog/ragfile_list.csv` − 1 | MEASURED |
| Account side done 09-29; Nova 2 Sonic only | `TEAM_SETUP.md:5, 7` | TEAM NOTES |
| Staircase 10-03, 10-20, 11-04, 11-11 and the declined FullAccess | `TEAM_SETUP.md:24, 28, 44-56`; `git 29cd412` (authored 2026-10-19 21:36 −0400, i.e. 10-20 UTC), `e8863d1`, `8f742a8` | TEAM NOTES; READ IN CODE git |
| First commit 10-04, 7,903 lines added at once | `git c7aa75f` (`git show --stat`) | READ IN CODE; "written before git" INFERRED |
| 10-19 burst: `src/` layout, `src/web`, first CI, repo rename | `git 87b87f0`, `804cb13`, `57575f1` | READ IN CODE git |
| Nova 2.5 default since 10-20 | `src/voice/careonex_voice/providers/nova_sonic/config.py:6-8` (the 10-20 date); `git a86e1ec` (authored 2026-10-19 22:13 −0400) | READ IN CODE |
| M4 layer dates (`ruff.toml`, profiles, `127.0.0.1`, mock, `ci.yml`, `design.md`, tip) | `git db41fc8`, `3fa3d40`, `49d9253`, `cabdaab`, `efe1057`, `5e3e77e`…`1a8b59b`, `b75a300` | READ IN CODE git |
| `3fa3d40`, `49d9253`, `cabdaab`, `efe1057` authored by Conny's account | `git log -1 --format='%h %an %s'` on each | MEASURED |
| Inner arrows: browser ⇄ `web` over `/ws/voice`; `web` → `retrieve` `POST /retrieve` at `http://retrieve:8080` | `src/web/server.py`, `src/web/static/app.js`; `src/voice/careonex_voice/knowledge/retrieval.py`; `docker-compose.yml` (`web` environment) | READ IN CODE |
| 9 Compose services (2 app, 6 pipeline jobs, 1 smoke), 8 images, `just up` starts 2 | `docker compose --profile pipeline --profile smoke config --services`; `docs/milestone4/ci/README.md:23`; `justfile:15` | MEASURED; TEAM NOTES; READ IN CODE |
| Three SageMaker Pipelines executions on 11-11 (11.5 min; 2 min 40 s cached rerun) | `docs/milestone3/pipeline.md:255-262` | TEAM NOTES |
| M4 deliverables (five asks) and status | `docs/milestone4/team-tasks/README.md:20-27`; `SEASON2.md` "What we hand in" | TEAM NOTES |
| First CI run: 7 system tests; at `b75a300`: 11 (10 functions) | `docs/milestone4/ci/README.md:24`; `docs/testing.md:44`; `git 2ca6cd4` | TEAM NOTES; READ IN CODE git |
| M5: whole app in the cloud, deploy on merge | `docs/milestone4/design.md:767-772` | TEAM NOTES |
| Two ports on 127.0.0.1 | `docker-compose.yml:101-104, 155` | READ IN CODE |
| Plain `docker compose up` = `retrieve`, `web` | `docker compose config --services` | MEASURED |
| Voice agent inside `web` | `README.md:126-127` | READ IN CODE |
| `web → Nova` (bedrock-runtime) | `src/voice/careonex_voice/providers/nova_sonic/session.py:63` | READ IN CODE |
| `retrieve → KB` (bedrock-agent-runtime), `→ S3` (KB id), `→ STS` (account id) | `src/retrieve/careonex_retrieve/app.py:61, 66`; `config.py:26-46` | READ IN CODE |
| `just up` checks the sign-in with STS | `justfile:13-15` | READ IN CODE |
| Masked ARN `…:role/AC215-EcsTaskRole` | `deploy/retrieve/express-service.json:5` | READ IN CODE |
| CI: no job has AWS credentials | `.github/workflows/ci.yml:1-3` | READ IN CODE |
| 14 checks, 3 min 20 s, first run 11-26 | `docs/milestone4/ci/README.md:3-24` | TEAM NOTES (G1 → CAPTURED LIVE) |
| `deploy/` holds only `retrieve/` and `monitoring/` | `ls deploy` | MEASURED |
| SageMaker job: 319 billable s, ≈ $0.07 | `docs/milestone3/training-run.md:13-17` | TEAM NOTES |
| 21,154 code lines, 12,331 test lines (incl. `tests/` 578), per-folder numbers | `git ls-files` count (rule in S06) | MEASURED |
| ≈ 6,000 lines (5,971) / ≈ 28 % on the live path, an upper bound | 835 + 3,403 + 1,733 (retrieve production, `app-retrieve-pipeline` §2); same number as E2 and `SEASON2.md` | MEASURED (sum) / INFERRED (assignment) |
| retrieve 55 / 27 / 18 % | `app-retrieve-pipeline` §2 | MEASURED (digest) |
| No Kubernetes, no Terraform/Pulumi | `git grep -I -i -c -E 'kubernetes|kubectl|\beks\b|\bhelm\b'` → no output, exit 1 | MEASURED |
| Then-vs-now pills 1–3 (on screen) | `git 804cb13`, `49d9253`; `config.py:6-8` | READ IN CODE |
| Other drift (description only): repo rename, `services/` → `src/`, module renames, `feedback` → `baseline`, 20 → 25 catalog rows | `git 57575f1`, `87b87f0`, `f830a56`, `7cc369a`; `retrieval.py:78-82`; catalog count | READ IN CODE / MEASURED |
| Season 1 E0 stale scenes | `explainer_videos/videos/careonex-e0-commands/script.md` (S02, S11) and `video-conventions` §c.2 | TEAM NOTES (video) |
| M3 due 11-12; M4 due 12-01 22:00 ET | `docs/milestone3/team-tasks/README.md:3`; `docs/milestone4/team-tasks/README.md:3` | TEAM NOTES |
| "Milestone 4 is about the whole application on a laptop…" | `docs/milestone4/team-tasks/README.md:6-9` | TEAM NOTES |
| Arcs, tracks and their lengths | `SEASON2.md` "Episodes" | TEAM NOTES (video) |


## Costs (GOLD tags)

| Thing in this episode | Cost (GOLD tag) | State on 2026-11-30 |
| --- | --- | --- |
| ECS Express service `ac215-retrieve` (Fargate 4 vCPU / 8 GB + load balancer + public IPv4) | ≈ $5.6–6.1/day while it existed (`deploy/retrieve/README.md:69-72`); ≈ $79–92 (say "about $80–90") for 11-11 → 11-26 (INFERRED hours: 14.0–15.0 days × the runbook rate, E8 `checks/e8_facts.sh`; settle with Cost Explorer for ECS/ELB/VPC 11-11 → 11-26) | deleted 11-26 (TEAM NOTES); confirm with exercise 8 / capture A7 |
| One SageMaker training job | ≈ $0.07 (319 s on `ml.g4dn.xlarge`, `docs/milestone3/training-run.md:16-17`) | finished 11-12 |
| `just up` (Nova minutes, KB searches) | cents per call session | only while running |
| `just demo`, CI | $0 AWS | — |
| Leftovers that still bill a little | ECR images ≈ $0.05/month, secrets $0.40/month each, alarms ≈ $0.30/month (`aws-account` §8.4, INFERRED totals ≈ $1–2/month) | E10 covers them; E0 shows only "≈ $1–2/month left" as an INFERRED tag |

