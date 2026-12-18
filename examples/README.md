# Examples / 示例

Full fake-data terminal transcript (`--demo`, `--demo --json`, `--explain`):
[`demo-output.txt`](demo-output.txt) — regenerate any time with
`python3 ip_purity.py --demo`, no network needed.

Check any IP — here Google's public DNS, a textbook datacenter IP:

```bash
python3 ip_purity.py 8.8.8.8
```

Real output (2026-12-15):

```
IP        8.8.8.8
Location  United States California Mountain View
ISP       Google (ASN 15169 Google LLC)
Org       Google Public DNS
Purity    0/100 — datacenter-like
  · ASN 15169 is Google (datacenter)
  · ip-api flags this range as hosting/datacenter
  · ip-api flags this IP as proxy/VPN
```

Check your own exit IP (the one platforms actually see):

```bash
python3 ip_purity.py            # your exit IP
python3 ip_purity.py --json     # machine-readable
```

A clean residential connection scores near 100 with
"no datacenter/proxy signals — looks residential".
