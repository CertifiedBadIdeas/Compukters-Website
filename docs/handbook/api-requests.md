---
layout: default
title: "Confirm a LAN command"
permalink: /API/requests/
---

# Confirm a LAN command

Choose the confirmation your application needs. A door controller can receive a command before it changes the redstone signal.

## Check the right event

| Operation | A successful return tells you |
| --- | --- |
| `Messages.send` | The destination service queued the message |
| `Messages.request` | The receiving program returned a reply |
| `message.reply` | The receiver submitted its answer to the request |

On the receiver check `message.isRequest` before replying. Validate the payload before acting. A message sent with `send` has no waiting requester.

## Recover from a timeout

A missing reply leaves the result uncertain. Read the device state before repeating an operation that might run twice. See the [door controller]({{ '/NETWORKS/replies/' | relative_url }}) for both programs.
