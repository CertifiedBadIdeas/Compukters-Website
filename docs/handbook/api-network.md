---
layout: default
title: "Send and receive messages"
permalink: /API/network/
---

# Send and receive messages

Open a named channel on the receiving computer before you start the sender. Think of the computer name as the destination and the channel as the program inside it.

## Choose an address

| Address | Destination |
| --- | --- |
| `door` | A unique service on the local link |
| `station/door` | The door service on the computer named station |

## Receive a payload

Use `Messages.open("door")` to acquire a channel. `receive()` waits for data. `receive(100)` limits the wait. Read `text()` only when `isText` is true and close the channel when finished.

Try the [two programs]({{ '/NETWORKS/messages/' | relative_url }}) and check the [delivery guarantees]({{ '/NETWORKS/delivery/' | relative_url }}) for your edition.
