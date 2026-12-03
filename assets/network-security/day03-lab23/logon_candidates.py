"""Find similar failure/success rows in this lesson's fictional input."""
import argparse
from datetime import datetime
import json
from pathlib import Path


def timestamp(row):
    value = datetime.fromisoformat(row["time"])
    if value.utcoffset() is None:
        raise ValueError("Use a timestamp with a UTC offset")
    return value


def context(row):
    fields = tuple(row[name] for name in ("host", "domain", "user", "source_ip", "logon_type"))
    if any(value in (None, "", "-") for value in fields):
        return None
    return fields


def compare(rows, window):
    failures = {}
    successes = []
    for row in rows:
        if row["event_id"] not in (4624, 4625):
            continue
        key = context(row)
        if key is None:
            continue
        marked = (row["record"], timestamp(row))
        if row["event_id"] == 4625:
            failures.setdefault(key, []).append(marked)
        else:
            successes.append((key, marked))

    candidates = []
    for key, (success, ended) in successes:
        for failure, started in failures.get(key, []):
            seconds = (ended - started).total_seconds()
            if 0 < seconds <= window:
                candidates.append({"failure": failure, "success": success, "seconds": seconds})
    return candidates


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("window", type=int, help="Maximum time difference, in seconds")
    args = parser.parse_args()
    if args.window <= 0:
        parser.error("window must be positive")
    rows = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(compare(rows, args.window), indent=2))
