---
layout: default
title: Create logistics
description: Read Stock Ticker inventory and request packages from Guest Kotlin.
permalink: /CREATE-LOGISTICS/
section: players
devices:
  - block: Stock Ticker
    name: warehouse
    action: "Check iron stocks and request a shipment."
---

# Create logistics

Enable `create`. Connect the Stock Ticker to a storage network and prepare a package destination called `workshop`.

{% include guide/bindings.html devices=page.devices %}

## Find an item and request it

{% include guide/note.html kind="warning" title="This places a real order" body="Each run can request another 16 iron ingots for `workshop`." %}

```kotlin
import create.logistics.StockTicker

fun main() {
    val ticker = StockTicker.named("warehouse")
    val stock = ticker.snapshot()
    val index = stock.findItem("minecraft:iron_ingot", 0)
    if (index >= 0) {
        println("Available: ${stock.count(index)}")
        println("Accepted: ${stock.request(index, 16, "workshop")}")
    }
    stock.close()
}
```

## Interpret the response

An empty terminal means the snapshot had no matching entry. A positive response means the request was accepted. Check the actual delivery at the workshop before sending another order.

Keep the index paired with the snapshot you searched. Close that snapshot before taking another one to check updated inventory.
