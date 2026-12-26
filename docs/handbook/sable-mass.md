---
layout: default
title: "Find the center of mass"
permalink: /SABLE/mass/
---

# Find the center of mass

Mount the computer on a Sable construction and enable `sable`. Begin with a stationary construction so you can compare readings after a change.

## Take a measurement

```kotlin
import sable.physics.Physics

fun main() {
    val properties = Physics.massProperties()
    println("Mass: " + properties.mass)
    println("Plot center X: " + properties.centerOfMass.x)
    println("Inertia about plot Y: " + properties.inertiaTensor.m11)
}
```

## Move the load

Add mass on one side and run again. Compare total mass and the X coordinate of the center. The center uses the construction’s plot coordinates. Convert it with the [pose transform]({{ '/SABLE/orientation/' | relative_url }}) before drawing a world marker.

Check the construction ID and tick if you also take a separate pose snapshot.
