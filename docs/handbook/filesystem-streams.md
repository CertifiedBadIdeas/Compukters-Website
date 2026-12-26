---
layout: default
title: "Stream binary data"
permalink: /FILESYSTEM/streams/
---

# Stream binary data

Copy `/home/source.bin` to `/home/copy.bin` without converting the bytes to text. Choose a disposable destination because a successful commit replaces it.

## Copy one block at a time

```kotlin
import compukter.filesystem.Path
import compukter.filesystem.FileSystem
import compukter.io.use

fun main() {
    FileSystem.openRead(Path("/home/source.bin")).use { reader ->
        FileSystem.openWrite(Path("/home/copy.bin")).use { writer ->
            while (true) {
                val bytes = reader.read()
                if (bytes.size == 0) break
                writer.write(bytes)
            }
            writer.commit()
        }
    }
}
```

## Publish the copy

`writer.commit()` makes the complete copy visible. Closing an unfinished writer discards the draft. If another program has changed the destination, the commit can fail with `BUSY`. Check the new contents before opening another writer.
