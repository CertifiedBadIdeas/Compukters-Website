---
layout: default
title: "Inspect types and parameters"
permalink: /IDE-SUPPORT/information/
---

# Inspect types and parameters

Place the caret inside `Redstone.right.set(15)`. Press {% include guide/keys.html chord="Ctrl+P" %} and compare the selected argument with the expected type.

## Inspect a result

Hover over `Redstone.left.get()` to see the return type. Assign it to a local variable and inspect the variable too. Both should report `Int`.

A value of type `Unit` means the call has no reading to use. Check whether you selected an output operation instead of an input.
