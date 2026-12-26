---
layout: default
title: "Control train loading"
permalink: /CREATE/trains/
devices:
  - block: Train Station
    name: platform
    action: "Name and ID of the stopped train."
---

# Control train loading

Enable `create` and bind the station. Run this once with the platform empty and again with a train stopped at it.

{% include guide/bindings.html devices=page.devices %}

## Identify the train

```kotlin
import create.trains.TrainStation

fun main() {
    val station = TrainStation.named("platform").state()
    if (station.present) {
        println(station.trainName)
        println(station.trainId)
    } else {
        println("No train")
    }
}
```

## Decide when to load

Save the ID of the intended cargo train. Enable loading only when `present` is true and `trainId` matches that ID. A train can be renamed, and several trains can have identical display names. If a stopped train is missing, check `trackConnected`.
