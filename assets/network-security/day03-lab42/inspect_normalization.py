"""Normalize and enrich fictional events without contacting external services."""
import argparse
from datetime import datetime
import ipaddress
import json
from pathlib import Path


def instant(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError("timestamps require a UTC offset")
    return value


def address(text):
    if not text:
        return None
    try:
        value = ipaddress.ip_address(text)
    except ValueError:
        return None
    if isinstance(value, ipaddress.IPv6Address) and value.ipv4_mapped:
        return str(value.ipv4_mapped)
    return str(value)


def asset_context(events_assets, source, when):
    if source is None:
        return dict(state="missing", asset_ids=[], reference_ids=[])
    applicable = [
        item for item in events_assets if address(item["ip"]) == source
        and instant(item["start"]) <= when < instant(item["end"])
    ]
    state = {0: "missing", 1: "matched"}.get(len(applicable), "ambiguous")
    return dict(
        state=state,
        asset_ids=sorted({item["asset"] for item in applicable}),
        reference_ids=sorted(item["entry"] for item in applicable),
    )


def normalize(row, assets):
    event = row["record"]
    kind = row["source"]
    if kind == "windows":
        user, raw_ip = event.get("TargetUserName"), event.get("IpAddress")
        outcome = {4624: "success", 4625: "failure"}.get(event.get("EventID"))
        category = "authentication" if outcome else "unknown"
    elif kind == "linux":
        user, raw_ip = event.get("user"), event.get("src_ip")
        outcome = {"auth_accept": "success", "auth_reject": "failure"}.get(event.get("action"))
        category = "authentication" if outcome else "session" if event.get("action") == "session_open" else "unknown"
    elif kind == "vpn":
        user, raw_ip = event.get("account"), event.get("sourceIP")
        outcome = {"accepted": "success", "denied": "failure"}.get(event.get("result"))
        category = "authentication" if event.get("action") == "sign_in" else "unknown"
        if category == "unknown":
            outcome = None
    else:
        user, raw_ip = event.get("actor"), event.get("sourceIP")
        category = "web" if kind == "proxy" else "unknown"
        outcome = None

    source = address(raw_ip)
    when = instant(row["time"])
    return dict(
        id=row["id"], time=row["time"], source_kind=kind, raw_source=raw_ip,
        source_ip=source, category=category, outcome=outcome or "unknown", user=user,
        asset_context=asset_context(assets, source, when),
    )


def inspect(data, user):
    events = [normalize(row, data["assets"]) for row in data["events"]]
    failed = [
        row["id"] for row in events
        if row["category"] == "authentication" and row["outcome"] == "failure" and row["user"] == user
    ]
    return dict(failed=failed, events=events)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("actor")
    args = parser.parse_args()
    try:
        data = json.loads(args.file.read_text(encoding="utf-8"))
        result = inspect(data, args.actor)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
