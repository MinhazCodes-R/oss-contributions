---
repo: 1Password/arboard
status: open
opened: 2026-12-22
language: Rust
---
# arboard#266: no crash on empty image (macOS)

- PR: https://github.com/1Password/arboard/pull/266
- Size: +18 -0

## Bug
`set_image` with an empty buffer segfaulted on macOS.

## Fix
Return `ConversionFailure` for an empty buffer or zero dimension, as the Linux backend does.

## Tests
Unit test on `image_from_pixels`; segfaults before, passes after. Clipboard integration tests not run locally.

## Explaining it
A safe Rust API should never crash the process; the input check has to happen before calling into CoreGraphics through `unsafe`.
