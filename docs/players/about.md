---
layout: default
title: About Compukters
description: Programmable Minecraft computers with an integrated Kotlin IDE and bounded native execution.
section: players
permalink: /ABOUT/
---

# About Compukters

Compukters puts a programmable computer in a Minecraft world. It can listen for redstone, write to displays, run a drone or talk to another computer.

## Try it with one block

Place a computer in Creative, open it with an empty hand and enter `help`. You are using the shell of that block. Files saved here belong to this computer. A second computer has its own files and programs.

## Choose a project

Start with a lever and lamp for a [signal controller]({{ '/DEVELOPERS/' | relative_url }}). Add a named display to show the current state. When the control room is too far away, send a [message]({{ '/NETWORKS/messages/' | relative_url }}) to another computer.

The base mod handles all three tasks. You need an addon when your code wants to interact directly with another mod’s equipment.
