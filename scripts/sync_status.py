"""Sync PR statuses in README.md and PRs/*.md with GitHub."""
import datetime
import json
import os
import pathlib
import re
import sys
import urllib.request

LABELS = {"merged": "✅ Merged", "open": "🟡 Open", "closed": "❌ Closed"}
ROW = re.compile(r"^\| [^|]+ \|( \[[^\]]+\]\(https://github\.com/([\w.-]+)/([\w.-]+)/pull/(\d+)\) \|.*)$")


def fetch_state(owner, repo, number):
    request = urllib.request.Request(f"https://api.github.com/repos/{owner}/{repo}/pulls/{number}")
    request.add_header("Accept", "application/vnd.github+json")
    if token := os.environ.get("GH_TOKEN"):
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        pr = json.load(response)
    return "merged" if pr["merged_at"] else pr["state"]


def main():
    readme = pathlib.Path("README.md")
    lines = readme.read_text().split("\n")
    counts = dict.fromkeys(LABELS, 0)
    changed = failed = 0

    for i, line in enumerate(lines):
        match = ROW.match(line)
        if not match or not any(line.startswith(f"| {label} |") for label in LABELS.values()):
            continue
        rest, owner, repo, number = match.groups()
        old = next(state for state, label in LABELS.items() if line.startswith(f"| {label} |"))
        try:
            state = fetch_state(owner, repo, number)
        except Exception as error:  # keep the recorded status and try again next run
            print(f"{owner}/{repo}#{number}: {error}", file=sys.stderr)
            state = old
            failed += 1
        counts[state] += 1
        if state == old:
            continue
        print(f"{owner}/{repo}#{number}: {old} -> {state}")
        lines[i] = f"| {LABELS[state]} |{rest}"
        changed += 1
        note = pathlib.Path("PRs") / f"{repo}-{number}.md"
        if note.exists():
            note.write_text(re.sub(r"(?m)^status: \w+$", f"status: {state}", note.read_text(), count=1))

    if not sum(counts.values()):
        sys.exit("No pull request rows found: has the README table changed?")

    text = "\n".join(lines)
    header = "| Merged | Open | Closed unmerged | Reviews |\n|---|---|---|---|\n"
    dashboard = re.compile(re.escape(header) + r"\| \d+ \| \d+ \| \d+ \| (\d+) \|")
    updated = dashboard.sub(
        lambda m: f"{header}| {counts['merged']} | {counts['open']} | {counts['closed']} | {m[1]} |", text
    )
    if updated != readme.read_text():
        today = datetime.date.today().isoformat()
        updated = re.sub(r"_Last updated: [\d-]+_", f"_Last updated: {today}_", updated)
        readme.write_text(updated)

    print(f"{counts}, {changed} changed, {failed} failed")
    if failed == sum(counts.values()):
        sys.exit("Every lookup failed")


if __name__ == "__main__":
    main()
