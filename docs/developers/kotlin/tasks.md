---
layout: default
title: Tasks and concurrency
section: developers
permalink: /KOTLIN-SUPPORT/tasks/
lanes: [main, worker]
trace:
  - states: [Running, Ready]
    note: "`main` prints `Start` and launches the worker. The worker is ready to run."
  - states: [Waiting, Running]
    note: "`main` calls `worker.join()`. The worker starts and requests a delay of 20 ticks."
  - states: [Waiting, Sleeping]
    note: "Both tasks are suspended. The computer can run other ready tasks while the timer counts down."
  - states: [Waiting, Running]
    note: "After at least 20 ticks the worker resumes, prints `Ready` and finishes."
  - states: [Running, Finished]
    note: "The join returns. Only now can `main` print `Done` and exit."
launch_args:
  - name: block
    body: "The work to perform. The lambda takes no arguments and returns `Unit`."
expected: |-
  Start
  Ready
  Done
---

# Tasks and concurrency

One computer executes one Guest task at a time. Tasks can overlap waiting for devices, but adding tasks cannot make CPU work run in parallel.

<a id="transparent-suspension-across-a-host-request"></a><a id="vm-blocking-calls-from-ordinary-functions"></a><a id="bounded-integer-channels"></a><a id="parallel-guest-execution"></a>

## Kotlin suspend declarations

The compiler rejects `suspend`. Guest programs have no `kotlinx.coroutines`, coroutine scopes, public channel API or explicit task cancellation. Old programs using `IntChannel` need a different way to exchange data.

Call a device from an ordinary function. If it needs to wait, the VM saves the current call stack, runs another ready task and resumes the original call when the reply arrives.

<a id="typed-async-results"></a>

## Cooperative Guest tasks

Start a worker and wait for it to finish. The worker handles the delay, and `join()` keeps the program alive until the last message is ready.

{% capture program %}
```kotlin
import compukter.concurrent.Tasks

fun main() {
    println("Start")
    val worker = Tasks.launch {
        Tasks.sleepTicks(20)
        println("Ready")
    }
    worker.join()
    println("Done")
}
```
{% endcapture %}
{% include guide/example.html source=program output=page.expected %}

### Follow the two tasks

This is one possible execution order. Each row represents a change of state. The rows have different durations.

{% include guide/schedule.html lanes=page.lanes steps=page.trace %}

### Start and wait

{% include guide/function.html signature="Tasks.launch(block: () -> Unit): Task" params=page.launch_args returns="A handle to the new task. Keep it to wait for completion." %}

{% include guide/function.html signature="Task.join(): Unit" returns="Resumes the caller when this task finishes successfully." failure="If the task failed, each call to `join()` throws its original exception." %}

{% include guide/note.html kind="warning" title="If you remove the join" body="Returning from `main` ends all remaining tasks. The worker may never get to print `Ready`." %}

- **Time.** Use `Tasks.sleepTicks(n)` to wait for server ticks. Tick duration varies with server load. There is no wall-clock delay or explicit same-turn yield.
- **Results.** Use `async` and `await()` when the worker needs to return a value.
- **Failure.** An unjoined child failure does not stop the parent. A failed `awaitAll` leaves other tasks running.

## Device command lists

A batch groups immediate device calls. It cannot include operations marked `@GuestWait`.

- **Size.** Each batch is limited to 32 commands and 4096 encoded request/response bytes. The per-tick allowance also applies to every command. With the default allowance of 16, a batch of 17 fails before execution.
- **Timing.** If the group fits a full tick but exceeds the remaining allowance, the entire group waits. Splitting a large group can reduce the wait.
- **Errors.** A failed command does not cancel later commands or roll back earlier changes. Check each result before relying on its effects.
- **Lookup.** Keep the original command object. A new command with identical arguments will not find the result. For repeated uses of one object, call `results.getAll(command)`.
