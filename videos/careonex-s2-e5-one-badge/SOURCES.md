# SOURCES · CareOneX S2 E5 · One badge

Evidence for every on-screen fact. Paths are relative to the CareOneX repo `<owner>/AC215_CareOneX` at
`milestone4` @ `b75a300` (2026-11-28) unless marked "video repo". Tags as shown on screen:

- **TEAM NOTES**: the team's own written docs (TEAM_SETUP.md, as-built README, runbooks).
- **READ IN CODE**: read directly in source, config or git history.
- **MEASURED**: counted offline on 2026-11-30 / 12-01 (greps, `jq`, `docker compose config`).
- **INFERRED**: follows from AWS documentation or from code paths, not observed live. Each says how to settle it.

Privacy: the account id, the SSO portal URL, the KB id, service hostnames and e-mail addresses never appear;
they are shown as `<TEAM_ACCOUNT_ID>`, `<PORTAL_URL>`, `<KB_ID>`, `<name>.ecs.us-east-1.on.aws`. Production
resource names are blurred stubs (`careonex…`). The full plan with scene-by-scene tags is in `BRIEF.md`.

| On-screen fact | Source | Tag |
| --- | --- | --- |
| One account, Identity Center with Organizations, primary region `us-east-1` | `TEAM_SETUP.md:22` | TEAM NOTES |
| Account side done 2026-09-29; four teammates in group `AC215` | `TEAM_SETUP.md:5`, `:25-40` | TEAM NOTES |
| Two permission sets: `AC215` (8-hour session, one inline policy), `AC215-Admin` (owner, AdministratorAccess) | `TEAM_SETUP.md:24`, `:516-520` | TEAM NOTES |
| MFA required on every sign-in | `TEAM_SETUP.md:27` | TEAM NOTES |
| Same account hosts the production CareOneX EVV deployment | `docs/milestone3/iam/as-built/README.md:15-16` | TEAM NOTES |
| Naming rule `ac215-*` vs `careonex-*` | `TEAM_SETUP.md:45-46`; `as-built/README.md:30-31`, `:72-74` | TEAM NOTES |
| Decision to keep identities in the production account, and when to move | `TEAM_SETUP.md:524-526` | TEAM NOTES |
| `aws configure sso` dialogue, profile `careonex-team` | `TEAM_SETUP.md:586-600` | TEAM NOTES |
| Session commands; "must print … an ARN whose role name contains `AC215`" | `TEAM_SETUP.md:604-612` | TEAM NOTES |
| "SSO keys are temporary (8 hours)"; `ExpiredToken` fix | `TEAM_SETUP.md:614`, `:626` | TEAM NOTES |
| Removed teammate's keys die within 8 h | `TEAM_SETUP.md:549` | TEAM NOTES |
| Role name shape `AWSReservedSSO_AC215_…` | AWS naming for Identity Center roles | INFERRED (A1) |
| Two clocks (role keys vs sign-in session) | AWS SSO behaviour | INFERRED (E5-c) |
| `just up` checks STS first and prints "Sign in first …" | `justfile:12-15` | READ IN CODE |
| `just whoami` runs the `data` container's `whoami` | `justfile:82-84`; `src/data/careonex_data/cli.py:23-25` | READ IN CODE |
| Expired SSO message from the resolver | `src/voice/careonex_voice/providers/nova_sonic/credentials.py:60-64` | READ IN CODE |
| Compose header "Nothing is baked into images" | `docker-compose.yml:8-10` | READ IN CODE |
| `x-aws-env` (profile, region, `AWS_SDK_LOAD_CONFIG`) | `docker-compose.yml:12-17` | READ IN CODE |
| `${HOME}/.aws:/home/app/.aws`, "mounted read-write so botocore can refresh it" | `docker-compose.yml:19-22` | READ IN CODE |
| Bind has no `read_only`; 2 services default, 9 all profiles, 0 for the app in mock mode (6 with pipeline + smoke profiles on top of the mock file); blank `HOME` → `/.aws` | `docker compose config` (Compose v5.7.1), 2026-11-30 / 12-01 | MEASURED |
| Mock mode's `volumes: !reset []` written by Conny | `e1c28af` (2026-11-23), `git log --all -S'volumes: !reset []'` | READ IN CODE |
| `just up` sign-in gate written by Conny | `3fa3d40` (2026-11-23), `git log --all -S'Sign in first'` | READ IN CODE |
| Account id and KB id remembered per process; KB id is an S3 `GetObject` | `src/retrieve/careonex_retrieve/config.py:27`, `:36-45` | READ IN CODE |
| Nova resolver fills env vars only when unset; called once per session | `providers/nova_sonic/credentials.py:71-83`; `session.py:65` | READ IN CODE |
| `web` keeps the first keys after an expiry until restarted | the two rows above | INFERRED (unit test or live test past expiry) |
| botocore's own chain order (SSO before shared credentials file; container role late) | botocore documentation | INFERRED |
| SigV4: the word in our code; header shape | `credentials.py:11`; AWS documentation | READ IN CODE; INFERRED |
| `us.` = cross-region inference profile | AWS documentation | INFERRED |
| M3 objectives 1–2 Conny, 3 Marco, 4 Caroline; 11-11 widening for deployment, pipeline and monitoring | `docs/milestone3/team-tasks/README.md:19-22`; `TEAM_SETUP.md:49-50` | TEAM NOTES |
| Mock mode never mounts `~/.aws` | `docker-compose.mock.yml:8-9`, `:15`, `:21` | READ IN CODE |
| `$env:HOME = $HOME` on Windows | `TEAM_SETUP.md:642-643`; season 1 E0 S07 (video repo `videos/careonex-e0-commands/script.md:126-143`) | TEAM NOTES |
| No `AWS_PROFILE` on ECS; run "the way ECS will" with the mount | `deploy/retrieve/README.md:38`, `:134-139` | TEAM NOTES |
| retrieve asks STS for the account, builds `ac215-program-kb-<id>`, reads the KB id from `config/knowledge-base.json` | `src/retrieve/careonex_retrieve/config.py:27-45` | READ IN CODE |
| Bucket names global → account-id suffix | `src/data/careonex_data/config.py:1-5`, `:32-37` | READ IN CODE |
| Voice preflight checks env keys or `~/.aws/credentials`; its message is five lines | `src/voice/careonex_voice/providers/__init__.py:40-50` (`:45-49`) | READ IN CODE |
| Resolver order env → file → SSO; empty file ignored | `providers/nova_sonic/credentials.py:1-3`, `:20-36`, `:71-83` | READ IN CODE |
| Preflight runs in CLI and smoke; web bridge skips it | `src/voice/careonex_voice/cli.py:82`; `smoke.py:161`; `src/web/server.py:198-213` | READ IN CODE |
| Preflight born in `c7aa75f` (10-04), moved by `f830a56` (10-18, Conny); web route `9b258df` (10-19, Marco) | `git log -S` | READ IN CODE |
| `touch ~/.aws/credentials` workaround | `TEAM_SETUP.md:618` | TEAM NOTES |
| Registry label "Amazon Nova 2 Sonic" | `providers/__init__.py:56` | READ IN CODE |
| 31 statements, 2 Deny, 4 with Condition; ≈ 8,980 non-whitespace characters as applied (9,145 in the template: 33 placeholders × 5 extra) | `docs/milestone3/iam/as-built/ac215-permission-set.json` (`grep -c '"Sid"'`, `jq`, `tr -d … \| wc -c`, the same after `sed 's/<TEAM_ACCOUNT_ID>/XXXXXXXXXXXX/g'`) | MEASURED |
| Limit 10,240; "about 9,000"; reprovision; sessions pick it up | `TEAM_SETUP.md:553`; `as-built/README.md:99-103` | TEAM NOTES |
| `CourseBuckets` Allow on `arn:aws:s3:::ac215-*` | `ac215-permission-set.json:61-88` | READ IN CODE |
| `SageMakerInstanceGuard` (7 types) and `SageMakerRuntimeGuard` (> 14,400 s) | `ac215-permission-set.json:189-228` | READ IN CODE |
| `CourseSageMaker` `sagemaker:*` on `*/ac215-*` | `ac215-permission-set.json:127-132` | READ IN CODE |
| Launcher: 2 types, 7,200 s | `src/reranker/careonex_reranker/launch.py:59-60` | READ IN CODE |
| Stale "IAM caps 7200" | `src/reranker/README.md:217-218`; `.env.example:83` | READ IN CODE |
| Staircase 09-29, 10-03, 10-20, 11-04, 11-11 | `TEAM_SETUP.md:5`, `:24`, `:28`, `:44-54` | TEAM NOTES |
| Commits `29cd412` (10-19), `e8863d1` (11-04), `8f742a8` (11-11), all Nadir | `git log -1` | READ IN CODE |
| Four FullAccess policies requested and declined; five consequences | `as-built/README.md:4-8`, `:13-31` | TEAM NOTES |
| Requested vs applied (Lambda/App Runner/Step Functions PassRole, `ListSecrets`, `ListTopics`, `ce:`, `lambda:*`) | `as-built/README.md:52-68` | TEAM NOTES |
| 51 cases: 24 allowed, 27 refused, "51 passed, 0 failed" | `policy-simulation-2026-11-11.md:9`, `:38`, `:68` | TEAM NOTES |
| 25 implicitDeny, 2 explicitDeny | `grep -c '^PASS  implicitDeny'`, `grep -c '^PASS  explicitDeny'` on that file (a bare `grep -c implicitDeny` gives 26: line 5 is a legend) | MEASURED |
| Live AccessDenied ×5 on production | `policy-simulation-2026-11-11.md:81-85` | TEAM NOTES |
| `ac215-smoke` ✓ / `careonex-smoke` ✗ | `docs/milestone3/sagemaker-smoke-2026-11-04.md:12-17` | TEAM NOTES |
| Repository listing shows a production name | `sagemaker-smoke-2026-11-04.md:18-19` (shown blurred) | TEAM NOTES |
| KB role trust and permissions | `TEAM_SETUP.md:483-498` | TEAM NOTES |
| Four M3 roles + extended SageMaker role | `TEAM_SETUP.md:501-514`; `as-built/README.md:35-42` | TEAM NOTES |
| Trust conditions `aws:SourceAccount` + `aws:SourceArn` | `as-built/roles/AC215-Ecs*.trust.json`, `AC215-SchedulerRole.trust.json` | READ IN CODE |
| SageMaker trust (proposal) has `aws:SourceArn` only | `docs/milestone3/iam/sagemaker-training-trust.json` | READ IN CODE; applied form INFERRED (E5-d) |
| Scheduler role may only start `ac215-*` pipelines | `as-built/roles/AC215-SchedulerRole.policy.json` | READ IN CODE |
| Service-linked roles; default VPC with six public subnets | `as-built/README.md:44-47` | TEAM NOTES |
| `PassTeamRoles` with `iam:PassedToService` list of five | `ac215-permission-set.json:133-149` | READ IN CODE |
| PassRole allowed/denied cases; `ac215-permcheck:1` | `policy-simulation-2026-11-11.md:16-18`, `:48-49`, `:79` | TEAM NOTES |
| Three Express roles in the deploy config | `deploy/retrieve/README.md:35-38` | TEAM NOTES |
| Nova 2.5 Sonic default; Nova 2 one variable away | `src/voice/careonex_voice/providers/nova_sonic/config.py:6-8` | READ IN CODE |
| Allowed model list; Claude gated by AWS on 10-20; Polly | `TEAM_SETUP.md:28` | TEAM NOTES |
| Allowed-but-unused models appear only in IAM documents (`TEAM_SETUP.md`, the permission set, the SageMaker and ECS task role policies), never in application or evaluation code | `git grep -il <name> b75a300`; `git log --all -S` (commits `29cd412`, `8f742a8`) | MEASURED |
| Titan v2 for the KB | `src/kb-sync/careonex_kb/config.py:16` | READ IN CODE |
| Nova Pro (generator), Nova 2 Lite (judge) | `evaluation/retrieval_eval.py:75-76` | READ IN CODE |
| Cohere Rerank 3.5 in comparison only | `evaluation/careonex_compare_rerank.py:129` | READ IN CODE |
| Nova Lite in optional `intent` mode; voice default `baseline` | `src/retrieve/careonex_retrieve/retriever.py:445-452`; `api/models.py:24`; `docker-compose.yml:146` | READ IN CODE |
| Nova Sonic pricing, silence billed, 5-min test $0.06–0.08 | `TEAM_SETUP.md:657-669` | TEAM NOTES |
| S3 Vectors chosen: cents/month vs ~$175 OpenSearch, ~$45 Aurora | `src/kb-sync/README.md:26-27` | TEAM NOTES |
| ECR ≈ $0.05/month for the 547 MB image; repo kept at teardown | `deploy/retrieve/README.md:75`, `:425-430` | TEAM NOTES |
| ECS Express cost per hour/day; 4 vCPU / 8 GB; min = max = 1 | `deploy/retrieve/README.md:57-73`; `deploy/retrieve/express-service.json:27-33` | TEAM NOTES; READ IN CODE |
| ECS service torn down 2026-11-26; M5 recreates | `docs/milestone4/design.md:245-249` | TEAM NOTES |
| Graded training job ≈ $0.07, 319 billable s | `docs/milestone3/training-run.md:13-19` | TEAM NOTES |
| No Model Registry | `docs/milestone3/pipeline.md:356-357` | TEAM NOTES |
| Alarms ~$0.10 each, first 3 dashboards free | `docs/milestone3/monitoring.md:191-196` | TEAM NOTES |
| Secret ≈ $0.40/month; capture in `$(…)` | `deploy/retrieve/README.md:406-414` | TEAM NOTES |
| Budgets $30 / $40, owner alerts, $200 all-services; "cannot see credits or spend"; "does not stop calls" | `TEAM_SETUP.md:29`, `:653-655` | TEAM NOTES |
| No budget covers Fargate or load balancers | `TEAM_SETUP.md:729-731` | TEAM NOTES |
| App Runner closed to new customers | `TEAM_SETUP.md:713-714`; `as-built/README.md:64` | TEAM NOTES |
| No Kubernetes, no `create-schedule` anywhere | `git grep -il 'kubernetes\|kubectl'`, `git grep -il create-schedule` → 0 | MEASURED |
| Lambda only in IAM documents | `git grep -il 'lambda\.amazonaws\|"lambda:' b75a300` → `as-built/README.md`, the simulation, 2 M3 request JSONs | MEASURED |
| `describe-secret` looks up the secret's ARN in the runbook | `deploy/retrieve/README.md:401-403` | TEAM NOTES |
| Account-wide list/describe grants | `ac215-permission-set.json:241`, `:278`, `:292`, `:301`, `:362` | READ IN CODE |
| Names visible, contents not | `TEAM_SETUP.md:473-476` | TEAM NOTES |
| `CourseSecrets` `secretsmanager:*` on `ac215/*` | `ac215-permission-set.json:371-376` | READ IN CODE |
| `CourseBudgets` `budgets:ViewBudget` on `budget/AC215-*` | `ac215-permission-set.json:398-403` | READ IN CODE |
| KB actions scoped to `knowledge-base/*` | `ac215-permission-set.json:97-120` | READ IN CODE |
| Never print the account id; never print a secret's value | `AGENTS.md:26-30`, `:35-36` | TEAM NOTES |
| `README.md:461` points to Cost Explorer | `README.md:461` | READ IN CODE |
| Stale "Nova 2 Sonic only" lines | `TEAM_SETUP.md:7`, `:627` | READ IN CODE |
| Stale "SageMaker not yet in this policy" | `TEAM_SETUP.md:479-481` | READ IN CODE |
| Course versions L10 03:05 / 04:59 / 11:15 / 13:19; L15 01:10 / 02:33 / 22:35 | video repo `videos/ac215-l10-cloud-connect/README.md:67-81`; `videos/ac215-l15-vertex-ml-workflows/README.md:89-104` | TEAM NOTES (video) |
| Idle cost now ≈ $1–2/month | sum of the coin cards | INFERRED (E10, A2) |


## Errata stated in the episode

1. **`TEAM_SETUP.md:7` and `:627`** say the app needs "one model, Amazon Nova 2 Sonic" and "check the model id is
   `amazon.nova-2-sonic-v1:0` … any other model … refused". Since 2026-10-20 the default is Nova 2.5 Sonic
   (`config.py:8`) and the policy allows many models (`TEAM_SETUP.md:28`). Fix: update both lines; the provider
   label in `providers/__init__.py:56` too (season C8).
2. **`TEAM_SETUP.md:479-481`** says SageMaker is "not yet in this policy". It was applied 2026-11-04 and extended
   11-11 (`:47-54`). Fix: delete the paragraph.
3. **`README.md:461`** sends readers to Cost Explorer; teammates have no `ce:*`. Fix: "teammates: `aws budgets
   describe-budget` for the two `AC215-*` budgets; the bill is the owner's".
4. **The two SageMaker fences (C1, preview):** the account allows 7 types and 4 hours; our launcher stops at 2 types
   and 2 hours. `src/reranker/README.md:217-218` and `.env.example:83` call the launcher's limits "the IAM policy".
   Fix: "the launcher's own limit (the account allows up to 14,400 s and 7 types)". Taught in E7.
5. **`as-built/README.md:49`** "every role trusts … only from this account (`aws:SourceAccount` …)": the committed
   SageMaker trust document shows only `aws:SourceArn` (INFERRED applied as is). Fix after capture E5-d, if needed.
6. **The voice preflight** rejects SSO-only laptops (`providers/__init__.py:40-50`) although the resolver supports SSO.
   Not a doc error but worth a kind line: "the web bridge already routes around it; the CLI could do the same".

