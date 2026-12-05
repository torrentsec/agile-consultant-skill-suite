# Worked example: regulatory stress test of an agile design

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Will our agile model for the UK retail bank satisfy SM&CR and operational resilience?"

## Output

**Regime:** UK bank; PRA and FCA. Reference used: `uk-eu-financial-services.md` (last reviewed 2026-12). Not legal advice; Compliance to validate.

| Area | Requirement / expectation | How the design meets it | Gap | Recommended action | Owner |
|---|---|---|---|---|---|
| Accountability (SM&CR) | Each prescribed responsibility has one Senior Manager | Journey leads report to SMF24 (COO) | Product owners approve changes but hold no documented responsibility | Map PO decisions to the SMF24 statement of responsibilities; update the responsibilities map | COO office |
| Operational resilience | Important business services mapped, impact tolerances set and tested | Payments journey maps to the "make a payment" service | Two supporting platform teams not mapped | Add platform teams to service mapping; include them in scenario tests | Resilience lead |
| Change management | Segregation of duties and evidence of testing | Pipeline enforces peer review | No automated evidence pack for audit | Generate evidence from the pipeline per release | Head of Engineering |

**Narrative for the CRO:** The design keeps one accountable Senior Manager per area and can make change control stronger than today by automating evidence. Two gaps need closing before the pilot: product-owner decisions must be written into the existing responsibilities map, and the platform teams that support the payments service must be added to resilience mapping and testing. Neither requires a new governance forum. We recommend Compliance review the mapping before the pilot starts.

## Why this works
- Uses the regulators' own concepts (important business services, impact tolerances) so Risk recognises the language.
- Names no rule numbers or deadlines it can't verify.
- Builds controls into the flow of work instead of adding stage-gates.
