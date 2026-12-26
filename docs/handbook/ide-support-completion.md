---
layout: default
title: "Complete a Kotlin expression"
permalink: /IDE-SUPPORT/completion/
---

# Complete a Kotlin expression

Add `import compukter.redstone.Redstone` at the top of a file. Inside `main`, type `Redstone.left.` and press {% include guide/keys.html chord="Ctrl+Space" %}.

## Choose a member

Select `get` to read a signal immediately. Choose `await` when the next step depends on a change. For an overloaded function, check the parameter types before accepting a suggestion.

```kotlin
val level = Redstone.left.get()
println(level)
```

## Diagnose an empty list

Check that the receiver resolves. An unfinished expression earlier in the file can prevent type inference. For live device names, open the IDE from a computer with a named device attached.
