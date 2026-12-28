---
repo: amber-lang/amber
status: merged
opened: 2026-12-22
language: Rust
---
# amber#1252: `sleep` error redirected to fd 22

- PR: https://github.com/amber-lang/amber/pull/1252
- No issue filed; found by compiling edge cases
- Size: +18 -7

## Bug
`suppress sleep(-1)` generated `echo "..." >&22>/dev/null`, so Bash reported `22: Bad file descriptor`.

## Fix
`src/modules/builtin/sleep.rs` emits the redirects space-separated, before `>&2`.

## Tests
A validity test (fails before, passes after).

## Explaining it
Bash applies redirects left to right. `2>/dev/null >&2` first discards stderr, then points stdout at the same place, so the message is hidden. In the reverse order stdout would get the original stderr and the message would still print.

## Review follow-up (2026-12-22)
Mte90 asked for the test to live in the existing `sleep.ab`. Moved it there and removed the separate file.
