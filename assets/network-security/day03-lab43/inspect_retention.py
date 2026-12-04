"""Review the retention stages of fictional log records without changing storage."""
import argparse
from datetime import datetime
import json
from pathlib import Path


SECONDS_PER_DAY = 86400


def instant(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError("timestamps require a UTC offset")
    return value


def stage(age, policy, hold):
    if age < 0:
        return "future"
    if policy is None:
        return "unknown_policy"

    hot, warm, end = (policy[name] for name in ("hot_days", "warm_days", "end_days"))
    if not 0 <= hot <= warm <= end:
        raise ValueError("policy boundaries must be nonnegative and ordered")
    if age < hot * SECONDS_PER_DAY:
        return "hot"
    if age < warm * SECONDS_PER_DAY:
        return "warm"
    if age < end * SECONDS_PER_DAY:
        return "archive"
    return "hold_review" if hold else "end_review"


def inspect(data, cutoff):
    rows = []
    for log in data["logs"]:
        age = (cutoff - instant(log["time"])).total_seconds()
        rows.append(dict(
            id=log["id"], dataset=log["dataset"], age_seconds=age,
            stage=stage(age, data["policy"].get(log["dataset"]), log.get("hold", False)),
        ))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("cutoff")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(data, instant(args.cutoff))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
