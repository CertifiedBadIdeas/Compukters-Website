---
layout: default
title: API reference
description: Browse the generated Kotlin API for Compukters core and independent addons.
section: developers
permalink: /API/
---

# API reference

To read a redstone signal, find the receiver first. The package is `compukter.redstone`, the device is `Redstone` and the input is a side of the computer.

## Read a signature in context

```kotlin
import compukter.redstone.Redstone

fun main() {
    val level: Int = Redstone.left.get()
    println(level)
}
```

Connect a lever on the left. Run once with the lever off and once with it on. The expected values are 0 and 15. The empty parentheses mean that `get` needs no arguments. Its return type tells you that the reading is a number.

## Find a declaration

Use the generated reference for package names, overloads and return types. Check the version label before copying a signature into an older project.

| Reference | Guides |
| --- | --- |
| [Compukters Core]({{ '/guest-api/guest/' | relative_url }}) | [Programming]({{ '/PROGRAMMING/' | relative_url }}), [redstone]({{ '/REDSTONE/' | relative_url }}), [displays]({{ '/DISPLAY/' | relative_url }}) |
| [Create]({{ '/guest-api/create/' | relative_url }}) | [Create addon]({{ '/CREATE/' | relative_url }}) |
| [Sable]({{ '/guest-api/sable/' | relative_url }}) | [Sable addon]({{ '/SABLE/' | relative_url }}) |
| [Propulsion]({{ '/guest-api/propulsion/' | relative_url }}) | [Propulsion addon]({{ '/PROPULSION/' | relative_url }}) |

[Open the complete generated reference]({{ '/guest-api/' | relative_url }}).
