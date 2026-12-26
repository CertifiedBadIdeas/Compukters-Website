---
layout: default
title: Entry points and projects
section: developers
permalink: /KOTLIN-SUPPORT/projects/
---

# Entry points and projects

A Guest project builds one application. Check the entry point first if the compiler cannot decide what to run.

<a id="mainargs-arraystring-argument-contract"></a><a id="two-legal-main-forms"></a><a id="invalid-entry-points-are-rejected"></a><a id="malformed-source-is-rejected"></a>

## Entry point restrictions

Use exactly one top-level `fun main()` or `fun main(args: Array<String>)`.

- Remove duplicate entry points, even if they live in different source files.
- Keep the array and its elements non-null. A nullable array or a different parameter type invalidates the entry point.
- Return `Unit`. An expression body such as `fun main() = 1` infers the wrong result type.

## Multi-file projects

The in-game `kotlinc` command accepts **one source file**. For a program split across files, build the project in the IDE. Compiling each file separately will leave cross-file references unresolved.

<a id="project-manifests-and-modules"></a>

## How Guest projects resolve dependencies

`compukter.toml` selects native platform modules. The lockfile `compukter.lock` pins their versions and hashes for the editor and compiler. If an import is missing, check the selected platform and lockfile before changing the source.

Host JVM dependencies are invisible to Guest code. The build produces a single application artifact. You cannot load another project's compiled classes at runtime.
