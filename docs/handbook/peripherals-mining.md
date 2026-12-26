---
layout: default
title: "Choose which drops to keep"
permalink: /PERIPHERALS/mining/
---

# Choose which drops to keep

Prepare two disposable blocks, one in front of the drone and one above. Equip the arm for mining. This example breaks both blocks.

## Leave common drops behind

```kotlin
import compukter.drone.*
import compukter.peripheral.Side

fun main() {
    val arm = Manipulator.current
    val policy = CollectPolicy.register(
        exclude = setOf("minecraft:dirt", "minecraft:cobblestone")
    )
    try {
        arm.select(1)
        val miner = arm.withCollectPolicy(policy)
        miner.mine(Side.front).getOrThrow()
        arm.mine(Side.top, policy).getOrThrow()
    } finally {
        arm.release()
        policy.close()
    }
}
```

## Check the inventory

Dirt and cobblestone stay in the world. The filter controls collection after mining. It cannot protect the block from being broken.

To keep only selected resources, use `include = setOf("#c:ores", "#c:gems")`. Inspect the target first if the program should skip certain blocks entirely.
