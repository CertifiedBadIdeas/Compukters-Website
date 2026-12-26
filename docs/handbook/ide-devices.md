---
layout: default
title: "Choose a named peripheral"
permalink: /IDE/devices/
---

# Choose a named peripheral

Suppose your Create speedometer is named `drive_speed`. You can insert a lookup without typing the name by hand.

## Find the gauge

Open the project from the target computer. Choose **Devices** and select the gauge. Matching calls in the editor are highlighted. Use **Go to code** to cycle between them.

If the gauge is missing, check its [binding and name]({{ '/PERIPHERALS/binding/' | relative_url }}), then choose **Refresh**. The picker omits unnamed devices.

## Reuse the name

Put the name in one constant if several calls need it.

```kotlin
const val DRIVE_SPEED = "drive_speed"
```

Use `Speedometer.named(DRIVE_SPEED)` wherever you read the gauge. After replacing the physical gauge, refresh the list and check the new binding.
