---
layout: default
title: "Send a UDP datagram"
permalink: /NETWORKS/udp/
---

# Send a UDP datagram

Connect two computers through `eth0`. [Release the port]({{ '/NETWORKS/service/' | relative_url }}) on both computers. This example assigns 10.0.0.2 to the receiver and 10.0.0.1 to the sender on a private cable.

{% include guide/link.html mode="echo" a="A · 10.0.0.2" b="B · 10.0.0.1" payload="42" reply="42" caption="B sends one byte to port 3000 on A. A returns that byte to port 2000 on B." %}

## Listen on port 3000

Run this program on **A** first. It replies to the address and port in the incoming packet.

```kotlin
import compukter.network.IpStack

fun main() {
    val net = IpStack(0)
    net.configure(0x0a000002, 24, 0, 0)
    val socket = net.bind(3000)
    val request = socket.receive(1200)
    if (request != null) socket.send(request.source, request.port, request.payload)
    socket.close()
}
```

## Send a byte from port 2000

Start the sender on **B** before the receiver times out.

{% capture program %}
```kotlin
import compukter.network.IpStack

fun main() {
    val net = IpStack(0)
    net.configure(0x0a000001, 24, 0, 0)
    val socket = net.bind(2000)
    socket.send(0x0a000002, 3000, byteArrayOf(42))
    val answer = socket.receive(100)
    if (answer != null) println(answer.payload[0])
    socket.close()
}
```
{% endcapture %}
{% include guide/example.html source=program output="42" %}

## Read the echo

The sender prints `42`. If the receiver has already exited, start it again before retrying. Check for duplicate addresses and make sure no other program owns the interface.
