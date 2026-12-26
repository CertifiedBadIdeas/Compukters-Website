---
layout: default
title: "Build a larger screen"
permalink: /DISPLAY/composite/
assembly:
  - "Choose **Display assembly** from the Peripheral Configurator’s radial menu."
  - "Click the top-left display, then the bottom-right display. These corners select the entire square."
  - "Switch to **Network binding**. Click the computer and the assembled screen. Choose **Naming** and save the name `panel`."
dimensions: |-
  128
  128
---

# Build a larger screen

Place four display blocks in a square. Face all four toward you. The new canvas starts blank, so save any drawing code you want to run again.

## Join the tiles

{% include guide/steps.html items=page.assembly %}

## Check the size

In the default mode each block contributes 64 pixels per side. A two-by-two display should report 128 by 128.

{% capture program %}
```
{% endcapture %}
{% include guide/example.html source=program output=page.dimensions %}

The first line is the width and the second is the height. Both are measured in pixels. If they differ from the example, check the number of tiles and the [resolution]({{ '/DISPLAY/drawing/' | relative_url }}).kotlin
import compukter.display.GraphicalDisplay

fun main() {
    val screen = GraphicalDisplay.named("panel")
    println(screen.width)
    println(screen.height)
}
```

## Expand the screen

Preview a different layout before adding blocks. The two dots mark opposite corners, starting at `(0, 0)`.

{% include guide/canvas.html columns=2 rows=2 mode="NORMAL" %}

Shift-click a panel to select the screen, then click a standalone display outside it. Keep the whole rectangle loaded and within 8×8 blocks. Missing tiles leave holes in the image.
