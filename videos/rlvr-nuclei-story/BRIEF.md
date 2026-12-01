# Brief: Pickier or smarter? What RL really did to a nucleus finder

Episode request: [issue #134](https://github.com/JunyiZhou-Conny/Explainer_Videos/issues/134). The episode tells the
whole story of one RL-for-segmentation project, from Sep 27 to the Night-1 results of Nov 27, 2026.

## The episode

- **Learning objective.**
  - Conny can explain, in plain words, every term:
    - hit, false alarm, near-miss and its double penalty;
    - IoU, and PQ = SQ × DQ;
    - coverage, the 16-vote curve, "on vs above the curve", and the vote bar;
    - the false-box price λ.
  - Conny can explain every experiment and what it showed:
    - RL from scratch, SFT, input resolution and the oracle ceiling;
    - GRPO against matched SFT;
    - Night 1: the vote curve, the price dial and the matched-SFT coverage gap;
    - the weak 224 px start, the 27B hint and the retracted claim.
- **Audience.** An ML researcher with no biology background.
  - Knows RL, SFT, LoRA, sampling temperature and precision/recall.
  - Has never seen an H&E slide, does not know what a nucleus looks like, and has never met PQ.
  - The simulated target viewer in QA is this person, "Conny".
- **Style / format.**
  - `3b1b` (ready style), about 18 minutes in 6 chapters. Keep the total within 16–20 minutes and enforce the length
    in the script review (docs/PLAYBOOK.md §2.3).
  - Saved production defaults: English narration (Kokoro `af_heart`, 0.95), burned Chinese-above-English captions, a
    composed score (engine default), 1920×1080 at 30 fps.
- **Evidence rule.**
  - Every number on screen or in the narration comes from `SOURCES.md`; cite its fact ID in the script.
  - Charts and crops draw from `data/`. Those files are generated from the project's own result files and checked
    against them.
  - Real images are only the three validation crops and the demo overlay in `assets/`; everything else is drawn.
  - No number from memory, and no rounding beyond `SOURCES.md` §0.

## Binding decisions (from the owner)

1. **Publishing: "publish when done", but only after Conny's explicit yes.**
   - Produce the episode to the `ready` stage and stop. Never merge.
   - Conny watches the finished video from the PR's `full-render` CI artifact, and only an explicit yes from Conny
     merges it. Then the normal release → Bilibili pipeline runs.
2. **Public-safety rules.**
   - No people's names at all (no mentor, teammate or author names, except the dataset citation "Kumar et al.").
   - No institution, course or cluster names, and no email content. Say "one H200 GPU".
3. **Validation results only.** Nothing from the official test set. It is mentioned only as "sealed until the analysis
   freeze" (`E4`).
4. **The 27B result is a hint.** On screen it is always labelled UNCONFIRMED (`D16`), with the caveat that the 27B
   start already sits above its own curve (`D16b`).
5. **Licence (MoNuSeg images, CC BY-NC-SA 4.0).**
   - The end card credits both Kumar et al. citations, the licence name and link, and the TCGA acknowledgement, and
     says the crops and outlines are ours. The text is in `SOURCES.md` §8.
   - The adapted images stay under CC BY-NC-SA 4.0, and the upload is non-commercial (no monetisation).
   - If any of this cannot be met, replace the real crops with drawn diagrams.
6. **Night 2 (launched Nov 28) stays out.** It appears only as open questions with frozen predictions (`E1`–`E3`). No Night-2
   result.

## Must include: the six chapters

| # | Minutes | Content | Key visual | Facts |
|---|---|---|---|---|
| 1 | 1 | Hook: "RL made the model score higher but find fewer nuclei. How?" | Crop A, before and after RL: the single answer drops a false alarm (PQ up), while the 16 tries no longer reach the two pale nuclei at the edge (coverage 5/5 → 3/5) | `B7`–`B9`, `D3`, `D9` |
| 2 | 3 | The task and the pipeline. An H&E crop and its nuclei. Qwen writes boxes + points on a 0–1000 grid, and a frozen SAM traces the outlines. The data: 30 official images (23 used), 256 training and 64 validation crops, 384 nuclei, 4 held-out patients | Pointer and tracer: one real box + point becomes a SAM outline (`crops.json` → `B.pointer_tracer_demo`); crop C to show what nuclei look like | `A1`–`A11` |
| 3 | 4 | How we score. IoU, hit, false alarm, near-miss (the double penalty); PQ = SQ × DQ worked on the demo (283 hits, 30 false alarms, 76 misses give 0.616); sampling and coverage. Pause question | Animated IoU overlap; crop B's real answer (2 hits, 1 near-miss, 1 box on no nucleus); 16 tries lighting up crop A's nuclei; the coverage-vs-tries curve | `B1`–`B6`, `B10`–`B13`, §1 |
| 4 | 4 | The journey, Sep → Nov.<br>- RL from scratch fails (PQ 0.013; about 1 box per image).<br>- SFT teaches the format (0.375 / 0.429).<br>- Resolution (448 px, about 0.45).<br>- The ceiling (0.773).<br>- How GRPO works (8 tries, compare within the group).<br>- GRPO cuts false alarms but finds no more nuclei (20% never tried; an extra box is worth about 0) | Timeline with PQ bars; the group of 8 | `C1`–`C12` |
| 5 | 5 | Night 1.<br>- Build the 16-vote curve live; RL lands on it (vote bar 4 → mostly 6: "stricter").<br>- The λ price dial.<br>- The coverage cost against matched SFT.<br>- The weak 224 px start lands above its curve (+15.7: real skill).<br>- The 27B hint (UNCONFIRMED).<br>- A retracted claim, and why we pre-register | The curve with each arm's point (`data/vote_curve_9b.json`); the price-tag seesaw (`data/lambda_dial.csv`); the 224 curve (`data/vote_curve_224.json`) | `D1`–`D27` |
| 6 | 1.5 | What's next: Night 2 as open questions (forgive near-misses, the 27B replicate, a third seed), the sealed test envelope, the message so far; recap of the terms | Question cards; a sealed envelope | `E1`–`E5` |

## Skip

- Night-2 results.
- Any test-set number.
- People's names, institutions, course details and cluster names.
- Compute cost, job IDs and queue stories.
- Side experiments outside this outline (other data mixes, vision-encoder training, the zoom probe).

## Content gates for this episode (AGENTS.md), with suggestions

1. **Pause-and-ponder moments**, about one every 2 minutes (about 9). Candidates:
   - Ch1: "How can a score go up while fewer nuclei are found?" (answered in Ch5).
   - Ch2: "A box written as [500, 500, 600, 600] on the 0–1000 grid: where is it on a 128 px crop?" (64–76.8 px, `A6`).
   - Ch3: "A box half-on a nucleus: hit or false alarm, and how many times is it punished?" (twice, `B13`).
   - Ch3: "One random try finds 43% of the nuclei; what do 16 tries find?" (79%, `B10`–`B11`).
   - Ch4: "If none of the 8 tries ever hits a nucleus, what can GRPO learn about it?" (nothing, `C11`).
   - Ch5: "Before we look: on, above or below the curve?" (on, `D4`).
   - Ch5: "Raise the price of a wrong box: what happens to coverage?" (it falls, `D9`).
   - Ch5: "Why would a plain re-run with a new seed lose 28 hard nuclei?" (chance, `D25`).
2. **A real animated mechanism per core idea.** IoU overlap, PQ = SQ × DQ, coverage growing with tries, the vote
   curve being built from the 16 answers (crop A's vote groups are in `crops.json`), and GRPO's group comparison.
3. **A content recap at the end** (Ch6).

## Accuracy traps (read `SOURCES.md` §0 and §7 before scripting)

- **Coverage and the vote curve use box overlap; PQ uses SAM outlines.** Keep them apart.
- **One answer vs 16.** PQ and hits come from one answer per crop; coverage comes from 16 sampled answers per crop.
- **PQ at the strong start goes up, not flat.** It rises from 0.450 to 0.464–0.493. Say "flat" only when comparing
  prices with each other (`E5`).
- **The retraction is about three runs.** They lost 33–36 hard nuclei, under the bar of 42. The most expensive price
  (λ 1.0) lost exactly 42 (`D26`).
- **"RL lands on the curve"** means the strong 448 px start. One λ 0.08 seed lands slightly above (`D7`). The weak
  224 px start lands above (`D19`).
- **"Finds no more nuclei"** (Ch4) is against matched SFT, and Night 1 refines it (`SOURCES.md` §7).
- **The seed-43 coverage gap** is 14 nuclei (+0.036), not +0.037 (`D17`–`D18`).
- **No real per-try rewards for GRPO's group of 8.** This pack has none. Draw the group comparison without numbers
  (better or worse than the group's average). Any illustrative value must be labelled "illustrative" on screen and
  listed as such in `SOURCES.md`, as `videos/git-branch-pointer` does for its illustrative node names.
