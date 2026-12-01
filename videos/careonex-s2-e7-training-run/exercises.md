# E7 · One training run: exercises and answers

The S16 "Test yourself" card points here. Answers first, then hands-on exercises.
Facts and sources: `SOURCES.md`. Repository paths are in CareOneX at `milestone4` @ `b75a300`.

## Test yourself: answers

1. **Of the 319 billed seconds, how many were learning?** About 44 s: the three epochs. Our script ran about 86 s
   in all (baselines, test scoring and saving took the rest). Most of the bill, about 223 s, was the machine starting
   and pulling the 9.9 GB AWS PyTorch image (Starting + Downloading). Pending (about 3.5 min) was not billed
   (INFERRED until capture A4).
2. **What does a cross-encoder do that Titan search cannot?** It reads the question and the passage together, in one
   forward pass, so question words can look at passage words, and it outputs one relevance number. The index embeds
   each side separately and compares the two vectors by angle. Re-scoring with Titan is the same separate reading the
   index already did, so it gives the same order (27/30 in the top 5, 5/30 at rank 1, identical to no reranker, and
   2.2 s slower).
3. **Four fields of the `CreateTrainingJob` body:** `TrainingJobName` (the order slip, `ac215-rr-<run>-<time>`),
   `RoleArn` (the hat the job wears to read S3, pull the image and write logs), `AlgorithmSpecification.TrainingImage`
   (the kitchen: AWS's PyTorch container), `InputDataConfig` (the three channels: train, val, test),
   `ResourceConfig` (one `ml.g4dn.xlarge`, 30 GB volume), `StoppingCondition` (the 7,200 s cap),
   `OutputDataConfig` (where the tarballs go), `HyperParameters`, `Environment`, `Tags`. A key must never be in
   `Environment` or `HyperParameters`: both are shown in plain text by `DescribeTrainingJob` to anyone allowed to
   describe the job.
4. **The `/opt/ml` drawers.** SageMaker fills `input/data/train`, `input/data/val`, `input/data/test` (from S3) and
   `code/` (the unpacked recipe). Our script writes `model/` (9 files), `output/data/` (metrics, scores, the offline
   W&B run) and, on a failure, `output/failure`. SageMaker ships `model/` as `model.tar.gz` and `output/data/` as
   `output.tar.gz` back to S3. A message written to `output/failure` (the first 1,024 characters) becomes the job's
   failure reason.
5. **Two fences.** Inner fence: our launcher (from the team's 11-06 proposal), 2 types (`ml.m5.xlarge`,
   `ml.g4dn.xlarge`), at most 7,200 s; worst case for one g4dn job ≈ $1.48 (compute + 30 GB volume). Outer fence: the
   account policy (Nadir, 11-11), 7 types, Deny above 14,400 s; worst case for one g4dn job ≈ $2.97.
6. **Pipeline.** `wiring-check` was a deliberately starved CPU run (`ml.m5.xlarge`, 1 epoch, 256 tokens): the
   fine-tuned model scored NDCG@5 0.8832, 0.0016 below the untrained MiniLM (0.8848), so the gate's rule
   "beat both baselines" failed it. Good: the gate refused a model that had not earned it. `full-gpu-rerun` changed
   nothing (same arguments, same input files by ETag), so Preprocess, Train and Evaluate were cache hits of about
   1 s each and no GPU was rented: 2 min 40 s instead of 11.5 min.
7. **Is the live model the approved one?** No. The live service served the launcher job's model
   (`ac215-rr-marco1-20261112-000941`); the pipeline's approved copy (same validation score, 0.9372) was never
   deployed, and there is no Model Registry entry. `just up` keeps Bedrock's order: `CAREONEX_RETRIEVE_RERANK` is
   unset, the rerank mode is `none`, and replies say `"rerank_status": "not_requested"`. The reranker runs locally
   only with `just serve-cross-encoder <model folder>`.

## Exercises (on your laptop, exact commands)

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
7. **(AWS, read-only, free) The graded job's real lifecycle**: capture A4 (see `BRIEF.md`, "Needs a live capture"). Compare
   `BillableTimeInSeconds` with the `SecondaryStatusTransitions` times: does billing start at Starting or at
   Downloading? Does Pending count?
8. **(AWS, read-only, free) The pipeline's history**: capture A5 (see `BRIEF.md`, "Needs a live capture"). Find `wiring-check`, `full-gpu` and
   `full-gpu-rerun`, their statuses, and the two durations (14 min vs 2 min 40 s).

**Never as an exercise:** `just rerank launch … --confirm` (rents the team's single g4dn quota; ≈ $0.07–0.10 for a
marco1-sized run, and it writes to the shared bucket); `just rerank pipeline start --confirm`; anything that prints a
job's `Environment` or `HyperParameters` (older jobs hold a key; the hyperparameters carry the bucket name).

**Cleanup:** `rm -rf /tmp/e7`.
