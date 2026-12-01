# REVIEW · CareOneX S2 E7 · One training run: we paid for 319 seconds of GPU, and the model learned for 44

**Review waiver.** Conny's review is optional by default since 2026-10-22. This episode was produced
and checked overnight by the agents without a human review. The decisions below were taken without
asking anyone and are recorded here so they can be revisited.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (720p30, built 2026-12-01)

| File (in `output/`) | Duration | Notes |
| --- | --- | --- |
| `careonex-s2-e7-training-run_720p30.mp4` | 1,606.2 s (26:46) | whole episode, narration + music bed, soft `.srt` / `.zh.srt` / `.zh-en.srt` beside it |
| `careonex-s2-e7-training-run_720p30.zh-en.mp4` | 1,606.2 s (26:46) | same, with bilingual subtitles burned in (Chinese above English) |
| `careonex-s2-e7-training-run_part1_720p30.mp4` | 866.6 s (14:27) | Part 1 · the job (S01–S08) |
| `careonex-s2-e7-training-run_part2_720p30.mp4` | 739.6 s (12:20) | Part 2 · the gate and the way into a call (S09–S16) |

The parts carry soft subtitle files only (the build burns subtitles into the full cut, by design).
Every file is 1280×720 at 30 fps with AAC 48 kHz audio (ffprobe). `volumedetect` on the full cut:
mean −19.4 dB, max −1.0 dB. Loudness reported by the build: voice ≈ −15.3 LUFS, music ≈ −32 LUFS under
speech and ≈ −21.3 LUFS in gaps, peak ≈ −0.95 dBTP. The music bed was composed at 24 kHz through the
shared `build24k.py` wrapper, under the shared final-build lock (it waited for the E9 build to finish).
The `*.nomusic.mp4` and `*.music.wav` files in `output/` are build intermediates.

**Length.** The brief planned about 32 minutes (≈ 4,260 words). The episode runs 26:46, about 16 %
short and inside the ±20 % band. The script has 4,199 words (`python -m explainer.script`, ≈ 27.1 min
at its rate estimate); Kokoro at speed 0.95 speaks faster than the brief's 1.3× allowance for diagrams
assumed. Nothing was padded.

| Scene | Class | 720p duration |
| --- | --- | --- |
| s01_hook | TrainingTimelineHook | 67.8 s |
| s02_gap | RankingGap | 82.6 s |
| s03_readers | TwoReaders | 101.2 s |
| s04_data | TenRows | 159.7 s |
| s05_request | RequestBody | 107.8 s |
| s06_kitchen | Kitchen | 81.2 s |
| s07_drawers | OptMlDrawers | 141.4 s |
| s08_metrics_wandb | PrintToGraph | 124.8 s |
| s09_fences | TwoFences | 144.8 s |
| s10_pipeline | PipelineDAG | 99.5 s |
| s11_gate | GateScoreboard | 83.3 s |
| s12_cache | CacheRerun | 68.0 s |
| s13_approved | ApprovedFolder | 64.5 s |
| s14_bake | ModelConveyor | 50.2 s |
| s15_lookup | OneLookup | 121.6 s |
| s16_recap | Recap | 107.6 s |

## What was checked

- **Scene agents (480p).** Each of the 16 scenes was rendered at 480p, linted with `explainer.check`
  (no OUT / SMALL findings reported), and inspected at 6 to 10 frames, with fixes re-rendered and
  re-checked. Every scene ends on an empty frame. Before the final build, every 480p render was
  confirmed newer than its scene file.
- **Assembly (720p).**
  - The burned copy was checked at 6 frames per scene: 2 s after each chapter start, at 20 %, 40 %,
    60 %, 80 %, and 2 s before the next chapter. That is 96 frames.
  - Also checked: the S08 stretch around 13:34–13:44 (a near-empty frame at 60 % turned out to be a
    clean transition into the Job 1 leak beat), the S03 ponder card, the end of part 1, the start of
    part 2, and the last frame of the full cut (the "Test yourself" card fading out).
- **Subtitles.** Chinese renders above English on the burned copy in every sampled frame and stays
  below the diagrams.
- **Narration coverage.** The `.srt` was scanned for gaps longer than 5 s. There are exactly five,
  8.8–9.4 s each, and all five are the timed pause-and-ponder cards (S03, S08, S09, S11, S15). There is
  no missing narration and no blank stretch.
- **Privacy.** A grep over the episode folder (brief, script, scenes, zh yaml, sources, subtitles and
  transcript; build caches excluded) found no hits for:
  - 12-digit numbers
  - e-mail addresses
  - the SSO portal domain
  - real `*.on.aws` hostnames
  - Knowledge Base / data source style ids (10 upper-case letters and digits)
  - GitHub URLs with a real owner, `AKIA` key patterns
  The account appears only as `<TEAM_ACCOUNT_ID>`, AWS's DLC registry account as `<AWS_DLC_ACCOUNT>`,
  the KB id as `<KB_ID>`, the W&B entity as `<WANDB_ENTITY>`. No job or execution ARNs are shown.
  (`goepo9l2z0d6` on screen in S13 is a pipeline execution id, not an account number.)

## Known limitations (accepted)

- **No live AWS capture.** Captures A4 (describe-training-job) and A5 (list-pipeline-executions) were
  not run. The billing window carries an INFERRED · A4 tag, the training-log lines and CloudWatch
  points are ILLUSTRATION panels, and the executions list comes from `docs/milestone3/pipeline.md`.
  If Conny captures them, S01, S07, S11 and S12 can be refreshed.
- **Ponder cards let the diagram show through.** The shared `pause_and_ponder` card does not fully hide
  the diagram behind it (most visible in S11, over the scoreboard). The question is fully readable.
- **Minor cosmetic points, not re-rendered:**
  - S03: the small "fine-tune" arrow label touches the right edge of the MiniLM model card.
  - S08: "the key never leaves the laptop" sits close under the laptop drawing.
  - S13: the "open item" line sits near the right safe edge (x ≈ 6.5) but is not clipped.
  - S14 last beat: the "ECR → ECS (E8)" door label sits close to the first person icon.
  - S04: in the balance-scale beat the 1,722 side visibly tips before the ×1.94 weight levels it; this
    is the intended animation, not a defect.
- **Fallback fonts.** CMU Serif and CMU Sans Serif are not installed on the render machine, so `serif`
  text renders in a fallback font.
- **Illustrations, not recordings.** No SageMaker, CloudWatch or W&B console is shown; every console
  and terminal view is a schematic. Evidence tags (READ IN CODE / TEAM NOTES / MEASURED / INFERRED /
  ILLUSTRATION) mark the claims on screen. See `SOURCES.md`.
- **Brief open questions left as the brief decided.** Authorship stays "built under your objective"
  (no "you pressed the button"); the Sussex public office numbers are shown as in slide 5; five timed
  ponders kept; the "laptop-trained twin" wording kept for the `/rerank` and `/retrieve` examples; the
  4.6 GB processing image is not mentioned.

## Decisions taken

- **One full build, no re-renders.** The 720p30 build (rendered from scratch, 15:24–15:44 UTC) passed
  QA; no defect justified an `--only` re-render or a re-stitch.
- **Kept the two-part cut** from `video.yaml`: part 1 ends on the "parked questions" card of S08, and
  part 2 opens directly on S09 (two fences).
- **Wrote `exercises.md`.** The S16 card says "answers: exercises.md", and the file did not exist. It now
  holds the seven Test-yourself answers (from the facts in `SOURCES.md`) and the brief's eight laptop
  exercises, unchanged.
- **Wrote `SOURCES.md`** from the brief's SOURCES table, plus the list of errata the episode states.
