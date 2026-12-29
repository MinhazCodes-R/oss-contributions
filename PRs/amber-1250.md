---
repo: amber-lang/amber
status: merged
opened: 2026-12-22
language: Rust
---
# amber#1250: `silent`/`suppress` cover whole pipelines

- PR: https://github.com/amber-lang/amber/pull/1250
- Fixes: https://github.com/amber-lang/amber/issues/298
- Replaces: https://github.com/amber-lang/amber/pull/1235
- Size: +59

## Bug
A redirect binds only to the last command of a pipeline, so `silent $cat missing | grep x$` still printed `cat`'s error.

## Fix
In `src/modules/command/cmd.rs`, a silenced or suppressed command containing `|`, `;`, `&` or a newline is wrapped in `{ ...; }` before the redirect. Plain commands and trailing `&` generate the same code as before.

## Tests
Two validity tests (fail before, pass after) and two compile tests.

## What went wrong on the first attempt
#1235 targeted `main`; amber takes PRs on `staging`. The diff showed 45k lines and a maintainer closed it.

## Explaining it
A redirect like `>/dev/null` attaches to one command. In `a | b >/dev/null`, only `b` is redirected. Braces group the commands into one compound command, so the redirect applies to all of them, and unlike `( ... )` they don't start a subshell.

## Review follow-up (2026-12-22)
CodeRabbit noted that closing the group with `; }` broke commands ending in a `# comment` or `;`. Reproduced, then closed the group with a newline and added `silent_pipeline_terminators.ab`.
