---
repo: 1Password/passkey-rs
status: open
opened: 2026-12-26
language: Rust
---
# passkey-rs#157: filtered allow list no longer means any credential

- PR: https://github.com/1Password/passkey-rs/pull/157
- Size: +65 -1

## Bug
After #154, `authenticate` dropped 1023 byte credential IDs, and an `allow_credentials` list filtered down to nothing let any credential for the RP sign.

## Fix
Keep IDs up to 1023 bytes and return `CredentialNotFound` when a non-empty list is filtered to nothing.

## Tests
New test: authentication succeeds with an unlisted credential before, fails after. Full workspace suite, fmt and clippy (both crypto backends) pass on macOS; Linux, Windows and wasm jobs not run locally.

## Explaining it
An empty list means "no restriction" to the authenticator, so filtering input must not turn a restriction into none.
