"""Compare raw-text and parsed-field filters on fictional log data."""
import argparse
import csv
import ipaddress
import json
from pathlib import Path


def parse_proxy(row):
    raw = row["raw"]
    if row["format"] == "csv":
        fields = next(csv.reader([raw], strict=True), [])
        if len(fields) != 4:
            raise ValueError("expected four columns")
        actor, source, path, status_text = fields
        if not status_text.isascii() or not status_text.isdecimal():
            raise ValueError("invalid CSV status")
        status = int(status_text)
    elif row["format"] == "json":
        record = json.loads(raw)
        actor = record["actor"]
        source = record["client"]["ip"]
        path = record["path"]
        status = record["http_status"]
    else:
        raise ValueError("unsupported proxy format")

    if not isinstance(actor, str) or not actor or not isinstance(path, str):
        raise ValueError("invalid actor or path")
    if type(status) is not int or not 100 <= status <= 599:
        raise ValueError("invalid HTTP status")
    return dict(actor=actor, source=str(ipaddress.ip_address(source)), path=path, status=status)


def inspect(rows, text):
    result = dict(global_text=[], proxy_text=[], proxy_actor=[], parse_errors=[])
    for row in rows:
        if text in row["raw"]:
            result["global_text"].append(row["id"])
            if row["dataset"] == "proxy":
                result["proxy_text"].append(row["id"])
        if row["dataset"] != "proxy":
            continue
        try:
            fields = parse_proxy(row)
        except (ValueError, TypeError, KeyError, csv.Error):
            result["parse_errors"].append(row["id"])
            continue
        if fields["actor"] == text:
            result["proxy_actor"].append(row["id"])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("actor")
    args = parser.parse_args()
    if not args.actor:
        parser.error("actor must not be empty")
    rows = json.loads(args.file.read_text(encoding="utf-8"))
    print(json.dumps(inspect(rows, args.actor), indent=2))
