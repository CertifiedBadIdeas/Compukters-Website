---
layout: default
title: Redstone GPIO
section: players
permalink: /REDSTONE/
---

# Redstone GPIO

A computer reads and writes signal levels from 0 to 15. Stand facing the same way as the block when checking its left and right sides.

## Wait for a threshold

Connect a variable signal to the left and a lamp to the right. Start with the input at 0. Run the program once, then change the input while it waits.

```kotlin
import compukter.redstone.Redstone

fun main() {
    Redstone.left.awaitAtLeast(7)
    Redstone.right.set(15)
    Redstone.left.await(0)
    Redstone.right.set(0)
}
```

## Try the signal

Move the slider to **7**, back to **3**, then down to **0**. The tall mark shows the threshold.

{% include guide/signal.html %}

1. **0 → 7** — The first wait ends. The output rises to 15 and the lamp lights up.
2. **7 → 3** — The program is waiting for zero. The lamp stays on.
3. **3 → 0** — The output drops to zero. The lamp goes out and the program ends.

Restart the program to repeat the sequence. Raising the input again after the program exits has no effect.

## Choose a wait

Suppose the input jumps directly from 6 to 8.

| Call | Result |
| --- | --- |
| `get()` | Reads the current level immediately. |
| `await()` | Returns when the level changes from 6 to 8. |
| `await(7)` | Keeps waiting because the signal skipped 7. |
| `awaitAtLeast(7)` | Returns at 8 because it reached the threshold. |

## Control a remote port

[Bind a Redstone Port]({{ '/PERIPHERALS/binding/' | relative_url }}) named `relay`. Move the input to the **front of the port** and put the lamp on its **right**. Use the same sequence of levels as above.

```kotlin
import compukter.redstone.Redstone
import compukter.redstone.RedstonePort

fun main() {
    val relay = RedstonePort.named("relay")
    try {
        relay.front.awaitAtLeast(7)
        relay.set(15, Redstone.Power.DIRECT, side = RedstonePort.Side.RIGHT)
        relay.front.await(0)
        relay.set(0, side = RedstonePort.Side.RIGHT)
    } finally {
        relay.close()
    }
}
```
