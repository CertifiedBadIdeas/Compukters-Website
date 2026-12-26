---
layout: default
title: "Interpret a construction’s orientation"
permalink: /SABLE/orientation/
---

# Interpret a construction’s orientation

A sensor mounted on a vehicle points along a local axis. To draw its direction in the world, take `val snapshot = Physics.snapshot()` and use the orientation from that reading.

## Rotate a direction

```kotlin
import kotlin.math.Vector3d

val rotation = snapshot.orientation
val worldDirection = rotation.transform(Vector3d(1.0, 0.0, 0.0))
val plotDirection = rotation.inverse().transform(worldDirection)
val q = rotation.quaternion // raw x/y/z/w components when needed
```

The inverse rotation should recover the original local direction, within rounding error.

## Transform a position

A position also depends on the pivot, scale and translation. For a point `p` in plot coordinates use this relationship.

```text
world = position + orientation.rotate(scale * (p - rotationPoint))
```

Use the same snapshot for every term. Combining a new position with an old rotation can make a fixed point appear to move across the hull.
