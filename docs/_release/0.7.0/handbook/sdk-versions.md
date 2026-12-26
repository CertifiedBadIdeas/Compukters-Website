---
layout: default
title: "Choose compatible addon versions"
permalink: /SDK/versions/
---

# Choose compatible addon versions

Compukters 0.7.0 ships SDK `0.9.0`. Use that exact version for the plugin and the API dependencies in the release archive.

## Check the archive

Open `sdk.properties` in the extracted SDK. Match it against the plugin version and the Minecraft target of the NeoForge adapter. An addon JAR has its own version, so its filename cannot tell you which Gradle plugin to apply.
