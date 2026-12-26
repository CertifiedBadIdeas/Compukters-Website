---
layout: default
title: "Build a display interface"
permalink: /API/ui/
---

# Build a display interface

Prepare a graphical display with room for a 168×160 widget area starting at pixel (12, 12). Use a multi-block screen if needed.

## Build the controls once

This fragment creates a canvas and slider. Put only the last three statements inside your update loop.

```kotlin
val rotation: UiSlider
val ui = displayUi(Rect2i(12 xy 12, 168 by 160)) {
    column(spacing = 8) {
        canvas(168 by 132) {
            onDraw = {
                clear(Colors.BLACK)
                // Local pixel coordinates, clipped to the canvas and UI viewport.
                line(0, 0, size.x - 1, size.y - 1, Colors.CYAN)
            }
        }
        rotation = slider(168 by 20, 0f, (PI * 2.0).toFloat())
    }
}
// In the program's update loop:
ui.dispatch(screen.pollPointer())
val angle = rotation.value // Non-null reference initialized during construction.
ui.render(screen, Colors.BLACK) // No frame or host calls while unchanged.
```

## Use the slider

Move the handle and inspect `angle` in the loop. Its range covers one revolution in radians. To redraw a custom canvas when that value changes, update the drawing state and call `ui.invalidate()` before rendering.

Keep machine commands outside drawing callbacks. Redrawing the same frame should never send another command.
