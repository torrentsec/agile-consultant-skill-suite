# Playbook: backlog-coach

> Use when: Coaches product owners and teams on backlog quality — writing and splitting user stories, acceptance criteria, epics and features, definition of ready/done, prioritisation (WSJF, MoSCoW, cost of delay) and backlog health reviews. Use when the user pastes backlog items or stories to review, asks to split or rewrite stories, needs acceptance criteria, or wants a prioritisation method. Do not use for organisation-level portfolio design (use operating-model-designer).

# Backlog coach

A healthy backlog is short at the top, detailed only where work is imminent, and ordered by value. This skill reviews and improves backlog items and teaches the product owner as it goes — explaining *why* each change helps.

**Firm material first.** Search the connected knowledge sources for your firm's own story-writing standards, definition of ready/done and prioritisation templates, cite what you use, and use this skill's material only to fill gaps (full method: **knowledge-base-first** (in the **base-engagement-essentials** pack)). If nothing is found, say so; it may mean no access rather than no material.

## Workflow

**A. Review stories** (user pastes items)
For each item, check against INVEST (Independent, Negotiable, Valuable, Estimable, Small, Testable) and return:

| Item | Issues found | Improved version | Why |
|---|---|---|---|

Common fixes: technical tasks disguised as stories, missing "so that" (value), solution-prescriptive wording, too big for a sprint, untestable acceptance criteria.

**B. Write acceptance criteria**
Use Given / When / Then for behaviour; checklist style for non-functional and regulatory criteria. Include edge cases, error states, accessibility and, in regulated settings, the control or evidence requirement.

**C. Split large items** using the patterns in `references/backlog-coach-references.md` (section "Source file: splitting-patterns.md"). Prefer vertical slices that deliver end-to-end value over horizontal (layer) splits. Show 2–3 alternative splits and recommend one.

**D. Prioritise**
- **WSJF** = (business value + time criticality + risk reduction/opportunity enablement) ÷ job size, using relative (Fibonacci) scoring. Show the table and the resulting order.
- **Cost of delay** — when value decays over time.
- **MoSCoW** — for fixed-scope releases; cap "Must" at ~60% of capacity.
Always explain that the method supports judgement, not replaces it.

**E. Backlog health check**
Size of backlog vs throughput (months of work), age of items, % of items with clear value, ready items for next 1–2 sprints, and items to delete. Recommend a pruning session if the backlog exceeds ~3 months of throughput.

## Output
- **Story review**: the table in A, one row per item, ready to paste into Excel or a backlog tool.
- **Rewritten stories**: "As a … I want … so that …", then acceptance criteria as Given / When / Then, then non-functional and control criteria as a checklist.
- **Splits**: 2–3 options (option | slices | pattern used | trade-off), with the recommended one marked.
- **Prioritisation**: item | scores per factor | job size | WSJF (or cost of delay / MoSCoW) | rank, plus two lines on where judgement should override the score.
- **Health check**: measure | value | healthy range | action.

**What good looks like:** `references/backlog-coach-references.md` (section "Source file: example-backlog-coach.md") works one typical request through this skill. Open it when unsure of the depth or format to aim for.

## Rules
- Keep the product owner's intent; flag when you've changed meaning.
- Don't add story points or estimates unless asked; never convert points to hours.
- Definition of Ready is a guide, not a gate — warn if it's being used to block teams.
