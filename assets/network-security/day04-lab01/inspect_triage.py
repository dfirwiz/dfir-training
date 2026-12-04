"""Apply classroom triage labels to synthetic, already interpreted observations."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path


def instant(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError("timestamp needs a UTC offset")
    return value.astimezone(timezone.utc)


def inspect(data):
    inventory = []
    for row in data["inventory"]:
        start, end = instant(row["start"]), instant(row["end"])
        if start >= end or row["tier"] not in ("critical", "ordinary"):
            raise ValueError("invalid inventory interval or tier")
        inventory.append((row["asset"], row["tier"], start, end))

    results = []
    for alert in data["queue"]:
        when = instant(alert["time"])
        stage, confirmed, approval = (alert[k] for k in ("stage", "corroborated", "approval"))
        if stage not in ("attempt", "session", "result") or type(confirmed) is not bool:
            raise ValueError("invalid observation stage or corroboration")
        if approval not in ("matched", "unmatched", "unknown"):
            raise ValueError("invalid approval state")
        candidates = [tier for key, tier, first, last in inventory if key == alert["asset"] and first <= when < last]
        state = {0: "missing", 1: "matched"}.get(len(candidates), "ambiguous")
        tier = candidates[0] if len(candidates) == 1 else "unknown"
        if tier == "critical" and stage == "result" and confirmed:
            label = "escalate"
        elif tier in ("critical", "unknown") or stage in ("session", "result"):
            label = "fast_verify"
        else:
            label = "routine_review" if approval == "matched" else "verify"
        results.append(dict(
            id=alert["id"], observed_stage=stage, asset_state=state, tier=tier,
            corroborated=confirmed, approval=approval, label=label,
        ))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    opts = parser.parse_args()
    try:
        data = json.loads(opts.file.read_text(encoding="utf-8"))
        result = inspect(data)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))
