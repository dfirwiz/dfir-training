"""Compare fictional Windows evidence for one successful logon."""
import argparse
from datetime import datetime
import json
from pathlib import Path


def instant(row):
    value = datetime.fromisoformat(row["time"])
    if value.utcoffset() is None:
        raise ValueError("timestamps require a UTC offset")
    return value


def scope(row):
    return row["host"], row["boot"]


def inspect(rows, anchor_id, window):
    anchors = [r for r in rows if r["id"] == anchor_id and r.get("event") == 4624]
    if len(anchors) != 1 or not anchors[0].get("session"):
        raise ValueError("choose one successful logon with a session")
    anchor = anchors[0]

    def elapsed(row):
        return (instant(row) - instant(anchor)).total_seconds()

    included = [r for r in rows if 0 <= elapsed(r) <= window]
    included.sort(key=instant)
    processes = [
        r for r in included
        if r.get("event") == 4688 and scope(r) == scope(anchor)
        and r.get("session") == anchor["session"]
    ]
    blocks = []
    for row in included:
        if row.get("event") != 4104 or scope(row) != scope(anchor):
            continue
        candidates = [
            p["id"] for p in processes
            if row.get("pid") is not None and p.get("pid") == row["pid"]
            and instant(p) <= instant(row)
        ]
        if candidates:
            blocks.append(dict(id=row["id"], seconds=elapsed(row), process_candidates=candidates))

    transactions = [
        dict(id=r["id"], seconds=elapsed(r), outcome=r["outcome"])
        for r in included if r.get("kind") == "app" and r.get("origin") == anchor_id
    ]
    return dict(
        anchor=anchor_id,
        processes=[dict(id=p["id"], seconds=elapsed(p)) for p in processes],
        script_blocks=blocks,
        transactions=transactions,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("anchor")
    parser.add_argument("window", type=int)
    args = parser.parse_args()
    if args.window < 0:
        parser.error("window must not be negative")
    try:
        rows = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(rows, args.anchor, args.window)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
