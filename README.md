# Consulting Skills for Copilot

**Consulting skills for Microsoft Copilot agents, packaged in layers.** Every agent gets the same base packs; you add one specialty, one industry and one geography. 28 skills, bundled into 15 packs, that plug into your firm's own knowledge base. Built to the [Agent Skills](https://agentskills.io) standard, so the same skills also work in GitHub Copilot and Claude.

> Based on [claude-skill-management-consultant-B1](https://github.com/DogInfantry/claude-skill-management-consultant-B1) by DogInfantry. This fork restructures that knowledge base into Copilot-sized skills and adds an agile transformation suite. See `NOTICE`.

## Why this exists

A Copilot agent with a knowledge base can find documents. Skills teach it **how to do the work**: run a maturity assessment, design an operating model, write a steerco report, structure a problem. Each skill loads only when a request needs it, so the agent stays fast and focused.

Every skill is built to Microsoft's limits (under 20,000 characters of instructions, at most 20 reference files, no deep folders, Markdown only). You can upload them as they are.

## Build an agent in layers

| Layer | Choose | Packs |
|---|---|---|
| 1. Base | All three | `base-engagement-essentials`, `base-problem-solving-and-analysis`, `base-communication-and-stakeholders` |
| 2. Specialty | One | agile, operating model and org, tech and AI strategy, corporate strategy, pricing and growth, deals and due diligence, transformation delivery |
| 3. Industry | One | financial services, cross-sector primers (other sectors coming) |
| 4. Geography | One | UK (others coming) |

That's 6 skills per agent, within Agent Builder's limit of 8. Example: an agile consultant for UK banks = 3 base + `specialty-agile` + `industry-financial-services` + `geo-uk`. More examples in [`copilot/agents/`](copilot/agents/).

**Engagement manager agent.** To run engagements that cross specialisms, build one specialist agent per specialty and an engagement-manager agent that orchestrates them: 3 base packs + `lead-engagement-manager` + one industry + one geography, with the specialists connected in Copilot Studio. You uncomment the specialists in play in its instructions. See [`copilot/agents/engagement-manager.md`](copilot/agents/engagement-manager.md).

## Quick start (Copilot Studio or Agent Builder)

1. **Choose your packs** from `packs/` using the table above.
2. **Create the agent.** Paste [`copilot/instructions-template.md`](copilot/instructions-template.md) into Instructions and add your firm's SharePoint library under Knowledge.
3. **Zip and upload each pack.** For Microsoft, `SKILL.md` must sit at the root of the zip, **not inside a folder**. Claude needs the opposite. See [docs/install.md](docs/install.md).
4. **Test** with [docs/evals.md](docs/evals.md).

## Packs and skills: one source of truth

The individual skills in `skills/` are the source. The packs in `packs/` are **generated** from them automatically on GitHub whenever the skills change, so the two never drift apart. CI fails if a pack is out of date, or if any skill or reference file on main is missing from every pack. Edit skills, not packs.

Use packs for layered agents and wherever the 8-skill limit applies. Use individual skills for finer control in Copilot Studio, GitHub Copilot or Claude. Don't install a pack and its own skills in the same agent.

## The individual skills

### Core: for any consultant

| Skill | Use it for | Files |
|---|---|---|
| [`client-and-stakeholder-management`](skills/core/client-and-stakeholder-management/SKILL.md) | Stakeholder maps, comms plans, change impact, difficult clients | 10 |
| [`engagement-manager`](skills/core/engagement-manager/SKILL.md) | Orchestrate specialist agents: workstreams, handoff briefs, integration and QA, engagement log | 4 |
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

### Geography

| Skill | Use it for | Files |
|---|---|---|
| [`uk-consulting-context`](skills/geo/uk-consulting-context/SKILL.md) | UK regulation and law, public-sector procurement and business cases, UK conventions | 3 |

## Make it yours (no code to run)

Everything here is plain Markdown. You never need to run a script, install anything or use a terminal, so it works on locked-down corporate laptops.

1. **Download** the repo (green **Code** button → **Download ZIP**), or fork it if you use GitHub. Use a private copy for anything confidential.
2. Open `firm-profile.md` in any text editor and fill it in: your firm's name, where knowledge lives, your names for methods, confidentiality rules and house style. If you upload packs, it's in `packs/base/base-engagement-essentials/references/`; if you upload individual skills, it's in `skills/core/knowledge-base-first/references/`. Edit the copy you'll upload.
3. Optionally replace default templates and rubrics in any `references/` folder with your own Markdown files.
4. Zip and upload (see [docs/install.md](docs/install.md)).

The `scripts/` folder is for the repository's own maintenance. GitHub runs those checks, and rebuilds the packs whenever the skills change, automatically. You don't need them.

## Repo layout

```
skills/            the source: 28 individual skills
├── core/          7 skills any consultant uses
├── agile/         8 agile and transformation skills
├── consulting/   12 management consulting skills
└── geo/           1 geography skill (UK)
packs/             generated layered packs (don't edit by hand)
├── packs.json     which skills go in which pack
├── base/          3 packs every agent gets
├── lead/          1 pack for an engagement-manager agent
├── specialty/     7 packs, choose one
├── industry/      2 packs, choose one
├── geo/           1 pack, choose one
└── extras/        1 optional pack
copilot/
├── instructions-template.md   agent instructions to paste into Copilot
└── agents/                    how to build a layered agent, and an engagement-manager agent
docs/              install guide, evals, frameworks and case-study guides
examples/          demo deliverables (PDF, Excel, HTML) and eval fixtures; not part of any skill
scripts/           validate_skills.py, eval_routing.py (routing tests), check_provenance.py, build_packs.py; GitHub runs them, and they are not needed to use the skills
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
- 11 more skills were added for agile transformation and core consulting tasks, plus a UK geography skill.
- Layered packs (base, specialty, industry, geography) generated from the skills, so an agent fits Agent Builder's 8-skill limit.
- GenAI benchmarks were updated to 2025–26 (original issue #5).
- The instruction to hide the provenance of practice cases was replaced with an honesty rule.
- Claude-only packaging files were removed. The skills remain Claude-compatible.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Run the validator before opening a pull request; CI runs it too.

## Licence

Apache 2.0. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE). Original work © DogInfantry.
