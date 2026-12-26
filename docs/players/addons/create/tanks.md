---
layout: default
title: Create fluid tanks
section: players
permalink: /CREATE-TANKS/
devices:
  - block: Fluid Tank
    name: fuel
    action: "Fluid type, amount and capacity in mB."
---

# Create fluid tanks

With Create addon 2.2, bind any segment of the tank. All segments refer to the same controller.

{% include guide/bindings.html devices=page.devices %}

## Measure the contents

```kotlin
import create.fluids.FluidTank
fun main() {
    val state = FluidTank.named("fuel").state()
    println("${state.amountMb}/${state.capacityMb} mB of ${state.fluid}")
}
```

## Check the units

The first number is the current amount and the second is capacity. Both use millibuckets. Add one bucket of the same fluid to a tank with enough room. The first number should rise by 1,000.

For an active steam boiler use the [boiler readings]({{ '/CREATE-BOILERS/' | relative_url }}) instead.
