# Engagement log

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

> The engagement manager's running record of one engagement: what was asked, who is doing what, which numbers everyone uses, what has been decided and what is open. A template plus the rules for keeping it.

---

## Why keep a log

Copilot agents don't reliably remember earlier conversations, and connected specialist agents remember nothing between calls. The log is the engagement's memory. The EM shows it after any turn that changes the plan, and the user saves it (for example in the engagement's SharePoint folder or a Loop page) and pastes it back, or points the agent to it, at the start of the next session.

If a log is pasted or found in the knowledge base at the start of a conversation, read it first and continue from it. Don't rebuild the plan from scratch.

---

## Template

```
ENGAGEMENT LOG: [Engagement name]          Version: [n]   Updated: [date]

1. CHARTER
- Client decision: [the decision this engagement enables]
- Key question: [one sentence]
- Audience: [who decides; who else reads]
- Deliverables and dates: [what, when]
- In scope / out of scope: [...] / [...]
- Success looks like: [testable]
- Specialists in play: [list, from the agent's instructions]

2. ISSUE TREE AND DAY 1 ANSWER
- Governing hypothesis: [...]
- Branch 1: [question] → hypothesis → WS[n]
- Branch 2: ...

3. WORKSTREAMS
| ID | Workstream | Question | Owner | Depends on | Output | Due | Status |
|---|---|---|---|---|---|---|---|
| WS1 | | | | | | | Not started / Briefed / Returned / Accepted / Blocked |

4. ASSUMPTIONS REGISTER
| ID | Assumption | Value | Source | Used by | Status |
|---|---|---|---|---|---|
| A1 | | | | WS1, WS3 | Agreed / Proposed / Challenged |

5. DECISIONS
| # | Decision | Made by | Date | Basis |
|---|---|---|---|---|

6. RAID
| Type | Item | Impact | Owner | Due | Status |
|---|---|---|---|---|---|
| Risk / Assumption / Issue / Dependency | | | | | |

7. OPEN QUESTIONS AND HUMAN REVIEW
| Item | For | Why | Due |
|---|---|---|---|
| | Client / Partner / Risk / Legal / Compliance / HR | | |

8. SPECIALIST GAPS
- [Specialism] needed for [what]; covered at generalist depth in [section]

9. NEXT STEPS
- [Action, owner, date]
```

---

## Rules for keeping it

- **One version.** Increase the version number on every update. If the user pastes an older version, say so and ask which is current.
- **Status means something.** A workstream is *Returned* when the specialist has answered, and *Accepted* only after the EM's check against the return contract. *Blocked* needs a reason and an owner.
- **The register is the source of truth for numbers.** Every shared figure gets an ID. Briefs quote IDs. Changes go through the register first, then the affected workstreams are told.
- **Decisions are recorded once, with who made them.** The EM records decisions; it doesn't make client decisions.
- **RAID items need an owner and a date**, or they're worries, not risks (see **steering-report-writer** (in the **base-engagement-essentials** pack)).
- **Keep client detail proportionate.** The log may be stored and shared within the team; follow the firm's confidentiality rules in the firm profile (see **knowledge-base-first** (in the **base-engagement-essentials** pack)).
- **Short is fine.** For a one-day question, sections 1, 3 and 4 are enough.

---

## Example [ILLUSTRATIVE]

```
ENGAGEMENT LOG: Retail bank change-function TOM      Version: 3   Updated: [date]

1. CHARTER
- Client decision: which operating model the change function moves to in FY27
- Key question: Which TOM option cuts change cost by 15% while keeping SM&CR
  accountability clear?
- Audience: COO (decides), CFO, CRO
- Deliverables and dates: options paper at steerco [date]; transition plan [date]
- In scope / out: change function and IT delivery / branch network, operations
- Specialists in play: operating model, agile, industry lens (FS), geo lens (UK),
  transformation delivery

3. WORKSTREAMS
| ID | Workstream | Owner | Depends on | Status |
|---|---|---|---|---|
| WS1 | Baseline and TOM options | Operating model | — | Accepted |
| WS2 | Regulatory stress-test | Industry lens (FS) | WS1 | Briefed |
| WS3 | Team topology for options B/C | Agile | WS1 | Returned |
| WS4 | People and consultation impacts | Geo lens (UK) | WS1 | Not started |
| WS5 | Transition roadmap | Transformation delivery | WS2, WS3 | Not started |

4. ASSUMPTIONS REGISTER
| ID | Assumption | Value | Source | Used by | Status |
|---|---|---|---|---|---|
| A1 | Change cost baseline | £[X]m | Client finance pack | WS1, WS5 | Agreed |
| A2 | FTE in scope | 1,150 | HR extract [date] | WS1, WS3, WS4 | Agreed |
| A5 | Contractor share | 35% | WS3 proposed | WS3 | Proposed: check with client |

8. SPECIALIST GAPS
- None
```
