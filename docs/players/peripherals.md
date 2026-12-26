---
layout: default
title: "Connect a peripheral"
permalink: /PERIPHERALS/
named_steps:
  - "Place a computer and a display in the same dimension. For this example, leave a few blocks between them."
  - "Hold the right mouse button with the Peripheral Configurator. Choose **Network binding**, then click the computer and the display in that order."
  - "Switch to **Naming**. Click the display and save the name `panel`."
direct_steps:
  - "Place the computer where you can open its terminal."
  - "Put a display directly on top of the computer. Leave its screen facing you. You can skip the Peripheral Configurator."
  - "Use `Side.top` to address the block above the computer. The display can have any name."
---

# Connect a peripheral

Make a display show `Connected`. Choose a setup below to see where to place the blocks and which Kotlin program to run.

## Display a connection message

{% capture named %}
{% include guide/display-diagram.html mode="named" %}
{% include guide/steps.html items=page.named_steps %}

Open `src/main.kt` in the IDE, paste this program and choose **Run**.

```kotlin
import compukter.display.TextDisplay

fun main() {
    val screen = TextDisplay.named("panel")
    screen.writeAt(0, 0, "Connected")
}
```

{% include guide/note.html title="Check the name" body="The name in `named` must match the one you saved. Click the computer in **Naming** mode to inspect its devices." %}
{% endcapture %}
{% capture direct %}
{% include guide/display-diagram.html mode="direct" %}
{% include guide/steps.html items=page.direct_steps %}

Open `src/main.kt` in the IDE, paste this program and choose **Run**.

```kotlin
import compukter.display.TextDisplay
import compukter.peripheral.Side

fun main() {
    val screen = TextDisplay.at(Side.top)
    screen.writeAt(0, 0, "Connected")
}
```

{% include guide/note.html title="Move the display" body="Try moving it under the computer and change `Side.top` to `Side.bottom`. The horizontal sides `front`, `back`, `left` and `right` rotate with the computer." %}
{% endcapture %}

<div class="guide-variants" role="group" aria-label="Connection method">
  {% include guide/variant.html id="by-name" title="By name" body=named %}
  {% include guide/variant.html id="by-side" title="By side" body=direct %}
</div>

{% include guide/note.html kind="result" title="Expected result" body="`Connected` appears in the upper-left corner of the display. The message stays visible after the program exits. Change the text and run again to update it." %}

## If the screen stays blank

| Symptom | What to check |
| --- | --- |
| The named display is missing | Check that both blocks are loaded on the same peripheral network. The default range is 64 blocks. |
| The selected side is empty | The display must touch that face of the computer. Even a one-block gap breaks the lookup. |
| The display is busy | Check `ps` for another program using the screen. Stop that program before retrying. |

{% include guide/note.html kind="warning" title="After replacing a display" body="A running program can still hold a reference to the old block. Check the replacement’s binding or position, then restart the program to open it again." %}

Try [drawing a status panel]({{ '/DISPLAY/' | relative_url }}) or [connecting two displays]({{ '/PERIPHERALS/binding/' | relative_url }}).
