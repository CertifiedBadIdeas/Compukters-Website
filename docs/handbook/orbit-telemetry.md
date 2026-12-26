---
layout: default
title: "Record flight telemetry"
permalink: /ORBIT/telemetry/
---

# Record flight telemetry

Record a short flight with separate rows for the vehicle and its orbital region. This makes it possible to spot a frame change before calculating speed.

## Keep the measurements together

| Record | Capture |
| --- | --- |
| Vehicle | Sable construction ID, dimension, tick, position and velocity |
| Orbit | Instance, frame, orbital position and velocity |
| Guidance | Prograde, radial-out and orbit normal from one observation |

Keep the original tick for each observation. The calls can complete at different moments.

## Inspect a discontinuity

When the instance or dimension changes, begin a new series. Compute a displacement only between samples in a common frame. A missing orbit reading is a gap in the record. Substituting zero would invent a trip to the origin.
