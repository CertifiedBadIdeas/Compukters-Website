---
layout: default
title: "Fix a compilation error"
permalink: /IDE/problems/
---

# Fix a compilation error

Try deleting the import from a working redstone program. Build with {% include guide/keys.html chord="Ctrl+F9" %} and open **Problems**.

## Follow the first diagnostic

Select the first unresolved `Redstone` reference. Put the caret on the name and press {% include guide/keys.html chord="Alt+Enter" %}. Choose `compukter.redstone.Redstone` if offered.

## Verify the fix

Build again. Several errors may disappear together because the compiler can now resolve every use of the same name.

If there is no candidate for a device from another mod, check the project’s addon list. A typo or an API missing from this edition can also leave the list empty.
