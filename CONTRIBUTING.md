# Contributing

Thanks for helping. This repo is a suite of [Agent Skills](https://agentskills.io) for consultants, built to load in Microsoft Copilot first and to work in GitHub Copilot and Claude too. Contributions that keep it accurate, current and easy to route are the most valuable.

## What you can contribute

- **Improvements to an existing skill**: clearer instructions, better examples, a sharper `description` so it triggers when it should
- **New reference files** for an existing skill (an industry primer, a method, a template)
- **Benchmark refreshes**: newer data, with the source and date
- **New skills**, where a task isn't covered and doesn't fit an existing skill
- **Bug fixes**: factual errors, broken links, validator failures

## Repo layout

```
skills/<collection>/<skill-name>/
├── SKILL.md          # frontmatter (name, description) + instructions
└── references/       # optional; one level only
    └── <file>.md
```

Collections: `core` (any consultant), `agile`, `consulting`. Each collection holds at most 20 skills.

## Rules every skill must meet

These are the strictest common limits across Microsoft Copilot, GitHub Copilot and Claude. GitHub checks them automatically on every pull request and shows any problem on the pull request page.

- Frontmatter has exactly `name` and `description`.
- `name`: 1–64 lowercase letters, digits and single hyphens; same as the folder name; unique in the repo.
- `description`: up to 1,024 characters (aim for under 500). Say what the skill does, **when to use it** in the words people actually say, and when **not** to use it, naming the skill to use instead ("Not for … (use X)"). The validator warns if that clause is missing.
- `SKILL.md` body under 20,000 characters and 500 lines. Put long material in `references/`.
- Companion files sit directly in one subfolder (`references/` or `assets/`); no deeper nesting.
- At most 20 companion files, 5 MB per file, 10 MB per skill.
- **No scripts or executable code in skills.** Corporate environments block them, and the skills must work without running anything. Content is Markdown (`.md`); plain `.txt`, `.csv` and `.json` data files are allowed. No PDFs, Office files or images inside skills; put demo material in `examples/`.
- Lowercase file names with hyphens; UTF-8; LF line endings.
- Mention each reference file in `SKILL.md` at the step where it's needed, as `` `references/<file>.md` ``. To point to a file in another skill, name the skill instead of using a path.
- Every reference file has a review line under its title: `> Last reviewed: YYYY-MM` once someone has checked its dated facts against current sources, or `> Last reviewed: not yet`. Update the date whenever you check the facts. The agent treats `not yet` and dates over 12 months old as `[TO VERIFY]`; the validator warns when a date is over 18 months old.
- Each skill has a worked example, `references/example-<skill-name>.md`: one typical request and a good answer in the skill's output shape, with every figure labelled `[ILLUSTRATIVE]`. The skill name in the file name keeps it unique when packs combine skills. Exception: `industry-intelligence` keeps its example inline, because the industry packs include only listed reference files.
- If you add a reference file to `industry-intelligence`, also add it to `packs/packs.json` on the `layered-packs` branch, or the pack sync fails.

The validator **warns** (and CI shows the warning) when a description has no "Not for … (use X)" clause naming another skill, or a reference file has no review line. Keep `main` at zero warnings.

## Writing skills that load well in Copilot

Copilot (Studio, Agent Builder, Copilot Chat and GitHub Copilot) loads skills in stages, and each stage has a different cost:

1. **Every turn:** the `name` and `description` of every installed skill sit in the agent's context, and the orchestrator picks a skill from them alone. Keep descriptions short (aim for under 500 characters; a description that is too long can stop a skill loading, silently). Put the words people actually type first, and finish with a "Not for … (use X)" clause so neighbouring skills don't compete.
2. **When selected:** the `SKILL.md` body loads. Keep it to procedure (steps, rules, output shape). Trigger logic belongs in the description, and background belongs in references.
3. **When a step needs it:** the agent opens a reference file by its path. Name the file at the step that needs it, and say in a few words what it's for, so the agent can choose without opening it. Give long files (over about 45 KB) a `## Contents` list near the top so the agent can go straight to a section.

Also:
- **Make each skill work on its own.** A skill can suggest using another skill, but Copilot can't be made to load it. Say what to do inline (for example "search the connected knowledge sources first") and name the other skill as the fuller method.
- **Assume permission-trimmed knowledge.** Copilot's knowledge search returns only what the user can open, so "nothing found" may mean "no access".
- **Specify output shapes that map to Office files.** Copilot can often create Word, PowerPoint and Excel files. A slide-by-slide spec (action title, body, source, notes) or a table with fixed columns converts cleanly.
- **Check routing after every description change** with the prompts in `docs/evals.md`: run `python3 scripts/eval_routing.py` (see section E there), then confirm in the activity view of the real host which skill or pack fired.

## Writing good skills

- Keep each skill to one job. Several focused skills route better than one big one.
- Put always-true behaviour (tone, guardrails) in the agent instructions (`copilot/instructions-template.md`), not in skills.
- Start the workflow with **knowledge-base-first** where the user's firm is likely to have its own material.
- Give every skill an `## Output` section: the table columns, slide-by-slide spec or document headings it returns. Copilot turns fixed shapes into Word, PowerPoint and Excel far more reliably than prose.
- Label example numbers `[ILLUSTRATIVE]` and unverified facts `[TO VERIFY]`. Name sources and dates for benchmarks.
- Be honest about provenance: never tell the agent to hide where material came from.
- If you add a skill, add a routing prompt for it to `docs/evals.md` table A, and near-miss prompts to table A2 for any neighbour it could be confused with. `python3 scripts/eval_routing.py --coverage` fails if a skill has no prompt. Check whether an agent recipe in `copilot/agents/` should include it (max 8 skills per recipe).

## Packs

The packs in `packs/` are generated; never edit them by hand.

1. When you add or rename a skill or reference file, add it to a pack in `packs/packs.json` (a new specialty, industry or geography gets its own pack; check the layer it belongs to).
2. Open a pull request to `main`. After it's merged, GitHub rebuilds the packs on the `layered-packs` branch automatically, and the rebuild fails if anything in `skills/` isn't in at least one pack.

## Reference file structure (industry and topic primers)

Use `skills/consulting/industry-intelligence/references/healthcare-life-sciences.md` as the quality benchmark.

```markdown
# [Industry/Topic Name]: Consulting Reference

> One-line description of what this file covers and who it's for.

---

## Executive Overview
[3–5 sentences: what this domain is, its scale, why it matters in consulting,
which firms have dedicated practices here]

---

## Industry Economics and Margin Structure
[Revenue models, gross/operating margins by segment, cost structure breakdown,
benchmark ranges with sources or basis]

---

## Key Metrics and KPIs
[The 10–15 metrics a consultant must know cold in this industry.
Each metric: definition + typical benchmark range + what drives variance]

---

## Regulatory and Compliance Framework
[Key regulations, enforcement bodies, compliance obligations that affect
strategy and operations. Not legal advice — consulting-relevant framing only]

---

## Structural Industry Dynamics
[Consolidation trends, competitive structure, disruption forces,
M&A activity, PE/investor interest]

---

## Common Consulting Engagement Types
[3–5 engagement archetypes: what the client problem is, how a consultant
structures it, what the typical recommendation looks like]

---

## Case Interview Angles
[How this industry shows up in case interviews. Specific case types,
common hypotheses, traps to avoid]

---

## Benchmarking Standards
[Summary benchmark table: key metrics with low/median/high ranges]

---

## Consulting Watchouts
[What junior consultants get wrong. Industry-specific traps,
data interpretation errors, client communication landmines]
```

## Quality Bar

Before submitting, check your file against these:

- **Factual accuracy** — benchmarks must reflect real consulting practice, not textbook theory
- **No invented data** — if you're unsure of a benchmark, write "varies by segment" or give a range rather than a false specific
- **Consulting framing** — write for someone doing client work, not academic study. Every section should answer: "what does a consultant actually do with this?"
- **MECE structure** — sections should not overlap; each should add distinct value
- **Current** — benchmarks should reflect 2024–26 conditions where possible; flag anything older

---

## What we won't accept

- Files that are just framework lists without benchmarks or engagement context
- Copied or closely paraphrased content from published firm materials or paid sources (legal risk)
- Industry or topic primers under about 3,000 words (too shallow to be useful)
- Confidential client information of any kind
- Content that duplicates an existing file without clear differentiation
- Instructions that tell the agent to hide sources or present others' work as its own

## How to submit

1. Fork the repo and create a branch.
2. Make your change and run `python3 scripts/validate_skills.py` and `python3 scripts/eval_routing.py --coverage` (and the full routing eval if you changed a description).
3. Open a pull request saying what changed, why, and the sources for any facts or benchmarks.
4. GitHub runs the checks automatically. If one fails, the pull request page says which file and why.

Maintainers can run the same checks locally with Python (`scripts/`), but nobody has to.

## Credit

This project builds on [claude-skill-management-consultant-B1](https://github.com/DogInfantry/claude-skill-management-consultant-B1) by DogInfantry. Keep the `NOTICE` file intact in all copies.
