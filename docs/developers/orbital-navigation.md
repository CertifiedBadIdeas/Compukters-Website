---
layout: default
title: "Track an orbital flight"
permalink: /developers/orbital-navigation/
---

# Track an orbital flight

Before calculating a burn, identify what the measured velocity describes. A vehicle can sit still inside a region that is moving along an orbit.

## Choose the observation

| Question | Reading |
| --- | --- |
| Is the construction moving locally? | `Physics.snapshot()` from Sable |
| How is the region moving around the planet? | `Space.orbit()` from Cosmonautics |
| Which direction is prograde? | `Space.guidance()` in Deep Space |

## Check a flight log

Take two readings in the same dimension and frame. Compare their ticks and instance IDs. If a transfer occurred, split the log at that point. A local velocity near zero alone cannot tell you whether the orbit is stable.

For a return flight keep a separate surface reference for the landing pad. Orbital guidance supplies directions, while pad approach needs a position in the surface frame.
