---
repo: ipython/ipython
status: posted
date: 2026-12-21
---
# Review of ipython#15319: attached quoted magic arguments

- PR: https://github.com/ipython/ipython/pull/15319 (issue #12729)
- Type: comment review

## Checked
Ran the PR's tests (4 passed) and confirmed the main new test fails without the fix.

## Findings
1. `--path="foo"` now strips the quotes where `main` keeps them; undocumented and untested.
2. Option-looking text inside a quoted positional gets rewritten.
3. Abbreviated options (`--pa="a b"`) are still unhandled, same as `main`.

AI-assisted (Claude Code), disclosed in the review.
