# ip-purity 🔍

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![License: MIT](https://img.shields.io/badge/license-MIT-green) [![CI](https://github.com/chaofrcode/ip-purity/actions/workflows/ci.yml/badge.svg)](https://github.com/chaofrcode/ip-purity/actions/workflows/ci.yml)

> 查你的出口 IP 是住宅宽带还是机房 IP，会不会被平台当成代理标记，一条命令出纯净度分数。
>
> Check whether your exit IP looks residential or datacenter, and whether platforms may flag it as a proxy.

**快速开始 / Quick start**（Python 3.9+，零依赖 / zero dependencies）：

```bash
curl -O https://raw.githubusercontent.com/chaofrcode/ip-purity/main/ip_purity.py && python3 ip_purity.py
# or: git clone https://github.com/chaofrcode/ip-purity.git && cd ip-purity && python3 ip_purity.py --demo
```

---

Is your exit IP residential, datacenter, or flagged as a proxy?
One command, zero dependencies, no API key.

```bash
python3 ip_purity.py            # your own exit IP
python3 ip_purity.py 8.8.8.8    # any IP
python3 ip_purity.py --json     # machine-readable
python3 ip_purity.py --explain  # full scoring table
python3 ip_purity.py --demo     # fake data, no network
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

## Examples

Runnable examples with real output live in [`examples/`](examples/).

## 与替代方案对比 / How it compares

| | ip-purity | ip.sb / ip-api 网页 | 付费风控数据库 |
|---|---|---|---|
| 形式 | 一条命令+分数+原因 | 网页查字段，自己判断 | API/订阅 |
| 透明度 | 扣分规则全公开 | 原始字段 | 黑盒 |
| 成本 | 免费，无 key | 免费 | 付费 |
| 适合 | 自建节点自查 | 偶尔查一次 | 企业风控 |

分数是启发式自查，不是平台风控结论；要权威判定请用付费库。

## 相关工具 / Related
[estate-doctor](https://github.com/chaofrcode/estate-doctor) · [vless-link](https://github.com/chaofrcode/vless-link) · [clash-node-check](https://github.com/chaofrcode/clash-node-check) · YouTube [Pipa工具实测](https://www.youtube.com/@PipaTools)

## License

MIT
