"""Compare synthetic scheduled-task runs with earlier task definitions."""
import argparse
from datetime import datetime
import json
from pathlib import Path


def time(row):
    result = datetime.fromisoformat(row["time"])
    if result.utcoffset() is None:
        raise ValueError("Timestamp must include a UTC offset")
    return result


def host_boot(row):
    return row["host"], row["boot"]


def key(row):
    return (*host_boot(row), row["task"])


def compare(rows, window):
    changes = {}
    for row in rows:
        if row["kind"] in {"create", "update"}:
            changes.setdefault(key(row), []).append(row)

    outcomes = []
    for row in rows:
        if row["kind"] != "run":
            continue
        candidates = []
        for change in changes.get(key(row), []):
            age = (time(row) - time(change)).total_seconds()
            if 0 <= age <= window:
                candidates.append({"record": change["id"], "kind": change["kind"], "age_seconds": age})
        candidates.sort(key=lambda candidate: candidate["age_seconds"], reverse=True)
        outcomes.append({"run": row["id"], "candidates": candidates})
    return outcomes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("window", type=int)
    args = parser.parse_args()
    if args.window < 0:
        parser.error("window must not be negative")
    data = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(compare(data, args.window), indent=2))
