---
layout: default
title: "The computer"
permalink: /COMPUTER/
session:
  - command: pwd
    output: /home
  - command: echo Hello
    output: Hello
files:
  - name: /home
    open: true
    children:
      - name: counter
        icon: program
        note: "Type `counter` at the prompt to run the deployed program."
  - name: /bin
    children:
      - name: shell
        icon: terminal
        note: "Reads your commands and starts programs."
      - name: edit
        note: "Opens a text file on the computer."
      - name: kotlinc
        note: "Compiles one Kotlin source file into an executable."
  - name: /boot
    children:
      - name: init
        icon: service
        note: "Starts the shell and manages background services."
deployment:
  - title: Build
    icon: file
    body: "Compile `src/main.kt` and the rest of the project on your client."
  - title: Deploy
    icon: computer
    body: "Write the executable to `/home/counter` on the attached computer."
  - title: Run
    icon: program
    body: "The shell starts `counter` and shows the numbers it prints."
---

# The computer

Open a computer with an empty hand. When the `>` prompt appears, try these two commands. The first shows where your files live. The second prints a greeting.

{% include guide/terminal.html lines=page.session %}

## Find your files

Each computer has its own files. Expand a folder to see the files inside. This example shows a computer after deploying the [counter project]({{ '/IDE/' | relative_url }}).

{% include guide/tree.html items=page.files %}

Run `ls /home` to list your files or `ls /bin` to see installed tools. A new computer can have an empty home folder.

## Move a program to the computer

Press {% include guide/keys.html chord="Ctrl+I" %} in the terminal to attach the IDE. Choosing **Run** takes the project through all three steps.

{% include guide/flow.html items=page.deployment %}

{% include guide/note.html title="Where is the source?" body="IDE projects stay on your Minecraft client. To keep the source on the block itself, create a file there with `edit hello.kt`." %}

## Keep a program running

Run `ps` to see the running processes. Closing the terminal leaves the computer running. To keep the prompt available while a program collects readings, [start a background service]({{ '/COMPUTER/services/' | relative_url }}).
