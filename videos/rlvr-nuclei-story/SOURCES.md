# Sources and evidence

Every number that may appear on screen or in the narration is listed here with its value and its source. **A number
that is not in this file does not go on screen.** Each fact has an ID (`A1`, `D7`, …) so script lines can cite it.

- **Where the sources live.** The sources are the project's own result files in the RLVR project folder on the owner's
  laptop, cited as `RLVR/<path>:<line>`. They are not in this repository. The two exceptions are the MoNuSeg data page
  and the Qwen3.5-9B model config, which are public web pages.
- **Checked when.** All values were rechecked against those files on 2026-11-28, before this pack was pushed. An
  independent read-only check followed; its result is recorded at the end of this file.
- **Data files are generated.** The machine-readable copies in `data/` were written by `data/build_facts.py`, which
  parses each report's text table and asserts that it agrees with the same report's JSON. It re-applies the project's
  own matching and voting code to stored model answers. `data/provenance.json` holds the sha256 of every source file
  it read.
- **Validation data only.** Everything is on validation data. The official MoNuSeg test set has never been opened and
  appears nowhere.

## 0. Rules for the script

1. **Rounding.**
   - Show PQ and coverage with 3 decimals, as printed (or coverage as a percentage, e.g. 78.9%), or as counts out of
     384, which are exact.
   - Show a hit difference (dTP) with 1 decimal and its 95% interval.
2. **Noise.** A difference only counts if it clears the pre-registered noise rules (A gap under 20 hits, or under 0.03 PQ, is noise, `D8`), so do not
   narrate small gaps as wins.
3. **Box proxy.** The coverage, vote-curve and near-miss numbers use box overlap. PQ and the training reward compare
   SAM's outlines with the true outlines (mask IoU). Say "box overlap" when it matters, and never mix the two in one
   comparison.
4. **One answer vs 16.**
   - PQ, hits and false alarms of an arm come from **one answer per crop** (greedy decoding, no randomness).
   - Coverage comes from **16 sampled answers per crop** (temperature 1).
5. **The 27B result is UNCONFIRMED** (`D16`). It may appear only as a hint, labelled unconfirmed on screen.
6. **Night 2** appears only as open questions with frozen predictions (`E1`–`E3`), never as results.
7. **No names.**
   - Name no people at all, except the dataset citation (Kumar et al.).
   - Name no institutions or course.
   - Say "one H200 GPU", not a cluster name.

## 1. Definitions (what each word means, exactly)

| Term | Plain meaning | Exact rule and source |
|---|---|---|
| IoU (overlap) | Area both shapes share ÷ area either covers | `RLVR/local-notes/outside-the-box-1126/analysis-threshold/voting_threshold.py` (`box_iou`) |
| Hit (true positive) | A box that sits well on a real nucleus | Box IoU > 0.5, one box per nucleus, highest overlap matched first (`match_pairs`, same file; convention restated in `RLVR/local-notes/paper-1119/RESEARCH-PLAN.md:215`) |
| False alarm (false positive) | A box matched to no nucleus | Any unmatched box. It covers both empty tissue and a near-miss. |
| Near-miss | A box half-on a nucleus (too big or shifted) | Unmatched box whose best IoU with a nucleus is 0.3–0.5. It is still a false alarm, and that nucleus still counts as missed: it is punished twice (`B13`) |
| Miss (false negative) | A real nucleus no box matched | GT nucleus left unmatched |
| PQ | One score for "found the right nuclei and outlined them well" | PQ = SQ × DQ, where DQ = TP / (TP + ½FP + ½FN) and SQ = mean IoU of matched pairs. Masks are matched at IoU > 0.5. Each crop's PQ is computed, then averaged over the 64 crops (`RLVR/S-Seg-RLVR-/runs/sft_20261017/review/sft-eight-arm-comparison.json`, field `metric_reporting_definitions.definitions.macro_pq`) |
| Coverage | What the model can find at all | Ask the same crop 16 times at temperature 1. A nucleus is covered if any of the 16 answers hits it. Coverage is the share of the 384 validation nuclei that are covered ("union@16", `run_9b-gateA2.txt` SUPPORT table, column `union`) |
| 16-vote curve | Make the start model stricter by voting | Pool the boxes of the start's 16 answers. Boxes that overlap (IoU > 0.5, at most one per answer) form a group whose vote = number of answers in it, and the group's box is the median box. Keep a group only if its vote ≥ m. Sweeping m from 16 down to 1 traces hits vs false alarms (`voting_threshold.py` docstring and `cluster`) |
| dTP ("above or on the curve") | Did training add skill, or only pickiness? | A trained model's single answer minus the curve's hits at the same false-alarm count, using linear interpolation between neighbouring m. Positive with an interval above 0 means above the curve (real skill); an interval containing 0 means on the curve (only pickier) (`RLVR/local-notes/outside-the-box-1126/gatea/core/core.py`, docstring "vote curve (d)") |
| Vote bar (m_eff) | How strict the single answer acts | For each nucleus: did the single answer find it? m_eff is the m whose rule "at least m of the start's 16 answers found it" agrees best with that pattern (`core.py` docstring "m_eff (d)") |
| False-box price λ | What RL pays for a wrong box | The "obj" reward is (sum of matched IoU − λ × false alarms), normalised to 0..1. A missed nucleus costs nothing beyond the credit it did not earn (`RLVR/support-worktree-20261119/nucleus_rl/grpo_rewards.py` docstring, branch `claude/objcredit-20261119`, commit a9d881d) |
| GRPO | RL by comparing tries | For each crop, several tries are each scored by the reward and compared with their group's average. Night 1 and the October 448 px runs used 8 tries at temperature 1, a small KL leash (β = 0.04) toward the SFT model, and learning rate 2e-5 (`RLVR/S-Seg-RLVR-/runs/grpo_20261020/<run>/arguments.json`: `group_size 8`, `temperature 1.0`, `beta 0.04`, `learning_rate 2e-05`). Exceptions are listed in `C7` |
| Seed | Same recipe, different random start | `seed` in each run's `arguments.json`; Night 1 used 42 and 43 |

## 2. Task, pipeline and data (chapter 2)

| ID | On screen | What it is | Source |
|---|---|---|---|
| A1 | 30 images | MoNuSeg's official training set: "Training data containing 30 images and around 22,000 nuclear boundary annotations". Our dataset is built from those 30 only | MoNuSeg data page https://monuseg.grand-challenge.org/Data/ (read 2026-11-28); `RLVR/S-Seg-RLVR-/data/monuseg_official30_grpo_v1/frozen_protocol.json` (`scope`, `source_archive_name` = training archive) |
| A2 | 23 images used | 19 training patients + 4 validation patients, one image each. 5 images were excluded for annotation defects, and 2 had no crop with 1–8 nuclei | `frozen_protocol.json`: `excluded_canonical_annotation_images` (5), `canonical_sources_with_zero_eligible_crops` (2), `patient_groups`; `train.jsonl` has 19 patients, `validation.jsonl` has 4 |
| A3 | 256 training crops, 64 validation crops | 128 px crops with 1–8 visible nuclei | `frozen_protocol.json`: `train_crops`, `validation_crops`, `sampling` |
| A4 | 384 nuclei | All nuclei in the 64 validation crops (6.0 per crop on average) | `validation.jsonl` (sum of `instance_count`); `RLVR/local-notes/outside-the-box-1126/gatea/core/run_9b-gateA2.txt:2` |
| A5 | 4 held-out patients | No patient appears in both training and validation | `frozen_protocol.json` `patient_groups.validation`; `sft-eight-arm-comparison.json` `scope.patient_and_source_disjoint` |
| A6 | 0–1000 grid | The model writes each nucleus as `{"box":[x0,y0,x1,y1],"point":[x,y]}` on a 0–1000 grid, converted to pixels as x × 128 / 1000 | `RLVR/S-Seg-RLVR-/runs/demo-20261127/sft-whole/result.json` (`prompt.coordinate_frame` = normalized1000); `voting_threshold.py` (`to_pixels`) |
| A7 | at most 8 objects | An answer with more than 8 objects, a box outside the grid, or a point outside its box is invalid | `voting_threshold.py` (`parse_completion`, `max_objects=8`) |
| A8 | frozen SAM 2.1 (tiny) | The "tracer" turns each box + point into an outline and is never trained (0 trainable parameters) | `RLVR/S-Seg-RLVR-/runs/grpo_7b_example_50/result.json` (`sam.trainable_parameters` = 0, `sam.unchanged` = true) |
| A9 | Qwen3.5-9B (main), Qwen3.6-27B | The "pointer" (vision-language model) | `RLVR/S-Seg-RLVR-/runs/demo-20261127/sft-whole/result.json` (`model.name` = Qwen/Qwen3.5-9B); `sft-eight-arm-comparison.json` rows |
| A10 | only a small adapter is trained | Rank-16 LoRA on the language layers; vision encoder and SAM stay frozen | `sft-eight-arm-comparison.json` `scope`: `language_lora_rank` 16, `vision_encoder_frozen`, `sam_frozen` |
| A11 | 448 px → 14 × 14 tokens; 224 px → 7 × 7 | A 128 px crop is resized to 448 × 448. Each visual token covers 32 × 32 px (patch 16, merge 2), giving 196 tokens; at 224 px it gets 49 | `RLVR/S-Seg-RLVR-/runs/demo-20261127/sft-whole/result.json` (`answers.processed_size` = [[448, 448]]); https://huggingface.co/Qwen/Qwen3.5-9B/raw/main/preprocessor_config.json (`patch_size` 16, `merge_size` 2; read 2026-11-28) |

## 3. How we score (chapter 3)

| ID | On screen | What it is | Source |
|---|---|---|---|
| B1 | demo: 313 found, 359 real | Start model run tile by tile over one whole 1000 × 1000 validation image (TCGA-B0-5710, a validation patient), then stitched | `RLVR/S-Seg-RLVR-/runs/demo-20261127/check-sft-whole.json`: `count` 313, `gt_count` 359 |
| B2 | 283 hits, 30 false alarms, 76 misses | Scored against the image's full reference mask | same file, `score_vs_full_reference_mask`: `tp` 283, `fp` 30, `fn` 76 |
| B3 | SQ 0.732, DQ 0.842, PQ 0.616 | Worked: DQ = 283 / (283 + 15 + 38) = 283 / 336 = 0.842; SQ = 207.05 / 283 = 0.732; PQ = 0.732 × 0.842 = 0.616 | same file: `sq` 0.7316, `dq` 0.8423, `pq` 0.6162, `iou_sum` 207.0486 (the builder asserts the arithmetic) |
| B4 | 118 s on one H200 | Whole image: 121 tiles of 128 px (stride 96), 732 boxes before stitching. Writing the answers took 106.4 s and SAM took 6.3 s | same file: `timings.total_seconds` 118.26, `answers_seconds` 106.44, `sam_seconds` 6.30, `tiles` 121, `objects` 732; `answers.gpu` = NVIDIA H200 |
| B5 | crop B: 2 hits, 1 near-miss, 1 box on no nucleus | Real crop TCGA-B0-5710 x768 y128 with 3 nuclei. The start model's answer has 4 boxes: hits at IoU 0.69 and 0.65, a near-miss at 0.41 on nucleus 1 (which stays missed), and one box with IoU 0.00 where no nucleus is annotated (a pale blob) | `data/crops.json` → `crops.B.greedy.start` (from `RLVR/S-Seg-RLVR-/runs/grpo_20261020/g6x-9b448c128-pq/before/completions.jsonl` + the crop's GT mask) |
| B6 | crop B logged score: TP 2, FP 2, FN 1, PQ 0.415 | The same answer scored with SAM masks agrees with the box labels | same entry, `logged_sam` (from `completions.jsonl` fields `tp`, `fp`, `fn`, `pq` = 0.4148) |
| B7 | crop A: 16 tries hit the 5 nuclei 10, 15, 4, 1, 1 times → 5 of 5 covered | Real crop TCGA-21-5786 x128 y512, start model, 16 sampled answers (1 invalid) | `data/crops.json` → `crops.A.answers_k16.start` (from `RLVR/local-notes/paper-1119/analysis/q2a-results/s9-h1c128/samples.jsonl`; equals its `tiles.jsonl` `hit_counts`) |
| B8 | after RL (price 0.25): 16, 16, 0, 4, 0 → 3 of 5 (seed 42); 15, 16, 0, 1, 0 → 3 of 5 (seed 43) | The same crop after RL. The two pale nuclei are never found (hit) again; one still draws near-miss boxes | `crops.A.answers_k16.rl_price025_s42` / `_s43` (from `q2a-results/q3a-obj025/` and `q2a-results/q4-obj025-s43-c300-try2/samples.jsonl`) |
| B9 | crop A single answer: 2 hits + 2 false alarms → 2 hits + 1 false alarm; crop PQ 0.280 → 0.351 | Hook visual: same crop, before and after RL (seed 42; seed 43 gives PQ 0.335) | `crops.A.greedy.start.logged_sam` (pq 0.2802) and `crops.A.greedy.rl_price025_s42.logged_sam` (pq 0.3511), `..._s43` (0.335) |
| B10 | coverage 0.789 = 303 of 384 | Start model coverage. One random try (temperature 1) finds 0.428 on average; the single greedy answer finds 231 of 384 = 0.602 (box) | `run_9b-gateA2.txt:394` (`union` 0.789, `psr` 0.428), `:534` (box 231/127); exact value 0.7890625 × 384 = 303 (`data/vote_curve_9b.json`) |
| B11 | 1 try 0.428 → 2: 0.558 → 4: 0.660 → 8: 0.731 → 16: 0.789 | Share of nuclei found by at least one of k tries (start model) | `run_9b-gateA2.txt:439` (R@k, k = 1 2 4 8 16) |
| B12 | 5.41 → 4.58 boxes per answer | RL (price 0.25, seed 42) writes fewer boxes than the start | `run_9b-gateA2.txt:394`, `:399` (`box/s`) |
| B13 | the double penalty | PQ: a near-miss adds ½ to the denominator as an FP **and** ½ as the FN of the nucleus it missed. Obj reward: the near-miss pays λ, and the nucleus earns nothing | PQ formula above; `grpo_rewards.py` docstring ("a missed nucleus costs nothing beyond the credit it did not earn") |

## 4. The journey, Sep 27 → Nov 13 (chapter 4)

Machine-readable copy: `data/journey.csv`.

| ID | On screen | What it is | Source |
|---|---|---|---|
| C1 | Sep 27 | Project start (first working session) | The owner's first session log (file `rollout-2026-09-27T12-52-51-….jsonl`); `RLVR/CLAUDE.md:3` |
| C2 | Oct 9: PQ 0.013 → 0.013 | RL straight from the base model (Qwen2.5-VL-7B, 50 GRPO steps) on 16 pilot crops: no change | `RLVR/S-Seg-RLVR-/runs/grpo_7b_example_50/result.json`: `before.mean_pq` 0.01310, `after.mean_pq` 0.01310 |
| C3 | Oct 16: best PQ 0.046, at most 12 of 384 found, about 1 object per image | Overnight RL from the base models (7B and 32B, 4 runs) on the 64 validation crops. Final adapters reached PQ 0.017–0.046 and matched 10–12 nuclei, writing 1.02–1.89 objects per image against 6.0 real nuclei per crop. The best of all 38 evaluations (including mid-training ones) reached 0.055 and 16 | `RLVR/S-Seg-RLVR-/runs/h200_overnight_20261016/experiment_summary.json` (every evaluation with `total_gt_count` 384; finals = the `after` blocks) |
| C4 | SFT: 9B 0.038 → 0.375; 27B 0.158 → 0.429 | Supervised fine-tuning on true boxes + points, 512 steps with D4 flips and rotations. Hits: 197 and 221 of 384. The older Qwen2.5-VL models: 7B 0.028 → 0.199, 32B 0.007 → 0.188 | `sft-eight-arm-comparison.json` rows (`pq_before`, `pq_final`, `tp_final`) |
| C5 | 448 px: about 0.45 | The same 9B SFT recipe at 448 px input (checkpoint 128) scores 0.450 (the adapter's own evaluation at step 128 gave 0.456), against 0.375 at 224 px (`C4`'s SFT evaluation). The merged copy of the 224 px model, used as the 224 px RL start, scores 0.364 (`D21`); merging costs about 0.01 PQ | `run_9b-gateA2.txt:534` (start answer, PQ 0.450), `:535` (0.456); 0.375 from `C4`; `RLVR/local-notes/grpo-20261020/STATUS.md:52` ("PQ 0.364, TP 192 (SFT eval: 0.375 / 197) -> merge costs ~0.01 PQ") |
| C6 | ceiling 0.773 | Oracle: the true tight boxes + interior points given to the same frozen SAM2.1-tiny give PQ 0.773 (372 of 384). So the gap is in the pointing, not the tracing | `RLVR/S-Seg-RLVR-/runs/grpo_20261020/diag-oracle/oracle.json` (`tiny.macro_pq` 0.7731, `tp` 372, `gt` 384); method in `RLVR/local-notes/grpo-20261020/STATUS.md:53` |
| C7 | 8 tries, compare within the group | GRPO settings of all Night-1 RL arms and the October 448 px runs: a group of 8, temperature 1, KL 0.04, lr 2e-5. Exceptions:<br>- the from-scratch runs (`C2`, `C3`) used groups of 2, at lr 1e-5 (and 5e-5 in two Oct 16 runs);<br>- G12 sampled at temperature 1.3;<br>- the 224 px G5 used lr 5e-5;<br>- one 27B run in `C10` used groups of 16.<br>KL 0.04 everywhere | run `arguments.json` (see "GRPO" in §1); `grpo_7b_example_50/arguments.json`; `h200_overnight_20261016/experiment_summary.json` (`runs[].command`: `--group-size 2`); `REPORT.md:63` |
| C8 | RL 0.470 / 0.479 vs SFT 0.406 / 0.419 | At 224 px, RL with the PQ reward against the same amount of continued SFT, at steps 200 / 400 | `RLVR/local-notes/outside-the-box-1126/gatea/core/run_9b-gateA1.txt:1396`, `:1397`, `:1408`, `:1409` |
| C9 | same hits, half the false alarms | At step 400, RL vs SFT: box hits 209 vs 208, false alarms 62 vs 135. Paired: hits +1.0 [−12.0, +14.0], false alarms −73.0 [−91.0, −55.0] | `run_9b-gateA1.txt:1397`, `:1409`, `:1418` |
| C10 | 6 matched pairs: hits −20 to +11, false alarms −6 to −40 | 27B, 3-dataset mix: GRPO against the same amount of extra SFT. PQ +0.003 to +0.013 | `RLVR/local-notes/mentor-report-1113/REPORT.md:10-13` |
| C11 | 19.7% never tried | Share of nuclei that none of the 8 training tries hit (box IoU > 0.5), early in 27B training on the 3-dataset mix. Those nuclei get no learning signal. In the October GRPO runs on MoNuSeg alone (9B and 27B) it is 26% | `REPORT.md:15`, `:80`; `RLVR/local-notes/mentor-report-1113/mechanism/MECHANISM.md:51`, `:53` |
| C12 | an extra box = 0.30 hits + 0.70 false alarms | So an extra box earns about nothing: +0.003 reward per extra box (27B, 3-dataset mix). On MoNuSeg alone (October runs, 9B and 27B) it is 0.18 / 0.82 | `REPORT.md:16`, `:86`; `MECHANISM.md:97-98` |

## 5. Night 1, Nov 26–27 (chapter 5)

All values in this section are 9B at 448 px on the 64 validation crops (384 nuclei), from
`RLVR/local-notes/outside-the-box-1126/gatea/core/run_9b-gateA2.txt`, unless another source is named.

### 5.1 The start model's 16-vote curve (`data/vote_curve_9b.json`)

| ID | On screen | Source |
|---|---|---|
| D1 | m = 1..16, hits: 282 259 248 238 226 218 208 201 190 170 153 130 115 101 71 28 | `run_9b-gateA2.txt:509` |
| D1 | m = 1..16, false alarms: 1749 316 175 116 82 71 58 42 33 23 15 11 5 4 3 2 | `run_9b-gateA2.txt:510` |
| D2 | best balance at m = 5: 226 hits, 82 false alarms (F1 0.653) | `run_9b-gateA2.txt:507` |

### 5.2 Where each arm's single answer lands (`data/vote_curve_9b.json`, `data/lambda_dial.csv`)

Every arm starts from the same SFT model and trains for 300 steps, except the PQ-reward run (433 steps, stopped by its
time budget, `RLVR/S-Seg-RLVR-/runs/grpo_20261020/g6x-9b448c128-pq/summary.json`). Each arm's λ, seed and step count
was checked in its `arguments.json`.

| ID | Arm | Single answer: hits / false alarms (box) | PQ | Coverage | dTP vs curve [95% CI] | Vote bar m_eff | Sources (`run_9b-gateA2.txt`) |
|---|---|---|---|---|---|---|---|
| D3 | Start (SFT) | 231 / 127 | 0.450 | 0.789 (303) | −8.9 [−22.8, +4.6] | 4 | :534, :394 |
| D3 | Extra SFT, seed 42 | 239 / 133 | 0.460 | 0.812 (312) | −1.9 [−16.2, +13.3] | 4 | :564, :406 |
| D3 | Extra SFT, seed 43 | 220 / 127 | 0.447 | 0.781 (300) | −19.9 [−35.8, −3.5] | 5 | :566, :408 |
| D3 | RL λ 0.08, seed 42 | 236 / 96 | 0.478 | 0.753 (289) | +5.1 [−11.4, +19.9] | 3 | :575, :411 |
| D3 | RL λ 0.08, seed 43 | 249 / 107 | 0.493 | 0.789 (303) | +14.2 [+0.9, +27.6] | 4 | :576, :414 |
| D3 | RL λ 0.25, seed 42 | 218 / 76 | 0.486 | 0.714 (274) | −3.6 [−23.0, +14.7] | 6 | :553, :399 |
| D3 | RL λ 0.25, seed 43 | 228 / 88 | 0.487 | 0.745 (286) | −0.1 [−15.5, +15.0] | 4 | :570, :413 |
| D3 | RL λ 0.5, seed 42 | 208 / 84 | 0.464 | 0.711 (273) | −18.7 [−33.0, −3.0] | 6 | :555, :400 |
| D3 | RL λ 1.0, seed 42 | 211 / 72 | 0.480 | 0.690 (265) | −7.7 [−26.6, +9.0] | 6 | :574, :412 |
| D3 | RL, PQ reward (G6x) | 217 / 93 | 0.474 | 0.719 (276) | −12.9 [−30.7, +3.8] | 6 | :540, :396 |

- Counts in brackets are exact: coverage × 384.
- Run notes:
  - λ 0.08 seed 43 crashed at step 292 and was resumed from step 250 to 300.
  - λ 0.08 seed 42's single answer comes from a separate evaluation of its final adapter (`RESEARCH-PLAN.md:444-447`).

| ID | On screen | What it is | Source |
|---|---|---|---|
| D4 | the 9B RL answers land on the curve: −7.8 [−20.2, +3.7] | Pool of the 6 earlier 9B GRPO runs (PQ, PQ+count ×3, λ 0.25, λ 0.5). Leaving out one patient at a time: 4 of 4 estimates have the same sign; within single patients, 3 of 4 | `run_9b-gateA2.txt:579` ("LOGO 4/4 within 3/4") |
| D5 | extra SFT also on the curve: −10.9 [−24.1, +3.6] | Pool of the two extra-SFT seeds | `run_9b-gateA2.txt:581` |
| D6 | vote bar: start 4 → RL mostly 6 | m_eff in the table: start 4, extra SFT 4 / 5, λ 0.25 6 / 4, λ 0.5 6, λ 1.0 6, PQ reward 6; the cheap price λ 0.08 stays at 3 / 4 | table above |
| D7 | one exception: λ 0.08 seed 43, +14.2 [+0.9, +27.6] | Lands slightly above the curve; its twin seed 42 is on it (+5.1 [−11.4, +19.9]). Below the 20-hit noise size and inside the pre-registered "on the curve" band (\|dTP\| ≤ 15) | `run_9b-gateA2.txt:575-576`; `RESEARCH-PLAN.md:468` |
| D8 | noise rules | On these 64 crops, a gap under 20 hits or 0.03 PQ is noise. The price-dial rule calls a point "on the curve" if \|dTP\| ≤ 15. Coverage gaps must beat max(0.03, 3 × the resample gap) | `RLVR/local-notes/paper-1119/RESEARCH-PLAN.md:216`, `:217`, `:225` |

### 5.3 The price dial λ (`data/lambda_dial.csv`, `data/lambda_dial_training.csv`)

| ID | On screen | What it is | Source |
|---|---|---|---|
| D9 | coverage falls as the price rises: 0.753 / 0.789 → 0.714 / 0.745 → 0.711 → 0.690 | λ 0.08 (2 seeds) → 0.25 (2 seeds) → 0.5 → 1.0 | `run_9b-gateA2.txt:411`, `:414`, `:399`, `:413`, `:400`, `:412`; readout `RESEARCH-PLAN.md:466` |
| D10 | while PQ stays flat: 0.464–0.493 | Single-answer PQ of the six λ arms: 0.478, 0.493, 0.486, 0.487, 0.464, 0.480 | table in 5.2 |
| D11 | on training crops: cheaper price = +0.47 / +0.90 boxes per answer | λ 0.08 − λ 0.25, steps 151–300: +0.474 [+0.401, +0.549] (seed 42), +0.898 [+0.809, +0.996] (seed 43, steps 151–292); λ 0.5: −0.301 [−0.363, −0.241]; λ 1.0: −0.726 [−0.812, −0.643] | `RLVR/local-notes/outside-the-box-1126/gatea/rollouts/rollouts-gateA1.txt:10-13` |
| D12 | on new crops the dial is "compressed and asymmetric": +38 / +40 boxes, but only −11 | Single-answer boxes over the 64 validation crops: λ 0.08 − λ 0.25 = 332 − 294 = +38 (seed 42; +0.59 per crop), 356 − 316 = +40 (seed 43; +0.63 per crop); λ 1.0 − λ 0.25 = 283 − 294 = −11 (−0.17 per crop, against −0.73 per try on training crops). Raising the price barely cuts boxes on new crops | box totals from the 5.2 table; `RESEARCH-PLAN.md:461-463` ("Validation: compressed and asymmetric."); training values `D11` |
| D13 | coverage gain from a cheaper price: +0.039 / +0.044 | Paired coverage gap λ 0.08 − λ 0.25: +0.0391 [+0.0078, +0.0718] (seed 42), +0.0443 [+0.0184, +0.0712] (seed 43); λ 1.0 − λ 0.25: −0.0234 [−0.0494, +0.0028] | `run_9b-gateA2.txt:705`, `:979`, `:722` |
| D14 | "the false-box price is a coverage dial" | The Night-1 reading, in the project's words | `RESEARCH-PLAN.md:469` |

### 5.4 The coverage cost of RL, against matched SFT

| ID | On screen | What it is | Source |
|---|---|---|---|
| D15 | pure noise: −0.013 [−0.049, +0.022] | Same start, only the sampling seed changed (the resample). The research log's earlier entry gives the upper bound as +0.019, from its own bootstrap; use the report's value | `run_9b-gateA2.txt:585`; `RESEARCH-PLAN.md:274` |
| D16a | RL squeeze: −0.076 [−0.115, −0.037] (seed 42), −0.044 [−0.080, −0.008] (seed 43) | Coverage of RL λ 0.25 minus the start; 4 of 4 patients | `run_9b-gateA2.txt:1115`, `:1047` |
| D17 | extra SFT keeps 38 more nuclei findable (seed 42) and 14 more (seed 43) | Coverage of extra SFT minus RL λ 0.25, same seed: +0.099 [+0.060, +0.141] = 312 − 274 nuclei (seed 42); +0.0365 [+0.009, +0.066] = 300 − 286 = 14 nuclei (seed 43). 4 of 4 patients in both | `run_9b-gateA2.txt:601`, `:945`; counts from `D3` |
| D18 | pre-registered bar: +0.04 in both seeds; seed 43 fell just short | +0.04 of 384 means at least 16 more nuclei; seed 43 had 14. The log's wording: "in both seeds RL leaves fewer nuclei findable than matched SFT (+0.10, +0.04; CIs exclude 0), below the pre-registered size in one seed" | `RESEARCH-PLAN.md:455-457` |

The research log writes `D17` as "+0.099 [+0.059, +0.141]" and "+0.037", and says the bar was missed "by 0.003".
The report's own values are +0.0601 for the lower bound and +0.0365 (exactly 14/384 = 0.03646) for the seed-43 gap,
so 3-decimal displays should read +0.060 and +0.036, and the shortfall is 0.0035. To avoid rounding fights on screen,
use the nucleus counts.

### 5.5 The weak 224 px start: real skill (`data/vote_curve_224.json`)

| ID | On screen | What it is | Source |
|---|---|---|---|
| D19 | +15.7 [+5.1, +28.3] above its own curve | Pool of the four 224 px RL runs' final answers (G1, G2, G3, G5) against the 224 px SFT start's own 16-vote curve. Leaving out one patient at a time: 4 of 4 same sign; within single patients, 3 of 4 | `run_9b-gateA1.txt:1414`, identical in `run_9b-validate4.txt:1048` (the whole block is byte-identical) |
| D20 | G1 +21.1, G2 +21.9, G5 +24.7; G3 −5.0; matched SFT −0.6 | Per run, with the continued-SFT control C1 on the curve. Rewards: G1 foreground overlap, G2 PQ, G3 foreground + count + separation, G5 PQ at a higher learning rate | `run_9b-gateA1.txt:1395`, `:1399`, `:1403`, `:1407`, `:1411`; rewards in each run's `arguments.json` |
| D20b | at the end, RL beats matched SFT at 224 px: PQ +0.043 to +0.055 | Final RL minus final continued SFT (C1): box hits +17 [+3, +32] (G1), +16 [+4, +29] (G2), +17 [+3, +31] (G5), with false alarms −62, −67, −72. With SAM outlines the hit gain is smaller (+0, +3, +9), but PQ rises by +0.043, +0.051, +0.055 (intervals above 0). G3: −0.036 | `run_9b-gateA1.txt:1421-1424` |
| D21 | 224 px start: PQ 0.364, coverage 0.729 | The weak start itself: the merged copy of the 224 px SFT model, whose own evaluation gave 0.375 (`C4`, `C5`) | `run_9b-gateA1.txt:1391`, `:1372` |
| D22 | the prediction failed: 10 of 16 points within the band, not ≥ 80% | Pre-registered: "≥ 80% of the 224 GRPO greedy points within [−20, +15] TP of its curve". It failed, so the pre-registered branch applies: at a weak start RL also adds discrimination | `RESEARCH-PLAN.md:232`, `:421` |

### 5.6 The 27B hint, UNCONFIRMED (`data/vote_curve_27b_val170_UNCONFIRMED.json`)

| ID | On screen | What it is | Source |
|---|---|---|---|
| D16 | 27B: +41.4 [+18.6, +63.9] — UNCONFIRMED | Pool of two 27B RL runs (G2 PQ, G5 recall-weighted PQ) against the 27B start's own curve, on a **different** validation set: 170 tiles, 977 nuclei, 24 patient groups from MoNuSeg + CoNSeP + PUMA. All 24 leave-one-group-out estimates agree in sign | `RLVR/local-notes/outside-the-box-1126/gatea/core/run_v170-gateA1.txt:136`, `:2` |
| D16b | but the start already sits +19.6 [−4.0, +43.2] above its own curve | So "answer minus curve" overstates what RL added. RL's move relative to the start's own answer is +21.9 [+2.3, +41.4]; matched SFT sits at +21.0 [−4.2, +50.7] | `run_v170-gateA1.txt:126`, `:136`, `:130` |
| D16c | pending: box-size check and an independent replicate | Verdict pending the Z7 check and Night-2 L1 | `RESEARCH-PLAN.md:427` |
| D16d | 27B coverage: start 0.815, RL 0.775 / 0.788, matched SFT 0.834 | The same squeeze at 27B: RL G2 − matched SFT = −0.059 [−0.079, −0.040]. Leaving out one group at a time: 24 of 24 same sign; within single groups, 19 of 24 | `run_v170-gateA1.txt:82-86`, `:174` ("LOGO 24/24 within 19/24") |

### 5.7 A claim we retracted, and why we pre-register

| ID | On screen | What it is | Source |
|---|---|---|---|
| D23 | rules frozen before any job | The Night-1 predictions and decision rules were frozen in a read-only file (sha256 bbda5f95…) before any job was generated or submitted | `RESEARCH-PLAN.md:212-213` |
| D24 | hard-66 | Nuclei the start's 16 answers hit only 1–3 times: 66. Never hit: 81 | `run_9b-gateA2.txt:482` |
| D25 | predicted chance loss 14.9; a plain resample lost 28 | A model of chance predicted 14.9 of the 66 would drop to 0 hits by luck. The start re-sampled with a new seed (no training at all) lost 28 | `run_9b-gateA2.txt:483`, `:486`; `RESEARCH-PLAN.md:276` |
| D26 | the three RL runs lost 33–36 < the bar of 42 | Frozen rule: a loss counts only if it is at least 1.5 × the resample's (1.5 × 28 = 42). When the claim was tested, the RL runs had lost 34 (PQ reward), 33 (λ 0.25) and 36 (λ 0.5). So "RL abandons hard nuclei", measured this way, was retracted. Later Night-1 RL arms (λ 0.08 ×2, λ 0.25 seed 43) lost 18–28, but the most expensive price, λ 1.0, lost exactly 42 and so meets the bar. Show that honestly if the λ arms appear | `run_9b-gateA2.txt:484`, `:487`, `:490`, `:491`, `:502-505`; `RESEARCH-PLAN.md:277` |
| D27 | what survives | RL mainly stops finding new nuclei. Of the 81 never-hit nuclei, the PQ-reward, λ 0.25 and λ 0.5 runs find 12, 10 and 11 after training, against 24 for the plain resample (PQ+count G8x: 18). Exploratory, no frozen rule | `RESEARCH-PLAN.md:278`; `run_9b-gateA2.txt:486-491` (column `gained(never)`) |

## 6. What's next (chapter 6): open questions only

Night 2 was launched on 2026-11-28; its results are not in this episode. The tie-breakers (D4) and the 27B replicate (L1) are running. The near-miss test (D1)
waits on new code and a 3-step canary, to launch by the morning of Nov 29 (`RESEARCH-PLAN.md:485-489`). **No Night-2
result appears in this video.** The predictions below were frozen in
`RLVR/local-notes/outside-the-box-1126/PREREG-20261126-PLAN.md`.

| ID | On screen | What it is | Source |
|---|---|---|---|
| E1 | Forgive near-misses: does coverage come back to ≥ 0.76? | D1: λ 0.25, but an unmatched box whose mask overlaps a still-unmatched nucleus by IoU 0.3–0.5 is neither fined nor paid. Seeds 42 and 43, 300 steps. Frozen prediction: coverage ≥ 0.76 in both seeds (now 0.714 / 0.745) | `PREREG-20261126-PLAN.md:533-552`; current values `D9` |
| E2 | Is the 27B hint real? | L1: an independently trained 27B start and RL pair. Threshold theory predicts the RL answer lands within 25 hits of its curve | `PREREG-20261126-PLAN.md:676-700` |
| E3 | Does a third seed change any verdict? | D4: tie-breakers (λ 1.0 seed 43, λ 0.25 seed 44, extra SFT seed 44), decided by the 3-seed mean against the same frozen bars | `PREREG-20261126-PLAN.md:643-655`; `RESEARCH-PLAN.md:487` |
| E4 | the sealed envelope | The official test set runs once, after the Dec 2 analysis freeze, on a model list named in advance, with no changes after any test output | `RESEARCH-PLAN.md:262-266` |
| E5 | the message so far | At a strong start, RL acts mostly like a learned confidence threshold. It trades coverage for precision: single-answer PQ rises over the start (0.450 → 0.464–0.493; the gain clears the 0.03 noise bar for λ 0.25 ×2, λ 0.08 seed 43 and λ 1.0) while coverage falls. At a weak start it adds real discrimination. The false-box price sets how much coverage is given up, while PQ stays about flat across prices. All of this is to be confirmed | `RESEARCH-PLAN.md:432`, `:466`, `:469`; `run_9b-gateA2.txt:1043`, `:1060`, `:1128`, `:1332` ("SAM PQ>=0.03: BEATS"); `:1026`, `:1077`, `:1145` ("noise") |

## 7. How the pieces fit (to keep the narration consistent)

- **"RL cuts false alarms but finds no more nuclei"** (chapter 4) rests on what we knew by mid-November. That is the
  27B matched pairs (`C10`) and the 224 px comparison at step 400 (`C9`), both measured against **the same amount of
  extra SFT**.
  - Night 1 refines it. At the strong 448 px start, RL's answer sits on the start's own vote curve: only pickier
    (`D4`).
  - At the weak 224 px start, the final RL answers sit above that start's curve (`D19`), and beat matched SFT on PQ
    (`D20b`): real skill.
  - Tell it as the story arc ("we thought RL only cut false alarms; it depends on how good the start is"), not as a
    contradiction.
- **"RL lands on the curve"** is the 448 px strong start (`D3`–`D5`). Say "on, or within noise of, the curve", and
  mention the one slightly-above point (`D7`) if the λ 0.08 seeds are shown.
- **PQ goes up while coverage goes down** (the hook): start PQ 0.450 → RL λ 0.25 0.486 / 0.487 (`D3`), while coverage
  0.789 → 0.714 / 0.745 (`D9`).

## 8. Credits and licences

**MoNuSeg images and annotations.**
- The data page states "The challenge data is released under the creative commons license (CC BY-NC-SA 4.0)" and
  that the images are H&E tissue images at 40× from the TCGA archive (https://monuseg.grand-challenge.org/Data/, read
  2026-11-28).
- Citations the page asks for:
  - N. Kumar, R. Verma, S. Sharma, S. Bhargava, A. Vahadane and A. Sethi, "A Dataset and a Technique for Generalized
    Nuclear Segmentation for Computational Pathology," IEEE Transactions on Medical Imaging, vol. 36, no. 7,
    pp. 1550–1560, July 2017.
  - N. Kumar et al., "A Multi-organ Nucleus Segmentation Challenge," IEEE Transactions on Medical Imaging.
- What the licence requires of this video:
  - **attribution** in the end card (both citations, the licence name and link, and "crops of 128 px with outlines
    drawn by us");
  - **non-commercial** use (do not monetise this upload);
  - **share-alike**: the adapted images (crops, outlines, overlays) are shared under CC BY-NC-SA 4.0. Say so in the
    end card and in `assets/README.md`.

**TCGA.** NCI asks for this acknowledgement: "The results shown here are in whole or part based upon data generated by
the TCGA Research Network." (cancer.gov, "Citing TCGA in Publications and Presentations", read 2026-11-28.) Put it in
the end card.

**Models.** Qwen3.5-9B, Qwen3.6-27B, Qwen2.5-VL-7B/32B (Qwen team); SAM 2.1 (Meta). They are named, not redistributed.

## 9. Files in this folder

| File | What it holds |
|---|---|
| `data/vote_curve_9b.json` | `D1`–`D7` and the coverage pairs `D13`–`D17`: the curve rows, every point (with the source line for each), the pools, and the paired coverage gaps |
| `data/lambda_dial.csv` | The 10 Night-1 arms in dial order: λ, seed, steps, PQ, box hits / false alarms, coverage, vote bar, dTP |
| `data/lambda_dial_training.csv` | `D11`: the price response on training crops |
| `data/vote_curve_224.json` | `D19`–`D21` |
| `data/vote_curve_27b_val170_UNCONFIRMED.json` | `D16`: carries the UNCONFIRMED status and caveats inside the file |
| `data/journey.csv` | `C1`–`C12` |
| `data/crops.json` | Crops A, B, C. Each has the true outlines as polygons (crop pixels 0..128) and boxes. A has the 16 answers of the start and of RL λ 0.25 (2 seeds), their single answers, and the start's vote groups. B has the scored single answer and a real "box + point → SAM outline" example from the demo. C has the scored single answer (4 hits, a near-miss, a never-hit nucleus) |
| `data/demo_whole_image.json` | `B1`–`B4` plus the worked PQ |
| `data/provenance.json` | sha256 of every source file read |
| `data/build_facts.py` | The generator (runs only on the laptop that holds the sources) |
| `assets/` | Three 128 px crops (raw, label mask, 512 px with true outlines) and the demo overlay. See `assets/README.md` |

## 10. Verification record

**2026-11-28: independent read-only check, before the push.** A separate agent, which had only this file and the
source folder, checked 83 fact rows against the files they cite. It also checked:
- every row of `data/lambda_dial.csv` and `data/journey.csv`;
- the curve and all 14 points of `data/vote_curve_9b.json`;
- all 36 sha256 values in `data/provenance.json`;
- crops A and B, recomputed from the raw answers and masks.

**Result.** 67 passed, 3 major findings, 12 minor findings and 1 it could not check. All findings were fixed in this
file before the push.
- **Major:**
  - `C7`: the GRPO settings now list their exceptions.
  - `D26`: λ 1.0's loss of exactly 42 is added.
  - `E5`: PQ rises over the start; it is flat only across prices.
- **Minor:**
  - exact citations: `A9`, `A11`, `E3`;
  - sharper wording:
    - `B10`: "one random try";
    - `C4`, and the merge note in `C5` / `D21`;
    - leave-one-out vs within-patient counts: `D4`, `D19`, `D16d`;
    - `D12`: "compressed and asymmetric";
    - the full quote in `D18`;
    - the Night-2 status in §6;
    - the near-miss reference in §1;
  - the mechanism's scope: `C11` / `C12` cover the 27B 3-dataset mix, and the October MoNuSeg-only runs of 9B and
    27B.
- **Could not check:** the MoNuSeg data-page quotes (`A1`, §8), because the site refuses automated fetches (HTTP
  403). The producing session read that page in a real browser on 2026-11-28, and the licence sentence and both
  citations are quoted from it. The agent did confirm the Hugging Face config (`A11`) and the TCGA acknowledgement
  (§8).
