---
layout: default
title: "Message delivery and timeouts"
permalink: /NETWORKS/delivery/
---

# Message delivery and timeouts

Give the receiver a unique computer name. Address its channel with `Messages.send("station/door", "open")`. This avoids opening a different door that happens to use the same channel name.

## Bound the wait

On the receiver, `door.receive(100)` returns `null` if no message arrives before the timeout. Check `isText` before calling `text()`. A payload can hold up to 4050 bytes, including UTF-8 encoding.

## Decide whether to retry

A successful send means the remote service queued the message. To check the actual outcome, [ask for a reply]({{ '/NETWORKS/replies/' | relative_url }}). After 128 link ticks the sender may report an unknown outcome. Repeating `open` is safer than repeating `toggle` because the first command might already have run.
