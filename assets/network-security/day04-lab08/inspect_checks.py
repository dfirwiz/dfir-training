"""Evaluate fictional defensive evidence checks in a three-state exercise."""
import argparse
import json
from pathlib import Path


STATES = {"confirmed", "gap", "unknown"}


def inspect(data):
    evidence = data["evidence"]
    if set(evidence.values()) - STATES:
        raise ValueError("invalid evidence state")
    result = []
    for check in data["checks"]:
        op = check["op"]
        refs = check["evidence"]
        if not refs or len(set(refs)) != len(refs) or any(key not in evidence for key in refs):
            raise ValueError("evidence references must be present and unique")
        values = {evidence[key] for key in refs}
        if op == "all":
            state = "gap" if "gap" in values else "unknown" if "unknown" in values else "confirmed"
        elif op == "any":
            state = "confirmed" if "confirmed" in values else "unknown" if "unknown" in values else "gap"
        else:
            raise ValueError("operator must be all or any")
        result.append(dict(id=check["id"], op=op, evidence=refs, status=state))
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
