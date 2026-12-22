---
repo: amber-lang/amber-docs
status: merged
opened: 2026-12-21
merged: 2026-12-22
---
# amber-docs#235: `and`/`or` don't short-circuit function calls

- PR: https://github.com/amber-lang/amber-docs/pull/235
- Issue: https://github.com/amber-lang/amber/issues/1146 (docs half only)
- Size: +28

## Change
Added a warning and a nested-`if` workaround under Logical Operations in the `nightly-alpha` docs.

## Outcome
Merged. Maintainer Mte90: "Good catch!"

## Notes
- The site's callout syntax is `> WARNING: ...`, not GitHub's `> [!WARNING]`.
- Behaviour was taken from the issue's reproduction, not run locally.
- AI-assisted (Claude Code), disclosed in the PR.
