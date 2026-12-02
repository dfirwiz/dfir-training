"""Compare fictional read counts with a baseline of comparable time windows."""
import argparse
from fractions import Fraction
import json
from pathlib import Path


def evaluate(row):
    values = row["baseline"]
    current = row["current"]
    complete = row["complete"]
    if any(type(n) is not int or n < 0 for n in [*values, current]):
        raise ValueError("Counts must be nonnegative integers")
    if type(complete) is not bool:
        raise ValueError("complete must be true or false")
    count = len(values)
    total = sum(values)
    result = {"id": row["id"], "windows": count, "mean": None, "ratio": None, "review": None}
    if complete and count >= 5:
        result["mean"] = str(Fraction(total, count))
        if total:
            result["ratio"] = str(Fraction(current * count, total))
            result["review"] = current * count >= 3 * total
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    path = parser.parse_args().input
    rows = json.loads(path.read_text(encoding="utf-8"))
    print(json.dumps([evaluate(row) for row in rows], indent=2))
