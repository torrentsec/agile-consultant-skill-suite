# Bundled reference files from the quantitative-analysis skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: quantitative-analysis.md | Data QA protocol, Excel tools, financial diagnostics |
| Source file: qualitative-analysis.md | Coding transcripts, theme validation, affinity mapping |

---

# Source file: quantitative-analysis.md

# Quantitative Analysis Reference: Working Consultant's Guide

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

This is how you actually do the quantitative work of consulting. Direct, practical, built from three years of client engagements. Not theoretical. Real protocols, real tools, real mistakes to avoid.

---

## 1. The First 30 Minutes with Any Dataset

When a client hands you data — Excel file, database export, financial report — follow this protocol before you do *any* analysis:

**Understand the schema**
- What does each column represent? Ask for the data dictionary.
- What's the grain? One row = one customer? One transaction? One day? One site?
- How many columns? How many rows? What's the time period covered?

**Check completeness**
- What's the row count? Does it match what the client said they'd provide?
- What time period? Are all months covered or are some missing?
- Are there obvious gaps — a spike in Jan 2023 then nothing until Mar 2023?

**Interrogate quality**
- Run a pivot table by year and month. Are all periods represented?
- Check for duplicates: Do you have the same transaction ID twice? Same customer in the same period twice?
- Nulls in critical fields: How many rows have blank revenue? Blank cost? Blank customer ID?
- Impossible values: Negative revenue? Dates in the future? Quantities that don't make sense?
- Are amounts reasonable? If it's revenue, does it align with the P&L? Within 2-3%?

**Understand provenance**
- Did a person manually enter this or did it export from a system?
- Which system? (SAP, Salesforce, a 1990s mainframe?) Systems have quirks.
- Does the client trust it? Have they caught errors before?
- Has the definition changed over time? "We added this field in Q3 2023" changes how you interpret earlier data.

**Cross-check totals**
- Sum the revenue in your dataset. Does it match the annual revenue in the financial statements?
- Not a perfect match? You now have a puzzle to solve before you can proceed. Don't ignore it.

**Why this matters**: One wrong assumption about data structure cascades through every analysis downstream. A client once handed us transaction data where each row represented 10 units but the column header didn't say so. We built a demand forecast off it. Wrong by an order of magnitude.

---

## 2. Core Excel Skills — The 80/20 Tools

These four tools show up in 80% of consulting analyses.

**Pivot tables**
- Fastest way to slice any dataset. Revenue by segment by quarter. Headcount by function by level. Cost by category by business unit.
- Don't overthink it. Drag dimensions into rows and columns. Drag metrics into values.
- Once the pivot is built, *then* ask "what's the insight here?" Pivots are exploratory, not answers.
- Tip: If your pivot table is huge and slow, you probably need SQL or Python instead of Excel.

**VLOOKUP and INDEX-MATCH**
- You're constantly combining datasets: Customer file + transaction file + product file.
- VLOOKUP does most jobs. But know its limits: can't look left, breaks if keys aren't unique, slow on huge datasets.
- INDEX-MATCH is more robust. Learn it. It's not harder.
- When combining datasets, *always* spot-check the results. Manual verification of 20 rows catches most errors.

**IF / SUMIF / COUNTIF**
- Don't manually label 10,000 rows. Write a formula: `=IF(revenue > 1000000, "Large", "Small")`
- SUMIF to aggregate by category: `=SUMIF(region, "North", revenue)`
- These formulas are faster than you, more reliable than you, and searchable later.

**Waterfall charts**
- The consultant's standard visualization for "why did X change from last period?"
- Revenue bridge: last year's revenue → volume effect → price effect → mix effect → new customers → churn → this year's revenue.
- Finance teams recognize them instantly. They're unambiguous.
- In Excel: Insert a waterfall chart (or build one with stacked columns if your version is old). Label every segment.

**Sensitivity tables**
- Non-negotiable for any recommendation with financial projections.
- Two-variable data table: vary assumption A across columns, assumption B down rows. Show output in each cell.
- Example: If you're forecasting EBITDA, show how it changes as revenue growth goes from 0-10% and EBITDA margin from 5-15%.
- This forces you to confront your assumptions and shows the client the range of outcomes.
- Build this before you present. It changes how you talk about the recommendation.

**Model architecture**
- Hard-code nothing. Create an assumptions tab. Reference it.
- Color code: blue for inputs, black for formulas, gray for intermediate calcs.
- Named ranges for key assumptions. Makes formulas readable: `=revenue * assumed_margin` instead of `=A5 * B27`.
- Someone else should be able to navigate your model without you explaining it.

**When Python > Excel**
- Dataset >500K rows (Excel slows down)
- Same analysis needs to run weekly/monthly with new data (automate it)
- You need statistical methods Excel can't handle (logistic regression, clustering)
- For most consulting work, Excel is sufficient.

---

## 3. Financial Statement Analysis — What to Read For

You're not memorizing statements. You're running a diagnostic to find signals.

**P&L — the diagnostic scan**

Revenue growth rate: Accelerating or decelerating? If it was 15% last year and 8% this year, something changed. Price, volume, or mix?

Gross margin: Is it expanding or compressing? If compressing, is it price pressure (clients won't pay more) or cost inflation (your supply costs are up)? Different problems.

Operating leverage: Is EBITDA margin growing faster than revenue? If not — if EBITDA margin is flat while revenue grows — your costs are growing with revenue. That's a scaling problem.

SG&A as % of revenue: Compare to peers. If you're at 25% and competitors are at 18%, you're either over-investing in growth or inefficient. The difference matters.

One-time items: Restructuring charges? Asset write-downs? Gain on sale of a business? Strip these out to see operating performance. One-time items obscure the real trend.

**Balance sheet — the leverage check**

Working capital: Calculate Days Sales Outstanding (DSO = AR / daily revenue), Days Inventory Outstanding (DIO = inventory / daily COGS), Days Payable Outstanding (DPO = AP / daily COGS).

- High DSO (>60) = you're not collecting from customers fast. Cash problem.
- Low DPO (<30) = you're not leveraging your suppliers. You're paying them faster than necessary.
- High DIO in a slow-growth business = cash tied up in inventory. Opportunity cost.

Cash and debt: How much cash runway do you have? What's the debt maturity profile? Any debt covenants you're near breaching?

Goodwill and intangibles: How much of the balance sheet is from acquisitions you made? Is goodwill being amortized or written down? If the company has $500M in goodwill on a $1B equity base, you've got impairment risk if performance dips.

**Cash flow — the reality check**

Is EBITDA converting to cash? (Cash conversion = FCF / EBITDA. Should be >0.8.)

What's consuming the cash? Working capital build (bad — you're funding growth through collections delays). Capex (necessary but compare to depreciation — if you're spending 2x depreciation, you're growing the asset base). Debt service (is it manageable relative to cash generation?).

Can they fund growth from operations or do they need external capital? Self-funding is stronger. Dependence on capital markets is riskier.

**Key ratios to internalize**

- Gross margin, EBITDA margin, EBIT margin — watch the trend
- Revenue growth: YoY and CAGR over 3-5 years
- Return on Invested Capital (ROIC) — single best measure of business quality
- Net Debt / EBITDA — leverage and debt capacity
- DSO, DIO, DPO — working capital efficiency
- Asset turnover — how much revenue per dollar of assets?

**Margin bridge analysis**

The standard tool for explaining profitability changes.

Start: Last year's gross margin = 40%
End: This year's gross margin = 38%

Bridge segments:
- Volume effect: Higher volume spread fixed costs → +0.5%
- Price effect: Pricing pressure in Q4 → -1.2%
- Mix effect: Shift to lower-margin products → -1.3%
- Cost changes: Supplier cost inflation → -0.2%

Sum = 40% - 1.2% = 38%

This is the standard. Finance teams expect it. It forces you to name what changed and quantify it.

---

## 4. Statistical Thinking for Consultants

Not a stats course. The intuition that actually matters.

**Correlation vs. causation**

High correlation between ice cream sales and drowning deaths. The causal variable is warm weather, not ice cream.

Before claiming causation, you need:
1. A plausible mechanism. "As temperature rises, ice cream sales increase *and* drowning increases."
2. Evidence that you've ruled out obvious confounders. (Is there a third variable driving both?)
3. Experimental evidence or a natural experiment. A/B test, or a time period where one variable changed but the confounder didn't.

If you only have correlation, say "correlation." The client will respect it more than an unsupported causal claim.

**Sample size and representativeness**

*For surveys:* 100 responses gives you ±10% margin of error (95% confidence). 400 gives ±5%. 1,000 gives ±3%. For most consulting work, 100-200 responses is enough to identify directional patterns.

*For interviews:* You're not doing statistics. You're looking for saturation — when additional interviews stop producing new themes. Usually 15-25 per major segment is enough.

Common mistake: "We did 5 customer interviews." That's signal, not research. Label it correctly. "Five interviews revealed patterns worth testing with a larger sample" ≠ "Customer research shows..."

**When a trend is real vs. noise**

Ask these questions:
- Is the sample large enough that this could be random?
- Does the trend show up consistently across subgroups or only in the full aggregate?
- Hold when you exclude outliers?
- Is there mean reversion risk? (If a metric was unusually high last period, it will probably come down regardless of what you do.)

Example: "Retention improved 3% this quarter." Is that real? Check: (1) Did 3% improvement require a sample of only 10 customers or 1,000? (2) Did it improve for all segments or just one? (3) Was last quarter abnormally low? If you can't answer these, you don't know if you've found signal or noise.

**Regression interpretation**

You probably won't run regressions, but you'll read them. Know what to check:
- R² > 0.7 = strong relationship
- Are coefficients statistically significant? (p < 0.05 means not random)
- Multicollinearity? (Are two predictor variables highly correlated? Then you can't trust which one matters.)
- Does the relationship make business sense? (Sometimes the math works but the story doesn't.)

**Distributions, not averages**

"Average NPS is 30" hides a lot. You might have 60% promoters (NPS 9-10) and 40% detractors (NPS 0-6).

Always ask: What does the distribution look like? Top quartile vs. bottom quartile? This is almost always a more useful question than "what's the mean?"

---

## 5. Model Building Discipline

How to build a model that's useful, not just correct.

**Architecture first**

Sketch the structure before you build:
- What are the inputs? (Assumptions, starting values)
- What are the outputs? (The answer you're solving for)
- What calculations connect them?

This prevents models that work but no one can understand.

**Assumption documentation**

Every assumption gets labeled and sourced:
- "Revenue growth: 8% (based on management guidance, cross-checked against analyst consensus, validated with top-10 customers)"
- Not hard-coded in row 47 with no label.

Future you and the client will thank you when you can defend where each number came from.

**Model hygiene**

- Inputs in one place (assumptions tab). Calculations separate.
- Color: blue for hard-coded inputs, black for formulas.
- No hard-coded numbers buried in middle of calculations.
- Named ranges for key assumptions. Makes formulas readable.
- Version control: date-stamp files. Keep old versions.

**Sensitivity tables before you present**

Build a 2-variable sensitivity table on your 2-3 most impactful assumptions. This:
1. Forces you to confront your assumptions
2. Shows the client the range of outcomes
3. Changes how you talk about the recommendation (from "we'll get to $100M" to "we'll get to $80-120M depending on...")

**Model audit before sharing**

- Does it add up? Check totals independently.
- Does it make sense at the extremes? (Set growth to 0%, then 100%. Does output move in the right direction?)
- Can someone else navigate it without you?

If you can't answer yes to all three, it's not ready.

---

## 6. Benchmarking Methodology

How to actually run a benchmarking analysis — not just "compare to average."

**Step 1: Define the metric precisely**

Not "profitability." Gross margin? EBITDA margin? ROIC? Be specific.

**Step 2: Define the peer set**

Same industry, similar business model, similar scale. Don't compare a direct-sales company (high SG&A) to a channel-sales company (low SG&A). Different structures, different baselines.

Aim for 8-12 peers. Enough for a range, not so many that you lose focus.

**Step 3: Source the data**

- Public companies: 10-K, 10-Q (SEC filings)
- Databases: Capital IQ, Bloomberg, Refinitiv
- Industry benchmarks: Hackett Group, APQC, McKinsey benchmarks
- Trade associations: Often publish anonymized benchmarks
- Mix sources. Don't rely on one.

**Step 4: Normalize for comparability**

Accounting differences matter. One company uses LIFO inventory, another FIFO. One accelerates revenue recognition, another doesn't.

Fiscal year ends: If you're comparing Q1 results across companies with different fiscal years, the seasons are different.

Business mix: If peer A makes 60% software (high margin) and peer B makes 20% software, their gross margins won't be comparable without adjustment.

Scale effects: Small companies often have worse ratios than large ones (less leverage, higher unit costs). Know this going in.

**Step 5: Interpret the gap**

Don't just show the gap. Explain what drives it.

"You're 5 points of SG&A below best-in-class" sounds like a problem to solve. But the drivers matter:
- Is it headcount efficiency? (Your competitors are more automated)
- Real estate? (You have cheaper locations)
- Go-to-market? (They spend more on sales)

The drivers determine what's actually actionable. Without understanding them, you can't recommend what to change.

---

## Final Check: Questions to Ask Before Any Analysis Leaves Your Desk

1. Does the data make sense? (Have you interrogated it?)
2. Can someone else follow your logic? (Is your model clear?)
3. Are your assumptions documented and defensible? (Can you explain where each came from?)
4. Have you stress-tested your conclusion? (What would have to change for it to flip?)
5. Does the magnitude pass the sniff test? (If you're recommending a 50% margin improvement, have you explained how?)

These five questions catch 90% of problems before they reach the client.

---

# Source file: qualitative-analysis.md

# Qualitative Analysis: From Interviews to Defensible Findings

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

## Why Qualitative Needs Rigor

You've heard this before: qualitative findings are easy to dismiss as "just anecdotes." The antidote isn't to avoid qualitative work—it's to do it rigorously.

Here's the uncomfortable truth: a well-designed survey of 500 people with poorly constructed questions produces less useful findings than 25 systematically coded interviews. But only if you treat those 25 interviews as data, not as conversations you happened to have.

**The core goal:** Find patterns, not examples. One customer saying "the onboarding is confusing" is an anecdote. Seventeen of twenty customers describing the same specific moment of confusion in different words—that's a finding. The difference is systematic analysis.

Without rigor, you'll fall into confirmation bias. You'll remember the vivid interview that confirmed what you already believed and forget the three interviews that contradicted it. Rigor forces you to track everything.

---

## Coding: Turning Transcripts Into Themes

Coding is systematic pattern recognition. You're labeling sections of data (quotes, observations, passages) with categories (codes) so you can identify what's actually repeating versus what just feels memorable.

### The Process

**Step 1: Read first, don't code.** Read through 3–5 transcripts without assigning codes. Get a feel for the landscape. What topics naturally emerge? What surprises you? What patterns do you notice intuitively? This is your baseline sense of the data.

**Step 2: Build an initial code list.** Codes come from two sources:
- **Deductive:** Based on your research questions. If you're studying why customers churn, you might start with codes like "switching cost," "product gap," "support issue."
- **Inductive:** What's actually emerging from the data. "Customer didn't know feature existed" appears in transcripts, so you create a code for it.

Most projects use both. Your interview guide suggests some codes; the data suggests others.

**Step 3: Code systematically.** Go through each transcript line by line. Label substantive passages. A single passage can have multiple codes. One quote might be coded as both "poor onboarding" and "lack of documentation." Don't overthink—you'll refine as you go.

**Step 4: Look for patterns.** Once you've coded 8–10 interviews, step back:
- Which codes appear most frequently?
- Which codes appear together? (They might be related; they might be different dimensions of the same issue.)
- Which codes carry the most emotional weight or seem most important to interviewees?
- Are certain codes tied to certain roles, segments, or company sizes?

**Step 5: Group into themes.** Related codes cluster. "Long wait times," "unclear status updates," "had to call three times to get resolution" all belong in a theme around "communication breakdowns." The theme is the higher-order pattern.

### Practical Tools

You don't need NVivo or Atlas.ti. A spreadsheet works fine:
- Columns = interviews (one per interview)
- Rows = codes/themes
- Cells = mark presence, intensity, or include a representative quote

This forces you to be systematic and makes patterns visible instantly. If a code has zero marks, it's not a pattern—it's an outlier.

---

## What Makes a Theme Real

Not every topic that comes up is a theme. A theme is a *pattern* that matters for what you're trying to understand.

**A good theme is:**
- **Coherent:** The elements actually belong together (not forced into a category)
- **Distinctive:** It's meaningfully different from other themes (not just two labels for the same thing)
- **Important:** It relates to your research question
- **Evidenced:** Multiple sources support it (three or more, ideally across different segments or roles)

**Saturation:** Stop interviewing when new interviews stop producing new themes. In practice: track themes per interview. When your last 4–5 interviews haven't added any new themes, you're saturated. For most consulting work, this happens around 15–25 interviews per major segment.

If you reach 25 interviews and themes are still emerging frequently, your research question is too broad or your segmentation is off. Tighten it.

---

## Frequency Versus Importance (This Matters)

The most common error in qualitative analysis: treating frequency as importance.

Something mentioned in 20 of 25 interviews isn't automatically more important than something mentioned in 5 interviews—if those 5 are your highest-value customers and they're talking about a deal-breaker.

**Weight your findings by:**
- **Who said it:** Decision-maker vs. end user vs. procurement team. A CTO's concern carries different weight than an admin's.
- **How they said it:** Unsolicited and unprompted beats "yes, that too" in response to your direct question.
- **Stakes attached:** Casual preference ("I like the color") vs. threshold requirement ("We won't buy without this feature").
- **Consistency:** Same language across different interviewees without prompting suggests a genuine pattern. You asking the question and getting five similar answers suggests you've planted the idea.

In your findings, **always distinguish:**
- "This was mentioned by X of Y interviewees" (frequency)
- "This was identified as a critical factor by 4 of 6 enterprise customers" (importance weighted by segment)
- "Eight interviewees independently raised this concern without being asked about it" (spontaneity as signal)

---

## Affinity Mapping: Visual Pattern Recognition

Useful when you're working with a team or trying to surface disagreement about what the data means.

**The process:**
1. Write each distinct observation, quote, or insight on a separate sticky note (physical wall or digital tool like Miro)
2. Spread them all out
3. Silently group related items. Let clusters emerge naturally; don't force predetermined categories
4. Name each cluster. The name should capture the pattern, not just describe what's in it
5. Step back. Look for meta-patterns across clusters. What's the larger story?

**Why this matters:** If two team members group items differently, that signals something worth exploring. Maybe they're interpreting the data from different angles. Maybe one interpretation is stronger than the other. The disagreement is data.

Affinity mapping also prevents one person (whoever's doing the coding) from imposing their interpretation on the team.

---

## Observational Research: Watch, Don't Just Ask

People are unreliable narrators of their own behavior. They rationalize, they give socially desirable answers, they forget. Observation bypasses this.

**When to use it:**
- **Process analysis:** How work actually happens vs. the documented process. The gap is almost always significant.
- **Customer behavior:** How customers actually navigate a product or service, not how they report navigating it.
- **Operational diagnostics:** Spotting inefficiencies that don't show up in metrics—workarounds, informal processes, steps that don't "count."

**What to look for:**
- Where do steps take longer than expected?
- Where do people pause, backtrack, or show visible frustration?
- What informal tools or workarounds have they created?
- What's the gap between the official process and what actually happens?
- What do people do that they don't mention in interviews?

**Critical: Be specific in your notes.** Not "the process seems slow" but "the operator entered the order number in three different screens, waiting 10–15 seconds each time for the system to respond. Total: 45 seconds of non-value-add work per order."

Specificity makes findings defensible. Vagueness makes them dismissible.

---

## Making Qualitative Findings Defensible

Anticipate the "that's just anecdotes" challenge. Here's how to prevent it:

**Anchor in specifics:** Quote directly. "17 of 23 interviewees described X, with representative quotes..." is stronger than "customers feel X."

**Triangulate:** The same finding from interviews *and* observation *and* documents is much harder to argue with than from one source.

**Acknowledge limitations:** "These findings are based on 20 interviews with enterprise customers. They may not reflect SMB or mid-market segments, which we did not interview." Honesty increases credibility rather than decreasing it.

**Separate observation from interpretation:**
- Observation: "The process involves seven manual handoffs"
- Interpretation: "The process is inefficient"

Start with observation. Interpretation follows naturally.

**Have your ammunition ready:**
- Sample size and rationale
- How you selected interviewees (segment, role, selection criteria)
- Which themes appeared spontaneously vs. in response to questions
- Frequency counts
- Triangulating evidence from other sources

When someone says "but that's just what a few people said," you respond with specifics.

---

## Integrating Qualitative and Quantitative

The most compelling consulting work combines both. They answer different questions:
- **Quantitative:** What is happening? How much? Which segments are affected?
- **Qualitative:** Why is it happening? What are the mechanisms?

**The workflow:**
1. Quantitative analysis identifies the "what" (revenue declining in Segment X)
2. Qualitative research explains the "why" (customers switching due to unmet need)
3. The synthesis asks: Do the findings align? If not, which source is more reliable and why?

Sometimes the inconsistency is the most valuable finding. "We see churn among high-value customers in our data, but they all say they're satisfied" signals that you're measuring satisfaction wrong or that something else is driving departures.

Use qualitative to generate hypotheses; use quantitative to test them. That's the power.

---

## In Practice

You won't do this perfectly your first time. You'll code an interview, then realize your code list needs revision. You'll get to interview 14 and realize you asked the wrong questions in interviews 1–8. That's normal.

Build in time for iteration. A good qualitative study isn't faster than a survey—it just produces better understanding of why things are the way they are.

The rigor isn't bureaucracy. It's the discipline that turns "I have an opinion about our customers" into "Here's what our customers actually do and why."
