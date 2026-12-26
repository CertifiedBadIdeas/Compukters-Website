---
layout: default
title: Console I/O and unavailable packages
section: developers
permalink: /STDLIB-SUPPORT/io/
expected: |-
  Device name? panel
  Selected: panel
---

# Console I/O and unavailable packages

Use `print` to keep the cursor on the same line, `readln()` to wait for a line of input and `println` to finish a line.

{% capture program %}
```kotlin
fun main() {
    print("Device name? ")
    val name = readln().trim()
    println("Selected: $name")
}
```
{% endcapture %}
{% include guide/example.html source=program input="panel" output=page.expected %}

{% include guide/function.html signature="readln(): String" returns="One line of text from the terminal. The current task waits until you submit the line." %}

## Reading a number

`readln()` returns text. Use `readln().trim().toIntOrNull()` for an integer prompt. A null result lets you ask again without treating an invalid entry as zero.

## Beyond the console

The computer provides the console through `compukter:core`. The usual `kotlin.io` names are imported automatically. For persistent data, use the [Guest filesystem]({{ '/FILESYSTEM/' | relative_url }}). For direct terminal control, see the [Guest platform]({{ '/GUEST-PLATFORM-SUPPORT/' | relative_url }}).

## Library reference

### Console functions

**Status:** Partial.

`print` accepts `String`, `Int`, `Long`, `Float`, `Double`, `Boolean`, and `Char`; `println` supports those
types plus the no-argument form; `readln()` reads one canonical line. Other overloads and formatting are
unavailable.

Although these declarations retain the `kotlin.io` package and default imports, they belong to
`compukter:core`: they depend on the computer environment. Filesystem, process and raw-terminal operations are
[Compukters Guest APIs]({{ '/GUEST-PLATFORM-SUPPORT/' | relative_url }}).

### Reflection and coroutine libraries

**Status:** Unsupported.

These packages have no Guest implementation.

Use [cooperative Guest tasks]({{ '/KOTLIN-SUPPORT/tasks/' | relative_url }}) for supported concurrency and
[nullability and exceptions]({{ '/KOTLIN-SUPPORT/nullability/' | relative_url }}) for catchable operation
errors.
