# E0 · The map of CareOneX: test yourself and exercises

The video's "Test yourself" card says the answers are here. Answers are short; the route map (S09) names the
episode that goes deeper on each.

## Test yourself: answers

1. **Four layers.** (1) The account, before M2 (09-29): the sign-in door, the permission set, Bedrock access to
   Nova. (2) The library and the app, M2 (October): the six-step data pipeline, `retrieve`, the voice agent, the
   browser page. (3) Cloud training and compute, M3 (November): SageMaker training and Pipelines, ECR, the ECS
   Express service for `retrieve` (deleted 11-26), Secrets Manager, CloudWatch/SNS. (4) Packaging and proof, M4:
   Compose profiles, `just demo`, mock mode, CI, three levels of tests, the design document.
2. **Three places.** Laptop: our code, two containers, `web` (with the voice agent inside as a library) on port
   8765 and `retrieve` on 8080, both reachable only from the laptop. AWS: Amazon's code, called per request (Nova
   2.5 Sonic and the Knowledge Base search on Bedrock, S3, STS); `just demo` calls none of it. GitHub's machines:
   our code again, only to check it (lint, unit tests, coverage, HTTP tests with a fake Bedrock, image builds,
   a browser test of the mock page), with no AWS credentials.
3. **Three envelopes.** October: a CLI on the laptop calling the real Knowledge Base directly, no reranker fields.
   11-11 (M3): HTTPS to `retrieve` on AWS with an API key, `rerank_status: used`. Today (M4): `retrieve` on the
   laptop, `knowledge_base_id: "mock"`, 14 bundled passages. What stayed the same: the shared fields (query,
   top_k, latency_ms, passages), i.e. the contract.
4. **About 28 % at most** (≈ 6,000 of 21,154 lines; INFERRED upper bound) runs while a caller waits. The biggest
   folder, evaluation, never does.
5. **Right:** the cloud compute (ECR, the service, load balancer, secrets, SageMaker) is M3, and the pipeline,
   `retrieve`, the voice agent and the page are M2. **Corrections (any two):** only cloud compute is M3, the AWS
   foundations came first; CI and tests are M4 and not cloud; how the app runs is M2 at its core with M3/M4
   stamps; some topics (Kubernetes, IaC, continuous deployment) belong to no milestone. **Five M4 hand-ins:** the
   design document; the frontend wired to the API with one start command; CI; tests with at least half the code
   covered; the test documentation.

## Exercises (on your laptop, in a clone of `milestone4`)

All free and AWS-free unless marked. Run from the repo root. None writes outside the clone except Docker's images.

1. **The day the repo got its shape.** `git log --oneline --since 2026-10-19 --until 2026-10-20 | wc -l`, then
   `git log --format='%h %ad %an %s' --date=short --since 2026-10-19 --until 2026-10-20 | head -20`. Find the commits
   that created `src/`, `src/web` and the first CI file. (Free. Dates are author dates.)
2. **What does `docker compose up` start?** `docker compose config --services`, then
   `docker compose --profile pipeline --profile smoke config --services`. Explain the difference in one sentence.
   (Free; reads files only.)
3. **The M4 envelope, yourself.** `just demo`, then
   `curl -s localhost:8080/retrieve -H 'content-type: application/json' -d '{"query": "What is the income limit for MLTSS in New Jersey?", "top_k": 5}' | jq '{knowledge_base_id, rerank_status, latency_ms, n: (.passages|length), top: .passages[0].title}'`.
   Then `curl -s localhost:8765/api/status | jq` and find the field that says mock. `just down` at the end. (Free,
   no AWS: the mock override clears the `~/.aws` mount, `docker-compose.mock.yml:15,21`.)
4. **The dead link, safely.** `just ui-cloud` with no key exported. Read the message, then `README.md:186-188`.
   Do not fetch the key. (Free; Compose refuses before any network call.)
5. **Count the lines.** Re-run the treemap count:
   `git ls-files | grep -E '\.(py|js|mjs|html|css)$' | grep -v -E '(^|/)tests?/|(^|/)test_[^/]*\.py$|conftest\.py$' | xargs wc -l | tail -1`
   (≈ 21,154) and the same with `grep -E` instead of `grep -v -E` for the tests (≈ 12,331). (Free.)
6. **Prove a negative.** `git grep -I -i -n -E 'kubernetes|kubectl|\beks\b|\bhelm\b'`: expect no output (exit
   status 1). Then drop `-I` and the `\b`s (`git grep -i -l -E 'kubernetes|kubectl|eks|helm'`) and explain why
   binary files (PNG screenshots, a `.pptx`) and long generated text now match: four letters like "helm" or "eks"
   turn up by chance in compressed bytes. Also `git grep -I -i -l -E 'terraform|pulumi'`. (Free.)
7. **Read the staircase.** `sed -n 44,56p TEAM_SETUP.md`; list the five dates and what each added; find the sentence
   about the declined FullAccess request. (Free.)
8. **(AWS, read-only, ≈ $0.00) Is the M3 service really gone?** After `aws sso login --profile careonex-team`:
   `aws ecs list-services --cluster default --profile careonex-team --region us-east-1 --output text`.
   Expect no `ac215-retrieve` line. (Free API call; the output contains ARNs with the account id: never paste it
   anywhere public.) **Optional, costs fractions of a cent:** `just up`, then exercise 3's `curl` piped through
   `jq 'del(.knowledge_base_id)'`: the fourth envelope, real Bedrock, today. `just down` afterwards.

