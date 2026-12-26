---
layout: default
title: Expressions and control flow
section: developers
permalink: /KOTLIN-SUPPORT/control-flow/
---

# Expressions and control flow

When porting a loop, check whether it keeps an iterator or crosses a function boundary.

<a id="direct-reference-array-loops"></a>

## Array loops

**Stored array iterators** are unavailable. Replace `val it = array.iterator()` with `for (item in array)`. Keep an index if you need to pause and resume traversal across calls.

{% capture jvm %}
```kotlin
val it = names.iterator()
while (it.hasNext()) {
    println(it.next())
}
```
{% endcapture %}
{% capture guest %}
```kotlin
for (name in names) {
    println(name)
}
```
{% endcapture %}
{% include guide/compare.html left=jvm right=guest %}

Both snippets visit the names in order. In this example `names` is an `Array<String>`.

## Delegated expressions

Properties such as `val current by lazy { read() }` are unavailable. Store the value explicitly and decide when to initialize it.

<a id="scalar-when-with-individual-branches"></a><a id="pattern-rich-when"></a><a id="if-blocks-mutable-locals-and-while"></a><a id="destructuring"></a>

## Partial coverage

- **Complex `when` branches.** Use range checks and comma-separated alternatives in statement branches. If a mixed expression fails, split it into simpler branches and assign the result explicitly.
- **Destructuring.** Coverage of explicit `component1()` and `component2()` methods does not extend to every generated component. Read named properties when a generated call fails.

<a id="allocation-free-int-for-loops"></a><a id="primitive-ranges-and-progressions"></a><a id="post-test-do-while-loops"></a><a id="labeled-loop-jumps"></a>

## How Guest loops execute

Direct array loops keep the original array reference. Reassigning the variable during iteration will not switch arrays. Updating a later element of the original array will affect what the loop reads.

For a simple `Int` progression such as `0 until size step 2`, the VM stores the bounds and step once without allocating an iterator. Each pass still counts against the execution budget. Use a positive step, including with `downTo`.

Keep labeled jumps inside the same function. A label cannot turn a callback into an exit from the caller's loop.
