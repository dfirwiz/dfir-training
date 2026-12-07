"""Compare field names in a synthetic release record without opening a document."""
import argparse
import json
from pathlib import Path


def review(data, identifier):
    selected = [row for row in data["exports"] if row["id"] == identifier]
    if len(selected) != 1:
        raise ValueError("one matching export ID is required")
    row = selected[0]
    if row["stage"] not in ("draft", "sent", "published", "viewed"):
        raise ValueError("unexpected recorded stage")
    if type(row["recipient_verified"]) is not bool or type(row["channel_approved"]) is not bool:
        raise ValueError("expected booleans for recipient and channel")
    needed = set(data["required"])
    available = set(row["fields"])
    extra = sorted(available - needed)
    missing = sorted(needed - available)
    issues = []
    if extra:
        issues.append("extra_fields")
    if missing:
        issues.append("missing_fields")
    if not row["recipient_verified"]:
        issues.append("recipient_unverified")
    if not row["channel_approved"]:
        issues.append("channel_unapproved")
    return {
        "observed_stage": row["stage"],
        "extra_fields": extra,
        "missing_fields": missing,
        "issues": issues,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("id")
    args = parser.parse_args()
    try:
        source = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(review(source, args.id), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
