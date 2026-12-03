"""Reassemble fictional PowerShell log fragments as text, without running them."""
import argparse
import json
from pathlib import Path


def summarize(key, rows):
    totals = {row["total"] for row in rows}
    fragments = {}
    for row in rows:
        fragments.setdefault(row["number"], set()).add(row["text"])

    result = dict(zip(("host", "channel", "run", "block"), key))
    if len(totals) != 1 or any(len(values) != 1 for values in fragments.values()):
        return {**result, "status": "conflict"}
    total = totals.pop()
    if not 1 <= total <= 10000 or any(not 1 <= n <= total for n in fragments):
        return {**result, "status": "invalid"}
    missing = sorted(set(range(1, total + 1)) - fragments.keys())
    if missing:
        return {**result, "status": "incomplete", "missing": missing}
    joined = "".join(next(iter(fragments[n])) for n in range(1, total + 1))
    return {**result, "status": "complete", "text": joined}


def compare(rows):
    groups = {}
    for row in rows:
        key = row["host"], row["channel"], row["run"], row["block"]
        groups.setdefault(key, []).append(row)
    return [summarize(key, group) for key, group in groups.items()]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    data = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(compare(data), ensure_ascii=True, indent=2))
