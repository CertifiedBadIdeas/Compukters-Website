---
layout: default
title: Types and numeric semantics
section: developers
permalink: /KOTLIN-SUPPORT/primitives/
---

# Types and numeric semantics

The main portability risks are inferred types and the cost of boxing values on a computer with a small heap.

<a id="unit-and-nothing"></a>

## Partial coverage of Unit and Nothing

- **`Unit` as data.** Ordinary function returns are distinct from storing and comparing non-null `Unit` values. Those storage and equality cases lack full coverage. Use a Boolean or an enum when a value represents state.
- **`Nothing` inference.** A branch that always throws can affect the inferred type of a generic call. If inference fails, give the surrounding expression a concrete expected type.

<a id="int-long-float-double-boolean-and-char-scalar-values"></a><a id="nullable-signatures-and-nominal-boxes-for-all-twelve-primitive-types"></a><a id="number-and-comparable-views"></a><a id="byte-and-short-scalar-values"></a><a id="unsigned-scalar-types"></a><a id="primitive-numeric-conversions"></a>

## Boxing and numeric types

Widening a primitive to `Any` or storing it in a nullable slot can introduce a managed box. In a tight loop, keep counters and intermediate results in concrete numeric types to reduce heap pressure.

An unsigned value, `Char` or `Boolean` cannot be passed as a `Number`. Choose an explicit numeric conversion and check the target range before converting an unsigned value.

<a id="double-scalar-values"></a><a id="integer-arithmetic"></a><a id="floating-point-arithmetic"></a>

## Floating-point edge cases

For primitive `Double` values, `NaN == NaN` is false and the two signs of zero compare equal. Boxed equality and generated data-class equality treat NaNs as equal and distinguish signed zero. This matters when you use a reading as a map key.

`Double` text conversion and hashing require Runtime ABI 1.12. An older runtime may handle the arithmetic yet reject an artifact that formats the result.
