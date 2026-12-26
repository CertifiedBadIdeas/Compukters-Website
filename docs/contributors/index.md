---
layout: default
title: Compukters development
description: Build, understand and test the Compukters implementation.
section: contributors
permalink: /CONTRIBUTORS/
---

# Compukters development

Start by building the checkout and selecting the Minecraft target you want to edit. Read the architecture before
changing a compiler, native runtime or game boundary, then choose verification that exercises the affected behavior.

{% include audience-guide.html audience='contributors' %}

## Maintain the documentation

Use the topic that matches the task. Keep examples and API guidance in Compukters Docs.
Document build steps, implementation details and verification here.

Preserve article permalinks. Add new guides to `docs/_data/navigation.yml`. Use `area: docs` for the main topics.
Tutorials and project development have their own navigation. Check both versions after changing links.

## Repository workflow

Follow the repository's [working guidelines](https://github.com/CertifiedBadIdeas/Compukters/blob/dev/AGENTS.md).
Use [GitHub issues](https://github.com/CertifiedBadIdeas/Compukters/issues) for reproducible bugs and architectural work.
Include the relevant verification commands and results with a change; visible UI changes benefit from screenshots.
