---
layout: default
title: "Find and rename a symbol"
permalink: /IDE-SUPPORT/rename/
---

# Find and rename a symbol

Give a helper a clearer name without touching unrelated variables with the same spelling.

## Preview the scope

Put the caret on the declaration and press {% include guide/keys.html chord="Alt+F7" %}. Check the files that use it. Press {% include guide/keys.html chord="Shift+F6" %} and enter the new name.

## Check the result

Rebuild the project. Leave the entry point named `main`. A device name inside quotes is a world binding, so changing a Kotlin variable does not rename the device.
