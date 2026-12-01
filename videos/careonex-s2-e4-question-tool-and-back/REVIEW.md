# REVIEW · CareOneX S2 E4 · The tool call, retrieve and the way back

Waiver: **Conny's review is optional by default since 2026-10-22.** Every decision below was taken
without asking.


> **The 720p draft of 2026-12-01 (`output/*_720p30*.mp4`, 29:56) predates the fixes of the
> simulated-target-viewer QA pass below** (S01, S08, S11, S12, S13 narration or layout; `exercises.md`).
> Those files are the review draft only. The released cut is rebuilt by CI from the committed sources, so
> it carries the fixes; timestamps in the QA table refer to the draft.

**Human review:** listening sign-off given by Conny on 2026-12-01 for the whole of season 2, before publication: 「I sign off on season 2, publish it」.

## Outputs (2026-12-01, assembly agent; 720p30, Kokoro af_heart 0.95, music bed seed 4)

| File (`output/`) | Duration | Streams |
| --- | --- | --- |
| `careonex-s2-e4-question-tool-and-back_720p30.mp4` (clean, with music) | 1796.4 s (29:56) | h264 1280x720 + AAC |
| `careonex-s2-e4-question-tool-and-back_720p30.zh-en.mp4` (bilingual subtitles burned, with music) | 1796.4 s | video + audio |
| `careonex-s2-e4-question-tool-and-back_part1_720p30.mp4` (S01–S06, with music) | 949.2 s (15:49) | video + audio |
| `careonex-s2-e4-question-tool-and-back_part2_720p30.mp4` (S07–S13, with music) | 847.2 s (14:07) | video + audio |
| `*.nomusic.mp4` (full, part 1, part 2) | same | narration only |

Plus `.srt`, `.zh.srt`, `.zh-en.srt/.ass` (full and per part), `chapters*.txt`, `transcript.md`,
`*.music.wav`. Parts get subtitle files; only the full cut has the burned copy (build default).

Scene durations (s): S01 109.1 · S02 171.8 · S03 108.7 · S04 134.8 · S05 279.9 · S06 144.9 · S07 82.5 ·
S08 159.7 · S09 74.0 · S10 110.2 · S11 155.8 · S12 71.9 · S13 193.0.

## Length
29:56 against the brief's ~35 min estimate: −14 %, inside ±20 %. Narration is 4,579 words
(`explainer.script`; brief ~4,650, −2 %); the difference is the brief's ×1.3 allowance for timers and
captures, which the scenes did not need. Kept as is (no padding). Part 1 15:49, part 2 14:07; the seam
is the end of S06 (ponder P3 over the five cards), as the brief planned.

## What was checked
- All 13 scenes in `video.yaml` exist and render at 720p30. `explainer.check` on the scenes edited at
  assembly (S02, S06, S10, S11, S13): no OUT findings except the intentional full-frame dimmer behind
  three ponder cards; every scene ends with 0 mobjects on screen. Remaining SMALL findings are the
  known ones (tracker chips ~16 pt, the QUICK CHECK header, short-lived 17–18 pt reference labels).
- ffprobe: all seven mp4s have h264 1280x720 video and an AAC audio stream; durations above.
- Frames: 6 per scene from the 720p scene renders (3 %, 20 %, 40 %, 60 %, 80 %, 97 %), the five ponder
  moments, and 24 frames of the full cut at every scene boundary ±2 s. No blank stretch, clean hand-offs
  between scenes.
- Burned copy: frames at 40 s, 700 s and 1300 s show Chinese above English in the band under the picture.
- Audio: integrated loudness −16.4 LUFS (music mix); voice −14.9 LUFS, music −32 LUFS under speech,
  −20.9 LUFS in gaps. `silencedetect` (−45 dB, ≥ 4 s) on the narration-only cut finds exactly five gaps,
  the five 8 s ponders (S02, S05, S06, S11, S13): no missing narration. In the S02 ponder the music cut
  measures −25.9 dB mean against −91 dB narration-only, so the bed is audible there.
- Privacy grep over the episode folder (12-digit numbers, e-mail addresses, awsapps, `*.on.aws`
  hostnames, AKIA keys, GitHub URLs, KB ids): no hits. `knowledge_base_id` is shown only as `<KB_ID>`,
  `"mock"` or `"kb-…"`; the account id only as `<TEAM_ACCOUNT_ID>`; the caller's phone 201-555-0147 is
  the reserved fictional 555-01xx range.

## Fixes made at assembly
- **S10:** the "could not verify" sign moved from x = 5.0 to 4.82 (it reached x = 6.77, past the safe area).
- **S02:** the "Nova's choice: prompt only, no code check" stamp was rotated over the tool list and hid
  two tool names; it now sits flat under the menu (22 pt). The source tag shortened to
  "…request-path.md:144" so it no longer runs into the stamp. The `nova_sonic/session.py:140-141` code
  line crossed both the web and Nova boxes; it now has its own opaque panel.
- **S02, S11, S13 ponders:** the card sat over the scene with text peeking through; a full-frame dimmer
  (BG at 82 %) now fades in under the card and fades out with it.
- **S06 ponder P3 (end of part 1):** everything except the five final cards is faded before the card, so
  the funnel leftovers no longer peek around it.

## Decisions
- **Music at 16 kHz.** The first final stitch through the 24 kHz wrapper was OOM-killed in the music
  step (12.2 GB RSS for a 30-min score on the shared 14 GB limit), leaving a cut without music. A
  wrapper with `music.SR = 16000` (`scratchpad/e4tools/build16k.py`, same as the E0 wrapper otherwise)
  finished. The bed is soft pads under speech, so the lower sample rate is not audible in practice.
- Scenes were pre-rendered at 720p outside the shared lock (render-only needs no lock); only the
  `--no-render` stitch with music and burn ran under `final-build.lock`.

## Known limitations
- Small labels: the journey tracker chips render at ~16 pt (`common.tracker` scales the row to fit
  12.6 units) and a few reference labels are 17–18 pt for a moment. Legible at 720p.
- S04: the JSON keys in the body panel are about one character out of line with each other (cosmetic).
- Some transient overlaps during animations (a packet dot passing over a box label in S01, a card
  half-way through a move in S08) last under a second.
- INFERRED claims stay tagged on screen (cards-before-voice ordering in a real Nova call, the dropped
  connection mid-answer, host location of `./data/intakes/`); they need the live captures listed in
  `BRIEF.md` ("Needs a live capture").
- The bilingual burned copy is made for the full cut only; parts carry `.zh-en.srt/.ass` files instead.

## Simulated target-viewer QA (full draft, 2026-12-01)

**Viewer simulated:** Conny: knows Python and RAG well, has watched S2 E1 and E3, new to infrastructure, AWS and
front/back-end. **Material:** `script.md` scene by scene against the timed subtitles
(`output/careonex-s2-e4-question-tool-and-back_720p30.srt`) and 52 frames of the full 720p draft (four per
scene at 25 / 45 / 65 / 85 % of each chapter, tiled; S01 26–92 s … S13 1650–1766 s). Question asked at each
beat: would she understand it at first hearing, and is anything she hears false or contradicted elsewhere?
Prompted by the Codex review on the PR (gate 5 had not been recorded).

| Timestamp (draft) | Scene | Kind | Finding | Fix or decision |
| --- | --- | --- | --- | --- |
| 17:35 | S08 | wrong | "A table becomes one sentence per row … JACC, age 60 plus, income limit 2026, 4,855 dollars a month" is said as a fact. The row is a unit test's toy input (`checks/policies.py`, `test_passage_format.py`); S05 (12:11) gave JACC's reviewed limit as "up to about 1,090". A RAG-literate viewer hears two contradictory JACC limits. | **Fixed.** Narration: "…labelled by its column, as in this toy row from a unit test: JACC…"; the screen already labels the panel "the unit test's own inputs". zh line updated. |
| 29:45 | S13 | wrong | "The answers, and eight more questions, are in the exercises" (also on screen): no `exercises.md` existed. | **Fixed.** `exercises.md` written: the nine recap questions with answers checked against `BRIEF.md` / `SOURCES.md`, plus the brief's eight hands-on exercises (no private data). |
| 01:04 | S01 | confusing | "episode 3 measured the beep arriving…": "the beep" is never introduced in this episode. | **Fixed.** "…measured the fake voice's beep arriving…" (zh: 假语音的提示音（beep）). |
| 24:22 | S11 | confusing | "The phone gate is fail closed": infrastructure jargon, not glossed for her. | **Fixed.** "…fail closed: when in doubt, it stays shut." (zh already glossed; extended.) |
| 25:42 | S12 | confusing | "The bridge checks the origin first": `Origin` is a browser/web concept she has not met. | **Fixed.** "…checks the origin first, the web page the request came from, then a small form…" (anchors unchanged). |
| 29:08 | S13 | confusing | "the stages that decide what is true, eleven, fourteen and fifteen": stage 11 is the key and the form, which refuse requests but decide nothing about content; the filter (stage 12) does decide which programs' passages can come back. | **Fixed** (deliberate deviation from the brief's "11, 14, 15"): narration, scorecard text and the highlight now say 12, 14, 15. The M3 chip "a key and a reranker on 11 and 14" is unchanged and correct. |
| 00:51 | S01 | polish | `audioOutput` label ran to x = 6.70, past the 6.6 safe area (lint OUT). | Fixed (label right-aligned to its crate). |
| 25:48 | S12 | polish | The "one HTTP client for both" caption and its code quote sat on the typed-path arrow and ran into the `forward_to_retrieve` box. | Fixed (caption moved below the boxes, y = −0.5; it fades before the body notes arrive). |
| 00:41 | S01 | polish | "the bridge" and its 0.12 s poll assume E3; she has seen E3 and the screen labels `bridge · server.py`. | Kept. |
| 09:02–10:30 | S05 | polish | 503 / 401 / 422 arrive quickly for a back-end newcomer. Each is glossed in the same sentence ("when reranking is off", "a wrong header", "the form"). | Kept. |
| 14:24 | S06 | polish | The inset switches to "the JACC toy" ($2,901 / $4,855) while the narration speaks generally about figures; the inset is labelled toy + `checks/policies.py`. | Kept (label carries it). |
| 15:17 | S06 | polish | Why "county" is a curated alias is stated, not shown; the answer to the hook's JACC card lands in one breath. | Kept; exercise 1 lets her check it. |
| 16:30 | S07 | polish | "The curated passage above it has none" means no rerank score; the screen shows `rerank_score: null`. | Kept. |
| 22:37 / 26:15 | S10, S12 | polish | 502 / 504 / "bad gateway" are status-code names without a gloss; the screen shows the strings and the sentence says what happened. | Kept. |
| 27:10 | S13 | polish | "base 64" unglossed; she knows Python. | Kept. |

No wrong or confusing finding in S02, S03, S04, S05, S06, S07, S09 or S10 at first hearing: the claim-ticket, glued-query,
literal-request, letter-in-envelope and all-roads-to-unverified mechanisms read clearly in the frames, and no
sampled frame showed overlap or clipping beyond the transient ones already listed under Known limitations.

**Totals:** 2 wrong (both fixed), 4 confusing (all fixed), 9 polish (2 fixed, 7 kept).

**After the fixes:** `explainer.check` on S01, S08, S11, S12, S13 (no new OUT/SMALL; S13 keeps only the intentional
full-frame ponder dimmer); 480p re-renders of those five scenes with frames inspected (S01 `audioOutput` inside the
safe area; S08 move-two panel; S11 phone gate; S12 typed path with the moved caption; S13 scorecard with 12/14/15 highlighted);
`check_narration(…, 'zh')` prints `[]`: sentence alignment was already clean, and the voice-hygiene findings (no
zh glossary, bracketed glosses) were cleared by adding `i18n/zh/glossary.yaml` (allowed Latin words, as S2 E3 does)
and `say:` lines without the bracketed glosses (subtitles unchanged; there is no Chinese voice);
`tools/release_episode.py … --preflight` passes.
