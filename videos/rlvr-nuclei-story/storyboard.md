# Episode storyboard

Spec: `episode.json` (3b1b, 1185 s, 1920×1080@30). Narration and Chinese captions: `script.json` (each line cites SOURCES.md fact IDs). Durations are the engine's frame budgets.

| Scene | Ch | Teaching point | Seconds | Picture (object before → after) | Facts |
|---|---|---|---|---|---|
| s01 | 1 | Higher score, fewer nuclei | 54.2 | Two copies of crop A: before/after RL λ 0.25 s42. Single answer boxes coloured by kind; then the 16-try box clouds and per-nucleus hit badges (10,15,4,1,1 → 16,16,0,4,0); ponder card. | B7, B8, B9, D3 |
| s02 | 2 | What we are looking at | 64.2 | Crop C large; true outlines drawn one by one; H vs E colour swatches; dataset funnel 30 → 23 images → 256 + 64 crops → 384 nuclei, 4 patients. | A1, A2, A3, A4, A5, E4, crops.json C, §8 |
| s03 | 2 | A pointer and a tracer | 64.9 | Pointer (Qwen) writes JSON text; box + point appear on crop B on a 0–1000 grid; SAM traces the real outline from crops.json B pointer_tracer_demo; LoRA adapter lit, SAM padlocked; grid ponder 500→64 px. | A10, A6, A7, A8, A9, crops.json B pointer_tracer_demo |
| s04 | 3 | Everything starts with overlap | 35.4 | Two boxes sliding: intersection and union shading, IoU readout live; threshold 0.5 line; hit / false alarm / miss legend. | §1 |
| s05 | 3 | Hits, false alarms, near-misses | 49.7 | Crop B's real answer: 4 boxes appear, labelled hit 0.69, 0.65, false alarm 0.00, near-miss 0.41; double-penalty ponder; tally TP 2 / FP 2 / FN 1. | B13, B5, B6, §1 |
| s06 | 3 | One number: PQ | 68.2 | PQ = SQ × DQ built as text; demo whole-image overlay with 313 / 359; DQ fraction fills 283 / 336 = 0.842; SQ 0.732; PQ 0.616. | B1, B2, B3, §0, §1 |
| s07 | 3 | Sixteen tries: coverage | 58.9 | Crop A: 16 tries flash one by one, hit counters tick; coverage curve 1→16 tries (0.428 … 0.789) plotted; split card PQ vs coverage. | B10, B11, B7, §0, §1 |
| s08 | 4 | RL from scratch | 48.2 | Timeline Sep 27 → Oct 16; PQ 0.013 → 0.013 flat bar; '≈1 box per patch vs 6 nuclei' picture. | A4, C1, C2, C3 |
| s09 | 4 | SFT, resolution and the ceiling | 71.0 | Timeline continues: SFT bars 0.038→0.375, 0.158→0.429; token grids 7×7 vs 14×14 on the crop; PQ 0.450; ceiling bar 0.773 with gap brace. | A11, C4, C5, C6 |
| s10 | 4 | How GRPO learns | 42.9 | Group of 8 tries for one crop as cards; bars vs group average (illustrative, no numbers); up/down arrows; KL leash; ponder: never-hit nucleus. | C11, C7, §0, §1 |
| s11 | 4 | Fewer false alarms, no more nuclei | 83.0 | Bar pairs RL vs matched SFT (PQ, hits, false alarms); 27B pairs ranges; 19.7% never-tried slice; extra-box split 0.30/0.70. | C10, C11, C12, C8, C9, §7 |
| s12 | 5 | The 16-vote curve | 80.7 | Crop A's pooled 16-answer boxes clustered into vote groups with counts; bar m slider; points m=16…1 plotted to build the D1 curve. | D1, D2, crops.json A vote_clusters_start, §1, §5 |
| s13 | 5 | Where RL lands | 66.6 | Curve with each arm's point (data/vote_curve_9b.json): start, RL arms, extra SFT, the λ 0.08 s43 exception; m_eff 4 → 6 readout. | D3, D4, D5, D6, D7, D8, E5 |
| s14 | 5 | The price of a false box | 79.5 | Price dial λ with coverage and PQ readouts per arm (lambda_dial.csv): coverage seesaw falls, PQ band flat above 0.450; training vs validation boxes. | B13, D10, D11, D12, D14, D3, D8, D9, E5, §1 |
| s15 | 5 | The coverage cost | 56.4 | Coverage gap bars: resample −0.013, RL −0.076 / −0.044, matched SFT +38 / +14 nuclei vs the 16-nucleus bar. | D15, D16a, D17, D18 |
| s16 | 5 | A weak start: real skill | 81.5 | 224 px curve (vote_curve_224.json) with RL points above; PQ vs matched SFT; 27B hint card stamped UNCONFIRMED with its caveat. | D16, D16b, D16c, D19, D20, D20b, D21, D22 |
| s17 | 5 | A claim we took back | 81.5 | 66 hard nuclei as dots; resample loses 28; bar 42 = 1.5 × 28; RL bars 34/33/36 under it, λ 1.0 at 42; 81 never-hit: 24 vs 10–12. | D23, D24, D25, D26, D27 |
| s18 | 6 | What's next | 43.0 | Three question cards (E1–E3) with frozen predictions; a sealed envelope (E4). | E1, E2, E3, E4, §6 |
| s19 | 6 | Recap | 55.3 | Recap of the terms over crop A before/after; end card with MoNuSeg / TCGA credits and CC BY-NC-SA 4.0 (SOURCES §8). | D14, D19, D27, D4, D9, E5, §0, §8 |

Pause-and-ponder cards: s01, s03, s05, s07, s10, s13, s14, s15, s17 (and the s18 open questions). Recap: s19. Captions band (bottom 170 px) stays clear: objects stay above y = −2.55.
