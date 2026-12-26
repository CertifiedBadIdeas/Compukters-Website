---
layout: default
title: Optional addons
description: Choose a speedometer, a kinetic battery or both and get the project files for your setup.
section: players
permalink: /ADDONS/
devices:
  - block: Speedometer
    url: /CREATE/
    name: shaft
    action: Shaft speed in RPM.
    addon: create
    provider: create.kinetics.Speedometer
    read: speed()
  - block: Kinetic Battery
    url: /CONNECTED/
    name: starter
    action: Stored charge.
    addon: connected
    provider: connected.battery.KineticBattery
    read: state().charge
---

# Optional addons

A speedometer and a kinetic battery can share a shaft. Each needs its own integration. Install the mods and matching Compukters addons on both the Minecraft 1.21.1 server and client.

## Choose your devices

[Bind each block]({{ '/PERIPHERALS/binding/' | relative_url }}) to the computer using the names below. For a new project, copy both files. In an existing project, merge the addon IDs into your `addons` list.

{% assign meter = page.devices | where: "addon", "create" %}
{% assign battery = page.devices | where: "addon", "connected" %}
{% capture both %}{% include guide/project.html devices=page.devices %}{% endcapture %}
{% capture speed %}{% include guide/project.html devices=meter %}{% endcapture %}
{% capture charge %}{% include guide/project.html devices=battery %}{% endcapture %}
<div class="guide-variants" role="group" aria-label="Device picker">
  {% include guide/variant.html id="both" title="Both devices" body=both %}
  {% include guide/variant.html id="speedometer" title="Speedometer" body=speed %}
  {% include guide/variant.html id="battery" title="Battery" body=charge %}
</div>

## Check the readings

Run the program. It prints one line per device in the order shown above. Stop the shaft and run it again to see the speed drop to zero. Reading the battery leaves its discharge setting unchanged.

If an import is unresolved, check `compukter.toml` and the installed addon. If the program starts but cannot find a block, compare its binding name with the string inside `named(...)`.
