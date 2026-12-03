"""Find candidate service logons for fictional successful Kerberos ticket issues."""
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
    return row["account"], row["service"]


def compare(rows, window):
    authentications = {}
    for row in rows:
        if row["kind"] == "service_auth" and row["package"] == "Kerberos" and row["result"] == "success":
            authentications.setdefault(key(row), []).append(row)

    outcomes = []
    for row in rows:
        if row["kind"] != "service_ticket" or row["result"] != "success":
            continue
        candidates = []
        for later in authentications.get(key(row), []):
            delay = (time(later) - time(row)).total_seconds()
            if 0 <= delay <= window:
                candidates.append({"record": later["id"], "seconds": delay})
        candidates.sort(key=lambda candidate: candidate["seconds"])
        outcomes.append({"ticket_issue": row["id"], "candidates": candidates})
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
