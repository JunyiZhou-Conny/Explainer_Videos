# SOURCES · CareOneX S2 E10 — Watched and billed

What each on-screen fact rests on. Copied from the fact-checked brief (`BRIEF.md`, section "SOURCES"), which is the
authority; the scene files only draw what is listed here.

Tags: **READ IN CODE** (read in the CareOneX repo at `milestone4` @ `b75a300`, 2026-11-28), **TEAM NOTES** (written in
the team's docs/runbooks), **MEASURED** (reproduced offline 2026-11-30 by `checks/e10_facts.sh`: read-only, no AWS, no
network), **INFERRED** (reasoned, not observed; the open question that would settle it is named in the brief, e.g. A15).

Privacy: the service was deleted on 11-26, so every CloudWatch, Billing and Cost Explorer view in the video is a
schematic **illustration**, never a capture. The account id, topic and budget ARNs, the service hostname, e-mail
addresses and Knowledge Base ids are shown only as placeholders (`<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>`,
`<name>.ecs.us-east-1.on.aws`, `<KB_ID>`). Teammates appear by first name only.

Paths are in the CareOneX repo at `milestone4` @ `b75a300` unless marked (video) for the Explainer_Videos repo.

| # | On-screen fact | Source | Tag |
| --- | --- | --- | --- |
| 1 | `/health` stays `ok` without the model | `src/retrieve/careonex_retrieve/app.py:91-99` (line 96 comment) | READ IN CODE |
| 2 | 1,000 ms default deadline | `src/retrieve/careonex_retrieve/cross_encoder_reranker.py:33` | READ IN CODE |
| 3 | `TimeoutError("over N ms")`; reasons `model_not_loaded: …`, `timeout: …`, `scoring_failed: …` | `cross_encoder_reranker.py:73`, `:86-94` | READ IN CODE |
| 4 | Fallback keeps Bedrock's order, never raises | `cross_encoder_reranker.py:97-109`; `retriever.py:540-543` | READ IN CODE |
| 5 | Three questions: answered / answered well / trained well | `docs/milestone3/monitoring.md:9-16` | TEAM NOTES |
| 6 | Owner Caroline; M3 objective 4; README objective row | `docs/milestone3/monitoring.md:3`; `README.md:241` | TEAM NOTES |
| 7 | Part A commit `9ff2c97` 11-12 00:02 UTC; Part B results `564a129` 11-12 17:22 UTC | `git log --all -- telemetry.py deploy/monitoring docs/milestone3/monitoring.md` | MEASURED |
| 8 | What-we-monitor table, retention 30 days / 15 months / forever | `docs/milestone3/monitoring.md:20-28` | TEAM NOTES |
| 9 | The human log line format and `query[:80]`; `telemetry.emit(result)` last | `src/retrieve/careonex_retrieve/retriever.py:633-639` | READ IN CODE |
| 10 | logging format `%(levelname)s %(name)s: %(message)s`; uvicorn `log_level="info"` | `src/retrieve/careonex_retrieve/cli.py:214`, `:24-27` | READ IN CODE |
| 11 | basicConfig → stderr; uvicorn access → stdout, default → stderr | Python stdlib; uvicorn 0.54.0 `LOGGING_CONFIG` (`checks/e10_facts.sh`) | MEASURED |
| 12 | Both streams in one log group / stream | AWS awslogs behaviour | INFERRED (A15) |
| 13 | `PYTHONUNBUFFERED=1`; entrypoint `careonex-retrieve serve` | `src/retrieve/Dockerfile:4`, `:21-22` | READ IN CODE |
| 14 | 14,566 records, 8 lookups in 24 h; the three bins (590/612; 367/388; 325/419) | `docs/milestone3/monitoring.md:231-242` | TEAM NOTES |
| 15 | Other lines are mostly health checks / access lines | reasoning from uvicorn access logging + ALB health checks | INFERRED (A15) |
| 16 | Question's first 80 chars kept, documented | `docs/milestone3/monitoring.md:45-47` | TEAM NOTES |
| 17 | The 11-12 lookup: 442 ms, cross_encoder, used, 419 ms, 3 passages | `docs/milestone3/screenshots/deployed-service-curl.png` (never shown: hostname); monitoring digest §9 | TEAM NOTES (image read by the digest author) |
| 18 | EMF record JSON for that lookup; 497 bytes; the late record | `telemetry.emf_record` run offline (`checks/e10_facts.sh`) | MEASURED |
| 19 | Docstring: no permission, no library; privacy rule | `src/retrieve/careonex_retrieve/telemetry.py:1-9` | READ IN CODE |
| 20 | `ENV`, `NAMESPACE`, four metrics with units | `telemetry.py:21-28` | READ IN CODE |
| 21 | On only for `"1"` (after `.strip()`) | `telemetry.py:31-32`; `src/retrieve/tests/test_telemetry.py:62-65`; MEASURED (`"true"` → 0 lines) | READ IN CODE + MEASURED |
| 22 | `emf_record` fields incl. non-metric `RerankStatus`, `RerankError`, `Passages` | `telemetry.py:35-52` (comment `:48`) | READ IN CODE |
| 23 | `print`, not logging; never breaks a lookup | `telemetry.py:55-63` | READ IN CODE |
| 24 | Every metric/dimension must also be top-level "or CloudWatch drops it" | `test_telemetry.py:33-35` | READ IN CODE |
| 25 | The test question never appears | `test_telemetry.py:9`, `:77-82` | READ IN CODE |
| 26 | 9 telemetry tests pass | `uv run … pytest -q tests/test_telemetry.py` (venv outside the repo) | MEASURED |
| 27 | `CAREONEX_EMF=1` only in the deployed service | `deploy/retrieve/express-service.json:15-18`; `git grep` | READ IN CODE + MEASURED |
| 28 | CloudWatch extracts EMF (mechanism) | AWS EMF documentation; team: "within two minutes all four metrics were in CloudWatch" `deploy/retrieve/README.md:356-357` | INFERRED + TEAM NOTES |
| 29 | Metrics build deployed 03:08:21 → 03:18:53 UTC 11-12 | `deploy/retrieve/README.md:342-354` | TEAM NOTES |
| 30 | Failed lookup → 502, no EMF | `app.py:152-158` | READ IN CODE |
| 31 | `/rerank` and mock mode never call `retrieve()` | `app.py:114-135`, `:140-141` | READ IN CODE |
| 32 | Mock + EMF override resolves to `CAREONEX_EMF: "1"`, `CAREONEX_MOCK: "1"` | `docker compose config` (`checks/e10_facts.sh`) | MEASURED |
| 33 | SearchLatency = main search + fusion; curated search joined after rerank | `retriever.py:438-440`, `:530`, `:539-552`, `:555-557` | READ IN CODE |
| 34 | Two Bedrock searches when a program is named | `tests/integration/test_bridge_to_retrieve.py:88-91` | READ IN CODE |
| 35 | Twin: `METRIC name=value` + regex | `src/reranker/careonex_reranker/metrics.py:102-118` | READ IN CODE |
| 36 | Dashboard layout, titles, stats, annotations, placeholders | `deploy/monitoring/dashboard.json:1-93`; 8 metric widgets (`grep -c`) | READ IN CODE + MEASURED |
| 37 | Text box markdown | `dashboard.json:8` | READ IN CODE |
| 38 | `sed` placeholders then `put-dashboard` | `docs/milestone3/monitoring.md:172-174` | TEAM NOTES |
| 39 | "What a problem looks like" per panel | `docs/milestone3/monitoring.md:60-69` | TEAM NOTES |
| 40 | The traced 11-12 shapes | `docs/milestone3/screenshots/cloudwatch-dashboard.png` (no ids; looked at 2026-11-30) | MEASURED (by eye), drawn as `illustration` |
| 41 | 95/5 → 435 ms; 90/10 → 570, p95 3,000; 94/6 → 462, p95 3,000; 96/4 → 408, p95 300; 3 dots 571 / 590 / 612 → p95 612 | `docs/milestone3/monitoring.md:71-72`, `:236`; `deploy/retrieve/README.md:356`; arithmetic | TEAM NOTES + MEASURED |
| 42 | `"..."` means "same as previous" in dashboard JSON | CloudWatch dashboard body format | INFERRED |
| 43 | The three alarm rules, `notBreaching`, topic ARN form | `deploy/monitoring/alarms.sh:12-49`; `DRY_RUN` output | READ IN CODE + MEASURED |
| 44 | 800 = warning before the 1,000 ms deadline | `alarms.sh:43-45`; `dashboard.json:26-29` | READ IN CODE |
| 45 | 165 ms median / 278 max (31 lookups, MacBook); 426 / 581 ms Docker | `docs/milestone3/monitoring.md:204-210` | TEAM NOTES |
| 46 | 2 vCPU: 976 ms median, 1,020 slowest, 4 of 20 fell back; 4 vCPU: 559 ms, 0 of 20 | `deploy/retrieve/README.md:241-248` | TEAM NOTES |
| 47 | Missing model → fallback with ~0 ms rerank time | `cross_encoder_reranker.py:66-67` (`RerankerUnavailable` before any scoring) | READ IN CODE (timing INFERRED) |
| 48 | Test alarm 03:00:22 → OK 03:01:33; 1 published, 1 delivered, 0 failed; confirmed | `docs/milestone3/monitoring.md:227-230` | TEAM NOTES |
| 49 | "Confirm the e-mail AWS sends, or nothing is delivered" | `docs/milestone3/monitoring.md:171-176` | TEAM NOTES |
| 50 | RollbackAlarm rule; rollback at 00:25 UTC; retry 00:33 | `deploy/retrieve/README.md:381-390` | TEAM NOTES |
| 51 | "Express Mode also creates its own 5xx alarm … ours is the one that notifies people" | `docs/milestone3/monitoring.md:85-86` | TEAM NOTES |
| 52 | HTML 503 from the load balancer for ~30 s after steady state | `deploy/retrieve/README.md:223-224`, `:437` | TEAM NOTES |
| 53 | ALB-generated 5xx not watched | `alarms.sh:29` uses only `HTTPCode_Target_5XX_Count` | READ IN CODE + INFERRED |
| 54 | Voice log line avoids the question | `src/voice/careonex_voice/knowledge/retrieval.py:102-106` | READ IN CODE |
| 55 | Bridge failures printed locally | `src/web/server.py:152-180`, `:318` | READ IN CODE |
| 56 | M4 runs on a laptop; ECS torn down 11-26 "because it bills by the hour"; M5 recreates | `docs/milestone4/design.md:243-249` | TEAM NOTES |
| 57 | CloudWatch row in the M4 design doc | `docs/milestone4/design.md:208`, `:267` | TEAM NOTES |
| 58 | Quality evaluated offline | `docs/milestone4/team-tasks/5-integration-system-tests.md:642` | TEAM NOTES |
| 59 | Nova pricing: 25 tokens/s, $3/M in, $12/M out, silence billed; $0.06–0.08 per 5 min; $0.70–0.80 per hour | `TEAM_SETUP.md:657-668` | TEAM NOTES |
| 60 | The arithmetic $0.0225 + $0.036 | `checks/e10_facts.sh` | MEASURED |
| 61 | Nova default is 2.5; pricing written for Nova 2 | `src/voice/careonex_voice/providers/nova_sonic/config.py:8`; `TEAM_SETUP.md:659` | READ IN CODE + INFERRED |
| 62 | KB query "a fraction of a cent"; 20 lookups "a few cents at most" | `src/retrieve/API.md:55-57`; `deploy/retrieve/README.md:236` | TEAM NOTES |
| 63 | `127.0.0.1` port and "spend Bedrock money" | `docker-compose.yml:101-104` | READ IN CODE |
| 64 | Graded job: `ml.g4dn.xlarge`, $0.736/h, 319 s, ~$0.07; $0.0652 | `docs/milestone3/training-run.md:16-17`; arithmetic | TEAM NOTES + MEASURED |
| 65 | Failed 11-04 job: 1,335 billed GPU seconds; ≈ $0.52 at the g5 rate | `docs/milestone3/monitoring.md:128-136`; `TEAM_SETUP.md:655` ($1.41/h) | TEAM NOTES + MEASURED (+ INFERRED rate) |
| 66 | Per-hour receipt; doesn't scale to zero; per-day and per-30-day rows | `deploy/retrieve/README.md:57-73` | TEAM NOTES |
| 67 | $0.235–0.255/h; $5.64–6.12/day; $3.29–3.77/day; $2.93/day | arithmetic on #66 | MEASURED |
| 68 | One idle week $39.48–42.84; 605–657× the job | arithmetic | MEASURED |
| 69 | Running 11-11 23:04 UTC; resized to 4 vCPU at 23:23 (new task 23:23:52), old 2 vCPU task stopped 23:32:05; deleted 11-26 | `deploy/retrieve/README.md:13`, `:16`, `:216-221`, `:294-302`; `docs/milestone4/design.md:248` | TEAM NOTES |
| 70 | ≈ $79–92 total | arithmetic on #67, #69 | MEASURED + INFERRED (hours) |
| 71 | "$50/month" ×3 | `docs/milestone3/iam/m3-request/README.md:49`; `docs/milestone3/team-tasks/README.md:190`; `docs/milestone4/team-tasks/README.md:306` | TEAM NOTES |
| 72 | "$1.70/day at 1 vCPU / 2 GB"; "$2.50–3/day at 2 vCPU" | `docs/milestone3/team-tasks/2-deployment-ecs-express.md:219-221` | TEAM NOTES |
| 73 | "$3 to $4 a day at 2 vCPU"; "No budget covers Fargate or load balancers" | `TEAM_SETUP.md:729-731` | TEAM NOTES |
| 74 | $1.70 × 30 = $51 ≈ $50 | arithmetic | MEASURED; attribution INFERRED |
| 75 | A7: "the team plan's 'about $50/month' is lower than your own runbook" | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:964-969` | TEAM NOTES |
| 76 | Budgets: $30 Bedrock (09-29), $40 SageMaker (11-04), each e-mailing "the owner" at 50/80/100 % and forecast; a $200 all-services budget exists (no thresholds, recipient or creator recorded); doesn't stop | `TEAM_SETUP.md:29`, `:651-655`, `:731`; `SAGEMAKER_SETUP.md:106` | TEAM NOTES (the $200 budget's details and "owner = Nadir": INFERRED, A3) |
| 77 | $20 SageMaker budget planned | `docs/milestone3/SAGEMAKER_SETUP.md:103-106` | TEAM NOTES |
| 78 | Teammates cannot see credits or spend | `TEAM_SETUP.md:653` | TEAM NOTES |
| 79 | `budgets:ViewBudget` on `budget/AC215-*` | `docs/milestone3/iam/as-built/ac215-permission-set.json:399-402` | READ IN CODE |
| 80 | `ce:GetCostAndUsage` requested, not granted | `docs/milestone3/iam/as-built/README.md:63` | TEAM NOTES |
| 81 | `MetricsRead` on `*`; `CourseAlarmsAndDashboards` incl. `SetAlarmState`, `DeleteAlarms`, `PutDashboard`, `DeleteDashboards`; `logs:*` on course groups; `sns:*` on `ac215-*` | `ac215-permission-set.json:298-311`, `:313-334`, `:347-357`, `:378-381` | READ IN CODE |
| 82 | Unused `PutMetricData` on the task role and the permission set | `docs/milestone3/iam/as-built/roles/AC215-EcsTaskRole.policy.json:70-79`; `ac215-permission-set.json` Sid `PutCourseMetrics`; `TEAM_SETUP.md:728` ("EMF log lines need no permission at all") | READ IN CODE + TEAM NOTES |
| 83 | ECR $0.10/GB-month, ≈ $0.05/month for 547 MB; repo kept at teardown | `deploy/retrieve/README.md:75`, `:425-430` | TEAM NOTES |
| 84 | Secret $0.40/month; created 11-12 02:02 UTC | `deploy/retrieve/README.md:404`, `:414` | TEAM NOTES |
| 85 | Alarms ≈ $0.10/month; custom metrics ≈ $0.30 after 10; 3 dashboards free; logs per GB | `docs/milestone3/monitoring.md:189-196` | TEAM NOTES |
| 86 | 14 training `METRIC` names are custom metrics | `src/reranker/README.md:215-216` | TEAM NOTES |
| 87 | SageMaker logs never expire by default | `docs/milestone3/monitoring.md:26`; `docs/milestone3/SAGEMAKER_SETUP.md:113` | TEAM NOTES |
| 88 | S3 bucket versioning | `src/data/careonex_data/buckets.py:75` | READ IN CODE |
| 89 | DVC snapshots 152,816,156 bytes | `snapshots.dvc:4` | READ IN CODE |
| 90 | S3 Vectors cents/month vs OpenSearch ~$175/month, Aurora ~$45/month | `src/kb-sync/README.md:26-27` | TEAM NOTES |
| 91 | Cluster `default` free; task-definition revisions free | `docs/milestone3/iam/as-built/README.md:44`; `TEAM_SETUP.md:732-733` | TEAM NOTES |
| 92 | Idle total ≈ $1–2/month | sum of #83–#90 | INFERRED |
| 93 | Rule 3: ask before cost/create/change/delete; read-only fine | CareOneX `AGENTS.md:37-42` | TEAM NOTES |
| 94 | A7 read-only check; "don't echo `$SVC`"; post in chat, wait for a yes | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:971-984` | TEAM NOTES |
| 95 | `README.md:461` points to Cost Explorer; "press Enter" | `README.md:461` | TEAM NOTES (erratum) |
| 96 | "End conversation" button | `src/web/index.html:54` (visible label "End conversation"; `data-testid="end-call"`) | READ IN CODE |
| 97 | "CI watches the code … A red check is an alarm on a commit" | `docs/milestone4/team-tasks/4-ci-github-actions.md:49-50` | TEAM NOTES |
| 98 | AC215 L14 28:53, L18, L22 26:00 chapter times | (video) `videos/ac215-l14-serverless-deployment`, `ac215-l18-apis-frontend`, `ac215-l22-kubernetes-cloud` chapters, via the E8 brief and `video-conventions` digest | TEAM NOTES (video) |
| 99 | Curated pin applied after the rerank, independent of `rerank_status`; groups from program or question text | `retriever.py:539-552`, `:555-562`, `:333-336`, `:269-277`, `:235` | READ IN CODE |
| 100 | On a timeout the caller waits up to one more second | `docs/milestone4/design.md:500-501` | TEAM NOTES |
| 101 | Voice side re-sorts a non-reranked list (preferred first, then newest) | `src/voice/careonex_voice/knowledge/retrieval.py:57-65`, `:101`, `:145` | READ IN CODE |
| 102 | A named program becomes a metadata filter (`filter=True`) | `app.py:151`; `retriever.py:185-199`, `:144`; log format `:636` | READ IN CODE |
| 103 | `latency_ms` is the search only; `rerank_latency_ms` the rerank alone | `retriever.py:66`, `:530`, `:539-552` | READ IN CODE |
| 104 | Training job tagged `project=ac215`; ECS service untagged | `src/reranker/careonex_reranker/launch.py:316`; `grep -i tag deploy/retrieve/express-service.json` (image tag only) | READ IN CODE + MEASURED |
| 105 | Compose health check asks `/health` for a 200, every 5 s | `docker-compose.yml:105-109` | READ IN CODE |
| 106 | Alarms pin the dimension value | `deploy/monitoring/alarms.sh:36`, `:44`; `telemetry.py:37` | READ IN CODE |
| 107 | 571–612 ms for the three post-deploy lookups | `deploy/retrieve/README.md:356` | TEAM NOTES |

---

## Illustrative values (said as such on screen)

- The 1,003 ms fallback record in S01/S03 is built by the real `telemetry.emf_record` on illustrative timing (the real
  11-11 fallbacks predate the EMF code, so none produced a record). On screen: a PURPLE "illustrative timing" tag.
- Dashboard shapes (S05) are traced by eye from the team's 11-12 screenshot and drawn as an illustration.
- The bill, Cost Explorer door and budget e-mails (S13–S14) are schematic; amounts come from rows #66–#77 above.
- The M3 total "about eighty to ninety dollars" (≈ $79–92) is arithmetic on runbook prices with inferred hours (#70).
