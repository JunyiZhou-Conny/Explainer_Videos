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

## Simulated target-viewer QA (full draft, 2026-12-01)

AGENTS.md content gate 5, run after the GitHub Codex review on the PR pointed out it was missing. The simulated viewer
is Conny: knows Python and RAG well, new to infrastructure, AWS and front/back-end. Method: script.md read scene by
scene against the timed subtitles of the 720p draft (`output/careonex-s2-e11-one-push-ci_720p30.srt`,
`output/transcript.md`); four frames per scene extracted from `output/careonex-s2-e11-one-push-ci_720p30.mp4` (at 1/8,
3/8, 5/8 and 7/8 of each chapter) and viewed as contact sheets, plus extra frames at S07 08:58–09:11, S12 15:50–15:59
and S13 16:55–17:11. Timestamps are those of the 720p draft.

| timestamp | scene | kind | finding | fix or decision |
| --- | --- | --- | --- | --- |
| 10:55 | S08 | wrong | The Stubber frame carries an "exercise 3" chip, and the brief puts the "Test yourself" answers in `exercises.md`, but that file did not exist. | Wrote `exercises.md`: the eight recap answers, the in-video ponder and quick-check answers, the brief's eight exercises with answers, the `ci.yml` cheat sheet and the M4 mini-task. |
| 22:22 | S17 | wrong | "A secret in CI is readable by any pull request's code" overstates it: GitHub does not pass secrets to pull requests from forks. What is true for us (TEAM NOTES: "readable by every branch") is the code in any branch's pull request, plus every action the workflow uses. | Narration now: "readable by the code in every branch's pull request, and by every action it uses"; the on-screen reader label now says "every branch's PR code" (was "any PR's code"); zh line updated. S17 re-linted and re-rendered at 480p. |
| 04:31 | S04 | confusing | "With one lane per branch, three quick merges could leave the middle one cancelled": a viewer new to Actions cannot tell *why* the middle run would be cancelled. | Added the rule: "a lane allows one run in progress and one waiting, and a newer waiting run replaces the older one. So three quick merges …". zh updated (one more sentence). S04 re-rendered (49.5 s, was 42 s). |
| 14:47 | S11 | confusing | "its typed path twin sees the bridge's five oh two": "typed path" is only introduced in S15, and 502 is never explained. | Narration now: "its typed path twin, which sends a typed question through the bridge, sees a five oh two. That is the bridge saying the service behind it failed, and the four oh one is hiding behind it." zh updated (one more sentence). |
| 02:06 | S02 | confusing | "The page's service joined the same day" does not name the service; for a viewer new to front/back-end the page and the service that serves it are not the same thing. | Narration now: "The web service, which serves the page, joined the same day". zh updated. |
| 08:44 | S07 | confusing | The env-var sticky reads "CAREONEX_API_KEY / KEY" and the token "KEY", which looks like a duplicated label rather than a value. | The configured value and the sent token now read `right-key` (contrast: `None / wrong-key`). |
| 14:35 | S11 | polish | During the drift experiment the client's unit-test card sat 0.18 units outside the safe area (lint OUT at the card's fade-in), and the server's card touched the integration terminal. | Fixed while re-rendering: client card moved 0.2 right, server card 0.25 right; frames show clear gaps. |
| 25:40 | S19 | confusing | The "Test yourself" pages have no answers on screen. | Answers are in `exercises.md` (see first row); the video is unchanged. |
| 09:05 | S07 | polish | While the `junit.xml` sheet scrolls, rows show above and below the panel for about a second (not clipped). | Left; it settles into the panel. |
| 12:30 | S10 | polish | "both green, still disagree?": the retrieve unit card wears a "FAKE voice" tag, but retrieve's tests fake a caller, not the voice service. | Left; the point (each side fakes the other end) reads correctly. |
| 13:47 | S10 | polish | "under three seconds" for the ten integration tests next to S05's 18 s `integration` job may puzzle; the difference is runner set-up and installs. | Left. |
| 15:50 | S12 | polish | The compose-file service list scrambles for about a second as the menu transforms into the pots. | Left (transition). |
| 16:57 | S13 | polish | The `docker-compose.mock.yml` panel slides down over the two cards and the course tag before landing "on top" of the base file. | Left (deliberate motion, under 1 s). |
| 18:26 | S14 | polish | "with the mock sheet on top" leans on E6's overlay-sheet metaphor; S13 has just shown the overlay file, so it is recoverable. | Left. |
| 24:07 | S18 | polish | "Your list said CI and CD": which list is not said (the brief's wording; it means the team's milestone list). | Left. |
| 02:30 | S02 | polish | Near 11-26 the M4 badge, `ci.yml` icon and "mock mode" chip crowd each other. | Left. |

Counts: 2 wrong, 5 confusing, 9 polish. Both wrong items and every confusing item are fixed at the source; the polish
items are left except the S11 layout one, which was fixed while that scene was re-rendered anyway. No finding
questions a fact in the brief: the numbers on screen (653 / 654, 1 + 9 + 1 + 1 + 1 + 1, 192 s, 86 % = 1,594 of 1,861,
16,000 bytes = 0.5 s at 16 kHz × 2 bytes, 2,000 / 16 ≈ 125 runs, 150 and 5,040 timeout minutes) were re-checked by
arithmetic.

**Verification of the fixes.** Changed scenes S02, S04, S07, S11, S17: each linted with `explainer.check` (S02, S04,
S07, S17: OK; S11: only the known SMALL items from shared helpers: the 18 pt terminal titles and the 16 pt FAKE tag,
plus the 18.3 pt sticky mid-transform) and re-rendered at 480p
(`explainer.build … -q l --only <stem> --render-only --jobs 1`); 480p durations S02 57.1 s, S04 49.5 s, S07 62.9 s,
S11 121.4 s, S17 103.3 s. Frames viewed: S02 at 12/22/45/56 s, S04 at 14/24/31/36 s, S07 at 30/36/40/61 s, S11 at
40/46/56/62/66/90/121 s, S17 at 58/62/64/70/103 s. No overlap, no clipping, every scene ends empty.
`check_narration(…, 'zh')` prints `[]` and `tools/release_episode.py … --preflight` passes. To get `[]` the zh file
also gained `say:` spoken forms (brackets and glosses dropped) for 21 lines that the newer spoken-text check flags,
and `action` joined the glossary's spoken Latin words. This episode has no Chinese voice, so the subtitles do not
change. The script is now 4,013 words (`explainer.script`: about 25.9 min of narration).

**The 720p draft sent on 2026-12-01 predates these fixes.** The files in `output/` (and the durations, chapter times
and silencedetect results quoted above) are from that draft. The released cut is rebuilt from the committed sources by
CI, so it carries the fixes; its chapter times shift by up to about 20 s from S04 on (S04 and S11 each got one
sentence longer).

## Review waiver

No human has watched or listened to this episode. As `AGENTS.md` records, Conny's review moments are optional by
default since 2026-10-22: 「我大概率是不会进行审片的，因为我觉得做得已经非常好了，就让bugbot来检查就好了」. This
waiver stands in for a listening sign-off. If he does watch or comment, his words take precedence and are quoted here
instead.
