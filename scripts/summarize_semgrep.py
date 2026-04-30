#!/usr/bin/env python3
"""Parse Semgrep JSON results into results/semgrep_summary.csv."""

import csv
import json
from pathlib import Path

RESULTS_DIR = Path(__file__).resolve().parent.parent / "results" / "semgrep"
OUTPUT = Path(__file__).resolve().parent.parent / "results" / "semgrep_summary.csv"

SEVERITY_MAP = {"ERROR": "high", "WARNING": "medium", "INFO": "low"}


def parse_semgrep_json(path: Path) -> dict:
    with open(path) as f:
        data = json.load(f)
    results = data.get("results", [])
    sevs = {"high": 0, "medium": 0, "low": 0}
    rules = set()
    cwes = set()
    for r in results:
        sev = SEVERITY_MAP.get(r.get("extra", {}).get("severity", ""), "low")
        sevs[sev] += 1
        check = r.get("check_id", "")
        rules.add(check.split(".")[-1])
        for cwe in r.get("extra", {}).get("metadata", {}).get("cwe", []):
            tag = cwe.split(":")[0].strip()
            cwes.add(tag)
    return {
        "total": len(results),
        "high": sevs["high"],
        "medium": sevs["medium"],
        "low": sevs["low"],
        "rules": "; ".join(sorted(rules)) if rules else "",
        "cwes": "; ".join(sorted(cwes)) if cwes else "",
    }


def main():
    rows = []
    for f in sorted(RESULTS_DIR.glob("*.json")):
        parts = f.stem.rsplit("_", 1)
        if len(parts) != 2:
            continue
        task, variant = parts
        info = parse_semgrep_json(f)
        rows.append({"task": task, "variant": variant, **info})

    with open(OUTPUT, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["task", "variant", "total", "high", "medium", "low", "rules", "cwes"]
        )
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {OUTPUT}")


if __name__ == "__main__":
    main()
