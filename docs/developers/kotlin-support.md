---
layout: default
title: Guest Kotlin support
description: Common Kotlin features that need changes when you port a program to a Compukter.
section: developers
permalink: /KOTLIN-SUPPORT/
---

# Guest Kotlin support

Start with ordinary Kotlin. When porting a program, check the features below first.
Compukters runs your code on its own VM, so a program that compiles for Kotlin/JVM can still fail to build or run here.
## Replace a blocking delay

To pause a program for about a second, express the delay in server ticks. At 20 ticks per second these two functions wait roughly the same length of time.

{% capture jvm %}
```kotlin
fun pause() {
    Thread.sleep(1000)
}
```
{% endcapture %}
{% capture guest %}
```kotlin
import compukter.concurrent.Tasks

fun pause() {
    Tasks.sleepTicks(20)
}
```
{% endcapture %}
{% include guide/compare.html left=jvm right=guest %}

A slow server stretches the wait. Other Guest tasks can run while `pause` is sleeping.

<a id="language-support"></a>

## Language restrictions

<dl class="kotlin-limits">
  <dt id="tasks-and-concurrency"><a href="{{ '/KOTLIN-SUPPORT/tasks/#kotlin-suspend-declarations' | relative_url }}">Coroutines</a></dt>
  <dd>Guest Kotlin rejects <code>suspend</code> and has no <code>kotlinx.coroutines</code>. Call blocking APIs directly. For concurrent work, use <code>Tasks.launch</code> and wait with <code>task.join()</code>.</dd>
  <dt id="classes-and-object-model"><a href="{{ '/KOTLIN-SUPPORT/objects/#secondary-constructors-and-stateful-enums' | relative_url }}">Constructors and enums</a></dt>
  <dd>Use a primary constructor and factory functions. Secondary constructors and enum entries with stored data are unsupported.</dd>
  <dt id="expressions-and-control-flow"><a href="{{ '/KOTLIN-SUPPORT/control-flow/#delegated-expressions' | relative_url }}">Property delegates</a></dt>
  <dd>Replace <code>by lazy</code> and other delegated properties with an explicit field and initialization logic.</dd>
  <dt><a href="{{ '/KOTLIN-SUPPORT/functions/#top-level-state' | relative_url }}">Global state</a></dt>
  <dd>Top-level <code>var</code> and computed initializers are unsupported. Keep simple literal constants at the top level and create mutable state in <code>main</code>.</dd>
  <dt id="functions-and-calls"><a href="{{ '/KOTLIN-SUPPORT/functions/#generic-functions-classes-and-interfaces' | relative_url }}">Generics</a></dt>
  <dd>Avoid <code>reified</code> type parameters and declaration-site <code>in</code> on your own types. Move generic operations out of virtual methods and into final helpers.</dd>
  <dt><a href="{{ '/KOTLIN-SUPPORT/control-flow/#direct-reference-array-loops' | relative_url }}">Array iterators</a></dt>
  <dd>Loop directly with <code>for (item in array)</code>. You cannot store the array iterator in a variable.</dd>
</dl>

## How Guest Kotlin differs

Device calls can pause an ordinary function and resume it with its stack intact. Use `Tasks.sleepTicks(n)` for a delay measured in server ticks. A [Guest value class]({{ '/KOTLIN-SUPPORT/objects/#how-guest-value-classes-use-memory' | relative_url }}) can pack several immutable fields into one local value without <code>@JvmInline</code>.

## Build and runtime limits

- <a id="entry-points-and-projects"></a>[Entry point]({{ '/KOTLIN-SUPPORT/projects/' | relative_url }}) — define exactly one `fun main()` or `fun main(args: Array<String>)`. Use an IDE project for multiple files. The in-game `kotlinc` accepts one source file.
- [Recursion]({{ '/KOTLIN-SUPPORT/functions/#recursion' | relative_url }}) — the limit is **64 active calls**, including library calls. Use a loop when the depth depends on input.
- [Scheduling]({{ '/KOTLIN-SUPPORT/tasks/#cooperative-guest-tasks' | relative_url }}) — only one task runs at a time per computer. Tasks can overlap I/O, but there are no parallel threads, channels or explicit cancellation. Returning from `main` ends all tasks.

<a id="libraries-devices-and-tooling"></a>

## Libraries and host access

<a id="intentional-non-goals"></a>
<a id="strings-arrays-and-collections"></a>
<a id="kotlin-standard-library"></a>
Guest programs cannot load JVM libraries, use Java interop or reflection, or install compiler plugins and annotation processors.
Check the [Guest standard library]({{ '/STDLIB-SUPPORT/' | relative_url }}) before relying on a Kotlin API.

<a id="built-in-guest-platform"></a>
<a id="compukters-guest-apis"></a>
For files, replace `java.io.File` with [FileSystem]({{ '/FILESYSTEM/' | relative_url }}). It accesses the computer's virtual disk.
For devices, use the [platform APIs]({{ '/GUEST-PLATFORM-SUPPORT/' | relative_url }}) available to your project.

<a id="status-and-evidence"></a><a id="status-legend"></a><a id="maintenance-policy"></a>

## Language guides

<div class="kotlin-topics">
  <a id="topic-shortcuts" href="{{ '/KOTLIN-SUPPORT/projects/' | relative_url }}">Projects</a>
  <a id="types-and-numeric-semantics" href="{{ '/KOTLIN-SUPPORT/primitives/' | relative_url }}">Types and numbers</a>
  <a href="{{ '/KOTLIN-SUPPORT/control-flow/' | relative_url }}">Control flow</a>
  <a href="{{ '/KOTLIN-SUPPORT/functions/' | relative_url }}">Functions</a>
  <a href="{{ '/KOTLIN-SUPPORT/objects/' | relative_url }}">Classes</a>
  <a id="nullability-and-exceptions" href="{{ '/KOTLIN-SUPPORT/nullability/' | relative_url }}">Nulls and exceptions</a>
  <a href="{{ '/KOTLIN-SUPPORT/tasks/' | relative_url }}">Tasks</a>
  <a id="ide-and-tooling" href="{{ '/IDE-SUPPORT/' | relative_url }}">IDE</a>
  <a href="{{ '/guest-api/' | relative_url }}">API reference</a>
</div>
