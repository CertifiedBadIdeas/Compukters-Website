---
layout: default
title: Create kinetics
description: Read and control adjacent or bound Create kinetic devices from Guest Kotlin.
permalink: /CREATE-KINETICS/
section: players
devices:
  - block: Speedometer
    name: input
    action: "Shaft speed in RPM."
  - block: Stressometer
    name: main_load
    action: "Stress capacity in SU."
  - block: Rotation Speed Controller
    name: governor
    action: "Set the target speed to 128 RPM."
---

# Create kinetics

Enable `create` and bind the three devices on a small test drive.

{% include guide/bindings.html devices=page.devices %}

## Read before adjusting

{% include guide/note.html kind="warning" title="The drive will change speed" body="Check that the machine can safely run at 128 RPM before starting the program." %}

```kotlin
import create.kinetics.RotationController
import create.kinetics.Speedometer
import create.kinetics.Stressometer

fun main() {
    val input = Speedometer.named("input")
    val load = Stressometer.named("main_load")
    val controller = RotationController.named("governor")

    println(input.speed())
    println(load.capacity())
    println(controller.setTargetSpeed(128))
}
```

The first two readings describe the drive before the adjustment. The last line comes from the controller. Check actual shaft speed again after the machine has responded.

## Use nearby instruments

For a gauge mounted directly to the computer’s left, import `compukter.peripheral.Side` and replace the named lookup with `Speedometer.at(Side.left)`. Rotating the computer changes which block is on its left.
