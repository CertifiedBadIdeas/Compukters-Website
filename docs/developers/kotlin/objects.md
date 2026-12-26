---
layout: default
title: Classes, interfaces and value classes
section: developers
permalink: /KOTLIN-SUPPORT/objects/
---

# Classes, interfaces and value classes

Check how your class is constructed, where it stores state and whether a call needs dynamic dispatch.

<a id="guest-class-initialization"></a><a id="enum-names-and-declaration-indices"></a>

## Secondary constructors and stateful enums

- **Secondary constructors** are rejected. Keep one primary constructor and move alternative construction paths into factory functions.
- **Uninitialized `lateinit` fields** can prevent compilation. Supply an initial value or model missing state with a nullable property.
- **Enums** cannot store constructor arguments. Use a `when` expression to map entries to codes. Avoid `values()`, `valueOf()` and direct enum `compareTo()` calls. Iterate over `entries` or look up a name explicitly.

{% capture jvm %}
```kotlin
class Motor(val rpm: Int) {
    constructor() : this(0)
}
```
{% endcapture %}
{% capture guest %}
```kotlin
class Motor(val rpm: Int)

fun stopped() = Motor(0)
```
{% endcapture %}
{% include guide/compare.html left=jvm right=guest %}

Call `stopped()` to create a stationary motor and `Motor(128)` to set an initial speed.

<a id="named-singleton-objects-and-companions"></a><a id="instance-methods-and-dynamic-dispatch"></a><a id="class-property-accessors"></a><a id="function-valued-properties"></a>

## Properties and methods

Interfaces cannot hold backing fields. Put the state in the implementing class. Delegated properties and custom top-level accessors are unavailable.

A method with its own type parameters cannot be virtual or declared on an interface. Move the type parameter to the interface or call a final helper directly. Member extension functions and suspending methods are also unavailable.

<a id="value-equality-and-virtual-equals-for-supported-guest-values"></a><a id="captures-during-generic-class-initialization"></a><a id="sealed-interfaces-data-classes-and-stateless-enums"></a><a id="generic-data-classes"></a><a id="type-tests-and-casts"></a>

## Partial coverage

Generated data-class and enum methods vary by operation. If a generated call fails, access the relevant fields explicitly. Keep custom equality and hashing consistent when instances become collection keys.

Safe casts have limited coverage across reference layouts. If a particular `as?` fails to compile, try an explicit `is` check followed by a smart cast.

<a id="value-class-layouts-and-existing-guest-use-sites"></a><a id="value-class-initializer-dependencies"></a>

## How Guest value classes use memory

A Guest value class can pack several immutable properties into one local value. Do not add `@JvmInline`. The Guest compiler chooses the layout and rejects mutable payloads and cycles of nested inline values.

```kotlin
value class Position(val x: Int, val y: Long)
```

A nullable slot, interface, collection or captured variable can require a managed box. A multi-field value that stays in a local variable can therefore cost less heap space than the same value captured by a task.
