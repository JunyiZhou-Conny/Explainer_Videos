# CareOneX S2 E11 · One push: exercises and answers

Companion to the video (`script.md`, plan and evidence in `BRIEF.md` and `SOURCES.md`). Facts are for the CareOneX
repository, branch `milestone4` @ `b75a300` (2026-11-28). Nothing here needs AWS or costs money. The repository is
written `<owner>/AC215_CareOneX`.

The S08 frame labelled "exercise 3" points to exercise 3 below.

## Test yourself: answers

The recap (S19) shows these eight questions without answers. Each answer below rests on what the episode shows and on
the brief's evidence (READ IN CODE, TEAM NOTES or MEASURED, as tagged there).

1. **Three triggers, and the push that starts nothing.** Any pull request, a push to `main` or `milestone4`, and the
   manual "Run workflow" button (`workflow_dispatch`) (`ci.yml:7-11`). A push to a feature branch with no pull request
   starts nothing. The old `tests.yml` ran on every push, so every push to a branch with a PR ran twice (once as
   `push`, once as `pull_request`). What to do: open a draft PR on your first push, so the branch is checked through
   its PR.
2. **The job graph.** `lint` (21 s) first; then three lanes that need `lint`: `unit` ×9 (the matrix, 12–24 s each)
   followed by `coverage` (6 s, `needs: unit`), `integration` (18 s), and `build` (87 s) followed by `system` (84 s,
   `needs: build`). The critical path is **lint → build → system = 21 + 87 + 84 = 192 s (3 min 12 s)**. The first
   run took 3 min 20 s; the other ~8 s is runner start-up between jobs (INFERRED). Times: first run, TEAM NOTES
   (`docs/milestone4/ci/README.md:9-24`).
3. **1 + 9 + 1 + 1 + 1 + 1 = 14.** One `lint`, nine `unit` copies (data, extract, chunk, validate, kb-sync, retrieve,
   voice, web, reranker), one `coverage`, one `integration`, one `build`, one `system`: six jobs, fourteen checks,
   fourteen rented machines. **`coverage` never checks out our code** (no `actions/checkout`, `ci.yml:116-134`). It still
   works because it only downloads the nine `coverage.xml` artifacts the unit jobs uploaded and prints one table; jobs
   share nothing except what they upload.
4. **Lint, format, type-check.** We run **lint only**: ruff with rule sets `E`, `F`, `I` (`ruff.toml`) and ESLint with
   five bug rules for the page's JavaScript. Lint reads code without running it and flags things that are almost
   always bugs: an unused import (F401), an undefined name, a lambda given a name (E731), a variable called `l`
   (E741), an unused variable (`args` in `handleTool()`). A **formatter** would rewrite spacing and quotes; it is not
   enforced until M5 (it would have rewritten 159 of 198 files). A **type checker** would catch
   `def top_k() -> str: return 5`; nothing in CI checks type hints. Neither lint nor a type checker sees a misspelt
   word inside a string: that needs a test.
5. **The stand-ins, one line each.**
   - **moto**: an in-memory fake AWS (S3, S3 Vectors, Knowledge Base) that really stores and lists; unit tests of data,
     extract, chunk and validate.
   - **`Stubber`** (botocore): a scripted client that expects exact calls with exact parameters and fails on anything
     else; kb-sync, because moto has no data sources or ingestion jobs.
   - **monkeypatch** (pytest): swaps one function for one test and restores it after, e.g. the voice library's
     `retrieval._post_json` in `src/web/tests/`; used everywhere.
   - **`FakeBedrock`**: replaces Bedrock inside the real retrieve app in the integration tests, and keeps a diary
     (`bedrock.calls`) of every search it was asked for.
   - **the fake provider** (`FakeSession`): replaces Nova; it counts 16,000 bytes of audio (half a second) and then
     reads `SCRIPTED_QUESTION`; used in mock mode, in the bridge integration tests and in the system tests.
   - **mock mode**: a switch for the whole app (`docker-compose.mock.yml`: `CAREONEX_MOCK: "1"`,
     `CAREONEX_VOICE_PROVIDER: fake`, no `~/.aws` mount); retrieve answers from a mock corpus and refuses to create an
     AWS session; used by `just demo` and the `system` job.
6. **`bedrock.calls == []`** in `test_the_api_key_is_sent_and_enforced` proves that, when the client sends no key, the
   request is refused with 401 **before any billable Bedrock search**. A unit test cannot prove it because each unit
   suite runs only one side (the server's `require_api_key` called as a plain function; the client against a
   swapped-out HTTP call): only a test that runs the real client against the real server over real HTTP sees that the
   two sides agree on the header and that the refusal happens before the search.
7. **Three guards keep green honest.**
   - The **system-test conftest** (`tests/system/conftest.py:26-42`): with no app reachable, locally the 11 tests
     *skip* with a reason (exit 0), but when `CI` is set they *fail* (`pytest.fail`, exit 1), because a skip counts as
     green and an empty run in CI would prove nothing.
   - **pytest exit code 5**: asking for tests where there are none ("no tests collected", e.g.
     `pytest -m integration` in `src/voice`: 168 deselected) exits 5, and CI reads any non-zero exit as red.
   - The **mock-mode guard step** in the `system` job (`ci.yml:210-211`): `curl -fsS …/api/status` piped to an
     assert that `mock` is `True`; if the stack is not in mock mode the step fails on purpose.
   (A fourth, smaller guard: `--strict-markers` turns a misspelt marker into an error, so a test cannot silently fall
   into the wrong level.)
8. **What green cannot prove, and what covers it.** (a) That Nova hears a real voice and really calls the tool:
   the 50-case validation run, `just smoke --expect-tool lookup_program_info` with real Nova, and the screenshots of a
   real call (all by hand). (b) That Bedrock ranks the right passage first on the real index: `just reval` (the
   retrieval evaluation) and the live test `test_live_api.py` (5 tests, skipped unless `CAREONEX_API_URL` is set).
   (c) That the real key and real IAM permissions work: the live test against the deployed service. (d) The deploy
   image (`deploy/retrieve/Dockerfile`, model baked in) is never built in CI: it was built by hand. (e) Other browsers
   and real microphones: a manual check in Chrome and Edge. **Why no AWS keys in CI:** a secret in CI is readable by
   the code in every branch's PR and by every action it uses; our logins are personal 8-hour SSO sessions and a robot
   identity (an IAM user or an OIDC role) is an IAM change the team may not make; and a gate that costs money and
   goes red whenever Bedrock is slow is a bad gate. **CD would need** an AWS identity for GitHub (an OIDC role), then:
   build the deploy image with the model, log in to ECR, push, and tell ECS to roll out and wait until stable (the
   M3 runbook lines). It is on the Milestone 5 list.

## The in-video questions, with answers

| # | scene | question | answer |
| --- | --- | --- | --- |
| q1 | S01 | What would make the page print a different question? | Only editing `SCRIPTED_QUESTION` in the fake provider's file; no recording ever could. |
| P1 | S03 | The old `tests.yml` ran on every push. Why did `ci.yml` stop? | Every push to a branch with a PR ran twice (push + pull_request). Now a feature branch is checked through its PR: open a draft PR on your first push. |
| q2 | S05 | Why does `system` wait for `build`, but `integration` doesn't? | Integration runs Python in one process, no containers; the system job starts the Docker stack, which is pointless if an image does not build. |
| q3 | S06 | Would ruff catch `retreive` inside a URL string? | No: that is text, not a name. Lint checks names and structure; a test has to catch it. |
| P2 | S08 | Why would moto alone never catch a typo in `chunkingStrategy: NONE`? | moto has no data sources at all, and a fake stores whatever it gets; a `Stubber` holds the expected parameters and fails on any difference. |
| q4 | S09 | Coverage job red, every unit job green: possible? | Only if a report went missing; the coverage job reads files, it does not run tests. The 50 % gate lives in each unit job. |
| P3 | S11 | Both unit suites pass, yet retrieve answers every lookup with 401. Which test catches it? | `test_the_api_key_is_sent_and_enforced` and its typed-path twin. Each unit suite checks its own copy of the agreement; only a test that runs both ends compares the copies. |
| q5 | S12 | After a green run, where is the `retrieve` image CI built? | Nowhere: it was thrown away with the runner (no login, no push). |
| q6 | S13 | Which level is the only one where our real page JavaScript runs? | The system tests. |
| P4 | S15 | Locally the system tests skip; in CI they fail. Why? | A skip counts as green; in CI an empty run would look like success while proving nothing. Locally a skip with a reason is helpful. |
| P5 | S17 | Someone empties the real Bedrock knowledge base. Which of the 14 checks turn red? | None: CI never touches it (every search in CI is mock retrieve or FakeBedrock). The live test or `just reval`, run by hand, would catch it. |
| q7 | S18 | "CI/CD": which half do we have? | CI. The build job builds and never pushes; nothing deploys on merge. |

## Exercises (on your laptop, exact commands)

All from the repository root of a clean clone at `milestone4`, with `uv`, Docker and Node 22 installed (as in the
README). **Exercises 1–7 need no AWS and cost nothing** (exercise 7 downloads Chromium, ~150 MB). **Exercise 8 reads
GitHub, read-only, free.** No exercise calls AWS. Do the "break it" steps on a throwaway branch and restore with
`git checkout -- .` afterwards.

1. **Read the graph yourself (offline).**
   ```bash
   grep -nE '^  [a-z]+:$|needs:|timeout-minutes:|fail-fast|cancel-in-progress' .github/workflows/ci.yml
   ```
   Draw the six jobs and their `needs:` arrows; add the first run's times from `docs/milestone4/ci/README.md`. Which
   chain is the critical path? (Answer: lint → build → system, 192 s.)
2. **Lint like CI, then break it (offline).**
   ```bash
   just lint                                        # = uvx ruff@0.16.9 check … and npx eslint@10.15.0 src/web/static
   for d in src/*/ tests/integration tests/system; do uv lock --check --directory "$d"; done
   echo "import os" >> src/retrieve/careonex_retrieve/mock.py && uvx ruff@0.16.9 check src/retrieve; git checkout -- src/retrieve
   ```
   Expected (MEASURED): "All checks passed!", ESLint silent, 11 lock checks pass; then **two** findings —
   `mock.py:55:1: E402 Module level import not at top of file` and `mock.py:55:8: F401 [*] os imported but unused`
   (`Found 2 errors.`), because the appended import is both last and unused. Why does
   ruff say nothing about a misspelt word inside a string?
3. **Coverage like CI, and kb-sync before M4 (offline).**
   ```bash
   just cov kb-sync careonex_kb                     # 47 passed, 100 %
   uv run --directory src/kb-sync pytest -q tests/test_provision.py tests/test_config.py --cov=careonex_kb --cov-report=term
   ```
   Expected (MEASURED): 100 %, then **42 %** with only the old files (`cli.py` 0 %, `provision.py` 50 %). Open
   `src/kb-sync/tests/test_provision_steps.py:199-214`: change `"NONE"` to `"FIXED_SIZE"` in `expected` and rerun — the
   `Stubber` fails on a *parameter*, which moto could not have told you. Restore the file.
4. **Count honestly, and see exit 5 (offline).**
   ```bash
   for d in src/*/; do printf '%-10s ' "$(basename "$d")"; uv run --directory "$d" pytest --collect-only -q -m "not integration and not system" | tail -1; done
   uv run --directory src/reranker pytest -q -rs -m "not integration and not system" | tail -4
   uv run --directory src/voice pytest -q -m integration; echo "exit=$?"
   ```
   Add up the first list (653). Read the reranker's skip reasons (7 SDK + 1 module). The last line prints `exit=5`:
   why does CI treat that as red?
5. **Integration: break the agreement, not the code (offline; on a throwaway branch).**
   ```bash
   just test-integration -v                                     # 10 passed, about 3 s
   git switch -c tmp/drift
   sed -i 's/headers\["x-api-key"\]/headers["x-retrieve-key"]/' src/voice/careonex_voice/knowledge/retrieval.py
   sed -i 's/get_header("X-api-key")/get_header("X-retrieve-key")/' src/voice/tests/test_retrieve_client.py
   uv run --directory src/voice pytest -q tests/test_retrieve_client.py   # 4 passed
   uv run --directory src/retrieve pytest -q tests/api/test_auth.py       # 5 passed
   just test-integration                                                  # 2 failed, 8 passed (one sees the 401, the typed path the bridge's 502)
   git checkout -- . && git switch - && git branch -D tmp/drift
   ```
   Expected (MEASURED in a copy of the tree): both unit suites green, the two API-key integration tests red. (On macOS
   use `sed -i ''`.) Now try a *careless* rename (change only `retrieval.py`): which suite notices first, and why is
   that not enough on its own?
6. **Count the Bedrock searches (offline).** Open `tests/integration/test_bridge_to_retrieve.py:88-91` and
   `test_voice_to_retrieve.py:30`. Run `just test-integration -k "in_order or returns_retrieves"`. Explain why one test
   expects two searches and the other one.
7. **Be the robot (offline; Docker; downloads Chromium once).**
   ```bash
   just down; just test-system                          # no app: 11 skipped, each with a reason
   CI=true just test-system; echo "exit=$?"             # same situation, but as CI sees it: errors, exit 1
   just demo                                            # mock mode, no AWS, ~15 s
   just test-system                                     # 11 passed
   just test-system --headed --slowmo 300 -k voice_call # watch the robot hand; listen: you hear the 440 Hz reply tone
   ls tests/system/screenshots/
   just down
   ```
   Then: `curl -s http://localhost:8765/api/status` while `just demo` runs — which field does CI's guard read?
8. **Is our merge door locked? (GitHub, read-only, free; needs `gh auth login` with access to the private repo.)**
   ```bash
   H=$(git rev-parse origin/milestone4)
   gh api "repos/<owner>/AC215_CareOneX/commits/$H/check-runs" --jq '.check_runs[] | [.name, .conclusion] | @tsv'
   gh api repos/<owner>/AC215_CareOneX/branches/milestone4/protection --jq '.required_status_checks.contexts' ; echo "exit=$?"
   ```
   Count the check names (14?) and their conclusions. A 404 "Branch not protected" means GitHub does not block a red
   merge; a 403 means only an admin (Nadir) can read it. Either way, write down what you found for the M4 hand-in.

---

## Answers to the exercise questions

1. The critical path is lint → build → system, 21 + 87 + 84 = 192 s.
2. A misspelt word inside a string is text (data), not a name. Lint checks names and structure, so only a test that
   uses the string can catch it.
3. The `Stubber` fails on a *parameter* (`"FIXED_SIZE"` against the expected `"NONE"`). moto could not have told you:
   it has no data sources, and a fake stores whatever it is sent.
4. Exit code 5 means "no tests collected". CI treats every non-zero exit as red, so a selection that matches nothing
   cannot pass as green.
5. With a careless rename (only `retrieval.py`), the voice client's own unit test (`test_retrieve_client.py`, which
   asserts the header it sends) goes red first. That is not enough on its own: a consistent rename on one side (code
   plus its own test) keeps that suite green, as the first part of the exercise shows. Only the integration test
   compares both sides.
6. The bridge test's scripted question names a program (MLTSS), which adds a second, curated-pin search, so it expects
   two searches (`[fake.SCRIPTED_QUESTION] * 2`). The voice-to-retrieve test's query names no program, so it expects one.
7. The guard reads the `mock` field of web's `/api/status`, and it must be `true`.
8. No fixed answer: the result depends on the live repository settings. Write down what the two commands print.

## Cheat sheet: read `ci.yml` in five minutes

Line numbers are for `.github/workflows/ci.yml` at `milestone4` @ `b75a300` (READ IN CODE, from the brief's SOURCES).

| Lines | What it is | One sentence |
| --- | --- | --- |
| 1-4 | header comment | No job has AWS credentials; tests use moto, `Stubber`, fakes and mock mode; `just` is not on the runners, so each step names the recipe it mirrors. |
| 7-11 | `on:` | Every pull request, pushes to `main`/`milestone4`, and the manual button. |
| 13-14 | `permissions: contents: read` | The run's `GITHUB_TOKEN` can read code but not push, comment or release. |
| 16-18 | `concurrency:` | One group per PR (a new push cancels the older run); one group per run id for branch pushes (never cancelled). |
| 21-42 | `lint` | ruff 0.16.9, the lock-file loop, ESLint 10.15.0, three `docker compose config -q`; timeout 5 min. |
| 44-114 | `unit` | Matrix of 9, `fail-fast: false`, `testing` placeholder keys, uv cache keyed on `uv.lock`, `uv sync --frozen`, pytest `-m "not integration and not system"` with `--cov-fail-under=50`, summary, artifacts kept 7 days; timeout 10 min. |
| 116-134 | `coverage` | `needs: unit`, no checkout, downloads `unit-*`, prints one table; timeout 5 min. |
| 136-173 | `integration` | One Python project, `-m integration`, ten tests, real HTTP to the real retrieve app with `FakeBedrock`; timeout 10 min. |
| 175-192 | `build` | `needs: lint`; buildx bake of 8 compose targets, one cache scope per image; no login, no push; timeout 20 min. |
| 194-261 | `system` | `needs: build`; `COMPOSE_FILE` with the mock overlay, `up --build --wait --wait-timeout 180`, the mock guard, Playwright, failure artifacts, `down` always; timeout 20 min. |

## Mini-task for the M4 hand-in

Run exercise 8 (the brief's G1-a and G1-b: check-run conclusions on the final `milestone4` hash, and the branch's
required checks). Write the result in two lines for the team, for example: "Final hash: 14/14 checks green." and
"Required checks on `milestone4`: <list> / not set (404) / only an admin can read (403)." Print only the fields the
commands select; do not paste full JSON (it can list user logins) or run URLs of the private repository.
