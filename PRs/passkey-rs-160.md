---
repo: 1Password/passkey-rs
status: open
opened: 2026-12-26
language: Rust
---
# passkey-rs#160: accept null timeout and requireResidentKey

- PR: https://github.com/1Password/passkey-rs/pull/160
- Size: +41 -3

## Bug
An explicit `null` in either field failed the whole options object. Found by reading the code; no reported case.

## Fix
The lenient deserializers now treat `null` as absent.

## Tests
New test that fails before and passes after. Full workspace suite, fmt and clippy (both crypto backends) pass on macOS; Linux, Windows and wasm jobs not run locally.

## Explaining it
A custom serde deserializer that calls `deserialize_any` loses the `null` handling that `Option` gives for free.
