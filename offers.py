#!/usr/bin/env python3
"""List and search AI developer offers from offers.json."""

import json
import sys
from pathlib import Path

DATA_FILE = Path(__file__).with_name("offers.json")


def load_offers():
    with DATA_FILE.open(encoding="utf-8") as file:
        return json.load(file)


def show(offer):
    print(f"{offer['name']} ({offer['provider']})")
    print(f"  For: {offer['audience']}")
    print(f"  Benefit: {offer['benefit']}")
    print(f"  Official page: {offer['url']}")
    if offer.get("notes"):
        print(f"  Notes: {offer['notes']}")
    print()


def main(argv):
    offers = load_offers()
    if len(argv) >= 3 and argv[1] == "search":
        keyword = " ".join(argv[2:]).lower()
        offers = [
            offer
            for offer in offers
            if keyword in json.dumps(offer).lower()
        ]
    if not offers:
        print("No matching offers found.")
        return 1
    for offer in offers:
        show(offer)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
