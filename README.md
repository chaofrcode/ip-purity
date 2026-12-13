# ip-purity 🔍

Is your exit IP residential, datacenter, or flagged as a proxy?
One command, zero dependencies, no API key.

```bash
python3 ip_purity.py            # your own exit IP
python3 ip_purity.py 8.8.8.8    # any IP
python3 ip_purity.py --json     # machine-readable
```

```
IP        203.0.113.7
Location  United States California Los Angeles
ISP       Example Broadband (ASN 64500)
Purity    100/100 — clean
  · no datacenter/proxy signals — looks residential
```

## How the score works

A transparent heuristic, not a black-box fraud database:

- ASN belongs to a known cloud/datacenter (AWS, GCP, Azure, Hetzner, …) → −45
- ip-api flags the range as hosting → −30
- ip-api flags the IP as proxy/VPN → −25
- Mobile carrier ranges are noted (usually treated as clean)

Data comes from the free [ip.sb](https://ip.sb) and
[ip-api](https://ip-api.com) endpoints. Python 3.9+ standard library only.

Useful when you self-host a proxy/VPN node and want to know whether
platforms will treat your traffic as a normal home connection.

## License

MIT
