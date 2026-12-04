"""Compare window and category filters in a synthetic investigation view."""
import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path


def instant(text):
    dt = datetime.fromisoformat(text)
    if dt.utcoffset() is None:
        raise ValueError("timestamp needs a UTC offset")
    return dt.astimezone(timezone.utc)


def inspect(rows, start, minutes, view):
    end = start + timedelta(minutes=minutes)
    selected, excluded_filter, outside_window = [], [], []
    for row in rows:
        when = instant(row["time"])
        if not start <= when < end:
            outside_window.append(row["id"])
        elif view == "failures" and (row["kind"], row["result"]) != ("identity", "failure"):
            excluded_filter.append(row["id"])
        else:
            selected.append(row["id"])
    return dict(
        start=start.isoformat(), end=end.isoformat(), view=view,
        selected_count=len(selected), selected=selected, excluded_filter=excluded_filter,
        outside_window=outside_window,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("start")
    parser.add_argument("minutes", type=int)
    parser.add_argument("view", choices=("failures", "all"))
    args = parser.parse_args()
    if not 1 <= args.minutes <= 1440:
        parser.error("minutes must be from 1 to 1440")
    try:
        rows = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(rows, instant(args.start), args.minutes, args.view)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
