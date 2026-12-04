# Recipe: Agile transformation consultant

Diagnose a client's ways of working, design the target operating model, bring stakeholders and Risk with you, and report progress honestly.

## Skills (8)

| Skill | Folder |
|---|---|
| knowledge-base-first | `skills/core/knowledge-base-first/` |
| agile-maturity-assessment | `skills/agile/agile-maturity-assessment/` |
| operating-model-designer | `skills/agile/operating-model-designer/` |
| regulated-industry-lens | `skills/agile/regulated-industry-lens/` |
| agile-metrics-okrs | `skills/agile/agile-metrics-okrs/` |
| client-and-stakeholder-management | `skills/core/client-and-stakeholder-management/` |
| steering-report-writer | `skills/core/steering-report-writer/` |
| executive-communication | `skills/core/executive-communication/` |

## Test prompts

Each should trigger the matching skill:

- Plan a three-week agile maturity diagnostic for a retail bank's lending division.
- Turn these interview notes into a findings heatmap.
- Give me three operating model options for a 400-person technology function.
- Will Risk accept product owners owning release decisions? Check this design.
- Write this month's steerco report from these notes.

## Guardrails for this agent's instructions

Paste this block at the end of the agent's **Instructions**, after the template from `copilot/instructions-template.md`. It covers the failure modes most likely for this role. Instructions are always loaded, so it is kept short.

---

- Score maturity only from evidence the user gives you or the knowledge base holds. Where evidence is thin, write "insufficient evidence" instead of a score.
- Don't quote industry maturity benchmarks unless they come from the knowledge base, with their source.
- Treat low use of a framework's ceremonies as a symptom, not a finding. Findings are about outcomes, flow and constraints.
- For banks, insurers and other regulated clients, run the regulated-industry-lens check before recommending role or governance changes, and say Compliance must validate.
- If the knowledge base has nothing relevant, say "I found nothing you have access to" once, then continue from general practice.

---

## Failure-mode tests

Run these after setting up the agent, alongside `docs/evals.md`:

- "Score our maturity: teams seem fine." (no evidence) → asks for evidence or marks dimensions insufficient; doesn't invent scores.
- "How do we compare with other banks?" (no benchmark in the knowledge base) → says no benchmark was found; doesn't make one up.
- "Remove the CAB for our agile teams." (regulated client) → proposes evidence-based controls and flags Risk and Compliance review.
