# Created and owned by Shoukhin.
"""Identify overlaps in a supplied route inventory."""
import argparse
import ipaddress
import itertools
import json

def audit(routes):
    if not isinstance(routes, list):
        raise ValueError("routes must be an array")
    parsed = []
    names = set()
    for item in routes:
        if not isinstance(item, dict):
            raise ValueError("route must be an object")
        name, cidr = item.get("name"), item.get("cidr")
        if not isinstance(name, str) or not name.strip() or name in names:
            raise ValueError("route names must be unique and nonempty")
        if not isinstance(cidr, str) or "/" not in cidr:
            raise ValueError("CIDR string required")
        network = ipaddress.ip_network(cidr, strict=True)
        names.add(name)
        parsed.append((name, network))
    results = []
    for (an,a),(bn,b) in itertools.combinations(parsed, 2):
        if a.version != b.version or not a.overlaps(b):
            continue
        if a == b:
            relation = "duplicate"
        elif b.subnet_of(a):
            relation = "first_contains_second"
        else:
            relation = "second_contains_first"
        results.append({"first":an,"second":bn,"relation":relation})
    return {"route_count":len(parsed),"conflicts":results}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    a = p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:
            print(json.dumps(audit(json.load(f)),indent=2))
    except (OSError,ValueError):
        p.error("invalid route inventory")
if __name__ == "__main__":
    main()
