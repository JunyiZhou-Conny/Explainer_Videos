#!/usr/bin/env bash
# E8 offline facts (tag MEASURED). Read-only against a checkout of milestone4 @ b75a300; no AWS, no files written.
# Usage: bash e8_facts.sh /path/to/CareOneX
# Every line that could carry the deployed hostname or a 12-digit account id is masked before printing.
set -euo pipefail
R=${1:?path to the CareOneX checkout}
cd "$R"
mask() { sed -E 's/[0-9]{12}/<TEAM_ACCOUNT_ID>/g; s#[A-Za-z0-9.-]+\.ecs\.us-east-1\.on\.aws#<SERVICE_URL>#g'; }

echo "== commit";                 git log -1 --format='%h %ad %s' --date=short
echo "== deploy files, lines";    wc -l deploy/retrieve/Dockerfile deploy/retrieve/Dockerfile.swap-model deploy/retrieve/express-service.json deploy/retrieve/README.md docker-compose.cloud.yml
echo "== commits touching deploy/retrieve (author, UTC)"
TZ=UTC git log --format='%h %ad %an | %s' --date=format-local:'%m-%d %H:%M' -- deploy/retrieve
echo "== born on";                for f in deploy/retrieve/Dockerfile deploy/retrieve/Dockerfile.swap-model deploy/retrieve/express-service.json docker-compose.cloud.yml docker-compose.cross-encoder.yml; do echo "$f: $(git log --diff-filter=A --format='%h %ai %an' -- "$f" | tail -1)"; done
echo "== cpu/memory over time"
for c in dd459dd c38c449 b75a300; do printf '%s ' "$c"; git show "$c:deploy/retrieve/express-service.json" | grep -E '"cpu"|"memory"' | tr -d ' \n'; echo; done
echo "== the commits named in the image tags"
for c in dd459dd 4e01387 7ba0d70 0d0ce6f; do git show -s --format='%h %ai %an | %s' "$c"; done
echo "== the voice client's one M3 change (the API-key header)"
TZ=UTC git log --format='%h %ad %s' --date=format-local:'%m-%d %H:%M' -S CAREONEX_RETRIEVE_API_KEY -- src/voice
echo "== express-service.json history (expect 3 commits)"
TZ=UTC git log --format='%h %ad %s' --date=format-local:'%m-%d %H:%M' -- deploy/retrieve/express-service.json
echo "== Kubernetes / kubectl mentions (expect 0)"
{ git grep -I -i -c -E 'kubernetes|kubectl' b75a300 -- . ':!snapshots' || true; } | wc -l
echo "== eks: actions in the permission set (expect 0)"
grep -c '"eks:' docs/milestone3/iam/as-built/ac215-permission-set.json || true
echo "== CI: does the build job push? (expect no push/ecr lines)"
grep -n -i -E 'docker push|\becr\b|--push|push: *true' .github/workflows/ci.yml || echo "none"
echo "== local vs cloud wiring of web (docker compose config, offline)"
docker compose config 2>/dev/null | grep 'CAREONEX_RETRIEVE_URL' | sort -u
CAREONEX_RETRIEVE_API_KEY=dummy docker compose -f docker-compose.yml -f docker-compose.cloud.yml config 2>/dev/null | grep 'CAREONEX_RETRIEVE_URL' | sort -u | mask
echo "== redeploy durations (runbook timestamps, seconds)"
python3 - <<'PY'
from datetime import datetime as D
f="%H:%M:%S"
for name,a,b in [("first create","23:04:41","23:09:43"),("resize 2->4 vCPU","23:23:04","23:32:05"),
                 ("model swap","01:26:08","01:36:42"),("EMF metrics","03:08:21","03:18:53"),("API key","03:46:32","03:56:17")]:
    s=(D.strptime(b,f)-D.strptime(a,f)).seconds; print(f"{name:18s} {s:4d} s = {s/60:.1f} min")
PY
echo "== cost arithmetic (runbook per-hour prices)"
python3 - <<'PY'
alb=0.023
for size,task in [("2 vCPU / 4 GB",0.099),("4 vCPU / 8 GB",0.197)]:
    lo,hi=(task+alb+0.015)*24,(task+alb+0.035)*24
    print(f"{size}: {lo:.2f}-{hi:.2f} $/day, {lo*30:.0f}-{hi*30:.0f} $/30 days")
lo,hi=(0.197+alb+0.015)*24,(0.197+alb+0.035)*24
# 2026-11-11 23:04 UTC to some time on 2026-11-26 (teardown hour not recorded)
d0,d1=(24*60-(23*60+4))/1440+14,(24*60-(23*60+4))/1440+15
print(f"11-11 23:04 -> 11-26: {d0:.2f}-{d1:.2f} days -> ${lo*d0:.0f}-${hi*d1:.0f}")
print(f"Fargate list-price check (INFERRED prices $0.04048/vCPU-h, $0.004445/GB-h): 2/4 -> {2*0.04048+4*0.004445:.4f}, 4/8 -> {4*0.04048+8*0.004445:.4f} $/h")
PY
