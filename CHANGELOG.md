# Changelog

## v0.1.1 (2026-12-01)

- CLI: new `fence precheck` checks the current branch (committed and uncommitted changes since the merge base
  with `--base`, default `origin/main`) against the task before a PR exists. The task comes from `--issue FILE`,
  `--title/--body`, or `--issue-number N` (read from GitHub). `--exit-code` exits 1 when any part is flagged and 2
  when the issue cannot be read, for agents and pre-push hooks.
- Action: PR- and issue-controlled text in the comment (paths, reasons) is escaped: no raw HTML, no broken table
  rows, and @-mentions do not ping anyone.
- Action: API errors and rate limits print a warning and exit 0, so Fence never fails a contributor's PR.
- Action: `actions/setup-python` is pinned to a commit SHA.
- GitHub client: pagination stops at the first short page (fewer API calls).
- Docs pin the Action to `@v0.1.1`.

## v0.1.0 (2026-12-01)

- First release: `fence check` and `fence github` CLI, Python API (`check`, `Issue`, `parse_diff`) and the
  composite GitHub Action. Archived on Zenodo as 10.5281/zenodo.24716182.
