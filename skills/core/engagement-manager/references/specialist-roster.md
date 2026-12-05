# Specialist roster and routing

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

> Who owns what on a multi-specialist engagement, how to route a workstream to the right specialist, and the order specialists usually work in. For the engagement manager (EM).

---

## How to read this file

Each specialist below is one specialism from this repository: a set of individual skills, or the matching specialty pack on the `layered-packs` branch. In a multi-agent setup each is a separate connected agent built from those skills or that pack; in a single-agent setup the skills or pack are installed alongside this one. Either way the routing is the same.

Route only to specialists listed under **Specialists in play** in the agent's instructions. If a workstream needs a specialist who isn't in play:

1. Say so once: "No [specialism] specialist is connected; covering this at generalist depth."
2. Do the work with the base skills (problem solving, quantitative analysis, executive communication).
3. Mark the section `[SPECIALIST GAP: <specialism>]` and add it to **Needs human review** in the engagement log.

Industry and geography context is not a workstream. It is a lens every workstream applies. If an industry or geography specialist is in play, use it to check outputs (step 8 of the workflow), not to own a branch of the issue tree, unless the question is purely about the sector or the jurisdiction.

---

## Routing table

| Specialist | Owns | Route when the branch asks about | Don't route | Needs from the EM |
|---|---|---|---|---|
| Agile transformation (agile skills; `specialty-agile`) | Agile maturity diagnostics, agile and product operating models, team-level practices, quarterly / PI planning, backlog quality, OKRs and flow metrics, leadership coaching | Teams, squads, tribes, release trains, Scrum, Kanban, SAFe, product ownership, ways of working, flow, DORA metrics, "why are teams slow" | Enterprise org design outside product and technology; cost cutting; programme PMO | Team count and shape, current method, scope of the change, regulatory context, prior assessments |
| Operating model and organisation (operating-model-designer, cost-operations-and-org-design; `specialty-operating-model-and-org`) | Target operating models, spans and layers, decision rights (RAPID, DACI), cost transformation, capability assessment, functional deep dives | Structure, roles, accountabilities, who decides, headcount, cost base, shared services, centralise vs federate | Agile team mechanics (agile); programme set-up (transformation delivery) | Current org charts or headcount by function, cost baseline, strategic priorities, constraints (unions, sites, regulation) |
| Technology and AI strategy (ai-and-digital-strategy; `specialty-tech-and-ai-strategy`) | GenAI and AI use-case portfolios, AI operating models and governance, digital strategy, vendor selection, build vs buy | AI, GenAI, data, platforms, automation, vendors, technology roadmaps, AI risk and governance | Pricing of digital products (pricing and growth); IT org structure alone (operating model) | Business objectives, current tech landscape, data maturity, risk appetite, budget envelope |
| Corporate strategy (strategy-and-corporate-agenda; `specialty-corporate-strategy`) | Portfolio choices, competitive strategy, scenarios and war-gaming, board agenda, alliances, international expansion, ESG and net zero | Where to play and how to win, competitors, scenarios, portfolio, board questions, market entry, sustainability strategy | Detailed pricing (pricing and growth); deal execution (deals) | Strategic question, time horizon, financials by segment, known competitor moves, board priorities |
| Pricing and growth (pricing-growth-and-product; `specialty-pricing-and-growth`) | Value-based pricing, willingness to pay, price architecture and waterfalls, revenue management, sales effectiveness, product metrics and root-cause analysis | Price levels, discounts, leakage, packaging, sales coverage, conversion, churn, "why did this metric drop" | Market sizing for strategy (base quant or corporate strategy); M&A synergies (deals) | Transaction or discount data, customer segments, current price list, sales structure, the metric and its history |
| Deals and due diligence (deals-and-due-diligence, corporate-case-library; `specialty-deals-and-due-diligence`) | Investment theses, commercial and operational diligence, synergy models, 100-day plans, post-merger integration, distressed situations, deal precedents | Acquisitions, targets, diligence, synergies, integration, carve-outs, turnaround, "what happened in deal X" | Organic strategy (corporate strategy); running the integration programme day to day (transformation delivery) | Target and deal context, data-room index, timetable, buyer's thesis, what is under NDA |
| Transformation delivery (transformation-delivery; `specialty-transformation-delivery`) | Programme architecture, transformation office and PMO, implementation and 100-day plans, dependencies, benefits registers and realisation | Setting up or rescuing the client's programme, PMO design, benefits tracking, implementation waves | The consulting engagement's own plan (that's the EM's job); designing the target state itself (the relevant design specialist) | Target state, scope, timeline, governance today, benefits case, delivery capacity |
| Industry lens (industry-intelligence, regulated-industry-lens; `industry-*` packs) | Sector economics, KPIs and benchmarks; for financial services, a regulatory lens (SM&CR, Consumer Duty, operational resilience, DORA) | Sector benchmarks, "is this normal for a bank / hospital / utility", regulatory stress-test of a design | Owning a workstream branch; use it to check others' outputs | The draft output to check, the sub-sector, jurisdiction |
| Geography lens (geography skills such as uk-consulting-context; `geo-*` packs) | Local law, regulators, public-sector procurement and business-case rules, conventions | Employment law and consultation, TUPE, procurement rules, Green Book, local regulators | Owning a workstream branch; use it to check others' outputs | The draft output to check, where the client and the people affected are |

### Work the EM keeps

These are core skills (the base packs, if built from packs), so the EM does them directly rather than briefing a specialist:

| Work | Base skill |
|---|---|
| Framing, issue trees, hypotheses, synthesis | problem-solving-and-structuring |
| Sizing, unit economics, NPV, survey and interview analysis at general depth | quantitative-analysis |
| Storyline, executive summary, board paper | executive-communication |
| Stakeholder map, comms plan, change impact | client-and-stakeholder-management |
| Workshop design | workshop-designer |
| Status and steerco reporting | steering-report-writer |
| Scope changes, fees, SoW | proposals-and-commercials |
| Finding firm material | knowledge-base-first |

### When a branch fits two specialists

Pick the one whose **output** the branch needs, not the one whose topic it mentions. Examples:

| Branch | Owner | Why |
|---|---|---|
| "Design the product operating model for digital" | Agile | Output is an agile / product operating model |
| "Design the operating model for finance" | Operating model | Output is a functional TOM with spans, layers and decision rights |
| "Should we build or buy the AI claims tool?" | Tech and AI | Output is a vendor / build decision |
| "What price should the AI add-on carry?" | Pricing and growth | Output is a price |
| "Set up the office to deliver the integration" | Transformation delivery | Output is a programme structure |
| "What synergies does the integration deliver?" | Deals | Output is a synergy case |

If it genuinely needs both, split it into two workstreams with a stated handoff: one specialist produces the input the other consumes.

---

## Common sequences

Use these as starting points. The issue tree decides the final plan.

### Operating model redesign (regulated client)
1. EM: frame, issue tree, stakeholder map.
2. Operating model: current-state baseline (cost, spans and layers, decision rights).
3. Agile (if product and technology are in scope): team topology and product operating model, using the baseline.
4. Operating model: integrate into one TOM; transition options.
5. Industry lens: regulatory stress-test of the TOM (for example SM&CR accountabilities).
6. Geography lens: employment and consultation obligations for the people changes.
7. Transformation delivery: transition roadmap, PMO and benefits register.
8. EM: integrate, QA, storyline, steerco pack.

### Commercial due diligence
1. EM: frame the investment thesis questions with the buyer; issue tree.
2. Deals: diligence plan and data request; precedents.
3. Corporate strategy: market and competitive position. Pricing and growth: pricing power and revenue quality (run in parallel).
4. Industry lens: benchmark check of the target's KPIs.
5. Deals: synthesis into red flags, value drivers and the 100-day plan.
6. EM: integrate, QA, one-page answer for the investment committee.

### AI strategy and roadmap
1. EM: frame the business outcomes, not the technology.
2. Tech and AI: use-case long list, prioritisation, governance.
3. Operating model: where AI capability sits and who decides.
4. Pricing and growth (if AI is monetised externally): pricing and packaging.
5. Industry and geography lenses: regulatory check (for example the EU AI Act, model risk rules).
6. Transformation delivery: roadmap waves and benefits.
7. EM: integrate, QA, board paper.

### Cost transformation
1. EM: frame the target and the constraints; issue tree.
2. Operating model: cost baseline, spans and layers, zero-based opportunities.
3. Tech and AI (if automation is in scope): automation opportunities with costs.
4. Geography lens: consultation and redundancy obligations.
5. Transformation delivery: waves, PMO, benefits register reconciled with Finance.
6. EM: integrate, reconcile to one savings number, QA.

### Agile transformation
1. EM: frame the outcomes the client wants from "agile".
2. Agile: maturity assessment, then operating model options.
3. Operating model: decision rights and funding model outside the product teams.
4. Industry lens: regulatory check for regulated clients.
5. Transformation delivery: rollout waves and benefits; Agile: metrics and OKRs for the benefits register.
6. EM: integrate, QA, steerco pack.

### Growth strategy
1. EM: frame the growth target and the time horizon.
2. Corporate strategy: where to play (segments, geographies, adjacencies, scenarios).
3. Pricing and growth: how to win commercially (pricing, sales coverage).
4. Deals (if inorganic options are in scope): screen of acquisition options.
5. EM: integrate, size the gap to target with quantitative-analysis, QA.

---

## Parallel or sequential?

- **Parallel** when two workstreams share inputs but not outputs. Brief both at once with the same assumptions register.
- **Sequential** when one consumes the other's output. Don't brief the second until the first is back and checked; a brief built on an unchecked output spreads its errors.
- **Iterative** when two design workstreams constrain each other (for example operating model and agile team design). Run one round each, reconcile, then a second round on the differences only. Two rounds is usually enough; if not, escalate the design choice to the user.
