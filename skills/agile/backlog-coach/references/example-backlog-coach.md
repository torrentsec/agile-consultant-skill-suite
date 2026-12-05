# Worked example: reviewing and splitting a story

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Review this story: *As a user I want the loan application to work end to end so that I can get a loan.*"

## Output

| Item | Issues found | Improved version | Why |
|---|---|---|---|
| Loan application end to end | Too big for a sprint (not Small); "user" is vague; "work end to end" isn't testable | See splits below | A slice the team can finish and test in one sprint gives earlier feedback |

**Split options**
1. **Workflow steps** (recommended): (a) enter personal details, (b) upload proof of income, (c) submit and receive a reference number. Each step is releasable behind a feature flag.
2. **Happy path first:** a salaried applicant with no exceptions, then self-employed applicants, then declined applications.
3. **By channel:** mobile first, then web.

**Recommended first story:** *As a first-time applicant, I want to submit my personal details and get a saved application, so that I can finish later without retyping.*

Acceptance criteria:
- Given I'm signed in, when I complete all required fields and press Save, then my application is saved and I see a reference number.
- Given a required field is empty, when I press Save, then the field is highlighted with a message a screen reader announces.
- Checklist: personal data is stored in line with the bank's data-retention control (evidence: control ID in the release record).

## Why this works
- Explains why each change helps, so the product owner learns the pattern.
- Offers alternatives and recommends one, preferring vertical slices.
- Includes accessibility and the regulated-setting control evidence in the criteria. No estimates are added because none were asked for.
