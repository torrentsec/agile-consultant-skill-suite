# Bundled reference files from the operating-model-designer skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: tom-dimensions.md | TOM design prompts |
| Source file: example-operating-model-designer.md | Worked example: TOM options for a 300-person IT function |

---

# Source file: tom-dimensions.md

# TOM design prompts

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

**Value streams & products**
- What are the customer journeys, products or platforms that create value? Which are operational vs development value streams?
- Where do the biggest hand-offs sit today?

**Team structure**
- Can each team deliver to a customer with minimal hand-offs? Which dependencies remain, and can a platform team absorb them?
- What is the right team-of-teams size (typically 50–125 people) and grouping logic?
- Cognitive load: is any team owning too much?

**Roles & accountabilities**
- Who owns outcomes, prioritisation, technical quality, people leadership, risk?
- How do product roles map to existing Senior Manager / certified roles and control owners?
- Which current roles disappear, change, or appear? (Flag HR implications.)

**Decision rights & governance**
- Build a decision-rights matrix (RAPID or RACI) for: prioritisation, funding release, architecture, release to production, risk acceptance.
- Which committees can be replaced by cadence-based reviews with evidence?

**Funding & portfolio**
- Can funding move from projects to persistent teams or value streams? What does Finance need (capitalisation, cost transparency, benefits tracking)?
- What guardrails replace business-case approvals?

**Planning & cadence**
- Quarterly planning event? Who attends? How are cross-train dependencies resolved?
- How does the annual budget cycle connect to quarterly planning?

**Risk & control integration**
- Which controls can be automated in the delivery pipeline (segregation of duties, testing evidence, change records)?
- How is 2nd line engaged: embedded partner, cadence reviews, or thematic reviews?

**Technology & platforms**
- Which architectural couplings force teams to coordinate releases?
- What internal platforms would most increase team autonomy?

**People & culture**
- Career paths for product, engineering, agile coaching roles?
- What leadership behaviours must change, and how will they be supported?

**Metrics**
- Flow (lead time, throughput, flow efficiency), outcomes (customer/business KPIs), quality and stability (DORA metrics), risk (incidents, control failures), and people (engagement).

---

# Source file: example-operating-model-designer.md

# Worked example: TOM options for a 300-person IT function

> Last reviewed: 2026-12. Written for this suite as a model of good output, not taken from a real engagement. Every figure, name and quote is [ILLUSTRATIVE].

**Request:** "Give me TOM options for a 300-person IT function at a mid-size insurer. Line management can't change this year."

## Output

**Constraints taken as given:** line management fixed for 12 months; annual budget cycle; SM&CR-style accountabilities for this firm `[TO VERIFY]`; works council consultation needed for role changes.

**Design principles (draft for client agreement):** teams own a customer journey end to end; platforms serve teams as products; funding follows persistent teams, not projects; risk controls are built into the pipeline.

| Criterion | Weight | A: Journey teams over a virtual matrix | B: Platform-first, journeys later | C: Project portfolio with agile teams |
|---|---|---|---|---|
| Speed to customer value | 30% | 4: hand-offs removed for 2 core journeys | 2: value lands late | 2: projects still restart teams |
| Fit with fixed line management | 25% | 3: dotted lines need clear decision rights | 4 | 5 |
| Risk and control clarity | 20% | 3: needs accountability mapping | 4 | 4 |
| Cost and effort to transition | 25% | 3 | 3 | 5 |
| **Weighted total** | 100% | **3.30** | **3.15** | **3.90** |

**Recommendation:** Option A, despite C's higher score, *if* the client weights speed above transition effort. On the agreed weights C wins, so the choice needs an explicit decision by the CIO. The weighting, not the consultant, should decide.

| Wave | Scope | Timing | Entry criteria | Exit criteria | Dependencies |
|---|---|---|---|---|---|
| Pilot | Claims journey, 3 teams | Q1–Q2 | Sponsor named; decision rights agreed | Lead time down ≥ 30% | Works council briefing |
| Expand | Policy servicing, 6 teams | Q3–Q4 | Pilot exit met | Persistent funding approved | Budget cycle |
| Embed | Remaining journeys | Year 2 | Line management review possible | Old project gates retired | HR redesign |

## Why this works
- The three options are all genuine; none is a straw man.
- The appraisal shows the weights and admits that the recommendation depends on them.
- The fixed line management is designed around, not ignored.
