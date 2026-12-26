---
layout: default
title: "Load an addon API"
permalink: /API/addons/
---

# Load an addon API

An unresolved addon import can mean that the project and computer have different sets of APIs.

## Check the manifest

For a project reading a shaft, enable the Create integration in `compukter.toml`.

```toml
format = 3
name = "shaft"
addons = ["create"]
```

## Check the target

Install the matching Create and Compukters integration mods on the game instance. Rebuild and deploy. If the compiler accepts the import but the computer rejects the executable, compare the installed contract with the one used during compilation.

Built-in APIs such as redstone need no entry in `addons`.
