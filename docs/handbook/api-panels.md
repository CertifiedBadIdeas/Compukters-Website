---
layout: default
title: "Handle panel input"
permalink: /API/panels/
---

# Handle panel input

Name a graphical display `panel`. Have a second player right-click its front face with an empty hand while the program waits.

## Read one click

```kotlin
import compukter.display.GraphicalDisplay
import compukter.concurrent.Tasks

fun main() {
    val panel = GraphicalDisplay.named("panel")
    while (true) {
        val click = panel.pollClick()
        if (click != null) {
            println(click.position)
            return
        }
        Tasks.sleepTicks(1)
    }
}
```

## Interpret the position

Coordinates cover the entire assembled screen. On a multi-block display, the right panel begins after the width of the left panel. Shift-click interacts with the backing block. Resizing the screen discards pending input.
