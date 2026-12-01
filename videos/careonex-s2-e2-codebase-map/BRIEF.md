# Brief · CareOneX S2 E2: 21,154 lines — what every folder is for, and how it grew

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season
plan: "Fixed visual language", "Production", errata C1–C10, "Never on screen"), `docs/AC215_SERIES.md` (the
long-form skeleton), `docs/STYLE_GUIDE.md`, `AGENTS.md` (the six content gates), and the E0 brief
(`videos/careonex-s2-e0-map/BRIEF.md`), whose treemap (V-O) and calendar ribbon (V-P) this episode deepens. Facts:
the season digests `history` (all), `app-retrieve-pipeline` (§2, §7, §8), `app-voice` (§1), `app-web` (§1–2),
`containers-local` (§9) and `video-conventions` (§c), **each re-checked for this brief against the CareOneX repo,
branch `milestone4` @ `b75a300`** (2026-11-28, "Merge pull request #26"), with all 262 commits of every fetched
branch. Paths without a prefix are in that repo; `explainer_videos/…` paths are in the video repo.

Slug (when it moves into the video repo): `videos/careonex-s2-e2-codebase-map/`. Two parts. Narration ≈ 3,870 words (revised 2026-11-30 after review).

**Where the season plan, the digests and the code disagree, the code (and anything MEASURED today) wins.** Checked on
2026-11-30 for this brief:

| Topic | Season plan / digests | What the code and git say (use this) |
| --- | --- | --- |
| The inventory | "MEASURED in the digest" | **Re-MEASURED today, identical.** Rule: `git ls-files` at `b75a300`, extensions `.py .js .mjs .html .css`; test = path contains a `test/` or `tests/` folder, or a `test_*.py` or `conftest.py` file. Code 21,154, tests 12,331. evaluation 5,912 · voice 3,403 · reranker 3,168 · retrieve 3,155 · chunk 1,414 · docs 982 (one saved HTML page) · web 835 · data 776 · extract 681 · validate 472 · kb-sync 330 · root 26 (`eslint.config.mjs`). The ten named folders sum to 20,146; docs + root make up the other 1,008. |
| "One line in four runs while someone is on a call" (hook) | "voice + web + retrieve production ≈ 5,700, ~27 %, INFERRED" | Two honest numbers. **The answer-a-caller job's production files** = web 835 + voice 3,403 + retrieve production 1,733 = **5,971 ≈ 28 %** (MEASURED sum; the split into jobs is INFERRED from imports and docstrings). **Lines that actually execute in one real `just up` call** are fewer: inside `voice`, the laptop client (`cli.py` 92), the smoke test (`smoke.py` 203), the OpenAI and ElevenLabs providers (208 + 182), the fake provider (83), `text_eval.py` (100), the `full_context` corpus loader (121) and the laptop microphone/speaker part of `audio.py` (`rms_int16`, `EchoGate`, `DuplexAudio`: lines 33-43 and 65-238 = 185; the docstring says "Microphone + speaker I/O on a laptop", and `web` imports only `resample_pcm16` from it, `src/web/server.py:306`) sleep: 989 + 185 = **1,174**, so voice keeps 2,229 / 3,403 ≈ **65 %**. Inside `retrieve`, the cross-encoder (219, rerank is `none` in `just up`), ≈ 200 lines of experiment branches in `retriever.py` and `mock.py` (54, mock mode is off in `just up`) sleep: ≈ 473, so retrieve keeps ≈ 1,260. **Arithmetic on screen: 835 + 2,229 + 1,260 ≈ 4,324 ≈ 4,300 ≈ 20 %** (file sizes MEASURED `wc -l`; what sleeps INFERRED from imports, defaults and docstrings; the ≈ 200 is an estimate). The hook says "about one line in four is even *on* the call path, and fewer than that actually run"; exercise 6 measures a faked call (an upper bound, see its warning). |
| The three jobs | "build / answer / measure and improve" | Kept, with the totals the plan does not give (MEASURED sums of the inventory; job assignment INFERRED): **build the library** 3,118 (data, extract, chunk without its 555-line experiment, validate, kb-sync) ≈ 15 % · **answer a caller** 5,971 ≈ 28 % · **measure and improve** 11,057 ≈ 52 % (evaluation 5,912, reranker 3,168, retrieve experiments 863 and evaluation 559, chunk experiment 555) · **other** 1,008 ≈ 5 % (docs page, root config). Half the code measures and improves. |
| "September before git" | season plan ch.7; `history` §1.0 ("a first Nova 2 Sonic voice client existed before git … ask Nadir") | **Before *this* history, not before git.** Season 1 read the old repo `<owner>/careonex-agents` on 10-10 (owner handle kept out of this public file) and recorded `main` with commits from Sep 17–29 ("Junyi's Nova Sonic foundation, Nadir's team AWS setup") and `feat/prompt-tuning` (Junyi, Sep 28–Oct 2) (TEAM NOTES (video) `explainer_videos/videos/careonex-e1-big-picture/script.md:54-58`; `SERIES.md:3-4`). The repo was renamed, not replaced (`57575f1` message: "repo renamed to AC215_CareOneX"), and commits season 1 cited from other branches are still here (`d96a4ad`, `eff4a96`: MEASURED `git cat-file -e`), but the old `main` tip `e26d20e` and `feat/prompt-tuning`'s `92a2bf0` are **not** (MEASURED). So the September work existed in git and did not survive into today's history; INFERRED: the services line was re-rooted at `c7aa75f` when it became `main`. Settle: capture G3 (GitHub may still serve `e26d20e` by hash) or Conny's own old clone. **This also corrects the `history` digest's "Nadir built the first voice client"**: Nadir *committed* `c7aa75f`; season 1's notes credit the September Nova Sonic foundation to Junyi. The brief keeps both facts and tags the link between them INFERRED. |
| First commit | "10-04 the first commit (+7.9k lines, an import)" | Confirmed (MEASURED `git show --stat c7aa75f`): 87 files, 7,903 insertions; `services/{data,extract,chunk,retrieve,kb-sync,voice}` plus a root `nova_sonic/` package (`session.py` 247, `events.py` 142, `audio.py` 99, `config.py` 24 lines) whose README opens with a link to AWS's public Nova 2 Sonic `console-python` sample (READ IN CODE `git show c7aa75f:README.md`, line 3). New: **three commits share the exact same second** (`c7aa75f`, `c41efbe`, `56d9958`, all 2026-10-04 04:59:39 −0400; MEASURED), so they were re-created in one batch, not typed live (INFERRED). Only 3,222 of the 7,903 lines are code by our rule; the rest is lock files, Markdown and config (MEASURED at `c7aa75f`). |
| The two roots and the merge | "`c7aa75f` + `bd8d8ce` → `41d9ea5`" | Confirmed and sharpened (MEASURED). `41d9ea5` (Nadir, 2026-10-19 20:13 ET) has parents `4c21749` (the `bd8d8ce` line, "main") and `dc049ad` (the `c7aa75f` line: Conny's branch `feat/voice-providers-rag-toggle`). It is the first commit that has both roots as ancestors. `bd8d8ce` (10-19 00:11 ET) is itself a whole-repo snapshot: 232 files, 48,629 insertions, no parent, `snapshots.dvc` included. Its message is about curated wording, not about why it has no parent: the reason is INFERRED (a clean restart of `main` before DVC); settle by asking Nadir. |
| The 10-19 burst | "`git log --since 2026-10-19 --until 2026-10-20 --oneline \| wc -l`" | **That command gives different answers on different machines.** A date without a time means "that date at the current clock time", and the window is in the machine's time zone. Run here at 21:33 UTC it printed **19**; with explicit midnights in UTC, **39**; with explicit midnights in New York time (the team's), **57** (MEASURED; `--all` and `origin/milestone4` agree). Use `TZ=America/New_York git log --all --oneline --since '2026-10-19 00:00' --until '2026-10-20 00:00' \| wc -l` → 57 (54 without merges; most of them Nadir's). The discrepancy is explained in exercise 5, not on screen (it was ponder P11 in the first draft). |
| Nova 2.5 "becomes the default on 10-20" | season plan outcome 5 | Both dates are right in different clocks. Validation run 14 ran 2026-10-20 01:56 **UTC** (= 10-19, 21:56 ET) (`docs/validation/2026-10-19-pipeline-validation.md:838`); the commit that switched the default, `a86e1ec`, is 10-19 22:13 ET; the code comment says "since 2026-10-20" (`src/voice/careonex_voice/providers/nova_sonic/config.py:6`). On screen: "the night of 10-19 (10-20 UTC)". |
| Validation scoreboard | "9/11 → … → 45/50" | Full sequence (TEAM NOTES `docs/validation/2026-10-19-pipeline-validation.md:279-281, 511, 545, 565, 604, 631, 682, 724, 784, 851-852`): run 1 9/11 · run 2 10/11 · run 3 11/11 · runs 4–9 14/14 (bank of 14) · run 10 36/50 (bank grows to 50) · run 11 39/50 · **run 12 38/50 (a step back)** · run 13 41/50 · run 14 45/50 with Nova 2.5 vs 42/50 for Nova 2 rescored. Nova 2.5 first scored 42/50 because it *spelled numbers out* ("two thousand nine hundred eighty two dollars") while the checks expected digits (`:843-847`): our running example, on the scoreboard. |
| Helen's unmerged commits | `history`: "30 unmerged" | **29** (MEASURED `git rev-list --count ^origin/milestone4 origin/refusal_agent origin/submissive_agent`): 28 on `refusal_agent`, 2 on `submissive_agent`, one shared. All 29 are Helen's. One more unmerged commit exists: `a013a4e` ("Claude", `m3/deployment`), a twin of the merged `5790b44` (same subject). |
| "Claude" authorship | "29 'Claude' commits, INFERRED Conny's sessions; settle with G2" | **34 commits are authored "Claude" (33 on `milestone4`), 30 of them non-merge (29 on `milestone4`)** (MEASURED `git log --all --author=Claude --format=%h \| wc -l` → 34; add `--no-merges` → 30; `origin/milestone4` instead of `--all` → 33 / 29). The other 4 are merge commits (`d67fde3`, `18821cc`, `a6dd566`, `40243b7`). Every one carries a `Claude-Session:` trailer (a private link that opens only for the account that ran it). **And the agent appears far more widely as a co-author:** team-wide, **136 of the 225 non-merge commits** either are authored "Claude" or carry a `Co-Authored-By: Claude` trailer (MEASURED `git log --all --no-merges -i --grep='Co-Authored-By: Claude' --format=%h \| wc -l` → 136, which includes the 30). Per-person ratios were measured but are **not** in this public brief and never go on screen (privacy; open question 8); they live in `references-private/`. So "who used an agent" is not the question; "who ran it and can explain it" is. How much of this goes on screen is open question 3. |
| Plan vs git for M4 | "the plan names Caroline for CI" | Confirmed for the one example E2 shows (MEASURED `git log --no-merges --format=%an -- .github/workflows/ci.yml`): `ci.yml` is one commit (`efe1057`) whose author differs from the plan's workstream owner (`docs/milestone4/team-tasks/README.md:71-75`). The merge author is a third kind of name, after owner and code author: on `milestone4`, Conny authored 26 of the 37 merge commits and "Claude" 4 (MEASURED `git log origin/milestone4 --merges --format=%an \| sort \| uniq -c`). The per-file, per-person author tallies for the other M4 deliverables were measured but are kept out of this public brief (`references-private/`). **On screen, only the concept with the one `ci.yml` example appears in E2; the per-workstream matrix belongs to a private team note or E12 under the same consent rule (open question 8).** |
| `main` behind `milestone4` | `history` §5.3 item 9 | `main` = `71f2ec0` (11-23); it is an ancestor of `milestone4`, 71 commits behind (MEASURED `git merge-base --is-ancestor` and `git rev-list --count origin/main..origin/milestone4`): a fast-forward, not a fork. |
| What each milestone added (new, for ch.10–11) | not in the plan | MEASURED by the same counting rule at each tip, without checking anything out (`git ls-tree` + `git cat-file`): **M2 tip** `f2b9f1e` (10-20) code 12,155 / tests 5,801 · **M3 tip** `3fbe08a` (11-12) 20,623 / 10,742 · **M4 tip** `b75a300` (11-28) 21,154 / 12,331. M3 added 8,468 code lines, almost all offline (evaluation +4,593, reranker +3,159, retrieve +687, voice +29). **M4 added only 531 code lines but 1,589 test lines: three lines of tests per line of code.** The pipeline folders did not change after M2 (data 776 and kb-sync 330 at all three tips). Per-folder table in "Visual set pieces", V-O3. |
| How many containers | README "eight containers" (season errata C7) | 9 `src/` folders → 8 images (no image for `reranker`; `data` and `ingest` share `careonex/data:local`) → 9 Compose services → 2 started by plain `docker compose up` (READ IN CODE `docker-compose.yml:31,39,50,61,73,84,96,117,140`; MEASURED `docker compose config --services` in the E0 brief). These are the images **built by Compose and CI** (`ci.yml:184-192` builds from `docker-compose.yml`); `deploy/retrieve/` holds two more Dockerfiles (`Dockerfile`, `Dockerfile.swap-model`, MEASURED `ls`) that built the M3 cloud image (E8). |

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and RAG. What she already has:
- RAG, deeply (season 1 E2, E6; AC215 L5): chunks, embeddings, the Knowledge Base, top-k, RRF.
- The AC215 lectures as videos she produced: uv and lock files (L1), Dockerfiles (L2), the bucket as message bus (L3),
  uv + just and the three test sizes (L9), DVC (L11), CI (L21). Generic theory is **linked, never re-taught**.
- E0 of this season (the four layers, three places, the treemap teaser) and E1 (process, port, request).
- Her own commits, which she may not connect into one story: the provider registry (10-18), the voice package rename
  (10-19), the reranker inside retrieve and the M3 plan (11-11), and most of M4 (11-23 → 11-28).

What is murky for her, in her words: "how does our project actually run in terms of the thousands of code that we
have written, what are they for, and when, why and how did they show up". She opens the repo and sees nine folders
under `src/`, an `evaluation/` bigger than any of them, four Compose files and 39 `just` recipes, and cannot tell
which matter on a call.

**The belief to break, gently:** "most of our code is the app". It is not. About a quarter is on the call path, and
fewer lines than that actually run on a call; half the code exists to *measure and improve* what runs. And the
repo's shape was not designed once: it was set on one day (10-19), by a layout change made for the course template,
in the middle of thirteen validation runs. Second belief: "git tells you who built what". Git tells you who
*committed* and who *merged*; the plan tells you who *answers for it*; in this team an AI agent co-wrote most commits
(said once, at team level, never per person).
The framing stays **"you shipped this; here is where it lives and how it came to be"**.

After E2 Conny can:
1. **Read the inventory**: evaluation 5,912 · voice 3,403 · reranker 3,168 · retrieve 3,155 · chunk 1,414 · web 835 ·
   data 776 · extract 681 · validate 472 · kb-sync 330, plus a 982-line saved web page in `docs/` and 26 lines of
   root config = 21,154 lines of code; and 12,331 lines of tests (MEASURED).
2. **Sort the code into three jobs**: build the library (data with its `ingest` command, extract, chunk, validate,
   kb-sync; offline, one-shot, run by hand), answer a caller (web, voice, retrieve; live), measure and improve
   (evaluation, reranker, the experiment and evaluation modules inside retrieve and chunk). Give the rough shares:
   15 / 28 / 52 %, plus 5 % other.
3. **Say what the hot path is** and why "one in four" is an upper bound: the answer-a-caller production files are
   ≈ 28 %; the lines that actually execute in one real call are nearer 20 % (INFERRED). Explain "experiment code
   ships behind a flag" with retrieve: 1,733 production (55 %), 863 experiments (27 %), 559 evaluation (18 %); the
   switches (`search_mode`, `CAREONEX_RETRIEVE_RERANK`, `include_parent_context`) and their defaults.
4. **Recognise the anatomy** of a service folder (`Dockerfile`, `pyproject.toml`, `uv.lock`, `README.md`, `tests/`,
   the `careonex_<name>/` package), say why each has its own lock, and name the exceptions: `reranker` (no
   Dockerfile), `web` (no package folder; built from `src/` so it can copy `voice` in), `data` (one image, two
   commands), `voice` (its image only runs the smoke test).
5. **Find everything else**: unit tests inside each service, `tests/integration`, `tests/system`,
   `evaluation/tests`; the `justfile`, four Compose files, `ruff.toml`, `eslint.config.mjs`, `snapshots.dvc`,
   `.github/workflows/ci.yml`, `deploy/`, `docs/milestone2–4`, `docs/decisions/`, and map them onto `design.md` §8
   (what the TF reads). Say what a **microservice** is (a separately running program with its own API) and which
   ones we run: two long-lived services (`retrieve`, and `web` with `voice` inside it) plus six one-shot pipeline jobs
   (and a smoke test).
6. **Tell the timeline**: September in the old repo (account 09-29; the Nova Sonic foundation, Junyi's by season 1's
   notes); 10-04 the first surviving commit (+7,903 lines in one batch); 10-10 `make` → `just`; 10-16 Marco's branch
   moved onto the services layout (retrieve's experiments, chunker v4, voice intake, the evaluation fixtures);
   10-18 the provider registry (Conny); **10-19, the day the repo got its shape** (57 commits in New York time: the
   validation harness and runs 1–13, the `validate` step, the merge of the two roots, `services/` → `src/`, the
   browser UI, the first CI file, the repo rename, Nova 2.5 that night); 11-04 → 11-12 M3; 11-19 → 11-28 M4. And
   for each folder, **born when, in which milestone, to solve what** (V-B `BirthCertificates`).
7. **Explain the two root commits and the merge that joins them** (`c7aa75f` + `bd8d8ce` → `41d9ea5`), using "root
   commit", "parent" and "merge commit" correctly.
8. **Read who-built-what gently**: the plan names an owner, git names the author, GitHub names the merger, and
   most commits were co-written with an agent. One example on screen: `ci.yml`. The per-workstream check is E12's.
9. **Spot a stale doc** with `git blame`, by comparing the date a line was written with the event it describes. (The
   other history commands, `--since`/`--until` with a time zone, `--follow`, `merge-base --is-ancestor`, are in
   `exercises.md`, not on screen.)

## The hook

**A number, then a question (S01).**

Open by quoting E0: "In E0 we said about a quarter. Let's actually light it up." The whole repository as one
rectangle: 21,154 lines of code, each folder a tile sized by its lines. A YELLOW token,
the question "What is the income limit for MLTSS in New Jersey?", is spoken into a browser and travels the path a
real call takes: the page, the `web` bridge, the voice agent, out to Nova and back, the tool call, `retrieve`, out
to the Knowledge Base and back. Every tile it touches lights BLUE. The first counter confirms E0, **about one line in
four** on the path; the new information is the second counter, **≈ 20 % actually runs**, and the file names that stay
dim inside the lit tiles: providers we don't use today, a laptop client and its microphone code, a smoke test, mock
mode. Then the treemap is overlaid with the processes that really talk (S01's hop overlay): the treemap is a map of
code, not of processes.

**The question left on screen:** *"So what are the other three quarters for, and why did we write them?"* Part 1
answers "what for"; Part 2 answers "why, when, and who".

## Prerequisites and links

- **This season:** E0 (the four layers, the three places, the treemap teaser; the ribbon and stamps); E1 (process,
  port, request, and its "three ways to talk", whose line styles S01's hop overlay reuses; also used in S03 and S05). E2 is the foundation for E3/E4 (the BLUE tiles in depth) and E6 (why one
  container per step).
- **Season 1 (keep as background, linked by chip):** E2 "Building the library" (the RAG mechanics of the pipeline:
  S06 links it instead of re-explaining); E6 "Measuring search" (RRF and the `feedback` mode: S04 links it); E1 draft
  S03 ("two halves", reused and extended in S02) and S05 (the October branch map: S07 quotes its September facts and
  supersedes the rest).
- **Reference episode:** `explainer_videos/videos/git-branch-pointer/` ("Why is a git branch almost free?", 3:00):
  commits form the graph, a branch is a pointer, a merge is one commit with two parents. S08 builds on it in one
  sentence.
- **Course versions (GREY tag, top right, only while the idea is on screen):**
  - "Course version: AC215 L9, 18:11–20:18 (Guest lecture: uv, just, and two failing tests)" in S03: our exact
    toolchain.
  - "Course version: AC215 L1, 20:37–23:23 (uv sync: resolve, lock, install)" in S03, on the `uv.lock` card.
  - "Course version: AC215 L2, 05:09–14:34 (Dockerfile, step by step)" in S03, on the `Dockerfile` card.
  - "Course version: AC215 L3, 01:19–03:12 (The bucket is the message bus)" in S06.
  - "Course version: AC215 L11, 24:15–26:16 (A pointer in git, the bytes in a bucket)" in S05, on `snapshots.dvc`.
  - "Course version: AC215 L21, 03:24–05:21 (The CI loop and the workflow file)" in S05, on `ci.yml`.
  - "Course version: AC215 L9, 02:55–04:51 (Three kinds of test, and a gate)" in S05, on the three test folders.
- **Later episodes (chips "see E*n*"):** E3/E4 (the call path), E6 (Dockerfile layers, Compose, `just demo`), E7
  (reranker training), E8 (ECR, ECS), E9 (the API key), E10 (monitoring), E11 (CI and the test counts), E12 (the
  plan-vs-git question as an M4 to-do).

## Length and parts

Two parts, **≈ 30–31 minutes**. Narration ≈ **3,870 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm) ≈ 22.2 narration
minutes; × 1.3 for diagrams, code panels and the git graph build (≈ 28.9 min), plus five ponder timers (≈ 40 s) and
the scoreboard's pause ≈ 30–31 minutes final (see "Word budget").

- **Part 1 · The map** = S01–S06 with S04b (~2,030 words, ~16 min). "What is each folder for?"
- **Part 2 · The story** = S07–S13 (~1,840 words, ~15 min). "When, why and by whom did it appear?"

The seam is natural: Part 1 ends on the finished treemap with its three job colours and the pipeline strip below
it, a clean frame; Part 2 opens on the same treemap *shrinking back in time* to an empty rectangle on 10-04, then
growing. If the script runs past ~4,100 words, trim in this order: S05's root-file list (keep tests, `deploy/`,
`docs/`), S10's 11-11 commit list (keep the growth numbers), S07's wireframe sentence, S09's side table. Never trim
S09's scoreboard, S01's hop overlay, S04b, the BirthCertificates frame or the five ponders.

## Colours (series table, applied)

| Meaning in E2 | Colour / shape |
| --- | --- |
| Treemap tiles, **answer a caller** (`src/web`, `src/voice`, retrieve production) | BLUE, bright; parts that do not run on a call drawn BLUE at 35 % opacity |
| Treemap tiles, **build the library** (`src/data`, `src/extract`, `src/chunk`, `src/validate`, `src/kb-sync`) | GREEN (they make stored data) |
| Treemap tiles, **measure and improve** (`evaluation/`, `src/reranker`, retrieve and chunk experiment/evaluation slices) | GREY-BLUE (BLUE desaturated, the E0 choice) |
| Treemap tiles, other (`docs/` page, root config) | GREY |
| Test-line strips beside each tile | WHITE hatching |
| The library itself: S3 prefixes `raw/` `text/` `chunks/` `config/`, `snapshots.dvc`, `uv.lock` | GREEN folded-corner boxes |
| Bedrock (Nova 2.5 Sonic, Knowledge Base), S3 Vectors, SageMaker | ORANGE boxes tagged AWS (S01, S06, S10 only) |
| Request path and the switchboard tracks in S04 | PINK; default track solid, experiment tracks dashed |
| The MLTSS question / "$2,982" | YELLOW |
| Commits on the swimlane ribbon and the git graph | dots in the **person** colour: Nadir GOLD · Caroline PINK · Junyi `#9FB4FF` · Marco TEAL · Helen GREY · "Claude" WHITE dashed outline |
| Branch tips | WHITE flags with the branch name; `milestone2/3/4` flags carry M2/M3/M4 chips |
| Root commits | a dot with a small WHITE "no parent" ring |
| Unmerged branches | the lane colour, dashed, ending in mid-air with a small RED "not merged" tick |
| Stale doc lines | RED underline + errata card |
| INFERRED | PURPLE filled tag with a note |
| Milestone bands on the ribbon | M2 (→ tip 10-20), M3 (11-04 → 11-12), M4 (11-19 → 12-01), WHITE outline, current one filled |

GOLD and PINK appear in S07–S12 **only as person colours on the ribbon**; never next to a PINK route in the same
frame (S04 and S11 are in different parts). Never TEAL for a container or tile. No console screenshots; no logo.

## Running example

- **The question**: *"What is the income limit for MLTSS in New Jersey?"*, the YELLOW token; its answer "$2,982 per
  month for a single applicant" (2026). It lights the hot path in S01, takes the baseline track in S04, and in S09
  turns into "two thousand nine hundred eighty two dollars", the transcript that cost Nova 2.5 three points on its
  first scoring.
- **The folder opened as a drawer**: `src/chunk/` (S03), chosen because it is mid-sized, has the full anatomy, and
  carries a 555-line experiment of its own.
- **The package with a switchboard**: `src/retrieve/careonex_retrieve/` (S04).
- **The commit graph**: the real hashes, shown small, never read aloud: `c7aa75f`, `bd8d8ce`, `dc049ad`, `4c21749`,
  `41d9ea5`, `87b87f0`, the tips `f2b9f1e`, `3fbe08a`, `71f2ec0`, `b75a300`.
- **Names on screen**: first names only (Nadir, Caroline, Junyi/Conny, Marco, Helen) and the literal author name
  "Claude". Git author strings that are handles or full names are rewritten to first names in every capture (see
  "Things never to do").
- **The ribbon cursor**: Part 1 sits at 2026-11-30 ("today in the story"); Part 2 sweeps 09-29 → 11-30.

## Visual set pieces (the 3Blue1Brown part)

Shared pieces come from the season toolkit PR (`careonex_kit.py`). E2 deepens V-O and V-P from E0 and adds four of
its own.

- **V-O2 · `CodeTreemap`, deep version (S01, S02, S04, S05, S13).** Same fixed rectangle and squarified layout as
  E0 (area ∝ code lines; ordering by size so the layout is stable between episodes). New in E2:
  1. **Light-up by the call (S01).** All tiles start GREY. The YELLOW token enters from a small browser icon on the
     left edge, enters `src/web` (835, the whole tile lights BLUE), then `src/voice` (3,403) where only a
     *sub-rectangle* of ≈ 65 % lights (labels on the dim remainder, sized by their lines: "laptop client 92",
     "laptop mic/speaker (audio.py) 185", "smoke test 203", "OpenAI 208", "ElevenLabs 182", "fake 83", "eval 100",
     "corpus loader 121" = 1,174), leaves the rectangle through the right edge to a small ORANGE "Nova 2.5 Sonic"
     box and back, then enters `src/retrieve` where the production slice (55 %) lights and, inside it, three thin strips
     stay dim ("cross-encoder 219: off in `just up`", "experiment branches ≈ 200", "mock 54: off in `just up`"); the token leaves to an ORANGE "Knowledge Base" box and returns
     with a GREEN passage card "$2,982". Two counters in the corner: "on the call path: 5,971 / 21,154 ≈ 28 %"
     (MEASURED sum) and, a beat later, beneath it, PURPLE INFERRED "actually runs in one call: ≈ 4,300 ≈ 20 %", with
     its sum written small under it so a viewer who pauses can check it: "835 + 2,229 + ≈ 1,260". Chip: "settled by
     exercise 6".
  1b. **Hop overlay (S01, ~15 s).** Right after the light-up, translucent process boxes are drawn over the tiles: the
     browser (a small icon at the left edge); one box labelled "web container" around **both** the `src/web` and
     `src/voice` tiles, with a small "LIBRARY" tag on the voice tile; a "retrieve container" box around the
     `src/retrieve` tile; and the ORANGE AWS boxes. Three arrows in E1's "three ways to talk" line styles, numbered as
     hops: ① browser ⇄ web: WebSocket `/ws/voice` (`src/web/server.py:216`); ② voice (inside web) ⇄ Nova 2.5
     Sonic: a two-way stream; ③ voice → retrieve: HTTP `POST /retrieve` (`src/voice/careonex_voice/knowledge/retrieval.py:34`),
     then retrieve → Knowledge Base. Chip "every hop, stage by stage: E3, E4". Caption: "the treemap is a map of code,
     not of processes". Tag READ IN CODE.
  2. **Three job colours (S02).** The tiles detach, float into three horizontal rooms (see V-J3) and come back
     re-coloured GREEN / BLUE / GREY-BLUE; the slices of `retrieve` and `chunk` split off and travel to different
     rooms (the retrieve tile breaks into three, the chunk tile into two).
  3. **Test strips (S05).** A WHITE hatched strip grows beside each tile, length ∝ test lines (evaluation 2,229,
     voice 2,582, reranker 1,795, retrieve 2,875, chunk 521, web 366, data 171, extract 479, validate 117, kb-sync
     618, plus a free-standing strip "tests/ 578"). `kb-sync`'s strip overshoots its own tile (618 vs 330) and
     pulses once.
- **V-J3 · `ThreeRooms` (S02).** Three horizontal bands across the frame, each a room with a clock in its corner:
  - **Build the library** (GREEN, clock reads "when someone types `just run`"; small PURPLE INFERRED note "last
    snapshot committed 10-19": `git log -1 -- snapshots.dvc` → `4c21749`, 10-19; a run that was not snapshotted
    would not show here): five
    tiles in a row joined by GREEN arrows through S3 prefix labels. Total "3,118 lines · 15 %".
  - **Answer a caller** (BLUE, clock reads "while someone waits: the target is 1 s per turn, and one lookup already
    takes ~1.2 s", READ IN CODE `src/voice/careonex_voice/knowledge/retrieval.py:78-79`): `web` → `voice` →
    `retrieve` production, the YELLOW token looping through. Total "5,971 · 28 %".
  - **Measure and improve** (GREY-BLUE, clock reads "before a change goes live"): `evaluation/`, `src/reranker`, the
    retrieve experiment and evaluation slices, the chunk experiment. A dashed arrow runs from this room *up into*
    the other two, labelled with what each decision changed: "chunker 6", "baseline, not feedback", "Nova 2.5",
    "the trained reranker (M3)". Total "11,057 · 52 %".
  - A small GREY shelf at the bottom: "docs page 982, root config 26 · 5 %".
  - Season 1 E1 S03's "two halves" picture flashes in sepia for one second at the start ("we used to say two"),
    then the third room slides in under it.
- **V-D3 · `ServiceDrawer` (S03).** A filing cabinet of nine drawers labelled with the `src/` folders. `chunk`
  slides open; six cards rise out of it, each with its real size: `Dockerfile` (14 lines), `pyproject.toml`
  (deps: `boto3` only; script `careonex-chunk`), `uv.lock` (841 lines, ≈ 30 packages pinned), `README.md`, `tests/`
  (6 test files + `fixtures/`, 521 lines), `careonex_chunk/` (11 files, 1,414 lines, of which `experiment.py`,
  `hierarchical.py`, `legacy_chunker.py` = 555 are marked GREY-BLUE). Then all nine drawers open at once and the
  six card slots light per drawer; four slots stay empty or odd, each with a sticky note:
  - `reranker`: no `Dockerfile` ("trains in AWS's PyTorch image on SageMaker; its model ships inside retrieve").
  - `web`: no `careonex_web/` package ("`server.py` + `static/`; built from `src/` so it can copy `voice/` in").
  - `data`: one image, **two** Compose services (`data`, `ingest`).
  - `voice`: its image runs only the smoke test ("the live agent is imported by `web`").
  - Then a **lock-size bar chart** slides in from the right, one bar per folder, height = packages pinned in its
    `uv.lock`: kb-sync 16 · voice 25 · chunk 30 · data 30 · validate 30 · extract 45 · web 47 · retrieve 68 ·
    reranker 98 (MEASURED: lines `name = ` in each lock, which includes the project itself; labelled "≈").
  - Last beat: a four-step funnel "9 folders → 8 images → 9 Compose services → 2 running by default", captioned
    "images built by Compose and CI", with a small GREY note: "+ the M3 cloud image from `deploy/retrieve` (E8)".
    Before the funnel, `what_is()` cards, one line each: **image** ("the frozen box a Dockerfile builds"),
    **container** ("a running copy of an image"), **Compose service** ("a named slot in `docker-compose.yml` that
    says how to run one"), **profile** ("a label that keeps a service out of plain `docker compose up`"), then
    "E6 opens the box". After the funnel, one more card, **microservice**: "a separately running program with its
    own API. By that test we run two long-lived services (`retrieve`, and `web` with the `voice` library inside it)
    and six one-shot pipeline jobs (plus a smoke test); a folder is not a microservice. E6 takes it further."
- **V-S4 · `Switchboard` (S04).** The retrieve tile zooms into a pie (1,733 / 863 / 559) that flattens into a
  railway switchboard. Entry: a PINK track from the left labelled `POST /retrieve`. Three switches in sequence, each
  a lever with its default position lit:
  1. `search_mode`: `baseline` (solid, lit) · `expanded` · `intent` ("asks Nova Lite to rewrite the question") ·
     `feedback` ("up to 2 extra searches, merged with RRF") (dashed). Lever label: default `baseline`
     (`retriever.py:430`; the voice agent sends `baseline`, `retrieval.py:82`).
  2. `CAREONEX_RETRIEVE_RERANK`: `none` (lit) · `lexical` · `titan` · `cross_encoder` ("the M3 model") (dashed).
     Default `none` (`rerank.py:28`).
  3. `include_parent_context`: `false` (lit) · `true` ("400 unless the staging KB", `app.py:147-150`).
  The YELLOW token rides the lit track only. Then the camera pulls back: the experiment modules are **wagons
  coupled to the train** (they are imported at the top of `retriever.py:14-22`, so they load at start-up), the
  evaluation modules sit on a **siding** off the main line (not imported by `app.py`), except `batch_compare.py`,
  drawn on a short spur that `cli.py` imports at start-up (`cli.py:14-20`). This sets up ponder P4.
- **V-P2 · `SwimlaneRibbon` (S07–S12; the season ribbon with person lanes).** X axis 09-29 → 12-01, ticks on Mondays;
  six lanes top to bottom: Nadir, Conny, Marco, Helen, Caroline, "Claude". **Privacy rule for the public render: no
  per-person numbers.** Each lane shows one same-size dot per *day on which that name has a commit* (presence only),
  and a thin WHITE bar above all lanes shows the **team total** that day (area ∝ commits). Milestone bands behind
  the lanes. Event flags above: 09-29 account, 10-04 first commit, 10-10 `just`, **10-19 burst** (a starburst),
  11-11 (M3's busiest day), 11-23 (M4's busiest day), 11-26 (CI and the design doc), 11-28 tip. Helen's 11-05/11-06 dots are drawn hollow and
  dashed ("not merged"). A greyed pre-history strip before 10-04 holds two hollow dots on Conny's and Nadir's lanes
  labelled "old repo, Sep 17–29 (season 1 notes)" with a PURPLE INFERRED tag.

  Team totals per day, **in New York time** (non-merge commits on all branches, by author date; 225 in all):

  | Day (ET) | 10-04 | 10-05 | 10-08 | 10-10 | 10-16 | 10-18 | 10-19 | 10-20 | 10-21 | 11-04 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | Commits | 14 | 9 | 2 | 4 | 6 | 3 | 54 | 1 | 3 | 1 |

  | Day (ET) | 11-05 | 11-06 | 11-11 | 11-12 | 11-19 | 11-23 | 11-26 | 11-27 | 11-28 |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | Commits | 18 (unmerged) | 17 (11 unmerged) | **38** | 3 | 3 | 23 | 20 | 5 | 1 |

  MEASURED: `TZ=America/New_York git log --all --no-merges --format='%ad|%an' --date=format-local:'%m-%d'`, authors
  mapped to first names. (The first draft used `--date=format:`, which prints each commit's *stored* zone; every
  "Claude" commit is stored in +0000, so its 11-11 and 11-12 dots were UTC days. In ET, 11-11 has 38 commits, not
  27.) The per-person-per-day table is kept in `references-private/` for drawing the presence dots only; per-person
  counts appear on screen only if open question 8 clears them.
- **V-G2 · `TwoSprings` (S08, S12).** A left-to-right git graph. Two root dots with WHITE "no parent" rings: upper
  spring `c7aa75f` (10-04, GOLD), lower spring `bd8d8ce` (10-19 00:11, GOLD). The upper line carries labelled
  beads: `23cde75` "make → just" (10-10), `15fabb6` "Marco's branch moved onto the services layout" (TEAL, 10-16), `f830a56` "provider registry"
  (`#9FB4FF`, 10-18), `7cc369a`/`dc049ad` "careonex_voice" (`#9FB4FF`, 10-19 afternoon). The lower line: `d21701a`
  "validation harness", `c3eb863` "validate step", a run of small beads "runs 1–13", `4c21749` "snapshot". They meet
  at `41d9ea5` (10-19 20:13, a dot with **two** incoming edges, highlighted: "one commit, two parents"). Then one line:
  `87b87f0` "services/ → src/" (20:51), `57575f1` "first CI", `804cb13` "src/web", `a86e1ec` "Nova 2.5" (small caption:
  "the switch rides in the logo commit; see its message body": its subject is "Brand: the CareOneX v2 logo set …",
  and its body and its 6-line change to `providers/nova_sonic/config.py` make Nova 2.5 the default; `git log -S'nova-2-5-sonic'`
  lists it); then a long
  compressed stretch with flags: `milestone2` at `f2b9f1e` (10-20), `milestone3` at `3fbe08a` (11-12), `main` at
  `71f2ec0` (11-23), `milestone4` at `b75a300` (11-28). Two side branches leave around 11-05 and end in mid-air:
  `refusal_agent` (28 commits) and `submissive_agent` (2), GREY dashed, with their tags as pins. In S12 the `main`
  flag slides along the line to `b75a300` ("fast-forward: 71 commits") to show what merging after the deadline would
  do. Animation of the merge (S08): two water streams flowing from springs, joining into one river at `41d9ea5`.
- **V-O3 · `GrowthStairs` (S10, S11).** Three stacked bars on the ribbon at the three tips, code (by job colour)
  and tests (WHITE hatched) side by side:

  | Folder | M2 tip `f2b9f1e` 10-20 | M3 tip `3fbe08a` 11-12 | M4 tip `b75a300` 11-28 |
  | --- | --- | --- | --- |
  | evaluation | 1,288 | 5,881 | 5,912 |
  | voice | 3,282 | 3,311 | 3,403 |
  | reranker | — | 3,159 | 3,168 |
  | retrieve | 2,379 | 3,066 | 3,155 |
  | chunk | 1,401 | 1,401 | 1,414 |
  | web | 574 | 574 | 835 |
  | data | 776 | 776 | 776 |
  | extract | 673 | 673 | 681 |
  | validate | 470 | 470 | 472 |
  | kb-sync | 330 | 330 | 330 |
  | docs (saved page) | 982 | 982 | 982 |
  | root | — | — | 26 |
  | **code** | **12,155** | **20,623** | **21,154** |
  | **tests** | **5,801** | **10,742** | **12,331** |

  MEASURED (`git ls-tree -r` + `git cat-file -p <rev>:<path> | wc -l`, same rule). Earlier points for the
  staircase's first steps: `c7aa75f` 3,222 / 612; `1d64174` (10-10) 3,386 / 856; `41d9ea5` (10-19) 10,559 / 5,650.
  Two call-outs: "M3: +8,468 code, nearly all offline"; "M4: +531 code, +1,589 tests".
- **V-M2 · `ThreeNames` (S11).** One file, three names. A single card for `.github/workflows/ci.yml`, with three
  rows that fill one at a time: *who answers for it* (the plan's workstream owner, `docs/milestone4/team-tasks/README.md:71-75`,
  TEAM NOTES), *who wrote it* (git author, `git log --no-merges --format=%an -- .github/workflows/ci.yml` → one
  commit, `efe1057`, MEASURED), *who pressed merge* (the merge commit's author on GitHub, MEASURED). The point is the
  concept, not the names: matching rows get a quiet WHITE tick; a differing row gets a soft amber outline (kit YELLOW
  at 60 %), **never RED**. Then a GREEN card: "What the team should say: the named owner can explain it, and the
  person who wrote it can too." Chip "the whole M4 check: see E12". **The five-row per-workstream matrix of the first
  draft is not in E2 and not in this public brief** (privacy review: with the swimlane counts and the agent ratios it
  made a contribution scorecard of named classmates). It belongs in a private team note or in E12, only with each
  named teammate's consent (open question 8).
- **V-B · `BirthCertificates` (S13, Part 2's closing beat, ~25 s; also a table in `exercises.md`).** One row per
  folder: born date (ET), milestone badge, birth commit (small), and a one-line "because". Born dates MEASURED
  (`git log origin/milestone4 --full-history --diff-filter=A --reverse -- <path>`, first line; `services/<name>` counts
  as the same folder before 10-19); "because" READ IN CODE git (the commit's own subject or body) unless tagged
  INFERRED.

  | Folder | Born (ET) | Badge | Commit | Because |
  | --- | --- | --- | --- | --- |
  | `src/data`, `extract`, `chunk`, `kb-sync` | 10-04 | M2 | `c7aa75f` | the library pipeline arrived as one import (INFERRED: from the `data-retrieval` branch, season 1 notes) |
  | `src/retrieve`, `src/voice` | 10-04 | M2 | `c7aa75f` | "lookup_program_info calls the retrieve service and returns cited passages" (subject) |
  | `evaluation/` | 10-16 | M2 | `15fabb6` | Marco's RAG work brought in "the evaluation/ fixtures" (body) |
  | `src/validate` | 10-19 | M2 | `c3eb863` | catch surprises before the index is rebuilt ("warn-only by default", body) |
  | `src/web` | 10-19 | M2 | `804cb13` (from `9b258df` at the root) | a browser page instead of the laptop mic ("Browser UI as the src/web service", subject) |
  | `.github/workflows/tests.yml` | 10-19 | M2 | `57575f1` | "offline tests for every service … on each push" (subject) |
  | `src/reranker` | 11-06 | M3 | `c132bdf` | M3 asks for a trained model ("MiniLM cross-encoder trainer, SageMaker launcher", subject) |
  | `deploy/` | 11-11 | M3 | `dd459dd` | "deployable image with the reranker baked in, and the ECS Express service request" (subject) |
  | `providers/fake.py` | 11-23 | M4 | `eacd413` | a TF can run a call with no AWS ("No model, no credentials", body) |
  | `tests/integration/` | 11-23 | M4 | `78f1e25` | "voice -> retrieve over real HTTP, only Bedrock faked" (subject) |
  | `tests/system/` | 11-23 | M4 | `3e4a552` | "Playwright project and fixtures for the browser tests" (subject) |
  | `.github/workflows/ci.yml` | 11-26 | M4 | `efe1057` | "lint, unit with coverage, integration, image builds and browser system tests" (subject) |

## Scene plan

Notation: CODE(`path:a-b`) = a code panel quoting the repo at `b75a300`, ≤ 12 lines, path and line numbers in the
panel's header. GIT(`cmd`) = a terminal panel with a real command and its real output (MEASURED today; re-captured
by Conny for the final render, task L-E2-x). "Tag" = the evidence tag shown with the claim. Seconds = final on-screen
time (narration × ~1.3, ponder timers included). "See E*n*" chips bottom right. Hashes are shown small and never
read aloud.

### Part 1 · The map (S01–S06 with S04b, ~2,030 words, ~16 min)

**S01 · One in four (~290 words, ~140 s) — `s01_one_in_four.py` · `OneInFour`.** Cold open.
- *On screen.* Title card with the ribbon, cursor at 11-30, stamp "M1 → M4". Then V-O2 step 1: the empty rectangle;
  tiles drop in largest first with their numbers (evaluation 5,912 first: a visible surprise); total "21,154 lines of
  code". The YELLOW token lights the call path; the two counters ("≈ 28 % on the path", PURPLE "≈ 20 % actually
  runs", with its sum under it). Footnote under the rectangle, small: "Counted: `.py .js .mjs .html .css` tracked by
  git at `b75a300`; tests counted separately." Tag MEASURED (sizes), INFERRED (what runs).
  - `what_is()` cards at first use, one line each: **bridge** ("`src/web/server.py`: turns the browser's WebSocket
    into calls to the voice library"); **smoke test** ("a one-call check that the real Nova answers at all").
  - V-O2 step 1b, the **hop overlay** (~15 s): process boxes over the tiles (browser; the web container holding the
    `web` and `voice` tiles, voice tagged "LIBRARY"; the retrieve container; the AWS boxes) and three numbered,
    labelled arrows in E1's line styles: WebSocket `/ws/voice`, Nova stream, `POST /retrieve`. Chip "every stage in
    E3, E4". Caption "the treemap is a map of code, not of processes". Tag READ IN CODE (`src/web/server.py:216`,
    `src/voice/careonex_voice/knowledge/retrieval.py:34`, `docker-compose.yml:136-140`).
- *Narration intent.* Open on E0: "In E0 we said about a quarter. Let's actually light it up." Here is everything we
  wrote, drawn to scale. Follow one question through a real call and light up every line it touches. About a quarter
  is on the path, as E0 said; the new part is that even inside the lit tiles, the providers we don't use today, the
  laptop client and its microphone code, the smoke test and mock mode stay dark, so on a call maybe a fifth of our
  code is working. Then the overlay: the browser talks to the web container over a WebSocket; inside that container
  the voice agent is a library, not a separate service; it streams audio both ways with Nova and, when it needs a
  fact, sends one HTTP request to retrieve. Three conversations, each a different kind (E1); E3 and E4 walk every
  stage. So what is the rest of the code for, and why did we write it? Promise both halves of the episode. (The old
  P1 "guess the biggest folder" is now a spoken beat as `evaluation/` drops in first, not a timed ponder.)
- See E3/E4 (the lit path, hop by hop).

**S02 · Three jobs of the code (~400 words, ~185 s) — `s02_three_jobs.py` · `ThreeRooms`.**
- *On screen.* Sepia flash of season 1 E1 S03 ("two halves", 20 sources, 232 passages, Nova 2) with a small RED
  "then" stamp; then V-J3 builds room by room. Each room's tiles arrive with their numbers and a one-line "what for":
  - **Build the library** (GREEN): `src/data` "find and download the 25 sources" (with its second command `ingest`),
    `src/extract` "PDF/HTML → Markdown", `src/chunk` "Markdown → passages", `src/validate` "check, warn, change
    nothing", `src/kb-sync` "build the searchable index". Clock: "runs when a teammate types `just run`". CODE
    (`justfile:37-46`): the comment "One step at a time, stopping at the first failure" and the six `docker compose
    --profile pipeline run --rm --no-deps …` lines. Tag READ IN CODE.
  - **Answer a caller** (BLUE): `src/web` "the page and the bridge", `src/voice` "the agent: prompt, tools, intake,
    providers", `src/retrieve` (production slice) "the librarian's front desk". Clock: "while someone waits".
    CODE(`docker-compose.yml:1-3`): "The app is the default: `docker compose up` (or `just up`) starts retrieve +
    web and nothing else." Tag READ IN CODE.
  - **Measure and improve** (GREY-BLUE): `evaluation/` "50 caller-style questions, retrieval benchmarks, reranker
    data" (biggest file `retrieval_eval.py`, 1,841 lines), `src/reranker` "train a small model that re-orders
    passages", retrieve's experiments and evaluation, chunk's experiment. Clock: "before a change goes live". The
    dashed decision arrows rise into the other rooms ("chunker 6", "baseline", "Nova 2.5", "the M3 reranker").
  - Totals appear on each room's door: 15 % · 28 % · 52 % (+5 % other). Tag MEASURED (sums) + INFERRED (which room).
- *Narration intent.* The code has three jobs, on three different clocks. One builds the library, once, when a
  person decides to. One answers a caller, live, against a one-second turn target that a single lookup already
  overshoots (about 1.2 s, per the code's own comment; this is also why S04's `feedback` mode lost). And one, the biggest by far, measures
  and improves the other two: it is how the team decided which chunker, which search mode, which voice model, and
  later which reranker. This is normal for a machine-learning product: the part a user touches is small, and most of
  the work is building the data and proving that a change is better. Season 1 said "two halves"; it needed a third.
- *Ponder P2* after the rooms are full (the reranker question).
- See E6 (the pipeline as containers), E7 (the reranker).

**S03 · One folder per job (~390 words, ~175 s) — `s03_drawer.py` · `ServiceDrawer`.**
- *On screen.* V-D3. The `src/chunk` drawer opens. Cards, each with a code panel when it lifts:
  - CODE(`src/chunk/Dockerfile:1-14`) trimmed to: `FROM python:3.12-slim AS runtime` · `COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv` ·
    `COPY pyproject.toml uv.lock README.md ./` · `RUN … uv sync --frozen --no-dev --no-install-project` ·
    `COPY careonex_chunk ./careonex_chunk` · `RUN … uv sync --frozen --no-dev` · `USER app` ·
    `ENTRYPOINT ["careonex-chunk"]` · `CMD ["run"]`. One-line caption: "a recipe for a sealed box; E6 opens it".
    Course-version tag L2.
  - CODE(`src/chunk/pyproject.toml:1-11`): `name = "careonex-chunk"`, `dependencies = ["boto3>=1.35"]`,
    `careonex-chunk = "careonex_chunk.cli:main"`. Caption: "what it needs, and the command it installs".
  - `uv.lock`: a long GREEN scroll, "841 lines: the exact version of each of ≈ 30 packages". Course-version tag L1.
  - `README.md`, `tests/` (`test_chunker.py`, `test_writer.py`, `test_years.py`, `test_experiment.py`, … +
    `fixtures/`), and the package `careonex_chunk/` with its 555-line experiment shaded GREY-BLUE.
  - CODE(`docs/milestone4/design.md:660-662`): "Every service is a folder under `src/` with its own `Dockerfile`,
    `pyproject.toml` and `uv.lock`, `README.md`, package `careonex_<name>/` and offline `tests/`." Tag TEAM NOTES
    (the design doc) + READ IN CODE (the files themselves).
  - All drawers open; the exceptions' sticky notes (V-D3). CODE(`README.md:11`) for the reranker: "…except
    `src/reranker`: its training runs in AWS's PyTorch image on SageMaker (or on a laptop), and the model it trains
    ships inside the retrieve image." CODE(`src/web/pyproject.toml:16`): `careonex-voice = { path = "../voice",
    editable = true }` and `docker-compose.yml:138` `context: ./src  # the bridge depends on the sibling voice
    package`. Tag READ IN CODE.
  - The lock-size bars; then the image / container / Compose service / profile cards and the funnel "9 → 8 → 9 → 2"
    ("images built by Compose and CI"; GREY note "+ the M3 cloud image from `deploy/retrieve` (E8)"); then the
    **microservice** card. Tag MEASURED; READ IN CODE for the images (`docker-compose.yml:31,39,…,140`; `ci.yml:184-192`).
  - Course-version tag L9 18:11 while `just` recipes are mentioned: "`just test-chunk` = `uv run --directory
    src/chunk pytest -q`" (`justfile:131-133`).
- *Narration intent.* Open any folder under `src/` and you find the same six things. That sameness is deliberate:
  each step is its own little project, with its own list of needs and its own exact lock, so it can be tested alone,
  built into its own small box, and changed without breaking the others. Chunk needs one library; the reranker needs
  about a hundred, including PyTorch. Four folders bend the rule, and each bend has a reason. And a folder is not a
  container: nine folders make eight images, nine Compose services, and on a normal day only two run. Nor is a
  folder a microservice: a microservice is a program that runs on its own and answers requests through its own API;
  by that test we have two, retrieve and the web bridge with the voice agent inside it, plus six one-shot pipeline
  jobs.
- *Ponder P3* after the lock bars (why not one lock).
- See E6 (layers, the two `uv sync` lines, why one container per step).

**S04 · Inside retrieve: 55 / 27 / 18 (~300 words, ~150 s) — `s04_switchboard.py` · `Switchboard`.**
- *On screen.* The retrieve tile zooms into the pie: production 1,733 (BLUE, 55 %), experiments 863 (GREY-BLUE,
  27 %: `feedback_expansion.py` 570, `query_expansion.py` 125, `parent_selection.py` 121, `parent_context.py` 47),
  evaluation 559 (GREY-BLUE, lighter, 18 %: `batch_eval.py`, `evaluate.py`, `batch_compare.py`,
  `cross_encoder_latency.py`, `ranking_eval.py`, `expansion_eval.py`). Tag MEASURED (`wc -l`), classification
  INFERRED (imports).
  - V-S4 switchboard. CODE(`src/retrieve/careonex_retrieve/api/models.py:24-25`):
    `search_mode: Literal["baseline", "expanded", "intent", "feedback"] | None = None` and
    `include_parent_context: bool = False  # staging-only: requires explicit KB allowlist`.
    CODE(`src/voice/careonex_voice/knowledge/retrieval.py:78-82`): "Default is one Retrieve call per lookup
    (baseline): a single call already takes ~1.2 s against the 1 s turn target. CAREONEX_VOICE_SEARCH_MODE=feedback
    opts in to model-free feedback … Switch the default once the eval shows the accuracy is worth the latency." Tag
    READ IN CODE.
  - Then-vs-now pill (RED): "10-10: voice default `feedback` (season 1 E0 S10, E6) → 10-16: `baseline`" (`b3f5baa`
    subject trimmed to "baseline voice search by default", part of moving Marco's branch onto the services layout).
    Tag READ IN CODE git.
  - The pull-back: wagons and siding. CODE(`src/retrieve/careonex_retrieve/retriever.py:14-22`), the imports.
    Tag READ IN CODE.
- *Narration intent.* Retrieve is the clearest example of a pattern all through the repo: experiment code that
  ships, switched off. Every request passes three switches, and the defaults send it down one track, the baseline.
  The other tracks are past experiments, kept because they might win later and because the evaluation needs to
  compare against them. One sentence of history: in October `feedback` *was* the default, and it lost on latency.
  Season 1 E6 measured it; she knows RRF already.
- *Ponder P4* at the end (the deletion question, sharpened).
- See season 1 E6 (RRF, feedback), E4 (the baseline track in detail), E7 (cross_encoder).

**S04b · Two more drawers: voice and evaluation (~150 words, ~75 s) — `s04b_drawers.py` · `TwoDrawers`.** New in
this revision: the largest folder on the call path and the largest folder overall were never opened.
- *On screen.* The `src/voice` tile (3,403) splits into file tiles grouped in five labelled bands, each with one line
  and a chip (MEASURED `wc -l` at `b75a300`; grouping INFERRED from docstrings and imports):
  - **Session and phone lines** 1,307: `voice_session.py` 309 (one call's life), `providers/` (`nova_sonic/` 446,
    the table `__init__.py` 79, `openai_realtime.py` 208, `elevenlabs.py` 182, `fake.py` 83). Chip E3.
  - **What it asks the caller** 526: `intake/` (`questions.py` 136, `confirmation.py` 150, `evidence.py` 183,
    `store.py` 56). Chip E4.
  - **How it looks things up** 637: `knowledge/` (`retrieval.py` 198, `passages.py` 82, `modes.py` 87, `corpus.py`
    121) and `tools.py` 148 (the `lookup_program_info` tool). Chip E4.
  - **What it says** 276: `prompt.py` 102, `language.py` 121, `counties.py` 53. Chip E3.
  - **Laptop and checks** 657, drawn dim: `audio.py` 238, `smoke.py` 203, `text_eval.py` 100, `cli.py` 92, small
    files 24. (These are most of S01's dim labels.)
- Then the `evaluation/` tile (5,912) splits into six tiles by sub-purpose, each with a dashed arrow to the default
  it informed (the S02 decision arrows made concrete; links INFERRED from file names and the docs they cite):
  retrieval benchmarks 2,587 (`retrieval_eval.py` 1,841, `retrieval_metrics.py`, `retrieval_prompts.py`,
  `gold_eval.py`) → "baseline"; reranker dataset 2,173 (`reranker_dataset*.py`, `marco_reranker_dataset_to_pairs.py`,
  `careonex_compare_rerank.py`) → "the M3 reranker"; feedback grading 408 (`auto_`/`blind_feedback_grading.py`,
  `offline_feedback_pilot.py`, `feedback_parent_experiment.py`) → "feedback stays off"; `intent_parent_experiment.py`
  356 → "parent context off"; `chunking_retrieval_benchmark.py` 152 → "chunker 6"; `pipeline_validation.py` 236 → "Nova
  2.5" (S09). Sum 5,912 (MEASURED). Tag MEASURED (sizes) + INFERRED (grouping, links).
- *Narration intent.* The voice folder is five kinds of code: holding one call open with a model, deciding what to ask
  the caller, looking facts up, deciding how to say them, and tools for a laptop. Only the first four are live.
  Evaluation is six kinds of measuring, and each points at a default you can find in the code today. That is what
  "half the code measures" means in practice.
- See E3, E4 (the voice bands in depth), E7 (the reranker dataset).

**S05 · Where tests, docs and deploy live (~300 words, ~140 s) — `s05_rest_of_tree.py` · `RestOfTree`.**
- *On screen.* V-O2 step 3, the test strips grow (12,331 total). Then the tree outside `src/`, as a vertical file
  tree drawn in the kit's monospace, each entry lighting with a one-line role and its size:
  - **Tests, three sizes** (course-version tag L9 02:55): `src/<service>/tests/` (unit, inside each folder);
    `tests/integration/` (its own `pyproject.toml` that installs five services by path: CODE
    `tests/integration/pyproject.toml:5-21` trimmed to the five `careonex-*` names and `[tool.uv.sources]`);
    `tests/system/` (Playwright, a real browser against `just demo`); `evaluation/tests/` (run in retrieve's
    environment: `justfile:159-161`). Card: "counts and pyramid → E11".
  - `kb-sync`'s strip pulses: 618 test lines for 330 code lines; Conny's Stubber tests of 11-26 took it from 41 % to
    100 % coverage (TEAM NOTES `docs/testing.md:200` for 41 % → 100 %; `docs/milestone4/ci/README.md:16` for "47
    tests, 100%"; git `76fec1b`, `4262791`). A `what_is()` card first: **coverage** ("the share of lines a test run
    executed; E11").
  - **Root**: `justfile` (186 lines, 39 recipes; MEASURED), four Compose files (`docker-compose.yml` 163,
    `.mock.yml` 28, `.cross-encoder.yml` 22, `.cloud.yml` 14), `ruff.toml` (13), `eslint.config.mjs` (26, the only
    root "code"), `.git-blame-ignore-revs`, `snapshots.dvc` (6 lines pointing at 5,114 files, 152.8 MB in S3;
    course-version tag L11), `.github/workflows/ci.yml` (261 lines; it *replaced* the 36-line `tests.yml` of 10-19;
    course-version tag L21).
  - **`deploy/`**: `retrieve/` (`Dockerfile`, `Dockerfile.swap-model`, `express-service.json`, a 442-line runbook)
    and `monitoring/` (`dashboard.json`, `alarms.sh`), stamped M3 with a small RED "service deleted 11-26" note
    (TEAM NOTES `docs/testing.md:166`).
  - **`docs/`** (selected): `milestone2/`, `milestone3/`, `milestone4/` (one folder of evidence per milestone, with
    `milestone4/design.md` inside it), `decisions/` (2 files), `validation/` (one 873-line report of 10-19),
    `testing.md`, `notes/`, `architecture.png/.svg`, and a line "+ 9 more notes (`EVALUATION.md`, `OPEN_ITEMS.md`,
    `retrieve-voice-request-path.md`, …)" (MEASURED `ls docs`); and the one "code" file in `docs/`, a saved copy of
    the JACC web page (982 lines of HTML) that M2's sample run started from.
  - The tree folds into design.md §8's table: CODE(`docs/milestone4/design.md:664-671`), layer → folders
    (Frontend / Backend and APIs / Data science / Infrastructure / Tests / Docs). And the course-template table
    (`README.md:41-52`, 4 rows shown: `src/api-service` → `src/retrieve`, `src/frontend-app` → `src/web` + `src/voice`,
    `src/model-training` → `src/reranker`, `src/model-deploy` → `deploy/retrieve`). Tag TEAM NOTES + READ IN CODE.
- *Narration intent.* Tests live next to what they test, plus two folders for tests that cross folders. The root
  holds the switches that start things: one `justfile`, four Compose files. `deploy` is M3's memory of the cloud.
  `docs` keeps one folder of evidence per milestone. And the TF will read exactly this map in the design document's
  section 8, so this is also how the team will be asked about it.
- *Ponder P5* on the kb-sync strip (why so many tests for a small folder).
- See E11 (tests, CI), E8 (deploy), E12 (design.md).

**S06 · The pipeline at a glance (~200 words, ~95 s) — `s06_pipeline_strip.py` · `PipelineStrip`.** Part 1 ends here.
- *On screen.* The GREEN room from S02 unrolls into a horizontal strip, six one-shot containers left to right,
  each dropping a GREEN box into one ORANGE-outlined bucket `ac215-program-kb-<TEAM_ACCOUNT_ID>` drawn as a row of
  prefix shelves: `data` (makes the bucket) → `ingest` → `raw/` (25 sources; MEASURED catalog rows) → `extract` →
  `text/` → `chunk` → `chunks/` (one object per passage, sidecar under 1 KB) → `validate` → a WHITE report card, no
  shelf ("warn only") → `kb-sync` → ORANGE "S3 Vectors index + Knowledge Base", and a small GREEN
  `config/knowledge-base.json` that a PINK dotted arrow carries over to the BLUE `retrieve` tile ("this file is how
  retrieve finds the library"). Each container blinks on, writes, and goes dark ("one-shot"). CODE
  (`docker-compose.yml:1-3`) for "behind a profile". A GREY note: "no schedule: runs when a teammate types `just
  run`; data and kb-sync code unchanged since M2" (MEASURED, V-O3). Course-version tag L3 01:19. Tags READ IN CODE
  (`justfile:40-46`; `src/kb-sync/careonex_kb/config.py`; `src/retrieve/careonex_retrieve/config.py:36-46`), TEAM
  NOTES (`src/chunk/README.md` sidecar limit).
- Closing frame of Part 1: the treemap in three job colours above, the pipeline strip below, the ribbon at the
  bottom. Text: "Part 2 · How it grew".
- *Narration intent.* The library is built by six small jobs that never talk to each other directly: each reads one
  shelf of one bucket and fills the next. She knows what a chunk is; the new idea is that each step is its own
  container, run once, by hand. The engineering of that is E6; the RAG is season 1 E2.
- (No ponder: the first draft's P6 "which step changes no data?" repeated S02's "check, warn, change nothing" card.)
- See season 1 E2, E6.

### Part 2 · The story (S07–S13, ~1,840 words, ~15 min)

**S07 · Before this history (~200 words, ~95 s) — `s07_before.py` · `BeforeHistory`.**
- *On screen.* Part 2 title card. The treemap shrinks backwards in time to an empty rectangle while the ribbon
  cursor rewinds to 09-29. V-P2 appears with only its pre-history strip lit.
  - 09-29: CODE(`TEAM_SETUP.md:5`) "Status (2026-09-29): the account side is done. Identity Center is enabled, the
    `AC215` permission set and group exist, all four teammates are in the group, and the model is active." and
    `TEAM_SETUP.md:7` "…one model, Amazon Nova 2 Sonic, in us-east-1." Tag TEAM NOTES. (Note the "four teammates":
    the plan has five people; INFERRED that one joined the group later; not shown, see open question 6.)
  - The old repo name `<owner>/careonex-agents` (never the handle; see "Things never to do") on a GREY sepia card with two hollow dot clusters: `main`, "Sep
    17–29: Junyi's Nova Sonic foundation, Nadir's team AWS setup"; `feat/prompt-tuning`, "Junyi, Sep 28–Oct 2".
    Tag TEAM NOTES (video), citing season 1 E1's draft (`explainer_videos/videos/careonex-e1-big-picture/script.md:54-58`).
  - GIT(`git cat-file -e e26d20e^{commit}`) → `fatal: …` (the old `main` tip is not in this repository). Tag
    MEASURED. PURPLE INFERRED tag: "the September commits were left out when the services line became `main`;
    settle: capture G3".
  - Then the first surviving commit: GIT(`git show --stat --format='%h %ad %s' --date=iso c7aa75f | tail -1`) → "87
    files changed, 7903 insertions(+)". The 87 files fly into the empty rectangle as GREY confetti that settles into
    a small 3,222-line square (the code part). A GREEN card: the root `nova_sonic/` folder (`session.py` 247,
    `events.py` 142, `audio.py` 99) and its README's first line, a link to AWS's public Nova 2 Sonic sample
    ("console-python"). Tag READ IN CODE git.
  - Where the batch most likely came from, on a small PURPLE INFERRED card: the six services from Nadir's
    `data-retrieval` branch ("Nadir, Oct 3–10: all six services, 42 commits": TEAM NOTES (video)
    `explainer_videos/videos/careonex-e1-big-picture/script.md:55`), and `nova_sonic/` from the September `main`.
    Nothing in this repo records either origin; settle with G3/G4 or by asking Nadir.
  - One more line: the M1 voice-agent flow drawing (Nadir, 10-09) now lives in `docs/milestone4/wireframes/` (TEAM
    NOTES `docs/milestone4/wireframes/README.md:5`; drawn as an `illustration` thumbnail, not the PNG).
- *Narration intent.* The account came first: by 09-29 the team could call one voice model. The voice code came next,
  in an older repository under an older name, and by season 1's notes much of that September foundation was
  Conny's. Those September commits did not survive into today's history; today's history begins on 10-04 with a
  commit that already holds eight thousand lines, including a little voice client that grew out of AWS's own sample.
  So "the first commit" is not the beginning; it is the earliest page that was kept. Most likely the services came
  from Nadir's early-October branch and the voice client from September's `main` (said as a guess, with its tag).
- (No timed ponder: the first draft's P7 "why 7,903 lines at once?" answered itself in the narration just before
  it. If kept as a recap question, its answer is shown with the PURPLE INFERRED tag.)
- See E5 (the account and the permission staircase).

**S08 · Two springs, one river (~360 words, ~165 s) — `s08_two_springs.py` · `TwoSprings`.**
- *On screen.* V-G2 builds from left to right while the ribbon cursor walks 10-04 → 10-19.
  - GIT(`git log --all --max-parents=0 --format='%h %ad %s' --date=short`) → two lines, `bd8d8ce 2026-10-19 Curated
    review …` and `c7aa75f 2026-10-04 Add Nova Sonic tool use: lookup_program_info calls the retrieve service …`
    (subjects trimmed). Tag MEASURED. Caption: "a root commit has no parent".
  - The `15fabb6` bead gets **20–30 s**: "Marco's branch moved onto the services layout" (10-16). CODE(`git log -1
    --format=%b 15fabb6`, ≤ 8 lines): "Brings in Marco's RAG and voice work …: retrieve rerank, model-free feedback
    expansion, RRF, parent context and evaluators; section-safe chunker v4 …; the … DoAS side-by-side table extractor
    (extractor v5); voice intake confirmation, county normalisation, language switching and text evaluation; the
    evaluation/ fixtures". As each phrase lights, the treemap sub-tiles it created glow TEAL-outlined for a beat
    (retrieve's experiment slice, voice's intake band from S04b, the `evaluation/` tile). Caption: "born 10-16: where
    the measure-and-improve code and the voice intake first arrived". Tag READ IN CODE git. Never say "port" for
    it (E1 taught "port" as a numbered door).
  - Upper spring's other beads with their dates; Conny's two lanes beads glow `#9FB4FF` (provider registry 10-18, the
    rename to `careonex_voice` 10-19). Lower spring: `bd8d8ce` with "232 files, +48,629 lines: a whole repo in one
    commit" (MEASURED `git show --stat`), then the validation beads.
  - The merge: GIT(`git log -1 --format='%h %p %an %ad' --date=iso 41d9ea5`) → `41d9ea5 4c21749 dc049ad
    <Nadir> 2026-10-19 20:13:19 -0400` (author rewritten to the first name). The two incoming edges flash; the label
    "Merge feat/voice-providers-rag-toggle" appears, then the phrase from its message "main's tool changes … re-applied
    in knowledge/retrieval.py". Tag READ IN CODE git.
  - A small `git-branch-pointer` callback card: "a merge is one commit with two parents" (reference episode s06).
  - The river flows on: `87b87f0` and the four branch-tip flags appear far right, dimmed (they light in S09–S11).
- *Narration intent.* Most histories have one beginning; ours has two. One line starts on 10-04 and carries the
  services and, later, Conny's provider work. The other starts on the night of 10-19 as a complete snapshot of `main`,
  with no parent at all, and the validation work grows on it. That same evening Nadir merges Conny's voice branch into
  it, and from then on there is one river. Why `main` was restarted is not written anywhere: our guess is a clean
  start before data versioning, and Nadir can settle it. A root, a parent, a merge: three words that make the graph
  readable.
- No ponder in S08 (the graph build is its own pause).
- See E12 (which branch is graded).

**S09 · 10-19, the day the repo got its shape (~360 words, ~185 s incl. the scoreboard's own 30 s) — `s09_ten_nineteen.py` · `TenNineteen`.**
- *On screen.* The ribbon zooms into one day, 00:00 → 24:00 New York time, a 24-hour clock face beside it. The 57
  commits rain onto the day as dots in person colours (no per-person numbers on screen). A plain number: "57 commits
  (New York time)" (MEASURED; the command and the time-zone trap are exercise 5, not on screen). Then **five
  narrated landmarks** pop out as flags at their times (ET):
  1. 00:11 `bd8d8ce` the new `main` + 00:13 `d21701a` "Pipeline validation harness".
  2. 00:52 `c3eb863` "Add the validate step between chunk and kb-sync" (the `src/validate` drawer from S03 lights).
  3. 20:13 the merge (S08's river).
  4. **20:51 `87b87f0` `services/` → `src/`**, with the browser page and the first CI file the same evening (details
     below).
  5. 22:13 Nova 2.5 the default (caption: "the switch rides in the logo commit `a86e1ec`; see its message body").
  Everything else (16:26 / 16:38 Conny's `careonex_voice` rename and split, 20:53 Marco's browser UI `9b258df`,
  21:38 PR #2, 21:07 `57575f1` CI and repo rename, 22:02 `804cb13` the page becomes `src/web`) sits in an
  **un-narrated side table** at the right edge, readable on pause. Tag READ IN CODE git.
  - The validation runs get **their own 30 s**, as a **scoreboard** (V: a stepped bar chart, x = run number, y = share
    passed, bank size written on each bar): 9/11, 10/11, 11/11, 14/14 ×6, then the bank jumps to 50 (bars rescale
    with a visible "the test got harder" jolt), 36, 39, **38** (RED dip), 41, and, after midnight UTC, 45/50 (Nova
    2.5) beside a ghost bar 42/50 (Nova 2 rescored). Tag TEAM NOTES (`docs/validation/…:279-281, 631, 682, 724,
    784, 851-852`).
  - The Nova 2.5 detail: the YELLOW "$2,982" on the left, "two thousand nine hundred eighty two dollars" on the
    right, an `≠` between them that turns into `=` when the harness learns to read spelled numbers. CODE
    (`docs/validation/2026-10-19-pipeline-validation.md:843-847`). Tag TEAM NOTES. Beside it, one line: "not one
    Nova 2.5 reply contained a forbidden phrase" (`:854-856`, TEAM NOTES).
  - Landmark 4 in detail: **`87b87f0` "Milestone 2 layout: services/ becomes src/ as in the course template (one
    container per step, Dockerfile + uv pyproject + README + tests each)"**: the whole treemap's labels flip from
    `services/…` to `src/…` in one animated rename; the S03 drawer anatomy is stamped "born 10-19".
  - CODE(`src/voice/careonex_voice/providers/nova_sonic/config.py:6-8`): "Nova 2.5 Sonic since 2026-10-20
    (validation run 14: 45/50 against Nova 2's 42/50 …)" and `MODEL_ID = os.environ.get("NOVA_SONIC_MODEL_ID",
    "amazon.nova-2-5-sonic")`. Tag READ IN CODE.
  - Last beat: the `milestone2` flag lights at `f2b9f1e` the next evening (10-20, Caroline's M2 sample run).
- *Narration intent.* If one day explains this repository, it is 10-19. It began with a new `main` and a test harness,
  ran fourteen rounds of real caller-style questions through the whole chain, a bank that grew from eleven to fifty,
  and ended with the folders renamed to the course's template, a browser page, the first robot that runs the tests and
  a new voice model. Why does a rename count as a milestone? Because the shape is a promise: every folder now has the
  same six parts, the TF can find "the API service" where the template says it is, and every later file, from
  Dockerfiles to CI, points at these paths. On the scoreboard, run 12 dipped: two questions were fixed by new curated
  content, and four slipped back on variance, because the model words things differently each run and some checks
  wanted exact words (TEAM NOTES `docs/validation/2026-10-19-pipeline-validation.md:724-735`). So one run of a voice
  model wobbles by a few points, and that sets up the ponder.
- *Ponder P8* after the scoreboard (Nova 2.5 by 3 points, one run each: enough?).
- See E3 (Nova 2.5 and the stream), E6 (the layout as containers), E11 (the first CI file).

**S10 · November, the cloud month (~300 words, ~140 s) — `s10_november.py` · `November`.**
- *On screen.* The ribbon walks 10-20 → 11-12. V-P2's lanes fill: 11-04 one GOLD dot (`e8863d1`, "SageMaker for
  Milestone 3", the permission staircase climbs one rung), 11-05/06 Helen's hollow cluster (29, "not merged" →
  S12), 11-06 WHITE dashed dots ("Claude": reranker trainer `c132bdf`, evaluation toolkit `176c0fe`), then **11-11,
  the busiest M3 day**: 38 commits (New York time) by all six names. Each 11-11 landmark is a dot that spawns a chip:
  `87fd0ac` M3 plan (Conny) · `d7ce161` cross-encoder inside retrieve (Conny) → "see E7" · `dd459dd` deploy image
  and ECS Express request ("Claude") → "see E8" · `5eba552` API key, `/rerank`, JSON errors (Helen, PR #8) → "see E9"
  · `9ff2c97` EMF metrics (a `what_is()` card: "metrics written as structured log lines that CloudWatch turns into
  graphs; E10"), dashboard and alarms as files (Caroline) → "see E10" · Marco's SageMaker pipeline (PRs #5–#7) → "see
  E7" · `8f742a8` permission set widened (Nadir) → "see E5" · `584bd41` training-run.md (11-11 19:20 ET). 11-12:
  `milestone3` flag at `3fbe08a`.
  - V-O3 first two steps: the staircase from 12,155 to 20,623 (+8,468), the growth coloured by job: evaluation
    +4,593 and reranker +3,159 (GREY-BLUE), retrieve +687 (BLUE, serving the model, the key, `/rerank`, metrics),
    voice +29. Tag MEASURED.
- *Narration intent.* November is when the team rented the cloud, and E7–E10 tell that story machine by machine.
  Here the point is the shape of the growth: the code grew by two thirds in three weeks, and almost none of it is on
  the call path. It is training code, evaluation code, the deploy recipe and the dials. The call path grew by a few
  hundred lines that let retrieve serve a trained model behind a key and report its own timings.
- (No timed ponder: the first draft's P9 repeated the narration's "almost none of it is on the call path"; it is
  an extra question in `exercises.md`.)
- See E5, E7, E8, E9, E10.

**S11 · The M4 week (~300 words, ~145 s) — `s11_m4_week.py` · `MFourWeek`.**
- *On screen.* The ribbon walks 11-19 → 11-28; the M4 band fills.
  - 11-19: three WHITE dashed dots (the M4 plan `85f4ae5`, the guides `caf9126`) and Conny's merge of PR #3
    (`40f00b6`). 11-23: Marco's lint commits (`db41fc8` `ruff.toml`, `57f064b` auto-fix, `032bcb1` 23 hand fixes,
    `b5ec887` blame-ignore), Marco's frontend (`e4c7a50`, `523571f`, `02e0efc`, `a3ed5ad`), Conny's compose and mock
    (`3fa3d40`, `49d9253`, `cabdaab`, `eacd413`, `e1c28af`), Helen's tests (`70a7cbb`, `78f1e25`, `00c6c54`,
    `3e4a552`, `7eaf6a5`, `439f723`). **11-26: Conny's 20** (her own count, shown only if she clears it in open
    question 8, otherwise "20 commits"; 11-23 is the busiest M4 day, 23 commits by three people). 11-27: Marco's page follow-ups. 11-28: the
    tip `b75a300`. Tag READ IN CODE git.
  - **"You shipped this" beat.** One `#9FB4FF` thread runs through Conny's lane from October to November:
    CODE(`src/voice/careonex_voice/providers/__init__.py:53-63`): the `PROVIDERS` table, `nova`, `openai`,
    `elevenlabs` (10-18, `f830a56`/`191fb7e`) and then the fourth entry `ProviderSpec("fake", "Scripted provider for
    mock mode: no model, one real lookup_program_info call", …)` (11-23, `eacd413`, MEASURED `git log -L62,63`).
    The fake line slides into the socket the October registry left open; from it, arrows to `just demo`, to CI's
    `system` job, and to the TF's laptop. Tag READ IN CODE.
  - V-O3 third step: +531 code, +1,589 tests. A balance scale tips toward tests. Tag MEASURED. Then, for two seconds,
    the **five M4 deliverable cards** from SEASON2 "Start here" item 3 (typed questions over `/api/ask`; loading,
    error and empty states; `data-testid`s; mock mode with the fake provider; one-command start), with a "see E12"
    chip, so the 531 lines are tied to what M4 actually submits (TEAM NOTES `app-web` §2).
  - V-M2 `ThreeNames` for `ci.yml` only: who answers for it (plan), who wrote it (git), who pressed merge (GitHub),
    one row at a time; then the GREEN card and the "see E12" chip. No per-workstream matrix, no per-person counts.
    Tag TEAM NOTES (plan) + MEASURED (git).
  - (Only if open question 3 = yes) one WHITE dashed line, **team level only**: "Most commits were written with an AI
    coding agent (136 of 225 non-merge commits are authored 'Claude' or carry a `Co-Authored-By: Claude` line)." Tag
    MEASURED. Never per person.
- *Narration intent.* M4 is the week the app became something a stranger can start and a robot can check. In git it
  looks like three days: 11-23 when four people landed their first pieces, 11-26 when Conny landed twenty commits,
  11-27 when Marco polished the page. Little new code, about five hundred lines, but new things a grader can see: the
  typed-question path, the page's loading, error and empty states, mock mode and one command to start it all. Most of
  M4's lines are proof: three lines of tests for every line of code. And here is something you built twice without
  noticing: the provider table you wrote in October is the socket that mock mode plugged into in November. Then,
  gently, one file as the example: for `ci.yml`, the plan says who answers for it, git says who wrote it, GitHub says
  who pressed merge. Those can be different people. That is not wrong; it is a thing to know before the TF asks, and
  E12 turns it into a to-do.
- No timed ponder (the first draft's P10, "who wrote `ci.yml`?", is E12's; E12 ponder 4 asks it). Optional recap
  question instead: "Who pressed merge, and does that make them the author?"
- See E6 (mock mode), E11 (CI), E12 (how to defend authorship).

**S12 · Work that didn't ship, and one stale line (~130 words, ~70 s) — `s12_read_history.py` · `ReadHistory`.**
- *On screen.* Two halves.
  - **Didn't ship.** V-G2's side branches light: `refusal_agent` (28) and `submissive_agent` (2), Helen's 11-05/06
    work: the receptionist prompt, the agent that speaks first, the phone-number confirmation gate, the two-stage
    call, call-flow diagrams (commit subjects, trimmed). GIT(`git merge-base --is-ancestor 79dbabc origin/milestone4;
    echo $?`) → `1`. GIT(`git rev-list --count ^origin/milestone4 origin/refusal_agent origin/submissive_agent`) →
    `29`. Pins: the tags `refusal_agent-pre-intake-rework`, `submissive_agent-2026-11-05`. Then `main`: GIT(`git
    rev-list --count origin/main..origin/milestone4`) → `71` and the `main` flag sliding to the tip ("a
    fast-forward": a `what_is()` card, "catching a branch up by just moving its name forward, because nothing
    diverged"). Tag MEASURED.
  - **Spot a stale doc** (the one history habit kept on screen, because it feeds the M4 to-do list):
    GIT(`git blame -L 351,351 --date=short README.md`) → `4aac8dc (Claude 2026-11-12 351) … The service stays up
    until Milestone 3 is graded.` beside the RED stamp "deleted 11-26" (TEAM NOTES `docs/testing.md:166`). Rule on
    screen: "a line written before the event it describes may be stale". Two more quick examples as small cards:
    `docs/OPEN_ITEMS.md`, last touched 10-19, still lists the M2 screenshot as "to write" (`:43-44`);
    `providers/__init__.py:56` still says "Amazon Nova 2 Sonic" (C8). Chip "fix before 12-01: see E12". Tag READ IN
    CODE + MEASURED.
  - The other history commands of the first draft (explicit `--since`/`--until` with a time zone, `--follow` across
    the rename, `merge-base --is-ancestor` as a habit) and its ponder P11 moved to `exercises.md` (exercises 5 and 7).
- *Narration intent.* Not everything ships. Helen's two persona branches tried an agent that greets the caller first
  and refuses gently; they are kept as branches and tags, not merged. That is normal, and git keeps them safe. And
  one habit worth keeping before the deadline: when a document says something, check when that sentence was written.
  The README still promises a cloud service that was deleted two weeks after the line was written.
- See E12 (the README lines as an M4 to-do).

**S13 · Birth certificates and recap (~180 words, ~110 s with "Test yourself") — `s13_recap.py` · `Recap`.**
- *On screen.* First, Part 2's closing beat (~25 s): V-B `BirthCertificates`, one row per folder (born date, milestone
  badge, commit, one-line "because"), filling top to bottom while the ribbon cursor runs 10-04 → 11-26. Then the
  treemap in job colours with the lit call path; the ribbon with three stairs; the two springs as a thumbnail. Then
  "Test yourself": six questions, ~4 s each; answers in `exercises.md`.
- *Narration intent.* For every folder, one sentence: born when, in which milestone, to solve what (read two or three
  rows aloud; the rest on screen). Then the recap: three jobs; about a quarter on the call path, nearer a fifth
  running; one anatomy, four exceptions; two springs and one river; one day that set the shape; November grew the
  measuring, M4 grew the proof and the grader-visible page; git names authors, GitHub names mergers, the plan names
  owners.

## Word budget

| Scene | Words | Final (≈ s) |
| --- | --- | --- |
| S01 One in four (+ hop overlay) | 290 | 140 |
| S02 Three jobs of the code | 400 | 185 |
| S03 One folder per job (+ microservice) | 390 | 175 |
| S04 Inside retrieve | 300 | 150 |
| S04b Two more drawers: voice, evaluation | 150 | 75 |
| S05 Tests, docs, deploy | 300 | 140 |
| S06 The pipeline at a glance | 200 | 95 |
| **Part 1** | **2,030** | **≈ 960 s ≈ 16 min** |
| S07 Before this history | 210 | 95 |
| S08 Two springs, one river (+ the 10-16 bead) | 360 | 165 |
| S09 10-19 (five landmarks + scoreboard) | 360 | 185 |
| S10 November | 300 | 140 |
| S11 The M4 week | 300 | 145 |
| S12 Didn't ship; one stale line | 130 | 70 |
| S13 Birth certificates + recap + Test yourself | 180 | 110 |
| **Part 2** | **1,840** | **≈ 910 s ≈ 15 min** |
| **Total** | **3,870** | **≈ 1,870 s ≈ 31 min** |

3,870 words at 174 wpm ≈ 22.2 narration minutes; × 1.3 ≈ 28.9 min, plus five 8-second ponder timers and the
scoreboard's reading pause ≈ 30–31 min, about two to three minutes over the season plan's ~28. Conny said length is
not a concern as long as it stays intuitive; if the cut must come down, trim in the order given in "Length and parts".
The ~120 s taken out of S12 (history commands → `exercises.md`) and the six dropped ponder timers paid for S04b, the
hop overlay and the 10-16 bead.

## Ponder questions

Five timed ponders, one per ~6 minutes, matching the season plan's format ("3–5 timed pause-and-ponder questions per
episode", `SEASON2.md:163`; the first draft misquoted it as "about one per 2 minutes"). Each is answerable from what
was just shown, asks for thought rather than recall, and the answer is said right after the YELLOW timer. Labels are
kept from the first draft so cross-references stay stable; P1, P6, P7, P9, P10 and P11 were dropped (recall or
repeat questions, or E12's), and some survive as recap or exercise questions.

| # | Scene (timer) | Question (as on the card) | Answer said after the timer |
| --- | --- | --- | --- |
| P2 | end of S02 (8 s) | "`src/reranker` trains a model.\nWhich room does it go in,\nand which room does its model go in?" | The code is *measure and improve*: it runs on a laptop or as a SageMaker job, never on a call. Its output, the trained model, sits inside `retrieve` and *can* answer a caller, but only when `CAREONEX_RETRIEVE_RERANK=cross_encoder`: in the M3 cloud service and with `just serve-cross-encoder`, not in `just up`. Code and model live in different rooms. (E7) |
| P3 | after S03's lock bars (8 s) | "Why not one `uv.lock`\nfor the whole repo?" | With one shared environment, yes, chunk would carry PyTorch and every change to one service's needs would touch them all. But one lock does not force that: a uv workspace could share one lock and still install per service (`uv sync --package`). The team chose fully separate projects so each folder builds, tests and locks on its own, matching the course template's one-folder-per-container layout (`87b87f0`'s message: "one container per step, Dockerfile + uv pyproject + README + tests each", READ IN CODE git). Why not a workspace: PURPLE INFERRED, settle by asking Nadir. (E6) |
| P4 | end of S04 (8 s) | "Which files of retrieve could you\ndelete without changing\na single live call in `just up`?" | Their *code paths* never run in `just up` (defaults `baseline`, rerank `none`, no parent context). But deleting the files is harder: the experiment modules are imported at the top of `retriever.py`, and `batch_compare.py` is imported by `cli.py`, which starts the server. So only the five evaluation scripts not imported at start-up (≈ 460 lines: `batch_eval`, `evaluate`, `ranking_eval`, `expansion_eval`, `cross_encoder_latency`) could go without touching other code. INFERRED from the imports; settle by deleting on a throwaway branch and running `just test-retrieve` and `just demo`. |
| P5 | S05, on the kb-sync strip (8 s) | "kb-sync has more lines of tests\nthan lines of code. Why would\na small folder need so many?" | Every real run creates billed AWS resources and starts an ingestion job, so you cannot try it for free. Stubbed tests (botocore `Stubber`) are the only free rehearsal of each step. Conny's 11-26 tests took it from 41 % to 100 % coverage (`docs/testing.md:200`). |
| P8 | S09, after the scoreboard (8 s) | "Nova 2.5 beat Nova 2\nby 3 points out of 50,\none run each.\nIs that enough to switch?" | Not by the score alone: run 12 just showed that one run wobbles by a few points (two questions fixed, four slipped back on variance). The stronger evidence is the other line: not one Nova 2.5 reply contained a forbidden phrase ("Yes" openers, "would not qualify", "not eligible"), while those misses had survived every Nova 2 run (TEAM NOTES `docs/validation/2026-10-19-pipeline-validation.md:854-856`). Repeating both runs a few times would settle the 3 points (INFERRED). |

## Recap questions (S13 "Test yourself"; answers in exercises.md)

1. Name the three jobs of the code and one folder in each. Which job is the biggest, and roughly what share of the
   code is on the call path?
2. Open any `src/` folder: which six things do you expect, and why does each service have its own `uv.lock`? Name
   two exceptions and their reasons.
3. What does "experiment code ships behind a flag" mean in retrieve? Name the three switches and their defaults.
4. What happened on 10-19, and why is a folder rename a milestone?
5. What is a root commit? Which commit joins our two roots, and whose branch did it merge?
6. For `ci.yml`: who answers for it, who wrote it, and who pressed merge, and where does each name come from? Does
   pressing merge make someone the author?

Extra questions for `exercises.md` only (the dropped ponders, kept as recall): which pipeline step changes no data
(old P6); why does the first commit already have 7,903 lines, and which part of that answer is a guess (old P7,
answer tagged INFERRED); how much of M3's +8,468 lines runs while a caller waits (old P9); why can the same
`git log --since` print 19, 39 or 57 (old P11, exercise 5).

## Exercises (for `exercises.md`; on Conny's laptop, in a clone of `milestone4`)

All free, no AWS, nothing leaves the laptop. Run from the repo root after `git fetch --all`. Exercise 6 creates a
`.venv` inside the clone (fine on a laptop; never in the shared checkout used for this brief).

1. **Count the tiles.** Re-run the inventory:
   `git ls-files | grep -E '\.(py|js|mjs|html|css)$' | grep -v -E '(^|/)tests?/|(^|/)test_[^/]*\.py$|conftest\.py$' | xargs wc -l | tail -1`
   (expect 21,154), then the same for one folder, e.g. `… | grep '^src/retrieve/' | xargs wc -l | sort -n | tail -8`.
   Sort retrieve's files into production, experiment and evaluation by reading their first docstring line
   (`head -3 src/retrieve/careonex_retrieve/*.py`). (Free.)
2. **Open three drawers.** `ls src/chunk src/reranker src/web`. Write down which of the six anatomy items each has,
   and find the sentence in `README.md` (line 11) that explains the reranker's missing Dockerfile. Then
   `grep -c '^name = ' src/*/uv.lock` and explain the biggest number. (Free.)
3. **Flip a switch on paper.** Read `src/retrieve/careonex_retrieve/api/models.py:24-25`, `retriever.py:430-470`
   and `src/voice/careonex_voice/knowledge/retrieval.py:78-86`. Which `search_mode` does a voice lookup send, and
   which environment variable would change it? (Free. Optional, free and AWS-free: `just demo`, then
   `curl -s localhost:8080/retrieve -H 'content-type: application/json' -d '{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5, "search_mode": "feedback"}' | jq '{search_mode, n: (.passages|length)}'`
   and see what mock mode does with it; `just down` afterwards.)
4. **The two springs.** `git log --all --max-parents=0 --format='%h %ad %s' --date=short`, then
   `git log -1 --format='%h %p %an %s' 41d9ea5`, then for each parent
   `git merge-base --is-ancestor c7aa75f <parent> && echo yes`. Which parent descends from which root? (Free.)
5. **Your day, their day** (moved here from S12 command 1 and ponder P11). `TZ=America/New_York git log --all --oneline --since '2026-10-19 00:00' --until '2026-10-20 00:00' | wc -l`
   (expect 57). Then run it without `TZ=` and without the times, at two different times of day, and explain the
   difference (a date with no time means "that date, at the current clock time", in the machine's own zone; run at
   21:33 UTC it printed 19, with UTC midnights 39). Then the same for 11-26 with `--author=` set to your own git
   author name. Also: `git log --date=format:%m-%d` prints each commit's *stored* zone, `--date=format-local:` with
   `TZ=` prints New York days; compare the two for 11-11. (Free.)
6. **Measure the hot path (settles the INFERRED 20 %).**
   `uv run --directory tests/integration pytest -m integration -q -k a_voice_call_reaches_retrieve --cov=careonex_voice --cov=careonex_retrieve --cov-report=term`
   (add `--cov-report=term-missing` to see which lines did not run). This drives one faked call (the scripted
   provider, real bridge, real retrieve, Bedrock faked) and prints which share of each package ran. **Read it as an
   upper bound, per module:** coverage marks module-level lines (imports, `def` and `class` lines) as executed, and
   `retriever.py:14-22` imports every experiment module at start-up, so their `def` lines count as "run"; read the
   function bodies in the `term-missing` column instead. The fake provider replaces `nova_sonic` (so compare
   `providers/` per file, not in total), and `careonex_web` is not installed in this environment
   (`tests/integration/pyproject.toml:5-13`), so web's 835 lines are not measured at all. Compare per module with the
   lit/dim split on screen, not against the 20 % total. (Free; ≈ 1–2 min the first time while `uv` builds the
   environment; no AWS: the test fakes Bedrock.)
7. **Follow a file across the rename** (moved here from S12 command 2; `git merge-base --is-ancestor`, S12's command
   3, is exercise 4). `git log --oneline -- src/retrieve/careonex_retrieve/retriever.py | wc -l`
   (7), then with `--follow` (18), then `git log --follow --name-status --format=%h -- src/retrieve/careonex_retrieve/retriever.py | grep '^R'`.
   Do the same for `src/web/server.py` (it starts at the repo root as `server.py`). (Free.)
8. **Find a stale line yourself.** `git blame -L 349,352 --date=short README.md` and `git log -1 --format=%ad --date=short -- docs/OPEN_ITEMS.md`.
   For each, name the event the line describes and the date the line was written. Write the one-line fix you would
   propose to the team before 12-01. (Free.)
9. **Birth certificates.** Re-derive V-B's table: for each folder, `git log origin/milestone4 --full-history --diff-filter=A --reverse --format='%h %ad %s' --date=short -- services/<name> src/<name> | head -1`,
   then `git log -1 --format=%b <hash>` for the "because". Add a row for one file you wrote yourself. (Free.)

## Errata to state (kindly, with the fix)

1. **"Before git" (season plan ch.7; `history` §1.0).** The September work *was* in git, in the old
   `careonex-agents` repo; it is not in today's history. Fix: S07 says "before this history" and shows the missing
   hash. The season plan's chapter title should become "Before this history".
2. **"Nadir built the first voice client" (`history` §2, §9 item 9).** Nadir committed the first surviving commit;
   season 1's notes credit the September Nova Sonic foundation to Junyi. Fix: S07 states both, INFERRED link, G3
   settles. Update the `history` digest's who-built-what line.
3. **"≈ 5,700 lines, 27 %" (season plan; `app-retrieve-pipeline` §8).** That is the answer-a-caller production
   folders (5,971 by the same rule, 28 %), an upper bound; executed lines are nearer 20 % (INFERRED). Fix: two
   counters in S01; exercise 6 measures.
4. **"30 unmerged commits" (`history` §1.2, §7 hook 10).** 29 (28 + 2 − 1 shared). Fix: S12 shows the command.
5. **The 10-19 `git log` command (season plan "Live captures").** Without times and a zone it depends on when and
   where you run it. Fix: S09 shows the plain number (57, New York time); exercise 5 has the command with explicit
   midnights and `TZ=America/New_York`.
6. **README owner column vs git (`README.md:222-226`).** The design document and `ci.yml` are named for Nadir and
   Caroline; git shows Conny. Fix (team, before 12-01; E12): decide what to claim and make sure the named owner can
   explain it; consider "Owner / written by" columns.
7. **"The service stays up until Milestone 3 is graded" (`README.md:351`, written 11-12).** The service was deleted
   11-26 (`docs/testing.md:166`). Fix: S12's blame example; the same fix as E0's errata 1.
8. **`docs/OPEN_ITEMS.md` (last touched 10-19)** lists the M2 screenshot and the M1 wireframes as "still to write"
   (`:43-44`); both exist now. And it cites a `CLAUDE.md` that is not in the repo (`:39`). Fix: a dated "status
   11-30" line, or archive the file.
9. **"Amazon Nova 2 Sonic" in the provider table (`src/voice/careonex_voice/providers/__init__.py:56`)** while the
   default is 2.5 (season errata C8). Fix: one-word docstring change; S12 shows it as a stale-line example.
10. **"Eight containers" (season errata C7).** 9 folders → 8 images → 9 Compose services → 2 by default. Fix: S03's
    funnel.

## Costs and teardown

E2 touches no billable resource. Every on-screen command is local `git`, `wc`, `grep` or `ls`. The optional curl in
exercise 3 uses `just demo` (mock mode, no AWS). Exercise 6 runs tests with Bedrock faked. The GitHub captures (G2,
G3) use the GitHub API under Conny's own login: free. **No GOLD tags in this episode**, except the one-word reminder
in S05's `deploy/` card ("deleted 11-26 to stop its hourly cost; see E8, E10").

## Needs a live capture

All optional: E2 works without any (every number on screen is MEASURED today from the local clone). Raw output to
`references-private/` (git-ignored); only redacted copies enter `assets/`, tagged MEASURED (local git) or CAPTURED
LIVE (GitHub API) with the date. **In every git capture, author strings are rewritten to first names** (a `sed`
step, or `--format` without `%an`): each of the six git author strings (three GitHub handles, one full name in Latin letters, one
full name in Chinese characters, and "Claude") maps to Nadir, Conny, Marco, Caroline, Helen or "Claude"; keep the
`sed` script in `references-private/`, since it contains the raw strings. Never `%ae` (e-mail). Never the `Claude-Session:`
trailer lines.

| Id | Where used | Command (read-only) | Exactly what to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| L-E2-1 | S09 (number only), exercise 5 | `TZ=America/New_York git log --all --oneline --since '2026-10-19 00:00' --until '2026-10-20 00:00' \| wc -l` and the same without `TZ` and times, noting the local clock time | the two numbers (57; the other depends on the clock) and the clock time | nothing (numbers only) |
| L-E2-2 | S08 | `git log --graph --oneline --all \| head -40` and `git log --all --max-parents=0 --format='%h %ad %s' --date=short` | the two roots and the merge `41d9ea5` in the graph | commit subjects are fine; none contains an id (checked for the 40 lines at `b75a300`); rewrite author names if `%an` is used |
| L-E2-3 | S07 | `git show --stat --format='%h %ad' --date=iso c7aa75f \| tail -1`; `git log --all --reverse --format='%h %ad' --date=iso \| head -3`; `git cat-file -e e26d20e^{commit}; echo $?` | "87 files changed, 7903 insertions(+)"; the three identical timestamps; the non-zero exit | none |
| L-E2-4 | S11 | `git log origin/milestone4 --no-merges --format='%an' -- .github/workflows/ci.yml \| sort \| uniq -c` and the merge that brought it in | 1 commit, one author; who merged it | author → first name; the merge-author tally (Conny 26, "Claude" 4 of 37) stays in `references-private/` unless open question 8 clears it |
| L-E2-5 | S12 | `git blame -L 351,351 --date=short README.md` | the hash, the author "Claude", the date 2026-11-12, the sentence | the README line itself is safe (no URL on line 351); **do not widen the range to 335 or 344** (they print the deployed hostname) |
| L-E2-6 | S01 (settles the 20 %) | exercise 6 | the coverage table's two TOTAL lines and the per-module percentages for `providers/`, `knowledge/`, `retriever.py` | local paths (replace the home folder with `~`) |
| G2 | S11, open question 3 | `gh api repos/<owner>/AC215_CareOneX/pulls/3 --jq '.user.login'` (the team's GitHub repo; fill `<owner>` locally) (and the same for PR #9) | who opened the PRs that carried the "Claude" commits | the login is a GitHub handle: show it only as a first name, or only say "opened from Conny's account" |
| G3 | S07 | `gh api repos/<owner>/AC215_CareOneX/commits/e26d20e --jq '{date: .commit.author.date, msg: .commit.message, files: (.files \| length)}'` | whether GitHub still serves the old `main` tip (it sometimes keeps unreachable commits); if so, its date and subject | never print `.commit.author.email`; use `--jq` exactly as given |
| G4 (optional) | S07 | in Conny's own old clone of `careonex-agents`, if she has one: `git log --format='%h %ad %s' --date=short main \| tail -20` | the September commits and their authors | author names → first names |

**Never run for this episode:** anything against AWS (no `aws` command is needed); `git log` with `%ae`; anything
that prints the `Claude-Session:` lines; `git blame` or `sed` ranges over `README.md:330-346`,
`docker-compose.cloud.yml`, `src/retrieve/API.md:10-20` or `deploy/retrieve/README.md:10-20` (deployed hostname);
`docs/milestone2/sample-run/retrieve-output.json` (KB id).

## SOURCES (every on-screen fact)

| On-screen fact | Source (`b75a300` unless stated) | Tag |
| --- | --- | --- |
| 21,154 code lines, 12,331 test lines; per-folder sizes and file counts | `git ls-files` count (rule in the conflict table) | MEASURED |
| Test lines per folder (2,229 · 2,582 · 1,795 · 2,875 · 521 · 366 · 171 · 479 · 117 · 618 · tests/ 578) | same count | MEASURED |
| On the call path 5,971 ≈ 28 % | web 835 + voice 3,403 + retrieve production 1,733 | MEASURED (sum) / INFERRED (assignment) |
| Actually runs ≈ 4,300 ≈ 20 %; voice ≈ 65 % lit | 835 + (3,403 − 1,174) + (1,733 − ≈ 473) ≈ 4,324; sleeping files `cli.py` 92, `smoke.py` 203, `openai_realtime.py` 208, `elevenlabs.py` 182, `fake.py` 83, `text_eval.py` 100, `knowledge/corpus.py` 121, `audio.py` lines 33-43 + 65-238 (185; `audio.py:1` docstring; `src/web/server.py:306` imports only `resample_pcm16`), `cross_encoder_reranker.py` 219, `mock.py` 54, ≈ 200 experiment-branch lines in `retriever.py` | MEASURED (`wc -l`) / INFERRED (what sleeps; exercise 6 / L-E2-6 bounds it) |
| Hop overlay: WebSocket `/ws/voice`, `POST /retrieve`, voice inside the web container | `src/web/server.py:216`; `src/voice/careonex_voice/knowledge/retrieval.py:34`; `docker-compose.yml:136-140`; `src/web/pyproject.toml:16` | READ IN CODE |
| Voice bands 1,307 / 526 / 637 / 276 / 657; evaluation groups 2,587 / 2,173 / 408 / 356 / 152 / 236 | `wc -l src/voice/careonex_voice/**/*.py`, `wc -l evaluation/*.py` | MEASURED (sizes) / INFERRED (grouping, decision links) |
| Build-library clock: last snapshot 10-19 | `git log -1 -- snapshots.dvc` → `4c21749` (10-19) | MEASURED / INFERRED (last run) |
| One lookup ≈ 1.2 s vs a 1 s turn target (S02 clock) | `src/voice/careonex_voice/knowledge/retrieval.py:78-79` | READ IN CODE |
| `deploy/retrieve` holds two more Dockerfiles; CI builds from Compose | `ls deploy/retrieve`; `.github/workflows/ci.yml:184-192` | MEASURED; READ IN CODE |
| `15fabb6` body (retrieve experiments, chunker v4, extractor v5, voice intake, evaluation fixtures) | `git log -1 --format=%b 15fabb6` | READ IN CODE git |
| Services most likely from Nadir's `data-retrieval` branch (Oct 3–10) | `explainer_videos/videos/careonex-e1-big-picture/script.md:55` | TEAM NOTES (video) / INFERRED (link) |
| Birth certificates (born date, commit, because) | `git log origin/milestone4 --full-history --diff-filter=A --reverse -- <path>`; each commit's subject/body | MEASURED; READ IN CODE git |
| Nova 2.5 switch inside the logo commit | `git log -1 --format=%s a86e1ec`; `git show --stat a86e1ec` (`providers/nova_sonic/config.py`, 6 lines); `git log --all -S'nova-2-5-sonic'` | READ IN CODE git |
| Run 12: two fixed, four regressed on variance; no forbidden phrase in Nova 2.5 replies | `docs/validation/2026-10-19-pipeline-validation.md:724-735, 854-856` | TEAM NOTES |
| M4 deliverables visible to a grader | `SEASON2.md` "Start here" item 3 (`app-web` §2) | TEAM NOTES |
| Three jobs 3,118 / 5,971 / 11,057 / 1,008 | sums of the inventory | MEASURED (sum) / INFERRED (assignment) |
| `evaluation/retrieval_eval.py` 1,841 lines | `wc -l` | MEASURED |
| `just run`: six steps, one at a time, stop at first failure | `justfile:37-46` | READ IN CODE |
| "The app is the default … retrieve + web and nothing else" | `docker-compose.yml:1-3` | READ IN CODE |
| `src/chunk` Dockerfile, pyproject | `src/chunk/Dockerfile:1-14`; `src/chunk/pyproject.toml:1-11` | READ IN CODE |
| `uv.lock` sizes (841 lines; ≈ 16–98 packages per service) | `wc -l`; `grep -c '^name = '` per lock | MEASURED |
| Chunk experiment 555 lines (`experiment.py` 211, `hierarchical.py` 157, `legacy_chunker.py` 187), not run by `just run` | `wc -l`; `src/chunk/README.md` (last section) | MEASURED; TEAM NOTES |
| "Every service is a folder under `src/` with its own …" | `docs/milestone4/design.md:660-662` | TEAM NOTES |
| Reranker has no Dockerfile; trains in AWS's PyTorch image | `README.md:11`; `ls src/reranker` | READ IN CODE; MEASURED |
| `web` depends on `voice` by path; built from `src/` | `src/web/pyproject.toml:16`; `docker-compose.yml:138` | READ IN CODE |
| `data` and `ingest` share one image; 8 images, 9 services | `docker-compose.yml:31, 39, 50, 61, 73, 84, 96, 117, 140` | READ IN CODE |
| 2 services by default | `docker compose config --services` (E0 brief) | MEASURED |
| `just test-chunk` = `uv run --directory src/chunk pytest -q` | `justfile:131-133` | READ IN CODE |
| retrieve 1,733 / 863 / 559 and the file lists | `wc -l src/retrieve/careonex_retrieve/**/*.py`; `app-retrieve-pipeline` §2 | MEASURED; classification INFERRED |
| `search_mode` literal and `include_parent_context` default | `src/retrieve/careonex_retrieve/api/models.py:24-25` | READ IN CODE |
| Default search mode `baseline` in retrieve | `src/retrieve/careonex_retrieve/retriever.py:430-432` | READ IN CODE |
| `intent` asks Nova Lite | `retriever.py:445-452` | READ IN CODE |
| Voice sends `baseline`; the 1.2 s vs 1 s comment | `src/voice/careonex_voice/knowledge/retrieval.py:78-86` | READ IN CODE |
| Rerank default `none` | `src/retrieve/careonex_retrieve/rerank.py:26-28` | READ IN CODE |
| Parent context 400 unless staging KB | `src/retrieve/careonex_retrieve/app.py:147-150` | READ IN CODE |
| Experiment modules imported at start-up | `retriever.py:14-22`; `cli.py:14-20`; Dockerfile `ENTRYPOINT ["careonex-retrieve"]`, `CMD ["serve"]` (`src/retrieve/Dockerfile:21-22`) | READ IN CODE |
| `feedback` was the default on 10-10 → `baseline` on 10-16 | season 1 E0 S10 (`video-conventions` §c.1); `git b3f5baa` | TEAM NOTES (video); READ IN CODE git |
| Three test folders; integration installs five services by path | `tests/integration/pyproject.toml:5-21`; `ls tests/*` | READ IN CODE |
| `evaluation/tests` run in retrieve's environment | `justfile:159-161` | READ IN CODE |
| kb-sync 41 % → 100 % coverage; 47 tests | `docs/testing.md:200` (41 % → 100 %); `docs/milestone4/ci/README.md:16` (47 tests, 100 %); `git 76fec1b`, `4262791` | TEAM NOTES; READ IN CODE git |
| justfile 186 lines, 39 recipes; Compose files 163/28/22/14; `ruff.toml` 13; `ci.yml` 261 | `wc -l`; recipe count | MEASURED |
| `ci.yml` replaced `tests.yml` (36 lines) | `git show --stat efe1057` | READ IN CODE git |
| `snapshots.dvc`: 5,114 files, 152,816,156 bytes | `snapshots.dvc:3-5` | READ IN CODE |
| `deploy/` contents; runbook 442 lines | `ls deploy/*`; `wc -l` | MEASURED |
| ECS service deleted 11-26 | `docs/testing.md:166` | TEAM NOTES |
| `docs/` folders and the 10 top-level `.md` notes; `design.md` is `docs/milestone4/design.md`; validation report 873 lines; `decisions/` 2 files | `ls docs …`; `wc -l` | MEASURED |
| The one "code" file in `docs/` is the saved JACC page | `docs/milestone2/sample-run/input-nj_doas_jacc.html` (982 lines) | MEASURED |
| design.md §8 layer table | `docs/milestone4/design.md:664-671` | TEAM NOTES |
| Course-template mapping | `README.md:41-52` | READ IN CODE |
| Pipeline: prefixes, sidecar < 1 KB, `config/knowledge-base.json` read by retrieve | `src/chunk/README.md`; `src/kb-sync/README.md`; `src/retrieve/careonex_retrieve/config.py:36-46` | TEAM NOTES; READ IN CODE |
| 25 catalog sources | `wc -l src/data/catalog/ragfile_list.csv` − 1 | MEASURED |
| data 776 and kb-sync 330 unchanged at M2, M3, M4 tips | `git ls-tree` + `git cat-file` at `f2b9f1e`, `3fbe08a`, `b75a300` | MEASURED |
| Account done 09-29; Nova 2 Sonic only; "four teammates" | `TEAM_SETUP.md:5, 7` | TEAM NOTES |
| Old repo `careonex-agents`; `main` Sep 17–29 (Junyi's Nova Sonic foundation, Nadir's AWS setup); `feat/prompt-tuning` (Junyi, Sep 28–Oct 2) | `explainer_videos/videos/careonex-e1-big-picture/script.md:54-58`; `explainer_videos/videos/careonex-series/SERIES.md:3-4` | TEAM NOTES (video) |
| Repo renamed to AC215_CareOneX on 10-19 | `git 57575f1` message | READ IN CODE git |
| `e26d20e`, `92a2bf0` absent; `d96a4ad`, `eff4a96` present | `git cat-file -e <hash>^{commit}` | MEASURED |
| First surviving commit: 87 files, +7,903; 3,222 code lines | `git show --stat c7aa75f`; count at `c7aa75f` | MEASURED |
| `nova_sonic/` sizes; README links AWS's Nova 2 Sonic console-python sample | `git show c7aa75f:nova_sonic/*.py \| wc -l`; `git show c7aa75f:README.md` line 3 | READ IN CODE git |
| Three commits share 2026-10-04 04:59:39 −0400 | `git log --all --reverse --format='%h %ad' --date=iso \| head -3` | MEASURED; "one batch" INFERRED |
| M1 voice-agent flow (Nadir, 10-09) | `docs/milestone4/wireframes/README.md:5` | TEAM NOTES |
| Two roots `c7aa75f`, `bd8d8ce` | `git log --all --max-parents=0` | MEASURED |
| `bd8d8ce`: 232 files, +48,629, includes `snapshots.dvc` | `git show --stat bd8d8ce` | MEASURED |
| `41d9ea5`: parents `4c21749` + `dc049ad`, Nadir, 10-19 20:13 ET; first commit with both roots | `git log -1 --format='%h %p %an %ad' 41d9ea5`; `git merge-base --is-ancestor` per parent | MEASURED |
| Why `main` was restarted | none in repo | INFERRED (ask Nadir) |
| 57 commits on 10-19 (ET); 54 non-merge, most of them Nadir's; 39 (UTC midnights); 19 (no times, run 21:33 UTC) | `git log` variants (exercise 5) | MEASURED |
| Times of the 10-19 landmarks | `git log --all --format='%h %ad %s' --date=iso` for each hash | READ IN CODE git |
| `87b87f0` message ("Milestone 2 layout … one container per step, Dockerfile + uv pyproject + README + tests each") | `git log -1 87b87f0` | READ IN CODE git |
| Validation scoreboard 9/11 … 45/50 vs 42/50 | `docs/validation/2026-10-19-pipeline-validation.md:279-281, 511, 545, 565, 604, 631, 682, 724, 784, 851-852` | TEAM NOTES |
| Run 14 at 2026-10-20 01:56 UTC; spelled-out numbers | same file `:838, 843-847` | TEAM NOTES |
| Nova 2.5 default; "since 2026-10-20" comment | `src/voice/careonex_voice/providers/nova_sonic/config.py:6-8`; `git a86e1ec` (10-19 22:13 ET) | READ IN CODE |
| `milestone2` tip `f2b9f1e` (10-20, Caroline) | `git log -1 origin/milestone2` | MEASURED |
| Swimlane presence per person per day; team totals per day (ET; 11-11 = 38) | `TZ=America/New_York git log --all --no-merges --format='%ad\|%an' --date=format-local:'%m-%d'` | MEASURED |
| 11-04 SageMaker permission; 11-06 reranker trainer, eval toolkit; 11-11 landmarks incl. training-run (`584bd41`, 11-11 19:20 ET); 11-12 `milestone3` tip | `git e8863d1`, `c132bdf`, `176c0fe`, `87fd0ac`, `d7ce161`, `dd459dd`, `5eba552`, `9ff2c97`, `8f742a8`, PRs #5–#7, `584bd41`, `3fbe08a` | READ IN CODE git |
| Growth 12,155 → 20,623 → 21,154; tests 5,801 → 10,742 → 12,331; per-folder table | count at each tip | MEASURED |
| M4 landmarks 11-19 → 11-28 | `git log origin/milestone4 --since 2026-11-19` | READ IN CODE git |
| `PROVIDERS` table; `fake` entry added 11-23 by Conny | `src/voice/careonex_voice/providers/__init__.py:53-63`; `git log -L62,63:…` → `eacd413` | READ IN CODE; MEASURED |
| `ci.yml`: plan owner (one row only) | `docs/milestone4/team-tasks/README.md:71-75` | TEAM NOTES |
| `ci.yml`: git author, one commit `efe1057`; who merged it | `git log origin/milestone4 --no-merges --format=%an -- .github/workflows/ci.yml` | MEASURED |
| 34 "Claude"-authored commits (33 on `milestone4`), 30 non-merge (29); 4 merges on `milestone4` | `git log --all --author=Claude --format=%h \| wc -l`; same with `--no-merges`; `git log origin/milestone4 --merges --author=Claude` | MEASURED |
| Team level: 136 of 225 non-merge commits authored "Claude" or with a `Co-Authored-By: Claude` trailer | `git log --all --no-merges -i --grep='Co-Authored-By: Claude' --format=%h \| wc -l`; `git log --all --no-merges --format=%h \| wc -l` | MEASURED (per-person ratios kept in `references-private/` only) |
| Helen's unmerged: 28 + 2, 29 unique; tags | `git rev-list --count …`; `git merge-base --is-ancestor 79dbabc origin/milestone4`; `git tag -l` | MEASURED |
| `main` = `71f2ec0`, ancestor of `milestone4`, 71 behind | `git merge-base --is-ancestor`; `git rev-list --count origin/main..origin/milestone4` | MEASURED |
| `retriever.py` 7 commits without `--follow`, 18 with; `R100 services/… → src/…` | `git log [--follow] -- src/retrieve/careonex_retrieve/retriever.py` | MEASURED |
| README:351 written 11-12 by "Claude" | `git blame -L 351,351 README.md` | MEASURED |
| `docs/OPEN_ITEMS.md` last touched 10-19; stale items | `git log -1 -- docs/OPEN_ITEMS.md`; `docs/OPEN_ITEMS.md:39-44` | MEASURED; READ IN CODE |
| "Amazon Nova 2 Sonic" in the provider table | `src/voice/careonex_voice/providers/__init__.py:56` | READ IN CODE |

## Glossary (new terms, one intuitive sentence each)

- **Hot path**: the code that runs while a caller is waiting; the part where a slow line is felt.
- **Offline / one-shot**: code that runs when a person starts it, does its job once, and stops.
- **Three jobs**: build the library, answer a caller, measure and improve; three rooms with three clocks.
- **Service folder**: one folder under `src/` that is its own small project: needs, lock, recipe, tests, code.
- **`pyproject.toml`**: the folder's shopping list: which packages it needs and which command it installs.
- **`uv.lock`**: the receipt: the exact version of every package, so every machine installs the same thing.
- **Dockerfile**: the recipe that turns a folder into a sealed, runnable box (E6 opens it).
- **Image vs container vs Compose service**: the frozen box; a running copy of it; a named slot in the Compose file
  that says how to run it.
- **Compose profile**: a label that keeps a service out of plain `docker compose up` until you ask for it.
- **Feature flag / switch**: a setting with a safe default that turns an experimental path on for one request or one
  run.
- **Experiment code that ships**: code that lives in the product and loads with it, but only runs when its switch is
  flipped.
- **Coverage**: the share of lines a test run actually executed; a way to *measure* which code ran.
- **Course template**: the folder layout the course expects (`src/api-service`, …); ours maps onto it.
- **Commit**: a saved snapshot of the whole repo with a message, an author and a date.
- **Parent**: the commit a commit was made on top of; following parents walks back through history.
- **Root commit**: a commit with no parent, where a line of history begins; we have two.
- **Merge commit**: a commit with two parents, where two lines of history join.
- **Branch tip / flag**: the newest commit a branch name points to; the graded copy is the tip of `milestone4`.
- **Fast-forward**: catching a branch up by just moving its name forward, because nothing diverged.
- **Author vs committer vs merger**: who wrote the change, who saved it into git, who pressed "merge" on GitHub.
- **`Co-Authored-By` trailer**: a line at the end of a commit message crediting a second author, here the AI agent.
- **Owner (in a plan)**: the person who answers for a deliverable, whoever typed it.
- **`--follow`**: tells `git log` to keep following one file when it was renamed or moved.
- **`git merge-base --is-ancestor A B`**: asks "is commit A already inside B?"; the answer is the exit code.
- **`git blame`**: shows, for each line of a file, the commit and date that last wrote it.
- **Stale doc**: a sentence that was true when written and became false after an event it did not see.
- **Validation run**: one pass of the caller-style test questions through the whole voice-and-search chain, scored.
- **Bridge**: `src/web/server.py`: turns the browser's WebSocket into calls to the voice library (S01 card).
- **Smoke test**: a one-call check that the real Nova answers at all (`smoke.py`, the `voice-smoke` image; S01 card).
- **Microservice**: a separately running program with its own API; we run two (retrieve, web with voice inside) plus
  one-shot pipeline jobs (S03 card).
- **EMF metrics**: metrics written as structured log lines that CloudWatch turns into graphs (S10 card; E10).
- **Variance (of a run)**: how much a score moves between two runs of the same thing; a voice model words its answers
  differently each time (S09).

## Misconceptions to address

1. *"Most of our code is the app."* About a quarter is on the call path, nearer a fifth actually runs; half the code
   measures and improves (S01, S02).
2. *"Evaluation code is a side project."* It is the biggest folder and the reason each default was chosen (S01, S02,
   S04b).
3. *"A folder under `src/` is a microservice that runs."* Nine folders, eight images, nine Compose services, two
   running by default; the voice agent is a library inside `web` (S01's hop overlay first, then S03's funnel and
   microservice card).
4. *"Experiment code is dead code; delete it."* It ships behind switches with safe defaults, is loaded at start-up,
   and is what the evaluation compares against; deleting it means editing imports (S04, P4).
5. *"`deploy/` means the app is deployed."* It is M3's recipe; the service was deleted 11-26 (S05).
6. *"The first commit is where the project began."* It is the earliest page that was kept; September's work lived in
   an older history (S07).
7. *"A repo has one beginning."* Ours has two root commits joined by one merge (S08).
8. *"A layout change is housekeeping, not progress."* The 10-19 layout set the anatomy every later file depends on and
   matched the template the course grades against (S09).
9. *"A falling score means a bad change"* (and its twin, *"a higher score means a better model"*). One run of a
   voice model wobbles by a few points: run 12 fixed two questions and lost four to variance and exact-word checks.
   So a 3-point win from one run each needs other evidence (the forbidden phrases) or repeated runs (S09, P8).
10. *"Git says who built it."* Git says who committed; GitHub says who merged; the plan says who answers; an agent
    co-wrote most commits (S11).
11. *"`main` is the latest code."* For grading it is `milestone4`; `main` is 71 commits behind (S12).
12. *"`git log --since 2026-10-19` means the whole of 10-19."* It means from 10-19 at the current clock time, in your
    time zone (exercise 5; not on screen).

## Things never to do (on screen)

Series rules (season plan "Never on screen"): no 12-digit account number, SSO portal URL, deployed hostname, KB or
data-source id, key or secret value, e-mail address, bucket name with the real account id, ECR URI with the real
account id, SNS subscription, production resource name, console screenshot, or CareOneX logo (until the team agrees).
No hand-typed output: every terminal line is a capture or a quoted repo file. No commit hash read aloud.

Episode-specific:
- **Author strings**: always first names. Never `%ae`; never show the raw author string of Helen's commits (it is a
  full personal name); never show GitHub handles unless Conny decides otherwise (open question 3).
- **Never show the `Claude-Session:` trailer lines** or any link from them (private session links). Saying "these
  commits carry a session trailer" in words is fine.
- **Never widen a `README.md` code panel or `git blame` over lines 330–346**, or show `docker-compose.cloud.yml`,
  `src/retrieve/API.md:10-20`, `deploy/retrieve/README.md:10-20`: they print the deployed hostname.
- Never show `docs/milestone2/sample-run/retrieve-output.json` (KB id on line 3) or the saved JACC HTML page's
  contents (it is a third-party page; its size is enough).
- **No per-person scorecard** (privacy review): no per-person commit counts, no per-person agent ratios, no
  per-workstream plan-vs-git matrix, no "last commit" dates per person, unless open question 8 records each named
  teammate's consent. Team totals and one neutral example (`ci.yml`) are fine. The real GitHub owner handle of the
  repos stays out of this brief and the video (`<owner>/…`).
- Never show `src/web/README.md:9` (a teammate's full name) or `docs/milestone3/training-run.md:24` (a W&B URL with a
  personal account name).
- Never show the persona branches' prompt texts in full (draft wording by a teammate who did not ship it); subjects
  only, trimmed.
- Don't say "before git" (say "before this history"), "Nadir wrote the first voice client" (say "committed"), "27 %
  runs" (say "about a quarter is on the path; nearer a fifth runs"), "30 unmerged", or "the CI was built by
  Caroline" (say what the plan says and what git says, side by side).
- Never use RED for a person or a plan-vs-git mismatch.

## Notes for script and scene authors

- **Ribbon discipline.** Part 1's cursor stays at 11-30; Part 2's walks forward scene by scene (S07 09-29 → 10-04;
  S08 10-04 → 10-19; S09 the 24 hours of 10-19 in ET; S10 10-20 → 11-12; S11 11-19 → 11-28; S12 back to 11-30).
- **Times**: on screen every time is ET with a small "ET" suffix, except the validation runs, which are logged in UTC
  and labelled "UTC" (one sentence in S09 says why the Nova 2.5 date has two answers).
- **Numbers aloud**: "twenty-one thousand" once, then "about twenty-one thousand"; percentages as "about a quarter",
  "about half"; hashes never; commit counts as words.
- **Authorship framing** ("you shipped this") appears exactly twice: S07 (the September foundation, phrased as
  "season one's notes say it was yours") and S11 (the provider table → mock mode). Everything else is neutral. The
  `ci.yml` three-names example is narrated as a fact to prepare for, never as a fault.
- **Terms before use**: every `what_is()` card lands at the term's first use (bridge and smoke test in S01; image,
  container, Compose service, profile and microservice in S03; coverage in S05; EMF in S10; fast-forward in S12).
  Never say "port" for moving Marco's branch (E1 taught "port" as a numbered door).
- **Code panels**: ≤ 12 lines, trimmed with `…`, path and line numbers in the header, monospace; long commit
  subjects trimmed at ~70 characters.
- **Reuse** from the kit: `laptop()`, `terminal()`, `source_tag()`, `what_is()` (glossary cards for root commit,
  merge, lock, profile, and the cards listed under "Terms before use"), the E0 treemap and ribbon classes; new classes
  `ServiceDrawer`, `Switchboard`, `SwimlaneRibbon`, `TwoSprings`, `GrowthStairs`, `ThreeNames`, `BirthCertificates`
  go into the season toolkit PR, not into scene files.
- **`live:` block** (refresh before the final render): did the team change `README.md:222-226` (owner column) or
  line 351 before 12-01? (S11, S12 wording) · is `main` still at `71f2ec0`? (S12) · did any persona branch get
  merged? (S12) · re-run the inventory on the final M4 hash (S01; any change → update all numbers) · G2/G3 results.

## Open questions (for Conny, asked once, together)

1. **Ponder density.** Settled in this revision: five (P2, P3, P4, P5, P8), matching the season plan's "3–5 per
   episode" (`SEASON2.md:163`). Ask only whether Conny wants any dropped one back as a recap question on screen.
2. **The September story.** Do you have a local clone of `careonex-agents` from before 10-04, or memories to confirm
   that the September Nova Sonic foundation in season 1's notes is what became `nova_sonic/` in `c7aa75f`? If yes,
   S07's INFERRED tag can become TEAM NOTES (your notes) or MEASURED (your clone, capture G4).
3. **How visible is the agent?** Options: (a) say nothing beyond the "Claude" author name; (b) one neutral
   team-level sentence in S11 that most commits were co-written with an AI coding agent (136 of 225), no per-person
   numbers. Recommendation: (b): it explains the "Claude" lane honestly and the TF may ask. (The first draft's
   option (c), a per-person row, is withdrawn: see open question 8.)
   Also: may G2's result (the GitHub login that opened PR #3) be shown as "Conny", or not at all?
4. **The plan-vs-git check.** E2 now shows only the `ci.yml` three-names example. The full per-workstream check
   belongs to a private team note or E12; whether it is ever on camera depends on open question 8.
5. **Helen's persona branches.** Mention by name and content (recommended: they show real design thinking that did
   not ship), or only as "two experimental branches"? Ask Helen.
6. **"All four teammates" on 09-29** (`TEAM_SETUP.md:5`) while the team has five people. Leave it unsaid (recommended;
   E5 owns the account story), or ask Nadir and add one sentence.
7. **Season plan wording.** Update the plan's E2 chapter 7 title to "Before this history", its hook number to "about
   one in four on the path, nearer one in five running", and its "Live captures" command to the explicit-time form.
   Also E0 ch.5 ("about a quarter on the live-call path") → "about a quarter on the path, fewer actually run", since
   E2's S01 now opens by quoting it; and the E2 coverage-matrix cell for microservices stays ● (S03 now defines it).
8. **Consent before any per-person number (new, from the privacy review).** The video repository is public. Before
   any per-person figure appears on screen or in a published file (commit counts per person or per day, agent
   co-author ratios, last-commit dates, plan owner vs git author per workstream, merge tallies per person), ask
   **each named teammate** (Nadir, Helen, Marco, Caroline, and Conny for her own) and record the answer. Until then
   the public render uses presence dots, team totals and the single `ci.yml` example.
