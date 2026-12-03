"""List context-matched flow candidates in the fictional WFP exercise."""
import argparse
from datetime import datetime
import json
from pathlib import Path

CONNECTION_EVENTS = {5156, 5157}
KEY_FIELDS = ("transport", "direction", "src", "sport", "dst", "dport")


def instant(entry):
    result = datetime.fromisoformat(entry["time"])
    if result.utcoffset() is None:
        raise ValueError("Timestamp must include a UTC offset")
    return result


def context(entry):
    return tuple(entry[field] for field in KEY_FIELDS)


def compare(data, window):
    flows = [(context(row), instant(row), row["id"]) for row in data["edge"]]
    results = []
    for event in data["wfp"]:
        if event["event_id"] not in CONNECTION_EVENTS:
            continue
        start = instant(event)
        key = context(event)
        candidates = []
        for considered, when, record in flows:
            difference = (when - start).total_seconds()
            if considered == key and abs(difference) <= window:
                candidates.append({"record": record, "difference_seconds": difference})
        results.append({"wfp": event["id"], "candidates": candidates})
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("window", type=int, help="Maximum absolute time difference in seconds")
    args = parser.parse_args()
    if args.window < 0:
        parser.error("window must not be negative")
    data = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(compare(data, args.window), indent=2))
