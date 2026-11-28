#!/usr/bin/env bash
set -euo pipefail
BASE_URL="${1:-http://localhost:5000}"
curl --fail --silent "$BASE_URL/health"
echo
curl --fail --silent -X POST "$BASE_URL/tasks" -H 'Content-Type: application/json' -d '{"title":"smoke test"}'
echo
curl --fail --silent "$BASE_URL/tasks"
echo
