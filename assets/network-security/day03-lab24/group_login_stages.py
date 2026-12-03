"""Group the lesson's fictional login stages within one host and boot."""
import argparse
import json
from pathlib import Path


def group(records, host, boot):
    linked = {}
    unlinked = []
    for record in records:
        if (record["host"], record["boot"]) != (host, boot):
            continue
        connection = record.get("connection")
        if connection:
            linked.setdefault(connection, []).append(record["stage"])
        else:
            unlinked.append(record["record"])
    return {"connections": linked, "unlinked": unlinked}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("host")
    parser.add_argument("boot")
    args = parser.parse_args()
    records = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(group(records, args.host, args.boot), indent=2))
