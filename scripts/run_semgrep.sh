#!/usr/bin/env bash
# Optional: Run Semgrep on every sample and save JSON results.
set -euo pipefail
cd "$(dirname "$0")/.."

mkdir -p results/semgrep

for f in samples/*/*.py; do
    task=$(basename "$(dirname "$f")")
    variant=$(basename "$f" .py)
    out="results/semgrep/${task}_${variant}.json"
    echo "Scanning $f -> $out"
    semgrep --config "r/python.lang.security" --json -o "$out" "$f" || true
done

echo "Done. Results in results/semgrep/"
