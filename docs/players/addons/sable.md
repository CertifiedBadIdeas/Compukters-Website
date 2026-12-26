---
layout: default
title: "Read a construction with Sable"
permalink: /SABLE/
---

# Read a construction with Sable

Mount the computer on the construction you want to observe. Install the Sable integration and enable `sable` in `compukter.toml`.

## Read height and vertical speed

```kotlin
import sable.physics.Physics

fun main() {
    try {
        val snapshot = Physics.snapshot()
        println(snapshot.constructionId)
        println(snapshot.position.y)
        println(snapshot.linearVelocity.y)
    } catch (failure: IllegalStateException) {
        println("Computer is not on an available construction")
    }
}
```

## Compare observations

The three lines show the construction ID, height and vertical speed, in that order. Run the program at rest, then while the construction rises. The construction ID should stay the same as height changes. A snapshot holds one reading, so call `Physics.snapshot()` again for fresh data.

A computer placed on stationary terrain has no construction to measure. Check the mounting block first if the program reports that the construction is unavailable.
