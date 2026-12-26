---
layout: default
title: Functions, generics and callbacks
section: developers
permalink: /KOTLIN-SUPPORT/functions/
---

# Functions, generics and callbacks

If a call passes Kotlin type checking but fails during Guest compilation, check how the compiler must specialize the call or adapt its arguments.

## Top-level state

Top-level `var`, computed initializers, custom accessors and delegated properties are unavailable. Keep literal constants at file scope. Build objects and initialize mutable state inside `main`.

{% capture jvm %}
```kotlin
var count = 0

fun main() {
    count++
    println(count)
}
```
{% endcapture %}
{% capture guest %}
```kotlin
fun main() {
    var count = 0
    count++
    println(count)
}
```
{% endcapture %}
{% include guide/compare.html left=jvm right=guest %}

If several functions need the same counter, pass a shared object to them.

<a id="extension-functions-and-overloads"></a><a id="named-and-vararg-arguments"></a>

## Default arguments

A default argument cannot depend on recursively expanding itself. Supply the argument explicitly on the recursive call.

<a id="covariant-interface-read-views"></a><a id="direct-generic-methods"></a><a id="generic-value-classes-and-limits"></a>

## Generic functions, classes and interfaces

- **Type parameters.** Avoid `reified` and declaration-site `in` on your own types. A covariant interface cannot widen a callback to a different parameter or result signature.
- **Dispatch.** A method with its own type parameters must have a concrete implementation the compiler can specialize directly. Generic virtual methods, interface methods with their own type parameters and references to generic methods are unavailable.
- **Expansion.** A project can generate at most **256 function variants and 256 class variants**. Recursion that wraps `T` in another `List<T>` at each step keeps creating new types. Keep the recursive parameter type stable.

<a id="top-level-and-member-calls"></a><a id="local-functions-and-captures"></a><a id="transparent-blocking-across-project-calls"></a><a id="lambdas-local-functions-and-function-references"></a><a id="compile-time-contracts"></a>

## Callbacks and inline functions

Property references and conversions between different callback signatures are unavailable. Replace `Item::name` with `{ item -> item.name }`. Use a lambda to supply defaults explicitly when a generic or extension reference cannot adapt to the target signature.

Keep `inline` helpers at file scope or in an object. Local and ordinary class member inline functions, recursive inline calls and expansion deeper than 64 levels are rejected.

Extended contracts such as `holdsIn`, reverse `implies` and `returnsResultOf` are unavailable. A contract cannot enforce a runtime check.

## Recursion

The Guest VM allows **64 active calls**, including library calls. Exceeding that depth stops execution. For input-dependent recursion, keep an explicit work list and process it in a loop.

A blocking device call preserves the current stack. Waiting for the device does not reset the call-depth limit.
