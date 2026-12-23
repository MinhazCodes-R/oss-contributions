---
repo: amber-lang/amber
status: merged
opened: 2026-12-22
language: Amber
---
# amber#1254: Keep quotes that are part of a `.env` value

- PR: https://github.com/amber-lang/amber/pull/1254

## Bug
`MSG=say "hello"` lost its closing quote.

## Fix
Strip quotes only when they wrap the whole value.

## Tests
Extended `env_file_load.ab`; fails before.

## Explaining it
Opening and closing quotes were removed independently. Unterminated quotes are now kept.
