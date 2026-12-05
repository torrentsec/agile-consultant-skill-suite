# Bundled reference files from the quantitative-analysis skill

## Contents

This file combines several reference files. Find the section you need in the table, then go to its heading ("Source file: <name>.md") and read only that section.

| Section | Use it for |
|---|---|
| Source file: stats-and-capital-budgeting-primer.md | Business statistics (central tendency, dispersion, distributions, hypothesis tests, z/t/χ²), reading an A/B test readout, sample size; capital budgeting (TVM, NPV, IRR, PI, payback, when they conflict), balance-sheet/cash-flow quick read |
| Source file: guesstimation.md | Market sizing, Fermi estimation, guesstimate |

---

# Source file: stats-and-capital-budgeting-primer.md

# Stats & Capital-Budgeting Primer — Reading an A/B Test and Judging an Investment

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

Two numeracy toolkits that analyst, PM and consulting interviews test directly:
1. **Business statistics**, framed around what you actually do with it: read an experiment result and say whether to ship.
2. **Capital budgeting**, framed around the decision: invest or not, and which project wins.

Every formula has a worked mini-example with the math shown. For broader modelling see `references/quantitative-analysis-part-1.md` (section "Source file: quantitative-toolkit.md") and `references/quantitative-analysis-part-1.md` (section "Source file: tools-and-analysis.md"). For experiment design inside product cases see `product-sense-casebank.md` (from the pricing-growth-and-product skill; in the **specialty-pricing-and-growth** pack) (Part D1).

---

## Part A — Business statistics

### A1. Descriptive vs. inferential
- **Descriptive** statistics summarise data you have, e.g. average daily sales by weekday.
- **Inferential** statistics use a **sample** to draw conclusions about a **population**, e.g. predicting how a new product will sell from a test market.
- **Random, representative sampling** is what makes the leap from sample to population legitimate.

### A2. Variable types
- **Numerical.** Discrete (orders per day) or continuous (delivery time).
- **Categorical.** Ordinal (education level, with an order) or nominal (city, payment method, no order).
- **Why it matters.** The type decides the summary and the test: a mean for numerical data, a mode or proportion for categorical, a χ² test for categorical vs. categorical.

### A3. Central tendency: pick the right "average"
| Measure | Definition | Use when |
|---|---|---|
| **Mean** | Sum ÷ count | Symmetric data without outliers |
| **Median** | Middle value: half the observations lie above it, half below | Skewed data (income, order values, time to deliver) |
| **Mode** | Most frequent value | Categorical data (most common payment method) |

*Mini-example.* Order values of ₹200, ₹220, ₹250, ₹260 and ₹5,000 have a mean of ₹1,186 but a median of ₹250. **Report the median** for a skewed metric, or segment out the whale order.

### A4. Dispersion
- **Variance** is the average squared deviation from the mean, in squared units.
- **Standard deviation (SD)** is √variance, in the original units. A low SD means values cluster near the mean; a high SD means they are spread out (in finance, riskier).
- **Normal rule of thumb.** ~68% of values lie within 1 SD of the mean, ~95% within 2 SD and ~99.7% within 3 SD.
- **Standard error (SE)** = SD ÷ √n. It measures the uncertainty of a *mean*, not the spread of the data. People confuse SD and SE constantly.

### A5. Distributions you'll meet
- **Normal.** Continuous, symmetric metrics such as heights and measurement errors. Large-sample averages also behave this way (the central limit theorem).
- **Binomial.** The count of successes in n yes/no trials: conversions, defects, selections.
- **Frequency distributions** are shown as histograms (numerical) or bar and pie charts (categorical). Always look at the shape before choosing mean vs. median.

### A6. Hypothesis testing in five steps
1. **State H₀ and H₁.** H₀ is "no difference / no effect". H₁ is two-sided (≠) unless you committed to a direction *before* seeing the data.
2. **Pick α**, the significance level, usually 0.05. It is your tolerated false-positive rate.
3. **Compute the test statistic** (z, t or χ²) and its **p-value**: the probability of a result at least this extreme *if H₀ were true*.
4. **Decide.** If p < α, reject H₀. Otherwise **fail to reject** H₀ (never say "accept").
5. **Interpret in business terms.** Report the effect size and its interval, not just "significant".

**Worked example: a jury-selection bias check.** The pool is 50% women. A 50-person jury has 36 women. Is selection biased?
```
H₀: p = 0.5   H₁: p ≠ 0.5   α = 0.05
P(X ≥ 36 | n = 50, p = 0.5) = Σ C(50,k)/2⁵⁰ for k = 36..50 ≈ 0.0013   (one tail)
Two-sided p ≈ 2 × 0.0013 = 0.0026 < 0.05 → reject H₀: selection looks biased.
```
*Note.* 0.0013 is the **one-sided** tail. With a two-sided H₁, double it. The conclusion doesn't change here, but it can near the threshold.

### A7. Which test?
| Question | Test | Statistic |
|---|---|---|
| One sample mean vs. a known value (σ known or n large) | z-test | z = (x̄ − μ) ÷ (σ/√n) |
| Two group means (e.g. AOV control vs. variant) | Two-sample t-test (Welch) | t = (x̄₁ − x̄₂) ÷ √(s₁²/n₁ + s₂²/n₂) |
| Two conversion rates | Two-proportion z-test | z = (p₁ − p₂) ÷ √(p̄(1−p̄)(1/n₁ + 1/n₂)) |
| Two categorical variables independent? (e.g. plan type × churned) | χ² test of independence | χ² = Σ (O − E)² ÷ E |

*The denominator is the standard error.* It combines the variances, s₁²/n₁ + s₂²/n₂, under one square root. It is **not** the sum of σ/√n terms.
*Critical values (two-sided, α = 0.05).* |z| > 1.96; for t the threshold is slightly larger with small samples. Compare the **absolute** value of the statistic.

### A8. Reading an A/B test: two worked readouts
**(i) Conversion.** Control: 10,000 users and 500 orders (5.0%). Variant: 10,000 users and 560 orders (5.6%).
```
Pooled p̄ = 1,060 / 20,000 = 0.053
SE = √(0.053 × 0.947 × (1/10,000 + 1/10,000)) ≈ 0.00317
z = (0.056 − 0.050) / 0.00317 ≈ 1.89  → two-sided p ≈ 0.058 > 0.05
```
**Decision.** Not significant at 5%. The +12% relative lift is promising but unproven. The fix is to **extend to the pre-planned sample**, not to declare a win or peek repeatedly.

**(ii) Average order value.** Control mean ₹400 (SD ₹150, n = 2,000). Variant mean ₹410 (SD ₹160, n = 2,000).
```
SE = √(150²/2,000 + 160²/2,000) = √(11.25 + 12.80) ≈ 4.90
t = (410 − 400) / 4.90 ≈ 2.04  → p ≈ 0.041 < 0.05  → significant
```
**Decision.** Significant, but check **guardrails** (conversion, refunds) before shipping. A +₹10 AOV that costs conversion is a net loss.

### A9. Sample size before you start
Rule of thumb for α = 0.05 and 80% power, comparing two proportions:

**n per arm ≈ 16 · p(1 − p) ÷ δ²**, where δ is the absolute lift you want to detect.

*Example.* Baseline 5% and a target of +10% relative (δ = 0.5 pp): n ≈ 16 × 0.05 × 0.95 ÷ 0.005² ≈ **30,400 per arm**. Halving δ quadruples n. That is why tiny lifts need huge tests.

### A10. Experiment pitfalls interviewers probe
- **Peeking.** Stopping when p first dips below 0.05 inflates false positives. Fix the duration in advance, or use sequential methods.
- **Many metrics or variants.** Twenty metrics at α = 0.05 give about one false "win" by chance. Pre-register a primary metric and adjust for multiple comparisons.
- **Novelty and primacy effects.** Run at least 1–2 full weekly cycles.
- **Network interference.** Social and marketplace features leak between treatment and control. Randomise by cluster or by market.
- **Sample-ratio mismatch.** A 50/50 split that arrives as 52/48 means the bucketing is broken. Don't trust the readout.
- **Statistical ≠ practical significance.** Always convert the lift into ₹ or users and set that against the cost of shipping.

---

## Part B — Capital budgeting

### B1. Opportunity cost & time value of money
- **Opportunity cost** = return on the best forgone option − return on the chosen option. It is used in decisions, not in accounting profit.
- **Future value:** FV = PV × (1 + i/n)^(n·t), where n is compounding periods per year.
  *Example.* ₹1,00,000 at 8% compounded quarterly for 5 years = 1,00,000 × 1.02²⁰ ≈ **₹1,48,595**.
- A rupee today is worth more than a rupee later, because it can be invested now.

### B2. The four decision metrics, on one project
Project: invest **₹100** today and receive **₹30 a year for 5 years**. The discount rate (cost of capital) is **10%**.
```
PV of inflows = 30 × annuity factor(10%, 5y) = 30 × 3.7908 ≈ ₹113.7
NPV  = 113.7 − 100                        ≈ +₹13.7   → accept (NPV > 0)
PI   = PV inflows ÷ investment = 113.7/100 ≈ 1.14    → accept (PI > 1)
IRR  = rate where NPV = 0                  ≈ 15.2%   → accept (IRR > 10%)
Payback (simple)     = 100 ÷ 30            ≈ 3.3 years
Payback (discounted) = cumulative PV ≥ 100 ≈ 4.3 years
```

| Metric | Formula | Rule | Blind spot |
|---|---|---|---|
| **NPV** | Σ CFₜ/(1+r)ᵗ − C₀ | Accept if > 0; among mutually exclusive projects pick the highest | Needs a discount rate; absolute, not per ₹ invested |
| **IRR** | r such that NPV = 0 | Accept if IRR > cost of capital | Misleads on scale and timing; multiple IRRs if cash flows change sign more than once |
| **PI** | PV of inflows ÷ C₀ | Accept if > 1; **rank by PI when capital is rationed** | Ignores absolute size |
| **Payback** | Time to recover C₀ (simple: C₀ ÷ average annual CF) | Shorter is safer | Simple version ignores the time value of money; ignores all cash after payback |
| **Benefit–cost ratio** | PV benefits ÷ PV costs | > 1 is justified; used for public and social projects | Classification of costs vs. negative benefits changes the ratio |

### B3. When the metrics disagree (the classic probe)
Mutually exclusive projects at a 10% cost of capital:
```
A: −₹100 today, +₹150 in 1 year   → NPV = 150/1.1 − 100   = +₹36.4 ; IRR = 50% ; PI = 1.36
B: −₹1,000 today, +₹1,300 in 1 year → NPV = 1,300/1.1 − 1,000 = +₹181.8 ; IRR = 30% ; PI = 1.18
```
- **IRR and PI favour A; NPV favours B.** With no capital constraint, **pick B**: NPV measures value created, and B creates 5× more.
- If capital is rationed and the spare ₹900 can fund other projects with PI above 1.18, ranking by **PI** across the whole portfolio is right.

### B4. Cost–benefit analysis in a case
1. List **all** costs and benefits, including indirect and intangible ones: training time, disruption, brand and risk.
2. Monetise them where you defensibly can. Name the rest qualitatively.
3. Discount to present value.
4. Decide on NPV (or BCR for public projects), then run a **sensitivity** on the one or two assumptions that flip the answer.

Use it for projects, hires, policies, change initiatives and social programmes (see `public-sector-government-defense.md` (from the industry-intelligence skill; in the **industry-cross-sector** pack)).

### B5. Balance sheet & cash flow: a 60-second read
- **Accounting equation.** Assets = Liabilities + Shareholders' equity. Equity = share capital + retained earnings − treasury stock.
- **Assets.**
  - Current (convert within 12 months): cash, receivables, inventory.
  - Non-current: property, equipment, patents.
  - Tangible vs. intangible: brand, goodwill, IP.
- **Liabilities.**
  - Current (due within 12 months): payables, short-term loans, accrued expenses.
  - Non-current: bonds, long-term leases, deferred tax.
  - **Contingent liabilities** (lawsuits, warranties): record a provision when an outflow is **probable and can be reliably estimated**. Otherwise disclose it in the notes.
- **Cash-flow statement.**
  - **CFO** (operations): the quality check on earnings.
  - **CFI** (investing): capex and acquisitions.
  - **CFF** (financing): debt, equity, dividends.
- **Free-cash-flow measures.**
  - **FCFF** = cash available to all capital providers (valuation, unlevered).
  - **FCFE** = cash left for equity holders after reinvestment and debt flows.
- **Fast diagnostics.**
  - Profit rising while CFO falls suggests working capital is soaking up cash; check receivables and inventory days.
  - Negative equity means liabilities exceed assets, a solvency flag.
  - Persistent negative CFO funded by CFF means the business runs on external money.

For deeper diagnostics see `references/quantitative-analysis-part-2.md` (section "Source file: quantitative-analysis.md") and `corporate-restructuring-financial-distress.md` (from the deals-and-due-diligence skill; in the **specialty-deals-and-due-diligence** pack).

---

# Source file: guesstimation.md

# Guesstimation: Structured Estimation Under Uncertainty

> Last reviewed: not yet. Treat dated figures, benchmarks and regulatory statements here as [TO VERIFY] until a reviewer checks them.

## Why This Actually Matters

Guesstimates aren't an interview parlor trick. You'll use them constantly once you're in client work. A partner asks "rough size of this opportunity?" in a meeting with the CEO. A stakeholder wants to know if it's worth digging into an analysis. You need to size something before the data team can even pull a report.

The real skill is **rapid decomposition under uncertainty** — breaking a big unknown into smaller, defensible estimates. It's not about getting the exact number. It's about getting to the right order of magnitude fast enough to be useful, and being able to explain your logic clearly.

## The Core Approach (Your Process)

Every estimate follows the same 4 steps. Internalize these so you can do them without thinking.

**1. Clarify the scope.** What exactly are we estimating?
- Which geography? Which time period? Which customer segment?
- US market or global? This year or annual run rate?
- Don't skip this. Half your estimates will fail because you estimated the wrong thing.

**2. Decompose into components.**
- Break the big number into smaller pieces you can actually estimate.
- Good decomposition: (TAM) = (Total addressable market) = (Total population) × (% in target segment) × (Average spend per person)
- Bad decomposition: "I'll just guess the total."

**3. Estimate each component.**
- Use anchors you know (population, GDP, salaries, business metrics).
- Adjust from analogies ("This is like that, but smaller").
- You're not pulling numbers from air — you're building from reference points.

**4. Sanity check.**
- Does the answer pass a sniff test?
- Cross-check with a different decomposition. If you get wildly different numbers, figure out why.
- Signal your confidence. "Around $200M, probably $150-300M range" is honest. "$47.3M" is probably false precision.

## Your Toolkit: Mental Models and Anchors

Carry these numbers in your head. You'll use them constantly.

**Population & Demographics**
- US: ~330M people, ~130M households, ~2.5 people per household
- India: ~1.4B people
- Global: ~8B people
- Typical workforce: ~50% of population, so US has ~165M workers

**Economics & Business**
- US GDP: ~$25 trillion per year (~$75K per capita)
- Median US household income: ~$70K
- A "large company": $1B+ annual revenue
- Fortune 500 threshold: ~$10-15B revenue
- SaaS gross margin: 70-80%
- Retail gross margin: 30-50%
- Professional services utilization: 65-75% (your time, billed)
- Corporate average salary: $80-100K; median is lower (~$60K)

**Time & Work**
- ~365 days per year; ~250 working days per year
- ~8,760 hours per year; ~2,000 billable hours per year
- ~22 working days per month
- That's roughly 40 billable hours per week, minus admin, learning, bench time

**Physical & Geographic**
- A football field ≈ 1 acre
- US land area: ~3.8M square miles; ~60% is non-urban
- A gallon of gas: ~5-6 lbs
- A typical car trip: 12,000 miles per year
- Manhattan: ~23 square miles, ~1.6M people (very dense; ~70K per square mile)

## Estimation Methods

Pick the method that fits the problem.

**Population-down approach**
Start from total population, segment down to your target.
- Market for yoga mats = (US population) × (% who exercise) × (% who do yoga) × (mats per person per year) × (price)
- Quick and intuitive; forces you to think about penetration

**Economic share approach**
What fraction of GDP or corporate spending does this represent?
- Market for project management software = (US corporate spending) × (% on software) × (% on project management)
- Good for B2B markets where you can anchor to business budgets

**Physical flow approach**
Volume × Frequency × Price
- Coffee revenue in NYC = (coffee shops) × (customers per shop per day) × (drinks per customer) × (price)
- Forces granular thinking about actual transactions

**Analogy method**
"This market is like that market, adjusted."
- The market for telemedicine will be ~30% of the market for traditional healthcare (adjusted for lower utilization)
- Requires a good reference market you actually know

## Worked Examples

These are real questions you'll face. Walk through each one out loud to see your own logic.

### 1. Market for Corporate Travel Management Software in the US

**Clarify:** Annual software spend by US companies on travel management platforms.

**Decompose:**
- US corporate employees: 130M households × 60% workforce participation = ~78M; take ~70% in companies large enough to use travel software = ~55M employees
- Companies with 500+ employees (the real market): US has ~5,000 companies this size
- Average spend per company: $1-5 per employee per year seems reasonable for a SaaS platform = $2/employee
- Plus enterprise deals: Top 100 companies might spend $5-10 per employee

**Estimate:**
- Middle market (5,000 companies × $2/employee × average 2,000 employees): ~$20B
- Wait, that's too big. Let me recalibrate.
- Actually: ~2,000 companies buy this category. Average spend: $200K-500K per year.
- Total: 2,000 × $300K = $600M

**Sanity check:**
- That's 600M/25T = 0.0024% of GDP. Seems low but plausible for a vertical software category.
- Cross-check: There are ~3,000 companies with 1,000+ employees. If 70% buy travel software and spend $300K average, that's 2,100 × $300K = $630M. Close.
- Answer: ~$500-700M range

### 2. Savings from 10% Reduction in Turnover (5,000 employees, $100K avg salary)

**Clarify:** Annual cost of employee turnover including recruiting, training, lost productivity. What does a 10% reduction save?

**Decompose:**
- Cost to replace one employee: recruiting (~$15K), onboarding + training (~$20K), lost productivity in first 6 months (~$40K per person). Total: ~$75K
- Current turnover: assume 15% annually in corporate environment = 750 people per year
- 10% reduction in turnover = 75 fewer people leaving per year

**Estimate:**
- 75 people × $75K cost to replace = $5.625M per year

**Sanity check:**
- That's 5.6M / (5,000 × 100K) = 11% of total payroll. Reasonable for turnover cost savings.
- Is 15% turnover realistic? Yes, typical for corporate is 12-18%.
- Answer: ~$5-6M per year

### 3. Coffee Shops in New York City

**Clarify:** Licensed coffee shops; retail coffee sales, not Starbucks corporate counted separately if relevant.

**Decompose:**
- NYC population: ~8M; Manhattan is ~1.6M
- In Manhattan (highest density), estimate one coffee shop per 1,500-2,000 people = ~800-1,000 shops in Manhattan alone
- Outer boroughs are less dense but still urban. Scale down to 1 shop per 2,500-3,000 people
- Brooklyn: ~2.6M people / 2,500 = ~1,000 shops
- Queens: ~2.3M people / 3,000 = ~750 shops
- Bronx + Staten Island: ~2.1M people / 4,000 = ~500 shops

**Estimate:**
- Total: 1,000 + 1,000 + 750 + 500 = 3,250 shops
- Plus chains (Starbucks, Dunkin, local chains): another ~500-1,000
- Total: ~3,500-4,000

**Sanity check:**
- That's 1 shop per 2,000-2,300 people. In a dense urban market, that feels right.
- Google says ~4,000 coffee shops. You just estimated like a consultant.

### 4. B2B SaaS Expansion Opportunity (500 enterprise customers at $200K ACV, expanding to SMBs)

**Clarify:** Annual revenue opportunity if you move downmarket to companies with $10-100M revenue (SMBs).

**Decompose:**
- Total addressable market (TAM) for your product in SMB segment:
  - US companies with $10-100M revenue: ~50,000 companies
  - Market penetration: assume you could capture 2% over 3-5 years = 1,000 customers
  - SMB ACV: Enterprise is $200K. SMBs typically buy 30-50% of that = $75K ACV
  - Annual recurring revenue from SMB: 1,000 × $75K = $75M at maturity

**Estimate:**
- Year 1: Ramp to 100 SMB customers = $7.5M ARR incremental
- Year 3: 400-500 customers = $30-40M incremental
- This is a $30-50M incremental business at scale

**Sanity check:**
- Your current business: 500 × $200K = $100M ARR
- Opportunity is 30-50% of current = meaningful but not game-changing
- Requires sales org change (SMBs buy differently). Risk: real but size checks out.

### 5. Cost to Process One Insurance Claim (200-bed hospital)

**Clarify:** Total cost to hospital to process, verify, and pay one insurance claim (not patient out-of-pocket, not insurance processing).

**Decompose:**
- Average claims per hospital per year: 200 beds × 70% occupancy × 8 days average stay × 2 claims per discharge = ~4,480 claims (order of magnitude: ~4,000-5,000)
- Total claims department cost:
  - Staff: 20 FTEs at $60K average = $1.2M
  - Systems + infrastructure: ~$500K
  - Total: ~$1.7M per year
- Cost per claim: $1.7M / 4,500 = ~$375 per claim

**Estimate:** ~$300-400 per claim

**Sanity check:**
- Does it pass intuition? 1-2 days of a claims processor's time at $150K (loaded cost) = ~$600-1,200. Your estimate of $375 assumes batching and automation. Reasonable.
- Cross-check from insurer side: Insurance companies spend ~$0.50-2.00 per claim to process (they're scaled). Hospital has more manual work. Your $375 is probably high but in the ballpark.
- Answer: $300-500 per claim

## How to Communicate an Estimate

You're in a meeting. The partner asks for your gut on a number. Here's how you sound credible.

**Set up your logic:**
- "Let me think through this. I'd start by..."
- "The way I'd break this down..."
- "Here's my working hypothesis..."

**Show the decomposition, not the answer first:**
- "There are roughly 330M people in the US. Of those, maybe 60% are in the workforce. Of those, maybe 40% work for companies large enough to use this software. That's roughly 80M employees. If..."
- People follow your logic, not your conclusion.

**Land the number with confidence but appropriate hedging:**
- Confident: "I'd estimate around $150M market size."
- Hedged but credible: "My estimate is around $150M, probably in the $100-200M range."
- Too hedged: "Could be anywhere from $50M to $500M." (Now it's useless.)

**Signal when you're uncertain:**
- "I'm less confident on this piece because..."
- "That component is my biggest assumption."
- Shows maturity, not weakness.

## Common Mistakes (Don't Do These)

**Not clarifying scope:** You estimate global market when they asked US. Wasted effort.

**Skipping decomposition:** "I think it's $500M" with no breakdown. No credibility.

**Anchoring to the first number you hear:** Someone says "$1B," you estimate around there. Wrong. Build from first principles.

**Being so hedged your estimate disappears:** "$20-500M" tells them nothing. Better to say "$100M, probably $70-150M."

**No cross-check:** You get $200M one way. You should always ask "how else could I validate this?" and do it.

**False precision:** "$47.3M" when your real answer is "around $50M." It signals you don't understand the limits of your own estimate.

**Confusing revenue with profit, market with TAM, annual with cumulative:** Clarify early.

## Building the Habit

You get better at this by doing it. A lot.

**Daily practice:**
- Pick one random estimate a day. ("How many tweets per day?" "What's the revenue of the sandwich market?")
- Do it out loud. Hear your own logic.
- Then look up the real number and calibrate.

**Calibrate your anchors:**
- When you see a real number, update your mental model.
- "That company's turnover cost was 1.2x salary, not 1.5x. I'll remember that."

**Do them with a partner:**
- A colleague checks your logic. "Wait, why did you assume that penetration rate?"
- You defend or adjust. Either way, you think harder.

**Track where you were wrong:**
- Keep a list of estimates you've done and the actual numbers.
- Your calibration gets better. Your decompositions get sharper.

The goal isn't perfection. It's to build the decomposition muscle so you can tackle any question, break it into pieces you actually understand, and deliver a credible answer fast. That's a superpower in consulting.
