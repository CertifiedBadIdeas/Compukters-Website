---
layout: default
title: "Diagnose a connection"
permalink: /NETWORKS/diagnostics/
---

# Diagnose a connection

Start at the computer sending the message. Run the checks in order and stop at the first missing result.

## Check the link

| Command | Expected result |
| --- | --- |
| `ifconfig eth0` | Active port and an IP address |
| `route eth0` | A route for the connected subnet |
| `net discover` | The destination on the same link |
| `ping station` | A round trip in ticks |
| `net probe station` | A reply from the directory service |

## Isolate a missing name

Read the destination address with `net info` on the other computer. Try a numeric ping such as `ping eth0 10.0.0.2`. If that works, check the hostname and discovery service. A router can forward an IP packet beyond the cable, while local name discovery stays on the link.

Use `ping --watch station` while moving a cable. Press {% include guide/keys.html chord="Ctrl+C" %} to finish.
