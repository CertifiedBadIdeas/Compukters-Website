---
layout: default
title: "Use a remote terminal"
permalink: /NETWORKS/remote/
station:
  - command: net name station
  - command: remote serve
client:
  - command: remote station
---

# Use a remote terminal

Run a command on A from the terminal of B. Connect both computers with a private cable.

{% include guide/note.html kind="warning" title="Approve only a trusted computer" body="The session sends data in plain text. Approval gives the other computer access to your Guest files and commands." %}

## Approve one session

{% include guide/terminal.html lines=page.station title="A · Destination" %}
{% include guide/terminal.html lines=page.client title="B · Client" %}

Compare the number and client address on both screens. Type `yes` on A only for the expected request.

## Check where commands run

At `remote>`, type `cat /etc/hostname`. Expect `station`. Use `put` to copy to the station and `get` to copy back. Choose unused destination names.

The server stops after the session. Press {% include guide/keys.html chord="Ctrl+C" %} on the serving computer to stop access immediately.
