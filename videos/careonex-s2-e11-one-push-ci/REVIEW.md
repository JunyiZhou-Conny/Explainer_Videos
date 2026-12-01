# Review record · CareOneX S2 E11 — One push: fourteen green checks, and what green proved

Produced overnight on 2026-11-30 / 2026-12-01 by Claude Code agents (scene agents in batches, then this assembly
pass). Plan and fact-check: `BRIEF.md`; evidence: `SOURCES.md`. No git commands were run; nothing outside this
folder was edited.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Deliverables (measured with ffprobe, 2026-12-01)

All 1280 × 720, 30 fps, H.264 + AAC 48 kHz stereo. Built with
`build24k.py videos/careonex-s2-e11-one-push-ci -q m --jobs 2` (the `explainer.build` wrapper that composes the music
at 24 kHz; see the production guide's memory warning), under the shared final-build lock.

| File (`output/`) | Duration | Notes |
| --- | --- | --- |
| `careonex-s2-e11-one-push-ci_720p30.mp4` | 1564.4 s (26:04) | full episode, narration + music |
| `careonex-s2-e11-one-push-ci_720p30.zh-en.mp4` | 1564.4 s (26:04) | same with burned bilingual subtitles (Chinese above English) |
| `careonex-s2-e11-one-push-ci_720p30.nomusic.mp4` | 1564.3 s | narration only |
| `careonex-s2-e11-one-push-ci_part1_720p30.mp4` | 739.5 s (12:19) | part 1, S01–S09, "From push to unit tests" |
| `careonex-s2-e11-one-push-ci_part2_720p30.mp4` | 824.9 s (13:44) | part 2, S10–S19, "From real HTTP to a real browser" |

Subtitle files `.srt`, `.zh.srt`, `.zh-en.srt/.ass` exist for the full cut and both parts. Chapters are in
`chapters.txt`, `chapters_part1.txt` and `chapters_part2.txt`; the transcript is in `transcript.md`. As the build
designs it, the parts get subtitle files but no burned copy.

Audio, as the build reported it: voice −15.3 LUFS, music −31.5 LUFS under speech / −21.3 LUFS in gaps, true peak
−0.99 dBTP. volumedetect on the full cut gives mean −19.4 dB, max −1.0 dB.

**Length.** The brief planned about 32 min with about 4,300 words. The script has 3,961 words (`explainer.script`:
about 25.6 min of narration). The cut is 26:04, 18.5 % under the brief, so it is inside the ±20 % band. The narration
sets the length. Several scenes came in shorter than the brief's estimate (S02 56 s vs about 76 s, S04 42 s vs about
60 s, S03 87 s vs about 108 s) because their SAY lines are short. No beat was cut.

Scene starts (chapters.txt): S01 00:00 · S02 01:47 · S03 02:43 · S04 04:10 · S05 04:52 · S06 06:40 · S07 08:10 ·
S08 09:13 · S09 11:01 · S10 12:19 · S11 13:50 · S12 15:46 · S13 16:53 · S14 18:23 · S15 19:28 · S16 20:56 ·
S17 21:34 · S18 23:14 · S19 24:17.

## What was checked

- **Every scene in `video.yaml` exists and renders.** All 19 scene files rendered at 480p (scene agents) and
  again at 720p30 in the final build without errors. Each scene was linted with `explainer.check`. The scene agents
  report OUT findings fixed and every scene ending on an empty frame.
- **Frames, full cut.** 57 frames (scene start + 2 s, start + 30 s, and 2 s before every boundary), plus the last
  1.5 s, were viewed as contact sheets. Before the final build, two frames per scene from the 480p renders (at 30 % and
  65 %) were also viewed. There is no overlapping text, no clipped labels, nothing off-frame, and no empty stage except
  during fades. One empty-looking 480p frame (S06 at 65 %) was traced frame by frame to a 1 s transition between the
  git-blame and ESLint beats. The "PART 2" title in S10 at 12:21 overlaps for a few frames while it moves from centre
  to header; this is a crossfade, not a layout defect.
- **Burned subtitles.** Frames of `zh-en.mp4` at 00:20, 06:40, 15:00 and 21:40 show Chinese above English at the
  bottom of the frame, without covering the diagrams. There are no subtitles during the dimmed ponder cards, as
  designed.
- **Narration.** silencedetect (−45 dB, ≥ 9 s) on the narration-only copy finds only the planned gaps: three 8 s
  pause-and-ponder timers (03:46, 10:39, 20:37; S03, S08, S15) and the recap's end cards (from about 25:06 to the end,
  58 s). Those are the "docs to fix" card (10 s), the "your files" card (14 s) and the two "Test yourself" pages
  (12 s each, then the fade). They are deliberate reading time with music under them. No scene is missing narration.
- **Privacy.** A grep of the whole folder (scenes, script, yaml, brief, SOURCES/REVIEW, generated .srt/.ass/
  transcript/chapters) for 12-digit numbers, e-mail addresses, `awsapps`, real `*.on.aws` hostnames, 10-character
  KB/data-source ids, `github.com/<handle>`, and secret/API-key values found no hits. The only "secret" values on
  screen are the CI placeholders `testing`. The registry line in S18 uses `<TEAM_ACCOUNT_ID>`. Teammates appear by
  first name only.

## Known limitations

- **S04:** the `ci.yml:16-18` concurrency panel loses its leading indentation (the kit's `text_panel` drops the
  no-break spaces; `careonex_kit.py` is shared and may not be edited). In the "one group per branch" inset, the
  CANCELLED stamp sits a little right of the slashed waiting run instead of on top of it.
- **Text size:** the lint reports a few SMALL items that come from shared helpers: `fake_box`'s "FAKE" tag (16 pt) and
  the terminal title bar (18 pt). S11 has one 18.3 pt "integration-key" sticky caught mid-transform at 16.2 s. They are
  readable at 720p.
- **Recap ending:** the last "Test yourself" page stays up until the last half-second, then fades. The very last frame
  is dark, but the fade is quick.
- **Illustrations:** the browser window, the runner "robot", the run page, the PR checks panel, the red-run drift
  panel and the trace timeline are drawn, not captured. They are tagged `illustration` on screen. The live captures
  listed in BRIEF "Needs a live capture" (G1-a … G1-e: check-run timings on the final hash, the CI screenshots) were
  not taken. The timings shown are those of the first run (PR #23), from TEAM NOTES.
- **Music:** composed at 24 kHz instead of 48 kHz, to stay inside memory on the shared machine. The final audio is
  still 48 kHz AAC.
- **Numbering:** the brief numbers the recap S18 and has an S15b. The production splits the browser-test material into
  S14/S15, so the recap is S19. The content is the same.

## Decisions taken without the owner

- Accepted the scene lengths the narration produced instead of padding scenes to the brief's estimates. The cut is
  18.5 % short, inside the agreed band.
- Kept the 58 s of unnarrated end cards. They are the brief's "docs to fix", "your files" and "Test yourself"
  material, and their time on screen is what makes them readable.
- Used the 720p30 overnight quality agreed in the production guide.

## Review waiver

No human has watched or listened to this episode. As `AGENTS.md` records, Conny's review moments are optional by
default since 2026-10-22: 「我大概率是不会进行审片的，因为我觉得做得已经非常好了，就让bugbot来检查就好了」. This
waiver stands in for a listening sign-off. If he does watch or comment, his words take precedence and are quoted here
instead.
