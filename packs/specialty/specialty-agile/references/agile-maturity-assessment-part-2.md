# Bundled reference files from the agile-maturity-assessment skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: example-agile-maturity-assessment.md | Worked example: maturity assessment findings |

---

# Source file: example-agile-maturity-assessment.md

# Worked example: maturity assessment findings

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Here are notes from 14 interviews and a survey across six teams in the retail bank's payments division. Score them and give me findings."

## Output

**Sources used:** firm agile maturity rubric v3 (knowledge base, 2026). No internal benchmark data found, so no industry comparison is made.

| Dimension | Score (1–5) | Confidence | Headline evidence (role-attributed) | Implication |
|---|---|---|---|---|
| Strategy & portfolio | 2 | H | 5 of 6 POs say priorities change mid-quarter; portfolio board meets twice a year | Teams can't finish what they start |
| Product & value | 2 | M | Backlogs list projects, not outcomes; 1 of 6 teams has a measurable goal | Work is measured by delivery, not by value |
| Team design & ways of working | 3 | H | Cadences run well; 4 of 6 teams need another team for most releases | Ceremonies are fine; structure is the constraint |
| Governance, risk & control | 1 | H | Change board needs 11 sign-offs (artefact: CAB template); 2nd line engaged only at release | This is where flow stalls |
| Technology & engineering | 2 | M | Engineers report manual regression of ~3 days per release; artefacts not yet seen | Confirm with pipeline data before reporting |
| Measurement | 1 | L | Only velocity reported upward; insufficient evidence on outcome metrics | Insufficient evidence: request dashboards |

**Findings (action titles)**
1. Quarterly priorities are re-opened so often that teams finish under half of what they commit to.
2. Release governance, not team practice, is the main brake: 11 sign-offs turn two-week sprints into eight-week releases.
3. Teams are organised around systems, so most releases need hand-offs between two or more teams.

**Bright spot:** the card-disputes team agreed automated evidence with 2nd line and releases weekly; it is the model to scale.

**Say vs show:** leaders describe "empowered teams", but the decision-rights artefact shows team leads can't approve any change above a low-risk threshold.

**Recommendations**

| Recommendation | Impact | Effort | Owner type | Depends on | When |
|---|---|---|---|---|---|
| Pilot evidence-based release approval with 2nd line, based on the card-disputes model | H | M | Head of Change + CRO delegate | Risk sign-off | Next 90 days |
| Freeze quarterly priorities after planning, with a single exception route | H | L | Divisional COO | Exec agreement | Next 90 days |
| Re-team around two customer journeys | H | H | Divisional CIO | HR consultation | 6–12 months |

## Why this works
- Every score has role-attributed evidence and a confidence rating; Measurement is scored on thin evidence and says so.
- Findings are root causes that cut across dimensions, not "teams don't do Scrum properly".
- No industry average is quoted because none was found in the knowledge base.
