---
layout: default
title: "Edit Kotlin in the IDE"
permalink: /IDE-SUPPORT/
---

# Edit Kotlin in the IDE

Open a Kotlin file in the in-game editor. Compare two values that look identical in the terminal.

```kotlin
fun main() {
    val value = "15"
    println(value)
}
```

## Inspect a value

Hover over `value`. Its type is `String`. Remove the quotes around `15` and inspect it again. The type should now be `Int` even though the printed text is the same.

## Explore the code

Press {% include guide/keys.html chord="Ctrl+Space" %} after a dot to inspect members, {% include guide/keys.html chord="Ctrl+P" %} inside a call to check its arguments and {% include guide/keys.html chord="Ctrl+B" %} on a name to open its declaration.

Before running, format with {% include guide/keys.html chord="Ctrl+Alt+L" %} and build with {% include guide/keys.html chord="Ctrl+F9" %}. Use **Problems** to find the first error.
