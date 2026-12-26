---
repo: square/kotlinpoet
status: merged
opened: 2026-12-22
language: Kotlin
---
# kotlinpoet#2465: escape keyword enum constants in annotations

- PR: https://github.com/square/kotlinpoet/pull/2465
- Size: +30 -5

## Bug
Enum constants named like keywords (`in`, `object`) in annotations generated code that did not compile.

## Fix
Use `%N` (escapes keywords) instead of `%L` in the reflection, mirror and KSP paths.

## Tests
New test in `AnnotationSpecTest` for reflection and mirror paths; fails before. KSP paths have no dedicated test.

## Explaining it
`%L` pastes a value as is; `%N` treats it as a name and adds backticks when needed.
