---
layout: default
title: "Read and write a file"
permalink: /FILESYSTEM/
---

# Read and write a file

Use a disposable file for this example. The program creates `/home/notes` and replaces `hello.txt` inside that directory.

## Write a greeting

```kotlin
import compukter.filesystem.Path
import compukter.filesystem.FileSystem

fun main() {
    val directory = Path("/home/notes")
    FileSystem.createDirectories(directory)
    val note = directory.resolve("hello.txt")
    FileSystem.writeText(note, "Hello, 世界!\n")
    println(FileSystem.readText(note))
    println(FileSystem.stat(note).sizeBytes)
    for (entry in FileSystem.list(directory)) println(entry.name)
}
```

## Read it from the shell

Run `cat /home/notes/hello.txt` after the program exits. The greeting should still be there. `sizeBytes` counts UTF-8 bytes, so it can exceed the number of characters on screen.

## Change the path

Replace `directory.resolve("hello.txt")` with `directory.resolve("second.txt")` and run again. The directory listing should now include both files.
