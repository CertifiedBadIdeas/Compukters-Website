---
layout: default
title: "Create device providers"
permalink: /API/machines/
---

# Create device providers

Pick the device that owns the information you need. A single Create setup may expose several independent measurements.

## Choose a provider

| Question | Device |
| --- | --- |
| How fast is the shaft turning? | Speedometer |
| How much stress is on the drive? | Stressometer |
| Which train is waiting? | Train Station |
| Which goods are available? | Stock Ticker |
| How hot is the boiler? | Boiler |

## Read shaft speed

Enable `create` and name a gauge `shaft`.

```kotlin
import create.kinetics.Speedometer

fun main() {
    println(Speedometer.named("shaft").speed())
}
```

Stop the drive and run again. A zero reading means the gauge was found and the shaft was stationary.
