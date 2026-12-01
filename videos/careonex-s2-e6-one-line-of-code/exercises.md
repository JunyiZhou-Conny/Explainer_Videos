# Exercises · CareOneX S2 E6 — One line of code

Companion notes for the episode's last scene ("Test yourself"). Part A answers the nine recap questions; Part B
holds the eight free exercises you can run on your own laptop. Repo facts are those of CareOneX `milestone4` at
`b75a300` (2026-11-28), as in `BRIEF.md` and `SOURCES.md` of this folder. Statements tagged INFERRED are the
episode's best reading and are settled by the exercise named next to them.

---

## Part A · Test yourself: answers

**1. Is a container a small VM? On Linux, on a Mac with Docker Desktop, on Fargate.**
No, not in itself. On **Linux** a container is an ordinary process on the host's own kernel, with walls around it:
namespaces give it its own view of files, processes (it is PID 1 inside), network card and users; cgroups put a
meter on its CPU and memory. Nothing is emulated, no kernel is booted, which is why it starts in about a second and
why an image carries no kernel. On a **Mac**, macOS has no Linux kernel, so Docker Desktop runs one small Linux VM
and every container is a process inside it; all containers share that one Linux kernel (INFERRED from Docker
Desktop's design; exercise 3's `docker info` shows a Linux kernel on a Mac). On **Fargate** (where Amazon ran our
retrieve service in Milestone 3), each task gets its own tiny VM as far as public descriptions go (INFERRED; E8):
there a container really does sit inside a VM, but one Amazon runs, not you.

**2. In `src/chunk/Dockerfile`, which layers rebuild when you edit `chunker.py`? When you edit `uv.lock`? Why is `web` different?**
- Edit `chunker.py`: the base, `COPY uv`, the settings strip, `COPY pyproject.toml uv.lock README.md` and the big
  libraries-only `uv sync --no-install-project` stay CACHED (4 slabs + the lower strip). The first changed input is
  `COPY careonex_chunk`; it and everything above it rebuild: `COPY careonex_chunk`, the second `uv sync` and the
  `useradd … chown` line (3 slabs, seconds), plus the settings strip on top. The user line rebuilds only because it
  sits above the break; it comes after the code on purpose, because the same line hands `/app` to the app user.
- Edit `uv.lock`: the break moves down to `COPY pyproject.toml uv.lock README.md`, so the slow libraries-only
  `uv sync` runs again (the uv cache mount saves re-downloading what is already cached), and everything above it.
  That is why there are two installs: libraries first, code second, so the common edit skips the slow part.
- `web` is different: its Dockerfile has no libraries-only layer. It copies `voice` and `web` and then runs a single
  `uv sync` above the code, so any code edit (even a comment in `app.js`) breaks at `COPY web` and re-runs `uv sync`
  every time (exercise 4 lets you watch it).
- `touch` alone (no content change) most likely rebuilds nothing: BuildKit compares contents, not timestamps
  (INFERRED; exercise 4).

**3. What is the difference between `pyproject.toml` and `uv.lock`, and what does `--frozen` promise?**
`pyproject.toml` is the wish list: the direct dependencies with ranges (`boto3>=1.35` means "at least", not a pin).
`uv.lock` is the receipt: every package that was actually chosen, including transitive ones, with its exact version
and a hash of its bytes (`src/extract/uv.lock` is 1,231 lines). `uv sync --frozen` installs exactly what the receipt
says and never re-resolves ("never shop again"), so a build next month installs the same bytes as a build today.
`--frozen` does not check that the receipt still matches the wish list; CI's `uv lock --check` does that, in every
folder, before any image is built.

**4. Why does `web` build from `src/` and not from `src/web/`? Name one file that is therefore not in its image.**
The live voice agent is a library (`src/voice`) that `web` imports from its sibling folder, and a build can only see
the folder you hand it (the build context). So `web` hands over all of `src/` (`context: ./src`), and
`src/.dockerignore` keeps every `tests/` folder, every `data/` folder (including all of `src/data/`) and every
`*.wav` out. Example of a file not in web's image: `voice/careonex_voice/fixtures/question.wav`. The `voice-smoke`
image builds from `src/voice` alone with its own `.dockerignore`, which does not exclude `*.wav`, so the same file
*is* in that image: same files, two images (exercise 5).

**5. "What are your microservices?" — textbook answer, then ours with 9, 8, 2 and 1.**
Textbook: microservices are separate programs, each deployed on its own, that talk to each other over the network.
In that sense we have **two**: `web` calls `retrieve` over HTTP. Beside them sit a **pipeline of six one-shot jobs**
(`data`, `ingest`, `extract`, `chunk`, `validate`, `kb-sync`) that never talk to each other, only to an S3 bucket,
and **one test** (`voice-smoke`). The reranker is a library inside `retrieve`; the voice agent is a library inside
`web` (there is no voice container for the live call). In numbers: **9** Compose services, **8** images (`ingest`
has no `build:` and reuses `careonex/data:local`), **2** start by default (`retrieve`, `web`), **1** service ever ran
on AWS: `retrieve`, as a heavier deploy image (on Fargate in Milestone 3, since deleted; E8). Our reranker training
script also ran on AWS, inside AWS's own container, but that is a job, not one of our services (E7).

**6. Why does `just run` pass `--no-deps`, if Compose already knows the order?**
Because `depends_on` makes Compose start every dependency first. `docker compose run kb-sync status` without
`--no-deps` walks the chain back (`validate → chunk → extract → ingest → data`) and runs all five, writing to the
bucket, before your status check begins. `--no-deps` means "start only this one". `just run` runs the six steps one
at a time, in the justfile's line order, and stops at the first failure; Nadir set it up that way in October after
the earlier `up --abort-on-container-exit` approach raced. On 11-23 (`3fa3d40`) `--no-deps` was also added to the
read-only recipes (`status`, `whoami`, `snapshot`), because `just status` really had been re-running the pipeline
first.

**7. What do profiles change, and which command did Conny's `3fa3d40` make safe?**
Profiles are light switches on groups of services. A service with `profiles:` starts only when its profile is on, or
when you name it on the command line; it still exists and still builds. With no switch, Compose sees two services
(`retrieve web`); `--profile pipeline` adds the six jobs (8); `--profile smoke` adds `voice-smoke` (3);
`--profile '*'` turns on all nine. The command made safe is plain **`docker compose up`**: before 11-23 it started
all nine services (on a signed-in laptop: S3 writes, a billed ingestion and a billed Nova call); now it starts only
`retrieve` and `web`, which make no AWS call until someone asks a question. The same commit made `just build` turn
both switches on, so `just run` never uses a stale image.

**8. List what is real and what is fake in `just demo`, and name the two locks on the no-AWS door.**
Real: the browser, the page, the WebSocket and every message type, the bridge, the tool call, the HTTP request from
`web` to `retrieve` (by name, over the Compose network), retrieve's validation and response shape, both health
checks, Docker itself. Fake: Nova Sonic (a scripted caller that waits for half a second of any sound, then a short
tone) and the Knowledge Base (14 bundled passages in `mock_corpus.json`, scored by word overlap). The two locks:
**lock 1** `volumes: !reset []` in `docker-compose.mock.yml` empties the lent folders, so `~/.aws` never enters the
box; **lock 2** in retrieve's code, `config.session()` raises `RuntimeError("CAREONEX_MOCK=1: mock mode must not
create an AWS session")`. Two locks are defence in depth: lock 1 keeps the credentials out, lock 2 catches any other
route (environment variables, a future mount, a sheet someone edits later). `CAREONEX_MOCK=1` is set only in the mock
file, so a stray `.env` line can never turn `just up` into a demo.

**9. Which syntax would break deliverable 2b ("no configuration") if it appeared in `docker-compose.mock.yml`?**
`${VAR:?message}`: Compose refuses to start until someone sets `VAR`, so a stranger's clone would need
configuration. Today every `${…}` in the base and mock files has a `:-` fallback (for example
`${AWS_PROFILE:-careonex-team}`) or is `${HOME}`; `:?` appears only in the optional cloud and cross-encoder sheets.

---

## Part B · Eight free exercises (from the brief)

Run from the root of a clone of `milestone4` with Docker Desktop running. **All eight exercises are free and make no
AWS call.** Exercises 1–2 need no Docker daemon; 3–8 build images (the first build downloads `python:3.12-slim`, the
`uv` image and every service's packages: a few hundred MB, once) and start containers. Stop everything at the end
with `just down`. Never commit an edit made here: each exercise that edits a file ends with `git checkout --`.

**Never for these exercises:** `docker compose run` of any pipeline step without `--no-deps` (it writes to S3 and
bills an ingestion); `just run`; `just smoke` (calls Nova); `just ui-cloud` / `just smoke-cloud`. Before sharing any
`docker compose config` output, check it for your real home path.

### 1. Light switches (offline)

```bash
docker compose config --services
docker compose --profile pipeline config --services
docker compose --profile smoke config --services
docker compose --profile '*' config --services          # quote the star, or your shell expands it
docker compose -f docker-compose.yml -f docker-compose.mock.yml config --services
```

Expect 2 / 8 / 3 / 9 / 2 names. Which service appears in no profile at all? (Two do: `retrieve` and `web`.)

### 2. Read the rendered seating chart (offline)

```bash
docker compose config | grep -B2 -A4 'host_ip'                                      # the two publish rules
docker compose config | grep -c 'target: /home/app/.aws'                            # → 2
docker compose -f docker-compose.yml -f docker-compose.mock.yml config | grep -c 'target: /home/app/.aws'   # → 0
grep -rn 'CAREONEX_MOCK' docker-compose*.yml .env.example .github/workflows/ci.yml  # where it is *set* vs mentioned
docker compose --profile pipeline config --format json \
  | python3 -c 'import json,sys; s=json.load(sys.stdin)["services"]; n="kb-sync"
while n: print(n); n=next(iter(s[n].get("depends_on") or {}), None)'
```

The last command prints the chain `kb-sync → validate → chunk → extract → ingest → data`: that is what
`docker compose run kb-sync status` without `--no-deps` would start first. **Do not run that command itself**: it
writes to S3 and starts a billed ingestion.

### 3. Walls and a hidden kernel

```bash
just demo
docker compose top retrieve                                        # the host's view: large PIDs, user 1000 (on a Mac, the hidden VM's view)
ps aux | grep -c '[u]vicorn\|[c]areonex-retrieve'                   # on a Mac: 0 — macOS's own ps doesn't list it
lsof -iTCP:8080 -sTCP:LISTEN                                       # on a Mac: a Docker process holds the door, not python
docker compose exec retrieve sh -c 'tr "\0" " " < /proc/1/cmdline; echo; id'   # inside: PID 1 is careonex-retrieve serve
docker compose exec retrieve python -c "import os; print(os.getpid(), os.getuid())"   # a new process: small PID, uid 1000
uname -sr                                                          # your Mac: Darwin
docker info --format '{{.OperatingSystem}} · kernel {{.KernelVersion}} · {{.NCPU}} CPUs · {{.MemTotal}} bytes'
```

Explain why the same process has two PIDs (one in the container's process namespace, one in the host's or the
VM's), why the kernel version is Linux on a Mac (Docker Desktop's VM), and who holds port 8080 on macOS (this
settles the INFERRED port-forwarder beat in S13).

### 4. One line of code, one changed layer

With `just demo` running:

```bash
curl -s localhost:8080/ | python3 -m json.tool | grep about
touch src/retrieve/careonex_retrieve/app.py
time docker compose -f docker-compose.yml -f docker-compose.mock.yml build --progress=plain retrieve 2>&1 | grep -cE ' CACHED$'
sed -i.bak 's/Retrieval API of the CareOneX voice agent/Retrieval API (edited by me)/' src/retrieve/careonex_retrieve/app.py
time docker compose -f docker-compose.yml -f docker-compose.mock.yml build --progress=plain retrieve 2>&1 | grep -E 'CACHED|COPY careonex_retrieve|uv sync'
just demo && curl -s localhost:8080/ | python3 -m json.tool | grep about
git checkout -- src/retrieve/careonex_retrieve/app.py && rm -f src/retrieve/careonex_retrieve/app.py.bak
```

Did `touch` rebuild anything? (Expected: no, contents not timestamps.) Which step was the first not CACHED after the
real edit? (Expected: `COPY careonex_retrieve`.) Then repeat with a comment added to `src/web/static/app.js` and
`docker compose … build --progress=plain web`: does `uv sync` re-run? (Expected: yes; see answer 2.) Undo the
`app.js` edit with `git checkout --` too.

### 5. Same file, two images

```bash
docker compose --profile smoke build voice-smoke
docker run --rm --entrypoint ls careonex/voice-smoke:local -la /app/careonex_voice/fixtures
docker run --rm careonex/web:local ls -la /app/voice/careonex_voice/fixtures
```

The first lists `question.wav`; the second shows an empty folder or "No such file". Why does the `web` command need
no `--entrypoint`? (Because `src/web/Dockerfile` has no ENTRYPOINT, only `CMD ["python", "server.py"]`, and the
words after the image name replace the CMD.)

### 6. A name is not localhost

With `just demo` running:

```bash
docker compose exec web python -c "import socket; print(socket.gethostbyname('retrieve'))"
docker compose exec web python -c "import urllib.request as u; print(u.urlopen('http://retrieve:8080/health').read())"
docker compose exec web python -c "import urllib.request as u; u.urlopen('http://localhost:8080/health')"   # → Connection refused
curl -s localhost:8080/health                                       # from the laptop: {"ok":true,"mock":true}
docker network ls | grep _default
```

Inside `web`, `localhost` is `web` itself, where nothing listens on 8080; the name `retrieve` is resolved by Docker's
DNS on the Compose network. From the laptop, `localhost:8080` reaches retrieve through the publish rule.

### 7. Two locks

With `just demo` running:

```bash
docker compose exec web ls -la /home/app/.aws                       # lock 1: no such folder
docker compose exec retrieve python -c "from careonex_retrieve import config; config.session()"   # lock 2: RuntimeError
curl -s -X POST localhost:8080/retrieve -H 'content-type: application/json' \
  -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5,"program":"MLTSS","search_mode":"feedback"}' \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d["knowledge_base_id"], d["search_mode"], [p["score"] for p in d["passages"]])'
```

Expect `mock baseline [0.733, 0.6, 0.533, 0.533, 0.467]`. Why does it say `baseline` when you asked for `feedback`?
(The mock reply always reports `search_mode: "baseline"` and `rerank_mode: "none"`, whatever the request asked,
`app.py:141`: harmless, but the JSON can mislead.) If the page's ready indicator ever times out in mock mode, notice
that its message still suggests `aws sso login` (`app.js:202, 223`). Then open `http://localhost:8765`, press the
call button, say anything for a second, and watch the lookup indicator.

### 8. Healthy is not "AWS works" (no request reaches AWS)

Stop the demo, then start the *real* stack with a profile that does not exist, skipping `just up`'s sign-in check on
purpose:

```bash
just down
AWS_PROFILE=nobody docker compose up --build --wait retrieve web && docker compose ps     # both (healthy)
curl -s -X POST localhost:8080/retrieve -H 'content-type: application/json' -d '{"query":"income limit MLTSS","top_k":5}'
docker compose logs retrieve | tail -5
just down
```

Expect both services healthy and the lookup answering `503 knowledge_base_unavailable` (INFERRED: boto3 fails on the
unknown profile before any network call; the log shows why). This is the S14 pause-and-ponder made real, for free:
healthy means listening, not that your sign-in or the knowledge base works.

---

A real lookup against Bedrock (`just up` plus one `curl`) costs fractions of a cent; it belongs to E4.
