---
layout: default
title: "Open a Guest project in IntelliJ IDEA"
permalink: /IDE-SUPPORT/intellij/
---

# Open a Guest project in IntelliJ IDEA

The Guest adapter lives in `tools/intellij-guest-platform`. Use it when you want to inspect a Guest project from IntelliJ IDEA.

## Check the project type

Import the addon Gradle project in IntelliJ IDEA 2026.1.5.1 with the adapter installed. Check that the **Compukters Guest** configuration resolves `compukter:core`. For addon code, keep the contract under `src/contract/kotlin`.

## Check a declaration

Navigate from a platform call to its declaration. If imports still resolve against the JVM library, check the selected platform and enabled addons. Build with the Guest compiler before deploying to a computer.
