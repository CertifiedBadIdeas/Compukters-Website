---
layout: default
title: "Compile and start a process"
permalink: /API/process/
---

# Compile and start a process

Choose how the caller should behave while a second program runs.

## Start an executable

| Call | What the caller gets |
| --- | --- |
| `Process.run(path)` | An exit result after the child finishes |
| `Process.spawn(path, args)` | A process ID for background work |
| `Process.exec(path)` | A failure if replacement could not start |

When using `run`, inspect `ProcessResult.Exited.code` or the diagnostic from `ProcessResult.Failed`. With `spawn`, keep the ID for `Process.status(pid)`.

## Build first

Pass the source and destination paths to `Compiler.compile`. Launch only the output returned by `CompilationResult.Success`. A stale executable may still exist after a failed build. See the [complete launcher]({{ '/FILESYSTEM/launch/' | relative_url }}).
