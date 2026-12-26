---
layout: default
title: "Route packets between subnets"
permalink: /NETWORKS/routing/
route:
  - title: Client
    icon: computer
    body: "Gets a lease and resolves `echo.test` via the switch."
  - title: Router
    icon: service
    body: "Receives on `eth0` and forwards through `eth1`."
  - title: Echo server
    icon: message
    body: "Sends the byte back through gateway `10.0.1.1`."
---

# Route packets between subnets

Build a route across two cables. Connect the client, the service computer and the router’s `eth0` to a switch. Connect the router’s `eth1` directly to the echo server. Release these ports from the [network service]({{ '/NETWORKS/service/' | relative_url }}).

{% include guide/flow.html items=page.route %}

## Forward packets

The router joins 10.0.0.0/24 and 10.0.1.0/24. Keep it running throughout the exercise.

```kotlin
import compukter.network.IpStack
import compukter.network.Router
import compukter.concurrent.Tasks

fun main() {
    val west = IpStack(0)
    val east = IpStack(1)
    west.configure(0x0a000001, 24, 0, 0)
    east.configure(0x0a000101, 24, 0, 0)
    val router = Router(west, east)
    while (true) {
        router.step()
        Tasks.sleepTicks(1)
    }
}
```

## Supply addresses and names

On the service computer, offer leases starting at 10.0.0.10 and publish `echo.test`.

```kotlin
import compukter.network.*

fun main() {
    val net = IpStack(0)
    net.configure(0x0a000002, 24, 0x0a000001, 0)
    val leases = DhcpServer(net, 0x0a00000a, 8, net.gateway, net.address, 2000)
    val dns = DnsServer(net)
    dns.put("echo.test", 0x0a000102)
    while (true) {
        leases.step(1)
        dns.step(1)
    }
}
```

## Reach the other subnet

On the echo server, use the [UDP receiver]({{ '/NETWORKS/udp/' | relative_url }}) with `net.configure(0x0a000102, 24, 0x0a000101, 0)`. This gives it a route back through the east port.

Run the client last.

{% capture program %}
```kotlin
import compukter.network.*

fun main() {
    val net = IpStack(0)
    Dhcp.acquire(net)
    val target = Dns.lookup(net, "echo.test")
    if (target == 0) return
    val socket = net.bind(2000)
    socket.send(target, 3000, byteArrayOf(42))
    val answer = socket.receive(300)
    if (answer != null) println(answer.payload[0])
    socket.close()
}
```
{% endcapture %}
{% include guide/example.html source=program output="42" %}

Expect `42`. If the name lookup returns zero, check the DNS record. If the name resolves but the echo times out, check the server’s return gateway.
