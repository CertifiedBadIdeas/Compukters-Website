---
layout: default
title: "Programming"
permalink: /DEVELOPERS/
expected: |-
  0
  15
  0
output_args:
  - name: level
    body: "Signal strength from 0 to 15. Zero turns the lamp off."
  - name: power
    body: "Defaults to `Redstone.Power.WEAK`. Select `Redstone.Power.DIRECT` for direct power."
---

# Programming

Connect a lever on the left of the computer and a redstone lamp on the right. This program mirrors the lever without constantly polling the input.

## Read and write a signal

Start with the lever off. Run this program, flip the lever on, then turn it off again.

{% capture program %}
```kotlin
import compukter.redstone.Redstone

fun main() {
    var level = Redstone.left.get()
    while (true) {
        Redstone.right.set(level)
        println(level)
        level = Redstone.left.await()
    }
}
```
{% endcapture %}
{% include guide/example.html source=program output=page.expected %}

## Observe the result

The middle line corresponds to the lit lamp. Each change adds one more reading to the terminal. If the wrong side responds, check which way the computer faces. Left and right rotate with the block.

## Why the loop waits

`get()` reads the initial level immediately. After each update, `await()` pauses the current task until the input changes and returns the new level. Press {% include guide/keys.html chord="Ctrl+C" %} in the terminal to stop the program.

{% include guide/function.html signature="RedstoneSide.set(level: Int, power: Redstone.Power = Redstone.Power.WEAK): Unit" params=page.output_args returns="Updates the chosen output. Read an input with `get()` to obtain a level." %}

See [redstone levels]({{ '/REDSTONE/' | relative_url }}) for other wait conditions and [Guest tasks]({{ '/KOTLIN-SUPPORT/tasks/' | relative_url }}) for concurrent work.
