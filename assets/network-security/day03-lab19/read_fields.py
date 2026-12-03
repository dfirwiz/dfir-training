"""Read named values from the course's own synthetic XML events."""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET

NS = {"e": "http://schemas.microsoft.com/win/2004/08/events/event", "d": "urn:example:ledger"}


def fields(event, name):
    nodes = event.findall("e:EventData/e:Data", NS)
    return [(node.text or "") for node in nodes if node.get("Name") == name]


def read_examples(path):
    root = ET.parse(path).getroot()
    return [
        {
            "record": int(event.findtext("e:System/e:EventRecordID", namespaces=NS)),
            "version": int(event.findtext("e:System/e:Version", namespaces=NS)),
            "actor": fields(event, "Actor"),
            "target": fields(event, "Target"),
            "source_ip": fields(event, "SourceIP"),
            "job_owner": event.findtext("e:UserData/d:Job/d:Owner", namespaces=NS),
        }
        for event in root.findall("e:Event", NS)
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    print(json.dumps(read_examples(parser.parse_args().file), indent=2))
