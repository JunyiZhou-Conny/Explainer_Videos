# CareOneX S2 E11 · One push: what did fourteen green checks prove? — narration script & visual plan (v1)

Series: *CareOneX*, season 2 (`videos/careonex-series/SEASON2.md`, section "E11"). The design is `BRIEF.md`
(binding; every on-screen fact rests on its conflict table and SOURCES). Facts: the CareOneX repo, branch
`milestone4` @ `b75a300` (2026-11-28); measurements re-run offline for the brief on 2026-11-30. No AWS anywhere.

Audience: Conny (Junyi) first: knows RAG deeply and has produced the AC215 L9 / L21 / L23 videos, so she knows the
generic CI ideas; what she lacks is the map onto **our** `ci.yml` and **our** tests. Framing everywhere: "you
shipped this; here is what each line does". Goal (BRIEF "After the video"): read `ci.yml`, draw the job graph with
real timings, tell lint / format / type-check apart, place our numbers on the pyramid, name the test doubles,
read coverage honestly, explain one integration test, name the guards that keep green honest, and say what green
cannot prove and what CD would need.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, over a quiet music bed) and shown as subtitles
(Chinese above, English below).

Conventions
- `SAY:` lines are spoken verbatim and become the subtitles. Plain spoken English: no backticks, no symbols, no
  parentheses. Numbers that matter are written as words; HTTP codes as "four oh one"; paths as words ("ci dot
  yaml"); hashes and run ids are never read. "CareOneX" is never spoken. Every spoken sentence starts with a
  capital letter or a digit (`explainer.voice.split_sentences` splits only there; the same split drives the
  subtitle cues and the Chinese alignment).
- `SHOW:` describes what is on screen during the following `SAY:` line, and what moves. Clear the stage between
  beats; fade everything out at the end of each scene. Code panels ≤ 12 lines, asserts verbatim, fixtures cut.
- `PONDER(8 s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=8)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Five in the video.
- Quick checks (`q1`–`q7`): a small YELLOW-outlined card with the question appears while the SAY asks it, stays
  about 2 s after the question (use `self.wait(2)` after the question anchor), and the answer follows in the same
  SAY. No timer.
- Tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE) · `illustration` (any GitHub-UI drawing) ·
  `stand-in` (mock-mode frames).
- Colours (BRIEF "Colours"): GitHub runner WHITE outline tagged GITHUB RUNNER (never BLUE), dissolves at job end;
  our code BLUE, the voice agent a lighter-BLUE LIBRARY box inside `web`; laptop GREY; things that survive a runner
  (caches, artifacts) GREEN in a "GitHub storage" strip outside every runner; AWS ORANGE, dashed with FAKE when a
  stand-in plays it, solid but greyed behind glass where CI never reaches; HTTP / ports / WebSocket PINK; a request
  in flight a YELLOW token; check chips: passed = WHITE tick on a small green chip, failed RED cross, skipped GREY
  dash, cancelled GREY slash; the MLTSS question YELLOW strip; the WAV's real question a WHITE speech bubble (never
  YELLOW); Actions minutes GOLD; bugs / stale doc lines RED; INFERRED PURPLE. Never TEAL boxes.
- Placeholders, never real values: `<RUN_URL>`, `<TEAM_ACCOUNT_ID>`, `<EXAMPLE_ACCOUNT_ID>`, `<FAKE_KB>`,
  `<SERVICE_URL>`, `<KB_ID>`, `<owner>/AC215_CareOneX`. Git authors by first name only.
- Journey tracker (top strip, small): push → runner → lint → unit (+coverage) → integration → build → system, plus a
  dashed "deploy (M5)"; the current hop lit (`journey()` in `scenes/common.py`).
- Parts: part 1 = S01–S09 "From push to unit tests"; part 2 = S10–S19 "From real HTTP to a real browser". (The
  brief's S15b is S16 here; the brief's S16–S18 are S17–S19.)

---

## S01 · The microphone that hears one thing — `s01_hook.py` · `TwoQuestions`

SHOW: Title card "One push" with the small calendar ribbon (cursor 11-26, "M4"). Then a schematic Chromium window
(1280 × 800, `illustration`); a GREY `code_panel()` beside it from `tests/system/conftest.py:49-53` with the three
flags `--use-fake-ui-for-media-stream`, `--use-fake-device-for-media-stream`,
`--use-file-for-fake-audio-capture=…/question.wav`. A WHITE person glyph and a WHITE speech bubble: "My mother lives
in New Jersey. Does Medicaid pay for someone to come to the house to help her?" A cassette `question.wav` plugs into
the window's mic. Tag READ IN CODE; MEASURED chip "mono · 16-bit · 16 kHz · 5.3 s".
SAY: A robot opens a real browser, Chromium, and plugs a recording into its microphone. On the recording, a person asks: My mother lives in New Jersey. Does Medicaid pay for someone to come to the house to help her?

SHOW: `TwoQuestions`: the bubble's text turns into a waveform ribbon (bars) that flows into the page (BLUE), along
the PINK double line `/ws/voice`, into the bridge (BLUE), into a light-BLUE box `FakeSession`. The transcript slot
on the page prints the YELLOW strip "What is the income limit for MLTSS in New Jersey?". Below, the assert
(`test_user_flows.py:39`): `expect(messages.first).to_contain_text("What is the income limit for MLTSS in New
Jersey?")`, then a passed chip `test_a_voice_call_end_to_end · passed`.
SAY: The page streams that sound over its voice line to our server. A moment later, the page prints the caller's question: What is the income limit for MLTSS in New Jersey? The test checks for exactly that sentence, and it passes.

SHOW: Clear. The two sentences stacked: WHITE bubble on top, YELLOW strip below. Every word not shared gets a thin
RED strike; only "New Jersey" stays bright in both. One GREY line: "MLTSS = New Jersey Medicaid's long-term-care
program".
SAY: Put the two side by side. They share two words, New Jersey, and nothing else. MLTSS is New Jersey Medicaid's long-term care program, so this is not a clever paraphrase.

SHOW: The cassette is swapped for a flat line labelled "silence" (`test_bridge_to_retrieve.py:55`: 8,000 silent
samples); the same YELLOW MLTSS strip comes back; passed chip. Card (3 s): "Medicaid in — or silence in. Same MLTSS
out. Green. Bug?"
SAY: Now feed it silence instead of the recording. One of our integration tests does exactly that, and the very same MLTSS question comes back. Medicaid in, or silence in: same question out, and the check is green. Is that a bug?

SHOW: The reveal. `FakeSession` grows a byte counter that counts `0 → 16,000`; small text under it "16,000 Hz × 2
bytes × 0.5 s"; a GREY "ears" icon on the box is crossed out; at 16,000 the counter flashes and a YELLOW script card
slides out of a drawer labelled `SCRIPTED_QUESTION` into the transcript. Code panel `providers/fake.py:19-20` and
`:51-57` with `TRIGGER_BYTES = SAMPLE_RATE * 2 // 2` circled. PURPLE INFERRED tag: "roughly the first half-second —
'My moth—' — is all that arrived before the script took over".
SAY: No, it is a design decision. In mock mode the voice is a fake provider, a ventriloquist's dummy. It counts sixteen thousand bytes of sound, half a second of audio, and then reads its scripted line. It never listens. Roughly the first half second of the recording is all that arrives before the script takes over.

SHOW: Quick check card q1: "So what would make the page print a different question?" Then the answer line under
it: "only editing `SCRIPTED_QUESTION` in `fake.py`".
SAY: Quick check. So what would make the page print a different question? Only editing the scripted question in the fake provider's file. No recording ever could.

SHOW: Pull back: the chain page → mic code → WebSocket → bridge → tool call → HTTP lookup, all solid BLUE / PINK,
the dummy dashed in the middle. The journey tracker appears at the top with "push" lit; a counter chip "14 checks".
Fade out.
SAY: Everything around that dummy is real: the page, the microphone code, the voice line, the bridge, the tool call, and the lookup over HTTP. By the end of this video, you will know, for every one of our fourteen checks, what is real and what is a stand-in, why there is no AWS anywhere in it, and what green can and cannot promise a teaching fellow.

---

## S02 · From tests dot yaml to ci dot yaml — `s02_born_on.py` · `BornOn`

SHOW: `BornOn`: the season ribbon 09-29 → 12-01 with person lanes (Nadir GOLD · Caroline PINK · Junyi `#9FB4FF` ·
Marco TEAL · Helen GREY). A file icon `tests.yml` drops onto 10-19 in Nadir's lane, stamped M2. Its code panel
(`57575f1`, 36 lines; shown trimmed): `on: push / pull_request` and `AWS_ACCESS_KEY_ID: testing` highlighted, with
the caption "the fake keys were there from day one". Tag READ IN CODE (git).
SAY: This robot did not arrive in Milestone four from nothing. On October nineteenth, a tiny workflow file appeared, called tests dot yaml: thirty-six lines that ran seven services' unit tests on every push, offline. It already set fake AWS keys, the word testing, from day one.

SHOW: Matrix cards grow on the file: 7 → 8 (web, chip 10-19) → 9 (reranker, chip 11-06). Counter: "tests.yml: 2 jobs,
10 checks by M3 (9 services + compose)".
SAY: The web service, which serves the page, joined the same day, making eight, and the reranker joined on November sixth, making nine by Milestone three.

SHOW: Date chips on 11-23 in their lanes: "ruff" (Marco's lane), "mock mode", "test seeds" (Helen's lane). On 11-26
in Junyi's lane `ci.yml` (261 lines, stamped M4) replaces `tests.yml` with a short dissolve; six job names fan out:
lint · unit · coverage · integration · build · system. Counter: "ci.yml: 6 jobs, 14 checks". Chips carry dates only.
Then a small RED-outlined note on the old file: "ran twice per PR push". Fade out.
SAY: Milestone four rebuilt it in one week. Lint rules arrived on November twenty-third, mock mode the same evening, and the first integration and browser test seeds came from Helen. On November twenty-sixth, the new file, ci dot yaml, replaced it, committed under your account, Conny: six jobs, fourteen checks, and a browser inside. The old file had one quirk worth remembering: it ran twice for every push to a pull request.

---

## S03 · A robot with a clean room — `s03_runner.py` · `RunnerLife`

SHOW: Journey tracker: "runner" lit. `ci.yml:7-14` in a code panel: `on: pull_request:`, `push: branches: [main,
milestone4]`, `workflow_dispatch:`, `permissions: contents: read`. Three trigger icons (PR, push to two named
branches, a "Run workflow" button) each start a run (a WHITE dot travelling to a run box). A fourth icon "push to
`m4/foo`, no PR" hits a wall: nothing starts (shown, not narrated). GREY course tag "AC215 L21, 05:21".
SAY: A workflow is a recipe GitHub follows when something happens. Ours wakes up for three things: any pull request, a push to main or to milestone four, and a button called run workflow.

SHOW: `RunnerLife`, first half: a WHITE box "GITHUB RUNNER · ubuntu-latest" materialises empty ("fresh VM, nothing
installed"). A GREY laptop beside it, crossed out: "nothing from your laptop". GREY course tag "AC215 L21, 12:36".
SAY: Each job gets a brand new rented Linux machine, called a runner. Think of a hotel room: clean on arrival, wiped at checkout. Nothing from your laptop, and nothing from yesterday's run, can make a test pass by accident.

SHOW: The runner fills step by step on a horizontal timeline: `actions/checkout` (code slides in, BLUE);
`astral-sh/setup-uv` (a GREEN cache box drops from the "GitHub storage" strip above the runner, sticky note
`src/retrieve/uv.lock`); `uv sync --frozen`; `pytest` (a progress bar). Tag READ IN CODE (`ci.yml:25-28, 76-82`).
SAY: Watch one runner's life. It starts empty and checks out our code. It restores a saved cache of downloads, keyed on the lock file, and installs exactly what the lock file says, no more and no less. Then it runs the tests.

SHOW: A WHITE visitor badge pins to the runner: `GITHUB_TOKEN · contents: read`; three greyed actions struck: push ·
comment · release. A sticky note: "`just` isn't installed on the runners — each step names the recipe it mirrors"
(`ci.yml:4`). Then the ponder card.
SAY: Its badge says contents, read. The token GitHub hands each run can read our code, but it cannot push, comment, or publish a release. And just is not installed on the runners, so each step names the just recipe it mirrors. Now notice the push that starts nothing: a push to a feature branch with no pull request.
PONDER(8 s, "The old tests.yml ran on every push.\nWhy did ci.yml stop doing that?")

SHOW: Two run boxes for one PR push (labels "push", "pull_request") merge into one; caption "open a draft PR on your
first push" (TEAM NOTES `4-ci-github-actions.md:611-614`). Fade out.
SAY: Because every push to a branch with a pull request ran twice, once as a push and once as a pull request, doubling the minutes. Now a feature branch is checked through its pull request. So open a draft pull request on your first push.

---

## S04 · Lanes, and what survives a runner — `s04_lanes.py` · `ConcurrencyLanes`

SHOW: `ci.yml:16-18` (the `concurrency` expression) small at the top. `ConcurrencyLanes` lane 1 "PR #23 · group
`ci-23`": push 1 starts a run; push 2 arrives (a new commit dot); run 1 gets a GREY slash and "cancelled" stamp; run 2
continues to a green chip.
SAY: Two small rules make the runs trustworthy. First, lanes. A new push to a pull request cancels that pull request's older run: there is no point finishing a test of code you have already replaced.

SHOW: Lane 2 "`milestone4` pushes · group `ci-<run id>`": three merges in five minutes, three runs, each in its own box,
all run to green. Inset (TEAM NOTES `:591`): the rejected "one group per branch": the middle run ends "cancelled",
RED caption "the submitted commit has no result".
SAY: But every push to milestone four gets a lane of its own, so a merge's run is never cancelled, and the commit we submit always has a result. With one lane per branch, a lane allows one run in progress and one waiting, and a newer waiting run replaces the older one. So three quick merges could leave the middle one cancelled, with no result at all.

SHOW: Clear. Back to `RunnerLife`, the end: a Markdown "summary" card floats up to a run page (`illustration`); a
GREEN `coverage.xml` box rises into the storage strip with a `retention-days: 7` tag; then the runner dissolves into
particles. Only the GREEN boxes remain. Caption: "only caches and artifacts survive". Fade out.
SAY: Second, what survives. When a job ends, its machine is destroyed. Only two things outlive it: the cache, which makes the next run faster, and the artifacts, the reports it leaves behind, kept for seven days.

---

## S05 · The job graph — `s05_jobdag.py` · `JobDAG`

SHOW: Journey tracker: lint → unit → integration → build → system lit. `JobDAG` on a time axis 0 → 200 s. `lint`
(0–21 s) draws first; chip `ci.yml:21-23`. GREY course tag "AC215 L21, 06:57".
SAY: Now the whole graph: six jobs, fourteen checks. Lint goes first, because it is cheap: twenty-one seconds. If the code fails these quick checks, there is no point renting more machines.

SHOW: From lint's right edge three `needs: lint` arrows fan out. A stack of nine `unit (…)` cards (each card's width =
its time, 12–24 s); chips `strategy.fail-fast: false` (`:50`) and the matrix `include` list (`:52-61`) with
`kb-sync → careonex_kb` circled. Beat: one unit card turns RED; the eight siblings keep running (a ghost shows what
`fail-fast: true` would do: GREY cancelled slashes).
SAY: Then three lanes start at once. The unit job is one definition, copied nine times by a matrix, one copy per service. Each copy has its own check name, so a red check called unit voice tells you exactly where to look. And fail fast is off, so one red copy does not cancel the other eight.

SHOW: `coverage` (6 s) after the stack with `needs: unit` (`:117`); `integration` (18 s) alongside; `build` (87 s)
→ `system` (84 s) with `needs: build` (`:195`).
SAY: Coverage waits for all nine unit copies. Integration runs alongside them. Build makes all eight images, and only if they all build does the system job start the app and open a browser.

SHOW: A YELLOW highlighter traces `lint → build → system`; a bracket: "21 + 87 + 84 = 192 s = 3 min 12 s" and "+ ~8 s
of runner start-ups = 3 min 20 s" (PURPLE INFERRED on the 8 s). The unit stack dims: "side street". Tags TEAM NOTES
(times, `docs/milestone4/ci/README.md:9-24`), MEASURED (arithmetic).
SAY: Read the clock. The first run took three minutes and twenty seconds, and almost all of it is one chain: lint, build, system. That is one hundred ninety-two seconds; the other eight or so are machines starting up between jobs. The unit tests, all nine copies, are a side street.

SHOW: Each node's border grows a faint ghost length = its `timeout-minutes` (5 / 10 / 5 / 10 / 20 / 20) that dwarfs
the real bar; a GREY note "GitHub's default: 6 hours". GOLD coin tag: "≈ 16 billed minutes per run → ≈ 125 runs a
month on Free (2,000 min)"; small GOLD line "ceiling with our timeouts 150 min · with the default 5,040 min".
MEASURED arithmetic on TEAM NOTES; small PURPLE "G1-e settles the 16".
SAY: Each job also has a timeout. GitHub would let a stuck job run for six hours; ours stop at five, ten or twenty minutes, because one hung job could burn the month's free minutes. A normal run costs about sixteen billed minutes, so the free plan's two thousand minutes last roughly one hundred twenty-five runs.

SHOW: A counter in the corner ticks 1 + 9 + 1 + 1 + 1 + 1 = 14; when it completes, a second line: "= 14 rented
machines, none of which can see another's disk". Each node gets a tiny WHITE runner glyph.
SAY: Count the checks: one lint, nine unit, one coverage, one integration, one build, one system. Fourteen checks are fourteen rented machines, and none of them can see another's disk.

SHOW: Quick check card q2: "Why does `system` wait for `build`, but `integration` doesn't?"; then `integration`
drawn as one Python process box, `system` as a Docker stack. Fade out.
SAY: Quick check. Why does the system job wait for build, while integration does not? Integration runs Python in one process, with no containers. The system job starts the Docker stack, which is pointless if an image does not build.

---

## S06 · Spell-checkers for code — `s06_lint.py` · `ThreeLenses`

SHOW: Journey tracker: "lint" lit. `ci.yml:29-42` as four step cards: Ruff · lock check · ESLint · compose config.
GREY course tag "AC215 L9, 06:43".
SAY: First job, lint. Lint is a spell-checker for code. It reads without running anything, and flags things that are almost always bugs: an import you never use, a name that does not exist, two statements crammed onto one line.

SHOW: `ThreeLenses`: a snippet, each line labelled with its file: `import hashlib` (`experiment.py`), `put = lambda
key, body: s3.put_object(…)` (`test_snapshot.py`), `l = sub.add_parser(name, help=help_)` (`cli.py`), and one
`illustration` line `def top_k() -> str: return 5`. The lint lens slides over: `F401`, `E731`, `E741` light RED; the
real after-hunks drop in (line deleted; `def put(key, body): return …`; `subparser = …`). Tally on screen only:
"122 findings → `--fix` removes 99 → 23 by hand" (TEAM NOTES, Marco, 11-23).
SAY: Here are three real lines from our own code, before the clean-up. Ruff flags the unused import, the lambda given a name, and a variable called l, which looks like the digit one. The fixes are what you see dropping in.

SHOW: The format lens slides over: would re-space and re-quote; GREY stamp "not enforced until M5"; `ruff.toml:1-13`
with `select = ["E", "F", "I"]`, `ignore = ["E501"]`. The type lens: only it lights the `illustration` line; GREY
stamp "no type checker in CI".
SAY: Lint is not a formatter, which would rewrite spacing and quotes. We turned formatting off until Milestone five, because it would have rewritten one hundred fifty-nine of one hundred ninety-eight files and collided with every open branch. And it is not a type checker: nothing in CI checks our type hints.

SHOW: A commit-blame strip: a file's blame column shows "ruff" on its import lines; `.git-blame-ignore-revs:1-2` lifts
that commit out and the real authors (first names) drop back in.
SAY: The clean-up landed as one mechanical commit. A file called git blame ignore revs tells blame to skip that commit, so the real author of each line still shows.

SHOW: ESLint mini-lens over an `app.js` snippet: `args` assigned in `handleTool()` and never used, RED. `eslint.config.mjs`
five rules as chips. Then two small terminals (MEASURED): a lock check going RED on an edited `pyproject.toml` ("The
lockfile at `uv.lock` needs to be updated"), then `11 ok`; three Compose overlays each passing `config -q`. Final
line `uvx ruff@0.16.9 check src evaluation tests` → `All checks passed!`.
SAY: ESLint does the same for the page's JavaScript, with just five rules that catch real bugs. On its first run it found one: a variable called args, assigned in handle tool and never used. Two more checks ride along. Every lock file must match its project file, and our three Compose variants must parse.

SHOW: Quick check card q3: "Would ruff catch `retreive` inside a URL string?" → the string glows WHITE (text), a
GREY "not a name" label. Fade out.
SAY: Quick check. Would ruff catch retrieve misspelled inside a URL string? No. That is text, not a name; lint checks names and structure, so a test has to catch it.

---

## S07 · Unit tests, the bottom of the pyramid — `s07_unit.py` · `UnitLayer`

SHOW: Journey tracker: "unit" lit. The test pyramid draws as an outline; its bottom layer fills with nine blocks sized
by count: retrieve 201, voice 168, reranker 131, kb-sync 47, chunk 33, web 32, extract 24, data 10, validate 7 =
**653**; a side block "evaluation 116 (in retrieve's job)". Strip beside it: "real: one function · faked: everything
it calls". GREY course tag "AC215 L9, 09:12".
SAY: Next, unit tests: the bottom of the pyramid. A unit test checks one piece on the bench, with everything it calls replaced. Each service has its own folder of them, and its own environment.

SHOW: The CI command (`ci.yml:79-82`) with `-m "not integration and not system"` highlighted;
`src/retrieve/pyproject.toml:50-56` markers with `addopts = "--strict-markers"`; a misspelt marker `@pytest.mark.integraton`
turns RED "error".
SAY: CI runs them with one filter: everything not marked integration or system. Markers are labels on tests, and strict markers turns a misspelled label into an error, so a test cannot silently fall into the wrong level.

SHOW: `src/retrieve/tests/api/test_auth.py:11-34` trimmed to the four test names and asserts: no key configured →
open; right key → passes; missing or wrong → 401 `unauthorized`. A BLUE "bouncer" box `require_api_key(...)` called
directly: "no app, no HTTP".
SAY: Here is the smallest one that matters: retrieve's key check, called as a plain function. No app, no HTTP. With no key configured, the door is open; the right key passes; a missing or wrong key gets a four oh one.

SHOW: Caption under the bouncer: "proves the rule · not that anyone sends the key" with a small "→ part 2" chip.
SAY: It proves the bouncer's rule. It does not prove that anyone actually sends the key. Remember that for part two.

SHOW: A JUnit results sheet (`junit.xml`, "CI's results file") scrolls past with 654 rows; one GREY row "test_train_slow.py
— module skipped"; caption "a skipped module is one row but not a test". The bottom layer's number stays "653" with a
small footnote "(654 in CI's results file)". Tag MEASURED. Fade out.
SAY: And one number for a teaching fellow: six hundred fifty-three unit tests. CI's results file, the sheet it reads to count, shows six hundred fifty-four rows, because one skipped module gets a row of its own without being a test.

---

## S08 · Test doubles: fake, stub, swap — `s08_doubles.py` · `DoublesBench`

SHOW: A sign "fake AWS, run everything else" (`docs/testing.md:62-63`) and three chips: no credentials · every real
call costs money · AWS's answers change. GREY course tag "AC215 L9, 02:55".
SAY: To test one piece, you replace its neighbours with stand-ins, called test doubles. Our rule is written in the testing doc: fake AWS, run everything else. There are three reasons: CI has no credentials, every real call costs money, and AWS's answers change.

SHOW: `DoublesBench` station 1, "moto, the toy kitchen": a dashed ORANGE mini-S3 (FAKE) in a glass dome;
`put_object("raw/x.html")` drops a GREEN card in; `list_objects_v2` returns it. Code panel
`src/chunk/tests/conftest.py:13-16` (`with mock_aws(): yield boto3.client("s3", …)`).
SAY: A fake is a working toy. The moto library gives us an in-memory S3 that really stores what you put in it, and really lists it back.

SHOW: Between stations, moto's coverage card for our calls: S3 ✓ · S3 Vectors ✓ · Knowledge Base ✓ · data sources ✗ ·
ingestion jobs ✗ (TEAM NOTES `:651-652`). Station 2, "`Stubber`, the switchboard with a script": a boto3 client with a
queue of index cards (`list_data_sources {knowledgeBaseId: KB1, maxResults: 100}`, `create_data_source {…
chunkingStrategy: "NONE" …}`); a matching call pops the top card; a call with a different parameter flashes the card
RED "expected … got …". Code panel `src/kb-sync/tests/test_provision_steps.py:199-214` with `"chunkingStrategy":
"NONE"` circled.
SAY: A stub is an actor with a script. Botocore's Stubber holds a queue of the exact AWS calls you expect, with their exact parameters and canned replies, and it fails the test on anything else. That matters for kb-sync, because moto has no data sources and no ingestion jobs, exactly the calls kb-sync makes.

SHOW: Station 3, "monkeypatch, the swap": inside `web`'s BLUE box, the nested light-BLUE LIBRARY box "voice agent
(careonex_voice)"; the plug `retrieval._post_json` is pulled from its socket and `fake_post` pushed in; at test end
the original snaps back. Code line `src/web/tests/test_mock_mode.py:47-48`. Label: "the test lives in `src/web/tests/`;
the helper lives in the voice library that runs inside web".
SAY: A swap replaces one function for one test. Pytest's monkeypatch pulls out the voice agent's lookup helper, in the voice library that runs inside web, and plugs in a function that returns one passage. When the test ends, the original snaps back.

SHOW: Small table: moto → data, extract, chunk, validate · `Stubber` → kb-sync · monkeypatch → everywhere. The
`testing` keys from `ci.yml:62-65` with a note "placeholders: a call that escapes a fake is refused by AWS". Then the
ponder card.
SAY: And the AWS keys in CI are placeholders, the word testing, so a call that escapes a fake is refused by AWS instead of quietly using someone's real keys. Your turn. The kb-sync service creates a data source with chunking strategy none. Why would moto alone never catch a typo in that parameter?
PONDER(8 s, "kb-sync asks for chunkingStrategy: NONE.\nWhy would moto alone never\ncatch a typo there?")

SHOW: The coverage card's "data sources ✗" pulses; then the Stubber card with `"FIXED_SIZE"` flashing RED against the
expected `"NONE"` ("exercise 3"). Fade out.
SAY: Two reasons. Moto has no data sources at all, and even a fake that had them would happily store whatever we sent. A Stubber holds the expected parameters, and fails on any difference.

---

## S09 · Coverage, and what it cannot say — `s09_coverage.py` · `NineToOne`

SHOW: `--cov=… --cov-fail-under=50` highlighted in `ci.yml:81`. Nine bars with a RED dashed line at 50 %: data 66,
extract 78, chunk 81, validate 79, kb-sync 100, retrieve 86, voice 77, web 85, reranker 72 (TEAM NOTES,
`docs/milestone4/ci/README.md:28-38`).
SAY: Coverage is the share of our lines that ran while the unit tests ran. Each service must stay at fifty percent or more, or its unit check turns red.

SHOW: kb-sync's bar animates 42 → 100, with the note "41 % on `milestone3` (team) · 42 % re-measured with only the
old test files" (MEASURED) and two date chips 11-26.
SAY: The kb-sync service was the only one under the bar, at about forty-one percent on milestone three. Queuing every AWS call with Stubber took it to one hundred percent.

SHOW: `NineToOne`: nine WHITE runners in a row dissolve, each leaving one GREEN `coverage.xml` in the storage strip. A
tenth runner `coverage` appears with an empty, crossed-out checkout slot; it pulls the nine boxes down, reads
`lines-valid` and `line-rate` off each and prints one Markdown table. Code panel `ci.yml:116-134` with
`actions/download-artifact` circled and a RED "no `actions/checkout`" note.
SAY: Now the coverage job itself. It is the only job that never downloads our code. It just collects the nine reports the unit jobs left behind and prints one table, because jobs share nothing except what they upload.

SHOW: The retrieve heat map: its files as rectangles sized by statements (1,861 total), shaded by the share run;
caption "86 % = 1,594 of 1,861 lines ran. Not 'were checked'." Then a two-line demo panel: a test that calls `f(x)`
and asserts nothing still turns `f`'s lines green; an `if` that is always true: its line green, the other branch
never taken.
SAY: And the honest reading. Eighty-six percent for retrieve means eighty-six percent of its lines ran. Not that they were checked: a test can run a line and assert nothing. And it is line coverage, not branch coverage, so an if that was always true still counts its line as covered.

SHOW: Quick check card q4: "Coverage job red, every unit job green. Possible?" → a missing `coverage.xml` slot
flashes; caption "the 50 % gate lives in each unit job".
SAY: Quick check. The coverage job is red, but every unit job is green. Is that possible? Only if a report went missing: the coverage job reads files, it does not run tests. The fifty percent gate lives in each unit job.

SHOW: End of part 1 frame: the job graph with `lint`, nine `unit` cards and `coverage` lit (passed chips),
`integration`, `build`, `system` still grey; caption "653 unit tests, each checking one piece. None of them has ever
seen two pieces talk." Hold 2 s, fade out.
SAY: That is part one. Six hundred fifty-three unit tests, each checking one piece. None of them has ever seen two pieces talk.

---

## S10 · Integration: real pieces, fake cloud — `s10_integration.py` · `IntegrationRig`

SHOW: Part 2 title "From real HTTP to a real browser". The job graph from part 1's last frame; the three grey boxes
`integration`, `build`, `system` light one by one. Journey tracker: "integration" lit.
SAY: Part two. Three grey boxes are left: integration, build, and system.

SHOW: Two BLUE boxes "voice" and "retrieve", each with a passed unit chip; between them a PINK arrow with a "?"
— "both green, still disagree?". Then both slide into one WHITE runner: "one room".
SAY: Unit tests fake the neighbours, so two services can each pass their own tests and still disagree about what travels between them. Integration tests put the real pieces in one room.

SHOW: `IntegrationRig`: inside one WHITE runner, a pytest process box (BLUE outline). A background thread lane runs the
real retrieve app on uvicorn, behind a PINK door "free port, 127.0.0.1". The light-BLUE `retrieval` module points at
the door. Code panel `tests/integration/conftest.py:28-44` trimmed: `_free_port()`, `uvicorn.Server(...)`,
`threading.Thread(..., daemon=True)`, `while not server.started`.
SAY: The test session starts our real retrieve app, the same FastAPI code that ran in the cloud in Milestone three, on a spare port, in a background thread. Then it points the voice agent's lookup code at it.

SHOW: Four GREY one-line glosses appear beside the code, one per sentence: uvicorn = "the program that makes a FastAPI
app answer on a port"; free port = "a numbered door on this machine nobody else is using"; background thread = "a
second worker inside the same program"; `daemon=True` = "it stops when the test program stops".
SAY: Four words deserve a gloss. Uvicorn is the program that makes a FastAPI app answer on a port. A free port is a numbered door that nobody else is using. A background thread is a second worker inside the same program, and daemon means it stops when the tests stop.

SHOW: `conftest.py:10-13` as a sieve that blocks `AWS_PROFILE`, the key variables and the reranker. Then a dashed
ORANGE `FakeBedrock` (FAKE) plugs into the app's `_runtime` socket, with a clipboard "calls = []". Code panel
`tests/integration/fakes.py:13-25` (the ARN drawn `arn:aws:bedrock:us-east-1:<EXAMPLE_ACCOUNT_ID>:knowledge-base/<FAKE_KB>`).
SAY: Nothing from your shell leaks in: no AWS profile, no key, no reranker. Real HTTP, real JSON, real validation, real key check. Only Bedrock is a stand-in, called FakeBedrock, and it keeps a diary of every search it was asked for.

SHOW: First test `test_a_lookup_returns_retrieves_passages` (`test_voice_to_retrieve.py:25-30`): one YELLOW token
over the PINK arrow labelled "real socket"; the clipboard gets one line. Beside it, for contrast, the bridge tests'
`TestClient` call drawn as a plain WHITE arrow into the bridge, labelled "in-process: no network".
SAY: The first test sends one lookup over a real socket, and one line lands in the diary. One precision: the bridge tests call the bridge directly, as a function, with no network. The hop that crosses a real socket is voice to retrieve.

SHOW: The pyramid's middle layer fills: 10 = 4 voice→retrieve · 5 bridge→voice→retrieve · 1 pipeline extract→chunk→validate
on moto S3. MEASURED terminal: `10 passed, 1 warning in 2.70s`. Fade out.
SAY: Ten integration tests in all: four from voice to retrieve, five through the bridge, and one for the data pipeline on moto's S3. Together they run in under three seconds.

---

## S11 · Two names, one key; one question, two searches — `s11_two_and_two.py` · `TwoAndTwo`

SHOW: A two-line setup card: "retrieve keeps its key in `CAREONEX_API_KEY`; the voice agent sends it from
`CAREONEX_RETRIEVE_API_KEY`, in the `x-api-key` header". The rig's three layers light in order on the PINK arrow's two
ends: variable (both names, tag "may differ"), header `x-api-key` on the arrow (tag "must match"), value
`integration-key` (tag "must match").
SAY: Two facts for this scene. Retrieve keeps its key in one environment variable, and the voice agent sends it from a different one, in a header called x api key. The variable names differ on purpose; the header name and the value are the agreement.

SHOW: `test_the_api_key_is_sent_and_enforced` (`test_voice_to_retrieve.py:33-40`) line by line on the rig. Beat 1: the
server tag `CAREONEX_API_KEY = integration-key` lights; the client has no tag; the token reaches the door and bounces
with a RED 401 badge; the FakeBedrock clipboard stays empty; `assert bedrock.calls == []` highlighted; caption "refused
before any billable search".
SAY: This test runs both ends for real. First, the server has the key, but the client does not. The request bounces with a four oh one, and Bedrock's diary stays empty, so the refusal happened before we paid for a single search.

SHOW: Beat 2: the client tag `CAREONEX_RETRIEVE_API_KEY = integration-key` lights; the token passes; one passage
returns (WHITE 200 badge). Chip "E9 · P4" (chip only).
SAY: Then the client gets the same practice key, integration key, and the passage comes back.

SHOW: Two unit-test cards, one at each end of the arrow: server "I want `x-api-key`" (`test_auth.py`), client "I send
`x-api-key`" (`test_retrieve_client.py:25`). Each is its own copy.
SAY: Now the agreement itself. Each side's unit tests check that side against its own copy: the server's tests say, I want this header, and the client's tests say, I send that header.

SHOW: MEASURED split-screen, the drift experiment: only layer 2 breaks — the client's end of the arrow becomes
`x-retrieve-key`, the server's end still reads `x-api-key`. Left: `retrieval.py:33` and `test_retrieve_client.py:25`
both edited (diff highlights). Right: three terminals — `4 passed` (voice client), `5 passed` (retrieve auth), `2
failed, 8 passed` (integration: `…_is_sent_and_enforced` with 401; the typed-path twin with the bridge's 502).
SAY: We tried it. Rename the header in the client, update the client's own unit test to match, and both unit suites stay green. Only the integration tests go red: one sees retrieve's four oh one, and its typed path twin, which sends a typed question through the bridge, sees a five oh two. That is the bridge saying the service behind it failed, and the four oh one is hiding behind it.

SHOW: The bridge test (`test_bridge_to_retrieve.py:68-93`): the fake provider's call through the bridge; two lines land
on the clipboard, both the MLTSS question — `assert bedrock.calls == [fake.SCRIPTED_QUESTION] * 2` (`:91`), comment
`:88-90` ("the fake names program MLTSS … curated-pin search"). Side by side: the voice→retrieve test with no
program, `calls == [query]` (one). Chip "E4 · P2".
SAY: And the diary counts searches. Naming a program like MLTSS adds a second, curated search, so one spoken MLTSS question costs two Bedrock searches, while a question that names no program costs one. A hidden cost became a number that a test checks.

SHOW: Ponder card over the dimmed rig.
SAY: Your turn. Both unit suites pass, yet retrieve answers every voice lookup with a four oh one. Which test catches it, and why can't the unit tests?
PONDER(8 s, "Both unit suites pass,\nyet retrieve answers every lookup with 401.\nWhich test catches it, and why\ncan't the unit tests?")

SHOW: The two integration test names RED-outlined; the two unit cards side by side with a WHITE "≠" between their
copies. Fade out.
SAY: The integration test called the API key is sent and enforced, and its typed path twin. Each unit suite checks its own copy of the agreement; only a test that runs both ends together compares the copies.

---

## S12 · Eight images, no shelf — `s12_bake.py` · `EightDishes`

SHOW: Journey tracker: "build" lit. A WHITE runner as a kitchen. `ci.yml:175-192` in a code panel with only
`targets="data extract chunk validate kb-sync retrieve voice-smoke web"` highlighted.
SAY: The build job answers one question: does every image in our compose file build from a clean clone?

SHOW: `EightDishes`: `docker buildx bake -f docker-compose.yml` reads the compose file as a menu (9 services, 8 with
`build:`; `ingest` shares `data`'s plate). Eight pots cook in parallel, each drawing from its own GREEN drawer in
"GitHub's cache" and putting leftovers back. Chip "each image gets its own drawer". MEASURED terminal: `config
--services` → 9; `grep -c build:` → 8.
SAY: It hands the compose file to Docker's buildx bake, which cooks all eight images in parallel. Each image gets its own drawer in GitHub's cache, so the eight do not overwrite each other. Eight images from nine services, because ingest reuses the data image.

SHOW: A ninth recipe card on the counter, uncooked: `deploy/retrieve/Dockerfile` ("the image M3 deployed: retrieve
with the cross-encoder and a model folder baked in"), GREY tag "not built in CI · built by hand
(`deploy/retrieve/README.md:95-96`)".
SAY: One recipe stays uncooked: the image Milestone three actually deployed, retrieve with a trained model baked in. That one was built by hand.

SHOW: The eight finished GREEN crates are carried toward a door "ECR — the shelf" (ORANGE, greyed behind glass); the
door has no key ("no login step"); the crates dissolve with the runner ("no push step"). MEASURED grep panel: `grep -n
"login\|push" ci.yml` → only the `push:` trigger and a comment; `secrets.` → 0 matches.
SAY: And then, nothing. There is no login to a registry, no push, and no secret anywhere in the file. The images vanish with the runner. That is the line between CI and CD, and we will come back to it.

SHOW: Small inset: the `system` job's own kitchen cooking `retrieve` and `web` again with `docker compose up --build`
(`ci.yml:208-209`); PURPLE INFERRED "without the build job's cache — G1-d settles".
SAY: The system job then starts its own copy of the app with plain docker compose, exactly as you would with just demo. As far as we can tell, it rebuilds those two images without the build job's cache.

SHOW: Quick check card q5: "After a green run, where is the `retrieve` image CI built?" → an empty shelf. Fade out.
SAY: Quick check. After a green run, where is the retrieve image that CI built? Nowhere. It was thrown away with the runner.

---

## S13 · Mock mode, the dress rehearsal again — `s13_reality.py` · `RealityBands`

SHOW: Two cards: "a stand-in in a test: one function, one test" vs "mock mode: the whole app". A thumbnail callback to
E6's overlay sheets: `docker-compose.mock.yml` over `docker-compose.yml`, `~/.aws` mount struck out (`volumes: !reset
[]`), `CAREONEX_MOCK: "1"`, `CAREONEX_VOICE_PROVIDER: fake`. Tag `stand-in`. GREY course tag "AC215 L21, 16:17".
SAY: Mock means two different things, and both live in this episode. In a unit test, a stand-in swaps one function for one test. Mock mode is a switch for the whole app: the dress rehearsal from episode six, with a real stage, real lights, real actors, and two stand-ins for the stars who cost money.

SHOW: `RealityBands` axis (the journey tracker turns into it): Person → mic → Chromium page → WebSocket `/ws/voice` → web
bridge → `VoiceSession` → provider (Nova | fake) → tool `lookup_program_info` → `POST /retrieve` → retrieve (key check,
validation) → search (Bedrock KB | mock corpus | FakeBedrock) → answer. Two dashed vertical boundaries appear.
SAY: Now follow one question along the whole chain, and watch where reality ends at each level. It has two edges, one on the speech side and one on the search side, and they move apart as we climb.

SHOW: Band "unit" (side chip `src/web/tests/test_mock_mode.py`): bridge + `VoiceSession` + fake provider solid,
`_post_json` swapped; the boundaries nearly touch around the bridge. Band "integration" (chip
`tests/integration/test_bridge_to_retrieve.py`): bridge in-process, fake provider, real HTTP, real retrieve,
FakeBedrock; boundaries enclose lookup → HTTP → retrieve.
SAY: In a unit test the edges almost touch: even the network is swapped. In an integration test, reality runs from the voice agent's lookup to retrieve, over real HTTP, and both ends of the line, Nova and Bedrock, are stand-ins.

SHOW: Band "system" (chip `tests/system/test_user_flows.py`): Chromium, page, mic worklet, real WebSocket, both
containers, fake provider, real HTTP across the Docker network, retrieve with the mock corpus; boundaries enclose
Chromium → … → retrieve. Band "live (manual)" (chip `src/retrieve/tests/api/test_live_api.py`, "5, skipped unless
`CAREONEX_API_URL` is set"): a dotted line from a terminal straight to retrieve and real Bedrock, skipping every
voice box.
SAY: In the system test, reality reaches from a real browser through both containers, and still stops at the same two stand-ins. The live test, run by hand, is the only one that touches real Bedrock, and it skips every voice box.

SHOW: Two boxes outside every band glow with a halo: "a person's words → Nova" and "real Bedrock ranking".
SAY: Two things sit outside every band, always: Nova hearing a person's words, and Bedrock ranking the real index.

SHOW: Two tripwires as RED-outlined code chips: `config.py:21-23` `raise RuntimeError("CAREONEX_MOCK=1: mock mode must
not create an AWS session")` and `server.py:210-211` "`CAREONEX_MOCK=1` needs `CAREONEX_VOICE_PROVIDER=fake`".
SAY: And mock mode has tripwires, not just conventions. Retrieve refuses to even create an AWS session in mock mode, and the bridge refuses to pair mock mode with a real voice provider.

SHOW: Quick check card q6: "Which level is the only one where our real page JavaScript runs?" → the system band
pulses. Fade out.
SAY: Quick check. Which level is the only one where our real page JavaScript runs? The system tests.

---

## S14 · A robot hand on the mouse, part one — `s14_playwright.py` · `RobotHand`

SHOW: Journey tracker: "system" lit. The system job's steps as cards (`ci.yml:198-219`): `COMPOSE_FILE:
docker-compose.yml:docker-compose.mock.yml`; `docker compose up --build --wait --wait-timeout 180`; the two health
checks as oven lights that `--wait` watches until both glow "healthy".
SAY: The system job is just demo plus a robot. It starts both containers with the mock sheet on top, and waits until each one reports healthy.

SHOW: The guard step RED-outlined: `curl -fsS …/api/status | python3 -c '… assert s.get("mock") is True …'`, caption
"refuse to test anything but mock mode"; a GREY note "it reads web's flag; retrieve is held to mock by the same
override file and its own tripwire".
SAY: Before a single test, a guard asks the page: are you in mock mode? If not, the job fails on purpose. A system test that quietly ran the real stack would be a different, broken test.

SHOW: `RobotHand`: a schematic Chromium window with the page; the `question.wav` cassette plugs into the mic. A WHITE
robot hand walks `test_a_voice_call_end_to_end` (`test_user_flows.py:27-53`): `start-call` → pill "Connected" →
`tool-call` with `data-tool=lookup_program_info`, `data-status=finished` → two `transcript-message`s → `sources-tab`
→ 5 `source-item`s → `end-call` → "Conversation ended". Each element it touches shows its label.
SAY: Then Playwright, a library that drives a real browser from code, opens Chromium and plugs our recording into its microphone. It moves through the page the way you would: start the call, see connected, watch the lookup finish, read the transcript, open the sources, and end the call.

SHOW: GREY glosses on first use: `data-testid` = "a name tag on a page element, agreed for tests"; WebSocket
`/ws/voice` = "the phone line the page holds open to the bridge for the whole call". A CSS class label `.btn-primary`
struck through.
SAY: It finds every element by its data test I D, a name tag agreed with the frontend for tests, and never by a style class, so a redesign cannot break the tests. The voice line is a WebSocket: the phone line the page holds open to the bridge for the whole call.

SHOW: A note "the tests import nothing from `src/`; they only know the URL" (`tests/system/conftest.py:1-4`). The five
real CI screenshots in small frames (`docs/milestone4/ci/system-screenshots/`, TEAM NOTES), and the pytest flags
`--screenshot=only-on-failure --tracing=retain-on-failure`. Fade out.
SAY: The tests import nothing from our Python. They only know the address. And when one fails, CI keeps a screenshot and a trace.

---

## S15 · A robot hand on the mouse, part two — `s15_edges.py` · `PageEdges`

SHOW: The page with three empty "states" slots: "slow search", "broken search", "voice never answers". The robot hand
moves to the window's network edge.
SAY: Some states the mock stack cannot produce on demand: a slow search, a broken search, a voice service that never answers. So the robot fakes them at the page's edge.

SHOW: Three tricks, one after another, each with a short code panel: hold (`test_user_flows.py:77-87`,
`page.route("**/api/ask", lambda route: held.append(route))`: the hand holds an envelope, the spinner keeps spinning,
then `held[0].continue_()`); forge (`:90-102`, `route.fulfill(status=502, …)`: a RED 502 envelope, the error box
appears); gag (`route_web_socket(…, lambda ws: None)`: a silent PINK double line).
SAY: It can hold a request, and the spinner keeps spinning. It can forge a five oh two reply, and the error message appears. Or it can accept the WebSocket, and then say nothing at all.

SHOW: The clock trick (`:152-163`): a wall clock over the page; `page.clock.install()` puts a hand on it;
`fast_forward("00:21")` spins it 21 seconds in one frame while a real stopwatch beside it barely moves; the pill turns
"Unavailable", "Could not connect to the voice provider".
SAY: And instead of waiting twenty seconds for the page to give up, it installs a fake clock and jumps it forward twenty-one seconds. Time itself becomes a test double, and the pill turns unavailable.

SHOW: The bouncer at the bridge, labelled "typed path (`/api/ask`), HTTP POST → 403": `page.request.post(…/api/ask, …,
headers={"origin": "https://evil.example"})` → RED 403 `forbidden_origin` (`:105-110`; `server.py:34, 104-105`).
One GREY line: "the spoken path's WebSocket handshake from a foreign site is not tested here".
SAY: One test checks the other direction. A typed question posted from another website is refused with a four oh three, because the bridge serves only its own page.

SHOW: The second guard: `tests/system/conftest.py:26-42` (`if os.environ.get("CI"): pytest.fail(...)` else
`pytest.skip(...)`). Two MEASURED terminals side by side, no app on :8765: without `CI` → `11 skipped … exit=0`
(GREY dashes); with `CI=true` → `11 errors … exit=1` (RED). GREY course tag "AC215 L9, 13:18".
SAY: Last, the guards that keep green honest. Locally, with no app running, these eleven tests skip, and tell you to start just demo. In CI, the same situation fails.

SHOW: Third mini-terminal (MEASURED): `uv run --directory src/voice pytest -m integration` → `168 deselected` →
`exit=5`, RED. GREY course tag "AC215 L21, 14:49".
SAY: And pytest itself helps. Ask it for integration tests where there are none, and it exits with code five, which CI reads as red. Your turn: locally, the system tests skip without a mock app, but in CI they fail. Why?
PONDER(8 s, "Locally the system tests skip;\nin CI they fail. Why?")

SHOW: A GREY skipped chip morphs into a green-looking chip with the caption "a skip is green"; then the RED fail chip.
Fade out.
SAY: A skip counts as green. In CI, an empty run would look like success while proving nothing. On your laptop, a skip with a reason is simply helpful.

---

## S16 · Reading a red run — `s16_red_run.py` · `RedRun`

SHOW: `illustration` tag (built from the MEASURED drift experiment; no red run is recorded in the repo): a PR with 13
passed chips and one RED `integration`. The hand follows the trail: RED chip → a job log scrolled to `FAILED
…::test_the_api_key_is_sent_and_enforced` with a 401 in the traceback → the GREY laptop: `just test-integration -k
api_key` → the same two tests RED.
SAY: One day your pull request will go red, so here is how to read it. This red run is drawn from our own experiment, the renamed header, replayed as a pull request. Click the red check, and the log names the failing test. The same just recipe reproduces it on your laptop.

SHOW: Second trail: RED `system` → the run page's artifact `system-failure` (screenshot, `trace.zip`,
`compose-logs.txt`; uploaded only `if: failure()`, kept 7 days; `ci.yml:219, 230-241`) → `playwright show-trace
<folder>/trace.zip` → a trace timeline with steps.
SAY: For a browser test, download the failure artifact. It holds a screenshot, the containers' logs, and a trace you can replay step by step.

SHOW: The four-row card "CI check → run it on your laptop": `lint` → `just lint`; `unit (<svc>)` → `just cov <service>
<package>` (e.g. `just cov retrieve careonex_retrieve`); `integration` → `just test-integration`; `system` → `just demo`,
then `just test-system`. Fade out.
SAY: Every check has a laptop twin: just lint, just cov, just test integration, and just demo followed by just test system.

---

## S17 · What green cannot prove — `s17_limits.py` · `GreenLimits`

SHOW: The 14 passed chips in a row. Above, a ledger "Green proves": the page · the bridge · the WebSocket · the tool
call · the API contract · the key check · all 8 images in `docker-compose.yml` build. Tag TEAM NOTES
(`docs/testing.md:219-227`). GREY course tag "AC215 L9, 22:30".
SAY: So what do fourteen green checks prove? That our code paths fit together: the page, the bridge, the WebSocket, the tool call, the API's contract and its key, and every image in our compose file builds.

SHOW: Column "Green cannot prove", row by row: Nova hears and speaks, and really calls the tool · Bedrock ranks well on
the real index · real IAM and the real key · the deploy image (`deploy/retrieve/Dockerfile`, model baked in) is not
built in CI · other browsers and real microphones.
SAY: What they cannot prove is everything behind the two stand-ins. That Nova understands a real voice and really calls the tool. That Bedrock ranks the right passage first on the real index. That the real key and the real permissions work. And CI never builds the image we actually deployed, with the model inside.

SHOW: Each "cannot" row gets an arrow to what covers it: the 50-case validation run; `just reval`; the live test
(`test_live_api.py`, 5 tests); the four `*-real.png` screenshots of a real Nova call (11-26); `just smoke --expect-tool
lookup_program_info` ("real Nova must call the tool; by hand, with AWS, never in CI"); the hand-built deploy image; a
manual check in Chrome and Edge.
SAY: Those were checked by people: the fifty-case validation run, the retrieval evaluation, the live test, a smoke run with real Nova that must call the tool, and screenshots from a real call.

SHOW: The "why no AWS keys in CI" triptych (TEAM NOTES `4-ci-github-actions.md:619-625`): (1) a key on a runner →
readable by every branch's PR code and every action; (2) a person with an 8-hour SSO badge vs a robot with an empty hat peg,
RED tag "IAM user or OIDC role = IAM change — not ours (`AGENTS.md:44`, rule 4)"; (3) a GOLD meter on every push and
a RED chip "red when Bedrock is slow". GREY course tag "AC215 L23, 21:53".
SAY: And CI has no AWS keys on purpose. A secret in CI is readable by the code in every branch's pull request, and by every action it uses. Our logins are personal eight-hour sessions, and a robot identity would need an IAM change we are not allowed to make. And a test that costs money, and fails whenever AWS is slow, is a bad gate.

SHOW: The hook's two bubbles return: the WHITE Medicaid bubble gets an arrow to "validation run / real screenshots",
none to any check. Then the ponder card.
SAY: So whether a real voice question is heard is answered by people's runs, never by a green check. Your turn. Tonight someone empties the real Bedrock knowledge base. Which of the fourteen checks turn red?
PONDER(8 s, "Tonight someone empties the real\nBedrock knowledge base. Which of\nthe 14 checks turn red?")

SHOW: All 14 chips stay green; an arrow from the empty knowledge base to "live test / `just reval` (by hand)". Fade out.
SAY: None of them. CI never touches the real knowledge base: every search in CI is mock retrieve or FakeBedrock. The live test, or just reval, would catch it, run by hand.

---

## S18 · Where CD would go — `s18_cd.py` · `MissingHalf`

SHOW: `MissingHalf` conveyor. CI half lit: push → runner → 14 checks → "merge". CD half dashed, unlit, each station with
its runbook line as a code chip: `docker build -f deploy/retrieve/Dockerfile … "$MODEL"` (`deploy/retrieve/README.md:95-96`);
`aws ecr get-login-password | docker login …` (`:169`); `docker push "$REGISTRY/ac215-retrieve:$TAG"` (`:172`); `aws ecs
update-express-gateway-service --cli-input-json …` (`:282`); `aws ecs wait services-stable …` (`:283`). The registry
always drawn `<TEAM_ACCOUNT_ID>.dkr.ecr…`. GREY course tag "AC215 L23, 18:17".
SAY: CI is the robot that checks; CD is the robot that ships. After a green merge, it would build the deploy image with the model inside, log in to the registry, push the image, and tell ECS to roll it out. Those are exactly the lines someone typed by hand in Milestone three.

SHOW: The first CD station gets an empty hat peg: "OIDC role for GitHub — an IAM change (`AGENTS.md` rule 4)" with a
PURPLE INFERRED tag. A stamp "M5" lands on the dashed half; a sticky note from `docs/milestone4/design.md:767-772`:
"Deploy on merge, from CI … enforce `ruff format`".
SAY: The robot cannot do them yet, because it has no AWS identity. Giving it one, an OIDC role that GitHub can wear for a few minutes, is an IAM change the team is not allowed to make. That is why it is on the Milestone five list.

SHOW: Below, a door "merge into `milestone4`" with a lock "required checks?" and a PURPLE tag "unknown — `gh api
…/branches/milestone4/protection` settles it". Notes (TEAM NOTES `4-ci-github-actions.md:776-788`): "only Nadir can set
them" · "`build` must be on the list: a skipped required check counts as passing" · fallback rule "never merge a red PR".
GREY course tag "AC215 L21, 25:40".
SAY: One more thing is not known: whether GitHub actually blocks a red merge. The team asked Nadir to set required checks, and build must be on that list, because a skipped required check counts as passing. Nothing in the repository records that it happened, and one read-only call settles it.

SHOW: Quick check card q7: "Your list said 'CI/CD'. Which half do we have?" → the CI half glows. Fade out.
SAY: Quick check. Your list said CI and CD. Which half do we have? CI. The build job builds and never pushes, and nothing deploys on merge.

---

## S19 · Recap — `s19_recap.py` · `Recap`

SHOW: The job graph shrinks to a thumbnail (14 passed chips); beside it the pyramid with its strips (653 · 10 · 11 ·
live 5 skipped) and the reality-bands line.
SAY: Let's recap. One push rents fourteen clean computers, one for every check.

SHOW: The six job names light in order next to one-line captions: lint reads · unit: one piece, fakes around it ·
integration: pieces over real HTTP · build: 8 images · system: a real browser, two stand-ins.
SAY: Lint reads. Unit tests check one piece with fakes around it. Integration checks pieces talking over real HTTP. Build proves eight images, and the system test drives a real browser through the whole app, with two stand-ins.

SHOW: The hook returns: the WAV bubble, the byte counter, the MLTSS line, each labelled with the level that saw it.
Caption: "green = our pieces fit".
SAY: Fourteen checks, about three minutes, and no AWS, by design. Green means our pieces fit. It does not mean Nova heard a mother's question; people checked that. And the robot that would ship it is Milestone five.

SHOW: Three cards in turn, each held long enough to pause on (not narrated): (1) "docs to fix": "8 slow training tests"
→ "7 pipeline tests skip without the SageMaker SDK; the slow-training module (2 tests) skips without the train extra";
"654 unit tests" → "653 (654 rows in CI's results file)"; the CI evidence page's "7 system tests" → 11 since 11-27;
"no sleeps" → "except one 0.5 s wait that checks nothing happens". (2) "your files": `ci.yml` (S03–S05, S12, S14),
the coverage setup (S09), `test_provision_steps.py` (S08, S09), `test_user_flows.py` (S14, S15), each with its
one-sentence TF answer from the brief and a GREY column "plan: Caroline / Helen · committed: Conny". (3) "Test
yourself": the eight questions from the brief. Chips: see E12 · E6 · E8. Fade out.
SAY: On screen now are the small doc fixes, and your own files, each with a one-sentence answer for a teaching fellow. Pause here, and try the test yourself questions. Episode twelve shows how a teaching fellow will see all of this.
