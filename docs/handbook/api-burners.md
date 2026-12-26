---
layout: default
title: "Read a liquid burner"
permalink: /API/burners/
devices:
  - block: Liquid Burner
    name: burner
    action: "Current burner status."
---

# Read a liquid burner

Enable `createaddition` and bind the burner. You can inspect it while it is heating a boiler.

{% include guide/bindings.html devices=page.devices %}

## Read once

```kotlin
import createaddition.boiler.LiquidBurner

fun main() {
    val burner = LiquidBurner.named("burner")
    println(burner.status())
}
```

The returned snapshot groups the recoverable liquid amount and capacity in mB with heat level and remaining burn ticks. Read a fresh snapshot after adding fuel. The call consumes no fuel.
