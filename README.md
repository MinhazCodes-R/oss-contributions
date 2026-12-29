# Open source contributions

Record of contributions from [MinhazCodes-R](https://github.com/MinhazCodes-R) to repositories I don't own. Open this folder as an Obsidian vault, or browse it on GitHub.

_Last updated: 2026-12-29_

## Dashboard

| Merged | Open | Closed unmerged | Reviews |
|---|---|---|---|
| 8 | 12 | 1 | 1 |

## Pull requests

| Status | PR | What | Opened | Note |
|---|---|---|---|---|
| ✅ Merged | [ouch#1156](https://github.com/ouch-org/ouch/pull/1156) | Match file extensions regardless of case | 2026-12-22 | [note](PRs/ouch-1156.md) |
| ✅ Merged | [amber-docs#235](https://github.com/amber-lang/amber-docs/pull/235) | Document that `and`/`or` don't short-circuit function calls | 2026-12-21 | [note](PRs/amber-docs-235.md) |
| ✅ Merged | [amber#1250](https://github.com/amber-lang/amber/pull/1250) | Make `silent`/`suppress` cover whole pipelines | 2026-12-22 | [note](PRs/amber-1250.md) |
| ✅ Merged | [amber#1251](https://github.com/amber-lang/amber/pull/1251) | Stop `lines()` loops reading the wrong file under `suppress`/`silent` | 2026-12-22 | [note](PRs/amber-1251.md) |
| ✅ Merged | [amber#1252](https://github.com/amber-lang/amber/pull/1252) | Fix `sleep` error redirect going to file descriptor 22 | 2026-12-22 | [note](PRs/amber-1252.md) |
| 🟡 Open | [restyle#362](https://github.com/Shopify/restyle/pull/362) | Fix compose types for themes without `borderRadii`/`zIndices` | 2026-12-22 | [note](PRs/restyle-362.md) |
| 🟡 Open | [toxiproxy#813](https://github.com/Shopify/toxiproxy/pull/813) | Keep toxicity on `toxic update` | 2026-12-22 | [note](PRs/toxiproxy-813.md) |
| ✅ Merged | [kotlinpoet#2465](https://github.com/square/kotlinpoet/pull/2465) | Escape keyword enum constants in annotations | 2026-12-22 | [note](PRs/kotlinpoet-2465.md) |
| 🟡 Open | [arboard#266](https://github.com/1Password/arboard/pull/266) | Return an error for empty images on macOS | 2026-12-22 | [note](PRs/arboard-266.md) |
| 🟡 Open | [toxiproxy#814](https://github.com/Shopify/toxiproxy/pull/814) | Let proxies returned by `Populate` be saved | 2026-12-22 | [note](PRs/toxiproxy-814.md) |
| 🟡 Open | [toxiproxy#815](https://github.com/Shopify/toxiproxy/pull/815) | Close `timeout` connections while data flows | 2026-12-22 | [note](PRs/toxiproxy-815.md) |
| ✅ Merged | [amber#1254](https://github.com/amber-lang/amber/pull/1254) | Keep quotes that are part of a `.env` value | 2026-12-22 | [note](PRs/amber-1254.md) |
| 🟡 Open | [restyle#363](https://github.com/Shopify/restyle/pull/363) | Update styles when object props change | 2026-12-22 | [note](PRs/restyle-363.md) |
| ✅ Merged | [kotlinpoet#2466](https://github.com/square/kotlinpoet/pull/2466) | Escape `Char` annotation values in KSP | 2026-12-22 | [note](PRs/kotlinpoet-2466.md) |
| ❌ Closed | [amber#1235](https://github.com/amber-lang/amber/pull/1235) | Same fix, wrong base branch (replaced by #1250) | 2026-12-21 | [note](PRs/amber-1250.md) |
| 🟡 Open | [passkey-rs#157](https://github.com/1Password/passkey-rs/pull/157) | Stop a filtered allow list from accepting any credential | 2026-12-26 | [note](PRs/passkey-rs-157.md) |
| 🟡 Open | [passkey-rs#158](https://github.com/1Password/passkey-rs/pull/158) | Ignore truncated CTAPHID packets instead of panicking | 2026-12-26 | [note](PRs/passkey-rs-158.md) |
| 🟡 Open | [passkey-rs#159](https://github.com/1Password/passkey-rs/pull/159) | Accept the largest CTAPHID message | 2026-12-26 | [note](PRs/passkey-rs-159.md) |
| 🟡 Open | [passkey-rs#160](https://github.com/1Password/passkey-rs/pull/160) | Accept `null` for `timeout` and `requireResidentKey` | 2026-12-26 | [note](PRs/passkey-rs-160.md) |
| 🟡 Open | [arboard#271](https://github.com/1Password/arboard/pull/271) | Keep the clipboard when no file path is valid on macOS | 2026-12-27 | [note](PRs/arboard-271.md) |
| 🟡 Open | [arboard#272](https://github.com/1Password/arboard/pull/272) | Decode non-UTF-8 and `localhost` file URIs on Linux | 2026-12-27 | [note](PRs/arboard-272.md) |

## Reviews

| PR | Opened | Note |
|---|---|---|
| [ipython#15319](https://github.com/ipython/ipython/pull/15319) | 2026-12-21 | [note](Reviews/ipython-15319.md) |

## Projects
- [amber](Projects/amber.md)
- [ipython](Projects/ipython.md)
- [restyle](Projects/restyle.md)
- [toxiproxy](Projects/toxiproxy.md)
- [kotlinpoet](Projects/kotlinpoet.md)
- [arboard](Projects/arboard.md)
- [passkey-rs](Projects/passkey-rs.md)
- [agentic_security](Projects/agentic_security.md)
- [Other projects looked at](Projects/others.md)

## Before opening a PR
1. Check the repo's default branch and the base of recently merged PRs.
2. Read CONTRIBUTING.md / AGENTS.md, especially AI and duplicate-PR rules.
3. Search open and closed PRs for the issue, and check for claim comments.
4. Reproduce the bug on the latest development branch; many open issues are already fixed.
5. Write the failing test first, then compare the full suite against a clean baseline.
6. Read the diff yourself and disclose AI use.
