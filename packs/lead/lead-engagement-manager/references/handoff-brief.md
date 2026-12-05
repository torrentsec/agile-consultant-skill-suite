# Handoff brief and return contract

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

> How the engagement manager briefs a specialist, and what a specialist must send back. Use the brief for every call to a specialist agent or specialist pack.

---

## Why a brief

A specialist agent sees only what you send it. Forwarding the whole conversation wastes its context, leaks client detail it doesn't need, and lets it answer a different question from the one you need answered. A brief fixes the question, the inputs and the shape of the answer, so outputs from different specialists fit together.

---

## The brief

Keep it under about 400 words. Fill every heading; write "none" rather than leaving one out.

```
BRIEF: [Workstream ID] [Workstream name]
To: [Specialist]          From: Engagement manager          Round: [1 / 2]

QUESTION
[One question, answerable by this specialist alone. Phrase it as the decision it informs.]

WHY IT MATTERS
[The client decision this feeds and the audience, in one or two sentences.]

CONTEXT
- Client: [sector, size, geography; client name only if needed]
- Situation: [the facts the specialist needs, in bullets]
- Day 1 hypothesis for this branch: [what we currently think the answer is]

INPUTS PROVIDED
- [Data, documents or earlier workstream outputs, with their IDs]

ASSUMPTIONS TO USE
- [A1] [assumption, value, source]  ← from the engagement assumptions register
- Use these values. If you think one is wrong, say so in your return; don't silently swap it.

CONSTRAINTS
- Scope: [in] / [out]
- Must respect: [regulation, client policy, budget, timing]
- Don't: [things to avoid, e.g. "no headcount numbers by name"]

RETURN
- Format: [table / one-page memo / options with pros and cons / model outline]
- Length: [e.g. max one page plus appendix]
- Due: [point in the plan]
- Follow the return contract.
```

### Brief checklist

- [ ] One question, not a list. If you have three questions, write three briefs or split the workstream.
- [ ] The question names the decision, not the activity ("Which of the three TOM options best meets the cost target and SM&CR?" not "Look at the operating model").
- [ ] Every shared number comes from the assumptions register, with its ID.
- [ ] Only the client detail the specialist needs.
- [ ] The return format matches what the integration step needs (same units, same time periods, same option names as other workstreams).

---

## The return contract

Every specialist return uses this structure. Specialist agents built from this repository's recipe carry it in their instructions; if a return doesn't follow it, ask for it once.

```
RETURN: [Workstream ID] [Workstream name]   Round: [n]

ANSWER
[The answer to the question in the brief, in one to three sentences.]

KEY FINDINGS
1. [Finding, with the evidence behind it]
2. ...

ASSUMPTIONS USED
- [A1] used as given
- [A7] new: [assumption, value, basis]  ← proposed addition to the register
- [A3] challenged: [why, and the value proposed]

CONFIDENCE AND GAPS
- Confidence: High / Medium / Low, and why
- [TO VERIFY] items
- Data that would change the answer

DEPENDENCIES AND HANDOFFS
- Needs from other workstreams: [...]
- Affects other workstreams: [...]

SOURCES
- [Internal files used, external sources with dates; "general practice" where no source]

FLAGS
- Needs review by: [Risk / Legal / Compliance / HR / none]
```

---

## Checking a return

| Check | Send back if |
|---|---|
| Answers the brief | It answers a different or broader question |
| Evidence | Findings are assertions with no evidence or source |
| Assumptions | It used numbers that aren't in the brief or the register without listing them |
| Labels | Example figures aren't marked `[ILLUSTRATIVE]`, unverified facts aren't marked `[TO VERIFY]` |
| Sources | It cites a source that may not exist, or implies a source it can't name |
| Format | It can't be combined with other workstreams without rework (units, periods, option names) |
| Flags | It touches regulation, law, employment or tax and doesn't flag human review |

Send it back **once** with the specific gap ("Your option B cost uses 1,200 FTE; the register says 1,150 [A2]. Rerun with A2 or explain the difference."). If the second return still falls short, use what is sound, record the gap in the engagement log and tell the user.

---

## Example [ILLUSTRATIVE]

```
BRIEF: WS2 Regulatory stress-test of TOM options
To: Industry lens (financial services)     From: Engagement manager     Round: 1

QUESTION
Which of the three TOM options for the retail bank's change function raises
material issues under SM&CR or operational resilience rules, and what would
fix them?

WHY IT MATTERS
Steerco chooses an option on [date]; a regulatory blocker would rule an option out.

CONTEXT
- Client: UK retail bank, c. 4,000 staff in scope [ILLUSTRATIVE]
- Situation: moving from project-based delivery to persistent product teams
- Day 1 hypothesis: option C (fully federated) blurs SMF accountability for
  change risk; A and B are workable with clear role profiles

INPUTS PROVIDED
- WS1 return: TOM options A, B, C (one page each)

ASSUMPTIONS TO USE
- [A4] Important business services in scope: payments, current accounts (client list)

CONSTRAINTS
- Scope: SM&CR, operational resilience, outsourcing. Out: Consumer Duty (WS4)
- Don't: give a legal opinion; flag for Compliance review

RETURN
- Format: table, option x issue x severity x fix; then a one-paragraph view
- Length: one page
- Due: before WS3 (transition roadmap) starts
```
