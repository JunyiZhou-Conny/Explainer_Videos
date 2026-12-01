# E12 · Milestone 4 decoded: exercises and answers

The answers to the "Test yourself" card at the end of S11 and to the five pause-and-ponder questions, then
the hands-on exercises from the brief. Every answer is taken from `script.md` and checked against `BRIEF.md`
(its SOURCES table). All `path:line` refer to CareOneX `milestone4` @ `b75a300` (2026-11-28).

---

## Test yourself (S11): answers

**1. Say Milestone 4 in one sentence.**
A stranger can start the app with one command (`just demo`), use it through a finished page, and trust it
because a robot (CI) checks every change; all of it is explained in one design document (`design.md`) and a
fifteen-minute talk. Milestone 4 added no new AI and no new cloud: it added what a stranger needs
(`docs/milestone4/team-tasks/README.md:6-9`).

**2. Which two containers start on `just demo`, and which two AWS pieces does mock mode replace?**
`retrieve` and `web`. Mock mode replaces Nova Sonic (the voice: a scripted fake caller) and the Bedrock
Knowledge Base (the library: 14 bundled passages). One real HTTP lookup still travels from `web` to `retrieve`.
The switch is `CAREONEX_MOCK=1`, set only in `docker-compose.mock.yml`.

**3. Which proof was planned but not committed at the snapshot?**
The team's 60–90 s recording of a real Nova call (`team-tasks/README.md:23, 232`; `design.md:774-777`). It is an
extra: the course asks for "a screenshot or demo", and the nine screenshots in `docs/milestone4/demo/` (four from a
real Nova call) already meet it. The brief's longer version of the question also asks what two things about CI
cannot be seen offline: whether CI is green on the **final** hash, and whether the required checks
(branch protection, with `build` on the list) are set.

**4. Which file shows that the page talks to the voice agent over one WebSocket?**
`docs/milestone4/design.md` §7.3, the `/ws/voice` message table (`design.md:611-645`): 1,024-byte audio frames up;
audio plus small JSON notes (`status`, `ready`, `transcript`, `tool`, `interrupt` …) down. In code, the route is
in `src/web/server.py` and the page's side in `src/web/static/app.js`. Typed questions use `POST /api/ask`, not the
WebSocket.

**5. Give one sentence of `design.md` that does not match the code, and its fix.** Any one of the four:

| Doc says | Code does | Fix |
| --- | --- | --- |
| §4.2, `design.md:297`: `depends_on` keeps the pipeline in order | `just run` passes `--no-deps` to every step (`justfile:36-46`) | the justfile's line order is the pipeline order |
| §6.1, `design.md:398-399`: the real app runs with the reranker on | `design.md:699`, `README.md:193`: Bedrock's order, reranker off locally | reranker off locally; on only in the M3 deployment |
| §7.3, `design.md:614`: a foreign-origin WebSocket is closed with code 1008 | `server.py:220-224` closes before `accept()` | refused at the handshake with HTTP 403; no WebSocket ever opens |
| §7.3, `design.md:626`: the page holds frames back while > 500,000 bytes are unsent | `app.js:129` sends only if `bufferedAmount < 500000` | the page drops frames, it does not hold them |

**6. Where did the M3 cloud service go, when, and why?**
The Milestone 3 `retrieve` service (ECS Express Mode: one Fargate task, 4 vCPU / 8 GB, behind a load balancer
with an HTTPS address, image in ECR with the model baked in) was deleted on **2026-11-26**, after Milestone 3 was
graded, because it cost about **$6 a day** while it existed (`design.md:244-250`; `deploy/retrieve/README.md:69-72`).
The README at the snapshot still says it "stays up until Milestone 3 is graded" (`README.md:351`). Milestone 5
recreates it from the runbook, at a new address.

**7. What must be true of the hash you post on Canvas?**
It is the full 40-character hash of the final commit, taken after the 18:00 freeze (nobody pushes afterwards) and
posted before 22:00 ET (`team-tasks/README.md:471`). The check runs on **that exact hash**, not the badge
(which shows the latest run on the branch), must be 14 green rows. And `build` must be a required check: if
`build` fails, `system` is skipped, and GitHub counts a skipped required check as passing.

**8. What does Milestone 5 need that CI deliberately does not have?**
AWS credentials. Deploy-on-merge needs CI to push images and update ECS, which means a new IAM role (most likely
an OIDC role that GitHub borrows for minutes; INFERRED). The team rule is "Never create or change IAM roles,
policies or account settings" (`AGENTS.md:44`), so only the account owner can create it. Today `ci.yml` has no
secrets and the `build` job never pushes.

---

## Pause-and-ponder questions: answers

| # | Scene | Question | Answer |
| --- | --- | --- | --- |
| P1 | S02 | M2 already had containers. Is M4 "containerized" at all? | Yes, but the containers are not new (`just ui` already started two in M2). M4 made plain `docker compose up` start only `retrieve` and `web`, made them run with no AWS (mock), made `--wait` mean "usable" (web health check), and closed `retrieve` to the laptop (`127.0.0.1`). |
| P2 | S04 | Name one bug `just demo` could never catch. | An expired SSO login, a wrong Nova model id, or the Knowledge Base ranking the wrong passage first. Mock mode never calls AWS, so it cannot see AWS being wrong. |
| P3 | S08 | With `just up`, which AWS services does one spoken question touch, and which bills for every second of talk? | Nova Sonic (the voice) and the Bedrock Knowledge Base (the lookup: two searches, a fraction of a cent). Nova bills by the amount of audio, silence included. `just demo` touches neither. |
| P4 | S08 | `docker-compose.mock.yml`: what does `volumes: !reset []` do, and why? | It empties the volume list the base file would otherwise merge in, so `~/.aws` is never mounted into a mock container: no AWS credentials in mock mode. Needs Compose ≥ 2.24.4. |
| P5 | S10 | Why couldn't we just add deploy-on-merge to `ci.yml`? | It needs AWS credentials in CI: an IAM change that only the account owner can make. |

---

## Exercises (on your laptop)

All free and AWS-free unless marked. Run them from a clone of `<owner>/AC215_CareOneX` (the repo is private: you
need your GitHub access, e.g. `gh auth login`). Nothing here changes the repo unless you choose to commit.

1. **Be the TF (free, no AWS).** In a fresh folder, time the stranger's path:
   ```bash
   cd "$(mktemp -d)"
   git clone --branch milestone4 https://github.com/<owner>/AC215_CareOneX.git && cd AC215_CareOneX
   time just demo
   curl -s localhost:8080/health; echo
   curl -s localhost:8765/api/status | python3 -m json.tool | grep -E '"mock"|"provider"'
   ```
   You need Docker Desktop with Compose 2.24.4 or newer and `just` (`README.md:80-81`). `just demo` does not open a
   browser; it prints the URL. Open http://localhost:8765, find the badge, start a call, allow the microphone, say
   anything for half a second, and watch the lookup. Then try the safe error state: type two spaces into "Ask in
   writing" and send. Then `just down`. Expect `"mock": true` and `"provider": "Scripted fake (mock mode)"` (the
   display name from `PROVIDER_NAMES`, `src/web/server.py:47-48, 67`, not the key `fake`). The first run builds two
   images (minutes, not seconds): run it twice and compare cold and warm.
2. **The curtain, before and after (offline).**
   ```bash
   docker compose config --services
   git show 3fa3d40^:docker-compose.yml > /tmp/old-compose.yml
   docker compose --project-directory . -f /tmp/old-compose.yml config --services
   docker compose --profile '*' config --services | wc -l
   ```
   Expect 2, then 9, then 9. Explain in one sentence which seven moved behind a curtain and why that matters for
   cost. (Six pipeline jobs behind `pipeline`, `voice-smoke` behind `smoke`; two of them used to start billed AWS
   work on every plain `up`.)
3. **Read the design doc like a TF (offline).**
   ```bash
   grep -n '^## ' docs/milestone4/design.md
   sed -n 626p docs/milestone4/design.md
   sed -n 127,130p src/web/static/app.js
   ```
   Say the correction aloud ("drops, not holds"). Do the same for `design.md:297` against `justfile:36-46`.
4. **Plan vs git (offline).**
   ```bash
   sed -n 222,226p README.md
   for f in docs/milestone4/design.md .github/workflows/ci.yml ruff.toml docker-compose.mock.yml; do
     echo "$f"; git log --no-merges --format='  %an' -- "$f" | sort | uniq -c; done
   ```
   For each row, write down who you would send to answer the TF and what they should read. **Keep the output and
   your notes in `references-private/` (never committed): names and per-person counts never go into a public file
   or on screen.**
5. **Hunt the stale lines (offline; prints file and line only, never the hostname).**
   ```bash
   grep -rn 'on\.aws' --include='*.md' --include='*.yml' . | cut -d: -f1,2
   grep -n 'Milestone 3 is graded' README.md | cut -d: -f1
   ls docs/decisions
   ```
   Expect 8 hits in 6 files, lines 187 and 351, and no `rag-versus-prompt-only.md`. Draft the README fix (one PR,
   before the freeze).
6. **The final-hash check (GitHub API, free, no AWS).**
   ```bash
   H=$(git rev-parse origin/milestone4)
   gh api repos/<owner>/AC215_CareOneX/commits/$H/check-runs --jq '.check_runs[] | [.name,.conclusion] | @tsv'
   gh api repos/<owner>/AC215_CareOneX/branches/milestone4/protection --jq '.required_status_checks.contexts' \
     || echo "no protection (404) or no admin rights"
   ```
   Expect 14 lines of `success` on the final hash.
7. **The 30-second drill (free).** Set a phone timer to 30 s and answer the ten questions of S07–S08 out loud,
   pointing at one file each. Record yourself, replay, and cut any answer that runs over.
8. **(Optional, AWS read-only, free; needs an SSO login with your own profile.)** Confirm the M3 service is gone:
   ```bash
   aws ecs list-services --cluster default --profile <your-sso-profile> --region us-east-1 --query 'length(serviceArns)'
   ```
   Expect `0`. Print only the count, never the ARNs (they contain the account id). **(Optional, costs a few cents of
   Nova Sonic):** the real recording: `just up`, one spoken question, screen-record 60–90 s, `just down`.
9. **The runbook's ordering bug (offline; told in full in E8).**
   ```bash
   grep -n 'SECRET_ARN' deploy/retrieve/README.md | cut -c1-60
   sed -n 188p deploy/retrieve/README.md | cut -c1-60
   ```
   Step 4's `sed` (line 184) uses `${SECRET_ARN}` before steps 8/9 define it (lines 277, 397): in a fresh shell it
   fills in an empty string. The fix for whoever recreates the service in M5: run the `describe-secret` line first.
   Line 188 also says "two placeholders" where the `sed` fills three. Never run the runbook as an exercise; reading
   it is enough.
10. **Explain a file you did not write (offline, the S08 routine).** Pick any file, e.g.
    `src/retrieve/careonex_retrieve/corpus.py`, and answer the four questions out loud in 20 seconds:
    ```bash
    head -5 src/retrieve/careonex_retrieve/corpus.py          # 2. its top docstring
    ls src/retrieve/tests | grep -i corpus                    # 3. its test
    grep -n 'GET /corpus' docs/milestone4/design.md           # 4. its design-doc row
    ```
    (Step 1 is the folder name itself.) Expected answer for `corpus.py`: it serves the whole document set for the
    agent's full-context mode; it reads S3, so in mock mode it answers 503 on purpose; its test is
    `test_corpus_endpoint.py`; its contract is in §7.1. Repeat for one file from each of the other workstreams.
