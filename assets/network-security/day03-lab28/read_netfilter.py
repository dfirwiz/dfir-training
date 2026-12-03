"""Preserve repeated keys and flags in this lesson's simplified sample bodies."""
import argparse
import json
from pathlib import Path
import re


def parse(row):
    match = re.fullmatch(r"(\[[^\]]+\])\s+(.+)", row["message"])
    if not match:
        raise ValueError("Expected a prefix and a sample message body")
    fields = {}
    flags = []
    for token in match[2].split():
        key, separator, value = token.partition("=")
        if not separator:
            flags.append(token)
            continue
        if not key:
            raise ValueError("Field name is missing")
        fields.setdefault(key, []).append(value)
    return {"id": row["id"], "prefix": match[1], "fields": fields, "flags": flags}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    rows = json.loads(parser.parse_args().file.read_text(encoding="utf-8"))
    print(json.dumps([parse(row) for row in rows], indent=2))
