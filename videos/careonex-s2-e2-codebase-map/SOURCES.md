# SOURCES · CareOneX S2 E2 (codebase map and history)

Every number, path and date on screen in this episode comes from the team repository
`<owner>/AC215_CareOneX` at `milestone4@b75a300` (2026-11-28) unless a row says otherwise. The table
below is condensed from the fact-checked `BRIEF.md` ("SOURCES" section). The scene numbers in the
brief are one lower from S05 onward: the brief's S04b is `s05_drawers.py` here, and its S05–S13 are `s06`–`s14`.

Evidence tags used on screen:

- **MEASURED**: counted with a local read-only command (`git ls-files`, `wc -l`, `git log`, `git rev-list`).
- **READ IN CODE**: read in the file and line given (or in a commit message: "READ IN CODE git").
- **TEAM NOTES**: written by the team in a doc in the repo (or in an earlier explainer: "TEAM NOTES (video)").
- **INFERRED**: our reading of the evidence, not stated anywhere; each one says what would settle it.

No AWS command was run for this episode. Author names are shown as first names only; no e-mail,
account id, hostname, Knowledge Base id or GitHub handle appears on screen or in these files.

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

## Errata stated on screen (kindly, with the fix)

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
