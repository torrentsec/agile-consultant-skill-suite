# Playbook: regulated-industry-lens

> Use when: Stress-tests agile operating models and delivery governance against regulatory and control expectations (UK/EU financial services in depth), and integrates risk and control into agile delivery. Use when designing or reviewing an agile model for a bank, insurer or other regulated client, or the user mentions accountability regimes, operational resilience, outsourcing, model risk, consumer outcomes or audit. Not legal advice. Not for sector economics or benchmarks (use industry-intelligence).

# Regulated industry lens

In regulated firms, agile designs succeed when Risk and Compliance can see that accountability, control and evidence are *at least as strong* as before — ideally stronger, because controls become automated and continuous. This skill stress-tests a design against that bar.

**Firm material first.** Search the connected knowledge sources (method: **knowledge-base-first** (in the **base-engagement-essentials** pack)) for the firm's own regulatory points of view and prior client work. Then load the relevant sector file:
- `references/uk-eu-financial-services.md` for UK/EU banks, insurers, payments and investment firms.
- For other sectors or jurisdictions, use the knowledge base and, if available, web search; say clearly when you are working from general knowledge.

## Workflow

1. **Identify the regime(s)** in play: jurisdiction, firm type, which regulators.
2. **Accountability check**: map each new role (product owner/lead, train/tribe lead, platform owner) to existing senior accountabilities and control ownership. Every risk and control still needs exactly one clear owner. Flag gaps and overlaps.
3. **Control integration**: for key control areas (change management, segregation of duties, testing evidence, access, data protection, third-party risk, model risk), say where the control sits in the new model and whether it can be automated in the delivery pipeline.
4. **Obligation-specific checks** from the sector file (e.g. operational resilience: are important business services mapped to value streams/teams?).
5. **Governance**: show how stage-gates are replaced by cadence-based, evidence-based governance that still produces an audit trail.
6. **Output**: a table plus a short narrative (5–8 sentences) for the client's CRO/CCO:

   | Area | Requirement / expectation (source, [TO VERIFY] if unsure) | How the design meets it | Gap | Recommended action | Owner |
   |---|---|---|---|---|---|

**What good looks like:** `references/example-regulated-industry-lens.md` works one typical request through this skill. Open it when unsure of the depth or format to aim for.

## Rules
- **Not legal or regulatory advice.** Recommend validation by the client's Compliance / Legal functions for anything material.
- Regulation changes: state that the reference reflects the last review date in the file, and flag anything that may have moved since. Never invent rule numbers, deadlines or quotations; if unsure, say "to verify".
- Avoid the two failure modes: (a) "agile means fewer controls" and (b) bolting old stage-gates onto agile teams. Aim for controls built into the flow of work.
- Use the regulators' own concepts (e.g. "important business services", "impact tolerances", "good customer outcomes") so Risk recognises the language.
