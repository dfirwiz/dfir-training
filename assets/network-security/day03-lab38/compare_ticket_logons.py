"""Compare fictional successful ticket requests with target logon evidence."""
import argparse
from datetime import datetime
import json
from pathlib import Path
from uuid import UUID


def time(row):
    result = datetime.fromisoformat(row["time"])
    if result.utcoffset() is None:
        raise ValueError("Timestamp must include a UTC offset")
    return result


def guid(value):
    if value is None or value == "":
        return None
    parsed = UUID(value)
    return parsed if parsed.int else None


def comparison(ticket, logon):
    try:
        first = guid(ticket.get("guid"))
        second = guid(logon.get("guid"))
    except (ValueError, TypeError, AttributeError):
        return None
    if first is None or second is None:
        return "context_only"
    if first == second:
        return "guid_match"
    return None


def key(row):
    if not row.get("account") or not row.get("target"):
        return None
    return row["account"], row["target"]


def compare(rows, window):
    logons = {}
    for row in rows:
        if row["event"] == 4624 and row["package"] in {"Kerberos", "Negotiate"}:
            context = key(row)
            if context is not None:
                logons.setdefault(context, []).append(row)

    outcomes = []
    for row in rows:
        if row["event"] != 4769 or row["status"] != "0x0":
            continue
        options = []
        for logon in logons.get(key(row), []):
            delay = (time(logon) - time(row)).total_seconds()
            if not 0 <= delay <= window:
                continue
            reason = comparison(row, logon)
            if reason is not None:
                options.append({"record": logon["id"], "seconds": delay, "reason": reason})
        options.sort(key=lambda candidate: candidate["seconds"])
        outcomes.append({"ticket": row["id"], "candidates": options})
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
