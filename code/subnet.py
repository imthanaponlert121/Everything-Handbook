#!/usr/bin/env python3
"""Show the details of an IPv4 subnet.  Usage: subnet.py 192.168.1.10/26"""
import ipaddress
import sys


def describe(cidr):
    net = ipaddress.IPv4Network(cidr, strict=False)
    # /31 and /32 have no separate network and broadcast addresses.
    edge = 1 if net.prefixlen < 31 else 0
    return {
        "network": str(net.network_address),
        "mask": str(net.netmask),
        "broadcast": str(net.broadcast_address),
        "first_host": str(net.network_address + edge),
        "last_host": str(net.broadcast_address - edge),
        "usable_hosts": net.num_addresses - 2 * edge,
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        details = describe(sys.argv[1])
    except ValueError as error:
        sys.exit(f"not an IPv4 subnet: {error}")
    for key, value in details.items():
        print(f"{key:13} {value}")
