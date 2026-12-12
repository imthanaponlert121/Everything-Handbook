---
title: IPv4 subnetting
description: Prefix lengths, masks and host counts in one table
updated: 2026-12-12
---

# IPv4 subnetting

A `/n` prefix means the first `n` bits name the network. The other `32 - n` bits name hosts.

Usable hosts in a normal subnet are `2^(32 - n) - 2`. The first address is the network and the last is the broadcast.

| Prefix | Mask | Addresses | Usable hosts |
|--------|------|-----------|--------------|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

`/31` is used for links between two devices and has 2 usable addresses. `/32` is a single host.

## Private ranges

- `10.0.0.0/8`
- `172.16.0.0/12`
- `192.168.0.0/16`

To work out any subnet, run the [subnet calculator](../code/subnet.py).
