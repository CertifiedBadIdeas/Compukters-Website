---
layout: default
title: "Networks"
permalink: /NETWORKS/
radio_station:
  - command: net radio on 17
  - command: net name station
radio_client:
  - command: net radio on 17
  - command: net discover wlan0
  - command: ping wlan0 station
wired_station:
  - command: net name station
  - command: ifconfig eth0
wired_client:
  - command: ifconfig eth0
  - command: net discover eth0
  - command: ping eth0 station
---

# Networks

Connect two computers and measure how long a reply takes. Use **A** as the destination and **B** to send the first ping. To control a display or motor, use [peripheral binding]({{ '/PERIPHERALS/' | relative_url }}).

## Connect two computers

{% capture radio %}
{% include guide/link.html mode="radio" a="A · station" caption="Tune both computers to radio channel `17`. A channel is shared by everyone in range." %}

Place the computers a few blocks apart in the same dimension. For this example, disconnect the first Ethernet cable on both computers so later programs use radio by default.

{% include guide/terminal.html lines=page.radio_station title="A · Receiver" %}
{% include guide/terminal.html lines=page.radio_client title="B · Sender" %}

If `station` is missing, run `net radio` on both ends. Check the channel and [signal strength]({{ '/NETWORKS/radio/' | relative_url }}).
{% endcapture %}
{% capture cable %}
{% include guide/link.html mode="cable" a="A · station" caption="Rear view. Use the right jack (`eth0`) on each computer." %}

Place the computers one block apart. Right-click A’s right jack with a prepared 2 m patch cable, then B’s right jack with an empty main hand. Look for green lights at both ends.

{% include guide/terminal.html lines=page.wired_station title="A · Receiver" %}
{% include guide/terminal.html lines=page.wired_client title="B · Sender" %}

If `ifconfig eth0` shows no link, [check the plugs]({{ '/NETWORKS/cables/' | relative_url }}). If the link is up but there is no address, check the [network service]({{ '/NETWORKS/service/' | relative_url }}).
{% endcapture %}

<div class="guide-variants" role="group" aria-label="Connection method">
  {% include guide/variant.html id="radio" title="Radio" body=radio %}
  {% include guide/variant.html id="ethernet" title="Ethernet" body=cable %}
</div>

## Check the connection

{% include guide/note.html kind="result" title="Look at computer B" body="Discovery should list `station`. A successful ping reports a round trip in ticks. The exact number depends on the link." %}

If discovery works but ping fails, [check the route and address]({{ '/NETWORKS/diagnostics/' | relative_url }}).

## Send data

Keep both computers running. [Send a message]({{ '/NETWORKS/messages/' | relative_url }}) from B to a Kotlin program on A.
