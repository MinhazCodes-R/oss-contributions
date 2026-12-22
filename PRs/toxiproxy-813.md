---
repo: Shopify/toxiproxy
status: open
opened: 2026-12-22
language: Go
---
# toxiproxy#813: keep toxicity on toxic update

- PR: https://github.com/Shopify/toxiproxy/pull/813
- Size: +48 -2

## Bug
`toxiproxy-cli toxic update` without `--toxicity` reset toxicity to 1.0.

## Fix
The CLI passes `-1` (keep the current value) instead of a default of 1.0.

## Tests
New test in `cmd/cli`; fails before, passes after. Reproduced against a local server.

## Explaining it
The Go client already used `-1` to mean "unchanged"; the CLI never sent it. A flag default silently overwrote server state.
