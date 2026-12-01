# REVIEW · CareOneX S2 E10 · Watched and billed

**Review waiver.** Conny's review is optional by default since 2026-10-22. The agents produced and checked this
episode overnight, without a human review. Every decision below was taken without asking anyone and is written down
here so it can be revisited.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (720p30, built 2026-12-01)

| File (in `output/`) | Duration | Notes |
| --- | --- | --- |
| `careonex-s2-e10-watched-and-billed_720p30.mp4` | 1,535.4 s (25:35) | whole episode with narration and a music bed; soft `.srt`, `.zh.srt` and `.zh-en.srt` files beside it |
| `careonex-s2-e10-watched-and-billed_720p30.zh-en.mp4` | 1,535.4 s (25:35) | the same, with bilingual subtitles burned in (Chinese above English) |
| `careonex-s2-e10-watched-and-billed_part1_720p30.mp4` | 903.8 s (15:04) | Part 1 · one lookup, watched (S01–S09) |
| `careonex-s2-e10-watched-and-billed_part2_720p30.mp4` | 631.6 s (10:32) | Part 2 · one dollar, followed (S10–S17) |

- ffprobe: every file is 1280×720 at 30 fps, H.264, with AAC 48 kHz audio.
- volumedetect on the full cut: mean −19.4 dB, max −0.9 dB.
- Loudness reported by the build: voice −15.3 LUFS; music −32.0 LUFS under speech and −21.3 LUFS in the gaps; peak −0.9 dBTP.
- The music was composed at 24 kHz through the shared `build24k.py` wrapper, under the shared final-build lock.
- Scenes were rendered at 720p first, outside the lock (render only, which uses little memory). The stitch, music and burn then ran with `--no-render` under the lock.
- The parts carry soft subtitle files only. The build burns subtitles into the full cut only, by design.

**Length.**
- The brief planned about 30 minutes (Part 1 ~16 min, Part 2 ~14 min). The episode runs 25:35, 15 % short and inside the ±20 % band.
- The script has 4,004 words (`python -m explainer.script`, ≈ 25.8 min of narration). Nothing was padded.
- Part 2 is 10:32 against a planned ~14 min. Its scenes follow the narration in `script.md` and came out tighter than the brief's per-scene estimates. S10 (42 s) and S12 (54 s) are the shortest.

| Scene | Class | 720p duration |
| --- | --- | --- |
| s01_hook | PolitelyWrong | 117.0 s |
| s02_five_words | FiveWords | 108.2 s |
| s03_two_lines | TwoLines | 91.5 s |
| s04_funnel | TheFunnel | 159.3 s |
| s05_dashboard | Dashboard | 72.9 s |
| s06_percentiles | HundredDots | 78.9 s |
| s07_tripwires | Tripwires | 101.5 s |
| s08_email | TheEmail | 94.6 s |
| s09_light_dark | LightAndDark | 79.7 s |
| s10_five_prices | FivePrices | 42.5 s |
| s11_coin_slot | CoinSlot | 72.0 s |
| s12_meters | StopwatchAndTaxi | 53.8 s |
| s13_reconcile | Reconcile | 128.0 s |
| s14_budgets | SmokeNotSprinklers | 117.7 s |
| s15_idle | StillBilling | 74.4 s |
| s16_checklist | CostChecklist | 97.1 s |
| s17_recap | Recap | 46.0 s |

## What was checked

- **Scene agents (480p).**
  - All 17 scenes were rendered at 480p and linted with `explainer.check`.
  - The only lint findings left are 6 SMALL hits on the "$" glyph inside the series coin in S17. That glyph is an icon, not text.
  - Each scene was inspected at 6 to 18 frames and ends on an empty frame.
- **Assembly, per scene (720p).**
  - 4 frames per scene: 2 s in, one third, two thirds and 2 s before the end. That is 68 frames.
  - `blackdetect` on every scene, looking for blank stretches over 2.5 s.
- **Assembly, burned full cut.**
  - Frames 2 s before and 2 s after each of the 16 chapter boundaries: 32 frames.
  - Frames at each of the 6 narration gaps longer than 5 s, and the final frame.
- **Subtitles.** In every sampled frame of the `.zh-en.mp4`, Chinese renders above English, at the bottom edge and below the diagrams.
- **Narration coverage.**
  - The `.srt` has 480 cues, running from 0:00 to 25:30.
  - Gaps over 5 s:
    - four pause-and-ponder cards: 7:08, 13:06, 21:25 and 24:17;
    - a 5.9 s hold on the "which alarm catches which failure" table at 11:42;
    - the Part 2 title card at 15:00.
  - All six gaps are intended.
- **Chapters** (`output/chapters.txt`) match the 17 scene titles. The Part 2 seam lands at 15:03 as planned.
- **Privacy grep** over the episode folder, excluding the render caches. It looked for: 12-digit numbers, e-mail addresses, `awsapps`, `on.aws` hostnames other than `<name>.ecs.us-east-1.on.aws`, Knowledge Base-style ids and `github.com/<handle>`.
  - No hits in `script.md`, `i18n/`, `scenes/`, `video.yaml`, `SOURCES.md`, `exercises.md` or the generated `.srt`/`.ass`/`transcript.md`.
  - The account id, ARNs, hostname and KB id appear only as placeholders, and teammates by first name only.

## Fixes made during assembly

1. **S01: a 4.5 s empty frame (about 1:36–1:40)** while the narrator says "Her monitoring asks three questions, not one."
   - The cause: the three questions only appeared on their own sentences.
   - The fix: the three questions now fade in as dim ghosts with the "3 questions, not 1" label on that first line. Each one lights up when it is spoken.
   - S01 was re-rendered at 720p, re-linted (OK) and re-checked with `blackdetect` (no blank left). The episode was then re-stitched.
2. **`exercises.md` was missing.** The recap's "Test yourself" card and S16 both point viewers to `exercises.md`. It was created from the brief's "Test yourself" and "Exercises" sections. It has the same read-only commands and the same privacy notes.

## Known limitations (accepted)

- **Ponder cards overlay the diagram.** Their background is opaque, but at P2 (13:06, S08) and P3 (21:25, S14) the card hides part of the diagram behind it. The hidden parts are the load-balancer box and the left edge of the $200 bar. The question is readable, and the diagram returns when the card leaves.
- **S05 dashboard.** In the "Rerank latency" panel, the "deadline 1000" and "p95 alarm 800" labels sit close together. They touch but stay legible.
- **S06.** While the average counter tweens (for example 435 → 570), digits blend for a few frames. It settles to a clean number.
- **S12 stopwatch.** The hand at rest covers the small "0" on the dial for about a second.
- **S03 and S09.** The scene agents left two small cosmetic issues in each. They were not visible in the sampled 720p frames, so they were left alone.
- **S09 uses a deliberate overlap.** The "DELETED 11-26" stamp and the design-doc quote are placed over the dimmed AWS account box on purpose.
- **Illustrations, not captures.** Every CloudWatch, Billing and Cost Explorer view is a schematic illustration, because the service was deleted on 11-26. The 1,003 ms fallback timing is illustrative. Each is tagged on screen and listed in `SOURCES.md`.
- **Open questions in the brief stay open.** The INFERRED claims tagged A11, A14, A15 and A16 (log streams, exact hours billed, what survived the teardown) need a live read-only capture by Conny or Nadir. The video says so on screen.

## Decisions taken without asking

- **Final build path.** Scenes were rendered at 720p outside the lock, then the 24 kHz wrapper ran `--no-render` under the lock. This kept the lock free while scenes rendered.
- **S01 fix.** The empty stretch was fixed with ghosted labels rather than by changing the narration. `script.md` and the zh yaml were not touched during assembly.
- **`exercises.md`.** It was written verbatim from the brief rather than rewritten, because the brief is the fact-checked source.

## Simulated target-viewer QA (full draft, 2026-12-01)

Viewer simulated: Conny (knows Python and RAG well; new to infrastructure, AWS and front/back-end). Method: every scene of
`script.md` read against the timed subtitles (`output/*_720p30.srt`), with 3 frames per scene (51 frames, at 30 %, 55 % and
80 % of each chapter) pulled from `output/careonex-s2-e10-watched-and-billed_720p30.mp4`, plus full-size frames at the dense
moments (S09 map, S14 ponder). The GitHub Codex findings file for this PR was empty, so there was nothing else to triage.

Result: **1 wrong, 3 confusing, 6 polish.** The wrong item and all three confusing items were fixed at the source.

| timestamp | scene | kind | finding | fix or decision |
| --- | --- | --- | --- | --- |
| 25:20 | S17 Recap | wrong | The narration says "the answers are in this episode's notes" and the card says "answers: exercises.md", but `exercises.md` held only the 13 questions, with no answers. | **Fixed.** Added an "Answers" section to `exercises.md`, checked against `BRIEF.md` and `SOURCES.md`. Also removed the brief's leftover headings ("answers in `exercises.md`", "on her laptop"). No private data. |
| 09:51 | S06 percentiles | confusing | "Then one more step, to four slow in a hundred", but the count goes from 6 to 4 and two dots move on screen. A careful viewer counts the dots and the words don't match. | **Fixed.** SAY now reads "Then two more dots come back, to four slow in a hundred…". zh line updated (再移回两个点…), anchor in `s06_percentiles.py` renamed, SHOW note updated. The 95 / 5 knife edge is still skipped on purpose (brief, exercise 6a). |
| 14:13 | S09 light/dark | confusing | "four hundred errors, like a bad key" sounds like a count of 400 errors, not the 4xx status class. | **Fixed.** SAY now reads "client errors, the four hundreds, like a bad key". The zh line now reads 客户端错误，也就是 4xx. |
| 24:50 | S17 Recap card | confusing | Card question 7 ("95 at 300 ms, 5 at 3 s: average? p95?") asks for p95 at exactly the knife edge the video avoided. | **Fixed in `exercises.md`.** Answer 7 explains it: nearest rank gives 300 and NumPy's linear method gives 435. The card itself was left unchanged, because it matches the brief's question. |
| 19:16 | S13 reconcile | polish | "about a third of its real cost": $50/month is 27–29 % of $170–185 per 30 days. "Under a third" would be more exact. | Left as is: it is a fair spoken rounding. |
| 21:25 | S14 ponder | polish | The ponder card says "The taxi ran 11-12 → 11-26", but S13 starts the meter on 11-11 at 23:04 UTC. | Left as is: under an hour's difference, and the card is about 11-20. |
| 06:40 | S04 dimension | polish | The step from "one line per value" to "that's why every alarm names the value it watches" is quick for an infra newcomer. | Left as is: the `--dimensions` card on screen makes the link. |
| 14:00 | S09 map | polish | The "SearchLatency" label under Bedrock KB touches the right edge of the dashed AWS-account box. | Left as is: legible. |
| 16:58 | S12 stopwatch | polish | The dial numbers (0 / 500 / 1000 seconds) are sparse and unusual for a stopwatch. | Left as is: the readout "319 s · $0.065" carries the point. |
| 13:06, 21:25 | S08, S14 ponders | polish | The ponder card is nearly opaque, but labels behind it faintly show through (already listed under Known limitations). | Left as is. |

Checks after the fixes:
- `explainer.check` reports OK for S06 (`HundredDots`) and S09 (`LightAndDark`). Both end with 0 visible mobjects.
- Both scenes were re-rendered at 480p. Frames at 40 s, 46 s and 52 s (S06) and at 30 s, 36 s and the end (S09) are clean: two dots move, the counter reads 4 / 100, p95 flips to 300, and the 4xx door is on the map.
- `check_narration(..., 'zh')` now prints `[]`. Before, it printed 262 spoken-form lints, all about a Chinese *voice* this episode does not use; none was an alignment problem. To clear them:
  - added `i18n/zh/glossary.yaml`, which holds only `allowed_spoken_latin` and no `terms:`, so other episodes' subtitle line breaking is unchanged;
  - added `say:` spoken forms without the （gloss） brackets to 26 lines.
  
  The displayed subtitles are unchanged.

**The 720p draft sent on 2026-12-01 predates these fixes.** The files in `output/` (built 2026-12-01 16:06–16:22) still say "one more step" and "four hundred errors". They also come before the answers in `exercises.md`. The released 1080p cut is rebuilt by CI from the committed sources, so it carries the fixes. The 720p files were not rebuilt here.
