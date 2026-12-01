"""`fence` command line: check a diff against the issue it should resolve."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys

from . import __version__
from .diff import files_from_patches, parse_diff
from .issue import Issue
from .render import markdown, text
from .scope import check

ORIGIN = re.compile(r"github\.com[:/]([\w.-]+/[\w.-]+?)(?:\.git)?/?$")
PR_REF = re.compile(r"^(?:https://github\.com/)?([\w.-]+/[\w.-]+)(?:#|/pull/)(\d+)$")


def _read(path: str) -> str:
    if path == "-":
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def _issue(a) -> Issue:
    if a.issue:
        raw = _read(a.issue)
        if a.issue.endswith(".json"):
            d = json.loads(raw)
            return Issue.from_text(d.get("title", ""), d.get("body", ""), d.get("number"))
        first, _, rest = raw.partition("\n")
        return Issue.from_text(first.lstrip("# ").strip(), rest)
    return Issue.from_text(a.title or "", a.body or "")


def _emit(rep, a) -> int:
    if a.format == "json":
        print(json.dumps(rep.to_dict(), indent=2))
    elif a.format == "markdown":
        print(markdown(rep))
    else:
        print(text(rep))
    if a.fail_over is not None and rep.out_fraction > a.fail_over:
        return 1
    return 0


def cmd_check(a) -> int:
    if not (a.issue or a.title or a.body):
        sys.exit("fence: give the issue with --issue FILE or --title/--body")
    raw = _read(a.diff)
    if a.diff.endswith(".json"):
        d = json.loads(raw)
        files = files_from_patches(d["files"]) if "files" in d else parse_diff(d.get("diff", ""))
    else:
        files = parse_diff(raw)
    return _emit(check(_issue(a), files), a)


def cmd_github(a) -> int:
    from .github import GitHub, linked_issues

    m = PR_REF.match(a.pr)
    if not m:
        sys.exit("fence: PR must look like owner/repo#123 or a pull URL")
    repo, num = m.group(1), int(m.group(2))
    gh = GitHub(os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN"), repo)
    pr = gh.call("GET", f"/pulls/{num}")
    refs = [(repo, a.issue_number)] if a.issue_number else linked_issues(pr.get("body") or "", repo)
    if not refs:
        sys.exit(f"fence: {a.pr} links no issue; pass --issue-number N")
    issue = Issue.merge([gh.issue(n, repo=r) for r, n in refs])
    return _emit(check(issue, gh.pr_files(num)), a)


def _fail(msg: str) -> SystemExit:
    """Precheck errors exit 2, so `--exit-code` callers never read a failure as a flag (1)."""
    print(f"fence precheck: {msg}", file=sys.stderr)
    return SystemExit(2)


def _git(*args: str) -> str:
    try:
        return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        raise _fail(f"git {' '.join(args)} failed: {(getattr(e, 'stderr', '') or str(e)).strip()}") from None


def cmd_precheck(a) -> int:
    """Check the current branch (committed and uncommitted changes since the merge base) before a PR exists."""
    if a.issue_number is not None:
        from .github import GitHub

        url = _git("remote", "get-url", "origin").strip() if not a.repo else ""
        m = ORIGIN.search(url)
        repo = a.repo or (m.group(1) if m else None)
        if not repo:
            raise _fail(f"cannot read a GitHub repository from origin ({url}); pass --repo")
        try:
            issue = GitHub(os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN"), repo).issue(a.issue_number)
        except (OSError, ValueError) as e:  # urllib errors are OSErrors
            raise _fail(f"could not read issue #{a.issue_number}: {e}") from None
    elif a.issue or a.title or a.body:
        try:
            issue = _issue(a)
        except (OSError, ValueError, AttributeError) as e:
            raise _fail(f"could not read {a.issue}: {e}") from None
    else:
        raise _fail("give the task with --issue FILE, --title/--body or --issue-number N")
    base = _git("merge-base", a.base, "HEAD").strip()
    # Whole-repo diff, fixed prefixes, unquoted paths, whatever the user's diff.relative/noprefix/quotePath settings.
    raw = _git(
        "-c",
        "core.quotePath=false",
        "diff",
        "--no-color",
        "--no-ext-diff",
        "--no-relative",
        "--src-prefix=a/",
        "--dst-prefix=b/",
        base,
    )
    files = parse_diff(raw)
    if not files:
        print(f"fence precheck: no changes since {a.base}", file=sys.stderr)
    rep = check(issue, files)
    code = _emit(rep, a)
    return 1 if a.exit_code and rep.flagged else code


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="fence", description="Fence: flag the parts of a pull request that go beyond what its issue asked for."
    )
    ap.add_argument("--version", action="version", version=f"fence {__version__}")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def outputs(p):
        p.add_argument("--format", choices=["text", "json", "markdown"], default="text")
        p.add_argument(
            "--fail-over", type=float, default=None, help="exit 1 if the out-of-scope fraction is above this"
        )

    c = sub.add_parser("check", help="check a local diff against an issue")
    c.add_argument(
        "--diff", required=True, help="unified diff file, or JSON with files[{filename,patch}] ('-' = stdin)"
    )
    c.add_argument("--issue", help="issue as JSON {title, body} or Markdown (first line = title)")
    c.add_argument("--title", help="issue title (instead of --issue)")
    c.add_argument("--body", help="issue body (instead of --issue)")
    outputs(c)
    c.set_defaults(func=cmd_check)

    g = sub.add_parser("github", help="check a GitHub PR against the issue it closes (GITHUB_TOKEN optional)")
    g.add_argument("pr", help="owner/repo#123 or https://github.com/owner/repo/pull/123")
    g.add_argument("--issue-number", type=int, help="issue to compare against (default: the ones the PR closes)")
    outputs(g)
    g.set_defaults(func=cmd_github)

    pc = sub.add_parser(
        "precheck", help="check your branch against the task before opening a PR (for agents and pre-push hooks)"
    )
    pc.add_argument("--issue", help="task as JSON {title, body} or Markdown (first line = title)")
    pc.add_argument("--title", help="task title (instead of --issue)")
    pc.add_argument("--body", help="task body (instead of --issue)")
    pc.add_argument("--issue-number", type=int, help="read the task from this GitHub issue of --repo")
    pc.add_argument("--repo", help="owner/name for --issue-number (default: the origin remote)")
    pc.add_argument("--base", default="origin/main", help="branch the PR will target (default: origin/main)")
    pc.add_argument("--exit-code", action="store_true", help="exit 1 if any part is flagged (2 = could not read)")
    outputs(pc)
    pc.set_defaults(func=cmd_precheck)

    a = ap.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
