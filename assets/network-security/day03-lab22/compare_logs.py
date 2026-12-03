"""Compare fictional journal and audit data within explicit source scopes."""
import argparse
import json
from pathlib import Path


def compare(data, host, boot, unit):
    journal = [
        record for record in data["journal"]
        if (record["_HOSTNAME"], record["_BOOT_ID"], record["_SYSTEMD_UNIT"]) == (host, boot, unit)
    ]
    audit_groups = {}
    for record in data["audit"]:
        if record["host"] != host:
            continue
        key = (record["host"], record["stamp"], record["serial"])
        audit_groups.setdefault(key, []).append(record)
    return {"journal": journal, "audit_groups": list(audit_groups.values())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("host")
    parser.add_argument("boot")
    parser.add_argument("unit")
    args = parser.parse_args()
    data = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(compare(data, args.host, args.boot, args.unit), indent=2))
