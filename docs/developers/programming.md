---
layout: default
title: Programming guide
description: Build Guest Kotlin projects, run programs, and use bounded cooperative waits.
section: developers
permalink: /PROGRAMMING/
expected: |-
  1
  2
  3
  Done
delay:
  - name: ticks
    body: "Minimum number of server ticks to wait. Zero resumes no earlier than the next tick."
---

# Programming guide

Build a timer that prints three numbers and gives the computer time to run other tasks between updates.

## Write the timer

{% capture program %}
```kotlin
import compukter.concurrent.Tasks

fun main() {
    for (second in 1..3) {
        println(second)
        Tasks.sleepTicks(20)
    }
    println("Done")
}
```
{% endcapture %}
{% include guide/example.html source=program output=page.expected %}

## Run it twice

Save as `timer.kt` in the [terminal editor]({{ '/COMPUTER/editor/' | relative_url }}). Run `kotlinc timer.kt` and then `timer`. The numbers should appear roughly one second apart at 20 server ticks per second.

Change the delay to 10 and compile again. The next run should finish in half as many ticks. If it still behaves like the first run, check that compilation succeeded.

## Choose a wait

{% include guide/function.html signature="Tasks.sleepTicks(ticks: Int): Unit" params=page.delay returns="Resumes the current task after the delay. Other ready tasks can run in the meantime." failure="A negative delay throws `IllegalArgumentException`." %}

For a periodic reading, sleep between samples. If the next action depends on a signal, use a [redstone wait]({{ '/REDSTONE/' | relative_url }}) so the program wakes when the input changes.

See [two tasks sharing a computer]({{ '/KOTLIN-SUPPORT/tasks/#cooperative-guest-tasks' | relative_url }}) to step through a wait.
