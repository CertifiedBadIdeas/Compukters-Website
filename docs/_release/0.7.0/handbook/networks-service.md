---
layout: default
title: "Share a network interface"
permalink: /NETWORKS/service/
commands:
  - command: netd static eth0 10.0.0.1/24
  - command: service restart netd0
  - command: netd status eth0
---

# Share a network interface

Each port has its own service. Use `service enable --now netd0` for `eth0` and `netd1` for `eth1`. Run `service disable --now netd0` to give a standalone stack exclusive access to the first port.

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
