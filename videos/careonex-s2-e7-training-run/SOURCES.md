# E7 · One training run: sources

Every on-screen fact in this episode, with what it rests on and its evidence tag. Copied from the
SOURCES table in `BRIEF.md` (the fact-checked plan). All repository paths are in CareOneX at
**`milestone4` @ `b75a300`** (2026-11-28) unless marked "(video)" (the Explainer_Videos repository).

Tags: **READ IN CODE** (a committed file says so), **TEAM NOTES** (the team's runbook, docs or slides say so),
**MEASURED** (git, the launcher's offline dry run, `pytest --collect-only` or arithmetic, run offline on
2026-11-30, no AWS client), **INFERRED** (our reading or general AWS behaviour, not verified against our account).

No live AWS capture was run for this episode (BRIEF "Needs a live capture", A4 / A5). So on screen:

- the billing window (Pending free, billing from Starting to the end of Uploading) carries an **INFERRED · A4** tag;
- the training-log lines and CloudWatch points are drawn **ILLUSTRATION** panels built from `train.py` /
  `metrics.py` formats and the values in `training-run.md`;
- the pipeline executions list (S11, S12) comes from `docs/milestone3/pipeline.md`, not from `list-pipeline-executions`.

Masked everywhere: the account id (`<TEAM_ACCOUNT_ID>`), AWS's public DLC registry account (`<AWS_DLC_ACCOUNT>`),
the Knowledge Base id (`<KB_ID>`), the deployed hostname (`<SERVICE_URL>`), the W&B entity (`<WANDB_ENTITY>`),
the GitHub owner (`<owner>/AC215_CareOneX`). No job or execution ARNs are shown.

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
| 304 questions = 266 train + 38 val (S04, fixed 2026-12-01): the training label sources 2,238 `llm_judged` + 266 `source_verified` + 107 `assumed_negative` sum to the 2,611 training pairs, one source-verified pair per training question; 304 − 38 = 266 | `evaluation/RERANKER_DATASET.md`; `training-run.md:21` | MEASURED (arithmetic) |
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

## Errata stated in the episode

Condensed from the brief's "Errata to state":

1. The IAM guard rail denies above 14,400 s and outside 7 instance types; 7,200 s and 2 types are the
   launcher's own stricter rule (from the 11-06 proposal), not the policy's (S09).
2. Slide 10's "first job waits on IAM, ~14 min": the job ran on 11-12 with 319 s billed; 14 min was the
   launcher's deliberately pessimistic estimate (40 pairs/s vs ≈ 178 observed) (S06, S07).
3. `SAGEMAKER_SETUP.md`'s "not yet applied" and "$20/month": the policies were applied and the budget is $40 (S09).
4. "The deployed model is the pipeline-approved model": the live service served the launcher job's model;
   the approved copy was never deployed (S13).
5. `design.md:398` "`just up` … with the reranker on": `just up` keeps Bedrock's order (S15).
6. Reranking is the "ordering dial" of season 1 E6, not a "fourth dial" (S02).
