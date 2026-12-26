---
layout: default
title: "Own a network interface"
permalink: /API/interfaces/
---

# Own a network interface

Give one owner the job of reading each interface. With a standalone `IpStack`, keep the receive loop running so incoming requests get a response.

## Wait for local work

`Network.readOrMessage(nic, ticks)` can wake for a frame, a timeout or local mail. Check for an empty result before decoding. Use `Ipc.receive(false)` to collect waiting mail. A wakeup alone leaves the message in the mailbox.

## Watch several ports

```kotlin
val events = NetworkEvents()
events.watch(0)
events.watch(1)
events.watch(2)
val ready = events.awaitUntil(Network.tick + 20L)
if (ready.ipc) Ipc.receive(false)
if (ready.linkChanged(2)) events.watch(2)
if (ready.readable(0)) Network.read(0, 0)
```

After a link change, refresh the configuration before watching the new link.
