# Bundled reference files from the case-interview-prep skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: case-bank-unconventional.md | Unconventional prompts (U1–U8: talent, no-capex operations, AI business cases, location matrices, subscription break-even) and social-sector cases |
| Source file: case-cracking-drills.md | Reflex drills: case maths, exhibit reading, 90-second structures, error hunt (D1–D16), decomposition and reconciliation (E1–E6) |

---

# Source file: case-bank-unconventional.md

# Case Bank — Unconventional Cases (People, Operations, Technology, Social)

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

A drill bank for the cases that do **not** fit a profitability, market-entry, pricing or M&A template: hiring and attrition, plant capacity with every obvious lever banned, IT integration of an acquired site, digitisation on a fixed budget, an AI service business case, location choice, a subscription break-even, and public or social outcomes. Same compact format as `case-bank-worked.md` (**Setup / Structure / Spine / Aha / Trap**), plus an **Error fixed** callout wherever a common calculation or logic slip needs correcting, and a **Pairs with** line pointing to the deeper reference.

## What makes a case "unconventional", and why candidates fail it

An unconventional case is one where the question is about an **outcome other than profit** (joiners, uptime, retention, girls in school) or where the client **rules out the standard levers** ("no capex, no automation, no extra headcount"). Candidates fail these cases for three predictable reasons:

1. **No framework to lean on.** With no memorised tree to fall back on, they produce an unranked list of ideas ("hackathons, better pay, faster interviews...") with no numbers attached.
2. **They never define the outcome metric.** "Improve retention" stays vague, so the gap cannot be sized and the levers cannot be ranked.
3. **They quote a gross number as the answer.** Savings before bot costs, capacity before the bottleneck, beneficiaries before the counterfactual.

## The universal move (use it on every drill below)

1. **Define the outcome metric** precisely: numerator, denominator, period, segment (e.g., annualised leavers ÷ average headcount, L1–L2 engineers only).
2. **Build the funnel or flow** that produces the outcome (applicants → offers → joins; planned hours → running hours → good batches; queries → handled → contained → capacity released; Grade 5 → Grade 6 transition).
3. **Quantify the gap** at each stage against a benchmark or the client's own history, and find the stage where most of the loss sits.
4. **Prioritise levers** by value per rupee (or per bottleneck hour, or per additional outcome), not by how interesting they sound.
5. **Name the guardrails**: the metric that must not get worse while you push the main one (hire quality, safety, wrong-answer rate, learning levels).

| Case family | Outcome metric | Flow to build | Guardrail |
|---|---|---|---|
| Hiring conversion | Joiners per offer; days from offer to join | Applicants → interviews → offers → accepts → joins | 90-day retention, first-year performance of hires |
| Attrition | Annualised leavers ÷ average headcount, by level | Hire → tenure cohort → exit (by reason) | Cost per leaver vs cost of the fix |
| No-capex capacity | Good output per year at the bottleneck | Planned hours × A × P × Q ÷ ideal cycle | Safety, product quality |
| Acquired-site IT/OT | Day-1 continuity; TSA exit date | Inventory → stabilise → secure → integrate | Downtime hours, cyber incidents |
| Digitisation on a budget | Annual benefit per rupee invested | Value pool → initiative → adoption | Adoption and usage KPIs |
| AI service channel | Net cost per resolved query | Queries → handled → contained → capacity released | Wrong-answer, complaint and repeat-contact rates |
| Location choice | Weighted score, robust to weight changes | Criteria → weights → scores → sensitivity | Attrition, ramp-up time, data risk |
| Subscription break-even | Starting subscribers needed | Base × net price × growth, less churn and running cost | Churn, acquisition cost |
| Social outcome | Additional outcomes per rupee | Cohort flow → transition points → counterfactual | Equity across groups, learning levels |

**How to use as an interviewer/coach:** give only the setup. Reward the candidate who asks for the outcome metric and its baseline before structuring. Release the funnel numbers only when they ask for the right stage. Push for the number in the **Spine**, ask "so what?" after each figure, and coach the **Trap**. Score with the rubric in `case-facilitation-and-scoring.md`. All figures tagged **[ILLUSTRATIVE]** are for practice; swap in the client's data.

---

## Part A — People & Talent

### U1. Hiring funnel — offers made, joiners missing
**Setup.** A fast-growing technology company gets strong applications and good interview results for backend-developer roles, but hiring "conversion has declined": many candidates who receive offers never join. Facts released on request: pay is slightly below large tech firms and well-funded start-ups; five interview rounds with a 3–4 week cycle; 6–8 weeks from offer to joining; strong enterprise brand but low visibility among developers; candidates hold multiple offers.
**Structure.** First split "not joining" into its **two separate failures**: (1) **declines** (the candidate says no to the offer) and (2) **back-outs** (the candidate accepts, then does not turn up). Then walk the funnel stage by stage: sourcing → interview process → offer (pay, speed) → offer-to-join gap. Treat employer brand and candidate experience as **cross-cutting drivers** that act on several stages, not as a separate stage. Ask **what changed** when conversion started falling (a rival's pay reset, an added interview round, a longer notice period in the target talent pool).
**Spine.**
```
Funnel [ILLUSTRATIVE]: 1,000 applicants → 150 interviewed → 40 offers → 22 accepted → 16 joined
  Offer acceptance = 22 / 40 = 55%     (declines: 18 = 45% of offers)
  Join ratio       = 16 / 22 = 73%     (back-outs: 6 = 27% of accepts)
  Offer-to-join    = 16 / 40 = 40% ;  end-to-end = 16 / 1,000 = 1.6%
  Benchmark: offer acceptance >90%; target here 85% acceptance × 90% join = 76.5%

Scale to a plan of 200 joiners/yr:
  Offers needed now    = 200 / 0.40  = 500  → 1,875 interviewed (3.75 interviewed per offer)
  Offers at target     = 200 / 0.765 ≈ 261  → ~980 interviewed
  Interviewees saved   ≈ 895 × 10 engineer-hours (5 rounds × 2 panellists × 1 h) ≈ 8,950 h ≈ 5 FTE-years

Cost of vacancy [ILLUSTRATIVE]: CTC ₹24 lakh; value of a developer ≈ 2× CTC
  Per working day      = 2 × ₹24 lakh / 240 = ₹20,000
  Each back-out        ≈ 40 extra vacant working days = ₹8 lakh
  Back-outs now        = 500 × 55% − 200 = 75 → 75 × ₹8 lakh = ₹6.0 crore/yr
  Back-outs at target  = 261 × 85% − 200 ≈ 22 → ≈ ₹1.8 crore/yr  (≈ ₹4.2 crore/yr recovered)

Notice-period buy-out: pay 1 month (₹2 lakh) to cut the join gap by 30 days (~21 working days)
  Vacancy avoided = 21 × ₹20,000 = ₹4.2 lakh → 2.1× return before counting fewer back-outs
Speed: 5 rounds × ~4 working days each ≈ 4 weeks; 3 rounds in one interview day + a 48-hour decision ≈ 1 week
```
**Aha.** The two failures have **different causes and different fixes**. Slow decisions (a four-week cycle against rivals who decide in a week) and the pay gap drive **declines**; the long offer-to-join gap drives **back-outs** to counter-offers. So the priority fixes are speed of decision and a shorter, actively managed join gap (buy-outs, pre-joining engagement, a named buddy), with pay benchmarking for the roles where the gap is real. The leaky funnel also burns **about five engineers' worth of interview time a year**, which is a cost the business feels directly.
**Trap.** Assuming pay is the only lever; working without funnel numbers; cutting rounds from five to three **without protecting hire quality**. Merge rounds rather than delete assessment content, use structured scorecards, and track 90-day retention and first-year performance of hires before and after the change. Also: recommending fixes before collecting decline and back-out reasons (a short survey of every decliner).
**Error fixed:** reading 16 joiners ÷ 40 offers = 40% as the "offer acceptance rate" → acceptance is 22 ÷ 40 = 55% and the join ratio is 16 ÷ 22 = 73% (one blended number hides two failures that need different fixes).
**Pairs with:** `functional-deep-dives.md` (Talent Acquisition Diagnostics benchmarks), `case-bank-interview-classics.md` (#12 heavy attrition), `genai-enterprise-strategy.md` (AI-assisted scheduling to cut time-to-hire).

### U2. Remote-plant engineer attrition — the business case for fixing it
**Setup.** A B2B chemical manufacturer has had about 50% annual attrition among L1–L2 engineers (the two junior levels of a seven-level ladder) for three years; peers do not have the problem. L1–L2 staff work rotating shifts. The plant is ~35 km from a large western-Indian metro; the nearest residential area is ~20 km away. The company offers no transport or housing; some smaller nearby employers do, and some leavers join them. Other benefits are at industry norms.
**Structure.** Pin the metric first (annualised leavers ÷ average headcount, L1–L2 only). Then segment: **who** leaves (level, shift pattern, tenure, commute distance, hired-from location), **where to** (exit destinations), **why** (exit-interview Pareto). Test pull factors (rival amenities, pay), push factors (commute, shifts, manager, career path) and **what changed three years ago**. Close with a **business case**: cost of attrition vs cost of the fix.
**Spine.**
```
Headcount L1–L2 [ILLUSTRATIVE] = 120 ; attrition 50% → 60 leavers/yr ; peer benchmark 15% → 18
Excess leavers           = 42
Cost per leaver          ≈ 100% of a ₹7 lakh CTC = ₹7 lakh  (typical range 50–200% of salary:
                           recruiting + training + months of ramp-up + overtime cover)
Attrition cost           = 60 × ₹7 lakh = ₹4.2 crore/yr   (excess vs peers: 42 × ₹7 lakh = ₹2.94 crore/yr)

Fix [ILLUSTRATIVE]:
  Shuttle: 4 contracted buses × ₹1.5 lakh/month × 12       = ₹72 lakh/yr  (routes timed to all 3 shift changes)
  Housing: 60 leased rooms near the plant × ₹8,000/month × 12 = ₹57.6 lakh/yr
  Total                                                    = ₹1.30 crore/yr
Break-even: ₹1.296 crore / ₹7 lakh = 18.5 leavers avoided → attrition must fall from 50% to ~35%
If attrition falls to 25% (30 leavers): saving ₹2.1 crore − ₹1.3 crore = ~₹0.8 crore/yr net (1.6× the spend)
```
**Aha.** Attrition concentrated in **shift-working junior staff at a remote site**, while nearby employers offer transport, points to a **commute and amenity gap**: a cheap, fixable basic need, not a pay or career-path problem. The business case closes the argument: the fix only needs to cut attrition by about 15 points to pay for itself.
**Trap.** Assuming pay is the cause; accepting one hypothesis without exit-interview or attrition-by-distance data; recommending shuttles and housing without costing them against the attrition bill. Longer-term levers (hiring from local colleges and vocational institutes, shift-roster redesign, a satellite unit nearer the talent pool) should be ranked by the same cost-per-leaver-avoided logic.
**Error fixed:** "the plant is remote and has no transport, so that explains three years of high attrition" → a condition that has not changed cannot, on its own, explain a problem that started three years ago; find the trigger (a rival adding shuttles, a new rotating-shift roster, a closed hostel, a shift to hiring from the metro) and treat remoteness as the amplifier.
**Pairs with:** `functional-deep-dives.md` (Talent Retention & Engagement: attrition cost 50–200% of salary), `case-bank-interview-classics.md` (#12 heavy attrition), `industrial-manufacturing.md` (shift-based plant operations).

---

## Part B — Operations & Technology

### U3. No-capex debottleneck — more batches from the same plant (OEE)
**Setup.** A batch-process manufacturer is at full capacity and demand keeps rising. The client rules out a new plant, automation and extra headcount. How do you meet more demand with the existing assets?
**Structure.** Capacity = number of units of equipment × effective output per unit. With equipment fixed, work on output per unit, **at the bottleneck only**: find the step with the lowest good batches per year, then decompose its losses with **OEE = Availability × Performance × Quality**. Availability = running time ÷ planned time (breakdowns, unplanned stops). Performance = ideal cycle ÷ actual cycle (slow running, long cycles). Quality = good batches ÷ total batches (off-spec, rework). Then add **commercial levers** the constraints do not ban: product mix by contribution per bottleneck hour, toll manufacturing, building stock in the low season, a shorter annual shutdown.
**Spine.**
```
Bottleneck = the reactor (every other step has ≥20% slack) [ILLUSTRATIVE]
  Planned time   = 8,760 h − 760 h annual shutdown = 8,000 h
  Availability   = 0.85  → running time 6,800 h
  Performance    = ideal 16 h ÷ actual 20 h cycle = 0.80
  Quality        = 0.95
  OEE            = 0.85 × 0.80 × 0.95 = 64.6%
  Good batches   = 6,800 h ÷ 20 h × 0.95 = 323      (check: 323 × 16 h ÷ 8,000 h = 64.6%)

Batches = available hours ÷ cycle time; output uplift = new OEE ÷ old OEE − 1
Levers:
  Cycle 20 → 17.8 h: SMED on inter-batch cleaning (3.0 → 1.5 h: pre-staged kits, parallel tasks)
                     + preheated feed (heat-up −0.7 h)          → P ≈ 16/17.8 = 0.90 → +12.4%
  Availability 0.85 → 0.90 (preventive maintenance on pumps/agitator)  → +5.9%
  Quality 0.95 → 0.97 (tighter charging tolerances, error-proofing)    → +2.1%
  Combined OEE = 0.90 × 0.90 × 0.97 = 78.5% → 78.5 / 64.6 − 1 = +21.5%
  Good batches = 8,000 × 0.90 ÷ 17.8 × 0.97 ≈ 392 → +69 batches/yr
Value: 69 batches × 10 t × ₹40,000 contribution/t ≈ ₹2.8 crore/yr, with no capex

Mix at the bottleneck: SKU X (10 t, 20 h, ₹40,000/t) = ₹20,000 per reactor-hour
                       SKU Y (10 t, 30 h, ₹50,000/t) = ₹16,700 per reactor-hour → favour X
```
**Aha.** With capex, automation and headcount all blocked, the only source of capacity is **lost time at the binding constraint**. In batch plants the reaction time is usually fixed by chemistry, so attack the **non-reaction time** (charging, heat-up, discharge, cleaning, waiting) and unplanned stops at the bottleneck. An hour saved at any other step adds nothing. Rank products by **contribution per bottleneck hour**, not per tonne.
**Trap.** Improving steps that are not the bottleneck; muddling the OEE components (batch cycle time is a **performance** loss under this convention; error-proofing is a **quality** lever); counting the same lost hour twice (decide once whether inter-batch cleaning sits inside the cycle or in downtime); listing automation or extra manpower when the prompt excluded them; forgetting that "no extra manpower" still allows roster changes and a shorter shutdown.
**Error fixed:** "cutting the cycle 20% (20 → 16 h) lifts output 20%" → output scales with 1 ÷ cycle time, so 6,800 h ÷ 16 h = 425 vs 340 batches, **+25%**; likewise, raising Performance from 80% to 90% is +12.5% output, not +10% (0.90 ÷ 0.80 − 1).
**Pairs with:** `industrial-manufacturing.md` (OEE, SMED, Theory of Constraints, TPM), `practice-cases-quantified.md` (Case 6, capacity expansion), `quantitative-toolkit.md` (sensitivity).

### U4. Acquired-plant IT/OT integration
**Setup.** A food-and-beverage manufacturer is buying a single manufacturing plant from another company. From an IT perspective, how do you make the acquisition smooth?
**Structure.** Two cuts, used together. **Timing:** pre-close (diligence and Day-1 plan) → Day 1 → Day 100 → Year 1. **Layer:** office **IT** (ERP, email, identity, network, finance) vs plant-floor **OT** (PLCs, SCADA, MES, historians, quality/lab systems, lot traceability). Sequence the work as **stabilise → secure → integrate**.
- *Pre-close:* inventory every system with a retain / migrate / retire decision; confirm which services the seller will keep providing under a **transition services agreement (TSA)**, at what price and with what exit criteria; run a cyber assessment (patch levels, remote-access vendors, flat networks); find out whether the plant has its own IT staff at all.
- *Day 1:* the plant runs, people can log in, orders and invoices flow, and **recall and traceability work** (a food-safety must).
- *Day 100:* segment the plant network from corporate IT before connecting them; single sign-on; plan the ERP/MES cutover.
- *Year 1:* cut over in a planned shutdown with a parallel run; exit the TSA; retire duplicate applications; settle people decisions.
**Spine.**
```
Downtime is the dominant risk [ILLUSTRATIVE]:
  Plant revenue ₹600 crore/yr over 8,000 h = ₹7.5 lakh/h ; contribution 30% = ₹2.25 lakh/h
  A botched 72-h cutover = 72 × ₹2.25 lakh = ₹1.62 crore contribution lost (plus spoiled stock)
TSA dependency:
  Seller runs ERP + network at ₹40 lakh/month → 12 months = ₹4.8 crore
  Exit 3 months early saves ₹1.2 crore; a 6-month extension at a 20% step-up costs ₹2.88 crore
People (redundancy math):
  Site IT staff 18 = 8 plant-floor OT (site-specific, keep) + 10 office IT
  Office IT after consolidation: 4 → 6 roles redundant
  Run-rate saving 6 × ₹12 lakh = ₹72 lakh/yr ; one-time severance 6 × ₹6 lakh = ₹36 lakh → payback 6 months
Licences: 5 duplicated applications × ₹20 lakh = ₹1 crore/yr
Perspective: one 72-h outage (₹1.62 crore) wipes out 2.25 years of the IT headcount saving
```
**Aha.** For a single-plant purchase, the critical path is **keeping the line running and traceable on Day 1**, not merging IT teams. The value sits in avoided downtime, an early TSA exit and retired licences; the IT headcount saving is small, and the plant-floor OT engineers are **not** redundant, because their knowledge of that site's control systems is what keeps it running.
**Trap.** A generic IT checklist with no sequencing, budget or Day-1 priorities; connecting the acquired plant network straight to corporate IT on Day 1 (a flat network lets ransomware jump between them); assuming the plant comes with its own IT team; cutting local OT staff to hit a synergy number; benchmarking "software performance against competitors", which is not an integration test.
**Error fixed:** booking the ₹72 lakh/yr redundancy saving as the year-1 benefit → net of ₹36 lakh one-time severance, year-1 benefit is at most ₹36 lakh, and only if exits happen on Day 1 (in practice they follow the TSA exit, so less).
**Pairs with:** `post-merger-integration.md` (IT Integration; Day 1 Readiness; Carve-Outs and Transition Services Agreements), `industrial-manufacturing.md` (SCADA, MES, and ERP Integration), `functional-deep-dives.md` (IT Strategy & Transformation).

### U5. Outbound logistics and field-sales digitisation on a fixed budget
**Setup.** An Indian generics manufacturer (OTC products plus prescription drugs in cardiology, neurology and anti-infectives; SKUs priced ₹50–500; exports to South-East Asia and Africa) has automated its plants, but distribution and field sales still run on paper. It will spend about ₹30 crore (~1% of annual revenue) over 24 months on digitising **outbound logistics** and **sales & marketing**. Where should the money go?
**Structure.** Scope to the two functions asked (leave inbound logistics and manufacturing out). Build **value pools** first, then match initiatives to them, then rank by **annual benefit per rupee**, with mandatory compliance funded first.
- *Outbound logistics:* secondary-sales and inventory visibility at distributors and chemists, first-expiry-first-out allocation, near-expiry liquidation, returns processing, track-and-trace/serialised packs (verify current export-market and domestic rules at time of use).
- *Field sales:* sales-force automation for medical representatives: call planning and routing, visit logging, doctor segmentation, prescription-trend analytics.
- *Order-to-cash:* distributor ordering, e-invoicing, collections.
**Spine.**
```
Implied revenue = ₹30 crore / 1% = ₹3,000 crore
Value pools [ILLUSTRATIVE]:
  Expiry + returns write-offs 3% of sales = ₹90 crore/yr ; −1 point = ₹30 crore/yr
  Reps: 2,000 ; prescription sales 70% = ₹2,100 crore → ₹8.75 lakh per rep per month
        SFA lifts prescription sales 3% = ₹63 crore × 40% contribution = ₹25.2 crore/yr
  Order-to-cash: DSO −5 days = ₹3,000 crore / 365 × 5 ≈ ₹41 crore one-time cash release
        → recurring value = carrying cost at 10% ≈ ₹4.1 crore/yr
Budget split (₹ crore): track-and-trace compliance 3 | expiry/returns visibility 10 | SFA 12 | order-to-cash 5 = 30
Benefit per rupee per year: expiry 30/10 = 3.0 | SFA 25.2/12 = 2.1 | order-to-cash 4.1/5 = 0.8 (plus the cash)
Risk-adjusted at 50% realisation: 15 + 12.6 + 2.05 ≈ ₹29.7 crore/yr → ~1-year payback once adopted
Adoption KPIs: % of distributors reporting secondary sales weekly; rep app daily-active %; calls/day; near-expiry stock %
```
**Aha.** With a fixed budget, pick initiatives by **payback**, not by novelty. Cutting expiry and returns by one point of sales is worth about ₹30 crore a year, which alone repays the entire budget; rep productivity is the second pool. Both depend on **adoption** by distributors and reps, so change management belongs inside the budget, not after it.
**Trap.** Listing digital tools with no value case, budget split or phasing; proposing a B2C online-pharmacy channel without flagging **channel conflict** with distributors and chemists and an unsettled regulatory position; a manufacturer-run telemedicine service (conflict-of-interest and drug-promotion concerns); calling hospital supply a "hotel-restaurant-café-style" channel when it is **institutional or tender sales**; over-weighting cold chain for a mostly-tablet portfolio; confusing sales-force automation with demand planning.
**Error fixed:** adding the ₹41 crore DSO release to the annual savings → it is a **one-time** cash release (a stock); the recurring P&L benefit is only its carrying cost, about ₹4 crore a year (a flow).
**Pairs with:** `sales-force-effectiveness.md` (coverage, workload sizing), `functional-deep-dives.md` (Supply Chain Transformation Levers), `problem-playbooks.md` (§7 Digital Transformation), `healthcare-life-sciences.md`.

### U6. AI customer-service chatbot — net savings, not gross
**Setup.** A large retail bank will launch an AI chatbot for balance enquiries, transaction support, loan information and card issues. Goals: better customer experience, lower service cost, more digital engagement. What are the risks, what should be measured, and what will it save? Data on request: 1 million queries a month; ₹50 to service a call; the bot is expected to handle 40%.
**Structure.** Pin the primary objective first (cost, experience or engagement; each changes the success metric). Then three blocks: **(1) risks, prioritised** by likelihood × severity; **(2) a metric tree** (customer experience: CSAT, NPS, resolution, response time; operations: contained share, cost per resolved query, call volume, handle time; AI quality: intent accuracy, wrong-answer rate, escalation and completion rates); **(3) a net business case** with an adoption ramp.
**Spine.**
```
Gross (the tempting answer): 1M × 40% × ₹50 = ₹2 crore/month (₹20M) → ₹24 crore/yr (₹240M)

Net [ILLUSTRATIVE]:
  Handled 400K/month ; truly contained (no human contact within 7 days) 75% = 300K ; escalated 100K
  Saving per contained query = ₹50 human − ₹5 bot = ₹45 → 300K × ₹45 = ₹1.35 crore
  Escalated queries still incur the bot cost: 100K × ₹5 = −₹5 lakh
  Fixed platform (licences, cloud, model/content-ops team) = −₹30 lakh/month
  Net run-rate = ₹1.35 crore − ₹0.05 crore − ₹0.30 crore = ₹1.0 crore/month ≈ ₹12 crore/yr (half of gross)
  Per handled query: net = 1M × h × (0.75 × ₹45 − 0.25 × ₹5) − ₹30 lakh = 1M × h × ₹32.5 − ₹30 lakh
  Break-even handled share = ₹30 lakh / ₹3.25 crore ≈ 9%

Is it cash? ₹50 = 5-min handle time × (₹65,000/month agent cost ÷ 120 productive h) + ~₹5 telephony
  300K × 5 min = 25,000 h/month ≈ 208 agent FTE → savings are real only if ~208 FTE are released
  (attrition without backfill, fewer outsourced seats)

Ramp: handled 10% (months 1–3) → 25% (4–6) → 40% (7–12)
  Monthly net ≈ ₹2.5 lakh → ₹51 lakh → ₹1.0 crore ; year 1 ≈ ₹7.6 crore
  After a ₹5 crore build: year-1 net ≈ ₹2.6 crore ; payback in month 10

Risk heat map (likelihood × severity, 1–5):
  Wrong-but-confident answer on fees, rates, eligibility (hallucination)  4 × 4 = 16
  Prompt injection / jailbreak (bot leaks data or takes an action)         3 × 4 = 12
  Customer trapped, poor handoff to a human                                4 × 3 = 12
  Account data shown to the wrong person (weak authentication)             2 × 5 = 10
  Regulatory: mis-selling, unfair treatment, data residency, outsourcing   2 × 5 = 10
  Legacy integration (stale balances)                                      3 × 3 =  9
  Model drift, vendor lock-in                                              3 × 2 =  6
```
**Aha.** "Handled × cost per call" overstates the value. Real savings = **contained** queries × (human cost − bot cost) − fixed platform cost, and they turn into cash **only if agent capacity is actually released**. Launch in phases: informational intents first, answers grounded only in approved content, step-up authentication before any account-specific answer, no actions without authorisation, and a "talk to a human" route that always works and passes on the conversation.
**Trap.** Counting every bot-touched query as a saving; ignoring escalations, repeat contacts and the semi-fixed contact-centre cost; pricing every query as a voice call when some already arrive by cheaper digital channels; an unranked risk list that omits hallucination and prompt injection. **Guardrail metrics:** repeat-contact rate within 7 days, audited wrong-answer rate on regulated intents, complaints per 10,000 chats, bot vs human CSAT, and zero tolerance for authentication failures. North-star: cost per **resolved** query at equal or better CSAT.
**Error fixed:** "₹24 crore a year saved" (1M × 40% × ₹50 × 12) → that is gross; net of 75% containment, a ₹5 bot cost per query and ₹30 lakh a month of fixed cost, run-rate is ~₹12 crore a year, and year 1 is ~₹7.6 crore before the build cost because adoption ramps (gross counts every touched query as a fully avoided call).
**Pairs with:** `genai-enterprise-strategy.md` (ROI Modeling and Cost Structures; Governance and Risk Architecture; contact-centre benchmarks of 20–35% Tier-1 deflection).

---

## Part C — Location & Business-Model Math

### U7. Offshore delivery-centre location — weighted decision matrix
**Setup.** A multinational technology company will open a 500-person delivery centre (software development, technical support, analytics) and must choose among four hubs: **Hub A** (large South Asian engineering talent pool, lowest cost), **Hub B** (South-East Asian, strong English voice-support base), **Hub C** (Central European nearshore, EU data regime, close time zone to European clients), **Hub D** (emerging South-East Asian engineering base).
**Structure.** Four lenses: **operational feasibility** (talent depth and seniority, infrastructure, scalability, language and time-zone fit), **financial viability** (fully loaded cost, set-up cost, payback), **country risk** (macro and currency stability, attrition and wage inflation, competition for talent from existing capability centres) and **regulation** (foreign-ownership rules, incentives, data-protection and cross-border transfer rules). Turn them into a **weighted matrix**, fill it in, then **test how sensitive the winner is to the weights**. Also consider a tier-2 city inside the chosen country and a pilot before full scale.
**Spine.**
```
Is cost decisive? [ILLUSTRATIVE] Fully loaded cost per FTE, same role mix: onshore $120k | A $30k | C $60k
  Savings vs onshore: A 500 × $90k = $45M/yr ; C 500 × $60k = $30M/yr
  Set-up $5M → payback A ≈ 1.3 months, C = 2 months → every hub clears the bar; the A–C gap is $15M/yr

Weighted matrix (scores 1–5):
  Criterion (weight)              A   B   C   D
  Talent depth & quality (30%)    5   3   4   3
  Fully loaded cost (25%)         5   4   2   5
  Time-zone / language fit (15%)  3   4   5   2
  Country & attrition risk (15%)  3   3   4   3
  Regulation & data (15%)         3   3   5   3
  Weighted score                4.10 3.40 3.80 3.35   → A leads

Sensitivity:
  European-client weights (talent 25, cost 10, fit 25, risk 15, regulation 25):
    A 3.70 | B 3.35 | C 4.30 | D 2.95                  → C wins
  Break-even shift: moving 6 points from cost to time-zone fit (cost 19%, fit 21%) ties A and C at 3.98
```
**Aha.** When every option pays back its set-up cost within months, cost alone cannot pick the winner; **talent depth, attrition, time-zone fit and data risk** decide. And because a six-point change in the weights flips the answer, the weights **are** the recommendation: agree them with the client first. That is also why a two-hub footprint (A for scale, C for European nearshore work) is often the robust answer.
**Trap.** Ranking hubs on salary alone; proposing a decision matrix and never filling in weights and scores; using "lines of code per developer" as a quality proxy (use attrition, defect escape rate, on-time delivery and senior-talent depth instead); scoring incentives from memory, since tax-holiday schemes in several hubs have closed to new units and data-protection regimes keep changing, so verify both at time of use.
**Error fixed:** comparing an entry-level offshore salary ($10k) with an unspecified onshore "$60k+" (500 × $50k = $25M saving, 2.4-month payback) → compare **fully loaded cost for the same role mix** (salary, benefits, facilities, management overhead, attrition and transition cost); the like-for-unlike version misstates both the saving and the gap between hubs.
**Pairs with:** `case-bank-worked.md` (E5, weighted objectives), `quantitative-toolkit.md` (§6 sensitivity and scenario modelling), `case-types.md`.

### U8. Subscription break-even with a growing subscriber base
**Setup.** A renowned studio known for immersive role-playing games is building an open-world title on a single $15/month subscription tier. It wants critical acclaim and to recover its costs within three years. Development costs $150M and marketing $30M. Subscribers are expected to grow 20% a year. How many subscribers does it need at launch?
**Structure.** Define success on both axes (acclaim: review scores; commercial: cost recovered within 36 months of launch, so confirm when the clock starts). Build the revenue line: starting base × price × 12 × growth factor per year. Then extend the model the way a real business case would: **platform fee, running costs, churn, time value of money**. Close with the plan that makes the number reachable (a proven lead designer, a launch campaign with beta and creator partnerships, and a live-operations roadmap of monthly patches, quarterly events and annual expansions to hold churn down).
**Spine.**
```
Costs = $150M + $30M = $180M
Flat base:  $180M / 36 months = $5M/month ÷ $15 = 333,333 subscribers

Growing base (20%/yr, base held constant within each year):
  Revenue = S × 12 × $15 × (1 + 1.2 + 1.44) = S × 180 × 3.64 = S × 655.2
  S = $180M / 655.2 = 274,725 at launch (~18% below the flat requirement)
  Check: yr1 $49.45M + yr2 $59.34M + yr3 $71.21M = $180.0M
  General form: S = C / [12 × P × ((1+g)^n − 1)/g] ; ((1.2^3 − 1)/0.2 = 3.64)

Break-even is on contribution, not revenue [ILLUSTRATIVE]:
  30% platform fee → net $10.50        → S = $180M / (12 × 10.5 × 3.64) ≈ 392K
  Servers + support $2/sub/month       → net $8.50 → S ≈ 485K
  Live-ops team $10M/yr (+$30M costs)  → S = $210M / (12 × 8.5 × 3.64) ≈ 566K  (≈ 2× the naive answer)

Churn (5%/month) turns net growth into gross sign-ups:
  Year 1: replace 0.05 × 12 × 274,725 ≈ 164.8K lapsed + add 54.9K net = ~220K gross sign-ups
  → 4 gross sign-ups for every net subscriber added (each one carries an acquisition cost)
Time value (10%, year-end revenue): discount factor 1/1.1 + 1.2/1.21 + 1.44/1.331 = 2.98
  → S = $180M / (180 × 2.98) ≈ 335K (~22% higher)
```
**Aha.** Growth lets the studio start about 18% below the flat requirement, but the honest requirement is set by **contribution**: once the platform fee, running costs and a live-ops team are included, the launch base roughly doubles to ~570K, and churn means every net subscriber costs four sign-ups. Benchmark that number against comparable subscription titles before calling it feasible, and test alternatives (a box price plus subscription, or a platform-subscription deal).
**Trap.** Treating revenue as break-even; ignoring platform fees, running costs, churn and discounting; never asking when the three-year clock starts; tagging the case as manufacturing when it is a media/gaming business model.
**Error fixed:** "S × 654.72 = $180M, so S ≈ 274,725" → 12 × 15 × 3.64 = **655.2**, which gives S = 274,725 (dividing by 654.72 would give ~274,927; the multiplier and the answer must match).
**Pairs with:** `case-bank-worked.md` (B3 break-even, E3 success defined as acclaim plus break-even), `case-cracking-drills.md` (Part E, E6 geometric-series break-even), `quantitative-toolkit.md` (§2 unit economics).

---

## Part D — Social Sector & Public Outcomes

Social and public-sector cases (school dropout, road deaths, hospital crowding, scheme take-up) reward the same universal move, with three tools that differ from commercial cases.

**1. Logic model / theory of change.** Lay out inputs → activities → outputs → outcomes → impact, and **write down the assumptions** linking each step (e.g., "a bicycle removes the distance barrier" assumes distance, not household labour, is the binding reason). Outputs (bicycles delivered) are not outcomes (girls still enrolled in Grade 10).

**2. Cohort-flow math.** Follow 100 entrants through the system and find **where** they leak. Losses usually cluster at **transition points**, where a child must change school, travel further or pass a board exam.
```
Girls' cohort [ILLUSTRATIVE]: 100 enter Grade 1
  Survive to Grade 5          90.0   (loss 10.0)
  Transition 5 → 6 at 85%     76.5   (loss 13.5)
  Survive 6 → 8 at 95%        72.7   (loss  3.8)
  Transition 8 → 9 at 80%     58.1   (loss 14.5)
  Survive 9 → 10 at 90%       52.3   (loss  5.8)
Total loss 47.7; the two transitions account for 28.0 (~59%) → target the transitions first
```
Structure causes MECE: **supply** (a school at the next level within reach, teachers, girls' toilets), **demand** (household cost, household labour, early-marriage norms), **access and safety** (distance, transport, harassment), **learning** (foundational gaps that lead to exam failure and exit). Keep each cause in one branch; "distance" belongs to access, not also to supply.

**3. Cost per additional outcome (not per beneficiary).** Compare interventions on the outcomes they add **over the counterfactual**, and spread durable assets across the cohorts they serve.
```
Bicycles for Grade 9 entrants [ILLUSTRATIVE]: cohort 10,000; transition 80% → 86% = +600 girls
  Cost 8,600 × ₹4,000 = ₹3.44 crore → ₹57,333 per additional girl (93% of recipients would have enrolled anyway)
Girls' toilets in 50 schools: ₹2 lakh each = ₹1 crore; 2,000 girls per cohort; transition +5 pts = +100/yr
  One cohort: ₹1 lakh per additional girl
  Over a 10-year life with ₹10,000/school/yr upkeep: (₹1 crore + ₹50 lakh) / 1,000 = ₹15,000 per additional girl
```
The durable asset wins once it is spread over its life, even though it looks worse on a single cohort. Test either result before scaling with a pilot and a comparison group (randomised roll-out or difference-in-differences).

For a full worked dropout drill, see `references/case-interview-prep-part-9.md` (section "Source file: india-guesstimates-and-cases.md") (Drill Q, girls' school dropout). For programme design, evaluation methods and government delivery constraints, see `public-sector-government-defense.md` (from the industry-intelligence skill; in the **industry-cross-sector** pack) (Logic Model / Theory of Change; Program Evaluation).

---

## Coaching cross-reference
- **U1 hiring funnel, U2 attrition:** `functional-deep-dives.md` (Talent Acquisition Diagnostics; Talent Retention & Engagement) for benchmarks; `case-bank-interview-classics.md` #12 for a qualitative attrition exemplar. Coach the split between declines and back-outs, and the "what changed?" question.
- **U3 no-capex debottleneck:** `industrial-manufacturing.md` (OEE, SMED, Theory of Constraints, TPM); `practice-cases-quantified.md` Case 6 for the capex version of the same question.
- **U4 IT/OT integration:** `post-merger-integration.md` (IT Integration; Day 1 Readiness; TSAs); `industrial-manufacturing.md` (SCADA, MES, and ERP Integration).
- **U5 digitisation on a budget:** `functional-deep-dives.md` (Supply Chain Transformation Levers; IT Strategy); `sales-force-effectiveness.md`; `problem-playbooks.md` §7.
- **U6 AI chatbot:** `genai-enterprise-strategy.md` (ROI Modeling and Cost Structures; Governance and Risk Architecture; use-case benchmarks).
- **U7 location matrix, U8 subscription break-even:** `case-bank-worked.md` (E5, B3, E3); `quantitative-toolkit.md`; `case-cracking-drills.md` for the math habits (state the approach, then compute, then "so what").
- **Case-type framing:** `case-type-cheat-sheets.md` for the standard case cards these drills deliberately step outside; `case-types.md` for framework selection.
- **Running and scoring any drill here:** `case-facilitation-and-scoring.md` (rubric and common-mistakes catalogue). Watch especially for gross-vs-net answers, unranked lists, and a missing outcome metric.
- Tag any figure you add as **[ILLUSTRATIVE]**, show the math, keep stock and flow apart, and sanity-check magnitude before presenting.

---

# Source file: case-cracking-drills.md

# Case-Cracking Drills — Math, Exhibits & Structuring

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

The five reflexes that separate a clean case from a shaky one: **fast accurate math** (Part A), **reading an exhibit for the "so what" in seconds** (Part B), **structuring a novel prompt cold** (Part C), **catching a flawed number before it reaches the answer** (Part D), and **decomposing and reconciling a change** (Part E). This file is a drill ground for all five, in native, reusable form. Use it to *build reflexes* — not to memorise answers.

Pairs with: `guesstimation.md` and `guesstimates-and-frameworks-quantified.md` (market sizing), `quantitative-toolkit.md` (unit economics, price waterfall), `data-visualization.md` (building charts — the inverse skill), `case-bank-interview-classics.md` (full cases to apply these on), `case-facilitation-and-scoring.md` (how these are scored).

Parts D–E also pair with `guesstimate-drill-bank.md` (estimation error checklist), `synergy-modeling-validation.md` (turning revenue synergies into profit) and `india-sector-primers.md` (defining and dating market-size figures).

All numbers **[ILLUSTRATIVE]**.

---

## Part A — Case Math Drills

### The five habits that win the quant
1. **Structure before you compute.** Say the equation out loud first ("Profit = (price − unit cost) × volume, so I need three numbers…"). A clear approach with an arithmetic slip beats silent correct math — and usually the interviewer helps.
2. **Ask to round.** Confirm you can round, then do; rounding gets you an 80/20 answer fast. `223M × 21 ≈ 220M × 20 = 4,400M`.
3. **Accuracy over speed.** Written long division you trust beats mental math you don't. A wrong confident number costs more than ten extra seconds.
4. **Recover with poise.** Almost everyone slips once. Catch it, fix it calmly, move on — composure under a math error is itself being tested.
5. **Always end on the "so what."** A number is not an answer. "$40M of incremental profit — about 8% of today's total, enough to clear the hurdle" is the answer.

### Number-sense toolkit
- **Rounding + adjust.** Round to convenient figures, compute, then nudge. `1,030,850 / 33M ≈ 1/33 ≈ 3%`.
- **Distributive property.** Break a hard product into easy ones. `23 × 51 = (20×50) + (3×50) + 23 = 1,000 + 150 + 23 = 1,173`. And `3,756 / 33 = (3,300/33) + (456/33) = 100 + ~14 ≈ 114`.
- **Scientific notation** (kills zero-counting errors). `2,000 × 300 = (2×10³)(3×10²) = 6×10⁵ = 600,000`; `100,000,000 / 5,000 = (10×10⁷)/(5×10³) = 2×10⁴ = 20,000`.
- **Rule of 72** (doubling). Years to double ≈ 72 ÷ growth%. At 12% → 6 years; to double in 5 years needs 72/5 ≈ 14.4%.
- **Percentages via anchors.** 10% and 1% first, then combine. `17% of 450 = 45 + 45 − 4.5×... ` → easier: `10%=45, 5%=22.5, 2%=9 → 76.5`.
- **Growth over N years.** For small rates, ≈ `rate × N` as a first pass (5%/yr for 4y ≈ ~21% cumulative vs. exact 21.6%); flag that you've linear-approximated and can compound if it matters.
- **Fractions ↔ percentages** on sight: 1/3≈33%, 1/6≈17%, 1/8=12.5%, 1/7≈14%, 3/8≈37.5%.
- **Weighted average / blended margin.** `blended = w₁m₁ + w₂m₂`. Mix shifts move the blend even when each part is unchanged — a top trap.

### Drill set (structure the approach, then compute)
1. **Break-even.** Fixed cost $12M [ILL]; contribution/unit $30 on a $50 price. Units to break even? → `12,000,000 / 30 = 400,000 units`. So-what: at 500k current volume we clear it with ~20% headroom.
2. **Payback.** Build cost $90M [ILL]; annual free cash $12M. Simple payback? → `90/12 = 7.5 years`. So-what: fails a 5-year concession.
3. **Market size sanity.** Population 330M [ILL]; 40% are buyers; buy 2/yr at $6. Market? → `330M×0.4×2×$6 = $1.58B`. So-what: 5% share = ~$79M revenue.
4. **Margin bridge.** Revenue flat; volume −22% on one SKU while a 2-month plant outage (2/12 ≈ 17% capacity) hit. Is the drop supply or demand? → outage explains ~17 of 22 pts; it's mostly supply. So-what: fix the line, don't rebuild demand.
5. **Blended-margin trap.** 30 mature stores at 40% margin + 10 new at 15% during ramp. Blended? → `(30×40 + 10×15)/40 = (1,200+150)/40 = 33.75%`. So-what: a "−6pt" fall can be pure immature-store mix, not core erosion.
6. **ROI/hurdle.** Initiative costs $5M [ILL], returns $2M/yr for 5y. Simple ROI & payback? → payback 2.5y; 5-yr return $10M on $5M = 100% (ignoring discounting; flag NPV if stakes are high).

---

## Part B — Exhibit & Chart-Reading Drills

An exhibit lands mid-case. The skill is not describing it — it's **extracting the insight and tying it to the question** in ~20–30 seconds.

### The 6-step exhibit protocol
1. **Read the title and axes first.** Units, time frame, what's actually plotted. Half of exhibit mistakes are misread axes.
2. **State what the chart *shows*** in one sentence (the trend/comparison), before interpreting.
3. **Find the outlier / inflection / crossover** — the one feature the interviewer put there on purpose.
4. **Tie it to the case question** — "so this tells us…". An observation without a link to the objective scores nothing.
5. **Quantify the gap.** Don't say "much higher" — say "~2×, about $40M".
6. **State the implication / next step** — what you'd now test or recommend.

### Chart-type cheat sheet (what each is testing)
| Chart | Reads as | Watch for |
|---|---|---|
| **Bar / column** | Level comparison across categories | Truncated y-axis exaggerating gaps |
| **Line** | Trend over time | Inflection points, crossovers, changing slope |
| **Stacked bar** | Composition *and* total over groups | Mix shift hiding inside a flat total |
| **100% stacked / share** | Composition only (mix) | Share ≠ absolute — a rising share on a shrinking pie |
| **Waterfall** | Bridge from A to B via +/− drivers | Which one or two bars move the total (80/20) |
| **Clustered bar** | Two dimensions at once (e.g. segment × year) | Read *within* and *across* clusters |
| **Marimekko (Mekko)** | Segment size (width) × share/margin (height) | Big-width × high-height = the money box |
| **Scatter** | Correlation / positioning of many units | Clusters, the off-diagonal outliers |
| **Pie** | Composition, few slices | Hard to compare slices — convert to numbers |

### Drill set (say the insight, not the description)
1. **Line, crossover.** Our cost/unit and price/unit lines cross in year 3 [ILL]. Insight: we go contribution-negative in year 3 — the business breaks then, not gradually; fix must land before it.
2. **Waterfall, profit bridge.** Profit falls $100M→$70M [ILL] via bars: volume −5, price −20, cost −10, mix +5. Insight: **price** did ~⅔ of the damage — attack realised price/discounting first; volume is a sideshow.
3. **Stacked bar, hidden mix.** Total revenue flat 3 years, but the high-margin segment's slice shrinks from 40%→25% [ILL]. Insight: flat top line hides margin decay — profit is falling even though revenue isn't.
4. **Mekko.** One segment is wide (big revenue) but short (thin margin); a narrow segment is tall (fat margin). Insight: growth focus and margin focus point at *different* boxes — don't conflate size with profitability.
5. **Clustered bar, segment × year.** Two of five segments carry all the growth [ILL]. Insight: 80/20 the strategy onto those two; the rest are noise or drag.
6. **Truncated axis trap.** A bar chart with a y-axis starting at 90 makes a 2% gap look enormous. Insight: quantify the *real* gap (2%) before reacting — the visual is misleading.

---

## Part C — Structuring Drills

The hardest live skill: hearing a novel prompt and laying a **tailored, MECE** structure in 90 seconds. Drill it deliberately.

### How to drill
1. Read/hear only the **prompt**. Note the **clarifying questions** you'd ask out loud (objective, scope/geography, business model, success metric) — good clarifiers are half the score.
2. Time yourself building a structure: ~2 min starting out, ~90 sec with practice.
3. Compare to a **sample** structure — sample ≠ "the answer"; there are several good trees. Grade on: MECE, *tailored to this business* (not a template), prioritised, and hypothesis-ready.

### The four clarifier lenses (ask before you structure)
**Objective** (what does success look like — profit, share, cash, a decision?) · **Business** (what does the client actually sell / how does it make money?) · **Scope** (geography, segment, timeframe) · **Constraints** (budget, capabilities, no-go options). One sharp clarifier per lens beats ten scattershot questions.

### 90-second framework scaffolds (starting points, not templates)
Tailor every branch to the client's actual words. "Revenue from oil-barrel sales" always beats "revenue".

**Profitability.** `Profit = Revenue − Cost`. Revenue = Σ(price × volume) by segment/SKU/channel; Cost = fixed + variable, split by driver. Isolate *where* the change concentrates before explaining *why*. External overlay: is the industry moving too (structural) or just us (company-specific)?

**Growth / Revenue.** Market analysis (size, growth, drivers, competition) → **Organic** (existing products: price/elasticity, volume via S&M, new channels/segments; new products: extend mix, R&D, cannibalisation) → **Inorganic** (M&A: synergies, fit, cannibalisation). Prioritise by attractiveness × right-to-win.

**Market Entry.** Target market (size, growth, customer need, our capturable share) · Competition (incumbents, barriers, likely response) · Company (right to win, capabilities, economics) · **Entry mode** (build / buy / partner) → entry profitability vs. hurdle.

**M&A / Investment.** Rationale (why, strategic fit) · Target attractiveness (standalone market + economics) · Synergies (revenue cross-sell; cost; **dis-synergies**) · Deal (price, integration risk, alternatives) → NPV/IRR vs. price.

**Pricing.** Triangulate three anchors: **cost floor**, **competitive reference** (substitutes/standard of care), **value ceiling** (economic value to the customer) → choose position given objective, payer/willingness, and volume response.

**Design / "what should we do" (non-traditional).** Structure by the **client's own stated goals** (e.g. Access / Quality / Accountability), each split short-term quick wins vs. structural moves; then prioritise by impact × feasibility × cost. Don't diagnose — generate and sequence.

### Drill prompts (structure cold, then self-check against the scaffolds)
1. **Knight Perfumes.** A men's-fragrance brand's profit fell this year across all lines by volume; online/quick-commerce only. → profitability tree, but note *all SKUs down on volume* pushes you up a level to demand/channel, not per-SKU cost. (Full crack in `case-bank-interview-classics.md` #4.)
2. **Bank Co.** A Midwest retail bank (deposits, loans, insurance; 20 branches, decline uniform across branches) has falling profit. → uniform-across-branches ⇒ structural/industry, not a branch problem; revenue = fee + net interest + premium, each with its own driver (rates, spread, volume).
3. **Avalon Education Policy.** Design a 10-year national policy across access/quality/accountability with stated targets. → structure by the three goals × (quick win / structural). (Crack in `case-bank-interview-classics.md` #13.)
4. **Furry Zoo.** Should a zoo bring in cheetahs on loan from abroad? → investment-decision tree: incremental revenue (footfall uplift × ticket + ancillary) vs. incremental cost (transport, habitat, care, risk) vs. hurdle; plus feasibility/ethical/regulatory gate.

### What a strong vs. weak structure looks like
- **Strong:** tailored labels, MECE, 3–5 branches with sub-branches, a stated Day-1 hypothesis and the branch you'd test first, delivered out loud with signposting.
- **Weak:** a memorised framework bolted on regardless of fit, overlapping buckets, no prioritisation, no hypothesis, and reading it silently off the page. See `case-facilitation-and-scoring.md` for the full rubric.

---

## Part D — Error Hunt (find the flaw, then fix it)

Most blown case answers do not come from hard math. They come from a plausible-looking step that nobody checked: a stock added to a flow, a share applied to the wrong year, an interviewer's headline taken on trust. Each drill below shows a flawed calculation. Cover the **Fix**, find the flaw within 60 seconds, then say it out loud the way you would flag it live: *"Before I use this, the table implies 60%, not 50% — can we check which one is right?"* Catching the flaw earns credit. Building a recommendation on it costs the case.

All figures in Parts D and E are **[ILLUSTRATIVE]**.

### The error-hunt protocol (run it on every number before you use it)
| # | Check | Question to ask | Tell-tale sign | Drill |
|---|---|---|---|---|
| 1 | **Units** | Do the units cancel to the unit I want? | GWh × $/kWh; ₹ bn in a $ column; crore read as 100M | D2, D12 |
| 2 | **Base** | Is each % of the same base? Which year's base? | Netting "−10%" against "+15%"; a share target applied to next year's market | D6, D11 |
| 3 | **Stock vs flow** | Is this a count at a moment or a count per period? | Parc + annual sales added; riders on board called "riders per day" | D3, D8 |
| 4 | **Gross vs net** | Is this revenue before or after fees, margin or load factor? | 100% occupancy; vendor fee ignored; revenue added to cost savings | D4, D5 |
| 5 | **Double counting** | Is anything counted at both ends, or in two branches? | Airport footfall; a filter also built into a usage mix; capacity × venues | D7, D15, E4 |
| 6 | **Period labels** | How many compounding periods sit between the endpoints? | A CAGR that fits a different window | D1, E5 |
| 7 | **Capacity caps** | Can output exceed the stated bottleneck? | A multiplier above 1× on capacity | D9, E4 |
| 8 | **Weighted averages** | Did I weight by the right shares? Did I average rates or their inverses? | An "average" eyeballed; averaged headways | D10, D13 |
| 9 | **Reconciliation** | Does the prompt's number match the exhibit? | Headline 50% while the table implies 60% | D13, D14 |
| 10 | **The question** | Does the answer's unit and scope match what was asked? | Total given when the average was asked; ₹ when units were asked | D10, D16 |
| 11 | **Margin vs markup** | Is the % of price or of cost? | "Cost × 1.4" called a 40% margin (it is a 28.6% margin) | — |

### Drills

#### D1. The CAGR window is mislabelled
- **The work shown** [ILLUSTRATIVE]: A digital-payments value market doubles from $10T in 2026 to $20T in 2030. "Counting 2026, 2027, 2028, 2029 and 2030 gives five years, so CAGR = 2^(1/5) − 1 = 14.9%."
- **Find the flaw:** How many compounding periods sit between the two endpoints?
- **Fix:** Periods = 2030 − 2026 = 4, so CAGR = 2^(1/4) − 1 = **18.9%**. Rule-of-72 check: doubling in 4 years needs about 72 ÷ 4 = 18%. Reverse check: $10T × 1.149⁴ = $17.4T, not $20T. The same slide type often carries a rate that fits no window at all: $430B (2025) → $650B (2030) is **8.6%** a year, not a stated 14.8% (at 14.8% the end value would be ~$858B).
- **Error fixed:** five years counted in 2026–30 → four compounding periods and 18.9% (periods = end year − start year; counting calendar years adds one).
- **Lesson:** Count the gaps, not the years, then check the rate against the rule of 72.

#### D2. GWh to dollars, off by 10×
- **The work shown** [ILLUSTRATIVE]: A renewable developer sizes the storage-pack market. "Grid storage: 150 GW installed × 10% paired with 2-hour batteries = 30 GWh × $120/kWh = **$360M**. EV packs: 30M vehicles a year × 2% electric → 4.8 GWh (two/three-wheelers at 10 kWh) + 4.2 GWh (cars at 35 kWh) = 9 GWh × $120/kWh = $1,080M. Total: 39 GWh = **$4,680M**."
- **Find the flaw:** Do the line items add up to the total? Then look at what kind of quantity each line is.
- **Fix:** 30 GWh = 30,000,000 kWh, and × $120 = **$3.6B**. Shortcut: 1 GWh at $X/kWh = $X million. $360M + $1,080M = $1.44B, which contradicts the $4.68B total. The total is right only because it was computed from 39 GWh directly. Second flaw: the 30 GWh is sized on the **installed** renewable base (a stock), while the 9 GWh is **one year's** vehicle output (a flow). An annual market uses new capacity: 150 GW × 10% growth = 15 GW added × 10% paired × 2 h = 3 GWh, plus 9 GWh from vehicles = **12 GWh ≈ $1.44B a year**.
- **Error fixed:** 30 GWh × $120/kWh = $360M → $3.6B (a GWh is a million kWh), and 30 + 9 GWh → 3 + 9 GWh on an annual basis (never add an installed base to a year's sales).
- **Lesson:** When the line items do not sum to the total, one of them has a unit slip. Find it before quoting either number.

#### D3. A stock added to a flow
- **The work shown** [ILLUSTRATIVE]: SUV tyre market. "The SUV parc is 42M. With a 15-year vehicle life, 42M ÷ 15 = 2.8M new SUVs a year. SUVs this year = 42M + 2.8M = 44.8M; grow 10% → 49.3M. Each has 5 tyres (with spare) and tyres last 5 years, so the market = 49.3M × 5 ÷ 5 = **49.3M tyres a year**."
- **Find the flaw:** What is 42M, and what is 2.8M? Can they be added?
- **Fix:** New sales replace retiring vehicles; they are already inside the parc. The parc stays 42M. The tyre market is two **flows**. (a) OEM fitment: new SUV sales = replacements 2.8M + net fleet growth 10% × 42M = 4.2M → 7.0M × 5 tyres = **35M**. (b) Replacement: 42M × 4 tyres (spares are rarely replaced) ÷ 5 years = **33.6M**. Total ≈ **69M tyres a year**, ~40% above the flawed answer. Also note the "× 5 ÷ 5" in the flawed chain cancels out, so it just returns the vehicle count.
- **Error fixed:** 42M + 2.8M = 44.8M "SUVs" → parc 42M; OEM 35M + replacement 33.6M ≈ 69M tyres (a stock and a flow cannot be summed).
- **Lesson:** Label every number "at a moment" or "per period" before you add it to anything.

#### D4. Gross take rate at 100% load factor
- **The work shown** [ILLUSTRATIVE]: A low-cost carrier fits Wi-Fi to 90 aircraft at $250k each, with the airline paying 40% = **$9M**. The airline also pays the vendor a per-session fee. "Passengers over 2 years = 10 widebodies' 2,500 flights a year × 300 seats × 2 = 1.5M, plus 80 narrowbodies' 27,500 flights × 100 seats × 2 = 5.5M. So 7M passengers × take rate × $10 = $9M, and take rate = **12.9%**."
- **Find the flaw:** Are seats the same as passengers? Is $10 what the airline keeps?
- **Fix:** Seats × flights assumes 100% load factor. At 80%, passengers = 5.6M. The airline recovers capex from **net** revenue per session: at a $2 vendor fee, $8. Required take rate = capex ÷ (seats × load factor × (price − fee)) = 9M ÷ (5.6M × $8) = **20.1%**. Each correction alone gives 16.1%. Against observed paid take rates of 5–10%, the gap is 2–4×, not 1.3–2.6×. Also sanity-check the base: 27,500 flights ÷ 80 narrowbodies ≈ 344 a year, under one a day, when low-cost narrowbodies typically fly several sectors a day.
- **Error fixed:** 9M ÷ (7M × $10) = 12.9% → 9M ÷ (5.6M × $8) = 20.1% (seats are not passengers, and the fee comes off before payback).
- **Lesson:** A break-even rate must use net unit revenue and realised volume, never list price and capacity.

#### D5. A revenue synergy added straight to cost savings
- **The work shown** [ILLUSTRATIVE]: A full-service carrier absorbs a premium JV airline. Combined revenue is $6B. "A 5% revenue uplift = $300M. Costs are ~75% of revenue = $4.5B, and 3% savings = $135M. Total value = $300M + $135M = **$435M a year**." The closing summary then quotes "$180M of cost savings".
- **Find the flaw:** Can a revenue number sit beside a cost saving? Why do two cost-saving figures appear?
- **Fix:** Revenue must pass through a margin first. At the case's own implied 25% margin: $300M × 25% = $75M, + $135M = **$210M a year of profit impact**. If the uplift comes from filling seats that already fly, the incremental margin may be higher. State the rate you use. The $180M is 3% of $6B, which treats costs as 100% of revenue. Pick one cost base and use it everywhere. A 25% operating margin is also implausible for a full-service carrier, so test it. Then phase the run-rate synergy and deduct one-off costs before comparing it with any premium paid.
- **Error fixed:** $300M + $135M = $435M → $75M + $135M = $210M (top line and bottom line do not add).
- **Lesson:** Only profit adds to profit. Convert revenue synergies at an explicit incremental margin.

#### D6. Percentage changes on different bases
- **The work shown** [ILLUSTRATIVE]: An electronics maker's profit fell 12% after moving component sourcing offshore. "Procurement cost fell 10% and logistics cost rose 15%, so total cost rose. Logistics is the culprit."
- **Find the flaw:** A 10% change and a 15% change of what?
- **Fix:** Net cost change = −10% × procurement + 15% × logistics. Costs rise only if logistics spend exceeds 10/15 ≈ two-thirds of procurement spend. With procurement at 60% of total cost and logistics at 7%: −6.0 + 1.05 = **−4.95 points**. The move *saves* ~5% of cost on these two lines, so the 12% profit fall must come from lines not yet sized, such as inventory in transit and warranty claims from lower-quality parts. Variant: processing cost +15% against a price rise of +5%. The price rise needed is 15% × processing cost's share of price. At a 30% share that is **4.5%**, so a 5% rise more than covers it.
- **Error fixed:** "−10% and +15% means a net increase" → −4.95% of total cost at 60% and 7% weights (percentages must be weighted by their bases before they are netted).
- **Lesson:** Never net two percentages until both are expressed as shares of the same total.

#### D7. A filter applied twice
- **The work shown** [ILLUSTRATIVE]: Retail ketchup revenue in a ~750M-population high-income region. "Households = 750M ÷ 3 = 250M, and 80% buy sauce = 200M buying households. Usage mix: heavy 20% × 2 bottles a month + moderate 40% × 1 + light 20% × 0.5 + non-users 20% × 0 = 0.9, call it ~1 bottle per buying household. So 200M × 1 × 0.5 kg × 12 = 1,200M kg × €3/kg = **€3.6B**."
- **Find the flaw:** Who is inside the 0.9?
- **Fix:** The usage mix already includes the 20% of non-users, so 0.9 bottles is per **household**, not per buying household. The non-users were removed twice, and rounding 0.9 up to 1 partly hid it. Correct: 250M × 0.9 = 225M bottles a month (equivalently 200M buyers × 1.125) → × 0.5 kg × 12 = 1,350M kg × €3 = **€4.05B**. Without the lucky round-up, the flawed chain gives 200M × 0.9 → €3.24B, 20% low.
- **Error fixed:** 200M buying households × 0.9 (rounded to 1) → 250M households × 0.9 = 225M bottles a month and €4.05B (a filter must be applied once: in the base or in the mix, never both).
- **Lesson:** Before multiplying a segment mix, check whether its buckets include the people you have already filtered out.

#### D8. A snapshot reported as a daily flow
- **The work shown** [ILLUSTRATIVE]: Daily ridership of a capital city's metro. "Busiest line: 90 minutes end to end; trains every 2 minutes for 8 rush hours and every 5 minutes for 12 other hours, so average headway = (8×2 + 12×5) ÷ 20 = 3.8 min. Trains on the line = 90 ÷ 3.8 × 2 directions ≈ 47. Riders = 47 trains × 8 coaches × 150 per coach × 80% = **45,120 a day**. Ten lines → **~451k a day**."
- **Find the flaw:** What does 47 trains × their load actually count? Where do the 20 operating hours enter?
- **Fix:** 45,120 is the number of people on board **at one instant**, a snapshot. The operating hours never enter, which is the tell-tale sign. Daily riders = departures × load per departure × turnover per run. Departures: 8 × 30 + 12 × 12 = 384 per direction = **768 a day**. Load: 8 × 150 × 60% = 720 (the 80% quoted is a peak load, not an all-day average). Turnover: the average trip covers ~40% of the line, so each place is refilled ~2.5 times per run. 768 × 720 × 2.5 ≈ **1.4M a day on this line alone**, about 30× the flawed figure. Second slip: averaging headways understates trains. Average the **frequency** instead: (8 × 30 + 12 × 12) ÷ 20 = 19.2 trains an hour, an effective headway of 3.125 min, not 3.8.
- **Error fixed:** 47 × 960 = 45,120 "a day" → 768 runs × 720 × 2.5 ≈ 1.4M a day (a count at an instant needs a time dimension and turnover to become a flow).
- **Lesson:** If a stated duration (hours, days, life) is never used, the answer is probably a stock posing as a flow.

#### D9. A multiplier above capacity
- **The work shown** [ILLUSTRATIVE]: Cars a day over an 8-lane tolled sea bridge. The toll plaza is the stated bottleneck at 5 cars a minute per lane, so capacity = 8 × 5 × 60 = 2,400 an hour. "Low load 6 h × 0.5 × capacity = 7,200; medium 12 h × 1.0 = 28,800; high 6 h × **2.0** = 28,800. Total **64,800 a day**."
- **Find the flaw:** Can a bottleneck pass twice its capacity?
- **Fix:** Throughput = min(demand, capacity). A "2× capacity" peak is a queue, not flow, so cap it at 1.0: 6 h × 2,400 = 14,400. The hard ceiling is 7,200 + 28,800 + 14,400 = **50,400**. A realistic profile of 100% peak, 60% medium and 20% low utilisation gives 14,400 + 17,280 + 2,880 = **~34,600 crossings a day**. These are crossings, not unique cars: a commuter who goes and returns counts twice.
- **Error fixed:** high load at 2.0 × capacity = 28,800 → capped at 14,400, ceiling 50,400 (output cannot exceed the bottleneck the chain itself declared).
- **Lesson:** Once you name a bottleneck, every multiplier on it must be ≤ 1.

#### D10. The weighted-average slip
- **The work shown** [ILLUSTRATIVE]: The sports-shoe market in a 1.5B-population country. "Location filter ~80%, gender filter ~55%. Age: shares of 25/25/20/20/10% with buying rates of 40/80/60/40/2% → weighted average **~60%**. Relevant population = 1,500M × 0.8 × 0.55 × 0.6 = 396M. Average price = 60% × ₹500 + 30% × ₹1,200 + 10% × ₹3,000 = ₹960. Market = 396M × ₹960 = **₹380 bn**." The question asked for *the number of pairs sold a year*.
- **Find the flaw:** Recompute the age average. Then reread the question.
- **Fix:** 0.25 × 40 + 0.25 × 80 + 0.20 × 60 + 0.20 × 40 + 0.10 × 2 = **50.2%**. (Even the simple average is 44.4%, so 60% came from nowhere.) Relevant population = 1,500M × 0.8 × 0.55 × 0.502 = **331M** → × ₹960 = **₹318 bn**, 16% lower. Second flaw: the question asked for pairs. That needs a purchase frequency. At one pair every 1.5 years, that is ~**221M pairs a year**. Report ₹ only as a secondary figure.
- **Error fixed:** age-weighted average "~60%" → 50.2%, so 396M → 331M buyers and ₹380 bn → ₹318 bn (a weighted average must be computed, not eyeballed).
- **Lesson:** Write out every weighted average in full. Then check that the answer's unit is the one asked for.

#### D11. A share target applied to the wrong base
- **The work shown** [ILLUSTRATIVE]: A global e-commerce player entering a Southeast Asian market expects **20% share this year**. Incumbents earn $600M + $400M, so the market is $1,000M today and grows 40% next year. "Revenue = 20% × $1,400M = $280M. Variable cost at 80% = $224M, + $50M fixed = $274M < $280M, so we break even in year 1."
- **Find the flaw:** Which year does the 20% belong to? What kind of margin is the 20%?
- **Fix:** The share target is for this year, so revenue = 20% × $1,000M = **$200M**. Contribution at 20% = $40M, less $50M fixed = **−$10M**. There is no year-1 break-even. Break-even revenue = $50M ÷ 20% = $250M, a **25%** share of this year's market (17.9% of next year's), so the decision flips on the base. Also clarify the margin: if 20% is a *net* profit margin, the fixed cost already sits inside the 80% and the flawed chain counts it twice. The chain works only if 20% is a contribution margin.
- **Error fixed:** 20% × next year's $1,400M = $280M → 20% × this year's $1,000M = $200M and a $10M loss (a share applies to the market of the same period).
- **Lesson:** Tag every share, rate and market size with its year before multiplying them.

#### D12. Unit mismatches: ₹ bn as $ bn, crore as 100 million
- **The work shown** [ILLUSTRATIVE]: A sector slide ranks three hospital chains by market cap: "**$1,079B, $952B, $640B**". A market note says "insurers sold **290 million** new policies". The underlying filing reports 2.9 crore.
- **Find the flaw:** Would a hospital chain be worth about $1T? How many zeros are in a crore?
- **Fix:** A ~$1T hospital chain would outrank almost every listed healthcare company in the world, so these are **₹ billion**. At ₹85/$: **~$12.7B, $11.2B and $7.5B**. A crore is 10 million (100 lakh), so 2.9 crore = **29 million** policies, not 290 million. Conversion card: 1 lakh = 100,000; 1 crore = 10M; 1 lakh crore = ₹1 trillion ≈ $11.8B at ₹85.
- **Error fixed:** "$1,079B" → ≈ $12.7B (a ₹ figure in a $ column), and 2.9 crore = 290M → 29M (1 crore = 10M, not 100M).
- **Lesson:** Sanity-check any large figure against the biggest company or market you know. A 10× or 85× gap means a unit slip.

#### D13. The interviewer's headline does not reconcile with the exhibit
- **The work shown** [ILLUSTRATIVE]: Prompt: "A national bank's new internet-banking platform hit **97%** adoption at launch and has fallen to **50%**." Exhibit: by age band, 18–35 (20% of customers) 98% → 90%; 36–50 (20%) 95% → 78%; 50–65 (35%) 96% → 55%; 65+ (25%) 94% → 30%. The candidate sizes the recovery on a 47-point gap.
- **Find the flaw:** Weight the table. Does it give 97% and 50%?
- **Fix:** Initial = 0.20 × 98 + 0.20 × 95 + 0.35 × 96 + 0.25 × 94 = **95.7%**. Current = 0.20 × 90 + 0.20 × 78 + 0.35 × 55 + 0.25 × 30 = **60.4%**. The gap is **35.4 points**, not 47. The headline must use another metric (registered vs monthly active), another base (accounts vs customers) or another date. Say so, agree which figure to use, then size the recovery. Part E2 shows where the 35 points come from.
- **Error fixed:** a 97% → 50% headline taken as given → a 95.7% → 60.4% table-weighted gap of 35.4 points (the prompt and the exhibit must reconcile before you size anything).
- **Lesson:** Weight every segment table and compare it with the prompt. Raise any mismatch before building on it.

#### D14. A "revenue is falling" premise the data contradicts
- **The work shown** [ILLUSTRATIVE]: Prompt: "A leading beverage company's growth has dropped." Candidate: "Since revenue is falling, let's split it into price × volume," and goes straight to the soda brands. Exhibit (litres M, price ₹/L, cost ₹/L; last year → this year): soda 100 → 120 L at ₹30 → ₹24 (cost ₹15); water 30 → 33 L at ₹25 (cost ₹12); others 10 → 11 L at ₹50 → ₹55 (cost ₹30).
- **Find the flaw:** Is total revenue actually falling? What does the cost column say?
- **Fix:** Total revenue = ₹4,250M → ₹4,310M, **+1.4%**. Only soda revenue fell (₹3,000M → ₹2,880M, −4%), while water (₹750M → ₹825M) and others (₹500M → ₹605M) grew. The real drop is **profit**. Gross profit = ₹2,090M → ₹1,784M, **−14.6%**. Soda gross profit fell 28% (₹1,500M → ₹1,080M) and soda margin fell from 50% to 37.5%. The cost data was on the table and went unused. Restate the problem: "Revenue is up 1.4%, but gross profit is down 14.6%, driven by a collapse in soda price and mix." Then decompose it (E1).
- **Error fixed:** "revenue is falling" → revenue +1.4%, gross profit −14.6% (define which metric has dropped before you choose a tree).
- **Lesson:** Clarify which metric moved (revenue, profit, growth rate or margin) and use every column you are given.

#### D15. Airport footfall counts each trip twice
- **The work shown** [ILLUSTRATIVE]: "The country's airports handled ~380M passengers last year. Assume each flyer flies once a year, so ~380M people fly, over a quarter of the population."
- **Find the flaw:** What does one domestic flight add to the airport passenger count?
- **Fix:** Airport throughput counts a domestic passenger at both the departure and the arrival airport. Treating all traffic as domestic, 380M ÷ 2 = **190M one-way journeys**. A trip is usually a round trip: ÷ 2 = 95M round trips. Flyers average ~2.5 round trips a year: 95M ÷ 2.5 ≈ **38M unique flyers**, a tenth of the flawed answer. The same trap appears in toll crossings vs unique cars and metro entries vs unique riders.
- **Error fixed:** 380M airport passengers = 380M flyers → ~190M journeys and ~38M unique flyers (throughput counts each journey at both ends, and people repeat trips).
- **Lesson:** Ask what one event adds to the counter. Then convert events → journeys → trips → people.

#### D16. The answer does not answer the question
- **The work shown** [ILLUSTRATIVE]: "What is the **average** number of hours an air-conditioner runs in a year in a ~15M north-Indian city?" Work: "15M ÷ 5 = 3M households × 30% AC penetration = 0.9M ACs. Summer (Mar–Jul) 153 days × 7 h, monsoon (Aug–Oct) 91 days × 3 h, winter (Nov–Feb) 120 days × 0 h = 1,344 h per AC. Answer: 0.9M × 1,344 = **1,209M hours**."
- **Find the flaw:** Check the day count. Then check what was asked.
- **Fix:** Aug–Oct is 31 + 30 + 31 = **92** days, and the three seasons must sum to 365 (153 + 91 + 120 = 364). Hours per AC = 153 × 7 + 92 × 3 = **1,347 a year**, about 3.7 h a day averaged over the year. That is the answer to the question asked. The city-wide total (0.9M × 1,347 ≈ 1,212M hours) is a by-product. Also sanity-check the daily profile: a split that gives the hottest afternoon hours the least use is backwards.
- **Error fixed:** 91 days and a city total of 1,209M h → 92 days and an average of 1,347 h per AC (seasons must cover 365 days, and the unit must match the question).
- **Lesson:** Before you answer, restate the question's unit and scope, then check your final number matches it.

---

## Part E — Decomposition & Reconciliation Drills

Part D catches bad numbers. Part E builds the tools that explain a change and reconcile it to the whole. Use them whenever a case says "X fell" or "can we hit Y". Each drill gives the setup, the spine with the math, the aha and the trap. All figures are **[ILLUSTRATIVE]**.

### E1. Price-volume-mix (PVM) decomposition
**Setup.** Soda revenue fell ₹120M (₹3,000M → ₹2,880M) while soda volume rose 20%. Three brands:

```
Brand         Litres M (LY → TY)   ₹/L (LY → TY)   Revenue ₹M (LY → TY)
Premium A        50 → 30             36 → 36          1,800 → 1,080
Brand B          25 → 30             26 → 26            650 →   780
Value brand      25 → 60             22 → 17            550 → 1,020
Total           100 → 120      avg   30 → 24          3,000 → 2,880
```

**Spine: formulae, and the base each effect uses.**
```
Volume effect = (Q₁ − Q₀) × P̄₀                       total volume change at LY average price (LY mix, LY prices)
              = (120 − 100) × 30                     = +600
Mix effect    = Q₁ × (Σ s₁ᵢ·P₀ᵢ − P̄₀)                TY volume, TY mix shares s₁ᵢ, LY prices, vs LY average
              = 120 × (0.25×36 + 0.25×26 + 0.50×22 − 30)
              = 120 × (26.5 − 30)                    = −420
Price effect  = Σ Q₁ᵢ × (P₁ᵢ − P₀ᵢ)                    TY volumes × price change
              = 60 × (17 − 22)                       = −300
Check         = 600 − 420 − 300                      = −120 ✓
```
Cross-check via "TY volume at LY prices": 30×36 + 30×26 + 60×22 = ₹3,180M. Volume + mix = 3,180 − 3,000 = +180. Price = 2,880 − 3,180 = −300.

**Aha.** The 20% volume growth would have added ₹600M on its own. The loss comes from **mix** (−₹420M), as buyers traded down from premium A to the value brand, more than from the value brand's price cut (−₹300M). The value brand's volume grew 2.4× while its revenue grew only 1.85×. The real question is why A's buyers switched (cannibalisation by a cheaper sibling), not how to promote A to a new demographic. Carry it to profit: with cost at ₹15/L, the extra 20M litres cost ₹300M, so a ₹120M revenue dip becomes a **₹420M gross-profit drop** (₹1,500M → ₹1,080M).

**Trap.** Explaining the dip as "A lost volume and the value brand cut price" without isolating mix. Also, PVM is order-dependent: this convention puts the price × volume cross-term in the price effect by using this year's volumes. State your convention. The total never changes, but rupees can shift between effects.

### E2. Weighted contribution: who drives the decline?
**Setup.** Digital-banking usage fell (table in D13). Which customers cause the drop?

**Spine.** A segment's contribution to the change in the average is its weight × its own change. Its share of the decline is wᵢΔᵢ ÷ ΣwⱼΔⱼ.
```
Segment   Weight   Δ usage (pts)   w × Δ (pts)   Share of decline
18–35      20%        −8              −1.60            4.5%
36–50      20%       −17              −3.40            9.6%
50–65      35%       −41             −14.35           40.6%
65+        25%       −64             −16.00           45.3%
Total     100%                       −35.35          100%
```
Over-50s: 30.35 ÷ 35.35 = **~86% of the decline from 60% of customers.**

**Aha.** Prioritise the over-50 fix (assisted onboarding, simpler login, fraud reassurance). But a 17-point fall among 36–50s says something platform-wide changed too. Ask *when* the decline started, for example after a login or security change, before blaming age alone.

**Trap.** Comparing raw drops (−64 vs −8) without weights, or sizing on an unreconciled headline (D13). Also, complaint shares are percentages of *complainants*, not of all users, so they are not prevalence rates.

### E3. Market-share points → revenue in a growing market
**Setup.** A 500-store grocery chain's share fell from 30% to 22% over two years while the market grew. "Is revenue down, and how big is the problem?"

**Spine.**
```
R₁ / R₀ = (s₁ / s₀) × (M₁ / M₀)
Flat revenue needs M₁/M₀ = 30/22 = 1.364  → +36.4% market growth over 2 years (~16.8% a year)
Example: market ₹10,000 cr growing 12% a year → ₹12,544 cr
  Client revenue: ₹3,000 cr → 22% × 12,544 = ₹2,760 cr   (−8.0%, a ₹240 cr visible decline)
  Held-share counterfactual: 30% × 12,544 = ₹3,763 cr
  Share loss in value: 8 pts × ₹12,544 cr ≈ ₹1,000 cr        (~4× the visible decline)
```
**Aha.** An 8-point loss is a 26.7% relative loss. In a growing market it shows up as only a modest revenue dip. Size the prize against the **held-share counterfactual**, not last year's revenue. Because the loss is client-specific, industry-level tools (five forces) cannot explain it. Compare the client with the players who *gained* share on price, assortment, delivery and convenience.

**Trap.** Treating "share down" as "revenue down" (or the reverse), and never turning share points into money.

### E4. Revenue target vs physical capacity
**Setup.** A music company enters live theatre with a **$20M** year-1 revenue target. It has three 320-seat venues and **9 shows a week in total**, sells tickets at $14, expects 60% occupancy and plans $60M of capex.

**Spine.** Revenue = seats × occupancy × shows × (ticket + ancillary per head).
```
Filled seats per show   = 320 × 60%                  = 192
Weekly ticket revenue   = 192 × 9 × $14              = $24,192   → × 52 = $1.26M
Ancillary ($4/head)     = 192 × 9 × 52 × $4          = $0.36M    → total ≈ $1.62M
Sold-out ceiling        = 3 venues × 8 shows × 320 × 100% × ($14 + $4) × 52 = $7.19M
Shows needed at $14     = $20M ÷ ($14 × 192)         = 7,440 a year ≈ 143 a week
Price needed at 24/wk   = $20M ÷ (192 × 24 × 52)     = ~$83
```
**Error fixed:** 192 × 9 × $14 × 3 venues = $72,576 a week ($3.77M a year) → $24,192 a week ($1.26M) (the 9 shows are already the total across all venues, so multiplying by venues counts capacity three times).

**Aha.** The target is ~16× what the current plan produces (~12× with ancillary) and ~2.8× a sold-out, 24-show-a-week ceiling. No operating lever closes that gap. The answer is to reset the target or change the model (larger venues, touring, licensing the music IP). With $60M of capex against ~$1.6M of revenue, payback exceeds 37 years even at a 100% margin, so as structured this leans no-go. Note also that only $40M of the $60M is allocated ($25M venues + $15M staff and productions). Ask where the rest goes.

**Trap.** Softening the verdict to "proceed cautiously" when the capacity math says the target cannot be met. Compute the physical ceiling before discussing marketing.

### E5. CAGR sanity check with the rule of 72
**Setup.** A sector deck quotes growth rates. Test each one in 20 seconds.

**Spine.** Periods n = end year − start year. CAGR = (End ÷ Start)^(1/n) − 1. Rule of 72: doubling time ≈ 72 ÷ rate%. Anchor: 1.1⁷ ≈ 2. Reverse check: End = Start × (1 + r)ⁿ.
```
Claimed rate & window   Endpoints                    n   Implied CAGR   Verdict
14.9%, 2026–30          $10T → $20T                  4   18.9%          2× in 4 yrs ≈ 72/4 = 18%; 14.9% is a 5-yr doubling
14.8%, 2025–30          $430B → $650B                5   8.6%           only 1.5× in 5 yrs; 14.8% would give ~$858B
6.7%, 2026–31           $39B → $75B                  5   ~14%           near-doubling in 5 yrs; 6.7% doubles in ~11 yrs (→ ~$54B)
15%, 2024–30            $125B → $345B                6   18.4%          15% would give ~$289B
11.9%, "2024–30"        $16.5B (2026) → $29.0B (2031) 5  11.9%          rate right, label wrong: it is 2026–31
```
**Aha.** Two mental checks catch nearly every bad CAGR. First, how many doublings fit the ratio? Second, does 72 ÷ rate match the years? A rate right for the endpoints but wrong for the label is still an error, because anyone projecting forward will compound from the wrong year.

**Trap.** Computing n by counting calendar years (one too many), and trusting a market size whose metric (GMV vs revenue vs spend) and date are not stated.

### E6. Geometric-series break-even (growing subscriber base)
**Setup.** A game studio must recover **$180M** ($150M development + $30M marketing) within 3 years from a **$15/month** subscription. The subscriber base grows **20% a year** (stepwise, flat within each year). How many launch subscribers S are needed?

**Spine.**
```
Revenue = 12 × P × S × (1 + g + g² …)        → S = C ÷ (12 × P × F)
F = Σ (1+g)^t for t = 0..n−1 = ((1+g)^n − 1) ÷ (g) with 1+g = 1.2, n = 3
  = (1.728 − 1) ÷ 0.2 = 3.64                  (= 1 + 1.2 + 1.44)
S = $180M ÷ (12 × $15 × 3.64) = $180M ÷ 655.2 = 274,725 ≈ 275k
Check: Y1 $49.45M + Y2 $59.34M + Y3 $71.21M = $180M ✓
```
**Error fixed:** 12 × 15 × 3.64 = 654.72 → 655.2 (and $180M ÷ 654.72 = 274,927, which does not match the 274,725 quoted beside it; multiply the constants once, carefully).

**Aha.** F is the growth-series (annuity-style) factor, and it turns a growing stream into one division. The flat shortcut, $180M ÷ 36 months ÷ $15 = 333,333, is the *average* base, not the launch base.

**Trap.** Applying the factor to the wrong quantity: F multiplies the *launch* base, not the average one, and n counts periods, not year-labels. 275k is a gross-revenue floor, not a plan.

**Full business case:** `case-bank-unconventional.md` U8 carries this through platform fee, running costs, a live-ops team, churn and discounting.
