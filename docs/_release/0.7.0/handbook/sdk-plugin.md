---
layout: default
title: "Configure the Gradle plugin"
permalink: /SDK/plugin/
---

# Configure the Gradle plugin

Use the template’s `gradle/compukters-sdk.settings.gradle.kts` to resolve the plugin. With a local SDK, check that its `repository/` is available during plugin and dependency resolution.

## Register the addon

Keep the project’s NeoForge configuration. Add the following declarations to `build.gradle.kts`, substituting your addon ID for `example`.

```kotlin
// build.gradle.kts
plugins {
    kotlin("jvm") version "2.4.10"
    id("ru.lazyhat.compukters.addon") version "0.9.0"
    // Apply and configure Loom/NeoForge as usual for the target mod.
}

compuktersAddon {
    register("example")
}
```

## Check the build

Run `./gradlew assembleCompuktersAddon`. If Gradle cannot find the plugin, compare the version in the plugins block with `sdk.properties` in the selected archive before changing any code.
