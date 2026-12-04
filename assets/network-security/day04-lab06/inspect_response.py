"""Compute selected intervals in fictional response timelines."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path


STAGES = ("received", "applied", "verified", "recovered")


def instant(value):
    if value is None:
        return None
    dt = datetime.fromisoformat(value)
    if dt.utcoffset() is None:
        raise ValueError("timestamp needs a UTC offset")
    return dt.astimezone(timezone.utc)


def seconds(first, last):
    return (last - first).total_seconds() if first is not None and last is not None else None


def inspect(rows):
    if len({row["id"] for row in rows}) != len(rows):
        raise ValueError("duplicate timeline ID")
    results = []
    for row in rows:
        received, applied, verified, recovered = (instant(row[name]) for name in STAGES)
        ordered = [value for value in (received, applied, verified, recovered) if value is not None]
        if ordered != sorted(ordered):
            raise ValueError(f"out-of-order phases: {row['id']}")
        results.append(dict(
            id=row["id"], to_applied_seconds=seconds(received, applied),
            applied_to_verified_seconds=seconds(applied, verified),
            to_recovered_seconds=seconds(received, recovered),
        ))
    return results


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
