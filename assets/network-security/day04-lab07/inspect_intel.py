"""Compare synthetic indicator ranges and contextual categories, without network I/O."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path


def instant(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError("timestamp needs a UTC offset")
    return value.astimezone(timezone.utc)


def name(value):
    return value.lower().removesuffix(".")


def inspect(data):
    reports = []
    for row in data["reports"]:
        first, last = instant(row["start"]), instant(row["end"])
        if first >= last:
            raise ValueError("report interval must be increasing")
        reports.append((row, first, last))

    result = []
    for obs in data["observations"]:
        when = instant(obs["time"])
        inside, outside, context = [], [], []
        for row, first, last in reports:
            if name(row["infra"]) != name(obs["infra"]):
                continue
            if first <= when < last:
                inside.append(row["id"])
                if obs["capability"] and obs["capability"] == row["capability"]:
                    context.append(row["id"])
            else:
                outside.append(row["id"])
        result.append(dict(
            id=obs["id"], in_window=inside, outside_window=outside, context_candidates=context,
        ))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(data)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
