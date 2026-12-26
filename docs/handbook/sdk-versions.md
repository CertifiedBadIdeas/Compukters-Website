---
layout: default
title: "Choose compatible addon versions"
permalink: /SDK/versions/
---

# Choose compatible addon versions

Nightly uses the `contract.patch` version format. The development line begins at `9.0`. Read `sdk.properties` to select the exact coordinates from the archive.

## Compare releases

A move from 9.0 to 9.1 preserves the public contract. A move to 10.0 calls for a review of the declarations and generated bindings. The 0.7.0 archive uses the older spelling `0.9.0`. Gradle treats those coordinates separately.
