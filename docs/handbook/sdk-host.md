---
layout: default
title: "Register the host implementation"
permalink: /SDK/host/
---

# Register the host implementation

Start with the [sensor contract]({{ '/SDK/contract/' | relative_url }}). The generated handler connects a Guest method to a reading taken in the Minecraft world.

## Register the implementation

Place this fragment in addon initialization. Replace `MyAddon` and `readTemperature` with your mod class and measurement function.

```kotlin
CompuktersAddonRegistry.register(ExampleAddonContract.guestApi(MyAddon::class.java)) { computer ->
    ExampleAddonContract.host(
        object : ExampleCapabilityHandler {
            override fun sensorsTemperature(): AddonCallResult<Float> =
                addonCompleted(readTemperature(computer.level, computer.position))
        },
    )
}
```

## Verify the mapping

Check that `sensorsTemperature` returns `AddonCallResult<Float>`. Read from the calling computer’s level and position. Two computers in different locations should each report their own measurement.
