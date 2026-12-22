# amber-lang/amber

Compiler from the Amber language to Bash, written in Rust. Docs live in `amber-lang/amber-docs`.

- **PRs go to `staging`**, not `main`. Docs PRs go to `main` of amber-docs.
- `heraclitus` is a git submodule: `git submodule update --init`.
- Tests: `cargo test`. On this Mac about 48 tests fail on a clean checkout too; `env_var_load` is flaky.

## Triage
| Issue | Result |
|---|---|
| #1146 | Documented in amber-docs#235 |
| #298 | Fix in #1250 |
| #1112, #1003, #1050 | Already fixed on `staging` |
| #1049 | Generated code changed; the `eval` path no longer appears |
| #1048 | Subtype part already covered by open PR #1248 |
| #1178 | Behaves as designed (`is` is compile-time) |
| `lines()` loop + `suppress` (found by testing) | Fix in #1251 |
| `sleep` error redirect (found by testing) | Fix in #1252 |

## Queued
- `silent`/`suppress` do nothing on background commands: `cmd & >/dev/null 2>&1` puts the redirect after `&`, so output still prints. Same lines of `cmd.rs` as #1250, so submit after it merges.
