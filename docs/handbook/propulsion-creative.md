---
layout: default
title: "Set Creative Thruster output"
permalink: /PROPULSION/creative/
---

# Set Creative Thruster output

Use a regular Creative Thruster named `main-engine`. Secure the rig and enable `propulsion` before running the program.

## Compare two readings

```kotlin
import propulsion.thrusters.CreativeThruster

fun main() {
    val engine = CreativeThruster.named("main-engine")
    engine.setThrustPercent(50)
    engine.setThrottle(0.75)
    val state = engine.state()
    println(state.configuredThrustPn)
    println(state.currentThrustPn)
    readln() // Keep the program alive while it controls the engine.
    engine.close()
}
```

## Change one setting

`setThrustPercent(50)` sets the configured thrust level. `setThrottle(0.75)` asks for three quarters of that setting. Compare the configured and current pN values.

Press Enter to release the engine. Adjust only the throttle for the next run to see its effect on the second reading.
