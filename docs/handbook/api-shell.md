---
layout: default
title: "Complete a shell command"
permalink: /API/shell/
---

# Complete a shell command

Give a command named `pump` two Tab suggestions. A separate service listens for completion requests while the shell is open.

## Build the suggestion service

Save this program as `suggest.kt`.

```kotlin
import compukter.process.Ipc
import compukter.process.Process

fun main() {
    check(Ipc.bind("complete.pump"))
    while (!Process.isStopping) {
        val message = Ipc.receive() ?: continue
        val fields = message.text().split('\n')
        if (fields.size < 3 || !fields[0].startsWith("COMPLETE/1 ")) continue
        val id = fields[0].substringAfter(' ')
        val choices = if (fields.size == 3) "\nstart\nstop" else ""
        Ipc.sendText(message.sender, "CHOICES/1 " + id + choices)
    }
}
```

## Start it

```text
kotlinc suggest.kt -o suggest
service add suggest /home/suggest
service start suggest
```

Type `pump st` and press {% include guide/keys.html chord="Tab" %} twice. Look for `start` and `stop`. Neither action runs until you submit a command.

Only run completion services you trust. They can read arguments on the current line.
