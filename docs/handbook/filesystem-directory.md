---
layout: default
title: "Inspect a directory"
permalink: /FILESYSTEM/directory/
---

# Inspect a directory

To see what is installed on a computer, list its home directory.

```kotlin
import compukter.filesystem.FileSystem
import compukter.filesystem.Path

fun main() {
    for (entry in FileSystem.list(Path("/home"))) {
        println(entry.name)
    }
}
```

## Refresh the listing

The result describes one moment. Run the program again after creating a file. If another process removed an entry in the meantime, opening it can still fail.

For a large directory, use `FileSystem.openDirectory(path)` and read entries one at a time. Close the reader when finished.
