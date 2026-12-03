"""Compare synthetic device recognition, bounded mounts, and file events."""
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


def compare(rows, window):
    recognized = {}
    mounts = {}
    for row in rows:
        if row["kind"] == "recognized":
            device_key = (*host_boot(row), row["device"])
            recognized.setdefault(device_key, []).append(row)
        elif row["kind"] == "mount" and row.get("end_time"):
            drive_key = (*host_boot(row), row["drive"])
            mounts.setdefault(drive_key, []).append(row)

    outcomes = []
    for file_event in rows:
        if file_event["kind"] != "file":
            continue
        drive_key = (*host_boot(file_event), file_event["drive"])
        observed = time(file_event)
        candidates = []
        for mount in mounts.get(drive_key, []):
            started = time(mount)
            ended = time({"time": mount["end_time"]})
            if not started <= observed < ended:
                continue
            device_key = (*host_boot(mount), mount["device"])
            evidence = []
            for recognition in recognized.get(device_key, []):
                age = (started - time(recognition)).total_seconds()
                if 0 <= age <= window:
                    evidence.append({"record": recognition["id"], "age_seconds": age})
            candidates.append({"mount": mount["id"], "volume": mount["volume"], "recognition": evidence})
        outcomes.append({"file": file_event["id"], "candidates": candidates})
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
