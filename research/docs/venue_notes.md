# Venues (checked 1 Dec 2026 on the official pages)

Fence has one combined short paper (tool + measurement on 54,058 AIDev PRs + the PAIChecker negative result) and a
deferred tool-demo paper that waits for human labels on the gold sheet.

| Venue | Deadline (AoE) | Length | Fit |
|---|---|---|---|
| **ICPC 2027 RENE** (Replications and Negative Results) | abstract **Fri 11 Dec 2026**, paper **Fri 18 Dec 2026**; notification 14 Jan, camera-ready 29 Jan 2027 | 10 + 2 pages IEEE for new negative results (from rd0-jinx's notes, 10 Nov; recheck the call) | Good for the negative result (rules and text similarity do not beat PR size on PAIChecker). Needs a longer paper. rd0-jinx also plans a RENE paper, so the two must be distinct |
| **FSE 2027 Tool Demonstrations** | **Tue 26 Jan 2027**; notification 17 Mar, camera-ready 2 Apr | 4 + 1 pages ACM; screencast expected | The deferred tool-demo paper, after the gold sheet is labelled. Rule: the tool must not already be a main contribution of a research paper |
| **FSE 2027 Ideas, Visions and Reflections** | **Fri 12 Feb 2027** | see call | Only if reframed as a reflection on size confounds in scope-creep detection |
| FSE 2027 Industry Papers | Sat 23 Jan 2027 | 5 + 1 or 10 + 2 | Poor: needs an industrial context |
| MSR 2027 Technical (incl. 4-page short papers) | passed (23 Oct 2026) | 4 + 1 | Missed |
| MSR 2027 Mining Challenge | abstract 18 Dec, paper 23 Dec 2026 | see call | Poor: the challenge datasets are GitSkills and SpecMine, not AIDev |
| ICSE 2027 workshops (LLM4Code, AGENT, AGENTVERIFY, IDE) | passed (13-20 Nov 2026) | 4-8 incl. refs | Missed |

## Recommendation (needs the user's decision)

1. **Now:** expand the combined paper into a RENE negative-results paper (deadline 18 Dec), centred on "a
   transparent issue-vs-diff checker does not beat PR size on human scope-creep labels", with the AIDev prevalence
   as context. Requires the RENE page limits to be rechecked.
2. **After labels:** the FSE 2027 Tool Demos paper (26 Jan) with measured precision/recall on the 300-PR gold sheet.
3. Keep the two papers' main contributions separate and have each cite the other as under review.
