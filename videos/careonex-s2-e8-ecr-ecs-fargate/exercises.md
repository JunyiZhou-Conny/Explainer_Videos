# Exercises · CareOneX S2 E8 · To the cloud I: a shelf and a taxi

Companion to the video (`script.md`, `BRIEF.md`, evidence in `SOURCES.md`). Part A answers the nine "Test yourself"
questions on the S17 card. Part B is the hands-on set from the brief, run on your own laptop.

Tags as in the video: **READ IN CODE** (seen in the repository), **TEAM NOTES** (the runbook
`deploy/retrieve/README.md` and the M3/M4 docs), **MEASURED** (offline git and arithmetic, `checks/e8_facts.sh`),
**INFERRED** (our reading, not checked against AWS). The service was deleted on 11-26, so nothing below was re-run on
AWS for this episode.

---

## Part A · Test yourself (answers)

Try each question before you read the answer.

**1. Name the two builds of the deploy image and what the build context of the second one is. Why is the model baked
in rather than mounted or downloaded?**

- **Build one** is the normal retrieve image, `src/retrieve/Dockerfile`, with the build argument
  `EXTRAS=cross-encoder`. Both `uv sync` lines then also install torch (the CPU-only build on Linux) and
  sentence-transformers. The result is `careonex/retrieve:cross-encoder`.
- **Build two** is `deploy/retrieve/Dockerfile`, which has three instructions:
  - `FROM careonex/retrieve:cross-encoder`
  - `COPY . /models/reranker`
  - `ENV` for the two settings that switch the reranker on.
- **The build context of build two is the model folder itself**, the one that holds `careonex_reranker.json`. So
  `COPY .` copies the model and nothing else from the repository. READ IN CODE.
- **Why bake the model in.** In the cloud there is no laptop folder to mount. Baking also means the image tag names
  both the code and the model: "what is running?" has one answer. The start-up does no download, and the task needs
  no extra permission.
  - The cost is an image that is about 90 MB bigger. TEAM NOTES (`2-deployment-ecs-express.md:95-102`).
  - The other option was to download the model at start-up from S3. The task role would then need read permission
    on the model's S3 path, and every start would download the model again.

**2. Your Mac prints `linux/arm64`. List the two ways to make the M3 service start, and the cost of each.**

The order says `cpuArchitecture: X86_64`, so an arm64 image fails on start with `exec format error`. There are two
ways out:

- **Rebuild the image for amd64** with `docker buildx build --platform linux/amd64 …`. On Apple silicon this emulates
  every instruction, so the build is slow.
- **Change the socket to Arm** with `cpuArchitecture: ARM64`. Arm (Graviton) Fargate tasks are about 20 % cheaper.
  The image, torch wheels included, must then be `linux/arm64`, and a cloud x86 build machine would no longer fit.

The M3 plan said "Use ARM64". The file that shipped says `X86_64`, because the image was built on an x86 cloud
machine. Milestone 5 chooses.

**3. Decode `<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com/ac215-retrieve:ac215-rr-marco1-20261112-000941-0d0ce6f`
into registry, repository and tag. What part of it would a digest replace, and why is a digest safer for `BASE`?**

- **Registry:** `<TEAM_ACCOUNT_ID>.dkr.ecr.us-east-1.amazonaws.com`. This is our account's private ECR in us-east-1.
  The real account number is never shown.
- **Repository:** `ac215-retrieve`, one shelf for one kind of box.
- **Tag:** `ac215-rr-marco1-20261112-000941-0d0ce6f`. It names the model run (`ac215-rr-marco1-20261112-000941`, the
  SageMaker model) and then the code commit (`0d0ce6f`).
- **What a digest replaces:** the `:tag` part becomes `@sha256:…`.
- **Why a digest is safer for `BASE`:** a tag is a sticky note, and a later push can move it to another box. A digest
  is computed from the box's contents, so it always means exactly the box that was live. The model-swap build starts
  from that box.

**4. ~2.1 GB, 547 MB, 88 MB: say what each one weighs. (Bonus: why are 226 MB and 1.42 GB arm64 numbers?)**

These are three measurements of the same image:

- **About 2.1 GB** is the deploy image's layers unpacked on the disk of the x86 machine that built it: torch, the
  code and the model. TEAM NOTES.
- **547 MB** is what the ECR shelf stores: the same layers, compressed. INFERRED until the shelf is queried
  (exercise 7). AWS documents that `describe-images` reports the compressed size.
- **88 MB** is the one new layer, the model folder. Only that layer travelled in the model-swap push, plus a tiny
  layer that records the deletion. Every other layer was "already there".

**Bonus.** 226 MB (the light image) and 1.42 GB (with the reranker) were measured with Docker Desktop on an Apple M4.
Those are `linux/arm64` builds, which use different torch wheels and possibly a different way of counting. Exercise 4
compares the two architectures.

**5. In ECS words, what are the cluster, the service, the task definition and the task of our M3 deployment?**

- **Cluster:** `default`. It is only a named area. It is free, and it was empty before.
- **Service:** `ac215-retrieve`, the standing order. It keeps exactly one task running (minimum 1, maximum 1) behind
  the load balancer's address, and rolls in new versions as canary deploys.
- **Task definition:** the form for one copy, which Express registered from `express-service.json`. It holds:
  - the image tag and port 8080
  - 4 vCPU and 8 GB, on `X86_64`
  - the settings (region, EMF) and the key by reference
  - the roles
- **Task:** one running copy of that form on Fargate. During a deploy there are briefly two: the old one and the new
  one.

**6. Read three fields of `express-service.json` aloud and say what each built or chose. Name two keys we left out
and what AWS used instead.**

Any three of these fields (READ IN CODE, TEAM NOTES `deploy/retrieve/README.md`):

| Field | What it built or chose |
| --- | --- |
| `serviceName: ac215-retrieve` | The service's name. It cannot change after creation. |
| `infrastructureRoleArn` | The builder's hat. Express wore it to build the load balancer, target group, security groups, scaling rule, log group and rollback alarm. |
| `executionRoleArn` | The stage hand's hat. ECS wears it to pull the image and inject the secret at each start. |
| `taskRoleArn` | Our code's hat, used for example to call Bedrock. |
| `healthCheckPath: /health` | Where the receptionist (the ALB) knocks before it sends traffic. |
| `primaryContainer.image`, `containerPort: 8080` | Which box to take from the shelf, and which port it listens on. |
| `cpu: "4096"`, `memory: "8192"` | The size of the rented machine: 4 vCPU and 8 GB. The file was born at 2 vCPU and 4 GB. |
| `cpuArchitecture: X86_64` | The socket. It must match the image's platform. |
| `scalingTarget` min 1, max 1 | Exactly one task. The default maximum is 20, and each task bills. |

Keys left out on purpose (TEAM NOTES, `README.md:47-55`), with what was used instead:

| Left-out key | What was used instead |
| --- | --- |
| `cluster` | The cluster called `default`. |
| `networkConfiguration` | The default network (VPC) that every AWS account comes with, on its public subnets. E9 walks through it. |
| `awsLogsConfiguration` | Express created a log group itself. |
| `command` | The image's own `serve` command. An empty value would replace it. |
| `taskDefinitionArn`, `tags` | Express registered the task definition itself; no tags were set. |

**7. Why 4 vCPU and not 2? What did it cost per day, and why did it cost that with nobody calling?**

- **Why 4.** At 2 vCPU no lookup failed, but the reranker sat right on its 1-second deadline. The median rerank took
  976 ms, and 4 of 20 lookups gave up and kept Bedrock's order. At 4 vCPU the median was 559 ms, with no fallbacks.
  TEAM NOTES.
  - The likely mechanism: a Fargate vCPU is a hyperthread, and the scoring worker ran two torch threads. At 2 vCPU
    those two threads probably shared one physical core. INFERRED.
- **What it cost.** About $5.64–6.12 per day at 4 vCPU, against $3.29–3.77 at 2 vCPU. MEASURED arithmetic on the
  runbook's per-hour rows.
- **Why it cost that with nobody calling.** The service bills while it exists, not while it is used. The Fargate task
  (per vCPU-hour and GB-hour), the Application Load Balancer and its public IPv4 addresses all bill by the hour. ECR
  bills by the month, in cents. Bedrock bills only per lookup.

**8. Give four rows of the Kubernetes ↔ ECS Rosetta stone, and two reasons we never ran Kubernetes.**

Rows (INFERRED, the mapping is our reading):

| Kubernetes | ECS Express |
| --- | --- |
| Pod | Task |
| Deployment | Service |
| Manifest YAML | Task definition, from `express-service.json` |
| Ingress, or Service `LoadBalancer` | ALB and target group |
| Liveness/readiness probe | `/health` |
| HPA | `scalingTarget`, pinned 1/1 |
| Secret | Secrets Manager plus the execution role |
| `kubectl apply` | `aws ecs create-express-gateway-service` |
| Node | Nothing to see: Fargate hides it |
| Control plane (the provider runs it, for a fee) | ECS itself, with no cluster fee |

Both sides share one idea: desired state, kept by a loop.

Reasons we never ran Kubernetes (any two):

- **Only one stateless service** to run.
- **No permissions:** the team badge has no `eks:` permissions at all (MEASURED, 0 `eks:` actions).
- **A control plane to run and pay for:** about $0.10 an hour on EKS, or $2.40 a day, before a single machine. This is
  AWS's list price, INFERRED, not in the repo.
- **The runbook already worked.**

Nothing in the repository uses Kubernetes (MEASURED, `git grep`).

**9. How many microservices ran on AWS in M3, and how many run there in M4?**

- **In M3: one.** That was `retrieve`, with the reranker inside it as a library. Everything else on AWS was a service
  we call, not one we run: Bedrock Knowledge Base, Nova Sonic, S3, ECR, Secrets Manager, CloudWatch and SageMaker. The
  voice agent and the web page never ran there.
- **In M4: zero.** The service was deleted on 11-26, and M4 runs everything locally with `just demo`. Milestone 5
  recreates the service from the runbook.

### Two more from the video

**The 00:25 rollback (pause P5).** At 00:25 UTC on 11-12, nobody pressed anything, but a deploy was undone. What undid
it?

- The canary's `RollbackAlarm` undid it. The alarm fires when more than 1 % of requests fail in 2 of 3 one-minute
  windows. Every 5xx counts; 4xx errors count only from 5 a minute. TEAM NOTES.
- What tripped it that night is not recorded.
- The runbook gained a warning the same night: test calls with a malformed body (422) or an unknown path (404) during
  a deploy can trip the alarm.

**"A bad image never takes traffic."** Is the runbook's line true?

- No. A bad image that passes `/health` takes about 5 % of the traffic for 3 minutes. Then it takes all of the traffic
  for 3 more minutes, while the old task stands by.
  - The 5 % for 3 minutes plus 3 more minutes is TEAM NOTES. That all the traffic moves after the first 3 minutes is
    AWS's documented Express update behaviour.
- It is rolled back automatically only if enough requests fail while the alarm watches. Wrong answers sent with a
  `200` never trip the alarm. After those six minutes, rolling back is a manual redeploy of the previous tag.

---

## Part B · Hands-on (from the brief)

Run these from the root of a clone of `milestone4`.

- **Cost and safety.**
  - Exercises 1–6 need no AWS and are free. Some download public base images; the size is given where it matters.
  - Exercise 7 is read-only AWS and free.
  - None of the exercises creates, changes or deletes anything in AWS.
- **Before exercise 7**, sign in:
  `aws sso login --profile careonex-team && export AWS_PROFILE=careonex-team AWS_DEFAULT_REGION=us-east-1`.
- **Never paste raw AWS output anywhere.** The commands below already mask the account id.
- The old exercise 8 (the bill arithmetic) moved to E10.

### 1. Read the order (offline, free)

```bash
F=deploy/retrieve/express-service.json
jq -r 'paths(scalars) | map(tostring) | join(".")' "$F"          # every field, one per line
jq '{cpu, memory, cpuArchitecture, scalingTarget, health: .healthCheckPath, port: .primaryContainer.containerPort}' "$F"
for k in cluster networkConfiguration awsLogsConfiguration taskDefinitionArn tags; do
  printf '%-22s %s\n' "$k" "$(jq "has(\"$k\")" "$F")"; done                   # all false: left out on purpose
git log --format='%h %ad %s' --date=iso -- "$F"                                # its three changes (born, resized, secret added)
git diff dd459dd c38c449 -- "$F"                                               # 2 vCPU → 4 vCPU
```

- S10 skips four of the left-out keys: `awsLogsConfiguration`, `taskDefinitionArn`, `tags` and `command`. For each, say
  what AWS used instead (`deploy/retrieve/README.md:47-55`).
- Which line would you change to run on Graviton, and what else would have to change?

### 2. The two addresses (offline, Docker only, starts nothing)

```bash
docker compose config | grep CAREONEX_RETRIEVE_URL | sort -u
CAREONEX_RETRIEVE_API_KEY=dummy docker compose -f docker-compose.yml -f docker-compose.cloud.yml config \
  | grep CAREONEX_RETRIEVE_URL | sort -u | sed -E 's#https://[^ ]+#https://<SERVICE_URL>#'
docker compose -f docker-compose.yml -f docker-compose.cloud.yml config 2>&1 | tail -1   # the :? guard
```

- Explain why the third command refuses, and why that is a good thing.

### 3. Which socket is your laptop? (local, free)

```bash
uname -m                                            # arm64 on Apple silicon, x86_64 on Intel/AMD
docker version --format '{{.Server.Os}}/{{.Server.Arch}}'
docker build -t careonex/retrieve:local src/retrieve                       # the light image (no torch)
docker image inspect careonex/retrieve:local --format '{{.Os}}/{{.Architecture}}'
time docker buildx build --platform linux/amd64 --load -t careonex/retrieve:amd64 src/retrieve   # on a Mac: emulated
docker image inspect careonex/retrieve:amd64 --format '{{.Os}}/{{.Architecture}}'
```

- This downloads `python:3.12-slim` (about 50 MB) and the light dependencies.
- On Apple silicon, the emulated build takes noticeably longer.
- Which of the two images would start on `cpuArchitecture: X86_64`?

### 4. Weigh one image two ways (local, free; this settles how the riddle works)

```bash
docker image ls careonex/retrieve:local                           # what Docker shows
docker image inspect careonex/retrieve:local --format '{{.Size}}' # bytes, unpacked
docker save careonex/retrieve:local | gzip -c | wc -c             # roughly what a registry stores
docker history careonex/retrieve:local                            # the slabs, newest on top
```

**Optional, and heavy:** it downloads about 1–2 GB of CPU torch and takes 5–15 minutes.

- Repeat the commands above with
  `docker build --build-arg EXTRAS=cross-encoder -t careonex/retrieve:cross-encoder src/retrieve`.
- Compare with the team's two numbers:
  - 1.42 GB: arm64, Docker Desktop on an M4 (`src/retrieve/README.md:102-104`)
  - "about 2.1 GB": the amd64 deploy image on an x86 machine
- On a Mac, also build with `--platform linux/amd64` and compare the two architectures.
- Record which tool printed which number.

**Note on proxies (from S03).** If your build ever needs a proxy CA:

- Pass it as `--secret`. Never declare `ARG HTTPS_PROXY`.
- Check that `docker history --no-trunc <image> | grep -c "$HTTPS_PROXY"` prints 0 (`deploy/retrieve/README.md:115-130`).

### 5. Your own ECR on the laptop: watch only the top slab travel (local, free; Docker's `registry` image stands in for ECR)

```bash
docker run -d --rm -p 127.0.0.1:5000:5000 --name shelf registry:2
docker tag careonex/retrieve:local localhost:5000/ac215-retrieve:v1
docker push localhost:5000/ac215-retrieve:v1                       # every layer "Pushed"
M=$(mktemp -d) && echo '{"run_name":"toy"}' > "$M/careonex_reranker.json" && head -c 30000000 /dev/urandom > "$M/weights.bin"
BASE=$(docker image inspect localhost:5000/ac215-retrieve:v1 --format '{{index .RepoDigests 0}}')   # pinned by digest
docker build -f deploy/retrieve/Dockerfile.swap-model --build-arg BASE="$BASE" -t localhost:5000/ac215-retrieve:v2 "$M"
docker push localhost:5000/ac215-retrieve:v2                       # "Layer already exists" … one big new layer plus a tiny deletion layer
docker history localhost:5000/ac215-retrieve:v2 | head -4          # the rm layer and the new folder layer
docker stop shelf && rm -rf "$M"                                   # clean up (the registry container removes itself)
```

- The fake 30 MB "model" is random bytes. It would not load, and we never run it.
- Explain every "Layer already exists" line.
- Explain why `BASE` uses a digest.

### 6. The dress rehearsal, and the 200 that lies (local, free, no AWS: mock mode)

```bash
docker run --rm -d -p 127.0.0.1:8080:8080 -e CAREONEX_MOCK=1 --name rehearsal careonex/retrieve:local
sleep 3 && curl -s localhost:8080/health && echo
curl -s localhost:8080/retrieve -H 'content-type: application/json' \
  -d '{"query":"What is the income limit for MLTSS in New Jersey?","top_k":5}' | jq '.rerank_status, .passages[0].title'
docker stop rehearsal
```

**Optional:** this needs the heavy image from exercise 4.

1. Make a model folder that has only the metadata file and no weights:
   `M2=$(mktemp -d) && echo '{"run_name":"toy"}' > "$M2/careonex_reranker.json"`.
2. Run `careonex/retrieve:cross-encoder` with
   `-e CAREONEX_MOCK=1 -e CAREONEX_RETRIEVE_RERANK=cross_encoder -e CAREONEX_RERANKER_MODEL_DIR=/models/reranker -v "$M2:/models/reranker:ro"`.
3. Read `/health`. You should see `"ok": true` together with `"reranker": {"loaded": false, "error": …}`.
   - READ IN CODE: `app.py:47-49, 96-98`.
   - The exact error text is whatever the loader prints.

Why is that 200 not good news?

### 7. What is left in the cloud? (AWS, read-only, free)

```bash
aws ecs list-services --cluster default --query "length(serviceArns[?contains(@, 'ac215-retrieve')])"   # expect 0
aws ecr describe-images --repository-name ac215-retrieve \
  --query 'sort_by(imageDetails,&imagePushedAt)[].[imageTags[0],imageSizeInBytes,imagePushedAt]' --output table \
  | sed -E 's/[0-9]{12}/<TEAM_ACCOUNT_ID>/g'
```

- Convert `imageSizeInBytes` to MB. Is it nearer 547 MB or 2 GB?
- How much does the whole shelf cost per month at $0.10 per GB-month?

### 8. Price the taxi: moved to E10

The bill arithmetic lives in E10, following the season's "taught once" rule. E8's own cost check is quick check q5
in S12.

### 9. Rehearse the M5 recreate on paper (offline, free, runs nothing)

This is a read-only rehearsal of the AWS transition, for anyone who has never run it.

Open `deploy/retrieve/README.md` and walk through "Before you start" and steps 1–10 in order.
`grep -n '^## ' deploy/retrieve/README.md` lists them. For each step, write three things in a table.

**(a) Does it bill?** Expected:

| Step | Bills? |
| --- | --- |
| 1–2 | No, laptop only. |
| 3 | Yes: ECR storage, about $0.05 a month. |
| 4 | Yes: the taxi meter starts. "From here the service bills until step 10" (`:180`). |
| 6 | Yes: coins per Bedrock call. |
| 9 | Yes: Secrets Manager, per secret per month. |
| 10 | Stops the taxi. |

**(b) Which hat?**

- Every CLI line runs under your SSO badge (E5).
- Once step 4 runs, ECS itself wears the three roles named in `express-service.json:3-5`:
  - the infrastructure role, to build the building
  - the execution role, to pull the image and inject the secret
  - the task role, for the running code (E9)

**(c) Where would a fresh shell break?**

- Find it with `grep -n 'SECRET_ARN' deploy/retrieve/README.md`.
- Step 4's `sed` (`:184`) uses `${SECRET_ARN}`, but only steps 8 and 9 define it (`:277`, `:397`).
- In a fresh terminal, the placeholder is therefore replaced by an empty string. READ IN CODE; E12 S10 errata 8.
- Write the one line you would run before step 4.

This table is the M5 checklist; E12 S10 links here.
