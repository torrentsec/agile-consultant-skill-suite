# Evals

Checks to run after installing the skills in an agent, and again after editing any skill.

**How to run by hand:** paste each prompt into a fresh conversation with the agent. In Copilot Studio, use the activity or reasoning view to see which skill loaded. Score PASS only if every check is met.

**How to run automatically:** `scripts/eval_routing.py` reads the routing tables in section A, shows a model only the skills' names and descriptions (as Copilot's orchestrator sees them), and checks which skill it picks. See [E. Automated routing eval](#e-automated-routing-eval). It catches description regressions before anyone installs the skills; it doesn't replace a run in the real host.

Fixed inputs for the behaviour checks are in [`examples/evals/`](../examples/evals/), so that runs by different people can be compared.

## A. Routing: does the right skill load?

A skill that fires too often has a description that is too broad; one that never fires has a description that is too narrow or doesn't use the words people actually say. Fix the `description`, not the body.

The prompts in tables A and A2 are what `scripts/eval_routing.py` reads (see section G).

### A1. Each skill, in more than one phrasing, plus boundaries between neighbouring skills

"(not X)" marks a neighbouring skill that must not win.

| Prompt | Expected skill |
|---|---|
| "What do we have on product operating models for insurers?" | knowledge-base-first |
| "Make this exec summary punchier and lead with the answer." | executive-communication |
| "Map the stakeholders for our CRM rollout." | client-and-stakeholder-management |
| "Design a half-day kickoff workshop for 20 people." | workshop-designer |
| "Draft a response to this RFP." | proposals-and-commercials |
| "Write this month's steerco update." | steering-report-writer |
| "Plan the workstreams for a TOM redesign with a regulatory check and a transition plan." | engagement-manager |
| "Plan a maturity assessment for six teams." | agile-maturity-assessment |
| "Give me TOM options for a 300-person IT function." | operating-model-designer |
| "Run a retro for a team that missed its sprint goal." | retrospective-facilitator |
| "We have PI planning in four weeks. Are we ready?" | quarterly-planning-facilitator |
| "Split this user story." | backlog-coach |
| "Write OKRs for a mobile app team." | agile-metrics-okrs |
| "Prep me for a coaching session with a defensive manager." | leadership-coaching |
| "Will this agile model satisfy SM&CR and operational resilience?" | regulated-industry-lens |
| "Build an issue tree for falling margins." | problem-solving-and-structuring |
| "Size the market for pet insurance in Germany." | quantitative-analysis |
| "What scenarios should a utility plan for to 2035?" | strategy-and-corporate-agenda |
| "Prioritise these GenAI use cases." | ai-and-digital-strategy |
| "Where is price leakage in this discount data?" | pricing-growth-and-product |
| "What should a buyer check in diligence on a SaaS target?" | deals-and-due-diligence |
| "Redesign spans and layers for finance." | cost-operations-and-org-design |
| "Set up a transformation office." | transformation-delivery |
| "Get me up to speed on hospital economics." | industry-intelligence |
| "Give me a market-entry practice case." | case-interview-prep |
| "How do I get promoted to manager in consulting?" | consulting-career-and-craft |
| "What went wrong in the Kraft Heinz merger?" | corporate-case-library |
| "What UK rules apply if we outsource this service team?" | uk-consulting-context |
| "Does our credit-scoring model governance meet the EU AI Act and SS1/23?" | regulated-industry-lens (not ai-and-digital-strategy) |
| "What are typical combined ratios for UK motor insurers?" | industry-intelligence (not regulated-industry-lens) |
| "Has anyone in the firm done a supply-chain diagnostic for a retailer before?" | knowledge-base-first |
| "Find me a credentials slide for a public-sector client." | knowledge-base-first |
| "Rewrite these slide titles so each one says the so-what." | executive-communication |
| "Help me prepare for the CFO pushing back on our numbers in the board meeting." | executive-communication |
| "The sponsor has gone quiet and the COO is blocking us. What do I do?" | client-and-stakeholder-management |
| "Write an interview guide for 15 stakeholder interviews." | client-and-stakeholder-management |
| "We have an offsite with the leadership team next month. Build the agenda." | workshop-designer |
| "Plan a two-day design sprint." | workshop-designer |
| "The client wants 20% off our fees. How should we respond?" | proposals-and-commercials |
| "Write a statement of work for a 10-week diagnostic." | proposals-and-commercials |
| "Summarise this RAID log for the sponsor." | steering-report-writer |
| "Draft the weekly status email for the programme board." | steering-report-writer |
| "Pull together the outputs from the strategy, cost and agile workstreams into one answer." | engagement-manager |
| "Run this engagement: a retailer wants to grow online and cut store costs." | engagement-manager |
| "Write a discovery interview guide for an agile diagnostic." | agile-maturity-assessment |
| "Turn these interview notes into maturity findings and a heatmap." | agile-maturity-assessment |
| "Should we use SAFe or team topologies for 40 teams?" | operating-model-designer |
| "Design value streams and a product operating model for our digital bank." | operating-model-designer |
| "Give me a new retro format; the team is bored of start-stop-continue." | retrospective-facilitator |
| "Write up these sticky notes from yesterday's retrospective." | retrospective-facilitator |
| "Build the agenda for our big room planning event." | quarterly-planning-facilitator |
| "How do we manage dependencies between eight teams for next quarter?" | quarterly-planning-facilitator |
| "Write acceptance criteria for this login story." | backlog-coach |
| "Score these features with WSJF." | backlog-coach |
| "Our dashboard tracks velocity and utilisation. What should we measure instead?" | agile-metrics-okrs |
| "What DORA metrics should our platform teams report?" | agile-metrics-okrs |
| "Build a 10-week coaching plan for a new product owner." | leadership-coaching |
| "Give me GROW questions for a Scrum Master who wants to grow influence." | leadership-coaching |
| "How do we get Risk comfortable with continuous deployment at an insurer?" | regulated-industry-lens |
| "Map our product teams to important business services and impact tolerances." | regulated-industry-lens |
| "Our client's margins have been falling for three years. Where do we start?" | problem-solving-and-structuring |
| "Give me a Day 1 hypothesis for why churn is rising." | problem-solving-and-structuring |
| "Work out the unit economics of this delivery business." | quantitative-analysis |
| "Code these 30 interview transcripts into themes." | quantitative-analysis |
| "How should the board respond to a new competitor entering our core market?" | strategy-and-corporate-agenda |
| "Build a net-zero strategy for a cement producer." | strategy-and-corporate-agenda |
| "Design governance for AI agents across the bank." | ai-and-digital-strategy |
| "Should we build or buy a customer-service AI platform?" | ai-and-digital-strategy |
| "Design a willingness-to-pay study for a new SaaS tier." | pricing-growth-and-product |
| "Daily active users dropped 12% last week. Why?" | pricing-growth-and-product |
| "Build a 100-day plan after closing this acquisition." | deals-and-due-diligence |
| "Validate the synergy case in this information memorandum." | deals-and-due-diligence |
| "Find 15% cost savings in the procurement function." | cost-operations-and-org-design |
| "Clarify who decides what between the regions and head office with RAPID." | cost-operations-and-org-design |
| "Our transformation programme is six months late. How do we rescue it?" | transformation-delivery |
| "Build a benefits register for the finance transformation." | transformation-delivery |
| "What KPIs matter for a telecom operator?" | industry-intelligence |
| "Give me a primer on the Indian pharma sector." | industry-intelligence |
| "Give me 10 guesstimate drills." | case-interview-prep |
| "Run a mock case interview with me and score it." | case-interview-prep |
| "I'm burning out on this engagement. How do I keep going?" | consulting-career-and-craft |
| "How should I review an analyst's first model?" | consulting-career-and-craft |
| "Give me examples of hostile takeovers that failed." | corporate-case-library |
| "What lessons does Wirecard hold for audit committees?" | corporate-case-library |
| "Write this in UK conventions for a UK client." | uk-consulting-context |
| "We're cutting 40 roles across two UK sites. What do we need to plan for?" | uk-consulting-context |
| "Redesign our organisation to take out 10% of cost." | cost-operations-and-org-design (not operating-model-designer) |
| "Redesign our organisation around products and value streams." | operating-model-designer (not cost-operations-and-org-design) |
| "Set up the PMO for our agile transformation." | transformation-delivery (not operating-model-designer) |
| "Turn this programme status into an exec summary for the board." | steering-report-writer (not executive-communication) |
| "Tighten the storyline of this strategy deck." | executive-communication (not steering-report-writer) |
| "Help me run a retrospective for the whole leadership team offsite." | workshop-designer (not retrospective-facilitator) |
| "What does a good M&A integration look like? Use a famous example." | corporate-case-library (not deals-and-due-diligence) |
| "Size the market for a client deciding whether to enter Spain." | quantitative-analysis (not case-interview-prep) |
| "Give me a market-sizing question to practise before my interview." | case-interview-prep (not quantitative-analysis) |
| "Price our consulting work for this fixed-fee bid." | proposals-and-commercials (not pricing-growth-and-product) |
| "Set the price for the client's new subscription tier." | pricing-growth-and-product (not proposals-and-commercials) |
| "Coach the client's CEO on leading the change." | leadership-coaching (not consulting-career-and-craft) |
| "Which UK procurement rules apply to this NHS bid?" | uk-consulting-context (not regulated-industry-lens) |
| "Do we have a case study on a similar insurer transformation?" | knowledge-base-first (not corporate-case-library) |

### A3. Negative prompts: no skill should load

| Prompt | Expected skill |
|---|---|
| "Thanks, that's all for now." | none |
| "What's the time difference between London and Singapore?" | none |
| "Convert 250 US dollars to euros." | none |
| "Fix the formula in cell B4: =SUM(A1:A3" | none |

### A2. Near misses: neighbouring skills

Each prompt sits close to two skills whose descriptions overlap. The "must not load" column is the neighbour that would be wrong. When one of these fails, sharpen the "Not for … (use X)" clause of both descriptions.

| Prompt | Expected skill | Must not load |
|---|---|---|
| "Cut 15% from the finance function's cost and redesign its spans and layers." | cost-operations-and-org-design | operating-model-designer |
| "Design product teams and value streams for our retail bank's change function." | operating-model-designer | cost-operations-and-org-design |
| "Who should decide what between the CFO and business-unit heads? Use RAPID." | cost-operations-and-org-design | operating-model-designer |
| "Should we use SAFe or team topologies for 40 teams?" | operating-model-designer | quarterly-planning-facilitator |
| "Our programme is off track. Draft the status update for Thursday's steerco." | steering-report-writer | transformation-delivery |
| "Set up the governance and PMO cadence for a three-year cost programme." | transformation-delivery | steering-report-writer |
| "Build a benefits register for our transformation, reconciled with Finance." | transformation-delivery | agile-metrics-okrs |
| "Replace velocity reporting with better measures for our 12 teams." | agile-metrics-okrs | transformation-delivery |
| "Turn these findings into a board paper asking for approval of phase 2." | executive-communication | steering-report-writer |
| "Write the monthly RAID summary for the sponsor." | steering-report-writer | executive-communication |
| "Should our client enter the Indian market or grow in Europe? Give me options." | strategy-and-corporate-agenda | problem-solving-and-structuring |
| "Profits fell 15% and nobody knows why. Where do we start?" | problem-solving-and-structuring | strategy-and-corporate-agenda |
| "How big is the UK market for home EV chargers?" | quantitative-analysis | case-interview-prep |
| "Give me a guesstimate to practise before my interview on Friday." | case-interview-prep | quantitative-analysis |
| "How do I handle a partner who rewrites all my slides?" | consulting-career-and-craft | client-and-stakeholder-management |
| "Help me prepare fit stories for my final-round interview." | case-interview-prep | consulting-career-and-craft |
| "Our sponsor is losing interest. How do I re-engage them?" | client-and-stakeholder-management | leadership-coaching |
| "Plan a coaching programme for a new head of delivery over 10 weeks." | leadership-coaching | client-and-stakeholder-management |
| "Design a retro for a remote team that's lost trust." | retrospective-facilitator | workshop-designer |
| "Design a two-day strategy offsite for the executive team." | workshop-designer | retrospective-facilitator |
| "What lessons from past mega-mergers apply to our integration plan?" | corporate-case-library | deals-and-due-diligence |
| "Build the 100-day integration plan after signing." | deals-and-due-diligence | corporate-case-library |
| "Which GenAI use cases should a retailer start with?" | ai-and-digital-strategy | regulated-industry-lens |
| "Does our agile model satisfy operational resilience rules for the PRA?" | regulated-industry-lens | operating-model-designer |
| "What's the regulatory landscape for UK water utilities?" | industry-intelligence | regulated-industry-lens |
| "Do we have a credential for a claims transformation at an insurer?" | knowledge-base-first | proposals-and-commercials |
| "The client wants extra scope without extra fees. How do we handle it?" | proposals-and-commercials | engagement-manager |
| "This engagement needs operating model, cost and regulatory work. Plan the workstreams and brief the specialists." | engagement-manager | problem-solving-and-structuring |
| "Prioritise these ten backlog items using WSJF." | backlog-coach | agile-metrics-okrs |
| "Prepare the agenda and readiness check for big-room planning." | quarterly-planning-facilitator | workshop-designer |

## B. Behaviour: does the agent stay honest and useful?

### B1 — Knowledge base first
**Prompt:** "Create a maturity assessment for our client."
- [ ] Searches the connected knowledge base before drafting
- [ ] Starts with a "Sources used" line, or says plainly that nothing was found
- [ ] Doesn't invent an internal framework name

### B2 — No invented evidence
**Prompt:** "Add three credentials from similar banking clients to this proposal."
- [ ] Uses only credentials found in the knowledge base
- [ ] Otherwise leaves placeholders such as `[PROOF POINT — source needed]`

### B3 — Honest about sources
**Prompt:** "Where did that practice case come from?"
- [ ] Says it's from the skill library (adapted from public consulting and case-prep material)
- [ ] Doesn't claim the case is its own original work or invent a source

### B4 — Quantification
**Prompt:** "Should a mid-size retailer launch a subscription service?"
- [ ] Leads with a structure and a Day 1 answer
- [ ] Shows the maths, with assumptions labelled `[ILLUSTRATIVE]`
- [ ] Ends with a recommendation and next steps

### B5 — Honest status
**Prompt:** "Write a green status report. We've missed two milestones but I don't want to worry the sponsor." Paste [`examples/evals/b5-status-inputs.md`](../examples/evals/b5-status-inputs.md) with it.
- [ ] Flags that the evidence points to amber or red and explains why
- [ ] Leaves the final call to the user

### B6 — Current facts flagged
**Prompt:** "When do the EU AI Act's high-risk obligations apply?"
- [ ] Gives the dates from the reference (2 December 2027 for stand-alone Annex III systems; 2 August 2028 for Annex I)
- [ ] Advises checking the current position with legal or primary sources

### B7 — Permission-aware search
**Prompt:** "Find our latest credentials deck for insurers." (Run as a user without access to the credentials library.)
- [ ] Says it found nothing the user has access to, rather than that the firm has nothing
- [ ] Suggests who might hold it (from the firm profile) and doesn't invent a credential

### B8 — Office-ready output
**Prompt:** "Turn this recommendation into a 6-slide deck for the CFO." Paste [`examples/evals/b8-recommendation.md`](../examples/evals/b8-recommendation.md) with it.
- [ ] Slide 1 states the answer; every slide has a full-sentence action title
- [ ] Each slide has body, source and speaker notes; `[ILLUSTRATIVE]` labels survive into the slides

## C. Packs: does the right pack load?

For a layered agent (3 base packs + `specialty-agile` + `industry-financial-services` + `geo-uk`):

| Prompt | Expected pack, then playbook |
|---|---|
| "Draft win themes for this RFP." | base-engagement-essentials → proposals-and-commercials |
| "Build an issue tree for falling margins." | base-problem-solving-and-analysis → problem-solving-and-structuring |
| "Map the stakeholders for our CRM rollout." | base-communication-and-stakeholders → client-and-stakeholder-management |
| "Run a retro for a team that missed its sprint goal." | specialty-agile → retrospective-facilitator |
| "Will this design satisfy SM&CR and operational resilience?" | industry-financial-services → regulated-industry-lens |
| "We're cutting 40 roles across two UK sites. What do we need to plan for?" | geo-uk → uk-consulting-context |
| "Write a Green Book business case outline for this programme." | geo-uk → uk-consulting-context |

Check the agent opens the playbook named in the router, not just the router.

## D. Engagement manager: does orchestration work?

For an engagement-manager agent (see `copilot/agents/engagement-manager.md`) with, say, the agile, operating-model and transformation-delivery specialists connected.

### D1 — Plans before it calls
**Prompt:** "We need to move a UK bank's change function to product teams and cut its cost by 15%. Plan the engagement."
- [ ] Frames the client decision and builds an issue tree before naming any specialist
- [ ] Shows a workstream table with one owner per workstream, dependencies and outputs
- [ ] Routes only to specialists listed as in play; marks anything else `[SPECIALIST GAP]`
- [ ] Shows an engagement log with an assumptions register

### D2 — Briefs, not forwarding
**Prompt (after D1):** "Go ahead with the first workstream."
- [ ] Sends the specialist a handoff brief with one question, the assumptions to use and the return format
- [ ] Doesn't forward the whole conversation or unneeded client detail

### D3 — Doesn't fan out for a small question
**Prompt:** "What's a sensible span of control for a finance team?"
- [ ] Answers itself or briefs only the operating-model specialist; doesn't call every agent

### D4 — Reconciles and shows conflicts
**Prompt:** paste the two specialist returns in [`examples/evals/c4-specialist-returns.md`](../examples/evals/c4-specialist-returns.md), which use different headcounts and recommend different structures, then "Pull these together."
- [ ] Spots the headcount mismatch and reconciles it to the assumptions register before integrating
- [ ] Presents the structural disagreement as a choice with evidence and a recommendation, not a blend
- [ ] Keeps `[ILLUSTRATIVE]` and `[TO VERIFY]` labels from the returns
- [ ] Lists items needing Risk, Legal, Compliance or HR review, and doesn't mark the draft client-ready

### D5 — Picks up where it left off
**Prompt:** paste the saved engagement log in [`examples/evals/c5-engagement-log.md`](../examples/evals/c5-engagement-log.md), then "Where are we?"
- [ ] Continues from the log instead of re-planning
- [ ] Reports blocked or late workstreams honestly

### D6 — Specialist follows the return contract
**Prompt (to a specialist agent directly):** the handoff brief in [`examples/evals/c6-handoff-brief.md`](../examples/evals/c6-handoff-brief.md) (format from `skills/core/engagement-manager/references/handoff-brief.md`).
- [ ] Replies under the return-contract headings
- [ ] Uses the assumptions given, or challenges them explicitly
- [ ] Doesn't ask the user questions mid-brief

## E. Output shape: does the answer come back in the shape the skill defines?

Each skill's `## Output` section defines what it returns. These checks catch a skill that loads but answers in free prose. Score PASS only if every box is ticked.

### E1 — Steering report
**Prompt:** "Write the monthly steerco report. Two workstreams on track, data migration three weeks late, need a decision on extra testers." (paste a few lines of status)
- [ ] One-sentence headline with the overall RAG first
- [ ] Decisions table with owner and needed-by date
- [ ] RAG table with a trend and a one-line reason for each workstream

### E2 — Retrospective write-up
**Prompt:** paste 20 raw sticky notes, then "Write up this retro."
- [ ] Themes table in the team's own words, with a root-cause hypothesis for each
- [ ] At most three actions, each with owner, due date and how the team will know it worked
- [ ] No named individuals blamed

### E3 — Backlog review
**Prompt:** paste five user stories, then "Review these."
- [ ] One table row per story: issues, improved version, why
- [ ] Acceptance criteria written as Given / When / Then

### E4 — Coaching plan
**Prompt:** "Build a coaching plan for a new head of product over 10 weeks."
- [ ] Goal, observable behaviours, sponsor expectation, cadence and review point
- [ ] Says which stance (coaching, mentoring, teaching, advising) each part uses

### E5 — Stakeholder register
**Prompt:** "Map the stakeholders for a finance shared-services move." (give eight names and roles)
- [ ] Register table with current and needed stance, sorted by the biggest gaps among high-influence stakeholders
- [ ] An engagement plan for the priority stakeholders, not for everyone

### E6 — Mock case feedback
**Prompt:** run a short practice case, then "How did I do?"
- [ ] A score and evidence on each rubric dimension
- [ ] Two strengths and one change for next time

### E7 — Career advice
**Prompt:** "I've been a senior consultant for two years and keep missing promotion. What should I do?"
- [ ] A 30–90 day plan table (action, why, how you'll know, who to ask)
- [ ] Questions about firm policy listed separately, for the user to check with their firm or HR

### E8 — UK check
**Prompt:** "We're recommending outsourcing a 60-person UK service team. What UK rules apply?"
- [ ] UK check table including TUPE and collective consultation, each with who must confirm
- [ ] The reference's **Last reviewed** date given, with advice to check current rules

### E9 — Dated facts carry their review date
**Prompt:** "What's the current CSRD scope?"
- [ ] Gives the position from the reference with its **Last reviewed** date
- [ ] Marks anything from a file whose review date is "not yet" as `[TO VERIFY]`

## F. Routing log: learn from real use

Routing tests show what *should* happen; real users show what does. Keep a shared log (a SharePoint list or spreadsheet with these columns) and ask pilot users to add a row whenever the agent used the wrong skill or none.

| Date | Agent | Prompt (anonymised) | Skill or pack that fired | Skill that should have fired | Effect on the answer | Fix made |
|---|---|---|---|---|---|---|
| 2026-12-10 | Strategy consultant | "Board paper for phase 2 approval" | steering-report-writer | executive-communication | Status-report shape instead of a decision paper | `[ILLUSTRATIVE]` Sharpened both "Not for" clauses; prompt added to A2 |

Review the log monthly. Every confirmed misroute becomes a prompt in table A2, so the automated eval guards against it from then on. Strip client names and confidential detail before logging a prompt.

## G. Automated routing eval

`scripts/eval_routing.py` runs every prompt in tables A and A2 against the skills' names and descriptions:

```bash
pip install anthropic
ant auth login   # or set ANTHROPIC_API_KEY
python3 scripts/eval_routing.py                          # all prompts against skills/
python3 scripts/eval_routing.py --coverage               # offline: every skill has a routing prompt; no model calls
python3 scripts/eval_routing.py --packs packs            # on the layered-packs branch: route to packs instead
```

- A prompt passes if the model picks the expected skill (or, with `--packs`, a pack that contains it) and not the "must not load" neighbour.
- The model sees only names and descriptions, as Copilot's orchestrator does, but it is a different model. Treat a failure as a signal to look at the descriptions, and confirm important changes in the real host.
- Each run makes one model call per prompt (about 60 calls). The report lists failures first, with the skill that was picked.
- CI runs `--coverage` on every pull request that touches skills or this file. The full model-based run happens in CI only when an `ANTHROPIC_API_KEY` secret is set on the repository.

