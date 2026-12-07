"""Compare synthetic half-open source ranges with an investigation window."""
import argparse
import json
from pathlib import Path


def coverage(data, source, start, end):
    if data["unit"] != "seconds" or not 0 <= start < end:
        raise ValueError("expected a nonempty range in seconds")
    intervals = []
    for bounds in data["sources"][source]:
        if len(bounds) != 2 or any(type(value) is not int for value in bounds):
            raise ValueError("each range needs two integer bounds")
        lo, hi = bounds
        if not 0 <= lo < hi:
            raise ValueError("expected nonempty input ranges")
        lo, hi = max(start, lo), min(end, hi)
        if lo < hi:
            intervals.append((lo, hi))
    cursor = start
    gaps = []
    for lo, hi in sorted(intervals):
        if lo > cursor:
            gaps.append([cursor, lo])
        cursor = max(cursor, hi)
    if cursor < end:
        gaps.append([cursor, end])
    total = end - start
    return dict(total_seconds=total, covered_seconds=total - sum(hi - lo for lo, hi in gaps), gaps=gaps)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("source")
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(coverage(data, args.source, args.start, args.end), indent=2))
    except (OSError, KeyError, ValueError, TypeError) as error:
        parser.error(str(error))
