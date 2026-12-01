# Fence benchmark: data card

**What it is.** Agent pull requests from AIDev paired with the GitHub issues they link, scored by Fence for how much
of each PR goes beyond its issue. Plus a 300-PR gold sheet for human per-file labels.

| | |
|---|---|
| Source | AIDev v5, https://huggingface.co/datasets/hao-li/AIDev (CC BY 4.0); task types from AIDev-full v3 |
| Corpus filter | PR links at least one issue with >= 30 characters of body text, and >= 90% of its commit-file rows have a patch (`build_corpus.py`) |
| PRs | 54,058 from 7,149 repositories (36,619 merged, 17,439 not merged) |
| By agent | Claude Code 40,259; Copilot 6,549; OpenAI Codex 5,258; Devin 961; Cursor 786; Google Jules 245 |
| Task types (v3 overlap) | feat 1,087; fix 1,022; refactor 169; docs 162; chore 62; test 60; build 41; ci 16; perf 11 |
| Fence output | `results/pr_scores.parquet`: per-PR reach, flags, categories, severity; Fence marks 2,361 PRs (4.37%) scope-unresolvable |
| Human annotation | none yet (gold sheet below is unlabelled) |
| External labels | PAIChecker scope-creep labels on SWE-bench / SWE-Gym / Multilingual (3,087 usable instances, 455 positive; human-written patches, PR-level) |

## Gold sheet (`research/experiments/label_audit/`)

- 300 PRs, 50 per agent, 1,471 files; simple random within each agent among the 44,186 PRs with 1-20 files and
  <= 3,000 changed lines (seed 13), never conditioned on Fence's output.
- Labels per file: in scope / out of scope / can't tell; per PR: scope unresolvable.
- Fence's own verdicts on it (in `key_do_not_open.csv`, hidden from annotators): 136 PRs with a flag, 476 flagged
  files, 19 PRs scope-unresolvable.

## Known limitations

- **No ground truth yet.** Every prevalence number is Fence's own output, not validated accuracy.
- **Issue as the reference.** An issue that is vague or that the PR author also wrote can make extras look in scope
  (or the reverse); agents' chat instructions are not in AIDev.
- **Patches are per commit.** AIDev stores per-commit file rows without dates, so the PR diff is the joined commit
  patches, not GitHub's squashed diff.
- **Agent mix.** Claude Code is 74% of the corpus; Copilot PRs are much larger (median 15 files), which drives most
  of its higher flag rate.
- **PAIChecker labels are PR-level and on human patches**, so they test ranking, not Fence's per-file reasons.
- Raw corpus files are not in git (AIDev is 22.4 GB); `build_corpus.py` rebuilds them.
