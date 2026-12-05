# Playbook: agile-metrics-okrs

> Use when: Designs measurement for agile and product organisations — OKRs, flow metrics, DORA delivery metrics, outcome KPIs and transformation benefits — and critiques existing metrics or dashboards. Use when the user asks for OKRs, KPIs, a metrics framework, a benefits case for a transformation, or to review velocity/utilisation-style reporting. Not for programme benefits registers and tracking (use transformation-delivery) or full business-case modelling (use quantitative-analysis).

# Agile metrics and OKRs

Good measurement tells leaders whether the organisation is delivering value faster and more safely — and drives better decisions. Bad measurement (velocity league tables, utilisation, story-point targets) drives gaming. This skill designs the former and diagnoses the latter.

**Firm material first.** Search the connected knowledge sources (method: **knowledge-base-first** (in the **base-engagement-essentials** pack)) for the firm's or client's existing metric definitions, OKR guidance and dashboards; reuse their definitions so numbers stay comparable over time.

## Workflow

**A. Design a measurement framework**
1. Clarify the decisions the metrics must support and who uses them (team, team-of-teams, portfolio, exec).
2. Select a balanced set from `references/agile-metrics-okrs-references.md` (section "Source file: metrics-catalogue.md") across four lenses: **outcomes**, **flow**, **quality & stability**, **people/health**. Typically 2–3 per lens per level.
3. For each metric: definition, formula, data source, frequency, owner, baseline, target or direction, and the behaviour it could distort (and the counter-metric that guards against it).
4. Show how team metrics roll up — or explicitly don't roll up — to portfolio views.

   Return one row per metric:

   | Lens | Metric | Definition and formula | Source | Frequency | Owner | Baseline | Target or direction | Decision it informs | Could distort → counter-metric |
   |---|---|---|---|---|---|---|---|---|---|

**B. Write OKRs**
1. Objective: qualitative, inspiring, time-bound (usually a quarter).
2. 2–4 Key Results per objective: measurable **outcomes**, not tasks. Rewrite any activity-based KR ("launch X") into the outcome it's meant to produce ("X% of customers use X weekly").
3. Check alignment: each team-level OKR should visibly contribute to a higher-level objective, without cascading targets mechanically.
4. Aim for ~70% achievement on stretch KRs; flag any KR fully within the team's control as possibly too safe.
5. Return each objective as: **Objective** (one line) → KR table (KR | baseline | target | measured by | contributes to) → one line on what the team will stop doing to make room.

**C. Critique existing metrics**
Flag vanity metrics, activity measures presented as value, cross-team velocity comparisons, utilisation targets, metrics without owners or decisions, and anything that would encourage gaming. Recommend replacements.

**D. Transformation benefits**
Link the transformation to 3–5 benefit lines (e.g. time-to-market, cost of change, quality/incidents, customer outcomes, engagement). For each: baseline, target, measurement method, attribution caveat. Mark unverified figures `[ILLUSTRATIVE]`.

**What good looks like:** `references/agile-metrics-okrs-references.md` (section "Source file: example-agile-metrics-okrs.md") works one typical request through this skill. Open it when unsure of the depth or format to aim for.

## Rules
- Never use velocity or story points to compare teams or as a productivity target.
- Outcomes over outputs; trends over snapshots.
- Every metric must name the decision it informs; otherwise drop it.
- Don't quote industry benchmarks unless they come from the knowledge base or a cited source.
