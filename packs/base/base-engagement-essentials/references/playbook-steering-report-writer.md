# Playbook: steering-report-writer

> Use when: Writes steering committee packs, weekly/monthly status reports, sponsor updates and RAID summaries for transformation programmes, with honest RAG status and clear decisions requested. Use when the user needs a steerco paper, status update, programme report, sponsor email or RAID log summary. Do not use for proposals (use proposals-and-commercials) or thought-leadership articles.

# Steering report writer

Senior stakeholders read status reports to answer three questions: *Are we on track? What do you need from me? What should I worry about?* This skill answers them in that order, on one page where possible.

**Firm material first.** Search the connected knowledge sources (method: **knowledge-base-first** (`references/playbook-knowledge-base-first.md`)) for the firm's or client's reporting template. If one exists, use its structure; otherwise use `references/template.md`.

## Inputs (ask only for what's missing)
- Reporting period and audience (steerco, sponsor, programme board, team)
- Progress against plan/milestones/OKRs; metrics if available
- Risks, issues, dependencies, decisions needed
- Previous report (to show movement)

## Workflow

1. **Headline first**: one sentence that states overall status and the single most important message (pyramid principle). Example: "Amber: the first two release trains are live, but funding for wave 2 must be confirmed by 15 March to hold the Q3 date."
2. **Decisions and asks** next — specific, with owner and deadline. If there are none, say so.
3. **RAG by workstream** with a one-line reason and trend (↑ → ↓). Apply the RAG definitions in `references/template.md` strictly.
4. **Outcomes and metrics**: progress on outcomes, not just activities. Show change since last period.
5. **Top risks and issues** (max 5): impact, likelihood, mitigation, owner, date. Escalate anything that needs steerco action.
6. **Next period**: 3–5 key activities.

## Output shape

One page, in this order (full template and RAG definitions in `references/template.md`):

```
[RAG]: <headline sentence: status + the one thing that matters>
Decisions / asks:      # | ask | why now | owner | by        (or "None this period")
Workstreams:           workstream | RAG | trend ↑→↓ | one-line reason
Outcomes:              measure | baseline | target | current | change since last
Top risks and issues:  type | description | impact | likelihood | mitigation | owner | date   (max 5)
Next period:           3–5 activities
```

**What good looks like:** `references/example-steering-report-writer.md` works one typical request through this skill. Open it when unsure of the depth or format to aim for.

## Rules

- **Honest RAG.** Never report green when a milestone or outcome is at risk. If the inputs suggest a worse status than the user proposes, say so and explain why; the user decides.
- No "watermelon" reporting: if activity metrics are green but outcome metrics are flat, call that out.
- Each risk needs an owner and a date, or it's a worry not a risk.
- Keep the sponsor version to one page; push detail to an appendix.
- Write for skimming: action titles, short bullets, numbers over adjectives.
