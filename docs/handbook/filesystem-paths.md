---
layout: default
title: "Guest paths and host storage"
permalink: /FILESYSTEM/paths/
---

# Guest paths and host storage

Start with `Path("/home/notes.txt")`. The leading slash refers to the in-game computer’s root. Every computer has its own files.

## Normalize before comparing

```kotlin
import compukter.filesystem.Path

fun main() {
    println(Path("/home/logs/../notes.txt").normalize())
}
```

The parent segment cancels `logs`. Both paths now refer to the same file. A path containing `..` can leave a chosen folder, so check the normalized destination before writing.

## Check existence

Use `FileSystem.statOrNull(path)` for an optional file. To inspect an existing file, read `FileSystem.stat(path).sizeBytes`. The size counts bytes, so a UTF-8 character may contribute more than one.
