---
layout: default
title: "Inspect a block"
permalink: /PERIPHERALS/inspection/
---

# Inspect a block

Put a furnace under the drone and a solid block in front. You can inspect both without installing an arm.

## Compare two directions

```kotlin
import compukter.drone.Drone
import compukter.peripheral.Side

fun main() {
    val drone = Drone.current
    if (drone.detect(Side.front)) println("Block ahead")
    val below = drone.inspect(Side.bottom) ?: return
    println(below.id)
    if (below.matches("#minecraft:mineable/pickaxe")) println("Use a pickaxe")
    if (below.matches("minecraft:furnace")) println(below.property("lit"))
}
```

## Interpret the output

`detect` answers whether the space ahead contains a block. `inspect` returns information about the block below or `null` for an empty position. The furnace check reads its `lit` property.

Light the furnace and rerun the program. Its ID stays the same while the property changes.
