---
repo: 1Password/passkey-rs
status: open
opened: 2026-12-26
language: Rust
---
# passkey-rs#159: accept the largest CTAPHID message

- PR: https://github.com/1Password/passkey-rs/pull/159
- Size: +31 -2

## Bug
`Message::new` rejected 7609 bytes, the CTAPHID maximum (57 + 128 * 59).

## Fix
Round the continuation packet count up instead of adding one.

## Tests
New test that sends and reassembles 7609 bytes and rejects 7610. Full workspace suite, fmt and clippy (both crypto backends) pass on macOS; Linux, Windows and wasm jobs not run locally.

## Explaining it
`n / size + 1` over-counts by one when `n` divides exactly; `div_ceil` does not.
