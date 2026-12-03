"""Compare timing and context in the fictional process-creation records."""
import argparse
from datetime import datetime
import json
from pathlib import Path, PureWindowsPath


def pid(value):
    if isinstance(value, int):
        return value
    return int(value, 16 if value.lower().startswith("0x") else 10)


def context(row):
    return row["host"], row["boot"], str(PureWindowsPath(row["image"])).casefold(), pid(row["pid"])


def instant(row):
    value = datetime.fromisoformat(row["time"])
    if value.utcoffset() is None:
        raise ValueError("Timestamp must include a UTC offset")
    return value


def compare(rows, window):
    sysmon = {}
    for row in rows["sysmon"]:
        sysmon.setdefault(context(row), []).append((row["id"], instant(row)))
    results = []
    for row in rows["security"]:
        when = instant(row)
        candidates = []
        for record, found in sysmon.get(context(row), []):
            difference = (found - when).total_seconds()
            if abs(difference) <= window:
                candidates.append({"record": record, "difference_seconds": difference})
        results.append({"security": row["id"], "candidates": candidates})
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("window", type=int, help="Maximum absolute time difference in seconds")
    args = parser.parse_args()
    if args.window < 0:
        parser.error("window must not be negative")
    rows = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(compare(rows, args.window), indent=2))
