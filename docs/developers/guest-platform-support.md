---
layout: default
title: "Look up a device and release it"
permalink: /GUEST-PLATFORM-SUPPORT/
---

# Look up a device and release it

Start with a named display. A nullable lookup lets you decide what to do when a machine has been removed.

## Handle a missing screen

```kotlin
import compukter.display.TextDisplay

fun main() {
    val screen = TextDisplay.namedOrNull("panel")
    if (screen == null) {
        println("Connect a display named panel")
        return
    }
    screen.writeAt(0, 0, "Online")
}
```

## Choose a lookup

Use `named` for one required device, `atOrNull` for an optional neighbor and `filter` to select several devices by their readings. A successful lookup can reserve the device.

If a machine is replaced during operation, discard the stale handle and look up its replacement. Check [device ownership]({{ '/PERIPHERALS/handles/' | relative_url }}) if another program is already using it.
