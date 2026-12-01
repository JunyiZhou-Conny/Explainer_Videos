# REVIEW · CareOneX S2 E9 · To the cloud II: one HTTPS request

**Review waiver.** Conny's review is optional by default since 2026-10-22. This episode was produced
and checked overnight on 2026-12-01 by Claude agents without a human watching. Decisions below were taken
without asking and are recorded here so they can be reversed.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (720p30, Kokoro `af_heart` 0.95, music seed 9, 24 kHz music wrapper)

| File (in `output/`) | Duration | Notes |
| --- | --- | --- |
| `careonex-s2-e9-https-request_720p30.mp4` | 23:29 (1409.0 s) | clean, music under voice |
| `careonex-s2-e9-https-request_720p30.zh-en.mp4` | 23:29 (1409.0 s) | bilingual burned copy (Chinese above English) |
| `careonex-s2-e9-https-request_part1_720p30.mp4` | 11:21 (681.2 s) | S01–S07, "getting there" |
| `careonex-s2-e9-https-request_part2_720p30.mp4` | 12:08 (727.9 s) | S08–S14, "who is allowed, and as whom" |

Plus `.nomusic.mp4`, `.srt`, `.zh.srt`, `.zh-en.srt/.ass`, `chapters*.txt`, `transcript.md`.
Every mp4 has one 1280×720 video stream and one audio stream (ffprobe). Loudness from the build: voice
−15.3 LUFS, music −32 LUFS under speech, peak −0.9 dBTP.

**Length.** The brief planned ~27–28 min (3,650 words at 174 wpm × 1.3). Narration is 3,677 words
(`explainer.script`: ~23.7 min at the tool's rate); the final is 23:29, −15 % against the brief's
midpoint, inside the ±20 % band. S11 (127 s vs ~150 s) and S12 (50 s vs ~75 s) are shorter because their
SAY lines are shorter; no filler was added.

## Scene durations (720p30 stitch)

S01 107.8 · S02 107.1 · S03 95.4 · S04 65.3 · S05 63.2 · S06 89.5 · S07 152.8 · S08 175.0 · S09 90.7 ·
S10 121.9 · S11 127.6 · S12 50.0 · S13 75.8 · S14 86.8 seconds.

## What was checked

- All 14 scenes in `video.yaml` exist, lint with `explainer.check` (0 OUT/SMALL reported by the scene
  agents; S10 re-checked by the assembler: 0 problems, ends with 0 visible mobjects) and render at 720p30.
- Frames: 6 per scene at 3/20/38/55/72/90 % of each stitched scene clip (84 frames), plus close-ups at the
  S01 quick-check (74–84 s) and the S10 order beat (46–62 s). Four frames of the burned zh-en copy
  (30, 500, 1000, 1350 s): the Chinese line sits above the smaller English line, bottom centre, readable.
- ffprobe on every output mp4: durations above, audio present.
- Privacy grep over the whole episode folder (scenes, script, i18n, SOURCES, BRIEF, checks, subtitles):
  no 12-digit numbers, no e-mail addresses, no `awsapps`, no real `*.ecs.*.on.aws` host (only
  `<name>.ecs.us-east-1.on.aws`), no 10-character Knowledge Base / data source ids. Clean.

## Defects found and fixed by the assembler

- **S10 · order beat (≈ 15:56–16:06):** the "no key / broken body" label under the travelling envelope
  sat on top of the "key reader" caption for ~10 s. Moved the label above the envelope
  (`scenes/s10_key_reader.py`), re-rendered S10 at 720p30 with `--only`, checked 4 frames, re-stitched
  with `--no-render`.
- The previous assembly attempt had been killed in the music step (`.mp4` was a copy of `.nomusic.mp4` and
  the zh-en burned copy was missing). The re-run completed music, both parts and the burned copy.

## Known limitations (left as is)

- **Two tracker styles.** S01–S03 use a 12-dot tracker with a pink dot and "n/12 · name"; S04–S11 use a
  row of named chips ("stop n of 12"). The shared `e9_tracker()` in `common.py` renders below 20 pt and
  past the safe line, so each scene agent drew its own. Both read clearly; they just do not match.
- S02: the shell code panel loses its leading indentation.
- S03: in the "goes in" moment the letter brushes the envelope edge for about 1 s; in the paint-pot beat
  the "private" labels sit just above the phone line (readable).
- S12: the highlighted `docker-compose.cloud.yml` line runs to the right edge of its yellow box
  (text fully visible).
- Mid-transition frames show brief cross-fades (an old answer line fading under a new card); none stays
  on screen.
- Every cloud frame is an illustration: the service was deleted 2026-11-26. PURPLE INFERRED tags carry
  the M5 capture that would settle them.
- No human has listened to the narration end to end; Kokoro pronunciations of paths and acronyms were
  not spot-checked by ear.

## Decisions

- Final build through the shared 24 kHz music wrapper (48 kHz is OOM-killed on this machine), under the
  shared final-build lock.
- Two parts as planned in `video.yaml` (`part1` S01–S07, `part2` S08–S14); the burned bilingual copy is
  made for the full episode only (the build does not burn the parts).
