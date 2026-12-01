# SOURCES · CareOneX S2 E6 — One line of code

What each on-screen fact and narrated claim rests on. Condensed from `BRIEF.md` (sections "SOURCES" and
"Errata"), which was fact-checked against the CareOneX repository at **`milestone4` @ `b75a300`** (2026-11-28).
Paths are relative to that repository unless marked. Measurements (MEASURED) were taken offline on 2026-11-30 /
2026-12-01 with Docker Compose v5.7.1, no Docker daemon and no AWS; the scripts are in `checks/`
(`compose_facts.sh`, `mock_scores.py`).

Evidence tags: **READ IN CODE** (the line is in the repo), **MEASURED** (a command run on a read-only checkout),
**TEAM NOTES** (team docs / commit messages, not re-verified), **INFERRED** (follows from how the tool works; the
matching exercise in the brief settles it). INFERRED items are labelled as such on screen where they appear.

Privacy: the AWS account id, SSO URL, real service hostnames, Knowledge Base / data-source ids and e-mail addresses
do not appear in this episode. Placeholders: `<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>`, `<name>.ecs.us-east-1.on.aws`,
`<owner>/AC215_CareOneX`.


| On-screen fact | Source | Tag |
| --- | --- | --- |
| Before 11-23 no service had a profile; nine services incl. `voice` (smoke test, `careonex-voice-smoke`) | `git show 3fa3d40^:docker-compose.yml` (whole file; `voice:` line 102); `git show 3fa3d40^:src/voice/Dockerfile:14` | READ IN CODE |
| "Today plain `docker compose up` also starts the pipeline, which writes to S3 and runs Bedrock ingestion" | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:26` | TEAM NOTES |
| kb-sync starts an ingestion job | `src/kb-sync/careonex_kb/provision.py:147` | READ IN CODE |
| Profiles added; "`just status` re-ran the pipeline first" | commit `3fa3d40` (2026-11-23, Conny's account) message | TEAM NOTES |
| M2 `docker compose ps`: retrieve `0.0.0.0:8080->8080/tcp, [::]:8080->8080/tcp` (healthy); web `127.0.0.1:8765` without (healthy) | `docs/milestone2/running-instances.md:1, 6-7` (captured 2026-10-20 02:25 UTC) | TEAM NOTES |
| Retrieve published on 127.0.0.1; web health check; "exits 0 in 16 s" | commit `49d9253` message; `docker-compose.yml:101-104, 156-163` | TEAM NOTES; READ IN CODE |
| Both ports `host_ip: 127.0.0.1`; network `<project>_default` | rendered config | MEASURED |
| Owner of workstream 3 is Conny; M4 deliverable row "Containerized, one command, no configuration … Conny" | `3-one-command-mock-mode.md:3`; `README.md:224` | TEAM NOTES |
| `uvicorn.run(…, host="0.0.0.0", …)` | `src/retrieve/careonex_retrieve/cli.py:27` | READ IN CODE |
| `useradd --uid 1000 app`, `USER app`, ENTRYPOINT/CMD of retrieve | `src/retrieve/Dockerfile:16-17, 21-22` | READ IN CODE |
| Namespaces / cgroups / shared kernel | general Linux; settled visibly by capture L4-c | INFERRED |
| "Give Docker Desktop at least 4 GB of memory"; exit 137 | `README.md:145` | TEAM NOTES |
| Docker Desktop runs containers inside one Linux VM | general Docker Desktop design; exercise 3 | INFERRED |
| amd64 vs arm64, `exec format error`, emulated build slow | `deploy/retrieve/README.md:104-113` | TEAM NOTES |
| Fargate task = microVM | AWS public descriptions; E8 | INFERRED |
| The data Dockerfile, all 36 lines | `src/data/Dockerfile:1-36` | READ IN CODE |
| Six of the other seven follow the pattern (chunk shown); `web` is the exception | `src/{extract,chunk,validate,kb-sync,retrieve,voice}/Dockerfile`, `src/chunk/Dockerfile:1-14`; `src/web/Dockerfile:7-10, 16` | READ IN CODE |
| V-G slab count: 7 slabs + 2 settings strips; chunker edit → 4 slabs + lower strip cached, 3 rebuilt | `src/chunk/Dockerfile:1-14` | READ IN CODE (count); INFERRED (cache behaviour) |
| `useradd` line also runs `chown -R app:app /app /data` (why it sits after the code) | `src/chunk/Dockerfile:10`; `src/retrieve/Dockerfile:16` | READ IN CODE |
| Retrieve edit: `COPY careonex_retrieve`, then project `uv sync`, then `useradd … chown` | `src/retrieve/Dockerfile:13-16` | READ IN CODE |
| Images carry no kernel; ours 317–740 MB on 2026-10-20 | `docs/milestone2/running-instances.md` | TEAM NOTES |
| Catalog baked into the data image; edit needs a rebuild | `src/data/Dockerfile:20, 31`; `justfile:34-35` | READ IN CODE |
| Compose `command:` for data and ingest; ingest has no `build:` | `docker-compose.yml:34, 37-44` | READ IN CODE |
| `~/.aws` lent at `/home/app/.aws`, read-write "so botocore can refresh it" | `docker-compose.yml:19-24` | READ IN CODE |
| `web` has no ENTRYPOINT, `CMD ["python", "server.py"]` | `src/web/Dockerfile:16` | READ IN CODE |
| Chunk layer order; web layer order (no dependency-only layer) | `src/chunk/Dockerfile:6-10`; `src/web/Dockerfile:7-10` | READ IN CODE |
| `CHUNKER_VERSION = "6"` | `src/chunk/careonex_chunk/chunker.py:19` | READ IN CODE |
| What rebuilds after each edit; `touch` rebuilds nothing | BuildKit cache rules; capture L4-d, exercise 4 | INFERRED |
| extract's direct dependencies | `src/extract/pyproject.toml:7-12` | READ IN CODE |
| retrieve's `cross-encoder` extra (`torch==2.14.0`); CPU-only torch on Linux | `src/retrieve/pyproject.toml:17-20, 33-41` | READ IN CODE |
| `ARG EXTRAS`, "uv sync removes what the request does not name" | `src/retrieve/Dockerfile:5-15` | READ IN CODE |
| 11 lockfiles, 12,458 lines (per-file counts) | `wc -l` on every `uv.lock` | MEASURED |
| Package counts (chunk 30, extract 45, web 47, retrieve 68, reranker 98) | `grep -c '^\[\[package\]\]' src/*/uv.lock` (2026-12-01) | MEASURED |
| torch is locked by retrieve (opt-in extra), the reranker trainer and the integration tests | `grep -l 'name = "torch"' */uv.lock` → `src/reranker`, `src/retrieve`, `tests/integration`; `docker-compose.cross-encoder.yml:12-15` (`EXTRAS: cross-encoder`); `deploy/retrieve/Dockerfile:3` | MEASURED; READ IN CODE |
| 11 lockfiles = 9 code folders + 2 test folders; `ingest` has no lock, `reranker` no service | `git ls-files '*uv.lock'`; rendered config | MEASURED |
| `reranker` has no Dockerfile | `ls src/reranker` | MEASURED |
| `uv lock --check` in every folder; `uv sync --frozen` in CI | `.github/workflows/ci.yml:32, 77` | READ IN CODE |
| web context `./src`, "the bridge depends on the sibling voice package" | `docker-compose.yml:137-139` | READ IN CODE |
| voice-smoke context `./src/voice` | `docker-compose.yml:116` | READ IN CODE |
| Path dependency on `../voice`; "The Docker build context is src/ for the same reason" | `src/web/pyproject.toml:10, 13-16` | READ IN CODE |
| `src/.dockerignore` contents (`**/tests`, `**/data`, `**/*.wav` …) | `src/.dockerignore:1-8` | READ IN CODE |
| Per-service `.dockerignore` (no `*.wav`) | `src/voice/.dockerignore` (and six siblings) | READ IN CODE |
| `question.wav` exists; smoke test reads it; its question | `src/voice/careonex_voice/fixtures/question.wav`; `smoke.py:3-4, 35` | READ IN CODE |
| "The fake provider can't read it." | `3-one-command-mock-mode.md:66-68` (the quote is on line 68) | TEAM NOTES |
| The fake never decodes audio; counts bytes, then reads its script | `src/voice/careonex_voice/providers/fake.py:1-6, 19-20, 51-54` | READ IN CODE |
| Code is not mounted; `just up`/`just demo` rebuild with `--build` | `docker-compose.yml:19-24` (only `~/.aws`, `./data`); `justfile:15, 26` | READ IN CODE |
| Fake: 16,000-byte trigger, scripted MLTSS question, generated tone | `src/voice/careonex_voice/providers/fake.py:18-28, 51-71` | READ IN CODE |
| 9 services, 8 images, `ingest` reuses data's image, 2 default | rendered config; `checks/compose_facts.sh` | MEASURED |
| "the live voice agent runs inside `web`" | `docker-compose.yml:112-113`; `src/web/server.py:23-28` (sibling on `sys.path`), `:205-206` (`careonex_voice` imports); commit `07349cc` | READ IN CODE; TEAM NOTES |
| Tests, evaluation and the SageMaker launcher run on the laptop with uv | `justfile:131-132` (`test-chunk`), `:173-178` (`reval`, `rerank`); `.github/workflows/ci.yml:77` | READ IN CODE |
| One container per step (course template) | commit `87b87f0` message (2026-10-19); `AGENTS.md:9` | TEAM NOTES |
| Image sizes on 2026-10-20 | `docs/milestone2/running-instances.md` | TEAM NOTES |
| One of our services ever ran on AWS: retrieve (11-11 → 11-26, deleted), as the deploy image `FROM careonex/retrieve:cross-encoder` + a model; the training script also ran on AWS in AWS's PyTorch container | season plan "Start here" and E7; `history` digest §1.3; `deploy/retrieve/Dockerfile:3-4`; `src/reranker/careonex_reranker/launch.py` | TEAM NOTES; READ IN CODE |
| `just run`: six `--no-deps` lines; "raced" comment | `justfile:34-46` | READ IN CODE |
| `depends_on: service_completed_successfully` chain | `docker-compose.yml:40-41, 51-52, 62-63, 74-75, 85-86`; rendered JSON | READ IN CODE; MEASURED |
| `--no-deps` in `run` and the "raced" comment since 10-19 (Nadir, `bd8d8ce`; validate step `c3eb863`); before that `run` was `up --abort-on-container-exit` (10-04 `c7aa75f`, 10-10 `23cde75`); added to status/whoami/snapshot 11-23 (Conny, `3fa3d40`) | `git log --all -S'raced'`; `git log --all -S'--no-deps' -- justfile Makefile`; `git show c7aa75f:Makefile`, `git show 23cde75:justfile` | READ IN CODE |
| `environment: *aws-env` on five services; `<<: *aws-env` + extras on four | `docker-compose.yml:32, 42, 53, 64, 76`; `:88, 98, 121, 144` | READ IN CODE |
| Every `${…}` in the base and mock files has a `:-` fallback (except `${HOME}`); `:?` only in cloud/cross-encoder sheets; "no manual configuration" | `grep -n '\${' docker-compose.yml docker-compose.mock.yml \| grep -v ':-'` → line 22 only; `3-one-command-mock-mode.md:17, 63-64` | MEASURED; TEAM NOTES |
| `just whoami` passes `--profile pipeline` | `justfile:83-84` | READ IN CODE |
| 25 catalog sources | `src/data/catalog/ragfile_list.csv` (25 data rows) | MEASURED (digest) |
| Anchors, `${VAR:-default}` | `docker-compose.yml:12-24, 81-91` | READ IN CODE |
| `${VAR:?message}` | `docker-compose.cloud.yml:10, 14`; `docker-compose.cross-encoder.yml:22` | READ IN CODE |
| Profile rule ("a service named on the command line … starts whatever its profile") | `docker-compose.yml:1-5` | READ IN CODE |
| 2 / 8 / 3 / 9 services; mock override 2 | `docker compose config --services` ×5 | MEASURED |
| `just build` with both profiles; `just clean` with `"*"` | `justfile:9-10, 185-186` | READ IN CODE |
| web listens on 0.0.0.0 in the container, published on 127.0.0.1 | `src/web/Dockerfile:13-14`; `docker-compose.yml:154-155` | READ IN CODE |
| `CAREONEX_RETRIEVE_URL: http://retrieve:8080` | `docker-compose.yml:122, 145` | READ IN CODE |
| "inside Compose the retrieve service is a hostname, not localhost" | `src/web/server.py:59` | READ IN CODE |
| Intakes in `$CAREONEX_DATA_DIR/intakes` → `./data/intakes/` on the host; git-ignored | `src/voice/careonex_voice/config.py:16-19`; `.gitignore:36, 39` | READ IN CODE |
| `just up` recipe and its three echo lines | `justfile:12-18` | READ IN CODE |
| retrieve probe (urllib GET `/health`, 5 s / 3 s / 10 retries) | `docker-compose.yml:105-109` | READ IN CODE |
| "Python, not curl, because the slim image has no curl" | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:820` | TEAM NOTES |
| web probe `/api/status`, `start_period: 10s`, comment | `docker-compose.yml:156-163` | READ IN CODE |
| `web` and `voice-smoke` wait for `service_healthy` | `docker-compose.yml:118-119, 141-142` | READ IN CODE |
| lifespan makes no AWS call; Bedrock client made lazily | `src/retrieve/careonex_retrieve/app.py:41-50, 58-62` | READ IN CODE |
| `/health` → `{"ok": true}` (`"mock": true` in mock mode) | `app.py:91-99` | READ IN CODE |
| `/api/status` fields, 0.35 s TCP check, "AWS access is checked when the conversation begins"; returns 200 whether or not retrieve answers (`retrieval_running` false) | `src/web/server.py:51-74` | READ IN CODE |
| The health probes call the container's own `127.0.0.1` | `docker-compose.yml:106, 160` | READ IN CODE |
| Docker Desktop forwards `127.0.0.1:<port>` on macOS into its VM; file sharing for mounts | general Docker Desktop design; exercise 3's `lsof` | INFERRED |
| Health check and `service_healthy` (for the old `voice`) born 10-04 (`56d9958`); web's `service_healthy` 10-19 (`804cb13`); web probe 11-23 (`49d9253`) | `git log --all -S'service_healthy' -- docker-compose.yml`; `git show 56d9958:docker-compose.yml:93-94` | READ IN CODE |
| The per-second composition of the ≈ 16 s | 5 s interval, lazy client; capture L4-e | INFERRED |
| Sessions last 8 hours; "Token has expired" → `aws sso login` | `README.md:142, 212` | TEAM NOTES |
| `just demo` recipe | `justfile:24-28` | READ IN CODE |
| The mock override file, its comments and keys | `docker-compose.mock.yml:1-28` | READ IN CODE |
| 0 `~/.aws` mounts in the rendered mock config (2 in the base) | rendered config | MEASURED |
| `CAREONEX_MOCK` set only in the mock file; mentioned in `.env.example:63`, `ci.yml:3` | `grep -rn` | MEASURED |
| `config.session()` raises in mock mode | `src/retrieve/careonex_retrieve/config.py:16-24` | READ IN CODE |
| `/retrieve` validated and key-checked, then `mock.search` | `app.py:137-141` | READ IN CODE |
| Mock scoring rule; 14 passages; top five 0.733, 0.6, 0.533, 0.533, 0.467, all the curated NJ summary; first passage text "$2,982 per month" | `mock.py:19-54`; `mock_corpus.json`; `checks/mock_scores.py` | READ IN CODE; MEASURED |
| Reply says `baseline` / `rerank_mode: none` regardless | `app.py:141`; `retriever.py:57, 63` | READ IN CODE |
| The request body the fake sends | `containers-local` digest §11 hook 1 (`retrieval.py:30-36, 77-98`; `fake.py:60`) | READ IN CODE |
| Bridge refuses a real provider in mock mode | `src/web/server.py:211` | READ IN CODE |
| Mock commits: `cabdaab`, `eacd413`, `e1c28af` (11-23, Conny); "healthy in 15 s … no AWS traces" | `git log --diff-filter=A`; `e1c28af` message | READ IN CODE; TEAM NOTES |
| CI runs the mock stack and refuses non-mock | `.github/workflows/ci.yml:199, 209-211` | READ IN CODE |
| Cloud override re-points web to `<SERVICE_URL>` with a key; service deleted | `docker-compose.cloud.yml:1-14` (host masked); `README.md:186-189` | READ IN CODE; TEAM NOTES |
| Cross-encoder override: EXTRAS, own tag, read-only model mount | `docker-compose.cross-encoder.yml:12-22` | READ IN CODE |
| Ready-timeout text mentions SSO | `src/web/static/app.js:202, 223` | READ IN CODE |
| Mock intakes not kept after `just down` | no `/data` mount in mock mode | INFERRED |
| No Kubernetes anywhere | `grep -rIilwE 'kubernetes\|kubectl\|k8s' --exclude-dir=.git .` → nothing (2026-12-01). (Without `-I -w`, "k8s" matches by chance inside base64/binary data: three brand SVGs, an excalidraw file, a PNG) | MEASURED |
| AC215 lecture chapter times | video repo `videos/ac215-l0{1,2,3,4,9}-*/output/chapters.txt` | TEAM NOTES (video) |

## Errata stated in the video (kindly, with the fix)

1. **`design.md:297`** says "`depends_on` keeps the order (`service_completed_successfully` for the pipeline …)".
   The team's `just run` bypasses it with `--no-deps`; the justfile's line order is the real order. Fix: "the justfile
   runs them in order; `depends_on` is the backup for a plain `docker compose --profile pipeline up`." (S10)
2. **`README.md:69`** calls the base image "pinned python:3.12-slim". It is a moving tag on 3.12 (and `uv:0.12` too).
   Fix: "pinned to Python 3.12" — or pin a digest. (S04)
3. **`README.md:59`** "The eight containers". Eight images, nine services, two by default. Fix the alt text. (S09)
4. **`docker-compose.yml:112`** comment "Nova 2 Sonic"; default is Nova 2.5 (`:149`). Also two services numbered "7"
   (`:93`, `:112`). (S09)
5. **Mock reply's `search_mode`** always says `"baseline"` (and `rerank_mode: "none"`) whatever the request asked
   (`app.py:141`). Harmless; the JSON can mislead. (exercise 7; no longer a video card)
6. **Mock intakes vanish** at `just down`: no `/data` mount in mock mode, so a demo's saved callback stays in the
   container's writable layer (INFERRED; settle: save one in `just demo`, `ls data/intakes`, `just down`). (S15)
7. **The page's ready-timeout message** suggests `aws sso login` even in mock mode (`app.js:202, 223`). (exercise 7;
   no longer a video card)
8. **Season-plan wording, corrected here:** the old `docker compose up` started the six jobs *and* a Nova smoke call;
   `exec … getpid()` is not PID 1; `touch` does not rebuild; the `up --wait` probes are most likely green on the first
   try; the fake caller follows a script because nothing turns speech into words without Nova, not because the WAV
   is missing from the image (see the conflict table). (S01, S02, S06, S08, S14)

