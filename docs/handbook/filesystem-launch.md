---
layout: default
title: "Build and launch a program"
permalink: /FILESYSTEM/launch/
launch:
  - title: Compile
    icon: file
    body: "Build `demo.kt` and check for compilation errors."
  - title: Start a child
    icon: program
    body: "`Process.run` starts the executable and waits for it to finish."
  - title: Resume
    icon: terminal
    body: "The caller reads the child’s exit code or diagnostic."
---

# Build and launch a program

Create `/home/demo.kt` with a `main` that prints a greeting. Use a second program to compile that source and run the resulting file.

{% include guide/flow.html items=page.launch %}

## Handle both results

```kotlin
import compukter.compiler.CompilationResult
import compukter.compiler.Compiler
import compukter.filesystem.toPath
import compukter.process.Process
import compukter.process.ProcessResult

fun main() {
    when (val compilation = Compiler.compile("/home/./demo.kt".toPath(), "/home/tmp/../demo".toPath())) {
        is CompilationResult.Success -> when (val process = Process.run(compilation.output)) {
            is ProcessResult.Exited -> println("exit: ${process.code}")
            is ProcessResult.Failed -> println(process.diagnostic)
        }
        is CompilationResult.Failed -> println(compilation.diagnostics)
    }
}
```

A syntax error goes through `CompilationResult.Failed`. A program that builds successfully can still fail at runtime, so check the process result separately.

## Replace the current program

Use `Process.exec` when the caller has no more work to do. The line after the call only runs if the replacement fails.

```kotlin
fun main() {
    val failure = Process.exec("/bin/shell".toPath())
    println("shell could not start: ${failure.diagnostic}")
}
```
