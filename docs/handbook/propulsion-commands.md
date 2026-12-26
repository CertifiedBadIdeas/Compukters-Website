---
layout: default
title: "Group engine commands"
permalink: /PROPULSION/commands/
---

# Group engine commands

Bind two liquid thrusters as `left` and `right`. Only run this example on a secured rig. It requests 40% throttle from both engines.

## Submit the pair

```kotlin
import compukter.commands.batch
import compukter.concurrent.async
import propulsion.thrusters.LiquidThruster

fun main() {
    val left = LiquidThruster.named("left")
    val right = LiquidThruster.named("right")
    val commands = listOf(left.setThrottleCommand(0.4), right.setThrottleCommand(0.4))
    val pending = async { batch(commands) }
    for (result in pending.await()) result.getOrThrow()
    readln()
    for (result in batch(listOf(left.setThrottleCommand(0.0), right.setThrottleCommand(0.0)))) {
        result.getOrThrow()
    }
}
```

## Handle partial failure

Creating a command leaves the engine unchanged. `batch` submits the list and returns a result for each entry. A failed operation does not undo a successful one.

The example stops at the first thrown error. For a vehicle controller, inspect both results and plan how to handle uneven thrust before flying.
