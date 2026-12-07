"""Compare synthetic DNS host fields with a domain boundary, entirely offline."""
import argparse
import json
from pathlib import Path
import re

LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")


def hostname(text):
    if not isinstance(text, str) or not text.isascii():
        raise ValueError("expected an already parsed ASCII DNS name")
    name = text.lower().removesuffix(".")
    labels = name.split(".")
    if len(name) > 253 or len(labels) < 2 or not all(LABEL.fullmatch(label) for label in labels):
        raise ValueError("invalid DNS host field")
    if labels[-1].isdigit():
        raise ValueError("IP literals are outside the exercise scope")
    return name


def compare(data, domain):
    domain = hostname(domain)
    suffix = "." + domain
    results = []
    seen = set()
    for row in data["records"]:
        identifier = row["id"]
        if identifier in seen:
            raise ValueError("duplicate record ID")
        seen.add(identifier)
        scopes = {}
        for key in ("original", "final"):
            value = row[key + "_host"]
            if value is None:
                scopes[key + "_scope"] = "unknown"
                continue
            name = hostname(value)
            scopes[key + "_scope"] = "in_scope" if name == domain or name.endswith(suffix) else "out_of_scope"
        results.append(dict(id=identifier, **scopes))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("domain")
    args = parser.parse_args()
    try:
        source = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(compare(source, args.domain), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
