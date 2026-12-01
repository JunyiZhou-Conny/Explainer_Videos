#!/usr/bin/env bash
# E10 offline facts (tag MEASURED). Read-only against a checkout of milestone4 @ b75a300; no AWS, no network,
# writes nothing inside the checkout (python runs with -B; the compose override lives in a temp dir that is removed).
# Usage: bash e10_facts.sh /path/to/CareOneX
# Anything that could look like an account id or the deployed hostname is masked before printing.
set -euo pipefail
R=${1:?path to the CareOneX checkout}
cd "$R"
mask() { sed -E 's/[0-9]{12,}/<NUMBER>/g; s#[A-Za-z0-9.-]+\.ecs\.us-east-1\.on\.aws#<SERVICE_URL>#g'; }

echo "== commit";  git log -1 --format='%h %ad %s' --date=short
echo "== monitoring files, lines"
wc -l src/retrieve/careonex_retrieve/telemetry.py deploy/monitoring/dashboard.json deploy/monitoring/alarms.sh docs/milestone3/monitoring.md
echo "== born on (monitoring)"
git log --all --format='%h %ad | %s' --date=format-local:'%Y-%m-%d %H:%M UTC' -- \
  src/retrieve/careonex_retrieve/telemetry.py deploy/monitoring docs/milestone3/monitoring.md | TZ=UTC cat
echo "== the one call site, and the human log line next to it"
grep -n 'telemetry.emit\|q=%r\|query\[:80\]' src/retrieve/careonex_retrieve/retriever.py
echo "== where CAREONEX_EMF is switched on (expect: telemetry.py and express-service.json only)"
git grep -n 'CAREONEX_EMF' -- '*.py' '*.yml' '*.json' justfile ':!snapshots' || true
echo "== metric widgets on the dashboard (expect 8)"
grep -c '"type": "metric"' deploy/monitoring/dashboard.json
echo "== alarm rules (DRY_RUN prints, creates nothing)"
env -u AWS_PROFILE DRY_RUN=1 ACCT=ACCOUNTID LB_DIM=app/LB/id TG_DIM=targetgroup/TG/id bash deploy/monitoring/alarms.sh \
  | grep -o -E -- '--alarm-name [^ ]+|--statistic [^ ]+|--extended-statistic [^ ]+|--period [^ ]+|--evaluation-periods [^ ]+|--threshold [^ ]+|--comparison-operator [^ ]+|--treat-missing-data [^ ]+' \
  | paste -sd' ' | sed 's/--alarm-name/\n--alarm-name/g' | sed '/^$/d'
echo "== the EMF records, built by telemetry.emf_record itself (timestamp masked)"
python3 -B - "$R/src/retrieve/careonex_retrieve/telemetry.py" <<'PY'
import importlib.util, json, sys, types, os, io, contextlib
spec = importlib.util.spec_from_file_location("telemetry", sys.argv[1]); t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
ok = types.SimpleNamespace(rerank_mode="cross_encoder", latency_ms=442, rerank_latency_ms=419, rerank_status="used", rerank_error=None, passages=[1, 2, 3])
late = types.SimpleNamespace(rerank_mode="cross_encoder", latency_ms=455, rerank_latency_ms=1003, rerank_status="fallback", rerank_error="timeout: over 1000 ms", passages=[1, 2, 3, 4, 5])
for name, r in (("11-12 lookup", ok), ("a late reranker", late)):
    d = t.emf_record(r); d["_aws"]["Timestamp"] = "<EPOCH_MS>"; print(name + ":", json.dumps(d))
print("bytes per EMF line:", len(json.dumps(t.emf_record(ok))))
for value in ("true", "1"):
    os.environ["CAREONEX_EMF"] = value; buf = io.StringIO()
    with contextlib.redirect_stdout(buf): t.emit(ok)
    print(f"CAREONEX_EMF={value!r}: {len(buf.getvalue().splitlines())} line(s) printed")
PY
echo "== mock mode + EMF override resolves (compose config only, nothing started)"
TMP=$(mktemp -d); printf 'services:\n  retrieve:\n    environment:\n      CAREONEX_EMF: "1"\n' > "$TMP/emf.yml"
docker compose -f docker-compose.yml -f docker-compose.mock.yml -f "$TMP/emf.yml" config retrieve 2>/dev/null \
  | grep -E 'CAREONEX_(EMF|MOCK)|CAREONEX_RETRIEVE_RERANK' | mask || echo "(docker compose not available)"
rm -rf "$TMP"
echo "== log streams (library defaults): root logging -> stderr; uvicorn access -> stdout"
python3 -B -c 'import logging,sys; print("basicConfig StreamHandler -> stderr:", logging.StreamHandler().stream is sys.stderr)'
echo "== percentiles vs average (the 100 dots)"
python3 -B - <<'PY'
import math, statistics as s
def nearest_rank(xs, p): xs = sorted(xs); return xs[max(0, math.ceil(p / 100 * len(xs)) - 1)]
for slow in (5, 6):
    xs = [300] * (100 - slow) + [3000] * slow
    print(f"{100-slow} x 300 ms + {slow} x 3000 ms: average {s.mean(xs):.0f} ms, p95 (nearest rank) {nearest_rank(xs, 95)} ms, p99 {nearest_rank(xs, 99)} ms")
print("three lookups in a 5-minute bucket (590, 600, 612): p95 =", nearest_rank([590, 600, 612], 95), "ms = the slowest one")
PY
echo "== cost arithmetic (prices from the team docs)"
python3 -B - <<'PY'
alb = 0.023
for size, task in (("2 vCPU / 4 GB", 0.099), ("4 vCPU / 8 GB", 0.197)):
    lo, hi = (task + alb + 0.015), (task + alb + 0.035)
    print(f"ECS {size}: ${lo:.3f}-{hi:.3f}/h = ${lo*24:.2f}-{hi*24:.2f}/day")
print("2 vCPU, task + ALB only (no IPv4): $%.2f/day" % ((0.099 + alb) * 24))
print("$1.70/day x 30 = $%.0f" % (1.70 * 30))
lo, hi = (0.197 + alb + 0.015) * 24, (0.197 + alb + 0.035) * 24
print("11-11 23:04 -> 11-26 (14.0-15.0 days): $%.0f-%.0f" % (14.0 * lo, 15.0 * hi))
print("one idle week: $%.2f-%.2f" % (7 * lo, 7 * hi))
job = 319 * 0.736 / 3600
print("graded training job: 319 s x $0.736/h = $%.4f; idle week / job = %.0f-%.0fx" % (job, 7 * lo / job, 7 * hi / job))
print("failed 11-04 job: 1335 s x $1.41/h = $%.2f" % (1335 * 1.41 / 3600))
print("Nova 5-min test: input 300 s x 25 tok/s x $3/M = $%.4f; 2 min of speech out x 25 x $12/M = $%.4f" % (300 * 25 * 3e-6, 120 * 25 * 12e-6))
PY
