# E12 · Milestone 4 decoded: review

Conny's review is optional by default since 2026-10-22 (the waiver). Every decision below was taken
overnight (2026-12-01) without asking, so that a watchable video exists by morning.

**The 720p draft sent on 2026-12-01 predates the fixes below** (the PR-review pass and the simulated-viewer QA
pass). The files in `output/` are that draft. The released cut is rebuilt by CI from the committed sources, so it
carries these fixes; the durations in the table below are the draft's and may move by a second or two.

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

## PR review (GitHub Codex, 2026-12-01)

| Finding | Verdict | What was done |
| --- | --- | --- |
| `video.yaml:35` (P2): the Bilibili description promises a "Terraform 演练" and the tags classify it as Terraform, while S07–S08 drill a teaching fellow's questions | Not reproducible on the current source | `description_zh` already says 「再模拟助教（TF）可能提出的问题、练习如何作答」 and `tags_zh` has no Terraform tag (grep over the folder finds "terraform" only in the brief's Kubernetes/IaC grep). The root cause, though, is real: "TF" was never spelled out. Fixed in the viewer-QA pass below (S07 narration and title card, the zh line, and the English scene and part titles in `video.yaml`) |

## Simulated target-viewer QA (full draft, 2026-12-01)

Viewer: Conny, who knows Python and RAG well and is new to infrastructure, AWS and front/back-end. Pass over the
whole 720p draft (`output/careonex-s2-e12-milestone4-decoded_720p30.mp4`, 27:13), scene by scene: `script.md`
read against the timed subtitles (`output/*_720p30.srt`), and frames pulled with ffmpeg at 20/40/60/80 % of every
scene plus close-ups at each suspect moment (≈ 60 frames). Facts were checked against the brief's SOURCES table.
Timestamps are in the full draft.

| Timestamp | Scene | Kind | Finding | Fix or decision |
| --- | --- | --- | --- | --- |
| 00:00–01:44 | S01 | — | Hook works: the stranger's path, then the dead `<SERVICE_URL>` and the stale README line. Facts match the brief | none |
| 03:50 | S02 | confusing | "It made the wait flag mean usable": `--wait` only flashed by in S01's terminal line; a newcomer may not know it is the flag of `docker compose up` | Left: the same line names the health check on web, and E6 tells `--wait` in full. Not worth a narration change and a re-render |
| 04:53 | S03 | polish | The MEASURED tag sat on top of the word "diagrams" beside card 1 (the 777 / 14 / 4 column) | **Fixed**: the tag now sits under the numbers (`s03_cards_doc_page.py`, step 3) |
| 06:57–09:40 | S04 | polish | The card row keeps the "2b" outline yellow while cards 3, 4 and 5 are open | Left |
| 08:20 | S04 | — | A blank grey box mid-move is the Talk card growing; it fills a second later | none |
| 12:02 | S06 | polish | The E1, E5 and E9 chips show doubled for about half a second while they are re-highlighted | Left (a cross-fade, never legible as two labels) |
| 13:54–13:59 | S06 → S07 | confusing | "TF" is never expanded. S01 says "teaching fellow", the S06 caption says "Now the TF starts asking", and S07 opens with "The TF drill". In an infrastructure episode TF easily reads as Terraform (the PR reviewer read it exactly that way) | **Fixed**: S07 narration now says "The TF drill, TF as in teaching fellow"; the title card's subtitle reads "TF = teaching fellow · ten questions · thirty seconds each"; zh line 「助教（TF，teaching fellow）问答演练。」; the English titles of S07, S08 and part 2 in `video.yaml` say "teaching-fellow (TF) drill" |
| 14:37 | S07 | polish | In card 1's thumbnail the small "14" passage stack pokes past the thumbnail's frame | Left |
| 18:59 | S08 | polish | Card 8 ("Why no Kubernetes?") points at `design.md:244-250`, which says what runs where, not why there is no Kubernetes; the brief names no better single file | Left |
| 20:08, 20:27 | S08 | polish | "IAM change" is used without saying what IAM is | Left: E5 introduced IAM and the permission set, and S10 repeats that only the account owner can make the change |
| 22:17–22:40 | S09 | polish | The freeze and the Canvas hash are told in the past tense, while the on-screen hash stays the placeholder `<final full hash>` (G1 not captured) | Left, as the brief asks: S09 is "how a submission is checked", reusable for M5 |
| 27:03 | S11 | confusing | "Test yourself with the questions on screen, and take these answers into the room": eight questions, and no answers anywhere | **Fixed**: `exercises.md` written (the eight answers, the five ponder answers, the brief's ten exercises); the Test-yourself card gets a footer "answers: exercises.md, in this episode's folder" |

No **wrong** items: every number and claim in the narration (container counts, 14 checks, 653/654 tests, coverage,
the four doc-vs-code sentences, the $6/day service deleted 11-26, the talk's 15 minutes) matches the brief.
Counts: 0 wrong, 3 confusing (2 fixed, 1 left), 7 polish (1 fixed, 6 left).

Checks after the fixes: `explainer.check` passes for S03, S07 and S11 (0 OUT, 0 SMALL, empty last frame); each
was re-rendered at 480p and looked at (the moved tag, the new title-card subtitle, the card footer) with no
overlap. `check_narration(..., 'zh')` prints `[]`: the zh lines whose spoken form tripped the voice rules
(brackets, underscores; this episode has no Chinese voice) got bracket-free `say:` forms, the subtitles are
unchanged. `release_episode.py --preflight` passes.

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
