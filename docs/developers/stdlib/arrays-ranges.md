---
layout: default
title: Arrays, ranges and progressions
section: developers
permalink: /STDLIB-SUPPORT/arrays-ranges/
expected: |-
  10
  30
arguments:
  - name: other
    body: "The first integer outside the range. Use the array size to stop after the last valid index."
---

# Arrays, ranges and progressions

Use an array for a fixed number of samples. An `IntArray` stores integer values directly. A range tells the loop which slots to visit.

{% capture program %}
```kotlin
fun main() {
    val samples = intArrayOf(10, 20, 30, 40)
    for (i in 0 until samples.size step 2) {
        println(samples[i])
    }
}
```
{% endcapture %}
{% include guide/example.html source=program output=page.expected %}

{% include guide/function.html signature="Int.until(other: Int): IntRange" params=page.arguments returns="A range from the receiver up to, but excluding, `other`. It is empty when the start is already at or above the bound." %}

The loop reads indexes 0 and 2. The step skips every other sample.

## Choosing bounds

- `1..6` includes both ends. Use it for values such as die faces.
- `0 until size` visits each valid index once. It also works when the array is empty.
- `6 downTo 2 step 2` visits 6, 4 and 2. Keep the step positive in both directions.

## Copying samples

Use `samples.copyOf()` for an independent buffer or `samples.copyInto(target)` to reuse an existing one. Growing an `IntArray` fills new slots with zero. Resizing a generic `Array<T>` gives you `Array<T?>` with nulls in the new slots.

## Library reference

## Arrays

### UTF-16 `CharArray` materialization

`CharArray(size)`, indexed access, mutation, `size`, `concatToString(start, end)`, and `String(array, start,
length)` preserve exact UTF-16 code units through Guest execution.

### Bulk array copying

All twelve primitive array families and admitted generic `Array<T>` support public `copyOf()`,
`copyOf(newSize)`, and `copyInto(destination, destinationOffset = 0, startIndex = 0, endIndex = size)`. Copies
preserve element values/reference identity, overlap, empty ranges, truncation, and zero/null padding.
Resized generic-array copies return `Array<T?>`; `copyInto` admits assignable elements through an
`Array<out T>` source. Dense primitive `Array<T>` copies retain scalar storage when the element type stays
non-null; copies into nullable or `Any` storage box each scalar in a metered index loop. The full range is
validated before any destination writes, including empty ranges.
Receivers and explicit arguments evaluate once. Native copying is bounded by the Guest budget without
temporary buffers; `ArrayList` growth uses these APIs. Negative sizes and invalid ranges throw typed catchable
exceptions through the shared [operation-error mechanism](../kotlin/nullability.md).

### Reference `Array<T>` operations

**Status:** Partial.

Entry `Array<String>`, `emptyArray<T>()`, direct `arrayOf` calls, `size`, indexed get/set, and direct `for` loops work for
`String`, supported Guest class references, value classes, and `Any`, including nullable forms and nominal
primitive boxes, with concrete uses inside specialized generic functions. `Array<Any>` boxes supported scalars
when constructed or written, preserves object identity, and returns the stored reference on reads.
Direct iteration snapshots the array reference once, observes subsequent element writes, and uses the
[indexed language lowering](../kotlin/control-flow.md#direct-reference-array-loops) without a stored iterator.
`arrayOfNulls<T>(size)` creates null-filled arrays for supported reference elements and nullable primitive
boxes, including generic specializations; negative sizes throw catchable `NegativeArraySizeException`.

`copyOfRange` is available only for `Array<String>`.
Non-null primitive elements use dense specialized storage, described below. Array factories accept [spread arguments](../kotlin/functions.md#named-and-vararg-arguments). Stored
iterators and general higher-order array operations remain unavailable.

Nested arrays store typed references to their inner arrays. Both `Array<T>` and `Array<T?>`
admit concrete array elements, including primitive arrays such as `ByteArray`, dense arrays such
as `Array<Int>`, `Array<String>` and arrays of Guest references. Each level keeps its own nullability.
A shallow copy shares the inner arrays. For example, `arrayOfNulls<ByteArray>(2)` starts with
two null slots and can hold a non-null byte array without copying it. The same representation
backs `ArrayList<ByteArray>` in the Guest DNS service. Generic functions use concrete specialization.
The ordinary Kotlin restrictions on constructing arrays with non-reified type parameters still apply.

Imported non-generic
nominal classes also work as reference-array elements, including nullable storage backing typed device lists.

### Reference-array initializer constructors

`Array(size) { index -> value }` and `Array(size, initializer)` create arrays of admitted elements:
all twelve non-null primitive families, `String`, `Any`, source/imported class references, value classes
(including `Vector3f`), nullable elements and nullable primitive boxes. Generic container elements such as `Array<Cell<T>>` work after concrete specialization. A bare `Array<T>`
constructor in a non-reified generic function is rejected by K2; reified inline functions remain unsupported. The initializer may be a
capturing lambda, a stored function or a supported callable reference.

Size and initializer expressions evaluate once, left-to-right, before allocation. The callback receives each
ascending index exactly once; zero size calls it zero times. A negative size raises managed
`NegativeArraySizeException` without invoking the callback body, while preserving initializer-expression side
effects. An exception from a callback propagates immediately and preserves completed side effects. Value-class
results use the same nominal managed boxes as `arrayOf`; generated loops and allocation use existing metered
VM instructions and ordinary GC roots. Non-null primitives use dense scalar storage, without element
boxes. General array covariance remains outside the admitted subset.

### Dense primitive `Array<T>` specialization

`Array<Boolean>`, `Array<Byte>`, `Array<Short>`, `Array<Char>`, `Array<Int>`, `Array<Long>`, `Array<Float>`,
`Array<Double>`, `Array<UByte>`, `Array<UShort>`, `Array<UInt>` and `Array<ULong>` store non-null elements
as packed scalars. Byte/short families use one/two bytes per element; the other families reuse their primitive
array widths. `arrayOf`, `emptyArray`, initializer constructors, indexed get/set, `size`, direct `for` loops,
`copyOf` and `copyInto` work through concrete generic function/class specialization.

Each remains a distinct nominal generic-array type, rather than an alias of `IntArray` or another primitive
array. Passing the array through `Any` preserves its identity and layout; extracting a scalar into `Any`
uses its nominal primitive box. Nullable primitive arrays and `Array<Any>` retain reference storage.
`copyOf(newSize)` returns nullable elements, boxes copied values and pads with null, even when shrinking.
No-argument `copyOf()` and copies between matching non-null specializations preserve dense storage.
Narrow signed/unsigned values, full unsigned magnitude and floating IEEE values retain their scalar contracts.

### All twelve primitive array families

`BooleanArray`, `ByteArray`, `ShortArray`, `CharArray`, `IntArray`, `LongArray`, `FloatArray`, `DoubleArray`,
`UByteArray`, `UShortArray`, `UIntArray`, and `ULongArray` support size constructors, `(Int) -> T`
initializers, their `*ArrayOf` factories, `size`, indexed reads and writes, direct `for` loops, `copyOf`, and
overlapping `copyInto`, including its receiver-size default. Initializers receive ascending indexes exactly
once, and are never invoked for a negative size. New slots use the primitive zero value. Byte and short
families use compact one- and two-byte storage; unsigned families preserve their nominal identity and full
magnitude. Bounds and negative sizes raise managed exceptions. Primitive array factories accept spread arguments. Stored iterators and `indices` remain outside the admitted subset.

### `DoubleArray`

Unboxed F64 storage supports `DoubleArray(size)`, `doubleArrayOf`, zero initialization, `size`, indexed
reads/writes, direct `for` loops with break/continue, `copyOf` (including resize with zero padding) and
overlapping `copyInto`. Factory arguments and loop sources evaluate once. Bounds and negative sizes raise
managed exceptions. Arrays retain identity equality; generated data-class hashing uses element hashes. No
boxed Double allocation is needed for element storage or direct iteration.

## Ranges and progressions

### Primitive ranges and progressions

Signed integral range operators widen to `IntRange` or `LongRange`; unsigned operators widen to `UIntRange` or
`ULongRange`. `CharRange` retains UTF-16 values. `..`, `..<`, `until`, `downTo`, positive `step`, membership,
stored progressions, chained steps, and iterators execute as ordinary Guest library code. `ClosedRange` and
`OpenEndRange` views retain their bounds and membership; requesting an exclusive upper bound for a range
ending at the primitive maximum raises `IllegalStateException`. Aligned progression endpoints avoid overflow
across the entire signed/unsigned range, and iterators stop before incrementing past the final element. Empty
progressions stay empty; an exhausted iterator throws `NoSuchElementException`. `Float`/`Double` closed and
open-end ranges support IEEE membership and empty checks, including NaN and signed zero; `Boolean` closed and
open-end ranges use its comparable ordering. These ranges do not define iteration. Direct `Int` loops retain
the [allocation-free language lowering](../kotlin/control-flow.md).
