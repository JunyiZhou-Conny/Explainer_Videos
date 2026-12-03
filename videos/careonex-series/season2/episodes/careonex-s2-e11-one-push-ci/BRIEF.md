# Brief · CareOneX S2 E11 — One push: the microphone heard a question about Medicaid, the page printed a question about MLTSS, and fourteen checks went green. What did green prove?

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E11"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates), `docs/STYLE_GUIDE.md`,
the reference episode `videos/git-branch-pointer/` and the AC215 brief skeleton (`videos/ac215-l18-apis-frontend/BRIEF.md`).
Facts: the season digest `cicd-testing` (all of it), `containers-local` §6, `app-web` §8, `history` §1.3 and §5.1 rows
3–5, and the CareOneX repository at **`milestone4` @ `b75a300`** (2026-11-28, "Merge pull request #26"). Every
on-screen fact is in **SOURCES** below with its tag.

**This episode needs no AWS at all, and that is its point.** CI runs on GitHub's machines with placeholder keys. Every
frame can be re-enacted on a laptop (MEASURED) or read from the workflow file and the tests (READ IN CODE), plus the
team's record of the first CI run (TEAM NOTES). The only live captures are **GitHub** reads (`gh api`, read-only,
free) and a local `just demo` + `just test-system`; nobody logs into AWS for E11.

**Where the season plan, the team docs and the code disagree, the code (and a measurement) wins; say the difference
on screen, kindly.** Measurements added for this brief on 2026-11-30 (tag MEASURED), all offline, no AWS, run from a
read-only checkout at `b75a300` with the virtual environments placed outside the repository (`UV_PROJECT_ENVIRONMENT`),
`PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider` and `COVERAGE_FILE` outside the tree, so nothing was written into
the repo (checked with `git status --ignored`): the 10 integration tests (10 passed in 2.70 s); the system tests'
collection (11) and their skip-vs-fail behaviour with and without `CI=true`; the `-m integration` exit code inside a
service (5); kb-sync coverage with and without the M4 `Stubber` files (100 % vs 42 %); ruff, ESLint, the 11 lock
checks and `docker compose config`; the WAV's format; arithmetic on the team's job timings; and one **contract-drift experiment** in a throw-away copy of
the tree (outside the repository, deleted afterwards): the voice client's header renamed from `x-api-key` to
`x-retrieve-key` *together with its own unit test* — voice's 4 client tests pass, retrieve's 5 auth tests pass, and
exactly two integration tests fail (8 passed, 2 failed): `test_the_api_key_is_sent_and_enforced` sees retrieve's 401
directly; its typed-path twin `test_the_api_key_travels_on_the_typed_path_too` goes through the web bridge, which turns
retrieve's 401 into a 502 for the page, so it fails on `allowed.status_code == 200` seeing a 502
(`tests/integration/test_bridge_to_retrieve.py:136-137`). Unit-test counts per service
are the `cicd-testing` digest's MEASURED `--collect-only` run of the same day.

| topic | season plan / digests / team docs | what the code or a measurement says (use this) |
| --- | --- | --- |
| Unit-test count | README, `docs/testing.md:43`, `docs/milestone4/ci/README.md`: **654** | `--collect-only` gives **653**; CI's JUnit file reports **654** because a module-level skip counts as one skipped item but is not a collected test (reranker 131 vs 132). MEASURED (digest). Explain it **once**, in S07 (the JUnit sheet with one GREY module row); everywhere else on screen say "653 unit tests" with a small footnote "(654 in CI's results file)" |
| "8 slow training tests skipped" | `docs/testing.md:48-49`; `docs/milestone4/ci/README.md:20` | **7** tests skipped because the `sagemaker` SDK is not installed (`src/reranker/tests/test_pipeline_definition.py:181`, `importorskip("sagemaker")`) **+ 1** module skip of `test_train_slow.py` (`:12`, `importorskip("sentence_transformers")`), which holds only 2 slow tests. MEASURED (`-rs`, digest). The total is right, the label is wrong |
| System tests in the CI evidence | `docs/milestone4/ci/README.md:24`: "7 Playwright tests" | **11** today (10 functions, one parametrized twice). The evidence page records the *first* run (PR #23, 11-26); Marco's PR #25 (11-27) added four, each with its feature (`d55a162`, `c4021fa`, `fa6dae7`, `09549d7`). MEASURED: `--collect-only` → 11. No run with 11 is recorded in the repo: capture G1 |
| Evidence images | plan A6 asks for `ci-run.png` and `coverage-summary.png` (`4-ci-github-actions.md:794-795`) | **Neither exists**; `docs/milestone4/ci/` holds only `README.md` and `system-screenshots/` (5 PNGs). MEASURED (`ls`). Capture G1-c fills them |
| "No sleeps" | `docs/testing.md:238-239` | One deliberate `page.wait_for_timeout(500)` (`tests/system/test_user_flows.py:144`, "checking that nothing happens"). Defensible — you can't wait for an absence — but it is a sleep. Errata card |
| "Real HTTP" in the bridge integration test | digest §9.2: "the real web bridge … over real HTTP" | Precisely: the test talks to the **bridge in-process** through FastAPI's `TestClient` (`test_bridge_to_retrieve.py:70, 46`), and the bridge's voice session calls **retrieve over real HTTP** on a `127.0.0.1` port served by a real uvicorn thread (`tests/integration/conftest.py:28-44`). One hop is a real socket, the other is not. Say it that way |
| What the fake mic "says" | `design.md:715`: "Chromium's microphone path (playing our recorded question)" | True, and misleading: the WAV asks "My mother lives in New Jersey. Does Medicaid pay for someone to come to the house to help her?" (`src/voice/careonex_voice/smoke.py:3-4`), but the fake provider **never listens**; it counts 16,000 bytes and records its scripted MLTSS question (`providers/fake.py:19-20, 51-57`). The hook |
| The CI mock guard | `ci.yml:210-211` "Refuse to test anything but mock mode" | It reads **web's** `/api/status`, whose `mock` flag is web's own env var (`src/web/server.py:68`). retrieve's mock state is guaranteed by the same override file and by `config.session()` raising in mock mode (`src/retrieve/careonex_retrieve/config.py:21-23`) — and the runner has no AWS keys anyway. READ IN CODE |
| kb-sync 41 % → 100 % | `docs/testing.md:200` | 100 % MEASURED today (217 lines, 0 missed). With only the pre-M4 test files (`test_provision.py`, `test_config.py`) at `b75a300`: **42 %** (217 lines, 126 missed; `cli.py` 0 %, `provision.py` 50 %). MEASURED. Show "41 % (team, on `milestone3`) ≈ 42 % (re-measured)" |
| Owners vs authors | plan: CI = Caroline (`4-ci-github-actions.md:3`), integration/system tests = Helen (`5-integration-system-tests.md:3`) | Helen's account authored the first integration test, the pipeline test and the Playwright project on 11-23 (`78f1e25`, `00c6c54`, `3e4a552`); Marco's account authored ruff (`db41fc8` … `b5ec887`) and the four new browser tests (PR #25). `ci.yml`, coverage, the kb-sync `Stubber` tests, the bridge integration tests, the browser tests' main file and the evidence page were committed under **Conny's** account on 11-26 (`efe1057`, `e3601e0`, `76fec1b`, `4262791`, `1384460`, `2889892`). READ IN CODE (git). Framing: "you shipped this; here is what it does"; how the work was split is INFERRED, settled by asking the team |
| "A rename on one side passes both unit suites" | SEASON2 ponder 3; E9 P4 answer (SEASON2 E9 ponder 4 still states the old claim; the season pass should reword it to "each side's unit test checks its own copy; only a test that runs both ends together checks the copies against each other (see E11)") | Only if the rename also updates that side's own unit test — which is what a careful developer does. `src/voice/tests/test_retrieve_client.py:21-25` sets `CAREONEX_RETRIEVE_API_KEY` and checks the `X-api-key` header by name, so a careless one-sided rename *is* caught by voice's unit test. The precise claim: **each unit suite checks its side against its own copy of the contract; only the integration test checks the two copies against each other.** MEASURED (the drift experiment above). Say it that way |
| One or two Bedrock calls per lookup | `src/retrieve/API.md`, a voice comment: one | **Two** whenever a program with a curated summary is named: `bedrock.calls == [fake.SCRIPTED_QUESTION] * 2` (`test_bridge_to_retrieve.py:91`) vs **one** for a question that names none (`test_voice_to_retrieve.py:30`). READ IN CODE; MEASURED (both pass). Season erratum C3 |
| `workstream 4` summary in the team README | build via `docker compose build`; concurrency "on the same branch"; "moto doesn't cover S3 Vectors" | The final design uses `docker buildx bake`, **per-PR** groups (pushes to `milestone4` never cancelled), and moto 5.2.5 *does* cover S3 Vectors but not data sources or ingestion jobs (`4-ci-github-actions.md:591, 603, 651-652`). TEAM NOTES; the README summary predates them |
| The system job's cache | — | INFERRED: `system` rebuilds `retrieve` and `web` with plain `docker compose up --build` (`ci.yml:209`), without the `build` job's GHA cache — the `build` job's images are thrown away with its runner. The team calls this intentional: "exactly as `just demo` does" (`4-ci-github-actions.md:605`). Settle: count `CACHED` in the system job's log (G1-d) |
| Runner-minutes per run | team guess "about 20 runner-minutes per run" (`4-ci-github-actions.md:632-635`) | Arithmetic on the first run's per-job times: **374 s ≈ 6.2 minutes of machine time**; with "each job rounded up to a whole minute" (same doc) that is **16 billed minutes** (lint 1 + nine unit jobs 1 each + coverage 1 + integration 1 + build 2 + system 2: `build` 87 s and `system` 84 s each round up to 2). MEASURED arithmetic on TEAM NOTES; settle with G1-e (`…/timing`) |
| 3 min 20 s | `docs/milestone4/ci/README.md:4` | The critical path is `lint` 21 s → `build` 87 s → `system` 84 s = **192 s = 3 min 12 s**; the other ~8 s is runner start-up between jobs (INFERRED). MEASURED arithmetic |
| Live test Bedrock calls | `test_live_api.py:7` "three per run" | `docs/testing.md:148-149` says six (each question names a program). The doc is newer; minor, footnote only |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply (season 1 E2 and E6; AC215 L5). She knows what `/retrieve` returns.
- From this season: E3's page, its `data-testid`s and its states, and the `/ws/voice` messages; E4's tool call and
  the curated search that makes a second Bedrock call; E6's images, Compose, health checks and **mock mode** (the dress
  rehearsal with two stand-ins); E9's API key with two names. E11 is where all of those are *checked by a robot*.
- She produced the AC215 lecture videos: L9 (three kinds of test, formatter vs linter, pytest, markers, uv + just, the
  silent skip), L21 (`ci.yml` anatomy, "every job starts empty", gates as exit codes, branch protection), L23 (CI vs CD,
  secrets and the runner). So she has seen every generic idea here; what she lacks is the map onto **our** `ci.yml` and
  **our** tests.

What she finds murky (her words): "the infrastructure … and the frontend backend is still murky … In particular for
Milestone 4 where we will be submitting a lot of stuff, I don't fully understand what we are doing actually." M4
deliverables 3 (CI), 4 (tests and coverage) and 5 (test documentation) are exactly this episode. And the commits that
created `ci.yml`, the coverage setup, the kb-sync tests and the browser tests' main file are recorded under her own
account on 11-26 (TEAM NOTES/git). Framing everywhere: **"you shipped this; here is what each line does."** Never imply
she typed something she can't recall; where it matters, the episode says INFERRED and shows the command that settles it.

**The belief to break, gently:** "Green CI means the voice agent works." Green means *our code paths work together
with AWS faked everywhere*. It says nothing about whether Nova hears, whether Bedrock ranks well, or whether real keys
and IAM work. The hook proves it in one frame: the microphone asked about Medicaid, the page printed MLTSS, and the
test passed — **correctly**.

**The second belief to break:** "CI/CD is one thing, and it's about the cloud." We have **CI only**, and it touches no
cloud: GitHub rents throwaway Linux machines (one per job: fourteen per push), builds eight images and throws them away. CD (deploy on merge) needs AWS
credentials in GitHub, which needs an IAM change the team cannot make; it is Milestone 5.

**After the video, Conny can:**
1. **Read `ci.yml` with the CI vocabulary**: triggers (every PR, pushes to `main`/`milestone4`, a manual button),
   runner, job, step, action, matrix, `needs`, cache, artifact, summary, per-PR concurrency, `permissions: contents:
   read`, and *no* `paths:` filter, on purpose.
2. **Draw the job graph with real timings**: `lint` → `unit` ×9 → `coverage`; `integration`; `build` (8 images) →
   `system`. 1 + 9 + 1 + 1 + 1 + 1 = **14 checks**, 3 min 20 s on the first run, and name the critical path.
3. **Tell lint, format and type-check apart**: ruff `E`/`F`/`I` and ESLint's five bug rules; formatting deferred to
   M5; no type check; why `.git-blame-ignore-revs` exists.
4. **Place our numbers on the pyramid**: 653 unit tests (654 in CI's results file; +116 evaluation), 10 integration
   (the real retrieve app on uvicorn with `FakeBedrock`), 11 system (Playwright, `data-testid`s, a fake mic, a faked
   clock), 5 live (skipped).
5. **Name the test doubles and where each is used**: fakes (moto's mini-S3, `FakeBedrock`, the fake voice provider),
   stubs (botocore `Stubber`), monkeypatch, and mock mode as a whole-app switch. The rule: **"fake AWS, run everything
   else."**
6. **Read coverage honestly**: line, not branch; executed, not checked; the 50 % floor; retrieve 86 %; kb-sync 41 % →
   100 % with `Stubber`; the `coverage` job that has no checkout and only downloads nine `coverage.xml` files.
7. **Explain one integration test** (`test_the_api_key_is_sent_and_enforced`: the key is sent and enforced, a 401
   before any billable search, `bedrock.calls == []`) and the test that counts **two** Bedrock calls per MLTSS question.
8. **Explain the red-on-purpose guards**: `"mock": true` checked first; system tests *fail* rather than skip when
   `CI=true`; `pytest -m integration` with zero matches exits 5.
9. **Say what green cannot prove** (Nova's ears, Bedrock's ranking, real IAM and keys) and what covers it instead
   (validation runs, real-Nova screenshots, the manual live test); why CI has no AWS credentials *by design*; what CD
   would need (an OIDC role: an IAM change) and that it is M5; and that whether required checks are set is **unknown**
   (one `gh api` call settles it).

---

## The hook (S01)

The system test `test_a_voice_call_end_to_end` (`tests/system/test_user_flows.py:27-53`) starts a real Chromium with
three flags (`tests/system/conftest.py:49-53`):

```text
--use-fake-ui-for-media-stream                     accept the microphone prompt without a click
--use-fake-device-for-media-stream                 a fake capture device instead of real hardware
--use-file-for-fake-audio-capture=…/question.wav   what the fake device "hears", looped
```

`question.wav` is a person saying *"My mother lives in New Jersey. Does Medicaid pay for someone to come to the house
to help her?"* (`src/voice/careonex_voice/smoke.py:3-4`; mono, 16-bit, 16 kHz, 5.3 s, MEASURED). The test then
asserts (`test_user_flows.py:39`):

```python
expect(messages.first).to_contain_text("What is the income limit for MLTSS in New Jersey?")
```

…and passes. Before the card, the two sentences stand side by side with every word they share struck through: only
"New Jersey" is shared; nothing else overlaps. One GREY line: "MLTSS = New Jersey Medicaid's long-term-care program"
(so the viewer doesn't read the transcript as a clever paraphrase). Then the setup that makes it unmistakable (former
q1): *play silence instead of the recording — the same MLTSS question comes back* (the integration test does exactly
that: it feeds the bridge `b"\x00\x00" * (fake.TRIGGER_BYTES // 2)`, 8,000 silent samples, and the call's question is
`fake.SCRIPTED_QUESTION`; `test_bridge_to_retrieve.py:55, 85`). Card: *"The microphone asked about Medicaid.
The page says MLTSS — the same question silence gets. The test is green. Bug?"* Held open
until the end of S01: no — the fake provider counts **16,000 bytes** (half a second of 16 kHz, 16-bit audio) and then
reads its script (`providers/fake.py:19-20, 51-57`). It never listens. **This episode is about exactly where "real"
stops** — and the closing frame of the episode answers the opposite question: what would have to be true for that
transcript to be *heard*.

---

## Prerequisites and links

| Before E11 | Why |
| --- | --- |
| **S2 E6** (one line of code) | images, `docker compose`, health checks and `--wait`, the mock override as a transparent sheet, `just demo`: E11's `build` and `system` jobs are E6 Part 2 run by a robot |
| **S2 E3** (from your mouth to Nova) | the page, its states, its `data-testid` names, the `/ws/voice` messages (`status`, `ready`, `transcript`, `tool`): the system tests assert exactly these |
| **S2 E4** (the tool call and back) | `lookup_program_info`, the curated search and its ponder "how many Bedrock searches?" — closed by an integration test here. *Helpful, not required:* S11 restates the one fact it needs in two sentences, because the M4 fast track skips E4 |
| **S2 E9** (one HTTPS request) | "two names, one key" and its ponder 4 "why do the names differ?" — closed by an integration test here. *Helpful, not required:* S11 restates the two variable names and the header, because the M4 fast track skips E9 |

**Order note (resolved 2026-12-01):** the M4 fast track now runs E0 → E6 Part 2 → **E3 → E11** → E12 (≈ 2 h 10 min),
so E3's page, its `data-testid`s and `/ws/voice` come first. S14's one-line definitions of `data-testid` and the
WebSocket stay as a safety net for viewers who jump straight here.
| Optional: S2 **E2** | where `tests/`, `.github/` and the evaluation scripts sit in the 21,154 lines |

**Course versions (GREY tags; generic theory linked, not re-taught):**

| Idea | AC215 video, chapter | Used in |
| --- | --- | --- |
| Three kinds of test, and a gate | L9 `ac215-l09-ci-testing`, 02:55 | S08 (the pyramid) |
| Formatter vs linter | L9, 06:43 | S06 |
| pytest, under the hood | L9, 09:12 | S07 |
| The system test and the silent skip | L9, 13:18 | S15 (the CI guard) |
| uv, just, and two failing tests (guest lecture: exactly our toolchain) | L9, 18:11 | S07 |
| All green, and the mask is wrong | L9, 22:30 | S16 (what green can't prove) |
| The CI loop and the workflow file | L21 `ac215-l21-cicd-github-actions`, 03:24 | S03 |
| When does the pipeline wake up? | L21, 05:21 | S03 |
| Six jobs, one graph | L21, 06:57 | S05 |
| Build once; every job starts empty | L21, 12:36 | S04, S09, S12 |
| Gates speak in exit codes | L21, 14:49 | S07, S15 |
| Three test jobs, three altitudes | L21, 16:17 | S08, S13 |
| Branch protection: from report to gate | L21, 25:40 | S17 |
| CI, CD, and who presses release | L23 `ac215-l23-final-cicd`, 18:17 | S17 |
| Secrets and the runner | L23, 21:53 | S16 (why no AWS keys in CI) |

**Prepares:** E12 (deliverables 3–5 as the TF will see them; TF questions 6, 9 and 10; G1 as a pre-submission check).

---

## Length and parts

~32 minutes final. Narration **~4,300 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm) ≈ 24.7 narration minutes;
× 1.3 for code panels, terminals, diagrams and ponder timers ≈ 31–33 minutes. Word budgets per scene are targets (±15 %).

- **Part 1 = S01–S09, "From push to unit tests"** (~2,010 words, ~15.5 min): the hook, the born-on beat, the runner, the
  concurrency lanes, the job graph, lint, unit tests and their doubles, coverage.
- **Part 2 = S10–S18 (incl. S15b), "From real HTTP to a real browser"** (~2,290 words, ~16.5 min): integration tests,
  eight images and no shelf, the reality bands, the robot hand on the mouse, reading a red run, what green can't prove,
  the CD we don't have, recap.

**The seam** is the pyramid itself: Part 1 climbs to the top of the *bottom* layer (one function at a time, everything
around it faked); Part 2 climbs the two upper layers, where several real pieces meet. Part 1 ends on a clean frame:
the job graph with `lint`, nine `unit` cards and `coverage` lit WHITE-green, and `integration`, `build`, `system`
still grey; a caption "653 unit tests, each checking one piece. None of them has ever seen two pieces talk." Part 2 opens on
those three grey boxes lighting up one by one.

---

## Colours (season table, applied)

| meaning here | colour / shape |
| --- | --- |
| a GitHub runner (one per job) | WHITE outline box tagged "GITHUB RUNNER", drawn, used, then **dissolved** (particles) at job end; never BLUE |
| our code: the nine services, the page, the bridge, retrieve | BLUE boxes; the voice agent as a lighter-BLUE LIBRARY box inside `web` |
| the laptop (for `just demo`, `just test-system`) | GREY laptop frame |
| stored things that survive a runner: the uv cache, the Docker layer cache (GHA scopes), artifacts (`coverage.xml`, `junit.xml`, screenshots) | GREEN folded-corner boxes in a strip labelled "GitHub storage" *outside* every runner |
| AWS (Bedrock, Nova, S3, ECR, ECS) | ORANGE; in this episode always **dashed with a "FAKE" tag** when a stand-in plays it (moto's mini-S3, `FakeBedrock`, the scripted provider, mock retrieve's 14 passages), and **solid but greyed out behind glass** where CI never reaches (real Nova, real Bedrock, ECR) |
| HTTP hops, ports, URLs, the WebSocket | PINK (REST = one arrow out and back; WebSocket = a held-open double line) |
| a request in flight | YELLOW token on a PINK arrow; responses with a status badge (200 WHITE, 401/403/502 RED) |
| checks: passed / failed / skipped / cancelled | WHITE tick on a green chip / RED cross / GREY dash / GREY slash with "cancelled" stamp (the only GREEN-on-chip use, kept small; GREEN otherwise means "stored") |
| the season's question | YELLOW query strip "What is the income limit for MLTSS in New Jersey?" |
| the WAV's real question | WHITE speech bubble "…Does Medicaid pay for someone to come to the house…?" (a person's words, never YELLOW: the system never hears them) |
| identity: the `GITHUB_TOKEN` (read-only badge), the missing AWS hat | WHITE; the token as a visitor badge "contents: read"; the AWS hat drawn as an empty peg with a RED "IAM change — not ours" tag |
| money: Actions minutes on a private repo | GOLD coin tags on the runners (minutes), never on AWS (there is none) |
| bugs, red checks, stale doc lines | RED |
| INFERRED | PURPLE filled tag with a note |
| person lanes on the calendar ribbon | Nadir GOLD · Caroline PINK · Junyi `#9FB4FF` · Marco TEAL · Helen GREY · "Claude" WHITE dashed (lanes only) |

Never TEAL for boxes (Marco's lane colour). GitHub's web UI is drawn as a schematic `illustration` of the Checks tab
and run graph unless G1-c supplies a redacted screenshot of *our* run page; code panels use the kit's `code_panel()`.

---

## Running example

- **The push**: PR #23 (`m4/ci` → `milestone4`), commit `7efe4f2`, 2026-11-26, the first run of `ci.yml`: every job
  passed, 3 min 20 s, no AWS credentials (`docs/milestone4/ci/README.md:3-24`). Its per-job times are the episode's
  numbers. The run URL is never shown (private repository; drawn as `<RUN_URL>`).
- **The question**: the YELLOW MLTSS strip, here as the **fake provider's script** (`fake.py:20`) and the exact
  request it makes through the real tool code: `POST http://retrieve:8080/retrieve` with `{"query": "What is the
  income limit for MLTSS in New Jersey?", "top_k": 5, "search_mode": "baseline", "program": "MLTSS"}` (digest §15.1,
  `fake.py:60`, `retrieval.py:77-88`).
- **The key**: the practice string `integration-key` that the integration test sets on both sides
  (`test_voice_to_retrieve.py:35, 39`) — never anything that looks like a real key.
- **The AWS account inside an error**: `FakeBedrock` raises an error whose message contains AWS's *documentation
  example* account ARN (`tests/integration/fakes.py:22-25`). On screen it is always drawn `arn:aws:bedrock:us-east-1:
  <EXAMPLE_ACCOUNT_ID>:knowledge-base/<FAKE_KB>` — a 12-digit number never appears, even a public example.
- **Placeholders**: `<RUN_URL>`, `<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>`, `<KB_ID>`. Git authors on screen by first name
  only.

---

## Visual set pieces (the 3Blue1Brown part)

Class names for `scenes/common.py`; shared ones (`JobDAG`, `RealityBands`) go to `careonex_kit.py` in the season
toolkit PR (V-L, V-M).

- **`TwoQuestions` (S01).** Left: a WHITE person glyph speaks the WAV's question into a microphone; the bubble's text
  flows as a waveform ribbon (16 kHz, drawn as a strip of bars) into a Chromium window. Middle: the ribbon passes the
  page (BLUE), the WebSocket (PINK double line), the bridge (BLUE) and enters a BLUE-light box "FakeSession" with a
  **byte counter** on its face counting up `0 → 16,000`. The waveform is *swallowed* — it never reaches a "words" slot;
  a GREY "ears" icon on the box is crossed out. At 16,000 the counter flashes, a YELLOW script card slides out of a
  drawer labelled `SCRIPTED_QUESTION` and lands in the page's transcript. Under the counter, small text: "16,000 Hz ×
  2 bytes × 0.5 s". INFERRED beat (PURPLE): "roughly the first half-second of the recording — 'My moth—' — is all that
  arrived before the script took over."
- **`BornOn` (S02).** The season's calendar ribbon (09-29 → 12-01) with person lanes. Two file icons drop onto it:
  `tests.yml` on 10-19 in Nadir's GOLD lane (36 lines: a 7-service matrix, `pytest -q`, a compose check), then grows
  two matrix cards (web, same day, so 8 services at M2; reranker 11-06, 9 by M3); on 11-26 in Conny's lane, `ci.yml`
  (261 lines) replaces it with a short dissolve. Between them, small date chips on 11-23 in their lanes: ruff, test
  seeds, mock mode (dates only; the lane colour carries the person).
  Milestone stamps M2 / M4 on the two files.
- **`RunnerLife` (S03–S04).** A horizontal timeline of one job on one runner. A WHITE "GITHUB RUNNER" box materialises
  empty (`ubuntu-latest`, "fresh VM, nothing installed"), then fills step by step: `checkout` (our code slides in),
  `setup-uv` (a GREEN cache box from the "GitHub storage" strip *above* the runner is restored, keyed on a sticky note
  `src/retrieve/uv.lock`), `uv sync --frozen`, `pytest` (a progress bar), "summary" (a Markdown card floats up to the run
  page), `upload-artifact` (a GREEN `coverage.xml` box rises into the storage strip). Then the runner **dissolves**;
  only the GREEN boxes in the storage strip remain. A WHITE visitor badge on the runner's chest: `GITHUB_TOKEN ·
  contents: read`. A second runner below shows the same life for `coverage` — it starts empty, *never checks out*, and
  only pulls nine GREEN boxes down.
- **`ConcurrencyLanes` (S04).** Two swim lanes. Lane 1 "PR #23 · group `ci-23`": push 1 starts a run; push 2 arrives
  (a new commit dot); run 1 gets a GREY "cancelled" stamp and a slash; run 2 continues. Lane 2 "`milestone4` pushes ·
  group `ci-<run id>`": three merges in five minutes, three runs, each in its own group-coloured box, all run to the end.
  An inset (TEAM NOTES `:591`) shows the rejected alternative, "one group per branch": a group holds one running + one
  waiting run, so the middle merge's run ends "cancelled" with no result — a RED "the submitted commit has no result".
- **V-L · `JobDAG` (S05; reused E12).** Six job nodes on a time axis (seconds, 0 → 200). `lint` 0–21 s; from its right
  edge three `needs:` arrows fan out: a stack of nine `unit (…)` cards (each card's width = its time, 12–24 s), then
  `coverage` (6 s); `integration` (18 s); `build` (87 s) → `system` (84 s). Each node's border shows its `timeout-minutes`
  as a faint ghost length (5/10/5/10/20/20) that dwarfs the real bar ("GitHub's default would be 6 hours"). A YELLOW
  highlighter traces the **critical path** `lint → build → system` = 192 s and a bracket "3 min 12 s + ~8 s of runner
  start-ups = 3 min 20 s" (INFERRED for the 8 s). A counter in the corner ticks the checks: 1 + 9 + 1 + 1 + 1 + 1 = 14;
  when it completes, a second line: "= 14 rented machines, none of which can see another's disk". GOLD coin tags on
  the runners (see S05's cost beat).
  Beat for `fail-fast: false`: one unit card turns RED; the eight siblings keep running (with `true` they would get the
  GREY cancelled slash — shown as a ghost).
- **`ThreeLenses` (S06).** A short snippet stitched from **our own before-lint code**, each line labelled with its
  file: `import hashlib` (never used; `src/chunk/careonex_chunk/experiment.py:9` before `57f064b`, removed by `--fix`);
  `put = lambda key, body: s3.put_object(Bucket=BUCKET, Key=key, Body=body)` (`src/data/tests/test_snapshot.py`, before
  `032bcb1`); `l = sub.add_parser(name, help=help_)` (`src/data/careonex_data/cli.py`, before `032bcb1`); plus one
  invented line tagged `illustration`, a wrong type annotation (`def top_k() -> str: return 5`). Three lenses slide
  over it in turn: **lint** (ruff lights the unused import `F401`, the lambda `E731`, the ambiguous name `l` `E741`;
  then the real after-hunks drop in: the line deleted, `def put(key, body): return …`, `subparser = …`), **format**
  (would re-space and re-quote; GREY "not enforced until M5" stamp), **type-check** (only this lens notices the
  `illustration` line; GREY "no type checker in CI" stamp). A fourth mini-lens for ESLint over a `app.js` snippet: `args` assigned and never used in `handleTool()`
  (the first real finding, on `milestone3`). Then a **commit-blame strip**: a file's blame column shows "ruff" on 74
  files' import lines after the auto-fix; `.git-blame-ignore-revs` lifts that commit out and the real authors drop back in.
- **Test pyramid with strips (S07, S08; reused S13, S16).** Three layers with real numbers and a "real | faked" strip
  beside each: **unit** 653 (+116 evaluation; small footnote "654 in CI's results file") — "real: one function; faked: everything it
  calls"; **integration** 10 — "real: our code, our HTTP, FastAPI's validation; faked: Bedrock, S3"; **system** 11 —
  "real: containers, the page, Chromium, its mic path, the WebSocket; faked: Bedrock and Nova (mock mode)". A dotted
  satellite off to the side: **live** 5 (skipped) — "real Bedrock, by hand, never in CI". Run times beside each layer
  (≈ 15 s, ≈ 2.7 s, ≈ 8 s + `just demo`; TEAM NOTES/MEASURED).
- **`DoublesBench` (S08).** A workbench with three stations. (1) **moto, the toy kitchen**: a dashed ORANGE mini-S3
  inside a glass dome; `put_object("raw/x.html")` drops a GREEN card into it; `list_objects_v2` really returns the
  card. (2) **`Stubber`, the switchboard with a script**: a real boto3 client (BLUE-grey) with a queue of index cards
  in front of it; each card has the *exact* expected call and parameters (`list_data_sources {knowledgeBaseId: KB1,
  maxResults: 100}`, `create_data_source {… chunkingStrategy: "NONE" …}`) and a canned reply. A call that matches pops
  the top card; a call with a different parameter makes the card flash RED ("Stubber: expected … got …"). `
  assert_no_pending_responses()` is a final check that the queue is empty. Between stations 1 and 2, **moto's coverage
  card for our calls**: S3 ✓ · S3 Vectors ✓ · Knowledge Base ✓ · data sources ✗ · ingestion jobs ✗
  (`4-ci-github-actions.md:651-652`, TEAM NOTES). (3) **monkeypatch, the swap**: drawn inside `web`'s BLUE box, in the
  nested lighter-BLUE **LIBRARY** box "voice agent (careonex_voice)" — *not* on the bridge — one function plug, the voice
  agent's lookup helper `retrieval._post_json`, pulled from its socket and a fake plug (`fake_post`) pushed in for one
  test; at test end the original snaps back. Label: "the test lives in `src/web/tests/`; the helper lives in the voice
  library that runs inside web". Above the bench, a sign: "fake AWS, run everything else".
- **`NineToOne` (S09).** Nine WHITE runners in a row, each dissolving and leaving one GREEN `coverage.xml` box in the
  storage strip; a tenth runner (`coverage`) appears with **no code inside** (an empty checkout slot crossed out),
  pulls the nine boxes down, reads two attributes off each (`lines-valid`, `line-rate`) and prints one Markdown table.
  Then a **coverage heat map** of retrieve: its files as rectangles sized by statements (1,861 total), shaded by the
  share run; caption "86 % = 1,594 of 1,861 lines *ran*. Not 'were checked'." A two-line demo panel: a test that calls
  `f(x)` and asserts nothing still turns `f`'s lines green.
- **`IntegrationRig` (S10–S11).** Inside one WHITE runner: a pytest process box (BLUE outline). In it, a background
  thread lane runs **the real retrieve app on uvicorn** on a free `127.0.0.1` port (a PINK door with "free port");
  beside it, a dashed ORANGE `FakeBedrock` plugged into the app's `_runtime` socket, with a **call log** clipboard
  (`calls = []`). The voice agent's `retrieval` module (light BLUE) is pointed at the door. Each `lookup(...)` sends a
  YELLOW token over a real PINK HTTP arrow; the clipboard gets a line per Bedrock search. Beside the arrow, a second
  hop drawn for contrast: the bridge tests' `TestClient` call into the bridge as a **direct function call** (a plain
  WHITE arrow, no PINK), labelled "in-process: no network", next to the real PINK arrow labelled "real socket".
  At the two ends of the PINK arrow, **three labelled layers** stacked like a sandwich: (1) **the variable** each side
  reads — `CAREONEX_RETRIEVE_API_KEY` on the client ("sends"), `CAREONEX_API_KEY` on the server ("compares"), tagged
  "may differ"; (2) **the header on the wire**, `x-api-key`, drawn once on the arrow itself, tagged "must match";
  (3) **the value**, `integration-key`, tagged "must match". The drift experiment later breaks layer 2 only.
- **`EightDishes` (S12).** A kitchen (the `build` runner): `docker buildx bake -f docker-compose.yml` reads the compose
  file as a menu with 9 services, 8 with `build:` (`ingest` reuses `data`'s image, drawn as a plate shared). Eight pots
  cook in parallel; each pot draws pre-chopped ingredients from its own labelled GREEN drawer in "GitHub's cache"
  (one drawer per image) and puts leftovers back. No cache flags on screen as code. A ninth recipe card sits on the
  counter **uncooked**: `deploy/retrieve/Dockerfile` ("the image M3 actually deployed: retrieve with the cross-encoder
  and a model folder baked in"), with a GREY tag "not built in CI". Then the eight finished GREEN crates are carried
  toward a door labelled "ECR — the shelf" (ORANGE, greyed behind glass): the door has **no key** ("no login step") and
  the crates **dissolve with the runner** ("no push step"). Small inset: the `system` job's own kitchen cooking
  `retrieve` and `web` again from scratch (PURPLE INFERRED: "without the build job's cache").
- **V-M · `RealityBands` (S13; reused E12).** The real chain, left to right, as season-style boxes: Person → mic →
  Chromium page (JS, mic worklet) → WebSocket `/ws/voice` → web bridge → `VoiceSession` → **provider** (Nova | fake) →
  tool `lookup_program_info` → HTTP `POST /retrieve` → retrieve (key check, validation) → **search** (Bedrock KB |
  mock corpus | `FakeBedrock`) → answer back. Four horizontal bands slide in, one per level; in each band the boxes
  that run *for real* are solid and the rest are dashed "FAKE": **unit** (web's `test_mock_mode.py`: bridge +
  `VoiceSession` + fake provider real, `_post_json` swapped — the band stops before the PINK HTTP arrow); **integration**
  (bridge in-process, fake provider, **real HTTP**, real retrieve app, `FakeBedrock`); **system** (Chromium, page, mic
  worklet, real WebSocket over TCP, both containers, fake provider, real HTTP across the Docker network, retrieve with
  the mock corpus); **live (manual)** (a dotted line from a terminal straight to retrieve and real Bedrock, skipping
  every voice box). "Where reality ends" is drawn as **two** dashed vertical boundaries — a left one on the speech side
  and a right one on the search side — that **move apart** as the level goes up: in the unit band they nearly touch
  around the bridge; in the integration band they enclose lookup → HTTP → retrieve (Nova and Bedrock both outside);
  in the system band they enclose Chromium → … → retrieve. Two boxes stay outside every band, haloed: **Person's
  words → Nova** and **real Bedrock ranking** (except the dotted live line).
- **`RobotHand` (S14–S15).** A Chromium window at 1280 × 800 with the CareOneX page (schematic; the real CI screenshots
  `docs/milestone4/ci/system-screenshots/*.png` can be placed in a frame). A WHITE robot hand moves the cursor; every
  element it touches lights a small label with its `data-testid` (`start-call`, `connection-pill`, `tool-call`,
  `transcript-message`, `sources-tab`, `source-item`, `end-call`). A cassette labelled `question.wav` plugs into the
  microphone (the fake-media flags). Then three "page-edge" tricks, each drawn at the window's network edge: a hand that
  **holds** an `/api/ask` envelope (the spinner keeps spinning), a hand that **forges** a 502 envelope (the error box
  appears), a hand that **gags** the WebSocket (`route_web_socket`, a silent double line). The clock trick: a wall clock
  over the page; `clock.install()` puts a hand on it; `fast_forward("00:21")` spins it 21 seconds in one frame while a
  real stopwatch beside it barely moves; the page's pill turns "Unavailable".
- **`GreenLimits` (S16).** The 14 green chips in a row; above them, a ledger with two columns: "Green proves" (the page,
  the bridge, the WebSocket, the tool call, the API contract, the key check, every image in `docker-compose.yml` builds
  (8)) and "Green cannot prove" (Nova hears and speaks — and really calls the tool; Bedrock ranks well on the real
  index; real IAM and the real key; the deploy image — `deploy/retrieve/Dockerfile`, with the model baked in — is not
  built in CI; ECR/ECS; other browsers and real microphones). Each "cannot" row has an arrow to what covers it
  instead: the 50-case validation run, `just reval`, the live test, the real-Nova screenshots, **`just smoke
  --expect-tool lookup_program_info`** (a real Nova call that must use the tool and send its result back; run by hand
  with AWS, never in CI — `src/voice/careonex_voice/smoke.py:9, 152`, `justfile:58-59`), the M3 runbook's hand build
  of the deploy image (`deploy/retrieve/README.md:95-96`), a manual check in Chrome and Edge.
- **`MissingHalf` (S17).** The CI → CD conveyor. CI half (drawn, lit): push → runner → 14 checks → "merge". CD half
  (dashed, unlit): "assume an AWS role" → "build the deploy image with the model" (`deploy/retrieve/Dockerfile` +
  the model folder, `deploy/retrieve/README.md:95-96`: *not* one of the eight CI already builds) → `docker login` to
  ECR → `docker push ac215-retrieve:<sha>` → `aws ecs
  update-express-gateway-service` → `wait services-stable`. Each CD station is labelled with the **runbook line** a
  person ran by hand in M3 (`deploy/retrieve/README.md:95-96, 169, 172, 282, 283`). The first station has an empty hat peg:
  "OIDC role for GitHub — an IAM change (AGENTS.md rule 4)". A milestone stamp "M5" on the whole dashed half. Below, a
  door "merge into `milestone4`" with a lock labelled "required checks?" and a PURPLE "unknown — G1-b settles it".

## Journey tracker (top strip)

Seven hops, the current one lit: **push → runner → lint → unit (+coverage) → integration → build → system**, with a
small eighth box, dashed, **→ deploy (M5)**. In S13 the strip briefly becomes the `RealityBands` axis.

---

## Scene plan

Each scene: **SHOW** (what is on screen, precise enough for a Manim author), **SAY (intent)** (the narration's plain
meaning; the script writes the words), **TOY** (the real code / config / command, quoted, `path:line` at `b75a300`),
**TAG**, and approximate seconds (words ÷ 174 × 60, ×1.3 for animation, plus ponder timers). Born-on beats and
milestone stamps are part of SHOW. Every terminal is a MEASURED re-enactment from 2026-11-30 or an `illustration` of
the TEAM NOTES first run.

### Part 1 · From push to unit tests

**S01 · The microphone that hears one thing (~250 words, ≈ 112 s) — `s01_hook.py` · `TwoQuestions`.**
- SHOW: Title card with the calendar ribbon (cursor on 11-26, "M4"). A Chromium window; the three launch flags typed
  into a GREY terminal as a `code_panel()` from `conftest.py:49-53`. The WHITE speech bubble with the WAV's question.
  `TwoQuestions` runs: waveform into the page, over the WebSocket, into `FakeSession`, the byte counter to 16,000, the
  script card drops, the transcript line appears: "What is the income limit for MLTSS in New Jersey?". A green check
  chip "`test_a_voice_call_end_to_end` · passed". The two sentences side by side, shared words struck through (only
  "New Jersey" survives), with the GREY line "MLTSS = New Jersey Medicaid's long-term-care program". Then the silence
  beat: the WAV cassette swapped for a flat line; the same MLTSS question comes back (the integration test's 8,000
  silent samples, `test_bridge_to_retrieve.py:55, 85`). Card: "Medicaid in — or silence in. Same MLTSS out. Green. Bug?" (3 s). Then the reveal:
  `fake.py:19-20` and `:51-57` in a code panel, `TRIGGER_BYTES = SAMPLE_RATE * 2 // 2` circled; the ears icon crossed.
  Journey tracker appears with "push" lit.
- SAY (intent): set up the puzzle — a robot opens a real browser, plugs a recording into its microphone, and a
  person's voice asks about Medicaid paying for help at home. The page prints a different question — about MLTSS, New
  Jersey Medicaid's long-term-care program, sharing no words with the recording but "New Jersey" — and the test
  passes. Feed it silence instead and the very same question comes back. So it isn't a paraphrase. That is not a bug; it is a design decision. The voice in mock mode is a ventriloquist's dummy: it
  counts half a second of sound, then says its line. Everything around it — the page, the microphone code, the
  WebSocket, the bridge, the tool call, the HTTP lookup — is real. Promise: by the end you will know, for every one of
  our 14 checks, exactly what is real and what is a stand-in, why there is no AWS anywhere in it, and what "green"
  can and can't promise a TF.
- TOY: `tests/system/conftest.py:14, 49-53`; `tests/system/test_user_flows.py:39`; `src/voice/careonex_voice/providers/fake.py:18-20, 51-57`;
  `src/voice/careonex_voice/smoke.py:3-4` (the WAV's words).
- TAG: READ IN CODE; MEASURED (WAV: 1 channel, 16-bit, 16 kHz, 5.3 s); INFERRED (PURPLE) "the first ~0.5 s of the
  recording is all that arrived before the script" — reason: the counter fires at 16,000 bytes of 16 kHz PCM16; settle:
  log `len(pcm_bytes)` per frame in a local run (exercise 7 variant) — not needed for the claim that it never listens.
- Quick check q1 (3 s, after the reveal; the old silence question became the setup above): *"So what would make the
  page print a different question?"* — "Only editing `SCRIPTED_QUESTION` in `fake.py`. No recording ever could."

**S02 · From `tests.yml` to `ci.yml` (~170 words, ≈ 76 s) — `s02_born_on.py` · `BornOn`.**
- SHOW: `BornOn` ribbon. The original `tests.yml` (36 lines) in a code panel with lines 6-8 (`on: push / pull_request`)
  and 17-20 (`AWS_ACCESS_KEY_ID: testing`) highlighted: "the fake keys were there from day one". Matrix cards grow (web
  10-19 the same day → 8 services at M2; reranker 11-06 → 9 services by M3). Then 11-23 chips; then 11-26 the dissolve
  into `ci.yml` (261 lines) with the six job names fanning out. A small counter: "tests.yml: 2 jobs, 10 checks by M3
  (9 services + compose) · ci.yml: 6 jobs, 14 checks". Chips carry **dates only** (10-19, 11-06, 11-23, 11-26); the
  lane colour shows whose account; the "what should I say about my commits" part is S18's "your files" card.
- SAY (intent): the born-on beat. CI didn't arrive in M4 from nothing: since Milestone 2 a tiny file ran every
  service's tests offline on every push, with fake keys already. M2 started it with seven services and added the page
  the same day; M3 added the reranker. M4 rebuilt it from
  scratch in one week: lint rules first (11-23), mock mode the same evening, test seeds from Helen, and on 11-26 the
  new `ci.yml` — committed under your account — with six jobs and a browser in it. The old file also had a quirk worth
  remembering for S03: it ran twice per push to a PR.
- TOY: `git show 57575f1:.github/workflows/tests.yml` (first version, lines 1-36: `on: push: pull_request:`, matrix
  of 7, `pytest -q`, `docker compose config -q`); `git show origin/milestone2:.github/workflows/tests.yml` (8 services:
  web added in `804cb13`, 10-19); `git show c132bdf:.github/workflows/tests.yml` (9 services + `compose-config`); `git log --format='%h %ad %an %s' -- .github/workflows/` (57575f1 10-19, 804cb13 10-19,
  c132bdf 11-06, efe1057 11-26); `README.md:354` ("in M3 this was `tests.yml`").
- TAG: READ IN CODE (git); TEAM NOTES (owners: `4-ci-github-actions.md:3`, `5-integration-system-tests.md:3`).

**S03 · A robot with a clean room (~220 words, ≈ 100 s + 8 s ponder) — `s03_runner.py` · `RunnerLife`.**
- SHOW: `ci.yml:7-14` in a code panel: `on: pull_request:`, `push: branches: [main, milestone4]`, `workflow_dispatch:`,
  `permissions: contents: read`. Three trigger icons (PR, push to two named branches, a "Run workflow" button) each
  start a run. A fourth icon "push to `m4/foo` with no PR" hits a wall: nothing starts (shown, not narrated — the
  ponder asks why). Then `RunnerLife`, first half:
  the empty runner, checkout, setup-uv with the cache box restored, `uv sync --frozen`. The visitor badge `contents:
  read` on the runner. A sticky note: "`just` isn't installed on the runners — each step names the recipe it mirrors"
  (`ci.yml:4`). **P1** timer.
- SAY (intent): a workflow is a recipe GitHub follows when something happens. Ours wakes for three things: any pull
  request, a push to `main` or `milestone4`, and a button. Each job gets a brand-new rented Linux machine — a hotel room,
  clean on arrival, wiped at checkout — so nothing from your laptop, and nothing from yesterday's run, can make it pass by
  accident. It downloads our code, installs exactly the lock file, and its token can only *read* the code: it can't
  push, comment or release.
- TOY: `.github/workflows/ci.yml:1-4, 7-14, 22, 25-28, 76-77`; `4-ci-github-actions.md:589` (the trigger "why", the
  draft-PR rule), `:611-614` (the TF answer "does CI run on every push?") and `:616-617` ("`just` isn't installed on
  the runners").
- TAG: READ IN CODE; TEAM NOTES. Course version: AC215 L21, 05:21 "When does the pipeline wake up?"; 12:36 "every job
  starts empty".
- **PONDER P1** (8 s): *"The old `tests.yml` ran on every push. Why did `ci.yml` stop doing that?"* → Every push to a
  branch with a PR ran twice — once as `push`, once as `pull_request` — doubling the minutes. Now pushes trigger CI only
  on `main` and `milestone4`; a feature branch is checked through its pull request, so open a draft PR on your first
  push (`4-ci-github-actions.md:611-614`).

**S04 · Lanes, and what survives a runner (~130 words, ≈ 60 s) — `s04_lanes.py` · `ConcurrencyLanes` + `RunnerLife` (end).**
- SHOW: `ci.yml:16-18` (the `concurrency` expression) above `ConcurrencyLanes`. Then back to `RunnerLife`: summary card
  floats up, artifacts rise to the GREEN storage strip, the runner dissolves; caption "only caches and artifacts
  survive". `retention-days: 7` tag on the artifacts.
- SAY (intent): two small rules make the runs trustworthy. A new push to a PR cancels that PR's stale run — no point
  finishing a test of code you've replaced. But every push to `milestone4` gets its own group, so a merge's run is never
  cancelled: the commit we submit always has a result. And when a job ends, its machine is destroyed; only two things
  outlive it — the cache, to make the next run faster, and the artifacts, the reports it leaves behind for seven days.
- TOY: `ci.yml:16-18, 105-114`; `docs/testing.md:216-217`; `4-ci-github-actions.md:591` (why not one group per
  branch), `:602` (7 days: private repo storage).
- TAG: READ IN CODE; TEAM NOTES.

**S05 · The job graph (~300 words, ≈ 135 s) — `s05_jobdag.py` · V-L `JobDAG`.**
- SHOW: Journey tracker lights "lint → unit → integration → build → system". `JobDAG` builds node by node with the
  first run's times, the `needs:` arrows labelled, the matrix stack of nine cards, the timeout ghosts, the critical-path
  highlighter and the 14-check counter ("and 14 rented machines"). A GOLD tag beside the timeout ghosts (the cost
  beat, below). Code chips appear next to each arrow: `needs: lint` (`:46, :137, :176`),
  `needs: unit` (`:117`), `needs: build` (`:195`); `strategy.fail-fast: false` (`:50`); the matrix `include` list
  (`:52-61`) with `kb-sync → careonex_kb` circled ("the folder isn't `careonex_kb_sync`"). The `fail-fast` beat.
- SAY (intent): six jobs, fourteen checks. Lint goes first because it's cheap: twenty-one seconds, and if the code
  doesn't even parse cleanly there's no point renting nine more machines. Then three lanes at once. The unit job is one
  definition copied nine times by a matrix — one copy per service, each with its own check name, so a red `unit
  (voice)` tells you exactly where to look — and one failing copy doesn't cancel the others. Coverage waits for all
  nine. Integration runs alongside. Build makes all eight images, and only if they build does the system job start the
  app and open a browser. Read the clock: the whole run took 3 min 20 s, and almost all of it is one chain — lint, build,
  system: 192 seconds. The unit tests, all nine, are a side street. Timeouts: GitHub would let a stuck job run for six
  hours; ours stop at 5, 10 or 20 minutes, because a hung `--wait` would burn the month's minutes. Fourteen checks are
  fourteen rented machines, none of which can see another's disk.
- Cost beat (GOLD tag, on screen, one spoken sentence): "≈ 16 billed minutes per run → about 125 runs a month on Free
  (2,000 minutes)". Ceiling if every job hung to its own timeout: 5 + 9×10 + 5 + 10 + 20 + 20 = **150 minutes**; with
  GitHub's 6-hour default instead: 14 × 360 = **5,040 minutes** — more than two months of the free allowance from one
  push. (Both are ceilings: a real hang stops the jobs that `need` it, so the true worst case is lower.) MEASURED
  arithmetic on TEAM NOTES (`4-ci-github-actions.md:632-633`); G1-e settles the 16.
- TOY: `ci.yml:21-23, 44-61, 116-120, 136-139, 175-178, 194-197`; times from `docs/milestone4/ci/README.md:9-24`;
  `4-ci-github-actions.md:594, 609`.
- TAG: READ IN CODE; TEAM NOTES (times); MEASURED (arithmetic: 21 + 87 + 84 = 192 s; sum of all jobs 374 s; 16 billed
  minutes; 150 / 5,040 ceilings);
  INFERRED (PURPLE) "the remaining ~8 s are runner start-ups between jobs" — settle with G1-e. Course version: AC215
  L21, 06:57 "Six jobs, one graph".
- Quick check q2 (3 s): *"Why does `system` wait for `build`, but `integration` doesn't?"* — "Integration runs Python
  in one process, no containers; system starts the Docker stack — pointless if an image doesn't build."

**S06 · Spell-checkers for code (~240 words, ≈ 108 s) — `s06_lint.py` · `ThreeLenses`.**
- SHOW: `ci.yml:29-42` as four step cards: Ruff · lock check · ESLint · compose config. `ThreeLenses` over the snippet.
  `ruff.toml:1-13` with `select = ["E", "F", "I"]`, `ignore = ["E501"]` and the comment "formatting is not enforced
  until M5". `eslint.config.mjs:17-23` with the five rules. The born-on numbers as a small tally (11-23, Marco):
  "122 findings → `--fix` removes 99 (81 import order, 17 unused imports, 1 f-string) → **23 by hand**: 10 `E731`, 9
  `E701/E702`, 2 `E741` (a variable named `l`), 2 `F841`" (on screen only, not narrated: its words went to S15b). The
  snippet's real lines are the before/after hunks of `57f064b` and `032bcb1` (see `ThreeLenses`). The blame strip with `.git-blame-ignore-revs:1-2`. The lock
  check: a `pyproject.toml` edited without `uv lock` → RED "The lockfile at `uv.lock` needs to be updated". Compose
  check: three overlays (`pipeline`+`smoke`; `+mock`; `+cloud` with `CAREONEX_RETRIEVE_API_KEY=ci`) each pass `config
  -q`. Terminal (MEASURED): `uvx ruff@0.16.9 check src evaluation tests` → `All checks passed!`; ESLint → exit 0;
  `11 ok` for the lock loop.
- SAY (intent): lint is a spell-checker for code — it reads without running and flags things that are almost always
  bugs: an import you never use, a name that doesn't exist, two statements crammed on one line. It is *not* a
  formatter, which would rewrite spacing and quotes — we turned that off until M5, because it would have rewritten 159
  of 198 files and collided with every open branch. And it is not a type checker; nothing in CI checks our type hints.
  The ruff clean-up landed as one mechanical commit, and `.git-blame-ignore-revs` tells blame to skip it, so the real
  author of each line still shows. ESLint does the same for the page's JavaScript, with only five rules that catch real
  bugs; on its first run it found one: a variable called `args` that `handleTool` assigned and never used. Two more
  checks ride along: every lock file must match its project file, and our three Compose variants must parse.
- TOY: `ci.yml:29-42`; `ruff.toml:1-13`; `eslint.config.mjs:1-26`; `.git-blame-ignore-revs:1-2`;
  `4-ci-github-actions.md:150-170` (the counts), `:239-242` (`args`), `:114` ("159 of 198 files"),
  `docs/milestone4/design.md:749` (formatting "not enforced in M4"); the snippet's real lines from `git show 57f064b --
  src/chunk/careonex_chunk/experiment.py` (`import hashlib` removed) and `git show 032bcb1 -- src/data/tests/test_snapshot.py
  src/data/careonex_data/cli.py` (the `put` lambda → `def`; `l` → `subparser`); commits `db41fc8`, `57f064b`, `032bcb1`, `b5ec887` (Marco, 11-23).
- TAG: READ IN CODE; TEAM NOTES (counts measured by the team on `milestone3`); MEASURED (all pass today; 11 locks).
  Course version: AC215 L9, 06:43 "Formatter vs linter".
- Quick check q3 (3 s): *"Would ruff catch `retrieve` misspelt as `retreive` in a URL string?"* — "No. It's text, not a
  name; lint checks names and structure. A test has to catch it."

**S07 · Unit tests, the bottom of the pyramid (~200 words, ≈ 90 s) — `s07_unit.py` · Test pyramid (bottom layer).**
- SHOW: The pyramid's bottom layer fills with nine service blocks sized by count: retrieve 201, voice 168, reranker 131,
  kb-sync 47, chunk 33, web 32, extract 24, data 10, validate 7 = **653 unit tests**, plus a side block "evaluation
  116 (in retrieve's job)". The one place the 653/654 gap is explained: a **JUnit results sheet** (CI's results file,
  `junit.xml`: one row per test, read by CI to count) with 654 rows scrolls past; one row is GREY, "test_train_slow.py —
  module skipped", and a caption "a skipped module is one row but not a test". After this scene, 654 appears only as a
  small footnote. The CI command in a panel (`ci.yml:79-82`) with `-m "not integration
  and not system"` highlighted; `pyproject.toml` markers (`src/retrieve/pyproject.toml:50-56`) with `addopts =
  "--strict-markers"`. Then one real unit test file, `test_auth.py:11-34`, four functions (five tests; one is parametrized): no key configured → open; right
  key → passes; missing or wrong → 401 `unauthorized` — calling `require_api_key(...)` **directly, no app, no HTTP**.
  (The "8 slow training tests" erratum is *not* shown here; it goes on the single end-of-Part-2 "docs to fix" card.)
- SAY (intent): a unit test checks one piece on the bench. Each service has its own folder of them and its own
  environment, and CI runs them with one filter: everything that is *not* marked integration or system. Markers are
  labels on tests, and `--strict-markers` turns a misspelt label into an error, so a test can't silently fall into the
  wrong level. Here is the smallest one that matters: the key check, called as a plain function. It proves the bouncer's
  rule. It does *not* prove anyone sends the key — remember that for Part 2. And one number to say to a TF: 653 unit
  tests. CI's results file — the sheet it reads to count — shows 654 rows, because one skipped *module* gets a row of
  its own without being a test.
- TOY: `ci.yml:78-82`; `src/retrieve/pyproject.toml:50-56`; `src/retrieve/tests/api/test_auth.py:11-34`; counts
  (digest §5, MEASURED); `src/reranker/tests/test_pipeline_definition.py:181`, `test_train_slow.py:12`.
- TAG: READ IN CODE; MEASURED. Course version: AC215 L9, 09:12 "pytest, under the hood"; 18:11 the guest lecture
  "uv, just, and two failing tests".

**S08 · Test doubles: fake, stub, swap (~250 words, ≈ 112 s + 8 s ponder) — `s08_doubles.py` · `DoublesBench`.**
- SHOW: The "fake AWS, run everything else" sign (`docs/testing.md:62-63`) and the three reasons as chips: no
  credentials · every real call costs money · AWS's answers change. `DoublesBench` station 1 with `src/chunk/tests/conftest.py:13-16`
  (`with mock_aws(): yield boto3.client("s3", …)`); station 2 with `src/kb-sync/tests/test_provision_steps.py:199-214`
  (the expected `create_data_source` parameters with `"chunkingStrategy": "NONE"` circled); station 3 with
  `src/web/tests/test_mock_mode.py:47-48` (`monkeypatch.setattr(retrieval, "_post_json", fake_post)`). A small table
  slides in: which service uses which (moto: data, extract, chunk, validate; `Stubber`: kb-sync; monkeypatch:
  everywhere). The `testing` keys in `ci.yml:62-65` with a note "placeholders: a call that escapes a fake is refused by
  AWS instead of using someone's real keys". Before the timer, moto's coverage card for **our** calls (S3 ✓ · S3 Vectors ✓
  · Knowledge Base ✓ · data sources ✗ · ingestion jobs ✗), held for 2 s, and one spoken clause about it. **P2** timer.
- SAY (intent): to test one piece, you replace its neighbours with stand-ins — test doubles. A *fake* is a working toy:
  moto gives us an in-memory S3 that really stores what you put in it. A *stub* is an actor with a script: botocore's
  `Stubber` holds a queue of the exact AWS calls you expect, with their exact parameters and canned replies, and fails
  the test on anything else — useful because moto has no data sources or ingestion jobs, exactly the calls kb-sync
  makes. A *swap* replaces one function for one test: monkeypatch pulls out the voice agent's lookup helper
  (`retrieval._post_json`, in the voice library that runs inside web — not the bridge's code) and plugs in a function
  that returns one passage. One rule ties them together: fake AWS, run everything else.
- TOY: as in SHOW; `4-ci-github-actions.md:596` (`testing` keys), `:651-652` (moto 5.2.5 coverage).
- TAG: READ IN CODE; TEAM NOTES. Course version: AC215 L9, 02:55.
- **PONDER P2** (8 s): *"kb-sync creates a data source with `chunkingStrategy: NONE`. Why would moto alone never catch
  a typo in that parameter?"* → Two reasons: moto has no data sources at all (the card), and even a fake that had them
  would happily store whatever we sent. A `Stubber` holds the *expected* parameters and fails on any difference —
  exercise 3 changes `"NONE"` to `"FIXED_SIZE"` and watches it go red.

**S09 · Coverage, and what it can't say (~250 words, ≈ 112 s) — `s09_coverage.py` · `NineToOne`.**
- SHOW: `--cov=… --cov-fail-under=50` highlighted in `ci.yml:81`. The per-service table (`docs/milestone4/ci/README.md:28-38`)
  as nine bars with a RED dashed line at 50 %: data 66, extract 78, chunk 81, validate 79, kb-sync 100, retrieve 86,
  voice 77, web 85, reranker 72. kb-sync's bar animates **42 → 100** with a "41 % on `milestone3` (team) · 42 %
  re-measured with only the old test files" note and the commit chips `76fec1b`, `4262791` (11-26). `NineToOne`: the
  coverage job's code panel `ci.yml:116-134` with `actions/download-artifact` and **no `actions/checkout`** circled. The
  retrieve heat map. The "assert nothing" demo panel. A footnote chip: web is not a package, so CI uses `--cov=.` with an
  omit table (`src/web/pyproject.toml:33-35`); without it, 82 % by counting the tests themselves.
- SAY (intent): coverage is the share of our lines that ran while the unit tests ran. Each service must stay at fifty
  percent or its check turns red. kb-sync was the only one under the bar, at about forty percent; queuing every AWS
  call with `Stubber` took it to one hundred. Now the coverage job: it is the only job that never downloads our code. It
  just collects the nine reports the unit jobs left behind and prints one table — because jobs share nothing except what
  they upload. And the honest reading: eighty-six percent means eighty-six percent of retrieve's lines *ran*. Not that
  they were checked; a test can run a line and assert nothing. And it's line coverage, not branch: an `if` that was
  always true still counts its line as covered. End of Part 1 frame (see "Length and parts").
- TOY: `ci.yml:78-82, 116-134`; `docs/milestone4/ci/README.md:26-38`; `docs/testing.md:186-200`; `src/web/pyproject.toml:33-35`;
  `4-ci-github-actions.md` A2 (`:280` 41 %; `:288` 82 %).
- TAG: READ IN CODE; TEAM NOTES; MEASURED (100 % now; 42 % with only the pre-M4 files).
- Quick check q4 (3 s): *"The coverage job is red but every unit job is green. Possible?"* — "Only if a report went
  missing — it reads files, it doesn't run tests. The 50 % gate lives in each unit job."

### Part 2 · From real HTTP to a real browser

**S10 · Integration: real pieces, fake cloud (~300 words, ≈ 135 s) — `s10_integration.py` · `IntegrationRig`.**
- SHOW: Part 2 title; the three grey job boxes from Part 1's last frame light one by one. Then `IntegrationRig` builds:
  `tests/integration/conftest.py:28-44` in a code panel — `_free_port()`, `uvicorn.Server(...)`, `threading.Thread(...,
  daemon=True)`, the `while not server.started` loop — beside the drawing of the thread lane and the PINK door, with
  four one-line GREY glosses: *uvicorn* = "the program that makes a FastAPI app answer on a port"; *free port* = "a
  numbered door on this machine nobody else is using"; *background thread* = "a second worker inside the same
  program"; *`daemon=True`* = "it stops when the test program stops". Then
  `conftest.py:10-13` ("nothing from your shell leaks in: no profile, no key, no reranker") as a sieve that blocks
  `AWS_PROFILE` and key variables. The `bedrock` fixture (`:47-57`) plugs `FakeBedrock` into `_runtime`; `fakes.py:13-25`
  shows its whole class (call log, canned results or a raised `ClientError`). First test,
  `test_a_lookup_returns_retrieves_passages` (`test_voice_to_retrieve.py:25-30`): one token over the PINK arrow, the
  clipboard gets one line. The pyramid's middle layer fills: **10** (4 voice→retrieve, 5 bridge→voice→retrieve, 1
  pipeline extract→chunk→validate on moto S3). Terminal (MEASURED): `10 passed, 1 warning in 2.70s`.
- SAY (intent): unit tests fake the neighbours; so two services can each pass their own tests and still disagree about
  what travels between them. Integration tests put the real pieces in one room. The test session starts our *real*
  retrieve app — the same FastAPI code that ran on Fargate in M3 — on a spare port, in a background thread, and points
  the voice agent's lookup code at it. Real HTTP, real JSON, real validation, real key check. Only Bedrock is a
  stand-in, and it keeps a diary of every search it was asked for. That diary is what makes the next two tests
  possible. In one picture: the test program opens a second door inside itself — retrieve listens on a spare port in
  the same process — so a real HTTP request crosses a real socket without any container. Precision: the bridge tests
  call the bridge directly, as a function, with no network (FastAPI's `TestClient`); the hop that is a real socket is
  voice → retrieve.
- TOY: `tests/integration/conftest.py:1-2, 10-13, 22-44, 47-57, 60-65`; `tests/integration/fakes.py:13-25` (the
  example ARN line masked); `tests/integration/test_voice_to_retrieve.py:1-4, 25-30`; `docs/testing.md:32` (one root
  project because voice and retrieve must share one environment); commits `78f1e25` (Helen's account, 11-23),
  `1384460` (Conny's account, 11-26).
- TAG: READ IN CODE; MEASURED (10 passed in 2.70 s).

**S11 · Two names, one key; one question, two searches (~250 words, ≈ 112 s + 8 s ponder) — `s11_two_and_two.py` · `IntegrationRig` (beats).**
- SHOW: First, a two-line standalone setup card (works without E4 or E9): "retrieve keeps its key in
  `CAREONEX_API_KEY`; the voice agent sends it from `CAREONEX_RETRIEVE_API_KEY`, in the `x-api-key` header" and
  "naming a program like MLTSS adds a second, curated search". The rig's three layers light in order — variable (may
  differ), header (must match), value (must match) — with the caption "the variable names differ on purpose; the
  header name and the value are the agreement". Then `test_the_api_key_is_sent_and_enforced`
  (`test_voice_to_retrieve.py:33-40`) line by line on the rig. Beat 1:
  the server's tag `CAREONEX_API_KEY = integration-key` lights; the client has no tag; the token reaches the door and
  bounces RED 401; the FakeBedrock clipboard stays **empty** — `assert bedrock.calls == []` highlighted, caption
  "refused before any billable search". Beat 2: the client tag `CAREONEX_RETRIEVE_API_KEY = integration-key` lights;
  the token passes; one passage returns. Callback chip "E9 · P4" (a chip only, never the explanation). Then the bridge test (`test_bridge_to_retrieve.py:68-93`):
  the fake provider's call through the bridge; two lines land on the clipboard, both the MLTSS question —
  `assert bedrock.calls == [fake.SCRIPTED_QUESTION] * 2` (`:91`) — with the comment `:88-90` ("the fake names program
  MLTSS … curated-pin search"). Side by side: the voice→retrieve test with no program, `calls == [query]` (one). Callback
  chip "E4 · P2" (chip only). Before the ponder, a MEASURED split-screen of the drift experiment: on the rig, **only
  layer 2** breaks — the header on the client's end of the arrow becomes `x-retrieve-key` while the server's end still
  reads `x-api-key`; the variables and the value stay lit. Left, `retrieval.py:33` and `test_retrieve_client.py:25`
  both edited to `x-retrieve-key` (diff highlights); right, three terminals — `4 passed` (voice client), `5 passed`
  (retrieve auth), `2 failed, 8 passed` (integration: `…_is_sent_and_enforced` with a 401; the typed-path twin with
  the bridge's 502, retrieve's 401 behind it). **P3** timer.
- SAY (intent): retrieve keeps its key in one variable, the voice agent sends it from another — the variable names
  differ on purpose; the header name and the value are the agreement. This test runs both ends for real. Without the
  client's key: a 401, and Bedrock's diary is empty, so the refusal happened before we paid for a search. With it, the
  passage comes back. Now the agreement itself: each side's unit tests check that side against its *own copy* — the
  server's say "I want this header", the client's say "I send that header". Rename the header in the client and update
  its test, and both suites stay green — we tried it. Only the integration tests go red: one sees retrieve's 401, the
  typed-path one sees the bridge's 502 with the 401 behind it. And the diary counts searches: naming a program like
  MLTSS adds a second, curated search, so one spoken MLTSS question costs two. A hidden cost became a number a test
  checks.
- TOY: `test_voice_to_retrieve.py:33-40`; `test_bridge_to_retrieve.py:42-65 (the trigger at :55), 68-93`;
  `src/retrieve/careonex_retrieve/api/auth.py:18, 27-33`; `src/voice/careonex_voice/knowledge/retrieval.py:30-36`;
  `src/retrieve/careonex_retrieve/retriever.py:415, 440` (`candidate_pool` submits `_curated_for`).
- TAG: READ IN CODE; MEASURED (both pass in the 10; the drift experiment: 4 + 5 passed, integration 2 failed).
- **PONDER P3** (8 s): *"Both unit suites pass, yet retrieve answers every voice lookup with 401. Which test catches
  it, and why can't the unit tests?"* → The integration test `test_the_api_key_is_sent_and_enforced` (and its
  typed-path twin, `test_the_api_key_travels_on_the_typed_path_too`). Each unit suite checks its own copy of the
  agreement; only a test that runs both ends together compares the copies. We measured it: rename the header in the
  client *and* its unit test, and exactly these two go red while both unit suites stay green. (A client that stopped
  sending the key altogether would already be caught by voice's own unit test.)

**S12 · Eight images, no shelf (~220 words, ≈ 99 s) — `s12_bake.py` · `EightDishes`.**
- SHOW: `ci.yml:175-192` in a code panel with only `targets="data extract chunk validate kb-sync retrieve voice-smoke
  web"` highlighted; the cache loop is summarised by one chip, "each image gets its own drawer in GitHub's cache" (no
  `mode=max`, no runtime action in narration). `EightDishes` runs, with the uncooked ninth recipe card
  `deploy/retrieve/Dockerfile` ("the image M3 deployed — not built here"). MEASURED terminal: `docker compose --profile pipeline
  --profile smoke config --services` → 9 names; `… config | grep -c build:` → 8. The ECR door with no key; a grep
  panel: `grep -n "login\|push" .github/workflows/ci.yml` → only line 9 (`push:` the trigger) and line 1 (a comment);
  `secrets.` → 0 matches. The inset of the `system` job rebuilding two images (PURPLE INFERRED).
- SAY (intent): the build job answers one question — does every image in our compose file build from a clean clone?
  It hands the compose file to Docker's `buildx bake`, which cooks all eight images in parallel, each with its own
  drawer in GitHub's cache, so the eight don't overwrite each other. Eight images from nine services, because `ingest`
  reuses the data image. Not built here: the image M3 actually deployed, retrieve with a trained model baked in — that
  one was built by hand. And then — nothing. There is no login to a registry, no push, no secret in the whole file. The images
  vanish with the runner. That's the line between CI and CD, and we'll come back to it. The system job starts its own
  copy of the app with plain `docker compose`, exactly as you would with `just demo`.
- TOY: `ci.yml:175-192, 208-209`; `docker-compose.yml` (8 `build:` blocks; `ingest` uses `careonex/data:local`);
  `deploy/retrieve/Dockerfile:1-3` ("the cross-encoder build plus one fine-tuned model folder", not in `targets`),
  `deploy/retrieve/README.md:95-96` (built by hand);
  `4-ci-github-actions.md:603-605`.
- TAG: READ IN CODE; MEASURED (9 services, 8 builds; no `login`/`secrets.` in the file); INFERRED (PURPLE) "system
  rebuilds without the build job's cache" — settle: G1-d. Course version: AC215 L21, 12:36.
- Quick check q5 (3 s): *"After a green run, where is the `retrieve` image CI built?"* — "Nowhere. It was thrown away
  with the runner."

**S13 · Mock mode, the dress rehearsal again (~300 words, ≈ 135 s) — `s13_reality.py` · V-M `RealityBands`.**
- SHOW: Callback to E6's `OverlaySheets` in a thumbnail: `docker-compose.mock.yml` over `docker-compose.yml`, `~/.aws`
  mount struck out (`volumes: !reset []`), `CAREONEX_MOCK: "1"`, `CAREONEX_VOICE_PROVIDER: fake`. Then `RealityBands`
  builds band by band, the "where reality ends" line moving right; the two haloed boxes outside every band. A side
  chip per band names the actual test file (`src/web/tests/test_mock_mode.py`; `tests/integration/test_bridge_to_retrieve.py`;
  `tests/system/test_user_flows.py`; `src/retrieve/tests/api/test_live_api.py`, "5, skipped unless `CAREONEX_API_URL`
  is set"). Then two tripwires: `src/retrieve/careonex_retrieve/config.py:21-23` (`raise RuntimeError("CAREONEX_MOCK=1:
  mock mode must not create an AWS session")`) and `src/web/server.py:210-211` (`CAREONEX_MOCK=1 needs
  CAREONEX_VOICE_PROVIDER=fake`).
- SAY (intent): "mock" means two different things, and both live in this episode. A mock in a unit test swaps one
  function for one test. Mock mode is a switch for the whole app — the dress rehearsal from E6: real stage, real lights,
  real actors, two stand-ins for the stars who cost money. Watch where reality ends at each level — it has two edges, one
  on the speech side and one on the search side, and they move apart as we climb. In a unit test they almost touch:
  the network itself is swapped. In an integration test, reality runs from the voice agent's lookup to retrieve over
  real HTTP; both ends of the line — Nova and Bedrock — are stand-ins. In the system test it reaches from a real
  browser through both containers — and still stops at the same two stand-ins. Nova's ears and Bedrock's ranking sit outside
  every band, always. And mock mode has tripwires, not just conventions: retrieve refuses to even create an AWS session,
  and the bridge refuses to pair mock mode with a real voice provider.
- TOY: `docker-compose.mock.yml:7-21`; `justfile:25-28`; `src/retrieve/careonex_retrieve/config.py:16-23`;
  `src/retrieve/careonex_retrieve/app.py:136-141`; `src/web/server.py:68, 210-211`; `docs/testing.md:41-45, 65-69`.
- TAG: READ IN CODE; TEAM NOTES. Course version: AC215 L21, 16:17 "Three test jobs, three altitudes".
- Quick check q6 (3 s): *"Which level is the only one where our real page JavaScript runs?"* — "System."

**S14 · A robot hand on the mouse I: the guard, the tape, the names (~250 words, ≈ 112 s) — `s14_playwright.py` · `RobotHand` (first half).**
- SHOW: The system job's steps as cards (`ci.yml:198-219`): `COMPOSE_FILE: docker-compose.yml:docker-compose.mock.yml`;
  `docker compose up --build --wait --wait-timeout 180`; **the guard** `curl -fsS …/api/status | python3 -c '… assert
  s.get("mock") is True …'` (RED-outlined: "refuse to test anything but mock mode"); `playwright install --with-deps
  chromium`; pytest with `--screenshot=only-on-failure --tracing=retain-on-failure`. The two health checks
  (`docker-compose.yml:105-109, 156-163`) as oven lights that `--wait` watches. Then `RobotHand`: the cassette, the
  testid labels lighting as the hand walks `test_a_voice_call_end_to_end` (`test_user_flows.py:27-53`): `start-call` →
  pill "Connected" → `tool-call` with `data-tool=lookup_program_info`, `data-status=finished` → two
  `transcript-message`s → `sources-tab` → 5 `source-item`s → `end-call` → "Conversation ended". (For viewers arriving
  via the fast track: GREY glosses on first use — *`data-testid`* = "a name tag on a page element, agreed for tests";
  *WebSocket `/ws/voice`* = "the phone line the page holds open to the bridge for the whole call".) The five real CI
  screenshots appear in frames (`docs/milestone4/ci/system-screenshots/`). A note: "the tests import nothing from
  `src/`; they only know the URL" (`tests/system/conftest.py:1-4`).
- SAY (intent): the system job is `just demo` plus a robot. It starts both containers with the mock sheet on top and
  waits until each one says it's healthy. Before a single test, a guard asks the page: are you in mock mode? If not, the
  job fails on purpose — a system test that quietly ran the real stack would be a different, broken test. Then
  Playwright opens a real Chromium, plugs our recording into its microphone, and moves through the page the way you
  would. It finds every button by a `data-testid` — names agreed with the frontend — never by CSS class, so a redesign
  can't break the tests. It knows nothing about our Python; it only knows the address.
- TOY: as in SHOW; `tests/system/conftest.py:17` (10-second `expect` timeout for cold containers), `:56-59` (microphone
  permission, 1280 × 800), `:62-69` (`shot()`).
- TAG: READ IN CODE; TEAM NOTES (screenshots taken in CI on the first run). Course version: AC215 L9, 13:18.

**S15 · A robot hand on the mouse II: tricks at the page's edge (~250 words, ≈ 112 s + 8 s ponder) — `s15_edges.py` · `RobotHand` (second half).**
- SHOW: Three edge tricks, each with its code panel: **hold** (`test_user_flows.py:77-87`, `page.route("**/api/ask",
  lambda route: held.append(route))` → spinner, button disabled → `held[0].continue_()`); **forge** (`:90-102`,
  `route.fulfill(status=502, …)` → the fixed error sentence); **gag + clock** (`:152-163`, `page.clock.install()`,
  `route_web_socket(…, lambda ws: None)`, `fast_forward("00:21")` → "Could not connect to the voice provider",
  "Unavailable") with the stopwatch beside the spinning wall clock: "20 seconds in zero seconds". Then the bouncer at the
  bridge, labelled **"typed path (`/api/ask`), HTTP POST → 403"**: `:105-110`, `page.request.post(…/api/ask, …,
  headers={"origin": "https://evil.example"})` → **403** `forbidden_origin` (callback chip "E1/E3: the bridge serves only
  its own page"; `server.py:34, 104-105`). Under it, one GREY line: "the spoken path's WebSocket handshake from a
  foreign site is not tested here; E3's 1008-vs-403 question is still open (L7)". Then the second guard,
  `tests/system/conftest.py:26-42` (a session-wide, automatic fixture: `if os.environ.get("CI"): pytest.fail(...)` else
  `pytest.skip(...)`), with two MEASURED terminals side by side, no app on :8765: without `CI` → `11 skipped … exit=0`;
  with `CI=true` → `11 errors … exit=1`. A third mini-terminal: `uv run --directory src/voice pytest -m integration` →
  `168 deselected` → `exit=5`. (The `wait_for_timeout(500)` erratum goes on the end-of-Part-2 "docs to fix" card, not
  here.) **P4** timer.
- SAY (intent): some states the real mock stack can't produce on demand — a slow search, a broken search, a voice
  service that never answers. So the robot fakes them *at the page's edge*: it holds a request, forges a 502, or
  accepts the WebSocket and then says nothing. And instead of waiting twenty seconds for the page to give up, it installs
  a fake clock and jumps it forward — time itself is a test double. One test checks the other direction: a request from
  another website is refused with 403. Last, the guards that make green honest: locally, with no app running, these tests
  *skip* and tell you to start `just demo`; in CI, the same situation *fails*. And pytest itself helps: ask it for
  integration tests where there are none, and it exits with code 5, which CI reads as red.
- TOY: `tests/system/test_user_flows.py:77-110, 124-163`; `tests/system/conftest.py:26-42`; `src/web/server.py:34,
  104-105`; `4-ci-github-actions.md` B1 (exit 5 red on purpose); `docs/testing.md:238-239`.
- TAG: READ IN CODE; MEASURED (11 skipped/exit 0 vs 11 errors/exit 1; exit 5). Course version: AC215 L9, 13:18 "the silent
  skip"; L21, 14:49 "Gates speak in exit codes".
- **PONDER P4** (8 s): *"Locally the system tests skip without a mock app; in CI they fail. Why?"* → A skip is green.
  In CI an empty run would look like success while proving nothing; on your laptop, a skip with a reason is just
  helpful.

**S15b · Reading a red run (~150 words, ≈ 68 s) — `s15b_red_run.py` · `JobDAG` (one chip red) + `RobotHand` (failure).**
- SHOW (`illustration`, built from the MEASURED drift experiment; no red run is recorded in the repo): the drift
  experiment as a red PR — 13 green chips and a RED `integration`. The hand follows the trail: RED chip → the job log,
  scrolled to the failing line (`FAILED …::test_the_api_key_is_sent_and_enforced`, with the 401 in the traceback) →
  the test's name → the laptop, where `just test-integration -k api_key` turns the same two tests red. Second trail, a
  system-test failure: RED `system` → the run page's artifact **`system-failure`** (`tests/system/test-results/` with
  the failure screenshot and `trace.zip`, plus `compose-logs.txt`; uploaded only `if: failure()`, kept 7 days;
  `ci.yml:219, 230-241`) → download → `uv run --directory tests/system playwright show-trace <folder>/trace.zip` → the
  trace's timeline. Then a four-row card, **"CI check → run it on your laptop"**:

  | CI check | on your laptop |
  | --- | --- |
  | `lint` | `just lint` |
  | `unit (<svc>)` | `just cov <service> <package>`, e.g. `just cov retrieve careonex_retrieve` |
  | `integration` | `just test-integration` |
  | `system` | `just demo`, then `just test-system` |

- SAY (intent): one day your PR goes red, so here is how to read it. Click the red check; the log names the failing
  test; the same `just` recipe reproduces it on your laptop. For a browser test, download the failure artifact: it has
  a screenshot and a trace you can replay step by step. Every check has a laptop twin.
- TOY: `ci.yml:105-114, 165-173, 219, 230-258`; `justfile:111-118, 163-169`; `tests/system/pyproject.toml:12`.
- TAG: READ IN CODE; MEASURED (the drift run's 2 failures); `illustration` (the GitHub UI and the log lines).

**S16 · What green can't prove (~250 words, ≈ 112 s + 8 s ponder) — `s16_limits.py` · `GreenLimits`.**
- SHOW: The 14 chips; `GreenLimits` ledger built row by row from `docs/testing.md:219-227` with each "covered by" arrow:
  the 50-case validation run (`docs/validation/2026-10-19-pipeline-validation.md`), `just reval`, the live test
  (`test_live_api.py`, 5 tests), the four `*-real.png` screenshots of a real Nova call in `docs/milestone4/demo/`
  (11-26), `just smoke --expect-tool lookup_program_info` (a real Nova call that must call the tool and send its result
  back; by hand, with AWS, never in CI; its mock twin `just smoke-mock` is not in CI either), the hand-built deploy image
  (`deploy/retrieve/README.md:95-96`), a manual check in Chrome and Edge, `docker compose stop retrieve` by hand. Then the "why no AWS keys in CI"
  triptych (`4-ci-github-actions.md:619-625`): (1) any PR's code runs in CI — a secret there is readable by every branch,
  test and third-party action; (2) our identities are 8-hour SSO sessions; a robot would need an IAM user or an OIDC
  role — an IAM change, forbidden by `AGENTS.md:44` rule 4; (3) every push would cost Bedrock money and go red when
  Bedrock is slow. The hook's two bubbles return: the WHITE Medicaid bubble now has an arrow to "validation run / real
  screenshots", not to any check. **P5** timer.
- SAY (intent): so what does fourteen green checks prove? That our code paths fit together: the page, the bridge, the
  WebSocket, the tool call, the API's contract and its key, and every image in our compose file builds. What it can't
  prove is everything that lives behind the two stand-ins: that Nova understands a real voice and really calls the
  tool, that Bedrock ranks the right passage first on the real index, that the real key and the real permissions work
  — and it never builds the image we actually deployed, with the model inside. Those were checked by people — the
  validation run, the retrieval evaluation, the live test, a smoke run that demands the tool, the screenshots from a
  real call. And CI has no AWS keys on purpose: secrets
  in CI leak, our logins are personal and short-lived, and a test that costs money and fails when AWS is slow is a bad
  gate.
- TOY: as in SHOW; `docs/milestone4/design.md:763-765` (system tests in mock mode prove … not Nova's speech or
  Bedrock's ranking); `src/voice/careonex_voice/smoke.py:9, 152` and `justfile:30-32, 58-59` (`--expect-tool`;
  `smoke-mock`); `ci.yml:187` (the eight targets; no deploy image).
- TAG: TEAM NOTES; READ IN CODE (`AGENTS.md:44`). Course version: AC215 L9, 22:30 "All green, and the mask is wrong";
  L23, 21:53 "Secrets and the runner".
- **PONDER P5** (8 s): *"Tonight someone empties the real Bedrock knowledge base. Which of the 14 checks turn red?"* →
  None. CI never touches the real knowledge base; every search in CI is mock retrieve or `FakeBedrock`. The live test
  (`test_live_api.py`) or `just reval` would catch it — run by hand. (The "86 % ran ≠ 86 % correct" idea stays in S09.)

**S17 · Where CD would go (~170 words, ≈ 76 s) — `s17_cd.py` · `MissingHalf`.**
- SHOW: `MissingHalf` conveyor, the CI half lit, the CD half dashed with the runbook lines in code chips:
  `docker build -f deploy/retrieve/Dockerfile … "$MODEL"` (`deploy/retrieve/README.md:95-96`: the deploy image, with
  the model folder, which CI never builds), `aws ecr get-login-password | docker login …` (`deploy/retrieve/README.md:169`), `docker push
  "$REGISTRY/ac215-retrieve:$TAG"` (`:172`), `aws ecs update-express-gateway-service --cli-input-json …` (`:282`), `aws
  ecs wait services-stable …` (`:283`) — registry always drawn `<TEAM_ACCOUNT_ID>.dkr.ecr…`. The empty hat peg (OIDC).
  The M5 list from `docs/milestone4/design.md:767-772` as a sticky note: "Deploy the whole application to the cloud …
  recreate the retrieve service … Deploy on merge, from CI … enforce `ruff format`." Then the merge door and its lock:
  the A5 instructions (`4-ci-github-actions.md:776-788`: only Nadir can set required checks; `build` must be on the list
  because a skipped required check counts as passing; private repo needs GitHub Pro; fallback rule "never merge a red
  PR"). A PURPLE INFERRED tag on the lock: "set or not? — `gh api …/branches/milestone4/protection`".
- SAY (intent): CI is the robot that checks. CD is the robot that ships — after a green merge, it would build the
  deploy image with the model inside, log in to the registry, push it, and tell ECS to roll it out. Those are exactly
  the lines someone typed by hand in Milestone 3. The robot can't do them yet because it has no AWS identity, and giving it one — an OIDC role that GitHub
  can wear — is an IAM change the team isn't allowed to make. That's why it's on the Milestone 5 list. One more thing
  that is *not* known: whether GitHub actually blocks a red merge. The team asked Nadir to set required checks; nothing
  in the repo records that it happened. One read-only call settles it.
- TOY: as in SHOW; `ci.yml:175-192` (no push); `docs/milestone4/design.md:245-250` (M3 service torn down 11-26).
- TAG: READ IN CODE; TEAM NOTES; INFERRED (PURPLE) "CD needs an OIDC role (an IAM change)" — reason:
  `4-ci-github-actions.md:622` names "an IAM user or an OIDC role" and `AGENTS.md:44` forbids both; settle: ask Nadir /
  course staff how M5 deploy credentials are granted. INFERRED "required checks unknown" — settle: G1-b. Course version:
  AC215 L21, 25:40 "Branch protection"; L23, 18:17 "CI, CD, and who presses release".
- Quick check q7 (3 s): *"Your list said 'CI/CD'. Which half do we have?"* — "CI. The build job builds and never
  pushes; nothing deploys on merge."

**S18 · Recap (~150 words, ≈ 75 s + "Test yourself" card) — `s18_recap.py` · `Recap`.**
- SHOW: The `JobDAG` shrinks to a thumbnail; beside it the pyramid with its strips and the `RealityBands` line. The hook
  returns one last time: the WAV bubble, the byte counter, the MLTSS line — now labelled with the levels that saw each
  part. Then one **"docs to fix"** card gathering the small doc errata that were *not* shown in their scenes (errata 1–3
  and 5 below: "8 slow training tests", 653 vs 654, "7 system tests" on the evidence page, "no sleeps"), each with its
  one-line fix. Then a **"your files"** card — the 11-26 commits recorded under Conny's account, each with the scene
  that explains it and a one-sentence TF answer (on screen, read in a pause, not narrated):

  | file (commit) | scene | one-sentence TF answer |
  | --- | --- | --- |
  | `.github/workflows/ci.yml` (`efe1057`) | S03–S05, S12, S14 | "Six jobs, fourteen checks on every PR and every push to `milestone4`: lint, unit with coverage, integration, image builds and browser tests — with no AWS credentials." |
  | the coverage setup: `pytest-cov` in every service (`e3601e0`) + the `coverage` job in `ci.yml` | S09 | "Each service's unit job fails below 50 % line coverage; a separate job collects the nine reports into one table." |
  | `src/kb-sync/tests/test_provision_steps.py` (`76fec1b`) | S08, S09 | "`Stubber` tests for every provisioning step, because moto has no data sources or ingestion jobs; they took kb-sync from 41 % to 100 %." |
  | `tests/system/test_user_flows.py` (`1384460`, with the bridge integration tests) | S14, S15 | "Playwright drives Chromium through the mock app by `data-testid`, with a recorded mic, faked network edges and a fake clock; 11 tests in CI." |

  A small GREY column shows plan owner vs account ("plan: Caroline · committed: Conny"; for the browser tests "plan:
  Helen"). Framing as everywhere: "committed under your account"; how the work was split stays INFERRED (open question 5).
  Then the "Test yourself" card (questions below). Chips: "see E12" (deliverables 3–5 and the TF questions), "see
  E6" (mock mode), "see E8" (the shelf CD would push to).
- SAY (intent): one push rents fourteen clean computers, one for every check; lint reads, units check one piece with fakes around it,
  integration checks pieces talking over real HTTP, build proves eight images, and the system test drives a real
  browser through the whole app with two stand-ins. Fourteen checks, about three minutes, no AWS — by design. Green
  means our pieces fit. It doesn't mean Nova heard a mother's question; people checked that. And the robot that would
  ship it is Milestone 5.
- TAG: — (callbacks only).

---

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 TwoQuestions | 250 | S10 IntegrationRig | 300 |
| S02 BornOn | 170 | S11 Two names / two searches | 250 |
| S03 RunnerLife (triggers) | 220 | S12 EightDishes | 220 |
| S04 ConcurrencyLanes | 130 | S13 RealityBands | 300 |
| S05 JobDAG | 300 | S14 RobotHand I | 250 |
| S06 ThreeLenses | 240 | S15 RobotHand II | 250 |
| S07 Unit (pyramid base) | 200 | S15b Reading a red run | 150 |
| S08 DoublesBench | 250 | S16 GreenLimits | 250 |
| S09 NineToOne (coverage) | 250 | S17 MissingHalf | 170 |
| | | S18 Recap | 150 |
| **Part 1** | **2,010** | **Part 2** | **2,290** |

The 150 words for S15b came from S02 (−30: author chips cut to dates), S06 (−60: the ruff tally stays on screen,
unnarrated), S12 (−30: cache flags and the runtime action out of narration) and S17 (−30).

Season-plan chapters → scenes: ch.1 (250) = S01; ch.2 (200 → 170) = S02; ch.3 (350) = S03 + S04; ch.4 (300) = S05; ch.5
(300 → 240) = S06; ch.6 (450) = S07 + S08; ch.7 (250) = S09; ch.8 (450 → 550) = S10 + S11 (absorbs a 100-word Part 2 opener);
ch.9 (250 → 220) = S12; ch.10 (300) = S13; ch.11 (450 → 650) = S14 + S15 + S15b (absorbs the exit-5 and skip-vs-fail guards and the red-run beat); ch.12
(450 → 420) = S16 + S17; ch.13 (150) = S18.

Total ≈ **4,300 words** ≈ 24.7 narration minutes at 174 wpm → ≈ 31–33 minutes final (five 8-second ponder timers,
seven quick-check cards, ten code panels, four terminal re-enactments). Part 1 ≈ 15.5 min, Part 2 ≈ 16.5 min.
**If the script runs long, trim in this order:** S04's "one group per branch" inset (keep one sentence), S09's web
`--cov=.` footnote, S15's exit-5 mini-terminal (move to exercise 4), S15b's second (system) trail (keep the table).
(S06's tally and S12's cache flags are already out of the narration.) **Never trim** S01's byte counter, S05's critical path, S08's moto-vs-Stubber, S11's `bedrock.calls == []`,
S13's moving boundary, S15's skip-vs-fail, S16's ledger: they are the episode.

---

## Pause-and-ponder moments

Five timed ponders (8 s, YELLOW timer; the AC215 density Conny confirmed, 3–5 per ~30 min) plus seven untimed quick
checks (a card for ~3 s, answered in the next sentence), so a question arrives about every 2 minutes (`AGENTS.md`
gate 3). Times are approximate final times within each part.

| # | scene (≈ time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| q1 | S01 (P1 ≈ 1:50) | quick | "So what would make the page\nprint a different question?" | Only editing `SCRIPTED_QUESTION` in `fake.py`; no recording ever could. (The silence fact is now the hook's setup.) |
| **P1** | S03 (P1 ≈ 5:20) | timed | "The old `tests.yml` ran on every push.\nWhy did `ci.yml` stop?" | Every PR push ran twice (push + pull_request); now a feature branch is checked through its PR — open a draft PR on your first push. |
| q2 | S05 (P1 ≈ 8:30) | quick | "Why does `system` wait for `build`\nbut `integration` doesn't?" | Integration is one Python process; system needs the images. |
| q3 | S06 (P1 ≈ 10:30) | quick | "Would ruff catch `retreive`\ninside a URL string?" | No: lint checks names and structure, not text. A test must. |
| **P2** | S08 (P1 ≈ 13:40) | timed | "kb-sync asks for `chunkingStrategy: NONE`.\nWhy would moto alone never\ncatch a typo there?" | moto has no data sources, and a fake stores whatever it gets; `Stubber` asserts the expected parameters. |
| q4 | S09 (P1 ≈ 15:40) | quick | "Coverage job red,\nevery unit job green. Possible?" | Only if a report is missing; the 50 % gate lives in each unit job. |
| **P3** | S11 (P2 ≈ 4:50) | timed | "Both unit suites pass,\nyet retrieve answers every lookup with 401.\nWhich test catches it, and why\ncan't the unit tests?" | The integration test `test_the_api_key_is_sent_and_enforced` (+ typed-path twin): each unit suite checks its own copy; only a test running both ends compares them. |
| q5 | S12 (P2 ≈ 7:00) | quick | "After a green run, where is\nthe `retrieve` image CI built?" | Nowhere: thrown away with the runner. |
| q6 | S13 (P2 ≈ 9:20) | quick | "Where does our real page\nJavaScript run?" | Only in the system tests. |
| **P4** | S15 (P2 ≈ 12:30) | timed | "Locally the system tests skip;\nin CI they fail. Why?" | A skip is green; in CI an empty run would look like success while proving nothing. |
| **P5** | S16 (P2 ≈ 15:30) | timed | "Tonight someone empties the real\nBedrock knowledge base. Which of\nthe 14 checks turn red?" | None: CI never touches it. The live test or `just reval` would catch it, by hand. |
| q7 | S17 (P2 ≈ 15:40) | quick | "'CI/CD': which half\ndo we have?" | CI. Build never pushes; nothing deploys on merge. |

## Recap: "Test yourself" (S18; answers in `exercises.md`)

1. Name the three things that start our workflow, and the one push that doesn't. What should you do about it?
2. Draw the job graph from memory. Which three jobs form the critical path, and roughly how long is it?
3. 1 + 9 + 1 + 1 + 1 + 1: name each term. Which job never checks out our code, and why can it still work?
4. Lint, format, type-check: which do we run, and what does each catch that the others can't?
5. moto, `Stubber`, monkeypatch, `FakeBedrock`, the fake provider, mock mode: say in one line what each replaces and
   where it's used.
6. What does `bedrock.calls == []` prove in `test_the_api_key_is_sent_and_enforced`, and why can't a unit test prove it?
7. Three guards keep green honest. Name them and the exit code or behaviour each relies on.
8. Name three things green cannot prove and what covers each instead. Why does CI have no AWS keys, and what would CD
   need?

---

## Exercises (for `exercises.md`; on her laptop, exact commands)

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

## Needs a live capture (Conny runs these; GitHub read-only or local; no AWS; raw output to `references-private/`, only redacted copies committed, tag CAPTURED LIVE + date)

All optional: every scene works without them, using the TEAM NOTES first run and `illustration` panels. **None costs
money. None touches AWS.** G1 is also useful for the M4 hand-in itself (is the final hash green?), so run it before the
18:00 ET freeze on 12-01 if possible.

| Task | Scene | Command | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **G1-a** | S05, S16, S18 | `gh api "repos/<owner>/AC215_CareOneX/commits/<final hash>/check-runs" --jq '.check_runs[] \| [.name, .conclusion, .started_at, .completed_at] \| @tsv'` | the 14 names, conclusions and per-job times on the **final** commit (settles "green on the final hash" and gives a second set of timings with 11 system tests) | nothing personal expected; drop `html_url`/`details_url` fields (run ids of a private repo) |
| **G1-b** | S17 | `gh api repos/<owner>/AC215_CareOneX/branches/milestone4/protection --jq '.required_status_checks.contexts'` (and the same for `main`) | the list of required checks, or the 404 "Branch not protected" / 403 message (settles the INFERRED lock) | print only `.required_status_checks.contexts`; never the full JSON (it can list user and team logins) |
| **G1-c** | S05, S09 | in the browser: the latest `milestone4` run's page (job graph) and its Summary (coverage table, unit counts) | two screenshots that fill the missing `ci-run.png` and `coverage-summary.png` | crop the URL bar, avatars and account names; keep job names, times and the table |
| **G1-d** | S12 | `gh api "repos/<owner>/AC215_CareOneX/actions/runs?branch=milestone4&per_page=1" --jq '.workflow_runs[0].id'` → `gh api repos/<owner>/AC215_CareOneX/actions/runs/<id>/jobs --jq '.jobs[] \| select(.name=="system") \| .id'` → `gh api repos/<owner>/AC215_CareOneX/actions/jobs/<job id>/logs \| grep -c CACHED` | the count of `CACHED` lines in the system job (settles whether it reuses any cache) | commit only the count |
| **G1-e** | S05, costs | `gh api repos/<owner>/AC215_CareOneX/actions/runs/<id>/timing --jq '.billable'` | billable milliseconds per OS for one run (settles 16 vs "about 20" runner-minutes) | nothing expected |
| **L5-a** | S14, S15 | exercise 7 (`just demo`, `just test-system`, then `--headed --slowmo 300 -k voice_call`) as a screen recording | the robot hand driving the page on Conny's laptop; the `11 passed` terminal | nothing personal expected; close other tabs and notifications first |
| **L5-b** | S15 | exercise 7's first two lines | the side-by-side `11 skipped` (exit 0) vs `11 errors` (exit 1) | none |
| **L5-c** | S14 (optional) | `uv run --directory tests/system pytest -q -k voice_call --tracing=on --output=/tmp/e11-trace` then `uv run --directory tests/system playwright show-trace /tmp/e11-trace/*/trace.zip` | the trace viewer's timeline of one test (the "dashcam") | none |
| **L5-d** | S01 (optional) | DevTools → Network → WS → Messages during one `just demo` call | the `transcript` messages with the MLTSS line (the season's L2 capture, reused) | none |

**Never for this episode:** any AWS command (none is needed); the CI run URL or job URLs on screen; the full
`…/protection` JSON; GitHub avatars or e-mail-shaped author fields; the 12-digit example ARN from `fakes.py` (mask it).

---

## Glossary of new terms (one intuitive sentence each)

- **CI (continuous integration)**: a robot that runs every check on every proposed change, on a clean machine, before it
  is merged.
- **CD (continuous delivery/deployment)**: the robot also ships a change that passed CI — pushes the image and rolls it
  out. We don't have it.
- **GitHub Actions**: GitHub's built-in robot service that runs our `ci.yml`.
- **Workflow**: one YAML recipe in `.github/workflows/`; ours is `ci.yml`.
- **Trigger (`on:`)**: the events that wake the workflow — a PR, a push to `main`/`milestone4`, a button.
- **`workflow_dispatch`**: the "Run workflow" button.
- **Runner**: the rented, freshly made Linux machine a job runs on, destroyed when the job ends.
- **Job**: a list of steps on one runner; jobs run in parallel unless one `needs` another.
- **Step**: one command (`run:`) or one ready-made action (`uses:`) inside a job.
- **Action**: a published, reusable step, such as `actions/checkout` or `astral-sh/setup-uv`.
- **Matrix**: one job definition copied once per value — our nine services.
- **`needs:`**: "start only after these jobs succeed".
- **`fail-fast: false`**: one red matrix copy doesn't cancel the others.
- **`timeout-minutes`**: the most a job may run before GitHub stops it (default 6 hours; ours 5–20 minutes).
- **Concurrency group**: at most one run per group; in ours, a new push to a PR cancels that PR's stale run.
- **`GITHUB_TOKEN` / `permissions`**: the key GitHub gives each run; ours can only read the code.
- **Cache**: files saved between runs to make the next one faster (uv downloads, Docker layers).
- **Artifact**: files a job uploads for people or later jobs to download (`coverage.xml`, screenshots), kept 7 days.
- **Job summary**: Markdown a job writes to `$GITHUB_STEP_SUMMARY`, shown on the run page.
- **Check / status check**: one green, red or grey result on a PR; our run produces fourteen.
- **Critical path**: the longest chain of jobs that must happen one after another; it sets the run's total time.
- **Lint**: reading code without running it to flag likely bugs.
- **Formatter**: a tool that rewrites spacing and layout to one style (not enforced until M5).
- **Type checker**: a tool that checks declared types are used consistently (none in our CI).
- **ruff**: our Python linter, pinned to 0.16.9; rules E (style errors), F (unused/undefined names), I (import order).
- **ESLint**: the JavaScript linter for the page's scripts, with five bug-catching rules.
- **`.git-blame-ignore-revs`**: a list of commits that `git blame` should skip, so a mechanical clean-up doesn't hide
  the real authors.
- **Lock file check (`uv lock --check`)**: fails if someone changed a project's dependencies without updating its lock.
- **Unit test**: checks one function or module with everything it calls replaced.
- **Integration test**: checks several real pieces together over their real interfaces; only AWS is replaced.
- **System test**: drives the whole running app the way a user would.
- **Live test**: the one test that calls real AWS, run by hand, never in CI.
- **Marker**: a label on a test (`integration`, `system`, `slow`) used to pick a level.
- **`--strict-markers`**: a misspelt marker is an error instead of a silently mis-filed test.
- **Exit code 5**: pytest's "no tests were collected", which CI reads as failure.
- **Test double**: any stand-in for a real dependency during a test.
- **Fake**: a working, simplified replacement — moto's S3, `FakeBedrock`, the scripted voice provider.
- **Stub (`Stubber`)**: a queue of exact expected calls with canned answers; anything unexpected fails.
- **monkeypatch**: pytest's tool for swapping one function, attribute or environment variable for one test.
- **moto**: a library that imitates AWS services in memory.
- **`FakeBedrock`**: our hand-written stand-in for Bedrock's search client that also keeps a diary of the searches.
- **Mock mode (`CAREONEX_MOCK=1`)**: a switch that runs the whole app with bundled passages and a scripted voice, no AWS.
- **Coverage (line)**: the share of code lines that ran during the tests.
- **Branch coverage**: whether each side of every `if` ran (not turned on for us).
- **Coverage floor**: `--cov-fail-under=50` — below 50 % the check turns red.
- **JUnit XML**: the standard test-results file CI reads to count tests.
- **Playwright**: a library that drives a real browser from code.
- **`data-testid`**: a name on a page element agreed for tests, so a restyle can't break them.
- **Fake media flags**: Chromium options that accept the mic prompt and play a WAV file as the microphone.
- **`page.route` / `route_web_socket`**: intercepting the page's own requests to hold, forge or silence them.
- **Fake clock (`page.clock`)**: replacing the page's sense of time so 20 seconds pass instantly.
- **Trace**: a step-by-step replay of a browser test, kept when one fails.
- **`docker buildx bake`**: builds many images from one file in parallel.
- **GHA cache scope**: a named drawer in GitHub's cache, one per image, so the eight don't overwrite each other.
- **Healthcheck / `--wait`**: Compose waits until each container reports healthy before the next step.
- **Branch protection / required checks**: a repository setting that blocks a merge until named checks pass.
- **OIDC role**: a way for GitHub's robot to borrow an AWS identity for minutes without stored keys; creating it is an
  IAM change.
- **Actions minutes**: the machine time a private repository's runs spend, counted against the owner's monthly allowance.

## Misconceptions to address

1. **"Green CI means the voice agent works."** It means our pieces fit with AWS faked; Nova and Bedrock are outside
   every band (S13, S16).
2. **"The system test hears the question."** The fake counts 16,000 bytes and reads a script (S01).
3. **"CI uses AWS."** No job has credentials; `testing` keys are deliberate placeholders (S08, S16).
4. **"CI deploys our app."** It builds eight images and throws them away; no login, no push, no deploy (S12, S17).
5. **"CI runs on every push."** On every PR push and every push to `main`/`milestone4`; a feature branch alone runs
   nothing (S03).
6. **"14 checks = 14 jobs."** 6 jobs; the unit matrix makes nine (S05).
7. **"The unit tests are what make CI slow."** The critical path is lint → build → system (S05).
8. **"Lint fixes formatting."** We lint only; formatting is M5; nothing checks types (S06).
9. **"Mock mode and mocks in tests are the same thing."** One swaps a function for one test; the other switches the
   whole app (S13).
10. **"moto can fake any AWS call."** Not data sources or ingestion jobs; and it can't check parameters the way
    `Stubber` does (S08).
11. **"If both services' unit tests pass, they work together."** Each suite checks its own copy of the agreement; the
    drift experiment keeps both green and turns the integration test red (S11).
12. **"One lookup = one Bedrock search."** Two when a program like MLTSS is named (S11).
13. **"86 % coverage = 86 % correct."** Lines run, not behaviour checked; line not branch (S09).
14. **"The coverage job re-runs the tests."** It has no checkout; it only reads nine files (S09).
15. **"A skipped test is harmless."** In CI a skip is green; our system tests fail instead (S15).
16. **"A required check that was skipped blocks the merge."** GitHub counts a skipped required check as passing; that
    is why `build` must be on the list (S17).
17. **"Branch protection is on."** Unknown; nothing in the repo records it (S17).
18. **"654 unit tests"** — said as fact. 653 unit tests; CI's results file has 654 rows because a skipped module gets
    one. Explained once (S07); elsewhere "653" with a footnote.
19. **"Integration tests run in containers."** They run in one Python process; only the system job uses Docker (S05, S10).

---

## SOURCES (every on-screen fact)

Paths relative to the CareOneX repo at `milestone4` @ `b75a300` unless marked. "digest" = `season2/digests/cicd-testing.md`.

| On-screen fact | Source | Tag |
| --- | --- | --- |
| Header comment: no job has AWS credentials; moto, Stubber, fakes; mock mode; `just` not on runners | `.github/workflows/ci.yml:1-4` | READ IN CODE |
| Triggers `pull_request`, `push` to `main`/`milestone4`, `workflow_dispatch` | `ci.yml:7-11` | READ IN CODE |
| `permissions: contents: read` | `ci.yml:13-14` | READ IN CODE |
| Concurrency group per PR / per run id; cancel only for PRs | `ci.yml:16-18`; `docs/testing.md:216-217` | READ IN CODE; TEAM NOTES |
| Why per-PR groups, not per branch | `docs/milestone4/team-tasks/4-ci-github-actions.md:591` | TEAM NOTES |
| No `paths:` filter, on purpose | `4-ci-github-actions.md:592` | TEAM NOTES |
| Trigger "why"; draft PR on first push; `tests.yml` ran twice | `4-ci-github-actions.md:589, 611-614` | TEAM NOTES |
| `just` isn't installed on the runners; each step names its recipe | `4-ci-github-actions.md:616-617`; `ci.yml:4` | TEAM NOTES; READ IN CODE |
| `lint` steps: ruff 0.16.9 with `--output-format=github`; lock loop; ESLint 10.15.0; three compose configs | `ci.yml:21-42` | READ IN CODE |
| `unit` matrix (9), `fail-fast: false`, `testing` env, cache keyed on `uv.lock`, `uv sync --frozen`, pytest command with `--cov-fail-under=50` | `ci.yml:44-82` | READ IN CODE |
| Evaluation tests only in retrieve's copy (116) | `ci.yml:83-85`; digest §5 | READ IN CODE; MEASURED (digest) |
| Summary step, artifacts kept 7 days | `ci.yml:86-114` | READ IN CODE |
| `coverage` job: `needs: unit`, no checkout, downloads `unit-*`, one table | `ci.yml:116-134` | READ IN CODE |
| `integration` job, one project, `-m integration` | `ci.yml:136-173` | READ IN CODE |
| `build` job: buildx, GHA runtime action, bake 8 targets, per-target scope, `mode=max`; no login, no push | `ci.yml:175-192` | READ IN CODE |
| No `secrets.` and no `login`/push step in `ci.yml` | `grep` at `b75a300` | MEASURED |
| `system` job: `COMPOSE_FILE`, `up --build --wait --wait-timeout 180`, mock guard, Playwright install, pytest flags, failure artifacts, `down` always | `ci.yml:194-261` | READ IN CODE |
| `needs` lines | `ci.yml:46, 117, 137, 176, 195` | READ IN CODE |
| Timeouts 5/10/5/10/20/20; default 6 hours | `ci.yml:23, 48, 120, 139, 178, 197`; `4-ci-github-actions.md:609` | READ IN CODE; TEAM NOTES |
| First run: PR #23, `7efe4f2`, 2026-11-26, all passed, 3 min 20 s; per-job times and counts | `docs/milestone4/ci/README.md:3-24` | TEAM NOTES |
| Critical path 192 s; all jobs 374 s; 16 billed minutes if each job rounds up (1 + 9×1 + 1 + 1 + 2 + 2); ≈ 125 runs a month on Free; timeout ceilings 150 min (ours) vs 5,040 min (6-hour default) | arithmetic on the above; `4-ci-github-actions.md:632-633` ("each job is rounded up") | MEASURED (arithmetic); TEAM NOTES |
| "about 20 runner-minutes per run", "not measured" | `4-ci-github-actions.md:632-635` | TEAM NOTES |
| Coverage table per service | `docs/milestone4/ci/README.md:26-38`; `docs/testing.md:186-197` | TEAM NOTES |
| kb-sync 100 % now; 42 % with only `test_provision.py` + `test_config.py` | local run, 2026-11-30 | MEASURED |
| kb-sync 41 % on `milestone3`; 41 → 100 % with `Stubber` | `4-ci-github-actions.md:280`; `docs/testing.md:200` | TEAM NOTES |
| kb-sync `Stubber` tests (24) and CLI tests; commits | `src/kb-sync/tests/test_provision_steps.py` (24 `def test`), `test_cli.py`; `76fec1b`, `4262791` (11-26) | READ IN CODE; MEASURED (count) |
| Stubber expected `create_data_source` with `chunkingStrategy: "NONE"` | `src/kb-sync/tests/test_provision_steps.py:199-214` | READ IN CODE |
| moto 5.2.5 covers S3 Vectors and KB calls, not data sources or ingestion jobs | `4-ci-github-actions.md:651-652` | TEAM NOTES |
| moto fixture | `src/chunk/tests/conftest.py:13-16` (same in data, extract, validate) | READ IN CODE |
| monkeypatch of the voice agent's `retrieval._post_json` (voice library) in web's unit test | `src/web/tests/test_mock_mode.py:47-48`; `src/voice/careonex_voice/knowledge/retrieval.py:30` | READ IN CODE |
| web `--cov=.` and omit table; 82 % without it | `src/web/pyproject.toml:33-35`; `4-ci-github-actions.md:288` | READ IN CODE; TEAM NOTES |
| "fake AWS, run everything else" and its three reasons | `docs/testing.md:62-63` | TEAM NOTES |
| Pyramid table (what is real / faked per level, run times) | `docs/testing.md:41-45, 65-69` | TEAM NOTES |
| Markers, `--strict-markers` | `src/retrieve/pyproject.toml:50-56` (same pattern in every service) | READ IN CODE |
| Unit counts per service: 201/168/131/47/33/32/24/10/7 = 653; reranker 132 reported | digest §5 (`--collect-only`, 2026-11-30); `docs/milestone4/ci/README.md:12-20` | MEASURED (digest); TEAM NOTES |
| Reranker skips: 7 `importorskip("sagemaker")` + 1 module skip | `src/reranker/tests/test_pipeline_definition.py:181`; `src/reranker/tests/test_train_slow.py:12` | READ IN CODE; MEASURED (digest `-rs`) |
| "8 slow training tests" label | `docs/testing.md:48-49`; `docs/milestone4/ci/README.md:20` | TEAM NOTES (errata) |
| `test_auth.py` four functions | `src/retrieve/tests/api/test_auth.py:11-34` | READ IN CODE |
| `require_api_key`, 401 `unauthorized` | `src/retrieve/careonex_retrieve/api/auth.py:18, 27-33` | READ IN CODE |
| Client sends `x-api-key` from `CAREONEX_RETRIEVE_API_KEY` | `src/voice/careonex_voice/knowledge/retrieval.py:30-36` | READ IN CODE |
| Integration conftest: env, sieve, uvicorn in a thread on a free port, `FakeBedrock` fixture, voice client | `tests/integration/conftest.py:1-2, 10-13, 22-44, 47-57, 60-65` | READ IN CODE |
| `FakeBedrock` (call log, canned results, `ClientError`) | `tests/integration/fakes.py:13-25` | READ IN CODE |
| 10 integration tests pass in 2.70 s | local run, 2026-11-30 | MEASURED |
| One Bedrock search for a question naming no program | `tests/integration/test_voice_to_retrieve.py:25-30` | READ IN CODE |
| Key sent and enforced; 401; `bedrock.calls == []` | `test_voice_to_retrieve.py:33-40` | READ IN CODE |
| AWS error text never reaches the agent or page | `test_voice_to_retrieve.py:56-62`; `test_bridge_to_retrieve.py:96-105, 120-126` | READ IN CODE |
| Bridge test drives the bridge in-process (`TestClient`), sends 8,000 silent samples, message order, two Bedrock calls | `tests/integration/test_bridge_to_retrieve.py:42-65, 68-93` | READ IN CODE |
| Curated search runs beside the main one | `src/retrieve/careonex_retrieve/retriever.py:415, 440` | READ IN CODE |
| Key on the typed path; retrieve's 401 reaches the page as the bridge's 502 | `test_bridge_to_retrieve.py:129-137` (`:136` the 502) | READ IN CODE |
| Voice client unit tests check `X-api-key` by name | `src/voice/tests/test_retrieve_client.py:21-32` | READ IN CODE |
| Drift experiment: header renamed in client + its test → voice 4 passed, retrieve auth 5 passed, integration 2 failed / 8 passed (one on the 401, the typed-path one on the 502) | throw-away copy of the tree, 2026-11-30; `test_bridge_to_retrieve.py:136-137` | MEASURED; READ IN CODE |
| CI builds only the 8 compose images; the deploy image is built by hand | `ci.yml:187`; `deploy/retrieve/Dockerfile:1-3`; `deploy/retrieve/README.md:95-96` | READ IN CODE |
| `--expect-tool` smoke: real Nova must call the tool; mock twin `smoke-mock`; neither in CI | `src/voice/careonex_voice/smoke.py:9, 152`; `justfile:30-32, 58-59`; `ci.yml` (no smoke run) | READ IN CODE |
| Failure artifact `system-failure` (test-results with screenshots + traces, compose logs), only on failure, 7 days | `ci.yml:219, 230-241`; `tests/system/pyproject.toml:12` | READ IN CODE |
| Laptop twins of each check (`just lint`, `just cov`, `just test-integration`, `just demo` + `just test-system`) | `justfile:111-118, 163-169` | READ IN CODE |
| Your 11-26 files: `ci.yml`, coverage setup, kb-sync `Stubber` tests, browser tests' main file | `efe1057`, `e3601e0`, `76fec1b`, `1384460` | READ IN CODE (git) |
| Integration seeds 11-23 (Helen's account); bridge tests 11-26 (Conny's account) | `78f1e25`, `00c6c54`, `3e4a552`; `1384460` | READ IN CODE (git) |
| One root integration project (voice + retrieve in one environment) | `docs/testing.md:32` | TEAM NOTES |
| 9 compose services, 8 with `build:`; default services `retrieve`, `web` | `docker compose … config` (Compose v5.7.1), 2026-11-30 | MEASURED |
| bake and per-image scopes; GHA runtime action; system rebuilds "exactly as `just demo` does" | `4-ci-github-actions.md:603-605` | TEAM NOTES |
| System job rebuilds without the build cache | `ci.yml:208-209` (no cache flags) | INFERRED (G1-d) |
| Mock override: `CAREONEX_MOCK`, fake provider, `volumes: !reset []` | `docker-compose.mock.yml:7-21` | READ IN CODE |
| `just demo` | `justfile:25-28` | READ IN CODE |
| Mock tripwires | `src/retrieve/careonex_retrieve/config.py:16-23`; `src/web/server.py:210-211` | READ IN CODE |
| Mock swaps only the search after validation and key | `src/retrieve/careonex_retrieve/app.py:136-141` | READ IN CODE |
| `/api/status` `mock` is web's own flag | `src/web/server.py:68` | READ IN CODE |
| Healthchecks on retrieve and web; `--wait` comment | `docker-compose.yml:105-109, 156-163` | READ IN CODE |
| Fake provider: 16 kHz, `TRIGGER_BYTES`, `SCRIPTED_QUESTION`, one real lookup with `program: "MLTSS"`, 0.4 s pause, 440 Hz tone, sends no tool result | `src/voice/careonex_voice/providers/fake.py:1-6, 18-22, 25-28, 51-78` | READ IN CODE |
| WAV words | `src/voice/careonex_voice/smoke.py:3-4`; `src/voice/README.md:58` | READ IN CODE |
| WAV format: mono, 16-bit, 16 kHz, 5.3 s | `wave` module, 2026-11-30 | MEASURED |
| "playing our recorded question" | `docs/milestone4/design.md:715` | TEAM NOTES (errata, gentle) |
| Chromium fake-media flags; mic permission; 1280 × 800; 10 s `expect`; `shot()` | `tests/system/conftest.py:17, 45-69` | READ IN CODE |
| System tests import nothing from `src/` | `tests/system/conftest.py:1-4` | READ IN CODE |
| Skip locally, fail when `CI` is set | `tests/system/conftest.py:26-42` | READ IN CODE |
| No app: 11 skipped, exit 0; `CI=true` → 11 errors, exit 1 | local runs at `b75a300`, `uv run --frozen --directory tests/system pytest -q` | MEASURED |
| The 403 test posts to `/api/ask` (HTTP), not the WebSocket; E3's 1008-vs-403 stays open | `test_user_flows.py:105-110`; SEASON2 errata C9 | READ IN CODE; TEAM NOTES (season plan) |
| `-m integration` in `src/voice` → 168 deselected, exit 5 | local run, 2026-11-30 | MEASURED |
| Exit 5 is red on purpose | `4-ci-github-actions.md` B1 | TEAM NOTES |
| 11 system tests (10 functions, one parametrized ×2) | `tests/system/test_user_flows.py`; `--collect-only` → 11 | READ IN CODE; MEASURED |
| `data-testid` only, never CSS class | `test_user_flows.py:3-4` | READ IN CODE |
| Voice call end to end (two transcript lines, `data-tool`, `data-status`, 5 sources, End) | `test_user_flows.py:27-53` | READ IN CODE |
| Hold / forge / 403 / blank / late reply / 20 s timeout | `test_user_flows.py:77-87, 90-102, 105-110, 113-121, 124-149, 152-163` | READ IN CODE |
| `wait_for_timeout(500)` vs "no sleeps" | `test_user_flows.py:144`; `docs/testing.md:238-239` | READ IN CODE; TEAM NOTES |
| Origin allow-list, 403 `forbidden_origin` | `src/web/server.py:34, 104-105` | READ IN CODE |
| Four tests added 11-27 (PR #25, Marco's account) | `d55a162`, `c4021fa`, `fa6dae7`, `09549d7` | READ IN CODE (git) |
| Docs updated to 11 system tests | `2ca6cd4` (11-28) | READ IN CODE (git) |
| Five CI screenshots on file; `ci-run.png`/`coverage-summary.png` planned, absent | `docs/milestone4/ci/system-screenshots/` (5); `4-ci-github-actions.md:794-795`; `ls` | READ IN CODE; TEAM NOTES; MEASURED |
| ruff config: E, F, I; E501 ignored; formatting M5; E402 per-file | `ruff.toml:1-13` | READ IN CODE |
| ESLint five rules; browser and worklet globals | `eslint.config.mjs:1-26` | READ IN CODE |
| `.git-blame-ignore-revs` lists the auto-fix | `.git-blame-ignore-revs:1-2` | READ IN CODE |
| 122 → 99 auto-fixed → 23 hand fixes (10 E731, 9 E701/E702, 2 E741, 2 F841) | `4-ci-github-actions.md:150-170` | TEAM NOTES |
| ESLint's first finding: `args` unused in `handleTool()` | `4-ci-github-actions.md:239-242` | TEAM NOTES |
| `ruff format` would rewrite 159 of 198 files | `4-ci-github-actions.md:114` | TEAM NOTES |
| Formatting not enforced in M4 ("would rewrite most files") | `docs/milestone4/design.md:749` | TEAM NOTES |
| `ThreeLenses` real lines: unused `import hashlib` removed by `--fix`; `put = lambda …` → `def put`; `l` → `subparser` | `git show 57f064b -- src/chunk/careonex_chunk/experiment.py`; `git show 032bcb1 -- src/data/tests/test_snapshot.py src/data/careonex_data/cli.py` | READ IN CODE (git) |
| Ruff commits (Marco, 11-23) | `db41fc8`, `57f064b`, `032bcb1`, `b5ec887` | READ IN CODE (git) |
| ruff, ESLint pass; 11 locks current | local runs, 2026-11-30 | MEASURED |
| `tests.yml` first version (10-19, 7 services): `on: push, pull_request`, 7-service matrix, `testing` keys, compose check | `git show 57575f1:.github/workflows/tests.yml` | READ IN CODE (git) |
| `tests.yml` at M2: 8 services (web joined the same day, `804cb13`); by M3: 9 (+ reranker, `c132bdf`, 11-06) + `compose-config` = 10 checks | `git show origin/milestone2:.github/workflows/tests.yml`; `git show c132bdf:.github/workflows/tests.yml` | READ IN CODE (git) |
| Workflow history 10-19 → 11-26 | `git log -- .github/workflows/` (`57575f1`, `804cb13`, `c132bdf`, `efe1057`) | READ IN CODE (git) |
| M4 owners in the plan | `4-ci-github-actions.md:3` (Caroline); `5-integration-system-tests.md:3` (Helen) | TEAM NOTES |
| What tests don't cover, and what does | `docs/testing.md:219-227`; `docs/milestone4/design.md:763-765` | TEAM NOTES |
| Real-Nova screenshots | `docs/milestone4/demo/*-real.png` (4) | READ IN CODE (files) |
| Live test: 5 tests, skipped unless `CAREONEX_API_URL` | `src/retrieve/tests/api/test_live_api.py:3, 14`; digest §9.4 | READ IN CODE; MEASURED (digest) |
| Why CI never gets AWS credentials (three reasons) | `4-ci-github-actions.md:619-625` | TEAM NOTES |
| Rule 4: never create or change IAM roles or policies | `AGENTS.md:44` | READ IN CODE |
| Required checks: only Nadir; include `build` (skipped = passing); Pro needed on a private repo; fallback rule | `4-ci-github-actions.md:764-788` | TEAM NOTES |
| Branch protection status not recorded anywhere | digest §12 (grep of README, design, OPEN_ITEMS, team-tasks) | MEASURED (digest) |
| M5 list: deploy whole app, recreate retrieve, deploy on merge from CI, `ruff format` | `docs/milestone4/design.md:767-772` | TEAM NOTES |
| M3 service torn down 2026-11-26 | `docs/milestone4/design.md:245-250` | TEAM NOTES |
| The four hand-run deploy lines a CD job would automate | `deploy/retrieve/README.md:169, 172, 282-283` | READ IN CODE |
| Badge on `milestone4` | `README.md:3` (URL not shown) | READ IN CODE |
| Course chapters L9 02:55/06:43/09:12/13:18/18:11/22:30; L21 03:24/05:21/06:57/12:36/14:49/16:17/25:40; L23 18:17/21:53 | video repo `videos/ac215-l09-ci-testing/output/chapters.txt`, `videos/ac215-l21-cicd-github-actions/output/chapters.txt`, `videos/ac215-l23-final-cicd/output/chapters.txt` | TEAM NOTES (video) |

---

## Errata to state (kindly, with the fix)

Errata 1–3 and 5 are **not** shown in their scenes: they appear together on S18's single "docs to fix" card. The
others are unchanged.

1. **"8 slow training tests skipped"** (`docs/testing.md:48-49`, `docs/milestone4/ci/README.md:20`). Really 7 tests
   skipped for a missing `sagemaker` SDK plus 1 skipped module holding the 2 slow tests (MEASURED). Fix: "7 pipeline
   tests skip without the SageMaker SDK; the slow-training module (2 tests) skips without the train extra."
2. **654 vs 653.** The README and docs say 654 unit tests; pytest collects 653. Both are right about different things.
   Fix: "653 unit tests (654 rows in CI's results file, which gives one skipped module a row)."
3. **The CI evidence page shows 7 system tests**; there are 11 since 11-27. Fix: re-capture after G1-a and update
   `docs/milestone4/ci/README.md:24`.
4. **`ci-run.png` and `coverage-summary.png` are missing** though the plan lists them (`4-ci-github-actions.md:794-795`).
   Fix: G1-c screenshots.
5. **"No sleeps"** (`docs/testing.md:238-239`) vs one deliberate `wait_for_timeout(500)` (`test_user_flows.py:144`).
   Fix: "no sleeps, except one 0.5 s wait that checks that nothing happens."
6. **"Playing our recorded question"** (`docs/milestone4/design.md:715`) is true but suggests the words are recognised.
   Fix: add "(the fake provider counts the bytes; it does not listen)".
7. **The team README's workstream-4 summary** (build with `docker compose build`, concurrency per branch, "moto doesn't
   cover S3 Vectors") predates the final design. Fix: point it at `4-ci-github-actions.md` A3/A4.
8. **"Three per run"** in `test_live_api.py:7` vs six in `docs/testing.md:148-149`. Fix the docstring (each question
   names a program, so two searches each).

## Costs and teardown

- **AWS: $0.** No job has credentials; nothing in this episode calls AWS (GOLD tag "AWS: none" on the runner frames).
- **GitHub Actions minutes (GOLD):** the repo is private, so minutes count against the owner's allowance (2,000 a month
  on Free, 3,000 on Pro; TEAM NOTES `4-ci-github-actions.md:632-633`). The first run used ≈ 374 s ≈ 6.2 minutes of
  machine time, ≈ 16 billed minutes if each job rounds up (`build` and `system` round up to 2 each) → about 125 runs a
  month on Free (MEASURED arithmetic; G1-e settles). Timeouts are the budget's guard: ceiling 150 minutes per run with
  ours vs 5,040 with GitHub's 6-hour default (S05). Artifacts kept 7 days count against
  storage.
- **Laptop:** `just demo` runs two containers; `just down` stops them. `just test-system` downloads Chromium once.
- Nothing to tear down.

## Things never to do (on screen)

Season list (SEASON2.md "Never on screen") plus, for this episode:
- Never show the CI run URL, job URLs or run ids of the private repository; draw `<RUN_URL>`.
- Never show the 12-digit example account number inside `FakeBedrock`'s error (`fakes.py:24`), even though it is
  AWS's public documentation example: draw `<EXAMPLE_ACCOUNT_ID>`. Likewise the fake KB id: `<FAKE_KB>`.
- Never show GitHub avatars, logins next to faces, or author e-mail fields; git authors by first name only (Helen's
  account name is not shown).
- Never show the full branch-protection JSON (it can list people and teams).
- Never claim CI is green on the final hash, or that required checks are set, without G1 (say INFERRED/unknown).
- Never say "the test hears the question" or "CI tests Nova".
- Never call the build job a deploy; never draw an arrow from CI into ECR.
- Never imply Conny typed a command she can't recall; authorship via git, framing "you shipped this".
- No GitHub or CareOneX logos; the GitHub UI only as a schematic `illustration` or a redacted G1-c screenshot.

## Notes for script and scene authors

- Numbers in words when spoken ("six hundred fifty-three"), digits on screen. Say "C-I", "C-D", "Y-A-M-L"; `ci.yml` is
  "C-I dot yaml"; `pytest` is "pie-test"; `uv` is "you-vee"; `ruff` rhymes with "tough"; never read hashes aloud.
- Keep the two "mocks" apart in every sentence: "mock mode" (the whole app) vs "a stand-in" or "a swap" (one test).
- `RunnerLife` and `JobDAG` must use the same runner glyph, so the viewer learns "one box = one rented machine".
- The hook's WHITE bubble must never turn YELLOW: the system never hears it.
- When showing test code, cut fixtures and imports; keep the assert lines verbatim.
- Born-on chips in S02 carry the **date only**; the person lane's colour shows whose account. The plan-vs-git
  difference ("plan: Caroline · committed: Conny") is shown once, on S18's "your files" card, next to what to say.
- `illustration` tag on every GitHub-UI drawing; `stand-in` tag on mock-mode frames (AC215 convention).

## Left for `exercises.md`

The eight exercises above; the "Test yourself" answers; a one-page cheat sheet "read `ci.yml` in five minutes" (each
top-level key and job with its line numbers); and a mini-task for the M4 hand-in: run G1-a and G1-b, write the result
in two lines for the team.

## Open questions

1. **Is CI green on the final M4 hash, with 11 system tests?** Unknown offline. G1-a (before the 18:00 ET freeze).
2. **Are required checks set on `milestone4` and `main`?** Unknown; nothing in the repo records it. G1-b. If not set,
   the honest TF answer is "the team rule is never merge a red PR".
3. **Does the `system` job reuse any Docker cache?** INFERRED no. G1-d.
4. **Real runner-minutes per run** (16 by arithmetic vs the team's "about 20"). G1-e.
5. **Authorship split of the 11-26 commits** (plan: Caroline for CI, Helen for tests; git: Conny's account). Ask the
   team how the work was divided; phrase on camera per Conny's decision 5 in the E0 brief.
6. **How will M5 deploy credentials be granted** (OIDC role created by Nadir or the course staff)? Ask Nadir; until then
   the CD half stays dashed and INFERRED.
7. *(Resolved for this brief.)* `test_retrieve_client.py:21-32` checks the header by name, so a careless one-sided
   rename is caught by voice's own unit test; the integration test's unique value is catching a *consistent* change on
   one side (MEASURED drift experiment). The script must not say "a rename passes both suites" without that qualifier.
8. **The INFERRED "first half-second of the WAV"** in S01: keep it as a PURPLE aside, or drop it if a local trace shows
   leading silence in `question.wav`.
