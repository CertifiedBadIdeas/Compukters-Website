---
layout: default
title: "Read a Propulsion engine"
permalink: /PROPULSION/
devices:
  - block: Liquid Thruster
    name: engine
    action: "Requested throttle."
---

# Read a Propulsion engine

Install Compukters: Propulsion with the Propulsion: Simulated 2.1 stack on Minecraft 1.21.1. Enable `propulsion` and bind the thruster.

{% include guide/bindings.html devices=page.devices %}

## Check the throttle

```kotlin
import propulsion.thrusters.LiquidThruster

fun main() {
    println(LiquidThruster.named("engine").state().throttle)
}
```

The program reports the requested throttle without firing the engine. A reading of 0.5 corresponds to half throttle. Actual output can differ during startup or when fuel is unavailable.

## Choose an engine

| Task | Device |
| --- | --- |
| Measure fuel and adjust throttle | [Liquid thruster]({{ '/PROPULSION/liquid/' | relative_url }}) |
| Choose a base thrust percentage | [Creative Thruster]({{ '/PROPULSION/creative/' | relative_url }}) |
| Steer the nozzle | [Creative Vector Thruster]({{ '/PROPULSION/vector/' | relative_url }}) |

The 4.0 integration uses pN for thrust. Rebuild older programs after replacing `Kn` suffixes with `Pn`. For total fuel inventory, count the auxiliary `propulsion.heat.LiquidBurner` buffers too.
