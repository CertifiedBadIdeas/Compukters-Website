---
layout: default
title: "Use a drone arm"
permalink: /PERIPHERALS/manipulator/
---

# Use a drone arm

Install a Manipulator on the drone. Place a block you can interact with in front of it and put the desired tool in slot 2.

## Use the top face

```kotlin
import compukter.drone.Manipulator
import compukter.peripheral.Side

fun main() {
    val arm = Manipulator.currentOrNull ?: return
    try {
        arm.select(2)
        arm.use(Side.front, Side.top, sneaking = true).getOrThrow()
    } finally {
        arm.release()
    }
}
```

## Change the action

The first side locates the block. The second selects its face. For an empty-hand interaction, replace `arm.select(2)` with `arm.emptyHand()`. If nothing happens, check that the drone has an arm and the chosen slot holds the intended item.
