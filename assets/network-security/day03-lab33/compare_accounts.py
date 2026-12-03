"""Link fictional group additions to earlier account creation candidates."""
import argparse
from datetime import datetime
import json
from pathlib import Path


def time(row):
    result = datetime.fromisoformat(row["time"])
    if result.utcoffset() is None:
        raise ValueError("Timestamp must include a UTC offset")
    return result


def identity(row, field):
    authority = row.get("authority")
    sid = row.get(field)
    if not authority or not sid:
        return None
    return authority, sid


def compare(rows, window):
    creations = {}
    for row in rows:
        if row["event"] == 4720:
            account = identity(row, "target_sid")
            if account is not None:
                creations.setdefault(account, []).append(row)

    outcomes = []
    for row in rows:
        if row["event"] not in {4728, 4732, 4756}:
            continue
        candidates = []
        for earlier in creations.get(identity(row, "member_sid"), []):
            age = (time(row) - time(earlier)).total_seconds()
            if 0 <= age <= window:
                candidates.append({"record": earlier["id"], "age_seconds": age})
        candidates.sort(key=lambda candidate: candidate["age_seconds"], reverse=True)
        outcomes.append({"addition": row["id"], "candidates": candidates})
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
