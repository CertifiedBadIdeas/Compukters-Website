---
layout: default
title: "Capture keyboard input"
permalink: /API/keyboard/
---

# Capture keyboard input

A player must opt in before a program receives key presses. Request only the controls your program uses.

## Request two keys

```kotlin
import compukter.input.Keyboard
import compukter.input.Key
import compukter.concurrent.Tasks

fun main() {
    val capture = Keyboard.open(setOf(Key.W, Key.SPACE))
    try {
        repeat(60) {
            println(capture.snapshot().connected)
            Tasks.sleepTicks(10)
        }
    } finally {
        capture.close()
    }
}
```

## Connect the player

While the program runs, choose **Keyboard** on the Peripheral Configurator and click the computer. Watch for `true` in the output. **Escape** returns control to Minecraft.

Read a single snapshot per update. A quick tap can set both `wasPressed` and `wasReleased` even when the key is already up. Clear movement commands whenever `connected` is false.
