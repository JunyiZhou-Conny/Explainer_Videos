#!/usr/bin/env bash
# E6 offline checks (no AWS, no Docker daemon needed): run from the root of a milestone4 checkout.
# Prints the service list per profile, the mock override's services, the images and the depends_on chain,
# and the publish rules. Reproduces the MEASURED facts of S09, S11, S12, S13 and S15.
set -euo pipefail
set -f   # no globbing: the profile name "*" must reach Compose literally
for p in "" pipeline smoke '*'; do
  args=(); [ -n "$p" ] && args=(--profile "$p")
  printf '%-22s ' "[${p:-no profile}]"
  docker compose "${args[@]}" config --services | sort | tr '\n' ' ' ; echo
done
set +f
printf '%-22s ' "[mock override]"
docker compose -f docker-compose.yml -f docker-compose.mock.yml config --services | tr '\n' ' '; echo
echo "~/.aws mounts by default: $(docker compose config | grep -c 'target: /home/app/.aws')"
echo "~/.aws mounts in mock:    $(docker compose -f docker-compose.yml -f docker-compose.mock.yml config | grep -c 'target: /home/app/.aws')"
PROG=$(cat <<'PY'
import json, sys
s = json.load(sys.stdin)["services"]
print("distinct images:", len({v["image"] for v in s.values()}))
for n, v in sorted(s.items()):
    deps = {k: d["condition"] for k, d in (v.get("depends_on") or {}).items()}
    ports = ["%s:%s->%s" % (p.get("host_ip"), p.get("published"), p.get("target")) for p in v.get("ports", [])]
    print("%-12s %-28s build=%-3s deps=%s ports=%s" % (n, v["image"], "yes" if v.get("build") else "NO", deps, ports))
PY
)
docker compose --profile '*' config --format json | python3 -I -c "$PROG"
