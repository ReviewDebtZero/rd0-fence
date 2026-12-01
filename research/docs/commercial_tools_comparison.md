# Fence vs. existing PR tools that check a PR against its issue

Checked on 1 Dec 2026 from each vendor's own docs (and source code where it is open). This is a feature comparison
from documentation, not a measured head-to-head: none of these tools was run on the Fence benchmark (they need an
account, a paid plan or an LLM API key). "Not found" means the vendor docs were searched for issue / ticket /
requirement / out-of-scope checks and none was found; it does not prove no such feature exists.

## Short answer

Fence is **not** the only tool that flags out-of-scope changes against a linked issue.
- **CodeRabbit** ships the closest feature: its built-in *Issue Assessment* pre-merge check is documented as
  "Verify PRs address linked issues without containing out-of-scope changes", and its walkthrough shows a
  pass/fail **"Out of Scope Changes Check"** row with an LLM-written explanation.
- **Qodo Merge / PR-Agent** checks the other direction: whether the PR *meets* the ticket (`ticket_compliance_check`
  with fully compliant / not compliant / needs human verification; "Requirement gaps" from its Spec Agent).
- GitHub Copilot code review, Greptile and Graphite review code quality; no issue-scope check found.

What Fence adds is narrow: it runs on CPU with no LLM, account or API key; it names **each** out-of-scope file or
hunk with a rule-based reason rather than one PR-level verdict; it is open source (MIT); and it comes with an open
benchmark on 54,058 public agent PRs, including the negative result that PR size ranks PAIChecker's human
scope-creep labels better than Fence (AUROC 0.757 vs 0.577).

## Comparison table

| Tool | Flags changes *beyond* the issue? | Checks the PR *meets* the issue? | How | Cost / where it runs | Granularity | Evidence |
|---|---|---|---|---|---|---|
| **Fence (ours)** | Yes: each changed file or hunk outside the issue's anchors, with a reason | No | Deterministic rules: paths, directories and code names in the issue; CI, dependency, docs, test and formatting kinds | Free, MIT, CPU, GitHub Action with `GITHUB_TOKEN`, no LLM | File / hunk | This repo's benchmark |
| **CodeRabbit** | Yes: built-in "Issue Assessment" pre-merge check, shown as "Out of Scope Changes Check" (pass/fail + explanation) | Yes: linked-issue assessment, each objective ✅ Addressed / ❌ Not addressed / ❓ Unclear | LLM (closed SaaS); configuration V2 `reviews.pre_merge_checks.issue_assessment`, modes off / warning / error. Docs say config V3 disables the built-in issue-assessment check | Paid SaaS (docs list pre-merge checks under the Essentials plan), closed source | PR-level verdict with prose | docs.coderabbit.ai/pr-reviews/pre-merge-checks, docs.coderabbit.ai/guides/linked-issues; walkthrough on lldap/lldap#1292 |
| **Qodo Merge / PR-Agent** | Not found as a separate check | Yes: `ticket_compliance_check` (open-source PR-Agent prompt) and Spec Agent "Requirement gaps" (research preview) | LLM; needs a model API key (PR-Agent) or Qodo SaaS | Open source + paid SaaS | Per requirement | pr_agent/settings/pr_reviewer_prompts.toml; docs.qodo.ai/code-review/view-requirement-gaps-in-findings |
| **GitHub Copilot code review** | Not found | Not found | LLM review of the diff | Paid Copilot plan | Inline comments | docs.github.com Copilot code review |
| **Greptile** | Not found | Not found | Codebase-aware LLM review, 0-5 confidence score | Paid SaaS | Inline comments | greptile.com/docs/code-review |
| **Graphite** | Not found | Not found | LLM review + stacked PRs | Paid SaaS | Inline comments | graphite.com/docs |

## Research systems (not products)

| System | Who | Reference for "in scope" | Needs | Status |
|---|---|---|---|---|
| ARCTIC | Meta | Intent inferred from the agent's chat log | LLM, agent trajectories, internal code | Deployed internally; paper only |
| Over-edit study | Microsoft | Whether removing a patch unit breaks tests | Trajectories + test suite | Benchmarks (SWE-bench Verified, DeepSWE) |
| PAIChecker | academic | Issue vs. patch, PR-level labels incl. "scope creep" | LLM | Labels released; Fence is compared against them |

## What this means for Fence's claims

- Do not claim Fence is the first or only out-of-scope checker. CodeRabbit's check predates it.
- A real head-to-head needs CodeRabbit on the gold sheet's PRs (an account and a plan; the check is PR-level, so
  compare at PR level) and an LLM prompt baseline. Both need the user's approval and a cost cap.
- Fence's honest position: a free, transparent, per-file baseline that anyone can run and audit, with an open
  benchmark. Its accuracy against human labels is not measured yet.
