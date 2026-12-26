---
layout: default
title: "Find devices from Kotlin"
permalink: /PERIPHERALS/discovery/
---

# Find devices from Kotlin

Enable `create` in your project and connect a speedometer to a turning shaft. Place a second gauge above the computer if you want to try a lookup by side.

## Compare the readings

```kotlin
import create.kinetics.Speedometer
import compukter.peripheral.Side

fun main() {
    val moving = Speedometer.firstOrNull { it.speed() != 0f }
    println(moving?.speed())
    for (gauge in Speedometer.filter { it.speed() > 64f }) {
        println(gauge.speed())
    }
    println(Speedometer.atOrNull(Side.top)?.speed())
}
```

## Choose the lookup

`firstOrNull` lets you handle a stopped drive without an exception. `filter` returns every gauge that passes the speed threshold. `atOrNull` asks about one physical side.

When one particular gauge controls a machine, assign it a name and use `Speedometer.named("drive_speed")`. Another moving shaft could otherwise match the same filter.
