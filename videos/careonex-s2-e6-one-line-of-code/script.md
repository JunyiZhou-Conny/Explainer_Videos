# CareOneX S2 E6 · One line of code — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`, section "E6"). Watch after E0 and E1 (Part 1);
Part 2 stands alone (the M4 fast track: E0 → E6 Part 2 → E3 → E11 → E12). Plan and every fact: `BRIEF.md` (this
folder; binding, including its conflict table). Evidence per on-screen fact: `SOURCES.md`.

Audience: Conny first (knows RAG deeply; has typed `just up` and `just demo`; built Milestone 4 workstream 3, "one
command, no configuration"; new to containers, Compose and networking), then any teammate who knows Python and RAG.
Goal: after E6 she can climb the virtualization ladder, read our Dockerfiles and predict which layers rebuild, tell
the wish list from the receipt, explain build context, answer "what are our microservices?" with 9 · 8 · 2 · 1, read
`docker-compose.yml` (anchors, `:-`, profiles, health checks, names, mounts), narrate `just up` second by second and
explain `just demo`'s two locks.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as subtitles (Chinese above,
English below). Repo facts at CareOneX `milestone4` @ `b75a300` (2026-11-28); MEASURED = offline `docker compose
config` and greps of 2026-11-30 (`checks/compose_facts.sh`, `checks/mock_scores.py`), no Docker daemon, no AWS.

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE).
Colours (BRIEF "Colours"): our containers BLUE (tag CONTAINER) · a library inside a container lighter BLUE (tag
LIBRARY) · kernel slab WHITE · VMs GREY (Docker Desktop's VM a dashed GREY house) · Fargate task dashed ORANGE ·
images, layers, lockfiles, S3 prefixes GREEN · AWS ORANGE (fakes dashed ORANGE, tag FAKE) · laptop / terminal GREY ·
ports, publish rules, service names PINK · the question YELLOW · health probes WHITE ticks (failed RED) · profiles
WHITE switches · money GOLD · errors and near-misses RED · INFERRED PURPLE · Conny `#9FB4FF`, Nadir GOLD on the
ribbon only. Never TEAL for containers.

Conventions (as in S2 E3):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps, subtitle cues and the
  Chinese alignment). No backticks, symbols or parentheses in SAY.
- Spoken forms: "dash dash no deps", "dash dash wait", "dash dash build", "dash dash frozen"; "app dot pie",
  "chunker dot pie", "app dot J S"; "the dot A W S folder" for `~/.aws`; "C groups" for cgroups; "K B sync" for
  `kb-sync`; "M L T S S"; ports "eighty eighty" (lexicon) and "eighty-seven sixty-five". Commit hashes are never
  read; they appear on the ribbon. The screen keeps exact spelling.
- Authorship (BRIEF "Notes"): "you" for profiles, the web health check, `127.0.0.1` on retrieve, mock mode, the
  `voice-smoke` rename; "Nadir" for the Dockerfiles, Compose, the pipeline containers and `just run`'s `--no-deps`.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Five in the video.
- Quick checks: the question card appears with the SAY that asks it; the answer card replaces it at the anchor word
  of the answer ("No.", "Yes.", …). No timer.
- Journey tracker at the top. Part 1: `editor · build context · layer · image · container · network · door · curl`.
  Part 2: `just up · sign-in check · build · network · retrieve healthy · web healthy · page` (S15 swaps "sign-in
  check" for "mock sheet"). Not on S01's first block, the ponder cards or S16's test-yourself card.
- Placeholders, never real values: `<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>`, `<KB_ID>`, `<project>_default`,
  `/Users/<you>/.aws`.

Parts: **Part 1 · From a file to a box** = S01–S08; **Part 2 · From boxes to one command** (stamped M4, watchable on
its own) = S09–S16.

Trims taken from the brief's list (to keep one idea per beat and the length near the brief): S03's arm64 beat
(E8 owns it), S07's eleven-bar chart reduced to the three-colour grouping with its caption, S12's `just clean` line,
S05's web-has-no-ENTRYPOINT footnote kept on screen only (exercise 5), quick check q2 folded into S04's "hold that
thought" and q8 into S11's anchor beat.

---

## S01 · One file, one command — `s01_hook.py` · `OneCommand`

SHOW: Calendar ribbon at the bottom, cursor at 11-22. A GREY terminal types `docker compose up`. A miniature
switchboard (no switches) lights nine BLUE cards: `data ingest extract chunk validate kb-sync retrieve web voice`.
Tag READ IN CODE (`git show 3fa3d40^:docker-compose.yml`: no `profiles:` anywhere).
SAY: Picture a grader on November twenty-second. They clone our repository and type the most natural command in the world: docker compose up. Until the next day, that one command started all nine of our services.

SHOW: Split in two GREY laptops. Left "grader · no AWS sign-in": seven cards (the six jobs and `voice`) flash RED
"credential error" one after another; `retrieve` and `web` stay lit. Right "signed-in teammate": GOLD coins drop on
ORANGE boxes "S3", "Bedrock ingestion (Titan)", "Nova Sonic". Coins on this laptop only. Caption under both
(`docker-compose.yml:7-9`): "AWS credentials come only from the host's `~/.aws` · nothing is baked into images".
RED stamp "11-22".
SAY: What happened next depends on whose laptop it is, because our containers only get AWS credentials from the laptop's own sign-in. On a grader's laptop, seven containers fail at their first AWS call: no bill, just a wall of red errors. On a signed-in teammate's laptop, it is worse. The pipeline fills a bucket and starts a billed knowledge base ingestion, and the voice smoke test sends a recorded question to Nova Sonic, also billed.

SHOW: Cursor moves to 11-23; Conny's lane (`#9FB4FF`) blinks `3fa3d40`. Seven cards go dark on both laptops; two
stay lit; coins and RED flashes vanish. Today's header comment types in (`docker-compose.yml:1`): "The app is the
default: `docker compose up` … starts retrieve + web and nothing else." Tag MEASURED ("2 services").
SAY: On November twenty-third, you changed one file. Today the same command starts two services, and neither of them calls AWS until someone asks a question.

SHOW: A ~5-second chip "E1 told you why; here is who changed it". Two `docker compose ps` lines stacked (BRIEF "The
hook"): M2 2026-10-20 (captured) `retrieve … (healthy) 0.0.0.0:8080->8080/tcp` / `web … 127.0.0.1:8765->8765/tcp`;
M4 rows stamped `illustration`. `0.0.0.0` morphs into `127.0.0.1` (Conny's lane blinks `49d9253`); under `web`,
"(healthy)" fades in. A RED then-vs-now strip: season 1's `"8080:8080"` → `"127.0.0.1:8080:8080"`.
SAY: The same day, you locked retrieve's door to this laptop only, and gave web a health check of its own. Episode one told you why those matter. This episode is about how.

SHOW: Card (YELLOW border): "Same code. Same Dockerfiles. One file changed. Why did `docker compose up` stop
failing for graders and spending for us?" Then the Part 1 tracker draws hop by hop: editor → build context → layer →
image → container → network → door → curl. GREY chips: "Part 1 · from a file to a box", "Part 2 · from boxes to one
command (M4)".
SAY: Same code, same Dockerfiles, one file changed. To see why that was enough, we will follow one line of code from your editor into a layer, an image, a container, a network, and a door on your laptop. By the end you will know what a container really is, what our nine services are, which two start and why, and what happens in the sixteen seconds after you type just up. Most of what you will see in part two, you built.

---

## S02 · Houses and apartments — `s02_ladder.py` · `ApartmentBuilding`

SHOW: V-F panel 1. A GREY laptop; on it a WHITE slab "Linux kernel"; on the slab an open floor with loose BLUE dots
(processes) sharing one file tree, one process list, one network card, one user. One dot labelled
`uvicorn … careonex_retrieve` (from `uv run careonex-retrieve serve`). A second copy of the same command starts and
reaches for port 8080: RED spark "address already in use".
SAY: Is a container a small virtual machine? Most people think so. Let us climb a ladder and find out, one rung at a time. Start with no containers at all. A program running on a computer is a process. Every process on the machine shares one floor: one set of files, one list of processes, one network card. Start our retrieve server twice, and the second copy crashes, because port eighty eighty is already taken.

SHOW: Panel 2. Walls rise around groups of dots: BLUE apartments `retrieve`, `web`, `chunk` on the same WHITE slab.
Wall label "namespaces = walls (what you can see)"; a small WHITE meter on each door "cgroups = meter and breaker
(CPU, memory)". Inside `retrieve`: the dot relabelled "PID 1"; a nameplate `app (uid 1000)`; a window with its own
file tree `/app`, `/opt/venv`, `/data`; its own network card with its own IP. Tags READ IN CODE
(`src/retrieve/Dockerfile:16-17, 21-22`) and INFERRED (namespaces/cgroups: standard Linux, settled by capture L4-c).
SAY: A container is that same ordinary process, with walls around it. The Linux kernel gives it its own view of the files, which come from the image, its own list of processes, where it is number one, its own network card, and its own users. Those walls are called namespaces. The kernel can also put a meter on each apartment, capping how much processor and memory it may use. Those are called C groups.

SHOW: Zoom out of `retrieve`: the same dot, seen from the host's open floor, now carries a large PID `48213`
(stamped `illustration`). Caption "one process, two names". Small GREY caption: "on a Mac, the host here is Docker
Desktop's VM; macOS's own `ps` doesn't list uvicorn".
SAY: Now step outside the walls. From the host, the same process has an ordinary large number, like any other program. One process, two names. Nothing was copied or emulated.

SHOW: The WHITE kernel slab glows under all three apartments: "one kernel for all". A GREEN crate beside it
"image: files + settings, no kernel" with chip "317–740 MB (M2 snapshot, 2026-10-20)". Tag TEAM NOTES.
SAY: And all the apartments stand on one foundation, one shared kernel. That is why a container starts in about a second, and why an image carries no kernel and boots no operating system. Ours were roughly three hundred to seven hundred and forty megabytes in the Milestone two snapshot.

SHOW: Quick check q1 card: "Two containers both listen on port 8080 inside. Clash?" → at "No.": "No: each apartment
has its own network card. Only the doors on the laptop must differ."
SAY: Quick check: two containers both listen on port eighty eighty inside. Do they clash? No. Each apartment has its own network card. Only the doors on the laptop itself must differ.

---

## S03 · The hidden VM — `s03_hidden_vm.py` · `HiddenVM`

SHOW: V-F panel 3. Beside the building, three GREY houses, each with its own WHITE foundation "kernel", on a GREY
ground "hypervisor". Label "VM = a whole computer in software, its own kernel". Course chip "AC215 L1 03:34".
SAY: A virtual machine is different. It is a separate house with its own foundation: a whole computer in software, with its own kernel, booted from scratch.

SHOW: Camera pulls back from our apartment building: it sits inside a dashed GREY house "Docker Desktop's Linux VM",
standing on a GREY ground "macOS". A memory bar on the dashed house fills as containers start; README row appears
(`README.md:145`): "Give Docker Desktop at least 4 GB of memory"; at the top of the bar a RED "exit 137" flashes.
Tags TEAM NOTES (README) and INFERRED (Docker Desktop's VM; exercise 3's `docker info` shows a Linux kernel).
SAY: Here is the twist. A Mac has no Linux kernel, so Docker Desktop quietly runs one small Linux virtual machine, and every one of our containers lives inside it. The memory you give Docker in its settings is that machine's memory. Our README asks for at least four gigabytes, because when the machine runs out, a build is killed with exit code one hundred thirty-seven.

SHOW: One apartment (`retrieve`) is lifted out and set alone inside a dashed ORANGE outline "FARGATE TASK
(microVM)", PURPLE INFERRED tag, chip "see E8". The ladder as a summary column on the right: process → container →
VM → Docker Desktop's VM → Fargate microVM.
SAY: One more rung. In Milestone three, Amazon ran our retrieve image on a service called Fargate, where, as far as public descriptions go, each task gets its own tiny virtual machine. There, a container really does sit inside a VM, but one Amazon runs, not you. Episode eight climbs that rung.

PONDER(8 s, "On a Mac, how many Linux kernels\nare running while just up is up?")

SHOW: Answer card: "One: inside Docker Desktop's VM, shared by both containers. macOS's own kernel is not Linux."
The ladder column stays; the dashed GREY house pulses once.
SAY: One. It lives inside Docker Desktop's virtual machine, and both containers share it. The Mac's own kernel is not Linux at all.

---

## S04 · A Dockerfile, line by line — `s04_dockerfile.py` · `DockerfileReader`

SHOW: `DockerfileReader`: `src/data/Dockerfile` as a code panel on the left (lines 1–22 first, ≤ 12 visible at a
time, scrolling); an empty GREEN crate on the right. Born-on chip: "first Dockerfiles 10-04 (Nadir) · `src/` layout
10-19". Course chip "AC215 L2 05:09–12:30". Tag READ IN CODE.
SAY: Now the recipe for the box. A Dockerfile is read from top to bottom, and each line that changes files becomes one saved layer. Here is the one for our data service, the first step of the pipeline. Line one asks BuildKit, Docker's modern builder, for a newer dialect, the one that allows a cache folder that survives between builds but never ends up in the image.

SHOW: Line 1 `# syntax=docker/dockerfile:1.7` (margin: "asks BuildKit for the dialect with cache mounts"); line 2
`FROM python:3.12-slim AS runtime`: a GREEN base crate arrives from a "Docker Hub" shelf; sticky note "3.12-slim — a
tag, not a digest". First GREEN slab drops. Line 5 `COPY --from=ghcr.io/astral-sh/uv:0.12 /uv /bin/uv`: a hand reaches
into another crate and takes one file; second slab.
SAY: Line two starts from someone else's box, a slim Linux with Python 3.12 already inside. Its name is a tag that follows the three twelve line, not a fingerprint of one exact image. Our README calls it pinned; pinned to Python 3.12 is the accurate phrase. Line five borrows a single file, the uv tool, out of another image.

SHOW: Lines 7-10: four `ENV` settings fly off as YELLOW sticky notes (season 1 E0 S04 callback) and a thin WHITE
"settings" strip lands in the crate (metadata, not files). Line 12 `WORKDIR /app`.
SAY: The four E N V lines are settings, sticky notes on the box rather than files, so they add a thin strip, not a slab.

SHOW: Lines 14-17 light together: `COPY pyproject.toml uv.lock README.md ./` then
`RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev --no-install-project`. Margin: "wish list
in, receipt in, install the libraries only". A thick GREEN slab drops.
SAY: Then the important part. Copy in the wish list and the receipt, pyproject dot toml and uv dot lock, and install exactly what the receipt says. Libraries only, none of our own code yet.

SHOW: Lines 19-22: `COPY careonex_data`, `COPY catalog` (margin: "the 25-source list is baked in: editing it needs a
rebuild", `justfile:34-35`), then the second `uv sync --frozen --no-dev`. Two slabs, then one more. A small YELLOW
card "Why two installs?" stays in the corner.
SAY: Only then copy our own code, and the list of twenty-five sources, which is baked in, so editing it needs a rebuild. A second uv sync installs our package, so the command careonex data exists. Why two installs instead of one? Hold that thought for two scenes.

SHOW: A second, compressed panel slides beside it: `src/chunk/Dockerfile` (14 lines), the same shape. Caption: "six
of the other seven follow this pattern; `web` is the exception".
SAY: The chunk service's Dockerfile is the same recipe in fourteen lines. Six of the other seven look like this. One does not, and we will see why it matters.

---

## S05 · Who runs, as whom — `s05_entrypoint.py` · `WhoRuns`

SHOW: Lines 24-28 of `src/data/Dockerfile`: `RUN useradd --create-home --uid 1000 app … chown -R app:app /app
/data`, `USER app`. A WHITE person glyph "app · uid 1000" with an empty keyring "no keys in the image"; a crown "root"
is set down. A dotted line from `/home/app` to a GREY folder `~/.aws` outside the crate: "lent at run time (E5)".
SAY: Next, who runs inside. The box creates an ordinary user called app, number one thousand, and switches to it, so the program never runs as the all-powerful root. If a bug ever let someone run commands inside, they would not be root. The user's home folder is slash home slash app, exactly where Compose later lends your AWS sign-in. Nothing secret is ever baked into the image.

SHOW: Lines 35-36: `ENTRYPOINT ["careonex-data"]` becomes the verb on a sentence strip, `CMD ["status"]` the default
object: "careonex-data status". Then Compose's `command: ["ensure-buckets"]` (for `data`, `docker-compose.yml:34`)
and `command: ["ingest"]` (for `ingest`, `:44`) slide in and replace only the object. Footnote strip, on screen only:
"`src/web/Dockerfile:16` has no ENTRYPOINT, only `CMD ["python", "server.py"]` (exercise 5)".
SAY: The last two lines say what the box runs. ENTRYPOINT is the program, careonex data. CMD is its default argument, status. In the compose file, a service's command replaces only the argument. So one image becomes two services: data runs ensure buckets, and ingest runs ingest.

SHOW: Quick check q3 card: "`ingest` has no Dockerfile. What does it run?" → at "Careonex": "`careonex-data
ingest`: data's image, a different CMD." Tag READ IN CODE (`docker-compose.yml:37-44`, no `build:`).
SAY: Quick check: ingest has no Dockerfile of its own. What does it run? Careonex data ingest. It borrows the data image and swaps the argument.

---

## S06 · Layers and the cache — `s06_layers.py` · `LayerStack`

SHOW: V-G. The chunk image from its 14 lines, bottom-up: slab `python:3.12-slim` · slab `COPY uv` · strip `ENV … /
WORKDIR /app` · slab `COPY pyproject.toml uv.lock README.md` · slab `uv sync --no-install-project` (thickest, "≈ 30
packages") · slab `COPY careonex_chunk` · slab `uv sync` · slab `useradd app … chown` · strip `USER / ENV /
ENTRYPOINT / CMD`. Seven slabs, two strips. Course chip "AC215 L2 18:47". Tag READ IN CODE (order).
SAY: Here is the chunk image as a stack: seven slabs of files and two thin strips of settings. Docker keeps every layer it has ever built, and reuses it as long as the instruction and its inputs have not changed.

SHOW: Run 1. A YELLOW pencil edits `chunker.py:19`: `CHUNKER_VERSION = "6"` → `"7"`. A scan line rises from the
bottom; each unchanged slab turns WHITE "CACHED"; at `COPY careonex_chunk` the slab gets a RED outline "changed";
every slab above it rebuilds (ORANGE shimmer, a small clock each). Count: "4 slabs + lower strip CACHED · 3 slabs
rebuilt". Tag INFERRED (until capture L4-d).
SAY: Edit one line of the chunker. Docker walks up the stack. The base, the uv tool, the settings, the wish list and receipt, and the big library install: all unchanged, all cached. The first layer whose input changed is the copy of our code. That layer, and every layer above it, is rebuilt: three slabs, a few seconds. One of those three is the user line: nobody touched it, but it sits above the break. It comes after the code on purpose: the same line hands the app folder to the app user.

SHOW: Run 2. The pencil edits `src/chunk/uv.lock`. The break moves down to `COPY pyproject…`; the thick `uv sync
--no-install-project` slab rebuilds with a bigger clock. A small tag on the cache mount: "re-runs, but doesn't
re-download what's already cached".
SAY: Now edit the receipt instead. The break moves down, so the slow library install runs again. That is the answer to the two installs: libraries first, code second, so the common edit, a change to our code, skips the slow part.

SHOW: Quick check q4 card: "You `touch chunker.py` without changing it. What rebuilds?" → at "Probably": the pencil
touches the file; the scan line passes; everything stays CACHED; "contents, not timestamps" (PURPLE INFERRED until
exercise 4).
SAY: Quick check: you touch the chunker file without changing a single character. What rebuilds? Probably nothing. BuildKit compares contents, not timestamps. Exercise four lets you check.

SHOW: PONDER setup: only `src/web/Dockerfile:7-10` on screen: `COPY voice ./voice` · `COPY web ./web` · `WORKDIR
/app/web` · `RUN … uv sync --frozen --no-dev`.
SAY: Now the exception. Here are the four middle lines of the web service's Dockerfile.

PONDER(8 s, "You add a comment to app.js.\nWhich slab breaks, and does uv sync re-run?")

SHOW: Run 3 as the answer, side by side with the chunk stack: web's short stack; the pencil edits
`src/web/static/app.js`; the break at `COPY web`; the single `uv sync` slab sits above it and rebuilds. A PURPLE note
on `useradd`: "after the code because the same line hands `/app` to the app user; moving it up would need `COPY
--chown` on each copy (a small M5 tidy-up)".
SAY: The copy of web breaks, and yes, uv sync runs again, every time. Web's Dockerfile has no libraries-only layer: its one install sits above the code. The uv download cache keeps it from fetching everything again, but the step still runs.

---

## S07 · Wish list and receipt — `s07_locks.py` · `WishListReceipt`

SHOW: Two GREEN cards. Left "wish list" = `src/extract/pyproject.toml:7-12`: `boto3>=1.35`, `pymupdf4llm>=0.0.17`,
`beautifulsoup4>=4.12`, `lxml>=5.0`, `markdownify>=0.13`. Right "receipt" = a long scrolling strip `src/extract/uv.lock`
"1,231 lines", each package with an exact version and a hash. Course chip "AC215 L1 20:37". Tag READ IN CODE.
SAY: Those two files deserve a closer look. The pyproject file is a wish list. For the extract service it says: boto3, at least version 1.35, a PDF reader, an HTML parser, and two more. The uv dot lock file is the receipt: every package that was actually chosen, its exact version, and a fingerprint of its bytes.

SHOW: A padlock labelled `--frozen` snaps onto the receipt: "install exactly this; never re-shop". A calendar flips a
month; the same bytes arrive.
SAY: Dash dash frozen in our Dockerfiles means install exactly the receipt, never shop again. So a build next month installs the same bytes as a build today.

SHOW: Eleven GREEN receipts in three groups (MEASURED `wc -l`, 12,458 lines in all): "7 service folders with their
own image" · "web: shares one image with voice's code" · "reranker: no container" · plus "2 test folders". Caption:
"11 receipts = 9 code folders + 2 test folders; not the same 9 as the services". Package chips: chunk 30 · web 47 ·
retrieve 68 (MEASURED). Born-on chip: "one lock per service since 10-19".
SAY: Every code folder keeps its own wish list and its own receipt: eleven receipts, over twelve thousand lines. That is what one container per step buys. The chunk container carries about thirty packages, not retrieve's sixty-eight or web's forty-seven. Only extract carries the PDF parsers. And among the images, only retrieve can carry torch, and only when it is built with an opt-in extra. Notice that the receipts follow code folders, not services. Ingest has no receipt, because it borrows data's image, and the reranker has a receipt but no service at all.

SHOW: A CI badge: `uv lock --check` in every folder (`.github/workflows/ci.yml:32`): "the wish list and the receipt
still agree". Quick check q5 card: "Someone adds a library to `chunk/pyproject.toml` and forgets `uv lock`. Who
notices?" → at "C I": "CI's `uv lock --check`, before any image is built."
SAY: The price is eleven receipts to keep honest. Quick check: someone adds a library to the chunk wish list and forgets to update the receipt. Who notices? C I does. On every pull request it asks each folder whether the receipt still matches the wish list, before any image is built.

---

## S08 · Same files, two images — `s08_context.py` · `ContextSpotlight`

SHOW: The `src/` tree as a GREY file tree: `chunk/ data/ extract/ kb-sync/ reranker/ retrieve/ validate/ voice/
web/`. A narrow spotlight cone from above on `src/retrieve` ("context `./src/retrieve`", `docker-compose.yml:95`).
Tag READ IN CODE.
SAY: One more idea before the image is done. A build can only see the folder you hand it, called the build context. Seven of our services hand over just their own folder.

SHOW: A wide cone over all of `src/` for `web` (`docker-compose.yml:137-139`: `context: ./src`, "the bridge depends
on the sibling voice package"). Inside the wide cone `src/.dockerignore` acts as a stencil: every `tests/`, every
`data/` folder (including all of `src/data/`) and every `*.wav` greys out. A LIBRARY chip "voice agent" travels from
`voice/` into the web crate.
SAY: Web is different. The live voice agent is a library that web imports from its sibling folder, voice. So web hands over the whole source folder, and a dot dockerignore file keeps tests, data folders and audio recordings out.

SHOW: A third narrow cone for `voice-smoke` (context `./src/voice`, its own `.dockerignore` without `*.wav`) lights
`fixtures/question.wav`. The file is drawn twice: GREEN inside the voice-smoke crate, a RED dashed outline "not here"
inside the web crate. Caption "same files, two images".
SAY: The smoke test builds from the voice folder alone, with its own ignore list, which does not mention recordings. So the same file, question dot wav, ends up inside the smoke test's image, and not inside web's.

SHOW: Quick check q6 card: "Why can't the fake caller just play `question.wav`?" → at "Without": "Without Nova nothing
turns speech into words: the fake counts bytes, then reads its script. And the WAV isn't in the web image anyway."
Tag READ IN CODE (`fake.py:1-6, 19-20`).
SAY: Quick check: in mock mode, why can't the fake caller just play that recording? Without Nova, nothing turns speech into words. The fake never decodes audio; it waits for half a second of any sound and then reads its script. The recording would mean nothing to it, and it is not in web's image anyway.

SHOW: End-of-part beat. Eight GREEN crates `careonex/{data,extract,chunk,validate,kb-sync,retrieve,voice-smoke,web}:local`
on a shelf; the retrieve crate glows. The running example: in the editor, `app.py:84` (the `"about"` text) is edited;
the line travels: narrow cone → `COPY careonex_retrieve` slab → crate → a new container → PINK door `127.0.0.1:8080`
→ terminal `curl -s localhost:8080/` prints the edited `"about"`. The old container is crossed out ("recreated"); a
RED ghost "skip `--build`" keeps serving the old text. Chip `justfile:15, 26` (`up --build --wait`).
SAY: Now follow our one line all the way. Edit the about text in retrieve's app dot pie. Your source folder is not lent to the container; the code is baked in. So nothing changes until a build makes a new image and Compose replaces the old container with a new one. That is why just up and just demo pass dash dash build every time. Skip it, and the old box keeps serving the old text.

SHOW: Parked question card over the shelf: "Eight images. Nine services. Which two start when a stranger types one
command?" Fade to the Part 2 title.
SAY: So now we have eight images on a shelf. But there are nine services, and only two start when a stranger types one command. That is part two.

---

## S09 · What are our microservices? — `s09_services.py` · `ServiceTable`

SHOW: Part 2 title "From boxes to one command" with an M4 stamp. "Previously", four cards in quick succession:
(1) the apartment: "a container = a walled process on a shared kernel"; (2) the layer stack and the shelf of eight
crates: "code is baked in: edit → rebuild → new container"; (3) the sentence strip `ENTRYPOINT` + `command:`: "one
image, two services"; (4) the publish rule `127.0.0.1:8080:8080` with the café fence: "only this laptop may knock".
SAY: First, four ideas from before, in case you are starting here. A container is an ordinary process behind walls, sharing the computer's kernel. An image is a stack of layers with our code baked in, so an edit means a rebuild and a new container. An image names a program, and Compose can swap its argument, so one image can serve as two services. And a publish rule decides who outside may knock on a container's door; ours says only this laptop.

SHOW: Three `what_is()` cards, one at a time: **bridge** (`src/web/server.py`: serves the page and relays the
browser's microphone over a WebSocket to the voice agent; E3) · **uvicorn** (the web server that runs our FastAPI
apps) · **intake** (the callback form the voice agent saves as JSON; E4).
SAY: Three words we will need. The bridge is the program in web that serves the page and relays your microphone to the voice agent. Uvicorn is the web server that runs our Python apps. And an intake is the callback form the agent saves when a caller wants a person to call back.

SHOW: Quick question card: "What are your microservices?" (a TF glyph). Then the textbook answer: two BLUE boxes `web`
→ `retrieve` with a PINK HTTP arrow; caption "independently deployable services that talk over the network".
SAY: Now the question a teaching fellow will ask: what are your microservices? Give the textbook meaning first. Microservices are separate programs, each deployed on its own, that talk to each other over the network. In that sense we have two. Web calls retrieve over H T T P.

SHOW: `ServiceTable` builds row by row. Row 1 "one-shot jobs (exit when done)": `data ingest extract chunk validate
kb-sync`; `ingest`'s crate is a ghost of `data`'s ("same image, different command"). Row 2 "long-running services
(wait for requests)": `retrieve` with a LIBRARY box "reranker, off locally (`rerank_mode: none`)", and `web` with a
LIBRARY box "voice agent (`src/voice`)". Row 3 "test (runs, reports, exits)": `voice-smoke`. A RED-crossed ghost
card "`voice` (a container for the live call)" fades: "never existed · renamed `voice-smoke` 11-26 (`07349cc`)".
SAY: Beside those two sits a pipeline of six one-shot jobs that never talk to each other, only to a storage bucket, and one test. Retrieve is the search service; the reranker is a library inside it, switched off locally. Web serves the page and runs the voice agent inside itself, as a library. There is no voice container for the live call. The test is called voice smoke, a name you gave it on November twenty-sixth, so it says what it does.

SHOW: Counters animate: "9 services · 8 images · 2 by default · 1 service ever on AWS". `retrieve` gets a dashed ORANGE
halo "M3, 11-11 → 11-26, deleted · as a heavier deploy image" with chips "see E7, E8". Tag MEASURED ("distinct
images: 8", `checks/compose_facts.sh`).
SAY: So, in one breath. Nine services, eight images, two by default, one service ever on AWS: retrieve, as a heavier deploy image. Our training script also ran there, inside AWS's own container.

SHOW: Side strip, three columns: **service** (waits for requests, has a port, health check) · **job** (does one thing,
exits 0) · **library** (code inside someone else's box, no port). Then the card "why one container per step": four
icons — different libraries · fail and rerun one step (`just validate`) · one folder per step with its own tests ·
small boxes. Its price: "8 images, 11 receipts". GREY strip: "Not everything runs in a box: tests, evaluation
(`just reval`) and the SageMaker launcher (`just rerank`) run on the laptop with uv."
SAY: Why split the pipeline into six boxes if the jobs never chat? Because each step needs different libraries, and can fail and be rerun on its own. One job, one box is our reason for the split, not the definition of a microservice. And not everything runs in a box: tests, evaluation and the training launcher run straight on your laptop with uv.

SHOW: Quick check q7 card: "During a voice call under `just up`, how many containers are running?" → at "Two.": "Two.
The voice agent is inside `web`."
SAY: Quick check: during a voice call under just up, how many containers are running? Two. The voice agent lives inside web.

---

## S10 · Six runners and a baton — `s10_relay.py` · `PipelineRelay`

SHOW: `PipelineRelay`. A GREEN bucket `ac215-program-kb-<TEAM_ACCOUNT_ID>` along the bottom with trays `raw/`,
`text/`, `chunks/`, `config/` and an ORANGE box "S3 Vectors + Knowledge Base" to the right. Six BLUE runners on a
track above in justfile order. Beside the track the `just run` recipe as a code panel (`justfile:40-46`), six lines
`docker compose --profile pipeline run --rm --no-deps <step>`. Margin chips: "`--profile pipeline` = flip the pipeline
switch (two scenes from now)" · "`--rm` = throw the box away when it exits". Course chip "AC215 L3 01:19". Season 1
E2 link chip for what each step does to a document.
SAY: Here is how the six jobs work together, without ever talking. Just run starts them one at a time, in order, and stops at the first failure.

SHOW: The relay runs: each runner lights its recipe line, wakes, reads one tray, writes the next, and disappears
("exit 0, `--rm`"). `data` checks the bucket; `ingest` fills `raw/` (25 sources); `extract` reads `raw/` writes
`text/`; `chunk` reads `text/` writes `chunks/`; `validate` writes only a GREY report card to `./data/<date>/`
(warn-only); `kb-sync` hands `chunks/` to the ORANGE box, which embeds with Titan (GOLD coin) and writes
`config/knowledge-base.json` back. No arrow between runners, only runner ↔ bucket.
SAY: Each runner wakes up, reads one folder of the bucket, writes the next folder, and exits, and its box is thrown away. Ingest fetches twenty-five sources, extract turns them into text, chunk cuts the text, validate writes a report, and K B sync hands the chunks to the knowledge base, which embeds them for a fee. Validate only warns; it writes to no folder of the bucket. And K B sync writes one small file back, describing the knowledge base, which retrieve reads later. The runners never touch each other. The bucket is the message bus.

SHOW: The compose file's `depends_on` lines light (`docker-compose.yml:40-41, 51-52, 62-63, 74-75, 85-86`): each job
"depends on the previous one completing successfully". The RED near-miss card `justfile:37-39`: "`docker compose up
--abort-on-container-exit` raced: the bucket step exits by design…". Born-on chip: "`--no-deps` in `run` since 10-19
(Nadir)".
SAY: Compose also knows an order: each job depends on the previous one finishing successfully. But just run switches that off, with dash dash no deps on every line. Nadir set it up that way in October, after the first approach raced. Our design document still says depends on keeps the order; in practice, the order is simply the order of the lines in the justfile. There is a second reason, and you can find it yourself.

PONDER(8 s, "Why might docker compose run kb-sync status,\njust a status check, re-run the whole pipeline?")

SHOW: Ghost beat. Terminal `docker compose run kb-sync status` (no `--no-deps`): the depends-on chain lights backward
`validate → chunk → extract → ingest → data` (MEASURED from the rendered JSON); five ghost runners stand up and run
toward the bucket (S3 writes; no ingestion: `kb-sync status` only reads). Then `--no-deps` is typed; the ghosts fade; only `kb-sync status` reads one
file. Born-on chip: "`--no-deps` on `status`, `whoami`, `snapshot` 11-23 (`3fa3d40`): 'just status re-ran the
pipeline first'".
SAY: Because Compose starts every dependency first. Ask K B sync for its status, and the chain walks back through validate, chunk, extract and ingest to data, and runs all five, writing to the bucket, before your status check even begins. Dash dash no deps means start only this one. On November twenty-third you added it to status and the other read-only recipes, because just status really had been re-running the pipeline first.

---

## S11 · The seating chart — `s11_compose.py` · `SeatingChart`

SHOW: `docker-compose.yml` as a long scroll on the left (163 lines) with a minimap. Course chip "AC215 L4 27:44".
Tag READ IN CODE.
SAY: All of this is written down in one file, the compose file. Think of it as a seating chart for boxes: which boxes exist, which image each uses, which settings and folders it gets, which doors it opens, and who waits for whom.

SHOW: Highlight (1), one line only: `x-aws-env: &aws-env` (lines 12-17) as a rubber stamp; `environment: *aws-env`
stamps it onto five cards; `<<: *aws-env` plus extra lines on four more ("stamp, then add"; on `kb-sync` the extra is
`CAREONEX_KB_ROLE_ARN`).
SAY: The blocks at the top that start with x are copy-paste stamps. One block of AWS settings is defined once and stamped onto all nine services; a few services take the stamp and then add a line of their own. On K B sync, for example, the stamp pastes the shared settings, then adds one more: the role the knowledge base uses.

SHOW: Highlight (2): `${AWS_PROFILE:-careonex-team}` drawn as a YELLOW sticky note with a fallback underneath ("your
`.env` or shell, else this"). Then `${VAR:?message}` from the cloud and cross-encoder sheets (`docker-compose.cloud.yml:10,
14`; URL as `<SERVICE_URL>`) as a sticky note that refuses to stick: "Compose won't start until you set it".
SAY: Values are written like this: use the AWS profile from your shell or your dot env file, and if there is none, fall back to careonex team. A different form, with a question mark, refuses to start until you set a value. That form appears only in two optional extra files.

SHOW: Highlight (3): the `retrieve` card expanded (lines 94-110): build, image, environment, mounts, ports,
healthcheck, command — each key flies to its place on a BLUE box diagram.
SAY: Here is one service in full. Retrieve: where to build it, what to call the image, its settings, two lent folders, one door, a health check, and the command.

SHOW: End card, deliverable 2b (Conny's name): "No configuration = every `${…}` in the base and mock files has a `:-`
fallback (or is `${HOME}`); `:?` appears only in the optional cloud and cross-encoder sheets." Tag MEASURED (`grep -n
'\${' … | grep -v ':-'` → only `${HOME}`, line 22). TEAM NOTES `3-one-command-mock-mode.md:17`.
SAY: And here is your workstream's requirement, no configuration, written in two characters. Every variable in the main file and the mock file, apart from your home folder, has a fallback, a colon and a dash. So a stranger needs no dot env file at all.

---

## S12 · Light switches — `s12_profiles.py` · `ProfileSwitchboard`

SHOW: `ProfileSwitchboard`: the nine cards on a dark board, four WHITE switches at the bottom: "no profile",
`pipeline`, `smoke`, `*`. Each switch flips with its real terminal line typed beside it (MEASURED, sorted):
`config --services` → `retrieve web`; `--profile pipeline` → the six jobs + `retrieve web`; `--profile smoke` →
`retrieve voice-smoke web`; `--profile '*'` → all nine. Lit cards: 2 → 8 → 3 → 9.
SAY: So how do nine services become two? Profiles. A profile is a light switch on a group of services. With no switch on, Compose sees two services, retrieve and web: the whole app. The pipeline switch adds the six jobs. The smoke switch adds the smoke test. The star turns everything on.

SHOW: The mock line typed: `docker compose -f docker-compose.yml -f docker-compose.mock.yml config --services` →
`retrieve web`. The rule card from the compose header (`docker-compose.yml:2, 5`): "a service with `profiles:` starts
only when its profile is on, or when you name it on the command line".
SAY: The rule is short. A service with a profile starts only when its switch is on, or when you name it on the command line. So the pipeline and the smoke test still exist, still build, and run when asked by name. They just never start by accident.

SHOW: Before/after toggle: the board on 11-22 (no switches at all; nine cards lit; GOLD coins on `data`…`kb-sync` and
`voice`), then 11-23 (`3fa3d40`, Conny's lane on the ribbon): the switches appear, seven cards go dark. TEAM NOTES
chip: the workstream guide's row "A grader's first command must start only the app". Then `just build`
(`justfile:9-10`): "builds with both profiles on, so `just run` never uses a stale image".
SAY: This is the change from the opening. Before November twenty-third there were no switches, so every card was lit. Your commit added them, and seven cards went dark. It also made just build turn both switches on, so the pipeline never runs from a stale image.

SHOW: Quick check q9 card: "`docker compose run --rm --no-deps data whoami`, no `--profile`. Does `data` start?" → at
"Yes.": "Yes: naming a service on the command line starts it, whatever its profile."
SAY: Quick check: you run the data service by name, with no profile switch on. Does it start? Yes. Naming a service on the command line starts it, whatever its profile.

---

## S13 · Doors, names and lent folders — `s13_doors.py` · `LaptopAtUp`

SHOW: `LaptopAtUp` builds: a GREY laptop frame; inside, the dashed GREY outline "Docker Desktop's Linux VM"; inside
that, a PINK-bordered box "Compose network `<project>_default`" with `retrieve` (door 8080) and `web` (door 8765).
On the laptop's macOS edge two PINK doors `127.0.0.1:8080` and `127.0.0.1:8765`; a small PINK "Docker Desktop port
forwarder" carries each across the VM outline (PURPLE INFERRED: `lsof -iTCP:8080 -sTCP:LISTEN` on a Mac should show
a Docker process, not python).
SAY: Now the two running boxes and how you reach them. On a Mac, the containers live inside Docker Desktop's hidden machine, so a request to one two seven dot zero dot zero dot one, port eighty eighty, is most likely picked up by a Docker Desktop forwarder and carried inside, then through the publish rule to the container.

SHOW: The publish rule `"127.0.0.1:8080:8080"` splits into three PINK tokens: host IP · host door · container door (E1
chip). Inside each container a label "listening on `0.0.0.0` = every network card of this apartment"
(`src/web/Dockerfile:13-14`). The café stranger outside the laptop: an arrow bounces off the laptop wall. Course
chip "AC215 L4 21:43, 22:56".
SAY: Inside, each server listens on every network card of its own apartment. The publish rule decides who outside can knock. It has three parts: the laptop's address, the laptop's door, and the container's door. Ours says only this laptop, so a stranger in the café bounces off. Zero dot zero dot zero dot zero inside the box does not open anything to the café. The publish rule does, and ours does not.

SHOW: Browser tab (WHITE) → `127.0.0.1:8765` → `web`. Inside, `web` → PINK name tag "retrieve → 172.x.x.x (Docker
DNS)" → `retrieve:8080` (`docker-compose.yml:145`, `CAREONEX_RETRIEVE_URL: http://retrieve:8080`). A ghost arrow
from `web` to `localhost:8080` loops back into `web` itself and ends at a closed door. Chip "L10 17:46: a name is not
localhost".
SAY: Names. Inside the Compose network, retrieve is a hostname, so web calls H T T P colon retrieve, port eighty eighty, and Docker's own phone book finds the address. Localhost inside web means web itself, where nothing listens on eighty eighty.

SHOW: Two GREY folders at the laptop's edge, `~/.aws` and `./data`, with tunnels through a GREY "file sharing" band
across the VM outline into both containers: `~/.aws` labelled "rw: token refresh (E5)", `./data` → `/data`
"intakes, reports". A GREEN intake JSON appears in `/data/intakes` inside `web` and, at the same instant, in
`./data/intakes/` on the laptop: "one folder, two names"; a git-ignore stamp. Course chip "AC215 L3 11:29".
SAY: And folders. Two laptop folders are lent to the boxes. Your AWS sign-in, read and write so the token can refresh, and never baked into an image. And the data folder, where a callback request the agent saves lands straight on your disk.

SHOW: Quick check q10 card: "Inside `web`, `localhost:8080` → refused. Inside `retrieve`, the health check's
`127.0.0.1:8080` → works. Why both?" → at "Localhost": "`localhost` / `127.0.0.1` always means this container. Only
retrieve listens on 8080."
SAY: Quick check: inside web, localhost port eighty eighty is refused. Inside retrieve, the health check calls the same address and it works. Why both? Localhost always means this container. Only retrieve's own server listens on eighty eighty.

---

## S14 · just up, second by second — `s14_up.py` · `UpTimeline`

SHOW: The recipe `justfile:12-18` as a code panel; `LaptopAtUp` shrunk above; the `UpWaitTimeline` axis 0 → ≈ 16 s
below. Part 2 tracker: `just up` lit. Station 1: the line `aws sts get-caller-identity` lights; a WHITE badge ✓ on the
laptop, before Docker; failure text beside it: "Sign in first: aws sso login --profile careonex-team". Tag READ IN
CODE; TEAM NOTES ("exits 0 in 16 s", `49d9253`); INFERRED (per-second composition).
SAY: Now press Enter on just up and watch about sixteen seconds. First, on the laptop itself, before Docker does anything: one free question to Amazon, who am I? If your sign-in has run out, just up stops right here and tells you to sign in.

SHOW: Station 2: `docker compose up --build --wait retrieve web`: bar "build: CACHED ×2". Station 3: "network
`<project>_default` created". Station 4: `retrieve` starts as `app`, mounts attached, `careonex-retrieve serve` →
uvicorn on `0.0.0.0:8080`; the startup log line; note "no AWS call yet: the Bedrock client is made on the first
lookup" (`app.py:58-62`).
SAY: Then Compose builds both images, which takes a moment when nothing changed, creates the private network, and starts retrieve, as the app user, with its two folders. Uvicorn starts listening on eighty eighty. Retrieve does not call AWS yet. It only makes its Amazon client when the first question arrives.

SHOW: Station 5: the probe, drawn as a small loop inside the BLUE `retrieve` box that never crosses the laptop door: a
one-line Python `urllib` GET of `http://127.0.0.1:8080/health` → 200 → WHITE ✓ "healthy" (`docker-compose.yml:105-109`:
`interval: 5s`, `timeout: 3s`, `retries: 10`; "Python, not curl: the slim image has no curl"). PINK label on the URL:
"127.0.0.1 here = inside retrieve's own apartment". Probe ticks every 5 s on retrieve's lane; the first already ✓
(PURPLE INFERRED until capture L4-e).
SAY: Here is the key idea. A health check is a tiny question Docker asks inside the box every five seconds: are you listening? For retrieve, it is a one-line Python request to its own health address. The first answer, five seconds in, is most likely already yes, and retrieve turns healthy.

SHOW: Station 6: web's lane had a GREY hold bar "waiting for `service_healthy`" (`docker-compose.yml:141-142`); it
releases at retrieve's ✓; `web` starts. A translucent band `start_period: 10s` labelled "grace, not delay". Station 7:
web's probe `/api/status` → always 200 once the bridge listens. Side beat: retrieve greys out; web's heart keeps
ticking WHITE ✓; the JSON field `"retrieval_running": false` flips (`src/web/server.py:51-74`).
SAY: Web was waiting for exactly that. Only once retrieve is healthy does web start, and its own check asks the bridge for its status page. That page answers whenever the bridge is listening. It also peeks at retrieve's door, but only to fill in one field. If retrieve died later, web would stay healthy, and that field would simply say false. Web waits for retrieve only once, at the start.

SHOW: Station 8: "`--wait` returns", the three echo lines: `UI: http://localhost:8765`, `API:
http://localhost:8080/docs`, `Logs: … Stop: just down`. Born-on chips: retrieve's probe 10-04 (Nadir); web's
`service_healthy` 10-19; web's probe and the `127.0.0.1` retrieve door 11-23 (Conny, `49d9253`: "Without it, --wait
returned as soon as the container started…"). The dark lane "first AWS call" (ORANGE dashed lines to "Bedrock KB",
"Nova Sonic") stays dark all through; it lights only at the very end, labelled "when someone asks a question".
SAY: Dash dash wait means: do not give me my terminal back until every box says yes. Before your change, web had no health check, so dash dash wait returned as soon as the container started, and a browser test could race a page that was not listening yet. Now it returns with two addresses. And notice the lane that stayed dark the whole time: no call to AWS at all.

PONDER(8 s, "just up says healthy.\nYour first question fails: 'Token has expired'.\nContradiction?")

SHOW: Answer card: "No. Health checks never call AWS. The sign-in was checked once, on the laptop, and an 8-hour
session can run out between two commands (E5)." Terminal line `aws sso login --profile careonex-team`. Tag TEAM NOTES
(`README.md:142`).
SAY: No contradiction. Healthy means listening, nothing more. It does not mean your sign-in is still valid, or that the knowledge base exists, or that Nova will answer. Those are checked at the first question, by design, so a health check never costs money and never fails because of a hiccup at Amazon. Sessions last eight hours: sign in again, and ask again.

---

## S15 · just demo: a dress rehearsal — `s15_demo.py` · `OverlaySheets`

SHOW: Tracker: "sign-in check" swapped for "mock sheet". The recipe `justfile:24-28`: `docker compose -f
docker-compose.yml -f docker-compose.mock.yml up --build --wait` (no `sts` check, no service names). `docker-compose.yml`
as an opaque card; a transparent sheet `docker-compose.mock.yml` slides over it from the right. "Later files win": a
key on the top sheet replaces the one below. Two small dashed edge cards, unexplained: "cloud sheet: deleted 11-26,
see E8" · "cross-encoder sheet: see E7, E8".
SAY: Now your other recipe, just demo. It skips the sign-in check, and it lays a second file over the compose file, like a transparent sheet. Sheets stack, and the later sheet wins wherever they disagree. Two more sheets exist in the repository; episodes seven and eight open those.

SHOW: The mock sheet's keys light one by one (`docker-compose.mock.yml:11-21`, shown WITHOUT the header comment):
`CAREONEX_MOCK: "1"` on both · `CAREONEX_RETRIEVE_RERANK: none` · `CAREONEX_VOICE_PROVIDER: fake` · `CAREONEX_KNOWLEDGE_MODE:
rag` · `volumes: !reset []` on both. Born-on chip: 11-23, `cabdaab` (mock retrieve), `eacd413` (fake provider),
`e1c28af` (the file and `just demo`), all Conny.
SAY: Think of it as a dress rehearsal: the real stage, real lights, real actors, and two stand-ins for the stars who cost money. The sheet does three things. It turns on mock mode, it picks the fake voice provider, and it empties the list of lent folders.

SHOW: Split screen `just up` | `just demo`: the same two BLUE boxes. On the demo side the ORANGE boxes turn dashed
"FAKE": "Knowledge Base → `mock_corpus.json`, 14 passages" and "Nova → a scripted caller". Lock 1: the `~/.aws`
tunnel is bricked up (`volumes: !reset []`, "an override would otherwise merge lists; reset clears them"; Compose
2.24.4+). Lock 2: inside `retrieve`, a tripwire across the door to AWS: `config.session()` → RED `RuntimeError("CAREONEX_MOCK=1:
mock mode must not create an AWS session")` (`src/retrieve/careonex_retrieve/config.py:21-24`). Tag MEASURED (0 `~/.aws`
mounts in the rendered mock config, 2 in the base).
SAY: Emptying that list is the first lock: your AWS sign-in never even enters the box. The second lock is in retrieve's code. In mock mode, any attempt to create an Amazon session raises an error instead. Two locks on the same door.

PONDER(8 s, "Either lock alone keeps AWS out.\nWhy build two?")

SHOW: Answer: lock 1 "keeps the credentials out of the box"; lock 2 "catches any other route: environment variables,
a future mount, a sheet someone edits later". Then the header comment appears as the bonus (`docker-compose.mock.yml:7`):
"`CAREONEX_MOCK=1` is set here and nowhere else, so a stray value in someone's `.env` never changes `just up`." Tag
MEASURED (`grep`: set only in the mock file).
SAY: Defence in depth. The first lock keeps the credentials out. The second catches code that finds credentials some other way, or a sheet someone edits later. And the switch itself is set in exactly one file, so a stray line in someone's dot env can never turn just up into a demo.

SHOW: The rehearsal plays on the demo half. The page's mic sends half a second of audio (counter to 16,000 bytes); the
fake records the scripted YELLOW question "What is the income limit for MLTSS in New Jersey?"; one real POST travels
PINK `web → retrieve:8080/retrieve` with the body `{"query": "What is the income limit for MLTSS in New Jersey?",
"top_k": 5, "search_mode": "baseline", "program": "MLTSS"}`; retrieve's mock search scores 14 passages by word overlap;
the top five slide back with scores `0.733, 0.6, 0.533, 0.533, 0.467` (MEASURED, `checks/mock_scores.py`); first
passage "New Jersey home-care program limits for 2026 … $2,982 per month"; the fake says "Mock mode: I found 5
passages…" and plays a 0.6 s tone.
SAY: Now press the call button. After half a second of any sound, the fake caller asks our question: what is the income limit for M L T S S in New Jersey? Then one real request travels from web to retrieve, by name, over the Compose network. Retrieve scores its fourteen bundled passages by shared words and sends back the top five. The fake answers with a short tone.

SHOW: A two-column card "real | fake". Real: browser, page, WebSocket and every message type, the bridge, the tool
call, the HTTP request, retrieve's validation and response shape, both health checks, Docker. Fake: Nova (a scripted
turn, a tone), the Knowledge Base (14 bundled passages, word overlap); no `~/.aws`; no AWS anywhere. CI badge: the
system job runs the same two files (`COMPOSE_FILE: docker-compose.yml:docker-compose.mock.yml`) and refuses to test
unless `/api/status` says `mock: true` (`ci.yml:199, 209-211`). One-line errata card: "mock intakes are not kept (no
`/data` mount; INFERRED)". TEAM NOTES chip (`e1c28af`): "no AWS profile, empty HOME: healthy in 15 s".
SAY: Everything except Nova and the knowledge base is real: the page, the bridge, the tool call, the H T T P request, both health checks, Docker itself. C I's system test runs exactly these two files. You checked it with no AWS profile and an empty home folder: healthy in about fifteen seconds. One small catch: with no data folder lent, a callback saved during a demo most likely disappears with the container.

---

## S16 · Recap and test yourself — `s16_recap.py` · `Recap`

SHOW: The Part 1 tracker and the Part 2 tracker light end to end while set-piece thumbnails replay: apartment →
layer stack → spotlight → service table → relay → switchboard → laptop → timeline → sheets.
SAY: One line of code changes one layer, then one image, then one container behind walls, behind a door on your laptop. Nine services, eight images, two by default, one service ever on AWS: retrieve, as a heavier deploy image. Our training script also ran there, inside AWS's own container. Two start. Neither costs a cent until someone asks a question, and with one extra sheet, nothing touches AWS at all.

SHOW: "Test yourself" card (no tracker), nine short questions (BRIEF "Recap"): 1 container vs VM on Linux / a Mac /
Fargate · 2 which chunk layers rebuild for `chunker.py`, for `uv.lock`; why `web` differs · 3 `pyproject.toml` vs
`uv.lock`, `--frozen` · 4 why `web` builds from `src/`; one file not in its image · 5 "What are your microservices?"
with 9, 8, 2, 1 · 6 why `just run` passes `--no-deps` · 7 what profiles change; which command `3fa3d40` made safe ·
8 real vs fake in `just demo`; the two locks · 9 which syntax would break 2b in `docker-compose.mock.yml`. Chips: "see
E8" (the shelf and the taxi), "see E11" (CI builds the same 8 images), "see E12" (a stranger's clone).
SAY: Pause here and try these. The answers, and eight free exercises you can run on your own laptop, are in the exercises file named in the video description.

SHOW: Last frame: the M4 deliverable row "2b · Containerized, one command, no configuration · Conny" (`README.md:224`),
WHITE text, Conny's colour on the name.
SAY: That is deliverable two b: containerized, one command, no configuration. And it is yours.
