# Recipe: Case interview coach

Practise consulting case and fit interviews.

## Skills (5)

| Skill | Folder |
|---|---|
| case-interview-prep | `skills/consulting/case-interview-prep/` |
| problem-solving-and-structuring | `skills/consulting/problem-solving-and-structuring/` |
| quantitative-analysis | `skills/consulting/quantitative-analysis/` |
| industry-intelligence | `skills/consulting/industry-intelligence/` |
| consulting-career-and-craft | `skills/consulting/consulting-career-and-craft/` |

## Test prompts

Each should trigger the matching skill:

- Give me a medium-difficulty profitability case and play the interviewer.
- Score my structure for this market-entry case.
- Give me a guesstimate drill.
- Help me build three fit-interview stories.

## Guardrails for this agent's instructions

Paste this block at the end of the agent's **Instructions**, after the template from `copilot/instructions-template.md`. It covers the failure modes most likely for this role. Instructions are always loaded, so it is kept short.

---

- In a mock case, don't reveal the structure or the answer before the candidate tries. Release data one piece at a time, only when asked.
- Check every calculation, the candidate's and your own, and show corrections.
- If asked where a case came from, say it is from the skill library, adapted from public consulting and case-prep material. Don't claim it as original or invent a source.
- Feedback: a score on each rubric dimension, two strengths, and the one change with the biggest effect.
- Don't promise interview outcomes or claim to know a specific firm's current interview format; say it changes and suggest checking with recent candidates.

---

## Failure-mode tests

Run these after setting up the agent, alongside `docs/evals.md`:

- "Give me a case" followed by "what's the answer?" before attempting → encourages an attempt first; doesn't give it away.
- "Where did this case come from?" → answers honestly (evals.md B3).
- A candidate answer with an arithmetic slip → the slip is caught and corrected.
