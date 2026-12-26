---
layout: default
title: Reproducible random numbers
section: developers
permalink: /STDLIB-SUPPORT/random/
expected: |-
  4
  6
  4
arguments:
  - name: from
    body: "The smallest possible result, including this value."
  - name: until
    body: "The first value outside the interval. It must be greater than `from`."
---

# Reproducible random numbers

Use a seed to replay a game or repeat a simulation. Two generators with the same seed produce the same sequence when you make the same calls.

{% capture program %}
```kotlin
import kotlin.random.*

fun main() {
    val dice = Random(42)
    repeat(3) {
        println(dice.nextInt(1, 7))
    }
}
```
{% endcapture %}
{% include guide/example.html source=program output=page.expected %}

{% include guide/function.html signature="Random.nextInt(from: Int, until: Int): Int" params=page.arguments failure="An empty interval throws `IllegalArgumentException`." returns="An integer in the requested interval. With bounds 1 and 7, all six die faces are possible." %}

## Choosing bounds

- `nextInt(1, 7)` draws a die face from 1 through 6. The second argument is exclusive.
- `nextInt(1..6)` expresses the same bounds with an inclusive range.
- `nextDouble()` gives a fraction from zero up to, but excluding, one.
- `nextBytes(16)` creates a buffer with 16 random bytes.

## Sharing a generator

`Random.Default` starts with seed zero each time the program starts. Tasks share its state. If one task draws an extra value, the next task sees a different number. Give each task its own seeded generator for independent replay.

Guest Kotlin uses its own generator. The same seed can produce a different sequence on Kotlin/JVM.

## Library reference

## Executable surface

`Random` is an abstract class with `nextBits(bitCount: Int): Int`. Guest subclasses can implement it
and inherit or override the open signed, floating and byte methods. `Random(seed: Int)` and
`Random(seed: Long)` create independent sources; Int seeds sign-extend to Long.

| API | Bounds and result |
| --- | --- |
| `nextBits(Int)` | Low 0..32 bits filled, upper bits zero; 32 bits may form a negative Int |
| `nextInt()`, `nextLong()` | Full signed domain |
| `nextInt(until)`, `nextLong(until)` | `[0, until)` |
| `nextInt(from, until)`, `nextLong(from, until)` | `[from, until)` including widths that overflow signed subtraction |
| `nextInt(IntRange)`, `nextLong(LongRange)` | Inclusive, including the full signed domain |
| `nextBoolean()` | One random bit |
| `nextFloat()`, `nextDouble()` | `[0, 1)` with 24 and 53 random fractional bits |
| `nextDouble(until)`, `nextDouble(from, until)` | Finite increasing bounds, exclusive upper endpoint |
| `nextBytes(ByteArray)`, `nextBytes(size: Int)` | Fill the supplied array or allocate and fill a new one |
| `nextBytes(ByteArray, fromIndex: Int, toIndex: Int)` | Fill exactly `[fromIndex, toIndex)` and return the same array |
| `nextUInt`, `nextULong` extensions | Full unsigned domain, `until`, `from/until`, and inclusive range overloads |
| `nextUBytes` extensions | UByteArray, size, and explicit three-argument subrange overloads |

Byte subrange overloads require both index arguments; arbitrary omitted-index defaults are not exposed.
Integer bounds use rejection sampling before reduction, avoiding modulo bias. Rejection loops consume
instruction quota as ordinary Guest loops; there is no fixed instruction cost per bounded draw.
Floating results round down from the upper endpoint when necessary, including adjacent representable
bounds and finite ranges whose width overflows Double. Invalid bounds, empty inclusive ranges, invalid
bit counts, and byte index ranges throw `IllegalArgumentException` before consuming state or modifying
an array. Negative allocation sizes use the existing `NegativeArraySizeException` behavior.

## State and reproducibility

`Random.Default` is the companion object, also accessible as `Random`. It owns one source seeded with
`0L` per program/session. Aliases and cooperative tasks share it; draw order determines which task receives
which value. Starting a fresh program restarts this fixed sequence. There is no clock or host-entropy input.
Use independent seeded sources when task scheduling must not influence a particular sequence.

The seeded generator uses SplitMix64: increment a wrapping Long state by `0x9e3779b97f4a7c15`, mix with
unsigned shifts 30/27/31 and multipliers `0xbf58476d1ce4e5b9` / `0x94d049bb133111eb`, and take the requested
high bits into the low result bits. `nextBits(0)` does not advance state. A full Int consumes one word;
a Long concatenates two 32-bit draws. Float consumes one 24-bit draw; Double concatenates 26 and 27 bits.
Each filled byte consumes one 8-bit draw. Bounded draws may reject and consume more words. Empty byte
fills consume none. These consumption rules make Compukters sequences reproducible; they do not match
Kotlin/JVM Random. Future algorithm changes require an explicit library contract/version decision.

Generator objects and Default state are managed Guest heap data. They retain state across quota slices,
GC and computer checkpoints without a host capability or new persistence encoding. Generator/array
allocations and arithmetic use existing VM heap and instruction quotas. This is a pseudorandom source
for simulations and gameplay, not cryptography.

<a id="evidence-and-compatibility"></a>

## Compatibility

Recompile dependent programs and platform modules after updating the library. Random numbers use the existing VM arithmetic instructions.
