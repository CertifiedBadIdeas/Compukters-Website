---
layout: default
title: Aeronautics addon
section: players
permalink: /AERONAUTICS/
devices:
  - block: Docking Connector
    name: fuel-dock-left
    action: "Lock state and fluid amount in mB."
---

# Aeronautics addon

Install the Aeronautics integration with Create 6.0.10 and Aeronautics/Simulated 1.3.3 on Minecraft 1.21.1. Enable `aeronautics` in the project.

## Inspect a fuel dock

Bind the connector. Run this before and after operating the dock’s redstone control.

{% include guide/bindings.html devices=page.devices %}

```kotlin
import aeronautics.docking.DockingConnector
fun main() {
    val dock = DockingConnector.named("fuel-dock-left")
    println(dock.state().locked)
    println(dock.fluidState().amountMb)
}
```

Compare the lock state and fluid amount in mB. The readings leave the docking mechanism untouched.

## Move a bearing

For a separate powered swivel bearing, use `aeronautics.servo.Servo`. Check that the bearing is assembled before requesting `moveTo(degrees, speed)`. Use `awaitStopped(timeoutTicks)` before starting the next move.
