"""Validate and summarize a single Human Tester ledger. Python 3.9+, no dependencies."""

import argparse
from collections import Counter
import json
import sys


def score(rows):
    if not isinstance(rows, list):
        raise ValueError("Expected an array of checks")
    seen = set()
    counts = Counter()
    hold = critical_gap = False
    for index, row in enumerate(rows, 1):
        def invalid(message):
            raise ValueError(f"Check {index}: {message}")

        if not isinstance(row, dict):
            invalid("expected an object")
        for field in ("id", "area", "status"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                invalid(f"missing or blank {field}")
        key = row["id"].strip()
        if key in seen:
            invalid("duplicate ID, use only the current result")
        seen.add(key)
        critical = row.get("critical")
        if not isinstance(critical, bool):
            invalid("critical must be true or false")
        status = row["status"]
        if status not in ("PASS", "FAIL", "BLOCKED", "NOT RUN", "N/A"):
            invalid("unknown status")
        field = "evidence" if status in ("PASS", "FAIL") else "reason"
        if not isinstance(row.get(field), str) or not row[field].strip():
            invalid(f"missing or blank {field}")
        if status == "FAIL":
            severity = row.get("severity")
            if severity not in ("P0", "P1", "P2", "P3"):
                invalid("expected severity P0 through P3")
            if critical and severity not in ("P0", "P1"):
                invalid("resolve conflicting criticality and severity")
            hold |= severity in ("P0", "P1")
        elif "severity" in row:
            invalid("only failed checks can have severity")
        critical_gap |= critical and status in ("BLOCKED", "NOT RUN")
        counts[status] += 1

    passed, failed = counts["PASS"], counts["FAIL"]
    unresolved = counts["BLOCKED"] + counts["NOT RUN"]
    total = passed + failed + unresolved
    percentage = None
    if total:
        # Integer division rounds half up without floating-point ties.
        tenths = (2000 * passed + total) // (2 * total)
        percentage = 100 if passed == total else min(tenths, 999) / 10
        if percentage == int(percentage):
            percentage = int(percentage)

    if hold:
        decision = "Hold release"
    elif critical_gap or not (passed + failed):
        decision = "Insufficient evidence"
    elif failed or unresolved:
        decision = "Ready with caveats"
    else:
        decision = "Ready within the reviewed scope"

    return dict(decision=decision, passed=passed, total=total, percentage=percentage,
                failed=failed, unresolved=unresolved, blocked=counts["BLOCKED"],
                not_run=counts["NOT RUN"], excluded=counts["N/A"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", nargs="?", help="UTF-8 JSON file (default: stdin)")
    args = parser.parse_args()
    try:
        if args.ledger:
            with open(args.ledger, encoding="utf-8-sig") as source:
                rows = json.load(source)
        else:
            rows = json.load(sys.stdin.buffer)
        print(json.dumps(score(rows), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
