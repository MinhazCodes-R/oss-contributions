---
repo: Shopify/toxiproxy
status: open
opened: 2026-12-22
language: Go
---
# toxiproxy#814: Let proxies returned by `Populate` be saved

- PR: https://github.com/Shopify/toxiproxy/pull/814

## Bug
`Populate` did not mark proxies as created, so `Save`/`Disable` failed with HTTP 409.

## Fix
Set `created = true`, as `Proxies` and `Proxy` already do.

## Tests
New test disables a populated proxy; fails before.

## Explaining it
The client uses a flag to choose between create and update; one code path forgot to set it.
