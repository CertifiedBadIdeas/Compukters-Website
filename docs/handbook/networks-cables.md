---
layout: default
title: "Connect Ethernet ports"
permalink: /NETWORKS/cables/
---

# Connect Ethernet ports

Place two computers a block apart with both rear panels facing you. Take a prepared 2 m patch cable from Creative.

{% include guide/link.html mode="cable" caption="Facing the rear panels, connect the two `eth0` jacks. Leave `eth1` free for a second link." %}

## Plug in both ends

1. Right-click the right-hand jack on the first computer with the cable.
2. With your main hand empty, right-click the right-hand jack on the second computer.
3. Check both ends for green lights. Amber flashes mean traffic is passing.

## Identify the ports

The right jack is `eth0` and the left is `eth1` when viewed from behind. Run `ifconfig eth0` on each computer to inspect the link.

To add a third computer, plug each computer into a separate socket on a Network Switch. All four sockets work alike. You can now [send a message]({{ '/NETWORKS/messages/' | relative_url }}).
