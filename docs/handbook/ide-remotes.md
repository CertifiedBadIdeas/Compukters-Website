---
layout: default
title: "Work on branches and share changes"
permalink: /IDE/remotes/
---

# Work on branches and share changes

A branch lets you try a different control algorithm while retaining the last working version. Start with a [local commit]({{ '/IDE/commits/' | relative_url }}).

## Try a change

Use the branch selector to create a branch such as `pump-limit`. Check the active branch name before editing. Commit the experiment, then switch back to the original branch and compare the file.

## Share a revision

Check the remote repository and the selected branch before choosing **Push**. To bring in changes from the remote, save your work first and use **Pull**.

Rebuild and deploy after switching versions. Changing a Git branch leaves the executable already running in the world untouched.
