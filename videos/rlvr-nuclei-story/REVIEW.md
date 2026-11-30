# Review record: Pickier or smarter? What RL really did to a nucleus finder

Produced through the episode lifecycle (issue #134, PR #135) by a Claude Code cloud session.
Verified facts and unclaimed reviews are kept separate.

## Script review (before any animation)

Two independent reviewers read script v1 (2,633 words, 1,112 s of narration) and reported
without editing; all *wrong* and *confusing* findings were fixed in v2.

- **Fact check against SOURCES.md** (7 misleading, 9 polish). Fixed: the recap no longer
  re-asserts the retracted "RL abandons hard nuclei" (s19); "found 313 nuclei" → "drew 313
  outlines" (s06, B1/B2); "every result is measured on the 64 patches" scoped to "unless we
  say otherwise" (s02); the hook's "finds fewer" tied to the 16 tries (s01, B8); "10 of 16"
  explained as measured points (s16, D22); the chance-model sentence reordered (s17, D25);
  PQ's rise over the start now says four of six arms clear the 0.03 noise bar (s14, D8/E5);
  the later Night-1 runs' 18–28 losses added beside λ 1.0's 42 (s17, D26); the 27B hint is
  called unconfirmed on the line that states it (s16, D16); C11/C12 scoped to the 27B
  three-dataset run (s11); "an overnight run" → runs (s08, C3); "start for chapter five" →
  "strong start, where Night 1 begins" (s09). Polish kept on screen rather than spoken: the
  dTP intervals of D5, D7 and D16b.
- **Simulated target viewer** (an ML researcher with no biology). Fixed: one name for the
  control ("matched SFT") introduced in s11; the 224 px runs in s11 named as starting from
  the 224 px model; the 128 px patch enlarged to 224/448 explained (s09); seeds introduced
  before use (s14) and the λ 0.08 exception said without jargon (s13); "an extra box was a
  hit only 30 percent of the time" (s11, C12); "half" no longer means two things (s04/s05);
  the hook score tied to PQ (s06); the vote curve's axes spoken (s12); the vote bar defined
  (s13); "95 percent interval" said once (s13); coverage baseline restated (s14); number-dense
  sentences thinned (s07, s11, s16) with the dropped numbers kept on screen.
- Spoken-form fixes from a Kokoro phoneme check: "I-o-U", "one to three", "re-sample".

## Owner's fact-check against the original result files (issue #134, 2026-11-29)

The owner's local session checked `script.json` @ 278fc8e against SOURCES.md and the result files on the
laptop. It found 7 items. All are applied as of the commit after dd46d504; they were missed in the first full
cut and are corrected before the final build:
1. s11 line 5, **major:** "RL learned to drop boxes" → "place its boxes more carefully". RL's box count
   stayed about flat in the mechanism study. The on-screen moral was changed to match.
2. s01 line 5: "never boxed again" → "never found again". Checked in `crops.json`: nucleus 4 still draws
   boxes, best IoU 0.12 for seed 42 and 0.35 for seed 43, but is never hit. SOURCES B8 wording aligned.
3. s11 line 1: the 0.470 / 0.479 RL run named as the PQ-reward run (C8).
4. s11 line 3: "hits barely moved" → "minus 20 to plus 11, with no consistent gain". The suggested "hits
   never went up" was not used, because C10's range includes +11.
5. s14 line 1: λ 0.25 seed 42 and λ 0.5 ran just before Night 1, so the line now counts "Night 1 and the
   two runs just before it". An on-screen note says the same.
6. s19 line 1: PQ "as high as 0.493, clearing the noise bar in four of six runs" (§0 rule 2, D8). The
   on-screen recap was changed to match.
7. s18 line 0: "Night 2 was launched on November 28", and its results stay out. SOURCES §6 and BRIEF
   rule 6 wording updated.

## Content gates (AGENTS.md)

1. **Hook** — s01 opens on the puzzle on a real validation crop: the score goes up (PQ 0.450 →
   0.486, and the crop's own 0.280 → 0.351) while the 16 tries find 3 of 5 nuclei instead of 5 of 5.
   It ends on a pause card. ✔
2. **Intuition before formalism; an animated mechanism per core idea:**
   - live IoU overlap with a moving box (s04);
   - crop B's real answer scored box by box, with the near-miss's double penalty (s05);
   - DQ/SQ/PQ built on the real whole-image demo (s06);
   - 16 tries replayed on crop A, with the hit counters checked against `B7` by an assert, and
     the coverage-vs-tries curve (s07);
   - pointer → box + point → the real SAM outline (s03);
   - GRPO's group of 8 against the group average, with heights labelled illustrative (s10);
   - crop A's real vote groups and the bar m sweeping, building the D1 curve (s12);
   - each arm landing on the curve (s13);
   - the price dial (s14). ✔
3. **Pause-and-ponder and recap.** Pause cards in s01, s03, s05, s07, s10, s13, s14 and s15. The
   s17 question and the s18 open questions add three more: about one every 1.8 minutes. s19 recaps
   the terms and answers the puzzle, then shows the credits end card. ✔
4. **Written for the ear, word-anchored cues.**
   - The script was checked against Kokoro's phonemizer: "I-o-U", "one to three", "re-sample".
   - Reveals are driven by `wait_until` word anchors. The full build fails on a missing anchor,
     and none were missing.
   - Numbers that are hard to follow by ear stay on screen rather than in the narration. ✔
5. **Simulated target-viewer QA over the full draft** — see the next section. ✔
6. **Measured checks** — see Verified. **Human review:** Conny waived listening review on
   2026-10-22, as AGENTS.md records:

   > 我大概率是不会进行审片的，因为我觉得做得已经非常好了，就让bugbot来检查就好了

   This episode's own brief, BRIEF.md decision 1, still holds the merge until Conny's explicit
   yes after watching the `full-render` output.

## Whole-video QA (first full render, 2026-11-29)

Two independent reviewers worked from the clean draft: frames every 15 s, the timed captions, the
scene code and SOURCES.md. One acted as the simulated target viewer, the other as director and
fact checker. **No wrong numbers were found.** All values on screen were checked against
B3–B13, C2–C12, D1–D27 and E1–E4. The binding rules hold: UNCONFIRMED on the 27B hint, no Night-2
results, no test-set numbers, no names beyond the citation, and the full §8 credits.

Fixed in round 1 (commit 354c3e8e), then rebuilt:
- [s06 ~5:22][caption band] PROBLEM: "118 s on one H200 GPU" sat inside the band. FIX: moved into
  the caption above the image.
- [s16 ~15:20][confusing] PROBLEM: the 224 px runs "only drop boxes" in chapter 4 but show "real
  skill" in chapter 5. FIX: one bridging clause in the narration ("where RL kept its hits and
  halved its false alarms", C9). Its 0.364 vs 0.375 is now labelled as the merged copy (D21).
- [s16 ~16:20][confusing] PROBLEM: the 27B hint ran under the heading "A weak start". FIX: the
  title switches to "A 27B hint (unconfirmed)".
- [s16][layout / §0.1] PROBLEM: stacked per-run dTP labels. FIX: one line of run values; the
  prediction block was kept out of the plot.
- [s13][§0.1] PROBLEM: "seed 42: +5.1" had no interval. FIX: now [−11.4, +19.9]. The "stricter,
  not smarter" card no longer covers the bar-4/bar-6 labels, and the start label moved off the
  arrows.
- [s14][confusing] PROBLEM: the PQ panel had no start line early on. FIX: the dashed "start 0.450"
  now arrives with the axes.
- [s11][confusing] PROBLEM: "an extra box earns about nothing" came before the reward was
  explained. FIX: an on-screen note ("a hit earns its overlap; a false alarm pays a price").
- [s10][confusing] PROBLEM: the no-signal step was unclear. FIX: it now says the rewards differ
  only through other nuclei, and "illustrative heights" stays on screen.
- Polish: s01 headline now names the run (λ 0.25, seed 42); "patches" is used everywhere on screen;
  fixed s04 "example boxes", s07 78.9% label, s09 clipped labels, s12 m=1/m=5 labels, s15 label
  spacing, s18 card widths, and s19 recap chart spacing.
- Not changed, after checking: the s01 after-RL counts and the s14 start line already existed (they
  animate between the 15 s samples); "hits barely moved" in s11 matches C10.

## Verified (final local render of 65e90b0d, 2026-11-30)

- **Output:** `outputs/rlvr-nuclei-story/rlvr-nuclei-story.mp4`, not tracked. sha256
  `aab06f7c795f9dcf80200a95b88eebac96420b02b7a371ef82412510dfb01808`.
  - 1185.03 s (target 1185.0), 1920×1080 @ 30 fps, H.264 + AAC.
  - 282 bilingual cues (zh above en), 19 chapters.
  - Sidecars are in `delivery/`.
- **Engine checks:** the 3b1b pixel style check passed on sampled frames of the clean render
  (background share, caption band tile by tile). Every scene was also checked at 480p against the
  band while it was built.
- **Mix:** voice −16.02 LUFS; music −33.18 LUFS under speech and −22.02 LUFS in gaps; mix −16.13
  LUFS; true peak −0.99 dBTP. Score coverage 0.563, with 1,629 notes and 105 fx.
- **Frame budgets:** every scene fits its budget with no `BUDGET OVERRUN`, and no voiceover anchor
  is missing.
- **Evidence:**
  - Numbers come only from SOURCES.md; each script line cites its fact IDs.
  - Charts read `data/` directly (vote curves, λ dial, crops); `data/` was not edited.
  - Real images come only from `assets/`.
  - Illustrative values (the GRPO bar heights, the 12 lit dots for "at most 12", the 20-of-100
    grid for 19.7%, the IoU demo boxes) are labelled or are plain counts.
  - `rl_pqcount_g8x` is in `vote_curve_9b.json` but not in SOURCES D3, so it is not plotted.

## Toolkit problems met (not fixed in this episode PR)

- **Score memory.** `explainer/music.py::render()` passed 13 GB RSS on a 19:45 timeline and was
  OOM-killed twice in the 16 GB container. The local build used a 12 GB swapfile. The CI
  `full-render` runner (2026-11-29, run 46221170183) composed the score without an OOM, so this is
  specific to the container. A separate toolkit task was started anyway.
- **Score length.** `add_score` decodes the clean render's AAC padding (55,555 frames = 1185.173 s)
  into `voice.wav`, so the mux ran 0.17 s past the target and `validate_output` refused it. The
  local final was built through an uncommitted wrapper that trims the voice to the target before the
  mix. The CI `full-render` failed on exactly this (`Final duration 1185.173 differs from target
  1185.0`); its `episode-135` artifact still holds the complete burned MP4. The toolkit fix is
  draft PR #138 (`atrim` at the target, with a test). Re-run `full-render` after it lands on `main`.
- **Pillow 13.** Manim 0.19's `Camera.display_image_mobject` crashes with Pillow 13
  (`Image.fromarray(np.zeros(...), mode="RGBA")`). `scenes.py` patches that one method locally.

## Not claimed

- No one has listened to the narration. No ASR round trip was run either: no speech recognizer is
  installed in the container. Pronunciation was checked only at the phoneme level (Kokoro G2P) for
  the episode's terms.
- The Chinese captions were reviewed only by the fact checker for agreement with the English. No
  separate translation pass was done.
- The QA passes read frames every 15 s plus contact sheets at 480p. That is not continuous playback.
