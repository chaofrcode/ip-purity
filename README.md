# ip-purity 🔍

![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![License: MIT](https://img.shields.io/badge/license-MIT-green) [![CI](https://github.com/chaofrcode/ip-purity/actions/workflows/ci.yml/badge.svg)](https://github.com/chaofrcode/ip-purity/actions/workflows/ci.yml)

> 查你的出口 IP 是住宅宽带还是机房 IP，会不会被平台当成代理标记，一条命令出纯净度分数。
>
> Check whether your exit IP looks residential or datacenter, and whether platforms may flag it as a proxy.

**三步上手 / Quick start in 3 steps**（Python 3.9+，零依赖、无需 API key / zero dependencies, no API key）：

```bash
# 1. 下载单文件 / download the single file
curl -O https://raw.githubusercontent.com/chaofrcode/ip-purity/main/ip_purity.py
# 2. 先看假数据演示，不联网 / try the fake-data demo first (no network)
python3 ip_purity.py --demo
# 3. 查你自己的出口 IP / check your own exit IP
python3 ip_purity.py
```

**终端演示 / Terminal demo**（`--demo` 真实输出，假数据 / real `--demo` output, fake data；完整记录见 [`examples/demo-output.txt`](examples/demo-output.txt)）：

```console
$ python3 ip_purity.py --demo
DEMO MODE - fake data, no network
IP        203.0.113.7
Location  United States California Los Angeles
ISP       Example Broadband (ASN 64500 Example Broadband)
Purity    100/100 — clean
  · no datacenter/proxy signals — looks residential
```

**示例输入/输出 / Sample input & output**：

```bash
python3 ip_purity.py 8.8.8.8    # any IP / 查任意 IP
python3 ip_purity.py --json     # machine-readable / JSON 输出
python3 ip_purity.py --explain  # full scoring table / 完整扣分表
```

机房 IP 的输出长这样（`8.8.8.8` 实测，见 [`examples/`](examples/)）/ A datacenter IP looks like this:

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
