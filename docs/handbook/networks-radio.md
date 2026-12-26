---
layout: default
title: "Connect by radio"
permalink: /NETWORKS/radio/
commands:
  - command: net radio
  - command: ping wlan0 station
  - command: net radio
---

# Connect by radio

On both computers run `net radio on 17`. The shared `netd` service manages the radio. Choose two machines in the same dimension, a few blocks apart. Disconnect the first Ethernet cable so default commands use the radio.

## Check the channel

Run `net name station` on A. Check reception on B before and after the ping.

{% include guide/terminal.html lines=page.commands title="B · Sender" %}

Both radios should show channel 17. Compare **Last RX** after the ping. If the reply disappears, move the machines closer and check for solid blocks between them. Open-air range is 64 blocks.

## End the session

`net radio off` switches off the radio. After a reload, tune both ends again.

{% include guide/note.html kind="warning" title="Shared channel" body="Other computers in range can join the same channel. Use a separate cable for private traffic." %}
