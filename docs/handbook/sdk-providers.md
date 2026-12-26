---
layout: default
title: "Expose a peripheral"
permalink: /SDK/providers/
---

# Expose a peripheral

A multiblock machine can expose several faces while keeping one logical device. Resolve each contact to a controller position and port key.

## Register the provider

This registration fragment assumes your addon supplies `createExampleHost` and `resolveExampleMultiblock`.

```kotlin
CompuktersAddonRegistry.register(
    ExampleAddonContract.guestApi(MyAddon::class.java),
    CompuktersAddonHostFactory { computer -> createExampleHost(computer) },
    CompuktersPeripheralProvider { contact ->
        resolveExampleMultiblock(contact)?.let { device ->
            CompuktersPeripheralDevice(device.controllerPosition, device.portKey)
        }
    },
)
```

## Decide what counts as one device

Use the same controller and port key for faces that lead to the same controls. Give independent ports distinct keys. A contact outside the machine should resolve to no device.

If the controller is replaced, invalidate existing handles so an old program cannot silently acquire the new machine.
