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

## Simulated target-viewer QA (full draft, 2026-12-01)

AGENTS.md content gate 5. This pass answers the Codex P1 finding on this file: the earlier checks sampled frames, but
nobody had watched the whole draft as its audience.

**The viewer** is Conny. She knows Python and RAG well, and she is new to infrastructure, AWS and the front/back-end
split.

**Method.**

- Went scene by scene through `script.md` together with `output/transcript.md` and the timed
  `output/careonex-s2-e8-ecr-ecs-fargate_720p30.srt`, all 17 scenes.
- Looked at frames from the burned 720p draft, `output/careonex-s2-e8-ecr-ecs-fargate_720p30.zh-en.mp4`. That was 4
  frames per scene (68 frames) at 20 %, 45 %, 70 % and 90 % of each chapter.
- Checked each claim against `BRIEF.md`, `SOURCES.md` and the team runbook (`deploy/retrieve/README.md` on
  `milestone4`).

Timestamps refer to the 720p draft, not to the rebuilt cut.

| timestamp | scene | kind | finding | fix or decision |
| --- | --- | --- | --- | --- |
| 18:40–19:10 | S13 | wrong | The timeline says Express "waits three more minutes before it retires the old task", and the second band is drawn as idle "watching". AWS documents that after the 3-minute canary bake **all traffic shifts to the new task**, and the old one stands by for the second 3 minutes. Codex P2. | **Fixed.** SAY now says "Then it moves all the traffic to the new task, and keeps watching for three more minutes, with the old task still standing by. Only then does it retire the old task." The animation switches the streams and the pie to 100 % at that word, the second band is ORANGE "100 % · 3 min", and the old task is marked "standing by". zh line realigned (6 sentences). |
| 20:05–20:20 | S13 | wrong | The errata card "A bad image that passes /health takes at most the canary's 5 % before it is rolled back" promises protection the deploy does not give. Such an image takes 100 % for up to 3 more minutes. Rollback needs failing requests, and wrong answers with a 200 never trip it. Codex P2. | **Fixed.** New SAY and card: "5 % for 3 min, then 100 % for 3 min". A mini track shows a YELLOW and an ORANGE band under the detector, then a GREY dashed "after: roll back by hand". Notes: "rolled back only if requests fail (> 1 % in 2 of 3 minutes)" and "a wrong answer with a 200 never trips it". zh realigned. |
| ≈ 25:05 | S17 | wrong | The errata chip repeats "‘a bad image never takes traffic’ → at most the canary’s 5 %". | **Fixed:** "→ 5 % for 3 min, then 100 %". |
| ≈ 25:50 | S17 | confusing | "Pause and test yourself with the questions on screen", but the answers exist nowhere. `script.md` promised an `exercises.md` that had not been written. | **Fixed.** Wrote `exercises.md`: the nine answers checked against the brief, plus the two S13 questions and the brief's exercises 1–7 and 9. The card now has a line under it: "answers and hands-on exercises: exercises.md, in this episode's folder". |
| ≈ 19:45 | S13 | confusing | The 00:25 branch draws the thin 5 % stream being cut. That suggests the rollback happened in the canary phase, which is not recorded. | **Fixed (cheap).** The PURPLE note now reads "what tripped it, and when, is not recorded". Narration unchanged. |
| ≈ 15:05 | S10 | confusing | "It used the account's ready-made private network", while the same scene shows a public HTTPS address. The runbook says the default VPC's *public* subnets, so "private" misleads a newcomer. | **Fixed.** SAY now says "the default network that every AWS account comes with", and the box reads "the account's default network (E9)". zh realigned. |
| ≈ 0:35 | S01 | polish | "Send the key in a header": a header is not explained for someone new to HTTP. | Left. E9 sends one real request through the building and shows the header. |
| ≈ 12:50 | S09 | polish | The by-hand list ("a listener, a target group…") names a listener that is never explained. | Left. It is a one-breath list of what Express saves you, and E9 covers listeners. |
| ≈ 11:55 | S08 | polish | The new "TASK DEFINITION 1′" card stacks on the old one for a moment, slightly offset, which looks like an overlap. | Left. It is the intended "a new form on top" motion and it clears. |
| ≈ 16:45 | S11 | polish | The P4 ponder card lets the 2-vs-4 vCPU table show through behind it (known shared-component limitation). | Left, as already recorded above. |
| ≈ 4:40 | S04 | polish | Spoken "docker build x" for `buildx`. The screen spells `docker buildx build`, so it reads fine. | Left. |
| ≈ 24:45–25:30 | S17 | polish | The errata chips scroll one at a time under the TF card while the TF answers are being read, which splits attention. | Left. The chips are secondary and each one stays for about 2 s. |

**Gaps found and not changed** (understandable as they stand for this viewer): S02, S03, S05, S06, S07, S12, S14,
S15 and S16. Each core idea there has its mechanism on screen, and the jargon (registry, tag, digest, layer, task,
service, ALB, Fargate) is introduced before it is used.

**Counts:** 3 wrong, 3 confusing, 6 polish. All wrong and confusing items are fixed at the source.

**Rendering after the fixes.** S10, S13 and S17 were re-linted (only the known tracker findings remain) and
re-rendered at 480p, and frames were checked:

- S13: the 100 % shift, "standing by", the end of the timeline, the 00:25 note, the errata mini-track and the CD box.
- S17: the new errata chip and the answers line.
- S10: the default-network box.

The first S13 render put "10.6 min" on top of the "100 % new" label. The label now fades out as the measurement
appears. The "wrong answer with a 200" note was moved off PURPLE, which this series reserves for INFERRED. After that
re-render, no overlap or clipping remains in the frames checked.

**zh alignment.** `check_narration` reports no missing, stale or sentence-count problems. It still lists about 420
*spoken-form* warnings (brackets, Latin words absent from a zh TTS glossary). These have been there since the first
draft. They only matter for a Chinese narrator, and this episode has none: zh is subtitles only, with `（English）`
glosses by convention. The changed lines add one: the Latin word "AWS" in the new S10 line, which is the same kind of voice-only warning.

`tools/release_episode.py --preflight` passes.

## Codex review findings (PR, 2026-12-01)

- **P1, REVIEW.md: full-draft viewer QA missing.** Done; see the section above.
- **P2, s13_canary.py:329: unconditional five-percent guarantee.** Real. Fixed in S13 (timeline and errata card), in
  the S17 errata chip, in `script.md` and the zh yaml, and in SOURCES.md, which gains a row citing AWS's Express update
  documentation and a note that the brief's errata 13 wording is superseded.

## The 2026-12-01 720p draft predates these fixes

The 720p30 files in `output/` were built at 14:18 UTC on 2026-12-01 and sent to Conny that day. They predate
everything in the two sections above:

- the S13 canary and errata fixes
- the S17 errata chip and answers line
- the S10 network wording
- `exercises.md`

The released 1080p cut is rebuilt by CI from the committed sources, so it carries the fixes. The scene durations in
the table at the top are those of the draft; S13 grows by about 18 s with the new narration.
