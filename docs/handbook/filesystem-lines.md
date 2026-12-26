---
layout: default
title: "Read text line by line"
permalink: /FILESYSTEM/lines/
---

# Read text line by line

Create `/home/log.txt` with a few lines starting with `INFO` and `ERROR`. The following program prints up to ten errors.

## Stop reading early

```kotlin
import compukter.filesystem.FileSystem
import compukter.filesystem.toPath
import compukter.io.path.useLines
import kotlin.sequences.filter
import kotlin.sequences.take
import kotlin.sequences.toList

fun main() {
    val log = "/home/log.txt".toPath()
    val firstMatches = log.useLines(maximumLineBytes = 4096) { lines ->
        lines.filter { it.startsWith("ERROR") }.take(10).toList()
    }
    for (line in firstMatches) println(line)
}
```

## Keep the results

The sequence reads from the open file. Collect the matching strings inside `useLines` so you can print them after it closes.

For a short configuration file, `FileSystem.readLines(path)` returns the complete list. The default limit is 65,536 bytes.
