"""Select fictional Windows-style XML events by exact provider and type."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

NS = {"e": "http://schemas.microsoft.com/win/2004/08/events/event"}


def select(path, provider, event_id):
    root = ET.parse(path).getroot()
    results = []
    for system in root.findall("e:Event/e:System", NS):
        name = system.find("e:Provider", NS).get("Name")
        number = int(system.findtext("e:EventID", namespaces=NS))
        if (name, number) != (provider, event_id):
            continue
        results.append({
            "provider": name,
            "id": number,
            "version": int(system.findtext("e:Version", namespaces=NS)),
            "channel": system.findtext("e:Channel", namespaces=NS),
            "record": int(system.findtext("e:EventRecordID", namespaces=NS)),
        })
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("provider")
    parser.add_argument("event_id", type=int)
    args = parser.parse_args()
    print(json.dumps(select(args.path, args.provider, args.event_id), indent=2))
