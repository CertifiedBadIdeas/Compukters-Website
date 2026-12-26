---
layout: default
title: "Manipulator operations"
permalink: /API/arm/
---

# Manipulator operations

Use `Manipulator.currentOrNull` when the same program may run on drones with different equipment.

## Select a tool

```kotlin
import compukter.drone.Manipulator

fun main() {
    val arm = Manipulator.currentOrNull ?: return
    try {
        arm.select(1)
        println("Selected slot 1")
    } finally {
        arm.release()
    }
}
```

Slots run from 1 through 16. Use `emptyHand()` when the intended action requires a free hand. Selecting a slot alone leaves the world unchanged. See [targeting a block]({{ '/PERIPHERALS/manipulator/' | relative_url }}) for the next operation.
