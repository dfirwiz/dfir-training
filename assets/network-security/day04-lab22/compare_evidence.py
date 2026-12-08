"""Compare competing explanations using an offline evidence table."""
import argparse
import json
from pathlib import Path

HYPOTHESES = ("H1", "H2", "H3")


def compare(data, excluded):
    counts = dict.fromkeys(HYPOTHESES, 0)
    used = {}
    seen = set()
    ignored = []
    for row in data["evidence"]:
        identifier, origin, state = row["id"], row["origin"], row["state"]
        weakens = frozenset(row["weakens"])
        if identifier in seen or state not in ("verified", "copy", "gap") or not weakens <= counts.keys():
            raise ValueError("unexpected or duplicate evidence")
        seen.add(identifier)
        if identifier in excluded or state != "verified":
            ignored.append(identifier)
            continue
        if origin in used:
            if weakens != used[origin]:
                raise ValueError("contradictory scoring for one origin")
            ignored.append(identifier)
            continue
        used[origin] = weakens
        for hypothesis in weakens:
            counts[hypothesis] += 1
    if excluded - seen:
        raise ValueError("unknown evidence ID")
    return {"conflicts": counts, "ignored": ignored}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--exclude", action="append", default=[])
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(compare(data, set(args.exclude)), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
