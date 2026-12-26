---
layout: default
title: "Read and write redstone"
permalink: /API/signals/
---

# Read and write redstone

Use `Redstone.left` for a wire touching the computer. For a wire across the room, bind a Redstone Port named `relay`.

## Read a remote input

```kotlin
import compukter.redstone.RedstonePort

fun main() {
    val relay = RedstonePort.named("relay")
    try {
        println(relay.front.get())
    } finally {
        relay.close()
    }
}
```

## Select an output

`relay.set(7, side = RedstonePort.Side.TOP)` changes the top output. Omitting `side` sets all six faces. Levels range from 0 to 15. Use `relay.front.awaitAtLeast(7)` to wait for a threshold.
