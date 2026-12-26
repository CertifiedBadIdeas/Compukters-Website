---
layout: default
title: "Move items with a drone"
permalink: /PERIPHERALS/cargo/
---

# Move items with a drone

Place two barrels side by side. Put stone in the first, leave the second empty and position the drone over the first facing the second. Empty slot 1 of the drone.

## Move one load

```kotlin
import compukter.drone.Drone
import compukter.drone.Inventory
import compukter.peripheral.Side

fun main() {
    val hold = Inventory.current
    if (hold.count(1) != 0) return
    val loaded = hold.pull(Side.bottom, 1, 16)
    if (loaded.completed == 0) return
    println(hold.item(1))
    Drone.current.forward().getOrThrow()
    hold.push(Side.bottom, 1, loaded.completed).getOrThrow()
}
```

## Check both barrels

The destination should receive up to 16 items. The program uses `loaded.completed` so a smaller source stack transfers only what the drone actually took.

If movement fails after loading, inspect slot 1 before restarting. The early check protects items already on board.
