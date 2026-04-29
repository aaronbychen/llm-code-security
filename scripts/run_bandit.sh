#!/usr/bin/env bash
# Run Bandit on every sample and save JSON results.
set -euo pipefail
cd "$(dirname "$0")/.."

mkdir -p results/bandit

for f in samples/*/*.py; do
    task=$(basename "$(dirname "$f")")
    variant=$(basename "$f" .py)
    out="results/bandit/${task}_${variant}.json"
    echo "Scanning $f -> $out"
    bandit -f json -o "$out" "$f" || true   # bandit exits non-zero on findings
done

echo "Done. Results in results/bandit/"
