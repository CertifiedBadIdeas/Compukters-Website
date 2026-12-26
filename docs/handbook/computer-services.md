---
layout: default
title: "Run a program in the background"
permalink: /COMPUTER/services/
startup:
  - title: Shell
    icon: terminal
    body: "The `service` command asks the system to start `telemetry`."
  - title: Init
    icon: service
    body: "`/boot/init` reads the service definition and starts the program."
  - title: Worker
    icon: program
    body: "The program writes to its log while you keep using the shell."
registration:
  - command: service add telemetry /home/telemetry
    output: telemetry stopped no -
  - command: service enable --now telemetry
    output: telemetry running yes 5
inspection:
  - command: service status telemetry
    output: |-
      telemetry running yes 5
      restarts 0
  - command: service logs telemetry
    output: station online
shutdown:
  - command: service disable --now telemetry
    output: telemetry stopped no -
---

# Run a program in the background

Create a project called `telemetry`. This small service records a startup message and waits for a stop request.

```kotlin
import compukter.concurrent.Tasks
import compukter.process.Process

fun main() {
    println("station online")
    while (!Process.isStopping) {
        Tasks.sleepTicks(1)
    }
}
```

Build and deploy it to `/home/telemetry`. Leave the program stopped so the service manager can start it.

{% include guide/flow.html items=page.startup %}

## Register the service

Register the executable once. The second command enables startup at boot and starts the first run immediately.

{% include guide/terminal.html lines=page.registration %}

## Read the output

{% include guide/terminal.html lines=page.inspection %}

Read the status from left to right. `telemetry` is the name, `running` is its state and `yes` means automatic startup is enabled. The last number is the process ID. Your computer may assign a different one.

To change the startup settings, open `edit /etc/services/telemetry.toml`. This example restarts the program after a failure.

```toml
exec = "/home/telemetry"
restart = "on-failure"
restart_delay = 100
```

Save the file and run `service restart telemetry` to use the new settings.

## Stop it

Use `service stop telemetry` to end only the current run. To stop the service and disable startup at the next boot, run this command.

{% include guide/terminal.html lines=page.shutdown %}

Pressing {% include guide/keys.html chord="Ctrl+C" %} stops the foreground program. Use the service name to stop a background worker.
