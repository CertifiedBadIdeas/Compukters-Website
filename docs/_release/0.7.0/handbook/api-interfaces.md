---
layout: default
title: "Own a network interface"
permalink: /API/interfaces/
---

# Own a network interface

Give one owner the job of reading each interface. With a standalone `IpStack`, keep the receive loop running so incoming requests get a response.

## Wait for local work

`Network.readOrMessage(nic, ticks)` can wake for a frame, a timeout or local mail. Check for an empty result before decoding. Use `Ipc.receive(false)` to collect waiting mail. A wakeup alone leaves the message in the mailbox.
