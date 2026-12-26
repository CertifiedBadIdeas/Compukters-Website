---
layout: default
title: "Work in the terminal"
permalink: /COMPUTER/terminal/
create:
  - command: mkdir -p notes/archive
  - command: edit notes/message.txt
read:
  - command: cat notes/message.txt
    output: Pump ready
move:
  - command: mv notes/message.txt notes/archive/message.txt
  - command: ls notes/archive
    output: message.txt
---

# Work in the terminal

Type `help` at the `>` prompt. For a single command, try `help cmatrix`. Run `cmatrix`, then press {% include guide/keys.html chord="Ctrl+C" %} to get back to the shell.

## Make a note

Start in `/home` and run the commands one at a time.

1. `mkdir -p` creates a folder called `notes` and a second folder called `archive` inside it.
2. `edit` opens a new file called `message.txt` directly inside `notes`. You’ll move it into `archive` later.

{% include guide/terminal.html lines=page.create %}

In the editor, type `Pump ready`. Save with {% include guide/keys.html chord="Ctrl+S" %} and leave with {% include guide/keys.html chord="Ctrl+X" %}. Read the file back in the shell.

{% include guide/terminal.html lines=page.read %}

{% include guide/note.html title="Spaces in folder names" body='A slash separates folders. For example, `notes/archive` means two nested folders. To use a single folder called `notes folder`, put the path in quotes, as in `mkdir "notes folder"`.' %}

## Move it

Give `mv` the full destination, including the filename. If that path is already taken, choose another name.

{% include guide/terminal.html lines=page.move %}

{% include guide/note.html kind="result" title="Check the archive" body="The listing should contain `message.txt`. Use `cat` with the new path to check the contents." %}

## Edit a command

Press {% include guide/keys.html chord="Up" %} to recall the last command. Move with {% include guide/keys.html chord="Home" %}, {% include guide/keys.html chord="End" %} and the arrow keys. {% include guide/keys.html chord="Ctrl+U" %} clears the line.

Type `net di` and press {% include guide/keys.html chord="Tab" %} to complete `net discover`. When several names match, press the key again to list them.
