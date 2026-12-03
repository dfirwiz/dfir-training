"""Link fictional Defender detections to later action and error records."""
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
    detection = row.get("detection_id")
    if not detection:
        return None
    return row["host"], detection


def compare(rows, window):
    actions = {}
    for row in rows:
        if row["event"] in {1007, 1008, 1117, 1118, 1119}:
            detection = key(row)
            if detection is not None:
                actions.setdefault(detection, []).append(row)

    outcomes = []
    for row in rows:
        if row["event"] not in {1006, 1116}:
            continue
        candidates = []
        for later in actions.get(key(row), []):
            delay = (time(later) - time(row)).total_seconds()
            if 0 <= delay <= window:
                candidates.append({
                    "record": later["id"],
                    "seconds": delay,
                    "result": later["result"],
                })
        candidates.sort(key=lambda candidate: candidate["seconds"])
        outcomes.append({"detection": row["id"], "actions": candidates})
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
