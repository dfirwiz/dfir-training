"""Compare two synthetic ranges in seconds, using closed intervals."""
import argparse
import json
from pathlib import Path


def compare(data, first, second):
    if data["unit"] != "seconds":
        raise ValueError("expected one common unit: seconds")
    a, b = (data["intervals"][identifier] for identifier in (first, second))
    for bounds in (a, b):
        if len(bounds) != 2 or any(type(value) is not int for value in bounds):
            raise ValueError("each range needs two integer bounds")
        if bounds[0] > bounds[1]:
            raise ValueError("earliest time exceeds latest")
    if a[1] < b[0]:
        return "before"
    if b[1] < a[0]:
        return "after"
    return "overlap_or_touch"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("first")
    parser.add_argument("second")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        print(compare(data, args.first, args.second))
    except (OSError, KeyError, ValueError, TypeError) as error:
        parser.error(str(error))
