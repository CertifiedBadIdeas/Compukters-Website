---
layout: default
title: "Control a liquid thruster"
permalink: /PROPULSION/liquid/
---

# Control a liquid thruster

Enable `propulsion` and bind a liquid thruster as `main-engine`. Use a secured test rig with a clear exhaust path. The program applies thrust.

## Read before firing

```kotlin
import propulsion.thrusters.LiquidThruster

fun main() {
    val engine = LiquidThruster.named("main-engine")
    val state = engine.state()
    check(state.usableFuel)
    println("Fuel: ${state.fuelAmountMb} / ${state.fuelCapacityMb} mB")
    println("Nominal thrust: ${state.nominalThrustPn} pN")
    println("Up axis: ${engine.mount().forceY}")
    engine.setThrottle(0.375)
    readln()
    engine.setThrottle(0.0)
    engine.close()
}
```

## Watch the result

Compare the available fuel with the tank capacity. The throttle command requests 37.5% until you press Enter. The last two calls request zero and release control.

If the engine produces no thrust, check fuel and mounting direction before increasing the throttle.
