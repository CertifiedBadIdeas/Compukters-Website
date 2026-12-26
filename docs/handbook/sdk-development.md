---
layout: default
title: "Run an addon in development"
permalink: /SDK/development/
---

# Run an addon in development

Build the addon against an unpacked SDK before trying to load it in game. Point Gradle at the directory containing `sdk.properties`.

```shell
./gradlew build -PcompuktersSdkDirectory=/path/to/unpacked-sdk
```

## Load the addon

In a standalone Compukters source checkout, the `addons/dev` build combines first-party integrations. Choose `runClient` there for an interactive session or `runServer` for a dedicated server.

For a separate addon project, use its configured NeoForge development instance with the matching Compukters mod. Check the addon ID in the project manifest and try a single read from its Guest API.
