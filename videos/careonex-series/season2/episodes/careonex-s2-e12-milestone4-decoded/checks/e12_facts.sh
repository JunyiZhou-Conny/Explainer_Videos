#!/usr/bin/env bash
# E12 offline facts (MEASURED). Read-only on a checkout of milestone4 @ b75a300; no AWS, no network.
# Usage: bash e12_facts.sh /path/to/AC215_CareOneX
set -uo pipefail
R="${1:?repo path}"; cd "$R"
echo "HEAD: $(git rev-parse --short HEAD)"
echo "== 1. what plain 'docker compose up' starts, before and after 3fa3d40"
T=$(mktemp); git show 3fa3d40^:docker-compose.yml > "$T"
echo "before: $(docker compose --project-directory . -f "$T" config --services | sort | tr '\n' ' ')"
echo "after:  $(docker compose config --services | sort | tr '\n' ' ')"
echo "all profiles: $(docker compose --profile '*' config --services | wc -l) services"
rm -f "$T"
echo "== 2. mock override: where CAREONEX_MOCK is set"
grep -rn 'CAREONEX_MOCK: "1"' docker-compose*.yml
echo "== 3. design doc: lines, top-level sections, mermaid blocks"
wc -l < docs/milestone4/design.md
grep -c '^## ' docs/milestone4/design.md
grep -c '```mermaid' docs/milestone4/design.md
echo "== 4. data-testid names (static + set by app.js)"
grep -o 'data-testid="[^"]*"' src/web/index.html | sort -u | wc -l
grep -o "dataset.testid='[^']*'" src/web/static/app.js | sort -u | wc -l
echo "== 5. git authors of the M4 key files (merges excluded)"
for f in docs/milestone4/design.md .github/workflows/ci.yml eslint.config.mjs ruff.toml docker-compose.mock.yml; do
  printf '%s: ' "$f"; git log --no-merges --format='%an' -- "$f" | sort | uniq -c | sed 's/^ *//' | tr '\n' ';'; echo; done
echo "== 6. Kubernetes / IaC mentions"
grep -rniE 'kubernetes|k8s|\beks\b|helm|terraform|pulumi' --include='*.md' --include='*.yml' --include='*.py' --include=justfile . | wc -l
echo "== 7. CI: secrets, push, deploy steps in ci.yml"
grep -cE 'secrets\.|docker push|aws ' .github/workflows/ci.yml || true
echo "== 8. stale-line finder (file:line only, never the hostname)"
grep -rn 'on\.aws' --include='*.md' --include='*.yml' . | cut -d: -f1,2
grep -n 'Milestone 3 is graded' README.md | cut -d: -f1
echo "== 9. decision record cited but missing"
ls docs/decisions; test -e docs/decisions/rag-versus-prompt-only.md && echo present || echo "rag-versus-prompt-only.md: missing"
echo "== 10. main vs milestone4"
git log -1 --format='origin/main: %h %ad' --date=short origin/main 2>/dev/null || true
git rev-list --count origin/main..HEAD 2>/dev/null | sed 's/^/commits on milestone4 not on main: /' || true
