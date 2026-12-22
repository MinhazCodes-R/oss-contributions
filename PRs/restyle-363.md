---
repo: Shopify/restyle
status: open
opened: 2026-12-22
language: TypeScript
---
# restyle#363: Update styles when object props change

- PR: https://github.com/Shopify/restyle/pull/363

## Bug
Changing a responsive or object prop kept the old style.

## Fix
Serialize objects with `JSON.stringify` in the `useMemo` key.

## Tests
New `useRestyle` test; fails before.

## Explaining it
A template string turns every object into `[object Object]`, so React saw no change.
