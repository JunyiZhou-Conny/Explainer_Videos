# Exercises · CareOneX S2 E9 · To the cloud II: one HTTPS request

Answers to the "Test yourself" card at the end of the episode, then hands-on exercises.
Evidence tags as in the video: **MEASURED** (we ran it), **READ IN CODE**, **TEAM NOTES** (the team's own write-ups),
**INFERRED** (our best explanation; the episode says how to settle it at Milestone 5).

The service was deleted on 2026-11-26. Nothing here needs it, and nothing here should recreate it: a live Express
service bills about $6 a day from the minute it exists.

---

## Part A · Test yourself (answers)

### 1. Order the hops a request meets, and nickname each.

1. **DNS**: the phone book. Usually answered from the resolver's memory until the TTL runs out.
2. **The load balancer's security group**: door list A. Checked when the laptop dials 443, before any TLS.
   Most likely says "anyone may" (INFERRED).
3. **Door 443**: the standard HTTPS port on the load balancer.
4. **TLS handshake**: the seal. Hello with the name outside, certificate, agree a secret, letter goes in.
5. **Listener**: the receptionist's rule book for door 443. "Letters for our name go to our clipboard" (INFERRED rule).
6. **Target group**: the clipboard. It lists our worker at port 8080.
7. **The task's security group**: door list B. Most likely "only the load balancer may" (INFERRED).
8. **Door 8080**: our server's port inside the container.
9. **`require_api_key`**: the key reader. Seven lines of our own Python; the one that said 401.

### 2. Two 503s: one HTML, one JSON. Who sent each, and what would you check next?

- **HTML 503** ("Service Temporarily Unavailable"): sent by the **load balancer** (the desk) because it had no
  healthy worker to forward to, or its route for our name was still settling. Our code never saw the request.
  Check next: the target group's health (is the task registered and healthy? does `/health` answer?), and the
  service's deployment state. Right after the first deploy the team saw about 30 s of it while routing settled
  (TEAM NOTES).
- **JSON 503** `{"error": "knowledge_base_unavailable", ...}`: sent by **our retrieve code**
  (`app.py:142-146`, READ IN CODE). The request reached our Python, passed the key reader, and the Bedrock knowledge
  base call failed. Check next: the task's logs, then Bedrock / the knowledge base and the task hat's permissions.

Rule of thumb (episode 1): HTML 503 = the desk; JSON 503 = us.

### 3. Where does the padlock break, and what is the evidence?

At the **load balancer** (INFERRED, the best explanation). It opens the envelope and forwards plain HTTP to door 8080
inside the VPC. Evidence that it is not inside our container:

- Our server is started with a host and a port only; no certificate or key file anywhere in our source
  (`config.py:13`, port 8080, READ IN CODE).
- The container port in `express-service.json` is 8080, plain (READ IN CODE).
- The team's own sketch labels only the first hop HTTPS (TEAM NOTES).

Settle at M5 with `describe-listeners` and `describe-target-groups`.

### 4. The three hats: who may wear each, and one thing each did.

| Hat (role) | Trusts (who may wear it) | What it did |
| --- | --- | --- |
| Infrastructure (`AC215-EcsInfrastructureRoleForExpress`) | `ecs.amazonaws.com`, ECS itself, limited to our account | 11-11 23:04: built the load balancer, target group, door lists, scaling rule and rollback alarm. It is worn whenever the service is created or changed, so on 11-12 the key deploy (an update) went through it too (INFERRED from "created or changed") |
| Execution (`AC215-EcsTaskExecutionRole`) | `ecs-tasks.amazonaws.com`, the part of ECS that runs tasks | 11-12 03:47: logged in to the image shelf, pulled our image, fetched the secret from Secrets Manager, connected our output to the logs. All before our code ran |
| Task (`AC215-EcsTaskRole`) | `ecs-tasks.amazonaws.com` | 11-12, the lookups: signed our Python's calls to STS (which account?), S3 (the knowledge base pointer) and Bedrock (search) |

Every trust names our account, so nobody else's ECS can wear our hats. Who may hand the hats to ECS: PassRole (E5).

### 5. The key from `openssl rand` to `compare_digest`: ticket or value?

1. `openssl rand -hex 24` makes 48 random characters: a **value** (never printed; created inside a nested command).
2. It goes straight into Secrets Manager as `ac215/retrieve-api-key`: the **value** sits in the locker.
3. AWS answers with the secret's ARN: a **ticket**.
4. The ARN goes into `express-service.json` under `secrets` (`valueFrom`), and so into the task definition:
   still a **ticket**. The repository, the image and the task definition only ever hold tickets.
5. At task start, the **execution hat** redeems the ticket and sets the environment variable `CAREONEX_API_KEY`
   inside the container: a **value** again.
6. On every request, `require_api_key` reads the `x-api-key` header and compares it with that variable using
   `secrets.compare_digest`: **value** against **value**.

(On the client side, the voice agent reads a different variable, `CAREONEX_RETRIEVE_API_KEY`, and sends it as the
`x-api-key` header.)

### 6. Why is `/health` keyless, and why must it never call Bedrock?

- **Keyless**: the load balancer's nodes knock on `/health` without any key, about 13 times a minute together.
  A keyed health check would fail every knock and mark a good worker unhealthy.
- **Never Bedrock**: (a) money: 13 knocks a minute would bill Bedrock all day, lookups or not; (b) coupling: when
  Bedrock has a bad minute, the knocks fail, the desk marks a perfectly good worker unhealthy, callers get the HTML
  503, and ECS replaces a healthy box. A health check tests this box, not the things it depends on. Our `/health`
  stays OK even without the model; its `loaded` flag tells the difference.

### 7. 354 + 559 + ? = 1,060. What is the "?", and why buy CPU?

- **? ≈ 147 ms** (MEASURED arithmetic on the team's medians at 4 vCPU). It holds everything outside the two model
  steps: DNS (usually from memory), the TCP connect and the TLS handshake (paid again on every lookup, because the
  client hangs up after each answer), the load balancer hops, the trip back, the handler and JSON, and the wait for
  the slower of the two parallel Bedrock searches. The split inside the 147 ms is INFERRED.
- **CPU**: at 2 vCPU the same leftover was ≈ 146 ms, so the network part did not change. What changed was the
  reranker: 976 ms at 2 vCPU (right on its 1,000 ms deadline, 4 of 20 lookups fell back) versus 559 ms at 4 vCPU
  (0 of 20). Buying network would have saved nothing.

### 8. Three things M5 must fix before the runbook runs again.

Any three of:

1. Step 4 uses `SECRET_ARN` before it is defined: in a fresh shell it writes `"valueFrom": ""` (MEASURED). Move the
   `describe-secret` line that defines it to before step 4.
2. Step 6's test loop sends no key: every call is a 401 and the one-liner's `r["rerank_status"]` raises `KeyError`.
   Add `-H "x-api-key: $CAREONEX_API_KEY"`.
3. The web page's status probe (`/api/status`) knocks on `parsed.port or 80`, i.e. port 80, for an HTTPS address;
   port 80 may not exist on the desk (INFERRED). Use 443 for `https`.
4. The deleted hostname is still the default in `docker-compose.cloud.yml` and still advertised in READMEs / API docs
   (an M4 fix, not only M5).
5. While the service exists, run the read-only commands that settle the PURPLE tags (`curl -sv`,
   `describe-listeners`, `describe-rules`, `describe-security-groups`, `dig`).

---

## Part B · Hands-on exercises

All from the repository root of a clean clone at `milestone4`. **Exercises 1–6 need no AWS and cost nothing.**
Exercise 7 calls AWS read-only and is free. Exercise 8 is a thought experiment. **Never** run the deploy runbook to
"see it work".

### 1. Be the key reader's victim (offline, mock mode, a practice key)

Start retrieve on loopback only (not `careonex-retrieve serve`, which listens on `0.0.0.0`, i.e. on your Wi-Fi too):

```bash
CAREONEX_MOCK=1 CAREONEX_API_KEY=practice-not-real \
  uv run --directory src/retrieve uvicorn careonex_retrieve.app:app --host 127.0.0.1 --port 8081
```

In a second terminal:

```bash
B='{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}'
curl -s -w ' -> %{http_code}\n' http://127.0.0.1:8081/health
curl -s -w ' -> %{http_code}\n' -H 'content-type: application/json' -d "$B" http://127.0.0.1:8081/retrieve
curl -s -o /dev/null -w '%{http_code}\n' -H 'content-type: application/json' -H 'x-api-key: practice-not-real' -d "$B" http://127.0.0.1:8081/retrieve
curl -s -w ' -> %{http_code}\n' -H 'content-type: application/json' -d '{"query":"x"}' http://127.0.0.1:8081/retrieve
```

Expected (MEASURED): `{"ok":true,"mock":true} -> 200`; the `unauthorized` body `-> 401`; `200`; and **401** for the
bad body. The first terminal shows one access-log line per call, the same kind of line the load balancer's knocks
left in the cloud logs.

**Question:** why is the fourth answer 401 and not 422?
**Answer:** the key reader stands before the form checker. Without the key you get 401 and learn nothing about your
body; only with the right key would the bad body earn a 422 (MEASURED in `checks/key_gate.py`). The form itself is no
secret: `/docs` and `/openapi.json` publish it without a key.

### 2. Two names, one key (offline)

```bash
uv run --directory src/retrieve pytest -q tests/api/test_auth.py          # 5 passed (MEASURED)
uv run --directory src/voice pytest -q tests/test_retrieve_client.py
just test-integration -k api_key
```

Then open `tests/integration/test_voice_to_retrieve.py:33-40`.

**Question:** why would neither unit-test file alone catch a renamed variable on one side?
**Answer:** each side's unit tests fake the other side, so each only checks its own copy of the name
(`CAREONEX_API_KEY` on the server, `CAREONEX_RETRIEVE_API_KEY` on the client). The integration test sets both
variables and runs both ends together, so it is the only one that checks the two copies against each other (E11).

### 3. The laptop end (offline, Docker only, nothing started)

```bash
docker compose config --format json | jq '.services.web.environment | with_entries(select(.key|test("RETRIEVE")))'
env -u CAREONEX_RETRIEVE_API_KEY docker compose -f docker-compose.yml -f docker-compose.cloud.yml config 2>&1 | tail -1
CAREONEX_RETRIEVE_API_KEY=practice-not-real CAREONEX_RETRIEVE_CLOUD_URL=https://cloud.example.invalid \
  docker compose -f docker-compose.yml -f docker-compose.cloud.yml config --format json \
  | jq '.services.web.environment | with_entries(select(.key|test("RETRIEVE")))'
```

Always set `CAREONEX_RETRIEVE_CLOUD_URL` so the committed default host never prints in your terminal or a recording.

**Question:** count what changes between the first and the third output.
**Answer:** two things: the retrieve address (from the local `retrieve` container to the cloud URL) and the new
API key variable. The second command shows why the key had to exist: Compose refuses to start with
`required variable CAREONEX_RETRIEVE_API_KEY is missing a value` (MEASURED, re-enacted locally).

### 4. Time a trip and read a certificate (internet, no AWS, free)

```bash
curl -so /dev/null -w 'dns %{time_namelookup}  connect %{time_connect}  tls %{time_appconnect}  first byte %{time_starttransfer}  total %{time_total}\n' https://example.com/
openssl s_client -connect example.com:443 -servername example.com </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates
dig +short example.com
```

Compare with exercise 1's local call (`tls 0.000000`: no envelope at home).

**Question:** which numbers would a voice lookup pay on every call?
**Answer:** the TCP connect and the TLS handshake, every time, because the client hangs up after each answer
(`Connection: close`). DNS is usually answered from memory until the TTL runs out. `dig` shows a handful of addresses,
like the load balancer's nodes; `openssl` shows the subject, the issuing authority and the validity dates of the
card from step two of the handshake.

### 5. Run the runbook's step 4 in a fresh shell, safely (offline)

No AWS command runs; only the `sed`:

```bash
env -i PATH="$PATH" bash -c 'ACCT=TEAMACCOUNT; TAG=example-tag; sed "s/<TEAM_ACCOUNT_ID>/${ACCT}/g; s/<IMAGE_TAG>/${TAG}/g; s#<API_KEY_SECRET_ARN>#${SECRET_ARN}#g" deploy/retrieve/express-service.json' | grep valueFrom
```

Expected (MEASURED): `"valueFrom": ""`.

**Question:** write the one-line fix for the runbook.
**Answer:** move (or copy) the step-8 line that defines `SECRET_ARN` with `aws secretsmanager describe-secret ...
--query ARN --output text` to before step 4's `sed`. Nobody noticed because step 4 has not run since that edit: every
later deploy went through step 8, which defines `SECRET_ARN` itself.

### 6. The port the status light knocks on (offline)

```bash
python3 -c "from urllib.parse import urlparse; p=urlparse('https://name.ecs.us-east-1.on.aws'); print(p.port, p.port or 80)"
```

Expected: `None 80`. Read `src/web/server.py:51-74`.

**Answer (a two-line fix):**

```python
default_port = 443 if parsed.scheme == "https" else 80
port = parsed.port or default_port
```

### 7. Look for the box's last words (AWS, read-only, free; needs your SSO login)

Only if the log group survived the teardown (its 30-day retention deletes events as they age, so the 11-11 lines
expire around 2026-12-11):

```bash
aws sso login --profile <your-sso-profile> && export AWS_PROFILE=<your-sso-profile> AWS_DEFAULT_REGION=us-east-1
LG=$(aws logs describe-log-groups --log-group-name-prefix /aws/ecs/default/ac215-retrieve --query 'logGroups[0].logGroupName' --output text)
aws logs filter-log-events --log-group-name "$LG" --filter-pattern '"reranker loaded"' --max-items 3 --query 'events[].message' --output text | cut -c1-160
```

Do not paste the output anywhere unredacted (log-stream names contain task ids).

**Question:** what does `threads=2` tell you about the task's CPU?
**Answer:** the reranker ran on two CPU threads, which matches the 2-vCPU task size of the first night (TEAM NOTES:
`threads=2 timeout_ms=1000 load_ms=4452`). That is the size at which reranking took about 976 ms and one lookup in
five fell back (S11), and why the team doubled the task to 4 vCPU. Whether the thread count follows the task size
automatically is INFERRED: compare a startup line from after the doubling, if one survived.

### 8. Thought experiment: the secret is rotated while the service runs (no commands)

**Question:** who still holds the old value, and what does the voice agent tell a caller until both sides agree?
(Hint: `retrieval.py:23-27, 107-109`.)
**Answer:** both ends keep the old value. The running task got its copy as an environment variable at start-up and
does not re-read the locker, so it only sees the new value after a new task starts (INFERRED: ECS injects secrets
at container start). The laptop's `web` keeps whatever `CAREONEX_RETRIEVE_API_KEY` it was started with, until you
re-export and restart it. While the two copies differ, every lookup is a 401, the lookup counts as failed, and the
voice agent is told to say it could not verify that information right now, not to answer figures or eligibility from
memory, and that it may offer to take the caller's details for a coordinator callback. No crash, but no knowledge
base answers until both sides hold the same value.
