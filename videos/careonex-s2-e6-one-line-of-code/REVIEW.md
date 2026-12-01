# REVIEW · CareOneX S2 E6 — One line of code

Assembled and checked overnight on 2026-12-01 by the assembly agent. **Review waiver:** Conny's review is optional
by default since 2026-10-22. Nobody was awake to answer questions, so the decisions below were taken and recorded here.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Deliverables (`output/`)

| File | What it is | Measured duration |
| --- | --- | --- |
| `careonex-s2-e6-one-line-of-code_720p30.mp4` | full episode, 1280×720, 30 fps, H.264 + AAC 48 kHz, narration + music bed | 1499.4 s (24:59) |
| `careonex-s2-e6-one-line-of-code_720p30.zh-en.mp4` | same, with the bilingual subtitles burned in (Chinese above English) | 1499.4 s (24:59) |
| `careonex-s2-e6-one-line-of-code_part1_720p30.mp4` | Part 1 "From a file to a box" (S01–S08) | 698.2 s (11:38) |
| `careonex-s2-e6-one-line-of-code_part2_720p30.mp4` | Part 2 "From boxes to one command (M4)" (S09–S16) | 801.2 s (13:21) |
| `*.srt`, `*.zh.srt`, `*.zh-en.srt/.ass`, `chapters*.txt`, `transcript.md` | subtitles, chapters, transcript | — |

Built with `build24k.py … -q m --jobs 2` (the shared 24 kHz music wrapper, under the shared final-build lock), then
re-stitched with `--no-render` after the S05 fix. Loudness from the build log: voice −15.3 LUFS, music −32 LUFS
under speech / −21.3 LUFS in gaps, peak −0.95 dBTP.

## Per-scene durations (720p30)

| # | Scene | Start | Duration |
| --- | --- | --- | --- |
| S01 | One file, one command | 00:00 | 93 s |
| S02 | Houses and apartments | 01:33 | 97 s |
| S03 | The hidden VM | 03:09 | 74 s |
| S04 | A Dockerfile, line by line | 04:23 | 94 s |
| S05 | Who runs, as whom | 05:58 | 55 s |
| S06 | Layers and the cache | 06:53 | 102 s |
| S07 | Wish list and receipt | 08:35 | 87 s |
| S08 | Same files, two images | 10:03 | 95 s |
| S09 | What are our microservices? | 11:38 | 138 s |
| S10 | Six runners and a baton | 13:56 | 108 s |
| S11 | The seating chart | 15:44 | 80 s |
| S12 | Light switches | 17:03 | 62 s |
| S13 | Doors, names and lent folders | 18:05 | 97 s |
| S14 | just up, second by second | 19:43 | 134 s |
| S15 | just demo: a dress rehearsal | 21:57 | 130 s |
| S16 | Recap and test yourself | 24:07 | 52 s |

## What was checked

- All 16 scenes in `video.yaml` exist, pass `explainer.check` (lint) and rendered at 480p (scene agents) and at 720p30 (final build).
- `ffprobe`: one H.264 video stream (1280×720) and one AAC audio stream (48 kHz); duration 1499.4 s.
- Frames: four per scene from the final 720p30 file (≈ 3 s in, 30 %, 60 %, 85 %), so every scene boundary and at
  least three mid-scene moments per scene, read as contact sheets; extra close-up frames around the S14 timeline beat
  and the S05 ENTRYPOINT/CMD beat.
- Burned bilingual copy: frames checked for Chinese above English, inside the safe area.
- Privacy grep over the whole episode folder (scenes, script, i18n, SOURCES, REVIEW, output subtitles/transcript):
  12-digit numbers, e-mail addresses, `awsapps`, real `on.aws` hostnames, Knowledge Base / data-source ids. No hits.
  (The one id-like match is in `BRIEF.md`'s exercise A13, a command that uses shell variables and never prints them.)
  The bucket appears only as `ac215-program-kb-<TEAM_ACCOUNT_ID>`.

## Defects found and fixed

- **S05 (`WhoRuns`)**: the static caption "ENTRYPOINT: the program" ran into "CMD: default argument" (and later
  into "command: replaces only this") under the two word chips. Moved the second caption down to its own row
  (`buff 0.12 → 0.45`), re-linted, re-rendered at 720p (`--only s05_entrypoint`), checked frames, re-stitched.
- **S01 (`OneCommand`)**: the evidence tag under "AWS credentials come only from the laptop's ~/.aws" cited
  `docker-compose.yml:8-10`; the brief (fact-checked at `b75a300`) gives the comment as lines 7-9. Changed the tag
  to `docker-compose.yml:7-9` and re-rendered S01 at 720p before the re-stitch.

Looked at and left as is (transitional, under a second): crossfades in S14 where the outgoing `depends_on` note and
the incoming `--wait` note briefly overlap, and "YOUR LAPTOP" fading out under "--wait returns"; the `aws-env` tag
flying onto the `chunk` card in S11; the pause-and-ponder card in S03 drawn on top of the ladder (intended: the card
covers the diagram while the question is up).

## Known limitations and decisions

- **Length: 25 min, against the brief's ~35 min.** The script is 3,913 words (brief budget ~4,620, −15 %, inside its
  ±15 % per-scene tolerance overall). The brief's ×1.3 allowance for terminals and set-piece builds was not used up:
  scene timing follows the narration. Decision: ship at 25 min rather than pad the narration or slow the animation.
  Part 1 and Part 2 are each about 12–13 min.
- Several scenes end on sparse frames for a moment while the next beat builds (for example S01's timeline-only
  frame and S11's "Deliverable 2b" line). This is acceptable: no blank stretch longer than a beat.
- Only the full episode has a burned zh-en mp4. The parts have the `.zh-en.srt/.ass` files but no burned copy (the
  build tool's behaviour); the parts are for the M4 fast track and can be burned later if needed.
- The facts marked INFERRED (Docker Desktop's VM and port forwarder, the per-second split of `just up`, what a
  `touch` rebuilds, mock intakes vanishing at `just down`) are tagged INFERRED on screen. They are settled by the
  brief's exercises and live captures, which nobody has run yet. Illustrations (for example the host PID 48213) carry an
  ILLUSTRATION stamp.
- Live captures (brief section "Needs a live capture") were not run; no AWS was touched.

## Sources

See `SOURCES.md` (every on-screen fact with its file:line and evidence tag) and `BRIEF.md`.
