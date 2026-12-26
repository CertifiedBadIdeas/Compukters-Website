---
layout: default
title: "Organize project files"
permalink: /IDE/files/
project:
  - name: p1
    open: true
    children:
      - name: compukter.toml
        note: "Declares the project name and the addon APIs used by the compiler."
      - name: src
        open: true
        children:
          - name: main.kt
            note: "Define the project's single `main` function here."
          - name: automation
            open: true
            children:
              - name: control.kt
                note: "Move reusable functions here. The IDE compiles this file together with `main.kt`."
---

# Organize project files

Create a project named `p1`. In its `src` folder, add the folder `automation` and a file named `control.kt`.

{% include guide/tree.html items=page.project %}

## Choose the APIs

Open `compukter.toml` in the project root. For a project using Sable and Propulsion together, use this manifest.

```toml
format = 3
name = "p1"
addons = ["sable", "propulsion"]
```

Keep only the addons the program actually imports. Install the matching mods on the game instance too.

## Check the project

Save the files and press {% include guide/keys.html chord="Ctrl+F9" %}. Resolve any missing imports in **Problems** before deploying. The IDE builds the project as a unit.
