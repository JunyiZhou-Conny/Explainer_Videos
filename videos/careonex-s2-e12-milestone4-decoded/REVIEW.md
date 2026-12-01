# E12 · Milestone 4 decoded: review

Conny's review is optional by default since 2026-10-22 (the waiver). Every decision below was taken
overnight (2026-12-01) without asking, so that a watchable video exists by morning.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## What was built

| File (in `output/`) | Duration | Notes |
| --- | --- | --- |
| `careonex-s2-e12-milestone4-decoded_720p30.mp4` | 27:13 (1633.2 s) | full episode, narration + composed music bed |
| `careonex-s2-e12-milestone4-decoded_720p30.zh-en.mp4` | 27:13 (1633.2 s) | same, with the bilingual subtitles burned in (Chinese above English) |
| `careonex-s2-e12-milestone4-decoded_part1_720p30.mp4` | 13:59 (839.1 s) | part 1 · the stranger's path (S01–S06), cut on S06's clean final frame |
| `careonex-s2-e12-milestone4-decoded_part2_720p30.mp4` | 13:14 (794.1 s) | part 2 · the TF drill and what comes next (S07–S11) |
| `*.nomusic.mp4`, `*.srt`, `*.zh.srt`, `*.zh-en.srt/.ass`, `chapters*.txt`, `transcript.md` | | sidecars written by `explainer.build` |

All files are 1280×720 at 30 fps, H.264 + AAC (measured with ffprobe). Brief target: about 29–30 min.
Measured: 27:13 (1633.2 s), inside the ±20 % band (23–36 min). Narration: 4,107 words (`explainer.script`).
Music loudness (build report): voice ≈ −15.3 LUFS, music ≈ −32 LUFS under speech and ≈ −21 LUFS in gaps,
true peak ≈ −0.9 dBTP.

Per-scene durations at 720p (s):

| Scene | Class | s |
| --- | --- | --- |
| s01_first_minutes | FirstMinutes | 104.6 |
| s02_one_sentence | OneSentence | 133.7 |
| s03_cards_doc_page | CardsDocPage | 138.1 |
| s04_cards_ci_tests | CardsCiTests | 207.3 |
| s05_who_can_explain | WhoCanExplain | 60.8 |
| s06_doc_map | DocMap | 194.5 |
| s07_tf_drill_1 | TFDrillOne | 190.4 |
| s08_tf_drill_2 | TFDrillTwo | 307.9 |
| s09_how_checked | HowChecked | 97.1 |
| s10_milestone5 | MilestoneFive | 94.0 |
| s11_recap | Recap | 104.5 |

## What was checked

- **Every scene in `video.yaml` exists and renders.** All 11 pass `explainer.check` (0 OUT, 0 SMALL, and
  each ends on an empty frame). The scene agents previewed each one at 480p first.
- **Frames.** I pulled 4 frames per scene from the 720p scene renders (3 %, 30 %, 55 %, 80 %), 2 per
  scene from the burned copy (scene start + 3 s and + 40 s, from `chapters.txt`), and close-ups around
  every suspect moment, then looked at each one.
- **Subtitles.** The burned copy shows Chinese above English at the bottom, on every frame I checked,
  with no clash with on-screen content (the scenes keep the bottom band free).
- **Audio.** Every output has an AAC stream. `silencedetect` (−45 dB, ≥ 6 s) finds no long silence in
  the full video.
- **Blank stage.** `blackdetect` (pix_th 0.12, ≥ 3 s) over the full video. It flags sparse frames on the
  dark background, so I looked at each hit. Most are sparse title or label frames. The real defects are
  below.
- **Privacy grep** over the episode folder: 12-digit numbers, e-mail addresses, `awsapps`, real
  `*.on.aws` hostnames, KB/data-source ids, `AKIA`, `ghp_`, GitHub user URLs. No hits. The only
  `on.aws` text is the masked `<name>.ecs.us-east-1.on.aws`, and the URL on screen is `<SERVICE_URL>`.
  S05 uses role labels (owner A–F, buddy, another teammate) and never names.

## Defects found at assembly and fixed

1. **S02, the "after" box overlapped (≈ 1:50–1:56 into the episode).** The first move shifted
   data/ingest/extract down one row, straight onto chunk/validate/kb-sync. For about 4 s, three pairs of
   labels sat on top of each other. Afterwards the shrunk pipeline boxes collided with `voice`, which
   showed through the half-opaque curtain. Fix (`s02_one_sentence.py`, step 6): fade the six pipeline
   labels, then shrink those boxes into their own area and move `voice` to its `[smoke]` slot, all in
   the same move that lifts retrieve and web. The narration is unchanged.
2. **All five pause-and-ponder moments (P1 S02, P2 S04, P3 + P4 S08, P5 S10) started on an empty
   stage.** The kit's `pause_and_ponder` shows the card only after the narration. Since the narration
   reads the question aloud, the stage sat empty for 4–10 s each time (worst: P3 ≈ 10 s, P4 ≈ 9 s).
   Fix: two helpers in this episode's `scenes/common.py`, `ponder_show` (the card appears while the
   question is read) and `ponder_drain` (the 8 s timer runs after the voice). The kit and the toolkit
   are untouched.
3. **The final stitch was OOM-killed three times** (exit 137) in the composed-music step (twice at 48 kHz, once at 24 kHz while other episodes were building). A 27-min score
   synthesized at 48 kHz needs about 10 GB, and other episodes were building on the same 16 GB machine.
   Decision: run the build through a wrapper that sets `explainer.music.SR = 24000` before calling
   `explainer.build.main`. This matches the shared production guide's later memory warning
   (`build24k.py`); the successful run peaked at ≈ 10.8 GB RSS on an otherwise idle machine. The music bed is therefore band-limited to 12 kHz; narration is untouched (it is
   resampled for the mix only). At this volume (−32 LUFS under speech) the difference is hard to hear.
4. **The S08 scene render was OOM-killed** in the first `--jobs 2` build. It was re-rendered alone with
   `--jobs 1`.

## Known limitations (left as is)

- **S05 is short** (≈ 61 s against the brief's ≈ 90 s): the narration in script.md is short. It still
  makes its point with role labels.
- **S09 and S10 are shorter than the brief's estimates** (≈ 97 s and ≈ 94 s against ≈ 134 s and ≈ 133 s).
  **S08 is longer** (≈ 309 s against ≈ 262 s). The total is on target.
- **S04, ≈ 8:27–8:38:** for about 10 s only the eight hop headers (mic … back) are on screen while the
  narration introduces them; then the fake/real grid builds. It is sparse, not empty, so I left it.
- **Brief glimpses mid-animation** are left as is: a travelling copy of "skipped" (S09), the 2b card
  filling over a few seconds (S04), a fading grid.
- **The English line of the burned subtitles is small** (the toolkit's standard bilingual layout).
- **`s08_tf_drill_2.py` imports its drill-card helpers from `s07_tf_drill_1.py`.** Renaming s07 breaks
  s08.
- **The "Needs a live capture" items from the brief** (cold first-run time, the stop-retrieve error page)
  stay tagged INFERRED or TEAM NOTES on screen. Nobody ran them tonight.

## How to rebuild

```bash
cd /home/user/junyizhou-conny/explainer_videos
export KOKORO_MODEL_DIR=$PWD/assets/tts-models/kokoro PYTHONPATH=$PWD
# scenes are cached under build/media_m; re-render one with --only <file stem> --render-only --jobs 1
.venv/bin/python <24 kHz wrapper> videos/careonex-s2-e12-milestone4-decoded -q m --no-render
```
The wrapper is three lines: `import explainer.music as mu; mu.SR = 24000; from explainer.build import
main; main(sys.argv[1:])`. Plain `-m explainer.build` works on a machine with ≥ 12 GB free.
