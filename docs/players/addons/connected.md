---
layout: default
title: Create Connected addon
section: players
permalink: /CONNECTED/
devices:
  - block: Kinetic Battery
    name: starter
    action: "Stored charge and discharge control."
---

# Create Connected addon

Enable `connected` and bind the kinetic battery to the computer.

{% include guide/bindings.html devices=page.devices %}

## Read without discharging

```kotlin
import connected.battery.KineticBattery

fun main() {
    val battery = KineticBattery.named("starter")
    println(battery.state().charge)
    battery.close()
}
```

Run this before and after charging. Compare the two readings to see how much charge the battery gained.

## Start and stop discharge

{% include guide/note.html kind="warning" title="This starts the drive" body="Isolate the drive from active machinery before running this example. Press Enter to stop discharge." %}

```kotlin
import connected.battery.KineticBattery
fun main() {
    val battery = KineticBattery.named("starter")
    println(battery.state().charge)
    battery.setDischarging(true)
    readln()
    battery.setDischarging(false)
    battery.close()
}
```

The program prints the initial charge. After you stop discharge, run the first example again to check the remaining charge.
