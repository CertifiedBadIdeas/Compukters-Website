---
layout: default
title: "Build an addon"
permalink: /ADDON-DEVELOPMENT/
---

# Build an addon

Start with the [addon template](https://github.com/CertifiedBadIdeas/Compukers-addon-template). Its greeting service shows how a call travels from a Guest program to Minecraft. Use JDK 25 for Gradle. The Minecraft 1.21.1 addon targets Java 21.

## Build the sample

Choose the 0.7.0 release archive and use SDK `0.9.0`. The template checks the downloaded archive against the published checksum.

```shell
./gradlew build
```

Look for the addon JAR under `build/libs`. Install it alongside the matching Compukters mod and open the sample IDE project. Run the greeting before changing the API.

## Add a measurement

Start with a [temperature contract]({{ '/SDK/contract/' | relative_url }}). The Guest declaration describes what a program can call. The [host implementation]({{ '/SDK/host/' | relative_url }}) reads the world and returns the result. Keep both in the addon project.
