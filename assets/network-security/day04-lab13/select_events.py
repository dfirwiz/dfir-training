"""Select and count offline, synthetic mail investigation records."""
import argparse
import json
from pathlib import Path

KINDS = ("delivery", "scanner", "user_allowed", "user_blocked", "browser")


def select(data, message, account, start, end):
    if not 0 <= start < end:
        raise ValueError("expected a nonempty range in seconds")
    seen = {}
    totals = dict.fromkeys(KINDS, 0)
    for row in data["events"]:
        key, second, kind = row["id"], row["second"], row["kind"]
        if type(second) is not int or second < 0 or kind not in totals:
            raise ValueError("unexpected time or event kind")
        if key in seen:
            if seen[key] != row:
                raise ValueError("conflicting records use the same event ID")
            continue
        seen[key] = row
        if row["message_id"] == message and row["account"] == account and start <= second < end:
            totals[kind] += 1
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("message")
    parser.add_argument("account")
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(select(data, args.message, args.account, args.start, args.end), indent=2))
    except (OSError, KeyError, ValueError, TypeError) as error:
        parser.error(str(error))
