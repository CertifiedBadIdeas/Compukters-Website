---
layout: default
title: "Create and run an IDE project"
permalink: /IDE/
session:
  - command: counter
    output: |-
      1
      2
      3
---

# Create and run an IDE project

Open the terminal on the computer you want to use, then press {% include guide/keys.html chord="Ctrl+I" %}. This attaches the IDE to that computer. The project lives on the client and can be reopened after leaving the world.

## Create a project

Choose **Create**, name the project `counter` and open `src/main.kt`.

```kotlin
fun main() {
    for (number in 1..3) println(number)
}
```

## Run it

Press {% include guide/keys.html chord="Ctrl+F9" %} to build. If the **Problems** panel is clear, choose **Run** and check **Terminal** for three numbers. Confirm replacement only if the previous executable can be overwritten.

Type `counter` at the prompt to run the installed copy again.

{% include guide/terminal.html lines=page.session %}

## Reopen the source

Choose **Open** to return to the local project. Choose **Clone** to start from an existing Git repository. The files are under `compukters/ide/projects` in the game directory. The computer only needs the deployed executable to run it.
