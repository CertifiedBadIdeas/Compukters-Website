---
layout: default
title: "Declare a Guest service"
permalink: /SDK/contract/
---

# Declare a Guest service

Expose a temperature reading without exposing Minecraft objects to the program. Create the contract under `src/contract/kotlin` in your addon’s namespace.

## Declare the operation

```kotlin
// src/contract/kotlin/example/sensors/Sensors.kt
package example.sensors

import ru.lazyhat.compukters.api.contracts.GuestCall
import ru.lazyhat.compukters.api.contracts.GuestService

@GuestService
interface Sensors {
    @GuestCall
    fun temperature(): Float
}
```

`@GuestService` gives the program one service. `@GuestCall` describes a server operation whose result is a `Float`. Keep its implementation on the host.

## Generate the binding

Run `./gradlew assembleCompuktersAddon`. The method name and service name produce the handler name `sensorsTemperature`. Use that handler when you [register the host]({{ '/SDK/host/' | relative_url }}).

Use `@GuestWait` for an operation that waits for a future event. For devices discovered by name or side, declare a `@GuestDevice` instead.
