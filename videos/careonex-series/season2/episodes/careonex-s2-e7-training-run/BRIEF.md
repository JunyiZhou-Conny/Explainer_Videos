# Brief · CareOneX S2 E7 — One training run: we paid for 319 seconds of GPU, and the model learned for 44. What did the rest buy?

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E7"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates), `docs/STYLE_GUIDE.md`.
Facts: the season digests `ml-on-aws` (all), `aws-account` §2 rows 13–14 and §4, `monitoring` §4–5, and the CareOneX
repository at **`milestone4` @ `b75a300`** (2026-11-28, "Merge pull request #26"). Every on-screen fact is in
**SOURCES** below with its tag.

**Where the season plan, the digests, the team docs and the code disagree, the code (and a measurement) wins; say the
difference on screen, kindly.** Measurements added for this brief on 2026-11-30 (tag MEASURED), all offline on a
read-only checkout, with no AWS client created: `pytest --collect-only` on `src/reranker` (131 tests); the launcher's
own **dry run** against the test suite's synthetic export (`tests/export_fixture.py`), which printed the complete
`CreateTrainingJob` body, the upload list, the cost line and an `/opt/ml`-shaped staging tree; the launcher refusing a
`ml.p4d.24xlarge` / 14,400 s request; the code tarball's size (**20,542 bytes**, byte-identical across builds); and
the arithmetic below. Scratch files were made outside the checkout and deleted; `git status --ignored` is clean.

| topic | season plan / digests / team docs | what the code or a measurement says (use this) |
| --- | --- | --- |
| The SageMaker cap (season C1) | digest `ml-on-aws` §13, §16: "2 hours … No '4-hour' cap exists at b75a300"; `src/reranker/README.md:217`, `.env.example:83`, `SAGEMAKER_SETUP.md:55-58`: "the AC215 IAM policy caps 7200 s / two types" | **Two fences, and a born-on story.** The applied account policy denies `MaxRuntimeInSeconds` > **14,400** and any type outside **7** (`docs/milestone3/iam/as-built/ac215-permission-set.json:190-228`; `TEAM_SETUP.md:285`, `:702`; `as-built/README.md:82-84` says "four hours"). Our launcher allows **2** types and **7,200 s** (`src/reranker/careonex_reranker/launch.py:59-60`). Why both exist: the team's **proposal** of 11-06 was an *Allow* with exactly 2 types and ≤ 7,200 s (`docs/milestone3/iam/ac215-permission-set-additions.json:4-8`); on 11-11 Nadir applied *Deny* guard rails with wider numbers (`8f742a8`). The launcher's comment still cites the proposal file (`launch.py:57-58`). The digest's "no 4-hour cap" is wrong (season C1). MEASURED (grep, and the launcher refusing 14,400 s offline) |
| "A request without a time limit fails the numeric condition" | `SAGEMAKER_SETUP.md:57-58` | True of the **proposal** (an Allow whose `NumericLessThanEquals` key is missing does not match, so no Allow). Under the **applied** Deny (`NumericGreaterThan`), a missing key would not trigger the Deny. INFERRED (IAM condition semantics); moot in practice because `CreateTrainingJob` requires a `StoppingCondition` (INFERRED from the SageMaker API reference; the launcher always sends one, `launch.py:315`). Do not repeat the sentence on screen |
| The bill | `training-run.md:17`: "319 s, about $0.07" | 319 × $0.736 / 3,600 = **$0.0652** (MEASURED arithmetic). Both jobs: 649 s = $0.133 |
| "The model learned for 44 s" | season hook | The **Training** status lasted 00:17:02 → ~00:18:39 ≈ **97 s**; inside it "our script, 86 s in all, of which the 3 epochs took 44 s" (`training-run.md:32`). Starting + Downloading lasted 00:13:19 → 00:17:02 = **223 s** (MEASURED from the TEAM NOTES timestamps). So ≈ 70 % of the bill is boot + a 9.9 GB image pull. That billing runs from Starting to the end of Uploading is INFERRED (00:13:19 → 00:18:39 = 320 s ≈ 319 billed); capture A4 settles it |
| "Pending is free" | season outcome 4 | INFERRED from AWS's billing model and the 319 ≈ 320 match; A4's `BillableTimeInSeconds` vs `SecondaryStatusTransitions` settles it |
| "Rank 1 for only 5 of 30" | season outcome 1 | True (`evaluation/gold/TEST30_BASELINE.md:22`), **but** the curated summary is pinned at rank 1 by design in 26 of 30 (`:25`, `:51`), so rank 1 is mostly not the reranker's to win. The fair headroom number is "**answer first among source passages: 15 of 30**" (`:27`, `:49-50`), which the cross-encoder moved to **18 of 30** (`:70`). Say both, in that order |
| Which model scored the on-screen examples | season ch.11: "`/rerank` toy (−9.19 vs +5.11, 23 ms); 3.90 on the $2,982 passage" | The `/rerank` toy was the **laptop-trained** model `local-marco1-20261111-001921`, served locally (`src/retrieve/API.md:134-146`). The 3.90 `/retrieve` example is "from the deployed service on 2026-11-11" (`API.md:195`), and the service was switched from the laptop model to the SageMaker model only on **2026-11-12, 01:25–01:36 UTC** (`deploy/retrieve/README.md:326-337`), so 3.90 was most likely the laptop model too. INFERRED (date arithmetic). Both models have the same validation scores (`training-run.md:45`: 0.9374 vs 0.9372). On screen: "scored by the laptop-trained twin" |
| "The fourth dial" (season 1 E6) | season plan, "Builds on" | Season 1 E6 S01 drew **three** dials around retrieve, and reranking was the third, "how results are ordered"; the fourth was "how we check answers" (video repo `videos/careonex-e6-measuring-search/script.md:30-32`). What E6 showed under "ordering" was the RRF merge, not a learned model. Call it "the ordering dial", and add E6's own finding: "0 of 788 passages graded" (`script.md` S06): now Marco's labels cover 2,611 training + 371 validation pairs (do not add them up on screen: the sum, 2,982, collides with the season's $2,982 answer) |
| Wiring-check duration | season ch.9: "11.5 min → 2 min 40 s" | 11.5 min is `full-gpu`; `wiring-check` took **14 min** (`docs/milestone3/pipeline.md:259-261`). The cache contrast is `full-gpu` 11.5 min vs `full-gpu-rerun` 2 min 40 s. Correct as planned; just never attach 11.5 to the rejected run |
| SageMaker budget | `SAGEMAKER_SETUP.md:105`: "$20/month (estimate)" | `TEAM_SETUP.md:29`, `:655`: **$40/month**, created 2026-11-04. The setup doc was a plan; TEAM_SETUP records what exists. Use $40 (TEAM NOTES); E5's capture A2 settles |
| "First job waits on IAM, ~14 min" (slide 10) | slides | Stale: the job ran on 11-12 with 319 s billed. "~14 min" is the launcher's own estimate: 600 s setup + 7,833 pair-passes at its "deliberately low" 40 pairs/s (`launch.py:64-67`) ≈ 796 s + scoring. Observed ≈ 178 pairs/s (2,611 × 3 / 44, MEASURED arithmetic): the estimator is ~4× pessimistic. Errata card |
| The first submit | — | Slide 10 (TEAM NOTES, `docs/milestone3/m3-reranker-sagemaker-slides/…pptx`, slide 10): "First submit (Nov 11) was refused at `iam:PassRole` for our training role". The same day Nadir's widening added `PassRole` on `AC215-*` to SageMaker (`ac215-permission-set.json:136-148`; `8f742a8`). A perfect callback to E5's hats |
| Hyperparameter count | `pipeline.md:183`: "18 of the hyperparameters" are equal | The launcher sends **25** (the MEASURED dry run: 15 training keys, 3 `expect-*-sha256`, `eval-run`, `git-commit`, `source-sha256`, 4 `sagemaker_*`). "18" is the number shared with the pipeline's request. Use "about two dozen" in SAY |
| The model's size | 91.6 MB / 88 MB / 83.6 MB in three docs | All consistent: the unpacked folder (9 files, 91.6 MB, `training-run.md:91`), the pushed layer "about 88 MB" (`deploy/retrieve/README.md:323-324`, likely MiB), the compressed approved `model.tar.gz` 83.6 MB (`pipeline.md:288`). One sentence, no errata card |
| Test counts (season C2) | CI: 132 reranker tests | MEASURED today: **131 collected** (`uv run pytest --collect-only -q -p no:cacheprovider` in `src/reranker`). Say both if a count appears |
| `just up` and the reranker (season C5) | `docs/milestone4/design.md:398`: "The real app (`just up`) … with the reranker on (as in the M3 deployment)" | `just up` runs retrieve with `CAREONEX_RETRIEVE_RERANK` unset = `none` (`src/retrieve/careonex_retrieve/rerank.py:25-29`; no such key in `docker-compose.yml`); `design.md:388-389` itself says so three paragraphs earlier. The reranker ran only in the M3 deployment and under `just serve-cross-encoder` (`justfile:52-54`). Errata card |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply (season 1 E2 and E6; AC215 L5): she knows retrieve asks Bedrock for candidates and hands the voice model
  the top 5. She knows embeddings and cosine. This episode adds the **second reader** that re-orders the shortlist.
- She produced the AC215 lecture videos: she has *seen* a managed tuning job (L8), a W&B run, a rented training
  machine, a code tarball and a key passed in a command line (L13), and SageMaker, ECR and a pipeline drawn by
  references on AWS (L15). What she lacks is the map from those words to **our one run**.
- From S2 E5 she knows the badge, the hats, `PassRole`, and "a Deny beats every Allow". From S2 E6 she knows images,
  layers and Dockerfiles.

What she finds murky: what actually *happens* between `--confirm` and a model in S3; what SageMaker is beyond a
console page; why the bill is so small and what "serverless training" means; what the pipeline adds over a script;
and how a file in S3 ends up answering a phone call.

**The belief to break, gently:** "training on AWS means a big GPU running for hours, and the model is then served by
SageMaker". Our training was **one JSON request** that rented one small GPU for five minutes, spent most of them
unpacking, learned for 44 seconds and gave the machine back. SageMaker **never served** the model: it was copied into
retrieve's Docker image and runs on CPU inside every lookup, with a one-second deadline and a safety net.

**The second belief to break:** "the pipeline-approved model is the one that went live". It is not. The live service
ran the **launcher job's** model; the pipeline proved the same quality and stored an approved copy that nobody
deployed.

**Framing for authorship ("you shipped this"):** M3 objective 1 (training) is recorded under Conny's name
(`docs/milestone3/team-tasks/README.md:19`; `docs/milestone3/training-run.md:3`). The trainer and launcher commits
(`c132bdf`, `8f2e1df`, 11-06; `aa55e98`, 11-11) are authored "Claude", INFERRED to be her agent sessions (settle:
`git log --format='%h %an %s' -1 c132bdf` and the PR author with `gh api`). Two commits are hers by name on 11-11:
the **converter** from Marco's dataset to the trainer's rows (`4235052`) and the **cross-encoder mode inside retrieve**
(`d7ce161`). Marco built the dataset (`e4b7fa1`) and the pipeline (`36b9b0a`, objective 3). Nadir built the guard
rails (`8f742a8`). Say each plainly; never claim she wrote the pipeline or the policy.

**After the video, Conny can:**
1. Say **why we trained anything**: on 30 human-written questions the answer reached the top 5 in 27 but was first
   among the source passages in only 15 ("retrieval mostly finds the answer; ranking is the gap"), and why
   re-scoring with Titan changed nothing (the index already reads that way) while a **cross-encoder** (reads question
   and passage together) moved it to 18.
2. Describe **the data**: Marco's 304 questions; 2,611 training pairs (889 positive), 371 validation pairs from 38
   questions, 2,471 unlabelled test pairs from 232 human questions; the Sussex hard negative; the 12-field row of
   which 3 fields reach the loss; `pos_weight` 1.94; the leakage rules; and why test labels never reach AWS.
3. Read **the one request body** field by field: name, role, AWS's PyTorch image, script mode (our 20,542-byte
   tarball, no Dockerfile of ours), 14 `MetricDefinitions`, about two dozen hyperparameters, an environment with no
   key, three channels, one instance, a 30 GB volume, `MaxRuntimeInSeconds`, four tags.
4. Draw **the `/opt/ml` drawers** and **the billed lifecycle**: Pending (free) → Starting/Downloading → Training →
   Uploading; per-second billing; 319 s × $0.736/h = $0.065; and say what the rest of the 319 seconds bought.
5. Explain **"print a line, the platform makes a graph"**: `METRIC val_ndcg5=0.937200` plus a regex — the twin of
   EMF in E10.
6. Explain **W&B offline-then-sync**, the leak that forced Job 2 (the bucket name in a hyperparameter carries the
   account id; commit `aa55e98`), and why no key ever goes into a job (`DescribeTrainingJob` shows environment and
   hyperparameters in clear text).
7. Explain the guard rails as **two fences**: our launcher (2 types, 7,200 s, dry run unless `--confirm`) inside the
   account policy (7 types, 14,400 s, Deny beats Allow), with the worst case per g4dn job **$1.48 vs $2.97** (the launcher's convention: compute plus the 30 GB volume).
8. Read **the pipeline DAG** (Preprocess → Train → Evaluate → Decide → Approve | Fail): parameters, property
   references, the gate's three rules, the `wiring-check` that the gate rejected (0.8832 < 0.8848), the `full-gpu`
   run it approved (0.9372), the 2 min 40 s rerun that rented no GPU, and "approved is not registered".
9. Follow **the model into a live call**: S3 folder → the top layer of retrieve's image (the Dockerfile walk is E8's)
   → `careonex_reranker.json` → one scoring thread → a 1,000 ms deadline → `rerank_status: used` or `fallback` → the
   voice agent's own ordering (only `used` keeps the model's order; otherwise newest date first; the reviewed summary
   always on top); and know that `just up` does not rerank and that the live model was the launcher's, not the
   pipeline's.
10. Say **what of this is in Milestone 4**: the three design-document rows that cite it, the 131 tests in CI, and how
   to show the reranker to a TF when `just up` keeps it off.

---

## The hook (S01)

A GOLD stopwatch on a black frame reads **319 s**, then a price tag **$0.065**. Below it, the V-N `TrainingTimeline`
draws itself as one horizontal bar in four coloured segments, from the TEAM NOTES timestamps of the graded job
`ac215-rr-marco1-20261112-000941` (`training-run.md:28-33`):

| segment | from (UTC) | length | billed? |
| --- | --- | --- | --- |
| Pending: waiting for a free `ml.g4dn.xlarge` | 00:09:45 | 3 min 34 s | no (GREY, hatched) |
| Starting + Downloading: machine, 9.9 GB image, code, 3 channels | 00:13:19 | 3 min 43 s | yes |
| Training: our script 86 s, of which **3 epochs 44 s** (epoch = one pass over the training data) | 00:17:02 | ≈ 1 min 37 s | yes |
| Uploading → Completed | ≈ 00:18:39 | seconds | yes |

Inside the Training segment, a thin bright sliver lights up: **44 s**. Card: *"We paid for 319 seconds of a GPU. The
model learned for 44 of them. What were we paying for?"* The answer comes in S07 (boot and a 9.9 GB pull), and the
deeper answer in S16: we were paying for a **repeatable, recorded, fenced** run that anyone on the team can redo from
one commit.

---

## Prerequisites and links

| Before E7 | Why |
| --- | --- |
| **S2 E0** (the map) | the milestone ribbon: this episode is M3 objective 1 (Conny) and 3 (Marco), 11-04 → 11-12 |
| **S2 E4** (the tool call and retrieve) | where reranking sits in `/retrieve`: 10 candidates in, 5 out; the curated pin |
| **S2 E5** (one badge) | the hats, `PassRole`, the fence, "Deny beats Allow"; E5 previewed the two SageMaker fences |
| **S2 E6** (one line of code) | images, layers, Dockerfiles, `ENTRYPOINT` vs `CMD`, why one service per container |
| Season 1 **E6** (published) | the ordering dial and "0 of 788 passages graded": the gap Marco's labels close |
| Season 1 **E2** (published) | Titan embeddings and the vector index (bi-encoder search) |

**Course version (GREY tags; generic theory linked, not re-taught):**
- AC215 **L8** `ac215-l08-llm-finetuning`: 01:43 "Three dials: prompt, context, weights" (we turn the weights dial,
  on a 22.7M-parameter model, no LoRA), 13:13 "Hand it to Google: the tuning job".
- AC215 **L13** `ac215-l13-training-workflows`: 02:40 "A tracker made of folders" (W&B), 09:20 "Rent the machine, not
  the server", 16:17 "What goes in the tarball" (↔ our `sourcedir.tar.gz`), 18:41 "One command, and a key inside it"
  (the course passes `--wandb_key` into the job; **we deliberately do not**), 21:05 "Who submits, who runs" (↔ your
  SSO role vs the execution role), 23:37 "What the job prints, what W&B can show", 27:08 "Two GPUs, one model" (why we
  don't).
- AC215 **L15** `ac215-l15-vertex-ml-workflows` (AWS content): 01:10 "Where we are, in AWS words", 10:41 "--deploy:
  model, endpoint configuration, endpoint" (the SageMaker endpoint **we never used**), 24:03 "The workflow container
  and one processing job", 25:45 "A pipeline drawn by references" (↔ our property references).
- AC215 **L2** `ac215-l02-containers-1` 18:47 "The layer cache" (↔ the 88 MB model swap, handed to E8).

**Prepares:** E8 (owns the deploy Dockerfile walk, `HF_HUB_OFFLINE=1`, "why bake instead of download" (q10 moved
there), ECR, ECS, the 2 → 4 vCPU decision; E8 ch.8 also picks up S07's "two meanings of serverless" card), E10 (the twin mechanism:
EMF; the training log group that never expires), E11 (131 reranker tests, the SDK skips).

---

## Length and parts

~32 minutes final. Narration **~4,260 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm) ≈ 24.5 narration minutes;
× 1.3 for terminals, diagrams and ponder timers ≈ 31–32 minutes. Word budgets per scene are targets (±15 %).

- **Part 1 = S01–S08, "The job"** (~2,220 words, ~16.5 min): the hook, why we trained, the second reader, the data
  and the clean exam, the one request, AWS's kitchen and our recipe, the drawers and the meter, a print that becomes a
  graph and a key that never travels.
- **Part 2 = S09–S16, "The gate and the way into a call"** (~2,040 words, ~15 min): the two fences, the pipeline and
  its gate, the rejection, the cached rerun, approval without a registry, the model's way into the image and into one
  lookup and on to the voice model, honest caveats, recap and what M4 shows.

The cut is the episode's own seam: Part 1 ends when **one job** has a model in S3 and a W&B run on the website.
Part 2 asks what keeps that from going wrong or expensive, and how it reaches a caller. Part 1 ends on the S3 drawer
closing with `model.tar.gz` inside and the parked question: *"A model in S3 answers nobody. And who stopped this job
from renting a much bigger machine, for much longer, by mistake?"*

---

## Colours (season table, applied)

| meaning here | colour / shape |
| --- | --- |
| our code: the trainer, launcher, pipeline steps, `retrieve`; the reranker library nested inside `retrieve` | BLUE / lighter BLUE "LIBRARY" box nested in the BLUE `retrieve` CONTAINER |
| AWS managed: SageMaker (training job, processing job, pipeline), S3, CloudWatch, ECR, Bedrock, the DLC image's registry | ORANGE boxes with an "AWS" tag |
| **AWS's PyTorch image** (the rented kitchen) | ORANGE crate on a shelf, tag `pytorch:2.14.0-cu133-amzn2023-sagemaker`, size sticker "9.9 GB" |
| **our code tarball** (the recipe card) | BLUE card, size sticker "20,542 bytes" |
| stored data: the 12-field rows, channels, `model.tar.gz`, `output.tar.gz`, `approval.json`, the model folder | GREEN folded-corner boxes / S3 prefix labels `reranker/data/…`, `reranker/output/…`, `reranker/models/…` |
| the rented machine `ml.g4dn.xlarge` | ORANGE dashed outline (AWS runs it) with a small T4 chip glyph inside |
| labels: positive (1) / negative (0) | WHITE check / RED cross on a row's edge |
| the question (Sussex, MLTSS) and passages | YELLOW query strip; passages as WHITE text cards |
| money: the stopwatch meter, price tags, worst-case tags | GOLD (V-J `CostMeters` stopwatch) |
| request arrows, S3 URIs, property references (DAG edges) | PINK |
| identity: your SSO badge (`AC215`), the hat `AC215-SageMakerExecutionRole`, the W&B key | WHITE badge / hat / padlock |
| the account policy fence (outer ring) / our launcher's fence (inner ring) | ORANGE dashed ring / BLUE solid ring |
| W&B (a separate company's website) | WHITE outline cloud with a "not AWS" tag |
| the gate: approved / rejected | WHITE ✓ / RED ✗ |
| cached step | the step box greyed with a WHITE "cached · 1 s" badge |
| stale docs, the leak, refusals | RED |
| INFERRED | PURPLE filled tag |
| people | WHITE glyphs; on the calendar ribbon only: Junyi `#9FB4FF`, Marco TEAL, Nadir GOLD, Caroline PINK, "Claude" WHITE dashed |

Never TEAL for anything but Marco's lane. GOLD and PINK as person colours appear only on the ribbon. JSON panels use
the kit's `code_panel()`: keys WHITE, string values GREEN, numbers YELLOW, the field being explained boxed PINK.

---

## Running example

- **The run**: the graded job **`ac215-rr-marco1-20261112-000941`** (eval run `marco1`), created 2026-11-12 00:09:45
  UTC (19:09 Boston on 11-11), from commit `aa55e98`, on one `ml.g4dn.xlarge`. Its twin Job 1
  (`ac215-rr-marco1-20261111-233230`) appears only in S08. The laptop run `local-marco1-20261111-001921` appears in
  S15 (the `/rerank` toy) and S16 (TEST30).
- **One training question**: "What is the phone number for Sussex County Division of Social Services?" — its ten
  candidates, the wrong-office hard negative at #1 (label 0, with Nova Pro's reason), the source at #2 (label 1)
  (slide 5; `evaluation/reranker_dataset_runtime.py:93`).
- **The season's question** at the end: "What is the income limit for MLTSS in New Jersey?" → the passage "$2,982 per
  month in 2026", `rerank_score` 3.90 (YELLOW token; `src/retrieve/API.md:223-230`).
- **The pipeline's three executions** of 2026-11-11: `wiring-check` (rejected), `full-gpu` (approved), `full-gpu-rerun`
  (all cached) (`pipeline.md:257-261`).
- **The offline dry run** (MEASURED) uses the test suite's toy export, run name `toy`. On screen it is tagged
  `extra · built offline, not sent`; its request is shown side by side with the graded job's documented fields.
- **Placeholders**: bucket `ac215-program-kb-<TEAM_ACCOUNT_ID>`; role
  `arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-SageMakerExecutionRole`; image registry `<AWS_DLC_ACCOUNT>.dkr.ecr.us-east-1.amazonaws.com`
  (AWS's own public registry account, still a 12-digit number, so masked); the W&B project `careonex-reranker` with
  the entity `<WANDB_ENTITY>`; `<KB_ID>`; `<SERVICE_URL>`. Hashes are shown truncated and never read aloud.

---

## Visual set pieces (the 3Blue1Brown part)

Class names for `scenes/common.py` (shared ones go to `careonex_kit.py` in the season toolkit PR).

- **V-N · `TrainingTimeline` (S01; reprised S07, S12, S16).** A horizontal time axis from 00:09:45 to 00:18:45 UTC,
  9 minutes wide. Four segments draw left to right at 20× speed: Pending (GREY hatched, "free", with a small PURPLE "INFERRED · A4" tag), Starting +
  Downloading (ORANGE, with two sub-labels: "boot", "pull 9.9 GB"), Training (BLUE, with a nested bright sliver
  "3 epochs · 44 s" and a tiny caption under it "epoch = one pass over the data", and a dimmer remainder "baselines, test scoring, saving · 42 s"), Uploading (GREEN, thin). Above
  the bar a GOLD stopwatch (V-J) starts only when Pending ends, ticking 0 → 319 s; beside it a price counter
  $0.000 → $0.065 (`319 × 0.736 / 3600`). Mechanism beats: (S07) a pie inset splits the 319 s into ≈ 223 boot+pull /
  ≈ 97 training / upload, with a PURPLE "INFERRED: billing window" tag until capture A4; (S12) a second, much shorter
  bar for the cached rerun with *no* Train segment at all ("no GPU rented"); (S16) the bar compared with a second bar
  for the laptop CPU, where the 3 epochs alone take 1,102 s ("25× longer").
- **`TwoReaders` (S03).** Left panel, "the index (bi-encoder)": the question and a passage each walk into a separate
  ORANGE "Titan v2" box and come out as arrows (vectors) in a small 2-D plane; a protractor measures the angle
  (cosine). Right panel, "the reranker (cross-encoder)": the question and the passage are glued into one strip
  `[CLS] question [SEP] passage [SEP]`, which passes through 6 stacked BLUE transformer layers drawn as horizontal
  slabs; thin lines cross between question words and passage words inside every slab ("reads them together"); a
  single number pops out at the top (a logit). Mechanism beat for P1: a third panel, "Titan again", re-scores the 10
  candidates with Titan and the ranking bars do not move at all; a stamp "same reader, same order · +2.2 s".
- **`TenRows` (S04).** One YELLOW question at top: the Sussex question. Ten WHITE candidate cards drop below it in
  Bedrock's order. #1 "Sussex County Division of **Senior** Services … Phone …" gets a RED ✗ and a speech bubble with
  Nova Pro's reason ("… Division of Senior Services, not Division of Social Services"); #2 "Sussex County Division of
  **Social** Services … 973-383-3600" gets a WHITE ✓ "source, verified"; #3–#10 RED ✗. The cards then flatten into
  ten rows `(question, passage, 0|1)`. Close-up: one row expands into the 12-field JSON (`RowCard`), and 9 of the 12
  keys fade to GREY while `query`, `passage`, `label` stay lit: "only these three reach the loss".
- **`SplitWall` (S04).** Three bins `train · val · test`. Marco's 339 source chunks are split **first** (270 / 39 / 30)
  by a wall that drops *before* any question appears; then questions grow out of each chunk inside its bin. A
  pair-counter under each bin: 2,611 (889 ✓) · 371 (from 38 questions) · test. The test bin then swaps: Marco's test
  bin greys ("not collected yet"), and a separate GREEN box slides in, "232 human-written exam questions · 2,471
  pairs", whose label column is **cut off by scissors** before an arrow carries it to "AWS". A padlock stays on the
  laptop: "labels never leave".
- **`RequestBody` (S05–S06).** A tall `code_panel()` of the dry-run JSON, scrolled section by section with a PINK box;
  on the right a schematic "kitchen" builds as each field is read: `TrainingJobName` = the order slip; `RoleArn` = a
  WHITE hat handed over the counter (S06's PassRole beat); `TrainingImage` = the ORANGE 9.9 GB crate wheeled in;
  `MetricDefinitions` = 14 small funnels on the kitchen wall; `HyperParameters` = the recipe card's margin notes;
  `Environment` = a sticky-note board with a RED ✗ where a key would go; `InputDataConfig` = three GREEN grocery
  crates `train`, `val`, `test`; `OutputDataConfig` = the S3 shelf where the cake goes; `ResourceConfig` = the
  oven (one T4) and a 30 GB counter; `StoppingCondition` = a kitchen timer at 2:00:00; `Tags` = four labels on the
  door. The 20,542-byte BLUE recipe card is held next to the 9.9 GB crate at the same scale factor: the card is a
  speck (a log-scale ruler appears: 20 KB → 9.9 GB, "≈ 480,000×").
- **`OptMlDrawers` (S07).** A hotel-room cabinet labelled `/opt/ml`, drawers opening in the order SageMaker uses them:
  `input/data/train|val|test` (filled by a PINK arrow from S3 *before* the guest arrives), `code/` (the recipe card
  unpacks: `sagemaker_entry.py`, `requirements.txt`, `careonex_reranker/…`), then the guest (our script, BLUE)
  works; writes into `model/` (9 files, `careonex_reranker.json` on top) and `output/data/` (`metrics.json`,
  `scores.test.jsonl`, `wandb/offline-run-…`); a small slot `output/failure` (RED, "first 1,024 characters →
  FailureReason"). At checkout, housekeeping (ORANGE) zips `model/` → `model.tar.gz` and `output/data/` →
  `output.tar.gz` and carries them to S3; the room is wiped. Each drawer carries its `SM_*` environment variable on a
  small brass plate (`SM_CHANNEL_TRAIN`, `SM_MODEL_DIR`, `SM_OUTPUT_DATA_DIR`, `SM_OUTPUT_DIR`).
- **`PrintToGraph` (S08, twin of E10's V-K).** A scrolling GREY log column; one line `METRIC val_ndcg5=0.937200` slides
  past a funnel labelled with the regex `METRIC val_ndcg5=([-+0-9.eE]+)`; the capture group `0.937200` drops out the
  funnel's bottom onto a small ORANGE CloudWatch chart as a point; three epochs draw a line 0.923 → 0.935 → 0.937.
  Other log lines (`versions …`, `truncation …`) pass the funnel and fall away. A side caption: "in E10, retrieve
  prints JSON and CloudWatch does the same trick (EMF)".
- **`WandbDetour` (S08).** Left: the job (ORANGE dashed machine). A WHITE padlock "W&B key" tries to go *into* the
  job through the `Environment` sticky board: RED ✗, caption "DescribeTrainingJob prints this board". Instead: the
  job writes a GREY notebook `wandb/offline-run-…` into `output/data/` → `output.tar.gz` → S3 → the GREY laptop
  (`fetch`) → `wandb login` (the padlock lives only here) → `wandb sync` → the WHITE W&B cloud. A dotted PURPLE side
  path: "option B: Secrets Manager, read at runtime (not used for the graded run, INFERRED)". Then the leak beat:
  Job 1's notebook opens and one config line glows RED: `sagemaker_submit_directory: s3://ac215-program-kb-<TEAM_ACCOUNT_ID>/…`;
  the bucket name's tail flashes "account id". The notebook is stamped "never uploaded"; Job 2's notebook comes out
  clean.
- **`TwoFences` (S09).** Concentric rings around a GOLD "rent a machine" button. Outer ring ORANGE dashed, "the
  account policy (Nadir, 11-11): 7 instance types · ≤ 14,400 s · names `ac215-*` · Deny beats Allow"; inner ring BLUE,
  "our launcher (11-06): 2 types · ≤ 7,200 s · dry run unless `--confirm`".
  Two request tokens fly in: `ml.g4dn.xlarge`, 7,200 s → passes both rings ✓; `ml.p4d.24xlarge`, 14,400 s → stopped
  at both, the inner ring with the launcher's message, the outer ring flashing `explicitDeny`. (The edge case "g5 at
  14,400 s with `--outside-policy` passes both, since 14,400 is not *above* 14,400" lives in exercise 2's note, not on
  screen.) Two GOLD worst-case tags float at each ring's edge: "$1.48" (inner),
  "$2.97" (outer, same g4dn; both compute + volume, as the launcher prints them). A small ghost of the 11-06 proposal (an Allow with "2 types, ≤ 7,200") fades in behind
  the inner ring and fades out: "the launcher still remembers the proposal". Last, a thin GOLD third ring draws
  **outside** both fences: "the budget alarm `AC215-SageMaker-Monthly`: $40/month · e-mails the owner at 50/80/100 % ·
  stops nothing" (TEAM NOTES; E10 owns the details) — the only thing that would notice many small jobs adding up.
- **`PipelineDAG` (S10–S13).** Five BLUE boxes left to right: Preprocess → Train → Evaluate → ◇ Decide → (Approve |
  Fail). Each box shows its SageMaker type in small ORANGE text (`ProcessingStep`, `TrainingStep`, `ProcessingStep +
  PropertyFile`, `ConditionStep`, `ProcessingStep` / `FailStep`) and its machine (`ml.t3.medium`, "`TrainInstanceType`: `ml.m5.xlarge`
  default | `ml.g4dn.xlarge`", `ml.t3.medium`, none, `ml.t3.medium` / none). Per execution the Train label resolves:
  `wiring-check` → m5 (CPU), `full-gpu` and its rerun → g4dn (`pipeline.py:60`, `:215-216`; `pipeline.md:259`, `:282`). The edges are PINK **strings**, not plain arrows: the first edge is
  literally `Steps.Preprocess.ProcessingOutputConfig.Outputs['train'].S3Output.S3Uri`, which slides along the arrow
  like a cable; Evaluate → Decide is `JsonGet(Evaluation, "best_val_ndcg5")`. A parameter panel on the left (10 GREY
  knobs: `DatasetS3Uri`, `ExamS3Uri`, `LeakageRule`, `InputVersion`, `ProcessingInstanceType`, `TrainInstanceType`,
  `TrainImage`, `Epochs`, `MaxLength`, `LimitTrain`) with wires to the boxes that read them. Cache beat (S12): three
  boxes grey out one by one with "cached · 1 s" badges and a PINK "cache key = arguments" lens hovering over each
  box's inputs; the GPU chip in Train goes dark ("no GPU rented").
- **`GateScoreboard` (S11).** A scoreboard with two rows (executions) and three bars each (fine-tuned BLUE, Bedrock's
  order ORANGE, untrained MiniLM GREY) on an NDCG@5 axis from 0.85 to 0.95, plus a small Hit@1 column. Row
  `wiring-check`: 0.8832 / 0.8601 / 0.8848 — the BLUE bar stops just short of the GREY one; zoom ×40 on the 0.0016 gap;
  the three rules light ✓ ✗ ✓; the gate drops RED; the FailStep's message prints. Row `full-gpu`: 0.9372 / 0.8601 /
  0.9062, Hit@1 1.0000 / 0.8947; all three ✓; the gate opens WHITE; an `approval.json` card slides into
  `reranker/models/approved/goepo9l2z0d6/`.
- **`ModelConveyor` (S14–S15; hands off to E8's V-H `ImageConveyor`).** A conveyor belt from right to left, with a GREY
  laptop sitting **in the middle** of it: the GREEN S3 object `reranker/output/marco1/<job>/output/model.tar.gz` →
  the GREY laptop (`fetch --with-model`: download, unpack) → a PINK arrow back up to S3, labelled "publish for
  serving", landing in `reranker/models/ac215-rr-marco1-20261112-000941/model/` (9 files; published 2026-11-12) → a GREY
  deployer's laptop syncs that folder down and runs `docker build` with it as the build context → a stack of image
  layers rising (V-G `LayerStack` from E6): `python:3.12-slim` → `uv` → **one** slab "deps (+ the cross-encoder extra:
  CPU torch, sentence-transformers)" → our code → **the model folder** (the top slab, GREEN) → a tag sticker
  `ac215-rr-marco1-20261112-000941-<commit>` ("one tag pins code and model") → the belt runs off-screen left toward a
  dashed "ECR → ECS (E8)" door. A caption runs along the whole belt: "every hop here is a person running a command: no
  CD (E11)". (The Dockerfile itself and the `HF_HUB_OFFLINE=1` plug are E8 ch.2's; here only a chip "how: E8".)
  Second beat (S15): inside the BLUE `retrieve` container, a LIBRARY box "cross-encoder" with **one** worker desk (a
  single thread); a lookup's 10 candidates queue at the desk; a GOLD-free WHITE **1,000 ms** clock above the desk; if
  the clock runs out, the passages slide past the desk in Bedrock's order and a RED badge `rerank_status: fallback` is
  stamped; otherwise they come out reordered with `rerank_score`s and a WHITE `used` badge. Third beat (S15, the last
  hop): the passages leave retrieve as JSON and reach the BLUE voice agent, which re-sorts them once more before Nova
  hears them (see S15's 3-row table).

## Journey tracker (top strip)

Eight hops; the current one lit: **labelled pairs → one request → rented GPU → `/opt/ml` drawers → model in S3 → the
gate → a Docker layer → a live lookup, all the way to Nova** (hop 8 is lit in
S15 only after the voice-side beat, which delivers the season's promise "how a file in S3 ends up answering a phone
call"). Part 1 lights hops 1–5; Part 2 re-lights hop 5 and walks 6–8. The calendar
ribbon under the title card runs 11-04 (first SageMaker smoke job) → 11-06 (trainer) → 11-11 (dataset, pipeline,
guard rails, Job 1) → 11-12 (Job 2, model live) with a cursor.

---

## Scene plan

Each scene: **SHOW** (what is on screen, precise enough for a Manim author), **SAY (intent)** (the narration's plain
meaning; the script writes the words), **TOY** (the real code / config / JSON / command, quoted, `path:line` at
`b75a300`), **TAG**, and approximate seconds (words ÷ 174 × 60, plus animation). Born-on beats and milestone stamps
are part of SHOW.

### Part 1 · The job

**S01 · 319 seconds, 44 of them learning (~170 words, ≈ 70 s) — `s01_hook.py` · `TrainingTimelineHook`.**
- SHOW: The hook as written above: GOLD stopwatch 319 s, price $0.065, V-N bar building, the 44 s sliver, the card.
  Calendar ribbon cursor on 11-12, milestone stamp **M3 · objective 1**. A small GREY line under the bar: "one
  `ml.g4dn.xlarge` · 1 NVIDIA T4 · 4 vCPU · 16 GiB · $0.736/h".
- SAY (intent): set the puzzle, saying "three passes over the data" (never the bare word "epochs" before S07). Then
  the promise: "In this episode we follow one training run from a spreadsheet of
  labelled pairs to a single request, a rented GPU, a folder of drawers, a model in S3, a pipeline whose gate once
  said no, and finally into a Docker layer that answers a live lookup within one second, on its way to the voice model."
- TOY: `docs/milestone3/training-run.md:13-17` (job, instance, price, billable time), `:28-33` (the four stages).
- TAG: TEAM NOTES (timestamps, 319 s); MEASURED ($0.0652 arithmetic); the billing window INFERRED (A4).

**S02 · Why train anything? Ranking is the gap (~190 words, ≈ 80 s) — `s02_gap.py` · `RankingGap`.**
- SHOW: E4's `/retrieve` funnel in miniature (callback chip "see E4"): Bedrock returns **10** candidates, filters,
  the curated pin, **5** to Nova. A scoreboard from TEST30 builds: 30 human-written questions; "answer in the 5 Nova
  receives: 27/30" (GREEN); "answer at rank 1: 5/30" — then a WHITE note slides over rank 1: "the curated summary holds
  rank 1 in 26/30, by design"; the camera moves to the fairer row "answer first among source passages: **15/30**".
  Caption: *"Retrieval mostly finds the answer; ranking is the gap."* Second panel, small: slide 2's figure on Marco's
  304 LLM-written questions, showing only "**26 at #2–#5**: the ones a reranker can fix", with the one-line reason why
  his set looks easier than TEST30: "questions written from the passage are easy to find; real callers are not" (the
  267-at-#1 figure is not shown, so the two statistics never seem to contradict). Then two one-line captions, no
  panels: "season 1 E6's ordering dial: 0 of 788 passages graded → now thousands of labelled pairs" and "options:
  Cohere Rerank on Bedrock, an LLM as reranker, **a small cross-encoder we fine-tune ✓**".
- SAY (intent): search is good at *finding* and weaker at *ordering*. The voice model reads the first passage first,
  so order matters, and (S15 will show) only a reranker's order survives the voice side's own date sort. A reranker re-reads Bedrock's ten candidates and re-orders them. We chose the small model we
  could train on our own labels and run inside our own service. And it was also the course's ask for M3: one
  serverless training run, tracked and reproducible ("serverless" gets its meaning in S07).
- TOY: `evaluation/gold/TEST30_BASELINE.md:21-27`, `:49-51`; slides 2 and 3 (`docs/milestone3/m3-reranker-sagemaker-slides/CareOneX-M3-reranker-on-SageMaker.pptx`);
  `src/retrieve/careonex_retrieve/retriever.py:316-317`, `:433` (`max(top_k*2, 10)`); `docs/milestone3/team-tasks/README.md:19`, `:21`.
- TAG: TEAM NOTES (TEST30, slides, objectives); READ IN CODE (the pool size).
- Quick check q1 (3 s): *"Can a reranker rescue an answer Bedrock never returned?"* — "No. It only re-orders the ten
  candidates. TEST30's two true misses stay misses" (`TEST30_BASELINE.md:91`).

**S03 · A second reader (~250 words, ≈ 100 s + 8 s ponder) — `s03_readers.py` · `TwoReaders`.**
- SHOW: `TwoReaders`, left then right. Left: the bi-encoder (what the KB does). Right: the cross-encoder: the glued
  strip, 6 slabs, cross-lines, one logit. A WHITE card: `cross-encoder/ms-marco-MiniLM-L6-v2` · revision `233902d2…`
  · 22,714,113 parameters · Apache-2.0 · pre-trained on MS MARCO (Bing questions). A cost note: "one forward pass per
  pair → only for a short list (10)". **Ponder P1** timer over the third panel. Answer: the "Titan again" panel; TEST30
  row "titan: 27/30 in the top 5, 5/30 at rank 1 — identical to no reranker, +2.2 s".
- SAY (intent): the index compares two fingerprints made separately; the reranker interviews both together, word
  against word. That is slower, so it only reads the shortlist. We start from a model someone else already trained
  on a million Bing questions, and teach it our documents. The ponder's punchline: "a reranker must read differently
  from the index, or it just agrees with it."
- TOY: `src/reranker/careonex_reranker/train.py:34-36` (model, revision, parameter count);
  `src/retrieve/careonex_retrieve/cross_encoder_reranker.py:150-155` (scores `(query, text)` pairs);
  `evaluation/gold/TEST30_BASELINE.md:69`, `:84-86` (Titan: no change, +2.2 s).
- TAG: READ IN CODE; TEAM NOTES (TEST30). Course version: AC215 L8, 01:43 ("the weights dial").

**S04 · The data, and keeping the exam clean (~380 words, ≈ 155 s) — `s04_data.py` · `TenRows` + `SplitWall`.**
- SHOW: `TenRows` on the Sussex question (born-on chip: "Marco · dataset builder · `e4b7fa1` · 11-11"; generator and
  judge `amazon.nova-pro-v1:0`; a RED small print "same model writes and judges — open item"). Then the 12-field
  `RowCard` with 3 keys lit. Then the counts board: **304 questions · 2,611 training pairs (889 ✓ / 1,722 ✗) · 371
  validation pairs from 38 questions · 2,471 unlabelled test pairs from 232 questions**. A small balance scale: 1,722
  vs 889 → `pos_weight = 1,722 / 889 = 1.94` ("each right example counts about twice"). Then `SplitWall`: the wall
  drops before any question exists; the scissors cut the test labels; the padlock on the laptop. Each question set
  keeps **one fixed name and colour** for the whole episode (no sticker here): "the exam" (232 questions, labels kept
  on the laptop), "TEST30" (Caroline's 30 caller questions, from S02), "Marco's test split" (empty, GREY); S16 shows
  the one-line legend. Born-on chip for the converter: "Conny · `4235052` · 11-11 ·
  Marco's rows → the trainer's 12 fields". **Last beat, before any score appears in the episode: how a score is
  made.** The Sussex question's ten rows again, as a ranking: the source at #2 → "NDCG@5 = 1 / log2(3) ≈ **0.63**";
  slide it to #1 → "**1.0**"; a WHITE tick on the top card: "Hit@1 = was the first passage useful? (yes = 1)".
  Caption: "the scores you will see are these, averaged over the 38 validation questions".
- SAY (intent): what a label is (this passage answers this question: yes or no), why the near-miss is the most
  valuable row, why only three fields feed the loss and the rest are for checks and tracing. Then leakage, as
  "seeing the exam before the exam": chunks split first, no question in two splits, no fact group in both train and
  validation; and the test folder we send to AWS goes **without** labels, so nothing inside the job can peek. Test
  scores are computed on the laptop. (The word "channel" waits for S05.) Then the scoring toy, in about fifty words:
  NDCG@5 rewards putting the useful passage high, and loses a third of its value for one step down; Hit@1 only asks
  whether the first one was useful.
- TOY: slide 5 (the ten rows, the judge's reason); `evaluation/reranker_dataset_runtime.py:92-94` (the Sussex rule in
  the judge's prompt); slide 7 (the 12-field row: `"qid": "train-40dddef6b305349c-001"`, `"pool_rank": 2`,
  `"label_source": "marco:source_verified"`); `training-run.md:21` (the counts); `evaluation/RERANKER_DATASET.md`
  (339 chunks, 270/39/30, seed 215; 304 of 309 questions; 2,238 `llm_judged`, 266 `source_verified`, 107
  `assumed_negative`); `train.py:552-556` (`pos_weight` = negatives/positives); `src/reranker/careonex_reranker/data.py:25`
  (`TEST_FIELDS = ("qid", "chunk_id", "query", "passage")`), `:203` (`strip_labels`), `:217` (`check_leakage`);
  `launch.py:158-162` (`build_test_channel`); `evaluation/marco_reranker_dataset_to_pairs.py:16-23` (test copied byte
  for byte; "this model's exam scores are optimistic"); `src/reranker/careonex_reranker/metrics.py:30-41` (NDCG: gain
  2^g − 1, discount log2(i + 1); with a single useful passage the gain cancels, so #2 gives 1/log2(3)), `:21-23` (`hit_at_k`).
- TAG: TEAM NOTES (counts, dataset); READ IN CODE (fields, leakage, stripping, the NDCG formula); MEASURED (1.937; the
  0.63 arithmetic).
- Quick check q2 (3 s): *"Why split the 339 chunks before writing any question?"* — "So no question about a training
  passage can end up in validation: otherwise the model is graded on what it has already seen (leakage)."

**S05 · One request rents a kitchen (~340 words, ≈ 140 s) — `s05_request.py` · `RequestBody`.**
- SHOW: first, a three-column **"who runs where"** card (BLUE boxes, ~40 words of SAY), the map of
  `src/reranker/careonex_reranker/` for the rest of the episode: **on your laptop**: `launch.py` (builds and sends the
  request), `jobs.py` (status, logs, fetch, `wandb sync`), `pipeline.py` (defines and starts the pipeline, S10);
  **inside the rented GPU**: exactly the 7 files of the code tarball (`sagemaker_entry.py` → `train.py`, `data.py`,
  `metrics.py`, `wandb_setup.py`, plus `__init__.py` and `requirements.txt`; S06); **inside retrieve**:
  `src/retrieve/careonex_retrieve/cross_encoder_reranker.py` (S15). The card shrinks to a corner chip and is reprised
  in S10 and S14. Then a GREY terminal: `just rerank launch --eval-run marco1 --instance-type ml.g4dn.xlarge` — then the dry run's
  output (the MEASURED toy run, tagged `extra · built offline, not sent`; the job name re-labelled to the graded one
  with a dashed underline "as in the graded job"). `RequestBody` walks the JSON field by field while the kitchen
  builds. Field list on screen (abridged, real keys and values):
  ```json
  { "TrainingJobName": "ac215-rr-marco1-20261112-000941",
    "RoleArn": "arn:aws:iam::<TEAM_ACCOUNT_ID>:role/AC215-SageMakerExecutionRole",
    "AlgorithmSpecification": {
      "TrainingImage": "<AWS_DLC_ACCOUNT>.dkr.ecr.us-east-1.amazonaws.com/pytorch:2.14.0-cu133-amzn2023-sagemaker",
      "TrainingInputMode": "File",
      "MetricDefinitions": [ {"Name": "train_loss", "Regex": "METRIC train_loss=([-+0-9.eE]+)"}, "… 13 more" ],
      "EnableSageMakerMetricsTimeSeries": true },
    "HyperParameters": { "epochs": "3", "lr": "2e-05", "batch-size": "16", "max-length": "512",
      "expect-train-sha256": "\"…\"", "git-commit": "\"…\"",
      "sagemaker_program": "\"sagemaker_entry.py\"",
      "sagemaker_submit_directory": "\"s3://ac215-program-kb-<TEAM_ACCOUNT_ID>/reranker/code/marco1/da91e43b0827/sourcedir.tar.gz\"", "…": "25 in all" },
    "Environment": { "WANDB_MODE": "offline", "WANDB_PROJECT": "careonex-reranker", "WANDB_LOG_MODEL": "false", "…": "no key" },
    "InputDataConfig": [ {"ChannelName": "train", "S3Uri": "s3://…/reranker/data/marco1/da91e43b0827/train/"}, "val", "test" ],
    "OutputDataConfig": { "S3OutputPath": "s3://…/reranker/output/marco1/" },
    "ResourceConfig": { "InstanceType": "ml.g4dn.xlarge", "InstanceCount": 1, "VolumeSizeInGB": 30 },
    "StoppingCondition": { "MaxRuntimeInSeconds": 7200 },
    "Tags": [ "project=ac215", "component=reranker", "eval-run=marco1", "git-commit=aa55e98…" ] }
  ```
  Then the bottom of the dry-run output (MEASURED, toy numbers greyed, layout real): `uploads: … sourcedir.tar.gz
  (20,542 bytes) …` · `cost: ml.g4dn.xlarge at $0.736/h on demand; worst case $1.48 if it runs the full 2.0 h
  (MaxRuntimeInSeconds 7200)` · `dry run: nothing uploaded, no job created. Add --confirm to upload and start the job.`
  A side callout on `da91e43b0827`: "a hash of the data and the code: same inputs → same S3 keys".
- SAY (intent): "Training on SageMaker" is not a server we log into. It is **one** API call, `CreateTrainingJob`,
  whose body is a complete order: who the job will be (the hat), which kitchen (AWS's image), which recipe (our
  tarball), which groceries (three S3 folders), which oven and for how long at most, where to put the cake, and how
  to read our progress. The three folders are called **channels**. And every value in it is visible later to anyone
  who can describe the job — which is why the launcher first prints the whole thing and stops, and only `--confirm`
  sends it. (Before that, the card: "the tarball's seven files are exactly the code that runs on the rented machine;
  everything else runs on your laptop or inside retrieve.")
- TOY: `jobs.py:1-2` (docstring: follow a job after `launch --confirm`), `pipeline_steps.py:1-4` ("the work done
  inside the processing jobs"), `launch.py:165-187` (tarball members); `launch.py:301-323` (`build_request`), `:225-230` (job name rule), `:248-254` (`sagemaker_*` keys),
  `:286-293` (environment, "never a key"), `:91-92` (30 GB, 7,200 s defaults), `:190-202` (content hash, S3 layout),
  `:489-492`, `:570-572` (dry run creates no client); `src/reranker/careonex_reranker/metrics.py:103-118` (14 names,
  regex); `training-run.md:89` (the graded job's input prefix).
- TAG: READ IN CODE; MEASURED (the dry run, 25 hyperparameters, 20,542 bytes). Course version: AC215 L13, 09:20
  ("Rent the machine, not the server"); L15, 01:10.
- Quick check q3 (3 s): *"Why does the launcher print the whole request and then stop?"* — "So a typo fails on your
  laptop, before anything is uploaded or billed. `--confirm` is a deliberate second step."

**S06 · AWS's kitchen, our recipe (~220 words, ≈ 95 s) — `s06_kitchen.py` · `RequestBody` (cont.).**
- SHOW: the 9.9 GB crate vs the 20,542-byte card on the log ruler. The card unfolds into its 7 members (MEASURED):
  `sagemaker_entry.py`, `requirements.txt`, `careonex_reranker/{__init__,data,metrics,train,wandb_setup}.py`; a stamp
  "sorted members · mtime 0 · byte-identical". Inside the crate, the toolkit's two moves: `pip install -r
  requirements.txt` (18 pinned packages) and `python sagemaker_entry.py --batch-size 16 --epochs 3 …` (the staged
  `argv.json`, MEASURED). A GREY flashback panel, 11-04: the smoke test pushed its **own** tiny image
  `ac215-train-smoke` to ECR and learned "SageMaker starts the container as `<image> train`: ENTRYPOINT, not CMD"
  (callback to E6). Then the hat beat (V-E reprise): your WHITE `AC215` badge hands the hat
  `AC215-SageMakerExecutionRole` to an ORANGE SageMaker robot; a RED flash dated **11-11**: "first submit refused at
  `iam:PassRole`" (slide 10); the same evening Nadir's widening adds the `PassRole` statement and the hat passes.
- SAY (intent): we never wrote a Dockerfile for training. AWS's Deep Learning Container is a fully equipped kitchen
  with CUDA and PyTorch; "script mode" means we bring only the recipe card. That is why the job's image is 9.9 GB and
  our part is twenty kilobytes. The hat: you *ask* for the job, the execution role *does* the work — reads S3, pulls
  the image, writes logs — and you need permission to hand that hat over.
- TOY: `launch.py:39-44` (DLC images, CPU and GPU; "pin a dated tag" for a byte-identical rerun), `:165-187`
  (`source_members`, `build_source_tarball`); `sagemaker_entry.py:1-7`; `requirements-dlc.txt` (24 lines);
  `launch.py:257-272` (`toolkit_argv`); `training-run.md:31` (9.9 GB); `docs/milestone3/sagemaker-smoke-2026-11-04.md`
  (own image, ENTRYPOINT); `docs/milestone3/iam/as-built/ac215-permission-set.json:136-148` (PassRole to
  `sagemaker.amazonaws.com`); slide 10.
- TAG: READ IN CODE; TEAM NOTES; MEASURED (tarball size and members, `argv.json`). Course version: AC215 L13, 16:17
  ("What goes in the tarball"), 21:05 ("Who submits, who runs").

**S07 · The drawers and the meter (~340 words, ≈ 140 s) — `s07_drawers.py` · `OptMlDrawers` + V-N.**
- SHOW: `OptMlDrawers` in full, then the V-N timeline again with the pie inset (≈ 223 s boot+pull · ≈ 97 s training ·
  upload) and the answer to the hook: "about 70 % of the bill was unpacking the kitchen". The training slice zooms:
  the job's own log lines in order (abridged, from the trainer's `print` formats): `versions {…} cuda=True gpus=1 …
  instance=ml.g4dn.xlarge` → `training rows 2611 (positives 889, negatives 1722) pos_weight=1.9370 steps/epoch=164
  fp16=True` (a small caption under `fp16`: "half-precision numbers, faster on a T4") → three epochs with `METRIC val_ndcg5=` 0.923, 0.935, 0.937 → "best epoch kept". Comparison bars: GPU 44 s
  vs laptop CPU 1,102 s ("25×"). A RED side panel, the account's **first** reranker job (11-04, a BGE model, an
  earlier script): trained fine, then `TypeError: Object of type int64 is not JSON serializable` while writing results
  → `Failed` after **1,335 billed GPU seconds**; status said only "Failed", the log said why. Then our fix as a GREEN
  stamp: "saves the best epoch as it goes" — a job killed at the cap still uploads a model and `metrics.json` with
  `"status": "partial"`. A one-line GOLD caption under the stopwatch: "to see what a job cost: its
  `BillableTimeInSeconds` (exercise 7) × the hourly price". Then, after the meter stops, a **two-panel card**
  "two meanings of *serverless*" (~40 words): left, "**serverless training** = job-shaped: rented for one job, returned
  at the end, the meter stops (this episode)"; right, "**serverless service** = Fargate in E8: no machine of yours to
  manage, but it runs, and bills, until you delete it". Reprised in S16 and handed to E8 ch.8's hook.
- SAY (intent): SageMaker promises a folder layout, like a hotel room with labelled drawers: it fills the input
  drawers before you arrive, you leave your results in two drawers, and housekeeping ships them to S3 when you check
  out — and then the meter stops. As far as we can tell, the meter ran from boot to the end of the upload: 320
  seconds of timestamps against 319 billed; waiting for a free machine looks unbilled (a capture, A4, will settle
  both). With a small model, the fixed costs dominate. Then the two meanings of "serverless", one sentence each.
- TOY: `train.py:6-9` (SM_* variables and what is uploaded), `:206-216` (channels and dirs from SM_* env), `:357-366`
  (`/opt/ml/output/failure`, 1,024 characters), `:415-417` ("stopping instead of training on CPU at the GPU price"),
  `:505-522` (`save_best_so_far`, `"status": "partial"`), `:561-562` (the "training rows" line), `:620-628`
  (`save_pretrained` + `careonex_reranker.json`); `training-run.md:28-35`; `docs/milestone3/monitoring.md:126-139`
  (the BGE failure).
- TAG: READ IN CODE; TEAM NOTES; MEASURED (pie arithmetic, 164 steps, 1.937); billing window and "Pending is free"
  INFERRED (A4), PURPLE tag on screen; Fargate's always-on billing is E8's (TEAM NOTES there). Log lines
  are the code's format strings filled with TEAM NOTES numbers: tag `illustration` until A4/the log capture.
- Quick check q4 (3 s): *"The job finishes. Is the GPU still billing?"* — "We believe not: the meter stops after the
  upload and the model waits in S3 (PURPLE INFERRED tag; A4 will show)."

**S08 · A print becomes a graph; a key that never travels (~330 words, ≈ 135 s + 8 s ponder) — `s08_metrics_wandb.py` · `PrintToGraph` + `WandbDetour`.**
- SHOW: `PrintToGraph` (14 funnels on the kitchen wall, one lit). Caption: "CloudWatch namespace
  `/aws/sagemaker/TrainingJobs`, dimension `TrainingJobName`". Then `WandbDetour`, including the two-job story as a
  short timeline strip: 11-11 23:32 Job 1 starts (commit `ce3189e`) → completed → its offline run holds the account id
  (RED) → **23:47 commit `aa55e98`** "keep the AWS account id out of the W&B run config" → 11-12 00:09 Job 2, same data
  hashes → 11-12 `wandb sync` from the laptop. A code panel with the fix (two lines lit):
  `os.environ["WANDB_SAGEMAKER_DISABLE"] = "true"` and `settings=wandb.Settings(sagemaker_disable=True)`. A badge:
  "W&B run id = job name · group `marco1` · project `careonex-reranker`". The run's URL is **never** shown.
- SAY (intent): the platform turns printed lines into graphs with a pattern match — no SDK call, no permission, just a
  line in the log. W&B is a separate company's website, so it would need a key. **Ponder P2 here** (timed, 8 s):
  *"The job must not hold the W&B key, yet the run appears on W&B. How?"* We never give the job that key,
  because the job's settings are readable by anyone with describe access. Instead the job writes its W&B notebook into
  the output drawer, and a laptop that already holds the key uploads it afterwards. And the twist: even with no key
  inside, a secret still leaked once — W&B helpfully copied every hyperparameter, and one of them was an S3 path whose
  bucket name contains our account number. One commit turned that off, and the graded run is Job 2.
- TOY: `metrics.py:108-118`; `docs/milestone3/SAGEMAKER_SETUP.md:93-94` ("Never put the key in `.env`,
  hyperparameters, environment variables or tags"), `:114`; `launch.py:74-75`, `:349-360` (the launcher refuses
  key-like names); `src/reranker/careonex_reranker/wandb_setup.py:87-104`; `jobs.py:166-183` (`wandb sync`);
  `training-run.md:56-65`, `:96-101`; `git show aa55e98` (message, 2026-11-11 23:47).
- TAG: READ IN CODE; TEAM NOTES. Course version: AC215 L13, 23:37 ("What the job prints, what W&B can show") and,
  as the contrast, 18:41 ("One command, and a key inside it").
- Quick check q5 (3 s): *"Job 1 had no key in it. How did the account id still reach W&B?"* — "Through the bucket
  name inside a hyperparameter, which W&B's SageMaker integration copied."
- **Part 1 ends**: the S3 shelf with `model.tar.gz` and `output.tar.gz`; the W&B cloud with one clean run; the
  parked question card.

### Part 2 · The gate and the way into a call

**S09 · Two fences around a GPU (~320 words, ≈ 135 s + 8 s ponder) — `s09_fences.py` · `TwoFences`.**
- SHOW: `TwoFences`. Code panels side by side. Outer (account policy, JSON):
  ```json
  {"Sid": "SageMakerInstanceGuard", "Effect": "Deny", "Action": ["sagemaker:CreateTrainingJob", "…7 actions"],
   "Condition": {"ForAnyValue:StringNotLike": {"sagemaker:InstanceTypes": ["ml.t3.medium", "ml.m5.large",
     "ml.m5.xlarge", "ml.m5.2xlarge", "ml.c5.xlarge", "ml.g4dn.xlarge", "ml.g5.xlarge"]}}}
  {"Sid": "SageMakerRuntimeGuard", "Effect": "Deny", "Action": ["sagemaker:CreateTrainingJob", "sagemaker:CreateProcessingJob"],
   "Condition": {"NumericGreaterThan": {"sagemaker:MaxRuntimeInSeconds": "14400"}}}
  ```
  In both panels `CreateProcessingJob` (and the other non-training actions) is drawn GREY with a small "see next scene"
  tag: processing jobs are introduced in S10.
  Inner (our launcher, Python): `POLICY_INSTANCE_TYPES = ("ml.m5.xlarge", "ml.g4dn.xlarge")` · `POLICY_MAX_RUNTIME_S =
  7200`. The two tokens fly. The real refusal text (MEASURED, offline):
  `- ml.p4d.24xlarge: the AC215 policy allows only ml.m5.xlarge, ml.g4dn.xlarge (--outside-policy if the owner changed it)` /
  `- MaxRuntimeInSeconds 14400: the AC215 policy caps it at 7200`. (The policy simulation's lines stay in TOY.)
  **Ponder P3** (timed, 8 s), before the board appears: *"A job on a `ml.g4dn.xlarge` at $0.736/h runs until each
  fence's timer stops it. What is the most it can cost inside our fence, and inside the account's?"* Then the GOLD
  arithmetic board (the launcher's `estimate_cost` convention, compute + volume): g4dn 2 h × $0.736 =
  $1.472 compute + $0.012 for the 30 GB volume = **$1.48** (exactly what the S05 dry run printed); 4 h = $2.944 + $0.023
  = **$2.97**; (g5 at 4 h would be $5.66); m5 at 2 h $0.47. A GREY footnote: "some team docs say $1.47: compute only". Born-on strip: 11-06 the proposal (Allow, 2
  types, ≤ 7,200) → 11-11 Nadir applies Deny guard rails (7 types, > 14,400 denied) → the launcher keeps the proposal's
  numbers. Errata card (kind): "`src/reranker/README.md:217`, `SAGEMAKER_SETUP.md:55-58` and `.env.example:83` call
  7,200 s the IAM cap. The IAM cap is 14,400 s; 7,200 s is our own, stricter rule."
- SAY (intent): two fences, owned by two people. The outer one is the account's: no matter what our code does, AWS
  itself refuses a machine outside seven small types or a timer above four hours — and a Deny beats every Allow
  (callback to E5). The inner one is ours: the launcher refuses anything but two types and two hours, and prints
  before it sends. One more sentence for the inner fence: the launcher also guesses the run time, deliberately
  pessimistically, warns when the guess is over 80 % of the timer, and `--confirm` then refuses unless you add
  `--ignore-time-estimate`. Belt and braces: the inner fence catches a typo before any upload; the outer one catches
  anyone, including us, who skips the inner one. Neither fence sees many small jobs adding up: that is the budget
  alarm's job, and it only sends e-mails.
- TOY: `ac215-permission-set.json:190-228`; `launch.py:57-60`, `:61-68` (the estimator, `TIME_FRACTION = 0.8`),
  `:411-416`, `:554-561` (dry run: WARNING only), `:574-576` (`--confirm`: refuses unless `--ignore-time-estimate`);
  `docs/milestone3/iam/ac215-permission-set-additions.json:4-8`; `docs/milestone3/iam/as-built/policy-simulation-2026-11-11.md:20`,
  `:41-43` (`explicitDeny … ac215-big (ml.p4d.24xlarge)`, `explicitDeny … ac215-long (ml.g5.xlarge, 36000 s)`,
  `implicitDeny … careonex-x`; the allowed case `ac215-rr-1 (ml.g5.xlarge, 7200 s)`); `TEAM_SETUP.md:29`, `:655` (the
  $40 budget, alerts only); `as-built/README.md:82-84`; `SAGEMAKER_SETUP.md:58` ("$0.46 on m5, $1.47 on g4dn": compute only); `launch.py:32-36`
  (prices, $0.14/GB-month volume), `:424-436` (`estimate_cost`: worst case = compute + volume).
- TAG: READ IN CODE; TEAM NOTES (budget); MEASURED (the refusal, the arithmetic). P3's answer: $1.48 inside our
  fence, $2.97 inside the account's (compute + volume; $1.47 / $2.94 compute only).
- Quick check q6 (3 s): *"`--outside-policy` skips the inner fence. Can it rent a `ml.p4d.24xlarge`?"* — "No. The
  outer fence still says Deny."

**S10 · A recipe with a gate (~330 words, ≈ 140 s) — `s10_pipeline.py` · `PipelineDAG`.**
- SHOW: born-on chip "Marco · `36b9b0a` · 11-11 · M3 objective 3". `PipelineDAG` builds box by box; each box gets a
  one-line card: Preprocess "Marco's two audit files + the exam → `train/ val/ test(unlabelled)/ report/`"; Train "the
  same job the launcher sends"; Evaluate "opens `output.tar.gz`, reads `metrics.json`, writes `evaluation.json`;
  refuses `status != complete`"; Decide "all three must hold"; Approve "copies `model.tar.gz` + `approval.json` to
  `reranker/models/approved/<execution id>/`"; Fail "stops the execution with the three scores". The parameter panel
  wires in. The first PINK edge slides as the literal property reference; a short code panel:
  ```python
  channel = lambda name: TrainingInput(
      s3_data=step_pre.properties.ProcessingOutputConfig.Outputs[name].S3Output.S3Uri, ...)
  ```
  Then the Decide rule as three lines:
  `best NDCG@5 > Bedrock's order` · `best NDCG@5 > untrained MiniLM` · `best Hit@1 ≥ Bedrock's order`.
  Two hat badges below the DAG: your `AC215` badge "creates and starts the pipeline"; the hat
  `AC215-SageMakerExecutionRole` "creates the jobs and is what they run as". A GREY caption: "the pipeline definition
  is a JSON document wrapping the same API requests the launcher sends by hand". The S05 "who runs where" chip
  reprises with a fourth column added: "**inside the processing jobs**: `pipeline_steps.py` (via
  `pipeline_step_entry.py`): Preprocess, Evaluate, Approve"; `pipeline.py` itself stays in the laptop column.
- SAY (intent): a pipeline is a recipe card the kitchen follows the same way every time, with an execution history.
  Its steps are SageMaker jobs; its arrows are not drawn by hand but come from one step reading another step's output
  location — a property reference, resolved when the step starts. The gate is a written rule, not a person's memory:
  a model is approved only if it beats both Bedrock's order and the model before fine-tuning, and does not put a
  worse passage first than callers get today.
- TOY: `src/reranker/careonex_reranker/pipeline.py:47-66` (name, `ml.t3.medium`, 3,600 s, 2 epochs default, `P30D`),
  `:208-221` (10 parameters), `:239-257` (Preprocess), `:259-274` (Train; `max_run=L.POLICY_MAX_RUNTIME_S`),
  `:277-288` (Evaluate + `PropertyFile`), `:291-316` (JsonGet, Approve, Fail, Decide), `:318-320`
  (`pipeline_experiment_config=None`); `pipeline_steps.py:135-160` (the rule), `:170-188` (Approve re-checks
  `approve: true`); `docs/milestone3/pipeline.md:174-201`, `:319-323`.
- TAG: READ IN CODE; TEAM NOTES. Course version: AC215 L15, 25:45 ("A pipeline drawn by references").
- Quick check q7 (3 s): *"When the pipeline's Train step runs, whose hat is on the job: yours or the execution
  role's?"* — "The execution role's. You only started the pipeline."

**S11 · The gate said no (~200 words, ≈ 85 s + 8 s ponder) — `s11_gate.py` · `GateScoreboard`.**
- SHOW: `GateScoreboard` row 1 first: 0.8832 / 0.8601 / 0.8848; zoom on the 0.0016 gap with the S04 toy as a ruler
  beside it: "one question slipping from #1 to #2 moves the average by about 0.01 (0.37 / 38); this gap is a sixth of
  that"; ✓ ✗ ✓. **Ponder P4** over the stopped frame: *"Fine-tuned beat Bedrock's order but lost to the untrained
  model by 0.0016, a fraction of one question. Should the gate have let it through?"* Then the RED gate; the FailStep
  message
  (rounded to 4 decimals; SageMaker stored 16 digits):
  ```text
  Not approved: the fine-tuned model must beat both baselines on val NDCG@5 and keep val Hit@1 at least at Bedrock's.
  NDCG@5: fine-tuned 0.8832 | Bedrock's order 0.8601 | untrained MiniLM 0.8848 ; Hit@1: fine-tuned 0.9474 | Bedrock's order 0.8947
  ```
  Row 2 (`full-gpu`: `--gpu --epochs 3`, 512 tokens, all 2,611 rows): 0.9372 / 0.8601 / 0.9062, Hit@1 1.0000 / 0.8947;
  WHITE gate; `approval.json` slides in. Run settings as small GREY print under each row: `wiring-check`: CPU
  `ml.m5.xlarge`, 1 epoch, **50 training rows**, 256 tokens, 14 min; `full-gpu`: 11.5 min, Train billed 321 s (trainer
  84 s), ≈ $0.07.
- SAY (intent): after the ponder: a written rule does not weigh noise, and that is the point: it refuses anything
  that is not better, so nobody argues a 0.0016 gap away at night. And only now the reveal: this run was a 50-row,
  one-pass wiring test, deliberately starved, so the refusal is also the proof the gate works. The full run passed all three rules with the same scores as the launcher's graded job:
  two roads, one model quality.
- TOY: `pipeline.md:255-276` (executions, scores, the FailStep text), `:278-293` (jobs, cost, approved model,
  reproducibility), `:346` (one question moves NDCG@5 by about 0.026 at most).
- TAG: TEAM NOTES; MEASURED (the 0.37 / 38 ≈ 0.0097 arithmetic).

**S12 · The rerun that rented nothing (~230 words, ≈ 95 s) — `s12_cache.py` · `PipelineDAG` (cache) + V-N.**
- SHOW: the cache beat of `PipelineDAG`. A two-column table: "what is in a step's cache key" — processing: image,
  arguments, environment, inputs (as S3 **paths**); training: algorithm, hyperparameters, environment, inputs — and
  "what is not": the output locations, **the bytes behind an S3 path**. Then the trap: a dataset file replaced under the
  same path → a GREY "same path → cache hit → stale data" path in RED; the fix: `start` computes `InputVersion` from the
  four input files' S3 ETags (caption: "ETag = a fingerprint S3 keeps for every file"; one HEAD request each) and passes it as a Preprocess argument; changing data changes the
  argument. Execution strip: `full-gpu` reused Preprocess from `wiring-check` (1 s) · `full-gpu-rerun`: Preprocess,
  Train, Evaluate each 1 s from cache, Decide, Approve 2.5 min → **2 min 40 s instead of 11.5 min**, no GPU. V-N reprise:
  the rerun's bar has no Train segment.
- SAY (intent): SageMaker remembers what it already cooked. If you ask for the same step with exactly the same
  arguments within 30 days, it hands you the earlier result instead of renting a machine. But it compares the order
  slip, not the groceries: a different file under the same name looks identical. So our `start` writes a fingerprint
  of the files onto the slip.
- TOY: `pipeline.py:222` (`CacheConfig(enable_caching=True, expire_after="P30D")`), `:257`, `:274`, `:288` (passed to
  Preprocess, Train, Evaluate only; `step_approve` at `:295-306` has no `cache_config`, so Approve always runs), `:212-213` (`InputVersion`),
  `:380-396` (`input_version`, ETags); `pipeline.md:145-172`, `:295-304`.
- TAG: READ IN CODE; TEAM NOTES.
- Quick check q8 (3 s): *"You change only `Epochs`. Which steps rerun?"* — "Train and Evaluate rerun, then Decide, and
  Approve if the gate passes (Approve is never cached); Preprocess comes from the cache." (`pipeline.md:297`: in the all-cached rerun
  "Only Approve ran, as designed.")

**S13 · Approved is not registered (~190 words, ≈ 80 s) — `s13_approved.py` · `ApprovedFolder`.**
- SHOW: the `approval.json` card opening (keys from the code): `approved_at`, `pipeline_execution_id`,
  `source_model_uri`, `model_sha256`, `rule`, `evaluation` — in a GREEN folder `reranker/models/approved/goepo9l2z0d6/`
  next to `model.tar.gz` (83.6 MB). Beside it, a GREY dashed shelf "SageMaker Model Registry: versions, approval
  status, lineage" with a padlock "needs `sagemaker:CreateModelPackage*` — the execution role doesn't have it" and a
  GREY "not used" stamp. Then the twist, as two GREEN folders side by side: `reranker/models/ac215-rr-marco1-20261112-000941/model/`
  (the **launcher** job's model, "went live 11-12") and `reranker/models/approved/goepo9l2z0d6/` ("approved, never
  deployed"); an arrow from the first only toward the conveyor; a WHITE note "same validation scores, different
  folders"; "next: deploy only from the latest `approval.json`" (open item).
- SAY (intent): in many companies, "approved" means a model registry entry. Ours is simpler: a copy and a receipt.
  That is honest and enough for M3, but say it plainly to a TF: no registry, and the model that went live came from
  objective 1's launcher job, not from the pipeline's gate.
- TOY: `pipeline_steps.py:170-188` (`approve`, the record's keys); `pipeline.py:295-306` (a `ProcessingStep`, no
  `RegisterModel`; MEASURED: grep finds no `RegisterModel` or `ModelStep`); `pipeline.md:287-293`, `:332-336`,
  `:356-358`.
- TAG: READ IN CODE; TEAM NOTES; MEASURED (grep).
- Quick check q9 (3 s): *"How would you prove which model a running retrieve serves?"* — "`/health` reports the
  reranker's `run_name` from `careonex_reranker.json`; the image tag names it too." (`cross_encoder_reranker.py:81-84`;
  `deploy/retrieve/README.md:337`)

**S14 · From S3 to a Docker layer (~160 words, ≈ 75 s) — `s14_bake.py` · `ModelConveyor`.**
- SHOW: `ModelConveyor` beat 1, with the laptop in the middle of the belt and every hop captioned with the person's
  command: (1) `just rerank fetch --eval-run marco1 --with-model` (download `model.tar.gz` from the job's output and
  unpack it); (2) publish the unpacked folder back to S3 for serving, `reranker/models/ac215-rr-marco1-20261112-000941/model/`
  (9 files, 91.6 MB, published 2026-11-12); (3) a deployer syncs that folder down and builds retrieve's image with the
  folder as the build context, so the model becomes the **top layer** (one slab, GREEN), above one "deps (+ the
  cross-encoder extra)" slab; (4) the traceability rule: a folder without `careonex_reranker.json` is refused, with
  the code's own sentence on screen: "serving a model whose run and data cannot be traced is not allowed"; (5) the tag
  sticker. Caption along the belt: "every hop here is a person running a command: no CD (E11)". A chip "the Dockerfile,
  `HF_HUB_OFFLINE` and why we bake: E8". The "who runs where" chip reprises: `cross_encoder_reranker.py` lights in the
  retrieve column. A timeline chip: 11-12 01:25–01:36 UTC, the live service switched from the laptop model to this one
  (E8 tells how). The belt exits through the "ECR → ECS (E8)" door.
- SAY (intent): the model is not a service. It is a folder. A person fetches it, publishes it for serving, and
  someone builds it into retrieve's image as the top layer, so one image tag pins both the code and the model. And
  retrieve refuses a folder that cannot say which run and which data made it. How the image is built, and why baking
  beats downloading at start, is the next episode's.
- TOY: `deploy/retrieve/Dockerfile:1-6` (a three-instruction Dockerfile: `FROM`, `COPY`, `ENV`; shown in E8);
  `src/retrieve/Dockerfile:8-15` (`ARG EXTRAS`; the extras install inside the same `uv sync` layers as the other
  dependencies, not a layer of their own); `cross_encoder_reranker.py:112-124` (`read_model_info`), `:146-147`
  (`local_files_only=True`, max length as trained); `training-run.md:90-91`, `:114`; `deploy/retrieve/README.md:22-24`,
  `:314` (the deployer's `aws s3 sync` down from `reranker/models/…`), `:323-337`.
- TAG: READ IN CODE; TEAM NOTES. The publish command of step (2) is not written in the docs (only "published
  2026-11-12", `training-run.md:91`): INFERRED to be an `aws s3 sync` up from the fetched folder; settle by asking
  the team. Course version: AC215 L2, 18:47 ("The layer cache").

**S15 · Inside one lookup: one thread, one second, then the voice side (~290 words, ≈ 125 s + 8 s ponder) — `s15_lookup.py` · `ModelConveyor` (beat 2).**
- SHOW: the season's YELLOW question enters `retrieve` (journey tracker on hop 8, half lit). First the toy from `/rerank`
  (laptop-trained twin, run locally, `illustration` of a terminal from the doc): two passages, "LTSS are additional
  services…" → **−9.19**; "If your income is higher than $2,982 per month in 2026…" → **+5.11**; `order [1, 0]`;
  `latency_ms 23`; caption "a logit: higher = more relevant; not a probability". Then a real `/retrieve` (trimmed, from
  `API.md`, `knowledge_base_id` shown as `<KB_ID>`): passage 1 the curated summary, `"rerank_score": null, "preferred":
  true` (the pin); passage 2 the DMAHS MLTSS chunk, `"rerank_score": 3.90`; footer `"rerank_mode": "cross_encoder",
  "rerank_status": "used", "rerank_latency_ms": 545`. Then the one desk and the 1,000 ms clock; a fallback run with
  the caption "retrieve keeps Bedrock's order; the voice agent then sorts by date (next beat)"; a one-line teaser, no
  table: "on a smaller machine the clock sometimes ran out: E8". Then the local truth, a split screen: `just up` →
  `rerank_status: not_requested` (`CAREONEX_RETRIEVE_RERANK` unset = `none`) vs `just serve-cross-encoder <model
  folder>` → `used`. **The last hop: what the voice agent does with `rerank_status`** (~40 words), a small 3-row table
  in the voice agent's BLUE box (default `baseline` search mode):

  | `rerank_status` | order Nova hears |
  | --- | --- |
  | `used` | the model's order kept; the reviewed summary on top |
  | `fallback` | newest `effective_date` first; the reviewed summary on top |
  | `not_requested` (`just up`) | newest `effective_date` first; the reviewed summary on top |

  Hop 8 lights fully: "a live lookup → Nova". **Ponder P5**: *"GPU to train, CPU to serve. Why?"*
- SAY (intent): per lookup the model reads about ten pairs in one batch, at one worker desk: one at a time keeps it
  simple and predictable. A timer stands over it: if the scores are not back in one second, retrieve keeps Bedrock's
  order and says so — the reranker can make a lookup better, never break it. Locally, the default app doesn't rerank
  at all; the reranker ran in the M3 cloud service and when you ask for it. And one more hop before Nova hears
  anything: the voice agent keeps the order only when it says `used`; otherwise it puts the newest documents first,
  as E4 showed, and the reviewed summary always goes on top. That is how a file in S3 ends up answering a phone call.
- TOY: `src/retrieve/API.md:127-146` (`/rerank` example), `:195-243` (`/retrieve` example), `:182` (`rerank_status`
  meanings), `:192-193` ("A reranker problem never fails `/retrieve`"); `cross_encoder_reranker.py:9-12`, `:33`, `:37`,
  `:56-73` (one worker, deadline), `:97-109` (`rerank_or_keep_order`); `retriever.py:537-543`; `rerank.py:25-29`;
  `justfile:52-54`; `docker-compose.cross-encoder.yml:17-19`; `deploy/retrieve/README.md:241-248`;
  `src/retrieve/README.md:171-172` (served model reproduces the job's scores within 6e-6);
  `src/voice/careonex_voice/knowledge/retrieval.py:57-67` (`delivery_order`: in `baseline` mode and not reranked, sort
  by `effective_date` descending; then the preferred summary first), `:82` (default mode `baseline`), `:101`
  (`reranked = rerank_status == "used"`), `:145`. In the opt-in `feedback` mode the RRF order is kept instead (same
  function); E4 owns the modes.
- TAG: READ IN CODE; TEAM NOTES; INFERRED ("laptop-trained twin" for the 3.90, see conflict table).

**S16 · Honest caveats, recap, and what M4 shows (~320 words, ≈ 135 s) — `s16_recap.py` · `Recap`.**
- SHOW: three RED-outlined honesty cards, one at a time: (1) "Validation questions were written and judged by the
  same LLM (Nova Pro) and share passages with training: optimistic." (2) "On 30 human questions: answer first among
  source passages 15 → 18 — a direction, not a significant result; 5 up, 1 down; scored with the laptop-trained twin."
  (3) "No recorded test-set result for the graded SageMaker model: the job only scores the unlabelled exam pairs; the
  laptop report (`report --scores`) was never written down." A one-line legend under the cards, in the fixed names and
  colours from S04: "the exam = 232 human questions, labels on the laptop · TEST30 = Caroline's 30 caller questions ·
  Marco's test split = empty". Then the journey strip fully lit, hop by hop, each with
  its one-line takeaway and its milestone stamp; V-N one last time with the laptop bar beside it; then the answer to
  the hook in one line: *"The 319 seconds bought a run anyone can repeat from one commit, inside two fences, with the
  key kept out."* A small reprise of S07's "two meanings of serverless" card (job-shaped here, always-on in E8). Then
  an **"In M4" card** (M4 stamp, ~50 words): (1) the design document's three rows that cite this episode: SageMaker
  training jobs and the pipeline (`design.md:268`), the fine-tuned MiniLM, 0.937 vs 0.860, and SageMaker + W&B
  (`:287-288`), the graceful fallback (`:300`); (2) `just up` keeps the reranker off by design (`:197`, `:699`), so
  `just serve-cross-encoder` is how to show it; (3) its 131 tests run in CI (E11); (4) one TF-style question with its
  answer: "Which model is live, and how do you know?" → "`/health` reports the reranker's `run_name`". Chip: "the
  whole M4 submission: E12". Then "Test yourself" (7 questions, see below) and the next-episode chip: "E8 · the image
  goes to a shelf and a taxi".
- SAY (intent): what we can and cannot claim; then the recap in the order of the journey; then, briefly, what a TF
  reviewing M4 will see of this work and what to say when `just up` shows `rerank_status: not_requested`.
- TOY: slide 10 ("optimistic"); `TEST30_BASELINE.md:70`, `:77-79`, `:92`; `training-run.md:53-54`; `pipeline.md:346`
  (one question moves NDCG@5 by ~0.026), `:351-355` (Marco's 30 still empty); `docs/milestone4/design.md:197`, `:268`,
  `:287-288`, `:300`, `:699`; `cross_encoder_reranker.py:81-84` (`/health`).
- TAG: TEAM NOTES; READ IN CODE (`/health`); MEASURED (131 tests).

---

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 TrainingTimelineHook | 170 | S09 TwoFences | 320 |
| S02 RankingGap | 190 | S10 PipelineDAG | 330 |
| S03 TwoReaders | 250 | S11 GateScoreboard | 200 |
| S04 TenRows + SplitWall + scoring toy | 380 | S12 Cache | 230 |
| S05 who-runs-where + RequestBody | 340 | S13 ApprovedFolder | 190 |
| S06 Kitchen + PassRole | 220 | S14 ModelConveyor (bake) | 160 |
| S07 OptMlDrawers + two serverless | 340 | S15 lookup + voice side | 290 |
| S08 PrintToGraph + WandbDetour | 330 | S16 Recap + In M4 | 320 |
| **Part 1** | **2,220** | **Part 2** | **2,040** |

Season-plan chapters → scenes: ch.1 (250) = S01 + S02 (360, includes "why we trained", from outcome 1); ch.2 (300) =
S03; ch.3 (350) = S04 (380, with the scoring toy); ch.4 (450) = S05 + S06 (560); ch.5 (300) = S07 (340); ch.6 (350) =
S08; ch.7 (300) = S09 (320); ch.8 (500) = S10 + S11 (530); ch.9 (250) = S12; ch.10 (200) = S13; ch.11 (450) = S14 +
S15 (450; the Dockerfile walk, `HF_HUB_OFFLINE` and "why bake" moved to E8 ch.2, the voice-side hop added); ch.12
(300) = S16 (320, with the "In M4" card).

Total ≈ **4,260 words** ≈ 24.5 narration minutes at 174 wpm → ≈ 31–32 minutes final (two terminal dry runs, eight
set-piece builds, five 8-second ponder timers). Part 1 ≈ 16.5 min, Part 2 ≈ 15.3 min. **If the script runs long, trim
in this order:** S02's two one-line captions (dial, options), S07's BGE failure panel (keep one sentence), S06's
11-04 smoke flashback, S12's "what is not in the key" column (keep `InputVersion`), S15's `/rerank` toy (keep the 3.90
`/retrieve`). **Never trim** the V-N timeline, the request body walk, the `/opt/ml` drawers, the two fences, the gate
scoreboard, or the deadline-and-fallback beat: they are the episode.

---

## Pause-and-ponder moments

Five timed ponders (8 s, YELLOW timer) — the season plan's four plus the "worst case per g4dn job" arithmetic ponder
the season scorecard promised for E7 — within the AC215 density Conny confirmed (3–5 per ~30 min), plus nine untimed
quick checks (a card for ~3 s, answered in the next sentence), so a question arrives about every 2 minutes
(`AGENTS.md` gate 3). The old q10 ("why bake instead of download") moved to E8 ch.2 with the Dockerfile walk. Times
are approximate final times within each part.

| # | scene (≈ time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| q1 | S02 (P1 ≈ 2:20) | quick | "Can a reranker rescue an answer Bedrock never returned?" | No: it only re-orders the ten candidates. |
| **P1** | S03 (P1 ≈ 4:10) | timed | "Why does re-scoring with Titan embeddings\nchange nothing?" | The index already reads with Titan; a reranker must read differently (question and passage together). |
| q2 | S04 (P1 ≈ 6:40) | quick | "Why split the 339 chunks before writing any question?" | So no question about a training passage reaches validation: no grading on what the model has seen (leakage). |
| q3 | S05 (P1 ≈ 9:00) | quick | "Why does the launcher print the whole request and then stop?" | A typo fails on the laptop, before any upload or bill; `--confirm` is a deliberate second step. |
| q4 | S07 (P1 ≈ 12:30) | quick | "The job finishes. Is the GPU still billing?" | We believe not: the meter stops after the upload (PURPLE INFERRED; A4 will show). |
| **P2** | S08 (P1 ≈ 14:00) | timed | "The job must not hold the W&B key,\nyet the run appears on W&B. How?" | The job writes the run offline into `output/data/`; it reaches S3 in `output.tar.gz`; a laptop that holds the key runs `wandb sync`. |
| q5 | S08 (P1 ≈ 15:00) | quick | "Job 1 had no key in it. How did the account id still reach W&B?" | Through the bucket name in a hyperparameter that W&B's SageMaker integration copied. |
| **P3** | S09 (P2 ≈ 1:30) | timed | "A g4dn job at $0.736/h runs until each fence's timer\nstops it. What is the most it can cost?" | $1.48 inside our fence (2 h), $2.97 inside the account's (4 h): compute plus the 30 GB volume, as the launcher prints it. |
| q6 | S09 (P2 ≈ 2:20) | quick | "`--outside-policy` skips the inner fence. Can it rent a `ml.p4d.24xlarge`?" | No: the account's Deny still refuses it. |
| q7 | S10 (P2 ≈ 4:30) | quick | "When the pipeline's Train step runs, whose hat is on the job?" | The execution role's; you only started the pipeline. |
| **P4** | S11 (P2 ≈ 5:20) | timed | "Fine-tuned lost to the untrained model by 0.0016,\na fraction of one question. Should the gate have let it through?" | No: a written rule refuses anything not better, so nobody argues noise away; and this was a deliberately starved 50-row wiring test. |
| q8 | S12 (P2 ≈ 7:30) | quick | "You change only `Epochs`. Which steps rerun?" | Train and Evaluate, then Decide, and Approve if the gate passes (Approve is never cached); Preprocess comes from the cache. |
| q9 | S13 (P2 ≈ 9:00) | quick | "How would you prove which model a running retrieve serves?" | `/health` shows the reranker's `run_name`; the image tag names it too. |
| **P5** | S15 (P2 ≈ 12:00) | timed | "GPU to train, CPU to serve. Why?" | Training makes ~7,800 forward-and-backward passes (2,611 × 3); a lookup scores ~10 pairs, ~0.5 s on CPU; an always-on GPU would bill every hour. |

## Recap: "Test yourself" (S16; answers in `exercises.md`)

1. Of the 319 billed seconds, roughly how many were learning, and what was most of the rest?
2. What does a cross-encoder do that the Knowledge Base's Titan search cannot, and why did re-scoring with Titan
   change nothing?
3. Name four fields of the `CreateTrainingJob` body and say what each one buys (one sentence each). Which field must
   never hold a key, and why?
4. Draw the `/opt/ml` drawers: which ones does SageMaker fill, which ones does it ship to S3, and what happens to a
   message written to `output/failure`?
5. Two fences: give each one's instance types, time cap and owner. What is the worst case for one g4dn job inside each?
6. Why did the pipeline's `wiring-check` fail, and why was that good? Why was `full-gpu-rerun` almost free?
7. Is the live model the pipeline-approved one? What does `just up` do with the reranker?

---

## Exercises (for `exercises.md`; on her laptop, exact commands)

Run from the root of a clone of `milestone4`. **Exercises 1–6 need no AWS and are free** (exercise 1 downloads Python
packages from PyPI once; exercise 6 downloads the 90 MB base model from Hugging Face and about 1 GB of torch).
Exercises 7–8 are **read-only** AWS calls with your SSO login and are **free**. None creates, changes or deletes
anything in AWS. Use a scratch folder outside the repo (`/tmp/e7`) so the clone stays clean.

1. **The whole request, without AWS** (free, offline; MEASURED on 2026-11-30). Build the test suite's toy export, then
   run the real launcher's dry run with an `/opt/ml`-shaped staging tree:
   ```bash
   uv sync --directory src/reranker
   uv run --directory src/reranker python -c "import sys; sys.path.insert(0, 'tests'); from pathlib import Path; from export_fixture import make_export; print(make_export(Path('/tmp/e7/runs'), 'toy'))"
   just rerank launch --eval-run toy --runs-dir /tmp/e7/runs --instance-type ml.g4dn.xlarge --stage-dir /tmp/e7/stage
   ```
   Expect: the full JSON body (14 metric definitions, 25 hyperparameters, an environment with no key), an upload list
   whose first line is `sourcedir.tar.gz (20,542 bytes)`, `cost: … worst case $1.48 …`, and `dry run: nothing
   uploaded, no job created.` Find each field of S05 in your output. The role and bucket say `<ACCOUNT_ID>` because a
   dry run never asks AWS who you are.
2. **Trip the inner fence** (free, offline):
   ```bash
   just rerank launch --eval-run toy --runs-dir /tmp/e7/runs --instance-type ml.p4d.24xlarge --max-runtime 14400
   ```
   Expect two refusal lines (types, and "caps it at 7200"). Then explain why `--outside-policy` would still not get a
   `ml.p4d.24xlarge` past the account's fence. Edge case to think about (not on screen in the video): a
   `ml.g5.xlarge` at exactly 14,400 s with `--outside-policy` passes **both** fences, because the account denies only
   *above* 14,400 s (`NumericGreaterThan`).
3. **Open the drawers** (free, offline):
   ```bash
   find /tmp/e7/stage | sort
   cat /tmp/e7/stage/argv.json
   tar tzvf /tmp/e7/stage/code-src/sourcedir.tar.gz
   head -c 400 /tmp/e7/stage/input/data/test/test.unlabelled.jsonl; echo
   ```
   Questions: which drawer is still empty, and why? Which command-line flags will `sagemaker_entry.py` receive? Which
   four fields does a test row keep (no `label`)?
4. **A print becomes a graph** (free, offline): apply SageMaker's regex to a log line yourself.
   ```bash
   uv run --directory src/reranker python -c "import re; from careonex_reranker import metrics as M; line = M.metric_line('val_ndcg5', 0.9372); d = next(d for d in M.metric_definitions() if d['Name'] == 'val_ndcg5'); print(line, '->', re.search(d['Regex'], line).group(1), '| definitions:', len(M.metric_definitions()))"
   ```
   Expect `METRIC val_ndcg5=0.937200 -> 0.937200 | definitions: 14`.
5. **The reranker's tests** (free, offline): `just test-reranker`. Expect about 131 tests collected; some skip
   because the SageMaker SDK and the training extra are not installed (season C2: CI reports 132, "8 slow training
   tests skipped" = 7 SDK skips + 1 module skip). Read the skip reasons with `uv run --directory src/reranker pytest
   -q -rs | tail -12`.
6. **Watch METRIC lines on your own CPU** (free; downloads ~1 GB once; untested by us, so treat the output as yours to
   discover):
   ```bash
   WANDB_MODE=disabled uv run --directory src/reranker --extra train careonex-reranker train --eval-run toy --runs-dir /tmp/e7/runs --epochs 1 --max-length 128
   ```
   Look for `training rows … pos_weight=…`, `METRIC val_ndcg5=…`, and the saved `careonex_reranker.json`. This is the
   same `train.py` the GPU ran (`sagemaker_entry.py` just calls `main()`).
7. **(AWS, read-only, free) The graded job's real lifecycle**: capture A4 below. Compare
   `BillableTimeInSeconds` with the `SecondaryStatusTransitions` times: does billing start at Starting or at
   Downloading? Does Pending count?
8. **(AWS, read-only, free) The pipeline's history**: capture A5 below. Find `wiring-check`, `full-gpu` and
   `full-gpu-rerun`, their statuses, and the two durations (14 min vs 2 min 40 s).

**Never as an exercise:** `just rerank launch … --confirm` (rents the team's single g4dn quota; ≈ $0.07–0.10 for a
marco1-sized run, and it writes to the shared bucket); `just rerank pipeline start --confirm`; anything that prints a
job's `Environment` or `HyperParameters` (older jobs hold a key; the hyperparameters carry the bucket name).

**Cleanup:** `rm -rf /tmp/e7`.

---

## Needs a live capture (Conny runs these; read-only; raw output to `references-private/`, only redacted copies committed, tag CAPTURED LIVE + date)

All optional: every scene works without them, using TEAM NOTES and `illustration` panels. All free. Before:
`aws sso login --profile careonex-team && export AWS_PROFILE=careonex-team AWS_DEFAULT_REGION=us-east-1`.

| Task | Scene | Command (read-only) | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **A4** | S01, S07, ex. 7 | `aws sagemaker describe-training-job --training-job-name ac215-rr-marco1-20261112-000941 --query '{status:TrainingJobStatus,billable:BillableTimeInSeconds,training:TrainingTimeInSeconds,type:ResourceConfig.InstanceType,count:ResourceConfig.InstanceCount,volume:ResourceConfig.VolumeSizeInGB,cap:StoppingCondition.MaxRuntimeInSeconds,steps:SecondaryStatusTransitions[].[Status,StartTime,EndTime],final:FinalMetricDataList[].[MetricName,Value]}'` | billable vs training seconds; the five transitions with times (replaces the INFERRED billing window and the `illustration` log); the final values of the 14 metrics as SageMaker parsed them (replaces the drawn CloudWatch points) | nothing in these fields should identify the account; check anyway for any 12-digit number. **Never run this command without `--query`**, and never add `Environment`, `HyperParameters`, `RoleArn`, `AlgorithmSpecification.TrainingImage`, `OutputDataConfig`, `InputDataConfig` or `ModelArtifacts` to the query (keys in older jobs; bucket names and registries carry account numbers) |
| **A5** | S11, S12, ex. 8 | `aws sagemaker list-pipeline-executions --pipeline-name ac215-reranker-pipeline --query 'PipelineExecutionSummaries[].[PipelineExecutionDisplayName,PipelineExecutionStatus,StartTime]' --output table` | the three executions of 11-11 (and any later ones) with status and start time | do not select `PipelineExecutionArn` (contains the account id); display names and statuses only |
| A5b (optional) | S12 | for the rerun's ARN (kept in a shell variable, never printed): `aws sagemaker list-pipeline-execution-steps --pipeline-execution-arn "$ARN" --query 'PipelineExecutionSteps[].[StepName,StepStatus,StartTime,EndTime,CacheHitResult!=`null`]' --output table` | which steps were cache hits (a `True` column), with 1-second durations | the query returns a boolean instead of the source ARN; check no ARN is printed |
| A4b (optional) | S08 | `aws cloudwatch list-metrics --namespace /aws/sagemaker/TrainingJobs --dimensions Name=TrainingJobName,Value=ac215-rr-marco1-20261112-000941 --query 'Metrics[].MetricName'` | the 14 metric names as published (proves "print → graph") | none expected |
| A4c (optional) | S07 | `aws logs filter-log-events --log-group-name /aws/sagemaker/TrainingJobs --log-stream-name-prefix ac215-rr-marco1-20261112-000941/ --filter-pattern '"METRIC val_ndcg5"' --query 'events[].message' --output text` | the three-plus real `METRIC val_ndcg5=` lines (replaces the drawn ones) | read the output before committing: only `METRIC` lines should match; drop anything else |

**Never for this episode:** `describe-training-job` without `--query` (the 2026-11-04 jobs hold a key in their
environment, `monitoring.md:141-142`); `describe-pipeline-definition-for-execution` or `describe-pipeline` with the
definition (it contains the bucket and role ARNs); `aws s3 ls` on the bucket unless the bucket name is passed from a
variable and the output is reviewed (keys are fine, the `s3://` prefix is not); the W&B website or its URL
(`training-run.md:24` holds a personal account name: never on screen); `get-secret-value` for `ac215/wandb-api-key`.

---

## Glossary of new terms (one intuitive sentence each)

- **Reranker**: a second, slower reader that re-orders the shortlist a fast search produced, like a librarian
  re-sorting the ten books a catalogue search pulled.
- **Bi-encoder (embedding search)**: turns the question and each passage into fingerprints separately and compares
  them; fast, but it never reads them together.
- **Cross-encoder**: reads the question and one passage together as a single input and gives one relevance number;
  like interviewing two people in the same room instead of comparing their CVs.
- **Fine-tuning**: continuing to train a model someone else pre-trained, on your own examples; a general doctor doing
  a residency.
- **Zero-shot / untrained baseline**: the pre-trained model used as it is, before our training.
- **Logit**: the model's raw score; only "higher is better" matters, it is not a probability.
- **Label**: the yes-or-no answer to "does this passage answer this question?".
- **Hard negative**: a wrong passage that looks right (right county, wrong office); the most useful thing to learn from.
- **`pos_weight`**: how much more a right example counts, so the model does not learn to say "no" to everything.
- **Epoch**: one full pass over the training rows (164 batches of 16 here).
- **Validation set / test set**: questions used to pick the best epoch / questions never used for any choice.
- **Data leakage**: test information seeping into training or selection; seeing the exam before the exam.
- **NDCG@5**: a 0–1 score of how high the useful passages sit in the top 5 (1 = perfect order).
- **Hit@1**: is the first passage useful, yes or no, averaged over questions.
- **SageMaker**: AWS's machine-learning service; we use its training jobs, processing jobs and pipelines, not its
  endpoints.
- **Training job**: AWS rents a machine, runs your training code on it, saves the result to S3 and stops billing;
  renting a kitchen by the second.
- **`CreateTrainingJob`**: the one API call that orders a training job; its body is the whole order.
- **Instance type (`ml.g4dn.xlarge`)**: the rental machine's size; `g4dn` has an NVIDIA T4 GPU, `xlarge` has 4 vCPU.
- **Deep Learning Container (DLC)**: AWS's ready-made Docker image with PyTorch and CUDA; the equipped kitchen.
- **Script mode**: SageMaker runs our Python files inside AWS's image, so we bring a recipe card, not a kitchen.
- **`sourcedir.tar.gz`**: our recipe card: seven files, 20,542 bytes.
- **Channel**: a named S3 folder SageMaker copies into `/opt/ml/input/data/<name>/` before our code starts.
- **`/opt/ml`**: the folder layout SageMaker promises inside the machine; a hotel room with labelled drawers.
- **`model.tar.gz` / `output.tar.gz`**: the two drawers SageMaker zips and ships to S3 when the job ends.
- **`FailureReason`**: the first 1,024 characters our code writes to `/opt/ml/output/failure`, shown on the job.
- **Billable seconds**: the seconds the rented machine was ours, as far as we can tell from boot to the end of the
  upload (INFERRED until capture A4).
- **Serverless (two meanings)**: *serverless training* = rented for one job and returned, the meter stops (E7);
  *serverless service* = Fargate, no machine to manage but it runs and bills until deleted (E8).
- **ETag**: a fingerprint S3 keeps for every file; a new file under the same name gets a new ETag.
- **fp16**: half-precision numbers; faster on a T4 GPU, accurate enough for training this model.
- **`MaxRuntimeInSeconds`**: the job's kill timer; a parking meter that tows you at the limit.
- **`MetricDefinitions`**: regular expressions SageMaker runs over the job's log to turn printed numbers into graphs.
- **Execution role**: the hat the job wears (`AC215-SageMakerExecutionRole`); **PassRole**: your permission to hand
  that hat over.
- **W&B (Weights & Biases)**: a separate experiment-tracking website: one page per run with settings and charts.
- **Offline mode / `wandb sync`**: write the run to files now, upload them later from a machine that holds the key.
- **Dry run**: the launcher prints the exact request, uploads and cost, and sends nothing.
- **Guard rail (IAM Deny)**: an account rule that refuses certain requests no matter what other rules allow.
- **SageMaker Pipeline**: a recorded recipe of jobs with parameters, wiring, a gate, caching and a history.
- **Processing job**: a training job's sibling for data work (Preprocess, Evaluate, Approve).
- **Property reference**: a step's input that says "whatever that earlier step produced", resolved at run time; it
  also draws the arrow.
- **`ConditionStep` / `FailStep`**: the pipeline's if-else gate / the box that stops it with a reason.
- **Pipeline caching**: reusing an earlier step's result when its arguments are exactly the same.
- **`InputVersion`**: a fingerprint of the input files, added to the arguments so new data breaks the cache.
- **Model Registry**: SageMaker's catalogue of approved model versions; we do not use it.
- **`approval.json`**: our receipt saying which model passed the gate, with which scores and rule.
- **Baking a model into an image**: copying the model folder into the Docker image, so one tag means code + model.
- **`HF_HUB_OFFLINE=1`**: tells the Hugging Face libraries never to download anything.
- **`careonex_reranker.json`**: the model's birth certificate: run, base model, max length, data hashes, scores.
- **Deadline and fallback**: if scoring is not done in 1,000 ms, retrieve keeps Bedrock's order and says `fallback`;
  the voice agent then puts the newest documents first (only `used` keeps the model's order).

---

## Misconceptions to address

- **"We wrote a Dockerfile for training."** No. Training used AWS's PyTorch image by URI plus our 20 KB tarball. The
  Dockerfiles are for serving (`src/retrieve/Dockerfile`, `deploy/retrieve/Dockerfile`). (S06)
- **"SageMaker serves our model."** No. SageMaker only trained it. The model runs inside the retrieve container, on
  CPU, in-process; no SageMaker endpoint exists. (S14–S15)
- **"Training took five minutes of learning."** It took 44 seconds of learning; most of the 319 billed seconds were
  boot and a 9.9 GB image pull. (S01, S07)
- **"The GPU was rented for hours."** Per-second billing, about $0.065; the cap was two hours by our rule, four by
  the account's. (S07, S09)
- **"The IAM cap is 7,200 seconds."** That is our launcher's cap. The IAM guard rail denies above 14,400 seconds. Three
  team docs say otherwise. (S09)
- **"No key in the job means nothing can leak."** Job 1 leaked the account id through a hyperparameter copied into
  W&B; hence Job 2. (S08)
- **"W&B runs on AWS."** No. It is another company's website; the job writes files offline and a laptop uploads them.
  (S08)
- **"The pipeline-approved model is the live one."** No. The live service served the launcher job's model. Same
  scores, different folder. (S13)
- **"Approved means registered."** No Model Registry: approval is an S3 copy plus `approval.json`. (S13)
- **"Caching checks the data."** It checks the arguments; that is why `InputVersion` exists. (S12)
- **"The cross-encoder scored 38/38, so it is near perfect."** On 38 LLM-written validation questions that share
  passages with training. On 30 human questions the gain is 15 → 18, a direction only. (S16)
- **"`just up` uses the reranker."** No: `CAREONEX_RETRIEVE_RERANK` unset = `none`. Use `just serve-cross-encoder`.
  (S15)
- **"A reranker can find a missing answer."** It only re-orders the ten candidates. (S02)
- **"Why not train on the laptop?"** We did (19 minutes on CPU, slide 10). The cloud run was the course's M3 ask:
  tracked, repeatable, fenced; and 25× faster per epoch.
- **"DVC versions the reranker data."** No: DVC versions the knowledge-base snapshots; the reranker data is versioned
  by content hashes in S3 keys and `expect-*-sha256` checks inside the job (`launch.py:190-202`).

---

## SOURCES (every on-screen fact)

Paths relative to the CareOneX repo at `milestone4` @ `b75a300` unless marked (video repo).

| On-screen fact | Source | Tag |
| --- | --- | --- |
| Graded job name, created 2026-11-12 00:09:45 UTC, instance, $0.736/h, 319 s, "about $0.07", role, image, commit `aa55e98`, data counts, model, settings | `docs/milestone3/training-run.md:13-23` | TEAM NOTES |
| Four stages with timestamps; script 86 s, epochs 44 s; 9.9 GB image | `training-run.md:28-33` | TEAM NOTES |
| Laptop CPU 1,102 s, 25× | `training-run.md:35` | TEAM NOTES |
| $0.0652 = 319 × 0.736 / 3,600; 223 s boot+pull; ≈ 97 s Training status; 320 s window | arithmetic on the above | MEASURED |
| Billing runs from Starting to end of Uploading; Pending free | AWS billing model + 319 ≈ 320 | INFERRED (A4) |
| Validation: Bedrock 34/38 0.860; untrained 37/38 0.906; fine-tuned 38/38 0.9372 (laptop 0.9374); epochs 0.923, 0.935, 0.937; loss 0.5557 | `training-run.md:41-52` | TEAM NOTES |
| Two jobs, the account-id leak, `ce3189e` → `aa55e98`; Job 1's run not uploaded; 649 s ≈ $0.13 | `training-run.md:56-65` | TEAM NOTES |
| Fix commit 2026-11-11 23:47, "keep the AWS account id out of the W&B run config" | `git show aa55e98` | READ IN CODE |
| `WANDB_SAGEMAKER_DISABLE`, `sagemaker_disable=True`, run id = job name | `src/reranker/careonex_reranker/wandb_setup.py:80-104` | READ IN CODE |
| W&B offline → `output.tar.gz` → `fetch` → `wandb sync` | `training-run.md:96-101`; `jobs.py:166-183` | TEAM NOTES / READ IN CODE |
| "Never put the key in `.env`, hyperparameters, environment variables or tags" | `docs/milestone3/SAGEMAKER_SETUP.md:93-94` | TEAM NOTES |
| Launcher refuses key-like names | `launch.py:74-75`, `:349-360` | READ IN CODE |
| Environment `WANDB_MODE=offline` etc., "Plain-text in DescribeTrainingJob: never a key" | `launch.py:286-293` | READ IN CODE |
| Request body fields | `launch.py:301-323` | READ IN CODE |
| Job name `ac215-rr-<run>-YYYYmmdd-HHMMSS`, ≤ 63 chars, IAM allows `ac215-*` | `launch.py:225-230` | READ IN CODE |
| `sagemaker_program`, `sagemaker_submit_directory`, `sagemaker_region`, log level | `launch.py:248-254` | READ IN CODE |
| 30 GB volume, 7,200 s default | `launch.py:91-92`, `:143-144` | READ IN CODE |
| Content hash → S3 layout `reranker/data/<run>/<hash>/…` | `launch.py:190-202`; `training-run.md:89`, `:94` | READ IN CODE / TEAM NOTES |
| Dry run creates no AWS client; message "dry run: nothing uploaded, no job created" | `launch.py:489-492`, `:570-572` | READ IN CODE |
| Full dry-run output: 14 metric definitions, 25 hyperparameters, upload list, `sourcedir.tar.gz (20,542 bytes)`, cost line, staging tree | launcher run offline on `tests/export_fixture.py`'s toy export, 2026-11-30 | MEASURED |
| Refusal text for `ml.p4d.24xlarge` / 14,400 s | same, `--instance-type ml.p4d.24xlarge --max-runtime 14400` | MEASURED |
| DLC images (CPU/GPU tags), "pin a dated tag" | `launch.py:39-44`, `:134-135` | READ IN CODE |
| Pre-Turing GPUs refused | `launch.py:37`, `:237-239` | READ IN CODE |
| Tarball members, byte-identical build | `launch.py:165-187` | READ IN CODE |
| Entry script calls `train.main()` | `src/reranker/careonex_reranker/sagemaker_entry.py:1-7` | READ IN CODE |
| `--key value` argv the toolkit passes | `launch.py:257-272`; staged `argv.json` | READ IN CODE / MEASURED |
| 18 pinned packages | `requirements-dlc.txt` (24 lines) | READ IN CODE (digest count; recount when scripting) |
| Smoke test 11-04 with own image; ENTRYPOINT not CMD | `docs/milestone3/sagemaker-smoke-2026-11-04.md` | TEAM NOTES |
| First submit 11-11 refused at `iam:PassRole`; "~14 min (estimate), at most $1.48" | slide 10 of `docs/milestone3/m3-reranker-sagemaker-slides/CareOneX-M3-reranker-on-SageMaker.pptx` | TEAM NOTES |
| PassRole on `AC215-*` to `sagemaker.amazonaws.com` | `docs/milestone3/iam/as-built/ac215-permission-set.json:136-148` | READ IN CODE |
| `/opt/ml` paths and SM_* variables; what is uploaded | `train.py:6-9`, `:206-216` | READ IN CODE |
| `output/failure`, 1,024 characters | `train.py:357-366` | READ IN CODE |
| Exit codes 0/2/3 | `train.py:11` | READ IN CODE |
| GPU without CUDA → stop | `train.py:412-417` | READ IN CODE |
| Save best epoch as it goes; `"status": "partial"` | `train.py:505-522` | READ IN CODE |
| `pos_weight` = negatives/positives; 1,722/889 = 1.937 | `train.py:552-556`; arithmetic | READ IN CODE / MEASURED |
| 164 steps per epoch | `train.py:559`; ceil(2,611/16) | READ IN CODE / MEASURED |
| "training rows … pos_weight=… steps/epoch=… fp16=…" line format | `train.py:561-562` | READ IN CODE |
| BCE loss with `pos_weight`; eval each epoch; keep best by `eval_val_ndcg5` | `train.py:579-586` | READ IN CODE |
| `save_pretrained` + `careonex_reranker.json` | `train.py:620-628` | READ IN CODE |
| Model `cross-encoder/ms-marco-MiniLM-L6-v2`, revision, 22,714,113 parameters, Apache-2.0 | `train.py:34-36` | READ IN CODE |
| Defaults: 3 epochs, lr 2e-5, batch 16, max length 512, warmup 0.1, weight decay 0.01, seed 13, select ndcg5 | `train.py:121-133` | READ IN CODE |
| 14 metric names, `METRIC name=value` line, regex | `metrics.py:103-118` | READ IN CODE |
| Namespace `/aws/sagemaker/TrainingJobs`, dimension `TrainingJobName` | `SAGEMAKER_SETUP.md:114` | TEAM NOTES |
| NDCG formula (gain 2^g − 1, log2 discount) | `metrics.py:30-41` | READ IN CODE |
| BGE job 11-04 failed after 1,335 billed GPU s with `int64` error | `docs/milestone3/monitoring.md:126-139` | TEAM NOTES |
| 2026-11-04 jobs hold a key in their environment | `monitoring.md:141-142` | TEAM NOTES |
| TEST30: 27/30 top 5, 5/30 rank 1, curated pin 26/30, 15/30 first among source | `evaluation/gold/TEST30_BASELINE.md:21-27`, `:49-51` | TEAM NOTES |
| Reranker comparison table (none, lexical, titan, cross_encoder 18/30, 165 ms) | `TEST30_BASELINE.md:65-75` | TEAM NOTES |
| Titan changes nothing, +2.2 s; "a reranker has to read … in a way the index cannot" | `TEST30_BASELINE.md:84-86` | TEAM NOTES |
| 5 up, 1 down; "15 → 18 is a direction, not a significant result" | `TEST30_BASELINE.md:77-79`, `:92` | TEAM NOTES |
| A reranker only re-orders the 10 candidates | `TEST30_BASELINE.md:91` | TEAM NOTES |
| Pool of `max(top_k*2, 10)` | `src/retrieve/careonex_retrieve/retriever.py:316-317`, `:433` | READ IN CODE |
| Marco's 304: 267 at #1, 26 at #2–#5 | slide 2 | TEAM NOTES |
| Three options; MiniLM chosen | slide 3 | TEAM NOTES |
| Sussex ten rows; the judge's reason | slide 5 | TEAM NOTES |
| Sussex rule in the judge prompt | `evaluation/reranker_dataset_runtime.py:92-94` | READ IN CODE |
| Same LLM writes and judges; 107 assumed negatives; 30 human test questions not written | slide 6; `evaluation/RERANKER_DATASET.md` | TEAM NOTES |
| The 12-field row; only 3 reach the loss; train 3.4 MB, val 0.5 MB, code 20 KB | slide 7 | TEAM NOTES |
| Dataset: 339 chunks split 270/39/30 before questions; 304 of 309; label sources; ~$2.30 | `evaluation/RERANKER_DATASET.md` | TEAM NOTES |
| Converter: grade = 2 × label; test copied byte for byte; "exam scores are optimistic" | `evaluation/marco_reranker_dataset_to_pairs.py:1-27` | READ IN CODE |
| `TEST_FIELDS`, `strip_labels`, `check_leakage` | `src/reranker/careonex_reranker/data.py:25`, `:203`, `:217` | READ IN CODE |
| Unlabelled test channel | `launch.py:158-162` | READ IN CODE |
| Account policy guard rails: 7 types, > 14,400 s denied | `ac215-permission-set.json:190-228`; `TEAM_SETUP.md:285`, `:702`; `as-built/README.md:82-84` | READ IN CODE / TEAM NOTES |
| Proposal of 11-06: Allow, 2 types, ≤ 7,200 s | `docs/milestone3/iam/ac215-permission-set-additions.json:4-8` | READ IN CODE |
| Launcher: 2 types, 7,200 s, comment citing the proposal; 80 % rule | `launch.py:57-60`, `:68`, `:411-416`, `:574-576` | READ IN CODE |
| Simulation: allowed g5/7,200 s; explicitDeny p4d and g5/36,000 s; implicitDeny `careonex-x` | `docs/milestone3/iam/as-built/policy-simulation-2026-11-11.md:20`, `:41-43` | TEAM NOTES |
| Worst case (compute + 30 GB volume, the launcher's convention) $0.47 m5, $1.48 g4dn at 2 h; $2.97 g4dn at 4 h; $5.66 g5 at 4 h. Compute only: $0.46 / $1.47 / $2.94 / $5.63 (`SAGEMAKER_SETUP.md:58` uses these) | `launch.py:32-36`, `:424-436`; `training-run.md:17` ("worst case $1.48"); the S05 dry run's cost line; arithmetic | READ IN CODE / TEAM NOTES / MEASURED |
| Guard-rail commit by Nadir, 11-11 | `git log 8f742a8` | READ IN CODE |
| Budget `AC215-SageMaker-Monthly` $40 | `TEAM_SETUP.md:29`, `:655` | TEAM NOTES |
| Estimator constants (40 pairs/s GPU, 600 s setup); observed ≈ 178 pairs/s | `launch.py:61-67`; arithmetic | READ IN CODE / MEASURED |
| Pipeline name, processing `ml.t3.medium`, 3,600 s, 2 epochs default, P30D | `pipeline.py:47-66` | READ IN CODE |
| 10 parameters | `pipeline.py:208-221` | READ IN CODE |
| Steps and types; property reference; JsonGet; Decide's three conditions; FailStep text; no experiment config | `pipeline.py:239-320` | READ IN CODE |
| Decide rule and Approve's re-check; `approval.json` keys | `pipeline_steps.py:135-160`, `:170-188` | READ IN CODE |
| Evaluate refuses `status != complete` | `pipeline_steps.py:139-141` | READ IN CODE |
| Caching: key = arguments; `InputVersion` from ETags | `pipeline.md:145-172`; `pipeline.py:380-396` | TEAM NOTES / READ IN CODE |
| SDK request = launcher's request (differences listed) | `pipeline.md:174-201` | TEAM NOTES |
| Executions, durations, scores, FailStep message, jobs billed 325 s / 321 s, approved model 83.6 MB | `pipeline.md:250-293` | TEAM NOTES |
| Cache sources per step | `pipeline.md:295-304` | TEAM NOTES |
| Your role starts the pipeline; the execution role creates and runs the jobs | `pipeline.md:319-323` | TEAM NOTES |
| Approved model not deployed; live = launcher job's model | `pipeline.md:332-336` | TEAM NOTES |
| No Model Registry (`CreateModelPackage*` missing); no Experiments | `pipeline.md:356-358`; grep for `RegisterModel`/`ModelStep` = none | TEAM NOTES / MEASURED |
| Model folder 9 files, 91.6 MB, in `reranker/models/<job>/model/` | `training-run.md:91` | TEAM NOTES |
| `fetch --with-model` | `training-run.md:114` | TEAM NOTES |
| Base image with `EXTRAS` (installed inside the `uv sync` layers, not a layer of its own); `HF_HUB_OFFLINE=1` (E8 on screen; S14 chip only); `ENTRYPOINT`/`CMD` | `src/retrieve/Dockerfile:5-22`, `:8-15` | READ IN CODE |
| CPU-only torch wheel index on Linux | `src/retrieve/pyproject.toml:14-20`, `:33-41` | READ IN CODE (digest refs; recheck lines when scripting) |
| Deploy Dockerfile (3 instructions) | `deploy/retrieve/Dockerfile:1-6` | READ IN CODE |
| Model-only swap image | `deploy/retrieve/Dockerfile.swap-model:1-6` | READ IN CODE |
| "One image tag pins both the code and the model" | `deploy/retrieve/README.md:22-24` | TEAM NOTES |
| Swap to the SageMaker model 2026-11-12 01:25–01:36 UTC, 5 % canary, ≈ 88 MB push | `deploy/retrieve/README.md:323-337` | TEAM NOTES |
| Traceability rule; `local_files_only=True`; max length as trained | `cross_encoder_reranker.py:112-124`, `:146-147` | READ IN CODE |
| One worker thread; 1,000 ms default; `BATCH_SIZE=32`; fallback never fails `/retrieve` | `cross_encoder_reranker.py:9-12`, `:33`, `:37`, `:56-73`, `:97-109` | READ IN CODE |
| Rerank call site in `retrieve()` | `retriever.py:537-543` | READ IN CODE |
| Unset `CAREONEX_RETRIEVE_RERANK` = `none` | `src/retrieve/careonex_retrieve/rerank.py:25-29` | READ IN CODE |
| `just serve-cross-encoder` | `justfile:52-54`; `docker-compose.cross-encoder.yml:17-22` | READ IN CODE |
| `/rerank` toy: −9.19 / +5.11, `order [1, 0]`, 23 ms, laptop model | `src/retrieve/API.md:127-146` | TEAM NOTES |
| `/retrieve` example: pin with `rerank_score: null`, MLTSS chunk 3.90, `used`, 545 ms | `src/retrieve/API.md:195-243` | TEAM NOTES |
| 3.90 most likely scored by the laptop model | date arithmetic (`API.md:195` vs `deploy/retrieve/README.md:326-337`) | INFERRED |
| "On a smaller machine the clock sometimes ran out" (S15 teaser; the 2 vs 4 vCPU table itself is E8 ch.8's ponder) | `deploy/retrieve/README.md:241-248` | TEAM NOTES |
| Voice side: only `rerank_status == "used"` keeps retrieve's order; otherwise (default `baseline` mode) newest `effective_date` first; the preferred summary always first | `src/voice/careonex_voice/knowledge/retrieval.py:57-67`, `:82`, `:101`, `:145` | READ IN CODE |
| Who runs where: laptop (`launch.py`, `jobs.py`, `pipeline.py`), rented GPU (the 7 tarball files), processing jobs (`pipeline_steps.py`), retrieve (`cross_encoder_reranker.py`) | `launch.py:165-187`; `jobs.py:1-2`; `pipeline_steps.py:1-4`; MEASURED tarball members | READ IN CODE / MEASURED |
| NDCG@5 toy: source at #2 → 1/log2(3) ≈ 0.63, at #1 → 1.0; one question #1 → #2 moves a 38-question mean by ≈ 0.0097 | `metrics.py:30-41`; arithmetic | READ IN CODE / MEASURED |
| Pipeline caching on Preprocess, Train, Evaluate only; Approve always runs | `pipeline.py:257`, `:274`, `:288`, `:295-306`; `pipeline.md:147`, `:297` | READ IN CODE / TEAM NOTES |
| Train machine: `TrainInstanceType` default `ml.m5.xlarge`, enum with `ml.g4dn.xlarge` | `pipeline.py:60`, `:215-216`; `pipeline.md:259`, `:282` | READ IN CODE / TEAM NOTES |
| Launcher's 80 % rule: WARNING on a dry run; `--confirm` refuses unless `--ignore-time-estimate` | `launch.py:554-561`, `:570-576` | READ IN CODE |
| Budget alarm e-mails, stops nothing | `TEAM_SETUP.md:29`, `:654-655` | TEAM NOTES |
| M4 design rows citing this work: SageMaker (`:268`), fine-tuned MiniLM 0.937 vs 0.860 and SageMaker + W&B (`:287-288`), graceful fallback (`:300`), reranker off by default (`:197`, `:699`) | `docs/milestone4/design.md` | TEAM NOTES |
| Served model reproduces the job's scores within 6e-6 | `src/retrieve/README.md:171-172` | TEAM NOTES |
| Design doc: `just up` keeps Bedrock's order (`:388-389`); "`just up` … reranker on" (`:398`) | `docs/milestone4/design.md` | TEAM NOTES (errata) |
| Ownership: objective 1 Conny, 3 Marco | `docs/milestone3/team-tasks/README.md:19`, `:21`; `training-run.md:3` | TEAM NOTES |
| Born-on commits: `c132bdf`, `8f2e1df` (11-06, "Claude"); `4235052`, `d7ce161` (11-11, Conny); `e4b7fa1`, `36b9b0a` (11-11, Marco); `8f742a8` (11-11, Nadir) | `git log --all -- src/reranker …` | READ IN CODE; "Claude" = Conny's agent sessions INFERRED |
| 131 reranker tests collected | `uv run pytest --collect-only -q -p no:cacheprovider` in `src/reranker`, 2026-11-30 | MEASURED |
| AC215 chapter times (L2, L8, L13, L15) | video repo `videos/ac215-l0*/output/chapters.txt`, `videos/ac215-l1*/output/chapters.txt` | TEAM NOTES (video) |
| Season 1 E6's three dials; "0 of 788 passages graded" | video repo `videos/careonex-e6-measuring-search/script.md:30-33`, S06 | TEAM NOTES (video) |

---

## Errata to state (kindly, with the fix)

1. **"The IAM policy caps `MaxRuntimeInSeconds` at 7200"** (`src/reranker/README.md:217`; `SAGEMAKER_SETUP.md:55-58`;
   `.env.example:83` "the AC215 policy allows only these two"). Fix: the applied IAM guard rail denies above 14,400 s
   and outside 7 types; 7,200 s and 2 types are the launcher's own, stricter rule, inherited from the 11-06
   proposal. (S09)
2. **"A request without a time limit fails the numeric condition"** (`SAGEMAKER_SETUP.md:57`). True of the proposal's
   Allow, not of the applied Deny; moot because the API requires a stopping condition (INFERRED). Not said on screen;
   noted here for the script reviewer.
3. **Slide 10: "Ready for SageMaker; the first job waits on IAM … ~14 min (estimate)".** Fix: the job ran on 11-12;
   319 s billed. The 14 min was the launcher's estimate, built on a "deliberately low" 40 pairs/s; observed ≈ 178. (S06,
   S07)
4. **`SAGEMAKER_SETUP.md:7-9`: policies "syntax-checked but not yet applied"; `:69` "deadline 2026-11-12";
   `:105` "$20/month".** Fix: applied 11-04/11-11 (jobs ran); the budget that exists is $40 (`TEAM_SETUP.md:29`).
   One line in S09's born-on strip.
5. **"The deployed model is the pipeline-approved model"** (an easy assumption; `design.md:385-387` blurs it). Fix:
   the live service served `ac215-rr-marco1-20261112-000941` from the launcher; the approved copy was never deployed
   (`pipeline.md:332-336`). (S13)
6. **`design.md:398`: "The real app (`just up`) … with the reranker on (as in the M3 deployment)".** Fix: `just up`
   keeps Bedrock's order; the same doc says so at `:388-389`. (S15)
7. **`src/retrieve/API.md:4`: "reranked by the fine-tuned MiniLM cross-encoder"** and its "Status, 2026-11-11: draft"
   banner describe the deleted M3 service. Fix: true of the M3 deployment only (E8, E12 own the cloud URL errata).
   One line in S15, no card.
8. **Season plan's "the fourth dial".** Season 1 E6 drew reranking as the third, "ordering" dial. Say "the ordering
   dial". (S02)
9. **CI's "132 tests, 8 slow training tests skipped"** (season C2). Today 131 collected; 7 SDK skips + 1 module skip.
   Only if a count appears on screen. (exercise 5)

---

## Costs and teardown

- **This episode costs nothing to watch along with.** Exercises 1–6 are offline (PyPI and Hugging Face downloads
  only). Exercises 7–8 and captures A4, A5 (and the optional A4b, A4c, A5b) are read-only describes and lists: no
  charge (INFERRED from AWS pricing).
- **Never** in this episode: `just rerank launch … --confirm` (rents the team's single g4dn quota; ≈ $0.07 for a
  marco1 run, worst case $1.48), `just rerank pipeline start --confirm` (≈ $0.16 CPU default, worst case $0.62,
  `pipeline.md:125-129`), `just rerank stop` on someone else's job.
- GOLD coins on screen: the training job's stopwatch ($0.065; both jobs $0.13); worst-case tags ($1.48 / $2.97, compute + volume); the
  pipeline's GPU Train job (321 s ≈ $0.07) and its CPU check job (325 s ≈ $0.02); processing steps (cents); 14 custom
  CloudWatch metrics per job (free tier 10, then $0.30/metric-month prorated: cents, `src/reranker/README.md:215-216`);
  the dataset generation with Nova Pro (≈ $2.30, `RERANKER_DATASET.md`). What still bills today, quietly: S3 objects
  under `reranker/` (cents), the never-expiring `/aws/sagemaker/TrainingJobs` log group (tiny), ECR images (E8). The
  pipeline definition itself is free (INFERRED). E10 owns the full bill.

## Things never to do (on screen)

Series rules (`SEASON2.md` "Never on screen", `AGENTS.md`) plus, for this episode:
- **No 12-digit number of any kind**, including AWS's own public DLC registry account in `launch.py:42` and
  `.env.example:86`: write `<AWS_DLC_ACCOUNT>`. Long decimals (16-digit scores in the FailStep message and in
  `API.md`) are shown rounded to 2–4 decimals, so nothing on screen even looks like an account number.
- **Never show `docs/milestone3/training-run.md:24`** or `:126` (the W&B entity is a personal account name) or any
  W&B URL; the W&B project appears only as `careonex-reranker` with `<WANDB_ENTITY>`.
- Bucket names only as `ac215-program-kb-<TEAM_ACCOUNT_ID>`; role ARNs only with `<TEAM_ACCOUNT_ID>`; no execution or
  job ARNs at all (names and display names are fine).
- **Never show or run `describe-training-job` without `--query`**, and never a job's `Environment` or
  `HyperParameters` from AWS (older jobs hold a key; hyperparameters carry the bucket). The request body on screen
  comes from the offline dry run, with placeholders.
- No SageMaker, CloudWatch or W&B console screenshot; every console view is a schematic `illustration`. No AWS, W&B,
  Hugging Face or CareOneX logos.
- No `knowledge_base_id` value (`<KB_ID>`), no deployed hostname (`<SERVICE_URL>`), no `x-api-key` value.
- Do not read hashes aloud (`da91e43b0827`, sha256 values); show them truncated.
- Never imply Conny wrote the pipeline (Marco) or the guard rails (Nadir). The trainer and launcher are "built under
  your objective" (commits "Claude", INFERRED her agent sessions); the converter and the retrieve cross-encoder mode
  are hers by name.
- The Sussex phone numbers are public office numbers from a state guide; show them as in slide 5, never a caller's
  number or any intake data.

## Notes for script and scene authors

- Speak `ml.g4dn.xlarge` as "a G four D N extra large"; `/opt/ml` as "opt M L"; `CreateTrainingJob` as "create
  training job"; `MaxRuntimeInSeconds` as "the max runtime"; `pos_weight` as "positive weight"; NDCG@5 as "N D C G at
  five"; `HF_HUB_OFFLINE` as "Hugging Face offline". Never read ARNs, URIs or hashes aloud.
- Numbers in words in SAY, digits on screen (STYLE_GUIDE). "0.9372" spoken "zero point nine three seven"; "−9.19"
  spoken "minus nine"; "$0.065" spoken "about six and a half cents".
- Keep the kitchen metaphor consistent: **image = kitchen, tarball = recipe card, channels = groceries, model =
  cake, `/opt/ml` = the hotel room's drawers, billing = a stopwatch, the pipeline = a recipe card the kitchen follows
  every time, the gate = a taster who can refuse the dish.** Do not mix in a second metaphor for the same object.
- The request body walk (S05) must not become a list read aloud: the narration groups fields into "who, what kitchen,
  what recipe, what groceries, what oven and timer, where the cake goes, how we watch". The PINK box carries the rest.
- Reuse: V-E `FencedBuilding` (E5) for the PassRole beat; V-G `LayerStack` (E6) for the bake; V-J `CostMeters`
  stopwatch for billing; hand `ModelConveyor`'s exit to E8's V-H `ImageConveyor` (same belt, same slab colours).
  `PrintToGraph` is the template for E10's V-K `EMFFunnel`: build both from one helper.
- Keep one `live:` block in `video.yaml` for: A4 (billing window, transitions, final metrics), A5 (executions), and
  whether `reranker/models/approved/` has been deployed since (it hadn't at `b75a300`). Refresh before the final
  render.

## Open questions

1. **Authorship phrasing.** M3 objective 1 is Conny's by the plan; the trainer/launcher commits are "Claude". Is
   "built under your objective, in your agent sessions" right, and did Conny run `launch --confirm` for Job 2 herself
   (the digest asks the same)? If yes, S01 can say "you pressed the button".
2. **Captures.** Will Conny run A4 and A5 (free, read-only)? Without A4 the billing window and the log lines stay
   INFERRED / `illustration`.
3. **The graded model's test-set result.** No doc records the 232-question exam report for
   `ac215-rr-marco1-20261112-000941` (`training-run.md:53-54`). Running `just reval report … --scores` needs the job's
   `scores.test.jsonl` (downloaded with `fetch`, AWS read) and the exam labels on the laptop. Ask the team whether to
   run it before the video, so S16's caveat 3 can be replaced by a number.
4. **The Sussex example on screen.** It shows real public office phone numbers from a state guide (slide 5). Keep, or
   blur the digits?
5. **Ponder density.** Now five timed (P3, the S09 worst-case arithmetic, was promoted to honour the season
   scorecard) + nine quick checks. Keep five, or demote P3 back to a quick check if the timing runs long?
6. **The "laptop-trained twin" wording** for the `/rerank` and `/retrieve` examples. Acceptable, or should S15 wait
   for a fresh `/rerank` capture with the SageMaker model (needs `just serve-cross-encoder` with the downloaded folder,
   an AWS read)?
7. **Should E7 mention the pipeline's processing image (4.6 GB) as a "next step"** (`pipeline.md:349-350`)? This brief
   leaves it out to protect the word budget.
8. **Season plan follow-ups (outside this brief).** `SEASON2.md` still frames E7's gap as "rank 1 for only 5" (outcome
   1) and calls reranking "the fourth dial" (E7 "Builds on", and the season-1 table row for E6); this brief uses
   "first among source passages 15 of 30" and "the ordering dial" (conflict table). Its E7 ch.7 row also still says
   "$2.94 vs $1.47" (compute only). E8 ch.2 now owns the deploy Dockerfile walk, `HF_HUB_OFFLINE` and "why bake"
   (E7's old q10), and E8 ch.8 picks up E7's "two meanings of serverless" card. Whoever owns `SEASON2.md` should
   apply these, and check E0's and E2's "see E7" chips use the same wording.
