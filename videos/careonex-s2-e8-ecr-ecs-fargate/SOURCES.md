# E8 · To the cloud I: sources

Every on-screen fact in this episode, with what it rests on and its evidence tag. Condensed from the
SOURCES table in `BRIEF.md` (the fact-checked plan). All repository paths are in CareOneX at
**`milestone4` @ `b75a300`** (2026-11-28) unless stated. "(video)" means the Explainer_Videos repository.
`checks/e8_facts.sh` is this episode's offline script: git and arithmetic only, no AWS calls.

Tags: **READ IN CODE** (a committed file says so), **TEAM NOTES** (the team's runbook or docs say so),
**MEASURED** (git or arithmetic run offline, see `checks/e8_facts.sh`), **INFERRED** (our reading or
general AWS behaviour, not verified against our service).

The service was deleted on 2026-11-26. Console views and terminal panels are illustrations rebuilt
from the runbook. Account id, hostnames, secret ARNs and keys are masked (`<TEAM_ACCOUNT_ID>`,
`https://<SERVICE_URL>`, `<API_KEY_SECRET_ARN>`).


| On-screen fact | Source | Tag |
| --- | --- | --- |
| Local `CAREONEX_RETRIEVE_URL: http://retrieve:8080` | `docker-compose.yml:122` (voice-smoke), `:145` (web) | READ IN CODE |
| Cloud override sets the URL to the deployed host (masked) and requires the key | `docker-compose.cloud.yml:7-14` (values at `:9,13` never shown; header `:4-5` never shown) | READ IN CODE |
| Voice client sends `x-api-key` when `CAREONEX_RETRIEVE_API_KEY` is set; added `c2268a0` 11-12 03:33 UTC | `src/voice/careonex_voice/knowledge/retrieval.py:32-33`; `src/voice/tests/test_retrieve_client.py:22-32`; `git log -S CAREONEX_RETRIEVE_API_KEY -- src/voice` | READ IN CODE / MEASURED |
| Five images, six completed deployments, one automatic rollback; the resize reused `dd459dd` | `deploy/retrieve/README.md:216-221, 292, 295-300, 329-335, 349-354, 366-371, 388` | TEAM NOTES / MEASURED (count) |
| Two tasks ran during the resize (23:24:42 → 23:32:05) | `deploy/retrieve/README.md:295-300` | TEAM NOTES |
| One scoring worker thread; torch intra-op threads = physical cores (4 at the rehearsal, 2 on Fargate) | `cross_encoder_reranker.py:9-10, 56-57, 143-144`; `deploy/retrieve/README.md:162` | READ IN CODE / TEAM NOTES |
| Log group kept 30 days | `README.md:361`; `docs/milestone3/monitoring.md:22` | TEAM NOTES |
| Proxy sandbox = "Claude Code's cloud machines"; image built on an x86 cloud machine | `deploy/retrieve/README.md:111, 115-117` | TEAM NOTES (the link between them INFERRED) |
| ALB as the stable address, health gate and canary splitter | general ALB behaviour | INFERRED |
| Compose resolves the two values; refuses without the key | `docker compose config` with/without `-f docker-compose.cloud.yml`; `checks/e8_facts.sh` | MEASURED |
| `just ui-cloud`, `just smoke-cloud` | `justfile:65-71` | READ IN CODE |
| `docker-compose.cloud.yml` born 11-12 03:48 UTC | `git log --diff-filter=A` → `49e96d7` | MEASURED |
| "≈ $6 a day", the per-hour rows, $170–185 per 30 days | `deploy/retrieve/README.md:57-77` | TEAM NOTES |
| $5.64–6.12/day, $3.29–3.77/day; $79–92 for 11-11 → 11-26 | arithmetic on `:64-67`; `checks/e8_facts.sh` (teardown hour unknown → INFERRED total) | MEASURED / INFERRED |
| Fargate list prices $0.04048/vCPU-h, $0.004445/GB-h | AWS pricing (not in repo); matches the runbook's $0.099 and $0.197 | INFERRED |
| "about $50/month" (E10's scene; E8 chip only) | `docs/milestone3/team-tasks/README.md:190`; `docs/milestone4/team-tasks/README.md:306`; flagged at `docs/milestone4/team-tasks/3-one-command-mock-mode.md:966-968` | TEAM NOTES |
| "$3 to $4 a day at 2 vCPU"; "No budget covers Fargate or load balancers" | `TEAM_SETUP.md:729-731` | TEAM NOTES |
| TF answers #7, #8 | `SEASON2.md` "Ten likely TF questions" | (season plan) |
| `EXTRAS` arg and the two `uv sync` lines | `src/retrieve/Dockerfile:5-8, 11-15` | READ IN CODE |
| cross-encoder extra = sentence-transformers, transformers, torch 2.14.0; CPU wheels on Linux | `src/retrieve/pyproject.toml:17-21, 33-41` | READ IN CODE |
| Non-root `app` uid 1000; `PORT=8080`; `HF_HUB_OFFLINE=1`; `ENTRYPOINT`/`CMD` | `src/retrieve/Dockerfile:16-22` | READ IN CODE |
| The deploy Dockerfile (3 instructions, build context = model folder) | `deploy/retrieve/Dockerfile:1-6` | READ IN CODE |
| The two build commands; "about 2.1 GB in all"; the 88 MB model folder | `deploy/retrieve/README.md:94-101` | TEAM NOTES |
| Deploy files born 11-11 19:37 UTC in `dd459dd`; 8 commits on `deploy/retrieve`, all "Claude"; `express-service.json` has 3 commits (`dd459dd`, `c38c449`, `0d0ce6f`) | `git log -- deploy/retrieve`; `checks/e8_facts.sh` | MEASURED |
| Owner of objective 2: Conny | `docs/milestone3/team-tasks/README.md:20`; `docs/milestone3/team-tasks/2-deployment-ecs-express.md:3`; `README.md:239`; `docs/milestone4/team-tasks/README.md:86` | TEAM NOTES |
| Local mount file committed by Conny, co-authored with Claude, `d7ce161`; "never baked into the image" | `docker-compose.cross-encoder.yml:1-22`; `git log --diff-filter=A` | READ IN CODE / MEASURED |
| "A cloud service has no laptop folder to mount"; the bake/download table; "one tag then says exactly what is running" | `docs/milestone3/team-tasks/2-deployment-ecs-express.md:74-75, 93-102` | TEAM NOTES |
| "One image tag pins both the code and the model" | `deploy/retrieve/README.md:22-24` | TEAM NOTES |
| Folder without `careonex_reranker.json` refused; `local_files_only=True` | `src/retrieve/careonex_retrieve/cross_encoder_reranker.py:112-124, 145-146` | READ IN CODE |
| Build secret, no `ARG HTTPS_PROXY`, `docker history … grep -c` must print 0 | `deploy/retrieve/README.md:115-130` | TEAM NOTES |
| `docker image inspect … {{.Os}}/{{.Architecture}}`; `X86_64` vs `ARM64`; buildx emulated; `exec format error` | `deploy/retrieve/README.md:103-113, 436` | TEAM NOTES |
| `"cpuArchitecture": "X86_64"` | `deploy/retrieve/express-service.json:29` | READ IN CODE |
| "Arm (Graviton) tasks are about 20% cheaper" | `deploy/retrieve/README.md:76-77` | TEAM NOTES |
| Plan said "Use ARM64" | `docs/milestone3/team-tasks/2-deployment-ecs-express.md:41, 128-139` | TEAM NOTES |
| Registry/repository/tag commands; `scanOnPush`; "write it down: the rollback needs it" | `deploy/retrieve/README.md:165-176` | TEAM NOTES |
| `$ACCT`/`$REGISTRY` "never paste their values" | `deploy/retrieve/README.md:84-89` | TEAM NOTES |
| The five tags and the live one | `deploy/retrieve/README.md:14` | TEAM NOTES |
| Tag commits: `4e01387` = "retrieve: answer GET / …" (11-12 00:03); `7ba0d70` = merge of `m3/pipeline` (Marco); `0d0ce6f` = "pass the API key secret" | `git show -s`; `checks/e8_facts.sh` | MEASURED |
| `ecr:*` only on `repository/ac215-*`; `GetAuthorizationToken`, `DescribeRepositories` account-wide | `docs/milestone3/iam/as-built/ac215-permission-set.json:231-243` (ARN prefixes masked); `TEAM_SETUP.md:290-300` | READ IN CODE / TEAM NOTES |
| ECR login password valid 12 h | AWS documentation (not in repo) | INFERRED |
| Tags mutable by default | AWS default (not in repo); A6-b | INFERRED |
| `Dockerfile.swap-model` (ARG BASE, FROM, rm, COPY); born `253bd9d` 11-12 01:40 | `deploy/retrieve/Dockerfile.swap-model:1-6`; `git log --diff-filter=A` | READ IN CODE / MEASURED |
| `BASE` pinned by digest; swap pushes only ~88 MB | `deploy/retrieve/README.md:305-324` (`:317`, `:323-324`) | TEAM NOTES |
| 226 MB and 1.42 GB, measured on Docker Desktop (arm64), Apple M4 | `src/retrieve/README.md:102-104, 133`; `d7ce161` message; repeated `docs/milestone3/team-tasks/2-deployment-ecs-express.md:60` | TEAM NOTES |
| 1.42 GB (arm64) vs ~2.1 GB (amd64 + model) differ by architecture, wheels and counting | — | INFERRED |
| "this 547 MB image"; $0.10/GB-month ≈ $0.05/month | `deploy/retrieve/README.md:75` | TEAM NOTES |
| 547 MB is compressed, ~2 GB unpacked; Fargate downloads the compressed layers | AWS `DescribeImages` documentation; Docker layer semantics; A6 | INFERRED |
| `rm` in a new layer doesn't shrink | Docker layer semantics; exercise 5 | INFERRED |
| The dress-rehearsal run line and curls; "Check `/health`, not only the HTTP status" | `deploy/retrieve/README.md:132-152` | TEAM NOTES |
| Ready ≈ 7 s, load 4.7 s, `threads: 4`, rerank 418 ms + Bedrock 891 ms (11-11, 4-core x86) | `deploy/retrieve/README.md:154-163` | TEAM NOTES (`recorded`) |
| Reranker loaded before the first request; failed load keeps the service up | `src/retrieve/careonex_retrieve/app.py:45-49` | READ IN CODE |
| `/health` body; "ok stays true without the model" | `app.py:91-99` (`:97`) | READ IN CODE |
| Health fields `loaded`, `run_name`, `threads`, `load_ms`, `error` | `cross_encoder_reranker.py:81-84` | READ IN CODE |
| "cross-encoder reranker NOT loaded … lookups keep Bedrock's order" | `cross_encoder_reranker.py:195` | READ IN CODE |
| `DEFAULT_TIMEOUT_MS = 1000` | `cross_encoder_reranker.py:33` | READ IN CODE |
| `scalingTarget` 1/1; "default maximum is 20, and each task bills" | `express-service.json:30-33`; `deploy/retrieve/README.md:45` | READ IN CODE / TEAM NOTES |
| Cluster `default` created 11-11, empty, free | `docs/milestone3/iam/as-built/README.md:44`; `TEAM_SETUP.md:716-718` | TEAM NOTES |
| "Who restarts it at 2 a.m.?" | (video) `videos/ac215-l22-kubernetes-cloud/output/chapters.txt` 00:00 | TEAM NOTES (video) |
| The whole JSON (34 lines) and each field | `deploy/retrieve/express-service.json:1-34` | READ IN CODE |
| Why each field; the left-out keys; "absent rather than blank" | `deploy/retrieve/README.md:31-55` | TEAM NOTES |
| `cpu` 2048 → 4096 in `c38c449` (11-11 23:35) | `git show dd459dd:… / c38c449:…`; `checks/e8_facts.sh` | MEASURED |
| `sed` fills a temporary copy; `create-express-gateway-service` | `deploy/retrieve/README.md:182-191` | TEAM NOTES |
| What Express builds under the infrastructure role | `docs/milestone3/iam/as-built/README.md:40`; `TEAM_SETUP.md:711-714` | TEAM NOTES |
| Default VPC, six public subnets (off screen in E8; E9) | `docs/milestone3/iam/as-built/README.md:46-47`; `TEAM_SETUP.md:724-726` | TEAM NOTES |
| Teammates only describe ELB/EC2/autoscaling | `docs/milestone3/iam/as-built/README.md:58` | TEAM NOTES |
| Log group `/aws/ecs/default/ac215-retrieve-<suffix>` | `deploy/retrieve/README.md:18, 267` | TEAM NOTES |
| Certificate managed by Express for the AWS-owned domain | no certificate step or `acm:` action in the repo (E9) | INFERRED |
| Birth timeline 23:04:41 → 23:09:43; 30 s HTML 503 (chip only; E9 explains); `threads: 2` | `deploy/retrieve/README.md:214-224` | TEAM NOTES |
| 302 s; 541, 634, 632, 585 s redeploys | arithmetic on the runbook's timestamps; `checks/e8_facts.sh` | MEASURED |
| 2 vs 4 vCPU table (976/1020 ms, 4 of 20, 378 ms, ≈1500 ms; 559/639 ms, 0, 354 ms, ≈1060 ms) | `deploy/retrieve/README.md:241-244` | TEAM NOTES |
| "one lookup in five fell back"; move to 4 vCPU | `deploy/retrieve/README.md:246-248` | TEAM NOTES |
| Hyperthreads; 2 threads at both sizes; untested `THREADS=4`; raising the deadline | `deploy/retrieve/README.md:250-255`, `:162-163` | TEAM NOTES |
| Redeploy = same JSON minus two keys plus `serviceArn`; new task, `/health`, then old stops; rollback = previous tag | `deploy/retrieve/README.md:269-290` | TEAM NOTES |
| `exec format error` → "Task stops"; retry on create vs rollback on update | `deploy/retrieve/README.md:436`, `:381-388` | TEAM NOTES / INFERRED |
| Model-swap timeline 01:25:53 → 01:36:42; canary took 5 % | `deploy/retrieve/README.md:326-338` | TEAM NOTES |
| Canary 5 % / 3 min + 3 min; `RollbackAlarm` rule; 00:25 rollback, 00:33 retry; 422/404 warning | `deploy/retrieve/README.md:381-390` | TEAM NOTES |
| After the 3-minute canary bake all traffic shifts to the new task; the old one stands by for the second 3 minutes; rollback only if the alarm fires (so a bad image that passes `/health` can take 100 % for up to 3 min, and wrong answers with a 200 are not caught) | AWS documentation, "Updating an Amazon ECS Express Mode service" (docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-update-full.html), cited in the Codex review of 2026-12-01 | AWS DOCS (not re-checked on our service, which was deleted 11-26) |
| Rollback note and warning written in `253bd9d` (01:40) | `git log -S "rolled back a deployment"` | MEASURED |
| Teardown command; ECR stays; `delete-repository --force` later | `deploy/retrieve/README.md:419-430` | TEAM NOTES |
| Torn down 2026-11-26 after M3 grading; M5 recreates it | `docs/milestone4/design.md:245-250`; `docs/testing.md:166` | TEAM NOTES |
| `just ui-cloud` "fail[s] to connect" after deletion | `README.md:186-189` | TEAM NOTES |
| A7: decide, post in chat, wait for a yes | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:964-984` | TEAM NOTES |
| No Kubernetes/kubectl anywhere; no `eks:` action | `git grep`, `grep -c '"eks:'`; `checks/e8_facts.sh` | MEASURED |
| `ecs:*` on cluster `default`/`ac215-*` resources; `ecs:List*`, `RegisterTaskDefinition` account-wide | `ac215-permission-set.json:260-281` (prefixes masked) | READ IN CODE |
| K8s ↔ ECS mapping | general knowledge; L22 brief for the left column | INFERRED |
| L22: control plane run by Google; kind stand-in; Ingress; node autoscaler 1–2 | (video) `videos/ac215-l22-kubernetes-cloud/BRIEF.md:11, 41, 70, 82, 285-286` | TEAM NOTES (video) |
| EKS control-plane fee ≈ $0.10/h | AWS pricing (not in repo) | INFERRED |
| App Runner closed to new customers; AWS points to ECS Express | `docs/milestone3/iam/m3-request/README.md:18-20`; `TEAM_SETUP.md:713-714`; `docs/milestone4/design.md:290` | TEAM NOTES |
| "Cloud Run or Cloud Functions" (course) vs "ECS Express Mode" (ours) | `README.md:239`; `2-deployment-ecs-express.md:14-26` | TEAM NOTES |
| Cloud Run scales to zero | (video) `videos/ac215-l14-serverless-deployment/BRIEF.md:164-171`; L14 28:53 | TEAM NOTES (video) / INFERRED |
| "doesn't scale to zero" | `deploy/retrieve/README.md:59` | TEAM NOTES |
| Season 1 E1 S06 "SOW: GCP vs built: AWS" | (video) `videos/careonex-e1-big-picture/script.md:69-73` | TEAM NOTES (video) |
| "The model is not a separate service … same process" | `deploy/retrieve/README.md:6-8` | TEAM NOTES |
| ECS service box "M3, torn down 2026-11-26" | `docs/milestone4/design.md:206` | TEAM NOTES |
| CI builds eight images with `buildx bake`, pushes none, no AWS credentials | `.github/workflows/ci.yml:1-3, 175-192`; grep → none | READ IN CODE / MEASURED |
| Fargate task = its own microVM (Firecracker) | AWS public statements; not checked for our task | INFERRED |
| Nine Compose services, eight images, two by default | S2 E6 brief (MEASURED there) | MEASURED (E6) |


## Errata surfaced on screen (S17)

The brief's errata list (BRIEF.md, "Errata and M5 warnings") is the source for the S17 errata chips, for
example "'secrets left out' → now in the JSON" (`deploy/retrieve/README.md:52` vs `express-service.json:20-25`).

The S13 errata card and the S17 chip for "a bad image never takes traffic" no longer use the brief's fix (errata 13, "at most the canary's 5 %"): that wording overpromised. They now say "5 % for 3 min, then 100 % for 3 min; rolled back only if requests fail while the alarm watches" (Codex review, 2026-12-01).
