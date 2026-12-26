---
layout: default
title: Nullability and exceptions
section: developers
permalink: /KOTLIN-SUPPORT/nullability/
---

# Nullability and exceptions

A Guest exception can reach a Kotlin handler. A VM failure can end the process before any handler runs.

<a id="supported-exception-classes-and-operation-errors"></a>

## Failures you cannot catch

**Cancellation, exhausted memory, quota failures and VM faults** bypass Kotlin exception handlers. Even `catch (e: Throwable)` cannot recover from them. Bound allocations and split large jobs before reaching a limit.

For a failed device request, distinguish end-of-file and I/O errors (`compukter.io.IOException`) from an unavailable operation (`IllegalStateException`). Catch the error at the call that submitted the request.

<a id="nullable-user-references"></a><a id="boxed-nullable-int"></a>

## Safe calls and Elvis

A safe call can introduce a boxed result. For example, `text?.length` has type `Int?`. Use `text?.length ?: 0` when zero is a meaningful fallback.

A nullable callback still needs a compatible signature. The safe call `callback?.invoke(value)` only handles a missing callback. It cannot convert between different parameter or return types.

<a id="explicit-throw-try-catch-and-finally"></a>

## Exceptions across Guest tasks

A failed child task keeps its exception. Each `join()` or `await()` rethrows the same failure, so retrying the wait cannot restart the work. Handle failure around the wait as well as inside the task.

A throw in `finally` replaces a pending return or exception. The handlers on that same `try` cannot catch the cleanup error. Protect cleanup separately when the original error matters.
