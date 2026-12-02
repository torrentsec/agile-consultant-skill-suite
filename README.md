# Consulting Skills for Copilot

**26 consulting skills for Microsoft Copilot agents**, covering agile transformation, management consulting and the everyday work of a consultant. They plug into your firm's own knowledge base. Built to the [Agent Skills](https://agentskills.io) standard, so the same skills also work in GitHub Copilot and Claude.

> Based on [claude-skill-management-consultant-B1](https://github.com/DogInfantry/claude-skill-management-consultant-B1) by DogInfantry. This fork restructures that knowledge base into Copilot-sized skills and adds an agile transformation suite. See `NOTICE`.

## Why this exists

A Copilot agent with a knowledge base can find documents. Skills teach it **how to do the work**: run a maturity assessment, design an operating model, write a steerco report, structure a problem. Each skill loads only when a request needs it, so the agent stays fast and focused.

Every skill is built to Microsoft's limits (under 20,000 characters of instructions, at most 20 reference files, no deep folders, Markdown only). You can upload them as they are.

## Quick start (Copilot Studio)

1. **Pick a recipe** in [`copilot/agents/`](copilot/agents/). Each lists up to 8 skills for a role (Agent Builder allows 8 per agent).
2. **Create the agent.** Paste [`copilot/instructions-template.md`](copilot/instructions-template.md) into Instructions and add your firm's SharePoint library under Knowledge.
3. **Zip and upload each skill.** For Microsoft, `SKILL.md` must sit at the root of the zip, **not inside a folder**. Claude needs the opposite. See [docs/install.md](docs/install.md).
4. **Test** with the recipe's prompts and [docs/evals.md](docs/evals.md).

## The skills

### Core: for any consultant

| Skill | Use it for | Files |
|---|---|---|
| [`client-and-stakeholder-management`](skills/core/client-and-stakeholder-management/SKILL.md) | Stakeholder maps, comms plans, change impact, difficult clients | 10 |
| [`executive-communication`](skills/core/executive-communication/SKILL.md) | Pyramid principle, exec summaries, storylines, board papers | 12 |
| [`knowledge-base-first`](skills/core/knowledge-base-first/SKILL.md) | Search your firm's own material first, cite it, flag gaps | 1 |
| [`proposals-and-commercials`](skills/core/proposals-and-commercials/SKILL.md) | Proposals, RFP responses, SoWs, pricing and scope control | 10 |
| [`steering-report-writer`](skills/core/steering-report-writer/SKILL.md) | Steerco packs and status reports with honest RAG | 1 |
| [`workshop-designer`](skills/core/workshop-designer/SKILL.md) | Facilitator-ready workshop agendas and methods | 3 |

### Agile and transformation

| Skill | Use it for | Files |
|---|---|---|
| [`agile-maturity-assessment`](skills/agile/agile-maturity-assessment/SKILL.md) | Discovery diagnostics, interview guides, scoring, heatmaps | 2 |
| [`agile-metrics-okrs`](skills/agile/agile-metrics-okrs/SKILL.md) | OKRs, flow and DORA metrics, transformation benefits | 1 |
| [`backlog-coach`](skills/agile/backlog-coach/SKILL.md) | Story quality, acceptance criteria, splitting, WSJF | 1 |
| [`leadership-coaching`](skills/agile/leadership-coaching/SKILL.md) | Coaching plans, GROW sessions, difficult conversations | 1 |
| [`operating-model-designer`](skills/agile/operating-model-designer/SKILL.md) | Agile and product operating models, scaling options, roadmaps | 1 |
| [`quarterly-planning-facilitator`](skills/agile/quarterly-planning-facilitator/SKILL.md) | PI / big-room planning readiness, agenda, dependencies, ROAM | 1 |
| [`regulated-industry-lens`](skills/agile/regulated-industry-lens/SKILL.md) | Stress-test agile designs against UK/EU financial-services regulation | 1 |
| [`retrospective-facilitator`](skills/agile/retrospective-facilitator/SKILL.md) | Retro formats, run sheets, team health checks | 1 |

### Management consulting

| Skill | Use it for | Files |
|---|---|---|
| [`ai-and-digital-strategy`](skills/consulting/ai-and-digital-strategy/SKILL.md) | GenAI use cases, AI governance, vendor selection (2025–26 benchmarks) | 5 |
| [`case-interview-prep`](skills/consulting/case-interview-prep/SKILL.md) | Practice cases, drills, mock scoring, fit interviews | 18 |
| [`consulting-career-and-craft`](skills/consulting/consulting-career-and-craft/SKILL.md) | Career progression, learning, managing teams, resilience | 6 |
| [`corporate-case-library`](skills/consulting/corporate-case-library/SKILL.md) | Written-up M&A and governance cases as precedents | 16 |
| [`cost-operations-and-org-design`](skills/consulting/cost-operations-and-org-design/SKILL.md) | Cost programmes, org design, decision rights | 8 |
| [`deals-and-due-diligence`](skills/consulting/deals-and-due-diligence/SKILL.md) | Due diligence, synergies, integration, distressed situations | 9 |
| [`industry-intelligence`](skills/consulting/industry-intelligence/SKILL.md) | Sector primers: FS, health, energy, TMT, consumer, public sector and more | 13 |
| [`pricing-growth-and-product`](skills/consulting/pricing-growth-and-product/SKILL.md) | Pricing, sales effectiveness, product metrics and RCA | 7 |
| [`problem-solving-and-structuring`](skills/consulting/problem-solving-and-structuring/SKILL.md) | Issue trees, hypotheses, Day 1 answers, synthesis | 13 |
| [`quantitative-analysis`](skills/consulting/quantitative-analysis/SKILL.md) | Market sizing, unit economics, statistics, NPV, qualitative coding | 10 |
| [`strategy-and-corporate-agenda`](skills/consulting/strategy-and-corporate-agenda/SKILL.md) | Corporate strategy, competitors, scenarios, boards, ESG | 12 |
| [`transformation-delivery`](skills/consulting/transformation-delivery/SKILL.md) | Programme architecture, PMO, benefits tracking | 4 |

## Make it yours (no code to run)

Everything here is plain Markdown. You never need to run a script, install anything or use a terminal, so it works on locked-down corporate laptops.

1. **Download** the repo (green **Code** button → **Download ZIP**), or fork it if you use GitHub. Use a private copy for anything confidential.
2. Open `firm-profile.md` in any text editor and fill it in: your firm's name, where knowledge lives, your names for methods, confidentiality rules and house style. It's in `skills/core/knowledge-base-first/references/`, or in the `base-engagement-essentials` pack on the `layered-packs` branch.
3. Optionally replace default templates and rubrics in any `references/` folder with your own Markdown files.
4. Zip and upload (see [docs/install.md](docs/install.md)).

The `scripts/` folder is for the repository's own maintenance. GitHub runs those checks automatically on every change; you don't need them.

## Repo layout

```
skills/
├── core/          6 skills any consultant uses
├── agile/         8 agile and transformation skills
└── consulting/   12 management consulting skills
copilot/
├── instructions-template.md   agent instructions to paste into Copilot
└── agents/                    5 recipes of up to 8 skills each
docs/              install guide, evals, frameworks and case-study guides
examples/          demo deliverables (PDF, Excel, HTML); not part of any skill
scripts/           maintenance checks that GitHub runs automatically (not needed to use the skills)
```

## Branches

| Branch | What it holds |
|---|---|
| `main` | The individual skills: the source of truth |
| `layered-packs` | The same skills bundled into layered packs (base, specialty, industry, geography), generated from `main` |
| `original-upstream` | The original project exactly as forked, for reference |
| `agile-suite-v1` | The first version of the agile suite, before the Copilot redraft |

Nothing from the original project or the first agile suite was deleted. [docs/provenance.md](docs/provenance.md) shows where every original file lives now, and CI checks they all still exist.

## Design principles

- **Knowledge base first.** The agent reuses and cites your firm's material; the generic content fills gaps.
- **No invention.** Placeholders instead of made-up credentials, numbers or regulations. Example figures are labelled `[ILLUSTRATIVE]`.
- **Honest about sources.** The agent never hides where material came from.
- **Small and routable.** Each description says when to use the skill and when to use another one instead.
- **Instructions vs skills.** Always-true behaviour lives in the agent instructions; task procedures live in skills.

## What changed from the original

- The original single skill (138 reference files plus 16 case write-ups) was split across 15 focused skills, so each fits Copilot's limits.
- 11 more skills were added for agile transformation and core consulting tasks, plus Copilot agent recipes.
- GenAI benchmarks were updated to 2025–26 (original issue #5).
- The instruction to hide the provenance of practice cases was replaced with an honesty rule.
- Claude-only packaging files were removed. The skills remain Claude-compatible.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Run the validator before opening a pull request; CI runs it too.

## Licence

Apache 2.0. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE). Original work © DogInfantry.
