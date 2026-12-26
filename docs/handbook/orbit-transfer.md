---
layout: default
title: "Track a surface departure and return"
permalink: /ORBIT/transfer/
---

# Track a surface departure and return

Log the dimension and position before leaving a surface. Record the first observation after transfer separately. A difference between these positions includes a coordinate change.

## Map a surface point

For a planet of radius `R` and world border width `B`, use the border center `(cx, cz)` to express the surface offset.

```text
s = 2 R / B
Q(t) = P(t) composed with the rotation taking +Y to +Z
r = Q(t) [s (x - cx), y + 1000 + R, s (z - cz)]
v = Q(t) vSurface + r cross omegaPlanet
```

## Check the return

Keep a reference to the original surface pad and its dimension. After transfer back, acquire a fresh surface pose before computing a correction. A valid orbital direction alone cannot identify the landing pad.
