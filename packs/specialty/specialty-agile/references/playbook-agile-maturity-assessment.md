# Playbook: agile-maturity-assessment

> Use when: Designs and analyses agile / ways-of-working maturity assessments and discovery diagnostics for client organisations — interview guides, survey questions, scoring, heatmaps and findings. Use when the user is scoping a discovery phase, preparing diagnostic interviews, scoring assessment evidence, or turning interview notes into findings. Do not use for single-team retrospectives (use retrospective-facilitator).

# Agile maturity assessment

Produces a defensible, evidence-based view of where a client is today, so recommendations can be prioritised. In financial services, the assessment must look beyond team practices to funding, governance, risk & control, and architecture — that is usually where agility actually stalls.

**Firm material first.** Search the connected knowledge sources (method: **knowledge-base-first** (in the **base-engagement-essentials** pack)). If your firm has its own assessment model or rubric, use it and its dimension names instead of the default below.

## Default dimensions (use if no firm model is found)

Score each 1–5 using `references/agile-maturity-assessment-part-1.md` (section "Source file: maturity-rubric.md").

1. Strategy & portfolio — how work is chosen, funded and stopped
2. Product & value — product ownership, outcomes, customer focus
3. Team design & ways of working — team topology, cadences, flow
4. Leadership & culture — decision rights, psychological safety, leadership behaviours
5. Governance, risk & control — how 1st/2nd line, change control and regulatory obligations fit agile delivery
6. Technology & engineering — CI/CD, test automation, architecture coupling, platform maturity
7. Measurement — flow, outcome and quality metrics in actual use
8. People & capability — roles, career paths, coaching, HR policy alignment

## Workflow

**A. Scoping** (when the user is planning a diagnostic)
- Confirm scope: whole enterprise, a division, or a single train/value stream; number of teams; timebox.
- Propose a sample: senior sponsors, product owners, delivery leads, engineers, risk/compliance, finance/PMO, HR. Aim for 12–25 interviews for a division.
- Produce an interview plan (who, why, which dimensions) and a 45-minute interview guide from `references/agile-maturity-assessment-part-1.md` (section "Source file: interview-guide.md"), tailored to each role.
- Optionally produce a survey (10–20 Likert items + 2 open questions) mapped to dimensions.

**B. Analysis** (when the user provides notes, transcripts or survey data)
1. Tag every piece of evidence to a dimension. Keep the source (role, not name).
2. Score each dimension with a one-line rationale and confidence (H/M/L based on evidence volume and consistency).
3. Identify 3–5 **themes** that cut across dimensions — root causes, not symptoms.
4. Note **bright spots** — what works and could be scaled.
5. Separate what people *say* from what *artefacts show*; call out contradictions.

## Outputs

- **Heatmap table**:

  | Dimension | Score (1–5) | Confidence (H/M/L) | Headline evidence (role-attributed) | Implication |
  |---|---|---|---|---|
- **Findings** written as action titles (full-sentence "so what" headlines) — see executive-communication.
- **Prioritised recommendations**: each with impact, effort, owner type, and dependency. Group into "next 90 days" vs "6–12 months".
- **Evidence appendix**: anonymised quotes, attributed only to role.

**What good looks like:** `references/agile-maturity-assessment-part-2.md` (section "Source file: example-agile-maturity-assessment.md") works one typical request through this skill. Open it when unsure of the depth or format to aim for.

## Rules

- Anonymise: never attribute quotes to named individuals; avoid role labels so specific they identify a person.
- A score without evidence is not allowed. If evidence is thin, say "insufficient evidence" rather than guessing.
- Do not benchmark against "industry averages" unless the benchmark data exists in the knowledge base; cite it.
- Avoid framework dogma: low adoption of Scrum ceremonies is not itself a finding; poor outcomes or slow flow are.
