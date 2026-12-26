---
layout: default
title: "Compile a file in the terminal"
permalink: /COMPUTER/editor/
first_run:
  - command: kotlinc hello.kt
    output: "compiled: /home/hello"
  - command: hello
    output: Hello from Compukters!
second_run:
  - command: kotlinc hello.kt -o hello2
    output: "compiled: /home/hello2"
  - command: hello
    output: Hello from Compukters!
  - command: hello2
    output: Hello again!
---

# Compile a file in the terminal

Type `edit hello.kt` at the prompt. Enter this program and save with {% include guide/keys.html chord="Ctrl+S" %}.

```kotlin
fun main() {
    println("Hello from Compukters!")
}
```

## Compile and run

Press {% include guide/keys.html chord="Ctrl+X" %} to return to the shell. Compile the source, then run the new executable.

{% include guide/terminal.html lines=page.first_run %}

The compiler creates `hello` beside `hello.kt` in `/home`. You can run `hello` again without opening the editor.

## Change the greeting

Open `edit hello.kt` again and replace the greeting with `Hello again!`. Save and exit. Give the next build a different name with `-o` so you can compare both versions.

{% include guide/terminal.html lines=page.second_run %}

{% include guide/note.html kind="result" title="Two executables, one source" body="Editing the source leaves the existing executable untouched. To update `hello` itself, run `kotlinc hello.kt` again." %}
