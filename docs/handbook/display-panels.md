---
layout: default
title: "Mount a panel on a block"
permalink: /DISPLAY/panels/
---

# Mount a panel on a block

Choose a flat wall with solid backing blocks. The panel attaches to their surface, so you can keep the machine behind it.

## Cover the wall

Choose **Display assembly** on the Peripheral Configurator. Click two opposite corners on the same face. Stay within eight blocks in each direction. Bind the result and name it `panel`.

## Reveal the backing

Run this once to see the wall through the panel.

```kotlin
import compukter.display.GraphicalDisplay

fun main() {
    val screen = GraphicalDisplay.named("panel")
    screen.setOpacity(0.5)
}
```

Change `0.5` to `1.0` and run the program again to make the panel opaque. A value of `0.0` hides the image completely.

## Reach the block behind the panel

Hold {% include guide/keys.html chord="Shift" %} while using the underlying block. To remove the panel, Shift-click it with the configurator in assembly mode.
