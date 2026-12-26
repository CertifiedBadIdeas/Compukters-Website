---
layout: default
title: "Communicate with a local process"
permalink: /FILESYSTEM/ipc/
exchange:
  - title: Sender
    icon: program
    body: "Send the byte `42` to the listener’s process ID."
  - title: Listener
    icon: message
    body: "Read the message and send its payload back to `message.sender`."
  - title: Sender
    icon: program
    body: "Read the reply and check that it came from the listener."
---

# Communicate with a local process

Use a local echo service to check that two processes on the same computer can exchange bytes.

{% include guide/flow.html items=page.exchange %}

## Start the listener

```kotlin
import compukter.process.Ipc
import compukter.process.Process
import compukter.process.VirtualDevice

fun main() {
    check(VirtualDevice.register("echo"))
    while (!Process.isStopping) {
        val message = Ipc.receive()
        if (message != null) Ipc.send(message.sender, message.payload())
    }
}
```

## Send a message

From a second process, call `Ipc.send(pid, byteArrayOf(42))` with the listener’s process ID from `ps`. A successful send places a copy in its mailbox. Read the reply with `Ipc.receive()` and check the sender before using the payload.

A message contains 1–4092 bytes. Keep one mailbox reader per process to avoid consuming another task’s reply.
