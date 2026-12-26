---
layout: default
title: "Save a revision with Git"
permalink: /IDE/commits/
---

# Save a revision with Git

Save a working version of your program before changing how it controls a machine.

## Review the change

1. Open **Commit** on the left. On a new project choose **Create Git repository**.
2. Select a changed file to compare it with the last commit. **Source** returns to the editor.
3. Check only the files that belong together. Include the manifest if you just enabled an addon.

## Save a revision

Set your name and email under **Settings · Git**. Enter a message such as `Stop the pump when the tank is full` and choose **Commit**.

Open **Git Log** at the bottom of the tool stripe. Your message should be the newest entry. The commit is local until you push it to a [remote]({{ '/IDE/remotes/' | relative_url }}).
