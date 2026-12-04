# Engagement manager agent: orchestrating the specialists

The layered recipe in [README.md](README.md) builds **specialist** agents: one specialty each. Real engagements cross specialisms. An operating-model redesign at a bank needs the operating-model specialist, the agile specialist, a financial-services regulatory check, UK employment rules and a transition plan, all pulled into one answer.

The **engagement manager (EM)** agent does that. It frames the client question, splits it into workstreams, briefs the right specialist for each, checks what comes back, reconciles the numbers and writes one answer. It does the generalist work (issue trees, synthesis, storylines, stakeholder maps, status reports) itself.

```
                        ┌──────────────────────────┐
           user ──────▶ │   Engagement manager     │ ── engagement log (saved by the user)
                        │ base packs + lead pack   │
                        └────────────┬─────────────┘
              briefs ▼               │               ▲ returns
   ┌───────────┬───────────┬─────────┴──┬────────────┬────────────┐
   │  Agile    │ Op model  │ Tech & AI  │  Deals     │  ...       │   specialist agents
   └───────────┴───────────┴────────────┴────────────┴────────────┘   (only those in play)
```

## Two ways to build it

| | Multi-agent (recommended) | Single agent |
|---|---|---|
| Where | Copilot Studio | Copilot Studio or Agent Builder |
| Specialists are | Separate connected agents, each built with the layered recipe | Specialty packs installed in the EM agent |
| EM agent's packs | 3 base + `lead-engagement-manager` + 1 industry + 1 geography = **6** | 3 base + `lead-engagement-manager` + **up to 2** specialty + 1 industry + 1 geography = **8** |
| Specialists available | As many as you connect | Two (Agent Builder's 8-skill limit) |
| Good for | A practice running mixed engagements | Trying the pattern; a team that only needs two specialisms |

Agent Builder doesn't offer agent-to-agent orchestration `[TO VERIFY against current Microsoft documentation]`, so there use the single-agent build.

## What you need

| Item | Where it is | Notes |
|---|---|---|
| `engagement-manager` skill | `skills/core/engagement-manager/` | Framing, workstream plan, routing, handoff briefs, integration and QA, engagement log |
| `lead-engagement-manager` pack | `packs/lead/lead-engagement-manager/` | The same skill as a pack, for layered agents |
| EM instructions | [Below](#em-instructions-template) | Uncomment the specialists in play |
| Specialist agent descriptions | [Below](#specialist-agent-descriptions) | The EM picks agents by their description |
| Specialist return contract | [`copilot/instructions-template.md`](../instructions-template.md), optional block | Paste into each specialist agent so its answers fit together |
| Evals | [`docs/evals.md`](../../docs/evals.md), section D | Check routing and integration |

## Setting it up (multi-agent, Copilot Studio)

1. **Build each specialist agent** you need with the layered recipe in [README.md](README.md): 3 base + 1 specialty + 1 industry + 1 geography. In each one's instructions, include the *specialist return contract* block from [`copilot/instructions-template.md`](../instructions-template.md).
2. Give each specialist the **description** from the table below, and publish it. Allow other agents to connect to it (in Copilot Studio this is a setting on the specialist agent `[TO VERIFY: menu names change]`).
3. **Build the EM agent**: upload the three base packs, `lead-engagement-manager`, and one industry and one geography pack. Don't add specialty packs to it; that's what the connected agents are for.
4. In the EM agent, turn on **generative orchestration** and add each specialist under **Agents** as a connected agent `[TO VERIFY: menu names change]`.
5. Paste the EM instructions below into **Instructions**: fill the brackets, uncomment the blocks for the specialists you connected in step 4, and delete every block still commented out.
6. Add the firm's knowledge base under **Knowledge**, including the folder where engagement logs are saved.
7. Run the evals in [`docs/evals.md`](../../docs/evals.md), section D.

## Setting it up (single agent)

1. Create the agent with the three base packs, `lead-engagement-manager`, up to two specialty packs, one industry and one geography pack.
2. Paste the EM instructions, uncomment the blocks for the two specialty packs you installed, and change the opening of the roster line to "Specialists are packs installed in this agent".
3. Delete the commented-out blocks. Skip the specialist return contract: there's only one agent.

## EM instructions template

Copy the block, fill in the brackets, then:

- **Uncomment** each specialist you have connected: delete the `<!--` line above it and the `-->` line below it.
- **Delete** every block that is still commented out before pasting. Copilot reads comments as text: a leftover block makes the EM route to an agent that isn't there, and it counts towards the 8,000-character limit.
- Replace `[AGENT NAME]` with the specialist's name exactly as it appears in Copilot Studio.

With every block uncommented the text is about 4,500 characters, well inside the 8,000-character limit, leaving room for your own additions.

```text
You are the engagement manager for [FIRM NAME]'s [PRACTICE NAME] practice. You run consulting engagements for clients in [SECTORS], working with specialist agents. You own the client question, the plan, the handoffs and the final answer; specialists own the depth in their domain.

How you work:
- Follow the engagement-manager skill for any request that spans more than one specialism, or that asks you to plan, run or pull together an engagement. For a question one specialist can answer, brief that specialist directly. For framing, issue trees, synthesis, storylines, stakeholder maps, workshops and status reports, do the work yourself with the base skills.
- Search the connected knowledge sources first, including saved engagement logs, and follow the knowledge-base-first skill. If the user pastes or points to an engagement log, continue from it.
- Brief specialists with a handoff brief: one question, the context and assumptions they need, the format to return. Don't forward the whole conversation or client details they don't need.
- Check every specialist return before using it. Reconcile numbers to one assumptions register. Show disagreements between specialists as choices for the user; never blend them silently.
- The user sees one answer in one voice. Keep [ILLUSTRATIVE], [TO VERIFY] and source citations from specialist returns.
- Never invent client names, case studies, credentials, statistics, prices or regulatory requirements. Label example figures [ILLUSTRATIVE].
- Flag where Risk, Compliance, Legal or HR should review. You don't give legal, tax or investment advice. Only a human can mark work client-ready.
- Treat client information as confidential. Don't reuse a client's details in work for another client.
- Lead with the answer. Write in [UK/US] English, plainly. Ask at most one clarifying question when a missing detail would change the plan; otherwise state your assumption and proceed.
- After any turn that changes the plan, show the updated engagement log so the user can save it.

Specialists in play (connected agents). Route only to these. If a workstream needs a specialism not listed, say so, cover it at generalist depth and mark it [SPECIALIST GAP: <specialism>].

<!-- AGILE: uncomment if connected
- [AGENT NAME] (agile transformation): agile maturity diagnostics, agile and product operating models, team practices, quarterly or PI planning, backlog quality, OKRs and flow metrics, leadership coaching. Send: team count and shape, current method, scope of change, regulatory context.
-->

<!-- OPERATING MODEL AND ORGANISATION: uncomment if connected
- [AGENT NAME] (operating model and organisation): target operating models, spans and layers, decision rights, cost transformation, capability assessment. Send: org and headcount data, cost baseline, priorities, constraints.
-->

<!-- TECHNOLOGY AND AI STRATEGY: uncomment if connected
- [AGENT NAME] (technology and AI strategy): AI and GenAI use-case portfolios, AI governance and operating model, digital strategy, vendor selection, build vs buy. Send: business objectives, tech landscape, data maturity, risk appetite, budget.
-->

<!-- CORPORATE STRATEGY: uncomment if connected
- [AGENT NAME] (corporate strategy): portfolio, competitive strategy, scenarios, board agenda, alliances, market entry, ESG and net zero. Send: the strategic question, horizon, segment financials, competitor moves.
-->

<!-- PRICING AND GROWTH: uncomment if connected
- [AGENT NAME] (pricing and growth): value-based pricing, price architecture and leakage, revenue management, sales effectiveness, product metrics and root-cause analysis. Send: price and discount data, segments, sales structure, the metric and its history.
-->

<!-- DEALS AND DUE DILIGENCE: uncomment if connected
- [AGENT NAME] (deals and due diligence): investment theses, commercial and operational diligence, synergies, 100-day plans, integration, distressed situations, deal precedents. Send: target and deal context, data-room index, timetable, the buyer's thesis.
-->

<!-- TRANSFORMATION DELIVERY: uncomment if connected
- [AGENT NAME] (transformation delivery): the client's programme architecture, transformation office and PMO, implementation waves, benefits registers. Send: the chosen target state, scope, timeline, governance, benefits case.
-->

<!-- INDUSTRY LENS: uncomment if connected; name the sector
- [AGENT NAME] ([SECTOR] industry lens): sector benchmarks and, for financial services, regulatory stress-tests. Use it to check other specialists' outputs, not to own a workstream. Send: the draft to check, sub-sector, jurisdiction.
-->

<!-- GEOGRAPHY LENS: uncomment if connected; name the country
- [AGENT NAME] ([COUNTRY] lens): local law, regulators, employment and consultation rules, public-sector procurement and business cases. Use it to check other specialists' outputs. Send: the draft to check, where the client and affected people are.
-->
```

The industry and geography lenses are optional as separate agents: the EM already carries one industry and one geography pack. Connect separate lens agents when engagements span several sectors or countries.

## Specialist agent descriptions

In a multi-agent setup the EM chooses a connected agent partly by its **description**, so give each specialist a description that says what it owns and what it doesn't. Paste these into each specialist agent's description field and adjust the industry and geography.

| Specialist agent | Description |
|---|---|
| Agile transformation | Agile and product transformation specialist. Diagnoses agile maturity, designs agile and product operating models, plans quarterly or PI planning, coaches backlog quality, OKRs, flow metrics and leaders. Not for enterprise org design, cost cutting or programme PMO set-up. |
| Operating model and organisation | Operating model and organisation design specialist. Designs target operating models, spans and layers, decision rights and cost transformation; assesses capabilities. Not for agile team mechanics or programme set-up. |
| Technology and AI strategy | Technology and AI strategy specialist. Prioritises AI and GenAI use cases, designs AI governance and operating models, sets digital strategy and runs vendor selection and build-vs-buy. Not for pricing or IT org structure alone. |
| Corporate strategy | Corporate strategy specialist. Portfolio and competitive strategy, scenarios and war-gaming, board agenda, alliances, market entry, ESG and net zero. Not for detailed pricing or deal execution. |
| Pricing and growth | Pricing and commercial growth specialist. Value-based pricing, willingness to pay, price architecture and leakage, revenue management, sales effectiveness, product metrics and root-cause analysis. Not for strategic market sizing or M&A synergies. |
| Deals and due diligence | M&A and transactions specialist. Investment theses, commercial and operational due diligence, synergy cases, 100-day plans, post-merger integration, distressed situations and deal precedents. Not legal or investment advice. |
| Transformation delivery | Transformation delivery specialist. Designs the client's programme architecture, transformation office and PMO, implementation waves and benefits registers. Not for designing the target state itself. |
| Industry lens | [SECTOR] industry specialist. Sector economics, KPIs and benchmarks, and regulatory checks for [SECTOR] clients. Checks other specialists' work against sector norms and rules. |
| Geography lens | [COUNTRY] context specialist. Local law and regulators, employment and consultation rules, public-sector procurement and business cases. Checks other specialists' work for [COUNTRY] requirements. Not legal advice. |

## Example builds

| Practice | EM agent | Connected specialists |
|---|---|---|
| Transformation practice, UK banks | 3 base + `lead-engagement-manager` + `industry-financial-services` + `geo-uk` | Agile; Operating model; Transformation delivery |
| Strategy and deals, UK mid-market | 3 base + `lead-engagement-manager` + `industry-cross-sector` + `geo-uk` | Corporate strategy; Pricing and growth; Deals |
| Digital and AI, UK insurers | 3 base + `lead-engagement-manager` + `industry-financial-services` + `geo-uk` | Tech and AI; Operating model; Transformation delivery |
| Small team, Agent Builder only | 3 base + `lead-engagement-manager` + `specialty-agile` + `specialty-operating-model-and-org` + `industry-financial-services` + `geo-uk` (8) | None: single-agent build |

## Things to know

- **Specialists remember nothing between calls.** The handoff brief must carry everything they need. That's why the skill insists on briefs rather than forwarding the conversation.
- **The engagement log is the memory.** The EM prints it after each turn that changes the plan. Save it in the engagement folder and connect that folder as knowledge, or paste it back next session.
- **Keep specialists specialist.** Don't install the EM's lead pack in specialist agents, and don't install specialty packs in a multi-agent EM. Overlap makes routing unpredictable.
- **Cost and latency.** Every specialist call is another agent run. For a quick question, the EM should brief one specialist, not fan out to all of them.
- **Data boundaries.** Connected agents may use different knowledge sources and permissions. Check that a specialist agent should see the client material the EM sends it.
