---
layout: default
title: "Return a structured value"
permalink: /SDK/records/
---

# Return a structured value

Return temperature and sample time together so a program can tell when a measurement was taken.

## Define the result

```kotlin
data class Reading(val temperature: Float, val tick: Long)
```

Use `Reading` as the return type of a Guest call. The SDK discovers the fields from that signature. Use immutable, non-null constructor properties without defaults.

## Keep the layout portable

Nested records are flattened for transport. An operation accepts up to 32 scalar argument slots, including the device handle. Avoid arrays and recursive types at this boundary.

Rebuild and review the [ABI lock]({{ '/SDK/abi/' | relative_url }}) whenever the public layout changes.
