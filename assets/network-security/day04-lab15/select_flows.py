"""Select records from a synthetic file without reading or sending network traffic."""
import argparse
import json
from ipaddress import ip_address
from pathlib import Path

TRANSPORTS = ("tcp", "udp")
OBSERVATIONS = ("tls", "http", "unclassified")


def select(data, sensor, destination, transport, destination_port):
    if transport not in TRANSPORTS or not 1 <= destination_port <= 65535:
        raise ValueError("expected tcp or udp and a destination port between 1 and 65535")
    query_ip = ip_address(destination)
    observed_ids = set()
    selected_ids = []
    counts = dict.fromkeys(OBSERVATIONS, 0)
    sensors = set()
    for row in data["records"]:
        identifier = row["id"]
        observation = row["observed"]
        sensors.add(row["sensor"])
        endpoint = ip_address(row["destination"])
        port = row["destination_port"]
        if identifier in observed_ids:
            raise ValueError("duplicate record ID")
        observed_ids.add(identifier)
        if row["transport"] not in TRANSPORTS or observation not in OBSERVATIONS:
            raise ValueError("unknown transport or observation label")
        if type(port) is not int or not 1 <= port <= 65535:
            raise ValueError("invalid port in source records")
        if (row["sensor"], endpoint, row["transport"], port) == (sensor, query_ip, transport, destination_port):
            selected_ids.append(identifier)
            counts[observation] += 1
    if sensor not in sensors:
        raise ValueError("sensor not present in the synthetic file")
    return dict(records=selected_ids, counts=counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("sensor")
    parser.add_argument("destination")
    parser.add_argument("transport")
    parser.add_argument("destination_port", type=int)
    args = parser.parse_args()
    try:
        source = json.loads(args.file.read_text(encoding="utf-8"))
        print(json.dumps(select(source, args.sensor, args.destination, args.transport, args.destination_port), indent=2))
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
