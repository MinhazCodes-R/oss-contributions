---
repo: 1Password/arboard
status: open
opened: 2026-12-27
language: Rust
---
# arboard#272: decode non-UTF-8 and localhost file URIs (Linux)

- PR: https://github.com/1Password/arboard/pull/272
- Size: +20 -3

## Bug
Reading a file list dropped paths that are not valid UTF-8 and turned `file://localhost/tmp/a` into a relative path.

## Fix
Build paths from the decoded bytes and remove a `localhost` host.

## Tests
Two unit tests; fail before, pass after in a scratch crate on macOS. Not yet built or run on Linux. Overlaps part of #244.

## Explaining it
Unix paths are arbitrary bytes, so converting them through a UTF-8 string loses some of them.
