"""Group the fictional Linux audit records within a host and boot."""
import argparse
import json
from pathlib import Path


def outcome(records):
    states = {row.get("success") for row in records if row["type"] == "SYSCALL"}
    states &= {"yes", "no"}
    if len(states) == 2:
        return "ambiguous"
    if "yes" in states:
        return "success"
    if "no" in states:
        return "failure"
    return "unknown"


def group(rows, host, boot):
    groups = {}
    for row in rows:
        if (row["host"], row["boot"]) == (host, boot):
            groups.setdefault((row["stamp"], row["serial"]), []).append(row)
    return [
        dict(
            stamp=stamp,
            serial=serial,
            status=outcome(records),
            types=[row["type"] for row in records],
            paths=[row["name"] for row in records if row["type"] == "PATH"],
        )
        for (stamp, serial), records in groups.items()
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("host")
    parser.add_argument("boot")
    args = parser.parse_args()
    rows = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(group(rows, args.host, args.boot), indent=2))
