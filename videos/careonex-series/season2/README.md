# CareOneX season 2: the planning folder

This folder holds the plan for the second CareOneX explainer season, written for Conny. It is not the video repo
yet. It has 13 episode briefs (E0 to E12, ≈ 51,500 narrated words, ≈ 6 h 28 min in total). Each brief was checked
against the team repo, branch `milestone4` at commit `b75a300`. The episodes answer her two requests:

- **The cloud** (arc B, E5 to E10): the AWS account and IAM, Docker and containers, the SageMaker training run, ECR,
  ECS and Fargate (plus the Kubernetes we didn't use), one HTTPS request, CloudWatch and cost.
- **How the app runs** (arc A, E1 to E4): processes, ports and requests, the 21,154 lines, and one spoken question
  traced from the microphone to Nova, then to retrieve and back.

Arc C (E11, E12) covers Milestone 4: CI, tests, and what we hand in and how to defend it.

## Reading order

1. **`SEASON2.md`** is the season plan. Read these sections first: "Start here" (her M2/M3 guess, graded) and
   "Milestone 4 in plain words". Then the episode table, the fixed visual language and the coverage matrix.
2. **The briefs in viewing order**, `episodes/<slug>/BRIEF.md`:
   E0 map → E1 three addresses → E2 codebase map → E3 question, mouth to Nova → E4 question, tool and back →
   E5 one badge → E6 one line of code → E7 training run → E8 ECR/ECS/Fargate → E9 HTTPS request →
   E10 watched and billed → E11 one push (CI) → E12 Milestone 4 decoded.
   Short on time? `SEASON2.md` lists three shortcut tracks. The M4 fast track is E0 → E6 Part 2 → E3 → E11 → E12
   (≈ 2 h 10 min).
3. **Reference only:** `digests/` (eleven fact digests the briefs were built from), `design/` (the three competing
   season proposals, judged at the end of `SEASON2.md`), and each episode's `checks/` (the offline scripts behind its
   MEASURED claims).

Every fact in a brief has one of four tags: READ IN CODE (path:line at `b75a300`), TEAM NOTES, MEASURED or INFERRED.
An INFERRED fact also says what would settle it.

## What to do next

1. **Today (M4 is due 12-01, 22:00 ET):** don't render anything yet. Read the E12 brief as a study sheet for the
   15-minute talk. Then run the free GitHub check G1 (E11/E12 "live captures"), which confirms CI is green on the
   final hash. That check also serves the hand-in.
2. **Make the toolkit PR first.** `careonex_kit.py` needs the new colours and helpers and the shared set pieces
   (V-A `RequestTrace`, V-E `FencedBuilding`, V-G `LayerStack`, V-J `CostMeters`). Every scene depends on them
   (`SEASON2.md`, "Order of work").
3. **Produce E0 first.** It is one part, about 19 minutes, needs no AWS capture, and every later episode links back to
   its map. It also answers her open question directly: "episode 1 = M3, episode 2 = M2?" Mostly right, with four
   corrections. **Then E6**, which explains her own graded M4 work (profiles, `127.0.0.1`, mock mode). After that,
   follow the production order in `SEASON2.md`: E11, E3, E4, E1, E2, E5, E8, E9, E7, E10, then the E12 video last.
4. **Live captures.** All of them are optional: every episode works with `illustration` panels without them. These
   are worth doing, all free:
   - **No AWS:** L2, DevTools → WS → Messages for one `just demo` call (E3; the season's most valuable capture).
     L4-e, the health-probe timeline from `just up` / `just demo` (E6; settles whether the first probe is green or
     red). L6, a timed clean-clone `just demo` (E12). G1, `gh api` check-runs and branch protection on the final hash
     (E11, E12).
   - **Read-only AWS** (her own SSO login, `--profile careonex-team`): A6/A7, what is still in ECR and ECS (E8).
     A11, which dashboards, alarms and log groups are left (E10). A14 needs Nadir: Cost Explorer for 11-11 → 11-26,
     which settles the "≈ $79–92" M3 cost. A8 and A9 cost a few cents; post in the team chat first. Never run
     `get-secret-value` or anything under `careonex-*`.
   - Raw output goes to `references-private/` (git-ignored). Commit only redacted copies tagged CAPTURED LIVE + date.
5. **Publish into the video repo** (`docs/` and `AGENTS.md` there give the rules):
   - The plan: `SEASON2.md` and this README go to `videos/careonex-series/` in one docs PR (the `plan/careonex-season2`
     branch).
   - Each episode: open one GitHub issue (template *Episode request*) and one draft PR on branch `episode/<slug>`,
     touching only `videos/<slug>/`. Copy `episodes/<slug>/BRIEF.md` and `checks/` there, then add `video.yaml`,
     the script, scenes, `exercises.md`, SOURCES and REVIEW as the playbook says.
   - Keep `digests/` and `design/` out of the public repo; they are working files. Handles and surnames have been
     replaced with first names, but they still quote a lot of raw repo detail.
   - Before any push, run the privacy sweep over everything you copy. These must all come back empty: 12-digit
     numbers, `awsapps`, e-mail addresses, the real host, KB or data-source ids, GitHub handles (always write
     `<owner>/AC215_CareOneX`), and git author strings other than first names.
6. **One housekeeping item outside this folder.** An earlier measurement run left
   `src/retrieve/careonex_retrieve/__pycache__/` in the read-only milestone4 checkout. Delete it in that checkout. From
   now on, run every check that imports repo code with `python3 -B` from a scratch copy (`SEASON2.md`, "Measurement
   hygiene").
