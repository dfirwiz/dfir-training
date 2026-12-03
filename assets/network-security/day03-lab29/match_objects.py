"""Link fictional DELETE-right records to possible object deletion records."""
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
    h = row.get("handle")
    if not h or int(h, 16) == 0:
        return None
    return row["host"], row["boot"], row["pid"], row["logon"], int(h, 16)


def match(rows, window):
    accesses = {}
    for row in rows:
        if row["event"] == 4663 and row.get("access") == "DELETE" and row.get("object"):
            context = key(row)
            if context is not None:
                accesses.setdefault(context, []).append(row)
    outcomes = []
    for row in rows:
        if row["event"] != 4660:
            continue
        candidates = []
        for earlier in accesses.get(key(row), []):
            offset = (time(row) - time(earlier)).total_seconds()
            if 0 <= offset <= window:
                candidates.append({"record": earlier["id"], "object": earlier["object"], "seconds": offset})
        outcomes.append({"deletion": row["id"], "candidates": candidates})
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
