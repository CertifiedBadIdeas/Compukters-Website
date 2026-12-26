---
layout: default
title: "Steer a vector thruster"
permalink: /PROPULSION/vector/
---

# Steer a vector thruster

Bind a Creative Vector Thruster as `main-engine` on a secured rig. Enable `propulsion`. Check the maximum thrust reported by `state().maxThrustPn` before trying a 120 pN override.

## Set a local direction

```kotlin
import propulsion.thrusters.CreativeVectorThruster

fun main() {
    val engine = CreativeVectorThruster.named("main-engine")
    engine.setThrustPn(120.0)
    engine.setVector(0.6, -0.4)
    engine.setThrottle(0.75)
    println(engine.state().currentThrustPn)
    readln()
    engine.close()
}
```

## Interpret the vector

Both components range from −1 to 1 in nozzle coordinates. They describe deflection along the engine’s local axes. Use `mount()` to see how the engine faces on the vehicle.

`clearThrustOverride()` restores the configured base thrust. Releasing control lets the engine follow its current external inputs again.
