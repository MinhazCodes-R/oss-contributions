---
repo: 1Password/arboard
status: open
opened: 2026-12-27
language: Rust
---
# arboard#271: keep the clipboard when no file path is valid (macOS)

- PR: https://github.com/1Password/arboard/pull/271
- Size: +20 -2

## Bug
`set().file_list` with no usable path returned an error but had already emptied the clipboard.

## Fix
Clear the pasteboard only after the paths have been checked.

## Tests
Unit test on a private pasteboard; fails before, passes after. fmt and clippy clean. Only that test was run.

## Explaining it
A call that fails should leave things as they were, so validate the input before the destructive step.
