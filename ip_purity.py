#!/usr/bin/env python3
"""ip-purity — is your exit IP residential, datacenter, or flagged?

Zero-dependency check of your public exit IP (or any IP you pass):
geo, ISP, ASN, and a heuristic purity score based on ASN type signals
from free public APIs (ip.sb + ip-api). No API key needed.

    python3 ip_purity.py            # check your own exit IP
    python3 ip_purity.py 8.8.8.8    # check a specific IP
    python3 ip_purity.py --json
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.request

# ASNs widely known as datacenter/cloud — traffic from these is rarely
# treated as "residential" by streaming/social platforms.
DATACENTER_ASNS = {
    13335: "Cloudflare", 15169: "Google", 16509: "Amazon AWS",
    14618: "Amazon AWS", 8075: "Microsoft Azure", 14061: "DigitalOcean",
    16276: "OVH", 24940: "Hetzner", 20473: "Vultr", 63949: "Linode/Akamai",
    9009: "M247", 132203: "Tencent Cloud", 45102: "Alibaba Cloud",
    31898: "Oracle Cloud", 136907: "Huawei Cloud",
}


def fetch(url: str, timeout: float = 8) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "ip-purity/0.1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def lookup(ip: str | None) -> dict:
    sb = fetch("https://api.ip.sb/geoip" + (f"/{ip}" if ip else ""))
    target = sb.get("ip", ip)
    api = {}
    try:
        api = fetch(f"http://ip-api.com/json/{target}"
                    "?fields=status,country,city,isp,org,as,proxy,hosting,mobile")
    except Exception:
        pass
    return {"ip": target, "sb": sb, "api": api}


def score(info: dict) -> tuple[int, list[str]]:
    """Heuristic 0-100. Honest signals only — not a fraud database."""
    points, notes = 100, []
    asn = info["sb"].get("asn")
    if asn in DATACENTER_ASNS:
        points -= 45
        notes.append(f"ASN {asn} is {DATACENTER_ASNS[asn]} (datacenter)")
    if info["api"].get("hosting"):
        points -= 30
        notes.append("ip-api flags this range as hosting/datacenter")
    if info["api"].get("proxy"):
        points -= 25
        notes.append("ip-api flags this IP as proxy/VPN")
    if info["api"].get("mobile"):
        notes.append("mobile carrier range (usually treated as clean)")
    if not notes:
        notes.append("no datacenter/proxy signals — looks residential")
    return max(points, 0), notes


VERSION = "0.2.0"

# (signal, points) — the whole scoring table, shown by --explain.
# Transparent heuristic, not a fraud database.
SCORING = [
    ("ASN belongs to a known cloud/datacenter (AWS, GCP, Azure, Hetzner, ...)", -45),
    ("ip-api flags the range as hosting/datacenter", -30),
    ("ip-api flags the IP as proxy/VPN", -25),
    ("mobile carrier range (noted, no deduction)", 0),
    ("no signals at all (looks residential)", 0),
]

DEMO_INFO = {
    "ip": "203.0.113.7",
    "sb": {"country": "United States", "region": "California",
           "city": "Los Angeles", "isp": "Example Broadband",
           "asn": 64500, "asn_organization": "Example Broadband"},
    "api": {"org": "Example Broadband", "hosting": False,
            "proxy": False, "mobile": False},
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        epilog="Examples: python3 ip_purity.py   |   python3 ip_purity.py 8.8.8.8 --json"
               "   |   python3 ip_purity.py --demo   |   python3 ip_purity.py --explain")
    parser.add_argument("ip", nargs="?", help="IP to check (default: your exit IP)")
    parser.add_argument("--json", action="store_true", help="output JSON")
    parser.add_argument("--demo", action="store_true",
                        help="fake data, no network (safe to screenshot)")
    parser.add_argument("--explain", action="store_true",
                        help="print the full scoring table and exit")
    parser.add_argument("--version", action="version", version=f"ip-purity {VERSION}")
    args = parser.parse_args()

    if args.explain:
        print("Purity score starts at 100. Deductions:")
        for signal, points in SCORING:
            print(f"  {points:+4d}  {signal}")
        print("Verdict: >=80 clean, 50-79 mixed, <50 datacenter-like.")
        print("Transparent heuristic, not a fraud database.")
        return 0

    info = DEMO_INFO if args.demo else lookup(args.ip)
    if args.demo and not args.json:
        print("DEMO MODE - fake data, no network")
    points, notes = score(info)
    sb, api = info["sb"], info["api"]
    verdict = ("clean" if points >= 80 else
               "mixed" if points >= 50 else "datacenter-like")

    if args.json:
        print(json.dumps({"ip": info["ip"], "score": points, "verdict": verdict,
                          "notes": notes, "geoip": sb, "ip_api": api},
                         ensure_ascii=False, indent=2))
        return 0

    print(f"IP        {info['ip']}")
    print(f"Location  {sb.get('country')} {sb.get('region')} {sb.get('city')}")
    print(f"ISP       {sb.get('isp')} (ASN {sb.get('asn')} {sb.get('asn_organization','')})")
    if api.get("org") and api["org"] != sb.get("isp"):
        print(f"Org       {api['org']}")
    print(f"Purity    {points}/100 — {verdict}")
    for note in notes:
        print(f"  · {note}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
