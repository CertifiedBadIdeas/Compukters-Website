---
layout: default
title: "Play a sound"
permalink: /API/sound/
---

# Play a sound

Use a single beep when a machine finishes a batch. For a program with `Sound` in scope, use this expression to check whether the server accepted the sound.

```kotlin
val accepted = Sound.beep(12, volume = 50)
println(accepted)
```

## Choose pitch and volume

Pitch 12 is neutral. Choose a note between 0 and 24 and a volume between 1 and 100. A rejected sound is discarded. Leave at least four ticks between requests from one computer.
