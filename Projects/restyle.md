# Shopify/restyle

UI component system for React Native, in TypeScript. (Polaris React, Shopify's better-known UI library, is archived.)

- PRs target `master`. Add a line under "Next" in CHANGELOG.md.
- No yarn installed here: use `npx --yes yarn@1 install --frozen-lockfile --ignore-scripts`.
- Checks: `npx eslint '**/*.{ts,tsx}'`, `npx tsc --noEmit`, `npx jest`.
- Slow-moving: last merge before this work was 2026-09-29.

## Triage
| Issue | Result |
|---|---|
| #299, #267 | Fix in #362 |
| #307 | `textShadow` props work in a unit test; not reproduced on a device |
