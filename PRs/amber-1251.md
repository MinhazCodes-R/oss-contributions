---
repo: amber-lang/amber
status: merged
opened: 2026-12-22
language: Rust
---
# amber#1251: `lines()` loop reads the wrong file

- PR: https://github.com/amber-lang/amber/pull/1251
- No issue filed; found by compiling edge cases
- Size: +46 -11

## Bug
Inside `suppress` or `silent`, `for line in lines("data.txt")` generated `cat "data.txt"2>/dev/null`. Bash reads that as the file `data.txt2`.

## Fix
`src/modules/loops/iter_loop.rs` now builds the command as space-separated parts, matching `lines.rs`.

## Tests
A validity test with both `data.txt` and `data.txt2` (fails before, passes after) and a compile test.

## Explaining it
In Bash, a digit is only a file descriptor number when it stands on its own before `>`. Glued to a word, it becomes part of the word, so `"data.txt"2>x` means the argument `data.txt2` and the redirect `>x`.
