---
layout: default
title: "Send a message"
permalink: /NETWORKS/messages/
---

# Send a message

Use [two connected computers]({{ '/NETWORKS/' | relative_url }}). The receiving computer is called `station`. Its program listens on a channel called `door`. The message itself is the word `open`.

{% include guide/link.html mode="send" a="A · station" b="B" payload="open" caption="Start the receiver on A first. B sends the text `open` to `station/door`." %}

## Start the receiver

On **A**, run the following program. Leave it waiting at `receive()` and switch to B. The output shown below appears only after the send.

{% capture program %}
```kotlin
import compukter.network.Messages

fun main() {
    val door = Messages.open("door")
    try {
        println(door.receive().text())
    } finally {
        door.close()
    }
}
```
{% endcapture %}
{% include guide/example.html source=program output="open" %}

## Send from the other computer

On **B**, check that `ping station` succeeds. Then run this program.

```kotlin
import compukter.network.Messages

fun main() {
    Messages.send("station/door", "open")
}
```

## Check the result

{% include guide/note.html kind="result" title="Check computer A" body="The receiver prints `open` once and closes the channel. The sender has no print statement. To try again, restart A’s program first." %}

When only one computer offers `door`, you can shorten the target to `"door"`. Keep the computer name if two machines offer the same service. See [delivery and timeouts]({{ '/NETWORKS/delivery/' | relative_url }}).

To switch a lamp and confirm the output, [wait for a reply]({{ '/NETWORKS/replies/' | relative_url }}).
