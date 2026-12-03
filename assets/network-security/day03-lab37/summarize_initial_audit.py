"""Summarize fictional initial Kerberos audit records without network access."""
import argparse
import ipaddress
import json
from pathlib import Path
import re


def address(value):
    try:
        parsed = ipaddress.ip_address(value)
    except ValueError:
        return value
    if isinstance(parsed, ipaddress.IPv6Address) and parsed.ipv4_mapped:
        return str(parsed.ipv4_mapped)
    return str(parsed)


def result_code(value):
    if isinstance(value, str) and re.fullmatch(r"0x[0-9a-f]+", value, flags=re.I):
        return int(value, 16)
    return None


def summarize(rows):
    groups = {}
    for row in rows:
        event = row["event"]
        if event not in (4768, 4771):
            continue
        key = row["realm"], row["account"], address(row["source"])
        group = groups.setdefault(key, dict(
            realm=key[0], account=key[1], source=key[2], success=0, failures={}, unknown=0
        ))
        code = result_code(row.get("status"))
        if code is None or (event == 4771 and code == 0):
            group["unknown"] += 1
        elif code == 0:
            group["success"] += 1
        else:
            label = hex(code)
            group["failures"][label] = group["failures"].get(label, 0) + 1
    return list(groups.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    data = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(summarize(data), indent=2))
