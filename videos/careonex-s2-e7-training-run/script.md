# CareOneX S2 E7 · One training run — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`, section "E7"). Watch after S2 E4, E5 and E6.
Plan and every fact: `BRIEF.md` (this folder; binding, including its conflict table). Evidence per on-screen fact:
`SOURCES.md`.

Audience: Conny first (knows RAG deeply: retrieve asks Bedrock for candidates and hands the voice model the top 5;
has seen a managed tuning job, W&B, a code tarball and SageMaker in the AC215 lectures; from S2 E5 the badge, the
hats, PassRole, "a Deny beats every Allow"; from S2 E6 images and layers), then any teammate who knows Python and
RAG. Goal: after E7 she can say why we trained a reranker, describe the data and the clean exam, read the one
`CreateTrainingJob` body, draw the `/opt/ml` drawers and the billed lifecycle, explain print-to-graph and W&B
offline-then-sync, name the two fences, read the pipeline DAG and its gate, and follow the model from S3 into one
live lookup and on to Nova.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as subtitles (Chinese above,
English below). Repo facts at CareOneX `milestone4` @ `b75a300` (2026-11-28); MEASURED = offline on 2026-11-30
(`pytest --collect-only`, the launcher's dry run on `tests/export_fixture.py`'s toy export, tarball size,
arithmetic), no AWS client.

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE) · ILLUSTRATION.
Colours (BRIEF "Colours"): our code BLUE (the reranker LIBRARY lighter BLUE inside the BLUE `retrieve` container) ·
AWS managed ORANGE (tag AWS) · AWS's PyTorch image an ORANGE crate "9.9 GB" · our code tarball a BLUE card
"20,542 bytes" · stored data GREEN (rows, channels, `model.tar.gz`, S3 prefixes) · the rented `ml.g4dn.xlarge` an
ORANGE dashed outline with a T4 chip · labels WHITE ✓ / RED ✗ · question YELLOW, passages WHITE cards · money GOLD ·
request arrows, S3 URIs, property references PINK · identity WHITE (badge, hat, padlock) · account fence ORANGE
dashed ring, launcher fence BLUE solid ring · W&B a WHITE outline cloud "not AWS" · gate WHITE ✓ / RED ✗ · cached
step greyed with a WHITE "cached · 1 s" badge · stale docs, the leak, refusals RED · INFERRED PURPLE · on the ribbon
only: Junyi `#9FB4FF`, Marco TEAL, Nadir GOLD, Caroline PINK, "Claude" WHITE dashed. Never TEAL outside Marco's lane.

Metaphor (fixed for the whole episode): image = kitchen, tarball = recipe card, channels = groceries, model = cake,
`/opt/ml` = a hotel room's drawers, billing = a stopwatch, the pipeline = a recipe the kitchen follows every time,
the gate = a taster who can refuse the dish.

Conventions (as in S2 E3 and E6):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps, subtitle cues and the
  Chinese alignment). No backticks, symbols or parentheses in SAY.
- Spoken forms: `ml.g4dn.xlarge` "a G four D N extra large" or "the G four D N"; `/opt/ml` "opt M L";
  `CreateTrainingJob` "create training job"; NDCG@5 "N D C G at five"; Hit@1 "hit at one"; `pos_weight` "positive
  weight"; W&B "Weights and Biases", then "W and B"; `--confirm` "dash dash confirm"; `just serve-cross-encoder`
  "just serve cross encoder"; M L T S S; C I. Hashes, ARNs, URIs and account numbers are never read; numbers in words
  in SAY, digits on screen.
- Authorship (BRIEF "Framing"): "you" / "your" only for the converter (`4235052`) and the objective; Marco built the
  dataset and the pipeline; Nadir the account guard rails. Never imply Conny wrote the pipeline or the policy.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Five in the video.
- Quick checks: the question card appears with the SAY that asks it ("Quick check."); the answer card replaces it at
  the anchor word of the answer ("No.", "Because", "So", "Through", "The execution", "Train and", "Ask"). No timer.
- Journey tracker at the top (8 hops): `labelled pairs · one request · rented GPU · /opt/ml drawers · model in S3 ·
  the gate · a Docker layer · a live lookup → Nova`. Part 1 lights hops 1–5, Part 2 re-lights 5 and walks 6–8. Not
  on S01's first block, the ponder cards or S16's test-yourself card.
- Placeholders, never real values: `<TEAM_ACCOUNT_ID>`, `<AWS_DLC_ACCOUNT>`, `<WANDB_ENTITY>`, `<KB_ID>`,
  `<SERVICE_URL>`. No 12-digit number of any kind; long scores rounded to 2–4 decimals.

Parts: **Part 1 · The job** = S01–S08; **Part 2 · The gate and the way into a call** = S09–S16.

Trims taken from the brief's list (one idea per beat; length near the brief): S02's two one-line captions stay on
screen only (one spoken sentence for the dial); S07's BGE failure panel is one sentence; S06's 11-04 smoke flashback
is two sentences; S12's "what is not in the key" column is on screen only; S15's `/rerank` toy is kept short.

---

## S01 · 319 seconds, 44 of them learning — `s01_hook.py` · `TrainingTimelineHook`

SHOW: Black frame. A GOLD stopwatch counts 0 → **319 s**; a GOLD price tag counts $0.000 → **$0.065** with the
arithmetic under it `319 × $0.736 / 3600 = $0.0652` (MEASURED). A small GREY line: "one `ml.g4dn.xlarge` · 1 NVIDIA
T4 · 4 vCPU · 16 GiB · $0.736/h". Calendar ribbon at the bottom, cursor on 11-12; stamp **M3 · objective 1**. Tags
TEAM NOTES (`training-run.md:13-17`), MEASURED.
SAY: On November twelfth, just after midnight U T C, our team rented one GPU on AWS. The bill came back as three hundred and nineteen seconds. At about seventy-four cents an hour, that is roughly six and a half cents.

SHOW: The V-N `TrainingTimeline` draws itself left to right on a time axis 00:09:45 → 00:18:45 UTC: Pending (GREY
hatched, "waiting for a free machine · free", PURPLE "INFERRED · A4"), Starting + Downloading (ORANGE, sub-labels
"boot" and "pull 9.9 GB"), Training (BLUE), Uploading (GREEN, thin). The stopwatch starts only when Pending ends.
TEAM NOTES (`training-run.md:28-33`).
SAY: Here is what those minutes looked like. First, three and a half minutes of waiting for a free machine, which as far as we can tell costs nothing. Then almost four minutes of starting the machine and downloading. Then about a minute and a half of training, and a few seconds of uploading.

SHOW: Inside the BLUE Training segment a thin bright sliver lights: "3 passes over the data · 44 s"; the dimmer
remainder reads "baselines, test scoring, saving · 42 s". Card (YELLOW border): *"We paid for 319 seconds of a GPU.
The model learned for 44 of them. What were we paying for?"*
SAY: And inside that minute and a half, the part where the model actually learned, three passes over the training data, took forty-four seconds. We paid for three hundred and nineteen seconds of a GPU, and the model learned for forty-four of them. So what were we paying for?

SHOW: The card shrinks to the corner. The journey tracker draws its eight hops at the top, each lighting briefly in
turn: labelled pairs → one request → rented GPU → `/opt/ml` drawers → model in S3 → the gate → a Docker layer → a
live lookup → Nova. The ribbon shows 11-04 (first smoke job) → 11-06 (trainer) → 11-11 (dataset, pipeline, guard
rails, Job 1) → 11-12 (Job 2, model live).
SAY: To answer that, we will follow this one training run all the way. From a table of labelled pairs to a single request, a rented GPU, a cabinet of drawers, and a model in S3. Then a pipeline whose gate once said no. And finally a Docker layer that answers a live lookup within one second, on its way to the voice model.

---

## S02 · Why train anything? Ranking is the gap — `s02_gap.py` · `RankingGap`

SHOW: E4's `/retrieve` funnel in miniature (chip "see E4"): a YELLOW question → ORANGE Bedrock returns **10**
candidates → filters → the curated summary pinned on top → **5** passages to the BLUE voice agent → Nova. READ IN
CODE (`retriever.py:433`, `max(top_k*2, 10)`).
SAY: Start with why we trained anything at all. When a caller asks a question, retrieve asks Bedrock for ten candidate passages and hands the voice model the best five. Episode four showed that funnel.

SHOW: A TEST30 scoreboard builds (TEAM NOTES, `TEST30_BASELINE.md:21-27`): "30 human-written caller questions";
"answer in the 5 Nova receives: **27/30**" (GREEN); "answer at rank 1: **5/30**" — a WHITE note slides over it: "the
curated summary holds rank 1 in 26/30, by design"; the camera moves to the fairer row "answer first among source
passages: **15/30**". Caption: *"Retrieval mostly finds the answer; ranking is the gap."*
SAY: Caroline wrote thirty caller questions by hand, and the team checked where each answer landed. In twenty-seven of thirty, the answer was somewhere in the five passages the voice model receives. Rank one looks bad, only five of thirty, but rank one is held by our reviewed summary on purpose. The fair question is whether the answer came first among the source passages. That happened in only fifteen of thirty. Retrieval mostly finds the answer. Ranking is the gap.

SHOW: A small side panel (slide 2, TEAM NOTES): Marco's 304 LLM-written questions, only "**26 at #2–#5**: the ones a
reranker can fix", with "questions written from the passage are easy to find; real callers are not". Then two
one-line captions, no panels: "season 1 E6's ordering dial: 0 of 788 passages graded → now thousands of labelled
pairs" and "options: Cohere Rerank on Bedrock · an LLM as reranker · **a small cross-encoder we fine-tune ✓**". A
chip: "M3 objective 1: one serverless training run, tracked and reproducible" (`team-tasks/README.md:19`).
SAY: Order matters, because the voice model reads the first passage first. A reranker is a second reader: it re-reads Bedrock's ten candidates and puts them in a better order. In season one, the ordering dial had not a single graded passage. Now Marco had labelled thousands of pairs. So we chose a small model we could train on our own labels and run inside our own service. It was also the course's ask for Milestone three: one serverless training run, tracked and repeatable.

SHOW: Quick check q1 card: *"Can a reranker rescue an answer Bedrock never returned?"* → answer card "No. It only
re-orders the ten candidates. TEST30's two true misses stay misses." (`TEST30_BASELINE.md:91`).
SAY: Quick check. Can a reranker rescue an answer Bedrock never returned? No. It only re-orders the ten candidates, so a true miss stays a miss.

---

## S03 · A second reader — `s03_readers.py` · `TwoReaders`

SHOW: `TwoReaders`, left panel "the index (bi-encoder)": the YELLOW question and a WHITE passage each walk into a
separate ORANGE "Titan v2" box and come out as arrows (vectors) in a small 2-D plane; a protractor measures the
angle between them ("cosine").
SAY: Why a second reader? Bedrock's index already reads every passage, but it reads them separately. Titan turns the question and each passage into a fingerprint, a vector, one at a time, and then compares them by angle. That is fast, because the passages were fingerprinted in advance. But the question and the passage never meet.

SHOW: Right panel "the reranker (cross-encoder)": question and passage glue into one strip `[CLS] question [SEP]
passage [SEP]`, which passes up through 6 stacked BLUE slabs; in every slab thin lines cross between question words
and passage words ("reads them together"); one number pops out at the top: "a logit".
SAY: A cross-encoder reads them together. The question and one passage are glued into a single input and pass through six layers, and in every layer, words of the question look at words of the passage. Out comes one number: how well this passage answers this question. It is like interviewing two people in the same room, instead of comparing their CVs.

SHOW: A WHITE card: `cross-encoder/ms-marco-MiniLM-L6-v2` · revision `233902d2…` · 22,714,113 parameters ·
Apache-2.0 · pre-trained on MS MARCO (Bing questions) (READ IN CODE, `train.py:34-36`). A cost note: "one forward
pass per pair → only for a short list (10)". Course chip: AC215 L8 01:43 "Three dials: prompt, context, weights".
SAY: That is slower, one full pass through the model for every pair, so it only reads the shortlist of ten. And we did not start from scratch. We took a small public model, about twenty-three million parameters, already trained on a million Bing search questions, and taught it our documents. That is the course's weights dial, turned on a very small model.

SHOW: A third panel, "Titan again": the 10 candidates re-scored with Titan; the ranking bars do not move at all; a
stamp "same reader, same order · +2.2 s" (TEAM NOTES, `TEST30_BASELINE.md:69`, `:84-86`).
SAY: Before training anything, the team tried the cheap idea: re-score the ten candidates with Titan embeddings. On the thirty caller questions, nothing moved. The same answers in the top five, the same five at rank one, and two seconds slower. Why?

PONDER(8 s, "Why does re-scoring with Titan embeddings\nchange nothing?")

SHOW: Answer card: "The index already reads with Titan. A reranker must read differently." Under it the TEST30 row:
"titan: 27/30 in the top 5 · 5/30 at rank 1 · identical to no reranker · +2.2 s".
SAY: Because the index already reads with Titan. Asking the same reader again gives the same order. A reranker has to read differently from the index, or it just agrees with it.

---

## S04 · The data, and keeping the exam clean — `s04_data.py` · `TenRows`

SHOW: `TenRows`. Born-on chip "Marco · dataset builder · `e4b7fa1` · 11-11"; "generator and judge:
`amazon.nova-pro-v1:0`"; RED small print "same model writes and judges — open item". The YELLOW question "What is the
phone number for Sussex County Division of Social Services?" Ten WHITE cards drop in Bedrock's order. #1 "Sussex
County Division of **Senior** Services … Phone …" gets a RED ✗ and a speech bubble with Nova Pro's reason ("… Division
of Senior Services, not Division of Social Services"); #2 "Sussex County Division of **Social** Services …
973-383-3600" gets a WHITE ✓ "source, verified"; #3–#10 RED ✗ (slide 5; `reranker_dataset_runtime.py:93`).
SAY: To teach the model, we need labels, and Marco built the dataset. Nova Pro wrote questions from our documents, and for each question Bedrock returned ten candidates. Take this one: what is the phone number for Sussex County Division of Social Services? The first candidate looks perfect, the right county and a phone number. But it is the Division of Senior Services, a different office, and Nova Pro, acting as judge, marks it wrong. The second candidate is the passage the question was written from, and it is right.

SHOW: The cards flatten into ten rows `(question, passage, 0|1)`. One row expands into the 12-field JSON `RowCard`
(`"qid": "train-40dddef6b305349c-001"`, `"pool_rank": 2`, `"label_source": "marco:source_verified"`, …); 9 of the 12
keys fade to GREY while `query`, `passage`, `label` stay lit: "only these three reach the loss" (slide 7).
SAY: Each candidate becomes a row: this question, this passage, yes or no. The near miss is the most valuable row of all, because it teaches exactly the difference that matters. A row has twelve fields, but only three reach the training: the question, the passage and the label. The rest are for checks and tracing.

SHOW: Counts board (TEAM NOTES, `training-run.md:21`): **304 questions (266 train · 38 val) · 2,611 training pairs (889 ✓ / 1,722 ✗) ·
371 validation pairs from 38 questions · 2,471 unlabelled test pairs from 232 questions**. A small balance scale:
1,722 vs 889 → `pos_weight = 1,722 / 889 = 1.94` "each right example counts about twice" (`train.py:552-556`;
MEASURED 1.937). Born-on chip in Conny's colour: "Conny · `4235052` · 11-11 · Marco's rows → the trainer's 12
fields".
SAY: In all, there were three hundred and four questions: two hundred and sixty-six of them became two thousand six hundred and eleven training pairs, and only eight hundred and eighty-nine of those pairs are right answers. So each right example counts about twice, a positive weight of one point nine four. Otherwise the model could score well by saying no to everything. Three hundred and seventy-one more pairs, from the other thirty-eight questions, are kept for validation. Your converter turned Marco's rows into the trainer's twelve fields.

SHOW: `SplitWall`: three bins `train · val · test`. Marco's 339 source chunks are split **first** (270 / 39 / 30) by a
wall that drops before any question appears; then questions grow out of each chunk inside its bin; pair counters
under the bins (`RERANKER_DATASET.md`, seed 215; `data.py:217` `check_leakage`).
SAY: Now the most important rule: never let the model see the exam before the exam. Marco split the three hundred and thirty-nine source passages first, before any question existed. The questions were then written inside each bin, so a question about a training passage can never land in validation.

SHOW: Marco's test bin greys out: "Marco's test split · not collected yet". A separate GREEN box slides in: "**the
exam** · 232 human-written questions · 2,471 pairs"; scissors cut off its label column before an arrow carries it to
"AWS"; a padlock stays on the GREY laptop: "labels never leave" (`data.py:25` `TEST_FIELDS`, `:203` `strip_labels`;
`launch.py:158-162`).
SAY: The test set is different again. Marco's own test split is still empty, so the exam is two hundred and thirty-two questions written by people. Before they go to AWS, the label column is cut off, so nothing inside the job can peek. The answers stay on the laptop, and test scores are computed there.

SHOW: Quick check q2 card: *"Why split the 339 chunks before writing any question?"* → answer card "So no question
about a training passage reaches validation: no grading on what the model has already seen (leakage)."
SAY: Quick check. Why split the passages before writing any question? So no question about a training passage can end up in validation. Otherwise the model is graded on what it has already seen.

SHOW: The scoring toy. The Sussex ten rows again as a ranking: the source at #2 → "NDCG@5 = 1 / log2(3) ≈ **0.63**";
it slides to #1 → "**1.0**"; a WHITE tick on the top card: "Hit@1 = was the first passage useful? (yes = 1)".
Caption: "the scores you will see are these, averaged over the 38 validation questions" (`metrics.py:21-41`;
MEASURED arithmetic).
SAY: One last thing before any score appears: how a score is made. N D C G at five rewards putting the useful passage high. With the right passage at rank two, it scores zero point six three. Move it to rank one, and it scores a perfect one. Hit at one only asks whether the first passage was useful. Every score you will see is one of these, averaged over the thirty-eight validation questions.

---

## S05 · One request rents a kitchen — `s05_request.py` · `RequestBody`

SHOW: A three-column "who runs where" card (BLUE boxes), the map of `src/reranker/careonex_reranker/`: **on your
laptop** `launch.py` (builds and sends the request), `jobs.py` (status, logs, fetch, `wandb sync`), `pipeline.py`
(defines and starts the pipeline, S10); **inside the rented GPU** exactly the 7 files of the code tarball
(`sagemaker_entry.py` → `train.py`, `data.py`, `metrics.py`, `wandb_setup.py`, `__init__.py`, `requirements.txt`);
**inside retrieve** `src/retrieve/careonex_retrieve/cross_encoder_reranker.py` (S15). The card shrinks to a corner
chip.
SAY: Now the run itself, and first a map of the code. Three files run on your laptop: the launcher, which builds and sends the request, a helper that follows the job, and the pipeline, for later. Seven small files travel to the rented GPU, and they are exactly the code that runs there. And one file runs inside retrieve, to serve the model.

SHOW: A GREY terminal types `just rerank launch --eval-run marco1 --instance-type ml.g4dn.xlarge`; the dry run's
output scrolls (MEASURED toy run, tag "extra · built offline, not sent"; the job name re-labelled
`ac215-rr-marco1-20261112-000941` with a dashed underline "as in the graded job"). The `RequestBody` JSON panel
(abridged, real keys; BRIEF S05) appears on the left; an empty kitchen outline on the right. Course chip: AC215 L13
09:20 "Rent the machine, not the server".
SAY: Training on SageMaker is not a server we log into. It is one API call, create training job, and its body is a complete order. Here is the launcher building one, for a G four D N extra large.

SHOW: The PINK box walks the JSON while the kitchen builds: `TrainingJobName` = the order slip; `RoleArn` (with
`<TEAM_ACCOUNT_ID>`) = a WHITE hat; `TrainingImage` (`<AWS_DLC_ACCOUNT>…/pytorch:2.14.0-cu133-amzn2023-sagemaker`) =
the ORANGE 9.9 GB crate; `HyperParameters` (`epochs 3 · lr 2e-05 · batch-size 16 · max-length 512 · …` "25 in all",
including `sagemaker_program` and `sagemaker_submit_directory` → `sourcedir.tar.gz`) = margin notes on the BLUE recipe
card; `InputDataConfig` = three GREEN crates `train`, `val`, `test`; `ResourceConfig` = the oven (one T4) and a
30 GB counter; `StoppingCondition` `7200` = a kitchen timer at 2:00:00; `OutputDataConfig` = the S3 shelf;
`MetricDefinitions` = 14 small funnels on the wall; `Environment` (`WANDB_MODE offline`, …) = a sticky board with a
RED ✗ where a key would go; `Tags` = four labels on the door. READ IN CODE (`launch.py:301-323`); MEASURED.
SAY: Read it like a kitchen order. Who: a job name, and a role, the hat the job will wear. Which kitchen: AWS's own PyTorch image. Which recipe: our code, plus about two dozen settings. Which groceries: three S3 folders, called channels, for training, validation and test. Which oven, and for how long at most: one T4 GPU, a thirty gigabyte counter, and a two-hour timer. Where to put the cake: a folder in S3. And how we watch: fourteen patterns for reading progress out of the log, a few settings with no key among them, and four tags.

SHOW: The bottom of the dry-run output (MEASURED; toy numbers GREY, layout real): `uploads: … sourcedir.tar.gz
(20,542 bytes) …` · `cost: ml.g4dn.xlarge at $0.736/h on demand; worst case $1.48 if it runs the full 2.0 h
(MaxRuntimeInSeconds 7200)` · `dry run: nothing uploaded, no job created. Add --confirm to upload and start the job.`
A side callout on `da91e43b0827` in the S3 keys: "a hash of the data and the code: same inputs → same S3 keys"
(`launch.py:190-202`).
SAY: Notice the folder names. They carry a fingerprint of the data and the code, so the same inputs always land at the same address. And notice the last lines. The launcher prints the uploads and a worst-case price, and then it stops. Nothing is uploaded, and no job is created.

SHOW: Quick check q3 card: *"Why does the launcher print the whole request and then stop?"* → answer card "So a typo
fails on your laptop, before anything is uploaded or billed. `--confirm` is a deliberate second step."
SAY: Quick check. Why print the whole request and then stop? Because every value in it can be read later by anyone allowed to describe the job, and a typo should fail on your laptop, before anything is uploaded or billed. Only dash dash confirm sends it.

---

## S06 · AWS's kitchen, our recipe — `s06_kitchen.py` · `Kitchen`

SHOW: The ORANGE crate "9.9 GB" beside the BLUE card "20,542 bytes" at the same scale: the card is a speck. A
log-scale ruler appears: 20 KB → 9.9 GB, "≈ 480,000×" (TEAM NOTES `training-run.md:31`; MEASURED).
SAY: Look at the two sizes in that order. AWS's image is nine point nine gigabytes. Our code is twenty kilobytes, about half a million times smaller.

SHOW: The card unfolds into its 7 members (MEASURED): `sagemaker_entry.py`, `requirements.txt`,
`careonex_reranker/{__init__,data,metrics,train,wandb_setup}.py`; a stamp "sorted members · mtime 0 ·
byte-identical". Inside the crate, the toolkit's two moves type out: `pip install -r requirements.txt` (18 pinned
packages) and `python sagemaker_entry.py --batch-size 16 --epochs 3 …` (the staged `argv.json`, MEASURED). Course
chip: AC215 L13 16:17 "What goes in the tarball".
SAY: We never wrote a Dockerfile for training. AWS's deep learning container is a fully equipped kitchen, with CUDA and PyTorch already installed. In what AWS calls script mode, we bring only the recipe card: seven files, packed the same way every time, so the same code always gives the same bytes. Inside the kitchen, AWS's toolkit makes two moves. It installs our pinned requirements, and then runs our entry script with the settings as command-line flags.

SHOW: A GREY flashback panel, 11-04: the smoke test pushed its own tiny image `ac215-train-smoke` to ECR and learned
"SageMaker starts the container as `<image> train`: ENTRYPOINT, not CMD" (chip "see E6";
`sagemaker-smoke-2026-11-04.md`).
SAY: The team did try its own image once, in a smoke test on November fourth. It learned that SageMaker starts a container with the word train after it, so the program must sit in the entry point, as episode six explained.

SHOW: The hat beat (V-E reprise): your WHITE `AC215` badge hands the hat `AC215-SageMakerExecutionRole` across the
counter to an ORANGE SageMaker robot. A RED flash dated **11-11**: "first submit refused at `iam:PassRole`" (slide 10).
Nadir's GOLD widening adds the `PassRole` statement (`ac215-permission-set.json:136-148`; `8f742a8`) and the hat
passes. Course chip: AC215 L13 21:05 "Who submits, who runs".
SAY: Now the hat. You ask for the job, but the job does not run as you. It runs as the execution role, which reads S3, pulls the image and writes the logs. Handing that hat over needs its own permission, pass role. On November eleventh, the first submit was refused exactly there. The same day, Nadir's policy update allowed passing our roles to SageMaker, and the hat went through.

---

## S07 · The drawers and the meter — `s07_drawers.py` · `OptMlDrawers`

SHOW: `OptMlDrawers`: a hotel-room cabinet labelled `/opt/ml`. Drawers `input/data/train|val|test` are filled by a
PINK arrow from S3 before the guest arrives (brass plate `SM_CHANNEL_TRAIN`); `code/` opens and the recipe card
unpacks into it.
SAY: What happens on the rented machine? SageMaker promises a folder layout called opt M L. Think of a hotel room with labelled drawers. Before our code arrives, SageMaker fills the input drawers, one per channel, from S3, and unpacks the recipe card into the code drawer.

SHOW: The guest (our script, BLUE) works. It writes into `model/` (9 files, `careonex_reranker.json` on top, brass
plate `SM_MODEL_DIR`) and `output/data/` (`metrics.json`, `scores.test.jsonl`, `wandb/offline-run-…`, plate
`SM_OUTPUT_DATA_DIR`); a small RED slot `output/failure`: "first 1,024 characters → FailureReason" (`train.py:6-9`,
`:206-216`, `:357-366`).
SAY: Our script finds each drawer through an environment variable. It leaves the trained model in the model drawer, nine files with a birth certificate on top, and its scores and logs in the output drawer. If it fails, it writes the reason into a small slot, and about the first thousand characters appear on the job's page.

SHOW: Checkout: ORANGE housekeeping zips `model/` → `model.tar.gz` and `output/data/` → `output.tar.gz`, carries them
along a PINK arrow to S3; the room is wiped; the GOLD stopwatch stops.
SAY: At checkout, housekeeping zips those two drawers, carries them to S3, and wipes the room. Then the meter stops.

SHOW: The V-N timeline again with a pie inset: ≈ 223 s boot + pull · ≈ 97 s training · upload (MEASURED from TEAM
NOTES timestamps), a PURPLE "INFERRED: billing window · capture A4" tag. Caption: "about 70 % of the bill was
unpacking the kitchen". A GOLD line under the stopwatch: "to see what a job cost: its `BillableTimeInSeconds` × the
hourly price".
SAY: So, back to our three hundred and nineteen seconds. As far as we can tell, the meter ran from boot to the end of the upload: three hundred and twenty seconds of timestamps, against three hundred and nineteen billed. About seventy percent of that went on starting the machine and pulling the nine gigabyte kitchen. With a model this small, the fixed costs dominate.

SHOW: The training slice zooms. The job's own log lines in order (tag ILLUSTRATION: the code's format strings filled
with TEAM NOTES numbers): `versions {…} cuda=True gpus=1 … instance=ml.g4dn.xlarge` → `training rows 2611 (positives
889, negatives 1722) pos_weight=1.9370 steps/epoch=164 fp16=True` (caption under `fp16`: "half-precision numbers,
faster on a T4") → three epochs with `METRIC val_ndcg5=` 0.923, 0.935, 0.937 → "best epoch kept". Comparison bars:
GPU 44 s vs laptop CPU 1,102 s ("25×").
SAY: Inside the training slice, the script checks that it really has a GPU, loads the two thousand six hundred and eleven rows, and makes three passes over them. Each pass is called an epoch. After every epoch it scores the validation set and keeps the best one. The three epochs took forty-four seconds. On a laptop CPU, the same three epochs took over eighteen minutes, twenty-five times longer.

SHOW: A RED side panel: the account's first reranker job, 11-04, a BGE model and an earlier script: trained, then
`TypeError: Object of type int64 is not JSON serializable` while writing results → `Failed` after **1,335 billed GPU
seconds** (TEAM NOTES, `monitoring.md:126-139`). Then a GREEN stamp: "saves the best epoch as it goes" → a job killed
at the cap still uploads a model and `metrics.json` with `"status": "partial"` (`train.py:505-522`).
SAY: The account's very first reranker job, a different model with an earlier script, trained fine and then crashed while writing its results, after twenty-two billed minutes. Our trainer saves the best epoch as it goes, so even a job stopped by the timer still leaves a model behind.

SHOW: Quick check q4 card: *"The job finishes. Is the GPU still billing?"* → answer card "We believe not: the meter
stops after the upload; the model waits in S3." with a PURPLE "INFERRED · A4 will show" tag.
SAY: Quick check. The job finishes. Is the GPU still billing? We believe not. The meter stops after the upload, and the model simply waits in S3.

SHOW: A two-panel card "two meanings of *serverless*": left "**serverless training** = job-shaped: rented for one
job, returned at the end, the meter stops (this episode)"; right "**serverless service** = Fargate in E8: no
machine of yours to manage, but it runs, and bills, until you delete it".
SAY: That is what serverless training means: a machine rented for one job and given back, with the meter stopping at the end. Careful, because in episode eight serverless means something else. Fargate runs our service without a machine for us to manage, but it keeps running, and billing, until you delete it.

---

## S08 · A print becomes a graph; a key that never travels — `s08_metrics_wandb.py` · `PrintToGraph`

SHOW: `PrintToGraph`: a scrolling GREY log column; the line `METRIC val_ndcg5=0.937200` slides past a funnel labelled
with the regex `METRIC val_ndcg5=([-+0-9.eE]+)`; the capture group `0.937200` drops out of the funnel onto a small
ORANGE CloudWatch chart as a point; three epochs draw a line 0.923 → 0.935 → 0.937. Other lines (`versions …`,
`truncation …`) pass the funnel and fall away. Caption: "CloudWatch namespace `/aws/sagemaker/TrainingJobs`, dimension
`TrainingJobName`". Side caption: "in E10, retrieve prints JSON and CloudWatch does the same trick (EMF)"
(`metrics.py:103-118`).
SAY: How did we watch the training? Our script simply prints a line: the word METRIC, a name, and a number. Remember the fourteen patterns in the order? SageMaker runs each pattern over the log, catches the number, and plots it in CloudWatch. No SDK call and no permission, just a printed line. Episode ten shows retrieve doing the same trick.

SHOW: `WandbDetour`, left: the job (ORANGE dashed machine). A WHITE padlock "W&B key" tries to go into the job through
the `Environment` sticky board: RED ✗, caption "DescribeTrainingJob prints this board" (`SAGEMAKER_SETUP.md:93-94`;
`launch.py:349-360` refuses key-like names). The W&B WHITE outline cloud, tag "not AWS", sits far right.
SAY: We also wanted the run on Weights and Biases, a separate company's website, and that needs a key. But we never put the key into the job, because anyone who can describe a training job can read its settings in clear text. So the job must not hold the key, and yet the run appears on the website. How?

PONDER(8 s, "The job must not hold the W&B key,\nyet the run appears on W&B. How?")

SHOW: The path draws: the job writes a GREY notebook `wandb/offline-run-…` into `output/data/` → `output.tar.gz` → S3
→ the GREY laptop (`fetch`) → `wandb login` (the padlock lives only here) → `wandb sync` → the WHITE W&B cloud. A
dotted PURPLE side path: "option B: Secrets Manager, read at runtime (not used for the graded run, INFERRED)". A
badge: "W&B run id = job name · group `marco1` · project `careonex-reranker`" (entity `<WANDB_ENTITY>`; no URL).
Course chips: AC215 L13 23:37 and, as the contrast, 18:41 "One command, and a key inside it".
SAY: The job runs W and B in offline mode. It writes the run as files into the output drawer, which travels to S3 with everything else. Later, a laptop that already holds the key fetches those files and runs W and B sync. The key never leaves the laptop. The course passed its key into the job on the command line, and we deliberately did not.

SHOW: The leak beat. A timeline strip: 11-11 23:32 Job 1 starts → completed → its offline run holds the account id
(RED) → 23:47 commit `aa55e98` "keep the AWS account id out of the W&B run config" → 11-12 00:09 Job 2, same data
hashes → `wandb sync` from the laptop. Job 1's notebook opens; one config line glows RED:
`sagemaker_submit_directory: s3://ac215-program-kb-<TEAM_ACCOUNT_ID>/…`, the bucket name's tail flashes "account id";
the notebook is stamped "never uploaded". A code panel with the fix, two lines lit:
`os.environ["WANDB_SAGEMAKER_DISABLE"] = "true"` and `settings=wandb.Settings(sagemaker_disable=True)`
(`wandb_setup.py:87-104`). Job 2's notebook comes out clean.
SAY: And yet a secret leaked once. Job one finished fine, but W and B had helpfully copied every hyperparameter into the run. One of them was the S3 path to our code, and the bucket's name contains our account number. That run was never uploaded. The same night, one commit switched that copying off, and Job two, with the same data, is the graded run.

SHOW: Quick check q5 card: *"Job 1 had no key in it. How did the account id still reach W&B?"* → answer card
"Through the bucket name inside a hyperparameter, which W&B's SageMaker integration copied."
SAY: Quick check. Job one had no key in it. How did the account number still reach the run? Through the bucket name inside a hyperparameter, copied by the W and B SageMaker integration.

SHOW: Part 1 ends: the S3 shelf with `model.tar.gz` and `output.tar.gz`; the W&B cloud with one clean run; journey
hops 1–5 lit. The parked question card: *"A model in S3 answers nobody. And who stopped this job from renting a much
bigger machine, for much longer, by mistake?"*
SAY: So after one job, we have a model in S3 and one clean run on the website. But a model in S3 answers nobody. And who stopped this job from renting a much bigger machine, for much longer, by mistake?

---

## S09 · Two fences around a GPU — `s09_fences.py` · `TwoFences`

SHOW: `TwoFences`: concentric rings around a GOLD "rent a machine" button. The outer ring draws ORANGE dashed: "the
account policy (Nadir, 11-11): 7 instance types · ≤ 14,400 s · names `ac215-*` · Deny beats Allow". A code panel:
the two Deny statements `SageMakerInstanceGuard` (the 7 types) and `SageMakerRuntimeGuard`
(`NumericGreaterThan … "14400"`), with `CreateProcessingJob` drawn GREY, tag "see next scene"
(`ac215-permission-set.json:190-228`). Chip "see E5".
SAY: Two fences stand around that GPU, owned by two different people. The outer fence is the account's, set by Nadir on November eleventh. Whatever our code does, AWS itself refuses any machine outside seven small types, and any timer above four hours. It is a deny, and as episode five showed, a deny beats every allow.

SHOW: The inner ring draws BLUE solid: "our launcher (11-06): 2 types · ≤ 7,200 s · dry run unless `--confirm`". A
code panel: `POLICY_INSTANCE_TYPES = ("ml.m5.xlarge", "ml.g4dn.xlarge")` · `POLICY_MAX_RUNTIME_S = 7200`
(`launch.py:59-60`); a small line under it: "time estimate > 80 % of the timer → `--confirm` refuses unless
`--ignore-time-estimate`" (`launch.py:61-68`, `:574-576`).
SAY: The inner fence is ours, in the launcher. It allows only two machine types, a CPU one and the G four D N, and at most two hours. It also guesses how long the run will take, pessimistically on purpose, and refuses to send if the guess comes close to the timer, unless you say you know better.

SHOW: Two request tokens fly in. `ml.g4dn.xlarge · 7,200 s` passes both rings ✓. `ml.p4d.24xlarge · 14,400 s` is
stopped at the inner ring with the launcher's real refusal (MEASURED, offline): `- ml.p4d.24xlarge: the AC215 policy
allows only ml.m5.xlarge, ml.g4dn.xlarge (--outside-policy if the owner changed it)` / `- MaxRuntimeInSeconds 14400:
the AC215 policy caps it at 7200`; a ghost token slips past the inner ring and the outer ring flashes `explicitDeny`.
SAY: Watch two requests. A G four D N for two hours passes both fences. A huge eight-GPU machine for four hours is stopped by the launcher, with a message naming both problems. And if someone skipped the launcher, the account would still say deny.

SHOW: The ponder card over the rings, a GOLD `$0.736/h` tag on the g4dn token.
SAY: Here is a question with numbers. A G four D N costs about seventy-four cents an hour, and a job runs until a fence's timer stops it. What is the most one job can cost inside our fence, and inside the account's?

PONDER(8 s, "A g4dn job at $0.736/h runs until each fence's timer\nstops it. What is the most it can cost?")

SHOW: The GOLD arithmetic board (the launcher's `estimate_cost`: compute + volume, `launch.py:424-436`): 2 h ×
$0.736 = $1.472 + $0.012 (30 GB volume) = **$1.48** (exactly the S05 dry-run line); 4 h = $2.944 + $0.023 = **$2.97**;
small GREY rows: g5 at 4 h $5.66 · m5 at 2 h $0.47. GOLD tags float at each ring's edge: "$1.48" inner, "$2.97"
outer. GREY footnote: "some team docs say $1.47: compute only". MEASURED (arithmetic).
SAY: Inside our fence, two hours of GPU plus the disk comes to one dollar forty-eight, exactly what the dry run printed. Inside the account's fence, four hours comes to two dollars ninety-seven. Small numbers, and that is the point: the fences turn a typo into pocket change instead of a surprise bill.

SHOW: Born-on strip: 11-06 the proposal (an Allow, 2 types, ≤ 7,200 s; `ac215-permission-set-additions.json:4-8`) →
11-11 Nadir applies Deny guard rails (7 types, > 14,400 s denied; `8f742a8`) → "the launcher keeps the proposal's
numbers". A ghost of the proposal fades in behind the inner ring and out. Errata card (RED outline, kind):
"`src/reranker/README.md:217`, `SAGEMAKER_SETUP.md:55-58` and `.env.example:83` call 7,200 s the IAM cap. The IAM cap
is 14,400 s; 7,200 s is our own, stricter rule."
SAY: Why two sets of numbers? On November sixth, the team proposed a policy with exactly two types and two hours, and the launcher copied those numbers. On November eleventh, Nadir applied wider guard rails instead. So three of our docs still call two hours the account's cap. It is not: two hours is our own, stricter rule.

SHOW: A thin GOLD third ring draws outside both fences: "budget alarm `AC215-SageMaker-Monthly`: $40/month · e-mails
the owner at 50 / 80 / 100 % · stops nothing" (TEAM NOTES, `TEAM_SETUP.md:29`, `:655`; chip "see E10").
SAY: Neither fence notices many small jobs adding up. That is the job of a monthly budget alarm, set at forty dollars, and it only sends e-mails. It stops nothing.

SHOW: Quick check q6 card: *"`--outside-policy` skips the inner fence. Can it rent a `ml.p4d.24xlarge`?"* → answer
card "No. The outer fence still says Deny."
SAY: Quick check. A flag called outside policy skips our own fence. Can it rent the eight-GPU machine? No. The account's deny still refuses it.

---

## S10 · A recipe with a gate — `s10_pipeline.py` · `PipelineDAG`

SHOW: Born-on chip "Marco · `36b9b0a` · 11-11 · M3 objective 3". `PipelineDAG` builds box by box, five BLUE boxes
left to right: Preprocess → Train → Evaluate → ◇ Decide → (Approve | Fail), each with its SageMaker type in small
ORANGE text (`ProcessingStep`, `TrainingStep`, `ProcessingStep + PropertyFile`, `ConditionStep`, `ProcessingStep` /
`FailStep`) and its machine (`ml.t3.medium`; Train "`ml.m5.xlarge` default | `ml.g4dn.xlarge`"). Course chip: AC215
L15 25:45 "A pipeline drawn by references".
SAY: The launcher sends one job by hand. Marco's pipeline, objective three of the milestone, wraps the same job in a recipe that the kitchen follows the same way every time, and it keeps a history of every execution. It has five steps: preprocess, train, evaluate, decide, and then approve or fail.

SHOW: One-line cards under each box: Preprocess "Marco's two audit files + the exam → `train/ val/ test(unlabelled)/
report/`"; Train "the same job the launcher sends"; Evaluate "opens `output.tar.gz`, reads `metrics.json`, writes
`evaluation.json`; refuses `status != complete`"; Approve "copies `model.tar.gz` + `approval.json` to
`reranker/models/approved/<execution id>/`"; Fail "stops the execution with the three scores" (`pipeline.py:239-316`).
SAY: Preprocess builds the three channels from Marco's files and the exam, with the test labels cut off. Train is the very same training job the launcher sends. Evaluate opens the job's output and reads its scores. Approve copies the model and a receipt into an approved folder. Fail stops the execution and prints the scores.

SHOW: A parameter panel on the left (10 GREY knobs: `DatasetS3Uri`, `ExamS3Uri`, `LeakageRule`, `InputVersion`,
`ProcessingInstanceType`, `TrainInstanceType`, `TrainImage`, `Epochs`, `MaxLength`, `LimitTrain`) wires to the boxes.
The first edge becomes a PINK string: `Steps.Preprocess.ProcessingOutputConfig.Outputs['train'].S3Output.S3Uri`
slides along it like a cable. A short code panel (`pipeline.py`):
`channel = lambda name: TrainingInput(s3_data=step_pre.properties.ProcessingOutputConfig.Outputs[name].S3Output.S3Uri, ...)`.
Evaluate → Decide is labelled `JsonGet(Evaluation, "best_val_ndcg5")`.
SAY: The arrows are not drawn by hand. Train's input says: whatever folder preprocess produced. That is a property reference, resolved when the step starts, and it is also what draws the arrow. Ten parameters on the left, such as the machine type and the number of epochs, can change from one execution to the next.

SHOW: The Decide diamond opens into three lines (`pipeline_steps.py:135-160`): `best NDCG@5 > Bedrock's order` ·
`best NDCG@5 > untrained MiniLM` · `best Hit@1 ≥ Bedrock's order`. A taster glyph stands at the gate.
SAY: The gate is a written rule, not anyone's memory. A model is approved only if it beats Bedrock's own order, beats the same model before fine-tuning, and gets the first passage right at least as often as Bedrock's order does.

SHOW: Two hat badges below the DAG: your `AC215` badge "creates and starts the pipeline"; the hat
`AC215-SageMakerExecutionRole` "creates the jobs and is what they run as". GREY caption: "the pipeline definition is a
JSON document wrapping the same API requests the launcher sends by hand". The "who runs where" chip reprises with a
fourth column: "inside the processing jobs: `pipeline_steps.py` (via `pipeline_step_entry.py`): Preprocess, Evaluate,
Approve"; `pipeline.py` stays in the laptop column.
SAY: Under the hood, the pipeline is one JSON document wrapping the same kind of requests the launcher sends. Preprocess, evaluate and approve run as processing jobs, the training job's sibling for data work.

SHOW: Quick check q7 card: *"When the pipeline's Train step runs, whose hat is on the job?"* → answer card "The
execution role's. You only started the pipeline."
SAY: Quick check. When the pipeline's train step runs, whose hat is on the job, yours or the execution role's? The execution role's. You only started the pipeline.

---

## S11 · The gate said no — `s11_gate.py` · `GateScoreboard`

SHOW: `GateScoreboard`, row 1 `wiring-check`: three bars on an NDCG@5 axis 0.85 → 0.95: fine-tuned BLUE 0.8832 ·
Bedrock's order ORANGE 0.8601 · untrained MiniLM GREY 0.8848. Zoom × 40 on the 0.0016 gap, with the S04 toy as a
ruler beside it: "one question slipping from #1 to #2 moves the average by about 0.01 (0.37 / 38); this gap is a sixth
of that". The three rules light ✓ ✗ ✓ (TEAM NOTES, `pipeline.md:255-276`; MEASURED arithmetic).
SAY: On November eleventh, the pipeline ran three times. The first execution, called wiring check, produced a fine-tuned model that beat Bedrock's order. But against the untrained model it scored zero point eight eight three, against zero point eight eight five. It lost by about sixteen ten-thousandths. One validation question slipping from first to second place would move the average six times more than that.

SHOW: The frame stops; the ponder card.
SAY: Should the gate have let it through?

PONDER(8 s, "Fine-tuned lost to the untrained model by 0.0016,\na fraction of one question. Should the gate have let it through?")

SHOW: The gate drops RED; the FailStep message prints (rounded to 4 decimals; SageMaker stored 16 digits):
`Not approved: the fine-tuned model must beat both baselines on val NDCG@5 and keep val Hit@1 at least at Bedrock's.`
/ `NDCG@5: fine-tuned 0.8832 | Bedrock's order 0.8601 | untrained MiniLM 0.8848 ; Hit@1: fine-tuned 0.9474 |
Bedrock's order 0.8947`. Then the run settings appear in GREY under the row: CPU `ml.m5.xlarge` · 1 epoch · **50
training rows** · 256 tokens · 14 min.
SAY: No. A written rule does not weigh noise, and that is the point. It refuses anything that is not better, so nobody argues a tiny gap away late at night. And here is the reveal. Wiring check was a deliberately starved test: fifty training rows, one pass, on a CPU, just to prove the plumbing. So the refusal was also the proof that the gate works.

SHOW: Row 2 `full-gpu` (`--gpu --epochs 3`, 512 tokens, all 2,611 rows): 0.9372 / 0.8601 / 0.9062, Hit@1 1.0000 /
0.8947; all three rules ✓; the gate opens WHITE; an `approval.json` card slides into
`reranker/models/approved/goepo9l2z0d6/`. GREY print: `ml.g4dn.xlarge` · 11.5 min · Train billed 321 s (trainer 84 s)
· ≈ $0.07 (`pipeline.md:278-293`).
SAY: The second execution, full GPU, trained on all the rows for three passes. It scored zero point nine three seven, well above both baselines, and put a useful passage first for every validation question. All three rules held, and the gate opened. Those are the same scores as the launcher's graded job: two roads, one model quality.

---

## S12 · The rerun that rented nothing — `s12_cache.py` · `CacheRerun`

SHOW: The `PipelineDAG` again for `full-gpu-rerun`: Preprocess, Train and Evaluate grey out one by one with WHITE
"cached · 1 s" badges and a PINK "cache key = arguments" lens hovering over each box's inputs; the GPU chip in Train
goes dark: "no GPU rented"; Decide and Approve run. An execution strip: `full-gpu` 11.5 min vs `full-gpu-rerun`
**2 min 40 s**. V-N reprise: the rerun's bar has no Train segment at all (TEAM NOTES, `pipeline.md:295-304`).
SAY: The third execution was a rerun of the second, with nothing changed. It finished in two minutes forty instead of eleven and a half, and rented no GPU at all. Preprocess, train and evaluate each took one second. SageMaker remembers what it already cooked. Ask for the same step with exactly the same arguments within thirty days, and it hands you the earlier result.

SHOW: A two-column table "what is in a step's cache key": processing: image, arguments, environment, inputs (as S3
**paths**); training: algorithm, hyperparameters, environment, inputs — and a GREY column "what is not": the output
locations, **the bytes behind an S3 path** (`pipeline.md:145-172`; `pipeline.py:222`
`CacheConfig(enable_caching=True, expire_after="P30D")`).
SAY: But look at what it compares: the order slip. The image, the arguments, the settings, and the input folders by name. Not the groceries themselves.

SHOW: The trap: a dataset file replaced under the same path → a RED "same path → cache hit → stale data" path. The
fix: `start` computes `InputVersion` from the four input files' S3 ETags (caption "ETag = a fingerprint S3 keeps for
every file"; one HEAD request each) and passes it as a Preprocess argument; new data changes the argument
(`pipeline.py:212-213`, `:380-396`).
SAY: So if someone replaced a data file under the same name, the cache would happily reuse the old result. The fix is small. Before starting, our start command asks S3 for the fingerprint of each of the four input files, and writes it onto the slip as one more argument. New data, new slip, no stale cache.

SHOW: Quick check q8 card: *"You change only `Epochs`. Which steps rerun?"* → answer card "Train and Evaluate, then
Decide, and Approve if the gate passes (Approve is never cached). Preprocess comes from the cache."
(`pipeline.py:295-306`; `pipeline.md:297`).
SAY: Quick check. You change only the number of epochs. Which steps rerun? Train and evaluate, then the decision, and approve if the gate passes, because approve is never cached. Preprocess comes from the cache.

---

## S13 · Approved is not registered — `s13_approved.py` · `ApprovedFolder`

SHOW: The `approval.json` card opens (keys from `pipeline_steps.py:170-188`): `approved_at`,
`pipeline_execution_id`, `source_model_uri`, `model_sha256`, `rule`, `evaluation` — inside a GREEN folder
`reranker/models/approved/goepo9l2z0d6/` next to `model.tar.gz` (83.6 MB).
SAY: What does approved actually mean here? In many companies it means an entry in a model registry, with versions and lineage. Ours is simpler: a copy of the model in an approved folder, and a receipt, approval dot JSON, saying when, which execution, which model, which rule and which scores.

SHOW: Beside it a GREY dashed shelf "SageMaker Model Registry: versions, approval status, lineage" with a padlock
"needs `sagemaker:CreateModelPackage*` — the execution role doesn't have it" and a GREY "not used" stamp (MEASURED:
grep finds no `RegisterModel` or `ModelStep`).
SAY: SageMaker does have a registry, but we do not use it, and our execution role is not even allowed to write to it.

SHOW: The twist, two GREEN folders side by side: `reranker/models/ac215-rr-marco1-20261112-000941/model/` ("the
launcher job's model · went live 11-12") and `reranker/models/approved/goepo9l2z0d6/` ("approved · never deployed").
An arrow leaves only the first, toward the conveyor. A WHITE note: "same validation scores, different folders"; an
open-item line: "next: deploy only from the latest `approval.json`" (`pipeline.md:332-336`, `:356-358`).
SAY: And here is the twist. The model that went live is not the approved one. It came from the launcher's graded job, objective one, on November twelfth. The pipeline's approved copy has the same validation scores, and nobody deployed it. That is honest and enough for the milestone, but say it plainly to a teaching fellow. The next step would be to deploy only from the latest receipt.

SHOW: Quick check q9 card: *"How would you prove which model a running retrieve serves?"* → answer card "`/health`
reports the reranker's `run_name` from `careonex_reranker.json`; the image tag names it too."
(`cross_encoder_reranker.py:81-84`; `deploy/retrieve/README.md:337`).
SAY: Quick check. How would you prove which model a running retrieve serves? Ask its health endpoint. It reports the reranker's run name from the model's birth certificate, and the image tag names it too.

---

## S14 · From S3 to a Docker layer — `s14_bake.py` · `ModelConveyor`

SHOW: `ModelConveyor` beat 1: a belt from right to left with a GREY laptop in the middle. The GREEN S3 object
`reranker/output/marco1/<job>/output/model.tar.gz` → the laptop: `just rerank fetch --eval-run marco1 --with-model`
(download, unpack) → a PINK arrow back up to S3, "publish for serving" (PURPLE INFERRED: the exact command is not in
the docs), landing in `reranker/models/ac215-rr-marco1-20261112-000941/model/` (9 files, 91.6 MB, published
2026-11-12; `training-run.md:90-91`).
SAY: The model is not a service. It is a folder. A person fetches the job's output to a laptop and unpacks it. Then the folder is published back to S3, under a folder path, a prefix, meant for serving: nine files, about ninety megabytes.

SHOW: A GREY deployer's laptop syncs that folder down and runs `docker build` with it as the build context; a stack of
layers rises (V-G `LayerStack` from E6): `python:3.12-slim` → `uv` → one slab "deps (+ the cross-encoder extra: CPU
torch, sentence-transformers)" → our code → **the model folder** (top slab, GREEN) → a tag sticker
`ac215-rr-marco1-20261112-000941-<commit>`: "one tag pins code and model". Chip: "the Dockerfile, `HF_HUB_OFFLINE`
and why we bake: E8". Course chip: AC215 L2 18:47 "The layer cache".
SAY: A deployer syncs that folder down and builds retrieve's image with the model as the top layer. So one image tag pins both the code and the model.

SHOW: The traceability rule: a folder without `careonex_reranker.json` bounces off retrieve with a RED ✗ and the
code's own sentence: "serving a model whose run and data cannot be traced is not allowed"
(`cross_encoder_reranker.py:112-124`). The "who runs where" chip reprises: `cross_encoder_reranker.py` lights in the
retrieve column.
SAY: And retrieve checks the birth certificate. A model folder that cannot say which run and which data made it is refused.

SHOW: A caption runs along the whole belt: "every hop here is a person running a command: no CD (E11)". A timeline
chip: "11-12 01:25–01:36 UTC: the live service switched from the laptop model to this one" (`deploy/retrieve/README.md:326-337`;
"how: E8"). The belt exits left through a dashed "ECR → ECS (E8)" door; journey hop 7 lit.
SAY: Every hop here is a person running a command. There is no automatic delivery yet. In the early hours of November twelfth, the live service switched from the laptop-trained model to this one. How the image travels to the cloud is the next episode's story.

---

## S15 · Inside one lookup, then the voice side — `s15_lookup.py` · `OneLookup`

SHOW: The season's YELLOW question "What is the income limit for MLTSS in New Jersey?" enters the BLUE `retrieve`
container (journey hop 8 half lit). The `/rerank` toy (ILLUSTRATION of the doc's terminal, `API.md:127-146`; tag
"scored by the laptop-trained twin"): "LTSS are additional services…" → **−9.19**; "If your income is higher than
$2,982 per month in 2026…" → **+5.11**; `order [1, 0]` · `latency_ms 23`. Caption: "a logit: higher = more
relevant; not a probability".
SAY: Now follow the season's question into one lookup: what is the income limit for M L T S S in New Jersey? Give the model two passages. The one that explains what long-term services are scores minus nine. The one with the two thousand nine hundred and eighty-two dollar limit scores plus five. These are raw scores: only higher or lower matters, and they are not probabilities.

SHOW: A real `/retrieve` reply, trimmed (`API.md:195-243`, `knowledge_base_id` as `<KB_ID>`; PURPLE INFERRED "laptop-
trained twin"): passage 1 the curated summary, `"rerank_score": null, "preferred": true`; passage 2 the DMAHS MLTSS
chunk, `"rerank_score": 3.90`; footer `"rerank_mode": "cross_encoder", "rerank_status": "used",
"rerank_latency_ms": 545`.
SAY: In a real lookup, retrieve scores all ten candidate pairs in one batch. Our reviewed summary stays pinned on top, unscored. The passage with the answer comes next, with a score of three point nine. The reply says the reranker was used, and that it took about half a second.

SHOW: Inside `retrieve`, a lighter-BLUE LIBRARY box "cross-encoder" with **one** worker desk (a single thread); the
lookup's 10 candidates queue at the desk; a WHITE **1,000 ms** clock above it. Run 1: passages come out reordered
with scores and a WHITE `used` badge. Run 2: the clock runs out, the passages slide past the desk in Bedrock's order,
a RED `rerank_status: fallback` badge; caption "retrieve keeps Bedrock's order; the voice agent then sorts by date".
A one-line teaser: "on a smaller machine the clock sometimes ran out: E8" (`cross_encoder_reranker.py:56-73`,
`:97-109`; `API.md:192-193`).
SAY: There is one worker desk, so one lookup is scored at a time, which keeps things simple and predictable. And a clock stands over the desk. If the scores are not back within one second, retrieve keeps Bedrock's order and says fallback. The reranker can make a lookup better, but it can never break one.

SHOW: Split screen, two GREY terminals: `just up` → `rerank_status: not_requested` (`CAREONEX_RETRIEVE_RERANK` unset =
`none`, `rerank.py:25-29`) vs `just serve-cross-encoder <model folder>` → `used` (`justfile:52-54`). A small RED
errata line: "`design.md:398` says `just up` reranks; it does not (`:388-389` agrees)".
SAY: On your laptop, the default app does not rerank at all. Just up reports not requested. The reranker ran in the Milestone three cloud service, and it runs locally when you ask for it with just serve cross encoder.

SHOW: The passages leave retrieve as JSON and reach the BLUE voice agent, which shows a 3-row table (default
`baseline` mode; `retrieval.py:57-67`, `:101`): `used` → "the model's order kept; the reviewed summary on top";
`fallback` → "newest `effective_date` first; the reviewed summary on top"; `not_requested` (`just up`) → "newest
`effective_date` first; the reviewed summary on top". Then Nova hears them; journey hop 8 lights fully: "a live
lookup → Nova".
SAY: One more hop before Nova hears anything. The voice agent keeps the model's order only when the status says used. Otherwise it puts the newest documents first, as episode four showed. Either way, the reviewed summary goes on top. That is how a file in S3 ends up answering a phone call.

SHOW: The ponder card beside a GPU chip and a CPU chip.
SAY: One last puzzle for this part. We trained on a GPU, but we serve on a CPU. Why?

PONDER(8 s, "GPU to train, CPU to serve. Why?")

SHOW: Answer card: "Training: ≈ 7,800 forward-and-backward passes (2,611 × 3). A lookup: ≈ 10 pairs, ≈ 0.5 s on CPU.
An always-on GPU would bill every hour."
SAY: Training made about seven thousand eight hundred forward and backward passes. A lookup scores ten pairs, in about half a second on a CPU. And a GPU waiting for calls all day would bill every hour.

---

## S16 · Honest caveats, recap, and what M4 shows — `s16_recap.py` · `Recap`

SHOW: Three RED-outlined honesty cards, one at a time: (1) "Validation questions were written and judged by the same
LLM (Nova Pro) and share passages with training: optimistic." (2) "On 30 human questions: answer first among source
passages 15 → 18: a direction, not a significant result; 5 up, 1 down; scored with the laptop-trained twin." (3) "No
recorded test-set result for the graded SageMaker model: the job only scores the unlabelled exam pairs; the laptop
report was never written down." A one-line legend under them: "the exam = 232 human questions, labels on the laptop ·
TEST30 = Caroline's 30 caller questions · Marco's test split = empty" (`TEST30_BASELINE.md:70`, `:77-79`;
`training-run.md:53-54`).
SAY: Before the recap, three honest caveats. The validation questions were written and judged by the same model, and they share passages with training, so those scores are optimistic. On Caroline's thirty caller questions, the answer came first among the source passages eighteen times instead of fifteen: a direction, not proof. And the graded model's score on the two hundred and thirty-two exam questions was never written down.

SHOW: The journey strip lights fully, hop by hop, each with a one-line takeaway and its milestone stamp (M3): labelled
pairs "the exam kept clean" · one request "a complete order" · rented GPU "AWS's kitchen, our 20 KB recipe" · `/opt/ml`
drawers "filled and emptied for us" · model in S3 · the gate "a written rule" · a Docker layer "one tag, code + model" ·
a live lookup → Nova "1 s deadline, safe fallback". V-N one last time, with the laptop bar (1,102 s) beside it.
SAY: Now the journey. Labelled pairs, with the exam kept clean. One request, a complete order. A rented GPU in AWS's kitchen, with our twenty kilobyte recipe. Drawers that SageMaker fills and empties. A model in S3. A gate that once said no. A Docker layer. And a lookup with a one-second deadline, on its way to Nova.

SHOW: The hook's card returns and is answered: *"The 319 seconds bought a run anyone can repeat from one commit, inside
two fences, with the key kept out."* A small reprise of S07's "two meanings of serverless" card.
SAY: So what did the three hundred and nineteen seconds buy? Forty-four seconds of learning, yes. But mostly a run that anyone on the team can repeat from one commit, inside two fences, with the key kept out.

SHOW: An "In M4" card (M4 stamp): (1) the design document's three rows: SageMaker training jobs and the pipeline
(`design.md:268`); the fine-tuned MiniLM, 0.937 vs 0.860, SageMaker + W&B (`:287-288`); the graceful fallback
(`:300`); (2) `just up` keeps the reranker off by design (`:197`, `:699`), so `just serve-cross-encoder` is how to show
it; (3) the reranker's tests run in CI (131 collected, MEASURED; E11); (4) a TF-style question: "Which model is live,
and how do you know?" → "`/health` reports the reranker's `run_name`". Chip: "the whole M4 submission: E12".
SAY: In Milestone four, three rows of the design document cite this work: the training jobs and the pipeline, the fine-tuned model at zero point nine three seven against Bedrock's zero point eight six, and the graceful fallback. The reranker's tests, about a hundred and thirty of them, run in C I. And if a teaching fellow sees not requested after just up, that is by design: show them just serve cross encoder.

SHOW: "Test yourself" card (7 questions, BRIEF "Recap"; answers in `exercises.md`), then the next-episode chip:
"E8 · the image goes to a shelf and a taxi".
SAY: Pause here and test yourself with these seven questions. Next time, the image goes to a shelf and a taxi: E C R, E C S and Fargate.
