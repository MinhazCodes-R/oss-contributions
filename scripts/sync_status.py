"""Sync README.md and PRs/*.md with GitHub.

Adds new public pull requests, updates statuses, and lists the open ones that need attention.
"""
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


AUTHOR = "MinhazCodes-R"
SINCE = "2026-12-01"
IGNORED = {"square-task-list-completed", "CLAassistant"}  # bots that post as ordinary users
START, END = "<!-- needs-me:start -->", "<!-- needs-me:end -->"
QUERY = """
query($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 50, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { ... on PullRequest {
      url number title state createdAt reviewDecision mergeable
      repository { name }
      commits(last: 1) { nodes { commit { committedDate statusCheckRollup { state } } } }
      comments(last: 30) { nodes { createdAt author { __typename login } } }
      reviews(last: 30) { nodes { createdAt: submittedAt state author { __typename login } } }
    } }
  }
}
"""


def search_prs():
    query = f"author:{AUTHOR} is:pr is:public -user:{AUTHOR} created:>={SINCE} sort:created-asc"
    prs, after = [], None
    while True:
        body = json.dumps({"query": QUERY, "variables": {"q": query, "after": after}}).encode()
        request = urllib.request.Request("https://api.github.com/graphql", data=body)
        request.add_header("Authorization", f"Bearer {os.environ['GH_TOKEN']}")
        with urllib.request.urlopen(request, timeout=60) as response:
            result = json.load(response)
        if result.get("errors"):
            sys.exit(f"Search failed: {result['errors']}")
        search = result["data"]["search"]
        prs += search["nodes"]
        if not search["pageInfo"]["hasNextPage"]:
            return prs
        after = search["pageInfo"]["endCursor"]


def add_new_rows(lines, prs):
    known = {m[0].lower() for m in re.findall(r"(https://github\.com/[\w.-]+/[\w.-]+/pull/(\d+))\)", "\n".join(lines))}
    header = lines.index("| Status | PR | What | Opened | Note |")
    end = header + 2
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    rows = []
    for pr in prs:
        if pr["url"].lower() in known:
            continue
        name, number = pr["repository"]["name"], pr["number"]
        note = pathlib.Path("PRs") / f"{name}-{number}.md"
        link = f"[note]({note.as_posix()})" if note.exists() else "-"
        state = pr["state"].lower()
        title = pr["title"].replace("|", "/")
        rows.append(f"| {LABELS[state]} | [{name}#{number}]({pr['url']}) | {title} | {pr['createdAt'][:10]} | {link} |")
        print(f"added {pr['url']}")
    lines[end:end] = rows
    return len(rows)


def reasons(pr):
    """Why an open PR needs attention. Bot comments are ignored."""
    commit = pr["commits"]["nodes"][0]["commit"]
    events = [e for e in pr["comments"]["nodes"] + pr["reviews"]["nodes"] if e["author"] and e["createdAt"]]
    mine = max([e["createdAt"] for e in events if e["author"]["login"] == AUTHOR] + [commit["committedDate"]])
    others = [
        e for e in events
        if e["author"]["__typename"] != "Bot"
        and e["author"]["login"] not in IGNORED | {AUTHOR}
        and e["createdAt"] > mine
        and e.get("state") != "APPROVED"
    ]
    found = []
    if others:
        last = max(others, key=lambda e: e["createdAt"])
        verb = "requested changes" if last.get("state") == "CHANGES_REQUESTED" else "commented"
        found.append(f"{last['author']['login']} {verb} on {last['createdAt'][:10]}")
    if (commit["statusCheckRollup"] or {}).get("state") in ("FAILURE", "ERROR"):
        found.append("a check is failing")
    if pr["mergeable"] == "CONFLICTING":
        found.append("merge conflict")
    return found


def needs_me(text, prs):
    rows = [
        f"| [{pr['repository']['name']}#{pr['number']}]({pr['url']}) | {'; '.join(why)} |"
        for pr in prs
        if pr["state"] == "OPEN" and (why := reasons(pr))
    ]
    table = "\n".join(["| PR | Why |", "|---|---|", *rows]) if rows else "Nothing right now."
    block = f"{START}\n## Needs me\n\n{table}\n{END}"
    if START in text:
        return re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    return text.replace("## Pull requests", f"{block}\n\n## Pull requests", 1)


def main():
    readme = pathlib.Path("README.md")
    lines = readme.read_text().split("\n")
    prs = search_prs()
    add_new_rows(lines, prs)
    # The search already has the state of most PRs; asking again for each would exhaust the Actions rate limit.
    states = {pr["url"].lower(): pr["state"].lower() for pr in prs}
    counts = dict.fromkeys(LABELS, 0)
    changed = failed = 0

    for i, line in enumerate(lines):
        match = ROW.match(line)
        if not match or not any(line.startswith(f"| {label} |") for label in LABELS.values()):
            continue
        rest, owner, repo, number = match.groups()
        old = next(state for state, label in LABELS.items() if line.startswith(f"| {label} |"))
        try:
            url = f"https://github.com/{owner}/{repo}/pull/{number}".lower()
            state = states.get(url) or fetch_state(owner, repo, number)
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
    updated = needs_me(updated, prs)
    if updated != readme.read_text():
        today = datetime.date.today().isoformat()
        updated = re.sub(r"_Last updated: [\d-]+_", f"_Last updated: {today}_", updated)
        readme.write_text(updated)

    print(f"{counts}, {changed} changed, {failed} failed")
    if failed == sum(counts.values()):
        sys.exit("Every lookup failed")


if __name__ == "__main__":
    main()
