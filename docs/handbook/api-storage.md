---
layout: default
title: "Filesystem operations"
permalink: /API/storage/
---

# Filesystem operations

Choose an operation based on how you will use the contents.

## Read a file

| Contents | Call |
| --- | --- |
| Short UTF-8 text | `FileSystem.readText(path)` |
| Small binary file | `FileSystem.readBytes(path)` |
| List of text lines | `FileSystem.readLines(path)` |
| Large log | `FileSystem.useLines(path) { ... }` |

For malformed UTF-8, inspect the original bytes before treating the file as text.

## Replace a file

Use `FileSystem.writeText` or `writeBytes` for a complete replacement. For a [streaming write]({{ '/FILESYSTEM/streams/' | relative_url }}), call `commit()` when all chunks are ready. Closing an unfinished stream discards the draft.
