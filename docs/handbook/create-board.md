---
layout: default
title: "Show readings on a display board"
permalink: /CREATE/board/
devices:
  - block: Speedometer
    name: drive_speed
    action: "Shaft speed in RPM."
  - block: Stressometer
    name: drive_stress
    action: "Current stress in SU."
---

# Show readings on a display board

Power a Create Display Board. Use a Display Link to select the board, then place the link on the computer. Choose **Computer text** and a destination row.

## Connect the instruments

Enable `create` in the manifest and bind both gauges to the computer.

{% include guide/bindings.html devices=page.devices %}

```kotlin
import compukter.concurrent.Tasks
import create.display.DisplayLink
import create.kinetics.Speedometer
import create.kinetics.Stressometer

fun main() {
    val shaft = Speedometer.named("drive_speed")
    val load = Stressometer.named("drive_stress")
    while (true) {
        DisplayLink.setText("${shaft.speed()} RPM  ${load.stress()} SU")
        Tasks.sleepTicks(20)
    }
}
```

## Check the row

Vary the shaft speed and watch the RPM reading. If both readings stay blank, check the board’s power, the selected row and the link source. Use `DisplayLink.setText("")` to clear the text.
