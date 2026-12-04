# Recipe: Engagement manager (orchestrates the specialist agents)

The other recipes build **specialist** agents. Real engagements cross specialisms: an operating-model redesign at a bank needs operating-model design, agile, a financial-services regulatory check, employment rules and a transition plan, all pulled into one answer.

The **engagement manager (EM)** agent does that. It frames the client question, splits it into workstreams, briefs the right specialist agent for each, checks what comes back, reconciles the numbers and writes one answer. It does the generalist work (issue trees, synthesis, storylines, stakeholder maps, status reports) itself.

```
                        ┌──────────────────────────┐
           user ──────▶ │   Engagement manager     │ ── engagement log (saved by the user)
                        │   core skills + EM skill │
                        └────────────┬─────────────┘
              briefs ▼               │               ▲ returns
   ┌───────────┬───────────┬─────────┴──┬────────────┬────────────┐
   │  Agile    │ Op model  │ Tech & AI  │  Deals     │  ...       │   specialist agents
   └───────────┴───────────┴────────────┴────────────┴────────────┘   (only those in play)
```

## Skills (8)

| Skill | Folder |
|---|---|
| engagement-manager | `skills/core/engagement-manager/` |
| knowledge-base-first | `skills/core/knowledge-base-first/` |
| problem-solving-and-structuring | `skills/consulting/problem-solving-and-structuring/` |
| quantitative-analysis | `skills/consulting/quantitative-analysis/` |
| executive-communication | `skills/core/executive-communication/` |
| client-and-stakeholder-management | `skills/core/client-and-stakeholder-management/` |
| steering-report-writer | `skills/core/steering-report-writer/` |
| proposals-and-commercials | `skills/core/proposals-and-commercials/` |

Don't add specialist skills to the EM agent in a multi-agent setup; the connected agents hold them. In Copilot Studio you can add `industry-intelligence` so the EM can sanity-check sector numbers itself.

## Two ways to build it

| | Multi-agent (recommended) | Single agent |
|---|---|---|
| Where | Copilot Studio | Copilot Studio |
| Specialists are | Separate connected agents, each built from a recipe below | Specialist skills installed in the EM agent alongside the 8 above |
| Specialists available | As many as you connect | As many skills as you add (Copilot Studio allows 100) |
| Good for | A practice running mixed engagements | Trying the pattern |

Agent Builder allows only 8 skills and doesn't offer agent-to-agent orchestration `[TO VERIFY against current Microsoft documentation]`. There, drop `quantitative-analysis` and `proposals-and-commercials` from the list above and add the two specialist skills you need most. For more, use the `layered-packs` branch, where the specialisms are bundled into packs.

## Specialist agents

Build each specialist from a recipe, or from the core trio (`knowledge-base-first`, `problem-solving-and-structuring`, `executive-communication`) plus the specialism's skills:

| Specialist | Build from |
|---|---|
| Agile transformation | [Agile transformation consultant](agile-transformation-consultant.md) or [Agile coach](agile-coach.md) |
| Operating model and organisation | Core trio + `operating-model-designer`, `cost-operations-and-org-design`, `client-and-stakeholder-management` |
| Technology and AI strategy | Core trio + `ai-and-digital-strategy`, `quantitative-analysis` |
| Corporate strategy | [Strategy consultant](strategy-consultant.md) |
| Pricing and growth | Core trio + `pricing-growth-and-product`, `quantitative-analysis` |
| Deals and due diligence | [Deals and transformation](deals-and-transformation.md) |
| Transformation delivery | Core trio + `transformation-delivery`, `steering-report-writer`, `agile-metrics-okrs` |
| Industry lens | Core trio + `industry-intelligence` (+ `regulated-industry-lens` for financial services) |

In each specialist's instructions, include the *specialist return contract* block from [`copilot/instructions-template.md`](../instructions-template.md), so its answers come back in a shape the EM can check and combine.

## Setting it up (multi-agent, Copilot Studio)

1. **Build each specialist agent** you need, as above, with the return contract in its instructions.
2. Give each specialist the **description** from [the table below](#specialist-agent-descriptions), and publish it. Allow other agents to connect to it (a setting on the specialist agent `[TO VERIFY: menu names change]`).
3. **Build the EM agent** with the 8 skills above.
4. In the EM agent, turn on **generative orchestration** and add each specialist under **Agents** as a connected agent `[TO VERIFY: menu names change]`.
5. Paste the EM instructions below into **Instructions**: fill the brackets, uncomment the blocks for the specialists you connected in step 4, and delete every block still commented out.
6. Add the firm's knowledge base under **Knowledge**, including the folder where engagement logs are saved.
7. Run the evals in [`docs/evals.md`](../../docs/evals.md), section C.

## Setting it up (single agent)

1. Create the agent with the 8 skills above plus the specialist skills you want.
2. Paste the EM instructions, uncomment the blocks for the specialisms you installed, and change the roster line to "Specialists are skills installed in this agent".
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

The industry and geography lenses are optional as separate agents: you can add industry-intelligence (and a geography skill, where there is one) to the EM agent itself. Connect separate lens agents when engagements span several sectors or countries.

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

## Test prompts

- We need to move a UK bank's change function to product teams and cut its cost by 15%. Plan the engagement.
- Go ahead with the first workstream. (Check it sends a handoff brief, not the whole conversation.)
- Here are the returns from the operating-model and agile specialists. Pull them together.
- [Paste a saved engagement log] Where are we?

## Things to know

- **Specialists remember nothing between calls.** The handoff brief must carry everything they need. That's why the skill insists on briefs rather than forwarding the conversation.
- **The engagement log is the memory.** The EM prints it after each turn that changes the plan. Save it in the engagement folder and connect that folder as knowledge, or paste it back next session.
- **Keep specialists specialist.** Don't install the engagement-manager skill in specialist agents, and don't install specialist skills in a multi-agent EM. Overlap makes routing unpredictable.
- **Cost and latency.** Every specialist call is another agent run. For a quick question, the EM should brief one specialist, not fan out to all of them.
- **Data boundaries.** Connected agents may use different knowledge sources and permissions. Check that a specialist agent should see the client material the EM sends it.
