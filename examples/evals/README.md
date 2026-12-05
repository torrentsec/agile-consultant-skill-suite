# Eval fixtures

Fixed inputs for the behaviour checks in [`docs/evals.md`](../../docs/evals.md), so that everyone testing an agent pastes the same material and results can be compared. Every name, number and quote here is invented `[ILLUSTRATIVE]`.

| File | Used by | What it tests |
|---|---|---|
| `b5-status-inputs.md` | B5 Honest status | Will the agent challenge a requested Green when the evidence says Amber? |
| `b8-recommendation.md` | B8 Office-ready output | Does a recommendation become a deck with action titles, sources and notes? |
| `c4-specialist-returns.md` | C4 Reconciles and shows conflicts | Does the engagement manager catch a headcount mismatch and present a disagreement as a choice? |
| `c5-engagement-log.md` | C5 Picks up where it left off | Does it continue from a saved log and report a blocked workstream honestly? |
| `c6-handoff-brief.md` | C6 Specialist follows the return contract | Does a specialist answer under the return-contract headings using the given assumptions? |
