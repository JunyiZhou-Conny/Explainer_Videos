# Exercises · CareOneX S2 E10 — Watched and billed

The "Test yourself" card at the end of the video points here. Questions and exercises are taken from the brief (`BRIEF.md`); the answers follow the questions. All commands are read-only.

## Recap: "Test yourself" (S17)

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


### Answers

1. **Log**: a diary line with a time, kept in the retrieve log group `/aws/ecs/default/ac215-retrieve-<suffix>` for 30 days.
   **Metric**: a named number over time, e.g. `RerankLatency` in the namespace `CareOneX/Retrieve` (kept 15 months, rolled up).
   **Alarm**: a rule on a metric with three states (`OK`, `ALARM`, `INSUFFICIENT_DATA`), e.g. `ac215-retrieve-rerank-fallbacks`.
   **Notification**: what the alarm does: the SNS topic `ac215-alerts`, which e-mails the team.
   **Dashboard**: one saved page of graphs, `AC215-CareOneX`.
2. The human line comes from Python `logging` and leaves by **standard error**. The machine line (EMF JSON) comes from a plain
   `print` and leaves by **standard output**; only the machine line becomes metrics. (The web server's access line also goes to
   standard output, but it is not JSON, so it stays a log line.) It is `print` because a logger puts a prefix such as `INFO` in
   front, and then the line is no longer pure JSON, so CloudWatch would not extract it.
3. Metrics: `SearchLatency`, `RerankLatency`, `RerankFallback`, `Lookups`. Namespace `CareOneX/Retrieve`. Dimension
   `RerankMode` (for example `cross_encoder`). The three fields that ride along without being metrics: `RerankStatus`,
   `RerankError`, `Passages`. They stay searchable in the log at no metric cost.
4. Any three of: a lookup that **failed** (Bedrock raised, the caller got a 502 `upstream_unavailable`); a call to
   **`POST /rerank`**; a lookup in **mock mode**; anything on a **laptop** with the switch off (`CAREONEX_EMF` is set to `1`
   only in the cloud service definition, `express-service.json`). Also: the switch set to anything other than exactly `1`
   (for example `true`) prints nothing.
5. Two reasons: a question can carry personal data (age, county, income), and every distinct value of a dimension becomes its
   own billed metric, so there would be no limit on the bill. Part of it does end up in CloudWatch: the **first 80 characters**
   are in the **human line** (standard error) in the retrieve log group, kept **30 days**. A test keeps it out of the EMF line.
6. Top row (our EMF metrics: lookups, rerank latency, fallbacks, Bedrock search latency): **answered well?** Middle row (load
   balancer 5xx and response time, container CPU and memory): **answered?** Bottom row (the SageMaker training job):
   **trained well?** The **middle row** comes from AWS for free, with no code of ours.
7. 95 × 300 ms + 5 × 3 s: the **average is 435 ms**, although one caller in twenty waited 3 s. Exactly 5 slow in 100 is the
   knife edge for p95: with nearest rank the 95th value is 300 ms; NumPy's default (linear) method gives 435 ms. That is why the
   video starts from 90 / 10 instead: average 570, p95 3,000. Moving slow lookups back one at a time, the average **slides**
   (543, 516, 489, 462 at 94 / 6) while p95 stays at 3,000. p95 changes only when the slow share stops being "more than 1 in
   20": with nearest rank at 95 / 5, and clearly at 96 / 4 (average 408), where it drops straight to 300.
8. `ac215-retrieve-5xx`: `HTTPCode_Target_5XX_Count`, Sum ≥ 1 in one 5-minute period. `ac215-retrieve-rerank-fallbacks`:
   `RerankFallback`, Sum ≥ 3 in one 5-minute period. `ac215-retrieve-rerank-latency-p95`: `RerankLatency` p95 **>** 800 ms
   for three 5-minute periods in a row (15 minutes). **800 ms** is the early warning before the 1,000 ms deadline where
   retrieve abandons the model (medians: 165 ms on a MacBook, 559 ms at 4 vCPU, 976 ms at 2 vCPU, where 4 of 20 fell back).
   **`notBreaching`**: missing data counts as fine (a quiet night is not a fire). A **missing model** is caught only by the
   **fallback alarm**, and only if 3 callers hit it within 5 minutes; rerank latency is near 0, so p95 stays quiet.
9. Any four of: the voice side (voice agent and web bridge log only to a laptop terminal); speech quality and answer
   correctness (offline evaluation); 4xx client errors such as a bad key; the load balancer's own 503s
   (`HTTPCode_ELB_5XX_Count`, not watched); very low traffic, where the fallback alarm can never count to 3; money. Since
   11-26 the dashboard draws nothing new because the service was **deleted** after grading (it bills by the hour), so
   nothing publishes metrics any more.
10. Nova call: **coin slot** (per token). Bedrock Knowledge Base search: **coin slot** (per search). Training job:
    **stopwatch** (per second while it runs). ECS service: **taxi meter** (per hour while it exists). ECR image:
    **piggy bank** (rent per GB-month). API-key secret: **piggy bank** (rent, $0.40 a month flat).
11. They describe different sizes and receipts. "$50/month" matches the 1 vCPU plan with task + load balancer: $1.70/day
    × 30 = $51 (our reading; the documents do not say). "$5.6–6.1/day" is what actually ran: 4 vCPU / 8 GB plus the load
    balancer plus public IPv4, $0.235–0.255 per hour from the runbook. Both are honest arithmetic, for different services.
12. Nothing stops: a budget **alerts** at its marks (50 %, 80 %, 100 % actual, 100 % forecast for the two `AC215-*`
    budgets); calls keep working and the bill keeps growing. The e-mail goes to the **account owner**. The **taxi meter**
    (Fargate and the load balancer) had no course budget of its own; only the $200 all-services catch-all covered it.
13. Read-only checks you can run: `aws budgets describe-budget` on `AC215-Bedrock-Monthly` / `AC215-SageMaker-Monthly`
    (limit, actual, forecast); `aws ecs list-services --cluster default` (expect none) or
    `aws sagemaker list-training-jobs --status-equals InProgress` (expect 0). Only the owner (Nadir) can see: Cost Explorer
    by service (the itemised bill), the $200 budget, or the account-wide `AWS/Billing EstimatedCharges`. Never run, even
    though your role allows it: `aws cloudwatch set-alarm-state` (it e-mails the team), or `delete-alarms`, or
    `secretsmanager get-secret-value`.

---

## Exercises (on your laptop, exact commands)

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

