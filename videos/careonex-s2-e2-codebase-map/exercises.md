# S2 E2 · 21,154 lines: test yourself and exercises

The video's "Test yourself" card (S14) says the answers are here. Every answer rests on the facts in `BRIEF.md`
(conflict table, SOURCES), measured on branch `milestone4` at `b75a300` (2026-11-28). Answers tagged
**INFERRED** are our reading, with the way to settle them.

## Test yourself: answers

1. **Three jobs, one folder each, the biggest, the call path.**
   *Build the library* (15 %, 3,118 lines): `src/data` (with `ingest`), `src/extract`, `src/chunk`, `src/validate`,
   `src/kb-sync`. *Answer a caller* (28 %, 5,971 lines): `src/web`, `src/voice`, and retrieve's production slice.
   *Measure and improve* (52 %, 11,057 lines): `evaluation/`, `src/reranker`, retrieve's experiments and
   evaluators, chunk's experiment. Measure and improve is the biggest, about half. On the call path: about 28 %
   of the code (≈ one line in four, MEASURED sum); the lines that actually run in one call are nearer 20 %
   (≈ one in five, **INFERRED**; exercise 6 measures it). The other 5 % is the saved docs page and root config.
2. **The six things in a `src/` folder, the own `uv.lock`, two exceptions.**
   `Dockerfile`, `pyproject.toml`, `uv.lock`, `README.md`, `tests/`, and the package `careonex_<name>/`
   (`docs/milestone4/design.md:660-662`). Each service has its own lock so it installs, tests and builds on its
   own, with exactly the versions it needs: one shared environment would make `chunk` carry PyTorch, and every
   change to one step's needs would touch them all. (A uv workspace could share one lock and still install per
   service; the team chose fully separate projects, matching the course template's one container per step. Why
   not a workspace is **INFERRED**: ask Nadir.) Exceptions (any two): `reranker` has no Dockerfile (training runs
   in AWS's PyTorch image on SageMaker, and the model ships inside the retrieve image, `README.md:11`); `web` has
   no package folder (a server file and a static page, built from the whole `src/` folder so it can copy the voice
   library in); `data` is one image but two Compose services, `data` and `ingest`; `voice`'s own image only runs
   the smoke test (the live agent is imported by `web`).
3. **"Experiment code ships behind a flag" in retrieve, three switches, defaults.**
   The experiment modules (feedback expansion, query expansion, parent selection, parent context: 863 lines, 27 %
   of retrieve) are part of the production image and are imported at the top of `retriever.py`, so they load every
   time the service starts, but their code paths run only when a request or the environment turns them on. The
   switches: `search_mode` (`baseline` · `expanded` · `intent` · `feedback`), default **baseline**;
   `CAREONEX_RETRIEVE_RERANK` (`none` · `lexical` · `titan` · `cross_encoder`), default **none**;
   `include_parent_context`, default **false** (true is refused unless the request goes to the staging Knowledge
   Base). `api/models.py:24-25`.
4. **What happened on 10-19, and why a rename is a milestone.**
   In New York time, 57 commits in one day. Landmarks: 00:11 a new `main` with no parent (`bd8d8ce`, 232 files,
   +48,629 lines) and 00:13 the validation harness; 00:52 the validate step between chunk and kb-sync; 20:13 the
   merge that joined the two histories (`41d9ea5`); 20:51 `services/` became `src/` as in the course template
   (`87b87f0`); the same evening the browser page (later `src/web`) and the first CI file; 22:13 ET Nova 2.5
   Sonic became the default (validation run 14: 45/50 against Nova 2's 42/50 rescored). The rename is a milestone
   because the shape is a promise: every service folder has the same six parts, a teaching fellow finds the API
   service where the template says, and every later file (Dockerfiles, Compose, CI) points at these paths.
5. **Root commit; the commit that joins our two roots; whose branch.**
   A root commit has no parent. Ours has two roots: `c7aa75f` (10-04) and `bd8d8ce` (10-19). The merge commit
   `41d9ea5` (Nadir, 10-19 20:13 ET) joins them: its two parents are `4c21749`, the tip of the new `main`, and
   `dc049ad`, the tip of Conny's voice branch `feat/voice-providers-rag-toggle`. It is the first commit with both
   roots in its past.
6. **`ci.yml`: three names and where each comes from.**
   *Who answers for it*: the workstream owner named in the plan, `docs/milestone4/team-tasks/README.md:71-75`.
   *Who wrote it*: the git author of its one commit, `efe1057` (`git log --no-merges --format=%an --
   .github/workflows/ci.yml`). *Who pressed merge*: the author of the merge commit that brought it in, which
   GitHub records. In our repository those are not all the same person; run the commands to see the names. No:
   pressing merge does not make someone the author. Author, committer and merger are three different roles; the
   team's answer is that the named owner can explain the file, and so can the person who wrote it (more in E12).

### Extra questions (the ponders dropped from the video)

7. **Which pipeline step changes no data?** `validate`: it reads `chunks/`, writes only a report, warns, and
   changes nothing.
8. **Why does the first commit already have 7,903 lines, and which part of the answer is a guess?** MEASURED:
   `c7aa75f` has 87 files and 7,903 insertions (about 3,222 lines of code), and three commits share the very same
   second (2026-10-04 04:59:39 −0400), so they were most likely recreated in one batch, not typed live. The
   September work lived in the older repository `<owner>/careonex-agents`, and its `main` tip is not in today's
   history (`git cat-file -e e26d20e^{commit}` fails). **INFERRED**: the six services came from Nadir's early-October
   branch and the `nova_sonic/` voice client from September's `main`; settle with the GitHub captures G3/G4 or by
   asking Nadir.
9. **How much of Milestone 3's +8,468 lines runs while a caller waits?** Almost none. Evaluation grew by +4,593 and
   the reranker arrived with +3,159, both measure and improve and never on a call. Retrieve grew by +687 (serving
   the trained model behind a key, `/rerank`, timing metrics) and voice by +29. So at most about 700 lines touch the
   call path, and the cross-encoder part of them runs only when `CAREONEX_RETRIEVE_RERANK=cross_encoder` (the M3
   cloud service), not in `just up`.
10. **Why can the same `git log --since` print 19, 39 or 57?** A date with no time means "that date at the
    current clock time", in the machine's own time zone. Run at 21:33 UTC without times it printed 19; with
    explicit midnights in UTC, 39; with explicit midnights in New York time (the team's), 57. See exercise 5.

## Exercises (on your laptop, in a clone of `milestone4`)

All free, no AWS, nothing leaves the laptop. Run from the repo root after `git fetch --all`. Exercise 6 creates a
`.venv` inside the clone.

1. **Count the tiles.** Re-run the inventory:
   `git ls-files | grep -E '\.(py|js|mjs|html|css)$' | grep -v -E '(^|/)tests?/|(^|/)test_[^/]*\.py$|conftest\.py$' | xargs wc -l | tail -1`
   (expect 21,154), then the same for one folder, e.g. `… | grep '^src/retrieve/' | xargs wc -l | sort -n | tail -8`.
   Sort retrieve's files into production, experiment and evaluation by reading their first docstring line
   (`head -3 src/retrieve/careonex_retrieve/*.py`). *Expect about 1,733 / 863 / 559.*
2. **Open three drawers.** `ls src/chunk src/reranker src/web`. Write down which of the six anatomy items each has,
   and find the sentence in `README.md` (line 11) that explains the reranker's missing Dockerfile. Then
   `grep -c '^name = ' src/*/uv.lock` and explain the biggest number. *Expect: chunk has all six; reranker has no
   Dockerfile; web has no package folder. The biggest lock is the reranker's (≈ 98 packages), because it carries
   PyTorch.*
3. **Flip a switch on paper.** Read `src/retrieve/careonex_retrieve/api/models.py:24-25`, `retriever.py:430-470`
   and `src/voice/careonex_voice/knowledge/retrieval.py:78-86`. Which `search_mode` does a voice lookup send, and
   which environment variable would change it? *Answer: `baseline`; `CAREONEX_VOICE_SEARCH_MODE=feedback` opts in
   to feedback expansion.* (Optional, free and AWS-free: `just demo`, then
   `curl -s localhost:8080/retrieve -H 'content-type: application/json' -d '{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5, "search_mode": "feedback"}' | jq '{search_mode, n: (.passages|length)}'`
   and see what mock mode does with it; `just down` afterwards.)
4. **The two springs.** `git log --all --max-parents=0 --format='%h %ad %s' --date=short`, then
   `git log -1 --format='%h %p %s' 41d9ea5`, then for each parent
   `git merge-base --is-ancestor c7aa75f <parent> && echo yes`. Which parent descends from which root? *Answer:
   `dc049ad` (the voice branch) descends from `c7aa75f`; `4c21749` (the new main) from `bd8d8ce`.*
5. **Your day, their day.** `TZ=America/New_York git log --all --oneline --since '2026-10-19 00:00' --until '2026-10-20 00:00' | wc -l`
   (expect 57). Then run it without `TZ=` and without the times, at two different times of day, and explain the
   difference (see extra question 10). Then the same for 11-26 with `--author=` set to your own git author name.
   Also: `git log --date=format:%m-%d` prints each commit's *stored* zone, `--date=format-local:` with `TZ=`
   prints New York days; compare the two for 11-11.
6. **Measure the hot path (settles the INFERRED 20 %).**
   `uv run --directory tests/integration pytest -m integration -q -k a_voice_call_reaches_retrieve --cov=careonex_voice --cov=careonex_retrieve --cov-report=term`
   (add `--cov-report=term-missing` to see which lines did not run). This drives one faked call (the scripted
   provider, real bridge, real retrieve, Bedrock faked) and prints which share of each package ran. **Read it as an
   upper bound, per module:** coverage marks module-level lines (imports, `def` and `class` lines) as executed, and
   `retriever.py:14-22` imports every experiment module at start-up, so their `def` lines count as "run"; read the
   function bodies in the `term-missing` column instead. The fake provider replaces `nova_sonic` (so compare
   `providers/` per file, not in total), and `careonex_web` is not installed in this environment, so web's 835
   lines are not measured at all. Compare per module with the lit/dim split in S01, not against the 20 % total.
   (≈ 1–2 min the first time while `uv` builds the environment.)
7. **Follow a file across the rename.** `git log --oneline -- src/retrieve/careonex_retrieve/retriever.py | wc -l`
   (7), then with `--follow` (18), then `git log --follow --name-status --format=%h -- src/retrieve/careonex_retrieve/retriever.py | grep '^R'`.
   Do the same for `src/web/server.py` (it starts at the repo root as `server.py`).
8. **Find a stale line yourself.** `git blame -L 351,351 --date=short README.md` and
   `git log -1 --format=%ad --date=short -- docs/OPEN_ITEMS.md`. For each, name the event the line describes and the
   date the line was written. Write the one-line fix you would propose to the team. *Expect: README line 351
   (written 11-12) says the service stays up until Milestone 3 is graded, but it was deleted on 11-26;
   `docs/OPEN_ITEMS.md` (last touched 10-19) still lists the M2 screenshot and M1 wireframes as "to write".*
   Keep the blame range at or after line 349: lines 330–346 print the deployed hostname.
9. **Birth certificates.** Re-derive S14's table: for each folder,
   `git log origin/milestone4 --full-history --diff-filter=A --reverse --format='%h %ad %s' --date=short -- services/<name> src/<name> | head -1`,
   then `git log -1 --format=%b <hash>` for the "because". Add a row for one file you wrote yourself.

Privacy when you share results: rewrite author names to first names, never print e-mail addresses (`%ae`) or the
`Claude-Session:` trailer lines, and keep account ids, hostnames and Knowledge Base ids out.
