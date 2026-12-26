---
layout: default
title: "Wait for a reply"
permalink: /NETWORKS/replies/
---

# Wait for a reply

An accepted message can still be waiting in the receiver’s queue. Ask the program to reply after changing its output.

{% include guide/link.html mode="reply" a="A · station" b="B" payload="open" reply="signal set" caption="B waits for a reply. A sends `signal set` after writing to the right redstone output." %}

## Wire the receiver

Place a lamp to the right of the computer named `station`. Start this program on that computer.

```kotlin
import compukter.network.Messages
import compukter.redstone.Redstone

fun main() {
    val door = Messages.open("door")
    try {
        val message = door.receive()
        if (!message.isRequest) return
        if (message.isText && message.text() == "open") {
            Redstone.right.set(15)
            message.reply("signal set")
        } else {
            message.reply("unknown command")
        }
    } finally {
        door.close()
    }
}
```

## Ask for the change

Run this on **B** while A is waiting.

{% capture program %}
```kotlin
import compukter.network.Messages

fun main() {
    val answer = Messages.request("station/door", "open")
    println(answer.text())
}
```
{% endcapture %}
{% include guide/example.html source=program output="signal set" %}

The reply confirms that A issued the redstone command. Check the lamp separately if the wiring matters.

If the reply times out, check the output before retrying. Repeating an explicit `open` command keeps the desired state. Repeating a toggle can undo it.
