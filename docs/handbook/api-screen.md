---
layout: default
title: "Display drawing calls"
permalink: /API/screen/
---

# Display drawing calls

Use one frame to clear a display, draw a line and overlay controls. This fragment assumes a `GraphicalDisplay` named `screen` and a [widget tree]({{ '/API/ui/' | relative_url }}) named `ui`.

## Compose the frame

```kotlin
screen.frame {
    clear(Colors.BLACK)
    line(0, 0, 100, 100, Colors.CYAN)
    ui.draw(this)
}
```

The last operation draws on top. If the controls hide the line, adjust the bounds or draw the line last.

## Keep the frame local

Read inputs before opening the frame. Use the frame only inside its block. A retained frame cannot be edited once publication has finished.
