---
layout: default
title: "Read terminal events"
permalink: /API/terminal/
---

# Read terminal events

Use an event when your program needs a single key before the user finishes a line.

## Read one event

Run this in the foreground. It clears the terminal and waits for input.

```kotlin
import compukter.terminal.*
import kotlin.math.*

fun main() {
    Terminal.setColors(TerminalColor.WHITE, TerminalColor.BLACK)
    Terminal.fill(Rect2i(Vector2i(0, 0), Terminal.size))
    when (val event = Terminal.readEvent()) {
        is TerminalEvent.Text -> Terminal.writeAt(Vector2i(0, 0), event.text)
        is TerminalEvent.Key -> if (event.key == TerminalKey.ENTER) println("Enter")
        is TerminalEvent.SubmittedLine -> println(event.text)
    }
}
```

## Check the branch

Type a letter and watch the top-left corner. Run again and press Enter to exercise the key branch. For a whole submitted line, use the overload that takes a line limit.
