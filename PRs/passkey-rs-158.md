---
repo: 1Password/passkey-rs
status: open
opened: 2026-12-26
language: Rust
---
# passkey-rs#158: no panic on truncated CTAPHID packets

- PR: https://github.com/1Password/passkey-rs/pull/158
- Size: +42 -2

## Bug
`ChannelHandler::handle_packet` sliced by the declared payload length and panicked on a short packet.

## Fix
Ignore truncated initialization and continuation packets; a whole packet can still complete the message.

## Tests
New test that panics before and passes after. Full workspace suite, fmt and clippy (both crypto backends) pass on macOS; Linux, Windows and wasm jobs not run locally.

## Explaining it
A length field read from a device is untrusted input and has to be checked against the bytes actually received.
