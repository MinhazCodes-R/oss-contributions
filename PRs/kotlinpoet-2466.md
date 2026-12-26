---
repo: square/kotlinpoet
status: merged
opened: 2026-12-22
language: Kotlin
---
# kotlinpoet#2466: Escape `Char` annotation values in KSP

- PR: https://github.com/square/kotlinpoet/pull/2466

## Bug
Characters such as a quote or newline generated uncompilable code.

## Fix
Escape them in the KSP path, as the reflection path does.

## Tests
Added cases to the KSP `smokeTest`; fails before.

## Explaining it
Two code paths render the same thing and only one escaped.
