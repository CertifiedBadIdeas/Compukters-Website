---
layout: default
title: Create boilers
description: Monitor Create steam boiler water, heat, and level from Guest Kotlin.
permalink: /CREATE-BOILERS/
section: players
devices:
  - block: Steam Boiler
    name: main_boiler
    action: "Water supply, heat and boiler level."
---

# Create boilers

Enable `create` and bind a working steam boiler. Keep the water supply steady while you adjust the heat.

{% include guide/bindings.html devices=page.devices %}

## Take a reading

```kotlin
import create.boiler.Boiler

fun main() {
    val boiler = Boiler.named("main_boiler")
    println("Water: ${boiler.waterSupply()} mB/t, level ${boiler.waterLevel()}")
    println("Heat: ${boiler.heatLevel()}, boiler level ${boiler.level()}")
    println("Passive heating: ${boiler.isPassive()}")
}
```

## Find the constraint

Compare the water and heat levels with the reported boiler level. If adding heat makes no difference, inspect the water supply before adding more burners. The rate is in millibuckets per tick. The last line tells you whether heating is passive.
