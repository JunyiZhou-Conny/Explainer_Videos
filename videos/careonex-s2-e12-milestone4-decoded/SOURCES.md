# E12 · Milestone 4 decoded: sources

Every on-screen fact in this episode rests on the repository state `<owner>/AC215_CareOneX` at tag `milestone4` @ `b75a300` (2026-11-28). Evidence tags: **MEASURED** (run offline on 2026-11-30, mostly by `checks/e12_facts.sh`), **READ IN CODE** (file:line read), **TEAM NOTES** (the team's own docs say so, not independently verified), **INFERRED** (reasoning, flagged on screen). The table is condensed from BRIEF.md § SOURCES; identifiers that must stay private (account id, service hostname, Knowledge Base ids, e-mails, owner names per deliverable) are masked as `<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>` / `<name>.ecs.us-east-1.on.aws`, `<KB_ID>` or left out.


| On-screen fact | Source | Tag |
| --- | --- | --- |
| The three README lines a stranger types | `README.md:84-86` | READ IN CODE |
| `just demo` = `docker compose -f docker-compose.yml -f docker-compose.mock.yml up --build --wait`, then it prints the URL (opens nothing) | `justfile:25-28`; `README.md:99` | READ IN CODE |
| Prerequisites: Docker Desktop with Compose ≥ 2.24.4, and `just`; the no-`just` line | `README.md:80-81, 96-100`; `docker-compose.mock.yml:8-9` | READ IN CODE |
| Open the URL, allow the microphone; half a second of speech starts the scripted turn | `README.md:89-90`; `fake.py:19` (`TRIGGER_BYTES`) | READ IN CODE |
| `/api/status` returns the provider's display name ("Scripted fake (mock mode)") | `src/web/server.py:47-48, 67` | READ IN CODE |
| `just up` checks the SSO sign-in, then starts `retrieve web` | `justfile:13-18` | READ IN CODE |
| "healthy in 15 s" with no AWS profile and an empty HOME (a warm-cache number) | commit `e1c28af` message | TEAM NOTES |
| Cold first run: minutes (two image builds) | reasoning: a fresh clone has no cached images | INFERRED (settle: L6) |
| Badge text "Mock mode · no AWS" | `src/web/index.html:23`; shown when `/api/status` says `mock` (`app.js:263-264`) | READ IN CODE |
| Scripted question | `src/voice/careonex_voice/providers/fake.py:20` | READ IN CODE |
| One real lookup call from the fake provider | `fake.py:59-62`; `docker-compose.mock.yml:4-5` | READ IN CODE |
| 14 bundled passages | `src/retrieve/careonex_retrieve/mock_corpus.json` (`passages`: 14) | MEASURED |
| `CAREONEX_MOCK=1` set only in the mock override | `docker-compose.mock.yml:7, 13, 18, 25` | READ IN CODE + MEASURED |
| `volumes: !reset []` keeps `~/.aws` out | `docker-compose.mock.yml:8-9, 15, 21` | READ IN CODE |
| Before `3fa3d40`: 9 default services; after: 2; all profiles: 9 | `git show 3fa3d40^:docker-compose.yml`; `docker compose config --services` | MEASURED |
| Old compose: `kb-sync` runs an ingestion job, `voice` defaults to a Nova smoke call; `data ingest extract chunk validate` touch S3; `voice` became `voice-smoke` in profile `smoke` | `3fa3d40^:docker-compose.yml` (`voice` `CAREONEX_VOICE_PROVIDER:-nova`); `src/kb-sync/careonex_kb/provision.py:147`; `docker-compose.yml:4, 114-115` | READ IN CODE |
| `just ui` already started `retrieve` + `web` in M2; web on `127.0.0.1` since then; retrieve on `"8080:8080"` until `49d9253` | commit `804cb13` (10-19); `docs/milestone4/team-tasks/README.md:24`; `3fa3d40^:docker-compose.yml` | READ IN CODE / TEAM NOTES |
| Retrieve published on `127.0.0.1:8080`, and why | `docker-compose.yml:101-104` | READ IN CODE |
| `web` on `127.0.0.1:8765`; health check on `/api/status` every 5 s | `docker-compose.yml:155, 158-162` | READ IN CODE |
| The M3 service deleted 2026-11-26 | `docs/milestone4/design.md:244-250`; `docs/testing.md:166` | TEAM NOTES |
| README still prints the URL and "stays up until M3 is graded" | `README.md:186-188, 335, 344, 350-351` (URL shown as `<SERVICE_URL>`) | READ IN CODE |
| Hostname committed in 8 places in 6 files | `e12_facts.sh` §8 (file:line only) | MEASURED |
| M4's purpose; due date; talk | `docs/milestone4/team-tasks/README.md:3-9` | TEAM NOTES |
| The course's five asks and the gaps on 11-19 (the GAP slot) | `docs/milestone4/team-tasks/README.md:15-27` | TEAM NOTES |
| The course's proof ask for the frontend is "a screenshot or demo"; the 60–90 s recording is the team's plan | `docs/milestone4/team-tasks/README.md:23, 232` | TEAM NOTES |
| Design doc: 777 lines, 14 sections, 4 Mermaid blocks | `docs/milestone4/design.md` | MEASURED |
| Recording still to be made | `design.md:774-777` | TEAM NOTES |
| 18 `data-testid`s (15 + 3) | `src/web/index.html`; `app.js:48, 70, 85` | MEASURED |
| `docs/milestone4/demo/` has 9 screenshots, 4 of a real Nova call | `ls` | MEASURED |
| CI triggers and permissions | `.github/workflows/ci.yml:7-14` | READ IN CODE |
| First CI run: all 14 green, 3 min 20 s, 7 system tests; per-job times | `docs/milestone4/ci/README.md:3-24` | TEAM NOTES |
| `ci-run.png`, `coverage-summary.png` missing | `ls docs/milestone4/ci` | MEASURED (`cicd-testing` §13) |
| `build` builds 8 images with `buildx bake`, never pushes | `.github/workflows/ci.yml:175-192` (targets at `:187`) | READ IN CODE |
| 14 checks = 1 lint + 9 unit + 1 coverage + 1 integration + 1 build + 1 system | `.github/workflows/ci.yml:21, 44-61, 116, 136, 175, 194` | READ IN CODE |
| 9 unit suites, 8 images: `reranker` (the SageMaker training package) has no Dockerfile; `ingest` reuses the `data` image | `ci.yml:53-61, 187`; `src/reranker/README.md:1`; `docker-compose.yml:31, 39` | READ IN CODE |
| No `secrets.`, `docker push` or `aws` in `ci.yml` | `e12_facts.sh` §7 | MEASURED |
| 653 collected / 654 reported unit; +116 evaluation; 10 integration; 11 system | `cicd-testing` §5; `docs/testing.md:43` (654), `:39-45` (the pyramid) | MEASURED / TEAM NOTES |
| Coverage 66–100 %, 86 % on retrieve (our API); 50 % floor | `docs/milestone4/ci/README.md:30` ("retrieve (the API) \| 1,861 \| 86%"); `ci.yml:81` | TEAM NOTES / READ IN CODE |
| "Would it catch…?" grid | what each level fakes (`design.md:763-765`; `justfile:14`); season errata C8 | INFERRED from READ IN CODE |
| What mock-mode system tests prove and don't | `design.md:763-765` | TEAM NOTES |
| Owner column | `README.md:222-226` | READ IN CODE |
| Plan owners and buddies (as role labels on screen, never names) | `docs/milestone4/team-tasks/README.md:71-75` | TEAM NOTES |
| Rehearsal idea; suggested talk (seven segments) | `docs/milestone4/team-tasks/README.md:470, 479-490, 492-500` | TEAM NOTES |
| Conny's own M4 items (`just demo`, mock override, web health check, retrieve's bind, the `fake` slot, the mock badge) | git: `e1c28af`, `cabdaab`, `49d9253`, `eacd413`, `f830a56`, `9604b41` | READ IN CODE (git) |
| Safe error states: two spaces → "Type a question of 2 to 1000 characters."; retrieve stopped → 502 `retrieve_unavailable` → "The knowledge search is not reachable right now…" | `tests/system/test_user_flows.py:90-102, 113-121`; `src/web/server.py:149-153`; `app.js:274-278` | READ IN CODE (stop-retrieve path INFERRED until run) |
| Four-step routine demo on `corpus.py` | `src/retrieve/careonex_retrieve/corpus.py:1-4`; `src/retrieve/tests/test_corpus_endpoint.py`; `design.md:574, 586` | READ IN CODE |
| Design-doc section lines | `grep -n '^## ' docs/milestone4/design.md` | MEASURED |
| §6–7 match the code row by row | `app-web` §12 | READ IN CODE (digest) |
| `depends_on` sentence vs `--no-deps` | `design.md:297`; `justfile:36-46` | READ IN CODE |
| "reranker on" framing vs reranker off locally | `design.md:398-399, 699`; `README.md:191-193` | READ IN CODE |
| "closed with code 1008" vs `close()` before `accept()` → 403 | `design.md:416, 614`; `src/web/server.py:220-224`; E3 `checks/ws_mock_call.py` | READ IN CODE + MEASURED |
| "holds frames back" vs dropped | `design.md:626`; `src/web/static/app.js:127-130` | READ IN CODE |
| Voice agent lives inside `web` | `design.md:257` (boxes table) | TEAM NOTES + READ IN CODE |
| `/ws/voice` messages | `design.md:611-645` | TEAM NOTES (checked in `app-web` §4, §12) |
| 10 candidates → 5; two Bedrock calls when a program is named | E4 brief; `cicd-testing` §9.2 (`bedrock.calls == [question] * 2`) | READ IN CODE / MEASURED (E4) |
| Foreign origin refused | `src/web/server.py:216-224`; `design.md:725-727` | READ IN CODE |
| M3: ECS Express, 1 Fargate task, 4 vCPU / 8 GB | `deploy/retrieve/README.md:12-17` (URL masked) | TEAM NOTES |
| ≈ $5.6–6.1/day; ≈ $170–185 / 30 days | `deploy/retrieve/README.md:57-72` | TEAM NOTES |
| "$50/month" (the contradiction) | `docs/milestone4/team-tasks/README.md:306` | TEAM NOTES |
| No Kubernetes / IaC anywhere | `e12_facts.sh` §6 | MEASURED |
| No IAM changes by the team | `AGENTS.md:44` | TEAM NOTES |
| M5 list | `design.md:767-772` | TEAM NOTES |
| `ruff format` deferred | `design.md:749`; `ruff.toml:3` | TEAM NOTES / READ IN CODE |
| Bridge unauthenticated → `127.0.0.1` only | `design.md:752` | TEAM NOTES |
| Runbook uses `SECRET_ARN` before defining it | `deploy/retrieve/README.md:184` vs `:277, 397` | READ IN CODE |
| Freeze 18:00, hash, Canvas by 22:00 ET | `docs/milestone4/team-tasks/README.md:3-4, 471` | TEAM NOTES |
| Required checks: request, `build` must be listed | `docs/milestone4/team-tasks/4-ci-github-actions.md:764-790` | TEAM NOTES |
| Whether protection is on | not recorded anywhere (`cicd-testing` §12) | unknown → G1 |
| `OPEN_ITEMS.md` dated 10-20, lists done items and a missing decision record | `docs/OPEN_ITEMS.md:1, 39-44`; `ls docs/decisions` | READ IN CODE + MEASURED |
| `AGENTS.md` still "Milestone 3 work" | `AGENTS.md:12` | READ IN CODE |
| `origin/main` at `71f2ec0` (11-23), 71 commits behind | `e12_facts.sh` §10 | MEASURED |
| M2 sample: JACC question via the CLI (not HTTP), 3 passages, 1,193 ms, no `rerank_*` fields | `docs/milestone2/sample-run/README.md:13`; E0 brief:17 | TEAM NOTES |
| M3 example: MLTSS body, `rerank_status` used, 545 ms | `src/retrieve/API.md:200-243` | TEAM NOTES |
| M4 mock reply: `rerank_status` default `not_requested` | `retriever.py:64`; E6/E4 measured reply | READ IN CODE / MEASURED (E6) |
| M4 added +531 code / +1,589 test lines | E2 brief (V-O3) | MEASURED (E2) |


## Errata stated in the video


1. **README, deleted service** (`README.md:186-188, 335, 344, 350-351`): still points at the M3 URL and promises it
   stays up. Fix: one sentence "deleted 2026-11-26 after grading; `just up` is the real app; M5 recreates it", and
   remove the URL. (Before 18:00 on 12-01.)
2. **Owner column** (`README.md:222-226`): not an error in itself; the team decides what it claims (details private).
3. **`design.md` four sentences**: §4.2 `depends_on` (fix: "the justfile runs the steps in order with `--no-deps`");
   §6.1 "reranker on" (fix: "reranker off locally; on only in the M3 deployment"); §7.3 "closed with code 1008"
   (fix: "refused at the handshake with HTTP 403"); §7.3 "holds frames back" (fix: "drops frames").
4. **Test counts**: 653 collected vs 654 reported; "8 slow training tests" = 7 SDK skips + 1 module skip.
5. **CI evidence** shows the first run (7 system tests); today 11; `ci-run.png` and `coverage-summary.png` missing (G1
   fills one).
6. **Cost**: "$50/month" vs the runbook's ≈ $170–185 per 30 days.
7. **`docs/OPEN_ITEMS.md`**: dated 2026-10-20; lists the M2 screenshot and M1 wireframes as still to write (both done)
   and `docs/decisions/rag-versus-prompt-only.md`, which was never written; it also cites a `CLAUDE.md` that is not in
   the repo.
8. **Runbook** (`deploy/retrieve/README.md:184`): `SECRET_ARN` used before it is defined; also says "two placeholders"
   where there are three (`:188`). Told in E8 and exercise 9, not in this episode's narration.
9. **Season 0 framing**: E0's "same `/retrieve` body in three milestones" — the M2 sample asked about JACC, not MLTSS.

---

