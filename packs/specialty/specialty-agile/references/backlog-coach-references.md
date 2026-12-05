# Bundled reference files from the backlog-coach skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: splitting-patterns.md | Story splitting patterns |
| Source file: example-backlog-coach.md | Worked example: reviewing and splitting a story |

---

# Source file: splitting-patterns.md

# Story splitting patterns

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

| Pattern | Split by | Example |
|---|---|---|
| Workflow steps | Steps in a user journey | Apply for loan → (1) enter details, (2) upload documents, (3) submit |
| Business rule variations | Different rules | Interest calculation → fixed rate first, variable rate later |
| Happy / unhappy path | Main flow first, exceptions later | Payment succeeds → then declined, timeout, duplicate |
| Data variations | Types of data | Import CSV first, then Excel, then API |
| Data entry methods | Simple UI first | Free-text date first, then date picker |
| Operations (CRUD) | Create / read / update / delete | View statements first, then download, then dispute |
| Interface / channel | One channel first | Mobile app first, then web |
| User roles / segments | One persona first | Retail customers first, then business customers |
| Performance / quality | Make it work, then fast | Basic search, then sub-second search |
| Defer complexity | Simple version, then sophistication | Manual approval first, automated rules later |
| Spike | Learning first | Time-boxed investigation, then build story |

Test for a good split: each resulting story is valuable to a user/stakeholder on its own, testable, and small enough to finish in a few days.

## Definition of Done — starter checklist
- Acceptance criteria met and demonstrated
- Code reviewed; automated tests written and passing
- Non-functional requirements met (performance, security, accessibility)
- Documentation and runbooks updated
- Control evidence captured automatically (regulated environments)
- Deployed to a production-like environment (or production)
- Product owner accepted

---

# Source file: example-backlog-coach.md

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
