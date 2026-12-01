# REVIEW · CareOneX S2 E0 (the map)

Conny's review is optional by default since 2026-10-22 (waiver). Decisions below were taken without her, overnight.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Script stage (2026-12-01)

- `script.md`: 10 scenes, 2,628 words (`explainer.script`: ~17.0 min estimate). The brief's budget is 2,500 words;
  +5 %. E6's measured rate (1,254 words → ~7.8 min on screen) suggests ~16–17 min final plus five 8 s ponders, so
  within −20 % of the brief's ~19 min. No beat was cut; S05 is the longest (476 words) because it keeps all three
  toggles and the P3 answer.
- Voice speed 0.95 (production guide) instead of the brief's 0.9.
- Spoken forms: "CareOneX" is never spoken (not in `explainer/lexicon.yaml`, which is shared and not ours to edit);
  "Nova 2.5" is said "Nova two point five" (spoken decimals split the phonemizer); `just ui-cloud` is said "just U I
  cloud"; `ac215` relies on the existing lexicon entry; dates and big numbers are words.
- Time for `just demo` (capture L6 not run): narration says "a few minutes the first time, after that, seconds",
  tagged INFERRED on screen, no number.
- No CAPTURED LIVE items in this cut (no captures were run overnight); the tag appears only on the legend card.
- The October envelope is the JACC CLI run, said honestly (brief conflict table, open question 3 default).
- Authorship framing exactly twice (S04 layer-4 commits by git author, S08 "much of this layer carries your name");
  M3 is "planned under your objective; … written in agent sessions" with INFERRED.
- S10 does not promise an `exercises.md` (not written at this stage); it points to the route map instead.
- Chinese: `i18n/zh/narration/e0.yaml` sentence-aligned (check_narration: only the "brackets" voice warnings, which
  do not apply: subtitles only, as in E6); `glossary.yaml` lists the kept-English words.
- `scenes/common.py`: episode colours, ribbon, tags, stamps, FAKE twins, Fargate task, account building, runner,
  envelope, treemap and envelope data; imports clean.

## Assembly and QA stage (2026-12-01, overnight)

### Outputs (720p30, the agreed overnight quality)

| File | Duration | Streams |
| --- | --- | --- |
| `output/careonex-s2-e0-map_720p30.mp4` (narration + music) | 17:48 (1067.8 s) | h264 1280×720 · AAC 48 kHz |
| `output/careonex-s2-e0-map_720p30.zh-en.mp4` (same, bilingual subtitles burned in, Chinese above English) | 17:48 | h264 1280×720 · AAC 48 kHz |
| `output/careonex-s2-e0-map_720p30.nomusic.mp4` (narration only) | 17:48 | h264 · AAC |

Sidecars: `.srt` (English), `.zh.srt`, `.zh-en.srt`, `.zh-en.ass`, `chapters.txt`, `transcript.md`, `.music.wav`.
Measured 17:48 against the brief's ~19 min: −6 %, inside ±20 %. Scene lengths (s): 126.6 · 157.9 · 57.1 · 126.6 ·
188.4 · 88.0 · 59.1 · 147.8 · 60.5 · 55.7.

### What was checked

- Every scene in `video.yaml` exists and lints clean (`explainer.check`: 0 OUT, 0 SMALL, 0 missing anchors, empty
  frame at the end) for all ten.
- `ffprobe`: duration and one video plus one audio stream on each output; narration audible throughout (no silent
  scenes; the build's music report: voice −15.3 LUFS, music −32 LUFS under speech / −21 LUFS in gaps, true peak
  −1.0 dBTP).
- Frames: four per scene (start +2.5 s, 30 %, 60 %, end −3 s), 40 in all, viewed as 2×2 sheets, plus full-size
  frames wherever a sheet looked doubtful; and burned-copy frames for the subtitle check (below).
- Privacy grep over the episode folder (12-digit numbers, e-mail addresses, `awsapps`, real `*.on.aws` hosts,
  KB/data source-like ids, `AKIA`, ARNs with an account number, `github.com/` handles): no hits. The only `@`
  strings are the drawn prompt `conny@laptop:~/AC215_CareOneX$` and `milestone4@b75a300`.

### Defects found and fixed

- **S05 (`s05_places.py`)**: the `FAKE` slot inside `retrieve` read "14-passage JSON" and stuck out of the
  container box; now "14 passages" (the narration's word). The "pipeline profile: 6 one-shot jobs, run by hand"
  drawer was narrower than its own text; the rectangle is now sized to the text. S05 re-rendered with
  `-q m --only s05_places`, then re-stitched.
- **`exercises.md` was missing** although S10 says on screen "answers in exercises.md" (the script stage had
  planned not to promise it; the scene author kept the brief's line). Decision: write `exercises.md` (answers to the
  five "Test yourself" questions, plus the brief's eight exercises) rather than re-render S10.
- **Music step OOM**: the build's composed score (explainer.music) at 48 kHz needs ~14 GB for a 17.8-min video and
  was killed by the kernel (the machine is shared with other episode agents), which left no music and no burned
  copy. Decision: compose at 24 kHz by setting `explainer.music.SR = 24000` from a wrapper before calling
  `explainer.build.main` (peak 7.2 GB). The mix is still written to AAC at 48 kHz; the bed is soft pads and bells,
  so the lost top octave is inaudible under the voice. The shared toolkit was not edited. The wrapper lives
  outside the repo (session scratchpad, `e0tools/build24k.py`); to rebuild from scratch on a machine with more
  than 16 GB free, the plain `python -m explainer.build videos/careonex-s2-e0-map -q m` works. The bilingual burn
  that follows was also SIGKILLed once under memory pressure; it was re-run on its own
  (`explainer.subtitles.burn` from the music master and the build's `.zh-en.ass`) and completed.
- Audio check on the final files: mean −19.4 dB, max −1.0 dB, no silence longer than 4 s (`silencedetect`
  −50 dB). Burned-copy frames at 1:00, 8:40 and 17:10: Chinese line above the English line in the band under the
  picture, both readable, no clash with on-screen text.

### Known limitations (left as is)

- Frames caught mid-transition show the outgoing group fading under the incoming one for a fraction of a second
  (S02 end, S03 end, S09 dim-down); none persists.
- S07: the scene agent reported "one small cosmetic flaw" left in Then-vs-now; its description did not reach the
  assembly stage. The four S07 frames checked here (start, the pills, the placeholder beat, the answer) show no
  overlap or clipping, so it was left.
- S06 (88 s) and S09 (60 s) run shorter than the brief's ~125 s and ~90 s; S05 runs 188 s against ~175 s. The
  whole is within budget.
- No live captures (brief L-H1, L6, L3, L2, A1, A7, A8, G1) were run; claims that would have become CAPTURED LIVE
  keep their TEAM NOTES / INFERRED tags (see SOURCES.md).
- 720p30 only; a 1080p60 build was not attempted overnight.

### Waiver

Conny's review is optional by default since 2026-10-22: this episode was assembled and checked without her review,
and the decisions above were taken without asking.
