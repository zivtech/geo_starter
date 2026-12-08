#!/usr/bin/env bash
set -euo pipefail
shopt -s nullglob

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
validator="$root/tools/validate-draft-article.php"
examples="$root/docs/api/examples"

php "$validator" "$examples/draft-article.valid.json"
php "$root/tests/draft-article-importer-contract.php"

invalid_fixtures=("$examples"/draft-article.invalid-*.json)
if [ "${#invalid_fixtures[@]}" -eq 0 ]; then
  echo "Expected at least one draft-article.invalid-*.json fixture." >&2
  exit 1
fi

for fixture in "${invalid_fixtures[@]}"; do
  set +e
  php "$validator" "$fixture"
  status=$?
  set -e
  if [ "$status" -ne 1 ]; then
    echo "Expected schema-invalid fixture to exit 1 (got $status): $fixture" >&2
    exit 1
  fi
done
