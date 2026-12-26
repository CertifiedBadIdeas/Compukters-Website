---
layout: default
title: "Move a drone"
permalink: /PERIPHERALS/flight/
---

# Move a drone

Place a Drone with at least ten clear blocks in front of its blue eyes. Leave one block of headroom at the end. Disconnect cables before takeoff.

## Fly a short route

Open the drone’s own terminal and run this program.

```kotlin
import compukter.drone.Drone

fun main() {
    val drone = Drone.current
    val flight = drone.forward(10)
    flight.onFailure { println("Stopped after ${flight.completed} steps ($it)") }
    if (flight.isFailure) return
    drone.turnRight().getOrThrow()
    drone.up().getOrThrow()
}
```

## Read the result

The drone should travel ten blocks, turn right and rise one block. If it stops early, the printed count tells you how far it got.
- `BLOCKED` means a block or fluid is in the way.
- `OCCUPIED` means an entity occupies the next space.
- `UNLOADED` means the next chunk needs to be loaded.
- `ATTACHED` means you must release a connection before moving.

Check `flight.remaining` before resuming so the drone does not repeat completed steps.
