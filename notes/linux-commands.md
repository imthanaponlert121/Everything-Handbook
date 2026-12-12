---
title: Linux server checks
description: Quick commands for disk, memory, services, logs and ports
updated: 2026-12-12
---

# Linux server checks

| Question | Command |
|----------|---------|
| Is the disk full? | `df -h` |
| What is using the space? | `sudo du -xh /var \| sort -h \| tail` |
| How much memory is free? | `free -h` |
| Is a service running? | `systemctl status name` |
| What went wrong in it? | `journalctl -u name -n 100 --no-pager` |
| What is listening on a port? | `sudo ss -tulpn` |
| What is my address? | `ip -br addr` |

These are for distributions that use systemd, such as Debian and Ubuntu.
