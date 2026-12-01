# Sources · CareOneX S2 E11 — One push: fourteen green checks, and what green proved

Every on-screen fact rests on one of these. Paths are relative to the CareOneX repo
(`<owner>/AC215_CareOneX`) at `milestone4` @ `b75a300` (2026-11-28) unless marked. Condensed from the
fact-checked table in `BRIEF.md` § SOURCES, which keeps the full line-by-line list.
"digest" = `season2/digests/cicd-testing.md`. Measurements were taken offline on 2026-11-30, with no AWS.

Tags: **READ IN CODE** (line read in the repo), **TEAM NOTES** (the team's own docs), **MEASURED** (run or
counted locally), **INFERRED** (reasoned, not observed), **illustration** (a drawn picture, not a capture).

## The hook and the fake microphone (S01)

| Fact | Source | Tag |
| --- | --- | --- |
| Chromium fake-media flags, mic permission, 1280 × 800, 10 s `expect` | `tests/system/conftest.py:17, 45-69` | READ IN CODE |
| Voice-call test: two transcript lines, `data-tool`, 5 sources | `tests/system/test_user_flows.py:27-53` | READ IN CODE |
| Fake provider: 16 kHz, `TRIGGER_BYTES`, scripted question, one real lookup with `program: "MLTSS"`, 440 Hz tone | `src/voice/careonex_voice/providers/fake.py:1-6, 18-28, 51-78` | READ IN CODE |
| WAV words; WAV format mono, 16-bit, 16 kHz, 5.3 s | `src/voice/careonex_voice/smoke.py:3-4`; `wave` module | READ IN CODE; MEASURED |
| Bridge test sends 8,000 silent samples | `tests/integration/test_bridge_to_retrieve.py:42-65` | READ IN CODE |
| "playing our recorded question" | `docs/milestone4/design.md:715` | TEAM NOTES (gentle erratum) |

## The workflow (S02–S05)

| Fact | Source | Tag |
| --- | --- | --- |
| Header: no job has AWS credentials; moto, Stubber, fakes; mock mode; `just` not on runners | `.github/workflows/ci.yml:1-4` | READ IN CODE |
| Triggers, `permissions: contents: read` | `ci.yml:7-14` | READ IN CODE |
| Concurrency group per PR / per run id, cancel only for PRs; why not per branch | `ci.yml:16-18`; `docs/testing.md:216-217`; `4-ci-github-actions.md:591` | READ IN CODE; TEAM NOTES |
| `tests.yml` history 10-19 → 11-26 (7 → 8 → 9 services + compose check) | `git log -- .github/workflows/` (`57575f1`, `804cb13`, `c132bdf`, `efe1057`) | READ IN CODE (git) |
| `lint`, `unit` (9-way matrix, `fail-fast: false`, uv cache on `uv.lock`), summary, artifacts kept 7 days | `ci.yml:21-114` | READ IN CODE |
| `coverage`, `integration`, `build` (bake 8 targets, no login, no push), `system` jobs and their `needs` | `ci.yml:116-261` | READ IN CODE |
| No `secrets.` and no login/push step | grep at `b75a300` | MEASURED |
| Timeouts 5/10/5/10/20/20; default 6 hours | `ci.yml:23, 48, 120, 139, 178, 197`; `4-ci-github-actions.md:609` | READ IN CODE; TEAM NOTES |
| First run: PR #23, 2026-11-26, all passed, 3 min 20 s, per-job times | `docs/milestone4/ci/README.md:3-24` | TEAM NOTES |
| Critical path 192 s; all jobs 374 s; 16 billed minutes; ≈ 125 runs a month on Free | arithmetic on the above; `4-ci-github-actions.md:632-633` | MEASURED (arithmetic) |

## Lint, unit tests, doubles, coverage (S06–S09)

| Fact | Source | Tag |
| --- | --- | --- |
| ruff rules E, F, I; ESLint five rules; 122 → 99 auto-fixed → 23 hand fixes | `ruff.toml:1-13`; `eslint.config.mjs:1-26`; `4-ci-github-actions.md:150-170` | READ IN CODE; TEAM NOTES |
| Real lines from the ruff fix commits | `git show 57f064b`, `git show 032bcb1` | READ IN CODE (git) |
| Unit counts 201/168/131/47/33/32/24/10/7 = 653; evaluation 116 in retrieve's job | digest §5 (`--collect-only`, 2026-11-30); `ci.yml:83-85` | MEASURED (digest) |
| 654 rows in junit.xml = 653 + one skipped module | `src/reranker/tests/test_train_slow.py:12`; digest `-rs` | MEASURED |
| Markers and `--strict-markers` | `src/retrieve/pyproject.toml:50-56` | READ IN CODE |
| `test_auth.py`, `require_api_key`, 401 `unauthorized` | `src/retrieve/tests/api/test_auth.py:11-34`; `.../api/auth.py:18, 27-33` | READ IN CODE |
| "fake AWS, run everything else" and its three reasons; pyramid table | `docs/testing.md:41-45, 62-69` | TEAM NOTES |
| moto fixture; moto 5.2.5 limits; Stubber `create_data_source` | `src/chunk/tests/conftest.py:13-16`; `4-ci-github-actions.md:651-652`; `src/kb-sync/tests/test_provision_steps.py:199-214` | READ IN CODE; TEAM NOTES |
| Coverage per service; kb-sync 41 % → 100 % with Stubber; 42 % measured without | `docs/milestone4/ci/README.md:26-38`; `docs/testing.md:200`; local run | TEAM NOTES; MEASURED |
| web `--cov=.` omit table; 82 % without it | `src/web/pyproject.toml:33-35`; `4-ci-github-actions.md:288` | READ IN CODE; TEAM NOTES |

## Integration, build, mock mode (S10–S13)

| Fact | Source | Tag |
| --- | --- | --- |
| Integration conftest: uvicorn in a thread on a free port, `FakeBedrock`, voice client | `tests/integration/conftest.py:1-65`; `fakes.py:13-25` | READ IN CODE |
| 10 integration tests pass in 2.70 s | local run, 2026-11-30 | MEASURED |
| Key sent and enforced; 401; `bedrock.calls == []`; the typed path's 502 | `test_voice_to_retrieve.py:33-40`; `test_bridge_to_retrieve.py:129-137` | READ IN CODE |
| Curated search beside the main one (two Bedrock calls) | `src/retrieve/careonex_retrieve/retriever.py:415, 440` | READ IN CODE |
| Drift experiment: header renamed → unit green, integration 2 failed / 8 passed | throw-away copy of the tree, 2026-11-30 | MEASURED |
| 9 compose services, 8 with `build:`; CI builds 8 images, deploy image by hand | `docker compose config`; `ci.yml:187`; `deploy/retrieve/README.md:95-96` | MEASURED; READ IN CODE |
| System job rebuilds without the build cache | `ci.yml:208-209` | INFERRED |
| Mock override `CAREONEX_MOCK`, `volumes: !reset []`; mock tripwires | `docker-compose.mock.yml:7-21`; `src/retrieve/careonex_retrieve/config.py:16-23`; `src/web/server.py:210-211` | READ IN CODE |
| Live test: 5 tests, skipped unless `CAREONEX_API_URL` | `src/retrieve/tests/api/test_live_api.py:3, 14` | READ IN CODE |

## Browser tests, red runs, limits, CD (S14–S18)

| Fact | Source | Tag |
| --- | --- | --- |
| 11 system tests (10 functions, one ×2); `data-testid` only | `tests/system/test_user_flows.py`; `--collect-only` | READ IN CODE; MEASURED |
| Skip locally, fail when `CI` is set: 11 skipped / 11 errors | `tests/system/conftest.py:26-42`; local runs | READ IN CODE; MEASURED |
| Hold / forge / 403 / blank / late reply / 20 s timeout; one `wait_for_timeout(500)` | `test_user_flows.py:77-163` | READ IN CODE |
| Origin allow-list, 403 `forbidden_origin` | `src/web/server.py:34, 104-105` | READ IN CODE |
| `system-failure` artifact, only on failure, 7 days; laptop twins of each check | `ci.yml:219, 230-241`; `justfile:111-118, 163-169` | READ IN CODE |
| `--expect-tool` smoke and real-Nova screenshots are not in CI | `src/voice/careonex_voice/smoke.py:9, 152`; `docs/milestone4/demo/*-real.png` | READ IN CODE |
| Why CI never gets AWS credentials; required checks; branch protection unrecorded | `4-ci-github-actions.md:619-625, 764-788`; digest §12 | TEAM NOTES; MEASURED |
| M5 list (deploy on merge, `ruff format`); the four hand-run deploy lines | `docs/milestone4/design.md:767-772`; `deploy/retrieve/README.md:169, 172, 282-283` | TEAM NOTES; READ IN CODE |
| Errata card (8 vs 7+1 skipped, 654 vs 653, 7 vs 11 system tests, "no sleeps") | `BRIEF.md` § Errata 1–3, 5 | MEASURED; TEAM NOTES |

Drawn pictures (browser window, runner "robot", trace timeline, run page) are **illustrations**, tagged as
such on screen. No AWS account was touched; no identifiers (account id, hostnames, KB ids, e-mails,
handles) appear in this episode.
