---
repo: Shopify/toxiproxy
status: open
opened: 2026-12-22
language: Go
---
# toxiproxy#815: Close `timeout` connections while data flows

- PR: https://github.com/Shopify/toxiproxy/pull/815

## Bug
The `timeout` toxic never closed a connection that kept sending.

## Fix
Create the timer once, outside the loop.

## Tests
New test writes every 20 ms against a 200 ms timeout; fails before.

## Explaining it
`time.After` inside a `for`/`select` makes a new timer on every iteration.
