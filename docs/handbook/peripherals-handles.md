---
layout: default
title: "Release a device"
permalink: /PERIPHERALS/handles/
---

# Release a device

A program can hold a device even when it only reads a measurement. For a Propulsion project with a liquid engine named `engine`, keep the handle just long enough to read its throttle.

## Release after a reading

```kotlin
import propulsion.thrusters.LiquidThruster

fun main() {
    val engine = LiquidThruster.named("engine")
    try {
        println(engine.state().throttle)
    } finally {
        engine.close()
    }
}
```

## If another program cannot connect

Check whether a background service still owns the device. Some APIs provide an explicit `close()`. For devices without one, exiting the owning program releases the handle.

Replacing a block invalidates the old handle. Find the new device again even if you gave it the same name.
