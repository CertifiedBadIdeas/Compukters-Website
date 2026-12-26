---
layout: default
title: Compukters Docs
description: Set up a computer, write Guest Kotlin and connect it to Minecraft.
permalink: /WIKI/
---

# Compukters Docs

<p id="common-starting-points">Run a program, connect a device or build your own integration.</p>

<section class="docs-start">
  <div>
    <strong>First time in the terminal?</strong>
    <p>Write a greeting, run it and find the program on your computer.</p>
    <a href="{{ '/PLAYERS/first-program/' | relative_url }}">Run your first program →</a>
  </div>
  <samp><span>&gt; hello</span><br>Hello from Compukters!<br><span>&gt; ▍</span></samp>
</section>

{% assign topics = site.data.navigation | where: 'area', 'docs' %}
<div class="feature-grid audience-cards docs-topics">
  {% for topic in topics %}
  <a class="feature-card" href="{{ topic.url | relative_url }}">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
      {% case topic.id %}
      {% when 'start' %}<path d="M5 5l7 7-7 7M13 19h7"/>
      {% when 'computer' %}<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M12 17v4M8 21h8M6 8l2 2-2 2m5 0h3"/>
      {% when 'programming' %}<path d="M7 6l-5 6 5 6M17 6l5 6-5 6M14 3l-4 18"/>
      {% when 'devices' %}<path d="M9 3v5m6-5v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/>
      {% when 'network' %}<rect x="9" y="2" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="16" y="16" width="6" height="6" rx="1"/><path d="M12 8v4M5 16v-4h14v4"/>
      {% when 'integrations' %}<path d="M12 3l10 5-10 5L2 8zM2 12l10 5 10-5M2 16l10 5 10-5"/>
      {% when 'api' %}<path d="M12 6Q7 3 2 5v15q5-2 10 1 5-3 10-1V5q-5-2-10 1v15"/>
      {% when 'extensions' %}<path d="M3 4h7v7H3zM14 4h7v7h-7zM3 15h7v7H3zM14 18h7m-3.5-3.5v7"/>
      {% endcase %}
    </svg>
    <h2>{{ topic.title | escape }}</h2>
    <p>{{ topic.description | escape }}</p>
  </a>
  {% endfor %}
</div>
