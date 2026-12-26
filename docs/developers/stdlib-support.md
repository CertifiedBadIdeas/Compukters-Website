---
layout: default
title: Guest standard library
section: developers
permalink: /STDLIB-SUPPORT/
---

# Guest standard library

<a id="guest-standard-library-support"></a>

The Compukters standard library is built from scratch for the Guest VM. Many names follow Kotlin conventions. The library also brings vectors, rotations and reproducible random numbers directly into your programs.

<a id="api-groups"></a>

## What are you building?

<div class="feature-grid audience-cards">
  <a class="feature-card" href="{{ '/STDLIB-SUPPORT/io/' | relative_url }}"><h2>Console input and output</h2><p>Prompt for a device name and print the selection.</p></a>
  <a id="core-and-text" class="feature-card" href="{{ '/STDLIB-SUPPORT/core-text/' | relative_url }}"><h2>Text and numbers</h2><p>Split a line into fields and turn a reading into a number.</p></a>
  <a id="arrays-and-ranges" class="feature-card" href="{{ '/STDLIB-SUPPORT/arrays-ranges/' | relative_url }}"><h2>Arrays and ranges</h2><p>Store samples in a buffer and visit every other slot.</p></a>
  <a id="collections-and-io" class="feature-card" href="{{ '/STDLIB-SUPPORT/collections/' | relative_url }}"><h2>Collections</h2><p>Discard invalid readings and find the first one above a threshold.</p></a>
  <a class="feature-card" href="{{ '/STDLIB-SUPPORT/math/' | relative_url }}"><h2>Math and geometry</h2><p>Rotate a direction in 3D and round screen coordinates.</p></a>
  <a class="feature-card" href="{{ '/STDLIB-SUPPORT/random/' | relative_url }}"><h2>Random numbers</h2><p>Roll dice and replay the same sequence with a seed.</p></a>
</div>

<a id="status-legend"></a><a id="maintenance"></a><a id="status-and-evidence"></a>

## Looking for a specific function?

Each guide starts with a program you can copy. Expand a topic under **Library reference** for overloads, examples and edge cases. Use the [API reference]({{ '/guest-api/' | relative_url }}) for declarations by package or [Guest Kotlin]({{ '/KOTLIN-SUPPORT/' | relative_url }}) for language rules.
