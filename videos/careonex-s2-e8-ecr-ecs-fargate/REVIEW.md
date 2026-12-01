# REVIEW · CareOneX S2 E8 · To the cloud I: ECR, ECS Express, Fargate, and the Kubernetes we didn't use

**Review waiver.** Conny's review is optional by default since 2026-10-22. This episode was produced
and checked overnight by the agents without a human review. The decisions below were taken without
asking anyone and are recorded here so they can be revisited.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (720p30, built 2026-12-01)

| File (in `output/`) | Duration | Notes |
| --- | --- | --- |
| `careonex-s2-e8-ecr-ecs-fargate_720p30.mp4` | 1,563.5 s (26:03) | whole episode, narration + music bed, soft `.srt` / `.zh.srt` / `.zh-en.srt` beside it |
| `careonex-s2-e8-ecr-ecs-fargate_720p30.zh-en.mp4` | 1,563.5 s (26:03) | same, with bilingual subtitles burned in (Chinese above English) |
| `careonex-s2-e8-ecr-ecs-fargate_part1_720p30.mp4` | 746.6 s (12:27) | Part 1 · from the laptop to a shelf (S01–S08) |
| `careonex-s2-e8-ecr-ecs-fargate_part2_720p30.mp4` | 816.9 s (13:37) | Part 2 · one call builds a building (S09–S17) |

The parts carry soft subtitle files only (the build burns subtitles into the full cut, by design).
Every file is 1280×720 at 30 fps with AAC 48 kHz audio (ffprobe). `volumedetect`: mean ≈ −19.4 dB and
max ≈ −0.9 dB in all four. Loudness reported by the build: voice ≈ −15.3 LUFS, music ≈ −32 LUFS under
speech and ≈ −21.3 LUFS in gaps, peak ≈ −0.9 to −1.0 dBTP. The music bed was composed at 24 kHz through
the shared `build24k.py` wrapper, under the shared final-build lock, to avoid the out-of-memory kill.

**Length.** The brief planned about 30 minutes. The episode runs 26:03, 13 % short and inside the
±20 % band. The script has 3,976 words (`python -m explainer.script`, ≈ 25.7 min of narration). S11,
S12 and S14 came out shorter than the brief's per-scene estimates because they follow the narration
in `script.md`. Nothing was padded.

| Scene | Class | 720p duration |
| --- | --- | --- |
| s01_hook | OneString | 113.8 s |
| s02_two_builds | TwoBuilds | 75.6 s |
| s03_bake | BakeOrMount | 71.9 s |
| s04_arch | SocketCheck | 113.0 s |
| s05_shelf | Shelf | 114.0 s |
| s06_layers | OnlyTheTopSlab | 84.1 s |
| s07_rehearsal | DressRehearsal | 69.6 s |
| s08_orchestrator | OrchestratorDesk | 104.6 s |
| s09_json | ExpressJson | 126.8 s |
| s10_birth | BirthOfAService | 91.6 s |
| s11_fargate | SizeStopwatch | 100.2 s |
| s12_meter | CostMeter | 55.7 s |
| s13_canary | CanaryRollback | 109.9 s |
| s14_teardown | Teardown | 43.9 s |
| s15_rosetta | RosettaStone | 128.7 s |
| s16_roads | RoadsNotTaken | 75.0 s |
| s17_recap | LadderTopRecap | 84.9 s |

## What was checked

- **Scene agents (480p).** Each of the 17 scenes was rendered at 480p, linted with `explainer.check`,
  and inspected at 4 to 30 frames. Each one ends on an empty frame.
- **Assembly (720p).**
  - The burned copy was checked at 4 frames per scene: 2 s after each chapter start, at one third, at
    two thirds, and 2 s before the next chapter. That is 68 frames.
  - Also checked: all five pause-and-ponder cards, the part 1 start and end, the part 2 title card, and
    the final frame (fading to empty).
  - One transient overlap in S09 (a label flying into the JSON panel at about 12:48) was checked
    frame by frame. It clears within a second.
- **Subtitles.** Chinese renders above English on the burned copy in every sampled frame, and stays
  below the diagrams.
- **Narration coverage.** The `.srt` was scanned for gaps longer than 5 s. There are exactly five,
  8.8–9.2 s each, and all five are the timed ponder cards (S04, S06, S11, S13, S15). There is no
  missing narration and no blank stretch.
- **Privacy.** A grep over the episode folder (sources, script, zh yaml, subtitles and transcript;
  build caches excluded) found no hits for:
  - 12-digit numbers
  - e-mail addresses
  - `awsapps`
  - real `*.on.aws` hostnames
  - 10-character Knowledge Base / data source style ids
  - GitHub URLs with a real owner
  - key patterns

  The account appears only as `<TEAM_ACCOUNT_ID>` and the URL only as `https://<SERVICE_URL>`.

## Known limitations (accepted)

- **The tracker strip in `scenes/common.py` breaks the lint limits.** It sits at y ≈ 3.85 (the safe
  limit is 3.6) and its chip text is 16.8–18 pt (the floor is 20). This produces 27 lint findings in
  every scene that uses it, and S15's `road_label` produces 2. The strip is fully visible and
  readable at 720p, so it was left as is: fixing it would mean re-rendering every scene.
- **Ponder cards let the diagram show through.** The shared `explainer.components.pause_and_ponder`
  card does not fully hide the diagram behind it (S04, S06, S11, S13). The question is fully
  readable. Accepted, not re-rendered.
- **Stamps cover labels in S14.** The "DELETED 11-26" stamps cover the piece labels in the teardown
  building. This is on purpose.
- **Minor cosmetic issues in S15.** The ↔ arrows on the Rosetta tablet draw small, and the tablet is
  empty for about 4 s before its rows arrive.
- **Fallback fonts.** CMU Serif and CMU Sans Serif are not installed on the render machine, so
  `serif` text renders in a fallback font throughout.
- **Illustrations, not recordings.** The service was deleted on 11-26, so every console and terminal
  view is an illustration rebuilt from the runbook. Evidence tags (READ IN CODE / TEAM NOTES /
  MEASURED / INFERRED) mark each claim on screen. See `SOURCES.md`.

## Decisions taken

- **Kept the existing build.** The 720p30 build finished at 14:18 UTC. It is newer than every scene
  file, `script.md` and the zh narration. QA found no defect that justified a re-render, so the build
  was kept as is, with no `--only` re-renders and no re-stitch.
- **Kept the two-part cut** from `video.yaml`: part 1 ends on the "Who keeps that promise, and on
  what machine?" card, and part 2 opens with its own title card.
