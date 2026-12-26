---
layout: default
title: "Bind and rename devices"
permalink: /PERIPHERALS/binding/
---

# Bind and rename devices

Give two displays different names so that a program can address the right one after you move it.

## Select a network

Hold the right mouse button with the Peripheral Configurator, choose **Network binding**, then release. Click the computer and both displays. The glowing configurator indicates a selected network.

## Name each screen

Switch to **Naming**. Click one display and enter `panel`. Call the other `backup`. Click the computer to inspect its members and check both names.

```kotlin
import compukter.display.TextDisplay

fun main() {
    val screen = TextDisplay.named("panel")
    screen.writeAt(0, 0, "Connected")
}
```

Only `panel` should show the greeting. Change the lookup to `backup` and run again to check the second screen.

## Remove a binding

In **Network binding**, Shift-click a member to remove it. Shift-use in the air clears the configurator’s selection.
