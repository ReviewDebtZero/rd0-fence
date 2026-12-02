# rd0-fence checklist

Owner: **Harshul** decides and merges; **Devin** builds and opens PRs. Status as of 1 Dec 2026.

## Tool

- [x] `rd0-fence` package, `fence check` / `fence github` CLI, composite Action (one marker comment, edited in place)
- [x] v0.1.0 on PyPI, GitHub Release, Zenodo DOI 10.5281/zenodo.24716182 (concept 10.5281/zenodo.24716181)
- [x] v0.1.1: `fence precheck`, escaped comment, fail-open Action, SHA-pinned setup-python, CHANGELOG (PR #11); on PyPI, GitHub Release, Zenodo DOI 10.5281/zenodo.24734904
- [x] DOI in CITATION.cff and README badges (PR #10)
- [ ] Action pinned to a moving `v0` tag for users — after v0.1.1
- [ ] Replay the Action on real repositories' recent agent PRs (dry run, no comments) and report what it would post

## Benchmark and research

- [x] Dataset survey, experiment design, 54,058-PR AIDev corpus, prevalence with CIs
- [x] Baselines (PR size, file count, top-level dirs, TF-IDF) and PAIChecker comparison: PR size wins (0.757 vs 0.577)
- [x] Copilot size analysis, Fence+size combination (+0.002 AUROC), merge analysis, latency
- [x] Data card (`research/docs/DATA_CARD.md`)
- [x] Comparison with existing tools (`research/docs/commercial_tools_comparison.md`): CodeRabbit has an out-of-scope check
- [ ] **Human labels on the 300-PR gold sheet** — Harshul recruits 2 annotators; then `agreement.py` gives precision/recall/κ
- [ ] Head-to-head vs CodeRabbit and an LLM prompt on the gold sheet — needs Harshul's approval and a cost cap

## Papers

- [x] Combined short paper with the negative result as a headline (PR #8)
- [ ] Venue decision (`research/docs/venue_notes.md`): ICPC RENE 18 Dec 2026 vs waiting for FSE Tool Demos 26 Jan 2027 — Harshul
- [x] Every reference checked against arXiv or Crossref: titles and authors match; full author lists for ParanoiaEval and the failed-agent-PR study; self-citations marked in preparation, not under review
- [ ] Reviewer panel and claim audit — after the venue decision
- [ ] Fill in the full author lists for ParanoiaEval and the failed-agent-PR study
- [ ] Tool-demo paper with measured precision — after human labels

## Launch

- [x] Banner, README chart and GIF, demo video, Netlify site (rd0-fence.netlify.app)
- [ ] Update site and README copy after v0.1.1 and after human labels
