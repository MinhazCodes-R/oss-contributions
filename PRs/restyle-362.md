---
repo: Shopify/restyle
status: open
opened: 2026-12-22
language: TypeScript
---
# restyle#362: compose types for themes without optional keys

- PR: https://github.com/Shopify/restyle/pull/362
- Fixes: https://github.com/Shopify/restyle/issues/299, https://github.com/Shopify/restyle/issues/267
- Size: +25 -1

## Bug
`composeRestyleFunctions` with `border` or `position` failed to type-check if the theme had no `borderRadii` or `zIndices`, although both are optional.

## Fix
In `src/types.ts`, `RestyleFunctionContainer`'s `themeKey` also accepts the keys of `KnownBaseTheme`.

## Tests
`src/test/optionalThemeKeys.ts`, a type-only check (test files are excluded from `tsc`). Fails before, passes after.

## Explaining it
`keyof Theme` only lists keys the user's theme actually has. `border` declares it may read `borderRadii`, which is not in that list, so TypeScript rejected it even though the runtime handles a missing key.
