# REVIEW · CareOneX S2 E2 · 21,154 lines: what every folder is for, and how it grew

**Review waiver.** Conny's review is optional by default since 2026-10-22. This episode was produced
and checked overnight by the agents without a human review; the decisions below were taken
without asking and are recorded here so they can be revisited.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (720p30, built 2026-12-01)

| File (in `output/`) | Duration | Notes |
| --- | --- | --- |
| `careonex-s2-e2-codebase-map_720p30.mp4` | 1,646.0 s (27:26) | whole episode, narration + music bed, soft `.srt` / `.zh.srt` beside it |
| `careonex-s2-e2-codebase-map_720p30.zh-en.mp4` | 1,646.0 s (27:26) | same, with bilingual subtitles burned in (Chinese above English) |
| `careonex-s2-e2-codebase-map_part1_720p30.mp4` | 900.0 s (15:00) | Part 1 · the map (S01–S07) |
| `careonex-s2-e2-codebase-map_part2_720p30.mp4` | 746.0 s (12:26) | Part 2 · the story (S08–S14) |

Audio: AAC 48 kHz stereo in every file. Loudness reported by the build: voice ≈ −15.3 LUFS, music
≈ −32.6 LUFS under speech and ≈ −21.3 LUFS in gaps, peak ≈ −0.9 to −1.1 dBTP. The music bed was composed at
24 kHz (the shared `build24k.py` wrapper, to avoid the 48 kHz out-of-memory kill) and resampled.

Length: the brief planned ≈ 1,870 s (≈ 31 min); the episode is ≈ 27.4 min, inside the ±20 % band.
Script: 4,139 words (`python -m explainer.script`), 14 scenes; the brief's S04b is `s05_drawers.py`
here, so the brief's S05–S13 are `s06`–`s14`.

| Scene | Class | 720p duration |
| --- | --- | --- |
| s01_one_in_four | OneInFour | 141.4 s |
| s02_three_jobs | ThreeRooms | 162.1 s |
| s03_drawer | ServiceDrawer | 170.6 s |
| s04_switchboard | Switchboard | 150.8 s |
| s05_drawers | TwoDrawers | 58.9 s |
| s06_rest_of_tree | RestOfTree | 142.0 s |
| s07_pipeline_strip | PipelineStrip | 74.3 s |
| s08_before | BeforeHistory | 85.2 s |
| s09_two_springs | TwoSprings | 129.8 s |
| s10_ten_nineteen | TenNineteen | 174.0 s |
| s11_november | November | 89.4 s |
| s12_m4_week | MFourWeek | 115.4 s |
| s13_read_history | ReadHistory | 52.7 s |
| s14_recap | Recap | 99.6 s |

## What was checked

- Every scene in `video.yaml` exists, passes `python -m explainer.check` (no OUT findings; the only
  SMALL findings are the kit `terminal()` title-bar text, decoration the kit owns) and ends on an
  empty stage.
- All 14 scenes rendered at 720p30. Four frames per scene (3 %, 35 %, 65 %, 97 %) plus extra frames
  at dense moments were inspected for overlap, clipping and off-frame text.
- `ffprobe`: one H.264 video and one AAC 48 kHz audio stream in each output; durations above.
- Whole-video scan with `blackdetect` (near-empty frames ≥ 3 s) and `silencedetect` (≥ 8 s below
  −45 dB). The ≈ 9 s silences are the designed ponder timers (S02, S03, S04, S06, S10); the 32 s
  quiet ending is the "Test yourself" sequence (six questions with timer bars, by design). Near-empty
  stretches of 3–5 s are scene openings and fades.
- Burned copy: frames checked mid-episode; the Chinese line sits above the English line under the
  picture, both legible.
- Privacy grep over the episode folder (12-digit numbers, e-mail addresses, `awsapps`, `on.aws`
  hostnames, Knowledge Base ids, `github.com/` handles, API-key shapes): no hits. The S3 bucket is
  shown as `ac215-program-kb-<TEAM_ACCOUNT_ID>`; repositories as `<owner>/…`; people by first name.

## Defects found and fixed in assembly

1. **S11 November**: "two branches, not merged (back to them in a moment)" overlapped
   "+ SageMaker for Milestone 3". Moved the note right (x 0.0 → 1.3); re-rendered.
2. **S12 M4 week**: in the ci.yml "three names" card, the source text touched the TEAM NOTES tag and
   the tag then touched the "?" column. Re-spaced the three columns; re-rendered.
3. **S04 Switchboard**: ≈ 6 s with only one pink line on an empty stage while the narration says
   "picture every request as a train on a switchboard". Added a caption
   "every request is a train: one way in, three switches" that fades out when the first switch
   appears; re-rendered.

The parts and the full video were then re-stitched with `--no-render` (under the shared build lock).

## Known limitations (left as is)

- S06: the hatched "tests" strips under the treemap tiles touch the small numbers of `web 835` and
  `extract 681`; the kb-sync strip deliberately runs past the treemap edge (its tests outweigh its
  code). Cosmetic.
- S02: the "docs page 982 · root config 26 · 5 %" footnote box is tight around its text. Cosmetic.
- S09: the highlight outlines on the thumbnail treemap cross the small `voice` / `retrieve` labels.
- The two parts have soft subtitle files (`.srt`, `.zh.srt`, `.zh-en.srt/.ass`) but the build burns
  the bilingual copy only for the full episode.
- Optional live captures (L-E2-1…6, G2–G4 in the brief) were not run; every on-screen number is the
  brief's MEASURED / READ IN CODE value at `b75a300`. INFERRED claims are tagged on screen with the
  way to settle them (exercise 6 for the ≈ 20 % "actually runs" figure; ask Nadir for why `main`
  was restarted).

## Decisions taken without asking

- Kept the brief's two-part split exactly at S07 | S08 (map | story).
- Accepted ≈ 27.4 min instead of the brief's ≈ 31 min: the scenes ran shorter than the brief's
  × 1.3 estimate, nothing was cut.
- Built from the 24 kHz music wrapper (memory), as the shared production guide requires.
