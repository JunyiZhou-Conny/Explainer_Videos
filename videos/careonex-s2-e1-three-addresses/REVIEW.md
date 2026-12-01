# REVIEW · CareOneX S2 E1 · One program, three addresses

**Review waiver:** Conny's review is optional by default since 2026-10-22. This episode was produced
overnight by agents (scene agents in four batches, then one assembly/QA agent) and has not been
reviewed by a person.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (720p30, built 2026-12-01 with `e0tools/build24k.py -q m --jobs 2`, music seed 1)

| File (`output/`) | Duration | Audio |
| --- | --- | --- |
| `careonex-s2-e1-three-addresses_720p30.mp4` (clean, with music) | 1367.7 s = 22:48 | AAC 48 kHz |
| `careonex-s2-e1-three-addresses_720p30.zh-en.mp4` (bilingual subtitles burned in) | 1367.7 s = 22:48 | AAC 48 kHz |
| `careonex-s2-e1-three-addresses_part1_720p30.mp4` (S01–S06, one machine) | 698.4 s = 11:38 | AAC |
| `careonex-s2-e1-three-addresses_part2_720p30.mp4` (S07–S11, many machines) | 669.3 s = 11:09 | AAC |

Also written: `.nomusic.mp4` versions, `.srt` (en), `.zh.srt`, `.zh-en.srt/.ass` for the whole episode and
each part, `chapters*.txt`, `transcript.md`. Loudness: voice −15.3 LUFS, music −32.3 LUFS under speech,
−21.3 LUFS in gaps, peak −0.87 dBTP. The parts have soft subtitle files but no burned `zh-en.mp4` copy;
the burned bilingual copy exists only for the full episode.

## Length

Narration 3,465 words (≈ 22.4 min by `explainer.script`). The final runtime of 22:48 is about 16 % under
the brief's ~27 min target, so it stays inside the ±20 % band. Scene runtimes follow the Kokoro narration
of the current script. Nothing was cut for time. S08 (3:03 vs a planned ~4:18) and S10 (1:22 vs ~1:50)
are the scenes that run shortest against the brief.

| Scene | Starts | Length |
| --- | --- | --- |
| S01 Three addresses, one request | 00:00 | 1:27 |
| S02 A program is a process | 01:27 | 1:40 |
| S03 Ports are numbered doors | 03:07 | 1:27 |
| S04 Loopback vs every interface | 04:34 | 2:52 |
| S05 Anatomy of an HTTP request | 07:26 | 2:25 |
| S06 Status codes as a vocabulary | 09:51 | 1:47 |
| S07 Names: DNS | 11:38 | 2:28 |
| S08 Three ways to talk | 14:06 | 3:03 |
| S09 Who may knock | 17:09 | 2:49 |
| S10 A sealed envelope | 19:58 | 1:22 |
| S11 Recap and test yourself | 21:20 | 1:28 |

## What was checked

- All 11 scenes in `video.yaml` exist and render at 480p (scene agents) and 720p30 (final build, exit 0).
  Each scene was linted with `explainer.check`. The remaining findings are SMALL labels of 16–18 pt in the
  shared kit's boxes (e.g. "terminal", "LIBRARY", "porter"); they stay readable at 720p.
- ffprobe: H.264 1280×720 and an AAC audio stream on every final mp4. The full-episode durations match
  the sum of the scenes.
- Frames: the assembly agent looked at 4 frames per scene on the burned bilingual copy (start +3 s,
  one-third, two-thirds, end −2 s), 44 frames in all, plus extra frames at 7 s, 428 s, 852–856 s and
  1330–1358 s. The scene agents had already checked at least 3 frames per scene at 480p.
- Subtitles: Chinese renders above English on the burned copy throughout. Chinese glyphs come out
  correctly, and English terms are kept in the Chinese line (e.g. "mock mode", "load balancer").
  There are 336 zh cues and 404 en cues.
- Silence: `silencedetect` on the no-music track finds five gaps of 9–10 s (433, 669, 792, 1018,
  1186 s). These are the Pause-and-ponder timers (verified frame at 428 s); the music bed covers them
  in the music version. No other stretch longer than 6 s is silent.
- Privacy grep over the episode folder (scripts, yaml, scenes, subtitle files, transcript): no
  12-digit numbers, no e-mail addresses, no `awsapps`/SSO portal, no real `*.ecs.*.on.aws` host, no
  KB/data-source ids, no keys. The cloud address is always `<SERVICE_URL>`, and keys are `<API_KEY>`.
  The terminal prompt reads `you@mac:~$`, which is a generic prompt and not an address. The only
  "sso" hit is the brief's `aws sso login --profile …` exercise text, which is a profile name and not
  a portal URL.

## Fixes made during assembly

- S11: the `key?` chip at the Fargate door overlapped the "FARGATE TASK" label in the recap diagram.
  It was moved to the left of the door (`s11_recap.py:104`), re-previewed at 480p before the final
  build, and is clean in the final.

## Known limitations (cosmetic; left as is)

- S04: the "RETRIEVE CONTAINER · own network card" title touches the right edge of its box, and the
  pink "residents only 127.0.0.1" stickers sit close to the 8080/8765 door labels.
- S08: a "you interrupted" chip briefly overlaps the browser box. S10: the travelling envelope passes
  over the `web` label (in motion only).
- S11: the "443" door label touches the load-balancer box edge.
- The first ~2 s of S08 and a few scene openings are near-empty while the stage builds.
- INFERRED facts (Compose network name, `localhost:8080` refused inside `web`, `retrieve` not resolving
  on the Mac, TLS ending at the load balancer, PID 1) carry a PURPLE INFERRED tag on screen. They are
  settled by live captures L1/L1b/L1c/L7 in the brief, which have not been run.
- No burned bilingual copy for the two parts (the build only burns the full episode); use the full
  `zh-en.mp4` or load the part `.zh-en.srt/.ass` files.

## Decisions

- Kept the narration-driven length (22:48) instead of padding S08 to the brief's length. It is inside
  ±20 %, and adding narration overnight would have risked new sync and overlap defects.
- Used the 24 kHz music wrapper and the shared build lock, as the production guide asks. Music
  succeeded; no `--no-music` fallback was needed.

## Simulated target-viewer QA (full draft, 2026-12-01)

AGENTS.md content gate 5. **Viewer simulated:** Conny, who knows Python and RAG well and is new to infrastructure,
AWS and front-end/back-end. **Material:** `script.md` read scene by scene against the timed subtitles
(`output/careonex-s2-e1-three-addresses_720p30.srt`) and frames from the burned bilingual draft
`output/careonex-s2-e1-three-addresses_720p30.zh-en.mp4` at 10, 40, 75, 150, 175, 250, 265, 330, 400, 408, 500, 560,
640, 690, 780, 830, 870, 900, 990, 1100, 1180, 1240, 1265, 1300, 1330 and 1345 s (at least one per scene, two or more
for every scene but S01's cold open). Timestamps refer to that 2026-12-01 draft.

| Timestamp | Scene | Kind | Finding | Fix or decision |
| --- | --- | --- | --- | --- |
| 02:13 | S02 | confusing | The start-up log is read aloud as "Uvicorn running on zero dot zero dot zero dot zero", but `0.0.0.0` is not explained until S04 (about 3 min later). A newcomer stops at the strange address and loses the next beat. | **Fixed.** Added the sentence "We decode that odd address in a few minutes." (script.md S02, zh line added; anchors unchanged). |
| 01:50 | S02 | polish | "uvicorn holds the door" uses the door picture one scene before S03 defines a port. | Left: the picture explains itself, and S03 defines it 80 s later. |
| 04:05 | S03 | confusing | "Start a second program on eighty-eighty … and Docker says: port is already allocated". Docker prints that only when *Docker* tries to publish the second door. A bare second program would print "address already in use", so a viewer who tries it gets a different error. | **Fixed.** Narration, zh line and the on-screen glyph now say "second container"; the `wait_until` anchor follows. |
| 05:25 | S04 | confusing | "Docker's porter arrives at the container's network card" uses the porter one beat before "Here is the porter at work" introduces it. | **Fixed.** Added "the helper that carries knocks in from the laptop" to that sentence (script.md + zh). |
| 06:48 | S04 | polish | The `docker-compose.yml:101-104` diff panel overlaps the bottom edge of the laptop outline. It stays readable. | Left (cosmetic; joins the S04 items under Known limitations). |
| 07:58 | S05 | polish | The `Host` sticker reads `127.0.0.1:18080` (the measuring listener), while the narration says Compose would put `retrieve:8080`. The arrow and the INFERRED tag explain the gap. | Left. |
| 10:05 | S06 | wrong | The footer "full table: exercises.md" pointed at a file that did not exist (PR finding 4757450915). | **Fixed.** Wrote `exercises.md` with the full nine-row table and its line references. |
| 10:08 | S06 | confusing | "the bridge's origin check" is named eight minutes before S09 introduces Origin. | **Fixed.** The sentence now ends "…, which part two explains." (script.md + zh). |
| 10:39 | S06 | polish | During the tear-off, the AWS error scroll shrinks to about 5 pt text (lint SMALL, in motion only). | Left (it is meant to become unreadable as it is torn off). |
| 13:50 | S07 | polish | The public-phone-book chip abbreviates "LB addresses". | Left: "load balancer" is spoken in the same sentence. |
| 16:28 | S08 | polish | "Ask in writing" is a UI button name read aloud as a phrase, which sounds odd. | Left: the subtitle and the on-screen chip show it as the button's label. |
| 16:50 | S08 | polish | The ponder asks about "a REST letter every 32 ms", but the 32 ms audio chunk is never explained. | Left: the answer does not depend on the number. |
| 17:54 | S09 | wrong | "Browsers write an Origin header on every request a page makes". Browsers leave Origin out of same-origin GET/HEAD requests. They always send it on POST requests and on WebSocket handshakes, the two guarded doors. | **Fixed.** Now "…on a page's POST requests and WebSocket openings, naming the site that made them…" (script.md SAY and SHOW, zh line). |
| 17:58 | S09 | polish | While the narration explains Origin, the white `Origin: http://localhost:8765` sticker sits over the `/api/ask` label and the fence-2 bouncer for a few seconds, before the envelope walks in. | Left (transient; seen again on the 480p re-render). |
| 18:35 | S09 | polish | The close-code-1008-becomes-403 sentence is dense for a newcomer. | Left: the MEASURED panel shows the 403. |
| 22:17 | S11 | wrong | The Test-yourself card and the narration promise "answers + commands: exercises.md", which did not exist (PR finding 4757450915). | **Fixed.** `exercises.md` now has the answers to all eight questions, every quick check and ponder, and the brief's eight exercises with commands (private values replaced by placeholders). |

No findings in S01 (the hook lands: four lines, one red, with a question), S10, or the rest of S11 (the recap replays
each trip with its hops named). **Totals:** 3 wrong (all fixed), 4 confusing (all fixed), 9 polish (left as noted).
Every changed scene was linted, re-rendered at 480p and checked on frames (see below).

## Fixes after the PR review (2026-12-01)

- Codex P1 (gate 5 missing): the section above records the full-draft simulated-viewer pass.
- Codex P2 (`exercises.md` missing): written; both the S06 footer and the S11 card now point at a real file.
- Changed sources: `script.md` (S02, S03, S04, S06, S09), `i18n/zh/narration/s2e1.yaml` (same lines, still
  sentence-aligned: `check_narration` reports no missing, stale, mis-counted or anchor problems; its only remaining
  items are the zh *voice* lints on Latin words and brackets, which were already there and do not apply because this
  episode has no Chinese narrator), `scenes/s03_ports.py` (anchor and the "second container" label).
- Re-rendered at 480p: `s02_process`, `s03_ports`, `s04_loopback`, `s06_status`, `s09_knock`. Lint: no OUT findings;
  the SMALL items are the same as before (18 pt kit labels, and S06's tear-off scroll in motion).
- **The 720p draft sent on 2026-12-01 predates these fixes.** Its narration still has the five old sentences, and it
  has no `exercises.md` to go with it. The released cut is rebuilt from source by CI, so viewers get the fixed version.
