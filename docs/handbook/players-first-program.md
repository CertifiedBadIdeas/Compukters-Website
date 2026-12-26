---
layout: default
title: "Run your first Kotlin program"
permalink: /PLAYERS/first-program/
---

# Run your first Kotlin program

Start with a computer that shows the `>` prompt. You can run this program without installing any addons.

## Create the project

Press **Ctrl+I** in the terminal. Choose **Create**, type `hello` and confirm. The IDE opens `src/main.kt`. Replace its contents with this program.

```kotlin
fun main() {
    println("Hello from Compukters!")
}
```

## Run it

Click the triangular **Run** button. The IDE saves the source, builds the project and deploys the executable to `/home/hello`. Confirm the replacement only if you intend to overwrite the previous executable.

Open **Terminal**. You should see `Hello from Compukters!`. Type `hello` at the prompt to run the installed copy again.

## If nothing appears

Check **Problems** for compilation errors. If the IDE has no target, close it and reopen it from the computer's terminal. After editing a greeting, use **Run** again to replace the installed copy.
