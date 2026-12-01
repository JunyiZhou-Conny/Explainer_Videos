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

## Simulated target-viewer QA (full draft, 2026-12-01)

Content gate 5 (AGENTS.md), kept separate from the technical checks above. Viewer simulated: Conny, who knows Python
and RAG well and is new to infrastructure, AWS and front/back-end. Method: script.md read scene by scene against the
timed subtitles of the full 720p draft (`output/careonex-s2-e2-codebase-map_720p30.srt`, 475 cues; none longer than
9 s or 100 characters, none out of order) and a 2×2 contact sheet of frames at 15 / 38 / 62 / 85 % of every scene
of `output/careonex-s2-e2-codebase-map_720p30.mp4`. Every on-screen number was re-added against the brief
(15 / 28 / 52 / 5 %, 3,118 / 5,971 / 11,057, voice 3,403 = 1,307 + 526 + 637 + 276 + 657, tests 12,331, retrieve
55 / 27 / 18 %, M4 +531 / +1,589 ≈ 1 : 3); all agree. Timestamps are the full-episode draft's.

| Timestamp | Scene | Kind | Finding | Fix or decision |
| --- | --- | --- | --- | --- |
| 25:48 | S14 Recap | wrong | "The library pipeline, retrieve and voice were born on October fourth" while the birth-certificate table on screen (and S10) puts `src/validate`, one of the five library steps, on 10-19. | Narration now says "Four of the library's five steps, retrieve and voice were born on October fourth…"; zh line and the scene's `wait_until` anchor updated; s14 re-rendered at 480p and checked. |
| 26:51 | S14 Recap | wrong | "The answers are in the exercises file" / on screen "answers: exercises.md", but the episode had no `exercises.md` (Codex finding on `s14_recap.py:194`). | Wrote `exercises.md`: answers to the six "Test yourself" questions, the four extra questions from the dropped ponders, and the brief's nine exercises with expected results. |
| 10:50 | S05 Two drawers | confusing | "Only the first four are live", with a "live" brace over the first band, while S01 (00:49) said the providers we don't use today (OpenAI, ElevenLabs, fake: all in that first band) stay dark. A careful viewer sees a contradiction. | Narration now: "Only the first four kinds can be live, and even the first carries providers we don't use today."; zh line updated; s05 re-rendered at 480p and checked. |
| 02:52 | S02 Three jobs | confusing | "it runs only when a teammate types just run" can be heard as plain English ("just run"); someone new to the tooling may miss that `just` is a command runner. | Left: E0 introduces `just` (`just ui-cloud`, `just demo`) and S07 shows `$ just run` in a terminal. Noted for the series glossary. |
| 08:15 | S04 Switchboard | confusing | "It enters at post retrieve": "post" is HTTP jargon for a back-end newcomer. | Left: S01 (02:04) has already called it "one HTTP request to the retrieve container", and the pink track is labelled `POST /retrieve`. A re-voice for one word was not worth it. |
| 00:54 | S01 One in four | polish | The "dark on a call · 1,174 lines" call-out covers the chunk/docs tiles and clips the "≈ 65 % lit" label for ~6 s. | Left as is; the call-out is the point of that moment. |
| 09:27 | S04 Switchboard | polish | The yellow token sits on the "none" label of the reranker switch while the train passes. | Left. |
| 17:14 | S09 Two springs | polish | The TEAL highlight outlines on the thumbnail treemap cross the small `voice` / `retrieve` labels (already listed under known limitations). | Left. |
| 19:00 | S10 10-19 | polish | For ~0.5 s the validate box flying into the chunk → kb-sync chain passes over the fading "③ 20:13 the merge" line. | Left (transition only). |
| 22:33 | S11 November | polish | "grew … by two thirds": 12,155 → 20,623 is +70 %. | Left; "about two thirds" is within rounding for the ear and the exact numbers are on screen. |
| 23:42 | S12 M4 week | polish | The dashed "socket" outline around the `fake` ProviderSpec crosses its text lines. | Left. |
| 15:26 / 17:17 | S08 / S09 | polish | Conny is addressed as "you" in S08 and S12 but as "Conny" in S09 ("two beads of Conny's"). | Left; both read naturally. Also fixed the script header's pronoun for Conny (not on screen). |

Count: 2 wrong (both fixed), 3 confusing (1 fixed, 2 left with reasons), 7 polish (noted, left).

After the narration changes: `explainer.check` OK for `s05_drawers.py TwoDrawers` and `s14_recap.py Recap` (empty
stage at the end), both re-rendered at 480p and inspected at four frames each, and
`check_narration(…, 'zh')` prints `[]`. To get there, the zh file also gained `say:` forms (bracket-free spoken
text) for 17 lines whose display text glosses a term in （）; they are unused while E2 has no zh narrator and do
not change any subtitle.

**The 720p draft sent on 2026-12-01 predates these fixes** (S05 and S14 narration, `exercises.md`). The released
cut is rebuilt from source by CI, so it carries them; the files in `output/` here are the old draft.
