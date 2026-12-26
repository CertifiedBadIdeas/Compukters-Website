---
layout: default
title: "Share a network interface"
permalink: /NETWORKS/service/
commands:
  - command: netd static eth0 10.0.0.1/24
  - command: service restart netd
  - command: netd status eth0
---

# Share a network interface

One `netd` process manages both rear ports and radio. Start it with `service enable --now netd`. For a standalone stack on `eth0`, run `netd off eth0` and `service restart netd`. Restore it with `netd auto eth0` and restart the service again.

## Send from a managed port

Use a private link to the [echo receiver]({{ '/NETWORKS/udp/' | relative_url }}) at 10.0.0.2. Configure the sender first.

{% include guide/terminal.html lines=page.commands title="B · Sender" %}

Run this program on the sender while the receiver waits.

{% capture program %}
```kotlin
import compukter.network.Sockets

fun main() {
    val net = Sockets()
    val socket = net.bind(0, 0)
    try {
        socket.send(0x0a000002, 3000, byteArrayOf(42))
        val reply = socket.receive(100)
        if (reply != null) println(reply.payload.size)
    } finally {
        socket.close()
    }
}
```
{% endcapture %}
{% include guide/example.html source=program output="1" %}

The response contains one byte. The service owns the port and handles incoming packets for the program.
