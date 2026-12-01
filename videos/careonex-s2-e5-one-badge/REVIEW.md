# REVIEW · CareOneX S2 E5 · One badge

**Review waiver:** Conny's review is optional by default since 2026-10-22. This episode was produced, assembled
and checked overnight (2026-12-01) without asking. Every decision below was taken by the production agents.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (measured with ffprobe)

| File (in `output/`) | Duration | Streams |
| --- | --- | --- |
| `careonex-s2-e5-one-badge_720p30.mp4` (clean, with music) | 1587.1 s = 26:27 | 1280x720 video + audio |
| `careonex-s2-e5-one-badge_720p30.zh-en.mp4` (bilingual subtitles burned in) | 1587.1 s = 26:27 | 1280x720 video + audio |
| `careonex-s2-e5-one-badge_part1_720p30.mp4` (S01–S09, "the badge") | 931.7 s = 15:32 | 1280x720 video + audio |
| `careonex-s2-e5-one-badge_part2_720p30.mp4` (S10–S16, "the doors") | 655.4 s = 10:55 | 1280x720 video + audio |

Sidecars: `.srt`, `.zh.srt`, `.zh-en.srt/.ass` for the full cut and both parts, `chapters*.txt`, `transcript.md`,
`.nomusic.mp4` copies. The parts have subtitle files but no burned zh-en copy of their own; the full burned copy
covers them.

- Brief target: about 28 min. Narration: 4,039 words in script.md (`explainer.script`: about 26.1 min). The final
  cut runs 26:27, which is within the ±20 % allowed.
- Audio (from the build's music step): voice -15.3 LUFS, music -32.3 LUFS under speech and -21.3 LUFS in gaps,
  peak -1.0 dBTP. Full-cut volumedetect: mean -19.4 dB, max -1.0 dB.
- Built with the 24 kHz music wrapper (`build24k.py -q m --jobs 2`) under the shared final-build lock. It ran in
  one pass with no OOM kill, so no `--no-render` re-stitch was needed.

Chapters: 00:00 hook · 00:52 building · 02:13 handshake · 04:17 8-hour clock · 05:45 mount · 08:09 switches ·
09:53 voice quirk · 11:06 rulebook · 13:24 staircase · 15:31 hats (Part 2) · 17:03 PassRole · 18:34 atlas I ·
20:03 atlas II · 21:28 atlas III · 23:26 glass wall · 25:00 recap.

## What was checked

- All 16 scenes in video.yaml exist. Each was linted with `explainer.check` (0 OUT/SMALL, as the scene agents
  reported) and rendered at 480p after its last edit (I compared the mp4 times with the .py times).
- 480p contact sheets: 9 evenly spaced frames per scene, 144 frames in all. I zoomed in on suspected overlaps:
  s07's ending (the question card crossfades into the answer), s11 at 46–60 s (the deputy cards fade out as the
  trust JSON fades in), and s16's opening (thumbnails shrinking into the building). All of them are mid-transition,
  and none is a resting overlap.
- 720p final: 48 frames from the clean copy, at the start (+2 s), middle and end (−2 s) of every scene, plus each
  part's opening. I found no clipped text, nothing off-frame and no leftover overlap.
- The burned zh-en copy: I looked at frames at 0:30, 11:40 and 20:50. The Chinese line sits above the smaller
  English line below the scaled picture, and both lines are legible.
- Narration: silencedetect on the no-music copy (−45 dB, 5 s) finds only five gaps of about 9.5 s, at 7:01, 7:46,
  14:09, 18:16 and 23:00. These are the planned pause-and-ponder timers (S05 twice, S09, S11, S14), and the music
  bed plays under them. The episode has no other silent stretch and no missing narration.
- Privacy grep over the whole episode folder, including the generated .srt/.ass/transcript: no 12-digit number,
  no e-mail address, no `awsapps`, no real `on.aws` hostname, no KB id. The account appears only as
  `<TEAM_ACCOUNT_ID>`, and production names only as blurred `careonex…` stubs. The only regex hits were
  10-letter capital words such as "EVALUATION", which are false positives.

## Known limitations (cosmetic, accepted)

- Code and JSON panels lose their leading indentation because the kit's Text drops leading spaces. This shows in
  S01's JSON and S07's preflight code. The text is still readable.
- S01 drops the 10-03 ribbon label because it collided with 09-29.
- S07's left side is fairly empty during the gate beats.
- S02's first seconds and S15's "two lists withheld" beat each show a mostly empty frame for a few seconds while
  the next group draws in.
- S16's atlas thumbnail grid touches the right dashed edge of the building for a moment while it shrinks.
- Several facts carry INFERRED tags (two clocks, `web` keeping frozen keys after an expiry, SigV4 header shape,
  `us.` profiles, the applied SageMaker trust). They are marked on screen, and SOURCES.md says how to settle each.
- The English subtitle line in the burned copy is small. That is the kit's standard zh-en layout.

## Decisions

- No scene was re-rendered at assembly: the QA found no real defect.
- I kept the two-part split from video.yaml (Part 1 = S01–S09, Part 2 = S10–S16) and built with music.

## Codex review findings on the PR (2026-12-01)

- **P2 · recap ARN question (s16_recap.py:290) — fixed.** The card's question 1 called the caller ARN's parts
  "permission set, role, you", which contradicts S03's own breakdown (account, role, session). It now reads "Caller
  ARN: account, role, session. Where is the permission set?", and the answer sheet explains
  that the permission set is the template whose name shows up inside the role name.
- **P2 · missing answer sheet (s16_recap.py:298) — fixed.** The card promised `exercises.md`, which did not exist.
  This folder now has `exercises.md` with answers to the seven card questions, the ponders and quick checks, and the
  brief's eight laptop exercises with their expected results. It contains no private data: the account number
  appears only as `<TEAM_ACCOUNT_ID>`.

## Simulated target-viewer QA (full draft, 2026-12-01)

The viewer is Conny: she knows Python and RAG well, and she is new to infrastructure, AWS and front/back-end. I went
through script.md scene by scene, together with the timed subtitles (`output/*_720p30.srt`). For every scene I
looked at a 6-frame contact sheet from the 720p draft (`output/careonex-s2-e5-one-badge_720p30.mp4`), and I
looked closer at S08 (11:55–12:15) and S12. Timestamps refer to the 720p draft.

| timestamp | scene | kind | finding | fix or decision |
| --- | --- | --- | --- | --- |
| 05:06 | S04 | wrong | "A lost laptop, or a teammate who leaves, stops working by itself within eight hours" contradicts the two-clocks beat 20 s earlier. While the sign-in is alive, the CLI prints fresh keys, so a lost laptop keeps working past 8 h until someone cuts it off. The source (`TEAM_SETUP.md:549`) only covers a *removed* teammate. | Fixed: the narration now says "once Nadir cuts someone off, for a lost laptop or a teammate who leaves, the old badge stops working by itself within eight hours". The matching zh line and the on-screen card ("Nadir cuts off a lost laptop or a leaver → their old keys die within 8 h") changed with it. |
| 26:09 | S16 | wrong | Test-yourself Q1 named "permission set, role, you" as the ARN parts (Codex P2). | Fixed on the card (see above). |
| 26:09 | S16 | wrong | The card points to `exercises.md`, which was missing (Codex P2). | Fixed: `exercises.md` written. |
| 26:09 | S16 | confusing | Q7 asks for "one service from each of the five shelves". The episode uses "five shelves" for the atlas's five *columns* (people … operations, also in the recap caption), but the brief's question means five *cost* groups. | Fixed: Q7 now reads "One door each: billing, free, allowed-unused, eval-only, never used." (shortened so the card text stays at 20 pt or larger). `exercises.md` answers it. |
| 19:15 | S12 | confusing | The narration credits "the policy checker Nadir used for his fifty-one tests", but the people-column tile says only "Access Analyzer". The 51 tests ran in the IAM policy simulator. | Decision: left as is. S12's detail card names both ("Access Analyzer + policy simulator · 51 tests"), and S09 already showed "policy simulator, 11-11". It is noted here, and `exercises.md` uses the simulator's name. |
| 20:44 | S13 | confusing | "Cross-region profile" is a third meaning of "profile", after the AWS profile and the Compose profile (S05). | Polish, noted: a "not your AWS profile" aside would need a new beat and re-timed narration. Left for a future cut. |
| 01:32 | S02 | polish | The narration says "for the four teammates", but five AC215 badges queue (Nadir's included, plus his Admin key). | Noted: the source says "four teammates in group AC215". Left as is. |
| 11:59 | S08 | polish | In the bucket name `ac215-program-kb-<TEAM_ACCOUNT_ID>`, the highlight box over the account number hides the dash before it. | Noted. |
| 23:30 | S15 | polish | The "two lists withheld" beat starts on a mostly empty frame for a few seconds (already listed under known limitations). | Noted. |
| 00:00–25:00 | S01–S15 | — | Nothing else is wrong or confusing for this viewer. The terms she meets for the first time (log group, load balancer, container, Compose, ARN, trust policy, PassRole) each get an on-screen gloss or a one-sentence definition when they first appear. | — |

Totals: 3 wrong (all fixed), 3 confusing (1 fixed, 2 decided and noted), 3 polish (noted).

After the fixes I linted `s04_clock` (EightHours) and `s16_recap` (RecapBadge) with `explainer.check` (0 OUT/SMALL)
and re-rendered both at 480p. I checked frames of the new S04 card and the new S16 card: no overlap or clipping.
`check_narration(…, 'zh')` now prints `[]`. Earlier it flagged full-width brackets in 38 subtitle lines as a voice
problem. These subtitles are never spoken, so I added `say:` spoken forms with the brackets stripped. The displayed
zh subtitles are unchanged.

**The 720p draft sent on 2026-12-01 predates these fixes.** It still has the old S04 sentence and card and the old
S16 card, and the answer sheet did not exist yet. The released 1080p cut is rebuilt by CI from these sources, so
it carries the fixes. Do not publish the files in `output/`, which are from before the fixes.
