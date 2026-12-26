---
layout: default
title: "Project sources and Git"
permalink: /IDE-SUPPORT/projects/
---

# Project sources and Git

Use a project’s `src` directory for program code. The IDE combines those sources with declarations for the APIs enabled by the manifest.

## Trace a symbol

Open an imported API call and press {% include guide/keys.html chord="Ctrl+B" %}. Check its package before copying the name into another project. Different manifests can give the same file different completion lists.

## Check what travels

Git tracks the source history on the client. Deploy sends the executable to the computer. To move source between clients, share the project repository.
