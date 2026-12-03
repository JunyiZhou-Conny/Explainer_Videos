# Brief · CareOneX S2 E10 — Watched and billed: if every check is green, how do we know callers got a good answer — and who sees the bill?

*One lookup in CloudWatch, one dollar to the bill.*

The design of this video, written before the script. Series rules: `videos/careonex-series/SEASON2.md` (season plan,
section "E10"), `docs/AC215_SERIES.md` (the long form), `AGENTS.md` (the six content gates), `docs/STYLE_GUIDE.md`.
Facts: the season digests `monitoring` (all), `aws-account` §2 rows 20–27 and §8, `cloud-deploy-network` §10–11,
`app-voice` §12, `ml-on-aws` (the training bill), and the CareOneX repository at **`milestone4` @ `b75a300`**
(2026-11-28, "Merge pull request #26"). Every on-screen fact is in **SOURCES** below with its tag. The offline
measurements behind the `MEASURED` tags are reproducible with `checks/e10_facts.sh` (read-only, no AWS, no network,
writes nothing in the checkout; it masks long digit runs and the hostname before printing).

**Two privacy rules are part of the subject.** (1) The episode teaches that the caller's question must never become a
metric, and then shows that its first 80 characters *do* land in the log: so every log line on screen carries only
the season's scripted question, never a real caller's. (2) Cost and alarm captures can leak the account id (budget
ARNs, topic ARNs), production resource names (unfiltered `describe-*`) and e-mail addresses (SNS subscriptions,
SSO session names). On screen: `<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>`, `<KB_ID>`, log group
`/aws/ecs/default/ac215-retrieve-<suffix>`; the CloudWatch and Billing consoles are only ever schematic `illustration`
panels; `sns list-subscriptions-by-topic` is never run on camera.

**Where the season plan, the team docs and the code disagree, the code (and a measurement) wins; say the difference
on screen, kindly.** Checks added for this brief on 2026-11-30 (tag MEASURED), all offline on a read-only checkout:
`git log` over the monitoring files, `telemetry.emf_record` run on the real 11-12 values, `alarms.sh` in `DRY_RUN`,
`docker compose config` with an EMF override, Python's logging defaults, percentile and cost arithmetic.

| topic | season plan / digests / team docs | what the code or a measurement says (use this) |
| --- | --- | --- |
| The hook's "every health check stays green" | SEASON2 Part 1 hook | Stronger than the plan says: `/health` returns `"ok": true` **even when the model never loaded**: `# ok stays true without the model: lookups still answer, in Bedrock's order` (`src/retrieve/careonex_retrieve/app.py:96`). So a container with *no reranker at all* passes every ECS and load-balancer check. READ IN CODE |
| The fallback record | SEASON2 ch.1: "`RerankLatency` 1003, `RerankError` 'timeout: over 1000 ms'" | Built by `telemetry.emf_record` itself on those values: `"RerankLatency": 1003, "RerankFallback": 1, "RerankStatus": "fallback", "RerankError": "timeout: over 1000 ms"`. The `over 1000 ms` text comes from `TimeoutError(f"over {self.timeout_ms} ms")` (`cross_encoder_reranker.py:73`) prefixed by `timeout: ` (`:92-93`). Real fallbacks did happen on AWS: at 2 vCPU on 11-11, 4 of 20 lookups, slowest 1020 ms (`deploy/retrieve/README.md:241-243`) — but before the EMF code shipped (11-12), so none produced a record; the 4 vCPU service had 0 of 20. The 1003 ms is illustrative. MEASURED (record), TEAM NOTES (11-11 fallbacks), INFERRED (timing) |
| p95 of "95 × 300 ms + 5 × 3 s" | SEASON2 outcome 4 and `monitoring.md:71-72`: "average about 435 ms … one caller in twenty waits three seconds" | The **average is 435 ms** (MEASURED). But with *exactly* 5 slow of 100, p95 sits on the knife-edge: nearest-rank p95 = **300 ms**, and NumPy's linear p95 happens to be 435 ms too — so the animation does not dwell there (exercise 6a). Show the average with the team's 95/5, then frame p95 as "are more than 1 in 20 slow?": from 90/10 (average **570**, p95 **3,000**) walk dots back; the average drifts 570 → 462 at 94/6 while p95 stays 3,000; at 96/4 (average **408**) p95 drops to **300**. The average slides, p95 flips at the 1-in-20 line. MEASURED (`checks/e10_facts.sh`, arithmetic) |
| Which stream carries which line | digest: "basicConfig writes to stderr … INFERRED" | Python's `logging.basicConfig` handler writes to **stderr** (MEASURED, library default); uvicorn's `access` handler writes to **stdout** and its `default` handler to stderr (MEASURED in uvicorn 0.54.0 `LOGGING_CONFIG`); `print` in `telemetry.emit` writes to **stdout** (`telemetry.py:61`). So per lookup: human line → stderr, EMF → stdout, plus one access line → stdout. That ECS ships both streams into one log stream is INFERRED (settle with A15) |
| What `SearchLatency` measures | dashboard title "Search latency, Bedrock (ms)" | From `start` (`retriever.py:438`) to the end of the main search and fusion (`:530`). The parallel **curated** search (the second Bedrock call when a program is named) is joined *after* the rerank (`:555-557`), so its wait is in neither metric; only the load balancer's `TargetResponseTime` sees the whole request. READ IN CODE |
| When the alarms were made vs when the metrics existed | — | Part A (files) committed **11-12 00:02 UTC** (`9ff2c97`, 11-11 19:02 Boston). The test alarm fired at **03:00:22**; the build that *prints* EMF lines was deployed **03:08 → 03:18:53** (`deploy/retrieve/README.md:349-354`). So the two `CareOneX/Retrieve` alarms existed before any of their data did — `notBreaching` kept them `OK`. MEASURED (git) + TEAM NOTES |
| The five prices (SEASON2 ch.8 says "four": rename there) | SEASON2 Part 2 hook: "$50 a month", "$1.70 a day", "$170–185 per 30 days" | **Five** prices in six files: "about $50/month" (`docs/milestone3/iam/m3-request/README.md:49`, `docs/milestone3/team-tasks/README.md:190`, `docs/milestone4/team-tasks/README.md:306`); "$1.70/day at 1 vCPU / 2 GB" and "$2.50–3/day at 2 vCPU / 4 GB" (`2-deployment-ecs-express.md:220-221`); "$3 to $4 a day at 2 vCPU" (`TEAM_SETUP.md:730`); "$5.6–6.1/day, $170–185 / 30 days at 4 vCPU" (`deploy/retrieve/README.md:69-72`). They are not contradictions so much as **three sizes and two shopping lists**: $1.70 × 30 = **$51** (the $50 is the 1 vCPU plan); task + ALB at 2 vCPU = **$2.93/day** (the "$2.50–3" omits IPv4); adding IPv4 gives **$3.29–3.77** (the runbook's 2 vCPU row and TEAM_SETUP's "$3–4"). MEASURED (arithmetic); the attribution of $50 to the 1 vCPU estimate is INFERRED |
| What M3 really cost | SEASON2 (first draft): "≈ 15 days ≈ $85–90 (INFERRED)"; SEASON2 C4 now says ≈ $79–92 (14–15 days), matching this row | 11-11 23:04 UTC → some hour on 11-26 = 14.0–15.0 days × $5.64–6.12 = **≈ $79–92** (same range as the E8 brief; the ~19 minutes at 2 vCPU, resized at 23:23, plus ~8 minutes when both tasks ran until the old one drained at 23:32, change nothing). Say "about eighty to ninety dollars". MEASURED arithmetic, INFERRED hours (A14 settles) |
| The SageMaker budget | SEASON2: "$40 SageMaker" | `TEAM_SETUP.md:29, 655`: **$40**, created 11-04. `docs/milestone3/SAGEMAKER_SETUP.md:103-106` planned **$20**. The live budget decides (A2); show $40 with a small "planned: $20" note |
| Monitoring's own cost | `monitoring.md:189-196`: 4 custom metrics, 3 alarms, 1 dashboard, "small" logs | Add the training side: `src/reranker/README.md:215-216` says the trainer's **14 `METRIC` names are custom metrics too** ("free tier covers 10 … cents per job"). And the free tier is per **account**, shared with production. So "monitoring costs ≈ $0" is INFERRED to be "cents", not zero |
| "Close voice sessions (press Enter)" | `README.md:461`, `TEAM_SETUP.md:669` | That was the old laptop client. Today a call ends with the page's **End conversation** button (`src/web/index.html:54`, `data-testid="end-call"`); E3 shows it. READ IN CODE |

---

## Audience and goal

**Conny (Junyi) first**, then any teammate or public viewer who knows Python and the idea of RAG.

What she already has:
- RAG, deeply; she knows what a lookup *returns* and why ranking matters (season 1 E2, E6; AC215 L5).
- From **S2 E4**: one lookup's path through `retrieve()`, the two Bedrock searches when a program is named, the
  reranker as a library inside retrieve with its **1,000 ms deadline and silent fallback**.
- From **S2 E7**: the training job and its twin trick — the trainer *prints* `METRIC val_ndcg5=…` and SageMaker turns
  the line into a graph (`PrintToGraph`).
- From **S2 E8**: the one Fargate task, the load balancer, the log group and `RollbackAlarm` that Express Mode built,
  the 2 → 4 vCPU decision, and the **taxi meter** (`CostMeters`: first animated in E8; icons in E5, stopwatch in E7).
- From **S2 E9**: the HTTPS request through the load balancer, status codes, the API key.
- From **S2 E5**: the fenced building with production behind a glass wall; `ac215-*` names; Budgets on the atlas.

What she finds murky (her words: "the infrastructure, the aws cloud stuff built … I don't feel like I understand"),
and, for this episode specifically: she has **never monitored AWS cost** and has never opened CloudWatch. She doesn't
know what "the bill" even looks like, who can see it, or which of our things are still costing money tonight.

**The belief to break:** "if the service is up and every request says 200, everything is fine." The CareOneX
reranker was *designed* to fail politely: a slow or missing model returns 200, in Bedrock's order. Health checks,
the load balancer and the 5xx count all stay green. Only a number our own code prints notices.

**The second belief to break:** "a budget is a spending limit." An AWS Budget is a smoke alarm that e-mails one
person; nothing stops. And the thing that actually cost money in M3 wasn't the clever part (the GPU training,
$0.07) — it was a small computer **existing**, with nobody calling, for two weeks (≈ $79–92; say "about eighty to ninety dollars").

**Framing for authorship.** Monitoring is Caroline's (M3 objective 4, `README.md:241`; Part A commit `9ff2c97`). The
things it watched — the training job and the deployment — are recorded under Conny's objectives 1 and 2
(`README.md:238-239`), and the teardown that switched the meter off is M4 task **A7**, addressed to her
(`docs/milestone4/team-tasks/3-one-command-mock-mode.md:964-984`). Say "the service your objective deployed, the
watchers Caroline built around it, and the meter you were asked to switch off".

**After the video, Conny can:**
1. **Tell apart** log, metric, alarm, notification and dashboard, each with our object: the log group
   `/aws/ecs/default/ac215-retrieve-<suffix>` (30 days), the namespace `CareOneX/Retrieve`, the alarm
   `ac215-retrieve-rerank-fallbacks`, the SNS topic `ac215-alerts`, the dashboard `AC215-CareOneX`.
2. **Explain EMF**: after each *successful* lookup, `telemetry.emit` prints **one pure-JSON line** to stdout;
   CloudWatch Logs reads its `_aws` block and makes **4 metrics** (`SearchLatency`, `RerankLatency`,
   `RerankFallback`, `Lookups`) with one dimension, `RerankMode` (one line per value, a handful of values) — no SDK,
   no network call from our code, no permission in our code (ECS's log driver ships every line under the execution
   role, E9). Why `print` and not `logging` (a prefix like `INFO …` breaks the JSON). Why it is on only when
   `CAREONEX_EMF` is `1` (spaces ignored; `"true"` does nothing).
3. **Say what is and is not counted**: a failed lookup (502) emits nothing; `/rerank` and mock mode emit nothing;
   `just up` emits nothing (the switch is set only in `express-service.json`). The question is **never** a metric
   dimension — personal data, and every distinct value would be a new paid metric — but its **first 80 characters**
   are in the human log line, kept 30 days.
4. **Read the 8-panel dashboard** (three rows: our lookups, the load balancer and container, the training job) and
   explain **p95 vs average** with the 100 dots (435 ms average hides one caller in twenty waiting 3 s; p95 answers
   "are more than 1 in 20 slow?": the average slides 570 → 408 while p95 flips 3,000 → 300 as the slow share crosses
   1 in 20) — and why with three lookups in a bucket, "p95" is just the slowest one.
5. **Read the three alarms** (5xx Sum ≥ 1 in 5 min; fallbacks Sum ≥ 3 in 5 min; rerank p95 > 800 ms for 3 × 5 min),
   explain `notBreaching`, why 800 (a warning before the 1,000 ms deadline), which failure each catches (slow model →
   p95 first; missing model → fallbacks only), the chain to the SNS e-mail (the test alarm at **03:00:22**, `OK` at
   **03:01:33**, 1 delivered, 0 failed), and Express's `RollbackAlarm` as a fourth alarm that undoes deploys but
   e-mails nobody.
6. **Name what was in the dark**: the voice agent and web bridge (laptop only), speech quality and answer
   correctness (offline evaluation), 4xx, load-balancer-generated 5xx (INFERRED), cost, low traffic (an alarm that
   needs 3 fallbacks can't fire on 2 lookups), and **everything since 11-26**.
7. **Sort our costs into three meters plus rent**, with real numbers: per call (a 5-minute Nova test ≈ $0.06–0.08,
   silence billed; one or two Bedrock KB searches per lookup, "a fraction of a cent"); per second while running
   (the graded SageMaker job, 319 s × $0.736/h = **$0.065**); per hour while it exists (ECS ≈ **$0.24–0.26/h ≈
   $5.6–6.1/day** with zero callers); and storage per GB-month (ECR $0.10, a secret $0.40 flat).
8. **Reconcile the five prices** ($50/month = the 1 vCPU plan; $2.50–3 = 2 vCPU without IPv4; $3–4 = with IPv4, the
   runbook's $3.3–3.8 row; $5.6–6.1 = the 4 vCPU that ran; ≈ $79–92 in total, INFERRED), say what the bill looks like
   (itemised by AWS service, not by project: our one service is three lines — ECS, EC2-Other/ELB, VPC IPv4 — and it
   carries no `project` tag), and explain why **budgets are smoke alarms, not sprinklers**: `AC215-Bedrock-Monthly`
   $30 and `AC215-SageMaker-Monthly` $40 e-mail the owner at 50/80/100 % and on the forecast; a $200 all-services
   budget exists (thresholds and recipient not recorded, INFERRED); nothing stops; no budget covers Fargate or load
   balancers — so probably nothing would have warned anyone that the service ran two weeks past grading.
9. **Run her own read-only cost checklist**: the two `AC215-*` budgets she can view; "is anything hourly running?"
   (ECS services, SageMaker jobs, endpoints); what still bills while idle (≈ $1–2/month, INFERRED). Know what needs
   Nadir (Cost Explorer, the $200 budget, credits, `AWS/Billing` metrics — which include production, so ask first),
   and the commands **never** to run although her role allows them (`set-alarm-state` e-mails the team;
   `put-dashboard`, `delete-alarms`, `delete-dashboards`, `sns publish`, `logs delete-log-group`).

---

## The hook

**Part 1 (S01): "A 200 OK can be a failure."** Two lookups side by side, same question (the season's YELLOW token,
"What is the income limit for MLTSS in New Jersey?"), same `200 OK` badge, same green `/health` light on the box.
Left: `rerank_status: "used"`. Right: `rerank_status: "fallback"`. On **both** sides the curated MLTSS card
($2,982) stays pinned on top — the curated pin runs *after* the rerank and doesn't look at `rerank_status`
(`retriever.py:555-562`, `pin_curated_first` `:333-336`), so a fallback never moves it. What differs is the two
cards **under** it: on the left in the fine-tuned model's order, on the right in Bedrock's order (swapped). One
honest line on screen: *"a named program is protected by the pin; an open question with no program would get Bedrock's
whole list"*. And the cost the caller *does* feel: on a timeout the answer arrives up to one second later
(`docs/milestone4/design.md:500-501`, "up to one more second before the answer"); the right panel's clock reads
≈ 1 s more. The caller can't tell why. The load balancer can't tell. ECS can't tell — its health check reads
`{"ok": true}` even when the model never loaded (`app.py:96`). Card: *"Every light is green. Somebody's answer just
got worse. What noticed?"* Then a plain receipt slides in from the right — "fell back: **1**", glowing RED — "a number
our own code writes down" (its real JSON form is revealed in S04).

**Part 2 (S10): "Five prices for one service."** A GOLD price tag flips through the team's own docs, one per beat:
"about $50/month" → "$1.70/day" → "$2.50–3/day" → "$3 to $4 a day" → "$5.6–6.1/day, $170–185 per 30 days". Card:
*"Same service. Which one is real — and why can only one person on the team check?"* A small padlocked door labelled
"Billing → Cost Explorer" shows one key: Nadir's.

---

## Prerequisites and links

| Before E10 | Why |
| --- | --- |
| **S2 E0** (the map) | the milestone ribbon; M3 is 11-04 → 11-12, the teardown 11-26 |
| **S2 E4** (the tool call and retrieve) | one lookup's path, two Bedrock searches, the reranker's 1,000 ms deadline and fallback |
| **S2 E7** (one training run) | the twin trick (`METRIC` lines → SageMaker metrics), the 319-second bill |
| **S2 E8** (ECR, ECS, Fargate) | what Express built (log group, `RollbackAlarm`), the 2 → 4 vCPU sizing, the taxi meter |
| **S2 E9** (one HTTPS request) | the load balancer, target group, status codes, the API key |
| Optional: S2 E5 (one badge) | the glass wall to production; why her view of money ends at two budgets |

**Course version (GREY tags; generic theory linked, not re-taught):**
- AC215 **L18** `ac215-l18-apis-frontend`: "alive vs ready" (`/healthz` vs `/readyz`) — our `/health` is *alive*, and
  `ok` stays true without the model: a readiness check would have failed instead (contrast, S01).
- AC215 **L14** `ac215-l14-serverless-deployment`: 28:53 "Clean up, and what serverless costs" — Cloud Run **scales
  to zero**; ECS Express does not (S12).
- AC215 **L22** `ac215-l22-kubernetes-cloud`: 26:00 "Logs, then scaling at two levels" (`kubectl logs` is the same
  diary idea).
- AC215 **L23** `ac215-l23-final-cicd`: running servers on AWS and paying for them while they idle (S12, one line).
- **No AC215 lecture covers CloudWatch, metrics, alarms or budgets**, so this episode carries its own definitions
  (S02's five `what_is` cards).
- Season 1 **E2**: the S3 Vectors vs OpenSearch Serverless cost beat (cents vs ~$175/month minimum) is the first time
  the series chose by cost; S15 calls back to it.

**Prepares:** E11 ("CI watches the code; the alarms watched the running service. A red check is an alarm on a commit",
`docs/milestone4/team-tasks/4-ci-github-actions.md:49-50`), E12 (the TF questions "how do you monitor it?" — for M4: "locally, by the compose health checks; in M3, CloudWatch,
deleted with the service" — and "what
does it cost?", answered in one breath each).

---

## Length and parts

~30 minutes final. Narration **~4,060 words** (Kokoro `af_heart`, speed 0.9 ≈ 174 wpm) ≈ 23 narration minutes;
× 1.3 for diagrams, terminal panels and ponder timers ≈ 30 minutes. Word budgets per scene are targets (±15 %).

- **Part 1 = S01–S09, "One lookup, watched"** (~2,160 words, ~16 min): the polite failure, the five words, one
  lookup's two lines, the EMF funnel, the dashboard, the average that lies, three tripwires, the e-mail, the light and
  the dark.
- **Part 2 = S10–S17, "One dollar, followed"** (~1,900 words, ~14 min): five prices, three meters, the reconciliation
  and what the bill looks like, smoke alarms not sprinklers (and who would have noticed), what still bills tonight, her checklist, recap.

The seam is the episode's own: Part 1 ends on the "light and dark" map with the whole lit side stamped **"deleted
11-26"** and one GOLD coin still spinning in the dark corner labelled "cost: not watched". The last line: *"Every one
of these watchers was built to notice a bad answer. None of them was built to notice money."* Part 2 opens on that
coin.

---

## Colours (season table, applied)

| meaning here | colour / shape |
| --- | --- |
| our code: the `retrieve` container (and `telemetry.py` inside it); `web` on the laptop | BLUE rounded box, "CONTAINER" tag; `telemetry.py` a small BLUE file glyph inside retrieve |
| the reranker inside retrieve | lighter BLUE box nested inside retrieve, "LIBRARY" |
| log lines (the diary) | GREY paper strips; stderr strips with a GREY left edge, stdout strips with a WHITE left edge (the stream is the edge colour, never a new hue) |
| the EMF JSON line | a WHITE paper strip with mono JSON; the `_aws` block outlined ORANGE (it is the instruction *to* AWS) |
| AWS managed pieces: CloudWatch Logs (log group cylinder), CloudWatch Metrics (gauges), the dashboard (a wall of gauges), alarms (smoke detectors), SNS (a mailing tray), Budgets (a GOLD-rimmed smoke detector), Cost Explorer (a padlocked ledger) | ORANGE boxes / icons with an "AWS" tag |
| our Fargate task | BLUE inside a dashed ORANGE microVM outline, "FARGATE TASK" |
| the AWS account boundary and the glass wall to production | ORANGE dashed outline; production behind frosted glass (callback to E5's `FencedBuilding`) |
| the laptop | GREY (kit `laptop()`) |
| network hops (ALB → task, task → Bedrock) | PINK arrows, used sparingly (E9 owns them) |
| the caller's question / the 80 characters in the log | YELLOW (and only the scripted MLTSS question, ever) |
| alarm state | `OK` WHITE, `ALARM` RED, `INSUFFICIENT_DATA` GREY — state words only; the detector itself stays ORANGE |
| money: coin slot, stopwatch, taxi meter, piggy bank (storage rent), every price tag | GOLD |
| failures: fallbacks, 5xx, the 503, the RED fallback deadline line | RED |
| INFERRED | PURPLE filled tag |
| deleted resources (service, task, ALB, URL, possibly the log group) | the thing's colour, dashed, RED stamp "deleted 11-26" |
| "in the dark" (not monitored) | a 60 % GREY scrim over that part of the map; never black (the parts still exist) |
| people | WHITE glyphs; on the calendar ribbon Caroline PINK (her lane only), Junyi `#9FB4FF`, Nadir GOLD-lane **only on the ribbon** — in Part 2 Nadir is a WHITE person glyph with a key, never GOLD, so GOLD always means money |

Never TEAL for containers. Console views are `illustration` only. JSON panels use the kit's `code_panel()`: keys WHITE,
the four metric names BLUE-underlined, `RerankMode` ORANGE-underlined (the dimension), values GOLD only when money.

---

## Running example

- **The lookup**: the season's YELLOW question, "What is the income limit for MLTSS in New Jersey?", answered by the
  curated passage "$2,982 per month in 2026". Through Part 1 it is one lookup on the deployed service, timed with the
  **real numbers of the README's 11-12 17:12 UTC lookup**: `latency_ms` 442, `rerank_mode` `cross_encoder`,
  `rerank_status` `used`, `rerank_latency_ms` 419, 3 passages (TEAM NOTES, the image
  `docs/milestone3/screenshots/deployed-service-curl.png`, which asked a different question — "Does JACC have an income
  limit?" — and is **never shown**: it holds the hostname). Say plainly once: "the timings are from a real lookup on
  12 November; the question is our usual one".
- **The late twin**: the same lookup with the reranker over its deadline: `RerankLatency` 1003, `RerankFallback` 1,
  `RerankError` `timeout: over 1000 ms`, 3 passages: the curated MLTSS card still pinned first, the two under it in
  Bedrock's order (illustrative timing, real code path).
- **The objects**: log group `/aws/ecs/default/ac215-retrieve-<suffix>` (Express chose the name; 30-day retention);
  namespace `CareOneX/Retrieve`; dashboard `AC215-CareOneX`; alarms `ac215-retrieve-5xx`,
  `ac215-retrieve-rerank-fallbacks`, `ac215-retrieve-rerank-latency-p95`; Express's `default/ac215-retrieve/RollbackAlarm`;
  SNS topic `ac215-alerts`; budgets `AC215-Bedrock-Monthly`, `AC215-SageMaker-Monthly` and the unnamed $200 one.
- **The clock**: the calendar ribbon zooms into **11-12, 00:02 → 17:22 UTC** (Part A commit → Part B results), with
  marks at 03:00:22 (test alarm), 03:18:53 (metrics build live) and 17:12 (the README lookup); then **11-26** (the
  meter switched off) and **11-30** (tonight).
- **The dollar**: one GOLD coin that rides Part 2 — dropped into the coin slot (a Nova call), clocked on the stopwatch
  (the training job), swallowed by the taxi meter (the ECS service), and finally dropped into the piggy bank (storage
  rent).
- **Placeholders**: `<TEAM_ACCOUNT_ID>`, `<SERVICE_URL>`, `<KB_ID>`, `<suffix>`, `<EPOCH_MS>` (the 13-digit
  millisecond timestamp is never printed in full).

---

## Visual set pieces (the 3Blue1Brown part)

Class names for `scenes/common.py`; shared ones go to `careonex_kit.py` in the season toolkit PR (V-J and V-K are
season set pieces; `FencedBuilding` V-E is reused from E5).

- **V-K · `EMFFunnel` (S03–S04; reprised S05, S09).** Left third: the BLUE `retrieve` box with a horizontal timeline
  bar inside it, split into a PINK-edged segment "search 442 ms" (`SearchLatency`) and a lighter-BLUE segment "rerank
  419 ms" (`RerankLatency`); a dotted side-lane under the bar labelled "curated search (in parallel)" that the bar's
  brackets do *not* cover. At the end of the bar, the function's last two lines light in a small `code_panel()`
  (`retriever.py:636-639`). Two strips leave the box through two numbered doors on its right edge: **door 2
  (stderr)** — a GREY strip carrying the human line, its tail `q='What is the income limit for MLTSS in New Jersey?'`
  in YELLOW; **door 1 (stdout)** — a WHITE strip carrying the EMF JSON, `_aws` outlined ORANGE. A third, thinner WHITE
  strip also leaves door 1 a beat later: the uvicorn access line `"POST /retrieve HTTP/1.1" 200`. All three drop into
  an ORANGE cylinder "CloudWatch Logs · /aws/ecs/default/ac215-retrieve-<suffix> · 30 days". Middle third: from the
  cylinder, a funnel labelled "EMF extractor (CloudWatch Logs)" accepts **only** the strip whose first character is
  `{` and whose `_aws` block is present: the GREY strip bounces off the funnel lip (it starts with `INFO`), the access
  line bounces off too. The EMF strip enters; inside the funnel the `_aws.Metrics` list acts as a stencil: four values
  are punched out of the top-level fields (`442`, `419`, `0`, `1`) and fall as four small ORANGE gauges labelled
  `SearchLatency`, `RerankLatency`, `RerankFallback`, `Lookups`, each with a little tag `RerankMode=cross_encoder`.
  Three fields that are not in the stencil (`RerankStatus`, `RerankError`, `Passages`) stay on the strip, which
  continues on to rest in the cylinder (searchable, "no metric cost"). Right third: a YELLOW speech bubble "question
  text" floats toward the funnel and gets a big RED ✗ — caption "never a metric: personal data, and a new paid metric
  per question". A small inset (GOLD) shows what *would* happen: one gauge splitting into a growing fan of gauges,
  each labelled with a different question, a coin on each. Finally a GREY tag on the funnel: "no SDK · no network call
  from our code · no permission in our code (the execution role ships every line)". A twin inset from E7 (`PrintToGraph`, 1/4 size, top-right): `METRIC val_ndcg5=0.937200` → regex
  funnel → SageMaker chart: "same trick, other format".
- **`FiveWords` (S02).** Five `what_is` cards dealt onto a table, each with an icon and our object under it: **log**
  (a diary page; our log group), **metric** (a thermometer with a time axis; `CareOneX/Retrieve · RerankLatency`),
  **alarm** (a smoke detector with three state lights `OK` / `ALARM` / `INSUFFICIENT_DATA`; `ac215-retrieve-rerank-fallbacks`),
  **notification** (a mailing tray with an envelope; SNS `ac215-alerts`), **dashboard** (a car dashboard of gauges;
  `AC215-CareOneX`). Then arrows snap between them in the order data flows: log → metric → alarm → notification, and
  metric → dashboard. One caption under all: "you read a diary; you graph a thermometer; a smoke detector shouts".
- **`DashboardGrid` (S05).** The 24-column grid of `deploy/monitoring/dashboard.json` **drawn to scale**: a 24×2 text
  box at the top, then four 6×6 panels (row 1, y = 2), three 8×6 panels (row 2, y = 8), one 24×6 panel (row 3,
  y = 14). Each panel appears as an empty frame with its exact title, then gets a tiny glyph of its source on its
  corner: row 1 BLUE (our EMF), row 2 ORANGE (`AWS/ApplicationELB`, `AWS/ECS`), row 3 ORANGE (`/aws/sagemaker/TrainingJobs`).
  The horizontal annotation lines appear on their panels: "p95 alarm 800" and RED "fallback deadline 1000" on rerank
  latency; "alarm 3" on fallbacks; "alarm 1" on 5xx. Then three big brackets on the left: "answered?" (row 2),
  "answered well?" (row 1), "trained well?" (row 3). A last beat fills the panels with the **shape** of the 11-12 data
  as `illustration` sketches traced from the team's PNG (`docs/milestone3/screenshots/cloudwatch-dashboard.png`): 2–3
  lookups per bin around 03:00 and 17:00; rerank latency ~600 → ~370 ms; fallbacks flat at 0; 5xx flat at 0; the
  load-balancer p95 with spikes to ~1.56 s around midnight–04:00 (deploys); CPU near 0 %, memory ~5–10 %; the training
  panel a single spike. Tag: "traced from the team's 11-12 image; not live".
- **`HundredDots` (S06).** p95 framed as a yes/no question: *"are more than 1 in 20 callers slow?"* A 10×10 grid of
  YELLOW dots, each a lookup. First the team's picture: 95 on a short bar at 300 ms, 5 on a long RED bar at 3,000 ms;
  an average needle on a horizontal ms ruler stops at **435 ms**, label "looks fine" — "but one caller in twenty
  waited three seconds" (`monitoring.md:71-72`). Then the lesson, reset to **90 / 10**: average **570 ms**, the WHITE
  p95 line ("95 of 100 are at or below this") sits at **3,000**. Dots walk back from the slow bar one at a time: the
  average needle drifts smoothly 570 → 543 → 516 → 489 → 462; the p95 line does **not** move — still 3,000 at 94 / 6.
  One more step past the line, to **96 / 4** (average 408): p95 drops to **300** in one jump. Caption: "the average
  slides; p95 flips exactly when the slow share crosses 1 in 20 — the line an alarm should watch". (The exact 95 / 5
  edge, where the answer depends on the percentile method, is left to exercise 6a.) Coda: the grid shrinks to
  **three** dots, the 11-12 03:15 bin: a small dot "≈ 571" (GREY, "lowest of the three post-deploy lookups,
  `deploy/retrieve/README.md:356`"), **590** (the middle one = p50), **612** — the p95 line lands on 612: "with
  three lookups, p95 is the worst of three".
- **`AlarmChain` (S07–S08).** Left: a metric line chart (rerank fallbacks per 5 minutes) cut into 5-minute buckets
  (boxes along the time axis), a dashed threshold at 3. Above it, a smoke detector (ORANGE) with three status lights.
  Tokens (RED dots = fallbacks) drop into buckets; a bucket that reaches 3 turns RED; the detector light goes `OK` →
  `ALARM`; an arrow carries a GOLD-free WHITE envelope to the SNS mailing tray "ac215-alerts", which fans it out to an
  inbox icon (a WHITE person glyph with a generic mailbox; **no address ever shown**). Variants used per alarm: the
  5xx detector watches a bar chart with threshold 1 and one bucket; the latency detector watches a p95 line with
  threshold 800 and needs **three RED buckets in a row** (a 15-minute fuse that resets if one bucket is under). The
  `notBreaching` beat: empty buckets drawn as dashed boxes that the detector reads as "fine" (WHITE light stays on).
  The 03:00:22 beat: a WHITE hand presses a test button on the 5xx detector ("set-alarm-state, reason 'test from
  Caroline'"), light → RED, one envelope travels, inbox count 1, then at 03:01:33 the light returns to WHITE `OK` by
  itself (the next evaluation). A counter under the tray: "published 1 · delivered 1 · failed 0".
- **`FallbackStopwatch` (S07).** A large stopwatch from 0 to 1,000 ms. The cross-encoder spins (a small lighter-BLUE
  gear) while the hand sweeps. Five tick marks light as the narration names them: **165 ms** (MacBook median, 31
  lookups), **559 ms** (4 vCPU median on Fargate), **800 ms** (the p95 alarm — an ORANGE tick), **976 ms** (2 vCPU
  median — a RED-ish tick), **1,000 ms** (the deadline, RED). When the hand passes 1,000: the gear is abandoned
  mid-spin (greyed), the passages exit in Bedrock's order, and one RED token `RerankFallback=1` drops into the alarm
  bucket of `AlarmChain`. A side beat: a **missing** model (an empty LIBRARY box): the hand doesn't even start (0 ms),
  token RED anyway — "the p95 alarm can't see this one; the fallback alarm can".
- **`LightAndDark` (S09).** The `design.md` system map, simplified: GREY laptop left (browser, `web` with the voice
  agent LIBRARY inside, Nova stream thick PINK double line to an ORANGE "Nova 2.5 Sonic"); ORANGE account boundary right
  with the ALB, the Fargate task `retrieve`, Bedrock KB, SageMaker; CloudWatch on top. A spotlight cone from CloudWatch
  lights: the ALB (5xx, response time), the task (CPU/memory), our EMF metrics inside retrieve, the SageMaker job.
  A **half-light** on the Bedrock KB (seen only through `SearchLatency`). The GREY scrim lands on: the laptop (voice
  agent, bridge — "terminal logs only"), the Nova line ("speech quality: offline evaluation"), the 4xx door of the ALB,
  a small "503 from the load balancer itself" speech balloon (PURPLE INFERRED), a GOLD coin labelled "cost", and a tiny
  traffic gauge reading "2 lookups" next to the fallback alarm ("can't reach 3"). Last beat: the whole lit side gets
  the RED dashed stamp **"deleted 11-26"**; the spotlight dims to a stub; a PURPLE tag on the dashboard and alarms:
  "may still exist, watching nothing (A11)".
- **V-J · `CostMeters` (S11–S12, S15; season build order: E5 shows the icons, E7 builds the stopwatch, E8 the taxi
  meter with the coin slot and piggy bank dim; E10 builds the coin slot and piggy bank and calls back the other two).** Four GOLD instruments on a dark panel, each with its own
  unit and one CareOneX object: (1) a **coin slot** "per call" — a Nova 2.5 Sonic call (a coin per second of open
  microphone, including silence: the coin keeps dropping while a WHITE "…" bubble shows nobody talking), and Bedrock
  KB searches (one coin per search; a lookup that names a program drops **two**); (2) a **stopwatch** "per second while
  running" — the SageMaker job: the hand runs 319 s and stops; the display reads **$0.065**; a ghost hand behind it
  shows the failed 11-04 job's 1,335 s ≈ $0.52; (3) a **taxi meter** "per hour while it exists" — Fargate $0.197 + ALB
  $0.023 + IPv4 $0.015–0.035 per hour, the "passengers" counter reading **0**; the display rolls $5.64–6.12/day, then
  fast-forwards 11-11 → 11-26 to "≈ $79–92" (PURPLE); at 11-26 the taxi pulls over (RED stamp) and the display
  freezes; (4) a **piggy bank** "rent per GB-month" (E8's instrument; never a shelf — the shelf is E8's metaphor for
  ECR itself) — coins for ECR images ($0.10/GB-month, ≈ $0.05/month), the secret (flat $0.40/month), log pages, S3,
  vectors. In S15 the panel dims except the piggy bank, which stays lit.
- **`PriceReconciler` (S13).** The five price tags from the hook stand in a row. Each gets pulled down onto a ruler
  with two axes: **size** (1 → 2 → 4 vCPU) and **what's on the receipt** (task · ALB · IPv4). $1.70/day snaps to "1
  vCPU, task + ALB (INFERRED)" and ×30 reads **$51** ≈ "$50/month"; $2.50–3 snaps to "2 vCPU, task + ALB" = **$2.93**;
  "$3–4" snaps to "2 vCPU + IPv4", and under it a GREY receipt line (not a sixth GOLD tag) prints "$3.3–3.8 — the
  runbook's own 2 vCPU row: the arithmetic behind TEAM_SETUP's $3–4"; "$5.6–6.1" snaps to "4 vCPU + IPv4" — the one that ran. A GOLD
  receipt prints the runbook's hourly lines: Fargate 4 vCPU/8 GB $0.197, ALB $0.023, IPv4 $0.015–0.035 → **$0.235–0.255
  per hour**. The "$50" tag then gets a gentle errata card.
- **`WhoSeesTheBill` (S14, S16).** The `FencedBuilding` from E5 with the glass wall. On the team's side: Conny (WHITE
  glyph) holding a small key that opens **two** GOLD-rimmed glass boxes, `AC215-Bedrock-Monthly` and
  `AC215-SageMaker-Monthly` ("ViewBudget: limit, actual, forecast"). A third box, the **$200 all-services budget**,
  behind frosted glass (name, thresholds and recipient unknown, PURPLE "probably not `AC215-*`; A3 / ask the owner").
  On the owner's side: the owner (WHITE glyph; Nadir by series context, E5 — the team docs say only "the owner") with
  the padlocked **Cost Explorer** ledger and the **credits** jar; the two `AC215-*` detectors' wires run to **the
  owner's** inbox only (`TEAM_SETUP.md:29`); the $200 detector's wire is drawn dashed PURPLE (recipient not recorded). A thin dotted line from Conny to an `AWS/Billing EstimatedCharges` gauge that sits *across* the glass
  wall, with a RED "ask first: includes production" sign.

---

## Journey tracker (top strip)

Part 1, one lookup's watch, seven hops, current one lit: **lookup → two lines → log group → funnel → four metrics →
dashboard / alarm → inbox**. Part 2, one dollar's route, six hops: **coin slot → stopwatch → taxi meter → piggy bank →
budget → who sees it**. S09 switches the strip to "in the light / in the dark", S17 to "recap".

---

## Scene plan

Each scene: **SHOW** (what is on screen, precise enough for a Manim author), **SAY (intent)** (the narration's plain
meaning; the script writes the words), **TOY** (the real code / config / JSON / command, quoted, `path:line` at
`b75a300`), **TAG**, and approximate seconds (words ÷ 174 × 60, plus animation). Every terminal panel is
`illustration` unless a capture replaces it; every console view is a schematic `illustration`.

### Part 1 · One lookup, watched

**S01 · 200 OK, worse answer (~270 words, ≈ 95 s) — `s01_hook.py` · `PolitelyWrong`.**
- SHOW: calendar ribbon, cursor on **11-12, M3** stamp. Split screen, two identical BLUE `retrieve` boxes inside dashed
  ORANGE Fargate outlines, each with a green dot on a little `/health` lamp. The YELLOW question enters both. Left
  returns `200 OK` (WHITE badge) with **three** passage cards (`top_k` 3, the running example), the MLTSS curated card
  on top, a small tag `rerank_status: used`. Right returns the same `200 OK` with the same three cards: the MLTSS
  curated card **still on top** (a small GREY pin glyph on it: "pinned after the rerank, `retriever.py:562`"), cards 2
  and 3 swapped (Bedrock's order), tag `rerank_status: fallback`, and a small clock reading ≈ 1 s later
  (`design.md:501`). A GREY caption: "with no program named, nothing is pinned and the whole list is Bedrock's order".
  A tiny chip "see E4": the voice side then re-sorts a non-reranked list, reviewed summary first, then newest first
  (`src/voice/careonex_voice/knowledge/retrieval.py:57-65`, `:101`, `:145`). Above both, three judges nod in turn: the **load balancer** ("200 — fine"),
  **ECS** ("/health ok — fine"), the **5xx counter** ("0 — fine"). Then a `code_panel()` of `app.py:91-99` with line 96
  highlighted: `if mode == "cross_encoder":  # ok stays true without the model: lookups still answer, in Bedrock's order`.
  Card: *"Every light is green. Somebody's answer just got worse. What noticed?"* A plain receipt slides in (WHITE
  paper, no JSON yet): "fell back: **1**", the 1 glowing RED — "a number our own code writes down" (S04 reveals the
  same receipt as its real EMF JSON). Last beat: three questions appear as
  three stacked labels: **Answered? · Answered well? · Trained well?** (`monitoring.md:14-16`).
- SAY (intent): the reranker was built to fail politely — if it's late or missing, retrieve shrugs, keeps Bedrock's
  order and answers 200. For our question the curated MLTSS card is pinned after the rerank, so it stays first either
  way; what slips is the order underneath, and on a timeout the caller waits up to a second longer. For an open
  question with no program, the whole list would be Bedrock's. That's a good design for callers (they never get an error) and a terrible one for anyone
  watching only "is it up". So the team watched three questions, not one. This episode follows one lookup into
  CloudWatch to see who answers each — and then follows one dollar to see who pays for all of it.
- TOY: `src/retrieve/careonex_retrieve/app.py:91-99`; `cross_encoder_reranker.py:33` (`DEFAULT_TIMEOUT_MS = 1000`),
  `:73` (`raise TimeoutError(f"over {self.timeout_ms} ms")`), `:92-93`, `:97-109` ("Never raises");
  `docs/milestone3/monitoring.md:9-16` (the three questions). The fallback record from `checks/e10_facts.sh`.
  The pin after the rerank: `retriever.py:539-552` (rerank or fallback), `:555-562` (`final = pin_curated_first(curated,
  passages, top_k)`), `:333-336`; curated groups from the program *or* the question text `:269-277` (alias `"mltss"`
  `:235`). The extra second: `docs/milestone4/design.md:500-501`. Voice re-sort: `knowledge/retrieval.py:57-65`, `:101`.
- TAG: READ IN CODE; TEAM NOTES (three questions); MEASURED (record); INFERRED (the 1003 ms timing is illustrative).
  Course version: AC215 L18 "alive vs ready".
- Born-on chip: `telemetry.py` and `deploy/monitoring/` born **11-12 00:02 UTC** (`9ff2c97`, "Monitoring (M3 objective
  4, Part A)…", Caroline's PINK lane).

**S02 · Diary, thermometer, smoke detector (~300 words, ≈ 115 s + 3 s quick check) — `s02_five_words.py` · `FiveWords`.**
- SHOW: `FiveWords` deals five cards, each with our object: **Log** — "a line of text with a time, kept in a log
  group" — `/aws/ecs/default/ac215-retrieve-<suffix>`, "30 days". **Metric** — "a named number over time, cut by
  labels" — `CareOneX/Retrieve · RerankLatency · RerankMode=cross_encoder`, "15 months, rolled up". **Alarm** — "a
  rule on a metric with three states" — `ac215-retrieve-rerank-fallbacks`. **Notification** — "what the alarm does" —
  SNS topic `ac215-alerts` → e-mail. **Dashboard** — "a saved page of graphs" — `AC215-CareOneX`. Arrows connect them in
  data order. Then the "three questions" labels from S01 slide over and attach: *answered?* → ALB metrics (built in by
  AWS), *answered well?* → our own metrics (we had to print them), *trained well?* → SageMaker metrics (E7's twin).
  Quick check card q1.
- SAY (intent): five words that sound alike. A log is the diary — everything written down, read when something went
  wrong. A metric is a thermometer — one number, again and again, drawn as a line. An alarm is the smoke detector —
  you don't watch it; it shouts. The notification is the shout reaching a person. A dashboard is the wall of gauges
  you glance at. AWS gives you some thermometers for free — the load balancer counts its own errors — but nobody at
  AWS knows what a "fallback" is. That one we had to measure ourselves.
- Quick check q1 (3 s): *"The alarm went off. Which of the five do you open to learn why?"* — "The diary: the log."
- TOY: `docs/milestone3/monitoring.md:20-28` (the "what we monitor" table with retention: 30 days; 15 months; "forever
  by default" for SageMaker); `README.md:241` ("CloudWatch: logs, per-lookup metrics, a dashboard, three alarms that
  e-mail the team").
- TAG: TEAM NOTES; definitions are the episode's own (no lecture covers CloudWatch).

**S03 · One lookup, two lines (~240 words, ≈ 95 s) — `s03_two_lines.py` · `EMFFunnel` (left third).**
- SHOW: the left third of V-K. The timeline bar inside retrieve: search 442 ms, rerank 419 ms, the dotted curated
  side-lane outside the brackets. Over the whole bar a WHITE total bracket: "the caller waited ≥ 861 ms (+ the curated
  join); only the load balancer's `TargetResponseTime` sees all of it". A one-line chip: "E9's ≈ 1,060 ms was the
  4 vCPU medians, measured from the client; this is one real lookup". `code_panel()` of `retriever.py:633-639`: the `log.info("retrieve %dms … q=%r", …,
  query[:80])` line highlighted GREY, then `telemetry.emit(result)` highlighted WHITE — "the last thing a lookup does".
  The two strips leave through **door 2 (stderr)** and **door 1 (stdout)**. The human strip reads (mono, wrapping):
  `INFO careonex_retrieve.retriever: retrieve 442ms (planning 0ms) mode=baseline status=not_requested searches=1 k=3
  filter=True hits=3 superseded=0 rerank=cross_encoder:used 419ms q='What is the income limit for MLTSS in New Jersey?'`
  with a PURPLE tag "reconstructed from the format string" and the `q='…'` tail in YELLOW; `filter=True` because the
  lookup names `program: MLTSS`, which becomes a metadata filter (`app.py:151`, `retriever.py:185-199`). A small GREY
  arrow under `retrieve 442ms`: "the search, not the whole wait". A tiny third strip, the access line, follows on door
  1. Then the **courier**: at the edge of the dashed Fargate outline a GREY "log driver" figure wearing E9's
  execution-role hat (chip "see E9") picks up all three strips and carries them to the cylinder — "our code only
  prints; the platform ships every line". A side counter on the cylinder: "24 h on 11-12: **14,566**
  lines scanned, **8** lookups" and a PURPLE note "most of the rest: health checks and access lines (A15 settles)".
- SAY (intent): one lookup prints twice. The first line is for people: how long, how many hits, and — at the very end —
  the first 80 characters of the question, for debugging. The second line is for machines. They leave through
  different doors: Python's logging writes to "standard error", a plain `print` writes to "standard output". And the
  442 in that first line is the search, not the whole wait: add the rerank and the caller waited at least 861. So who
  carries a print out of the container to AWS, if our code makes no network call? ECS's log driver: it collects both
  doors and ships them, under the execution role you met in E9 — the hat that "opens the logs". Both land in the same
  log group, kept 30 days. And the diary is mostly noise: in one day there were almost
  fifteen thousand lines for eight real lookups.
- TOY: `src/retrieve/careonex_retrieve/retriever.py:633-639`; `cli.py:214` (`logging.basicConfig(…, format="%(levelname)s
  %(name)s: %(message)s")`), `cli.py:24-27` (uvicorn `log_level="info"`); `src/retrieve/Dockerfile:4`
  (`PYTHONUNBUFFERED=1`), `:21-22`; `docs/milestone3/monitoring.md:22`, `:231-232` (14,566 records, 8 lookups);
  `docs/milestone3/monitoring.md:45-47` (the 80 characters, documented deliberately).
- TAG: READ IN CODE; MEASURED (stream defaults); TEAM NOTES (counts); INFERRED (the reconstructed line's middle
  fields; that both streams share one log stream; what the other lines are; that the ECS log driver ships stdout and
  stderr using the execution role — settled by A15's `@logStream` check and E9's role digest).
  Extra TOY: `retriever.py:66` comment (`rerank_latency_ms` is the rerank alone; `latency_ms` is the search), `:530`
  (`latency_ms` taken before the rerank at `:539-552`); `deploy/retrieve/README.md:51` (`awsLogsConfiguration`: Express
  creates a log group); `telemetry.py:3-4` ("no AWS permission in the app").

**S04 · The funnel: EMF (~280 words, ≈ 100 s + 8 s ponder) — `s04_funnel.py` · `EMFFunnel` (middle and right).**
- SHOW: the funnel beat of V-K exactly as specified: the GREY strip bounces off ("starts with `INFO`"), the access line
  bounces off, the WHITE EMF strip enters; the `_aws` stencil punches four gauges. Then a `code_panel()` of
  `telemetry.py:35-52` (the whole `emf_record`), and — callback "remember the red 1 from the start? here is its real
  form" — the real record printed as a terminal panel (MEASURED, timestamp masked):
  `{"_aws": {"Timestamp": <EPOCH_MS>, "CloudWatchMetrics": [{"Namespace": "CareOneX/Retrieve", "Dimensions": [["RerankMode"]], "Metrics": [{"Name": "SearchLatency", "Unit": "Milliseconds"}, {"Name": "RerankLatency", "Unit": "Milliseconds"}, {"Name": "RerankFallback", "Unit": "Count"}, {"Name": "Lookups", "Unit": "Count"}]}]}, "RerankMode": "cross_encoder", "SearchLatency": 442, "RerankLatency": 419, "RerankFallback": 0, "Lookups": 1, "RerankStatus": "used", "RerankError": null, "Passages": 3}`
  with a GOLD-free WHITE label "497 bytes". `telemetry.py:55-61` lights: `print(json.dumps(...), flush=True)` and the
  docstring "print, not logging: a logger prefix such as 'INFO:...' stops CloudWatch from parsing the line". Then the
  switch: `enabled()` (`:31-32`, `.strip() == "1"`) — `"1"` lights the line (spaces ignored), `"true"` does not (a RED
  ✗ on a sticky note `true`). Then the **dimension** beat (≈ 3 s): one `RerankLatency` gauge splits into two lines
  labelled `cross_encoder` (the cloud) and `none` (a laptop, if EMF were on there); caption "a dimension = one line per
  value; we have a handful" (`telemetry.py:37`). A mono card `alarms.sh:44`: `--dimensions
  Name=RerankMode,Value=cross_encoder` — "that's why each alarm names the value it watches". Then the RED ✗ on the
  question bubble and the GOLD fan inset — the same mechanism taken to absurdity. Then the "what is not counted" strip: three dashed BLUE paths
  that never reach `emit`: a **failed** lookup (Bedrock raises → `502 upstream_unavailable`, `app.py:152-158`), a
  `POST /rerank` (`app.py:114-135`), and **mock mode** (`app.py:140-141`). A fourth: a laptop `just up`, switch off
  ("`CAREONEX_EMF` is set in exactly one file: `express-service.json:16-17`"). **Ponder P1** timer. Last: the E7 twin
  inset ("same trick, other format").
- SAY (intent): CloudWatch has a trick called the Embedded Metric Format. If a log line is pure JSON and carries an
  `_aws` block that says "these fields are metrics, in this namespace, cut by this label", CloudWatch Logs pulls the
  numbers out by itself. Our code never calls an AWS API, never waits on the network, holds no permission of its own —
  the log driver from a minute ago carries the line, wearing the execution role. Our code just prints. A label like
  `RerankMode` is a dimension: one line on the graph per value, and we have only a handful. That's also why it's `print` and not the logger: one `INFO` in front and the line isn't JSON any more. Three
  fields ride along but aren't metrics — the status, the error reason, the passage count — searchable in the diary at no
  metric cost. And one thing is deliberately missing: the question. A question can carry a caller's age, county and
  income, and as a label every different question would become its own billed metric. Notice what never prints at all:
  a lookup that failed, a `/rerank` call, a mock lookup, and anything on your laptop.
- Say once, plainly (no timer): the caller's question reaches CloudWatch only in the diary line — its first 80
  characters, kept 30 days; the metric line never has it, and a test checks that.
- Ponder **P1** (8 s): *"A teammate wants to add `Program` as a second dimension. Fine? And `Question`?"* — "`Program`:
  a handful of fixed values, so a bounded number of extra metrics — a few at ≈ $0.30 a month each while published
  (`monitoring.md:193`); a judgement call. `Question`: no — personal data, and an unbounded number of paid metrics."
- TOY: `telemetry.py:1-9` (docstring incl. the privacy rule), `:21-28`, `:31-32`, `:35-52`, `:55-63`;
  `src/retrieve/tests/test_telemetry.py:9` (the test question "My mom is 82 in Middlesex County and makes $2,500 a
  month…" — shown as the thing that must *not* appear), `:33-35` ("Every metric and dimension named in the _aws block
  must be a top-level field, or CloudWatch drops it"), `:62-65` (`"true"` prints nothing), `:68-74`, `:77-82`;
  `deploy/retrieve/express-service.json:15-18`; `deploy/retrieve/README.md:356-357` ("within two minutes all four
  metrics were in CloudWatch"); `src/reranker/careonex_reranker/metrics.py:102-118` (the twin).
- TAG: READ IN CODE; MEASURED (record, 497 bytes, the switch, 9 tests pass); TEAM NOTES (two minutes); INFERRED (the
  extraction itself is CloudWatch's documented EMF behaviour, not visible in our repo).

**S05 · The dashboard (~190 words, ≈ 75 s) — `s05_dashboard.py` · `DashboardGrid`.**
- SHOW: `DashboardGrid` builds to scale; the text box's markdown appears verbatim: "CareOneX retrieve: is each lookup
  answered, and answered well?" … "A reranker fallback is not an error: the caller still gets Bedrock's order, so it
  shows here and not in the 5xx count." Each panel title lands, then its source glyph, then its "what a problem looks
  like" sentence fades in under it, held ≈ 4 s each (`monitoring.md:60-69`). The middle row gets a "see E9" chip with
  the receptionist and target-group icon: "target = our container, as the load balancer sees it". A small YELLOW sticky on the grid: `<LOAD_BALANCER>`,
  `<TARGET_GROUP>`, `<TRAINING_JOB>` — "placeholders in git; `sed` fills them at setup, so no ids live in the repo".
  Then the traced 11-12 shapes. Born-on chip: the dashboard created **11-12 ≈ 03:00 UTC** (Part B).
- SAY (intent): one page, three rows, one question each. The top row is ours: lookups, rerank time, fallbacks, Bedrock
  search time. The middle row is what AWS measures for free at the load balancer and the container — "target" just means our
  container, as the load balancer sees it. The bottom row is
  the training job from E7. And on 12 November it showed what a quiet test service looks like: a handful of lookups,
  rerank time well under the lines, zero fallbacks, zero errors.
- TOY: `deploy/monitoring/dashboard.json:2` (`"start": "-PT6H"`), `:5-10`, `:11-17`, `:18-32`, `:33-41`, `:42-52`,
  `:53-61`, `:62-69`, `:70-80`, `:81-91`; `docs/milestone3/monitoring.md:172-174` (the `sed` + `put-dashboard`), `:56-58`.
- TAG: READ IN CODE; TEAM NOTES; `illustration` (traced shapes, MEASURED by looking at the team's PNG).

**S06 · The average that lies (~190 words, ≈ 70 s + 3 s quick check) — `s06_percentiles.py` · `HundredDots`.**
- SHOW: `HundredDots` exactly as specified: 95/5 → average 435 ms ("looks fine", one in twenty waits 3 s); then 90/10
  walked back dot by dot — the average slides 570 → 462 while p95 holds at 3,000, then at 96/4 (average 408) p95 flips
  to 300. Then the coda with three dots (≈ 571, 590, 612) and the p95 line on 612. Then
  a callback: the rerank latency panel from S05 gets its two lines labelled "p50 = the middle lookup", "p95 = the slow
  one in twenty". Quick check q2.
- SAY (intent): why the dashboard draws p95 and not the average. Ninety-five lookups at 300 milliseconds and five at
  three seconds average out at 435 — sounds fine — but one caller in twenty waited three seconds. Think of p95 as a
  yes-or-no question: are more than one in twenty callers slow? Move slow dots back one by one: the average slides a
  little each time; p95 doesn't budge until the slow share crosses one in twenty, then it flips. That jump is the
  point — it's exactly the line you want an alarm to watch.
  One honest caveat for a quiet service: with three lookups in a five-minute bucket, "p95" is simply the slowest of
  three.
- Quick check q2 (3 s): *"Three lookups in a bucket: 571, 590, 612 ms. What is p95?"* — "612: the slowest one."
- TOY: `docs/milestone3/monitoring.md:71-72`; `:236` (the 03:15 bin: 3 lookups, p50 590, p95 612); dashboard
  `dashboard.json:23-24` (`{"stat": "p50"}`, `["...", {"stat": "p95"}]` — "`...` means same metric as above").
- TAG: TEAM NOTES (590 / 612 from `monitoring.md:236`; 571 from `deploy/retrieve/README.md:356`, "571–612 ms");
  MEASURED (arithmetic: 570 … 408, nearest-rank p95). The "`...`" meaning is INFERRED from the
  CloudWatch dashboard body format.

**S07 · Three tripwires (~230 words, ≈ 95 s + 3 s quick check) — `s07_tripwires.py` · `AlarmChain` + `FallbackStopwatch`.**
- SHOW: three ORANGE smoke detectors on a ceiling beam, each with its rule as a mono card (from the `DRY_RUN` output):
  `ac215-retrieve-5xx · HTTPCode_Target_5XX_Count · Sum ≥ 1 · 1 × 300 s`;
  `ac215-retrieve-rerank-fallbacks · RerankFallback · Sum ≥ 3 · 1 × 300 s`;
  `ac215-retrieve-rerank-latency-p95 · RerankLatency · p95 > 800 · 3 × 300 s`; all three `notBreaching`. The `AlarmChain`
  buckets demonstrate each in turn (1 bucket; 1 bucket at 3; three RED buckets in a row with one reset). Then
  `FallbackStopwatch`: the five ticks 165 / 559 / 800 / 976 / 1,000 ms light as named, the hand passes 1,000, the token
  drops. The 2 vCPU row of the runbook table (976 ms median, 4 of 20 fell back) flashes beside the 976 tick. Then the
  missing-model side beat. Then a 2×2 card **"which alarm catches which failure"**: slow model → p95 first, then
  fallbacks; missing model → fallbacks only; Bedrock failing → 5xx (`502`); task dead → *(blank; see S08)*. Quick
  check q3.
- SAY (intent): three tripwires. Any server error in five minutes. Three or more fallbacks in five minutes. And the
  early warning: rerank p95 above 800 milliseconds for fifteen minutes straight. Why 800? Because 1,000 is the cliff —
  past it the reranker is abandoned. 800 means "you're walking toward the edge". At 2 vCPU the median was 976 — on the
  edge — and one lookup in five fell off; that's the reason the service went to 4. And `notBreaching` means a quiet
  night is not a fire: no data, no alarm.
- Quick check q3 (3 s): *"The model folder is missing from the image. Which alarm fires?"* — "The fallback alarm —
  but only if three callers hit it within five minutes; on our real traffic, maybe never. Rerank latency is near
  zero, so p95 stays quiet." (Say the caveat aloud: on 11-12 the bins held 2–3 lookups, `monitoring.md:236-238`.)
- TOY: `deploy/monitoring/alarms.sh:26-49` (all three `put-metric-alarm` calls), `:8` (`DRY_RUN=1`), `:9`
  (re-running updates in place); `docs/milestone3/monitoring.md:79-85`; `deploy/monitoring/dashboard.json:26-29`
  (the 800 and 1000 lines); `deploy/retrieve/README.md:241-248` (2 vs 4 vCPU table); `docs/milestone3/monitoring.md:204-210`
  (165 ms median, 278 ms max, 31 lookups on a MacBook; 426 / 581 ms in Docker).
- TAG: READ IN CODE; MEASURED (`DRY_RUN` output, creates nothing); TEAM NOTES (timings).

**S08 · The e-mail, and the fourth alarm (~190 words, ≈ 70 s + 8 s ponder) — `s08_email.py` · `AlarmChain` (03:00:22 beat).**
- SHOW: the `AlarmChain` test beat with a mini clock reading **03:00:22 → 03:01:33**, counter "published 1 · delivered 1
  · failed 0", and a WHITE check "subscription confirmed (not `PendingConfirmation`)". A small inset: "confirm the
  e-mail AWS sends, or nothing is delivered". Then a fourth detector drops from the ceiling, different shape, labelled
  `default/ac215-retrieve/RollbackAlarm` ("Express built this one"): rule card "> 1 % of requests fail in 2 of 3
  one-minute windows; all 5xx; 4xx only from 5 a minute", wired not to the inbox but to a big UNDO lever on the canary
  track from E8 — "11-12 00:25 UTC: rolled back a deploy; retry at 00:33 went through". Then **Ponder P2**: the task box goes dark (dashed RED); the load
  balancer answers by itself with a RED `503` balloon; the camera pans across the three detectors — all stay WHITE `OK`.
- SAY (intent): Caroline proved the chain end to end without breaking anything: she forced the 5xx alarm into ALARM at
  three a.m., one e-mail arrived, and a minute later CloudWatch set it back by itself. There is a fourth alarm the team
  didn't write: Express Mode's own, which watches a new deploy and pulls it back if errors spike. It rolled back one
  deploy at 00:25 that night; a retry eight minutes later went through. The runbook doesn't say why — and it warns that
  malformed test calls can trip it and undo a good deploy. Either way, it e-mails no one: ours is the one that tells
  people.
- Ponder **P2** (8 s): *"The task dies. The load balancer answers 503 itself. Which of our three alarms fires?"* —
  "Probably none (INFERRED). The 5xx alarm counts errors the *container* returned, not the load balancer's own; the
  container is silent, so lookups and fallbacks have no data, and `notBreaching` reads silence as fine. It really
  happened in miniature: for 30 seconds after the first deploy, the URL answered an HTML 503 from the load balancer.
  But something *does* notice: ECS itself. With the service pinned at 1 task, it sees the dead task and starts a new
  one (E8's promise); the gap is a few minutes of HTML 503 that only `HTTPCode_ELB_5XX_Count` would count — and nobody
  watches that."
- TOY: `docs/milestone3/monitoring.md:186` (`set-alarm-state … --state-reason "test"`), `:227-230`, `:171-176`
  (topic, subscribe, "confirm the e-mail"); `deploy/retrieve/README.md:381-390` (RollbackAlarm, 00:25 rollback, 00:33 retry, `:390` "can trip the alarm and undo a good deploy"),
  `:223` and `:437` (the HTML 503 for ~30 s); `alarms.sh:29` (`HTTPCode_Target_5XX_Count`).
- TAG: TEAM NOTES; READ IN CODE (metric name); INFERRED (P2's answer: the ALB's own 5xx is a separate metric,
  `HTTPCode_ELB_5XX_Count`, that nothing watches; settle with A15).

**S09 · In the light and in the dark (~270 words, ≈ 95 s) — `s09_light_dark.py` · `LightAndDark`.**
- SHOW: `LightAndDark` as specified, beat by beat. On the voice side, a short terminal-style panel (`illustration`) of
  what the laptop *does* log, with no question in it: `voice rag mode=baseline expansion=not_requested searches=1
  retrieval_ms=442 hits=3` and a quoted comment from the code, "Avoid logging caller question or personal details".
  The bridge's `print("CareOneX voice bridge failed: …")` as a second line. Both labelled "docker compose logs, on a
  laptop: no CloudWatch". Then the RED "deleted 11-26" stamp and the PURPLE "may still exist, watching nothing (A11)"
  tag on the dashboard and alarms. A small M4 badge (your M4 work): "In M4 nothing ships to CloudWatch; the watchers
  are your compose health checks — and they ask the same *alive* question as ECS: `/health` returns 200
  (`docker-compose.yml:105-106`). A fallback stays green there too." Under it, GREY: "the M4 design doc still lists
  CloudWatch in the present tense (`design.md:267`); nothing new was built; M5 recreates the service — and would need
  the dashboard's load-balancer ids re-filled". Closing frame: the
  GOLD coin spinning in the dark corner, labelled "cost: not watched".
- SAY (intent): what was in the light: the load balancer, the container, our lookup numbers, the training job. What was
  in the dark: the whole voice side — it runs on your laptop and logs to your terminal, carefully without the question;
  how good the speech or the answer was — that's offline evaluation; 4xx errors like a bad key; the load balancer's own
  503s; very low traffic, where an alarm that needs three fallbacks can never count to three; and money. And since 26
  November, everything: the service was deleted, so the dashboard has nothing new to draw. In M4, the only watchers
  are the compose health checks you built, and they ask the same "alive?" question — a fallback is green there too.
  Every one of these watchers
  was built to notice a bad answer. None was built to notice money.
- TOY: `src/voice/careonex_voice/knowledge/retrieval.py:102-106`; `src/web/server.py:318`; `docs/milestone4/design.md:243-249`
  ("torn down on 2026-11-26 after M3 grading, because it bills by the hour"), `:267`; `docs/milestone3/monitoring.md:240-242`
  (only test traffic recorded); `docs/milestone4/team-tasks/5-integration-system-tests.md:642` (quality is evaluated
  offline).
- TAG: READ IN CODE; TEAM NOTES; INFERRED (the ALB-503 gap; whether dashboard/alarms survived; that M5 would need
  `LB_DIM`/`TG_DIM` re-derived — `monitoring.md:163-168` derives them from the live service).

### Part 2 · One dollar, followed

**S10 · Five prices (~120 words, ≈ 50 s) — `s10_five_prices.py` · `PriceReconciler` (tags only).**
- SHOW: Part 2 title card, the spinning GOLD coin from S09 lands. The five GOLD price tags flip in, each with its file
  path in GREY under it. Then the hook card and the padlocked Cost Explorer door with Nadir's key (WHITE glyph). A
  small GREY line: "M1: Bedrock budget · M3: SageMaker + ECS · M4: teardown (A7) and 'no new AWS'".
- SAY (intent): five prices for the same service, all written by our team. Before we decide which is real, we need to
  know how AWS charges at all — because it doesn't charge one way.
- TOY: the five quotes (see the conflict table above) with their paths.
- TAG: TEAM NOTES.

**S11 · The coin slot (~220 words, ≈ 85 s) — `s11_coin_slot.py` · `CostMeters` (meter 1).**
- SHOW: the coin slot. A Nova 2.5 Sonic call: a phone line (thick PINK double line from E3) with coins dropping at a
  steady rate the whole time it is open, including during a WHITE "…" silence bubble. A 1-second waveform turns into
  **25 tick marks**: "speech is cut into about 25 tokens a second; tokens are what is priced". The arithmetic card:
  "input $3 / million tokens · output $12 / million" → "5 minutes of open mic: 300 s × 25 × $3/M = **$0.0225**";
  a labelled assumption "say the agent talks 2 of the 5 minutes": "120 s × 25 × $12/M = **$0.036**" → "≈ $0.06" vs the team's table **$0.06–0.08 per
  5-minute test, $0.70–0.80 per hour**. Then the "Nova 2" fine print with a PURPLE note "priced for Nova 2; the default
  is 2.5 — the repo doesn't say if 2.5 costs the same". Then a lookup: one coin per Bedrock KB search; a lookup naming
  a program drops **two** (callback chip "see E4"), each "a fraction of a cent". Then one bigger coin
  dropped not by a caller but by the pipeline: a GOLD "ingestion job" coin falls when `just run` (kb-sync) ends, with
  the team's warning on a card: *"starts billed Knowledge Base ingestion jobs"* (`TEAM_SETUP.md:9-10`) and a PURPLE
  note "priced by the embedding work per document; the repo gives no figure". Last: a tiny GREY `127.0.0.1` door on
  the laptop's retrieve with the compose comment — "anyone on the network could … spend Bedrock money" (a port choice
  is a cost choice).
- SAY (intent): the first meter is a coin slot: you pay per use. Nova cuts speech into about twenty-five tokens a
  second, and tokens are what is priced — and our page streams the microphone the whole call, so silence costs too.
  About two cents listening, about four cents talking: a five-minute test is six to eight cents. Bedrock
  search is billed per query; a lookup is one or two. And one coin is dropped by us, not by callers: every pipeline
  run ends by starting a Knowledge Base ingestion job, which is billed, which is why the team asks before anyone runs
  `just run` on the shared account. Nothing bills here when nobody calls — which is why the team
  could leave the Knowledge Base standing all term.
- TOY: `TEAM_SETUP.md:657-668`; `TEAM_SETUP.md:9-10` (the ingestion-job warning); `src/kb-sync/careonex_kb/cli.py:46`
  (`sync` "start ingestion"); `README.md:461` ("A 5-minute voice test costs under $0.10"); `src/retrieve/API.md:55-57`
  ("a fraction of a cent"); `tests/integration/test_bridge_to_retrieve.py:88-91` (two searches for a named program);
  `deploy/retrieve/README.md:236` ("20 of them cost a few cents at most"); `docker-compose.yml:101-102`.
- TAG: TEAM NOTES; READ IN CODE; MEASURED (arithmetic); INFERRED (2.5 pricing; the ingestion job's price per run,
  settle on the AWS Bedrock pricing page or the bill's Bedrock line on a day the pipeline ran).

**S12 · The stopwatch and the taxi (~120 words, ≈ 50 s + 3 s quick check) — `s12_meters.py` · `CostMeters` (meters 2–3).**
- SHOW: the stopwatch (built in E7, called back here) runs 319 s and stops at **$0.065**; the ghost hand for the
  failed 11-04 job (1,335 s ≈ $0.52, RED: "trained fine, crashed writing results"). Then E8's taxi meter returns as a
  **callback only** (no re-build): "passengers: 0", the display already reading $5.64–6.12/day, chip "see E8". A GREY
  course-version tag: "Cloud Run can scale to zero (AC215 L14, 28:53) — ECS Express can't". Quick check q4. The answer
  animates: the stopwatch's $0.065 coin next to a stack of ≈ $40 (one idle week) — a tall GOLD column; label "≈ 600×".
- SAY (intent): the second meter is a stopwatch: SageMaker rents you a GPU by the second and stops when the job ends.
  Our graded training run took 319 seconds — six and a half cents. The third you met in E8: the taxi meter, about six
  dollars a day with nobody calling. Put them side by side.
- Quick check q4 (3 s): *"The training job has ended, the ECS service is still up, nobody calls for a week. Which
  meters are still running?"* — "Only the taxi (plus rent): about $40 for the week, ≈ 600× the whole training run."
- TOY: `docs/milestone3/training-run.md:16-17` (`ml.g4dn.xlarge`, $0.736/h, 319 s, "about $0.07"); `TEAM_SETUP.md:655`
  (per second; g5 ≈ $1.41/h); `docs/milestone3/monitoring.md:128-136` (1,335 billed GPU seconds); `deploy/retrieve/README.md:59-67`.
- TAG: TEAM NOTES; MEASURED (arithmetic: $0.0652; $39.48–42.84; 605–657×); INFERRED (the $0.52 uses the g5 rate
  quoted for the smoke job). Course version: AC215 L14, 28:53.

**S13 · Five prices, one service (~380 words, ≈ 140 s) — `s13_reconcile.py` · `PriceReconciler` + a bill schematic.**
- SHOW: `PriceReconciler` as specified: the five GOLD tags snap onto the size × receipt ruler; the $51 arithmetic; the
  $2.93 arithmetic. Under "$3–4" a GREY **receipt line** (not a sixth GOLD tag) prints "$3.3–3.8/day — the runbook's
  own 2 vCPU row: the arithmetic behind TEAM_SETUP's $3–4". Then the runbook's receipt (per hour → per day → per 30
  days). Then the calendar ribbon: the taxi starts **11-11 23:04 UTC** at 2 vCPU; **resized at 23:23**; the old 2 vCPU
  task drains at **23:32** (both billed for ~8 minutes, a sliver on the ribbon); runs to **11-26** (hour unknown,
  PURPLE); display **≈ $79–92**. A GOLD-rimmed card "the M4 task file already said so": *"the team plan's 'about
  $50/month' is lower than your own runbook, so check which size you left running"* (`3-one-command-mock-mode.md:966-968`).
  Errata card on "$50/month" (three files).
  **What the bill looks like** (`illustration`, schematic, no real numbers): a Cost-Explorer-like table *by AWS
  service*, not by project. Most rows frosted (production). Three GOLD rows light up for our one taxi: **ECS**
  (Fargate), **EC2-Other / ELB** (the load balancer), **VPC** (public IPv4) — one service, three lines on the bill. At
  the bottom a GREY line "credits applied". Then a PURPLE tag: "our training job carries the tag `project=ac215`
  (`launch.py:316`); the ECS service carries no tag (`express-service.json`), so its lines can only be separated by
  dates, not by a filter (A14). M5 fix: tag the service." Last beat: "who could check the real number?" — the padlocked
  Cost Explorer door; one key, the owner's.
- SAY (intent): the five prices aren't five opinions; they're three sizes and two shopping lists. The fifty-dollar
  figure is the one-vCPU plan: a dollar seventy a day, times thirty. "Two fifty to three" is two vCPU without the
  public addresses; "three to four" is two vCPU with them — the runbook's own row says three-thirty to three-eighty.
  And five-sixty to six-ten a day is what actually ran: four vCPU, after the 976-millisecond test. Two weeks of that is
  roughly eighty to ninety dollars — a guess from dates and list prices. Why only a guess? Because the real bill is
  itemised by AWS service, not by our project: our one service shows up as three lines, mixed in with production's, and
  nothing on it says "CareOneX". Only the owner can open it. Reading a cost table is mostly asking two questions: which
  size, and what's on the receipt.
- TOY: `docs/milestone3/iam/m3-request/README.md:49`; `docs/milestone3/team-tasks/README.md:190`;
  `docs/milestone4/team-tasks/README.md:306`; `docs/milestone3/team-tasks/2-deployment-ecs-express.md:219-221`;
  `TEAM_SETUP.md:729-731`; `deploy/retrieve/README.md:16` ("2 vCPU until 2026-11-11 23:23 UTC"), `:57-75`, `:294-302`
  (23:23:04 update, 23:23:52 new task, 23:32:05 old task stopped); `docs/milestone4/team-tasks/3-one-command-mock-mode.md:964-969`;
  `src/reranker/careonex_reranker/launch.py:316` (`Tags`: `project=ac215`, `component=reranker`);
  `deploy/retrieve/express-service.json` (`grep -i tag` finds only the image tag, MEASURED).
- TAG: TEAM NOTES; READ IN CODE (tags); MEASURED (arithmetic; the `grep`); INFERRED (which estimate the $50 came from;
  the teardown hour; the total; that the bill splits our service into those three service lines — settled by A14).

**S14 · Smoke alarms, not sprinklers (~360 words, ≈ 135 s + 8 s ponder) — `s14_budgets.py` · `WhoSeesTheBill` + GOLD smoke detectors.**
- SHOW: three GOLD-rimmed smoke detectors: `AC215-Bedrock-Monthly` **$30** (born 09-29, M1 stamp), `AC215-SageMaker-Monthly`
  **$40** (born 11-04, M3 stamp; small GREY note "planned: $20"), and an unnamed **$200 all-services** detector.
  The two `AC215-*` detectors each have four ticks: 50 %, 80 %, 100 % actual, 100 % forecast (TEAM NOTES,
  `TEAM_SETUP.md:29`, `:651-655`). The $200 detector's ticks are drawn **dashed PURPLE with a "?"**: the repo records
  only that it exists — no thresholds, no recipient, no creator (INFERRED; A3 / ask the owner). A spend bar fills the
  Bedrock detector; at each tick an envelope flies — to **the owner's** inbox only. At 100 % nothing else happens: a
  sprinkler head on the ceiling stays dry, a RED card "a Budget alerts; it does not stop calls by itself". Then the
  gap: the taxi meter is *not* under the Bedrock or SageMaker detectors — only under the $200 one ("no budget covers
  Fargate or load balancers; the $200 all-services budget is the only alert", `TEAM_SETUP.md:731`).
  **Who would have noticed?** The calendar ribbon 11-12 → 11-26 with the runbook's sticky note "deploy shortly before
  grading and delete it right after" (`deploy/retrieve/README.md:72-73`); the ECS spend bar grows beside the $200
  detector and stops at **≈ $79–92**. PURPLE dashed ticks "*if* it used the same 50 / 80 / 100 % as ours: $100 /
  $160 / $200" — the bar stops under the first one. PURPLE note: "whether the account-wide total (production,
  Bedrock) or the forecast crossed it — and who it e-mails — is not in the repo: A3 / A14". **Ponder P3** timer here.
  Then `WhoSeesTheBill`: Conny's key opens the two `AC215-*` boxes (`budgets:ViewBudget` on `budget/AC215-*`); the
  $200 box behind frosted glass; the owner's ledger.
- SAY (intent): AWS Budgets is the money version of an alarm. Two have the course's name on them: thirty dollars for
  Bedrock, forty for SageMaker; each e-mails the account owner at fifty, eighty and a hundred percent, and when the
  month's forecast crosses the line. There's also a two-hundred-dollar budget for everything; the team notes don't say
  who set it or when it e-mails. That's all. It's a smoke alarm, not a sprinkler: nothing turns off. Now the useful
  question: the runbook said "delete right after grading", and the taxi ran for two weeks. Would anything have told
  anyone? Not our four alarms — they watch answers, not money. Not the two course budgets — they don't cover the taxi.
  Only the catch-all, and our taxi alone never reached even half of two hundred. So probably nobody's alarm, ours or
  the owner's, saw it — a guess we can't check from here. And your view: you can read two of the three, and none of
  the bill.
- Ponder **P3** (8 s): *"The taxi ran 11-12 → 11-26. On 11-20, which of our 4 alarms or 3 budgets could have e-mailed
  anyone about it?"* — "Only the $200 catch-all, and only if the whole account's spend or forecast crossed its first
  threshold — the taxi alone was under $100 (INFERRED; A3 / A14). None of the alarms watch money."
- TOY: `TEAM_SETUP.md:29` (the two `AC215-*` budgets, thresholds "to the owner"; "The account also has a $200/month
  all-services budget"), `:651-655`, `:731`; `docs/milestone3/SAGEMAKER_SETUP.md:103-106` ($20 planned; "inside the
  team's $200/month all-services budget"); `deploy/retrieve/README.md:72-73`;
  `docs/milestone3/iam/as-built/ac215-permission-set.json:399-402` (`"Action": "budgets:ViewBudget"`, `"Resource":
  "arn:aws:budgets::<TEAM_ACCOUNT_ID>:budget/AC215-*"`); `docs/milestone3/iam/as-built/README.md:63`
  (`ce:GetCostAndUsage` not granted).
- TAG: TEAM NOTES (the two `AC215-*` budgets, their thresholds and recipient "the owner"; the $200 budget's existence);
  READ IN CODE (policy); INFERRED (PURPLE: the $200 budget's name, thresholds, recipient and creator; whether it fired;
  that "the owner" is Nadir — series context from E5, not stated in these lines; settled by A3 / asking him).

**S15 · What still bills tonight (~280 words, ≈ 105 s) — `s15_idle.py` · `CostMeters` (piggy bank) + E5's atlas, coin view.**
- SHOW: `CostMeters` dims except the piggy bank. Four GOLD rent tags drop in, each with an evidence tag; those whose
  existence is not confirmed carry a PURPLE "if it still exists (A11/A16)": the secret `ac215/retrieve-api-key`
  (**$0.40/month flat**, created 11-12 02:02); the three CloudWatch alarms (≈ $0.10 each per month; PURPLE); the
  **SageMaker log groups that never expire** (a page stack that only grows; the retrieve group expires lines after 30
  days); the S3 knowledge bucket with **versioning** (old copies kept: a box with ghost boxes behind it). Everything
  else collapses into one GREY "cents or free" bundle with small labels: ECR images (≈ $0.05/month per 547 MB image),
  S3 Vectors ("cents" vs OpenSearch Serverless ~$175/month — season 1 E2 chip), DVC snapshots, the dashboard, the
  cluster `default`, task-definition revisions, IAM roles, the SNS topic, the budgets. A total tag: **"≈ $1–2 a
  month"** (PURPLE). Then the "not idle" list, all at zero tonight: ECS service (deleted), SageMaker jobs (ended),
  endpoints (never created). Last beat: custom metrics — "billed per metric-hour only while something publishes;
  nothing publishes now" (PURPLE).
- SAY (intent): after the taxi stopped, what's left is rent. The secret, forty cents a month whether anyone reads it or
  not. Alarms, ten cents each, if they survived. The training logs have no expiry date, so they only grow. The data
  bucket keeps every old version of every file. Everything else is cents or free. All together, roughly a dollar or two
  a month — a guess you can check yourself, next.
- TOY: `deploy/retrieve/README.md:75`, `:404`, `:414`, `:425-430` (teardown keeps the repository);
  `docs/milestone3/monitoring.md:26`, `:189-196`; `src/reranker/README.md:215-216` (14 `METRIC` names are custom
  metrics); `src/data/careonex_data/buckets.py:75` (versioning); `snapshots.dvc:4` (152,816,156 bytes);
  `src/kb-sync/README.md:26-27`; `docs/milestone3/iam/as-built/README.md:44` (cluster `default`, free);
  `TEAM_SETUP.md:732-733` (task-definition revisions free, owner removes).
- TAG: TEAM NOTES; READ IN CODE (versioning); INFERRED (existence after teardown; the $1–2 total; that idle custom
  metrics don't bill).

**S16 · Your cost checklist (~270 words, ≈ 100 s + 8 s ponder) — `s16_checklist.py` · `WhoSeesTheBill` + terminal panels.**
- SHOW: three columns, **at most three commands each** on screen. **"You can, read-only, free"** (WHITE): the two
  `aws budgets describe-budget … --query` calls (a 3-row table: limit / actual / forecast, values blurred until
  captured; `export ACCT=$(…)` with a RED "never echo" sticky); `aws ecs list-services --cluster default` (expect
  none); `aws sagemaker list-training-jobs --status-equals InProgress` (expect 0). **"Ask the owner (Nadir)"**
  (WHITE glyph with key): Cost Explorer by service for 11-11 → 11-26 (settles $79–92); the $200 budget;
  `AWS/Billing EstimatedCharges` ("includes production: ask first"). **"Never, even though your role allows it"**
  (RED): `cloudwatch set-alarm-state` (e-mails the team), `cloudwatch delete-alarms`, `secretsmanager
  get-secret-value`. A card under the columns: "full checklist: `exercises.md`, exercise 5" (it also covers ECR,
  the secret's metadata, alarms and log groups, always with a prefix). A GREY card: CareOneX `AGENTS.md` rule 3 —
  "Ask before anything that costs money or creates, changes or deletes AWS resources. Read-only `describe`, `list`
  and `get` calls are fine, except those that print secrets (rule 2)." **Ponder P4** timer. Final beat: M4 lens — "M4
  added no AWS; the one AWS action in M4 was switching the taxi off (A7, your task)".
- SAY (intent): here's what you can check tonight in two minutes, without asking anyone and without costing anything:
  the two budgets you're allowed to read, and whether anything that bills by the hour is running. Three things need
  the owner: the real bill, the big budget, and the account-wide billing number — which includes the production
  business, so ask before you look. And a short list of commands your role *can* run but you never should: they look
  harmless and e-mail the whole team, delete the watchers, or print a secret.
- Ponder **P4** (8 s): *"Your role is allowed to run `aws cloudwatch set-alarm-state`. Why is it still not
  read-only?"* — "Allowed is not harmless: it changes an alarm's state, and the alarm's action e-mails everyone on
  `ac215-alerts` — exactly what Caroline's 03:00 test did on purpose."
- TOY: `docs/milestone3/iam/as-built/ac215-permission-set.json:298-311` (`MetricsRead`), `:313-334`
  (`CourseAlarmsAndDashboards`: `PutMetricAlarm`, `DeleteAlarms`, `SetAlarmState`, `PutDashboard`, `DeleteDashboards`),
  `:347-357` (`CourseLogGroups`: `logs:*`), `:378-381` (`CourseAlertTopics`: `sns:*`), `:399-402`; CareOneX
  `AGENTS.md:37-42` (rule 3, full sentence at `:42`); `docs/milestone4/team-tasks/3-one-command-mock-mode.md:971-984`
  (A7's read-only check, "don't `echo "$SVC"`"); `deploy/retrieve/README.md:412-413`.
- TAG: READ IN CODE (policy); TEAM NOTES; CAPTURED LIVE (only if A2/A11/A16 are run, with date).

**S17 · Recap (~150 words, ≈ 60 s + "Test yourself") — `s17_recap.py` · `RecapStrip`.**
- SHOW: the two journey strips side by side, each hop re-lit with one object: *lookup → two lines → log group → funnel →
  four metrics → dashboard / alarm → inbox*; *coin slot → stopwatch → taxi meter → piggy bank → budget → who sees it*. Then
  the "Test yourself" card (questions below).
- SAY (intent): one lookup prints two lines; one of them becomes four numbers, a graph, a tripwire and an e-mail — and
  none of it notices money. One dollar can be spent three ways: per call, per second, per hour while something exists;
  and the cheapest-looking thing, a small computer waiting for callers, was the expensive one.
- TAG: —.

---

## Word budget

| scene | words | scene | words |
| --- | --- | --- | --- |
| S01 PolitelyWrong | 270 | S10 Five prices | 120 |
| S02 FiveWords | 300 | S11 Coin slot | 220 |
| S03 Two lines | 240 | S12 Stopwatch and taxi | 120 |
| S04 Funnel (EMF) | 280 | S13 Reconcile + the bill | 380 |
| S05 Dashboard | 190 | S14 Budgets + who would have noticed | 360 |
| S06 Hundred dots | 190 | S15 What still bills | 280 |
| S07 Tripwires | 230 | S16 Checklist | 270 |
| S08 E-mail + fourth alarm | 190 | S17 Recap | 150 |
| S09 Light and dark | 270 | | |
| **Part 1** | **2,160** | **Part 2** | **1,900** |

Season-plan chapters → scenes: ch.1 (250) = S01 (270); ch.2 (300) = S02; ch.3 (450) = S03 + S04 (520); ch.4 (350) =
S05 + S06 (380); ch.5 (400) = S07 + S08 (420); ch.6 (250) = S09 (270); ch.7 (450) = S10 + S11 + S12 (460, incl. the
Part 2 hook; S12's taxi is a callback to E8); ch.8 (400) = S13 (380, incl. the bill schematic; its hook moved to S10);
ch.9 (300) = S14 (360, incl. "who would have noticed"); ch.10 (350) = S15 (280); ch.11 (350) = S16 (270); ch.12
(150) = S17.

Total ≈ **4,060 words** ≈ 23.3 narration minutes at 174 wpm → ≈ 30 minutes final (four 8-second ponder timers, four
3-second quick checks, set-piece builds and terminal panels). Part 1 ≈ 16 min, Part 2 ≈ 14 min. **If the script
runs long, trim in this order:** S03's 14,566-lines counter; S05's traced-data beat (keep the grid and the three
brackets); S11's `127.0.0.1` port-as-cost beat; S15's GREY "cents or free" bundle (keep the four rent tags); S08's
503 anecdote (keep the ponder). **Never trim** S04's funnel, S06's slide-versus-flip, S07's stopwatch, S13's
reconciler and bill, S14's "who would have noticed" or S16's "never" column: they are the episode.

---

## Pause-and-ponder moments

Four timed ponders (8 s, YELLOW timer) and four untimed quick checks (a card for ~3 s, answered in the next sentence):
a question about every 2 minutes (`AGENTS.md` gate 3), within the AC215 density of 3–5 timed ponders. The timed ones
ask for transfer, not recall of the previous sentence. Times are approximate final times within each part.

| # | scene (≈ time) | kind | question (as on the card) | answer said after |
| --- | --- | --- | --- | --- |
| q1 | S02 (P1 ≈ 3:20) | quick | "The alarm went off.\nWhich of the five do you open to learn why?" | The log: the diary says why; the metric only says how much. |
| **P1** | S04 (P1 ≈ 6:40) | timed | "A teammate wants to add `Program` as a second dimension.\nFine? And `Question`?" | `Program`: a handful of fixed values, a bounded number of extra metrics (≈ $0.30/month each while published) — a judgement call. `Question`: no — personal data, and an unbounded number of paid metrics. |
| q2 | S06 (P1 ≈ 9:10) | quick | "Three lookups in a bucket: 571, 590, 612 ms.\nWhat is p95?" | 612: with three lookups, p95 is the slowest one. |
| q3 | S07 (P1 ≈ 11:20) | quick | "The model folder is missing from the image.\nWhich alarm fires?" | The fallback alarm — but only if three callers hit it within five minutes; on our real traffic, maybe never. Rerank latency is near zero, so p95 stays quiet. |
| **P2** | S08 (P1 ≈ 12:50) | timed | "The task dies. The load balancer answers 503 itself.\nWhich of our three alarms fires?" | Probably none of ours (INFERRED): the 5xx alarm counts the container's errors, and silence is `notBreaching`. But ECS notices: it replaces the task (E8), and the gap is a few minutes of HTML 503 that only `HTTPCode_ELB_5XX_Count` would count — and nobody watches that. |
| q4 | S12 (P2 ≈ 3:20) | quick | "The training job has ended, the service is still up,\nnobody calls for a week. Which meters are still running?" | Only the taxi (plus rent): ≈ $40 for the week, ≈ 600× the whole training run. |
| **P3** | S14 (P2 ≈ 8:30) | timed | "The taxi ran 11-12 → 11-26. On 11-20, which of our\n4 alarms or 3 budgets could have e-mailed anyone about it?" | Only the $200 catch-all, and only if the whole account's spend or forecast crossed its first threshold; the taxi alone stayed under $100 (INFERRED; A3 / A14). No alarm watches money. |
| **P4** | S16 (P2 ≈ 12:30) | timed | "Your role is allowed to run `set-alarm-state`.\nWhy is it still not read-only?" | Allowed is not harmless: it changes an alarm's state and the alarm e-mails everyone on `ac215-alerts`. |

(The old quick check "the secret or the 547 MB image — which costs more per month?" moved to `exercises.md`, with
exercise 5.)

## Recap: "Test yourself" (S17; answers in `exercises.md`)

1. Name the five words (log, metric, alarm, notification, dashboard) and our object for each.
2. One lookup prints two lines. Which door (stdout or stderr) does each leave by, which one becomes metrics, and why is
   it `print` and not `logging`?
3. List the four metrics, the namespace and the one dimension. Which three fields ride along without being metrics?
4. Give three kinds of request that never produce an EMF line.
5. Why is the question never a metric dimension? Where *does* part of it end up, and for how long?
6. The dashboard has three rows. Which question does each row answer, and which row could AWS give us without any code?
7. 95 lookups at 300 ms and 5 at 3 s: what is the average? Start from 90 / 10 and move slow lookups back one at a
   time to 96 / 4: what does the average do, and when does p95 change?
8. State the three alarm rules. Why 800 ms? What does `notBreaching` mean? Which alarm catches a missing model?
9. Name four things that were *not* monitored, and why the dashboard draws nothing new since 11-26.
10. Put each on a meter: a Nova call, a Bedrock search, the training job, the ECS service, an ECR image, the API-key secret.
11. Explain how "$50/month" and "$5.6–6.1/day" can both come from honest arithmetic.
12. What happens when a budget reaches 100 %? Who gets the e-mail? Which meter had no budget of its own?
13. Two read-only cost checks you can run yourself; one thing only Nadir can see; one command your role allows that you
    must never run.

---

## Exercises (for `exercises.md`; on her laptop, exact commands)

Run from the root of a clone of `milestone4`. **Exercises 1–3 and 6 need no AWS and are free.** **Exercise 4 calls real
Bedrock: two Knowledge Base searches, a fraction of a cent.** **Exercises 5 and 7 are read-only AWS and free** (Logs
Insights in exercise 7's optional part scans at most a few MB: fractions of a cent). None creates, changes or deletes
anything in AWS. Before 4, 5 and 7: `aws sso login --profile careonex-team && export AWS_PROFILE=careonex-team
AWS_DEFAULT_REGION=us-east-1`. **Never paste raw AWS output anywhere**: the commands below mask the account id.

1. **Build the EMF line yourself (offline, free).** Load `telemetry.py` as a plain file and feed it the 11-12 numbers,
   then a late reranker:
   ```bash
   python3 -B - src/retrieve/careonex_retrieve/telemetry.py <<'PY'
   import importlib.util, json, sys, types
   spec = importlib.util.spec_from_file_location("telemetry", sys.argv[1]); t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
   ok   = types.SimpleNamespace(rerank_mode="cross_encoder", latency_ms=442, rerank_latency_ms=419,  rerank_status="used",     rerank_error=None,                    passages=[1, 2, 3])
   late = types.SimpleNamespace(rerank_mode="cross_encoder", latency_ms=455, rerank_latency_ms=1003, rerank_status="fallback", rerank_error="timeout: over 1000 ms", passages=[1, 2, 3])
   for r in (ok, late):
       d = t.emf_record(r); d["_aws"]["Timestamp"] = "<EPOCH_MS>"; print(json.dumps(d, indent=1))
   PY
   ```
   Questions: which keys are listed under `Metrics`? Which top-level keys are not metrics? Where would the question go
   if someone added it — and what would that cost?
2. **Run the nine telemetry tests (offline, free).** `uv run --directory src/retrieve pytest -q tests/test_telemetry.py`
   → `9 passed`. Then read `test_nothing_printed_unless_exactly_one` and `test_question_never_in_the_record` and say in
   one sentence each what they protect.
3. **Read the three alarms without creating them (offline, free).** `DRY_RUN=1` prints the commands and replaces the
   account id; `ACCOUNTID` is a dummy word, not a number:
   ```bash
   DRY_RUN=1 ACCT=ACCOUNTID LB_DIM=app/LB/id TG_DIM=targetgroup/TG/id bash deploy/monitoring/alarms.sh | tr ' ' '\n' | grep -A1 -E -- '^--(alarm-name|metric-name|statistic|extended-statistic|period|evaluation-periods|threshold|comparison-operator|treat-missing-data)$'
   ```
   Questions: which alarm needs 15 minutes? Which one uses `>` instead of `≥`? What is the namespace of the 5xx alarm,
   and why isn't it ours?
4. **See the two lines and the two doors (local; real Bedrock; a fraction of a cent).** Make a throwaway override
   *outside* the repo, start retrieve with EMF on, make one lookup, then split the container's two streams:
   ```bash
   T=$(mktemp -d); printf 'services:\n  retrieve:\n    environment:\n      CAREONEX_EMF: "1"\n' > "$T/emf.yml"
   docker compose -f docker-compose.yml -f "$T/emf.yml" up --build --wait retrieve
   curl -s localhost:8080/retrieve -H 'content-type: application/json' \
     -d '{"query":"What is the income limit for MLTSS in New Jersey?","program":"MLTSS","top_k":3}' | jq 'del(.knowledge_base_id) | {latency_ms, rerank_mode, rerank_status, n: (.passages|length)}'
   C=$(docker compose ps -q retrieve)
   echo "--- stdout: the EMF line";    docker logs "$C" 2>/dev/null | grep '"_aws"' | tail -1
   echo "--- stdout: the access line"; docker logs "$C" 2>/dev/null | grep 'POST /retrieve' | tail -1
   echo "--- stderr (the human line)";     docker logs "$C" 2>&1 >/dev/null | grep 'retrieve [0-9]*ms' | tail -1
   docker compose down; rm -rf "$T"
   ```
   Expected: an EMF line with `"RerankMode": "none"`, `"RerankLatency": 0`, `"RerankFallback": 0` on stdout (locally
   the reranker is off), and the human line with your question on stderr. Then repeat with `-f docker-compose.mock.yml`
   added (no AWS, free) and check `docker logs "$C" 2>/dev/null | grep -c '"_aws"'` → **0**: mock lookups never reach
   `retrieve()`, so they emit nothing (INFERRED from `app.py:140-141`; this is capture L-E10a). The `grep`s matter: the
   compose health check calls `/health` every 5 s (`docker-compose.yml:105-109`), so a plain `tail` of stdout would
   show mostly `GET /health` access lines.
5. **Your cost checklist (read-only AWS, free).** Run it, then answer: is anything hourly running? What still rents?
   ```bash
   export ACCT=$(aws sts get-caller-identity --query Account --output text)   # never echo it
   for b in AC215-Bedrock-Monthly AC215-SageMaker-Monthly; do
     aws budgets describe-budget --account-id "$ACCT" --budget-name "$b" \
       --query 'Budget.{name:BudgetName,limit:BudgetLimit.Amount,actual:CalculatedSpend.ActualSpend.Amount,forecast:CalculatedSpend.ForecastedSpend.Amount}' --output table
   done
   echo "hourly: ECS services";        aws ecs list-services --cluster default --query 'length(serviceArns)'
   echo "hourly: training jobs";       aws sagemaker list-training-jobs --status-equals InProgress --query 'length(TrainingJobSummaries)'
   echo "hourly: processing jobs";     aws sagemaker list-processing-jobs --status-equals InProgress --query 'length(ProcessingJobSummaries)'
   echo "hourly: endpoints";           aws sagemaker list-endpoints --query 'length(Endpoints)'
   echo "rent: ECR bytes";             aws ecr describe-images --repository-name ac215-retrieve --query 'sum(imageDetails[].imageSizeInBytes)'
   echo "rent: secret";                aws secretsmanager describe-secret --secret-id ac215/retrieve-api-key --query '{name:Name,created:CreatedDate}'
   echo "rent: alarms";                aws cloudwatch describe-alarms --alarm-name-prefix ac215- --query 'MetricAlarms[].[AlarmName,StateValue]' --output table
   echo "rent: log groups";            aws logs describe-log-groups --log-group-name-prefix /aws/ecs/default/ac215 --query 'logGroups[].[retentionInDays,storedBytes]'
   ```
   Note: `list-services --cluster default` counts services in the shared default cluster; expect 0 (the A7 check in
   `3-one-command-mock-mode.md:977` filters by `ac215-retrieve`). If anything here is AccessDenied, that is a fact about
   your role, not an error to work around. One more, on paper: which costs more per month right now, the secret or
   one 547 MB image? (The secret: $0.40 flat vs about $0.05.)
6. **Do the arithmetic (offline, free).** In Python: (a) the average and nearest-rank p95 of 90 × 300 + 10 × 3000 through 96 × 300 + 4 × 3000;
   then the knife edge, 95 × 300 + 5 × 3000, with nearest-rank and with `numpy.percentile` (300 vs 435: why?); (b) the runbook's per-hour rows → per day for 2 and 4 vCPU, with and without IPv4; (c) $1.70 ×
   30; (d) 14.0–15.0 days × the 4 vCPU day; (e) 319 s × $0.736/h, and one idle week divided by it. Compare with
   `checks/e10_facts.sh`.
7. **Did the watchers survive the teardown? (read-only AWS, free.)**
   ```bash
   aws cloudwatch list-dashboards --dashboard-name-prefix AC215 --query 'DashboardEntries[].[DashboardName,LastModified]'
   aws cloudwatch describe-alarm-history --alarm-name ac215-retrieve-5xx --history-item-type StateUpdate --max-records 10 \
     --query 'AlarmHistoryItems[].[Timestamp,HistorySummary]' --output table
   aws cloudwatch list-metrics --namespace CareOneX/Retrieve --query 'Metrics[].[MetricName,Dimensions[0].Value]' --output table
   ```
   Questions: is the 11-12 03:00:22 test still in the history? Does any alarm show a real `ALARM` between 11-12 and
   11-26? (Optional, fractions of a cent: in the console, Logs Insights query 1 from `monitoring.md:93-100` over
   11-12 → 11-26, if the log group still exists.) **Do not** run `get-dashboard` on camera: its body holds the load
   balancer ids.

---

## Needs a live capture (Conny runs these; read-only; raw output to `references-private/`, only redacted copies committed, tag CAPTURED LIVE + date)

All optional: every scene works without them, using `illustration` panels and TEAM NOTES. All free unless noted.
Season tasks A2, A11, A12, A14 are this episode's; A15–A17 are new here; L-E10a/b are local.

| Task | Scene | Command (read-only, `AWS_PROFILE=careonex-team`) | What to capture | Mask before commit |
| --- | --- | --- | --- | --- |
| **A2** | S14, S16 | the two `describe-budget` commands of exercise 5 | name, limit, actual, forecast for each, and the date | `--account-id "$ACCT"` from a variable; check the output has no 12-digit number |
| **A3** | S14 | `aws budgets describe-budgets --account-id "$ACCT" --query 'Budgets[].BudgetName'` | the expected `AccessDeniedException` — or, if it succeeds, *only the count* and whether any name is not `AC215-*` (settles the $200 budget's visibility); plus, **asked of the owner**, not run: the $200 budget's thresholds, recipient and whether it fired in November | mask 12-digit numbers in the error; never commit non-`AC215` names |
| **A11** | S08, S09, S15, ex. 7 | `aws cloudwatch list-dashboards --dashboard-name-prefix AC215`; `aws cloudwatch describe-alarms --alarm-name-prefix ac215- --query 'MetricAlarms[].[AlarmName,StateValue,StateUpdatedTimestamp]' --output table`; `aws cloudwatch describe-alarms --alarm-name-prefix default/ac215-retrieve --query 'MetricAlarms[].[AlarmName,StateValue]'`; `describe-alarm-history` (ex. 7); `aws logs describe-log-groups --log-group-name-prefix /aws/ecs/default/ac215 --query 'logGroups[].[retentionInDays,storedBytes,creationTime]'` | do the dashboard and our 3 alarms still exist? did `RollbackAlarm` and the log group die with the service? is the 03:00:22 test in the history? any real ALARM 11-12 → 11-26? | ARNs (strip with `--query`); the log-group suffix → `<suffix>`; **never** `sns list-subscriptions-by-topic` |
| **A12** | S05 | `aws cloudwatch get-metric-widget-image --metric-widget '{"metrics":[["CareOneX/Retrieve","RerankLatency","RerankMode","cross_encoder",{"stat":"p95"}]],"start":"-P30D","period":3600}' --output text --query MetricWidgetImage \| base64 --decode > rerank-p95-30d.png` | 30 days of rerank p95 as a PNG (replaces the traced sketch, if it shows 11-12 → 11-26 traffic) | look at the image: no ids expected; GetMetricWidgetImage is billed per request in fractions of a cent (INFERRED) |
| **A14** | S13 | **Ask Nadir first.** A Cost Explorer view filtered by service, 11-11 → 11-27 (ECS, EC2-Other/ELB, VPC public IPv4, CloudWatch, SageMaker, Bedrock), or permission to read `AWS/Billing` | the real M3 total, to replace "≈ $79–92 (INFERRED)" | production figures never committed; only the `ac215` service lines, rounded |
| **A15** (new) | S03, S08 | Logs Insights on the retrieve log group, if it still exists: `fields @timestamp, @logStream, @message \| filter @message like /retrieve \d+ms/ or ispresent(Lookups) \| sort @timestamp desc \| limit 6`; then `stats count() by (@message like /GET \/health/)` over 24 h on 11-12; and `aws cloudwatch list-metrics --namespace AWS/ApplicationELB --metric-name HTTPCode_ELB_5XX_Count --query 'length(Metrics)'` | the real human line next to its EMF line (same `@logStream`? settles the stream claim); what the other ~14,558 lines are; whether ELB-generated 5xx metrics exist for our LB | **blur the question text** in every human line unless it is a teammate's test question; mask task ids and the log-group suffix; Logs Insights scans cost fractions of a cent |
| **A16** (new) | S15 | the "rent" lines of exercise 5 plus `aws secretsmanager describe-secret --secret-id ac215/wandb-api-key --query Name` and `aws ecr describe-images --repository-name ac215-train-smoke --query 'length(imageDetails)'` | what still rents tonight, to replace the PURPLE "if it still exists" tags | secret ARNs (never printed by these `--query`s); never `get-secret-value` |
| **A17** (new) | S08 | `aws sns get-topic-attributes --topic-arn "arn:aws:sns:us-east-1:$ACCT:ac215-alerts" --query 'Attributes.[SubscriptionsConfirmed,SubscriptionsPending]'` | whether the e-mail subscription is still confirmed (for M5) | the topic ARN is built from `$ACCT`; output is two numbers only |
| **L-E10a** | S04 | exercise 4 in mock mode: `grep -c '"_aws"'` → 0 | "mock emits nothing" as a fact, not an inference | nothing |
| **L-E10b** | S03 | exercise 4 against real Bedrock: the stdout / stderr split | a real local EMF line and human line, for the terminal panels | `jq 'del(.knowledge_base_id)'` on the response; the question is the scripted MLTSS one |

**Never for this episode:** `set-alarm-state` (it e-mails the team — the 03:00:22 test is shown from TEAM NOTES, never
re-run), `put-dashboard`, `put-metric-alarm`, `delete-*`, `sns publish`/`subscribe`, `logs put-retention-policy`,
`get-secret-value`, `describe-training-job` without `--query`, `get-dashboard` on camera (load-balancer ids),
`sns list-subscriptions-by-topic` (e-mails), unfiltered `describe-log-groups` / `describe-load-balancers` (production
names), `aws ce …` without Nadir's yes (each call costs $0.01 and the role is expected to be denied), anything naming a
`careonex*` resource.

---

## Glossary of new terms (one intuitive sentence each)

- **Monitoring**: answering "is it working, and working well?" while nobody is looking.
- **CloudWatch**: AWS's monitoring building — it keeps the diaries, the thermometers, the smoke detectors and the gauge
  wall.
- **Log line**: one printed sentence with a time stamp; a diary entry.
- **Log group**: the folder of diaries for one program (`/aws/ecs/default/ac215-retrieve-<suffix>`).
- **Log stream**: one notebook in that folder — one per running task or training container.
- **Retention**: how long lines are kept before shredding (30 days for retrieve; forever by default for SageMaker).
- **stdout / stderr**: a program's two output doors — "standard output" and "standard error"; on ECS the log driver
  collects both and ships them to the same log group.
- **Log driver**: the part of ECS that carries a container's stdout and stderr to CloudWatch Logs, using the task's
  execution role (E9); our code never talks to CloudWatch itself (INFERRED detail; A15).
- **Logs Insights**: Ctrl-F plus a calculator for a log group; billed by the data it scans.
- **Metric**: a named number recorded again and again, so it can be drawn as a line.
- **Namespace**: the drawer a metric lives in (`CareOneX/Retrieve` is ours; `AWS/ApplicationELB` is AWS's).
- **Dimension**: a label that splits one metric into separate lines (`RerankMode=cross_encoder`); every distinct value
  is a separately billed metric.
- **Custom metric**: a metric our code produces rather than one AWS publishes for free.
- **EMF (Embedded Metric Format)**: a pure-JSON log line with an `_aws` block that tells CloudWatch "these fields are
  metrics"; a receipt the accountant reads automatically.
- **Statistic**: how the raw values in a time bucket are boiled down to one point (Sum, Average, Maximum, p50, p95).
- **Period**: the width of each time bucket (300 seconds = 5 minutes for all our alarms).
- **p50 / p95**: the value half / 95 % of lookups are faster than; p95 is "how slow is the slow one in twenty".
- **Dashboard**: a saved page of graphs, like a car's dashboard.
- **Alarm**: a rule on a metric with three states, `OK`, `ALARM` and `INSUFFICIENT_DATA`; a smoke detector.
- **Evaluation periods**: how many buckets in a row must break the rule (3 × 5 min for the latency alarm) — smoke for a
  while, not one burnt toast.
- **`notBreaching`**: "no data counts as fine"; a quiet night is not a fire.
- **SNS (Simple Notification Service)**: a mailing list for machines; an alarm posts once, every confirmed subscriber
  gets it.
- **Subscription confirmation**: the link an e-mail subscriber must click before anything is delivered.
- **`HTTPCode_Target_5XX_Count`**: server errors our container returned, counted at the load balancer.
- **`HTTPCode_ELB_5XX_Count`**: server errors the load balancer produced itself (e.g. no healthy task); nothing of ours
  watched it.
- **`TargetResponseTime`**: how long the container took to answer the load balancer — the whole request, both searches
  and the rerank.
- **Fallback**: serving Bedrock's order because the reranker was missing, failing or late; a substitute teacher.
- **`RollbackAlarm`**: Express Mode's own alarm that undoes a canary deploy if errors spike; it notifies no one.
- **Per-call pricing**: you pay per use (Nova seconds, Bedrock searches); nothing when nobody calls.
- **Per-second pricing**: you rent a machine by the second while a job runs (SageMaker training).
- **Per-hour while it exists**: you pay for something being *there*, used or not (the Fargate task, the load
  balancer, public IPv4) — a taxi meter.
- **GB-month**: storage rent: one gigabyte kept for one month (ECR $0.10).
- **Scale to zero**: a service that shuts its machines when idle and costs nothing then (Cloud Run can; ECS Express
  can't).
- **AWS Budgets**: a spending threshold that e-mails the owner at set percentages; a smoke alarm, not a sprinkler.
- **Forecast alert**: a budget e-mail sent when AWS *predicts* the month will cross the line.
- **Cost Explorer**: the account's itemised bill by service and day; only the owner can open ours.
- **Credits**: prepaid AWS money (course credits) that the bill draws down; teammates can't see them.
- **Billing metrics (`AWS/Billing EstimatedCharges`)**: the whole account's estimated bill as a CloudWatch metric —
  including production.

---

## Misconceptions to address

| Misconception | Correction (and where) |
| --- | --- |
| "200 OK means the answer was good." | A fallback is a 200 in Bedrock's order; `/health` says ok even with no model. (S01) |
| "The app sends metrics to CloudWatch with an API call." | It only prints a JSON line; CloudWatch Logs extracts the numbers. No SDK, no network call and no permission *in our code*; ECS's log driver ships the line under the execution role (E9). (S03, S04) |
| "Logs and metrics are the same thing." | A log is text you read; a metric is a number you graph and alarm on. EMF is a line that is both. (S02, S04) |
| "`CAREONEX_EMF=true` turns it on." | Only the value `1` (surrounding spaces ignored, `.strip() == "1"`); a test proves `"true"` prints nothing. (S04) |
| "My laptop runs also report to the dashboard." | `CAREONEX_EMF` is set only in `express-service.json`; `just up` and `just demo` emit nothing, and nothing local goes to AWS. (S04, S09) |
| "Failed lookups show up in `Lookups`." | The line is printed only at the end of a *successful* `retrieve()`; failures are 502s, seen (if at all) in the 5xx metric. (S04) |
| "We never store the caller's question." | Not in metrics — but its first 80 characters are in the human log line, kept 30 days; the team documents this. The voice side's log line omits it. (S03, S04, S09) |
| "An average latency of 435 ms is fine." | One caller in twenty can be waiting 3 s; that's why the dashboard and alarm use p95. (S06) |
| "No alarm means nothing is wrong." | `notBreaching` reads silence as fine; a dead task (ALB 503) or low traffic can keep every alarm `OK`. (S07–S09) |
| "The monitoring watches the voice call." | Only retrieve on ECS and SageMaker training; the voice agent and bridge log to a laptop terminal. (S09) |
| "The dashboard is live today." | The service was deleted on 11-26; the top two rows can draw nothing new. (S09) |
| "The expensive part of M3 was the GPU." | The graded GPU job cost $0.065; the idle service cost ≈ $6 a day — ≈ 600× more per week. (S12) |
| "$50/month is what the service cost." | That was the 1 vCPU estimate; the 4 vCPU that ran was $5.6–6.1/day. (S13) |
| "A budget stops spending at the limit." | It e-mails the owner; nothing stops. (S14) |
| "A budget would have warned us about the ECS service." | No budget covered Fargate or load balancers except the $200 catch-all, whose thresholds and recipient the repo doesn't record; the taxi alone stayed under $100, so probably nothing fired (INFERRED, A3/A14). (S14) |
| "Deleting the service means we pay nothing now." | Rent continues: images, the secret, alarms, logs (SageMaker's never expire), versioned S3, vectors: ≈ $1–2/month (INFERRED). (S15) |
| "Commands that start with `aws cloudwatch` are read-only." | `set-alarm-state`, `put-dashboard`, `delete-alarms` are allowed to your role and change things (and e-mail the team). (S16) |
| "I can look at the bill in Cost Explorer." | Teammates have no `ce:*`; `README.md:461` works only for Nadir. (S16) |

---

## SOURCES (every on-screen fact)

Paths are in the CareOneX repo at `milestone4` @ `b75a300` unless marked (video) for the Explainer_Videos repo.

| # | On-screen fact | Source | Tag |
| --- | --- | --- | --- |
| 1 | `/health` stays `ok` without the model | `src/retrieve/careonex_retrieve/app.py:91-99` (line 96 comment) | READ IN CODE |
| 2 | 1,000 ms default deadline | `src/retrieve/careonex_retrieve/cross_encoder_reranker.py:33` | READ IN CODE |
| 3 | `TimeoutError("over N ms")`; reasons `model_not_loaded: …`, `timeout: …`, `scoring_failed: …` | `cross_encoder_reranker.py:73`, `:86-94` | READ IN CODE |
| 4 | Fallback keeps Bedrock's order, never raises | `cross_encoder_reranker.py:97-109`; `retriever.py:540-543` | READ IN CODE |
| 5 | Three questions: answered / answered well / trained well | `docs/milestone3/monitoring.md:9-16` | TEAM NOTES |
| 6 | Owner Caroline; M3 objective 4; README objective row | `docs/milestone3/monitoring.md:3`; `README.md:241` | TEAM NOTES |
| 7 | Part A commit `9ff2c97` 11-12 00:02 UTC; Part B results `564a129` 11-12 17:22 UTC | `git log --all -- telemetry.py deploy/monitoring docs/milestone3/monitoring.md` | MEASURED |
| 8 | What-we-monitor table, retention 30 days / 15 months / forever | `docs/milestone3/monitoring.md:20-28` | TEAM NOTES |
| 9 | The human log line format and `query[:80]`; `telemetry.emit(result)` last | `src/retrieve/careonex_retrieve/retriever.py:633-639` | READ IN CODE |
| 10 | logging format `%(levelname)s %(name)s: %(message)s`; uvicorn `log_level="info"` | `src/retrieve/careonex_retrieve/cli.py:214`, `:24-27` | READ IN CODE |
| 11 | basicConfig → stderr; uvicorn access → stdout, default → stderr | Python stdlib; uvicorn 0.54.0 `LOGGING_CONFIG` (`checks/e10_facts.sh`) | MEASURED |
| 12 | Both streams in one log group / stream | AWS awslogs behaviour | INFERRED (A15) |
| 13 | `PYTHONUNBUFFERED=1`; entrypoint `careonex-retrieve serve` | `src/retrieve/Dockerfile:4`, `:21-22` | READ IN CODE |
| 14 | 14,566 records, 8 lookups in 24 h; the three bins (590/612; 367/388; 325/419) | `docs/milestone3/monitoring.md:231-242` | TEAM NOTES |
| 15 | Other lines are mostly health checks / access lines | reasoning from uvicorn access logging + ALB health checks | INFERRED (A15) |
| 16 | Question's first 80 chars kept, documented | `docs/milestone3/monitoring.md:45-47` | TEAM NOTES |
| 17 | The 11-12 lookup: 442 ms, cross_encoder, used, 419 ms, 3 passages | `docs/milestone3/screenshots/deployed-service-curl.png` (never shown: hostname); monitoring digest §9 | TEAM NOTES (image read by the digest author) |
| 18 | EMF record JSON for that lookup; 497 bytes; the late record | `telemetry.emf_record` run offline (`checks/e10_facts.sh`) | MEASURED |
| 19 | Docstring: no permission, no library; privacy rule | `src/retrieve/careonex_retrieve/telemetry.py:1-9` | READ IN CODE |
| 20 | `ENV`, `NAMESPACE`, four metrics with units | `telemetry.py:21-28` | READ IN CODE |
| 21 | On only for `"1"` (after `.strip()`) | `telemetry.py:31-32`; `src/retrieve/tests/test_telemetry.py:62-65`; MEASURED (`"true"` → 0 lines) | READ IN CODE + MEASURED |
| 22 | `emf_record` fields incl. non-metric `RerankStatus`, `RerankError`, `Passages` | `telemetry.py:35-52` (comment `:48`) | READ IN CODE |
| 23 | `print`, not logging; never breaks a lookup | `telemetry.py:55-63` | READ IN CODE |
| 24 | Every metric/dimension must also be top-level "or CloudWatch drops it" | `test_telemetry.py:33-35` | READ IN CODE |
| 25 | The test question never appears | `test_telemetry.py:9`, `:77-82` | READ IN CODE |
| 26 | 9 telemetry tests pass | `uv run … pytest -q tests/test_telemetry.py` (venv outside the repo) | MEASURED |
| 27 | `CAREONEX_EMF=1` only in the deployed service | `deploy/retrieve/express-service.json:15-18`; `git grep` | READ IN CODE + MEASURED |
| 28 | CloudWatch extracts EMF (mechanism) | AWS EMF documentation; team: "within two minutes all four metrics were in CloudWatch" `deploy/retrieve/README.md:356-357` | INFERRED + TEAM NOTES |
| 29 | Metrics build deployed 03:08:21 → 03:18:53 UTC 11-12 | `deploy/retrieve/README.md:342-354` | TEAM NOTES |
| 30 | Failed lookup → 502, no EMF | `app.py:152-158` | READ IN CODE |
| 31 | `/rerank` and mock mode never call `retrieve()` | `app.py:114-135`, `:140-141` | READ IN CODE |
| 32 | Mock + EMF override resolves to `CAREONEX_EMF: "1"`, `CAREONEX_MOCK: "1"` | `docker compose config` (`checks/e10_facts.sh`) | MEASURED |
| 33 | SearchLatency = main search + fusion; curated search joined after rerank | `retriever.py:438-440`, `:530`, `:539-552`, `:555-557` | READ IN CODE |
| 34 | Two Bedrock searches when a program is named | `tests/integration/test_bridge_to_retrieve.py:88-91` | READ IN CODE |
| 35 | Twin: `METRIC name=value` + regex | `src/reranker/careonex_reranker/metrics.py:102-118` | READ IN CODE |
| 36 | Dashboard layout, titles, stats, annotations, placeholders | `deploy/monitoring/dashboard.json:1-93`; 8 metric widgets (`grep -c`) | READ IN CODE + MEASURED |
| 37 | Text box markdown | `dashboard.json:8` | READ IN CODE |
| 38 | `sed` placeholders then `put-dashboard` | `docs/milestone3/monitoring.md:172-174` | TEAM NOTES |
| 39 | "What a problem looks like" per panel | `docs/milestone3/monitoring.md:60-69` | TEAM NOTES |
| 40 | The traced 11-12 shapes | `docs/milestone3/screenshots/cloudwatch-dashboard.png` (no ids; looked at 2026-11-30) | MEASURED (by eye), drawn as `illustration` |
| 41 | 95/5 → 435 ms; 90/10 → 570, p95 3,000; 94/6 → 462, p95 3,000; 96/4 → 408, p95 300; 3 dots 571 / 590 / 612 → p95 612 | `docs/milestone3/monitoring.md:71-72`, `:236`; `deploy/retrieve/README.md:356`; arithmetic | TEAM NOTES + MEASURED |
| 42 | `"..."` means "same as previous" in dashboard JSON | CloudWatch dashboard body format | INFERRED |
| 43 | The three alarm rules, `notBreaching`, topic ARN form | `deploy/monitoring/alarms.sh:12-49`; `DRY_RUN` output | READ IN CODE + MEASURED |
| 44 | 800 = warning before the 1,000 ms deadline | `alarms.sh:43-45`; `dashboard.json:26-29` | READ IN CODE |
| 45 | 165 ms median / 278 max (31 lookups, MacBook); 426 / 581 ms Docker | `docs/milestone3/monitoring.md:204-210` | TEAM NOTES |
| 46 | 2 vCPU: 976 ms median, 1,020 slowest, 4 of 20 fell back; 4 vCPU: 559 ms, 0 of 20 | `deploy/retrieve/README.md:241-248` | TEAM NOTES |
| 47 | Missing model → fallback with ~0 ms rerank time | `cross_encoder_reranker.py:66-67` (`RerankerUnavailable` before any scoring) | READ IN CODE (timing INFERRED) |
| 48 | Test alarm 03:00:22 → OK 03:01:33; 1 published, 1 delivered, 0 failed; confirmed | `docs/milestone3/monitoring.md:227-230` | TEAM NOTES |
| 49 | "Confirm the e-mail AWS sends, or nothing is delivered" | `docs/milestone3/monitoring.md:171-176` | TEAM NOTES |
| 50 | RollbackAlarm rule; rollback at 00:25 UTC; retry 00:33 | `deploy/retrieve/README.md:381-390` | TEAM NOTES |
| 51 | "Express Mode also creates its own 5xx alarm … ours is the one that notifies people" | `docs/milestone3/monitoring.md:85-86` | TEAM NOTES |
| 52 | HTML 503 from the load balancer for ~30 s after steady state | `deploy/retrieve/README.md:223-224`, `:437` | TEAM NOTES |
| 53 | ALB-generated 5xx not watched | `alarms.sh:29` uses only `HTTPCode_Target_5XX_Count` | READ IN CODE + INFERRED |
| 54 | Voice log line avoids the question | `src/voice/careonex_voice/knowledge/retrieval.py:102-106` | READ IN CODE |
| 55 | Bridge failures printed locally | `src/web/server.py:152-180`, `:318` | READ IN CODE |
| 56 | M4 runs on a laptop; ECS torn down 11-26 "because it bills by the hour"; M5 recreates | `docs/milestone4/design.md:243-249` | TEAM NOTES |
| 57 | CloudWatch row in the M4 design doc | `docs/milestone4/design.md:208`, `:267` | TEAM NOTES |
| 58 | Quality evaluated offline | `docs/milestone4/team-tasks/5-integration-system-tests.md:642` | TEAM NOTES |
| 59 | Nova pricing: 25 tokens/s, $3/M in, $12/M out, silence billed; $0.06–0.08 per 5 min; $0.70–0.80 per hour | `TEAM_SETUP.md:657-668` | TEAM NOTES |
| 60 | The arithmetic $0.0225 + $0.036 | `checks/e10_facts.sh` | MEASURED |
| 61 | Nova default is 2.5; pricing written for Nova 2 | `src/voice/careonex_voice/providers/nova_sonic/config.py:8`; `TEAM_SETUP.md:659` | READ IN CODE + INFERRED |
| 62 | KB query "a fraction of a cent"; 20 lookups "a few cents at most" | `src/retrieve/API.md:55-57`; `deploy/retrieve/README.md:236` | TEAM NOTES |
| 63 | `127.0.0.1` port and "spend Bedrock money" | `docker-compose.yml:101-104` | READ IN CODE |
| 64 | Graded job: `ml.g4dn.xlarge`, $0.736/h, 319 s, ~$0.07; $0.0652 | `docs/milestone3/training-run.md:16-17`; arithmetic | TEAM NOTES + MEASURED |
| 65 | Failed 11-04 job: 1,335 billed GPU seconds; ≈ $0.52 at the g5 rate | `docs/milestone3/monitoring.md:128-136`; `TEAM_SETUP.md:655` ($1.41/h) | TEAM NOTES + MEASURED (+ INFERRED rate) |
| 66 | Per-hour receipt; doesn't scale to zero; per-day and per-30-day rows | `deploy/retrieve/README.md:57-73` | TEAM NOTES |
| 67 | $0.235–0.255/h; $5.64–6.12/day; $3.29–3.77/day; $2.93/day | arithmetic on #66 | MEASURED |
| 68 | One idle week $39.48–42.84; 605–657× the job | arithmetic | MEASURED |
| 69 | Running 11-11 23:04 UTC; resized to 4 vCPU at 23:23 (new task 23:23:52), old 2 vCPU task stopped 23:32:05; deleted 11-26 | `deploy/retrieve/README.md:13`, `:16`, `:216-221`, `:294-302`; `docs/milestone4/design.md:248` | TEAM NOTES |
| 70 | ≈ $79–92 total | arithmetic on #67, #69 | MEASURED + INFERRED (hours) |
| 71 | "$50/month" ×3 | `docs/milestone3/iam/m3-request/README.md:49`; `docs/milestone3/team-tasks/README.md:190`; `docs/milestone4/team-tasks/README.md:306` | TEAM NOTES |
| 72 | "$1.70/day at 1 vCPU / 2 GB"; "$2.50–3/day at 2 vCPU" | `docs/milestone3/team-tasks/2-deployment-ecs-express.md:219-221` | TEAM NOTES |
| 73 | "$3 to $4 a day at 2 vCPU"; "No budget covers Fargate or load balancers" | `TEAM_SETUP.md:729-731` | TEAM NOTES |
| 74 | $1.70 × 30 = $51 ≈ $50 | arithmetic | MEASURED; attribution INFERRED |
| 75 | A7: "the team plan's 'about $50/month' is lower than your own runbook" | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:964-969` | TEAM NOTES |
| 76 | Budgets: $30 Bedrock (09-29), $40 SageMaker (11-04), each e-mailing "the owner" at 50/80/100 % and forecast; a $200 all-services budget exists (no thresholds, recipient or creator recorded); doesn't stop | `TEAM_SETUP.md:29`, `:651-655`, `:731`; `SAGEMAKER_SETUP.md:106` | TEAM NOTES (the $200 budget's details and "owner = Nadir": INFERRED, A3) |
| 77 | $20 SageMaker budget planned | `docs/milestone3/SAGEMAKER_SETUP.md:103-106` | TEAM NOTES |
| 78 | Teammates cannot see credits or spend | `TEAM_SETUP.md:653` | TEAM NOTES |
| 79 | `budgets:ViewBudget` on `budget/AC215-*` | `docs/milestone3/iam/as-built/ac215-permission-set.json:399-402` | READ IN CODE |
| 80 | `ce:GetCostAndUsage` requested, not granted | `docs/milestone3/iam/as-built/README.md:63` | TEAM NOTES |
| 81 | `MetricsRead` on `*`; `CourseAlarmsAndDashboards` incl. `SetAlarmState`, `DeleteAlarms`, `PutDashboard`, `DeleteDashboards`; `logs:*` on course groups; `sns:*` on `ac215-*` | `ac215-permission-set.json:298-311`, `:313-334`, `:347-357`, `:378-381` | READ IN CODE |
| 82 | Unused `PutMetricData` on the task role and the permission set | `docs/milestone3/iam/as-built/roles/AC215-EcsTaskRole.policy.json:70-79`; `ac215-permission-set.json` Sid `PutCourseMetrics`; `TEAM_SETUP.md:728` ("EMF log lines need no permission at all") | READ IN CODE + TEAM NOTES |
| 83 | ECR $0.10/GB-month, ≈ $0.05/month for 547 MB; repo kept at teardown | `deploy/retrieve/README.md:75`, `:425-430` | TEAM NOTES |
| 84 | Secret $0.40/month; created 11-12 02:02 UTC | `deploy/retrieve/README.md:404`, `:414` | TEAM NOTES |
| 85 | Alarms ≈ $0.10/month; custom metrics ≈ $0.30 after 10; 3 dashboards free; logs per GB | `docs/milestone3/monitoring.md:189-196` | TEAM NOTES |
| 86 | 14 training `METRIC` names are custom metrics | `src/reranker/README.md:215-216` | TEAM NOTES |
| 87 | SageMaker logs never expire by default | `docs/milestone3/monitoring.md:26`; `docs/milestone3/SAGEMAKER_SETUP.md:113` | TEAM NOTES |
| 88 | S3 bucket versioning | `src/data/careonex_data/buckets.py:75` | READ IN CODE |
| 89 | DVC snapshots 152,816,156 bytes | `snapshots.dvc:4` | READ IN CODE |
| 90 | S3 Vectors cents/month vs OpenSearch ~$175/month, Aurora ~$45/month | `src/kb-sync/README.md:26-27` | TEAM NOTES |
| 91 | Cluster `default` free; task-definition revisions free | `docs/milestone3/iam/as-built/README.md:44`; `TEAM_SETUP.md:732-733` | TEAM NOTES |
| 92 | Idle total ≈ $1–2/month | sum of #83–#90 | INFERRED |
| 93 | Rule 3: ask before cost/create/change/delete; read-only fine | CareOneX `AGENTS.md:37-42` | TEAM NOTES |
| 94 | A7 read-only check; "don't echo `$SVC`"; post in chat, wait for a yes | `docs/milestone4/team-tasks/3-one-command-mock-mode.md:971-984` | TEAM NOTES |
| 95 | `README.md:461` points to Cost Explorer; "press Enter" | `README.md:461` | TEAM NOTES (erratum) |
| 96 | "End conversation" button | `src/web/index.html:54` (visible label "End conversation"; `data-testid="end-call"`) | READ IN CODE |
| 97 | "CI watches the code … A red check is an alarm on a commit" | `docs/milestone4/team-tasks/4-ci-github-actions.md:49-50` | TEAM NOTES |
| 98 | AC215 L14 28:53, L18, L22 26:00 chapter times | (video) `videos/ac215-l14-serverless-deployment`, `ac215-l18-apis-frontend`, `ac215-l22-kubernetes-cloud` chapters, via the E8 brief and `video-conventions` digest | TEAM NOTES (video) |
| 99 | Curated pin applied after the rerank, independent of `rerank_status`; groups from program or question text | `retriever.py:539-552`, `:555-562`, `:333-336`, `:269-277`, `:235` | READ IN CODE |
| 100 | On a timeout the caller waits up to one more second | `docs/milestone4/design.md:500-501` | TEAM NOTES |
| 101 | Voice side re-sorts a non-reranked list (preferred first, then newest) | `src/voice/careonex_voice/knowledge/retrieval.py:57-65`, `:101`, `:145` | READ IN CODE |
| 102 | A named program becomes a metadata filter (`filter=True`) | `app.py:151`; `retriever.py:185-199`, `:144`; log format `:636` | READ IN CODE |
| 103 | `latency_ms` is the search only; `rerank_latency_ms` the rerank alone | `retriever.py:66`, `:530`, `:539-552` | READ IN CODE |
| 104 | Training job tagged `project=ac215`; ECS service untagged | `src/reranker/careonex_reranker/launch.py:316`; `grep -i tag deploy/retrieve/express-service.json` (image tag only) | READ IN CODE + MEASURED |
| 105 | Compose health check asks `/health` for a 200, every 5 s | `docker-compose.yml:105-109` | READ IN CODE |
| 106 | Alarms pin the dimension value | `deploy/monitoring/alarms.sh:36`, `:44`; `telemetry.py:37` | READ IN CODE |
| 107 | 571–612 ms for the three post-deploy lookups | `deploy/retrieve/README.md:356` | TEAM NOTES |

---

## Errata and M5 warnings (kindly, with the fix)

1. **Present tense after the teardown.** `README.md:361-367` ("Logs: CloudWatch log group …, kept 30 days … To follow
   it: `aws logs tail … --follow`"), `docs/milestone3/monitoring.md:3` ("Status: set up on AWS") and the M4 design
   doc's CloudWatch row (`docs/milestone4/design.md:267`, present tense: a likely TF question) describe a live
   system; the service was deleted 11-26 (`design.md:247-248`). Fix: "was set up for M3 (11-12 → 11-26); the files in
   `deploy/monitoring/` recreate it". (`README.md:186-188` already says so for `just ui-cloud`.)
2. **Bare `RerankError` words.** `monitoring.md:43` lists `timeout`, `model_not_loaded`, `scoring_failed`; the real
   strings carry suffixes (`timeout: over 1000 ms`, `model_not_loaded: <first line>`, `scoring_failed: <Exception>`,
   `cross_encoder_reranker.py:86-94`), and `test_telemetry.py:46` uses a bare `"timeout"` too. Query 3 groups by the
   full string, so `model_not_loaded` rows with different messages split. Fix: write them with their suffix, or
   `parse RerankError "*:*" as reason, detail`.
3. **A macOS-only `date`.** `monitoring.md:183` uses `date -u -v-1H`, which fails on GNU/Linux and Git Bash
   (`date -u -d '1 hour ago'`). INFERRED from GNU `date` syntax; fine on a Mac.
4. **An unused permission.** The task role's `AppMetrics` (`cloudwatch:PutMetricData` on `CareOneX/*`,
   `AC215-EcsTaskRole.policy.json:70-79`) is not needed by EMF, as `TEAM_SETUP.md:728` itself says. Harmless; least
   privilege would drop it (an IAM change: Nadir only).
5. **"$50 a month."** Three files (`m3-request/README.md:49`, `docs/milestone3/team-tasks/README.md:190`,
   `docs/milestone4/team-tasks/README.md:306`) price the service that ran at about a third of its cost. Fix: "≈ $5.6–6.1
   a day at 4 vCPU / 8 GB (the runbook)". The M4 A7 guide already flags it.
6. **Cost Explorer for everyone.** `README.md:461` tells readers to "Check Billing → Cost Explorer"; only the owner can
   (`as-built/README.md:63`). Fix: "ask Nadir; teammates can read the two `AC215-*` budgets".
7. **"Press Enter."** `README.md:461` and `TEAM_SETUP.md:669` tell callers to close the session with Enter — the old
   terminal client. Today: the page's "End conversation" button (`data-testid="end-call"`).
8. **Nova pricing names Nova 2.** `TEAM_SETUP.md:659` prices "Nova 2 Sonic"; the default is `amazon.nova-2-5-sonic`.
   Whether 2.5 costs the same is not in the repo (open question 4).
9. **The SageMaker budget.** Planned at $20 (`SAGEMAKER_SETUP.md:103-106`), recorded at $40 (`TEAM_SETUP.md:29`). The
   live one wins (A2).
10. **Monitoring "costs ≈ nothing".** True for our 4 EMF metrics alone, but the trainer adds 14 custom metrics per job
    (`src/reranker/README.md:215-216`) and the free tier is account-wide (shared with production): say "cents".
11. **The dashboard image vs file.** The PNG's training legend reads "train loss (mean per minute)" where
    `dashboard.json:86` says "train loss": it was rendered from slightly edited widgets. Harmless; never claim the
    image *is* the file.
12. **M5 warning.** Recreating the service creates a new load balancer and target group, so `LB_DIM`/`TG_DIM` must be
    re-derived (`monitoring.md:163-168`), `alarms.sh` re-run, and the dashboard re-filled with `sed` — or the middle row
    and the 5xx alarm will watch a load balancer that no longer exists (INFERRED; A11 shows whether they still exist).
13. **M5 warning: tag the service.** The training job carries `project=ac215` (`launch.py:316`), but
    `deploy/retrieve/express-service.json` has no `tags`, so in an account shared with production the ECS, load
    balancer and IPv4 lines of the bill can only be told apart by dates. Fix for M5: add `tags` (e.g. `project=ac215`)
    to the service and, with the owner, activate it as a cost-allocation tag (INFERRED; an owner action).

---

## Costs and teardown

| Item | Price (source) | Meter | Status at `b75a300` / 11-30 |
| --- | --- | --- | --- |
| Nova 2.5 Sonic call | 25 tok/s; $3/M in (silence included), $12/M out → $0.06–0.08 per 5 min (`TEAM_SETUP.md:657-668`) | per call | only when someone calls |
| Bedrock KB search | "a fraction of a cent" (`src/retrieve/API.md:57`); 1–2 per lookup | per call | only when someone looks up |
| SageMaker training (graded) | $0.736/h × 319 s = $0.065 (`training-run.md:16-17`) | per second while running | ended 11-12 |
| ECS Express service (Fargate 4 vCPU/8 GB + ALB + IPv4) | $0.235–0.255/h, $5.6–6.1/day (`deploy/retrieve/README.md:59-72`) | per hour while it exists | **deleted 11-26**; ≈ $79–92 in all (INFERRED) |
| ECR images | $0.10/GB-month (`:75`) | storage | kept (INFERRED; A6/A16) |
| Secret `ac215/retrieve-api-key` | $0.40/month (`:414`) | flat monthly | likely kept (A16) |
| 3 alarms | ≈ $0.10/month each (`monitoring.md:194`) | flat monthly | unknown (A11) |
| Custom metrics | ≈ $0.30/metric-month after 10 (`monitoring.md:193`) | per metric-hour while published | nothing publishes now (INFERRED) |
| Dashboard | free up to 3 per account (`monitoring.md:195`) | — | unknown (A11) |
| Log storage | per GB (`monitoring.md:196`); SageMaker groups never expire | storage | exists |
| S3 (versioned) + S3 Vectors | cents/month (INFERRED; `src/kb-sync/README.md:26`) | storage | exists |
| **Idle total tonight** | ≈ $1–2/month | | INFERRED; exercise 5 and A16 check it |

**Nothing in this episode's exercises costs more than a fraction of a cent**: 1–3 and 6 are offline; 4 makes two
Knowledge Base searches (and is free in mock mode); 5 and 7 are free reads. **Never** recreate the service, re-run
`alarms.sh` for real, or force an alarm for this video; every such scene is drawn from TEAM NOTES. The teardown itself
(M4 task A7) is shown, not repeated.

---

## Things never to do (on screen)

Series list (SEASON2 "Never on screen") plus, for this episode:
- No 12-digit number anywhere: budget, topic and alarm ARNs are built from `$ACCT` and stripped with `--query`; the
  13-digit EMF timestamp is `<EPOCH_MS>`.
- No real caller question in any log line; only the scripted MLTSS question (or a teammate's own test question, with
  their OK). The deployed-service curl screenshot is never shown (hostname, and a different question).
- No e-mail address: never `sns list-subscriptions-by-topic` on camera; the inbox icon is generic; SSO session names
  that look like e-mails are masked.
- No console screenshot of CloudWatch, Billing, Budgets or Cost Explorer: schematic `illustration` panels only. The
  team's dashboard PNG may be *traced*, labelled, never presented as live.
- No `get-dashboard` body (load-balancer ids), no target-group or load-balancer ARNs, no log-group suffix, no task ids.
- No production figure, resource name or budget name from outside `AC215-*` / `ac215-*`; no unfiltered `describe-*`.
- Never show a command that changes state as if it were safe: `set-alarm-state`, `put-*`, `delete-*` appear only in
  the RED "never" column, with no output.
- No CareOneX logo (pending the team's decision).
- Nadir is never drawn GOLD (GOLD = money); Caroline's PINK appears only on the ribbon.

---

## Notes for script and scene authors

- **Say numbers for the ear**: "four hundred forty-two milliseconds", "about six dollars a day", "six and a half cents";
  never read the JSON aloud — point at it. Say "p ninety-five", "E-M-F", "S-N-S", "standard out", "standard error".
- **The 80-character beat is delicate**: say it plainly and without blame — the team documented it as a debugging
  choice (`monitoring.md:45-47`); the voice side made the opposite choice. Let Conny draw the conclusion.
- **Framing**: "Caroline's watchers", "the service your objective deployed", "the meter you were asked to switch off
  (A7)". Do not claim who typed the teardown command (not recorded).
- **INFERRED must look different**: the P2 answer, the stream claim, the 14,558 other lines, the $79–92 total, the $50
  attribution, the $1–2 idle total, the survival of alarms/dashboard — PURPLE tags every time, with "what would settle
  it" (the capture id).
- **Reuse**: `EMFFunnel` and E7's `PrintToGraph` from one helper (E7 brief note); `CostMeters` from E8 (extend with the
  stopwatch; the piggy bank is E8's); `FencedBuilding` from E5 for `WhoSeesTheBill`; the canary track from E8 for the RollbackAlarm
  beat.
- **`live:` block** (refresh before the final render): do the dashboard, our 3 alarms, `RollbackAlarm` and the log group
  still exist (A11); ECR and secret contents (A16); the two budgets' actuals (A2); the real M3 total (A14).
- **Captions**: on-screen text is labels and numbers, not sentences; the JSON panels are mono and may wrap; Chinese
  subtitles above, English below (house rule).

---

## Open questions

1. **Did the watchers survive the teardown?** The runbook's step 10 deletes only the service; nothing records deleting
   the dashboard, the three alarms, the SNS topic, Express's `RollbackAlarm` or the log group (A11). If the alarms
   survive, they bill ≈ $0.30/month and watch nothing.
2. **What did real traffic look like 11-12 → 11-26?** The documented data is 8 test lookups. Was the service used for
   grading or `just ui-cloud`? Any real fallback or 5xx? (A11 history, A12, A15 — if the log group's 30-day lines from
   before 11-26 still exist, they expire around late December.)
3. **What did M3 really cost?** Only Nadir can open Cost Explorer (A14). Replace "≈ $79–92" with the real figure, by
   service.
4. **Is Nova 2.5 Sonic priced like Nova 2?** The team's table is for Nova 2. Settle on the Bedrock pricing page (no AWS
   call needed) before S11 is final.
5. **Can Conny see the $200 budget?** Depends on its name (A3).
6. **Does anything still publish custom metrics?** If a SageMaker job ran after 11-26 (none recorded), its `METRIC` lines
   would. `list-training-jobs` in exercise 5 answers it.
7. **Where do the human line and the EMF line land: one log stream or two?** (A15.) The episode says "one log group"
   either way; the stream detail is a footnote.
8. **Will M5 recreate monitoring?** `design.md:248` says M5 recreates the *service* from the runbook; nothing says the
   dashboard and alarms (errata 12). A question for the team, not for this video.
9. **Should the 80 characters stay?** A design question for the team (privacy vs debugging), raised gently by S04; not
   decided here.
10. **Decision for Conny (asked once, with the season's E0 decisions):** whether to ask Nadir for A14 at all, and whether
    to show the two budgets' real actuals (A2) on screen or only the limits.
