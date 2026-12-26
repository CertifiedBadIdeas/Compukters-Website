---
layout: default
title: "Resume or restart a computer"
permalink: /COMPUTER/restart/
---

# Resume or restart a computer

Unloading a chunk saves the running program. When you return, a timer continues from its remaining ticks. Closing the terminal alone leaves the computer running.

## Choose what to keep

| Goal | Action |
| --- | --- |
| Continue editing unsaved text | Load the computer again and reopen its terminal |
| Stop the foreground program | Press {% include guide/keys.html chord="Ctrl+C" %} |
| Start from `/boot/init` | Save your work and ask an operator to run `/compukters reboot x y z` |

## Recover a computer

Replace `x y z` with the loaded block’s coordinates. A reboot keeps saved files and loses unsaved edits. A damaged execution snapshot can also cause a fresh boot.

If a computer predates a bundled tool, back up your files before using `/compukters system-update x y z`. This operator command updates the system files. Check your programs under `/home` after the update.
