---
layout: default
title: "Resolve missing symbols"
permalink: /IDE-SUPPORT/imports/
---

# Resolve missing symbols

Two classes can share the same short name. Check the package before accepting an import.

## Resolve one name

Put the caret on `TextDisplay` and use {% include guide/keys.html chord="Alt+Enter" %}. For a text screen, choose the declaration in `compukter.display`. The file should now contain this line above the functions.

```kotlin
import compukter.display.TextDisplay
```

## Check the remaining errors

Build again. If the class resolves but a method still fails, inspect the receiver type. Pixel drawing belongs to `GraphicalDisplay`.
