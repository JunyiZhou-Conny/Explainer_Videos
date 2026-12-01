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
