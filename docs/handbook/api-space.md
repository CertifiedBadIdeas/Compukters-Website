---
layout: default
title: "Read space observations"
permalink: /API/space/
---

# Read space observations

Enable `cosmonautics` on a computer travelling with the vehicle. Check the current environment before asking for a direction.

## Identify the frame

```kotlin
import cosmonautics.space.Space

fun main() {
    println(Space.status())
}
```

## Choose a reading

Use `Space.planet()` for the planet and `Space.orbit()` for the orbit. In Deep Space, `Space.guidance()` gives prograde, radial-out and orbit normal together.

Missing or degenerate orbital state can raise `IllegalStateException`. Wait for a valid observation before steering. Record Sable readings separately because they can come from another tick.
