---
layout: default
title: "Draw on a display"
permalink: /DISPLAY/
---

# Draw on a display

[Bind a display]({{ '/PERIPHERALS/#by-name' | relative_url }}) and name it `panel`. Start with a text label so you can check the connection before drawing graphics.

## Label the screen

```kotlin
import compukter.display.TextDisplay

fun main() {
    val screen = TextDisplay.named("panel")
    screen.clear()
    screen.writeAt(0, 0, "Warehouse")
}
```

Look for `Warehouse` in the upper-left corner. The image remains after the program finishes.

## Draw a status panel

Run this as a second program. A single block in `LOW` mode has 32 columns and 32 rows. The top-left pixel is `(0, 0)`. Move right to increase `x` and down to increase `y`.

```kotlin
import compukter.display.Colors
import compukter.display.DisplayMode
import compukter.display.GraphicalDisplay
import compukter.display.frame
import compukter.display.rgb

fun main() {
    val screen = GraphicalDisplay.named("panel")
    screen.setMode(DisplayMode.LOW)
    screen.frame {
        clear(rgb(12, 18, 28))
        fillRect(2, 2, width - 4, height - 4, rgb(30, 50, 80))
        text(3, 3, "Ready", Colors.WHITE)
        pixel(0, 0, Colors.RED)
    }
}
```

{% include guide/note.html kind="result" title="Check the top-left corner" body="Look for a red pixel outside the blue rectangle. The white label and background appear together when the frame finishes." %}

If the text does not fit, [increase the resolution]({{ '/DISPLAY/drawing/' | relative_url }}) or [join several tiles]({{ '/DISPLAY/composite/' | relative_url }}).
