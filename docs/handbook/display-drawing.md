---
layout: default
title: "Set the resolution and draw a frame"
permalink: /DISPLAY/drawing/
---

# Set the resolution and draw a frame

A two-block-wide screen in `LOW` mode gives you 64 pixels across. The last visible column is 63 because coordinates start at zero.

## Find the last pixel

Choose the number of blocks across and down. The dots mark the first and last pixels. Try two columns and one row in `LOW` mode, then change only the resolution.

{% include guide/canvas.html columns=2 rows=1 mode="LOW" %}

Each block contributes 32 pixels per side in `LOW` mode. For two blocks side by side the screen is 64 × 32, so the bottom-right pixel is `(63, 31)`.

## Choose a mode

| Mode | Pixels along one block |
| --- | --- |
| `ULTRA_LOW` | 16 |
| `LOW` | 32 |
| `NORMAL` | 64 |
| `HIGH` | 128 |

Set the mode before reading `width` and `height`. Changing modes clears the image. Selecting the current mode keeps it.

## Draw a diagonal

[Bind the screen]({{ '/PERIPHERALS/binding/' | relative_url }}) as `panel`. The example uses `LOW`. To try another mode, change `DisplayMode.LOW` in the program. Keep `width - 1` and `height - 1` so the line reaches the last pixel at any resolution.

```kotlin
import compukter.display.*

fun main() {
    val screen = GraphicalDisplay.named("panel")
    screen.setMode(DisplayMode.LOW)
    val x = screen.width - 1
    val y = screen.height - 1
    screen.frame {
        clear(Colors.BLACK)
        line(0, 0, x, y, Colors.CYAN)
    }
}
```

Expect one cyan line between opposite corners. Both drawing commands are published in the same frame.
