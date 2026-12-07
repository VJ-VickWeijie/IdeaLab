"""Run the synthetic JSONL vectors against the Python reference only.

This script is provided for a later, explicitly authorized local run. It has
not been executed while preparing this teaching material.
"""

from __future__ import annotations

import json
from pathlib import Path

from reference import classify_order


ROOT = Path(__file__).resolve().parents[1]
VECTORS = ROOT / "vectors.jsonl"


def main() -> int:
    failures: list[str] = []
    with VECTORS.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue
            try:
                case = json.loads(line)
            except json.JSONDecodeError as exc:
                failures.append(f"line {line_number}: invalid JSON: {exc}")
                continue

            required = {"case_id", "amount_points", "urgent_flag", "expected_action"}
            missing = required - case.keys()
            if missing:
                failures.append(f"line {line_number}: missing fields {sorted(missing)}")
                continue

            actual = classify_order(case["amount_points"], case["urgent_flag"])
            if actual != case["expected_action"]:
                failures.append(
                    f"{case['case_id']}: expected {case['expected_action']!r}, got {actual!r}"
                )

    if failures:
        print("Vector review: FAIL")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Vector review: PASS (Python reference vs supplied synthetic vectors only)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
