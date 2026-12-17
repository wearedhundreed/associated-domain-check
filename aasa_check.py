"""Offline check for common misconfigurations in an Apple AASA file."""
import argparse
import json
import plistlib
from pathlib import Path

ENTITLEMENT = "com.apple.developer.associated-domains"
SERVICES = ("applinks", "webcredentials", "appclips")


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("JSON contains a duplicate key")
        result[key] = value
    return result


def check(aasa, entitlements, host, app_id):
    if not isinstance(aasa, dict) or not isinstance(entitlements, dict):
        return ["The JSON and entitlements must each contain a dictionary."]
    domains = entitlements.get(ENTITLEMENT)
    if not isinstance(domains, list) or any(not isinstance(x, str) for x in domains):
        return ["The associated-domains entitlement is missing or is not a string array."]
    problems = []
    exact_services = {s for s in SERVICES if f"{s}:{host}" in domains}
    if not exact_services:
        return ["No supported entitlement matches this exact host."]
    for service in sorted(exact_services):
        block = aasa.get(service)
        if not isinstance(block, dict):
            problems.append(f"{service}: missing or invalid service dictionary.")
            continue
        if service == "applinks":
            details = block.get("details")
            if not isinstance(details, list) or not all(isinstance(rule, dict) for rule in details):
                problems.append("applinks: details must be an array of dictionaries.")
                continue
            found = any(
                rule.get("appID") == app_id
                or (isinstance(rule.get("appIDs"), list) and app_id in rule["appIDs"])
                for rule in details
            )
        else:
            apps = block.get("apps")
            found = isinstance(apps, list) and app_id in apps
        if not found:
            problems.append(f"{service}: expected app identifier not listed.")
    return problems


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("association", type=Path)
    parser.add_argument("entitlements", type=Path)
    parser.add_argument("--host", required=True, help="Exact hostname, without a URL scheme")
    parser.add_argument("--app-id", required=True, help="Full application identifier")
    args = parser.parse_args()
    try:
        aasa = json.loads(args.association.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)
        with args.entitlements.open("rb") as stream:
            entitlements = plistlib.load(stream)
        problems = check(aasa, entitlements, args.host, args.app_id)
    except (OSError, ValueError, plistlib.InvalidFileException):
        print("Could not read valid, unambiguous JSON and plist input.")
        return 2
    for problem in problems:
        print(problem)
    if not problems:
        print("Offline association checks passed.")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
