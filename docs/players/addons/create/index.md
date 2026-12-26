---
layout: default
title: "Connect a Create machine"
permalink: /CREATE/
devices:
  - block: Speedometer
    name: shaft
    action: "Shaft speed in RPM."
---

# Connect a Create machine

Use a speedometer to distinguish a stopped shaft from a lost connection. Install Create 6.0.10 through 6.0.x and the matching Compukters Create addon on both sides of a Minecraft 1.21.1 game.

## Prepare the project

Attach the gauge to a shaft. [Bind it to the computer]({{ '/PERIPHERALS/binding/' | relative_url }}) and add the integration to `compukter.toml`.

{% include guide/bindings.html devices=page.devices %}

```toml
format = 3
name = "create-monitor"

addons = ["create"]
```

## Check for motion

```kotlin
import create.kinetics.Speedometer

fun main() {
    val meter = Speedometer.namedOrNull("shaft")
    if (meter == null) println("Gauge missing")
    else println(meter.speed())
}
```

Stop the drive. A reading of zero confirms that the gauge is still connected. If the program prints `Gauge missing`, inspect the name and network before changing the drive.
