# REVIEW · CareOneX S2 E3 (script stage)

Conny's review is optional by default since 2026-10-22 (the waiver); decisions below were taken without asking.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Script stage (2026-12-01)
- `script.md`: 12 scenes, 2 parts (S01–S06, S07–S12), **3,994 words** (`explainer.script`; brief budget ~4,300,
  −7 %, inside ±20 %). Part 1 ≈ 2,000 words, Part 2 ≈ 2,000.
- Five timed ponders (P1 S04, P2 S05, P3 S07, P4 S09, P5 S10) as `PONDER(8 s, …)` lines; eleven quick checks
  (q1–q11) asked and answered in the same SAY block.
- Trims (brief's own trim order and "one idea per beat"): S07 then-vs-now strip (season 1 E4) dropped; S05's
  slow-and-deep audio demo dropped (no audio inserts; the P2 answer card carries the arithmetic); S09's
  `intake_state` sentence left to E4 (the S12 table still lists it); S03's "real just up" split kept as one line.
  Never-trim beats kept: S04 conveyor, S05 `ready` contract, S08 brackets, S09 polling window.
- Spoken forms chosen to avoid TTS surprises without editing the shared lexicon: "slash W S slash voice",
  "app dot J S", "Fast API", "base 64", "boto 3", "Eleven Labs", "async I O", "data test I Ds"; no uvicorn, no
  hostnames, no UUIDs or hashes read aloud.
- INFERRED claims are said as inference in the narration: 48 kHz default (tag only), gain-0 reason, 55 ms reason,
  onerror vs onclose on a dropped bridge, source cards before voice in a real call, muted mic still streams,
  behaviour at the ~8-minute cap.
- `i18n/zh/narration/s2e3.yaml` sentence-aligned (checked with `explainer.i18n.check_narration`: no missing
  lines, no count mismatches; the remaining notes are Chinese-*voice* glossary hints, irrelevant for
  subtitle-only Chinese). `i18n/zh/meta.yaml` has chapter and part titles.
- `scenes/common.py` imports cleanly (colours, measured numbers, tracker, crate, note_card, stamp, quick_check,
  answer_card, door, double_line, web_box, code_lines).

## Assembly and QA (2026-12-01, assembly agent)

Waiver: Conny's review is optional by default since 2026-10-22; every decision below was taken without asking.

### Outputs (720p30, Kokoro af_heart, music bed seed 3)
| File (`output/`) | Duration | Streams |
| --- | --- | --- |
| `careonex-s2-e3-question-mouth-to-nova_720p30.mp4` (clean, with music) | 1565.5 s (26:05) | h264 1280x720 + AAC |
| `careonex-s2-e3-question-mouth-to-nova_720p30.zh-en.mp4` (bilingual subtitles burned, with music) | 1565.5 s | video + audio |
| `careonex-s2-e3-question-mouth-to-nova_part1_720p30.mp4` (S01–S06, with music) | 790.2 s (13:10) | video + audio |
| `careonex-s2-e3-question-mouth-to-nova_part2_720p30.mp4` (S07–S12, with music) | 775.3 s (12:55) | video + audio |
| `*.nomusic.mp4` | same | narration only |
Plus `.srt`, `.zh.srt`, `.zh-en.srt/.ass` (full and per part), `chapters*.txt`, `transcript.md`.

Scene durations (s): S01 95.2 · S02 101.3 · S03 112.1 · S04 166.3 · S05 164.1 · S06 150.4 · S07 156.5 ·
S08 155.7 · S09 165.5 · S10 112.5 · S11 84.8 · S12 99.9.

### Length
26:05 vs the brief's ~32 min estimate: −18.5 %, inside ±20 %. Narration is 3,994 words (brief 4,300, −7 %);
the shortfall is mostly the brief's ×1.3 allowance for timers and captures, which the scenes did not need.
Kept as is (no padding).

### What was checked
- All 12 scenes in `video.yaml` exist, render at 720p30 and lint clean (scene agents ran `explainer.check`).
- ffprobe: every mp4 has a video and an audio stream; durations above.
- Frames: 48 frames of the full cut (each scene: +2 s after its start, 1/3, 2/3, 2 s before its end) plus a
  12-frame contact sheet per scene from the 480p drafts. No clipped text, no off-frame content, no blank
  stretches; every scene ends faded out.
- Burned copy: frames at 40 s, 700 s, 1300 s show Chinese above English in the band under the picture.
- Audio: integrated loudness −16.1 LUFS (music mix); no stretch below −50 dB longer than 3 s (no missing
  narration); the music bed is audible in the S10 ponder (−21.4 dB mean vs −23.1 dB narration-only).
- Privacy grep over the episode folder (12-digit numbers, e-mail addresses, awsapps, real `*.on.aws`
  hostnames, KB ids, AKIA keys, GitHub URLs): no hits on screen or in narration; the only match is the brief's
  rule text naming the `knowledge_base_id` field (no id).

### Decisions and known limitations
- **Music pass done outside the toolkit's add_music (memory).** The toolkit composes the whole 26-min score
  at once (~11 GB peak); in the shared 14.3 GB memory cgroup (other episodes rendering) it was OOM-killed four
  times. Workaround (scratch driver, toolkit unedited): compose the score per chunk of two scenes with the
  toolkit's own `finishing.compose_music` against the matching slice of the narration, concatenate the chunk
  mixes, mux into the part and full masters, and burn the bilingual copy with `subtitles.burn` as the build
  does. Consequence: the music bed re-starts at five scene boundaries (S03, S05, S07, S09, S11) instead of
  running as one score; each chunk measured voice ≈ −16 LUFS, music ≈ −31 to −33 LUFS under speech,
  true peak ≤ −1.8 dBTP. A full `explainer.build -q m --no-render` on a quiet machine would regenerate the
  one-score version.
- Cosmetic, not fixed (minor, brief and readable): S05 the "S08 opens this box" chip briefly touches the
  Nova column label and the status JSON card; S10 the "USER audio block · never closed" label passes over the
  speech bubble for about a second. The pause-and-ponder cards deliberately cover dimmed diagrams.
- No live captures (A9 etc.): claims that need them stay tagged INFERRED on screen, as the brief asks.

**The 720p draft sent on 2026-12-01 predates the fixes in this section and the two that follow** (the review
fixes, `exercises.md`, the target-viewer QA fixes in S04, S05 and S08, and the zh subtitle clean-up). The files in
`output/` are that draft. The released cut is rebuilt from source by CI, so it carries these fixes.

## PR review findings (Codex, 2026-12-01)

| Finding | Verdict | What was done |
| --- | --- | --- |
| P1 · record the AGENTS.md gate-5 full-draft target-viewer QA pass | real | Done: the section below, timestamped, with fixes at the source. |
| P2 · the closing card says `answers: exercises.md` and the narration points to "the exercises", but no such file shipped | real | Wrote `exercises.md`: the eight S12 test-yourself questions with answers, the five ponders and eleven quick checks with answers, the brief's nine hands-on exercises with expected results and answers, and the teardown card. Answers derived from `script.md` and `BRIEF.md`; INFERRED points stay marked; no private data (placeholders for the SSO profile and the checks path). S10's "the exercises tell that story" now has its target (exercise 9). |

## Simulated target-viewer QA (full draft, 2026-12-01)

Viewer simulated: **Conny** — knows Python and RAG well, wrote large parts of this voice path, new to
infrastructure, AWS and front-/back-end words. Method: scene by scene through `script.md` together with the timed
subtitles of the full cut (`output/careonex-s2-e3-question-mouth-to-nova_720p30.srt`), and a 2×2 contact sheet of
frames per scene from `output/careonex-s2-e3-question-mouth-to-nova_720p30.mp4` (each scene at 12 %, 37 %, 62 %,
87 % of its length; 48 frames). Timestamps are those of the 720p draft.

| Timestamp | Scene | Kind | Finding | Fix or decision |
| --- | --- | --- | --- | --- |
| 25:45 (card) · 22:41 (S10) | S12, S10 | wrong | The test-yourself card says `answers: exercises.md` and the narration sends the viewer to "the exercises" (S12, and S10 for the echo-gate story), but no `exercises.md` existed: a promise the viewer cannot follow. | Fixed: `exercises.md` written (see PR findings). |
| 05:12 | S04 | confusing | "A microphone measures it thousands of times a second", then "usually 48,000 a second": the two figures jar for someone new to audio. | Fixed in `script.md` + zh: "tens of thousands of times a second". |
| 08:32 | S05 | confusing | "the answer is 101" — a bare status code means nothing to a viewer new to HTTP; the screen's "101 Switching Protocols" is small. | Fixed in `script.md` + zh: "the answer is 101, switching protocols: the line is open." |
| 10:29 | S05 | confusing | q4 "What does the page do with `knowledge_mode` from `ready`? Nothing." — but S03 (03:5x) showed the page writing "rag mode" on the provider line; it sounds like a contradiction. | Fixed: one sentence added to the answer ("The rag mode on the provider line came from the status letter.") and a grey on-screen line "the “rag mode” on the provider line came from /api/status (S03)"; zh line added. |
| 16:38–17:40 | S08 | confusing | The `sessionStart`, `promptStart` and audio `contentStart` JSON cards sit in the right column under the header "NOVA SENDS", so they read as events Nova sent, the opposite of the beat. | Fixed in `s08_brackets.py`: the "NOVA SENDS" header now appears only with Nova's column (beat 8); the JSON cards stand beside the "WE SEND" dolls. |
| 01:56 | S02 | polish | "A get request for slash" assumes HTTP verbs; E1 (a prerequisite) taught them. | Left; the screen shows `@app.get("/")`. |
| 09:55 | S05 | polish | P2 says "the mock demo" / card says `just demo`; the `just` runner is assumed from E0. | Left; the narration says "mock demo", which is enough to answer. |
| 21:21 | S10 | polish | The pink hop ① circle sits right under the tracker's `mic` chip and reads for a moment like a tracker mark. | Left (cosmetic; hops ②–④ make the numbering clear). |
| 24:30 | S12 | polish | "Crates on a held line" is a compressed metaphor in a fast recap sentence. | Left; the picture shows the crates on the open WebSocket. |
| 15:26 | S07 | polish | The line-count bars label `nova_sonic/session.py` while the voice says "the Nova file". | Left; same thing, the screen is exact. |
| (known) | S05, S10 | polish | The two brief overlaps already listed under "Decisions and known limitations" (S05 chip touching the Nova label; S10 label passing over the bubble). | Left, as recorded above. |

Counts: **1 wrong, 4 confusing, 6 polish.** The wrong item and all four confusing items were fixed at the source;
polish items are noted and left.

Re-checks after the fixes: `explainer.check` on `s04_mic`, `s05_open_line`, `s08_brackets` (OK, nothing left on
screen at the end); each re-rendered at 480p (`--only … --render-only --jobs 1`) and inspected on frames around the
changed beats; `script.md` 4,010 words (`explainer.script`). The zh subtitles stay sentence-aligned
(`check_narration(…, 'zh')` prints `[]`): the bracketed glosses such as 采样率（sample rate） were rewritten without
brackets (采样率，也就是 sample rate), four `stream_speech`-style names are written as the narration says them, and
`i18n/zh/glossary.yaml` (subtitles only, no `terms:`) lists the Latin words the Chinese line keeps.
