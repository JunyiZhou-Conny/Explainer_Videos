# CareOneX S2 E10 · Watched and billed: if every check is green, how do we know callers got a good answer, and who sees the bill? — script & visual plan (v1)

Series: *CareOneX, season 2* (`videos/careonex-series/SEASON2.md`, section "E10"). Watch after E4, E7, E8 and E9
(E5 optional). Next: E11 (CI: an alarm on a commit). Plan and every fact: `BRIEF.md` (this folder; binding, including
its conflict table, "Things never to do" and the privacy rules). Evidence per on-screen fact: `SOURCES.md`.

Audience: Conny first (knows RAG deeply; new to infra; has never opened CloudWatch or looked at an AWS bill), then any
teammate who knows Python and RAG. Goal: after E10 she can tell log / metric / alarm / notification / dashboard apart
with our object for each, explain EMF (one printed JSON line → four metrics, no SDK), say what is and is not counted
(and where the question's first 80 characters end up), read the three-row dashboard, explain p95 vs the average,
state the three alarm rules and `notBreaching`, name what was in the dark, sort our costs onto three meters plus rent,
reconcile the five prices, explain why a budget is a smoke alarm and not a sprinkler, and run her own read-only cost
checklist.

**Narrated.** SAY lines are spoken (Kokoro `af_heart`, 0.95×, quiet music bed) and shown as subtitles (Chinese above,
English below). Repo facts at CareOneX `milestone4` @ `b75a300` (2026-11-28). MEASURED = offline checks on 2026-11-30
(`checks/e10_facts.sh`: `telemetry.emf_record`, `alarms.sh` in `DRY_RUN`, stream defaults, arithmetic), no AWS.
**The service was deleted on 11-26**: every CloudWatch, Billing or Cost Explorer view is a schematic `illustration`;
never a console screenshot.

Source tags: READ IN CODE · TEAM NOTES · MEASURED · INFERRED (PURPLE, filled, with what would settle it).
Colours (BRIEF "Colours"): our `retrieve` container BLUE (CONTAINER tag), the reranker lighter BLUE LIBRARY inside it,
the Fargate task a dashed ORANGE microVM outline · log lines GREY paper strips (stderr GREY left edge, stdout WHITE
left edge) · the EMF line a WHITE strip with its `_aws` block outlined ORANGE · CloudWatch pieces (log-group cylinder,
gauges, dashboard, smoke detectors, SNS mailing tray), Budgets (GOLD-rimmed detectors), Cost Explorer (padlocked
ledger) ORANGE with an AWS tag · alarm states `OK` WHITE, `ALARM` RED, `INSUFFICIENT_DATA` GREY · the caller's question
and the 80 characters YELLOW (only the scripted MLTSS question, ever) · money GOLD (coin slot, stopwatch, taxi meter,
piggy bank, every price tag) · failures RED · INFERRED PURPLE · "in the dark" a 60 % GREY scrim · deleted things
dashed with a RED stamp "deleted 11-26" · people WHITE glyphs (Nadir never GOLD). Never TEAL.

Conventions (as in S2 E8 / E9):
- Every spoken sentence starts with a capital letter or a digit (sentence split = TTS gaps, subtitle cues and the
  Chinese alignment). No backticks, symbols or parentheses in SAY.
- Spoken forms: "p ninety-five", "E M F", "S N S", "E C S", "v C P U", "A C two fifteen", "standard output",
  "standard error", "five oh two", "five oh three", "slash health"; money and times in words. JSON, hashes, ARNs and
  long numbers are never read aloud: point at them; the screen keeps the exact spelling.
- Privacy (BRIEF): never on screen or in SAY — the account id (`<TEAM_ACCOUNT_ID>`), the service hostname
  (`<SERVICE_URL>`), `<KB_ID>`, the log group's suffix (`/aws/ecs/default/ac215-retrieve-<suffix>`), the 13-digit EMF
  timestamp (`<EPOCH_MS>`), any e-mail address (the inbox is a generic glyph), any ARN, budget names outside
  `AC215-*`, any real caller question. The deployed-service curl screenshot is never shown.
- `PONDER(n s, "question")`: after that SAY block, `pause_and_ponder(self, "question", seconds=n)` (silent YELLOW
  timer); the card is removed at the start of the next block, whose SAY gives the answer. Four in the video.
- Quick checks: the question card appears with the SAY that asks it ("Quick check. …"); the answer card replaces it
  at the first word of the next SAY block. No timer. Four in the video.
- Journey tracker at the top (BRIEF "Journey tracker"): Part 1 `lookup · two lines · log group · funnel · four metrics
  · dashboard / alarm · inbox`; Part 2 `coin slot · stopwatch · taxi meter · piggy bank · budget · who sees it`. S09
  shows "in the light / in the dark"; S17 "recap". Not on ponder cards.
- Every time on screen is UTC with a small "UTC" label.

Parts: **Part 1 · One lookup, watched** = S01–S09 (ends on the light-and-dark map, the lit side stamped "deleted
11-26", one GOLD coin spinning in the dark corner "cost: not watched"); **Part 2 · One dollar, followed** = S10–S17
(opens on that coin).

Trims taken against the brief (word budget, in the brief's own order): S03 keeps the 14,566-lines counter as one
sentence; S05's traced-data beat is one sentence; S11's `127.0.0.1` port-as-cost beat is cut (not narrated, not drawn);
S15's "cents or free" bundle is one sentence; S08's 30-second HTML-503 anecdote is cut (the ponder stays). Never
trimmed: S04's funnel, S06's slide-versus-flip, S07's stopwatch, S13's reconciler and bill, S14's "who would have
noticed", S16's "never" column.

---

## S01 · 200 OK, worse answer — `s01_hook.py` · `PolitelyWrong`

SHOW: Calendar ribbon at the bottom, cursor on **11-12**, "M3" stamp. Split screen: two identical BLUE `retrieve`
boxes, each inside a dashed ORANGE Fargate outline, each with a small `/health` lamp lit green. The YELLOW question
"What is the income limit for MLTSS in New Jersey?" enters both. Each returns a WHITE `200 OK` badge and three
passage cards; the curated MLTSS card ("$2,982 per month in 2026") on top of both.
SAY: It's the twelfth of November, Milestone 3, and our retrieve service is running on AWS. The same question goes in twice: what is the income limit for MLTSS in New Jersey? Both times the answer comes back two hundred, OK, with three passages. Both times the health light on the box is green.

SHOW: Under the left answer a tag `rerank_status: "used"`; under the right `rerank_status: "fallback"`. On the right,
cards 2 and 3 swap places (Bedrock's order); a small GREY pin glyph on the MLTSS card: "pinned after the rerank
(`retriever.py:562`)". A small clock on the right reads "+ ≈ 1 s" (`design.md:501`). PURPLE tag "the late timing is
illustrative; the code path is real". GREY caption: "no program named → nothing pinned → the whole list in Bedrock's
order". Chip "see E4".
SAY: But look at the small tag under each answer. On the left, rerank status says used: the fine-tuned model put the passages in order. On the right it says fallback: the model was late, so retrieve gave up on it and kept Bedrock's order. The curated MLTSS card stays on top in both, because it is pinned after the rerank. What moved is the two cards under it. And the caller on the right waited up to a second longer. For a question that names no program, nothing is pinned, and the whole list would be in Bedrock's order.

SHOW: Above both panels three judges nod in turn (WHITE glyphs with speech labels): **load balancer** "200 — fine",
**ECS** "/health ok — fine", **5xx counter** "0 — fine". Then a `code_panel()` of `src/retrieve/careonex_retrieve/app.py:91-99`,
line 96 highlighted: `if mode == "cross_encoder":  # ok stays true without the model: lookups still answer, in
Bedrock's order`. GREY course tag "AC215 L18: alive vs ready".
SAY: Now ask the usual judges. The load balancer saw a two hundred: fine. E C S asked slash health and got ok: fine. The error counter reads zero: fine. And here is why slash health can't help: in our code, ok stays true even when the model never loaded, because lookups still answer, in Bedrock's order. It's an alive check, not a ready check.

SHOW: Card: *"Every light is green. Somebody's answer just got worse. What noticed?"* A plain WHITE paper receipt slides
in from the right: "fell back: **1**", the 1 glowing RED; caption "a number our own code writes down". Born-on chip:
"`telemetry.py` + `deploy/monitoring/` · 11-12 00:02 UTC · `9ff2c97`" on Caroline's PINK lane of the ribbon.
SAY: The reranker was built to fail politely. That's a good design for callers, who never see an error, and a terrible one for anyone who only asks: is it up? So what noticed? A number our own code writes down: fell back, one. Caroline built the code that writes it, just after midnight on November twelfth.

SHOW: Three stacked labels: **Answered? · Answered well? · Trained well?** (`monitoring.md:14-16`). Then the Part 1
journey tracker fades in at the top, all hops grey: lookup · two lines · log group · funnel · four metrics ·
dashboard / alarm · inbox. A faint second row: coin slot · stopwatch · taxi meter · piggy bank · budget · who sees it.
SAY: Her monitoring asks three questions, not one. Was each lookup answered? Was it answered well? Was the model trained well? In this episode we follow one lookup into CloudWatch, Amazon's monitoring service, to see who answers each question. Then we follow one dollar, to see who pays for all of it, and who can even see the bill.

---

## S02 · Diary, thermometer, smoke detector — `s02_five_words.py` · `FiveWords`

SHOW: `FiveWords`: a `what_is` card dealt onto the table. **Log** (diary-page icon): "a line of text with a time,
kept in a log group" — `/aws/ecs/default/ac215-retrieve-<suffix>` · "30 days".
SAY: First, five words that sound alike but aren't. A log is a diary. Every line is a sentence with a time stamp, and you read it when something went wrong. Ours live in one log group, a folder of diaries that Express Mode created for the retrieve service, and each line is kept thirty days.

SHOW: **Metric** card (thermometer with a time axis): "a named number over time, cut by labels" —
`CareOneX/Retrieve · RerankLatency · RerankMode=cross_encoder` · "15 months, rolled up".
SAY: A metric is a thermometer. It is one named number, recorded again and again, so it can be drawn as a line. Ours live in a namespace called CareOneX Retrieve, for example rerank latency, and they're kept for fifteen months, rolled up into coarser points as they age.

SHOW: **Alarm** card (ORANGE smoke detector with three state lights `OK` WHITE / `ALARM` RED / `INSUFFICIENT_DATA`
GREY): "a rule on a metric with three states" — `ac215-retrieve-rerank-fallbacks`.
SAY: An alarm is a smoke detector. It's a rule on a metric, with three states: OK, alarm, and insufficient data. You don't watch it. It shouts.

SHOW: **Notification** card (mailing tray with an envelope): "what the alarm does" — SNS topic `ac215-alerts` →
e-mail (generic inbox glyph). **Dashboard** card (car dashboard of gauges): "a saved page of graphs" —
`AC215-CareOneX`. Arrows snap between the five in data order: log → metric → alarm → notification, and metric →
dashboard. Caption: "you read a diary; you graph a thermometer; a smoke detector shouts".
SAY: The notification is the shout reaching a person. Our alarms post to a mailing list for machines, an S N S topic called A C two fifteen alerts, which e-mails the team. And a dashboard is the wall of gauges you glance at: one saved page of graphs. Data flows in that order. Our log lines become metrics, metrics trip alarms, alarms send notifications, and the dashboard draws the metrics.

SHOW: The three labels from S01 slide over and attach: *answered?* → "load balancer metrics (built in by AWS)";
*trained well?* → "SageMaker metrics (E7's twin trick)"; *answered well?* → "our own metrics (we had to print them)",
the last one glowing. Tag TEAM NOTES (`monitoring.md:9-28`).
SAY: Now attach the three questions. Answered? AWS measures that for free: the load balancer counts its own errors and response times. Trained well? That's the twin trick from episode seven: the trainer prints a line, and SageMaker draws it. But answered well? Nobody at AWS knows what a fallback is. That number we had to make ourselves.

SHOW: Quick-check card q1: "The alarm went off.\nWhich of the five do you open to learn why?"
SAY: Quick check. The alarm went off. Which of the five do you open to learn why?

SHOW: Answer card: "The log: the diary says why; the metric only says how much." The Log card flashes.
SAY: The diary, the log. The metric only says how much; the log says why.

---

## S03 · One lookup, two lines — `s03_two_lines.py` · `TwoLines`

SHOW: Tracker lights "lookup". Left third of `EMFFunnel`: the BLUE `retrieve` box (inside the dashed ORANGE Fargate
outline) with a timeline bar: PINK-edged segment "search 442 ms" (`SearchLatency`), lighter-BLUE segment "rerank
419 ms" (`RerankLatency`); a dotted side-lane under it "curated search (in parallel)" outside the brackets. A WHITE
bracket over the whole bar: "≥ 861 ms + the curated join · only the load balancer's `TargetResponseTime` sees all of
it". Chip: "timings: a real lookup, 11-12 17:12 UTC · question: our usual one" (TEAM NOTES). Small chip: "E9's ≈ 1,060
ms = 4 vCPU medians from the client; this is one real lookup".
SAY: Let's follow one lookup. The timings come from a real lookup on the afternoon of November twelfth; the question is our usual one. The search took four hundred forty-two milliseconds, and the rerank another four hundred nineteen. So the caller waited at least eight hundred sixty-one milliseconds, plus a curated search that runs alongside and sits inside neither number. Only the load balancer sees the whole wait.

SHOW: Tracker lights "two lines". `code_panel()` of `retriever.py:633-639`: the `log.info("retrieve %dms … q=%r", …,
query[:80])` line highlighted GREY, then `telemetry.emit(result)` highlighted WHITE; caption "the last thing a lookup
does".
SAY: When the lookup is done, the function's last two lines each print something. The first writes a line for people. The second writes a line for machines.

SHOW: Two strips leave the box through two numbered doors on its right edge. **Door 2 (stderr)**: a GREY-edged strip,
mono, wrapping: `INFO careonex_retrieve.retriever: retrieve 442ms (planning 0ms) mode=baseline status=not_requested
searches=1 k=3 filter=True hits=3 superseded=0 rerank=cross_encoder:used 419ms q='What is the income limit for MLTSS
in New Jersey?'` — the `q='…'` tail YELLOW; PURPLE tag "reconstructed from the format string"; a small GREY arrow
under `retrieve 442ms`: "the search, not the whole wait". **Door 1 (stdout)**: a WHITE-edged strip, the EMF JSON
(contents hidden until S04), `_aws` outlined ORANGE. Then a thin third WHITE strip on door 1: `"POST /retrieve
HTTP/1.1" 200`. Labels under the doors: "logging → standard error" · "print → standard output" (MEASURED, library
defaults).
SAY: The human line says how long the search took, how many hits came back, whether the rerank was used, and, at the very end, the first eighty characters of the question, kept on purpose for debugging. Its four forty-two is the search alone, not the whole wait. The two lines leave through different doors. Python's logging writes to standard error. A plain print writes to standard output. And the web server adds a third, thin line on standard output: an access line saying the request got a two hundred.

SHOW: Tracker lights "log group". At the edge of the Fargate outline a GREY "log driver" figure wearing E9's WHITE
execution-role hat (chip "see E9") picks up all three strips and carries them to an ORANGE cylinder "CloudWatch Logs ·
/aws/ecs/default/ac215-retrieve-<suffix> · 30 days". Caption: "our code only prints; the platform ships every line".
PURPLE tag "both doors → one log group; stream detail: A15". Side counter on the cylinder: "24 h on 11-12: 14,566
lines · 8 lookups" (TEAM NOTES) with PURPLE "most of the rest: health checks and access lines".
SAY: But our code makes no network call. So who carries a print out of the container to AWS? E C S does. Its log driver collects both doors and ships every line, wearing the execution role you met in episode nine. They all land in the same log group, kept thirty days. And the diary is mostly noise: on the twelfth there were almost fifteen thousand lines, for eight real lookups.

---

## S04 · The funnel: EMF — `s04_funnel.py` · `TheFunnel`

SHOW: Tracker lights "funnel". The cylinder slides left; from it, an ORANGE funnel "EMF extractor (CloudWatch Logs)".
The GREY strip bounces off the lip (label "starts with INFO"); the access line bounces off too. The WHITE EMF strip
enters; inside, the `_aws.Metrics` list acts as a stencil and punches four values out of the top-level fields
(`442`, `419`, `0`, `1`), which fall as four small ORANGE gauges `SearchLatency`, `RerankLatency`, `RerankFallback`,
`Lookups`, each with a tag `RerankMode=cross_encoder`. Tracker lights "four metrics". PURPLE tag "the extraction is
CloudWatch's documented EMF behaviour, not in our repo".
SAY: Here is the trick. CloudWatch Logs looks at every line in the group. If a line is pure JSON, and carries a block called underscore A W S, it is a receipt in the Embedded Metric Format, E M F for short. The human line starts with the word info, so it bounces off. The access line bounces too. The machine line goes in. Its A W S block is a stencil: it names four fields as metrics, and CloudWatch punches them out. Search latency. Rerank latency. Rerank fallback, zero here. And lookups, one.

SHOW: Terminal panel (MEASURED, `checks/e10_facts.sh`, timestamp masked), wrapped mono, label "497 bytes":
`{"_aws": {"Timestamp": <EPOCH_MS>, "CloudWatchMetrics": [{"Namespace": "CareOneX/Retrieve", "Dimensions":
[["RerankMode"]], "Metrics": [ …4 names and units… ]}]}, "RerankMode": "cross_encoder", "SearchLatency": 442,
"RerankLatency": 419, "RerankFallback": 0, "Lookups": 1, "RerankStatus": "used", "RerankError": null, "Passages": 3}`.
The four metric names BLUE-underlined, `RerankMode` ORANGE-underlined. Then the late twin's values replace them
(RED): `"RerankLatency": 1003, "RerankFallback": 1, "RerankStatus": "fallback", "RerankError": "timeout: over 1000
ms"` — caption "the red 1 from the start, in its real form". The three non-metric fields (`RerankStatus`,
`RerankError`, `Passages`) stay on the strip, which rests in the cylinder: "searchable · no metric cost".
SAY: Remember the red one from the start? This is its real form, one field in a line like this. Three more fields ride along without being metrics: the rerank status, the error reason, and the passage count. They stay in the diary, searchable, at no metric cost.

SHOW: `code_panel()` of `telemetry.py:55-61`: `print(json.dumps(...), flush=True)` lit, with the docstring "print, not
logging: a logger prefix such as 'INFO:...' stops CloudWatch from parsing the line". Then `enabled()` (`:31-32`,
`.strip() == "1"`): a sticky `CAREONEX_EMF=1` lights the line WHITE (a second sticky `" 1 "` too); a sticky
`CAREONEX_EMF=true` gets a RED ✗ ("prints nothing", `test_telemetry.py:62-65`).
SAY: Why a plain print, and not the logger? Because the logger puts a word like info in front, and then the line isn't JSON any more. And it only prints when a switch called CareOneX E M F is set to exactly one. Spaces are ignored, but the word true does nothing, and a test checks that.

SHOW: Dimension beat: one `RerankLatency` gauge splits into two lines, `cross_encoder` (a cloud glyph) and `none` (a
laptop glyph, "if EMF were on there"); caption "a dimension = one line per value; we have a handful"
(`telemetry.py:37`). A mono card from `alarms.sh:44`: `--dimensions Name=RerankMode,Value=cross_encoder` — "each alarm
names the value it watches".
SAY: Each metric is also cut by one label, the rerank mode. A label like that is called a dimension: one line on the graph per value, and we only have a handful of values. That's why every alarm names the value it watches.

SHOW: Right third: a YELLOW speech bubble "question text" floats toward the funnel and gets a big RED ✗; caption
"never a metric: personal data, and a new paid metric per question". A small GOLD inset: one gauge splits into a
growing fan of gauges, each labelled with a different question (blurred), a coin on each. Then a GREY note: "the
question's first 80 characters: in the human line only · 30 days · a test keeps it out of the EMF line"
(`test_telemetry.py`).
SAY: One thing is deliberately not a label: the question. A question can carry a caller's age, county and income. And as a dimension, every different question would become its own metric, each one billed. To be plain about it, the question reaches CloudWatch only in the human line, its first eighty characters, kept thirty days. The machine line never has it, and a test checks that too.
PONDER(8 s, "A teammate wants to add Program as a second dimension.\nFine? And Question?")

SHOW: Answer card: "Program: a handful of fixed values → a few extra metrics (≈ $0.30/month each while published) —
a judgement call. Question: no — personal data, and no limit on the number of paid metrics." Then the "what is not
counted" strip: four dashed BLUE paths that never reach `emit`: a **failed** lookup (Bedrock raises → `502
upstream_unavailable`, `app.py:152-158`), `POST /rerank` (`app.py:114-135`), **mock mode** (`app.py:140-141`), and a
laptop `just up` with the switch off ("`CAREONEX_EMF` is set in exactly one file: `express-service.json:16-17`").
A GREY tag on the funnel: "no SDK · no network call from our code · no permission in our code". Last: the E7 twin
inset, quarter size, top-right: `METRIC val_ndcg5=0.937200` → regex funnel → SageMaker chart, "same trick, other
format".
SAY: Program would be a judgement call: a handful of fixed values, so a few extra metrics at about thirty cents a month each. Question, never: personal data, and no limit on the bill. Now notice what never prints a machine line at all. A lookup that failed with a five oh two. A call to slash rerank. A lookup in mock mode. And anything on your laptop, because the switch is set in exactly one file, the cloud service definition. Our code never calls an AWS API and holds no permission of its own. It just prints, like the trainer in episode seven: same trick, other format.

---

## S05 · The dashboard — `s05_dashboard.py` · `Dashboard`

SHOW: Tracker lights "dashboard / alarm". `DashboardGrid` builds to scale on a 24-column grid: a 24×2 text box at the
top with the markdown verbatim ("CareOneX retrieve: is each lookup answered, and answered well?" … "A reranker
fallback is not an error: the caller still gets Bedrock's order, so it shows here and not in the 5xx count."). Born-on
chip: "dashboard `AC215-CareOneX` · 11-12 ≈ 03:00 UTC".
SAY: All of this lands on one page, the dashboard. It's built on a grid of three rows, and each row answers one question. The note at the top says it plainly: a fallback is not an error, so it shows here, and not in the error count.

SHOW: Row 1 (four 6×6 frames, BLUE EMF glyph): "Lookups per 5 minutes", "Rerank latency (ms)" with the annotation lines "p95 alarm
800" and RED "fallback deadline 1000", "Reranker fallbacks (Bedrock order kept)" with "alarm 3", "Search
latency, Bedrock (ms)". Bracket on
the left: "answered well?".
SAY: The top row is ours, made from those printed lines: lookups, rerank time with two lines drawn across it at eight hundred and a thousand milliseconds, fallbacks, and Bedrock search time. This row answers: answered well?

SHOW: Row 2 (three 8×6 frames, ORANGE glyphs `AWS/ApplicationELB`, `AWS/ECS`): "HTTP 5xx from the service" ("alarm 1"),
"Response time at the load balancer, p95 (s)", "Container CPU and memory (%)". "see E9" chip with the receptionist and clipboard icons: "target = our container, as
the load balancer sees it". Bracket "answered?".
SAY: The middle row is what AWS measures for free at the load balancer and the container: server errors, response time, C P U and memory. Target just means our container, as the load balancer sees it. This row answers: answered?

SHOW: Row 3 (one 24×6 frame, ORANGE glyph `/aws/sagemaker/TrainingJobs`): the training job. Bracket "trained well?".
A small YELLOW sticky on the grid: `<LOAD_BALANCER>` · `<TARGET_GROUP>` · `<TRAINING_JOB>` — "placeholders in git;
`sed` fills them at setup".
SAY: The bottom row is the training job from episode seven: trained well? The file in git holds placeholders instead of real load balancer names, and a setup command fills them in, so no ids live in the repository.

SHOW: The panels fill with traced `illustration` shapes of the 11-12 data (2–3 lookups per bin around 03:00 and
17:00; rerank latency ~600 → ~370 ms; fallbacks flat 0; 5xx flat 0; load-balancer p95 spikes to ~1.56 s around
00:00–04:00 (deploys); CPU near 0 %, memory ~5–10 %; the training panel a single spike). Tag: "traced from the team's
11-12 image; not live".
SAY: And on November twelfth it showed what a quiet test service looks like: two or three lookups at a time, rerank time well under the lines, zero fallbacks, zero errors, and a nearly idle C P U.

---

## S06 · The average that lies — `s06_percentiles.py` · `HundredDots`

SHOW: `HundredDots`: a 10×10 grid of YELLOW dots. 95 move onto a short bar "300 ms", 5 onto a long RED bar "3,000 ms".
An average needle on a horizontal ms ruler stops at **435 ms**, label "looks fine". Then "but 1 caller in 20 waited
3 s" (`monitoring.md:71-72`).
SAY: Why does that panel draw p ninety-five, and not the average? Take a hundred lookups. Ninety-five take three hundred milliseconds, and five take three seconds. The average is four hundred thirty-five. Sounds fine. But one caller in twenty waited three seconds.

SHOW: Title card: "p95 asks: are more than 1 in 20 slow?" Reset to **90 / 10**: the average needle at **570 ms**; a
WHITE p95 line ("95 of 100 are at or below this") at **3,000**.
SAY: Think of p ninety-five as a yes or no question: are more than one in twenty callers slow? Start with ten slow lookups out of a hundred. The average is five hundred seventy, and p ninety-five sits at three thousand.

SHOW: Dots walk back from the slow bar one at a time; the average needle drifts 570 → 543 → 516 → 489 → 462; the p95
line does **not** move (still 3,000 at 94 / 6). Two more dots, to **96 / 4** (average 408): the p95 line drops to
**300** in one jump. Caption: "the average slides; p95 flips when the slow share crosses 1 in 20". Tag MEASURED
(arithmetic, nearest-rank).
SAY: Now move slow dots back, one at a time. The average slides a little each time: five forty-three, five sixteen, four eighty-nine, four sixty-two. P ninety-five doesn't budge. Then two more dots come back, to four slow in a hundred, and it flips straight down to three hundred. The average slides; p ninety-five flips exactly when the slow share crosses one in twenty. That's the line you want an alarm to watch.

SHOW: Coda: the grid shrinks to three dots, the 11-12 03:15 bin: a small GREY dot "≈ 571" (`deploy/retrieve/README.md:356`),
"590", "612". Quick-check card q2: "Three lookups in a bucket: 571, 590, 612 ms.\nWhat is p95?"
SAY: One honest caveat, for a quiet service. Quick check. Three lookups in a five-minute bucket took five seventy-one, five ninety and six twelve milliseconds. What is p ninety-five?

SHOW: Answer card: "612: with three lookups, p95 is the slowest one." The p95 line lands on 612, a p50 line on 590.
Callback: the rerank-latency panel from S05 gets its two lines labelled "p50 = the middle lookup", "p95 = the slow one
in twenty" (`dashboard.json:23-24`).
SAY: Six twelve. With three lookups, p ninety-five is simply the slowest of the three, and p fifty is the middle one.

---

## S07 · Three tripwires — `s07_tripwires.py` · `Tripwires`

SHOW: Three ORANGE smoke detectors on a ceiling beam, each with its rule as a mono card (MEASURED, `alarms.sh` in
`DRY_RUN`): `ac215-retrieve-5xx · HTTPCode_Target_5XX_Count · Sum ≥ 1 · 1 × 300 s`; `ac215-retrieve-rerank-fallbacks ·
RerankFallback · Sum ≥ 3 · 1 × 300 s`; `ac215-retrieve-rerank-latency-p95 · RerankLatency · p95 > 800 · 3 × 300 s`.
`AlarmChain` buckets demonstrate each in turn: one RED token in one bucket → 5xx light `ALARM`; three tokens in one
bucket → fallbacks `ALARM`; three RED buckets in a row (one reset when a bucket dips under 800) → latency `ALARM`.
SAY: Caroline set three tripwires. The first: any server error from our container in five minutes. The second: three or more fallbacks in five minutes. The third is the early warning: rerank p ninety-five above eight hundred milliseconds, for three five-minute buckets in a row. Fifteen minutes of smoke, not one burnt toast.

SHOW: Empty buckets drawn as dashed boxes; all three detectors keep their WHITE `OK` light. Card: "`notBreaching`: no
data counts as fine".
SAY: All three treat missing data as not breaching. A quiet night with no lookups is not a fire: no data, no alarm.

SHOW: `FallbackStopwatch`: a large stopwatch 0 → 1,000 ms, a small lighter-BLUE gear spinning while the hand sweeps.
Ticks light as named: **165 ms** (MacBook median, 31 lookups), **559 ms** (4 vCPU median on Fargate), **800 ms**
(ORANGE, the p95 alarm), **976 ms** (2 vCPU median, RED-ish; the runbook row "976 ms · 4 of 20 fell back" flashes
beside it), **1,000 ms** (RED, the deadline).
SAY: Why eight hundred? Watch the reranker's stopwatch. On a MacBook its median was one hundred sixty-five milliseconds. On Fargate with four v C P U, five hundred fifty-nine. At one thousand is the cliff: the deadline, where retrieve abandons the model. Eight hundred means you're walking toward the edge. At two v C P U the median was nine hundred seventy-six, right on the edge, and four lookups in twenty fell off. That's why the service went to four.

SHOW: The hand passes 1,000: the gear greys mid-spin, the passages exit in Bedrock's order, one RED token
`RerankFallback=1` drops into the fallback bucket. Side beat: an empty LIBRARY box ("model missing"): the hand never
starts (0 ms), a RED token drops anyway; caption "p95 can't see this one; the fallback alarm can". Then a 2×2 card
"which alarm catches which failure": slow model → p95 first, then fallbacks · missing model → fallbacks only · Bedrock
failing → 5xx (502) · task dead → *(blank; see S08)*.
SAY: When the hand passes a thousand, the model is dropped mid-thought, the passages leave in Bedrock's order, and one fallback token drops into the bucket. If the model is missing entirely, the hand never even starts, and the token drops anyway.

SHOW: Quick-check card q3: "The model folder is missing from the image.\nWhich alarm fires?"
SAY: Quick check. The model folder is missing from the image. Which alarm fires?

SHOW: Answer card: "The fallback alarm — only if 3 callers hit it within 5 minutes. Rerank latency ≈ 0, so p95 stays
quiet." A small traffic gauge "11-12: 2–3 lookups per bucket" (`monitoring.md:236-238`).
SAY: The fallback alarm, but only if three callers hit it within five minutes. Rerank time is near zero, so p ninety-five stays quiet. And on our real traffic, two or three lookups per bucket, maybe never.

---

## S08 · The e-mail, and the fourth alarm — `s08_email.py` · `TheEmail`

SHOW: Tracker lights "inbox". `AlarmChain` test beat: a WHITE hand presses a test button on the 5xx detector
("`set-alarm-state` · reason 'test'"); a mini clock reads **03:00:22 UTC**; the light goes RED `ALARM`; one WHITE
envelope travels to the SNS mailing tray "ac215-alerts" and on to a generic inbox glyph (count 1); the clock runs to
**03:01:33** and the light returns to WHITE `OK` by itself. Counter under the tray: "published 1 · delivered 1 ·
failed 0". WHITE check "subscription confirmed (not PendingConfirmation)"; small inset "confirm the e-mail AWS sends,
or nothing is delivered".
SAY: Did the chain really reach a person? Caroline tested it without breaking anything. At three in the morning, UTC, she forced the error alarm into the alarm state by hand. One e-mail went out, and one arrived. About a minute later, CloudWatch checked the real numbers and set the alarm back to OK by itself. One detail mattered: the subscriber had first confirmed the e-mail that AWS sends. Unconfirmed, nothing is delivered.

SHOW: A fourth detector drops from the ceiling, a different shape: `default/ac215-retrieve/RollbackAlarm` ("Express
built this one"); rule card "> 1 % of requests fail in 2 of 3 one-minute windows". Its wire runs not to the inbox but
to a big UNDO lever on E8's canary track: "11-12 00:25 UTC: rolled back a deploy · retry at 00:33 went through".
GREY note: "malformed test calls can trip it and undo a good deploy" (`deploy/retrieve/README.md:390`). The inbox
glyph: "no e-mail".
SAY: There's a fourth alarm the team didn't write. Express Mode built its own, which watches each new deploy and pulls it back if errors spike. It rolled back one deploy at twenty-five past midnight that night, and a retry eight minutes later went through. The runbook warns that malformed test calls can trip it and undo a good deploy. Either way, it e-mails no one. Ours are the ones that tell people.

SHOW: Ponder setup: the task box goes dark (dashed RED); the load balancer answers by itself with a RED `503`
balloon; the camera pans across the three detectors, all WHITE `OK`.
SAY: Now a harder case.
PONDER(8 s, "The task dies. The load balancer answers 503 itself.\nWhich of our three alarms fires?")

SHOW: Answer card (PURPLE INFERRED, "settle: A15"): "Probably none. 5xx counts the container's errors; the container
is silent; no data = notBreaching. The load balancer's own errors are `HTTPCode_ELB_5XX_Count`: nobody watched it."
Then ECS (WHITE glyph) notices: a new task starts ("desired count 1", see E8); the gap between is a short band of RED
503s labelled "unrecorded by our alarms".
SAY: Probably none of them. The error alarm counts errors our container returned, and the container is silent. The fallback and latency alarms get no data, and no data reads as fine. The load balancer's own errors are a separate metric that nobody watched. Something does notice, though: E C S sees the dead task and starts a new one. In between, a few minutes of five oh threes go unnoticed by every alarm of ours.

---

## S09 · In the light and in the dark — `s09_light_dark.py` · `LightAndDark`

SHOW: Tracker switches to "in the light / in the dark". `LightAndDark`: GREY laptop left (browser, BLUE `web` with the
voice-agent LIBRARY inside; thick PINK double line to ORANGE "Nova 2.5 Sonic"); ORANGE account boundary right with
the ALB, the Fargate task `retrieve`, Bedrock KB, SageMaker; CloudWatch on top. A spotlight cone from CloudWatch lights
the ALB (5xx, response time), the task (CPU / memory), our EMF metrics inside retrieve, the SageMaker job. Half-light
on the Bedrock KB ("seen only through SearchLatency").
SAY: Let's put it all on one map. In the light: the load balancer, the container's C P U and memory, our own lookup numbers, and the training job. Bedrock's search is in half-light: we only see how long it took.

SHOW: The GREY scrim lands on the laptop. A small terminal-style panel (`illustration`): `voice rag mode=baseline
expansion=not_requested searches=1 retrieval_ms=442 hits=3` and the code comment "Avoid logging caller question or
personal details" (`knowledge/retrieval.py:102-106`); second line `CareOneX voice bridge failed: …` (`src/web/server.py:318`).
Label "docker compose logs, on a laptop: no CloudWatch". Scrim on the Nova line: "speech quality, answer correctness:
offline evaluation".
SAY: In the dark: the whole voice side. The voice agent and the web bridge run on your laptop and log to your terminal, and the voice side carefully leaves the question out. How good the speech was, and whether the answer was right, are checked offline, in evaluation, not here.

SHOW: More scrim: the ALB's 4xx door; a small "503 from the load balancer itself" balloon (PURPLE INFERRED); a tiny
traffic gauge "2 lookups" next to the fallback alarm ("can't reach 3"); a GOLD coin labelled "cost".
SAY: Also dark: client errors, the four hundreds, like a bad key. The load balancer's own five oh threes. Very low traffic, where an alarm that needs three fallbacks can never count to three. And money.

SHOW: The whole lit side gets the RED dashed stamp **"deleted 11-26"**; the spotlight dims to a stub. PURPLE tag on the
dashboard and alarms: "may still exist, watching nothing (A11)". Quote chip: "torn down on 2026-11-26 after M3
grading, because it bills by the hour" (`design.md:247-248`).
SAY: And since November twenty-sixth, everything. The service was deleted after grading, because it bills by the hour, so the dashboard has nothing new to draw. The dashboard and the alarms may still exist, watching nothing; the repository doesn't record deleting them.

SHOW: Small M4 badge: "M4: nothing ships to CloudWatch · the watchers are the compose health checks · `/health` → 200
(`docker-compose.yml:105-106`) · a fallback stays green there too". GREY under it: "the M4 design doc still lists
CloudWatch in the present tense (`design.md:267`)".
SAY: In Milestone 4, nothing ships to CloudWatch. The only watchers are the compose health checks, and they ask the same alive question as E C S. A fallback is green there too.

SHOW: Closing frame: everything fades but the GOLD coin, spinning in the dark corner, labelled "cost: not watched".
SAY: Every one of these watchers was built to notice a bad answer. None of them was built to notice money.

---

## S10 · Five prices — `s10_five_prices.py` · `FivePrices`

SHOW: Part 2 title card "One dollar, followed"; the spinning GOLD coin from S09 lands. Part 2 tracker at the top:
coin slot · stopwatch · taxi meter · piggy bank · budget · who sees it. Five GOLD price tags flip in, one per beat,
each with its file in GREY under it: "about $50/month" (`m3-request/README.md:49` + 2 more) → "$1.70/day"
(`2-deployment-ecs-express.md:220`) → "$2.50–3/day" (`:221`) → "$3 to $4 a day" (`TEAM_SETUP.md:730`) → "$5.6–6.1/day ·
$170–185 / 30 days" (`deploy/retrieve/README.md:69-72`).
SAY: Part two follows that coin. Our team's own documents give five prices for the same service. About fifty dollars a month. A dollar seventy a day. Two fifty to three dollars a day. Three to four dollars a day. And five sixty to six ten a day, or a hundred seventy to a hundred eighty-five dollars per thirty days.

SHOW: Card: *"Same service. Which one is real — and why can only one person on the team check?"* A small padlocked
door "Billing → Cost Explorer" with one key held by a WHITE person glyph "the owner (Nadir)". Small GREY line: "M1:
Bedrock budget · M3: SageMaker + ECS · M4: teardown (A7) and no new AWS".
SAY: Same service. Which one is real? And why can only one person on the team check? Before we decide, we need to know how AWS charges at all, because it doesn't charge one way. It has three meters, plus rent.

---

## S11 · The coin slot — `s11_coin_slot.py` · `CoinSlot`

SHOW: Tracker lights "coin slot". `CostMeters` panel with four GOLD instruments, all dim but (1) the **coin slot** "per
call". A Nova 2.5 Sonic call: a thick PINK double line from the laptop, coins dropping at a steady rate the whole
time, including while a WHITE "…" bubble shows nobody talking. A 1-second waveform turns into **25 tick marks**:
"speech ≈ 25 tokens a second; tokens are priced".
SAY: The first meter is a coin slot: you pay per use. A voice call to Nova Sonic is priced in tokens, and Nova cuts speech into about twenty-five tokens a second. Our page streams the microphone for the whole call, so silence costs too.

SHOW: Arithmetic card (MEASURED arithmetic on `TEAM_SETUP.md:657-668`): "input $3 / million tokens · output $12 /
million" → "5 min of open mic: 300 s × 25 × $3/M = **$0.0225**" → labelled assumption "say the agent talks 2 of the
5 minutes: 120 s × 25 × $12/M = **$0.036**" → "≈ $0.06" vs the team's table "**$0.06–0.08** per 5-minute test ·
$0.70–0.80 per hour".
SAY: Listening is priced at three dollars per million tokens, so five minutes of open microphone is about two cents. Talking back costs twelve dollars per million; if the agent talks for two of those minutes, that's about four cents. So a five-minute test call costs six to eight cents, as the team's table says.

SHOW: Fine print under the card: "prices for Nova 2" with a PURPLE note "the default is 2.5 — the repo doesn't say if
2.5 costs the same".
SAY: One footnote: the team's prices are for Nova two, and we run Nova two point five. Whether it costs the same isn't written down.

SHOW: A lookup: one coin per Bedrock KB search, "a fraction of a cent" (`src/retrieve/API.md:57`); a lookup naming a
program drops **two** (chip "see E4").
SAY: Bedrock's Knowledge Base charges per search, a fraction of a cent each. A lookup that names a program drops two coins, because it runs two searches.

SHOW: One bigger GOLD coin dropped not by a caller but by the pipeline: an "ingestion job" coin falls when `just run`
(kb-sync) ends; card: *"starts billed Knowledge Base ingestion jobs"* (`TEAM_SETUP.md:9-10`); PURPLE note "priced by
the embedding work per document; the repo gives no figure". Then the slot goes quiet: "nobody calls → nothing drops".
SAY: One coin is dropped by us, not by callers. Every pipeline run ends by starting a Knowledge Base ingestion job, and that job is billed. That's why the team asks before anyone runs just run on the shared account. And when nobody calls, the coin slot stays silent.

---

## S12 · The stopwatch and the taxi — `s12_meters.py` · `StopwatchAndTaxi`

SHOW: Tracker lights "stopwatch". Meter (2), the **stopwatch** "per second while running" (E7's, called back): the
hand runs 319 s and stops; display **$0.065** ("ml.g4dn.xlarge · $0.736/h", `training-run.md:16-17`). A RED ghost hand
behind it: "11-04 job · 1,335 s ≈ $0.52 · trained fine, crashed writing results" (PURPLE "at the g5 rate").
SAY: The second meter is a stopwatch. SageMaker rents you a GPU by the second, and stops when the job ends. Our graded training run took three hundred nineteen seconds: six and a half cents. A failed run on November fourth ran longer, and cost about fifty cents.

SHOW: Tracker lights "taxi meter". Meter (3), E8's **taxi meter** "per hour while it exists", called back (chip "see
E8"): "passengers: 0", display "$5.64–6.12 / day". GREY course tag: "Cloud Run can scale to zero (AC215 L14, 28:53) —
ECS Express can't".
SAY: The third meter you met in episode eight: the taxi meter. It charges by the hour while the thing exists, used or not. With nobody calling, our service cost about six dollars a day. The Cloud Run service from the course could scale to zero. This one can't.

SHOW: Quick-check card q4: "The training job has ended, the service is still up,\nnobody calls for a week. Which
meters are still running?"
SAY: Quick check. The training job has ended, the service is still up, and nobody calls for a week. Which meters are still running?

SHOW: Answer card: "Only the taxi (plus rent): ≈ $40 for the week." The stopwatch's $0.065 coin next to a tall GOLD
column "≈ $40 · one idle week"; label "≈ 600×" (MEASURED arithmetic: $39.48–42.84, 605–657×).
SAY: Only the taxi, plus a little rent. That's about forty dollars for the week, roughly six hundred times the whole training run.

---

## S13 · Five prices, one service — `s13_reconcile.py` · `Reconcile`

SHOW: `PriceReconciler`: the five GOLD tags from S10 stand in a row, then get pulled down onto a ruler with two axes:
**size** (1 → 2 → 4 vCPU) and **what's on the receipt** (task · ALB · IPv4). "$1.70/day" snaps to "1 vCPU, task + ALB";
"× 30 = **$51**" ≈ "about $50/month" (PURPLE "our reading: INFERRED").
SAY: Now the five prices. They aren't five opinions. They're three sizes and two shopping lists. The fifty dollars a month is the one v C P U plan: a dollar seventy a day, times thirty, is fifty-one. That's our best reading of where it came from; the documents don't say.

SHOW: "$2.50–3" snaps to "2 vCPU, task + ALB" = **$2.93/day**; "$3–4" snaps to "2 vCPU + IPv4", and under it a GREY
receipt line (not a sixth GOLD tag): "$3.3–3.8/day — the runbook's own 2 vCPU row: the arithmetic behind TEAM_SETUP's
$3–4".
SAY: Two fifty to three a day is two v C P U, counting the task and the load balancer, but not the public addresses. Three to four is the same size with them; the runbook's own row says three thirty to three eighty.

SHOW: "$5.6–6.1" snaps to "4 vCPU + IPv4 — the one that ran". A GOLD receipt prints the runbook's hourly lines:
"Fargate 4 vCPU / 8 GB $0.197 · ALB $0.023 · public IPv4 $0.015–0.035 → **$0.235–0.255 per hour** → $5.64–6.12 per
day" (`deploy/retrieve/README.md:57-75`).
SAY: And five sixty to six ten a day is what actually ran: four v C P U, chosen after that nine hundred seventy-six millisecond test. The receipt per hour: about twenty cents for the Fargate task, two cents for the load balancer, and a few cents for the public addresses. About a quarter of a dollar, every hour, callers or not.

SHOW: The calendar ribbon: the taxi starts **11-11 23:04 UTC** at 2 vCPU; **resized 23:23**; the old task drains at
**23:32** (a sliver where both are billed); runs to **11-26** (hour unknown, PURPLE). The display rolls fast-forward
to **≈ $79–92** (PURPLE "dates × list prices · A14 settles"); at 11-26 the taxi pulls over, RED stamp, the display
freezes.
SAY: The meter started just after eleven at night on November eleventh, at two v C P U, and was resized to four about twenty minutes later. It ran until the twenty-sixth. Fourteen or fifteen days at that rate is roughly eighty to ninety dollars. That's a guess from dates and list prices, not a bill.

SHOW: A GOLD-rimmed card "the M4 task file already said so": *"the team plan's 'about $50/month' is lower than your own
runbook, so check which size you left running"* (`3-one-command-mock-mode.md:966-968`). Then a gentle errata card on
the "$50" tag: "3 files · fix: ≈ $5.6–6.1 a day at 4 vCPU / 8 GB (the runbook)".
SAY: Your own Milestone 4 task file already says so: the team plan's fifty dollars a month is lower than the runbook, so check which size you left running. Three documents still carry that fifty, which prices the service that ran at about a third of its real cost.

SHOW: **What the bill looks like** (`illustration`, schematic, no real numbers): a Cost-Explorer-like table by AWS
service, not by project. Most rows frosted ("production"). Three GOLD rows light for our one taxi: **ECS** (Fargate),
**EC2-Other / ELB** (load balancer), **VPC** (public IPv4) — PURPLE "INFERRED: which service lines; A14"; bottom GREY line "credits applied". PURPLE tag: "training
job tagged `project=ac215` (`launch.py:316`) · the service: no tag (`express-service.json`) → separable only by dates
(A14) · M5 fix: tag the service".
SAY: Why only a guess? Because of what the bill looks like. It's itemised by AWS service, not by project. Our one service shows up as three lines: the Fargate task, the load balancer, and the public addresses, mixed in with the production business's own. The training job carries a project tag, but the service carries none, so its lines can only be picked out by date. A fix for Milestone 5: tag the service.

SHOW: Last beat: the padlocked Cost Explorer door; one key, the owner's (WHITE glyph). Card: "two questions for any
cost table: which size? what's on the receipt?"
SAY: And who could check the real number? Only the account owner can open the itemised bill. For any cost table, ask two questions: which size, and what's on the receipt?

---

## S14 · Smoke alarms, not sprinklers — `s14_budgets.py` · `SmokeNotSprinklers`

SHOW: Tracker lights "budget". Three GOLD-rimmed smoke detectors: `AC215-Bedrock-Monthly` **$30** (born 09-29, M1
stamp), `AC215-SageMaker-Monthly` **$40** (born 11-04, M3 stamp; small GREY "planned: $20"), and an unnamed **$200
all-services** detector. The two `AC215-*` detectors each have four ticks: 50 %, 80 %, 100 % actual, 100 % forecast
(`TEAM_SETUP.md:29`). The $200 detector's ticks dashed PURPLE with "?" ("name, thresholds, recipient not recorded ·
A3 / ask the owner").
SAY: So what watches money? AWS Budgets, the money version of an alarm. Two carry the course's name. One is thirty dollars a month for Bedrock, from Milestone 1. The other is forty dollars for SageMaker, from the start of Milestone 3; an earlier plan said twenty. Each e-mails the account owner at fifty, eighty and a hundred percent, and when the month's forecast crosses the line. There's also a two hundred dollar budget for all services. The team notes only say that it exists: not who set it, when it e-mails, or to whom.

SHOW: A GOLD spend bar fills the Bedrock detector; at each tick an envelope flies to the owner's inbox only. At 100 %
nothing else happens: a sprinkler head on the ceiling stays dry; RED card "a Budget alerts; it does not stop calls by
itself".
SAY: Watch the Bedrock budget fill. At each mark, an envelope goes to the owner. At a hundred percent, nothing else happens. Calls keep working, and the bill keeps growing. A budget is a smoke alarm, not a sprinkler: nothing turns off.

SHOW: The gap: the taxi meter slides in; it sits under neither `AC215-*` detector, only under the $200 one; card
"no budget covers Fargate or load balancers; the $200 all-services budget is the only alert" (`TEAM_SETUP.md:731`).
SAY: Now notice the gap. The taxi meter isn't under either course budget, because neither covers Fargate or load balancers. Only the two hundred dollar catch-all does.

SHOW: **Who would have noticed?** The ribbon 11-12 → 11-26 with the runbook's sticky "deploy shortly before grading
and delete it right after" (`deploy/retrieve/README.md:72-73`). The ECS spend bar grows beside the $200 detector and
stops at **≈ $79–92**. PURPLE dashed ticks "if it used 50 / 80 / 100 % like ours: $100 / $160 / $200" — the bar stops
under the first one. The four alarms (ORANGE) and two course budgets each shake their heads: "answers, not money" ·
"doesn't cover the taxi".
SAY: The runbook's plan was to deploy shortly before grading and delete it right after. Instead, the taxi ran for two more weeks. Would anything have told anyone? Not our four alarms: they watch answers, not money. Not the two course budgets: they don't cover the taxi. Only the catch-all could. And even if it used the same marks as ours, the taxi alone never reached half of two hundred.
PONDER(8 s, "The taxi ran 11-12 → 11-26. On 11-20, which of our\n4 alarms or 3 budgets could have e-mailed anyone about it?")

SHOW: Answer card (PURPLE INFERRED, "A3 / A14"): "Only the $200 catch-all — and only if the whole account's spend or
forecast crossed its first mark. The taxi alone stayed under $100. No alarm watches money." Then `WhoSeesTheBill`:
E5's fenced building with the glass wall. Conny (WHITE glyph) holds a small key that opens **two** GOLD-rimmed glass
boxes, `AC215-Bedrock-Monthly` and `AC215-SageMaker-Monthly` ("ViewBudget: limit, actual, forecast"); the $200 box
behind frosted glass; on the owner's side the padlocked Cost Explorer ledger and a credits jar.
SAY: Only the catch-all, and only if the whole account's spending, or its forecast, crossed its first mark. That total includes production, which we can't see from here. So probably nobody's alarm saw our taxi; that's a guess only the owner can check. And your own view? Your key opens two of the three budgets, the two named A C two fifteen, and none of the bill.

---

## S15 · What still bills tonight — `s15_idle.py` · `StillBilling`

SHOW: Tracker lights "piggy bank". `CostMeters` dims except meter (4), the **piggy bank** "rent per GB-month" (E8's
instrument). Calendar cursor on **11-30, tonight**.
SAY: After the taxi stopped, what's left is the fourth instrument: the piggy bank. That's rent, for things that are stored, whether anyone uses them or not.

SHOW: GOLD rent tags drop into the piggy bank, each with its evidence tag: the secret `ac215/retrieve-api-key` "$0.40 /
month, flat" (created 11-12 02:02; PURPLE "if it still exists (A16)"); the three CloudWatch alarms "≈ $0.10 each per
month" (PURPLE "if they survived (A11)").
SAY: The API key's secret costs forty cents a month, flat, whether anyone reads it or not. The three alarms cost about ten cents a month each, if they survived the teardown.

SHOW: The SageMaker log groups as a page stack that only grows ("never expire"), next to the retrieve group's pages
shredding after 30 days. The S3 knowledge bucket with **versioning**: a box with ghost boxes behind it ("old copies
kept", `buckets.py:75`).
SAY: The training job's logs were given no expiry date, so they only grow, while the retrieve diary shreds its lines after thirty days. And the data bucket keeps every old version of every file it has ever held.

SHOW: Everything else collapses into one GREY "cents or free" bundle with small labels: ECR images (≈ $0.05/month per
547 MB image), S3 Vectors ("cents" vs OpenSearch Serverless ~$175/month — chip "season 1, E2"), DVC snapshots, the
dashboard, the cluster `default`, task-definition revisions, IAM roles, the SNS topic, the budgets. Total tag:
**"≈ $1–2 a month"** (PURPLE).
SAY: Everything else is cents or free: the container images, the vector index, the data snapshots, the dashboard, the roles, the budgets themselves. The vector index is cheap because of a season one choice: S3 Vectors, not a search cluster with a minimum of about a hundred seventy-five dollars a month. All together, the rent comes to roughly a dollar or two a month. That's a guess, and you can check it yourself.

SHOW: The "not idle" list, all at zero tonight: ECS service "deleted 11-26" · SageMaker jobs "ended" · endpoints
"never created". Last line: custom metrics "billed per metric-hour only while something publishes; nothing publishes
now" (PURPLE).
SAY: And the meters that run by the hour? The service is deleted. The training jobs have ended. No model endpoint was ever created. And custom metrics are billed only while something publishes them, which nothing does now.

---

## S16 · Your cost checklist — `s16_checklist.py` · `CostChecklist`

SHOW: Tracker lights "who sees it". Three columns, at most three commands each. Column 1, WHITE, **"You can ·
read-only · free"**: `aws budgets describe-budget --account-id "$ACCT" --budget-name AC215-Bedrock-Monthly --query …`
(and the SageMaker one) → a 3-row table limit / actual / forecast, values blurred ("until captured"); a RED sticky on
`export ACCT=$(…)`: "never echo"; `aws ecs list-services --cluster default` → "expect none"; `aws sagemaker
list-training-jobs --status-equals InProgress` → "expect 0".
SAY: Here's what you can check tonight, in two minutes, without asking anyone and without spending anything. First, the two budgets you're allowed to read: the limit, what's been spent, and the forecast. Keep the account number in a variable, and never echo it. Second, is anything that bills by the hour still running? List the E C S services in the default cluster: expect none. List the training jobs in progress: expect zero.

SHOW: Column 2, **"Ask the owner (Nadir)"** (WHITE glyph with key): Cost Explorer by service, 11-11 → 11-26 ("settles
$79–92"); the $200 budget; `AWS/Billing EstimatedCharges` with a RED sign "includes production: ask first".
SAY: Three things need the owner, Nadir. The real bill, broken down by service, which would settle the eighty to ninety dollars. The two hundred dollar budget. And the account-wide billing metric, which includes the production business, so ask before you look.

SHOW: Column 3, RED, **"Never, even though your role allows it"** (commands only, no output): `aws cloudwatch
set-alarm-state` ("e-mails the team"), `aws cloudwatch delete-alarms` ("removes the watchers"), `aws secretsmanager
get-secret-value` ("prints a secret"). GREY card: CareOneX `AGENTS.md` rule 3: "Ask before anything that costs money or
creates, changes or deletes AWS resources. Read-only describe, list and get calls are fine, except those that print
secrets." Card under the columns: "full checklist: `exercises.md`, exercise 5".
SAY: And a short list your role can run, but you never should. Set alarm state looks harmless, but it e-mails the whole team. Delete alarms removes the watchers. Get secret value prints a secret. The team's rule is simple: read-only describe, list and get calls are fine, unless they print secrets; ask before anything that costs money or changes AWS.
PONDER(8 s, "Your role is allowed to run set-alarm-state.\nWhy is it still not read-only?")

SHOW: Answer card: "Allowed is not harmless: it changes an alarm's state, and the alarm e-mails everyone on
ac215-alerts." The 03:00:22 envelope from S08 flies again. Then the M4 lens badge: "M4 added no AWS · its one AWS
action: switching the taxi off (A7, your task)"; the taxi meter's display reads "stopped 11-26".
SAY: Allowed is not harmless. It changes an alarm's state, and the alarm e-mails everyone on the alerts list, exactly what Caroline's test at three in the morning did on purpose. One last thing about Milestone 4: it added no AWS at all. Its one AWS action was switching the taxi off, and that task was addressed to you.

---

## S17 · Recap — `s17_recap.py` · `Recap`

SHOW: Tracker: "recap". The Part 1 journey strip re-lights hop by hop, each with its object: lookup (YELLOW question)
→ two lines (stderr / stdout doors) → log group (cylinder, 30 days) → funnel (EMF) → four metrics (gauges,
`RerankMode`) → dashboard / alarm (grid, three detectors) → inbox (envelope); a GOLD coin sits dark beside it, "not
watched".
SAY: Let's put it together. One lookup prints two lines. One is for people. The other becomes four numbers, a graph, a tripwire and an e-mail. And none of it notices money.

SHOW: The Part 2 strip re-lights: coin slot (Nova, Bedrock: per call) → stopwatch (training: per second, $0.065) →
taxi meter (the service: per hour, ≈ $6/day, ≈ $79–92 PURPLE) → piggy bank (rent, ≈ $1–2/month PURPLE) → budget
(smoke alarm, not a sprinkler) → who sees it (two `AC215-*` budgets for you; the bill for the owner).
SAY: One dollar can be spent three ways: per call, per second while a job runs, and per hour while something simply exists. Plus rent, for whatever is stored. The clever part, the GPU training, cost six and a half cents. The cheapest-looking thing, a small computer waiting for callers, was the expensive one.

SHOW: "Test yourself" card (BRIEF "Recap" questions 1–13, two columns, small), with "answers: exercises.md".
SAY: Pause here and test yourself; the answers are in this episode's notes. Next time: continuous integration, a watcher that looks at the code before it ever ships.
