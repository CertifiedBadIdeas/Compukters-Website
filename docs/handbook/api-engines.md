---
layout: default
title: "Creative engine controls"
permalink: /API/engines/
---

# Creative engine controls

A Creative Thruster sets output along a fixed axis. The vector version also lets you steer the nozzle.

## Choose by block

| Block | Lookup | Adjustment |
| --- | --- | --- |
| Creative Thruster | `CreativeThruster.named(name)` | `setThrustPercent(50)` |
| Creative Vector Thruster | `CreativeVectorThruster.named(name)` | `setVector(0.0, 0.0)` |

Both accept a throttle from 0.0 to 1.0. Read `state().currentThrustPn` to check actual thrust. Call `close()` when control should return to the machine.

See the [fixed engine]({{ '/PROPULSION/creative/' | relative_url }}) and [steering]({{ '/PROPULSION/vector/' | relative_url }}) programs for complete examples.
