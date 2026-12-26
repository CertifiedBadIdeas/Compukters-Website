---
layout: default
title: "Read raw network frames"
permalink: /NETWORKS/frames/
---

# Read raw network frames

Reserve one interface for your program. [Release it from the network service]({{ '/NETWORKS/service/' | relative_url }}) before starting a raw reader.

## Send a single byte

On the receiving computer, call `Network.read(0, 100)`. On the other end, call `Network.flood(0, byteArrayOf(42))` before the wait expires.

## Locate the payload

| Call | Sender offset | Payload offset |
| --- | --- | --- |
| `Network.read` | 2 | 10 |
| `Network.observe` | 2 | 18 |

Check for an empty result first. It means the wait expired. A successful read of the example frame has `42` at offset 10. Observation also includes the destination at offset 10 and leaves the normal inbox intact.
