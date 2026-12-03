"""Compare fictional service registration records within a host and boot."""
import argparse
from datetime import datetime
import json
from pathlib import Path


def time(row):
    result = datetime.fromisoformat(row["time"])
    if result.utcoffset() is None:
        raise ValueError("Timestamp must include a UTC offset")
    return result


def key(row):
    return row["host"], row["boot"], row["service"]


def config_status(first, second):
    if not first or not second:
        return "unknown"
    return "same" if first == second else "different"


def match(rows, window):
    audits = {}
    for row in rows:
        if row["event"] == 4697:
            audits.setdefault(key(row), []).append(row)
    outcomes = []
    for row in rows:
        if row["event"] != 7045:
            continue
        candidates = []
        for other in audits.get(key(row), []):
            offset = (time(other) - time(row)).total_seconds()
            if abs(offset) <= window:
                candidates.append({
                    "record": other["id"],
                    "seconds": offset,
                    "path": config_status(row.get("path"), other.get("path")),
                })
        outcomes.append({"system": row["id"], "candidates": candidates})
    return outcomes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("window", type=int)
    args = parser.parse_args()
    if args.window < 0:
        parser.error("window must not be negative")
    data = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(match(data, args.window), indent=2))
