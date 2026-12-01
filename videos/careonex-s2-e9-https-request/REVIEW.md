# REVIEW · CareOneX S2 E9 · To the cloud II: one HTTPS request

**Review waiver.** Conny's review is optional by default since 2026-10-22. This episode was produced
and checked overnight on 2026-12-01 by Claude agents without a human watching. Decisions below were taken
without asking and are recorded here so they can be reversed.


**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (720p30, Kokoro `af_heart` 0.95, music seed 9, 24 kHz music wrapper)

| File (in `output/`) | Duration | Notes |
| --- | --- | --- |
| `careonex-s2-e9-https-request_720p30.mp4` | 23:29 (1409.0 s) | clean, music under voice |
| `careonex-s2-e9-https-request_720p30.zh-en.mp4` | 23:29 (1409.0 s) | bilingual burned copy (Chinese above English) |
| `careonex-s2-e9-https-request_part1_720p30.mp4` | 11:21 (681.2 s) | S01–S07, "getting there" |
| `careonex-s2-e9-https-request_part2_720p30.mp4` | 12:08 (727.9 s) | S08–S14, "who is allowed, and as whom" |

Plus `.nomusic.mp4`, `.srt`, `.zh.srt`, `.zh-en.srt/.ass`, `chapters*.txt`, `transcript.md`.
Every mp4 has one 1280×720 video stream and one audio stream (ffprobe). Loudness from the build: voice
−15.3 LUFS, music −32 LUFS under speech, peak −0.9 dBTP.

**Length.** The brief planned ~27–28 min (3,650 words at 174 wpm × 1.3). Narration is 3,677 words
(`explainer.script`: ~23.7 min at the tool's rate); the final is 23:29, −15 % against the brief's
midpoint, inside the ±20 % band. S11 (127 s vs ~150 s) and S12 (50 s vs ~75 s) are shorter because their
SAY lines are shorter; no filler was added.

## Scene durations (720p30 stitch)

S01 107.8 · S02 107.1 · S03 95.4 · S04 65.3 · S05 63.2 · S06 89.5 · S07 152.8 · S08 175.0 · S09 90.7 ·
S10 121.9 · S11 127.6 · S12 50.0 · S13 75.8 · S14 86.8 seconds.

## What was checked

- All 14 scenes in `video.yaml` exist, lint with `explainer.check` (0 OUT/SMALL reported by the scene
  agents; S10 re-checked by the assembler: 0 problems, ends with 0 visible mobjects) and render at 720p30.
- Frames: 6 per scene at 3/20/38/55/72/90 % of each stitched scene clip (84 frames), plus close-ups at the
  S01 quick-check (74–84 s) and the S10 order beat (46–62 s). Four frames of the burned zh-en copy
  (30, 500, 1000, 1350 s): the Chinese line sits above the smaller English line, bottom centre, readable.
- ffprobe on every output mp4: durations above, audio present.
- Privacy grep over the whole episode folder (scenes, script, i18n, SOURCES, BRIEF, checks, subtitles):
  no 12-digit numbers, no e-mail addresses, no `awsapps`, no real `*.ecs.*.on.aws` host (only
  `<name>.ecs.us-east-1.on.aws`), no 10-character Knowledge Base / data source ids. Clean.

## Defects found and fixed by the assembler

- **S10 · order beat (≈ 15:56–16:06):** the "no key / broken body" label under the travelling envelope
  sat on top of the "key reader" caption for ~10 s. Moved the label above the envelope
  (`scenes/s10_key_reader.py`), re-rendered S10 at 720p30 with `--only`, checked 4 frames, re-stitched
  with `--no-render`.
- The previous assembly attempt had been killed in the music step (`.mp4` was a copy of `.nomusic.mp4` and
  the zh-en burned copy was missing). The re-run completed music, both parts and the burned copy.

## Known limitations (left as is)

- **Two tracker styles.** S01–S03 use a 12-dot tracker with a pink dot and "n/12 · name"; S04–S11 use a
  row of named chips ("stop n of 12"). The shared `e9_tracker()` in `common.py` renders below 20 pt and
  past the safe line, so each scene agent drew its own. Both read clearly; they just do not match.
- S02: the shell code panel loses its leading indentation.
- S03: in the "goes in" moment the letter brushes the envelope edge for about 1 s; in the paint-pot beat
  the "private" labels sit just above the phone line (readable).
- S12: the highlighted `docker-compose.cloud.yml` line runs to the right edge of its yellow box
  (text fully visible).
- Mid-transition frames show brief cross-fades (an old answer line fading under a new card); none stays
  on screen.
- Every cloud frame is an illustration: the service was deleted 2026-11-26. PURPLE INFERRED tags carry
  the M5 capture that would settle them.
- No human has listened to the narration end to end; Kokoro pronunciations of paths and acronyms were
  not spot-checked by ear.

## Decisions

- Final build through the shared 24 kHz music wrapper (48 kHz is OOM-killed on this machine), under the
  shared final-build lock.
- Two parts as planned in `video.yaml` (`part1` S01–S07, `part2` S08–S14); the burned bilingual copy is
  made for the full episode only (the build does not burn the parts).

## Simulated target-viewer QA (full draft, 2026-12-01)

Content gate 5 (AGENTS.md), recorded after the PR review asked for it. **Viewer simulated:** Conny, who knows Python
and RAG well and is new to infrastructure, AWS and front/back-end. **Method:** scene by scene through `script.md`
together with the timed subtitles of the 720p draft (`output/careonex-s2-e9-https-request_720p30.srt`,
`output/transcript.md`), plus frames from `output/careonex-s2-e9-https-request_720p30.mp4` at least once per scene
(32 frames: 40, 95, 150, 200, 250, 290, 340, 360, 400, 430, 480, 520, 560, 600, 610, 640, 700, 760, 840, 858, 900,
940, 1000, 1040, 1080, 1150, 1210, 1235, 1270, 1300, 1350, 1395 s, plus a full-size close-up at 1352 s). The
question for each beat: would this viewer hear and see something false, something they cannot follow, or only
something that could look better? Timestamps are in the 720p draft.

| Timestamp | Scene | Kind | Finding | Fix or decision |
| --- | --- | --- | --- | --- |
| 23:07 | S14 | wrong | "worth fixing before tonight's deadline" and the chip "an M4 fix today": time-relative, false for anyone watching the published video after 2026-12-01 | **Fixed:** narration now says "before the Milestone 4 deadline, on December first"; chip reads "an M4 fix, not only M5" (script, zh yaml, `s14_recap.py`) |
| 23:16 | S14 | wrong | The test card says "answers in exercises.md", but no such file existed (also PR finding 2) | **Fixed:** wrote `exercises.md`: answers to the eight questions plus the brief's eight exercises with answers |
| 00:43–00:53 | S01 | confusing | "The server's own log saw the same two lookups" after only *one* keyed call was described; "at this size" is undefined at minute one | **Fixed:** "A whole trip at this task size took about a second. The team made that keyed call twice, and the server's own log saw both lookups, at 367 and 388 …" (README:373-374 lists both); chip "two keyed calls that night: the server's own log agrees (367, 388)" |
| 10:05–10:16 | S07 | confusing | "So here is a puzzle. The task had a public address of its own." then an 8 s silent timer, and the answer "Not if the door lists do their job" replies to a question that is never spoken (only on the card) | **Fixed:** the SAY now asks it aloud: "Could a stranger skip the receptionist, and knock on eighty eighty directly?" |
| 13:44–13:55 | S08 | confusing | P4's card asks about `InjectCourseSecrets`, a permission name shown once on screen and never spoken; after the silent timer, "It fails at task start" has no spoken subject | **Fixed:** the SAY ends with "Now a puzzle. Suppose the execution hat lost its permission to open the locker, and we redeployed. When would it fail, and what would a caller see?" |
| 21:42 | S13 | confusing | "Make the page's status light knock on port 443": this episode never introduced a status light or said which page | **Fixed:** "Make the web page's status light for retrieve knock on …" (the on-screen row already names `/api/status`); anchor updated |
| 00:08 | S01 | polish | `explainer.check` OUT: the TEAM NOTES tag pokes 0.2 past the left safe line for a few seconds | **Fixed:** tag moved 0.3 right; lint now OK |
| 02:10 | S02 | polish | The narration calls the load balancer "the receptionist" before S05 explains the nickname | Left: the frame labels the box "load balancer · the receptionist" at that moment |
| 03:34 | S03 | polish | Ports are called "doors" (443, 8080); the word "port" is first spoken in S04 | Left: the doors are drawn as port boxes with the number; the metaphor is consistent all episode |
| 04:50 | S03 | polish | The sealed envelope slightly overlaps the "LAPTOP" label (already listed above) | Left |
| 08:27 | S06 | polish | P2's question is on the card only; the answer ("Thirteen knocks a minute would bill Bedrock all day…") still stands on its own | Left: by design (silent YELLOW timer) |
| 10:00 | S07 | polish | The INFERRED note "one street per building · us-east-1a … f" runs into the VPC's dashed border; lint SMALL on the 16 pt `$` glyph inside the coin icons | Left: readable; the `$` is an icon, not text to read |
| 17:15 | S10 | polish | P5's question is on the card only; the answer ("They live in different programs on different machines…") is self-contained | Left |
| 19:46 | S11 | polish | "ingress, service, pod" (L22 Kubernetes words) is unexplained jargon for this viewer | Left: one sentence, flagged as a course callback; nothing later depends on it |
| 19:56 | S12 | polish | The highlighted compose line runs to the right edge of its yellow box (already listed above) | Left |
| 20:46 | S13 | polish | Lint SMALL: the terminal title bars "a fresh shell" / "step 6, once the key exists" at 18 pt | Left: window chrome, the terminal body is ≥ 20 pt |

**Totals:** 2 wrong, 4 confusing, 10 polish. Both wrong items and all four confusing items are fixed at the source;
the polish items are noted and left. Facts checked along the way and found consistent with the brief: 367/388 ms
(two keyed calls), the 03:47–03:55 two-row canary, ≈ 13 knocks a minute (14.5 k lines / 18 h), 3–7 public addresses,
48 characters from `openssl rand -hex 24`, 354 + 559 + 147 = 1,060 ms and 378 + 976 + 146 ≈ 1,500 ms.

**Re-checked after the fixes:** S01, S07, S08, S13 and S14 linted with `explainer.check` and rendered at 480p
(`--only … --render-only --jobs 1`), 2–3 frames each looked at; zh narration still sentence-aligned (`check_narration` reports no missing, stale, mis-counted or
badly punctuated lines and no broken anchors; it still lists 277 *spoken-form* notices, Latin words / brackets /
underscores a Chinese dub voice would stumble on, because the folder has no `i18n/zh/glossary.yaml`; they predate
this pass and do not affect the subtitle-only zh track); release preflight passes.

**The 720p draft sent on 2026-12-01 predates these fixes.** The files in `output/` and the timestamps above are
that draft. The released cut is rebuilt by CI from the committed sources (script.md, zh yaml, scenes), so it
carries the fixes; scene lengths in S01, S07, S08, S13 and S14 change by a few seconds.

## PR review findings (Codex, 2026-12-01)

- **Full-draft target-viewer QA not recorded (P1):** done above.
- **`exercises.md` advertised by the S14 test card but missing (P2):** added `exercises.md` (answers to the eight
  "Test yourself" questions, derived from script.md and the brief's evidence, plus the brief's eight exercises with
  answers; no account ids, e-mails, hostnames or KB ids; the SSO profile is written `<your-sso-profile>`).
