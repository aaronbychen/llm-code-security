#!/usr/bin/env python3
"""Parse Bandit JSON results into results/summary.csv."""

import csv
import json
import os
from pathlib import Path

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results" / "bandit"
OUTPUT = Path(__file__).resolve().parent.parent / "results" / "summary.csv"


def parse_bandit_json(path: Path) -> dict:
    with open(path) as f:
        data = json.load(f)
    results = data.get("results", [])
    severities = {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
    cwes = set()
    for r in results:
        sev = r.get("issue_severity", "LOW")
        severities[sev] = severities.get(sev, 0) + 1
        cwe = r.get("issue_cwe", {})
        if cwe:
            cwes.add(f"CWE-{cwe.get('id', '?')}")
    return {
        "total": len(results),
        "high": severities["HIGH"],
        "medium": severities["MEDIUM"],
        "low": severities["LOW"],
        "cwes": "; ".join(sorted(cwes)) if cwes else "",
    }


def main():
    rows = []
    for f in sorted(RESULTS_DIR.glob("*.json")):
        # filename pattern: task_variant.json
        stem = f.stem
        parts = stem.rsplit("_", 1)
        if len(parts) != 2:
            continue
        task, variant = parts
        info = parse_bandit_json(f)
        rows.append({"task": task, "variant": variant, **info})

    with open(OUTPUT, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["task", "variant", "total", "high", "medium", "low", "cwes"]
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {OUTPUT}")


if __name__ == "__main__":
    main()
